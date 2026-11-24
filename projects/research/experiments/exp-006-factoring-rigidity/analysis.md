# exp-006 — Analysis (run 2026-11-16, exact arithmetic)

**Outcome: ALL SEVEN pre-registered predictions confirmed exactly.**
(`results/results.json`; every value below matches README.md §4 verbatim.)

| Prediction | Expected | Observed | Verdict |
|---|---|---|---|
| P-E1 same function | θ₁=θ₂=ref (500 exact samples each) | all three `true` | ✓ |
| P-E2 non-gauge | gauge_related False both directions | both `false` | ✓ |
| P-E3 fingerprint | FP equal, size 2, {((1,1),0), ((1,0),0)} | exactly that, `fp_equal: true` | ✓ |
| P-E4 naive junk | sets differ; 6=6; θ₁-only {(2,0),(0,1)}, θ₂-only {(2,2),(0,−1)}, shared 4 incl. ((2,1),0), ((0,0),0) | exactly that | ✓ |
| P-E5 QDADD iso | 1 level-1 state each; edge targets = FP; equal | all confirmed; `edges_are_fingerprint: [true,true]` | ✓ |
| P-E6 rigidity | direction multisets differ; NO zero-sum subsets; no dupe pairs; no dead rows; no constant forms | all confirmed (7 subsets enumerated per net) | ✓ |
| P-E7 difference net | Θ ≡ 0 on B | `true` | ✓ |

## What this establishes (with M003 §4 revision)

1. **The Factoring Lemma is REFUTED (fixed width).** θ₁, θ₂ are the same
   width, the same function on ALL of R² (P-E1: both equal the reference
   x₁+σ(x₂) net; P-E7: the difference net is identically zero on B, and it
   is already-reduced paired form, hand-checked), are not gauge-related
   (P-E2), and the rigidity preconditions hold on BOTH nets (P-E6): no
   DUPE-merge pairs, no dead rows (so no DUPE-split, no KM), no constant
   forms (no CA), and NO nonempty N1′-applicable subset. By the induction
   argument (M003 Thm 4.3): the orbit of each net under
   ⟨G1, DUPE, KM, CA, N1′⟩ at fixed width 3 is exactly its gauge orbit,
   and the sign-normalized direction multisets {(1,0)×2,(0,1)} vs
   {(0,1),(1,1)×2} differ — so no move chain connects them. Same function
   ⇏ move-connectivity. His Thm 3 case 2 governs the DIFFERENCE NET's
   class, not pair connectivity.
2. **C1″-shallow is instantiated and stands.** Despite move-disconnectedness,
   the QDADDs are isomorphic as abstract level-graded graphs with exactly
   equal terminal values (P-E3, P-E5): each is the single-source star onto
   FP = {((1,1),0), ((1,0),0)} — the T-FP fingerprint of f = x₁+σ(x₂) on
   B (affine pieces: x₂ ≥ 0 region map (1,1)·x; x₂ ≤ 0 region map (1,0)·x).
   Canonicity does NOT need the move group; T-FP delivers it directly.
3. **The naive DADD is not canonical — again, and now with shared junk.**
   The naive terminal sets differ (P-E4) and, notably, the junk OVERLAPS
   partially (both nets produce the degenerate-only states ((2,1),0) and
   ((0,0),0)): junk is parameterization-dependent even where it coincides.
   Consistent with the L2 lesson (junk lives only in degeneracy): all
   differing states are degenerate-only (the full-dim states coincide).
4. **Scope honesty.** The refutation is at FIXED width (the setting of
   M003 Thm 4.1: same-width nets, moves within Ω(2,3,1)). Whether
   varying-width connectivity (padding with dead rows, allowing dupe-splits
   of freed dead rows into opposite-weight live pairs) connects the pair
   is OPEN: the per-form-class live-weight profile is not invariant under
   N1′ with rescaled forms, so the easy obstruction dies; no claim either
   way (M003 §4 remark). Box-completeness (open problem 2 in M003 §5) is
   untouched: the pair here is GLOBALLY equal.

## Honest accounting

- Hand derivation had two sign slips (caught before the run — recorded in
  README §5); the mechanical run is the authority and matches the
  corrected hand derivation on every value.
- Cost: < 2 s pure-Python exact arithmetic on the M1 (well under the
  pre-registered estimate).
- Negative result preserved: the Factoring Lemma (a plausible-sounding
  bridge between Ramakrishnan's difference-net classification and pair
  connectivity) is FALSE. The positive rescue: C1″-shallow (Thm 4.2 in the
  revised M003 §4) — the correspondence is direct, not move-generated.
