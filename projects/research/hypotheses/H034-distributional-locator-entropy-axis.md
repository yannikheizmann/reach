# H034 — The distributional query axis: does the compiled locator's cost drop under the net's own training distribution, and how close to the entropy floor?

**Status:** REGISTERED 2026-11-22 (embryonic; scan cleared, `knowledge/frontiers/NOVELTY-SCAN-LOG.md` 2026-11-22 entry). **PROBED AND ADJUDICATED
same day (audits/h034-distributional-locator/, skeleton c3c44e1 +
dated pre-run correction e83eddb — the walk-based count definition
was circular, fixed to direct partition membership before the run;
executor + registered run 984c482; adjudicated first-hand at the
machine record). VERDICT: MIXED — both frozen bars fail, and the
axis is CLOSED at this scale.**
- **W-DIST fails, 6/22** (bar ≥ 11): the registered attribution
  columns show all six hits are STRUCTURAL, not distributional —
  the greedy comparison tree beats NOTE-7's slab locator at small
  n_B (median n_B = 6; e.g. 10.1 vs 17.0 ops on bump-a0-s1) ALREADY
  UNDER UNIFORM WEIGHTS. Pure rewiring gain 0/22 (median
  E_gt/E_gu = 1.0008 — training-weighted trees are marginally
  worse); distribution discount on NOTE-7's own structure: median
  E_At/E_Au = 1.000 exactly (9/22 sub-bar microscopic discounts,
  never approaching the 25% bar).
- **W-NULL fails, 16/22** (bar ≥ 18): the entropy-ratio prong fires
  0/22 for a partition-GEOMETRY reason (cell areas unequal:
  H_unif < log₂ n_B on 22/22, plus zero-mass sliver cells), while
  the training mass matches the AREA mass to 0.038 bits median —
  make_task is uniform by construction, exactly the skeleton's
  self-prediction. **The plain-language answer: knowing which
  inputs the net gets asked about buys NOTHING here — the training
  distribution carries no skew beyond partition geometry. The axis
  could only open with manifold-concentrated training data (an
  honest real-net scoping note, not a toy-scale claim).**
- **The compute win survives unchanged** (NOTE-7's record intact):
  the locator beats the forward pass on 22/22 (median greedy-tree
  16.4 ops vs forward-pass median 33); the entropy floor law held
  on every tree (E[tests] − H ≥ 0, median slack ≈ 0.5 bits).
- **Batch-noted residual (rule 24, no new probe):** the slab
  locator is structurally suboptimal on 6/22 nets at small n_B —
  a greedy comparison tree dominates it there under either
  weighting; NOTE-7's win magnitude has structural headroom.
**Goal property:** COMPUTE (exact, per-query-identical answers). **Scale:** the
trained toy corpus (22 certified-nonconstant nets), real-net aspiration.
**Plain-language question:** *if you know which inputs a trained network
actually gets asked about — its own training data — can its exact compiled
query structure answer typical questions in far fewer exact operations than
its worst-case structure, and how close to the information-theoretic floor
does it get?*

## The insight

NOTE-7's one confirmed compute win — the compiled cell-decomposition
locator (15.12 expected exact ops vs the forward pass's 24.0, 28/28) —
was priced worst-case-uniform. The classical entropy-optimal
point-location results achieve expected probe cost H + O(√H) under a
KNOWN query distribution (Arya–Malamatos–Mount–Wong). Trained nets on
data manifolds have no reason to be uniform over their certified
partitions: the training distribution concentrates mass on few cells,
and the entropy-optimal rewiring exploits exactly that skew. The
distributional axis was never priced anywhere in the programme's
record. The honest declared distribution is the net's own training
data (census.py's frozen task data — the empirical distribution over
those exact points, which is exact, not sampled).

## The cheap falsifier (probe design)

For each of the 22 nets: (i) import the certified cell partition and
NOTE-7's op-accounting conventions VERBATIM (never re-derived); (ii)
two declared query distributions — uniform on B, and the empirical
training-data distribution (cell probabilities = exact counts of the
frozen task points per cell); (iii) build the greedy probability-
weighted (entropy-style) comparison locator under each distribution;
(iv) measure expected exact ops/query against three references:
NOTE-7's worst-case locator figure, the forward-pass figure, and the
entropy floor H(cells).

**Bars (frozen before the run, both ways honest):**
- **W-DIST registers** iff expected-ops improvement ≥ 25% vs NOTE-7's
  locator figure on ≥ 11/22 nets under the training distribution.
- **W-NULL registers** iff the cell distribution is near-uniform
  (entropy ratio H(cells)/log₂(ncells) ≥ 0.9, or W-DIST fails) on
  ≥ 18/22 — itself a datum: trained toy nets' cell mass is
  uniform-class, and the distributional axis is closed at this scale.
- Between: MIXED with exact numbers.
- CPU: minutes-class, one process, nice 19 (heavy slot untouchable).

## Nearest works (≥3, exact deltas; scan-cleared)

1. **Arya, Malamatos, Mount & Wong, "Optimal expected-case planar
   point location" (SICOMP 2007)** — OWNS: O(H + √H + 1) expected
   query time, O(n) space, for subdivisions with given cell
   probabilities. DELTA: asymptotic structure theorem, not a
   measurement; we apply the weighted-locator principle to TRAINED
   nets' certified partitions with exact op accounting and ask
   whether the skew exists at all.
2. **Collette, Dujmović, Langerman et al. (2009–2012) + Iacono–
   Mulzer static optimality (2012)** — OWNS: general-subdivision
   entropy bounds in the linear decision tree model; the no-distribution
   static-optimality variant. DELTA: same class of theorem; the
   static-optimality route (weights from the query sequence itself,
   no declared distribution) is noted here as a variant, unpriced.
3. **Our NOTE-7 compiled locator (audits/wp-…; the frozen op
   accounting)** — OWNS: the worst-case exact-ops pricing of the
   compiled locator on this corpus. DELTA: this probe adds the
   distributional axis to that record — the axis its own text leaves
   open.

## What the outcome changes

Upgrades the programme's only confirmed compute win from worst-case
to distribution-relative (frontier-map row), or registers that
trained toy nets' cell mass is uniform-class (a datum about what
training does to the partition, closing the axis at this scale).

## Standing riders respected

Sampled supports never ground laws: the training-data cell
probabilities are EXACT counts over frozen points, not samples; the
locator's op accounting imports NOTE-7's conventions; identity ≠
cost; POOLING BAN (per-net results, no pooled aggregates beyond
reported medians).
