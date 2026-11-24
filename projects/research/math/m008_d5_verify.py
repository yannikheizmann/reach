#!/usr/bin/env python3
"""M008 run-3 FIRST-HAND VERIFICATION (written pre-run-result,
2026-11-18; run output = m008_d5_scanner-run3.txt).

Independent checks of the two registered D5-B geometries at
c = 2, WITHOUT the run-1 machinery:

V3-A: parent (1,0,0,0,0,1) — own exact vertex enumeration of
   the 16-constraint region (C(16,5) solves) -> the single
   vertex (2,0,0,0,0); tight set {bx1n, u1..u4, u5}; the
   inward normals are the SIMPLEX-6 {−e1..−e5, (1,..,1)};
   own nullspace argument: strictly positive dependence on all
   6 (witness), and every 5-subset has nullity 0 (no
   dependence) -> minimal, rank 5, nulldim 1.

V3-B: the z-replacement path ('T',(1,1,0,0,0,1),(0,)) — own
   enumeration of the 17-constraint region -> the single
   vertex (0,2,0,0,0); tight set {u0, z0, bx2n, u2, u3, u4,
   u5}; {u0, z0} an opposed pair; ONLY the z-side 6-subset
   has a strictly positive dependence (the u0-side nullspace
   argument kills it: coordinate 1 forces mu = 0) -> exactly
   one minimal certificate {z0, bx2n, u2, u3, u4, u5}.

Then cross-check both against the machinery's analyze()
certificates (ids + attrs (5,6,True,1)).

Exact Fractions; CPU-only; no randomness.  Output preserved
in m008_d5_scanner-run3-verify.txt.
"""

import importlib.util
import itertools
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
D = 5


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("m008run1", os.path.join(HERE, "m008_d3_scanner.py"))
S5 = _load("m008run3", os.path.join(HERE, "m008_d5_scanner.py"))


def solve_n(rows, rhs, n):
    """Exact n x n solve; None if singular (Gauss-Jordan)."""
    A = [[F(v) for v in r] + [F(rhs[i])]
         for i, r in enumerate(rows)]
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


def nullspace(rows):
    """Exact nullspace (basis of F^m) of the m x n matrix
    `rows` (m row vectors of length n): Gaussian elimination
    on the transpose-free form; returns list of basis vectors
    of length n."""
    m = len(rows)
    n = len(rows[0])
    A = [[F(v) for v in r] for r in rows]
    pivots = []
    r = 0
    for col in range(n):
        piv = None
        for r2 in range(r, m):
            if A[r2][col] != 0:
                piv = r2
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        A[r] = [v / pv for v in A[r]]
        for r2 in range(m):
            if r2 != r and A[r2][col] != 0:
                fac = A[r2][col]
                A[r2] = [A[r2][c] - fac * A[r][c]
                         for c in range(n)]
        pivots.append(col)
        r += 1
        if r == m:
            break
    free = [c for c in range(n) if c not in pivots]
    basis = []
    for fc in free:
        v = [F(0)] * n
        v[fc] = F(1)
        for i, pc in enumerate(pivots):
            v[pc] = -A[i][fc]
        basis.append(tuple(v))
    return basis


def strictly_positive_dependence(vectors):
    """True iff some mu > 0 (all coordinates) has
    sum mu_i v_i = 0 — i.e. 0 in relint conv(vectors).
    The dependence mu is the (left) nullspace of the matrix
    whose rows are the vectors: nullspace of the transpose."""
    m = len(vectors)
    n = len(vectors[0])
    trows = [[vectors[i][j] for i in range(m)] for j in range(n)]
    ns = nullspace(trows)
    if not ns:
        return False, None
    # nullity 1: the dependence is a unique ray (up to sign).
    # For this file's uses nullity is 0 or 1.
    if len(ns) != 1:
        return None, ns
    v = ns[0]
    if all(x > 0 for x in v):
        return True, v
    if all(x < 0 for x in v):
        return True, tuple(-x for x in v)
    return False, v


def vertices(cons):
    """Exact vertex enumeration of {a.x <= b} in R^5."""
    verts = set()
    for combo in itertools.combinations(range(len(cons)), D):
        rows = [cons[i][0] for i in combo]
        rhs = [cons[i][1] for i in combo]
        x = solve_n(rows, rhs, D)
        if x is None:
            continue
        if all(sum(a[k] * x[k] for k in range(D)) <= b
               for (a, b) in cons):
            verts.add(x)
    return sorted(verts)


def box5():
    out = []
    for i in range(D):
        a1 = [F(0)] * D
        a1[i] = F(1)
        out.append((tuple(a1), F(2)))
        out.append((tuple(-x for x in a1), F(2)))
    return out


def e(i):
    v = [F(0)] * D
    v[i] = F(1)
    return tuple(v)


def neg(v):
    return tuple(-x for x in v)


def report_v3a():
    t0 = time.time()
    fails = []
    # mask ('P',(1,0,0,0,0,1)) at c=2: u0>=0, u1..u4<=0,
    # u5>=0 (sum>=2), box.  Written directly in a.x <= b form:
    cons = box5() + [
        (neg(e(0)), F(0)),                 # u0 >= 0
        (e(1), F(0)), (e(2), F(0)),        # u1..u4 <= 0
        (e(3), F(0)), (e(4), F(0)),
        (tuple(-F(1) for _ in range(D)), F(-2)),  # u5 >= 0
    ]
    verts = vertices(cons)
    want = [(F(2), F(0), F(0), F(0), F(0))]
    ok = verts == want
    print(f"V3-A: parent (1,0,0,0,0,1) c=2: own enumeration "
          f"-> {len(verts)} vertex (x1={verts[0][0] if verts else '?'}) "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V3-A vertex set {verts[:3]}")
        return fails
    x = verts[0]
    tight = [(fid, a) for (fid, a, b) in
             [("bx1n", e(0), F(2)), ("u1", e(1), F(0)),
              ("u2", e(2), F(0)), ("u3", e(3), F(0)),
              ("u4", e(4), F(0)),
              ("u5", tuple(-F(1) for _ in range(D)), F(-2))]
             if sum(a[k] * x[k] for k in range(D)) == b]
    ids = tuple(sorted(t[0] for t in tight))
    ok = ids == ("bx1n", "u1", "u2", "u3", "u4", "u5")
    print(f"   tight ids {ids} ({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V3-A tight {ids}")
    # inward normals = neg(a) for the <=-form rows
    W = {"bx1n": neg(e(0)), "u1": neg(e(1)), "u2": neg(e(2)),
         "u3": neg(e(3)), "u4": neg(e(4)),
         "u5": tuple(F(1) for _ in range(D))}
    vs = [W[i] for i in ids]
    pos, mu = strictly_positive_dependence(vs)
    ok = pos and all(x == 1 for x in mu)
    print(f"   strictly positive dependence mu={mu} "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V3-A dependence {mu}")
    mins = []
    for sub in itertools.combinations(range(6), 5):
        p2, _ = strictly_positive_dependence(
            [vs[i] for i in sub])
        mins.append(p2)
    ok = not any(mins)
    print(f"   every 5-subset dependence-free (minimality): "
          f"{mins} ({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V3-A minimality {mins}")
    print(f"   [V3-A done {time.time()-t0:.1f}s]")
    return fails


def report_v3b():
    t0 = time.time()
    fails = []
    # path ('T',(1,1,0,0,0,1),(0,)) at c=2: u0>=0, u1>=0,
    # u2..u4<=0, u5>=0, z0<=0 (x1<=0), box.
    cons = box5() + [
        (neg(e(0)), F(0)),                 # u0 >= 0
        (neg(e(1)), F(0)),                 # u1 >= 0
        (e(2), F(0)), (e(3), F(0)), (e(4), F(0)),
        (tuple(-F(1) for _ in range(D)), F(-2)),  # u5 >= 0
        (e(0), F(0)),                      # z0 = x1 <= 0
    ]
    verts = vertices(cons)
    want = [(F(0), F(2), F(0), F(0), F(0))]
    ok = verts == want
    print(f"V3-B: path ('T',(1,1,0,0,0,1),(0,)) c=2: own "
          f"enumeration -> {len(verts)} vertex "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V3-B vertex set {verts[:3]}")
        return fails
    x = verts[0]
    entries = [("u0", neg(e(0)), F(0)), ("u1", neg(e(1)), F(0)),
               ("u2", e(2), F(0)), ("u3", e(3), F(0)),
               ("u4", e(4), F(0)),
               ("u5", tuple(-F(1) for _ in range(D)), F(-2)),
               ("z0", e(0), F(0)), ("bx2n", e(1), F(2))]
    tight = [(fid, a) for (fid, a, b) in entries
             if sum(a[k] * x[k] for k in range(D)) == b]
    ids = tuple(sorted(t[0] for t in tight))
    ok = ids == ("bx2n", "u0", "u2", "u3", "u4", "u5", "z0")
    print(f"   tight ids {ids} — 7 entries incl. the opposed "
          f"{{u0,z0}} pair ({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V3-B tight {ids}")
    W = {"u0": e(0), "z0": neg(e(0)), "bx2n": neg(e(1)),
         "u2": neg(e(2)), "u3": neg(e(3)), "u4": neg(e(4)),
         "u5": tuple(F(1) for _ in range(D))}
    ok = W["u0"] == neg(W["z0"])
    print(f"   u0/z0 inward normals opposed: "
          f"{W['u0']} vs {W['z0']} ({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append("V3-B opposed pair")
    zside = ["z0", "bx2n", "u2", "u3", "u4", "u5"]
    uside = ["u0", "bx2n", "u2", "u3", "u4", "u5"]
    pz, muz = strictly_positive_dependence([W[i] for i in zside])
    pu, muu = strictly_positive_dependence([W[i] for i in uside])
    ok = pz and (not pu)
    print(f"   z-side 6-subset dependence {muz} (positive: "
          f"{pz}); u-side dependence exists: {pu} "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"V3-B one-sidedness pz={pz} pu={pu}")
    print(f"   [V3-B done {time.time()-t0:.1f}s]")
    return fails


def cross_check():
    t0 = time.time()
    fails = []
    certs, key, attrs, degmiss, st = M.analyze(
        S5.d5_simplex6(F(2)))
    want_a = [("P", (1, 0, 0, 0, 0, 1))]
    mc_a = [c for c in certs if c[0] == "conc"
            and c[1] in want_a]
    ok = (len(mc_a) == 1
          and mc_a[0][2] == ("bx1n", "u1", "u2", "u3", "u4",
                             "u5")
          and attrs[mc_a[0]] == (5, 6, True, 1))
    print(f"cross-check A: machinery cert {mc_a[0] if mc_a else None} "
          f"attrs {attrs[mc_a[0]] if mc_a else None} "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"cross-check A {mc_a}")
    mc_b = [c for c in certs if c[0] == "conc"
            and c[1] == ("T", (1, 1, 0, 0, 0, 1), (0,))]
    ok = (len(mc_b) == 1
          and mc_b[0][2] == ("bx2n", "u2", "u3", "u4", "u5",
                             "z0")
          and attrs[mc_b[0]] == (5, 6, True, 1))
    print(f"cross-check B: machinery cert {mc_b[0] if mc_b else None} "
          f"attrs {attrs[mc_b[0]] if mc_b else None} "
          f"({'PASS' if ok else 'FAIL'})")
    if not ok:
        fails.append(f"cross-check B {mc_b}")
    print(f"   [cross-checks done {time.time()-t0:.1f}s]")
    return fails


def main():
    print("M008 run-3 first-hand verification (2026-11-18)")
    fails = []
    fails += report_v3a()
    print()
    fails += report_v3b()
    print()
    fails += cross_check()
    print()
    if fails:
        print("RESULT: FAIL " + str(fails))
        return 1
    print("RESULT: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
