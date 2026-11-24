# exp-009 — The w-family: non-necessity specimens and the corner-clipping
# threshold (weakest-condition probe for C1″-deep-cond)

Status: **PRE-REGISTERED (2026-11-16), not yet run.** Every prediction
below was hand-derived BEFORE any mechanical run. The design generalizes
the exp-007 Part B family from u₁ = x₁+δ to **u₁ = w·x₁ + δ** (w ≠ 0
rational, any sign).

The family N(w, δ) = [2,2,3,1]:
  L1: A₁ = [[w,0],[0,1]], b₁ = (δ, 0)
  L2: A₂ = [[1,−1],[1,−1],[0,1]], b₂ = (0,0,0)   (first two rows DUPLICATE)
  out: W = (1,−1,1), C = 0

## Hand derivations (recorded before the run)

1. **Function (global, any w ≠ 0, any δ):** f = σ(u₁−u₂) − σ(u₁−u₂)
   + σ(σ(x₂)) = σ(σ(x₂)) = σ(x₂) (dupe cancellation is independent
   of u₁'s form; σ(t) = t for t ≥ 0). So the whole family is ONE
   fiber: f ≡ σ(x₂).

2. **Conditions violated (all members):** BBM P.a (hidden widths
   2,3 increase toward the output; M¹ is 3×2, rank ≤ 2 < 3), BBM P.c
   (the u₁-kink is swallowed by the duplicate level-2 pair — never
   propagates to the output), GM cancellation-freeness (duplicate
   rows are a cancellation). The ENTIRE family lies outside the
   identifiable strata of Corollaries 4.7/4.8.

3. **Level-1 patterns:** hyperplane H₁ = {wx₁+δ = 0} = {x₁ = −δ/w}.
   - δ = 0: H₁ = {x₁ = 0} for EVERY w ≠ 0 (sign of w irrelevant to
     the hyperplane as a set): **4 feasible patterns** (all four
     quadrants).
   - δ = 5: H₁ = {x₁ = −5/w}: for w ∈ {1, 2, −1, 3/2}: |−5/w| = 5/w
     or 5/|w| ∈ {5, 5/2, 5, 10/3} — all > 2: hyperplane box-external,
     bit s₁₁ FORCED (u₁ = wx₁+5 > 0 on B for w ∈ {1,2,3/2}; for
     w = −1: −x₁+5 ∈ [3,7] > 0 also forced): **2 feasible patterns**.

4. **Level-2 masked forms** at pattern s₁ = (s₁₁, s₁₂), δ-general:
   row (1,−1): (s₁₁·w, −s₁₂); row 3: (0, s₁₂); masked bias:
   A₂·diag(s₁)·(δ,0) = (s₁₁δ, s₁₁δ, 0). States: one per feasible
   pattern (dupe rows identical). So: δ=0 members: **4 states**;
   δ=5 members: **2 states** — state KEYS differ across w (the
   (s₁₁·w, −s₁₂)-rows) but cardinalities are w-invariant.

5. **Full-dim path structure (the load-bearing derivation).** At each
   pattern, unit 3's masked form is (0, s₁₂); unit 1's is
   (s₁₁w, −s₁₂)@(s₁₁δ).
   - δ = 0, pattern (1,1) (region {x₁ ≥ 0, x₂ ≥ 0} ∩ B for w > 0;
     {x₁ ≤ 0, x₂ ≥ 0} ∩ B for w < 0): unit 1's joint
     {s₁₁w·x₁ − x₂ ≥ 0} CUTS the region into two full-dim cells for
     every w ≠ 0 (w > 0: {wx₁ ≥ x₂} cuts the first quadrant; w < 0:
     {−wx₁ ≥ x₂}... unit-1 form (−1,−1) for w = −1: {−x₁−x₂ ≥ 0}
     cuts {x₁ ≤ 0, x₂ ≥ 0} ∩ B); unit 3: {x₂ ≥ 0} FORCED (t₃ = 1,
     degenerate). → **2 full-dim paths** (t = (0,0,1), (1,1,1)).
   - δ = 0, pattern (0,1): unit 1: (0,−1): {−x₂ ≥ 0} within
     {x₂ ≥ 0}: forced 0; unit 3: (0,1): forced 1. → **1 path**.
   - δ = 0, pattern (1,0): unit 1: (s₁₁w, 0): forced 1; unit 3:
     (0,0): zero form, t₃ FREE. → **2 paths**.
   - δ = 0, pattern (0,0): all masked forms zero; all three bits
     free. → **8 paths** (region {x₁ < 0, x₂ < 0} ∩ B full-dim).
   **Total δ=0: 13 full-dim paths for EVERY w ≠ 0** (2+1+2+8),
   matching exp-007's NB (w=1) ✓. Terminal maps on full-dim paths:
   W·diag(t)·σ₂ with t₁ = t₂ required for full-dim (dupe rows have
   identical masked forms ⇒ t₁ ≠ t₂ gives the DEGENERATE kink line
   {m = 0} ∩ parent — nonempty but never full-dim; these degenerate
   t₁ ≠ t₂ paths are exactly the junk source in the naive terminal
   sets, matching exp-007's recorded "degenerate-path junk"):
   (t₁−t₂)·row₁ + t₃·row₃ = t₃·(0, s₁₂): maps ∈ {0-map, x₂-map}
   = the fingerprint of σ(x₂), for every w.
   - δ = 5, pattern (1,1) (region {x₂ ≥ 0} ∩ B): unit 1's joint
     {w·x₁ − x₂ + 5 ≥ 0} (masked form (w,−1)@5): min over the
     region at (x₁,x₂) = (−sign(w)·2, 2): value 2|w|·... for w > 0:
     min = −2w−2+5 = 3−2w: < 0 ⟺ **w > 3/2** (the corner triangle
     {x₂ > wx₁+5} near (−2,2) is full-dim); for w < 0: min =
     2w−2+5 = 3+2w... wait w<0: evaluate at x₁ = +2: 2w−2+5 = 3+2w
     < 0 ⟺ w < −3/2. At |w| < 3/2: forced (no cut); at |w| = 3/2:
     the hyperplane TOUCHES the corner point (−2,2) resp. (2,2) —
     degenerate touch, no full-dim cut. So: **(1,1) contributes
     2 paths iff |w| > 3/2, else 1 path.**
   - δ = 5, pattern (1,0) (region {x₂ < 0} ∩ B): unit 1: (w,0)@5:
     {wx₁+5 ≥ 0}: forced for all |w| ≤ 5/2 (at w=±3/2: min |3+... |
     = 5−3 = 2 > 0 ✓); unit 3: zero form, free. → **2 paths**.
   **Total δ=5: 3 paths for |w| ≤ 3/2; 4 paths for |w| > 3/2.**
   exp-007's NB5 = N(1,5): 3 paths (recorded ✓). N(2,5): 4 paths.
   N(−1,5): 3 paths. N(3/2, 5): 3 paths (with a degenerate
   corner-touch at (−2,2), not full-dim).

6. **Naive terminal sets (junk):** the naive DADD keeps every path
   whose region is nonempty, including DEGENERATE ones (bit-0
   constraints are closed: {m ≤ 0}); the infeasible t₁ ≠ t₂ paths of
   the dupe rows become the kink LINE {m = 0} ∩ parent — nonempty
   whenever that line meets the parent region ∩ B. Junk maps:
   (t₁−t₂)·(s₁₁w, −s₁₂) + t₃·(0, s₁₂) with bias (t₁−t₂)·s₁₁δ.
   - δ=0: junk maps scale with w (e.g. (±w, ∓1+t₃)-family at
     (1,1)) and sign-flip with w < 0; the junk line {wx₁−x₂ = 0}
     always meets B; cardinality 9 for each (matching NB's 9).
   - δ=5: the junk line {wx₁−x₂+5 = 0} ∩ {x₂ ≥ 0} ∩ B is nonempty
     iff |w| ≥ 3/2 (x₂ = wx₁+5 ≤ 2 needs x₁ ≤ −3/w within
     [−2,2]); at |w| = 3/2 it is the single point (−2,2); for
     |w| < 3/2 it misses B entirely (exp-007's NB5 = 2 naive
     states, recorded ✓). Junk biases ±5. Predicted naive sizes:
     N(1,5): 2; N(−1,5): 2; N(2,5): 6 (maps (±2, ∓1+t₃)@±5);
     N(3/2,5): 6 (point-junk, maps (±3/2, ·)@±5).
   Fingerprints (full-dim only) = {0-map, x₂-map} for EVERY member.

## Predictions

- **P-A1** Function: f = σ(x₂) for ALL members (pairwise
  func_equal, n=500 exact) — TRUE.
- **P-A2** Patterns: 4 for each δ=0 member; 2 for each δ=5 member.
- **P-A3** Level-2 states: 4 (δ=0) resp. 2 (δ=5), all
  full-dim-reachable, for every w.
- **P-A4** QDADD correspondence among δ=0 members (w ∈ {1, 2, −1}):
  full-dim path counts all 13; per-index dims identical
  ((s₁,t) ↦ same dim for all three); full-dim terminal sets equal
  (= the fingerprint). ⟹ isomorphic QDADDs (index-wise pattern
  bijection; joint grading (2,1,2,8) per pattern).
- **P-A5** Naive terminal sets: δ=0 members: 9 states each, but the
  junk MAPS differ across w (w-scaled; sign-flavored for w = −1);
  junk biases 0. Fingerprints ALL equal {0, x₂}. δ=5 naive sizes:
  2 / 6 / 2 / 6 for w = 1 / 2 / −1 / 3/2 (the junk-line threshold
  |w| ≥ 3/2; NB5's recorded size-2 reproduced at w = 1 and w = −1).
- **P-A6 NON-NECESSITY:** the δ=0 members correspond DESPITE all
  violating BBM P.a/P.c and GM cancellation-freeness. The
  conditions of Cor 4.7/4.8 are **sufficient, load-bearing (Ex 4.5),
  but NOT NECESSARY**. The non-generic stratum is heterogeneous:
  correspondence fails for N(1,0) vs N(1,5) (Ex 4.5) but holds for
  N(1,0) vs N(2,0)/N(−1,0).
- **P-B1 Robustness of the refutation:** N(2,5) vs N(1,0): 2 vs 4
  states → NOT isomorphic. The Ex 4.5 failure is robust under the
  weight change.
- **P-B2 The corner-clipping threshold (new sub-phenomenon):**
  N(2,5) has **4** full-dim paths; NB5 = N(1,5) and N(−1,5) have
  **3**; N(3/2, 5) has **3** (degenerate corner-touch at (−2,2),
  no full-dim cut). ⟹ N(2,5) ≇ N(1,5): a THIRD QDADD class inside
  the single fiber of σ(x₂). Quantitative law: the level-2 joint
  {wx₁−x₂+5 ≥ 0} clips {x₂ ≥ 0} ∩ B iff |w| > 3/2.
- **P-B3 Mechanism lesson:** the operative box-geometry for the
  QDADD lives at the JOINT (masked-form hyperplane) level, not the
  raw-unit level: N(2,5)'s level-1 kink hyperplane {x₁ = −5/2} is
  box-external, yet its level-2 masked joint {2x₁−x₂+5 = 0} CLIPS
  B. Any "regime-preservation" condition must be formulated per
  masked form (per state), not per parameterization unit.

## Falsification criteria

- Any δ=0 member failing P-A4 (path-count or per-index dim
  mismatch) breaks the index-wise correspondence derivation —
  re-derive before any claim.
- P-B2 failing (e.g. N(2,5) showing 3 paths) means the corner-triple
  analysis is wrong: recheck the masked form (w,−1)@5 and the
  region {x₂ ≥ 0} ∩ B.
- The threshold instance N(3/2, 5) must show NO full-dim cut (3
  paths); a full-dim cut there falsifies the |w| > 3/2 law.

## Cost

Seven [2,2,3,1] nets, ≤ 32 paths each, exact arithmetic, seconds.
