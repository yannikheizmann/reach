# M007 probe 45 — DESIGN DRAFT (the (λ44) unit — THE
# ABSORPTION THEOREM: the multi-cap wrinkle (GAP B gap
# (iii)) CLOSED BY ABSORPTION at dim L̄ = 2; the (λ10)
# motion-switch mechanism localized at d = 3 to the
# PARALLEL-TIE (degenerate-film) configurations — the
# dim ≤ 1 stratum, where the cone slope law governs)

Unit (λ44), 2026-11-19. Standing context: addendum 34
(queue: the multi-cap wrinkle (iii)); the wrinkle named
"(λ10)'s analog at d = 3" (M007 line ~3679); the (λ10)
sub-case map (lines ~2983–3043, probe 13); AQ-0 =
addendum 26 Part B; the cone slope law = addendum 27;
the row-riding strata = addenda 28/29.

## 0. The question and the answer

**QUESTION (gap (iii)).** The addendum-26 uniform
(β)-exclusion for the riding-2-face stratum was proved
for ONE cutting row ("every cap STRICTLY slack" at the
forcing point q*). At d = 2 the multi-cap wrinkle was a
genuine case split — (λ10)'s sub-case map: tying caps at
the crossing height h* are NOT slack anywhere in the
1-dim sliver; two tying caps with different motions
SWITCH the per-side binding cap; the collapse fails on
one side and that side EMPTIES with s = (γ_bind − b₁)t
(probe-13 MC2: down s = t). Does the same wrinkle break
the d = 3 exclusion for k ≥ 2 cutting rows?

**ANSWER — THE ABSORPTION THEOREM.** No, and for a
structural reason: at dim L̄ = 2 the slackness is
AUTOMATIC and ROW-COUNT-FREE (the automatic-slack lemma
below), so AQ-0 runs verbatim for every finite k and
every motion pattern; the (λ10) mechanism survives at
d = 3 ONLY where the film is degenerate (dim L̄ ≤ 1) —
and the clean sufficient configuration is the
PARALLEL TIE: a cutting row whose facet wall coincides
with the crossing line ℓ_B = {B⁰ = 0} ∩ F (r⁰_j|F =
λ·B⁰|F, λ > 0), confining the film to ℓ_B so that the
row's motion ACROSS ℓ_B empties the B⁰ > 0 zone on one
side (the first-order die, machine-realized by MC5:
s⁻ = t). A squeezed film that merely TOUCHES ℓ_B at an
endpoint (MC4) translates quietly. Gap (iii) is CLOSED
BY ABSORPTION: no new root-level mathematics is needed
for multi-cap at dim L̄ = 2.

## 1. The automatic-slack lemma (ASL)

**Setting.** The riding-2-face configuration (D11-type):
box [−2,2]³ t-FIXED, facet F = {x₁ = 2} ∩ box, A⁰ =
c(x₁−2), c > 0 (vanishing exactly on F), B⁰ with
B⁰|F ≢ 0 (the non-proportionality hypothesis), region
M′_t = box ∩ {r_j(t) = r⁰_j + t·r¹_j ≥ 0 : j = 1..k}
(any finite k). L̄ = F ∩ M′₀ ∩ {B⁰ ≥ 0} (the film at
t = 0). Call a row CUTTING if r⁰_j|F ≢ 0.

**LEMMA (ASL).** If dim L̄ = 2 then every point of
relint(L̄) is STRICTLY positive against every cutting
row; and {B⁰ > 0} ∩ relint(L̄) is nonempty and open
(2-dim) in the facet plane.

**PROOF (hand 1, the perturbation argument).** Let
q ∈ relint(L̄) and let r = r⁰_j be cutting. The
restriction φ = r|F is affine and ≢ 0 on the plane
P = aff(F) = {x₁ = 2}; since dim L̄ = 2 and L̄ ⊆ F,
aff(L̄) = P, so relint(L̄) is a nonempty open subset of
P and contains a 2-dim open disc D ∋ q in P. Suppose
φ(q) = 0. The zero set Z(φ) ∩ P is a line ℓ (φ ≢ 0 on
P); ℓ passes through the centre q of D, so D meets BOTH
open sides of ℓ; points of D on the side φ < 0 lie in
L̄ (D ⊆ relint(L̄) ⊆ L̄) but violate r ≥ 0, contradicting
L̄ ⊆ M′₀. So φ(q) ≠ 0, and φ(q) ≥ 0 (q ∈ M′₀) gives
φ(q) > 0. For the second clause: B⁰|F is affine on P;
if B⁰ ≡ 0 on relint(L̄) (a 2-dim open set) then B⁰|F ≡ 0
on P, so B⁰ and A⁰ = c(x₁−2) are proportional — the
excluded case; hence some q* ∈ relint(L̄) has B⁰(2,q*)
> 0. The sets {B⁰ > 0} (open halfplane in P) and
relint(L̄) (open in P) meet in a nonempty open set. ∎

**PROOF (hand 2, the face argument).** Suppose φ(q) = 0
at some q ∈ relint(L̄). The set G = L̄ ∩ {φ = 0} is a
face of the convex set L̄ (the intersection with the
zero set of an affine function which is ≥ 0 on L̄), and
it contains the relative-interior point q. A face of a
convex set containing a relative-interior point is the
whole set (any relatively open segment through an
interior point meets the set on both sides; a face
containing such a segment's ends contains it — a face
of a convex body containing a point of relint must be
everything). So L̄ = G ⊆ {φ = 0}: φ vanishes on the
2-dim set L̄, hence (affine) on P = aff(L̄) — i.e.
r⁰_j|F ≡ 0 — the row is NOT cutting. Contradiction with
φ(q) = 0 for a cutting row; so φ > 0 on relint(L̄). The
second clause as in hand 1. ∎

**REMARK (the d = 3 vs d = 2 essence).** The lemma is
where the dimension enters: a finite union of cutting
walls meets the 2-plane P in finitely many LINES, and
finitely many lines cannot cover a nonempty open
subset of P. At d = 2 the film is a segment, the
crossing of B⁰ = 0 with the facet line is a POINT h*,
and a cap tied AT h* has its wall (a point) INSIDE the
sliver — the sliver degenerates and the tying caps are
slack NOWHERE in the film: the whole (λ10) sub-case map
is the analysis of exactly that configuration. At d = 3
with dim L̄ = 2 the tied cap lines may cross the film
but can never confine a 2-dim open piece — the all-slack
forcing point always exists.

**CAUTION (design-stage finding).** Non-parallel caps
CAN still kill dim 2: two caps crossing ℓ_B at the SAME
point from opposite sides pinch the film to that point
(e.g. on F in (x₂,x₃)-coords with ℓ_B = {x₃ = 0}: r₁:
x₃ ≤ x₂, r₂: x₃ ≤ −x₂ give {B⁰ ≥ 0} ∩ ∩caps = {(0,0)}).
So the census below is DIM-BASED, not parallelism-based;
the parallel tie is the clean STRUCTURAL sufficient
condition for degeneracy, the coincident transversal
pinch the measure-zero alternative — both land in the
same dim ≤ 1 stratum.

## 2. The absorption theorem (row-count-free AQ-0) +
the census of surviving configurations

**THEOREM (absorption).** In the riding-2-face
configuration with ANY finite number of cutting rows:
if dim L̄ = 2, the addendum-26 AQ-0 forcing and the
uniform (β)-exclusion hold VERBATIM, independent of k.

**PROOF.** By ASL every q in the nonempty open piece
{B⁰ > 0} ∩ relint(L̄) is strictly positive against every
cutting row at t = 0 (and trivially inside the box).
Fix such q: by continuity (2, q) ∈ M′_t for all small
±t, with σB_t(2,q) ≥ B⁰(2,q)/2 > 0 and σA_t(2,q) =
A⁰(2,q) + t·A¹(2,q) = t·A¹(2,q) (A⁰ vanishes on F); for
small |t| the min at (2,q) is the A-branch, so s(t) ≥
t·A¹(2,q) UNCONDITIONALLY. Two-sided quietness (|s| =
O(t²)) divides by ±t: A¹(2,q) = 0. Every q of the open
piece at once: A¹|F ≡ 0 (affine on P, zero on an open
set), and the addendum-26 AQ-3 chain applies verbatim:
σA_t = (x₁−2)(c + tα′) ≤ 0 on the box for small |t| ⟹
s(t) ≤ 0 near 0 ⟹ the silent-positive (β) is
unrealizable, for EVERY k and every motion pattern —
including motion switches: whatever the per-side
binding row is, it is strictly slack at the forcing
point, which is all AQ-0 uses. ∎ (AQ-0's text is NOT
edited; this section is the row-count-free generalization
under the ASL hypothesis dim L̄ = 2.)

**THE CENSUS of surviving multi-row configurations.**
(a) dim L̄ = 2 → absorbed (the theorem; MC1/MC2/MC3
machine faces). (b) dim L̄ ≤ 1 (the caps squeeze the
film — including ALL parallel ties and the transversal
pinches) → the dim ≤ 1 strata: the (λ13)
edge-segment/corner taxonomy; the DIM-FREE cone slope
law (addendum 27) governs; the (λ10)(c) mechanism
GENUINELY lives here at d = 3 (MC5: s⁻ = t, the
per-side emptiness die — the (λ10) closed form's analog
with the tying row's motion γ_bind = 1 against the
crossing line's own stationarity b₁ = 0 here); the
general dim ≤ 1 multi-row closed-form theory remains
the standing dim ≤ 1 port item (addendum 27's queue),
NOT re-derived here. (c) rows with r⁰_j|F ≡ 0
(facet-contained = riding rows) → precisely the
(λ37)/(λ38) row-riding strata (addenda 28/29; separate
queue item, correctly so).

**THE PARALLEL-TIE DICHOTOMY (the mechanism
localization).** The (λ10) fire requires the film's
B⁰ > 0 zone to be CONFINED to the tying row's wall —
the row tied ALONG ℓ_B (r⁰|F = λ·B⁰|F, λ > 0) — so the
row's motion ACROSS ℓ_B (γ_bind ≠ b₁; here the B-side
has no motion of its own at the crossing line: b₁ = 0)
empties it on one side: every region point has B-value
≤ (γ_bind − b₁)t (MC5: x₃ ≤ t), attained on the row
with the A-jet matching: the first-order die s⁻ =
(γ_bind − b₁)t. A film merely SQUEEZED to a segment
that crosses ℓ_B transversally at an ENDPOINT (MC4:
{x₂+x₃ = 2+t}) translates WITH the rows: both sides
keep a B⁰ ≥ 0 film endpoint and the collapse holds:
quiet. So: PARALLEL TIE (the film ON ℓ_B) → the (λ10)
die can fire; TRANSVERSAL TOUCH (the film meeting ℓ_B
at a point) → absorbed/quiet.

## 3. The specimens (twice-hand tables; grid
TS = (−1/2, −1/4, 0, 1/4, 1/2))

All five share D11's riding pair: A = (1+t)(x₁−2) unless
stated (MC3 the generic-jet exception), B = x₃, and the
base cap row 8+t−x₂−4x₃ ≥ 0. Rows listed beyond that.

**MC1 (the multi-row QUIET collapse; the ASL face).**
Row r₂: 1+t−x₂ ≥ 0 (x₂ ≤ 1+t) — cuts L̄ to the pentagon
(−2,0), (1,0), (1,7/4), (0,2), (−2,2) (dim 2; the ASL
point (0,1): ALL cons strict, B⁰ = 1 > 0). TABLE:
(0, 0, 0, 0, 0). Hand: the collapse sign law σA_t ≤ 0 on
the box (1+t ≥ 0 at the grid) caps s ≤ 0; the attainer
(2,−2,0) (rows slack: cap 10+t, r₂ 3+t) gives min(0,0)
= 0. The second row CUTS L̄ (removes the x₂ > 1 part)
and the collapse survives VERBATIM.

**MC2 (the motion switch ABSORBED).** Rows r₂: 1+t−x₂ ≥
0 and r₃: 1+2t−x₂ ≥ 0 — tied along the same film line
x₂ = 1 at t = 0, different motions (+1, +2): the binding
row SWITCHES per side (t > 0: r₂; t < 0: r₃) — the
genuine (λ10)-style switch, its tied line CROSSING the
B⁰ > 0 zone. L̄ = the MC1 pentagon (dim 2; ASL point
(0,1) strict against all three rows). TABLE:
(0, 0, 0, 0, 0) — the switch is ABSORBED: at d = 2 the
same switch geometry EMPTIES the sliver and fires
(frozen probe-13 MC2: down s = t = (γ_bind − b₁)t with
(γ_bind, b₁) = (2, 1)); at d = 3 with the 2-dim film
the per-side binding row is slack at the forcing point
and the collapse holds BOTH sides. Hand: the sign law +
the attainer (2,−2,0) (r₃: 3+2t ≥ 0 at the grid).

**MC3 (the generic jet FIRES up; the forcing's
consequence).** The MC2 region; A_t = (1+t)(x₁−2) +
t·x₃ (A¹ = (x₁−2)+x₃, A¹|F = x₃ ≢ 0 — the collapse
structure deliberately broken). TABLE:
(0, 0, 0, 1/2, 1) — s⁺ = 2t EXACTLY, s⁻ = 0. Hand (up):
σA_t ≤ (1+t)(x₁−2) + t·x₃ ≤ 2t on the box (x₁ ≤ 2,
x₃ ≤ 2, t > 0; affine max at the box vertices = 2t at
(2,·,2)) caps min ≤ 2t; the attainer (2,−2,2) (rows
slack: cap 2+t, r₂ 3+t, r₃ 3+2t) gives min(2t, 2) =
2t. Hand (down): at region points with x₃ ≥ 0,
σA_t ≤ 2t < 0 (the same vertex bound) so min < 0; at
points with x₃ < 0, min ≤ σB = x₃ < 0; the attainer
(2,−2,0) gives 0. THE ASL CONSEQUENCE FACE: the
forcing point (2,(0,1)) has A¹ = 1 ≠ 0, so the
two-sided-quiet hypothesis CANNOT hold — the up side
fires at first order, slope 2 = A¹ at the piece's
x₃-max. Multi-row does not rescue quietness.

**MC4 (the transversal squeeze: degenerate but
quiet).** Rows r₂: 2+t−x₂−x₃ ≥ 0 and r₃: −(2+t)+x₂+x₃
≥ 0 (the pair forces x₂+x₃ = 2+t: the film = the moving
SEGMENT {x₂+x₃ = 2+t} ∩ box ∩ {x₃ ≥ 0}; at t = 0 the
segment (0,2)–(2,0), dim L̄ = 1, TOUCHING ℓ_B = {x₃ =
0} at the endpoint (2,0) only). TABLE: (0, 0, 0, 0, 0)
— quiet BOTH sides: the segment translates with the
rows and always keeps a B⁰ ≥ 0 endpoint. Hand: the sign
law + the moving attainer (2, 2+t, 0) for t ≤ 0 resp.
(2, 2, t) for t > 0 (both rows TIGHT there, cap 6 ≥ 0).
The degenerate film per se does NOT fire.

**MC5 (the parallel tie: the (λ10)(c) die REAL at
d = 3).** Row r₂: t−x₃ ≥ 0 (x₃ ≤ t) — the wall tied
ALONG ℓ_B = {x₃ = 0} at t = 0 (rest(r₂) = −rest(B⁰):
the confining direction), motion γ_bind = 1 ACROSS it.
The film at t = 0 = the segment ℓ_B ∩ box ∩ cap =
(−2,0)–(2,0) (dim 1, ON ℓ_B; the B⁰ > 0 piece EMPTY —
the F3c boundary stratum of addendum 26 Part E,
realized at d = 3 with the (λ10) mechanism). TABLE:
(−1/2, −1/4, 0, 0, 0) — s⁻ = t EXACTLY (the down side:
every region point has x₃ ≤ t < 0, so min ≤ σB ≤ t;
the attainer x₃ = t, x₁ = 2 + t/(1+t) (σA = t = σB,
the A-jet matching the row's die), rows: cap slack, r₂
tight) — the FIRST-ORDER DIE, the d = 3 analog of the
(λ10)(c) closed form s = (γ_bind − b₁)t with
(γ_bind, b₁) = (1, 0); s⁺ = 0 (the strip 0 ≤ x₃ ≤ t
alive: the sign law + the attainer (2,−2,0)).

**The dimension-contrast pair.** MC2 (switch on a
dim-2 film: quiet) vs the frozen probe-13 MC2 (the same
switch on a dim-1 sliver: fires, s = t); MC4 (transversal
touch: quiet) vs MC5 (parallel tie: dies at slope 1).
The four data points pin the mechanism to the film
dimension and the tie's location.

## 4. Honest scope

(i) The absorption covers the ROOT-level (β)-exclusion
at dim L̄ = 2, any finite k, any motion pattern — gap
(iii) CLOSED at the root architecture level. (ii) The
dim ≤ 1 films are the cone-slope-law stratum (addendum
27): MC5 witnesses the (λ10)(c) mechanism there; the
GENERAL dim ≤ 1 multi-row closed forms (k ≥ 2 caps at
edge-segment/corner films, per-side binding analysis,
the empties formula in general position) remain the
standing dim ≤ 1 port item — cited, not re-derived.
(iii) Facet-contained rows are the row-riding strata
(addenda 28/29): untouched, correctly queued. (iv) The
child-level multi-row interplay belongs to the
multi-row/mixed-carrier strata item; the k ≥ 2 NODE
interplay (gap (iv)) untouched. (v) The
wall-multiplicity/firing-depth law (addendum 29 (B))
unchanged; the (λ43) census remains its exact 2-var
tool. (vi) The coincident transversal pinch (§1
caution) lands in (ii) by dimension; no parallel-tie
exclusivity is claimed.

## 5. Passes (honest log)

PASS 1 (2026-11-19, this window): the ASL proved BOTH
hands (the perturbation argument; the face argument);
the absorption theorem assembled from ASL + AQ-0
verbatim; the census stated dim-based after the
design-stage finding that the naive "non-parallel caps
never kill dim 2" is FALSE (the coincident-crossing
pinch — a design-stage exploration, recorded in §1, not
a catch: nothing was registered on the false claim);
the parallel-tie dichotomy localized; the five tables
hand-derived, each with an explicit upper-bound argument
(affine max at box vertices) + an explicit attainer;
the MC5 closed form s⁻ = t derived; the MC4/MC5
geometry chosen after discarding several candidate
row-pairs DURING design for region-killing or vacuous
slack (design-stage iterations, no registered material
touched). PASS 2 (2026-11-19, same window): the
Fraction-arithmetic assist (the (λ40) precedent —
arithmetic confirmation AFTER hand derivation, BEFORE
the draft; the margin machinery untouched):
71/71 ALL PASS FIRST RUN (every sign law at the box
vertices, every attainer feasibility + min-value, the
five L̄ censuses with vertex-set equality, the dim
faces, the ASL points, the switch arithmetic, the MC3
forcing face, the MC5 closed-form identity). No assist
code bugs this pass. The design-catch tally stays
TWENTY-TWO (no registered-material slips; all this
window's corrections were design-stage, pre-draft).
Second hand: ONE launch per the binding discipline; on
silent completion the assist above IS the main-agent
fallback second hand.

## 6. Probe 45 (registration plan; static count pre-run)

File math/m007_sidefree_probe45.py; output …-output.txt;
exact Fractions; the probe-35 d = 3 walk-engine
conventions RELOADED VERBATIM (det/solve/ev3, BOX,
verts3, s_cand = VR-1 candidates, s_k4 = the direct R⁴
K_t-vertex enumeration, facet_census = the θ₀ L̄ census,
maxarea); families MC1–MC5. Parts and CHECK COUNT
(recounted at code-write; the assert
len(RESULTS) == the static count is a tripwire):

- P45-0: s(0) = 0 for MC1–MC5 (5) = 5
- P45-1: the five tables via s_cand at the 5 grid t
  (5 × 5) = 25
- P45-2: the dual implementation s_cand == s_k4 at the
  5 grid t (5 × 5) = 25
- P45-3: the AQ/forcing faces = 36:
  (i) the collapse-A factoring composite per family
  (A_t == (1+t)·A⁰ for MC1/MC2/MC4/MC5; A_t == A⁰ +
  t·A¹ for MC3) (5); (ii) the sign-law composite per
  collapse family (max σA over the 8 box verts ≤ 0 at
  all five t) (4) + the MC3 bounds (up: max σA over box
  verts == 2t at both up t; down: max σA over the
  x₃ ≥ 0 box verts ≤ 2t at both down t) (2); (iii) the
  attainer faces: the explicit attainer feasible ∧
  min(σA,σB) == the table entry, per (family, t) (25)
- P45-4: the θ₀ census = 17: (i) the L̄ vertex sets ==
  the hand censuses (5); (ii) the dim faces (MC1–MC3:
  maxarea > 0; MC4/MC5: maxarea == 0) (5); (iii) the
  ASL point (0,1) per dim-2 family: strict against ALL
  facet cons (box walls + row restrictions + B⁰) ∧
  B⁰ > 0 (3); (iv) the degenerate no-q* faces per dim-1
  family: every L̄ vertex has a tight squeeze/tie row
  (2); (v) the tie classification: MC5 rest(r₂) ==
  −rest(B⁰) (the confining parallel tie); MC4 rest(r₂)
  not proportional to rest(B⁰) (the transversal touch)
  (2)
- P45-5: the switch + citation = 3: the MC2 per-side
  binding (up: 1+t < 1+2t; down: reversed) (2); the d = 2
  frozen citation: the (λ10)(c) closed form
  (γ_bind − b₁)t = t at t = −1/4 == the frozen
  probe-13 MC2 down value (1)

TOTAL: 111 checks (50 exact 3-var margin computations by
VR-1, each cross-checked by the independent R⁴
enumeration: C(9,4) = 126 vertex solves per (family, t)
for MC2/MC3, C(10,4) = 210 for MC4).

PREDICTIONS (pre-registered, §3 verbatim). FAILURE
HANDLING: any FAIL → preserve verbatim
(-runN-FAILED/-runN-CRASH), diagnose, correct with a
dated (p45-k) note, re-run; never edit a prediction
silently.

Post-run note (added after the run): the registered
probe 45 ran run-1 with 3 FAILs — ALL THREE THE SAME
ENGINE CODE BUG, NOT design catches: the L̄ census helper
`facet_cons` deviated from the probe-35 convention
(`cons[6:]`, ALL rows) by iterating only the EXTRA rows
(`rows[1:]`), omitting the BASE CAP from the census —
so MC1/MC2/MC3's L̄ computed as the cap-less
quadrilateral (−2,0), (−2,2), (1,2), (1,0) instead of
the hand pentagon (the cap cuts the top corner); MC4/MC5
passed even in run-1 (the cap is non-binding on their
segments). The HAND PREDICTIONS NEEDED NO CORRECTION
(the pre-draft assist had verified the pentagon with
all rows included); the fix restored the registered
convention; run-2: 111/111 FIRST-CLEAN, 0 FAILs, no
crash files, the static count 111 recomputed at
code-write matched the count contract exactly (111 PASS
lines == 111 checks). ALSO a PRE-RUN static-read code
catch: `fam` returning a 4-tuple against s_cand/s_k4's
3-name unpack (would have crashed) — fixed before run-1.
The design-catch tally stays TWENTY-TWO (both catches
are engine code, no registered material touched). The
second-hand launch (ses_e0d97e035ffex1nLOh4h1V3pWV)
completed SILENTLY — the SEVENTEENTH launch failure,
the sixth consecutive completed-empty; no retry per the
binding discipline; the pre-draft assist 71/71 IS the
main-agent fallback second hand. The frozen tables:
MC1 (0,0,0,0,0), MC2 (0,0,0,0,0), MC3 (0,0,0,1/2,1),
MC4 (0,0,0,0,0), MC5 (−1/2,−1/4,0,0,0).
