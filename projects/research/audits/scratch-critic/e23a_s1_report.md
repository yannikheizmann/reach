# E23a — Independent audit of Lemma S1 (fan-walk) and Theorem 2's use of it

Scope: §9.1 of `math/notes/M006-query-hyperplane-complexity.md`, against the §2
definitions. Method: full re-derivation from first principles, then an
adversarial pass over the four flagged cases. No machine input; no reliance on
§3–§8 beyond the §2 definitions.

---

## 0. Setup and standing facts (re-derived)

Let f be continuous PWAff on the box B ⊂ ℝ^d, Q_f a finite set of nonzero
affine functions refining f (exists by the §1 definition of PWAff), with
hyperplanes H₁,…,H_m. Cells of A(Q_f) = components of int(B) ∖ ⋃{ℓ=0}; each
cell is open and convex (a strict-sign region ∩ int(B)).

**(0a) Cell → piece.** A cell C is a connected open set on which f is affine,
hence C is contained in a unique maximal piece P(C), and f = t_{P(C)} on C.
So each cell "carries" the term of its piece. (Same argument shows: any cell
meeting a piece lies inside it — not needed below.)

**(0b) Boundary of a piece lies on traces.** If x ∈ ∂P ∩ int(B) were off all
hyperplanes, x would lie in an open cell C; C ∩ P ≠ ∅ (every neighborhood of
x meets P, and C is one) forces C ⊆ P by maximality, so x ∈ P — contradiction.
(Used only for orientation; the S1 proof itself does not need this.)

**(0c) Finiteness of W(f).** Any refining arrangement has finitely many cells,
every piece contains at least one cell (P is open, d-dimensional, and the
hyperplane traces have empty interior in P), so f has finitely many pieces and
finitely many distinct terms. Every wall face lies in {t₊ − t₋ = 0} (§2), so
W(f) ≤ (#terms choose 2) < ∞. Theorem 2's query set Q_W therefore exists.

---

## 1. Step (i) re-derivation: ≥ 2 distinct terms among cells with q ∈ cl(C)

Fix a non-affine point q ∈ int(B) (f affine on no neighborhood of q).

**Local fan.** Let δ₁ = min over hyperplanes H_i NOT through q of dist(q, H_i)
> 0 (finitely many, none contains q); let δ₂ = dist(q, ∂B) > 0; U := B(q, ε),
ε < min(δ₁, δ₂). Only hyperplanes through q meet U, and U ⊆ int(B). For a cell
C with q ∈ cl(C): C ∩ U is nonempty open convex, avoids all hyperplanes, so it
sits inside a single cone K of the fan F_q := arrangement of the hyperplanes
through q. Conversely each fan cone K ∩ U is open connected, meets no
hyperplane at all, lies in int(B), hence lies in a single cell C′, and then
C′ ∩ U = K ∩ U. This gives a bijection

  {cells C : q ∈ cl(C)} ↔ {cones of F_q},

and ⋃_{q∈cl(C)} (C ∩ U) = U ∖ (traces of through-q hyperplanes): a tiling of
U up to a closed set with empty interior. Cells with q ∉ cl(C) are at positive
distance from q (finitely many closed complements), so they miss U entirely.
If NO hyperplane passes through q there is exactly one such cell and f is
affine on U — so a non-affine q has m_q ≥ 1 and ≥ 2 cones.

**Term count.** Suppose all cells with q ∈ cl(C) carried one term t. Then
f = t on U ∖ traces, a dense subset of the open ball U; f is continuous, so
f = t on all of U (pointwise limit: for x ∈ U pick a sequence of dense-set
points → x; t(x_n) → t(x) = f(x)). Then f is affine on the open neighborhood
U of q — q is an affine point. Contradiction. Hence the cells with q ∈ cl(C)
carry at least two distinct affine terms. **VERIFIED.**

---

## 2. Step (ii) re-derivation: the local adjacency graph is connected

The graph G: vertices = cells with q ∈ cl(C) (≅ fan cones via §1 above);
edges join C⁺, C⁻ when they share a (d−1)-face F with q ∈ cl(F).

**(2a) Every fan face contains q in its closure.** The (d−1)-faces of F_q
inside U are the components of H_i ∖ ⋃_{j≠i}(H_i ∩ H_j) (all these traces pass
through q, so the trace union is invariant under the scaling x ↦ q + λ(x−q),
λ > 0). Hence each face K is itself a cone: if x ∈ K then the whole ray
q + λ(x−q), λ > 0, stays in K, so q = lim_{λ→0⁺} belongs to cl(K). Lifting to
the full arrangement: the (d−1)-face F of A(Q_f) containing rel-int(K)-points
near q satisfies F ⊇ K ∩ U′ (no other hyperplane meets a smaller ball U′), so
q ∈ cl(F). Consequently every adjacency realized inside the fan is an edge of
G — the "q ∈ cl(F)" clause never discards a fan adjacency. This is exactly
what rules out the adversarial case of cells connectable only through faces
avoiding q: at a fan, such faces do not exist.

**(2b) Connectivity.** Classical gallery-connectivity of arrangement chambers;
direct proof, no appeal to CW theory needed. Take any two fan cones K₁, K₂ and
interior points x₁ ∈ K₁ ∩ U, x₂ ∈ K₂ ∩ U. Perturb (x₁, x₂) within the open
cone interiors so that the open segment (x₁, x₂) ⊆ U meets ⋃H_i only at
finitely many points, each lying on exactly ONE hyperplane H_i and off all
the others, with transversal crossing (the bad endpoint-pairs — segment
through q, or through an intersection of ≥ 2 hyperplanes, or non-transversal —
form finitely many closed conditions with empty interior, so a good pair
exists arbitrarily close to any given one). At each crossing point p, a small
neighborhood of p is cut by H_i alone, so the two cones on either side share
the (d−1)-face whose relative interior contains p — an edge of G by (2a).
The cones traversed by the segment form a G-walk from K₁ to K₂. So G is
connected. (d = 2: intersect with a small circle: the lines through q cut it
in finitely many points, the arcs between consecutive points are the cones,
and the cyclic order gives the same conclusion — a cycle, hence connected.
Sphere picture for d ≥ 3: the great (d−2)-spheres decompose S^{d−1}; the
argument above is the rigorous version of the note's "face-connected" claim.)
For d = 1 the whole fan discussion degenerates and the note's separate
1-dimensional remark is correct. **VERIFIED.**

---

## 3. Step (iii) re-derivation: the walk produces a wall face through q

By (i) pick cells C₁, C₂ with q in both closures and terms t₁ ≠ t₂. By (ii)
there is a G-path C₁ = D₀, D₁, …, D_k = C₂. If every edge joined equal-term
cells, then all D_i would carry t₁ — contradiction. So some edge joins C⁺, C⁻
with t⁺ ≠ t⁻, sharing a (d−1)-face F with q ∈ cl(F).

Now: C⁺ ⊆ P⁺, C⁻ ⊆ P⁻ (pieces, by (0a)), and t_{P⁺} = t⁺ ≠ t⁻ = t_{P⁻}, so
P⁺, P⁻ are DISTINCT pieces with distinct terms. And
F ⊆ cl(C⁺) ∩ cl(C⁻) ⊆ cl(P⁺) ∩ cl(P⁻), with F (d−1)-dimensional. So F is a
(d−1)-face shared by the closures of two different-term pieces: a wall face
per §2. (If one insists wall faces live in int(B): F ∩ U ≠ ∅ since q ∈ cl(F),
it is still (d−1)-dimensional and relatively open, still contained in
cl(P⁺) ∩ cl(P⁻), and q ∈ cl(F ∩ U) — cosmetic only.) Finally cl(F) is
contained in the carrier hyperplane H(F) of F, and q ∈ cl(F) ⊆ H(F), a wall
hyperplane. ∎ **VERIFIED.**

(Cross-check of §2's remark "every wall face lies in {t₊ − t₋ = 0}" for this
F: any x ∈ F lies in ∂P⁺ ∩ ∂P⁻ — x cannot be interior to P⁺ since every ball
around x meets C⁻ ⊄ P⁺, and likewise for P⁻ — so continuity of f and of the
two affine terms gives t₊(x) = f(x) = t₋(x) on F; t₊ − t₋ is a nonzero affine
function vanishing on the relatively open (d−1)-set F, so its zero set, a
hyperplane, contains F's carrier, hence equals it. Consistent.)

---

## 4. Theorem 2's use of S1 — re-derived

A cell C of A(Q_W) (arrangement of exactly the wall hyperplanes) is an open
convex subset of int(B) avoiding every H_j. If some q ∈ C were non-affine,
S1 (applicable: q ∈ int(B)) would put q on a wall hyperplane — but C avoids
all of them. So every point of C is affine, i.e., f is locally affine at
every point of the open convex set C. Lemma S2 (segment gluing — re-checked:
the set of parameters up to which f∘[p,r] agrees with the germ at p is
nonempty, open, and closed in [0,1] by local affinity plus continuity) then
gives f affine on C. This is precisely the §1 refinement property. Together
with Theorem 1 (lower bound, audited in E22a) this yields
W(f) = min{|Q|_H : Q refines f}, with the minimum attained by Q_W; both W(f)
< ∞ (§0c) and the existence of at least one refining Q (PWAff-ness) are
available, so the displayed min is well-formed. The use is clean: S1 is
applied only at points of int(B), exactly where it is proved. **VERIFIED.**

---

## 5. Adversarial cases

**(A) q a vertex where 4+ cells meet.** E.g., f = |x₁| on ℝ², q = 0,
refinement {x₁ = 0, x₂ = 0, x₁ + x₂ = 0}: six cones, two terms (x₁, −x₁).
G is the 6-cycle (circle arcs); walking from an x₁-cell to a −x₁-cell crosses
a face lying in {x₁ = 0} — a genuine wall face with 0 ∈ cl(F). Opposite
quadrants (which touch only AT q) are connected through their neighbors; no
face of the fan avoids q (§2a). Handled.

**(B) q on a refining hyperplane that is NOT a wall hyperplane — possible?**
Possible, and harmless. A refining arrangement is arbitrary: for
f = max(x₁, 0) on ℝ², the set {x₂ = 0} refines f without being a wall
hyperplane. Two sub-cases: (B1) such a hyperplane does not pass through q —
it is invisible in a small ball around q (positive distance, §1) and plays no
role; (B2) it passes through q — it only subdivides cones, creating extra
same-term edges in G; the walk's conclusion is unchanged because the edge it
crosses is certified by DIFFERENT CELL TERMS, and a different-term edge
always yields a genuine wall face (different cell terms ⇒ different piece
terms ⇒ wall face per §2), regardless of which refining hyperplane carries
the shared face. In particular S1 shows the pathological hope — a non-affine
point lying only on non-wall refining hyperplanes — is impossible, which is
exactly the lemma.

**(C) Refining hyperplanes not through q.** Locally irrelevant (positive
distance from q; they and all cells they bound miss a small ball). They affect
neither the tiling in (i) nor the graph in (ii). Only the finitely many
hyperplanes through q matter, and finiteness is what makes "positive distance"
strict.

**(D) Different-term cells with q in both closures, never connected through
faces whose closures contain q.** Impossible, and for a structural reason, not
just a proof-technical one: all fan faces are scaling-invariant cones, so
every shared (d−1)-face of the local picture automatically has q in its
closure (§2a), and the fan's chamber graph is connected (§2b). I attempted
constructions (opposite-cone-only contact; cone contact along a single ray;
extra hyperplanes through q subdividing the fan into same-term slivers that
would force the walk "around" q): all fail — same-term slivers only lengthen
the walk, and every step stays on faces containing q. No counterexample
exists; the case is closed.

---

## 6. Precision notes (no effect on correctness)

1. **(ii)'s justification is compressed.** "Full-dimensional spherical cells
   are face-connected, the decomposition being a finite regular CW complex of
   the connected sphere" invokes a true standard fact, but as phrased it is
   not self-evident (a naive reading — "connected space ⇒ connected dual
   graph" — is not a theorem of CW complexes in general). The arrangement
   case is classical (gallery-connectivity), and the generic-segment proof in
   §2b above closes it in four lines. Suggested wording fix only.
2. **(i)'s "exactly the cells of the restricted arrangement" silently uses
   finiteness** (positive distance to non-through-q hyperplanes and to cells
   not containing q in their closure). True as stated for finite arrangements;
   worth one clause.
3. **(iii)'s wall face and int(B).** Pieces are defined in int(B); if the
   reader takes "face shared by the closures" to mean a face within int(B),
   replace F by F ∩ int(B) (still (d−1)-dimensional, q still in its closure).
   Cosmetic.
4. **W(f) < ∞ is used implicitly** by Theorem 2 (Q_W must be a finite set).
   It holds: finitely many pieces ⇒ finitely many terms, and every wall
   hyperplane is {t_i − t_j = 0} for a pair of distinct terms.

None of these alters any claim, proof step, or conclusion.

---

## 7. Verdicts

- Lemma S1, step (i) (≥ 2 local terms): **VERIFIED** (re-derived; density +
  continuity argument is airtight).
- Lemma S1, step (ii) (connectivity of the local adjacency graph):
  **VERIFIED** (re-derived via generic-segment gallery walk; the note's
  sphere phrasing is a compressed but correct appeal).
- Lemma S1, step (iii) (walk ⇒ wall face through q): **VERIFIED**
  (re-derived; different cell terms force different piece terms; F lies in
  both piece closures; q ∈ cl(F) ⊆ carrier hyperplane).
- Theorem 2's use of S1 (with S2): **VERIFIED** (cells of A(Q_W) are open
  convex subsets of int(B) avoiding all wall hyperplanes; S1 excludes
  non-affine points there; S2 glues; min is well-formed).
- Adversarial cases (A)–(D): all constructed and ruled out as above; no FLAW,
  no PARTIAL.

A clean outcome: the fan-walk is correct, and Theorem 2 stands on it exactly
as claimed. The four precision notes are wording-level.

VERDICT SUMMARY: VERIFIED
