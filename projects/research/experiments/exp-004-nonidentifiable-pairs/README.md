# Exp-004: DADDs of documented non-identifiable same-function pairs
# (H001 C1, Cycle 002 — the decisive test of what C1 must be)

Date: 2026-11-16 · Status: pre-registered before any mechanical run ·
Exact arithmetic (Fraction) throughout.

## Question

The identifiability literature (IDENTIFIABILITY-001, VERIFY-002) proves that
same-function parameterizations need NOT be gauge-related. Does the DADD
nevertheless canonicalize them — i.e., is DADD-isomorphism strictly weaker
(and thus strictly more robust) than parameter identifiability — and if
not, what exactly is the obstruction?

## Test objects (both verified firsthand, VERIFY-002)

**(T) Ramakrishnan twins** (arXiv:2604.14037v2 §1) — strictly-layered
[2,3,1] nets:
- θ₁: A₁ = [[1,1],[−1,0],[0,−1]], b₁ = [−2,−1,−1]ᵀ, v = [1,1,1], C = −6
- θ₂: A₂ = −A₁, b₂ = −b₁, v = [1,1,1], C = −10
- f₁ = f₂ on all of R² (via σ(x)−σ(−x) = x; re-derived by us in VERIFY-002);
  θ₂ is NOT gauge-related to θ₁ (row 1 of A₂ is a *negative* multiple of
  row 1 of A₁; λ > 0 only).

**(D) Duplicated-unit pair** (Ramakrishnan Lem. 11(1)/Cor. 9 mechanism) —
strictly-layered [2,3,1] nets, identical layer 1, different output weights:
- netA: A₁ = [[1,0],[1,0],[0,1]], b₁ = [0,0,1]ᵀ, v = [1,2,1], C = 0
- netB: same (A₁, b₁), v = [3,0,1], C = 0
- f_A = f_B = 3σ(x₁) + σ(x₂+1) (duplicate rows: 1·σ + 2·σ = 3·σ + 0·σ);
  NOT gauge-related (would need λ·2 = 0).

## Pre-registered predictions (hand-derived 2026-11-16; the run is the
independent mechanical verification — any mismatch invalidates the
derivation and is investigated first)

- **P-T1:** exact sample equality f₁ = f₂, f_A = f_B on the box (both pairs
  are globally same-function by construction).
- **P-T2:** mechanical non-gauge check confirms neither pair is
  gauge-related (exhaustive over the 6 permutations, solving for λ > 0).
- **P-T3 (twins):** θ₁ feasible full patterns: (0,0,0), (1,0,0), (0,1,0),
  (0,0,1), (0,1,1) — 5 of 8 — each with FULL-DIMENSIONAL region (GP holds);
  θ₂ feasible set = the bitwise complements. Terminal state sets EXACTLY
  EQUAL (5 states): {((0,0),−6), ((1,1),−8), ((−1,0),−7), ((0,−1),−7),
  ((−1,−1),−8)} — as Prop 8.2 (M002) demands under GP.
- **P-T4 (twins):** the DADDs correspond under the **extended
  correspondence** (σ, s) ↦ (−σ, 1−s): level-1 states correspond by
  negation (σ₂ = −σ₁ exactly), feasible bit-sets by complement, and each
  joint's terminal state is identical. This correspondence is NOT a gauge
  element. If confirmed: **the DADD canonicalizes a documented
  non-identifiable pair** — C1's "modulo gauge" formulation is too narrow;
  the DADD-quotient sees through the σ(x)−σ(−x) symmetry that
  parameter-space identifiability cannot.
- **P-D1 (dupes):** all 8 full patterns feasible for both nets (units 1,2
  duplicate: mixed bits force the degenerate line {x₁ = 0}); 4 patterns
  full-dimensional (s₁ = s₂), 4 degenerate (s₁ ≠ s₂, region = segment).
- **P-D2 (dupes):** netA terminal states: 8 = 4 full-dim-realized
  {((0,0),0), ((3,0),0), ((0,1),1), ((3,1),1)} + 4 DEGENERATE-ONLY
  {((1,0),0), ((2,0),0), ((1,1),1), ((2,1),1)}; netB terminal states: the
  same 4 full-dim ones, its degenerate patterns' maps merging INTO them
  (3·σ + 0·σ collapses the two columns). **Naive terminal-set equality
  FAILS (8 ≠ 4): the honest C1 obstruction, exactly M002 Remark 8.1's
  degenerate-region mechanism.**
- **P-D3 (dupes):** quotienting degenerate-only terminal states (states
  with no full-dimensional realizing pattern) equalizes the sets: both
  reduce to the same 4 = the function's affine pieces. The repair works;
  C1's final form must either assume (GP) or quotient degenerate-pattern
  states explicitly.
- **Falsification:** any mechanical mismatch with the above invalidates the
  corresponding derivation; record and investigate before further claims.

## Scope notes

- Both pairs are shallow (H=1); the σ(x)−σ(−x) mechanism is the ONLY
  nontrivial shallow symmetry class (Ramakrishnan's classification), so a
  shallow positive result + duplicate handling covers the complete
  shallow same-function zoo modulo box-restriction (box-dead: D1 already).
- Deeper embeddings of the twin mechanism: follow-up (the correspondence
  σ ↦ −σ with bit-complement must then commute with deeper transitions —
  nontrivial, not claimed here).
- Raw: results/results.json. Utilities: exact `dim2d` (implicit-equality
  rank test over vertex enumeration — bounded systems only, i.e., with
  box constraints).
