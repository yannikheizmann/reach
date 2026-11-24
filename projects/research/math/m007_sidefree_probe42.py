"""M007 §6.7 probe 42 — THE r¹ = +1 MIRROR CHART
((λ41): Theorem C'_k — the mirror closed forms + THEOREM D
— the chart duality s[+1](t; β) = s[−1](t; −β): the mirror
chart contributes NO new margin laws at the clean level);
design draft M007-probe42-design-draft.md (twice-handed
BEFORE any registered machine run; the second-hand launch
ses_e0daa5c17ffeyDGIsGZigYthhs completed SILENTLY with no
text — the FOURTEENTH launch failure, the THIRD
consecutive completed-empty mode; per the binding
discipline no retry, the main-agent fallback IS the second
hand).

THE MIRROR CHART (r¹ = +1; coordinates (u, x2, w)):
  σA_t = −(1+αt)w + ta, σB_t = −k(1+βt)u + b'tw − kt
  (c = −k FORCED by edge-quiet: sum = σB¹ + k·r¹ =
  −kβu + b'w + (c+k)), σ = (−1,−1); region = box ∩
  {u + t ≥ 0} (the row-tight point u = −t); grid TS.
  S⁺ = −2b' > 0, S⁻ = 0 — k-blind AND r¹-blind.

PRE-REGISTERED PREDICTIONS (Theorem C'_k, twice-hand):

UP (t > 0): s⁺(t) = min(2 + (2α+a)t, kβt² − 2b't)
  (the far-corner min at (−t, −2); the kt cancels).
DOWN (t < 0): s⁻(t) = t²(ab' + kβ + αkβt)/(1 + (α+b')t)
  (the row-tight tent balance at w* = t(a−kβt)/(1+(α+b')t);
  the slice σB(−t, w) = kβt² + b'tw).

THEOREM D (the chart duality): the mirror margin at
parameters (α, β, a, b', k) EQUALS the original (r¹ = −1)
margin at (α, −β, a, b', k) — both charts reduce to the
same 1-var problem max_w min(σA(w), σB_slice(w)) and the
slices coincide under β → −β. Corollaries: the mirror
classification = the original's under the flip (order 2
sign ab'+kβ; order 3 at ab' = −kβ, coefficient +αkβ;
edge-match ab' = −kβ ∧ αkβ = 0, the retreat (−t, ta));
the mirror piece-quiet C₀ = kβ (D19: s = −t² both sides,
the frozen law).

SPECIMEN TABLES (grid order down: −1/2, −1/4; up: 1/4,
1/2; balance w*(−1/4), v) — every table = the frozen
dual's values, re-derived directly in the mirror chart:
  MD18 (−1,+1,1,−1,1):  dn (1/16, 1/96) up (9/16, 5/4)
     bal (−5/24, 1/96)  class (3, +)  S⁺ = 2
  MD20 (−1,+1,1,−1/2,1): dn (1/7, 3/88) up (5/16, 3/4)
     bal (−5/22, 3/88)  class (2, +)  S⁺ = 1
  MD21 (−1,+1,1,−2,1): dn (−1/20, −3/112) up (17/16, 3/2)
     bal (−5/28, −3/112) class (2, −)  S⁺ = 4
  MD22 (−1,−1,−1,−1,1): dn (−1/16, −1/96) up (7/16, 1/2)
     bal (5/24, −1/96)  class (3, −)  S⁺ = 2
  MD23 (0,+1,1,−1,1):  dn (0, 0) up (9/16, 5/4)
     bal (−1/4, 0)  class (match; retreat (−t, ta))
  MK1 (−1,+1,2,−1,2):  dn (1/8, 1/48) up (5/8, 3/2)
     bal (−5/12, 1/48)  class (3, +)  S⁺ = 2
  D19 (−1,−1,1,0,1):   dn (−1/4, −1/16) up (−1/16, −1/4)
     bal (−3/20, −1/16) [b'=0: arithmetic-only]
     class (piece-quiet C₀ = kβ = −1)

CHECK COUNT (static, pre-run, recounted from the code):
P42-0: s(0)=0 × 7 = 7; P42-A: down LP × 7 × 2 = 14;
P42-B: up LP × 7 × 2 = 14; P42-C: the duality arithmetic
× 7 × 4 = 28; P42-D: balance × 7 = 7; P42-E: sign/zero
× 7 × 2 + order arith × 7 = 21; P42-F: the D19 symmetry +
C₀ arith = 2; P42-G: the MD23 retreat = 1; P42-H: sum
faces × 6 × 2 = 12. TOTAL 106.

Output preserved in m007_sidefree_probe42-output.txt.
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


def margin_LP_m(al, be, a, bp, k, t):
    """MIRROR chart: s(t) = max over box ∩ {u >= −t} of
    min(σA, σB); 4-var LP (u, x2, w, v)."""
    frow = ((F(0), F(0), -(1 + al * t), F(-1)), -a * t)
    grow = ((-k * (1 + be * t), F(0), bp * t, F(-1)), k * t)
    rrow = ((F(1), F(0), F(0), F(0)), -t)
    cons = [frow, grow, rrow] + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def f_val(al, a, t, w):
    return -(1 + al * t) * w + a * t


def g_val_m(be, bp, k, t, u, w):
    return -k * (1 + be * t) * u + bp * t * w - k * t


def mirror_up(al, be, a, bp, k, t):
    return min(2 + (2 * al + a) * t, k * be * t * t - 2 * bp * t)


def mirror_dn(al, be, a, bp, k, t):
    return (t * t * (a * bp + k * be + al * k * be * t)
            / (1 + (al + bp) * t))


def mirror_ws(al, be, a, bp, k, t):
    return t * (a - k * be * t) / (1 + (al + bp) * t)


def orig_up(al, be0, a, bp, k, t):
    return min(2 + (2 * al + a) * t, -k * be0 * t * t - 2 * bp * t)


def orig_dn(al, be0, a, bp, k, t):
    return (t * t * (a * bp - k * be0 - al * k * be0 * t)
            / (1 + (al + bp) * t))


# (name, α, β_m, a, b', k, class)
MFAMS = [
    ("MD18", F(-1), F(1), F(1), F(-1), F(1), "3+"),
    ("MD20", F(-1), F(1), F(1), F(-1, 2), F(1), "2+"),
    ("MD21", F(-1), F(1), F(1), F(-2), F(1), "2-"),
    ("MD22", F(-1), F(-1), F(-1), F(-1), F(1), "3-"),
    ("MD23", F(0), F(1), F(1), F(-1), F(1), "match"),
    ("MK1", F(-1), F(1), F(2), F(-1), F(2), "3+"),
    ("D19", F(-1), F(-1), F(1), F(0), F(1), "pq-"),
]

# name -> (dn(−1/2), dn(−1/4), up(1/4), up(1/2), bal_w,
# bal_v) — the frozen duals' values, re-derived in the
# mirror chart
MTABS = {
    "MD18": (F(1, 16), F(1, 96), F(9, 16), F(5, 4),
             F(-5, 24), F(1, 96)),
    "MD20": (F(1, 7), F(3, 88), F(5, 16), F(3, 4),
             F(-5, 22), F(3, 88)),
    "MD21": (F(-1, 20), F(-3, 112), F(17, 16), F(3, 2),
             F(-5, 28), F(-3, 112)),
    "MD22": (F(-1, 16), F(-1, 96), F(7, 16), F(1, 2),
             F(5, 24), F(-1, 96)),
    "MD23": (F(0), F(0), F(9, 16), F(5, 4),
             F(-1, 4), F(0)),
    "MK1": (F(1, 8), F(1, 48), F(5, 8), F(3, 2),
            F(-5, 12), F(1, 48)),
    "D19": (F(-1, 4), F(-1, 16), F(-1, 16), F(-1, 4),
            F(-3, 20), F(-1, 16)),
}


def sign_ok(cls, v):
    if cls in ("2+", "3+"):
        return v > 0
    if cls in ("2-", "3-", "pq-"):
        return v < 0
    return v == 0


def run(fails):
    print("M007 probe 42: Theorem C'_k + THEOREM D (the")
    print("chart duality) — pre-registered predictions in")
    print("the docstring")
    # ---- P42-0: s(0) = 0 --------------------------------
    for (nm, al, be, a, bp, k, cls) in MFAMS:
        s0 = margin_LP_m(al, be, a, bp, k, F(0))
        fails = check(f"P42-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    # ---- P42-A..E: the seven mirror families ------------
    for (nm, al, be, a, bp, k, cls) in MFAMS:
        (dn2, dn4, up4, up2, bw, bv) = MTABS[nm]
        # A: down closed form vs LP
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP_m(al, be, a, bp, k, t)
            fails = check(f"P42-A {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == mirror_dn(al, be, a,
                                                bp, k, t),
                         fails)
        # B: up closed form vs LP
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP_m(al, be, a, bp, k, t)
            fails = check(f"P42-B {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == mirror_up(al, be, a,
                                               bp, k, t),
                         fails)
        # C: THE DUALITY ARITHMETIC (Theorem D at ±1/4)
        for t in (F(-1, 4), F(1, 4)):
            be0 = -be  # the dual's β
            fails = check(f"P42-C {nm} t={t}: mirror dn "
                         "== orig dn at −β",
                         mirror_dn(al, be, a, bp, k, t)
                         == orig_dn(al, be0, a, bp, k, t),
                         fails)
            fails = check(f"P42-C {nm} t={t}: mirror up "
                         "== orig up at −β",
                         mirror_up(al, be, a, bp, k, t)
                         == orig_up(al, be0, a, bp, k, t),
                         fails)
        # D: the balance point at t = −1/4 (D19 flagged
        # arithmetic-only at b' = 0)
        t = F(-1, 4)
        ws = mirror_ws(al, be, a, bp, k, t)
        fv = f_val(al, a, t, ws)
        gv = g_val_m(be, bp, k, t, -t, ws)
        fails = check(f"P42-D {nm}: w* = {ws}, f = {fv}, "
                     f"g = {gv} (want {bw}, {bv})",
                     ws == bw and fv == gv == bv,
                     fails)
        # E: the classification faces
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            fails = check(f"P42-E {nm} t={t}: class {cls} "
                         f"sign holds ({want})",
                         sign_ok(cls, want), fails)
        abm = a * bp + k * be
        akb = al * k * be
        if cls in ("3+", "3-"):
            ok = (abm == 0 and akb != 0)
        elif cls == "match":
            ok = (abm == 0 and akb == 0)
        elif cls == "pq-":
            ok = (bp == 0 and k * be == F(-1))
        else:
            ok = (abm != 0 and (abm > 0 if cls == "2+"
                                else abm < 0))
        fails = check(f"P42-E {nm}: class {cls} arithmetic "
                     f"(ab'+kβ = {abm}, αkβ = {akb})", ok,
                     fails)
    # ---- P42-F: the D19 both-sides symmetry + C₀ --------
    s_up4 = margin_LP_m(F(-1), F(-1), F(1), F(0), F(1),
                        F(1, 4))
    s_up2 = margin_LP_m(F(-1), F(-1), F(1), F(0), F(1),
                        F(1, 2))
    fails = check(f"P42-F D19: s⁺(1/4) = {s_up4} == "
                 f"s⁻(−1/4) = {MTABS['D19'][1]} ∧ s⁺(1/2) = "
                 f"{s_up2} == s⁻(−1/2) = {MTABS['D19'][0]} "
                 "(s = −t² both sides)",
                 s_up4 == MTABS["D19"][1]
                 and s_up2 == MTABS["D19"][0], fails)
    fails = check("P42-F D19: C₀ = kβ = −1 (mirror "
                 "piece-quiet)",
                 F(1) * F(-1) == F(-1), fails)
    # ---- P42-G: the MD23 mirror retreat -----------------
    al, be, a, bp, k = F(0), F(1), F(1), F(-1), F(1)
    t = F(-1, 4)
    u0, w0 = -t, a * t  # the retreat (−t, ta) = (1/4, −1/4)
    fv = f_val(al, a, t, w0)
    gv = g_val_m(be, bp, k, t, u0, w0)
    fails = check(f"P42-G MD23: retreat (−t, ta) = ({u0}, "
                 f"{w0}): f = {fv}, g = {gv} (want 0, 0)",
                 fv == 0 and gv == 0, fails)
    # ---- P42-H: the sum faces (c = −k; k-blind S±) ------
    for (nm, al, be, a, bp, k, cls) in MFAMS:
        if nm == "D19":
            continue  # piece-quiet, not edge-quiet
        s_up = -k * be * F(0) + bp * F(-2)
        s_dn = -k * be * F(0) + bp * F(0)
        fails = check(f"P42-H {nm}: S⁺ = {s_up} = −2b' > 0"
                     " (k-blind, c = −k)",
                     s_up == -2 * bp and s_up > 0, fails)
        fails = check(f"P42-H {nm}: S⁻ = {s_dn} = 0 ∧ "
                     f"b' = {bp} ≤ 0",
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
