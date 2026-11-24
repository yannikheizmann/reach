# H036 — The weight-curve scheme: slice → order → fit g(index) → restore, the user's exact instantiation as its own preregistered lane

**Status:** REGISTERED 2026-11-23 (USER ADDENDUM, binding on read:
`oversight/USER-ADDENDUM-2026-11-23-weight-curve-scheme.md`; the
addendum's do-not-dilute clause is binding — this scheme is NOT a
member of the closed generic g(layer-index) families). §29 adversarial
scan LANDED + ADJUDICATED 2026-11-23 (background subagent + orchestrator
first-hand verification of the dangerous pair; one line in
`knowledge/frontiers/NOVELTY-SCAN-LOG.md`, ≥3 nearest works + exact
deltas below): lane verdict SCOPED-NOVEL — the synthesis slot is
unoccupied but is an assembly of published parts; every novelty claim
from this lane is written inside the perimeter below.
**P-W1 LANDED 2026-11-23** (see the landed section at the end):
the scheme as stated is DEAD at toy scale by the measured
permutation wall; the surviving cheap-curve signal is weight-
distribution structure (the quantile reading), available only via
value-sorted orders, which are not cheaply transmittable. **P-W2
LANDED 2026-11-23** (see the landed section at the end): the
headline question is answered NO — canonicalizing the parameters
does NOT make the weight sequence more curve-compressible (the
lex order is curve-neutral at 1.0 median on C7-only nets; the
improvement on removal nets is dead-unit DELETION), and POST-HOC
canonicity is not a curve-compression precondition (0/29; curves
cost a median 1.33× the canonical entropy floor). P-W3's
toy-scale measurement is closed (greedy = exact optimum); its
formalization leg remains, then the lane closes at toy scale.
**Goal property:** STORAGE (+ interpretability: an explicit curve
through the weights is a readable object). **Scale:** toy first (the
exp-024 trained corpus, the NOTE-8 preserved substrate), real-net
scale-up as the second axis. **Plain-language question:** *can we cut
each trained network's weight matrices into small pieces, arrange
those pieces in a clever order, store a simple curve through the
ordered pieces plus the order itself, and have that be smaller —
under certified function-level error — than storing the pieces
directly?*

## The scheme (the user's, verbatim-faithful; do not dilute)

1. **Slice**: every weight matrix broken into rows / columns / n×m
   sub-blocks — every piece a common shape, hence a point in a shared
   space (e.g., all columns of all layers of one net).
2. **Order**: a mathematically explicit, SOLVABLE problem that
   orders the slices so the sequence is easiest to approximate.
   Baseline orderer: greedy nearest-neighbor path. At least one
   optimization formulation with an optimality account
   (shortest-Hamiltonian-path / TSP flavor on a defined slice
   distance), with the greedy-vs-optimized gap MEASURED on the
   corpus: small gap = greedy provably near-optimal for these
   objects; large gap = ordering is doing real work.
3. **Approximate**: fit an explicit function g(index) → slice through
   the ordered sequence, families from simple to rich (polynomials
   in the index, few-knot splines, tiny MLPs); store g + the index
   per matrix (and per slice).
4. **Restore**: g at the stored indices + exact residual coding
   (P-M1/H031 integer packing) wherever exactness is claimed.
5. **Acceptance**: certified function-level error on the certified
   box vs parameter budget, ALWAYS against the per-slice
   entropy-coding baseline (the positive-trade question is exactly
   beating it), and against the degenerate lookup-table g (g =
   table; the baseline row everything must beat).

## The three preregistered probes (cheapest-first, exp-024 corpus)

- **P-W1 — the scheme as stated (approximate core).** Slice → order
  (greedy NN + one optimized orderer) → fit g per family → certified
  error vs budget curve, per net. The secondary question is the
  **bimodality** question: do SOME trained nets admit cheap curves
  while others do not, and can the cheap ones be predicted from
  cheap features?
  **Falsifier (pre-registered):** if no (orderer × g-family) pair
  beats per-slice entropy coding at matched budget on ANY corpus net,
  the approximate core is dead at toy scale — record, extend the
  H032 boundary law across the ordering axis, park. Both outcomes
  change the frontier map (kill/confirm a user-ordered lane).
- **P-W2 — gauge-fix BEFORE curve-fitting (the headline).** Align
  each layer's channels with the programme's own
  canonicity/gauge-correspondence machinery BEFORE slicing +
  ordering; re-run P-W1's winning configurations. **Headline
  question: does canonicalizing the parameters make the weight
  sequence more curve-compressible?** If yes: the first recorded
  POST-HOC instance of canonicity working as a *compression
  precondition* on an already-trained net — scoped against ILWP
  (arXiv:1907.06835), which owns the TRAINING-TIME ancestor (an
  inter-layer regularizer making weights predictable); the
  no-retraining canonical-form question is untested (the
  direct continuation of the adjudicated P7 canonical-form win,
  NOTE-8). If no: the P7 win is entropy-coupling, not
  curve-coupling — also a clean result. Either way publishable.
- **P-W3 — the ordering subproblem, formalized.** State the orderer
  as a defined combinatorial problem (objective: total path length
  under the chosen slice metric / a smoothness proxy of the
  resulting sequence), measure the greedy-vs-optimized gap on the
  corpus, and record whether ordering effort ever pays for itself in
  final bytes. The honest answer may be "greedy suffices" — recorded
  either way, per the addendum.

## Honesty rails (from the addendum, binding)

- The EXACT version of the scheme is expected measure-zero (same
  dimension-counting wall as P-M2) — acceptance is
  approximate-with-certified-error, or approximate + exact residual.
- Weight-space smoothness across DEPTH is the known weak point
  (parameter-space smoothness is weaker than functional smoothness);
  gauge-fixing (P-W2) is the designed counter; its success or
  failure is a result either way.
- The stored-index lookup table is the degenerate worst case (g =
  table): the baseline row that everything must beat.
- Relation to the NOTE-8 predictor-negative law (H032): the six dead
  families include the FIXED-index predictors (P2 position
  linear/bilinear). This scheme differs in the independent variable —
  the ordering is CHOSEN by an explicit optimization, not fixed by
  position/layer. The pre-registered question is exactly whether that
  ordering freedom is what the fixed-index families lacked. Prior
  evidence therefore predicts P-W1 likely fails UNLESS the ordering
  step carries real information — which is what makes it a genuine
  test rather than a demonstration; P-W2 is the twist that could
  flip it.

## Nearest prior work (§29 scan LANDED 2026-11-23; adjudicated —
## the load-bearing pair first-hand verified at the arXiv abstracts)

**The dangerous pair** (a hostile reviewer needs only these two
citations for an obviousness argument — all claims are written
inside the perimeter they leave open):
1. **ILWP** — Lee–Jeong–Bae, arXiv:1907.06835 (2019/2020): the
   *Smoothly Varying Weight Hypothesis* (weights vary smoothly along
   layers), video-codec-style inter-layer prediction, Laplace-
   QUANTIZED residuals entropy-coded, at matched accuracy, PLUS a
   training-time inter-layer loss that regularizes weights toward
   predictability. **Exact delta vs our scheme:** order is the GIVEN
   layer order (no slice permutation, no solved ordering problem);
   predictor is copy/shift-from-neighbor, not a parametric
   g(index); residual is lossy-quantized, never exact; no certified
   function-level error; the predictability intervention is
   TRAINING-TIME (P-W2's canonicalization is POST-HOC on the
   already-trained net — a different, untested question).
2. **Ram–Elad–Cohen**, arXiv:1210.3832 (IEEE TIP 2013): image
   patches as points, approximate shortest-Hamiltonian-path/TSP
   ordering with a greedy-NN construction, then 1-D smoothing
   along the ordered path. **Exact delta:** non-NN domain; local
   smoothing, not a stored parametric g; no residual coding, no
   rate accounting — the ORDERER mechanism itself is owned.

**Supporting occupancy:** SpliNet arXiv:2103.00301 + Diaz-Ibarra/
Sargsyan/Najm CMAME 2025 (spline/polynomial g(depth)→weights —
training-time parameterizations, no compression accounting);
SANE arXiv:2406.09997 (row-sliced tokens, natural order), RPG
arXiv:2501.11587, D2NWG arXiv:2402.18153 (slice+index-conditioning
saturated; none orders by a solved problem or fits g or codes
residuals or certifies); LayerMerge arXiv:2406.12837 + LayerFusion
(ACML 2021) — the per-net inter-layer-similarity variability is
already published, so **P-W1's bimodality question is framed
against it, never as new**; Delétang et al. arXiv:2309.10668 +
classical predictive coding (Elias 1955, two-part MDL) own the
general predict+residual-beats-entropy theory — cited, never
re-derived.

**Lane verdict: SCOPED-NOVEL.** The synthesis slot (solved
slice-ordering + explicit parametric g through ordered slices +
EXACT residual + certified function-level error on NN weights) is
unoccupied, but it is an assembly of published parts. **The
perimeter (binding on every novelty claim from this lane):**
(i) the orderer as a formalized, gap-measured problem (P-W3);
(ii) the explicit parametric g family (vs ILWP's copy-predictor);
(iii) exact-not-quantized residual coding (P-M1/H031); (iv) the
certified function-level error instrument (unclaimed in the
weight-space literature); (v) post-hoc canonicalization as
compression precondition (P-W2 — the no-retraining question).
Scan caveats to clear before any NOTE: NNiT's acronym (the
directive's "Neural Network in Training" gloss did not surface;
the confirmed 2026 NNiT = arXiv:2603.00180, width-agnostic), and
SpliNet/TiltDiff author confirmations.

## Binding conventions

- Entropy-coding baseline = row zero in every comparison (the
  broad-pivot directive, mandatory).
- Certified function-level error on the certified box = the common
  instrument (F-J's shared WP-H conventions).
- Probes are CHEAP (§28 rule 14): a falsifier firing is success; no
  infrastructure weeks.
- Heavy compute (if any probe needs it) queues behind exp-045/046
  per the CPU policy; slice/fit/greedy work is laptop-cheap and does
  not need the heavy slot unless measured otherwise.

## P-W1 LANDED (2026-11-23; audits/wp-pw1-weight-curve/, report.md)

Registered run 2 (412 checks, 0 fails, wall 55.8 s; run 1's
perm_bytes ln-vs-log₂ unit bug honestly preserved — its lone B1 hit
was the artifact, the re-run supersedes):

- **B1, the falsifier FIRES: the scheme as stated is DEAD at toy
  scale — 0/45 nets.** No (granularity × orderer × g-family)
  transmits a net in fewer bytes than the entropy baseline at
  certified ε ≤ 1/16 once the ORDER is charged. M1 measured: the
  permutation alone (⌈log₂(n!)⌉/8 = 7/8/11 bytes at n = 19/20/25)
  meets or exceeds the entire baseline floor (5–11 bytes). **The
  H032 boundary law extends across the ordering axis:** with side
  information charged, predict-then-residual does not beat entropy
  coding at matched certified error on ANY corpus net; the ordering
  freedom adds cost exceeding any gain it enables.
- **B2, the diagnostic: 25/45 nets** (16 trained, 9 random) show
  perm-free curve+residual < baseline at the gate (median ratio
  0.71 trained, 0.33 random). Mechanism pinned as parametric
  DISTRIBUTION modeling: the scalar arm's optimal order is the
  SORT, so g(index) is the empirical quantile function of the
  weight values; 24/25 wins at coarse budgets (b ≤ 3); zero arm-C
  (column) wins. NOT depth smoothness — random nets win MORE than
  trained. The gain is real but lives in the value-sorted order,
  which is not cheaply transmittable (decoder-side sorting of
  undecoded values is circular). Bimodality (16/36 vs 20/36) is
  real, framed against LayerFusion's published per-net variability;
  its predictor is the shape of the weight VALUE distribution.
- **B3, the P-W3 datum: greedy = exact optimum on both
  granularities** (scalar optimum is closed-form sorted, range-
  bound proof asserted in-run; columns exact by brute, greedy
  matches). "Greedy suffices" recorded per the addendum; ordering
  effort buys zero bytes at toy scale; P-W3's toy-scale question is
  CLOSED (what remains is its formalization as a definition + gap
  law — cheap).
- **P-W2's sharpened two-sided bar:** the B2 gain requires a
  value-sorted order; the canonical address order is NOT a sort,
  and P7's dead-unit removal strips the value multiplicity the
  quantile curve feeds on — so the sharpened null is that
  canonicalization does NOT unlock the quantile gain. Either
  outcome (curve-coupling or entropy-coupling of the P7 win)
  answers the lane's headline question — canonicity as a
  POST-HOC compression precondition, scoped against ILWP's
  training-time regularizer.

## P-W2 LANDED (2026-11-23; audits/wp-pw2-canonical-curve/, report.md)

Registered run (114 checks, 0 fails, wall 44.1 s; substrates
sha-pinned: pw1exec 878355d208103c24, p7exec b24933cac0f8358d;
the side-symmetric B-K1 accounting was fixed at draft review after
scratch — the curve arms reconstruct the canonical shape and pay
P7's side byte exactly like the canonical floor does; the scratch's
apparent "hit" was the unfair comparison, corrected BEFORE the run):

- **B-K1 (headline): ENTROPY-COUPLING-ONLY — 0/29** (22 nonconstant
  trained + 7 nonconstant random). No canonical-address-order arm
  beats both baselines; the canonical curve arm never even beats
  the raw canonical floor (0 strict, 3 ties, median 1.33× WORSE).
  **Canonicity is NOT a compression precondition for curves at toy
  scale; the P7 win is entropy-coupling (dead-unit removal), not
  curve-coupling.** The ILWP-scoped perimeter point (v) — POST-HOC
  canonicalization as the predictability intervention — is
  measured dead at toy scale.
- **B-K2 (the addendum's question, direct): NO — and the mechanism
  is clean.** Median addr_can/addr_orig = 0.667 overall, but on
  the 9 C7-only nets (no removals, identical param count) the
  ratio is exactly 1.0 at the median (spread 0.88–1.11): reordering
  alone makes the sequence NO more curve-compressible; the removal
  nets (0.596 median) show the effect is entirely dead-unit
  DELETION. Survival readout: 10/11 of P-W1's nonconstant B2
  winners keep the quantile gain under canonicalization (side byte
  charged).
- **B-K3: the free canonical (lex) order captures little of the
  quantile structure** (median sort_can_noperm/addr_can = 0.9, min
  0.29) — and the sorted order stays behind the unwaivable
  permutation wall (P-W1 B1).
- **Both frozen P-A predictions confirmed** (B-K1 fails everywhere;
  B-K2 ≈ 1 on C7-only nets, removal nets driven by multiplicity
  loss); P-B did not fire.

**Lane consequence:** the toy-scale boundary law is now closed on
every measured axis — chosen orders (permutation wall), canonical
free orders (lex order curve-neutral; curves lose to the canonical
floor), granularity (columns dead) — and the one surviving
mechanism (sorted/quantile) is provably locked behind the
permutation wall. Remaining: P-W3's formalization leg (definition
+ gap law, cheap — the gap datum is banked), then the lane closes
at toy scale with the scale-up leg queued on real-corpus
availability.

## P-W3 LANDED — and with it the lane CLOSES at toy scale (2026-11-23; audits/wp-pw3-orderer-formalization/note.md)

P-W3 is the formalization leg: the ordering problem defined as
the SHORTEST-HAMILTONIAN-PATH (open TSP) instance on L1 slice
distances; the SCALAR CASE PROVED CLOSED-FORM (sorted attains the
range lower bound — triangle inequality + telescoping, the note's
§2 theorem, asserted in the P-W1 executor's smoke); the vector case
exact by brute/Held–Karp at corpus widths. The gap law RECORDED
from the registered P-W1 datum: L_greedy/L_opt = exactly 1.0 in
all 90 instances (45 nets × both granularities) — "greedy
suffices", and ordering effort buys zero bytes. Consequence: the
scheme's failure is relocated to its true locus — the orderer is
solved, the ordering freedom's TRANSMISSION cost is what kills the
scheme. **The H036 lane is now CLOSED at toy scale**: P-W1 (the
scheme as stated: dead, permutation wall + granularity wall, with
the quantile mechanism pinned), P-W2 (canonicity: NOT a
curve-compression precondition; lex order curve-neutral; P7 win =
entropy-coupling), P-W3 (orderer formalized, gap law 1.0). The
scale-up leg is QUEUED on real-corpus availability (the note's §5);
no scale-up claim is made from the toy corpus.

## DATED SCOPING CLARIFICATION 2026-11-22 (critic advisory, recorded):
## the permutation-transmission wall is ORDER-CARRIED-specific

The P-W1/P-W3 kill statement — the ordering freedom costs
⌈log₂(n!)⌉/8 bytes to transmit and that charge meets/exceeds the
entropy floor — applies ONLY to the ORDER-CARRIED variant (any scheme
that transmits a solved slice ordering, reorder+delta/path encodings
included). It does NOT cover:

- **the MODEL-CARRIED lanes** (F-J's predictor families), whose
  acceptance frame is bits(labelᵢ) + bits(residualᵢ) + amortized
  size(g) < per-weight entropy-coding baseline, with labels priced
  as the surprisal of the slice under g (arithmetic coding under a
  learned model). The P-W1/P-W2 toy results (single-net simple
  curve fits, 0/45) are evidence about tiny operators only, not
  about corpus-trained neural predictors.
- **the per-net joint optimization lane (H037, USER ADDENDUM-2)**:
  slice addresses are architecture constants, NO ordering is ever
  transmitted — the wall cannot arise there by construction.

The three instantiations (P-W order-carried; F-J amortized
model-carried; H037 per-net) are mutually independent tests and their
results are never merged.

## DATED NOVELTY-SCOPE REVISION 2026-11-22 (critic delivery; the
## external formulation agent's survey, citations verified
## first-hand at the arXiv abstracts this window; §13 — scope
## shrinkage RETITLES, never deletes)

The lane's §29 scan missed the CLOSEST prior art — the
neural-representations-of-neural-networks family:

1. **NeRN** — Ashkenazi et al., ICLR 2023, arXiv:2212.13554:
   a coordinate per convolution kernel, a predictor network
   mapping coordinates → weights (smoothness-constrained), and
   (per the survey, §3.1/§3.3/Appendix D) kernel REORDERING via
   a TSP formulation with explicit permutation-overhead
   discussion.
2. **SBS** — Xie–Li–Kang, ICONIP 2025, arXiv:2509.07373:
   unidirectional ordering-based smoothing improves
   coordinate-based weight prediction.
3. **PQF** — Martinez et al., CVPR 2021 Oral, arXiv:2010.15703:
   network-preserving permutations searched to make layers
   easier to compress, + codebook/annealed-quantization
   approximation with an explicit rate–distortion connection.

**RETITLED LANE VERDICT: the slice-order-fit FORMULATION is
ANTICIPATED-BY (NeRN/SBS/PQF) — this lane is NOT the first
slice-order-fit formulation. The scan perimeter's points (i)
the orderer mechanism and (ii) the explicit/learned
g:coordinate→weights are OCCUPIED.** The MEASUREMENTS
(P-W1/P-W2/P-W3: the permutation wall, lex-order
curve-neutrality, the greedy-suffices gap law, the quantile
mechanism and its non-transmissibility) stand unchanged —
corpus measurements of the user's exact instantiation, not
novelty claims.

**Surviving open deltas (binding perimeter for any future claim
in this family, from the ingested formulation doc
research_two/joint-slicing-ordering-sparse-index-approximation.md
§3):** (a) JOINT slicing + sparse-index selection — the slicing
itself encoder-chosen (unexplored here, unresolved in the
literature per the doc + this window's scan); (b) the TOTAL-BITS
objective — g, slicing instructions, index range/precision, and
residuals in ONE description length (the neighbors never
account bits); (c) EXACT residuals + CERTIFIED function-level
error standards (all three neighbors are lossy,
accuracy-accepted). The joint half is registered as H038
(embryonic). Standing query families added to the §29 cadence:
"neural representations of neural networks", "weight-space INR".
