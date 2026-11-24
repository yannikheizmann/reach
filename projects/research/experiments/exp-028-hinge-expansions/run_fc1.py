#!/usr/bin/env python3
"""exp-028 run script (probe FC-P1): exact hinge-product expansions.

Pre-registration: PREREGISTRATION.md (this directory) — written and
gated BEFORE this run.  Provenance: FIRST-HAND executor (subagent
path down, 9/9 documented deaths); designer = frozen scout design
(knowledge/frontiers/FC/scout-FC-report-2026-11-19.md §4) +
pre-registration-first discipline.

Machinery imported VERBATIM (importlib, read-only):
  exp-018 reps.py  — build/route_eval/net_eval/grid_check/canonical_line
  exp-013 net_wnu + WS/DS/NUS (the 408-net family)
  exp-016 NETS (D1, D1p, D2, D3, D4, D5)

Universe: 408 family + 6 designed + 30 pinned-LCG random rational
nets ([2,2,2,1], W1 = I).  Method per PREREGISTRATION §5: wall-
matched pruned atom library (singles + K<=2 pairs, both signs),
exact Gauss-Jordan RREF (leftmost pivots, free vars 0), held-out
verification vs net_eval AND route_eval, E-FC-a escalation to the
full library on inconsistency, E-FC-b support minimization only
when RREF support > 15 (literal greedy exact re-solve pass).

Corrections recorded in PREREGISTRATION before the run:
  (a) L1 forms are the ACTUAL level-1 unit affine forms (family
      W1 = diag(w,1), not the identity);
  (b) pairs require distinct canonical LINES (same-line rescalings
      are piecewise-quadratic, excluded);
  (c) per matched wall line one representative form (L1->L2->L3
      first occurrence);
  (d) E-FC-b trigger bound: only when RREF support > 15.

Exact Fractions; CPU-only; no randomness except the pinned LCG.
"""

import hashlib
import importlib.util
import itertools
import json
import os
import sys
import time
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
EXP18 = os.path.join(ROOT, "experiments", "exp-018-exact-rep-efficiency")
EXP13 = os.path.join(ROOT, "experiments", "exp-013-nu-family-phase-diagram")
EXP16 = os.path.join(ROOT, "experiments", "exp-016-fourth-mechanism-probe")

SMOKE = ("smoke" in sys.argv)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


reps = _load("reps", os.path.join(EXP18, "reps.py"))
e13 = _load("run_exp013", os.path.join(EXP13, "run_exp013.py"))
e16 = _load("run_exp016", os.path.join(EXP16, "run_exp016.py"))
rp = reps.rp

FROZEN_G1 = {
    "family": {"pieces": 2, "walls": [(F(0), F(1), F(0))], "table": 2},
    "D1": {"pieces": 4, "walls": [(F(0), F(1), F(1)), (F(1), F(0), F(1))], "table": 4},
    "D1p": {"pieces": 4, "walls": [(F(0), F(1), F(0)), (F(1), F(0), F(0))], "table": 4},
    "D2": {"pieces": 4, "walls": [(F(0), F(1), F(1)), (F(1), F(0), F(1))], "table": 4},
    "D3": {"pieces": 4, "walls": [(F(0), F(1), F(1)), (F(1), F(0), F(1))], "table": 4},
    "D4": {"pieces": 4, "walls": [(F(0), F(1), F(1)), (F(1), F(0), F(3))], "table": 4},
    "D5": {"pieces": 1, "walls": [], "table": 1},
}

DECOMP_PTS = [(F(-1), F(-1)), (F(1, 2), F(-3, 2)), (F(2), F(3))]


# --------------------------------------------------------------- universe --

def lcg_stream(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def random_net(k):
    """Pinned deterministic [2,2,2,1] rational net (PREREGISTRATION §4c)."""
    g = lcg_stream(1000 * k + 7)

    def rval():
        return F(next(g) % 25 - 12, 6)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    b1 = (rval(), rval())
    W2 = [[nonzero(), nonzero()], [nonzero(), nonzero()]]
    b2 = (rval(), rval())
    outw = (nonzero(), nonzero())
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [b1[0], b1[1]]),
        (W2, [b2[0], b2[1]]),
        ([[outw[0], outw[1]]], [F(0)]),
    ]), {"b1": [str(b1[0]), str(b1[1])],
         "W2": [[str(W2[0][0]), str(W2[0][1])], [str(W2[1][0]), str(W2[1][1])]],
         "b2": [str(b2[0]), str(b2[1])],
         "outw": [str(outw[0]), str(outw[1])]}


def universe():
    nets = []
    if SMOKE:
        fam = [(w, d, nu) for w in e13.WS[:1] for d in e13.DS[:3]
               for nu in e13.NUS[:2]]
    else:
        fam = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    for (w, d, nu) in fam:
        nets.append(("family", "fam_w%s_d%s_nu%s" % (w, d, nu),
                     e13.net_wnu(w, d, nu), None))
    for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        nets.append(("six", name, e16.NETS[name], None))
    ks = range(1, 4) if SMOKE else range(1, 31)
    for k in ks:
        net, pars = random_net(k)
        nets.append(("random", "rand%02d" % k, net, pars))
    return nets


# ---------------------------------------------------------------- library --

def library_forms(net):
    """All library forms (PREREGISTRATION §1), enumeration order
    L1 -> L2 -> L3, deterministic.  Returns raw (a1, a2, c, tag)."""
    (W1, b1) = net.layers[0]
    (W2, b2) = net.layers[1]
    (W3, b3) = net.layers[2]
    outw = W3[0]
    n1, n2 = net.sizes[1], net.sizes[2]
    raw = []
    for k in range(n1):
        raw.append((F(W1[k][0]), F(W1[k][1]), F(b1[k]), "L1:%d" % k))
    for j in range(n2):
        for r in range(1, n1 + 1):
            for S in itertools.combinations(range(n1), r):
                a1 = sum(F(W2[j][k]) * F(W1[k][0]) for k in S)
                a2 = sum(F(W2[j][k]) * F(W1[k][1]) for k in S)
                c = (sum(F(W2[j][k]) * F(b1[k]) for k in S) + F(b2[j]))
                raw.append((a1, a2, c, "L2:%d:%s" % (j, S)))
    for r in range(1, n2 + 1):
        for T in itertools.combinations(range(n2), r):
            a1 = a2 = c = F(0)
            for j in T:
                vj = F(outw[j])
                ra1 = sum(F(W2[j][k]) * F(W1[k][0]) for k in range(n1))
                ra2 = sum(F(W2[j][k]) * F(W1[k][1]) for k in range(n1))
                rc = (sum(F(W2[j][k]) * F(b1[k]) for k in range(n1))
                      + F(b2[j]))
                a1 += vj * ra1
                a2 += vj * ra2
                c += vj * rc
            c += F(b3[0])
            raw.append((a1, a2, c, "L3:%s" % (T,)))
    return raw


def dedup_forms(raw):
    """Drop zero/constant forms; keep one representative per canonical
    line, first occurrence (L1 -> L2 -> L3)."""
    out = []
    seen = set()
    for (a1, a2, c, tag) in raw:
        if a1 == 0 and a2 == 0:
            continue                      # constant form: no line
        cl = reps.canonical_line(a1, a2, c)
        if cl in seen:
            continue
        seen.add(cl)
        out.append({"form": (a1, a2, c), "cl": cl, "tag": tag})
    return out


def build_atoms(kept):
    """Atom list in the pinned canonical order: 1, x1, x2; singles
    (sorted by canonical line, + before -); pairs (sorted by the two
    lines, then signs; distinct lines only)."""
    atoms = [{"kind": "c"}, {"kind": "x1"}, {"kind": "x2"}]
    forms = sorted(kept, key=lambda d: d["cl"])
    for d in forms:
        for s, sk in ((1, 0), (-1, 1)):
            atoms.append({"kind": "s", "form": d["form"], "s": s,
                          "cl": d["cl"], "tag": d["tag"], "sk": sk})
    for i in range(len(forms)):
        for j in range(i + 1, len(forms)):
            di, dj = forms[i], forms[j]
            if di["cl"] == dj["cl"]:
                continue                  # distinct-line rule (b)
            for s1, k1 in ((1, 0), (-1, 1)):
                for s2, k2 in ((1, 0), (-1, 1)):
                    atoms.append({"kind": "p", "form1": di["form"],
                                  "s1": s1, "cl1": di["cl"], "tag1": di["tag"],
                                  "form2": dj["form"], "s2": s2,
                                  "cl2": dj["cl"], "tag2": dj["tag"],
                                  "k1": k1, "k2": k2})
    # order: affine, singles sorted, pairs sorted  (already appended in
    # sorted order by construction; re-assert order keys for the record)
    return atoms


def atom_value(a, x):
    k = a["kind"]
    if k == "c":
        return F(1)
    if k == "x1":
        return F(x[0])
    if k == "x2":
        return F(x[1])
    if k == "s":
        (a1, a2, c) = a["form"]
        v = a["s"] * (a1 * x[0] + a2 * x[1] + c)
        return v if v > 0 else F(0)
    # pair
    (a1, a2, c) = a["form1"]
    v1 = a["s1"] * (a1 * x[0] + a2 * x[1] + c)
    v1 = v1 if v1 > 0 else F(0)
    (a1, a2, c) = a["form2"]
    v2 = a["s2"] * (a1 * x[0] + a2 * x[1] + c)
    v2 = v2 if v2 > 0 else F(0)
    return v1 * v2


def atom_sig(a):
    k = a["kind"]
    if k == "c":
        return "A:1"
    if k == "x1":
        return "A:x1"
    if k == "x2":
        return "A:x2"
    if k == "s":
        return "S:%d:%s" % (a["s"], a["form"])
    return "P:%d:%s|%d:%s" % (a["s1"], a["form1"], a["s2"], a["form2"])


def atom_tags(a):
    k = a["kind"]
    if k == "s":
        return [a["tag"]]
    if k == "p":
        return [a["tag1"], a["tag2"]]
    return []


# ------------------------------------------------------------------ solve --

def rref_solve(M, y):
    """Exact Gauss-Jordan RREF, leftmost pivots.  Returns
    (x, pivots) with free vars = 0, or (None, pivots) if the system
    is inconsistent."""
    nr = len(M)
    nc = len(M[0]) if nr else 0
    A = [list(M[i]) + [y[i]] for i in range(nr)]
    piv = []
    r = 0
    for c in range(nc):
        pr = None
        for i in range(r, nr):
            if A[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        pv = A[r][c]
        if pv != 1:
            A[r] = [v / pv for v in A[r]]
        Ar = A[r]
        for i in range(nr):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [aa - f * bb for aa, bb in zip(A[i], Ar)]
        piv.append(c)
        r += 1
        if r == nr:
            break
    for i in range(r, nr):
        if A[i][nc] != 0:
            return None, piv
    x = [F(0)] * nc
    for ri, c in enumerate(piv):
        x[c] = A[ri][nc]
    return x, piv


def grid_points(lo, hi, step):
    n = int((hi - lo) / step)
    return [(lo + i * step, lo + j * step)
            for i in range(n + 1) for j in range(n + 1)]


def expansion_value(x, atoms, p):
    tot = F(0)
    for i, c in enumerate(x):
        if c != 0:
            tot += c * atom_value(atoms[i], p)
    return tot


def minimize_support(atoms, pts, ys, x, deadline):
    """E-FC-b: literal greedy exact removal (only when support > 15).
    Ascending |c|*sup_grid; re-solve over remaining support columns;
    remove first consistent removal.  Wall-clock guard (honest
    incompleteness recorded by caller)."""
    S = [i for i in range(len(x)) if x[i] != 0]
    complete = True
    while True:
        if time.time() > deadline:
            complete = False
            break
        sup = {}
        for i in S:
            sup[i] = max(abs(atom_value(atoms[i], p)) for p in pts)
        cands = sorted(S, key=lambda i: (abs(x[i]) * sup[i], i))
        removed = False
        for i in cands:
            S2 = [j for j in S if j != i]
            M2 = [[atom_value(atoms[j], p) for j in S2] for p in pts]
            x2, _ = rref_solve(M2, ys)
            if x2 is not None:
                xnew = [F(0)] * len(atoms)
                for k2, j in enumerate(S2):
                    xnew[j] = x2[k2]
                x = xnew
                S = [j for j in S2 if x[j] != 0]
                removed = True
                break
        if not removed:
            break
    return x, S, complete


# ----------------------------------------------------------------- record --

def analyze_net(cls, name, net, extra):
    t0 = time.time()
    rec = {"class": cls, "name": name, "params": extra}
    rep = reps.build(net)
    region = rep["region"]
    walls = [tuple(w) for w in region["walls"]]
    rec["M_cert"] = str(rep["M"])
    rec["walls"] = [str(w) for w in walls]
    rec["pieces"] = region["pieces"]
    rec["ops_net"] = rep["ops_net"]
    rec["bytes_net"] = rep["bytes_net"]
    rec["ops_region"] = reps.ops_region(walls)
    rec["bytes_region"] = reps.bytes_region(region["terms"], walls)

    # G-1 (frozen tables, asserted where registered)
    if name in FROZEN_G1 or cls == "family":
        key = "family" if cls == "family" else name
        exp = FROZEN_G1[key]
        assert rep["region"]["pieces"] == exp["pieces"], (name, "pieces")
        assert walls == [tuple(w) for w in exp["walls"]], (name, "walls")
        assert len(region["table"]) == exp["table"], (name, "table")
        rec["g1"] = "PASS"
    else:
        rec["g1"] = "n/a"

    wall_set = set(walls)
    forms_all = dedup_forms(library_forms(net))
    cls_all = {d["cl"] for d in forms_all}
    unmatched = [w for w in walls if w not in cls_all]
    rec["unmatched_walls"] = [str(w) for w in unmatched]
    rec["n_forms_full"] = len(forms_all)

    kept = [d for d in forms_all if d["cl"] in wall_set]
    rec["n_forms_matched"] = len(kept)

    dead_rows = [j for j in range(net.sizes[2])
                 if net.layers[2][0][0][j] == 0]
    rec["dead_rows"] = dead_rows

    pts = grid_points(F(-4), F(4), F(1, 2))
    ys = [reps.net_eval(net, p) for p in pts]

    stage = "pruned"
    atoms = build_atoms(kept)
    M = [[atom_value(a, p) for a in atoms] for p in pts]
    x, piv = rref_solve(M, ys)
    if x is None:
        stage = "full"
        atoms = build_atoms(forms_all)
        M = [[atom_value(a, p) for a in atoms] for p in pts]
        x, piv = rref_solve(M, ys)
    rec["stage"] = stage
    rec["n_atoms"] = len(atoms)

    if x is None:
        rec["consistent"] = False
        rec["support"] = None
        rec["note"] = "P-FC-1 FAIL: no exact solution (even E-FC-a full)"
        return rec, None, None, time.time() - t0, None

    # held-out verification (G-2)
    step_held = F(1, 2) if SMOKE else F(1, 4)
    held = grid_points(F(-4), F(4), step_held)
    fails_eval, route_mismatch_in, route_mismatch_out, route_none = [], 0, 0, 0
    Mcert = rep["M"]
    for p in held:
        got = expansion_value(x, atoms, p)
        want = reps.net_eval(net, p)
        if got != want:
            fails_eval.append((str(p[0]), str(p[1]), str(got), str(want)))
            continue
        rt = reps.route_eval(net, rep, p)
        if rt is None:
            route_none += 1
        elif rt != want:
            if abs(p[0]) <= Mcert and abs(p[1]) <= Mcert:
                route_mismatch_in += 1
            else:
                route_mismatch_out += 1
    rec["held_points"] = len(held)
    rec["fails_eval"] = fails_eval[:10]
    rec["n_fails_eval"] = len(fails_eval)
    rec["route_none"] = route_none
    rec["route_mismatch_in_certified"] = route_mismatch_in
    rec["route_mismatch_outside_certified"] = route_mismatch_out
    if fails_eval and stage == "pruned":
        # E-FC-a: escalate to the full library and re-verify
        stage = "full-escalated-heldout"
        atoms = build_atoms(forms_all)
        M = [[atom_value(a, p) for a in atoms] for p in pts]
        x, piv = rref_solve(M, ys)
        if x is not None:
            fails2 = []
            for p in held:
                if expansion_value(x, atoms, p) != reps.net_eval(net, p):
                    fails2.append(str(p))
            rec["escalated_heldout_fails"] = len(fails2)
            if fails2:
                x = None
        else:
            rec["escalated_heldout_fails"] = None
            x = None
        rec["stage"] = stage
    if x is None:
        rec["consistent"] = False
        rec["support"] = None
        return rec, None, None, time.time() - t0, None

    # support + minimization
    support = [i for i in range(len(x)) if x[i] != 0]
    rec["rref_support"] = len(support)
    minimized = False
    if len(support) > 15:
        x, support, comp = minimize_support(atoms, pts, ys, x,
                                            time.time() + 600)
        rec["minimization_complete"] = comp
        minimized = True
    rec["minimized"] = minimized
    rec["support"] = len(support)

    # costs
    n_s = sum(1 for i in support if atoms[i]["kind"] == "s")
    n_p = sum(1 for i in support if atoms[i]["kind"] == "p")
    aff_used = any(atoms[i]["kind"] in ("c", "x1", "x2") and x[i] != 0
                   for i in range(3))
    rec["support_singles"] = n_s
    rec["support_pairs"] = n_p
    rec["affine_used"] = aff_used
    ops_atom = (4 if aff_used else 0) + 8 * n_s + 15 * n_p
    forms_used = set()
    for i in support:
        a = atoms[i]
        if a["kind"] == "s":
            forms_used.add(a["form"])
        elif a["kind"] == "p":
            forms_used.add(a["form1"])
            forms_used.add(a["form2"])
    bytes_dedup = 16 * (3 + 3 * len(forms_used) + n_s + n_p) + 8
    bytes_naive = 16 * (3 + (4 * n_s + 7 * n_p)) + 8
    rec["ops_atom"] = ops_atom
    rec["bytes_atom_dedup"] = bytes_dedup
    rec["bytes_atom_naive"] = bytes_naive

    # dead-row structural-zero check (P-FC-2)
    defg = 0
    for i in support:
        tags = atom_tags(atoms[i])
        if any(("L2:%d:" % j) in t or ("L3" in t and j in
                [int(u) for u in t.split("(")[1].split(")")[0].split(", ")])
               for t in tags for j in dead_rows):
            defg += 1
    rec["dead_row_atoms_used"] = defg

    # expansion record (P-FC-5)
    items = sorted((atom_sig(atoms[i]), str(x[i])) for i in support)
    rec["expansion"] = items
    rec["expansion_hash"] = hashlib.sha1(
        "|".join("%s=%s" % kv for kv in items).encode()).hexdigest()

    # per-point decomposition (P-FC-4)
    decomp = []
    for p in DECOMP_PTS:
        contrib = [(atom_sig(atoms[i]), str(x[i]),
                    str(x[i] * atom_value(atoms[i], p)))
                   for i in support]
        tot = sum(x[i] * atom_value(atoms[i], p) for i in support)
        decomp.append({"pt": [str(p[0]), str(p[1])],
                       "contributions": contrib,
                       "sum": str(tot),
                       "f": str(reps.net_eval(net, p)),
                       "exact": tot == reps.net_eval(net, p)})
    rec["decomposition"] = decomp
    rec["decomp_all_exact"] = all(d["exact"] for d in decomp)

    rec["consistent"] = True
    rec["seconds"] = round(time.time() - t0, 2)
    return rec, x, atoms, time.time() - t0, rep


# ------------------------------------------------------------------- main --

def main():
    t0 = time.time()
    nets = universe()
    print("universe: %d nets (smoke=%s)" % (len(nets), SMOKE))
    records = []
    for idx, (cls, name, net, extra) in enumerate(nets):
        dt = 0.0
        try:
            rec, x, atoms, dt, rep = analyze_net(cls, name, net, extra)
        except Exception as exc:                     # preserve + continue
            import traceback
            rec = {"class": cls, "name": name, "ERROR": repr(exc),
                   "trace": traceback.format_exc()[-2000:]}
            print("[%d] %s/%s ERROR %r (%.1fs)" % (idx, cls, name, exc, dt))
            records.append(rec)
            continue
        tag = "" if rec.get("consistent", False) else "  <-- INCONSISTENT"
        print("[%d] %s/%s stage=%s support=%s ops_atom=%s bytes=%s "
              "walls=%s %.1fs%s"
              % (idx, cls, name, rec.get("stage"), rec.get("support"),
                 rec.get("ops_atom"), rec.get("bytes_atom_dedup"),
                 len(rec.get("walls", [])), dt, tag))
        records.append(rec)

    # ---- summary + prediction adjudication -----------------------------
    ok = [r for r in records if r.get("consistent")]
    bad = [r for r in records if not r.get("consistent", False)]
    print("\n=== SUMMARY ===")
    print("total %d | consistent %d | INCONSISTENT %d"
          % (len(records), len(ok), len(bad)))
    if bad:
        print("P-FC-1 FAILURES:", [(r["class"], r["name"]) for r in bad])
    for cls in ("family", "six", "random"):
        sub = [r for r in ok if r["class"] == cls]
        if not sub:
            continue
        sups = sorted(r["support"] for r in sub)
        hashes = {r["expansion_hash"] for r in sub}
        print("%s: n=%d supports min=%s med=%s max=%s distinct=%d "
              "ops_atom med=%s"
              % (cls, len(sub), sups[0], sups[len(sups) // 2], sups[-1],
                 len(hashes),
                 sorted(r["ops_atom"] for r in sub)[len(sub) // 2]))
    rnd = [r for r in ok if r["class"] == "random"]
    if rnd:
        print("P-FC-3 randoms ops_atom>=24: %d/%d"
              % (sum(1 for r in rnd if r["ops_atom"] >= 24), len(rnd)))
        print("P-FC-2 randoms support<=15: %d/%d"
              % (sum(1 for r in rnd if r["support"] <= 15), len(rnd)))
    print("P-FC-4 decomposition exact everywhere: %s"
          % all(r.get("decomp_all_exact") for r in ok))
    print("route mismatches inside certified boxes: %d"
          % sum(r.get("route_mismatch_in_certified", 0) for r in ok))
    fam = [r for r in ok if r["class"] == "family"]
    six = [r for r in ok if r["class"] == "six"]
    core = fam + six
    if core:
        print("P-FC-5 core-414 distinct expansions: %d"
              % len({r["expansion_hash"] for r in core}))
    print("total wall-clock: %.1f s" % (time.time() - t0))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "results.json")
    with open(out, "w") as fh:
        json.dump(records, fh, indent=1)
    print("wrote", out)


if __name__ == "__main__":
    main()
