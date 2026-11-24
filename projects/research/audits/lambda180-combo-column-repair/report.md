# λ180 (unit 196) — W13-A COMBO-ZERO-COLUMN-REPAIR: the λ176 §12 correction's consummation probe — the direct exact evaluation of the full-dmap and active-restricted output-column sums on all 58 combo pairs

- **Status**: PREREGISTRATION SKELETON — committed + PUSHED FIRST per the
  write-first mandate, BEFORE any implementation or measurement. The bars
  below are the wave-13 register's, transcribed VERBATIM (register §3
  W13-A item 2, l.43 of `audits/lambda179-wave13-register/report.md`);
  frozen at THIS commit, never shopped, never re-worded. The
  class-membership test + the activity gate + the relabeling arithmetic
  are THIS lane's L0 duty, frozen HERE before any pair is classified.
- **Fired**: 2026-11-22, 04:29:45 CET (STAMPED FROM THE CLOCK: `date`
  read at compose time — output "Sun Nov 22 04:29:45 CET 2026", the
  timestamp-erratum binding rule), by the orchestrator per the wave-13
  register §3 W13-A + the register adjudication layer (ba05de1: "W13-A
  FIRES NOW (mandatory first, slot 1)"; "the next fired lanes take
  λ180/196 and λ181/197").
- **Lane**: λ180 / unit 196 (180+16=196 ✓, read first-hand at the
  CRITIC-PROTOCOL tail at this lane's opening: NEXT FREE: λ180/unit 196,
  set by λ179's single-consumption amendment fdca381). Results
  PROVISIONAL (§28 two-hands) until the orchestrator's first-hand
  adjudication.
- **Mode**: minutes-class compute lane. **Cost ceiling ≤ 10 CPU-min,
  nice 19, single process, `__main__`-guarded** (register §3 W13-A
  item 5; the λ176 registered-run precedent ≈ 3.5–4 CPU-min lane
  total; the repair adds per-pair bit/w3 recording + 58 direct
  evaluations — the ceiling is generous, honest, never a target).
- **Coexisting lanes / queue screens (register §7 + the adjudication,
  carried)**: exp-045 (H009) IN FLIGHT on the heavy slot (read-only
  process-table check at this lane's open: PID 55101, ALIVE ~362
  CPU-min, results directory EMPTY) — NEVER touched, never relaunched,
  never screened against as if free. **λ181/unit 197 (W13-B
  VALUE-LADDER-4B) fires CONCURRENTLY — its files (whatever directory
  its session occupies) are NEVER opened, read, touched, or staged by
  this lane; its status is checked at the ledger tail + git log + the
  working-tree status ONLY; its ledger consumption is reconciled by
  the race-guard below (§9).** The untracked `verify-output.txt` at
  repo root is NEVER staged. `probe_pair87.py` /
  `l78-fg-p1-verify.py` / `l78-fg-p1-verify2.py` are NEVER imported
  (asserted at run end).

## 0. The record read FIRST-HAND (done before this skeleton)

1. The wave-13 register §3 W13-A IN FULL (all five elements: the
   object VERBATIM; the bars VERBATIM both-way; the falsifiers +
   controls incl. the machine-wrapper requirement; the L0 pins; the
   ≤ 10 CPU-min cost ceiling) + the register table row l.161 + the
   adjudication layer (ACCEPT; W13-A fires mandatory first) + §2's
   binding disciplines (the λ176 §12 correction governing every
   combo-machinery restatement; the λ170 §11.7 display-column rule;
   the λ172 cost-ledger isolation rule; the λ173 scope rule; the
   λ167 credit rule; the premise-prose standing rule; the stamp
   rule; the scan-grade discipline).
2. λ176's record IN FULL: report §10 (the registered results layer)
   + §11 (the lane close) + **§12 (the DATED CORRECTION — GOVERNS
   every restatement in this lane)**; the machine records
   `results-l176.json` (sha256 34ed78f1293d3788c1d2c2bc5372c5a596b
   31586f16330bfb31ebe32be63c8a5, the maps_switch fields), the
   executor `l176_trained_anatomy.py` (sha256 ab0673d6943882bc86ea
   01ae00ca081048481c4e454b29f1286d7e1923f06158), `l176-pilot.json`,
   `l176-det.json`, `l176-combo-verify.py`/`.json`.
3. λ176 §12.1's verified enumeration re-derived FIRST-HAND from the
   frozen record this session (read-only, before this skeleton): the
   16 isolation pairs — pwl3-a1-s1 [2,6],[6,7]; xor4-a0-s1
   [13,14],[15,16],[16,20]; xor4-a1-s1 [12,13]; fold-a1-s0
   [1,10],[2,11],[9,10]; fold-a1-s2 [13,14]; bump-a0-s2
   [6,7],[9,10],[10,17],[11,18]; bump-a1-s2 [3,5],[5,6] — with 39
   constant-negative dmap sides = 7 pairs × 3 units + 9 pairs × 2
   units (0 constant-positive), and the 9-dead + 7-piece-local join
   (the 7: pwl3-a1-s1 [2,6], xor4-a0-s1 [13,14],[15,16],[16,20],
   fold-a1-s0 [1,10],[2,11], fold-a1-s2 [13,14]) — ALL reproduced
   from the record's own fields (planning read; the FROZEN formal
   pre-check is §5's F1/F2, implemented post-skeleton and run BEFORE
   any new arithmetic).
4. The frozen substrates at source: `census.py` (exp-024; the
   registered teachers/seeds/train rule, rationalized_net,
   dead_units, fix_output_bias — w3 read from net.layers[2][0][0][k],
   the row the e2b dead_units loop itself indexes) +
   `tropics.py` masked_forms_direct + the λ173 executor (pinned
   sha 279849a6…, the machinery substrate: walk_cells_173,
   glue_cells_173, pieces_of_cells, piece_of_derived, _edges_of,
   fit_terms, cohort_tags, the F1 control targets).
5. The ledger tail FIRST-HAND: **NEXT FREE: λ180/unit 196** (set by
   λ179's amendment, adjudicated ba05de1). This lane consumes
   **λ180/196 only** at close → NEXT FREE: **λ181/unit 197**
   (181+16=197 ✓) — **HELD by the concurrently-firing W13-B lane**
   (race-guard §9).

## 1. THE OBJECT (register §3 W13-A item 1, VERBATIM binding)

> re-run λ176's registered pipeline unchanged except: per-pair l2
> near-segment bits recorded, per-net w3 recorded (from the frozen
> exp-024 substrate), direct exact evaluation of
> Σ_{k∈dmap} w3[k]·W2[k][i] AND the active-restricted sum on every
> combo pair.

**The three record additions (the ONLY changes to the registered
pipeline — data already computed in-process or readable from the
frozen substrate):**

(i) **per-pair l2 near-segment ACTIVE BITS on both sides** — for
   every one of the 370 equal-term pairs, the layer-2 units'
   near-segment state bits on side A and side B (the executor's own
   l2_state values, currently computed in-process and discarded for
   non-switcher units; the bit convention is the frozen λ176 rule
   verbatim: zero form → None; constant nonzero form → sign(bb);
   live form → the open-ray sign; recorded per unit per side);
(ii) **per-net w3** — the output weights over the layer-2 units as
   exact Fractions (w3[k] = net.layers[2][0][0][k] of the rebuilt
   net; recorded in frame() immediately after the F1 control, at the
   declared point AFTER census.fix_output_bias — which touches only
   the rep's terms, never the net's weights; the rebuild is itself
   byte-anchored by the F1 leg-1 control + the drift gate);
(iii) **per combo pair, the direct exact-Fraction evaluation of BOTH
   Σ_{k∈dmap} w3[k]·W2[k][i] AND Σ_{k∈dmap∩active} w3[k]·W2[k][i]**
   — W2[k][i] = net.layers[1][0][k][i] (the layer-2 unit k's weight
   from the switcher l1 unit i; the same value λ176 recovered as c_k
   in its record-arithmetic co-report), the sums computed as exact
   Fractions in-process, with the per-unit products
   w3[k]·W2[k][i] recorded alongside (the evaluation's audit trail),
   and the dmap∩active membership per pair recorded.

## 2. THE BARS (register §3 W13-A item 2, FROZEN VERBATIM — never
shopped, never re-worded; read both ways)

**BAR-COLUMN-REFUTED** fires iff some pair has the full-dmap sum ≠ 0
(the §10.4 universal is outright false — a new datum);
**BAR-COLUMN-SPLIT** fires iff the combo class decomposes
measured-exact into isolation pairs (dmap bit-0 both sides — floor
16 verified) vs cancellation pairs (dmap active + the
active-restricted sum = 0) with the 25/33 relabeling corrected (F2
self-check: the 9-dead + 7-piece-local join among the 16 reproduced
exactly). Both registrable; a graded middle (mixed-activity pairs
that are neither isolation nor active-restricted-cancellation —
e.g. full-dmap sum = 0 carried by inactive units, or equal terms
with neither class closing the account) is reported as the measured
taxonomy, never shopped.

**Exact reads (the λ170 §11.7 display-column rule: boolean claims
never from ≈ displays; every leg an exact-integer/Fraction
comparison):**
- BAR-COLUMN-REFUTED fires iff **∃ a combo pair with Σ_full ≠ 0**
  (an exact-Fraction inequality; any single pair suffices — the bar
  reads over all 58, isolation pairs included, per the register's
  verified-internal-consistency ruling).
- BAR-COLUMN-SPLIT fires iff **n_isolation + n_cancellation = 58
  (n_mixed = 0)** AND **F2 reproduces exactly** (the 9-dead +
  7-piece-local join among the 16, the 7 exactly the §12.1
  enumerated set).

## 3. BINDING RIDERS (frozen in the register; binding on this lane)

(a) **The isolation-pair interpretive rider (the register's
    correction-of-record #2, ruled correct and kept at adjudication)**:
    a Σ_full ≠ 0 on an ISOLATION pair refutes the withdrawn §10.4
    universal SENTENCE only, never the cancellation mechanism —
    classify per the L0-frozen membership test (mixed-activity pairs
    counted, never collapsed).
(b) **F1 KILL-BAR**: re-derive the 16 isolation pairs'
    constant-negative forms from the frozen λ176 record
    BYTE-CONSISTENT before any new arithmetic (divergence = KILL —
    the record's maps_switch fields; spec §5).
(c) **F2 self-check**: reproduce the 9-dead + 7-piece-local join
    among the 16 exactly (the 7 exactly the §12.1 enumerated set;
    spec §5).
(d) **MACHINE WRAPPER VERDICT REQUIRED** (the l178-wrapper.json
    pattern — snapshot → re-run → byte-compare timing-class-only →
    restore byte-exact + sha; the λ176 prose-only-wrapper gap never
    repeats; spec §6).
(e) **The λ176 §12 correction governs every restatement in this
    lane's layers**: the "all 58 … Σ = 0 exactly" universal is
    WITHDRAWN AS STATED (vacuous on 16/58, unverified on 42/58); no
    layer of this report restates the zero-column identity as
    established; THIS probe is its consummation.

## 4. THE L0 OPERATIONALIZATION (frozen HERE, BEFORE any
classification — the register's L0-pin duty; every rule declared,
never shopped)

### 4.1 The unchanged pipeline + its control

The registered pipeline is re-run by an executor that is a BYTE-COPY
of the pinned λ176 executor (sha-asserted at load) with ONLY the
three record additions of §1 marked in-source; the AST-diff vs the
pinned original is recorded (the λ178 machinery idiom). The
pipeline's own controls run unchanged inside it: the F1
substrate-rebuild control BOTH legs (leg 1: the rebuilt frozen
columns byte-match results-run3.json's `trained` record + the drift
gate ≤ 1/16; leg 2: the re-derived pair census byte-matches
results-l173.json's 370 records on cells/wall/piece/term per net in
the λ173 record order), the λ173 conversion quarantine (floats ONLY
in the quarantined census train_mlp + rationalize + drift step +
timing records — the λ173/λ176 convention carried verbatim), the
wall-inventory asserts, the census cross-checks, the never-import
asserts.

**THE UNCHANGED-PIPELINE CONTROL (this lane's own, decisive)**:
after the run, each net's record and the aggregates are stripped of
this lane's added keys (per-net w3; per-pair l2 active bits + combo
sums; the combo-taxonomy block) and of the timing class (times,
drift_f, drift_frozen — the λ176 strip_timing convention), and
BYTE-COMPARED against the registered results-l176.json record.
**ANY divergence = KILL** (the whole probe void, recorded per net,
never patched): the additions are provably record-only, and every
λ176 measured fact (the 0/58/312 taxonomy, the 58/58 l1-switcher
structure, the maps_switch fields, the dmap enumerations) carries
into this lane's record by machine evidence, never by trust.

### 4.2 The activity gate (declared)

The dmap∩active gate is the frozen λ176 term convention's own gate:
a dmap unit k is ACTIVE iff its l2 near-segment state bit == 1 on
BOTH sides (the dmap construction excludes Δ_state, so the bits are
equal across sides — ASSERTED per pair per unit; bit None, the
zero-form convention, and bit 0 are both inactive). Σ_active := Σ
over exactly those units. The bit-1 rows are exactly the rows the
frozen subset_cells term convention sums; this is the register's
"active-restricted convention's activity gate declared" pin,
discharged here.

### 4.3 The class-membership test (frozen BEFORE any classification;
mixed-activity pairs counted, never collapsed — the λ176 F3
precedence precedent)

Per combo pair (all 58; each asserted to have exactly ONE switcher,
a layer-1 unit l1:i, and nonempty dmap — the λ176 measured
structure, re-asserted):
- **ISOLATION** iff NO dmap unit is active (every dmap unit bit-0 or
  None on both sides) — the equal terms are automatic with respect
  to the dmap units (isolation-by-inactivity, λ176 §12's named third
  mechanism; the 16 enumerated pairs are the verified floor and
  MUST classify here — a divergence is recorded, never patched).
- **CANCELLATION** iff ≥ 1 dmap unit active AND Σ_active == 0 — the
  zero output column holds on the piece's active set exactly as
  restricted (the §10.4 mechanism, now directly measured).
- **MIXED** iff ≥ 1 dmap unit active AND Σ_active ≠ 0 — the
  graded-middle class: the active-restricted account does not close
  (whether Σ_full ≠ 0 or the inactive units carry the cancellation);
  counted and reported, never collapsed, never shopped.

Σ_full := Σ_{k∈dmap} w3[k]·W2[k][i] is computed and recorded on
EVERY combo pair regardless of class (the REFUTED bar reads over
all 58).

### 4.4 The 25/33 relabeling arithmetic (pre-declared, the register's
L0 pin)

Under the corrected mechanism labels, the λ176 census-dead split
relabels as: **25 dead switchers = 9 isolation + 16 cancellation (+ 0
mixed expected under SPLIT); 33 piece-local switchers = 7 isolation +
26 cancellation (+ 0 mixed expected under SPLIT)**. The dead/piece-
local classification of a switcher is the e2b census convention
(switcher ("l1", i) ∈ the net's dead_units list — the frozen
record's f1_control.dead_units, byte-verified by the pipeline's own
F1 leg 1). The measured cross-tab (mechanism class × dead/piece-
local) is delivered either way; the SPLIT bar's relabeling clause
reads on the F2 join (the 9 + 7 among the 16) reproduced exactly.

### 4.5 The exception policy (the λ173 §3.3 convention, carried)

Any structural defect (a combo pair without exactly one l1 switcher;
a dmap-unit bit mismatch across sides; a divergence in the F1/F2
pre-checks or the unchanged-pipeline control) is a KILL-class or
recorded-exception event per its spec — recorded with the witness,
never silently skipped, never patched. There is NO
witness-ambiguity class addition here: the near-ray degeneracy
exception is inherited unchanged from the copied pipeline (it fired
0 times in λ176; if it fires here the pair is recorded as in λ176 and
the bars read over the full 58 combo pairs with the exception
reported).

## 5. THE FALSIFIERS (register §3 W13-A item 3, VERBATIM carried +
operationalized)

- **F1 self-check (KILL-BAR; runs FIRST, before any new arithmetic)**:
  re-derive the 16 isolation pairs' constant-negative forms from the
  FROZEN λ176 record (results-l176.json maps_switch fields) and
  check BYTE-CONSISTENT against λ176 §12.1's enumeration, frozen
  HERE: the 16 (tag, cells) pairs as enumerated in §0 item 3; every
  dmap unit of every one of the 16 constant-negative on exactly one
  side (r = (0,0), bb < 0 — parsed exact Fractions) and 0
  constant-positive sides anywhere among them; the per-pair dmap
  counts matching (3 units on the 7 enumerated 3-pairs, 2 on the 9
  2-pairs — 39 sides = 7×3 + 9×2). **DIVERGENCE = KILL** (exit
  before any rebuild; the probe void, recorded).
- **F2 self-check (within F1's pre-check stage)**: from the frozen
  record, the 16 pairs' switchers join against the nets'
  f1_control.dead_units: exactly 9 census-dead and 7 piece-local,
  the 7 EXACTLY the §12.1 enumerated set (§0 item 3). Divergence =
  KILL.
- **F1 substrate-rebuild control** (the λ176 F1, both legs) — carried
  unchanged inside the copied pipeline; divergence KILL.
- **The unchanged-pipeline control** (§4.1) — this lane's own;
  divergence KILL.
- **F2 floats**: floats ONLY in the quarantined conversion step +
  timing records (the λ173/λ176 conversion quarantine carried
  verbatim); every decision path and every recorded sum exact
  Fractions, stringified.
- **F3-class discipline**: the membership test of §4.3 frozen at
  THIS commit, BEFORE any classification; never shopped;
  mixed-activity pairs counted and reported, never silently
  collapsed.
- **The λ173 conversion quarantine carried verbatim.**

## 6. THE MACHINE WRAPPER VERDICT (required; the l178-wrapper.json
pattern — the λ176 §12.4(a) defect never repeats)

At close: **snapshot** results-l180.json (copy + sha256 recorded) →
**re-run** the FULL registered 24-net stage into a separate output
path (a fresh nice-19 process) → **byte-compare** the two records
with the timing class stripped (times, drift_f, drift_frozen) →
**restore/verify** the registered record byte-exact (sha256
re-verified; the re-run file's sha recorded, then removed) → the
machine verdict written to **l180-wrapper.json** with: the snapshot
sha, the diff census (all diffs timing-class, zero non-timing —
the leaf-diff count), the unchanged-pipeline control re-verified,
the registered-record sha after restore, and the wrapper's own cost
recorded (post-registration verification compute, outside the
registered ceiling, recorded never silent). The λ172 cost-ledger
isolation rule holds BY CONSTRUCTION (NO persistent cost ledger is
read anywhere in this pipeline — the λ176 §4 structural isolation
carried). A prose-only wrapper verdict is a defect: the verdict
MUST be a machine record.

## 7. COST (pre-registered, honest; ≤ 10 CPU-min ceiling, nice 19)

- The registered re-run: the frozen conversion precedent (173.5 s
  quarantined conversion over 24 nets) + the λ176 measured
  non-conversion overhead (≈ 14.4 s cohort) + the additions (O(ms)
  per pair: bit recording + ≤ 3 Fraction products per combo pair)
  → projected ≈ 190–200 CPU-s.
- The F1/F2 pre-check: read-only over the frozen record, seconds.
- Smoke (1 net, bring-up): ≈ 10–15 CPU-s.
- **Det stage: SKIPPED, DECLARED** — subsumed by the wrapper's full
  24-net re-run byte-compare (strictly stronger than the 2-net det
  idiom; recorded as a declared descope, never silent).
- **Pilot stage: SKIPPED, DECLARED** — the F2-style guard arithmetic
  is carried by the frozen precedent + the smoke-measured overhead
  (the projection above; the λ176 pilot's 236.9 s < 540 s gate
  arithmetic is the same conversion-dominated shape with the
  additions strictly additive at ms scale); no cohort selection
  freedom exists (the same frozen 24 tags).
- The wrapper re-run: ≈ 190–200 CPU-s (post-registration
  verification compute, honestly named).
- **Projected lane total ≈ 6.5–7.5 CPU-min < the 10 CPU-min
  ceiling.** Cost measured (wall + process CPU via
  resource.getrusage) and recorded per stage in l180-cost.json;
  the ceiling governs, never the projection.

## 8. NOVELTY + THE MANDATORY FIRST-HAND READS (the register's
scan-grade binding items; this lane's own pass, run POST-skeleton)

- **Control probe FIRST** (websearch is flaky this session: if the
  control fails, the failure is RECORDED, never silenced; retries
  with different queries; the pass falls back to the arXiv export
  API over HTTPS — the plain-HTTP route returns EMPTY, the known
  precedent).
- **MANDATORY FIRST-HAND READ: arXiv 2608.06766 ("Hidden Gauge
  Controls Feature Specialization in ReLU Networks")** — full-text
  if reachable, else the abstract + listing page; the novelty layer
  records what it ACTUALLY claims and the delta (the register
  flagged the cancellation vocabulary — "every other neuron's
  contribution vanishes" via gauge scaling; the declared delta:
  their object is feature-specialization GAUGE dynamics at training,
  this lane's object is the measured per-pair zero output-column
  identity with ACTIVITY GATES on a frozen trained cohort at exact
  Fractions with kill-bars; disjointness verified FIRST-HAND, never
  assumed from the register's scan).
- **Genre notes (first-hand at the abstract level): 2607.21651**
  ("Shallower ReLU Network Representations via Exact Linear
  Algebra" — exact cancellations in finite linear systems over ℚ)
  **+ 2511.05628** ("Unveiling the Training Dynamics of ReLU
  Networks through a Linear Lens" — the input-dependent effective
  weight matrix W_eff(x)); both recorded as genre neighbours with
  the declared deltas (neither is a measured trained-cohort census
  with bit-gate recording).
- 2–3 targeted queries on this lane's axis (zero-column/output-
  cancellation identities in ReLU combination machinery; activity-
  gated effective-weight sums on trained cohorts), < 6 months
  where possible. **Scan-grade only, never load-bearing, never
  exhaustive.**
- The standing engaged set carried, not re-flagged: 2611.21599,
  2610.31931, 2605.04946/2605.06300, 2605.18319, 2611.07233.

## 9. THE LEDGER + STATE HANDLING (frozen; the race-guard)

At close: re-read the ledger tail FIRST-HAND. The tail at this
skeleton shows **NEXT FREE: λ180/unit 196** (λ179's amendment
fdca381 + the adjudication ba05de1). This lane consumes
**λ180/196 only** → NEXT FREE: **λ181/unit 197** (181+16=197 ✓) —
**which is HELD by the concurrently-firing W13-B lane** (fired by
the same adjudication). **BEFORE EVERY COMMIT this lane re-reads
the CRITIC-PROTOCOL tail and reconciles:**
- if the tail still stands at λ180/196 at this lane's close: this
  lane's ONE dated amendment consumes λ180/196 and advances NEXT
  FREE to λ181/197, noting the in-flight W13-B holder first-hand
  (its status read at git log + the working tree ONLY, its files
  never opened);
- if W13-B's amendment has ALREADY landed (consuming λ181/197 and
  advancing the marker past it): this lane's amendment consumes
  λ180/196 IN PLACE (the λ177 held-label idiom — single
  consumption, the marker NOT moved again; appends only, never a
  retro-edit, never a double-consume);
- any observed discrepancy is recorded as a NEW dated note, never a
  retro-edit of any earlier amendment.
STATE.md: a dated tail entry at close with this lane's own labels
(λ180/unit 196); commit messages carry the result claims; everything
pushed; targeted git adds ONLY (never `git add -A`); on
.git/index.lock wait + retry.

## 10. PRE-ANALYSIS (honest, recorded BEFORE any run; documentary
reading of the frozen machinery only; the bars still read VERBATIM
BOTH WAYS after measuring — the λ163/λ173 discipline)

1. **What is already determined by the frozen record**: the 16
   enumerated pairs classify ISOLATION by construction (their dmap
   units are constant-negative on one side → bit 0 that side → equal
   bits both sides by the dmap construction → bit 0 both sides);
   Σ_active = 0 on them vacuously (empty active set). On these
   pairs Σ_full is UNCONSTRAINED by the record (the inactive
   units' w3·W2 products were never evaluated — w3 absent, W2 read
   only through the c_k recovery) — a nonzero Σ_full here is
   possible and is exactly the register's REFUTED-clause
   coherence (rider (a) governs its reading).
2. **The open content (the decisive axis, never predicted)**: the
   42 remaining pairs' dmap activity bits are genuinely unrecorded —
   how many of their dmap units are bit-1 (active) is UNMEASURED;
   the cancellation-vs-mixed split of the 42 is the probe's
   decisive content. The λ176 value-level columns bound nothing
   here (w3 n_distinct_values 18–20 of 19–20 excludes exact value
   coincidences, not weighted-sum cancellations).
3. **Both ways, never a prediction**: a clean SPLIT (42
   cancellation, 0 mixed) would measure the §10.4 mechanism as
   holding exactly where it is load-bearing and consummate the
   correction; a MIXED class would be a NEW datum (the term
   equality on those pairs is carried by something other than the
   active-restricted zero column — inactive-unit cancellation
   inside Σ_full, or a mechanism outside the dmap account); a
   REFUTED firing (any Σ_full ≠ 0) would upgrade "vacuous/
   unverified" to "false as stated" — itself the declared new
   datum. Every outcome is registrable; none is shopped for.

## 11. SCOPE RIDERS (BINDING on every restatement in this lane)

This outcome is its OWN cohort-scoped datum: the corrected a0+a1
24-net trained cohort, the λ173/λ176 conventions verbatim. **NEVER
an F-1 scope claim** (the λ173 scope rule); the λ167 CREDIT RULE +
F-1's MF bindings + the FULL credit list carried on every
gluing-line restatement; the λ165-class reading never restated as a
corpus claim; the mixed-convention axis (5-int → 7-quarter → 9-int
→ 11-int) restated as such wherever the λ178 line is touched. ALL
RESULTS PROVISIONAL §28 — the orchestrator adjudicates from the
machine records.

## 12. THE PLAN

- **L0 (seconds)**: the pins — the λ176 executor sha-asserted at
  load (byte-copy + marked additions; AST-diff recorded); the λ173
  module + census.py pins via the copied pipeline's own asserts; the
  F1/F2 frozen expectations (the 16 + the 7 enumerations + the
  39-side split) transcribed in-source from §0 item 3; the
  membership test + activity gate + relabeling arithmetic frozen at
  THIS commit.
- **L1 (seconds, before any new arithmetic)**: the F1/F2 pre-check
  over the frozen record → l180-f1f2-precheck.json (KILL on
  divergence).
- **L2 (minutes)**: smoke (1 net; bring-up fixes recorded, never
  silent) → THE REGISTERED RUN (the full 24-net cohort, the copied
  pipeline + the three additions) → results-l180.json (atomic) with
  the unchanged-pipeline control enforced per net.
- **L3 (seconds)**: the combo taxonomy aggregate + the bars read
  VERBATIM both ways + the cross-tabs + the 25/33 relabeled table.
- **L4 (minutes, post-registration verification)**: the machine
  wrapper (§6) → l180-wrapper.json; l180-cost.json.
- **L5 (seconds)**: the dated results layer (this report) + the
  novelty layer (§8) + the STATE tail + the ONE ledger amendment
  (§9's race-guard protocol).

*Register status: this skeleton is the write-first freeze. The scan
pass (§8) + the results layers land as DATED layers after this
commit. ALL PROVISIONAL §28 — the orchestrator adjudicates from the
machine records.*

---

## 13. DATED SCAN LAYER (2026-11-22, 04:44:04 CET — STAMPED FROM THE
CLOCK: `date` read at compose time, output "Sun Nov 22 04:44:04 CET
2026" copied verbatim; the timestamp-erratum binding rule)

§8 discharged POST-skeleton, this session. **Control probe FIRST:
LIVE** (the websearch route answered; no fallback to the arXiv export
API was needed; no failure silenced). Then the targeted queries on
this lane's axis (zero-column / output-cancellation identities in
ReLU combination machinery; activity-gated effective-weight sums on
trained cohorts), the register's flags re-checked.

**THE MANDATORY FIRST-HAND READ: arXiv 2608.06766 ("Hidden Gauge
Controls Feature Specialization in ReLU Networks") — READ FIRST-HAND
IN FULL (HTML v2).** What it actually claims: a gauge-scaling
parameterization under gradient-flow training drives feature
specialization; the phrase the register flagged — "every other
neuron's contribution vanishes" — is there the *coefficient decay*
q_j → 0 of REDUNDANT neurons during training dynamics. **Declared
delta: DISJOINT OBJECT, vocabulary-only overlap** — their object is
training-dynamics gauge scaling toward feature specialization;
this lane's object is the measured per-pair exact-Fraction output-
column sums with ACTIVITY GATES on a frozen trained cohort under
kill-bars. No subsuming anticipation.

**Genre notes, read first-hand at the abstract level (both recorded
as neighbours, deltas declared):**
- **2607.21651** ("Shallower ReLU Network Representations via Exact
  Linear Algebra"): exact-ℚ construction/search on the depth axis —
  exact-arithmetic genre neighbour; NOT a measured trained-cohort
  census with bit-gate recording.
- **2511.05628** ("Unveiling the Training Dynamics of ReLU Networks
  through a Linear Lens"): input-dependent effective weight matrix
  W_eff(x) in training dynamics — effective-weight genre neighbour;
  same delta (no frozen-cohort cancellation census, no activity
  gates, no kill-bars).

Verdict: **SCOPED-NOVEL at measurement level; no subsuming
anticipation found; scan-grade only — no scan treated as
exhaustive.** The standing engaged set (2611.21599, 2610.31931,
2605.04946/2605.06300, 2605.18319, 2611.07233) carried, not
re-flagged.

## 14. DATED RESULTS LAYER (2026-11-22, 04:44:04 CET — same
clock-read stamp)

Every number below re-derived FIRST-HAND from
results-l180.json / l180-f1f2-precheck.json / l180-wrapper.json /
l180-cost.json BEFORE landing (the λ175 drafting-corrections
discipline; none needed this time — the composed text was written
FROM the re-derived numbers).

### 14.0 The run + the controls

THE REGISTERED RUN LANDED (results-l180.json, atomic; sha256[:16]
891f4bb9d3d89d18): 24/24 nets OK, 0 exceptions, kill null,
enum_guard_total 0; n_pairs_measured 370, n_dup 0, n_combo 58,
n_residual 312, n_witness_ambiguous 0, n_dual 0 — the λ176 census
reproduced exactly. **UNCHANGED-PIPELINE CONTROL CLEAN BOTH LEVELS**:
per-net f1_control `clean: true` on 24/24, top-level
`top_level_unchanged_control` "CLEAN" (the additions stripped +
timing-stripped, byte-compared vs the frozen registered
results-l176.json; the λ176 pipeline's own F1 both legs ran clean
inside the copied executor).

### 14.1 THE MEASURED HEADLINE

**mechanism_counts: ISOLATION 58 / CANCELLATION 0 / MIXED 0.**
The entire combo class is isolation-by-inactivity: on ALL 58 combo
pairs, ALL 132 dmap units (2 units on the 42 two-unit pairs, 3 on
the 16 three-unit pairs, 42·2+16·3 = 132 ✓) measured bit-0 on BOTH
sides — `n_dmap_active` = 0 on 58/58. NO layer-2 unit is active on
either side at ANY combo pair site. **Σ_active = 0 on all 58
VACUOUSLY (empty active set) — the §10.4 cancellation mechanism is
measured EMPTY on this cohort, never refuted** (rider (a)).

### 14.2 BAR-COLUMN-REFUTED — READ BOTH WAYS

**FIRES.** Frozen clause: "fires iff some pair has the full-dmap sum
≠ 0". Exact read: ∃ a combo pair with Σ_full ≠ 0 (the bar reads
over all 58, isolation pairs included, per the register's
verified-internal-consistency ruling). **Measured:
isolation_sum_split {sum_full_zero 0, sum_full_nonzero 58} — Σ_full
≠ 0 on ALL 58 pairs**; e.g. pwl3-a1-s1 cells (1,5)/(2,6)/(3,7) all
−888469/8192; pwl3-a0-s2 cells (5,6) −44905/32768; bump-a0-s1 cells
(10,17) 13909/65536; cohort extremes −888469/8192 .. 160747/16384
(all exact Fractions, λ176 convention; every value in the record).
Rider (a) GOVERNS the reading: the Σ_full ≠ 0 values sit on
ISOLATION pairs, so what is refuted is the **withdrawn §10.4
universal SENTENCE only** ("all 58 … Σ = 0 exactly") — the
cancellation MECHANISM is not refuted; it is measured EMPTY
cohort-wide. Rider (e) is thereby consummated: the λ176 §12.3
"unverified on 42/58" resolves to **0/58 cancellation — the
zero-column identity is VACUOUS on the whole cohort, not just on
the enumerated 16**; no layer restates it as established.

### 14.3 BAR-COLUMN-SPLIT — READ BOTH WAYS

**FIRES.** Frozen clause: "fires iff the combo class decomposes
measured-exact into isolation pairs … vs cancellation pairs … with
the 25/33 relabeling corrected (F2 self-check: the 9-dead +
7-piece-local join among the 16 reproduced exactly)". Exact read:
n_isolation + n_cancellation = 58 (n_mixed = 0) AND F2 reproduces
exactly. **Measured: 58 + 0 = 58, n_mixed = 0 ✓; F2 reproduced
exactly in-run** (f2_join_in_run: dead_among_16 = 9,
piece_local_among_16 = 7, piece_local_set_matches = true — the 7
exactly the §12.1 enumerated set, re-verified at the precheck
record first-hand) **and the 16-pair floor held** (the 16 enumerated
pairs all classify ISOLATION, iso16_floor_holds = true). **THE
HONEST NOTE, never shopped: the decomposition is ALL-ISOLATION —
the cancellation class measured EMPTY (0 pairs), and the
pre-declared §4.4 relabeling arithmetic (25 = 9+16, 33 = 7+26
under SPLIT) is FALSIFIED IN ITS CANCELLATION HALF by
measurement**: the measured cross-tab is dead {isolation 25,
cancellation 0, mixed 0} / piece_local {isolation 33, cancellation 0,
mixed 0}. The dead/piece-local census label (the e2b convention)
is measured INDEPENDENT of the activity gate — all 58 pairs are
isolation-by-inactivity, whatever their census deadness. The bar's
relabeling clause reads on the F2 join (the 9 + 7 among the 16),
which reproduced exactly; the §4.4 full-cohort arithmetic was
pre-declared EXPECTATION, not a bar clause — measurement governs,
the expectation's cancellation half is recorded FALSE.

### 14.4 F1 / F2 OUTCOMES (the kill-bars)

**F1 PASS** (l180-f1f2-precheck.json, re-run in-run clean): the 16
enumerated pairs' constant-negative forms re-derived from the frozen
λ176 record BYTE-CONSISTENT — 39 const-negative sides = 7 pairs × 3
units + 9 pairs × 2 units ✓, 0 const-positive sides, f1_byte_
consistent = true, problems []. **F2 PASS**: the 9-dead +
7-piece-local join among the 16 reproduced exactly, the 7 the
§12.1 set (lists in the precheck record, re-read first-hand at
this compose).

### 14.5 The W2/w3 indexing cross-check (recorded honestly)

A POST-RUN first-hand spot-check of the executor's w3·W2 products
against the λ176 record's own maps-derived c_k initially reported
64/132 "mismatches" — that check was SIGN-NAIVE (it compared
form_B − form_A against +W2[k][i]·M without fixing the switcher
bit orientation per side). **Sign-corrected, the check passes
132/132**: form_{bit=1 side} − form_{bit=0 side} = +W2[k][i]·M
exactly, per unit, from the record's own c_k. The executor's
products are CORRECT; the initial 64 were the CHECK's orientation
error, not a defect in the registered run. Recorded never silent
(the λ175 drafting-corrections idiom).

### 14.6 THE MACHINE WRAPPER VERDICT (rider (d) — the λ176
prose-only gap never repeats)

**l180-wrapper.json: wrapper_VERDICT "PASS"** — snapshot sha256
891f4bb9d3d89d18e160f98a128d254710c3012a24aeac96c3f91961fc555f58
→ a fresh nice-19 subprocess re-ran the FULL registered 24-net
stage into results-l180-wrapper-rerun.json (a separate path; the
registered record NEVER overwritten) → leaf-diff census **172
diffs, ALL timing-class (times/drift records), 0 non-timing** →
the registered record re-hashed **byte-unchanged**
(registered_sha256_after_rerun == snapshot_sha256; the sha equality
IS the restore verification) → rerun kill null, rerun
unchanged-pipeline control CLEAN, cost ledger structurally isolated
(NO persistent ledger exists in this pipeline — the λ176 §4
structural isolation; the λ172 stale-ledger artifact class
structurally cannot arise). The re-run file was removed after the
compare.

### 14.7 COST (honest, all-in, including the defect charge)

From l180-cost.json + the wrapper record: precheck ≈ 0.2 CPU-s;
smoke (2 nets) ≈ 1.3 CPU-s; **THE DEFECT RUN ≈ 190 CPU-s, charged
honestly** (the first registered-run invocation crashed on the
`out["enum_guard_total"]` read's key ordering BEFORE writing
results — the crash left the cost ledger's first `run:start` entry
with no `run:done`, which IS the honest charge marker; root cause
fixed, marked "BRING-UP FIX 1" in-source, FULL cohort re-run after
the fix); the registered run 195.08 CPU-s (wall 195.27 s); the
wrapper re-run 191.44 CPU-s (wall 191.61 s). **All-in ≈ 578 CPU-s ≈
9.63 CPU-min of the ≤ 10 CPU-min ceiling** (nice 19, single process
per stage). Read the other honest way: the wrapper leg is
post-registration verification compute (declared §6/§7) →
registered-side ≈ 387 CPU-s ≈ 6.44 CPU-min, inside the skeleton's
6.5–7.5 projection; the all-in figure including the defect charge
is the one reported against the ceiling. The det + pilot stages
were SKIPPED, DECLARED (§7 — subsumed by the wrapper's full re-run;
the projection carried by the frozen conversion precedent).

### 14.8 The graded middle

n/a — a bar fired (both fired); the graded-middle classes
(mixed-activity; Σ_full = 0 carried by inactive units) measured
ZERO pairs.

## 15. LANE-CLOSE RECORD

Hygiene honored: exp-045 (H009 skeleton-timing, PID 55101) NEVER
touched, never relaunched, never screened against as if free; the
concurrent W13-B lane's files (audits/lambda181-value-ladder4b/)
NEVER opened, its status read at git log + the ledger tail only;
probe_pair87.py + l78-fg-p1-verify.py + l78-fg-p1-verify2.py NEVER
imported; the untracked verify-output.txt NEVER staged; targeted
git adds only; push after every commit. Scope riders (§11) BIND on
every restatement above: cohort-scoped datum, never an F-1 scope
claim; the λ167 credit rule + F-1 MF bindings carried. **ALL
PROVISIONAL §28 — the bar reads, the taxonomy, the relabel
cross-tab, the wrapper verdict, and every number above await the
orchestrator's first-hand two-hands adjudication against
results-l180.json, l180-f1f2-precheck.json, l180-wrapper.json,
l180-cost.json and this §13/§14.**

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~04:4x CET — λ180 CLOSED)

**ADJUDICATED ACCEPT — BOTH BARS FIRE (they are compatible by the
frozen design: REFUTED reads on the sentence; SPLIT measures the
decomposition); the combo class is 58/58 ISOLATION-BY-INACTIVITY; the
cancellation mechanism is measured EMPTY cohort-wide.**

### First-hand verification (independent of the lane)

- **The Σ_full arithmetic verified END-TO-END from the record's own
  fields** on the extreme pair (pwl3-a1-s1 cells [1,5]): the
  componentwise extraction W2[k][i] = −(form^B − form^A)/M agreed
  across all three components for both dmap units (l2:0 → −1333/256,
  l2:1 → −435/64), and the contraction with the recorded w3 gives
  Σ_full = **−888469/8192 exactly — matching the recorded value**.
  The c_k == W2[k][i] identification and the sum both check.
- **The taxonomy**: 58 isolation / 0 cancellation / 0 mixed
  (mechanism_counts; all 132 dmap units bit-0 both sides at every
  pair site; Σ_active = 0 vacuously on 58/58); BAR-COLUMN-REFUTED
  (Σ_full ≠ 0 on 58/58) and BAR-COLUMN-SPLIT (58 + 0 = 58, n_mixed 0)
  both fire with the F2 join reproduced exactly (the 9-dead +
  7-piece-local among the 16, the §12.1 set) and the iso16 floor
  holding.
- **The unchanged-pipeline control CLEAN both levels** (per-net 24/24
  + top-level vs the frozen results-l176.json; kill null; enum_guard
  0) — λ176's taxonomy counts 0/58/312, bars, ghost-wall mechanism,
  and provenance separation all reproduce.
- **The wrapper PASS verified**: snapshot sha 891f4bb9… ==
  registered-after-rerun sha (the registered record byte-unchanged);
  172 leaf diffs ALL timing-class, 0 non-timing — the λ176 §12.4(a)
  prose-only-wrapper gap is closed by a machine record.
- **Cost honest**: ≈ 578 CPU-s ≈ 9.63 of the ≤ 10 ceiling incl. the
  ~190-s defect-run charge (crashed pre-results, fixed, re-run,
  charged in l180-cost.json); the wrapper leg separately recordable
  as verification compute.

### The adjudicated governing statement (supersedes §12.3's "≤ 42
### unverified"; never a retro-edit of any frozen layer)

**The combo class is 100% isolation-by-inactivity.** No layer-2 unit
is active on either side at ANY of the 58 pair sites; the equal-term
phenomenon is carried entirely by activity exclusion; the withdrawn
§10.4 zero-column universal is measured FALSE as stated (Σ_full ≠ 0
on 58/58, e.g. −888469/8192) AND irrelevant to the mechanism. The
§12 correction's floor (≥ 16 isolation) was right; its expectation of
a cancellation residue was WRONG — measured 0. The falsified §4.4
expectation (25 = 9+16 dead, 33 = 7+26 piece-local) is an honest
negative with its own datum: **the e2b census-deadness label is
independent of the activity gate** (all 25 dead-switcher AND all 33
piece-local pairs are isolation). The 2608.06766 read accepted
(scan-grade: a disjoint training-dynamics object, vocabulary-only
overlap).

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator; the
lane's amendment (63ab044: λ180/196 consumed singly → NEXT FREE
λ181/197, held by W13-B) verified first-hand. Lane CLOSED.
