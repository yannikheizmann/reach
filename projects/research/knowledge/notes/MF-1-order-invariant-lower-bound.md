# MF-1 — The order- and index-invariant lower bound for polynomial fits through reordered point sets

**Mother-formulation note 1 (USER LINK DIRECTIVE 2026-11-22).
Status: PROVED (two independent derivations + machine-pinned).
Classical ingredients; the certificate framing is the ingested
doc's (`research_two/joint-slicing-ordering-sparse-index-
approximation.md` §5). This note is domain-independent pure
mathematics.**

## Setting (definitions stated)

Let B = {b_1, …, b_N} ⊂ ℝ^d be a finite point set (for the
mother-formulation: the blocks of a slicing, flattened). Let X be
the N×d matrix with rows b_i, and X_c its centered version (each
column minus its mean). Let σ_1 ≥ σ_2 ≥ … denote the singular
values of X_c. A **degree-p polynomial predictor with real
indices** is g(t) = a_0 + a_1 t + … + a_p t^p with a_k ∈ ℝ^d,
evaluated at any real index assignment t: [N] → ℝ, under any
ordering π of the points.

## Theorem (order- and index-invariant lower bound)

For EVERY ordering π, EVERY index assignment t, and EVERY
predictor g of degree ≤ p:

  Σ_{i=1..N} ‖b_{π(i)} − g(t_i)‖² ≥ Σ_{j>p} σ_j(X_c)².

The bound is invariant to the ordering (π) and to the index
assignment (gaps, density, sign, any real values).

## Proof

Every prediction g(t_i) lies in the affine subspace
A := a_0 + span{a_1, …, a_p}, of dimension ≤ p, regardless of the
t_i. Hence

  Σ_i ‖b_{π(i)} − g(t_i)‖² ≥ Σ_i dist(b_{π(i)}, A)² = Σ_i dist(b_i, A)²

(π is a bijection, so the multiset of distances is unchanged).
Minimizing over all affine subspaces of dimension ≤ p is the
affine principal-component problem; by the Eckart–Young–Mirsky
theorem (centered form) the minimum is attained by the
principal affine subspace through the mean and equals the
spectrum tail Σ_{j>p} σ_j(X_c)². Order-invariance is explicit: a
row permutation is left-multiplication by an orthogonal matrix,
which preserves all singular values. ∎

**Second hand:** re-derived independently at ingestion
(2026-11-22) and machine-pinned: random X with N=12, d=5, p=2 —
least-squares degree-2 fits at consecutive indices (error 26.92)
and at arbitrary gapped indices (26.44) both ≥ the PCA tail
(12.52); row-shuffled X_c has identical singular values; the
linear (uncentered) form below achieves its bound exactly.

## Corollary (linear/pivot form; the rank-r case)

If the predictor class is linear combinations of r fixed basis
vectors (no offset — e.g., rank-r row-span reconstructions of a
matrix W), the same argument over LINEAR subspaces gives

  Σ_i ‖b_i − (reconstruction)‖² ≥ Σ_{j>r} σ_j(X)²,

with equality at the SVD truncation (machine-pinned: the rank-2
reconstruction of a random 6×4 W achieves its tail exactly,
1.443989 = 1.443989). This is the P-N3 lane's bound: any rank-r
choice leaves at least the Eckart–Young tail in the residuals.

## Sharpness caveat (the bound rules OUT, never IN)

The bound can be 0 while no polynomial-with-integer-index fit is
exact: for b_1=(0,0), b_2=(1,2), b_3=(100,200) (collinear; affine
dimension 1) the bound is 0 for every p ≥ 1, yet no affine g fits
at consecutive indices 1,2,3 (g(3) = (2,4) ≠ (100,200)) — exact
fit requires a GAP index (t = 1, 2, 101). The certificate cannot
certify achievability, only impossibility. (Machine-pinned: the
centered example's second singular value is 0 to numerical
precision.)

## Use in the mother-formulation

Screening: for each candidate slicing S and degree budget p, one
SVD of the flattened centered block matrix decides whether the
error budget is reachable BEFORE any ordering, index, or fitting
work. Integrated as: the P-N3 lane's structural bound (dated
pre-run amendment, confirmed by that run's 20/22 pure-sparse r=0
outcome) and the standing screen for the H038 joint-slicing
search.

## Nearest works + exact deltas (≥3, §29 rule 17)

1. **Eckart–Young–Mirsky 1936** (and the PCA literature): owns
   the subspace-optimality core and the affine (centered) form.
   Delta: the containment observation — the ENTIRE class of
   polynomial-in-index predictors at arbitrary index assignments
   and orderings sits inside one ≤p-dimensional affine class —
   making the PCA tail a lower bound for the JOINT (ordering,
   index, fit) problem, not just for subspace projection.
2. **Principal curves and manifolds** (Hastie–Stuetzle 1989;
   penalized principal-curve line — the doc cites arXiv
   2505.04168 and 1512.05010, doc-cited, first-hand verification
   pending): optimize a curve through points with free
   correspondence. Delta: those are estimation methods; this
   note is an impossibility bound that the curve-fitting view
   makes cheap to compute.
3. **The ingested formulation doc** (research_two/… §5): the
   source of the statement, its proof, and the screening use;
   verified two-hands here. Delta vs 1–2: the packaging as a
   certificate for total-description-length slicing searches.

**Verdict: classical ingredients; the certificate framing is the
doc's; no novelty claim beyond that framing.**
