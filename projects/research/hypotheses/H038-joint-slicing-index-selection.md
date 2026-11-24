# H038 — Joint slicing + sparse-index selection: if the ENCODER chooses how to cut the weight matrices (not just how to order fixed pieces), does the total — curve fit + slicing instructions + indices — ever beat entropy coding at certified error?

**Status:** EMBRYONIC (§18 exploratory; registered 2026-11-22 from
the critic-delivered formulation doc
`research_two/joint-slicing-ordering-sparse-index-approximation.md`
— ingested, committed verbatim at its delivered location, and
integrated per `oversight/INGEST-2026-11-22-joint-slicing-formulation.md`).
**Goal property: STORAGE. Scale: toy (the frozen exp-024 cohort)
first; real-net scale-up only on a sign of life.**

**Plain-language question (rule 22):** *if we let the compression
itself choose HOW to cut each trained network's weight matrices
into pieces — and where on a simple curve to place each piece —
instead of cutting fixed rows/columns and merely choosing an
order, does the whole package (curve + cutting instructions +
positions) ever store the net in fewer bits than entropy coding,
at certified function-level error?*

## Why this is the open half (not a re-run of H036)

H036 measured the FIXED-slicing instantiations of the user's
weight-curve scheme: chosen orders die at the permutation wall
(P-W1: 0/45, the order's ⌈log₂(n!)⌉/8 alone meets the floor),
canonical free orders are curve-neutral (P-W2: 0/29, lex order
median 1.0 on C7-only nets), and greedy = exact optimum so
ordering effort buys zero bytes (P-W3: gap law 1.0 in all 90
instances). The ingested doc's decomposition makes precise what
was NOT measured: the SLICING itself as an encoder-chosen
variable (regular tiles / strip widths / grid offsets), and the
index map as a SPARSE INTEGER object (gaps as reparameterization).
Two doc deductions are binding design rails (both proved in the
doc, re-derived here):

1. **Gaps change parameterization, not geometry** — a noncollinear
   point set never becomes affine-fittable by any re-indexing;
   gaps only simplify the predictor's traversal speed.
2. **Information can move into the indices** — the degenerate
   construction t_i = x_i + c makes g exact by hiding the values
   in the indices. Consequence: index range, precision, and
   encoding cost are CHARGED in the objective, never free.

## The screening certificate (adopted; verified two hands)

For any slicing, any degree-p predictor fit through the
flattened blocks at ANY indices (consecutive, sparse, or real)
and any ordering: squared error ≥ Σ_{j>p} σ_j(X_c)² — the PCA
residual of the centered slice matrix (proof in the doc §5,
re-derived first-hand, machine-pinned: holds at consecutive and
gapped indices; row order leaves singular values invariant). The
linear row-span form (P-N3's language): any rank-r
reconstruction's residual mass ≥ Σ_{j>r} σ_j(W)², achieved
exactly by the SVD truncation (machine-pinned equal). Caveat
recorded with the adoption: the bound rules OUT, never IN — it
can be zero while polynomial/index constraints block an exact
fit (the doc's collinear example, reproduced). Every candidate
slicing is screened by ONE SVD before any ordering/fitting work.

## Nearest prior work (§29: the doc's §3 survey + first-hand
## verification + this window's targeted scan; ≥3 works + deltas)

1. **NeRN** — ICLR 2023, arXiv:2212.13554 (verified first-hand):
   coordinate→kernel weight prediction + TSP kernel reordering
   with explicit permutation-overhead discussion. Delta: the
   kernel grid is FIXED, the method is lossy and
   accuracy-accepted, and no description-length accounting exists.
2. **PQF** — CVPR 2021 Oral, arXiv:2010.15703 (verified
   first-hand): network-preserving permutation search for
   compressibility + codebook approximation. Delta: grouping
   follows filter spatial structure, not a joint
   slicing/index/fit objective; lossy; rate–distortion on
   accuracy, no exact residuals.
3. **SBS** — ICONIP 2025, arXiv:2509.07373 (verified first-hand):
   unidirectional ordering-based smoothing for coordinate-based
   weight prediction. Delta: fixed slicing; lossy; no MDL.
4. **Classical R-D-optimized partitioning in image/video coding**
   (variable block size + quad-tree CU partitioning,
   H.264/HEVC): the rate-distortion partition ancestor. Delta:
   pixels under PSNR/perceptual distortion, never weights under
   certified function error, never exact-residual MDL.
5. **Adaptive tiling / block-size studies on the compute side**
   (Kung–McDanel–Zhang ICPR 2018; NeuZip; NICE): partition
   choice for systolic-array/memory hardware, not a total-bits
   storage objective.

**Scan verdict:** the joint (slicing × index) selection under a
total-bits objective with exact residuals + certified
function-level error is UNRESOLVED in the found literature —
consistent with the doc's own §3 conclusion; no occupant found;
the new standing query families ("neural representations of
neural networks", "weight-space INR") were part of this scan and
stay in the cadence.

## First discriminating experiment (the doc's §6, adapted;
## prereg + frozen bars at fire time, not now)

Four arms on the toy cohort: (1) fixed slicing + optimized order
+ consecutive indices [= H036's measured baseline, banked];
(2) fixed slicing + gaps [P-W1's B2 diagnostic, banked];
(3) RESTRICTED learned slicing (regular tiles + strip widths +
grid offsets — the doc's first-implementation family) +
consecutive indices; (4) learned slicing + gaps. Index costs
charged (⌈log₂ T⌉ per index + declared range/precision);
slicing instructions charged; acceptance = total bits <
ent_bytes_b8 at the certified 1/16 gate; the degenerate
lookup-table g baseline row; certificate screening per candidate
slicing. **Prediction from prior evidence (H032's L2 law,
P-N1/P-N2, the P-W kills): arms 3–4 also lose at toy scale — but
the slicing axis is genuinely unmeasured, and EITHER outcome
changes the frontier map** (closes the weight-curve family on
all axes, or opens the first positive curve lane).

## Cost + queue

Laptop-cheap (SVDs + restricted tile/strip enumeration + exact
arithmetic at toy sizes); fires after the in-flight queue
(P-N2/H035 landings → P-N3 → P-N4 → exp-046) per the CPU policy.
The doc's alternating MIP/least-squares solver sketch is the
candidate engine for arms 3–4; alternating descent is NOT claimed
globally optimal (the doc's own limitation note, binding).

## P-J38 PREREG FROZEN + FIRED 2026-11-22 (dated fire-time note, per "prereg + frozen bars at fire time")

Prereg: `audits/h038-joint-slicing-index/skeleton.md` (frozen,
committed before the fire, write-first; executor
`audits/h038-joint-slicing-index/executor.py`, the P-Q
adjudication machinery imported sha-pinned d4b890e4ea4d0368 —
the same exact integer-power accounting the K-Q landing used).
Instantiation deltas from the design sketch above — all
declared, never silent: (1) index maps charged as the exact
combinatorial factor C(T=10, n_g) (the combinadic rank — the
same information as per-index transmission, strictly positive);
(2) at toy sizes the MF-1 SVD screen is REPLACED by full
enumeration of the restricted family (cheaper than screening at
n_g ≤ 9; the screen remains the real-net scale-up filter);
(3) the degenerate lookup row is handled by the n_g = 1 groups
(G0 ≡ the block itself, priced honestly); (4) the restricted
tile family collapses at toy shapes to {rows, cols, whole} per
tensor (1×1 excluded = banked P-Q/P-W1; no interior/offset
tilings exist at 2×2, 3×2, 1×3 — recorded; strip widths and
grid offsets are real-net-scale richness, corpus-gated);
(5) QUEUE NOTE AMENDED (dated): P-J38 fires BEFORE exp-046 —
minutes-class (measured 2.5 s/net, ~3 min wall), coexisting
with the in-flight H035 heavy per the P-N2..P-Q precedent,
while exp-046 is the 4 h heavy queued behind H035's landing +
adjudication. Bars: W-J38 ≥ 8/22, K-J38 ≥ 15/22 vs ent_bytes_b8.
Smoke: 22 frozen hand pins (pencil-verified; one pencil error
in the original HC-B pin caught and corrected BEFORE any run),
double-smoked 44 checks 0 fails, deterministic.

## P-J38 LANDED 2026-11-22 21:04 — K-J38 (0/22 wins, 22/22 unbeaten;
## bars recomputed first-hand from results-pj38.json)

**Registered run (the re-fire after the clean whole-mode crash),
clean:** exit 0; 318 checks 0 fails (smoke 26 + production 146 ×2
incl. P-DET byte-identical; P-BAG + P-RECON byte-equal +
certified 0 per net); results 1 + report 44 + run output 3 = 48
lines, gate ≤ 150. Provenance: the first fire crashed on a
whole-mode placement defect (no results written), fixed + all
three placement modes pinned (HC-I, dated), committed b03bb5d;
the re-fire is the run of record.

**Bars (recomputed):** wins 0/22, unbeaten 22/22 → **K-J38**
(K bar ≥ 15 met; W bar < 8 failed). P-CONST 14/14. No
sensitivity-flagged nets (margins −7 to −9 B).

**Attribution (first-hand):** G0 — the CONSTANT fit — is the
per-net optimum on ALL 22 fight nets; arm 3 (consecutive
indices) chosen 22/22, the full sparse-index enumeration
(T=10, combinatorial factor charged) strictly helped on 0/22;
the slicing choice varies (rows/rows/cols ×9, rows/cols/cols
×12, cols/rows/cols ×1) but buys nothing. L_best 14–19 B vs
ent_bytes_b8 7–11 B (1.64–2.14×). The mechanism is the P-Q law
at group scale: residual streams after ANY few-parameter fit
stay near-all-distinct (surprisal ≈ the values'), while the
scheme pays slicing + grid + family + coefficient + index
overheads; and the h0-dominance pattern (P-N4's h0, P-Q's
step-p1, P-J38's G0) holds across every total-bits objective
the programme has measured — the simplest predictor wins its
family and still loses to the generic entropy coder.

## The four-arm completion (the record's own continuation rule)

With arms 3–4 measured: **the weight-curve family is CLOSED ON
ALL AXES at toy scale** — (1) chosen orders die at the
permutation wall (P-W1); (2) perm-free gap signals live only in
value-sorted order, closed definitively (P-Q); (3) learned
slicing + consecutive indices loses by 7–9 B, G0-dominated
(P-J38); (4) learned slicing + sparse indices never helps
(P-J38). The mother-formulation's toy-scale map is COMPLETE:
every probed instantiation (H036/P-W, H037/P-N, H039/P-Q,
H038/P-J38) honestly closed. Lane PARKED, corpus preserved per
§13; the real-net leg (interior tiles, strip widths, offsets,
the alternating MIP at large n) remains corpus-gated = a
user-gated decision. The MF-1 certificate remains the standing
screen for that leg.

**Evidence-power clause (dated 2026-11-22, from MF-6's
granularity corollary):** the P-J38 null is exact as measured
(the fully-charged scheme loses 7–9 B on every net) and
overdetermined for the residual-drop mechanism — at the
measured granularity (n_g <= 6, whole-mode 10), a group's
maximum possible residual-surprisal drop (<= n_g log2 n_g <=
15.5 bits) sits below the per-group charged structure, so the
grouped fit mechanism could not have paid even under perfect
group structure. The lane therefore shows the scheme-as-charged
loses; the absence-of-structure claim rests on P-N1's
whole-bag census instead. No retraction; the record's
attribution gains this clause for any future reader weighing
what the toy leg could have detected.
