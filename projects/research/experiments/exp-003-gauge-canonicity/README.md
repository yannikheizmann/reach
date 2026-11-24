# Exp-003: Gauge-canonicity of the box-DADD (H001 C1, Cycle 002)

Date: 2026-11-16 · Status: pre-registered, in run · Exact arithmetic
(Fraction) throughout; float64 only where nets come from float training.

## Question
Does the box-restricted DADD (reachable carried states + feasible joints +
transitions) depend only on the *function* (on the box), not on the
parameterization — at least for the two families of same-function
parameterizations we can construct and prove:

**(G) Gauge transforms.** Per hidden layer h (1-based): rescale unit j by
λ^h_j > 0 and permute units (old j → new position π^h(j)). Parameter map:
layers[h−1] row j → λ_j·(row j, bias j) placed at π^h(j); layers[h] (h ≤ H,
output included) column π^h(j) = W[:,j]/λ_j. *Function preservation proof:*
induction — pre′_h = diag(λ^h)·P_h(pre_h); relu(λz) = λ·relu(z) for λ>0;
the output layer is unscaled, so f_{N′} = f_N on all of R^d. *State
covariance (Lemma G1, to be recorded in M002):* σ′_h = diag(λ^h)·P_h(σ_h)
for levels 1..H, and **terminal states (level H+1) are exactly equal** (the
last transition cancels the last hidden layer's gauge).

**(D) Box-dead perturbations (non-gauge!).** A layer-1 unit whose affine form
is < 0 on the entire box ("box-dead") has its (w, b) replaced by any other
box-dead (w′, b′) (outgoing weights untouched). *Function preservation on
the box:* the unit outputs 0 everywhere on the box before and after. This is
NOT a gauge transform in general (arbitrary w′) — it is a genuine non-gauge
same-function-on-box pair, the degeneracy class identifiability literature
warns about. *Predicted structure (Lemma D1, M002):* the unit's bit is 0 in
every feasible pattern, so no masked composition ever uses its row: states
at levels ≥ 2 are **exactly equal**, terminal states equal, level-1 joints
differ only in the never-binding row.

## Pre-registered predictions (before any measurement)
- **P-G:** For every base net × 3 random gauge draws: (a) exact sample
  equality of outputs; (b) at each level h ≤ H the reachable state sets
  correspond exactly under σ ↦ diag(λ^h)·P_h(σ), joint sets correspond
  under bits ↦ bits∘π^{-1} (with the state map), transitions commute;
  (c) terminal state sets exactly equal.
- **P-D:** For every base net with a box-dead layer-1 unit (up to 2
  perturbations each): states at levels ≥ 2 exactly equal; terminal states
  equal; level-1 joint bit-sets identical with the dead bit always 0.
- **Falsification = any exact mismatch.** A mismatch would be a concrete
  witness against C1's formulation and would redirect the proof attempt to
  the specific obstruction. Honest scope note: both families are
  same-function BY CONSTRUCTION (proofs above), so exp-003 validates the
  consistency of the DADD quotient under proven equivalences — a necessary
  ingredient of C1, not a proof of C1 for arbitrary same-function pairs
  (that needs the identifiability analysis, in flight).

## Setup
- Base nets (8): random [2,6,6,1] s0; random [2,6,3,3,1] s1; trained
  xor4/circle [2,6,6,1] s0, xor4/circle [2,6,3,3,1] s0, circle [2,6,3,3,1]
  s1 (from exp-002b's deterministic trainer); one hand-built net with a
  guaranteed box-dead unit; pilot-001's degenerate net.
- λ ~ U(0.2, 5.0) (exact dyadic Fractions), uniform random permutations;
  3 draws per base net. Box-dead: exact corner-max test for candidates;
  perturbation w′ random, b′ = −2·Σ|w′_k| − 1 (⇒ box-dead by the corner
  bound). Function-equality sanity: 200 exact dyadic sample points.
- Isomorphism machinery: full reachable-state/joint/transition sets per
  level, exact set equality after applying the correspondence maps.

## Metrics
Per (net, transform): func_equal_sample, states_correspond (per level),
joints_correspond, transitions_commute, terminals_equal, first-failure
detail if any. Raw: results/results.json.
