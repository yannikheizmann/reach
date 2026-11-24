# Pilot-001: Exact activation-pattern (polyhedral) representation of tiny ReLU networks

Date: 2026-11-16 · Cycle 001 · Status: in run.

## Research question
For tiny 2-input ReLU networks on a bounded box B:
- **Q1 (construction):** Can we enumerate all feasible activation patterns
  *exactly* (no floating-point tolerances) and build the representation
  `R = {(P_s ∩ B, A_s, c_s)}` (definitions D2–D5; exactness proved in
  `math/notes/M001-pattern-region-exactness.md`)?
- **Q2 (verification):** Does `R` represent `f_N` exactly — every sample
  point covered by ≥ 1 region, and every matching region's affine map equals
  `f_N` at that point *exactly* (rational-arithmetic equality)?
- **Q3 (accounting):** Honest size and latency numbers of the naive pattern
  list vs the dense network: pattern counts vs `2^m`, storage bytes,
  per-point evaluation cost. Pre-registered expectation: the naive list is
  *worse* in both storage and speed — this is the baseline motivating
  structured representations (hypotheses E1/E2), NOT a claimed win.

## Pre-registered success criteria (stated before results are inspected)
- S1: All sample points (grid + random, exact rationals) are covered by ≥ 1
  region; any coverage failure is a *falsification* of the construction or
  the feasibility lemma.
- S2: All matched-region affine maps equal `f_N` at the sample points
  *exactly* (zero disagreement, no tolerance).
- S3: Report R (feasible patterns), R/2^m, distinct affine maps, unit
  saturation, storage bytes (both honest variants), per-point latency
  (structural; pure Python — constants do not transfer).

## Method
- Networks: layer sizes [2,h,h,1], weights/biases = exact rationals from
  seeded Gaussian floats (dyadic fractions); one deliberately degenerate
  hand-built net with duplicate rows, a dead unit, coincident lines.
- All arithmetic in `fractions.Fraction` — exact, no tolerances anywhere.
- **Feasibility lemma (d=2):** A polyhedron `{x : A x ≤ b}` (including the 4
  box inequalities among the constraints) is nonempty **iff** some pairwise
  intersection point of two constraint boundary lines satisfies all
  constraints (zero-normal constraints handled separately: `0 ≤ b` holds iff
  `b ≥ 0`). *Proof sketch:* a nonempty 2-D polyhedron within the box either
  has a vertex — which is an intersection of two of its boundary lines — or is
  lower-dimensional (segment/point), whose extreme points are also pairwise
  intersections of its lines (box lines included). The empirical coverage
  check S1 guards this lemma: any wrong "infeasible" verdict would surface as
  a coverage failure at a point whose true pattern was skipped.
- Verification sample: exact grid points (denominator 10^2) + random dyadic
  points, sizes scaled by m; boundary points included via grid points
  falling on lines when they occur.
- Latency (structural only): per-point dense forward vs naive region-scan
  lookup, medians of repeats, pure Python.

## Limitations (explicit)
- d = 2 only: higher-dimensional exact feasibility needs exact LP / vertex
  enumeration (future experiment; this is why scipy is being installed).
- Pure-Python latency numbers are *structural* comparisons; they do not
  predict BLAS-scale constants.
- Random tiny nets, not trained nets: training-dependent structure (E1/E2
  motivation) is the *next* experiment after the workflow pilot.
