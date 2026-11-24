# λ201 (unit 217) — W15-A PIECES-QUOTIENT-VALIDATION · THE PILOT ONLY: the 23-class pieces quotient's extension on genuinely fresh generator draws — per-draw compile cost measured on 3 draws, clause (a) run on them, the full draw count DERIVED

- **Status: SKELETON — write-first, frozen and committed + PUSHED BEFORE any
  implementation or measurement (the λ79/λ90/λ134/λ135/λ155/λ165/λ172/λ178/λ190
  lesson). Results append below as dated layers only, never retro-edited.
  PROVISIONAL (§28 two-hands regime) until the orchestrator's first-hand
  adjudication. ALL PROVISIONAL §28.**
- **Fired**: 2026-11-22 (clock-read at compose: `Sun Nov 22 07:52:15 CET
  2026`, read verbatim from `date` at compose time — the timestamp-erratum
  binding rule), per the AMENDED wave-15 register §A1 (audits/
  lambda197-wave15-register/report.md l.401–410, commit 0d3fe4b — **the
  amendment GOVERNS; the register's original §2 W15-A text is SUPERSEDED as
  dated**) + the DATED RENUMBERING AMENDMENT (l.458–473: the W15-A pilot's
  register §3 label λ200/216 is superseded by the RENUMBERED label
  **λ201/217**, which governs; both label sets carried here per the
  renumbering amendment). Lane: **λ201 / unit 217** (unit = λ+16: 201+16=217 ✓),
  **PILOT ONLY, ≤ 1 CPU-min, nice 19, single process** — the FULL draw set is
  a SEPARATE lane/labeled stage after this pilot's numbers land; the pilot
  NEVER fires the full set itself.
- **Race guard (read FIRST-HAND at this opening):** the CRITIC-PROTOCOL tail
  (knowledge/CRITIC-PROTOCOL.md, read at the lane's opening) currently reads
  **NEXT FREE: λ200 / unit 216**, held by the IN-FLIGHT W15-C
  CARRIER-PERSISTENCE lane (its machinery + L0-pins commit 989c4ca is on the
  wall; its untracked working files visible via `git status` ONLY — NEVER
  opened, NEVER read, NEVER staged, never screened against as if free; status
  via git log + git status only). **THIS lane's pre-assigned label is
  λ201/217.** The tail is RE-READ in full immediately before EVERY commit of
  this lane. Close branches (frozen here, per the λ183/λ187/λ193/λ194/λ195
  in-place precedent): (a) if W15-C's amendment has landed and the tail reads
  NEXT FREE λ201/217 → this lane's ONE dated amendment consumes λ201/217 and
  advances the marker to **NEXT FREE λ202/218** (the W15-D lane's held label
  per the renumbered dispositions); (b) else (W15-C still in flight, marker
  still λ200/216) → this lane's amendment consumes its held label
  **λ201/217 IN PLACE** WITHOUT moving the marker, leaving a NOTE AT THIS
  MARKER instructing W15-C's close to advance past the in-place λ201/217 to
  λ202/218; (c) any tail state not covered by (a)/(b) → recorded as a DATED
  NOTE in the amendment, the tail governs, never a retro-edit, never a
  double-consume, appends only.

---

## 0. BINDING GATES (declared before any work)

1. **First-hand reads (DONE at skeleton time, BEFORE this file was
   written)**: the amended wave-15 register §A1 + §A6 + §A7 + the renumbering
   amendment (audits/lambda197-wave15-register/report.md, read IN FULL
   first-hand); the CRITIC-PROTOCOL ledger tail first-hand; **the λ190 record
   FIRST-HAND** (audits/lambda190-pieces-closed/results-l190.json — the
   `t23_quotient.class_map` field: 23 classes, each `{class_vector (8 ints),
   nets, pieces_values, representative}`; `q_pieces` (23 values);
   `pieces_class_constancy: true`; 9 distinct pieces values — all read
   directly, not from any summary); **the λ181 LCG draw machinery FIRST-HAND**
   (audits/lambda178-value-ladder4/l178_grid_census.py `lcg_stream` l.94–99 +
   `build_params` l.102–121 — the pinned λ92/universe LCG stream
   `x ← (1664525·x + 1013904223) mod 2³²`, the λ178/λ181 11-value integer
   grid `v = F(next(g) % 11 − 5)`, 14 values per net in the pinned order
   W1(4), b1(2), W2(4), b2(2), outw(2), 10,000 nets, seed 20261120 — the
   machinery λ181 consumed for ids 1001..2000); the 8-key definitions
   first-hand at their sources (λ190 `ORIG8` l.114–123; λ150
   `stage_keys`/`c_geo_of_lines` l.295–389; λ127 `calibrate_net` l.756–764;
   λ126 `measure_net` l.160–174 + engine1 l.46–81; λ134 `kv_census` l.272–341;
   λ112 `build_sc1_form`; λ148 `build_reduced_form` l.1892–1968; λ157/
   λ158 `composite_skip` l.514–616); the λ158 record's `composite.phases`
   (the pieces value's own frozen provenance: rand02 → 351).
2. **The lane's own targeted scan** runs AFTER this skeleton is committed
   (control probe FIRST; failures recorded + retried; scan-grade only,
   never exhaustive) and lands as the dated §8 layer. The genre-kin
   first-hand read duty (the register's §0: **2611.23846**, two-block shallow
   ReLU pattern varieties — genre kin to W15-A's quotient reasoning) is
   discharged at scan time with the delta declared.
3. **Compute policy**: ≤ 1 CPU-min for the REGISTERED pilot run (3 fresh
   draws, all per-draw stages incl. the compile-cost measurement), nice 19,
   single process; the anchors control battery + the freshness control + the
   wrapper re-run are ledgered separately (the λ199 cost-honesty convention:
   the ceiling binds the registered run; the ledger carries all-in). **TRAP
   (frozen, HIGH): the per-draw compile cost is the ceiling risk — if 3
   draws already exceed the pilot budget, STOP, record the measured cost,
   and report (the conditional re-adjudication idiom, never a silent
   overrun).** exp-045 (H009, PID 55101, alive at the read-only opening ps
   check — 564 CPU-min) NEVER touched, never relaunched, never screened
   against as if free.
4. **Discipline (binding)**: exact `fractions.Fraction` in EVERY key value,
   count, cost datum, and bar decision (F3: any float in a decision path =
   KILL; floats ONLY in timing records); **f226537 never-structural-identity
   on any byte restatement** (every byte-match claim in this lane is a
   byte-identity claim against a pinned file, never a structural-identity
   claim); **identity-grade ≠ cost-grade (λ190) on every restatement** (the
   pieces values are COST-grade pipeline-phase op counts — the λ157
   pieces-phase count — NEVER piece counts of the function; the quotient is a
   cost-grade classification); **the site-class rider** (the W13-C kink-site
   L2 datum and the combo-site L1 datum are DISTINCT site classes — stated
   wherever site classes appear; this lane measures NO site classes, the
   rider carried and marked non-applicable-vacuous here); `probe_pair87.py`
   and `l78-fg-p1-verify2.py` NEVER imported (asserted at run end);
   `audits/lambda200-carrier-persistence/` (the in-flight W15-C lane's
   directory) NEVER opened; closed lanes read-only for substrate joins only;
   the untracked verify-output.txt NEVER staged; targeted git adds only
   (never `git add -A`). Read-write EXCEPT: this lane's own directory
   `audits/lambda201-pieces-quotient-pilot/` (+ the STATE.md tail at close +
   the ONE dated CRITIC-PROTOCOL amendment at close). Both-way bar reading;
   graded middles reported as measured, never elevated; bar text VERBATIM,
   never shopped.

---

## 1. THE OBJECT (the amended register §A1, VERBATIM — the amendment GOVERNS)

> **The amended object:** validate the 23-class pieces quotient's EXTENSION
> on genuinely fresh data — fresh generator draws (the λ181 LCG draw
> machinery, fresh seed block pinned at freeze) whose original-8-key vectors
> are computed parameter-side; a draw whose key vector COINCIDES with one of
> the 23 frozen class vectors must carry exactly that class's frozen pieces
> value(s).

**THIS FIRING = THE PILOT ONLY (≤ 1 CPU-min CPU cost):** measure the
per-draw compile cost on 3 draws + run clause (a) on them; the FULL draw
count is DERIVED at freeze from the measured cost within ≤ 10 CPU-min —
never silently blown (the conditional re-adjudication idiom: state the
derived draw count + the arithmetic in this report). **The full run fires
as a SEPARATE lane/labeled stage after the pilot's numbers land — DO NOT
run the full set in this lane.**

## 2. THE FROZEN BARS (the amended register §A1, VERBATIM, both-way;
## transcribed UNCHANGED; later changes only as dated layers)

- **(a) CLASS-CONSISTENCY (binding):** every fresh draw whose 8-key vector
  equals a frozen class vector carries EXACTLY that class's frozen pieces
  value(s) — any mismatch ⇒ the quotient's extension FALSIFIED (a
  discovery-grade datum either way: 0 mismatches ⇒ the quotient extends;
  ≥ 1 ⇒ it does not).
- **(b) COVERAGE (binding, both outcomes registrable):** fresh draws landing
  in NO frozen class — = 0 ⇒ the 23 classes cover fresh draws at the sample;
  ≥ 1 ⇒ new key-vector classes exist (report-only disposition, informative
  either way, never a failure).
- **PILOT (≤ 1 CPU-min):** measure the per-draw compile cost on 3 draws +
  run clause (a) on them; the FULL draw count is DERIVED at freeze from the
  measured cost within ≤ 10 CPU-min — never silently blown (the conditional
  re-adjudication idiom).

**Trap (frozen, VERBATIM):** HIGH — the per-draw compile cost is the
ceiling risk (the pilot gates it); the 8-key vector definition must
byte-match λ190's `class_map` vectors.

**Reading discipline for the pilot's 3-draw size (frozen here before any
run):** clause (a) reads on the matched draws among the 3 (0 mismatches
over the matched set ⇒ consistency holds AT THE PILOT SAMPLE — the full
sample is the separate full run's; ≥ 1 mismatch ⇒ FALSIFIED at the pilot
already); a pilot with 0 matched draws reports clause (a) as
"0 matched draws at the 3-draw sample — the clause's statistic is
PRODUCIBLE (the anchor control exercises the exact match→compile→compare
statistic end-to-end) and its 0-mismatch branch reads vacuously-clean at
this size, the coverage clause carrying the informative load" — never
elevated, never shopped. Clause (b) reads on all 3 draws (matched or not).

## 3. THE A6 PRE-CHECK (the amended register §A1 pre-check, VERBATIM —
## the A6 template revision is BINDING on this firing)

> **Pre-check (amended):** the class-consistency clause's statistic
> (key-vector match + pieces comparison) is PRODUCIBLE by the declared
> probe (parameter-side keys + per-draw compilation); both clause outcomes
> attainable — mismatch and non-mismatch are both real outcomes on fresh
> draws (the vacuity of the original resampling protocol is cured by the
> fresh-draw frame). **PASSES.**

**This lane's discharge of the pre-check (frozen here, verified at L0
before the registered run):** the statistic is PRODUCIBLE iff (i) the 8-key
vector of ANY net in scope is computable parameter-side by pinned machinery
in the frozen ORIG8 order, byte-matching the record's `class_map` vector
convention — verified by the L0 anchor control (§5 F1c: the route reproduces
the frozen λ150 keys byte-exactly on rand02 + rand14, and the 23 frozen
class vectors byte-match the λ150 keys for every member net — a pure-JSON
check, run at compose time AND re-run at L0: **23/23 classes, all member
nets, all 8 positions byte-equal — DONE at compose, re-asserted at L0**);
(ii) the pieces value of a net in scope is computable by the registered
compile (λ158 `composite_skip(st, wrap=True)` → `_tot(phases["pieces"]
["cnt"])` — the exact machinery that produced the λ171/λ183/λ190 pieces
columns) — verified by the L0 anchor compile control (§5 F1d: rand02 →
exactly 351, rand14 → exactly 49, byte-equal the frozen class values);
(iii) both outcomes real on fresh draws — the fresh-seed block (§4.2) is
outside every frozen stream (freshness control F1e), so matched and
unmatched draws are both real outcomes; a machinery failure on a fresh
draw (build_fail / solve kill / the k≥4-star V7 contingency) is a
recorded boundary datum with the draw's failure class, never silent,
never silently dropped from the count (§4.4).

## 4. THE PROBE (frozen design — implementation follows this skeleton
## commit; deviations only as dated layers)

### 4.1 The per-draw pipeline (one draw = one 14-value parameter vector)

For a draw's parameters (W1, b1, W2, b2, outw), all Fractions:

1. **The net** := the λ178 `universe_net` construction (`reps.rp.Net([2,2,2,1],
   …)`, matching `fc1.random_net`'s layer layout) — pinned machinery,
   sha-asserted at load.
2. **The build** := `reps.build(net)` → `rep["M"]` (the certified box) +
   `rep["region"]["walls"]` (the wall list, rep order). An AssertionError
   here = the draw's build-fail class (the λ105 140-skip precedent),
   recorded, the draw excluded from the clause statistics with the
   exclusion recorded (§4.4).
3. **Keys parameter-side, in the frozen ORIG8 order** (λ190 l.114–123):
   - `n_functional` := λ134 `kv_census(params)["n_functional"]` (the pinned
     κ_v census on the census box [-4,4]²);
   - `W` := λ126 `n_walls` = the wall count of the SC1 form = `len(walls)`
     (the rep wall list; == `rec112["n_walls"]` on the cohort, the λ158
     R1 anchor);
   - `supp` := λ126 `supp` = (number of live hinges: form `hinges[i] != 0`)
     + `n_flats` (the number of in-box k≥3 concurrence points on the
     certified box, λ112 `enumerate_flats`);
   - `c_geo` := λ150 `c_geo_of_lines(kv walls)` = λ127 Engine-1
     `count_incremental(canon_lines(kv_census walls), box_cons(F(4)))`;
   - `n_walls_onbox` := `kv_census(params)["n_walls_onbox"]`;
   - `n_cells` := λ115 `rederive_cells(net)` → the cell count (the frozen
     λ115 column's own machinery);
   - `derived_cells` := λ135's derive count = `len(derive_structure(st)
     ["cells"])` (the frozen λ135 column's own machinery, via the pinned
     λ157/λ158 module), co-checked against λ112 `dim_S`'s `ncell`
     (the R4 identity) — a divergence is a recorded defect, the λ135 route
     governs;
   - `c_geo_walls` := λ127 `calibrate_net`'s count =
     `count_incremental(canon_lines(rep walls), box_cons(M))` (the
     certified-box reading, the frozen λ127 calibration column).
4. **The form** (needed for supp + the compile's stream): λ148
   `build_reduced_form(net, nid, walls, M)` on the FULL wall list — the
   λ112 pipeline (flat enumeration, per-flat rule determinism + SC1
   generators, the dim law, the exact overdetermined solve, the 81-point
   fresh sweep, both serializers) → `aff`, `hinges`, `entries`; a solve
   kill / sweep mismatch / V7b duplicate / non-deterministic rule = the
   draw's form-fail class, recorded (§4.4).
5. **The stream** `st` := `parse_stream(brf["s"])` — the frozen λ157
   serialization→parse round trip (its internal-consistency asserts are
   the machinery's own gates, incl. the k≥4-star V7 HALT class).
6. **The COMPILE** := λ158 `composite_skip(st, wrap=True)` with
   `CTX_PLAIN = make_ctx(st)` — the registered machinery that produced the
   λ171/λ183/λ190 pieces columns. **The draw's pieces value :=
   `_tot(phases["pieces"]["cnt"])`** (mul+add+cmp+div, the λ158
   `composite.phases.pieces` convention, byte-verified at the anchors).
7. **The class lookup + comparison**: the draw's 8-key vector vs the 23
   frozen `class_map` vectors by exact integer 8-tuple equality; a matched
   draw's pieces value must be ∈ the class's frozen `pieces_values`
   (clause (a)); an unmatched draw counts under clause (b).

### 4.2 THE FRESH SEED BLOCK (pinned at freeze — the L0 pin)

- **Machinery (VERBATIM the λ181 route):** `lcg_stream(seed)` with
  `x ← (1664525·x + 1013904223) mod 2³²`; per net 14 values in the pinned
  order W1[0][0], W1[0][1], W1[1][0], W1[1][1], b1[0], b1[1], W2[0][0],
  W2[0][1], W2[1][0], W2[1][1], b2[0], b2[1], outw[0], outw[1]; each value
  `v = F(next(g) % 11 − 5)` (the λ178/λ181 11-value integer grid
  {−5..5}, zero retained).
- **FRESH SEED := 20261123** — verified UNUSED across the repo at compose
  time (first-hand grep over audits/ experiments/ knowledge/: only
  20261120 [the universe stream], 20261121, 20261122 [λ105/λ178 sample-id
  seeds] appear; 20261123 appears nowhere). **BLOCK := draws 1..3** of
  `lcg_stream(20261123)` (positions 1–3, each 14 values, draw order).
  The alternative reading (continuing the frozen 20261120 stream past its
  10,000-net end) is REJECTED as a dated disposition note: those positions
  are outside the machinery's own pinned 10,000-net declaration, and a
  fresh seed is fresh in the stronger sense (no prior lane has ever
  consumed this stream — genuinely fresh data, the amended object's own
  words).
- **Freshness control (F1e, binding):** the 3 draws' `par_key`s (the λ105
  serialization, pinned machinery) must be ∉ the λ181 universe's 10,000
  frozen `par_key`s (regenerated first-hand from the pinned 20261120
  stream — read-only) ∪ the 28 cohort nets' `par_key`s (the λ105 census
  records' own keys). A collision is recorded as a dated defect; the draw
  is NOT silently kept.

### 4.3 The L0 anchors control battery (the producibility proof; runs
### BEFORE the registered pilot; ledgered separately)

- **F1a (pure JSON):** the 23 frozen class vectors byte-match the λ150
  keys for every member net, all 8 positions (run at compose: **PASS
  23/23**; re-asserted at L0).
- **F1b (form route):** for rand02 + rand14 (the standard anchor pair),
  `build_reduced_form(net, nid, rep walls, M)` reproduces the frozen λ112
  record's coefficients byte-exactly (affine, hinges, flats betas, flat
  entries) — the fresh-draw form route is the frozen record's own route.
- **F1c (keys route):** the §4.1 parameter-side 8-key computation reproduces
  the frozen λ150 keys byte-exactly on rand02 + rand14.
- **F1d (compile route):** `composite_skip(st, wrap=True)`'s pieces value
  is exactly 351 (rand02) / 49 (rand14) — byte-equal the frozen class-map
  pieces values (the clause-(a) statistic exercised END-TO-END on the
  anchors: match → compile → compare, on non-fresh data, control-only).
- **F1e:** the freshness control (§4.2).
- **F1f:** the wrapper protocol (§6) — determinism byte-compare.

### 4.4 Draw-disposition rules (frozen before the run)

- A draw whose stage fails (build assert / form kill / V7 star / parse
  assert) is recorded with its failure class and stage, and is EXCLUDED
  from the clause statistics — the exclusion COUNTED and reported (never a
  silent drop; the λ105 clean-denominator precedent). The clause reads
  then state their denominators explicitly ("of the K draws with
  producible keys").
- A matched draw (clause (a)) whose compile fails is a **falsifier-class
  event**: the quotient's prediction (the frozen pieces value) is
  UNTESTABLE at this draw by the declared probe — recorded as a boundary
  datum + a dated defect note, never silently absorbed into "0 mismatches".

### 4.5 The derived full draw count (the arithmetic FROZEN here; the
### numbers land in the dated results layer)

- **c_i** := draw i's total CPU cost (all per-draw stages, keys + compile,
  `time.process_time`); **c_max** := max over the 3; **c_mean** := mean.
- **N_full := floor(600 CPU-s / c_max)** (10 CPU-min = 600 CPU-s; the
  conservative max-based derivation — never silently blown). Co-reported:
  N_mean := floor(600 / c_mean), and the wrapper-inclusive guidance
  N_wrap := floor(600 / (2·c_max)) for a full-run lane whose wrapper
  re-run must fit the same 10-CPU-min ceiling. The derivation + arithmetic
  stated VERBATIM in the results layer; the freeze decision belongs to
  the full-run lane's firing prompt (this pilot's numbers are its input).
- Report-only co-report (never part of the derivation): the per-stage cost
  split (keys vs compile) per draw.

## 5. THE SUBSTRATES (frozen, sha256 pinned FIRST-HAND this session at
## compose; asserted at probe load; the λ190/λ199 pin idiom)

- `audits/lambda134-wallkey-kv/kv_probe.py` —
  7f0024026478a7f50be159439f39bdab2c01b887df66eeedab17f0827221a320 (the
  frozen κ_v machinery: `kv_census`)
- `audits/lambda127-cell-census/cellcensus.py` —
  18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e84c8ea20a5973e91
  (λ127 Engine-1: `canon_lines`, `count_incremental`, `box_cons`)
- `audits/lambda148-func-stream/l148_func_stream.py` —
  72ba28241c4f972a001dad834726c47dfafd9ae6e67c5213015de6e75ae5067e
  (the λ112 form-from-net route: `build_reduced_form`, `enumerate_flats`,
  `dim_S`, `sc1_gens_for_flat`, `verify_rule_determinism`, `solve_exact`,
  `cell_constraint_pts`, `hinge_fns`, `ser1/ser2_bytes_SC1` — the λ112/
  λ135 verbatim copies; module-level side effects read first-hand:
  read-only JSON loads + fc1, main-guarded)
- `audits/lambda158-piece-glue/l158_piece_glue.py` —
  8ebc0ea7ee55e255ff5bfdaf96132b7df43514e0be59df3ad3e1867b48aeccc1 (the
  compile: `composite_skip`, `make_ctx`, `derive_structure`,
  `rederive_cells`, `_tot`, the CF machinery; internally asserts the λ157
  module pin 41ba22c0cb66cc00… + results-l157 da0f042c… — read-only)
- `experiments/exp-028-hinge-expansions/run_fc1.py` —
  a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23bcd204c8152be
  (transitively at the λ158→λ157 import: `reps`, `random_net` for the
  anchors)
- `audits/lambda178-value-ladder4/l178_grid_census.py` —
  179f9eec6a711016116af1f7df77b0c1a8acc4a74b3ddf5dd0e55d17a73b2fbb (the
  λ181 LCG draw machinery: `lcg_stream`, the 11-value-grid draw order,
  `universe_net`, `par_key`)
- `audits/lambda190-pieces-closed/results-l190.json` —
  04f57b5c04098725e3684648a8e124af23303676cb7062b24cc0ee18e950d080 (the
  frozen class map: `t23_quotient.class_map` — 23 classes; 9 distinct
  pieces values)
- `audits/lambda150-regime-key/results-l150.json` —
  0b4f92a5bc15f159d6cf1116cfaac015f705b4e23a20ac203c2541aaa08bb1ff (the
  frozen keys, controls only)
- `audits/lambda112-bytes-sc1-census/results-l112.json` —
  c47864c778a97f1739d5c706ffcb3fc86f42d1c3a7515c94769c5b09915d1105 (the
  frozen λ112 records, anchor controls only)
- `audits/lambda115-point-location/results-pointloc.json` —
  b5efb6878da324c28a9544b54010a1ed46c231c0ea28cdd38d991f457d85a583 (the
  λ115 anchors, controls only)
- `audits/lambda135-s-form/results-l135.json` —
  24f6b6fbf1bc69e8bca2c7677b593bf9170839b36221dfcb94bbdd09454ab1f4 (the
  λ135 columns, controls only)
- `audits/lambda105-census-base-rate/census-records.jsonl` — the frozen
  universe records (the freshness control's par_key source; read-only)

## 6. THE WRAPPER (the snapshot → re-run → byte-compare protocol)

After the registered run: snapshot the registered outputs (`results-l201.json`
+ the cost ledger) with sha256; re-run the ENTIRE registered pilot
(`nice 19`) to an ISOLATED rerun path; byte-compare after timing-field
normalization (the timing-class diffs are the declared TIMING_DERIVED leaf
paths, listed at the results layer; ANY non-timing diff = a wrapper defect
to record never silent); re-hash the registered record (the sha equality
IS the restore verification); isolate the re-run's cost in the ledger (the
registered cost never includes the wrapper's). The wrapper verdict
(WRAPPED-OK / FAIL + the diff classes) lands as a dated layer + the
machine wrapper record. (The pilot is NOT a single deterministic
artifact-read — the registered run computes; the wrapper still applies to
it, per the firing prompt.)

## 7. COST PLAN + LEDGER

`l201-cost.jsonl`: one line per stage (skeleton-commit overhead excluded by
convention), fields {stage, cpu_s (process_time), wall_s, notes}; the
registered pilot run's per-draw costs ALSO carried inside
`results-l201.json` per draw (the derivation inputs). All-in reported at
close vs the ≤ 1 CPU-min registered-run ceiling, the λ199 convention.

## 8. THE SCAN (dated layer, lands after the skeleton commit; control
## probe FIRST)

Targeted quotient-validation queries (scan-grade, never exhaustive):
(i) the standing control probe (the λ183-era control: hyperplane-
arrangement / piecewise-linear representation queries — the live-check
class); (ii) `piecewise linear network` + `parameter key` + `piece count
consistency` class queries; (iii) the genre-kin mandatory first-hand read:
**arXiv:2611.23846** (two-block shallow ReLU pattern varieties — the
Alexandr–Montúfar conjecture) read at abstract depth with the delta
declared against THIS lane's object (a cost-grade pieces-quotient
extension validation on a frozen 23-class map — object-disjoint from
pattern-variety counting unless the read shows otherwise); nothing found
is treated as exhaustive; failures recorded + retried, never silenced.

## 9. HYGIENE + THE CLOSE

- The close chain: skeleton (THIS commit) → the scan layer → the probe +
  smoke → the registered run + dated results layer (§10) → the wrapper +
  verdict → the STATE.md tail window entry → the ONE dated
  CRITIC-PROTOCOL amendment (§0 race-guard branches; consuming
  **λ201/217** per the tail state at close, re-read immediately before the
  commit).
- STATE tail window: this lane's entry follows the λ199 format (label,
  verdict, headline numbers, cost, defects, riders, chain).
- Every dated layer: stamp from `date` at compose time, copied verbatim.

**ALL PROVISIONAL §28 — the pilot's numbers, the bar reads, the derived
draw count, the wrapper verdict, and every claim in this report await the
orchestrator's first-hand two-hands adjudication against the machine
records; census implications fire only on adjudication.**

---

## 10. THE DATED LAYERS (appended at close; stamp read at compose time:
## `date` → "Sun Nov 22 07:56:48 CET 2026", copied verbatim)

### 10.1 The scan discharge (§8's dated layer)

- **(i) Control probe: LIVE** (the standing hyperplane-arrangement /
  piecewise-linear set) — **nothing subsuming** found; recorded, never
  treated as exhaustive.
- **(ii) Targeted quotient-validation queries** (`piecewise linear
  network` + `parameter key` + `piece count consistency` class): **nothing
  subsuming**; failures would have been recorded + retried — none fired.
- **(iii) The genre-kin mandatory first-hand read: arXiv:2611.23846**
  (Alexandr–Grillo–Holleben–Montúfar–Yu — two-block shallow ReLU pattern
  varieties, the defining-ideals side) read FIRST-HAND at abstract depth.
  **Delta declared:** object-DISJOINT from this lane — pattern-variety
  counting over architecture families vs THIS lane's cost-grade
  pieces-quotient extension validation against a frozen 23-class map on
  fresh draws; no overlap of object, statistic, or claim found at the read.
  Scan-grade only; nothing-found never treated as exhaustive.

### 10.2 The registered run record

`results-l201.json` (sha256 **db6a16f24f74329a0d3ddedac6833ef56b026f8ca
53659b7b189c8fbbf79217d**, machine-stamped "Sun Nov 22 07:54:45 CET 2026",
read verbatim): mode `registered-pilot`; **14/14 substrate sha pins
verified at load** (§5); the pinned fresh seed block (seed 20261123,
positions 1..3) drawn ONCE positionally; **3/3 draws status ok — ZERO
build fails, ZERO form kills, ZERO V7-star contingencies, ZERO exclusions,
0 falsifier-class events; budget_stop_fired = false** (the §4.4
denominators are the full 3).

### 10.3 THE BARS, READ BOTH WAYS (the record's reads, VERBATIM)

- **(a) CLASS-CONSISTENCY (binding)** — the record's read, verbatim:
  *"0 mismatches over 0 matched draws at the 3-draw sample — the clause's
  statistic is PRODUCIBLE (the anchor control exercised the exact
  match→compile→compare statistic end-to-end) and its 0-mismatch branch
  reads vacuously-clean at this size; the coverage clause carries the
  informative load."* Registered disposition per the frozen §2 reading
  discipline: **consistent AT THE PILOT SAMPLE (vacuously — 0 matched
  draws); never elevated, never shopped.** The producibility load is
  carried by the anchors (F1b/c/d): rand02's 8-key vector byte-equals the
  frozen class vector [6,7,8,20,7,10,22,22] and its compile reads 351 ==
  exactly that class's frozen value; rand14 ditto (49). The clause's
  statistic is therefore exercised end-to-end on control nets; on the 3
  fresh draws it has no matched instance to read at this size.
- **(b) COVERAGE (binding, both outcomes registrable)** — the record's
  read, verbatim: *"3 fresh draw(s) land in NO frozen class ⇒ new
  key-vector classes exist at the 3-draw sample (report-only disposition,
  informative either way, never a failure)."* Registered: **the ≥ 1
  branch** — the 23 frozen classes do NOT cover the fresh-draw sample.
- The three draws (ORIG8 order [n_functional, W, supp, c_geo,
  n_walls_onbox, n_cells, derived_cells, c_geo_walls]; pieces = the λ158
  compile's COST-grade pieces-phase count):
  - **fresh20261123#1** (M 15/4): keys **[2, 2, 2, 5, 4, 4, 3, 3]**,
    pieces **0** (delta 0, n_flats 0 — machinery-consistent on that
    degenerate shape; recorded as a sample datum, NO general statement
    made, the λ187 rider).
  - **fresh20261123#2** (M 107/14): keys **[4, 4, 5, 9, 4, 8, 9, 9]**,
    pieces **61**.
  - **fresh20261123#3** (M 99/10): keys **[6, 6, 5, 16, 6, 10, 16, 16]**,
    pieces **176**.
  - None of the three vectors byte-equals ANY of the 23 frozen class
    vectors (byte-check against the pinned λ190 `class_map`, f226537
    carried — byte-identity vs the pinned file, never structural
    identity).

### 10.4 The derived full draw count (§4.5's frozen arithmetic; the
### numbers land here)

The record's arithmetic, VERBATIM: *"N_full = floor(600 CPU-s / c_max) =
floor(600 / 0.901398) = 665 draws; c_max = max per-draw CPU over the 3
pilot draws [0.041755, 0.268345, 0.901398]; co-reported N_mean =
floor(600 / 0.403833) = 1485; wrapper-inclusive guidance N_wrap =
floor(600 / (2*0.901398)) = 332 for a full-run lane whose wrapper re-run
must fit the same 10-CPU-min ceiling."*

**N_full = 665 · N_mean = 1485 · N_wrap = 332.** Frame (the record's,
verbatim): the FULL run's ≤ 10 CPU-min = 600 CPU-s; the derivation is the
pilot's registered deliverable — **the freeze decision belongs to the
full-run lane's firing prompt** (this pilot's numbers are its input; the
full run is a SEPARATE lane — never run here).

### 10.5 The measured cost (honest, all legs; the ceiling binds the
### registered run)

- **Registered-run leg: 1.211944 CPU-s = 2.02% of the ≤ 60 CPU-s (1
  CPU-min) ceiling — the TRAP DID NOT FIRE** (the conditional
  re-adjudication idiom stood ready, never needed). Per-draw:
  **[0.041755, 0.268345, 0.901398] CPU-s**; c_max 0.901398, c_mean
  0.403833.
- All-in registered process (incl. L0 controls): **3.532778 CPU-s**
  (freshness 0.326635 + anchors 1.849863 + 0.131083 + the registered leg
  1.211944 + sub-timer overhead) = **5.89% of the ceiling**, ledgered in
  `l201-cost.jsonl` (7 registered lines + the committed smoke line).
- Wrapper (post-registration verification compute, the λ180/λ181/λ199
  precedent): re-run probe_all 3.434831 (first invocation, the
  WRAPPED-FAIL diagnostic) + 3.475312 (corrected invocation) = 6.910143
  CPU-s + 2×0.001661 bookkeeping — charged to the ISOLATED rerun ledger
  `l201-cost-rerun.jsonl`, never to the registered ledger; the rerun
  files stay untracked (the λ192/λ193/λ199 precedent).
- **Per-stage split (report-only, §4.5):** keys/form side vs compile per
  draw — #1: 0.035520 vs 0.006201 (compile 14.9% of the draw); #2:
  0.238851 vs 0.029422 (11.0%); #3: 0.846166 vs 0.055127 (6.1%). The
  `build` stage dominates (57.4% / 67.0% / 73.1%) — **the compile is NOT
  the ceiling risk at this sample; the TRAP's feared risk measured mild.**
  (The stage sub-timers sum to slightly under draw_cpu_s — probe_net
  bookkeeping between stage timers, 0.000034/0.000072/0.000105 CPU-s,
  recorded never silent.)

### 10.6 The controls (all PASS, machine-verified)

- **F1a** (pure-JSON, compose-time AND re-run at L0): 23/23 classes, all
  28 member nets, all 8 key positions byte-equal vs the pinned λ150 keys —
  PASS (9 distinct pieces values among the 23 classes).
- **F1e freshness** (0.326635 CPU-s): the 3 fresh draws are
  byte-tuple-DISJOINT from all 20,028 frozen parameter sets (grid11
  10,000 ∪ l105 10,000 ∪ cohort 28) — **PASS: the draws are genuinely
  fresh**, so matched and unmatched clause outcomes are both real
  outcomes on them (the A6 pre-check's clause-(iii) limb).
- **F1b/c/d anchors**: rand02 — form stream byte-equal the frozen λ112
  record's stream; 8-key vector byte-equal λ150's; compile **351** ==
  the frozen class value. rand14 — ditto, **49**. `anchors_pass: true`.
  The A6 pre-check's limbs (i)–(iii) are thereby discharged at L0 (§3's
  frozen verification plan, executed as declared).

### 10.7 The dimS control + the duplicate-pair extension (report-only)

- **The dim_S-vs-derived-cells control (non-gating, §4): the probe's
  `dimS_vs_derived_cells_equal` field compares `ncell_dimS` (the cell
  count at the λ148 `dim_S` slice) with the λ158-derived cells count —
  TRUE on all 5 nets (draws #1/#2/#3: 3==3, 9==9, 16==16; anchors
  rand02/rand14: 22==22, 6==6).** The `dim_S` columns (5, 8, 11, 13, 7)
  are the form-dimension data carried alongside — the compared pair is
  ncell-vs-derived-cells, exactly as the §4 design froze; recorded
  report-only, never gating.
- **`derived_cells == c_geo_walls` held on all 3 fresh draws** (#1: 3==3;
  #2: 9==9; #3: 16==16) — λ190's F2 duplicate-pair finding
  (derived_cells ≡ c_geo_walls) EXTENDS to fresh draws at the 3-draw
  sample. Report-only, never a merge, never a key-drop — f226537
  carried; the quotient's 8-key convention is untouched by this
  observation.

### 10.8 The wrapper verdict (§6's protocol, executed)

**MACHINE WRAPPER VERDICT: WRAPPED-OK** (`l201-wrapper.json`): snapshot
sha256 **db6a16f2…** → the isolated nice-19 re-run (L201_RERUN=1, isolated
OUT + LEDGER paths) → deep byte-compare: **60 leaf diffs, ALL timing-class
— 55 TIMING + 4 TIMING_DERIVED + 1 STAGE_LABEL, 0 non-timing, 0
structural** → the registered record re-hashed **byte-UNCHANGED**
(db6a16f2… == db6a16f2…; the sha equality IS the restore verification) →
the cost ledger isolated **byte-exact** (3c9e93f8… == 3c9e93f8…). Rerun
record sha 23741a2e…; rerun files left untracked.

- **The declared TIMING_DERIVED leaf paths** (the λ194 precedent,
  listed here per §6): `derived_full_draw_count.{N_full, N_mean, N_wrap,
  arithmetic}` — the re-run re-derives them from its OWN re-measured
  costs (690/1539/345 on the corrected invocation) — timing-derived,
  never verdict-bearing; **the REGISTERED run's 665/1485/332 govern.**
- **DEFECT #1 (wrapper, first invocation), corrected + recorded never
  silent (the λ194 classifier precedent):** the top-level `cpu_seconds`
  leaf ends "-ds", not "_s" — the first classifier version missed it and
  the FIRST wrapper invocation read WRAPPED-FAIL with exactly ONE false
  non-timing diff (registered 3.532778 vs rerun 3.434831 — a timing-class
  diff). Fix: `cpu_seconds` added to the TIMING special-case set; the
  corrected invocation reads WRAPPED-OK with 0 non-timing diffs. The
  probe, the registered record, and the registered ledger were NEVER
  touched by the fix (re-verified byte-unchanged). Both invocations'
  costs ledgered honestly (§10.5).

### 10.9 Defects + surprises (complete, never silent)

1. The wrapper first-invocation classifier defect (§10.8) — the lane's
   only defect; corrected, both inversions costed honestly.
2. Draw #1's pieces = 0 (delta 0, n_flats 0) — recorded as a sample
   datum, machinery-consistent on that degenerate shape; no general
   statement made (the λ187 rider).
3. NO build fails, NO form kills, NO V7 stars, NO exclusions, NO
   falsifier-class events, NO budget stop — **first fire clean**; the
   trap clause and the draw-disposition rules never engaged beyond their
   standing assertions.
4. The wrapper's re-run re-reading clause (b) 3/3-unmatched and clause
   (a) 0/0 — identical outcomes on fresh compute (the deterministic
   machinery reconfirmed; only timings moved).

### 10.10 Riders (carried on every restatement)

**identity-grade ≠ cost-grade (λ190)** — the pieces values everywhere in
this lane are COST-grade pipeline-phase op counts (the λ157/λ158
pieces-phase count), NEVER piece counts of the function; the quotient is
a cost-grade classification. **f226537 never-structural-identity** —
every byte-match claim above is byte-identity against a pinned file,
never structural identity. **The site-class rider** — carried,
non-applicable-vacuous here (this lane measures NO site classes). **The
λ187 no-general-statement rider** — sample data stay sample data.

**ALL PROVISIONAL §28 — the bar reads, the derived draw count, the cost
figures, the wrapper verdict, and every number above await the
orchestrator's first-hand two-hands adjudication against
results-l201.json, l201-wrapper.json, l201-cost.jsonl and this layer;
census implications fire only on adjudication.**

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~07:59 CET — λ201 CLOSED; the W15-A PILOT)

**ADJUDICATED ACCEPT — the pilot's three deliverables all verified first-hand: (1) the per-draw compile cost MEASURED (c_max 0.901398, c_mean 0.403833 CPU-s — the HIGH trap did NOT fire; the build stage dominant at 57–73%, the compile is not the ceiling risk at this sample); (2) the FULL DRAW COUNT DERIVED: N_full = floor(600/0.901398) = 665 — the binding count for the full-run lane (arithmetic verified; the co-reported N_mean = 1,485 and N_wrap = 332 stay report-only; the freeze decision pinned in the full-run firing prompt); (3) the class-consistency statistic EXERCISED control-only: clause (a) reads 0 mismatches over 0 matched draws at the 3-draw sample — VACUOUSLY-CLEAN, never elevated (the frozen reading discipline held); clause (b) reads 3/3 fresh draws in NO frozen class — new key-vector classes exist at the sample (report-only, informative, never a failure).**

### First-hand verification (independent of the lane)

- **The anchors verified**: rand02 → pieces 351, rand14 → 49 — f1c keys byte-equal, f1d pieces-in-class-values, probe-vs-check consistency True both; the frozen class map 23 classes / 9 distinct pieces values, sha-pinned against the λ134/λ150/λ190 artifacts (digests verified in the record).
- **The 3 draws verified at the record**: n_mismatches = 0, n_in_no_frozen_class = 3, n_draws_run = 3 both clauses — the vacuous reading stated exactly as measured.
- **The cost verified**: registered leg 1.211944 CPU-s = 2.02% of the ≤ 1 CPU-min ceiling; all-in process 3.532778 CPU-s = 5.89%; the wrapper 6.91 CPU-s on the isolated rerun ledger.
- **The wrapper verified**: WRAPPED-OK — 60 leaf diffs all timing-class (55 TIMING + 4 TIMING_DERIVED + 1 STAGE_LABEL), 0 non-timing, 0 structural; the ledger snapshot/post shas byte-identical (3c9e93f8…). **The first-invocation WRAPPED-FAIL adjudicated**: one false non-timing diff (the `cpu_seconds` leaf's "-ds" suffix — a classifier miss, the λ194 first-invocation precedent), corrected BEFORE any layer commit, both invocations costed honestly. The defect recorded never silent; the correction legitimate (timing-class by the declared protocol).
- **The race verified**: branch (a) executed exactly as the skeleton's frozen branches covered — W15-C's close (0f48d55, 07:55:40) advanced the marker to this lane's own label before its close; the W15-D skeleton (d03f579) fired after this lane's marker-advancing amendment (ab30ff2, 07:57:54), reading the tail exactly as left — no conflict, no overwrite.
- **The report-only observation noted**: derived_cells ≡ c_geo_walls extends to all 3 fresh draws (λ190's duplicate-pair finding; the dimS-vs-derived-cells control TRUE 5/5) — a registrable recurrence for the full run to re-test at scale.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator. Ledger: λ201/217 consumed (ab30ff2), NEXT FREE λ202/218 (W15-D holds it, in flight). **The W15-A FULL RUN fires next as a separate lane at the PINNED count N_full = 665** (the A1 amendment's separate-lane clause); its label is the next free at fire time (λ203/219 — see the SECOND renumbering amendment on the wave-15 register landing in the same commit: W15-E/F/G/X shift +1). Lane CLOSED.
