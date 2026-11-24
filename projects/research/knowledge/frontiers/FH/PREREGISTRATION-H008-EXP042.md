# PREREGISTRATION H008/EXP-042 — the pocket-tilt census: does training
# tilt nets toward the degeneracy pocket? (CK wall-jump constancy on
# exp-024's reproduced trained cohort + matched random control)

Written 2026-11-20, BEFORE any run. Binding bars below. Probe-grade
(first-hand execution acceptable; any FINDING-level claim requires
the second hand per the standing regime). Hypothesis record:
hypotheses/H008-representation-bias-pocket-tilt.md (seeded +
anchor-developed same day; Mingard et al. 2006.15191 read
first-hand — the Bayesian frame predicts the differential; see the
record's dated update).

## Scope (binding)

Measured object: per-wall GRADIENT-JUMP CONSTANCY on the box
(−2,2)², over exp-024's REPRODUCED cohort (deterministic retraining
per census.py's registered conventions — no stored weights exist;
replay verified bit-exact vs results-run3.json, see Preconditions).
No claims about trained nets in general, other scales, or other
architectures: the scope is this frozen 45-net universe. "CK" =
Kahlert–Chua consistent variation (constant gradient jump along the
wall's entire on-box segment; the classical single-ridge form's
sufficient condition), verified first-hand 2026-11-20 (H006 dated
verdict); f ∈ CK class ⟺ every functional wall CK-const
(elementary; derivation in the H006 record).

## Preconditions (computed first-hand BEFORE freezing; machinery
## read-only + deterministic replay, 0.5 s + JSON joins)

- **Pipeline smoke (2 nets end-to-end: retrain → rationalize →
  fix_output_bias → R.build → census):** fold-a0-s0 = mse
  0.020392, 2 walls, 4 pieces, BOTH walls CK-const with nonzero
  jumps — STRUCTURALLY IN-POCKET (the first positive-control
  instance, in-hand before any cohort run); bump-a0-s0 = mse
  0.030434, 0 walls, 1 piece — COLLAPSED to affine (the trivially-
  pocket stratum exists and must be counted separately).
- **Bit-reproducibility:** smoke values match results-run3.json
  exactly (fold-a0-s0: final_mse 0.020391856687752383, W 2, P 4,
  drift_f 0.014243287861711362; bump-a0-s0: 0.030434305939986954,
  W 0, P 1, drift_f 0.0019444654303041875) — deterministic replay
  confirmed on this machine.
- **Cohort profile (from results-run3.json, zero compute):**
  trained 36/36 survived (attrition 0), W ∈ [0,15] total 197,
  P ∈ [1,19] total 240; final_mse by task: pwl3 [0.0132, 1.036],
  xor4 [0.0706, 0.2499], fold [6.3e-7, 0.581], bump [0.00433,
  0.0304]; random control 9/9, W ∈ [6,17] total 94, P ∈ [8,22]
  total 130.
- **Training cost:** mean 0.03 s/net (total 0.9 s for 36) — the
  census pass dominates; estimated total run: minutes (W=15/17
  nets have O(W²) corner computations; exact wall-clock recorded
  at run time).
- **Teacher facts (elementary, no compute):** T1 pwl3 =
  relu(x1+1) − relu(x1−1) + x2/2 — continuous, exactly CK (2
  walls, constant jumps). T3 fold = |x1| − x2/2 — continuous,
  exactly CK (1 wall). T2 xor4 = DISCONTINUOUS step — NOT
  expressible by continuous PWL at all; DEMOTED to exploratory
  stratum (no pre-registered prediction; descriptive only). T4
  bump = smooth — not PWL; not a CK target.

## Frozen pipeline (verbatim conventions)

Executor: experiments/exp-042-h008-pocket-tilt/run_exp042.py; loads
exp-024's census.py as a library (its registered conventions are
the spec: ARCHS = [[2,2,3,1],[2,3,2,1],[2,4,2,1]]; tasks T1–T4
with TASK_SEED; trained seed rule 1000+100·ti+10·ai+si; random
control random_net(sizes, 7000+10·ai+si); drift gate ≤ 1/16 with
attrition recording; fix_output_bias applied after R.build —
gradient-neutral for this probe but applied for pipeline fidelity).

Census per net (frozen conventions = the 2026-11-20 passes on the
LCG cohort, box adapted to (−2,2)²): on-box segment endpoints per
the boundary scan; corner cuts = pairwise wall intersections
strictly interior (0 < t < 1), sorted, partition into open
subsegments; SLIVER RULE: subsegments shorter than 1/64 are
sampled-breakers (counted, recorded — never silently dropped);
SIDE OFFSET 1/(512·(|a|+|b|)); per-subsegment midpoint gradient
jump j = g⁺ − g⁻ via the pattern-table lookup at the two offset
points (both must lie inside the box, else that subsegment is a
break). Wall classes: DEAD (no sampled nonzero jump), CK-const
(all sampled jumps equal AND nonzero), SHEAF (≥ 2 distinct sampled
nonzero constants). RUNS: merge consecutive equal constants across
non-break subsegments; count nonzero runs. Per net record: (tag,
task, arch, seed, final_mse, drift_f, W, P, per-wall classes,
CK-wall fraction, nonzero-subsegment count, nonzero-run count,
stratum). STRATA (frozen): collapsed (W = 0);
structural-in-pocket (W > 0, all walls CK-const); mixed (some
CK-const, some SHEAF/DEAD; subcategorized by fraction);
out-of-pocket (≥ 1 SHEAF wall).

## Registered predictions + binding bars

Primary comparisons (all on STRUCTURAL in-pocket-ness — collapsed
nets are counted separately and NEVER as in-pocket):

- **BAR-1 (pocket-pull, primary):** structural-in-pocket fraction
  among non-collapsed T1∪T3 trained nets ≥ 2/3, AND strictly
  greater than the random control's structural-in-pocket
  fraction.
- **BAR-2 (teacher differentiation):** BAR-1's fraction strictly
  greater than the non-collapsed T4 fraction. (T4 nets that
  collapse count as collapsed, not out-of-pocket.)
- **BAR-3 (prior-baseline sanity):** the random control's CK-WALL
  fraction < 1/2. If BAR-3 fails, this universe's init prior is
  CK-heavy and ALL tilt statements downgrade to
  universe-relative — falsifier C.

Verdict: pocket-pull CONFIRMED at probe grade iff BAR-1 ∧ BAR-2 ∧
BAR-3. Any other combination = the honest mixture, recorded as
such. Statistical honesty (pre-registered): n is small (≤ 18
positive-stratum instances before collapses); this is a
differential probe, not a powered study — findings feed F-C as
CANDIDATE evidence only, and any FINDING-level claim requires the
second hand.

Falsifiers (pre-registered; firing one is a successful probe):

- **A (no tilt):** non-collapsed T1∪T3 structural-in-pocket
  fraction ≤ the control's — training does not find the pocket
  even when the teacher is in it; sharpens exp-024's registered
  story; H008 parks with the honest negative.
- **B (training-generic tilt):** non-collapsed T4 nets match
  T1∪T3 — the tilt is not teacher-directed; the pocket frame is
  the wrong instrument at this scale.
- **C (universe artifact):** BAR-3 fails — re-scope to
  universe-relative statements; one retest on a different init
  universe is the recorded revival path.

Registered secondaries (reported, no bars): the mse–tilt
correlation within T1∪T3 (does learning quality track
pocket-ness); the "learned" subset report (final_mse < 0.1,
frozen threshold) alongside the all-nets report; the T2/xor4
DESCRIPTIVE stratum (what do step-approximators' walls look like
— either answer is a datum); nonzero-run counts vs control
(sheaf-data size as a secondary tilt metric); the per-arch
breakdown (a0/a1/a2).

## Cost accounting + launch condition (CPU policy, binding)

Retraining: 0.9 s total (measured). Census: minutes estimated;
exact wall-clock recorded at run time. LAUNCH CONDITION: exp-042
takes a serial-queue slot ONLY AFTER the frozen post-queue order
(λ77 → FG-P1b run → λ78 → λ79 → FG-P2) has drained, per the
user's one-job-at-a-time policy; it must NOT jump the queue.
Results: experiments/exp-042-h008-pocket-tilt/results/
exp042-results.json + README layers; findings → H008 dated
updates + F-H strand notes in FRONTIERS.
