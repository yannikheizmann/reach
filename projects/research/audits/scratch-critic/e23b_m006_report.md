# E23b — Independent adversarial audit: M006 §9.2, the NO-3-LEAF-TREE
# argument for f = max(0, x₂, x₃)

Auditor: independent critic subagent (E23b). Date: 2026-11-18.
Target: `math/notes/M006-query-hyperplane-complexity.md` §9.2 (note
lines 427–451), the straddle example and the no-3-leaf-exists
argument; cross-checked against `math/m006_straddle_check.py/.txt`.
Method: full re-derivation from first principles + exhaustive machine
search (`audits/scratch-critic/e23b_m006_check.py`, output
`e23b_m006_check_output.txt`; floats exact on dyadic grids,
cross-validated against `Fraction`).

## VERDICT

**VERIFIED — the NO-3-LEAF-TREE argument and its conclusion are
correct (0 FLAW).** Every step of the note's compressed argument
survives adversarial re-derivation, the conclusion holds for EVERY
box on which the example has the claimed 3 pieces (not just nice
boxes), and an exhaustive search over 4,541,400 candidate 3-leaf
trees found zero exact ones. Three precision notes (wording-level,
no mathematical gap), one scope QUESTION (DAGs), and one cosmetic
nit are listed below; none affects the audited claim.

---

## 1. First-principles re-derivation (the load-bearing evidence)

Throughout: B = [a₂,b₂]×[a₃,b₃], f = max(0, x₂, x₃),
P₀ = {x₂<0, x₃<0}, P₂ = {x₂>0, x₂>x₃}, P₃ = {x₃>0, x₃>x₂}
(intersected with int(B)); terms 0, x₂, x₃ are pairwise distinct, so
piece ↔ term is a bijection and {f=tᵢ}∩int(B) = cl(Pᵢ)∩int(B).

**(0) Box independence precondition.** int(B) meeting all three
pieces forces a₂<0<b₂ and a₃<0<b₃, i.e. **0 ∈ int(B)** — and then
all three wall faces are (d−1)-dimensional in int(B) (W=3) and all
6 sectors of the 3 concurrent wall lines are sampled (6 patterns).
So the example's own data (3 pieces, W=3, 6 patterns) pins down the
only regime in which the claim needs to hold. [Machine P8; hand.]

**(1) Tree shape.** A binary tree with 3 leaves has exactly 2
internal nodes: the root and one child. Hence exactly one leaf sits
on an unsplit root branch, and its region is a **single halfspace ∩
int(B)** (the unsplit branch queries nothing else; a tie-to-this-leaf
convention only enlarges it to the closed side {±ℓ₁ ≥ 0}). ✓ (note:
"exactly one branch is unsplit, so one leaf region is a single
root-halfspace region")

**(2) Service & pigeonhole.** Every piece is *served*: a point of
Pᵢ off all query hyperplanes follows strict signs, reaches some
leaf L with x ∈ int(R_L), so int(R_L)∩Pᵢ is open nonempty and
g_L = tᵢ (f = g_L on R_L by exactness — immediate, no continuity
needed, since the tree's output at x is g_L(x) = f(x)). A single
leaf serves at most one piece (g_L is one affine function; two served
pieces would force t_P = t_P' = g_L, impossible here since terms are
distinct). 3 pieces × ≥1 leaf each, 3 leaves total ⇒ **bijection**
leaf ↔ piece; every off-hyperplane point of Pᵢ reaches its leaf Lᵢ,
and R_{Lᵢ} ⊆ {f = tᵢ}. Empty/degenerate leaf regions only make the
pigeonhole stricter. This is the note's parenthetical "(a piece split
across two leaves would force one leaf to span two pieces,
contradicting 2b)" — correct. ✓

**(3) The sandwich.** Let the unsplit leaf L₁ (query ℓ₁, region
{ℓ₁>0}∩int(B) up to ties) serve Pᵢ. Then:

- (A) Pᵢ ⊆ {ℓ₁ ≥ 0}. For any convention: a point of Pᵢ with ℓ₁<0
  and ℓ₂≠0 reaches a split leaf whose region then openly meets two
  pieces — 2b violation; Pᵢ∩{ℓ₁<0} is open so it would contain such
  points if nonempty; hence empty. (Points of Pᵢ on {ℓ₁=0} may be
  tie-routed to L₁ harmlessly; routing them to a split leaf would
  already break exactness because terms differ at *every* point of
  Pᵢ, e.g. f = 0 ≠ x₂ < 0 on P₀.)
- (B) {ℓ₁>0}∩int(B) ⊆ {f = tᵢ} = cl(Pᵢ); the left side is open in
  ℝ², so in fact **{ℓ₁>0}∩int(B) ⊆ int(cl(Pᵢ)) = Pᵢ**.

Combined with (A): {ℓ₁>0}∩int(B) = Pᵢ ∖ {ℓ₁=0}. This is the precise
content of the note's informal "the leaf regions would have to be
the three pieces exactly".

**(4) Impossibility — algebraic (box-independent).** Write
ℓ = αx₂+βx₃+γ.

- *Piece P₀:* (B) forces ℓ ≤ 0 on all of int(B)∖P₀, in particular
  on (0,b₂)×(a₃,b₃) and (a₂,b₂)×(0,b₃); (A) forces ℓ ≥ 0 on
  (a₂,0)×(a₃,0). Fixing x₃∈(a₃,0): ℓ(·,x₃) ≥0 left of x₂=0, ≤0
  right ⇒ ℓ(0,x₃)=0 on an interval ⇒ β=γ=0. Fixing x₂∈(a₂,0)
  symmetrically ⇒ α=γ=0. So ℓ ≡ 0 — not a nonzero query.
  Contradiction.
- *Piece P₂:* (A) on (0,b₂)×(a₃,0) ⊆ P₂ and (B) on
  (a₂,0)×(a₃,b₃) (∈ int(B)∖P₂) give ℓ(0,x₃)=0 ∀x₃∈(a₃,0) ⇒ β=γ=0,
  so ℓ = αx₂. (A) ⇒ α ≥ 0. If α>0, any (x₂,x₃) with 0<x₂<x₃<b₃
  (exists: b₃>0) has ℓ>0 but x₃>x₂ ⇒ outside cl(P₂) — (B)
  violated. So α=0, ℓ ≡ 0. Contradiction.
- *Piece P₃:* symmetric (swap x₂ ↔ x₃). Contradiction.

So the unsplit leaf can serve **no** piece, for **every** box with
0 ∈ int(B). No 3-leaf adaptive exact tree exists. ∎

**(4′) Impossibility — geometric (same conclusion, closer to the
note's phrasing).** By the sandwich, a halfplane region must equal
Pᵢ minus a line. But each wedge Pᵢ∩int(B) has an **interior
corner** at the origin (two non-collinear boundary rays inside
int(B) — true precisely because 0 ∈ int(B)), while the boundary
inside int(B) of a halfplane∩int(B) is a single line segment (or
absent). No equality is possible. This validates the note's
compressed step "none of P₀, P₂, P₃ is a single halfspace" on every
valid box — with the one unstated ingredient being 0 ∈ int(B)
(step (0)).

**(5) The 4-leaf tree; minimum = 4.** The exhibited tree
(root: x₂ ≥ 0? yes: x₂ ≥ x₃? → x₂ | x₃; no: x₃ ≥ 0? → x₃ | 0) is
exact on ALL of ℝ² by four trivial case checks (x₂≥0≥… etc.),
hence on every box; it uses exactly the 3 wall hyperplanes
({x₂=0}, {x₃=0}, {x₂=x₃}) = W (optimal by Theorem 1); its leaf
interiors each lie in one piece (P₃ is split across two
same-output leaves — allowed). Together with (4): **the minimal
adaptive TREE has exactly 4 leaves**, strictly between #pieces = 3
and the oblivious count 6. ✓ (Machine P4: exact at all 289+609
closed-grid points including every tie point, both boxes.)

**Adversarial construction attempts (all fail, as predicted):**
root ∈ {x₂, x₃, x₂−x₃, x₂+x₃, …} with every assignment of the
unsplit leaf to a piece; the sliver trick (ℓ₁ = x₂+x₃: the
halfplane {x₂+x₃ ≥ 0} misses P₀ entirely! but still meets P₂ and P₃
— two terms, so no single leaf fits); tie exploitation (closed
halfspace regions only add wall segments, never a second bounding
ray); degenerate trees (ℓ₂ ∥ ℓ₁ or constant queries reduce to ≤2
effective leaves — pigeonhole kills them); thin/asymmetric boxes
(0 ∈ int(B) is forced, so the interior corner never disappears).

## 2. Machine corroboration (audits/scratch-critic/e23b_m006_check.py)

All arithmetic exact (dyadic grids × integer coefficients;
Fraction-cross-validated, P1/P1b). Both a symmetric box [−1,1]² and
an asymmetric box [−2,0.5]×[−0.5,3], all 6 sectors sampled 6/6.

- **P2 (headline):** exhaustive search over 3-leaf trees — queries =
  all 145 primitive integer triples in [−3,3]³, both root sides,
  both split sides, all 27 labelings from {0,x₂,x₃} (justified: a
  leaf with nonempty-interior region must carry one of the three
  terms), **best-case tie handling** (a tree exact under ANY fixed
  tie convention passes; stronger than any single convention).
  **2,270,700 trees per box × 2 boxes: 0 exact.** Survivors would be
  Fraction-re-verified on a 64×-finer probe grid — none arose.
- **P3:** the sandwich (A)+(B) (and its open variant (A)+(B′))
  tested over ALL 342 nonzero coefficient triples in [−3,3]³, both
  signs, all 3 pieces, both boxes (+dense probe): **0 passes**.
- **P4:** 4-leaf tree exact at every closed-grid point of both
  boxes (incl. ties); leaf→piece map {'0':'0','x2':'x2','x3':'x3'}.
- **P5:** the merged 3-leaf DAG (below) exact everywhere — scope.
- **P6:** 6 realized strict-sign patterns on both boxes; per-piece
  pattern sets exactly match the note ('0': (0,0,0),(0,0,1);
  'x2': (1,0,1),(1,1,1); 'x3': (1,1,0),(0,1,0)) — the three
  straddles as described.
- **P7:** σ(x₂)+σ(x₃−σ(x₂)) = f on the whole grid (the note's
  identity is correct).

**Methodological note (checker artifact caught and fixed):** the
first run used a 1/4-step grid on the asymmetric box, which never
samples {0 < x₃ < x₂}; it produced 56 spurious "exact trees" and 18
spurious "sandwich passes" — every one dies at unsampled in-box
points such as (0.4, 0.3) (e.g. tree "x₃≥0 → x₃; else x₂ sign →
0/x₂" gives 0.3 ≠ f = 0.4 there). After re-stepping the grid to
1/8 (all sectors sampled), zero survivors and zero passes. Lesson
recorded: grid evidence alone is weak in BOTH directions; the
analytic proof in §1 is the decisive evidence, the search is
corroboration. The box1 result (0 exact trees) was unaffected.

## 3. Precision notes on the note's wording (none fatal)

(a) *"with three leaves and three pieces the leaf regions would have
to be the three pieces exactly"* — the operative statement is the
sandwich R_{Lᵢ} ⊇ Pᵢ∖(query hyperplanes), int(R_{Lᵢ}) ⊆ Pᵢ. "Exactly"
is informal; the subsequent inference is valid under the sandwich.
The silently used ingredient is "every piece is served" (one line:
off-hyperplane points + 2b). Worth making explicit in a polished
version.

(b) *"none of P₀, P₂, P₃ is a single halfspace"* — this needs 0 ∈
int(B) (each wedge's corner is an INTERIOR corner of the box);
that is entailed by the example's own 3-pieces/W=3/6-patterns data
but is worth one clause. On boxes not containing 0 the example
degenerates and the claim is moot, so no gap results.

(c) *Tie conventions* are not discussed in the note's argument;
they are harmless: (A) holds for every convention, and exactness
itself forces tie points of Pᵢ on {ℓ₁=0} to route to L₁ (terms
differ at every point of Pᵢ). The closed-region reading {ℓ₁≥0}
only strengthens (B).

## 4. QUESTION (scope, not a flaw of the audited sentence)

**§7.4's "Minimal ADAPTIVE leaf count … the minimum is exactly 4"
is true for TREES but false if §1(a)'s decision DAGs are counted.**
Explicit counterexample structure: merge the two x₃-labeled leaves
of the 4-leaf tree into one node — root (x₂ ≥ 0?) → internal
(x₂−x₃ ≥ 0?) → {x₂ | x₃}, and internal (x₃ ≥ 0?) → {x₃ | 0}, with
both internal nodes pointing to the SAME x₃ leaf. This is a
legitimate §1(a) decision DAG, is exact everywhere (identical
output to the tree; machine-verified P5), and has **3 leaves**
(= #distinct terms — Prop 2a is tight for DAGs) using 3 = W
hyperplanes. Its x₃-leaf region
{x₂≥0, x₃>x₂} ∪ {x₂<0, x₃≥0} is non-convex, so Prop 2b (convex leaf
regions) correctly does not apply — the theory is consistent. But
any reader taking "adaptive" in §1(a)'s full sense would conclude
the minimum is 3, not 4. §9.2 itself says "minimal adaptive TREE"
(correct); §7.4 should match that wording (or record the DAG value
3 as a separate datum — it actually sharpens the story:
#terms=3 ≤ min DAG=3 < min tree=4 < oblivious=6). Likewise §9.2's
"adaptivity … never below #pieces (Prop 2b)" is a convex-leaf
(tree/oblivious) statement — fine as cited, but "adaptive" alone
could be over-read.

## 5. Cosmetic nit (no mathematical content)

`math/m006_straddle_check.py` line 3 (docstring) states the identity
as "sigma(x2)+sigma(x3)-sigma(x2+x3)", which is FALSE (e.g. at
(1,1): 0 ≠ 1; mismatches at 136/289 grid points). The code
implements, and the note §9.2 states, the correct identity
σ(x₂)+σ(x₃−σ(x₂)); all script checks test the correct expression
(the .txt PASS output is unaffected). Docstring typo only.

## 6. Itemized verdicts

| # | Item | Verdict |
|---|------|---------|
| 1 | 3-leaf binary trees have exactly one unsplit (single-halfspace) leaf region | VERIFIED |
| 2 | Leaf↔piece bijection / pigeonhole (every piece served; no leaf spans two pieces) | VERIFIED |
| 3 | Sandwich (A)+(B) forced on the unsplit leaf | VERIFIED |
| 4 | No affine ℓ satisfies the sandwich for ANY piece, ANY valid box (ℓ≡0 contradiction + interior-corner argument) | VERIFIED |
| 5 | **No 3-leaf adaptive exact tree exists; minimal adaptive tree = exactly 4 leaves** | **VERIFIED** |
| 6 | 4-leaf tree exact everywhere (incl. ties), 3 = W hyperplanes, leaf interiors in one piece | VERIFIED |
| 7 | 3 pieces / W = 3 / 6 patterns / the three straddles / 3 < 4 < 6 | VERIFIED |
| 8 | §7.4 "the minimum is exactly 4" read over ALL §1(a) structures (DAGs incl.) | QUESTION (tree min is 4; DAG min is 3 — explicit 3-leaf DAG given) |
| 9 | m006_straddle_check.py docstring identity | NIT (typo; false as written, code/note correct) |

Evidence: first-principles proof §1 above; machine corroboration
§2 (script + output archived under audits/scratch-critic/);
adversarial constructions §1(5) all fail; the note's §9.2 text
lines 437–451 audited sentence by sentence.

**Bottom line: the no-3-leaf-exists argument is correct as stated
(at note-level rigor, with precision notes (a)–(c) available for a
polished write-up), the conclusion is box-independent, and the
minimum adaptive TREE leaf count for f = max(0, x₂, x₃) is exactly
4.**
