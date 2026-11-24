# M007 PROBE 52 — THE d = 3 MULTI-CAP SLIVER LAW AT FULL 2-FACE DIMENSION
## Design draft (pre-registration), dated 2026-11-19

The scoping note (math/notes/M007-probe52-scoping.md, same
window) pinned this unit: the (λ10) per-side binding-cap law
lifted to the riding-2-face sliver with SEVERAL caps — the
(λ14) Part B rigor gap (iii) — with the gap-(i)
attainer-projection corroborated at every specimen and a
designed multi-cap all-quiet specimen (the gap-(ii) chain
exercised).

## §0 Conventions and the dated record

- All arithmetic exact (Fractions); CPU (Apple M1); no
  floats; no randomness; no frozen file edited. The engine
  (math/m007_sidefree_probe52.py, written at the
  registration commit) is SELF-CONTAINED (the probe-series
  pattern); the throwaway pre-registration spot-check
  (math/p52-preregistration-spotcheck.py + its output,
  preserved) machine-computed every table BELOW before
  freezing.
- **[Dated honest record 2026-11-19, pre-freeze]** THE
  SPOT-CHECK RAN **ZERO CATCHES**: all 30 s-table cells,
  the VR-1 == R⁴ agreement, the dual-sup equality, and the
  no-interior-attainer law confirmed FIRST TRY (the tables
  were each derived twice by hand before any machine run).
  One hygiene catch pre-run: the MC3 family row list
  initially carried a DUPLICATE of the base x₂-cap row
  (harmless to the LP, polluting the census) — removed
  before the spot-check run; recorded here, not silently.
- **[Dated honest record 2026-11-19, pre-freeze — THE
  GENUINE SECOND HAND ((λ54), ses_e0c77b020ffeI77KWA5DxQjXkT,
  GLM-5.3#low; landed FIRST TRY)]** Verdict: **NOT READY TO
  REGISTER as drafted — TWO blockers, BOTH one-line TEXT
  fixes (every frozen NUMBER confirmed: all 30 s-cells,
  all census pairs, the film dims, VR-1 == R⁴ 30/30 under
  the corrected construction, the dual-sup equality
  30/30, its own hand re-derivation zero discrepancies)**
  — E1: the draft §1 text described the R⁴ construction
  as "y4 ≥ A, y4 ≥ B" (an UNBOUNDED LP that returns
  max(σA-sup, σB-sup, ridge values) — falsified at 29/30
  cells); the correct construction — what the spot-check
  engine's CODE actually implemented — is the HYPOGRAPH
  y4 ≤ A ∧ y4 ≤ B, maximize y4. The §1 text corrected
  below. E2: L52h/P52-4 as literally stated ("EVERY
  s-attainer projects to the shadow boundary") is FALSE
  at the five t = 0 cells of MC0–MC4: at t = 0 the
  argmax IS the whole 2-d facet film (e.g. MC0's point
  (2, 1/2, 0): min = 0 = s, the projection (1/2, 0)
  strictly shadow-INTERIOR — its universal LP measured
  the uniform interior slack δ = 1 > 0 at MC0–MC4, t = 0,
  and δ = 0 at MC5). The candidate-based spot-check passed
  because every VR-1 candidate IS boundary — the
  face-level truth needs the universal check; P52-4
  RESTRUCTURED below (the candidate face + the universal
  t ≠ 0 face + the t = 0 census face), the lemma's
  argument REPAIRED (the load-bearing hypothesis: the
  movement must stay in the region — the x₁-wall blocks
  +∇A at t = 0; for t ≠ 0 the repair direction
  d = ∇A − (1,0,0) = (0,0,t) has ∇A·d = t² > 0 with a
  zero x₁-component — verified 25/25 by its universal
  check). E3: the lemma wording (E2's hypothesis made
  explicit). E4: the L52g scope sentence (all cap rows
  x₁-free — shadow rows; a transversal x₁-coupling cap
  outside the tested scope). E5: the L52c coverage note
  (the pre-switch regime t ∈ (0, 1/5] claimed, un-sampled
  by TS). ITS OWN honest record: four of its own bugs
  (an off-by-one constant-as-coefficient bug in both
  4-variable solvers — caught BY the VR-1 cross-check; a
  census x1-vs-x2 maximization slip; a sign-inverted
  interior-attainer LP that FAKED interior attainers at
  all 30 cells until a brute-force grid check caught it;
  a momentary MC5 hand slip, self-corrected) — and the
  observation that the pair of opposite failure modes
  (the candidate check HIDES interior attainers; its
  buggy face check FAKED them) is exactly why the
  registered engine carries BOTH.

## §1 The question and the frame

Does the registered d = 2 multi-cap law ((λ10): the
per-side binding cap, the slack-cap invisibility, the
motion-switch death, the cap-below-crossing emptiness, the
shared-motion degeneration) hold VERBATIM on the d = 3
riding-2-face sliver — the full 2-DIM film — and does the
max-min LP's optimum sit on the shadow-polygon BOUNDARY
(the (λ14) vertex-projection architecture)? The frame (the
probe-17 F3 skeleton): box [−2,2]³; **A = (x₁−2) + t(x₃−1)**
(the facet rider, the x₃-TILT — θ-affine matrix data); **B =
x₂ − t** (the crossing plane x₂ = t; the crossing LINE
{x₁ = 2, x₂ = t} on the facet); the base x₂-cap **x₂ ≤ 1+t**
in all families; TS = (−1/2, −1/4, 0, 1/4, 1/2); s(t) =
max over the region of min(A, B) — computed TWO ways (VR-1:
the region vertices + the feasible A = B balance points;
and the direct R⁴ HYPOGRAPH enumeration: the rows
y4 ≤ A and y4 ≤ B (i.e. (A0..A3, −1) and (B0..B3, −1))
lifted with a zero fourth column onto the region rows,
then max y4 over all R⁴ K_t vertices — [E1, second hand:
the draft's first text said "y4 ≥ A, y4 ≥ B", an unbounded
LP falsified at 29/30 cells; the spot-check engine's CODE
had the hypograph rows all along — the frozen numbers were
never affected; the text corrected here, not silently]).

THE SLIVERS: the up side (t > 0) lives in the x₃-tilt
sliver {x₃ ∈ (1, x₃-cap]} (A > 0 needs x₃ > 1 for t > 0);
the down side (t < 0) is the x₃-REACH to the box bottom
(A > 0 needs x₃ < 1, best at x₃ = −2: the reach −3t); the
x₂-direction sliver {x₂ ∈ (t, x₂-cap]} carries B ≥ 0 with
the saturation value (cap − t).

## §2 The families (the cap lists)

- **MC0** (the cap below the crossing): + x₃ ≤ 1/2 + t.
- **MC1** (the per-side binding cap): + x₃ ≤ 1+t AND
  x₃ ≤ 1 + t/2 (the tying caps split: γ₁ = 1, γ₂ = 1/2).
- **MC2** (the slack cap): MC1's caps + x₃ ≤ 1 + 3t
  (γ₃ = 3: binds the REGION for t < 0, never the
  s-attainer).
- **MC3** (the motion switch + the emptiness death): +
  x₃ ≤ 1+t AND x₂ ≤ 1 − 4t (the x₂-cap crossing below the
  B-edge at t* = 1/5).
- **MC4** (the shared-motion degeneration): + x₃ ≤ 1+t
  twice (γ₁ = γ₂ = 1; the F3b single-cap control).
- **MC5** (the multi-cap all-quiet collapse): B = x₃ − 1 − t
  (the F3c B; the coincident cap) + x₃ ≤ 1+t AND
  x₂ ≤ 1 + 2t.

## §3 The laws (each hand-derived twice, machine-confirmed)

**L52a THE PER-SIDE BINDING-CAP LAW (MC1)**: on the up
side the up-product picks the TIGHTEST cap slope:
s⁺ = γ_bind⁺·t² with γ_bind⁺ = min γ over the x₃-caps
(t > 0: the lower cap plane binds) — γ_bind⁺ = 1/2, so
s⁺ = t²/2 (HALVING the F3b single-cap product t²: the
multi-cap structure VISIBLE in the closed form). The down
side is UNAFFECTED by the x₃-caps (they sit above the box
bottom): s⁻ = min(−3t, 1) — the F3b reach/saturation law
verbatim.

**L52b THE CAP-BELOW-CROSSING EMPTINESS (MC0)**: a cap
below the crossing plane (x₃ ≤ 1/2 + t with h_c = 1/2 < 1)
EMPTIES the up side for 0 < t < 1/2: A > 0 needs x₃ > 1
but x₃ ≤ 1/2+t < 1 — the A-branch dies with the closed
form **s = σA-sup = t² − t/2 = t(γ_c t + h_c − 1)** (the
tilt t × the cap-below-crossing offset h_c − 1); the
RECOVERY at t = 1/2 (the cap plane reaches the crossing
plane: s = 0). At t ≤ 0 the down reach governs: s =
min(−3t, 1).

**L52c THE MOTION-SWITCH DEATH (MC3)**: the x₂-cap
x₂ ≤ 1 − 4t crosses BELOW the B-edge (b₀ = 0, b₁ = 1) at
t* = 1/5; for t > t* the B-branch dies with the (λ10)
switch form WITH the offset visible:
**s = 1 − 5t = (γ_bind − b₁)t + Δb₀** (γ_bind = −4, b₁ = 1,
Δb₀ = 1). For t ≤ 0 the standard cap binds: the F3b law.
[E5, second hand: the pre-switch up regime t ∈ (0, 1/5]
(claimed s = the up-product t², the F3b law) is NOT
sampled by TS = (−1/2, −1/4, 0, 1/4, 1/2) — 1/4 > 1/5 —
the claim stands for the law's statement, the sampling
gap recorded here.]

**L52d THE SHARED-MOTION DEGENERATION (MC4)**: two caps
with the SAME γ = 1 = the single-cap law (the F3b control,
s⁺ = t²): the degeneration is the identity.

**L52e THE SLACK-CAP INVISIBILITY (MC2)**: the γ₃ = 3 cap
BINDS THE REGION for t < 0 (the census x₃-max drops to
1+3t) but NEVER the s-attainer (the down-reach attainer
sits at x₃ = −2, far below): the s-table IDENTICAL to
MC1's. The slack cap is invisible in s — the (λ10)
slack-cap law lifted.

**L52f THE MULTI-CAP ALL-QUIET (MC5)**: the F3c matched
collapse (B's plane ≡ the coincident cap) stays QUIET
under an ADDITIONAL x₂-cap: s ≡ 0 at all five t (the
coincident cap forces B ≤ 0 region-wide; A ≥ 0 attained
on the sliver; the extra cap only shrinks the sliver's
x₂-extent). The quiet is ROBUST to region-cutting caps
that never separate B's plane from its coincidence.

**L52g THE DUAL-SUP EQUALITY AT DIM 2 (the cross-law)**:
s == min(σA-sup, σB-sup) at ALL 30 cells — the probe-51
confined dim ≤ 1 law EXTENDED to the full 2-dim films.
The mechanism (the slice freedom, one level up): the
σB-sup slice (the x₂-cap plane) leaves the x₃-direction
FREE for the A-balance; the per-family balance-feasibility
check is the load-bearing step exactly as at probe 51
(the A-attainer's B-value and the B-attainer's A-value
both clear the opposing sup). [The E4 scope sentence at
L52g' below.]

**L52h THE ATTAINER-BOUNDARY PROJECTION (the cross-law;
the gap-(i) corroboration; RESTRUCTURED per the second
hand's E2/E3)**: at every cell, SOME s-attainer — indeed
EVERY VR-1 CANDIDATE attainer (the region vertices + the
balance-ridge points achieving s) — has its (x₂,x₃)
projection ON THE BOUNDARY of the region's (x₂,x₃)-shadow
polygon (a vertex, an edge point, or a corner): never
interior. At t ≠ 0 the FULL face-level law also holds:
NO s-attainer whatsoever has an interior projection (the
universal LP: the max uniform shadow-slack δ over
{region ∧ A ≥ s ∧ B ≥ s ∧ shadow rows ≥ δ} is 0) — 25/25
cells. The LEMMA (repaired argument, the load-bearing
hypothesis explicit — the movement must stay in the
region): at an attainer whose projection is interior, the
x₂/x₃ rows are all slack; for t ≠ 0 the direction
d = ∇A − (1,0,0) = (0,0,t) has ∇A·d = t² > 0 and a ZERO
x₁-component, so the movement is feasible in the box
x₁-walls; if A < B it increases the min; at an A = B
balance point the (∇A−∇B)-orthogonal movement with
∇A·d > 0 increases BOTH (∇B·d = ∇A·d > 0). [E2: at
t = 0 the law's universal reading is FALSE BY DESIGN:
A ≡ x₁−2, the argmax IS the whole 2-d facet film
{x₁ = 2} × {x₂ ∈ [0, x₂max]} × {x₃ ∈ [−2, cap]}, and its
relative-interior points project shadow-INTERIOR (the
second hand's universal check: δ = 1 > 0 at MC0–MC4,
t = 0) — the t = 0 cells are RECORDED as the designed
FILM-COLLAPSE observation (the argmax face = the film
itself), a distinct check face; at MC5, t = 0, the
collapse keeps δ = 0 (the argmax pinned to the coincident
cap boundary). The gradient-escape lemma is registered
FOR t ≠ 0.]

**L52g' [E4, second hand's scope sentence]**: all cap rows
in all six families are x₁-FREE (pure shadow rows); a
transversal x₁-COUPLING cap (the probe-51 MR7 coupler
type) is OUTSIDE the tested scope and is the named
mechanism by which the dim-2 dual-sup equality could fail.

## §4 The frozen tables (machine-confirmed by the spot-check)

**The s-tables** (TS order (−1/2, −1/4, 0, 1/4, 1/2)):
- MC0: (1, 3/4, 0, −1/16, 0)
- MC1: (1, 3/4, 0, 1/32, 1/8)
- MC2: (1, 3/4, 0, 1/32, 1/8)
- MC3: (1, 3/4, 0, −1/4, −3/2)
- MC4: (1, 3/4, 0, 1/16, 1/4)
- MC5: (0, 0, 0, 0, 0)

**The census (x2max, x3max)** per (family, t):
- MC0: (1/2, 0), (3/4, 1/4), (1, 1/2), (5/4, 3/4),
  (3/2, 1)
- MC1: (1/2, 1/2), (3/4, 3/4), (1, 1), (5/4, 9/8),
  (3/2, 5/4)
- MC2: (1/2, −1/2), (3/4, 1/4), (1, 1), (5/4, 9/8),
  (3/2, 5/4)
- MC3: (1/2, 1/2), (3/4, 3/4), (1, 1), (0, 5/4),
  (−1, 3/2)
- MC4: (1/2, 1/2), (3/4, 3/4), (1, 1), (5/4, 5/4),
  (3/2, 3/2)
- MC5: (0, 1/2), (1/2, 3/4), (1, 1), (5/4, 5/4),
  (3/2, 3/2)

**The θ₀ film dims** (the facet film: the region ∩ {x₁ = 2}
∩ {B⁰ ≥ 0} at t = 0): MC0–MC4: DIM 2 (the rectangles
{x₂ ∈ [0,1]} × {x₃ ∈ [−2, cap]}); MC5: DIM 1 (the collapse
segment {x₂ ∈ [−2,1]} × {x₃ = 1} — the F3c dip).

## §5 The faces and the count contract (frozen; restructured
per the second hand's E2)

- P52-1: the six s-tables, one check per cell: **30**.
- P52-2: VR-1 == the R⁴ HYPOGRAPH enumeration (the rows
  y4 ≤ A, y4 ≤ B), per cell: **30**.
- P52-3: the dual-sup equality s == min(σA-sup, σB-sup),
  per cell: **30**.
- P52-4a: every VR-1 CANDIDATE attainer's projection on
  the shadow-polygon boundary (vertex/edge/corner, never
  interior), per cell: **30**.
- P52-4b: the UNIVERSAL face-level interior check at
  t ≠ 0 (the LP: max uniform shadow-slack δ over
  {region ∧ A ≥ s ∧ B ≥ s ∧ shadow rows ≥ δ} == 0), per
  cell: **24** (6 families × the 4 NON-ZERO t; the
  original count said 25 — TS has four non-zero values).
- P52-4c: the t = 0 designed film-collapse census: the
  universal δ > 0 at MC0–MC4 (the argmax = the full
  2-d film) and δ == 0 at MC5 (the collapsed argmax):
  **6**.
- P52-5: the census pairs (x2max, x3max), per cell: **30**.
- P52-6: the θ₀ film dims: **6**.
**TOTAL = 186 checks.** The engine recomputes the count
statically BEFORE the run and asserts 186 after.
**[Correction (p52-0), dated 2026-11-19, pre-registration —
THE SMOKE CATCH: the engine's first (pre-registration)
smoke run reported 186 checks vs the drafted 187 — the
STATIC-COUNT AUDIT discipline (define the faces in the
engine, count, reconcile the draft) caught the arithmetic:
P52-4b is 24 (6 families × the 4 non-zero t values of
TS), not 25; the second hand's T4 had verified the
arithmetic 30+30+30+30+25+6+30+6 = 187 CONSISTENTLY but
the SEMANTIC cell count (24 + 6 = 30 cells for the
universal faces) had not been reconciled — recorded here
as the unit's first process catch. The face LIST was
always correct; only the total changes 187 → 186. The
smoke itself: 186/186 ALL PASS, ZERO value catches (every
s-cell, VR-1 == R⁴, the dual-sup equality, the candidate
boundary, the universal 24 + the t = 0 census, the
census pairs, the film dims).]**

## §6 Cost accounting

The spot-check (the same computation, plus the shadow
classification) ran in seconds (single process, exact
Fractions, tiny LPs: ≤ 10 constraints, C(10,3) vertex
candidates). The pre-registration smoke of the engine
itself: **186/186 ALL PASS, 5.0 s** (the (p52-0) count
catch, see §5). The registered run: the same ± negligible.

## §7 Honest scope

- The laws are registered for THESE families in THIS frame
  (the F3 tilt skeleton; one A; two B variants). The
  multi-cap law statements are the per-family closed
  forms + the cross-laws at the 30 specimen cells; the
  GENERAL dim-2 dual-sup theorem over all films is NOT
  claimed (the completeness question — a non-coupler
  failure family at dim 2 — stays OPEN, the probe-51
  scope verbatim one level up).
- L52h is the boundary half of the (λ14) projection
  architecture (the attainer is a boundary point); the
  FULL vertex-to-polygon-VERTEX refinement (the optimum
  attained at a VERTEX of the 3-d LP, projecting to the
  polygon's vertex/edge structure) is NOT separately
  claimed here — the VR-1 attainer list includes balance
  points by construction, and what the machine checks is
  the candidate-boundary convention (30 cells) + the
  UNIVERSAL no-interior law at t ≠ 0 (25 cells) + the
  t = 0 film-collapse census (6 cells, the designed
  degeneration recorded, not excluded) — the second
  hand's E2 restructure.
- The gap-(ii) forcing CHAIN (the quiet root's branch
  margins, the (λ9b) child jump) is NOT recomputed here:
  MC5 registers the QUIET ROBUSTNESS (s ≡ 0 under extra
  caps) and CITES probe 17's F3c chain; the all-quiet ⟹
  collapse general argument remains OPEN (the scoping
  note's residue).
- The d = 2 citations ((λ10), (λ14), F3b/F3c, probe 51)
  stand unchanged; no frozen text edited.

## §8 Registration plan

Draft (this file) → THE GENUINE SECOND HAND ((λ54),
GLM-5.3#low compute-first self-contained prompt: its own
engine; re-derive the closed forms; reproduce the tables;
audit the law statements + the count) → dated corrections
→ REGISTRATION (the engine with the frozen docstring; the
commit) → the run (output verbatim) → records (finding
104, CRITIC 74, the M007 addendum 43, STATE, cycles).

— drafted 2026-11-19 (the M009-unit-B window + 1; all
tables machine-confirmed BEFORE freezing; no frozen file
altered).
