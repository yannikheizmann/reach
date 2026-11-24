#!/usr/bin/env python3
"""M007 §6.7 probe 14 (2026-11-22): the APEX-TANGENCY case —
machine specimens for (λ11) (the κ3 residue).

CONTEXT (registered only after this run; the hand sketch in
logs/cycles.md, session-24 continuation 2, is the
pre-registration). The κ3 "apex-tangency opening": the
wedge apex grazing ONE wall — the locus = the apex point;
NOT a corner clamp (λ8b), NOT a riding segment (κ/λ9/λ10).
THE ROTATION DICHOTOMY (matrix class, hand): any
first-order apex motion THROUGH the wall or first-order
edge rotation fires (O(t) tongue); pure translation along
the facet is quiet-zero; the silent-positive (β) candidate
is the SECOND-ORDER LIFT (the affine×affine co-moving
composition — Z′'s mechanism at a single wall).

GEOMETRY (all families): box [−2,2]²; the wall = the
bottom facet x₂ ≥ −2 (the box entry x₂+2); the apex at
t = 0 sits at (0, −2) (the facet's relative interior); the
wedge opens DOWN (outside the box); u := x₂ + 2 (height
above the facet). Base pair (t = 0): e_A⁰ = x₁ − x₂ − 2
(zero line x₂ = x₁ − 2... in u: u = x₁), e_B⁰ = −x₁ − x₂ − 2
(in u: u = −x₁): wedge = {u ≤ −|x₁|}: strictly below the
facet ✓ so R_M(0) = {(0, −2)}, s(0) = 0.

Family T — the co-moving graze (the (β) candidate):
  e_A^t = (1+t)(x₁ − x₂) − 2 − 4t   (α = 1; b_A = −4)
  e_B^t = −(x₁ + x₂) − 2 + 2t       (β = 0; b_B = 2)
  Hand-derived laws (exact, |t| ≤ 1/2):
  T-1  apex = (t(2+t)/(1+t), −2 + t²/(1+t)): slides
       along the facet at first order (x₁ ≈ 2t), LIFTS at
       second order (u = t²/(1+t) > 0 both signs).
  T-2  the tongue (wedge ∩ box) = {0 ≤ u ≤
       min(x₁ − 2t/(1+t), 2t − x₁)} over x₁ ∈
       [2t/(1+t), 2t]: exists both signs (width 2t²/(1+t)).
  T-3  s(t) = 2t²/(2+t) EXACTLY (the u = 0 optimum — both
       entries decrease in u — and the interior crossing
       x₁* = 4t/(2+t)): tab (1/3, 1/14, 0, 1/18, 1/5):
       SILENT-POSITIVE BOTH SIDES — THE TANGENCY (β) IS
       REAL (matrix class, det = −2(1+t) ≠ 0, M′ = box
       clean).
  T-4  root dims (2, 2, 0, 2, 2): the dip at the apex.
  T-5  branch_A (slice {e_A = 0}: x₀ = apex, Z = [(1,1)]):
       dims (1, 1, 0, 1, 1) — the silent dim FLIP (I4's
       trigger); margin t_A = 2t²/(3(1+t)): tab
       (1/3, 1/18, 0, 1/30, 1/9) — SILENT (t² law; the
       branch does NOT fire by margin).
  T-6  branch_B (slice {e_B = 0}: x₀ = apex, Z = [(1,−1)]):
       dims (1, 1, 0, 1, 1); margin t_B = 2t²/(3+2t): tab
       (1/4, 1/20, 0, 1/28, 1/8) — SILENT.
  T-7  apex child (k = 0, entries = the four box slacks):
       at t = 0 the facet slack x₂+2 = 0 at (0,−2):
       exactly vacuous, DROPPED: margin = min(2, 2, 4) = 2
       (box-only); near: the facet slack = t²/(1+t) enters:
       margins (1/2, 1/12, 2, 1/20, 1/6): the VACUITY JUMP
       2 → t²/(1+t), slopes at ±1/4: 23/3 and 39/5 (→ ∞):
       THE CHILD FIRES — the (β) is HARMLESS (depth 2).
  T-8  census: facet slack vacuous at t = 0 apex, kept at
       t = 1/4.

Family T′ — the first-order poke control (α = β = 0,
  b_A = b_B = 1: the apex lifts at FIRST order):
  e_A = x₁ − x₂ − 2 + t; e_B = −x₁ − x₂ − 2 + t.
  T′-1 apex = (0, −2 + t): first-order through the wall.
  T′-2 s = t EXACTLY both sides: (−1/2, −1/4, 0, 1/4, 1/2)
      — first-order POSITIVE up / NEGATIVE down (the up
      side fires, the down side empties): NOT a (β).
  T′-3 root dims (None, None, 0, 2, 2).

Family T″ — the pure-translation control (α = β = 0,
  b_A = 2, b_B = −2: the apex slides along the facet
  exactly, u ≡ 0):
  e_A = x₁ − x₂ − 2 + 2t; e_B = −x₁ − x₂ − 2 − 2t.
  T″-1 s ≡ 0 all five t (the wedge ∩ box = the apex point
      (−2t, −2) always): QUIET-ZERO — NOT a (β) (not
      silent-positive).
  T″-2 root dims (0, 0, 0, 0, 0) — constant.

CONSEQUENCE (if the run confirms): the apex-tangency (β)
is REAL and HARMLESS — the tangency twin of Z′; with the
first-order controls excluded, the apex-tangency case is
CLASSIFIED; the (λ8a)(ii) point-locus enumeration gains a
third member (single-wall graze — the registered two-type
list was incomplete; dated bracket to be issued); and the
d = 2 ONE-PARAMETER (λ5) classification is COMPLETE
(corner loci λ8b + riding walls κ/λ9/λ10 + tangency λ11),
residue: multi-parameter + d ≥ 3.

Output preserved in m007_sidefree_probe14-output.txt.

CORRECTION (p14-1) [2026-11-22, after run-1 FAILED, before
run-2]: a CODE-side table-reuse bug (the (p10-4) class):
the branch dim checks (T5/T6) were wired to the ROOT dim
table (2,2,0,2,2) instead of the branch dim table
(1,1,0,1,1) — 8 checks failed on run-1, all of them the
dim-table mis-wiring; every mathematical law (root s =
2t²/(2+t), both branch margins 2t²/(3(1+t)) and
2t²/(3+2t), the apex-child jump table, frames, census)
PASSED on run-1. The PREDICTIONS were correct; only the
check wiring was wrong. Run-1 preserved verbatim at
m007_sidefree_probe14-run1-FAILED.txt.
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


def eA_T(t):
    return (F(1) + t, -(F(1) + t), -F(2) - F(4) * t)


def eB_T(t):
    return (F(-1), F(-1), -F(2) + F(2) * t)


def apex_T(t):
    return (t * (F(2) + t) / (F(1) + t), -F(2) + t * t / (F(1) + t))


def root_s(eA, eB):
    cons = [((eA[0], eA[1], F(-1)), -eA[2]),   # eA ≥ v
            ((eB[0], eB[1], F(-1)), -eB[2])]   # eB ≥ v
    cons = cons + [((F(1), F(0), F(0)), F(-2)),
                   ((F(-1), F(0), F(0)), F(-2)),
                   ((F(0), F(1), F(0)), F(-2)),
                   ((F(0), F(-1), F(0)), F(-2))]
    return lp_max((F(0), F(0), F(1)), cons)


def root_entries(eA, eB):
    return ([("A", eA, F(1)), ("B", eB, F(1))] + BOX2)


def part_T(fails):
    print("Family T (the co-moving graze: the tangency (β) candidate)")
    s_tab = {F(-1, 2): F(1, 3), F(-1, 4): F(1, 14), F(0): F(0),
             F(1, 4): F(1, 18), F(1, 2): F(1, 5)}
    dim_tab = {F(-1, 2): 2, F(-1, 4): 2, F(0): 0,
               F(1, 4): 2, F(1, 2): 2}
    ta_tab = {F(-1, 2): F(1, 3), F(-1, 4): F(1, 18), F(0): F(0),
              F(1, 4): F(1, 30), F(1, 2): F(1, 9)}
    tb_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 20), F(0): F(0),
              F(1, 4): F(1, 28), F(1, 2): F(1, 8)}
    am_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 12), F(0): F(2),
              F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    # branch dims: (1, 1, 0, 1, 1) — NOT the root dim table (p14-1)
    bdim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
                F(1, 4): 1, F(1, 2): 1}
    for t in TS:
        eA, eB = eA_T(t), eB_T(t)
        p = apex_T(t)
        # apex on both zero lines
        fails = check(f"T0 t={t}: apex on both edges",
                     eA[0] * p[0] + eA[1] * p[1] + eA[2] == 0
                     and eB[0] * p[0] + eB[1] * p[1] + eB[2] == 0,
                     fails)
        # det ≠ 0 (non-proportional pair)
        det = eA[0] * eB[1] - eA[1] * eB[0]
        fails = check(f"T0 t={t}: det = {det} ≠ 0", det != 0, fails)
        # root s and dims
        s = root_s(eA, eB)
        fails = check(f"T3 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"T4 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(eA, eB), 2) == dim_tab[t],
                     fails)
        # branch_A: slice {eA = 0}, direction (1,1)
        ZA = ((F(1), F(1)),)
        fails = check(f"T5 t={t}: branch_A frame",
                     frame_ok([eA], p, ZA), fails)
        bA = [("B", eB, F(1))] + BOX2
        fails = check(f"T5 t={t}: branch_A dim (want {bdim_tab[t]})",
                     dim_of([("g", eA, F(1)), ("g", eA, F(-1))] + bA, 2)
                     == bdim_tab[t], fails)
        ma = node_margin_box(bA, p, ZA)
        fails = check(f"T5 t={t}: branch_A margin {ma} "
                     f"(want {ta_tab[t]})", ma == ta_tab[t], fails)
        # branch_B: slice {eB = 0}, direction (1,−1)
        ZB = ((F(1), F(-1)),)
        fails = check(f"T6 t={t}: branch_B frame",
                     frame_ok([eB], p, ZB), fails)
        bB = [("A", eA, F(1))] + BOX2
        fails = check(f"T6 t={t}: branch_B dim (want {bdim_tab[t]})",
                     dim_of([("g", eB, F(1)), ("g", eB, F(-1))] + bB, 2)
                     == bdim_tab[t], fails)
        mb = node_margin_box(bB, p, ZB)
        fails = check(f"T6 t={t}: branch_B margin {mb} "
                     f"(want {tb_tab[t]})", mb == tb_tab[t], fails)
        # apex child: k = 0, box-only entries
        m = node_margin_box(BOX2, p, [])
        fails = check(f"T7 t={t}: apex child margin {m} "
                     f"(want {am_tab[t]})", m == am_tab[t], fails)
    # T7b: child jump slopes at ±1/4
    for t, want in ((F(1, 4), F(39, 5)), (F(-1, 4), F(23, 3))):
        m = node_margin_box(BOX2, apex_T(t), [])
        fails = check(f"T7b t={t}: slope {(F(2) - m) / abs(t)} "
                     f"(want {want})",
                     (F(2) - m) / abs(t) == want, fails)
    # T8: census — facet slack (x₂+2) vacuous at the t=0 apex,
    # kept at t=1/4
    fails = check("T8 t=0: facet slack VACUOUS at apex",
                 vac((F(0), F(1), F(2)), apex_T(F(0)), []), fails)
    fails = check("T8 t=1/4: facet slack KEPT at apex",
                 not vac((F(0), F(1), F(2)), apex_T(F(1, 4)), []),
                 fails)
    return fails


def part_Tp(fails):
    print("Family T' (first-order poke control: fires/empties)")
    s_tab = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(0),
             F(1, 4): F(1, 4), F(1, 2): F(1, 2)}
    dim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
               F(1, 4): 2, F(1, 2): 2}
    for t in TS:
        eA = (F(1), F(-1), -F(2) + t)
        eB = (F(-1), F(-1), -F(2) + t)
        s = root_s(eA, eB)
        fails = check(f"Tp2 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"Tp3 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(eA, eB), 2) == dim_tab[t],
                     fails)
    return fails


def part_Tpp(fails):
    print("Family T'' (pure-translation control: quiet-zero)")
    for t in TS:
        eA = (F(1), F(-1), -F(2) + F(2) * t)
        eB = (F(-1), F(-1), -F(2) - F(2) * t)
        s = root_s(eA, eB)
        fails = check(f"Tpp1 t={t}: s = {s} (want 0)", s == 0, fails)
        fails = check(f"Tpp2 t={t}: root dim (want 0)",
                     dim_of(root_entries(eA, eB), 2) == 0, fails)
    return fails


def main():
    print("M007 §6.7 probe 14: the APEX-TANGENCY case — families")
    print("T, T', T'' (pre-registered predictions in the docstring)")
    fails = []
    fails = part_T(fails)
    fails = part_Tp(fails)
    fails = part_Tpp(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
