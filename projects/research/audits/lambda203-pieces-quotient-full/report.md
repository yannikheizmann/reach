# λ203 (unit 219) — W15-A PIECES-QUOTIENT-VALIDATION · THE FULL RUN

**Clock stamp (read verbatim at compose time):** `Sun Nov 22 08:00:17 CET 2026`

**Lane:** `audits/lambda203-pieces-quotient-full/` — the W15-A FULL RUN, the
pilot's derived stage (λ201, unit 217, adjudicated 2c292e9). Write-first: THIS
skeleton is committed + pushed BEFORE any implementation, scan, or run.

**Governing texts (read IN FULL first-hand this session):**
- GOAL.md (charter) — binding; ALL results PROVISIONAL §28 until the
  orchestrator's first-hand adjudication.
- STATE.md through the current tail (the λ201 pilot adjudication window).
- The AMENDED wave-15 register §A1, audits/lambda197-wave15-register/report.md
  l.401–410, commit 0d3fe4b — the amendment GOVERNS; bar texts transcribed
  VERBATIM at §1 below.
- DATED RENUMBERING AMENDMENT 2 (register l.477–489, clock-read 2026-11-22
  07:59 CET): the W15-A FULL RUN consumes **λ203/unit 219** (the next free
  after W15-D's held λ202/218). This surface has NO register-§3 original label
  (it is the pilot's derived stage, not a §3 row) — the RENUMBERED-2 label
  λ203/219 governs alone; unit = λ+16 verified (203+16=219 ✓).
- The λ201 pilot's frozen record first-hand: report.md (skeleton commit
  e0b8002), l201_pilot.py (sha256 39e1527b395024460a38e2faebc47c68897a6d21
  8af3a286263cedd4310052d, verified this session), results-l201.json (sha256
  db6a16f24f74329a0d3ddedac6833ef56b026f8ca53659b7b189c8fbbf79217d, verified
  this session).
- results-l190.json sha256 **04f57b5c04098725e3684648a8e124af23303676cb7062b2
  4cc0ee18e950d080** verified first-hand this session (the frozen class map:
  23 classes, 28 member nets, 9 distinct pieces values {49, 55, 67, 158, 188,
  194, 351, 363, 369} — read from the artifact, never from memory).

## §0 — RACE GUARD (opening read, first-hand; both reads recorded)

The CRITIC-PROTOCOL tail was read FIRST-HAND at this lane's opening (this
session): the marker then stood **NEXT FREE: λ202 / unit 218**, held by the
IN-FLIGHT W15-D CLOSURE-LEMMA lane (λ202/218) — first-hand status via
`git log` + `git status` ONLY (its lane directory NEVER opened, its outcome
never depended on, never screened against as if free): λ202's skeleton
d03f579 + probe/registered-run fc230bf + wrapper d7dd67c + results layer
1fcb6c3 were on the wall, NO λ202-authored ledger amendment yet in the tail.
This lane's pre-assigned label λ203/219 was fired PAST the marker per
Renumbering Amendment 2's own text ("the next free after W15-D's held
λ202/218").

**The pre-commit re-read (immediately before THIS skeleton commit):** the
W15-D lane's close amendment LANDED at 08:00:10 CET (between the opening read
and this commit) — consuming λ202/218 singly and advancing the marker to
**NEXT FREE: λ203 / unit 219 — THIS lane's OWN pre-assigned held label**, its
NOTE AT THIS MARKER explicitly reserving it: "it consumes λ203/219 at its own
close per its own declared plan → NEXT FREE λ204/220". The race thereby
resolved to the STANDARD single-consumption ordering exactly as Renumbering
Amendment 2's queue design intended; **branch (a) of §10 is LIVE at this
commit**. The tail is re-read immediately before EVERY commit of this lane
(the race-guard); the close branches remain frozen at §10 and the close-time
re-read decides between them.

## §1 — THE OBJECT + THE AMENDED BARS (VERBATIM, register §A1 l.403–410)

The amended object (l.403, VERBATIM):

> **The amended object:** validate the 23-class pieces quotient's EXTENSION
> on genuinely fresh data — fresh generator draws (the λ181 LCG draw
> machinery, fresh seed block pinned at freeze) whose original-8-key vectors
> are computed parameter-side (cheap); a draw whose key vector COINCIDES with
> one of the 23 frozen class vectors must carry exactly that class's frozen
> pieces value(s).

The amended bars (l.405–408, VERBATIM):

> **Amended bars (both-way; the draw count pinned at freeze from the measured
> per-draw cost — see the cost clause):**
> - (a) **CLASS-CONSISTENCY (binding):** every fresh draw whose 8-key vector
>   equals a frozen class vector carries EXACTLY that class's frozen pieces
>   value(s) — any mismatch ⇒ the quotient's extension FALSIFIED (a
>   discovery-grade datum either way: 0 mismatches ⇒ the quotient extends;
>   ≥ 1 ⇒ it does not).
> - (b) **COVERAGE (binding, both outcomes registrable):** fresh draws
>   landing in NO frozen class — = 0 ⇒ the 23 classes cover fresh draws at
>   the sample; ≥ 1 ⇒ new key-vector classes exist (report-only disposition,
>   informative either way, never a failure).
> - **PILOT (≤ 1 CPU-min):** measure the per-draw compile cost on 3 draws +
>   run clause (a) on them; the FULL draw count is DERIVED at freeze from
>   the measured cost within ≤ 10 CPU-min — never silently blown (the
>   conditional re-adjudication idiom).

The trap clause (l.410, VERBATIM):

> **Trap:** HIGH — the per-draw compile cost is the ceiling risk (the pilot
> gates it); the 8-key vector definition must byte-match λ190's
> `class_map` vectors.

The PILOT bar is DISCHARGED (λ201, adjudicated 2c292e9): c_max 0.901398 /
c_mean 0.403833 CPU-s over the 3 registered draws; N_full = 665 derived. THIS
lane executes the FULL run.

## §2 — THE FREEZE PINS (numbers stated, never implicit — register A7)

- **N_full = 665 — PINNED, BINDING** (the orchestrator's adjudicated freeze
  on the pilot's registered deliverable): N_full = floor(600 CPU-s / c_max) =
  floor(600 / 0.901398) = 665. The run itself must complete 665 draws.
- **Cost ceiling: ≤ 10 CPU-min = 600 CPU-s** for the run itself, nice 19. If
  the projected cumulative cost exceeds the ceiling mid-run, STOP and record
  (the conditional re-adjudication idiom) — never a silent overrun, never a
  silent reduction of the pinned count.
- **Seed continuation (the fresh-seed-block convention, stated numerically):**
  the pilot froze seed 20261123 (verified unused repo-wide at its freeze) and
  consumed block positions 1..3 (3 draws × 14 values = 42 stream values). The
  full run CONTINUES the same seed block: **draws 4..668 of
  lcg_stream(20261123)** under the pinned λ181 draw machinery (l178_grid_
  census.py l.94–121; v = F(next(g) % 11 − 5); 14 values/draw), 665 draws —
  GENUINELY FRESH, never re-drawing the pilot's 3.
- **Continuation verified numerically this session (control, read-only):**
  the pinned machinery (transcribed byte-for-byte from l201_pilot.py l.197–
  214) reproduces the pilot's 3 frozen parameter tuples BYTE-FOR-BYTE at
  positions 1..3 (results-l201.json `draws[].params`), and position 4 is the
  next distinct stream element — the continuation is positional, the pilot's
  draws are never re-consumed.
- **Machinery: REUSE, never reimplementation.** The substrate is the pilot's
  own l201_pilot.py — the exact LCG draw machinery, the parameter-side 8-key
  computation (ORIG8 order: n_functional, W, supp, c_geo, n_walls_onbox,
  n_cells, derived_cells, c_geo_walls — byte-matching λ190's `class_map`
  vectors, F1a-discharged at the pilot), the class lookup vs the 23 frozen
  class vectors, and the registered compile (λ158 composite_skip, wrap=True →
  phases["pieces"]["cnt"]). All sha pins carried (the pilot's PINS block
  verbatim incl. results-l190.json 04f57b5c…). The full-run driver is a NEW
  file importing/transcribing the pilot module; the pilot's registered
  results-l201.json is NEVER overwritten.
- **The frozen class map:** results-l190.json `t23_quotient.class_map` — 23
  classes / 9 distinct pieces values, sha 04f57b5c… verified above. The class
  lookup is BYTES: fresh kv8 (list of 8 ints in ORIG8 order) compared by list
  equality against `class_vector` (f226537: byte-identity against the pinned
  artifact, never structural identity).

## §3 — A6 PRE-CHECK (the amended template, register §A6 — BINDING)

**"The clause's statistic is PRODUCIBLE by the declared probe at the declared
size/ceiling, and each conjunct's cell set is NONEMPTY ON THE PINNED
ARTIFACT."** Answered for THIS lane:

- **PRODUCIBLE at 665 draws:** the statistic (key-vector match + pieces
  comparison) is exercised END-TO-END by the pilot's anchor control
  (rand02 → pieces 351 ∈ frozen class values [351]; rand14 → 49 ∈ [49];
  match → compile → compare byte-verified, results-l201.json `f1.anchors`)
  and by the pilot's 3 registered draws (all ok, keys+pieces produced). The
  per-draw cost is measured (c_max 0.901398 CPU-s ⇒ 665 draws ≈ ≤ 600 CPU-s;
  honest projection ≈ 665 × c_mean 0.403833 ≈ 269 CPU-s ≈ 4.5 CPU-min —
  within the ceiling with margin; the c_max frame governs the pin).
- **Clause (a) cell set:** the class-consistency conjunct's cell set on the
  PINNED artifact is the 23 frozen classes with their pieces values —
  NONEMPTY (23 classes). The matched-draw cell set on FRESH data may be
  EMPTY at 665 draws: the pilot's 3/3 draws landed in no frozen class. **The
  vacuous branch is PRE-DECLARED and carried from the pilot's frozen §2
  reading discipline:** if 0 fresh draws match any frozen class at 665, the
  statistic is still PRODUCIBLE (the anchors exercised it end-to-end on the
  pinned artifact) and clause (a)'s 0-mismatch branch reads
  VACUOUSLY-CLEAN — that fact is ITSELF the registrable datum, stated never
  shopped, never elevated; the coverage clause carries the informative load.
  A nonempty matched-draw cell reads clause (a) at full strength: 0
  mismatches ⇒ the quotient EXTENDS; ≥ 1 ⇒ FALSIFIED (the discovery-grade
  datum both ways).
- **Clause (b) cell set:** fresh draws in no frozen class — both outcomes
  registrable at any count (0 ⇒ cover at the sample; ≥ 1 ⇒ new key-vector
  classes exist, report-only, never a failure).
- **PASSES** (with the vacuous clause-(a) branch pre-declared above).

## §4 — THE PER-DRAW PIPELINE + DISPOSITION RULES (carried from the pilot)

Per draw (the pilot's probe_net VERBATIM): kv_census → c_geo (λ150 route) →
build (reps.build; certified box M + wall list) → form (λ148 enumerate_flats
+ build_reduced_form) → stream (λ158 parse_stream) → cells (λ115 rederive_
cells + λ135 derive_structure + dim_S control) → c_geo_walls (λ127 route) →
the 8 keys (ORIG8 order) → compile (λ158 composite_skip wrap=True →
pieces value) → class lookup → pieces comparison. Every stage timed
(process_time); exact Fractions everywhere except the declared timing-class
leaves.

**Draw-disposition rules (frozen at the pilot, carried):**
- A draw whose build/form/stream/cells/compile FAILS is EXCLUDED, the
  exclusion COUNTED and REPORTED with its failure class (the λ105 140-skip
  precedent). Build-fail/form-kill pattern CHANGES vs the pilot (0 failures
  at 3 draws) are a named falsifier surface, never silently absorbed.
- A MATCHED draw whose compile fails is a FALSIFIER-CLASS event (the pilot's
  `falsifier_class_events`), never absorbed into "0 mismatches".
- All 665 disposition outcomes are machine-recorded per draw.

## §5 — FALSIFIERS (named at freeze)

1. Any matched draw (kv8 ∈ frozen class vectors) whose compiled pieces value
   ∉ that class's frozen `pieces_values` ⇒ the quotient's extension FALSIFIED
   (clause (a), binding).
2. Cumulative run cost projected to exceed 600 CPU-s ⇒ STOP + record (never a
   silent overrun; the conditional re-adjudication idiom).
3. Any build-fail/form-kill pattern CHANGE vs the pilot's 3/3-ok record
   (a machinery-defect surface, recorded never silent).
4. A matched draw whose compile FAILS (falsifier-class event per §4).

## §6 — RIDERS (restated on every restatement)

- **identity-grade ≠ cost-grade (λ190):** the pieces values are COST-GRADE
  pipeline-phase op counts (λ157/λ158 pieces-phase), never function piece
  counts; the quotient is cost-grade throughout.
- **f226537 — never structural identity:** every byte-match claim in this
  lane is byte-identity against a pinned file (sha-pinned artifacts, JSON
  byte comparisons), never structural identity.
- **λ187 — no-general-statement scope rider:** every read is AT THIS SAMPLE
  (665 fresh draws of the pinned seed block); no claim about other samples,
  other seeds, or the general population is made or implied.
- **Site-class rider (the W13-C/W15-F distinct-site-classes note):** VACUOUS
  here — this lane counts key-vector classes of nets, no site classes are
  conjoined; stated for completeness, carries no load.

## §7 — REPORT-ONLY CO-TESTS (never verdict-bearing)

- **derived_cells ≡ c_geo_walls per draw** (the λ190 duplicate pair): count
  the extension rate of the identity at 665 draws (pilot: 3/3). Report-only.
- **dimS-vs-derived-cells control** (λ148 dim_S cell count vs λ135 derived
  cells; pilot: 3/3 equal): extension rate at 665. Report-only.
- **Cost ledger:** per-draw + per-stage CPU-s; the honest cost vs the 600
  CPU-s ceiling; stage shares.

## §8 — THE SCAN (own targeted scan, control probe first)

A targeted literature scan precedes the registered run: a CONTROL PROBE first
(the known anchor object — ReLU-cell decompositions / Alexandr–Montúfar
affine-structure counting, the register's own genre-kin vocabulary), then
targeted queries on: (i) key-vector/function-signature quotient maps and
their extension/validation on fresh samples; (ii) class-consistency testing
of invariant maps on piecewise-affine functions; (iii) any published
equivalent of an 8-key-vector → cost-signature quotient on rational
piecewise-affine nets. Every hit judged for object-disjointness vs THIS
lane's object; the scan result recorded as a dated layer, NEVER
verdict-bearing. Defect/surprise policy: anything found that resembles
subsumption is recorded and declared, never absorbed.

## §9 — THE WRAPPER (machine wrapper, verdict declared never silent)

Snapshot → re-run → byte-compare, the λ192/λ193/λ202 idiom: (i) snapshot the
registered results + cost ledger shas; (ii) fresh nice-19 isolated re-run
with structural cost-ledger isolation (the re-run's own stage label, its
timing-derived leaves — per-draw costs, N re-derivations — isolated as
timing-class, NEVER verdict-bearing; the classifier carries the pilot's
fixed cpu_seconds timing-class special case); (iii) timing-class-only
normalized byte-compare (diff keys: date stamps, cpu/wall fields,
date-stamp-bearing leaves) — byte_identical must be TRUE with 0 diverging
non-timing keys; (iv) the registered record re-hashed BYTE-UNCHANGED. The
wrapper verdict is declared, never silent; wrapper-rerun/ artifacts stay
untracked.

## §10 — LEDGER PLAN (race-guard close branches, frozen)

The tail is re-read immediately before EVERY commit. At close, the two
frozen branches (at this skeleton's commit the marker reads NEXT FREE:
λ203/219 — this lane's own label, W15-D's amendment landed 08:00:10 CET; the
close-time re-read decides the branch, both remain frozen):
- **Branch (a) — the tail reads NEXT FREE: λ203 / unit 219** (W15-D's
  amendment landed, consuming λ202/218 and advancing past this lane's label
  per the skip precedent): THIS lane's close consumes λ203/219 normally —
  ONE dated amendment, single consumption, advancing the marker to λ204/220
  (204+16=220 ✓, the renumbered W15-E label).
- **Branch (b) — the tail still reads NEXT FREE: λ202 / unit 218** (W15-D's
  amendment not yet landed, the opening state): THIS lane's close appends ONE
  dated amendment consuming ONLY the held label λ203/219 IN PLACE (the
  λ177/λ183/λ187/λ193 in-place precedent) WITH a dated interleaving note
  that λ202/218 is concurrently held by the in-flight W15-D lane — the
  marker does NOT move; W15-D consumes λ202/218 at its own close and
  advances past this lane's already-consumed λ203/219 per the skip
  precedent. Queue order preserved; never overwrite; never consume
  λ202/218.
- **Any other reading:** record the discrepancy as a dated note and use the
  pre-assigned label λ203/219 (Renumbering Amendment 2 governs; any
  discrepancy is a defect recorded in this report, never a silent fix).

## §11 — HYGIENE

Targeted `git add` ONLY (never `git add -A`); the untracked verify-output.txt
NEVER committed; appends only, no retro-edits; commit + push each dated
layer; the pilot's untracked rerun artifacts (results-l201-rerun.json,
l201-cost-rerun.jsonl) NEVER touched or staged. exp-045 (H009, heavy serial)
NEVER touched — this lane is minutes-scale (≤ 10 CPU-min) at nice 19.
audits/lambda202-closure-lemma/ NEVER opened (status via git log + git
status only).

## §12 — PROVISIONALITY

ALL results PROVISIONAL §28 — this lane's results return to the orchestrator
for first-hand adjudication; nothing here is self-executing. Surprises and
defects are recorded, never silent.

---

*Skeleton frozen at this commit — write-first, BEFORE any implementation,
scan, or run. Clock stamp at compose: `Sun Nov 22 08:00:17 CET 2026`.*

---

## §13 — THE SCAN (dated layer; executed AFTER the skeleton commit 104f79a;
websearch LIVE this session; never verdict-bearing)

**Clock stamp (read verbatim at compose time):** `Sun Nov 22 08:01:07 CET
2026`

**Control probe (first, as frozen at §8):** the known anchor object —
Montúfar-lineage affine/linear-region counting and bounds for piecewise-
linear nets. LIVE and OBJECT-DISJOINT: the control returns the established
lineage (Montúfar–Pascanu–Cho–Bengio 2014; Serra et al. 2017; the 2018
unifying upper-bound framework; Montúfar–Ren–Zhang 2021 maxout/Minkowski
bounds; the 2025 #P-hardness-of-counting result) — all region-COUNTING and
BOUND objects, none a quotient map on key vectors and none an
extension-on-fresh-draws validation. The probe calibrated the search
surface; nothing in it resembles this lane's object.

**Targeted queries + hits (each judged for object-disjointness):**
1. *Empirical validation of invariant-map extension on fresh samples,
   discrete quotient class consistency, piecewise affine:* hits — a quotient
   homology theory of neural representations (arXiv 2502.01360: an
   equivalence relation on INPUT DATA with Betti numbers of representation
   quotients — a topological quotient on data manifolds, not a key-vector →
   cost-value class map on net parameters) — DISJOINT; invariant projections
   of equivariant representations (arXiv 2401.12588) — DISJOINT; quotient
   metric-space regression consistency — DISJOINT.
2. *Discrete invariant signature predicting computation cost,
   out-of-sample extension:* hits — path signatures for time-series ML
   (Rough Transformers, distribution regression, volatility forecasts) — a
   different signature object on paths, DISJOINT; invariant discovery for
   networked systems (2026) — control-systems invariants, DISJOINT.
3. *Frozen signature/fingerprint, out-of-sample validation of a frozen map
   on fresh data:* hits — an RF device-fingerprint Tier-0 out-of-sample
   validation of a frozen encoder (2026, Zenodo) — the closest METHODOLOGICAL
   genre-kin found (the frozen-map-validated-on-fresh-data idiom), but its
   object is an encoder's discriminative necessity on RF hardware
   impairments — DISJOINT from a 23-class 8-key-vector → cost-grade pieces
   quotient on rational piecewise-affine nets.

**SCAN VERDICT: NOTHING SUBSUMING.** No published equivalent of validating
a frozen key-vector → pieces-value quotient's EXTENSION on fresh generator
draws of rational piecewise-affine nets was found; the nearest genre-kins
(region-counting bounds; topological representation quotients;
frozen-signature out-of-sample validation methodology) are all
object-disjoint. Recorded, never absorbed; the scan is never
verdict-bearing.

---

## §14 — THE REGISTERED RUN + DATED RESULTS LAYER

**Clock stamp (read verbatim at compose time):** `Sun Nov 22 08:09:00 CET
2026`. Registered run stamp (read verbatim at run start): `Sun Nov 22
08:02:46 CET 2026`. Machine record: results-l203.json (attempt 2; attempt
1's stopped record preserved at results-l203-attempt1-stopped.json per the
dated defect-fix layer 8f4d92d).

**THE RUN:** all **665 pinned draws** (seed 20261123, block positions
4..668, the pinned λ181 machinery, nice 19) completed — cumulative
**354.772 CPU-s = 59.1% of the 600-CPU-s ceiling**, stop_fired=False.
L0 controls all green and byte-verified IN the registered record:
L0-SEED (positions 1..3 byte-equal the pilot's frozen params — the
continuation is positional, the pilot's draws never re-consumed);
L0-ANCH rand02 → 351 ∈ [351], rand14 → 49 ∈ [49] (the anchors reproduce;
the statistic PRODUCIBLE); L0-FRESH (665 draws vs grid11 10,000 / l105
10,000 / cohort 28 + self-duplicates: PASS, 0 collisions). Determinism
cross-check: positions 4/5/6 byte-reproduce the smoke (67 / 363-matched /
61) — the A6 pre-check's producibility claim confirmed in-record.

**DRAW DISPOSITION (the frozen rules, executed):** 655 ok / **10 excluded
and reported** (8 stream_fail at the stream stage, 2 form_fail at the form
stage — the λ105 140-skip precedent operating at 665 scale; every exclusion
machine-recorded with stage + failure). **THE PATTERN-CHANGE FALSIFIER
SURFACE IS DECLARED, never silent:** the pilot's 3/3-ok record vs 10/665
exclusions here — the exclusion RATE (1.5%) and classes (stream/form
assertion kills, zero build-stage failures) are recorded for the
orchestrator's adjudication as a machinery-surface datum. **Zero
falsifier-class events** (no excluded draw had computable keys matching a
frozen class — all 10 failed BEFORE the keys stage).

### §14.1 — CLAUSE (a), CLASS-CONSISTENCY (binding): **FALSIFIED at the
sample — the discovery-grade datum, registered exactly as the bar froze
it**

The registered machine read (results-l203.json `bars.clause_a.read`,
VERBATIM):

> FALSIFIED at the full sample: 8 mismatch(es) over 45 matched draws —
> the quotient's extension does NOT hold

- 45 of 655 ok draws matched a frozen class vector (6.9%); **8 of the 45
  mismatched** — their compiled pieces values are NOT the frozen class
  values. **37 matched draws carried EXACTLY their class's frozen
  value(s)** (0 mismatches among them).
- **THE 8 MISMATCH EVENTS (every one listed; the load-bearing discovery):**

| pos | class vector (kv8) | frozen value(s) | compiled pieces | M |
|---|---|---|---|---|
| 39 | [7,7,7,27,8,9,22,22] | [363] | **327** | 157/10 |
| 573 | [7,7,7,27,8,9,22,22] | [363] | **327** | 119/16 |
| 66 | [4,4,5,27,8,6,9,9] | [55] | **61** | 715/84 |
| 268 | [4,4,5,27,8,6,9,9] | [55] | **61** | 1203/50 |
| 460 | [4,4,5,27,8,6,9,9] | [55] | **61** | 237/64 |
| 502 | [4,4,5,27,8,6,9,9] | [55] | **67** | 46/5 |
| 550 | [4,4,5,27,8,6,9,9] | [55] | **67** | 235/36 |
| 400 | [6,6,6,27,8,9,18,18] | [188] | **158** | 263/42 |

- **The mismatch structure is class-internal heterogeneity** — the same
  frozen class vector produces DIFFERENT pieces values on different fresh
  draws: class [4,4,5,27,8,6,9,9] → 15 draws at the frozen 55 but 5 draws
  at 61/67; class [7,7,7,27,8,9,22,22] → 4 draws at the frozen 363 but 2
  draws at 327; class [6,6,6,27,8,9,18,18] → 2 draws at the frozen 188 but
  1 draw at 158. The 8-key vector does NOT determine the cost-grade pieces
  value on fresh data; the quotient map is not well-defined off the frozen
  cohort.
- 10 distinct frozen class vectors were hit by fresh draws; **7 of them
  read 0 mismatches** ([3,3,3,27,8,6,6,6] ×7, [4,4,3,26,8,6,9,9] ×4,
  [4,4,5,20,7,6,9,9] ×1, [5,5,7,16,6,7,12,12] ×1, [6,6,6,25,8,8,18,18]
  ×1, [6,6,6,26,8,8,18,18] ×1, [7,7,8,26,8,9,22,22] ×1); 3 carry the
  mismatches above.
- **λ187 scope rider: AT THIS SAMPLE** — 665 fresh draws of the pinned
  seed block; no claim about other samples, seeds, or the general
  population. The 0-mismatch branch among the 37 consistent matched draws
  is a genuine datum; the ≥ 1 branch fires and carries the verdict per the
  frozen bar ("any mismatch ⇒ the quotient's extension FALSIFIED — a
  discovery-grade datum either way").

### §14.2 — CLAUSE (b), COVERAGE (binding, both outcomes registrable)

The registered machine read (VERBATIM):

> 610 fresh draws land in NO frozen class ⇒ new key-vector classes exist
> at the 665-draw sample (report-only disposition, informative either way,
> never a failure); 316 distinct new key-vector class(es) among them

- 610/655 ok draws land in no frozen class; **316 distinct new key-vector
  classes** (summarized in the machine record, top by multiplicity:
  [0,0,0,12,5,4,1,1] ×11, [2,2,2,12,5,4,4,4] ×11, [4,4,3,27,8,6,9,9] ×11,
  [4,4,5,12,5,6,9,9] ×11, [4,4,5,16,6,6,9,9] ×10, then ×9 and below).
  The new-class space includes structurally new regions (c_geo 12 and 6
  vectors with n_functional 0–2 — outside every frozen class's geometry).
- Report-only, never a failure; the informative load the clause carries.

### §14.3 — REPORT-ONLY CO-TESTS (never verdict-bearing)

- **derived_cells ≡ c_geo_walls: 655/655** — the λ190 duplicate-pair
  identity EXTENDS fully at the 665-draw sample (pilot: 3/3).
- **dimS-vs-derived-cells: 655/655** — the control identity extends fully
  (pilot: 3/3).

### §14.4 — HONEST COST (the ledger, never shopped)

Registered run 354.772 CPU-s (59.1% of the 600-CPU-s ceiling; c_mean_this_
run 0.533 CPU-s, c_max_this_run 4.821 CPU-s — ONE heavy draw far above the
pilot's c_max 0.901398, absorbed by the c_max frame's conservatism; the
pinned 665 count was the correct call). L0 controls ≈ +3.3 CPU-s.
TIMING-DERIVED re-derivations isolated in the record and never
verdict-bearing: N_recomputed_max = floor(600/4.821469) = 124,
N_recomputed_mean = floor(600/0.533223) = 1125 — both recorded as
timing-class leaves only; the REGISTERED pin 665 governs and was executed
in full. Attempt-1's stopped 2-draw record preserved (defect-fix layer
8f4d92d).

### §14.5 — SURPRISES (recorded never silent)

1. **THE FALSIFICATION ITSELF** — the quotient does not extend; the
   mismatch pattern is class-internal (same vector → multiple values),
   which is a stronger datum than a single stray draw: the 8-key vector
   under-determines the cost-grade pieces value on fresh data.
2. The 10 exclusions vs the pilot's 3/3-ok — the pattern-change falsifier
   surface, declared above (§14 disposition).
3. c_max_this_run 4.821 CPU-s (one draw) vs the pilot's 0.901398 — a 5.3×
   tail draw absorbed within the ceiling; recorded in the cost ledger.
4. The 316-new-class space includes c_geo-12/c_geo-6 vectors with
   n_functional 0–2 — a geometry region no frozen class occupies.
5. The duplicate-pair and dimS identities extended 655/655 — the two
   report-only identities are MORE robust than the quotient they
   co-measure.

**ALL PROVISIONAL §28** — the falsification, the mismatch table, the
coverage tally, the exclusions, the co-test rates, and every cost figure
return to the orchestrator for first-hand adjudication against
results-l203.json.

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~08:2x CET — λ203 CLOSED; adjudicated from the machine records per the W14-G precedent: the close chain complete on the wall 86a693c → 6a75309 → 6602fc8, the lane's report-back to follow and be verified on arrival)

**ADJUDICATED ACCEPT — CLAUSE (a) FALSIFIED AT THE FULL SAMPLE: 8 mismatches over 45 matched draws — the λ190 23-class pieces quotient's extension DOES NOT HOLD. THE MISMATCH STRUCTURE IS CLASS-INTERNAL HETEROGENEITY: the same frozen class vector produces DIFFERENT pieces values on different fresh draws** — class [4,4,5,27,8,6,9,9] → 15 draws at the frozen 55 but 5 at 61/67; class [7,7,7,27,8,9,22,22] → 4 at the frozen 363 but 2 at 327; class [6,6,6,27,8,9,18,18] → 2 at the frozen 188 but 1 at 158. **The 8-key vector does NOT determine the cost-grade pieces value off the frozen cohort — the quotient map is not well-defined on fresh data.** This is the λ190 identity-grade ≠ cost-grade separation CONFIRMED AT THE EXTENSION FRAME: the class keys are identity-grade (they reproduce on the frozen cohort, byte-verified as the pipeline control), but the pieces values are cost-grade and NOT pinned by the keys — exactly the separation λ190's rider named, now measured as a live falsification rather than a cautionary analogy.

### First-hand verification (independent of the lane; every number re-read at results-l203.json)

- **Clause (a) verified both ways**: n_draws_run = 665; n_matched = 45 (6.9% of the 655 ok draws); n_mismatches = 8; n_ok = 655; the 8 mismatch events listed with class vectors, frozen values, compiled values, and M columns (verified at the record); **37 matched draws carried EXACTLY their class's frozen value(s)** — the 0-mismatch branch among consistent draws is a genuine datum; 7 of the 10 hit frozen classes read 0 mismatches. The frozen bar's both-way phrasing honored: "any mismatch ⇒ FALSIFIED — a discovery-grade datum either way."
- **Clause (b) verified (report-only as pinned)**: 610 ok draws in NO frozen class; **316 distinct new key-vector classes** at the sample — the 23 frozen classes do not cover fresh draws (6.9% match rate); informative, never a failure.
- **The exclusions verified**: 10 draws failed at the stream stage BEFORE the keys stage — zero falsifier-class events (no excluded draw had computable keys matching a frozen class); the failed_classes block carries all 10 by nid and stage.
- **The prior stopped attempt (the defect-fix layer, 8f4d92d) adjudicated KEPT AS EVIDENCE**: attempt-1's projection-stop guard defect recorded never silent; the pilot's cumulative guard restored verbatim; the stopped attempt (2 draws) preserved in the record's prior_stopped_attempt block. The registered attempt-2 run is the only measurement of record.
- **F1 verified**: the anchors rand02 (1.756 CPU-s) / rand14 (0.124) reproduce; F1e freshness PASS over the 665 vs grid11/l105/cohort28 — no collisions; the L0-SEED continuation (positions 4..668) pinned in the committed skeleton BEFORE the run.
- **Cost + wrapper verified**: registered run 354.77 CPU-s (timing-derived) + F1 legs ≈ 357.37 CPU-s total = **59.6% of the 600-CPU-s / 10-min ceiling — no breach**; the pilot's c_max projection (665 × 0.901398 ≈ 599.4 s) conservative by ~1.7×; wrapper WRAPPED-OK (l203-wrapper.json; the snapshot → isolated re-run → timing-class-only byte-compare).
- **Race guard verified**: W15-D's amendment advanced the marker to this lane's label mid-lane (branch (a)); λ203/219 consumed singly at 08:15:47 (6602fc8); the W15-E lane then consumed λ204/220 (ac534c4, 08:17:50); the marker NEXT FREE λ205/221 — the interleaving clean, no overwrite.

### The adjudicated governing statement

The pieces-quotient program closes with a clean negative: **the 23-class quotient is a FROZEN-COHORT object — its class map byte-reproduces on the frozen cohort (identity-grade, the control anchor), but its value-assignment does NOT extend to fresh draws (8/45 class-internal mismatches; 316 new classes at the sample; 6.9% match rate).** The 8-key vector under-determines the pieces value — the identity-grade ≠ cost-grade separation (λ190) is now an extension-frame MEASURED LAW, not a cautionary rider. Scoped per λ187: AT THIS SAMPLE (665 draws of the pinned seed block); no claim about other samples, seeds, or the general population. The mismatch values themselves (327, 61, 158/67) and the per-class hit/mismatch table are registrable data for any future refined-quotient strand (e.g., a key set augmented toward cost-grade determinacy — a named wave-16 candidate, never fired here).

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator. Ledger: λ203/219 consumed (6602fc8). **Both minutes slots free — W15-F (λ205/221) + W15-G (λ206/222) fire next.** Lane CLOSED (the report-back, when it arrives, is verified against this adjudication; any new item gets its dated addendum).
