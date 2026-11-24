# exp-008 — Gauge-at-depth: the DADD/QDADD is invariant under BBM-Def-3
# equivalence (permutations + positive rescalings) at every hidden level

Status: **PRE-REGISTERED (2026-11-16), not yet run.** All predictions
were hand-derived BEFORE any mechanical run, from the layer-local
computation to be recorded as M003 Lemma 4.6:

  Under a level-h gauge element (permutation φ_h, strictly positive
  scalings λ_h; producer rows rescaled/permuted, consumer columns
  compensated by 1/λ and un-permuted), the level-(h+1) masked forms
  satisfy W′·diag(s′)·M′ = W·diag(s)·M with s′ = φ_h(s) (no bit flips:
  λ > 0), because the λ factors cancel between the compensated column
  and the rescaled row and the permutation un-permutes between the
  column index and the bit index. Hence: levels < h state keys
  literally equal; level-h keys renamed (row scaling + permutation);
  levels > h keys LITERALLY equal; accumulated regions identical
  ({λg ≥ 0} = {g ≥ 0}); terminal keys and maps literally equal.

This is the bridge lemma for conditional deep canonicity: BBM Thm 7
(same widths + conditions P + same function on B ⟹ BBM-Def-3
equivalence; verified firsthand, VERIFY-002) and GM Thm 4.13
(identifiable open set per architecture; verified firsthand,
VERIFY-003 B2) both output gauge-equivalence; Lemma 4.6 converts it
to QDADD isomorphism. exp-008 is the mechanical instance check of the
lemma's computation at depth.

## Nets

N = [2,3,2,1]:
  L1: A₁ = [[1,0],[0,1],[1,1]], b₁ = (0, 1/2, −1)
  L2: A₂ = [[1,−1,2],[0,1,−1]], b₂ = (1, −1/2)
  out: W = (1, 2), C = 3/4

N′ = level-1 gauge of N: λ₁ = (2, 3, 1/2), φ₁ = swap(1,2):
  L1: unit 1 = 2·(row 2) = (0,2) @ b=1; unit 2 = 3·(row 1) = (3,0) @ b=0;
      unit 3 = (1/2)·(row 3) = (1/2,1/2) @ b=−1/2
  L2: columns: [:,1] = A₂[:,2]/2 = (−1/2, 1/2);
      [:,2] = A₂[:,1]/3 = (1/3, 0); [:,3] = A₂[:,3]/(1/2) = (4, −2)
      → A₂′ = [[−1/2, 1/3, 4],[1/2, 0, −2]], b₂′ = (1, −1/2)
  out: unchanged (1, 2) @ 3/4

N″ = N′ + level-2 gauge: λ₂ = (3, 1/4), φ₂ = identity:
  L2 rows scaled: A₂″ = [[−3/2, 1, 12],[1/8, 0, −1/2]],
      b₂″ = (3, −1/8)
  out columns compensated: W″ = (1/3, 8) @ 3/4

Hand checks (recorded before the run): f_N = f_N′ = f_N″ on all of R²
(BBM Prop 4 / our G1(a); the σ(λu) = λσ(u) cancellations are exact).

## Predictions

- **P-1** f-equality: func_equal(N, N′) and func_equal(N, N″), n=500
  exact — TRUE.
- **P-2** Level-1 states: 1 each; keys of N′ = the renamed (permuted
  + positively rescaled) version of N's — NOT equal as keys, but
  bijecting under the row map; level-1 JOINT bit-sets: N′'s feasible
  patterns = φ₁-relabelings of N's (no flips); per-pattern accumulated
  regions IDENTICAL.
- **P-3** Level-2 state keys: N and N′ have LITERALLY EQUAL level-2
  state key sets (the cancellation computation); N″'s level-2 keys =
  positively-rescaled renamings of N's (λ₂ row map, φ₂ = id).
- **P-4** Full-pattern structure: for each (s₁, t) of N, N′ has the
  pattern (φ₁(s₁), t) with LITERALLY IDENTICAL accumulated region
  (equal dims), reaching the SAME level-2 key and the same terminal.
- **P-5** Terminal state keys: all three nets LITERALLY EQUAL; naive
  terminal sets equal; fingerprints equal.
- **P-6** QDADD isomorphism: trivially (identity/renaming maps).

## Falsification criteria

Any literal inequality at levels ≥ 2 for the N/N′ pair (or at the
terminal level for N/N″) breaks the interface computation — re-derive
before any use of Lemma 4.6 in M003. A P-2 failure (bit flips or
region changes at level 1) would indicate the positive-scaling
invariance of half-spaces is misimplemented in the machinery.

## Cost

Three [2,3,2,1] nets; ≤ 2³·2² = 32 full patterns each; exact
arithmetic; seconds.
