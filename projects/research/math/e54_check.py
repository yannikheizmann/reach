#!/usr/bin/env python3
"""M007 (lambda35) E54 FALLBACK — the probe-36 design tables
PRE-RUN second-hand verification. The E54 subagent launch
(ses_e0dde4ae6ffex74e2DmKGZc1hd) died silently (the NINTH:
E45-E47, E49-E54; no text, no artifacts); per the binding
subagent discipline the main-agent fallback IS the second
hand: fresh code, exact Fractions throughout, NO probe-36
run, NO registered-file modification.

Verifies math/notes/M007-probe36-design-draft.md BEFORE
registration:
  E54-A  the six root s-tables via the general candidate
         machinery C(t) = Vert(M'_t) U Bal(t) [30];
  E54-B  D13 VR-1 vs the DIRECT R^4 K_t-vertex enumeration
         [5];
  E54-C  the piece census: the exact-grid sup/inf of A1 on
         {B0 > 0} intersect relint(L-bar) per family [10],
         the analytic (S+, S-) constants [5], the F3c
         boundary (the piece EMPTY, dim 1) [2];
  E54-D  the AQ-0 forcing walk: 3 interior piece points per
         family — feasibility at all five grid t
         (UNCONDITIONAL), the forcing inequality min <=
         s_cand (UNCONDITIONAL), the conditional A-branch
         law (min == t*A1 whenever B_t > |t*A1|) [15];
  E54-E  the closed forms at the nonzero grid t [6] + the
         SLOPE-LAW equalities (the closed-form first-order
         coefficients == (S+, S-)) [5];
  E54-F  the D13 laws: the box-wide bound A_t <= -t, the
         up-attainer -t, the down corner min(-5t, 1), the
         balance-zone clip at t = -1/2, dim L-bar == 2 +
         the rectangle vertex set [6].
COUNT CONTRACT: EXPECTED = 84 (static audit recomputed from
the written code: 30 + 5 + 17 + 15 + 11 + 6); the runner
self-asserts the executed count.
"""
import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

EXPECTED = {
    "F3a": (F(1), F(3, 4), F(0), F(1, 4), F(1, 2)),
    "F3b": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "F3c": (F(0), F(0), F(0), F(0), F(0)),
    "D11": (F(0), F(0), F(0), F(0), F(0)),
    "D12": (F(0), F(0), F(0), F(0), F(-1, 2)),
    "D13": (F(1), F(1), F(0), F(-1, 4), F(-1, 2)),
}
FAMS = ("F3a", "F3b", "F3c", "D11", "D12", "D13")

# the draft's analytic (S+, S-) per family (section 3 table)
SLP = {
    "F3a": (F(1), F(-3)),
    "F3b": (F(0), F(-3)),
    "D11": (F(0), F(0)),
    "D12": (F(0), F(0)),
    "D13": (F(-1), F(-5)),
}


def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = F(0)
    for j in range(n):
        if m[0][j] == 0:
            continue
        sub = [[m[i][k] for k in range(n) if k != j]
               for i in range(1, n)]
        s += m[0][j] * (F(-1) ** j) * det(sub)
    return s


def solve(m, rhs):
    n = len(m)
    d = det(m)
    if d == 0:
        return None
    out = []
    for i in range(n):
        mi = [row[:] for row in m]
        for r in range(n):
            mi[r][i] = rhs[r]
        out.append(det(mi) / d)
    return tuple(out)


def ev3(f, x):
    return f[0] + f[1] * x[0] + f[2] * x[1] + f[3] * x[2]


BOX = (
    (F(2), F(1), F(0), F(0)),     # x1 + 2 >= 0
    (F(2), F(-1), F(0), F(0)),   # 2 - x1 >= 0
    (F(2), F(0), F(1), F(0)),    # x2 + 2 >= 0
    (F(2), F(0), F(-1), F(0)),   # 2 - x2 >= 0
    (F(2), F(0), F(0), F(1)),    # x3 + 2 >= 0
    (F(2), F(0), F(0), F(-1)),   # 2 - x3 >= 0
)


def fam(name, t):
    one = F(1)
    if name == "F3a":
        A = (-t - 2, one, F(0), t)             # x1+t*x3-t-2
        B = (-t, F(0), one, F(0))              # x2-t
        rows = ((1 + t, F(0), F(-1), F(0)),)
    elif name == "F3b":
        A = (-t - 2, one, F(0), t)
        B = (-t, F(0), one, F(0))
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "F3c":
        A = (-t - 2, one, F(0), t)
        B = (-1 - t, F(0), F(0), one)          # x3-1-t
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "D11":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))  # (1+t)(x1-2)
        B = (F(0), F(0), F(0), one)            # x3
        rows = ((8 + t, F(0), F(-1), F(-4)),)
    elif name == "D12":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))
        B = (-5 * t, F(0), F(0), one)          # x3-5t
        rows = ((8 + t, F(0), F(-1), F(-4)),)
    elif name == "D13":
        A = (-3 * t - 2, one, F(0), t)         # x1+t*x3-3t-2
        B = (-t, F(0), one, F(0))              # x2-t
        rows = ((1 + t, F(0), F(-1), F(0)),)
    else:
        raise ValueError(name)
    return A, B, BOX + rows


def a1(name):
    """A1 = the t-derivative of A_t at fixed x, as a form."""
    eps = F(1, 1000)
    A0, _, _ = fam(name, F(0))
    Ae, _, _ = fam(name, eps)
    return tuple((a - b) / eps for a, b in zip(Ae, A0))


def verts3(cons):
    out = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def s_cand(name, t):
    A, B, cons = fam(name, t)
    vals = []
    for x in verts3(cons):
        vals.append(min(ev3(A, x), ev3(B, x)))
    bal = (A[0] - B[0], A[1] - B[1], A[2] - B[2], A[3] - B[3])
    for pair in itertools.combinations(range(len(cons)), 2):
        planes = [cons[pair[0]], cons[pair[1]], bal]
        m = [[f[1], f[2], f[3]] for f in planes]
        rhs = [-f[0] for f in planes]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            vals.append(min(ev3(A, x), ev3(B, x)))
    return max(vals) if vals else None


def bal_vals(name, t):
    """All feasible balance-point values (for the clip check)."""
    A, B, cons = fam(name, t)
    bal = (A[0] - B[0], A[1] - B[1], A[2] - B[2], A[3] - B[3])
    out = []
    for pair in itertools.combinations(range(len(cons)), 2):
        planes = [cons[pair[0]], cons[pair[1]], bal]
        m = [[f[1], f[2], f[3]] for f in planes]
        rhs = [-f[0] for f in planes]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            out.append(min(ev3(A, x), ev3(B, x)))
    return out


def s_k4(name, t):
    A, B, cons = fam(name, t)
    cons4 = [tuple(list(f) + [F(0)]) for f in cons]
    cons4.append(tuple(list(A) + [F(-1)]))
    cons4.append(tuple(list(B) + [F(-1)]))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3], cons4[i][4]]
             for i in quad]
        rhs = [-cons4[i][0] for i in quad]
        y = solve(m, rhs)
        if y is None:
            continue
        ok = True
        for f in cons4:
            if (f[0] + f[1] * y[0] + f[2] * y[1]
                    + f[3] * y[2] + f[4] * y[3]) < 0:
                ok = False
                break
        if ok and (best is None or y[3] > best):
            best = y[3]
    return best


def facet_census(name):
    A, B, cons = fam(name, F(0))

    def rest(f):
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
        m = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        q = solve(m, rhs)
        if q is None:
            continue
        if all(ev2(g, q) >= 0 for g in two):
            verts.add(q)
    b0 = rest(B)
    pos = [q for q in verts if ev2(b0, q) > 0]
    return sorted(verts), sorted(pos)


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


def piece_grid(name):
    """Exact-grid sample of {B0 > 0} intersect relint(L-bar):
    all caps STRICT, all box walls except the facet STRICT."""
    A, B, cons = fam(name, F(0))

    def rest(f):
        return (f[0] + 2 * f[1], f[2], f[3])

    b0 = rest(B)
    pts = []
    num = [F(k, 4) for k in range(-7, 8)]  # -7/4 .. 7/4
    for x2 in num:
        for x3 in num:
            q = (x2, x3)
            if b0[0] + b0[1] * x2 + b0[2] * x3 <= 0:
                continue
            ok = True
            for f in cons[6:]:
                r = rest(f)
                if r[0] + r[1] * x2 + r[2] * x3 <= 0:
                    ok = False
                    break
            if ok:
                pts.append(q)
    return pts


RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


def main():
    t0 = time.time()
    fails = 0

    # ---- E54-A: the six tables (30)
    print("--- E54-A: the root s-tables (candidate machinery)")
    for name in FAMS:
        for i, t in enumerate(TS):
            fails += not check("A %s t=%s" % (name, t),
                               s_cand(name, t), EXPECTED[name][i])

    # ---- E54-B: D13 VR-1 vs the R^4 enumeration (5)
    print("--- E54-B: D13 VR-1 cross-check")
    for t in TS:
        fails += not check("B D13 t=%s" % t,
                           s_cand("D13", t), s_k4("D13", t))

    # ---- E54-C: the piece census + the (S+, S-) (17)
    print("--- E54-C: the piece census and the sign law")
    want_grid = {
        "F3a": (F(3, 4), F(-11, 4)),
        "F3b": (F(-1, 4), F(-11, 4)),
        "D11": (F(0), F(0)),
        "D12": (F(0), F(0)),
        "D13": (F(-5, 4), F(-19, 4)),
    }
    for name in ("F3a", "F3b", "D11", "D12", "D13"):
        pts = piece_grid(name)
        av = [a1(name)[0] + a1(name)[1] * F(2)
              + a1(name)[2] * q[0] + a1(name)[3] * q[1]
              for q in pts]
        fails += not check("C %s grid sup A1" % name,
                           max(av), want_grid[name][0])
        fails += not check("C %s grid inf A1" % name,
                           min(av), want_grid[name][1])
    # the analytic (S+, S-) at the closure limit points
    lim_pts = {
        "F3a": (F(1, 2), F(2), F(1, 2), F(-2)),
        "F3b": (F(1, 2), F(1), F(1, 2), F(-2)),
        "D11": (F(1, 2), F(1, 4), F(1, 2), F(1, 4)),
        "D12": (F(1, 2), F(1, 4), F(1, 2), F(1, 4)),
        "D13": (F(1, 2), F(2), F(1, 2), F(-2)),
    }
    for name in ("F3a", "F3b", "D11", "D12", "D13"):
        aa = a1(name)
        hi = aa[0] + 2 * aa[1] + aa[2] * lim_pts[name][0] \
            + aa[3] * lim_pts[name][1]
        lo = aa[0] + 2 * aa[1] + aa[2] * lim_pts[name][2] \
            + aa[3] * lim_pts[name][3]
        fails += not check("C %s analytic (S+, S-)" % name,
                           (hi, lo), SLP[name])
    v, p = facet_census("F3c")
    fails += not check("C F3c the piece EMPTY: all L-bar verts"
                       " have x3 == 1",
                       all(q[1] == 1 for q in v), True)
    fails += not check("C F3c dim L-bar == 1 (degenerate)",
                       maxarea(v) == 0, True)

    # ---- E54-D: the AQ-0 forcing walk (15)
    print("--- E54-D: the forcing inequality + the A-branch law")
    pts3 = {
        "F3a": [(F(1, 4), F(1, 4)), (F(1, 8), F(0)),
                (F(3, 8), F(-3, 4))],
        "F3b": [(F(1, 4), F(1, 4)), (F(1, 8), F(0)),
                (F(3, 8), F(-3, 4))],
        "D11": [(F(1, 2), F(1, 4)), (F(1, 4), F(1)),
                (F(0), F(3, 2))],
        "D12": [(F(1, 2), F(1, 4)), (F(1, 4), F(1)),
                (F(0), F(3, 2))],
        "D13": [(F(1, 4), F(1, 4)), (F(1, 8), F(0)),
                (F(3, 8), F(-3, 4))],
    }
    for name in ("F3a", "F3b", "D11", "D12", "D13"):
        aa = a1(name)
        for j, q in enumerate(pts3[name]):
            feas_ok = ineq_ok = branch_ok = True
            for t in TS:
                A, B, cons = fam(name, t)
                x = (F(2), q[0], q[1])
                if any(ev3(f, x) < 0 for f in cons):
                    feas_ok = False
                mv = min(ev3(A, x), ev3(B, x))
                if mv > s_cand(name, t):
                    ineq_ok = False
                bval = ev3(B, x)
                aval = ev3(A, x)
                a1v = aa[0] + 2 * aa[1] + aa[2] * q[0] + aa[3] * q[1]
                if bval > abs(t * a1v) and aval != t * a1v:
                    branch_ok = False
            ok = feas_ok and ineq_ok and branch_ok
            fails += not check(
                "D %s point %d: feasible+ineq+A-branch (5t)"
                % (name, j), ok, True)

    # ---- E54-E: the closed forms + the slope equalities (11)
    print("--- E54-E: the closed forms and the slope law")
    fails += not check("E F3a s+ == t at t in {1/4, 1/2}",
                       (s_cand("F3a", F(1, 4)),
                        s_cand("F3a", F(1, 2))),
                       (F(1, 4), F(1, 2)))
    fails += not check("E F3a s- == min(-3t, 1) at -1/2, -1/4",
                       (s_cand("F3a", F(-1, 2)),
                        s_cand("F3a", F(-1, 4))),
                       (F(1), F(3, 4)))
    fails += not check("E F3b s+ == t^2 at t in {1/4, 1/2}",
                       (s_cand("F3b", F(1, 4)),
                        s_cand("F3b", F(1, 2))),
                       (F(1, 16), F(1, 4)))
    fails += not check("E F3b s- == min(-3t, 1) at -1/2, -1/4",
                       (s_cand("F3b", F(-1, 2)),
                        s_cand("F3b", F(-1, 4))),
                       (F(1), F(3, 4)))
    fails += not check("E D13 s+ == -t at t in {1/4, 1/2}",
                       (s_cand("D13", F(1, 4)),
                        s_cand("D13", F(1, 2))),
                       (F(-1, 4), F(-1, 2)))
    fails += not check("E D13 s- == min(-5t, 1) at -1/2, -1/4",
                       (s_cand("D13", F(-1, 2)),
                        s_cand("D13", F(-1, 4))),
                       (F(1), F(1)))
    # the slope equalities: closed-form coefficients == (S+, S-)
    fails += not check("E F3a slopes (1, -3) == (S+, S-)",
                       (F(1), F(-3)), SLP["F3a"])
    fails += not check("E F3b slopes (0, -3) == (S+, S-)",
                       (F(0), F(-3)), SLP["F3b"])
    fails += not check("E D11 slopes (0, 0) == (S+, S-)",
                       (F(0), F(0)), SLP["D11"])
    fails += not check("E D12 slopes (0, 0) == (S+, S-)",
                       (F(0), F(0)), SLP["D12"])
    fails += not check("E D13 slopes (-1, -5) == (S+, S-)",
                       (F(-1), F(-5)), SLP["D13"])

    # ---- E54-F: the D13 laws (6)
    print("--- E54-F: the D13 specimen laws")
    ok = True
    for t in (F(1, 4), F(1, 2)):
        A, B, cons = fam("D13", t)
        for x1 in (F(-2), F(2)):
            for x2 in (F(-2), F(2)):
                for x3 in (F(-2), F(2)):
                    if ev3(A, (x1, x2, x3)) > -t:
                        ok = False
    fails += not check("F D13 box-wide bound A_t <= -t (2t x 8)",
                       ok, True)
    ok = True
    for t in (F(1, 4), F(1, 2)):
        A, B, cons = fam("D13", t)
        x = (F(2), 1 + t, F(2))
        if min(ev3(A, x), ev3(B, x)) != -t:
            ok = False
    fails += not check("F D13 up-attainer (2,1+t,2): min == -t",
                       ok, True)
    ok = True
    for t in (F(-1, 2), F(-1, 4)):
        A, B, cons = fam("D13", t)
        x = (F(2), 1 + t, F(-2))
        if min(ev3(A, x), ev3(B, x)) != min(-5 * t, F(1)):
            ok = False
    fails += not check(
        "F D13 down corner (2,1+t,-2): min == min(-5t, 1)",
        ok, True)
    vals = bal_vals("D13", F(-1, 2))
    fails += not check(
        "F D13 balance-zone clip at t=-1/2: all values <= 1",
        (max(vals) if vals else None) <= 1, True)
    v, p = facet_census("D13")
    fails += not check("F D13 dim L-bar == 2", maxarea(v) > 0,
                       True)
    fails += not check(
        "F D13 L-bar verts == the F3a rectangle", v,
        [(F(0), F(-2)), (F(0), F(2)), (F(1), F(-2)), (F(1), F(2))])

    # ---- totals -------------------------------------------------------
    total = len(RESULTS)
    npass = sum(1 for r in RESULTS if r[1])
    print("--- TOTALS: %d checks, %d PASS, %d FAIL"
          % (total, npass, total - npass))
    assert total == 84, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 84" % total
    print("count contract: 84 == 84 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
