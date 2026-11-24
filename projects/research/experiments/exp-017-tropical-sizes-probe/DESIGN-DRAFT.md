# Exp-017 DESIGN DRAFT (pre-registration thinking; NOT a frozen
# registration — freezing happens only after the exp-016 critic
# audit closes and this draft is sharpened into predictions)

OQ4: "What are exact tropical-polynomial sizes for small trained
nets, and does tropical factorization compress them?" Re-scope per
STATE next-actions item 1: the live gap is the NON-generic /
box-restricted regime on our toy nets; the phase diagrams (M005) map
that stratum exactly, and exp-014's gluing machinery supplies exact
function-level region counts at depth (ground truth).

## The exact quantities we can define ourselves (no literature
## dependency; everything machinery-verifiable)

Our nets are [2, 2, n2, 1] with W1 = I. Write f = Σ_j w_j σ(z_j),
w_j = outw_j. Sign split:

- w_j > 0:  w_j σ(z_j) = max(w_j z_j, 0)
- w_j < 0:  w_j σ(z_j) = −max(−w_j z_j, 0)

So f = P − Q (a TROPICAL RATIONAL decomposition), where

  P = Σ_{j: w_j>0} max(w_j z_j, 0),   Q = Σ_{j: w_j<0} max(−w_j z_j, 0).

KEY OBSERVATION (machinery reuse): P is exactly the function of the
SUB-NET with the same layers but outw restricted to the positive
entries (others zeroed); Q likewise for |w_j| on the negative
entries. So:

- regions(P) on any parent/box = the QDADD/FD region machinery
  applied to the P-sub-net (mechanical, already built);
- same for Q;
- regions(f) ≤ regions(P) · regions(Q) on any domain (generic
  equality; degenerate cases intersect) — the TROPICAL RATIONAL
  BOUND, exact and computable at our scale. The exp-016 nets give
  ready instances: D1/D1p/D2/D3 have outw (0,·,1)-type (single
  positive: Q ≡ 0, f = P convex!); D4 (0,1); D5 (0,1) — all our
  designed nets are PURE P (single-live-row output). The w-family
  has mixed outw? (check exp-012 specs — the fiber nets' outw
  (1,−1,1)-type would give genuine P⊖Q pairs).

## Global (unbounded) vs box-restricted region counts

The tropical/generic literature counts regions of the max-form on
ALL of R² (upper-hull faces: the convex PWL function's pieces).
Our QDADD counts regions ON THE BOX. Both are machinery-computable:

- per-u-cell (parent), P|cell = max of ≤ n2 affine forms;
  the GLOBAL pieces = upper faces of the 3D convex hull of the
  forms' (slope, intercept) points (exact rational hull, d=2 —
  tiny);
- the BOX count = exp-014 gluing / FD machinery (have it).

HEADLINE QUANTITY: the box-vs-global gap per net,
  gap(N) = (global regions of P on R²) − (regions of P on B),
and its variation across wall types / strata (phase-diagram
position). Prediction to sharpen: the gap concentrates at walls
and bloom strata (degenerate nets), and is ~uniform within a class
(the phase-diagram classes are exactly the level sets of the
box-restricted invariants — the global count may or may not be
class-constant; THAT is a sharp, cheap, falsifiable question).

## Tropical factorization (compression question)

For CONVEX tropical polynomials in 2 variables (our P|cell forms
and, after the u-cell split, globally), factorization ↔ Newton
polytope MINKOWSKI decomposability (lattice polytope). At our
scale: compute the Newton polygon of each P (exponent points of
its monomials = subset-sum coefficient vectors; hull vertices) and
test decomposability (2D lattice polygons: finitely many Minkowski
summands; exact). Question: do any family nets' P factor
nontrivially, and does the factorization compress (fewer total
monomials across factors than the expanded form)? Compare against
the QDADD's own compression (FD paths vs naive 2^k).

## Candidate universe (all already characterized)

1. exp-016 nets D1/D1p/D2/D3/D4/D5 (outw single-positive: pure
   convex P; includes always-active and bloom profiles);
2. exp-013 ν-family grid + exp-012 w-family grid (mixed outw?
   verify from specs; the (1,−1)-reading rows suggest genuine
   P⊖Q);
3. exp-015 census table-class REPRESENTATIVES (24 classes — the
   phase diagram strata).

## Cost

All computations: exact Fractions, convex hulls over ≤ 2^4 points,
arrangement counts at d=2 — CPU-trivial. No new machinery beyond a
small hull module (or exact upper-face enumeration by pairwise
comparisons — n2 ≤ 4 forms).

## The verified literature anchors (already firsthand-verified in
## knowledge/litnotes/C-math-structure.md, 2026-11-16; no reliance on
## remembered theorems)

- [C-01] Zhang–Naitzat–Lim 2018: ReLU nets ≡ tropical rational maps
  (split A = A+ − A−; ReLU layer = max{H, G+t} − G); linear regions
  ↔ Newton-polytope vertices (generic); ONE-hidden-layer nets ↔
  ZONOTOPES with convex degree ≤ Σ_{i=0}^d C(n_l, i); recursion
  N_c(ν^{l+1}) ≤ N_c(ν^l)·Σ_{i=0}^d C(n_{l+1}, i); converse depth
  ⌈log₂ r⌉ + O(1).
- [C-02] Lezeau et al. 2024–26: algorithm computing linear regions
  from the tropical representation as unions of polyhedra;
  #regions related to #monomials; "tropical expressions can often
  be pruned to remove redundant monomials" (testable exactly here).

KEY SPECIALIZATION for our nets: W1 = I means level 1 only gates
coordinates; PER PARENT (u-sign cell) the sub-net IS one ReLU layer
in d = 2 with n2 units, so the [C-01] zonotope bound applies PER
CELL: regions of the max-form per cell ≤ 1 + n2 + C(n2,2):
  n2 = 2: ≤ 4 per cell (≤ 16 over 4 cells before gluing)
  n2 = 3: ≤ 7 per cell (≤ 28 over 4 cells)
vs our exact per-parent FD/region machinery — the DEGENERACY GAP
per cell is computable per net, per phase-diagram class. This is
the non-generic/box-restricted regime the re-scope asked for.

## Open design decisions (before freezing)

- Which universe slice (all three sources, or the 24 class
  representatives + exp-016)?
- The precise statement of the "generic tropical bound" we
  compare against (firsthand verification from sources.md before
  any use — we do NOT rely on remembered theorems).
- SETTLED 2026-11-18 (checked firsthand): the censused grids ARE
  mixed-outw — exp-012 w-family and exp-013 ν-family both have
  outw = (1,−1,1) (P = rows {1,3}, Q = row 2; 187 + 408 nets) —
  so the P⊖Q tropical-rational bound is testable on the EXISTING
  universe with NO new nets; the exp-016 six (single-positive
  outw) are the pure-P convex contrast class.
- Prediction set P1–Pn with exact numbers for at least the
  exp-016 six (hand-derivable: P = f for them!).
