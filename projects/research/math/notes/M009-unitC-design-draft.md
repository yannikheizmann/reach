# M009 UNIT C — THE LEVEL-2 LIFT (QUEUE ITEM 2): THE SECOND-LEVEL READER-BIAS WALL INVENTORY
## Design draft (pre-registration), dated 2026-11-19

## §0 Conventions and the dated process record

- All arithmetic exact (Fractions); CPU (Apple M1); no
  floats; no randomness; no frozen file edited. The
  registered engine (math/m009_unitC_run.py, written at the
  registration commit) reuses the FROZEN exp-022 probe.py
  machinery READ-ONLY (L.structure / P.struct_key — the
  registered drift-free key: dims1 for ALL s + the path dims
  for ALL (s,t) + the FD set + the FD terminal merge
  partition) plus fresh code for the composed-form extrema
  and the anatomy faces. The throwaway pre-registration
  spot-check (math/m009-l2lift-preregistration-spotcheck.py)
  machine-computed every table BELOW before freezing.
- **[Dated honest record 2026-11-19, pre-freeze — THE
  SPOT-CHECK V1 CATCH (a GENUINE first-hand error, caught
  BEFORE freezing]**: the first hand pass derived only the
  FD-relevant branch deaths; the registered key carries ALL
  path dims, and the machine found an EXTRA WALL at L2-D's
  D₃ = −2 — a NON-FD JOINT death (the dupe-line joint
  {t₁≠t₂} on the parent cell (1,1): the slice {x₂ = 0,
  x₁ ∈ [0,2]} meets the reader₃ constraint {x₁−x₂ ≥ −D₃}
  only for D₃ ≥ −2; below, the joint is EMPTY). The
  prediction tables corrected and the census LAW added
  (LC-3: the level-2 wall census is richer than the FD
  census — non-FD joints carry key-change walls). Original
  error preserved in the spot-check file's history; the
  corrected tables below.
- **[Dated honest record 2026-11-19, pre-freeze — the v1
  REFINEMENT]**: the wall at 0 is a DOUBLE EVENT in every
  family (two brackets sharing the position: the zero-form
  bloom + the branch deaths coincide there); the frozen
  tables carry the PER-POSITION BRACKET MULTIPLICITY.
- **[Dated honest record 2026-11-19, pre-freeze — THE
  GENUINE SECOND HAND ((λ55), ses_e0c121082ffeVy1stJNV2Ic24u,
  GLM-5.3#low, landed after ONE silent-return recovery (the
  known finish:length class; the by-sessionID continuation)]
  — ADJUDICATED]**: its own engine (halfplane-list regions;
  vertex enumeration with collinearity; an exhaustive
  critical-value census per (s,t)); CONFIRMED all five
  frozen bracket tables, all 32 §4 ranges, LC-2/LC-4/LC-5/
  LC-6, and the count 59 (T4). FOUR catches, adjudicated
  against the first hand's own machinery:
  - **E1 ACCEPTED**: the −2-wall joint-dims triple is
    (None, 0, **1**) — at D₃ = −2+ε the joint
    ((1,1),(1,0,1)) is the SEGMENT {x₂=0, x₁ ∈ [2−ε, 2]},
    not a point (the first hand's (None,0,0) was wrong).
  - **E2 ACCEPTED — LC-3's "FD SET UNCHANGED" RETRACTED**:
    the −2 wall is a COMPOUND event — the FD joint
    ((1,1),(1,1,1)) is BORN at D₃ = −2 (its t₁=t₂=1
    constraints force x₂ ≥ 0; the max of x₁−x₂ over that
    slice is 2, attained at the point (2,0)) — so the FD
    set DOES change across −2. The non-FD dupe deaths
    ((1,1),(1,0,1)), ((1,1),(0,1,1)) are coincident with it.
  - **E3 HALF-ACCEPTED — the second hand's −1 wall REFUTED
    by adjudication**: its no-aliasing finding is CONFIRMED
    (the ν=1/2 corner wall sits at 4ν = 2, NOT at the
    level-1 plateau 4 — see LC-1′), but its claimed
    interaction wall at −1 is an artifact: its slice used
    {x₂ ≤ 0} (the ν=1 reader₂ form) instead of the ν=1/2
    form {x₂ ≤ −x₁/3}; over the correct slice the max of
    m₁ is D+0, so the ((1,1),(1,0,1)) birth joins the
    0-double. The first hand's own machinery finds NO
    bracket at −1 (the sweep samples −1.125, −0.75 around
    it — a key change would be bracketed; none is).
  - **E4 ACCEPTED — LC-1 RESTATED (LC-1′)**: the wall
    positions are the composed forms' extrema over the
    OTHER-CONSTRAINT-RESTRICTED SLICES (the parent cell ∩
    the other readers' active bit regions), with the
    parent-cell extrema as the special case; the −2 wall
    is a slice-extremum wall, not a parent-cell one.
  The second hand's own honest disclosures: [recorded in
  its report; the ν-slip above is the one material
  self-error identified at adjudication].

- **[Dated honest record 2026-11-19, pre-freeze — THE
  SMOKE (pC-0)]**: the registered engine
  (math/m009_unitC_run.py) compiled; the STATIC COUNT
  AUDIT passed: the declared structures give
  6 + 16 + 6 + 40 + 4 = 72 = the frozen contract (the
  P-C1..P-C5 decomposition recomputed from the family
  tables, not hardcoded totals); the per-family tables
  verified against the draft (midpoints, positions, cells).
  Three dict-closer syntax errors were caught by
  py_compile at the smoke — no run-time significance.

- **[Dated honest record 2026-11-19 — RUN-1 FAILED,
  PRESERVED VERBATIM (math/m009_unitC_run-output-run1-FAILED.txt):
  52/72 checks, 10 FAIL, the run-time count assertion fired]**
  THE FAILURE ANATOMY: every prediction-bearing face PASSED
  — P-C1 6/6 (the bracket tables), P-C2 16/16 (the spike
  census), P-C5 4/4 (the anatomy anchors incl. the (λ55)
  corrections), P-C4 16/20 — and all 10 FAILs were THREE
  ENGINE-IMPLEMENTATION BUGS (mine), not prediction
  failures:
  - **Bug B (the constraint builder)**: the parent-cell
    sign constraints had the bias signs SWAPPED — the
    s_j=1 side needs (−r, +d) and the s_j=0 side (r, −d);
    the engine wrote the opposites. INVISIBLE at d=0
    (hence all 16 generic-skeleton cells passed) and
    exactly wrong for the dead-unit skeleton's d₁=−3
    (the four L2-B/L2-C cells returned the empty set →
    None). Fixed as a DATED layer in cell_constraints.
  - **Bug C (P-C3)**: the closed-form check compared the
    bisection midpoints with EXACT equality — the midpoints
    are wall ± 3/2²⁴ by construction and never exactly the
    wall; all six P-C3 faces failed on 0±tiny while P-C1
    (the tolerance comparison on the same brackets) passed.
    Fixed: the tolerance comparison + the corner values
    COMPUTED from ν (4ν / 2ν₁) rather than hardcoded.
  - **Bug A (P-C4 granularity)**: one combined check per
    cell vs the contract's 40 individual VALUE faces —
    the run-time count assertion caught 52 ≠ 72. Fixed:
    the min and the max as separate faces.
  No frozen table, law, or anchor was refuted by run-1;
  the registered predictions stand unchanged.

## §1 The question and the frame

M009 §7(2): does the level-1 dictionary (exp-022's
strength/corner/bloom/dupe wall inventory + exp-023's
five-type classification) LIFT through the composition to the
SECOND-LEVEL READER's OWN parameters, or do new wall types
appear at level 2? Every registered exp-022 family freezes
the level-2 reader biases at ZERO — the level-1 dictionary's
BIAS walls (the strength δ₁ = ±4, the corner 2(|1−ν|+|1+ν|))
have no level-2 analog on the books. THE FRAME: the
registered exp-022 skeleton [2,2,3,1]; box [−2,2]²; the out
row (1,−1,1) bias 0; the level-1 units and the reader rows
per family; THE SWEEP PARAMETER = the first (or third)
reader row's bias D. The carrier-relative law (the bridge
note §B) predicts: the walls are the COMPOSED masked forms'
extremum-on-the-parent-cell degeneracies — the positions
follow the composed carriers.

## §2 The families

All with the reader rows (1,−ν₁),(1,−ν₂),(0,1) and biases
(D,0,0) — except L2-D: (0,0,D) — and the sweep line the 33
sample points {−6 + 12·i/32}:

- **L2-A** (the generic skeleton): r₁=(1,1), r₂=(1,−1),
  d₁=d₂=0; ν₁=ν₂=1; sweep D = the first reader bias.
- **L2-B** (the dead-unit skeleton): axis rows
  r₁=(1,0), r₂=(0,1), d₁=−3, d₂=0; ν₁=1, ν₂=2; sweep D.
- **L2-C** (the carrier-position law): L2-B with ν₁=1/2.
- **L2-D** (the third reader row): the L2-A skeleton; sweep
  D = the (0,1)-row's bias D₃.
- **L2-E** (the corner lift): the L2-A skeleton with
  ν₁=ν₂=3/2; sweep D = the first reader bias.
- **L2-F** (the no-aliasing regime — PROMOTED at the (λ55)
  adjudication, machine-confirmed by BOTH engines): the
  L2-A skeleton with ν₁=ν₂=1/2; sweep D = the first
  reader bias. Samples the |ν| < 1 regime where the
  level-2 corner law DIVERGES from the level-1 closed form
  (LC-1′).

## §3 The laws (hand-derived, machine-confirmed pre-freeze)

**LC-1′ THE LEVEL-2 STRENGTH/CORNER LAW (restated after the
(λ55) E4/E3 adjudication).** The reader-bias walls are the
composed masked forms' EXTREMUM-DEGENERACIES over the
OTHER-CONSTRAINT-RESTRICTED SLICES — the parent cell ∩ the
other readers' active bit regions — with the parent-cell
extrema as the special case (slice = whole cell). THE
STRENGTH LIFT: L2-A/L2-F's −4 wall = the max of the composed
form over the (1,·)/(·,1) cells. THE CORNER LIFT — THE
REGIME DIVERGENCE (the unit's sharpest law): the level-2
corner wall sits at **4|ν| for every tested ν ∈ {1/2, 1,
3/2} — NO |ν| < 1 ALIASING**: the level-1 corner law
2(|1−ν|+|1+ν|) plateaus at 4 for |ν| ≤ 1 because the box
corners (±2, ∓2) attain it; the level-2 parent cell (1,1)
EXCLUDES those corners (x₂ ∈ [−x₁, x₁] with x₁ ≥ 0), so the
level-2 corner wall keeps moving as 4ν through the regime
where the level-1 wall is frozen. The dictionary's TYPE
lifts through the composition (a corner wall exists, its
position follows the composed carrier on the CARRIER SET);
the CLOSED FORM changes regime — exactly the carrier-relative
law's content: walls are properties of carrier sets, and the
level-2 carrier set is genuinely different from the box.

**LC-2 THE CARRIER-POSITION LAW.** The ν₁-dependent wall of
L2-B/L2-C sits at 2ν₁ (ν₁=1 → 2; ν₁=1/2 → 1): the wall
position follows the composed carrier −ν₁x₂+D on the (0,1)
cell — the level-2 confirmation of the bridge law (walls
follow the carriers, not the lines).

**LC-3 THE NON-FD JOINT WALLS (corrected after the (λ55)
E1/E2 adjudication).** The level-2 key-change census is
RICHER than an FD-relevant census: the L2-D wall at
D₃ = −2 is a COMPOUND event — the FD joint ((1,1),(1,1,1))
is BORN there (a slice-extremum birth: its t₁=t₂=1
constraints force x₂ ≥ 0, over which max(x₁−x₂) = 2 at the
point (2,0)) WHILE the non-FD dupe-line joints
((1,1),(1,0,1)) and ((1,1),(0,1,1)) DIE (the slice
{x₂=0} ∩ {x₁ ≥ −D₃} empties below). The first pass missed
the wall entirely by tracking only FD-relevant branch
deaths — the methodological law stands: the census must
track ALL (s,t) joint degeneracies. The PURE non-FD wall
(the birth and the deaths de-aligned — a key change with
the FD set untouched) is un-sampled by the frozen families
(honest open).

**LC-4 THE ZERO-FORM BLOOM AT LEVEL 2 (the dropped-unit
bloom).** On the parent cells that drop the row's only read
unit (the (·,0) cells for the reader₃ row; the (0,0) cell
for reader₁ in the dead-unit skeleton), the composed form is
the CONSTANT D: at D = 0 the zero form admits BOTH bits (the
double-cover) — the bloom ON-WALL; the level-2 bloom
coincides with the branch deaths at 0 in every family (the
DOUBLE EVENT of §0).

**LC-5 THE SPIKE CENSUS.** Every distinct wall position
across the five families is an ON-WALL SPIKE (the wall-point
key ∉ {left flank, right flank}; 13/13 machine-confirmed
pre-freeze) — the level-2 walls join the exp-023 P6 spike
census (all terminal-coincidence walls spikes; the dupe tie
the only through wall).

**LC-6 THE HONEST OPEN (the new-type question).** No NEW
dictionary TYPE observed at these loci: every event is a
feasibility flip (a region birth/death — FD or non-FD joint;
the compound events included), a zero-form bloom, or a
slice-extremum degeneracy covered by the feasibility type —
the five-type dictionary COVERS the level-2 reader-bias
walls at the registered skeletons, with the LC-1′ regime
divergence as the honest SHARPENING (type lifts; closed form
regime-diverges). This is a LOCUS-BOUNDED negative, not a
completeness claim: the reader-COEFFICIENT walls at level 2
(beyond the registered ν-sweeps), the ν < 0 corner regime,
the d = 3 lift, and the depth-3 composition remain OPEN
(the queue).

## §4 The frozen tables (machine-confirmed by the first
hand's spot-check v2 AND the (λ55) second hand's own
engine; L2-F confirmed by both at adjudication)

The bracket tables (the ordered bracket midpoints; a
position listed twice = a DOUBLE event):
- **L2-A**: (−4, 0, 0, 4) — the strength pair ±4, the 0
  double (the bloom + the (1,0)/(0,1)-cell branch deaths).
- **L2-B**: (0, 0, 2) — the 0 double, the 2ν₁ = 2 wall.
- **L2-C**: (0, 0, 1) — the 0 double, the 2ν₁ = 1 wall.
- **L2-D**: (−4, −2, 0, 0) — the −4 strength wall, the −2
  COMPOUND wall (the FD birth + the dupe deaths), the 0
  double.
- **L2-E**: (−4, 0, 0, 6) — the −4 wall, the 0 double, the
  +6 = 4ν corner wall.
- **L2-F**: (−4, 0, 0, 2) — the −4 strength wall, the 0
  double, the +2 = 4ν corner wall (machine-confirmed by
  both engines at adjudication).

The composed-form ranges on the parent cells (the
closed-form extrema; the evaluation point D* = −1 for the
engine's value faces):
- L2-A (reader₁'s form): (1,1): 2x₂+D ∈ [D−4, D+4];
  (1,0): (x₁+x₂)+D ∈ [D, D+4]; (0,1): (x₂−x₁)+D ∈
  [D−4, D]; (0,0): the constant D.
- L2-B: (0,1): −ν₁x₂+D ∈ [D−2ν₁, D] = [D−2, D] at ν₁=1;
  (0,0): the constant D.
- L2-C: (0,1): [D−1, D] at ν₁=1/2; (0,0): the constant D.
- L2-D (reader₃'s form): (1,1): (x₁−x₂)+D₃ ∈ [D₃, D₃+4];
  (1,0): the constant D₃; (0,1): (x₁−x₂)+D₃ ∈ [D₃, D₃+4];
  (0,0): the constant D₃.
- L2-E (reader₁'s form): (1,1): −(1/2)x₁+(5/2)x₂+D ∈
  [D−6, D+4]; (1,0): (x₁+x₂)+D ∈ [D, D+4]; (0,1):
  −(3/2)(x₁−x₂)+D ∈ [D−6, D]; (0,0): the constant D.
- L2-F (reader₁'s form): (1,1): (1/2)x₁+(3/2)x₂+D ∈
  [D−2, D+4]; (1,0): (x₁+x₂)+D ∈ [D, D+4]; (0,1):
  −(1/2)(x₁−x₂)+D ∈ [D−2, D]; (0,0): the constant D.

The anatomy anchors (frozen; CORRECTED after the (λ55)
adjudication):
- **The −2 wall (L2-D)** [E1/E2 corrections]: the joint
  ((1,1),(1,0,1))'s dims at D₃ ∈ {−2−ε, −2, −2+ε} =
  **(None, 0, 1)** (empty below; the point (2,0) at the
  wall; the segment {x₂=0, x₁ ∈ [2−ε, 2]} above); the FD
  set diff fd(D₃=−1) − fd(D₃=−3) = **EXACTLY
  {((1,1),(1,1,1))}** (the slice-extremum FD birth).
- **The −4 wall (L2-A)**: fd(D=−3) − fd(D=−5) = EXACTLY
  {((1,1),(1,1,1)), ((1,0),(1,1,0)), ((1,0),(1,1,1))} (the
  (1,·)-cell t₁=1 FD joints die; the (1,1)-cell keeps only
  the t=(1,1,1) joint alive at D=−3, the (1,0)-cell keeps
  both t₃ bits alive via the reader₃ zero form).
- **The dims1 stability**: dims1 ≡ 2 for all four parents at
  every sample of the L2-A/L2-D/L2-E/L2-F lines (the reader
  bias never touches the level-1 structure); the L2-B/C
  lines: dims1[(1,·)] = None, dims1[(0,·)] = 2.

## §5 The faces and the count contract (frozen; the L2-F
promotion + the (λ55) corrections applied)

- P-C1: the six bracket tables (positions AND
  multiplicities): **6** checks.
- P-C2: the SPIKE classification at the distinct positions
  (L2-A 3, L2-B 2, L2-C 2, L2-D 3, L2-E 3, L2-F 3):
  **16**.
- P-C3: the closed-form position laws (L2-A {−4,0,4}; L2-B
  {0,2ν₁} at ν₁=1; L2-C at ν₁=1/2; L2-D {−4,−2,0}; L2-E
  {−4,0,4ν=6}; L2-F {−4,0,4ν=2} — the LC-1′ no-aliasing
  face): **6**.
- P-C4: the composed-form per-cell ranges at D* = −1 (the
  exact (min,max) values): L2-A 8, L2-B 4, L2-C 4, L2-D 8,
  L2-E 8, L2-F 8: **40**.
- P-C5: the anatomy anchors: the −2-wall joint-dims triple
  (None, 0, 1) (1), the FD diff across −2 =
  {((1,1),(1,1,1))} (1), the −4-wall FD diff (the exact
  3-joint set) (1), the dims1 stability along the lines
  (1): **4**.
**TOTAL = 72 checks.** The engine recomputes the count
statically BEFORE the run and asserts 72 after. [The
pre-L2-F contract was 59 — the (λ55)-confirmed arithmetic
with 5 families; the promotion adds P-C1 +1, P-C2 +3,
P-C3 +1, P-C4 +8: 59 + 13 = 72 — the static-count audit
discipline applied to the change itself.]

## §6 Cost accounting

The spot-check (v1 + v2): the five 33-point sweeps with
depth-20 exact bisections + the spike checks —
wall-clock well under a minute each on the M1 (the
registered run adds the composed-form extrema and the
anatomy faces: the same order).

## §7 Honest scope

- SIX line sweeps at TWO registered skeletons (the U1
  generic and the U3 dead-unit); the reader-bias parameter
  only. The reader-COEFFICIENT walls at level 2 (beyond the
  registered ν-sweeps), the ν < 0 corner regime, the d = 3
  lift, and the depth-3 composition are NOT claimed (LC-6's
  negative is locus-bounded).
- The LC-1′ corner law is sampled at ν ∈ {1/2, 1, 3/2}: the
  level-2 wall 4ν at all three (NO |ν| < 1 aliasing — the
  regime divergence from the level-1 closed form
  2(|1−ν|+|1+ν|), which plateaus at 4 for |ν| ≤ 1). The
  ν < 0 regime and the de-aligned pure-non-FD wall remain
  un-sampled (open).
- **The merge-partition semantics caution (the (λ55) T5
  flag, recorded)**: the draft's key definition groups FD
  paths by EQUAL TERMINAL AFFINE FORMS; the registered
  machinery's state identity is internal to
  build_dadd_full. No merge-partition-driven wall was
  observed at any of the six lines (all walls are dim-flip
  driven, confirmed by both engines); if a future unit
  targets partition-driven walls, the state-identity
  semantics must be pinned first (do not guess).
- The reader₂ row's parameter ν₂ is INERT on the D-lines by
  design (its bias is fixed 0 and its composed form's range
  never involves D): the L2-B/C families choose ν₂=2 as a
  genericity witness only — the walls of the D-sweep come
  from reader₁ (and the constant-form cells); the ν₂-walls
  themselves are the REGISTERED U3/U4 ν-sweeps, not
  re-registered here.
- The exp-022/023 citations stand unchanged; no frozen file
  edited; the machinery reused read-only.

## §8 Registration plan

Draft (this file) → THE GENUINE SECOND HAND ((λ55), —
DONE, adjudicated above: E1/E2/E4 accepted, E3 half-refuted,
all tables confirmed, L2-F promoted) → REGISTRATION (the
engine with the frozen docstring; the commit) → the run
(output verbatim) → records (finding 105, CRITIC 75, the
M009 §7(2) completion note, STATE, cycles).

- **[Dated record 2026-11-19 — RUN-2 ALL PASS
  (math/m009_unitC_run-output-run2.txt +
  m009_unitC_results.json)]**: **72/72 checks PASS, exit 0,
  9.8 s** (Apple M1, CPU-only) — P-C1 6/6 (the bracket
  tables with multiplicities), P-C2 16/16 (the SPIKE census
  at every distinct wall), P-C3 6/6 (the closed-form laws,
  the corner values COMPUTED from ν: 4ν ∈ {2, 4, 6} at
  ν ∈ {1/2, 1, 3/2} — the LC-1′ no-aliasing regime
  divergence), P-C4 40/40 (the composed-form per-cell
  ranges at D* = −1), P-C5 4/4 (the −2-wall compound-event
  anatomy: the joint-dims triple (None, 0, 1) + the FD
  birth {((1,1),(1,1,1))}; the L2-A −4-wall 3-joint FD
  diff; the dims1 stability). THE COUNT CONTRACT HELD:
  static 72 = run-time 72. THE UNIT IS COMPLETE: the
  level-1 wall dictionary LIFTS through the composition
  (types covered; the corner closed form regime-diverges
  per LC-1′); the honest new-type negative stands
  (locus-bounded).

— run-2 recorded 2026-11-19.

— drafted 2026-11-19 (the probe-52 window + 1; the tables
machine-confirmed BEFORE freezing; the v1 catch honestly
recorded; no frozen file altered).
