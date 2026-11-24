#!/usr/bin/env python3
"""M007 §6.7 probe 18 (2026-11-22): family D1 — the
DIAGONAL-TILT EDGE-SEGMENT stratum at d = 3 (the
dihedral-type s-law + the wall-riding branch + the
leaf vacuity jump at a box EDGE with the TWO-SLACK
SPLIT — the (λ15)(c1) wrinkle content realized).
Pre-registered BEFORE run-1; all laws hand-derived
(this window), with two sign errors caught and
corrected DURING the derivation (recorded below).

CONTEXT. The (λ13) taxonomy's segment stratum (root dim
dip to 1) so far appeared only with region-hosted lines
(P3/C3). D1 realizes it with R_M(0) = a BOX EDGE
segment — and the (λ15) reduction says the remaining
d = 3 program is GAP A (k = 2 firing) + GAP B (the
root-(β) port). D1 is a GAP B dihedral-type specimen:
the same κ two-side closed forms arise as in the
2-face stratum (F3b), showing the s-law is
STRATUM-BLIND, while the DEEPER nodes carry genuinely
new edge phenomena: a branch line that RIDES a box
wall at ALL t, and a leaf point at a box EDGE whose
two adjacent wall slacks SPLIT ROLES (one rides the
wall — vacuous at the leaf at ALL t; one opens at
t² — the jump entry) — exactly the (λ15)(c1)
dichotomy, in its stationary W-type variant (the
slide is ALONG the edge at first order, the exit is
at second order, positive).

FAMILY D1 (box [−2,2]³; TS = (−1/2, −1/4, 0, 1/4,
1/2); the cap C: x₃ ≤ 1 + t is the ONLY M′ wall):
  A = x₁ − x₂ + t(x₃ − 1)        (σ+1)
  B = −x₁ − x₂ − 4 + t(x₃ − 1)   (σ+1)
  Region: box ∩ {x₃ ≤ 1+t}.   Non-proportional
  (∇A × ∇B = (0, −2t, −2) ≠ 0 at all five t).

D1-1 root s: UP s⁺ = t² (the κ up-product: tilt t ×
     cap retreat t); DOWN s⁻ = −3t (the (λ9)(iv)
     reach: the film reaches the box bottom x₃ = −2,
     coefficient 3 = the x₃-distance from the
     crossing plane x₃ = 1; no saturation on the
     grid). Table (3/2, 3/4, 0, 1/16, 1/4). FIRES
     AT THE ROOT first-order DOWN — NOT a (β)
     (one-sided-silent, the F3b pattern).
D1-2 root dims (3, 3, 1, 3, 3): at t = 0, B ≥ 0
     forces x₁ + x₂ ≤ −4, hence x₁ = x₂ = −2 (the
     box corner pair): R_M(0) = the EDGE SEGMENT
     {(−2,−2)} × x₃ ∈ [−2, 1] — the segment stratum
     with a BOX-EDGE locus (dim dip to 1).
D1-3 M′ dims 3 throughout.
D1-4 branch_A (pin A; slice plane {A = 0}; x₀ =
     (−2, −2, 1), Z = [(1,1,0), (0,t,1)]): dims
     (1,1,1,1,1) CONSTANT; margins ≡ 0 QUIET — the
     REGION-ON-THE-ENTRY'S-ZERO-SET structure: on
     the slice B = −2x₁ − 4 (the t-terms cancel), so
     B ≥ 0 forces x₁ = −2 where B = 0; the max-min
     over the polygon is capped at 0 by B ≤ 0 on
     the whole box, attained on the riding line.
D1-5 branch_B (pin A, B; the crossing line {A = 0,
     B = 0} = {(−2, −2 + t(x₃−1), x₃)}; x₀ = (−2,
     −2, 1), Z = [(0,t,1)]): dims (1,1,1,1,1)
     CONSTANT; margins (1, 3/5, 3/2, 1/20, 1/6) —
     at t = 0 the box slack x₂+2 is vacuous on the
     line (dropped) and the C-and-box tent peaks at
     3/2; near t the x₂+2 = t(x₃−1) entry enters
     and BINDS: up side the C∩x₂+2 crossing
     t²/(1+t) (the κ crossing law VERBATIM — the
     F3c-branch_B law), down side the x₂+2∩box
     crossing: the (λ9b)-type VACUITY JUMP
     3/2 → t²/(1+t), slopes → ∞: FIRES at depth 1.
D1-6 branch_B census: the box slack x₁+2 is ≡ 0 on
     the crossing line at ALL five t (the line
     RIDES the box wall x₁ = −2 for all t — the
     wall-riding phenomenon at depth 1, the box-wall
     analog of the F3c facet ride); x₂+2 vacuous at
     t = 0, KEPT at t = 1/4.
D1-7 N (pin A, C; the line H_t = {A = 0, x₃ = 1+t} =
     {(w − t², w, 1+t)}; x₀ = (−2, −2+t², 1+t), Z =
     [(1,1,0)]): dims (0,0,0,0,0) CONSTANT — on H,
     B = −2x₂ − 4 + 2t² ≥ 0 forces x₂ = −2 + t²:
     the region is the single point q(t) at ALL t;
     margins ≡ 0 QUIET — on the chord, B and x₁+2 =
     x₂ − t² + 2 are LIVE entries (kept), both
     hitting 0 at the region endpoint, capping the
     max-min at 0 (the level-distinction: the SAME
     point geometry is quiet at k = 1 because the
     live entries see the whole chord).
D1-8 LEAF (pin A, C, B; the point q(t) = (−2, −2+t²,
     1+t); Z = []): dims (0,0,0,0,0) CONSTANT;
     margins (1/4, 1/16, 1, 1/16, 1/4) — at t = 0
     the entries x₁+2 (≡ 0 at the point: the wall
     ride) and x₂+2 (value 0) are BOTH VACUOUS
     (dropped) and the kept box constants cap at
     the live constant 2−x₃ = 1 [(p17-2) lesson];
     near t the x₂+2 = t² entry enters and BINDS:
     the (θ)(v)-type VACUITY JUMP 1 → t², slopes
     15/4 at ±1/4 → ∞: FIRES — the leaf's dim is
     CONSTANT 0 and its margin fires anyway.
D1-9 LEAF census — THE TWO-SLACK SPLIT (the (λ15)(c1)
     edge dichotomy, stationary variant): of the two
     adjacent wall slacks at the edge point q(t),
     x₁+2 RIDES the wall (≡ 0 at the leaf at ALL
     five t: vacuous, dropped) and x₂+2 opens at
     t² (kept for t ≠ 0): the leaf point slides
     ALONG the edge at first order (velocity
     (0,0,1)) and re-enters the box interior
     through the x₂-wall at second order (positive:
     the W-type jump, not the W′ sign flip).

CONSEQUENCE (if the run confirms): the dihedral
EDGE-SEGMENT stratum carries the SAME κ two-side
s-law as the 2-face stratum (s⁺ = t², s⁻ =
first-order reach) — the s-law is stratum-blind;
the branch/leaf machinery reproduces the (λ9)/(λ9b)
wall-riding and vacuity-jump laws one level up at a
BOX edge, with the genuinely d = 3 two-slack split
at the leaf. No new silent mechanism: the family
fires at the root (down) and again at branch_B and
the leaf. Together with probes 16/17 this completes
the THIRD stratum family of the GAP B port.

DERIVATION ERRORS CAUGHT AND CORRECTED BEFORE RUN-1
(the honest record; both were sign errors in the
hand analysis, corrected during this window's
derivation, NOT by the machine): (i) the t < 0 side
condition on R_M was initially inverted (t(x₃−1) ≥ 0
⟺ x₃ ≤ 1 for t < 0, not x₃ ≥ 1), which briefly made
R_M look empty on the down side and s look ≡ 0 —
corrected: s⁻ = −3t, R_M 3-dim both sides; (ii) the
leaf-system solve had t(x₃−1) = −t² instead of +t²
(x₃ = 1+t on the leaf), which briefly produced a
sign-flip (W′-type) leaf firing — corrected: q(t) =
(−2, −2+t², 1+t) stays IN the box and the leaf fires
the W-type positive jump. Neither error reached a
registered prediction; both are recorded here
because the derivation was long.

Output preserved in m007_sidefree_probe18-output.txt.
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
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX3 = P16.BOX3
root_s3 = P16.root_s3
cross3 = P16.cross3
vac = P16.vac

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))


def main():
    print("M007 §6.7 probe 18: family D1 — the diagonal-tilt")
    print("edge-segment stratum (pre-registered predictions in")
    print("the docstring)")
    fails = []
    s_tab = {F(-1, 2): F(3, 2), F(-1, 4): F(3, 4), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    rdim_tab = {F(-1, 2): 3, F(-1, 4): 3, F(0): 1, F(1, 4): 3,
                F(1, 2): 3}
    bBm_tab = {F(-1, 2): F(1), F(-1, 4): F(3, 5), F(0): F(3, 2),
               F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    Lm_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(1),
              F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    for t in TS:
        Af = (F(1), F(-1), t, -t)
        Bf = (F(-1), F(-1), t, -t - F(4))
        Cf = (F(0), F(0), F(-1), F(1) + t)
        # ---- root
        rowA = ((F(1), F(-1), t, F(-1)), t)
        rowB = ((F(-1), F(-1), t, F(-1)), t + F(4))
        walls = [((F(0), F(0), F(-1), F(0)), -(F(1) + t))]
        s = root_s3(rowA, rowB, walls)
        fails = check(f"D1-1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        ent_root = ([("A", Af, F(1)), ("B", Bf, F(1)),
                     ("C", Cf, F(1))] + BOX3)
        fails = check(f"D1-2 t={t}: root dim (want {rdim_tab[t]})",
                     dim_of(ent_root, 3) == rdim_tab[t], fails)
        ent_mp = [("C", Cf, F(1))] + BOX3
        fails = check(f"D1-3 t={t}: M' dim (want 3)",
                     dim_of(ent_mp, 3) == 3, fails)
        cp = cross3(Af[:3], Bf[:3])
        fails = check(f"D1-3 t={t}: cross {cp} ≠ 0",
                     any(c != 0 for c in cp), fails)
        # ---- branch_A: pin A, slice plane
        x0A = (F(-2), F(-2), F(1))
        ZA = ((F(1), F(1), F(0)), (F(0), t, F(1)))
        fails = check(f"D1-4 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        entA = [("B", Bf, F(1)), ("C", Cf, F(1))] + BOX3
        dA = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1))] + entA, 3)
        fails = check(f"D1-4 t={t}: branch_A dim (want 1)",
                     dA == 1, fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"D1-4 t={t}: branch_A margin {mA} (want 0)",
                     mA == F(0), fails)
        # ---- branch_B: pin A, B, the crossing line
        x0B = (F(-2), F(-2), F(1))
        ZB = ((F(0), t, F(1)),)
        fails = check(f"D1-5 t={t}: branch_B frame",
                     frame_ok([Af, Bf], x0B, ZB), fails)
        entB = [("C", Cf, F(1))] + BOX3
        dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entB, 3)
        fails = check(f"D1-5 t={t}: branch_B dim (want 1)",
                     dB == 1, fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"D1-5 t={t}: branch_B margin {mB} "
                     f"(want {bBm_tab[t]})",
                     mB == bBm_tab[t], fails)
        # D1-6 census on the line
        fails = check(f"D1-6 t={t}: x1+2 vacuous on the line "
                     f"(wall ride)",
                     vac((F(1), F(0), F(0), F(2)), x0B, ZB), fails)
        # ---- N: pin A, C, the chord
        x0N = (F(-2), F(-2) + t * t, F(1) + t)
        ZN = ((F(1), F(1), F(0)),)
        fails = check(f"D1-7 t={t}: N frame",
                     frame_ok([Af, Cf], x0N, ZN), fails)
        entN = [("B", Bf, F(1))] + BOX3
        dN = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gC", Cf, F(1)), ("gC", Cf, F(-1))] + entN, 3)
        fails = check(f"D1-7 t={t}: N dim (want 0)",
                     dN == 0, fails)
        mN = node_margin_box(entN, x0N, ZN)
        fails = check(f"D1-7 t={t}: N margin {mN} (want 0)",
                     mN == F(0), fails)
        # ---- LEAF: pin A, C, B, the point
        x0L = (F(-2), F(-2) + t * t, F(1) + t)
        ZL = ()
        fails = check(f"D1-8 t={t}: leaf frame",
                     frame_ok([Af, Cf, Bf], x0L, ZL), fails)
        entL = list(BOX3)
        dL = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gC", Cf, F(1)), ("gC", Cf, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entL, 3)
        fails = check(f"D1-8 t={t}: leaf dim (want 0)",
                     dL == 0, fails)
        mL = node_margin_box(entL, x0L, ZL)
        fails = check(f"D1-8 t={t}: leaf margin {mL} "
                     f"(want {Lm_tab[t]})",
                     mL == Lm_tab[t], fails)
        # D1-9 census at the point
        fails = check(f"D1-9 t={t}: x1+2 vacuous at the leaf "
                     f"(the wall ride)",
                     vac((F(1), F(0), F(0), F(2)), x0L, ZL), fails)
        if t == 0:
            fails = check("D1-9 t=0: x2+2 vacuous at the leaf",
                         vac((F(0), F(1), F(0), F(2)), x0L, ZL),
                         fails)
        if t == F(1, 4):
            fails = check("D1-9 t=1/4: x2+2 KEPT at the leaf "
                          "(value t^2 = 1/16)",
                          not vac((F(0), F(1), F(0), F(2)), x0L, ZL),
                          fails)
            v2 = (F(0), F(1), F(0), F(2))
            grad, const = P8.P7.restrict(v2, x0L, ZL)
            fails = check("D1-9 t=1/4: x2+2 value = 1/16",
                         const == F(1, 16), fails)
    # extra branch_B / leaf census t=0, 1/4 (outside the loop for
    # x0-dependence clarity)
    t = F(1, 4)
    x0B = (F(-2), F(-2), F(1))
    ZB = ((F(0), t, F(1)),)
    fails = check("D1-6 t=1/4: x2+2 KEPT on the line",
                 not vac((F(0), F(1), F(0), F(2)), x0B, ZB), fails)
    t = F(0)
    ZB0 = ((F(0), F(0), F(1)),)
    fails = check("D1-6 t=0: x2+2 vacuous on the line",
                 vac((F(0), F(1), F(0), F(2)), x0B, ZB0), fails)
    # firing slopes
    for t, m in ((F(1, 4), F(1, 20)), (F(-1, 4), F(3, 5))):
        fails = check(f"D1-5b t={t}: branch_B jump slope "
                     f"(3/2 - {m})/|t|",
                     (F(3, 2) - m) / abs(t) >
                     F(0) and (F(3, 2) - m) / abs(t) ==
                     (F(3, 2) - m) * F(4), fails)
    for t in (F(1, 4), F(-1, 4)):
        fails = check(f"D1-8b t={t}: leaf jump slope "
                     f"(1-1/16)/|t| = 15/4",
                     (F(1) - F(1, 16)) / abs(t) == F(15, 4), fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
