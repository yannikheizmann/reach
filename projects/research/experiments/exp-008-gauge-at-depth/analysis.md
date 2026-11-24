# exp-008 — Analysis (run 2026-11-16, exact rational arithmetic)

Verdicts against the pre-registered predictions in README.md.

**ALL PREDICTIONS CONFIRMED (after one construction bug caught by the
pre-registration itself — see below).**

- **P-1** f-equality: TRUE for both pairs (n=500 exact).
- **P-2** level-1: the state key of N′ is EXACTLY the expected
  renaming (λ₁=(2,3,½) row-rescaling + φ₁=swap(1,2) permutation of
  N's masked forms); joint bit-sets relabel with NO flips;
  per-pattern accumulated dims IDENTICAL.
- **P-3** level-2 keys: N vs N′ — **LITERALLY EQUAL SETS** (7 = 7):
  the interface computation W′·diag(s′)·M′ = W·diag(s)·M holds
  verbatim (λ cancels between the compensated consumer column and the
  rescaled producer row; φ un-permutes between the column index and
  the bit index). N vs N″ — the level-2 keys are exactly the
  λ₂=(3,¼) row-rescalings of N's, as predicted.
- **P-4** full-pattern structure: N vs N′ — 14 = 14 paths; each
  (s₁,t) ↦ (φ₁(s₁),t) has IDENTICAL accumulated dim, the SAME level-2
  key, and the SAME terminal. N vs N″ — same, with the level-2 key
  renamed by the expected λ₂ map.
- **P-5** terminal state keys: LITERALLY EQUAL across all three nets
  (naive sets 10 = 10 = 10 — even the degenerate junk is identical,
  consistent with the lemma: everything downstream of the gauged
  level is literally unchanged); fingerprints equal.

**The hand-proved lemma (to be recorded as M003 Lemma 4.6) is
mechanically confirmed at depth.** Combined with the firsthand-verified
external identifiability results, this yields the conditional deep
canonicity corollaries:

- **C1″-deep-P** (BBM route): same widths + both nets satisfy
  box-adapted conditions P + same function on B ⟹ BBM Thm 7 gives
  BBM-Def-3 equivalence ⟹ Lemma 4.6 gives QDADD isomorphism with
  equal terminal values.
- **C1″-deep-generic** (GM route): for every architecture nᵢ ≥ 2 the
  identifiable open set U of GM Thm 4.10/4.13 is nonempty; N ∈ U and
  same function ⟹ gauge-equivalence ⟹ Lemma 4.6.

Coherence with the exp-007 refutation: Example 4.5's swallowed-kink
family VIOLATES the conditions of both routes (BBM P.a: the
[2,2,3,1] widths increase toward the output, and P.c: the u₁-kink is
not propagated to the output; GM: the duplicate-row cancellation is
exactly what cancellation-freeness excludes). The unconditional
refutation and the conditional corollaries do not collide: the
conditions are precisely what excises the counterexample stratum.

## Implementation note (honest)

The first run FAILED P-1 (function inequality) — the net literals
were malformed: inside the row constructor, fraction pairs written as
plain tuples became integer rows (e.g. `(1, 2, 1, 2)` → [1,2,1,2]
instead of [½,½]), silently changing the matrices. The pre-registered
falsification check (function equality must hold for ANY gauge
instance) caught the construction error immediately, exactly as
pre-registration discipline intends. Fixed literals, re-run: all
predictions confirmed. The lemma's computation was never in question
(it is a two-line algebraic identity); the first-run failure was a
net-construction typo, recorded here for completeness.

## Cost

Three [2,3,2,1] nets, ≤ 32 full patterns each, exact arithmetic,
seconds. results/results.json.
