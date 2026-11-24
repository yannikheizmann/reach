# H016 — Exact additive-separability census: a net as a sum of univariate functions

Status: **embryonic** (exploratory per GOAL.md §18 — not a research
result). PROMOTED at the orchestrator's wave-2 adversarial filter,
2026-11-21 — at **PRIORITY 1**, the wave's strongest programme fit
(audits/creative-wave2-2026-11-21.md §W2-D; first-hand read; the
§29 scan below is worker-grade and PROVISIONAL — first-hand
re-audit required before any FINDING-level claim, rules 15–17).
Provenance: creative worker wave 2 (user-directive §28 quota); the
surviving non-group residual of the killed "identity book" (K-2).
Family: **functional-equation / certified-structure** (algebraic).

## Central insight

The additive-separability equation f(x₁,x₂) = g₁(x₁) + g₂(x₂) is
checkable EXACTLY for PWL f: it holds iff the mixed second
difference Δ₁Δ₂f ≡ 0 on the box, and Δ₁Δ₂f is itself PWL — so the
zero check is the programme's EXISTING zero-certificate machinery
(per-cell witness verification, no sampling; immune to the E-028-d
grid-slip trap). When it holds, the representation is the pair of
univariate PWL maps (breakpoints + slopes; 1D storage, two-lookup
evaluation, two-curve human readability — arrangement-FREE). When
it fails, ‖Δ₁Δ₂f‖_∞ is an exact non-separability certificate
strength — the boundary-theory leg survives an empty pocket.

## Measurable-benefit claim + scope

All three legs at once, but ONLY inside the separable pocket:
storage (univariate encodings vs bytes_region), compute (two 1D
evaluations), interpretability (exact GAM-style plots). Census
question: how big is the pocket (random side = 28-net cohort;
trained side = exp-024's frozen cohort as the random/trained
differential — minutes-scale, REGISTER as design, do not run
ad hoc). Exact standard throughout.

## Cheapest falsifiable probe (seconds-scale)

Per cohort net: compute Δ₁Δ₂f exactly (cell-wise) and certify zero /
measure ‖Δ₁Δ₂f‖_∞ exactly. Output: separable fraction + exact
certificate values. Kill condition visible in seconds: even the
degenerate-family nets (exp-028's collapsed configurations, where
separability is most plausible) are non-separable AND the distance
spectrum is degenerate (no informative structure).

## §29 scan (worker-grade, PROVISIONAL — re-audit before claims)

- Neural Additive Models (arXiv:2004.13912) — builds additive nets
  by architecture; never TESTS an arbitrary trained net, never
  certifies.
- Neural interaction detection (arXiv:1705.04977) + Friedman–
  Popescu H-statistic (2008) — weight-reading / sampled
  interaction strength; approximate, no exact on-box certificate.
- GAM theory (Hastie–Tibshirani) — estimation framework; fitting
  additive models ≠ deciding additivity of a fixed function.
- Interaction-explainability surveys (e.g. arXiv:2611.11224) —
  complexity effects; still no exact separability decision
  procedure for fixed nets.
Verdict: **scoped-novel at scan level** — exact certified
separability census/decision with byte accounting is unclaimed;
the approximate/architectural sides are heavily occupied and must
be stood on, not re-run.

## Not a rehash

Not H008 (pocket tilt = gradient-jump constancy on walls; here a
global functional equation); not H004 (no surrogate fitting —
exact identity/distance to an exactly-defined family); not H006;
not the exact-region family (arrangement-FREE when true). The
exp-024 differential cohort is substrate only.

## Honesty line

Fastest falsification: 0/28 separable with near-zero variance in
‖Δ₁Δ₂f‖_∞ and the same on the trained side → the pocket is empty at
every scale tested; park as a one-line negative. Secondary risk:
the pocket IS exactly the degeneracy pocket (all collapsed nets
separable, no generic net ever) → fold into F-C's boundary theory
rather than open a frontier (the orchestrator pre-commits to this
fold if it fires).

**[DATED SCAN AMENDMENT 2026-11-21 (wave-2 novelty re-auditor —
SCAN-AMEND, folded; first-hand spot-check by the orchestrator
(abstract fetched and read); report
audits/novelty-reaudit-wave2-2026-11-21.md):** ADDED NEAREST
NEIGHBOR, missed by the worker scan: **Di Cecco, "The
Quadrilateral Loss: Additivity as a Measurable Behavior of Dense
Neural Networks" (arXiv:2607.20201, Jul 2026)** — a
differentiable penalty using a second-order mixed difference on
training-point pairs that vanishes iff the coordinate carries no
interaction, informative for PL nets, with Shapley-GAM
connections. DELTA (verified first-hand): training/behavioral
side on sampled point pairs; H016's object is an EXACT
CERTIFIED DECISION for a FIXED GIVEN net (uniform box, exact
arithmetic, zero-certificate machinery, byte accounting,
pocket census). The Δ₁Δ₂ criterion itself is CLASSICAL and in
active circulation — **novelty is scoped to the certification
package only** (the exact decision procedure + census + byte
accounting), and the eventual prereg must say so. Also
recharacterized: arXiv:2611.11224 is a NeurIPS 2026
provable-explanations paper, not a survey. The Quadrilateral
Loss's closing observation ("guarantees imported into settings
that quietly void their preconditions") independently
corroborates this programme's grid-slip discipline — noted,
not claimed.]

**[DATED SMOKE NOTE 2026-11-21 (W2 probe-smoke worker — EXPLORATORY,
no claims; report + probe audits/scratch-w2-smoke/):** the candidate
is FEASIBLE and the probe is now a DECISION PROCEDURE, not just a
measurement: with u(x₁) := f(x₁,0), v(x₂) := f(0,x₂), f is
separable on B ⟺ H := f − u − v + f(0,0) ≡ 0; H is affine on each
(cell × slice-strip) subregion, so H ≡ 0 certifies SEPARABILITY
exactly and any single nonzero vertex value certifies
NON-SEPARABILITY with an exact witness (0.02–0.06 s/net on the
subsample; witnesses sit NEAR THE KINK STRUCTURE, not far field).
A rigorous L∞ lower bound on distance to the additive family comes
from the classical four-corner mixed difference: ‖f−s‖∞ ≥ |Δ(f)|/4
for any separable s. Subsample: 0/3 separable (rand02/11/25), with
box-normalized LBs spreading ≈0.05–0.20. PREREQ-RELEVANT: (a) the
smoke's scratch geometry (polygon vertex enumeration, clipping,
Green's-theorem integrals) is NEW code with two bugs found and
fixed DURING the smoke (a Green's-orientation slip; an id()-cache
collision) — the prereg must RE-DERIVE these engines
independently; (b) certified boxes are huge relative to kink
structure (M = 81, 595/2, 521/66) — the normalization (per-box vs
per-kink-region) must be pre-committed before any spectrum
comparison; (c) the LB rectangles sampled near box corners are
far-field-dominated — the prereg's rectangle design should include
kink-proximal rectangles.]

**[DATED STATUS UPDATE 2026-11-21 — RESOLVED-BY-FOLD (exp-049
executed + λ85 ACCEPT; see the F-C fold registration in
knowledge/FRONTIERS.md):** this record's honesty line fired exactly
as pre-committed. The additive-separability pocket on the [2,2,2,1]
universe is EXACTLY the degeneracy pocket: 0/28 generic cohort nets
separable (each with an exact vertex-certified witness + a rigorous
distance LB; ν spectrum 5/1152 (rand10) → 121/288 (rand27), ratio
484/5 = 96.8), 414/414 degenerate nets separable, every one
collapse-explained (≤ 1 interior breakpoint per factor). Folded
into F-C boundary theory per the pre-committed rule — NO new
frontier opened. Surviving material: the exact decision procedure
(the H ≡ 0 biconditional with both proof obligations), the dual
rigorous lower bounds (|Δ|/4 rectangle family + ‖H‖∞/4), and the
cohort's certified non-separability spectrum. The trained
differential remains design-only (a separate prereg if ever
pursued). Status: embryonic → **RESOLVED-BY-FOLD at scope.**]**
