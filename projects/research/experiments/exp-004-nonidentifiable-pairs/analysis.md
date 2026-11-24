# Exp-004 analysis — DADDs of documented non-identifiable pairs

Date: 2026-11-16 · Exact arithmetic (Fraction) throughout · all predictions
pre-registered in README.md before the run · raw: `results/results.json`.

## Outcome vs. pre-registered predictions

**Every prediction confirmed; zero falsifications.**

- P-T1 ✓ `func_equal_twins = true`, `func_equal_dupes = true` (exact
  500-point sampling; both pairs are globally same-function by
  construction).
- P-T2 ✓ Neither pair is gauge-related (`gauge_related_twins = false`,
  `gauge_related_dupes = false`; exhaustive over the 6 permutations,
  solving for λ > 0 — mechanical confirmation that both pairs are
  genuinely non-identifiable in the parameter sense).
- P-T3 ✓ θ₁ has 5 feasible full patterns — (0,0,0), (1,0,0), (0,1,0),
  (0,0,1), (0,1,1) — all with FULL-DIMENSIONAL regions (GP holds;
  `twins_all_full_dim = true`); θ₂'s feasible set is exactly the bitwise
  complement set. Terminal state sets EXACTLY EQUAL — the five predicted
  affine pieces ((0,0)−6, (1,1)−8, (−1,0)−7, (0,−1)−7, (−1,1)−8...
  precisely: {((0,0),−6), ((1,1),−8), ((−1,0),−7), ((0,−1),−7),
  ((−1,−1),−8)} — as Prop 8.2 (M002) demands under GP.
- P-T4 ✓ The DADDs correspond under the EXTENDED correspondence
  (σ, s) ↦ (−σ, 1−s): `twins_level1_negation = true` (θ₂'s level-1
  state is exactly −θ₁'s), `twins_bits_complement = true`,
  `twins_per_joint_terminal_equal = true`. This correspondence is NOT a
  gauge element (P-T2). **The box-DADD canonicalizes a documented
  non-identifiable pair.**
- P-D1 ✓ Both dupe nets: 8 feasible patterns, 4 full-dimensional
  (s₁ = s₂), 4 degenerate (s₁ ≠ s₂, dim-1 regions on {x₁ = 0}).
- P-D2 ✓ netA: 8 terminal states = 4 full-dim-witnessed
  {((0,0),0), ((3,0),0), ((0,1),1), ((3,1),1)} + 4 degenerate-ONLY
  {((1,0),0), ((2,0),0), ((1,1),1), ((2,1),1)} — exactly the predicted
  extras. netB: 4 states, 0 degenerate-only; its degenerate patterns'
  maps merge INTO the full-dim states (each state witnessed at dims
  {1, 2} — e.g. ((0,0),0) realized by both (0,0,0) [dim 2] and (0,1,0)
  [dim 1]).
- P-D3 ✓ `dupes_naive_terminal_equality = false` (8 ≠ 4): the honest C1
  obstruction, exactly through M002 Remark 8.1's degenerate-region
  mechanism.
- P-D4 ✓ `dupes_degenerate_quotient_equality = true`: after quotienting
  degenerate-only terminal states, both nets reduce to the same 4 states
  — the function's affine pieces. The repair works.

## Interpretation (what C1 must be)

1. **C1 as originally stated ("modulo gauge") is refuted in both
   directions** — and both refutations are informative:
   - Too WEAK: the twin pair is not gauge-related, yet its DADDs
     correspond perfectly — under the extended correspondence
     (σ, s) ↦ (−σ, 1−s), the σ(x)−σ(−x) mechanism of Ramakrishnan.
     DADD-isomorphism is a strictly coarser (more robust) equivalence
     than parameter identifiability: the DADD sees through the
     non-identifiability that defeats parameter-space reasoning.
   - Too STRONG: the duplicate pair breaks naive DADD-isomorphism — but
     precisely and only through degenerate-only terminal states
     (affine extensions off lower-dimensional regions, M002 Remark 8.1),
     and the degenerate quotient repairs it exactly.
2. **The full-dim-witnessed terminal states are function-determined with
   no conditions at all** (in these pairs: equal outright, no
   correspondence needed). This generalizes M002 Prop 8.2: the
   fingerprint needs no GP assumption if defined as the full-dim-witnessed
   SUBSET — GP only certifies the absence of extra junk states.
   Depth- and architecture-independent in the proof (to be written out
   as Theorem T-FP in M003). Bound on its power (soundness only, not
   completeness): f = |x₁| and g = −|x₁| share the piece-map set
   {x₁, −x₁} but differ on B — recorded as the honest limit.
3. **Refined central claim C1′ (shallow form)**: same function on B ⟹
   degenerate-quotiented box-DADDs isomorphic up to the correspondence
   group {gauge (G1) ∪ negation-complement (N1) ∪ free-parameter moves
   (D1 box-dead, D1′ box-alive-output-dead)}. Ramakrishnan's
   classification (σ(x)−σ(−x) is essentially the only nontrivial shallow
   symmetry beyond gauge/duplicates) makes a shallow C1′ theorem
   plausibly provable now; deep nets additionally need kink-propagation
   conditions (BBM P.c-type) for INTERMEDIATE states — the open frontier.
4. The twin correspondence closes exactly when the same-function
   identity holds: v·A₁ = 0 ∧ C′ = v·b₁ + C are simultaneously the
   function-equality conditions AND the diagram-correspondence
   conditions (to be written as Lemma N1, an iff). Elegant: the DADD
   quotient has exactly the symmetries the function has.

## Cost

< 5 s wall-clock, single-threaded CPU (Apple M1), exact rational
arithmetic. Utilities added: exact `dim2d` (implicit-equality rank test
over vertex enumeration — bounded systems), reusable for GP auditing of
any net's pattern regions.
