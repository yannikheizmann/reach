#!/usr/bin/env python3
"""
E52 fallback (the SEVENTH silent death: E52 ses_e0df1f286ffe0WMBPX6ERv3VEa
returned no text and left no artifacts; per the standing discipline the
main-agent fallback IS the second hand). FRESH CODE, exact Fractions, no
floats, no randomness, no brute-force grids. PRE-RUN: this verifies the
design tables of math/notes/M007-probe34-design-draft.md BEFORE the
probe-34 registration run.

The D10 family (the tangency T3 specimen):
  A = x1 - x2                     (t-free; the branch_A slice x2 = x1)
  B = -x1 - x2 - 3 + t^2          (delta_B(t) = 1+t^2, gamma_B = 0)
  C = x3 + 2 + t                   (the moving floor-type row)
  region M' = box [-2,2]^3 cap {B >= 0, C >= 0}
Node branch_A: pin A; coords (u, w) = (x1+2, x3+2) in [0,4]^2; the six
distinct restricted entries: B = (1+t^2)-2u; C = w+t; u (=x1+2=x2+2);
4-u (=2-x1=2-x2); w (=x3+2); 4-w (=2-x3).
TS = {-1/2, -1/4, 0, 1/4, 1/2}.

Method (three independent routes to m(t), must agree):
 (R1) candidate enumeration: the max over a polygon P of the min of six
      affine entries is attained in {triple ties} U {pair ties cap dP}
      U {vertices of P} (max of a concave PL function; a non-kink
      interior maximizer has a constant stretch ending at a kink or the
      boundary). P = D = [0,4]^2 (4 lines) and P = R = D cap {B>=0,
      C>=0} (6 lines). All solves are exact 2x2 Cramer.
 (R2) the concave-PL bound + exhibit: min(entries) <= min(B,u) <=
      max_u min((1+t^2)-2u, u) = (1+t^2)/3 (the balance kink), and the
      point ((1+t^2)/3, 2) attains it (and lies in R).
 (R3) the closed formula m(t) = (1+t^2)/3.
"""
import sys
from fractions import Fraction as F
from itertools import combinations

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]

# ---------------------------------------------------------------- raw forms
def raw_A(x1, x2, x3, t): return x1 - x2
def raw_B(x1, x2, x3, t): return -x1 - x2 - 3 + t * t
def raw_C(x1, x2, x3, t): return x3 + 2 + t
RAW_WALLS = [
    ("x1+2", lambda x1, x2, x3, t: x1 + 2),
    ("x2+2", lambda x1, x2, x3, t: x2 + 2),
    ("2-x1", lambda x1, x2, x3, t: 2 - x1),
    ("2-x2", lambda x1, x2, x3, t: 2 - x2),
    ("x3+2", lambda x1, x2, x3, t: x3 + 2),
    ("2-x3", lambda x1, x2, x3, t: 2 - x3),
]

# restricted entries: name -> (cu, cw, c0(t))
def entries(t):
    return {
        "B":  (-2, 0, 1 + t * t),
        "C":  (0, 1, t),
        "u":  (1, 0, 0),
        "mu": (-1, 0, 4),
        "w":  (0, 1, 0),
        "mw": (0, -1, 4),
    }

def ev(e, u, w):
    cu, cw, c0 = e
    return cu * u + cw * w + c0

CHECKS = []
def check(cid, desc, ok):
    CHECKS.append((cid, desc, bool(ok)))
    print("%-8s %-70s %s" % (cid, desc, "PASS" if ok else "FAIL"))

# ------------------------------------------------------- 2x2 exact solving
def solve2(a1, b1, c1, a2, b2, c2):
    """solve a1*u + b1*w + c1 = 0 and a2*u + b2*w + c2 = 0; None if singular"""
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    u = ((-c1) * b2 - (-c2) * b1) / det
    w = (a1 * (-c2) - a2 * (-c1)) / det
    return (u, w)

def tie_coeffs(e1, e2):
    """the tie line e1 = e2 as (a, b, c): a*u + b*w + c = 0"""
    return (e1[0] - e2[0], e1[1] - e2[1], e1[2] - e2[2])

def in_D(p, t=None):
    u, w = p
    return 0 <= u <= 4 and 0 <= w <= 4

def in_R(p, t):
    u, w = p
    E = entries(t)
    return in_D(p) and ev(E["B"], u, w) >= 0 and ev(E["C"], u, w) >= 0

def region_lines(t):
    """the 6 boundary lines of R (D's 4 + B=0 + C=0) as (a,b,c,tag)"""
    E = entries(t)
    return [
        (1, 0, 0, "u=0"), (1, 0, -4, "u=4"),
        (0, 1, 0, "w=0"), (0, 1, -4, "w=4"),
        (E["B"][0], E["B"][1], E["B"][2], "B=0"),
        (E["C"][0], E["C"][1], E["C"][2], "C=0"),
    ]

def d_lines():
    return [(1, 0, 0, "u=0"), (1, 0, -4, "u=4"),
            (0, 1, 0, "w=0"), (0, 1, -4, "w=4")]

def candidates(t, lines, feas):
    """all candidate points: triple ties + pair-tie cap line + line cap line"""
    E = entries(t)
    names = list(E)
    pts = []
    # triple ties
    for a, b, c in combinations(names, 3):
        r = solve2(*tie_coeffs(E[a], E[b]), *tie_coeffs(E[a], E[c]))
        if r is not None and feas(r, t):
            pts.append(r)
    # pair ties on each boundary line
    for a, b in combinations(names, 2):
        ta, tb, tc = tie_coeffs(E[a], E[b])
        for la, lb, lc, _tag in lines:
            r = solve2(ta, tb, tc, la, lb, lc)
            if r is not None and feas(r, t):
                pts.append(r)
    # vertices: line cap line
    for (l1, l2) in combinations(lines, 2):
        r = solve2(l1[0], l1[1], l1[2], l2[0], l2[1], l2[2])
        if r is not None and feas(r, t):
            pts.append(r)
    # the four D corners (explicit, for safety)
    for p in [(0, 0), (0, 4), (4, 0), (4, 4)]:
        if feas(p, t):
            pts.append(p)
    return pts

def margin(t, lines, feas):
    E = entries(t)
    best = None
    arg = []
    for p in candidates(t, lines, feas):
        val = min(ev(E[n], p[0], p[1]) for n in E)
        if best is None or val > best:
            best, arg = val, [p]
        elif val == best:
            arg.append(p)
    return best, arg

# =========================================================== [0] restriction
print("=== [0] raw-form restriction checks (8 forms x 4 samples) ===")
for t in TS[:1]:  # restriction is per-t; do all five t for B, C
    pass
SAMPLES = [(0, 0), (1, 0), (0, 1), (1, 1)]
for tn, tf in [("A", raw_A), ("B", raw_B), ("C", raw_C)] + RAW_WALLS:
    ok = True
    for t in TS:
        for (u, w) in SAMPLES:
            x1, x2, x3 = -2 + u, -2 + u, -2 + w
            raw = tf(x1, x2, x3, t)
            E = entries(t)
            want = {"A": 0, "B": ev(E["B"], u, w), "C": ev(E["C"], u, w),
                    "x1+2": u, "x2+2": u, "2-x1": 4 - u, "2-x2": 4 - u,
                    "x3+2": w, "2-x3": 4 - w}[tn]
            if raw != want:
                ok = False
    check("R0-" + tn, "raw %s restricts to the claimed slice form at 5t x 4 samples" % tn, ok)

# ============================================================ [1] theta0 census
print("=== [1] the theta0 census ===")
E0 = entries(F(0))
check("R1-c0", "c(0) = B's constant term = 1 (not pinned)", E0["B"][2] == 1)
check("R1-beta", "B's u-coefficient = -2 < 0", E0["B"][0] == -2)
mD0, arg0 = margin(F(0), d_lines(), in_D)
check("R1-m0", "m(0) == 1/3 (candidate enumeration over D)", mD0 == F(1, 3))
# attainer (1/3, 1/3)
p1 = (F(1, 3), F(1, 3))
vals1 = {n: ev(E0[n], p1[0], p1[1]) for n in E0}
check("R1-att1-tie", "at (1/3,1/3): B=C=u=w=1/3 (tied), 4-w=4-u=11/3",
      vals1["B"] == vals1["C"] == vals1["u"] == vals1["w"] == F(1, 3)
      and vals1["mw"] == vals1["mu"] == F(11, 3))
check("R1-att1-zs", "at (1/3,1/3): zero-set empty (all six entries > 0)",
      all(v > 0 for v in vals1.values()))
check("R1-att1-int", "at (1/3,1/3): interior (0 < u,w < 4)",
      0 < p1[0] < 4 and 0 < p1[1] < 4)
# attainer (1/3, 11/3)
p2 = (F(1, 3), F(11, 3))
vals2 = {n: ev(E0[n], p2[0], p2[1]) for n in E0}
check("R1-att2-tie", "at (1/3,11/3): B=u=4-w=1/3 (tied), C=w=4-u=11/3 slack",
      vals2["B"] == vals2["u"] == vals2["mw"] == F(1, 3)
      and vals2["C"] == F(11, 3) and vals2["w"] == F(11, 3)
      and vals2["mu"] == F(11, 3))
check("R1-att2-zs", "at (1/3,11/3): zero-set empty", all(v > 0 for v in vals2.values()))
check("R1-att2-int", "at (1/3,11/3): interior (0 < u,w < 4)",
      0 < p2[0] < 4 and 0 < p2[1] < 4)
for t in TS:
    E = entries(t)
    ip = (F(1, 8), 2)
    ok = (0 < ip[0] < 4 and 0 < ip[1] < 4
          and ev(E["B"], ip[0], ip[1]) > 0 and ev(E["C"], ip[0], ip[1]) > 0)
    tid = "0" if t == 0 else ("m" if t < 0 else "p") + str(abs(t.numerator)) + "o" + str(abs(t.denominator))
    check("R1-dim2-t" + tid,
          "region has a strict interior point at t=%s (dim 2)" % t, ok)

# ============================================================ [2] the silent law
print("=== [2] the silent law: m(t) = (1+t^2)/3 ===")
expected_table = [F(5, 12), F(17, 48), F(1, 3), F(17, 48), F(5, 12)]
table = []
for t, exp in zip(TS, expected_table):
    mD, _ = margin(t, d_lines(), in_D)
    table.append(mD)
    check("R2-m-t%s" % t, "m(%s) == %s (enumeration)" % (t, exp), mD == exp)
check("R2-table", "the margin table == (5/12, 17/48, 1/3, 17/48, 5/12)",
      table == expected_table)
for t in TS:
    if t == 0:
        continue
    i = TS.index(t)
    check("R2-mv-t%s" % t, "m(%s) - m(0) == t^2/3 == %s" % (t, t * t / 3),
          table[i] - table[2] == t * t / 3)
check("R2-sym", "m(t) == m(-t) for all grid t",
      table[0] == table[4] and table[1] == table[3])

# ============================================================ [3] region window
print("=== [3] region-window == domain-window ===")
for t in TS:
    mR, argR = margin(t, region_lines(t), lambda p, tt: in_R(p, tt))
    mD, _ = margin(t, d_lines(), in_D)
    check("R3-rw-t%s" % t, "max over R == max over D == (1+t^2)/3 at t=%s" % t,
          mR == mD == (1 + t * t) / 3)
# the exhibit: (u*, 2) attains the value and lies in R
for t in TS:
    E = entries(t)
    us = (1 + t * t) / 3
    p = (us, 2)
    val = min(ev(E[n], p[0], p[1]) for n in E)
    check("R3-exh-t%s" % t, "exhibit (u*,2) in R attains min == (1+t^2)/3 at t=%s" % t,
          in_R(p, t) and val == (1 + t * t) / 3)

# ============================================================ [4] the mechanism
print("=== [4] the ridge, the terminations, the apex lift, the tangency ===")
for t in TS:
    E = entries(t)
    us = (1 + t * t) / 3
    wlow = us - t if t < 0 else us
    whigh = 4 - us
    # the ridge balance identity
    check("R4-ridge-t%s" % t, "ridge balance: B(u*) == u* == (1+t^2)/3",
          ev(E["B"], us, 0) == us == (1 + t * t) / 3)
    # low termination census
    pl = (us, wlow)
    vl = {n: ev(E[n], pl[0], pl[1]) for n in E}
    ml = min(vl.values())
    tied_low = {n for n in vl if vl[n] == ml}
    if t < 0:
        ok = (ml == us and tied_low == {"B", "C", "u"}
              and vl["w"] > us and vl["mw"] > us and vl["mu"] > us)
    elif t == 0:
        ok = (ml == us and tied_low == {"B", "C", "u", "w"}
              and vl["mw"] > us and vl["mu"] > us)
    else:
        ok = (ml == us and tied_low == {"B", "u", "w"}
              and vl["C"] == us + t > us and vl["mw"] > us and vl["mu"] > us)
    check("R4-low-t%s" % t, "low termination (u*,%s): min == u*, tied set per side, slack strict"
          % wlow, ok)
    # high termination census
    ph = (us, whigh)
    vh = {n: ev(E[n], ph[0], ph[1]) for n in E}
    mh = min(vh.values())
    tied_high = {n for n in vh if vh[n] == mh}
    ok = (mh == us and tied_high == {"B", "u", "mw"}
          and vh["w"] > us and vh["C"] > us and vh["mu"] > us)
    check("R4-high-t%s" % t, "high termination (u*,4-u*): tied {B,u,4-w}, slack strict", ok)
    # plateau midpoint attains u*
    pm = (us, (wlow + whigh) / 2)
    vm = min(ev(E[n], pm[0], pm[1]) for n in E)
    check("R4-mid-t%s" % t, "plateau midpoint (u*, (wlow+whigh)/2): min == u*", vm == us)
    # outside the range: strictly below
    pb = (us, wlow - F(1, 8))
    vb = min(ev(E[n], pb[0], pb[1]) for n in E)
    check("R4-below-t%s" % t, "at (u*, wlow-1/8): min < u* (in D)", in_D(pb) and vb < us)
    pa = (us, whigh + F(1, 8))
    va = min(ev(E[n], pa[0], pa[1]) for n in E)
    check("R4-above-t%s" % t, "at (u*, whigh+1/8): min < u* (in D)", in_D(pa) and va < us)
for t in [F(-1, 4), F(-1, 2)]:
    us = (1 + t * t) / 3
    wlow = us - t
    check("R4-slide-t%s" % t,
          "apex lift: the C-end point w-coord == u*-t (first-order slide, vel -1)",
          wlow == us - t and (wlow - (F(1, 3) - t)) == t * t / 3)
# tangency: the C-tie form w+t-u translates covariantly: (u, w-1, t+1) invariant
ok = True
for (u, w) in SAMPLES:
    for t in [F(1, 3), F(-1, 5), F(1, 7)]:
        f1 = (w - 1) + (t + 1) - u
        f2 = w + t - u
        if f1 != f2:
            ok = False
check("R4-tang", "tangency: the C-tie form w+t-u is invariant under (w,t) -> (w-1,t+1)"
      " (pure along-(0,1) translation, no u-component)", ok)
# ridge drift: u*(t) - u*(0) == t^2/3 (second-order only)
ok = True
for t in TS:
    if (1 + t * t) / 3 - F(1, 3) != t * t / 3:
        ok = False
check("R4-drift", "ridge drift: u*(t) - u*(0) == t^2/3 (no first-order term)", ok)

# ============================== [5] the two-triple obstruction lemma + witness
print("=== [5] the obstruction lemma + the D10b witness ===")
# delta = 1 + a t, gamma = b t (exact degree-1 jets): v1 = (1+at)/(3-bt),
# v2 = (1+(a+4b)t)/(3+bt). Exact identities (all t):
#   (v1 - 1/3) * (9 - 3bt) == t*(3a+b)      ==> v1'(0) = (3a+b)/9
#   (v2 - 1/3) * (9 + 3bt) == t*(3a+11b)   ==> v2'(0) = (3a+11b)/9
WITNESS = [(0, 0), (1, -3), (1, 0), (0, 1)]
JETS = {}
for (a, b) in WITNESS:
    ok1 = True
    ok2 = True
    for t in [F(1, 7), F(-1, 7), F(1, 100), F(-1, 100)]:
        v1 = (1 + a * t) / (3 - b * t)
        v2 = (1 + (a + 4 * b) * t) / (3 + b * t)
        if (v1 - F(1, 3)) * (9 - 3 * b * t) != t * (3 * a + b):
            ok1 = False
        if (v2 - F(1, 3)) * (9 + 3 * b * t) != t * (3 * a + 11 * b):
            ok2 = False
    j1 = F(3 * a + b, 9)
    j2 = F(3 * a + 11 * b, 9)
    JETS[(a, b)] = (j1, j2)
    check("R5-jet1-(%d,%d)" % (a, b),
          "v1-jet identity holds and v1'(0) == (3a+b)/9 == %s" % j1, ok1 and j1 * 9 == 3 * a + b)
    check("R5-jet2-(%d,%d)" % (a, b),
          "v2-jet identity holds and v2'(0) == (3a+11b)/9 == %s" % j2, ok2 and j2 * 9 == 3 * a + 11 * b)
# the common-zero verdict: the 2x2 system 3a+b=0, 3a+11b=0 has the unique
# solution (a,b) = (0,0)
sol = solve2(3, 1, 0, 3, 11, 0)  # 3a + b = 0; 3a + 11b = 0 (vars a, b)
check("R5-commonzero", "the only common-zero jet is (a,b) = (0,0) (the frozen flavor)",
      sol == (0, 0))
# the witness jet values
check("R5-w13m3", "witness (1,-3): v1'(0) = 0 (up-side tamed), v2'(0) = -10/3 (down fires)",
      JETS[(1, -3)] == (0, F(-10, 3)))
check("R5-w10", "witness (1,0): v1' = v2' = 1/3 (both fire)", JETS[(1, 0)] == (F(1, 3), F(1, 3)))
check("R5-w01", "witness (0,1): v1' = 1/9, v2' = 11/9 (the D9 jets)", JETS[(0, 1)] == (F(1, 9), F(11, 9)))
# D10b closed forms: delta = 1+t, gamma = -3t
ok = True
for t in TS:
    v1 = (1 + t) / (3 + 3 * t)
    if v1 != F(1, 3):
        ok = False
check("R5-d10b-v1", "D10b: v1 = (1+t)/(3+3t) == 1/3 identically on TS (exact cancellation)", ok)
v2 = lambda t: (1 - 11 * t) / (3 - 3 * t)
check("R5-d10b-v2a", "D10b: v2(-1/4) == 1 (down-side firing)", v2(F(-1, 4)) == 1)
check("R5-d10b-v2b", "D10b: v2(-1/2) == 13/9 (down-side firing)", v2(F(-1, 2)) == F(13, 9))

# ================================================================ tally
print()
npass = sum(1 for c in CHECKS if c[2])
nfail = len(CHECKS) - npass
print("TOTAL: %d checks, %d PASS, %d FAIL" % (len(CHECKS), npass, nfail))
if nfail:
    print("FAILED CHECKS:")
    for cid, desc, ok in CHECKS:
        if not ok:
            print("  %s  %s" % (cid, desc))
sys.exit(0 if nfail == 0 else 1)
