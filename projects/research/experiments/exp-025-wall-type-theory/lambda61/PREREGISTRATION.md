# λ61 SECOND-HAND PRE-REGISTRATION (written BEFORE any machine run)

Auditor: the second hand ((λ61)). Target: exp-025 REGISTRATION.md, R-1's
closed-form wall law for family T3. This file is frozen before the scan;
the scan script is l61/scan.py (machinery imported VERBATIM).

Family T3 (as registered): skeleton [2,2,3,1], box [−2,2]², exact Fractions.
u₁ = x₁+x₂+δ₁, u₂ = 2x₁−x₂. Reader rows (1,−ν),(1,−ν),(0,1) biases 0,
output (1,−1,1) bias 0. Walls = δ₁ where struct_key changes. Scan δ₁ ∈
[−6,7], grid step 1/4, bisection depth 20 (the exp-022 instrument,
copied VERBATIM from exp-025 probe.py).

## ITEM 1 — INDEPENDENT HAND RE-DERIVATION

### L1 (u₁ extremal loci over the four faces) — CONFIRMED {−4,−3,+3,+4}

- box: max u₁ = 4+δ₁ at (2,2) → −4; min u₁ = −4+δ₁ at (−2,−2) → +4.
- u₂≥0 side {x₂ ≤ 2x₁}∩box: max = 4+δ₁ at (2,2) → −4 (coincident);
  min = −3+δ₁ at (−1,−2) → +3.  [(−2,−2) has u₂ = −2 < 0 → excluded.]
- u₂≤0 side {x₂ ≥ 2x₁}∩box: max = 3+δ₁ at (1,2) → −3; min = −4+δ₁ at
  (−2,−2) → +4 (coincident).
- u₂-line segment {x₂ = 2x₁, x₁ ∈ [−1,1]}: u₁ = 3x₁+δ₁ ∈ [−3+δ₁, 3+δ₁]
  → loci −3 and +3 (the boundary-segment deaths; compound with the
  parent deaths).
Parent-death attribution: (1,1) = {u₁≥0}∩{u₂≥0} dies at δ₁=−4; (0,0)
dies at +4; (1,0) dies at −3 (vertex (1,2)); (0,1) dies at +3 (vertex
(−1,−2)). AGREES with REGISTRATION.md R-1.

### L2 candidates (m₁ = u₁−νu₂ = (1−2ν)x₁+(1+ν)x₂+δ₁ on the (1,1)-parent) — CONFIRMED

−m₁ at the fixed vertices: (2,−2): 6ν; (−2,2): −6ν; (2,2): 2ν−4;
(−2,−2): 4−2ν; (1,2): −3; (−1,−2): +3. AGREES with R-1's list.
Form-gate CONFIRMED: reader forms are per-parent — the machinery's
transition() masks by s-bits (z = W·(s⊙u)), so only the (1,1)-parent
reads the δ₁-sensitive m₁; (0,0) reads ≡0; mixed parents read single
u's / −νu₂ (self-shadowed). 4−2ν and −6ν are never live-(1,1)-region
vertex crossings: (−2,−2) has u₂<0, (−2,2) has u₂<0 — both violate the
(1,1)-region's u₂≥0 constraint. AGREES with R-1.

### L2 visibility — MY DERIVATION DISAGREES WITH R-1 (refutation candidate)

I derive the (1,1)-region's exact vertex set as a function of δ₁ and the
strict sign flips of max m₁ (t₁=1 pocket) and min m₁ (t₁=0 pocket):

- δ₁ ∈ (−4,−3): triangle (2,2), u₁∩top (−δ₁−2,2), u₁∩right (2,−δ₁−2).
  m₁ at the moving vertices: ν(2δ₁+6) resp. −ν(6+δ₁); at (2,2):
  4−2ν+δ₁. NOTE: (1,2) is NOT in the region (u₁(1,2) = 3+δ₁ < 0).
- δ₁ ∈ (−3,0): (2,2), (1,2), u₁∩u₂ point (−δ₁/3,−2δ₁/3) (m₁ ≡ 0
  there), u₁∩right (2,−δ₁−2) with m₁ = −ν(6+δ₁).
- δ₁ ∈ (0,3): adds corner (2,−2) (m₁ = δ₁−6ν) and u₁∩bottom
  (2−δ₁,−2) with m₁ = u₁−νu₂ = −ν(6−2δ₁) = 2ν(δ₁−3).
- δ₁ ≥ 3: region = {x₂ ≤ 2x₁}∩box, vertices (−1,−2),(1,2),(2,2),(2,−2).

MAX-side (pocket birth) loci:
- 0 < ν < 1/2: max m₁ = 4−2ν+δ₁ governs on (−4,−3) (moving-vertex
  values ν(2δ₁+6), −ν(6+δ₁) are both < 0 there); the max crosses 0
  STRICTLY at δ₁ = 2ν−4 ∈ (−4,−3) — the (1,2) vertex is NOT in the
  region there (u₁(1,2) = 3+δ₁ = 2ν−1 < 0), so NO persistence is
  possible: **2ν−4 is VISIBLE for 0 < ν < 1/2** — a wall locus OUTSIDE
  L1. R-1 claims it shadowed "for ν < 1/2" — REFUTATION CANDIDATE.
- ν ≥ 1/2: the birth is at δ₁ = −3 (below −3 max = 1−2ν < 0 at δ₁=−3⁻;
  above, (1,2) carries m₁ = 3+δ₁ > 0). The 2ν−4 crossing (> −3) is
  shadowed by the (1,2)-pocket (persistence — R-1's reason is right but
  its inequality is backwards: persistence holds for ν > 1/2, when
  (1,2) is actually in the region).
- ν ≤ 0: max > 0 whenever the region is alive → no locus (2ν−4 ≤ −4).

MIN-side (pocket death) loci:
- 0 < ν < 1/2: min m₁ < 0 throughout δ₁ ∈ (−3,3) via the MOVING
  vertices (−ν(6+δ₁) on (−3,0); 2ν(δ₁−3) on (0,3)); at δ₁ = 6ν the
  corner value δ₁−6ν crosses 0 but the moving vertex keeps min < 0 →
  **6ν is SHADOWED for 0 < ν < 1/2** (R-1 claims it visible for all
  ν > 0 — REFUTATION CANDIDATE). The true min-death is at δ₁ = +3
  (below: 2ν(δ₁−3) < 0; above: min = min(δ₁−3, δ₁−6ν) = δ₁−3 > 0),
  coinciding with L1.
- ν ≥ 1/2: min = δ₁−6ν governs; death at δ₁ = 6ν (visible iff in scan
  range; = +3 at ν = 1/2, coinciding with L1). NO flip at +3.
- ν ≤ 0: min = 0 on (−3,3) (the u₁∩u₂ moving vertex), > 0 elsewhere →
  never < 0 → no locus.

**The +3 mirror component (asked by the remit): it exists for
0 < ν ≤ 1/2 ONLY** (min-pocket death at +3, coinciding with L1 so no
set-level effect); it does NOT exist for ν > 1/2. R-1's "−3/+3 at
ν ≥ 1/2" has the +3 inequality backwards; the first hand's own frozen
run-2 L2 sets (ν=1: {−3,6}; ν=3/2, 2: {−3}) already show no +3.

MY CORRECTED LAW: WALLS(ν) = L1 ∪ {max(−3, 2ν−4) if ν > 0} ∪
{max(3, 6ν) if ν > 0}, the second entry visible as a separate wall only
when it exceeds 3 (i.e. ν > 1/2) and lies in [−6,7]; the first only
when < −3 (i.e. ν < 1/2). Symmetric mirror structure.

## ITEM 2 — PRE-REGISTERED PREDICTED WALL SETS (δ₁ scan [−6,7])

| ν | R-1-literal prediction | MY prediction |
|---|---|---|
| −1/4 | {−4,−3,3,4} | {−4,−3,3,4} |
| 1/4 | {−4,−3,3,4, 3/2} (6ν=3/2) | {−4,−3,3,4, −7/2} |
| 1/3 (extra) | {−4,−3,3,4, 2} (6ν=2) | {−4,−3,3,4, −10/3} |
| 3/4 | {−4,−3,3,4, 9/2} | {−4,−3,3,4, 9/2} |
| 5/4 | {−4,−3,3,4} (6ν=15/2 out) | {−4,−3,3,4} |
| 5/2 | {−4,−3,3,4} (6ν=15 out) | {−4,−3,3,4} |
| −5/2 | {−4,−3,3,4} | {−4,−3,3,4} |

Decision rule: the measured bracket set (with the registered on-wall
paired-event semantics — a locus exactly on the 1/4-grid may carry two
brackets) must equal the predicted locus set. Verdict per ν: which
prediction (R-1-literal vs mine) the measurement matches. A match with
MINE and not R-1 at ν ∈ {1/4, 1/3} = REFUTATION of R-1's visibility
closed form. A match with R-1 and not MINE = my honest prediction
failure, to be recorded. Both matching = the interval was fine all
along. Additionally: on-wall key checks at ±1/100 around every
predicted locus and every R-1-only locus (3/2 at ν=1/4; 2 at ν=1/3).

## ITEM 3 — R-3 TERMINAL AUDIT (pre-registered expectations)

From the machinery construction (exp-007 transition: z = W·(s⊙u), term
= Σ_{i:tᵢ=1} outᵢ zᵢ as an x-space affine form), on δ₁=0, reader
(1,−ν₁),(1,−ν₂),(0,1), out (1,−1,1):
- p11(1,1,1) = (ν₂−ν₁+1)u₂; p11(0,1,1) = −u₁+(ν₂+1)u₂;
  p11(1,0,1) = u₁+(1−ν₁)u₂; p11(0,0,1) = u₂ — all four CONFIRMED by
  hand; to be checked against structure()'s terms at samples.
- p01 (s=(0,1)): z₁ = −ν₁u₂, z₂ = −ν₂u₂, z₃ = u₂. Sign-forced single
  joint per (ν₁,ν₂) quadrant: (+,−) → t=(0,1,1), terminal (ν₂+1)u₂ ✓;
  (−,+) → t=(1,0,1), terminal (1−ν₁)u₂; (−,−) → t=(1,1,1), terminal
  (ν₂−ν₁+1)u₂; (+,+) → t=(0,0,1), terminal u₂. R-3's p01(+,−) formula
  CONFIRMED by hand; machine check at (1,−1/2) [expect the (0,1,1)
  terminal = (1/2)u₂], (−1/2,1/2) [expect (1−ν₁)u₂ = (3/2)u₂ at
  t=(1,0,1)], (−3/2,−1/2) [expect (ν₂−ν₁+1)u₂ = u₂ at t=(1,1,1)],
  plus (3/2,1/2) [on law-(b): p11(1,1,1) terminal ≡ 0] and (1/2,1/2)
  [dupe: p11(1,1,1) and (0,0,1) both = u₂].

## ITEMS 4–5

Claim-text audit vs frozen outputs (counts 23/23, 15/18, 4/8, 8/8,
0/15, 15/15; per-locus bracket counts; census sets; attributions) —
done by reading, recorded in the report. Verdict per the remit, from
the machine evidence only.
