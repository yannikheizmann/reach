#!/usr/bin/env python3
"""M007 §6.7 probe 12 (2026-11-22): the BOX-HOSTED riding-wall
case — machine specimens for (λ9) (the (λ8c)(α) residue).

CONTEXT (the resolution being probed; registered only after
this run). The (λ8c)(α) residue asked whether the
riding-wall (β) analysis survives when the riding wall is a
BOX FACET (which never moves) — conjectured to need a
separate pinned-inert lemma. The resolution: box walls are
M′ entries with ZERO MOTION, so the (κ) ansatz covers them
verbatim (w₁ = 0 and/or γ₁ = 0 are legitimate parameter
values; the crossing law never uses the wall's identity).
The (κ) sub-case map then gives: (i) b₀ < h*: the root FIRES
down; (ii) b₀ = h*: γ₁ = b₁ (incl. the fully-static box/box
case, which is empty-or-inert, never silent-positive) or
one side s < 0; (iii) an M′ binder at the crossing height:
coincident-opposed, UNCLEAN; (iv) anything else: first-order
reach, fires. NO clean box-hosted (β).

SECONDARY FINDING (a dated correction of the (κ) remark's
parenthetical, machine-checked here): the remark claimed the
up-side branch vacuity jump is M′-wall-specific because "a
box slack never vanishes on the slice". WRONG as stated:
the RIDING box facet's slack (2−x₁ on the facet x₁ = 2) is
≡ 0 on the coincident branch slice at t = 0 — exactly
vacuous, DROPPED by the registered value-based convention —
so the jump fires verbatim with a box-facet riding wall
(family VB below: t_A(0) = 1/2 = the B/C tent peak
(h*−b₀)/2, while near t the box-facet slack enters at
O(t²)-values t²/(1+t): |Δ|/|t| → ∞). What IS
wall-identity-specific is only the CAP-side entry (a box cap
never sits at the locus), which the exclusion never needed.
The original remark text stands; the correction is dated.

FAMILIES (box [−2, 2]²; the riding wall = the right facet
x₁ ≤ 2, i.e. the BOX ENTRY 2−x₁; cap C: x₂ ≤ 1+t (M′,
γ₁ = 1); A_t = x₁ + t·x₂ − t − 2 (σ+1: the A-edge x₁ =
2+t−t·x₂ rides the facet at t = 0); B_t = x₂ − b₀ − t
(σ+1); TS = (−1/2, −1/4, 0, 1/4, 1/2); h* = a₁/q = 1).

Family VB (b₀ = 0; the box-hosted twin of probe 9's V):
  B0  frames ok: branch_A slice {A = 0}: x0 = (2+t, 0),
      Z = [(−t, 1)]; branch_B slice {B = 0}: x0 = (0, t),
      Z = [(1, 0)].
  B1  root s: t > 0: s⁺ = t² (the sliver product); t < 0:
      s⁻ = −t (the crossing law at w₁ = 0, b₁ = 1:
      s⁻ = t[(b₀−h*)+b₁t]/(1−qt) = t(t−1)/(1−t) = −t):
      (1/2, 1/4, 0, 1/16, 1/4) — the (β)-attempt FIRES
      down (first-order on the down side).
  B2  root dims (2, 1, 2): the riding segment at t = 0,
      2-dim sliver/region both sides.
  B3  branch_A dims (1,1,1,1,1) — CONSTANT (the jump fires
      with NO dim motion, the (θ)(v) mode).
  B4  branch_A margins t_A = t²/(1+t) UP (the W∩C
      crossing), t_A = −t DOWN (the B∩W crossing at x2 = 0;
      see (p12-2)):
      (1/2, 1/4, 1/2, 1/20, 1/6) — t_A(0) = 1/2 (the
      B/C tent peak (h*−b₀)/2: the box-facet slack
      exactly-vacuous at t = 0, dropped), t_A → 0 both
      sides: THE BOX-FACET VACUITY JUMP (slopes at ±1/4:
      1 and 9/5, → ∞).
  B5  branch_B dims (1, 1, 0, None, None) — the up side
      empties (the A-edge exits the box).
  B6  vacuity census: at t = 0 the box-facet slack
      (2−x₁) ≡ 0 on the branch_A slice (VACUOUS, dropped;
      B and C kept); at t = 1/4 it is KEPT (gradient t ≠
      0).

Family VBc (b₀ = h* = 1; the box-hosted twin of probe 9's
  Vc; γ₁ = b₁ = 1: the collapse case):
  C0  frames ok: branch_B x0 = (0, 1+t), Z = [(1, 0)];
      the apex child point (2−t², 1+t).
  C1  root s ≡ 0 (all five t) — QUIET (B ≤ 0 on all of
      R_{M′}, attained on the x₂ = 1+t strip).
  C2  root dims (1, 0, 1) — the collapse dip.
  C3  branch_B dims (1, 0, 1) — dim-FLIP with SILENT
      margin t_B = t²/2: (1/8, 1/32, 0, 1/32, 1/8).
  C4  branch_B vacuity: the cap entry C ≡ 0 on the
      branch_B slice at ALL t (the slice IS the cap line:
      dropped; the margin is the A/box-facet tent).
  C5  branch_A dims (0,0,0,0,0), margin ≡ 0 (the B/C
      opposed pair caps the min at 0) — QUIET.
  C6  apex child margins: (1/4, 1/16, 1, 1/16, 1/4) — at
      t = 0 both the cap C and the box-facet slack are
      exactly vacuous (dropped: box-only margin 1); near:
      min(t², …) = t²: the DOUBLE-VACUITY JUMP (slopes
      (1−t²)/|t| = (3/2, 15/4, 15/4, 3/2) → ∞).

CORRECTION (p12-1) [2026-11-22, after run-1 FAILED, before
run-2]: the cap form Cform was ENCODED with a sign flip
(x2 + 1 + t instead of (1+t) − x2), so the cap entry acted
as a floor instead of a ceiling; 25 checks failed on run-1,
all traceable to this single root cause (branch_A margins,
VBc root/branch dims, the C-vacuity census). The
PREDICTIONS were unaffected (they were derived from the
intended geometry); only the encoding was wrong. Run-1
preserved verbatim at m007_sidefree_probe12-run1-FAILED.txt.
All non-C-dependent checks passed on run-1 (frames, root s
for both families, VB root/branch dims, apex margins).

CORRECTION (p12-2) [2026-11-22, after run-2 FAILED, before
run-3]: the DOWN-side branch_A law was mis-predicted. I
guessed t_A(t<0) = t²/(1+t) (the up-side law, both sides);
WRONG: for t < 0 the box-facet slack W = t(x2−1) is
DECREASING in x2 (for t > 0 it is increasing), so the
down-side tent peak sits at the B∩W crossing x2 = 0 with
value −t, not at the W∩C crossing. Correct two-sided law:
t_A(t) = t²/(1+t) for t > 0, t_A(t) = −t for t < 0 (on TS;
the two coincide ONLY at t = −1/2, which is why run-2
passed there and failed at t = −1/4: got 1/4, predicted
1/12). FIRING CONCLUSION UNCHANGED: t_A → 0 from both
sides, so |Δt_A|/|t| = (1/2 − t_A)/|t| → ∞; the down side
is in fact first-order (an even STRONGER departure). This
matches the registered (κ)(i) prose ("≤ max W-val =
O(|t|) down") — the guess had over-refined it. Run-2
preserved verbatim at m007_sidefree_probe12-run2-FAILED.txt;
all 86 other checks passed on run-2.

Output preserved in m007_sidefree_probe12-output.txt.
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
P7 = P8.P7

check = P8.check
lp_max = P8.lp_max
restrict = P7.restrict
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX2 = P8.BOX2
TS = P8.TS   # (−1/2, −1/4, 0, 1/4, 1/2)


def vac(form, x0, Z):
    grad, const = restrict(form, x0, Z)
    return all(g == 0 for g in grad) and const == 0


# ---- family VB / VBc forms ----------------------------------------------
# A_t = x1 + t·x2 − t − 2  (σ+1; edge x1 = 2 + t − t·x2, rides the
#     right box facet x1 = 2 at t = 0)
# cap C: x2 ≤ 1 + t (σ+1 entry: value 1 + t − x2)

def Aform(t):
    return (F(1), t, -t - F(2))


def Bform(t, b0):
    return (F(0), F(1), -b0 - t)


def Cform(t):
    # cap value (1+t) − x2 (σ+1 entry; NOT x2 + 1 + t — see (p12-1))
    return (F(0), F(-1), F(1) + t)


def root_s(t, b0):
    """s = max over box ∩ {x2 ≤ 1+t} of min(A, B)."""
    cons = [((F(1), t, F(-1)), t + F(2)),          # A ≥ v
            ((F(0), F(1), F(-1)), b0 + t),         # B ≥ v
            ((F(0), F(-1), F(0)), -(F(1) + t))]   # −x2 ≥ −(1+t)
    cons = cons + [((F(1), F(0), F(0)), F(-2)),
                   ((F(-1), F(0), F(0)), F(-2)),
                   ((F(0), F(1), F(0)), F(-2)),
                   ((F(0), F(-1), F(0)), F(-2))]
    return lp_max((F(0), F(0), F(1)), cons)


def root_entries(t, b0):
    return ([("A", Aform(t), F(1)), ("B", Bform(t, b0), F(1)),
             ("C", Cform(t), F(1))] + BOX2)


def part_VB(fails):
    print("Family VB (box-hosted twin of V: the riding wall is the")
    print("  right box FACET; the root fires down; the branch fires")
    print("  by the BOX-FACET vacuity jump at constant dim)")
    s_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): 2, F(-1, 4): 2, F(0): 1,
               F(1, 4): 2, F(1, 2): 2}
    bdim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 1,
                F(1, 4): 1, F(1, 2): 1}
    bbdim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
                 F(1, 4): None, F(1, 2): None}
    ta_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(1, 2),
             F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    for t in TS:
        Af, Bf, Cf = Aform(t), Bform(t, F(0)), Cform(t)
        x0A = (F(2) + t, F(0))
        ZA = ((F(-t), F(1)),)
        x0B = (F(0), t)
        ZB = ((F(1), F(0)),)
        fails = check(f"B0 t={t}: frames",
                     frame_ok([Af], x0A, ZA) and frame_ok([Bf], x0B, ZB),
                     fails)
        s = root_s(t, F(0))
        fails = check(f"B1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"B2 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(t, F(0)), 2) == dim_tab[t],
                     fails)
        # branch_A: slice {A = 0}; entries B, C + BOX2 (the riding
        # wall IS the box facet: its slack is the BOX2 entry 2−x1).
        bA = [("B", Bf, F(1)), ("C", Cf, F(1))] + BOX2
        fails = check(f"B3 t={t}: branch_A dim (want {bdim_tab[t]})",
                     dim_of([("g", Af, F(1)), ("g", Af, F(-1))] + bA, 2)
                     == bdim_tab[t], fails)
        ma = node_margin_box(bA, x0A, ZA)
        fails = check(f"B4 t={t}: branch_A margin {ma} "
                     f"(want {ta_tab[t]})", ma == ta_tab[t], fails)
        # branch_B: slice {B = 0}; entries A, C + BOX2.
        bB = [("A", Af, F(1)), ("C", Cf, F(1))] + BOX2
        fails = check(f"B5 t={t}: branch_B dim (want {bbdim_tab[t]})",
                     dim_of([("g", Bf, F(1)), ("g", Bf, F(-1))] + bB, 2)
                     == bbdim_tab[t], fails)
    # B4b: jump slopes at ±1/4 (down law −t: slope 1; see (p12-2))
    for t, want in ((F(1, 4), F(9, 5)), (F(-1, 4), F(1))):
        ma = node_margin_box([("B", Bform(t, F(0)), F(1)),
                              ("C", Cform(t), F(1))] + BOX2,
                             (F(2) + t, F(0)), ((F(-t), F(1)),))
        fails = check(f"B4b t={t}: slope {(F(1, 2) - ma) / abs(t)} "
                     f"(want {want})",
                     (F(1, 2) - ma) / abs(t) == want, fails)
    # B6: vacuity census — the BOX-FACET slack (2−x1) is exactly
    # vacuous on the branch_A slice at t = 0 (dropped), kept at 1/4.
    x0A0 = (F(2), F(0))
    ZA0 = ((F(0), F(1)),)
    fbox = (F(-1), F(0), F(2))          # the box slack 2−x1
    fails = check("B6 t=0: box-facet slack VACUOUS on slice",
                 vac(fbox, x0A0, ZA0), fails)
    fails = check("B6 t=0: B, C kept on slice",
                 not vac(Bform(F(0), F(0)), x0A0, ZA0)
                 and not vac(Cform(F(0)), x0A0, ZA0), fails)
    x0A1 = (F(2) + F(1, 4), F(0))
    ZA1 = ((F(-1, 4), F(1)),)
    fails = check("B6 t=1/4: box-facet slack KEPT on slice",
                 not vac(fbox, x0A1, ZA1), fails)
    return fails


def part_VBc(fails):
    print("Family VBc (box-hosted twin of Vc: the collapse case —")
    print("  quiet root, branch_B dim flip, apex double-vacuity jump)")
    dim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
               F(1, 4): 1, F(1, 2): 1}
    tb_tab = {F(-1, 2): F(1, 8), F(-1, 4): F(1, 32), F(0): F(0),
              F(1, 4): F(1, 32), F(1, 2): F(1, 8)}
    am_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(1),
              F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    for t in TS:
        Af, Bf, Cf = Aform(t), Bform(t, F(1)), Cform(t)
        s = root_s(t, F(1))
        fails = check(f"C1 t={t}: s = {s} (want 0)", s == 0, fails)
        fails = check(f"C2 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(t, F(1)), 2) == dim_tab[t],
                     fails)
        # branch_B: slice {B = 0}: x2 = 1+t: x0 = (0, 1+t), Z = [(1,0)]
        x0B = (F(0), F(1) + t)
        ZB = ((F(1), F(0)),)
        fails = check(f"C0 t={t}: branch_B frame",
                     frame_ok([Bf], x0B, ZB), fails)
        bB = [("A", Af, F(1)), ("C", Cf, F(1))] + BOX2
        fails = check(f"C3 t={t}: branch_B dim (want {dim_tab[t]})",
                     dim_of([("g", Bf, F(1)), ("g", Bf, F(-1))] + bB, 2)
                     == dim_tab[t], fails)
        mb = node_margin_box(bB, x0B, ZB)
        fails = check(f"C3 t={t}: branch_B margin {mb} "
                     f"(want {tb_tab[t]})", mb == tb_tab[t], fails)
        # branch_A: slice {A = 0}: x0 = (2+t, 0), Z = [(−t, 1)]
        x0A = (F(2) + t, F(0))
        ZA = ((F(-t), F(1)),)
        bA = [("B", Bf, F(1)), ("C", Cf, F(1))] + BOX2
        fails = check(f"C5 t={t}: branch_A dim 0",
                     dim_of([("g", Af, F(1)), ("g", Af, F(-1))] + bA, 2)
                     == 0, fails)
        ma = node_margin_box(bA, x0A, ZA)
        fails = check(f"C5 t={t}: branch_A margin {ma} (want 0)",
                     ma == 0, fails)
        # apex child: stack A on branch_B: the point (2−t², 1+t)
        p = (F(2) - t * t, F(1) + t)
        fails = check(f"C0 t={t}: apex point on both edges",
                     Af[0] * p[0] + Af[1] * p[1] + Af[2] == 0
                     and Bf[0] * p[0] + Bf[1] * p[1] + Bf[2] == 0,
                     fails)
        m = node_margin_box([("C", Cf, F(1))] + BOX2, p, [])
        fails = check(f"C6 t={t}: apex margin {m} (want {am_tab[t]})",
                     m == am_tab[t], fails)
    # C4: the cap C is exactly vacuous on the branch_B slice at ALL t
    for t in (F(0), F(1, 4), F(-1, 2)):
        x0B = (F(0), F(1) + t)
        fails = check(f"C4 t={t}: cap C vacuous on branch_B slice",
                     vac(Cform(t), x0B, ((F(1), F(0)),)), fails)
    # C6b: apex jump slopes (1 − t²)/|t|
    for t, want in ((F(1, 2), F(3, 2)), (F(1, 4), F(15, 4)),
                    (F(-1, 4), F(15, 4)), (F(-1, 2), F(3, 2))):
        p = (F(2) - t * t, F(1) + t)
        m = node_margin_box([("C", Cform(t), F(1))] + BOX2, p, [])
        fails = check(f"C6b t={t}: slope {(F(1) - m) / abs(t)} "
                     f"(want {want})",
                     (F(1) - m) / abs(t) == want, fails)
    # C6c: at t = 0 both C and the box-facet slack are exactly
    # vacuous at the apex point (dropped: box-only margin 1).
    p0 = (F(2), F(1))
    fails = check("C6c t=0: apex C and box-facet slack VACUOUS",
                 vac(Cform(F(0)), p0, []) and vac((F(-1), F(0), F(2)),
                                                  p0, []), fails)
    return fails


def main():
    print("M007 §6.7 probe 12: the BOX-HOSTED riding wall — families")
    print("VB, VBc (pre-registered predictions in the docstring)")
    fails = []
    fails = part_VB(fails)
    fails = part_VBc(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
