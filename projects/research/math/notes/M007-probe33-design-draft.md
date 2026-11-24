# M007 probe 33 — DESIGN DRAFT (the T2/T3 assembly unit, (λ32))

Status: DESIGN (passes 1–2 complete on every load-bearing law;
registration after the second hand; NO machine run before
registration). Date: 2026-11-19.

[DATED POST-RUN NOTE (2026-11-19): probe 33 run 1 ALL PASS
207/207, FIRST-RUN CLEAN (the count contract statically
audited from the written loops: P33-1 58, P33-2 47, P33-3
47, P33-4 40, P33-5 15). The E51 launch on these design
tables returned NO TEXT and left NO artifacts (the SIXTH
silent death); the main-agent fallback e51_recompute.py IS
the second hand: run-1 141/143 — the 2 FAILs both the §3
blanket-feasibility claim (DESIGN-CATCH #19: the loser
triple's Cramer point is GATED — out-of-box at t = −1/2,
below-floor at t = +1/2; corrected above, dated) — preserved
verbatim; run-2 143/143 ALL PASS. The probe's third-path
machinery (raw 3-D forms + the full 6-wall trace) also
caught the fallback's own x₂-trace dom imprecision (the
F3 vert faces at t > 0 described the superset; the margin
faces unaffected) — the §2(a) precision note above. The
(λ32) unit is machine-registered; addendum 23 in
M007-wall-taxonomy.md is the standing record.]

## 0. The question and the answer

GAP A piece (b) — the per-type firing-lemma assembly on the
restricted class (the degree-2 + moving-wall extensions) —
opened at (λ24) with the T1 assembly and closed its residue
list at (λ31). What remains, per μ7 Part F: "per type
(T1)/(T2)/(T3), re-run the corresponding d = 2 per-type firing
proof on the restricted class". T1 is DONE (the assembly
theorem, the route table, probe 25/26/27 + the residues
(r0)–(r3)). This unit does T2 and T3.

THE ANSWER (this unit): **(A) the θ₀ attainer at every
registered k = 2 node RIDES THE MERGED WALL** — the
PINNED-WALL THEOREM: in all four families (D1–D4) the entry B
restricted to the A-slice is B|slice = −2u + c(t) with the
u-coefficient −2 < 0 and c(0) = 0, so at θ₀ the region {B ≥ 0}
∩ {u ≥ 0} is pinned to {u = 0} — the doubled box wall (x₁+2 ≡
x₂+2 on the slice at θ₀); **(B) the T2 firing law is the
RIDING-ENTRY t-STRUCTURE CLASSIFICATION** — four release
flavors decided by B|slice's t-dependence: (a) t-free ⟹ the
frozen riding, m ≡ 0 (D1); (b) the constant shift ⟹ the
stratum flip: the region passes THROUGH the wall — down the
sliver opens and the maximizer is the {B, x₁+2} ridge with
the WALL-SPLIT RE-TIE terminations (m = |t|/3 first-order,
D2), up the region dies (D2); (c) the along-wall linear
coupling ⟹ the corner departures (the T1γ pattern from the
segment's T1 endpoint: m = 4t/(3+t) up; the corner-evaluation
quiet down, D3); (d) the doubly-moving slab rows ⟹ the
registered six-cell c₀-regime table (D4, cited); **(C) T3 is
UNREALIZABLE at θ₀ in the quiet u-monotone class** (the
pinned-wall theorem) — the T3 firing law is the μ3p Cramer
order law (PROVED spine) + the (λ11) tangency classification,
machine-realized by the NEW minimal specimen family D9 (a
one-constant class extension of D3-floor) whose branch_A θ₀
attainer is a genuine INTERIOR triple tie with m(θ₀) = 1/3 >
0, firing FIRST-ORDER BOTH SIDES with asymmetric slopes
through the two T3 triples' Cramer forms.

Scope (honest): the k = 2 nodes only (branch_A of D1, D2, D3,
D9); the D4 rows are cited from the registered tables
((λ20)/(λ23)/(λ25), the E50 fresh anchors); the walks' other
nodes are out of scope (the (λ29) precedent). GAP B is
untouched.

## 1. The pinned-wall theorem and the θ₀ attainer census

**Parametrizations (hand, pinned per family).** The A-slice
{A = 0} with u = x₁+2, the free second coordinate as
registered:

- D1 (A = x₁−x₂+t(x₃−1); B = −x₁−x₂−4+t(x₃−1); the cap row C:
  1+t−x₃; region box ∩ {x₃ ≤ 1+t}): the slice x₂ = x₁+t(x₃−1);
  params (u, v) = (x₁+2, x₃−1): **B|slice = −2u** (the
  t-terms cancel: −x₁−(x₁+t(x₃−1))−4+t(x₃−1)); the walls
  x₁+2 = u, x₂+2 = u+tv (MERGED at θ₀), x₃+2 = v+3, 2−x₃ =
  1−v; the cap = t−v. Domain: u ∈ [0,4], v ∈ [−3, min(1, t)].
- D2 (A = x₁−x₂+t·x₃; B = D1's B; the cap C: 1+t−x₃): the
  slice x₂ = x₁+tx₃; params (u, v) = (x₁+2, x₃):
  **B|slice = −2u−t**; x₂+2 = u+tv (MERGED at θ₀); the cap =
  1+t−v; the walls v+2, 2−v. Domain: u ∈ [0,4], v ∈
  [−2, min(2, 1+t)].
- D3-floor (A = x₁−x₂ t-free; B = −x₁−x₂−4+t(x₃+2); the floor
  row F: x₃+2−t; region box ∩ {x₃ ≥ −2+t}): the slice x₂ = x₁
  (t-free: the walls x₁+2 ≡ x₂+2 = u merged at ALL t); params
  (u, v′) = (x₁+2, x₃+2): **B|slice = −2u+tv′**; F = v′−t;
  the walls v′, 4−v′. Domain: u ∈ [0,4], v′ ∈ [max(0,t), 4].
- D4 (A t-free; B = −x₁−x₂−4+t(x₃+2); F = x₃+2−t; G = −x₃−t;
  the slab region): the same slice as D3; **B|slice =
  −2u+tv′** (the corner identity (λ23): B = c₀t+t(x₃+2)−2(u+2)
  at c₀ = 0); F = v′−t, G = 4−v′−... (the registered forms;
  cited, not re-derived here).
- D9 (NEW, this unit): D3-floor with **B ← B+1** (B =
  −x₁−x₂−3+t(x₃+2); ∇B unchanged (−1,−1,0)+(0,0,t); the
  minimal constant class extension): the same t-free slice;
  **B|slice = 1−2u+tv′**; F = v′−t; the walls u (merged), v′,
  4−v′. Domain: u ∈ [0,4], v′ ∈ [max(0,t), 4].

**THE PINNED-WALL THEOREM (hand-PROVED; pass 1 + pass 2).** If
B|slice = β·u + c(t) with β < 0 and c(0) = 0, then at θ₀ the
region R(θ₀) = {B ≥ 0} ∩ box ⊆ {u = 0} — the merged wall.
*Proof:* at θ₀, B ≥ 0 ⟺ βu ≥ 0 ⟺ u ≤ 0 (β < 0); the box has
u ≥ 0; hence u = 0. ∎ All of D1 (−2u), D2 (−2u−t → −2u), D3
(−2u+tv′ → −2u), D4 (−2u) satisfy the hypotheses at θ₀; D9
(c(0) = 1) does NOT — by design (the T3 specimen).

**The θ₀ attainer census (twice-hand; the type labels per
the μ7 map: r = the number of tight polygon walls at the
μ2p-B termination point; the active set = the tight non-wall
entries):**

- **D1** (also D2 — identical at θ₀: A₀ = x₁−x₂, B₀ = −x₁−x₂−4,
  the cap x₃ ≤ 1): R(θ₀) = {u = 0} × v ∈ [−3, 0] (the cap
  t−v ≥ 0 at θ₀: v ≤ 0); the margin 0 attained on the WHOLE
  segment (B = 0 and x₁+2 = 0 on it); the μ2p-B terminations:
  the endpoints. (0, −3) = x = (−2,−2,−2): the zero-set {B,
  x₁+2, x₂+2, x₃+2}: **T1 corner** (r = 2: the merged wall +
  the bottom), active {B, x₃+2}. (0, 0) = x = (−2,−2,1): the
  zero-set {B, x₁+2, x₂+2, cap}: **T2 wall-rider** (r = 1: the
  merged wall), active {B, C(cap)}.
- **D3**: R(θ₀) = {u = 0} × v′ ∈ [0, 4] (no cap; the floor
  coincides with the box bottom at θ₀); the margin 0 on the
  whole segment; the terminations: (0, 0) = (−2,−2,−2): the
  zero-set {B, x₁+2, x₂+2, x₃+2, F}: **T1 corner**, active {B,
  F} (F ≡ the bottom wall at θ₀ — the coincidence); (0, 4) =
  (−2,−2,2): the zero-set {B, x₁+2, x₂+2, 2−x₃}: **T1
  corner** (r = 2: the merged wall + the top wall), active
  {B, 2−x₃}. BOTH endpoints corners.
- **D4** (registered, probe 27): the terminations T1 {B, F} at
  (−2,−2,−2) and T2 {B, G} at (−2,−2,0) — cited.
- **D9**: R(θ₀) = {u ≤ 1/2} × v′ ∈ [0, 4] — 2-D (NOT pinned:
  c(0) = 1); the margin m(θ₀) = 1/3 attained on the {B, x₁+2}
  ridge u = 1/3, v′ ∈ [1/3, 11/3], the μ2p-B terminations
  BOTH INTERIOR: (1/3, 1/3): the active set {B, x₁+2, x₃+2},
  r = 0 — **T3**; (1/3, 11/3): the active set {B, x₁+2,
  2−x₃}, r = 0 — **T3**. The first registered T3 θ₀ attainer.
  [Pass 2 on m(θ₀) = 1/3: min ≤ min(u, B) ≤ max_u min(1−2u, u)
  = 1/3, attained; the v′-entries only cut the ridge outside
  [1/3, 11/3].]

**Corollary (the T3 scoping).** In the quiet u-monotone class
(β < 0, c(0) = 0) T3 is UNREALIZABLE at θ₀: every attainer
rides the merged wall. The T3 stratum requires c(0) > 0 (the
non-quiet class — D9) or β = 0 (the tangency class — the
(λ11) apex port, NOT constructed this unit; queued with the
D9 evidence as the anchor).

## 2. The T2 firing law — the riding-entry t-structure
classification (twice-hand)

At the pinned wall the near-0 release is decided by
B|slice = βu + c(t) + (the t-couplings), β = −2:

**(a) THE T-FREE LAW (D1).** B|slice ≡ −2u at ALL t ⟹ R(t) =
{u = 0} × (the v-range, nonempty ∀t ∈ TS) at every t ⟹ the
margin min(B = 0, x₁+2 = 0, …) ≡ 0 EXACTLY, both sides: **the
frozen riding** — m ≡ 0 (the registered D1-4 table: margins ≡
0, dims (1,1,1,1,1); the T2 analog of the T1α quiet: both
closed forms carry the vanishing factor identically — here
the factor is the wall itself). The firing passes below
(registered: branch_B fires at depth 1, the leaf at depth 2).
[DATED PRECISION NOTE (2026-11-19, caught while building the
probe's full-trace machinery): the v-RANGE along the pinned
wall is cut by the x₂-trace wall at t ≠ 0 — at t > 0 the
x₂-wall trace forces v ≥ 0, so R(t) = {0} × [0, t]; at
t < 0 it is {0} × [−3, t]; at θ₀ {0} × [−3, 0]. The e51
fallback's F3 vert-set faces at t ∈ {1/4, 1/2} described the
SUPERSET {0} × [−3, t] (its region cons omitted the x₂-trace
cut — self-consistently with its own expectation); the
MARGIN faces are unaffected (any point violating the x₂ wall
has min ≤ x₂+2 < 0 ≤ the max — no inflation), and the frozen
riding law m ≡ 0 stands. The probe uses the full 6-wall
trace.]

**(b) THE CONSTANT-SHIFT LAW (D2) — the stratum flip + the
WALL-SPLIT RE-TIE.** B|slice = −2u−t: the region {u ≤ −t/2}
∩ {u ≥ 0}: DOWN (t < 0) the sliver {0 ≤ u ≤ |t|/2} opens —
the region passes THROUGH the wall (the registered dim flip
(2,2,1,None,None)); UP the region DIES (u ≤ −t/2 < 0:
empty; dims None) and the registered margin −t is the
probe-18/19-era DOMAIN-window value (the (λ29) dated
convention note; the region-window value is None — the
disambiguation is a machine face).
[Pass 2 on the up value: on the domain, min ≤ B = −2u−t ≤ −t
with equality attainable at u = 0, v ∈ [−1, 1+2t] (all other
mins ≥ −t there): m_domain = −t exactly.]
DOWN: the maximizer = the **{B, x₁+2} ridge** u = |t|/3 (the
balance −2u+|t| = u), the ridge value |t|/3 constant in v,
valid where the SPLIT wall does not cap: x₂+2 = u+tv =
|t|/3−|t|v ≥ |t|/3 ⟺ v ≤ 0, and x₃+2 = v+2 ≥ |t|/3 ⟺ v ≥
−2+|t|/3, and cap = 1−|t|−v ≥ |t|/3 ⟺ v ≤ 1−4|t|/3: the ridge
segment {u = |t|/3} × v ∈ [−2+|t|/3, 0]. **THE WALL-SPLIT
RE-TIE LAW (new):** the θ₀-doubled wall splits at t ≠ 0 (the
gap x₂+2 − (x₁+2) = tv); the ridge terminates exactly at the
SPLIT-VANISHING point v = 0 (the triple {B, x₁+2, x₂+2} —
the two separated walls re-tie with B where their gap
vanishes) and at the floor end (the triple {B, x₁+2, x₃+2} at
v = −2+|t|/3). Both terminations nonsingular (rank 3); the
margin = the ridge value = |t|/3 — **FIRST-ORDER FIRING**
(slope 1/3: the registered (1/6, 1/12) at t = −1/2, −1/4 ✓).
The T3-flavored detail (honest): the termination triples are
INTERIOR points of the t-slice polygon (no walls tight at
(|t|/3, 0)) — the release tie collapses to the MID-WALL θ₀
point (0,0), NOT to a μ2p-B θ₀ endpoint: the mid-wall release
is a genuinely new T2 sub-structure beyond the T1 endpoint
template (the six-cell D4 table organized releases by the
endpoints; D2's does not).

**(c) THE LINEAR-COUPLING LAW (D3) — the corner departures.**
B|slice = −2u+tv′: UP the region {0 ≤ u ≤ tv′/2} opens
toward the top: the {B, x₁+2} ridge u = tv′/3 (value tv′/3,
increasing in v′) terminates at the 2−x₃ entry: the balance
tv′/3 = 4−v′ ⟺ v′ = 12/(3+t): the INTERIOR departure triple
{B, x₁+2, 2−x₃} at (u, v′) = (4t/(3+t), 12/(3+t)) — the
T1γ pattern departing the TOP T1 corner (0,4) = (−2,−2,2):
**m = 4t/(3+t) FIRST-ORDER** (the registered 4/13, 4/7 ✓;
[pass 2: the μ3 Cramer N = 4t, D = 3+t ✓]). DOWN the region
pins back to the wall ({u = 0} × v′ ∈ [0,4]): the tent
candidates are all out-of-region (the B = u tie at u =
tv′/3 < 0; the B = v′ and B = 4−v′ ties out-of-range), the
margin = the corner evaluation at (0,0) = (−2,−2,−2):
min(tv′, 0, …) maximized at v′ = 0: **m = 0 quiet down** (the
corner-persistent T1α pattern: the evaluation carries the
vanishing tv′ factor at the floor corner).

**(d) THE SLAB LAW (D4) — CITED.** The doubly-moving rows
(F, G both t-dependent) give the registered six-cell
c₀-regime table ((λ20) closed forms; (λ23) gates; (λ25)
probe 27; the E50 fresh anchors): the T1 endpoint {B,F}
releases (T1γ/T1β/T1α/T1α′ per c₀) and the T2 endpoint {B,G}
releases (the depth-1 wall-clip m = J at c₀ = 0 vs the
order-2 rigidity −t² at c₀ = −2). Not re-derived; the
probe-33 faces cite the frozen S_TAB/AM_TAB via the E50
import.

**The T2 firing lemma (the assembly statement).** At a
k = 2 node whose θ₀ attainer rides the merged wall (the
pinned-wall class), the near-0 firing profile is the finite
max over: the ridge balances {B, x₁+2} (the value = the μ3
pair form), their termination triples (the wall-split
re-tie at the split-vanishing point; the entry ends), and
the corner evaluations — every candidate a μ2p-B nonsingular
point or a boundary evaluation, every closed form a (λ12)-
style jet-product of the t-structures above; the ORDER LAW
(μ3p) fixes the firing order from the numerator orders; the
feasibility gates (μ7 Part B/C) are the regime boundaries.
The four flavors (a)–(d) exhaust the registered evidence;
the lemma's proof steps are the d = 2 riding laws ((λ9)/
(λ10)) re-run verbatim on the restricted class — the two
extensions checked: the entries stay affine in the slice
coordinates with degree-≤2 t-dependence (μ1p), and the
moving walls enter only through the split-gap tv (an affine
moving wall — the κ-sandwich class, already accommodated).

## 3. The T3 firing law and the D9 specimen (twice-hand)

**The law (the assembly statement).** At a T3 node (the θ₀
attainer interior, r = 0, the active set a nonsingular
(k+1)-tie), m(t) = the capped max of the μ3 Cramer values
v_i(t) = N_i(t)/D_i(t) of the finitely many interior tie
systems + the boundary evaluations; the firing order is the
numerator order: N_i(0) ≠ 0 (the non-quiet baseline m(θ₀) =
v* > 0) ⟹ first-order movement unless every winning numerator
is t-stationary; the tangency stratum (N vanishing to order
2) ⟹ silent — the (λ11) apex classification ported verbatim
on the PROVED μ3p spine. The caps: the μ2p candidate set +
the feasibility gates.

**The D9 specimen (NEW; the minimal constant class extension
of D3-floor: B ← B+1).** At θ₀: the attainer pair = the two
T3 triples {B, x₁+2, x₃+2} at (1/3, 1/3) and {B, x₁+2,
2−x₃} at (1/3, 11/3), m(θ₀) = 1/3 (pass 2 above). The Cramer
forms:
- {B, x₁+2, x₃+2}: v = u = v′; B: −2v+tv+1 = v ⟹ **v₁(t) =
  1/(3−t)** (N = 1, D = 3−t).
- {B, x₁+2, 2−x₃}: v = u, v′ = 4−v; B: −2v+t(4−v)+1 = v ⟹
  **v₂(t) = (1+4t)/(3+t)** (N = 1+4t, D = 3+t).
Feasibility at the candidates [DATED CORRECTION — the E51
fallback pre-run design-catch, 2026-11-19: the original
blanket claim "the floor v′ ≥ t holds on TS" for BOTH
candidates was WRONG; the feasibility is GATED per
candidate]: the WINNER triple is feasible at every grid t;
the LOSER is gated — the v₂ candidate leaves the box at
t ≤ −1/4 (v₂ = (1+4t)/(3+t) < 0: out-of-box; the gate
boundary t = −1/4 lies EXACTLY on the grid, where v₂ = 0
degenerates to the corner value) and the v₁ candidate falls
below the floor at t > (3−√5)/2 ≈ 0.382 (F = v₁−t < 0;
the boundary lies BETWEEN the grid points 1/4 and 1/2) —
on the grid: infeasible exactly at t = −1/2 (v₂) and
t = +1/2 (v₁). The margin max is over the FEASIBLE
candidates; the μ7 gate law (the gates ARE the regime
boundaries) is thereby machine-realized on D9.
[Pass 2 on the ridge: the {B, x₁+2} ridge u = (1+tv′)/3,
value (1+tv′)/3, terminates at v′ = v₁-end (the x₃+2 entry:
(1+tv′)/3 = v′ ⟺ v′ = 1/(3−t) = v₁) and at the 2−x₃ end
((1+tv′)/3 = 4−v′ ⟺ v′(3+t) = 11 ⟺ v′ = 11/(3+t), value
(1+4t)/(3+t) = v₂ ✓ the two triples ARE the ridge
terminations.] The margin table (the max of the two, the
corners ≤ 0... the corner values: at the region corners
min ≤ 0 — machine-checked):
  t:    −1/2   −1/4    0     1/4    1/2
  m:    2/7    4/13   1/3   8/13   6/7
  [m(t) = max(1/(3−t), (1+4t)/(3+t)): at t = −1/2:
  max(2/7, −1/5) = 2/7; −1/4: max(4/13, 0) = 4/13; 1/4:
  max(4/11, 8/13) = 8/13; 1/2: max(2/5, 6/7) = 6/7.]
**FIRES FIRST-ORDER BOTH SIDES** with asymmetric slopes
(down: d/dt[1/(3−t)]|₀ = 1/9 via the x₃+2 triple; up:
d/dt[(1+4t)/(3+t)]|₀ = 11/9 via the 2−x₃ triple): the
side-selects between the two T3 triples — the interior
analog of the corner dichotomy. The W-jump reading: m(θ₀) =
1/3 > 0 is the base level; the firing = the first-order
MOVEMENT (the non-quiet node's firing question). The
tangency stratum (the silent T3) is NOT realized by D9 (both
numerators non-stationary); it stays the (λ11) port with the
D9 machinery as the proved spine's machine anchor.

## 4. The machine faces (the registration plan)

Probe 33 (m007_sidefree_probe33.py), fresh code in the E50
pattern (raw parametrizations, exact Fractions, the frozen
tables imported read-only where they exist):

- **P33-1 [the pinned-wall census]** (D1, D2, D3, D4, D9 ×
  the five t): B|slice's u-coefficient == −2 (D9: the
  constant c(0) == 1) [5×5 = 25]; R(θ₀) ⊆ {u = 0} (the D1–D4
  cells: the region vertex enumeration pins the wall) [4];
  the θ₀ attainer censuses: the zero-sets at the termination
  points (D1: {B,x₁+2,x₂+2,x₃+2} / {B,x₁+2,x₂+2,C}; D2
  identical; D3: +F / +2−x₃; D9: the two interior triples'
  active sets + r = 0) [~16]; the D9 m(θ₀) = 1/3 + the ridge
  [3].
- **P33-2 [the T2 release tables]** (the 15 nonzero-side
  cells): D1: m ≡ 0 at all five t + the region = the pinned
  wall at every t (the frozen riding) [~10]; D2: down m =
  |t|/3 vs the frozen probe-19 values (1/6, 1/12) + the
  ridge segment + the two termination triples' active sets +
  the split-vanishing point v = 0 [~14]; D2 up: the region
  empty (dims None ✓ frozen) + the domain-window −t (the era
  convention) + the region-window None (the disambiguation)
  [~8]; D3: up m = 4t/(3+t) vs the frozen (4/13, 4/7) + the
  departure triple's point + the Cramer N = 4t, D = 3+t +
  down m = 0 + the corner-evaluation census [~14].
- **P33-3 [the D9 T3 table]**: the margin table (2/7, 4/13,
  1/3, 8/13, 6/7) vs the fresh machinery [5]; the two Cramer
  forms (N/D at every t) [10]; the max-selection census (the
  winner per side: v₁ down, v₂ up) [4]; the first-order
  slopes (1/9, 11/9) [2]; the feasibility gates (the region
  + the floor + the walls at the candidates, per t) [~12];
  the corner values ≤ 0 [10]; the attainer census (r = 0 at
  both triples) [4].
- **P33-4 [the cited D4 anchors]**: the E50-import S_TAB/
  AM_TAB rows at the (λ20) closed forms (the six-cell table's
  values re-cited, NOT re-derived) [~12].
- **P33-5 [the census composites]**: the pinned-wall theorem
  verdicts (T1/T2-only at D1–D4 θ₀; T3 only at D9) [~8];
  the firing verdicts (D1 frozen-quiet; D2 down-fires/up-dies;
  D3 up-fires/down-quiet; D9 fires both) [~8].

Count plan: ~180 (the static audit at code-write time
governs; the probe-29/32 precedent: the recount from the
written loops is the registration contract).

## 5. The twice-hand record + honest scope

Passes 1–2 agree on every load-bearing item: the pinned-wall
theorem (both passes: the βu ≥ 0 ⟺ u ≤ 0 pin); the D1 frozen
riding (both: B|slice ≡ −2u ⟹ m ≡ 0); the D2 up −t (both:
min ≤ B ≤ −t, attainable); the D2 down ridge + the re-tie
terminations (both: u = |t|/3; the v ≤ 0 split constraint;
the v = 0 and v = −2+|t|/3 ends); the D3 up departure (both:
v′ = 12/(3+t), m = 4t/(3+t), N = 4t, D = 3+t); the D3 down
corner evaluation (both: m = 0 at (0,0)); the D9 baseline
(both: m(θ₀) = 1/3 via min ≤ min(u, B) ≤ 1/3); the D9
Cramer forms (both passes: v₁ = 1/(3−t), v₂ = (1+4t)/(3+t))
and the ridge-termination identification. Every registered
target value (the frozen probe-18/19/20 tables) checked
first-hand: D1 (0,0,0,0,0); D2 (1/6, 1/12, 0, −1/4, −1/2)
with dims (2,2,1,None,None); D3 (0, 0, 0, 4/13, 4/7) with
dims (0,0,1,2,2) — all quoted from the probe output files,
verified by grep this window.

Scope (honest): (i) the k = 2 nodes only — the deeper walk
structure of D1/D2/D3/D9 (branch_B, the leaves) is NOT
re-registered (probe 18/19/20 own the D1–D3 rows; D9's
walk is out of scope entirely — only its branch_A node);
(ii) the D4 rows are cited, not re-derived; (iii) the
tangency T3 stratum (the silent flavor) is NOT constructed —
the (λ11) port is cited on the proved μ3p spine with D9 as
the non-tangent anchor; the tangency construction stays
QUEUED; (iv) the T2 lemma's exhaustiveness claim is over
the REGISTERED flavor list (a)–(d) — the classification of
ALL degree-≤2 t-structures on the pinned wall (the
general (β, c, the split-direction φ) taxonomy) is stated as
the next draft's target, NOT claimed proved here; (v) GAP B
untouched.
