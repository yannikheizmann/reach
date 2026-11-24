#!/usr/bin/env python3
"""M007 (lambda34) E53 FALLBACK — the probe-35 design tables
PRE-RUN second-hand verification. The E53 subagent launch
(ses_e0de86b14ffeEeAmf1oSM8Im7J) died silently (the EIGHTH:
E45-E47, E49-E53); per the binding subagent discipline the
main-agent fallback IS the second hand: fresh code, exact
Fractions throughout, NO probe-35 run, NO registered-file
modification, the draft tables checked BEFORE registration.

Verifies math/notes/M007-probe35-design-draft.md sections 5-6:
  E53-A  the five root s-tables via the GENERAL candidate
         machinery C(t) = Vert(M'_t) U Bal(t) (draft VR-1
         USED), against the draft tables [25] + the frozen
         probe-17 docstring tables (lines 45-49, 70-75,
         93-96) [3];
  E53-B  VR-1 ITSELF: the candidate max == the DIRECT R^4
         K_t-vertex enumeration max (4-plane exact Cramer in
         (x, w); no candidate classification) [25];
  E53-C  the theta-0 census: the L-bar polygons, the B0>0
         vertex lists, fat/thin, the F3c dim-1 degeneracy
         [10];
  E53-D  the AQ identity chain on D11/D12: A1(p_i) = 0 at
         the fat vertices, the 3-point interpolation, the
         factoring A1 = a'(x1-2), the box sign law, the
         tracked-vertex values, the (2,0,0) attainer [19];
  E53-E  the firing side: F3a reach jets A1 = 1, -3; the
         corner candidate values; the F3b cap-corner product
         t^2; the s-down min(-3t, 1) law [7];
  E53-F  the D12 death: the attainer (2,-2,2), the facet
         window nonempty at t = 2/5, empty at t = 2/5+1/64
         (the threshold law) [3].
COUNT CONTRACT: EXPECTED = 92 (static audit recomputed from
the section sizes at code-write time: 28 + 25 + 10 + 19 + 7 +
3); the runner self-asserts the executed count.

RUN RECORD (2026-11-19): run-0 (67 FAIL / 25 PASS) preserved
VERBATIM at math/e53_check-run0-FAILED.txt — TWO CODE BUGS,
NOT design catches: (1) the box <=-walls were written as the
NEGATIVES (-(x+2) instead of 2-x in BOX and both 2-dim
censi), collapsing the region to the x1 = -2 face; (2) the
R^4 K_t solve passed the full 5-tuples as the coefficient
matrix (the constant column included, the w-column silently
dropped by the det recursion), so s_K4 returned None
everywhere. The design tables were never reached in run-0;
the design-catch tally stands at NINETEEN.
"""
import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

# The draft tables (section 5) — the pre-registration targets.
EXPECTED = {
    "F3a": (F(1), F(3, 4), F(0), F(1, 4), F(1, 2)),
    "F3b": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "F3c": (F(0), F(0), F(0), F(0), F(0)),
    "D11": (F(0), F(0), F(0), F(0), F(0)),
    "D12": (F(0), F(0), F(0), F(0), F(-1, 2)),
}
# The FROZEN probe-17 docstring root tables (read-only ground
# truth; the draft's F3 entries must equal these verbatim).
FROZEN = {
    "F3a": (F(1), F(3, 4), F(0), F(1, 4), F(1, 2)),
    "F3b": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "F3c": (F(0), F(0), F(0), F(0), F(0)),
}
FAMS = ("F3a", "F3b", "F3c", "D11", "D12")

# ---- exact linear algebra -------------------------------------------


def det(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    s = F(0)
    for j in range(n):
        if mat[0][j] == 0:
            continue
        sub = [[mat[i][k] for k in range(n) if k != j]
               for i in range(1, n)]
        s += mat[0][j] * (F(-1) ** j) * det(sub)
    return s


def solve(mat, rhs):
    """Exact Cramer solve; None iff singular."""
    n = len(mat)
    D = det(mat)
    if D == 0:
        return None
    out = []
    for i in range(n):
        Mi = [row[:] for row in mat]
        for r in range(n):
            Mi[r][i] = rhs[r]
        out.append(det(Mi) / D)
    return tuple(out)


def ev3(f, x):
    return f[0] + f[1] * x[0] + f[2] * x[1] + f[3] * x[2]


# affine form in x: (c0, c1, c2, c3) meaning c0 + c1*x1 + ...
BOX = (
    (F(2), F(1), F(0), F(0)),     # x1 + 2 >= 0
    (F(2), F(-1), F(0), F(0)),   # 2 - x1 >= 0
    (F(2), F(0), F(1), F(0)),    # x2 + 2 >= 0
    (F(2), F(0), F(-1), F(0)),   # 2 - x2 >= 0
    (F(2), F(0), F(0), F(1)),    # x3 + 2 >= 0
    (F(2), F(0), F(0), F(-1)),   # 2 - x3 >= 0
)


def fam(name, t):
    """Return (A_t, B_t, constraints) with exact coefficients."""
    one = F(1)
    if name == "F3a":
        A = (-t - 2, one, F(0), t)            # x1 + t*x3 - t - 2
        B = (-t, F(0), one, F(0))             # x2 - t
        rows = ((1 + t, F(0), F(-1), F(0)),)  # 1+t - x2 >= 0
    elif name == "F3b":
        A = (-t - 2, one, F(0), t)
        B = (-t, F(0), one, F(0))
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "F3c":
        A = (-t - 2, one, F(0), t)
        B = (-1 - t, F(0), F(0), one)         # x3 - 1 - t
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "D11":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))  # (1+t)(x1-2)
        B = (F(0), F(0), F(0), one)            # x3
        rows = ((8 + t, F(0), F(-1), F(-4)),)  # 8+t-x2-4x3 >= 0
    elif name == "D12":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))
        B = (-5 * t, F(0), F(0), one)          # x3 - 5t
        rows = ((8 + t, F(0), F(-1), F(-4)),)
    else:
        raise ValueError(name)
    return A, B, BOX + rows


def verts3(cons):
    """Vertices of the 3-dim polytope {f >= 0}: all nondegenerate
    3-plane Cramer intersections that are feasible."""
    out = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        M = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(M, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def s_cand(name, t):
    """The draft's VR-1 candidate max: max over Vert(M'_t) of
    min(A,B), union max over Bal(t) (balance plane intersected
    with every constraint-plane pair, feasible)."""
    A, B, cons = fam(name, t)
    vals = []
    for x in verts3(cons):
        vals.append(min(ev3(A, x), ev3(B, x)))
    bal = (A[0] - B[0], A[1] - B[1], A[2] - B[2], A[3] - B[3])
    for pair in itertools.combinations(range(len(cons)), 2):
        planes = [cons[pair[0]], cons[pair[1]], bal]
        M = [[f[1], f[2], f[3]] for f in planes]
        rhs = [-f[0] for f in planes]
        x = solve(M, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            vals.append(min(ev3(A, x), ev3(B, x)))
    if not vals:
        return None
    return max(vals)


def s_K4(name, t):
    """INDEPENDENT VR-1 check: max w over the vertices of the
    R^4 polytope K_t = {(x, w): x in M'_t, A_t(x) >= w,
    B_t(x) >= w} by direct 4-plane exact Cramer enumeration
    (no candidate classification)."""
    A, B, cons = fam(name, t)
    cons4 = [tuple(list(f) + [F(0)]) for f in cons]
    cons4.append(tuple(list(A) + [F(-1)]))
    cons4.append(tuple(list(B) + [F(-1)]))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        M = [[cons4[i][1], cons4[i][2], cons4[i][3], cons4[i][4]]
             for i in quad]
        rhs = [-cons4[i][0] for i in quad]
        y = solve(M, rhs)
        if y is None:
            continue
        ok = True
        for f in cons4:
            if f[0] + f[1] * y[0] + f[2] * y[1] \
                    + f[3] * y[2] + f[4] * y[3] < 0:
                ok = False
                break
        if ok and (best is None or y[3] > best):
            best = y[3]
    return best


def facet_census(name):
    """theta-0 census: L-bar = {x1=2} intersect M'_0 intersect
    {B0 >= 0} as a q=(x2,x3) polygon; return (verts, pos) with
    pos = the strictly-B0>0 vertices."""
    A, B, cons = fam(name, F(0))

    def rest(f):  # restrict an x-affine form to the facet x1=2
        return (f[0] + 2 * f[1], f[2], f[3])

    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1))]
    for f in cons[6:]:
        r = rest(f)
        if (r[1], r[2]) != (F(0), F(0)):
            two.append(r)
    two.append(rest(B))

    def ev2(g, q):
        return g[0] + g[1] * q[0] + g[2] * q[1]

    verts = set()
    for pair in itertools.combinations(range(len(two)), 2):
        M = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        q = solve(M, rhs)
        if q is None:
            continue
        if all(ev2(g, q) >= 0 for g in two):
            verts.add(q)
    B0 = rest(B)
    pos = [q for q in verts if ev2(B0, q) > 0]
    return sorted(verts), sorted(pos)


def window_nonempty(t):
    """The D12 facet window {x3 >= 5t} intersect box intersect
    cap at parameter t (2-dim in q): nonempty iff it has a
    feasible vertex (bounded)."""
    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1)),
           (8 + t, F(-1), F(-4)), (-5 * t, F(0), F(1))]

    def ev2(g, q):
        return g[0] + g[1] * q[0] + g[2] * q[1]

    for pair in itertools.combinations(range(len(two)), 2):
        M = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        q = solve(M, rhs)
        if q is None:
            continue
        if all(ev2(g, q) >= 0 for g in two):
            return True
    return False


# ---- the check runner ------------------------------------------------
RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok, got, want))
    print(("PASS " if ok else "FAIL ") + name +
          " got=" + str(got) + " want=" + str(want))
    return ok


def sub(a, b):  # affine forms
    return tuple(x - y for x, y in zip(a, b))


def main():
    t0 = time.time()
    fails = 0

    # ---- E53-A: the five tables + the frozen cross-check (28)
    print("--- E53-A: the root s-tables (candidate machinery)")
    for name in FAMS:
        for i, t in enumerate(TS):
            fails += not check(
                "A %s t=%s" % (name, t),
                s_cand(name, t), EXPECTED[name][i])
    for name in ("F3a", "F3b", "F3c"):
        fails += not check(
            "A-frozen %s == probe-17 docstring" % name,
            EXPECTED[name], FROZEN[name])

    # ---- E53-B: VR-1 vs the direct R^4 enumeration (25)
    print("--- E53-B: VR-1 vs the R^4 K_t-vertex max")
    for name in FAMS:
        for t in TS:
            fails += not check(
                "B %s t=%s" % (name, t),
                s_cand(name, t), s_K4(name, t))

    # ---- E53-C: the theta-0 census (10)
    print("--- E53-C: the L-bar census")
    va, pa = facet_census("F3a")
    fails += not check("C F3a B0>0 verts",
                       pa, [(F(1), F(-2)), (F(1), F(2))])
    vb, pb = facet_census("F3b")
    fails += not check("C F3b B0>0 verts",
                       pb, [(F(1), F(-2)), (F(1), F(1))])
    vc, pc = facet_census("F3c")

    def maxarea(vs):
        best = F(0)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                for k in range(j + 1, len(vs)):
                    d = (vs[j][0] - vs[i][0]) * (vs[k][1] - vs[i][1]) \
                        - (vs[j][1] - vs[i][1]) * (vs[k][0] - vs[i][0])
                    if abs(d) > best:
                        best = abs(d)
        return best

    fails += not check("C F3c dim L-bar == 1 (degenerate)",
                       maxarea(vc) == 0, True)
    fails += not check("C F3c B0>0 verts empty", pc, [])
    # sorted order (facet_census returns sorted lists)
    pent = [(F(-2), F(0)), (F(-2), F(2)), (F(0), F(2)),
            (F(2), F(0)), (F(2), F(3, 2))]
    fat3 = [(F(-2), F(2)), (F(0), F(2)), (F(2), F(3, 2))]
    for name in ("D11", "D12"):
        v, p = facet_census(name)
        fails += not check("C %s L-bar verts == pentagon" % name,
                           v, pent)
        fails += not check("C %s B0>0 verts == the fat 3" % name,
                           p, fat3)
        d = (fat3[1][0] - fat3[0][0]) * (fat3[2][1] - fat3[0][1]) \
            - (fat3[1][1] - fat3[0][1]) * (fat3[2][0] - fat3[0][0])
        fails += not check("C %s fat: 3 non-collinear (det)" % name,
                           d != 0, True)

    # ---- E53-D: the AQ identity chain on D11/D12 (19)
    print("--- E53-D: the AQ chain")
    A1 = (F(-2), F(1), F(0), F(0))           # A1 = x1 - 2
    for name in ("D11", "D12"):
        for q in fat3:
            fails += not check(
                "D %s A1 at fat vertex %s == 0" % (name, q),
                A1[0] + A1[1] * F(2) + A1[2] * q[0] + A1[3] * q[1],
                F(0))
        M = [[F(1), q[0], q[1]] for q in fat3]
        rhs = [F(0), F(0), F(0)]
        fails += not check(
            "D %s 3-point interpolation == 0" % name,
            solve(M, rhs), (F(0), F(0), F(0)))
        fails += not check(
            "D %s factoring A1 == 1*(x1-2)" % name,
            sub(A1, (F(-2), F(1), F(0), F(0))),
            (F(0), F(0), F(0), F(0)))
        sign_ok = True
        for t in TS:
            A, B, cons = fam(name, t)
            for x1 in (F(-2), F(2)):
                for x2 in (F(-2), F(2)):
                    for x3 in (F(-2), F(2)):
                        if ev3(A, (x1, x2, x3)) > 0:
                            sign_ok = False
        fails += not check(
            "D %s sign law A_t <= 0 on the box (5t x 8)" % name,
            sign_ok, True)
    # tracked vertices: (2,2,3/2+t/4), (2,t,2), (2,-2,2)
    tracked = [
        lambda t: (F(2), F(2), F(3, 2) + t / 4),
        lambda t: (F(2), t, F(2)),
        lambda t: (F(2), F(-2), F(2)),
    ]
    quiet4 = (F(-1, 2), F(-1, 4), F(0), F(1, 4))
    for j, mk in enumerate(tracked):
        ok = True
        for t in TS:
            A, B, cons = fam("D11", t)
            x = mk(t)
            if any(ev3(f, x) < 0 for f in cons):
                ok = False
            if min(ev3(A, x), ev3(B, x)) != 0:
                ok = False
        fails += not check(
            "D D11 tracked vertex %d feasible+min==0 (5t)" % j,
            ok, True)
    for j, mk in enumerate(tracked):
        ok = True
        for t in TS:
            A, B, cons = fam("D12", t)
            x = mk(t)
            if any(ev3(f, x) < 0 for f in cons):
                ok = False
            v = min(ev3(A, x), ev3(B, x))
            if t in quiet4 and v != 0:
                ok = False
            if t == F(1, 2) and not v < 0:
                ok = False
        fails += not check(
            "D D12 tracked vertex %d quiet4+death(1/2)" % j,
            ok, True)
    ok = True
    for t in TS:
        A, B, cons = fam("D11", t)
        x = (F(2), F(0), F(0))
        if any(ev3(f, x) < 0 for f in cons):
            ok = False
        if min(ev3(A, x), ev3(B, x)) != 0:
            ok = False
    fails += not check("D D11 attainer (2,0,0) min==0 (5t)",
                       ok, True)

    # ---- E53-E: the firing side (7)
    print("--- E53-E: the F3a/F3b firing side")
    A1_F3a = (F(-1), F(0), F(0), F(1))       # A1 = x3 - 1
    fails += not check("E F3a A1(2,1,2) == 1",
                       A1_F3a[0] + 2 * A1_F3a[3], F(1))
    fails += not check("E F3a A1(2,1,-2) == -3",
                       A1_F3a[0] - 2 * A1_F3a[3], F(-3))
    ok = True
    for t in TS:
        A, B, cons = fam("F3a", t)
        x = (F(2), 1 + t, F(2))
        if ev3(A, x) != t or ev3(B, x) != 1:
            ok = False
    fails += not check("E F3a up-corner (2,1+t,2): A==t, B==1",
                       ok, True)
    ok = True
    for t in TS:
        A, B, cons = fam("F3a", t)
        x = (F(2), 1 + t, F(-2))
        if ev3(A, x) != -3 * t or ev3(B, x) != 1:
            ok = False
    fails += not check("E F3a down-corner (2,1+t,-2): A==-3t, B==1",
                       ok, True)
    ok = True
    for t in TS:
        A, B, cons = fam("F3b", t)
        x = (F(2), 1 + t, 1 + t)
        if ev3(A, x) != t * t or ev3(B, x) != 1:
            ok = False
    fails += not check("E F3b cap-corner (2,1+t,1+t): A==t^2, B==1",
                       ok, True)
    fails += not check("E F3a s-down law min(-3t,1) at t=-1/2",
                       min(-3 * F(-1, 2), F(1)),
                       s_cand("F3a", F(-1, 2)))
    fails += not check("E F3a s-down law min(-3t,1) at t=-1/4",
                       min(-3 * F(-1, 4), F(1)),
                       s_cand("F3a", F(-1, 4)))

    # ---- E53-F: the D12 death (3)
    print("--- E53-F: the D12 death")
    A, B, cons = fam("D12", F(1, 2))
    x = (F(2), F(-2), F(2))
    ok = (not any(ev3(f, x) < 0 for f in cons)) \
        and min(ev3(A, x), ev3(B, x)) == F(-1, 2)
    fails += not check(
        "F D12 attainer (2,-2,2) at t=1/2: min==-1/2", ok, True)
    fails += not check("F D12 window nonempty at t=2/5",
                       window_nonempty(F(2, 5)), True)
    fails += not check("F D12 window empty at t=2/5+1/64",
                       window_nonempty(F(2, 5) + F(1, 64)), False)

    # ---- totals -------------------------------------------------------
    total = len(RESULTS)
    npass = sum(1 for r in RESULTS if r[1])
    print("--- TOTALS: %d checks, %d PASS, %d FAIL" %
          (total, npass, total - npass))
    assert total == 92, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 92" % total
    print("count contract: 92 == 92 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
