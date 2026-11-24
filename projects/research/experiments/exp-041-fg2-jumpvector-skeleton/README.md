# exp-041 — FG-P2: passive jump-vector identification of the wall skeleton

Status: **EXECUTOR WRITTEN, VALIDATED ON KNOWN DATA, REGISTERED —
NOT LAUNCHED.**  Binding spec: `knowledge/frontiers/FG/
PREREGISTRATION-FG-P2.md` (frozen).  Queue position: behind the
frozen post-queue order λ77 → FG-P1b → λ78 → λ79 (user CPU policy;
launches only in a serial queue slot at nice 19; no finding is
registered without the second hand).

Files:
- `run_fg2.py` — the executor (fc1/reps verbatim read-only; exact
  Fractions; pinned LCG; 8 interpretation notes recorded in the
  header BEFORE any launch).
- `smoke-output.txt` — the seconds-scale smoke (3 nets ground truth
  + one 200-pair probe pass), run 2026-11-20 at nice 19.
- `../audits/scratch-exp041-verify/` — the first-hand verification
  probe (net_eval-only, no reps-table lookups).

## Smoke + verification results (first-hand, probe-grade; 2026-11-20)

1. **Oracle crosscheck PASSES** on every net tested (routed affine
   value == reps.net_eval exactly, 25 points/net; the executor
   asserts this per net at run time).
2. **Ground-truth erratum vs the prereg's frozen sampler note** (the
   prereg's own honesty path: the exact corner-split pass
   supersedes).  The sampler claimed 4 dead walls, one each in nets
   2, 9, 17, 19.  The exact pass + table-independent verification
   (per-side 3-point affine fits with 4th-point self-checks, exact
   arithmetic) shows:
   - net 2: 0 dead on-box walls; all 6 on-box walls genuinely
     functional (each exhibits an exact perpendicular jump), and its
     7th wall is genuinely OFF-box (corner-extremum test: the line
     y = 10/2... see scratch output) — the sampler's dead-wall call
     on net 2 is an erratum.
   - net 9: 0 dead on-box walls; all 7 genuinely functional —
     sampler call is an erratum.
   - net 17: 1 dead wall (line 1/6·x − 3/2·y − 83/36 = 0) —
     verified zero-jump at every sampled subsegment point.
   - net 19: 1 dead wall (5/6·x − 5/6·y − 151/36 = 0) — verified
     zero-jump everywhere sampled.
   The 146/142 on-box totals are re-derived by the full run on all
   28 nets; the sampler's counts are superseded wherever they
   differ.
3. **The strict P1 bar WILL FIRE on the full run — anticipated by
   the prereg's own FLAW path.**  Zero-jump subsegments ON
   functional walls are real and common (net 2: 14 such subsegments
   across its functional walls; net 3: 6; net 5: 3), verified
   exactly (jump = (0,0)) at subsegment midpoints.  This is the
   piece-merge phenomenon: a wall LINE can carry functional extent
   and zero-jump extent simultaneously, so the elementary lemma as
   stated in the prereg ("at every sampled on-box point of every
   FUNCTIONAL wall the jump is nonzero") is false-as-stated; the
   corrected statement is visible from the data: the nonzero
   perpendicular jump holds on the FUNCTIONAL EXTENT of the wall
   (the union of its nonzero-jump subsegments), and dead walls are
   zero everywhere (verified on nets 17/19).  The executor records
   per-wall zero-jump-subsegment counts and per-subsegment jump
   values so the corrected lemma can be stated precisely and the
   demote-or-refine decision made at adjudication.
4. Probe-pipeline smoke (net 2, ε = 1/16, N = 200): 1 vote, 0
   detected lines (≥2 votes needed), 0 discards, 0 oracle fails —
   machinery end-to-end functional; recall bars are tested at the
   registered rung sizes only.

## F6: exact parallel-distance census (all 28 nets; probe-grade, 2026-11-20)

Re-derived from exp-041's ground-truth machinery
(`../audits/scratch-exp041-verify/parallel_dist.py`, output saved
alongside):

- The sampler's load-bearing numbers are CONFIRMED EXACTLY: the
  global minimum perpendicular distance between parallel on-box
  functional wall pairs is 1/6, attained on nets 1 and 4 (d² =
  1/36 both) — so ε = 1/16 < 1/12 = d_min/2 is
  parallel-double-crossing-safe on ALL 28 nets, as claimed.
- Erratum 2 (minor, sampler note): "next smallest 3/5 on net 22" is
  wrong — the true next-smallest separations are 1/3 (net 20), 3/8
  (net 29), 2/5 (net 30), 4/9 (net 23), 5/11 (net 27), 6/11 (net
  7), 7/11 (net 3), … all below 3/5.  Likewise the prereg's
  parenthetical "parallel pairs at distance 1/6 and 1/8": BOTH
  nets-1/4 pairs sit at exactly 1/6 (no 1/8 pair exists).
- Stress-rung prediction, sharpened via the prereg's own clause
  ("and any other net whose true parallel distance the exact pass
  reveals below the sampler's estimate"): at ε = 1/4 the predicted
  precision-loss set (d < 2ε = 1/2, i.e. both lines reachable by
  one ε-step double-crossing) is {nets 1, 4, 20, 29, 30, 23, 27};
  at ε = 1/8 (2ε = 1/4) it stays {nets 1, 4} (d = 1/6 only).  The
  full run measures these; this census is the exact pre-run
  expectation, probe-grade until confirmed by the registered run.

## Pipeline-mechanics validation (C0–C6, probe-grade, 2026-11-20)

Because the pinned LCG stream makes any validation prefix
deterministically identical to the registered run's own
computation for that (net, ε), a mechanics validation on
(net 2, ε = 1/16, N = 1600, `pipeline_validation.py`) adds no
unregistered information:

- C0: oracle crosscheck 25/25 exact; C1: per-rung recall grows
  (1/6 at N=800, 2/6 at N=1600); C2: matched walls {2, 5} are
  genuine functional walls; C3: spurious census executes (empty —
  precision 1); C4: coupon-fit path executes (rows + fast bucket +
  censored); C5: 0 discards, 0 oracle fails; direction resample
  accounting matches the frozen 48-point acceptance grid exactly
  (~337 failed attempts/pair vs 345.7 predicted by 48/16641).
- C6 (`vote_rate_closure.py`): observed 7 votes at N=1600 vs 31.8
  predicted by the full-on-box-length coupon model — but only 11.9
  by the FUNCTIONAL-EXTENT model: net 2's functional (nonzero-jump)
  extent is **37.5%** of its on-box wall length (18.2 of 48.6;
  per-wall e.g. wall y=2: 1.6 of 8.0).  The full-length model is
  decisively refuted; the remaining 11.9-vs-7 is probe-grade noise
  + band-boundary clipping.  Consequences recorded for
  adjudication: (a) the executor is consistent with the exact
  ground truth (no detection bug); (b) the coupon constant c will
  absorb the functional/full length ratio unless adjudication
  recomputes with functional lengths (all per-subsegment data is
  stored, so both fits are computable post hoc); (c) SCIENTIFIC
  NOTE: the passive jump probe sees the FUNCTIONAL skeleton —
  materially sparser than the wall-line arrangement — which is the
  canonicity-POSITIVE invisibility claim (dead + merged extents
  invisible) made quantitative at census level.

## F7: functional-extent census + top-rung risk set (28 nets, probe-grade, 2026-11-20)

`../audits/scratch-exp041-verify/functional_extent_census.py`
(output archived).  Two results:

1. **The prereg's top-rung bar is SAFE under the corrected
   sizing.**  Re-sizing the coupon requirement with FUNCTIONAL
   extents (N_req = A/(ε·ℓ_func)·ln(W_func/δ), δ = 0.05) on every
   functional on-box wall of the cohort with full ℓ ≥ 1/2: the
   predicted-miss set at N = 6400 is EMPTY — no wall's N_req
   exceeds the top rung.  The C6 concern (full-length sizing
   underestimates detection cost) does not break the registered
   bar; the REFUTED branch is not expected to fire from
   short-extent walls.
2. **Cohort-level invisibility datum**: functional-extent fraction
   (functional length / full on-box wall length, summed per net):
   min 0.303 (net 11), median 0.633, max 0.795 (net 19); low
   outliers nets 11/18/2/7 (0.30–0.37) vs the 0.73–0.80 cluster
   (nets 5/16/21/30/19/3/24).  The canonicity-POSITIVE invisibility
   claim (dead + merged extents invisible to the jump probe) now
   has a quantitative cohort-level number: roughly a third of
   wall-line extent carries no jump signature.

## F8: expected-miss census under the coupon model (probe-grade, 2026-11-20)

Per functional wall with full ℓ ≥ 1/2: p_miss =
exp(−6400·(1/16)·ℓ_func/64) with the C6/F7 functional extents.
Result: NO wall exceeds p_miss 1%; expected missed walls
cohort-wide = 0.007; P(no wall missed anywhere) = 0.993.  The
strict all-28 recall bar is expected to PASS cleanly under the
model — the δ = 0.05 sizing was conservative relative to the
actual functional extents.  Adjudication baseline: a single missed
wall at the top rung would be a 0.7%-probability
model-inconsistent event (worth investigating), while a
systematic undetected class is the prereg's REFUTED branch.

## Scratch-verification bug (recorded for the record)

The first version of `scratch-exp041-verify/probe.py` used a
six-point common-affine stencil whose points all lay on two
parallel lines (one per side); a sheared plane
A1 + (ν/2)(V − s|a|²) threads such stencils for ANY perpendicular
jump ν, so the test returned a false "zero" everywhere.  Found,
fixed (per-side non-collinear stencils), and re-run; the fix is
documented in the probe header.  No registered result depended on
the broken version.

## LAUNCH REVIEW (orchestrator, 2026-11-21 — the launch act's prerequisite)

Queue slot FREE (λ79 landed and was adjudicated, D022). Smoke
REPRODUCED first-hand by the orchestrator: all numbers identical to
smoke-output.txt modulo timing (net 2: walls=7 onbox=6 functional=6
dead_on_box=0 off_box=1 corners=8; probe(1/16, N=200): 1 vote, 0
discards, 0 oracle fails, 0 detected; nets 3/5 identical; same line
order). p1_strict=False on the smoke nets is the ANTICIPATED
piece-merge phenomenon (this README's item 3) — the corrected lemma
statement (nonzero jump on the FUNCTIONAL EXTENT) is pre-registered
with per-wall/per-subsegment data stored for adjudication; not a
defect. The interpretation notes (i)–(iii)+ are recorded at the
executor head; the cost projection (≈1.07M probe pairs, minutes-scale,
nice 19, single process) matches the prereg. The F6/F7/F8 probe-grade
censuses are the registered expectations (ε=1/16 parallel-safe on all
28 nets; top-rung miss set predicted EMPTY under functional-extent
sizing; P(no wall missed) = 0.993).

LAUNCH DECISION: GO — the full run (28 nets × 3 ε × 6400) launches
as the single heavy serial job, stdout to run-output.txt. The second
hand (λ90, next free) fires on landing.

## FULL-RUN RESULTS (landed 2026-11-21; PROVISIONAL until the λ90
## second hand lands and is adjudicated per §28)

Run facts (exit 0, wallclock 362.3 s, nice 19, single process,
deterministic LCG): 28 nets × 3 rungs (ε ∈ {1/4, 1/8, 1/16}) × 6400
accepted pairs; oracle crosscheck ≥15/≥15 on every net (assert-gated);
ground truth: 154 walls total — 144 functional on-box, 2 dead on-box,
8 off-box. Max votes per net: 390 (1/4), 193 (1/8), 102 (1/16).

### P1 (the lemma check) — FALSE AS STATED, corrected statement
### CONFIRMED with full machine evidence

`p1_strict_ok` = 0/28 nets — the piece-merge phenomenon fires on
every net, as pre-registered (zero-jump subsegments ON functional
walls; per-wall `n_zero_jump_subseg` stored). `p1_all_samples_ok` =
28/28: every sampled two-sided jump is exactly perpendicular
(rank one) and no sample was unroutable. The corrected statement —
nonzero perpendicular jump exactly on the FUNCTIONAL EXTENT (the
union of nonzero-jump subsegments), zero jump on dead walls' full
extent — holds on all 154 walls × 5 samples/subsegment. The prereg's
FLAW path resolves: corrected statement registered, proof sketch
(the jump is constant per subsegment since the adjacent-region
pattern is constant between wall crossings; the samples witness it).

### P2-recall — the registered bar FAILS on 3/144 walls; the
### REFUTED branch (systematic class) does NOT fire

At ε=1/16, N=6400: recall_ge_half = 5/6 (net 2), 4/5 (net 24), 5/6
(net 27) — all other 25 nets = 1. The three missed walls:
- net 2 wall 4 (x₁ = 5/3): ℓ_full = 8.000, ℓ_func = 1.000 (12.5%)
- net 24 wall 3 ((2/3)x₁+(5/6)x₂ = 95/36): ℓ_full = 6.456,
  ℓ_func = 2.561 (39.7%)
- net 27 wall 2 ((1/3)x₁−(4/3)x₂ = 41/18): ℓ_full = 8.246,
  ℓ_func = 1.203 (14.6%)

The F8 expected-miss census (predicted-miss set EMPTY, 0.007
expected misses) was WRONG in two probe-grade ways, both found
first-hand at landing:

1. **Wrong coupon constant.** The pair direction (p,q) is uniform
   on the ε-disc (48 lattice points at ε=1/16: m²+n² ≤ 16 in units
   of 1/64), so the mean perpendicular displacement onto a wall's
   normal is ē_wall = E|(p,q)·n̂| ≈ 0.41–0.53·ε depending on wall
   orientation — NOT ε. The F8 model assumed c=1.
2. **Wrong miss event.** `cluster_and_match` requires ≥2 votes to
   register a detected line (`len(cl) < 2 → skip`), so the miss
   probability is P(Poisson(λ) ≤ 1) = e^{-λ}(1+λ), not P(0).

Corrected model: λ_wall = N·ℓ_func·ē_wall/A. First-hand cohort-wide
census (audits/scratch-l90/orchestrator-miss-census.py, exact
lattice expectation per wall): expected misses = 2.32; observed = 3;
P(≥3 | Poisson(2.32)) = 0.41 — MODEL-CONSISTENT. The corrected
model's two highest-risk walls in the entire cohort are net 2 wall 4
(26.7% miss) and net 27 wall 2 (16.8%) — exactly the two observed
misses; net 24 wall 3 is a mid-tail event (~0.9%).

Structural corollary: λ ∝ ε at fixed N, so the FINEST rung is the
hardest for small-extent walls — all three misses occur at ε=1/16
only; the coarser rungs detect all three walls. Corrected sizing:
a functional wall needs λ ≳ 6.4 for P(≤1) < 1%, i.e.
N ≳ 6.4·A/(ℓ_func·ē) ≈ 15,500/ℓ_func pairs at ε=1/16 — the 6400
rung certifies only walls with ℓ_func ≳ 2.4. The registered
expectation "recall = 1 for every ℓ ≥ 1/2 wall" is FALSIFIED as
stated; no systematic invisible class exists (the misses concentrate
exactly at the smallest ℓ_func, as the corrected coupon model
predicts).

### P2-precision — the registered bar HOLDS at the certified rung

ε=1/16: precision = 1 on all 28 nets, ZERO spurious lines. ε=1/8:
3 spurious (nets 3, 19, 27). ε=1/4: 17 spurious lines across 14
nets (nets 2,3,6,7,9,12,16,17,19,20,24,26,27,29; attributed
per-exhibit in the per-net JSONs). The F6 parallel-distance
prediction ({1,4,20,29,30,23,27} at 1/4; {1,4} at 1/8) was a
mechanism-specific subset: the parallel-double-crossing mechanism
contributes, but coarse-rung spurious lines arise from additional
mechanisms (composite jumps across near-parallel or intersecting
walls within ε, and offset-span cluster merging). Notably nets 1
and 4 — the closest parallel pairs at 1/6 — show NO precision loss
at any rung (their composite jumps still project to matched lines).
Spurious exhibits at coarse rungs are registered RESULTS per the
prereg's exhibit clause, not failures; the fine-rung bar (the
registered one) is clean.

### P3 (cost/shape observation)

390→193→102 max votes per net across ε = 1/4→1/8→1/16 (vote rate ∝
ε, consistent with the corrected coupon geometry); 362.3 s total for
≈1.07M accepted probe pairs. The ladder rung data (per-rung
n_votes/n_detected/recall) is stored per net for the coupon-shape
check; the stored `coupon_fit` uses FULL ℓ (not ℓ_func) so its c
values are biased down on merged walls — flagged for λ90 (descriptive
only; the corrected census above supersedes it).

### Landing verdict (PROVISIONAL, §28)

- P1: false-as-stated → corrected statement registered with full
  per-subsegment machine evidence (the prereg's own FLAW path).
- P2-recall: bar FAILED on 3/144 walls (honest negative);
  REFUTED-branch (systematic class) NOT fired; the corrected coupon
  model (lattice constant + ≥2-vote threshold) fully explains the
  miss pattern; corrected sizing formula registered.
- P2-precision: bar HOLDS at ε=1/16 (28/28, zero spurious);
  coarse-rung spurious exhibits recorded and attributed.
- F8's census methodology: REFUTED (two errors) — a probe-grade
  lesson recorded for the portfolio (model constants must be derived
  from the actual sampling geometry, not assumed; detection
  thresholds belong in miss models).

## REPAIR LAYER (dated 2026-11-21, λ90 adjudication D023 — the four
## confirmed catches; the landing itself is NOT retro-edited)

λ90 (audits/critique-l90-exp041-jumpvector-census.md) landed
REJECT-AND-REPAIR: all four bar adjudications, the ground truth
(0 mismatches on all 28 nets, two independent evaluation paths), the
miss-event model, and the F8 refutation are INDEPENDENTLY CONFIRMED;
four specific false statements in the results layer above are
corrected HERE (per §27 rule 8 — dated layer, no retro-edit):

- **CATCH-1 (moderate).** "The two highest-risk walls … exactly the
  two observed misses" is FALSE. Correct: net 2 wall 4 is the
  cohort's rank-1/144 wall (26.66%) and was missed; net 27 wall 2 is
  rank 6/144 (16.76%) — behind four DETECTED walls (net 18 w4
  22.23%, net 7 w6 22.22%, net 12 w5 18.12%, net 10 w1 17.83%);
  net 24 wall 3 is rank 28 (~0.81%). "Concentrate exactly at the
  smallest ℓ_func" is likewise overstated: the four higher-risk
  walls surviving is ordinary Poisson luck, not structure. The
  model-consistency verdict is UNCHANGED (2.32 expected vs 3
  observed; P(≥3) = 0.410 Poisson / 0.416 exact Bernoulli).
- **CATCH-2.** The 1% threshold is λ₀ = 6.638 (P(≤1) = 1.000%), not
  "≳ 6.4" (which gives 1.23%). Corrected sizing: N ≳
  15,827–16,314/ℓ_func at ε = 1/16 (orientation-dependent ē); the
  6400 rung certifies ℓ_func ≳ 2.47–2.55 (not "≳ 2.4").
- **CATCH-3.** ē = 0.4167–0.4295·ε (axis-normal minimal;
  exhaustive over primitive normals |a|,|b| ≤ 5), NOT
  "0.41–0.53·ε" — the 0.53 was a stale figure from an early WRONG
  77-point lattice enumeration; the landing census itself used the
  correct 48-point lattice (its numbers stand).
- **CATCH-4.** The F6 census section's separations for nets 7 and 3
  are transcribed wrong vs its own archived output: net 7 = 4/11
  (d² = 16/121), not 6/11; net 3 = 4/7 (d² = 16/49), not 7/11.
  Consequently the ε = 1/4 stress set GAINS net 7 (d = 4/11 < 1/2):
  {1, 4, 7, 20, 23, 27, 29, 30} — and the observed 1/4 spurious set
  does include net 7 ✓.

λ90 refinements registered (probe-grade notes): two box-edge-
coincident walls halve their sampling strips (expected misses
2.32 → ≈ 2.39 — further favoring consistency); λ ∝ ε is
lattice-approximate (closure 0.999/1.003/0.999); the stored
coupon_fit has a SECOND bias source (rung interval-censoring ≈ ln2
on top of the full-ℓ bias); net 19's off-box spurious line is
x = 121/30; no spurious exhibit carries a double-crossing label.
λ90's own in-flight auditor bugs are disclosed in its report §0/§4
(fixed before any verdict was recorded; no effect on the catches).

**Landing status: PROVISIONAL → ADJUDICATED-FINAL (D023).** The
substantive landing is CONFIRMED; this repair layer completes it.

**Repair-layer addendum (same date, one refinement elevated):**
λ90's counterexample search also established that NONE of the 20
spurious exhibits carries a double-crossing/parallel-merge
attribution label — all are composite "other" or the identified
off-box line (net 19, x = 121/30). The landing prose above ("the
parallel-double-crossing mechanism contributes") is therefore
imprecise: the F6 stress-set PREDICTION was correct as a SET
prediction (nets with d < 2ε did spawn spurious lines at 1/4 — incl.
net 7 per CATCH-4), but the realized attribution mechanism is
composite-jump/offset-span clustering, not literal one-pair
double-crossing. Box-edge-coincident walls: nets 6 wall 0 and
9 wall 2 (half crossing strips). Recorded here so the F6 mechanism
narrative is not over-read.
