# H039 — The position-blind formulation: sorted-bag quantile compression (USER ADDENDUM-3, the purest instantiation)

**Status:** REGISTERED 2026-11-22 (USER ADDENDUM-3, binding on
read: `oversight/USER-ADDENDUM-2026-11-22c-position-blind-quantile.md`;
§29 scan landed same day, `knowledge/frontiers/NOVELTY-SCAN-LOG.md`).
Probe P-Q prereg frozen: `audits/pq-sorted-bag-quantile/skeleton.md`.

**Plain-language question (rule 22):** if we sort one trained
net's weights into a list and let a short formula — a few-number
quantile curve — predict each weight from its rank position,
storing only the formula and the exact leftover errors, does that
ever take fewer bits than the best generic way of storing the
sorted list itself (gap coding)? **Goal property: STORAGE. Scale:
toy (the frozen exp-024 cohort), per-net.**

## The fourth instantiation (result-disjoint)

The addendum supersedes the structural readings: architecture
position plays NO role. P-N1..P-N4 (H037) all used architecture
positions as the coordinate; P-Q is position-blind — the object is
the sorted multiset of ALL of one net's b=8 quantized weights, and
the near-free coordinate is rank in sorted order. Results are
never merged with H037's ladder (different object, different
baseline: gap-entropy of the identical bag, both sides encoding
exactly the bag — the comparison is airtight because the position
payload is out of scope on BOTH sides by construction; the P-W1
permutation wall cannot arise and is not smuggled back). The
rationale is from the record, not hope: the surviving quantile
signal of the H036 experiments (25/45 nets; 10/11 under
canonicalization) is exactly this structure announcing itself,
and the order-payload that killed the curve lane is eliminated by
construction.

## Acceptance (the addendum's, binding)

Total bits (Q + residuals + count, all constants priced) <
gap-entropy bits of the same sorted multiset. Win bars (frozen in
the prereg): W-Q ≥ 8/22 fight nets; K-Q ≥ 15/22 unbeaten. A win
at toy scale = the programme's first storage-positive candidate
(reported with its strict symmetric accounting); a null = the
definitive close of the position-blind scheme.

## Nearest prior work (§29 scan 2026-11-22; ≥3 works + deltas)

1. **Rissanen 1978, two-part MDL** (and the MDL line through
   Barron–Rissanen–Yu 1998; Grünwald's survey): owns the FRAMING —
   model + residuals, parameters on a discretized grid, minimize
   L(H) + L(D|H). The P-N4 declared-grid discipline is literally
   Rissanen's discretized θ-grid. Delta: no one in this line asks
   the per-net sorted-weight-bag question against a gap-coder
   baseline with byte-exact lattice round-trip; the MECHANISM is
   classical and NOT claimed — the empirical question is the
   probe.
2. **Semi-static / two-pass arithmetic coding with fitted
   parametric models** (the classical textbook pattern — e.g.
   Witten–Neal–Cleary-style two-pass statistics coding; "On
   Statistical Data Compression"): owns "fit a model, transmit
   it, code residuals under it". Delta: models are histograms or
   simple parametric densities over SYMBOLS, never quantile
   functions of sorted bags at rank-coordinate u = i/(N+1), and
   the baseline there is not gap-coding of the sorted multiset.
3. **The entropy-coding weight-compression family**: Deep
   Compression (Han et al. 2016, Huffman on the weight
   distribution); Entropy-Constrained Training (2018); EPR
   (2020); VBQ (2022); CERWU (2025); EntroPack (2026); Neural
   Weight Compression (2026) — which even trains QUANTILE
   PARAMETERS of its entropy model. All: position-carrying
   weights, amortized/learned entropy models, lossy with
   accuracy acceptance. Delta: P-Q is per-net, position-blind
   (the sorted bag), exact (byte-equal round-trip of the bag),
   and adjudicated against the gap coder of the identical bag.
4. **Gap/delta coding of sorted integer lists** (classical in IR
   inverted-index compression — the baseline side): owns "sorted
   integers are best coded by their gaps". Delta: that line's
   object is document-id lists, not weight distributions, and it
   never asks whether a parametric quantile model beats the gap
   statistics on the same bag.

**Scan verdict:** the mechanism is CLASSICAL (two-part MDL +
semi-static residual coding + entropy-coded weight distributions
— all owned); the specific per-net position-blind question
(few-parameter quantile function + exact lattice residuals vs
the gap coder of the identical sorted bag, byte-equal, at the
certified b=8 boundary) has NO found occupant; P-Q is registered
as an EMPIRICAL acceptance test inside that perimeter, with no
mechanism-novelty claim.

## Honesty rails (frozen in the prereg)

Byte-equal bag round-trip (P-RECON); Q's parameters priced at
the P-N4 declared-grid discipline (floats only on declared
compute paths); symmetric accounting (the same integer-surprisal
coder prices the scheme's residuals and the baseline's gaps; the
generosity is declared and symmetric, with a strict symmetric
accounting reported alongside so no generous win can be claimed
alone); the lookup control recorded (no win by construction,
verified); a null is the definitive close per the addendum's own
words.

## P-Q LANDED 2026-11-22 20:51 — K-Q (0/22 wins, 22/22 unbeaten;
## bars recomputed first-hand from results-pq.json)

**Registered run, clean:** exit 0; 175 checks 0 fails (smoke 25
frozen pins + production 150 incl. the P-DET double-run);
results 1 + report 45 + run output 3 = 49 lines, gate ≤ 150.
Provenance note (batch item): the first background fire died
outputless (a wrapper/exec interaction: exit 1, zero bytes, no
crash file, no results); the registered run is the immediate
foreground re-fire of the same committed executor (bd34fa3),
correct redirect filename.

**Bars (recomputed):** wins 0/22, unbeaten 22/22 → **K-Q**
(K bar ≥ 15 met; W bar < 8 failed). Lookup control 0 wins
(P-GAPNEST clean). P-CONST 14/14 const tags reproduced. Strict
accounting: 0 strict wins (nothing to invert). Baselines 0
mismatches.

**Attribution (first-hand):** the scheme loses by a UNIFORM 2–3
bytes on every fight net. The best arm is step-p1 on 21/22
(mixture m-1 on one) — the flat one-piece quantile ≈ the bag
mean, this lane's exact analogue of P-N4's h0 dominance: within
every declared family the simplest arm is the family's best, and
it still loses. The mechanism: at N ≈ 19–25 with 18–25 distinct
values, the residual stream after ANY few-parameter quantile fit
remains nearly all-distinct — its surprisal ≈ the values' own —
while the scheme additionally pays param bits + choice bits; the
baseline's gap stream concentrates (repeated small gaps → large
denominator). The information is in the VALUES (MF-3's
well-posedness corollary in action): the near-free sorted
coordinate moves nothing.

**Context (recorded, not barred):** L_gap itself sits 1.45–1.86×
above ent_bytes_b8 (7–11 B) — the generic coder of the sorted
bag is also above the entropy floor at this scale; the scheme's
floor (14–19 B) is 1.7–2.0× the entropy floor, inside the
per-net ladder's band (P-N4: 13–18 B).

## THE DEFINITIVE CLOSE (USER ADDENDUM-3's own bar)

Per the addendum's binding words, "a null = the definitive close
of the position-blind scheme": the position-blind scheme — 1×1
slicing, sorted free order, few-parameter quantile function +
EXACT lattice residuals — CLOSES at toy scale. The purest
instantiation of the mother-formulation (all weights as one
sorted bag, the position payload out of scope on both sides by
construction) carries no amortizable quantile structure at this
scale: the airtight bag-vs-bag comparison ran with both sides
priced by the identical generous surprisal machinery (strict
symmetric accounting reported alongside), and the generic gap
coder won every net. Result-disjoint from P-N1..P-N4
(architecture-addressed) and from the H036 curve lane (explicit
g(layer-index)): with P-Q's close, EVERY instantiation of the
mother-formulation probed to date is honestly closed at toy
scale. The unprobed half is the joint (slicing, sparse-index)
selection — H038, embryonic, real-corpus-gated. Corpus
preserved; lane parked per §13.
