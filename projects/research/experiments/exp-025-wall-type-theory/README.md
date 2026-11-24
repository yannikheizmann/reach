# exp-025 — The wall-type theory unit (M005 Remark 3, conjectures
# (i)/(iii) of exp-022's analysis)

Status: **SCOPED + PROBE PRE-REGISTERED** (this file; the probe runs
after this registration — the standard probe → registration →
second-hand-at-birth → run protocol). Design document:
math/notes/M005-remark3-wall-theory-scoping.md (the target theorems,
the proof skeleton, the census plan — READ THAT FIRST).

## The unit's question

Is exp-022's four-type wall taxonomy {W1 box-extremal degeneracy,
W2 zero-form locus, W3 live-set wall, W4 terminal-coincidence}
COMPLETE for the machinery's structural class — i.e., does every
structural-class wall in a THIRD family (genuinely new tilt
geometry) classify into the list, with the gate ordering (G1
parent-liveness, G2 vertex-feasibility) explaining every
shadowing? Any unclassifiable event = the census refutation
this unit is built to seek.

## The third family (T3)

Skeleton [2,2,3,1] (machinery-identical to exp-022): level-1
r₁ = (1,1), r₂ = (2,−1) (non-rotation, non-axis generic tilt;
d₂ = 0), level-2 the standard reader rows (1,−ν),(1,−ν),(0,1),
out (1,−1,1). Box [−2,2]², exact Fractions. Instrument: the
REGISTERED drift-free structural key (exp-022 probe.py
struct_key, imported VERBATIM).

## The masked forms (hand, exact)

- Reader rows 1,2 (dupe): m₁ = u₁ − ν·u₂ = (1−2ν)x₁ + (1+ν)x₂ + δ₁.
- Reader row 3: m₃ = u₂ = 2x₁ − x₂ (δ₁-free).
- Level-1: u₁ = x₁ + x₂ + δ₁; u₂ = 2x₁ − x₂.

## PRE-REGISTERED PROBE PREDICTIONS (frozen in this file BEFORE
## the probe run)

The candidate-generation law (the W1/W3 mechanism, per ν): a
wall can occur only where a masked form's value at a FIXED vertex
of a parent region vanishes. Fixed vertices here: the four box
corners + the u₂-line/box-edge points (1,2), (−1,−2) (the u₂-line
2x₁ = x₂ meets the box edges there). The u₁∩u₂ line intersection
moves with δ₁ and carries m₁ = −ν·u₂ ≡ 0 there identically (a
moving-vertex locus, never a transversal candidate). Hence:

  candidates(ν) = {−u₁(c) : c box corner} ∪ {−m₁^ν(v) : v fixed}
                = {−4, 0, +4} ∪ {2ν−4, 4−2ν, 6ν, −6ν, −3, +3}.

- **P-T3-1 (strength walls, all ν):** brackets matching δ₁ = ±4
  at EVERY probed ν ∈ {−3/2, −1, 0, 1/2, 1, 3/2, 2} (u₁'s box
  corners (±2,±2); r₁ unchanged from U1).
- **P-T3-2 (the sharp fully-derived case):** at ν = 1/2 the wall
  set is EXACTLY {−4, −3, 3, 4}. Derivation: the (1,1)-region
  fixed-vertex candidates 2ν−4 = −3 (vertex (2,2)) and 6ν = 3
  (vertex (2,−2)) are both transversal-visible (u₁ strictly > 0
  at the vertex at the candidate δ₁ for ν > 0); every other
  candidate collapses onto ±3 or ±4 (4−2ν = 3, −6ν = −3) or is
  boundary-absorbed (the (1,2)/(−1,−2) pair at ±3: their
  crossings ride the moving u₁-constraint boundary — the
  two-sided pocket analysis shows m₁ ≤ 0 on the (0,1)-region on
  BOTH sides, equality at a moving boundary vertex: absorbed);
  the δ₁ = 0 u₁-corner candidates are self-shadowed (u₁'s sign
  on each parent region is its own defining constraint).
- **P-T3-3 (containment, all ν):** every MEASURED wall bracket
  matches an element of candidates(ν). A measured wall NOT in
  candidates(ν) = the census refutation (a candidate fifth type)
  — the primary sought outcome.
- **P-T3-4 (recorded classification):** for every measured
  wall: the (form, vertex) pair and the gate status
  (transversal-visible / boundary-absorbed / parent-dead-shadowed
  / self-shadowed). The per-ν measured sets for ν ≠ 1/2 are
  EXPLORATORY census data (recorded, not predicted) — they feed
  the visibility analysis (the unit's Step-3) and the formal
  registration, NOT verdicts of this probe.

Scan design: ν ∈ {−3/2, −1, 0, 1/2, 1, 3/2, 2}; δ₁ over [−6, 7]
in 27 exact steps of 1/2; bisection depth 20 per bracket; wall
location check via bracket-matches-prediction (the exp-022
helpers, copied VERBATIM with provenance noted).

## Honest notes (pre-run)

- The ν = 0 line sits ON the W2 bloom locus (m₁|_{s₁=0} ≡ 0):
  the class there may differ from both ν-neighbors at every δ₁;
  the δ₁-scan prediction is still P-T3-1/P-T3-3 (containment);
  any extra events are census data.
- The corner candidates at ν < 0 are expected parent-dead-shadowed
  (2ν−4 < −4, 6ν < 0 with the (1,1)-parent dead past −4 — the E24
  gate structure) — recorded, not pre-judged: P-T3-3 containment
  plus P-T3-2 are the falsifiable verdicts of this probe.

## PROBE RESULTS (2026-11-19, run AFTER the pre-registration
## above; probe.py + probe-output.txt preserved verbatim)

**23/23 checks PASS** (wall-clock 17.5 s, exact Fractions,
bisection depth 20). The census's PRIMARY OUTCOME: **P-T3-3
OVERALL PASS — no measured wall outside the candidate law; the
four-type taxonomy {W1..W4} survives the third family.** Measured
wall sets (all ν ∈ {−3/2, −1, 0, 1/2, 1, 3/2, 2}): exactly
{−4, −3, 3, 4} at every ν, plus +6 at ν = 1 only. Every bracket
classifies into the (form, vertex) candidate list.

Findings recorded (with two honest first-hand corrections):

- **F-T3-A (the ν-independent ±3 pair — the new geometry).** The
  walls at δ₁ = ∓3 at EVERY ν are governed by m₁ at the
  u₂-line/box-edge vertices (1, 2) resp. (−1, −2): candidates
  −m₁(1,2) = −3 and −m₁(−1,−2) = +3, ν-INDEPENDENT (the vertices
  are fixed and the δ₁-coefficient of m₁ is 1). This is a NEW
  wall-locus geometry vs U1 (whose corner walls were the
  ν-dependent 2(|1−ν|+|1+ν|)); same TYPE (W1 box-extremal
  degeneracy at a region vertex), new vertex family — instance-
  level novelty, not a fifth type.
- **F-T3-B (the ν-varying corner candidates are shadowed).** The
  (1,1)-corner candidates 2ν−4 (vertex (2,2)) and 4−2ν ((−2,−2))
  produced NO wall at any probed ν where distinct from ±3/±4
  (e.g. −2 at ν=1, −1 at ν=3/2); −6ν ((−2,2)) never visible
  (u₂-infeasible vertex, the E24 gate); +6ν (vertex (2,−2))
  VISIBLE at ν=1 (+6) — the one ν-dependent corner wall in
  range. Hand account (recorded for the unit's Step-3): at the
  shadowed crossings the m₁ ≥ 0 pocket on the (1,1)-region
  persists across the candidate via another live vertex — e.g.
  at ν=1, δ₁=−2 the (1,2)-pocket keeps both signs present.
- **CORRECTION 1 (governing-vertex attribution in P-T3-2's
  derivation).** The pre-registered derivation attributed ν=1/2's
  −3/3 walls to the (2,2)/(2,−2) candidates (2ν−4 = −3, 6ν = 3,
  coincidences at ν=1/2). The measured evidence (walls at ±3 at
  EVERY ν) shows the governing pair is the ν-independent
  (1,2)/(−1,−2) family; the ν=1/2 coincidences made the SET
  prediction correct while the attribution was replaceable. The
  set-level prediction P-T3-2 stands as PASSED; the attribution
  is corrected here.
- **CORRECTION 2 (the pre-run scratch "boundary-absorbed" call
  was wrong — caught by the machinery, not recorded in the
  pre-registration).** My exploratory pre-run hand analysis
  predicted the (1,2)-candidate absorbed (m₁ ≤ 0 on the (0,1)-
  region on both sides); the machinery shows the flip is carried
  by the (1,1)-REGION (at δ₁ > −3 the point (1,2) enters the
  (1,1)-region: u₁(1,2) = 3+δ₁ ≥ 0, u₂ = 0, closed convention)
  — the E24-class lesson again: check ALL parent regions before
  judging a vertex crossing. (Noted here because the wrong call
  was made in the design reasoning, not in a registered
  prediction — the registered P-T3-2 set was correct.)
- **F-T3-C (the strength walls and the 0-candidates).** ±4 at
  every ν (u₁ corners) ✓; δ₁ = 0 (u₁-corner crossings at
  (2,−2)/(−2,2)) never a wall — self-shadowed as predicted (u₁'s
  sign on each parent region is its own defining constraint).

NEXT (the unit's protocol): the Step-3 visibility analysis
written as the gated-transversality lemma (which candidate
vertices carry walls and which are shadowed, per parent region);
then the (ν₁,ν₂)-plane coincidence sub-census (F-5's
generalization under the tilt); then the formal registration +
the second hand AT BIRTH. The probe evidence: probe-output.txt
(verbatim). This unit runs alongside the Claim-A formal unit
(the portfolio cadence sample for this window).

## DATED ADDENDUM (2026-11-19, Step-3 verification probe — the
## ±3-wall mechanism CORRECTED; the tilt-split parent-death walls)

Step-3 hand analysis (this window) re-derived the ±3 walls from
the region geometry and found a misattribution in F-T3-A above;
the machine verification (exp025_step3.py, temp scratch; 15/18 —
H1–H3 PASS, H4/H5 FAIL recorded honestly) CONFIRMS the corrected
mechanism and catches a further compound subtlety:

- **F-T3-A CORRECTED: the ±3 walls are PARENT-DEATH walls, not
  m₁ crossings.** The (1,0)-parent region {u₁ ≥ 0} ∩ {u₂ ≤ 0}
  dies at δ₁ = −3: max_B {u₂≤0} u₁ = 3 + δ₁, attained at the
  u₂-line/box-edge point (1,2) (machine: dims1[(1,0)] 2 → None
  across −3, at every probed ν ∈ {0, 1/2, 3/2} — ν-independent ✓);
  mirror: the (0,1)-parent dies at +3 (vertex (−1,−2)). The box
  strength walls ±4 are the (1,1)/(0,0) deaths. THE TILT SPLITS
  the parent-death walls from the box strength walls: for U1
  (r₂=(1,−1)) max_{u₂≤0-side} u₁ = 4 ALIASES the box max, so U1
  never showed a −3 wall; the generic tilt r₂=(2,−1) separates
  them. Same TYPE (W1: the u₁-form's region-CONSTRAINED extremal
  degeneracy — "strength wall" generalized from box-constrained
  to side-constrained), new LOCUS formula δ₁ = −max{u₁ : u₂-side,
  box}, and a new instance family (the split-strength walls).
- **The F-T3-A m₁-attribution was a VALUE COINCIDENCE** (m₁(1,2)
  = 3+δ₁ = u₁(1,2) since u₂(1,2) = 0 — the candidates coincide
  numerically; the containment check P-T3-3 passed for the
  u₁-form reason). The candidate law itself must be CORRECTED
  in the formal registration: the u₁-part of candidates(ν) must
  be u₁'s extrema over ALL side-constraint geometries
  ({−max/−min over each u₂-side} ∪ {box corners}) — i.e.
  {−4, −3, +3, +4} for T3 — not just the box corners.
- **H4/H5 FAIL (honest record — a THIRD first-hand
  oversimplification caught by the machinery this window):** the
  −3 event is COMPOUND. Besides the (1,0)-death, the (1,1)-
  region's t₃=0 joint pocket — the u₂-line segment within
  {u₁ ≥ 0} — vanishes at the same locus (max of u₁ along
  {u₂ = 0} ∩ box = 3 + δ₁, the SAME extremal crossing): machine
  paths of the (1,1)-parent differ across −3 at every probed ν;
  the FD set differs at ν ∈ {1/2, 3/2}. Both components are W1
  instances at the single geometric degeneracy (the u₁-line
  sweeping past the u₂-line∩box point (1,2); mirror at (−1,−2))
  — a QUADRUPLE-LINE CONCURRENCE (box edge, u₂-line, u₁-line,
  m₁-line all meet (1,2) at δ₁ = −3, every ν). The taxonomy is
  intact (compound W1 event, no new type), but the formal unit's
  wall-event model must allow COMPOUND class changes at a single
  locus (multiple key components flipping together), and the
  gated-transversality lemma must be stated per COMPONENT
  (parent liveness; per-parent joint feasibility), not per wall.
- **The ν=0 "mystery" resolved:** the ±3 walls at ν=0 are the
  same parent deaths (no separate W2 mechanism needed — the
  reader's m₁ degenerates to u₁ there, but the wall carrier is
  u₁'s own extremal crossing).

Step-3 status: the mechanism layer is now machine-verified
(parent-death split walls + compound events). REMAINING for the
lemma: the m₁-side visibility analysis (the pocket-persistence
shadowing of the 2ν−4/4−2ν candidates; the +6ν visibility) as a
stated-and-corroborated rule, and the (ν₁,ν₂) coincidence
sub-census.

## DATED ADDENDUM (2026-11-19, Step-3b — THE GATED-TRANSVERSALITY
## LAW STATED AND MACHINE-CORROBORATED, 8/8; the ν-dependent third
## component of the −3 compound event)

The m₁-side visibility analysis (the Step-3 remainder named above)
is now complete. THE LAW (T3-scoped gated-transversality,
hand-derived, then machine-corroborated — exp025_step3b.py,
pre-registered before the run):

  WALLS(ν) = L1 ∪ L2 where
  L1 = loci where an extremal value of u₁ over a FACE of the
       u₂-arrangement ∩ box crosses 0 (faces: box, each u₂-side,
       the u₂-line segment) — the parent deaths AND the
       boundary-segment deaths. Closed form for T3:
       {−4, −3, +3, +4} (the corrected candidate law of the
       Step-3 addendum, now derived rather than enumerated).
  L2 = loci where a READER form's max or min over a LIVE parent
       region's exact polygon crosses 0 STRICTLY (the t-pocket
       semantics: pocket 2-dim ⟺ max > 0 resp. min < 0).

The two visibility gates are SUBSUMED by the implementation (the
extremal functions run over the true per-δ₁ vertex sets, so
infeasible vertices never contribute — the FORM-GATE — and
non-extremal crossings never flip the strict sign — POCKET
PERSISTENCE). Neither gate is an extra rule: it is the geometry.

- **RUN 1 (4/8, honest record, preserved verbatim in
  exp025_step3b-run1-output.txt):** every ν ∈ {1/2, 1, 3/2, 2}
  produced the locus −201326591/67108864 = −3 + 2⁻²⁶ — the
  BISECTION LIMIT artifact, not a wall: at −3 the on-wall point
  keeps the OLD strict sign (max = 0 counts as "not > 0"), so the
  bisection converges to −3 from above without reaching it. The
  artifact exposed a REAL discovery before being fixed
  computationally: the law predicts an L2 crossing AT −3 for
  every ν ≥ 1/2 — **a THIRD, ν-DEPENDENT component of the −3
  compound event** the Step-3 hand account missed: the m₁
  t₁=1-POCKET BIRTH on the (1,1)-region (below −3 the region
  loses the vertex (1,2) and for ν > 1/2 no vertex keeps
  max m₁ > 0; for ν < 1/2 the (2,2) corner value 4−2ν+δ₁ stays
  positive across −3, so no birth — at ν ≤ 0 the L2 side is
  entirely empty). The compound-event model of the formal unit
  gains its third named component: (i) the (1,0)-parent death
  [ν-independent], (ii) the (1,1)-region t₃=0-segment death
  [ν-independent], (iii) the m₁ t₁=1-pocket birth on the (1,1)-
  region [ν ≥ 1/2]. RUN 2 (exact root extraction: the extremal
  is affine on the open bracket, two evaluations + interpolation
  give the exact locus) — **8/8 PASS**: the law's WALLS equal the
  measured census set at every ν ∈ {−3/2, −1, 0, 1/2, 1, 3/2, 2}.
- **The per-ν L2 attribution (run 2):** ν ≤ 0: L2 = ∅ (the ν=0
  reader bloom — the (1,1)-form degenerates to u₁ = self-shadowed;
  the (0,0)-forms ≡ 0); ν=1/2: L2 = {−3, +3} (both coinciding
  with L1 — the 6ν=3 candidate is the same locus as the parent
  death); ν=1: L2 = {−3, +6} (the +6 = the m₁-min crossing at
  (2,−2), the ONLY genuinely new reader wall in the family);
  ν ∈ {3/2, 2}: L2 = {−3}. The shadowed candidates 2ν−4 (pocket
  persistence via (1,2)) and 4−2ν / −6ν (form-gate: their
  vertices (−2,−2) resp. (−2,2) are never live-(1,1)-region
  vertices at the crossing) produce no loci at any probed ν.
- **The −6ν form-gate hand error (process record, caught BEFORE
  any registration):** my first m₁-side account claimed −6ν
  VISIBLE at ν=1 (a max-crossing of the (1,1)-FORM over the
  (0,0)-REGION at (−2,2)) — WRONG: reader forms are PER-PARENT
  (at (0,0) all three reader rows read ≡ 0 — the c≡0 bloom; the
  mixed parents read single u's whose zero sets are their own
  region boundaries, self-shadowed; only the (1,1)-parent reads
  the δ₁-sensitive form m₁ = u₁ − νu₂). Caught by re-checking
  against the measured census before writing. The E24-class
  per-parent lesson, FIFTH strike this window.
- **The law's falsifier was sought and not found:** the probe's
  purpose was to seek the law's gaps (e.g. an unmodeled
  W4 terminal-coincidence wall would fail P-S3b-1). None in T3:
  the law is COMPLETE for this family — the taxonomy {W1..W4}
  needs no fifth type here, and W4 contributes no wall at any
  probed ν.

Step-3b status: the gated-transversality law is
stated-and-corroborated (mechanism + visibility + compound-event
components, all machine-checked against the frozen census).
REMAINING for the unit: the (ν₁,ν₂)-plane coincidence sub-census
(F-5 generalization under tilt: which candidate loci coincide at
which (ν₁,ν₂) — the ν=1/2 top-edge coincidence is the first
instance), the formal registration, and the second hand at birth.

## DATED PRE-REGISTRATION (2026-11-19, Step-3c — the (ν₁,ν₂)-plane
## coincidence sub-census; written BEFORE the run)

The F-5 generalization test (the scoping note §3's second
deliverable): does the exp-022 coincidence-wall law survive the
tilt r₂=(2,−1)? Net: the T3 level-1 layer at FIXED interior
δ₁=0, the reader GENERALIZED to two independent parameters —
rows (1,−ν₁), (1,−ν₂), (0,1), biases 0, output (1,−1,1) (the
T3 census net with the dupe row de-duplicated).

HAND DERIVATION (the law, u-space-structural hence candidate
tilt-invariant — every terminal is a multiple of u₂ or a
u₁+(·)u₂ form with tilt-independent coefficients): the FD
anatomy: p00 all-zero (bloom); p10 structural dupe (z₁=z₂=u₁,
terminal 0, ν-independent); p01 sign-forced single joint,
terminal per quadrant (+,−) (ν₂+1)u₂ / (−,+) (1−ν₁)u₂ /
(−,−) (ν₂−ν₁+1)u₂; p11 live sets by quadrant with the
slope-order wedges, terminals (1,1,1) (ν₂−ν₁+1)u₂ [ALWAYS-LIVE,
both-slope wedge at the u₂=0 boundary], (0,1,1) −u₁+(ν₂+1)u₂,
(1,0,1) u₁+(1−ν₁)u₂, (0,0,1) u₂. THE PREDICTED WALL LOCI IN THE
(ν₁,ν₂) PLANE (the F-5 law, restated under the tilt):
  (a) blooms νᵢ = 0 (W2 zero-form loci);
  (b) ν₂ = ν₁−1 GLOBALLY (the always-live p11(1,1,1) terminal
      vanishes identically and merges into the zero group; the
      joint is always-FD at every (ν₁,ν₂) — the (u₂=0, u₁>0)
      boundary wedge survives any finite slope);
  (c) the dupe ν₂ = ν₁ ONLY in (+,+) (live-set 3→2 by slope
      order + the terminal merge (1,1,1)≡(0,0,1) both = u₂);
      INERT in (−,−) (t-bits forced, live set {(1,1,1)} both
      sides of the line);
  (d) ν₂ = −1 ONLY in (+,−) (the p01 terminal (ν₂+1)u₂ ≡ 0);
      the mirror ν₁ = 1 is SHADOWED (it would sit in (+,−)
      outside its (−,+) quadrant, where the joint t=(1,0,1)
      does not exist).
Honest pre-run note: my first pass at (the mirror of) law (d)
claimed a vertical ν₁=1 wall — the per-bit masking error AGAIN
(on the tᵢ=0 side the row contributes ZERO, not −zᵢ; the
(0,1,1) terminal is −u₁+(ν₂+1)u₂, never identically zero).
Caught in hand derivation before registration. The recurring
masking lesson, sixth appearance.

PRE-REGISTERED SWEEP PREDICTIONS (walls on each line, sweep
grid [−2,2] in 1/8 steps, bisection depth 20, closed brackets):
  ν₂-sweeps: ν₁=−2: {0}; ν₁=−3/2: {0}; ν₁=−1: {−2, 0};
    ν₁=−1/2: {−3/2, 0}; ν₁=1/2: {−1, −1/2, 0, 1/2};
    ν₁=1: {−1, 0, 1} (the bloom and the always-live law MERGE
    at ν₂=0 here); ν₁=3/2: {−1, 0, 1/2, 3/2}; ν₁=2:
    {−1, 0, 1, 2}.
  ν₁-sweeps: ν₂=−2: {−1, 0}; ν₂=−3/2: {−1/2, 0};
    ν₂=−1/2: {0, 1/2}; ν₂=1/2: {0, 1/2, 3/2}; ν₂=1: {0, 1, 2};
    ν₂=3/2: {0, 3/2}; ν₂=2: {0, 2}.
  Lines ON wall loci (ν₁=0, ν₂=0, ν₂=−1) SKIPPED by design
  (on-wall classes need off-line interpretation; the exp-022
  on-wall paired-event lesson).
  VERDICT RULE: each sweep's measured wall set must EQUAL the
  predicted set exactly. Any off-locus wall = the tilt's
  refutation of the F-5 generalization (the sub-census's sought
  outcome — e.g. tilt-induced cone clipping or a new terminal
  coincidence).

## DATED ADDENDUM (2026-11-19, Step-3c RUN RESULTS — the F-5
## coincidence law SURVIVES the tilt, 15/15; run-1's instrument
## misread preserved)

**15/15 sweeps PASS** (exp025_step3c.py, run 2; exact Fractions,
grid [−2,2] step 1/8, bisection depth 20; output preserved
verbatim in exp025_step3c-run2-output.txt). EVERY measured wall
sits at a pre-registered locus; NO off-locus wall on any of the
15 lines — the tilt r₂=(2,−1) does NOT perturb the coincidence
law (as derived: all terminals are u-space multiples with
tilt-independent ν-coefficients; the tilt only reshapes
feasibility, and at interior δ₁=0 nothing clips).

- **The always-live law ν₂=ν₁−1 is GLOBAL under the tilt**,
  verified in THREE quadrants: (−,−) at (−1,−2) and (−1/2,−3/2);
  (+,−) at (1/2,−1/2); (+,+) at (3/2,1/2) and (2,1); plus the
  bloom-merged instance at (1,0). The always-live claim itself
  held everywhere swept (the (u₂=0, u₁>0) boundary wedge keeps
  p11(1,1,1) FD for all finite slopes, exactly as in U).
- **The dupe wall is (+,+)-ONLY under the tilt**: present at
  (1/2,1/2), (1,1), (3/2,3/2), (2,2); ABSENT at (−1,−1),
  (−1/2,−1/2), (−3/2,−3/2), (−2,−2) (inert in (−,−) — the
  t-bits are forced on both sides of the line there).
- **The p01 law ν₂=−1 is (+,−)-ONLY**: present at ν₁ ∈
  {1/2, 1, 3/2, 2}; the SHADOWED mirror (a would-be ν₁=1 law)
  confirmed ABSENT on the ν₂ ∈ {3/2, 2} sweeps.
- **RUN 1 (0/15, preserved verbatim in exp025_step3c-run1-
  output.txt) was an instrument READING error, not a law
  failure**: the strict rule "bracket count = locus count"
  misread the ON-WALL PAIRED EVENTS (all pre-registered loci
  lie ON the 1/8 grid, so every wall point's on-wall class
  differs from BOTH neighbors → two brackets per locus — the
  exp-022 registered-instrument lesson, and the exact
  phenomenon its analysis.md records). Run 1's own data
  already showed every bracket matching a predicted locus;
  run 2's verdict rule is the registered semantics (every
  locus matched ≥1 bracket AND every bracket matches some
  locus; per-locus counts recorded: 2 = paired interior event,
  1 = grid-endpoint locus). Per the honest-process discipline
  this is recorded as a first-hand instrument slip, caught by
  the data's own structure (the "unmatched" brackets all
  hugging predicted loci was the tell).

Step-3c status: the unit's census deliverables are COMPLETE —
the T3 wall census (23/23), the gated-transversality law
(Step-3b, 8/8), and the coincidence-law generalization (this
addendum, 15/15). REMAINING: the FORMAL REGISTRATION of the
unit's theorems (the scoping note's conjectures (i)/(iii)
verdicts + the compound-event model + the visibility gates) and
the SECOND HAND AT BIRTH.

---

## DATED ADDENDUM — 2026-11-19 (post-registration): the (λ61)
## adjudication + ERRATUM E-R1

The registration's second hand ((λ61), at birth) landed: **REFUTED,
scoped to R-1's all-ν L2-visibility text; CONFIRMED FIRST-HAND and
ACCEPTED.** On the interval 0 < ν < 1/2 — never probed by the first
hand's grid — R-1 both MISSES a real wall (the t-pocket birth at
δ₁ = 2ν−4: machine-evidenced at ν ∈ {1/4, 1/3, 1/5} by both hands) and
ASSERTS a phantom one (6ν: machine-evidenced absent at ν ∈ {1/4, 1/3});
and the +3 mirror pocket component lives on (0, 1/2], not ν ≥ 1/2. THE
CORRECTED ALL-ν LAW: WALLS(ν) = L1 ∪ {min(−3, 2ν−4) : ν > 0} ∪
{max(3, 6ν) : ν > 0} (scan-range restricted; L2 = ∅ for ν ≤ 0).
First-hand verification: lambda61-verify.py 16/16 (8 test ν incl. the
fresh discriminators ν = 2/3 — no wall at −8/3, killing the second
hand's own garbled max-literal — and ν = 7/12; the ν=1/5 bracket-scan
miss diagnosed as an on-wall-key grid artifact, fine re-scan PASS).
L1, all frozen grid verdicts, R-2, R-3 stand. Full record: the ERRATUM
E-R1 layer in REGISTRATION.md; all artifacts frozen in lambda61/.
CRITIC 83 closed; process lesson: interval-blind case analyses
(seventh recurring-error class).
