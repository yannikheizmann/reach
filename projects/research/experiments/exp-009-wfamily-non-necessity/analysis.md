# exp-009 — Analysis (run 2026-11-16, exact rational arithmetic)

Verdicts against the pre-registered predictions in README.md.

## Part A — the δ=0 w-family: non-necessity CONFIRMED (7/7 core
## predictions; one naive-detail prediction missed, see P-A5)

- **P-A1** Function: all 21 pairwise checks TRUE (n=500 exact) —
  every member computes σ(x₂), one fiber.
- **P-A2/P-A3** Patterns 4/4/4 (δ=0) and 2/2/2/2 (δ=5); level-2
  states 4/4/4 resp. 2/2/2/2, ALL full-dim-reachable — CONFIRMED.
- **P-A4** The δ=0 members (w = 1, 2, −1) have IDENTICAL full-dim
  path INDEX sets (13 = 13 = 13; joint grading per pattern
  (2,1,2,8)) — CONFIRMED. The QDADDs correspond index-wise.
- **P-A6 NON-NECESSITY (the headline):** the δ=0 members correspond
  DESPITE every member violating BBM P.a (widening widths), P.c
  (the u₁-kink is swallowed by the duplicate level-2 rows) and GM
  cancellation-freeness. The conditions of Corollaries 4.7/4.8 are
  **sufficient and load-bearing (Example 4.5) but NOT NECESSARY**.
  The non-generic stratum is HETEROGENEOUS: correspondence fails
  for N(1,0) vs N(1,5) (Example 4.5) but holds for
  N(1,0) vs N(2,0)/N(−1,0) — all inside the same fiber of σ(x₂).
- **P-A5** Junk: the δ=0 naive sets have 9 states each with
  w-dependent junk maps (w-scaled; sign-flavored at w = −1) —
  CONFIRMED. Fingerprints all equal {0-map, x₂-map} and match the
  shallow reference — CONFIRMED (after fixing a malformed reference
  net in the first run, see Implementation notes).
  **MISS (recorded honestly):** the δ=5 naive-size prediction
  (2/6/2/6) was WRONG; actual sizes are **2/4/2/4**. My error: I
  counted the t₃ = 0 junk variants, but those are empty — the junk
  line {wx₁−x₂+5 = 0} meets {x₂ = 0} at x₁ = −5/w, which lies
  outside B for every |w| < 5/2, so only the t₃ = 1 variants
  contribute (2 junk states, not 4). The machinery was right; the
  qualitative threshold claim (naive size jumps exactly at
  |w| ≥ 3/2, from 2 to 4) is CONFIRMED with the corrected jump.

## Part B — the refutation is robust; the corner-clipping threshold
## is EXACT; the operative geometry is JOINT-level

- **P-B1** N(2,5) vs N(1,0): 2 vs 4 level-2 states — NOT
  isomorphic. The Example 4.5 failure is robust under the weight
  change (not an artifact of w = 1). CONFIRMED.
- **P-B2** Full-dim path counts at δ=5: **3 / 4 / 3 / 3** for
  w = 1 / 2 / −1 / 3/2 — EXACTLY as predicted. The quantitative
  law: the level-2 joint {wx₁−x₂+5 ≥ 0} clips {x₂ ≥ 0} ∩ B iff
  **|w| > 3/2** (at |w| = 3/2 the hyperplane touches the corner
  point (−2,2): degenerate, no full-dim cut; N(3/2,5) has 3 paths).
  N(2,5) ≇ N(1,5): a THIRD QDADD isomorphism class inside the
  single fiber of σ(x₂): the 4-state class {N(w,0): w ≠ 0}, the
  3-path 2-state class {N(1,5), N(−1,5), N(3/2,5)}, and the
  4-path 2-state class {N(2,5)} — one function, one fingerprint,
  ≥ 3 QDADD classes. CONFIRMED.
- **P-B3** The mechanism lesson: N(2,5)'s level-1 kink hyperplane
  {x₁ = −5/2} is box-EXTERNAL and its bit is forced — yet its
  level-2 masked joint {2x₁−x₂+5 = 0} CLIPS B (full-dim corner
  triangle {x₂ > 2x₁+5} near (−2,2), mechanically witnessed by the
  full-dim path (s₁=(1,1), t=(0,0,1))). N(1,5) — same level-1
  regime, same forced bit — has no such path. Hence the operative
  box-geometry for the QDADD lives at the **JOINT (masked-form
  hyperplane) level, not the raw-unit level**: any
  "regime-preservation" condition must be formulated per masked
  form (per state), not per parameterization unit. CONFIRMED.

## Implementation notes (honest)

- The README's original hand derivation said the dupe-row paths
  with t₁ ≠ t₂ are "EMPTY, not merely degenerate" — a direct probe
  of build_dadd_full BEFORE the run showed they are DEGENERATE
  (bit-0 constraints are closed {m ≤ 0}, so t₁ ≠ t₂ gives the kink
  LINE {m = 0} ∩ parent, nonempty). The README was corrected before
  the run; exp-007's recorded "degenerate-path junk" was right all
  along.
- The first run's reference-fingerprint comparison returned FALSE
  while all seven member fingerprints were visibly identical: the
  shallow reference net was malformed (one layer passed to a
  [2,1,1] net that needs two). Fixed to exp-007's exact
  construction; re-run: TRUE. No other result was affected.

## Consequences for the programme

1. **M003 Remark 4.9 sharpened:** the BBM-P/GM conditions are
   sufficient + load-bearing + **NOT necessary**. The frontier
   question is reformulated: characterize the pairs OUTSIDE the
   identifiable strata that still correspond (the δ=0 w-family is
   the first such specimen class), i.e. find the joint-level
   condition that separates {N(1,0) vs N(2,0)} (correspond) from
   {N(1,0) vs N(1,5)} (fail) and {N(1,5) vs N(2,5)} (fail).
2. **Unit-level regime-preservation is refuted as the right
   condition**: N(1,5) and N(2,5) have IDENTICAL unit-level
   box-regimes (same forced bit, same box-external hyperplane
   position class) yet non-isomorphic QDADDs. The condition must
   track masked-form hyperplanes (state-level), which are
   parameterization-internal objects — reinforcing the two-level
   semantics: intermediate structure is a trace of the
   parameterization's computation, and its invariance classes are
   governed by the masked-joint geometry.
3. The fiber-of-one-function at depth is rich: ≥ 3 QDADD classes
   in a 2-parameter family with a SHARP |w| = 3/2 boundary —
   toy-scale evidence that the deep QDADD refines the function in a
   computable, quantitative way (a potential interpretability
   asset, not just an obstruction).

## Cost

Seven [2,2,3,1] nets, ≤ 32 paths each, 21 function checks, exact
arithmetic; seconds. results/results.json.
