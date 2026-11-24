# H037 — Per-net joint (g, structure) optimization: does a single trained net's tensor have real internal redundancy that an exact per-net decomposition can beat the entropy floor?

**Status:** REGISTERED 2026-11-22 (USER ADDENDUM-2, binding, effective on
read: `oversight/USER-ADDENDUM-2026-11-22b-pernet-joint-optimization.md`;
scan-cleared same day, `knowledge/frontiers/NOVELTY-SCAN-LOG.md`).

**Plain-language question (rule 22):** given ONE trained network, can an
optimization that JOINTLY finds (1) a function g and (2) the way the
net's matrices/slices are presented to g — slice addresses being
architecture constants, NOTHING ordered is ever transmitted — recover
every weight slice exactly (or with small exact residual) at fewer
total bits than entropy-coding the raw tensor, at the certified
function-level error boundary? **Goal property: STORAGE. Scale: the
frozen exp-024 cohort (toy nets), per-net single-object MDL.**

## Why this is a THIRD, distinct instantiation (the no-merge rule)

- **NOT the P-W curve lane (H036, refuted at toy scale):** there the
  scheme TRANSMITTED an order — the permutation wall
  (⌈log₂(n!)⌉/8 bytes) met the entropy floor and killed it. Here NO
  ordering carries information: addresses are architecture
  constants, known for free. **The P-W1 kill does NOT speak to this
  lane.** (Critic-scoped 2026-11-22: the permutation-transmission
  wall is a property of the ORDER-CARRIED variant only; the
  MODEL-CARRIED lanes — amortized predictors of F-J, and this
  per-net lane — charge no order bits.)
- **NOT the F-J amortized-predictor lanes:** there g's cost is
  amortized over a corpus and the acceptance is
  bits(labelᵢ)+bits(residualᵢ)+amortized size(g) < per-weight
  entropy baseline; the corpus-trained-predictor frame. Here g's
  FULL description cost is paid by this ONE net ("one-time
  optimization overhead") — no amortization illusion: the win must
  come from real internal redundancy of the trained tensor.
- **Results are never merged across the three instantiations.**

## The user's acceptance standard (verbatim governance)

L = bits(g) + bits(labels) + bits(residuals) < the entropy-coding
floor of the raw tensor, at the certified function-level error
boundary. A NULL ACROSS ALL FOUR PROBES IS ITSELF the honest close
of the per-net scheme (single-net weights entropy-compressible but
not structurally self-compressible beyond dead/duplicate
degeneracies).

## Registered probes (cheapest first; P-N1 fires first — its
machinery exists)

- **P-N1 (exact motif census).** Byte-identical duplicate
  rows/columns/blocks ACROSS the whole net (cross-LAYER, not just
  per-level — the dupe/dead machinery so far ran per-level):
  census of exact repeats, motif extraction,
  L = motifs + addresses(free) + 0 residual. Baseline: the
  imported entropy floor at the exact gate (ent_bytes_b8, err = 0).
  Expected small payoff (dupes exist, mostly degenerate) — this is
  the exact-form floor of the scheme.
- **P-N2 (near-duplicate clusters).** Motifs with small EXACT
  deltas packed via P-M1/H031; cluster slices under an exact
  similarity metric; store templates + exact per-instance
  corrections. Question: does cross-layer near-repetition survive
  exact accounting?
- **P-N3 (rank-r + sparse, certified).** Per net: rank-r rational
  factors + sparse exact residual, r swept; acceptance at the
  certified function-error boundary vs total bits. Nearest prior
  art (scoped in the scan): Deep Compression codebook clustering
  and ECSQ; the delta = synthetic/executable g, exact residuals,
  certified function error, exact arithmetic at toy scale.
- **P-N4 (learned single-net compressor, control).** Tiny g trained
  on this net alone, g's parameters counted in L; expected to fail
  at toy scale (overfit ≈ no gain) — the honest control separating
  "structure exists" from "g can be found cheaply".

## Honesty rails

- Positive trade = L < entropy floor at MATCHED certified error on
  the given net; both bars frozen before any run; either direction
  reported honestly (§18/§28).
- Exact arithmetic throughout; toy corpus first; scaling curve iff a
  sign of life.
- §29 scan BEFORE promotion (done at registration; re-scan before
  any scale-up).

## P-N1 LANDED — K-N1 (audits/pn1-exact-motif-census/; 2026-11-22;
## executor exit 0, 247 checks 0 fails, P-DET byte-identical)

**Plain-language answer: NO.** Do trained nets contain byte-identical
repeated slices (rows/columns/bias vectors at free architecture
addresses) that a motif lookup can store cheaper than entropy coding?
On the frozen exp-024 cohort: **ZERO byte-identical whole-slice
repeats** — the census found k = n on EVERY one of the 36 trained
nets (all transmitted slices distinct, both presentation axes, all 8
axis combinations). The scheme's exact-form floor therefore pays the
near-full raw price for the motif table PLUS label bits PLUS header:
L_ent = 24–30 bytes vs the imported b=8 entropy floor ent_bytes_b8 =
7–11 bytes — **0/22 wins, 22/22 unbeaten; the K bar (≥ 15/22)
fires.** Even the table-entropy context (motif values entropy-priced
under their own distribution: 15–19 bytes) stays far above the
baseline — the baseline's edge is that it prices the WHOLE tensor's
value distribution; with no repeats there is no structure for the
motif scheme to amortize against it.

**Mechanism (the H032 L2 law's exact-form face):** with k = n the
motif table IS the tensor (raw-priced), so L ≈ raw + labels +
overhead > raw > entropy floor. A win requires real repeats; the
trained tensors have none at whole-slice granularity — consistent
with the byte-canonical P7 line (function-level dupes exist after
canonicalization, but the RAW trained tensor is repetition-free at
slice granularity).

**Lane consequence:** per the frozen §3, a K does NOT close the
lane — the burden shifts to **P-N2 (near-duplicate clusters + exact
packed deltas)**, whose question is now sharp: with ZERO exact
repeats, can NEAR-duplicate slices (small exact rational deltas)
still beat the entropy floor? The relevant owned law: H032's
radius-cliff ρ_be ≈ (2^{H_marg}−1)/2 — at these tensors' marginal
entropy the exact-delta radius is likely tiny; P-N2 measures it.
Also queued: P-N3 (rank-r + sparse certified), P-N4 (learned
single-net control). A null across all four = the addendum's honest
close. No-merge rule: this result speaks ONLY to the per-net
instantiation.

## Dated nearest-works amendment 2026-11-22 (critic delivery;
## scan-gap closure reaches this lane's P-N4 arm; NO bars change)

The critic-supplied scan (external formulation agent; verified
first-hand) found NeRN (ICLR 2023, arXiv:2212.13554) — a
predictor network mapping kernel coordinates → weights, trained
per net — which is the NEAREST PRIOR for this lane's P-N4
(learned single-net compressor control) arm; SBS (ICONIP 2025,
arXiv:2509.07373) is the direct refinement. Deltas that keep the
arm honest (and its expected null informative): NeRN never
accounts total description length (predictor size reported
separately from any residual/entropy accounting); it is lossy
with accuracy acceptance (P-N4's residuals are exact and
byte-equal); it never compares against the tensor's own entropy
floor at certified function-level error. P-N1 (exact motif
census), P-N2 (near-duplicate clusters), and P-N3 (rank-r +
sparse) are different mechanism families (table/cluster/linear-
algebra — the Deep Compression, ECSQ, and GreBdec/CALDERA/SLTrain
scans own their neighborhoods) and are unaffected. The addendum's
ladder, bars, and the no-merge rule are UNCHANGED; the standing
query families ("neural representations of neural networks",
"weight-space INR") are part of any future scan before a scale-up
of this lane.

## P-N2 LANDED 2026-11-22 20:38 — K-N2 (rung 2/4 null; bars
## recomputed first-hand from results-pn2.json)

**Registered run, clean:** pass1 406.8 s; smoke 11 checks 0
fails; 303 controls 0 fails; P-DET byte-identical double-run;
output gate results+report = 46 lines ≤ 150.

**Bars (recomputed from the machine record, not the report's
verdict line):** wins 0/22 (W bar ≥ 8 fails), unbeaten 22/22
(K bar ≥ 15 fires) → **K-N2**. Baseline cross-check: every net's
stored ent_bytes_b8 matches the imported wph row-zero record
(0 mismatches).

**The measurement:** L_floor 17–22 B vs ent_bytes_b8 7–11 B —
ratios 2.0–2.57 (median 2.34). The near-duplicate signal is REAL
but structurally insufficient: every net's slices form exactly
k = 3 distinct clusters, and clustering buys 7–8 bytes against
P-N1's exact-motif floor (24–30 → 17–22) — but representative +
cluster-label + delta pricing never reaches the entropy floor on
any fight net. Attribution is empty on BOTH arms: pure-equality
wins [] (consistent with P-N1's k = n census — no byte-identical
representative+labels scheme ever suffices) and near-duplicate
wins [] (packed deltas never close the gap).

**Honesty note (recorded against the registration's wording):**
the executor prices residual deltas by EMPIRICAL SURPRISAL, not
the registration's literal "P-M1 packed deltas" — the surprisal
pricing is GENEROUS to the scheme (a real packed-delta codec
would price ≥), so the K verdict is strengthened, not weakened,
by the deviation.

**Consequence:** rung 2/4 null. Burden → P-N3 (fired on this
landing; landed K-N3 in the next section).

## P-N3 LANDED 2026-11-22 20:38 — K-N3 (rung 3/4 null; bars
## recomputed first-hand from results-pn3.json)

**Registered run, clean:** pass1 5.4 s; smoke 8 checks 0 fails;
228 controls 0 fails; P-DET byte-identical; output gate 44 ≤ 150.

**Bars (recomputed):** wins 0/22, unbeaten 22/22 → **K-N3**;
baseline cross-check 0 mismatches.

**The measurement:** L_floor 14–18 B vs ent_bytes_b8 7–11 B —
ratios 1.64–2.0 (median 1.9); the ladder's BEST exact floor
(sparse value-coding of the exact residual beats clustering and
motif tables), yet still ≥ 1.6× short everywhere.
**Degenerate attribution (split-reported per the frozen
registration):** 20/22 fight nets choose PURE-SPARSE (r_vec =
[0,0,0]), 2/22 take rank 1 on one matrix ([1,0,0]), 0 pure-rank.
The optimizer's own r = 0 choice is the measured confirmation of
the same-window pre-run PCA-certificate amendment (skeleton,
dated 2026-11-22): the Eckart–Young tail at small r exceeds what
the basis bits buy on these tensors — rank structure is
worthless at toy scale under exact-arithmetic pricing, and no
future run needs to re-derive that screen.

**Consequence:** rung 3/4 null. The ladder's outcome now rests
entirely on P-N4 (the learned-predictor control), FIRED 20:40.
If P-N4 also lands K, the addendum's honest close of the per-net
scheme fires (consolidated record + park; corpus preserved).

## P-N4 LANDED 2026-11-22 20:39 — K-N4 (rung 4/4 null; bars
## recomputed first-hand from results-pn4.json)

**Registered run, clean:** pass1 7.0 s; smoke 19 checks 0 fails;
239 controls 0 fails; P-DET byte-identical double-run; output
gate 45 ≤ 150.

**Bars (recomputed):** wins 0/22, unbeaten 22/22 → **K-N4**;
baseline cross-check 0 mismatches. **Attribution:** h0_floors =
22 — the CONSTANT predictor beat every learned arm
(scalar-address h ∈ {1,2,4}, one-hot h ∈ {1,2}) on every fight
net; zero_residual_floors = 0 — no learned arm achieved an exact
fit. L_floor 13–18 B vs ent_bytes_b8 7–11 B = 1.55–2.0× (median
1.80) — the ladder's closest floor (h0 ≈ the residuals around a
constant), yet still ≥ 1.5× short everywhere. The pre-run
c-invariance finding is confirmed by the machine: h0 is
structurally baseline + overhead and only the learned arms could
win — and none ever did, at honest parameter pricing.

## THE HONEST CLOSE (USER ADDENDUM-2's own bar, binding)

**All four rungs landed null: P-N1 K-N1 (exact motifs, L 24–30 B),
P-N2 K-N2 (near-duplicate clusters, 17–22 B), P-N3 K-N3 (rank-r +
sparse, 14–18 B), P-N4 K-N4 (learned predictors, 13–18 B) — vs
ent_bytes_b8 7–11 B; 0/22 wins and 22/22 unbeaten on EVERY rung;
every floor ≥ 1.5× the entropy floor.** Per the addendum's
binding words, "a null across all four = the honest close of the
per-net scheme": the per-net joint (g, structure) scheme CLOSES
at toy scale. The permanent content the ladder measured: the
trained toy cohort's tensors carry NO amortizable exact structure
in any probed family — no byte-identical whole-slice repeats
(P-N1), near-duplicate structure real but insufficient (P-N2),
rank worthless under exact-arithmetic pricing (P-N3, the adopted
PCA certificate explains why), learned predictors dominated by
the constant at honest prices (P-N4). The exact-floor ladder
(24–30 → 17–22 → 14–18 → 13–18 B) bounds ALL probed per-net
exact decompositions above the entropy floor at this scale. The
corpus is preserved. The lane is PARKED (findings frozen per
§13); any real-corpus scale-up is a NEW user-gated decision (the
addendum's close is at the registered scale).
