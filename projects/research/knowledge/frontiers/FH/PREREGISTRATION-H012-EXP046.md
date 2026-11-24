# PREREGISTRATION — H012 / exp-046: the identification-cost census

**Status: FROZEN at registration (2026-11-20 evening).**
Executor: `experiments/exp-046-h012-identification-cost/
run_exp046.py` (registered, NOT launched; appended to the
frozen serial queue tail AFTER exp-045 per STATE.md). This
file and the executor are frozen: later changes only as
dated layers. Results are PROVISIONAL until a λ-numbered
second-hand adjudication lands (rule 13).

## §1 The object

Q(net): the number of adaptive EXACT function queries needed
to identify a net's canonical wall arrangement — the
black-box-to-canonical pipeline's cost model (the sampling
side of representation cost; H012's registered object, the
learnability/query-complexity family, OUTSIDE the
exact-representation family — §28 quota intact).

**Query model (frozen):** queries are exact-rational points;
the oracle answers by exact evaluation (`net_eval`) and
ANNOUNCES the net's CERTIFIED BOX (the provider protocol —
the census ground truth lives there; verified in the
precondition smoke: outside the small box the function has
additional pieces). The census (`reps.build`) is ground truth
and its queries are NEVER counted.

**Identification target:** the census wall list as a
GEOMETRIC line set (convention a·x + b·y + c = 0; equality =
exact collinearity per line, set equality via matching).
Success ⟺ every census wall matched and every recovered
line matches a census wall.

**Re-scoped novelty boundary (binding, from the anchor
addenda):** Daniely–Granot own the general-position upper
bounds (depth-2 weights, O(d₁ log(1/δ)+d₁d)); the classical
exact-learning line owns discrete surrogates. This experiment
measures the DEGENERATE regime (integer-weight LCG nets;
trained rationalized nets with dead paths) and the
depth-3 BENT-WALL arrangement target that their theorems
exclude — no novelty claim beyond that boundary.

## §2 The two registered arms (the treatment variable = the
## sweep plan; the acceptance instrument is UNIFORM)

- **naive32:** 16 horizontal + 16 vertical sweeps at box
  fractions k/17.
- **adaptive8:** 3h + 3v at quarter fractions + the two
  corner diagonals (plan offset 0).

## §3 The uniform instrument (v6 — every clause load-bearing,
## each from a diagnosed failure mode)

1. Exact dual-slope breakpoint refinement (the v0 lesson:
   dyadic midpoints are NOT crossings). Box-scaled subdivision
   depth: 11 + ceil(log2(M/12)) for certified boxes M > 12
   (trained nets reach M ≈ 362; fixed depth-11 there is 32×
   coarser and risks two-breakpoint dirty intervals near
   vertices).
2. Candidate lines hash-deduped by CANONICAL PRIMITIVE-
   INTEGER key (cohort-scale necessity: a wall crossed k ways
   contributes C(k,2) pairs → 1 candidate).
3. Candidates in pair-count-descending order; EXACT
   kink-at-zero verification (window dirty AND both halves
   exactly affine ⟺ the kink is exactly at the test point;
   eps = span/128 offsets ALONG the candidate from its own
   crossings; delta = span/2048; ONE fire per crossing; TWO
   distinct crossings required) — the law that kills fake
   exact-collinear support and near-parallel jump-fakes.
4. STOPPING RULE: acceptance stops when all crossings are
   explained (the smoke verified ALL candidates; at 32 sweeps
   the O(crossings²) fake pairs would dominate — exact
   verification makes stopping sound: rejected fakes never
   consume crossings).
5. Hunts for lone crossings (asymmetric short windows — the
   center-coin lesson), then residual support-2 candidates
   for still-unexplained crossings only.

## §4 Cohorts (frozen)

- **A (degenerate regime):** the FG-P1 LCG stream (seed
  20261120, F(next%5−2), [2,2,2,1]): the FIRST 50
  census-successful nets within a 300-net scan; ALL wall
  counts (the 0-wall stratum is part of the cost curve).
- **B (trained, bent-wall regime):** the exp-024 cohort via
  its frozen conventions — 4 tasks × 3 archs × 3 seeds
  (1000+100·ti+10·ai+si), rationalized (tie rule), G-2 drift
  gate ≤ 1/16 with exclusions logged (expected: 0 exclusions —
  exp-024's registered attrition is empty).

## §5 Registered measurements and verdict rule

Per net per arm: walls (census truth), queries Q, crossings,
hunts, residual candidates, refinement anomalies,
matched/spurious/missed/unexplained counts, and the VERDICT:
**EXACT iff matched == walls AND spurious = missed =
unexplained = 0** (INEXACT otherwise, with counts). Reported
per cohort per arm: the EXACT rate, the median and
distribution of Q and of Q/wall, per-wall-count strata.

## §6 Pre-registered falsifiable bars

- **B1 (instrument validity at cohort scale):** the
  adaptive8 arm's EXACT rate ≥ 80% on cohort A AND ≥ 80% on
  cohort B. If it fires: the v1.1/v6 design laws are
  FALSIFIED at cohort scale — a failure-mode classification
  is owed (each INEXACT net's spurious/missed/unexplained
  pattern), and the strand demotes per §27 unless the
  classified mode yields a NEW falsifiable instrument. No
  silent patching; the naive32 arm's rate is reported as the
  density-coverage control.
- **B2 (the adaptive advantage):** the median of per-net
  Q(adaptive8)/Q(naive32) over cohort-B nets with walls ≥ 2
  is ≤ 0.80. If it fires: the 8-line plan's advantage does
  not transfer to the trained regime — the cost claim
  narrows to cohort A and the treatment-arm design (the
  prediction-cascade) becomes the only live cost lever.

**Exploratory (no bar, reported):** the Q-vs-#walls relation
per stratum; hunts/anomaly rates; certified-box scale vs Q.
These inform — never confirm — the cascade design arm.

## §7 Registered validation (known data only, 2026-11-20
## evening, before freezing)

- Cohort A nets 1–3 (the smoke's nets, walls 4/3/4): both
  arms EXACT (11/11 walls; 0 spurious/missed/unexplained/
  anomalies). v6 Q: naive 1168/856/1698; adaptive
  588/352/756 — the stopping rule cut the adaptive arm
  ~35–50% vs the smoke's v1.1 (930/424/1096).
- Trained regeneration path: pwl3-a0-s0 → walls = 9, M =
  64133035/177074, drift = 0.0139 ≤ 1/16 — EXACT match to
  exp-024's registered record (no arms run on trained nets).

## §8 Cost accounting (honest estimate; the only unmeasured
## piece is the trained-arm wall-clock)

Cohort A ≈ 4–6 min total (validated: 16 s for 3 nets × both
arms). Cohort B: 36 nets × (train ~0.1 s + census ~6 s mean
+ arms) — the arms' trained-net runtime is UNMEASURED;
bounded estimate 30–90 s/net for both arms → 20–55 min.
Total ≈ 30–60 min at nice 20 in the serial queue. The
transcript + results JSON record actuals.

## §9 Honest-completion clause

No claim beyond the bars on the strength of the run; rule-13
PROVISIONAL status until adjudicated; INEXACT nets are
reported, never dropped; the 0-wall stratum's Q is the
sweep-floor cost (a datum, not a failure); the run is VOID
and re-registered (never silently patched) if any assert-
class divergence from the frozen conventions is detected.
