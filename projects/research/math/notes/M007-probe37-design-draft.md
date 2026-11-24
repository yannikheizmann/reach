# M007 probe 37 — DESIGN DRAFT (the dihedral/corner port, (λ36) —
# THE CONE SLOPE LAW: the dim-free unified root law + THE
# ROW-RIDING DISCOVERY (D15: the (β) REAL at dim L = 2))

Status: DESIGN (passes 1–2 complete on every load-bearing law,
previous window; pass 3 = this draft-write: the zero-branch
strictness confirmation + the D15 discovery, honestly dated
below; registration after the second hand; NO machine run
before registration). Date: 2026-11-19.

## 0. The question and the answer

Addendum 26's queue: the dihedral/corner port (dim L ≤ 1) —
the ONLY riding stratum without a sharp root law. Unlike dim
2, the clean (β) IS realizable there (P3/C3: s = t²), so the
unit's business is the sharp degenerate-stratum law itself.

**THE ANSWER IS BIGGER THAN THE QUESTION: THE CONE SLOPE LAW —
the dim-free unified root law.** The (λ35) slope law, the
P3/C3 dihedral t² products, the F3c matched-cap exact zero,
the D14/D14w clipped-wedge slopes, and ONE NEW STRATUM
discovered at this draft-write (the ROW-RIDING family D15:
the (β) REAL at dim L = 2) are all instances of a single
statement about pushed paths and first-order cones. The law
needs only the matrix class + s(0) = 0 — no dim hypothesis
(dim 0, 1, 2 all covered), no convention hypothesis (riding
and opposed unified), no carrier hypothesis (box wall or
translation row).

**(A) THE CONE SLOPE LAW (PROVED at draft level).** Matrix
class: box [−2,2]³ t-fixed; rows r_j(t) = r_j⁰ + t·r¹_j ≥ 0
(r¹_j constant); clean θ-affine pair (A_t, B_t) = (A⁰ + tA¹,
B⁰ + tB¹), non-proportional at θ₀; s(0) = 0; M′_t ≠ ∅ for all
small |t|. Define:

- **Z₀ := {p ∈ M′₀ : min(σA⁰(p), σB⁰(p)) = 0}** (the root
  candidate set — nonempty, the compact max is attained; at
  every p ∈ Z₀ both σ-entries are ≥ 0 and at least one is 0).
- **The first-order cones** at p ∈ Z₀: C⁺(p) := {v :
  n·v ≥ 0 for every t-fixed box wall tight at p (n the inward
  normal); ∇r⁰_j·v ≥ −r¹_j for every translation row tight
  at p}; C⁻(p) mirrored: n·v ≤ 0; ∇r⁰_j·v ≤ −r¹_j.
- **The branch rates**: rate_X(p, v) := σX¹(p) + ∇σX⁰·v.
- **THE BINDRATE (exact zero-branch form)**:
  bind⁺(p, v) := min over {X ∈ {A,B} : σX⁰(p) = 0} of
  rate_X(p, v); bind⁻(p, v) := max over the zero branches of
  rate_X(p, v). (t < 0 flips the min of the first-order
  terms; at least one branch is zero on Z₀ by definition.)

**THE LAW:** s(t)/t → **S⁺** := sup{bind⁺(p, v) : p ∈ Z₀,
v ∈ C⁺(p)} as t → 0⁺, and s(t)/t → **S⁻** := inf{bind⁻(p, v)
: p ∈ Z₀, v ∈ C⁻(p)} as t → 0⁻. Both finite. The trichotomy
per side is immediate: S > 0 FIRES (slope S), S = 0 QUIET
(s = O(t²), second-order structure — cited machinery), S < 0
DIES at first order.

**(B) THE FORCING IS EXACT (the lower/upper bound).** All
constraints are affine, so for v ∈ C⁺(p) the pushed path
p + tv lies in M′_t EXACTLY — no o(t) adjustment: t-fixed
walls n·(p+tv) = n·p + t·n·v ≥ 0 ✓; tight rows r⁰_j(p+tv) +
t·r¹_j = t(∇r⁰_j·v + r¹_j) ≥ 0 ✓ (slack rows/slack walls
persist slack). Along the path the branch values are
σX_t(p+tv) = σX⁰(p) + t·rate_X(p,v) + O(t²): the zero
branches are t·rate_X + O(t²), the positive branches stay
strictly positive, so min(σA_t, σB_t)(p+tv) = t·bind⁺(p,v) +
O(t²) and **s(t) ≥ t·bind⁺(p,v) + O(t²)** for EVERY (p, v).
MIRRORED down side (t < 0): **s(t)/t ≤ bind⁻(p,v) + O(t)**
for every (p, v) ∈ Z₀ × C⁻ — the forcing gives the UPPER
bound down side.

**(C) THE COMPLETION (the converse, via VR-1).** By the
(λ34) VR-1 (machine-corroborated 25/25, addendum 25 Part B),
s(t) = max over the FINITE candidate set C(t) = region
vertices ∪ balance points. Each candidate is Cramer-analytic
in t: p_i(t) = p_i(0) + t·w_i + O(t²), with p_i(0) ∈ Z₀
(LP continuity: candidate values → s(0) = 0) and **w_i ∈
C±(p_i(0))** (tight constraints persist tight: their first
order is exactly the cone conditions). The candidate's value
divided by t tends to bind±(p_i(0), w_i): at candidates whose
zero-branch set at t=0 is a single branch, directly; at
BOTH-ZERO candidates the surviving min-branch self-selects —
if the min-branch at time t is X then v_i(t) ≤ σỸ_t(p_i(t))
= t·rate_Ỹ + O(t²), so the limit rate is ≤ rate_Ỹ, hence the
limit = the min (up) / max (down) of the pair = the bindrate;
no lumped shortcut is needed or valid. Finite max ⟹
limsup s(t)/t ≤ S⁺ (up) and liminf s(t)/t ≥ S⁻ (down).
With (B): **both limits exist and equal S±. ∎**

**(D) Finiteness.** |s(t) − s(0)| ≤ C|t| (LP value Lipschitz
in affine data). (B) gives S⁺ ≤ C; (C) gives S⁻ ≥ −C. Cone
nonemptiness: M′_t ≠ ∅ for small t > 0 gives VR-1 candidates,
whose (p_i(0), w_i) are points of Z₀ × C⁺ — nonempty;
mirrored down. (If one side's region empties, that side's s
is undefined — outside the class; honest note, no registered
family is affected.)

**(E) THE STRUCTURAL LEMMA (the ε-poke, PROVED).** No
M′₀-tangent direction u at p ∈ Z₀ has both ∇σA⁰·u > 0 ∧
∇σB⁰·u > 0. Proof: p + εu ∈ M′₀ for small ε (tangent cone);
every σX⁰(p + εu) = σX⁰(p) + ε∇σX⁰·u > 0 (zero entries by
the positive gradient, positive entries persist) ⟹ min > 0
on M′₀ ⟹ s(0) > 0 — contradiction. ∎ Corollaries: (i) at a
riding point (σA⁰(p) = 0, σB⁰(p) > 0): ∇σA⁰·u ≤ 0 on the
whole tangent cone — THE CARRIER ONE-SIDEDNESS: the (λ14)
"film below the facet" structure is DERIVED from bare
maximality, not assumed; (ii) the dim-1 segment argument
(§3) is the affine trace of the same poke.

**(F) THE (λ35) REDUCTION (the box-facet special case).** On
the addendum 25 configuration (A⁰ = c(x₁−2), c > 0, the
carrier plane = the t-fixed box facet x₁ = 2): at piece
points the only tight t-fixed wall is the facet, so
C⁺(p) ∋ v with v₁ = 0, giving bind⁺ = A¹(p) (the B-branch
positive); conversely every cone direction has v₁ ≤ 0, so
∇A⁰·v = c·v₁ ≤ 0 and bind⁺ ≤ A¹(p) ≤ the closure sup = the
open-piece sup (the (λ35) convexity closure fact — CITED,
load-bearing for this reduction only, not for the general
law). Hence S± = the (λ35) sup/inf of A¹ on the piece: the
whole (λ35) unit is the box-facet instance. NO dim
hypothesis survives into the general proof.

**(G) THE DISCOVERY — THE ROW-RIDING STRATUM, D15 (the (β)
REAL at dim L = 2).** See §4. The (λ13)(a4) coincidence
permits the carrier wall to be ANY active region wall —
including a translation ROW (its text, verbatim scope). The
(λ14)/(λ34)/(λ35) chain then specialized to the box facet
(addendum 25 Part A: "the pair's zero plane = the box facet
plane {x₁ = 2}; WLOG σ_a = +1, A⁰ = c(x₁−2)"). D15 realizes
the complementary branch: the carrier wall is the ROW
x₁ ≥ t (r¹ = −1: THE WALL MOVES), and there the (λ35)
exclusion FAILS TO APPLY — the (β) is REAL:

**D15: region = box ∩ {x₁ ≥ t}; A = (1−t)x₃ − t; B =
(1−t)x₁ − t; σ = (−1,−1).** σB⁰ = −x₁ ≤ 0 on the region, ≡ 0
on L; σA⁰ = −x₃ ≥ 0 on L, > 0 on its relative interior.
**L = Z₀ = {x₁ = 0, x₃ ∈ [−2, 0]} ∪ {x₁ = 0, x₃ = 0}: dim
L = 2** (the B-zero slice {x₁ = 0, x₃ ≤ 0} is 2-dim). The
pair clean, non-proportional (∇A⁰ × ∇B⁰ = e₃ × e₁ = e₂ ≠ 0),
region full-dim, s(0) = 0 ✓ — D15 is IN the matrix class
and OUTSIDE both registered convention labels (it is the
riding configuration with the carrier on the B-side: the
classes are labelings, closed under the A↔B swap).

**The law (twice-hand, both passes at THIS draft-write —
honest dating; passes 1–2 this window, recorded in §6):**
- **s(t) = t² EXACTLY, both sides.** Bound: min(σA_t, σB_t)
  ≤ σB_t = t − (1−t)x₁ ≤ t − (1−t)·t = t² (the row x₁ ≥ t;
  1−t > 0 on the grid). Attainer: (t, x₂, −2) ∈ M′_t (box ✓,
  row TIGHT ✓) with σB_t = t² and σA_t = 2 − t ≥ t² ⟹ min =
  t². **Table (1/4, 1/16, 0, 1/16, 1/4)** — the P3 table.
- **The cone law: (S⁺, S⁻) = (0, 0).** At the 2-dim piece's
  relint points the only zero branch is B: bind⁺ = rate_B =
  (1+x₁)|_{x₁=0} − v₁ = 1 − v₁, and the row's cone condition
  forces **v₁ ≥ 1 = −r¹** — so bind⁺ ≤ 0, sup = 0 at v₁ = 1;
  mirrored down: v₁ ≤ 1, bind⁻ = 1 − v₁ ≥ 0, inf = 0. At the
  both-zero edge {x₃ = 0}: bind⁺ = min(1−v₃, 1−v₁) ≤ 0,
  bind⁻ = max(1−v₃, 1−v₁) ≥ 0 — same constants. QUIET both
  sides, exactly as registered (s = t²).
- **THE RETREAT-CANCELLATION MECHANISM:** the carrier's
  first-order gain σB¹(p) = 1 is EXACTLY CANCELLED by the
  row's retreat rate r¹ = −1: the pushed path along the
  retreating wall holds the carrier branch at O(t²)
  (σB_t(p+tv) = t(1−v₁) + t²v₁: at v₁ = 1 the first-order
  term vanishes and the t² remnant IS the law's table). The
  naive piece-sup reading (the (λ35) form WITHOUT its
  t-fixed-wall hypothesis) would take sup σB¹|piece = 1 and
  falsely predict slope 1: **the cone's v-optimization is
  load-bearing UP side** (D14w exhibits it down side).
- **THE SCOPE CHECK (the records STAND):** addendum 25 Part
  A's WLOG pinned the carrier plane to the t-fixed box
  facet; D15's carrier plane is a moving row — outside every
  registered theorem's hypotheses, so NO claim is
  contradicted. But the census headline changes: **the
  (β)'s dim-2 realizability REOPENS as the carrier-type
  dichotomy — box-facet-carried ⟹ (β) EXCLUDED (λ35);
  row-carried ⟹ (β) REAL (D15).** The matched extreme: F3c's
  matched cap gives s ≡ 0 EXACTLY (the retreat cancels to
  all orders on the coincident pair); P3/C3/D15's unmatched
  rows leave the t² remnant. The unified quietness statement:
  **carrier rate + wall retreat ≡ 0 on the piece.**

## 1. Setup (the matrix class; cited from the standing records)

Box [−2,2]³ t-fixed; M′_t = box ∩ {r_j(t) ≥ 0}, r_j(t) =
r_j⁰ + t·r¹_j, r¹_j constant (all registered families
conform); the clean θ-affine pair (A_t, B_t), non-proportional
at θ₀; s(t) = max over M′_t of min(σ_a A_t, σ_b B_t);
TS = (−1/2, −1/4, 0, 1/4, 1/2), exact Fractions; s(0) = 0.
Convention classes (labels, both closed under A↔B): RIDING
(σA⁰ ≤ 0, σB⁰ ≥ 0 on L̄; Z₀ = the carrier-zero piece) and
OPPOSED (both σ⁰ ≤ 0 on the region; Z₀ = the both-zero set).
The cone law uses neither label.

## 2. The proofs in full (twice-hand; §0(B)–(E) are the
complete arguments — the load-bearing items restated)

**Forcing:** exact feasibility of p + tv (affineness of
every constraint — the t-fixed box, the t-affine rows); the
branch expansion with the zero branches carrying t·rate_X;
min = t·bind± + O(t²); s(t) ≥ (up) / s(t)/t ≤ (down) the
bindrate. Pass 2 confirmed the O(t²) remainder bound
(σX¹ affine ⟹ the remainder is t²-bounded on the box).

**Completion:** VR-1 finite candidate max; Cramer analyticity
of p_i(t) (each candidate is the exact solution of a
nondegenerate tight system, persisting by continuity of the
active set); w_i ∈ the cone (tight constraints stay tight:
their t-first-order IS the cone condition — the translation
rows' ∓r¹ sign verified twice against the class convention
r_j(t) = r⁰_j + t·r¹_j ≥ 0); the both-zero SELF-SELECTION
(the surviving min-branch bounds the other branch's rate:
the limit rate = min/max of the pair — verified twice, and
it is the step the pass-1–2 shorthand conflated; see §6).

**Finiteness + the ε-poke:** as in §0(D)/(E). The one-sided
carrier corollary is the census's engine (§3).

**The (λ35) reduction:** §0(F); the closure fact cited from
addendum 26 Part B (the convexity segment argument — its
proof unchanged, its scope now the reduction).

## 3. The dim-1 census (the port's original business)

**The segment argument.** dim L = 1: L is a segment (a1:
convex, value 0); min ≡ 0 on L with both σ⁰ ≥ 0 on L; an
affine function not ≡ 0 on a segment vanishes at ≤ 1 point;
two such zero sets cannot cover a segment: **one σX⁰ ≡ 0 on
L** (possibly both). The carrier plane {σX⁰ = 0} ⊇ L.

**Case (i) — BOTH ≡ 0 on L (the dihedral): both zero planes
contain the segment.** Registered: P3 (region {x₁ ≥ t, x₃ ≥
t}, both branches ROW-carried by their own matched-rate rows),
C3 (+ the x₂ ≥ 0 row; B = (1−t)x₁ + tx₂ − t), F3c (carrier
plane = the box facet AND the matched row cap2: the full
coincidence, s ≡ 0 exact). The (β) REAL here: P3/C3 s = t²
(frozen tables (1/4, 1/16, 0, 1/16, 1/4)); the cone law
gives (S⁺, S⁻) = (0, 0) on all three (the P3 computation:
rate_A = 1 − v₃, rate_B = 1 − v₁, cones v₁, v₃ ≥ 1 up —
bind⁺ = min(1−v₃, 1−v₁) ≤ 0, sup 0; down v₁, v₃ ≤ 1 —
bind⁻ = max(·,·) ≥ 0, inf 0; C3's rate_B = 1−x₂−v₁+v₂ with
the x₂-row cone condition v₂ ≥ 0 up / ≤ 0 down: same (0,0);
F3c: rate_A = v₁, rate_B = −1 + v₃ with the matched cap
condition v₃ ≤ 1 up: bind⁺ = min(v₁, −1+v₃) ≤ 0 at sup 0,
bind⁻ = max(v₁, −1+v₃) ≥ 0 at inf 0 — the matched
cancellation visible IN the cone).

**Case (ii) — EXACTLY ONE ≡ 0 on L (the clipped segment):
the other σ⁰ > 0 on relint(L).** The carrier plane's slice
{σX⁰ = 0} ∩ M′₀ near L must itself be pinched to 1 dim by ≥
2 caps whose zero planes contain L (the WEDGE geometry) —
otherwise the slice is 2-dim near L, and then L ⊂ relint of
a 2-dim Z₀-piece: dim L = 2, NOT dim 1. **The honest record:
pass 1 claimed case (ii) impossible at dim 1 (it assumed a
2-dim polygon near q was forced); pass 2 caught the wedge
escape — D14/D14w realize the pinched slice; and the
"impossible" 2-dim-slice branch of the same argument is
REALIZED BY D15 (the row-riding stratum, §0(G)) — the
reclassification: case (ii) at dim 1 = the pinched wedge; at
dim 2 = the row-riding film.**

**D14/D14w (the clipped-segment wedge family, twice-hand,
previous window): A = x₁ + t(x₃−1) − 2; B = x₂ − t; region =
box ∩ {x₁+x₂ ≤ 4+κt} ∩ {x₂ ≥ x₁} (the two WEDGE caps, both
zero planes containing the segment; κ ∈ {0, 1}; FULL-DIM
region ✓).** Z₀ = the segment {x₁ = 2, x₂ = 2, x₃ ∈ [−2,2]}
with B⁰ = 2 > 0 ✓ (the carrier = the A-side, box-facet
plane; the facet polygon {x₁ = 2} ∩ M′₀ pinched to the
segment by the two caps — the wedge).

- **D14 (κ = 0): s⁺ = t, s⁻ = −3t EXACT.** Box-wide A_t
  bound (airtight): min ≤ A_t = (x₁−2) + t(x₃−1) ≤
  t(x₃−1) ≤ {t up (x₃ ≤ 2), −3t down (x₃ ≥ −2)} via the box
  wall x₁ ≤ 2; attainers (2, 2, ±2) feasible at all five t
  (κ = 0: the caps stay 4 ≤ 4 ✓). **Table (3/2, 3/4, 0,
  1/4, 1/2)**; cone witnesses: bind⁺ = (x₃−1) + v₁, C⁺ =
  {v₁ ≤ 0, v₂ ≤ 0, v₂ ≥ v₁}: sup = 1 at v₁ = 0, x₃ = 2;
  C⁻ = {v₁ ≥ 0, v₂ ≥ 0, v₂ ≤ v₁}: inf = −3 at v₁ = 0,
  x₃ = −2. **(S⁺, S⁻) = (1, −3).**
- **D14w (κ = 1): s⁺ = t, s⁻ = −(5/2)t.** Up: the same box
  bound s⁺ ≤ t; the pass-2 catch: the "3t/2" candidate
  x₁ = x₂ = 2 + t/2 (both caps tight, A_t = 3t/2 at x₃ = 2)
  is INFEASIBLE — it violates the BOX wall x₁ ≤ 2; the
  attainer is still (2, 2, 2) (the wedge cap 4 ≤ 4 + t slack
  up side). Down: (2, 2, −2) now INFEASIBLE (4 > 4 + t); the
  attainer retreats onto the WEDGE EDGE (2+t/2, 2+t/2, −2)
  (both caps tight): A_t = −5t/2, B_t = 2 − t/2 > 0. **Table
  (5/4, 5/8, 0, 1/4, 1/2)**; cone witnesses: C⁻ = {v₁ ≥ 0,
  v₂ ≥ 0, v₂ ≤ v₁, v₁+v₂ ≥ 1} (the wedge cap's down
  condition ∇r⁰·v ≤ −r¹ = −1) — **v₁ ≥ 1/2 forced**:
  bind⁻ = (x₃−1) + v₁ ≥ −3 + 1/2 = −5/2, inf at x₃ = −2,
  v₁ = 1/2. **(S⁺, S⁻) = (1, −5/2): THE WEDGE-RETREAT SLOPE
  SHIFT (3 → 5/2) — the cone constraint genuinely
  load-bearing down side.**

**The (β)-census at dim ≤ 2 after this unit:** quiet-both ∧
positive = {P3, C3 (dim 1, t²), D15 (dim 2, t², row-carried)}
— all realized by the retreat-cancellation; quiet-both ∧
s ≤ 0 near = {D11, D12, F3c}; the box-facet dim-2 stratum
excluded (λ35). The depth-≤2 firing completeness for the
(β) families is CITED to GAP A + the registered C3-5/P3-5
depth-2 children (unchanged; D15's child-firing NOT analyzed
here — queued).

## 4. The corroboration matrix (eleven families, all twice-hand)

| family | carrier / piece | (S⁺, S⁻) | the law's verdict | the registered/frozen table |
|---|---|---|---|---|
| F3a | box facet; A¹ = x₃−1 on (0,1]×[−2,2] | (1, −3) | fires both, slopes 1, 3 | s⁺ = t, s⁻ = min(−3t,1) ✓ |
| F3b | box facet + cap2; x₃−1 on (0,1]×[−2,1) | (0, −3) | quiet up (S⁺=0), fires down 3 | s⁺ = t², s⁻ = min(−3t,1) ✓ |
| F3c | box facet AND matched row; dihedral segment | (0, 0) | quiet both (matched: s ≡ 0 exact) | s ≡ 0 ✓ |
| D11 | box facet; A¹ ≡ 0 on the piece | (0, 0) | quiet both, s ≤ 0 near | s ≡ 0 ✓ |
| D12 | box facet; A¹ ≡ 0 | (0, 0) | quiet near (death 2/5 outside scope) | (0,0,0,0,−1/2) ✓ |
| D13 | box facet; x₃−3 on (0,1]×[−2,2] | (−1, −5) | dies up slope −1, fires down 5 | (1,1,0,−1/4,−1/2) ✓ |
| D14 | box facet, wedge-pinched segment; B⁰ = 2 > 0 | (1, −3) | fires both (NEW stratum: dim 1) | (3/2,3/4,0,1/4,1/2) |
| D14w | + the moving wedge cap | (1, −5/2) | fires both, the RETREAT SHIFT | (5/4,5/8,0,1/4,1/2) |
| P3 | both rows (matched rates); dihedral segment | (0, 0) | quiet both, t² remnant | (1/4,1/16,0,1/16,1/4) ✓ |
| C3 | both rows + x₂-row; dihedral segment | (0, 0) | quiet both, t² remnant | (1/4,1/16,0,1/16,1/4) ✓ |
| D15 | ROW x₁ ≥ t (moving); 2-dim B-zero slice | (0, 0) | quiet both — THE (β) REAL at dim 2 | (1/4,1/16,0,1/16,1/4) |

For the quiet families the law gives s = O(t²) — the
second-order values are the registered κ machinery (F3b's
t², P3/C3/D15's t² remnant, F3c's exact 0) — cited, not
re-derived. D15's row: the cone law's v-term is the ONLY
route to (0,0) (the piece-sup of σB¹ = 1 would falsely give
slope 1): **the decisive demonstration that the unified law
is not the (λ35) statement.**

## 5. The machine faces (probe 37, the registration plan)

- **P37-1 [Z₀ + cone census]** (~30): per family (11): the
  Z₀ structure (dim, carrier type, the zero-branch sets) and
  the analytic (S⁺, S⁻) == the matrix row; the cone
  nonemptiness both sides; the sampled (p, v) grid sup/inf
  of bind± == S± (rational grid over p ∈ Z₀-slices and the
  cone's vertex/ray generators).
- **P37-2 [the exact forcing]** (~25): the pushed-path
  feasibility p + tv ∈ M′_t EXACT at all five t × sampled
  (p, v) per family (11 × ~2); the min-along-path == t·bind
  + O(t²) with the explicit remainder bound; the down-side
  mirror (s(t)/t ≤ bind⁻ corroboration via the tables).
- **P37-3 [the slope-law corroboration]** (~30): the
  closed-form s(t)/t limits on the grid == S± per family
  (the tables); the VR-1 cross-checks s_cand == s_K4 for
  the NEW families (D14, D14w, D15 — the R⁴ enumeration);
  the (λ35)-reduction check: on the six box-facet families
  the cone S± == the (λ35) piece sup/inf constants.
- **P37-4 [the new-specimen laws]** (~25): D14/D14w/D15
  tables via the candidate machinery (5 t × 3); the closed
  forms at the four nonzero t (s⁺ = t; −3t; −(5/2)t; t²);
  the D15 retreat-cancellation identity σB¹(p) + r¹ == 0 on
  the piece (sampled); the D14w infeasibility faces (the
  3t/2 candidate violates the box wall; (2,2,−2) violates
  the moving cap down side); the wedge-edge attainer values.
- **P37-5 [the census + scope composites]** (~15): the dim
  classification table (dim L, carrier, case) per family;
  the (β)-census verdicts; the honest-scope faces (gaps
  (iii)/(iv) untouched; the multi-parameter assembly
  untouched; D12's finite-distance death consistent; D15's
  child-firing queued; the degenerate D(0)=0 regime
  unchanged).

Count plan: ~125 (the static audit at code-write time
governs).

## 6. The twice-hand record + honest scope

**Passes 1–2 (previous window, on all load-bearing items):
agree.** The exact forcing (affine feasibility, branch
expansion); the completion (Cramer analyticity, cone
membership of w_i, the down-side mirror bookkeeping); the
finiteness; the (λ35) reduction; the dim-1 census (the
segment argument, the wedge escape — pass 1's case-(ii)
"impossible" claim CAUGHT by pass 2); the D14/D14w laws and
tables (pass 2 caught the up-side 3t/2 attainer's box-wall
violation); the ten-family matrix; the P3/C3/F3c cone
computations.

**Pass 3 (THIS draft-write, honestly dated):**
- **THE ZERO-BRANCH STRICTNESS CONFIRMATION.** The pass-1–2
  shorthand compressed the bindrate as "min(rate_A, rate_B)
  where σB⁰(p) = 0". The exact form is **min/max over the
  ZERO branches**: at a point with σB⁰(p) = 0 ∧ σA⁰(p) > 0
  the rate is rate_B ALONE — the lumped form would break
  the down-side forcing at such points (the max over
  branches would include rate_A, unbounded on the free
  directions). On the ten pass-1–2 families the B-zero-only
  locus is EMPTY or both-zero (verified: the box-class
  sign structure collapses it), so every pass-1–2 constant
  stands UNCHANGED; the corrected statement is what §0(A)
  registers. The completion's both-zero self-selection (the
  surviving min-branch forces its rate = the min-rate) was
  re-derived and verified at this pass. The CRITIC rules at
  unit 34 whether this counts toward the design-catch tally
  (the hand position: a strictness confirmation of the
  general statement, exact on every registered instance —
  the load-bearing computations never used the lumped form).
- **THE D15 DISCOVERY (passes 1–2 at draft-write).** Found
  by the strictness exploration (constructing a B-zero-only
  locus); s = t² twice (the row bound + the attainer); the
  cone constants twice (up: 1 − v₁ ≤ 0; down: ≥ 0); the
  mechanism named (retreat-cancellation; the F3c-matched vs
  t²-remnant distinction); the scope check against the
  records VERBATIM (addendum 25 Part A's WLOG; (λ13)(a4)'s
  any-wall text) — the records STAND, no contradiction; the
  census headline recorded (the carrier-type dichotomy
  reopens dim-2 (β)-realizability).

**Scope (honest):** (i) the cone law is PROVED at draft
level for the matrix class + s(0) = 0; the SECOND-ORDER
structure at S = 0 is cited (the κ/retreat products); the
general statement of the carrier-rate + retreat sum at dim 2
(beyond D15's single instance) is OPEN, queued as the
row-riding unit; (ii) the degenerate Cramer regime D(0) = 0
(the Puiseux question) unchanged, OPEN; (iii) the (λ35)
exclusion is NOT extended to row-riding — a candidate
future theorem ((β)-realizability classification by carrier
type), NOT claimed here; (iv) D15's child-firing
(depth-≤2) NOT analyzed — cited to GAP A's machinery, queued;
(v) the multi-cap wrinkle (iii), the k ≥ 2 interplay (iv),
the multi-parameter assembly UNTOUCHED; (vi) D12's
finite-distance death outside the near-0 slope scope,
consistent; (vii) the (λ34)/(λ35) records STAND (this unit's
reduction is a confirmation, not a supersession). QUEUE
after this unit: the row-riding classification (the
carrier-type dichotomy theorem + D15's children), the
multi-cap wrinkle, the multi-parameter assembly; the GAP B
residue; alternatives unchanged (the general T2 (β, c, φ)
taxonomy draft; exp-023; Conjecture ε₁; adaptive leaf
complexity; Claim-A; d ≥ 5 grids; the (λ17)/(λ18)
write-ups).


POST-RUN NOTE (2026-11-19). The second hand: the E55
launch died SILENTLY (the TENTH: E45–E47, E49–E55;
ses_e0dcb128affeonQm9fcyyvOKNX); per the binding
discipline the main-agent fallback math/e55_check.py IS
the second hand — 427/427 ALL PASS (run-2; run-1: 427
PASS / 0 FAIL with the count-contract assert tripping
on the pre-run audit's F10 arithmetic slip — every
executed check passed — preserved verbatim at
e55_check-output-run1.txt; the pre-run static read had
caught the balance-matrix literal and the F9 σ-sign
before run-1). The registered probe
m007_sidefree_probe37.py: 210/210 ALL PASS FIRST-RUN
CLEAN (P37-1 44, P37-2 45, P37-3 76, P37-4 19, P37-5
26; the count contract statically audited pre-run and
matched; the pre-run static read caught the VGRID
duplicate, the two inverted check logics, and the
P37-4 recount — code catches, not design catches). ALL
draft predictions confirmed: the eleven-family matrix,
the three new tables, the closed forms, the cone
witnesses, the retreat-cancellation, the lumped-form
demo, the infeasibility faces. THE HONEST TALLY: ONE
design catch this unit — THE ZERO-BRANCH STRICTNESS
(the pass-1–2 bindrate shorthand inexact at
B-zero-only points; exact on all ten pass-1–2 families;
caught at this draft-write pass BEFORE any machine run
while counterexample-searching the edge locus — the
search that found D15): the design-catch tally moves
NINETEEN → TWENTY (recorded in CRITIC-PROTOCOL unit
34). The records: M007 addendum 27; STATE finding 86;
CRITIC-PROTOCOL unit 34; this note. SCOPE unchanged
from §6; the row-riding classification queued next.
