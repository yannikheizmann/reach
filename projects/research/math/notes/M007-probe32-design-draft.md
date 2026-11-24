# M007 probe 32 — DESIGN DRAFT (the (r2) all-leaves-kept-min-≤0 unit, (λ31))

Status: DESIGN (passes 1–2 complete; registration after the
second hand; NO machine run before registration). Date:
2026-11-19.

[DATED POST-RUN NOTE (2026-11-19): probe 32 run 1 ALL PASS
657/657, first-run clean (the count supersession in §5
below, dated pre-run). The (r2) unit is machine-registered;
addendum 22 (λ31) in M007-wall-taxonomy.md is the standing
record. E49 returned NO TEXT (the fourth silent death); the
main-agent fallback e49_recompute v3 859/859 ALL PASS is
the second hand (the e48 pattern).]

## 0. The question and the answer

The (λ24) Part D residue (r2), the LAST OPEN T1-assembly
residue ((r1) CLOSED (λ29); (r3) CLOSED (λ30); (r0) the
tangent triple a standing named exception): in the
T1-assembly route (iii) — a box-wall-hosted k = 1 child C
with V = t_C(θ₀) = 0, quiet on a demanded side σ — the
(c1′) window route is correctly unavailable (it needs
V > 0), so the route passes to the LEAF TRICHOTOMY (Lemma
λ/(λ4) PROVED at d = 2; the (λ15)(c2) vertex variant at
d = 3): the leaf's θ₀ value is its kept-min (the
co-vanishing slacks dropped, value-based at k = 0) and the
side re-binding forces the W-jump UNLESS PINNED-INERT. The
trichotomy PRESUMES a leaf with β* > 0 to bite on. (λ24):
"the all-leaves-kept-min-≤0 configuration unexamined (no
machine specimen)" — if EVERY leaf had kept-min ≤ 0, no
leaf could W-jump (nothing positive to jump from) and the
route would supply NOTHING: the side silent at depth ≤ 2, a
genuine counterexample shape for the T1-assembly theorem's
conclusion.

THE ANSWER (this unit): the configuration is UNREALIZABLE,
by three elementary structure laws (Q1′ cited, Q2 cited
with a dated (V0)-note, Q3 new), and the route (iii) is
COMPLETED by porting the (λ26) Part B step-(4) exclusion to
HOSTED parents (the stay-hosted lemma's matrix-entry
extension + a finite-exception refinement + the pinch-pair
squeeze). The (r2) residue DISSOLVES as an assembly threat:

  * Q1′ (cited, the k ≤ 1 dim↔margin-sign trichotomy —
    case-free, the (λ20) Part A(a3) census, used in I4(1)
    and I4-d3(1)): a k = 1 child ALIVE at θ₀ with V = 0 has
    dim R_C(θ₀) = 0 — the region is the single attainer
    point p*. (The trichotomy: dim 1 ⟹ t(θ₀) > 0. The
    contrapositive plus aliveness. The hand confirmation:
    on a nondegenerate region the kept-min g ≡ 0 (0 ≤ g ≤
    max g = V = 0 pointwise); the zero-set of g is the
    union of the kept entries' slice-zero-sets; a kept
    entry is ≢ 0 on the θ₀ slice (else line-level
    dropped), so its zero-set is a single point; finitely
    many points cannot cover an interval.)
  * Q2 (cited, (λ26) Part B step-(4) preamble — with the
    DATED NOTE that the preamble never uses (V0)): at a
    k = 0 leaf L of C whose θ₀ point is p*, every entry
    vanishing at p* drops (value-based), every kept-at-C
    entry is ≥ 0 at p* (the attainer), so every remaining
    leaf-kept value is > 0 — β* = c ∈ (0, ∞); the box
    guarantees ≥ 3 strictly-positive wall slacks at any box
    point (per coordinate at most one of x_i+2, 2−x_i
    vanishes), so the kept list is nonempty and β* ≠ 0
    always. Symmetrically a leaf whose point lies OUTSIDE
    R_C(θ₀) has some kept entry < 0 there (a wall if
    outside the box; a kept matrix entry if in-box; never
    the pin, whose value is 0 at its own solve) — β* < 0,
    DEAD at θ₀. THE LEAF β* DICHOTOMY: β* > 0 ⟺ the leaf
    point ∈ R_C(θ₀); β* < 0 otherwise; β* = 0 NEVER.
  * Q3 (new, elementary): with V = 0 the kept-min at p* is
    0, attained by some KEPT entry e_b; e_b ≢ 0 on the θ₀
    slice (keptness) and e_b(p*) = 0, so its slice-
    restriction is affine with a zero — NONZERO restricted
    slope: an ACTIVE exists at the attainer, and the
    three-pin solve {e_N, e_C, e_b} has solution SET
    {p*} (the slice ∩ the e_b-hypersurface), which forces
    rank 3 (rank 2 + consistency would give a line of
    solutions): the boundary-pin leaf is automatically
    GENUINE, never the (λ30) degenerate fallback. So a
    β* > 0 ACTIVE-PIN leaf ALWAYS EXISTS: the
    all-leaves-kept-min-≤0 configuration is UNREALIZABLE in
    the assembly scope.
  * THE HOSTED EXCLUSION PORT (the unit's main new proof,
    §3): the (λ26) step-(4) exclusion — "all co-entries ≡ 0
    at the moving leaf point on a one-sided interval
    contradicts the parent's flip" — was PROVED under (V0)
    (not-hosted). This unit ports it to HOSTED parents:
    (a) the (λ29) stay-hosted lemma extended from box
    slacks to MATRIX entries (the same polynomial-identity
    argument, degree ≤ 6 instead of ≤ 4); (b) a
    finite-exception refinement (a θ₀-kept entry can be
    line-level ≡ 0 on L_t only at finitely many t, never
    on a one-sided interval); (c) the pinch-pair squeeze at
    a non-exceptional flip point (R_C(t_f) = {z_e(t_f)},
    dim 0, contradicting the flip). Conclusion: under a
    FLIPPING hosted parent the boundary-pin leaf CANNOT be
    pinned-inert-quiet; by the (λ26) finiteness+rationality
    argument some co-entry re-binds and the leaf FIRES AT
    DEPTH 2 with infinite one-sided slope (or dies). THE
    ROUTE (iii) IS CLOSED-IN-SCOPE.

The machine faces (probe 32): the Q1′ θ₀ census (every
registered alive V = 0 child has dim(θ₀) = 0 — the frozen
p22 tables, the probe-29 D6 tables, the probe-30 D7 rows;
the D8-{A,E1} V = 1 contrast with dim(θ₀) = 1); the
THIRD-PIN LEAF CENSUS at the shared {B,F} θ₀ node and at
the D8-{A,E1} θ₀ node — every available pin enumerated with
its solve verdict, point, in/out verdict, kept list and β*
(the dichotomy + the all-≤0 ABSENCE, machine-registered
for the first time); the QUIET-FLIP INSTANCE COMPOSITE (the
D4-{B,F} c₀ = 0 chain and the D6-{B,F} c₀ ∈ {2, 0} chains:
hosted, V = 0, margin second-order-quiet, dim 0 → 1 —
THE FLIP — and the depth-2 leaf firing BOTH SIDES via the
closed forms), with the D7 c₀-map (the parent first-order
at c₀ ≠ 0, the frozen no-demand cell at c₀ = 0 = the (λ30)
Specimen A) and the D6-{B,G} NOT-HOSTED contrast (the
(λ26) PROVED route; the both-sided quiet-flip flavor (iii)
and the FROZEN flavor (iv)).

## 1. THE FIRING-CRITERION RECONCILIATION (dated
clarification; no registered value touched)

Design-time necessity: the record uses "firing/quiet" in
two senses that must be disambiguated before the (r2)
verdict structure is written.

  * THE ASSEMBLY SENSE (the T1 theorem's conclusion, the
    (λ24) Part E six-cell table): "a firing occurs at N or
    at depth ≤ 2" — a firing is ANY of: a first-order
    margin departure with NONZERO slope (finite: "N fires
    first-order (2+c₀)/3"), an infinite-slope jump (the
    W-jump/vacuity-jump), or a death (the sign-flip/dim
    flip to None). "Quiet-or-silent" = o(t) or ≡ 0.
  * THE SWALLOW SENSE ((λ27)/(λ29)/(λ30), the leaf
    trichotomy's arm): "the leaf fires" = the W-jump
    (β* > 0 collapsing to O(t): divergence) or a death;
    "quiet" = the W-jump SWALLOWED (the pinned-inert or
    smooth cases: m = 2−t has a first-order departure and
    is QUIET in this sense).

Both usages are internally consistent; the (λ28) flavor
(iv) phrase "the child fires FIRST-ORDER on both sides via
the SMOOTH flavor (m₁ = 2−2t up / 2+t down, ratios (1,1,2,2)
bounded and nonzero)" is the ASSEMBLY sense (a demanded-side
first-order departure counts); the (λ30) "ALL-QUIET-CHAIN
composite (no node fires)" is the SWALLOW sense (no
W-jump, no death — the smooth row m = 2−t quiet). DATED
CLARIFICATION: these are different notions under one word;
the (λ31) verdicts below name the sense explicitly
("fires-W" = the swallow sense; "fires-assembly" = either).
The (r2) route needs only the SWALLOW sense at the leaf
(the W-jump is what the trichotomy supplies), and the
assembly conclusion follows a fortiori (a W-jump is an
assembly firing; a death is; and a first-order smooth
departure is — so the route's leaf firing covers the
conclusion in every arm).

SECOND DATED CLARIFICATION (an erratum in prose, no
registered value touched): the (λ28) Part C five-flavor
census, flavor (ii) "rigid ONE-SIDED: β = 0, α > 0 + the
co-kill — the {B,F} up rows (D4 and D6, c₀ ∈ {2, 0})": read
as a per-family assignment this MISFILES the D4-{B,F} c₀ = 2
up row. The frozen anchor NFM_TAB[2] = (None, None, 0,
3/16, 5/12) gives m = (2t+t²)/3 — β = 2/3 ≠ 0 — flavor (i)
FIRST-ORDER one-sided (the parenthetical's own β = 0
requirement excludes it). The correct enumeration: the
rigid-one-sided {B,F} rows are D4 c₀ = 0 (JF = t²) and D6
c₀ ∈ {2, 0} (J6 = (1+c₀)t², even); the D4 c₀ = 2 up row
belongs to flavor (i). Caught at design time, first-hand
against the frozen table; registered here as a dated
clarification.

## 2. The laws (hand, PROVED; the addendum-22 registration)

**LAW Q1′ (the V = 0 point-collapse; CITED).** A k = 1 walk
child C of the clean one-parameter d = 3 class, alive at θ₀
(R_C(θ₀) ≠ ∅), with V = t_C(θ₀) = 0, has R_C(θ₀) = {p*}
(dim 0). Proof: the k ≤ 1 dim↔margin-sign trichotomy
(case-free, matrix included — the (λ20) Part A(a3) census;
used verbatim in I4(1) at d = 2 and I4-d3(1) at d = 3):
dim 1 at θ₀ ⟹ t(θ₀) > 0. Second hand (elementary, direct):
on a nondegenerate region every kept entry is ≥ 0 (the
walls by the box, the matrix by the region), so the
kept-min g satisfies 0 ≤ g ≤ V = 0 pointwise — g ≡ 0; the
zero-set of g is covered by the kept entries' zero-sets;
each kept entry is affine and ≢ 0 on the θ₀ slice (an
entry ≡ 0 on the per-t slice is line-level DROPPED, the
registered k = 1 convention), so its zero-set is a single
point; a finite union of points cannot cover an interval. ∎

**LAW Q2 (the leaf β* dichotomy; CITED + a dated note).**
At a k = 0 leaf L of C (a third-pin solve on the θ₀
slice): if p_L ∈ R_C(θ₀) then β*_L ∈ (0, ∞); if p_L ∉
R_C(θ₀) then β*_L < 0 (L dead at θ₀); β*_L = 0 never.
Proof: the (λ26) Part B step-(4) preamble verbatim ("every
entry vanishing at w*₀ drops (value-based); the kept
entries are strictly positive; the box guarantees ≥ 3
nonvanishing slacks at any point; the kept list is
nonempty and m₁(θ₀) = c ∈ (0, ∞)"). DATED NOTE: the
preamble's argument never uses (V0) — the drops are
value-based, the positivity is the attainer property (all
kept-at-C entries ≥ 0 at p*), and the ≥ 3 slacks fact is
pure box geometry — so the preamble applies verbatim at
HOSTED parents (the hosting wall's value at p* is 0: it
drops like every other vanishing entry). Outside: a leaf
point off the box has a wall < 0 (kept, ≠ 0, not the pin
— the pin's value is 0 at its own solve); a leaf point
in-box but outside the region has a kept-at-C matrix entry
< 0 there (the region is exactly where they are all ≥ 0),
not the pin; either way some leaf-kept value is < 0 and
β* < 0. β* = 0 never: the kept list is nonempty (≥ 1
strictly-positive wall at any box point) and every kept
value is ≠ 0 by the drop rule; the min of nonzero values
is nonzero. ∎

**LAW Q3 (the active-at-attainer supply; NEW).** With
V = 0: some kept entry e_b vanishes at p* (the kept-min is
attained); e_b is affine ≢ 0 on the θ₀ slice with a zero
at p*, hence has NONZERO restricted slope there (zero
slope + value 0 is ≡ 0, dropped); the leaf obtained by
stacking e_b exists, has θ₀ point exactly p* ∈ R_C(θ₀),
and is GENUINE (rank 3): the solution set of the three
pins at θ₀ is L_{θ₀} ∩ {e_b = 0} = {p*} (the slice-zero of
e_b is the single point p*), and rank 2 with consistency
would make the solution set a line. By Q2, β* > 0. So a
β* > 0 active-pin leaf always exists; the
all-leaves-kept-min-≤0 configuration is UNREALIZABLE. ∎

(Two scope notes. (i) The degenerate-pin leaves — a third
pin line-level ≡ 0 on the θ₀ slice — are NOT boundary-pin
leaves; they register the PARENT's θ₀ node by the (λ30)
DATED DEGENERATE-PIN FALLBACK convention and are censused
as such below. (ii) Q3's e_b may be a WALL (all matrix
entries > 0 at p*): a kept wall vanishing at p* with
nonzero restricted slope is equally stackable — the (λ26)
statement's "(in the actives-free single-point case) any
closing wall slack" arm; the census below realizes both
arms.)

## 3. THE HOSTED EXCLUSION PORT (PROVED, elementary; the
route-(iii) completion)

**SETTING.** C a hosted k = 1 child, alive at θ₀, V = 0,
on a side σ where C FLIPS (dim R_C(σt) ≠ 0 arbitrarily
near — the child-trace supply). Let e_b be Q3's active,
L = the boundary-pin leaf, z_e(t) its moving Cramer point,
c = β*_L > 0. The (λ26) step-(4) engine: if some co-entry
(entry vanishing at p*, other than the three pins —
INCLUDING the hosting wall(s)) has value ≢ 0 at z_e(t) on
a one-sided interval, the leaf fires with infinite
one-sided slope (m₁(t) ≤ r(t) → 0 vs c > 0; the
finiteness+rationality argument verbatim). The only
remaining arm: ALL co-entries ≡ 0 at z_e(t) on a one-sided
interval (0, δ) — the pinned-inert leaf under a flipping
hosted parent. The (λ26) exclusion was proved under (V0);
the port:

**(a) The stay-hosted lemma, matrix-entry extension.** The
(λ29) Part B lemma ("s ≡ 0 on L_{σt} for all small t of
one sign ⟹ s ≡ 0 on L_t for all small |t|") extends from
box slacks (∇s constant) to MATRIX entries e' = a(t)·x +
b(t) with a, b polynomial of degree ≤ 2 (the clean class,
μ1p): condition (a) becomes a(t)·d(t) = 0 with d(t) =
g₁(t) × g₂(t) (degree ≤ 2 + 4 = 6), condition (b) the
cleared Cramer identity (degree ≤ 2 + 4 + 4 ≤ 10); both
polynomial, uncountably many one-sided roots ⟹ identically
zero ⟹ the conditions hold at t = 0 ⟹ e' ≡ 0 on L_{θ₀}.

**(b) The finite-exception refinement.** For a θ₀-KEPT
entry e' (≢ 0 on L_{θ₀}) the set of t with e' ≡ 0 on L_t is
FINITE in any bounded interval: it is the common zero set
of the two polynomials above; if either is ≢ 0 its zero
set is finite, and both ≡ 0 would make e' ≡ 0 on L_{θ₀}
(contradiction). Hence: there is a one-sided interval
(0, δ₀) on which EVERY θ₀-kept entry is ≢ 0 on L_t for all
t ∈ (0, δ₀) (shrink past the finite union of the finitely
many entries' exception sets; note they cannot accumulate
at 0). Likewise the θ₀-restricted slopes (rational in t,
nonzero at 0 by the kept-vanishing argument) are nonzero
on (0, δ₁); and the flip points supplied by the
child-trace demand are arbitrarily near, so there is a
flip point t_f ∈ (0, min(δ, δ₀, δ₁)) that is NON-EXCEPTIONAL
for every θ₀-kept entry.

**(c) The pinch-pair squeeze at t_f.** At θ₀ the region
{p*} is pinched: by the (λ26) collapse taxonomy (the (V0)
appearances replaced by KEPTNESS throughout — a wall or
matrix entry with zero restricted slope and value 0 at the
attainer is ≡ 0 on the θ₀ slice, hence dropped, hence not
a closer), there are a LEFT closer λ and a RIGHT closer
e* among the θ₀-kept entries — entries vanishing at p*
with opposite-sign nonzero restricted slopes, bracketing
the region to the single point. At t_f: λ and e* are kept
(b), have nonzero restricted slopes (b), and — being
co-entries — are ≡ 0 at z_e(t) on (0, δ) ∋ t_f, so each
one's zero crosses L_{t_f} exactly at z_e(t_f): both
positions equal u_e(t_f), the z_e(t_f)-position on
L_{t_f}. Now any x ∈ R_C(t_f): x ∈ L_{t_f} ∩ box with all
kept-at-C(t_f) entries ≥ 0 at x; λ and e* are kept at
t_f, so λ(x) ≥ 0 places x's position ≥ u_e(t_f) (λ's
positive slope) and e*(x) ≥ 0 places it ≤ u_e(t_f) (e*'s
negative slope) — x = z_e(t_f). So R_C(t_f) = {z_e(t_f)}:
dim R_C(t_f) = 0, contradicting the flip at t_f. ∎

**CONCLUSION (the route-(iii) completion).** On a demanded
side of a hosted V = 0 child: if C fires (first-order,
jump, or death) the demand is met at depth 1; else C is
quiet — and then C flips or not. If C does not flip, the
child-trace supply picks a different child (the demand is
a property of the traced child); if C flips and is quiet
(the (r2) configuration), Q3's leaf L fires at depth 2
(the port excludes pinned-inert-quiet; the (λ26) engine
supplies the W-jump or the death). The vacuous-pin arm
(the leaf's pin ≡ 0 on the θ₀ slice) never arises for the
Q3 leaf (Q3: automatically genuine); the (λ30) P4
localization covers the pinned-inert leaves that DO occur
(those pin other entries): they sit under non-flip
parents, where nothing is demanded. THE (r2) RESIDUE
DISSOLVES: no unexamined configuration remains in the
assembly scope.

(Honest scope: the port is for the clean one-parameter d = 3
class (the degree bounds are the class's); the demand logic
is the (λ24) child-trace supply (the tangent-triple (r0)
exception stands); the death-side handling is (λ24)'s
("death sides exception-free"); no claim beyond the
registered families for the machine census.)

## 4. The twice-hand tables (pass 1 + the columnar pass 2;
the values below are the SHARED hand results)

### T1 — the {B,F} θ₀ node (c₀-FREE; shared by D4, D6, D7)

The pins B, F: x₃ = t−2 (at θ₀ x₃ = −2) and x₁+x₂ = −4+J,
J(0) = 0. Param p := x₁+2; x₂ = −2−p+J; on the slice
x₂+2 = J−p. The θ₀ slice ∩ box: p ∈ [0, 4] ∩ [J−4, J] = {0}
— THE BOX PINCHES THE SLICE TO THE VERTEX: S₀ = {(−2,−2,−2)}
(the (λ26) case-(C) geometry: both closing walls x₁+2
(increasing, slope 1) and x₂+2 (decreasing, slope −1), plus
the matrix active A = 2p−J (slope 2, also vanishing at
p* = 0)). The kept list at the node (x₃+2 ≡ 0 on the slice
— line-level DROPPED, the face-hosting wall): {A = 2p−J,
G (family form; at θ₀ G = 2 for ALL THREE families: D4/D6
G = −x₃−t, D7 G = 2−t), x₁+2 = p, x₂+2 = J−p, 2−x₁ = 4−p,
2−x₂ = 4+p, 2−x₃ = 4}. The region at θ₀ = {p = 0} ∩
{A ≥ 0, G ≥ 0, walls ≥ 0} = {p*}; **V = min(0, 2, 0, 0,
4, 4, 4) = 0; dim 0** (Q1′ ✓). The vanishing KEPT entries
at p*: {A, x₁+2, x₂+2} (Q3's actives; the hosting x₃+2
dropped; B, F pinned).

### T2 — the third-pin census at {B,F} (8 available pins;
the dets are of {∇pin, ∇B, ∇F}, ∇B = (−1,−1,0), ∇F =
(0,0,1))

| pin | det/rank | θ₀ point | verdict | leaf kept (post-drop) | β* |
|-----|----------|----------|---------|------------------------|----|
| A | −2 (rank 3) | (−2,−2,−2) | GENUINE, in-region | {G=2, 2−x₁=4, 2−x₂=4, 2−x₃=4} | **2** |
| G | rank 2, inconsistent (x₃=0 vs x₃=−2; D7: G ≡ 2 const) | — | NO-SOLVE | — | — |
| x₁+2 | −1 | (−2,−2,−2) | GENUINE, in-region | {G=2, 2−x₁=4, 2−x₂=4, 2−x₃=4} | **2** |
| x₂+2 | +1 | (−2,−2,−2) | GENUINE, in-region | {G=2, 2−x₁=4, 2−x₂=4, 2−x₃=4} | **2** |
| x₃+2 | rank 2 (∇ ∥ ∇F), ≡ 0 on the slice | — | DEGENERATE (the (λ30) fallback; at t ≠ 0: D4/D6 inconsistent, D7 rank-2 degenerate at EVERY t — D7's F IS x₃+2) | — | — |
| 2−x₁ | +1 | (2,−6,−2) | GENUINE, outside-box | {A=8, G=2, x₁+2=4, x₂+2=−4, 2−x₂=8, 2−x₃=4} | **−4** |
| 2−x₂ | −1 | (−6,2,−2) | GENUINE, outside-box | {A=−8, G=2, x₁+2=−4, x₂+2=4, 2−x₁=8, 2−x₃=4} | **−8** |
| 2−x₃ | rank 2, inconsistent (x₃=2 vs x₃=−2) | — | NO-SOLVE | — | — |

CENSUS VERDICT: 3 genuine in-region leaves (β* = 2 > 0,
active pins — the Q3 supply, threefold), 2 genuine outside
leaves (β* ∈ {−4, −8} < 0, dead at θ₀), 1 degenerate fallback,
2 no-solves. **NO alive leaf with β* ≤ 0: the all-≤0
configuration ABSENT** (Q2's dichotomy, machine face).

[DATED CORRECTION (2026-11-19, design-catch #24 — caught by
the E49 fallback machine audit pre-registration, the (λ29)
23rd-catch precedent): the original T2 outside rows read
2−x₁ kept {…, 2−x₂=10, …} β* = −4 and 2−x₂ kept {…,
x₁+2=−4, …} β* = −4 — BOTH WRONG. At the 2−x₂ pin leaf
point (−6,2,−2) the KEPT entry A = x₁−x₂ = −8 is negative
and BINDS (2−x₁ = 8, not 10): β* = −8, not −4; at the
2−x₁ point (2,−6,−2), 2−x₂ = 8 (not 10) with β* = −4 via
x₂+2 = −4 (A = +8 kept, non-binding) — that row's β* was
right, its kept list wrong. Both leaves remain outside-dead;
the dichotomy and the all-≤0 absence are UNAFFECTED.
Machine-verified: math/e49_recompute.py v3 F-2 (per-pin kept
dicts, 859/859 PASS).]**

### T3 — the D8-{A,E1} θ₀ census (the V > 0 contrast; the
edge child; E1 = x₁+2)

The pins A (x₁ = x₂), E1 (x₁ = −2): the FIXED edge
{(−2,−2,x₃)}, w := x₃+2 ∈ [0,4]. The kept at the node: B
≡ 0 on the θ₀ slice (the MATRIX VACUITY — dropped
line-level), x₂+2 ≡ 0 (dropped, the edge-hosting wall);
kept {F = w−t, G = 2−w−t (θ₀: F = w, G = 2−w), x₃+2 = w,
2−x₃ = 4−w, 2−x₁ = 2−x₂ = 4}. The region at θ₀ = [0,2];
**V = the tent at w* = 1: min(1, 1, 1, 3, 4, 4) = 1 > 0;
dim 1** (the k ≤ 1 trichotomy's other arm, machine face).

| pin | det/rank | θ₀ point | verdict | leaf kept | β* |
|-----|----------|----------|---------|-----------|----|
| B | rank 2 (∇B = (−1,−1,0)), ≡ 0 on the slice | — | DEGENERATE (the (λ30) Specimen-B fallback) | — | — |
| F | +1 | w=0: (−2,−2,−2) | GENUINE, in-region (the region end) | {G=2, 2−x₃=4, 4, 4} (x₃+2 = 0 drops) | **2** |
| G | −1 | w=2: (−2,−2,0) | GENUINE, in-region (the other end) | {F=2, x₃+2=2, 2−x₃=2, 4, 4} | **2** |
| x₃+2 | +1 | w=0: (−2,−2,−2) | GENUINE, in-region — **the NEW wall-pin leaf** (same θ₀ point as L_F, different pin) | {G=2, 2−x₃=4, 4, 4} (F = 0 drops) | **2** |
| x₂+2 | rank 2, ≡ 0 on the edge | — | DEGENERATE (the fallback) | — | — |
| 2−x₁ | rank 2, inconsistent (x₁ = 2 vs −2) | — | NO-SOLVE | — | — |
| 2−x₂ | rank 2, inconsistent | — | NO-SOLVE | — | — |
| 2−x₃ | −1 | w=4: (−2,−2,2) | GENUINE, outside-region (G = −2 < 0) | {F=4, G=−2, x₃+2=4, 4, 4} | **−2** |

CENSUS VERDICT: 3 genuine in-region (β* = 2), 1 genuine
outside (β* = −2, dead), 2 degenerate fallbacks, 2
no-solves. The dichotomy ✓; the all-≤0 configuration
ABSENT ✓. (SCOPE: the {A,E1,x₃+2} leaf is NEW this unit —
the (λ30) census registered L_B/L_F/L_G only; its θ₀ node
is registered here; NO side claim.)

### T4 — the quiet-flip instance chains (the (r2) route's
machine faces; all rows anchored to the frozen/registered
tables)

**(a) D4-{B,F} c₀ = 0 — THE PRIMARY INSTANCE.** JF =
t(t+c₀) = t². The parent: dom p ∈ [0, JF]; the region
[JF/2, JF]; the (A, x₂+2)-tent at 2JF/3 → **m = JF/3 =
t²/3** (caps: G = 2−2t ≥ 1, x₁+2 = 2JF/3 > JF/3, 2−x₂ =
4−JF/3 > 3); margins (None, None, 0, 1/48, 1/12); dims
(None, None, 0, 1, 1) — up: **THE QUIET FLIP** (m/t = t/3
→ 0: second-order, no first-order firing; dim 0 → 1);
down: the box exit (x₃ = t−2 < −2) — the death flip 0 →
None. == the frozen NFM_TAB[0]/NFDIM[0] ✓. The child
{A,B,F}: the point (−2+JF/2, −2+JF/2, t−2); kept {G =
2−2t, x₁+2 = x₂+2 = JF/2, x₃+2 = t, 2−x₁ = 2−x₂ = 4−JF/2,
2−x₃ = 4−t}; **m₁ = min(2−2t, t²/2, t, …) = t²/2 up**
(the W-JUMP: |m₁−2|/|t| = (2−t²/2)/|t| → ∞; the (λ27)
ratios (5, 9, 63/8, 15/4) at t = (−1/2, −1/4, 1/4, 1/2)),
**m₁ = t < 0 down** (the x₃+2 sign-flip DEATH; dims None);
margins (−1/2, −1/4, 2, 1/32, 1/8); dims (None, None, 0,
0, 0) — == the frozen LFM_TAB[0]/LFDIM[0] ✓. **THE (r2)
CHAIN COMPLETE: hosted, V = 0, quiet flip at depth 1, the
leaf fires-W at depth 2 BOTH SIDES.**

**(b) D6-{B,F} c₀ ∈ {2, 0} — the second/third instances.**
J6 = (1+c₀)t² (even). The parent: m = J6/3 up ((1+c₀)t²/3:
c₀ = 2: (1/16, 1/4); c₀ = 0: (1/48, 1/12)), dims up 1 —
the quiet flip; down None (the box exit) — == the
registered BFM6/BFD6 (probe 29) ✓. The child: the point
(−2+J6/2, −2+J6/2, t−2); **m₁ = (1+c₀)t²/2 up** (c₀ = 2:
(3/32, 3/8); c₀ = 0: (1/32, 1/8)) — the W-jump; **m₁ = t
down** — the death; == LFM6/LFD6 ✓. (c₀ = −1: the FROZEN
flavor — J6 ≡ 0: the parent m ≡ 0 up, dims 0 — NON-FLIP, no
demand; the child up m₁ = t (1/4, 1/2) — the box-exit
W-jump under the non-flip parent: firing-not-demanded, the
P4 localization's contrapositive arm machine-present ✓.)

**(c) D6-{B,G} c₀ ∈ {2, 0} — the NOT-HOSTED contrast (the
(λ26) PROVED route).** The parent m = (1+c₀)t²/3 BOTH
SIDES (the both-sided quiet flip, the (λ28) flavor (iii)):
c₀ = 2: (1/4, 1/16, 0, 1/16, 1/4); c₀ = 0: (1/12, 1/48,
0, 1/48, 1/12); dims (1, 1, 0, 1, 1) — == BGM6/BGD6 ✓. The
child {A,B,G}: **m₁ = (1+c₀)t²/2 both sides** (c₀ = 2:
(3/8, 3/32, 2, 3/32, 3/8); c₀ = 0: (1/8, 1/32, 2, 1/32,
1/8)) — the EVEN W-jump; == LGM6/LGD6 ✓. c₀ = −1: the
FROZEN flavor (iv) — the parent m ≡ 0, dims (0,0,0,0,0);
the child the SMOOTH rows m₁ = 2−2t up / 2+t down (3/2,
7/4, 2, 3/2, 1) — the assembly-sense first-order firing,
the reconciliation §1's exhibit ✓.

**(d) D7-{B,F} — the c₀-map (the probe-30-registered
rows).** J = c₀t. The parent: m = c₀t/3 at the six
alive cells (first-order, slopes 2/3, −1/3, −2/3 — the
demand met at depth 1); c₀ = 0: J ≡ 0 — the FROZEN point
(margins (0,0,0,0,0), dims (0,0,0,0,0)) — NON-FLIP, no
demand. The child {A,B,F}: the point (−2+c₀t/2,
−2+c₀t/2, −2) — FIXED x₃ (the D7 F-form is t-free); kept
{G = 2−t, c₀t/2, c₀t/2, 4−c₀t/2, 4−c₀t/2, 4} with the
c₀t/2 pair dropped at c₀ = 0; **m₁ = min(2−t, c₀t/2,
4−c₀t/2, 4)**: c₀ = 2: up t, down t (the W-jump/death);
c₀ = 0: **m₁ = 2−t** — the SMOOTH row, the (λ30) Specimen
A all-quiet chain (quiet-W under the non-flip parent — P4's
instance ✓); c₀ = −1: up −t/2 (the death), down the
W-jump; c₀ = −2: up −t (the death), down the W-jump — ==
the (λ29)-registered margins (−1/2,−1/4,2,1/4,1/2) /
(5/2,9/4,2,7/4,3/2) / (1/4,1/8,2,−1/8,−1/4) /
(1/2,1/4,2,−1/4,−1/2) ✓.

**THE COMPOSITE (P32-4):** at EVERY registered side cell of
the hosted V = 0 children {B,F} (D4/D6/D7) — either the
parent fires at depth 1 (first-order or death), or the
parent is non-flip (no demand), or the parent quiet-flips
and the leaf fires-W at depth 2 (the W-jump or the death;
both sides). The P4 implication (leaf quiet-W ⟹ parent
non-flip) holds at every cell. The (r2) route is
machine-COMPLETE on the registered families.

## 5. The machine census plan (probe 32; pre-registered)

Architecture: the probe-31 engine COPIED FRESH (ev /
dropped / solve3 / domain / margin / region_interval /
region_dim; the value-based k = 0 drops; the line-level
k = 1 drops; the (λ30) DATED DEGENERATE-PIN FALLBACK
machine-tie). Families: D4 (the p22 forms: A = x₁−x₂, B =
−x₁−x₂−4+t(x₃+2)+c₀t, F = x₃+2−t, G = −x₃−t), D6 (the
even-driver family, the probe-29 header form verified
first-hand this unit: B″ = −x₁−x₂−4+(1+c₀)t², NO x₃-coupling
— the same J = (1+c₀)t² governs BOTH the {B,F} and {B,G}
slices), D7 (F
t-free: F = x₃+2; G = 2−t), D8 (A, B = −x₁−x₂−4+t(x₃+2)+c₀t
with E1 = x₁+2 as the second pin; G = −x₃−t). Anchors: the
frozen p22 tables (NFM/NFDIM/NGM/NGDIM/LFM/LFDIM/LGM/LGDIM)
imported; the probe-29 D6 tables (BGM6/BGD6/BFM6/BFD6/
LGM6/LGD6/LFM6/LFD6) and the probe-30/31 D7/D8 rows embedded
as CITED CONSTANTS (each verified first-hand this unit —
see §6). TS = (−1/2, −1/4, 0, 1/4, 1/2); C0S = (2, 0, −1,
−2); exact Fractions; no randomness; CPU-first.

  * **P32-1 [the Q1′ θ₀ census]** — every registered
    alive-at-θ₀ V = 0 k = 1 child: V == 0 ∧ dim(θ₀) == 0,
    fresh-recomputed and tied to the anchors: D4-{B,F} and
    D4-{B,G} (4 c₀ × 2 nodes: margins+dims vs p22), D6
    (both nodes, 4 c₀, vs the probe-29 tables), D7-{B,F}
    (4 c₀, vs the probe-30 rows); the D8-{A,E1} contrast:
    V == 1 ∧ dim(θ₀) == 1 (4 c₀, vs the probe-31 anchors)
    — the trichotomy's other arm.
  * **P32-2 [the third-pin leaf census]** — at the {B,F}
    θ₀ node (the census is c₀-free at θ₀; run at all four
    c₀ to confirm) and at the D8-{A,E1} θ₀ node: all 8
    available third pins each: the solve verdict (genuine
    rank-3 / no-solve / degenerate), the θ₀ point, the
    in-region/outside verdict (vs the parent's region),
    the value-based kept list, β*, the dichotomy
    consistency (β* > 0 ⟺ in-region; β* < 0 ⟺ outside; β*
    ≠ 0), the active-slope census for the boundary pins,
    the degenerate pins machine-TIED to the parent's θ₀
    rows (the fallback convention).
  * **P32-3 [the all-≤0 absence composite]** — over both
    censuses: NO alive genuine leaf with β* ≤ 0 (the
    composite flag per node); the outside leaves dead at
    θ₀ (dim None via the k = 0 kept-negative rule); the
    β* ≠ 0 law over every censused leaf.
  * **P32-4 [the quiet-flip + depth-2 firing composite]** —
    the T4 chains: the D4-{B,F} c₀ = 0 chain in full (the
    parent closed form + the quiet flag (m/t → 0) + the
    flip flag + the frozen ties; the child β* + the
    closed forms t²/2/t + the W-jump ratio flags + the
    frozen ties); the D6-{B,F} c₀ ∈ {2, 0} chains (the same
    structure, vs LFM6/LFD6/BFM6/BFD6); the D6-{B,F} c₀=−1
    frozen + the child W-jump (firing-not-demanded); the
    D6-{B,G} contrast (the both-sided chains + the FROZEN
    c₀=−1 + the SMOOTH rows); the D7 c₀-map (the parent
    first-order closed forms + the registered rows + the
    child closed form at the 16 cells + the c₀=0
    all-quiet-chain composite); the P4-implication census
    over all the (r2) cells (leaf quiet-W ⟹ parent
    non-flip).

COUNTS (pre-registered; the static audit RECOMPUTES every
loop size from the code): P32-1 [92]; P32-2 [118]; P32-3
[38]; P32-4 [168]. TOTAL 416 (the "ALL PASS N" line reports
the true per-check count; the verdict line additional).
Any run-1 failure preserved verbatim as -run1-FAILED.txt.

[DATED COUNT SUPERSESSION (2026-11-19, pre-registration —
the static audit at probe-write time, every loop size
recomputed from the written code): the plan's estimates
above are SUPERSEDED by the registered decompositions in
math/m007_sidefree_probe32.py: P32-1 [112]; P32-2 [118];
P32-3 [38]; P32-4 [389]. TOTAL 657 (the probe's count
contract: the verdict line enforces PASS == 657). P32-2 and
P32-3 match the plan EXACTLY (118 = the 38-cell {B,F} full
census at (D4,0) + the 35-cell D8 census + the 45-cell β*
c₀/family confirmation; 38 = 12 + 4 composites, 12 + 4 the
β*≠0 law, 6 outside-dead dims). P32-1 registers 7 faces per
{B,F} combo (the plan's 92 counted only the anchor ties +
the D8 contrast arm; the registered decomposition adds the
Q3-preparation faces: the region-(0,0) attainer interval,
the actives {A, x1+2, x2+2} vanishing at p*, the G-value,
the A-slope) = 84 + the {B,G} ties [16] + the D8 contrast
[12]. P32-4's 168 predates the per-check arithmetic of the
written chains: (a) 38 + (b) 68 + (c) 26 + (d) 100 + (e)
108 + (f) 49 = 389 — in particular (d)'s both-sided TSNZ
chains [16 per c₀], (e)'s 80 tie cells + 11 parent + 16
child closed forms + 1 composite, and (f)'s 49-cell P4
census were not decomposed in the plan estimate. The binding
registration is the probe file's header (pre-registered
before the run) + this note.]

## 6. Provenance (twice-hand; the dated notes)

Pass 1 (the design reasoning: the (r2) reconstruction
from the record — the (λ24) Part D/E statements, the
(λ26) Part B step-(4) text, the (λ29) Part B/C texts, the
(λ28) Part C census, the (λ30) addendum-21 texts — all
read first-hand this session) and the columnar pass 2
(the T1–T4 re-derivations from the family forms: the
slice params, the dets, the kept lists, the β* values,
the closed forms, the anchor ties) COMPLETE and AGREE.
Scratch slips caught in pass 2, pre-draft, NOT
design-catches (the (λ29) §2 precedent): (i) the wall
naming (2−x_i, not 4−x_i — the pass-1 scratch used the
VALUE 4 as the name); (ii) D4's G-form (−x₃−t, confirmed
against the probe-22 header first-hand). The
design-catch tally stays TWENTY-THREE.

Every quoted frozen/registered table verified FIRST-HAND
this session before this draft: p22 NFM/NFDIM/NGM/NGDIM/
LFM/LFDIM/LGM/LGDIM (imported and printed), the probe-29
D6 tables (BGM6/BGD6/BFM6/BFD6/LGM6/LGD6/LFM6/LFD6, read
from the file), the (λ29) Part C D7 rows and the (λ30)
addendum-21 D8 rows (read from the note). The (λ28)
flavor-(ii) enumeration erratum (§1) was found exactly
here: the frozen NFM_TAB[2] = (…, 3/16, 5/12) versus the
census's β = 0 label — the dated clarification §1.

Second-hand plan: E49 (ONE background subagent launch) on
this draft's tables T1–T4 and the three laws Q1′/Q2/Q3 +
the port §3; the main-agent fallback (math/e49_recompute.py,
fresh x-space Cramer code, disjoint from the probe
builders) run BEFORE the registered probe-32 run; any
catch preserved with dated notes. The registered run
follows only after both hands land.

[POST-SECOND-HAND STATUS (2026-11-19, appended): the E49
launch (the ONE subagent launch for this chunk) returned NO
TEXT — the fourth silent death after E45–E47 (E48 remains
the sole live return); per the discipline the main-agent
fallback (math/e49_recompute.py) carries the second hand,
belt-and-braces. DATED SCRATCH NOTE (caught pre-registration,
NOT a design-catch — the (λ29) §2 precedent; the tally stays
TWENTY-THREE): the draft's §5 D6 FORMULA line originally
read "B's t-coefficient scaled: B = −x₁−x₂−4+(1+c₀)t(x₃+2)"
— WRONG; the probe-29 header (read first-hand while
verifying the BGM6/LGM6 anchors) gives the actual form
B″ = −x₁−x₂−4+(1+c₀)t², the CONSTANT even driver with no
x₃-coupling (the family's design point: the same J =
(1+c₀)t² governs both single-point slices). The error
affected only the formula line and the E49 prompt (and the
first fallback draft); the design TABLES' values were
anchored to the registered tables (BGM6/BGD6/BFM6/BFD6/
LGM6/LGD6/LFM6/LFD6) and are UNTOUCHED — the {B,F} slice
computations coincide under both forms (x₃+2 = t there)
and the {B,G} rows were always quoted from the registered
tables. The fallback was corrected and re-run clean
(PASS/FAIL in math/e49_recompute-out.txt).]

[FALLBACK OUTCOME (2026-11-19, appended): math/e49_recompute.py
v3 — PASS 859, FAIL 0 (math/e49_recompute-out.txt). The v1/v2
runs exposed, beside harness slips (parametrization checks
evaluated off-attainer; ratio thresholds > 4 vs the registered
t=1/2 jump ratios 15/4 and 13/4), TWO REGISTRATION-LEVEL
FINDINGS and ONE design-catch:

(1) THE MARGIN/DOMAIN CONVENTION (verified first-hand against
the probe-22 N22-6b corner registration and the probe-28
BFM/BGM tables): the registered k = 1 margin is the μ2p
candidate max over the LP DOMAIN (slice ∩ box) — None iff the
domain is empty — while dim comes from the REGION (domain ∩
{kept matrix ≥ 0}); where the region is empty but the domain
is not, the registered margin is the NEGATIVE domain max
(NFM_TAB[−1/−2] up = JF at the w=0 corner). PROBE 32 MUST
IMPLEMENT THIS VERBATIM (the draft's §5 convention line to be
read accordingly; no table value in this draft is affected —
all cited rows are domain-consistent).

(2) THE p22 NFM/NGM ANCHOR IDENTIFICATION: those tables are
the N_F/N_G = {A,F}/{A,G} nodes (the walk root's CHILDREN),
NOT the {B,F}/{B,G} (C)-nodes; the (λ27) mirror law L1
sanctions equality on the up-alive cells only ({B,F}: c₀ ∈
{2,0} full rows; {B,G}: c₀ ∈ {2,−1,0} θ₀ + up-alive). The
down/dead cells DIVERGE (the {A,·} slice always meets the
box — domain-margin defined, negative — while the {B,·}
slice exits: None). The D4-{B,F}/{B,G} parent anchors are
the PROBE-28 registered tables BFM_EXP/BFD_EXP/BGM_EXP/
BGD_EXP (read first-hand; P32-1's plan line "vs p22" is
SUPERSEDED for the parent rows: anchor vs the probe-28
tables, with the mirror law machine-checked in its
registered scope — the fallback's F-4m block). The draft's
T4(a) c₀=0 citation of NFM_TAB[0] STANDS via L1.

(3) DESIGN-CATCH #24 (the DATED CORRECTION in T2 above;
the (λ29) 23rd-catch precedent — a table-value slip caught
by the fallback machine audit pre-registration): the x2m
β* = −4 → −8 (A = −8 kept and binding) + the x1m kept-list
2−x₂ = 10 → 8. THE DESIGN-CATCH TALLY IS NOW TWENTY-FOUR.]
