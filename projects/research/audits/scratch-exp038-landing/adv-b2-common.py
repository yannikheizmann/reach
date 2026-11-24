#!/usr/bin/env python3
"""Shared exact-arithmetic machinery for the adversarial B2 audit
(lambda74). INDEPENDENT of the orchestrator's b2-*.py: own exact
solver WITH certificate extraction, own generic non-collinear sample
builder, own external-family builders. fractions everywhere; seconds
scale only. Run this file directly for built-in self-tests."""
import importlib.util
from fractions import Fraction as F
from itertools import combinations

FC1_PATH = ("/Users/yannikheizmann/github/research/experiments/"
            "exp-028-hinge-expansions/run_fc1.py")
_spec = importlib.util.spec_from_file_location("fc1_adv", FC1_PATH)
fc1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fc1)

LINES = [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0)]   # x1,x2,x1+x2,x1-x2


def mkform(t):
    a1, a2, c = F(t[0]), F(t[1]), F(t[2])
    return {"form": (a1, a2, c),
            "cl": fc1.reps.canonical_line(a1, a2, c), "tag": "adv"}


def forms():
    return [mkform(t) for t in LINES]


def sigma(v):
    return v if v > 0 else F(0)


# ----------------------------------------------------------------- solver --
def solve_exact(A, t):
    """Exact consistency of A c = t over Q (Gauss-Jordan, row-op tracking).
    Returns dict:
      consistent : bool
      rank      : int
      cert      : (inconsistent only) y with y@A == 0 and y@t == 1 —
                  a SELF-VERIFYING certificate that no coefficient
                  vector fits the sampled data, hence no global
                  representation exists either.
      sol       : (consistent only) particular solution, free vars = 0.
    """
    m, n = len(A), len(A[0])
    assert len(t) == m and all(len(r) == n for r in A)
    M = [list(A[i]) + [t[i]] + [F(1) if i == j else F(0) for j in range(m)]
         for i in range(m)]
    r = 0
    piv_cols = []
    for col in range(n):
        piv = None
        for i in range(r, m):
            if M[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][col]
        M[r] = [v / pv for v in M[r]]
        for i in range(m):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [vi - f * vr for vi, vr in zip(M[i], M[r])]
        piv_cols.append(col)
        r += 1
        if r == m:
            break
    for i in range(r, m):
        if all(v == 0 for v in M[i][:n]) and M[i][n] != 0:
            y = [v / M[i][n] for v in M[i][n + 1:]]
            return {"consistent": False, "rank": r, "cert": y}
    sol = [F(0)] * n
    for idx, col in enumerate(piv_cols):
        sol[col] = M[idx][n]
    return {"consistent": True, "rank": r, "sol": sol}


def verify_cert(A, t, y):
    """Independent re-verification of a non-membership certificate,
    recomputed straight from the raw data."""
    for j in range(len(A[0])):
        assert sum(y[i] * A[i][j] for i in range(len(A))) == 0, ("col", j)
    assert sum(y[i] * t[i] for i in range(len(t))) == 1
    return True


# ---------------------------------------------------------------- samples --
# 8 cones of the 4-line arrangement; boundary rays in angular order.
_RAYS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
_AB = [(1, 1), (2, 1), (1, 3), (3, 2), (4, 5), (2, 7)]   # no 3 collinear


def _pt(A, B, rk, rn):
    return (F(A) * rk[0] + F(B) * rn[0], F(A) * rk[1] + F(B) * rn[1])


def build_samples():
    """64 generic rational points: per cone 6 strictly-interior points
    (no 3 collinear inside a cone) + 2 near-boundary points (small
    rational offset eps off a boundary line, strictly off the line)."""
    pts, meta = [], []
    eps = F(1, 100)
    for k in range(8):
        rk, rn = _RAYS[k], _RAYS[(k + 1) % 8]
        for (A, B) in _AB:
            pts.append(_pt(A, B, rk, rn))
            meta.append((k, "interior"))
        for base in (rk, rn):
            p = (F(base[0]) + eps * (rk[0] + rn[0]),
                 F(base[1]) + eps * (rk[1] + rn[1]))
            pts.append(p)
            meta.append((k, "nearline"))
    return pts, meta


def orch_samples():
    """The orchestrator's original 40-point design (for reproduction
    and disjointness assertion)."""
    base = [(12, 5), (5, 12), (-5, 12), (-12, 5), (-12, -5),
            (-5, -12), (5, -12), (12, -5)]
    S = []
    for (a, b) in base:
        for k in (1, 2, 3):
            S.append((F(a * k), F(b * k)))
        S.append((F(a + b), F(b)))
        S.append((F(a), F(a + b)))
    return S


def sign_patterns(pts):
    return [tuple(1 if v > 0 else -1 for v in (p[0], p[1], p[0] + p[1], p[0] - p[1]))
            for p in pts]


def no3collinear(pts):
    n = len(pts)
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                (ax, ay), (bx, by), (cx, cy) = pts[a], pts[b], pts[c]
                if (bx - ax) * (cy - ay) == (by - ay) * (cx - ax):
                    return False
    return True


# --------------------------------------------------------------- families --
def our_atoms():
    """35 registered atoms via the FROZEN build_atoms."""
    return fc1.build_atoms(forms())


def our_val(a, x):
    return fc1.atom_value(a, (F(x[0]), F(x[1])))


def _lin(fm, s, x):
    (a1, a2, c) = fm["form"]
    return s * (a1 * x[0] + a2 * x[1] + c)


def kmps_pair_atoms():
    """max(s1*li, s2*lj), i<j, all sign variants — NO implicit zero."""
    out = []
    for i, j in combinations(range(4), 2):
        for s1 in (1, -1):
            for s2 in (1, -1):
                out.append({"kind": "m2", "i": i, "j": j,
                            "s1": s1, "s2": s2})
    return out


def kmps_pair_val(a, x, fs):
    return max(_lin(fs[a["i"]], a["s1"], x), _lin(fs[a["j"]], a["s2"], x))


def kmps_full_atoms():
    """Correct KMPS arity<=2 vocabulary over L, repeated-line loophole
    closed: 3 affines + 24 distinct-line pair maxima + 4 same-line
    maxima |l| = max(l,-l)."""
    return ([{"kind": "c"}, {"kind": "x1"}, {"kind": "x2"}]
            + kmps_pair_atoms()
            + [{"kind": "abs", "i": i} for i in range(4)])


def kmps_full_val(a, x, fs):
    k = a["kind"]
    if k == "c":
        return F(1)
    if k == "x1":
        return F(x[0])
    if k == "x2":
        return F(x[1])
    if k == "abs":
        return abs(_lin(fs[a["i"]], 1, x))
    return kmps_pair_val(a, x, fs)


def zeroext_atoms():
    """Orchestrator's Z family: affines + max(0,s*l) singles +
    max(0,s1*li,s2*lj) triples (i<j, all signs)."""
    out = [{"kind": "c"}, {"kind": "x1"}, {"kind": "x2"}]
    for i in range(4):
        for s in (1, -1):
            out.append({"kind": "z1", "i": i, "s": s})
    for i, j in combinations(range(4), 2):
        for s1 in (1, -1):
            for s2 in (1, -1):
                out.append({"kind": "z2", "i": i, "j": j,
                            "s1": s1, "s2": s2})
    return out


def zeroext_val(a, x, fs):
    k = a["kind"]
    if k == "c":
        return F(1)
    if k == "x1":
        return F(x[0])
    if k == "x2":
        return F(x[1])
    if k == "z1":
        return max(F(0), _lin(fs[a["i"]], a["s"], x))
    return max(F(0), _lin(fs[a["i"]], a["s1"], x),
               _lin(fs[a["j"]], a["s2"], x))


# ---------------------------------------------------------------- targets --
def witness(x):
    return max(F(0), F(x[0]), F(x[1]))


def product(x):
    return max(F(0), F(x[0])) * max(F(0), F(x[1]))


# ------------------------------------------------------------ self-tests --
if __name__ == "__main__":
    S, meta = build_samples()
    assert len(S) == 64
    # strictly inside cones: no zero form value anywhere
    assert all(v != 0 for p in S for v in (p[0], p[1], p[0] + p[1], p[0] - p[1]))
    assert len(set(sign_patterns(S))) == 8      # 8 distinct cones covered
    for k in range(8):
        inner = [p for p, (kk, ty) in zip(S, meta) if kk == k and ty == "interior"]
        assert len(inner) == 6 and no3collinear(inner)
        near = [p for p, (kk, ty) in zip(S, meta) if kk == k and ty == "nearline"]
        assert len(near) == 2
    assert not (set(S) & set(orch_samples())), "overlap with orchestrator design"
    # solver self-test 1: known-consistent (random combination of our atoms)
    ats = our_atoms()
    assert len(ats) == 35
    tgt = lambda x: F(3) * our_val(ats[4], x) - our_val(ats[10], x) + F(2)
    A = [[our_val(a, x) for a in ats] for x in S]
    t = [tgt(x) for x in S]
    res = solve_exact(A, t)
    assert res["consistent"] is True
    for x in [(F(7, 3), F(-5, 11)), (F(-13, 4), F(9, 17)), (F(101, 7), F(2, 9))]:
        assert sum(c * our_val(a, x) for c, a in zip(res["sol"], ats)) == tgt(x)
    # solver self-test 2: known-inconsistent + certificate
    res2 = solve_exact([[F(1)], [F(1)]], [F(0), F(1)])
    assert res2["consistent"] is False
    assert verify_cert([[F(1)], [F(1)]], [F(0), F(1)], res2["cert"])
    print("adv-b2-common self-tests: ALL PASS (64 samples = 8 cones x "
          "(6 interior non-collinear + 2 nearline), solver + certificate OK)")
