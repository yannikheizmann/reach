# exp-031 — F-B-2: the Union Law of wall-jump components, OUT-OF-SAMPLE (fresh w)

Status: **EXECUTED (registered run) + FROZEN.  ALL 144 PRE-REGISTERED
PREDICTIONS HOLD.**  Finding **F-31.1-CANDIDATE** (the Union Law
confirmed out-of-sample) pending a genuine second hand at birth
(**λ68** — queued behind the standing audit queue, all
BLOCKED-ON-ENVIRONMENT; see CRITIC-PROTOCOL.md).  Nothing here is
presented as verified beyond what the transcript shows.

## What was tested (adjudicated against PREREGISTRATION-FB-P2.md, commit 50e5a4f, BEFORE the run)

The **Union Law**: at every wall point of the ν-family net, the set
of KEY-2 components that jump (union over the six axis
perturbations, eps = 1/256, exact Fractions) equals the union over
the strata present of the stratum's canonical pattern, with
conditionals evaluated at the point (edge+ / edge− / tilted /
reader-sign with the sliver conditional |δ| ≤ 2W / kink-cancel with
the u₁-live conditional δ > −2W; shadowed loci contribute
nothing).  Full statement and the 10-name component vocabulary:
the prereg, §Hypothesis.

The law's provenance: the in-grid union calibration (144/144
in-grid exact, 0 deviations; frozen here as fb2-calibration.json +
calib_fb2_union.py) ran BEFORE the prereg as a probe and exposed
fb1b's first-direction `mech` recording as the source of the
earlier "δ-wall dominance" reading and the kink∧tilted "residue" —
both are first-direction artifacts; under union semantics
superposition is simple component-set union with conditionals
(recorded in the exp-026 ANALYSIS layer, dated).

## The run (first-hand; frozen machinery; asserted calibrations)

Executor: run_exp031.py (this dir), importing the FROZEN exp-026
machinery (run_fb1b.py) unmodified.  Calibrations asserted before
any point: EPS == 1/256; in-grid union reproduction at (1,4,1)
equal to the frozen calibration record.  Universe: exactly the 144
registered points (w ∈ {3, 1/2, −1/2, −3}; ν ∈ {1/3, 3, 4, −1/3}
fresh, ν ∈ {0, 1} in-grid; δ per the prereg lists; pairwise
distinct asserted).

**Result: 144/144 exact.  K1 (set mismatch) = 0, K2 (calm jumped)
= 0, K3 (predicted jump not seen) = 0, K4 (outside vocabulary) = 0.
VERDICT: ALL PREDICTIONS HOLD — Union Law CONFIRMED
out-of-sample.**  Run output frozen verbatim (run-output.txt);
per-point records incl. per-direction diffs (results-e031.json).
Cost: 49.8 s, single CPU process, exact arithmetic, no randomness.

Observed per-class shape table (all exact; counts by predicted
shape): edge+ pure 16, edge− pure 16, edge+∧kink 4, edge+∧reader 4,
edge−∧kink 4, edge−∧reader 4, tilted pure 12, kink∧tilted 4, reader
sliver 4, reader non-sliver 8, kink live 8, kink dead (pure 4 +
∧shadowed-corner 4) 8, calm (shadowed loci + off-wall controls) 52.

Spot-verified semantic structure (from results-e031.json): ν-wall
points jump ONLY in the n± directions; δ-wall points in the w/d
axes (e.g. tilted at (3, 20/3, 1/3): dirs w+, d−, n+); the kink∧tilted
superposition at (1/2, 3, 1) gives exactly the union {big_glob,
p(1,1).cells, small_glob} — the in-grid "residue" is now exactly
PREDICTED, not anomalous; the reader sliver conditional is
load-bearing at both fresh sliver points (p(1,1).cells present at
δ=0, absent at δ=9) and at the edge+∧reader boundary (δ=2W,
non-strict, present).

## Honesty record

- **Prereg prose-count slip (found at adjudication, recorded
  verbatim):** the prereg's class-count sentence said "kink pure
  16" and "shadowed loci + controls 48"; the registered point
  LIST gives kink pure 12 (8 live + 4 dead), kink∧shadowed 4, and
  calm 52 (the two slips cancel in the 144 total).  The registered
  δ-lists, the law, the kill criteria, and the per-point
  adjudication are unaffected — adjudication is per-point against
  the formula, never against the prose counts.  Slip class:
  prose-arithmetic drift in a count sentence (new recurring-error
  note; the counts are re-derivable from the registered lists).
- Executor development: one pre-run crash of the calibration
  block (a leftover junk assert line), fixed before any point was
  computed; the run that produced run-output.txt is the first
  complete run.
- All 144 fresh-w points were untouched by the calibration (which
  used ONLY in-grid points); the prereg was committed (50e5a4f)
  before the run.

## What this means for the programme

With exp-030 (geometric side: wall-carrier classification,
out-of-sample 44/44 crossings + carriers 680/680 + 48/48) and this
experiment (type side: the Union Law, out-of-sample 144/144), the
F-B wall law is now confirmed OUT-OF-SAMPLE IN BOTH HALVES at the
registered universe: **walls = carrier box-events; jumps =
carrier-attached components.**  The tropical type key does not merely
detect walls (F-26.1 equality law) — its per-component jump
structure is a faithful, localized image of each wall's geometry.
This is the interpretability payoff F-B was charted for: the
representation's type jumps decompose by carrier, so a type-key
diff tells you WHICH geometric event moved and WHERE, without
re-deriving the geometry.

Candidate next steps (each needs its own prereg): (a) the
general-statement proof attempt (skeleton: (a) walls ⟺ carrier
box-events; (b) component jumps ⟺ its carrier's box-combinatoric
jumps — both halves now have census-grade + out-of-sample
evidence); (b) A-wall carrier generality (is the tilted-wall
carrier a ν-family artifact?); (c) beyond-2-hidden-units scope
probes.

## Provenance

- Designer: PREREGISTRATION-FB-P2.md (committed 50e5a4f before the
  run).  Executor: first-hand (this window; subagent executors
  remain dead — 9/9, relaunches stopped per the pre-committed
  rule).  Machinery: exp-026 run_fb1b.py frozen, imported
  unmodified.  Second hand at birth: λ68 (CRITIC-PROTOCOL.md);
  registration of F-31.1 on ACCEPT.
