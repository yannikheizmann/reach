# THE MOTHER-FORMULATION — the canonical umbrella object

**Registered 2026-11-22 (USER LINK DIRECTIVE, binding on read:
`oversight/USER-DIRECTIVE-2026-11-22-mother-formulation-link.md`).**

## Canonical text

`research_two/joint-slicing-ordering-sparse-index-approximation.md`
(committed verbatim, ddd1f56; external formulation agent's doc,
ingested + integrated 2026-11-22 —
`oversight/INGEST-2026-11-22-joint-slicing-formulation.md`).
The user has designated this doc the CANONICAL mathematical
statement of the idea.

## The formulation (domain-independent pure mathematics)

**Given a finite collection of matrices (or subcomponents of
them), choose (i) a common block shape and a slicing producing
blocks, (ii) an ordering of the blocks, (iii) integer indices
(possibly nonconsecutive) for the blocks, and (iv) a predictor
function fitted to the blocks as a function of their indices —
minimizing the TOTAL DESCRIPTION LENGTH (slicing instructions +
ordering + indices + predictor + residuals) subject to exact
reconstruction (or a stated error bound).** This is a
mathematical optimization problem in its own right, independent
of neural networks; NN weight compression is the intended
application, not part of the object.

## The special-case map (each lane carries its own slice of the
## general objective; results stay DISJOINT — the umbrella
## organizes, it never merges)

| Lane | Instantiation (slicing / order / indices / predictor) | Status |
|---|---|---|
| **H036 / P-W1..P-W3** (the curve lane) | FIXED slicings; order CARRIED (or canonicalized); consecutive (B1/B3) or gap (B2) indices; explicit g(index) | CLOSED at toy scale: the permutation-transmission wall (⌈log₂(n!)⌉/8 alone meets the floor), lex-order curve-neutrality, greedy = exact optimum |
| **H037 / P-N1..P-N4** (the per-net lane) | Architecture-CONSTANT addresses = a fixed slicing with fixed order, NOTHING ordered transmitted; exact-residual MDL | CLOSED at toy scale 2026-11-22: all four rungs null (the addendum's honest close; floors 24–30 → 17–22 → 14–18 → 13–18 B vs the 7–11 B entropy floor) |
| **H039 / P-Q** (position-blind) | 1×1 slicing (every scalar its own block) with SORTED free order — the position-blind variant | REGISTERED, prereg frozen (`audits/pq-sorted-bag-quantile/skeleton.md`); baseline = gap-entropy of the identical sorted bag (the airtight comparison) |
| **H038** (the joint half) | SLICING ITSELF encoder-chosen (tiles/strips/offsets) + sparse integer indices — the genuinely unexplored axes | **CLOSED AT TOY SCALE 2026-11-22: K-J38** (0/22, 22/22 unbeaten; G0 best family on all nets, sparse indices helping 0/22, margins −7 to −9 B; `hypotheses/H038-joint-slicing-index-selection.md`). With P-W/P-N/P-Q: the toy-scale map is COMPLETE. Real-net leg corpus-gated (user-gated); MF-1 certificate = the standing screen |

## First-class pure-math research objects (per the directive)

1. **The order- and index-invariant lower bound** —
   `knowledge/notes/MF-1-order-invariant-lower-bound.md`
   (PROVED: any degree-p polynomial fit at ANY indices and ANY
   ordering has error ≥ the PCA tail Σ_{j>p} σ_j(X_c)²;
   machine-pinned; the standing slicing screen).
2. **Seriation/ordering under a total-description objective** —
   `knowledge/notes/MF-2-seriation-under-total-description.md`
   (scalar case PROVED closed-form; greedy-suffices MEASURED
   90/90; the vector case open; principal-curve connections).
3. **Index-information degeneracy** —
   `knowledge/notes/MF-3-index-information-degeneracy.md`
   (PROVED: without index costs the joint objective is trivially
   zero-residual — the t_i = x_i + c construction; well-posedness
   corollary grounding P-Q's gap-entropy baseline).
4. **The sparse-index assignment structure** —
   `knowledge/notes/MF-4-sparse-index-assignment-structure.md`
   (REGISTERED OPEN: exact-cover/matching structure of choosing
   indices for exact fits; complexity and tight bounds open; the
   H038 empirical entry point; measured at toy scale by P-J38 —
   the sparse axis helped 0/22, so the open question is now
   explicitly a LARGE-n/real-corpus question).
5. **The consolidated toy-scale closure** —
   `knowledge/notes/MF-5-toy-scale-storage-closure.md`
   (CONSOLIDATED 2026-11-22 after the four-lane completion: the
   common exact accounting machinery, the MF-1/MF-3 theorem
   restatements, the four measured lanes, the cross-lane
   empirical law L1+L2 — h0-dominance and
   information-in-the-values, each measured independently four
   times — the ≥3 nearest works with deltas, and the precise
   open question: is L1+L2 a theorem at this scale? The packaged
   evidence base for the user-gated real-corpus decision).
6. **The pinning lemma and the exact n-threshold** —
   `knowledge/notes/MF-6-pinning-lemma-n-threshold.md`
   (PROVED + machine-pinned 2026-11-22: MF-5's open question
   ANSWERED — the constant arm's integer-lattice coefficient
   makes its residual stream an integer SHIFT of the value
   stream, and the product form is shift-invariant, so the
   constant arm is PINNED at the value surprisal and loses by
   exactly its overhead (never wins); learned arms win iff
   their residual-surprisal drop exceeds their parameter bits
   (exact identity), and on all-distinct bags even perfect fits
   pay only above n·log2 n > B_par — boundary exactly n = 8 for
   the degree-1 arm (7^7 < 2^20 < 8^8), sharp 0/60–60/60. The
   corpus (n = 19–25) is ABOVE the threshold ⇒ the four closures
   are not small-n artifacts; only the no-structure premise
   remains empirical. Sharpens the real-corpus question to:
   structure present × amortization at scale).

These are general theorems/objects of the formulation, developed
domain-independently; NN applications are consumers, not the
content. All STATE/FRONTIERS writing about this idea leads with
the neutral math framing (this directive's standing rule).
