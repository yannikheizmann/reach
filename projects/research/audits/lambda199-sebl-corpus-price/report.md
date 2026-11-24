# λ199 (unit 215) — W15-B SE-BL-CORPUS-PRICE — SKELETON (write-first, FROZEN BEFORE any implementation)

Composed 2026-11-22, 07:45:44 CET (STAMPED FROM THE CLOCK: `date` read at compose
time — output "Sun Nov 22 07:45:44 CET 2026", copied verbatim; the timestamp-erratum
binding rule).

**LABEL (pre-assigned, RACE GUARD held):** λ199 / unit 215 (unit = λ+16: 199+16=215 ✓).
First-hand ledger check at this opening: the CRITIC-PROTOCOL tail's current marker reads
**NEXT FREE: λ199 / unit 215** (set by the wave-14 KB close amendment, 59c7274) — the
pre-assigned label MATCHES the marker exactly. BOTH label sets carried per the renumbering
amendment: the register §3 label λ198/214 (superseded — consumed by the wave-14 KB close)
and the RENUMBERED label **λ199/215 (governs)**. The tail is re-read immediately before
EVERY commit of this lane.

**Provenance of the binding text:** the AMENDED wave-15 register (commit 0d3fe4b,
audits/lambda197-wave15-register/report.md §A2 l.412–418, the amendment GOVERNS) — read
IN FULL first-hand at this skeleton. The firing prompt transcribes the amended A2 text;
this skeleton transcribes it VERBATIM below (§2). GOAL.md read first (the binding
charter). ALL PROVISIONAL §28 (this lane's results are provisional until the
orchestrator's first-hand adjudication).

---

## §1 THE OBJECT (VERBATIM from the amended register §A2; the amendment governs)

> **The amended object (the named attachment as actually named by λ193 P8/B4):** SE-BL's
> **corpus-side per-cell WIT-MIN price over the λ109 junction-step corpus** — the 826
> stored junction steps at their ADMISSION boxes (the only reading under which the clause
> set coheres; the "PRIMARY" per-chain CH-MIN convention is a REPORT-ONLY co-read with
> the λ142 drift falsifier restated).

## §2 THE BARS (FROZEN both-way; the amended A2 text VERBATIM — never shopped)

> **Amended bars:** the binding clause set runs over the corpus's stored junction (pair,
> box) cells at the boxes AS STORED (the reachable M values read from the λ109 artifact at
> freeze — the M=6 arm is DROPPED as unreachable on the substrate; any future M=6 corpus
> datum requires its own dated surface); **every stored cell ≤ 112 B (WIT-MIN per-cell
> convention, the λ193 pin)** — any cell > 112 B falsifies. Report-only: the per-chain
> PRIMARY co-read + the median over stored cells.

> **Pre-check (amended):** the cell set is nonempty ON THE PINNED ARTIFACT (826 stored
> steps ≥ 1) and read WITHOUT new builds (the artifact-read route, seconds-class — the
> ≤ 2 CPU-min ceiling is realistic under exactly this route); if any clause requires a
> build, the ceiling re-adjudicates by dated note, never silently. **PASSES.**

> **Trap:** MED — the WIT-MIN/CH-MIN convention identity is binding; the λ142
> UNADJUDICATED-FLAGGED rider restated on the per-chain co-read.

**Falsifiers (frozen):**
- **F-BAR:** any stored cell > 112 B (WIT-MIN per-cell convention) ⇒ the bar FIRES
  (SE-BL's corpus-side per-cell price breaks the λ193 co-report budget on the corpus).
- **F-DRIFT:** any convention drift between the WIT-MIN per-cell read and the PRIMARY
  per-chain co-read (comparability failure — reported, never absorbed). The λ142 drift
  falsifier RESTATED on the per-chain co-read: the CH-MIN-lineage constants are
  convention-sensitive (λ142's own registered datum: the S2 clause fired at the 85/141
  byte-model pinning and not at 180 — convention-dependence reported as data, never
  adjudicated by preference); the co-read's verdict is stated under the pinned convention
  only, never as convention-free.
- **F-BUILD:** any build attempted (the ceiling re-adjudicates by dated note, never
  silently). Declared route: artifact-read only (§4).
- **F-COST:** run > 2 CPU-min (descope discipline violated — recorded never silent).

**Cost ceiling (frozen):** ≤ 2 CPU-min (artifact-reads only), nice 19.

**Report-only items (frozen):** the per-chain PRIMARY co-read (SE-BL per-chain sums vs
the PRIMARY threshold 4 × 599/5 = 2396/5 B/chain, λ142 CH-MIN lineage,
UNADJUDICATED-FLAGGED) + the median over stored cells (the per-cell WIT-MIN price
median) + the per-cell price table over stored cells + the reachable-M set + the
corpus-mismatch column (report-only completeness datum, the λ193 10/10 class datum's
corpus analog — never a binding clause here).

## §3 FREEZE-TIME PINS (the numbers, from the artifacts, first-hand)

The λ109 junction-step corpus artifact: `audits/lambda109-gauge-orbit-atlas/results.json`
(91 pairs; **70 chained** pairs — 38 tier-2, 31 tier-C, 1 tier-4 — verified first-hand;
every stored step carries its before/after net parameter tuples VERBATIM as exact
rationals in JSON: no net construction is needed or performed anywhere in this lane's
route — deserialization only). The λ193 serialization pin located first-hand:
`audits/lambda193-rung-lemma/probe_l193.py` — `se_bl()` (l.308–321, the SE-BL
edge-restricted sub-family: the union kink lines' in-box intersections with the BOTTOM
and LEFT box edges only, + the shared corner floor; the λ193-dated edge-sign erratum
recorded in-source, corrected convention carried) and `wit_min()` (l.233–239, the λ151
WIT-MIN convention: per witness str(Fraction(x)) + ',' + str(Fraction(y)) + ',' +
str(Fraction(v)), 2 comma bytes per witness, witnesses ';'-joined, (k−1) separators).
The 112-B pin: the λ193 co-report budget 4 × 28 B (move bytes byte-matched p87 =
p87_swap = 28 B vs the λ187 record; the CO-REPORT budget asserted == 112 in λ193's own
PHASE 0).

**Pins (read-only extraction over the pinned artifact via the frozen step_box
convention — probe_l187.py l.708–713, the λ151/λ187 corpus-battery convention,
byte-matched lineage):**

- **Cell count: 826** stored junction steps (= Σ chain lengths over the 70 chained
  pairs; 484 tier-2-chain + 15 tier-4-chain + 327 tier-C-chain steps), byte-verified
  against the λ151 registered record `results-l151.json` l1.n_steps == 826 and the
  per-row step counts.
- **The admission-box census (per-step M via the frozen step_box convention: tier 2 → 2,
  tier 4 → 4, tier C → certified_M(before-net); certified_M via the read-only
  importlib-direct load of the frozen exp-017 `tropics` module through the fd27 route,
  the λ109→λ151→λ187 lineage, cached per net):** the extraction byte-matches the λ151
  registered per-row `boxes` arrays on **70/70 rows, all 826 steps, ZERO mismatches**
  — the box census below is a REGISTERED fact of the frozen record, not this lane's
  estimate.
- **The reachable M-value set over the 826 stored steps (21 values, with counts):**
  {2: 484, 5/2: 11, 11/4: 3, 3: 51, 13/4: 2, 7/2: 1, 11/3: 1, 15/4: 37, 4: 106,
  9/2: 31, 5: 26, 16/3: 6, 23/4: 1, **6: 24**, 25/4: 2, 13/2: 2, 7: 9, 23/3: 2,
  9: 1, 19/2: 1, 11: 25}.
- **The median M over the 826 stored steps: 2** (exact; 484/826 cells at M=2, the
  413th and 414th sorted values both 2 — an odd-count-free median, stated exactly).
- **The λ193 ladder arms on this substrate:** M ∈ {4, 9/2} reachable as stored (137
  cells); **13/4 (2 cells), 15/4 (37 cells) reachable as stored**; **M=6 REACHABLE —
  see the dated discrepancy note below.**

### DATED DISCREPANCY NOTE (freeze-time, recorded never silent) — the amendment's
### "M=6 arm is DROPPED as unreachable on the substrate" premise is measured FALSE on
### the pinned λ109 artifact

The amended bar's parenthetical drops the M=6 arm "as unreachable on the substrate".
The register's own critic finding K2 grounded this on the **λ181 census box (±4)** —
the SUPPERSeded original substrate (the λ181 carrier slice). On the RE-ANCHORED
substrate (the λ109 junction-step corpus, the amendment's own object), the frozen
λ151-registered per-step box census carries **24 cells at M = 6** (pairs 5, 7, 8, 16,
31, 71, 78 — all tier C), byte-verified against the registered `boxes` arrays 70/70
rows (above). M=6 is therefore REACHABLE on the substrate the binding clause actually
runs over; the drop's stated premise does not hold there. This note records the
discrepancy as a dated note — never a retro-edit of the register, never a silent
absorption, and never a bar re-write by this lane.

**The two declared readings (frozen HERE, both executed at the results layer, the bar
reported BOTH WAYS — the orchestrator adjudicates):**
- **READING-1 ("as stored" governs):** the binding clause "every stored cell ≤ 112 B"
  runs over ALL 826 stored cells, the 24 M=6 cells included (they ARE stored cells at
  boxes AS STORED; the drop-instruction's operative premise — unreachability — is
  false, so the drop does not apply to them).
- **READING-2 (the drop governs):** the M=6 arm is dropped ⇒ the binding clause runs
  over the 802 non-M=6 stored cells; the 24 M=6 cells' prices are measured and recorded
  as REPORT-ONLY data (a corpus M=6 datum exists — contra the amendment's premise — and
  per the amendment's own clause "any future M=6 corpus datum requires its own dated
  surface", PROMOTING these cells into any binding clause requires a dated register
  surface, which THIS LANE does not create; this lane's dated layer records the datum).
- If both readings yield the SAME bar verdict, no ambiguity arises (stated explicitly).
  If they differ, BOTH verdicts are declared and the discrepancy stands as a dated note
  for the orchestrator — never silently absorbed either way.

## §4 THE A6 PRE-CHECK (BINDING template, answered)

**"the clause's statistic is PRODUCIBLE by the declared probe at the declared
size/ceiling, and each conjunct's cell set is NONEMPTY ON THE PINNED ARTIFACT."**

- **Nonempty on the pinned artifact:** 826 ≥ 1 ✓ (verified first-hand, §3; the binding
  clause's cell set = the stored junction (pair, box) cells, byte-verified against the
  λ151 registered record).
- **Producible by the declared probe at the declared size/ceiling:** the statistic
  (per-cell WIT-MIN bytes of the SE-BL placement) is produced by exact-Fraction
  arithmetic over the STORED step tuples (deserialization + kink-line extraction +
  edge-intersection geometry + corner floor + byte counting — the λ193 `se_bl` +
  `wit_min` conventions VERBATIM). Cost precedent measured on the SAME corpus and the
  SAME route: the λ187 corpus battery (W-VERT + 4 placement families + byte prices over
  ALL 826 steps + certified_M per C-tier step) ran in **8.089 CPU-s registered** — the
  SE-BL-only pass here is strictly cheaper (one family, edge intersections only).
  Seconds-class ✓ vs the ≤ 2 CPU-min ceiling.
- **No new builds:** the route READS the stored b/a tuples; no corpus regeneration, no
  net construction (certified_M deserializes stored params into the frozen certified-box
  evaluator — the λ109→λ151→λ187 read-only lineage route, never a build). If ANY clause
  had required a build, the ceiling would re-adjudicate by dated note — none does.
  **PASSES** (under exactly the register's own amended route).

## §5 CONVENTIONS + MACHINERY PROVENANCE (frozen; every copied block source-pinned)

- `se_bl`, `wit_min`, `w_corner`, `kink_lines`, `line_point`, `box_lines`, `_in_box`,
  `_dedup`, `f_eval`, `deser`, `mismatches`, the EDGE-SIGN convention (BOTTOM = the box
  line (0,1,M): y = −M; LEFT = (1,0,M): x = −M): COPIED VERBATIM from
  `audits/lambda193-rung-lemma/probe_l193.py` (its own in-source provenance chain:
  λ109/λ151/λ142 via λ187).
- `step_box` (tier 2 → 2; tier 4 → 4; tier C → certified_M(before-net)),
  `chained` enumeration (70 pairs; tiers {2: 38, C: 31, 4: 1}): COPIED VERBATIM from
  `audits/lambda187-trajectory-witness/probe_l187.py` l.497–506, l.708–713.
- `certified_M` via `_load` (importlib-direct, read-only, SystemExit-guarded) of the
  frozen `experiments/exp-027-reduced-wall-dags/run_fd27.py` fd27 machinery
  (rp/reps/tropics): the λ142-via-λ151-via-λ187 lineage route, VERBATIM. The frozen
  exp-017/exp-027 modules are NEVER modified (read-only join; closed-lane discipline).
- CH-MIN constants (the per-chain PRIMARY co-read's basis): **sum 8386 B, mean 599/5 B
  per chain** — byte-matched vs the λ187 record (`substrate.ch_min`), NEVER re-derived
  (no corpus CH-MIN pass; the λ193 P6/P8 idiom); PRIMARY threshold 4 × 599/5 =
  **2396/5 B per chain**. **λ142 CH-MIN UNADJUDICATED-FLAGGED carried** at every
  appearance (§6).
- F1 anchors (declared BEFORE the run): (i) the λ193 SE-BL 10-cell table
  (`results-l193.json` obligation_i.se_bl_cells: k/k_move/mism/wit_min/budget_co per
  cell) reproduced BYTE-EXACTLY by this lane's copied machinery before any corpus
  arithmetic; (ii) this lane's per-step box census byte-matched vs the λ151 registered
  `boxes` arrays (70/70, already verified at §3, re-asserted in the registered run);
  (iii) the CH-MIN constants byte-matched vs the λ187 record; (iv) the λ151 L1
  aggregate anchors (n_steps 826; k_vert min/sum/max 4/7730/18) re-asserted. Any F1
  divergence = KILL (the run stops, the divergence recorded, never shopped past).

## §6 RIDERS (binding on every restatement; re-checked first-hand this lane)

1. **λ142 CH-MIN byte conventions UNADJUDICATED-FLAGGED** — on the per-chain co-read
   (the 599/5 mean and the 2396/5 threshold descend from the λ142 CH-MIN table; the
   flag carried unchanged; the per-cell WIT-MIN convention itself is λ151-descended,
   adjudicated — the A5 correction honored: the flag rides the CH-MIN-lineage constants
   only).
2. **f226537 never-structural-identity correction** — byte-distinct-under-a-convention
   is the strongest claim anywhere: this lane's byte prices are cost-grade measurements
   under the pinned WIT-MIN/CH-MIN conventions; NO structural-identity claim is made or
   implied by any byte equality or inequality recorded here.
3. **Identity-grade ≠ cost-grade (λ190)** — any class-identity observation (e.g. two
   cells' witness sets coinciding) is ID-grade information and never settles a
   cost-grade question (and vice versa); the two grades are never conflated in any
   table or verdict.
4. **λ187 "no general statement" scope rider** — every verdict here is scoped: this
   substrate (the frozen λ109 corpus, 826 stored steps, boxes AS STORED), this family
   (SE-BL, the λ193 edge-restricted sub-family), these byte conventions (WIT-MIN
   λ151; CH-MIN λ142 UNADJUDICATED-FLAGGED); NO general statement about placement
   families, corpora, or architectures is claimed.

## §7 THE SCAN (scan-grade only; control probe FIRST; run this lane)

- **Control probe:** websearch LIVE (a first targeted query returned live results before
  any scan reliance — the standing control-probe-first mandate).
- **Query 1 (corpus-scale per-cell pricing):** "per-cell witness placement byte cost
  corpus junction steps neural network exact representation" — NOTHING at the object
  level: the returned items (hippocampal place-cell modeling; perceptron primers; matrix
  representations; cell-annotation pipelines) are disjoint objects. No subsuming or
  contradicting external convention for per-cell witness-placement byte pricing exists
  in the scan's reach.
- **Query 2 (the certified-box/kink-lineage classical home):** "tropical rational
  function certified box two-layer neural network exact representation" — the classical
  home re-confirmed (Zhang et al. 2018 tropical rational maps; Minimal Representations
  of Tropical Rational Functions 2205.05647; the 2405.20174 computational framework):
  representational-equivalence and region-count mathematics, NO witness-placement
  storage pricing, NO stored-corpus per-cell cost census. The programme's frozen
  conventions (WIT-MIN, CH-MIN, admission boxes, SE-BL) are internal lineage objects with
  no external counterpart in the scan's reach — recorded as the honest delta, never as
  an exhaustiveness claim.
- **The standing flags re-checked:** λ142 UNADJUDICATED-FLAGGED (carried, §6.1);
  f226537 (carried, §6.2); λ190 ID-grade≠cost-grade (carried, §6.3); λ187
  no-general-statement (carried, §6.4). All four verified first-hand at their sources
  this lane (STATE.md 5309/5334; λ190 report l.72/265/274; λ164/λ167 dossier lines).
- NO scan treated as exhaustive; scan-grade only; no external source is load-bearing
  for any bar.

## §8 THE REGISTERED RUN (plan; implementation AFTER this skeleton is committed+pushed)

`probe_l199.py` (this lane's only compute artifact; exact Fractions in every
bar-decision path; floats ONLY in display means and timing records; nice 19; the
λ187 cost-ledger idiom `l199-cost.json`, isolated outdir for the wrapper re-run):
1. Load the frozen machinery (§5) read-only; run the F1 anchors (§5) — any divergence
   KILLs.
2. The corpus pass: for each of the 826 stored steps — pB, pA from the stored tuples;
   M = step_box; W = se_bl(pB, pA, M); vals = [f_eval(pB, p) for p in W]; bytes =
   wit_min(W, vals); k, k_move (non-corner witnesses), the corpus-mismatch column
   (mismatches(pB, pA, W), report-only completeness datum). Record the full per-cell
   table to `results-l199.json`.
3. The bar read BOTH WAYS (§3 readings): READING-1 over all 826 cells; READING-2 over
   the 802 non-M=6 cells with the 24 M=6 cells' prices recorded report-only. Verdict
   declared per reading; agreement/disagreement stated explicitly.
4. The report-only items: the per-cell price table summary (by M value); the median
   over stored cells (both readings); the per-chain PRIMARY co-read (per-chain SE-BL
   sums over the λ187 fam_bytes idiom, corpus sum, mean = sum/70, ratio vs the CH-MIN
   sum 8386, the ≤ 2396/5 B/chain read under the pinned convention with the λ142
   UNADJUDICATED-FLAGGED rider + the drift falsifier stated); the reachable-M set with
   per-M price stats.
5. Cost ledger + honest cost in the report.
6. Machine wrapper (the λ193 `l193_wrapper.py` idiom, adapted): snapshot (registered
   results + cost ledger, sha256) → fresh nice-19 re-run of the FULL registered stage
   to the ISOLATED outdir `wrapper-rerun/` (its own cost ledger — structural
   isolation) → byte-compare (timing-class diffs only; the results byte-equality IS
   the restore verification) → verdict file `l199-wrapper.json`, declared never
   silent.

## §9 CLOSE PLAN (deliverables at close)

(1) this skeleton (write-first, committed+pushed BEFORE any implementation);
(2) the registered run + a dated §10-style results layer (bar read BOTH WAYS, the
per-cell price table over stored cells, the reachable-M set, the median, the PRIMARY
co-read with the λ142 drift falsifier, the honest cost); (3) the wrapper verdict;
(4) the STATE.md tail window; (5) the ONE dated CRITIC-PROTOCOL amendment consuming
λ199/215 (first and only appearance as a consumed label; single consumption) and
advancing NEXT FREE to **λ200/216** (200+16=216 ✓ — the W15-C CARRIER-PERSISTENCE
lane holds that label per the renumbered first-fire set). If the tail's NEXT FREE
disagrees with the pre-assigned label at close, the discrepancy is recorded as a dated
note and the pre-assigned label is used. Hygiene: targeted `git add` of only this lane's
files (never `git add -A`); the untracked verify-output.txt NEVER committed; appends
only, no retro-edits; commit+push each dated layer; race-guard tail re-read before
every commit.

**ALL PROVISIONAL §28 — every number, verdict, and note in this lane awaits the
orchestrator's first-hand adjudication.**

---

## §10 DATED RESULTS LAYER (registered run + the bar read BOTH WAYS)

Composed 2026-11-22, 07:47:20 CET (STAMPED FROM THE CLOCK: `date` read at compose
time — output "Sun Nov 22 07:47:20 CET 2026", copied verbatim). Registered run
07:47:04–07:47:05 CET (the probe's own stamp lines); all artifacts in this lane
directory: `results-l199.json` (sha256 42cbb516402c64cb901ddd6d4e8e1e843f271b213246a84686c625090133b9fd),
`l199-cost.json` (sha256 86733419b1c1956b6a315885eef00cd12fd5c7addd3e0bcf6ea1a821638627d5),
`probe_l199.py`, `run-output-l199.txt`, `l199_wrapper.py`, `l199-wrapper.json`;
`wrapper-rerun/` is left UNTRACKED (the λ192/λ193 precedent — the re-run
duplicate is never staged; its byte-identity is certified by the wrapper
verdict itself).

### §10.0 F1 — all five anchors CLEAN (any divergence would have KILLed)

1. Corpus shape: 70 chained pairs, tiers {2: 38, C: 31, 4: 1}, all l78-equal —
   byte-matched vs the λ187/λ193-verified constants.
2. CH-MIN constants byte-matched vs `results-l187.json` substrate.ch_min
   {sum 8386, mean "599/5"} — NOT re-derived (the λ193 P6/P8 idiom);
   **λ142 UNADJUDICATED-FLAGGED carried**.
3. **The λ193 SE-BL 10-cell table reproduced BYTE-EXACTLY** (k, k_move, mism,
   catching, wit_min 87–150 B, budget_co, within_budget_co — every field of
   every cell): this lane's copied machinery is verified identical to the
   registered λ193 machinery BEFORE any corpus arithmetic.
4. The per-step box census byte-matched vs the λ151 registered `boxes` arrays:
   **70/70 rows, 826/826 steps, 0 mismatches**.
5. The λ151 L1 aggregate anchors reproduced on this route: n_steps 826;
   k_vert min/sum/max 4/7730/18.

### §10.1 THE BAR READ BOTH WAYS — **THE BAR FIRES, UNDER BOTH DECLARED
### READINGS, AND THE READINGS AGREE**

**READING-1 ("as stored" governs — all 826 stored cells, the 24 M=6 cells
included): 27 cells > 112 B ⇒ FIRES.**
**READING-2 (the drop governs — the 802 non-M=6 stored cells bind): the same
27 cells > 112 B ⇒ FIRES. The readings AGREE (none of the 27 is an M=6 cell).**

- Per-cell WIT-MIN price over the 826 stored cells: **min 27 B, max 118 B,
  median 45 B (exact 45/1), mean 21489/413 ≈ 52.15 B** (the mean's denominator:
  826 = 2×413).
- **The over-112 stratum is UNIFORM: all 27 cells price at EXACTLY 118 B, every
  one with k = 9 (k_move = 5 + 4 corners)** — a single witness-set shape, 6 B
  over the 112-B pin, not a spread: pairs **12, 13, 14, 16, 19** at their
  M = 15/4 admission boxes (steps 0–4 of each chain — 25 cells; pair 16 IS the
  λ187/λ193 pair-16, M_rep 15/4) + **pair 73** at M = 25/4 (steps 11–12 — 2
  cells). The breach is concentrated at the 15/4-class boxes — the SAME box
  class where λ193's own p87@15/4 cell measured 150 B OVER — and is otherwise
  corpus-absent.
- Per-M price profile (n, min–max B, over-112 count): the full table is in
  `results-l199.json` per_M; headline rows: M=2: 484 cells, 27–77 B, 0 over;
  M=4: 106 cells, 35–80 B, 0 over; M=15/4: 37 cells, 70–118 B, **25 over**;
  M=25/4: 2 cells, 118 B, **2 over**; M=6: 24 cells, 41–68 B, 0 over;
  M=11: 25 cells, 79–80 B, 0 over; M=9/2: 31 cells, 62–93 B, 0 over.
- **The M=6 dated discrepancy (§3) is verdict-immaterial AND direction-inverted:
  the amendment's dropped arm is among the CHEAPEST strata on the corpus**
  (24 cells, 41–68 B, zero over-112; the cheapest wide-box stratum by max),
  while the actual breach lives at 15/4/25/4 — boxes the amendment never
  flagged. The discrepancy stands as a dated note on the register's premise
  (recorded, never a retro-edit); the bar's verdict is insensitive to it.

### §10.2 The report-only items

- **Median over stored cells: 45 B** (both readings; exact 45/1).
- **The per-chain PRIMARY co-read (λ142 CH-MIN lineage, UNADJUDICATED-FLAGGED
  carried; REPORT-ONLY)**: SE-BL corpus sum **42,978 B**; per-chain sums
  **275–1,298 B**; mean per chain **21489/35 ≈ 613.97 B** vs the PRIMARY
  threshold **2396/5 = 479.2 B/chain** ⇒ the corpus mean is **OVER** the
  threshold (ratio vs the CH-MIN corpus sum: 21489/4193 ≈ **5.125×**);
  chains within the threshold: **19/70**. Under the pinned convention only —
  **the λ142 drift falsifier RESTATED**: this co-read measures a DIFFERENT
  serialization (per-chain witness-placement bytes) than the λ142 CH-MIN
  chain-step diff encoding whose constants (599/5) set the threshold; the two
  conventions are CO-REPORTED, never equated; λ142's own registered datum (a
  clause firing at the 85/141 byte-model pinning and not at 180) is the
  standing convention-sensitivity warning. **No comparability failure arises:
  both conventions' reads point the SAME direction** — the per-cell read
  FIRES (27 cells > 112 B, max ratio 118/112 ≈ 1.05×) and the per-chain
  co-read is over at the corpus mean (613.97/479.2 ≈ 1.28×) — the drift
  falsifier's outcome is "no drift in verdict direction; magnitudes differ by
  convention, reported as data, never absorbed".
- **The corpus-mismatch column (report-only completeness datum): SE-BL corpus
  mismatches 0/826** — the λ193 10/10 class datum's corpus analog, exactly as
  λ193 P8 predicted (B4b silence inherited: every stored step is f-equal on
  its whole admission box, so no placement can mismatch).
- **The M=6 corpus datum (report-only under READING-2)**: 24 cells recorded
  in full in `results-l199.json` m6_report_only (pairs 5, 7, 8, 16, 31, 71,
  78); per the amendment's own clause, promoting these cells into any binding
  clause requires a dated register surface — this layer records the datum and
  creates no surface.

### §10.3 Surprises + defects (recorded never silent)

1. **The M=6 premise defect (the §3 dated discrepancy)**: the amendment's
   "unreachable on the substrate" is measured FALSE (24 stored cells,
   byte-verified vs the λ151 registered boxes arrays). Immaterial to the
   verdict (§10.1) but recorded as a register-premise defect for the
   orchestrator.
2. **The uniform 118-B breach stratum**: 27 cells at exactly one byte value
   with one witness-set shape (k=9/k_move=5) — the corpus breach is a single
   shape class, not a price spread.
3. **Corpus prices sit mostly BELOW the λ193 observed band** (769/826 cells
   under 87 B; max 118 B < the band's 150 B ceiling): the planted p87 class
   was price-HEAVIER than the corpus median cell by ~3× — the corpus-side
   price profile is new information the λ193 class cells could not carry.
4. **Large boxes stay cheap**: the M=11 stratum (25 cells) prices at 79–80 B
   and M=6 at 41–68 B — edge-restricted placements grow slowly with the box;
   the price driver is the kink-line count crossing the two declared edges,
   not box size.
5. No k_move ≥ 14 anywhere on the corpus (max k_move 7) — the λ193 shortcut's
   smallness extends corpus-side.

### §10.4 Honest cost

- Registered run: **0.702–0.703 CPU-s** (cost ledger 0.702; results meta
  0.703; wall 0.673 s) = **0.59% of the ≤ 2 CPU-min (120 CPU-s) ceiling**,
  nice 19, single process, artifact-read route exactly as pre-checked (the
  λ187 8.089 CPU-s precedent dominated by shared setup; this lane's marginal
  corpus pass ~0.3 CPU-s after the F1 anchors).
- Wrapper: isolated re-run 0.712 CPU-s + wrapper overhead 0.043 CPU-s
  (post-registration verification compute, the λ177/λ180/λ184 precedent).
- Bring-up smoke (pre-registration, to the system temp dir): 0.708 CPU-s.
- All-in ≈ 2.2 CPU-s ≈ 1.8% of the ceiling. No build attempted anywhere
  (F-BUILD not fired); no descope needed; F-COST not fired.

### §10.5 Machine wrapper verdict — **WRAPPED-OK** (`l199-wrapper.json`)

Snapshot (registered results sha 42cbb516…, cost sha 86733419…) → fresh
nice-19 re-run of the FULL registered stage to the isolated `wrapper-rerun/`
(its own cost ledger, stage "wrapper-rerun") → **byte-compare normalized on
the timing-class fields ONLY (meta.seconds, meta.cpu_seconds):
byte_identical_after_normalization = true, 0 diverging keys** → cost ledger
structural match (registered-run/wrapper-rerun stages + done flags, never
timing) → **the registered record re-hashed BYTE-UNCHANGED (both shas equal
before/after — the sha equality IS the restore verification)** → verdict
**WRAPPED-OK**, declared never silent.

Riders carried on every restatement in this layer: λ142 CH-MIN
UNADJUDICATED-FLAGGED (the per-chain co-read's constants); f226537
never-structural-identity (all byte prices here are cost-grade measurements
under pinned conventions — no structural-identity claim is made or implied
anywhere in this layer); identity-grade ≠ cost-grade (λ190); λ187
no-general-statement scope (this substrate, this family, these conventions
only). **ALL PROVISIONAL §28.**

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~07:49 CET — λ199 CLOSED; the first wave-15 surface adjudicated)

**ADJUDICATED ACCEPT — THE BINDING BAR FIRES (FALSIFIED): the λ193 SE-BL shortcut does NOT extend uniformly corpus-side. 27 of 826 stored junction cells price > 112 B — every one at EXACTLY 118 B (k=9, k_move=5): a UNIFORM single-shape breach stratum at the M=15/4 boxes (25 cells, pairs 12/13/14/16/19 — pair 16 the λ187/λ193 pair-16) + M=25/4 (2 cells, pair 73), verified first-hand at results-l199.json (n_over_112 = 27 under BOTH frozen readings — verdict-invariant across the register-premise defect below).**

### First-hand verification (independent of the lane)

- **The bar read both ways verified**: reading_1 (all 826 stored cells) n_over_112 = 27; reading_2 (the amended register's M=6-dropped reading, 802 cells) n_over_112 = 27 — the SAME 27 cells, the verdict identical; means 21489/413 ≈ 52.03 vs 20804/401 ≈ 51.88 B/cell, medians 45 both. The per-M bucket table confirms the stratum's location exactly (15/4: 25; 25/4: 2; every other bucket 0).
- **The distribution verified**: min 27 / median 45 / max 118 B; the corpus price-LIGHTER than λ193's planted class ~3× at the median (769/826 cells below the planted 87–150 B band); max k_move 7 corpus-wide. **The price driver is the kink-line count crossing the two declared edges, NOT box size** (M=11 boxes stay at 79–80 B — large boxes cheap).
- **The breach's location foreshadowed**: λ193's own p87@15/4 cell measured 150 B OVER — the corpus breach sits precisely at the 15/4-class boxes the planted class's worst cell already flagged. The uniformity (ONE byte value, ONE witness-set shape) is the registrable datum: the breach is a SHAPE CLASS, not a spread.
- **The register-premise defect adjudicated (recorded, report-only)**: the amended bar's "M=6 arm DROPPED as unreachable on the substrate" is measured FALSE — 24 stored cells at M=6 (pairs 5/7/8/16/31/71/78), byte-verified against the λ151 REGISTERED boxes arrays (70/70 rows); the register's K2 grounding belonged to the superseded λ181 carrier slice. The defect is verdict-immaterial AND direction-inverted (the dropped arm is the CHEAPEST wide-box stratum: 41–68 B, 0 over). The 24-cell M=6 corpus datum stands REPORT-ONLY; promoting it into any binding clause requires its own dated register surface (the amendment's own clause — honored by this adjudication).
- **The PRIMARY co-read adjudicated (report-only as pinned)**: corpus sum 42,978 B; mean 21489/35 ≈ 613.97 B/chain vs the 2396/5 = 479.2 B/chain threshold — OVER, ratio ≈ 5.125× (the record's exact 21489/4193); 19/70 chains within. The λ142 drift falsifier read clean: NO drift in verdict DIRECTION (both conventions over); the magnitude difference (1.05× per-cell vs 1.28× per-chain) co-reported never absorbed. The λ142 CH-MIN conventions stay UNADJUDICATED-FLAGGED.
- **F1 verified**: the λ193 SE-BL 10-cell table reproduced byte-exactly before any corpus arithmetic (the anchor discipline held); P8's B4b-silence prediction confirmed — 0/826 corpus mismatches.
- **Cost + wrapper verified**: registered 0.702 CPU-s = 0.59% of the ≤ 2 CPU-min ceiling (all-in ≈ 2.2 CPU-s ≈ 1.8%); no build, no descope, F-BUILD/F-COST never fired. Wrapper WRAPPED-OK: shas byte-unchanged (results 42cbb516…, cost 86733419…), 0 diverging keys.
- **The STATE race verified**: the lane's STATE tail (composed 07:47:42) swept verbatim into the orchestrator's concurrent d71de7a — the race recorded as a dated note, the entry intact; the close chain single-threaded (9d3b9bf → 2c6de49 → 6f71894).

### The adjudicated governing statement

SE-BL's corpus-side price is BIMODAL in character: the corpus is overwhelmingly price-light (median 45 B, 93% of cells under the planted-class floor), but a uniform 118-B single-shape stratum at the 15/4-class boxes breaks the 112-B WIT-MIN ceiling — the λ193 shortcut's per-cell guarantee holds on 799/826 cells and fails on a kink-dense shape class whose location λ193's own worst planted cell already foreshadowed. The falsification is clean, both-way, reading-invariant, and cheap (0.59% of ceiling). The register's M=6-unreachability premise is measured false — the defect recorded, the datum quarantined report-only pending its own surface.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator. Ledger: λ199/215 consumed (6f71894), NEXT FREE λ200/216 (W15-C holds it, in flight). The W15-A pilot (λ201/217) fires now on the freed minutes slot. Lane CLOSED.

---

## DATED MID-WAVE CRITIC CORRECTION NOTE (clock-read 2026-11-22, ~08:0x CET — the mid-wave critic, read-only + scratch, dated 07:59:35 CET; NO KILL — its two λ199-lane sharpens recorded here; the orchestrator-side texts corrected in place in the same commit)

1. **The mean gloss (SHARPEN, adopted)**: §10's "mean 21489/413 ≈ 52.15 B" (l.330) is arithmetically WRONG — 21489/413 = 52.0315… ≈ **52.03 B** (the FRACTION was always exact and correct; only the decimal gloss erred). The wrong gloss propagated to: the lane's STATE tail (l.5336), the lane's ledger amendment (6f71894), the orchestrator adjudication layer, and the PORTFOLIO entry — the last two CORRECTED IN PLACE this commit; the lane's committed dated layers stand unedited with THIS note as the correction of record.
2. **The tier split (SHARPEN, adopted)**: the skeleton's "484 tier-2-chain + 15 tier-4-chain + 327 tier-C-chain steps" (l.94) is FALSE per the very λ151 rows it cites — the record's actual tier counts are **427 tier-2 + 10 tier-4 + 389 tier-C = 826** (verified at results-l199.json's per-step rows; the 484 figure is the M=2 CELL count, conflated with the tier-2 count). The split is pins-context only — never load-bearing (no clause reads the tiers); the correction recorded here, the skeleton unedited.
3. Notes (recorded, no action): the 0.703-vs-0.693 meta figure; the amendment-relativity of the falsification (the ORIGINAL register's M∈{4,6} clause reads clean on the corpus — the falsification is relative to the AMENDED all-stored-cells reading, which is the governing one).
