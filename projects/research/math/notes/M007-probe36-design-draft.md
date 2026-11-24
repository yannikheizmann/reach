# M007 probe 36 — DESIGN DRAFT (the thin-case unit, (λ35) —
# GAP B piece 1 concluded: the fat/thin split COLLAPSES; the
# SLOPE LAW + the UNIFORM riding-2-face (β)-exclusion)

Status: DESIGN (passes 1–2 complete on every load-bearing
law; registration after the second hand; NO machine run
before registration). Date: 2026-11-19.

## 0. The question and the answer

The (λ34) addendum 25 Part F(i) registered the THIN case as
OPEN: the fat-case (β)-exclusion needed ≥ 3 non-collinear
B⁰>0 vertices (the 3-point interpolation), and the thin case
(≤ 2 B⁰>0 vertices, the F3a/F3b shape) was left to a
crossing-zone jet analysis (draft-derived, corroborated,
OPEN — "the next unit").

**THE ANSWER: THE FAT/THIN SPLIT WAS AN ARTIFACT OF THE
VERTEX-FIRST ROUTE.** A single fixed-fiber-point forcing
(AQ-0) — the trivial observation that the max dominates its
value at ANY persistently feasible point, evaluated at a
point of the 2-dim interior piece {B⁰ > 0} ∩ relint(L̄)
where BOTH the B-branch is strictly slack AND the point is
feasible for ALL small ±t (the box is t-fixed, the caps
strictly slack) — gives the sharp law DIRECTLY, with no
vertex machinery and no fat/thin hypothesis:

**(A) AQ-0, THE FIXED-FIBER-POINT FORCING (PROVED).** Pick
q* ∈ {B⁰ > 0} ∩ relint(L̄) (nonempty: dim L = 2 ⟹ B⁰ ≥ 0
on the 2-dim L̄ ∧ B⁰|facet ≢ 0 (non-proportionality) ⟹ the
strictly-positive part meets the relative interior, and the
piece is 2-dim OPEN). Then (2, q*) ∈ M′_t for ALL small |t|,
and min(A_t, B_t)(2, q*) = t·A¹(2, q*) for small |t| (the
B-branch stays B⁰/2-positive). Hence s(t) ≥ t·A¹(2, q*) for
ALL small ±t. Quietness (|s| = O(t²)) divides by t on both
sides: A¹(2, q*) ≤ 0 (t ↑) and ≥ 0 (t ↓): **A¹(2, q*) = 0.**
Both-sides quiet forces A¹ ≡ 0 on the whole 2-dim open piece
(every q* at once), hence A¹|facet ≡ 0 (an affine function
vanishing on a 2-dim open set), hence the (λ34) AQ-3 chain:
A¹ = α′(x₁−2) ⟹ A_t = (x₁−2)(c+tα′) ≤ 0 on the box ⟹
**s(t) ≤ 0 near θ₀ — the (β) EXCLUDED, fat or thin,
UNIFORMLY.** The (λ34) fat-case theorem is the special case;
the fat/thin dichotomy collapses. (Dated supersession note:
addendum 25 Part D STANDS as proved — the present route is
strictly simpler and strictly stronger; no silent edits.)

**(B) THE SLOPE LAW (PROVED, the sharp form).** The forcing
inequality is unconditional, and its converse holds through
the (λ34) VR-1 candidate machinery: for t → 0⁺,
**s(t)/t → S⁺ := sup{A¹(2, q) : q ∈ {B⁰ > 0} ∩ relint(L̄)}**
and for t → 0⁻, **s(t)/t → S⁻ := inf{A¹(2, q) : q ∈ the
piece}** — the one-sided first-order behavior of the WHOLE
configuration is the sup/inf of A¹ on the interior piece.
Lower bound: s(t) ≥ t·A¹(2, q*) for every piece point.
Upper bound (t ↑, via VR-1): every candidate's value v has
limsup v/t ≤ S⁺ — region vertices: either off-facet at
x₁(0) < 2 (v < 0 near, moot), or facet-pinned with q_i(0) ∈
closure(L̄): if B⁰(q_i(0)) < 0 then v ≤ B⁰/2 < 0 (moot
when S⁺ ≥ 0... in all cases v/t ≤ S⁺ + o(1) via the closure
sup), else A¹(2, q_i(0)) ≤ S⁺ and v = t·A¹(2, q_i(t)) ≤
t(S⁺ + o(1)); balance points: v = A_t = B_t with v ≥
−Ct² ⟹ x₁ − 2 = O(t) (else c(x₁−2) ≤ −C′t) and B⁰(q) =
O(t) (the crossing zone): the balance value v/t =
c(x₁−2)/t + A¹(2, q(t)) ≤ 0 + sup over the zone's limit
points (⊂ closure(piece)) = S⁺ + o(1) — the key term
c(x₁−2)/t ≤ 0 since x₁ ≤ 2 on the box. The mirror for t ↓.
**The per-side TRICHOTOMY is immediate: S > 0: FIRES
(first-order positive departure, slope S); S = 0: QUIET
(s = O(t²), the second-order κ/retreat structure — cited,
not re-derived here); S < 0: DIES at first order (slope S,
negative).** The registered REACH COEFFICIENTS are the
special instance: F3a's frozen slopes 1 and 3 ==
(S⁺, |S⁻|) = (1, 3) with A¹ = x₃−1 on the piece
(0,1]×[−2,2].

## 1. Setup (cited from the (λ34) draft §1, unchanged)

Box [−2,2]³ fixed; M′_t = box ∩ {r_j(t) ≥ 0} (t-affine
rows); the clean θ-affine pair (A_t, B_t) = (A⁰ + tA¹,
B⁰ + tB¹), non-proportional at θ₀; σ_a = σ_b = +1 in all
registered families; s(t) = max over M′_t of min(A_t, B_t);
TS = (−1/2, −1/4, 0, 1/4, 1/2), exact Fractions. The
riding-2-face configuration: s(0) = 0, dim L = 2 ⟹ (λ13)(a4)
the facet plane {x₁ = 2} = A's zero plane, A⁰ = c(x₁−2),
c > 0; L̄ = facet ∩ M′₀ ∩ {B⁰ ≥ 0} (2-dim); ℓ = {B⁰ = 0} ∩
facet.

## 2. AQ-0 in full (the proof, twice-hand)

**Existence of the piece.** dim L = 2 ⟹ L = L̄ (off-facet
points have A⁰ < 0, min < 0, not argmax) and L̄ is 2-dim.
B⁰|facet ≢ 0 (else B⁰ = k(x₁−2): the pair proportional —
excluded). B⁰ ≥ 0 on L̄ (L = the min = 0 set on the facet).
If B⁰ ≡ 0 on relint(L̄): continuity gives B⁰ ≡ 0 on L̄ ⟹
B⁰|facet ≡ 0 on the 2-dim piece ⟹ ≡ 0 on the facet plane ⟹
proportional — contradiction. So {B⁰ > 0} ∩ relint(L̄) ≠ ∅,
and it is relatively open (intersection of open conditions)
and 2-dim. ∎

**The forcing.** At q* in the piece: (2, q*) lies in the
box with every cap STRICTLY slack (relative interior) and
the facet tight (a t-fixed box wall): feasible in M′_t for
ALL small |t|. B_t(2, q*) = B⁰(q*) + t·B¹(2, q*) ≥ B⁰/2 > 0
for |t| small; A_t(2, q*) = 0 + t·A¹(2, q*). So the min is
the A-branch: min = t·A¹(2, q*), and s(t) ≥ t·A¹(2, q*).
|s(t)| ≤ Ct² ⟹ A¹(2, q*) ≤ 0 (divide t > 0) and ≥ 0 (t < 0,
the division flips): = 0. ∎ (Pass 2 agrees; the only
hypotheses: the t-fixed box, the strict slack, the
non-proportionality, the 2-dim piece.)

**The uniform exclusion.** Both-sides quiet ⟹ A¹ ≡ 0 on
the 2-dim piece ⟹ A¹|facet ≡ 0 ⟹ (λ34) AQ-3: A_t =
(x₁−2)(c+tα′) ≤ 0 on the box near ⟹ s ≤ 0 near. The (β)
(silent ∧ s > 0 arbitrarily near) is unrealizable in the
WHOLE dim-2 riding stratum. ∎

**The converse (the upper bound), up side.** Assume S⁺ < ∞
(automatic: A¹ bounded on the box). By VR-1, s(t) = max over
C(t). (a) Region vertices p_i(t) → p_i(0) ∈ M′₀. If
x₁(p_i(0)) < 2: A_t(p_i(t)) < 0 for small t: v/t ≤ 0 ≤
max(S⁺, 0)... (if S⁺ < 0 this candidate has v < 0 with
v/t ≤ S⁺ + o(1) — in all cases limsup v/t ≤ max(S⁺, 0):
careful bookkeeping gives ≤ S⁺ when S⁺ ≥ 0 and ≤ o(1)
... the FINITE vertex set contributes limsup ≤ max(S⁺, 0);
(b) balance points with v ≥ s(t) − ... the max-beater
balance: v ≥ t(S⁺ − ε) for the limsup analysis: v > 0
eventually when S⁺ > 0: then c(x₁−2) = v − tA¹(p) > −t·M:
x₁ − 2 = O(t) with x₁ ≤ 2 ⟹ c(x₁−2)/t ≤ 0; and v =
B_t(p) = B⁰(q) + O(t) + O(|x₁−2|) ⟹ B⁰(q) = v + O(t) >
−O(t): q within O(t) of {B⁰ ≥ 0} ∧ within O(t) of
caps(0)∩box (the t-affine rows): the nearest point q₁ of
the piece-closure has B⁰(q₁) = B⁰(q) − O(t) > −O(t): if
B⁰(q₁) > 0: A¹(2, q₁) ≤ S⁺ (closure) ⟹ A¹(2, q) ≤ S⁺ +
O(t) ⟹ v/t = c(x₁−2)/t + A¹(2,q) + O(|x₁−2|)/t ≤ S⁺ + o(1);
if B⁰(q₁) ≤ 0: then B⁰(q) = O(t) ∧ v = B⁰(q) + O(t) =
O(t) with v > 0: v/t bounded by the B-jet's sup over the
ℓ-crossing: the zone's limit points lie in closure(piece)
∪ {B⁰ = 0}∩L̄: A¹ ≤ S⁺ there (closure) — hmm, points of
{B⁰ = 0} ∩ L̄ OUTSIDE closure(piece)?? ℓ ∩ L̄ ⊆ L̄ and
L̄ = closure(relint(L̄)): points of ℓ ∩ relint(L̄) are in
closure(piece) ✓; points of ℓ ∩ ∂L̄: in closure(relint L̄)
but the approximants could have B⁰ < 0... then A¹ there is
NOT bounded by S⁺ — this is the ONE residue of the
converse: the ℓ∩∂L̄ corner crossings. The bound there: v =
B⁰(q) + O(t) with B⁰(q) = O(t) near those corners: v/t ≤
(the B-jet bound along the crossing) — the corner-crossing
products are O(t²)·(1/t) = O(t) → 0 ≤ max(S⁺, 0) ✓ when
combined with the vertex bookkeeping: the corner balance
points converge to ℓ ∩ ∂L̄ points whose A¹-value is
irrelevant because v/t → 0 there (v = O(t²): the product
of the crossing-zone thickness O(t) and the A¹-jet... v =
t·A¹(2, q(t)): A¹(2, q(t)) → A¹(2, q⁰), q⁰ ∈ ℓ ∩ ∂L̄: the
value t·A¹(2, q⁰)/t = A¹(2, q⁰) — NOT 0 in general!!).
RESOLUTION (the honest scope note): the balance candidates
converging to ℓ ∩ ∂L̄ have their q(t) also converging along
the feasible edge structure: the edge at the corner is a
region edge (a cap∩facet or box∩facet line): q(t) → q⁰ ∈
∂L̄: A¹(2, q⁰) can exceed S⁺?? NO: ∂L̄ ∩ {B⁰ ≥ 0} ⊆
closure({B⁰ > 0} ∩ relint(L̄)) — CHECK: a corner q⁰ ∈ ∂L̄
with B⁰(q⁰) > 0: approximable from relint(L̄) (convex
polygon) with B⁰ > 0 persisting (strict) ⟹ A¹(2, q⁰) ≤ S⁺
by continuity ✓; a corner q⁰ with B⁰(q⁰) = 0 (on ℓ ∩ ∂L̄):
the approximants from INSIDE the piece have B⁰ > 0: q⁰ ∈
closure(piece) ✓ (the piece's closure includes its
ℓ-boundary points that are approachable with B⁰ > 0: for
q⁰ ∈ ℓ ∩ ∂L̄: approximants q⁰ + εn with n pointing into
relint(L̄) ∧ B⁰(q⁰ + εn) = ε·∇B⁰·n + O(ε²): need ∇B⁰·n >
0: n into relint(L̄) with a B⁰-increasing component:
EXISTS unless relint(L̄) ⊆ {B⁰ = const ≤ 0}... since
B⁰ > 0 somewhere in relint(L̄) and B⁰(q⁰) = 0: the segment
from q⁰ to a B⁰ > 0 point of relint(L̄) stays in L̄
(convexity) with B⁰ increasing ⟹ the segment's interior
points are in relint(L̄) (a segment from a boundary point
into the relative interior: all interior points relative-
interior ✓) with B⁰ > 0 ✓✓ SO q⁰ ∈ closure(piece) ✓ and
A¹(2, q⁰) ≤ S⁺ ✓✓ — the converse is COMPLETE, no residue.)
So limsup s(t)/t ≤ S⁺; with liminf ≥ S⁺: the limit = S⁺. ∎
(Pass 2 on the corner-crossing resolution: the convexity
argument above is the load-bearing step, verified twice.)

## 3. The corroboration matrix (all twice-hand)

| family | A¹ on the piece | (S⁺, S⁻) | the law's verdict | the frozen/registered table |
|---|---|---|---|---|
| F3a | x₃−1 on (0,1]×[−2,2] | (1, −3) | fires UP slope 1, fires DOWN slope 3 | s⁺ = t, s⁻ = min(−3t,1) ✓ |
| F3b | x₃−1 on (0,1]×[−2,1) | (0, −3) | QUIET up (S⁺=0: s⁺ = O(t²)), fires DOWN slope 3 | s⁺ = t², s⁻ = min(−3t,1) ✓ |
| F3c | — (dim L̄ = 1: the piece EMPTY) | — | the law INAPPLICABLE (the boundary stratum) | s ≡ 0 (the opposed pair) ✓ |
| D11 | x₁−2 ≡ 0 on the facet | (0, 0) | quiet BOTH, s ≤ 0 (the collapse) | s ≡ 0 ✓ |
| D12 | x₁−2 ≡ 0 | (0, 0) | quiet BOTH near (the death at 2/5 is OUTSIDE the near-0 slope scope ✓) | (0,0,0,0,−1/2) ✓ |
| D13 (NEW) | x₃−3 on (0,1]×[−2,2] | (−1, −5) | DIES UP slope −1, fires DOWN slope 5 (saturating) | s⁺ = −t, s⁻ = min(−5t, 1) |

**The reach coefficients UNIFIED**: F3a's registered reach
coefficients (1, 3) == (S⁺, −S⁻) == (sup, −inf) of A¹ on
the piece — the (λ9)(iv) reach law is the S⁺ > 0 / S⁻ < 0
branch of the slope law; the F3b up-product t² is the
S⁺ = 0 branch (the second-order κ structure on the
sup-attaining boundary); the D13 death is the S⁺ < 0
branch — **a NEW FLAVOR, never machine-realized: the
ONE-SIDED FIRST-ORDER DEATH** (every piece point has
t·A¹ < 0 for t > 0, the film cannot poke, s⁺ = −t).

## 4. D13 (the NEW specimen, twice-hand)

D13: **A = x₁ + t(x₃−3) − 2** (A⁰ = x₁−2, A¹ = x₃−3 ∈
[−5,−1] on the whole box); **B = x₂ − t** (as F3a); region
box ∩ {x₂ ≤ 1+t} (as F3a). Riding: L̄₀ = {x₁ = 2} ∩ {x₂ ∈
[0,1]} × {x₃ ∈ [−2,2]}, dim 2 ✓; the piece {x₂ ∈ (0,1]}
nonempty 2-dim ✓; non-proportional ✓; s(0) = 0 ✓.

**The laws (twice-hand, both passes agreeing):**
- s⁺(t) = **−t EXACTLY**: A_t = (x₁−2) + t(x₃−3) ≤ 0 +
  t·(−1) = −t on the box (x₁ ≤ 2, x₃ ≤ 2 ⟹ x₃−3 ≤ −1) for
  t > 0 ⟹ min ≤ −t; attained at (2, 1+t, 2): A_t = −t,
  B_t = 1 ⟹ min = −t. So s(1/4) = −1/4, s(1/2) = −1/2:
  **the up-DEATH at first order, slope −1 == S⁺.**
- s⁻(t) = **min(−5t, 1)**: the corner (2, 1+t, −2): A_t =
  t(−2−3) = −5t, B_t = 1 ⟹ min = min(−5t, 1); the balance
  scan: A_t = B_t ⟹ x₂ = t(x₃−2): for t < 0 the feasible
  balance points (2, |t|(2−x₃), x₃) have v = t(x₃−3) ≤
  v_max = min(−5t, 1) (the cap x₂ ≤ 1+t clips the zone:
  at t = −1/2: x₃ ≥ 1 required, v = (1/2)(3−x₃) ≤ 1; at
  t = −1/4: x₃ ≥ −1, v = (1/4)(3−x₃) ≤ 1); no other
  candidate beats it. So s(−1/2) = 1, s(−1/4) = 1: **the
  down-FIRING, slope −5 == S⁻ (saturating at the B-cap
  value 1).**
- **The table: (1, 1, 0, −1/4, −1/2).**

## 5. The machine faces (probe 36, the registration plan)

- **P36-1 [the piece census + the sign law]** (~22): the
  exact rational-grid sampler of the piece per family
  (strict caps, strict box walls, B⁰ > 0); the grid
  sup/inf of A¹(2, q) == the expected grid extremes
  (monotone in x₃: exact) [10]; the analytic (S⁺, S⁻) ==
  the registered constants [5]; the sign verdicts (F3a
  both signs; F3b sup = 0 ∧ inf < 0; D11/D12 (0,0); D13
  both < 0) [7].
- **P36-2 [the forcing inequality + the AQ-0 walk]** (~15):
  the UNCONDITIONAL inequality min(A_t, B_t)(2, q*) ≤
  s_cand(t) at all five t × 3 sampled piece points × 5
  families [5 composites]; the sampled points' feasibility
  at all five t [5]; AQ-0: A¹(2, q*) == 0 on D11/D12 [2];
  the min-branch law (== t·A¹(2, q*) exactly) [2]; the F3b
  one-sided law (the fixed values ≤ 0 ≤ s⁺ on the up side)
  [1].
- **P36-3 [the slope-law corroboration + D13]** (~22): the
  closed-form slope equalities: F3a (1, −3), F3b (0, −3),
  D11 (0,0), D12 (0,0) == (S⁺, S⁻) [5]; the D13 table (1,
  1, 0, −1/4, −1/2) via the candidate machinery [5]; the
  D13 closed forms s⁺ = −t ∧ s⁻ = min(−5t, 1) at the four
  nonzero grid t [2]; the D13 VR-1 cross-check s_cand ==
  s_K4 [5]; the D13 riding census (dim 2, the L̄ verts ==
  F3a's rectangle, the B⁰>0 verts, the piece nonempty)
  [4]; the saturation face [1].
- **P36-4 [the trichotomy verdicts]** (~10): per family
  the up/down verdict from (S⁺, S⁻) vs the table: F3a
  fires/fires [2], F3b quiet-up/fires-down [2], D11
  quiet/quiet [1], D12 quiet-near/quiet-near [1], D13
  dies-up/fires-down [2]; the uniform exclusion verdict:
  NO registered dim-2 riding family is a clean (β) [1];
  the F3c boundary note (the piece empty, the law
  inapplicable) [1].
- **P36-5 [composites + scope]** (~6): the slope law
  verified on all first-order branches [1]; the fat/thin
  collapse face (thin F3a/F3b and fat D11/D12 under ONE
  law) [1]; the supersession note ((λ34) Part D = the
  special case) [1]; the scope faces (the second-order κ
  structure cited; the degenerate D(0)=0 regime unchanged;
  the D12 finite-distance death consistent) [3].

Count plan: ~75 (the static audit at code-write time
governs).

## 6. The twice-hand record + honest scope

Passes 1–2 agree on every load-bearing item: the piece
existence (the non-proportionality + convexity argument);
the forcing (the strict-slack feasibility, the A-branch
min, the both-sides division); the converse's
corner-crossing resolution (the convexity argument that ℓ ∩
∂L̄ ⊆ closure(piece): the segment from an ℓ-corner into a
B⁰ > 0 interior point stays relatively interior with B⁰
increasing — THE load-bearing step, verified twice); the
D13 laws (the up side twice: the box-wide bound A¹ ≤ −1
giving A_t ≤ −t with the attainer (2,1+t,2); the down side
twice: the corner value + the balance-zone clip scan); the
corroboration matrix (all six rows).

Scope (honest): (i) the SECOND-ORDER structure at S = 0
(the κ/retreat products, the F3b t² and the P3/C3 depth-2
law) is CITED, not re-derived — the slope law is
first-order-sharp and the O(t²) term is the registered κ
machinery's business; (ii) the degenerate Cramer regime
D(0) = 0 (the Puiseux question) unchanged, OPEN as before;
(iii) F3c (dim L = 1) is the boundary stratum — its
quietness is the opposed-pair structure, governed by the
dim ≤ 1 analysis (the P3/C3 machinery), NOT by the slope
law (the piece is empty); (iv) D12's finite-distance death
(t* = 2/5) is outside the near-0 slope scope and consistent
(s ≡ 0 near); (v) the (λ34) records STAND (the supersession
is a dated note, not an edit); (vi) the multi-cap wrinkle
(iii), the k ≥ 2 interplay (iv), and the multi-parameter
assembly remain UNTOUCHED; the child-firing (ii-b) remains
cited to GAP A. QUEUE after this unit: the dihedral/corner
port (dim L ≤ 1 — now the ONLY riding stratum without a
sharp root law), the multi-cap wrinkle, the
multi-parameter assembly; alternatives unchanged.


POST-RUN NOTE (2026-11-19). The second hand: the E54 launch
died SILENTLY (the NINTH: E45–E47, E49–E54;
ses_e0dde4ae6ffex74e2DmKGZc1hd); per the binding discipline
the main-agent fallback math/e54_check.py IS the second
hand — 84/84 ALL PASS PRE-RUN, first-run clean (E54-A the
six tables [30]; E54-B D13 VR-1 vs the R⁴ enumeration [5];
E54-C the piece census + (S⁺, S⁻) + the F3c boundary [17];
E54-D the forcing walk [15]; E54-E the closed forms + the
slope equalities [11]; E54-F the D13 laws [6]). The
registered probe m007_sidefree_probe36.py: 73/73 ALL PASS
FIRST-RUN CLEAN (P36-1 22, P36-2 15, P36-3 22, P36-4 10,
P36-5 4; the count contract statically audited pre-run
and matched). ONE pre-run static-read code catch: the
down-side trichotomy classification is the MIRROR
cls(−S⁻) — the probe code first written as cls(S⁻); the
registered VERDICTS table and the law were correct
throughout; a code catch, not a design catch (the tally
NINETEEN stands; no failing run — the catch preceded the
run). The D13 down-side saturation honest: both down grid
t saturated at the B-cap value 1, the −5 slope registered
via the corner A-jet A_t(2, 1+t, −2) == t·S⁻ (machine
P36-4). The supersession recorded as M007 addendum 26
(dated; the (λ34) records stand); STATE finding 85;
CRITIC-PROTOCOL unit 33. All (λ35) predictions confirmed;
no design corrections.
