# VERIFY-002 — Firsthand verification of the identifiability anchors (2026-11-16)

Purpose: per discipline (agent agreement is not evidence), the two
load-bearing claims for H001 C1's conditional formulation were re-verified
directly from the primary sources (fetched this session; quotes verbatim).

## Claim 1 — BBM conditional identifiability (arXiv:2112.12982v2)
**VERIFIED VERBATIM.** Bona-Pellissier, Bachoc, Malgouyres, "Parameter
identifiability of a deep feedforward ReLU neural network" (math.ST, v2
12 May 2023).

- **Definition 3 (Equivalence between parameters)** — verbatim semantics:
  permutations φ_k of each layer's neurons with identity at input and
  output layers, strictly positive scalings λ^k ∈ (R₊*)^{n_k} (all-ones at
  input/output), with
  `M̃^k = P_{φk} Diag(λ^k) M^k Diag(λ^{k+1})^{-1} P_{φk+1}^{-1}`,
  `b̃^k = P_{φk} Diag(λ^k) b^k`.
  This is EXACTLY our Lemma G1 transform (M002 §6), including the
  convention that output biases are unscaled.
- **Proposition 4**: (M,b) ∼ (M̃,b̃) ⟹ f = f̃ on all of R^{n_K}. (Our G1(a).)
- **Definition 5 (conditions P)**, verbatim: for each hidden layer k:
  (a) M^k full row rank; (b) each neuron's boundary hyperplane intersects
  the interior of Ω_{k+1} ("the kink is visible on the domain");
  (c) on every admissible polyhedron D, if neuron i's boundary meets
  D ∩ Ω_k then the i-th column of V^k(D) ≠ 0 ("the kink is propagated to
  the output"); (d) no affine hyperplane H with H ∩ int(Ω_{k+1}) ⊆
  ∪_{D∈Π_k} ∂h_k^{-1}(D) ("hyperplanes are not swallowed").
- **Theorem 7 (verbatim statement fetched)**: K ≥ 2, two networks with
  identical layer widths; if (M,b,Ω,Π) and (M̃,b̃,Ω,Π̃) satisfy P and
  f_{M,b}(x) = f_{M̃,b̃}(x) for all x ∈ Ω, then (M,b) ∼ (M̃,b̃).
- Proposition 6 (P invariant under parameter equivalence) also fetched.

**Consequence for C1**: with Ω := our box B (nonempty interior), BBM Thm 7
+ our G1 give: *same-width strictly-layered nets satisfying box-adapted P
with the same function on B have gauge-isomorphic DADDs* — C1's
conditional core, with citable anchors. Conditions P.a requires
non-increasing widths toward the output (n_k ≤ n_{k+1} in their indexing),
so our experiments with widening layers sit outside BBM's scope — noted.

## Claim 2 — Ramakrishnan twin example (arXiv:2604.14037v2)
**VERIFIED VERBATIM, and re-derived independently.** Ramakrishnan, "A
Complete Symmetry Classification of Shallow ReLU Networks" (cs.LG, v2
3 Jul 2026), §1. Architecture Ω(m,n,k): f = M σ(Ax+b) + c; (m,n,k) =
(input, hidden, output).

- **The twin parameters (verbatim)**: θ₁ ∈ Ω(2,3,1):
  v = [1,1,1]ᵀ, A = [[1,1],[−1,0],[0,−1]], b = [−2,−1,−1]ᵀ, C = −6;
  θ₂: v = [1,1,1]ᵀ, A = [[−1,−1],[1,0],[0,1]], b = [2,1,1]ᵀ, C = −10.
  Paper states ρ(θ₁) = ρ(θ₂) via σ(x) − σ(−x) = x; the derivation is
  printed in §1.
- **Independently re-derived by us**: σ(x)−σ(−x) = x applied to the three
  paired forms gives
  f₁ − f₂ = (x₁+x₂−2) + (−x₁−1) + (−x₂−1) + (−6) − (−10) = 0 exactly.
  Note θ₂ = −θ₁ row-wise (A₂ = −A₁, b₂ = −b₁) with v·A₁ = 0 and
  C₂ = C₁ − v·b₁: precisely the σ(x) = x − σ(−x) mechanism.
- θ₂ is NOT in the gauge orbit of θ₁ (row 1: (−1,−1) is a *negative*
  multiple of (1,1); only λ > 0 allowed) — verified by inspection; a
  mechanical check is included in exp-004.
- The paper claims (with figure) that θ₁ is generic, supertransversal,
  LRA- and TPIC-satisfying, so transversality conditions do not imply
  global identifiability. We take the parameter values and the function
  equality as verified (our own derivation); the transversality properties
  are the authors' and are not load-bearing for us.
- θ₁ violates BBM conditions P (P.a: A is 3×2, not full row rank — the
  two sources are consistent: BBM's theorem does not apply to θ₁).

## Consequence recorded in H001 / STATE.md
- C1 must be conditional (twins prove unconditional identifiability
  false even near genericity) — matches M002 Remark 8.1's (GP) direction.
- NEW test object: exp-004 runs the twins and a duplicated-unit pair
  through the exact DADD machinery. Hand analysis (2026-11-16, to be
  verified mechanically): the twins' DADDs correspond under the
  *extended* correspondence (σ, s) ↦ (−σ, 1−s) — NOT a gauge element —
  with terminal state sets exactly equal; the duplicated-unit pair
  (v = [1,2,1] vs [3,0,1] on identical duplicate rows) breaks naive
  DADD-isomorphism exactly through degenerate-pattern terminal states
  (M002 Remark 8.1), repaired by quotienting degenerate-only states.
