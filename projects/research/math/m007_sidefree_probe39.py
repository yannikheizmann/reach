"""M007 §6.7 probe 39 — D15's θ₀-anchored walk: the depth-≤2
firing of the row-riding (β) — THE DEPTH-1 CARRIER-BRANCH
W-JUMP ((λ38); design draft M007-probe39-design-draft.md,
twice-handed + an ALIVE independent second hand, all tables
in agreement before this registration).

FAMILY D15 (frozen, probe 38): A = (1−t)x₃ − t, B = (1−t)x₁
− t, σ = (−1,−1); region = box [−2,2]³ ∩ {x₁ ≥ t} (ONE row
R = x₁ − t; σB⁰ = −x₁ = −R⁰ coincident, k = 1); s = t² both
sides — the (β) REAL (row-riding, retreat-cancellation).

THE WALK (probe-16 conventions, source-exact): node slice =
the pinned MOVING zero plane (anchor + frame); entries = the
other σ-signed matrix entry + the wall R + BOX3 slacks; the
pinned entry is dropped (≡ 0 on its own slice); VACUITY is
per-t VALUE-BASED (dropped iff grad = 0 AND const = 0 on the
slice at that t); margin = node_margin_box (max over slice ∩
box of min over kept, box also domain); dim = dim_of over
the σ±-pinned feasible set; FIRING = a W-jump at θ₀.

PRE-REGISTERED PREDICTIONS (all twice-hand + second-hand):

Root: s = (1/4, 1/16, 0, 1/16, 1/4); dims (3, 3, 2, 3, 3)
  (θ₀ dip to 2 — THE PIECE; one above P3/C3's dip to 1).

Branch_A (pin σA — the box-carrier branch; slice x₃ =
  t/(1−t)): dims (2, 2, 1, 2, 2) — the SILENT 2→1 dim flip;
  margins t²/(2−t) = (1/10, 1/36, 0, 1/28, 1/6) — P3-4
  verbatim; SILENT (no jump; at t = 0 the −x₁ ∧ x₁ tent
  crosses at 0).

Branch_B (pin σB — the ROW-CARRIER branch; slice x₁ =
  t/(1−t)): dims (2, 2, 2, 2, 2) — NO dim flip; margins
  (1/6, 1/20, 1, 1/12, 1/2): at t ≠ 0 the live wall const
  R = t²/(1−t) CAPS the min (margin t²/(1−t)); at t = 0 R
  is VACUOUS on the slice (dropped) and the margin is the
  −A ∧ box-floor tent −x₃ = x₃+2 at x₃ = −1: value 1 —
  THE W-JUMP 1 → t²/(1−t): FIRES AT DEPTH 1 (slopes
  (5/3, 19/5, ·, 11/3, 1) → ∞). THE HEADLINE: the earliest
  registered (β) firing; mechanism — the single-coincident-
  wall structure has no second wall to cross −A at θ₀.

Child (pin both, under branch_A; slice x₁ = x₃ = t/(1−t)):
  dims (1, 1, 1, 1, 1) constant; margins (1/6, 1/20, 2,
  1/12, 1/2) — P3-5/Z′-R9 VERBATIM (t ≠ 0 the R-cap
  t²/(1−t); t = 0 box-only 2): the DOUBLE-VACUITY JUMP,
  slopes (11/3, 39/5, 23/3, 3): fires at depth 2 — the
  REDUNDANT BACKSTOP.

Vacuity census: branch_B R vacuous ⟺ t = 0; child R
  vacuous ⟺ t = 0 (R ≡ t²/(1−t) on both slices).

Fixed checks: the θ₀ tent attainer (0, 0, −1) has min(−A,
box) = 1; the jump strict (m_B(0) = 1 > m_B(t), t ≠ 0);
branch_B slopes 11/3 (t = 1/4), 19/5 (t = −1/4); child
slopes 23/3 (t = 1/4), 39/5 (t = −1/4); the census: P3
branch_B m(0) = 0 and C3 branch_B m(0) = 0 (their second
wall x₃ stays live and crosses −A: the two-wall families'
carrier branches are silent — the depth-1 firing is UNIQUE
to D15's single-wall structure).

CHECK COUNT (static, pre-run, recounted from the code):
D15-1: s (5) + root dim (5) = 10; D15-2: frame+dim+margin
×5 = 15; D15-3: 15; D15-4: 15; D15-5: 2 vacuity ×5 = 10;
D15-6: attainer (1) + jump strict (4) + branch_B slopes (2)
+ child slopes (2) + P3 frame+margin (2) + C3 frame+margin
(2) = 13. TOTAL 78.

Output preserved in m007_sidefree_probe39-output.txt.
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
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
restrict = P8.P7.restrict

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
BOX3 = P8.P7.M.box_entries(3)


def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def root_s3(rowA, rowB, wall_rows):
    """s = max over walls ∩ box of min(−A, −B); 4-var LP."""
    cons = [rowA, rowB] + wall_rows + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def is_vac(form, x0, Z):
    grad, const = restrict(form, x0, Z)
    return all(g == 0 for g in grad) and const == 0


def part_D15(fails):
    print("Family D15 (row-riding (β)): the θ₀-anchored walk")
    s_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    rdim_tab = {F(-1, 2): 3, F(-1, 4): 3, F(0): 2,
                F(1, 4): 3, F(1, 2): 3}
    ba_tab = {F(-1, 2): F(1, 10), F(-1, 4): F(1, 36), F(0): F(0),
              F(1, 4): F(1, 28), F(1, 2): F(1, 6)}
    bb_tab = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 20), F(0): F(1),
              F(1, 4): F(1, 12), F(1, 2): F(1, 2)}
    cb_tab = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 20), F(0): F(2),
              F(1, 4): F(1, 12), F(1, 2): F(1, 2)}
    for t in TS:
        Af = (F(0), F(0), F(1) - t, -t)
        Bf = (F(1) - t, F(0), F(0), -t)
        Rf = (F(1), F(0), F(0), -t)
        # ---- root -------------------------------------------------
        rowA = ((F(0), F(0), t - F(1), F(-1)), -t)
        rowB = ((t - F(1), F(0), F(0), F(-1)), -t)
        walls = [((F(1), F(0), F(0), F(0)), t)]
        s = root_s3(rowA, rowB, walls)
        fails = check(f"D15-1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        ent_root = ([("A", Af, F(-1)), ("B", Bf, F(-1)),
                     ("R", Rf, F(1))] + BOX3)
        dr = dim_of(ent_root, 3)
        fails = check(f"D15-1 t={t}: root dim {dr} "
                     f"(want {rdim_tab[t]})",
                     dr == rdim_tab[t], fails)
        # ---- branch_A (pin σA): slice x3 = t/(1−t) ----------------
        x0A = (t, F(0), t / (F(1) - t))
        ZA = ((F(1), F(0), F(0)), (F(0), F(1), F(0)))
        fails = check(f"D15-2 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        entA = ([("P", Bf, F(-1)), ("R", Rf, F(1))] + BOX3)
        dA = dim_of([("g", Af, F(1)), ("g", Af, F(-1))] + entA, 3)
        fails = check(f"D15-2 t={t}: branch_A dim {dA} (want "
                     f"{2 if t != 0 else 1})",
                     dA == (2 if t != 0 else 1), fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"D15-2 t={t}: branch_A margin {mA} "
                     f"(want {ba_tab[t]})", mA == ba_tab[t], fails)
        # ---- branch_B (pin σB): slice x1 = t/(1−t) ----------------
        x0B = (t / (F(1) - t), F(0), t)
        ZB = ((F(0), F(1), F(0)), (F(0), F(0), F(1)))
        fails = check(f"D15-3 t={t}: branch_B frame",
                     frame_ok([Bf], x0B, ZB), fails)
        entB = ([("P", Af, F(-1)), ("R", Rf, F(1))] + BOX3)
        dB = dim_of([("g", Bf, F(1)), ("g", Bf, F(-1))] + entB, 3)
        fails = check(f"D15-3 t={t}: branch_B dim {dB} (want 2)",
                     dB == 2, fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"D15-3 t={t}: branch_B margin {mB} "
                     f"(want {bb_tab[t]})", mB == bb_tab[t], fails)
        # ---- child (pin both): slice x1 = x3 = t/(1−t) ------------
        x0C = (t / (F(1) - t), F(0), t / (F(1) - t))
        ZC = ((F(0), F(1), F(0)),)
        fails = check(f"D15-4 t={t}: child frame",
                     frame_ok([Af, Bf], x0C, ZC), fails)
        entC = [("R", Rf, F(1))] + BOX3
        dC = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entC,
                    3)
        fails = check(f"D15-4 t={t}: child dim {dC} (want 1)",
                     dC == 1, fails)
        mC = node_margin_box(entC, x0C, ZC)
        fails = check(f"D15-4 t={t}: child margin {mC} "
                     f"(want {cb_tab[t]})", mC == cb_tab[t], fails)
        # ---- vacuity census ---------------------------------------
        fails = check(f"D15-5 t={t}: branch_B R "
                     f"{'vacuous' if t == 0 else 'kept'}",
                     is_vac(Rf, x0B, ZB) == (t == 0), fails)
        fails = check(f"D15-5 t={t}: child R "
                     f"{'vacuous' if t == 0 else 'kept'}",
                     is_vac(Rf, x0C, ZC) == (t == 0), fails)
    # ---- fixed checks (t-independent) -----------------------------
    # the θ₀ tent attainer: min(−A, box slacks) at (0, 0, −1) = 1
    att = (F(0), F(0), F(-1))
    min_att = -att[2]  # −A₀ = −x₃ = 1
    box_vals = [att[0] + F(2), F(2) - att[0], att[1] + F(2),
                F(2) - att[1], att[2] + F(2), F(2) - att[2]]
    fails = check("D15-6 θ₀ tent attainer (0,0,−1): "
                 "min(−A, box) = 1",
                 min(min_att, *box_vals) == F(1), fails)
    # the jump strict: m_B(0) = 1 > m_B(t) for t ≠ 0
    for t in (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2)):
        fails = check(f"D15-6 t={t}: jump strict 1 > {bb_tab[t]}",
                     F(1) > bb_tab[t], fails)
    # slopes
    fails = check("D15-6 branch_B slope at 1/4: 11/3",
                 (F(1) - F(1, 12)) / F(1, 4) == F(11, 3), fails)
    fails = check("D15-6 branch_B slope at −1/4: 19/5",
                 (F(1) - F(1, 20)) / F(1, 4) == F(19, 5), fails)
    fails = check("D15-6 child slope at 1/4: 23/3",
                 (F(2) - F(1, 12)) / F(1, 4) == F(23, 3), fails)
    fails = check("D15-6 child slope at −1/4: 39/5",
                 (F(2) - F(1, 20)) / F(1, 4) == F(39, 5), fails)
    return fails


def census_P3C3(fails):
    """The two-wall families' carrier branches are SILENT at
    θ₀: the second wall x₃ stays live and crosses −A at 0
    (P3: slice x₁ = 0, kept −x₃ ∧ x₃; C3: + x₂)."""
    print("Census: P3 / C3 branch_B at θ₀ (silent, want 0)")
    # P3 at t = 0: A = x₃, B = x₁; walls x₁, x₃
    Bf_P3 = (F(1), F(0), F(0), F(0))
    Af_P3 = (F(0), F(0), F(1), F(0))
    x0 = (F(0), F(0), F(0))
    Z = ((F(0), F(1), F(0)), (F(0), F(0), F(1)))
    fails = check("P3 branch_B frame at θ₀",
                 frame_ok([Bf_P3], x0, Z), fails)
    ent = ([("P", Af_P3, F(-1)), ("F", Af_P3, F(1)),
            ("G", Bf_P3, F(1))] + BOX3)
    m = node_margin_box(ent, x0, Z)
    fails = check(f"P3 branch_B margin {m} (want 0)", m == F(0),
                 fails)
    # C3 at t = 0: A = x₃, B = x₁; walls x₁, x₃, x₂
    fails = check("C3 branch_B frame at θ₀",
                 frame_ok([Bf_P3], x0, Z), fails)
    ent = ([("P", Af_P3, F(-1)), ("F", Af_P3, F(1)),
            ("G", Bf_P3, F(1)),
            ("G2", (F(0), F(1), F(0), F(0)), F(1))] + BOX3)
    m = node_margin_box(ent, x0, Z)
    fails = check(f"C3 branch_B margin {m} (want 0)", m == F(0),
                 fails)
    return fails


def main():
    print("M007 §6.7 probe 39: D15's θ₀-anchored walk — the")
    print("depth-1 carrier-branch W-jump (pre-registered")
    print("predictions in the docstring)")
    fails = []
    fails = part_D15(fails)
    fails = census_P3C3(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
