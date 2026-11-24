# e22a audit — M006 §1 (model) and §3 (Theorem 1 + Lemma)

Auditor: independent mathematical referee; everything re-derived from first
principles. Scope: §1(a), §1(d) (item A); §3 Lemma with points (i)–(iv)
(item B); §3 Theorem 1 conclusion + remarks (ii), (iii) (item C). Context
consulted: exp-018 analysis.md F-5 only.

---

## Item A — §1(a) leaf-constancy on arrangement cells; §1(d) ReLU nets

**Verdict: VERIFIED.**

### §1(a): the reached leaf is constant on every cell of A(Q)

Re-derivation. Let C be a cell of A(Q), i.e. a connected component of
int(B) ∖ ⋃_{ℓ∈Q} {ℓ = 0}.

1. *Cells are open and convex, and signs are constant on them.* Each cell
   is the intersection of int(B) with one nonempty sign-pattern region
   {x : sgn ℓ(x) = s_ℓ ∀ℓ ∈ Q}: two points of the same region are joined
   by a segment staying in the (convex) region and in int(B) (convex), and
   this segment lies in one component; hence each component is a full
   sign region ∩ int(B), an intersection of open halfspaces with an open
   convex box — an open convex set, full-dimensional. Since C is
   connected, avoids {ℓ = 0}, and ℓ is continuous, ℓ(C) is a connected
   subset of ℝ ∖ {0}, hence entirely in (0, ∞) or (−∞, 0). So every
   query sign is constant on C. (Constant nonzero queries have empty or
   full sign; harmless either way.)

2. *The evaluation walk is fixed on C.* Induction on walk length: the
   reached node at step 0 is the root (constant); if the node reached at
   step k is the fixed node v for all x ∈ C, then the next node is a
   fixed function of sgn ℓ_v(x), and sgn ℓ_v is constant on C (ℓ_v ∈ Q,
   step 1), so the node at step k+1 is also fixed. A finite acyclic
   structure terminates at a leaf after bounded depth; the leaf is
   constant on C, and exactness on B gives f = g_leaf on C — affine.
   The identical argument covers decision DAGs (the "path" is a walk;
   only per-node sign constancy is used).

3. Ties never arise on cells (cells avoid all query hyperplanes by
   definition), so the tie convention is irrelevant to the claim, as
   stated.

The induction argument in the note is therefore correct, including its
use of Q = {ℓ_v} over ALL internal nodes (needed so that whichever node
is reached, its query has constant sign on C).

### §1(d): Q(N) = all masked forms refines the net's output

Re-derivation (layer induction on a cell C of A(Q(N))). Layer-1
pre-activations are affine in x — these are masked forms with the trivial
(empty) mask, hence in Q(N), so their signs are constant on C, and each
σ(z_i) equals a fixed affine function (z_i itself) or 0 on C. Inductively
assume all units before unit j are, on all of C, equal to fixed affine
functions (the realized masked values). Then z_j equals on C a specific
masked form m_j ∈ Q(N) (the one with the realized earlier-layer mask);
sgn m_j is constant on C; hence σ(z_j) ∈ {m_j, 0} is a fixed affine
function on C. By induction the output is affine on C. Including ALL
masks (realizable or not) in Q(N) is exactly what makes the induction
closed. So Q(N) refines f. Verified.

---

## Item B — §3 Lemma (local necessity), points (i)–(iv)

**Verdict: VERIFIED** (with two fillable implicit steps and one wording
imprecision, none affecting correctness — details below, for the record).

### Setup check

Pieces (maximal connected open sets on which f is affine) are well defined
and finite in number: f is affine on each cell of some finite arrangement
(§1), each cell is contained in a maximal piece (Zorn: a chain of
connected open sets carrying f-affine extensions of a fixed cell's term
has a connected open affine union), and distinct pieces are disjoint
(if P⁺ ∩ P⁻ ≠ ∅, the terms agree on the nonempty open intersection, so
f is a single affine function on the connected open union, contradicting
maximality unless P⁺ = P⁻). Finiteness of the arrangement gives finitely
many cells, hence finitely many pieces. The note does not spell out
disjointness, but it is standard and fillable; the Lemma uses it (see (i)).

### Main line of the Lemma

Suppose p ∈ rel-int(F) with p ∉ ⋃_{ℓ∈Q}{ℓ = 0}. The union is a finite
union of closed sets, hence closed, so dist(p, union) = ε > 0; shrink ε so
that U = B(p, ε) ⊆ int(B). U is connected and avoids all query
hyperplanes, so it lies in a single cell of A(Q) (a connected set lying in
the complement is contained in one component). That cell is
full-dimensional, so refinement gives f = g (affine) on U.

### (i) Does every neighborhood of p meet BOTH pieces? — YES.

p ∈ F ⊆ cl(P⁺) ∩ cl(P⁻) by the definition of a shared face. Moreover
p ∈ ∂P⁺ (not int P⁺): if a ball around p lay inside P⁺, that ball would
also meet P⁻ (p ∈ cl(P⁻), P⁻ open), contradicting disjointness of
distinct pieces; symmetrically p ∈ ∂P⁻. Then p ∈ cl(P⁺) means every
neighborhood of p meets P⁺, and likewise P⁻. So U ∩ P⁺ and U ∩ P⁻ are
nonempty and OPEN (intersection of two open sets in ℝ^d). On them
f = t₊ resp. t₋ (definition of piece), and also f = g; so the affine g
agrees with t₊ on a nonempty open set, forcing g = t₊ (an affine function
zero on a nonempty open set is identically zero — its gradient vanishes
there and it takes the value 0 there); likewise g = t₋. Hence t₊ = t₋,
contradicting the wall-face hypothesis t₊ ≠ t₋. Sound. Note continuity of
f is not even needed in this step; refinement + piece structure suffice.

*One implicit step, checked and fillable:* the proof shrinks the ball into
int(B), which presupposes p ∈ int(B). This holds in the note's framework:
pieces are finite unions of arrangement cells; if two distinct pieces (hence
two distinct cells C_i ≠ C_j) had closures sharing a (d−1)-open chunk of
∂B, their separating query ℓ (distinct cells have distinct sign vectors,
so some query has opposite strict signs) would vanish on that chunk, hence
{ℓ = 0} would be the facet's supporting hyperplane — on which every
interior cell has the same sign. Contradiction. (Detailed chain: a shared
(d−1)-face F ⊆ cl(P⁺) ∩ cl(P⁻) with rel-int(F) meeting ∂B in a
(d−1)-dimensional set would, via the finite cover of that set by closed
cell-closure traces and the same elementary Baire step, produce one cell
pair sharing a (d−1)-open facet chunk — impossible as shown.) So
rel-int(F) ⊆ int(B) for every wall face; the presupposition is provable
within the note's own definitions. Recorded as an implicit step, not an
error.

### (ii) The finite closed-cover (elementary Baire) step — VALID.

Each {ℓ = 0} ∩ rel-int(F) is relatively closed in rel-int(F), and
rel-int(F) is a nonempty relatively open subset of the hyperplane H ≅
ℝ^{d−1}, so rel-int(F) is nonempty and open in itself. If every
{ℓ = 0} ∩ rel-int(F) had empty relative interior, their FINITE union
would too: this is the finite version of Baire, which needs no
completeness — given a nonempty open V inside the union, subtract the
closed sets one at a time; at each stage the remainder is nonempty open
(the k-th closed set has empty interior, so it cannot contain the current
nonempty open remainder). But the union equals rel-int(F), which has
nonempty relative interior. Contradiction; so some {ℓ₀ = 0} ∩ rel-int(F)
has nonempty relative interior, i.e. contains a relatively open
(d−1)-dimensional piece of H. Valid. (Also: the witness ℓ₀ is then
nonconstant — a constant query has empty zero set and contains no such
piece — so {ℓ₀ = 0} is a genuine hyperplane.)

### (iii) Hyperplane identity — VALID (d ≥ 2).

A nonempty relatively open subset S of H has affine hull S = H. If
S ⊆ {ℓ₀ = 0} ∩ H with {ℓ₀ = 0} a hyperplane distinct from H, then
H = aff(S) ⊆ {ℓ₀ = 0}, and a (d−1)-dimensional affine subspace contained
in another (d−1)-dimensional one equals it — contradicting distinctness.
(Equivalently: distinct hyperplanes meet in dimension ≤ d−2, or not at
all if parallel.) So {ℓ₀ = 0} = H. Valid.

### (iv) The d = 1 remark — VERIFIED, with one wording imprecision.

In d = 1: pieces are open intervals; a wall face is a point p where two
intervals with different terms meet. The Lemma applies verbatim (the
"ball" is an interval avoiding all query zero-points; it is connected, so
it lies in one component of int(B) minus finitely many points; f affine
on it; every neighborhood meets both intervals; g = t₊ = t₋ —
contradiction). The covering step is trivial (rel-int(F) = {p}; some query
covers it). Counting: a query witnessing wall point p is nonconstant
(a constant query covers nothing) and a nonconstant affine ℓ : ℝ → ℝ
vanishes at exactly one point; hence distinct wall points are witnessed
by distinct queries, and |Q|_H ≥ W(f) for d = 1. The conclusion is
correct.

*Wording imprecision (nit, does not affect the result):* the remark's
sentence "a nonzero affine ℓ : ℝ → ℝ vanishes at exactly one point" is
literally false for ℓ ≡ c ≠ 0 (it vanishes nowhere). The correct statement
is "nonconstant", or equivalently "any query that witnesses a wall point
vanishes exactly there". Since constant queries witness nothing and
cannot be the covering query supplied by step (ii), the proof and the
bound are unaffected. Noted for the record; not a flaw in the theorem.

---

## Item C — Theorem 1's conclusion and the counting logic

**Verdict: VERIFIED.**

### Every wall hyperplane is a query hyperplane

Fix a wall face F with hyperplane H. The Lemma gives
rel-int(F) ⊆ ⋃_{ℓ∈Q} ({ℓ = 0} ∩ rel-int(F)); each member is relatively
closed in rel-int(F) (preimage of closed {0} under a continuous function,
intersected); rel-int(F) is nonempty relatively open in H ≅ ℝ^{d−1}.
By the elementary Baire step (verified in B(ii)) some
{ℓ₀ = 0} ∩ rel-int(F) contains a relatively open (d−1)-piece of H; by
hyperplane identity (B(iii)) {ℓ₀ = 0} = H. So H is the hyperplane of a
query. This holds for each of the W(f) distinct wall hyperplanes.

### The count

Let H_1, …, H_W be the distinct wall hyperplanes (W = W(f)), and pick one
witnessing query ℓ_j ∈ Q with {ℓ_j = 0} = H_j for each. If H_j ≠ H_k then
ℓ_j ≠ ℓ_k, because a single query has a single zero hyperplane
({ℓ_j = 0} = {ℓ_k = 0} would force H_j = H_k). So the witnesses are W
distinct elements of Q, whose zero sets are the W distinct hyperplanes
H_j. Consequently the set of DISTINCT query hyperplanes
{{ℓ = 0} : ℓ ∈ Q} contains the W distinct sets H_1, …, H_W as elements,
so |Q|_H ≥ W(f). The injection argument is airtight; note also the bound
holds a fortiori if one insisted on counting queries rather than
hyperplanes (W ≤ |Q| ≤ … is not claimed, and is not needed).

### Remark (ii) — tie convention

Correct. Theorem 1 is a statement about the query SET as a family of
hyperplanes: refinement (§1(a)) is a property of the arrangement A(Q)
only, the Lemma concerns a point off all query hyperplanes, and the
covering/Baire/identity steps concern {ℓ = 0} as a set. A tie convention
changes evaluation only AT query hyperplanes and changes neither Q nor
A(Q) nor which leaves are reached on open cells. Irrelevant to the bound,
as claimed.

### Remark (iii) — scaling canonicalization / counting hyperplanes, not faces

Consistent and correct. |Q|_H identifies queries differing by a nonzero
scalar because {ℓ = 0} = {αλ = 0} for α ≠ 0 — this is exactly the
hyperplane-identity notion used in the proof, and it cannot merge two
witnesses of distinct wall hyperplanes (their hyperplanes differ). One
geometric wall hyperplane carrying several wall faces is counted once on
both sides (W(f) counts hyperplanes containing ≥ 1 wall face), matching
the exp-018 F-5 canonical wall-line count. The d = 1 analogue (one
geometric point = one wall) matches remark (i).

---

## Summary of noted nits (all fillable; none affects the theorem)

1. B(i): disjointness of distinct pieces is used implicitly; standard and
   provable from maximality (agree-on-open-set + connected-union argument).
2. B: the Lemma implicitly needs p ∈ int(B) (ball inside int(B));
   provable from the finite-arrangement structure (separating-hyperplane
   argument at the boundary), but not spelled out in the note.
3. B(iv): "nonzero affine ℓ : ℝ → ℝ vanishes at exactly one point" should
   read "nonconstant"; constant queries are inert in the argument and the
   d = 1 bound is unaffected.

None of these is an error in a claim or in the proof logic; the proofs
close after the fillable steps above.

---

VERDICT SUMMARY: 3/3 VERIFIED, 0 FLAW, 0 QUESTION
