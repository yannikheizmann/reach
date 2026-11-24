#!/usr/bin/env python3
"""M007 (lambda35) probe 36 - THE SLOPE LAW + THE UNIFORM
RIDING-2-FACE (beta)-EXCLUSION - the REGISTERED machine run.

Registration (pre-run, frozen): the (lambda35) unit per
math/notes/M007-probe36-design-draft.md (commit e539d8f),
second hand E54 fallback 84/84 (commit 8131faa).

THE REGISTERED CLAIMS (predictions frozen BEFORE this run):
 (I) AQ-0 THE FIXED-FIBER-POINT FORCING: every grid-robust
 q* in the piece {B0 > 0} intersect relint(L-bar) is
 feasible in M'_t at ALL five grid t (the box t-FIXED, the
 caps grid-robust), satisfies the UNCONDITIONAL inequality
 min(A_t, B_t)(2, q*) <= s_cand(t), and the conditional
 A-branch law min(A_t, B_t)(2, q*) == t*A1(2, q*) whenever
 B_t(2, q*) > |t*A1(2, q*)|.
 (II) THE SLOPE LAW: (S+, S-) := (sup, inf) of A1 on the
 piece == the closed-form first-order coefficients:
   F3a (1, -3)   [s+ = t,          s- = min(-3t, 1)]
   F3b (0, -3)   [s+ = t^2,        s- = min(-3t, 1)]
   D11 (0, 0)    [s == 0]
   D12 (0, 0)    [quiet near 0; dead at finite t* = 2/5]
   D13 (-1, -5)  [s+ = -t EXACT,   s- = min(-5t, 1)]
 with the per-side TRICHOTOMY: S > 0 FIRES / S == 0 QUIET
 (s = O(t^2)) / S < 0 DIES at first order.
 (III) THE UNIFORM (beta)-EXCLUSION: both-sides quiet (<==>
 A1 == 0 on the piece) ==> s <= 0 at all five grid t - no
 clean (beta) in the dim-2 riding stratum, fat OR thin; the
 (lambda34) fat-case theorem is the special case (DATED
 SUPERSESSION, the (lambda34) records STAND).
 (IV) D13 (NEW SPECIMEN, the one-sided first-order death):
 the table (1, 1, 0, -1/4, -1/2); VR-1 against the
 independent R^4 K_t-vertex enumeration at all five t.

FROZEN TABLES (registered earlier, read-only corroboration):
 F3a (1, 3/4, 0, 1/4, 1/2) [probe 17]; F3b (1, 3/4, 0,
 1/16, 1/4) [probe 17]; F3c (0,0,0,0,0) [probe 17];
 D11 (0,0,0,0,0), D12 (0,0,0,0,-1/2) [probe 35];
 D13 (1, 1, 0, -1/4, -1/2) [THIS probe, draft-registered].
CONVENTIONS: sigma_a = sigma_b = +1 in ALL families; box
[-2,2]^3 t-FIXED; TS = (-1/2, -1/4, 0, 1/4, 1/2) exact
Fractions; the piece = {B0 > 0} intersect relint(L-bar)
with ALL caps strict and all box walls except the facet
strict; the piece-grid sampler steps 1/4.

COUNT CONTRACT: EXPECTED_TOTAL = 73, recomputed statically
from the written code BEFORE the run:
  P36-1 the piece census + the sign law       22
  P36-2 the AQ-0 forcing walk                 15
  P36-3 the slope corroboration + D13         22
  P36-4 the trichotomy verdicts              10
  P36-5 composites                            4
  TOTAL                                      73
"""
import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
DIM2 = ("F3a", "F3b", "D11", "D12", "D13")

EXPECTED = {
    "F3a": (F(1), F(3, 4), F(0), F(1, 4), F(1, 2)),
    "F3b": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "F3c": (F(0), F(0), F(0), F(0), F(0)),
    "D11": (F(0), F(0), F(0), F(0), F(0)),
    "D12": (F(0), F(0), F(0), F(0), F(-1, 2)),
    "D13": (F(1), F(1), F(0), F(-1, 4), F(-1, 2)),
}

# the draft's registered (S+, S-) piece constants (section 3)
SLP = {
    "F3a": (F(1), F(-3)),
    "F3b": (F(0), F(-3)),
    "D11": (F(0), F(0)),
    "D12": (F(0), F(0)),
    "D13": (F(-1), F(-5)),
}

# the registered closed-form first-order coefficients
CF = {
    "F3a": (F(1), F(-3)),     # s+ = t, s- = min(-3t, 1)
    "F3b": (F(0), F(-3)),     # s+ = t^2 (slope 0), s- = min(-3t, 1)
    "D11": (F(0), F(0)),      # s == 0
    "D12": (F(0), F(0)),      # quiet near 0
    "D13": (F(-1), F(-5)),    # s+ = -t, s- = min(-5t, 1)
}

# the registered per-side trichotomy classifications
VERDICTS = {
    "F3a": ("FIRES", "FIRES"),
    "F3b": ("QUIET", "FIRES"),
    "D11": ("QUIET", "QUIET"),
    "D12": ("QUIET", "QUIET"),
    "D13": ("DIES", "FIRES"),
}

# the expected piece-grid extremes (A1 monotone in x3; the
# grid runs -7/4..7/4; F3b's x3-cap keeps x3 <= 3/4)
WANT_GRID = {
    "F3a": (F(3, 4), F(-11, 4)),
    "F3b": (F(-1, 4), F(-11, 4)),
    "D11": (F(0), F(0)),
    "D12": (F(0), F(0)),
    "D13": (F(-5, 4), F(-19, 4)),
}

# the closure limit points (hi x2, hi x3, lo x2, lo x3)
LIM_PTS = {
    "F3a": (F(1, 2), F(2), F(1, 2), F(-2)),
    "F3b": (F(1, 2), F(1), F(1, 2), F(-2)),
    "D11": (F(1, 2), F(1, 4), F(1, 2), F(1, 4)),
    "D12": (F(1, 2), F(1, 4), F(1, 2), F(1, 4)),
    "D13": (F(1, 2), F(2), F(1, 2), F(-2)),
}

# the grid-robust interior piece points (survive the whole
# grid: cap slacks exceed the max cap movement 1/2)
PTS3 = {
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
    (F(2), F(1), F(0), F(0)),
    (F(2), F(-1), F(0), F(0)),
    (F(2), F(0), F(1), F(0)),
    (F(2), F(0), F(-1), F(0)),
    (F(2), F(0), F(0), F(1)),
    (F(2), F(0), F(0), F(-1)),
)


def fam(name, t):
    one = F(1)
    if name == "F3a":
        A = (-t - 2, one, F(0), t)
        B = (-t, F(0), one, F(0))
        rows = ((1 + t, F(0), F(-1), F(0)),)
    elif name == "F3b":
        A = (-t - 2, one, F(0), t)
        B = (-t, F(0), one, F(0))
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "F3c":
        A = (-t - 2, one, F(0), t)
        B = (-1 - t, F(0), F(0), one)
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "D11":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))
        B = (F(0), F(0), F(0), one)
        rows = ((8 + t, F(0), F(-1), F(-4)),)
    elif name == "D12":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))
        B = (-5 * t, F(0), F(0), one)
        rows = ((8 + t, F(0), F(-1), F(-4)),)
    elif name == "D13":
        A = (-3 * t - 2, one, F(0), t)
        B = (-t, F(0), one, F(0))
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


def a1_at(name, q):
    aa = a1(name)
    return aa[0] + 2 * aa[1] + aa[2] * q[0] + aa[3] * q[1]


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


def s_k4(name, t):
    """The INDEPENDENT direct R^4 K_t-vertex enumeration."""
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
    """L-bar in q = (x2, x3) coords: the facet piece census."""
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
    """Exact-grid sample of {B0 > 0} intersect relint(L-bar)."""
    A, B, cons = fam(name, F(0))

    def rest(f):
        return (f[0] + 2 * f[1], f[2], f[3])

    b0 = rest(B)
    pts = []
    num = [F(k, 4) for k in range(-7, 8)]
    for x2 in num:
        for x3 in num:
            if b0[0] + b0[1] * x2 + b0[2] * x3 <= 0:
                continue
            ok = True
            for f in cons[6:]:
                r = rest(f)
                if r[0] + r[1] * x2 + r[2] * x3 <= 0:
                    ok = False
                    break
            if ok:
                pts.append((x2, x3))
    return pts


def cls(s):
    if s > 0:
        return "FIRES"
    if s == 0:
        return "QUIET"
    return "DIES"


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

    # the computed analytic (S+, S-) per family (shared)
    Scomp = {}
    for name in DIM2:
        aa = a1(name)
        lp = LIM_PTS[name]
        hi = aa[0] + 2 * aa[1] + aa[2] * lp[0] + aa[3] * lp[1]
        lo = aa[0] + 2 * aa[1] + aa[2] * lp[2] + aa[3] * lp[3]
        Scomp[name] = (hi, lo)

    # ---- P36-1: the piece census + the sign law (22)
    print("--- P36-1: the piece census + the sign law")
    for name in DIM2:
        pts = piece_grid(name)
        if pts:
            av = [a1_at(name, q) for q in pts]
            gsup, ginf = max(av), min(av)
        else:
            gsup = ginf = None
        fails += not check("P36-1 %s grid sup A1" % name,
                           gsup, WANT_GRID[name][0])
        fails += not check("P36-1 %s grid inf A1" % name,
                           ginf, WANT_GRID[name][1])
    for name in DIM2:
        fails += not check("P36-1 %s analytic (S+, S-)" % name,
                           Scomp[name], SLP[name])
    for name in DIM2:
        # the down side is the MIRROR: s(t) ~ S- * t with
        # t < 0, so down-fires <==> S- < 0 <==> cls(-S-)
        fails += not check(
            "P36-1 %s trichotomy == %s" % (name, VERDICTS[name]),
            (cls(Scomp[name][0]), cls(-Scomp[name][1])),
            VERDICTS[name])
    v3c, p3c = facet_census("F3c")
    fails += not check("P36-1 F3c all L-bar verts have x3 == 1",
                       all(q[1] == 1 for q in v3c), True)
    fails += not check("P36-1 F3c dim L-bar == 1 (maxarea 0)",
                       maxarea(v3c) == 0, True)

    # ---- P36-2: the AQ-0 forcing walk (15)
    print("--- P36-2: the forcing inequality + the A-branch law")
    for name in DIM2:
        ineq_ok = True
        for q in PTS3[name]:
            for t in TS:
                A, B, cons = fam(name, t)
                x = (F(2), q[0], q[1])
                if min(ev3(A, x), ev3(B, x)) > s_cand(name, t):
                    ineq_ok = False
        fails += not check(
            "P36-2 %s forcing inequality (3 pts x 5 t)" % name,
            ineq_ok, True)
    for name in DIM2:
        feas_ok = True
        for q in PTS3[name]:
            for t in TS:
                _, _, cons = fam(name, t)
                x = (F(2), q[0], q[1])
                if any(ev3(f, x) < 0 for f in cons):
                    feas_ok = False
        fails += not check(
            "P36-2 %s piece-point feasibility (3 pts x 5 t)"
            % name, feas_ok, True)
    for name in ("D11", "D12"):
        fails += not check(
            "P36-2 AQ-0 %s: A1(2, q*) == 0 (3 pts)" % name,
            all(a1_at(name, q) == 0 for q in PTS3[name]), True)
    br_ok = True
    for t in TS:
        A, B, cons = fam("D11", t)
        for q in PTS3["D11"]:
            x = (F(2), q[0], q[1])
            if min(ev3(A, x), ev3(B, x)) != t * a1_at("D11", q):
                br_ok = False
    fails += not check(
        "P36-2 D11 min-branch law (== t*A1 == 0, 5t x 3pts)",
        br_ok, True)
    br_ok = True
    for t in TS:
        A, B, cons = fam("D12", t)
        for q in PTS3["D12"]:
            x = (F(2), q[0], q[1])
            bval = ev3(B, x)
            if bval > abs(t * a1_at("D12", q)) \
                    and min(ev3(A, x), ev3(B, x)) \
                    != t * a1_at("D12", q):
                br_ok = False
    fails += not check(
        "P36-2 D12 min-branch law (conditional, 5t x 3pts)",
        br_ok, True)
    ok = True
    for t in (F(1, 4), F(1, 2)):
        for q in PTS3["F3b"]:
            if t * a1_at("F3b", q) > 0:
                ok = False
    if s_cand("F3b", F(1, 4)) < 0 or s_cand("F3b", F(1, 2)) < 0:
        ok = False
    fails += not check(
        "P36-2 F3b one-sided law: t*A1 <= 0 <= s+ (up side)",
        ok, True)

    # ---- P36-3: the slope corroboration + D13 (22)
    print("--- P36-3: the slope-law corroboration + D13")
    for name in DIM2:
        fails += not check(
            "P36-3 %s closed-form slopes == (S+, S-)" % name,
            CF[name], Scomp[name])
    for i, t in enumerate(TS):
        fails += not check("P36-3 D13 table t=%s" % t,
                           s_cand("D13", t), EXPECTED["D13"][i])
    fails += not check(
        "P36-3 D13 closed form up: s+ == -t at {1/4, 1/2}",
        (s_cand("D13", F(1, 4)), s_cand("D13", F(1, 2))),
        (F(-1, 4), F(-1, 2)))
    fails += not check(
        "P36-3 D13 closed form down: s- == min(-5t, 1)",
        (s_cand("D13", F(-1, 2)), s_cand("D13", F(-1, 4))),
        (F(1), F(1)))
    for t in TS:
        fails += not check("P36-3 D13 VR-1: s_cand == s_K4 t=%s"
                           % t,
                           s_cand("D13", t), s_k4("D13", t))
    v13, p13 = facet_census("D13")
    fails += not check("P36-3 D13 dim L-bar == 2",
                       maxarea(v13) > 0, True)
    fails += not check("P36-3 D13 L-bar verts == F3a rectangle",
                       v13,
                       [(F(0), F(-2)), (F(0), F(2)),
                        (F(1), F(-2)), (F(1), F(2))])
    fails += not check(
        "P36-3 D13 B0>0 verts == [(1,-2),(1,2)] (THIN)",
        p13, [(F(1), F(-2)), (F(1), F(2))])
    fails += not check("P36-3 D13 piece grid nonempty",
                       len(piece_grid("D13")) > 0, True)
    ok = True
    for t in (F(-1, 2), F(-1, 4)):
        A, B, cons = fam("D13", t)
        x = (F(2), 1 + t, F(-2))
        if min(ev3(A, x), ev3(B, x)) != min(-5 * t, F(1)):
            ok = False
    fails += not check(
        "P36-3 D13 saturation: corner min == min(-5t, 1)",
        ok, True)

    # ---- P36-4: the trichotomy verdicts (10)
    print("--- P36-4: the trichotomy verdicts")
    fails += not check(
        "P36-4 F3a up: s/t == S+ == 1 at {1/4, 1/2}",
        (s_cand("F3a", F(1, 4)) / F(1, 4),
         s_cand("F3a", F(1, 2)) / F(1, 2)),
        (Scomp["F3a"][0], Scomp["F3a"][0]))
    ok = (s_cand("F3a", F(-1, 4)) / F(-1, 4) == Scomp["F3a"][1])
    ok = ok and (s_cand("F3a", F(-1, 2)) == F(1))
    for t in (F(-1, 2), F(-1, 4)):
        A, B, cons = fam("F3a", t)
        x = (F(2), 1 + t, F(-2))
        ok = ok and (ev3(A, x) == t * Scomp["F3a"][1])
    fails += not check(
        "P36-4 F3a down: quotient == S- == -3; corner A == "
        "t*S-; s(-1/2) == 1 saturated", ok, True)
    fails += not check(
        "P36-4 F3b up QUIET: s == t^2 at {1/4, 1/2}",
        (s_cand("F3b", F(1, 4)), s_cand("F3b", F(1, 2))),
        (F(1, 4) ** 2, F(1, 2) ** 2))
    ok = (s_cand("F3b", F(-1, 4)) / F(-1, 4) == Scomp["F3b"][1])
    ok = ok and (s_cand("F3b", F(-1, 2)) == F(1))
    for t in (F(-1, 2), F(-1, 4)):
        A, B, cons = fam("F3b", t)
        x = (F(2), 1 + t, F(-2))
        ok = ok and (ev3(A, x) == t * Scomp["F3b"][1])
    fails += not check(
        "P36-4 F3b down: quotient == S- == -3; corner A == "
        "t*S-; s(-1/2) == 1 saturated", ok, True)
    fails += not check(
        "P36-4 D11 quiet-both: s == 0 at all five t",
        tuple(s_cand("D11", t) for t in TS),
        (F(0), F(0), F(0), F(0), F(0)))
    fails += not check(
        "P36-4 D12 quiet-near-both: the probe-35 table",
        tuple(s_cand("D12", t) for t in TS),
        (F(0), F(0), F(0), F(0), F(-1, 2)))
    ok = (s_cand("D13", F(1, 4)) == F(-1, 4))
    ok = ok and (s_cand("D13", F(1, 4)) / F(1, 4)
                 == Scomp["D13"][0])
    fails += not check(
        "P36-4 D13 up DIES: s(1/4) == -1/4 and s/t == S+ == -1",
        ok, True)
    ok = True
    for t in (F(-1, 2), F(-1, 4)):
        A, B, cons = fam("D13", t)
        x = (F(2), 1 + t, F(-2))
        ok = ok and (ev3(A, x) == t * Scomp["D13"][1])
    ok = ok and (s_cand("D13", F(-1, 4)) == F(1))
    fails += not check(
        "P36-4 D13 down FIRES: corner A == t*S- == -5t; "
        "s(-1/4) == 1 saturated", ok, True)
    ok = True
    for name in DIM2:
        if Scomp[name] == (F(0), F(0)):
            if any(s_cand(name, t) > 0 for t in TS):
                ok = False
    fails += not check(
        "P36-4 the UNIFORM EXCLUSION: quiet-both ==> s <= 0 "
        "at all five t (the (beta) census)", ok, True)
    fails += not check(
        "P36-4 F3c inapplicability: the piece EMPTY",
        piece_grid("F3c"), [])

    # ---- P36-5: composites (4)
    print("--- P36-5: composites")
    ups = {cls(Scomp[f][0]) for f in DIM2}
    fails += not check(
        "P36-5 all three up-branches machine-realized "
        "(FIRES+QUIET+DIES)", ups,
        {"FIRES", "QUIET", "DIES"})
    v11, p11 = facet_census("D11")
    v3a, p3a = facet_census("F3a")
    ok = (len(p11) == 3 and maxarea(p11) > 0
          and len(p3a) == 2 and len(p13) == 2)
    fails += not check(
        "P36-5 the fat/thin COLLAPSE: D11 FAT (3 non-"
        "collinear B0>0 verts), F3a/D13 THIN (2), ONE law",
        ok, True)
    ok = True
    for name in ("D11", "D12"):
        if any(a1_at(name, q) != 0 for q in piece_grid(name)):
            ok = False
        if any(s_cand(name, t) > 0 for t in TS):
            ok = False
    fails += not check(
        "P36-5 the SUPERSESSION: A1 == 0 on the whole piece "
        "grid ==> s <= 0 (the (lambda34) special case, walked)",
        ok, True)
    fails += not check(
        "P36-5 D12 finite-distance consistency: quiet at "
        "+/-1/4, dead at 1/2",
        (s_cand("D12", F(-1, 4)), s_cand("D12", F(1, 4)),
         s_cand("D12", F(1, 2))),
        (F(0), F(0), F(-1, 2)))

    # ---- totals -------------------------------------------------------
    total = len(RESULTS)
    npass = sum(1 for r in RESULTS if r[1])
    print("--- TOTALS: %d checks, %d PASS, %d FAIL"
          % (total, npass, total - npass))
    assert total == 73, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 73" % total
    print("count contract: 73 == 73 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
