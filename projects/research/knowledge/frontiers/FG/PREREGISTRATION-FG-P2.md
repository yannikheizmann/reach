# PREREGISTRATION FG-P2 — passive jump-vector identification of the
# wall skeleton (H003 legs P1 + P2; the first probe of the
# statistical-identifiability family)

Written 2026-11-20, BEFORE any run. Binding bars below. Probe-grade
(first-hand execution acceptable; any FINDING-level claim requires
the second hand per the standing regime). Scope statement (binding):
the measured object is the FUNCTION-SIDE wall skeleton ON THE BOX —
lines only, not segment extents (segment carving is declared a
refinement, out of scope here); the wall set considered is
reps.build's arrangement walls restricted to the box, FUNCTIONALITY
defined exactly below. No parameter recovery is attempted or claimed
(Rolnick–Kording own that; see the H003 dated update for the
first-hand-read positioning).

## Preconditions (computed first-hand BEFORE this prereg was frozen;
## machinery read-only, 15.5 s CPU)

Cohort: the frozen exp-037/038 28-net census — fc1.random_net(k) for
k in the frozen NETS list (exp-038's list verbatim), [2,2,2,1],
W1 = I convention, box [−4,4]². Ground truth per net: walls =
reps.build(net)["region"]["walls"] (canonical (a,b,c) line tuples).

- On-box walls (segment intersects the box): 146 total across 28
  nets; 142 classified functional by the exact sampler below
  (4 non-functional: one each in nets 2, 9, 17, 19 — the P1
  negatives; the run's ground-truth phase re-derives these counts
  with the exact corner-split method and THIS frozen sampler output
  is superseded by it if they differ).
- Minimum perpendicular distance between PARALLEL on-box wall pairs:
  1/6 (nets 1 and 4; next smallest 3/5 on net 22). Hence ε = 1/16
  (< 1/12 = d_min/2) is parallel-double-crossing-safe on ALL 28 nets;
  ε = 1/8 and ε = 1/4 are STRESS RUNGS with the pre-registered
  prediction that precision loss concentrates exactly on nets 1 and
  4 (and any other net whose true parallel distance the exact pass
  reveals below the sampler's estimate).
- Estimated total cost: ≈1.07M probe pairs × 2 gradient lookups × ≤7
  wall evaluations each ≈ minutes of CPU; exact wall-clock recorded at
  run time. This is the cheapest registered probe in the window.

## Objective

Single deterministic pass per (net, ε) with ε ∈ {1/4, 1/8, 1/16} and
a cumulative N-ladder N ∈ {50, 100, 200, 400, 800, 1600, 3200, 6400}
(uniform rational probe pairs; the ladder reuses the same stream
incrementally):

1. **Ground-truth phase (per net, exact).** Split each on-box wall's
   segment at its intersections with every other on-box wall; for
   each open subsegment, compare the affine TERMS of the two adjacent
   cells (patterns differing in this wall's bit, evaluated at the
   subsegment midpoint; the reps.build table is the lookup). A wall
   is FUNCTIONAL iff some subsegment's two sides differ; else DEAD.
   Output per net: wall list with functional flags, subsegment
   structure, on-box lengths per wall, corner count. This phase also
   produces the P1 reference table: for each functional wall the
   per-point jump values (see P1), for each dead wall the zero-jump
   confirmation.
2. **Probe phase (per net, per ε, cumulative ladder).** Pinned LCG
   (seed 20261120·1000 + net index) generates pairs: x uniform on
   the rational grid of denominator 2^12 over the box; direction
   (p,q) rational with denominator 64, resampled until (p,q) ≠ (0,0)
   and p² + q² ≤ ε²; the pair is (x, x+(p,q)). RESAMPLE RULE (frozen):
   if either endpoint lies exactly ON any wall line (pattern
   ambiguous under the ≥0 tie convention), discard the pair and
   draw again; record the discard count (expected ≈ 0; a discard
   rate above 1% on any net is itself recorded as an anomaly
   finding). GRADIENT ORACLE (frozen): the exact affine term
   (t0,t1) of the cell containing the point (reps.build table
   lookup; the value-level black-box story is P4's business, not
   this probe's).
3. **Detection + clustering (frozen pipeline).** A pair STRADDLES
   iff g(x) ≠ g(x+(p,q)); jump j = g⁺ − g⁻. Each straddling pair
   votes: normal direction = ±j canonicalized to primitive integer
   direction (exact), crossing interval = the ε-ball around the
   midpoint. Cluster votes by EXACT direction equality first; within
   a direction class, a wall line is DETECTED when ≥2 votes exist
   whose crossing intervals' projections onto the perpendicular
   axis are consistent with a single offset within ε/2 (two votes
   pin the offset strip; vote midpoints must agree within ε). A
   detected line = (direction, offset strip); MATCH to ground truth
   iff a functional wall line lies inside the strip over the whole
   box. Spurious = detected lines matching no functional wall.
4. **Outputs.** Per net, per ε: recall (detected functional walls /
   all functional walls), precision (matched detected lines / all
   detected lines), first-detection index per wall, spurious-line
   census with attributed cause (double-crossing sum vs parallel
   merge vs other), discard counts, wall-clock.

## Frozen predictions (adjudication bars)

- **P1 (lemma check; the only PROOF-ADJACENT leg).** At every
  sampled on-box point of every FUNCTIONAL wall, the two-sided
  gradient difference is nonzero and perpendicular to the wall (rank
  one); at every sampled point of every DEAD wall it is zero. Bar:
  100% on all 28 nets. ANY exception = a FLAW in the elementary
  lemma statement (then: either produce the corrected statement with
  proof sketch or demote P1 to false-as-stated). The kink-cancel
  invisibility prediction (dead walls invisible = canonicity-
  POSITIVE) is part of this bar.
- **P2-recall (the identifiability curve).** The theoretical
  coupon-shape: first-detection of a wall of on-box length ℓ at pair
  budget N follows P ≈ 1 − exp(−N·c·ε·ℓ/A), A = 64, fitted constant
  c reported with CI over walls. Bar: at ε = 1/16 and N = 6400,
  recall = 1 for every functional wall with ℓ ≥ 1/2 on all 28 nets
  (predicted from the shape: N ≈ A/(ε·ℓ)·ln(W/δ), δ = 0.05, gives
  ≈ 6.1·10³ for the worst such wall — the top rung is sized to it).
  REFUTED at this scope if any net has a functional wall class
  systematically undetected at N = 6400, ε = 1/16 (excluding walls
  whose on-box length < 1/2, which are REPORTED, not silently
  dropped — the recall denominator per net lists them separately).
- **P2-precision.** At ε = 1/16: precision = 1 on every net unless a
  spurious line is exhibited and attributed (each such exhibit is a
  finding, not a failure). At ε = 1/8 and 1/4 (stress rungs):
  precision loss is PREDICTED concentrated on nets 1 and 4
  (parallel pairs at distance 1/6 and 1/8 > ε); measure and report.
- **P3-leg (observation only, honestly scoped).** This d=2 probe
  does NOT test the anti-curse claim (P3 needs d-comparison; its
  formal content stays a written dimension-counting argument). What
  IS recorded: N-vs-wall-count/length scaling across the 28 nets,
  the raw material for the P3 argument's constant.
- **Falsifier firing = success** (GOAL §13 + the H003 record's own
  criteria): an exhibited systematic invisibility class, a
  double-crossing spurious family, or a parallel-merge confusion are
  all RESULTS with the same standing as confirmations.

## Registered execution plan

Executor: experiments/exp-041-fg2-jumpvector-skeleton/ (next free
number; official at freezing) — run_fg2.py importing fc1/reps
VERBATIM read-only (the exp-038 import idiom); all arithmetic exact
Fractions; no random module (LCG pinned); output = per-net JSON +
streamed progress log; the full pipeline above in file order;
timeouts none (minutes-scale); single process, nice 19, serial
queue only.

RUN GATING (user CPU policy, binding): launches ONLY in a serial
queue slot after the frozen post-queue order (λ77 → FG-P1b → λ78 →
λ79). No finding is registered from this probe without the second
hand (λ-number at launch).

## Honesty constraints on the report

- The 4 sampler-classified dead walls (nets 2, 9, 17, 19) are
  re-derived by the exact corner-split phase; any sampler/exact
  disagreement is reported as a ground-truth erratum of THIS prereg's
  precondition note, not hidden.
- Walls with no on-box functional subsegment but functional OFF-box
  extent are out of the measured object (box-restricted skeleton —
  the scope line at top); they are counted and reported, not
  dropped silently.
- The grid discretization (2^12) and the rational direction set
  (denominator 64) are declared approximations of the uniform
  measures; the P2-recall bar is stated against THIS discretized
  distribution (the continuous-measure statement is a later
  registration's business).
