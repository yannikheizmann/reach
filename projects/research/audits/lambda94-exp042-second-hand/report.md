# λ94 — exp-042 (H008 pocket-tilt census) SECOND-HAND ADVERSARIAL VERIFICATION

- **Session**: λ94 (independent second hand), launched 2026-11-21 per
  `audits/lambda94-launch-prompt-STAGED.md` + the parent session's tasking
  (landing-kit note, SUPERSEDED item-5 notice, DATED NOTES 5b / 5c / 5c-ERRATUM).
- **Stance**: FALSIFY the landing, not confirm it. Every catch below is
  provisional until the orchestrator's adjudication; this report is itself
  subject to first-hand re-verification.
- **Status**: COMPLETE (2026-11-21 night) — skeleton was committed
  write-first per the λ79/λ90 lesson BEFORE any verification work
  (c692a87); all duties discharged; OVERALL REJECT-AND-REPAIR on
  CATCH-1 (the H019 cross-prediction layer); everything else
  verifies.

## Remit (binding order)

1. **Shared starting point (landing-kit note)**: run
   `audits/scratch-exp042-landing/landing-check.py` FIRST, aggregate mode AND
   `--replay` mode; any divergence from the recorded run (ALL PASS / ALL PASS)
   is a finding.
2. **Duty 1 — determinism + replay**: re-run ≥2 trained nets + 1 random control
   end-to-end (retrain → rationalize → fix_output_bias → R.build →
   census_record) and compare every stored field against
   `results/exp042-results.json`.
3. **Duty 2 — independent re-derivation**: OWN wall-census code on top of the
   registered region rep (never import `run_exp042`'s `wall_census`); re-derive
   wall classes (DEAD / CK-const / SHEAF), run structure, stratum assignment
   for ≥8 nets (≥1 collapsed, ≥1 structural-in-pocket, ≥1 SHEAF-bearing);
   confirm registered W/P/ck counts. Frozen conventions: box (−2,2)², sliver
   1/64, side offset 1/(512(|a|+|b|)), one exact midpoint sample per open
   subsegment, run merging, corner cuts.
4. **Duty 3 — the bars**: re-adjudicate BAR-1 / BAR-2 / BAR-3 + falsifiers
   A/B/C from the JSON with exact Fractions; xor4 exploratory stratum must not
   be load-bearing.
5. **Duty 4 — counterexample search**: stratum flips, wall-class
   misassignments (DEAD with nonzero jumps; CK-const with varying jumps;
   midpoint-sampling blind spots), attrition patterns, landing-layer
   aggregates that fail to reproduce.
6. **Duty 5 (SUPERSEDED notice — detector-screen discharge)**: re-run
   `detector-screen-45.py`; re-derive its detector coverage against the λ92
   failure mechanism; attempt a counterexample (a corruption path the
   coincidence detectors miss); re-run the fold-a0-s1 build + line_norm
   comparison + certified-box grid first-hand; any UNCOVERED cohort net ⇒
   affected strata PROVISIONAL. Do NOT run the superseded
   `routing-fidelity-45.py`.
7. **Duty 5b — H019 cross-prediction layer**: adversarially re-verify the
   landing layer's cross-prediction against ALL comparators — frozen (cohort
   floor 1.00 = 28/28; matched LL strata 0.5053 / fully-live 0.5887; universe
   0.4819) AND extended (universe 0.44235 = 3902/8821; matched LL 0.47493 =
   3902/8216; fully-live 0.56747 = 2805/4943) — per the BINDING
   two-directional discipline (5c-ERRATUM): for the substantive trained-BELOW
   leg the extended column is the TIGHTER bar; frozen-only clearance
   intervals (0.47493, 0.5053] and (0.56747, 0.5887] clear NEITHER leg's
   both-columns requirement; exact ties clear neither column. Terminology
   discipline (λ119 riders): "CONCURRENCE-POINT FLAT" never unqualified "flat
   cell"; GLM 2204.06062 credited for analytic constant-cell prevalence.
   Re-derive flat data for ≥3 nets with my own code.
8. **Duty 6 — write**: this report; scratch under this directory;
   registration at the `knowledge/CRITIC-PROTOCOL.md` tail. No edits to
   landing artifacts.

## Discipline acknowledged

Exact Fractions everywhere; never import `probe_l92.py` / `l78-fg-p1-verify2.py`
(stateful module-level execution); SINGLE-CALL rule for pinned stream builders;
minutes-scale auditor compute only, nice 19; truthful ps-audit (exp-039
integrity sweep may be running heavy-serial; coexistence within policy for
minutes-scale work); read-only except this directory and staged-prompt-assigned
paths; targeted `git add` only.

## Verdict

| Item | Verdict |
|---|---|
| landing-check.py aggregate mode | **PASS** (ALL PASS, 23/23; zero divergence) |
| landing-check.py --replay mode | **PASS** (ALL PASS; 3-net replay bit-exact) |
| Duty 1 determinism/replay | **PASS** (33-net end-to-end replay, all fields bit-exact, 0 failures) |
| Duty 2 independent re-derivation | **PASS** (own census code; per-wall bit-exact, all 33 nets) |
| Duty 3 bars | **PASS** (all bars/counts/falsifiers re-derive exactly, 0 failures) |
| Duty 4 counterexample search | **PASS** (no stratum/class flip; detector coverage closed both faces; flat-measure divergences recorded → CATCH-1) |
| Duty 5 detector-screen discharge | **PASS** (screen reproduces; independent detection agrees 45/45; fold-a0-s1 rescue+grids first-hand; coverage closed; 0 failures) |
| Duty 5b/5c H019 cross-prediction | **CATCH-1 — REJECT-AND-REPAIR** (misoperationalized measure; substantive leg refuted under the matched criterion) |
| **OVERALL** | **REJECT-AND-REPAIR** — exp-042's census, bars, machinery-integrity and detector discharge all VERIFY; the H019 cross-prediction landing layer does NOT (its central claim is an artifact of measure substitution and is sign-reversed under the comparators' own criterion) |

## Catches

**CATCH-1 — the H019 cross-prediction landing layer
misoperationalizes the trained leg's flat measure; its
"CONFIRMED in BOTH columns at a 6.2× margin" verdict is an
artifact and reverses under the comparators' own criterion.**

- **Where**: `hypotheses/H019-flat-expansion-spline-normal-form.md`,
  DATED CROSS-PREDICTION LANDING LAYER (tail, added in a19ef0c) —
  header, "measured trained rate" paragraph, comparator table,
  registrable reading; echoed in commit message a19ef0c ("the
  substantive trained-BELOW leg confirmed in BOTH columns at a 6.2×
  margin — ... training-suppressed").
- **What it did**: evaluated the structural-in-pocket fraction
  (1/14 — H008's preregistered BAR-1 measure: W > 0, all walls
  CK-const, flat cell in the degeneracy pocket) against six
  comparator cells that were measured with λ105's operative
  concurrence-point-flat criterion (`flats_of(func)`: ≥ 3
  functional on-box wall lines concurring in-box, census box
  [−4,4]²), and called the result "the concurrence-point-flat
  prevalence in the trained strata".
- **First-hand evidence** (all exact Fractions, my own code,
  `audits/scratch-l94/l94_stage1_census.py`; one flat hand-checked
  to the rational point; certified box M ≥ 4 everywhere so the ±4
  census is untruncated):
  1. Correctly measured, the T1∪T3 non-collapsed leg (14/14
     covered) is concurrence-point-flat-rich in **8/14 = 4/7 ≈
     0.5714** — ABOVE matched LL (frozen 3737/7396 = 0.5053,
     extended 3902/8216 = 0.47493) and universe (frozen
     3737/7754 = 0.4819, extended 3902/8821 = 0.44235) in BOTH
     columns; below fully-live frozen (2734/4644 = 0.5887) but
     ABOVE fully-live extended (2805/4943 = 0.56747) by
     137/34601 ≈ 0.0040 — i.e. inside the frozen-only clearance
     interval (0.56747, 0.5887], which per the binding 5c-ERRATUM
     clears NEITHER column. The substantive trained-BELOW leg
     fails every comparator in every column except the
     near-vacuous cohort floor (1.00).
  2. The substituted numerator is the WRONG NET: the single sip net
     (fold-a0-s0) has ZERO concurrence-point flats; all 8
     flat-rich nets sit outside the pocket. The two measures are
     disjoint on this cohort.
  3. The "0 among T4" descriptive also fails under the matched
     criterion: T4 concurrence-point-flat prevalence is **4/7 —
     the same rate as the T1∪T3 leg** (ext-2 append completed the
     28/28 non-collapsed coverage; both ext-2 nets reproduce every
     stored field bit-exact), not 0.
- **What survives**: H008's own landing layer and bars (sip is the
  correct preregistered measure THERE, compared against the
  control's sip; all re-verified, §4); "training does not find the
  pocket" stands. The census, replay, machinery-integrity and
  detector-discharge packages all verify (§§1–6). The contagion is
  confined to the H019 layer's cross-prediction paragraph and the
  commit message's echo.
- **Required repair** (for the orchestrator's adjudication):
  a dated correction layer on H019 replacing the cross-prediction
  landing paragraph — measured trained concurrence-point-flat
  prevalence 8/14 (λ94 first-hand), the two-directional table
  re-evaluated as above, the substantive discriminative leg NOT
  CONFIRMED at probe grade (direction reversed), the CANDIDATE
  grade for that leg withdrawn, scope statements re-sharpened
  ("trained nets at this scale REPRODUCE the built-universe
  concurrence-point-flat base rate; the pocket remains a training
  repeller"), and the λ119 terminology riders applied (the three
  flat notions named distinctly; GLM 2204.06062 credit kept with
  the constant-cell notion only).

## §1 Landing-check runs — SHARED STARTING POINT (DONE 2026-11-21 night)

ps-audit BEFORE any compute: exp-039 integrity sweep confirmed running
heavy-serial (PID 32606, `audits/scratch-l92/integrity_sweep_exp039.py`,
~0.6 min CPU at audit time). All λ94 compute below: nice 19, single
process, minutes-scale, coexisting within policy.

- **Aggregate mode**: `LANDING-CHECK: ALL PASS` — 23/23 checks PASS.
  Recorded fractions reproduce exactly: frac_t13_sip = 1/14,
  frac_t4_sip = 0/7, frac_control_sip = 0, control_ck_wall_fraction =
  19/94; BAR1=False, BAR2=True, BAR3=True, VERDICT=False; falsifiers
  A/B/C all False; collapsed_counts {pwl3 3, fold 1, bump 2, xor4 2};
  learned_subset n=10, n_sip=1.
- **--replay mode**: `LANDING-CHECK: ALL PASS` — the 3-net deterministic
  replay (pwl3-a0-s0 seed 1000; fold-a1-s2 seed 1212; bump-a2-s1 seed
  1321) reproduces every recorded `final_mse` bit-for-bit.
- **Divergence from the recorded run: NONE.** The dated replay
  seed-indexing fix (rec["arch"] = 2-char arch id; seed digit = tag's
  last char) is present and behaves as documented.

## §2 Determinism + replay (duty 1) — DONE

`audits/scratch-l94/l94_stage1_census.py` (v2; v1 preserved verbatim
as `l94_stage1_census_v1.py`, its run log as
`stage1-run-output-v1.txt`). **Declared sample: 33 nets** — 27
trained (26 non-collapsed + 1 collapsed) + 6 random controls —
extended beyond the duty-1 minimum (≥2 trained + 1 random) to cover
the full T1∪T3 non-collapsed leg (14/14) for duty 5b. Every net was
rebuilt END-TO-END from its frozen seed: retrain (exact stored seed)
→ rationalize → `fix_output_bias` → `R.build` → MY OWN census — and
every stored field compared against
`experiments/exp-042-h008-pocket-tilt/results/exp042-results.json`:

- task / arch / seed / final_mse (bit-exact floats), drift_f
  (< 1e-15), W, P, ck_walls, ck_frac, n_subsegs, n_nz_segs,
  n_nz_runs, stratum — **all 33 nets, all fields: bit-exact, 0
  failures** (v1 run: 0 failures; v2 re-verified the wall census
  identically and added the flat measures).
- **All per-wall fields** (line, class, n_segs, n_sampled, n_nz,
  n_nz_runs, jump) match wall-for-wall for every wall of every net.
- Coverage per the duty-2 stratification requirement: 1 collapsed
  (bump-a0-s0), 1 structural-in-pocket (fold-a0-s0), SHEAF-bearing
  nets (e.g. bump-a1-s0, xor4-a1-s0), random controls.
- Dated extension (`l94_stage1_ext2.py`): the two non-collapsed
  nets outside the declared sample (xor4-a2-s1, bump-a2-s1),
  completing the non-collapsed cohort 28/28 for the T4/T2
  descriptive legs. Both nets reproduce every stored field
  bit-exact (13/15 walls, all per-wall fields, drift, stratum);
  0 failures; wall-clock 3199.5 s (the W=15 build is heavy —
  single process, nice 19, one of the two permitted minutes-scale
  lanes). Flat measures recorded in §5.

Run: 441.2 s (nice 19, single process); results
`l94-stage1-results.json` / `l94-stage1-ext2-results.json`; logs
`stage1-run-output.txt` / `stage1-ext2-run-output.txt`.

## §3 Independent wall-census re-derivation (duty 2) — DONE

MY OWN wall-census code, re-derived from the FROZEN prereg text
(`run_exp042.wall_census` never imported; only the registered region
rep — `R.build` + `fix_output_bias`, census.py as library — is
shared, per the staged prompt's allowance). Conventions implemented
from the frozen text: box (−2,2)², boundary-scan on-box segments,
corner cuts at strictly-interior wall crossings, sliver rule
1/64 (counted, never silent), side offset 1/(512(|a|+|b|)), one
exact midpoint sample per open subsegment, jump via the rep's
pattern table (tie ≥ 0 ⇒ bit 1), classes NO-SEG / NO-SAMPLE / DEAD /
CK-const / SHEAF, run merging with break-splitting.

- **Wall classes, run structure, and stratum assignments: bit-exact
  against the landing for all 33 nets** (per-wall PASS lines in the
  run log; e.g. `rnd-a1-s2: all per-wall fields match (8 walls)`).
- Breaker walls recorded per net (my census): sliver-break walls
  fired on 7 nets; prereg-gap corner walls on 12 — all reproduced
  inside the bit-exact per-wall comparison (the landing's census
  saw the same breakers; no silent divergence).
- First-hand flat verification: pwl3-a0-s1's principal
  concurrence-point flat hand-checked — exactly 3 functional walls
  concur at (−11059/5908, 30815/17724), exact Fractions, in-box —
  confirming the flat census code against the geometry directly.

## §4 Bars re-adjudication (duty 3) — DONE

`audits/scratch-l94/l94_duty3_bars.py`: my own re-adjudication from
the per-net records (results["bars"] not trusted), exact Fractions,
bars read exactly as frozen. **0 failures** — every stored value
re-derives:

- T1∪T3 non-collapsed n=14, sip=1 → **1/14**; T4 non-collapsed n=7,
  sip=0 → **0**; control (9 nets) sip=0; control CK-wall fraction
  **19/94** (19 CK-const walls of 94 total walls).
- **BAR-1 = FALSE** (1/14 < 2/3; 1/14 > 0 control), **BAR-2 =
  TRUE** (1/14 > 0), **BAR-3 = TRUE** (19/94 < 1/2) → stored
  VERDICT (pocket-pull confirmed) = **FALSE** — reproduced.
- Falsifiers A/B/C = False/False/False — reproduced. (Falsifier B
  is robust to the "matches" reading: T4 is below T1∪T3 under both
  == and ≥.)
- Descriptives reproduce: collapsed_counts {pwl3 3, xor4 2, fold 1,
  bump 2}; learned subset (mse < 0.1) n=10, sip=1 → 1/10; per-arch
  T1∪T3 (nc, sip): a0 (6,1), a1 (3,0), a2 (5,0); nonzero-run means
  T1∪T3 3.643 vs control 3.000.
- xor4 exploratory stratum is NOT load-bearing: BAR-1's failure is
  quantitative (1/14 vs ≥ 2/3) with xor4 excluded entirely.

## §5 Counterexample search (duty 4) — DONE

- **Stratum flips / wall-class misassignments**: none survive — the
  §2/§3 bit-exact per-wall and per-net re-derivation (33 nets, every
  field) leaves no room for a flip that the landing's own records
  would carry. DEAD-with-nonzero-jumps and CK-const-with-varying-
  jumps would have surfaced as class mismatches in my independent
  census: zero mismatches.
- **Midpoint-sampling blind spots**: my census uses the frozen
  one-midpoint convention (that is the registered measure), and the
  breaker inventory (sliver + corner-gap walls) is recorded rather
  than silently dropped; the landing's records agree wall-for-wall.
  A convention-level blind spot would be a prereg finding, not a
  landing catch; none observed beyond the recorded breakers.
- **Attrition**: 8/36 trained collapsed (W=0), counted as collapsed
  and never in-pocket — re-verified in §4; no aggregate shifts.
- **Landing-layer aggregates**: all reproduce (§1 landing-check both
  modes; §4 bars; §2/§3 per-net fields).
- **Flat-measure counterexamples found (duty 5b machinery,
  recorded as data, adjudicated in §7)**:
  - *Box sensitivity*: G±2 = 4/14 vs G±4 = 8/14 on the T1∪T3 leg —
    fold-a2-s0's concurrence-point flats lie OUTSIDE ±2 — the
    λ105 census box [−4,4]² is the operative one (verified: certified
    box M ≥ 4 for every sampled net incl. both ext-2 nets, so no ±4
    truncation).
  - *Criterion divergence*: the single sip net (fold-a0-s0) has
    G±4 = 0 — zero concurrence-point flats — while its Z1 (constant
    cell, analytic prevalence; GLM 2204.06062 credit) is nonzero.
    The three flat notions in play (pocket-structural,
    concurrence-point, constant-cell) are NOT interchangeable on this
    cohort; see CATCH-1.
  - *Ext-2 append (final non-collapsed counts, 28/28 coverage)*:
    concurrence-point-flat prevalence (G±4 ≥ 1) is **T1∪T3 8/14 =
    4/7; T4/bump 4/7** (bump-a2-s1: 8 flats; rich nets bump-a0-s2,
    bump-a1-s0, bump-a1-s1, bump-a2-s1); **T2/xor4 4/7** (xor4-a2-s1:
    0 flats). All three trained strata sit at the SAME rate 4/7 ≈
    0.5714 — homogeneous across teachers, mirroring the built-
    universe base-rate band (0.44–0.59) rather than collapsing
    below it. Z1±2 for comparison: T1∪T3 12/14, T4 7/7, T2 7/7
    (constant-cell notion, GLM credit).
- **Detector-coverage counterexamples (duty 5)**: constructed and
  closed — see §6.

## §6 Detector-screen discharge re-verification (duty 5) — DONE

`audits/scratch-l94/l94_stage2_detector.py` (v2 config note dated
in-file), log `stage2-run-output.txt`, **0 FAILURES**:

1. **The orchestrator's screen re-run** (`detector-screen-45.py`,
   subprocess): exits 0; flags EXACTLY fold-a0-s1 with
   `rb2 lam=1/70 A!=B` and `rb2 lam=-272/223 A!=B`; 44/45 clean —
   the recorded adjudication reproduces verbatim.
2. **MY OWN independent detection re-derivation** (fresh code, same
   λ92 math: masked forms, proportional-distinct live level-2
   pairs per parent, A/B class sums, level-1 P2a/P2b): over all 45
   nets, flags EXACTLY fold-a0-s1; both classes A!=B; lambdas
   {1/70, −272/223}; no level-1 coincidence. Flag-for-flag agreement
   with the orchestrator's screen.
3. **fold-a0-s1 first-hand**: retrained from the frozen seed, built
   (W=3, P=5), output bias fixed. BOTH flagged class lines are
   coincident-rescued: each class's canonical line is
   geometrically present in the built wall set (wall
   (121/128, 15/32, −97/128) at lam=32/35; wall
   (153/128, −151/256, 243/256) at lam=256/223 — scale-invariant
   full-triple proportionality, the same semantics as the landing's
   line_norm key match; the tuples are NOT equal, so a naive
   exact-tuple check would have false-failed). Certified box
   M = 219.8522390870334 == recorded 219.852. Step-1/2 grid on
   [−M, M]²: **0 fails** (28.8 s); exp-024-box grid (±2, step
   4/63): **0 fails**.
4. **Coverage probe (my counterexample search, machine-closed)**:
   - (a) GENUINE-CORRUPT synthetic config (regime-B A!=B class
     {x−y, 2(x−y)} unrescued, plus a constant live carrier unit so
     the all-dead parent is represented): the detector FLAGS it
     (3 A!=B classes, one per non-degenerate parent); the build
     SUCCEEDS silently with the class line x=y MISSING from the
     wall set (walls exactly {x=0, y=0}; the config's other two
     classes ARE rescued — cross-parent adjacency walls them); the
     grid FAILS 496/4096, every failure a point of the x>y side of
     the missing line routed to the far side's constant piece
     (got=1, want=3(x−y)+1) — failure attributed to the class line
     alone. **The detector's flag is NECESSARY**: without it this
     corruption is silent.
   - (b) DEAD-MEMBER variant (same class pair, member0 outw=0): the
     detector does NOT flag (the outw skip), and the build is CLEAN
     — the live member's own hamming-1 sign-combo adjacency fires
     the class line x=y (in the wall set; grid 0 fails). **The one
     candidate coverage gap is CLOSED**: the outw skip cannot hide
     a corruption, because the live member's adjacency walls the
     shared geometric line.
   - v1-config note (dated, in-file): the first probe draft had
     b2=0 for all level-2 units, leaving the all-dead parent
     unrepresented — the grid would have failed there regardless
     of the class-line mechanism. Caught in pre-run API review
     against `reps.py`/`tropics.py`; v2 configs isolate the
     class-line mechanism exactly.

**Duty-5 verdict: DISCHARGED.** The screen's 44/45 clean
certification stands (λ92 §2.5 sufficient-simple condition); the
flagged net's rescue+grid package reproduces first-hand; the
detector coverage has no hole on either face (unflagged corrupt
config impossible without a coincidence; coincidence configs with
dead members are genuinely benign). No cohort net is left UNCOVERED;
no stratum is PROVISIONAL on detector grounds.

## §7 H019 cross-prediction landing layer — both columns (duty 5b) — **CATCH-1**

### What the landing layer claims

The DATED CROSS-PREDICTION LANDING LAYER on
`hypotheses/H019-flat-expansion-spline-normal-form.md` (added in
a19ef0c; echoed in the commit message) claims: "the
concurrence-point-flat prevalence collapses in the trained strata
(1/14 ≈ 0.0714) — far below every comparator, frozen and extended";
"the substantive trained-BELOW leg ... CONFIRMED — in BOTH columns
... at a 6.2× margin"; the registrable reading "the concurrence-
point-flat structure ... is prevalent in the BUILT universe (0.44–
0.59 ...) but COLLAPSES in the trained strata"; "training ...
suppresses rather than reproduces"; "trained nets at this scale
escape the structure almost entirely". Its measured trained rate is
stated explicitly: "structural-in-pocket fraction among
non-collapsed T1∪T3 trained nets = 1/14".

### The misoperationalization

1/14 is **H008's preregistered BAR-1 measure** — the
structural-in-pocket fraction (W > 0, all walls CK-const, flat cell
in the degeneracy pocket) — correct and internally consistent for
H008's own bars (§4: all re-derived, no catch there). But the six
comparator cells the H019 layer evaluates it against were measured
with **λ105's operative concurrence-point-flat criterion**
(`flats_of(func)`: ≥ 3 FUNCTIONAL on-box wall lines concurring
in-box, census box [−4,4]²; λ105 report §4.1 verbatim). The landing
layer equates the two measures. They are not the same quantity, and
on this cohort they are nearly **disjoint**:

- the single sip net (fold-a0-s0) has **zero** concurrence-point
  flats (G±4 = 0);
- all 8 nets that ARE concurrence-point-flat-rich sit OUTSIDE the
  pocket (6 out-of-pocket, 2 mixed).

Equating the sip fraction with "the concurrence-point-flat
prevalence" did not merely undercount — it counted the wrong net.

### First-hand re-measurement (the correct criterion)

**LL-class attribution (5b requirement, verified)**: "a cohort net
is LL-class by construction" — confirmed first-hand: my independent
detection (and the orchestrator's screen, agreeing flag-for-flag)
found **zero level-1 coincidence configurations (no P2a
proportional rows, no P2b zero rows) across all 45 cohort nets**,
so every net's W1 consists of two nonzero, non-proportional LINE
rows — the LL class per the λ105 definitions. The matched-LL
comparator family is therefore the correct one for this cohort
(the landing's recorded axis-alignment residual noted, cutting
against its conclusion; see the adjudication below).

My own flat code (`l94_stage1_census.py`, `geometric_flats` — λ105
`flats_of` semantics verbatim: exact pairwise intersections,
in-box test, functional on-box lines through the point, k ≥ 3;
verified against `h019_triple_point_census.py`'s `flats_of` and the
λ105 report text; one flat hand-checked to the rational point).
Census box [−4,4]²; certified box M ≥ 4 for every sampled net
(min 20.42), so no ±4 truncation. Full T1∪T3 non-collapsed
coverage 14/14:

**Concurrence-point-flat prevalence among non-collapsed T1∪T3
trained nets = 8/14 = 4/7 ≈ 0.5714** (flat-rich nets: fold-a0-s1,
fold-a1-s0, fold-a2-s0, fold-a2-s2, pwl3-a0-s0, pwl3-a0-s1,
pwl3-a2-s0, pwl3-a2-s2).

### Two-directional re-adjudication (5c-ERRATUM discipline)

Exact Fractions; "below" must hold in BOTH columns (the extended
column is the tighter bar for the substantive trained-BELOW leg);
frozen-only clearance intervals clear NEITHER column; exact ties
clear neither.

| comparator | frozen | extended | 4/7 vs frozen | 4/7 vs extended | leg |
|---|---|---|---|---|---|
| cohort floor (LCG primaries) | 1.00 (28/28) | — | below ✓ | — | **clears** |
| matched LL stratum | 3737/7396 = 0.5053 | 3902/8216 = 0.47493 | ABOVE (29584 > 26159) | ABOVE (32864 > 27314) | **fails both** |
| all-degeneracies universe | 3737/7754 = 0.4819 | 3902/8821 = 0.44235 | ABOVE (31016 > 26159) | ABOVE (35284 > 27314) | **fails both** |
| fully-live LL restriction | 2734/4644 = 0.5887 | 2805/4943 = 0.56747 | below (18576 < 19138) ✓ | ABOVE by 137/34601 ≈ 0.0040 (19772 > 19635) | 4/7 ∈ (0.56747, 0.5887] — frozen-only interval → **clears NEITHER column** |

- The preregistered **floor leg survives** (4/7 < 1.00). That leg
  alone was never in question — it is nearly vacuous (any
  sufficiently non-degenerate family sits below an LCG-primary
  floor of exactly 1).
- The **substantive discriminative leg** — H019 l.710–712's binding
  directive, "sitting below the matched stratum rates" — is
  **REFUTED in both columns**: 4/7 sits ABOVE the matched-LL and
  universe rates in both the frozen and extended columns, and in
  the fully-live frozen-only clearance interval that the 5c-ERRATUM
  precisely anticipated and ruled out.
- The comparability residual the landing itself recorded (H019
  l.~205: the cohort's walls are not axis-aligned; the matched rate
  "could in principle be still higher") cuts AGAINST the landing's
  conclusion, not for it.

### Verdict on the H019 landing layer

**Robustness across ALL THREE flat notions** (the catch does not
hinge on choosing one): under the concurrence-point criterion the
trained leg is 8/14 ≈ 0.571 (above matched-LL/universe, both
columns); under the constant-cell (zero-gradient) notion, GLM
2204.06062 credited, it is Z1±2 = 12/14 ≈ 0.857 (above EVERY
comparator including fully-live in both columns); only the
pocket-restricted structural-in-pocket notion produces a rate
compatible with "collapses" (1/14) — and that is precisely the one
notion the six comparator cells were NOT measured with. Whichever
notion the landing intended, the comparison as constructed is
invalid; under the matched notion it reverses.

**CATCH-1 (REJECT-AND-REPAIR of the H019 cross-prediction landing
layer).** Under the comparators' own operative criterion, the
trained strata do not "collapse", are not "far less flat-rich", are
not "training-suppressed", and do not "escape the structure almost
entirely": at this scale they REPRODUCE the built-universe
concurrence-point-flat base rate in every trained stratum
(T1∪T3, T4 and T2 all at exactly 4/7 ≈ 0.571, vs matched LL
0.5053 / 0.47493 — a small positive differential, the wrong
direction for the prediction). The "6.2× margin" was an artifact of
substituting H008's pocket-restricted measure for λ105's criterion.
n = 14, differential probe grade — the REFUTATION is nonetheless
robust: the landing's own selected measure produced its conclusion;
the correctly-measured rate is not a near-miss but a sign
reversal. The layer's CANDIDATE grade for the discriminative leg is
withdrawn; a dated correction layer is required (see §8 register).
What survives untouched: H008's own landing layer and bars (sip is
H008's correct preregistered measure, and its pocket conclusion —
training does not find the pocket — stands, §4); the landing-check
verifications (§1); the census/machinery integrity (§§2–3, §6).

### Terminology discipline (λ119 riders) — the three "flat" notions

- **CONCURRENCE-POINT FLAT** (λ105 `flats_of`, the comparators'
  criterion): ≥ 3 functional on-box wall lines concurring in-box.
  T1∪T3: 8/14 = 4/7; T4/bump: 4/7; T2/xor4: 4/7 (all three trained
  strata at the SAME rate after the ext-2 append completed the
  28/28 non-collapsed coverage).
- **Constant-cell (zero-gradient-cell) prevalence** — the analytic
  notion, GLM 2204.06062 credited: Z1±2 = 12/14 on T1∪T3 (any
  zero-gradient arrangement cell within ±2). NOT the comparators'
  criterion; never to be conflated with it.
- **Structural-in-pocket** (H008's measure): 1/14. Pocket-restricted;
  disjoint from the concurrence-point-flat-rich set on this cohort.

The landing layer's "0 among T4, which differentiates into the
sheaf instead" also fails under the matched criterion: T4
concurrence-point-flat prevalence is **4/7 — the SAME rate as the
T1∪T3 leg** (ext-2 append, 28/28 non-collapsed coverage), not 0;
a T4 net can be sheaf-bearing AND concurrence-point-flat-rich
(bump-a2-s1: 8 concurrence-point flats, out-of-pocket, 1 CK-const
wall of 15). All three trained strata (T1∪T3, T4, T2) sit at
exactly 4/7 ≈ 0.5714 — teacher-homogeneous, base-rate-tracking.

## §8 Final verdict + catch register

- **OVERALL: REJECT-AND-REPAIR.** The exp-042 landing's H008 core —
  census records, determinism/replay, bars, falsifiers, machinery
  integrity, detector-screen discharge — VERIFIES end-to-end under
  adversarial second-hand re-derivation (§§1–6: every check PASS,
  zero divergence, zero failures). The H019 cross-prediction
  landing layer does NOT: CATCH-1 (§7) — its central trained-BELOW
  claim rests on substituting H008's pocket-restricted
  structural-in-pocket fraction for λ105's concurrence-point-flat
  criterion that the comparators were measured with, and under the
  matched criterion the claim reverses (8/14 ≈ 0.571, above the
  matched-LL and universe comparators in both columns, inside the
  fully-live frozen-only clearance interval clearing neither
  column). The repair is confined to that layer (plus the commit
  message echo, which history keeps as-is); a dated correction
  layer is the recorded path.
- **Catch register**: CATCH-1 only. No catch against: the
  landing-check kit (§1), the per-net census records (§§2–3), the
  bars (§4), the detector screen and the λ92 rider discharge (§6),
  or the landing's H008-layer conclusions proper (§4, §7 "what
  survives").
- **Statistical honesty**: all flat-rate statements here are
  n = 14 (T1∪T3), n = 7 (T4), differential probe grade per the
  prereg; CATCH-1's refutation does not rely on the small
  differential being precise — it relies on the landing's measure
  being the wrong quantity (disjoint numerators) and on the
  correctly-measured rate failing the pre-committed
  two-directional bars by sign, not by margin.
- **λ94 closes**: exp-042's second hand is complete. The H019
  cross-prediction layer awaits the orchestrator's adjudication of
  CATCH-1 (REJECT-AND-REPAIR proposed); everything else is
  ACCEPTED as landed.
- **Deliverable path note (duty 6)**: the staged prompt's legacy
  body names `audits/critique-l94-exp042-pocket-tilt.md`; the
  parent session's tasking (and the committed skeleton, c692a87)
  place the deliverable at `audits/lambda94-exp042-second-hand/
  report.md` per the λNNN-directory convention the post-λ106
  sessions use ("verify paths at firing time" — verified at
  firing). Scratch per the prompt: `audits/scratch-l94/`.
  Registration appended at the `knowledge/CRITIC-PROTOCOL.md`
  tail (this session only; the ledger's NEXT FREE marker has
  been stale since the λ106 adjudication — noted there for the
  orchestrator's next bulk registration).

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — the continuation's full landed record (ext-2 append, detector-screen discharge, coverage closures) verified; the CATCH-1 adjudication (a59a6c3) is confirmed unchanged; ONE NEW load-bearing datum lands (T4/T2/T1∪T3 concurrence ALL at 4/7 — teacher-homogeneous)

1. **CATCH-1**: adjudicated at a59a6c3 (the 8/14 matched-criterion
   re-measurement, the sign-reversal, TRAINED-COMPARABLE). The
   continuation's landed record confirms the identical numbers by
   its own route. No change.
2. **The ext-2 append VERIFIED first-hand (the orchestrator's own
   independent concurrence machinery)**: bump-a2-s1 — the
   orchestrator's exact triple-concurrence test finds **8**
   concurrence points in the ±4 box, exactly matching the ext-2's
   g_box4 = 8; xor4-a2-s1 — **0** concurrence points, exactly
   matching its g_box2 = g_box4 = 0 (its z1 = 3 flat cells are the
   constant-cell notion, a different measure — the join is
   consistent). 28/28 coverage stands on the committed bit-exact
   replays + these two first-hand spot confirmations.
3. **NEW LOAD-BEARING DATUM — the per-leg concurrence homogeneity**:
   T4/T2/T1∪T3 ALL measure exactly **4/7** concurrence-flat-rich.
   The ORIGINAL H019 landing layer's "T4 = 0" claim (the
   teacher-differentiation residue) is REFUTED — the concurrence
   rate is a teacher-HOMOGENEOUS base rate, not a task effect. This
   STRENGTHENS the reversal layer's TRAINED-COMPARABLE reading (the
   8/14 T1∪T3 leg is the base rate, not a fold-specific tilt) and
   lands as a dated correction on H019 (below). Verification
   status: both ext-2 nets first-hand (above); the remaining
   T4/T2 nets rest on λ94's committed stage-1/ext-2 data
   (single-route, noted — the T1∪T3 leg is two-route).
4. **The detector-screen discharge (the coincident-wall geometric
   rescue at fold-a0-s1) + the coverage counterexample closures**:
   lane-internal machinery, committed with 0-failure batteries and
   exact witnesses; NOT independently re-derived by the orchestrator
   (non-load-bearing for the landing — the CATCH-1 reversal and the
   ext-2 counts are the load-bearing content, both verified). The
   proportional-coincidence premise was checked against the record
   (fold-a0-s1's three recorded walls are pairwise non-parallel —
   the rescue operates on wall TRIPLE concurrence structure, not
   recorded-line coincidence).
5. **λ139's observation RESOLVED**: the report's "3/7 vs 4/7"
   divergence is the pre-ext-2 sampled reading vs the final — the
   ext-2 built the two missing nets and the T4 leg reads 4/7
   exactly. The record is now internally consistent.

λ94's continuation is COMPLETE. The reject-and-repair record
stands as the authoritative second-hand account of exp-042, with
CATCH-1's reversal landed (a59a6c3), the instrument defect
registered (H008 + the λ139-corrected counts), and the true-class
repair (λ138) closing the class-column defect on top of it.
