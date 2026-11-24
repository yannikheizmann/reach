# λ131 (unit 147) — H029 FOLLOW-ON: the κ_c residual structure — what frozen feature structure explains the realized cell count beyond the λ114 stratum class?

**Lane**: λ131 (worker lane, PROVISIONAL under §28 — the orchestrator
adjudicates with first-hand re-verification). Fired by the orchestrator
2026-11-21 night per `audits/lambda131-kc-residual-PROMPT.md` (the
binding spec, read in full this lane). GOAL.md read first (binding).

**Status (this file)**: SKELETON committed 2026-11-21 under the
WRITE-FIRST mandate — no measurement computation preceded that
commit (381ad5c; the read-first survey covered the prompt, GOAL.md,
the λ127 report + analysis.json (the stored exact R²(T) fraction =
the kill-bar target), the λ127 census record schemas, the λ114
atlas-join schema + atlas.py field provenance, λ126
results-l126.json's cohort structure, and the λ105 clean predicate
at base_rate_census.py l.661/664). The frozen plan text of the
skeleton is unchanged; §9 + §10 + the dated log carry the results
layer. **VERDICT: KILL-BAR PASSED (both stored fractions reproduced
exactly); BAR-BETTER-KEY FIRES — best declared key (class T ×
n_functional) R² ≈ 0.976026 ≥ 0.60 (the single feature n_functional
alone ≈ 0.972808); BAR-NO-STRUCTURE FALSIFIED (best alternative
exceeds the class baseline by ≈ +0.53 R², far past the +0.05
no-structure bound); the residual beyond class is wall-count-mediated
(CENSUS-side); no PARAMETER-side committed feature beats the class
baseline; determinism byte-match full + subsample; all gates green.**

**Scope of writes**: `audits/lambda131-kc-residual/` ONLY (created by
this lane). READ-ONLY everywhere else. UNTOUCHABLE:
`experiments/exp-042-h008-pocket-tilt` (in flight ~358 min CPU, PID
78473 — ps-audited truthfully before any compute), the λ128 lane's
directory (Phase B3 in flight), all adjudicated audit directories
(λ105/λ114/λ121/λ125/λ126/λ127 artifacts are READ-ONLY substrate).
Targeted git add only (this directory's files). probe_l92.py and
l78-fg-p1-verify2.py are NEVER imported (stateful module-level
execution). **No stream builders are called at all**: this lane joins
STORED records only — `build_params()`/LCG streams are never invoked
(the SINGLE-CALL rule is structurally moot; declared). Exact Fractions
for all variance/R² arithmetic (λ127's raw-sum SS algebra pattern);
floats only for display. Single process, `nice 19`, seconds-scale
(pure JSONL/JSON joins over committed records).

## 1. The object (from the binding prompt)

λ127 measured that the λ114 stratum class (the T coding) explains only
PART of the realized cell count's variance over the 8,821-net clean
denominator: R²(T) =
2146013060871195648930966507703063013/4859862958106398896573140177057106720
≈ 0.441579 — the adjudicated middle band: **class is a partial
predictor, not a decision rule**. This probe asks: **what frozen
feature structure explains the REST? Is there a better single
compile-decision key than (class, c)?** No new builds, no feature
engineering beyond joins of committed fields, seconds-scale only.

## 2. The data (all committed, READ ONLY)

- `audits/lambda127-cell-census/census-records-cells.jsonl` — the
  8,821-net denominator (per-net: `net`, `c_geo`, `n_cells`,
  `n_lines`, `certified_M`, `per_state`, `status`, `flagged`,
  `par_key`, `walls_sha`) + `rider-records-cells.jsonl` (1,039
  flagged-built rider; side population only, never the denominator)
  + `analysis.json` (the stored exact R²(T)/R²(M) fractions — the
  kill-bar targets).
- `audits/lambda114-stratum-atlas/atlas-join.json` — per-net stratum
  features for all 10,000 nets (M, T, L1, codes, n_dead,
  n_const_rows + λ105 census-join columns: n_walls, n_onbox,
  n_functional, n_dead_on_box, n_flats_func, n_flats_all, flat_rich,
  piece_merge, n_cross, ks, hazard_lines, hazard_absent_n,
  lvl1_kink_present, p2a_kappa, complete, status).
  **THE KNOWN TRAP**: atlas-join `status` marks BUILT 9,860, NOT
  clean 8,821 — clean = `status ok ∧ ¬stratum.flagged` per
  base_rate_census.py l.661/664 (recounted first-hand from the λ105
  raw records; anchors below). The denominator is NEVER defined from
  atlas `status`.
- `audits/lambda105-census-base-rate/census-records.jsonl` — the raw
  substrate (stratum.flagged, status, census.* fields incl.
  n_off_box, certified_M) for the anchor recount and the n_off_box
  feature join.
- `audits/lambda126-canon-eval/results-l126.json` — per-net supp,
  n_walls, used_lines, ops counts on the 28 (lcg) + 36 (trained)
  probe cohorts — a SMALLER cohort; **usable as a side read, never
  as the denominator** (side read declared in §6).

**Cohort anchors (recounted from the λ105 raw records FIRST, before
any join is trusted; frozen expected values)**: build_fail **140** /
built(status ok) **9,860** / clean(ok ∧ ¬flagged) **8,821** /
census-complete-clean **7,754** / box_exceeds_certified-clean
**1,067**. Additionally: the λ127 census file must contain EXACTLY the
8,821 clean nets (set equality with the recounted clean set), every
one with `status ok` and `flagged false`, and atlas-join rows must
exist for all 10,000 net ids. Any anchor mismatch = substrate break →
run killed before any bar is read (recorded honestly).

## 3. The response, denominator, and R² convention (frozen; λ127's)

- **Response**: `c` = **c_geo** (λ127's pinned bar-relevant definition:
  "all bars are evaluated on the GEOMETRIC definition (c_geo)"),
  per net, from `census-records-cells.jsonl` field `c_geo` (integers
  1..27; mean 53550/8821 ≈ 6.0707).
- **Denominator**: the 8,821 clean built nets (§2 anchors), i.e. the
  records of `census-records-cells.jsonl` (verified = the recounted
  clean set).
- **Secondary descriptive response** (declared, no bar): `n_cells`
  (the computation-level count, same file) — reported alongside as the
  definitional-gap companion table.
- **R² convention (λ127's one-way ANOVA / total-variance)**: for a
  feature F with groups g = the distinct values of F on the
  denominator (categorical values as-is; numeric values grouped by
  exact value — the group-partition convention, NOT fitted-linear
  R²; declared frozen):
  - SS_total = Σᵢ cᵢ² − (Σᵢ cᵢ)²/N
  - SS_between = Σ_g (Σ_{i∈g} cᵢ)²/n_g − (Σᵢ cᵢ)²/N
  - **R² = SS_between / SS_total**, all in exact `Fraction`s (raw-sum
    algebra, integers in, exact rationals out, fully reduced; floats
    only for display).
  - A **class×feature pair** = the JOINT partition by (T, F) (groups =
    value combinations). A feature constant on the denominator
    (single group) has R² := 0 by convention (no between-variance).
  - Mechanical ceiling anchor (red/green, not a feature): grouping by
    net id (8,821 singleton groups) must give R² = 1 exactly;
    grouping by a constant must give R² = 0 exactly.

## 4. The frozen candidate-feature list (each with its exact source
## locator; availability tag: PARAM = parameter-side, CENSUS =
## wall-structure-side (λ105 census join), COMP = computation-level)

**Baseline (the reference, not an "alternative")**:
- **F00 class-T**: the λ114 fine T coding — `atlas-join.json` field
  `T` (24 types on the denominator). Stored R² =
  2146013060871195648930966507703063013/4859862958106398896573140177057106720
  ≈ 0.441579 (λ127 analysis.json `R2_T`). PARAM.

**Singles (named by the prompt)**:
- **F01 n_walls** (the wall count): `atlas-join.json` field
  `n_walls` (λ114-joined from λ105 `census.n_walls`). CENSUS.
- **F02 flat count (all)**: `atlas-join.json` field `n_flats_all`
  (λ105 `census.n_flats_all`). CENSUS. (The prompt's "the flat
  count" is ambiguous between the two committed flat counters; BOTH
  are declared and computed — frozen disambiguation.)
- **F03 flat count (functional)**: `atlas-join.json` field
  `n_flats_func` (λ105 `census.n_flats_func`). CENSUS.
- **F04 M-code**: `atlas-join.json` field `M` (the λ114 M-level
  categorical; degenerates to {CLEAN, DUP} on the clean denominator;
  λ127's stored `R2_M` =
  618323133131/496818966181020 ≈ 0.001245 is the secondary kill-bar
  cross-check). PARAM.
- **F05 M-certified**: `census-records-cells.jsonl` field
  `certified_M` (string fraction; λ105 `census.certified_M`; grouped
  by exact Fraction value). (The prompt's "M" is ambiguous between
  the stratum M-code and the certified bound M; BOTH readings are
  declared and computed — frozen disambiguation.) PARAM.
- **F06 n_dead**: `atlas-join.json` field `n_dead` (λ114
  parameter-side dead-unit count). PARAM.
- **F07 n_const_rows**: `atlas-join.json` field `n_const_rows` (λ114
  parameter-side constant-row count). PARAM.

**Singles (the rest of the committed per-net fields — "any other
feature ALREADY COMMITTED", each declared with its locator)**:
- **F08 n_lines**: `census-records-cells.jsonl` field `n_lines` — the
  count of stored on-box wall lines of the c_geo arrangement. CENSUS.
- **F09 L1**: `atlas-join.json` field `L1` (the T first component).
  PARAM.
- **F10 codes**: `atlas-join.json` field `codes` (the T second
  component, the unit-code multiset, grouped by the sorted tuple).
  PARAM.
- **F11 n_onbox**: `atlas-join.json` field `n_onbox` (λ105
  `census.n_onbox`). CENSUS.
- **F12 n_functional**: `atlas-join.json` field `n_functional`. CENSUS.
- **F13 n_dead_on_box**: `atlas-join.json` field `n_dead_on_box`.
  CENSUS.
- **F14 n_off_box**: λ105 `census-records.jsonl` field
  `census.n_off_box` (joined by net id; the one field not carried
  into atlas-join). CENSUS.
- **F15 n_cross**: `atlas-join.json` field `n_cross` (crossing flats
  count, λ114-joined). CENSUS.
- **F16 flat_rich**: `atlas-join.json` field `flat_rich` (boolean).
  CENSUS.
- **F17 piece_merge**: `atlas-join.json` field `piece_merge`
  (boolean). CENSUS.
- **F18 complete**: `atlas-join.json` field `complete` (boolean; 1,067
  denominator nets are census-incomplete). CENSUS.
- **F19 hazard_absent_n**: `atlas-join.json` field
  `hazard_absent_n`. CENSUS.
- **F20 n_hazard**: `len(hazard_lines)` from `atlas-join.json` field
  `hazard_lines` (count of committed list entries). CENSUS.
- **F21 ks**: `atlas-join.json` field `ks` (sorted functional-flat
  orders; grouped by the tuple). CENSUS.
- **F22 lvl1_kink_present**: `atlas-join.json` field
  `lvl1_kink_present` (bool/None/absent; expected constant on the
  clean denominator — P2A is a flagged class — in which case R² := 0
  by the §3 convention; computed and reported either way). PARAM.
- **F23 p2a_kappa**: `atlas-join.json` field `p2a_kappa` (string;
  absent → its own group). PARAM.
- **F24 n_states**: `len(per_state)` from `census-records-cells.jsonl`
  field `per_state` (count of committed full-dim level-1 states).
  COMP.

**Pairs**: **class×feature** = (T, F) joint partition for EVERY single
feature F01–F24 above (frozen). (T, L1) and (T, codes) are functions
of T — they replicate the baseline partition and are reported as
baseline-identical, not alternatives that can beat it.

**Excluded (declared, frozen, with rationale)**:
- `n_cells`, the per-state cell counts, and any function of them:
  co-measurements of the RESPONSE in the computation-level definition
  (the λ127 definitional-gap object). Using them to "explain" c_geo
  would be circular — they are not compile-decision features.
  Reported DESCRIPTIVELY ONLY as R²(c_geo | n_cells) — the two
  definitions' shared-variance anchor, no bar eligibility.
- `net`, `par_key`, `walls_sha`: identifiers/digests (the singleton
  grouping by `net` is the mechanical R² = 1 ceiling check only).
- `status`, `flagged`, `rider`: constant on the denominator by
  construction.
- `hazard_lines` line geometry, `flats_meta`, coeffs, `ks` entries
  beyond the committed tuple: list/geometry payloads; only their
  committed scalar/tuple summaries (F19–F21) are grouping keys.
  Anything finer is feature engineering — frozen out.

## 5. The frozen both-way bars (exact thresholds)

- **BAR-BETTER-KEY fires iff**: some single declared feature F01–F24
  (or class×feature pair (T, F)) achieves **R² ≥ 3/5 (exactly
  0.60)** against c = c_geo over the same 8,821-net denominator
  (the §3 convention) — a strictly better compile-decision key than
  class alone by the preregistered margin. Falsified if none
  reaches 3/5.
- **BAR-NO-STRUCTURE fires iff**: NO declared feature/pair beats the
  class baseline by more than 0.05 R² — i.e. the best alternative
  (over F01–F24 and all pairs, excluding the baseline F00 and its
  functional duplicates (T,L1)/(T,codes)) is **≤ R²_class + 1/20**
  (exact Fraction: R²_class +
  2146013060871195648930966507703063013/4859862958106398896573140177057106720
  + 1/20 ≈ 0.491579; the prompt's parenthetical "0.4916" is its
  rounded display — the exact Fraction governs; the 2·10⁻⁵ window
  between them is declared and the exact form read). The residual is
  then unexplained by any committed feature (noise or needs new
  instrumentation).
- **Middle zone** (R²_class + 1/20 < best < 3/5): the declared THIRD
  BRANCH — report the full ranking + the top feature's exact R²
  WITHOUT elevating it.
- **Kill-bar**: λ127's stored exact R²(T) fraction for the class
  baseline reproduced from the raw records (census-records-cells.jsonl
  ⋈ atlas-join.json on net id) FIRST — **any mismatch kills the run**
  (no bar is read; the failure is recorded honestly, never silently
  re-scoped). Secondary cross-check: R²(c_geo | M-code) must equal the
  stored `R2_M` fraction. **Determinism**: a bounded subsample re-run
  (first 300 denominator nets in net-id order) byte-matches its
  canonical-JSON output across two runs, and the FULL feature run is
  executed twice with byte-identical outputs.

**Availability semantics (declared interpretation context, does NOT
alter the mechanical bars)**: the candidate features differ in when
they are knowable — PARAM-side features (T, M, n_dead, n_const_rows,
certified_M, p2a_kappa, codes, L1) are derivable from the stored
parameters; CENSUS-side features (n_walls, flats, on/off-box counts)
require the λ105 wall census (the same instrumentation that produced
the class key itself — the class baseline has the same availability
class as λ114's atlas, so the comparison is like-for-like at bar
time); COMP-side (n_states) requires the level-1 state census. The
bars read on ALL declared features as frozen; the verdict text carries
the availability tags so the orchestrator can weigh "compile-decision
key" candidacy honestly.

## 6. The λ126 side read (declared, NOT bar-eligible)

`results-l126.json` covers 28 lcg probe nets + 36 trained nets —
NOT the denominator (the bars require the 8,821). Side read plan
(frozen): join the lcg leg to the λ127 calibration cohort BY NET NAME
(both use the pinned randNN primary names; `calibration.json` carries
each primary's `c_geo_walls`), report the overlap count and a
descriptive exact-R² table of c_geo_walls on the λ126 per-net
features (n_walls, supp, used_lines, ops_sc1, ops_d) over the
overlapping cohort — with the explicit caveat: n ≤ 28, a probe
cohort, NEVER a denominator number, no bar reads on it. The trained
leg (36 nets) has no census-side c at all (trained nets are outside
the census universe) — recorded as such, nothing computed on it. If
the name join yields < 28, the shortfall is reported honestly.

## 7. Verification plan (pre-commit, frozen)

- **V0 anchors** (FIRST): the §2 anchor recount from λ105 raw records
  (140 / 9,860 / 8,821 / 7,754 / 1,067) + census-file set equality +
  atlas 10,000-row coverage + per-record status/flagged consistency.
- **V1 kill-bar**: R²(c_geo | T) == stored R2_T fraction EXACTLY
  (Fraction equality); R²(c_geo | M) == stored R2_M fraction
  EXACTLY. Any mismatch → run killed.
- **V2 red/green (RUN-INVALID guard)**: singleton grouping (by net
  id) → R² = 1 exactly; constant grouping → R² = 0 exactly; a seeded
  corruption (T labels shifted by one net) must NOT reproduce R2_T
  (sensitivity).
- **V3 determinism**: full feature run twice → byte-identical
  canonical JSON; subsample mode (first 300 denominator nets) twice →
  byte-identical.
- **V4 compute discipline**: ps-audit recorded BEFORE any run (exp-042
  PID 78473 in flight — reported TRUTHFULLY, untouched; the λ128
  lane concurrent per the orchestrator — coexistence within policy);
  single process, nice 19, seconds-scale; wall-clock recorded; never
  silently truncate.
- **V5 λ126 side read**: per §6.

## 8. Deliverables (planned)

- `kcresid.py` — the lane script (pure record joins; modes: anchors /
  killbar / features / redgreen / determinism / side126; exact
  Fractions; canonical JSON out).
- `results-l131.json` — the full feature R² table (exact fractions +
  display decimals, group counts, availability tags), the ranking,
  the bar readings, the anchors/kill-bar/determinism outcomes, the
  descriptive companions (n_cells-response table, n_cells
  shared-variance anchor, λ126 side read).
- `run-output.txt` — the transcript.
- This report's dated results layer + the mechanical verdict.

## Dated log

- 2026-11-21 (night): skeleton created and committed (WRITE-FIRST
  mandate honored: no measurement computation preceded this commit;
  the read-first survey is recorded in the header). VERDICT: PENDING.
- 2026-11-21/22 (execution): all modes run in a single process,
  `nice 19`, **1.13 s wall** (seconds-scale as declared). One lane
  bug found and fixed DURING execution, recorded honestly: the first
  run crashed after V0/V1/V2 with a `KeyError` — three feature
  lambdas (F05/F08/F14/F24) still referenced the pre-flatten nested
  row shape (`j["cells"][...]`); fixed to the flattened join row.
  No frozen bar, threshold, or feature definition was touched; the
  kill-bar, anchors, and red/green had already PASSED before the
  crash and were re-run after the fix (all green). ps-audit recorded
  BEFORE any compute (below). Results layer landed; VERDICT resolved
  in §10.

## 9. Results layer (2026-11-21/22, all gates green)

### Compute discipline (ps-audit, recorded truthfully BEFORE any run)

exp-042 **PID 78473 IS IN FLIGHT**: 100.0% CPU, **362:37 CPU-minutes**
consumed, 06:03:14 wall elapsed, nice 19, running `run_exp042.py`
from `experiments/exp-042-h008-pocket-tilt` — consistent with the
prompt's "~358 min CPU" (still accumulating). **UNTOUCHED**. No λ128
compute process visible in ps (its lane is concurrent per the
orchestrator; its directory untouched either way). All λ131 runs:
single process, nice 19, foreground, 1.13 s wall total.

### Verification gates

- **V0 anchors: PASS** — recounted first-hand from the λ105 raw
  records: build_fail **140** / built-ok **9,860** / clean(ok ∧
  ¬flagged) **8,821** / census-complete-clean **7,754** /
  box_exceeds-certified-clean **1,067** — all five exact; λ127
  census file = EXACTLY the 8,821 clean nets (set equality), every
  record status ok ∧ flagged false; λ105 ids 1..10,000 unique;
  atlas rows 1..10,000 present. The KNOWN TRAP respected: the
  denominator was never defined from atlas `status` (which marks
  BUILT 9,860).
- **V1 kill-bar: PASS** — R²(c_geo | T) recomputed from the raw join
  = 2146013060871195648930966507703063013/4859862958106398896573140177057106720,
  **Fraction-identical to λ127's stored R2_T**; secondary cross-check
  R²(c_geo | M) = 618323133131/496818966181020 ≈ 0.001245,
  Fraction-identical to the stored R2_M. The run proceeded to the
  bars legitimately.
- **V2 red/green: PASS** — singleton grouping (by net id) → R² = 1
  exactly; constant grouping → R² = 0 exactly; seeded T-corruption
  (labels shifted one net) → R² ≠ R2_T (sensitivity). Independent
  float-path recount (second SS formula) agrees to 6 decimals on
  R2(T), R2(n_functional), R2(n_walls), R2(flat_rich), R2(T×n_functional).
- **V3 determinism: PASS** — the FULL feature run executed twice
  with fresh loads/parse: byte-identical canonical JSON; the
  300-net subsample (first 300 denominator nets in net-id order)
  twice: byte-identical.
- Substrate datum (free by-product): λ127's stored `n_lines` ==
  λ105's census `n_onbox` on **8,821/8,821** nets (the two lanes'
  independent wall-count fields agree everywhere → their identical
  R² below is explained, not coincidental).

### The feature R² table (response c_geo, N = 8,821, SS_total =
### 1950374774/8821 ≈ 221105.86; exact Fractions in
### results-l131.json; decimals here)

Singles (24 declared, ranked):

| # | feature | avail | groups | R² ≈ |
|---|---------|-------|--------|------|
| 1 | n_functional | CENSUS | 9 | **0.972808** |
| 2 | n_lines (= n_onbox) | CENSUS | 9 | 0.955335 |
| 3 | n_walls | CENSUS | 9 | 0.950944 |
| 4 | n_flats_all | CENSUS | 6 | 0.872868 |
| 5 | n_cross | CENSUS | 5 | 0.872563 |
| 6 | ks (flat-order tuple) | CENSUS | 9 | 0.871978 |
| 7 | n_flats_func | CENSUS | 6 | 0.870886 |
| 8 | flat_rich | CENSUS | 2 | 0.639092 |
| 9 | piece_merge | CENSUS | 2 | 0.635266 |
| 10 | codes | PARAM | 17 | 0.441561 |
| 11 | certified_M | PARAM | 251 | 0.209827 |
| 12 | n_dead | PARAM | 3 | 0.130559 |
| 13 | n_states | COMP | 3 | 0.115473 |
| 14 | n_const_rows | PARAM | 2 | 0.048602 |
| 15 | L1 | PARAM | 2 | 0.048602 |
| 16 | complete | CENSUS | 2 | 0.048257 |
| 17 | n_dead_on_box | CENSUS | 6 | 0.005803 |
| 18 | M_code | PARAM | 2 | 0.001245 |
| 19 | n_off_box | CENSUS | 3 | 0.000475 |
| 20–23 | hazard_absent_n, n_hazard, lvl1_kink_present, p2a_kappa | — | 1 | 0 (constant on the clean denominator, as predicted: hazard/P2A structure lives on flagged nets) |

Baseline: **class-T = 0.441579** (reproduced exactly, kill-bar).

Pairs (class×feature = (T, F) joint partition), top of 24:

| # | pair | groups | R² ≈ |
|---|------|--------|------|
| 1 | **T × n_functional** | 93 | **0.976026** |
| 2 | T × n_lines (= T × n_onbox) | 93 | 0.957861 |
| 3 | T × n_walls | 93 | 0.953589 |
| 4 | T × n_cross | 41 | 0.897962 |
| 5 | T × ks | 45 | 0.896838 |
| 6 | T × n_flats_func | 42 | 0.895825 |
| 7 | T × n_flats_all | 42 | 0.895563 |
| 8 | T × flat_rich | 31 | 0.722079 |
| 9 | T × piece_merge | 31 | 0.719153 |
| 10 | T × certified_M | 1018 | 0.539994 |
| 11 | T × n_states | 39 | 0.514193 |

(T × L1) and (T × codes) are functions of T (baseline duplicates,
excluded from the best-alternative read per the skeleton; T × codes
R² = 0.441561 ≈ baseline, confirming the duplicate declaration).

**Best alternative: the pair (T × n_functional), R² =
42918370503077386665698813169102665857282551486913/43972557681737094148998722080112577912628231633200
≈ 0.976026** — margin over the class baseline ≈ **+0.534447**. The
single feature **n_functional alone is already 0.972808** — the
class adds only ≈ 0.0032 on top of it (the pair barely beats the
single). **Both clear the 0.60 bar by a wide margin.**

### What the residual actually is

The class→c residual is **wall-count-mediated**: the number of
FUNCTIONAL walls (λ105 census.n_functional, CENSUS-side) almost
determines the realized arrangement size. Within-value spreads
(showing it is a strong empirical law, NOT a mathematical identity —
crossing coincidences still vary):

| n_functional | n | c_geo range | distinct c |
|---|---|---|---|
| 0 | 1572 | 1..7 | 5 |
| 1 | 1292 | 1..7 | 6 |
| 2 | 1554 | 2..10 | 7 |
| 3 | 1457 | 3..11 | 9 |
| 4 | 1144 | 4..15 | 11 |
| 5 | 1211 | 5..18 | 13 |
| 6 | 386 | 7..20 | 12 |
| 7 | 178 | 13..24 | 12 |
| 8 | 27 | 24..27 | 4 |

The ~0.027 variance left after n_functional is the crossing-pattern
degeneracy within each wall-count stratum. No PARAMETER-side
committed feature beats the class baseline: the best PARAM singles
are codes 0.441561 (≈ the baseline itself — it is T minus L1),
certified_M 0.209827, n_dead 0.130559, n_const_rows 0.048602, L1
0.048602, M_code 0.001245. Notable: the single committed BOOLEANS
flat_rich (0.639092) and piece_merge (0.635266) each beat the entire
24-type class coding.

### Descriptive companions (no bar, as declared)

- Response n_cells (computation-level): the wall-count family is
  MUCH weaker there (n_walls 0.742788, n_lines 0.741745,
  n_functional 0.710866, n_flats_all 0.615868) — the definitional
  gap again (different boxes, live-line restriction). Full table in
  results-l131.json.
- Shared-variance anchor R²(c_geo | n_cells) =
  47450857051647628732892577262/60369434047817088553843458975 ≈
  **0.786008** (10 groups) — the two definitions of the response
  share most but not all structure. n_cells/per_state counts remain
  EXCLUDED from the bar-eligible set (co-measurements of the
  response; §4 rationale stands).
- **λ126 side read** (28/28 lcg primaries joined to λ127's
  calibration by net name; trained leg has no census-side c —
  recorded, nothing computed): on the n = 28 probe cohort,
  R²(c_geo_walls | n_walls) = **1 exactly** (5 groups — on this
  cohort the wall count determines the walls-arrangement count),
  used_lines 202963/236115 ≈ 0.859594, supp 5309/8745 ≈ 0.607090,
  ops_sc1 = 1 (12 groups, near-mechanical at n = 28), ops_d = 0
  (constant). Descriptive only — NEVER a denominator number, no bar
  read on it (frozen §6).

## 10. Mechanical verdict (read off results-l131.json, per the frozen bars)

- **Kill-bar: PASSED** — λ127's stored exact R²(T) fraction
  reproduced from the raw records FIRST, Fraction-identical (and
  R2_M too); anchors 140/9,860/8,821/7,754/1,067 all exact.
- **Determinism: PASSED** — full re-run and 300-net subsample both
  byte-identical across two runs.
- **BAR-BETTER-KEY: FIRES** — the pair **(class T × n_functional)**
  reaches R² ≈ **0.976026** ≥ 0.60, and the single feature
  **n_functional alone reaches 0.972808** ≥ 0.60: a strictly better
  single compile-decision key than class alone exists among the
  committed frozen features, by a margin of ≈ +0.53 R².
- **BAR-NO-STRUCTURE: FALSIFIED** — the best alternative (0.976026)
  exceeds the no-structure threshold R²_class + 1/20 ≈ 0.491579 by
  ≈ 0.484; the residual beyond class is NOT unexplained noise.
- **Exact R² ranking (top)**: 1. T×n_functional 0.976026; 2.
  n_functional 0.972808; 3. T×n_lines (=T×n_onbox) 0.957861; 4.
  n_lines (=n_onbox) 0.955335; 5. T×n_walls 0.953589; 6. n_walls
  0.950944; 7. T×n_cross 0.897962; 8. T×ks 0.896838; …; baseline
  class-T 0.441579. (Full 24+24 table in results-l131.json.)

**Honest reading (availability tags carried, §5): the better key is
CENSUS-side.** n_functional is the count of functional walls from
the λ105 wall census — the same instrumentation whose stored lines
DEFINE c_geo. As a compile-decision key it is strictly cheaper than
measuring c (no arrangement counting — just wall extraction), but
it is not parameter-side: every PARAM-side committed feature sits at
or below the class baseline (codes ≈ 0.4416, certified_M ≈ 0.2098,
n_dead ≈ 0.1306). The registrable characterization: **the class→c
residual over the 8,821-net denominator is almost entirely the
functional wall count** — within-class variance in realized
arrangement size is within-class variance in the number of live
walls — and (class, n_functional) is the best declared key at
R² ≈ 0.976, with n_functional alone within 0.003 of it. PROVISIONAL
(§28) — the orchestrator adjudicates with first-hand re-verification.


---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (night): ACCEPT — BAR-BETTER-KEY FIRES, verified first-hand; H029's open thread is RESOLVED: the cost key is wall-count-mediated (n_functional is the near-sufficient statistic; class adds only ~0.003 on top of it)

First-hand re-verification performed before acceptance:

1. **The kill-bar verified:** the orchestrator's OWN independent join
   (census-records-cells.jsonl ⋈ atlas-join.json by net id — landing
   automatically on the clean 8,821) + raw-sum SS algebra reproduces
   the class-T baseline R² as a FRACTION-IDENTICAL value to λ127's
   stored exact fraction (2146…3013/4859…6720) — the reproduction gate
   passes at the exact-arithmetic level.
2. **Every headline value reproduced exactly by the orchestrator's
   own computation:** n_functional 0.972808; T×n_functional 0.976026;
   n_walls 0.950944; flat_rich 0.639092; piece_merge 0.635266; the
   class margin over n_functional alone +0.003218; n_dead 0.1306 —
   all exact matches to the lane's committed values.
3. **The codes discrepancy investigated and resolved (no catch):**
   the orchestrator's unsorted-tuple grouping of the `codes` field
   gives 0.4474 vs the lane's 0.441561 — the lane's F10 construction
   is the SORTED tuple (declared in the frozen feature list); the
   delta is a coding difference, not an error, and the availability
   caveat's substance (parameter-side ≪ census-side) is unaffected
   either way.
4. **The join structure verified:** the census records ARE the clean
   denominator (8,821), so the join cannot silently include non-clean
   atlas rows (1,179 atlas rows have no census record — the
   built-vs-clean trap respected by construction).
5. **The non-identity character verified:** R² < 1 with the
   within-group spread datum (within n_functional = 5, c spans
   5..18 — wall crossings collapse cells) — the law is empirical,
   stated as such.

**Adjudicated results:**

- **H029's open thread is RESOLVED: the class→cost residual is
  WALL-COUNT-MEDIATED.** The realized arrangement size is almost
  entirely explained by the number of FUNCTIONAL walls (census-side,
  λ105): n_functional alone R² ≈ 0.9728; the class adds only
  +0.0032 on top of it. The compile-decision key is NOT (class, c)
  but effectively **(n_functional, c)**.
- **The availability caveat is a first-class part of the result:**
  n_functional is CENSUS-side (it requires the wall census —
  cheaper than measuring c, but not parameter-side); every
  parameter-side feature sits at or below the class baseline
  (codes 0.4416 by its declared sorted construction, certified_M
  0.2098, n_dead 0.1306). The wall census is the price of the
  near-sufficient key.
- **The notables stand:** flat_rich (0.6391) and piece_merge
  (0.6353) each beat the whole 24-type class coding as single
  booleans — cheap structural flags carry more cost information
  than the full stratum taxonomy.

**VERDICT: ACCEPT — a clean positive follow-on to a middle-band
negative: the cost key's structure is now measured at both ends
(H029: class is partial; λ131: the wall count is the mediator).
H029's record gains a dated resolution layer. Measurement-grade
throughout; no novelty claim made or needed; any future elevation
of the wall-count law carries the standard fresh §29 debt.**

---

**[DATED ERRATUM 2026-11-21 (late night) — λ132's CATCH-5, CONFIRMED
first-hand: the dated process log above says "three feature lambdas
(F05/F08/F14/F24)" — FOUR feature labels are enumerated (F05
certified_M, F08 n_lines, F14 n_off_box, F24 n_states). Pure
process-log prose; no result, bar, or committed number affected
(λ132 re-verified every value by independent recompute).]**
