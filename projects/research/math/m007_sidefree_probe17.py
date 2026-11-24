#!/usr/bin/env python3
"""M007 §6.7 probe 17 (2026-11-22): the d = 3 RIDING-2-FACE
geometry — the (λ13)(a5) 2-face stratum, first machine
specimens (the (λ9)/(λ10) d=2 riding analysis lifted; the
(λ14) pre-registration).

CONTEXT. The (λ13)(a4) dichotomy PROVED: dim L = 2 at d = 3
forces the RIDING coincidence (the pair's zero plane = a
region wall's zero plane). The film geometry: the pair's
A-plane rides the box facet plane x₁ = 2; B crosses the
facet in a LINE; the (λ9) κ-structure (film tilt, cap
retreat, the crossing law) now lives over a 2-DIM face
piece, and the tilt can point along EITHER facet direction:
  - TRANSVERSE to the crossing line and UNCAPPED: the film
    reaches the far box facet at FIRST order (the (λ9)(iv)
    reach) — family F3a;
  - CAPPED at O(t) (a second cap wall): the up-product t²
    (the κ capped-direction law) but the down side still
    reaches first-order — family F3b;
  - the FULL COLLAPSE (B's zero plane coincides with the
    second cap at all t, the matched κ(ii) case): quiet
    root, quiet branch_A (an opposed pair), and the
    (λ9b) facet-slack VACUITY JUMP at the branch_B node —
    family F3c.
NO clean (β) in any of the three representative
geometries — the d = 2 "no clean riding (β)" moral lifts.
The GENERAL exclusion (the polygon-vertex reduction: the
film thickness is t·(affine) over the face piece; the
max-min sits at a vertex; the κ sub-case map per vertex)
is the (λ14) architecture — DERIVED at draft level, NOT
claimed PROVED by this probe (three specimens corroborate;
the general registration is the next unit).

FAMILIES (box [−2,2]³; TS = (−1/2, −1/4, 0, 1/4, 1/2);
the riding wall = the RIGHT box FACET PLANE x₁ = 2 in all
three; cap C: x₂ ≤ 1 + t (M′, γ₁ = 1); cap C2: x₃ ≤ 1 + t
(M′, families F3b/F3c only)):

Family F3a (transverse tilt, uncapped; the film reaches
  the far box facet at first order):
  A = x₁ + t·x₃ − t − 2 (σ+1: the A-plane x₁ =
  2 + t(1−x₃) rides the facet at t = 0; the tilt points
  along x₃, TRANSVERSE to B's crossing line and uncapped);
  B = x₂ − t (σ+1, b₀ = 0). Region: box ∩ {x₂ ≤ 1+t}.
  F3a-1 root s: UP s⁺ = t; DOWN s⁻ = min(−3t, 1) (the
       reach coefficient 3 = the x₃-distance from the
       crossing plane x₃ = 1 to the box bottom; the
       saturation at the B-cap value 1): table
       (1, 3/4, 0, 1/4, 1/2). FIRES AT THE ROOT
       first-order BOTH sides — the (λ9)(iv) reach at d=3.
  F3a-2 root dims (3, 3, 2, 3, 3): at θ₀ R_M IS the
       2-FACE {x₁ = 2} × x₂ ∈ [0,1] × x₃ ∈ [−2,2] — the
       (λ13)(a4) riding stratum, root dim dip to 2.
  F3a-3 M′ dims 3 throughout; ∇A × ∇B = (−t, 0, 1) ≠ 0.
  F3a-4 branch_A (slice {A = 0}, x₀ = (2+t, 0, 0), Z =
       [(0,1,0), (−t,0,1)]): dims (2,2,2,2,2) CONSTANT;
       margins: the x₂-tent 1/2 min the x₃-part (t(x₃−1)
       vs the box): table (1/2, 1/2, 1/2, 1/5, 1/3) —
       the facet slack VACUOUS at t = 0 (dropped), enters
       at O(t) near: first-order departure (moot: the
       root already fired).
  F3a-5 branch_B (pin B: x₀ = (2+t, t, 0), Z = [(−t,0,1)]):
       dims (1,1,1,1,1); margins (1, 3/5, 1, 1/5, 1/3).
  F3a-6 census: the facet slack (2−x₁) ≡ 0 on the
       branch_A slice at t = 0 (VACUOUS, dropped; B and C
       kept); KEPT at t = 1/4 (gradient t ≠ 0).

Family F3b (capped tilt: the κ up-product at d = 3):
  A, B as F3a; region: box ∩ {x₂ ≤ 1+t} ∩ {x₃ ≤ 1+t}.
  F3b-1 root s: UP s⁺ = t² (the up-PRODUCT: the tilt t ×
       the cap retreat t — the κ capped-direction law
       verbatim); DOWN s⁻ = min(−3t, 1) (the cap binds
       above only; below the crossing plane the film
       still reaches the box bottom): table
       (1, 3/4, 0, 1/16, 1/4). FIRES AT THE ROOT
       first-order DOWN.
  F3b-2 root dims (3, 3, 2, 3, 3); M′ dims 3; cross
       (−t, 0, 1) ≠ 0.
  F3b-3 branch_A: dims (2,2,2,2,2) constant; margins
       (1/2, 1/2, 1/2, 1/20, 1/6) — near-t the x₃-part is
       the facet∩cap2 crossing t²/(1+t) up / the
       facet∩box crossing down; at t = 0 the facet slack
       vacuous (x₂-tent 1/2 governs).
  F3b-4 branch_B: dims (1,1,1,1,1); margins
       (1, 3/5, 1, 1/20, 1/6).
  F3b-5 census: facet slack vacuous at t = 0, kept near.

Family F3c (the FULL COLLAPSE — the VBc twin at d = 3):
  A = x₁ + t·x₃ − t − 2 (σ+1); B = x₃ − 1 − t (σ+1: B's
  zero PLANE x₃ = 1 + t coincides with the cap2 plane at
  ALL t — the matched κ(ii) collapse, γ = b₁ = 1 in the x₃
  direction); region: box ∩ {x₂ ≤ 1+t} ∩ {x₃ ≤ 1+t}.
  F3c-1 root s ≡ 0 (all five t) — QUIET: B ≡ 0 on R_M
       (the wedge ∩ region forces x₃ = 1+t), min(A, 0) =
       0 on the whole 2-dim sliver {x₁ ∈ [2−t², 2]} ×
       {x₂ ∈ [−2, 1+t]} × {x₃ = 1+t}.
  F3c-2 root dims (2, 2, 1, 2, 2) — the COLLAPSE DIP
       (the +1 lift of VBc's (1, 0, 1): the 2-dim sliver
       degenerates to the 1-dim strip at t = 0).
  F3c-3 M′ dims 3; cross ∇A × ∇B = (0, −1, 0) ≠ 0.
  F3c-4 branch_A (slice {A = 0}: x₀ = (2−t², 0, 1+t), Z =
       [(0,1,0), (−t,0,1)]): dims (1,1,1,1,1) (the B ≥ 0
       side and the cap2 force x₃ = 1+t: the node region
       is the line x₂ ∈ [−2, 1+t], constant); margins ≡ 0
       — QUIET: B and C2 are EXACTLY OPPOSED forms on the
       slice (B = x₃−1−t, C2 = 1+t−x₃): the min is capped
       at 0 (the VBc-C5 phenomenon, one level up).
  F3c-5 branch_B (pin A, B: the LINE node x₀ = (2−t², 0,
       1+t), Z = [(0,1,0)]; dims (1,1,1,1,1) constant):
       margins (1/4, 1/16, 1, 1/16, 1/4) — at t = 0 the
       entries B (≡ 0), C2 (≡ 0) and the FACET SLACK
       (2−x₁ ≡ 0: x₁ = 2 on the line) are ALL VACUOUS,
       dropped: the C-and-box tent is capped by the LIVE
       CONSTANT box slack 2−x₃ = 1 on the line [(p17-2)
       corrected: the hand tent originally forgot it and
       claimed 3/2]; near t the facet slack enters at its
       constant value t² and BINDS: the (λ9b) FACET-SLACK
       VACUITY JUMP 1 → t², slopes 15/4 at ±1/4 → ∞: THE
       WALK FIRES AT DEPTH 2 (the along-line x₂ direction
       never pinned — the P3/C3 pattern).
  F3c-6 census on the branch_B line: B ≡ 0 (VACUOUS at
       ALL five t — the VBc-C4 analog: the pinned form
       is ≡ 0 on the slice); C2 ≡ 0 (vacuous at all t);
       the facet slack vacuous at t = 0, KEPT at t = 1/4
       (value t² = 1/16).

CONSEQUENCE (if the run confirms): the three
representative d = 3 riding-2-face geometries contain NO
clean (β) — the transverse-uncapped tilt fires first-order
at the root both sides; the capped tilt fires first-order
down (with the κ up-product t² confirmed on the up side);
the full collapse is quiet at root AND branch_A (opposed
pair) and fires at depth 2 through the (λ9b) facet-slack
vacuity jump. Together with (λ13c) (P3/C3: the corner and
genuine dihedral-edge (β)s are REAL and HARMLESS at depth
2), the d ≥ 3 picture so far: every d = 3 contact type
either fires or is the κ-structure lifted; no new silent
mechanism has appeared. The (λ14) GENERAL exclusion (the
polygon-vertex reduction) remains OPEN.

Output preserved in m007_sidefree_probe17-output.txt.

CORRECTIONS (run-1 FAILED 11 checks, before run-2):
(p17-1) [code-side, the (p12-1) class]: the root LP rows
were encoded with the constant-sign convention INVERTED —
rows are (coeffs, RHS) with coeffs·y ≥ RHS (probe 16's
convention); for the σ = +1 pair entries and the cap walls
I negated the RHSes, so the LP computed over x₂ ≤ −1−t
(the cap row backwards). All 10 F3a/F3b root-s checks
failed on this; every dim/frame/margin/census law was
unaffected (the entries use the (fid, form, σ) convention
with the sign carried by the form, which was correct).
(p17-2) [GENUINE prediction error, the (p16-3) class
extended]: the F3c branch_B margin at t = 0 — the hand
tent forgot the LIVE CONSTANT box slack 2−x₃ = 1 on the
line (x₃ = 1+t at t = 0), which caps the C-tent peak 3/2
at 1. Corrected: the jump is 1 → t² (slopes 15/4), not
3/2 → t² (23/4). LESSON: in a node margin, enumerate ALL
live constant entries — a constant caps the tent even
when it never crosses anything. Run-1 preserved at
m007_sidefree_probe17-run1-FAILED.txt.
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
P16 = _load("m007p16", os.path.join(HERE, "m007_sidefree_probe16.py"))

check = P8.check
lp_max = P8.P7.lp_max
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX3 = P16.BOX3
box_rows3 = P16.box_rows3
root_s3 = P16.root_s3
cross3 = P16.cross3
vac = P16.vac

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))


def family(tag, Bf, s_tab, rdim_tab, ba_tab, bb_tab,
           with_cap2, fails):
    """Shared machinery: A = x1 + t x3 - t - 2 rides the
    right facet; cap x2 <= 1+t; optional cap2 x3 <= 1+t."""
    print(f"Family {tag}")
    for t in TS:
        Af = (F(1), F(0), t, -t - F(2))
        Cf = (F(0), F(-1), F(0), F(1) + t)      # x2 <= 1+t
        C2f = (F(0), F(0), F(-1), F(1) + t)     # x3 <= 1+t
        # root LP rows: (coeffs incl. −1 for v, RHS) with
        # coeffs·y >= RHS (probe 16's convention)
        rowA = ((F(1), F(0), t, F(-1)), t + F(2))
        if tag == "F3c":
            rowB = ((F(0), F(0), F(1), F(-1)), F(1) + t)
        else:
            rowB = ((F(0), F(1), F(0), F(-1)), t)
        walls = [((F(0), F(-1), F(0), F(0)), -(F(1) + t))]
        if with_cap2:
            walls.append(((F(0), F(0), F(-1), F(0)),
                          -(F(1) + t)))
        s = root_s3(rowA, rowB, walls)
        fails = check(f"{tag}-1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        ent_root = ([("A", Af, F(1)), ("B", Bf(t), F(1)),
                     ("C", Cf, F(1))] +
                    ([("C2", C2f, F(1))] if with_cap2 else [])
                    + BOX3)
        fails = check(f"{tag}-2 t={t}: root dim "
                     f"(want {rdim_tab[t]})",
                     dim_of(ent_root, 3) == rdim_tab[t], fails)
        ent_mp = ([("C", Cf, F(1))] +
                  ([("C2", C2f, F(1))] if with_cap2 else [])
                  + BOX3)
        fails = check(f"{tag}-3 t={t}: M' dim (want 3)",
                     dim_of(ent_mp, 3) == 3, fails)
        cp = cross3(Af[:3], Bf(t)[:3])
        fails = check(f"{tag}-3 t={t}: cross {cp} ≠ 0",
                     any(c != 0 for c in cp), fails)
        # branch_A: slice {A = 0}
        x0A = (F(2) + t, F(0), F(0))
        ZA = ((F(0), F(1), F(0)), (-t, F(0), F(1)))
        fails = check(f"{tag}-4 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        entA = ([("P", Bf(t), F(1)), ("C", Cf, F(1))] +
                ([("C2", C2f, F(1))] if with_cap2 else [])
                + BOX3)
        dA = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1))]
                    + entA, 3)
        fails = check(f"{tag}-4 t={t}: branch_A dim "
                     f"(want {ba_tab['dim'][t]})",
                     dA == ba_tab["dim"][t], fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"{tag}-4 t={t}: branch_A margin {mA} "
                     f"(want {ba_tab['m'][t]})",
                     mA == ba_tab["m"][t], fails)
        # branch_B: pin A, B
        if tag == "F3c":
            x0B = (F(2) - t * t, F(0), F(1) + t)
            ZB = ((F(0), F(1), F(0)),)
        else:
            x0B = (F(2) + t, t, F(0))
            ZB = ((-t, F(0), F(1)),)
        fails = check(f"{tag}-5 t={t}: branch_B frame",
                     frame_ok([Af, Bf(t)], x0B, ZB), fails)
        entB = ([("C", Cf, F(1))] +
                ([("C2", C2f, F(1))] if with_cap2 else [])
                + BOX3)
        dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf(t), F(1)),
                     ("gB", Bf(t), F(-1))] + entB, 3)
        fails = check(f"{tag}-5 t={t}: branch_B dim "
                     f"(want {bb_tab['dim'][t]})",
                     dB == bb_tab["dim"][t], fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"{tag}-5 t={t}: branch_B margin {mB} "
                     f"(want {bb_tab['m'][t]})",
                     mB == bb_tab["m"][t], fails)
    return fails


def censuses(fails):
    # F3a/F3b: facet slack (2-x1) vacuous on the branch_A
    # slice at t=0; kept at t=1/4. Slice frame: x0=(2,0,0),
    # Z=[(0,1,0),(0,0,1)] at t=0.
    fails = check("F3a/b-6 t=0: facet slack vacuous on "
                 "branch_A slice",
                 vac((F(-1), F(0), F(0), F(2)),
                     (F(2), F(0), F(0)),
                     ((F(0), F(1), F(0)), (F(0), F(0), F(1)))),
                 fails)
    t = F(1, 4)
    fails = check("F3a/b-6 t=1/4: facet slack KEPT",
                 not vac((F(-1), F(0), F(0), F(2)),
                         (F(2) + t, F(0), F(0)),
                         ((F(0), F(1), F(0)),
                          (-t, F(0), F(1)))),
                 fails)
    # F3c: on the branch_B line at t=0 (x0=(2,0,1),
    # Z=[(0,1,0)]): B, C2, and the facet slack ALL vacuous;
    # at t=1/4 (x0=(2-1/16,0,5/4)): B and C2 vacuous, facet
    # slack KEPT (t^2 = 1/16).
    for t, lbl in ((F(0), "t=0"), (F(1, 4), "t=1/4")):
        x0 = (F(2) - t * t, F(0), F(1) + t)
        Z = ((F(0), F(1), F(0)),)
        fails = check(f"F3c-6 {lbl}: B vacuous on branch_B line",
                     vac((F(0), F(0), F(1), -F(1) - t), x0, Z),
                     fails)
        fails = check(f"F3c-6 {lbl}: C2 vacuous on branch_B line",
                     vac((F(0), F(0), F(-1), F(1) + t), x0, Z),
                     fails)
    fails = check("F3c-6 t=0: facet slack vacuous on line",
                 vac((F(-1), F(0), F(0), F(2)),
                     (F(2), F(0), F(1)), ((F(0), F(1), F(0)),)),
                 fails)
    fails = check("F3c-6 t=1/4: facet slack KEPT (t^2)",
                 not vac((F(-1), F(0), F(0), F(2)),
                         (F(2) - F(1, 16), F(0), F(5, 4)),
                         ((F(0), F(1), F(0)),)),
                 fails)
    # F3c firing slopes: (1 - m)/|t| = 15/4 at ±1/4
    for t in (F(1, 4), F(-1, 4)):
        m = F(1, 16)
        fails = check(f"F3c-5b t={t}: slope "
                     f"{(F(1) - m) / abs(t)} (want 15/4)",
                     (F(1) - m) / abs(t) == F(15, 4), fails)
    return fails


def main():
    print("M007 §6.7 probe 17: the d=3 riding-2-face geometry")
    print("(pre-registered predictions in the docstring)")
    fails = []
    Bf_ab = lambda t: (F(0), F(1), F(0), -t)
    Bf_c = lambda t: (F(0), F(0), F(1), -F(1) - t)
    fails = family(
        "F3a", Bf_ab,
        {F(-1, 2): F(1), F(-1, 4): F(3, 4), F(0): F(0),
         F(1, 4): F(1, 4), F(1, 2): F(1, 2)},
        {F(-1, 2): 3, F(-1, 4): 3, F(0): 2, F(1, 4): 3,
         F(1, 2): 3},
        {"dim": {tt: 2 for tt in TS},
         "m": {F(-1, 2): F(1, 2), F(-1, 4): F(1, 2),
               F(0): F(1, 2), F(1, 4): F(1, 5),
               F(1, 2): F(1, 3)}},
        {"dim": {tt: 1 for tt in TS},
         "m": {F(-1, 2): F(1), F(-1, 4): F(3, 5), F(0): F(1),
               F(1, 4): F(1, 5), F(1, 2): F(1, 3)}},
        False, fails)
    fails = family(
        "F3b", Bf_ab,
        {F(-1, 2): F(1), F(-1, 4): F(3, 4), F(0): F(0),
         F(1, 4): F(1, 16), F(1, 2): F(1, 4)},
        {F(-1, 2): 3, F(-1, 4): 3, F(0): 2, F(1, 4): 3,
         F(1, 2): 3},
        {"dim": {tt: 2 for tt in TS},
         "m": {F(-1, 2): F(1, 2), F(-1, 4): F(1, 2),
               F(0): F(1, 2), F(1, 4): F(1, 20),
               F(1, 2): F(1, 6)}},
        {"dim": {tt: 1 for tt in TS},
         "m": {F(-1, 2): F(1), F(-1, 4): F(3, 5), F(0): F(1),
               F(1, 4): F(1, 20), F(1, 2): F(1, 6)}},
        True, fails)
    fails = family(
        "F3c", Bf_c,
        {tt: F(0) for tt in TS},
        {F(-1, 2): 2, F(-1, 4): 2, F(0): 1, F(1, 4): 2,
         F(1, 2): 2},
        {"dim": {tt: 1 for tt in TS},
         "m": {tt: F(0) for tt in TS}},
        {"dim": {tt: 1 for tt in TS},
         "m": {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16),
               F(0): F(1), F(1, 4): F(1, 16),
               F(1, 2): F(1, 4)}},
        True, fails)
    fails = censuses(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
