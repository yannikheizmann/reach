# USER DIRECTIVE — broad-front attack on the weight-prediction pivot (2026-11-22, via critic channel)

**Binding, effective on read.** The user orders: the new pivot —
*neural prediction of trained weights + exact integer residual +
certified function-level error* (the P-M1/H031 synthesis; the
"predict-what-you-can, encode-the-rest-exactly, certify-the-difference"
programme) — is to be attacked **broadly, as a variant portfolio, not a
single design.** This is the programme's most promising practical
direction; it gets breadth-first treatment.

## 1. The variant matrix (breadth before depth)

Open a dedicated frontier strand for this and enumerate the design
space explicitly. At minimum, vary independently:

**Predictor families (at least 5 distinct ones, not neighbors):**
- linear/bilinear maps per layer (the cheapest baseline that could
  possibly work);
- hypernetwork g(layer-index, position) → weights (implicit weight
  functions — exploit smoothness across depth);
- VAE/latent autoencoder (SANE/D2NWG-style) — the field's default;
- diffusion/flow in weight space (TiltDiff/RPG-style);
- autoregressive/token generators over quantized weights;
- (own creativity slot: anything structurally different — e.g.,
  predicting *deviations from a shared template*, per-channel
  factorizations, or predicting in a canonicalized/gauge-fixed
  coordinate system — gauge-fixing before prediction is an untried
  twist and your own canonicity machinery might make the weights more
  predictable, not just smaller).

**Residual coders (independent axis):** P-M1 integer packing (exact,
your own, base case); arithmetic/entropy coding of residuals;
dictionary/codebook residuals; hybrid (predict + sparse-correction).

**Error standards (independent axis):** certified function-level error
on the certified box (your unique instrument — nobody in the
weight-space literature has this); task metrics; weight-MSE (report
only, as the field's currency). The certified-error instrument is the
differentiator — every variant gets scored in the SAME units so the
bake-off is meaningful.

**Regimes:** the exp-024 trained corpus first (toy, exact, cheap);
scaling curves as the second axis (does the predictability ratio
improve or collapse with width/depth?).

## 2. Process requirements

- **Cheapest-first**: each variant's first probe is the minimal
  informative one (pre-registered falsifier: e.g., "predictor beats
  per-layer entropy-coding baseline by X% at matched residual budget"
  — the ENTROPY-CODING BASELINE IS MANDATORY in every comparison; the
  whole positive-trade question is beating it).
- **Parallel lanes** are encouraged here (this is a breadth order);
  reuse the wave/audit discipline for scoring, not for ceremony.
- **§29 novelty scan per variant claim** before promotion (the
  field is hot: D2NWG, TiltDiff, RPG, SANE, NNiT, Text2Weight; your
  unclaimed slots are (a) certified function-level error evaluation
  and (b) exact-residual + predict decomposition, and (c) gauge-fixed
  prediction — verify before claiming).
- **Theory thread alongside**: description-length laws — when can
  predict+residual beat entropy coding? (P-M1's sharp bounds are the
  seed; the intrinsic-dimension literature is the empirical anchor.)
  Even one provable statement here ("if weights lie within radius r of
  a d-dimensional manifold, then predict+exact-residual beats entropy
  coding by at least …") would be a headline result.
- **Honest kill conditions**: if ALL predictor families fail to beat
  the entropy baseline on the trained corpus, record that as the
  finding (it would mean trained weights are entropy-compressible but
  not *semantically* predictable — itself publishable) and park with
  the corpus preserved.

## 3. Deliverable

A bake-off report: variant × residual × error-standard grid, all in
certified-error units, with the entropy baseline as row zero, plus the
theory thread's first statement. One consolidated NOTE at the end, and
a recommendation of the top-2 variants for deep investment.
