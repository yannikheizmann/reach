# exp-007 — Analysis (run 2026-11-16, exact rational arithmetic)

Verdicts against the pre-registered predictions in README.md.

**Implementation note (honest): the first run had a Part-D bug.** The
signature used `str(rp.forward(net, p))`, but `rp.forward` returns
`(output, pre-activations)` — so the first clustering grouped by
(function, internal pre-activations), which is nearly injective
(2850 buckets of ≤ 4) and made Part D's pairwise checks trivial.
Fixed to `rp.forward(net, p)[0]` (output only) and re-run; Parts A and B
were unaffected (they never touch signatures). First-run Part-D numbers
are void; everything below is from the fixed run.

## Part A — deep twin: 7/7 CONFIRMED

- **P-A1** f-equality: TRUE (n=500 exact).
- **P-A2** level-1 states identical: TRUE.
- **P-A3** level-2 states correspond under σ₂ ↦ −σ₂: TRUE (4 ↔ 4).
- **P-A4** joint sets correspond under (k₂, t) ↦ (−k₂, 1−t): TRUE.
- **P-A5** naive terminal sets exactly equal: TRUE.
- **P-A6** per-path accumulated dims correspond under (s₁,t) ↦ (s₁,1−t): TRUE.
- **P-A7** fingerprints equal: TRUE.

Reading: the N1 negation-complement transplanted to level 2 of a
[2,2,3,1] net closes level-by-level, exactly as the layer-local hand
derivation predicted (v·A₂ = 0 kills the x-dependence of v·m; the
terminal equality C′ − v·m = C is exact). This is a mechanical instance
of the M003 Thm 4.1 toolkit operating at depth: regime-preserving,
condition-satisfying moves at intermediate levels preserve the QDADD
correspondence. No new phenomenon.

## Part B — swallowed kink: the headline refutation CONFIRMED,
with one pre-registration miss on the naive junk

All three nets compute σ(x₂) globally (P-B1: eq_ref TRUE for all;
pairwise TRUE).

- **P-B2** level-1 feasible patterns: 4 / 4 / 2 — CONFIRMED
  (NB: all four quadrants; NB½: hyperplane {x₁=−½} inside B; NB₅:
  u₁ = x₁+5 ∈ [3,7] on B, bit s₁ forced, s₁=0 patterns B-empty).
- **P-B3** level-2 state counts: **4 / 4 / 2, all full-dim-reachable** —
  CONFIRMED. (Each level-2 state is reached by a full-dim level-1
  joint; verified mechanically.)
- **P-B4** control + headline: CONFIRMED.
  - Control (NB vs NB½, hyperplane moved but still crossing B):
    level-2 state keys biject via s₁ ↦ s₁ (same masked rows; biases
    (0,0,0) vs (½,½,0)/(0,0,0)); full-dim path sets EQUAL (13 = 13).
  - Headline (NB vs NB₅): level-2 states 4 vs 2; full-dim paths 13 vs 3.
    The abstract level-graded graphs are NOT isomorphic.

**THE HEADLINE: unconditional C1″-deep is REFUTED.** Two nets computing
the same function (globally, not just on B) have non-isomorphic QDADDs:
same terminal level, different intermediate level structure, with all
diverging states full-dim — this is not degenerate junk. Same function
does NOT determine the intermediate QDADD at depth.

The control isolates the mechanism: the failure is NOT the swallowed-kink
move itself (NB → NB½ preserves everything) but the **box-regime change**
— the swallowed hyperplane exiting B, which forces the level-1 bit and
collapses the level-1 pattern structure (4 → 2), hence the level-2 state
count. Kink-visibility-type conditions (BBM P(c) family, GM
cancellation-free) rule out this mechanism a priori (no swallowed kinks at
all), which is now seen to be necessary protection, not decoration.

- **P-B5** terminal sets: SPLIT VERDICT (pre-registration miss).
  - As written ("terminal sets of all three: EXACTLY EQUAL, {0-map,
    x₂-map}") the NAIVE reading is **REFUTED**: naive terminal sets are
    9 / 9 / 2 states. The 7 extra states in NB and NB½ are
    degenerate-path junk (mixed t₁≠t₂ paths on the diagonal region of
    the duplicate level-2 rows, and constant-0 masked-form paths).
    Instructive sub-phenomena:
    - NB½'s junk carries **±½ constants** (((−1,0),−½), ((1,−1),+½), …):
      the free form's bias leaks into degenerate-path terminal maps but
      never into full-dim states. Naive terminal sets are unstable under
      free-form moves even at fixed function.
    - NB₅'s naive set equals its fingerprint exactly ({0, x₂}): when the
      hyperplane exits B, the diagonal region no longer meets B and the
      junk vanishes entirely (the mixed-t paths become B-infeasible,
      not merely degenerate).
  - The intended claim — **fingerprints** exactly equal, matching the
    shallow reference FP of σ(x₂) — is **CONFIRMED**:
    fingerprints_all_equal_and_match_reference = TRUE, ref FP =
    {((0,0),0), ((0,1),0)}.
  - Lesson recorded: the hand derivation covered only full-dim paths;
    degenerate-path terminal junk was not hand-analyzed and was
    mispredicted. T-FP survives the refutation precisely where
    intermediate structure fails: terminal-level canonicity is
    unconditional; intermediate-level canonicity is not.

## Part D — shallow cluster self-check: CONFIRMED (after the signature fix)

Grid: 3280 width-2 nets (40 forms × pairs, weights ±1). Signature:
49 exact rational sample points; buckets by output values.

- Buckets: 2483; largest bucket 130 — the all-zero-on-B class (dead-dead
  form pairs + dupe-cancelling pairs (g,g)(1,−1)-type), exactly the
  D1/DUPE freedom structure predicted (P-D4, structural confirmation).
- Sampled/verified pairs: 3222 checked densely (n=300 exact, seed 999);
  **2013 verified same-function-on-B pairs**.
- **P-D1 fingerprint violations: 0 / 2013** — the T-FP machinery
  self-check at scale PASSES. (One violation would have been a major
  finding; none occurred. Consistent with M003 Thm 1.1.)
- **P-D2 naive junk differences: 28 pairs differ; ALL 28 degenerate-only**
  (every differing naive state lacks a full-dim witness). The L2 lesson
  replicates at scale: same-function shallow pairs differ only in
  degenerate junk. 0 full-dim violations.
- **P-D3 FP-equal but function-different pairs: 3568** across the grid —
  the T-FP soundness bound (|x₁| vs −|x₁|-type: e.g. f = σ(x₁−3)+σ(x₁−1)
  vs f = σ(x₁−3)−σ(−x₁+1): FPs both {x₁−1, 0}, functions differ) is
  COMMON, not exotic. Fingerprint equality is far from function equality.
- **Signature-collision note (methodological):** 1209 of the 3222
  same-signature pairs FAILED the dense check — the 49-point grid is a
  weak pre-filter. Mechanism (diagnosed directly): the corner triangle
  {x₁+x₂ > 3} ∩ B contains NO grid point (max grid sum 20/7 < 3), so
  every σ(x₁+x₂−3)-driven net shares the all-zero signature with
  genuinely-zero nets. The dense exact re-verification caught all of
  them; no claim rests on the pre-filter. Grid signatures at this
  resolution should not be trusted as function equality.

## Consequences for the programme

1. **C1″-deep (unconditional) is dead.** Record in M003 §4 as
   Example 4.5 + revised conjecture. The refined question: under which
   parameterization classes (kink-visibility / regime preservation) do
   intermediates become function-canonical? BBM P(c)-type conditions are
   the natural candidates and are now known to be load-bearing.
2. **The two-level semantics of the DADD is now sharply delineated:**
   - TERMINAL level (T-FP): function-canonical, unconditional, any
     depth (Part B is a depth-2 mechanical instance: three
     parameterizations, one fingerprint, equal to the shallow
     reference). A computable, canonical fingerprint of the function.
   - INTERMEDIATE levels: canonical for the PARAMETERIZATION'S
     INTERNAL COMPUTATION (move-class-canonical — Thm 4.1 toolkit,
     with Part A as a depth instance), NOT for the function.
   For interpretability this is arguably the right semantics: the
   diagram traces what THIS net computes internally; the fingerprint
   summarizes the function. For canonical-form/storage purposes, only
   the terminal level is function-canonical at depth without
   conditions. This division — not "the QDADD canonizes the function
   at all levels" — is the honest claim of the H001 arc.
3. **Naive terminal sets at depth are unstable** even under
   function-preserving moves (the ±½ junk constants) — the
   full-dim (QDADD) quotient is doing real work; naive DADDs are not
   usable as invariants at depth.

## Cost accounting

Pure Python, exact fractions. Full run: Parts A+B seconds; Part D
(3280 nets × 49 signatures + 3222 dense pair checks + 3280
fingerprint computations) ≈ 2 minutes on the M1, single process.
results/results.json ~ small. No approximations anywhere; all
comparisons exact.
