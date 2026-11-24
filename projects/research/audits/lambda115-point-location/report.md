# λ115 (unit 131) — W4-4 SEED TEST: point-location exact evaluation — closing the wave-1 E2 debt (H024 candidate)

Status: **COMPLETE (PROVISIONAL under §28) — BAR-WIN FIRES** —
preregistration frozen at commit 11dda74 BEFORE any implementation or
run; results layer added 2026-11-21 evening after the registered run
(228s CPU, all 40 nets, 52,185 queries, 0 gate violations). The
orchestrator adjudicates with first-hand re-verification; the §29
first-hand novelty re-audit (compiled-evaluation terminology variants)
is owed by the wave-filter before any FINDING is registered. Read-only
on the repo EXCEPT this directory.

## 0. Prompt-fidelity / garble check (λ100/λ101 lesson; recorded per the task spec)

No material garbles. Three interpretation notes, resolved and frozen
here BEFORE any run:

1. **"(b) the region-table linear scan" is ambiguous.** Reading 1 (the
   one adopted as PRIMARY): the point-location representation is
   "(structure, per-cell affine table)" (λ107 W4-4, quoted by the
   prompt); the naive use of that table is a LINEAR SCAN over the cell
   entries — per cell, test its half-plane constraints until failure;
   first containing cell wins; evaluate its affine term. Reading 2: the
   exp-018 REGION rep's own dense-pattern evaluation
   (`reps.route_eval`: evaluate ALL W wall forms, integer-pattern dict
   lookup, affine term). Frozen decision: **(b) := Reading 1** (it is
   the direct naive competitor of the point-location structure over the
   same data, and its cost scales with the cell count — the crossover
   axis the prompt names). Reading 2 is measured anyway and reported
   as a declared SUPPLEMENTARY column (R), so the datum covers both
   readings; it does not gate the bars.
2. **"h ≤ 7"**: the exp-038 28-net cohort is [2,2,2,1] (h = 4); the
   prompt's h ≤ 7 phrase covers the stratified secondary cohort too
   (below). Proceed.
3. **λ107's sketch bar mentioned "nets with R ≥ 24 cells"** — written
   against a possibly richer cohort; the frozen exp-038 cohort caps at
   16 computation-level cells (2^n2 per parent × ≤ 2^2 full-dim
   parents), which is why the preregistered secondary cohort exists
   (crossover instrumentation). The task prompt's own bars (majority
   of nets, both alternatives) are the binding ones; λ107's R ≥ 24
   clause is recorded as inapplicable to the primary cohort's scale.

## 1. The object (frozen definition)

For a net N with the frozen exact region representation on its
certified big box (live cells with exact half-plane constraints +
per-cell affine terms — the exp-018 `reps.build` machinery, cell loop
re-derived verbatim; exp-041's frozen wall records are the provenance
anchor for the cohort): preprocess into a static planar point-location
structure. The **point-location representation** := (structure, per-cell
affine table). Evaluation of f at a rational x in the box := O(log)
exact oriented-side comparisons + one affine evaluation — EXACT, zero
floating arithmetic. Class (c) per the slate: classical computational
geometry (full credit: Lee–Preparata slab method; Sarnak–Tarjan
persistence; Kirkpatrick credited as the not-chosen alternative),
applied to exact NN evaluation. §27-compliant scoping: this is a
tiny-scale compute-leg / boundary-theory claim (leg ii), NOT a
trained-scale inference claim.

## 2. The frozen structure convention

**Choice (frozen): vertical-slab trapezoid decomposition + binary
search** (the Lee–Preparata / Sarnak–Tarjan family), at cell level
(the computation-level cells, not the glued pieces).

- Slab boundaries: all distinct exact x-coordinates of cell-subdivision
  vertices, plus the certified box edges x = ±M. Slabs are the
  half-open intervals [b_i, b_{i+1}).
- Per-slab separator list: the distinct non-vertical lines carrying at
  least one cell edge overlapping the open slab (every such edge spans
  the full open slab; two separators never cross strictly inside a slab
  — crossings are tiling vertices, hence slab boundaries). Ordered by
  exact y at the slab midpoint x.
- **Tie conventions (frozen, identical in both implementations):**
  query x₁ exactly on a slab boundary → the RIGHT slab; separator sign
  test a·x + c ≥ 0 → counted "above" (≥ 0 goes up). Exactness of f is
  tie-convention-independent (both adjacent cells' affine terms agree
  with f on the shared facet by continuity).
- **Implementation A (primary, the cost datum):** explicit per-slab
  sorted separator arrays; manual binary search (slab search on x,
  then separator search). Space-relaxed slab method.
- **Implementation B (verification, the classical persistent form):**
  Sarnak–Tarjan persistent sweep — immutable weight-balanced trees over
  edge PIECES (vertex-to-vertex segments), path-copying
  insert/delete at slab boundaries, one root per slab; query = tree
  walk returning the trapezoid index j (count of separators with
  sign ≥ 0). A and B must return the same j on every query.
- Storage: both structures' byte models reported (§7); persistence's
  space win/loss at this scale is itself a reported datum.
- Not chosen: Kirkpatrick hierarchy (declared convention; the slab
  family is the lower implementation-risk classical option under exact
  rational arithmetic with degenerate verticals).

## 3. The frozen cohort

- **PRIMARY (bars gate here): the exp-038 28-net LCG cohort** — nets
  rand01–rand30 minus 13, 28 (the exp-038 NETS list: 2, 3, 5, 6, 15,
  22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21,
  24, 26, 29, 1, 4, 25), each the pinned deterministic [2,2,2,1]
  rational net `fc1.random_net(k)` (exp-028 §4c: fresh per-call LCG
  stream, seed 1000k+7 — no module-global state consumed; the
  SINGLE-CALL rule is noted and structurally moot for this builder;
  `probe_l92.py` is NEVER imported).
- **SECONDARY (crossover instrumentation; does not gate the bars):**
  pinned-LCG stratified synthetic cohort [2,2,w,1] for w ∈ {3, 4, 5}
  (h = 2+w ≤ 7), 4 nets per w, generalizing `random_net` verbatim in
  draw order (b1: 2 vals; W2: w rows × (nonzero, nonzero); b2: w vals;
  outw: w nonzeros; values F(r % 25 − 12, 6), zeros redrawn), seeds
  `1000·(100 + 10·w + i) + 7`, i ∈ 0..3. Realized cell counts up to
  2^w × #full-dim parents. This is the preregistered
  "cell-count-stratified" extension the task prompt allows; the same
  validity gates (G1, §6) apply per net. If any machinery assertion
  fails on a secondary net, that net is excluded and the failure
  recorded honestly (it is instrumentation, not a bar input).

## 4. The frozen query set (per net)

Q(net) = V ∪ G ∪ P, all exact Fractions, all restricted to the net's
certified box (exclusions counted and recorded):

- **V — all refined vertices:** every distinct vertex of the cell
  subdivision (feasible pairwise crossings of cell constraint lines,
  deduplicated). The worst case for tie conventions.
- **G — frozen rational grid:** the 1/4-step grid on [−4, 4]²
  (33 × 33 = 1089 points), filtered to the box.
- **P — pinned LCG points:** 200 points; g = lcg_stream(20261121)
  (the pinned λ-stream shape: x ← 1664525·x + 1013904223 mod 2³²);
  per point draw x₁ = F(next(g) % 641 − 320, 80), x₂ likewise (multiples
  of 1/80 in [−4, 4]); keep the first 200 in-box pairs.

## 5. The frozen op-accounting convention (exact, both counters)

Unit convention: **1 unit per exact rational binary operation** —
multiplication, addition/subtraction, or comparison/sign-test
(including <, ≤, ≥ on Fractions). Integer/index control flow (loop
counters, dict lookups on integer pattern keys, subtree sizes) is NOT
counted. Split reported as (mul, add, cmp). Per-query cost = total
units; per-net cost = MEAN over Q(net) (median and max also reported).
Two counting mechanisms must agree exactly per query (§6 G1):

- **site-level instrumentation** in the evaluators, and
- an **independent arithmetic-level counter**: a CountingFraction
  wrapper (counts every rational +, −, ×, <, ≤, ≥, >) under which all
  evaluators are re-run on the full query set.

Method definitions (all exact, all counted under the same convention):

- **S — point-location structure** (impl A; impl B's counts reported
  alongside): slab x-search (1 cmp per boundary comparison) +
  separator binary search (each test: 2 mul + 2 add + 1 cmp = 5 units)
  + affine term (2 mul + 2 add = 4 units).
- **L — region-table linear scan (alternative (b), primary reading):**
  iterate cells in the frozen build order; per cell test constraints in
  the frozen cons order until first failure (each: 2 mul + 1 add +
  1 cmp = 4 units); first containing cell → affine term (4 units).
  A query finding NO containing cell is a routing failure (G1 gate).
- **D — direct forward evaluation (alternative (a)):** exact Fraction
  forward pass mirroring the machinery's arithmetic (per hidden unit
  2 mul + 2 add + 1 ReLU cmp; output 2 mul + 2 add). Its VALUES must
  equal `reps.net_eval` everywhere (independent-machinery cross-check).
- **R — supplementary (reading 2 of (b)):** `reps.route_eval` (all W
  wall forms = 5 units each + affine 4 units); the registered
  `ops_region = 5W + 5` model reported alongside as context.

Registered-model context columns (`ops_net = 24`, `ops_region`,
`bytes_region`) are reported with a one-line convention note; the
instrumented counts above are primary.

## 6. Pre-registered both-way bars (frozen; thresholds numeric)

Build gates (BG, per net, must all pass for the net to count): the
re-derived cell count equals `reps.build`'s n_cells; every trapezoid
sample point lands in some cell; per-slab separator y-orders are
strict (no in-slab crossings); impl B's live piece set per slab equals
impl A's separator set.

**G1 — validity gate (must hold with ZERO exceptions on the FULL
frozen query set of every bar-gating net, or the run is RUN-INVALID and
no bar lands):**
1. S, L, D, R all return f-values exactly equal to `reps.net_eval`
   (0 mismatches);
2. impl A and impl B return the same trapezoid index j on every query;
3. site-level and arithmetic-level op counts agree exactly per query
   per method.

**Red/green validator sensitivity (must fire):** with one cell's affine
term perturbed (+1 on t₀) in a copy of structure A, the S-vs-net_eval
cross-check must produce ≥ 1 mismatch on Q(net) — else the validator
is declared insensitive and the run is RUN-INVALID.

**Bars (gate on the PRIMARY cohort, 28 nets; per-net classification by
strict inequality of mean per-query cost; exact ties recorded and count
for no side):**

- **BAR-WIN** — S is the strict cheapest of {S, L, D} on **≥ 15/28**
  nets → the E2 embryo promotes (compute leg live at tiny scale).
- **BAR-NEGATIVE** — D is the strict cheapest of {S, L, D} on
  **≥ 15/28** nets → E2 closes NEGATIVE at tiny scale: exactness is
  already cheap via the forward pass; the structure adds nothing —
  still a clean closing of E2 with the boundary datum.
- **BAR-CONSTANTS** — neither of the above fires → the boundary datum
  lands: report the exact crossover cell count(s) and honest scoping.
  (Expected shape per the slate: S beats L but not D; the "or vice
  versa" shape of the prompt is also covered here.)

The bars are mutually exclusive (per-net strict-cheapest labels are)
and exhaustive (BAR-CONSTANTS is the residual). Crossover reporting
(frozen operationalization): c* := the smallest cell count such that
every primary+secondary net with n_cells ≥ c* has S_mean < L_mean
("not crossed within h ≤ 7" if no such c*, "always wins" if c* = 1);
analogously c*_D for S_mean < D_mean. The analytic model (L = Θ(n_cells)
constraint tests; S = Θ(log) comparisons; D = 5w+13 units, size-linear
and depth-flat) is reported against the measured curve either way.

## 7. Storage and preprocessing accounting (declared, reported, NON-gating)

- Byte models (frozen): 16 bytes per stored rational, 8 bytes per
  stored integer/pointer. S-A: affine table (16·3·n_cells) + slab
  boundaries (16·#b) + per-slab separator line refs (8·Σk_i) +
  trapezoid→cell ids (8·Σ(k_i+1)) + global line coefficients
  (16·3·#lines). S-B: same affine table + lines + roots (8·#slabs) +
  24 bytes per allocated tree node. Reported as multiples of the frozen
  `bytes_region` (and of the frozen `bytes_cells`).
- Preprocessing cost: structure build (this lane's code) = wall-clock
  seconds + exact build-op counts via the CountingFraction wrapper on
  the structure-build path (vertex enumeration, separator ordering,
  sample→cell scans, B's sweep); the frozen region-rep build
  (`reps.build`, machinery) = wall-clock only, reported separately and
  never amortized away. The honest amortization datum Q* := build-op
  count / max(1, D_mean − S_mean) (queries needed before the structure
  repays vs direct evaluation) is reported per net.

## 8. Verification plan (pre-commit, per the prompt)

1. G1 above (0 mismatches on the frozen query set, both impls, both
   counters).
2. Red/green perturbation test fires.
3. Two independent structure implementations (A: array binary search;
   B: persistent path-copied tree sweep) agree on every query.
4. Independent op-count reproduction (arithmetic-level wrapper).
5. All raw per-query op counts and f-values land in
   results-pointloc.json inside this directory; the report's tables
   derive from it reproducibly.

## 9. Prior-art credit (scan-grade, honest; full §29 re-audit owed by
any promoted survivor, not by this seed test)

Lee–Preparata 1977 / Sarnak–Tarjan 1986 / Kirkpatrick 1983 own the
machinery entirely (class (c)). LUT-NN (MobiCom 2023): approximate
table-lookup inference vs our exact arrangement-compiled evaluation.
OpenBox (KDD 2018): extracts regions for interpretation, does not
compile them into a query structure with a cost census. Anticipation
risk recorded per λ107: compiled-evaluation terminology variants
("compiled model evaluation", "point location inference") must be
searched before any FINDING is registered.

## 10. Constraints honored

Read-only except this directory; `probe_l92.py` never imported
(`sys.dont_write_bytecode` set before any importlib load; main-guard
verified in exp-028/run_fc1.py l.595); exp-042 and the λ114 lane
untouched; minutes-scale compute (expected total < 15 min CPU; if any
net's projected cost exceeds the declared budget it is halted and
recorded, not silently shrunk); exact Fractions throughout; int line
coefficients coerced at load.

## Dated log

- 2026-11-21 (evening): preregistration skeleton written and committed
  BEFORE any implementation or run. Bars frozen at that commit
  (11dda74).
- 2026-11-21 (evening): runner implemented (commit "runner
  implemented"), smoke-validated on rand02 + sec_w3_i0 (two
  implementation bugs found and fixed during smoke, both recorded
  below); full registered run executed (228s, 40/40 nets, 0 FAIL);
  results layer + verdict landed.

---

# RESULTS LAYER (post-run; every number derives from
# results-pointloc.json via analysis.py — reproducible)

## 1. Verification (G1 gates + red/green) — ALL PASS

- **0 mismatches, everywhere**: across all 40 nets and all 52,185
  frozen queries (cell-subdivision vertices + the 1/4 grid + 200
  pinned-LCG points), the point-location structure (S), the linear
  cell scan (L), the direct forward pass (D), the supplementary
  region-pattern evaluation (R), and the persistent-tree
  implementation (B) all return values EXACTLY equal to
  `reps.net_eval` (the independent machinery forward pass). Totals:
  S/L/D/R/B mismatches 0; routing failures 0.
- **Two implementations agree**: impl A (per-slab arrays, binary
  search) and impl B (Sarnak–Tarjan persistent path-copied AVL sweep)
  return the same trapezoid index AND cell on **every one of the
  52,185 queries** (0 disagreements). B's mean per-query op count is
  within −2.4..+1.9 ops of A's (mean delta −0.73 — the tree walk is
  occasionally one comparison cheaper than bisect).
- **Independent op counter**: the arithmetic-level CountingFraction
  wrapper reproduces the site-level counters EXACTLY on every query
  for all five methods (0 discrepancies). No query evaluator ever
  divides; divisions (build-only) are tallied separately.
- **Red/green validator sensitivity**: with one trapezoid's cell
  rerouted (or, on single-term nets, one term's t₀ perturbed by +1),
  the S-vs-net_eval cross-check produces ≥ 154 mismatches per net
  (mean 349.5) — the validator demonstrably fails on a corrupted
  table.
- Build gates: re-derived cell count == `reps.build`'s n_cells on all
  40 nets; every trapezoid sample point lands in exactly one cell;
  per-slab separator y-orders strictly monotone (no in-slab
  crossings); B's live line-set == A's separator set per slab.

## 2. The census (primary cohort: 28 exp-038 LCG nets, [2,2,2,1])

Per-query cost = mean exact op count (mul+add+cmp, unit convention of
prereg §5) over the net's frozen query set (~1,301–1,314 queries):

| quantity | value (primary cohort) |
|---|---|
| **S** (point-location structure, impl A) | mean-of-means **15.12**; range 11.95–16.97 |
| **L** (linear cell scan, alternative (b)) | mean-of-means 60.44; range 46.31–77.49 |
| **D** (direct forward, alternative (a)) | **24.0 on every net** (matches the registered ops_net model) |
| **R** (supplementary: region dense-pattern eval) | 19–39 (= 5W+4 with W = 3..7 walls) |
| S vs D | S cheaper on **28/28** by **1.41×–2.01×** |
| S vs L | S cheaper on **28/28** by **3.11×–5.90×** |
| S vs R | S cheaper on **40/40** (all nets incl. secondary) |
| L vs D | the scan NEVER beats even the forward pass (0/40) |
| S cost split (mean) | mul 5.37, add 5.37, cmp 4.40 — NOT comparison-dominated at this scale |
| S median per-query cost | 12–17 ops |

Realized arrangements are extremely coarse: 6–16 computation-level
cells (capacity 4·2^w up to 128 at w=5), 3–11 kink walls, **2–10
slabs**, Σ separators 4–44. The structure's query path is therefore
~2 slab comparisons + ~1.5–2 separator tests + one affine evaluation.

## 3. The verdict per the frozen bars: **BAR-WIN fires**

Per-net classification by strict-cheapest mean: **S on 28/28 primary
nets** (D-cheapest 0, L-cheapest 0, ties 0). The preregistered
threshold was ≥ 15/28. → **the E2 embryo promotes (compute leg at
tiny scale)**, with the honest scoping below.

**The slate's likely-negative expectation is falsified, and the
mechanism is measured**: λ107 expected "constants dominate at cohort
scale", but the realized cell counts are so small (≤ 16) that the
log-factor is ~2–3 comparisons total, while the dense forward pass
pays 7w+10 ops for ALL units. The win lives exactly in the
overparameterized-but-coarse regime (exp-024's hunting ground,
confirmed here at exact-arithmetic op-count level).

### The crossover datum (frozen operationalization, §6)

- **c\* (vs the linear scan) = 6 cells** — the minimum probed: S < L
  universally on the entire probed range (6–16 cells, h ≤ 7). The
  scan is dominated everywhere; the boundary is "at or below the
  smallest realizable arrangements".
- **c\*_D (vs direct forward) = 6 cells** — S < D universally on the
  entire probed range. The width-scaling shows the mechanism cleanly:
  D = 7w+10 exactly (24/31/38/45 measured for w = 2/3/4/5 — the
  instrumented count reproduces the analytic model), while S stays
  flat (mean 15.1 / 17.6 / 16.9 / 17.3 for w = 2/3/4/5 — logarithmic
  in the still-coarse cell counts 8–16). The S/D win therefore
  GROWS with width: ~1.4–2.0× at w=2 → ~2.6× at w=5.

### Dated correction (prereg §6 aside)

The prereg's analytic aside stated "D = 5w+13"; that was a miscopy.
The measured/instrumented D is **7w+10** (24 at w=2 ✓). The bars were
never gated on that formula (they gate on measured means), so the
verdict is unaffected; recorded per the honesty rule.

## 4. Preprocessing, storage, amortization (reported, non-gating)

- **Structure build** (this lane's code, exact op count via the
  wrapper): 597–5,713 ops per net (primary 597–1,593), ≈ 0.0–0.1s.
  The **frozen region-rep build** (`reps.build`, the machinery input)
  is separate: 0.1–1.5s per primary net, up to 80s at w=5 — NOT
  amortized into the per-query claim; the point-location
  representation presupposes it (the honest pipeline is
  region-rep → structure).
- **Amortization Q\*** (structure build only, vs the per-query saving
  D−S): 51–225 queries (median 116) on the primary cohort — the
  compiled form repays its own build after ~10² exact queries. (A
  fully-loaded Q* including the region-rep build would be larger and
  was not claimed.)
- **Storage**: structure A = 0.99×–1.97× bytes_region on primary
  (it contains the per-cell affine table plus routing pointers);
  vs the cells-rep byte model 0.50×–2.53×. The persistent form B =
  1.14×–2.26× bytes_region — **persistence loses space at this
  scale** (per-slab path-copied nodes vs shared arrays); the
  Sarnak–Tarjan space win needs larger instances. Honest datum,
  recorded against the classical credit.

## 5. Honest scoping (the §27-compliant claim surface)

1. **Exact-arithmetic op counts, not wall-clock**: the primary cost
   metric counts exact rational ops (prereg §5). In floating point
   the forward pass is BLAS-fast and the comparison is different in
   kind; no latency claim is made.
2. **2D only, h ≤ 7, tiny scale**: d = 2, [2,2,w≤5,1], ≤ 16 realized
   cells. The object does not lift to 3D flats (declared at prereg).
   NO trained-scale inference claim anywhere (§27): the §27 scope
   amendment stands — this is the compute-side when-is-exactness-cheap
   boundary datum at tiny scale, and here the datum says exactness
   via the compiled structure is cheaper than the forward pass at
   every probed point of the frozen cohort.
3. **The win's absolute size is modest** (24 → ~15 ops, 1.4–2.0×;
   ~3–6× vs the scan) and its mechanism is the coarseness of realized
   arrangements relative to capacity; if realized arrangements ever
   become fine (cell counts ~ 2^w), S's log advantage persists per
   query but the region-rep preprocessing pipeline grows
   correspondingly (not measured beyond w=5 here).
4. **Prior-art status unchanged**: class (c) — Lee–Preparata /
   Sarnak–Tarjan / Kirkpatrick own the machinery; the application
   package (exact NN evaluation compiled over a certified arrangement
   with an op-count census) remains scan-grade scoped-novel; the full
   §29 first-hand re-audit (searching "compiled model evaluation",
   "point location inference", BDD-serving variants) is owed before
   any FINDING is registered.
5. The cell-level compilation is the frozen convention; a piece-level
   structure (glued equal-term cells, ≤ pieces ≤ cells) could only
   improve S; not measured, not claimed.

## 6. Implementation-bug log (smoke phase, recorded honestly)

Two bugs were found by the smoke validation (rand02 + sec_w3_i0)
before the registered run, both structural-implementation issues,
neither touching the frozen definitions:
1. The persistent sweep's order comparator misindexed the piece tuple
   ((a2·xm+lo)/c instead of (a1·xm+c)/a2) — caught as "piece not live
   at deletion" on sec_w3_i0.
2. Merged edge intervals spanned slab boundaries where two separator
   lines cross at a tiling vertex; the classical method requires
   pieces to END at every vertex so the sweep rebuilds the y-order.
   Fixed by splitting each line's coverage at every on-line
   cell-vertex x (the vertex-to-vertex piece granularity).
Both fixes are in the committed runner; the registered run's G1
record above is the post-fix evidence.

## 7. Artifacts (this directory)

- `report.md` — this record (prereg above + results layer).
- `run_pointloc.py` — the registered runner (provenance docstring;
  probe_l92.py never imported; read-only machinery loads).
- `analysis.py` — the bar evaluation + crossover + tables (reproduces
  every number in this layer from the JSON).
- `results-pointloc.json` — the raw frozen census (per-net: per-query
  op counts for all five methods, G1 counters, storage, build ops,
  red/green counts).
- `run-output.txt` — the run log.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — BAR-WIN stands; the wave-1 E2 debt closes POSITIVE at the measured scale; every headline number reproduced by the orchestrator first-hand, including a full fresh census re-run

First-hand re-verification performed before acceptance:

1. **analysis.py re-run (from the frozen JSON):** reproduces
   the bar verdict (BAR-WIN fires; G1 audit ALL ZERO; red/green
   fired everywhere; c\* = c\*_D = 6 cells).
2. **Independent orchestrator parse of the frozen JSON** (no lane
   code): 28 primary + 12 secondary; **S strict-cheapest on
   28/28 primary nets (D-cheapest 0, L-cheapest 0, ties 0)** —
   the frozen ≥ 15/28 threshold passed decisively; S mean-of-means
   **15.1238** (range 11.95–16.97) vs L 60.4455 (range
   46.31–77.49) vs **D = 24 on every primary net** (exactly the
   registered ops_net model, 7w+10 at w=2).
3. **FULL FRESH CENSUS RE-RUN (run_pointloc.py, 229 s, the
   orchestrator's own execution):** the regenerated
   results-pointloc.json matches the frozen artifact with **ZERO
   non-timing diffs across all 40 nets and every field** — the
   census is deterministic and byte-reproducible (only the three
   wall-clock t_* fields differ, as they must). The frozen
   artifact was restored; the tree is clean.
4. **The D = 7w+10 formula hand-verified** (24/31/38/45 at
   w = 2/3/4/5 ✓); the prereg's "5w+13" miscopy corrected with a
   dated layer by the lane — correct handling (the bars gate on
   measured means, never on the analytic aside).
5. **The crossover-table display quirk diagnosed:** the table
   prints str(Fraction)[:12] — truncated exact-fraction strings
   (e.g. rand15's S mean displays as its numerator prefix
   149431206764; its actual value is 14.9431). Cosmetic only; the
   strict-cheapest classification and the c\* logic compare full
   exact Fractions.
6. **The two smoke-phase bugs** (the persistent-sweep comparator
   misindex; the missing vertex-split) — both found by the lane's
   OWN validation before the registered run, both recorded
   honestly; the registered run's G1 record is post-fix
   evidence. This is the process working as designed.
7. **The bookkeeping note verified:** the results bulk was swept
   into the orchestrator's λ116 commit (the `git add -A`
   incident λ118 caught) — the lane's dated attribution
   correction is right; the targeted-git-add lesson now binds
   both sides.

**Adjudicated results:**

- **BAR-WIN fires: the compiled point-location structure S is
  the strict cheapest of {S, L, D} on 28/28 primary nets** —
  1.41–2.01× cheaper than the direct forward pass D, 3.11–5.90×
  cheaper than the linear cell scan L (which never beats even
  D, 0/40); S also beats the dense region-pattern evaluation R
  on 40/40. The win's mechanism is measured exactly: realized
  arrangements are so coarse (6–16 cells) that the log factor is
  ~2–3 comparisons, while D pays 7w+10 for ALL units — and the
  S/D win GROWS with width (~2.6× at w=5).
- **The c\* boundary datum: c\* = c\*_D = 6 cells** — S beats
  both alternatives universally on the entire probed range;
  the boundary sits at or below the smallest realizable
  arrangements.
- **Integrity: 0 mismatches on all 52,185 frozen queries** across
  five methods and two independent structures (slab binary
  search; Sarnak–Tarjan persistent sweep); dual op counters
  agree exactly; red/green fires ≥ 154 mismatches/net when
  seeded.
- **Honest data recorded:** Q\* amortization 51–225 queries
  (median 116); structure A storage 0.99–1.97× bytes_region;
  **persistence B loses space at this scale (1.14–2.26×)** —
  recorded against the classical Sarnak–Tarjan space credit.

**VERDICT: ACCEPT — H024 opens at SEED-TESTED (POSITIVE): the
wave-1 E2 debt closes — exact point-location evaluation is
unconditionally cheaper than both the direct forward pass and
the region-table convention at every probed point of the frozen
cohort (exact-arithmetic op counts; 2D; h ≤ 7; no trained-scale
inference claim — §27 scoping intact). The §29 prior-art
re-audit (Lee–Preparata / Sarnak–Tarjan / Kirkpatrick credit;
"compiled model evaluation" search) is owed before any
FINDING-level claim, per the record.**

---

## DATED CORRECTION NOTE (per the λ122 adversarial review, adjudicated 2026-11-21 night): two non-gating figures

1. **The Q\* "median 116"** is median_high (115.5) rounded
   half-up; the true primary median is **113.3** (midpair
   111.1/115.5, orchestrator-recomputed). Range 51–225 correct.
2. **The storage line "vs the cells-rep byte model 0.50×–2.53×"
   does not reproduce from the frozen JSON's fields.** The
   reproducible primary-cohort numbers are A/cellsrep
   0.67–1.05 and cellsrep/region 1.09–2.62 (orchestrator
   recomputation). The gating headliners — A/region 0.99–1.97,
   B/region 1.14–2.26 — verify exactly and are unaffected.
Neither figure is bar-gating; both are corrected for the record.

---

## DATED CROSS-INSTRUMENT NOTE (2026-11-21 late night; found by λ135's smoke, confirmed first-hand by the orchestrator at λ135's adjudication) — merge_intervals chain-drop defect in THIS lane's committed code; LATENT and VALUE-INVISIBLE on the frozen cohort; the adjudicated results are UNAFFECTED

λ135's bring-up smoke found that this lane's committed
`merge_intervals` (copied verbatim into λ135's runner) contains a
chain-drop defect: a touching chain (a,b),(b,c),(c,d) collapses to
(c,d), dropping coverage. Measured effect on THIS lane's frozen
column: **NONE** — λ135's fixed-merge rebuild reproduces the frozen
n_slabs / Σseps / mean_S exactly on all 28 nets (and this lane's
G1 was clean 52,185/52,185 with the orchestrator's byte-identical
re-run at its own adjudication): the defect was value-invisible
because the computation cells cluster near [−4,4]² and the dropped
pieces never intersected a frozen query on the wrong side. The
defect corrupted only λ135's full-certified-box derived cells
pre-fix, where λ135's own G1 caught it (158/1,306 mismatches on the
rand02 smoke) and the fix was dated in λ135's runner to the
docstring's declared maximal-merge semantics. **This lane's
adjudicated results STAND unchanged.** Any FUTURE consumer of the
merge_intervals code must use the fixed semantics; the frozen
column needs no re-measurement.
