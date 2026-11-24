# M009 — The equality-locus program (the attack route for the coincidence-wall conjecture; opened 2026-11-19)

Status: **the program is MACHINE-VALIDATED at the exp-023
registered loci** (exp-023 COMPLETE: run-3 ALL PASS 122/122 +
E23-A1 12/12; commits 05a4435, dc014a5). The general transfer
remains CONJECTURE. Sources: exp-022 (F-1..F-7, the wall
inventory + the conjecture list); exp-023 (X-1..X-11 + E23-A1);
M007 addenda 28/30/31 (the walk-margin mechanism), 41 (the
wiring); the E24 dated correction (the vertex gate). M008 (the
wall-law container Λ ⊇ walls) is the general-d companion.

## §1 The object

The wall inventory of the drift-free structural key K(θ) for
level-1 unit readers at d = 2 (exp-022's U1–U5 families; θ = the
unit/mask parameters). A WALL is a θ₀ where K is not locally
constant: either a THROUGH wall (the two flanks differ) or an
ON-WALL SPIKE (the flanks share the key, the wall point differs —
the measure-zero events; detected by the machinery only when a
sample lands exactly on the point, or predicted by equations —
see §4).

## §2 The dictionary (operational definitions, machine-validated)

On the FD paths (fully-determined path instances), with terminal
affine forms v_k (in input coordinates) and branch forms z_i:

- **TIE (a switch ray):** two live FD paths whose NONZERO
  terminal forms are equal ON the locus and unequal at both
  flanks (both paths FD at both flanks). Standing equalities
  (permanent merges — equal at ALL parameters) are NOT events.
- **ZERO-MERGE:** a live terminal form degenerates: v_k ≡ 0 at
  the locus, nonzero + FD at both flanks — the path joins the
  zero group. One form may have SEVERAL path instances (the
  permanent merges): one v_k event, k carriers.
- **LIVE-SET:** a parent/path region birth/death (a dim flip)
  with no form degeneracy at the wall-time — the residual class.
- **FEASIBILITY (the box-max/min reading):** a region death
  driven by the masked-form box extremum hitting 0 — the
  strength/corner walls; certified by the E24 VERTEX GATE (the
  constrained box-extremum is attained at a live-parent box
  vertex ⟺ the wall exists; aliasing honestly recorded, F-1).
- **BLOOM:** a branch-form coincidence z_i = z_j on a live
  parent — freed bits change the FD set (the νᵢ = 0 lines).

Structural facts (machine-confirmed): all terminal-coincidence
walls are ON-WALL SPIKES (the flanking cones share the key); the
dupe tie is a THROUGH wall (the slope-order switch — the flanks
differ by design); cone-gating kills switch rays outside the
cone where both rows are live.

## §3 The transfer conjecture (exp-022's (ii), precise form)

For a generic level-1 unit reader at d = 2, every wall of K lies
on one of the finitely many EQUALITY LOCI:

  (a) terminal coincidences v_i = v_j (ties — e.g. the dupe
      proportionality z₁ = z₂);
  (b) terminal degenerations v_i = 0 (zero-merges — e.g. the
      global wall (ν₂−ν₁+1)x₂ = 0, the p01 wall (ν₂+1)x₂ = 0);
  (c) branch-form coincidences z_i = z_j (blooms — the νᵢ = 0
      lines);
  (d) feasibility boundaries (region dim flips — the box-max/min
      equations, e.g. the U2 wall 1−2t = 0; the corner walls via
      the vertex gate);

and conversely every live locus point carries exactly the
dictionary's event for it. K is constant on the connected
components of the parameter space minus these loci (the M008
container argument carries the closedness; the strictness is
conjectural beyond the sample).

CONJECTURE-GRADE: proved at NO level of generality here; the
sample validates it at the registered loci only.

## §4 The program (the attack route, machine-validated)

To compute a family's wall inventory WITHOUT bisection search:
1. Enumerate the finitely many candidate terminal/branch forms
   symbolically (the FD-path structure at a reference point).
2. Write the degeneracy equations (a)–(d) in the parameters.
3. Solve per sweep line → the PREDICTED wall set (exact
   Fractions; no sampling).
4. The machinery bisection then VERIFIES (measured == predicted).
5. Each structural candidate (feasibility/bloom) carries its
   certificate check (the vertex gate; the aliasing clauses).

This is exactly what exp-023's fresh v_k engine did: the
degeneracy equations PREDICTED every registered wall set
exactly — 17/17 lines, zero unmatched brackets, zero missing
predictions (X-10), including the GATED predictions (the dupe
absent in (−,−); the corner wall only at ν = 3/2; the U2
box-max equation t = 1/2).

## §5 The machine evidence (all exact, ε = 1/2²⁰ flanks)

- Soundness 17/17 (X-10): predicted == measured == registered on
  every registered line (U4 sweeps {−1,0,1}/{−2,0}; U3 {0}/{0,1,2};
  U1 {±4} + {+6} at ν = 3/2; U5 {0}; U2 {1/2}).
- Completeness 50/50 (X-9): every generic registered wall point
  classifies into EXACTLY ONE dictionary type — no collisions, no
  residual live-set events.
- E23-A1 (X-11, the half-line law): at U3 the global line fires
  ONLY where its carrier lives (ν₁ < 0; the t₁ bit sign-forced)
  — THE WALL FOLLOWS THE FORM, NOT THE LINE: a second
  independent confirmation of the program's core claim.
- The intersection records: line crossings behave as predicted
  (the U4 (1,0) bloom×global double; the U4 (0,−1) one-form/
  three-carrier double; the U3 (1,0) honest negative — the global
  carrier DEAD at ν₁ > 0 at U3, the point bloom-only).
- The engine-machinery equivalence first machine-verified on 264
  grid nets (X-1) — the program's predictions are not a
  re-labeling of the machinery (CRITIC 66 on the vacuity
  question: the verdict content is equations vs bisection).

## §6 The honest scope + falsifiers

Validated at: the registered loci (U1–U5, d = 2, level-1 unit
readers, the registered sweep lines + the E23-A1 half-line
probe). NOT claimed: generic nets off the registered lines;
d ≥ 3; deeper architectures; multi-unit interactions; the
side-free strata (M007's separate (λ) program — the equality
loci there are the tie systems, a CONJECTURE-GRADE bridge, see
§7).

FALSIFIERS (any one kills the conjecture as stated): a wall off
every enumerated locus; a live locus point carrying no event; a
collision (one wall point needing two dictionary types at a
generic point — the registered intersections are line crossings,
not type collisions).

## §7 Next targets (the testable queue)

1. The d = 3 box extension: rerun the U1–U5 sweep families in 3
   input dimensions (the vertex gate generalizes: box vertices
   2^d; the degeneracy equations unchanged in form) — a
   registered probe candidate.
2. Second-level readers (exp-015 trees of depth 2): does the
   level-1 dictionary lift through the composition, or do new
   wall types appear at level 2 (the honest open — the
   exp-015 structure() machinery already measures it).
3. The bridge to M007's side-free strata: the walk-margin ties
   there are equality loci of a different carrier set (the
   σ-rows); the census (Theorem F, addendum 34) is the 2-var
   equality-locus solver for that stratum — unify the two
   programs' language (both are "solve the degeneracy
   equations, then certify feasibility").
4. The box-max wall theorem (conjecture (i)) and finiteness
   (conjecture (iii)) stay in exp-022's queue — the program
   here is the (ii) arm.

**[Dated completion note 2026-11-19 — UNIT A OF QUEUE ITEM 1
DONE: THE d = 3 DEEP-MACHINERY PORT CERTIFIED (finding 102;
commit 5bc957a the registration; run-1 1715/1715 ALL PASS,
29.8 s wall-clock — the 20–50 CPU-min estimate was ~2 orders
conservative, the honest cost recorded).** THE PORT: the fresh
wrapper math/d3deep.py (d-generic d-subset vertex enumeration;
the two 2-D hooks swapped; the == d criteria; no frozen file
edited) reproduces the frozen d = 2 machinery BYTE-IDENTICALLY
on ALL 303 registered exp-022 instances (P-A4) — and the
fresh geometry == the audit-closed d3mach.dim3d on all 112
cross-check systems incl. the 88 live-path systems (P-A0, the
second hand's parity-hole guard). THE NEUTRAL-LIFT LAW
(P-A1, 1212/1212): the x₃-neutral lift conserves the FD set,
the merge partition, fdk2 (absolute frozen values U3 = 2,
U4 = 4), and dims1 + 1 — the d = 2 wall inventory carries to
d = 3 verbatim under neutrality, with trans0/key1 conserved
under the zero-padding. THE FIRST GENUINE-d3 ANATOMIES: I2
(P-A2, 56/56) — the SIGN-DEFINITE BOUNDARY-SLICE LAW (the
transported forms −ν₁x₂, −ν₂x₂ are sign-definite on the
u₂-on parent cell, so exactly one full-dim t per sign
pattern; the opposite-sign bits are dim-2 boundary slices)
with the quadrant closed form (the singleton terminal =
(0, −ν₁·[ν₁<0] + ν₂·[ν₂<0], 1)·x + 3 — the d = 3 mirror of
exp-022's v2 p11 law) and the (+,+)-merge; I3 (P-A3, 16/16) —
fd = 15, partition [10,5] with the zero-terminal group of
size 10 MIRRORING the d = 2 U4 zero group (p00's 8 + p10's 2,
same mechanism), and the ABSENT-vs-BOUNDARY SHARPENING (a
level-2 row's zero-plane inside the parent cell ⟹ boundary
slice; outside the box ⟹ absent — decided relative to the
PARENT CELL). THE PROCESS RECORD (three dated pre-freeze
batches, all in the draft §0): the spot-check caught the
first hand's I2 table (8 → 5 — the error IS the mechanism);
the smoke caught twelve (two face-instrument, the U4 anchor
copy, the I3 sharpening); the GENUINE SECOND HAND
((λ52), ses_e0cbf85baffeosVw8T5gnTp4G0, GLM-5.3#low, one
silent-return recovery) landed READY TO REGISTER with its own
independent engine reproducing every table + five
incorporated notes — and its own U4 hand slip (bits checked
separately, not jointly) makes the joint-feasibility
hand-error pattern a THREE-times-confirmed regularity.
HONEST SCOPE (the draft §7 stands): the port is certified at
d = 2 parity + the two specimen anatomies; NO d = 3
wall-inventory claims yet; the boundary-slice law is
conjecture-grade beyond the registered loci. THE INSTRUMENT
FOR UNIT B (the U1–U5 sweeps at d = 3) IS UNBLOCKED. Files:
math/d3deep.py, math/m009_unitA_run.py,
math/m009-unitA-results/run-output.txt (verbatim),
math/notes/M009-unitA-design-draft.md (all dated notes).]**

**[Dated completion note 2026-11-19 — QUEUE ITEM 1 (THE d = 3
BOX EXTENSION) COMPLETE: BOTH UNITS; UNIT B = THE WALL
INVENTORY AT d = 3 (finding 103, (λ53); registration d947ba8;
run-1 85/85 ALL PASS, 214.5 s, count contract 85 held).**
P-B1 (61/61) THE NEUTRAL-LIFT WALL LAW: the registered exp-022
wall inventory carries to d = 3 VERBATIM — all 17 registered
lines (U1 ×8, U5 ×4, U2, U3 dupe/off, U4 sweeps ×2) with
IDENTICAL wall sets AND identical bracket lists (the
deterministic bisection lands on the same brackets — the class
partition of the parameter space is lift-invariant, as derived
from the unit-A law: the key's discriminating components are
lift-invariant); the class counts (U1 14, U3 12, U4 17 at BOTH
dimensions — the U4 count recorded exploratory); the FULL
class-partition equalities (the 136² + 64² + 64² pair checks);
the shadowing class(−6)==class(−5). P-B2 (14/14) THE
G2-FAMILY (all-crossing, the third level-2 row reading u₃): the
anatomy anchor (fd 27, the per-parent 8/2/2/4/6/1/1/3, the
partition [1,1,2,2,7,14] with the exact memberships incl. the
x₁−x₁ dupe-cancel zero group of 14, fdk2 8) + **THE
COINCIDENCE-WALL MECHANISM LAW AT d = 3**: the third-row-reads-u₃
mechanism (the terminals gain +x₃, LOSE the +1·x₂ passthrough
shift) — so THE GLOBAL ν₂ = ν₁−1 ZERO-MERGE WALL DIES (the G2
ν₁ = 1 sweep {0,1} vs the registered d = 2 {−1,0,1}: the
registered −1 wall ABSENT at d = 3), THE (−,−)-DUPE ZERO-MERGE
WALL IS BORN (the ν₁ = −1 sweep {−1,0} — the d = 2 +1 shift had
protected the dupe; the registered v3-1 "not a wall in (−,−)"
is REVERSED at d = 3 by the row change), and THE (+,+)-DUPE
LIVE-SET WALL SURVIVES (the lose-full-dimensionality
mechanism). P-B3 (10/10) THE I3-FAMILY (u₁-dead): the d = 2
zero-merge RELOCATES from the global line to the dupe (the
transverse ν₁ = −1/2: {−1/2, 0} at d = 3 vs the NEW d = 2
control {−3/2, 0}; the c = −ν₁[ν₁<0] + ν₂[ν₂<0] closed form);
the off-diagonal {0,1} vs the d = 2 {0,1,2} (the p01-analog
zero-merge's death); the (+,+)-merge QUADRANT-WIDE (no wall
locus); the (−,−)-dupe anchor (fd 15, partition [10,5]).
NEW d = 2 CONTROL CLAIMS extending the registered record (all
machine-confirmed): the U4 dupe-line {0}; the U3 transversals
{−3/2, 0} (ν₁ = −1/2) and {−1, 0} (ν₁ = 1/2) — the corrected
d = 2 t*-terminal formula (|ν₁|·[ν₁<0] − |ν₂|·[ν₂<0] + 1)·x₂
(the second hand's E1: the draft's first formula held only in
(−,−)). PROCESS: the design-time catch (the G2 ν₁ = −1 sweep
{0} → {−1,0}, before any machine run); the smoke 85/85 ZERO
catches; the GENUINE SECOND HAND ((λ53),
ses_e0ca5d654ffeabRLN9BpIuvgKy, one silent-return recovery)
READY TO REGISTER with 0 prediction discrepancies — its own
Fourier–Motzkin engine, ALL class-partition pairs, extra
adversarial checks beyond the brief all PASS; E1–E5 incorporated
as dated corrections; its own record: three own bugs incl. the
unmasked-transport hand error (fd 33 → 27) — the
transport-masking error pattern confirmed FOUR times across
three agents. HONEST SCOPE (draft §7): the genuine-d3 claims
are for THESE skeletons (axis level-1; the (1,−ν,0)/(0,0,1)
rows); line-sweep evidence, no full plane cartography claimed.
FILES: math/m009_unitB_run.py,
math/m009-unitB-results/run-output.txt (verbatim),
math/notes/M009-unitB-design-draft.md. THE M009 QUEUE AFTER
ITEM 1: the level-2 lift question (item 2); the M007-bridge
language unification (§7(3)).]**


**[Dated scope note 2026-11-19 (queue item 1 — the d = 3 box
extension — SCOPED; the cost honestly re-estimated at TWO
focused units, not one).** A feasibility spot-check (a throwaway
script, preserved intent: load the frozen exp-015 structure()
on a [3,2,3,1] axis-level-1 net) found: the machinery RUNS at
d = 3 but is NOT dimension-generic — `structure()` returns
dims1 = 2 and FD entries at cells whose true d = 3 dimension
is 3. The bias is precisely localized (read this session, no
frozen file altered): (1) `e4.dim2d` (exp-004) is a literal
2-D projection — pairwise intersections over the first two
coordinates (a[0], a[1]) only, feasibility tested in (x, y);
(2) `build_dadd_full` (exp-003) gates every joint through
`rp.feasible2d`; (3) the FD criteria `dims1 == 2 / path dim ==
2` (exp-007 `deep_path_data`/`deep_fingerprint`, exp-015
`structure`) hardcode the ambient dimension. This is exactly
exp-019's registered deferral ("QDADD paths/FD counts at d = 3
need the deep exp-007/002b machinery port"), now confirmed and
located. THE PORT PATH (unit A of the extension): a DATED
WRAPPER LAYER (the exp-024 b3-omission precedent — no frozen
file edited) that substitutes exp-019's audit-closed `dim3d`
(vertex enumeration + implicit-equality rank) for `dim2d`, a
d = 3 feasibility for `feasible2d` (dim3d is not None), and
the `== 3` FD criteria — gated by a PARITY CHECK: fed d = 2
nets, the wrapper must reproduce every registered frozen d = 2
readout byte-identically (the strong falsifiable anchor).
UNIT B (the sweep proper): the U1–U5 skeletons at d = 3 with
BOTH registered sub-designs — (a) the x₃-NEUTRAL lift ([3,2,3,1],
zero third coefficients: the whole net ignores x₃; the wall
inventory must be VERBATIM d = 2 with dims +1 — the parity
anchor at the inventory level), and (b) the genuine-d3 family
([3,3,3,1], a third axis level-1 unit reading x₃: the new
ground — do the wall law, the shadowing, and the dictionary's
tie/zero-merge/live-set/feasibility/bloom classes survive a
genuinely 3-dimensional input; the degeneracy equations
unchanged in form). The sweep lines: the registered ones only
(U1's DS×NUS grid; U2's TS rotation; U3's dupe + off-diagonal;
U4's grid + the two bisection lines; U5's ν-lines). Prediction
draft + the genuine second hand + the frozen registration
belong to the unit itself (next window; the (λ49)/(λ50)
at-birth pattern). No content of this note's earlier sections
altered.]

— opened 2026-11-19 (main agent; the exp-023 completion window;
all claims labeled by evidence class; no content of the frozen
registrations altered).


**[Dated note 2026-11-19 — THE M007-BRIDGE LANGUAGE UNIFICATION
(§7 queue item 3) EXECUTED: the two programs' shared language
stated; the exp-022/023 dictionary GAINS THE d = 3 ENTRIES
(finding 103's payload). A synthesis note — NO new machine
claims; every cited item carries its registered evidence; the
unification statements are DRAFT-GRADE.]**

**§A The shared two-step language.** Both programs are "solve
the degeneracy equations, then certify the type": (STEP 1)
enumerate the EQUALITY LOCI of the stratum's CARRIER FORMS —
exp-022/023: the FD terminal forms v_k, the branch forms z_i,
the masked box extrema (the five-type dictionary §2); M007: the
σ-rows of the walk margin (A, B, the caps), with Theorem F's
box max-min census (addendum 34: the exact ≤6-candidate ridge
law; the f = g crossings ARE the equality loci) and the
probe-51/52 σ-sup laws (the dual-sup law s = min(σA-sup,
σB-sup); the per-side binding cap = the TIGHTEST σ-row) as the
solvers. (STEP 2) CERTIFY each candidate locus's TYPE —
exp-022: TIE / ZERO-MERGE / LIVE-SET / FEASIBILITY / BLOOM, with
the on-wall-SPIKE vs THROUGH classification (exp-023 §2, all
machine-validated); M007: the binding-switch / quiet / death /
vacuity-jump census (the MD1–MD6 and MCd3 families; the MP cones
the equality-locus tabulation in steering space).

**§B THE DICTIONARY EXTENSION — the d = 3 entries (finding 103;
P-B2/P-B3, all machine-confirmed at the registered skeletons).**
The third-row-reads-u₃ mechanism (the (1,1,s₃)-parent terminals
GAIN +x₃ and LOSE the +1·x₂ passthrough shift) creates THREE new
dictionary entries, all named in the SAME language as §2:
- **CARRIER-DEATH** (a zero-merge whose carrier set EMPTIES
  under the lift): the global ν₂ = ν₁−1 wall — the zero-merge
  equation (ν₂−ν₁+1)x₂ ≡ 0 — at d = 3 in the G2 family the
  p11 terminal path is DEAD: the G2 ν₁ = 1 sweep {0,1} vs the
  registered d = 2 {−1,0,1}.
- **CARRIER-BIRTH** (a zero-merge BORN): the (−,−)-dupe
  zero-merge — the d = 2 +1 shift had protected it; at d = 3
  the ν₁ = −1 sweep {−1,0} (the registered v3-1 "not a wall
  in (−,−)" REVERSED by the row change).
- **CARRIER-RELOCATION** (the same degeneracy equation moves to
  a different carrier): the I3 zero-merge from the global line
  to the dupe (c = −ν₁·[ν₁<0] + ν₂·[ν₂<0]; the transverse
  ν₁ = −1/2 → {−1/2, 0} at d = 3 vs the NEW d = 2 control
  {−3/2, 0}).
**THE LAW (the bridge's first unified statement, now carried by
three independent machine confirmations — E23-A1's U3 half-line
sweep, the transfer verdict's soundness 17/17, and the d = 3
death/birth/relocation): WALLS ARE PROPERTIES OF CARRIER SETS,
NOT OF PARAMETER LINES.** The lift d = 2 → d = 3 changes the
terminal FORMS (the carriers) and the inventory changes ONLY
through the carrier change — the neutral lift (P-B1: identical
wall sets AND bracket lists, all 17 lines) changes nothing; the
row-reading change (P-B2/P-B3) kills, births, and relocates
exactly the walls whose equations' carriers changed. The
dictionary consequence: the §2 type taxonomy is CARRIER-RELATIVE
— every stratum change (dimension lift, level composition) must
RE-DERIVE the degeneracy equations; the parameter-line map NEVER
carries over on its own.

**§C The M007 side read in the dictionary language.** MR1's
per-side binding-row switch (probe 51) = the σ-row analog of the
binding-cap SWITCH entry; MC3's motion-switch death with the
offset (probe 52, s = (γ_bind−b₁)t + Δb₀) = the SWITCH reading
with the height offset explicit; MC0's cap-below-crossing
emptiness = the FEASIBILITY flip (a region death driven by the
extremum-vs-plane geometry — the box-max/min reading); MC5's
all-quiet = the STANDING-EQUALITY class (a permanent coincidence
is NOT an event — exp-023's standing-merge rule, now the
M007-side quiet); the slack-cap invisibility = the cone-gating
entry (a live-but-irrelevant carrier is not a wall carrier). The
SHARED OPEN at both programs: COMPLETENESS — exp-022's conjecture
(ii) arm (finiteness + uniform type coverage of the dictionary)
vs M007's dim-2 non-coupler failure family + the formal
vertex-reduction gaps (ii)/(iv).

**§D The bridge's second payload (scoping, not a result): the
level-2 lift (queue item 2) is where the two carrier sets MEET.**
The exp-015 depth-2 trees' level-2 readers ARE composed terminal
forms — the walk-margin carriers of M007 are one level of
composition below them; the level-2 dictionary must be run through
BOTH languages (the degeneracy equations of the COMPOSED forms;
the Theorem-F census on the σ-slice), and the carrier-relative
law §B predicts: whatever the composition does to the forms, the
wall inventory follows the composed carriers — the testable
statement for the level-2 probe.

— appended 2026-11-19 (the probe-52 window; the queue item 3
executed as a synthesis; queue item 2 — the level-2 lift — next).


**[Dated completion note 2026-11-19 — QUEUE ITEM 2 DONE: THE
LEVEL-2 LIFT (unit C — the second-level reader-bias wall
inventory; FINDING 105; the (λ55) second hand; registration
7dd40ae; run-1 FAILED and preserved verbatim (three engine
bugs dated in the draft), run-2 72/72 ALL PASS, 9.8 s).** THE
ANSWER TO §7(2): every registered exp-022 family froze the
level-2 reader biases at zero — unit C swept them. THE
LEVEL-1 DICTIONARY LIFTS THROUGH THE COMPOSITION at the six
registered families (L2-A..F): every event is a feasibility
flip, a zero-form bloom, or a slice-extremum degeneracy —
NO NEW WALL TYPE (the locus-bounded negative, LC-6). THE
SHARPENED LAWS (the draft math/notes/M009-unitC-design-draft.md
§3, all 72 faces machine-verified):
- **LC-1′ THE SLICE-EXTREMUM LAW + THE CORNER REGIME
  DIVERGENCE (the unit's sharpest finding)**: the wall
  positions are the composed forms' extrema over the
  OTHER-CONSTRAINT-RESTRICTED SLICES; the level-2 corner
  wall sits at 4|ν| for every tested ν ∈ {1/2, 1, 3/2} —
  NO |ν|<1 ALIASING: the level-1 closed form
  2(|1−ν|+|1+ν|) plateaus at 4 for |ν| ≤ 1 because the BOX
  corners (±2,∓2) attain it; the level-2 parent cell (1,1)
  EXCLUDES those corners, so the level-2 corner wall keeps
  moving as 4ν. TYPE lifts; CLOSED FORM regime-diverges —
  the carrier-relative law §B/§D confirmed: the wall
  inventory follows the composed carrier ON THE CARRIER
  SET, and the level-2 carrier set is genuinely different
  from the box.
- **LC-2 the carrier-position law**: the dead-unit wall at
  2ν₁ (1 → 2; 1/2 → 1).
- **LC-3 the compound walls**: the L2-D −2 wall = an FD
  BIRTH (((1,1),(1,1,1)) — the slice extremum max(x₁−x₂)
  over {x₂≥0} = 2 at (2,0)) coincident with the non-FD
  dupe-joint deaths — a level-2 census must track ALL
  (s,t) joints (the first pass missed the wall entirely;
  the spot-check caught it pre-freeze).
- **LC-4 the dropped-unit bloom**: the constant composed
  forms (the s_j=0 cells) give the zero-form double-cover
  at D=0, coincident with the branch deaths (the DOUBLE
  events in every family).
- **LC-5 the spike census**: all 16 distinct walls are
  ON-WALL SPIKES — the level-2 walls join the exp-023 P6
  census.
THE HONEST PROCESS RECORD (the draft §0): the first-hand
v1 catch (the missed −2 wall); the (λ55) second hand's
E1/E2/E4 accepted (the (None,0,1) triple; the FD birth at
−2; the slice-extremum restatement), its E3 half-REFUTED at
adjudication (its −1 wall was a ν-slip in its beyond-scope
census — its no-aliasing finding CONFIRMED, promoting
L2-F); run-1's three engine bugs (the constraint sign
swap, the exact-equality midpoint comparison, the count
granularity) — every prediction-bearing face passed in
run-1 and all 72 in run-2. COST: 9.8 s. OPEN (the queue):
the reader-COEFFICIENT walls at level 2, the ν < 0 corner
regime, the de-aligned pure-non-FD wall, the d = 3 lift,
the depth-3 composition.

— appended 2026-11-19 (the unit-C window; §7 queue items 1+3
executed earlier; item 2 now DONE — the queue's next arm is
exp-022's conjectures (i)/(iii) + the M007 formal gaps
(ii)/(iv) = probe 53).
