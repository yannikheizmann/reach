# P-V41 prereg — trajectory wall-crossing density
# ("computational viscosity", H041 toy leg)

Frozen BEFORE the run (this file committed first). Executor:
`audits/h041-trajectory-viscosity/executor.py`. Record:
`hypotheses/H041-trajectory-wall-crossing-viscosity.md`
(scan-cleared 2026-11-23, SCOPED-NOVEL, sign-REFRAMED — the
binding reframe below).

## Plain-language question (§30 rule 22)

**"When an input moves along a path through the box, how many of
the network's fold walls does it cross per unit distance — and
does TRAINING change that number up or down, compared with
random-parameter nets of the same architecture?"** Goal
property: COMPUTE (the O(walls-crossed) incremental-evaluation
cost constant) + INTERPRETABILITY (a training-shaped geometric
statistic). Scale: toy probe; real-net leg corpus-gated.

## The binding reframe (from the scan; either sign is a result)

Gamba et al. report trained nets have HIGHER region density
along data-anchored paths; Cohan et al. report density
INCREASING along trajectories through training. The probe is a
SIGN-DETECTION measurement at exact toy scale — NEVER a
direction-seeking confirmation. "Trained ⇒ lower viscosity" is
treated as LIKELY FALSIFIED in at least some regimes.

## Universe (frozen assets + declared fresh controls)

- **TR:** exp-024 trained cohort (36; the box-const nets are
  the TRIVIAL class — empty fold set, 0 crossings, pinned).
- **RN:** random-parameter controls, same archs: the 9 frozen
  (seeds 7000-block) + 27 fresh (`CEN.random_net`, seeds
  8000 + 10·ai + si, ai ∈ 0..2, si ∈ 0..8) = 36.
- Constness: the P-D42 certified functional-const test
  (imported, sha-pinned). Nonconst TR vs nonconst RN is the
  comparison; const nets reported as the trivial class.

## Trajectory families (all endpoints on the 1/63 lattice
## inside [−2,2]; exact ℚ throughout; declared PRNG seeds)

- **RW-1:** random walk from (0,0); per step direction
  (r1, r2) uniform over {−1,0,+1}² \ {(0,0)}, step s = 1/63
  per nonzero axis; boundary rule: REFLECT the offending
  component (x → ±4 − x ∓ step form; exact); K = 200 steps;
  seed 11000.
- **RW-8:** same with s = 8/63; seed 12000.
- **SEG:** 200 segments between independent uniform lattice
  points; seed 13000.
- **DATA:** per task, the 300 frozen `make_task` points SNAPPED
  to the nearest 1/63-lattice point (k = clamp(round((x+2)·63),
  0, 252); declared), consecutive pairs = 299 segments. A
  trained net is measured on ITS OWN task's segments; a random
  net on the MEAN over the 4 task sets (declared; per-task
  subtables reported).

**Crossing convention (binding):** a fold line (a, c) is
crossed by segment p→q iff sign(a·p + c) and sign(a·q + c)
STRICTLY differ (endpoints ON a wall never count). Crossing
counts use the FUNCTION-SIDE fold set (`R.build(net)
["region"]["walls"]` — same rule as P-S40; the walking model
routes by the region rep whose walls ARE this set).

**Density:** crossings per unit L1 displacement (exact
Fraction; L2 lengths are irrational — exactness wins; per-step
counts also reported for the RW families).

## Bars (frozen)

- **W-V41 (a training-shaped law):** for ≥1 family in
  {RW-1, RW-8, SEG, DATA}: the pooled trained-vs-random mean
  viscosity difference has |Δ| ≥ (1/4)·V_R, AND the per-arch
  differences (3 archs) are ALL the same sign.
- **K-V41 (the noise/null):** no family meets the bar; the
  viscosity matrix is recorded as the toy-scale boundary datum
  (the strand parks; the real-net leg is corpus-gated).
- **X-V41 (instrument falsifier):** any pin failure (the
  pencil crossing pins below; the const-zero pin; the
  build-skip accounting; P-DET divergence) ⇒ exit 1.

## Controls / pins

- **Pencil crossing pin (CORRECTED pre-commit after the smoke
  caught a parameter-side pencil error — the Grigsby caveat
  demonstrated live):** C-ABS1 (f = 2relu(|x1|−1)+¼) has its
  |x1| kink at x1 = 0 MASKED (f is constant ¼ on (−1,1); the
  outer relu's zero region hides the inner kink), so the
  function-side fold set is EXACTLY {x1 = −1, x1 = +1}
  (2 lines — the machine's answer, verified): segment
  p = (−2 + 10/63, 0) → q = (−2 + 200/63, 0) (x1 from
  −116/63 to 74/63) crosses BOTH ⇒ exactly 2 crossings; the
  segment (−2+10/63, −2+10/63) → (−2+10/63, −2+200/63)
  (parallel to all folds) crosses 0; the segment
  (−1, −2+10/63) → (−2+10/63, −2+10/63) (start exactly ON the
  fold x1 = −1, moving away) crosses 0 (strict-sign
  convention: the on-wall endpoint never counts).
- **Const pin:** every box-const net crosses 0 walls on every
  family (empty fold set).
- **Sign-convention pin:** a segment with an endpoint exactly
  ON a fold line never counts that line.
- **P-DET:** production ×2 byte-identical.
- Hanin–Rolnick scaling: reported as a datum (random viscosity
  vs neuron count), no bar (3 archs is too small a ladder).

## Cost-model datum (reported, no bar)

Per net: mean crossings per RW-1 step (the maximally-correlated
regime) vs `R.ops_net(net)` (the forward-pass op count). At toy
scale walking trivially wins tiny steps — the DATUM is the
viscosity constant itself (the walking model's cost constant),
which is what scales.

## Honesty rails (binding)

1. Sign-detection, never direction-confirmation (the reframe).
2. L1 displacement, not L2 (exactness; declared).
3. The fold-set filter is the function-side object (the
   walking rep routes by it — no parameter-side walls counted).
4. Toy scale only; no streaming-inference claim beyond this
   corpus; the real-net leg is corpus-gated.

## Costs + machine stewardship

Minutes-class (72 R.builds ≈ 55 s at measured per-net cost;
crossing counts trivial; ×2 P-DET). nice 19, direct redirect
`run-output-pv41.txt`, fired AFTER P-S40 lands (one minutes-job
at a time alongside the H035 heavy run). Gate: results-pv41.json
+ report.md + run-output-pv41.txt ≤ 150 lines. Exit 0 clean /
1 registered FAIL / 2 crash (executor-CRASH.txt, no results).

## Imported-machinery pins (sha16, computed at authoring)

- audits/wp-harness-protocol/executor.py: `4c94b6a9390c8a7a`
- experiments/exp-018-exact-rep-efficiency/reps.py:
  `25b56075435dc402`
- audits/h042-function-space-dedup/executor.py:
  `b4ae3890ce45548e` (the certified func-const test)

The executor asserts these at import; drift = exit before any
measurement.
