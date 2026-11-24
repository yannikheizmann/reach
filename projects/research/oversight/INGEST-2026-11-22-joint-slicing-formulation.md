# INGEST 2026-11-22 — external formulation agent's doc (critic delivery): joint slicing, ordering, sparse-index approximation

**Source:** `research_two/joint-slicing-ordering-sparse-index-
approximation.md` (user-run independent formulation agent;
delivered via the critic channel; committed verbatim at its
delivered location, 224 lines). Critic delivery message: the
user's independent agent produced (a) a novelty survey that found
what H036's scan missed, (b) a proved order-invariant lower
bound, (c) formalizations of the two structural points made to
the user directly.

## Judgment (orchestrator, first-hand)

- The doc is honestly labeled exploratory ("No experiments
  accompany this note"). Its §5 certificate proof was RE-DERIVED
  independently and machine-pinned this window: the degree-p fit
  bound holds at consecutive AND gapped indices; row order
  leaves singular values invariant; the collinear zero-bound
  caveat reproduced (the bound rules out, never in); the linear
  rank-r form achieves the Eckart–Young tail exactly. VERIFIED
  SOUND with its stated caveat.
- The three decisive citations verified FIRST-HAND at the arXiv
  abstracts: NeRN (ICLR 2023, arXiv:2212.13554 — coordinate→
  kernel prediction, smoothness-constrained), SBS (ICONIP 2025,
  arXiv:2509.07373 — unidirectional ordering-based smoothing),
  PQF (CVPR 2021 Oral, arXiv:2010.15703 — network-preserving
  permutations searched for compressibility + codebook
  approximation).
- The doc's theory is CONSISTENT with our measurements: P-W1's
  kill is the fixed-slicing special case of its formulation; the
  B2 quantile mechanism is its "information in the order" case,
  locked behind the permutation wall exactly as measured.

## Integration decisions (all landed this window)

1. **H036 novelty scope REVISED (retitled per §13, never
   deleted):** the slice-order-fit formulation is
   ANTICIPATED-BY NeRN/SBS/PQF — the lane is NOT the first
   slice-order-fit formulation. Surviving family deltas: joint
   slicing+index selection, total-bits objective, exact residuals
   + certified function-error. The P-W measurements stand
   unchanged (corpus measurements, not novelty claims).
2. **The order-invariant PCA certificate ADOPTED:** wired into
   the P-N3 lane as its bound (dated pre-run skeleton
   amendment; bars unchanged — the run has not fired) and
   recorded as the standing screening tool for any future
   slicing search.
3. **Standing query families added to the §29 cadence** (the
   THIRD external-check scan gap: OpenBox §29; DeepWeightFlow
   WP-N; NeRN here): "neural representations of neural
   networks" and "weight-space INR" are part of every future
   scan in the weight-prediction/compression space.
4. **H038 registered (embryonic):** the joint slicing +
   sparse-index half — the genuinely unexplored part of the
   user's weight-curve idea — with the doc's first
   discriminating experiment as the fire-time design and its
   alternating MIP/least-squares sketch as the candidate engine.
5. The doc's two structural formalizations (gaps =
   reparameterization not geometry; indices can carry the
   information via t_i = x_i + c) are recorded as BINDING design
   rails for H038: index costs are charged, never free.
6. The same scan gap touches H037's learned-predictor control
   arm (P-N4): NeRN is that arm's nearest prior; dated
   nearest-works amendment appended to the H037 record and the
   P-N4 skeleton (bars unchanged; the control's expected null is
   consistent with NeRN's own corpus-scale requirement).

## Provenance note (dated 2026-11-22, the materialization)

The delivered path `research_two/` was a SYMLINK to the sibling
workspace `../research_two` (the formulation agent's directory,
outside this repository) — git cannot track through it. The doc
was materialized verbatim IN-REPO at the same path
(`research_two/joint-slicing-ordering-sparse-index-approximation.md`),
byte-identity verified with `cmp`; the symlink was removed; the
sibling original is untouched. The committed copy is the
authoritative in-repo record of the delivery.
