#!/usr/bin/env python3
"""B20 — independent recompute for the exp-020 audit.

FULLY independent of d3mach/tropics/probe_smoke/run_exp020: no repo
module is imported. Fresh exact-arithmetic evaluation of the frozen
families from the README spec (outw = (1,-1,1); z2 == z1 dupe), fresh
per-parent cell counting on interval-product parent boxes (only the
z1 = 0 plane is ever genuinely 2-sided; z3 = v >= 0 is active-only or
identically 0 — both facts re-proved below by the code itself, not
assumed), fresh glued counts by distinct affine terms, fresh
certified-box (global) recount with the same code at R = M.

Checks (all exact Fractions, no randomness, committed artifacts only):
  B20.1  Part C (136 nets): fresh (per, glued, global, M) == the
         committed rowsC gl/big/M, and fresh per+gl+big+M == ALL 18
         frozen probe-table rows (C_TABLE/C_NEG/C_MAP extracted from
         probe_smoke.py as PURE DATA via ast — no execution of any
         machinery).
  B20.2  Part C regime keys (README §5 P-C2 restated) + measurability
         recomputed from the FRESH signatures: n_keys / constancy
         violations / change-pairs / coincidences == the committed
         P-C2 report; every fresh change-pair crosses a key boundary.
  B20.3  Part A (408 nets): fresh (per, glued, global, M) == committed
         rowsA gl/big/M AND fresh per == the REGISTERED exp-017 per
         (field mapping [0,1,2,3,5]) AND rowsA == registered
         glob[:4]/glob[5]/M — the full A-chain, artifact vs artifact.
  B20.4  Part B (408 nets): rowsB big[0] == registered glob[5],
         rowsB M == registered M; the two strata hold gl (2,2,2,2),
         M 14 (rowsB artifact-side; per is in the frozen README,
         machinery-side in run-output — scope note in the report).
  B20.5  Bite-domain structure from the FRESH Part C signatures
         (E-020-3/E-020-4): silent side uniform; delta=+2 left-bites
         every nu-row, right-bites only at nu=1/2; the nu=1
         B-layer no-op in the neg regime.
  B20.6  results.json internal consistency (fails empty, tally sum,
         ok flags, report numbers).
"""

import ast
import itertools
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E20 = os.path.join(ROOT, "experiments", "exp-020-d3-wall-inventory")
E17 = os.path.join(ROOT, "experiments", "exp-017-tropical-sizes-probe")

FAILS = []
N_OK = 0


def check(name, cond):
    global N_OK
    if cond:
        N_OK += 1
    else:
        FAILS.append(name)
        print(f"FAIL {name}")


# ---- fresh family readout (README spec; no machinery imports) ---------

def minmax(form, los, his):
    """Exact min/max of c0*x0 + c1*x1 + c2*x2 + k over the closure of
    an interval-product box (parent regions are interval products for
    the embedded and non-prism families)."""
    mn = mx = form[3]
    for i in range(3):
        a = form[i]
        if a > 0:
            mx += a * his[i]
            mn += a * los[i]
        elif a < 0:
            mx += a * los[i]
            mn += a * his[i]
    return mn, mx


def add4(p, q):
    return (p[0] + q[0], p[1] + q[1], p[2] + q[2], p[3] + q[3])


ZERO4 = (F(0), F(0), F(0), F(0))


def family_readout(w, d, nu, R, vcoords):
    """Fresh tropical-split readout at box half-width R.

    vcoords: the layer-1 non-u units as (axis, coeff) pairs —
    embedded: ((1, 1),)  [sigma(x2)];  Part C: ((1, 1), (2, 1)).
    Layer 2 (frozen spec): z1 = u - nu*v, z2 = z1 (dupe), z3 = v,
    outw = (1, -1, 1): P = sigma(z1)+sigma(z3), Q = sigma(z2),
    f = P - Q = sigma(v).
    Returns (per, P_B, Q_B, ref_B, f_B) with per keyed by parent
    tuples (cells_P, cells_Q, cells_live, regions_f, z_all).
    """
    w, d, nu, R = F(w), F(d), F(nu), F(R)
    nun = 1 + len(vcoords)
    per, Pset, Qset, refset, fset = {}, set(), set(), set(), set()
    for s in itertools.product((0, 1), repeat=nun):
        los = [F(-R)] * 3
        his = [F(R)] * 3
        cut = -d / w
        if s[0] == 1:
            if w > 0:
                los[0] = cut
            else:
                his[0] = cut
        else:
            if w > 0:
                his[0] = cut
            else:
                los[0] = cut
        for i, (ax, c) in enumerate(vcoords):
            if s[1 + i] == 1:
                los[ax] = F(0)
            else:
                his[ax] = F(0)
        # clip to the box: the u-cut can lie outside [−R, R] (external
        # δ), in which case the parent covers the whole box in x1 and
        # the on-box u-floor is δ−2·[δ>2], not 0.
        for i in range(3):
            if los[i] < -R:
                los[i] = -R
            if his[i] > R:
                his[i] = R
        if not all(los[i] < his[i] for i in range(3)):
            continue  # parent has no interior on this box
        U = (w, F(0), F(0), d) if s[0] == 1 else ZERO4
        V = ZERO4
        for i, (ax, c) in enumerate(vcoords):
            if s[1 + i] == 1:
                V = add4(V, (F(c) if ax == 0 else F(0),
                             F(c) if ax == 1 else F(0),
                             F(c) if ax == 2 else F(0), F(0)))
        Z = add4(U, (-nu * V[0], -nu * V[1], -nu * V[2], -nu * V[3]))
        zc = all(c == 0 for c in Z[:3])
        vc = all(c == 0 for c in V[:3])
        assert not zc or Z[3] == 0, "constant Z must be identically 0"
        # options of the z1-plane (the only possibly-2-sided plane):
        if zc:
            opts = [(0, ZERO4)]
        else:
            mn, mx = minmax(Z, los, his)
            opts = []
            if mx > 0:
                opts.append((1, Z))
            if mn < 0:
                opts.append((0, ZERO4))
        # z3-plane: v >= 0 on the parent (active coords are strictly
        # positive on the open region); never 2-sided unless constant
        if vc:
            wterm = None
            _, wmx = minmax(V, los, his)
            assert wmx == 0 or all(c == 0 for c in V[:3])
        else:
            vmn, wmx = minmax(V, los, his)
            assert vmn == 0 and wmx > 0, "v must be >= 0, nonconstant"
            wterm = V
        cells = len(opts)
        per[s] = (cells, cells, cells, 1,
                  2 * (1 if zc else 0) + (1 if vc else 0))
        for a, zt in opts:
            tP = add4(zt, wterm) if wterm is not None else zt
            tQ = zt if a else ZERO4
            Pset.add(tP)
            Qset.add(tQ)
            refset.add((tP, tQ))
        fset.add(wterm if wterm is not None else ZERO4)
    return per, len(Pset), len(Qset), len(refset), len(fset)


def fresh_M(w, d, nu):
    w, d, nu = F(w), F(d), F(nu)
    m2 = abs(d / w)
    for a in (nu, 1 - nu, 1 + nu):
        if a != 0:
            m2 = max(m2, abs(d / a))
    return F(2) + abs(d / w) + m2


def sig_json(per, gl, big):
    return json.dumps(
        {"per": {",".join(str(c) for c in k):
                 [str(x) for x in v] for k, v in sorted(per.items())},
         "gl": [str(x) for x in gl], "big": [str(x) for x in big]},
        sort_keys=True)


# ---- frozen tables as PURE DATA (ast extraction, no execution) ---------

def load_frozen_tables():
    src = open(os.path.join(E20, "probe_smoke.py")).read()
    tree = ast.parse(src)
    out = {}
    for node in ast.walk(tree):
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in ("C_TABLE", "C_NEG", "C_MAP")):
            out[node.targets[0].id] = eval(
                compile(ast.Expression(node.value), "probe_smoke.py",
                        "eval"), {"F": F})
    assert set(out) == {"C_TABLE", "C_NEG", "C_MAP"}, sorted(out)
    return out


# ---- grid (README §1; restated) ----------------------------------------

WS = [F(1), F(-1), F(2)]
DS = [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1), F(-1, 2),
      F(0), F(1, 2), F(1), F(3, 2), F(2), F(3), F(4), F(5), F(7)]
NUS = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2)]


def cmp3(a, b):
    return (a > b) - (a < b)


def keyC(d, nu):
    d, nu = F(d), F(nu)
    regime = ("neg" if d <= -2 else
              ("int" if d < 2 else ("edge+" if d == 2 else "ext")))
    f0, f1 = cmp3(nu, 0), cmp3(nu, 1)
    if d >= 2:
        fd, fs = cmp3(nu, (d - 2) / 4), cmp3(nu, (d - 2) / 2)
    else:
        fd = fs = None
    return (regime, f0, f1, fd, fs)


def main():
    t0 = time.time()
    res = json.load(open(os.path.join(E20, "results", "results.json")))
    reg17 = json.load(open(os.path.join(E17, "results",
                                        "results.json")))["nets"]

    # ---------------- B20.1: Part C, all 136 nets -------------------
    print("[B20.1] Part C fresh readouts vs committed artifacts")
    rowsC = res["partC"]["rows"]
    freshC = {}
    for d in DS:
        for nu in NUS:
            tag = f"(1,{d},{nu})"
            per, pb, qb, rb, fb = family_readout(1, d, nu, 2,
                                                  ((1, 1), (2, 1)))
            M = fresh_M(1, d, nu)
            gper, gpb, gqb, grb, gfb = family_readout(
                1, d, nu, M, ((1, 1), (2, 1)))
            freshC[(d, nu)] = (per, (pb, qb, rb, fb),
                               (gpb, gqb, grb, gfb), M)
            row = rowsC[tag]
            check(f"B20.1 {tag} gl", list(row["gl"]) == [pb, qb, rb, fb])
            check(f"B20.1 {tag} big", list(row["big"]) ==
                  [gpb, gqb, grb, gfb])
            check(f"B20.1 {tag} M", F(row["M"]) == M)
    print(f"   136-net sweep done ({N_OK} checks so far)")

    tables = load_frozen_tables()
    n_tab = 0
    for tname, tab in tables.items():
        for k, exp in tab.items():
            w, d, nu = exp["p"] if "p" in exp else k
            per, gl, big, M = freshC[(F(d), F(nu))]
            check(f"B20.1 table {tname}[{k}] per",
                  {kk: tuple(v) for kk, v in per.items()}
                  == {kk: tuple(v) for kk, v in exp["per"].items()})
            check(f"B20.1 table {tname}[{k}] gl",
                  tuple(exp["gl"]) == gl)
            check(f"B20.1 table {tname}[{k}] big",
                  tuple(exp["big"]) == big)
            check(f"B20.1 table {tname}[{k}] M", exp["M"] == M)
            n_tab += 1
    print(f"   frozen-table rows compared: {n_tab} (x4 checks)")

    # ---------------- B20.2: keys + measurability, fresh --------------
    print("[B20.2] Part C regime keys + measurability, fresh")
    sigC, kc = {}, {}
    for d in DS:
        for nu in NUS:
            per, gl, big, M = freshC[(d, nu)]
            sigC[(d, nu)] = sig_json(per, gl, big)
            kc[(d, nu)] = keyC(d, nu)
    bykey = {}
    for p, s in sigC.items():
        bykey.setdefault(kc[p], {}).setdefault(s, []).append(p)
    const_bad = sum(1 for v in bykey.values() if len(v) > 1)
    check("B20.2 constancy violations == 0",
          const_bad == res["partC"]["P-C2_report"]["const_violations"]
          == 0)
    check("B20.2 n_keys", len(bykey) ==
          res["partC"]["P-C2_report"]["n_keys"])
    pairs = []
    for i in range(len(DS) - 1):
        for nu in NUS:
            pairs.append(((DS[i], nu), (DS[i + 1], nu)))
    for d in DS:
        for i in range(len(NUS) - 1):
            pairs.append(((d, NUS[i]), (d, NUS[i + 1])))
    changes = coinc = unclass = 0
    for a, b in pairs:
        if sigC[a] != sigC[b]:
            if kc[a] == kc[b]:
                unclass += 1
            else:
                changes += 1
        elif kc[a] != kc[b]:
            coinc += 1
    rep = res["partC"]["P-C2_report"]
    check("B20.2 change-pairs", changes == rep["n_change_pairs"] == 91)
    check("B20.2 coincidences", coinc == rep["n_coincidences"] == 10)
    check("B20.2 unclassified == 0", unclass == 0)

    # ---------------- B20.3: Part A, the full chain -------------------
    print("[B20.3] Part A fresh vs rowsA vs registered d=2")
    rowsA = res["partA"]["rows"]
    for w in WS:
        for d in DS:
            for nu in NUS:
                tag = f"({w},{d},{nu})"
                per, pb, qb, rb, fb = family_readout(
                    w, d, nu, 2, ((1, 1),))
                M = fresh_M(w, d, nu)
                gper, gpb, gqb, grb, gfb = family_readout(
                    w, d, nu, M, ((1, 1),))
                row = rowsA[tag]
                r17 = reg17[tag]
                check(f"B20.3 {tag} gl", list(row["gl"]) == [pb, qb, rb, fb])
                check(f"B20.3 {tag} big", list(row["big"]) ==
                      [gpb, gqb, grb, gfb])
                check(f"B20.3 {tag} M", F(row["M"]) == M == F(r17["M"]))
                # registered per (fields [0,1,2,3,5])
                regper = {}
                for k, v in r17["per"].items():
                    kk = tuple(int(x) for x in k.strip("()").split(","))
                    regper[kk] = (int(v[0]), int(v[1]), int(v[2]),
                                  int(v[3]), int(v[5]))
                check(f"B20.3 {tag} per==registered",
                      {k: tuple(v) for k, v in per.items()} == regper)
                check(f"B20.3 {tag} gl==registered glob",
                      list(row["gl"]) == [int(x) for x in r17["glob"][:4]])
                check(f"B20.3 {tag} PR==registered",
                      row["big"][0] == int(r17["glob"][5]))
    print(f"   408-net chain done ({N_OK} checks so far)")

    # ---------------- B20.4: Part B artifact side ---------------------
    print("[B20.4] Part B rows vs registered d=2")
    rowsB = res["partB"]["rows"]
    for w in WS:
        for d in DS:
            for nu in NUS:
                tag = f"({w},{d},{nu})"
                row = rowsB[tag]
                r17 = reg17[tag]
                check(f"B20.4 {tag} PR==registered",
                      row["big"][0] == int(r17["glob"][5]))
                check(f"B20.4 {tag} M==registered",
                      F(row["M"]) == F(r17["M"]) == fresh_M(w, d, nu))
    for w in (1, -1):
        row = rowsB[f"({w},4,1/2)"]
        check(f"B20.4 stratum ({w},4,1/2)", row["gl"] == [2, 2, 2, 2]
              and F(row["M"]) == 14)

    # ---------------- B20.5: bite-domain, fresh sigs ------------------
    print("[B20.5] bite-domain structure")
    for nu in NUS:
        check(f"B20.5 silent uniform nu={nu}",
              sigC[(F(-3), nu)] == sigC[(F(-2), nu)])
        check(f"B20.5 edge+ left bites nu={nu}",
              sigC[(F(1), nu)] != sigC[(F(2), nu)])
        right = sigC[(F(2), nu)] == sigC[(F(3), nu)]
        check(f"B20.5 edge+ right nu={nu}", right == (nu != F(1, 2)))
    for d in [F(-2), F(-3), F(-4), F(-5), F(-7)]:
        a = freshC[(d, F(1))]
        b = freshC[(d, F(1, 2))]
        check(f"B20.5 neg nu=1 B-layer no-op d={d}",
              a[0] == b[0] and a[1] == b[1] and a[2] != b[2])

    # ---------------- B20.6: results.json consistency ------------------
    print("[B20.6] results.json consistency")
    tally = res["tally"]
    tot = sum(v["pass"] + v["fail"] for v in tally.values())
    check("B20.6 tally sum == 6071", tot == 6071)
    check("B20.6 fails empty", res["fails"] == []
          and all(v["fail"] == 0 for v in tally.values()))
    nok = sum(r["ok"] for r in rowsA.values()) \
        + sum(r["ok"] for r in rowsB.values()) \
        + sum(r["ok"] for r in rowsC.values())
    check("B20.6 ok flags 952", nok == 952)
    check("B20.6 A5/B4 reports clean",
          res["partA"]["P-A5_report"]["const_violations"] == 0
          and res["partB"]["P-B4_report"]["const_violations"] == 0
          and res["partA"]["P-A5_report"]["n_coincidences"] == 0
          and res["partB"]["P-B4_report"]["n_coincidences"] == 0)
    check("B20.6 B4 keys 17 / A5 keys 18",
          res["partB"]["P-B4_report"]["n_keys"] == 17
          and res["partA"]["P-A5_report"]["n_keys"] == 18)

    print()
    if FAILS:
        print(f"B20 FAIL: {len(FAILS)} checks failed ({N_OK} passed)")
        sys.exit(1)
    print(f"B20 INDEPENDENT_RECOMPUTE_PASS: {N_OK} checks, 0 fails "
          f"({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
