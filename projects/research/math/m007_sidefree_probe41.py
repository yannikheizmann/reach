"""M007 §6.7 probe 41 — THE k ≥ 2 INTERPLAY AT THE CLEAN
EDGE-QUIET LEVEL (Theorem C_k: the k-general closed forms +
the k-SCALING of the Puiseux classification) — (λ40);
design draft M007-probe41-design-draft.md (twice-handed
BEFORE any registered machine run; the second-hand launch
ses_e0dadb11dffepTm6WzEfkq1NuQ completed SILENTLY with no
text — the THIRTEENTH launch failure, the second
consecutive completed-empty mode; per the binding
discipline no retry, the main-agent fallback IS the second
hand; a pre-draft Fraction-arithmetic assist script
cross-checked ALL hand tables — recorded in the draft's
pass log).

THE k-GENERAL CLEAN CHART (r¹ = −1; coordinates (u, x2, w)):
  σA_t = −(1+αt)w + ta, σB_t = −k(1+βt)u + b'tw + kt
  (c = k FORCED by edge-quiet), σ = (−1,−1); region =
  box ∩ {u ≥ t}; grid TS. THE FIRST-ORDER LAW IS k-BLIND:
  sum = −kβu + b'w: S⁺ = −2b' > 0, S⁻ = 0.

PRE-REGISTERED PREDICTIONS (Theorem C_k, twice-hand):

UP (t > 0): s⁺(t) = min(2 + (2α+a)t, −kβt² − 2b't)
  (the far-corner min; the kt cancels in g(t, −2)).
DOWN (t < 0): s⁻(t) = t²(ab' − kβ − αkβt)/(1 + (α+b')t)
  (the row-tight tent balance at w* = t(a+kβt)/(1+(α+b')t)).

THE k-GENERAL PUISEUX CLASSIFICATION: ab' ≠ kβ: ORDER 2,
sign (ab'−kβ); ab' = kβ ∧ αkβ ≠ 0: ORDER 3, s⁻ ~ −αkβt³
(THE k-SCALING: D18 −1 (k=1), K1 −2 (k=2), K5 −3 (k=3));
ab' = kβ ∧ αkβ = 0: s⁻ ≡ 0 EXACT (the EDGE-MATCH; the
k-scaled parallel retreat (t, ta)).
UNIFICATION: b' = 0 limit −kβt² = C₀t², C₀ = −kβ (J1 the
first k ≥ 2 piece-quiet specimen: s = 2t² both sides).

SPECIMEN TABLES (grid order down: −1/2, −1/4; up: 1/4,
1/2; balance w*(−1/4), v):
  K1 (−1,−1,2,−1,2):   dn (1/8, 1/48)  up (5/8, 3/2)
     bal (−5/12, 1/48)  class (3, +)  ratio −4/3  S⁺ = 2
  K2 (−1,−1,1,−1/2,2): dn (5/14, 1/11) up (3/8, 1)
     bal (−3/11, 1/11)  class (2, +)  S⁺ = 1
  K3 (−1/2,−1,1,−3,2): dn (−1/22, −1/40) up (13/8, 2)
     bal (−1/5, −1/40)  class (2, −)  S⁺ = 6
  K4 (0,−1,2,−1,2):    dn (0, 0)  up (5/8, 3/2)
     bal (−1/2, 0)  class (match; retreat (t, 2t))
  K5 (−1,−1,3,−1,3):   dn (3/16, 1/32) up (11/16, 7/4)
     bal (−5/8, 1/32)  class (3, +)  ratio −2  S⁺ = 2
  J1 (−1,−1,1,0,2):    dn (1/2, 1/8) up (1/8, 1/2)
     bal (−3/10, 1/8) [b'=0: arithmetic-only]
     class (piece-quiet C₀ = −kβ = 2)
  STAND (k = 1, frozen probe-40 grids): D18 dn (1/16,
  1/96) up (9/16, 5/4); D20 dn (1/7, 3/88) up (5/16, 3/4);
  D21 dn (−1/20, −3/112) up (17/16, 3/2); D22 dn (−1/16,
  −1/96) up (7/16, 1/2); D23 dn (0, 0) up (9/16, 5/4).

CHECK COUNT (static, pre-run, recounted from the code):
P41-0: s(0)=0 × 11 = 11; P41-A: down LP × 6 × 2 = 12;
P41-B: up LP × 6 × 2 = 12; P41-C: balance × 6 = 6;
P41-D: sign/zero × 6 × 2 = 12; P41-E: class arith × 6 =
6; P41-F: order-3 ratio × 2 = 2; P41-G: k=1 STAND down+up
× 5 × 4 = 20; P41-H: K4 retreat = 1; P41-I: sum faces
× 5 × 2 = 10. TOTAL 92.

Output preserved in m007_sidefree_probe41-output.txt.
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


def margin_LP(al, be, a, bp, k, t):
    """s(t) = max over box ∩ {u >= t} of min(σA, σB);
    4-var LP (u, x2, w, v); the k-scaled g-row."""
    frow = ((F(0), F(0), -(1 + al * t), F(-1)), -a * t)
    grow = ((-k * (1 + be * t), F(0), bp * t, F(-1)), -k * t)
    rrow = ((F(1), F(0), F(0), F(0)), t)
    cons = [frow, grow, rrow] + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def f_val(al, a, t, w):
    return -(1 + al * t) * w + a * t


def g_val(be, bp, k, t, u, w):
    return -k * (1 + be * t) * u + bp * t * w + k * t


def up_closed(al, be, a, bp, k, t):
    return min(2 + (2 * al + a) * t, -k * be * t * t - 2 * bp * t)


def dn_closed(al, be, a, bp, k, t):
    return (t * t * (a * bp - k * be - al * k * be * t)
            / (1 + (al + bp) * t))


def w_star(al, be, a, bp, k, t):
    return t * (a + k * be * t) / (1 + (al + bp) * t)


# the NEW k >= 2 families: (name, α, β, a, b', k, class)
KFAMS = [
    ("K1", F(-1), F(-1), F(2), F(-1), F(2), "3+"),
    ("K2", F(-1), F(-1), F(1), F(-1, 2), F(2), "2+"),
    ("K3", F(-1, 2), F(-1), F(1), F(-3), F(2), "2-"),
    ("K4", F(0), F(-1), F(2), F(-1), F(2), "match"),
    ("K5", F(-1), F(-1), F(3), F(-1), F(3), "3+"),
    ("J1", F(-1), F(-1), F(1), F(0), F(2), "pq"),
]

# the k = 1 STAND families (frozen probe-40 grids):
# (name, α, β, a, b', class, dn(−1/2), dn(−1/4),
#  up(1/4), up(1/2))
SFAMS = [
    ("D18", F(-1), F(-1), F(1), F(-1),
     F(1, 16), F(1, 96), F(9, 16), F(5, 4)),
    ("D20", F(-1), F(-1), F(1), F(-1, 2),
     F(1, 7), F(3, 88), F(5, 16), F(3, 4)),
    ("D21", F(-1), F(-1), F(1), F(-2),
     F(-1, 20), F(-3, 112), F(17, 16), F(3, 2)),
    ("D22", F(-1), F(1), F(-1), F(-1),
     F(-1, 16), F(-1, 96), F(7, 16), F(1, 2)),
    ("D23", F(0), F(-1), F(1), F(-1),
     F(0), F(0), F(9, 16), F(5, 4)),
]

# the NEW families' pre-registered tables: name ->
# (dn(−1/2), dn(−1/4), up(1/4), up(1/2), bal_w, bal_v)
KTABS = {
    "K1": (F(1, 8), F(1, 48), F(5, 8), F(3, 2),
           F(-5, 12), F(1, 48)),
    "K2": (F(5, 14), F(1, 11), F(3, 8), F(1),
           F(-3, 11), F(1, 11)),
    "K3": (F(-1, 22), F(-1, 40), F(13, 8), F(2),
           F(-1, 5), F(-1, 40)),
    "K4": (F(0), F(0), F(5, 8), F(3, 2),
           F(-1, 2), F(0)),
    "K5": (F(3, 16), F(1, 32), F(11, 16), F(7, 4),
           F(-5, 8), F(1, 32)),
    "J1": (F(1, 2), F(1, 8), F(1, 8), F(1, 2),
           F(-3, 10), F(1, 8)),
}


def sign_ok(cls, v):
    if cls in ("2+", "3+", "pq"):
        return v > 0
    if cls == "2-":
        return v < 0
    return v == 0


def run(fails):
    print("M007 probe 41: Theorem C_k — the k ≥ 2")
    print("interplay (pre-registered predictions in the")
    print("docstring)")
    # ---- P41-0: s(0) = 0 (new + STAND families) --------
    for (nm, al, be, a, bp, k, cls) in KFAMS:
        s0 = margin_LP(al, be, a, bp, k, F(0))
        fails = check(f"P41-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    for (nm, al, be, a, bp, dn2, dn4, up4, up2) in SFAMS:
        s0 = margin_LP(al, be, a, bp, F(1), F(0))
        fails = check(f"P41-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    # ---- P41-A..F: the six new families ---------------
    for (nm, al, be, a, bp, k, cls) in KFAMS:
        (dn2, dn4, up4, up2, bw, bv) = KTABS[nm]
        # A: down closed form vs LP
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP(al, be, a, bp, k, t)
            fails = check(f"P41-A {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == dn_closed(al, be, a,
                                                bp, k, t),
                         fails)
        # B: up closed form vs LP
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP(al, be, a, bp, k, t)
            fails = check(f"P41-B {nm} t={t}: LP {s} == "
                         f"closed {want}",
                         s == want == up_closed(al, be, a,
                                               bp, k, t),
                         fails)
        # C: the balance point at t = −1/4 (J1 flagged
        # arithmetic-only at b' = 0)
        t = F(-1, 4)
        ws = w_star(al, be, a, bp, k, t)
        fv = f_val(al, a, t, ws)
        gv = g_val(be, bp, k, t, t, ws)
        fails = check(f"P41-C {nm}: w* = {ws}, f = {fv}, "
                     f"g = {gv} (want {bw}, {bv})",
                     ws == bw and fv == gv == bv,
                     fails)
        # D: the classification sign/zero face
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            fails = check(f"P41-D {nm} t={t}: class {cls} "
                         f"sign holds ({want})",
                         sign_ok(cls, want), fails)
        # E: the order arithmetic
        abe = a * bp - k * be
        akb = al * k * be
        if cls in ("3+", "3-"):
            ok = (abe == 0 and akb != 0)
        elif cls == "match":
            ok = (abe == 0 and akb == 0)
        elif cls == "pq":
            ok = (bp == 0 and -k * be == F(2))
        else:
            ok = (abe != 0)
        fails = check(f"P41-E {nm}: class {cls} arithmetic "
                     f"(ab'-kβ = {abe}, αkβ = {akb})", ok,
                     fails)
        # F: the order-3 ratio face (K1, K5)
        if cls == "3+":
            t = F(-1, 4)
            ratio = dn_closed(al, be, a, bp, k, t) / (t ** 3)
            want = -akb / (1 + (al + bp) * t)
            fails = check(f"P41-F {nm}: s⁻/t³ = {ratio} "
                         f"(want {want})",
                         ratio == want, fails)
    # ---- P41-G: the k = 1 STAND under this engine -----
    for (nm, al, be, a, bp, dn2, dn4, up4, up2) in SFAMS:
        k = F(1)
        for t, want in ((F(-1, 2), dn2), (F(-1, 4), dn4)):
            s = margin_LP(al, be, a, bp, k, t)
            fails = check(f"P41-G {nm} t={t}: LP {s} == "
                         f"frozen {want} == C_k closed",
                         s == want == dn_closed(al, be, a,
                                                bp, k, t),
                         fails)
        for t, want in ((F(1, 4), up4), (F(1, 2), up2)):
            s = margin_LP(al, be, a, bp, k, t)
            fails = check(f"P41-G {nm} t={t}: LP {s} == "
                         f"frozen {want} == C_k closed",
                         s == want == up_closed(al, be, a,
                                               bp, k, t),
                         fails)
    # ---- P41-H: the K4 k-scaled parallel retreat ------
    al, be, a, bp, k = F(0), F(-1), F(2), F(-1), F(2)
    t = F(-1, 4)
    u0, w0 = t, a * t  # the retreat (t, ta) = (t, 2t)
    fv = f_val(al, a, t, w0)
    gv = g_val(be, bp, k, t, u0, w0)
    fails = check(f"P41-H K4: retreat (t, ta) = ({u0}, "
                 f"{w0}): f = {fv}, g = {gv} (want 0, 0)",
                 fv == 0 and gv == 0, fails)
    # ---- P41-I: the sum faces (K1–K5; k-blind S±) -----
    for (nm, al, be, a, bp, k, cls) in KFAMS:
        if nm == "J1":
            continue  # piece-quiet, not edge-quiet
        s_up = -k * be * F(0) + bp * F(-2)
        s_dn = -k * be * F(0) + bp * F(0)
        fails = check(f"P41-I {nm}: S⁺ = {s_up} = −2b' > 0"
                     " (k-blind)",
                     s_up == -2 * bp and s_up > 0, fails)
        fails = check(f"P41-I {nm}: S⁻ = {s_dn} = 0 ∧ "
                     f"b' = {bp} ≤ 0 (k-blind)",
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
