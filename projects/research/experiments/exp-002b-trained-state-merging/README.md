# Exp-002b: State merging on *trained* tiny ReLU nets (H001 PR2, decisive test)

Date: 2026-11-16 · Status: pre-registered, in run · Exact arithmetic (Fraction)
for all representation claims; float64 numpy only for *training*.

## Question
H001 conjecture C2 says trained nets have far fewer reachable carried states
than feasible prefixes. Exp-002a confirmed PR1 (random nets: merge ratio
exactly 1.000). This experiment tests PR2 on trained nets, with a refined,
honest two-part design motivated by a brittleness observation:

**Observation (pre-registered as part of the design):** exact state equality
is brittle under float64 training — trained nets may be *approximately*
redundant (near-dead units, nearly-proportional rows) without any *exact*
state collisions. Exact merging and approximate merging are different claims:
exact merging preserves the function bit-for-bit; approximate merging changes
it (a tolerance-parameterized, distinct claim class).

## Pre-registered predictions (fixed before any measurement)
- **PR2a (exact merging on trained nets):** exact merge ratios S_h/F_h will be
  close to 1.0 for trained nets — *i.e.*, we expect C2 to FAIL in its exact
  form at toy scale, because training does not create exact state collisions.
  (Falsification of PR2a would be merge ratios ≪ 1 — a strong positive for
  H001.)
- **PR2b (approximate redundancy gap):** trained nets will show a large gap
  between exact state counts S_h and tolerance-clustered state counts
  (6-significant-digit clustering): S_h^approx ≪ S_h^exact, while for random
  controls S_h^approx ≈ S_h^exact. If PR2a fails but PR2b holds, the
  programme's conclusion is: trained-net redundancy is *approximate*;
  exact canonical diagrams (H001/E4) compress only after a rounding step
  with controlled error — redirecting the exactness-first programme.
- **PR2c (validation):** the level-wise DADD construction (prefix
  feasibility grouped by state) must reproduce brute-force full-pattern
  enumeration counts (exp-002a code path) exactly on every net, including
  the 3-hidden-layer architecture.

## Setup
- Tasks (2-D, n=300, inside box [-2,2]^2): `xor4` (2×2 checkerboard),
  `circle` (disk vs ring). Architectures: [2,5,5,1], [2,6,6,1], [2,8,4,1]
  (2 hidden layers), [2,6,3,3,1] (3 hidden layers). 2 training seeds per
  (task, arch). Controls: untrained random nets, same archs/seeds.
- Training: float64, ReLU MLP, sigmoid + BCE, full-batch momentum SGD
  (lr 0.1, 400 epochs), numpy. Train accuracy recorded; a net is only
  analyzed if it reaches ≥ 90% train accuracy (else flagged).
- Conversion: float64 weights → Fraction (exact), then level-wise DADD:
  per level h: F_h = #feasible (state, pattern) joints; S_h = #distinct
  carried states (exact Fraction equality); S_h^approx = #distinct states
  after 6-significant-digit rounding (diagnostic only — not a
  representation claim); terminal level gives distinct output affine maps.
- Cross-check: brute-force full-pattern enumeration (pilot-001 code path)
  on every net; full-pattern count and terminal-map count must match.

## Metrics reported
Per net: train accuracy; per level: F_h, S_h^exact, merge ratio, S_h^approx,
approx/exact ratio; saturation profile; brute-vs-levelwise agreement (bool).

## Falsification consequences
- PR2a fails + PR2b holds → H001 C2 refuted in exact form at toy scale;
  pivot: (i) tolerance-aware canonicalization with certified error bounds
  (new hypothesis candidate), (ii) interpretability/canonicity value of the
  reachable-state view (C1), (iii) E2/E3/E4 alternatives.
- PR2a holds (surprise) → strong support for H001; next: scaling study.
