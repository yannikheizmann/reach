# H009 — Does the canonical wall skeleton freeze before the function
# settles? Arrangement-identity stabilization timing during training
# (skeleton-first convergence)

Status: **preregistered** (exp-045; the prereg is frozen —
knowledge/frontiers/FH/PREREGISTRATION-H009-EXP045.md; launch
queue-bound after exp-044). Provenance: research-agent-originated 2026-11-20, evening
(§28 rule 14 creativity quota — seeds the NEXT cycle's quota early;
generated in parallel with the serial compute queue per the user's
explicit directive this turn). Family: **learnability /
training-dynamics** — OUTSIDE the exact-representation family (no
§27 cap tension). Prior-art anchors below carry per-anchor
verification levels; UNVERIFIED anchors stay unclaimed until
development (GOAL.md §9/§25).

## Central insight

The machinery's registered invariant: the wall arrangement is
function-determined and CANONICAL (arr_key; the H007/ex-043
instrument). exp-024's tiny exact-fit regime trains 36 nets by
float SGD to fit teachers T1–T4, then canonicalizes them exactly
(census.py, deterministic replay bit-exact). Nobody has asked
WHEN the canonical skeleton stabilizes relative to functional
convergence. Define, per net:

    τ_arr  = last epoch at which arr_key(t) CHANGES (stabilizes after),
    τ_func = last epoch at which func_key(t) changes (or loss floor),
    Δ := τ_func − τ_arr  (the skeleton head start).

Three regimes, all informative:

- **Δ > 0 (skeleton-first):** walls are found early, decorations
  fine-tuned late. Interpretability payoff: the arrangement is a
  STABLE anchor from τ_arr onward (canonical skeleton available
  while the function still moves). Storage payoff: wall-side bytes
  of any walls-first format are frozen through the training tail.
  Feeds H007: post-τ_arr training is pure DECORATION movement —
  the two probes share the checkpoint corpus.
- **Δ ≈ 0:** skeleton and function co-stabilize — walls are as
  hard to find as the function; no early anchor.
- **Δ < 0 / never-stabilizes:** the arrangement keeps mutating
  after the function settles — the Humayun–Balestriero–Baraniuk
  reading (their final LC-descent phase has regions migrating;
  their datum PREDICTS this regime on our substrate).

Prior art supports BOTH directions (spectral bias: coarse
structure learned first → supports Δ>0; 2310.12977's late region
migration → supports mutating-tail). Genuinely uncertain, cheap,
decisive — the right prereg shape.

## The claim family (each needs its own status)

- **P1 (instrument).** Per-epoch checkpointed training replay on
  the exp-024 substrate + exact census per checkpoint: the
  arr_key(t)/func_key(t) trajectories. Deterministic; skips
  recorded, never dropped.
- **P2 (headline).** The distribution of Δ over the 36-net cohort,
  per teacher family T1–T4. Frozen bars (at prereg): median Δ ≥
  (1/3)·τ_func AND Δ > 0 on ≥ 2/3 of wall-carrying nets ⟹
  SKELETON-FIRST at this scope; never-stabilize (arr_key still
  changing at final epoch) on ≥ 1/3 ⟹ MUTATING-TAIL at this scope;
  else measured middle.
- **P3 (structure).** Per-wall stabilization order against the
  Wall-Law strata (prediction, falsifiable: degenerate/carrier
  walls stabilize before generic walls).

## Cheapest test (decisive, minutes-scale, machinery-only)

Modify exp-024's training replay to checkpoint each epoch; run
census.py per checkpoint (seconds per net at exp-024 scale);
record trajectories + Δ per net. Full cohort minutes-scale;
queue-bound per the CPU policy. No new mathematics.

## Prior art (anchors, with verification levels as of 2026-11-20)

- **Humayun–Balestriero–Baraniuk, arXiv:2310.12977** ("Training
  Dynamics of Deep Network Linear Regions") — **ABSTRACT READ
  FIRST-HAND** (arXiv abstract page, 2026-11-20): training
  dynamics of linear regions via a local-complexity CONCENTRATION
  statistic (region density near data points); phases
  decrease→ascent→descent; in the final descent, regions migrate
  away from data toward decision boundaries. Their instrument is a
  concentration statistic — NEVER arrangement identity (canonical
  key equality). Nearest neighbor for the question; the exact
  identity trajectory is the differentiator.
- arXiv:2604.24393 (SSL linear regions; SplineCam polytope
  metrics — number/area/eccentricity/boundaries tracked through
  training) — search-level (abstract read in search results):
  geometry statistics, not exact canonical identity.
- arXiv:2606.21687 (Expressivity saturation; partition refinement
  visualizations during training) — search-level: counts/visuals.
- arXiv:1806.08734 (spectral bias; low frequencies learned first)
  — abstract-level via search: the frequency analog of
  coarse-structure-first.
- TO-VERIFY at development (§9): full-text read of 2310.12977 +
  recorded arXiv API queries (e.g., `all:"linear regions" AND
  all:training AND all:stabilization`) to confirm nobody tracks
  exact arrangement identity during training.

## Expected failure cases

- exp-024's nets may fit exactly within a few epochs (tiny
  regime): Δ unresolvable at the epoch granularity. Mitigation at
  prereg: finer checkpoints (fractional epochs) or harder
  teachers (T4) only; if still unresolvable, park with the
  artifact.
- Float training + exact census: walls may FLICKER (tiny float
  drift crossing a threshold) — arr_key changes with no functional
  meaning. Stabilization defined as last-change time (flicker
  counts recorded and reported alongside).
- Degenerate 0-wall (CK) nets trivially have τ_arr = 0: stratify
  by wall count; the verdicts apply to wall-carrying nets.

## Success / refutation criteria

- Support: the Δ distribution with the frozen-bar verdict,
  per-teacher decomposition, flicker accounting; P3 per-wall
  order if measurable.
- Refutation of the niche: without an exact canonical instrument
  the Δ question is unaskable — that IS the programme's edge; if
  the substrate cannot resolve Δ, park honestly with the artifact.

## Relation to the active programme

- Interpretability leg: stable early anchors = canonicity's
  practical payoff measured. H007 cross-link (post-freeze
  training = decoration-only movement; shared corpus).
- F-H strand (learnability family). Promotion subject to §27
  (outside exact-representation family — no cap tension) and the
  serial queue.

---

## DATED UPDATE 2026-11-20 (evening, same day): substrate facts
## verified first-hand — no per-epoch state exists; cost model for
## the prereg

- exp-024's census.py verified by direct read: `train_mlp(sizes,
  X, y, seed, epochs=400, lr=0.1, mu=0.9)` — full-batch SGD +
  momentum, plain loop, **NO per-epoch checkpointing** (only
  final nets persisted). The probe therefore needs a MODIFIED
  training replay (checkpoint export per epoch or every k epochs)
  — deterministic re-run of the frozen universe's training,
  bit-exactness checkable against the persisted final nets (the
  exp-042 convention).
- Census cost model (from exp-042's prereg, first-hand): training
  0.03 s/net (36 nets ≈ 0.9 s — noise); the census pass dominates
  at seconds/net. Projection: 36 nets × 40 checkpoints (every
  10 epochs) × ~2 s ≈ ~50 min queue job; every-25-epochs (16
  checkpoints) ≈ ~20 min. The prereg fixes the checkpoint schedule
  BEFORE the run (finer schedule = better Δ resolution but
  linearly more census cost; the τ-resolution/τ-flicker tradeoff
  is a prereg parameter, not a post-hoc choice).
- Float-trained checkpoints are exact rationals by construction
  (floats ARE exact rationals) — the census accepts them verbatim
  (the exp-024 convention: final float-trained nets were
  canonicalized exactly). No new math needed.

---

## DATED UPDATE 2026-11-20 (evening, second): §9 sweep recorded —
## the exact-identity instrument remains unclaimed at query level

Recorded arXiv API queries (export.arxiv.org, 2026-11-20 evening):
Q1 `all:"linear regions" AND all:"training dynamics"` → 3 hits:
2310.12977 (the known nearest neighbor, abstract read first-hand
this day — LC concentration statistic, never arrangement
identity); "GrokAlign: Geometric Characterisation and
Acceleration of Grokking" (2025-06, title-level — grokking
geometry, no identity tracking suggested at title level);
"Regime Change Hypothesis: Foundations for Decoupled Dynamics in
Neural Network Training" (2025-02, title-level — decoupled
parameter dynamics). VERDICT: no arXiv-indexed work tracks exact
canonical arrangement identity (arr_key equality) through
training. The full-text read of 2310.12977 remains owed at
development before any novelty claim beyond query level.

---

## DATED UPDATE 2026-11-20 (evening, third): 2310.12977 FULL TEXT
## READ first-hand — the development debt discharged; the
## differentiation verified; their datum sharpens H009's priors

Full text read (arXiv HTML v1, 2026-11-20, all sections incl.
appendix figure captions). Verified facts:

- **Their instrument is an APPROXIMATE density statistic** (§3.1–
  3.2): "Computing the Deep Network partition Ω exactly has
  combinatorial computational complexity. Therefore, we propose
  a method to approximate the density of partition regions" —
  pre-activation sign changes over sampled orthonormal convex-hull
  vertices, i.e., a count of hyperplane-neighborhood
  intersections. SplineCAM appears only as a 2D-slice exact
  comparison. Arrangement IDENTITY (which combinatoratorial
  object the net realizes) is never tracked — H009's exact-key
  instrument remains unclaimed, now verified at full-text level.
- **Their headline is anti-stationarity:** three LC phases
  (descent→ascent→descent), with regions MIGRATING toward the
  decision boundary in the final descent — they explicitly rebut
  "incorrect stationary assumptions of the partition" in prior
  studies. This is the strongest prior datum AGAINST H009's
  skeleton-first regime and is recorded as such.
- **The setting differential (the genuine open question):** their
  substrate is memorization classification (MNIST/CIFAR, loss
  never at floor, grokking regimes); H009's is tiny exact-fit
  regression where the loss FLOORS and parameters may stop
  moving. Whether the exact arrangement stabilizes — and whether
  it stabilizes before or after functional convergence — is
  unasked in their setting and unpredictable from their data.
  Both H009 regimes remain live.
- Adjacent facts worth keeping: BN provably keeps partition
  boundaries near training data (their §4.3, citing Balestriero–
  Baraniuk 2022); weight decay delays/removes the second descent;
  the LC ascent phase correlates with memorization, the second
  descent with generalization.

Novelty status: H009's object (exact canonical arr_key(t)/
func_key(t) trajectories, τ_arr vs τ_func, tiny exact-fit regime)
is UNCLAIMED at full-text level of the nearest neighbor. The §9
debt for this anchor is discharged.

---

## DATED ADDENDUM 2026-11-20 (evening, fourth): Neural Redshift
## appendix E.2/E.3 read (from the saved full-text fetch) — the
## training-trajectory literature's nearest touch, still not the
## H009 object

2403.02241v3 appendix E.2 ("Training Trajectories", "Changes in
complexity during training") + E.3 read: they plot per-net
trajectories in (avg weight magnitude, Fourier-complexity) space
on coordinate-MLP image regression — a coarse complexity-VALUE
path rising to fit the target. No arrangement identity, no
canonical keys, no stabilization timing, no func-vs-skeleton
differential. H009's object remains untouched. Also noted: their
E.2 explicitly REFUTES the prior claim (their ref [59]) that
initialization complexity persists causally — "the architecture's
bias prevails over the exact starting point" — a prior-side datum
recorded in H008's thread; for H009 it mildly favors the
mutating-tail regime only insofar as the architecture's preferred
structure keeps reasserting itself, but their axis is complexity
level, not skeleton, so no direct prediction transfers.

---

## DATED UPDATE 2026-11-20 (evening, fifth): precondition smoke —
## cost MEASURED (not estimated), replay validated, trajectory
## preview (3 nets — pipeline datum, the 36-net run decides)

Sanctioned probe (322 s, nice 19; audits/scratch-h009-ckpt-smoke/
probe.py; conventions verbatim: census.py's train_mlp/
rationalized_net/make_task + exp-043's arr_key/func_key):

- **Replay validation (the instrument's core check):** the
  checkpointed training loop reproduces census.train_mlp's
  final state BIT-FOR-BIT on all 3 smoke nets — the registered
  training is preserved verbatim.
- **Cost model (measured, heavy tail):** mean census 6.20 s,
  MAX 89.2 s per checkpoint. Projections: 36 nets @ K=25
  (17 ckpts) ≈ 63 min; @ K=10 (41 ckpts) ≈ 152 min. The prereg
  freezes K=25 as the schedule (Δ bounded by the checkpoint
  granularity, stated in the bars) and carries the max-based
  upper bound (36×17×89 s ≈ 15 h worst case — the tail risk
  recorded honestly; the mean-based estimate is the planning
  number, the max the contingency).
- **Trajectory preview (3 nets, NO bar claims):** pwl3-a0-s0
  NEVER stabilizes in 400 epochs (func_key changes at every
  checkpoint through ep 399 — the MUTATING-TAIL regime is real
  and resolvable on this substrate); fold-a1-s0 co-stabilizes at
  ep 100 (τ_arr = τ_func at K=25 granularity — Δ ∈ (0, 25]
  unresolvable); bump-a0-s0 collapses to the TRIVIAL AFFINE
  class by ep 25 (key 2417… — the exact class H010's probe
  identified; consistent with the already-registered bump
  collapse in the H008 prereg context, counted separately,
  never as wall-carrying evidence).
- **Prereg-design consequences (frozen for the eventual prereg):
  (1) Δ is measured at checkpoint granularity; same-checkpoint
  co-stabilization = Δ=0-bounded, reported as co-stabilization,
  never split finer post hoc; (2) collapsed-to-affine nets are
  counted in the degenerate stratum (the H008 pocket-evidence
  rule verbatim — never as wall-carrying evidence for the
  verdicts); (3) the never-stabilize regime is measured as
  "func_key still changing at ep 399".**

Preview honesty: 3 nets test nothing — the pwl3/fold/bump split
is a pipeline datum proving the instrument RESOLVES all three
regimes; the 36-net cohort decides the frozen bars.

---

## DATED UPDATE 2026-11-20 (evening, sixth): PREREGISTRATION
## FROZEN — exp-045 registered, NOT launched

knowledge/frontiers/FH/PREREGISTRATION-H009-EXP045.md frozen
BEFORE any cohort data was touched (the smoke's 3 nets are the
precondition evidence, never bar evidence). Executor
experiments/exp-045-h009-skeleton-timing/run_exp045.py written +
syntax-checked, registered NOT LAUNCHED (queue-bound; appended to
the frozen tail AFTER exp-044 in STATE.md). The prereg freezes:
K=25 schedule (Δ bounded by granularity, co-stabilization never
split post hoc); the rat tie rule + exp-043's keys verbatim; the
stratification (wall-carrying vs degenerate/affine-collapsed vs
unreliable >8/17 skips vs frozen-from-init vs mutating); the P2
bars (SKELETON-FIRST iff |S|≥6 ∧ median(Δ/τ_func)≥1/3 ∧ Δ>0 on
≥2/3 of S; MUTATING-TAIL iff mutating ≥1/3 of wall-carrying;
verdicts non-exclusive, skeleton-first is the headline;
underpowered ⟹ park honestly); P3 descriptive-only (first-
appearance per wall line, strata comparison deferred); the three
falsifiers (A replay-divergence VOID, B skips>25% park, C no
wall-carrying park); and the MEASURED cost (planning ~63 min,
max-tail bound ~15 h at nice 20). Computed verdicts are
PROVISIONAL (rule 13) until a λ-numbered audit.

## VERDICT (adjudicated 2026-11-22, orchestrator, first-hand — from
## exp-045's partial data; every frozen bar completion-independent)

**SKELETON-FIRST: NO at toy scale.** On the exp-024 trained cohort
(36 nets; 34 completed, 2 missing, kill at the prereg cost ceiling —
see the lane README's kill + recovery + adjudication layers), the
frozen P2 bars fail completion-independently: S = 10 stabilizing
wall-carrying nets (powered, |S| ≥ 6), median(Δ/τ_func) = 0 < 1/3,
Δ > 0 on 1/10 ≤ 1/4 < 2/3; even the most favorable completion of the
two missing nets leaves the bars unreachable. Co-stabilization is
the measured rule: τ_func = τ_arr on 33/34 nets, Δ = 0 on 33/34; the
single skeleton-first net (bump-a0-s2, Δ/τ = 25/125 = 0.2) is an
isolated case, not a stratum. **MUTATING-TAIL: YES** — 17/27 = 63% of
wall-carrying nets still mutate at ep 399 (≥ 17/29 ≥ 1/3 under any
completion): the wall structure keeps changing after the function
has stabilized or until training ends. Falsifiers: A never fired
(byte-verified); B ≤ 5.6% under any completion; C inapplicable (27
wall-carrying). The P3 descriptive layer (per-wall-line first
appearance) was lost in memory at the kill and carries no bar — if
the deferred Wall-Law strata comparison becomes decision-relevant it
gets its own cheap probe. The rerun was DECLINED (rule 21): no
frozen bar can change. Provisional stamp (rule 13) removed by this
first-hand adjudication: counts recounted at the machine from the
recovered stream (sha256 ed7355...), envelope re-derived.
