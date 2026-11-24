# M001 — Pattern-region exactness of ReLU networks

Status: **proved** (elementary, self-contained; exact arithmetic).
Originality: expected none — this is a foundation observation, standard in
spirit in the verification literature (MIP encodings use the same pattern
constraints). We use it as the basis of pilot-001 and of any region-based
representation. Nearest prior art: to be filled from Front A (litnotes).
Uses: definitions D1–D5 in `knowledge/definitions.md`.

## Proposition

Let `N` be a ReLU network (D1) with `f_N : R^d -> R^{d_out}`, and let
`s : hidden units -> {0,1}` be an activation pattern (D2). Let `g_{l,j}` be
the masked affine forms (D3), `P_s` the pattern region (D4), and `(A_s, c_s)`
the pattern affine map (D5). Then:

**(a)** For every `x ∈ P_s`: `f_N(x) = A_s x + c_s`.
**(b)** `R^d = ∪_s P_s` (every point has a consistent pattern).
**(c)** Hence `{(P_s, A_s, c_s) : P_s ≠ ∅}` is an exact representation of
`f_N` on all of `R^d`: for every `x` there is a region containing `x` on
which the stored affine map equals `f_N(x)`.

## Proof

**(a)** Induction on layers. Claim: for every hidden layer `l` and unit `j`,
at every `x ∈ P_s` the actual pre-activation `a_{l,j}(x)` equals `g_{l,j}(x)`
and the actual output `z_{l,j}(x) = relu(a_{l,j}(x))` equals
`s(l,j) · g_{l,j}(x)`.

*Base `l = 1`:* `g_{1,j}(x) = W_1 x + b_1` row `j` = `a_{1,j}(x)`
identically. If `s(1,j) = 1` then `x ∈ P_s` gives `g_{1,j}(x) ≥ 0`, so
`z_{1,j} = relu(a_{1,j}) = g_{1,j}(x) = s·g`. If `s(1,j) = 0` then
`g_{1,j}(x) ≤ 0`, so `z_{1,j} = 0 = s·g`. (At `g = 0` both cases give 0.)

*Step `l > 1`:* assume the claim for layer `l-1` at all points of `P_s`. The
actual pre-activation is
`a_{l,j}(x) = Σ_i W_l[j,i] · z_{l-1,i}(x) + b_l[j] = Σ_i W_l[j,i] · s(l-1,i) · g_{l-1,i}(x) + b_l[j] = g_{l,j}(x)`
by definition of masked forms (D3) and the induction hypothesis. The sign
argument of the base case, applied to the constraint of `(l,j)` in `P_s`,
gives `z_{l,j} = s(l,j)·g_{l,j}(x)`.

*Output:* `f_N(x) = Σ_i W_L[:,i] · z_{L-1,i}(x) + b_L = Σ_i W_L[:,i] · s(L-1,i) · g_{L-1,i}(x) + b_L = A_s x + c_s`. ∎ (part a)

**(b)** Fix `x`. Define `s_x(l,j) = 1 iff the actual pre-activation
`a_{l,j}(x) ≥ 0`. Running the induction of (a) with `s = s_x` (legal, since
its steps only used the pattern constraints, which hold by definition of
`s_x`) yields `g_{l,j}(x) = a_{l,j}(x)` for all hidden units. Hence for every
unit, `s_x(l,j) = 1 ⟹ g_{l,j}(x) ≥ 0` and `s_x(l,j) = 0 ⟹ g_{l,j}(x) ≤ 0`,
i.e., `x ∈ P_{s_x}`. ∎

**(c)** Immediate from (a), (b). ∎

## Remarks and limitations

1. **Ties are harmless:** at points where `g_{l,j}(x) = 0`, both patterns
   (active/inactive) contain `x` and both affine maps agree with `f_N` there;
   distinct pattern regions can overlap only where some unit sits exactly on
   its boundary.
2. `P_s` is convex (an intersection of halfspaces) — each pattern region is
   ONE convex piece, possibly a union of closures of several linear regions
   (D6) joined along lower-dimensional faces.
3. The representation is finite (≤ `2^m` pieces) but the worst case is
   exponential in depth — this is the baseline cost that structured
   representations (hypotheses E1–E3) must beat; see Front D for lower bounds.
4. Implementation note (pilot-001): in *exact rational arithmetic* the
   equality checks of (a) are exact, so verification needs no tolerances.
