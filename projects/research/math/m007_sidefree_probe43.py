"""M007 §6.7 probe 43 — THE x₂-COUPLED CLEAN CHART
((λ42): Theorem E — the two one-sided coupling laws + the
both-coupled counterexample); design draft
M007-probe43-design-draft.md (twice-handed BEFORE any
registered machine run; a pre-draft Fraction-arithmetic
assist cross-checked ALL hand tables — recorded in the
draft's pass log as at (λ40); the second-hand launch
ses_e0da5a9eaffe4AHP7zMHII5I24 completed SILENTLY with no
text — the FIFTEENTH launch failure, the FOURTH consecutive
completed-empty mode; per the binding discipline no retry,
the main-agent fallback IS the second hand).

THE x₂-COUPLED CHART (r¹ = −1; coordinates (u, x2, w)):
  σA_t = −(1+αt)w + c₂·t·x₂ + ta
  σB_t = −k(1+βt)u + b′tw + d₂·t·x₂ + kt (c = k)
  σ = (−1,−1); region = box ∩ {u ≥ t}; grid TS.
THE SUM = −kβu + b′w + d₂x₂: the EDGE-QUIET slice FORCES
d₂ = 0 (else S⁻ = −2|d₂| < 0: loud at first order);
S⁺ = −2b′, S⁻ = 0 — both c₂-INVISIBLE.

PRE-REGISTERED PREDICTIONS (Theorem E, twice-hand):

E(i) (the c₂-law, d₂ = 0): the effective-tilt shift
  a → a − 2|c₂| (down) / a + 2|c₂| (up):
  DOWN: s⁻ = t²((a−2|c₂|)b′ − kβ − αkβt)/(1+(α+b′)t)
        at w* = t(a−2|c₂|+kβt)/(1+(α+b′)t), x₂* = 2sign(c₂t)
  UP:   s⁺ = min(2+(2α+a+2|c₂|)t, −kβt² − 2b′t)
  The classification shifts along the a-axis; the b′ = 0
  piece-quiet is c₂-ROBUST; the edge-match persists on the
  SHIFTED plane {α = 0, (a−2|c₂|)b′ = kβ}, the match point
  (t, t(a−2|c₂|), −2sign(c₂)) at the x₂-box edge.

E(ii) (the d₂-law, c₂ = 0; outside the slice, exact):
  DOWN: s⁻ = [−2|d₂|t + t²(ab′ − kβ − 2α|d₂| − αkβt)]/
             (1+(α+b′)t)  — the FIRST-ORDER LOUD-POSITIVE
        firing term −2|d₂|t (= S⁻·t, S⁻ = −2|d₂|)
  UP:   s⁺ = min(2+(2α+a)t, −kβt² − 2b′t + 2|d₂|t)
  NOT a pure effective-a shift; |d₂|-symmetric.

(iii) BOTH-COUPLED: the naive crossing-line lemma FALSE —
  the COUNTEREXAMPLE in the chart family at t = 1/4:
  (α,β,a,b′,c₂,d₂,k) = (0,0,−4,−4,8,4,1): the true margin
  4 (at the corner (w,x₂) = (−2,2)) > the crossing-line
  max 3 (L = {x₂ = 1}). The exact (iii) law OPEN (queued).

SPECIMEN TABLES (grid dn: −1/2, −1/4; up: 1/4, 1/2; the
slice balance (w*, x₂*, v) at t = −1/4):
  X1 (−1,−1,1,−1,c₂=1,1): dn (5/16, 3/32) up (9/16, 5/4)
     bal (1/8, −2, 3/32)   class (2, +)  [D18 LIFTED]
  X2 (−1,−1,3,−1,1,1):     dn (1/16, 1/96) up (9/16, 5/4)
     bal (−5/24, −2, 1/96)  class (3, +)  [SHIFTED order-3]
  X3 (0,−1,3,−1,1,1):      dn (0, 0) up (9/16, 5/4)
     bal (−1/4, −2, 0)     class (match) [SHIFTED plane]
  X4 (0,−1,1,−1,1,1):      dn (1/3, 1/10) up (9/16, 5/4)
     bal (3/20, −2, 1/10)  class (2, +)  [match DESTROYED]
  X5 (−1,−1,1,0,1,2):      dn (1/2, 1/8) up (1/8, 1/2)
     bal (1/10, −2, 1/8)   class (pq, c₂-ROBUST: s = 2t²)
  X6 (−1,−1,1,−1,d₂=1,1):  dn (13/16, 41/96) up (17/16, 3/2)
     cross (−13/24, −2, 41/96)  [LOUD-POSITIVE firing]
  X7 (d₂=−1): identical tables (|d₂|-symmetry), x₂** = +2
  STAND (c₂=d₂=0): D18 (1/16, 1/96; 9/16, 5/4); D23
     (0, 0; 9/16, 5/4) — the frozen probe-40 grids.
  CEx at t = 1/4: h(−2,2) = 4 > max_L = 3; the LP == 4.

CHECK COUNT (static, pre-run, recounted from the code):
P43-0: s(0)=0 × 10 = 10; P43-A: (i) dn × 10; P43-B: (i) up
× 10; P43-C: (ii) dn × 4; P43-D: (ii) up × 4; P43-E: (i)
balances × 5; P43-F: (ii) crossings × 2; P43-G: (i) class
(5 arith + 10 signs) = 15; P43-H: (ii) firing (2 + 4) = 6;
P43-I: shifted-match faces = 2; P43-J: STAND = 8; P43-K:
(i) sum faces = 8; P43-L: the counterexample = 4.
TOTAL 88.

Output preserved in m007_sidefree_probe43-output.txt.
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HERE = os.path.dirname(os.path.abspath(__file__))
P8 = _load("m007p8", os.path.join(HERE, "m007_sidefree_probe8.py"))

check = P8.check
lp_max = P8.P7.lp_max


def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def margin_LP_x(al, be, a, bp, c2, d2, k, t):
    """s(t) with BOTH x2-couplings; 4-var LP (u, x2, w, v)."""
    frow = ((F(0), c2 * t, -(1 + al * t), F(-1)), -a * t)
    grow = ((-k * (1 + be * t), d2 * t, bp * t, F(-1)),
            -k * t)
    rrow = ((F(1), F(0), F(0), F(0)), t)
    cons = [frow, grow, rrow] + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def f_x(al, a, c2, t, w, x2):
    return -(1 + al * t) * w + c2 * t * x2 + a * t


def gs_x(be, bp, d2, k, t, w, x2):
    return -k * be * t * t + bp * t * w + d2 * t * x2


def dn_i(al, be, a, bp, c2, k, t):
    # t < 0; the effective tilt a - 2|c2|
    return (t * t * ((a - 2 * abs(c2)) * bp - k * be
                     - al * k * be * t)
            / (1 + (al + bp) * t))


def up_i(al, be, a, bp, c2, k, t):
    # t > 0
    return min(2 + (2 * al + a) * t + 2 * abs(c2) * t,
               -k * be * t * t - 2 * bp * t)


def dn_ii(al, be, a, bp, d2, k, t):
    # t < 0; the firing law
    return ((-2 * abs(d2) * t
             + t * t * (a * bp - k * be - 2 * al * abs(d2)
                        - al * k * be * t))
            / (1 + (al + bp) * t))


def up_ii(al, be, a, bp, d2, k, t):
    # t > 0
    return min(2 + (2 * al + a) * t,
               -k * be * t * t - 2 * bp * t + 2 * abs(d2) * t)


def x2_star(c, t):
    return 2 if c * t > 0 else (-2 if c * t < 0 else F(0))


# the (i)-families: (name, α, β, a, b', c2, d2, k, class)
XF = [
    ("X1", F(-1), F(-1), F(1), F(-1), F(1), F(0), F(1), "2+"),
    ("X2", F(-1), F(-1), F(3), F(-1), F(1), F(0), F(1), "3+"),
    ("X3", F(0), F(-1), F(3), F(-1), F(1), F(0), F(1), "match"),
    ("X4", F(0), F(-1), F(1), F(-1), F(1), F(0), F(1), "2+"),
    ("X5", F(-1), F(-1), F(1), F(0), F(1), F(0), F(2), "pq"),
]

# the (ii)-families: (name, α, β, a, b', c2, d2, k)
XDF = [
    ("X6", F(-1), F(-1), F(1), F(-1), F(0), F(1), F(1)),
    ("X7", F(-1), F(-1), F(1), F(-1), F(0), F(-1), F(1)),
]

# name -> (dn(−1/2), dn(−1/4), up(1/4), up(1/2), bal_w,
# bal_v)
XT = {
    "X1": (F(5, 16), F(3, 32), F(9, 16), F(5, 4),
           F(1, 8), F(3, 32)),
    "X2": (F(1, 16), F(1, 96), F(9, 16), F(5, 4),
           F(-5, 24), F(1, 96)),
    "X3": (F(0), F(0), F(9, 16), F(5, 4),
           F(-1, 4), F(0)),
    "X4": (F(1, 3), F(1, 10), F(9, 16), F(5, 4),
           F(3, 20), F(1, 10)),
    "X5": (F(1, 2), F(1, 8), F(1, 8), F(1, 2),
           F(1, 10), F(1, 8)),
    "X6": (F(13, 16), F(41, 96), F(17, 16), F(3, 2),
           F(-13, 24), F(41, 96)),
    "X7": (F(13, 16), F(41, 96), F(17, 16), F(3, 2),
           F(-13, 24), F(41, 96)),
}

# the STAND families (c2 = d2 = 0): (name, α, β, a, b',
# dn2, dn4, up4, up2) — the frozen probe-40 grids
STAND = [
    ("D18", F(-1), F(-1), F(1), F(-1),
     F(1, 16), F(1, 96), F(9, 16), F(5, 4)),
    ("D23", F(0), F(-1), F(1), F(-1),
     F(0), F(0), F(9, 16), F(5, 4)),
]

CEX = (F(0), F(0), F(-4), F(-4), F(8), F(4), F(1))


def sign_ok(cls, v):
    if cls == "match":
        return v == 0
    return v > 0


def run(fails):
    print("M007 probe 43: Theorem E — the x2-coupled clean")
    print("chart (pre-registered predictions in the")
    print("docstring)")
    # ---- P43-0: s(0) = 0 --------------------------------
    for (nm, al, be, a, bp, c2, d2, k, cls) in XF:
        s0 = margin_LP_x(al, be, a, bp, c2, d2, k, F(0))
        fails = check(f"P43-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    for (nm, al, be, a, bp, c2, d2, k) in XDF:
        s0 = margin_LP_x(al, be, a, bp, c2, d2, k, F(0))
        fails = check(f"P43-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    for (nm, al, be, a, bp, dn2, dn4, up4, up2) in STAND:
        s0 = margin_LP_x(al, be, a, bp, F(0), F(0), F(1),
                         F(0))
        fails = check(f"P43-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    (al, be, a, bp, c2, d2, k) = CEX
    s0 = margin_LP_x(al, be, a, bp, c2, d2, k, F(0))
    fails = check(f"P43-0 CEx: s(0) = {s0} (want 0)",
                 s0 == F(0), fails)
    # ---- P43-A/B/E/G/I/K: the (i)-families ---------------
    for (nm, al, be, a, bp, c2, d2, k, cls) in XF:
        (dn2, dn4, up4, up2, bw, bv) = XT[nm]
        # A: down closed form vs LP
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP_x(al, be, a, bp, c2, d2, k, t)
            fails = check(f"P43-A {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == dn_i(al, be, a, bp,
                                           c2, k, t),
                         fails)
        # B: up closed form vs LP
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP_x(al, be, a, bp, c2, d2, k, t)
            fails = check(f"P43-B {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == up_i(al, be, a, bp,
                                           c2, k, t),
                         fails)
        # E: the slice balance at t = −1/4
        t = F(-1, 4)
        D = 1 + (al + bp) * t
        ws = t * (a - 2 * abs(c2) + k * be * t) / D
        x2s = x2_star(c2, t)
        fv = f_x(al, a, c2, t, ws, x2s)
        gv = gs_x(be, bp, d2, k, t, ws, x2s)
        lbl = (" (b'=0: arithmetic-only)"
               if bp == 0 else "")
        fails = check(f"P43-E {nm}: w* = {ws}, x2* = "
                     f"{x2s}, f = {fv}, g = {gv} (want "
                     f"{bw}, {bv}){lbl}",
                     ws == bw and fv == gv == bv, fails)
        # G: the classification faces
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            fails = check(f"P43-G {nm} t={t}: class {cls} "
                         f"sign holds ({want})",
                         sign_ok(cls, want), fails)
        coeff = (a - 2 * abs(c2)) * bp - k * be
        akb = al * k * be
        if cls == "3+":
            ok = (coeff == 0 and akb != 0)
        elif cls == "match":
            ok = (coeff == 0 and akb == 0)
        elif cls == "pq":
            ok = (bp == 0 and -k * be == F(2))
        else:
            ok = (coeff != 0 and coeff > 0)
        fails = check(f"P43-G {nm}: class {cls} shifted "
                     f"arithmetic (coeff = {coeff}, "
                     f"αkβ = {akb})", ok, fails)
        # K: the (i) sum faces (c2-invisibility)
        if bp != 0:
            s_up = -k * be * F(0) + bp * F(-2) + d2 * F(0)
            s_dn = -k * be * F(0) + bp * F(0) + d2 * F(0)
            fails = check(f"P43-K {nm}: S⁺ = {s_up} = "
                         "−2b' > 0 (c2-invisible)",
                         s_up == -2 * bp and s_up > 0,
                         fails)
            fails = check(f"P43-K {nm}: S⁻ = {s_dn} = 0 "
                         "(c2-invisible)",
                         s_dn == 0, fails)
    # I: the shifted-match faces
    al, be, a, bp, c2, d2, k = F(0), F(-1), F(3), F(-1), \
        F(1), F(0), F(1)
    t = F(-1, 4)
    u0, w0 = t, t * (a - 2 * abs(c2))
    x20 = x2_star(c2, t)
    fv = f_x(al, a, c2, t, w0, x20)
    gv = gs_x(be, bp, d2, k, t, w0, x20)
    fails = check(f"P43-I X3: the shifted match point "
                 f"({u0}, {w0}, {x20}): f = {fv}, g = "
                 f"{gv} (want 0, 0)",
                 fv == 0 and gv == 0, fails)
    fails = check("P43-I X4: the destruction pair — D23's "
                 "dn(−1/4) = 0 (the uncoupled match) ∧ "
                 "X4's dn(−1/4) = 1/10 ≠ 0",
                 STAND[1][5] == F(0) and XT["X4"][1]
                 == F(1, 10) and XT["X4"][1] != 0, fails)
    # ---- P43-C/D/F/H: the (ii)-families ------------------
    for (nm, al, be, a, bp, c2, d2, k) in XDF:
        (dn2, dn4, up4, up2, bw, bv) = XT[nm]
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP_x(al, be, a, bp, c2, d2, k, t)
            fails = check(f"P43-C {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == dn_ii(al, be, a,
                                            bp, d2, k, t),
                         fails)
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP_x(al, be, a, bp, c2, d2, k, t)
            fails = check(f"P43-D {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == up_ii(al, be, a,
                                            bp, d2, k, t),
                         fails)
        # F: the crossing at t = −1/4
        t = F(-1, 4)
        D = 1 + (al + bp) * t
        ws = t * (a + 2 * abs(d2) + k * be * t) / D
        x2s = x2_star(d2, t)
        fv = f_x(al, a, c2, t, ws, x2s)
        gv = gs_x(be, bp, d2, k, t, ws, x2s)
        fails = check(f"P43-F {nm}: w* = {ws}, x2** = "
                     f"{x2s}, f = {fv}, g = {gv} (want "
                     f"{bw}, {bv})",
                     ws == bw and fv == gv == bv, fails)
        # H: the firing faces
        s_dn = bp * F(0) + d2 * x2_star(d2, F(-1, 4))
        fails = check(f"P43-H {nm}: S⁻ = inf sum = "
                     f"{s_dn} = −2|d₂| < 0",
                     s_dn == -2 * abs(d2) and s_dn < 0,
                     fails)
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            fails = check(f"P43-H {nm} t={t}: loud-positive"
                         f" firing ({want} > 0)",
                         want > 0, fails)
    # ---- P43-J: the STAND under the general engine -------
    for (nm, al, be, a, bp, dn2, dn4, up4, up2) in STAND:
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP_x(al, be, a, bp, F(0), F(0),
                            F(1), t)
            fails = check(f"P43-J {nm} t={t}: LP {s} == "
                         f"frozen {want} == c2=d2=0 closed",
                         s == want == dn_i(al, be, a, bp,
                                           F(0), F(1), t),
                         fails)
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP_x(al, be, a, bp, F(0), F(0),
                            F(1), t)
            fails = check(f"P43-J {nm} t={t}: LP {s} == "
                         f"frozen {want} == c2=d2=0 closed",
                         s == want == up_i(al, be, a, bp,
                                           F(0), F(1), t),
                         fails)
    # ---- P43-L: the (iii) counterexample ------------------
    (al, be, a, bp, c2, d2, k) = CEX
    t = F(1, 4)
    fv = f_x(al, a, c2, t, F(-2), F(2))
    gv = gs_x(be, bp, d2, k, t, F(-2), F(2))
    hcorner = min(fv, gv)
    fails = check(f"P43-L CEx: h(−2,2) = min({fv}, {gv}) "
                 f"= {hcorner} (want 4)",
                 hcorner == F(4), fails)
    lv = f_x(al, a, c2, t, F(-2), F(1))
    gv2 = gs_x(be, bp, d2, k, t, F(-2), F(1))
    fails = check(f"P43-L CEx: the crossing-line max "
                 f"(−2,1): f = {lv}, g = {gv2} (want 3, 3)",
                 lv == gv2 == F(3), fails)
    fails = check(f"P43-L CEx: the counterexample inequality"
                 f" {hcorner} > {lv} (4 > 3)",
                 hcorner > lv, fails)
    s = margin_LP_x(al, be, a, bp, c2, d2, k, t)
    fails = check(f"P43-L CEx: the true LP margin = {s} "
                 "(want 4 — the naive lemma fails)",
                 s == F(4), fails)
    return fails


def main():
    fails = []
    fails = run(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
