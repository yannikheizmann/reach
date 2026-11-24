#!/usr/bin/env python3
"""M008 run-2 FIRST-HAND VERIFICATION (post-run, 2026-11-18).

Run-2 itself is ALL PASS (m008_d4_scanner-run2.txt).  Before
recording, two checks:

V1 (machine classification of the 14): at D4-B c=2 the hand
   derivation says the 14 size-5 concs (attrs (4,5,True,1)) are
     4 parent masks        (one-positive sigma_4=1 parents),
     4 t=1 path masks      (same 4 parents; z0 redundant or
                           zero-grad vacuous -> same tight sets),
     3 t=0 path masks      (one-positive parents with s0=0; z0
                           identically 0 -> vacuous -> same
                           tight sets),
     3 t=0 path masks      (two-positive parents with s0=1; the
                           path pinches to a NEW point, e.g.
                           s=(1,1,0,0,1) -> (0,2,0,0), where
                           {u0,z0} is an opposed-proportional
                           pair and only the z0 side pos-spans:
                           z0 REPLACES u0 in the certificate).
   This corrects the registration parenthetical "t=0 paths are
   empty": t=0 at (1,0,0,0,1) is empty, but at the other three
   one-positive parents it is vacuous (not empty), and at the
   three two-positive s0=1 parents it is nonempty and hosts the
   new simplex-5s.

V2 (independent D4-A spot check, wall c=-4, parent (0,0,0)):
   geometry re-derived WITHOUT the run-1 machinery — own vertex
   enumeration (all C(11,4) exact 4x4 solves), own tight set at
   the vertex centroid, own pos-span witness and minimality —
   then cross-checked against the machinery's certificate ids.

Exact Fractions; CPU-only; no randomness.  Output preserved in
m008_d4_scanner-run2-verify.txt.
"""

import importlib.util
import itertools
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("m008run1", os.path.join(HERE, "m008_d3_scanner.py"))
S = _load("m008run2", os.path.join(HERE, "m008_d4_scanner.py"))

ONEPOS = [(1, 0, 0, 0, 1), (0, 1, 0, 0, 1),
          (0, 0, 1, 0, 1), (0, 0, 0, 1, 1)]
TWOPOS_S0 = [(1, 1, 0, 0, 1), (1, 0, 1, 0, 1), (1, 0, 0, 1, 1)]


def parent_ids(s):
    """Expected tight ids at a pinched one-positive parent:
    bx(k)n for the positive coordinate k, u_i for the three
    non-positive u_i, and u4."""
    k = [i for i in range(4) if s[i] == 1][0]
    ids = ["bx%dn" % (k + 1), "u4"]
    ids += ["u%d" % i for i in range(4) if s[i] == 0]
    return tuple(sorted(ids))


def t0_twopos_ids(s):
    """Expected ids at a t=0 two-positive (s0=1) path pinch:
    z0 replaces u0; bx(k)n for the second positive coordinate k;
    u_j for the two non-positive j; u4."""
    k = [i for i in range(1, 4) if s[i] == 1][0]
    ids = ["z0", "bx%dn" % (k + 1), "u4"]
    ids += ["u%d" % i for i in range(4) if s[i] == 0]
    return tuple(sorted(ids))


def expected_14():
    exp = set()
    for s in ONEPOS:
        ids = parent_ids(s)
        exp.add((("P", s), ids))
        exp.add((("T", s, (1,)), ids))
        if s[0] == 0:
            exp.add((("T", s, (0,)), ids))
    for s in TWOPOS_S0:
        exp.add((("T", s, (0,)), t0_twopos_ids(s)))
    return exp


def v1_classify():
    t0 = time.time()
    fails = []
    net = S.d4_simplex5(F(2))
    certs, key, attrs, degmiss, st = M.analyze(net)
    s5 = sorted((c for c in certs if c[0] == "conc"
                 and attrs[c] == (4, 5, True, 1)), key=str)
    print(f"V1: D4-B c=2 size-5 concs: {len(s5)} total "
          f"({len([c for c in s5 if c[1][0] == 'P'])} at P-masks)")
    exp = expected_14()
    got = set()
    for c in s5:
        got.add((c[1], c[2]))
    if got != exp:
        fails.append("V1 classification mismatch")
        for m in sorted(exp - got, key=str):
            print(f"   MISSING expected {m}")
        for m in sorted(got - exp, key=str):
            print(f"   UNEXPECTED {m}")
    else:
        print("   classification matches the hand derivation "
              "4 P + 4 t=1 + 3 t=0(vacuous) + 3 t=0(new) "
              "-> PASS")
    # per-item cross checks
    lists = M.mask_lists(net)
    for s in ONEPOS:
        dim, pts = M.dim_pts(M.to_cons(lists[("P", s)]), 4)
        want_pt = tuple(F(2) if i == [j for j in range(4)
                                       if s[j] == 1][0] else F(0)
                          for i in range(4))
        if dim != 0 or pts != [want_pt]:
            fails.append(f"V1 parent {s}: dim {dim}, pts {pts}")
    n_vac = 0
    for s in ONEPOS:
        if s[0] == 0:
            mz = M.masked_z(net, s)
            if not M.is_zero_grad(mz[0]):
                fails.append(f"V1 z0 not zero-grad at {s}")
            else:
                n_vac += 1
    print(f"   one-positive parents: 4 pinched to dim-0 points; "
          f"z0 zero-grad (vacuous) at {n_vac}/3 expected "
          f"s0=0 parents")
    for idx, s in enumerate(TWOPOS_S0):
        mask = ("T", s, (0,))
        dim, pts = M.dim_pts(M.to_cons(lists[mask]), 4)
        k = [i for i in range(1, 4) if s[i] == 1][0]
        want_pt = tuple(F(2) if i == k else F(0) for i in range(4))
        if dim != 0 or pts != [want_pt]:
            fails.append(f"V1 t0-two-positive {s}: dim {dim}, "
                         f"pts {pts}")
        # the pinch point must make BOTH u0 and z0 tight with
        # opposed inward normals (the opposed-proportional pair)
        cons = lists[mask]
        x = want_pt
        tg = {}
        for (fid, f, sg) in cons:
            val = sg * (sum(f[k2] * x[k2] for k2 in range(4))
                        + f[4])
            if val == 0 and not M.is_zero_grad(f):
                tg[fid] = tuple(sg * f[k2] for k2 in range(4))
        if "u0" not in tg or "z0" not in tg \
                or tg["u0"] != tuple(-v for v in tg["z0"]):
            fails.append(f"V1 t0-two-positive {s}: u0/z0 not an "
                         f"opposed pair: {tg.get('u0')} vs "
                         f"{tg.get('z0')}")
    print(f"   t=0 two-positive paths: 3 pinches to dim-0 "
          f"points, each with the {{u0,z0}} opposed pair and "
          f"the z0-side simplex-5")
    if degmiss:
        fails.append(f"V1 deg_missing: {degmiss[:3]}")
    print(f"   [V1 done {time.time()-t0:.1f}s]")
    return fails


# ---------------------------------------------- V2: independent ----

def solve4(rows, rhs):
    """Exact solve of a 4x4 system; None if singular."""
    A = [[F(v) for v in r] + [F(rhs[i])]
         for i, r in enumerate(rows)]
    n = 4
    for col in range(n):
        piv = None
        for r2 in range(col, n):
            if A[r2][col] != 0:
                piv = r2
                break
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        for r2 in range(n):
            if r2 != col and A[r2][col] != 0:
                fac = A[r2][col] / pv
                for c2 in range(col, n + 1):
                    A[r2][c2] -= fac * A[col][c2]
    return tuple(A[i][n] / A[i][i] for i in range(n))


def v2_wall_minus4():
    t0 = time.time()
    fails = []
    # Hardcoded from the registration semantics (independent of
    # mask_lists/to_cons): mask ('P',(0,0,0)) at c=-4, d=4,
    # entries sigma*f >= 0 written here as a.x <= b.
    cons = [
        ("u0", (1, 0, 0, 0), F(0)),      # u0 = x1 <= 0
        ("u1", (0, 1, 0, 0), F(0)),      # u1 = x2 <= 0
        ("u2", (1, 1, 0, 0), F(-4)),     # x1+x2+4 <= 0
        ("bx1n", (1, 0, 0, 0), F(2)),    # x1 <= 2
        ("bx1p", (-1, 0, 0, 0), F(2)),   # -x1 <= 2 (x1 >= -2)
        ("bx2n", (0, 1, 0, 0), F(2)),
        ("bx2p", (0, -1, 0, 0), F(2)),
        ("bx3n", (0, 0, 1, 0), F(2)),
        ("bx3p", (0, 0, -1, 0), F(2)),
        ("bx4n", (0, 0, 0, 1), F(2)),
        ("bx4p", (0, 0, 0, -1), F(2)),
    ]
    d = 4
    verts = set()
    for combo in itertools.combinations(range(len(cons)), d):
        rows = [cons[i][1] for i in combo]
        rhs = [cons[i][2] for i in combo]
        x = solve4(rows, rhs)
        if x is None:
            continue
        if all(sum(cons[i][1][k] * x[k] for k in range(d))
               <= cons[i][2] for i in range(len(cons))):
            verts.add(x)
    verts = sorted(verts)
    want = sorted((F(-2), F(-2), a, b)
                  for a in (F(-2), F(2)) for b in (F(-2), F(2)))
    ok = verts == want
    print(f"V2: D4-A wall -4 parent (0,0,0): own vertex "
          f"enumeration -> {len(verts)} vertices "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append("V2 vertex set mismatch")
        print(f"   got {verts[:4]}...")
        return fails
    forced = all(v[0] == F(-2) and v[1] == F(-2) for v in verts)
    print(f"   every vertex has x1=x2=-2 -> (convexity) region "
          f"inside the plane {{x1=x2=-2}}; vertices span the "
          f"(x3,x4)-square -> dim 2 "
          f"({'PASS' if forced else 'FAIL'})")
    if not forced:
        fails.append("V2 forcing failed")
    xstar = tuple(sum(v[k] for v in verts) / len(verts)
                  for k in range(d))
    tight = [(fid, a) for (fid, a, b) in cons
             if sum(a[k] * xstar[k] for k in range(d)) == b]
    ids = tuple(sorted(t[0] for t in tight))
    ok = ids == ("bx1p", "bx2p", "u2")
    print(f"   vertex centroid {tuple(str(v) for v in xstar)}; "
          f"tight ids {ids} "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V2 tight set {ids}")
    # inward normals (Wt convention: sigma*grad), pos-span
    # witness, rank, minimality — by hand here
    W = {"bx1p": (1, 0, 0, 0), "bx2p": (0, 1, 0, 0),
         "u2": (-1, -1, 0, 0)}
    wit = [F(1), F(1), F(1)]
    comb = tuple(sum(wit[i] * W[f][k] for i, f in
                     enumerate(("bx1p", "bx2p", "u2")))
                 for k in range(d))
    ok = all(c == 0 for c in comb)
    print(f"   pos-span witness 1*bx1p+1*bx2p+1*u2 (inward) = "
          f"{tuple(str(c) for c in comb)} "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append("V2 witness")
    def negprop(va, vb):
        """True iff vb = lam*va with lam <= 0 (or vb = 0): the
        only way a 2-set has a nontrivial nonneg null combo."""
        lam = None
        for k in range(d):
            if va[k] != 0:
                lam = vb[k] / va[k]
                break
        if lam is None:
            return all(v == 0 for v in vb)
        return (lam <= 0
                and all(lam * va[k] == vb[k] for k in range(d)))

    pair_spans = [negprop(W[fa], W[fb])
                  for fa, fb in itertools.combinations(
                      ("bx1p", "bx2p", "u2"), 2)]
    ok = not any(pair_spans)
    print(f"   each 2-subset pos-spans: {pair_spans} -> "
          f"triple minimal ({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append("V2 minimality")
    # cross-check against the machinery's recorded certificate
    certs, key, attrs, degmiss, st = M.analyze(
        S.d4_extr_lp(F(-4)))
    mc = [c for c in certs if c[0] == "conc"
          and c[1] == ("P", (0, 0, 0))]
    ok = len(mc) == 1 and mc[0][2] == ("bx1p", "bx2p", "u2") \
        and attrs[mc[0]] == (2, 3, True, 1)
    print(f"   machinery cross-check: conc {mc[0] if mc else None}"
          f" attrs {attrs[mc[0]] if mc else None} "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V2 machinery cross-check {mc}")
    print(f"   [V2 done {time.time()-t0:.1f}s]")
    return fails


def main():
    print("M008 run-2 first-hand verification (2026-11-18)")
    fails = []
    fails += v1_classify()
    print()
    fails += v2_wall_minus4()
    print()
    if fails:
        print("RESULT: FAIL " + str(fails))
        return 1
    print("RESULT: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
