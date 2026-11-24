# H013 DESIGN-REPAIR — AMENDMENT DRAFT (for orchestrator review)

**Worker: H013 design-repair lane, 2026-11-21. EXPLORATORY (GOAL.md §18):
NOTHING BELOW IS A CLAIM.** Every lemma is PROVEN-locally (unverified proof
sketch, needs a second hand per rules 15–17) or machine-evidenced (seconds-
scale exact checks in `audits/scratch-h013-repair/`, log + JSON + script
there; 6.7 s total). The orchestrator reviews; a second hand verifies any
lemma before promotion. Do not append verbatim without that review.

---

## 1. Re-typed battery (replacing leg (b) as written)

The smoke's catch stands: a [2,2,2,1] net is ℝ²→ℝ, so g∘g = f cannot
type-check. Three re-typings were analyzed (full case analysis in
`H013-REPAIR-CASE-ANALYSIS.md` §2):

**(a) LIFT completion — PRIMARY.** F = (f, h): ℝ²→ℝ² with h ∈ {x₁, x₂,
x₁+x₂, …} affine. KEY: with h linear, F is itself a [2,2,2,2] census-form net
(W₃ = rows (outw, h-weights)), same W₁ = I, b₁, W₂, b₂ — so the factor
question "F = G∘G for a half-depth G" is well-typed, stays inside the
architecture family, and preserves the storage motivation (bytes(G) vs
bytes(F) ≈ 1/K with f = π₁∘G∘G). The lift leaves the wall set intact
(kinks of F = kinks of f; N0 below), so the smoke's leg (a) census transfers
verbatim. **Nontrivial**: neither the wall-count condition (N1) nor the
slope conditions (N2/N3) closes the question by counting, in either
direction (explicit evasions exist in both directions — Lemma D and the
width-3 witness vs the Lemma F kills).

**(b) General width-2 vector-output nets [2,2,2,2] — scoped variant.** Same
battery applies verbatim (the lift IS such a net); kept as the family-level
framing for a future vector-output cohort. No current cohort exists; no
priority.

**(c) Diagonal readout: f = π∘G∘G — weakest reading, registered as the
EVASION LIMIT.** With G and the readout free, the 1×2 far slope of f has no
determinant, so the whole determinant obstruction does not even type-check;
only wall-preimage conditions (N1) remain. Any negative census result must
scope its claim to exclude (c). Nontrivial (walls(f) ⊆ walls(G) ∪
G⁻¹(walls(G)) with width-2 G constrains the ≤ 2 + 8 supporting lines), but
weakly informative.

**Ranking justification**: (a) is the only re-typing that keeps the cohort
object, the architecture family, the wall census, and the storage leg all
intact simultaneously.

## 2. The determinant obstruction, corrected

The naive statement "det(B²) = det(B)² ≥ 0 kills factorization" does NOT
extend across cones in general — the smoke note's warning is CORRECT and is
now machine-confirmed:

- **Lemma A (slope factorization)** — every piece slope of G∘G is a product
  A_{c₂}A_{c₁} of two slopes of G. PROVEN-locally (routine refinement
  argument).
- **Lemma B (sign closure)** — if all slopes of G have det ≥ 0, then all
  slopes of G∘G have det ≥ 0; contrapositive: a negative-det slope of
  F = G∘G forces G to be SIGN-MIXED (slopes of both strict signs). PROVEN-
  locally (det multiplicativity via Lemma A).
- **Lemma D (cone-crossing REFUTES the naive condition)** — G(x) = (x₁,|x₂|)
  is a width-4 one-hidden-layer ReLU net with G∘G = G (idempotent), whose
  far slope on x₂<0 is diag(1,−1), det = −1, arising as A₊A₋ with x in the
  x₂<0 piece and G(x) in the x₂>0 piece (genuine crossing). So det < 0 on a
  far slope obstructs NOTHING for unrestricted G. PROVEN-locally +
  machine-evidenced (exact).
- **Lemma E (2-cycle trace pairing)** — if G's far action exchanges two far
  cones cyclically, the two induced far slopes are AB and BA, hence equal
  trace and determinant (tr(AB) = tr(BA)). PROVEN-locally + machine
  example (dets 1, tr −2 both).
- **Lemma C (self-map case — where the smoke's square-root test lives)** —
  if both composition factors are the SAME piece of G (self-mapped far
  cone), then J = A², det J ≥ 0, and over ℚ the 2×2 canonical-form
  rational-square-root test applies. Valid ONLY under this hypothesis about
  G, which is not derivable from F alone. PROVEN-locally (conditional).
- **Lemma F (width-2 in-family determinant obstruction) — the repair's main
  positive piece.** If G is a ONE-hidden-layer width-2 ReLU map
  G(x) = W₂ relu(W₁x+b₁)+c (arbitrary 2×2 W₁; census form is W₁ = I), then
  every piece slope J of G∘G satisfies **det J = Δ²·ε with Δ = det(W₁)·det(W₂)
  and ε ∈ {0,1}**; in particular det J ≥ 0. Proof: slopes of G are W₂DW₁
  with D 0/1 diagonal (det = Δ·d₁d₂); compose via Lemma A. **Hence: any PWL
  F with ANY piece slope of det < 0 is not the square of any width-2
  one-hidden-layer net — cone-crossing CANNOT evade this within the family,
  because the 0/1 activity diagonals force all factor dets to share the sign
  of Δ.** PROVEN-locally + machine-corroborated (400 random width-2 nets,
  1807 far slopes, zero violations of det ∈ {0, Δ²}).
- **Scope edge (essential honesty)**: Lemma F is genuinely width-2-scoped.
  For width ≥ 3, Cauchy–Binet makes det(W₂DW₁) a signed sum over unit
  pairs, and the obstruction evaporates: machine-evidenced by an EXPLICIT
  width-3 witness (found in 2 random trials; exact matrices in the scratch
  JSON) whose square has a far slope with det = −192. Any prereg negative
  result must therefore scope the factor class: "no width-2 one-hidden-layer
  G" ≠ "no ReLU G" ≠ "no PWL G".

## 3. Corrected necessary conditions (the re-typed battery)

On F (any reading with F: ℝ²→ℝ² PWL), for F = G∘G:

- **(N0) Lift invariance**: walls(F_h) = walls(f) for affine h (kinks of F_h
  are exactly f's). The smoke's leg (a) census transfers verbatim.
  PROVEN-locally (trivial).
- **(N1) Wall containment**: walls(F) ⊆ walls(G) ∪ G⁻¹(walls(G)) (line
  support). For width-2 G: walls(G) ≤ 2 lines; each preimage segment lies on
  a line with normal from a ≤ 4-element set per wall — the M010 four-class
  census of f's walls then CONSTRAINS candidate G algebraically (X/Y-class
  walls may be G's own; D-class walls must be preimages). Combinatorial,
  needs candidate G: registered design, not yet seconds-scale.
- **(N2) Slope factorization** (Lemma A): every far slope of F factors
  through two slopes of G; for the in-family reading, through
  {W₂DW₁}×{W₂D'W₁} with a SINGLE unknown pair (W₁, W₂) — a strong algebraic
  battery leg (registered design).
- **(N3) Sign** (Lemmas B/F): in-family (width-2 G): det ≥ 0 on EVERY piece
  slope of F, far or near — machine-checkable in seconds via the frozen
  cell machinery. General G: only the sign-mixing forcing of Lemma B.
- **(N4) Same-cone special case** (Lemma C): rational-square-root test,
  valid only under a registered self-map hypothesis.
- **(N5) Trace pairing** (Lemma E) in the 2-cycle case.
- **DEMOTED**: the smoke's odd-W "class-union halving" proxy has NO proven
  force under the repaired reading (preimage walls need not halve); keep as
  proxy only.

## 4. Cohort consequences (machine-evidenced; subsample of 3)

All first-hand reloaded via the frozen LCG loader; exact Fractions; far
slopes enumerated exactly (arc partition of the direction circle, forced
activity resolved via the M011 silence-channel rule) and validated by exact
far-point two-point differences.

- **The object the smoke actually tested is H (the hidden map
  W₂relu(x+b₁)+b₂), and for H the smoke's det(W₂) < 0 kill is CORRECT but
  for a STRONGER reason than the smoke gave**: by Lemma F, if H = G∘G for a
  width-2 G then every H-slope has det ≥ 0; H's all-active far slope is W₂
  itself (realized, machine-confirmed) with det < 0 on rand02/11/25. So:
  **H is not the square of any width-2 one-hidden-layer net, 3/3** — no
  self-map hypothesis needed (the smoke's square-root framing was the
  weaker Lemma C reading). This is a candidate well-typed negative
  observation pending full-cohort run + verification.
- **For the lift objects F_h the smoke's W2 test was the wrong matrix**: W₂
  is not a far slope of any F_h on any of the 9 (net, lift) combinations
  (machine-checked). The correctly-typed census (per Lemma F, every lift
  far slope has det ∈ {0, det(W₃)·det(W₂)}):
  - rand02: h = x₁ has a realized far slope det = −29/6 < 0 → **in-family
    KILL**; h = x₂, x₁+x₂: positive-dets far slopes realized (319/54,
    29/27) → sign battery inconclusive (Lemma C/N4 tests could still
    apply).
  - rand11, rand25: **all realized lift far slopes have det = 0** — the
    fully-active region {u > 0, W₂u+b₂ > 0} is provably EMPTY for both
    (hand proof: an all-nonpositive W₂ row with nonpositive bias), so
    EVERY piece slope of every lift is singular and the determinant
    battery is inconclusive at every level, for every lift. The smoke's
    "3/3 fail via negative determinants" does NOT transfer to the lifts:
    **the honest lift-level tally is 1 kill / 8 inconclusive**.

## 5. What survives, honestly

1. The determinant obstruction is real and well-typed at TWO levels: the
   hidden-map object H (kill 3/3 on the subsample) and the lift objects
   (kill 1/9) — but ONLY under the width-2 in-family factor class; evaded
   by width ≥ 3 (witness) and by general PWL G (Lemma D). Under re-typing
   (c) it vanishes entirely.
2. The smoke's det(W₂) test was the right condition on the right object (H)
   but misdescribed; as a test on f or on the lifts it is doubly wrong
   (ill-typed / wrong matrix).
3. Open (registered-design items): the 28-net H-object census (seconds
   scale via this scratch enumerator or the frozen machinery); the cell-
   level (not just far) sign census for all lifts; the N1/N2 algebraic
   battery legs; whether the rand02 h=x₂ / x₁+x₂ positive-dets slopes fail
   the Lemma C square-root test under a registered self-map hypothesis;
   the parity question (is there ANY proven halving-type wall condition?).
4. Nothing here is a claim; the lemmas need second-hand verification before
   any promotion; the scratch engines need independent re-derivation in the
   prereg (two scratch bugs were found and fixed during development of the
   enumerator — recorded in the case-analysis file §5).
