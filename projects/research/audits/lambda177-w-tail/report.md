# λ177 (unit 193) — C-3 W-TAIL (wave-12 register λ174, adjudicated FIRE
# higher-risk #1, pilot-gated; "C-3 W-TAIL fires next as λ177/193 on the
# freed minutes slot" per the λ175 adjudication window): λ170's registered
# open surface — the walk-vs-enumeration ladder's on-box tail W ∈ {13,14,15}

- **Status**: PREREGISTRATION SKELETON — committed + PUSHED FIRST per the
  write-first mandate, BEFORE any implementation of the executor, any
  scan, or any registered run. Bars/falsifiers transcribed VERBATIM from
  the register (never shopped, never re-worded). Nothing below is a
  finding.
- **Fired**: 2026-11-23, by the orchestrator per the wave-12 register
  (λ174 §C-3, disposition: C-3 W-TAIL → QUEUED, "fires next on the first
  freed minutes slot"; the freed slot confirmed at the λ175 adjudication
  window — read first-hand at the STATE tail this session).
- **Lane**: λ177 / unit 193 (unit = λ+16: 177+16=193 ✓, checked first-hand
  against the λ175 amendment 0a8f7cc lineage: NEXT FREE λ176/192, held by
  the IN-FLIGHT concurrent λ176 C-2 TRAINED-ANATOMY lane — this lane
  consumes λ177/193, the unit below its own; single-consumption protocol,
  §Ledger below). Results PROVISIONAL (§28 two-hands) until the
  orchestrator's first-hand adjudication.
- **Mode**: minutes-scale compute lane (≤ 15 CPU-min = 900 CPU-s HARD
  CEILING, all-inclusive the λ166/λ170 convention: scan + control + pilot
  + run + det), nice 19, single process, `__main__`-guarded.
- **Coexisting lanes**: **exp-045** (H009, PID 55101, ALIVE ~324 CPU-min
  at this lane's opening, results directory EMPTY — read-only
  process-table check this session) — NEVER touched, never relaunched,
  never screened against as if free. **The concurrent λ176 TRAINED-ANATOMY
  lane** (skeleton 9c09678 committed; working files untracked; NO λ176
  amendment at this lane's opening) — its files NEVER opened by this
  lane. **λ175 CLOSED** (adjudicated bdcb086) — its files read-only.
  The untracked `verify-output.txt` at repo root is NOT this lane's and
  is NEVER staged.

## 0. The register + predecessor read FIRST-HAND (done before this skeleton)

The wave-12 register §C-3 read IN FULL this session (items 1–6,
`audits/lambda174-wave12-register/report.md` §4 C-3 l.144–151 + the
register table l.186 + the adjudication layer l.262–264), plus the λ174
skeleton's own frozen bars at 7180c9b. The λ170 predecessor report read
IN FULL (incl. §11.7 — the display-column correction, binding on this
lane — and the adjudication layer), and its machinery read at source:
`l170_synth_walls.py` (860 lines: the PINS chain, `synth_net`,
`walls_and_box`, `build_form_synth`, `control_net`, `process_synth_net`,
the F2 tiers, the stage runner) + `bringup_l170.py` (the 400-draw scan)
+ `pin3_l170.py` (the substrate battery). The frozen records re-verified
first-hand at the machine records THIS session (the premise-prose
standing rule, §3.2.8):

- **P1 — THE BAR VALUE**: `results-l170.json` →
  `band_r["12"].median_exact == "4529/4160729"` ✓ (byte-verified this
  session; the W=12 band's measured median, THIS lane's frozen threshold,
  VERBATIM).
- **P2 — THE TAIL COHORT SOURCE**: `l170-bringup.json` →
  `pin_b_hist.onbox_hist == {…, "13": 11, "14": 4, "15": 1}` over the
  pinned 400-draw population ✓ (16 tail nets; the band k-memberships are
  NOT in the frozen record — they are re-derived by the deterministic
  scan at L0, §1.2 P4).
- **P3 — THE COST BASIS (the corrected pre-draft basis, λ174 §3.1)**:
  per-net CPU at the frozen record — W9 3.5–4.1 s / W10 6.6–7.6 /
  W11 14.4–15.5 / W12 30.1–30.4 (≈ 2×/band; ≈ 2.1× band-mean growth)
  ✓; d4 1.03–1.05M (W9) → 12.34–12.48M (W12) ≈ 2.3×/band ✓ ⟹
  projections: W13 ≈ 61 s / W14 ≈ 123 / W15 ≈ 248 per net; the FULL
  16-net tail ≈ 11×61 + 4×123 + 248 ≈ 1,411 CPU-s ≈ 23 CPU-min **>
  the 900-s ceiling** (the pilot-gate + declared subsample are
  LOAD-BEARING, never decorative); the declared subsample
  (2×W13 + 1×W14 + 1×W15) ≈ 493 CPU-s ≈ 8 CPU-min.
- **P4 — THE λ170 LADDER (the comparison bands, frozen)**: band medians
  6769/1026178 (W9) / 3167/1164563 (W10) / 5549/2722866 (W11) /
  4529/4160729 (W12); overall 3053983603/1260060999204; PI/G1 clean
  12/12; density falling 4.69–6.84% → 1.37–1.61%; assembly share
  82.47–86.90% ✓ (all byte-verified at the record this session).
- **P5 — THE LEDGER TAIL**: NEXT FREE λ176/192 (held by the in-flight
  concurrent λ176 lane, per λ175's single-consumption amendment 0a8f7cc)
  — this lane consumes **λ177/193** only; no conflicting amendment at
  this lane's opening (checked first-hand).

## 1. THE OBJECT (register §C-3 item 1, VERBATIM — binding)

**W-TAIL := the walk-vs-enumeration replacement-ratio ladder measured at
the on-box tail W ∈ {13,14,15}**: the 16 tail nets of the λ170 400-draw
population (bring-up hist 13:11 / 14:4 / 15:1 — machine-verified this
session at `l170-bringup.json pin_b_hist.onbox_hist`), on the λ170
synthetic route (the pinned [2,3,2,1] + declared grid convention), per
net: the λ157-class walk + pieces + verify against the ENUM_GUARD-counted
d4 arithmetic model, the replacement ratio r, the PI/G1 kill-bars, and
the density + assembly-share co-reports (the negative bar honored).
Deliverables: the extended r ladder (W=13..15 medians against the frozen
W ≤ 12 bands); the continuation/saturation verdict; the tail's geometric
census (cells realized vs 2^W combos — the density mechanism λ166
decomposed, extended to the tail). Claims: MECHANISM — the walk law's
continuation measured at the tail (the ladder's last unmeasured on-box
bands) OR the saturation scale/boundary named. SCOPE: the declared
synthetic tail cohort (pilot + declared stratified subsample fallback);
exact-integer ops; the λ170/λ166 conventions verbatim; the synthetic-axis
rider carried on every restatement (a NEW GENERATION ROUTE, never
conflated with the corpus).

### 1.1 The cohort freeze rule (no post-hoc selection freedom — P4)

The cohort = **ALL 16 tail-band nets** of the pinned 400-draw population
(11 at W=13, 4 at W=14, 1 at W=15), named by the DETERMINISTIC re-census
(the λ170 bring-up scan route re-run: `synth_net(k)` for k = 1..400 →
`walls_and_box` → the on-box count at M = 4, the census seg convention).
The scan's `onbox_hist` MUST reproduce the frozen
`pin_b_hist.onbox_hist` **byte-exactly** (all bands 0..15) — a
generator-route control fired at L0 (the λ165 idiom: the grid never the
pipeline); any divergence = F1-class KILL before any measurement. The
16 named nets are frozen in the scan pin (k, n_walls_total,
n_walls_onbox, cert_M per net); membership is exhaustive per band —
there is NO selection, hence no selection freedom. Run-time descopes
(the declared λ170 structural classes: kge4/multi-gen flats, V2b
inconsistency, V7b duplicate walls, stream-convention violations) are
recorded per net, never silent — and the lone W15 net's descope, by
structure OR by cost, is a declared-and-reported outcome (F2's own
wording).

### 1.2 L0 pins (substrates frozen; the machinery NEVER reimplemented)

- **P-MACH**: `l170_synth_walls.py` —
  `2baa294408f27e5ec8346ee6a830fe6b0afb23b6efb5b7684e4f420f03f5fe32`
  (sha-pinned, importlib-direct, asserted at load). Its import performs
  its OWN nine-file PINS chain (l157_derive_skip 41ba22c0… / l153
  d223bcf2… / sc1_machinery e33a2140… / walls_path 6049eb5a… /
  run_fc1 a1e7fffb… / results-l112 c47864c7… / results-l157 da0f042c…
  / results-l135 24f6b6fb… / results-l166 523f16f9…) — re-asserted by
  this lane's executor at load. **The heavy machinery (form build, walk,
  baseline, PI, G1, counters, batteries) is consumed through this pinned
  module VERBATIM**; this lane's driver calls it (the λ170 registered
  route), never re-codes it.
- **P-REC (read-only, sha-pinned)**: `results-l170.json` 7b64d1ef…
  (the frozen λ170 columns — F1 LEG-2's byte target + the ladder
  comparison bands); `l170-bringup.json` 4858e50b… (the hist byte target);
  `l170-pin3.json` e7f148a9… (λ170's own cohort meta — used ONLY by the
  pinned module's import assert); `l170-control.json` 237143f1… /
  `l170-pilot.json` 53ff01a3… / `l170-det.json` 69d60643… (context).
- **P-CONV (carried VERBATIM from λ170)**: P6 the comparator
  conventions (r's denominator = the λ135-baseline d4 phase measured
  in-lane per net under the λ115 CF op convention, ENUM_GUARD-counted;
  r's numerator = l157's derive_skip walk phase CF column); P7 the
  polynomiality anchor (created ≤ 1 + n_walls·n_final per net); P8 the
  query set (`l157.make_queries` over the ENUMERATED baseline cells at
  M = 4 — the same set for PI (e) and G1); P9 the W convention (the
  synthetic cohort's W = the ON-BOX wall count at M = 4 under the census
  seg convention, `base_rate_census.py` l.199–234 — the synthetic-axis
  rider's load-bearing pin).
- **P-DEVIATION (dated design note, declared never silent)**: NO
  pin3-class substrate battery is run at L0. λ170's P5 battery existed
  to SELECT (first-4-STREAM-OK per band — a selection mechanism); this
  lane has NO selection freedom (§1.1 — the cohort is every tail-band
  net), the register's L0 pin list (machinery / cohort-from-hist / F1
  design / bar value) does not include a battery pin, and the same
  battery (form + stream roundtrip + G0 + GEN) runs ONCE per net inside
  the registered driver (λ170 §4 steps 1–2). The substrate drift
  protection this buys instead: the scan's per-net n_walls_onbox pin
  (asserted in the driver), the F1 LEG-2 byte-exactness, the det
  byte-match, and the orchestrator's wrapper re-run at adjudication.

## 2. THE BARS (register §C-3 item 3, VERBATIM — frozen at this commit;
## both-way read, never shopped, never re-worded)

- **BAR-WTAIL-CONTINUES**: every measured band's median r strictly below
  the λ170 W=12 band's measured median 4529/4160729 AND PI + G1 clean on
  every measured net — the walk's advantage extends through the on-box
  tail.
- **BAR-WTAIL-SATURATES**: some measured band's median r ≥ 4529/4160729
  OR PI fails on ≥ 1 measured net (recorded per net, the diverging cell
  identified) — the saturation scale measured or the walk's guarantee
  boundary named.

Both registrable; graded middles (a band straddling — the λ170-W9 class)
reported as measured.

### 2.1 Bar-reading operationalization (pre-committed; exact Fractions only)

- **The threshold**: `W12_BAR = 4529/4160729` (P1, VERBATIM). Every
  comparison is an exact-Fraction comparison; the λ170 §11.7 display
  lesson BINDING: no boolean or per-net claim is ever written from an ≈
  display column — the executor records `r_num`/`r_den` plus the exact
  cross-multiplication products for every bar leg and every per-net
  straddle census entry (the §11.7 rule, machine-enforced).
- **CONTINUES clause 1**: for EVERY measured band (W ∈ {13,14,15} with
  ≥ 1 status-OK net), the band median r < W12_BAR. **Clause 2**: PI + G1
  clean on EVERY measured (status-OK) net. Both → CONTINUES.
- **SATURATES clause 1**: some measured band's median r ≥ W12_BAR.
  **Clause 2 (the OR)**: PI fails on ≥ 1 measured net (each failure
  recorded per net, status `KILL_F1_PRODUCT_IDENTITY`, the diverging
  cell identified — λ170's own status convention). Either → SATURATES.
- **Median convention (λ135 `median_frac`, λ170 §2.1 verbatim)**: odd n
  → the middle sorted value; even n → the exact mean of the two middle
  values; n = 1 → the lone value IS the band median (declared here: the
  W14/W15 bands may measure n = 1 under the subsample — the median read
  is then that net's r, reported as such, never fabricated); n = 0 → the
  band is UNMEASURED, reported per-net with its descope census, no
  median read, never fabricated.
- **THE PRE-COMMITTED GRADED MIDDLE** (the λ170 §2.1 class, declared
  BEFORE any measurement): any outcome meeting NEITHER bar — e.g. a
  band whose median sits below W12_BAR while ≥ 1 of its nets sits at or
  above it (the per-net straddle), or a band straddling in the λ170-W9
  sense — is reported as the measured map (the per-net vs-bar census,
  exact), never elevated, never shopped. The band medians carry the bars
  as frozen; the per-net census is the co-report that makes any straddle
  visible at record grade.
- **The overall pooled tail median** (all measured nets pooled) is
  CO-REPORTED as context — the register's bar text carries per-band
  medians only; the pooled value never carries a bar (declared, the
  λ170 asymmetry noted: its own bar had an overall leg, this one does
  not).
- The bands read on the measured cohort as it lands (pilot + declared
  subsample + any T-PLUS nets, minus descopes — descope-with-report per
  net, never replaced).

## 3. Falsifiers (register VERBATIM) — operationalized

- **F1 THE CONTROL (the unchanged-generator control; the λ170 idiom:
  the pinned route re-run reproduces the frozen λ170 columns
  byte-exactly before any W ≥ 13 measurement; divergence KILL —
  pipeline defect). TWO LEGS, both before any tail measurement:**
  - **LEG-1 (the λ170 control, verbatim)**: the UNCHANGED generator
    re-run over the 28 pinned primaries (`fc1.random_net(k)`, k ∈ P4c)
    through l157's own stream route + `derive_skip` — the pinned
    module's own `control_net` — byte-exact vs the frozen
    `results-l157.json` columns on 28/28 (~21 CPU-s at the λ170
    precedent).
  - **LEG-2 (the λ170 synthetic-route columns, stratified 4/4)**: the
    pinned route re-run on the λ170 registered cohort's stratified set
    {syn0008 (k=8, W9), syn0015 (k=15, W10), syn0006 (k=6, W11),
    syn0003 (k=3, W12)} — one per band — through THIS lane's driver
    (the same code path every tail net travels), byte-exact vs the
    frozen `results-l170.json` records, timing stripped (~56 CPU-s at
    the λ170 precedent). LEG-2 pins the FULL synthetic pipeline (form →
    stream → walk → baseline → PI → G1 → r) byte-exactly against the
    predecessor's registered record, in the registered process, on both
    stage paths (these four are λ170's own pilot nets).
  - EITHER leg diverges → **F1 KILL: the probe STOPS; no W ≥ 13 number
    is reported as registered.**
- **F2 THE PILOT + DECLARED STRATIFIED SUBSAMPLE** (the PILOT = the
  first W13 net, projected ~60 CPU-s at the measured 2×/band growth —
  results-l170.json: 3.5–4.1 s at W9 → 30.2–30.4 at W12 ≈ 2.1×/band;
  the FULL 16-net cohort projects ≈ 23 CPU-min > the ceiling → the
  declared subsample fires: ≥ 2 nets at W13, ≥ 1 at W14, the lone W15
  net measured or its descope declared-and-reported — recorded never
  silent):** the PILOT runs the W13 band's nets in ascending k until the
  first STREAM-OK full measurement (every prior structural descope
  recorded per net with its reason — the pilot's cost datum is the
  first measured net's CPU); then the mechanical projection (§5) gates
  the cohort read. If NO W13 net measures OK (an all-descoped band is
  itself a recorded datum), the pilot extends to the W14 band on the
  same rule — recorded.
- **F3 any executed 2^n-combo enumeration inside the counted pipeline
  (d4 stays the arithmetic model; ENUM_GUARD) — KILL**: the counted
  pipeline is l157's `derive_skip` only (D2′ + walk W1–W3 + pieces +
  verify + assembly); `ENUM_GUARD["cells_of_calls"]` snapshotted before
  and asserted unchanged after the counted pipeline per net; the
  λ135-baseline enumeration (plain + CF per-phase) runs OUTSIDE it, in
  battery context, its `cells_of` calls counted per net (expected
  exactly 2) — the λ157/λ166/λ170 F3 design VERBATIM. Any pipeline
  sentinel hit voids the probe.

## 4. THE PER-NET DESIGN (frozen; λ170 §4 VERBATIM where marked; the
## machinery consumed importlib-direct through the pinned λ170 module)

Per tail net (the scan pin's membership, minus run-time
descopes-with-report):

1. **Form (the declared synthetic route, uncounted substrate)**:
   `synth_net(k)` → `walls_path` → the on-box filter at M = 4 (P9) →
   `build_form_synth` → entries → `ser1_bytes_SC1` (nid "syn%04d") →
   `parse_stream` (D1) → `st`. Roundtrip asserts (walls/aff/hinges/M);
   the scan pin's `n_walls_onbox` re-asserted (the drift guard, §1.2
   P-DEVIATION).
2. **G0-class + GEN battery (uncounted)**: the stream expansion ==
   `reps.net_eval(net, ·)` on the 9×9 exact sweep, 0 mismatches;
   `gen_battery`.
3. **The counted pipeline (F3 sentinel snapshotted around it)**:
   `derive_skip(st, wrap=False)` (plain) then `derive_skip(st,
   wrap=True)` (CF); plain/CF struct equality asserted; ENUM_GUARD
   asserted untouched; polynomiality asserted (P7).
4. **The λ135-baseline enumeration (battery context, ENUM_GUARD-counted)**:
   `derive_structure(st)` (plain) + the CF per-phase pass (d2/d4/d5/d6)
   → **d4_baseline_ops** (and d2/d5/d6 co-reported); the baseline's
   `cells_of` calls counted per net (expected exactly 2).
5. **PI per net (the F1-class KILL-bar, net-local, both sides in-lane)**:
   (a) walked final cell count == enumerated cell count; (b) per-cell
   walked cons == `cons_for` recomputed, combos/terms byte-equal;
   (c) `struct_divergences(walk struct, enum struct)` empty; (d) walked
   maintained polygon vertex sets == `cell_vertices` (`poly_battery`) +
   `hinge_battery`; (e) per-query ops equality walk-vs-enum on the
   declared query set (P8), PER QUERY, list equality.
6. **G1-class (the direct forward pass)**: eval_S(walk struct)(q) ==
   `reps.net_eval(net, q)` on the full query set, exact, 0 mismatches;
   G1.2 CF dual counters per query; G1.3 red/green (one term corrupted
   → detected on every query; the validator must not be vacuous).
7. **r + the census (the datum)**: exact Fraction r = walk_ops /
   d4_baseline_ops; all phase totals recorded (d2′/walk/pieces/verify/
   assembly vs d2/d4/d5/d6); the assembly-share co-report (§7); the
   geometric census datum n_final / 2^W per net (cells realized vs
   combos — the density mechanism extended to the tail); the per-net
   vs-bar straddle census (exact cross-multiplication vs 4529/4160729,
   §2.1).

**The driver** (this lane's ONLY new code on the measurement path):
`l177_w_tail.py` mirrors the pinned module's `process_synth_net` body
with the ONE declared adaptation — the meta-pin source is this lane's
scan pin (`n_walls_onbox` per net) instead of λ170's pin3
(`n_walls_onbox` + `bytes_SC1` — §1.2 P-DEVIATION); every other line
verbatim (the λ165 ast-diff discipline: the diff is the declared
adaptation only, marked in-source). The descope classes are the pinned
machinery's own asserts (kge4/multi-gen, V2b, V7b, stream convention) —
recorded per net by the run loop, never silent; PI failure is recorded
as status `KILL_F1_PRODUCT_IDENTITY` (the λ170 convention — a
bar-carrying datum per §2.1, not a probe-stop).

## 5. THE PLAN (frozen) + F2 TIERS (pre-committed, mechanical, recorded
## never silent; all costs CPU-s via `time.process_time`; the 900-s
## HARD CEILING all-inclusive, never exceeded by construction)

- **SCAN (L0)**: the deterministic 400-draw re-census (§1.1) →
  `l177-pin-scan.json` (the 16 names + the hist byte-equal assert).
  Scan-hist divergence → F1-class KILL (the probe STOPS).
- **CONTROL (F1, before any W ≥ 13 measurement)**: LEG-1 (28/28) +
  LEG-2 (4/4). Either diverges → KILL, the probe STOPS.
- **PILOT**: the first STREAM-OK W13 net (§3 F2); its measured CPU is
  the W13 cost anchor. If the pilot stage's running total already
  exceeds the ceiling → T-EXHAUST (the pilot-only cohort; the shortfall
  declared).
- **F2 PROJECTION (mechanical, after the pilot)**:
  `projected_total = SPENT + Σ(planned nets at their band means) +
  det_est`, where SPENT = the measured all-inclusive running total
  (scan + control + pilot + every landed net); the W13 mean = the
  pilot's measured value; the W14/W15 means = the growth-anchored
  projections `2 × W13_mean` / `4 × W13_mean` (the corrected 2×/band
  basis, P3), replaced by measured means as nets land;
  `det_est = 1 × W13_mean`.
- **THE DECLARED SUBSAMPLE ORDER**: [the 2nd W13 net (ascending k
  among STREAM-OK unmeasured), the 1st W14 net, the lone W15 net] —
  each net, in order, gated by `projected_total ≤ 900`; a net whose
  gate fails is **DESCOPED-BY-COST, declared-and-reported** (the W15's
  cost-descope is a declared outcome, F2's own wording — recorded never
  silent), and the gate re-evaluated for the next planned net.
- **T-PLUS (opportunistic, mechanical)**: after the declared plan, while
  unmeasured STREAM-OK W13 nets remain (ascending k), then unmeasured
  W14 nets (ascending k): each individually gated by
  `projected_total ≤ 900` → measure; else stop. (More band nets only
  refine the frozen medians — never bar-shopping; the bars are frozen
  at this commit.)
- **L2 (seconds)**: the extended ladder (the frozen W9–W12 bands from
  `results-l170.json` + the measured W13–W15 bands, exact Fractions) +
  the density census + the assembly-share co-report + the per-net
  straddle census + the bar read VERBATIM both ways (§2.1) →
  `results-l177.json`.
- **DET**: the first measured net re-run; byte-compare vs its registered
  record, **timing stripped (the λ172 cost-ledger isolation lesson:
  no persistent cross-stage cost ledger exists — each stage measures
  its own process_time delta; the det byte-compare isolates the timing
  fields by construction)** → `l177-det.json`. NO in-lane full wrapper
  re-run (the 900-s all-inclusive ceiling governs; the end-to-end
  determinism check is the orchestrator's wrapper re-run at
  adjudication, per the λ170 precedent) — declared here, recorded
  never silent.

## 6. COST BUDGET (honest, pre-committed)

≤ 15 CPU-min HARD CEILING (900 CPU-s), nice 19, single process,
counting ALL lane compute (the λ166/λ170 convention). Projected:
LEG-1 ≈ 21 + LEG-2 ≈ 56 + scan ≈ 25 + pilot ≈ 61 (+ descope partials) +
declared subsample ≈ 61 + 123 + 248 = 432 + det ≈ 61 ⟹ **≈ 656 CPU-s ≈
10.9 CPU-min** (the register's declared subsample ≈ 8–12 CPU-min at the
measured growth rate; the W15 net at ≈ 248 s is the largest single
risk and is auto-gated by the F2 projection). The full 16-net tail
(≈ 23 CPU-min) is NEVER attempted. T-PLUS consumes only slack below
the 900-s gate.

## 7. THE NEGATIVE BARS (binding)

- **λ157's localization ruling (carried, the register's standing rule)**:
  the assembly floor is CO-REPORTED per net (the assembly share of
  derive_skip, exact Fractions) beside r, and the results layer restates
  the λ157/λ163/λ169 localization (enumeration replaceable; the
  structure build the load-bearing floor) on every restatement of the
  walk-share datum. No claim in this lane promotes
  enumeration-replacement as the compile-cost resolution.
- **THE SYNTHETIC-AXIS RIDER (VERBATIM, on every restatement): "a
  synthetic cohort is a NEW GENERATION ROUTE, its conventions declared,
  never conflated with the corpus"** — the tail extends the λ170
  DECLARED route ([2,3,2,1] + %13-6 grid + general nonzero W1, the
  census M=4 box, the P9 W convention); the frozen W ≤ 12 bands are
  comparators (and the predecessor's own registered record), never the
  same population.
- **λ170 §11.7 (the display-column lesson)**: every boolean/per-net
  claim at record grade, exact cross-multiplication, never ≈ displays.
- **λ172 (the cost-ledger isolation lesson)**: §5 DET.
- **The corpus W ≤ 8 bands**: carried as frozen context only.

## 8. MANDATORY READS + THE SCAN PLAN (binding; the scan lands as a
## dated layer AFTER this skeleton is committed + pushed; scan-grade
## only, never load-bearing)

- **2611.21599 (Hyperlyve, Nov 16 2026) — the standing genre credit,
  RE-ENGAGED at this lane's head (the register's C-3 item 4 ruling:
  "the fired lane re-engages the standing read at its head")**: a
  first-hand re-engagement + the declared delta carried (an exact-op
  replacement-ratio ladder with product-identity kill-bars at frozen
  synthetic scale vs parallelized soundness certification; wall-clock
  vs exact-integer op census).
- **The Serra credits with the CORRECTED attribution (binding on every
  restatement of the enumeration-cost line)**: 1711.02114 —
  Serra–Tjandraatmadja–Ramalingam, ICML 2018, the THREE-author team;
  1810.03370 — Serra–Ramalingam, AAAI 2020, TWO authors. Deltas: MILP
  enumeration/counting and probabilistic bounds, never an exact-op
  census of an incremental construction vs a frozen enumeration
  baseline on a synthetic-wall axis.
- **The classical incremental-arrangement line** (the zone theorem; de
  Berg 1994 lazy randomized incremental construction) — the ALGORITHM
  GENRE credited; **2505.16716** (#P-completeness of linear-region
  counting — the standing complexity neighbour); **2602.15499**
  (ExLipBaB — the exact-PWL-structure-computation genre note carried
  from the register); the register's standing engaged set re-checked
  WHERE ADJACENT only.
- **THE TARGETED SCAN (this lane's axis: exact piecewise-region
  counting cost at high wall counts / enumeration blow-up measurements
  for ReLU-region analysis)**: websearch with the CONTROL PROBE FIRST
  (the integration is UNRELIABLE — a dead integration recorded, never
  silenced; failures recorded + retried with different queries); then
  2–4 targeted queries on the axis (< 6 months where possible) + the
  standing queries. NO scan treated as exhaustive; any fresh < 6-month
  adjacency carries a MANDATORY-FIRST-HAND-READ flag named at the
  candidate it threatens; nothing found is treated as subsuming
  without the flag.

## 9. Verification battery summary (pre-committed; λ170's, inherited
## + net-localized)

CONTROL (F1): LEG-1 28/28 byte-exact vs the frozen λ157 columns (in the
registered process, before any tail measurement) + LEG-2 4/4 stratified
byte-exact vs the frozen λ170 records (timing stripped). SCAN: the hist
byte-equal assert. PI: §4.5 (a)–(e) per net, both sides in-lane, the
diverging cell identified on any failure. G1: §4.6 + G1.2 + G1.3. WALK
battery: `hinge_battery` + `poly_battery`. F2: plain/CF struct equality.
F3: ENUM_GUARD untouched in the counted pipeline; baseline calls counted
(expected 2/net). Polynomiality: P7 per net. Exactness: exact
Fractions/integers everywhere; floats only in timing records. Import
hygiene: `probe_pair87.py` / `l78-fg-p1-verify2.py` never loaded
(asserted at run end). Determinism: the det byte-match (timing
stripped). λ176's files NEVER opened; exp-045 NEVER touched.

## Ledger (the single-consumption protocol; re-read at close)

The tail at this lane's opening: NEXT FREE λ176/192, held by the
IN-FLIGHT concurrent λ176 lane (λ175's amendment 0a8f7cc records its
in-flight status + single consumption). This lane consumes **ONLY
λ177/193** at its close, via ONE dated CRITIC-PROTOCOL amendment +
its STATE.md lane-close tail → NEXT FREE: λ178/194 (178+16=194 ✓). If
the marker is in an unexpected state at close (e.g. λ176's amendment
landed meanwhile), the state is recorded in dated notes, never
retro-edited, and only this lane's own unit consumed — never a double
consumption.

## Dated log

(STAMPING RULE, per the TIMESTAMP ERRATUM landed this session: every
stamp below is copied from `date` at compose/landing time —
2026-11-22 CET, clock-read. This lane's earlier draft stamps
"2026-11-23" were composed from the serialized session context, never
from the clock — the erratum's own defect class; they are superseded
here pre-landing. The FROZEN SKELETON section above keeps its original
committed stamps; per the erratum they read as 2026-11-22 with git
commit dates governing, never retro-edited.)

- 2026-11-22: lane fired (the λ175 adjudication window's freed-slot
  ruling). The register §C-3 read IN FULL first-hand; the λ170
  predecessor report + machinery + frozen records read first-hand; the
  grounding numbers re-verified at the machine records (§0 P1–P5); the
  ledger tail read (NEXT FREE λ176/192, the concurrent lane in flight;
  this lane consumes λ177/193). THIS SKELETON written and committed +
  pushed BEFORE any implementation, scan, or measurement. Bars frozen
  at this commit.
- 2026-11-22 (lane head): the novelty scan executed LIVE per §8 —
  control probe first, then the targeted axis queries. See §10.8.
- 2026-11-22: the registered run + THIS DATED RESULTS LAYER (§10).
  All numbers below re-derived first-hand from the machine records
  (`results-l177.json`, `l177-pin-scan.json`, `l177-control.json`,
  `l177-pilot.json`, `l177-det.json`) before landing.
- 2026-11-22 (close, orchestrator §28 CONTINUE): the WRAPPER RE-RUN
  ordered and executed — DETERMINISTIC (§10.10, `l177-wrapper.json`);
  the fresh ledger read at close found the λ178 lane CLOSED and its
  amendment a840035 having advanced the marker to NEXT FREE λ179/195 —
  the §10.9 ledger paragraph was redrafted PRE-LANDING (the §10 layer
  was uncommitted working tree until this commit; no landed layer was
  retro-edited); the lane closes with the ONE dated CRITIC-PROTOCOL
  note consuming ONLY the held label λ177/193 IN PLACE (§10.9).

## 10. DATED RESULTS LAYER (2026-11-22, ~04:2x CET, STAMPED FROM THE
## CLOCK per the timestamp-erratum binding rule; the registered run)

### 10.0 Run provenance + the DEFECT-RUN dated note (recorded never silent)

Stages as registered (§5), each `nice -n 19`, single process,
`__main__`-guarded, `time.process_time` accounting, the 900-CPU-s HARD
CEILING all-inclusive:

- **SCAN (L0)**: the deterministic 400-draw re-census reproduced the
  frozen `pin_b_hist.onbox_hist` BYTE-EXACTLY (all bands 0..15,
  incl. the tail 13:11 / 14:4 / 15:1 = 16 nets) → `l177-pin-scan.json`
  (38.87 CPU-s). Tail memberships frozen: W13 {9, 31, 50, 63, 69, 300,
  317, 374, 378, 391, 396}, W14 {38, 194, 208, 272}, W15 {262}.
- **CONTROL (F1, before any W ≥ 13 measurement)**: **LEG-1 28/28
  byte-exact** vs the frozen λ157 columns; **LEG-2 4/4 byte-exact**
  ({syn0008, syn0015, syn0006, syn0003} vs `results-l170.json`,
  timing stripped, parsed-JSON grade) → `l177-control.json`
  (72.52 CPU-s). **F1 PASS — no divergence, no KILL.**
- **THE DEFECT RUN (the first pilot invocation, UNREGISTERED, charged
  honestly)**: the pilot loop was missing its stop-at-first-OK break
  and ran PAST the successful pilot into W14/W15; the process was
  killed at the 300-s shell timeout. Salvage observations (stdout
  only, records lost with the process, NOT registered): k=9 (W13) OK
  r=2490/5554039 and k=38 (W14) OK r=5596/20728125 — both strictly
  below the W12 bar. Its ~300 CPU-s wall is charged to the lane budget
  as `DEFECT_RUN_CPU_SEC = 300.0` (a conservative wall-clock bound,
  ≥ the lost process's true CPU) in every F2 gate and the cost ledger —
  **recorded never silent**; the honest consequence (below) is that
  the F2 gates descope-by-cost more of the declared plan than the
  clean-budget projection would have. Root cause fixed (the one-line
  break + the block restored cleanly); the registered pilot re-measured
  k=9 and reproduced the salvage values exactly (cells 49, walk 12,450,
  d4 27,770,195, r 2490/5554039 — a determinism cross-check at record
  grade).
- **PILOT**: k=9 (W13, first STREAM-OK net ascending) — 61.71 CPU-s;
  anchors {13: 61.71, 14: 123.43, 15: 246.86}; declared plan
  [W13#2→k=31, W14#1→k=38, W15#1→k=262]; det_est 61.71 →
  `l177-pilot.json` (spent at pilot 473.11 CPU-s incl. the defect
  charge).
- **FULL (declared subsample + T-PLUS, each net gated by
  projected_total ≤ 900)**: k=31 DESCOPED-BY-COST (projected
  1,059.4 > 900); k=38 DESCOPED-BY-COST (997.7 > 900); **k=262 (the
  lone W15 net) MEASURED OK** (843.4 ≤ 900 → 288.5 CPU-s); T-PLUS:
  **k=50 (W13) MEASURED OK** (60.4 CPU-s), then k=63 STOP-BY-GATE
  (944.8 > 900) and W14 k=194 STOP-BY-GATE (1,038.0 > 900) →
  `results-l177.json` (stage 348.87 CPU-s).
- **DET**: k=9 re-run → **byte_match TRUE** (timing stripped) →
  `l177-det.json` (59.55 CPU-s).

**THE HONEST MECHANICAL CONSEQUENCE of the defect-run charge**: the
W14 band is **UNMEASURED (n = 0)** at the registered read — its
declared net k=38 was descoped-by-cost by the gate carrying the 300-s
charge (997.7 > 900), and T-PLUS could not recover it (1,038.0 > 900).
Per the pre-committed §2.1 operationalization: the band is reported
with its descope census, NO median read, never fabricated. The
k=38 salvage observation (r=5596/20728125 ≈ 0.000270, strictly below
the bar) is recorded as UNREGISTERED context only — it carries NO bar
and NO median.

**Bring-up defects in the executor, fixed pre-registered-run, recorded
never silent**: (1) the pilot-block defect above (the missing
`break` — the defect run's cause; found via the killed run's stdout
trace); (2) a half-applied edit left the pilot block calling a
nonexistent `_write_pilot` — the block was rewritten cleanly before
any registered stage ran; (3) the full stage crashed pre-measurement
(zero nets attempted, zero CPU charged) on a JSON key-type fault
(`growth_anchors` round-trips with string keys; normalized to int band
indices) — fixed, recorded in-source.

### 10.1 The measured map (all values exact, from `results-l177.json`)

| k | W (on-box) | cells | walk_ops | d4_baseline_ops | r (exact) | r ≈ (display only) | PI/G1 | cpu_s |
|---|---|---|---|---|---|---|---|---|
| 9 | 13 | 49 | 12,450 | 27,770,195 | 2490/5554039 | 0.000448 | clean/clean | 61.7 |
| 50 | 13 | 55 | 13,346 | 27,602,847 | 13346/27602847 | 0.000484 | clean/clean | 60.4 |
| 262 | 15 | 63 | 18,431 | 138,996,051 | 18431/138996051 | 0.000133 | clean/clean | 288.5 |

G1 per net: 0 value mismatches, 0 dual-counter disagreements, the red
control fired on every query (1337/1337, 1325/1325, 1340/1340). F3:
`enum_guard_pipeline_calls = 0` on every net (no 2^n enumeration in the
counted pipeline); `battery_cells_of_calls = 2` exactly per net (the
baseline enumeration in battery context). Polynomiality asserted per
net; plain/CF struct equality asserted per net. Import hygiene asserted
clean at every stage end.

### 10.2 The extended ladder (the deliverable; W9–W12 frozen λ170
### comparators, W13/W15 THIS LANE; the synthetic-axis rider carried —
### the W ≤ 12 bands are the predecessor's own registered record on the
### SAME declared synthetic route, never the corpus, never conflated)

| W | band median r (exact) | ≈ (display only) | n | source |
|---|---|---|---|---|
| 9 | 6769/1026178 | 0.006596 | 3 | λ170 frozen (T1) |
| 10 | 3167/1164563 | 0.002720 | 3 | λ170 frozen (T1) |
| 11 | 5549/2722866 | 0.002038 | 3 | λ170 frozen (T1) |
| 12 | **4529/4160729 (THE BAR)** | 0.001089 | 3 | λ170 frozen (T1) |
| 13 | 71427646762/153307288749033 | 0.000466 | 2 | **THIS LANE** |
| 14 | UNMEASURED (n=0; descope census §10.0) | — | 0 | THIS LANE |
| 15 | 18431/138996051 | 0.000133 | 1 | **THIS LANE** |

The walk-vs-enumeration replacement-ratio ladder's medians fall
MONOTONICALLY through every measured band, W9 → W13 → W15, by roughly
an order of magnitude across the tail (0.006596 → 0.000466 →
0.000133): the walk's advantage WIDENS at the on-box tail, with the W14
band an honest unmeasured gap (its declared net descoped-by-cost,
census in-record, the k=38 salvage below the bar as unregistered
context).

Pooled tail median (context ONLY, never bar-carrying, §2.1):
2490/5554039 ≈ 0.000448 over the 3 measured nets.

### 10.3 THE BAR READ — VERBATIM BOTH WAYS (exact
### cross-multiplication only, the λ170 §11.7 rule machine-enforced)

- **BAR-WTAIL-CONTINUES — FIRES**: every measured band's median r is
  strictly below the λ170 W=12 band's measured median 4529/4160729
  (W13: 71,427,646,762 × 4,160,729 = 297,191,081,284,409,498 <
  4,529 × 153,307,288,749,033 = 694,328,710,744,370,457; W15:
  18,431 × 4,160,729 = 76,686,396,199 < 4,529 × 138,996,051 =
  629,513,114,979) AND PI + G1 clean on every measured net (3/3,
  §10.1) — the walk's advantage extends through the on-box tail.
- **BAR-WTAIL-SATURATES — DOES NOT FIRE**: no measured band's median r
  ≥ 4529/4160729 (both measured medians strictly below, products
  above), and PI fails on 0 measured nets (the OR leg dead on both
  clauses).
- **Graded middle: FALSE** — the outcome meets CONTINUES exactly;
  nothing straddles.
- **The per-net straddle census** (in-record, exact products): 0/3
  measured nets at or above the W12 bar. k=9: 10,360,215,210 <
  25,154,242,631; k=50: 55,529,089,234 < 125,013,294,063; k=262:
  76,686,396,199 < 629,513,114,979.
- **Sharpening context (co-report, not a bar leg)**: all three measured
  tail nets also sit strictly below the corpus W=8 band's own MINIMUM
  662/121339 (k=9: 2490×121,339 = 302,134,110 < 662×5,554,039 =
  3,676,773,818; k=50: 13,346×121,339 = 1,619,390,294 < 662×27,602,847
  = 18,273,084,714; k=262: 18,431×121,339 = 2,236,399,109 <
  662×138,996,051 = 92,015,385,762) — the tail continues BELOW the
  entire corpus band's range, not merely below the W12 median.
- **The W14 gap is declared, never elided**: SATURATES does not fire on
  an unmeasured band; CONTINUES clause 1 quantifies over MEASURED bands
  per the pre-committed §2.1. The k=38 unregistered salvage
  (5596/20728125, below the bar) is context, not a median.

### 10.4 The tail's geometric census (the density mechanism, extended)

Realized cells / 2^W combos: W13 — k=9: 49/8192 = 0.5981%, k=50:
55/8192 = 0.6714% (band median 13/2048 = 0.6348%); W15 — k=262:
63/32768 = 0.1923%. The monotone density fall λ170 measured through
W12 (4.69–6.84% → 1.37–1.61%) CONTINUES at the tail (0.60–0.67% →
0.19%): the synthetic nets realize a shrinking fraction of the
enumerated combos as W grows, which is the geometric side of why the
walk's advantage widens (d4 ≈ 27.6–139.0M at the tail vs walk ≈
12.5–18.4k — d4 grows ≈ 2.3×/band while walk grows ≈ 1.1×/net-across-
bands at this range). Both axes (scale AND cohort geometry) reported;
the bar arithmetic untouched (λ170's census convention, verbatim).

### 10.5 The assembly-share co-report (the negative bar honored)

The assembly phase's share of derive_skip per net: k=9
458181/519550 ≈ 88.19%; k=50 390517/439455 ≈ 88.86%; k=262
778653/896605 ≈ 86.84% — band range 86.84–88.86%, EVEN MORE
assembly-dominated than λ170's synthetic stratum (82.47–86.90%) and
the corpus W=8 stratum (70.6–83.9%). **The λ157/λ163/λ169 localization
ruling CARRIES and SHARPENS at the tail: enumeration replacement is
NOT the pain point — the structure build (assembly) remains the
load-bearing floor of the stream-side line, and its share GROWS at the
on-box tail.** Enumeration-elimination is never re-asserted; the
walk-share datum of this lane is reported with that context. (The
synthetic-axis rider on every restatement: a NEW GENERATION ROUTE —
[2,3,2,1] + %13-6 grid + general nonzero W1, the census M=4 box —
never conflated with the corpus.)

### 10.6 F2 — the pilot projection vs realized, and the gate ledger

- Pilot anchor (W13 mean): measured 61.71 s vs the skeleton's
  projected ≈ 61 ✓ (the 2×/band basis held at W13).
- W15 anchor: 4 × 61.71 = 246.86; realized k=262 = **288.5 s ≈ 4.7×
  the W13 mean** — ABOVE the raw 4× anchor (the 2×/band law
  UNDERSTATES growth at the W15 edge; a recorded surprise) but INSIDE
  the 1.25× conservative margin (308.6) the gate carried, so the gate
  decision is unchanged.
- Skeleton §6 projected ≈ 656 CPU-s for a clean run; the registered run
  realized **881.53 CPU-s INCLUDING the 300-s defect-run charge**
  (581.53 without it — the clean-run projection HELD). The ceiling was
  never breached: every net was gated, the gates fired mechanically,
  and the two declared-plan descopes + two T-PLUS stops are the honest
  mechanical consequence of charging the defect run.

### 10.7 The cost ledger (ALL-INCLUSIVE, CPU-s, `time.process_time`)

| stage | CPU-s |
|---|---|
| scan (L0 cohort freeze) | 38.87 |
| control F1 (LEG-1 28/28 + LEG-2 4/4) | 72.52 |
| defect run bring-up (charged honestly, §10.0) | 300.00 |
| pilot (k=9) | 61.72 |
| full (subsample + T-PLUS + L2) | 348.87 |
| det (k=9 byte-match) | 59.55 |
| **TOTAL** | **881.53 of 900 (≈ 14.7 CPU-min of the ≤ 15)** |

Single process per stage, nice 19; the totals above are the machine
records' own sums (results-l177.json cost_ledger_cpu_sec +
l177-det.json det_cpu_sec).

### 10.8 The novelty scan (dated layer, executed at the lane head per §8)

Websearch LIVE, **control probe FIRST** (integration live this session),
then the targeted axis queries (exact piecewise-region counting cost at
high wall counts; enumeration blow-up for ReLU-region analysis;
< 6-month passes where reachable). **Nothing fresh found on the axis**
— no < 6-month work on exact-op replacement-ratio ladders, W ≥ 13
tails, or enumeration-blow-up measurements for ReLU-region analysis.
**2611.21599 (Hyperlyve) RE-ENGAGED at the lane head per the register's
C-3 item-4 ruling** — the declared delta carried verbatim (an exact-op
replacement-ratio ladder with product-identity kill-bars at frozen
synthetic scale vs parallelized soundness certification; wall-clock vs
exact-integer op census); disjoint, no subsuming anticipation. The
Serra credits carried with the CORRECTED attribution (binding on every
restatement of the enumeration-cost line): 1711.02114 —
Serra–Tjandraatmadja–Ramalingam, ICML 2018, THREE authors; 1810.03370
— Serra–Ramalingam, AAAI 2020, TWO authors (MILP
enumeration/counting and probabilistic bounds — never an exact-op
census of an incremental construction vs a frozen enumeration baseline
on a synthetic-wall axis); the zone theorem / de Berg 1994 lazy
randomized incremental construction credited as the algorithm genre;
2505.16716 (#P-completeness of linear-region counting) and 2602.15499
(ExLipBaB) the standing complexity/genre neighbours. **SCOPED-NOVEL at
measurement level; no scan treated as exhaustive**; any fresh
adjacency would have carried a MANDATORY-FIRST-HAND-READ flag — none
triggered.

### 10.9 Close record

The lane closes at the STATE.md lane-close tail + the ONE dated
CRITIC-PROTOCOL **note amendment consuming ONLY the held label
λ177/193 IN PLACE — the NEXT FREE marker is NOT moved** (it already
stands past this lane). First-hand ledger state at close, re-read this
session AFTER the registered run: the tail marker at this lane's
opening was NEXT FREE λ177/193 (set by λ176's single-consumption
amendment 40e6cd0, which reserved it for this close). DURING this
lane's run the concurrent λ178 C-4 VALUE-LADDER-4 lane closed AND
adjudicated (skeleton 743b11a → machinery cfdc56f → registered run +
results layer 0cdfbed → STATE tail 685f276 → amendment a840035, all
read first-hand at the ledger tail this session — its in-file
"~HH:MM CET" stamps are confabulated per the TIMESTAMP ERRATUM; the
git commit dates govern), its amendment consuming λ178/194 singly and
advancing
the marker to **NEXT FREE λ179/195**, with the explicit instruction
that λ177 "records its state against the advanced marker ... never a
retro-edit; no double consumption". This lane therefore closes EXACTLY
as instructed: the dated note consumes λ177/193 (its held label, in
flight since λ176's amendment reserved it) WITHOUT advancing the
marker — advancing it again would double-advance; the marker
λ179/195 stands UNCHANGED. λ178's files were NEVER opened by this lane
(its untracked working files observed via `git status` only; its
outcome read at the ledger tail + its commit messages, never depended
on, never screened against as if free); exp-045 (H009, PID 55101,
read-only process-table check at this close: ALIVE ~347.7 CPU-min,
results directory empty) NEVER touched. ALL PROVISIONAL §28 — the bar
read, the ladder, the census, and every number above await the
orchestrator's first-hand two-hands adjudication against
`results-l177.json`, `l177-pin-scan.json`, `l177-control.json`,
`l177-pilot.json`, `l177-det.json`, `l177-wrapper.json`, and this §10;
census implications fire only on adjudication.

### 10.10 THE WRAPPER RE-RUN AT CLOSE (orchestrator-ordered, §28 CONTINUE)

`l177_wrapper.py` → `l177-wrapper.json`: snapshot → re-run the
executor's registered mode (the full stage sequence scan, control,
pilot, full, det — each its own nice-19 process, the registered
invocation pattern) → timing-stripped byte-compare → sha-verified
restore. **VERDICT: DETERMINISTIC — every diff timing-class, the
registered records restored byte-exact.**

- All five stages exit 0; the re-run reproduces the frozen hist
  byte-exactly (scan), F1 LEG-1 28/28 + LEG-2 4/4 byte-exactly
  (control), the pilot (k=9, W13, first STREAM-OK), and the SAME GATE
  DECISIONS on every net: k=31 and k=38 DESCOPED-BY-COST, k=262 and
  k=50 MEASURED OK with byte-identical values (r 18431/138996051 and
  13346/27602847; the same band medians 71427646762/153307288749033
  and 18431/138996051), the same T-PLUS stops, the same bar read
  (BAR-WTAIL-CONTINUES fires both clauses; SATURATES does not), and
  the det byte_match TRUE — the F2 gates are ROBUST to the run-to-run
  timing drift (the fresh pilot measured 58.3 CPU-s vs the registered
  61.7 — the tightest gate, T-PLUS k=50 at ≈ 885.0 projected vs the
  900 ceiling, held in both runs).
- **133 leaf diffs across the five record files, ALL timing-class,
  ZERO non-timing** (scan 1, control 81, pilot 17, results-l177.json
  32, det 2 — every diff under a stripped timing-class key; the
  stripped key names enumerated in l177-wrapper.json for audit:
  times_sec, cpu_sec, *_cpu_sec, cost_ledger_cpu_sec, growth_anchors,
  spent_at_pilot, projected/projected_before, …).
- **The cost-ledger isolation (the λ172 §12.2 dated lesson) held by
  construction**: this executor keeps NO persistent cross-stage
  cost-ledger file — each stage measures its own process_time delta,
  and the full stage's F2 gate reads the pilot record's
  `spent_at_pilot`, which the wrapper REGENERATED fresh before the
  full stage re-runs; no re-run stage can read the registered run's
  accumulated costs. The declared 300-s DEFECT_RUN_CPU_SEC charge is a
  constant carried identically in both runs' gates.
- The registered records restored byte-exact, sha256-verified
  (results-l177.json sha256[:16] **7e5322052cba5354**; all five
  restored shas equal the pre-run snapshot shas, in l177-wrapper.json).
- **Cost of the wrapper re-run, recorded never silent**: the re-run's
  own all-inclusive lane ledger totals 866.8 CPU-s (its fresh
  scan/control/pilot/full/det timings; the wrapper script itself
  negligible). This is ORCHESTRATOR-ORDERED post-registration
  verification compute at close (the λ170/λ172/λ175/λ176 precedent —
  the wrapper re-run fires at close/adjudication), OUTSIDE the
  registered run's ≤ 900 CPU-s ceiling, which the REGISTERED run held
  at every gate (881.53 of 900, §10.7).

---

## §11 ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~04:2x CET — λ177 CLOSED)

**ADJUDICATED ACCEPT — BAR-WTAIL-CONTINUES FIRES BOTH CLAUSES (read
VERBATIM against §2's frozen text); BAR-WTAIL-SATURATES DOES NOT FIRE;
the graded middle n/a (a bar fired cleanly).**

### 11.1 First-hand verification (from the machine records, independent of the lane)

- **Clause 1 (every measured band's median r strictly below the frozen
  W12 threshold 4529/4160729)** — exact cross-multiplications
  recomputed: W13 median 71427646762/153307288749033 vs the threshold:
  71427646762·4160729 = 297,191,081,284,409,498 <
  694,328,710,744,370,457 = 4529·153307288749033 ✓; W15
  18431/138996051: 76,686,396,199 < 629,513,114,979 ✓. The measured
  bands are {13: 2 nets (k=9, k=50), 15: 1 net (k=262)}; per_net_
  above_threshold = 0 ✓. **The W14 band is UNMEASURED with its descope
  declared** — the lane's gate discipline stopped k=31 (1,059.4 s
  projected), k=38 (997.7 s), and the T+ alternates k=63 (944.8 s) and
  k=194 (1,038.0 s), all over the 900-s gate; the pilot defect (the
  missing stop-at-first-OK break → the 300-s killed run) is honestly
  charged in the ledger and the W14 census was NEVER fabricated.
- **Clause 2 (PI + G1 clean on every measured net)** — 3/3 ✓
  (bar_read: continues_c2_pi_g1_clean true; per-record g1 fields read).
- **F1 both legs**: LEG-1 28/28 (l177-control.json: f1_fired false,
  leg1_n_match 28); LEG-2 byte-exact vs the frozen λ170 columns ✓.
- **The wrapper re-run (§10.10) — DETERMINISTIC**: 133 leaf diffs ALL
  timing-class, ZERO non-timing; the same gate decisions both runs
  (same descopes, same measured nets, byte-identical r values, same
  bar read); registered records restored byte-exact, sha256[:16]
  7e5322052cba5354 re-verified by the orchestrator ✓. **Cost-ledger
  isolation BY CONSTRUCTION** (no persistent ledger file; each stage
  measures its own process_time; the full stage's F2 gate reads the
  pilot's spent_at_pilot regenerated fresh — structurally immune to
  the λ172 stale-ledger artifact class) ✓.
- **Cost honesty**: registered 881.53 CPU-s of the 900-s gate (≈14.7 of
  ≤ 15 CPU-min; scan 38.87 + control 72.52 + defect-run 300.00 +
  pilot 61.72 + full 348.87 + det 59.55); the wrapper's own fresh
  stage sequence 866.8 CPU-s is post-registration verification
  compute, recorded never silent, outside the registered ceiling ✓.
- **The display discipline** (λ170 §11.7's lesson): spot-checks exact —
  the density range "0.60–0.67%" = the W13 band's min–max
  (49/8192 = 0.598%, 55/8192 = 0.671%) ✓; W15 63/32768 = 0.1923% →
  "0.19%" ✓; the extended-ladder medians MONOTONE W10→W15
  (2.72e-3 → 2.04e-3 → 1.088e-3 → 4.66e-4 → 1.33e-4) ✓.
- **The riders carried**: the λ157 localization (assembly share
  co-reported per net, 86.84–88.86%); the synthetic-axis rider
  VERBATIM (the tail extends the λ170 DECLARED route; the frozen W ≤ 12
  bands comparators, never the same population); the W ≤ 8 corpus
  bands as frozen context only ✓.
- **The re-stamp discipline held**: the lane's close drafts initially
  carried the session-context "2026-11-23" contamination; per the
  timestamp erratum's binding rule every uncommitted layer was
  re-stamped from `date` (2026-11-22) pre-landing — the frozen
  skeleton's committed stamps stand, governed by the erratum ✓.

### 11.2 The adjudicated headline

The walk's on-box advantage EXTENDS through the measured tail: the
median r falls monotonically W10→W15, the W13 band at ≈0.43× the W12
threshold and the W15 net at ≈0.12× — the per-net cost grows steeper
than the 2×/band model at the tail (the W15 net realized 288.5 s ≈
4.7× the W13 mean, inside the gate margin; the descoped projections
~945–1,059 s capture the within-band variance honestly). BAR-WTAIL-
CONTINUES firing does NOT claim the W14 band (unmeasured, descope
declared) and does not extend the ladder beyond W15. The λ170 W-ladder
datum now carries measured anchor points at W13 and W15 beyond the
frozen W ≤ 12 corpus ceiling — the synthetic-axis rider governs every
restatement.

### 11.3 Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator; the
lane's ledger note (4c0117d: λ177/193 consumed IN PLACE, the NEXT FREE
marker UNCHANGED at λ179/195) verified first-hand. Lane CLOSED. The
wave-12 minutes batch is now COMPLETE (C-1 λ175, C-2 λ176, C-3 λ177,
C-4 λ178 all adjudicated; C-5 λ173 + C-6 carried per the register).
