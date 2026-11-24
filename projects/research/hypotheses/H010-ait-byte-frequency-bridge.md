# H010 — Is the ensemble's measure biased toward what our
# representation stores cheaply? log₂ P(func class) vs canonical
# byte models on the frozen 10k ensemble (the AIT bridge)

Status: **embryonic** (exploratory per GOAL.md §18 — not a research
result). Provenance: research-agent-originated 2026-11-20, evening
— promoted from H008's deferred P4 AIT-bridge leg (registered
candidate there, deliberately unspent) to its own record per the
user's parallel-creative-work directive. Family: **algorithmic
information theory / information-theoretic** — OUTSIDE the
exact-representation family (its INSTRUMENT is exact; its QUESTION
is not). §28 rule 14: second new-family record this evening.

## Central insight

1805.08522 (Dingle–Louis, READ FIRST-HAND for H008) shows the
parameter-function map is exponentially biased toward simple
functions — P(f) ≲ 2^−(a·K̃(f)+b) — verified on Boolean nets with
LZ complexity as K̃, with parameter-free Zipf rank fits. The
Neural Redshift (arXiv:2403.02241) extends the bias finding to
CONTINUOUS-input nets — but its complexity measures are computed
on GRID EVALUATIONS (Fourier/Chebyshev/LZ of sampled outputs):
discretized proxies, never exact representations.

The unclaimed instrument: on our frozen 10k exact ensemble
(E-FD-027-d, seed 20261120) we hold BOTH sides EXACTLY:

- (a) P(func class) = empirical func_key class frequencies
  (exp-039's H(func) machinery — already computed);
- (b) canonical byte models per class representative —
  bytes_region (reps.byte_region), bytes_dag / bytes_dag8
  (run_fd27's exact-rational models) — same-func ⟹ same function
  ⟹ same function-side byte counts, so ONE representative per
  class suffices.

The coding-theorem question on the exact axis: does

    log₂ P(class)  ≈  −(a·bytes(class) + b)     (linear in bytes)

i.e., do the classes the parameter measure FAVORS coincide with
the ones our canonical representation stores CHEAPLY?

Why this matters to the programme (not a bare correlation): if the
measure-favored classes are the cheap-byte classes, the
representation is COMPATIBLE with the natural measure — the
storage-efficiency goal aligns with what nets a priori realize,
and the pocket (the cheapest stratum) is where the prior already
lives. If P is uncorrelated (or anti-correlated) with canonical
bytes, the storage format FIGHTS the measure — a scoped negative
datum that redirects which byte model the storage thread
optimizes.

## The claim family (each needs its own status)

- **P1 (Zipf check).** Frequency-vs-rank of func classes over
  the ensemble (the exact-continuous analog of 1805.08522 Fig 1a)
  — a pure JOIN against exp-039's keys, no new ensemble compute.
- **P2 (the bridge regression).** log₂ P(class) vs each byte
  model over the top-M classes by probability mass (M frozen at
  prereg, e.g. 100): slope, sign, Spearman ρ, R²; per-model
  comparison (region vs dag vs dag8). Frozen bar (at prereg):
  support = ρ ≤ −0.5 (p < 0.01) on the top-M set for ≥ 1 model;
  refuted = no model clears it.
- **P3 (strata decomposition + control).** The ensemble's named
  degeneracy strata could confound (LCG grid artifacts, not map
  bias): per-stratum regression + a shuffle control (bytes
  permuted within strata) — the correlation must survive the
  control to count as map bias rather than grid structure.

## Cheapest test (decisive, minutes-scale, machinery-only)

Join exp-039's per-net func_keys (class frequencies) with a
top-M byte-model pass: one representative net per top class
through reps.byte_region + run_fd27's dag models (seconds each).
Offline regression + Zipf fit. queue-bound per the CPU policy.

---

## DATED UPDATE 2026-11-20 (evening, same day): P1/P2 SLICE SMOKE
## — instruments validate bit-exactly; design-variance question
## answered; preview points cheap-bytes-ward (no significance)

Sanctioned seconds-scale probe (40.1 s, nice 19, serial queue
untouched): audits/scratch-h010-zipf-smoke/probe.py — first 300
nets of the SAME frozen ensemble stream, keys identical to
fg_p1_entropy.py's convention. Results:

- **Instrument validation:** H(func) slice = 7.3365 — EXACTLY the
  H007 smoke's value (same key convention, same skips 5/300
  AssertionError, recorded). The P1 join will reproduce FG-P1's
  aggregates.
- **P1 Zipf slice:** 249 distinct classes / 295 survivors; top
  class = 46 nets (15.6% share); only 2 classes have freq ≥ 2 —
  as the frozen caveat predicted, N = 300 cannot resolve the
  Zipf shape (head + singletons). The 10k run decides P1.
- **P2 preview (n = 10, NO significance claimed):** the top-2
  mass-carrying classes BOTH have bytes_region = 57 (the cheapest
  in the preview); singleton classes run 300–504 bytes;
  Spearman(log₂ freq, bytes) = −0.701 over the top-10. The
  frequency-cheapness direction appears in the preview — recorded
  as a PREVIEW datum only. Design consequence (the real payoff of
  the smoke): bytes over mass-carrying classes VARY (57–504), so
  the 10k bridge regression will have signal variance — the
  "near-constant bytes" failure case is already scoped down.
- Consistency note (honest, not a claim): the dominant cheap
  class is plausibly the degenerate/CK stratum — the pocket
  framing of this record — but at N = 300 one head class proves
  nothing; the 10k regression + strata decomposition decides.

Cost model for the prereg: full 10k pass ≈ FG-P1's measured
minutes-scale (the smoke's rate projects ~22 min) + the byte
models come free with reps.build (no separate pass needed). The
shuffles/controls are offline. Queue-bound per the CPU policy;
prereg at development (§9 sweep first).

## Prior art (anchors, with verification levels as of 2026-11-20)

- **arXiv:1805.08522** (Dingle–Louis simplicity bias; the
  coding-theorem bound P(x) ≲ 2^−(aK̃+b); Boolean-net Zipf
  verification; LZ as K̃) — **READ FIRST-HAND** (for H008,
  2026-11-20): our K̃ is an EXACT canonical byte model with
  storage semantics — different measure, exact continuous regime.
- **arXiv:2403.02241** ("Neural Redshift: Random Networks are not
  Random Functions") — search-level (substantial HTML sections
  read in search results, 2026-11-20): uniform parameter sampling
  yields strongly biased function distributions for continuous
  nets, with complexity = grid-sampled Fourier/Chebyshev/LZ.
  NEAREST NEIGHBOR: the bias question for continuous nets is
  theirs; the EXACT-REPRESENTATION byte-model instrument and the
  frequency-vs-canonical-bytes regression are unclaimed.
- **arXiv:1909.11522** (Mingard et al., counting-effect theorem;
  P(f) over Boolean labelings) — **READ FIRST-HAND** (for H008):
  Boolean truth-table labelings, not exact continuous PWL keys.
- TO-VERIFY at development (§9): full read of 2403.02241 +
  recorded arXiv API queries (`all:"coding theorem" AND
  all:"piecewise"`; `all:"simplicity bias" AND all:"exact"`).

## Expected failure cases

- At N = 10k most classes are singletons (exp-039's H(func) =
  13.9-ish bits context): frequencies vanish in the tail. The
  top-M design handles this; M frozen BEFORE the run.
- The LCG parameter grid is not a smooth measure — the regression
  could reflect grid artifacts rather than map bias: the P3
  per-stratum decomposition + shuffle control; interpretation
  scoped to the frozen ensemble (standing convention).
- Byte models over top classes may be nearly constant (if the
  mass-dominant classes are all pocket-cheap): the regression
  lacks variance — record honestly, extend the class range down
  the rank list at prereg (the middle ranks carry the signal).

## Success / refutation criteria

- Support: the P1 Zipf datum + the P2 regression clearing the
  frozen bar on ≥ 1 byte model, surviving the P3 control.
- Refuted: no model clears the bar (with the control passed — i.e.
  the null is real, not confounded); either outcome redirects the
  storage thread with a measured datum.

## Relation to the active programme

- The AIT leg of the storage/interpretability goal; cross-links
  H007 (same ensemble, the decomposition side) and H008/exp-042
  (the pocket = the cheap-bytes stratum; H010 asks whether the
  PRIOR already favors the pocket — complementary to exp-042's
  training-dynamics question).
- F-G-adjacent (information-theoretic family). Promotion subject
  to §27 (outside exact-representation family — no cap tension)
  and the serial queue.

---

## DATED UPDATE 2026-11-20 (evening, second): §9 sweep recorded —
## ZERO hits on the exact-object axis; the CTM-lineage NN anchor
## read at abstract level and differentiated

Recorded arXiv API queries (export.arxiv.org, 2026-11-20 evening):
Q2 `all:"simplicity bias" AND all:"piecewise linear"` → **0 hits**
(strong negative differentiation: the simplicity-bias literature
does not touch piecewise-linear exact objects at query level).
Q3 `all:"coding theorem" AND all:"neural networks"` → 1 hit:
**arXiv:2605.15551** ("Characterizing Learning in DNNs using
Tractable Algorithmic Complexity Analysis", NeurIPS 2026) —
**ABSTRACT READ FIRST-HAND** (2026-11-20): QuBD extends CTM/BDM
to quantized NN WEIGHTS (bit-plane aggregation) and studies the
algorithmic complexity of the PARAMETER OBJECT through training
(decreases as models learn; correlates with generalization;
grokking signature). Differentiation (verified, not assumed):
their axis = parameter-side complexity of single nets over
training time; H010's axis = function-class FREQUENCIES over the
ensemble against EXACT canonical byte models of the function.
Orthogonal objects (weights vs function; CTM estimate vs exact
bytes; trajectory vs distribution) — recorded as the
CTM-lineage-applied-to-NNs anchor, NOT a collision. H010's
instrument remains unclaimed.

---

## DATED UPDATE 2026-11-20 (evening, third): the dominant slice
## class IDENTIFIED — it is the trivial affine stratum; prereg
## consequence recorded BEFORE the 10k run

Seconds-scale probe (nice 19; audits/scratch-h010-zipf-smoke/
identify-top-class.py): three representatives of the dominant
46-net class inspected — ALL are **0 walls, 1 piece, 57 bytes,
terms = the constant-0 function** (dead-ReLU nets: first-layer
preactivations all-negative ⟹ output collapses to a constant).
The freq-2 class (also 57 bytes) is likewise affine (same byte
cost P=1, W=0, different affine map ⟹ different func_key). So
BOTH mass-carrying slice classes are the trivial stratum, and
every wall-carrying class in the preview is a singleton.

**Prereg consequence (frozen here, before any 10k run):** the P2
headline regression must EXCLUDE the trivial stratum (0-wall /
1-piece affine nets) — or run fully stratified with the trivial
stratum reported separately. Without this exclusion the 10k
bridge regression would show a strong negative correlation driven
entirely by dead nets — a triviality artifact masquerading as a
coding-theorem confirmation. The interesting question is whether
P(class) anti-correlates with bytes WITHIN the wall-carrying
classes; the trivial stratum (slice mass ≈ 48/295 ≈ 16%) is a
separate datum (the ensemble's affine-degeneracy fraction, of
independent interest to the strata bookkeeping).

Honest note on the preview: the earlier "Spearman −0.701 points
cheap-bytes-ward" reading is now understood as mostly the
triviality artifact; the preview's REAL value is (a) instrument
validation, (b) the variance datum, (c) this stratum exclusion
caught BEFORE the run — the H002-P4 lesson applied in time.

---

## DATED UPDATE 2026-11-20 (evening, fourth): Neural Redshift
## (2403.02241v3) MAIN BODY read first-hand — the differentiation
## verified at full-text level; their "zero variance" datum
## MOTIVATES the exclusion design and sharpens the bridge question

Read first-hand (arXiv HTML v3, main body + methodology,
2026-11-20; appendices E/F tabled only). Verified facts and the
differentiation:

- **Their methodology:** sample random-weight nets → evaluate on
  a regular input grid → three complexity proxies: Fourier
  frequency-weighted average, Chebyshev polynomial order, LZ
  dictionary size of the SAMPLED output sequence. All three are
  grid-sampling proxies; none is exact; none has storage
  semantics.
- **Their headline for ReLU MLPs:** "The variance in complexity
  across the random networks is essentially zero: virtually ALL
  of them have low complexity." The NRS is a PARAMETRIZATION
  property (independent of optimizer, objective, data).
- **The differentiation (H010's question is unasked in their
  framework):** they measure a scalar complexity VALUE per
  sampled net and its concentration; they never measure
  P(func class) against class complexity as a coding-theorem
  regression, never on exact canonical objects, never with a
  storage-semantics byte model. Their three proxies correlate
  with EACH OTHER (their Fig. 6); nobody has tested whether the
  EXACT-REPRESENTATION byte axis joins that correlation — that
  is the bridge.
- **Sharpened framing (their datum motivates our exclusion
  design):** NRS predicts a heavy low-complexity bias in random
  ReLU ensembles — consistent with our slice head (15.6% trivial
  stratum) and H(func) < H(par). Under their coarse proxies the
  variance is invisible ("essentially zero"); our byte models
  see 57–504. H010's live question is therefore precisely: does
  the coding-theorem bias SURVIVE at exact byte granularity
  ONCE the trivial stratum is excluded (the frozen P3 design) —
  i.e., within the wall-carrying classes where their proxies
  see "no variance" but our byte model does.
- Adjacent fact kept: their reinterpretation of "Loss Landscapes
  Are All You Need" (uniform weight sampling finds good
  solutions because of the NRS) — prior-side framing adjacent to
  H010's P(f) question.

---

## DATED UPDATE 2026-11-20 (evening, fifth): PREREG FROZEN +
## EXECUTOR REGISTERED (NOT LAUNCHED) — launch-ready, queued as
## exp-044 at the serial-queue tail after exp-043

- **PREREGISTRATION FROZEN** (before any 10k data touched):
  knowledge/frontiers/FG/PREREGISTRATION-H010-EXP044.md — the
  trivial-stratum exclusion (this record's third update) is now a
  frozen design clause; P1 Zipf descriptive (slope ∈ [−2, −0.5]
  = Zipf-like); P2 headline = Spearman ρ(log₂ freq, bytes_region)
  over the non-trivial freq≥3 classes with a 1,000-shuffle
  permutation test (support ρ ≤ −0.3 ∧ p < 0.01 ∧ |R| ≥ 30;
  refuted |ρ| < 0.1 ∨ p ≥ 0.01); P3 wall-count strata secondary.
- **JOIN design (cost honesty):** no redundant ~22-min census —
  the executor reads FG-P1b's keys-fg-p1b.json (per-net
  func_keys; fail-loud integrity 10,000 rows / ≥9,800 keys),
  rebuilds representatives from the frozen LCG stream, and
  enforces per-class bit-exactness (sha(region) == class key) +
  the net-7 cross-check vs this record's slice-smoke artifacts
  (2417dec8a6 / walls 0 / bytes 57) as falsifier C. Total
  ~2–4 min. LAUNCH CONDITION: serial queue AFTER exp-043
  (ordering frozen in STATE's queue tail; never jumps).
- **Falsifiers frozen:** A = join absent (FG-P1b not landed —
  ordering violation, abort, re-queue); B = |R| < 30 →
  POPULATION_COLLAPSE, report-and-close exploratory (itself a
  datum: the exact-continuous head IS the trivial stratum);
  C = any bit-exactness mismatch → abort, no results written.
- **Scope discipline:** bytes_dag/bytes_dag8 secondaries
  DELIBERATELY deferred (fd27 per-net API + cost unmeasured at
  freeze; a follow-up layer if the bridge confirms); all
  conclusions ensemble-scoped (no universal-measure claims —
  the standing convention).

---

## DATED RESULT LAYER (2026-11-22 early hours; exp-044 landed + adjudicated, commits f24ea7e + this layer): REFUTED at this scope

The AIT byte-frequency bridge is REFUTED over the frozen
E-FD-027-d measure: rho(log2 freq, bytes_region) = −0.1205 over
the 43 freq≥3 non-trivial classes with perm-p = 0.5694 (far above
the 0.01 refutation clause); OLS R² 0.0136. The trivial
(0-wall affine) stratum — 10 classes, 1,699 nets, 16.99% mass —
IS the exact-continuous Zipf head and was excluded per the
frozen design; the non-trivial mass is byte-homogeneous within
the dominant 1-wall stratum (all 154 B; the bytes axis carries
exactly two values over R). The deferred bytes_dag/bytes_dag8
secondaries stay deferred per the prereg's own condition.
Every number reproduced exactly on the orchestrator's
independent reconstruction (including the permutation count).
Ensemble-scoped: no claim about the parameter-function map in
general.
