# exp-024 — the first trained-net scale probe (E2 at trained scale + OQ2's pattern-sharing census)

## §0 Status

**REGISTERED 2026-11-19 (this commit).** census.py is the frozen
registration artifact (all registered literals: teachers, seeds,
training conventions, the random rule, the tie rule, the probe
grid, the census readings, the G-3 count contract 28 + 9·surv +
2). The predictions (§5) are frozen. NO run has occurred yet;
no table below is machine-generated. The standing discipline:
draft → second hand → registration commit → run → records, outputs
preserved verbatim. Unparked 2026-11-19 per the user's binding
portfolio intervention (parked since exp-018/exp-021).

Pre-registration corrections (dated, before and at the second hand):
- 2026-11-19: §5 H-A's proof line cited exp-018's n1 = 2
  specialization (7·h2) for ops_NET; corrected to the general
  ops_NET = 5·h1 + (2·h1+3)·h2 (the inequality still holds for
  every registered architecture; §2's recitation was already
  general and unchanged).
- 2026-11-19 (the second hand, ses_e0d419faaffe…, GLM-5.3#low
  compute-first — verdict NOT-READY, all blocking items
  incorporated): (1) H-A DOWNGRADED from derived to empirical —
  the "W ≤ h1" step is FALSE (machine-verified counterexample
  σ(σ(x₁)+σ(x₂)−1) at [2,2,1,1]: W = 5 > h1 = 2; the correct
  cited bound is M006 Cor 3's W ≤ |Q_H|, too weak to derive the
  claim); explicit per-architecture falsification thresholds
  added. (2) H-D's bounds named exactly (M006 Cor 3; M005 §7
  Thm 2; the gluing accounting). (3) H-B/H-C denominators
  defined over survivors with minimum-count floors and
  seed-extension rules. (4) The rounding tie rule and the exact
  probe-grid spec registered. (5) The G-3 per-net W ≤ |Q_H|
  cross-assert added. The §2 recitations and the computed
  op/byte numerics were verified CLEAN by the second hand
  (#p/ops/bytes at all three architectures; the storage
  boundary).
- 2026-11-19 (the G-1 gate, run PRE-registration per the
  registered order): G-1 PASSES 28/28 — the exp-018 family
  regression exact at all 3 picks (ops/bytes/W/P); both shape
  smokes clean. G-1 EXPOSED A LATENT BUG in the frozen
  exp-018 machinery (finding 100): reps.build's piece terms
  omit the output bias b3, so the REGION rep evaluated
  f − b3 — invisible in exp-018 (all 414 nets b3 = 0),
  fatal for trained nets (b3 ≠ 0 almost surely). The frozen
  exp-018 record is evaluation-constant-only affected = NOT
  affected in any registered number (gluing by term equality
  is shift-invariant; walls/W/P/table/ops/bytes unchanged);
  dated note appended to the exp-018 README. The correction
  is a DATED LAYER in census.py (fix_output_bias, applied
  after build) — the frozen exp-018 files untouched.

## §1 Question, scope, context

exp-018 answered the exact-representation efficiency question at the
CENSUSED SYNTHETIC scale: 414 nets ([2,2,{2,3},1], all
family-parameterized), REGION beats NET on ops 414/414, and storage
wins exactly on the mechanically-detectable boundary
`16·3·(P+W) + 2^W + 8 < 16·#p + 16` (function complexity vs
parameterization). The standing parked threads: (a) does the picture
persist on **trained** (not random, not family-parameterized) nets —
does training push functions toward the "simpler than
parameterization" side of the boundary? (b) OQ2: how close do
realized activation-pattern counts come to 2^m on trained nets, and
is there exploitable sharing (always-on/off gates, repeated
subpatterns, functionally dead units)?

**Scope (honest):** d = 2, single output, three-layer ReLU nets
[2,h1,h2,1] with h1, h2 ≤ 4, a small controlled trained population
(§3) plus a random control population, exact rational arithmetic on
RATIONALIZED nets (§3.4), the exp-018 registered cost models RECITED
VERBATIM (§2, no changes), CPU-first (Apple M1), no asymptotic
claims, conversion cost reported per §2.4 conventions. This is a
SCALE PROBE (trained-net existence + distribution), not a
trained-net THEORY.

## §2 The registered cost models (recited from exp-018 §2, frozen)

- **NET**: `#p = h1·2 + h1 + h2·h1 + h2 + h2 + 1`;
  `ops_NET = h1·5 + h2·(2·h1+1) + 2·h2` (dense worst case);
  `bytes_NET = 16·#p + 16`.
- **REGION**: pieces = glued live-cell components with equal f-term;
  walls = the required distinct lines (orientation-canonicalized);
  `ops_REGION = 5·W + 5`; `bytes_REGION = 16·3·(P+W) + 2^W + 8`.
- **CELLS**: `ops_CELLS = 5·h1 + 5·k_max + 6`;
  `bytes_CELLS = 16·3·(h1 + Σ_s k_s + Σ_s C_s) + 2^h1 + Σ_s 2^{k_s} + 8`.
- **Conversion accounting** (exp-018 §2.4): dim2d-call counts +
  wall-clock seconds, context only.
- **The storage boundary** (exp-018 F-2): per net,
  REGION wins bytes iff `16·3·(P+W) + 2^W + 8 < 16·#p + 16`.

## §3 The universe

### §3.1 Tasks (2-D input, fixed seeds, all exact-rational teachers)

- **T1 pwl3**: a hand-specified 3-piece PWL teacher with rational
  breakpoints (registered literally at registration: the piece terms
  and boundaries as Fractions).
- **T2 xor4**: the 2-bit XOR indicator on quadrant signs (targets
  0/1), the classic non-PWL-alignment stressor.
- **T3 fold**: f* = |x₁| − x₂/2 (a fold-ridge: one genuine crease).
- **T4 bump**: a smooth bump teacher (non-PWL target; tests whether
  PWL wall structure still consolidates).

Train points: n = 300, uniform rational grid-sample in [−2,2]² with
the fixed per-task seed (the e2b `make_task` conventions, registered
literally at registration).

### §3.2 Architectures

[2,2,3,1] (the exp-018 family shape), [2,3,2,1], [2,4,2,1].

### §3.3 Populations

- **TRAINED**: 4 tasks × 3 architectures × 3 seeds = **36 nets**.
  Training: float64 numpy, SGD + momentum (the exp-002b `train_mlp`
  conventions: epochs 400, lr 0.1, mu 0.9, MSE on teacher values),
  seeds fixed and registered.
- **RANDOM (control)**: 3 architectures × 3 seeds = **9 nets**,
  untrained random initializations (weights drawn by a registered
  exact rule: ±k/64 uniform scaled by 1/fan-in, fixed seeds).

### §3.4 Rationalization (the honest trained→exact bridge)

Round every weight/bias to k/256: v_rat = floor(256·v + 1/2)/256
(nearest, ties toward +∞ — the exact tie rule registered per the
second hand, dated 2026-11-19). **Drift gate (G-2)**:
max |f_rat − f_float| over the fixed 64×64 probe grid must be ≤
1/16; failing nets are EXCLUDED and logged (honest attrition,
reported). All downstream objects (reps, walls, patterns) are
computed on the rationalized net. The probe grid (exact spec,
second-hand fix, dated 2026-11-19): the 64×64 points
(−2 + 4i/63, −2 + 4j/63), i, j ∈ {0..63} — endpoints included,
step 4/63 — on [−2,2]².

## §4 The census definitions

- **Structures** (per surviving net): the certified box, per-parent
  live cells, glued pieces, walls — the exp-014/018 machinery
  (§6 gate G-1 covers its generalization), yielding #p, W, P, k_max,
  Σk, ΣC, and the three reps' ops/bytes by the §2 formulas.
- **Pattern census (OQ2)**: the m = h1 + h2 gate lines' arrangement
  on the certified box; R := the number of DISTINCT realized
  activation sign-vectors over the box's cells; always-on/off
  gates (σ constant on the box); duplicate-mask subpatterns
  (identical gate columns across parents); functionally dead units
  (the exp-002b convention: zero contribution to f on the box).
- **Equivalence face (mandatory per net, counted in G-3):** the
  converted REGION rep must evaluate IDENTICALLY to the rationalized
  net on the 64×64 probe grid (the exp-018 `reps.grid_check`
  convention) — a per-net conversion-correctness check; any mismatch
  blocks all of that net's metrics.
- **Comparisons**: trained vs random per architecture for R/2^m,
  dead-unit incidence, and the storage-boundary side.

## §5 PRE-REGISTERED hypotheses (frozen at registration)

- **H-A (ops — EMPIRICAL hypothesis; DOWNGRADED from "derived" by
  the second hand, dated 2026-11-19):** for every surviving net,
  ops_REGION < ops_NET — equivalently W ≤ 5 at [2,2,3,1] and
  [2,3,2,1] (5W+5 < 31 and < 33) and W ≤ 7 at [2,4,2,1]
  (5W+5 < 42). The draft's original derivation ("W ≤ h1, M006
  Thm 1") is FALSE: the second hand (ses_e0d419faaffe…,
  GLM-5.3#low) machine-verified the counterexample
  f = σ(σ(x₁)+σ(x₂)−1) as a [2,2,1,1] net — W = 5 (walls
  x₁=0, x₂=0, x₁=1, x₂=1, x₁+x₂=1) > h1 = 2, with
  ops_REGION = 30 > ops_NET = 17 — and M006 §3 Thm 1 / Cor 3
  actually gives W ≤ |Q_H| = the number of DISTINCT masked-form
  hyperplanes of the WHOLE net (layer-2 forms per parent
  included), a bound far too weak to derive ops wins at these
  sizes. So H-A is empirical: it tests whether TRAINING keeps
  the learned wall count small. FALSIFIED per architecture by
  any surviving net with W ≥ 6 ([2,2,3,1], [2,3,2,1]) or
  W ≥ 8 ([2,4,2,1]). Per-net W reported either way; the
  earlier draft's "cannot falsify" claim is retracted.
- **H-B (storage boundary distribution):** ≥ 50% of TRAINED nets sit
  on the win side of the boundary (REGION bytes < NET bytes). The
  per-net boundary data (P+W vs #p) is the deliverable either way;
  the RANDOM control is predicted to sit mostly on the LOSE side
  (the exp-018 D1 pattern: pieces ≈ parameters). Falsified if the
  trained win-fraction < 50% — then the honest record is "training
  does not simplify below parameterization at this scale".
  DENOMINATOR (second-hand fix, dated 2026-11-19): the fraction is
  over G-2 SURVIVORS, attrition reported; the hypothesis is only
  ANSWERED if survivors ≥ 24 of 36 — beyond that, extend with
  fresh registered seeds before testing (never report a fraction
  over a silently shrunken population).
- **H-C (pattern sharing):** median R/2^m over TRAINED < median
  R/2^m over RANDOM (same architectures). Falsified if medians are
  equal or ordered the other way. Sub-census: ≥ 30% of trained nets
  carry ≥ 1 always-on/off gate; ≥ 50% carry a duplicate-mask
  subpattern; ≥ 30% carry a functionally dead unit (vs ~0% random).
  DENOMINATOR (second-hand fix, dated 2026-11-19): same
  survivors-only rule, answered only if trained survivors ≥ 24/36
  and random survivors ≥ 6/9, extension by fresh seeds otherwise.
- **H-D (law-shape corroboration):** every surviving net must
  satisfy the three exact inequalities below — falsified by any
  violation (the second-hand fix, dated 2026-11-19: the exact
  bounds named, replacing the draft's vague "size-law bounds"
  reference):
  (i) W ≤ |Q_H| — the distinct masked-form hyperplane count of
  the net (M006 §3 Thm 1 / Cor 3, PROVED);
  (ii) per full-dim parent s: cells_s ≤ 1 + k_s + C(k_s, 2), with
  k_s = the distinct nonzero live forms at s (M005 §7 Thm 2,
  PROVED; exp-014: 2814 parent instances, zero violations, TIGHT
  at cells = 7);
  (iii) P ≤ Σ_s cells_s (the gluing accounting, exp-014/M005 §7 —
  pieces are glued live-cell components).

## §6 Machinery gates (pre-run, mandatory)

- **G-1 (generalization + regression):** the exp-018 conversion
  path must be verified GENERIC in (h1, h2) (it was exercised at
  h1 = 2 only). Extend as needed; then the REGRESSION CHECK: the
  generalized path run on 3 exp-018 family nets must reproduce the
  frozen exp-018 outputs EXACTLY (bytes/ops, W, P). Any mismatch
  blocks the run until fixed. The extension is registered (committed)
  before the run.
- **G-2 (drift):** §3.4.
- **G-3 (static audit):** the census script's check count recomputed
  from the written code BEFORE the run; failed runs preserved
  verbatim (-runN-CRASH.txt / -runN-FAILED.txt); no randomness in
  the analysis (seeds only in data generation); PLUS the per-net
  cross-assert W ≤ |Q_H| — the distinct masked-form hyperplane
  count (M006 §3 Cor 3) — as a mandatory consistency check
  (the second-hand addition, dated 2026-11-19; it also guards
  the downgraded H-A's exposure).

## §7 Cost accounting (registered plan)

Per net: dim2d-call count + wall-clock seconds for conversion; the
training wall-clock (float64, context only). Totals reported. CPU
Apple M1. No GPU, no torch.

## §8 Registration plan

Draft (this file) → second hand (the repaired mechanism: a
GLM-5.3#low compute-first audit of the design: the derived H-A
proof, the cost-model recitation vs exp-018 §2, the census
definitions' well-posedness, the gates) → corrections (dated) →
REGISTRATION (commit; predictions frozen) → G-1/G-2 → run →
records (analysis.md, STATE finding, CRITIC unit, cycles bracket).

## §9 Honest limits

- Trained-net scale 36 + 9: a PROBE, not a census; no distributional
  claims beyond the registered medians/fractions.
- Rationalization (k/256) is a registered approximation step; the
  drift bound (≤ 1/16) is checked, and attrition is reported.
- H-A is derived, not empirical; H-B/H-C are genuine hypotheses that
  may FALSIFY — a negative result is recorded with equal weight.
- The scope is d = 2, three layers, widths ≤ 4: no claim about
  deeper/wider trained nets.

## DATED NOTE (2026-11-19 15:06 CET, run-2 IN FLIGHT — a liveness
## diagnostic, appended per the dated-layers discipline; no frozen
## text above edited)

The user asked whether the run is stale. Evidence gathered
non-invasively (the run NOT touched):

1. OS liveness: PID 11101, state R, %CPU 94.9–95.4; cputime
   gained 9.0 s over a 10 s wall sample (256:02 → 256:11);
   monotone since launch: 227:28 (window open) → 245:26 → 256:02.
   Wall elapsed 6:02:32; average CPU ≈ 71% — steady compute, no
   idle, no deadlock wait.
2. STACK SAMPLE (macOS `sample 5`, non-fatal): 4133 samples,
   main thread inside `builtin_all` → generator body →
   `PyNumber_Multiply` → `slot_nb_multiply` → `math_gcd` /
   `_PyLong_GCD` — 2152/4133 samples (52%) on that single path;
   the rest in generic eval bytecode. I.e., the process is
   inside an `all(...)` verification comprehension doing
   exact-Fraction multiplications whose numerators/denominators
   have blown up — the registered heavy-seed Fraction-blowup
   hypothesis, now with stack-level evidence.
3. Output still block-buffered (run-output-run2.txt 0 bytes;
   results-run2.json absent) — expected until completion; NOT
   evidence of staleness.

CONCLUSION: NOT stale — compute-bound legitimate exact
arithmetic, no pathological wait. No registered intervention
criterion applies; the run stands. The honest cost note: the
run is now ~6–10× the 25–40 CPU-min sweep estimate; the §5
census recording will carry this diagnostic (the cost
overrun is DATA — the blowup rate is a property of the heavy
seeds, to be reported, not hidden).

## DATED NOTE (2026-11-19 ~18:10 CET, run-2 KILLED EXTERNALLY —
## attrition record; no frozen text above edited)

run-2 (PID 11101) was killed by an OpenCode server restart —
the harness cancelled its managing shell mid-run ("Command
cancelled because the server restarted"). NOT a code crash and
NOT staleness: the run was live and healthy at every
checkpoint (state R, ~95% CPU, cputime advancing in real time:
227 → 245 → 256 → 302 → 331 → 347 → 366 CPU-min over ~8h07m
wall), and no registered intervention criterion had been met.

COST ACCOUNTING (honest): 366 CPU-min consumed, ZERO data
produced — the registered census.py has no checkpointing (the
single results-run2.json lands at completion, line 742), and
the block-buffered stdout file results/run-output-run2.txt is
0 bytes. Attrition so far: run-1 code crash (preserved
verbatim: census-run1-CRASH.txt + run-output-run1.txt; the
finding-100 output-bias bug + its dated fix); run-2 external
kill (this note).

OPERATIONAL FIX (dated; NO code change — census.py stays
frozen as registered): run-3 launched DETACHED (nohup +
disown from a foreground shell; PID 47778;
`python3 census.py 3` → results/run-output-run3.txt stdout +
results-run3.json at completion) so that a harness restart
cannot kill it through the managing shell's process group.
The liveness-diagnostic protocol (non-invasive ps cputime
sampling) carries over unchanged.

## RUN-3 DATED RESULTS LAYER (2026-11-20; output verbatim in
results/run-output-run3.txt, 27320.1s ≈ 7.6 h CPU; JSON:
results/results-run3.json)

**Landed clean: survivors trained 36/36, random 9/9, attrition 0;
G-1 28/28; machine FAILS 0.** Registered §5 adjudication:

- **H-A FALSIFIED — on ALL THREE architectures.** Registered
  falsifier: any surviving net with W ≥ 6 ([2,2,3,1], [2,3,2,1])
  or W ≥ 8 ([2,4,2,1]). Observed falsifier counts: a0: 6, a1: 4,
  a2: 6. Direct empirical statement: only **20/36 trained nets
  have ops_REGION < ops_NET**. Training does NOT keep the
  learned wall count small at this scale. (Max W observed: 17.)
- **H-B FALSIFIED.** Registered: ≥ 50% of trained survivors on
  the REGION-bytes win side. Observed trained win-fraction
  **0.278** over 36/36 (answered). Random control 0/9 on the lose
  side (as predicted). Honest record per the registered
  language: "training does not simplify below parameterization
  at this scale."
- **H-C CONFIRMED (main), sub-census 2/3, one control
  expectation wrong.** Median R/2^m trained **0.25** < random
  **0.390625** (answered 36/36 and 9/9). Sub-censuses:
  always-on/off ≥ 1: **0.750** ≥ 0.30 ✓; duplicate-mask:
  **0.306** < 0.50 ✗ MISSED (registered prediction failed);
  dead unit ≥ 1: **0.861** ≥ 0.30 ✓. Random controls:
  always-on/off 3/9, duplicate 0/9, dead **5/9** — the "vs ~0%
  random" contrast holds for duplicate-mask but is WRONG for
  dead units (untrained random nets carry them too).
- **H-D CONFIRMED.** 0 violations of (i) W ≤ |Q_H|, (ii)
  cells_s ≤ 1 + k_s + C(k_s, 2), (iii) P ≤ Σ_s cells_s on every
  survivor — the M005/M006/exp-014 size laws hold on TRAINED
  nets.

**Cosmetic anomaly, recorded (census.py frozen, no edit):** the
final line prints "TOTAL checks 436 (expected 435)" — the count
contract check itself PASSED (435 = 435 at assert time; FAILS 0
proves it) and the final print double-counts the contract check
(print's +1). No substantive discrepancy; all 435 real checks
ran, 0 failed.

**Where this leaves the frontier:** the trained-nets hope for
F-A value on OPS and STORAGE is dead at this scale (H-A, H-B);
the PATTERN-SHARING leg survives (H-C: trained nets compress the
R dimension — the region representation shares/collapses pieces
at median 0.25 of the 2^m ceiling vs random 0.39); and the
law-shape bounds are universal (H-D). F-D's "larger-W hunting
ground" is confirmed real (W up to 17 on [2,h,2,1]-class nets).
Second hand (λ75) must adversarially examine: the H-A/H-B
falsification counts (per-arch thresholds W≥6/6/8 re-read
against the run data), the H-C sub-census misses (duplicate-mask
0.306; random dead-units 5/9 — was the "~0% random" expectation
ever registered as a test, or only a gloss?), the drift values
(all ≤ 0.029 — what do they mean for exactness claims?), and
the cosmetic +1 reading.

## Dated layer 2026-11-20 (E-024-audit): SECOND-HAND λ75 ACCEPTED —
## cosmetic-notes record (no registered number is wrong; body above
## preserved verbatim)

The second hand (λ75, session ses_e07d0e50dffeR3GFI9H5qZZpZ7; report
audits/critique-l75-exp024-adjudication.md) verified all six remit
items (falsifier counts {6,4,6} + ops equivalence ops_region =
5W+5 on 36/36; H-B 10/36 = 0.278 over 36/36 with random 0/9; H-C
medians exact 1/4 vs 25/64 with the duplicate-mask MISS honestly
recorded and the "(vs ~0% random)" parenthetical correctly
adjudicated as an unregistered GLOSS (no threshold, no falsifier
clause, no denominator rule) whose empirical wrongness on dead
units (5/9) is already recorded; H-D on 10 independently REBUILT
survivors with the auditor's own |Q_H| loop; drift semantics; the
+1 print mechanism benign with 435 real checks, FAILS 0). The main
agent re-ran the auditor's recompute_json.py first-hand — every
number reproduced. THREE COSMETIC NOTES recorded here (non-blocking):

1. The H-A paragraph's "(Max W observed: 17)" is the RANDOM
   control's maximum; the trained-nets maximum is 15. The wording
   does not distinguish them.
2. The README's "all [drifts] ≤ 0.029" is a 3-dp rounding gloss;
   the exact trained maximum is 0.029419 (≤ 1/16 as claimed
   everywhere it matters; no exactness claim depends on drift —
   grid_check proves rep ≡ rationalized net exactly).
3. The JSON's "counts.checks": 436 carries the same print-side +1
   as the final print; the contract itself compared 435 == 435 and
   PASSED (28 + 9·45 + 2 = 435 real checks; FAILS 0).

Registration consequence: the exp-024 census adjudication (H-A/H-B
falsified, H-C/H-D confirmed, one registered numeric prediction —
duplicate-mask ≥ 0.50 — recorded as MISSED) is now SECOND-HAND-
VERIFIED and registered; the overnight PROVISIONAL status for
exp-024 lifts (GOAL §28 rule 13).
