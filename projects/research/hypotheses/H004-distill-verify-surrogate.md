# H004 — Distill-to-structure with exact residual certification: the wall machinery as a VERIFIER, not a representation

Status: **preregistered** (P2 leg registered as exp-048 —
knowledge/frontiers/FH/PREREGISTRATION-H004-EXP048.md, FROZEN at the
exp-038b landing 2026-11-21 per the recorded sequencing decision; P1
leg = FC-P4's registered rand13 cross-validation gate; executor to be
written only after FC-P4 lands, then registered NOT LAUNCHED and
appended to the frozen queue tail). Prior-art anchors verified
first-hand (below). Per GOAL.md §18 the P2/P3 results remain
exploratory until run + second-hand adjudication.

## Central insight

exp-024 falsified the walls line as an EFFICIENCY representation at
trained scale, and F-C's certificates prove cohort nets are NOT exactly
representable at low additive grades. But exact non-representability says
NOTHING about APPROXIMATE distance: the separating-measure certificates
put each cohort function OUTSIDE span(atoms, K≤3) exactly, while its
L∞-distance to that span could be tiny or large — an open quantitative
question the exact programme cannot answer from its own machinery.

Flip the roles: FIT a small structured surrogate ĝ (a K-term hinge-product
expansion — the same atom families F-C already built) by least squares,
and CERTIFY sup|f−ĝ| per arrangement cell EXACTLY with the cell-wise
machinery (the exp-037/038 verifier, extended to degree-K differences for
FC-P4 anyway). The wall machinery stops being the representation and
becomes the verifier (interchangeability IN from F-A/F-C). The trade-off
currency is CERTIFIED ERROR ε₀, not exactness; the storage claim, if any,
belongs to ĝ.

## The claim family (each needs its own status)

- **P1 (certifier).** For PWL f and PWL ĝ, the per-cell coefficient
  comparison certifies sup|f−ĝ| on the box exactly, cell by cell, with
  no sampling — f−ĝ is PWL, so its per-cell sup is attained at a vertex
  of the common refinement; the degree-≤K hinge-product case is the
  FC-P4 cell-wise extension. *Expected support: constructive.* Cheapest
  test: cross-validate on rand13 (known-good/bad cells) exactly as the
  FC-P4 prereg already demands — the machinery is shared, zero new
  infrastructure.
- **P2 (decay curve).** Define dist_K(f) := min over K-term expansions of
  the certified L∞ residual (least-squares fit over exact per-cell
  samples, then certify). The QUESTION: does dist_K decay geometrically
  in K for cohort nets, or stall? Falsifier firing = success either way:
  - geometric decay ⇒ the degeneracy pocket is FAT in L∞ even though it
    is empty in exact span — the boundary theory's honest quantitative
    companion (exactness is rare, near-exactness is cheap);
  - stall (dist_K ≫ 0 for all K ≤ 4) ⇒ the certificates have quantitative
    bite: cohort functions are FAR from low-grade spans — a real
    approximation-theoretic separation that strengthens F-C.
  Cheapest test: 28-net cohort, K = 1..4, exact least squares over per-
  cell samples, cell-wise certification of the residual. All machinery
  exists (rref_solve + the cell-wise layer).
- **P3 (storage trade, aspirational).** If P2 decays, a certified
  surrogate at tolerance ε₀ beats REGION storage (and possibly NET
  storage) at cohort scale — the programme's first honest storage claim
  of the post-exp-024 era, scoped to the cohort and stated with the
  certification cost included (GOAL §6 cost honesty). Not run before P2.
- **P4 (trained-scale probe, deferred).** The trained nets (exp-024's
  36) have known certified W; their dist_K curve is the scale-adjacent
  question. Deferred until P2 lands.

## Prior art (anchors to verify firsthand before any novelty claim)

- Distillation (Hinton et al.) and verified/compiled distillation;
  "distill-and-verify" pipelines in the formal-methods-for-ML literature
  (anchor-verify: e.g., ReluVal/ERAN-adjacent work on simplified
  surrogates with guarantees).
- Approximation theory of ReLU/ridge splines: dist to ridge-function
  spans (Petrushev/Maiorov ridge approximation; Osher/Boyd frame
  sparsification). **Closest mathematical home — verify.**
- Certified reduced-order modeling / model order reduction with error
  bounds (PDE world) — the same obstruction (exact reduction rare),
  solved by certified tolerance (the §4 steal).
- The F-C certificates themselves (exp-028/037) as the exact-side
  counterparty.

## Expected failure cases

- Least-squares fits at K = 4 over ~6800 atoms are a large dense solve in
  exact arithmetic — may need float-first + exact-refine or subset-of-
  atoms selection; cost honesty required (report the solve cost).
- The certified sup is attained at refinement vertices; if f−ĝ's
  refinement cells are many, the certification cost may exceed the fit
  cost — measure both (GOAL §6).
- dist_K may stall for structural reasons (e.g., f needs a specific
  5-form direction) — a stall at K=4 with decay visible at K=1→4 is
  still a result; only a uniform stall across K is the refutation
  branch.

## Success / refutation criteria

- Support: the P2 curve measured on the cohort with a stated decay law
  (or stall law), cell-wise certified, with fit + certification costs
  reported.
- Refutation of the niche: certified residuals cannot be computed at
  feasible cost, or the fits are so poor the surrogate family is
  pointless (uniform stall) — record and park.
- Either outcome feeds F-C's boundary theory quantitatively (cross-
  pollination is the point of the family).

## Prior-art update (2026-11-20, websearch-verified at abstract level)

- **Klusowski–Barron (approximation by combinations of ReLU/squared-ReLU
  ridge functions with ℓ¹/ℓ₀ controls)** — the closest approximation-
  theory home for P2's dist_K decay: sparse ridge combinations' L2
  error rates are established. H004's P2 measures the COHORT-SPECIFIC
  certified L∞ curve with the exact cell-wise certifier — an
  instrument, not a new rate theorem. Verified at abstract level.
- **PWA abstractions with bounded error** (arXiv:2602.06737 and
  successors): replace activations by PWA + bounded error for
  verification — certified-tolerance surrogates exist in the
  verification world; H004's niche is the exact-arithmetic
  cell-wise certifier (no relaxation gap) applied as a REPRESENTATION
  quality instrument.
- **Metric entropy / n-widths of shallow nets** (arXiv:2101.12365) —
  the asymptotic side of "how well can K terms do"; cohort-level
  exact measurement is complementary, not competing.

## DATED UPDATE 2026-11-20: all three prior-art anchors VERIFIED
## first-hand; the prereg sequencing decision recorded

Abstract-level anchors upgraded to first-hand (webfetch, full text or
abstract + structure as noted):

- **Klusowski–Barron** (arXiv:1607.07819v3 = IEEE Trans. Info. Theory
  64(12):7649–7656, 2018) — FULL TEXT read via the arXiv HTML mirror
  (theorems and proof structure): m-term ReLU ridge combinations with
  ℓ¹-bounded inner parameters achieve L∞ error
  ≤ c·v_{f,2}·√(d+log m)·m^{−1/2−1/d} (Thm 2); squared-ReLU with
  v_{f,3} < ∞ improves to c·v_{f,3}·√d·m^{−1/2−1/d} (Thm 3); §2.2
  companion LOWER bounds (near-optimality); §3 L² with ℓ⁰ inner
  sparsity (error inversely proportional to inner ℓ⁰, sublinear in
  outer ℓ⁰). POSITIONING CONFIRMED, with a sharpening: their
  dictionary is SINGLE ridge functions; F-C's atoms are hinge
  PRODUCTS (degree-K products of hinge factors) — a different
  dictionary, so H004-P2's dist_K spans are not their rates
  restated at cohort level. Their rates are EXISTENCE bounds under
  spectral conditions (v_{f,s} < ∞); H004-P2 measures the ACTUAL
  certified L∞ curve per cohort net — the instrument claim stands.
- **PWA abstractions with bounded error** (arXiv:2602.06737v2,
  Schwartz, Nagesh, Sankaranarayanan, Kaur, Sahai, Jha; Feb 2026,
  rev. Aug 2026) — abstract + structure verified first-hand:
  optimized PWA abstractions of activations with per-node error
  budgets, DP/knapsack piece allocation, for RANGE VERIFICATION.
  Confirms the certified-tolerance-surrogate paradigm exists in the
  verification world; H004's niche as recorded (exact-arithmetic,
  cell-wise, no-relaxation-gap certifier used as a REPRESENTATION-
  quality instrument on the wall machinery) is not their setting.
- **Siegel–Xu** (arXiv:2101.12365v10 = Found. Comput. Math. 2022,
  merged with 2106.14997) — abstract verified first-hand: sharp
  bounds on approximation rates, metric entropy, and n-widths of
  shallow-net variation spaces via smoothly parameterized
  dictionaries. The asymptotic side; cohort-exact measurement is
  complementary. Confirmed.

PREREG SEQUENCING DECISION (recorded, binding on development order):
H004's P1 certifier leg IS FC-P4's degree-≤K cell-wise extension —
its cross-validation (rand13 known-good/bad cells) is already a FC-P4
prereg demand. H004's prereg will therefore be written TOGETHER WITH
(or immediately after) FC-P4's execution design, once exp-038b lands
and FC-P4 unblocks — NOT before, to avoid designing against
unvalidated machinery. The prior-art gate is now CLEARED, so the only
remaining gate on the H004 prereg is the FC-P4 dependency.

**[DATED NOTE 2026-11-21:** λ82's prereg audit (ACCEPT) found the
exp-048 prereg's §2 vertex-sup certification UNSOUND for K≥2 and
VACUOUS by fit-design interaction (machine-demonstrated on
rand02; re-verified first-hand by the adjudicator). A DATED
CORRECTION LAYER is now appended to
knowledge/frontiers/FH/PREREGISTRATION-H004-EXP048.md: certified
interval [L,U] certification, DECAY on U / STALL on L with the
banked dual-certificate lower bounds, decoupled fit grid +
pre-committed subset rule. Status UNCHANGED: preregistered;
executor still deferred until FC-P4 lands.]
