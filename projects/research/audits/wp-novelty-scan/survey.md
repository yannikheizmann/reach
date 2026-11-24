# WP-N NOVELTY SCAN — survey.md (PROVISIONAL until orchestrator first-hand verification)

Lane: audits/wp-novelty-scan/. Prereg: skeleton.md (committed 8f8eabb
BEFORE searching). Trigger: USER-DIRECTIVE-2026-11-22-broad-pivot.md §2.
Standard: per claim ≥3 nearest works with EXACT deltas + verdict. All
searches claim-phrased. Verification level marked per source: [F] =
fetched/read first-hand (abstract page or full HTML), [S] = verified via
search-result excerpts of the primary source, [V] = verified via another
paper's first-hand-read statement (chain marked). Committed findings in
NOTES.md (c2fe520). No compute run in this lane; reading/search only.

## Mandatory citations — first-hand outcomes (all four WP-N questions)

**arXiv:2611.07233** — Koike-Akino, "Neural Compression over
Equivalence Classes: Exact Gauges and Functional Rate–Distortion"
(Nov 2026). [F: abstract + full HTML read.]
- (a) Certified function-level error? **NO.** All audits are SAMPLED:
  strict tier = "sampled maximum absolute and relative output errors
  are both exactly zero" (their Table 2); functional-RD distortions are
  calibration-data activation Gram / token-KL quantities; §2.3
  explicitly notes Pinsker bounds the AVERAGE one-step TV and "does
  not imply rollout identity"; §3: "We make no universal claim for
  unseen sequences". No box, no sup-error, no certified bound.
- (b) Predict+exact-residual? **NO.** The pipeline is gauge/proposal
  search + the unchanged physical codec (Zstd/gzip/Brotli/ZipNN);
  no learned predictor of weight structure, no residual term.
- (c) Gauge-fixed prediction? **NO.** Gauges select a cheaper
  representative of the SAME function for the codec — never used to
  canonicalize before fitting a weight predictor.
- (d) Coding laws? **NO.** Props 1–4 (App. A.11) are orbit-safety,
  monotone-descent, finite-termination, coordinatewise-optimality of
  their search. No manifold/rate-distortion coding theorem.
- Delta vs ALL four slots: closest-in-spirit neighbor for the
  "function-level currency" idea (their exact-functional regime is
  zero-sampled-output-error compression over the quotient E₀(θ)), but
  sampled-audit, no generator, no residual, no gauge-for-prediction,
  no theory. MANDATORY citation for every WP slot.

**Phuong & Lampert, "Functional vs. Parametric Equivalence of ReLU
Networks" (ICLR 2020).** [F: openreview/ICLR pages fetched; theorem
statement confirmed.] For ReLU nets with non-increasing widths,
permutation and (positive) scaling are "in fact the only
function-preserving weight transformations". Consequences for the WP:
(i) the generic exact-reparameterization gauge group is SMALL and
classified — gauge-fixing ambitions beyond perm+scale hit provable
walls for generic weights; (ii) none of the hot-field neighbors
below canonicalizes the SCALING generator — all perm-only.

**The six named hot-field neighbors** — all verified to exist; what
each actually claims:
1. **D2NWG** = Soro et al., arXiv:2402.18153 (ICLR 2025). [F: abstract
   fetched.] Latent diffusion over generative hyper-representations;
   weights conditioned on target dataset for transfer learning;
   evaluation = task accuracy. No certified error, no residual, no
   canonicalization.
2. **TiltDiff** = Chuang, Huang, Song, Pao, Liu, ECCV 2026 (poster
   5942). [F: abstract fetched from ECCV site.] Performance-TILTED
   latent diffusion: denoising loss weighted by validation accuracy;
   task metrics, robustness-to-parameter-masking, diversity. No
   certified error, no residual, no gauge-fixing.
3. **RPG** = Wang et al. 2025, arXiv:2501.11587 "Recurrent Diffusion
   for Large-Scale Parameter Generation". [S: abstract via alphaxiv +
   DeepWeightFlow's first-hand comparison.] Complete weights up to
   197.8M params on one GPU; task metrics; slow generation (hours).
   Addresses permutation symmetry by ONE-HOT ENCODING model IDs
   (per DeepWeightFlow §2), not canonicalization.
4. **SANE** = Schürholt et al. 2024, arXiv:2406.09997 "Towards
   Scalable and Versatile Weight Space Learning". [F: abstract + PDF
   excerpt fetched.] Sequential autoencoder (hyper-representations).
   LOAD-BEARING FOR SC-γ: SANE's own text claims "alignment through
   git re-basin simplifies the learning task and contributes to
   improved generalization, both training and test" — canonicalization
   before fitting a weight model is SANE's stated practice and claim.
5. **NNiT** = Kim, Mehta, Hsu, Ryu, Liu, Pajic, arXiv:2603.00180
   (ICML 2026). [F: abstract fetched.] Width-agnostic diffusion
   transformers over weight patches; permutation symmetries named as
   the central obstacle; claims GHN-with-CNN-decoder "structurally
   aligns" the weight space (IMPLICIT/architectural alignment, not
   explicit gauge-fixing); evaluation = task success (>85% on unseen
   topologies). No certified error, no residual.
6. **Text2Weight/T2W** = Tian et al., arXiv:2508.13633 (ACM MM 2025).
   [F: abstract fetched.] Diffusion transformer generating
   task-specific weights conditioned on natural language; task
   metrics; weight-space augmentation for generalization. No
   certified error, no residual, no canonicalization.

## SC-α — Certified function-level error evaluation for weight generators

CLAIM (external phrasing, from skeleton): does anyone score
weight-space predictive/generative models by a CERTIFIED sup-error of
the induced network function on a box (not weight-MSE, not task
accuracy, not sampled error)?

Nearest works:
1. Koike-Akino 2611.07233 [F] — the ONLY located line that audits
   weight-modification results in FUNCTION terms at all (strict tier:
   sampled max-abs/rel output error exactly zero; KL/activation
   distortions; post-hoc downstream audits). DELTA: every audit is
   SAMPLED on calibration/held-out data, explicitly not universal;
   distortion = KL/activation, never a certified sup-norm over an
   input box; object = compression of one fixed net, not evaluation
   of a weight GENERATOR across a corpus.
2. QEBVerif — Zhang et al. 2023, "Quantization error bound
   verification of neural networks". [S: abstract/paper via SMU ink
   repository.] Certified BOUNDS on the output error caused by weight
   quantization of a FIXED network. DELTA: the certified machinery for
   weight-perturbation→output-error exists (same instrument family
   CROWN/IBP/LiP), but is pointed at quantization of one given net;
   it has never been used as an EVALUATION metric for generated
   weights, and its bounds are per-instance nets, not generator
   scores over corpora.
3. SHIELD — arXiv:2506.08255, IBP-based certified robust TRAINING with
   hypernetworks for incremental learning. [S] DELTA: certification
   coexists with hypernetworks but targets input-perturbation
   robustness of the generated models — not the fidelity of generated
   weights to target weights.
4. NWC — Ryu et al., arXiv:2510.11234 "Neural Weight Compression for
   Language Models". [F: abstract fetched.] The field's currency
   confirmed: accuracy-compression tradeoffs in the 4–6-bit regime;
   the abstract EXPLICITLY names "the mismatch between reconstruction
   losses and downstream performance" as an open problem — the
   metric gap WP's certified instrument fills is acknowledged in
   print, and their remedy is entropy-constrained quantization +
   learned transforms, not certified function-level bounds.
5. Neural Network Moments (arXiv:2006.11776, via this programme's H014
   scan line, wave-2 re-audit) — exact OUTPUT moments under Gaussian
   input as a function-level characterization. DELTA: moment-matching
   under a fixed input distribution, not a certified sup-error on a
   box; not applied to generated weights.

VERDICT SC-α: **UNCLAIMED.** No located work scores weight generators
(hypernetworks, weight VAEs/diffusions/flows, weight codecs) by a
certified bound on the sup-error of the induced function over a box.
The instrument's components exist separately (QEBVerif-class bounds
for fixed-net weight changes; function-level SAMPLED audits in
2611.07233; the metric gap acknowledged in NWC). Scope to carry: the
claim is about the EVALUATION INSTRUMENT (units in which every bake-off
variant is scored), not about a new generator — the honest both-ways
note is that certified-error units will likely be conservative and
their calibration (box size, sup vs avg) becomes part of any result.

## SC-β — Predict + EXACT-residual decomposition

CLAIM: does anyone decompose a trained network as (prediction from a
weight-space model) + (EXACTLY-CODED residual), function-identical (or
bit-identical) by construction?

Nearest works:
1. Mentzer et al., "Learning Better Lossless Compression Using Lossy
   Compression" (CVPR 2020). [F: full text via search fetch.] THE
   pattern, in images: lossy base (BPG) + learned residual coder
   p(r|x_l) + arithmetic coding = LOSSLESS, with the exact
   construction WP wants ("no matter how bad RC is at predicting the
   real distribution of r, we can always do lossless compression").
   DELTA: images, not weights; the "predictor" is a probabilistic
   residual model conditioned on a lossy reconstruction of the SAME
   object, not a semantic weight-space predictor (layer index /
   architecture / corpus context); no entropy-coding-baseline
   comparison framing (the method IS improved entropy coding); no
   function-level identity claims (pixel identity only).
2. Lossless weight/checkpoint codecs: ZipNN (arXiv:2411.05239,
   exponent-mantissa Huffman; [S+F via 2611.07233's usage + IBM blog +
   openreview ECF8 reviews]); ECF8 (openreview "To Compress or Not?",
   exponent-concentrated FP8, lossless; [S]); z4ai codec + ZipLLM
   (arXiv:2505.06252, NSDI 2026): BIT-EXACT cross-checkpoint delta
   compression ("store checkpoint N as the bit-exact delta from
   checkpoint N-1"). [S: repo paper text.] DELTA: all byte/exponent
   level, no learned semantic predictor of weight structure; the delta
   ANCHOR is a sibling checkpoint (trivial predictor), not a weight
   predictor; no function-level claims; no per-layer entropy-baseline
   comparison in the WP sense.
3. NWC (2510.11234) [F] + residual VQ-VAE weight compression (Leconte
   et al. 2024, cited inside 2510.11234's intro [V]). LEARNED
   compression of weights exists — but LOSSY (4–6-bit regime,
   accuracy-degradation accepted). DELTA: no exact residual, no
   function identity; lossy by design.
4. fpzip — Lindstrom & Isenburg, IEEE TVCG 2006: predictor-based
   (Lorenzo-style) lossless/near-lossless floating-point compression;
   "float field decorrelation" is the mechanism ZipNN imports. [S]
   DELTA: generic numeric prediction on float patterns, not a learned
   semantic predictor of trained-weight structure; never
   function-level.

VERDICT SC-β: **UNCLAIMED as a package; the pattern is classical in
adjacent modalities.** The bare mechanism (lossy base + exactly-coded
residual = lossless) is classical and published for images (Mentzer
2020) and generic floats (fpzip), and lossless weight codecs exist —
but no located work puts a LEARNED SEMANTIC weight predictor in the
loop with an exactly-coded residual for NN weights, claiming
function-identity by construction, and comparing against the
per-layer entropy-coding baseline. All six hot-field generators are
lossy (task-metric acceptance); NWC/VQ compression is lossy. Scope to
carry: Mentzer-2020 and fpzip are MANDATORY citations (the pattern is
not novel); the entropy-baseline-beating question is exactly the
classical predictive-coding-vs-entropy-coding question, so the WP
claim must be phrased as the WEIGHT-SPACE instantiation with
function-identity claims, not as a new coding principle.

## SC-γ — Gauge-fixed prediction

CLAIM: does anyone canonicalize weights (permutation/scaling symmetries
or deeper function-preserving transformations) BEFORE fitting a weight
predictor, claiming improved predictability from canonical coordinates?

Nearest works:
1. **DeepWeightFlow** — Gupta et al., arXiv:2601.05052 (ICLR 2026).
   [F: full HTML read.] Flow-matching weight generators trained on
   canonicalized weight corpora: Git Re-Basin (MLP/ResNet) and
   TransFusion (transformers) applied BEFORE training; explicit
   contribution: "we empirically elucidate the role of parameter
   symmetry for weight generation, showing that canonicalization of
   the training data aids the generation of very high-dimensional
   weights but offers no additional benefit for weights of modest
   dimension" (their Table 5 ablation: benefit at LOW flow-model
   capacity, parity at high capacity; also lower variance in
   generated-model accuracy at low capacity). DELTA vs WP slot: perm-
   only gauges; benefit claim is EMPIRICAL and CAPACITY-DEPENDENT (with
   an honest negative at moderate dimension); evaluation in task
   accuracy; no scaling-gauge canonicalization; no exact residual; no
   certified units; no theory of why canonical coordinates help.
2. **SANE** — Schürholt et al. 2024 [F: PDF excerpt]: "alignment
   through git re-basin simplifies the learning task and contributes
   to improved generalization, both training and test". Canonical-
   ization-before-weight-model-fitting is SANE's stated practice and
   claim (hyper-representation autoencoders). DELTA: same as above —
   perm-only, task-metric evidence, no theory, no exactness.
3. **NNiT** — 2603.00180 [F: abstract]: claims GHN-with-CNN-decoder
   "structurally aligns the weight space" — an IMPLICIT/architectural
   alignment strategy (the generator's inductive bias does the
   aligning), posed as their answer to permutation symmetry.
   DELTA: no explicit gauge-fixing step, no predictability-from-
   canonical-coordinates claim.
4. **FLoWN** — Saragih et al. 2025b, permutation-(in)equivariant /
   invariant flow matching for weight generation [S: openreview PDF +
   DeepWeightFlow's comparisons]. The THIRD strategy in the field's
   taxonomy (DeepWeightFlow §1): augmentation / equivariant
   architectures / canonicalization. DELTA: equivariance sidesteps
   rather than fixes the gauge; orthogonal to the WP claim but a
   mandatory neighbor.

VERDICT SC-γ: **CLAIMED-BY (SANE 2024, DeepWeightFlow 2026) for the
permutation-gauge + generative-weight-model core.** The directive's
phrase "gauge-fixing before prediction is an untried twist" is
CONTRADICTED for permutation alignment + corpus-level generative
models: it is established practice with published benefit claims.
Surviving scoped remainder (the WP must retitle to this): (i) the
SCALING generator (Phuong–Lampert's second symmetry) is canonicalized
by NO ONE — all located alignments are permutation-only; (ii) DEEPER
function-preserving canonicalizations (the programme's own exact-PWL
canonical forms; 2611.07233's low-rank/SwiGLU gauge families used for
compression, never for prediction) are untried as predictability
gauges; (iii) no work measures the predictability gain in certified
function-error or byte units or pairs it with an exact residual; (iv)
no THEORY of canonical-coordinate predictability exists — and
DeepWeightFlow's capacity-dependence result is the honest negative any
theory must explain. Also mandatory context: Git Re-Basin (Ainsworth
et al. 2023) originated alignment for model MERGING, not prediction.

## SC-δ — Theory priors: description-length / manifold-coding laws

CLAIM: is the hoped-for statement ("if weights lie within radius r of
a d-dim manifold, predict+exact-residual beats entropy coding by …")
already provable-and-published?

What is ALREADY PROVED (the classical core):
1. Kolmogorov–Tikhomirov ε-entropy (ε-entropy/ε-capacity of compact
   sets, 1959/61; the d-dim manifold covering number scales (C/ε)^d).
   [S: classical; accessible via Cover's Kolmogorov-survey + the
   ε-entropy literature.] The geometric heart of "support on a d-manifold
   ⇒ description length scales with d, not ambient D" is classical
   metric-entropy theory. The WP statement's geometric core is a
   derivative of this.
2. High-resolution quantization / rate-distortion on manifolds — the
   Zador/Gersho tradition, and ACTIVE in 2026: "Generative Rate-
   Distortion-Perception Theory on Riemannian Manifolds" (arXiv:
   2610.39024, Wu–Chen–Tao–He–Yang–Zhang, Oct 2026). [F: abstract
   fetched.] Proves: geometric lower bounds + probabilistic-covering
   upper bounds with "the roles of intrinsic dimension and scalar
   curvature in the required communication rate"; EXACT
   characterization for uniform sources on compact homogeneous
   Riemannian manifolds; spheres explicitly: "increasing the
   communication rate by d bits per source symbol can reduce the
   distortion radius by more than half". Rate-distortion on low-dim
   manifolds is an OCCUPIED, currently-active theory territory.
3. Ryabko, "Hausdorff Dimension as a New Dimension in Source Coding"
   (and the Ryabko line). [S: paper text fetched via search.] Sets of
   zero measure can be well-compressible/predictable; dimension-type
   invariants govern achievable compression and PREDICTION — the
   "prediction beats entropy coding for structured sources" flavor
   exists in classical form.
4. Universal coding of d-parametric families: (d/2)·log n redundancy
   (Barron 1985 / Rissanen MDL; classical). Two-part codes /
   predictive coding vs i.i.d. entropy coding is the founding
   tradeoff of the MDL literature (this programme already cites
   Blier–Ollivier and Bernstein–Yue on the parameter side, exp-039
   line).
5. Empirical anchors: Li et al. ICLR 2018 (intrinsic dimension of
   objective landscapes — low d for many tasks); the position paper
   2605.18632 [F: abstract] ASSERTS "high-performing models occupy
   low-dimensional, highly structured regions of weight space shaped
   by symmetry, flatness, modularity, and shared subspaces" — as a
   position, with NO theorem.

What WP-T could still OWN (the scoped slice):
- No located source states a coding/coding-theorem whose OBJECTS are
  (gauge-quotiented) trained-weight corpora and whose comparison is
  [learned predictor + EXACT integer residual coder] vs [per-layer
  entropy coding of quantized weights] at matched residual budget,
  in bytes, coupled to certified function-level error. The
  composition (exactness + quotient + entropy-baseline + certified
  units) is unclaimed; each ingredient is classical or occupied.
- The bare manifold statement must be positioned as DERIVATIVE of
  ε-entropy + high-resolution quantization (cite Kolmogorov–
  Tikhomirov; 2610.39024; Ryabko), with the WP delta being the
  exactness (integer residual coded exactly, function-identical) and
  the weight-space instantiation — not the geometry.
- Honest both-ways note: the theory territory is hot (Oct 2026 GRDP);
  a WP-T theorem should lead with the EXACTNESS composition (the part
  that genre does not do) and treat the manifold premise as an
  assumption imported with citations.

## Vocabulary traps recorded (for the claims register)

- "exact quantization" (BinaryRelax/CSQ) = weights on grid, NOT
  function preservation (from the P-M2 SC-B line).
- "functional rate-distortion" (2611.07233) = calibration KL/activation
  audits, NOT certified sup-error on a box, NOT function-class RD.
- "certified" in the SHIELD/robust-training literature = input-
  perturbation robustness, NOT weight-generation fidelity.
- "alignment"/"canonicalization" in weight-space learning = neuron
  PERMUTATION alignment (Git Re-Basin/TransFusion); scaling symmetries
  are never aligned in the located literature.
- "residual" in compression (VQ-VAE residual quantization, Leconte
  2024; "semantic residual coding" in image codecs) = lossy vector-
  quantization stages, NOT exact residual coding.
