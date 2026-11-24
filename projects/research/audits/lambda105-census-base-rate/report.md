# λ105 — H019 C-CENSUS universe base rate (preregistration-first design+run lane)

**Lane**: λ105 (unit 121), fired by the orchestrator 2026-11-22 early
hours. **Worker lane, PROVISIONAL (§28)** — the orchestrator
adjudicates. Task prompt:
`audits/lambda105-census-base-rate-PROMPT.md` (self-contained).

**Status (this file)**: PREREGISTERED — skeleton + METHODOLOGY
RECONSTRUCTION + BOTH-WAY bars frozen at the commit creating this
file (WRITE-FIRST MANDATE: no measurement computation preceded this
commit; the machinery-validation, timing pilot, and main run below
were all executed AFTER it and are recorded as dated layers).
**Verdict: PENDING** until the run lands.

---

## 1. Background — the owed gate

H019's surviving novel claim (after the λ100 §29 repositioning and
the λ103 L3 resolution) is the **C-CENSUS**: on the frozen exp-041
28-net cohort, **28/28 piece-merge nets are FLAT-RICH** (each has
≥ 1 in-box functional-wall concurrence, k = 3), and the exhaustive
detail pass found **48 in-box flats, 48/48 CROSS-AXIS** (each
concurrence involves a level-1 kink wall AND a level-2 masked-form
wall at a shared value-grid vertex). The λ100 adjudication gates any
FINDING-level registration on (i) exp-042's cross-prediction landing
and (ii) **a computed universe base rate (owed)**. This lane
delivers (ii): the SAME census methodology applied to the frozen
[2,2,2,1] LCG **universe** (10,000 nets, the λ92/exp-039 stream).

The question (both ways, §27 rule 8): is 28/28 flat-rich
**SURPRISING** (universe base rate ≪ 100% — the census's
discriminative claim strengthens) or **UNIVERSAL** (base rate ≈ 100%
— flat-richness is an architecture/universe property, and the
"selection/training creates concurrences" reading dies)?

## 2. Prompt-garble notes (recorded per the prompt's own clause;
## correct anchors used throughout)

1. The prompt calls the 28/28 cohort "trained piece-merge nets" /
   "the trained-cohort census". **Garble**: the 28/28 + 48/48 census
   (H019 dated layers 2026-11-21; commit 5d2075c) was computed on
   the frozen **exp-041 per-net wall data** — i.e. the **exp-038
   28-net BIASED LCG cohort** (pinned `fc1.random_net` stream,
   **W1 = I**, nonzero W2 rows/outw by construction; certified clean
   0/28 by the generalized λ92 detectors, premise-recheck
   adjudication a3c5169). No trained net is involved in the 28/48
   figures. The correct anchors: 28/28 = the biased LCG cohort;
   exp-042 (in flight) is the trained-net leg, evaluated at its own
   landing. The comparator ordered by the prompt (the λ92 universe)
   is used exactly as pinned.
2. The prompt's example bar parenthetical "≤ 60% (then 28/28 is a
   ≥ 10× enrichment)" is internally inconsistent for a per-net rate
   (1.00/0.60 = 1.67×, not 10×). Noted as garble; the declared bars
   below carry their own arithmetic. The prompt explicitly invites
   declaring the final form.
3. The prompt's "the box (likely (−2,2)² — verify from the
   artifacts, do not assume)": **verified = [−4,4]²** (run_fg2.py
   `BOXLO, BOXHI = F(-4), F(4)`; census script `M = F(4)`), NOT
   (−2,2)². The verified box is used.
4. The prompt says "the λ92 defect is confined to reps.build's
   GLUING — walls themselves are sound". **Sharpened from the λ92
   record (§2.4, §3.4)**: every wall *emitted* by reps.build is
   genuine, but on λ92 coincidence strata the emitted set can be
   INCOMPLETE (regime-B A≠B class lines and P2a level-1 lines never
   fire; 140 nets raise the f_B assert instead). The universe
   census therefore handles strata explicitly (§4.3); the cohort was
   certified free of all these configs, so its census is
   unaffected. The wall lines used at a flat are exact regardless.

## 3. The frozen artifacts used (READ-ONLY; copies with provenance)

- `experiments/exp-041-fg2-jumpvector-skeleton/run_fg2.py` — the
  wall/ground-truth machinery (ground_truth, seg_of_line,
  sides_jump, subsegment sampling; interpretation of functional
  flags) and the census box ±4.
- `experiments/exp-041-fg2-jumpvector-skeleton/results-net*.json` —
  the frozen 28-net wall records (READ ONLY; the validation
  anchors).
- `audits/scratch-h019-dim-battery/h019_triple_point_census.py` —
  the frozen flat census (`flats_of`, the flat-rich criterion).
- `audits/lambda99-h017-profile-seed/profile.py` — the validated
  copy of the λ92 universe stream (`lcg`, `v`, `build_params`,
  `detectors_l92`, `state_masked_forms`, `par_key`).
- `experiments/exp-028-hinge-expansions/run_fc1.py` (fc1) — loaded
  read-only via the sanctioned `_load` idiom (exp-041's own idiom) for
  `reps` and `random_net` in the COHORT validation only. fc1 has no
  module-level side effects on frozen data.
- `experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json` —
  frozen par_keys (stream validation anchor).
- `audits/scratch-l92/probe-l92-results.json` — frozen λ92 probe
  records (stream + stratum validation anchors). **probe_l92.py
  itself is NEVER imported** (module-level execution overwrites
  frozen data). `profile.py` is also NOT imported (its module-level
  generator `_g` advances on import; a second `build_params()` call
  would silently return the wrong stream) — the stream code is
  COPIED VERBATIM into the lane script with a fresh generator.

## 4. METHODOLOGY RECONSTRUCTION (Step 1 — pinned, exact)

### 4.1 The cohort and its census (what 28/28 + 48/48 measured)

- **Cohort**: 28 nets = exp-038 NETS list verbatim
  `[2,3,5,6,15,22,23,27,30, 7,8,9,10,11,12,14,16,17,18,19,20,21,24,26,29,
  1,4,25]` (= rand01–rand30 minus 13/28), built by
  `fc1.random_net(k)`: pinned LCG seed `1000k+7`, values
  `F(next(g) % 25 − 12, 6)` (1/6 grid), **W1 = I pinned**, W2 rows
  and outw nonzero by construction, b1 free (may be 0).
- **Census box**: **[−4,4]²** (`BOXLO, BOXHI = F(-4), F(4)`).
- **Walls**: `reps.build(net)["region"]["walls"]` — canonical
  (a,b,c) exact-Fraction lines, sign-canonicalized
  (`canonical_line`), deduped. Walls arise only from (a) same-parent
  one-form-bit cell adjacency → the differing masked form's zero
  line (**level-2 walls**), and (b) cross-parent hamming-1 adjacency
  → the level-1 unit's kink line `canonical_line(W1[i][0],
  W1[i][1], b1[i])` (**level-1 walls**). This is the basis of the
  origin classification in §4.4.
- **on_box**: the wall line's box-clipped segment on ±4 is
  nonempty (`seg_of_line`).
- **Subsegments**: on-box wall segments cut at every in-segment
  crossing with another on-box wall (exact pairwise line
  intersections).
- **Functional flag**: per subsegment, 5 interior sample points at
  parameter fractions k/6, k=1..5; per point the two-sided gradient
  jump via the dense pattern table (`sides_jump`; tie convention
  ≥0 → bit 1); functional ⟺ some subsegment has a nonzero sampled
  jump; `n_zero_jump_subseg` counts zero-jump subsegments (on
  functional walls these are the piece-merge extents). Sample-point
  anomalies (unroutable side) are recorded and exclude the
  subsegment from the functional assessment.
- **Piece-merge net**: ≥ 1 functional on-box wall with
  n_zero_jump_subseg ≥ 1 (the exp-041 measured 28/28).
- **Flat**: an exact point where ≥ 3 wall lines concur, within the
  census box (|x| ≤ 4, |y| ≤ 4; the frozen test excludes only
  strict > 4). `flats_of` verbatim (pairwise intersection → in-box
  test → count lines through the point within the CONSIDERED set →
  k ≥ 3; dedup by exact coordinates, k = max).
- **Flat-rich (per-net criterion)**: ≥ 1 in-box flat among
  FUNCTIONAL on-box walls (`flats_of(func)` nonempty).
- **Cross-axis**: the flat's concurring functional on-box walls
  include ≥ 1 **level-1-origin** wall AND ≥ 1 **level-2-origin**
  wall (origins per §4.4). The "shared value-grid vertex" is the
  recorded MECHANISM, not the definition. NOTE (honesty): the
  orchestrator's 48/48 detail-pass script was NOT committed (commit
  5d2075c touched only STATE.md + the H019 record) — this
  definition is RECONSTRUCTED from the record text and VALIDATED by
  reproducing 48/48 on the frozen cohort (anchor A2). Any deviation
  is recorded as a FAIL.
- **Cohort census results being compared** (frozen): 28/28
  flat-rich; 48 in-box flats; all k = 3; on every net functional-wall
  flats = all-wall flats; 48/48 cross-axis; every flat sits on a
  value-grid vertex (e.g. net 1: (−11/6, 1/3); net 11: its entire
  3-wall arrangement is one flat).

### 4.2 The universe (the comparator population)

- **Stream** (copied VERBATIM from profile.py l.112–135, itself the
  validated λ92 copy of probe_l92.py l.116–135): LCG
  `x ← (1664525·x + 1013904223) mod 2³²`, seed **20261120**; values
  `F(next(g) % 5 − 2)` ∈ {−2,−1,0,1,2}; draw order per net
  W1(4), b1(2), W2(4), b2(2), outw(2); 10,000 nets.
- **Indexing** (prompt-pinned): λ92 net n ↔ params[n−1], n
  1-based.
- **Net object**: `rp.Net([2,2,2,1], [(W1,b1),(W2,b2),
  ([[outw[0],outw[1]]],[F(0)])])`, all entries Fractions — the same
  construction fc1.random_net uses for its layers.
- The universe contains degenerate nets (zero W1 rows, dead units,
  f ≡ 0). They are NOT excluded (see §5.2) — a net with no
  functional on-box walls is honestly NOT flat-rich; per-stratum
  incidence is reported so no reading hides them.

### 4.3 The λ92 stratum handling (universe-specific, declared)

λ92 established, for this exact universe: (i) **140 nets** raise
reps.build's `f_B == pieces` assert (all carry coincidence
configs: D1 regime-B equal-term faces, D2a level-1 coincident
faces); (ii) **regime-B A≠B classes** (828 candidate nets, 1,005
class candidates) and **P2a level-1 coincidences** (203 nets) can
build silently with MISSING walls and/or misrouted pattern tables
(the W-stratum); (iii) **P2b zero-row nets** (172) are rescued
(derivation-backed hamming-1 rescue, 6/6 clean). The cohort was
certified free of ALL coincidence configs. Therefore:

- **Clean stratum (the cohort-matching condition, PRIMARY)**: a
  universe net is CLEAN iff the generalized λ92 parameter-level
  detectors (copied verbatim from profile.py `detectors_l92`) flag
  NOTHING: no level-2 regime-B class candidate (proportional-DISTINCT
  masked forms of live units, both outw nonzero, λ ≠ 1) in ANY of
  the 4 parent states, AND no level-1 config (P2a
  proportional-with-matching-bias rows; P2b zero row). This is
  exactly the condition the 28-net cohort was certified under
  (0/28). On CLEAN nets the wall set is complete and functional
  flags trustworthy (λ92 §2.5 sufficient-simple logic + the
  cohort precedent).
- **Flagged nets** (any detector fires): the census still runs and
  records, but the net is EXCLUDED from the primary rate; its
  records carry an explicit `stratum_unreliable` caveat
  (missing-wall/misroute faces possible by derivation). Build
  failures (the 140-skip class) are recorded as FAIL records with
  the assert payload.
- **Census-complete requirement (primary denominator)**: a clean
  net enters the primary rate iff reps.build returns, every on-box
  wall's functional status is determined (no all-unroutable wall),
  and every sampled subsegment routed (anomaly count 0 — the
  cohort had 0/28). Clean nets that are NOT census-complete are
  FAIL-recorded and excluded with reason; if > 5% of the clean
  subsample, the primary rate's verdict carries a censoring
  caveat (frozen rule).
- **certified box vs census box**: reps.build computes cells on the
  net's certified box [−M,M]² (`certified_box` returns
  (constraints, M) — the scalar M is recorded per net). If M < 4
  the census box exceeds the certified box; sample points outside
  route nowhere (recorded as anomalies) — handled by the
  census-complete rule above, per the frozen methodology's own
  anomaly semantics. M per net is recorded.

### 4.4 Wall-origin classification (for cross-axis; reconstructed)

- **L1 kink lines**: {`canonical_line(W1[i][0], W1[i][1], b1[i])` :
  i ∈ {0,1}, (W1[i][0], W1[i][1]) ≠ (0,0)}.
- **L2 masked-form lines**: {`canonical_line(r0, r1, bb)` : state s ∈
  {0,1}², live unit j (outw[j] ≠ 0), masked form (r, bb) of unit j
  at s with r ≠ (0,0)} (masked-form formula copied VERBATIM from
  profile.py `state_masked_forms`).
- A wall's **origin set** = {L1} ∩ membership, {L2} ∩ membership
  (both possible). **Machinery invariant (checked per net,
  preregistered)**: every wall emitted by reps.build has a NONEMPTY
  origin set (walls arise only from the two branches above);
  violation = FAIL record.
- **Cross-axis flat**: ≥ 1 concurring functional wall with L1 ∈
  origin AND ≥ 1 with L2 ∈ origin. Per-wall origin sets are stored
  per flat in the JSON records so alternative readings are
  computable post hoc.

### 4.5 Exactness discipline

Exact Fractions everywhere in the census path (walls, forms,
intersections, concurrence, jumps, functional flags, flat
coordinates). All line tuples loaded from strings are coerced
`F(...)` at load (the λ105-prompt and witness-#1 lesson: int
coefficients divided in Python produce silent floats). Clopper–
Pearson CIs are float statistical summaries computed FROM the exact
counts (declared; the only float surface, display-only).

## 5. PREREGISTERED DESIGN (Step 2 — frozen at this file's creating
## commit)

### 5.1 Estimands

- **PRIMARY**: p = P(net is flat-rich | CLEAN stratum of the frozen
  universe, census-complete) — the cohort-matching base rate. The
  bars read the subsample point estimate p̂ (§5.4).
- **SECONDARY (context, reported with CIs)**: raw subsample rate
  (all 500 sampled nets; build-fail/census-incomplete = censored
  class, reported separately); flagged-stratum rate (with the
  unreliability caveat); per-stratum flat counts; flats-per-net
  distribution; piece-merge incidence.
- **Cross-axis rate**: q = P(in-box functional-wall flat is
  cross-axis | clean, census-complete nets). Cohort datum: 48/48.
- **Piece-merge converse (secondary both-way)**: among clean,
  census-complete nets WITH piece-merge evidence, the flat-rich
  fraction. Cohort datum: 28/28. ANY counterexample net is an
  honest recorded datum (the flat-localization converse falsified
  at universe level) — recorded for adjudication, not silenced by
  a rate.

### 5.2 Exclusions (stated, matched to the cohort census)

The cohort census's implicit exclusions were its DESIGN conditions:
W1 = I; W2 rows and outw nonzero; zero-bias allowed; no λ92
coincidence configs (certified after the fact); all nets
wall-bearing. The universe comparator reproduces the
**coincidence-free condition** via the clean-stratum flag (the one
condition that is both cohort-certified and machinery-relevant).
It does NOT reproduce W1 = I or the nonzero-weight design (the
universe draws its own parameters — that is the point of a universe
base rate); this is a recorded SCOPE CAVEAT on every enrichment
comparison (cohort distribution ≠ universe distribution in two
design axes). f ≡ 0 nets, dead-unit nets, zero-row nets are NOT
excluded from the raw rate (they are honestly not-flat-rich;
their incidence is reported), and P2b nets enter neither the
primary (flagged) nor distort the raw rate silently (flagged
stratum reported separately).

### 5.3 Sample (frozen) + timing pilot + decision tree (frozen)

- **Draw rule (frozen)**: `g = lcg_stream(20261122)` (the pinned
  generator copied verbatim); repeatedly `u = next(g) % 10000`; net
  id = u + 1 (1-based); collect the FIRST 500 DISTINCT ids; run in
  sorted id order. The 500 ids are fully determined by the seed —
  no discretionary choice. **Pilot** = the first 10 distinct ids of
  the SAME stream (a subset of the sample; their records count in
  the main run; per-net wall-clock recorded).
- **Parameter-level scan** (seconds, exact): detectors on ALL
  10,000 nets → exact stratum sizes (context; no build). Expected
  anchors: ≈ 828 regime-B candidate nets, 203 P2a, 172 P2b (λ92
  §3.4), and the 140 frozen skip ids all flagged.
- **Decision tree (frozen, read off the recorded pilot)**:
  1. Projected full-universe census time = pilot mean × 10,000.
     If ≤ 20 min → run the FULL universe (all rates exact counts).
  2. Else if projected 500-net run (pilot mean × 500, plus pilot
     max × 500 recorded as worst case) ≤ 30 min → run the 500-net
     subsample in the auditor-compute slot (nice 19, single
     process, python3 -u, concurrent with exp-042 only, nothing
     heavier).
  3. Else STOP, record, and STAGE the run for the orchestrator
     (heavy-serial slot) — do not run.
  Per the prompt: any single pilot net > 5 s is noted in the
  report.

### 5.4 BOTH-WAY bars (§27 rule 8) — FROZEN

All bars read the point estimate on the preregistered sample;
exact Clopper–Pearson 95% two-sided CIs are reported alongside
every rate. Mechanical boundary rule (frozen): if a fired bar's 95%
CI crosses the bar threshold, the verdict is recorded as "fires
(weak, CI-crossing)"; a bar whose point estimate does not reach its
threshold does NOT fire, whatever the CI.

- **BAR-SURPRISING** (flat-rich, primary): p̂ ≤ 0.60 → the cohort's
  28/28 is an enrichment ≥ 1.00/p̂ (≥ 1.67×); the census's
  discriminative claim STRENGTHENS (flat-richness distinguishes
  the cohort from the universe).
- **BAR-UNIVERSAL** (flat-rich, primary): p̂ ≥ 0.95 → flat-richness
  is a property of the ARCHITECTURE/universe, not of the cohort's
  selection; the census claim must be REFRAMED (the "selection
  creates concurrences" reading dies; the H019 census's
  discriminative value is killed at this scope).
- **Intermediate band** (0.60 < p̂ < 0.95): report p̂ with exact CP
  CI + enrichment factor 1.00/p̂ vs the cohort's 28/28; FINDING
  language calibrated to the measured rate at the exp-042 landing
  adjudication (per the prompt).
- **BAR-X-SURPRISING** (cross-axis): q̂ ≤ 0.60 → the cohort's 48/48
  cross-axis structure is enriched over the universe; the
  value-grid mechanism claim sharpens as cohort-discriminative.
- **BAR-X-UNIVERSAL** (cross-axis): q̂ ≥ 0.95 → cross-axis structure
  is universal in this universe's flats; the mechanism is an
  architecture/universe law, not a cohort signature.
- **Intermediate**: CP CI + 1.00/q̂ enrichment vs 48/48.
- **BAR-PM-CONVERSE** (secondary, recorded for adjudication):
  among clean census-complete piece-merge nets, flat-rich fraction
  = 100% would EXTEND the cohort's KILL-logic converse to the
  universe; ANY counterexample (piece-merge + no in-box functional
  flat) is an honest FAIL-datum recorded net-by-net (it would
  falsify flat-localized piece-merge at universe level).

### 5.5 CI method (declared)

Clopper–Pearson exact two-sided 95%: lower = Beta⁻¹(α/2; k, n−k+1)
(0 if k = 0), upper = Beta⁻¹(1−α/2; k+1, n−k) (1 if k = n);
implemented by bisection on the regularized incomplete beta
(math.lgamma-based continued-fraction-free numeric integration of
the Beta density is NOT used; instead the standard monotone
bisection on the exact binomial tail sum computed in log-space via
math.lgamma) — a float statistical summary computed from exact
integer counts; declared as the only float surface.

### 5.6 Compute discipline (frozen)

Single process, `nice -n 19`, `python3 -u`, ONE auditor-compute
slot concurrent with the in-flight exp-042 (PID 78473 verified the
sole active compute at lane start via ps audit) and NOTHING
heavier; repo read-only EXCEPT `audits/lambda105-census-base-rate/`;
never import probe_l92.py; frozen JSONs read-only; incremental
commits (prefix "λ105 base-rate:"); push at checkpoints.

### 5.7 Machinery-validation anchors (recorded BEFORE the main run;
### run after this file's creating commit, results as dated layers)

- **A1**: re-run the frozen `h019_triple_point_census.py` (read-only;
  prints only) → must reproduce 28/28 flat-rich, per-net flat
  counts/k-lists summing to 48, all k = 3.
- **A2**: the lane's RECONSTRUCTED census on the same 28 cohort
  nets (via fc1.random_net + copied ground-truth machinery) →
  identical per-net flat counts, k-lists and flat coordinates
  (spot anchors: net 1 has a flat at (−11/6, 1/3); net 11's flat
  count = 1 covering its whole 3-wall arrangement); AND 48/48
  cross-axis under §4.4; AND the wall-origin invariant holds on
  all 28 nets; AND functional-wall flats = all-wall flats per net.
- **A3**: the lane's copied stream byte-reproduces the frozen
  par_keys (keys-fg-p1b.json) on ≥ 100 spot nets including n ∈
  {1, 113, 175, 2193} (λ92's witness ids); the frozen 140 skip ids
  are all detector-flagged by the copied detectors.
- **A4**: the parameter scan reproduces the λ92 recorded stratum
  counts (828 regime-B candidate nets; 203 P2a; 172 P2b; overlaps
  reported).
- **A5**: pilot records per-net wall-clock; per-net > 5 s noted.

## 6. Deliverables (planned)

- `base_rate_census.py` — the lane script (copied machinery with
  dated provenance headers; modes: validate-cohort / scan-params /
  pilot / run).
- `records/netNNNN.json` — per-net census records (params hash,
  stratum flags, build outcome, certified M, walls summary,
  functional/subsegment data, flats with coordinates + per-wall
  origin sets, cross-axis flags, piece-merge counts, timing).
- `pilot-output.txt`, `run-output.txt` — verbatim transcripts.
- `summary.json` + the rate tables + CIs + enrichment factors in
  this report's dated results layer.
- Honest FAIL records (build failures, census-incomplete nets,
  invariant violations) — never silently dropped.

## 7. RESULTS (dated layers appended below after the run)

### DATED RESULTS LAYER 2026-11-22 (worker, first-hand): Step 1
### methodology reconstruction VALIDATED (anchors A1–A4) + timing
### pilot (A5) → the FROZEN decision tree selects the FULL UNIVERSE

All validation ran AFTER the preregistration commit (2fd9c24);
transcripts in this directory.

- **A1 PASS** (`a1-frozen-census-rerun.txt`): the frozen
  `h019_triple_point_census.py` re-run reproduces the record exactly
  — 28/28 piece-merge, 28/28 flat-rich; mechanically parsed total
  **48** in-box functional-wall flats, **48** all-wall flats
  (identical per net), every flat k = 3.
- **A2 PASS** (`a2-cohort-validation.txt`): the lane's RECONSTRUCTED
  census on the same 28 cohort nets reproduces everything exactly:
  28/28 flat-rich, 28/28 piece-merge, **48** flats, **48/48
  cross-axis** under the reconstructed origin classification
  (§4.4), per-net flat counts and k-lists identical to the frozen
  census; the wall-origin invariant holds on all 154 cohort walls
  (0 violations — every emitted wall has ≥ 1 origin); 0 sampling
  anomalies; oracle spot-check 10/10 on every net; spot anchors
  confirmed (net 1's single flat at (−11/6, 1/3); net 11: 3 walls,
  1 flat). The 48/48 cross-axis detail-pass script was indeed never
  committed by the orchestrator (verified: commit 5d2075c touched
  only STATE.md + the H019 record); the reconstruction now
  reproduces its result, closing that gap.
- **A3 PASS** (`a3a4-param-scan.txt`): the copied universe stream
  byte-reproduces the frozen exp-039 par_keys (43 spot nets
  incl. n ∈ {1, 113, 175, 2193} and 40 frozen skip ids: 0
  mismatches); the copied λ92 Phase-D detectors flag all **140/140**
  frozen skip ids.
- **A4 PASS** (`scan-params.json`): the full-universe parameter
  scan reproduces λ92's recorded stratum counts EXACTLY — 828
  regime-B candidate nets, 203 P2a, 172 P2b (overlaps: 828+203+172
  = 1,203 vs 1,179 flagged → 24 double-flagged); **clean stratum =
  8,821/10,000 (88.21%)**. Scan wall-clock 0.8 s.
- **A5 PILOT** (`pilot-output.txt`): the frozen draw (seed 20261122)
  yields pilot ids [3082, 7813, 1844, 6439, 5246, 329, 360, 155,
  8242, 6941] (first 10 distinct; the full 500-id sample is fixed:
  min 24, max 9,988). Per-net census cost: **mean 0.089 s, max
  0.463 s** (no net > 5 s); 0 sampling anomalies. **Projected
  full-universe census: 14.9 min ≤ 20 min** → per the FROZEN
  decision tree (§5.3 rule 1) the main run is the **FULL UNIVERSE**
  (exact counts over all 10,000 nets; the 500-id subsample remains
  recorded and unused for the bars — the full census makes the
  rates population values; the frozen bars read the same point
  estimates, now exact). Deliverable-layout note (dated, not a
  design change): with 10,000 nets the per-net records are realized
  as one JSON record per line in `census-records.jsonl` (the
  authoritative per-net records; resumable) rather than 10,000
  separate files; the frozen 500-net `records/` layout was used for
  the pilot records.
- Pilot observations (10 nets, no inference drawn): universe nets
  are far less wall-rich than the biased cohort (0–6 walls vs 3–7);
  census-box exceedance of the certified box occurs (net 3082,
  M = 3 < 4) without sampling anomalies; flagged and f-degenerate
  nets occur as expected.

**Main run: LAUNCHED** (full universe, single process, nice 19,
python3 -u, concurrent with exp-042 only).

### DATED RESULTS LAYER 2026-11-21 (worker, first-hand): MAIN RUN
### COMPLETE — full-universe census, all 10,000 nets

- **Run**: 10,000/10,000 per-net records; wall-clock 1,254.8 s
  (≈ 20.9 min; single process, nice 19, concurrent with exp-042
  only). Transcript `run-full-output.txt`; authoritative per-net
  records `census-records.jsonl` (one JSON record per net, id order
  1–10,000 verified); summary `summary.json` +
  `summary-output.txt`.
- **Pre-summary bug fix, disclosed** (commit 31351c3, BEFORE any
  summary computation): the CP bisection (declared §5.5) had its
  two tail thresholds swapped and the monotonicity direction
  inverted — every interval collapsed to (0, 1). Caught by the
  k = n and k = 0 sanity anchors, fixed, and verified against
  `scipy.stats.beta.ppf` to ≤ 1.6e-13 across five cases including
  (8800, 10000). No number reported in any earlier layer used the
  broken function. The same commit also restored
  `mode_validate_cohort` (an uncommitted edit had renamed it to
  `main`, shadowing the dispatcher) and added the `--summary`
  dispatch.
- **Coverage / strata** (all 10,000 nets): build-fail 140 — all
  140 in the λ92 frozen skip class, all flagged (matches A3
  exactly); built OK 9,860; **clean 8,821 / flagged 1,039** (clean
  count matches A4's 8,821 exactly).
- **Census completeness (FAIL records, honest)**: clean
  census-complete **7,754**; clean census-INCOMPLETE **1,067** —
  every one of the 1,067 fails for the single reason
  `census_box_exceeds_certified` (the net's certified M does not
  cover the [−4, 4]² census box; 357 of them are 0-wall nets).
  Among those 1,067 there are **zero** anomalous subsegments,
  zero undetermined walls, zero origin violations, zero oracle
  mismatches — a certification-depth limitation, not a
  data-integrity failure. Robustness number: flat-rich among ALL
  clean built nets = 3,902/8,821 = 0.44235 — the primary reading
  below is robust to the completeness restriction (both far below
  the 0.60 bar).
- **PRIMARY — flat-rich rate (clean census-complete)**:
  **3,737 / 7,754 = 0.481945**, CP95 [0.470767, 0.493136]
  (population value; the CP interval is vacuous-conservative
  context per the frozen note).
- **CROSS-AXIS rate** (in-box functional-wall flats, clean
  census-complete): **5,588 / 5,660 = 0.987279**, CP95
  [0.984007, 0.990034]. k-histogram of flats: **{k=3: 5,625,
  k=4: 35}** — k = 4 flats exist in the universe (absent from
  the frozen cohort, which was all k = 3). 72 single-axis flats
  recorded net-by-net in `summary.json` (`fails.single_axis_flats`).
- **PM-CONVERSE**: piece-merge nets among clean census-complete:
  3,763; flat-rich among them 3,734 (**99.23%**); COUNTEREXAMPLES
  **29** (piece-merge + no in-box functional flat) — ids 243, 833,
  852, 950, 2462, 2638, 2776, 2805, 3039, 3469, 3705, 3713, 4096,
  4717, 5183, 5430, 5797, 6167, 6308, 6391, … (full list in
  `summary.json`). The cohort's 100% converse does NOT extend to
  the universe.
- **Secondary**: raw rate (all built) 4,295/9,860 = 0.435598
  (censored by the 140 flagged build-fails); flagged stratum
  (caveat: wall sets possibly incomplete): flat-rich 393/1,039
  built, 660 census-complete. Origin violations: **70 nets, ALL
  in the flagged stratum** (clean stratum: zero).
- **Walls/structure context** (clean census-complete): mean
  walls/net 2.870 (biased cohort: 154/28 = 5.500); max 8;
  0-wall nets 1,195; no-functional-wall nets 1,215; mean flats per
  flat-rich net 1.515 (cohort: 48/28 = 1.714). The universe is far
  less wall-rich than the cohort, as the pilot suggested.
- **Enrichment vs the frozen cohort figures**: flat-rich
  28/28 vs p̂ = 0.481945 → **1.00/p̂ = 2.07×** (the prompt's "10×"
  parenthetical remains recorded garble; 1/0.4819 ≈ 2.07);
  cross-axis 48/48 vs q̂ = 0.987279 → 1.00/q̂ = 1.01×.
- **Consistency slice**: the frozen 500-id sample inside the full
  census: flat-rich 190/394 = 0.4822 (clean-complete slice) —
  consistent with the population 0.4819.

## 8. VERDICT (dated layer below; read against the FROZEN §5.4 bars
## only; PROVISIONAL §28 — the orchestrator adjudicates)

### DATED VERDICT LAYER 2026-11-21 (worker, first-hand; mechanical
### reading of the frozen §5.4 bars on the full-universe population
### values)

- **BAR-SURPRISING (flat-rich, primary): FIRES — STRONG.**
  p̂ = 0.481945 ≤ 0.60, and the CP95 upper bound 0.493136 < 0.60
  (no CI-crossing). The cohort's 28/28 is a **2.07× enrichment**
  over the universe base rate: flat-richness at the cohort's scope
  is genuinely selection-discriminative — the census claim
  STRENGTHENS as a cohort-distinguishing signal, and the
  "flat-richness is generic" reading at cohort scope dies.
- **BAR-UNIVERSAL (flat-rich, primary): does NOT fire.**
  p̂ = 0.482 ≪ 0.95. The architecture/universe-law reading of
  flat-richness is killed at this scope; no reframing required.
- **BAR-X-UNIVERSAL (cross-axis): FIRES — STRONG.**
  q̂ = 0.987279 ≥ 0.95, CP95 lower bound 0.984007 ≥ 0.95 (no
  CI-crossing). Cross-axis structure is effectively an
  architecture/universe law (98.7% of in-box functional-wall
  flats), not a cohort signature — the H019 value-grid mechanism
  claim at universe scope survives as near-universal, with the
  honest caveat of 72/5,660 single-axis flats (recorded
  net-by-net). BAR-X-SURPRISING correspondingly does NOT fire
  (enrichment 1.01× ≈ none).
- **BAR-PM-CONVERSE (secondary): FAIL-datum recorded.** 29
  counterexamples among 3,763 clean census-complete piece-merge
  nets (99.23% hold). The cohort's KILL-logic converse does NOT
  extend as a 100% law to the universe: flat-localized
  piece-merge is FALSIFIED as a universal claim, while remaining
  a 99.2% regularity. Recorded for adjudication; no bar was
  preregistered on this one beyond the honest-fail recording rule.
- **Verdict, one line**: the λ105 census splits the H019 C-CENSUS
  claim — flat-richness is a **2.07× cohort-enrichged** property
  (BAR-SURPRISING, strong) while cross-axis structure is
  **near-universal** in the universe's flats (BAR-X-UNIVERSAL,
  strong), and the piece-merge converse breaks at 29/3,763
  (honest FAIL). All FAIL records (1,067 clean census-incomplete
  — every one a certified-M/box depth limitation with zero
  integrity anomalies; 140 flagged build-fails; 72 single-axis
  flats; 29 PM counterexamples; 70 flagged-stratum origin
  violations) are in `summary.json`. **PROVISIONAL (§28)** — the
  orchestrator adjudicates at the exp-042 landing.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — the split verdict stands: flat-richness is 2.07× cohort-enriched (STRONG), cross-axis structure is a near-universe law (STRONG), the piece-merge converse is falsified at universe level (29 counterexamples, hand-verified)

First-hand verification performed before acceptance:

1. **Coverage:** 10,000/10,000 records (wc -l, first-hand).
2. **Aggregation:** the orchestrator re-ran `--summary` on the
   frozen records: EVERY number byte-reproduces (p̂ = 3737/7754 =
   0.481945 [CP95 0.470767, 0.493136]; q̂ = 5588/5660 = 0.987279
   [CP95 0.984007, 0.990034]; 29 PM counterexamples among 3,763
   piece-merge nets, 99.23% hold; enrichment 2.07× vs 28/28 and
   1.01× vs 48/48; the frozen-500 consistency slice 190/394 =
   0.4822 matches the full rate; 140 build-fails = the λ92
   skip class; 1,067 clean census-incomplete FAIL records; the
   working tree was left CLEAN by the re-run — the summary is
   deterministic from the frozen records).
3. **Bar reading vs the frozen §5.4:** mechanical and correct —
   BAR-SURPRISING fires STRONG (p̂ = 0.4819 ≤ 0.60, CP upper
   0.4931 < 0.60, no CI-crossing); BAR-UNIVERSAL does not fire
   (0.482 ≪ 0.95); BAR-X-UNIVERSAL fires STRONG (q̂ = 0.9873 ≥
   0.95, CP lower 0.9840 ≥ 0.95); BAR-X-SURPRISING does not
   fire (1.01× ≈ no enrichment). The boundary rule was applied
   as frozen.
4. **The PM-converse counterexample spot-verified BY HAND:**
   net 243 (record fields: piece_merge_net = True with
   piece_merge_walls = 1; flat_rich = False; n_flats_all = 1,
   n_flats_func = 0). The orchestrator rebuilt the net from the
   stored params and hand-evaluated: the level-2 rows are
   DUPLICATES ([-1,1], b=−2 twice → u₁ = u₂ — the piece-merge
   structure, matching piece_merge_walls = 1); the functional
   wall is y = −4 (L2 origin — the u-kink at h₂ = 2, exactly the
   record's ['0','1','4'] line); the wall x = −1/2 is DEAD
   (['2','0','1'], functional = False — f does not kink across
   it on the box); f = 0 on {y ≥ −2} ∪ {x ≤ −1/2, y ≥ −4} with
   f = 3(y+4) below — so the single in-box flat is bounded by
   the DEAD wall, an all-wall flat but NOT a functional-wall
   flat. The counterexample is REAL per the frozen convention.
5. **Convention note (recorded, binding):** the flat/functional
   classification convention is the one frozen in this lane's
   preregistered code, which reproduced the frozen cohort census
   exactly (A1/A2, commit fc379ad: 28/28 + 48 flats + 48/48
   cross-axis; oracle 10/10 × 28; stream + detectors
   byte-validated vs λ92). The orchestrator accepts the
   classifications under THAT frozen convention.

**Adjudicated consequences (the H019 record's dated base-rate
layer follows):**

- **C-CENSUS's discriminative leg STRENGTHENS:** the biased-LCG
  cohort's 28/28 flat-richness is a 2.07× enrichment over the
  universe base rate 0.4819 — selection-discriminative at the
  preregistered strong bar.
- **C-CENSUS's cross-axis leg is REFRAMED as a UNIVERSE LAW, not
  a cohort signature:** 98.7% of the universe's in-box
  functional-wall flats are cross-axis (48/48 → q̂ = 0.9873,
  1.01× enrichment = none). The value-grid vertex-coincidence
  mechanism is near-universal at this architecture/scope —
  the honest claim is architecture-level, not cohort-level.
- **A NEW NEGATIVE RESULT is registered:** the cohort's
  KILL-logic converse (piece-merge ⟹ flat-rich) is FALSIFIED as
  a universal claim — 29/3,763 counterexamples (99.2% remains a
  regularity, never a law). Net-verified by hand (see 4).
- **A consistency datum for λ103:** the universe flat k-histogram
  is {k=3: 5,625, k=4: 35} — k=3 covers 99.4% of flats; the SC1
  census convention (adopted at 3-flats, "the dominant stratum")
  is thereby confirmed dominant at universe scale.

**VERDICT: ACCEPT. The λ105 universe base rate is landed and
binding for the exp-042 adjudication's FINDING language
calibration (per the frozen §5.4 intermediate-band rule).**
