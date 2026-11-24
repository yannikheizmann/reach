# PREREGISTRATION H011 — the pocket-directed-regularization intervention
# (DRAFT, lane directory ONLY — NOT the frozen prereg location)

**Status: DRAFT — PROVISIONAL.** Drafted by λ146 (unit 162), a
NON-COMPUTE lane (reading + prose only; no measurements, no training,
no imports of training machinery were performed in drafting). This
file lives in `audits/lambda146-h011-prereg/` deliberately:
`knowledge/frontiers/FH/` is reserved for ADJUDICATED frozen preregs.
The orchestrator promotes it (possibly amended) at adjudication; the
FIRING DECISION (whether the registered run happens at all, and where
in the queue) is the orchestrator's, per the λ143 register's ruling.
Every bar below is pre-committed BOTH WAYS; no unidirectional bets.

Hypothesis record: `hypotheses/H011-pocket-directed-regularization.md`
(read in full at drafting; its design-risk paragraph — the exact
census is NOT differentiable, so the penalty needs a SURROGATE, and
surrogate drift is the experiment's central threat — is this
document's organizing constraint). Conditional branch inherited: the
exp-042 outcome (H008, adjudicated through λ138) is the **no-tilt
branch** — BAR-1 measures 2/14 on non-collapsed T1∪T3, far below the
≥2/3 leg; the honest mixture; H008 parked. The seed record's own
words govern the prior: *"H011's prior weakens but does not die: an
intervention can work without a natural tilt (the pocket may still
be reachable by steering even if SGD does not drift there), and the
T1–T3/T4 differential survives as the built-in control."*

Instrument authority (pinned first-hand at drafting):
`audits/lambda138-exp042-trueclasses/` — `l138_battery.py` (the exact
sampling-free second-difference test) + the report's orchestrator
ACCEPT adjudication (two independent routes agree; registrable
outputs are AUTHORITY). Form template:
`knowledge/frontiers/FH/PREREGISTRATION-H008-EXP042.md` (strata
definitions, bar structure, both-way falsifiability, cost accounting
+ launch condition — inherited verbatim where marked). Substrate
spec: `experiments/exp-024-trained-net-scale-probe/census.py`, READ
as a library spec (not imported by this lane). Byte conventions:
the exp-039/λ112 FG-P1 accounting (`audits/lambda112-bytes-sc1-census/
report.md`, §"The object" + the FROZEN SERIALIZATION CONVENTION).

Executor (at firing, named now): `experiments/exp-055-h011-pocket-
steer/run_exp055.py`, loading exp-024's census.py as a library — the
registered replay/init machinery per the λ138 precedent. The
PRODUCTION-PATH BATTERY LAW (CRITIC-PROTOCOL, dated 2026-11-21,
BINDING) applies at executor bring-up: the self-test battery must
exercise the production write + call paths end-to-end, and this
mandate is carried at freeze time here (not grandfathered).

## §1 — Scope and the question (binding)

Measured object: the effect of a FROZEN differentiable surrogate
penalty on jump non-constancy (pocket-landing, fit cost, canonical
byte counts) over the exp-024 training universe REPRODUCED: tasks
T1 pwl3 / T2 xor4 / T3 fold / T4 bump (TASK_SEED 101/202/303/404),
architectures a0/a1/a2 = [2,2,3,1]/[2,3,2,1]/[2,4,2,1], the
registered seed rule, 3 seeds per cell. No claims about other
scales, architectures, or tasks: the scope is this frozen universe,
probe grade, CANDIDATE evidence only.

The question, in the seed record's words: *add a training-time
penalty on jump NON-constancy across walls. Do trained nets land
in-pocket more often? At what fit cost? With what canonical byte
counts?*

## §2 — The arms (frozen)

Three arms over the SAME 36 cells (4 tasks × 3 archs × 3 seeds;
seed = 1000 + 100·ti + 10·ai + si, the exp-024 rule — the SAME
per-cell seed in every arm, so arms share init and are
pairwise-comparable cell by cell):

- **ARM-C (control, β = 0):** exp-024's `train_mlp` conventions
  VERBATIM (full-batch SGD + momentum, epochs 400, lr 0.1, mu 0.9,
  init W ~ N(0, 0.8), b ~ N(0, 0.5), LINEAR output, float64 MSE on
  teacher values, X = make_task(task, 300, TASK_SEED[task])).
  The control arm IS the exp-024 cohort by construction.
- **ARM-L (dose-lo, β = 0.01)** and **ARM-H (dose-hi, β = 0.1):**
  identical training with the surrogate penalty of §3 added to the
  loss under the §3 weight schedule.

Total: 108 trained nets. The intervention arm for the primary bars
is **ARM-H**; ARM-L exists for the P1 dose-response leg (§4.3) and
is descope-able first (§7).

**F0 reproduction gate (binding, runs FIRST in the registered run):**
ARM-C must reproduce exp-024 `results-run3.json` per net —
`final_mse` byte-exact (float64 equality, the λ138 replay
convention), and after rationalization (the frozen 1/256 tie rule
`floor(256·v+1/2)/256`) + the G-2 drift gate (max |f_rat − f_float|
on the registered 64×64 probe grid ≤ 1/16, attrition recorded,
never silently dropped) + `fix_output_bias` + `R.build`: W, P, and
`bytes_region` byte-exact per surviving net, and the per-wall TRUE
classes byte-exact against `l138-trueclasses.json`. ANY divergence:
STOP, investigate, record — never proceed on a divergent substrate.
(The control's expected stratum profile is therefore KNOWN at freeze
time: sip 2/14 on non-collapsed T1∪T3 — the λ138 authority.)

## §3 — The surrogate (FROZEN definition; the exact census is NOT
## differentiable — this is the declared proxy)

**Candidate wall set.** The h1 first-layer hyperplanes of the
current float net, H_i = {x : a_i·x + b_i·y + c_i = 0} with
(a_i, b_i) = W1[i] and **c_i = b1[i] — the unit's bias** (the
λ138/λ94 wall-line convention; geometry conventions are pinned from
emission code, never memory). The first-layer lines are the only
DIFFERENTIABLY-PARAMETRIZED, identity-stable anchor set; crease
lines are NOT anchored. **Declared gap (drift source #1, ranked in
the memo):** sheaf structure living on crease lines is invisible to
this surrogate.

**Geometry (float mirror of the λ138 conventions, recomputed every
epoch from the current parameters, then held CONSTANT in the
backward pass — a stop-gradient on all geometry; gradients flow only
through the function evaluations):**

- On-box segment: H_i clipped to the **[−4, 4]² box** (the λ138
  classification box — the surrogate steers exactly where the
  instrument reads; declared: the data live in (−2,2)², so the
  penalty pulls constancy on a box strictly larger than the data
  support, by design). No on-box segment → the wall is skipped
  (count recorded).
- Corner cuts: pairwise intersections with the OTHER candidate lines
  strictly interior to the segment (0 < t < 1), sorted; partition
  into open subsegments (float mirror of `seg_partition`).
- Sampling grid: per open subsegment, **S = 4** equally spaced
  interior points, t = 1/5, 2/5, 3/5, 4/5 (detached).
- Safe ε per sample: ε = (nearest perpendicular crossing distance
  to another candidate line)/4 — the λ138 safe-ε rule (crossing/4,
  strictly below half) — additionally capped to keep m ± ε·(a_i,b_i)
  inside the box (the λ138 certified-cap rule). Float mirror of
  `eps_at`. **Declared noise (drift source #3):** during training the
  COMPLETE wall inventory is unknown (creases unrecorded), so an
  ε-neighborhood can cross an unrecorded crease and mix jumps — the
  validation bar of §4 is the guard exactly against this.

**Jump estimate per sample** (all float64, through the same training
forward pass, differentiable): with n̂ = (a_i, b_i), n2 = a_i² + b_i²,
m the sample point,

    sd_k = f(m + ε·n̂) + f(m − ε·n̂) − 2·f(m),
    lam_k = sd_k / (ε·n2)          — the λ138 lam convention.

**Fired-only soft masking** (the exact CK-const rule is FIRED-ONLY —
dead subsegments do not break constancy; a hard mask would kill
gradients, so the frozen soft form is):

    w_k = lam_k² / (lam_k² + δ²),   δ = 1e-4 (pinned).

**Per-wall soft-fired non-constancy:** with μ_i = Σ w_k·lam_k /
Σ w_k over the wall's samples,

    V_i = Σ w_k·(lam_k − μ_i)² / Σ w_k        if Σ w_k ≥ 1e-6,
    V_i = 0                                    otherwise (dead wall,
                                               unpenalized — matches
                                               the fired-only spirit).

**The penalty and schedule (frozen):**

    Penalty(θ) = (1/h1) · Σ_i V_i(θ)
    L(θ) = MSE(θ) + β(t) · Penalty(θ)
    β(t) = 0            for epoch t < 100
    β(t) = β_arm·(t−100)/100   for 100 ≤ t < 200   (linear ramp)
    β(t) = β_arm        for t ≥ 200               (held to epoch 400)

β_arm ∈ {0, 0.01, 0.1} per §2. Arms are bit-identical for epochs
0–99 (same seed, init, data, and zero penalty): divergence begins
exactly at the intervention onset — the paired design's anchor.
RNG discipline (binding): the surrogate computation draws NO random
numbers; the RNG stream is consumed exactly as `train_mlp` consumes
it, so ARM-C is `train_mlp` bit-exact (asserted by F0). Dose values
are pinned judgment calls, declared as such: at these scales MSE
converges to 0.004–1.04 and wall jumps λ to O(0.1–2) (λ138's exact
values), so β = 0.1 holds the penalty contribution comparable to
the fit term and 0.01 is the 10× dose step; P1's dose-response leg
measures whether the coupling exists at all.

**Non-vacuity clause (from the seed record):** the pocket verdict
requires walls PRESENT and jumps CONSTANT — the structural-in-pocket
stratum (W > 0, all walls CK-const) already excludes collapsed nets,
and the over-steering guard of §6.1 separates the vacuous outcome.

## §4 — The freeze discipline (binding order of readings)

### §4.1 BAR-SV — the surrogate-validation bar (read FIRST)

The trained-with-surrogate nets' EXACT non-constancy — measured by
the λ138 instrument, never by the surrogate's own numbers — must
actually fall vs the control. Exact non-constancy per net:

    SHEAF-frac(net) = (# TRUE-SHEAF walls) / (# TRUE-functional walls),
    TRUE-functional = {CK-const, SHEAF} on the ±4 box
    (OFFBOX / NO-SEG / DEAD excluded from the denominator — the λ138
    convention; OFFBOX walls never count as CK).

**BAR-SV PASSES iff BOTH legs hold:**
(i) pooled: mean SHEAF-frac over ARM-H nets with ≥1 functional wall
< the same mean over ARM-C (all tasks pooled);
(ii) paired: among the (task, arch, seed) cells where BOTH arms'
nets have ≥1 functional wall, a STRICT majority have
SHEAF-frac(ARM-H) ≤ SHEAF-frac(ARM-C).
Small-n honesty: if the comparable paired-cell count < 8, leg (ii)
is UNANSWERABLE and reported as such; BAR-SV then reads on leg (i)
alone, declared.

**Pre-committed outcomes (both ways):**
- PASS → the surrogate is VALID at this scope; the §6 bars may read.
- FAIL → **the DRIFT GUARD fires**: the experiment reports the
  surrogate as NON-VALID, NO pocket-landing claim is made, all
  measurements are still reported descriptively, and the verdict is
  the honest instrument-failure negative (the seed record's own park
  rule). BAR-STEER/BAR-NO-STEER are NOT adjudicated on a failed
  BAR-SV.

### §4.2 The drift guard (declared above; restated as the
experiment's central threat)

The surrogate–instrument gap has five ranked sources (the memo ranks
them): (#1) crease-line invisibility; (#2) soft- vs fired-only
masking mismatch (δ = 1e-4 pinned); (#3) unrecorded-crease ε-mixing
during training; (#4) the float-to-exact gap — steering happens in
float64, the instrument reads the 1/256-rationalized net, and a
near-CK float wall can read SHEAF after rationalization (the G-2
drift gate bounds but does not eliminate this); (#5) the
[−4,4]²-penalty vs (−2,2)²-data support asymmetry (by design,
declared). The guard is BAR-SV — the exact instrument, not the
surrogate, arbitrates validity.

### §4.3 P1 dose-response (the seed record's flatline rule)

Across β ∈ {0, 0.01, 0.1}: report SHEAF-frac and the sip rate per
arm. Monotone-ish coupling (rate(0) not exceeded by both dose arms
in the wrong direction, with ARM-H ≤ ARM-L ≤ ARM-C on SHEAF-frac
counted as clean support) is reported as P1 support; a FLATLINE —
ARM-H ≈ ARM-L ≈ ARM-C on BOTH the exact SHEAF-frac and the sip rate
— is the seed record's instrument failure (the surrogate does not
couple to the exact structure), parked honestly. ARM-L's sip rate
is descriptive; no bar reads on it alone.

## §5 — The outcome measurements (all instrument-pinned)

### §5.1 Pocket-landing (the λ138 exact second-difference route)

Per net (each arm): rationalize (frozen 1/256 tie rule) → G-2 drift
gate (≤ 1/16, attrition recorded) → `fix_output_bias` → `R.build`
→ the certified box M + the certified wall inventory (the rep's
emitted lines, a·x + b·y + c = 0, read from the emission code) →
per wall the λ138 test VERBATIM: corner-cut partition of the on-box
segment (strictly interior pairwise intersections), one midpoint per
open subsegment, safe ε = crossing/4 capped inside the box, exact
Fractions ONLY (no floats in the decision path), sd =
f(m+εn̂)+f(m−εn̂)−2f(m) via `R.net_eval` on the rationalized net,
**lam = sd/(ε·n2)**, classification on the **±4 box** with the
MODEL S uniform OFFBOX rule (no ±4 segment → test along the
certified-box segment; fires → OFFBOX, never → NO-SEG), CK-const ⟺
all FIRED subsegments share one λ (fired-only), SHEAF ⟺ ≥2 distinct
fired λ, DEAD = never fires. ε-robustness falsifier inherited: the
whole classification re-run at ε = crossing/8 must be identical.

Reported rates (exact counts, both conventions, no others):
- **wall-level:** CK-frac = #CK-const / #ALL walls (BAR-3's
  convention) primary; #CK-const / #functional secondary.
- **net-level:** the frozen exp-042 STRATA applied to TRUE classes
  verbatim (collapsed W=0 / structural-in-pocket W>0 all-CK / mixed /
  out-of-pocket ≥1 SHEAF / functional-affine; reading A on-box
  primary per λ138 L2). **Pocket-landing rate = sip fraction among
  NON-COLLAPSED nets** per task stratum (BAR-1's convention);
  collapsed nets NEVER count as in-pocket. Pocket flat cells
  (zero-gradient arrangement cells by exact evaluation, the λ138 L2
  route) reported as a secondary.

### §5.2 Fit cost

`final_mse` per the registered float64 convention on the FROZEN task
sets: `float(mean((f_float(Ws,bs,X) − y)²))`, X = the 300-point
make_task set with the registered TASK_SEED — the value F0
byte-matches for ARM-C. The G-2 drift_f recorded per net.

### §5.3 Canonical byte counts (the exp-039/λ112 FG-P1 conventions)

- **bytes_region** — the registered exp-018 region model over the
  net's own frozen rep: `16·3·(#pieces + #walls) + 2^#walls + 8`
  (reps.py, pinned first-hand; cross-asserted against
  `my_bytes_region` per the census contract).
- **bytes_SC1** — the CANONICAL byte count: the λ112 FING-SC1
  serialization verbatim: `SC1:<netid>|<M>|<LINES>|<AFFINE>|<HINGES>|
  <FLATS>`, UTF-8 length, the frozen rep's own sorted line order,
  the λ103 generator rule (strict valid 3-term maxes, canon_key
  order, SC1-normalize by κ), k ≥ 4 flats carrying δ_F = k−2
  star-convention generators FLAGGED, exact-Fraction coefficient
  solve at cell vertices + centroids on the certified box. A net
  whose expansion fails its exact f-equality verification is
  recorded SC1-FAILED (count reported; excluded from the byte bar —
  never silently dropped).
- **bytes_par** = 16·(#params) + 16, context only.
- Collapsed nets (W=0): the affine-only form (empty HINGES/FLATS);
  byte bars read on NON-COLLAPSED nets.

## §6 — The pre-committed bars (two-way; no unidirectional bets)

Primary stratum: **non-collapsed T1∪T3** (the CK-teacher tasks —
where steering has an in-pocket target), 18 cells per arm minus
collapses. Control values KNOWN at freeze time from the λ138
authority: sip 2/14, and ARM-C is the exp-042 cohort.

### §6.1 BAR-STEER / BAR-NO-STEER (pocket-landing)

**BAR-STEER fires iff ALL of:**
(a) BAR-SV PASSED (§4.1 — the gate; without it no landing claim);
(b) sip fraction among non-collapsed T1∪T3 ARM-H nets **≥ 1/2**
(the seed record's own P2 bar: "≥ 50% in-pocket");
(c) strictly greater than ARM-C's measured 2/14;
(d) the OVER-STEERING GUARD holds: ARM-H's collapsed fraction on
T1∪T3 ≤ 1/2 (steering into 0-wall trivial vacuity is a distinct
negative, not a landing).
**BAR-NO-STEER (the honest negatives, reported DISTINCTLY):**
- *valid-surrogate-no-steer:* BAR-SV passed but (b) or (c) fails —
  the surrogate couples to non-constancy yet the pocket is
  training-unreachable even when steered (sharpens exp-042's story:
  the pocket repels not just natural training but directed
  pressure);
- *surrogate-non-valid:* BAR-SV failed first — the drift-guard
  negative of §4.1 (instrument failure, no landing claim);
- *over-steered:* (d) fails — the penalty collapses walls instead
  of canonizing them (the seed record's expected failure case).
Each is a registrable negative; none is a failed experiment.

### §6.2 The fit-cost band (any steering claim stands only inside it)

Pooled per arm over the 18 T1∪T3 cells: pooled_mse = Σ_cells
final_mse. **The band HOLDS iff:**
(i) pooled_mse(ARM-H, T1∪T3) ≤ 1.10 × pooled_mse(ARM-C, T1∪T3)
(the seed record's "≤ 10% fit cost"); AND
(ii) at most 3 of the 18 paired T1∪T3 cells have
final_mse(ARM-H) > 2 × final_mse(ARM-C) (the catastrophic-degradation
guard).
**Pre-committed both ways:** band HOLDS + BAR-STEER fires ⟹
INTERVENTION WORKS at this scope (the P2 frontier point). Band FAILS
+ BAR-STEER would-have-fired ⟹ "steering moves the rate but at
out-of-band fit cost" — the trade-off negative; the rate measurement
is reported but NO intervention-works claim is made. Per-cell
paired ratios r = mse_H/mse_C reported in full (median included,
descriptively).

### §6.3 The byte bar (the canonicity dividend)

Among paired non-collapsed T1∪T3 cells (both arms' nets non-collapsed):
**BYTE-DIVIDEND fires iff BOTH:**
(i) median bytes_SC1 over ARM-H's non-collapsed T1∪T3 nets <
   median over ARM-C's;
(ii) a STRICT majority of the paired cells have
bytes_SC1(ARM-H) < bytes_SC1(ARM-C).
**BYTE-NO-DIVIDEND:** either leg fails — canonicity without
compactness, the honest negative (the steered nets land in-pocket
but their canonical forms are not cheaper — the storage payoff
absent). bytes_region reported under the same two legs,
SECONDARY (bar reads on bytes_SC1; both conventions reported to
avoid convention-shopping, the λ138 BAR-3 discipline).

### §6.4 Registered secondaries (reported, no bars)

The T1–T3 vs T4 differential (the built-in control: ARM-H's sip rate
on non-collapsed T4 — expected 0; "if even T1–T3 resist steering,
the intervention is dead at this scope" reads on §6.1, this
secondary records the differential); the T2/xor4 exploratory
stratum (descriptive, per the exp-042 demotion); wall counts W per
arm (does steering change W); collapse counts per arm per task;
SHEAF-frac per arm per task; the mse–tilt correlation within T1∪T3;
the per-arch breakdown (a0/a1/a2); pocket flat-cell counts.

## §7 — Cost + ceiling (CPU policy, binding)

First-hand anchors (read from the records at drafting; the
dominant term is the exact census stack, not training):
- training: 0.0264 s/net mean, 0.95 s/36 (exp-024 measured); with
  per-epoch surrogate recompute estimated ≤ 2× forward work
  ⟹ ~0.06 s/net — declared estimate, measured at run;
- R.build (`sec_convert`): **148.7 s mean, 4,046 s max** over the
  36 exp-024 trained nets — THE dominant per-net cost, with a
  declared W-tail risk (steering may raise W);
- λ138 classification: 1.6 s for all 45 nets (~0.04 s/net);
- bytes_SC1 (λ112 route): 19.0 s for 28 nets (~0.7 s/net);
- census extras (`sec_census`): ~1 s/net.

Cohort: 108 nets. **Projection: 108 × ~150 s ≈ 16,200 s ≈ 270
CPU-min (≈ 4.6 CPU-h) mean-anchored**, single process, nice 19, one
HOURS-scale serial slot (the exp-024/exp-042 census class — heavier
than minutes-scale; comparable to exp-042's realized 411 CPU-min).
**CEILING: 540 CPU-min (2× the mean-anchored projection).** At the
ceiling the experiment DESCOPE-DECLARES on the pre-committed ladder:
(1) drop the exploratory strata (T2/T4 cells — descriptive only);
(2) if still over, drop ARM-L (P1 then answered by the ARM-H vs
ARM-C pair alone, declared as a descoped dose-response). The
primary bars (§4.1, §6.1–6.3 on T1∪T3 ARM-H vs ARM-C) are answered
before any descope bite. Exact wall-clock recorded at run time.

## §8 — Dependency screen + launch condition

Re-verified against the STATE.md tail at drafting time (the
λ146 firing entry): in flight — λ144 (exp-043 second hand: a
code-diff/audit lane), λ145 (C-1 LAZY-S: compile/ops probe over the
BUILT corpus), exp-044 (H010 AIT byte-frequency bridge: an
entropy/byte join over exp-039 artifacts). Queued minutes slots —
C-3 C-Δ (stored reader-pair chains), C-2 FUNC-STREAM (κ_v-reduced
canonical stream over stored substrates), C-4 TRI-NOTION (flat-notion
lattice over the stored 8,821 denominator), C-6 REGIME-KEY (regime
map over stored columns). Serial queue behind exp-044 — exp-045
(H009), exp-046 (H012), exp-047 (FC-P4), chirotope (CE-B), exp-048
(H004 — a REPRESENTATION surrogate, no training-time penalty),
exp-053 (canonicity probe; the λ143 register already declared its
distinction from C-4), exp-054 (H016 trained differential — a
MEASUREMENT over trained nets, not an intervention). **Screen
verdict: NOTHING queued or in flight performs a training-time
jump-constancy (or any pocket-directed) regularization
intervention** — confirming the λ143 register's own screen. H011 is
the only record with this object (H002/H004 "surrogates" are
representation surrogates; H016 mentions no steering). LAUNCH
CONDITION (inherited from the exp-042 prereg template): the run
takes a serial slot ONLY by the orchestrator's firing decision, in
the declared queue order — it must NOT jump the queue; H009's
checkpoint-census substrate note (H011's seed record) is mooted by
this prereg's self-contained pipeline.

## §9 — Statistical honesty + grade (binding)

n is small by construction: 18 T1∪T3 cells per arm before
collapses (the control's non-collapsed count is 14, known at freeze
time). ALL rates are reported as EXACT COUNTS (x/y) with the
declared denominators; NO p-values, NO confidence intervals, NO
inferential elevation — the λ137 CANDIDATE-grade precedent
("trained-side n ≤ 9 per cell — all rates exact counts, no
inferential elevation"). Probe grade, first-hand execution
acceptable; the result feeds the portfolio as CANDIDATE evidence
only; any FINDING-level claim requires the second hand per the
standing §28 regime. Both-way falsifiability: every bar in §4–§6
has a pre-committed negative outcome that is itself a registrable
result; the verdict clause table:

| reading | verdict |
|---|---|
| BAR-SV pass ∧ §6.1 ∧ band ∧ byte bar | INTERVENTION WORKS at this scope (CANDIDATE) |
| BAR-SV pass ∧ §6.1 ∧ band fails | steering at out-of-band cost (trade-off negative) |
| BAR-SV pass ∧ no-steer | pocket training-unreachable under directed pressure |
| BAR-SV fail (flatline or no fall) | SURROGATE NON-VALID — instrument failure, the drift-guard negative |
| over-steering guard fails | steered into vacuity — the collapse negative |

No other verdict is admissible; any mixed reading is reported as
the honest mixture (the exp-042 precedent).

## §10 — Falsifiers (lane-level, inherited + this experiment's)

- F0 divergence (§2): STOP + record; never proceed on a divergent
  substrate or instrument.
- ε-robustness KILL (§5.1): any net whose λ138 classes differ at
  ε = crossing/8.
- Float KILL (§5.1): any float in the classification decision path.
- RNG-discipline KILL: ARM-C not bit-exact vs train_mlp ⟹ the
  surrogate perturbed the RNG stream — STOP, fix, re-run.
- SC1-verification failure beyond recording: any SC1 expansion
  whose exact f-equality check fails is SC1-FAILED (recorded,
  excluded, counted) — a silent use of an unverified expansion is
  a KILL.

---

## PROMOTION + ORCHESTRATOR ADJUDICATION LAYER (2026-11-22, early hours): PROMOTED to the frozen prereg location as EXP-055 — the draft verified, the memo's condition GRANTED, FIRE at the serial-queue TAIL

1. **Load-bearing pins verified first-hand by the orchestrator**:
   (i) the §7 cost projection's source figures reproduce
   EXACTLY — sec_convert over the 36 exp-024 trained nets:
   mean 148.7 s, max 4,046 s (recomputed from
   results/results-run3.json; the 108-net × ~150 s ≈ 270
   CPU-min projection follows); (ii) the λ138 instrument
   conventions match the emission code exactly — eps =
   nearest-crossing/4 (EPS 1/4, "< half"), lam =
   sd/(eps·(a²+b²)), the ±4 census box (l138_battery.py lines
   95–96, 17–18); (iii) the 36-cell arithmetic (4 tasks × 3
   archs × 3 seeds) verified against the results-run3 row
   keys; (iv) the F0 reproduction gate's two targets exist and
   are the adjudicated authorities (results-run3.json;
   l138-trueclasses.json); (v) the 2/14 known rate is the
   orchestrator's own exp-042 adjudication.
2. **THE MEMO'S CONDITION GRANTED — BAR-SV IS A HARD GATE
   (binding)**: the surrogate-validation bar runs FIRST and
   reads the EXACT λ138 instrument; its failure fires the
   drift guard — the surrogate is reported non-valid and NO
   pocket-landing claim is made. Without this gate the
   experiment's central threat (crease-line invisibility — a
   valid-coupling-but-no-steer outcome laundered as ambiguous)
   is unguarded. The gate stays exactly as drafted; any
   executor-side weakening of §4.1 is a bar-logic violation.
3. **THE FIRING DECISION: FIRE — at the serial-queue TAIL
   (after exp-054), never jumping.** The reasoning (accepting
   the memo's): (a) decisive both ways — every bar carries a
   pre-committed registrable negative; (b) the cost is one
   moderate hours-scale slot (270 CPU-min mean / 540 ceiling,
   comparable to exp-042's realized 411); (c) the positive
   payoff is the goal's own success-criterion leg — trained
   nets canonical AND compact by construction — which nothing
   else queued or posed touches; (d) the negative is
   informative (the pocket repels even directed pressure,
   sharpening exp-042's repeller reading); (e) the drift-risk
   ranking is honest, with the HIGH crease-line risk named as
   the most likely cause of the valid-coupling-but-no-steer
   outcome — and BAR-SV's failure mode would itself be an
   honest instrument finding, not wasted compute.
4. **Scope riders recorded**: the experiment inherits the
   seed record's dose-response flatline park rule; the
   float-to-exact gap is bounded by the G-2 drift gate
   (≤ 1/16), not eliminated; the small-n discipline
   (CANDIDATE-grade language, no inferential elevation) binds
   at the declared 36-cell × 3-arm cohort; both columns of any
   byte claim follow the exp-018/λ112 pinned conventions with
   the SC1-FAILED path recorded.

Frozen here. The registered run happens when the serial queue's
heavy slot reaches exp-055, per the frozen queue order.
