# H032 — the predict+exact-residual description-length law (the bake-off's judging law)

Promoted 2026-11-22 from WP-T (audits/wp-theory-desclen/; skeleton frozen at
5f50e64, machine corroboration a57c22b, report 0d4ef9d), adjudicated ACCEPT
by the orchestrator after a from-scratch lemma-by-lemma proof audit (every
toolkit lemma T1–T7/C1–C2, Theorem A, Theorem B1–B4, Corollaries 1–3 and A″,
the L1–L3 lose clauses, and every §7 hand number re-derived by pencil; one
dated prose correction to T1's proof — see the record). User-mandated theory
thread (USER-DIRECTIVE-2026-11-22-broad-pivot.md §2: "even one provable
statement would be a headline result").

## The scoped claim

**The assembled, fully-priced, two-route description-length law for the
predict-what-you-can + encode-the-rest-exactly programme on integer grids —
NOT the bare manifold⇒d-scaled-code intuition (classical; see nearest
works).** What is claimed and proved from first principles:

1. **Theorem A (exact cost, assumption-free, per-instance).** If quantized
   w ∈ ℤ^n (grid N = 2W̄+1 per coordinate) lies within certified grid radius
   ρ of a predictor ĝ the decoder computes from a C(G)-bit field, then w is
   described EXACTLY in L_pred = C(G) + ⌈log₂N⌉ + n·⌈log₂(2ρ+1)⌉ bits
   (per-coordinate) or C(G) + ⌈log₂N⌉ + ⌈n·log₂(2ρ+1)⌉ bits (enumerative),
   every field optimal among fixed-length exact fields; the G-field prices
   ANY deterministic map at full description cost (the anti-smuggling
   clause — a transmitted copy of w at ρ=0 scores exactly the raw cost and
   records NO win).
2. **Theorem B (the baselines).** Raw enumerative ⌈n·log₂N⌉; per-coordinate
   Shannon under the shared marginal (Kraft/T5, within n bits of entropy);
   the mandated baseline L_base = min of the two — the honest strongest.
   B4: every prefix code (hence every fixed-length scheme) of raw nets pays
   ≥ H(W) ≥ n·H_marg... (T6/T7) in expectation.
3. **Corollary 2 (the headline).** PRED beats EVERY prefix code — the optimal
   entropy coder included — in expectation whenever
   C(G)/K + ⌈log₂N⌉ + ⌈n·log₂(2ρ₀+1)⌉ < H(W), margin Δ exact; and both
   lose clauses hold exactly: L1 radius cliff (ρ₀ = W̄ ⇒ structurally worse
   than raw at EVERY corpus size; break-even ρ_be ≈ (2^{H_marg}−1)/2), L2
   dimension break-even (per-net d-parameter predictors win iff
   d·⌈log₂M⌉ + C_map + side < the radius gain; d_be exact), L3 amortization
   threshold (shared templates win only above
   K* = C(G)/(per-net gain − per-net side)). Corollary 1 is the bake-off's
   per-net inequality, both sides exact integers; A″ prices the hybrid row
   (predict + entropy-coded residuals: the RESIDUAL ENTROPY, not the range,
   must beat the raw entropy net of model cost).

Hand numbers (§7, all pencil-verified at the audit): n=8, W̄=7 ⇒ baseline 32
bits; template+ρ=1 over K=3 nets wins 83 vs 96 (K*=3); radius cliff at ρ=5;
1-bit margins either side of the d·b=15 break-even.

## Nearest works (≥3, per rule 27; deltas exact)

1. **Kolmogorov–Tikhomirov, ε-entropy of metric spaces (1959; classical,
   verified at scan level via WP-N).** Owns: covering-number code lengths on
   low-dimensional sets — the BARE "manifold ⇒ d-scaled description" law.
   Delta: no two-route comparison, no side-field pricing, no exact-residual
   field, no win/lose conditions in predictor terms.
2. **GRDP — Wu, Chen, Tao, He, Yang, Zhang, arXiv:2610.39024 (28 Oct 2026;
   abstract verified first-hand at promotion).** Owns: the asymptotic
   generative rate-distortion-perception function on compact Riemannian
   manifolds, geodesic distortion radius, intrinsic-dimension and curvature
   roles, EXACT for homogeneous manifolds (spheres: +d bits/symbol halves
   the radius). Delta: operational RD is stochastic+asymptotic with a
   distortion constraint — no exact per-instance two-part description, no
   residual/exactness axis, no predictor-cost ledger, no bytes-on-grid
   accounting.
3. **Mentzer et al., CVPR 2020 (lossy-base + exact residual = lossless, in
   images; verified at scan level via WP-N).** Owns: the lossy-prediction +
   exactly-coded-residual pattern as a CODEC for natural signals. Delta:
   the anchor is a sibling signal, never a learned weight predictor; no
   description-length law, no certified-error coupling, no win/lose
   theorem.
4. **Two-part codes / MDL (textbook; the interpretation flagged unproved in
   the record's scope item 6).** The predict route reads as a two-part
   code realizing H(θ) + H(W|θ); H032's delta: exact integer-grid constants,
   the cheat-proof side-field ledger (the H031 lesson), both-way clauses,
   and the bake-off mapping.
5. **Koike-Akino, arXiv:2611.07233 (mandatory citation in this space;
   verified first-hand at the P-M2 adjudication).** Exactness-as-currency
   for weight codecs over function-equivalence classes. Delta: no
   description-length statement, no predictor+residual decomposition.

## What it changes

- The bake-off grid's judging law: every predictor family's row is
  Corollary 1 evaluated per net (both sides exact integers); wins are
  meaningful only net of C(G), the ρ-field, and the amortization regime.
- The predictor lanes' mandatory ledger discipline (already binding in
  WP-P1/P2/P3 prompts): predictor self-costs priced, K-amortization
  declared, no field free by silence.
- The honest kill condition's exact form: if ALL families fail Corollary 1
  on the trained corpus, the recorded finding is "no family achieves
  (C(G), ρ) inside the L1/L2/L3 win regions at this scale" — publishable
  with the law as the yardstick.

## Honest scope (unchanged from the record's §9)

No empirical corpus claim (the bake-off supplies numbers), no predictor
existence claim, no function-level error claim (weight-space only; the
certified-error connection is stated, not quantified), no compute claim, no
machinery-novelty claim, expectation-mode assumes a weight distribution
(per-instance Corollary 1 is assumption-free).
