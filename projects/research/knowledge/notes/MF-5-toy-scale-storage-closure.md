# MF-5 — The toy-scale closure of the total-description storage arc: joint slicing, ordering, index selection, and predictor fitting all fail to beat generic entropy coding on small trained networks — consolidated

**Status:** CONSOLIDATED NOTE (rule 27; thread = the toy-scale
storage arc). Self-contained; jargon expanded on first use.
Sources: the frozen audit records `audits/wp-pw1-weight-curve/`,
`audits/wp-pw2-canonical-curve/`, `audits/wp-pw3-orderer-
formalization/`, `audits/pn1-exact-motif-census/` (P-N1..P-N4
executors inherit its substrate), `audits/pq-sorted-bag-quantile/`,
`audits/h038-joint-slicing-index/`, and the first-class notes
MF-1..MF-4. All bars in this note were recomputed first-hand by
the orchestrator from the machine records at each landing.

## 1. The question and the object

**Plain-language question:** *if you let a compression scheme
freely choose how to cut a small trained network's weight
matrices into pieces, in what order to read them, where on a
simple curve to place them, and which few-parameter curve to fit
— does the whole package ever store the network in fewer bytes
than simply entropy-coding its weights?* Goal property:
**storage**; scale: **toy** (the frozen exp-024 corpus: 36
trained tiny ReLU networks, 19–25 parameters each, weights on
the 1/256 lattice at the b = 8 quantization; the "fight set" =
the 22 non-constant trained nets).

The **mother-formulation** (canonical text
`research_two/joint-slicing-ordering-sparse-index-approximation.md`):
given a finite collection of matrices, choose (i) a slicing into
blocks of a common shape, (ii) an order of the blocks, (iii)
integer indices for them, and (iv) a few-parameter predictor fit
through the blocks read in index order; transmit predictor +
residuals + all chosen structure. The objective is the TOTAL
DESCRIPTION LENGTH. Neural-network weights are the intended
application, not the mathematics' domain.

## 2. The common accounting machinery (the reusable artifact)

All four lanes adjudicated with the same exact framework:

- **Exact lattice residuals.** Blocks are lattice integers
  (values on the 1/256 grid). The predictor's outputs are
  lattice-rounded; residuals are exact integers; restoration is
  byte-exact, so certified function error is 0.
- **Two-part pricing with declared grids.** Parameters
  (coefficients, knots) are quantized to declared power-of-two
  grids and charged fixed-width `min_bits`; the grid choice is
  part of the joint minimization (charged).
- **Residual surprisal.** Residual streams are priced by the
  empirical-surprisal product form (numerator/denominator exact
  integers; byte lengths by exact integer-power comparison — no
  floats in any adjudication).
- **Chosen structure is never free.** Order permutations, index
  maps, slicing instructions, family choices are each charged
  their exact combinatorial content.
- **Baselines are the generic coders of the same object:**
  the per-layer empirical entropy at b = 8 (`ent_bytes_b8`,
  the row-zero accounting), or the gap coder of the sorted bag
  (P-Q). Both sides always encode the identical object.
- **Bars:** W = at least 8/22 fight nets strictly beaten; K = at
  least 15/22 unbeaten. Controls: double-traversal bags,
  decoder-path byte-equal rebuilds, certified-instrument zero,
  determinism double-runs, const-tag reproduction.

## 3. The two proved theorems the arc stands on

**MF-1 (order-invariant lower bound; proved two hands +
machine-pinned).** For any slicing, any degree-p predictor fit
through the flattened blocks at ANY indices (consecutive, sparse,
or real) and any ordering: the squared error is at least the PCA
residual of the centered slice matrix, Σ_{j>p} σ_j². Consequences:
(1) ordering/spacing effort cannot beat the spectral content of
the slices — it is a screening certificate that RULES OUT, never
in; (2) it is the standing screen for any real-corpus scale-up
(one SVD per candidate slicing before any fitting work).

**MF-3 (index-information degeneracy; proved).** If index
payloads are unpriced, the formulation degenerates: the
construction t_i = x_i + c hides the values in the indices and
makes g exact, so "compression" is trivially unbounded. The
well-posedness corollary: index range, precision, and encoding
cost must be charged — which grounds P-Q's gap-entropy baseline
and P-J38's combinatorial index factor. Every lane below obeyed
it; no lane's index axis survived the charge.

## 4. The four measured lanes (all honestly closed)

| Lane | The freedom given the encoder | Verdict | Best arm / mechanism |
|---|---|---|---|
| P-W1 (H036) | fixed slicing + CHOSEN order | 0/45; the permutation charge ⌈log₂(n!)⌉ alone meets the floor | orders die at the permutation wall |
| P-W2/P-W3 | canonical orders; greedy orderer | 0/29; gap law 1.0 in 90/90 | canonical orders are curve-NEUTRAL; greedy = exact optimum, ordering buys zero |
| P-N1..P-N4 (H037, per-net) | architecture-addressed joint (g, structure) optimization, exact motifs | 0/22 on every rung; 13–30 B vs ent 7–11 B | the constant arm h0 beat every learned arm on all 22 nets; zero exact-fit floors |
| P-Q (H039, position-blind) | the sorted bag: few-parameter quantile Q + exact residuals vs the gap coder of the identical bag | 0/22; 22/22 unbeaten; uniform 2–3 B losses | step-p1 (the flat one-piece quantile ≈ the bag mean) best on 21/22 |
| P-J38 (H038, joint half) | learned slicing {rows, cols, whole} × curve family {G0..G3, K2, K3} × sparse integer indices (full T=10 enumeration) | 0/22; 22/22 unbeaten; margins −7 to −9 B | G0 (the constant fit) best on all 22; arm-3 consecutive chosen 22/22; sparse indices helped 0/22 |

## 5. The cross-lane empirical law (the new content of this note)

Across four independent minimization families, each given a
DIFFERENT new degree of freedom and every chosen structure
charged exactly, the same two facts held on every net:

**(L1) h0-dominance.** In every total-bits objective measured,
the SIMPLEST predictor of its family is the family's best arm —
P-N4's constant h0, P-Q's one-piece step, P-J38's constant G0 —
and it still loses to the generic coder. Learned structure never
once paid for its parameters at this scale.

**(L2) Information-in-the-values.** After ANY few-parameter fit,
the residual stream stays nearly all-distinct: its surprisal
approximates the values' own, so the two-part code pays
parameter + choice overhead on top of an unreduced residual
stream. The generic coder (empirical entropy of the symbols, or
the gap coder of the sorted bag) wins every net.

**Resolved 2026-11-22 (see MF-6):** the "still loses" half is
now a THEOREM (the pinning lemma: integer-lattice-quantized
constant fits have residual streams that are integer shifts of
the value stream; the empirical-surprisal product form is
shift-invariant, so the constant arm's residual surprisal EQUALS
the values' and it loses by exactly its parameter + choice
overhead — machine-pinned 5000/5000). The learned-arm failure
is an exact accounting identity (win iff the residual-surprisal
drop exceeds the parameter bits) plus the measured premise (the
bags have no curve structure), and the n-threshold corollary
(n·log2 n > B_par, boundary exactly n = 8 for the degree-1 arm)
places the corpus (n = 19–25) ABOVE the threshold — the closures
are NOT small-n artifacts; only the premise itself remains
empirical. Toy corpus only: no extrapolation is claimed beyond
n ≤ 25 and this lattice.

## 6. Nearest prior work (≥3, with exact deltas)

1. **Rissanen two-part MDL** (the framework's direct ancestor):
  model + data given model. Delta: the mother-formulation makes
  the MODEL CHOICE ITSELF (slicing, order, indices) a charged
  part of the code and fixes exact lattice residuals — the
  classic theory prices neither the partition choice nor an
  index axis, and proves asymptotic regret results, not
  finite-n dominance on a measured corpus.
2. **NeRN** (ICLR 2023, arXiv:2212.13554), **PQF** (CVPR 2021,
  arXiv:2010.15703), **SBS** (ICONIP 2025, arXiv:2509.07373)
  (all verified first-hand): coordinate→weight prediction with
  ordering/reordering for compressibility. Deltas: fixed
  slicings, lossy + accuracy-accepted, rate–distortion on
  task accuracy, no exact-residual MDL, no certified
  function-level error, no charged permutation/index terms.
3. **Classical R-D-optimized partitioning** (variable block
  size + quad-tree CU partitioning, H.264/HEVC): the
  encoder-chosen-partition ancestor. Delta: pixels under PSNR,
  never weights under certified function error or a
  total-description objective.
4. **Gap/delta coding of sorted integer lists** (classical):
  the P-Q baseline's machinery. Delta: occupying the other
  side — the arc's contribution is the measured DOMINANCE of
  this generic coder over every charged structural scheme at
  toy scale, not the coder itself.

## 7. Scope, gate, and what would change the answer

**Scope: toy scale only.** All four lanes closed on the same
19–25-parameter corpus; the uniform margins (1.6–2.1× the
entropy floor) and the h0-dominance pattern are facts of THIS
scale and lattice. **The real-net leg is corpus-gated = a
user-gated decision.** What could differ at scale (and is NOT
asserted): amortization of parameters over thousands of weights
(P-N4's per-net ladder had no amortization room), genuinely
low-rank slice structure (MF-1 screens it with one SVD per
slicing), and index structures at n where sparse assignment is
nontrivial (MF-4's open exact-cover/matching coupling). The
standing screen for any scale-up: MF-1. The standing verdict to
beat: generic entropy coding at b = 8, with every chosen
structure charged exactly as here.
