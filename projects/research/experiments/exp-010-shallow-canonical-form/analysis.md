# exp-010 — Analysis (run 2026-11-16, exact rational arithmetic)

Verdicts against the pre-registered predictions in README.md.

## Core theorem CONFIRMED (Claim K, both directions)

- **P-1** Construction soundness: all 3280 grid nets: canonical
  form ≡ original (300-pt exact sample). CONFIRMED.
- **P-2a** Within-key: 2076 pairs checked, 0 mismatches —
  same key ⟹ same function (sampled). CONFIRMED.
- **P-2b** Signature collisions: 1206 same-49-sig sampled-different
  pairs, 0 with equal keys — different function ⟹ different key,
  on every collision pair. CONFIRMED. (The 49-point signature has
  1206 collisions on this grid; the canonical key has ZERO — the
  key is a strictly better function-identity certificate, at
  O(width) exact cost + 3 forward evaluations.)
- **P-2c** The Part-D "verified" pairs recomputed: 2016 sampled-equal
  pairs, 0 key mismatches — no Part D sampling artifacts. (2016/1206
  vs Part D's 2013/1209: same total 3222 classified pairs, different
  rng draw split in the ≥ 30-capped buckets — expected, not a
  discrepancy.) CONFIRMED.
- **P-3** Partition equality: 2639 keys = 2639 canonical forms;
  no key class spans two signature buckets; 2483 signature buckets
  are coarser (collisions only inflate buckets). CONFIRMED.
- **P-4** Hand instances ALL EXACT: the **E-pair θ₁ ≡ θ₂
  canonicalize identically** to {σ(x₂)w1, σ(x₁+3)w1}, C = −3 —
  the exp-006 fixed-width rigidity pair is unified at the
  box-canonical level; the x₁-family (in-box pair, left-external,
  right-external) all ↦ {σ(x₁+3)w1}, C = −3 — the M003 §5
  open-2 non-confluence witness is resolved by the canonical form
  (the reducing moves alone were insufficient; the direct
  construction is not move-constrained). CONFIRMED.

## The minimality lemma was WRONG — caught by the run, corrected,
## re-verified

- **Recorded MISS (P-5 width expectation):** I pre-registered
  "canonical widths 0/1/2 on this grid; canonical width ≤ grid
  width" and a minimality lemma ("single units have zero
  residual"). The run REFUTED both: 1388 of 2639 classes have
  canonical width 3 from width-2 nets.
- **Mechanism (derived during analysis):** a crossing unit with
  NEGATIVE primitive scale (λ < 0) carries an affine remainder:
  wσ(λt) = w|λ|σ(t) + wλt (from σ(−t) = σ(t) − t). So a kink
  unit can double as the affine carrier; the canonical form
  (all-λ⁺ convention + separate affine unit) is canonical but
  NOT always minimal.
- **Correction (orientation absorption):** flip a subset S of kink
  units (form t ↦ −t, weight J unchanged — the jump J = w|λ| is
  invariant); the flipped units' affine remainders Σ_{i∈S} −Jᵢtᵢ
  cover the residual gradient g iff Σ_{i∈S} Jᵢaᵢ = −g, with
  C = c + Σ_{i∈S} Jᵢβᵢ. Choose S deterministically (first in
  (size, lex) order) ⟹ the MINIMIZED form stays canonical per
  class. **Corrected minimal-width formula:**
  width_min = #functional-kinks + [g ∉ flip-span{−Jᵢaᵢ}].
- **P-1b** Minimized soundness: all 3280 ≡ original. CONFIRMED.
- **P-4 additions** (hand-derived during the correction):
  σ(x₁)+3−x₁ ↦ {σ(−x₁)w1}, C = 3 (width 1: antiparallel affine
  absorbed by the flip); {σ(x₁)w1, σ(−x₂)w1} ↦ ITSELF (the flip
  recovers the original net exactly). Both CONFIRMED exactly.
- **P-5 final:** minimized width distribution {0: 3, 1: 236,
  2: 2400} — NO class exceeds the grid width; 1476 classes shrunk
  (1388 from width 3 → 2; 88 from 2 → 1). Consistent with the
  corrected minimality formula throughout.

## E4 deliverable (scoped honestly)

For shallow nets on B (any width; d = 2 mechanically verified,
the construction and proof are dimension-generic):
1. **Exact function identity:** canonical key equality ⟺
   same function on B — no sampling, O(width) exact arithmetic +
   3 forward evals; strictly stronger than the 49-point signature
   (1206 collisions → 0).
2. **Canonical parameter representation:** unique canonical form
   per class; the minimized variant additionally achieves the
   exact minimal width with a deterministic flip-set choice.
3. **Storage:** class representatives (the zero class: 112 grid
   nets ↦ one empty form; largest-class report confirms).
4. **Interpretability:** the canonical form IS f's kink structure
   (hyperplanes + jumps + residual) made explicit — the DADD
   program's "alternative representation" thesis realized at the
   shallow level: parameter space collapses onto a function-
   determined canonical point.

## Reconciliation with the deep results (recorded in M004)

- M003 Thm 4.3 (fixed-width move rigidity) STANDS: it is a
  statement about the fixed-width move graph; the canonical form
  is a direct construction, not a fixed-width move chain. The
  E-pair shows both are true simultaneously: rigid at width 3,
  canonically identical at the function level.
- The shallow/deep ASYMMETRY sharpens the two-level semantics:
  shallow nets possess a function-determined canonical
  PARAMETER form (M004); deep nets do not (M003 Example 4.5 +
  exp-009's ≥ 3 QDADD classes in one fiber). The QDADD's
  intermediate levels remain the honest record of what a deep
  parameterization computes internally; the canonical form is
  what the shallow function IS.

## Implementation notes (honest)

- Two smoke-test instances were initially miswritten (box-live
  σ(x₁+3) used where box-dead σ(x₁−3) was meant) — the CODE was
  right; the instances were fixed before the full run.
- rp.forward returns (output-vector, pre-activations): scalars
  need [0][0] (the known exp-007 lesson, hit again in first-run
  residue fitting; caught immediately).
- The vacuous drafting check `... or True` in P-3 was removed
  pre-run; the real bucket-union check is
  key_classes_spanning_buckets = 0.

## Cost

3280 nets × (key + 300-pt canonical check + 300-pt minimized
check) + 3222 classified bucket pairs × 300 samples: ~4M exact
forward evaluations, minutes on CPU. results/results.json.
