# P-M2 SURVEY — survey.md (PROVISIONAL until orchestrator first-hand verification)

Lane: audits/pm2-exact-factorization-survey/. Prereg: skeleton.md
(committed 1a05b5c BEFORE searching). Standard: per sub-claim ≥3
nearest works with exact deltas + a verdict. Verification level:
websearch abstracts/full-text excerpts (marked per source); nothing
below is first-hand beyond what the search returned.

## SC-A — genericity/thinness of exact structured factorization

CLAIM (external phrasing, from skeleton): exact Kronecker-rank-1 (or
fixed butterfly/Monarch/sparse-pattern) factorizations form a low-
dimensional subvariety of matrix space, hence a measure-zero stratum;
generic matrices admit none, so any structured "factorization" of a
generic matrix is necessarily approximate.

Nearest works:
1. Van Loan & Pitsianis, "Approximation with Kronecker Products" (Kluwer
   1993; Cornell TR 92-109). The nearest-Kronecker problem IS
   min_{B,C} ||A − B⊗C||_F, solved by SVD of a rearrangement (verified:
   TR abstract + Duke KP page + lecture notes). The genre exists because
   generic matrices do NOT factor exactly; the residual for a random
   matrix is generically nonzero (the Mathematica SE answer computes
   ≈9.85 for a 12×10 random example). The dimension count is implicit
   (the rearranged problem is a rank-1 approximation; rank-1 matrices
   are a measure-zero set — classical). DELTA: never stated as a
   theorem about NN weights; approximation-theory framing throughout.
2. KoPA: Cai–Chen–Xiao, JMLR 23 (2022) — Kronecker product
   approximation as statistical denoising (MLE under Gaussian noise
   model). Same implicit genericity (approximation because exact fails).
   DELTA: statistics, not NN weights, not a thinness statement.
3. Dao, Gu, Re, et al. ICML 2019 (mlr.press v97/dao19a) — BP
   butterfly hierarchy: Prop 1 states ALL N×N matrices are contained
   only in (BP)^{(4N+10)/2} (linear depth); low-depth classes are
   proper subsets (kaleidoscope paper proves inclusion proper).
   Parameter counts are explicit (4N per factor vs N²). DELTA: an
   expressivity hierarchy statement — the full space needs depth
   linear in N; equivalently, subquadratic-parameter butterfly
   classes cannot cover generic matrices. This IS the dimension-count
   argument, used in the NN context, phrased as hierarchy depth.
4. Neurovariety/algebraic-geometry-of-NN line: "Geometry of Linear
   Neural Networks" (arXiv:2309.13736; determinantal subvarieties
   M_{r,m×n} in the NN context); "Geometry of Lightning Self-Attention:
   Identifiability and Dimension" (arXiv:2408.17221; explicit dimension
   of the determinantal variety a(2d−a), generic-fiber arguments);
   tensor generic-rank survey (arXiv:2508.18408; "except for a set of
   Lebesgue measure zero" language, generic CP rank, used to compare
   NN expressivity). DELTA: dimension/genericity machinery is
   explicitly in the NN literature; none of it phrases "exact
   structured factorization of a weight matrix is thin" as its
   object, but every ingredient is present and standard.
5. "Proximity to Losslessly Compressible Parameters" (arXiv:2306.02834)
   — for one-hidden-layer tanh nets, Sussmann-reducible (losslessly
   compressible) parameters form a stratum studied measure-
   theoretically. DELTA: compressibility = degenerate/redundant
   units, not structured factorization; but the "thin stratum of
   losslessly compressible NN parameters" framing exists.
6. Kissel–Diepold 2023 survey (Springer NGC 41:697–722; verified
   first-hand at length): defines structure classes as data-sparse
   (< O(n²) parameters); its central benchmark APPROXIMATES random
   matrices and pretrained vision weights by all four structure
   classes with nonzero Frobenius error — the approximation framing
   concedes non-factorability of generic/trained matrices without
   stating it.

VERDICT SC-A: **anticipated-by** (as content). The thinness/genericity
of exact structured factorizations is elementary, is the implicit
premise of the entire nearest-structured-matrix genre (Van Loan–
Pitsianis forward), and its dimension-counting machinery is explicitly
published in the NN-algebraic-geometry line (2309.13736, 2408.17221,
2508.18408) and in Dao 2019's hierarchy statement. No located source
states it as a standalone theorem about NN weight matrices; none
needed to.

## SC-B — exact-invariance lines (exactness as currency)

CLAIM: some published line takes EXACT function preservation under
reparameterization + closed-form composition as its currency for NN
representations.

Nearest works:
1. Phuong & Lampert, "Functional vs. Parametric Equivalence of ReLU
   Networks" (ICLR 2020; abstract+theorem verified): for non-increasing
   widths, permutation and positive scaling are the ONLY function-
   preserving weight transformations. The exact-reparameterization set
   for generic ReLU nets is a classified SMALL group — there is
   provably no further exact reparameterization (e.g., no exact
   structured factorization) for generic parameters. This is the
   sharpest published boundary statement.
2. Function-preserving transforms / network morphisms: Net2Net line
   (Wei et al. 2016); "Towards a More Complete Theory of Function
   Preserving Transforms" (arXiv:2410.11038; abstract verified —
   ∀x f(x;θ_t) = g(x;θ_s) exactness for architecture growth); Simsek
   et al. 2021 + Martinelli et al. 2023 (nuisance-neuron/duplication
   invariances; verified via the 2609.38998 exposition); Sussmann
   1992 (exact reducibility conditions, tanh). Exactness is the
   currency here, but the transformations are degeneracy/gauge
   moves, not factorizations of generic matrices.
3. Exact (lossless) compression line: LEO "Lossless Compression of
   Deep Neural Networks" (arXiv:2001.00218; MILP removal/merging of
   stably-active/inactive ReLU units, local equivalence on the input
   domain, correctness theorem verified) and its scaling-up sequel
   (NeurIPS 2021 "Scaling Up Exact Neural Network Compression by
   ReLU Stability" — ISA/LEO++; abstract+Theorem verified). Exactness
   as currency, but the compressible set is a degeneracy stratum
   (stable neurons), not a factorization stratum.
4. "Neural Compression over Equivalence Classes: Exact Gauges and
   Functional Rate-Distortion" (arXiv:2611.07233, Nov 2026; excerpt
   verified) — the STRONGEST nearest neighbor: exact-function-
   preserving gauge families (permutations, reciprocal SwiGLU
   scalings, grouped attention gauges, LOW-RANK FACTOR gauges),
   "exact-functional regime", quotient-space view E₀(θ) = {θ′:
   f_θ′ = f_θ}, stored-precision audit tiers. DELTA vs the P-M2
   question: all its gauges are algebraic identities exact for ALL
   parameters (parameter-count-preserving), none is a lower-parameter
   structured FACTORIZATION; no carry-isolation/composition law; no
   stratum-thinness question.
5. Vocabulary trap recorded: "exact quantization" in BinaryRelax
   (arXiv:1801.06313) and CSQ (arXiv:2212.02770) means weights END on
   the grid after training, NOT that the function is preserved —
   naive keyword matches mislead. GPTQ-as-Babai (arXiv:2507.18553)
   is lattice approximation with error bounds.

VERDICT SC-B: **anticipated-by** for the currency itself (exactness-
preserving reparameterization of NNs is an occupied, active genre —
FPTs/morphisms, exact compression, exact gauges; 2611.07233 even
compresses over the function-equivalence quotient), **with a scoped
gap**: no located line claims exactness + closed-form carry/composition
laws for structured FACTORIZATION encodings — because (per SC-A and
Phuong–Lampert) such reparameterizations do not exist for generic
parameters. The unclaimed slot is unclaimed because it is empty, not
overlooked.

## SC-C — LUT/weightless + binary/ternary: approximate status

CLAIM: these lines are approximate/lossy; none claims exact function
preservation for a generic trained matrix.

Nearest works:
1. Reagan–Hitson–Kastner–Panda, "Weightless: Lossy weight encoding"
   (ICML 2018; PMLR v80; full-text excerpt verified): "LOSSY" in the
   title; Bloomier-filter false positives inject random nonzero
   weights ("possibly changing the model's output"); retraining deeper
   layers REQUIRED to recover accuracy; acceptance criterion is an
   error budget, not function identity. APPROXIMATE confirmed.
2. Tang et al., "LUT-NN" (arXiv:2302.03213; CVPR-adjacent 2023;
   abstract+body verified): table lookup is "the approximation of
   layer output"; THREE declared levels of approximation (centroid,
   temperature/softmax, table quantization); reported accuracy drops
   2.03% CIFAR-10 / <5% ImageNet / ~3.3% GLUE. APPROXIMATE confirmed.
   (Also already on the λ120 scan line.)
3. Boo & Sung, "Structured Sparse Ternary Weight Coding" (arXiv:
   1707.03684, SiPS 2017; journal version J. Signal Process. Syst.
   2019; tables verified): prune each sub-vector to K ternary entries,
   retrain with masks, mitigate "performance degradation" with
   normalization; reported MCR/top-1 losses 0.36%–1.34%.
   APPROXIMATE confirmed. CITATION CORRECTION for the orchestrator:
   the INGEST addendum and the prior P-M2 scan line attribute this to
   "Park–Kim–Park 2017"; the verified authors are Boo & Sung (2017).
4. Binary/ternary backdrop (from the P-E1 scan line + LUT-NN's own
   comparison table): BNN/XNOR-Net are binarized surrogates (LUT-NN
   reports BNN ≈20% ImageNet drop). APPROXIMATE confirmed.

VERDICT SC-C: **anticipated-by** (the confirmation the claim asked
for): every located member of the LUT/weightless/binary/ternary genre
is explicitly approximate/lossy, accepts accuracy loss, and/or
requires retraining; none claims exact function preservation. The
exactness differentiator noted in the INGEST stands.

## SC-D — Monarch/butterfly: approximate-parameterization status

CLAIM: Monarch and butterfly are approximate-parameterization /
training-efficiency lines, not exact reparameterizations of generic
dense matrices.

Nearest works:
1. Monarch (Dao et al., ICML 2022; arXiv:2204.00595; full-text excerpt
   verified): the dense-to-sparse pathway is explicitly the PROJECTION
   problem min_{M∈𝓜} ||A − M||²_F with an analytical solution
   (Theorem 1), described as "analogous to the Eckart–Young theorem";
   parameterization 2n√n < n²; usage includes fine-tuning with
   "comparable accuracy". APPROXIMATE confirmed. Note the honest edge:
   if A ∈ 𝓜 already, the algorithm recovers the factors EXACTLY —
   exactness holds only ON the class (the stratum).
2. Butterfly: Parker 1995 (tech reports; verified via the 2024 TOMS
   generalization) — random butterfly transforms replace PIVOTING in
   dense LU; a numerical-LA preprocessing tool, never an exact-
   factorization claim for generic matrices. Dao et al. ICML 2019:
   butterfly as a LEARNED parameterization for fast transforms
   (trained from scratch; all matrices only at linear depth — see
   SC-A). Vyas et al. kaleidoscope (arXiv:2012.14966; ICLR; excerpt
   verified): differentiable representation for STRUCTURED linear
   maps; for arbitrary matrices it is a compressed approximation;
   inclusion properness proven. "Butterfly factorization with error
   guarantees" (arXiv:2411.04506, 2025): approximate algorithms WITH
   error bounds — the genre self-describes as approximate.
3. Butterfly-sparse IDENTIFICATION line (arXiv:2110.01230): given a
   matrix KNOWN to admit a butterfly-sparse factorization, recover it,
   unique up to scaling. The exact side exists only as identification
   WITHIN the class — membership assumed, not generic.
4. Kissel–Diepold 2023 (survey + benchmarks; verified): structured-
   matrix NN usage is approximation-after-training or training-in-
   structure; their own benchmark shows products-of-sparse approxi-
   mations of real trained weights have nonzero error.

VERDICT SC-D: **anticipated-by** (confirmed): Monarch and butterfly
are approximate-parameterization/training lines by their own framing
(projection objective, error guarantees, expressivity-vs-depth
hierarchies); exactness appears only inside the class (identification,
exact recovery if already factorizable), never as a claim about
generic dense matrices.
