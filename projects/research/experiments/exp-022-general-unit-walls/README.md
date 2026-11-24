# exp-022 — The general-architecture wall inventory (third family)

Status: **PROBE COMPLETE + REGISTRATION FROZEN** (probe.py +
probe-output.txt; §Registration frozen 2026-11-19 BEFORE the
registered run — run_exp022.py + results to follow).

## Motivation

M005 Remark 3 (updated after exp-015): the QDADD phase-diagram
wall inventory — edge |δ| = 2|w|, corner δ = 2ν+2|w|, reader-sign
ν = 0 with the zero-form bloom (d=2, exp-012/013); exp-020 at d=3:
corner walls move and split, no new strength type — was computed
for DESIGNED level-1 units (w·x₁ + δ and x₂). Open: does the
inventory persist for GENERIC level-1 units, and do generic
architectures introduce NEW wall types? (M005 §4's open part:
"the general wall structure, finiteness of wall types per
architecture".) Now sharpened by M006: parameter-space walls are
where the QDADD decision structure degenerates — the deep analog
of the function-level walls that are now the proved exact
query-hyperplane complexity.

## Probe findings (S0–S4; exact Fractions; box [-2,2]²)

Machinery: the exp-015 structure machinery (architecture-general
at d=2; deep_path_data → dims1/joint dims/FD terms). Skeleton
[2,2,3,1]; level-2 = the ν-family reader (1,−ν),(1,−ν),(0,1),
out (1,−1,1), unless stated.

- **S0**: machinery runs on generic level-1 rows (all 4 parents
  full-dim for r₁=(1,1), r₂=(1,−1)).
- **S1** ((δ₁, ν) grid 17×8 at r₁=(1,1), r₂=(1,−1), d₂=0):
  **14 table-classes** (vs the designed family's 8); wall events
  along δ₁-lines: uniform pairs (−5,−4],(−4,−3] and (3,4],(4,5]
  at EVERY ν (paired events = on-wall grid points) plus ONE
  extra event (5,7] at ν = 3/2 only.
- **S3** (exact Fraction bisection of the wall locations): at
  every ν tested (−1, 0, 1/2, 1, 3/2, 2): walls at EXACTLY
  δ₁ = ±4; at ν = 3/2 additionally EXACTLY δ₁ = 6.
- **The law hypothesis (confirmed to the digit)**: the walls are
  the **masked-form box-max degeneracies**:
  strength-type: δ₁ = ±max_B|r₁·x| = ±4 (the designed |δ| = 2|w|
  is the axis-aligned special case: max_B|w·x₁| = 2|w|);
  corner/tilted-type: δ₁ = ±max_B|m₁| with
  m₁ = r₁·x + d₁ − ν(r₂·x + d₂): at ν = 3/2: 2(|1−ν|+|1+ν|) = 6
  ✓; at ν = 2 the candidate 8 lies outside the probed range ✓
  (consistent with no event); at |ν| ≤ 1 it aliases the strength
  wall ✓. Reader-sign: m₁|_{s₁=0} = −ν(r₂·x+d₂) vanishes iff
  ν = 0 — the same zero-form bloom locus as designed ✓.
- **S2/S2b** (unit-degeneracy rotation r₂ = (1,−1+t), t ∈
  {0,…,3}, δ₁=−3, ν=1): the raw table_key changes at every step
  (terminal-key coefficient drift — a measurement artifact);
  the STRUCTURAL key (dims + feasibility + FD merge partition;
  drift-free) shows EXACTLY ONE wall, bisected to EXACTLY
  t = 1/2 = the m₁ box-max wall (m₁ = (2−t)x₂ − 3,
  max_B m₁ = 2|2−t| − 3 = 0 at t = 1/2). **Unit degeneracies are
  class-inert**: parallel units (t = 2) and axis-alignment
  (t = 1) produce NO class change.
- **S4** (dupe broken: level-2 rows (1,−ν₁),(1,−ν₂), axis
  level-1, δ₁=−3): the class structure SURVIVES (12 structural
  classes over the 8×8 (ν₁,ν₂) grid; heavy clustering). The
  dupe-line ν₁ = ν₂ keeps the reader-sign wall at ν = 0 AND has
  the m₁ box-max wall at ν = ±1/2 (max_B|x₁−3−νx₂| = 2|ν|−1).
  The off-diagonal line ν₁+ν₂ = 1 shows events ONLY at the two
  per-unit reader-sign blooms (ν₁ = 0 and ν₂ = 0 at ν₁ = 1) —
  each appearing as a PAIRED event in the first scan (an
  on-wall sampling artifact, the S1 lesson); bisection pinches
  the apparent "(0,1/4]" event to EXACTLY ν₁ = 0. Hand FD
  derivation (parent-aware AND masking-aware — the machinery
  falsified TWO earlier attempts, first parent-blind, then
  masking-blind; the final version is machine-verified MATCH):
  at δ₁=−3 unit 1 is dead; at parent (0,0) ALL masked
  contributions vanish, so z₁ ≡ z₂ ≡ z₃ ≡ 0 are ZERO FORMS and
  (the machinery's non-strict constraints pass zero forms
  through BOTH branches) all 8 t-combos are full-dim with
  terminal 0; at parent (0,1) only (0,0,1) is FD, terminal x₂.
  The FD terminal set {0, x₂} is CONSTANT along the line — NO
  terminal-coincidence wall exists on it; the only walls are
  the two blooms. With BOTH units alive (δ₁ internal), FD
  terminals carry genuine two-coefficient structure
  ((t₁−t₂)x₁ + (−ν₁t₁+ν₂t₂+t₃)x₂) whose coincidence loci are a
  candidate independent wall type — the registered run pins
  them at δ₁ = 0 (still UNVERIFIED). Mechanism note: with both
  νᵢ the same sign, z₁ ∥ z₂ (proportional forms) and the mixed
  (t₁,t₂) patterns die — the dupe-kill GENERALIZES to a
  proportional-form kill; sign flips at νᵢ = 0 revive them.
- **Machinery-semantics lesson (recorded)**: pattern constraints
  are non-strict on BOTH sides (unit_cons_from_state), so
  boundary points lie in both adjacent pattern regions and
  zero forms are feasible on BOTH branches — the dim-2 FD
  criterion absorbs the overlap. Zero-form blooms are exactly
  the loci where a masked form degenerates to 0 and BOTH
  branches light up at once.

## Preliminary answers to the arc's questions

1. The three designed wall types persist under level-1
   generality, UNIFIED as one law: walls ⊆ {±max_B(form) = 0 :
   masked forms, at FEASIBLE masks} ∪ {zero-form loci}. Wall
   locations match the law exactly at every probed point
   (bisection-verified). The law has a SHADOWING refinement: a
   form's box-max wall is invisible when its parent-mask is
   already infeasible (the ν=3/2 corner wall appears at δ₁=+6
   but not −6, because at δ₁<−4 the s₁=1 parents are dead —
   killed by the u₁ strength wall first).
2. Unit degeneracies (parallel/axis) are NOT walls.
3. Breaking the reader's dupe: the structure survives (12
   classes, clustering), reader-sign walls generalize per-unit,
   the dupe-kill generalizes to a proportional-form kill, and
   with both units alive the FD terminals gain two-coefficient
   structure whose coincidence loci are a candidate independent
   wall type (to be pinned by the registered run at δ₁ = 0; on
   the probed δ₁ = −3 line NO coincidence locus exists — the FD
   terminal set is constant, machine-verified).

## Registration (FROZEN 2026-11-19 — registered BEFORE the run)

Instrument: the drift-free STRUCTURAL key (parent dims, all path
dims, FD set, FD merge partition) + exact Fraction bisection
(depth ≥ 20) for boundaries. All arithmetic exact; CPU-only; no
randomness. Skeleton [2,2,3,1]; out row (1,−1,1); ALL level-2 and
output biases 0; box [-2,2]². FAILs preserved verbatim.

Universe:
- **U1** generic-unit grid: r₁=(1,1), r₂=(1,−1), d₂=0; (δ₁,ν) over
  the probe grid DS×NUS (17×8).
- **U2** rotation: r₂=(1,−1+t) over TS (7 points), δ₁=−3, ν=1.
- **U3** no-dupe DEAD-unit: axis level-1, δ₁=−3; (ν₁,ν₂) ∈ NUS².
- **U4** no-dupe BOTH-ALIVE (new ground): axis level-1, δ₁=0,
  d₂=0; (ν₁,ν₂) ∈ NUS²; plus bisections on registered lines.
- **U5** ν-lines: generic units (U1 skeleton), δ₁ ∈ {−3,−1,1,3};
  ν over NUS + bisection.

Predictions:

**P-1 (wall law + shadowing; U1/U2/U5).** Every structural class
boundary on registered lines bisects to a locus of the unified
law (masked-form box-max/min degeneracy at a FEASIBLE mask, or a
zero-form locus), specifically: (a) strength δ₁ = ±4 = ±max_B
|r₁·x| at every ν; (b) corner δ₁ = ±2(|1−ν|+|1+ν|) at the (1,1)-
mask form — at ν=3/2 visible ONLY at +6 (−6 shadowed: s₁=1
parents dead for δ₁ < −4); aliasing the strength walls for |ν| ≤
1; outside the scan for ν = 2; (c) bloom ν = 0. On U5 ν-lines at
internal δ₁: EXACTLY ONE boundary, at ν = 0.

**P-2 (unit-degeneracy inertness; U2).** Exactly one structural
wall on the rotation, at t = 1/2 (max_B(2−t)x₂−3 = 0); NO event
at t = 2 (parallel) or t = 1 (axis-aligned).

**P-3 (class counts + U3 lines).** U1: 14 classes; U3: 12. U3
off-diagonal line ν₁+ν₂=1: exactly the two bloom walls (ν₁=0,
ν₂=0). U3 dupe line ν₁=ν₂: walls at ν=0 (bloom) and ν=±1/2 (m₁
box-max: max_B|x₁−3−νx₂| = 2|ν|−1).

> **Pre-run amendment (2026-11-19, BEFORE run_exp022.py existed
> or any registered execution).** The dupe-line clause above is
> WRONG and is corrected before the run, with the frozen text
> preserved verbatim. At δ₁=−3, u₁ = x₁−3 < 0 on the whole box
> (max = −1), so s₁ = 0 is forced and the (1,·) parents are
> DEAD; the form x₁−3−νx₂ requires a live s₁=1 mask — it is
> SHADOWED. The only live ν-dependent forms on the U3 dupe line
> are −νx₂ at parent (0,1), giving walls EXACTLY at ν = 0 (the
> bloom). The probe's apparent "change at 1/2" on the dupe line
> is the bloom's exit-side paired event (class(1/2) ≠ class(0),
> both grid points adjacent to the wall at 0) — the same
> sampling artifact as S1's paired events; there is NO change
> at −1/2 (class(−1/2) = class(−1)), confirming the shadowing.
> **Corrected P-3 dupe-line clause: walls EXACTLY at ν=0.**

**P-4 (U3 FD anatomy; machine-verified in probe, re-checked).**
At (ν₁,ν₂)=(1/4,3/4): FD set = all 8 t-combos at p(0,0) (zero
forms pass both branches) + (0,0,1)@p(0,1); p(0,0) paths share
ONE merged terminal (0), disjoint from the p(0,1) terminal x₂.

**P-5 (U4 both-alive anatomy — hand-derived, UNPROBED).**
Per-parent masked forms (s₁x₁−ν₁s₂x₂, s₁x₁−ν₂s₂x₂, s₂x₂) with
the sign-law: a form ZERO on the parent → both branches; sign-
SEMIDEFINITE on the parent → its bit forced (dim-1 otherwise);
INDEFINITE → both, subject to arrangement concurrency:
- p(0,0): all three forms ≡ 0 → 8 FD paths, terminal 0;
- p(1,0): z₁=z₂=x₁ ≥ 0 semidefinite, z₃≡0 → bits FORCED
  t₁=t₂=1, t₃ free → exactly 2 FD paths ((1,1,0),(1,1,1)), both
  terminal 0;
- p(0,1): z₁,z₂ semidefinite (sign −sgn νᵢ), z₃=x₂≥0 → exactly
  1 FD path: tᵢ=[νᵢ<0], t₃=1; terminal per quadrant:
  (+,+) x₂; (−,+) (1−ν₁)x₂; (+,−) (ν₂+1)x₂; (−,−) (ν₂−ν₁+1)x₂;
- p(1,1): ALL level-2 masked forms vanish at the origin (total
  bias 0) → the three z-lines are CONCURRENT → exactly 6 of 8
  t-combos FD; dead pair = the alternating patterns w.r.t. the
  lines' cyclic order (at (1,2): dead (1,0,0),(0,1,1)); live
  terminals c(t) = ((t₁−t₂), −ν₁t₁+ν₂t₂+t₃);
- permanent cross-parent merges (class FEATURES, not walls):
  p11(1,1,1) ≡ p01(−,−)-terminal; p11(0,0,1) ≡ p01(+,+)-terminal
  (both ≡ x₂-coefficient (ν₂−ν₁+1) resp. 1); the 0-terminal
  shared by all p00 paths, both p10 paths, and p11(0,0,0);
- candidate coincidence WALL lines in the (ν₁,ν₂) plane (live
  only where both terminals are FD): ν₂=ν₁ (dupe: p11 x₀-group
  internal merges); ν₂=ν₁+1 (p11: (0,0,1)≡(1,1,0)); ν₂=ν₁−1
  (p11: (0,0,0)≡(1,1,1)); ν₂=1 in quadrant (−,+) (p01≡p11(1,1,0));
  ν₂=−1 in (+,−) (p01≡0); ν₂=ν₁−1 in (−,−) (p01≡0); ν₁=0, ν₂=0
  (blooms);
- the run must verify BOTH directions: observed U4 boundaries ⊆
  candidate set, and each candidate crossed in its live quadrant
  IS a boundary (struct_key change).

**P-6 (kill laws).** p(0,1): mixed (t₁,t₂) infeasible for
same-sign νᵢ (proportional-kill) and sign-forced otherwise;
p(1,0): the dupe is STRUCTURAL at that parent (z₁=z₂=x₁
identically, independent of ν₁,ν₂) — t₁=t₂=1 forced.

Cost: minutes-scale (machinery reuse).

## Registration v2 (FROZEN 2026-11-19, before run-2)

Context: run-1 (results/exp022-run1.txt, preserved) measured with
a harness defect (line-scan helpers returned the DRIFTING table_key
instead of the registered struct_key — confounding U2, the U3
grid/lines, and the U4 sweeps) and cleanly REFUTED the v1 P-5
p(1,1) anatomy: the hand derivation was region-blind (parent (1,1)
is the first quadrant ∩ box, where z₃ = x₂ ≥ 0 forces t₃ = 1 and
the z-lines cut only cones). v2 is informed by run-1's clean
measurements and precedes its own verification run (run-2).

**v2-1 p(1,1) quadrant law (replaces v1 P-5(iv)).** At U4
(δ₁=0, axis units, all biases 0): t₃ = 1 forced. Live t-sets:
- both ν ≤ 0: {(1,1,1)} (both z's semidefinite ≥ 0 on the parent);
- ν₁>0, ν₂≤0: {(1,1,1),(0,1,1)};
- ν₁≤0, ν₂>0: {(1,1,1),(1,0,1)};
- both > 0, ν₁<ν₂: {(1,1,1),(1,0,1),(0,0,1)};
- both > 0, ν₁>ν₂: {(1,1,1),(0,1,1),(0,0,1)};
- dupe ν₁=ν₂: {(1,1,1),(0,0,1)}.
Live terminals: (1,1,1) → (0, ν₂−ν₁+1)x₂; (1,0,1) → x₁+(1−ν₁)x₂;
(0,1,1) → −x₁+(ν₂+1)x₂; (0,0,1) → x₂.

**v2-2 zero-terminal group = 10 paths** (p00×8 + p10×2;
p11(0,0,0) is never FD — t₃ is forced).

**v2-3 permanent merges (both survived run-1):**
p01(+,+) ≡ p11(0,0,1) (x₂); p01(−,−) ≡ p11(1,1,1)
((ν₂−ν₁+1)x₂).

**v2-4 corrected candidate wall lines in (ν₁,ν₂):** blooms
νᵢ = 0; dupe ν₂ = ν₁ (a live-set wall: the between-cone paths die
+ the (1,1,1) terminal merges with x₂); ν₂ = −1 (p01 ≡ 0) in
quadrant (+,−); ν₂ = ν₁−1 (p01 ≡ 0) in quadrant (−,−). RETRACTED
from v1 (their paths are not FD): the p11-internal lines ν₂ = ν₁±1
and ν₂ = 1.

**v2-5 v2 anatomy checks at NEW points** (never anatomy-measured
by run-1), predicted FD sets and group-size profiles:
- (ν₁,ν₂) = (1/4, 3/2) [(+,+), ν₁<ν₂]: p11 3 paths; groups
  [2 (x₂-merge), 10 (zero), 1, 1]; FD count 14;
- (−3/2, 1/2) [(−,+)]: p11 2 paths; p01 singleton; [1,1,1,10];
  FD count 13;
- (3/2, −1/2) [(+,−)]: p11 2 paths; p01 singleton; [1,1,1,10];
  FD count 13;
- (−1/2, −2) [(−,−)]: p11 1 path; p01 merged with it; [2,10];
  FD count 12.

**v2-6 corrected sweep wall sets:** ν₁ = 1/2 → {−1, 0, 1/2};
ν₁ = −1/2 → {−3/2, −1/2, 0}. (The v1 sets are re-measured cleanly
and recorded as cleanly refuted where they differ.)

**v2-7 v1 items re-tested under the registered instrument
(struct_key):** U2 walls {1/2}; U3 class count 12; U3 dupe-line
walls {0}; U3 off-diagonal walls {0, 1, 2}; U1 class count 14;
U5 ν-line walls {0} at the four internal δ₁; U4 grid class count
(measured, no prediction). P-1/P-4 items already cleanly passed in
run-1 are re-run as regression.

## Registration v3 (FROZEN 2026-11-19, before run-3)

Context: run-2 (results/exp022-run2.txt, preserved) passed all v1
items under the registered instrument and all 16 v2 anatomy
checks, and refuted the two v2 sweep sets, teaching:

**v3-1 corrected coincidence-wall law at U4** (replaces v2-4/v2-6):
- blooms νᵢ = 0;
- **ν₂ = ν₁ − 1 is a GLOBAL wall** (in every quadrant): the
  p11 (1,1,1) path is always live and its terminal
  (ν₂−ν₁+1)x₂ becomes ≡ 0 there, merging into the 10-path
  zero group (v2's retraction of this line was wrong — the
  v1 prediction was right via a dead path, right by the live
  one);
- the dupe ν₂ = ν₁ is a wall ONLY in quadrant (+,+): the
  between-cone path dies (live set 3→2) and the (1,1,1)
  terminal merges with x₂; in (−,−) the live set is already
  {(1,1,1)} and nothing changes — NOT a wall there;
- ν₂ = −1 (p01 ≡ 0) in quadrant (+,−);
- RETRACTED (dead paths): ν₂ = ν₁+1, ν₂ = 1.

**v3-2 registered NEW sweeps** (never measured before run-3):
- ν₁ = 1, ν₂ ∈ [−2,2]: predicted walls **{−1, 0, 1}**:
  −1 = the (+,−) p01≡0 wall; 0 = bloom AND the ν₂=ν₁−1
  p11(1,1,1)≡0 wall (coincident loci, one wall point);
  1 = the (+,+) dupe wall (live-set change; at the dupe the
  (1,1,1) terminal also merges with x₂);
- ν₁ = −1, ν₂ ∈ [−2,2]: predicted walls **{−2, 0}**:
  −2 = the global ν₂=ν₁−1 wall in (−,−) (p11(1,1,1)≡0 AND the
  p01(−,−)≡0 mechanism at the same locus); 0 = bloom; the dupe
  ν₂=−1 is predicted NOT to be a wall ((−,−)); ν₂=−1's (+,−)
  gate is dead (ν₁<0).

The v2 sweep checks move to RECORDED (refuted; measured sets
{−1,−1/2,0,1/2} at ν₁=1/2 and {−3/2,0} at ν₁=−1/2 are CONSISTENT
with the v3-1 law — consistency noted, not counted as
verification).
