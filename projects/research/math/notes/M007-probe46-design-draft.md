# M007 probe 46 — DESIGN DRAFT (the (λ45) unit — THE
# MULTI-ENTRY REDUCTION at the row-riding stratum: addendum
# 28's queued multi-row/mixed-carrier item CLOSED — Theorems
# A′/B′ (the per-side binding law + the per-side
# second-order law), the opposite-side INERTNESS lemma, and
# the coincident mixed carrier (the (λ9)-sliver's d = 3
# lift, the inverted-carrier firing law))

Unit (λ45), 2026-11-19. Standing context: addendum 28
((λ37) Theorems A/B proved for the SINGLE-row tight-set;
scope (i): the MULTI-ROW/mixed-carrier strata queued);
addendum 27 (the cone slope law — dim-free, carrier-free,
the multi-row cones already in its hypothesis); addendum
29 (B) (the wall-multiplicity/firing-depth law: "a census,
not a theorem — needs the multi-row strata first" — the
named OPEN target this unit unlocks); addendum 35 (the
(λ44) absorption — the root-level multi-CUTTING-row case;
this unit is the ROW-RIDING complement).

## 0. The question and the answer

**QUESTION (addendum 28 scope (i)).** Theorems A/B are
proved for the configuration "the piece's relint tight-set
= {row j}" — ONE tight row. What happens with (a) a second
row tight on the piece's relint (multi-row carriers), and
(b) box-wall + row mixed carriers?

**ANSWER — THE MULTI-ENTRY REDUCTION.** Every multi-entry
configuration at the row-riding stratum (dim Z₀ = 2)
reduces per side to exactly one of:
(I) SAME-SIDE PROPORTIONAL ROWS — forced proportional
(§1); the per-side binding row gives Theorem A′ (the sum
law with ρˢ = max/min of the normalized motions) and
Theorem B′ (the per-side second-order law, C₀ˢ = μˢρˢ):
the (λ10) motion-switch structure at the row-riding
stratum, with per-side everything (a one-sided
fire/die + a one-sided quiet t² is realizable: MD2);
(II) OPPOSITE-SIDE ROWS — INERT for s(t) (the inertness
lemma, §4: the carrier is monotone in the wall coordinate,
the max sits AT the bottom wall, which the opposite row
never moves): the tied pair degenerates the region to the
moving plane WITHOUT changing s (MD3 = D17 verbatim); the
crossed pair EMPTIES the region (the None path: MD4-down);
the wide pair never binds (MD4-up = D15 verbatim);
(III) THE COINCIDENT MIXED CARRIER (the row's wall = a
box-wall plane at t = 0) — the (λ9)-sliver's d = 3 lift:
the two orientations exhaust it: the row-riding
orientation (the film = the frozen face, the max at the
moving face only if the jet is inverted — impossible for
the row-riding monotone carrier: absorbed into (II)) and
the INVERTED orientation (σX⁰ = +k·w ≥ 0 INSIDE the
slab: MD5/MD6): the film on the frozen face, the max at
the moving face, THE SLIVER LAW S⁺ = σX¹ + kc (the naive
static-film reading sup σX¹ is FALSE — the cone's
v-optimization load-bearing, the D15 lesson's new
instance), with the all-orders match (σX¹ = −kc: s ≡ 0:
MD6) as the quiet branch.

## 1. The tight-set structure lemma

At the row-riding configuration (dim Z₀ = 2, the piece's
affine hull a 2-plane P): every tight entry's zero set
contains P. (a) Two tight translation rows: their zero
planes both contain P, hence both EQUAL P's plane; two
affine forms with the same zero plane are proportional:
r⁰_{j′} = λ·r⁰_j; on a 3-dim region both ≥ 0 forces
λ > 0 (a common feasible interior point) — SAME-SIDE
PROPORTIONALITY FORCED (the (λ8a) forcing lifted to d =
3). (b) A tight t-fixed box wall: its plane contains P,
hence equals P's plane — the piece's plane IS a box-wall
plane: the coincident mixed carrier (§5); a box wall
merely BOUNDING the piece (not tight on the relint) is
stratus business as usual (the (λ35) caps). (c) Two tight
rows on OPPOSITE feasible sides (λ < 0 in the loose
sense): the region near P is the SLIVER between their
walls — the opposite-side case (§4). The k-coincidence is
plane-level: σX⁰ vanishes on P ⟹ σX⁰ = −k_j·r⁰_j =
−k_{j′}·r⁰_{j′} with k_{j′} = k_j/λ — consistent against
the whole tight-set.

## 2. Theorem A′ (the per-side sum law; same-side rows)

Normalize: ρ_e := −r¹_e/λ_e for each tight row e (the
wall speed toward the region's interior, in the r⁰_j
scale; single row: ρ_j = −r¹_j). The region near P at
sign s: {r⁰_j ≥ ρˢt} with ρ⁺ = max_e ρ_e, ρ⁻ = min_e ρ_e
(the per-side BINDING row: t > 0 binds the largest ρ, t <
 0 the smallest). **THEOREM A′:** S⁺ = sup_piece(σX¹ −
k·ρ⁺), S⁻ = inf_piece(σX¹ − k·ρ⁻); the trichotomy per
side. PROOF: the cone at a piece relint point: the rows'
retreat conditions collapse to v·∇r⁰_j ≥ ρˢ (the binding
one implies the others, both signs); the carrier rate
σX¹ − k·v·∇r⁰... with the coincidence σX⁰ = −kr⁰_j: the
rate is σX¹ − k·(v·∇r⁰_j), maximized at the cone edge
v·∇r⁰_j = ρˢ: bind = σX¹ − kρˢ; boundary/edge points as
in Theorem A (smaller cones, both-zero edges ≤ the sup).
The cone law (addendum 27) already implies it (the
multi-row cones are in its hypothesis); A′ is the
REDUCTION — the whole per-side first-order story is ONE
affine function on the piece, per side. ∎
CONSISTENCY: MD2 (rows ρ = 1, 3/2): ρ⁺ = 3/2, ρ⁻ = 1:
sum⁺ = σB¹ − ρ⁺ ≡ (1+x₁)|_{x₁=0} − 3/2 = −1/2: DIES up
(slope 1/2); sum⁻ ≡ 0: QUIET down — the (λ10)(c)
one-sided structure REAL at the row-riding stratum.

## 3. Theorem B′ (the per-side second-order law)

**THEOREM B′:** if sumˢ ≡ 0 on the piece, then σX¹ ≡
kρˢ + μˢ·r⁰_j as forms (μˢ the wall-normal coefficient),
and the FORM IDENTITY σX_t = (μˢt − k)·r̃ˢ(t) + C₀ˢt²
holds with r̃ˢ(t) := r⁰_j − ρˢt (the side's binding row,
normalized) and **C₀ˢ = μˢ·ρˢ**. On the region r̃ˢ(t) ≥ 0
(the binding row is the active constraint, both signs) and
μˢt − k < 0 (small |t|, k > 0): σX_t ≤ C₀ˢt² with
equality on the moving binding wall; the wall meets the
piece's continuation where σY_t ≈ σY⁰ > 0 ≥ C₀ˢt²;
therefore s(t) = C₀ˢt² EXACTLY on that side. ∎ PROOF as
in Theorem B (the identity is global-as-forms; the
attainment on the wall; the sign laws). RECOVERIES: single
row (ρˢ = ρ_j): C₀ = μρ = −μr¹_j ✓ D15 (1,1) → t²; D17
(0,0) → 0; D19 (μ,ρ) = (1,−1) → −t² ✓ all three registered
tables. THE SWITCHED CASE: the two sides carry DIFFERENT
(μˢ, C₀ˢ) — a one-sided (β) (quiet up at C₀⁺t² while
dying down at first order, or any per-side combination)
is realizable within the census (MD2: quiet down t², dies
up).

## 4. The opposite-side INERTNESS lemma

Rows on the opposite feasible side of P (the sliver
{ρ_lo(t) ≤ r⁰ ≤ ρ_hi(t)} near P): **LEMMA:** at the
row-riding orientation (the carrier X with σX⁰ = −k·r⁰_j,
k > 0, the feasible side r⁰ ≥ ρt), σX_t is DECREASING in
r̃ = r⁰ − ρˢt (coefficient −k + μˢt < 0), so the max of
min(σX_t, σY_t) over the region near P sits AT the bottom
wall r̃ = 0 — which the opposite-side row never moves —
and every opposite-side row is INERT for s(t): (a) WIDE
(ρ_hi − ρ_lo > 0 both sides): the row is slack at the
bottom wall and at the X-positive zone (which is
second-order thin in the quiet case, first-order but
monotone-bounded in the firing case — the max still at
r̃ = 0): s(t) = the single-row value VERBATIM (MD4-up =
D15's t²); (b) TIED (ρ_hi = ρ_lo): the region degenerates
to the moving plane; the max at r̃ = 0 = the whole region:
s unchanged (MD3 = D17's 0); (c) CROSSED on a side
(ρ_hi < ρ_lo·(sign-adjusted)): the region EMPTIES: the
None path (MD4-down). ∎ THE DIMENSION CONTRAST: at d = 2
the (λ9)/(λ10) sliver's cap was LOAD-BEARING (the
tent-entries' max lives in the sliver's interior); at d =
3 the row-riding carrier is MONOTONE — the max sits on the
wall — and the opposite-side interference dissolves. The
second-order-thin X-zone (the quiet case: σX_t ≥ 0 ⟺
0 ≤ r̃ ≤ C₀t²/(k−μt)) is the quantitative form of the
non-interference.

## 5. The coincident mixed carrier (the (λ9)-sliver lift)

The row's wall = a box-wall plane at t = 0 (r⁰_j ∝ the
box wall form; the box wall t-FIXED, ρ_box = 0; the row
moves at c = r¹-normalized). The region near P: the SLAB
between the frozen face and the moving wall — alive on
the side the row retreats INTO the box (width |c|t),
empty-domain on the other (the row pushes the wall out of
the box: the whole region dies: None). TWO ORIENTATIONS:
(i) the ROW-RIDING orientation (σX⁰ = −k·r⁰_j pointing
OUT of the box): the X-positive zone outside the slab —
dead; the candidates at the frozen face with the box wall
binding: absorbed into (II)-wide/empties; (ii) the
INVERTED orientation (σX⁰ = +k·w ≥ 0 INSIDE, w the box
wall form): the film = the frozen face; σX_t INCREASES
into the slab; the max of min sits at the MOVING face:
**THE SLIVER LAW: S⁺ = sup_piece(σX¹ + kc)** (the cone:
v_w ∈ [0, c], rate = σX¹ + kv_w, max at v_w = c). The
naive static-film reading (S = sup σX¹) is FALSE — the
wall's motion adds kc to the slope (the cone's
v-optimization load-bearing: D15's lesson, new instance).
The quiet branch: σX¹ ≡ −kc on the piece: the X-zero
locus σX_t = w − ct·(k-normalized) coincides with the
moving wall to ALL ORDERS: s ≡ 0 on the alive side (the
matched sliver — the (λ9) "s ≡ 0 if b₀ = h*" analog).
NOTE: the inverted orientation is NOT the addendum-25
WLOG case (σa = +1 there: A⁰ = c(x₁−2) with the positive
zone OUTSIDE); the inverted carrier REQUIRES the
coincident row (else s(0) > 0 — no zero-margin
configuration at all): the mixed carrier is exactly the
inverted-coincident structure.

## 6. The specimens (twice-hand tables; TS = (−1/2, −1/4,
0, 1/4, 1/2); the registered conventions: σA = sa·A_t,
σB = sb·B_t, rows r⁰ + t·r¹ ≥ 0, box [−2,2]³)

All row-riding specimens sit on the D15/D17 Z₀ geometry
(A = (1−t)x₃ − t, σa = −1, the piece {x₁ = 0, x₃ ≤ 0});
the mixed specimens on the facet geometry. Hand proof per
table: an explicit upper bound + an attainer.

**MD1 (same motion, the verbatim).** D15's σ + rows
(x₁−t ≥ 0) ∧ (2x₁−2t ≥ 0): the second row = 2× the
first: the region == D15's: TABLE (1/4, 1/16, 0, 1/16,
1/4) — the frozen D15 table verbatim; the laws (S, μ, C₀)
= (0, 0; 1, 1) verbatim.

**MD2 (the switch).** D15's σ + rows (x₁−t ≥ 0) ∧
(2x₁−3t ≥ 0): ρ = (1, 3/2): ρ⁺ = 3/2 (j′ binds up), ρ⁻ = 1
(j binds down). sum⁺ ≡ −1/2 (DIES up), sum⁻ ≡ 0 (QUIET
down, C₀⁻ = μ⁻ρ⁻ = 1: s⁻ = t²). TABLE (1/4, 1/16, 0,
−1/32, 1/8): up EXACT s⁺ = −t/2 + 3t²/2 (the bound: σB_t
= t−(1−t)x₁ decreasing in x₁, max at the binding wall
x₁ = 3t/2: t−(1−t)(3t/2); the attainer (3t/2, 0, −2)
with σA = 2−t ≥ the wall value); down = D15's t² (the
attainer (t, 0, −2); the j′-row slack at x₁ = t: −t > 0).
HONEST TS NOTE: the up side RECOVERS at the far grid (the
closed form crosses 0 at t = 1/3: −1/32 at t = 1/4 still
dying, +1/8 at t = 1/2) — the near-0 law is the slope
−1/2; the grid pins the exact values.

**MD3 (the tied pair).** D17's σ (B = x₁−t: σB_t = −x₁+t,
σB¹ = 1... sum = σB¹ + k·r¹-normalized: with the bottom row
ρ_j = 1: sum⁻ = 1 − 1 = 0 ✓ D17's law) + the tied pair
(x₁−t ≥ 0) ∧ (−x₁+t ≥ 0): the region = the moving plane
{x₁ = t} (the MD4-of-probe-45-style slab): σB_t ≡ 0 on
the region; min ≤ 0; the σA ≥ 0 zone (x₃ ≤ t/(1−t)) meets
the region at all grid t (t/(1−t) ≥ −2): TABLE (0, 0, 0,
0, 0) — D17 verbatim: the INERTNESS of the tied pair.

**MD4 (the crossed pair).** D15's σ + rows (x₁−t ≥ 0) ∧
(−x₁+2t ≥ 0): up: the sliver {t ≤ x₁ ≤ 2t} with the
X-zone {x₁ ≤ t/(1−t)} ⊆ {x₁ ≤ 2t} at the grid up t: the
top row slack in the zone: s⁺ = t² (D15 verbatim: the
bound σB ≤ t−(1−t)t; the attainer (t, 0, −2)); at t = 1/2
the zone's top EQUALS the row (t/(1−t) = 1 = 2t): the
honest TS-boundary tie, the value t² = 1/4 unchanged.
Down: {t ≤ x₁ ≤ 2t} with 2t < t: the region EMPTY: TABLE
(None, None, 0, 1/16, 1/4).

**MD5 (the inverted sliver).** A_t = (2−x₁) + t·0 (sa =
+1: σA = w := 2−x₁; the coincidence σA⁰ = −1·r⁰_j with
r⁰_j = x₁−2), B = x₃ (sb = +1), the coincident row
(x₁−2)+t ≥ 0 (c = 1: the wall x₁ = 2−t). Up: the slab
{2−t ≤ x₁ ≤ 2}: min ≤ σA = w ≤ t (the slab width); the
attainer (2−t, 0, 2): min(t, 2) = t: s⁺ = t EXACTLY —
THE SLIVER LAW: S⁺ = σX¹ + kc = 0 + 1 = 1 (the naive
static reading 0 FALSE). Down: x₁ ≥ 2−t > 2 vs the box:
the region EMPTY. TABLE (None, None, 0, 1/4, 1/2).

**MD6 (the matched sliver).** MD5 with A_t = (2−x₁−t)
(the jet σX¹ = −1 = −kc): σX_t = w − t: the X-zero locus
== the moving wall (the all-orders match): σX_t ≤ 0 on the
slab (w ≤ t), = 0 at the moving face; the attainer (2−t,
0, 0): min(0, 0) = 0: s⁺ = 0 (S⁺ = σX¹ + kc = 0 ✓). TABLE
(None, None, 0, 0, 0).

## 7. Honest scope

(i) The unit closes addendum 28's scope-(i) queue item at
dim Z₀ = 2: the multi-row (same-side/opposite-side) and
mixed (box-wall) tight-sets classified with the closed
per-side laws A′/B′, the inertness lemma, and the sliver
law. (ii) The FIRING-side interaction with opposite-side
rows (the slope-reduction when an opposite row cuts a
FIRST-order X-zone) does not arise at the row-riding
orientation (the monotone max at the bottom wall — §4);
at the INVERTED orientation the opposite structure is the
slab's own box wall (§5, covered). Any residual
mixed-orientation interference is queued with the dim ≤ 1
strata. (iii) The wall-multiplicity/firing-depth law
(addendum 29 (B)) is NOW STATABLE — the next unit: the
walk-depth machinery (probe-39/40 conventions) re-load +
the generic statement (two walls → depth 2; one
coincident wall → depth 1) + the machine faces. (iv) The
k ≥ 2 NODE interplay (gap (iv)) untouched; the (λ44)
absorption (the cutting rows) and this unit (the tight
rows) together cover the multi-row root picture at dim 2.
(v) All prior records stand; the cone law (addendum 27)
is the umbrella — A′/B′/inertness/sliver are its closed
forms at the stratum.

## 8. Passes (honest log)

PASS 1 (2026-11-19, this window): the tight-set structure
lemma; Theorems A′/B′ derived with the single-row
recoveries checked against the frozen D15/D17/D19 tables;
the inertness lemma found DURING the specimen design
(the first framing had the opposite-side rows
load-bearing — the monotonicity observation collapsed the
census: a design-stage simplification, honestly
recorded); the inverted-carrier sliver discovered with its
+kc law (the naive-reading refutation verified by the
cone); the six tables hand-derived (bounds + attainers).
The r¹ sign convention fumbled twice during the mixed-case
derivation (the registered r_j(t) = r⁰ + t·r¹ vs the
"x₁ ≥ 2 + r¹t" reading) — caught by direct wall
evaluation, process hygiene. PASS 2 (2026-11-19, same
window): the Fraction-arithmetic assist (the (λ40)
precedent): the FIRST assist run had THREE row-encoding
code bugs (the t·r¹ applied to all four form components
instead of the constant; the MD5/MD6 coincident row's r⁰
mis-signed; the MD4 top row's r¹ mis-signed) — the first
bug made the feasibility checks NON-DISCRIMINATING and
produced a SPURIOUS PASS (MD5 t=1/4 passing under garbage
constraints: caught because the parallel MD6 check failed
on the same code path); all three fixed, the corrected
assist 44/44 ALL PASS (every attainer + bound + law face
+ emptiness + closed form + the B′ recoveries).
Assist-code bugs are process hygiene (the hand derivation
was never wrong; nothing registered). The design-catch
tally stays TWENTY-TWO. Second hand: ONE launch per the
binding discipline; on silent completion the assist above
IS the main-agent fallback second hand.

## 9. Probe 46 (registration plan; static count pre-run)

File math/m007_sidefree_probe46.py; output …-output.txt;
TS 5-point; exact Fractions; the probe-38 engine
conventions RELOADED (the fam registry with rows =
(r⁰, r¹) pairs; det/solve/verts3; s_cand = VR-1 with the
None path for empty regions; s_k4 = the direct R⁴
enumeration, None on empty; the count-contract assert).
Parts and CHECK COUNT (recounted at code-write):

- P46-0: s(0) = 0 for MD1–MD6 (6) = 6
- P46-A: the six tables via s_cand at the 5 grid t
  (6 × 5, the None entries included) = 30
- P46-B: the dual implementation s_cand == s_k4 (6 × 5)
  = 30
- P46-C: the law/closed-form faces = 20:
  (i) MD1: the second row == 2× the first (arithmetic);
  the table == the frozen D15 registry (2);
  (ii) MD2: the ρ-normalization (1, 3/2); sum⁺ ≡ −1/2 at
  the piece points; sum⁻ ≡ 0; the up closed form
  −t/2+3t²/2 at both up t; the down t² at both down t (7);
  (iii) MD3: σB_t ≡ 0 on the region plane (sample points)
  (1);
  (iv) MD4: the crossed arithmetic (2t < t for t < 0);
  the X-zone containment t/(1−t) ≤ 2t at both up t
  (composite); the up closed form t² at both up t (4);
  (v) MD5: the sliver law S⁺ = σX¹ + kc = 1; the up
  closed form t at both up t; the down emptiness
  (2−t > 2) (4);
  (vi) MD6: the form identity σX_t == w−t; σX_t ≡ 0 on
  the moving wall (sample points) (2)
- P46-D: the census classifications = 4: MD2 same-side
  proportional ∧ the per-side binding composite (up:
  binding wall 3t/2 > t; down: t); MD3 tied
  (opposite-side, equal speeds); MD4 crossed (speeds
  (1, 2)); MD5/MD6 coincident (r⁰_j == −(the box wall
  form))
- P46-E: the cone-consistency faces = 4: the up/down
  bindrates at the film relint (MD2: −1/2 and 0; MD5: 1;
  MD6: 0) — the v-optimization at the cone edges

TOTAL: 94 checks.

PREDICTIONS (pre-registered, §6 verbatim). FAILURE
HANDLING: any FAIL → preserve verbatim
(-runN-FAILED/-runN-CRASH), diagnose, correct with a
dated (p46-k) note, re-run; never edit a prediction
silently.


## POST-RUN NOTE (p46-1, 2026-11-19)

RUN-1 (the only run): **94/94 ALL PASS**, 0.33 s, exit 0 —
FIRST-RUN CLEAN (no FAILs, no crash files, no
post-registration code edits). The static count in SS9
(94) == the code's count contract at run. The predictions
(SS6) UNCORRECTED — every table entry, law face, census
face, and cone bindrate as derived. The dual VR-1 == R^4
30/30 (the None == None empties included). The launch
ses_e0d9005bcffevPrH8vVTOeKuFM completed SILENTLY (the
eighteenth launch failure, the seventh consecutive
completed-empty; no retry — the 44/44 assist IS the
fallback second hand, per SS8). Records: M007 addendum
36; STATE finding 95; CRITIC-PROTOCOL unit 43; the cycles
bracket.
