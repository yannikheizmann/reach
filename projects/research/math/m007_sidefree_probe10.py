#!/usr/bin/env python3
"""M007 §6.7 probe 10 (2026-11-21/22): the (β) gap CORNER ANALYSIS
machine-checked on five designed families (X, Y, Y′, Z, Z′).

CONTEXT. After Proposition κ (probe 9), the (β) gap was open only
for non-sandwich geometries. The corner geometry: the apex of the
wedge sits at a WALL-WALL CORNER of R_{M′} (here F: x2 ≥ 0 and
G: x1 ≥ 0 meeting at the origin), the pair edges coincident with
the two walls at t = 0 (the "double hug": A-edge ≡ F, B-edge ≡ G),
the wedge = the far (third-quadrant) sector, so R_M(0) = {origin},
s(0) = 0, dim 0. The question: can the corner open SILENTLY
(second-order reach) with s > 0 on BOTH sides and dim → 2 — the
clean (β)?

THE BIAS-TYPE TRICHOTOMY (hand-derived, this window). The reach of
the corner sliver is governed by each edge's LIFT-OFF rate from
its wall (its bias in t):
  - AFFINE bias c₁t (the θ-affine / MATRIX class of I4/I5):
    lift-off first-order ⟹ reach ~ min(c_A, c_B)·t: FIRES (or
    empties). [Family Y: c_A = c_B = −1.]
  - BOTH biases ZERO: pinned through the corner ⟹ s ≡ 0, dims
    constant: INERT (trivially complete). [Family Y′.]
  - QUADRATIC-EVEN bias −t·t (the product of two first-order
    factors): lift-off t² — EVEN in sign(t): the sliver opens
    SILENTLY on BOTH sides. [Families X (one quadratic bias: one
    side silent, the other fires — the apex slides along F) and
    Z (two quadratic biases: BOTH sides silent — the full clean
    (β) root signature).]

SCOPE (decisive; revised after the Z′ discovery — see (p10-5)).
The θ-affine (matrix) ansatz of I5/κ allows only affine biases, so
at a FIXED corner the root-level (β) is excluded for matrix data
(every lift-off is first-order or pinned; families Y, Y′ are the
machine specimens). But slicing at depth ≥ 1 composes frame
motion with θ-dependent coefficients, producing QUADRATIC
constants — family Z shows the resulting class realizes the full
clean (β): s(t) = t² BOTH sides, root dims (2,2,0,2,2), M′ clean.
AND — the discovery of this window — the SAME composition is
available AT THE ROOT of the matrix class itself, at a MOVING
CORNER: family Z′ (walls x2 ≥ t, x1 ≥ t moving at rate 1;
A = (1−t)·x2 − t, B = (1−t)·x1 − t, σ = (−1,−1)): the sliver
between the moving F-wall (height t) and the A-edge (height
t/(1−t)) has the EVEN, SECOND-ORDER width t²/(1−t) = the product
of two first-order factors — so s(t) = t² EXACTLY both sides,
root dims (2, 2, 0, 2, 2), M′ dims (2,2,2,2,2) — the clean (β)
in the MATRIX class. The (β)-exclusion reading of H3′(c) is
thereby REFUTED (fixed corners excluded; moving corners realize
it). In ALL specimens per-level completeness HOLDS, the firing
living at DEPTH 2: the k = 1 branches dim-FLIP 0 → 1 (I4's
trigger) with SILENT margins, and the k = 0 apex child fires by
the DOUBLE-VACUITY JUMP (both wall entries exactly-vacuous at
t = 0: margin = box-only 2; near: O(t²)): infinite slope. This
is Lemma λ (corner-apex vacuity firing) to be registered with
this probe's evidence.

PRE-USE CORRECTIONS (this window's own hand derivations, caught
by re-derivation BEFORE the machine saw them):
  (p10-1) Family X's branch M″_A was first derived as "quiet,
      margins ≡ 0". WRONG on the down side: at t < 0 the branch
      region is empty, but the registered box-constrained margin
      (max over slice∩box of the min of kept entries) is NEGATIVE
      FIRST-ORDER: t(t²−1)/(t²+t−1) (slope → 1). Corrected
      tables below.
  (p10-2) Family Y's branch_A up-margin at t = 1/2 was first
      computed 2/7 (an algebra slip); the crossing w* =
      t(1−t)/(2−t²) gives 1/7. Corrected.
  (p10-3) SCOPE: an earlier in-head note treated family X as a
      matrix-ansatz specimen; its B-bias −t² is QUADRATIC — X
      and Z are OUTSIDE the θ-affine root class (recorded above;
      Y is the matrix specimen). The exclusion claim registered
      from this probe (item λ1) is made ONLY for matrix root
      data.
  (p10-4) RUN CORRECTION (recorded after the first run, before
      any registration): Z's branch_B slice frame was first
      implemented by reuse of X's branch_A frame (x0 = (t, 0)),
      which solves the WRONG form (x1 + t·x2 − t = 0, not
      x1 + t·x2 − t² = 0); 8 machine FAILs (4 frame checks + 4
      branch_B margin checks), every other check PASS. The
      pre-registered branch_B predictions are the mirror of
      branch_A's (all PASS) and stand unchanged; the frame was
      corrected to x0 = (t², 0), Z = [(−t, 1)] and the run
      repeated (ALL PASS).
  (p10-5) DISCOVERY RECORD (pre-registration of the (λ2) text;
      the planned claim was WRONG and is recorded as such):
      while writing the registration for this probe, the main
      agent's first draft claimed a full MATRIX-class corner
      (β)-exclusion. Re-derivation (the co-moving frame
      calculation A_t(c(t)) with c(t) the moving wall-corner)
      showed the exclusion holds ONLY for FIXED corners: at a
      corner moving at first order, rigid-tracking affine forms
      compose the wall motion with the coefficient motion into
      an EVEN QUADRATIC co-moving bias (t·t/(1−t)-type), and
      the clean (β) is realized INSIDE the matrix class
      (family Z′ below, added to this probe BEFORE any
      registration; all predictions hand-derived below and
      pre-registered). Consequence for the note: the (β) is
      NOT excluded anywhere it can matter; instead it is
      CLASSIFIED (the Z/Z′ moving-corner pattern) and shown
      harmless (the walk fires at depth 2, Lemma λ).

PRE-REGISTERED PREDICTIONS (all hand-derived; TS =
(−1/2, −1/4, 0, 1/4, 1/2); forms (a1, a2, c) = a·x + c;
pair σ = (−1, −1); M′ = {F: x2 ≥ 0} ∩ {G: x1 ≥ 0} ∩ [−2,2]²):

Family Y (matrix double-hug; A = t·x1 + x2 − t, B = x1 + t·x2 − t):
  Y0  frames ok: branch_A slice {A=0}: x0=(0,t), Z=[(1,−t)];
      branch_B: x0=(t,0), Z=[(−t,1)]; apex (t/(1+t), t/(1+t)).
  Y1  root s = t: (−1/2, −1/4, 0, 1/4, 1/2) — FIRST-ORDER.
  Y1b firing ratios |s|/|t| at t ∈ {±1/8, ±1/4}: 1 each → 1 ≠ 0.
  Y2  root dims (None, None, 0, 2, 2) — s < 0 down (empty).
  Y3  M′ dims (2,2,2,2,2) — clean.
  Y4  pair det t²−1 = (−3/4, −15/16, −1, −15/16, −3/4) ≠ 0.
  Y5  branch_A dims (None, None, 0, 1, 1) — the up-side flip.
  Y6  branch_A margins (−3/5, −5/19, 0, 3/31, 1/7)
      [down t(t−1)/(t²+t−1); up t(1−t)/(2−t²)] — FIRES both
      sides (Y6b ratios (20/19, 6/5) down, (12/31, 2/7) up).
  Y7  branch_B = mirror of branch_A (same tables).
  Y8  apex dims (None, None, 0, 0, 0).
  Y9  apex margins (−1, −1/3, 2, 1/5, 1/3): the t=0
      DOUBLE-VACUITY (F, G dropped; box-only 2), first-order
      elsewhere — JUMP/FIRE (Y9b slopes → ∞).

Family Y′ (pinned; A = t·x1 + x2, B = x1 + t·x2):
  P1  root s ≡ 0 (five 0s) — QUIET.
  P2  root dims (0,0,0,0,0) — INERT.
  P3  M′ dims (2,2,2,2,2).
  P4  branch_A dims (0,0,0,0,0), margins (0,0,0,0,0).
  P5  apex dims (0,0,0,0,0), margins (2,2,2,2,2) — F, G
      vacuous at ALL t (apex pinned at the corner): inert.
  P6  det t²−1 ≠ 0 at all five t.

Family X (mixed; A = x1 + t·x2 − t [matrix], B = t·x1 + x2 − t²
      [quadratic bias]; the apex (t, 0) slides along F):
  X0  frames ok: branch_A x0=(t,0), Z=[(−t,1)]; branch_B
      x0=(0,t²), Z=[(1,−t)]; apex (t,0).
  X1  root s: (−1/4, −3/16, 0, 1/16, 1/4)
      [s⁻ = t + t² (fires, → slope 1); s⁺ = t² (silent)].
  X1b UP silence ratios s/t at t ∈ {1/8, 1/4, 1/2}:
      (1/8, 1/4, 1/2) → 0; DOWN firing ratios |s|/|t| at
      t ∈ {−1/8, −1/4, −1/2}: (7/8, 3/4, 1/2) → 1 ≠ 0.
  X2  root dims (None, None, 0, 2, 2).
  X3  M′ dims (2,2,2,2,2).
  X4  det 1−t² = (3/4, 15/16, 1, 15/16, 3/4) ≠ 0.
  X5  branch_A dims (None, None, 0, 0, 0).
  X6  branch_A margins (−3/10, −15/76, 0, 0, 0)
      [down t(t²−1)/(t²+t−1) — FIRES, ratio (3/5, 15/19) → 1;
      up exactly 0 — the apex point pins the min].
  X7  branch_B dims (None, None, 0, 1, 1) — up-side FLIP.
  X8  branch_B margins (−3/14, −15/124, 0, 1/20, 1/6)
      [down t(1−t²)/(2−t²) — FIRES, ratios (3/7, 15/31) → 1/2;
      up t²/(1+t) — SILENT, ratios (1/5, 1/3) → 0].
  X9  apex dims (None, None, 0, 0, 0).
  X10 apex margins (−1/2, −1/4, 2, 1/4, 1/2): F vacuous at ALL
      t (apex rides F), G vacuous at t=0: box-only 2 at t=0 —
      the JUMP (X10b slopes (7, 3) → ∞).

Family Z (quadratic double-hug; A = t·x1 + x2 − t², B = x1 +
      t·x2 − t²; THE CLEAN (β) SPECIMEN in the descent class):
  Z0  frames ok: branch_A x0=(0,t²), Z=[(1,−t)]; branch_B
      x0=(t²,0), Z=[(−t,1)]; apex (t²/(1+t), t²/(1+t)).
  Z1  root s = t²: (1/4, 1/16, 0, 1/16, 1/4) — SILENT-POSITIVE
      BOTH SIDES: the full (β) root signature.
  Z1b silence ratios s/t at t ∈ {±1/4, ±1/2}:
      (−1/2, −1/4, 1/4, 1/2) → 0 BOTH SIDES.
  Z2  root dims (2, 2, 0, 2, 2) — THE DIM DIP 0 → 2 both sides.
  Z3  M′ dims (2,2,2,2,2) — CLEAN (t-independent region).
  Z4  det t²−1 ≠ 0 at all five t.
  Z5  branch_A dims (1, 1, 0, 1, 1) — FLIP both sides (I4's
      k = 1 trigger).
  Z6  branch_A margins (3/14, 5/124, 0, 3/124, 1/14) =
      t²(1−t)/(2−t²) — SILENT both sides (Z6b ratios
      (−3/7, −5/31, 3/31, 1/7) → 0).
  Z7  branch_B = mirror (same tables).
  Z8  apex dims (0,0,0,0,0) — CONSTANT (margin-only firing:
      the (θ)(v) pattern one level up).
  Z9  apex margins (1/2, 1/12, 2, 1/20, 1/6) = t²/(1+t): the
      DOUBLE-VACUITY JUMP (F, G dropped at t = 0; box-only 2) —
      the walk FIRES at depth 2 (Z9b slopes (39/5, 11/3) → ∞).
  Z10 vacuity census (registered value-based test): at t = 0
      the apex F and G are dropped, branch_A's F and branch_B's
      G are dropped; at t = 1/4 all four are kept.

Family Z′ (MATRIX-class (β) at a MOVING corner; walls
      x2 ≥ t, x1 ≥ t; A = (1−t)·x2 − t, B = (1−t)·x1 − t;
      the affine realization of the Z-mechanism via the
      co-moving composition — the (β) EXISTS in the θ-affine
      class; H3′(c)-as-exclusion REFUTED):
  R0  frames ok: branch_A slice {A=0}: x2 = t/(1−t):
      x0=(0, t/(1−t)), Z=[(1,0)]; branch_B x0=(t/(1−t), 0),
      Z=[(0,1)]; apex (t/(1−t), t/(1−t)).
  R1  root s = t² EXACTLY: (1/4, 1/16, 0, 1/16, 1/4)
      [σ_aA = t − (1−t)x2 ≤ t − (1−t)t = t² on the region,
      equality on the corner line x2 = t; both sides EVEN]:
      SILENT-POSITIVE BOTH SIDES — the (β) root signature in
      the matrix class.
  R1b silence ratios s/t = t at t ∈ {±1/4, ±1/2} → 0.
  R2  root dims (2, 2, 0, 2, 2) — the square sliver
      [t, t/(1−t)]² (t > 0) / [t/(1−t), t]² (t < 0).
  R3  M′ dims (2,2,2,2,2) — clean (t-dependent but 2-dim).
  R4  pair det = −(1−t)² = (−9/4, −25/16, −1, −9/16, −1/4) ≠ 0.
      [Correction (p10-6), 2026-11-22, pre-use: the original
      pre-registered list read (−1/4, −9/16, −1, −9/16, −1/4),
      an arithmetic slip (squared t instead of 1−t for the
      negative entries); the FORMULA −(1−t)² was correct and is
      what the machine confirmed. The checked property was
      det ≠ 0 only, which passed on the first run; no result is
      invalidated.]
  R5  branch_A dims (1, 1, 0, 1, 1) — FLIP both sides.
  R6  branch_A margins = t²/(2−t):
      (1/10, 1/36, 0, 1/28, 1/6) — SILENT both sides
      (R6b ratios t/(2−t) = (−1/5, −1/9, 1/7, 1/3) → 0).
  R7  branch_B = mirror (same tables).
  R8  apex dims (0,0,0,0,0) — CONSTANT.
  R9  apex margins = t²/(1−t): (1/6, 1/20, 2, 1/12, 1/2) —
      the DOUBLE-VACUITY JUMP at t = 0 (F-val = G-val = 0
      there, dropped; box-only 2): the walk FIRES at depth 2
      (R9b slopes (11/3, 39/5, 23/3, 3) at
      t = (−1/2, −1/4, 1/4, 1/2) → ∞).
  R10 vacuity census: at t = 0 the apex F, G are dropped and
      branch_A's F is dropped; at t = 1/4 all kept.

Output preserved in m007_sidefree_probe10-output.txt.
"""

import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


P8 = _load("m007p8", os.path.join(HERE, "m007_sidefree_probe8.py"))
P7 = P8.P7

check = P8.check
lp_max = P8.lp_max
restrict = P8.restrict
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX2 = P8.BOX2
TS = P8.TS

FWALL = (F(0), F(1), F(0))   # F: x2 ≥ 0 (σ +1)
GWALL = (F(1), F(0), F(0))   # G: x1 ≥ 0 (σ +1)
MP_ENTRIES = [("F", FWALL, F(1)), ("G", GWALL, F(1))] + BOX2


# ---- the forms ----------------------------------------------------------

def Aform_Y(t):
    return (t, F(1), F(-t))


def Bform_Y(t):
    return (F(1), t, F(-t))


def Aform_Yp(t):
    return (t, F(1), F(0))


def Bform_Yp(t):
    return (F(1), t, F(0))


def Aform_X(t):
    return (F(1), t, F(-t))


def Bform_X(t):
    return (t, F(1), -(t * t))


def Aform_Z(t):
    return (t, F(1), -(t * t))


def Bform_Z(t):
    return (F(1), t, -(t * t))


def Aform_Zp(t):
    """Z′: A = (1−t)·x2 − t (matrix class; the moving-corner
    composition)."""
    return (F(0), F(1) - t, F(-t))


def Bform_Zp(t):
    return (F(1) - t, F(0), F(-t))


def FWALL_Zp(t):
    """Moving F-wall: x2 ≥ t."""
    return (F(0), F(1), F(-t))


def GWALL_Zp(t):
    """Moving G-wall: x1 ≥ t."""
    return (F(1), F(0), F(-t))


# ---- root machinery ------------------------------------------------------

def root_s(rowA, rowB):
    """s = max over R_{M′} = {x2 ≥ 0, x1 ≥ 0} ∩ box of min(σ_aA, σ_bB).
    LP over (x1, x2, v); convention c·y ≥ k (probe 7/8 row pattern).
    rowA/rowB encode σ_pair ≥ v."""
    cons = [rowA, rowB,
           ((F(0), F(1), F(0)), F(0)),    # x2 ≥ 0
           ((F(1), F(0), F(0)), F(0)),    # x1 ≥ 0
           ((F(1), F(0), F(0)), F(-2)),   # x1 ≥ −2
           ((F(-1), F(0), F(0)), F(-2)),  # x1 ≤ 2
           ((F(0), F(1), F(0)), F(-2)),   # x2 ≥ −2
           ((F(0), F(-1), F(0)), F(-2))]  # x2 ≤ 2
    return lp_max((F(0), F(0), F(1)), cons)


def rows_Y(t):
    # σ_aA = t − t·x1 − x2 ≥ v; σ_bB = t − x1 − t·x2 ≥ v
    return (((F(-t), F(-1), F(-1)), F(-t)),
            ((F(-1), F(-t), F(-1)), F(-t)))


def rows_Yp(t):
    # σ_aA = −t·x1 − x2 ≥ v; σ_bB = −x1 − t·x2 ≥ v
    return (((F(-t), F(-1), F(-1)), F(0)),
            ((F(-1), F(-t), F(-1)), F(0)))


def rows_X(t):
    # σ_aA = t − x1 − t·x2 ≥ v; σ_bB = t² − t·x1 − x2 ≥ v
    return (((F(-1), F(-t), F(-1)), F(-t)),
            ((F(-t), F(-1), F(-1)), -(t * t)))


def rows_Z(t):
    # σ_aA = t² − t·x1 − x2 ≥ v; σ_bB = t² − x1 − t·x2 ≥ v
    return (((F(-t), F(-1), F(-1)), -(t * t)),
            ((F(-1), F(-t), F(-1)), -(t * t)))


def rows_Zp(t):
    # σ_aA = t − (1−t)·x2 ≥ v; σ_bB = t − (1−t)·x1 ≥ v;
    # walls: x2 ≥ t, x1 ≥ t (box as in root_s).
    return (((F(0), F(-1) + t, F(-1)), F(-t)),
            ((F(-1) + t, F(0), F(-1)), F(-t)),
            ((F(0), F(1), F(0)), t),
            ((F(1), F(0), F(0)), t))


def root_s_moving(rowA, rowB, rowF, rowG):
    """s over a region with MOVING walls F, G (Z′)."""
    cons = [rowA, rowB, rowF, rowG,
            ((F(1), F(0), F(0)), F(-2)), ((F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0)), F(-2)), ((F(0), F(-1), F(0)), F(-2))]
    return lp_max((F(0), F(0), F(1)), cons)


def root_entries(Af, Bf):
    return ([("A", Af, F(-1)), ("B", Bf, F(-1)),
             ("F", FWALL, F(1)), ("G", GWALL, F(1))] + BOX2)


def pair_det(Af, Bf):
    return Af[0] * Bf[1] - Af[1] * Bf[0]


# ---- branch / child machinery -------------------------------------------

def branchA_frame_Y(t):
    return (F(0), t), ((F(1), F(-t)),)


def branchB_frame_Y(t):
    return (t, F(0)), ((F(-t), F(1)),)


def branchA_frame_X(t):
    return (t, F(0)), ((F(-t), F(1)),)


def branchB_frame_X(t):
    return (F(0), t * t), ((F(1), F(-t)),)


def branchB_frame_Z(t):
    """Z branch_B slice {B_Z = x1 + t·x2 − t² = 0}: x0 = (t², 0),
    Z = [(−t, 1)].  (Distinct from X's branch_A frame (t, 0) —
    the first run reused it; pre-registered predictions stand.)"""
    return (t * t, F(0)), ((F(-t), F(1)),)


def apex_point_Y(t):
    return (t / (F(1) + t), t / (F(1) + t))


def apex_point_Yp(t):
    return (F(0), F(0))


def apex_point_X(t):
    return (t, F(0))


def apex_point_Z(t):
    q = t * t / (F(1) + t)
    return (q, q)


def branch_margin_entries(Af, Bf, stack):
    """stack 'A': slice {A=0}, remaining entries B, F, G, box.
    stack 'B': slice {B=0}, remaining entries A, F, G, box."""
    other = Bf if stack == "A" else Af
    return ([("P", other, F(-1)), ("F", FWALL, F(1)),
             ("G", GWALL, F(1))] + BOX2)


def branch_dim_entries(Af, Bf, stack):
    pinned = Af if stack == "A" else Bf
    return ([("g", pinned, F(1)), ("g", pinned, F(-1))]
            + branch_margin_entries(Af, Bf, stack))


APEX_MARGIN_ENTRIES = [("F", FWALL, F(1)), ("G", GWALL, F(1))] + BOX2


def apex_dim_entries(Af, Bf):
    return ([("gA", Af, F(1)), ("gA", Af, F(-1)),
             ("gB", Bf, F(1)), ("gB", Bf, F(-1))]
            + APEX_MARGIN_ENTRIES)


def vac(form, x0, Z):
    grad, const = restrict(form, x0, Z)
    return all(g == 0 for g in grad) and const == 0


# ---- Z′ machinery (moving walls) ----------------------------------------

def branchA_frame_Zp(t):
    """Slice {A_Z′ = 0}: x2 = t/(1−t): x0 = (0, t/(1−t)), Z = [(1,0)]."""
    return (F(0), t / (F(1) - t)), ((F(1), F(0)),)


def branchB_frame_Zp(t):
    return (t / (F(1) - t), F(0)), ((F(0), F(1)),)


def apex_point_Zp(t):
    q = t / (F(1) - t)
    return (q, q)


def root_entries_m(Af, Bf, Ff, Gf):
    return ([("A", Af, F(-1)), ("B", Bf, F(-1)),
             ("F", Ff, F(1)), ("G", Gf, F(1))] + BOX2)


def mp_entries_m(Ff, Gf):
    return [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX2


def branch_margin_entries_m(Af, Bf, stack, Ff, Gf):
    other = Bf if stack == "A" else Af
    return ([("P", other, F(-1)), ("F", Ff, F(1)),
             ("G", Gf, F(1))] + BOX2)


def branch_dim_entries_m(Af, Bf, stack, Ff, Gf):
    pinned = Af if stack == "A" else Bf
    return ([("g", pinned, F(1)), ("g", pinned, F(-1))]
            + branch_margin_entries_m(Af, Bf, stack, Ff, Gf))


def apex_margin_entries_m(Ff, Gf):
    return [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX2


def apex_dim_entries_m(Af, Bf, Ff, Gf):
    return ([("gA", Af, F(1)), ("gA", Af, F(-1)),
             ("gB", Bf, F(1)), ("gB", Bf, F(-1))]
            + apex_margin_entries_m(Ff, Gf))


# ---- the parts -----------------------------------------------------------

def part_Y(fails):
    print("Family Y (matrix corner double-hug, affine biases: FIRES)")
    s_tab = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(0),
             F(1, 4): F(1, 4), F(1, 2): F(1, 2)}
    dim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
               F(1, 4): 2, F(1, 2): 2}
    bdim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
                F(1, 4): 1, F(1, 2): 1}
    bm_tab = {F(-1, 2): F(-3, 5), F(-1, 4): F(-5, 19), F(0): F(0),
              F(1, 4): F(3, 31), F(1, 2): F(1, 7)}
    adim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
                F(1, 4): 0, F(1, 2): 0}
    am_tab = {F(-1, 2): F(-1), F(-1, 4): F(-1, 3), F(0): F(2),
              F(1, 4): F(1, 5), F(1, 2): F(1, 3)}
    for t in TS:
        Af, Bf = Aform_Y(t), Bform_Y(t)
        x0A, ZA = branchA_frame_Y(t)
        x0B, ZB = branchB_frame_Y(t)
        pa = apex_point_Y(t)
        fails = check(
            f"Y0 t={t}: frames",
            frame_ok([Af], x0A, ZA) and frame_ok([Bf], x0B, ZB)
            and frame_ok([Af, Bf], pa, []), fails)
        rA, rB = rows_Y(t)
        s = root_s(rA, rB)
        fails = check(f"Y1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"Y2 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(Af, Bf), 2) == dim_tab[t],
                     fails)
        fails = check(f"Y3 t={t}: M′ dim 2",
                     dim_of(MP_ENTRIES, 2) == 2, fails)
        det = pair_det(Af, Bf)
        fails = check(f"Y4 t={t}: det {det} ≠ 0", det != 0, fails)
        fails = check(f"Y5 t={t}: branch_A dim (want {bdim_tab[t]})",
                     dim_of(branch_dim_entries(Af, Bf, "A"), 2)
                     == bdim_tab[t], fails)
        bmA = node_margin_box(branch_margin_entries(Af, Bf, "A"),
                              x0A, ZA)
        fails = check(f"Y6 t={t}: branch_A margin {bmA} "
                     f"(want {bm_tab[t]})", bmA == bm_tab[t], fails)
        fails = check(f"Y7 t={t}: branch_B mirror dim",
                     dim_of(branch_dim_entries(Af, Bf, "B"), 2)
                     == bdim_tab[t], fails)
        bmB = node_margin_box(branch_margin_entries(Af, Bf, "B"),
                              x0B, ZB)
        fails = check(f"Y7 t={t}: branch_B margin {bmB} "
                     f"(want {bm_tab[t]})", bmB == bm_tab[t], fails)
        fails = check(f"Y8 t={t}: apex dim (want {adim_tab[t]})",
                     dim_of(apex_dim_entries(Af, Bf), 2)
                     == adim_tab[t], fails)
        am = node_margin_box(APEX_MARGIN_ENTRIES, pa, [])
        fails = check(f"Y9 t={t}: apex margin {am} (want {am_tab[t]})",
                     am == am_tab[t], fails)
    # Y1b: firing ratios |s|/|t| = 1 at ±1/8, ±1/4
    for tt in (F(1, 8), F(-1, 8), F(1, 4), F(-1, 4)):
        rA, rB = rows_Y(tt)
        s = root_s(rA, rB)
        fails = check(f"Y1b t={tt}: |s|/|t| = 1",
                     abs(s) / abs(tt) == 1, fails)
    # Y6b: branch margin firing ratios
    for tt, want in ((F(-1, 4), F(20, 19)), (F(-1, 2), F(6, 5)),
                     (F(1, 4), F(12, 31)), (F(1, 2), F(2, 7))):
        x0A, ZA = branchA_frame_Y(tt)
        bm = node_margin_box(branch_margin_entries(Aform_Y(tt),
                                                   Bform_Y(tt), "A"),
                             x0A, ZA)
        fails = check(f"Y6b t={tt}: |bm|/|t| = {want}",
                     abs(bm) / abs(tt) == want, fails)
    # Y9b: apex jump slopes (2 − t/(1+t))/|t| → ∞
    for tt, want in ((F(1, 4), F(36, 5)), (F(1, 2), F(10, 3)),
                     (F(-1, 4), F(28, 3)), (F(-1, 2), F(6))):
        am = node_margin_box(APEX_MARGIN_ENTRIES, apex_point_Y(tt), [])
        sl = (F(2) - am) / abs(tt)
        fails = check(f"Y9b t={tt}: slope {sl} (want {want})",
                     sl == want, fails)
    return fails


def part_Yp(fails):
    print("Family Y′ (pinned double-hug: INERT)")
    for t in TS:
        Af, Bf = Aform_Yp(t), Bform_Yp(t)
        rA, rB = rows_Yp(t)
        s = root_s(rA, rB)
        fails = check(f"P1 t={t}: s = 0 (got {s})", s == 0, fails)
        fails = check(f"P2 t={t}: root dim 0",
                     dim_of(root_entries(Af, Bf), 2) == 0, fails)
        fails = check(f"P3 t={t}: M′ dim 2",
                     dim_of(MP_ENTRIES, 2) == 2, fails)
        det = pair_det(Af, Bf)
        fails = check(f"P6 t={t}: det {det} ≠ 0", det != 0, fails)
        x0A, ZA = (F(0), F(0)), ((F(1), F(-t)),)
        fails = check(f"P4 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        fails = check(f"P4 t={t}: branch_A dim 0",
                     dim_of(branch_dim_entries(Af, Bf, "A"), 2) == 0,
                     fails)
        bm = node_margin_box(branch_margin_entries(Af, Bf, "A"),
                             x0A, ZA)
        fails = check(f"P4 t={t}: branch_A margin 0 (got {bm})",
                     bm == 0, fails)
        pa = apex_point_Yp(t)
        fails = check(f"P5 t={t}: apex frame",
                     frame_ok([Af, Bf], pa, []), fails)
        fails = check(f"P5 t={t}: apex dim 0",
                     dim_of(apex_dim_entries(Af, Bf), 2) == 0, fails)
        am = node_margin_box(APEX_MARGIN_ENTRIES, pa, [])
        fails = check(f"P5 t={t}: apex margin 2 (got {am})", am == 2,
                     fails)
        # F, G vacuous at the pinned apex at ALL t
        fails = check(f"P5 t={t}: apex F,G vacuous ∀t",
                     vac(FWALL, pa, []) and vac(GWALL, pa, []),
                     fails)
    return fails


def part_X(fails):
    print("Family X (mixed hug: matrix A-bias fires down, "
          "quadratic B-bias silences up; apex slides along F)")
    s_tab = {F(-1, 2): F(-1, 4), F(-1, 4): F(-3, 16), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
               F(1, 4): 2, F(1, 2): 2}
    adimB_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
                 F(1, 4): 1, F(1, 2): 1}
    bmA_tab = {F(-1, 2): F(-3, 10), F(-1, 4): F(-15, 76), F(0): F(0),
               F(1, 4): F(0), F(1, 2): F(0)}
    bmB_tab = {F(-1, 2): F(-3, 14), F(-1, 4): F(-15, 124), F(0): F(0),
               F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    adim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
                F(1, 4): 0, F(1, 2): 0}
    am_tab = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(2),
              F(1, 4): F(1, 4), F(1, 2): F(1, 2)}
    for t in TS:
        Af, Bf = Aform_X(t), Bform_X(t)
        x0A, ZA = branchA_frame_X(t)
        x0B, ZB = branchB_frame_X(t)
        pa = apex_point_X(t)
        fails = check(
            f"X0 t={t}: frames",
            frame_ok([Af], x0A, ZA) and frame_ok([Bf], x0B, ZB)
            and frame_ok([Af, Bf], pa, []), fails)
        rA, rB = rows_X(t)
        s = root_s(rA, rB)
        fails = check(f"X1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"X2 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(Af, Bf), 2) == dim_tab[t],
                     fails)
        fails = check(f"X3 t={t}: M′ dim 2",
                     dim_of(MP_ENTRIES, 2) == 2, fails)
        det = pair_det(Af, Bf)
        fails = check(f"X4 t={t}: det {det} ≠ 0", det != 0, fails)
        fails = check(f"X5 t={t}: branch_A dim 0/None",
                     dim_of(branch_dim_entries(Af, Bf, "A"), 2)
                     == (0 if t >= 0 else None), fails)
        bmA = node_margin_box(branch_margin_entries(Af, Bf, "A"),
                              x0A, ZA)
        fails = check(f"X6 t={t}: branch_A margin {bmA} "
                     f"(want {bmA_tab[t]})", bmA == bmA_tab[t],
                     fails)
        fails = check(f"X7 t={t}: branch_B dim (want {adimB_tab[t]})",
                     dim_of(branch_dim_entries(Af, Bf, "B"), 2)
                     == adimB_tab[t], fails)
        bmB = node_margin_box(branch_margin_entries(Af, Bf, "B"),
                             x0B, ZB)
        fails = check(f"X8 t={t}: branch_B margin {bmB} "
                     f"(want {bmB_tab[t]})", bmB == bmB_tab[t],
                     fails)
        fails = check(f"X9 t={t}: apex dim (want {adim_tab[t]})",
                     dim_of(apex_dim_entries(Af, Bf), 2)
                     == adim_tab[t], fails)
        am = node_margin_box(APEX_MARGIN_ENTRIES, pa, [])
        fails = check(f"X10 t={t}: apex margin {am} "
                     f"(want {am_tab[t]})", am == am_tab[t], fails)
    # X1b: up silence / down firing ratios
    for tt, want in ((F(1, 8), F(1, 8)), (F(1, 4), F(1, 4)),
                     (F(1, 2), F(1, 2))):
        rA, rB = rows_X(tt)
        s = root_s(rA, rB)
        fails = check(f"X1b t={tt}: s/t = {want}", s / tt == want,
                     fails)
    for tt, want in ((F(-1, 8), F(7, 8)), (F(-1, 4), F(3, 4)),
                     (F(-1, 2), F(1, 2))):
        rA, rB = rows_X(tt)
        s = root_s(rA, rB)
        fails = check(f"X1b t={tt}: |s|/|t| = {want}",
                     abs(s) / abs(tt) == want, fails)
    # X6b: branch_A down firing ratios (1−t²)/|t²+t−1|
    for tt, want in ((F(-1, 4), F(15, 19)), (F(-1, 2), F(3, 5))):
        x0A, ZA = branchA_frame_X(tt)
        bm = node_margin_box(branch_margin_entries(Aform_X(tt),
                                                   Bform_X(tt), "A"),
                             x0A, ZA)
        fails = check(f"X6b t={tt}: |bm|/|t| = {want}",
                     abs(bm) / abs(tt) == want, fails)
    # X8b: branch_B up silence ratios t/(1+t); down firing
    for tt, want in ((F(1, 4), F(1, 5)), (F(1, 2), F(1, 3))):
        x0B, ZB = branchB_frame_X(tt)
        bm = node_margin_box(branch_margin_entries(Aform_X(tt),
                                                   Bform_X(tt), "B"),
                             x0B, ZB)
        fails = check(f"X8b t={tt}: bm/t = {want}", bm / tt == want,
                     fails)
    for tt, want in ((F(-1, 4), F(15, 31)), (F(-1, 2), F(3, 7))):
        x0B, ZB = branchB_frame_X(tt)
        bm = node_margin_box(branch_margin_entries(Aform_X(tt),
                                                   Bform_X(tt), "B"),
                             x0B, ZB)
        fails = check(f"X8b t={tt}: |bm|/|t| = {want}",
                     abs(bm) / abs(tt) == want, fails)
    # X10b: apex jump slopes (2−t)/|t| up; (2−|t|)/|t| down
    for tt, want in ((F(1, 4), F(7)), (F(1, 2), F(3)),
                     (F(-1, 4), F(7)), (F(-1, 2), F(3))):
        am = node_margin_box(APEX_MARGIN_ENTRIES, apex_point_X(tt), [])
        sl = (F(2) - abs(am)) / abs(tt)
        fails = check(f"X10b t={tt}: slope {sl} (want {want})",
                     sl == want, fails)
    return fails


def part_Z(fails):
    print("Family Z (quadratic double-hug: the CLEAN (β) specimen; "
          "walk fires at depth 2 via the apex double-vacuity jump)")
    s_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): 2, F(-1, 4): 2, F(0): 0,
               F(1, 4): 2, F(1, 2): 2}
    bdim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
                F(1, 4): 1, F(1, 2): 1}
    bm_tab = {F(-1, 2): F(3, 14), F(-1, 4): F(5, 124), F(0): F(0),
              F(1, 4): F(3, 124), F(1, 2): F(1, 14)}
    am_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 12), F(0): F(2),
              F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    for t in TS:
        Af, Bf = Aform_Z(t), Bform_Z(t)
        x0A, ZA = branchB_frame_X(t)      # {A_Z = 0}: (0, t²), [(1, −t)]
        x0B, ZB = branchB_frame_Z(t)     # {B_Z = 0}: (t², 0), [(−t, 1)]
        pa = apex_point_Z(t)
        fails = check(
            f"Z0 t={t}: frames",
            frame_ok([Af], x0A, ZA) and frame_ok([Bf], x0B, ZB)
            and frame_ok([Af, Bf], pa, []), fails)
        rA, rB = rows_Z(t)
        s = root_s(rA, rB)
        fails = check(f"Z1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"Z2 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(Af, Bf), 2) == dim_tab[t],
                     fails)
        fails = check(f"Z3 t={t}: M′ dim 2",
                     dim_of(MP_ENTRIES, 2) == 2, fails)
        det = pair_det(Af, Bf)
        fails = check(f"Z4 t={t}: det {det} ≠ 0", det != 0, fails)
        fails = check(f"Z5 t={t}: branch_A dim (want {bdim_tab[t]})",
                     dim_of(branch_dim_entries(Af, Bf, "A"), 2)
                     == bdim_tab[t], fails)
        bmA = node_margin_box(branch_margin_entries(Af, Bf, "A"),
                              x0A, ZA)
        fails = check(f"Z6 t={t}: branch_A margin {bmA} "
                     f"(want {bm_tab[t]})", bmA == bm_tab[t], fails)
        fails = check(f"Z7 t={t}: branch_B dim (want {bdim_tab[t]})",
                     dim_of(branch_dim_entries(Af, Bf, "B"), 2)
                     == bdim_tab[t], fails)
        bmB = node_margin_box(branch_margin_entries(Af, Bf, "B"),
                             x0B, ZB)
        fails = check(f"Z7 t={t}: branch_B margin {bmB} "
                     f"(want {bm_tab[t]})", bmB == bm_tab[t], fails)
        fails = check(f"Z8 t={t}: apex dim 0",
                     dim_of(apex_dim_entries(Af, Bf), 2) == 0,
                     fails)
        am = node_margin_box(APEX_MARGIN_ENTRIES, pa, [])
        fails = check(f"Z9 t={t}: apex margin {am} (want {am_tab[t]})",
                     am == am_tab[t], fails)
    # Z1b: silence ratios s/t = t at ±1/4, ±1/2
    for tt in (F(1, 4), F(1, 2), F(-1, 4), F(-1, 2)):
        rA, rB = rows_Z(tt)
        s = root_s(rA, rB)
        fails = check(f"Z1b t={tt}: s/t = {tt}", s / tt == tt,
                     fails)
    # Z6b: branch silence ratios → 0 at ±1/4, ±1/2
    for tt, want in ((F(-1, 2), F(-3, 7)), (F(-1, 4), F(-5, 31)),
                     (F(1, 4), F(3, 31)), (F(1, 2), F(1, 7))):
        x0A, ZA = branchB_frame_X(tt)
        bm = node_margin_box(branch_margin_entries(Aform_Z(tt),
                                                   Bform_Z(tt), "A"),
                             x0A, ZA)
        fails = check(f"Z6b t={tt}: bm/t = {want}", bm / tt == want,
                     fails)
    # Z9b: apex jump slopes (2 − t²/(1+t))/|t|
    for tt, want in ((F(1, 4), F(39, 5)), (F(1, 2), F(11, 3)),
                     (F(-1, 4), F(23, 3)), (F(-1, 2), F(3))):
        am = node_margin_box(APEX_MARGIN_ENTRIES, apex_point_Z(tt), [])
        sl = (F(2) - am) / abs(tt)
        fails = check(f"Z9b t={tt}: slope {sl} (want {want})",
                     sl == want, fails)
    # Z10: value-based vacuity census
    x0A, ZA = branchB_frame_X(F(0))       # branch_A slice at t=0
    x0B, ZB = branchA_frame_X(F(0))       # branch_B slice at t=0
    pa0 = apex_point_Z(F(0))
    fails = check("Z10 t=0: apex F,G vacuous",
                 vac(FWALL, pa0, []) and vac(GWALL, pa0, []), fails)
    fails = check("Z10 t=0: branch_A F vacuous (G kept)",
                 vac(FWALL, x0A, ZA)
                 and not vac(GWALL, x0A, ZA), fails)
    fails = check("Z10 t=0: branch_B G vacuous (F kept)",
                 vac(GWALL, x0B, ZB)
                 and not vac(FWALL, x0B, ZB), fails)
    q = F(1, 4)
    x0A1, ZA1 = branchB_frame_X(q)
    x0B1, ZB1 = branchA_frame_X(q)
    pa1 = apex_point_Z(q)
    fails = check("Z10 t=1/4: apex F,G kept",
                 not vac(FWALL, pa1, []) and not vac(GWALL, pa1, []),
                 fails)
    fails = check("Z10 t=1/4: branch slices keep F, G",
                 not vac(FWALL, x0A1, ZA1)
                 and not vac(GWALL, x0B1, ZB1), fails)
    return fails


def part_Zp(fails):
    print("Family Z′ (MATRIX-class (β) at a MOVING corner: the "
          "co-moving composition; walk fires at depth 2)")
    s_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): 2, F(-1, 4): 2, F(0): 0,
               F(1, 4): 2, F(1, 2): 2}
    bdim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
                F(1, 4): 1, F(1, 2): 1}
    bm_tab = {F(-1, 2): F(1, 10), F(-1, 4): F(1, 36), F(0): F(0),
              F(1, 4): F(1, 28), F(1, 2): F(1, 6)}
    am_tab = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 20), F(0): F(2),
              F(1, 4): F(1, 12), F(1, 2): F(1, 2)}
    for t in TS:
        Af, Bf = Aform_Zp(t), Bform_Zp(t)
        Ff, Gf = FWALL_Zp(t), GWALL_Zp(t)
        x0A, ZA = branchA_frame_Zp(t)
        x0B, ZB = branchB_frame_Zp(t)
        pa = apex_point_Zp(t)
        fails = check(
            f"R0 t={t}: frames",
            frame_ok([Af], x0A, ZA) and frame_ok([Bf], x0B, ZB)
            and frame_ok([Af, Bf], pa, []), fails)
        rA, rB, rF, rG = rows_Zp(t)
        s = root_s_moving(rA, rB, rF, rG)
        fails = check(f"R1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"R2 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries_m(Af, Bf, Ff, Gf), 2)
                     == dim_tab[t], fails)
        fails = check(f"R3 t={t}: M′ dim 2",
                     dim_of(mp_entries_m(Ff, Gf), 2) == 2, fails)
        det = pair_det(Af, Bf)
        fails = check(f"R4 t={t}: det {det} ≠ 0", det != 0, fails)
        fails = check(f"R5 t={t}: branch_A dim (want {bdim_tab[t]})",
                     dim_of(branch_dim_entries_m(Af, Bf, "A", Ff, Gf),
                            2) == bdim_tab[t], fails)
        bmA = node_margin_box(
            branch_margin_entries_m(Af, Bf, "A", Ff, Gf), x0A, ZA)
        fails = check(f"R6 t={t}: branch_A margin {bmA} "
                     f"(want {bm_tab[t]})", bmA == bm_tab[t], fails)
        fails = check(f"R7 t={t}: branch_B dim (want {bdim_tab[t]})",
                     dim_of(branch_dim_entries_m(Af, Bf, "B", Ff, Gf),
                            2) == bdim_tab[t], fails)
        bmB = node_margin_box(
            branch_margin_entries_m(Af, Bf, "B", Ff, Gf), x0B, ZB)
        fails = check(f"R7 t={t}: branch_B margin {bmB} "
                     f"(want {bm_tab[t]})", bmB == bm_tab[t], fails)
        fails = check(f"R8 t={t}: apex dim 0",
                     dim_of(apex_dim_entries_m(Af, Bf, Ff, Gf), 2) == 0,
                     fails)
        am = node_margin_box(apex_margin_entries_m(Ff, Gf), pa, [])
        fails = check(f"R9 t={t}: apex margin {am} (want {am_tab[t]})",
                     am == am_tab[t], fails)
    # R1b: silence ratios s/t = t at ±1/4, ±1/2
    for tt in (F(1, 4), F(1, 2), F(-1, 4), F(-1, 2)):
        rA, rB, rF, rG = rows_Zp(tt)
        s = root_s_moving(rA, rB, rF, rG)
        fails = check(f"R1b t={tt}: s/t = {tt}", s / tt == tt, fails)
    # R6b: branch silence ratios bm/t = t/(2−t)
    for tt, want in ((F(-1, 2), F(-1, 5)), (F(-1, 4), F(-1, 9)),
                     (F(1, 4), F(1, 7)), (F(1, 2), F(1, 3))):
        x0A, ZA = branchA_frame_Zp(tt)
        bm = node_margin_box(
            branch_margin_entries_m(Aform_Zp(tt), Bform_Zp(tt), "A",
                                    FWALL_Zp(tt), GWALL_Zp(tt)),
            x0A, ZA)
        fails = check(f"R6b t={tt}: bm/t = {want}", bm / tt == want,
                     fails)
    # R9b: apex jump slopes (2 − t²/(1−t))/|t|
    for tt, want in ((F(-1, 2), F(11, 3)), (F(-1, 4), F(39, 5)),
                     (F(1, 4), F(23, 3)), (F(1, 2), F(3))):
        am = node_margin_box(
            apex_margin_entries_m(FWALL_Zp(tt), GWALL_Zp(tt)),
            apex_point_Zp(tt), [])
        sl = (F(2) - am) / abs(tt)
        fails = check(f"R9b t={tt}: slope {sl} (want {want})",
                     sl == want, fails)
    # R10: value-based vacuity census
    x0A0, ZA0 = branchA_frame_Zp(F(0))
    pa0 = apex_point_Zp(F(0))
    fails = check("R10 t=0: apex F,G vacuous",
                 vac(FWALL_Zp(F(0)), pa0, [])
                 and vac(GWALL_Zp(F(0)), pa0, []), fails)
    fails = check("R10 t=0: branch_A F vacuous (G kept)",
                 vac(FWALL_Zp(F(0)), x0A0, ZA0)
                 and not vac(GWALL_Zp(F(0)), x0A0, ZA0), fails)
    q = F(1, 4)
    x0A1, ZA1 = branchA_frame_Zp(q)
    pa1 = apex_point_Zp(q)
    fails = check("R10 t=1/4: apex F,G kept",
                 not vac(FWALL_Zp(q), pa1, [])
                 and not vac(GWALL_Zp(q), pa1, []), fails)
    fails = check("R10 t=1/4: branch_A F kept",
                 not vac(FWALL_Zp(q), x0A1, ZA1), fails)
    return fails


def main():
    print("M007 §6.7 probe 10: the (β)-gap corner analysis — "
          "families Y, Y′, X, Z, Z′ (pre-registered predictions "
          "in the module docstring)")
    fails = []
    fails = part_Y(fails)
    fails = part_Yp(fails)
    fails = part_X(fails)
    fails = part_Z(fails)
    fails = part_Zp(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for m in fails:
            print("  FAIL:", m)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
