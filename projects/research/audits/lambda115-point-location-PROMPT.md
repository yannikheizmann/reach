# λ115 (unit 131) — W4-4 SEED TEST: point-location exact evaluation — the E2 wave-1 debt (H024; fired by the orchestrator 2026-11-21 afternoon)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding, read it
first). Task: run the W4-4 seed test — POINT-LOCATION EXACT
EVALUATION, discharging the undeveloped wave-1 embryo E2
(hypotheses/PORTFOLIO.md l.24–30 — read it). Results
PROVISIONAL (§28); the orchestrator adjudicates with first-hand
re-verification.

## WRITE-FIRST + PREREGISTRATION (binding, in this order)

1. Create audits/lambda115-point-location/report.md with the
   skeleton (the object, the data-structure choice declared and
   frozen, the PRE-REGISTERED both-way bars, PENDING verdict,
   dated) and commit (prefix "λ115 pointloc:") BEFORE any other
   work. Bars frozen at that commit.
2. Then implement, run, verify, land the verdict per the bars.

## The ratified candidate definition (audits/lambda107-wave4-synthesis/report.md, W4-4 section — read it IN FULL)

**The object.** For a net N with a frozen exact region
representation on the box (cells + per-cell affine terms — the
exp-041/exp-018 machinery): preprocess into a static
point-location structure (2D: trapezoid decomposition +
persistence, or a Kirkpatrick hierarchy — classical; the choice
is a DECLARED CONVENTION, frozen in the prereg). The
**point-location representation** := (structure, per-cell
affine table); evaluation of f at any rational x in the box :=
O(log) exact comparisons + one affine evaluation — EXACT, zero
floating arithmetic.

**The census questions (the when-is-exactness-cheap boundary
datum — §27-compliant: a tiny-scale compute-leg claim, NOT a
trained-scale inference claim):**
1. **Cost of exactness:** the preprocessing cost (structure
   build) and the per-query cost (comparisons + arithmetic ops),
   measured exactly (op counts, not wall-clock alone) vs the
   naive alternatives: (a) direct forward evaluation of the
   net; (b) the region-table linear scan. On the frozen cohort
   (declare it — the exp-038 28-net LCG cohort is the natural
   primary; a wall/cell-count-stratified subset acceptable if
   preregistered).
2. **The crossover:** at what cell count does the O(log)
   structure beat the linear scan, and does it ever beat direct
   forward evaluation on these tiny nets (h ≤ 7)? The honest
   expectation per the slate: likely-negative at tiny scale (the
   negative still closes E2 and delivers the boundary datum).

## Pre-registered both-way bars (declare BEFORE any run)

- **BAR-WIN:** the point-location structure beats BOTH
  alternatives on per-query cost for a majority of nets
  (declare thresholds: measured comparison counts with exact
  op accounting) → the E2 embryo promotes (compute-leg at tiny
  scale).
- **BAR-CONSTANTS:** the structure beats the linear scan but not
  direct evaluation (or vice versa) → the boundary datum lands
  (report the exact crossover cell-count and the honest scoping).
- **BAR-NEGATIVE:** direct forward evaluation dominates at this
  scale → E2 closes NEGATIVE at tiny scale (the
  when-is-exactness-cheap datum: exactness is already cheap via
  the forward pass at h ≤ 7; the structure adds nothing) — still
  a clean closing of E2.
- Verification (pre-commit): every queried point's structural
  answer cross-checked against direct net evaluation EXACTLY
  (0 mismatches allowed on a frozen query set, e.g. all refined
  vertices + a frozen rational grid); two independent
  implementations of the chosen structure agreeing on every
  query; the op counts reproduced by an independent counter.

## Constraints

- Read-only on the repo EXCEPT audits/lambda115-point-location/
  (create it). Do NOT edit any record, the portfolio, or STATE.
- MINUTES-scale compute MAX. Exact Fractions; int line
  coefficients coerced at load (silent floats otherwise). NEVER
  import probe_l92.py (stateful module-level execution); the
  SINGLE-CALL rule for pinned stream builders (build_params()
  consumes a module-global LCG — call ONCE, index the result;
  the λ109 orchestrator lesson).
- UNTOUCHABLE: experiments/exp-042-h008-pocket-tilt (in flight),
  audits/lambda114-stratum-atlas (a parallel lane).
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).

Commit incrementally (prefix "λ115 pointloc:"), push, end with
the concise verdict summary. If you exit without committing the
skeleton first, that is a mandate violation — record any failure
honestly rather than exiting silently.
