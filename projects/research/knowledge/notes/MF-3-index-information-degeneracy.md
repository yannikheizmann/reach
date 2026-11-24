# MF-3 — Index-information degeneracy: the joint objective is well-posed only with priced indices

**Mother-formulation note 3 (USER LINK DIRECTIVE 2026-11-22).
Status: PROVED (elementary; the ingested doc's construction
restated generally + a well-posedness corollary). Classical in
spirit (the MDL header/stream split arbitrariness); the
formulation-level statement is the doc's. Domain-independent
pure mathematics.**

## Setting

The mother-formulation jointly chooses (slicing, ordering π,
index assignment t, predictor g) to minimize total description
length. The question this note settles: what happens to the
objective when the INDICES are not priced?

## Proposition (index-information degeneracy)

Let {s_1, …, s_N} be ANY finite multiset of scalars (the values
to represent; e.g., 1×1 blocks). For every c ∈ ℝ, the sorted
presentation with indices t_i = s_i + c and the predictor
g(t) = t − c achieves EXACTLY ZERO residual. In particular, with
g = id and t_i = s_i the fit is exact with no ordering freedom
consumed. Consequently, when index assignments are unpriced,
the joint (slicing, ordering, index, predictor) problem has
fit-error infimum 0 on EVERY instance: the objective is
DEGENERATE.

Proof: g(t_i) = (s_i + c) − c = s_i. ∎

## Corollary 1 (well-posedness)

The joint objective is well-posed as a description-length
problem IF AND ONLY IF the index map is priced — its range, its
precision, and its encoding all charged to the total. Moving
the values into the indices REPARAMETERIZES the representation;
it never compresses: the information content is invariant
(the two-part header/stream split is arbitrary without a
constrained, priced model class — the classical MDL fact,
Rissanen 1978; this is its appearance in the
mother-formulation).

## Corollary 2 (the honest price of the sorted-index object —
## P-Q's baseline, grounded)

For the position-blind scalar variant (1×1 blocks, sorted free
order), the information lives in the VALUES at the sorted
indices. The honest price of the sorted-index object is the
description of its GAP SEQUENCE (s_1, then the nonnegative gaps
s_{i+1} − s_i): gap-coding is the near-optimal generic coder of
a sorted multiset of lattice values, and the P-Q probe's
acceptance — scheme bits (Q + exact residuals + constants) vs
gap-entropy bits of the IDENTICAL bag — is exactly the
well-posed comparison this corollary forces: both sides encode
the same bag, both price their information carriers, and the
degenerate route (indices carrying the values) is available to
NEITHER side for free (the gap coder prices it; the scheme's
residuals price its own copy).

## Consequences recorded elsewhere in the programme

- The P-W1 "assignment tax" finding (data-dependent invented
  coordinates are the characterized dead end) is this
  proposition's measured face at toy scale.
- The P-Q prereg's symmetric accounting (the same surprisal
  machinery prices the scheme's residuals and the baseline's
  gaps) is the operational form of Corollary 2.
- Any future H038 (joint slicing + sparse-index) design MUST
  charge index range/precision/encoding — the prereg discipline
  is already binding there.

## Nearest works + exact deltas (≥3, §29 rule 17)

1. **Rissanen 1978 / the MDL two-part line**: owns the
   header/stream split arbitrariness and the constrained-model
   requirement. Delta: the degenerate CONSTRUCTION (t_i = x_i + c
   making the fit trivially exact) stated as a
   formulation-level degeneracy theorem for the joint
   (slicing, ordering, index, predictor) object.
2. **Classical source coding (the "split the stream anywhere"
   fact)**: any code can shift information between its
   "model" and "data" parts absent constraints. Delta: same —
   the joint-object statement and its gap-entropy corollary.
3. **The ingested formulation doc** (research_two/…, its
   degenerate-construction section): the source of the
   construction and the gaps-vs-geometry deduction
   (gaps change PARAMETERIZATION, not GEOMETRY — a noncollinear
   point set never becomes affine-fittable by re-indexing;
   consistent with MF-1, whose bound is index-invariant).
   Verified two-hands at ingestion.

**Verdict: classical in spirit; the formulation-level statement
and the P-Q-baseline grounding are the doc's + this note's;
no mechanism-novelty claim.**
