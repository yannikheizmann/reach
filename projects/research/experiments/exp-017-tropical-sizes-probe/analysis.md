# Exp-017 analysis: tropical sizes, the two QDADD-invisible walls

Run: 2026-11-18. ALL_TABLE_CHECKS_PASS (README §9, run-output.txt,
results/results.json). Machine time: probe 5.44 s (first execution,
18 FAILs → E-017-f) + 5.72 s (corrected, 853 checks ALL_PASS) + run
28.3 s (414 nets, exact Fractions, CPU-only). The honest trail:
E-017-a..e self-caught pre-probe; E-017-f probe-caught; tables
frozen before the registered run; the run is a pure adjudication.

## 1. The question and its answer

**OQ4:** what are the exact tropical-polynomial sizes (max-plus
split pieces, refinements, composites) for the trained-state nets of
this programme, and how do they sit relative to the QDADD
reader-sign class hierarchy of exp-015?

**Answer, three layers:**

1. **The sizes are exactly the registered tables.** For all 408
   grid nets (8 phase classes × wall strata × w-mirrors) and the
   exp-016 six: per-parent cell counts, glued composite sizes
   P_B/Q_B/ref_B/f_B, FD totals, and certified-global P_R² match
   §4.1/§4.2/§4.3 with every split rule (E-017-c/d/f) — 0
   discrepancies in 414 nets.

2. **The tropical data refines the QDADD census at exactly two
   walls, and nowhere else.** Grouping the grid by the exp-015
   reader-sign table_key gives 15 census classes. The full
   tropical signature (per-parent tuple + global tuple) is constant
   on 8 of them and splits on 7 — every split is one of:
   - the **reader-sign wall** (E-017-e): inside the 56-member CIIb
     class, ν=0 members have Q_B = 1 (Q = σ(z₁) = u₁ affine on B)
     vs Q_B = 2 for ν≠0 (Q = u₁+(1−ν)x₂⁺ carries the {x₂=0} kink);
     the witness pair (1,3,0)/(1,3,−1/2) shares its census class —
     the wall is tropical-visible, QDADD-invisible;
   - the **composition-cancellation wall** (E-017-d/f): at ν=1 the
     x₂-strengths of σ(z₁) (−ν) and σ(z₃) (+1) cancel in
     P = σ(z₁)+σ(z₃): the B⁺/D⁺ piece forms u₁ and u₁+(1−ν)x₂
     coincide, merging P_B (CI 4→3, CIIa 3→2, CIIb 2→1) and, on the
     certified global composite, P_R² (4→3 in all four ν>0 classes).
   **0 unpredicted splits.** The two mechanisms are the complete
   list, in this universe, of size-relevant structure the reader
   census cannot see.

3. **The composite geometry is maximally degenerate.** P-F: on
   every net and every parent, the pruned Newton polygon of P is a
   point or a segment (≤ 2 surviving monomials out of ≤ 2^|J⁺| ≤ 8
   candidates). No triangle, no parallelogram ever occurs: P is
   tropically a max of ≤ 2 affine monomials per parent. The only
   factorization is the trivial row structure.

## 2. What the box hides (the box-vs-global taxonomy)

Certified boxes (M = 2..23 over the universe, exact) expose the
global composite:

| class | P_B → P_R² (ν≠1) | P_B → P_R² (ν=1) | what B hides |
|-------|------------------|------------------|--------------|
| CI/CIo/CIm | 4 → 4 | 3 → 3 (CI only) | nothing |
| CIIa | 3 → 4 | 2 → 3 | the far-side 0-piece |
| CIIb | 2 → 4 | 1 → 3 | the far-side 0-piece + the x₂-piece |
| CIII | 2 → 4 | 2 → 3 | the u₁-piece + the sum-piece |
| CIIIo/CIIIp | 2 → 4 | — (no ν=1 members) | the u₁-piece + the sum-piece |

D4 (the six) is the pure designed instance: u₁ = x₁+3 crosses
outside B, so P_B = 2 while P_R² = 4 — the box hides two pieces,
exactly the D1-vs-D4 comparison exp-016 designed. The ν=1 row is
the E-017-f discovery: the global merge eats one far-side piece in
CIII (gap 2→1), while CI/CIIa/CIIb keep their gaps (the merge
removes one piece on each side).

Reading: the QDADD tree (FD paths) is box-local by construction;
the tropical sizes come in a box-local flavor (P_B) and a global
flavor (P_R²), and the difference is a monotone function of the
class geometry — the certified-box machinery computes it exactly,
with M small. For storage claims this means a composite-global
tropical representation must budget for the far side even when
trained-state evaluation only ever visits B.

## 3. P-E refined: what the inequality chain actually says

regions(f) ≤ refinement ≤ FD-paths held in all 414 nets, and the
right inequality is strict in all 414. The registered "iff
cancellation merges exist" refines to an operational law, verified
per-net:

> f < refinement ⟺ there exist adjacent (P,Q)-cells with equal
> f-forms.

The family's z₁/z₂ dupe (outw = (1,−1,1)) always cancels f to
σ(x₂) — but the cancellation only SHRINKS the count where the
refinement separates a pair that f reunites: in CI/CIo/CIm/CIIa the
refinement is ≥ 3 while f = 2 (strict); in CIIb/CIII/CIIIo/CIIIp
the refinement already equals f = 2 (equality — the refinement has
no excess joint structure). The six (Q ≡ 0): f = P, refinement = P,
equality by construction. Conjecture-grade, universe-limited (the
grid is a 1-parameter family with a fixed dupe; the six fix Q ≡ 0).

## 4. Methodological notes

- **The probe earned its keep.** The first probe execution caught
  E-017-f: a second-order error in my own correction (E-017-d
  compared σ(z₁)'s form u₁−νx₂ instead of P's D⁺-form
  u₁+(1−ν)x₂ — and missed that the merge lands inside B throughout
  CI). 18/853 checks failed, all one mechanism; the corrected
  tables then passed 853/853 and the run 414/414. The
  pre-registration/probe/run split caught in 5 seconds what
  hand-derivation missed twice.
- **Cross-validation stack:** per-parent LAW (paths =
  cells·2^z) recomputed and re-verified 414×; f_B vs exp-014
  analyze() (82 probe nets); FD vs exp-013 EXPECTED_FD (408);
  masked forms vs the exp-007/002b machinery sig2 (asserted on
  every machinery state); the certified box vs the small box on
  gap-0 classes.
- **Costs:** probe 2×~5.6 s, run 28.3 s, single CPU, exact
  rationals; results.json ~650 KB. No randomness anywhere.

## 5. Consequences for the programme

- **E3/OQ4 status:** the tropical-size layer is now exactly
  computed and exactly positioned: it is a strict refinement of the
  exp-015 census, with the two walls as the complete refinement
  boundary (universe: [2,2,3,1] W1=I ν-family + the six). Any
  storage-efficiency claim for tropical representations must now
  cite: piece counts (P_B, Q_B, refinement, f_B, FD), the
  box-vs-global gap, and the two walls — all machinery-computable.
- **The walls are physics, not artifacts:** both walls are exact
  arithmetic coincidences (ν=0 kills a kink's strength; ν=1 cancels
  two strengths) that the reader-sign census is structurally blind
  to — the census reads sign tables, not strengths. This predicts:
  strength-carrying refinements (tropical, semidefinite) will
  generically split census classes; the question for d>2 / n>2 is
  whether NEW wall types appear (M004-adjacent).
- **M005 addendum candidate:** the two-wall completeness statement
  is conjecture-grade for this universe; a formal statement would
  need: (i) the census classes are exactly the level-set structure
  of (dims1, path tables, FD terms) over the grid — done in
  exp-015; (ii) the tropical signature is a function of
  (reader-sign class, ν∈{0,1} flags) — verified 408/408 here.
  Recording as a remark, not a theorem: the universe is too narrow
  to bear a general claim.

## 6. Next steps (per STATE)

- E2 evaluation-efficiency direction (the sizes are now known;
  the efficiency question can be posed exactly);
- M004 d>2 verification (do the two walls persist; new walls?);
- Claim-A formal proof mini-project (exp-016, independent);
- Conjecture ε₁ general necessity (exp-016 follow-up).
