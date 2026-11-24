# Adversarial scan H045: MDL description floors for ReLU-realized piecewise-affine functions on a box

Date: 2026-11-24. Method: websearch/webfetch only. All characterizations below are from
fetched abstracts or full-text excerpts of the cited pages ("abstract, fetched" = arXiv/proceedings
abstract page retrieved during this scan).

## 1. QUERY LOG (query string → most relevant hits)

1. "minimum description length piecewise linear function representation" → Juengling PhD diss. (PSU 2014, Leclerc-style MDL for piecewise-polynomial image reconstruction); Koutschan/Ponomarchuk/Schicho, minimal-arity CPWL representation (arXiv:2406.02421); Chen/Garudadri/Rao, NeurIPS 2022.
2. "Kolmogorov complexity piecewise affine functions description complexity" → Zanotti, bounds on pieces vs. affine components (arXiv:2503.09525); Koutschan et al. (IEEE-TIT version); generic Kolmogorov-complexity surveys (no per-function PWL floors).
3. "counting distinct functions ReLU network integer weights lattice" → Haase/Hertrich/Loho, ICLR 2023 (arXiv:2302.12553); Grillo/Montúfar, Most ReLU Networks Admit Identifiable Parameters (arXiv:2605.03601); Averkov/Hojny/Merkert, rational-weight expressiveness (arXiv:2502.06283).
4. "MDL model selection piecewise linear segmentation change-point code length" → Davis/Yau, EJS 2013 (MDL consistency for piecewise-stationary series); Juengling diss.; trend change-point GA-MDL preprint 2026.
5. "reversible compression of neural network function not weights exact" → Koike-Akino, Neural Compression over Equivalence Classes (arXiv:2611.07233); Serra/Yu/Kumar/Ramalingam, NeurIPS 2021 (exact ReLU compression); Farrugia-Roberts (arXiv:2306.02834).
6. "bit complexity exact representation neural network weights" → "Do Neural Networks Really Beat the Curse of Dimensionality? A Bit-Complexity View" (arXiv:2608.01357); "Arbitrary-Accuracy Neural Approximation ... Near-Optimal Bit Complexity" (arXiv:2609.35628); quantized-ReLU complexity bounds (arXiv:1802.03646).
7. "program-size complexity piecewise linear functions circuits lower bounds" → Turán/Vatan, JCSS 1997 (PL-circuit size bounds); Chen et al. NeurIPS 2022; Huchette/Vielma MIP formulation sizes for PWL.
8. "two-part code / description length / linear regions / canonical form" → Stargalla/Hertrich/Reichman, counting linear regions is #P-hard (arXiv:2505.16716); Zhang/Bölcskei identification paper (arXiv:2602.00266); Patel/Montúfar local complexity.
9. "information-theoretic lower bounds neural network representation storage bits weights" → Isik/Weissman/No, pruning rate-distortion (PMLR 2022); Yang/Honorio sample-complexity LBs (arXiv:2007.00796); Draghici, limited-precision weights (Neural Netw. 2002).
10. "Kolmogorov complexity neural network generalization compression weights function simplicity" → Shaw/Cohan/Eisenstein/Toutanova, ICLR 2026 (arXiv:2509.22445); grokking-complexity preprint 2025; N2N "Kolmogorov Growth" NeurIPS 2021.
11. "optimal encoding piecewise polynomial approximation exact metric entropy" → Lorentz, metric entropy & PWL approximation; tree-approximation optimal encoders; ReLU^k metric entropy (arXiv:2101.12365).
12. "how many distinct functions computed by ReLU networks finite weights counting argument" → Hanin/Rolnick, few activation patterns; Grigsby/Lindsey/Rolnick, Hidden Symmetries (ICML 2023); depth LBs on binary inputs (arXiv:2606.18540).

First-hand abstract fetches: arXiv:2602.00266, arXiv:2406.02421, arXiv:2306.02834 (abstract, fetched);
proceedings/arXiv abstract pages for the rest quoted verbatim in search results (abstract, fetched).

## 2. THE 5 NEAREST WORKS

**W1. "Complete Identification of Deep ReLU Networks through Łukasiewicz Logic" — Yani Zhang, Helmut Bölcskei, 2026, arXiv:2602.00266** (abstract, fetched).
Establishes: complete characterization of ReLU-network functional equivalence on the unit cube via
MV-logic; a substitution graph that "encodes the network uniquely" and "induces a new normal form";
extraction/completeness/reconstruction algorithms; integer-, rational-, and real-weight regimes.
Delta: gives a canonical per-function normal form and unique encoding, but is structure-preserving
(network-derived), and proves NO description-length statements: no shortest-description floor, no
code-length comparison against parameter vectors, nothing on near-optimality or shared optimal codes.

**W2. "Representing Piecewise-Linear Functions by Functions with Minimal Arity" — C. Koutschan, A. Ponomarchuk, J. Schicho, 2024/2026, arXiv:2406.02421 (IEEE-TIT)** (abstract, fetched).
Establishes: for each CPWL F, a computable minimal arity k (via "critical flag length" of the tessellation
F induces) and a representation achieving it — i.e., a canonical, tessellation-driven form with a
provable minimality property for one specific structural parameter (arity of the max terms).
Delta: minimality of ONE structural invariant, measured in arity, not bits; no two-part code, no
codelength floor, no comparison to parameter-vector codes, no claim about trained networks.

**W3. "Neural Compression over Equivalence Classes: Exact Gauges and Functional Rate–Distortion" — T. Koike-Akino, 2026, arXiv:2611.07233** (abstract, fetched).
Establishes: compression by searching exact function-preserving parameter transformations
(E₀(θ) = {θ′: f_θ′ = f_θ}) and controlled functional perturbations, measured by unchanged physical
codecs (Zstandard, gzip) on serialized checkpoints; up to 23.4% byte savings; explicit quotient-space view.
Delta: optimizes byte count of a PARAMETER VECTOR within the function's equivalence class; the code
target is serialized weights, never the function's own pieces/cells; no floor for the function, no
canonical-form-vs-floor comparison, LLM-scale (not small rational-weight CPA-on-a-box).

**W4. "Bridging Kolmogorov Complexity and Deep Learning: Asymptotically Optimal Description Length Objectives for Transformers" — P. Shaw, J. Cohan, J. Eisenstein, K. Toutanova, ICLR 2026, arXiv:2509.22445** (abstract, fetched).
Establishes: description-length objectives for neural networks grounded in Kolmogorov complexity;
states verbatim that "while we can easily compute the length of a discrete program, it is less clear how
to quantify the complexity of the function a neural network computes" — the exact gap our claim occupies.
Delta: objectives regularize/compress the network's parameter description; the function-side complexity
is explicitly left as an open conceptual problem; no piecewise-affine structure, no exact identity, no floor.

**W5. "Improved Bounds on Neural Complexity for Representing Piecewise Linear Functions" — K.-L. Chen, H. Garudadri, B. D. Rao, NeurIPS 2022, DOI 10.52202/068431-0520** (abstract, fetched).
Establishes: upper bounds on #hidden neurons needed to EXACTLY represent any CPWL function in terms of
function-side complexity measures (number of pieces q, number of distinct linear components k), e.g.
h = O(q²), dimension-independent, with a poly-time construction algorithm.
Delta: function-side quantities are used, but only as inputs to network-size UPPER bounds; no code
lengths, no per-function lower bound/floor, no MDL/two-part structure, no optimality-of-canonical-form claim.

Adjacent anchors (not in the 5): Haase/Hertrich/Loho (ICLR 2023, integer-weight depth lower bounds for
max via lattice-polytope volume parity) and Averkov/Hojny/Merkert (ICLR 2025, rational-weight regime)
(abstracts, fetched via search): representation-size lower bounds, but architecture-model-specific and for
specific functions — they bound one circuit model's size, not a code-agnostic per-function description floor.
Grillo/Montúfar (arXiv:2605.03601) and Grigsby/Lindsey/Rolnick (ICML 2023): generic identifiability of
parameters from the function — relevant to the "shared optimal code" sub-claim but contain no coding theory.

## 3. TRAP HITS (why each misses)

- **Isik/Weissman/No, "An Information-Theoretic Justification for Model Pruning" (PMLR 2022)**: rate–distortion on WEIGHTS with a distortion on outputs — lossy, parameter-side; explicitly a compression-ratio/performance tradeoff, not exact function identity.
- **Achille/Soatto, "Where is the Information in a Deep Neural Network?" (arXiv:1905.12213)**: weight coding length under perturbation tolerance — lossy rate-distortion on parameters; never quantifies the computed function's own description.
- **"The complexity dynamics of grokking" (2025) / Neural Redshift (arXiv:2403.02241) / N2N Kolmogorov Growth (NeurIPS 2021)**: compression- or LZ-based PROXIES for function complexity, evaluated on discretized samples or weight files — approximation/estimation, no exact identity, no floor.
- **Serra et al. NeurIPS 2021; Farrugia-Roberts arXiv:2306.02834** (abstract, fetched): exact (function-preserving) compression, but the object compressed is still a network/parameter vector (neuron counts, unit rank); no function-level code, no optimality vs. a function-side floor.
- **Quantization literature (Leng et al. AAAI 2018; Hubara et al.; Tiled Bit Networks)**: changes the computed function; storage-side only.
- **MDL segmentation/change-point (Davis/Yau EJS 2013; Leclerc/Juengling)**: two-part codes YES, but for FITTING NOISY DATA — code length of data+model, never a description floor of the exact function itself.
- **VC-dimension/pseudodim (Bartlett et al., JMLR 2019) and metric-entropy bit-complexity (arXiv:2608.01357)**: class-level capacity / approximation-rate results, not per-function exact description lengths.

## 4. VERDICT

**Scoped-novel.** No published work defines a computable two-part description floor for the individual
piecewise-affine FUNCTION (shortest exact description of its affine pieces and cells) or compares a
canonical region-based form and parameter-vector codelengths against such a floor; the nearest occupants
stop short on complementary sides: Zhang–Bölcskei supply a unique canonical normal form per function with
zero coding-theoretic content, while Shaw et al. supply description-length machinery for networks while
explicitly declaring the function-side complexity "less clear how to quantify" (both abstracts, fetched).
The claim is scoped, not absolutely novel, because (a) canonical per-function forms already exist
(Łukasiewicz normal form; minimal-arity representation with its own minimality theorem) so novelty cannot
reside in "a canonical form exists," only in the floor/comparison/shared-optimal-code program; and (b)
exact-compression-over-equivalence-classes (Koike-Akino) already occupies the "same function, cheaper
representation" intuition on the parameter side.

## 5. BINDING RIDERS

1. The prereg must define the floor over exact function identity with explicit bit costs for rational
   coefficients and cells, and must position the canonical form AGAINST Zhang–Bölcskei's normal form and
   Koutschan et al.'s minimal-arity form (cite arXiv:2602.00266, arXiv:2406.02421) rather than claiming
   canonical forms as such are new.
2. Every empirical/theoretical comparison must report, for the same instances, (i) the function-side floor,
   (ii) canonical-form codelength, (iii) minimal parameter-vector codelength — and must state which side
   each prior exact-compression result (Serra et al.; Koike-Akino; Farrugia-Roberts) occupies, since these
   are parameter-side and must not be absorbed into the function-side floor.
3. The "independently trained nets sharing the optimal code" sub-claim must engage identifiability results
   (Grillo/Montúfar arXiv:2605.03601; Grigsby et al. ICML 2023) and must quantify the universal-machine
   additive constant, since the floor is only defined up to O(1) and an uncontrolled constant would swallow
   the entire comparison.

**Falsity condition:** Our claim would be FALSE if any published work already defines and computes a
shortest-exact-description (two-part) code over piecewise-affine descriptions themselves and proves
canonical region-based forms near-optimal against it — and the most dangerous near-miss is any fusion of
Zhang–Bölcskei's unique normal form with Shaw et al.'s asymptotically optimal description-length
objectives, either of which could be extended to occupy exactly our slot before we preregister.
