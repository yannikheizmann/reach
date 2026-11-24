# M007 probe 35 — DESIGN DRAFT (the general vertex-reduction
# unit, (λ34) — GAP B piece 1: the (λ14) Part B rigor gaps
# (i) + (ii), the riding-2-face stratum)

Status: DESIGN (passes 1–2 complete on every load-bearing
law; registration after the second hand; NO machine run
before registration). Date: 2026-11-19.

## 0. The question and the answer

(λ15) Part B(ii): the (β) configuration at the d = 3 root =
GAP B, with the riding-2-face exclusion listed as "the
general vertex-reduction OPEN" (the (λ14) Part B draft
architecture, four named rigor gaps). GAP A (the k = 2
firing lemma) is COMPLETE ((λ24)–(λ33)); the d = 3
completeness (matrix case) now needs GAP B + the case-free
levels. This unit takes GAP B's riding-2-face piece and
PROVES the architecture's two clean halves:

**(A) VR-1, THE LP CANDIDATE REDUCTION (PROVED, gap (i)):
s(t) = max over the FINITE explicit candidate set C(t) =
Vert(M′_t) ∪ Bal(t)** — the (p,v)-polytope LP: the max of a
linear functional over K_t = {(p,v) : p ∈ M′_t, σ_aA_t(p)
≥ v, σ_bB_t(p) ≥ v} is attained at a vertex; the
active-count arithmetic (≥ 2 active region planes; 3 ⟹ a
region vertex, 2 + both value planes ⟹ a balance point on
a region edge) gives the two candidate types; both
inclusions give equality. Dimension-free in shape (at
general d the balance candidates live on the region's
(4−d)-faces... at d = 3: the edges).

**(B) THE FAT-CASE (β)-EXCLUSION THEOREM (PROVED, gap
(ii), the headline).** In the riding-2-face configuration
(s(0) = 0, dim L = 2 ⟹ (λ13)(a4): plane_A = the facet
plane; WLOG σ_a = +1, A⁰ = c(x₁−2), c > 0), call L̄'s
B⁰>0 vertex set FAT when it contains ≥ 3 non-collinear
points. THEN: **the clean (β) (s silent, s > 0 arbitrarily
near) is UNREALIZABLE in the fat case.** The dichotomy: (i)
some B⁰>0 vertex p_i has A¹(p_i) ≠ 0 ⟹ the tracked region
vertex (which STAYS ON the fixed facet plane) has value
v_i(t) = t·A¹(p_i) + O(t²) — a FIRST-ORDER REACH (the
(λ9)(iv) law as a vertex jet); or (ii) all A¹(p_i) = 0 ⟹
(affine interpolation on the facet plane) A¹ ≡ 0 on
{x₁ = 2} ⟹ A¹ = α′(x₁−2) ⟹ A_t = (x₁−2)(c+tα′) ≤ 0 on
the box (c+tα′ > 0 for small t) ⟹ **s(t) ≤ 0 near θ₀** —
the positivity dies: the quiet collapse (s ≡ 0) or the
death (s < 0), never the silent-positive (β). ∎ The proof
chain: AQ-1 (the vertex identities: silence s = O(t²)
forces A¹(p_i) = 0 at every B⁰>0 L̄-vertex — the tracked
vertex's min is the A-branch, jet exactly A¹(p_i)) + AQ-2
(the 3-point interpolation) + AQ-3 (the factoring + the
sign law).

**The corroborating specimens**: the frozen F3a/F3b/F3c
root tables RE-DERIVED through the general candidate
machinery (fresh code, no family-specific tent derivations)
— F3a (1, 3/4, 0, 1/4, 1/2) via the corner candidates
(2,1+t,±2) with the min-structure giving the saturation
min(−3t, 1) and the reach jets A¹ = 1, −3; F3b (1, 3/4, 0,
1/16, 1/4) via the cap-corner product (2,1+t,1+t) with
A_t = t²; F3c (0,0,0,0,0) the degenerate (dim-L = 1)
member; PLUS the NEW fat stratum, never machine-realized
before: **D11 (the fat-quiet specimen)** — A = (1+t)(x₁−2),
B = x₃, region box ∩ {x₂+4x₃ ≤ 8+t}: the pentagonal facet
piece with THREE non-collinear B⁰>0 vertices (2,3/2),
(0,2), (−2,2); s ≡ 0 (the AQ chain walked end-to-end: the
identities hold, A¹ ≡ 0 on the facet, A_t ≤ 0, s ≤ 0,
s ≡ 0) — the (β) excluded BY MACHINE; and **D12 (the
delayed-death variant)** — A = (1+t)(x₁−2), B = x₃−5t, the
same region: s ≡ 0 near θ₀ (the same chain) with the death
at the finite threshold t* = 2/k = 2/5 (the B-retreat
crossing the polygon top BETWEEN the grid points: the
table (0, 0, 0, 0, −1/2) with s(1/2) = −1/2 attained at
(2, x₂, 2), x₂ ≤ 1/2).

Scope (honest): the THIN case (≤ 2 B⁰>0 vertices — the
F3a/F3b shape) is NOT excluded this unit: the crossing-zone
jet laws (the balance candidates on the region edges
crossing ℓ = {B⁰ = 0} ∩ facet) are DERIVED (draft level,
corroborated on F3a/F3b) but the general thin exclusion
(the crossing jets + the retreat matching forcing the
collapse-or-fire) stays OPEN — the next unit. The
child-firing half of gap (ii) (quiet root ⟹ the walk fires
at depth ≤ 2) is NOT re-proved: cited to the COMPLETED GAP
A machinery + the P3/C3/F3c specimen pattern. The
multi-cap wrinkle (gap (iii)) and the k ≥ 2 interplay (gap
(iv)) untouched. The multi-parameter assembly untouched.

## 1. Setup and conventions

Box [−2,2]³ FIXED (the matrix class: the box never moves;
the rows r_j(t) θ-affine, finitely many). M′_t = box ∩
{r_j(t) ≥ 0}. The clean pair (A_t, B_t) θ-affine
(A_t = A⁰ + tA¹, both affine in x), non-proportional at
θ₀. s(t) = max over M′_t of min(σ_aA_t, σ_bB_t). TS =
(−1/2, −1/4, 0, 1/4, 1/2), exact Fractions.

THE RIDING-2-FACE CONFIGURATION: s(0) = 0, L := argmax over
M′₀ of min(σ_aA⁰, σ_bB⁰) has dim 2 ⟹ (λ13)(a4): the active
wall's zero plane = plane_A. WLOG the wall = the right
facet {x₁ = 2} and σ_a = +1 with A⁰ = c(x₁−2), c > 0 (the
probe-17 convention: A ≥ 0 forces x₁ ≥ 2 on the box, so
A⁰ ≤ 0 with equality exactly on the facet). L = the facet
∩ M′₀ ∩ {σ_bB⁰ ≥ 0} — a 2-dim convex polygon piece L̄ with
nonempty relative interior. ℓ := {σ_bB⁰ = 0} ∩ {x₁ = 2}
(the B-crossing line on the facet; a line, since B⁰ ∝ A⁰
is excluded by non-proportionality). Note (F3c's lesson):
dim L = 2 FAILS when the caps pinch L to a strip — the
degenerate members (F3c: L the segment {x₁=2, x₃=1} × x₂)
belong to the dim-L ≤ 1 analysis and appear here only as
the candidate machinery's degenerate corroboration.

## 2. VR-1 — the LP candidate reduction (PROVED)

K_t := {(p, v) ∈ R³×R : p ∈ M′_t, σ_aA_t(p) ≥ v, σ_bB_t(p)
≥ v} — a polytope (M′_t bounded). s(t) = max v over K_t
(≠ ∅ whenever M′_t ≠ ∅: take v very negative). The max of a
linear functional over a nonempty compact polytope is
attained at a VERTEX (p*, v*). At an optimal vertex:
(a) v* = min(σ_aA_t, σ_bB_t)(p*) — else v* < min allows
v*+ε, contradiction. (b) ≥ 2 region planes are active at
p*: the vertex needs 4 independent active constraints in
R⁴; the value planes contribute ≤ 2; ≤ 1 region plane
gives ≤ 3 < 4. (c) If ONE value plane is active: ≥ 3
independent active region planes ⟹ p* ∈ Vert(M′_t). If
BOTH are active: σ_aA_t(p*) = σ_bB_t(p*) (the balance)
and ≥ 2 active region planes: p* lies on the balance plane
∧ a region edge (or vertex). So p* ∈ C(t) := Vert(M′_t) ∪
Bal(t), Bal(t) := {p ∈ M′_t : ≥ 2 active region planes ∧
σ_aA_t(p) = σ_bB_t(p)} — a FINITE set (vertices: finitely
many 3-plane intersections; balance points: finitely many
edge-balance intersections; if the balance plane contains
an edge, the edge's endpoints carry the max). (d)
s(t) = v* = min(...)(p*) ≤ max over C(t) of min(...) ≤ s(t)
(every candidate lies in M′_t). ∎

## 3. VR-2 — the θ₀ census and the film lemma (PROVED)

In the riding configuration every candidate with value ≥ 0
lies ON the facet: min ≥ 0 ⟹ A⁰ = c(x₁−2) ≥ 0 ∧ x₁ ≤ 2 ⟹
x₁ = 2. The value-0 candidates at θ₀: exactly the region
vertices of L̄ (the polygon piece's corners) and the balance
points on the region edges crossing ℓ. FILM LEMMA: every
candidate with value ≥ −δ lies within the band x₁ ≥
2 − (δ + |t|·max|A¹|)/c (from A_t ≥ −δ). So for small t
the near-optimal candidates stay O(t + δ)-close to the
facet and project to the O(t)-neighborhood of L̄ — the
(λ14) "the sliver's vertices project to the face-piece
polygon's vertices/edges" made exact.

## 4. AQ — the silence-forcing identities (PROVED)

**AQ-1 (the vertex identities).** Let p_i(0) ∈ Vert(L̄)
with B⁰(p_i(0)) > 0. The tracked region vertex: p_i(0) =
facet ∩ P₂ ∩ P₃ (P₂, P₃ region planes, at least one moving;
the FACET IS FIXED) — the tracked intersection p_i(t)
STAYS ON the facet (x₁ = 2) and moves only in q = (x₂, x₃),
with q_i(t) = q_i(0) + O(t). Its candidate value: the
A-branch A_t(p_i(t)) = A⁰(2, q_i(t)) + tA¹(2, q_i(t)) =
0 + t(A¹(p_i(0)) + O(t)) = t·A¹(p_i(0)) + O(t²); the
B-branch B_t(p_i(t)) = B⁰(p_i(0)) + O(t) > 0 stays O(1) —
so the min is the A-branch and v_i(t) = t·A¹(p_i(0)) +
O(t²). If s(t) = O(t²) (no first-order departure, either
side) then t·A¹(p_i(0)) ≤ O(t²) for t > 0 and ≥ −O(t²) for
t < 0 (s(t) ≥ v_i(t), candidates ≤ the max) ⟹ A¹(p_i(0))
= 0. ∎

**AQ-2 (the fat interpolation).** A¹|_{x₁=2} is affine in
q; vanishing at ≥ 3 non-collinear points ⟹ ≡ 0 on the
facet plane. ∎

**AQ-3 (the factoring + the sign law).** An affine A¹
vanishing on {x₁ = 2} factors as A¹ = α′(x₁−2); then A_t
= (x₁−2)(c + tα′), and c + tα′ > 0 for |t| small, so A_t ≤
0 on the box (x₁ ≤ 2) with equality only on the facet ⟹
min(σ_aA_t, σ_bB_t) ≤ A_t ≤ 0 on M′_t ⟹ **s(t) ≤ 0 near
θ₀**. ∎

**THE FAT-CASE (β)-EXCLUSION THEOREM.** In the fat
riding-2-face case: EITHER some B⁰>0 vertex has A¹(p_i) ≠ 0
⟹ s(t) ≥ t·A¹(p_i) + O(t²) departs first-order for one
sign of t (the VERTEX REACH firing), OR AQ-1/2/3 ⟹ s ≤ 0
near. In both branches the clean (β) (silent ∧ positive
arbitrarily near) fails. ∎ [Note the logical shape: the
(β) needs s > 0 arbitrarily near; branch two kills
positivity outright; branch one is a first-order departure
(not silent).]

## 5. The specimens (all twice-hand)

**(a) F3a re-derived through C(t)** (A = x₁+tx₃−t−2, B =
x₂−t, region box ∩ {x₂ ≤ 1+t}): L̄ = {x₂ ∈ [0,1]} × {x₃ ∈
[−2,2]} (dim 2); the B⁰>0 vertices (1, ±2) — THIN (2
points); the corner candidates (2, 1+t, ±2): A_t = t(±2−1)
= ±t·... A_t(2,1+t,2) = 2+2t−t−2 = t, B_t = 1 ⟹ min = t;
A_t(2,1+t,−2) = −3t, B_t = 1 ⟹ min(−3t, 1). The ℓ-corner
candidates (2, t, ±2): B_t = 0, A_t = ∓... A_t(2,t,−2) =
−3t·... = −3t?? careful: A_t(2, t, −2) = 2 + t(−2) − t − 2
= −3t; B_t = t−t = 0 ⟹ min = min(−3t, 0) = 0 for t < 0 —
never the max. s⁺ = max(t, ...) = t; s⁻ = min(−3t, 1)
[the saturation AUTOMATIC from the min-structure at the
corner]. Table (1, 3/4, 0, 1/4, 1/2) == the frozen probe-17
table. THE REACH JETS: A¹(2,1,2) = 1, A¹(2,1,−2) = −3 ==
the registered reach coefficients 1 and 3.

**(b) F3b re-derived** (+cap2 {x₃ ≤ 1+t}): the up
candidates: the cap-corner (2, 1+t, 1+t): A_t = 2 + t(1+t)
− t − 2 = t², B_t = 1 ⟹ min = t² (the PRODUCT as a vertex
value); the far corner (2, 1+t, −2): min(−3t, 1); s⁺ =
t², s⁻ = min(−3t, 1). Table (1, 3/4, 0, 1/16, 1/4) ==
frozen.

**(c) F3c (the degenerate member)**: B = x₃−1−t with the
cap2 x₃ ≤ 1+t: L is the SEGMENT (dim 1 — NOT a riding-2-face
θ₀; the honest census face); s ≡ 0 via the opposed pair
(B_t ≤ 0 on M′_t with the sliver {x₃ = 1+t, x₁ ≥ 2−t²}
attaining 0) — the candidate machinery must reproduce the
zero table (0,0,0,0,0) with the sliver candidates.

**(d) D11 (NEW — the fat-quiet specimen)**: A = (1+t)(x₁−2)
(A¹ = x₁−2 ≡ 0 on the facet), B = x₃ (t-free), region box
∩ {x₂+4x₃ ≤ 8+t} (one moving diagonal cap; M′ 3-dim at all
five t). At θ₀: L̄ = the facet ∩ {x₃ ≥ 0} ∩ {x₂+4x₃ ≤ 8} =
the pentagon-cut piece with vertices (x₂,x₃) = (−2,0)?? —
enumerate: the box square [−2,2]² ∩ {x₂+4x₃ ≤ 8} ∩ {x₃ ≥
0}: vertices (−2,0), (2,0), (2,3/2), (0,2), (−2,2) — FIVE;
the B⁰>0 ones (x₃ > 0): (2,3/2), (0,2), (−2,2) — THREE
NON-COLLINEAR ((0,2),(−2,2) on x₃ = 2; (2,3/2) off it) —
FAT ✓. LAWS: s(t) ≡ 0 at all five t [A_t = (1+t)(x₁−2) ≤ 0
on the box (1+t > 0 on TS); min ≤ A_t ≤ 0; = 0 attained at
the facet point (2, 0, 0) ∈ M′_t ∀t (0+0 ≤ 8+t ✓)] — the
QUIET collapse; the AQ chain: the tracked fat vertices
(2,2,3/2+t/4) [facet ∩ x₂=2 ∩ cap(t)], (2,t,2) [facet ∩
x₃=2 ∩ cap(t)], (2,−2,2) [facet ∩ box-x₂ ∩ box-top, FIXED]
— all with candidate value ≡ 0 exactly (A_t = 0 on the
facet, B_t = x₃ ≥ 3/2 > 0); A¹ = x₁−2: A¹(p_i) = 0 at all
three ✓; the 3-point interpolation ⟹ A¹|facet ≡ 0 ✓; the
factoring α′ = 1: A_t = (x₁−2)(1+t) ✓; the sign law ✓; s ≤
0 ✓; s ≡ 0 ✓ — THE (β) EXCLUDED BY MACHINE on the fat
stratum.

**(e) D12 (NEW — the delayed-death variant)**: A =
(1+t)(x₁−2), B = x₃−5t, region as D11. Near θ₀: the same AQ
chain (A¹ ≡ 0 on the facet ⟹ s ≤ 0); the facet ∩ {x₃ ≥ 5t}
∩ M′_t ≠ ∅ for |t| ≤ 2/5 (e.g. x₃ = max(5t, 0)+slack, x₂
low) ⟹ s ≡ 0 on the grid t ≤ 1/4 AND at t = 1/2 the window
EMPTIES (5t = 5/2 > the polygon top x₃ = 2): every facet
point has B_t < 0 and every off-facet point has A_t < 0 ⟹
s(1/2) = the max of min((3/2)(x₁−2), x₃−5/2) = −1/2
[attained at (2, x₂, 2), x₂ ≤ 8+1/2−8 = 1/2; the bound: B ≤
2−5/2 = −1/2 on the box-top, A ≤ 0]. THE DELAYED-DEATH
LAW: the death threshold t* = 2/k = 2/5 — BETWEEN the grid
points 1/4 and 1/2 (the B-retreat crossing the polygon
top: a finite-distance death, NOT a first-order firing —
the near-θ₀ behavior stays the quiet collapse). Table
(0, 0, 0, 0, −1/2).

## 6. The machine faces (the registration plan)

Probe 35 (m007_sidefree_probe35.py), the general candidate
machinery (fresh code: 3-plane Cramer vertices + the
balance-plane edge enumeration + the LP value law), NO
family-specific derivations:

- **P35-1 [the VR-1 equality + the tables]** (~45): the
  candidate-max == a direct polygon-LP max-min (the
  cross-check) at all five t × 5 families [25]; the frozen
  F3a/F3b/F3c table matches [15]; the D11/D12 tables [10].
- **P35-2 [the θ₀ census]** (~25): the riding checks (dim
  L == 2 for F3a/F3b/D11/D12; the F3c degenerate dim 1);
  the L̄ vertex enumerations; the B⁰>0 vertex lists; the
  fat/thin classification (D11: 3 non-collinear — the
  collinearity determinant ≠ 0; F3a/F3b: 2 — thin); the ℓ
  census.
- **P35-3 [the AQ identity chain on D11/D12]** (~30): the
  tracked-vertex laws (p_i(t) on the facet; the values ≡ 0
  exact); A¹(p_i) == 0 at the fat vertices; the 3-point
  interpolation (the affine solve ⟹ A¹|facet ≡ 0); the
  factoring A¹ == α′(x₁−2); the sign law A_t ≤ 0 on the
  box; s ≤ 0; the exclusion verdicts (not-(β) on the fat
  stratum).
- **P35-4 [the firing side]** (~25): F3a: the corner
  candidates with the exact values (t, min(−3t,1), the
  ℓ-corner 0) + the reach-jet identities (the corner jets
  == A¹(2,1,±2) == 1, −3); F3b: the cap-corner product
  (A_t(2,1+t,1+t) == t²); F3c: the sliver census (the
  opposed pair B_t ≤ 0 on M′_t; the attainer set the
  sliver {x₃ = 1+t, x₁ ∈ [2−t², 2]}); the death census for
  D12 (s(1/2) == −1/2, the attainer (2, ·, 2), the
  threshold t* == 2/5).
- **P35-5 [composites + scope]** (~15): the fat-case
  dichotomy statement faces; the thin-case residual note
  (the crossing-zone jets DERIVED at draft level,
  corroborated on F3a/F3b, the general thin exclusion
  OPEN); the child-firing citation (GAP A complete); the
  queue update (the thin-case exclusion next, then the
  dihedral/corner port, the multi-cap wrinkle, the
  multi-parameter assembly).

Count plan: ~140 (the static audit at code-write time
governs).

## 7. The twice-hand record + honest scope

Passes 1–2 agree on every load-bearing item: the VR-1 LP
argument (both passes; the active-count arithmetic checked
twice); the AQ-1 jet derivation (both passes: the
tracked-vertex-on-the-facet law, the A-branch min, the
both-sides forcing); the fat-case chain (both passes: the
interpolation, the factoring, the sign law); the F3a/F3b
corner values (both passes: t, min(−3t,1), t² — matching
the frozen probe-17 tables exactly); the D11/D12 tables
(both passes: ≡ 0 and (0,0,0,0,−1/2) with the threshold
2/5); the F3c degenerate census (the dim-1 honesty note:
F3c is NOT a fat or thin riding case — it is the dim-L = 1
boundary, registered here only as the candidate
machinery's degenerate corroboration).

Scope (honest): (i) the thin-case general exclusion is the
NEXT unit's target (the crossing-zone balance-jet laws:
draft-derived, F3a/F3b-corroborated, NOT proved general
here); (ii) the child-firing (gap (ii)'s second half) is
cited, not re-proved (GAP A complete + the P3/C3/F3c
pattern); (iii) the multi-cap wrinkle (gap (iii)) and the
k ≥ 2 interplay (gap (iv)) untouched; (iv) the
multi-parameter assembly untouched; (v) the (λ13)(a4)
dichotomy and the probe-17 frozen tables are CITED
read-only, never re-registered.


POST-RUN NOTE (2026-11-19). The second hand: the E53 launch
died SILENTLY (the EIGHTH: E45–E47, E49–E53); per the
binding discipline the main-agent fallback
math/e53_check.py IS the second hand — 92/92 ALL PASS
PRE-RUN (run-0's 67 FAIL = TWO CODE BUGS — the box
≤-walls written as the negatives of the ≥-walls; the R⁴
solve passing the full 5-tuples as the coefficient matrix —
preserved verbatim at math/e53_check-run0-FAILED.txt; NOT
design catches, the design tables never reached). The
registered probe m007_sidefree_probe35.py: 123/123 ALL PASS
(run-2; run-1's single FAIL a check-slice bug — va[1:]
wrongly including t = 0, where s(0) = 0 by definition —
preserved verbatim at
math/m007_sidefree_probe35-run1-FAILED.txt; NOT a design
catch; the design-catch tally NINETEEN stands). Every law
in this draft is machine-corroborated: the tables +
VR-1-vs-R⁴ (P35-1), the census (P35-2), the AQ chain
(P35-3), the firing side + the death law (P35-4), the
verdicts (P35-5). The THIN-case residual stays OPEN as
registered (the next unit). Records: M007 addendum 25;
STATE finding 84; CRITIC-PROTOCOL unit 32.
