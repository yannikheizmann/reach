# exp-010 — The shallow canonical form on B: f's canonical PWL
# decomposition (key theorem + minimal-width realization)

Status: **PRE-REGISTERED (2026-11-16), not yet run.** All derivations
below were done by hand BEFORE any mechanical run. Scope: shallow
nets f = Σⱼ wⱼσ(uⱼ(x)) + C on the box B = [−2,2]², any width; the
mechanical run uses the exp-007 Part D grid (3280 width-2 nets) as
ground truth + hand instances outside the grid.

## The canonical decomposition (key theorem, to verify)

**Claim K.** For every shallow net N there is a computable exact key
  KEY(N) = (Klist, g, c) — Klist a sorted list of pairs
  ((a₁,a₂,β), J) and (g, c) an affine map — such that for any two
  nets N, N′: **KEY(N) = KEY(N′) ⟺ f_N = f_N′ on B.**

**Construction.** Per unit j with form uⱼ = aⱼ·x + βⱼ and weight wⱼ
(skip wⱼ = 0 rows — KM):
1. **Box trichotomy** (extrema of uⱼ at the 4 corners, exact):
   min < 0 < max ⟹ CROSSING; min ≥ 0 ⟹ AFFINE-LIVE (contributes
   wⱼ·uⱼ, an affine piece); max ≤ 0 ⟹ DEAD (contributes 0).
2. **Primitive canonicalization** of crossing units: (a, β) ↦ t =
   (a′, β′) with a′ primitive integral, first-nonzero entry
   positive; uⱼ = λⱼ·t with signed scale λⱼ ≠ 0.
3. **Jump formula.** In the t-coordinate, unit j contributes the
   kink Jⱼ = wⱼ·|λⱼ| (and, if λⱼ < 0, an affine remainder
   wⱼλⱼt). Derivation: λ > 0: wσ(λt) = wλσ(t) (positive
   homogeneity). λ < 0: σ(λt) = (−λ)σ(−t) and σ(−t) = σ(t) − t
   (from σ(v) = v + σ(−v)), so wσ(λt) = (−wλ)σ(t) + wλt. In both
   cases the σ(t)-coefficient is wⱼ|λⱼ|.
4. **Group by hyperplane** t: J(H) = Σⱼ∈H Jⱼ. H is FUNCTIONAL ⟺
   crossing AND J(H) ≠ 0. (Crossing groups with J = 0 contribute
   only affine pieces — e.g. σ(t)−σ(−t) = t; touching hyperplanes
   (min = 0 or max = 0) never fire on B: routed to affine-live/dead
   by the trichotomy.)
5. **Residual.** A(x) = f_N(x) − Σ_{functional H} J(H)·σ(t_H(x)).
   Claim: A is affine on B (all kinks cancelled by construction).
   Compute exactly at three points p ∈ {(0,0), (1,0), (0,1)}:
   g = (A(1,0)−A(0,0), A(0,1)−A(0,0)), c = A(0,0).
6. KEY = (sorted [((a′,β′), J(H))] over functional H, g, c).

**Why K holds.** (⟸) Both nets equal A + Σ J(H)σ(t_H) on B, and
the key determines this function. (⟹) f determines its own
non-affineness locus on B (the functional kink set), the gradient
jump across each functional hyperplane (J(H) in the canonical
coordinate), and hence the residual A. Lemma-grade; the run
mechanically stress-tests both directions (P-2).

## The canonical net (minimal-width realization)

Units: one σ(t_H) with weight J(H) per functional H; plus, if
g ≠ 0, ONE affine unit σ(g·x + (2‖g‖₁+1)) with weight 1; C = c −
(2‖g‖₁+1) if g ≠ 0 else C = c. The affine unit's kink hyperplane
{g·x = −(2‖g‖₁+1)} is box-external (|g·x| ≤ 2‖g‖₁ < 2‖g‖₁+1 on
B), so it is non-functional by construction, and its on-B value is
exactly g·x + 2‖g‖₁+1.

**Minimality (lemma, proof-grade; NOT grid-testable — the grid is
all-width-2).** Any representation of f on B needs ≥ 1 unit per
functional hyperplane (distinct hyperplanes need distinct units)
and, if g ≠ 0, ≥ 1 unit whose hyperplane is non-functional on B
(single units have zero residual: wσ(u) decomposes as its own
kink plus nothing, so units with only-functional hyperplanes
sum to a zero-residual function). Hence canonical width =
#functional + [g ≠ 0] is the exact minimal width.

## Hand-derived instances (pre-registered canonical forms)

- **The E-pair (exp-006), finally unified:**
  θ₁ = {σ(x₁)w1, σ(−x₁)w−1, σ(x₂)w1}: H{x₁=0}: J = 1 + (−1)·|−1| =
  0 (cancelled, affine remainder x₁); H{x₂=0}: J = 1 (functional).
  A = x₁: g = (1,0), c = 0. Canonical: **{σ(x₂)w1, σ(x₁+3)w1},
  C = −3.**
  θ₂ = {σ(−x₂)w1, σ(x₁+x₂)w1, σ(−x₁−x₂)w−1}: H{x₂=0}: unit
  σ(−x₂): λ = −1, Jⱼ = 1·|−1| = 1 (functional); H{x₁+x₂=0}: J =
  1 + (−1)·|−1| = 0 (cancelled). A = x₁ (using x₂ + σ(−x₂) =
  σ(x₂)). Canonical: **{σ(x₂)w1, σ(x₁+3)w1}, C = −3** — IDENTICAL
  to θ₁.
- **The x₁-family** (the non-confluence witness from M003 §5
  open-2): in-box pair {σ(x₁)w1, σ(−x₁)w−1} (J = 0, A = x₁);
  left-external {σ(x₁+3)w1, C=−3}; right-external
  {σ(−x₁+3)w−1, C=3} (affine-live: min of −x₁+3 is 1 > 0). ALL ↦
  **{σ(x₁+3)w1}, C = −3.**
- **Two functional kinks, no affine:** f = σ(x₁)+σ(x₂): canonical
  **{σ(x₁)w1, σ(x₂)w1}, C = 0** (A = 0).
- **Zero function:** canonical = the empty net, C = 0.

## Predictions

- **P-1 (construction soundness / bug catcher).** For all 3280
  grid nets: canonical net ≡ original on a 300-point exact sample
  (seed fixed). The theorem guarantees true equality; ANY mismatch
  is an implementation bug — fix before proceeding.
- **P-2 (key-class consistency, both directions).** (a) Within-KEY
  pairs (capped random sample): dense-equal at n=300. (b) The
  recomputed 49-signature collisions (same signature, different
  functions): their KEYs differ — check on a capped sample ≥ 200
  pairs, 100%. (c) The 2013 Part-D "verified" pairs recomputed
  exactly: any pair with DIFFERENT keys is a Part D sampling
  artifact (the 300-pt check missed a difference) — count
  honestly; expected 0 but genuinely uncertain (near-degenerate
  configurations); record an erratum if > 0.
- **P-3 (partition equality).** #distinct canonical forms =
  #distinct KEYs = #distinct functions; every 49-signature bucket
  is a disjoint union of KEY-classes.
- **P-4 (hand instances, outside the grid).** θ₁, θ₂, the
  x₁-family, σ(x₁)+σ(x₂), the zero instances: canonical forms
  EXACTLY as derived above.
- **P-5 (stats).** The zero-function class is the largest class;
  report top-10 canonical forms by class size and the canonical
  width distribution (0/1/2 on this grid; canonical width ≤ grid
  width always).
- **P-6 (honest scope).** Minimality stays lemma-grade (the grid
  cannot test it: all grid nets are width 2); no completeness
  claim for the MOVE list is made — the canonical form is a direct
  construction; exhibiting explicit move-chains to it is queued
  (exp-011 candidate).

## Falsification criteria

- P-1 mismatch: implementation bug (fix; re-run).
- P-2a within-key mismatch: either a bug or a genuine gap in
  Claim K (e.g. a misclassified touching hyperplane) — derive the
  fine print before any further claim.
- P-2b a same-signature different-function pair with EQUAL keys:
  contradiction of Claim K ⟹ investigate immediately.
- P-4 mismatch: re-derive the instance by hand; if the derivation
  stands, Claim K's construction has a bug.

## Cost

3280 keys + 3280×300 forward samples (~1M exact evals) + capped
pair checks: minutes on CPU.
