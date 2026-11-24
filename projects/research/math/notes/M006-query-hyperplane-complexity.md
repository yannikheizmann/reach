# M006 — The query-hyperplane complexity of a piecewise-affine
# function: #walls is a lower bound for every sign-pattern structure
# (OQ6 resolved for the fixed model)

Status: **Theorem 1 PROVED** (§3 — elementary, complete).
**Theorem 2 PROVED** (§9, added same day: the wall set refines f
— so W(f) = the exact query-hyperplane complexity, BOTH sides
unconditional; REGION's routing is exact for EVERY continuous
PWAff f, and the F-5/F-5′ family-scale labeling on sufficiency is
lifted). **Proposition 2a/2b PROVED** (§4 — leaf lower bounds).
**§9.2 corrects the §4 corollary's leaf sentence** (the
leaf-attainment was family-observed; in general pieces can
straddle wall hyperplanes — machine-checked example
max(0, x₂, x₃): 3 pieces, W = 3, 6 oblivious patterns, 4-leaf
exact tree). The model (§1) is the formalization OQ6 said must
be fixed first; it covers adaptive decision trees and DAGs,
oblivious pattern routing (the REGION representation), cell-table
routing (CELLS), and ReLU nets themselves (Corollary 3).
Machine corroboration over the 952-net exp-021 universe: §5
(corroboration, not evidence — the theorems need no machine
input).

**E22 audit-driven precision (§8, added same day):** chunk E22a
(independent referee) VERIFIED §1/§3 3/3 with three precision nits
(folded in below); the §2/§4-side chunk attempts died silently
(4 launches) and the adversarial re-derivation of §2/§4 executed
main-agent-side per the exp-015/016 precedent (§8), with an
independent verification chunk to be retried at the next audit
window. All refinements are precision-only; no claim, statement,
or conclusion changed.

## 1. The model (fixed)

**Sign-pattern structures.** Let B ⊂ ℝ^d be a box (any compact
convex set with nonempty interior works) and f : B → ℝ a continuous
piecewise-affine function (PWAff: f is affine on each cell of some
finite affine-hyperplane arrangement restricted to B — equivalently
the function computed by some ReLU net, or any finite
max-of-affines/min-of-affines combination; the class of continuous
PWAff functions on B).

A finite set Q of nonzero affine functions on ℝ^d **refines** f if
f is affine on every full-dimensional cell of the arrangement
A(Q) := the decomposition of int(B) by the hyperplanes {ℓ = 0},
ℓ ∈ Q (the cells are the connected components of
int(B) ∖ ⋃_{ℓ∈Q} {ℓ = 0}; each is an open convex polytope).

|Q|_H := the number of DISTINCT hyperplanes {ℓ = 0}, ℓ ∈ Q
(queries differing by a scalar multiple count once).

**Why this is the right model class.** Every finite structure that
computes f by affine sign tests with affine outputs is captured:

(a) *Adaptive binary structures* (decision trees; decision DAGs):
internal nodes v labeled by nonzero affine ℓ_v; evaluation follows
the sign of ℓ_v (any fixed tie convention); each leaf carries an
affine function; the output is the reached leaf's function; the
structure is exact on B. Let Q = {ℓ_v}. **Claim:** x ↦ reached
leaf is constant on each cell of A(Q). Induction along the path:
on a cell C all signs of all ℓ ∈ Q are constant; the path from the
root is determined (at each reached node the answer is fixed on C,
hence the next node is fixed); so the leaf is fixed on C, and
f = g_leaf on C — f is affine on C. So Q refines f.

(b) *Oblivious pattern routing* (REGION): all queries evaluated,
pattern → table → affine term. Same conclusion, trivially.

(c) *Cell-table routing* (CELLS): parent sign queries + per-parent
form-sign queries, then a term. The query set is finite affine; the
output is affine per realized pattern; same conclusion.

(d) *ReLU nets* (any depth): let Q(N) = all masked-form hyperplanes
of N (for every activation mask, the affine function each pre-
activation z becomes under that mask — exactly the candidate set of
the exp-021 B21 recompute). On a cell of A(Q(N)) every unit sign
and every masked-form sign is fixed, so every σ(z_j) is a fixed
affine function or 0, so the output is affine. So Q(N) refines f.
(Adaptive structures are, like the net, functions of finitely many
affine signs with affine pattern-outputs; the model is exactly this
class.)

## 2. Walls

For continuous PWAff f on int(B): a **piece** of f is a maximal
connected open set on which f is affine (f equals one affine
function t_P on P). A **wall face** is a (d−1)-dimensional face
shared by the closures of two pieces P⁺, P⁻ with t₊ ≠ t⁻ (as
affine functions). Every wall face lies in the hyperplane
{t₊ − t⁻ = 0}. **W(f)** := the number of DISTINCT hyperplanes
containing at least one wall face. (The clause t₊ ≠ t⁻ is
automatic for genuine shared (d−1)-faces — equal-term (d−1)-
adjacency is impossible by maximality; see §8(v).) (For d = 1,
faces are points and "hyperplanes" are points; see the remark in
§3.)

## 3. Theorem 1 (the wall lower bound) — PROVED

**Theorem 1.** Let f be continuous PWAff on the box B, and let Q be
a finite set of nonzero affine functions that refines f. Then every
wall hyperplane of f is the hyperplane of some ℓ ∈ Q. Consequently
|Q|_H ≥ W(f).

**Lemma (local necessity).** Let F be a wall face with hyperplane
H, and p ∈ rel-int(F) (relative interior of the face). Then p lies
on some query hyperplane: p ∈ {ℓ = 0} for some ℓ ∈ Q.

*Proof of the Lemma.* Let p ∈ rel-int(F) ∩ int(B) (see §8(ii)).
Suppose not: p ∉ ⋃_{ℓ∈Q} {ℓ = 0}. The union
is closed and finite, so dist(p, ⋃{ℓ=0}) = ε > 0; shrink ε so the
open ball U = B(p, ε) lies in int(B). Then U meets no query
hyperplane, so U lies in a single cell of A(Q) (cells are the
components of the complement of the union; U connected). Since Q
refines f, f is affine on that cell, hence on the open
neighborhood U of p.

But p ∈ rel-int(F): every neighborhood of p meets P⁺ and P⁻ (p lies
in the boundary of the open sets P⁺, P⁻ — boundary points of open
sets are approached by the set). So U ∩ P⁺ and U ∩ P⁻ are nonempty
open sets on which f equals t₊ resp. t⁻. The affine function g
with f = g on U agrees with t₊ on the nonempty open set U ∩ P⁺,
and two affine functions agreeing on a nonempty open set are
equal; likewise g = t⁻. Hence t₊ = t⁻ — contradicting F being a
wall face. ∎

*Proof of Theorem 1.* Fix a wall face F with hyperplane H. By the
Lemma, rel-int(F) ⊆ ⋃_{ℓ∈Q} ({ℓ = 0} ∩ rel-int(F)). Each set
{ℓ = 0} ∩ rel-int(F) is relatively closed in rel-int(F), and
rel-int(F) is a nonempty relatively open subset of the hyperplane
H ≅ ℝ^{d−1}. A finite union of closed sets with empty relative
interior has empty relative interior (elementary: the finite-union
step of the Baire category theorem); so some {ℓ₀ = 0} ∩ rel-int(F)
has nonempty relative interior in F: it contains a relatively open
(d−1)-dimensional piece of H. If {ℓ₀ = 0} were a hyperplane
distinct from H, the intersection {ℓ₀ = 0} ∩ H would have dimension
d−2 < d−1 and could contain no such piece. So {ℓ₀ = 0} = H.

Thus each of the W(f) distinct wall hyperplanes H_j is the
hyperplane of some query ℓ_j ∈ Q. Distinct hyperplanes are witnessed
by distinct queries (one query has one hyperplane), so
|Q|_H ≥ W(f). ∎

**Remarks.**
(i) d = 1: a wall "face" is a point p where two intervals with
different terms meet; the Lemma applies verbatim (a ball = interval
avoiding all query zero-points lies in one cell); the covering step
is trivial; and any query witnessing a wall point is nonconstant
(§8(iii)) and a nonconstant affine ℓ : ℝ → ℝ vanishes at exactly
one point, so distinct wall points require distinct queries. The
conclusion |Q|_H ≥ W(f) holds for all d ≥ 1.
(ii) Ties at query hyperplanes never enter the argument (it
concerns open cells only), so the tie convention of a structure is
irrelevant to the bound.
(iii) The same query hyperplane can carry several wall faces of f;
the bound counts hyperplanes, matching the machinery's canonical
wall-line count (exp-018 §2, reps3).

## 4. Proposition 2 (leaf lower bounds) — PROVED

**Proposition 2a.** If a sign-pattern structure (as in §1(a–d)) is
exact for f, then its number of leaves is at least the number of
DISTINCT affine terms of f.

*Proof.* Each distinct term t_i of f is f's value on some nonempty
open set (inside a piece carrying t_i). A point x of that piece OFF
all query hyperplanes (see §8(iv)) reaches a leaf L with output
g_L; f = g_L on a neighborhood of x, and g_L agrees with t_i on an
open set, so g_L ≡ t_i. Distinct terms thus require distinct
leaves (one leaf carries one affine function). ∎

**Proposition 2b.** If, in addition, every leaf region is convex
(e.g. decision trees: a leaf region is the intersection of the
halfspaces along its path; oblivious pattern routing: pattern
regions), then #leaves ≥ #pieces(f).

*Proof.* Let R be a convex leaf region with output g; exactness
gives R ⊆ {x ∈ int(B) : f(x) = g(x)}. Work with the interior
points of R (see §8(iv); every piece is served by a leaf whose
region's interior meets it openly). Suppose int(R) meets two
distinct pieces A, B of f. Both carry term g (f = g on int(R) ∩ A
and int(R) ∩ B, nonempty open, so the pieces' terms equal g).
Then A ∪ (int(R)∩int(B)) ∪ B is open, connected (each of the three
sets is open and connected; the pairwise intersections are
nonempty open, so the union is connected), and f = g on all of it
— one affine function on a connected open set — so it lies in a
single maximal affine piece, contradicting the distinctness of A
and B. So each convex leaf region meets at most one piece; every
piece is met by some leaf (pieces have nonempty open interior);
hence #leaves ≥ #pieces. ∎

**Corollary (REGION is hyperplane-optimal; leaf counts — see §9.2).**
By Theorem 1, any sign-pattern structure for f uses ≥ W(f) distinct
query hyperplanes; by Theorem 2, REGION's query set (the walls)
attains W(f) — so REGION is hyperplane-optimal within ALL
sign-pattern structures (adaptive reuse cannot beat the wall
count), unconditionally. By Prop 2b, any convex-leaf structure
uses ≥ #pieces(f) leaves; REGION's leaf count is its realized
strict-sign pattern count, which equals #pieces(f) exactly when no
piece straddles a wall hyperplane (true in every machine-checked
family) and exceeds it in general — see §9.2 for the corrected
statement and the machine-checked straddle example
(max(0, x₂, x₃): 3 pieces, 6 patterns, a 4-leaf exact tree).
This promotes exp-018's "decision complexity = (#pieces, #walls)"
from a model-internal description to: #walls = the exact
query-hyperplane complexity (both sides proved), and #pieces = a
leaf lower bound for all convex-leaf structures, with attainment
characterized in §9.2.

**Corollary 3 (nets carry the walls).** For a ReLU net N computing
f, the masked-form query set Q(N) refines f (§1(d)), so every wall
hyperplane of f is the hyperplane of some masked form of N. In
particular no net — and no exact representation in the model — can
avoid the walls: the wall inventory is an invariant lower bound
across the representation zoo (NET, CELLS, REGION, trees, DAGs).

## 5. Machine corroboration (not evidence — the theorem is proved)

The exp-021 universe (952 nets, exact arithmetic) corroborates every
instance of the theorem's inequalities: for each net,
|hyperplanes(Q(N))| ≥ W (Corollary 3), the CELLS query set
(parent unit planes ∪ per-parent distinct form planes) has
≥ W hyperplanes, and the REGION table size = #pieces =
#distinct terms (Prop 2a/2b equalities). Script:
math/m006_corroboration.py; output math/m006_corroboration.txt
(952/952, exact).

## 6. What this does NOT prove (honest scope)

- **No op-count or storage lower bound.** |Q|_H ≥ W bounds the
  number of distinct test hyperplanes, not evaluation cost or
  bytes: a structure could in principle realize W hyperplanes with
  pathological per-query costs. The registered ops/bytes models
  (exp-018/021) are upper-side accounting; the theorem constrains
  the routing structure, not the cost accounting.
- **Only affine sign tests.** Structures with non-affine queries
  (quadratic or curved decision boundaries), or with outputs that
  are not affine per sign pattern (e.g. rational/polynomial
  combinations of values across pattern boundaries), are outside
  the model. (ReLU nets are inside — their output IS affine per
  full activation pattern — but e.g. a representation using
  division or products of inputs across cells is not.)
- **The upper bound is now PROVED in general** (Theorem 2, §9 —
  superseding this section's earlier statement that the wall-set
  sufficiency was family-scale-only; the F-5/F-5′ labeling is
  lifted). What remains beyond proof: nothing on the hyperplane
  count — W(f) = min |Q|_H over refining Q is unconditional for
  continuous PWAff f on a box, all d ≥ 1. Leaf-count attainment
  is characterized, not always achieved (§9.2).
- **Worst-case SIZE asymptotics** (the original OQ6 phrasing) are
  not addressed: the theorem is per-function, not per-class. The
  exponential-gap question (OBDD-style) for families of nets
  remains open.

## 7. Open residue

1. The F-5/F-5′ sufficiency argument as a full general proof —
   CLOSED same day by Theorem 2 (§9): the fan-walk (S1) IS the
   vertex-case argument; the wall set provably refines f for
   every continuous PWAff f, all d ≥ 1.
2. Extension beyond affine tests: is there a natural non-affine
   query class that beats W (a "curved" decision structure)? Even
   a toy example would delimit the model sharply.
3. Worst-case size of ANY decision structure for net FAMILIES
   (the original OQ6 asymptotic question) — now with Theorem 1 as
   the per-instance anchor.
4. Minimal ADAPTIVE leaf count (added with §9): it can exceed
   #pieces (§9.2's example provably admits no 3-leaf tree — the
   minimum is exactly 4) and can beat the oblivious pattern count
   (4 < 6); characterizing the adaptive leaf complexity of a PWL
   f is open. **[2026-11-18 dated note (E23b, §9.4): "exactly 4"
   is the TREE minimum; over the full §1(a) class including
   decision DAGs the minimum is 3 = #terms — see §9.4(3).]**

## 8. Audit-driven precision (E22, 2026-11-18; conclusions unchanged)

Four refinements found by the audit cycle, folded in for exactness:

(i) **Pieces are pairwise disjoint** (used implicitly in §3). If
two maximal pieces intersected, their union would be a connected
open set carrying one affine function (the terms agree on the
nonempty open intersection), contradicting maximality. Hence a
wall-face interior point lies in the boundary of BOTH adjacent
pieces and in the interior of neither, as the Lemma requires.

(ii) **The Lemma's point p lies in int(B).** §2 takes pieces
inside int(B); a shared (d−1)-face cannot lie entirely in ∂B: its
carrier hyperplane would then be a facet hyperplane of B (both are
(d−1)-dimensional), leaving room for at most ONE of the two
adjacent pieces on the interior side — contradiction. So
rel-int(F) ∩ int(B) is nonempty, and the Lemma is stated for
p ∈ rel-int(F) ∩ int(B).

(iii) **d = 1 remark wording:** "nonzero" should read
"nonconstant" (a constant nonzero affine query vanishes nowhere
and witnesses no wall point; either way the bound stands).

(iv) **Prop 2a/2b: choose sample points off the query
hyperplanes.** Each piece P is d-dimensional, so
P° := P ∖ ⋃_{ℓ∈Q}{ℓ=0} is nonempty; every x ∈ P° follows a
path with all strict signs, so x lies in the INTERIOR of its leaf
region R. In 2a this yields a nonempty open set (int(R) ∩ P) on
which g_L agrees with t_i, forcing g_L ≡ t_i. In 2b, run the
merging argument on int(R) ∩ int(B) — open and convex (interior
of an intersection of halfspaces, intersected with the open box)
— so the union A ∪ (int(R)∩int(B)) ∪ B is open, connected, and
carries one affine function g, hence lies in a single maximal
piece, contradicting the distinctness of A and B. With this, the
adversarial cases close: same-term pieces touching only at a
vertex (the convex leaf interior supplies the connection, no
shared face needed); boundary-only leaf contact (irrelevant —
every piece is served with an interior-overlap leaf via P°);
non-open leaf regions (handled via int(R)); non-convex PIECES
(the proofs of 2a, 2b, and Theorem 1 never use piece convexity).

(v) **The "different terms" clause of the wall definition is
automatic for genuine shared (d−1)-faces.** Two distinct pieces
with EQUAL terms cannot share a (d−1)-face F: take q ∈ rel-int(F)
off the finitely many other arrangement hyperplanes (possible as
above); near q exactly two cells meet, one per side, and any cell
whose closure contains a (d−1)-piece of F has its term equal to
t on that piece — hence equal to t globally — so it merges with
both sides into one maximal piece, a contradiction. (Cells
touching F only at vertices do not obstruct connectedness of the
merged union.) So the qualifier t₊ ≠ t₻ in §2 is a definition,
not an extra hypothesis — same-term (d−1)-adjacency is
impossible. This matches the machinery's same-term gluing.

Audit provenance: E22a (independent chunk,
audits/scratch-critic/e22a_report.md) VERIFIED items §1(a), §1(d),
and all of §3 — 3/3 VERIFIED, 0 FLAW — and surfaced (i)–(iii);
(iv)–(v) come from the main-agent-side adversarial re-derivation
of §2/§4 (the E22b chunk died silently 4/4; retries scheduled at
the next audit window per the exp-015/016 envelope precedent).

## 9. Theorem 2 (sufficiency, general): the wall set refines f —
   the query-hyperplane complexity is EXACTLY W (§9 added same
   day; closes §7.1; CORRECTS the §4 corollary's leaf sentence)

### 9.1 Theorem 2 — PROVED

**Theorem 2.** Let f be continuous PWAff on the box B, with wall
hyperplanes H_1, …, H_W (§2). Let Q_W be any finite set of affine
functions with {ℓ = 0} = {H_1, …, H_W} (one per wall). Then Q_W
refines f: f is affine on every cell of A(Q_W). Hence

  W(f) = min { |Q|_H : Q refines f },

with Theorem 1 the lower bound and Q_W the attaining upper bound.
The exactness of wall-pattern routing (the REGION representation)
now holds for EVERY continuous PWAff f, all d ≥ 1 — the
family-scale labeling on F-5/F-5′ sufficiency is lifted.

**Lemma S1 (fan-walk).** Every non-affine point of f in int(B)
lies on a wall hyperplane. *Proof.* Call q ∈ int(B) non-affine if
f is affine on no neighborhood of q. Fix any finite arrangement
A(Q_f) refining f (exists by PWAff-ness; its cells lie in f's
pieces). The cells C with q ∈ cl(C) are exactly the cells of the
restricted arrangement of the hyperplanes of Q_f THROUGH q; near
q they tile a neighborhood of q (up to the lower-dimensional
traces of those hyperplanes). If all of them carried one term t,
then f = t on their union and, by continuity, across the traces,
so f = t on a neighborhood of q — q affine, contradiction. So
≥ 2 distinct terms occur among them. The local adjacency graph —
cells with q ∈ cl(C), joined when they share a (d−1)-face F with
q ∈ cl(F) — is connected: only the finitely many hyperplanes of
Q_f through q meet a small enough ball around q (positive
distance to the rest, by finiteness), and near q the cells with
q ∈ cl(C) are exactly the cones of the induced fan, whose every
(d−1)-face is scaling-invariant and hence automatically has q in
its closure (so the "q ∈ cl(F)" clause discards nothing);
connectivity of the fan's chamber graph is the classical
gallery-walk: a generic segment between interior points of any
two cones crosses the through-q hyperplanes transversally, one at
a time, and each crossing steps across a shared face (for d = 2
it is the cyclic order of arcs of a circle). Walking this connected graph from a
cell of one term to a cell of another term, some step crosses an
edge whose two cells C⁺, C⁻ have DIFFERENT terms. Their shared
face F (with q ∈ cl(F)) is then a (d−1)-face lying in the
closures of the two pieces P⁺ ∋ C⁺, P⁻ ∋ C⁻, whose terms differ —
a wall face — and q ∈ cl(F) ⊆ H(F). ∎ (d = 1: the non-affine
points of a continuous PWL function on an interval are exactly
its kink points, which are the wall points.)

**Lemma S2 (segment gluing).** If f is continuous on an open
convex set C ⊆ int(B) and locally affine at every point of C,
then f is affine on C. *Proof.* Fix p ∈ C and let g be the local
affine germ of f at p. For any r ∈ C the segment [p, r] ⊆ C;
f restricted to the segment is continuous and locally affine at
every interior parameter, hence affine on [0, 1] (the elementary
one-dimensional gluing: the set of parameters up to which the
restriction is affine is open and closed in [0, 1]). Near p the
segment agrees with g, so the segment's slope is g's directional
slope, giving f(r) = g(p) + ⟨∇g, r − p⟩ for every r ∈ C. ∎

*Proof of Theorem 2.* A cell C of A(Q_W) is open convex (a strict
sign region ∩ int(B)) and avoids every H_j; by S1 it contains no
non-affine point of f; by S2, f is affine on C. Together with
Theorem 1 this gives the displayed equality. ∎

Consequences: (a) REGION's routing table is exact for every
continuous PWAff f (at wall/tie points both adjacent terms agree
on the wall, so any tie convention matches f — the F-5 note);
(b) the exact-complexity statement holds unconditionally; (c) the
E18 precision note (ii) vertex case is resolved by the fan-walk
(the vertex lies on the hyperplane of a locally adjacent wall
face).

### 9.2 Correction to the §4 corollary (straddle; the leaf count)

The §4 corollary sentence "REGION uses … exactly #pieces(f)
realized patterns" is FAMILY-OBSERVED (true for every
machine-checked family: no family piece straddles a wall
hyperplane), not a general fact. General truth: a piece may
STRADDLE a wall hyperplane (lie on both sides), because away
from its wall faces a hyperplane can pass through a piece's
interior without f changing term there. Then:

- #realized patterns ≥ #pieces, with EQUALITY iff no piece
  straddles any wall hyperplane. (Straddle ⇒ the piece meets two
  strict-pattern regions ⇒ more patterns than pieces; no
  straddle ⇒ each connected piece avoids every H_j, so each of
  its points has constant sign per wall — sign(ℓ_j) is
  continuous and nonzero on the piece — and the piece lies in
  one pattern region; each pattern region lies in one piece by
  Theorem 2 ⇒ bijection.)
- Obliviousness can therefore cost LEAVES: adaptivity can beat
  REGION on leaf count but never on hyperplanes (Theorem 1) and
  never below #pieces (Prop 2b).

**Machine-checked example (math/m006_straddle_check.py +
.txt, exact, ALL PASS):** f = max(0, x₂, x₃) = σ(x₂) +
σ(x₃ − σ(x₂)) on (x₂, x₃): 3 pieces (terms 0, x₂, x₃; identity
264/264 generic samples), W = 3 (wall hyperplanes {x₂ = 0},
{x₃ = 0}, {x₂ = x₃}), but 6 realized strict-sign patterns
(the x₂-piece straddles {x₃ = 0}: patterns (+,−,+) and (+,+,+);
the x₃-piece straddles {x₂ = 0}; the 0-piece straddles
{x₂ = x₃}). A 4-leaf adaptive tree is exact (all 132 generic
samples; each leaf region inside one piece), beating the
oblivious 6-entry table on leaves, still using 3 = W distinct
query hyperplanes. The tree does NOT attain #pieces = 3 leaves,
and in fact NO 3-leaf tree exists: in any 3-leaf binary tree
exactly one branch is unsplit, so one leaf region is a single
root-halfspace region; by Prop 2b every convex leaf region lies
inside one piece, and with three leaves and three pieces the leaf
regions would have to be the three pieces exactly (a piece split
across two leaves would force one leaf to span two pieces,
contradicting 2b); but none of P₀, P₂, P₃ is a single halfspace
(each is a two-halfspace wedge, e.g. P₀ = {x₂<0} ∩ {x₃<0}). So
the minimal adaptive tree for this f has exactly 4 leaves —
strictly between #pieces = 3 (the 2b lower bound) and the
oblivious count 6. The §4 attainment remark is thus repaired:
oblivious and adaptive leaf counts equal #pieces exactly when the
pieces admit a compatible nested halfspace structure; in general
both can lie strictly above it.

The §4 corollary's HYPERPLANE-optimality claim (REGION attains
W among all sign-pattern structures) is unaffected and now
unconditional by Theorem 2.

### 9.3 E23a audit-driven precision (same day; conclusions unchanged)

The independent chunk E23a (audits/scratch-critic/e23a_s1_report.md)
re-derived Lemma S1 step by step (fan bijection; density+continuity
term count; gallery-walk connectivity; the walk ⇒ wall-face
closure step), re-checked Theorem 2's use of S1 and S2, confirmed
W(f) < ∞ is available so the displayed min is well-formed, and
adversarially ruled out the four flagged constructions (4+-cell
vertices; non-wall refining hyperplanes through q — possible but
harmless, since the walk's edge is certified by different CELL
terms, not by which refining hyperplane carries the face;
non-through-q hyperplanes — locally invisible; different-term
cells adjacent only off q — impossible at a fan, all faces being
scaling-invariant). VERDICT: VERIFIED, 0 FLAW. Its four
wording-level notes, folded in: (1) S1(ii)'s sphere phrasing is
replaced by the self-contained gallery-walk (above); (2) the
local-fan reduction explicitly uses finiteness for the positive
distance; (3) if wall faces are read as faces within int(B),
replace F by F ∩ int(B) in step (iii) — still (d−1)-dimensional
with q in its closure (cosmetic); (4) W(f) < ∞ used by Theorem 2
implicitly — one line: every piece contains a cell of any
refining arrangement, so f has finitely many pieces and terms,
and every wall hyperplane is {t_i − t_j = 0} for a distinct-term
pair.

### 9.4 E23b audit outcome (2026-11-18; §9.2 VERIFIED, 0 FLAW;
### one scope datum for §7.4)

The independent chunk E23b (audits/scratch-critic/
e23b_m006_report.md; check script + exact output archived alongside)
re-derived the §9.2 no-3-leaf argument from first principles and
machine-corroborated it: exhaustive search over 2,270,700
candidate 3-leaf trees per box (all primitive integer queries in
[−3,3]³, both sides at both nodes, all 27 leaf labelings,
best-case tie handling) on a symmetric box [−1,1]² and an
asymmetric box [−2,0.5]×[−0.5,3] found ZERO exact trees; the
forced sandwich (A)+(B) fails for all 342 nonzero coefficient
triples; the 4-leaf tree is exact at every closed-grid point
including ties. VERDICT: VERIFIED, 0 FLAW. Fold-in:

(1) **Box independence (strengthening).** The argument holds for
EVERY box on which the example has 3 pieces: 3 pieces forces
0 ∈ int(B), which is exactly the ingredient making each wedge's
origin-corner an INTERIOR corner of the box — so the geometric
impossibility (a halfspace ∩ int(B) region is bounded inside
int(B) by a single line segment, never two non-collinear rays)
is valid on every such box. The compressed clause "none of
P₀, P₂, P₃ is a single halfspace" thus silently uses 0 ∈ int(B) —
entailed by the example's own data (3 pieces / W = 3 /
6 patterns), so no gap results; recorded here for a polished
write-up.

(2) **Tie conventions are harmless.** (A) holds for every tie
convention, and exactness itself forces tie points of the served
piece on {ℓ₁ = 0} to route to the unsplit leaf (terms differ at
every point of each piece); the closed-region reading {ℓ₁ ≥ 0}
only strengthens (B).

(3) **DAG scope datum (resolves the §7.4 over-read; a genuine
sharpening).** "The minimum is exactly 4" is the minimum for
adaptive TREES. Over §1(a)'s full structure class (decision DAGs
included) the minimum is 3 = #terms: merge the 4-leaf tree's two
x₃-labeled leaves into one node — both internal nodes point to
the same x₃ leaf, whose region {x₂ ≥ 0, x₃ ≥ x₂} ∪ {x₂ < 0,
x₃ ≥ 0} is non-convex (so Prop 2b correctly does not apply), and
the structure is exact everywhere. Sharpened story:
#terms = 3 = min DAG < min tree = 4 < oblivious = 6 —
adaptivity achieves #terms for DAGs but not for trees on this
example. [Main-agent hand-verified: all four leaf regions
evaluate f exactly; critic machine check P5 agrees.]

(4) **Cosmetic nit (fixed same day, dated).** The docstring of
math/m006_straddle_check.py carried the FALSE identity
"σ(x₂)+σ(x₃)−σ(x₂+x₃)" (e.g. 0 ≠ f(1,1) = 1); the code
implements, and the preserved .txt output tested, the CORRECT
identity σ(x₂)+σ(x₃−σ(x₂)). Docstring corrected; code and
preserved outputs untouched.

(5) **Methodological (recorded for our own discipline).** The
critic's first machine pass used a 1/4-step grid that never
sampled the sector {0 < x₃ < x₂} and produced 56 spurious
"exact trees" — every one died at unsampled in-box points after
re-stepping the grid. Grid evidence is weak in BOTH directions;
the analytic proof is the decisive evidence, the search is
corroboration. Independent validation of this programme's
exact-arithmetic + probe-before-registration stance.

### 9.5 The §7.4 portfolio sample (2026-11-19): the adaptive
### leaf complexity — the no-cutting lemma, the recursive
### separability characterization, and the all-convex wedge
### specimen (BOUNDED SAMPLE; the claims PROVISIONAL pending
### the (λ57) second hand; machine corroboration 47/47 ALL
### PASS, exact Fractions, audits/m006_s74_portfolio_sample.py
### + its output)

The §7.4 residue asked: characterize the adaptive (tree) leaf
complexity of a PWL f — the DAG minimum is #terms trivially
(sink-merging, §9.4(3)); the TREE minimum can exceed it (§9.2:
4 > 3). The sample pins the mechanism and a NEW datum.

**(A) THE NO-CUTTING LEMMA (hand proof).** Let f be continuous
PWAff on the box B with distinct terms t_1..t_m and term regions
T_i ⊆ int(B) (the open sets where f = t_i). Let T be an exact
binary affine-query tree with EXACTLY m leaves, each labeled by
a term. Then no query line of T MEETS any T_i. *Proof.* Each
leaf L has an open convex path region R_L; exactness gives
f = t_{k(L)} on R_L ∩ int(B). For p ∈ T_i: the leaf reached from
p is labeled t_{k} with t_k = t_i near p (T_i open), hence
k = i (distinct affine functions agreeing near a point are
identical). So every T_i-point reaches a t_i-labeled leaf; with
m leaves and m terms each term has exactly ONE leaf. If a query
line H (on the path to the T_i-leaf) met T_i at p, then T_i
points near p lie strictly on both sides of H (T_i open), reach
BOTH subtrees, and by the first paragraph BOTH reached leaves
carry label t_i — two t_i-labeled leaves for m terms ⟹ some
term has no leaf, and its points would force that label by the
same argument. Contradiction. ∎ (Corollary: each R_{L_i} is
convex with T_i ⊆ R_{L_i} ⊆ closure(T_i), so conv(T_i) ⊆
closure(T_i) — NONCONVEX term regions alone already forbid an
#terms-leaf tree: presumably the §9.2 specimen's mechanism; the
E23b exhaustive search is consistent with either mechanism.)

**(B) THE CHARACTERIZATION (convex term regions).** For CONVEX
T_i: a line cuts T_i iff it meets T_i (convexity + openness);
the T_i tile int(B) minus the wall set W (the region
boundaries). So a query is non-cutting iff its int(B)-trace lies
IN W. Hence: **an #terms-leaf exact tree exists ⟺ the term
partition admits a recursive splitting tree whose every query
line's int(B)-trace lies in the wall set**, splitting the
remaining terms nontrivially down to single terms. (|x|+|y| on
the box: the walls are the two FULL coordinate axes; the
axis-queries qualify; the standard 4-leaf tree attains
#terms = 4.) This is §7.4's "characterization" in sharp form:
the obstruction is the WALL SET'S LINE STRUCTURE, not the
regions' shape alone.

**(C) THE WEDGE LAW (the new all-convex datum).** THE SPECIMEN:
B = [−4,4]², the three PROPER sectors at the apex (0,0) —
S1 = {x>0, y>0} (t1 = 0), S2 = {x<0, y−x>0} (t2 = x),
S3 = {y<0, x−y>0} (t3 = y), continuous (the pairwise agreements
on the three shared wall RAYS: the +x axis, the +y axis, and
the 225° ray y=x, x<0). All three T_i are CONVEX — yet the wall
set is three RAYS (the wall lines' other halves are INTERIOR to
sectors: the −x axis lies in the open S2, machine-witnessed at
(−1,0)), so NO line's int(B)-trace lies in W: every nontrivial
query meets some T_i, cuts it, and by the lemma no 3-leaf tree
exists — **min adaptive tree = 4 = #terms + 1 with ALL-CONVEX
term regions** (the 4-leaf witness: root y≥0 [cuts S2], then
x≥0 above / y−x≥0 below). The failure mechanism is DIRECTIONAL/
LINEAR (the wall set contains no full line), NOT convexity.

**(D) THE REALIZABILITY COLLAPSE (why the +1 is FORCED for every
3-sector apex partition).** A 3-sector apex partition whose wall
set DOES contain a full line has an opposed boundary pair (one
sector = a halfplane). But then continuity collapses it: with
t_U on the halfplane, t_R, t_L on the two lower sectors sharing
the second line's ray, the agreements give t_R − t_U ∝ y and
t_L − t_U ∝ y (vanishing on the ±x rays of the shared line) but
t_R − t_L ∝ x (vanishing on the −y ray); the two proportionality
classes intersect only at 0 (machine: the 2×2 homogeneous
system is nonsingular), so t_R = t_L — the partition has only
TWO distinct terms. **Corollary: every REALIZABLE 3-sector
common-apex partition has three proper sectors, hence min
adaptive tree exactly 4 = #terms + 1.** The E5-style un-sampled
boundary of this law: apex partitions with NON-concurrent walls
(3 walls in general position) — not touched by the sample.

**MACHINE CORROBORATION (47/47 ALL PASS, exact Fractions).**
C1 the three continuity agreements; C2 the sector classification
incl. the pseudo-wall witness (−1,0) ∈ S2; **C3 the grid
census: ALL 576 primitive lines (a,b,c), |a|,|b|,|c| ≤ 4 — of
the 568 meeting int(B), ZERO are non-cutting** (the hand law's
corroboration; the exact per-line cut test = strict signs at
the closure(S_i ∩ B) vertices, apex + ray-exits + box corners);
C4 the three wall LINES' exact cut patterns (x=0 cuts only S3,
y=0 only S2, y=x only S1 — each line's OTHER half is the
pseudo-wall inside a sector); C5 the 4-leaf witness exact at
every off-line primitive point of [−3,3]² (30 points); C6 the
collapse's exact linear algebra. Two smoke catches pre-commit
(recorded in the script docstring): the C5 count arithmetic
31 → 30 (the triple-intersection term) and the C6 determinant
blocks first written with the wrong matrix pattern (ZeroDivision
crash → rewritten as the nonsingularity checks).

**THE PORTFOLIO VERDICT: ALIVE.** The thread justifies a full
unit: (1) the no-cutting lemma + characterization promoted from
PROVISIONAL to audited; (2) the general m-sector/wall-structure
law (when does the wall set contain a full line — the pseudo-
wall phenomenon connects to Theorem 2's wall arrangement); (3)
the nonconvex vs directional obstruction taxonomy (the §9.2
specimen's mechanism identified); (4) the non-concurrent-wall
boundary of the wedge law; (5) the min-tree-vs-#terms gap theory
(can the gap exceed 1? the recursive structure suggests 2 with
nested ray-walls). QUEUED behind the M007 formal units.

### 9.5a THE (λ57) ADJUDICATION (dated 2026-11-19, the same day;
### the genuine second hand: ses_e0bc1f7eeffe0qClT73g5EEs3w via
### one silent-return recovery, GLM-5.3#low compute-first, its
### own exact-Fraction engine at the temp lambda57_check.py, the
### repo read-only; its census WIDENED to |a|,|b|,|c| ≤ 6: 1728
### primitive lines, 1704 meeting int(B), ZERO non-cutting)

**THE LEDGER (each catch first-hand re-verified before
acceptance, per the (λ55) two-way discipline):**

- **CATCH 1 — ACCEPTED: §9.5(A)'s GLOBAL statement is FALSE.**
  The second hand's explicit 4-term counterexample (g above in
  its report: t₁ = 0 on {x<0}; t₂ = x on {x>0, y>x}; t₃ = 2x−y on
  {x>0, −2x<y<x}; t₄ = 4x on {x>0, y<−2x}; ALL FOUR term regions
  convex; an exact 4-leaf tree: root x≥0 → t₁; right: y−x≥0 →
  t₂ / y+2x≥0 → t₃ / else t₄) — first-hand verified by hand this
  window: exact region-by-region, continuous on all four wall
  segments, and the right child's query line y=x MEETS the open
  T₁ at (−1,−1). The error in the first hand's step (b): it
  assumed the meeting term ROUTES THROUGH the query's node — a
  query may freely meet term regions already separated higher in
  the tree. **THE REFINED LEMMA (adopted, the second hand's
  repair): for every term i and every node v ON THE PATH to the
  t_i-labeled leaf, H_v ∩ T_i = ∅** — proved via generic points
  (off all query lines), which also repairs the first hand's
  two proof nits (leaf regions are not open under a fixed tie
  convention; step (a) as written failed at on-line points).
  **THE LOAD-BEARING COROLLARY (the second hand's one-line
  strengthening, adopted): the ROOT's line meets no T_i — so
  min tree > #terms whenever NO line's int(B)-chord avoids all
  term regions.** This root-only law is all the wedge law ever
  needed.
- **CATCH 2 — ACCEPTED: §9.5(B)'s iff is FALSE as a general
  claim** (the same counterexample: W(g) = the full line x=0
  plus two rays; the only wall-traced line x=0 splits t₁ from
  {t₂,t₃,t₄} and never splits the right side — no recursive
  wall-trace tree exists, yet the 4-leaf tree does; the escape
  is precisely the node-relativity of Catch 1: the child queries
  cross T₁, routed elsewhere). REFINED: (i) the ⟸ direction
  (a wall-trace recursive splitting tree ⟹ an #terms-leaf
  tree) STANDS; (ii) the ⟹ direction at m = 3 is SUPPLIED by
  the second hand (the second query forced through the shared
  wall point; the proportionality blocking) — accepted
  provisionally at the sample level, the full check queued for
  the unit; (iii) the general theory direction is
  NODE-RELATIVE: a query's trace within its ROUTED REGION lies
  in the LOCAL wall set (the note's queued item (2) adopts this
  form).
- **CLAIM 3 (the wedge law) — PASS, with the PROOF REPAIRED to
  the root-only invocation** (the note's derivation had cited
  the globally-refuted form; only the root version is needed,
  and it holds — the second hand's own airtight version: a
  chord through the apex needs two opposite collinear wall
  rays [none: all three opposites lie strictly inside
  sectors]; a chord avoiding the apex meets W in ≤ 3 points,
  never a continuum). The 4-leaf witness verified by ITS hand
  proof + 30/30 grid + 2139/2139 on a dense 1/6 grid.
  **min = 4 = #terms + 1 with all-convex regions:
  INDEPENDENTLY CONFIRMED.**
- **CLAIM 4 (the realizability collapse) — PASS**, and the
  second hand FILLED a gap the first hand had not noticed: the
  corollary's "exactly 4" needs the EXISTENCE half for EVERY
  realizable 3-sector apex partition (the first hand exhibited
  only the specimen's witness). The general construction
  supplied and accepted (root = one wall line; children = the
  other two wall lines; the all-spans < 180° geometry forces
  the agreements to propagate along the full lines).
- **CLAIM 5 (machine) — PASS, no discrepancies**: the
  first-hand census 576/568/0 reproduced EXACTLY, and widened
  to 1728/1704/0; the cut test independently derived (the
  vertex-extrema justification incl. the openness subtlety
  spelled out); the count contract 47 arithmetic confirmed; the
  first hand's C6 checks fairly characterized (nonsingularity
  checks — weak but sufficient). Two of ITS OWN bugs disclosed
  honestly (a threshold-vs-probe mismatch; dead draft code) —
  neither mathematical.
- **BEYOND-SCOPE (adjudicated → the unit queue):** the
  node-relative local form of the characterization (queued item
  2, reframed); the root-only lower-bound tool (the sharp
  replacement for the failed global lemma — the unit's central
  technical device); the pseudo-wall-vs-gap observation: the
  second hand's counterexample HAS pseudo-walls yet attains
  #terms leaves (gap 0) — pseudo-wall structure alone governs
  neither the +1 nor the convexity corollaries (the taxonomy
  for queued items 3/5 sharpens: the obstruction is the
  interaction of the wall-set geometry with the ROUTING, not
  any single structural feature).

**THE ADJUDICATED VERDICT: the specimen-level results (C),
(D), and the machine corroboration are CONFIRMED and promoted
PROVISIONAL → AUDITED; (A) and (B) are DEMOTED to the refined
on-path / root-only / ⟸-direction forms (the global statements
stand corrected above, dated). The portfolio verdict stays
ALIVE** — sharpened: the full unit's target is now the
NODE-RELATIVE characterization (the local wall-set law inside
routed regions), with the root-only lower-bound tool and the
m = 3 ⟹ verification as the first proof obligations. THE
MILESTONE: the second consecutive second-hand refutation of a
first-hand claim (after (λ56)'s Lemma-3 catch) — both accepted
on evidence; the two-hand mechanism is now 2-for-2 in catching
real first-hand errors, in both directions ((λ55) the reverse
direction stands too). CRITIC 77.
