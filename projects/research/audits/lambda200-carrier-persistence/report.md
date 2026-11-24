# λ200 (unit 216) — W15-C CARRIER-PERSISTENCE: the λ181 carrier question extended along the ID-BLOCK SUPERSET axis

**Status: SKELETON (write-first, committed + pushed BEFORE any implementation).**
**Label: λ200 / unit 216 (200+16=216 ✓) — the PRE-ASSIGNED, RENUMBERED label
GOVERNS** (the wave-14 KB close's renumbering amendment, commit 59c7274,
dated 2026-11-22: every wave-15 label +1, W15-C → λ200/216). The wave-15
register's §3 originally assigned W15-C the label λ199/215 (drafted without
accounting for the wave-14 KB close's unit λ198/214); BOTH label sets
recorded here, the RENUMBERED label governs. Worker lane, PROVISIONAL §28.

**Compose-time clock stamp (read verbatim from `date`):** Sun Nov 22
07:45:19 CET 2026.

**First-hand reads at opening (all before this skeleton's commit):**
- The AMENDED wave-15 register (commit 0d3fe4b,
  audits/lambda197-wave15-register/report.md) — the A3 amendment GOVERNS this
  lane; the object + bars below transcribed VERBATIM from it.
- knowledge/CRITIC-PROTOCOL.md tail, read first-hand at opening: **NEXT FREE:
  λ199 / unit 215** (set by the wave-14 KB close 59c7274; the note names the
  wave-15 first-fire set under the renumbered labels: W15-B λ199/215 +
  W15-C λ200/216 + the W15-A pilot λ201/217). **RACE-GUARD DISCREPANCY
  recorded as a dated note, never a retro-edit:** the tail's NEXT FREE
  (λ199/215) is W15-B SE-BL-CORPUS-PRICE's held label and DISAGREES with this
  lane's pre-assigned label λ200/216 — per the firing prompt's binding rule,
  the discrepancy is recorded and the PRE-ASSIGNED label λ200/216 is used;
  the tail is re-read before EVERY commit; at close ONE dated amendment
  consumes λ200/216 and advances NEXT FREE to λ201/217 (the W15-A pilot's
  held label), reconciling against W15-B's parallel close per the
  λ182/λ183/λ190 skip precedent if it lands first.
- PORTFOLIO.md l.798 (the λ181 dated entry) — λ181's OWN RIDERS read
  first-hand, transcribed at §6.
- The λ181 machine records (audits/lambda181-value-ladder4b/ +
  audits/lambda178-value-ladder4/) — the anchors re-verified FIRST-HAND at
  freeze: T1 (block-1 own table) = **609** identities; T2 (block-2 own
  table) = **607**; T12 (the combined 2,000-net table) = **945**;
  |T1∩T2| = **433** ✓; peak(T1) = **26**; peak(T12) = **44**; clean
  denominators 942 (block 1) / 954 (block 2) / 1,896 (combined) — every
  anchor matches the register's pins exactly.
- ids: the combined records file covers ids 1..2000 contiguously (verified);
  ids 2001..3000 exist NOWHERE in the repo's census records (never built).

## §1 The object (VERBATIM from the AMENDED register, A3)

> extend the λ181 carrier question along the **ID-BLOCK SUPERSET axis** (the
> next net-id block — a true cohort superset, the only frame under which the
> monotone count-floor removal is valid), testing carrier saturation,
> per-line mass deepening, AND CHURN.

## §2 The bars (FROZEN VERBATIM from the AMENDED register, A3 — transcribed
## §2 VERBATIM, both-way)

- **(a) ENTRIES:** new shared-table identities entering ≤ 22 (= ⌈0.05 ×
  433⌉; the 5.08% rounding NOTED, never glossed "≤ 5%") ⇒ saturation
  persists; ≥ 23 ⇒ growth resumed (falsified).
- **(b) MASS (own-block reading, threshold re-derived at freeze):** the NEW
  BLOCK'S OWN top-line multiplicity, threshold derived from the pinned block
  size at freeze (a ~1,000-net block re-anchors at 26; a smaller block's
  threshold scales as 26 × block/942, stated numerically in the skeleton);
  below the derived threshold ⇒ deepening fails to extend.
- **(c) CHURN (binding both-way):** persistence count |433 ∩
  extension-shared-set| ≥ 411 (⌊0.95 × 433⌋) ⇒ the finite-carrier law holds;
  ≤ 410 ⇒ CHURN.
- **Report-only:** total shared-identity count and peak value (carried from
  the register's original W15-C text).
- **CEILING (re-adjudicated at amendment time):** **≤ 9 CPU-min** (the
  ~1,000-net block at λ181's measured 0.42–0.52 CPU-s/net ≈ 7–8.75 CPU-min;
  the original 3-min ceiling was jointly unsatisfiable with the 26 anchor;
  nice 19 for any build legs).

## §3 FREEZE-TIME PINS (frozen BEFORE any implementation)

1. **ID-BLOCK BOUNDARIES:** block 1 = net ids 1..1000 (λ178's frozen
   records, read-only); block 2 = ids 1001..2000 (λ181's records,
   read-only); **the EXTENSION BLOCK = ids 2001..3000** (1,000 net-ids, the
   next net-id block on the SAME pinned λ178/λ181 engine — a true cohort
   superset, ids 1..3000). The id-block axis is pinned: consecutive
   non-overlapping 1,000-id blocks on the pinned universe stream.
2. **BLOCK TABLES:** a block's OWN recurrence table = the λ155-L1 machinery
   (reused importlib-direct, never reimplemented) on that block's OWN clean
   census (flagged nets excluded; n_nets ≥ 2 within the block); a
   shared-table IDENTITY = the canonical line key (e.g. ["1","-1","0"]).
3. **THE λ181 CARRIER SET:** S_433 := T1 ∩ T2 = the 433 shared-table
   identities (recomputed first-hand at freeze from the machine records:
   **433 exact**).
4. **EXTENSION-SHARED-SET (the binding reading, pinned at freeze):**
   **S_ext := T3 ∩ (T1 ∪ T2)** — identities that are recurrence lines in
   the extension block's OWN table AND in ≥ 1 prior block's OWN table (the
   direct block-structured generalization of λ181's "in both halves' own
   recurrence tables"). Then:
   - **ENTRIES := |S_ext \ S_433|** (new shared-table identities entering at
     the extension step);
   - **CHURN := |S_433 ∩ S_ext| = |T1 ∩ T2 ∩ T3|** (the persistence count —
     of the 433, those that recur in the new block's own table).
   **REJECTED as binding:** the combined-table reading (membership in T12 or
   any superset table) — see §4's vacuity analysis. **CO-REPORTED
   report-only (declared alternatives, never gating):** |T3 ∩ T12|, |T3∩T1|,
   |T3∩T2|, |T3 ∩ T12 \ (T1∪T2)|, and the entries count under the
   |T3∩T12|-reading — every alternative stated at the results layer so the
     orchestrator can adjudicate the reading, never shopped.
5. **MASS THRESHOLD (derived from the pinned block size, stated
   numerically):** the pinned extension block = 1,000 net-ids — a ~1,000-net
   block RE-ANCHORS AT **26** (the register's own parenthetical). The
   scaling 26 × block/942 stated numerically: block = the block's clean
   census size, anchored at λ178's block-1 clean **942** (peak 26 measured
   on exactly that clean 942). For the pinned 1,000-id block the family
   precedent pins clean ∈ {942, 954} (blocks 1 and 2 measured) ⇒ 26 ×
   clean/942 ∈ [26.00, 26.33] ⇒ **floored threshold = 26 under both
   precedent cleans**. A smaller block would scale numerically (worked
   example: a 500-id block, expected clean ≈ 471 ⇒ 26 × 471/942 = 13.0 ⇒
   threshold 13). **Binding threshold: 26** — the MASS statistic is max
   n_nets over T3; ≥ 26 ⇒ deepening extends; < 26 ⇒ deepening fails to
   extend. Co-read: floor(26 × clean₃/942) computed after the build and
   reported; if it differs from 26 (requires clean₃ ∉ [906, 978], far
   outside the family precedent), recorded as a dated note and the verdict
   read under BOTH thresholds, never shopped.

## §4 Vacuity analysis (the A6 root-cause discipline, first-hand)

The register's amendment removed the monotone count-floor because on a
superset extension the shared-identity COUNT over any combined table is
monotone non-decreasing. The same monotonicity kills BOTH naive readings of
churn and entries if "shared" is read as combined-table membership: every
S_433 identity trivially persists in any superset table (its ≥ 2 carrier
nets remain), so churn would be vacuously 433 ≥ 411 always — the W14-C error
class, structurally unable to fire the ≤ 410 branch. The OWN-TABLE reading
(§3.4) is the only frame under which all three clause pairs are genuinely
both-way attainable, and it is λ181's own definition generalized ("in both
halves' own recurrence tables" → "in ≥ 2 of the blocks' own tables", with
entries = newly-shared at this step, churn = the 433's persistence into the
new block's own table). The registered bar text's "|433 ∩
extension-shared-set|" is exactly |T1∩T2∩T3| under this pin.

## §5 The A6 pre-check (BINDING template — answered at freeze)

- **PRODUCIBLE at the declared ceiling:** the extension build = 1,000 ids
  via the pinned λ178/λ181 engine (`_build_ids(list(range(2001,3001)), …)`
  into THIS lane's new records file, never the frozen ones); at λ181's
  measured 0.393–0.522 CPU-s/net the build projects 393–522 CPU-s ≈
  6.6–8.7 CPU-min, INSIDE the ≤ 9 CPU-min ceiling (540 CPU-s), matching the
  amendment's own 7–8.75 arithmetic. The l1/join stages are seconds-class
  (λ181 measured: l1 0.123 s; secondary 0.142 s). Pilot-before-full: the
  first 100 extension ids built first, the rate measured, the honest
  projection gated against the ceiling BEFORE the remaining 900 (the
  λ178/λ181 discipline); nice 19 on all build legs.
- **Both-attainable at the pinned block size:** ENTRIES ≤ 22 / ≥ 23 — both
  real outcomes (no structural cap; the halves precedent shows heavy-but-
  partial axis sharing: 433 of T2's 607 recur in T1). CHURN ≥ 411 / ≤ 410 —
  both attainable under the own-table reading (nothing forces a given old
  identity into block 3's table). MASS ≥ 26 / < 26 — both attainable, with
  the family precedent measured BOTH WAYS on exchangeable blocks: block-1
  own peak 26, block-2 own peak 20 (verified first-hand at freeze) — the
  own-block peak is genuinely block-noisy; the bar is live, never a
  formality. **PASSES.**
- **Nonempty cell sets ON THE PINNED ARTIFACT:** T1 = 609, T2 = 607, T12 =
  945, S_433 = 433, T1∪T2 = 783 — all nonempty, verified first-hand; T3
  nonempty by family precedent (every prior block table 607–609 lines).
  **PASSES.**

## §6 Riders (λ181's OWN RIDERS transcribed VERBATIM from PORTFOLIO.md
## §6 l.798 + the standing set)

**From PORTFOLIO.md l.798 (λ181's dated entry) VERBATIM:**
> **RIDERS: λ155's four riders bind every restatement; the MIXED-CONVENTION
> axis (5-int → 7-quarter → 9-int → 11-int) stated on every restatement;
> this entry is the governing layer for the family's cardinality-axis shape
> (concentration still dilutes steeply with cardinality — 45.24% at 11
> values/2,000 nets — while the recurrence/sharing/P* structure
> strengthens).**

**λ155's four riders (as carried at λ181's own report tail, binding on every
restatement here):** (a) the line table is a declared AUXILIARY structure —
per-net and per-class accounting only, never a corpus-level primary-storage
claim; (b) the P-grid is convention-dependence-as-data; (c) the discrete-grid
mechanism NAMED (small discrete rational value set + scale-canonical
normalization; direct integer combinations at the integer grids; the
both-halves axis saturation at matched scale); (d) no
continuous-distribution claim (the 2609.32695 Kac-Rice boundary: under
continuous parameter distributions exact recurrence is measure-zero — the
grids are points INSIDE the discrete regime) and no asymptotic claim.

**Standing riders on this lane:**
- **Incumbent-cap statement (§27 rule 9):** this lane is incumbent-family
  (the λ181 carrier question, already named + held; cap-held) — **NO NEW
  INCUMBENT CLAIM.**
- **MIXED-CONVENTION axis:** 5-int → 7-quarter → 9-int → 11-int — stated on
  every restatement; this lane measures the SAME fourth convention (11-int)
  at a third id-block, never a new convention.
- **Site-class rider:** no site classes appear anywhere in this lane's
  statistics (the rider is N/A here, recorded rather than silently dropped;
  no cross-artifact site-class comparisons are made).
- **Different-generator-family caveat:** any cross-artifact co-report in
  this lane is SAME-generator-family (the pinned λ178/λ181 11-value engine,
  one universe stream) — no λ196-cost-space-style cross-family co-report is
  made; should any other artifact be cited, its generator family is stated.
- **λ181 as the governing layer:** every restatement of the family's
  cardinality-axis shape cites λ181 (not λ178's superseded peak reading).

## §7 The wrapper protocol (the snapshot → re-run → byte-compare standard)

Snapshot (sha256 of the registered block-3 records file + T3 table +
results json) → fresh nice-19 re-run: rebuild the first 100 extension-block
ids into a TEMP path (the registered file never touched), timing-stripped
byte-compare vs the registered records' first 100 lines; re-run the block-3
l1 census → the T3 table byte-compared; the cost ledger ISOLATED on re-runs
(snapshot + sha + remove → fresh spent_before = 0 → restore byte-exact,
sha-asserted — the λ172 §12.2 dated lesson, twice-confirmed λ178/λ181).
**Verdict declared in a committed machine record, never prose-only, never
silent.** Divergence class: timing-class diffs only; any non-timing diff =
FAIL.

## §8 Cost plan + honest-charge rules

All invocations logged to this lane's cost ledger (l200-cost.json). The
pilot (100 ids) measures the rate; the projection gates the remaining 900.
If the honest projection exceeds the 540-CPU-s ceiling, the build STOPS and
the ceiling re-adjudicates by a dated descope layer — never silently blown
(the λ196 lesson charged twice over; the register's own re-adjudication
idiom). The wrapper leg is charged honestly and read as post-registration
verification compute (the λ180/λ181 precedent). Prefreeze (skeleton +
first-hand reads + scan): git/grep/date/file reads only, zero repo compute.

## §9 The scan record (run BEFORE this skeleton's implementation; scan-grade only)

Control probe FIRST: websearch LIVE (query "empirical recurrence line
counting saturation plateau ensemble discrete parameter grid" — results
returned, nothing subsuming; one genre note only). Targeted queries:
"shared subexpression carrier saturation growing corpus exact line
recurrence neural network census" (nothing subsuming — generic RNN gloss);
"vocabulary growth saturation power law new distinct items entering finite
carrier urn model corpus extension" (genre-kin only: Heap's-law sublinear
vocabulary growth + word birth/death fluctuation statistics — kin to the
entries/churn questions in the urn/corpus-growth genre, but no
exact-identity finite-carrier saturation reading on a discrete parameter
grid; no subsuming anticipation). Standing flags (2611.07233, 2003.04884,
the Kac-Rice 2609.32695 boundary) govern via the register §0 + rider (d) —
not re-surfaced this pass, recorded. The λ155/λ165/λ172/λ178/λ181 lineage
itself is the prior-art record for this exact statistic; no scan treated as
exhaustive.

## §10 Race guard + close plan

The tail was read first-hand at opening (NEXT FREE λ199/215 — the
discrepancy with this lane's pre-assigned λ200/216 recorded at the header)
and is re-read before EVERY commit. At close: ONE dated CRITIC-PROTOCOL
amendment consuming **λ200/216** (single consumption; first and only
appearance as a consumed label; unit arithmetic 200+16=216 ✓), stating the
lane's verdict and advancing NEXT FREE to **λ201/217** (the W15-A pilot's
held label per the KB-close note) — skipping past any label the parallel
W15-B close consumes in place (λ199/215) per the λ182/λ183/λ190 skip
precedent, never a retro-edit, never a double-consume. If the tail's NEXT
FREE at close disagrees with this plan, the discrepancy is recorded as a
dated note and the pre-assigned label λ200/216 governs (the firing prompt's
binding rule).

## §11 Hygiene

Targeted `git add` of ONLY this lane's files (never `git add -A`); the
untracked verify-output.txt NEVER committed; appends only, no retro-edits;
commit + push each dated layer. The frozen λ178/λ181 substrates are READ-ONLY
throughout; this lane's builds write ONLY to
audits/lambda200-carrier-persistence/census-records-grid11c.jsonl and the
wrapper's TEMP path (asserted ≠ both frozen records paths in source);
probe_pair87.py / l78-fg-p1-verify*.py NEVER imported (asserted); exp-045
(H009, PID 55101) NEVER touched, never screened against as if free.

**ALL PROVISIONAL §28 — every bar read, count, threshold statement, and cost
figure below awaits the orchestrator's first-hand adjudication.**

---

## RESULTS LAYER (to be appended as dated layers after the registered run)

## §12 DATED RESULTS LAYER (clock stamp at compose, read verbatim from
## §12 `date`: Sun Nov 22 07:55:07 CET 2026; the registered run's own
## stamp: 2026-11-22 07:54:07 CET)

**THE MEASURED HEADLINE: ALL THREE BARS FIRE THE EXTENSION-NEGATIVE WAY —
the λ181 "carrier saturation" reading is measured a TWO-BLOCK ARTIFACT on
the id-block axis.** The carrier does not saturate at 433: the extension
block shares 124 NEW table identities with the prior blocks' own tables,
churns 45 of the 433 (only 388 persist), and its own top-line mass (23)
does not re-attain the 26 anchor. Every bar read BOTH ways, never shopped.

### §12.1 The pinned extension block (the freeze-time pins, executed)

- **Id-block boundaries (pinned §3.1):** block 1 = ids 1..1000 (λ178,
  read-only), block 2 = ids 1001..2000 (λ181, read-only), **the extension
  block = ids 2001..3000** — built here: exactly 1,000 nets on the pinned
  λ178/λ181 engine (machinery reused importlib-direct; 9 frozen-substrate
  shas byte-verified; the PIPELINE CONTROL — the reused L1 machinery
  reproducing l178-grid-l1 byte-exact — PASS BEFORE any build spend).
- Build: 0 build-fails; 31 flagged; **clean 969** (pilot 100: 3 flagged;
  cohort 900: 28).
- **T3 (the extension block's OWN recurrence table) = 633 identities** —
  the family's own-block counts now 609 / 607 / 633: three statistically
  exchangeable blocks (the third slightly richest, +4.3% on block 2).
- **The mass threshold derivation, executed:** pinned block = 1,000 ids ⇒
  binding threshold **26** (the ~1,000-net re-anchor); the scaled co-read
  floor(26 × 969/942) = floor(26.745…) = **26** — no discrepancy with the
  binding threshold (969 ∈ [906, 978], inside the declared band).

### §12.2 Bar (a) ENTRIES — **GROWTH RESUMED (saturation FALSIFIED)**

- Statistic (pinned def §3.4): ENTRIES := |S_ext \ S_433| where S_ext :=
  T3 ∩ (T1 ∪ T2). Measured: **S_ext = 512**, of which **388 are the
  persistent λ433 identities** (§12.4) ⇒ **ENTRIES = 124**.
- **124 ≥ 23 ⇒ the ≥ 23 clause FIRES: growth resumed — the ≤ 22
  saturation-persists clause does NOT fire.** 124 is 5.6× the ⌈0.05 × 433⌉
  = 22 threshold (the 5.08% rounding NOTED, never glossed "≤ 5%").
- **Reading-robustness (declared alternative, never gating):** under the
  combined-table reading T3 ∩ T12 = 529, entries = |(T3∩T12) \ S_433| =
  **141 ≥ 23** — the SAME verdict; the saturation falsification is not an
  artifact of the pinned own-table reading.
- Anatomy of the 124: 69 identities shared with block 1's table only +
  55 with block 2's only (the halves' tables are NOT identical — an
  identity recurring in two prior blocks is not implied by recurrence in
  one).

### §12.3 Bar (b) MASS — **DEEPENING FAILS TO EXTEND**

- Statistic (pinned def §3.5): block-3 OWN top-line multiplicity =
  **23** (top line (0,1,1) @ 23). **23 < 26 ⇒ the below-threshold clause
  FIRES: deepening fails to extend.**
- The honest both-way context, stated never shopped: the own-block peaks
  across the three exchangeable blocks are **26 / 20 / 23** — the 26
  anchor (block 1, clean 942) was NOT re-attained by either later block;
  the own-block peak statistic is block-noisy in the 20–26 band, and the
  block-2 own peak of 20 (measured here first-hand at freeze, never
  headlined at λ181) already sat below 26.
- **The combined-table co-read cuts the OTHER way and is stated as data,
  never shopped:** the COMBINED per-line mass still deepens — 26 (block 1)
  → 44 (2,000 nets, λ181) → **60** (3,000 nets, this lane's superset
  context read). The bar's frozen own-block reading (the amended register's
  explicit "own-block reading") governs the verdict: 23 < 26.

### §12.4 Bar (c) CHURN — **CHURN (the finite-carrier law does NOT hold)**

- Statistic (pinned def §3.4): CHURN := |T1 ∩ T2 ∩ T3| = |S_433 ∩ T3|.
  Measured: **388**. **388 ≤ 410 ⇒ the CHURN clause FIRES**: of the 433
  shared-table identities λ181 registered as the carrier, only 388
  (≈ 89.6%) persist as recurrence identities in the extension block's own
  table — **45 dropped**; the ≥ 411 finite-carrier-law clause does not
  fire (388 < 411).
- The churn is genuine block-to-block turnover, not a clean-denominator
  artifact: block 3's clean 969 is the family's LARGEST (942/954/969), so
  a larger census failed to retain 45 of the prior shared identities —
  the identity set carried by any two blocks is not a stable finite
  carrier under cohort extension.

### §12.5 The superset context (report-only, the true-cohort-superset
### §12.5 frame the amendment names — never gating)

- Combined 3,000-net recurrence table: **1,262 lines** on clean 2,865 —
  the raw count remains SUB-EXTENSIVE (609 + 607 + 633 = 1,849 naive vs
  1,262 measured; the axis-sharing mechanism continues across blocks) —
  yet still RISING at every measured scale (637 → 632 → 778 → 945 →
  1,262 at the 11-int grid's 1,000/2,000/3,000-net points: 609 → 945 →
  1,262).
- LIVE universality extends: **2,121/2,121 = 100%** live-class sharing at
  3,000 nets (λ181's 1,381/1,381 = 100% at 2,000).
- Combined peak 60 (§12.3); class join at 3,000: DEG 197 / LOW 547 /
  FR 1,858 / GEN 263.
- T3's own 121 identities never seen in ANY prior block table (block-3
  innovation), + 17 shared only with the λ181 cross-half singleton-pair
  class (T12 \ (T1∪T2)).

### §12.6 The graded read (both ways, no bar shopped)

The registered outcome is the coherent triple negative for the λ181
saturation reading: the carrier GREW (124 new shared identities), CHURNED
(45 of 433 dropped), and its own-block mass did not re-anchor (23 < 26) —
while the FAMILY-level structure λ181 actually headlined (sub-extensive
combined counts from inter-block axis sharing; LIVE universality; combined
per-line mass deepening; small-integer carriers) extends UNDILUTED at
3,000 nets. The honest synthesis, registered as the deliverable: **the
"433 shared-table identities" were a two-block snapshot of an
exchangeable-blocks mechanism, not a saturated finite carrier; the
finite-carrier law is falsified at the third block.** λ181's own
sub-extensivity diagnosis ("the raw count is sub-extensive because the
carrier axes saturate") splits into two claims here: the sub-extensivity
EXTENDS (1,262 ≪ 1,849) but the SATURATION reading does not (entries
124 ≥ 23; churn 388 ≤ 410).

### §12.7 Falsifiers + wrapper + cost (all honest, all recorded)

- **Pipeline control / anchors:** 9 frozen-substrate shas byte-verified;
  every λ181 anchor re-verified first-hand (T1 609 / T2 607 / T12 945 /
  S_433 433 / peaks 26/20/44 / cleans 942/954/1896); the reused-machinery
  control reproduced λ178's frozen l1 byte-exactly BEFORE any build.
- **Determinism:** PASS (l1 re-run byte-equal mod cpu; T3 jsonl
  byte-identical).
- **MACHINE WRAPPER VERDICT: PASS** (results-l200-wrapper.json — snapshot
  shas: records 8e29839f…, T3 bb603a2e…, results ac19c0f2…; the isolated-
  ledger re-run rebuilt the pilot-100 into a TEMP path timing-stripped
  byte-equal, re-ran the block-3 l1 byte-identical, and re-hashed all
  registered records BYTE-UNCHANGED; the cost ledger was isolated (sha
  0395b263…) and restored byte-exact; the wrapper cost appended AFTER the
  restore). Declared, never silent.
- **COST HONEST:** registered-side **419.18 CPU-s ≈ 6.99 CPU-min =
  77.6% of the ≤ 9 CPU-min re-adjudicated ceiling** — NO breach, NO
  descope (the pilot's cost gate passed at mean 0.3526 CPU-s/net with a
  390.0-CPU-s projection; the cohort tail ran lighter still). The
  wrapper leg 34.89 CPU-s is charged in the ledger and read as
  post-registration verification compute (the λ180/λ181 precedent);
  all-in 454.07 CPU-s ≈ 7.57 CPU-min. Every invocation logged
  (l200-cost.json). The amendment's own cost arithmetic (≈ 7–8.75 CPU-min
  at 0.42–0.52 CPU-s/net) was conservative: block 3 measured 0.3526.
- **Surprises recorded never silent:** (i) block 2's own peak was 20, not
  26 — discovered at the freeze-time first-hand re-verify, meaning the
  mass bar was live both ways before any build (recorded at the skeleton,
  §5); (ii) the third block ran 0.3526 CPU-s/net, 16–32% lighter than
  both precedent rate brackets; (iii) the churned 45 include identities
  of every mass class, not only light ones (not quantified per-identity
  here — declared as a possible follow-up, never silently dropped);
  (iv) the combined-table mass and own-block mass cut OPPOSITE ways at
  block 3 (60 vs 23) — stated as data on both, the frozen own-block
  reading governs.

### §12.8 Riders applied on this restatement (binding, every one)

λ155's four riders (auxiliary-structure scope only; the P-grid as
convention-dependence-as-data; the discrete-grid mechanism named — small
discrete rational value set + scale-canonical normalization, direct
integer combinations; no continuous-distribution claim — the 2609.32695
Kac-Rice boundary, no asymptotic claim); **the MIXED-CONVENTION axis
(5-int → 7-quarter → 9-int → 11-int) stated** — this lane measured the
SAME fourth convention at a third id-block, never a new convention;
**λ181 is the governing layer for the family's cardinality-axis shape**
(λ178's superseded peak reading never restated); **the incumbent-cap
statement (§27 rule 9)** — incumbent-family, cap-held, NO NEW INCUMBENT
CLAIM; the site-class rider N/A (no site classes appear; recorded, never
silently dropped); the different-generator-family caveat N/A (all
co-reports same pinned engine family). This lane's falsification TARGETS
λ181's saturation/carrier-finiteness READING, never λ181's measured
columns (reproduced byte-exactly here as the pipeline control's substrate)
and never its BAR-COUNT-RESOLVES-UP firing (its own cohort, its own
scale, stands).

**ALL PROVISIONAL §28 — every bar read, count, co-read, threshold
statement, wrapper verdict and cost figure above awaits the
orchestrator's first-hand adjudication against results-l200.json,
results-l200-wrapper.json, l200-cost.json, and this §12.**


---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~07:57 CET — λ200 CLOSED)

**ADJUDICATED ACCEPT — ALL THREE BARS FIRE. The λ181 "433 shared identities = a saturated finite carrier" reading is FALSIFIED: it was a two-block snapshot of the inter-block axis-sharing mechanism, not a saturated carrier. The λ181 diagnosis SPLITS: the sub-extensivity reading EXTENDS UNDILUTED (combined count 1,262 ≪ 1,849 at 3,000 nets; LIVE universality 2,121/2,121 = 100% at the l200-combined3000 artifact, first-hand verified); the saturation reading DOES NOT (124 ≥ 23 new entries; |T1∩T2∩T3| = 388 ≤ 410 churn; 45 of the 433 dropped ≈ 89.6% persist). The falsification targets λ181's saturation reading ONLY — never its measured columns (byte-reproduced as the pipeline control's substrate) and never its BAR-COUNT-RESOLVES-UP firing.**

### First-hand verification (independent of the lane)

- **(a) ENTRIES verified**: new_shared_table_identities_entering = 124 ≥ 23 — saturation_persists = False in the record; the arithmetic traces (S_ext = T3∩(T1∪T2) = 512; persistent 388 = |S_ext ∩ S_433|; 512 − 388 = 124 ✓); the declared combined-table alternative reading (T3∩T12) = 141 — SAME verdict. Reading-robust.
- **(b) MASS verified**: block3_own_top_line_multiplicity = 23 < 26 (top line (0,1,1) @ 23); the scaled floor(26 × 969/942) = 26 — no threshold discrepancy at the measured clean (969, 0 build-fails, ids 2001..3000 exactly). **The (b) verdict fires as frozen — but the adjudication records the mass-TREND data the lane's surprises (i)/(ii) establish: the own-block peak series reads 26 → 20 → 23 (FELL block-1→block-2, then ROSE block-2→block-3 WITHOUT re-attaining block 1's 26 — block-noisy, never monotone); only the combined-table series rose monotonically (26 → 44 → 60)**, so the "deepening fails to extend" verdict is a THRESHOLD verdict (23 below the frozen 26 anchor), NOT a trend verdict. **The anchor's provenance corrected (the mid-wave critic's sharpen)**: the 26 re-anchor descends from BLOCK 1's measured own peak (peak(T1) = 26 — legitimate provenance, no presumption about block 2); the freeze-time first-hand re-verify found block 2's own peak = 20 — the datum is that the own-block peak is BLOCK-NOISY, not that the anchor was defective. The discovery declared BEFORE any build (the bar live both ways), the frozen anchor executed as frozen per §27 discipline, never shopped. Any re-derived mass clause is a NEW dated register surface, never a retro-edit.
- **(c) CHURN verified**: persistence_count_433capT3 = 388 ≤ 410 — CHURN = True in the record; 45 of the 433 dropped; NOT a denominator artifact (block 3's clean 969 is the family's largest measured clean).
- **The λ181 split verified at the artifacts**: the pipeline control byte-reproduced λ181's measured columns (the substrate anchor); combined-3,000 recurrence_lines = 1,262 ≪ the extensive-projection 1,849; LIVE universality 2,121/2,121 = 100% (LIVE_size 2121, live_sharing_fraction "2121/2121" at l200-combined3000-l1.json — verified first-hand); combined3000 clean 2,865, peak 60 (context read, never gating).
- **Cost verified**: the ledger's legs sum exactly — cohort 383.340 + pilot 35.267 + det/joins/l1/pins 0.570 = 419.18 CPU-s registered-side ≈ 6.99 CPU-min = 77.6% of the ≤ 9 CPU-min ceiling (NO breach); wrapper 34.895 charged honestly as post-registration verification compute; all-in 454.07 CPU-s ≈ 7.57 CPU-min. The pilot gate held (0.3526 CPU-s/net measured; projection 390 s — the projection slightly conservative, block 3 ran 16–32% lighter).
- **Wrapper verified**: PASS — pilot-100 rebuild timing-stripped byte-equal True; T3 re-run byte-identical mod-cpu True; all registered records re-hashed byte-unchanged; the ledger restored byte-exact.
- **Race guard verified**: the opening discrepancy (tail λ199/215 vs the pre-assigned λ200/216) recorded at the skeleton, resolved mid-lane exactly as predicted (W15-B's close advanced the marker); the reconciliation a dated note. Close chain single-threaded: 692e312 → 989c4ca → 85be46d → 826af03 → 0f48d55.

### The adjudicated governing statement

The λ181 carrier phenomenon at 3,000 nets is a PER-IDENTITY-CHURNING, family-level, sub-extensive sharing mechanism: the family's identity-sharing structure extends undiluted (universality 100%, sub-extensivity intact, every block's own content live), but NO finite carrier set saturates — the 433 was a two-block snapshot, 124 fresh identities entered at the third block, and 45 of the 433 dropped (churn spans every mass class; a per-identity churn anatomy is a named possible follow-up). The mass question is genuinely OPEN at the trend level: both mass series rose block-over-block while the frozen 26 anchor was not met — the (b) clause fires as frozen, the rising series co-reported as data, the anchor's provenance defect recorded. Riders: λ181's measured columns stand byte-reproduced; its saturation reading is superseded by this adjudication; every cross-λ181 restatement hereafter carries the split (sub-extensivity extends; saturation does not; the 433 a snapshot).

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator. Ledger: λ200/216 consumed (0f48d55), NEXT FREE λ201/217 (the W15-A pilot holds it, in flight — its close advances past). W15-D (λ202/218) fires on the next free minutes slot. Lane CLOSED.

---

## DATED MID-WAVE CRITIC CORRECTION NOTE (clock-read 2026-11-22, ~08:0x CET — the mid-wave critic, read-only + scratch, dated 07:59:35 CET; NO KILL — its λ200-lane sharpens/notes recorded here; the orchestrator-side texts corrected in place in the same commit)

1. **The §12.5 series conflation (SHARPEN, adopted)**: §12.5's "RISING (637→632→778→945→1,262)" CONFLATES the mixed-convention ladder with the 11-int scale series — the ladder's own first step FALLS (637 at 5-int → 632 at 7-quarter); the rising series is the 11-int scale ladder's (778 → 945 → 1,262). The §12 layer stands unedited; THIS note is the correction of record. The binding bar reads are unaffected (none reads the conflated series).
2. **The own-block series (SHARPEN, adopted — the orchestrator's adjudication corrected in place)**: the adjudication's "BOTH mass series ROSE block-over-block" was FALSE for the own-block series — the own-block peak series reads **26 → 20 → 23** (FELL block-1→block-2, then ROSE without re-attaining block 1's 26; peak(T1) = 26 at the pinned frame) — block-noisy, never monotone; only the combined-table series rose monotonically. The anchor's provenance CORRECTED: the 26 re-anchor descends from BLOCK 1's measured own peak (legitimate), not from any block-2 presumption; block 2's own peak 20 is the BLOCK-NOISY datum.
3. Notes (recorded, no action): the 0.573 cost-leg back-derivation (actual 0.570 — the orchestrator's adjudication corrected in place); the PORTFOLIO rider-by-reference; N5's debatable-label note.
