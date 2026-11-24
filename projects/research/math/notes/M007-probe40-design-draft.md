# M007 probe 40 — DESIGN DRAFT (the edge-quiet/Puiseux
# general law, (λ39) — THEOREM C: the edge-quiet CLOSED
# FORMS both sides + the Puiseux classification (orders
# 2 / 3 / ≡0) + the EDGE-MATCH discovery)

Status: DESIGN (passes 1–2 complete on every load-bearing
law at draft-write, honestly dated; the closed forms
cross-checked against ALL the frozen probe-38 grid tables
before this draft was written; registration after the
second hand; NO machine run before registration). Date:
2026-11-19. Queue authority: addendum 29's queue — the
edge-quiet/Puiseux general law (the standing D(0) = 0
Puiseux question's first realized case D18, generalized);
addendum 28 (G) carried it first.

## 0. The question and the answer

(λ37) registered D18's down law s⁻ = −t³/(1−2t) EXACT — the
programme's first third-order margin law — as an UNSCRIPTED
instance, with the general edge-quiet theory OPEN: when is
the edge-quiet margin t², when t³, when higher? THE ANSWER,
twice-handed, as a CLOSED-FORM THEOREM with a two-parameter
Puiseux classification: on the clean edge-quiet slice of the
row-riding stratum, BOTH sides' margins are EXACT rational
closed forms in t; the down side's Puiseux order is 2
GENERERICALLY (coefficient ab′−β), drops to 3 at the
codim-1 COINCIDENCE ab′ = β (coefficient −αβ: D18 is the
positive instance, a NEW negative instance D22 the mirror),
and collapses to s⁻ ≡ 0 EXACT at the codim-2 EDGE-MATCH
planes {ab′ = β, αβ = 0} — a NEW all-orders-match shape
living OUTSIDE the piece-quiet stratum (the quiet-s≤0
census gains a new member class). The b′ = 0 limit unifies
with Theorem B: C₀ = −β (D15/D17 recovered verbatim).

## 1. The clean chart and the edge-quiet slice

THE CLEAN CHART (the r¹ = −1 chart; coordinates (u, x₂, w)
= (x₁, x₂, x₃); the D18 geometry): σA_t = −(1+αt)w + ta,
σB_t = −(1+βt)u + b′tw + t, σ = (−1,−1); region = box ∩
{u ≥ t} (ONE row, r_t = u − t, r¹ = −1; σB⁰ = −u = −r⁰:
the carrier, k = 1; σA⁰ = −w: the slack plane w = 0). Four
tilt parameters (α, β, a, b′); the x₂-direction is
uncoupled (the clean-slice assumption; the x₂-coupled
general case OPEN, noted). THE SUM (Theorem A): sum =
σB¹ + r¹ = −βu + b′w + (c−1) with c = σB¹'s constant;
here c = 1 is BUILT IN (σB_t's constant is exactly t).
On the piece P = {u = 0, −2 ≤ w ≤ 0}: sum = b′w. THE
SLICES OF THE CHART: c > 1: down-fires-up (D16's class:
sum = u+1); c = 1, b′ = 0: PIECE-QUIET (Theorem B:
D15 β = −1, D17 β = 0); c = 1, b′ < 0: THE EDGE-QUIET
SLICE (this unit: sum = b′w ≥ 0 on P, inf = 0 attained
ONLY at the both-zero edge {u = w = 0}; S⁺ = −2b′ > 0
fires up, S⁻ = 0 quiet down); c < 1: down-fires-down.
The r¹ = +1 chart (D19's geometry) is the mirror — noted,
not this unit.

## 2. THEOREM C (the edge-quiet closed forms; both sides
exact, global on the region)

**Statement.** At the clean edge-quiet slice (c = 1,
b′ < 0), for |t| ≤ 1/2 with 1+αt > 0, 1+βt > 0:
- UP (t > 0): **s⁺(t) = min(2 + (2α+a)t, −2b′t − βt²)**
  (the far-corner min).
- DOWN (t < 0): **s⁻(t) = t²(ab′ − β − αβt)/(1 + (α+b′)t)**
  (the row-tight two-line tent balance), attained at
  (u, w)(t) = (t, t(βt+a)/(1+(α+b′)t)).

**Proof (twice-handed).** UP: on t > 0, σA is strictly
decreasing in w (slope −(1+αt) < 0) and σB is strictly
decreasing in u (slope −(1+βt) < 0) AND in w (slope b′t <
0): every coordinate move off (u, w) = (t, −2) decreases
σB or σA; the max of the min is min(max σA, max σB) =
min(σA(−2), σB(t,−2)) = min(2+(2α+a)t, −βt²−2b′t). ∎
DOWN: σB is maximized in u at the row u = t; there
σB(t, w) = −βt² + b′tw is STRICTLY INCREASING in w
(b′t > 0) while σA is strictly decreasing: the max of
min(σA, σB(t,·)) is the TENT CROSSING σA = σB(t,·),
w* = t(βt+a)/(1+(α+b′)t) (inside the box: |w*| = O(t)),
with value v(t) = t²(ab′−β−αβt)/(1+(α+b′)t) (the algebra
twice-hand: v·(1+(α+b′)t) = −(1+αt)t(βt+a) + ta(1+(α+b′)t)
= t²(ab′−β−αβt)). Points off u = t have smaller σB;
points with w on either side of w* have min < v. ∎
Both proofs are global over the region (the x₂-direction:
uncoupled — any x₂ ∈ box attains).

**The frozen cross-checks (pre-draft)**: D18's grid
(1/16, 1/96, 0, 9/16, 5/4) — the closed forms give down
−t³/(1−2t) = 1/96, 1/16 and up min(2−t, 2t+t²) = 9/16,
5/4 ✓✓; D15 (b′ = 0, β = −1): down −βt² = t² = 1/16,
1/4 ✓; D17 (β = 0): ≡ 0 ✓; the sum forms (probe-38's
faces: D15 x₁, D17 0, D18 x₁−x₃) ✓✓.

## 3. THE PUISEUX CLASSIFICATION (the queue question
answered) + THE EDGE-MATCH

From the down closed form (b′ < 0 fixed, the tilts vary):
- **ab′ ≠ β (generic): ORDER 2**, s⁻ ~ (ab′−β)t²:
  quiet-POSITIVE if ab′ > β, quiet-NEGATIVE (dies at
  order 2) if ab′ < β.
- **ab′ = β (codim-1 COINCIDENCE): ORDER 3**, s⁻ ~
  −αβt³: positive iff αβ > 0. D18 (α,β,a,b′) =
  (−1,−1,1,−1): ab′ = β, αβ = 1: s⁻ = −t³/(1−2t) — the
  registered law RE-DERIVED as the codim-1 instance; the
  NEW mirror D22 = (−1,1,−1,−1): ab′ = 1 = β, αβ = −1:
  s⁻ = t³/(1−2t) — QUIET-NEGATIVE AT ORDER 3 (dies at
  third order: the first registered instance).
- **ab′ = β ∧ αβ = 0 (codim-2): s⁻ ≡ 0 EXACT — THE
  EDGE-MATCH.** PROOF (global, exact, all t < 0): the
  edge-match set = {α = 0, ab′ = β} ∪ {β = 0, a = 0}
  (ab′ = β ∧ β = 0 forces a = 0). First plane: σA =
  −w + ta: σA > 0 ⟺ w < ta; σB(t,w) = −βt² + b′tw with
  β = ab′: = b′t(w − at): b′t > 0, so σB > 0 ⟺ w > at:
  CONTRADICTION — min ≤ 0 everywhere, equality at
  (t, ta) (σA = σB = 0): s⁻ ≡ 0. Second plane: σA =
  −(1+αt)w: σA > 0 ⟺ w < 0; σB(t,w) = b′tw: σB > 0 ⟺
  w > 0: contradiction; equality at w = 0: s⁻ ≡ 0. ∎
  Outside the edge-match set s⁻ ≢ 0 (orders 2, 3 above),
  so the classification is EXACT. THE MEANING: a NEW
  all-orders-match shape — s⁻ ≡ 0 with s⁺ LINEAR (fires
  up) — realized OUTSIDE the piece-quiet stratum: the
  all-orders match does NOT require sum ≡ 0 on the
  piece; the quiet-s≤0 census {D11, D12, F3c, D17, D19}
  gains the edge-match class (specimen D23 below).
  The balance point at the edge-match: the parallel
  retreat (u, w)(t) = (t, ta) resp. (t, 0) — the
  attainer retreats in LOCKSTEP with the σA-plane.

## 4. THE UNIFICATION (Theorem B as the b′ = 0 limit)

At b′ = 0 (the piece-quiet slice, c = 1): sum ≡ −βu ≡ 0 on
the piece; the down closed form's limit: t²(0−β−αβt)/(1+αt)
= −βt²(1+αt)/(1+αt) = **−βt² = C₀t² with C₀ = −β** —
Theorem B's second-order law with the C₀ coefficient
IDENTIFIED in the tilt parameters (the general C₀ =
−μ·r¹ formula: μ = −β here, r¹ = −1: C₀ = −(−β)(−1) = −β
✓). D15 (β = −1): s = t² ✓ frozen; D17 (β = 0): s ≡ 0 ✓
frozen. The piece-quiet and edge-quiet levels are ONE
family: the b′-axis.

## 5. The controlled specimens (the (λ37) pattern: the
D18 geometry, only the tilts vary)

All with A-form (0, 0, 1+αt, −ta), B-form (1+βt, 0,
−b′t, −t), row u ≥ t, box — the probe-38 five-family
geometry verbatim:
- **D18** (−1,−1,1,−1): ORDER 3 POSITIVE (the frozen
  instance re-derived): down (1/96, 1/16); up (9/16,
  5/4); balance w*(−1/4) = −5/24, v = 1/96.
- **D20** (−1,−1,1,−1/2): ORDER 2 POSITIVE (ab′−β =
  1/2 > 0): down closed t²(1/2−t)/(1−(3/2)t) = (3/88,
  1/7); up min(2−t, t+t²) = (5/16, 3/4); balance
  w*(−1/4) = −5/22, v = 3/88; sum = u − w/2: S⁺ = 1.
- **D21** (−1,−1,1,−2): ORDER 2 NEGATIVE (ab′−β = −1):
  down t²(−1−t)/(1−3t) = (−3/112, −1/20); up min(2−t,
  4t+t²) = (17/16, 3/2) — the f-cap BITES at t = 1/2
  (3/2 < 9/4); balance w*(−1/4) = −5/28, v = −3/112;
  sum = u − 2w: S⁺ = 4.
- **D22** (−1,1,−1,−1): ORDER 3 NEGATIVE (αβ = −1):
  down t³/(1−2t) = (−1/96, −1/16); up min(2−3t, 2t−t²) =
  (7/16, 1/2) — the f-cap bites at t = 1/2; balance
  w*(−1/4) = 5/24, v = −1/96; sum = −u − w: S⁺ = 2.
- **D23** (0,−1,1,−1): THE EDGE-MATCH (αβ = 0 ∧ ab′ =
  β): down ≡ (0, 0) EXACT (the contradiction proof; the
  balance = the parallel retreat (t, t)); up min(2+t,
  2t+t²) = (9/16, 5/4); sum = u − w: S⁺ = 2.
- Unification faces: **D15** (−1,−1,1,0): down −βt² =
  (1/16, 1/4); up min(2−t, t²) = (1/16, 1/4) — s = t²
  both sides ✓ frozen. **D17** (−1,0,1,0): down −βt² ≡
  0; up min(2−t, 0) ≡ 0 — s ≡ 0 both sides ✓ frozen.

## 6. Passes (honest log)

PASS 1 (2026-11-19, pre-window): the balance derivation,
the closed form v(t), the D18 exact check, the dichotomy,
the E4 (= D23) contradiction argument, the b′ = 0 limit.
PASS-1 ERROR, caught in pass 2: D17's β MISLABELED as
−1 (conflating D17's B = x₁ − t with D15's B = (1−t)x₁ −
t), which corrupts the unification face (−βt² = t² ≠ 0
against the frozen s ≡ 0); corrected against the frozen
probe-38 registry (B1 vectors: D17 (−1,0,0,0) ⟹ β = 0) —
DESIGN CATCH 22 (the tally TWENTY-ONE → TWENTY-TWO: a
would-be wrong registered prediction, caught
pre-registration by the cross-check discipline). Also in
pass 2: an arithmetic slip in the E21·... D21 direct-LP
check (−3/10 mis-converted as −6/40 instead of −12/40)
FLAGGED IMMEDIATELY by the check's own consistency test
(f ≠ g at the supposed crossing) and re-computed: −1/20
✓ — process hygiene, not a tally catch (no prediction
was affected). PASS 2 (2026-11-19): the closed forms
re-derived term by term (the v·(1+(α+b′)t) expansion
twice); the up-side min re-derived (both forms decrease
in w on t > 0); the edge-match proofs on BOTH planes; the
b′ = 0 limit; the D18/D15/D17 grid values re-computed
against the FROZEN probe-38 output (all match); the E1·..
D20–D22 balance values re-computed by the direct tent
crossing (D21 at t = −1/2: the crossing w = −3/10, value
−1/20 ✓ = the closed form ✓). No unsettled items at
draft.

## 7. Probe 40 (registration plan; static count pre-run)

File math/m007_sidefree_probe40.py; output …-output.txt;
TS grid; exact Fractions; the probe-39 core reused
(lp_max; the 4-var margin LP: rows σA ≥ v, σB ≥ v, the
row u ≥ t, the 6 box walls; C(9,4) = 126 vertex solves
per LP). Parts and CHECK COUNT (recounted at code-write):

- P40-0: s(0) = 0 per family (7 families) = 7
- P40-A: the down closed form vs the global LP at t =
  −1/4, −1/2 (5 edge families) = 10
- P40-B: the up closed form vs the global LP at t =
  1/4, 1/2 (5 edge families) = 10
- P40-C: the balance point (f(w*) == g(t,w*) == the
  closed form at t = −1/4) (5) = 5
- P40-D: the classification sign/zero face (the LP down
  values vs the predicted class at both down t) (5×2)
  = 10
- P40-E: the order arithmetic (the predicted class from
  (ab′−β, αβ): D18 order-3+, D20 order-2+, D21 order-2−,
  D22 order-3−, D23 edge-match) (5) = 5
- P40-F: the order-3 ratio face s⁻(−1/4)/(−1/64) ==
  −αβ/(1+(α+b′)(−1/4)) for D18, D22 = 2
- P40-G: the unification: D15, D17 down+up closed forms
  vs the LP (2×4) + the class arithmetic (2) = 10
- P40-H: the sum faces for D20–D23: sum(0,−2) = −2b′ =
  S⁺ > 0 ∧ sum(0,0) = 0 ∧ the piece-monotonicity b′ ≤ 0
  (4×2) = 8
TOTAL: 67 checks.

PREDICTIONS (pre-registered, §5's tables verbatim). The
down grid: D18 (1/96, 1/16), D20 (3/88, 1/7), D21
(−3/112, −1/20), D22 (−1/96, −1/16), D23 (0, 0), D15
(1/16, 1/4), D17 (0, 0). The up grid: D18 (9/16, 5/4),
D20 (5/16, 3/4), D21 (17/16, 3/2), D22 (7/16, 1/2), D23
(9/16, 5/4), D15 (1/16, 1/4), D17 (0, 0). The balances at
t = −1/4: D18 (−5/24, 1/96), D20 (−5/22, 3/88), D21
(−5/28, −3/112), D22 (5/24, −1/96), D23 (−1/4, 0). The
classes: D18 (3, +), D20 (2, +), D21 (2, −), D22 (3, −),
D23 (match). The ratios: D18 −2/3, D22 +2/3. The sums:
S⁺ = (D18 2, D20 1, D21 4, D22 2, D23 2), S⁻ = 0.

FAILURE HANDLING: any FAIL → preserve verbatim
(-runN-FAILED/-runN-CRASH), diagnose, correct with a dated
(p40-k) note, re-run; never edit a prediction silently.

Post-run note (added after the run): the registered
probe 40 ran 67/67 FIRST-RUN CLEAN (the static count 67
recomputed at code-write matched the draft: 7+10+10+5+
10+5+2+10+8; no crash files). The predictions all stood:
every closed form matched the global LP at every grid t
for all seven families (the composite checks LP ==
table == closed form); the balance points exact (D18
(−5/24, 1/96), D20 (−5/22, 3/88), D21 (−5/28, −3/112),
D22 (5/24, −1/96), D23 (−1/4, 0) — the parallel
retreat); the classification faces (orders 2/3/match,
signs, ratios ±2/3); the up f-caps on D21/D22 at t = 1/2;
the edge-match D23 down ≡ 0; the unification −βt² on
D15/D17. The frozen probe-38 grids reproduced verbatim
through the Theorem-C engine (D18, D15, D17). The second
hand (ses_e0db17060ffePzBKw4orC33cfA) completed SILENTLY
with no text — the twelfth launch failure, a new mode;
the main-agent twice-hand fallback was the second hand.
Records: M007 addendum 30; STATE finding 89;
CRITIC-PROTOCOL unit 37; the cycles bracket. The D17
β-mislabel stands recorded as design catch 22 (tally
TWENTY-TWO).
