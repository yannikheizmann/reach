# H034 — the distributional query axis over the compiled locator — PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane fired by the orchestrator 2026-11-22 per the hypothesis
`hypotheses/H034-distributional-locator-entropy-axis.md` (REGISTERED,
scan-cleared). All results PROVISIONAL until the orchestrator
adjudicates. The hypothesis's frozen both-way bars are re-stated
verbatim in §8 below and are NEVER shopped.

**Plain-language question:** NOTE-7's one confirmed compute win — the
compiled cell-decomposition locator (15.12 vs 24.0 exact ops/query,
28/28) — was priced worst-case-uniform. Does the net's OWN training
distribution (the exact empirical mass of the frozen task points per
cell) buy a materially cheaper exact locator (entropy-style greedy
comparison tree), or is the cell mass near-uniform (the axis closed at
this scale)? **Goal property: COMPUTE (exact, per-query-identical
answers); scale: the trained toy corpus (the 22 certified-nonconstant
nets).** Per-net results only; no pooled claims beyond reported
medians (POOLING BAN).

## 1. Corpus, box, population

- Corpus rebuilt DETERMINISTICALLY via the frozen imported
  `experiments/exp-024-trained-net-scale-probe/census.py`
  (importlib; never re-transcribed): teachers, task seeds
  (101/202/303/404), training conventions, rationalization tie rule —
  verbatim the registered ones. Loader-divergence controls P1–P4
  (36/36 trained keys, 9/9 random, sizes, bitwise drift ≤ 1/16,
  bitwise final_mse) run FIRST via the imported
  `audits/wp-harness-protocol/executor.py` (`rebuild_corpus`,
  `loader_controls`); any mismatch = BLOCKER, run stops.
- **Box B = [−2,2]² is BINDING** (the WP-H convention for the trained
  corpus: training data + probe-grid extent; the per-net big certified
  box is provenance only).
- **Population = the 22 certified-nonconstant trained nets.**
  Constancy by the governing WP-P1 definition: constant iff
  ε_cert(W, Z_c) = 0 with c = f_W(2,2), Z_c the zero net with b3 = c —
  the imported WP-H overlay-vertex instrument. Cross-checks (all must
  hold; any mismatch = recorded surprise, exact governs): (a) the
  count is 14 constant / 22 nonconstant (WP-P1's pre-freeze record);
  (b) the nonconstant tag set equals WP-P6's frozen NONCONST list
  (`audits/wp-p6-flow-density/executor.py`, frozen data, imported as
  data); (c) the cell-term test (all positive-area-B cells carry the
  identical term (0,0,c)) agrees on every net. Constant nets and the
  9 random controls are OUT of scope (counted, not probed).

## 2. Imported machinery (INSTR-SRC identity check; never re-transcribed)

Every instrument file is verified byte-identical to `git show
HEAD:<path>` in-process BEFORE anything else (P0; any mismatch =
BLOCKER): `census.py`; `audits/wp-harness-protocol/executor.py`;
`audits/lambda115-point-location/run_pointloc.py`; transitively
`experiments/exp-028-hinge-expansions/run_fc1.py` and
`experiments/exp-018-exact-rep-efficiency/reps.py`.
- **Cell partition (NOTE-7's, verbatim):** `run_pointloc.rederive_cells`
  (the verbatim copy of reps.build's cell loop) — the certified cells
  with per-cell affine terms, on the per-net certified box [−M, M]².
- **Op accounting (NOTE-7's, verbatim):** `run_pointloc`'s site
  counters — 1 op per rational mul, add/sub, cmp. The probe's only
  two per-query primitives carry the λ115 conventions exactly:
  a line test = 2 mul + 2 add + 1 cmp = **5 ops**; the affine term
  evaluation = 2 mul + 2 add = **4 ops**; slab/separator binary
  search steps per `eval_S` (1 cmp / 5 ops per step).
- **NOTE-7's compiled locator (structure A):** imported
  `run_pointloc.build_structure` + `eval_S` (per-slab arrays + binary
  search), built over the FULL certified cell list exactly as in λ115
  (never over a B-restricted list — the worst-case structure is what
  NOTE-7 prices).
- **Forward pass:** imported `run_pointloc.eval_D` (measured; asserted
  equal to the census ops_net model 31/33/42 per arch).
- **Terms carry the census dated correction:** rederive_cells' terms
  lack b3 (the reps.build lineage; census.py `fix_output_bias`).
  Corrected as `tb + b3` once, per the census dated-correction idiom
  (cited, never silent; changes NO op count — the term eval stays 4
  ops).
- **reps.build is deliberately NOT run** (up to 67 min/net on this
  corpus — the budget's heaviest item, and the probe needs none of
  its outputs). Instead the partition is certified directly ON B
  (§4 P-bars) — the λ121 certification-extent lesson: certify the
  extent you actually use.

## 3. The certified cell partition on B

Per net: `rederive_cells(net)`; assert M ≥ 2 (P-cover: B inside the
certified extent). Clip each cell's exact polygon (`cell_vertices`)
to B by half-plane clipping (Sutherland–Hodgman, exact Fractions;
convex cells ⟹ convex pieces); area by shoelace (exact).
- **B-relevant cells** = positive area in B; n_B := their count.
  P-area: Σ areas = 16 exactly (22/22). P-disj: each B-relevant cell's
  interior sample point (vertex-average of its clipped polygon —
  strictly interior) violates ≥ 1 constraint of every other
  B-relevant cell (pairwise interior disjointness). P-term: the
  corrected term evaluated at the interior point equals
  `reps.net_eval` (22/22 × n_B). Together these certify that the
  B-relevant cells are an exact partition of f on B: cover + disjoint
  interiors + correct per-cell affine terms.
- Nets with n_B = 1 (expected none): recorded; log₂(1) = 0 makes the
  entropy ratio undefined (None recorded); their locator is the bare
  term (4 ops, 0 tests) — any W-DIST hit they contribute is flagged
  "trivial (1-cell on B)" per net in the report, never pooled silently.

## 4. The two declared query distributions (exact, never sampled)

- **uniform on B:** p_c = area(c∩B)/16, exact Fractions.
- **training:** p_c = count_c/300, count_c = the EXACT count of the
  net's task's 300 frozen `make_task` points (exact dyadic rationals,
  `Fraction(float)` exact) per cell — direct partition membership, the
  hypothesis's own definition. All three seeds of a task share the
  same 300 points; per-net cell assignment differs.
  **DATED PRE-RUN CORRECTION (2026-11-22, before any run; the
  wp-p6/wp-p2 precedent):** the first frozen draft of this line
  defined count_c "as the count of points whose walk through the
  training-distribution locator ends at cell c" — CIRCULAR (locator
  T is built under the very counts that definition makes T-dependent).
  The registered definition is direct partition membership: the
  point's cell = the unique B-relevant cell whose closed constraints
  all hold at the point; if several (the point lies on a wall), the
  tie rule is the smallest B-relevant cell index, and the hit is
  counted and recorded (expected 0; never silent). Consistency
  control (P-walk): the walk through locator T must end at the same
  cell for all 300 points (boundary exceptions recorded individually;
  the per-point closure assert is a KILL condition).

## 5. The greedy probability-weighted (entropy-style) comparison locator

Built independently under each distribution's masses (uniform →
locator U; training → locator T). Construction frozen:
- **Candidate test lines:** the canonicalized constraint lines of the
  B-relevant cells (integers scaled by the lcm of denominators, then
  the imported `canon_line` idiom: primitive gcd, first-nonzero-of-
  (a1,a2)-positive; test value A1·x1 + A2·x2 + C, line A1·x + A2·y +
  C = 0), deduped, sorted. Box-edge lines never split (all cells
  inside) and are never chosen.
- **Node construction:** at node S (⊆ B-relevant cells, with masses),
  a line is USABLE iff it crosses the interior of no cell of S
  (exact: no cell has vertices strictly on both sides) and splits S
  nontrivially (both sides nonempty — side(C, ℓ) := all-vertices-≥0
  → +, else −). Greedy pick: the usable line MINIMIZING the exact
  imbalance |p(S+) − p(S−)| (the entropy-style most-balanced split);
  tie-break: lexicographically smallest (A1, A2, C). Recurse; leaf =
  singleton cell.
- **Never-stuck (recorded argument):** mixed-parent S always splits
  on a layer-1 line (layer-1 crease lines cross no certified cell
  interior); single-parent S always splits on that parent's masked
  form (a wall of the parent's own arrangement). If a stuck node is
  ever observed (not expected), the net is recorded BUILD-FAIL and
  excluded with its count reported.
- **Cost model (imported conventions only):** per-query ops = 4 +
  5·(#tests on the walk); leaf depths d_c; expected ops under a
  distribution = the exact rational mean. For the training
  distribution the REGISTERED number is the mean per-point op count
  over the 300 points (actual walks, exact); the depth formula must
  agree whenever no boundary hit occurred (assert).
- **Exact validity certificate (airtight, per tree, over ALL of B):**
  each leaf's walk region = B clipped by its path's test half-planes
  (the same exact clipper); CERTIFIED: region ⊆ closure(leaf cell),
  i.e. every leaf-cell constraint a·x ≤ bb holds at every region
  vertex (a convex polygon's linear max is at a vertex). Any failure
  = the net is recorded CERT-FAIL and excluded (count reported).

## 6. Per-net quantities (all exact Fractions unless declared float64)

- E_gt, E_gu: expected ops of locators T, U under their own
  distributions. E_gt_on_U (context): locator U priced under the
  training distribution (the wrong-distribution control).
- **R_note7 := E_Au**: NOTE-7's worst-case locator figure, per-net —
  imported structure A (full certified build), expected ops under
  uniform on B = Σ_c (area_c/16)·ops_A(c), ops_A(c) = `eval_S` site
  ops at c's interior point (constant on the cell's interior; the
  located cell asserted = c). NOTE-7's frozen cohort figure 15.12 is
  context, never a per-net denominator.
- E_At: structure A priced under the training distribution (mean
  `eval_S` ops over the 300 walks; value equality vs `reps.net_eval`
  asserted on all 22×300).
- ops_D (imported `eval_D`); H(cells) under each distribution
  (float64 log₂ — cost-model real, declared, the WP-H entropy
  convention); entropy ratio := H_train/log₂(n_B) (None at n_B = 1);
  depth histograms; count vector; boundary hits; n_cells (certified)
  vs n_B.

## 7. Frozen bars (the hypothesis's own, verbatim; never shopped)

- **W-DIST registers** iff expected-ops improvement ≥ 25% vs NOTE-7's
  locator figure under the training distribution on ≥ 11/22 nets —
  the exact per-net test **4·E_gt ≤ 3·R_note7**; count ≥ 11.
- **W-NULL registers** iff the cell mass is near-uniform — per net,
  (entropy ratio ≥ 0.9) OR (the net is not a W-DIST hit) — on
  ≥ 18/22. (Itself a datum: trained toy nets' cell mass is
  uniform-class; the axis closes at this scale.)
- Between: **MIXED**, with exact numbers.
- **Registered attribution columns (both directions honest, never
  smoothed):** (a) pure-rewiring gain: 4·E_gt ≤ 3·E_gu per net (the
  same tree machinery, distributions the only difference); (b) pure
  distribution gain on NOTE-7's own structure: 4·E_At ≤ 3·E_Au; (c)
  median ratios E_gt/R_note7, E_gt/E_gu, E_At/E_Au; (d) count of
  nets with E_gt < ops_D (locator still beats the forward pass);
  (e) floor gap: E[tests] − H under each distribution. If W-DIST
  registers while (a) does not, the honest attribution (structural,
  not distributional) is the headline, never the bare bar count.
- **P-H (decision-tree floor law, registered control):** E[tests] ≥
  H(cells) on every (net, distribution) pair (Kraft inequality;
  boundary-hit walks included via the leaf refinement). Violation =
  instrument KILL.

## 8. Hand cases (the smoke battery's known answers; the toy partition)

B = [−2,2]², cells C1..C4 = the four vertical strips {x1 ≤ −1},
{−1 ≤ x1 ≤ 0}, {0 ≤ x1 ≤ 1}, {1 ≤ x1 ≤ 2} (each area 4; canonical
test lines (1,0,1), (1,0,0), (1,0,−1); box-edge lines (1,0,±2),
(0,1,±2) never split).

- **HC-G1 (uniform):** masses 1/4 each; greedy first test (1,0,0)
  (imbalance 0), then (1,0,1) / (1,0,−1); all depths 2; **E_ops = 14
  exactly**; H = 2 bits, ratio 1.0.
- **HC-G2 (training, frozen counts C1..C4 = 30,30,30,210):** greedy
  first test (1,0,−1) (imbalance 120 vs 180 vs 240), then (1,0,0)
  (tie 30/30 broken lexicographically), then (1,0,1); depths
  (3,3,2,1); per-point ops (19,19,14,9); **E_ops = 4 + 5·(3/2) =
  23/2 exactly**; H_train = 0.3·log₂10 + 0.7·log₂(10/7) ≈ 1.356779
  bits; ratio ≈ 0.6784 < 0.9; P-H: 3/2 ≥ 1.356779 ✓.
- **HC-G3 (wrong-distribution control):** locator U priced under the
  training masses = 14 (all depths 2) > 23/2 — the rewiring gain
  1 − (23/2)/14 = 5/28 ≈ 17.86%.
- **HC-cert:** the §5 walk-region certificate PASSES on both HC
  trees (4 leaves each).
- **RED-tree (MUST fire):** counts (210,30,30,30) → first test
  (1,0,1) ≠ (1,0,−1): the locator changes when the masses change.

## 9. RED controls + smoke battery (before the registered run; any smoke FAIL = no registered run)

1. **P0 (INSTR-SRC):** all §2 files byte-identical to HEAD.
2. **P1–P4 (imported):** loader controls pass (36/36, 9/9, 45/45
   bitwise drift, 36/36 bitwise mse).
3. **Instrument re-verification:** the imported WP-H instrument
   reproduces HC1 = 1, HC2 = 1/4, HC3 = 0 (`WPH.hc_nets` +
   `certified_error`).
4. **C-const:** 14/22 re-derived; equality with WP-P6's frozen
   NONCONST list and the cell-term test (mismatch = surprise,
   recorded; exact governs).
5. **Hand cases:** HC-G1/G2/G3/HC-cert exact (§8); RED-tree fires.
6. **RED-ops (MUST fire):** on pwl3-a0-s0, a corrupted structure-A
   trap table (one trapezoid remapped, the λ115 red/green idiom)
   mislocates ≥ 1 training point.
7. **R-float:** a float in any certified-value path raises (imported
   type guard, RED-verified there; re-verified once here).
8. **M-eq:** `eval_S`(corrected term) == `reps.net_eval` on all
   22×300 training points; `eval_D` == `reps.net_eval` there too.
9. **P-bars:** P-area, P-cover, P-disj, P-term (§3), P-H (§7) —
   all 22/22.
10. **R-det (determinism):** the FULL registered computation
    (corpus rebuild → classification → per-net probe →
    serialization) runs TWICE in-process; byte-identical
    results JSON required.

## 10. Self-prediction (honest, stated before the run; both ways)

The training data is uniform on B BY CONSTRUCTION (`make_task` draws
`rng.uniform(−2, 2)`), so the honest declared distribution carries no
designed skew: the plug-in cell mass ≈ the area mass + multinomial
noise (plug-in entropy biased slightly DOWN, ~ (n_B−1)/(2·300·2ln2)
bits), with one countervailing mechanism — support concentration:
tiny-area cells take 0 of the 300 points, so the populated support can
sit well below n_B and pull H_train (and the ratio) down mechanically.
Predictions: **W-DIST FAILS** (a ≥25% ops cut ≈ one full test saved on
~2/3 of the nets is not plausibly bought by sampling noise at N =
300), **W-NULL REGISTERS**, E[tests] lands at H + O(1), and the
locator keeps beating the forward pass (E_gt < ops_D) on most nets.
If instead the sliver strata concentrate mass enough to clear 25% on
≥ 11 nets, that is a genuine positive finding — reported either way,
never smoothed.

## 11. Executor, budget, outputs, commit discipline

One script `executor.py`, ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected: corpus rebuild ~15–60 s + classification (36 overlay
scans) + 22 × (rederive_cells ≈ pattern-census-class ≈ 1–18 s +
exact clip/area + structure-A build + 2 greedy trees + 600 walks +
certificates) + the determinism pass ≈ 2–6 min wall ×2). The census
job (PID 55101) owns the heavy slot — never touched; nothing heavy
here. Smoke battery first; the registered run proceeds only if the
battery passes. Outputs: `results-h034.json` (per-net records, exact
Fraction strings, trees, counts, bars, checks), `run-output.txt`
(verbatim, clock stamps from `date`), `report.md` ≤ 150 lines
(wc-verified BEFORE commit: verdicts per frozen bars; the per-net
table; the attribution decomposition; surprises never silent). Lane
touches ONLY `audits/h034-distributional-locator/`; targeted git add
only (never `git add -A`; never stage `oversight/` or `hypotheses/`).
Commit order: THIS SKELETON → executor → run artifacts + report;
push each milestone. If blocked: commit what exists + the precise
blocker, never die silently. PROVISIONAL until adjudicated.
