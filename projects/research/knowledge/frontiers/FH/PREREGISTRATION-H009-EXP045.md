# PREREGISTRATION H009 / EXP-045 — skeleton-first convergence:
# arr_key/func_key stabilization timing on the exp-024 cohort
# (frozen BEFORE any run; 2026-11-20, evening)

## Scope

The training-dynamics question on the exact axis: over exp-024's
36-net trained cohort (4 teachers × 3 architectures × 3 seeds,
the registered float training replayed bit-exact), WHEN does the
canonical wall skeleton (arr_key, the H007/ex-043 instrument)
stabilize relative to the function (func_key)? Per net:

    τ_arr  = last checkpoint at which arr_key changes,
    τ_func = last checkpoint at which func_key changes,
    Δ := τ_func − τ_arr  (the skeleton head start).

Three regimes (skeleton-first / co-stabilize / mutating-tail), all
informative; the frozen bars below decide. This prereg freezes
design, definitions, bars, falsifiers, and cost BEFORE any cohort
data is touched. The 3-net precondition smoke
(audits/scratch-h009-ckpt-smoke/, 2026-11-20, 322 s) is the
precondition evidence: the checkpointed replay reproduces
census.train_mlp BIT-FOR-BIT; cost measured (mean 6.20 s/census,
max 89.2 s); all three regimes resolved by the instrument
(pwl3 mutating; fold co-stabilize @100; bump affine-collapse @25).

## Prior-art frame (first-hand levels recorded in
## hypotheses/H009-skeleton-first-convergence.md)

- 2310.12977 Humayun–Balestriero–Baraniuk (FULL TEXT READ
  FIRST-HAND): their instrument is an approximate density
  statistic; arrangement IDENTITY never tracked; their final-phase
  region migration is the strongest prior AGAINST skeleton-first
  — in the memorization-classification setting. The exact-fit
  tiny-regime differential is the live question.
- 2403.02241 Neural Redshift appendix E.2/E.3 (READ FIRST-HAND):
  complexity-VALUE trajectories only; no identity, no timing;
  "the architecture's bias prevails" recorded as prior-side.
- §9 recorded queries (`all:"linear regions" AND all:"training
  dynamics"` → 3 hits, none tracks identity): the exact-key
  trajectory is unclaimed. The τ_arr-vs-τ_func differential is
  this programme's object.

## Frozen cohort and replay

- Cohort: tasks {pwl3, xor4, fold, bump} × archs {[2,2,3,1],
  [2,3,2,1], [2,4,2,1]} × seed_idx {0,1,2}; per-task data seeds
  {101, 202, 303, 404}; training seed = 1000 + 100·task_idx +
  10·arch_idx + seed_idx (exp-024 census.py's registered scheme
  verbatim). 36 nets.
- Training replay: census.py's train_mlp VERBATIM (same float op
  order) with snapshots at the frozen schedule; the final state
  must equal census.train_mlp's output BIT-FOR-BIT per net.
- Checkpoint schedule (frozen): K = 25 → epochs
  {0, 25, 50, …, 375, 399} (17 checkpoints per net). Δ is bounded
  by this granularity; same-checkpoint co-stabilization is
  reported as co-stabilization, never split finer post hoc.

## Frozen census pipeline (per checkpoint)

1. Rationalize the snapshot exactly (census.py's registered tie
   rule: rat(v) = floor(256·v + 1/2)/256) — exp-024's convention
   verbatim.
2. Record max_drift(net, Ws, bs) (the float↔rational distance).
3. Census via reps.build → func_key = sha(region), arr_key =
   sha(sorted walls-only canonical tuple) — exp-043's keys
   verbatim. Exceptions recorded as skips with type names;
   never dropped silently.
4. τ convention (frozen): ep 0 is the first definition and counts
   as a change point; τ = the last checkpoint at which the key
   differs from its previous defined value; a key STABILIZES iff
   τ < 399. A skip does not reset the previous defined value.

## Frozen stratification (the H008 pocket-evidence rule verbatim)

- **Wall-carrying:** the final (ep 399) census has ≥ 1 wall.
  The P2 bars apply ONLY to wall-carrying nets.
- **Degenerate/affine-collapsed:** final census has 0 walls —
  counted separately, NEVER as bar evidence.
- **Unreliable:** > 8/17 checkpoint censuses skipped — excluded
  from bars, reported.
- **Frozen-from-init:** τ_func = 0 — excluded from the
  skeleton-first support S, reported separately.
- **Mutating:** func_key OR arr_key still changing at ep 399.

## Frozen P2 bars (the headline)

Let S = stabilizing wall-carrying nets (wall-carrying ∧ not
mutating ∧ τ_func > 0 ∧ reliable).

- **SKELETON-FIRST at this scope** iff ALL of:
  (a) |S| ≥ 6 (else: underpowered — park honestly, no verdict);
  (b) median over S of (Δ/τ_func) ≥ 1/3;
  (c) Δ > 0 on ≥ 2/3 of S.
- **MUTATING-TAIL at this scope** iff mutating nets ≥ 1/3 of
  wall-carrying nets (reliable ones).
- Verdicts are NOT exclusive (a cohort can show both); the
  HEADLINE promotion claim is skeleton-first; everything else is
  the measured middle.

## Frozen P3 (secondary, descriptive — no bar)

Per final wall line (canonical (a,b,c)), its first-appearance
checkpoint; per-net distributions reported. The Wall-Law strata
comparison (carrier/degenerate walls first vs generic walls) is
deferred to the analysis layer; any pattern reported there is
descriptive, never a bar.

## Falsifiers (any one voids/parks the run)

- **A (replay divergence):** any net's checkpointed final state
  ≠ census.train_mlp's output bit-for-bit → the instrument is
  invalid; run VOID, no post-hoc repair.
- **B (census skips):** > 25% of all 612 checkpoint censuses
  skip → instrument underpowered → park as instrument failure.
- **C (substrate collapse):** zero wall-carrying nets → the
  substrate cannot ask the question → park honestly with the
  artifact.

## Cost (measured, not estimated — from the precondition smoke)

- Planning number: 36 nets × 17 censuses × 6.20 s ≈ 63 min at
  nice 20 (serial queue; training replay itself ≈ 1 s total).
- Contingency bound (max-tail): 36 × 17 × 89.2 s ≈ 15 h worst
  case — the heavy-tail risk recorded honestly; the run reports
  per-net realized cost.

## Launch condition and queue position

Queue-bound per the CPU policy: appended to the frozen tail AFTER
exp-044 (STATE.md's post-restart order; never jump the queue).
Results land as a dated results layer; the computed verdict is
PROVISIONAL (rule 13) until a λ-numbered audit adjudicates.

## Registered literals

- K = 25; epochs 0,25,…,375,399.
- rat tie rule: floor(256·v + 1/2)/256.
- Seeds: data {101,202,303,404}; training 1000 + 100·ti + 10·ai
  + si.
- Bars: |S| ≥ 6; median(Δ/τ_func) ≥ 1/3; Δ > 0 on ≥ 2/3 of S;
  mutating ≥ 1/3 of wall-carrying; skips > 8/17 = unreliable;
  > 25% total skips = falsifier B.

---

## DATED EXECUTOR AMENDMENT 2026-11-20 (same evening, BEFORE
## launch — the executor is registered NOT launched): P3 data
## persistence added

The frozen P3 section promises per-final-wall-line
first-appearance checkpoints; the first executor draft stored
only wall COUNTS per checkpoint, which would have made P3
uncomputable from the results layer without a re-run. Fixed
BEFORE launch: the executor now stores the canonical wall
lines per checkpoint (the same sorted [str,str,str] tuples the
arr_key hashes) and emits per-net p3_first_appearance =
{wall line → first checkpoint at which it appears}. All frozen
bars, definitions, schedules, falsifiers UNCHANGED — this
amendment only makes the already-promised P3 data collectible
in the single registered run (the no-post-hoc-rerun honesty
rule). Syntax-checked; still NOT LAUNCHED.
