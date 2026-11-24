"""M007 §6.7 probe 40 — THE EDGE-QUIET/PUISEUX GENERAL LAW
(Theorem C: the edge-quiet CLOSED FORMS both sides + the
order-2/3/edge-match classification + the C0 = −β
unification) — (λ39); design draft
M007-probe40-design-draft.md (twice-handed BEFORE any
machine run; the second-hand launch
ses_e0db17060ffePzBKw4orC33cfA completed SILENTLY with no
text — the TWELFTH launch failure; per the binding
discipline no retry, the main-agent fallback IS the second
hand; the frozen probe-38 output is the cross-check
authority).

THE CLEAN CHART (r¹ = −1; coordinates (u, x2, w)):
  σA_t = −(1+αt)w + ta, σB_t = −(1+βt)u + b'tw + t,
  σ = (−1,−1); region = box ∩ {u ≥ t}; grid TS.
THE EDGE-QUIET SLICE (c = 1 built in, b' < 0): sum =
−βu + b'w: S⁺ = −2b' > 0 (fires up), S⁻ = 0 (quiet down,
the inf ONLY at the both-zero edge).

PRE-REGISTERED PREDICTIONS (Theorem C, twice-hand):

UP (t > 0): s⁺(t) = min(2 + (2α+a)t, −2b't − βt²)
  (both forms decrease in w: the far-corner min).
DOWN (t < 0): s⁻(t) = t²(ab' − β − αβt)/(1 + (α+b')t)
  (the row-tight tent balance at w* = t(βt+a)/(1+(α+b')t)).

THE PUISEUX CLASSIFICATION: ab' ≠ β: ORDER 2, sign
  (ab'−β); ab' = β ∧ αβ ≠ 0: ORDER 3, s⁻ ~ −αβt³;
  ab' = β ∧ αβ = 0: s⁻ ≡ 0 EXACT (THE EDGE-MATCH: the
  planes {α = 0, ab' = β} ∪ {β = 0, a = 0}).
UNIFICATION: b' = 0 limit −βt² = C₀t² with C₀ = −β
  (Theorem B recovered; D15/D17 verbatim).

SPECIMEN TABLES (grid order down: −1/2, −1/4; up: 1/4,
1/2; balance w*(−1/4), v):
  D18 (−1,−1,1,−1):  dn (1/16, 1/96) up (9/16, 5/4)
     bal (−5/24, 1/96)  class (3, +)  ratio −2/3
  D20 (−1,−1,1,−1/2): dn (1/7, 3/88) up (5/16, 3/4)
     bal (−5/22, 3/88)  class (2, +)  S⁺ = 1
  D21 (−1,−1,1,−2):  dn (−1/20, −3/112) up (17/16, 3/2)
     bal (−5/28, −3/112) class (2, −)  S⁺ = 4
  D22 (−1,1,−1,−1): dn (−1/16, −1/96) up (7/16, 1/2)
     bal (5/24, −1/96)  class (3, −)  ratio +2/3
  D23 (0,−1,1,−1):   dn (0, 0) up (9/16, 5/4)
     bal (−1/4, 0)  class (match)
  D15 (−1,−1,1,0):   dn (1/4, 1/16) up (1/16, 1/4)
     class (2, +, piece-quiet C₀ = 1)
  D17 (−1,0,1,0):    dn (0, 0) up (0, 0)
     class (all-orders match)

CHECK COUNT (static, pre-run, recounted from the code):
P40-0: s(0) = 0 × 7 = 7; P40-A: down LP × 5 × 2 = 10;
P40-B: up LP × 5 × 2 = 10; P40-C: balance × 5 = 5;
P40-D: sign/zero × 5 × 2 = 10; P40-E: class arith × 5 =
5; P40-F: order-3 ratio × 2 = 2; P40-G: D15/D17 down+up
LP (8) + class arith (2) = 10; P40-H: sum faces × 4 × 2
= 8. TOTAL 67.

Output preserved in m007_sidefree_probe40-output.txt.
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

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))


def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def margin_LP(al, be, a, bp, t):
    """s(t) = max over box ∩ {u >= t} of min(σA, σB);
    4-var LP (u, x2, w, v)."""
    frow = ((F(0), F(0), -(1 + al * t), F(-1)), -a * t)
    grow = ((-(1 + be * t), F(0), bp * t, F(-1)), -t)
    rrow = ((F(1), F(0), F(0), F(0)), t)
    cons = [frow, grow, rrow] + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def f_val(al, a, t, w):
    return -(1 + al * t) * w + a * t


def g_val(be, bp, t, u, w):
    return -(1 + be * t) * u + bp * t * w + t


def up_closed(al, be, a, bp, t):
    return min(2 + (2 * al + a) * t, -2 * bp * t - be * t * t)


def dn_closed(al, be, a, bp, t):
    return (t * t * (a * bp - be - al * be * t)
            / (1 + (al + bp) * t))


def w_star(al, be, a, bp, t):
    return t * (be * t + a) / (1 + (al + bp) * t)


# (name, α, β, a, b′, class) — class: (order, sign) or match
FAMS = [
    ("D18", F(-1), F(-1), F(1), F(-1), "3+"),
    ("D20", F(-1), F(-1), F(1), F(-1, 2), "2+"),
    ("D21", F(-1), F(-1), F(1), F(-2), "2-"),
    ("D22", F(-1), F(1), F(-1), F(-1), "3-"),
    ("D23", F(0), F(-1), F(1), F(-1), "match"),
]

# the pre-registered grid tables (name -> (dn(t=-1/2),
# dn(t=-1/4), up(t=1/4), up(t=1/2), bal_w, bal_v))
TABS = {
    "D18": (F(1, 16), F(1, 96), F(9, 16), F(5, 4),
            F(-5, 24), F(1, 96)),
    "D20": (F(1, 7), F(3, 88), F(5, 16), F(3, 4),
            F(-5, 22), F(3, 88)),
    "D21": (F(-1, 20), F(-3, 112), F(17, 16), F(3, 2),
            F(-5, 28), F(-3, 112)),
    "D22": (F(-1, 16), F(-1, 96), F(7, 16), F(1, 2),
            F(5, 24), F(-1, 96)),
    "D23": (F(0), F(0), F(9, 16), F(5, 4),
            F(-1, 4), F(0)),
    "D15": (F(1, 4), F(1, 16), F(1, 16), F(1, 4)),
    "D17": (F(0), F(0), F(0), F(0)),
}


def sign_ok(cls, v):
    if cls == "2+" or cls == "3+":
        return v > 0
    if cls == "2-" or cls == "3-":
        return v < 0
    return v == 0


def run(fails):
    print("M007 probe 40: Theorem C — the edge-quiet")
    print("closed forms + the Puiseux classification")
    print("(pre-registered predictions in the docstring)")
    # ---- P40-0: s(0) = 0 for all seven families ----------
    for (nm, al, be, a, bp, cls) in FAMS:
        s0 = margin_LP(al, be, a, bp, F(0))
        fails = check(f"P40-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    for nm in ("D15", "D17"):
        al, be, a, bp = F(-1), F(-1), F(1), F(0)
        if nm == "D17":
            be = F(0)
        s0 = margin_LP(al, be, a, bp, F(0))
        fails = check(f"P40-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    # ---- P40-A/B/C/D/E/F: the five edge families ---------
    for (nm, al, be, a, bp, cls) in FAMS:
        (dn2, dn4, up4, up2, bw, bv) = TABS[nm]
        # A: down closed form vs LP
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP(al, be, a, bp, t)
            fails = check(f"P40-A {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == dn_closed(al, be, a,
                                                bp, t),
                         fails)
        # B: up closed form vs LP
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP(al, be, a, bp, t)
            fails = check(f"P40-B {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == up_closed(al, be, a,
                                                bp, t),
                         fails)
        # C: the balance point at t = −1/4
        t = F(-1, 4)
        ws = w_star(al, be, a, bp, t)
        fv = f_val(al, a, t, ws)
        gv = g_val(be, bp, t, t, ws)
        fails = check(f"P40-C {nm}: w* = {ws}, f = {fv}, "
                     f"g = {gv} (want {bw}, {bv})",
                     ws == bw and fv == gv == bv,
                     fails)
        # D: the classification sign/zero face
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            fails = check(f"P40-D {nm} t={t}: class {cls} "
                         f"sign holds ({want})",
                         sign_ok(cls, want), fails)
        # E: the order arithmetic
        abe = a * bp - be
        apb = al * be
        if cls == "3+" or cls == "3-":
            ok = (abe == 0 and apb != 0)
        elif cls == "match":
            ok = (abe == 0 and apb == 0)
        else:
            ok = (abe != 0)
        fails = check(f"P40-E {nm}: class {cls} arithmetic "
                     f"(ab'-β = {abe}, αβ = {apb})", ok,
                     fails)
        # F: the order-3 ratio face (D18, D22)
        if cls in ("3+", "3-"):
            t = F(-1, 4)
            ratio = dn_closed(al, be, a, bp, t) / (t ** 3)
            want = -apb / (1 + (al + bp) * t)
            fails = check(f"P40-F {nm}: s⁻/t³ = {ratio} "
                         f"(want {want})",
                         ratio == want, fails)
    # ---- P40-G: the unification faces (D15, D17) ---------
    for nm, be in (("D15", F(-1)), ("D17", F(0))):
        al, a, bp = F(-1), F(1), F(0)
        (dn2, dn4, up4, up2) = TABS[nm]
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP(al, be, a, bp, t)
            fails = check(f"P40-G {nm} t={t}: LP {s} == "
                         f"−βt² {want}",
                         s == want == -be * t * t, fails)
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP(al, be, a, bp, t)
            fails = check(f"P40-G {nm} t={t}: LP {s} == "
                         f"up-closed {want}",
                         s == want == up_closed(al, be, a,
                                                bp, t),
                         fails)
        fails = check(f"P40-G {nm}: b' = 0 ∧ C₀ = −β = "
                     f"{-be}",
                     bp == 0, fails)
    # ---- P40-H: the sum faces (D20–D23) ------------------
    for (nm, al, be, a, bp, cls) in FAMS:
        if nm == "D18":
            continue  # frozen (probe 38)
        # sum = −βu + b'w (c = 1): S⁺ = sum(0,−2) = −2b'
        s_up = -be * F(0) + bp * F(-2)
        s_dn = -be * F(0) + bp * F(0)
        fails = check(f"P40-H {nm}: S⁺ = {s_up} = −2b' > 0",
                     s_up == -2 * bp and s_up > 0, fails)
        fails = check(f"P40-H {nm}: S⁻ = {s_dn} = 0 ∧ "
                     f"b' = {bp} ≤ 0 (piece-monotone)",
                     s_dn == 0 and bp <= 0, fails)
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
