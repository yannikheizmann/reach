# M009 UNIT A — THE d = 3 DEEP-MACHINERY PORT + THE PARITY GATE
## Design draft (pre-registration), dated 2026-11-19

The M009 §7 queue-item-1 scope note (the d = 3 box extension,
re-estimated at TWO units) — unit A executed here: the dated
wrapper port of the deep FD/structure machinery to d = 3, gated
by a byte-identical d = 2 parity check against the frozen
machinery, plus the FIRST d = 3 anatomy specimens (the FD
structure of the neutral lift and two genuine-d3 families).

## §0 Conventions and the dated correction log

- All arithmetic exact (Fractions); CPU (Apple M1); no floats; no
  randomness. Net convention: pilot-001 `rp.Net`. Box B = [−2,2]^d
  via `rp.box_constraints(d)`. Forms (r, bb) = r·x + bb;
  constraints (a, b) = a·x ≤ b; bit 1 = form ≥ 0, bit 0 = form
  ≤ 0 (the `e2b.unit_cons_from_state` convention, verbatim).
- The frozen modules are imported READ-ONLY; NO frozen file is
  edited or monkey-patched. The wrapper is `math/d3deep.py` (fresh
  code, this unit).
- **[Dated correction 2026-11-19, pre-freeze]** The M009 §7 scope
  note sketched the port as "exp-019's audit-closed dim3d" for the
  geometry. DEVIATION (recorded): this unit uses a FRESH
  d-generic d-subset vertex enumeration instead, so that the
  d = 2 parity gate is genuinely independent in METHOD (fresh
  enumeration vs the frozen pairwise-intersection lemma). The
  scope note's intent (vertex-enumeration geometry; bounded
  systems; box included) is unchanged; `d3mach.dim3d` remains a
  d = 3 cross-check reference (P-A0 below).
- **[Dated honest record 2026-11-19, pre-freeze — the (λ50)
  pattern recurring]** The pre-registration spot-check (run
  BEFORE freezing this draft; the throwaway instrument
  `unitA_spot.py`, preserved intent recorded in §8) CAUGHT the
  first hand pass's I2 anatomy error: the hand had predicted
  8 FD paths with partition [5,1,1,1]; the machine gives **5
  paths, one 5-group**. The mechanism of the error is itself the
  unit's central new law (see §4 P-A2): the transported forms
  −ν₁x₂, −ν₂x₂ are SIGN-DEFINITE on the u₂-on parent cell
  (x₂ ≥ 0), so the "opposite-sign" bit cells are boundary slices
  (dim 2 < 3), NOT full-dim paths. The corrected tables below are
  the machine-confirmed derivations. Predictions frozen BELOW
  are the corrected ones; the first-hand error is preserved in
  this log, not silently fixed.

- **[Dated honest record 2026-11-19, pre-freeze, SECOND BATCH —
  the instrument smoke catches]** A light-face instrument smoke
  (all faces except the 303-instance census; the same fresh
  engine, dated 2026-11-19) caught TWELVE pre-freeze failures in
  the first face/prediction pass, in three categories, all fixed
  with the predictions still un-frozen: (a) TWO FACE-INSTRUMENT
  errors — trans0/key1 byte-equality across the neutral lift is
  IMPOSSIBLE (the state keys' sigma rows gain the zero third
  coefficient) → replaced by the lift-CONSERVATION check; "all
  live paths dim 3" was wrong (only the FD paths are full-dim;
  the boundary joints carry dim 2/1) → replaced by the
  all-FD-paths check; (b) ONE PREDICTION ERROR — the U4 deep
  anchor's hand table had been sloppily copied from U3 (None
  patterns + partition [1,8]); the true U4-d2 is all-2 with the
  registered v2 partition [1,1,2,10] → corrected; (c) ONE
  MECHANISM-SHARPENING — at I3 the t₃ = 0 joints are NOT absent
  (row3's zero-plane x₃ = 0 lies INSIDE the parent cells; at I2
  the plane x₃ = −3 is outside the box, so there they ARE
  absent) — the absent-vs-boundary distinction is decided by the
  zero-plane's position relative to the PARENT CELL, now stated
  in P-A3. After the fixes: the light faces run CLEAN
  (P-A0 24, P-A1a 16, P-A2 52, P-A3 16 = 108/108). The corrected
  predictions are the frozen ones; the first-pass errors are
  preserved in this log, not silently fixed. (The count contract
  was correspondingly corrected: P-A1a is 8 per anchor, not 7 —
  see the third dated note for the final 1715.)

- **[Dated honest record 2026-11-19, pre-freeze, THIRD BATCH —
  the GENUINE SECOND HAND]** The at-birth review (the
  (λ49)/(λ50) pattern; GLM-5.3#low compute-first
  self-contained-prompt; session
  ses_e0cbf85baffeosVw8T5gnTp4G0; ONE silent-return recovery
  via the by-sessionID continuation — the established pattern)
  landed: **verdict READY TO REGISTER**, every numeric
  prediction table reproduced exactly by its OWN independent
  engine (built from the prompt's semantics only; no repo code
  read), incl. its own 12-test geometry lemma validation. FIVE
  pre-freeze notes, ALL INCORPORATED before freezing: (1) the
  P-A3 fdk2 check was not falsifiable as stated → the absolute
  values FROZEN: fdk2(U3-d2) = 2, fdk2(U4-d2) = 4, fdk2(I2) = 2
  (all four quadrants), fdk2(I3) = 4 (the second hand's engine
  and the fresh engine agree); (2) the trans0/key1 conservation
  was not checkable from the draft → self-contained definitions
  added to P-A1a below; (3) P-A3's 16 items double-list some
  faces (the (0,1,0) boundary vs live censuses; the group
  sizes vs the partition) → DISCLOSED as deliberate cheap
  redundancy (independent re-derivations; a single typo cannot
  hide), not silently counted; (4) THE PARITY HOLE: P-A4 is
  d = 2-only, so a d = 3-only geometry bug would pass parity —
  CLOSED by extending P-A0 with the live-PATH-systems d = 3
  cross-check (dim_d vs the audit-closed d3mach.dim3d on ALL
  88 live path systems: the U3-lift's 16 + the U4-lift's 32 +
  I2's 8 + I3's 32 — the level-2 normals (1,−ν,0) exercise
  non-axis geometry, dependent subsets, and implicit equalities
  the dims1 systems do not); (5) the count contract updated
  accordingly: P-A0 112, P-A2 14 per quadrant, TOTAL 1715. Its
  own honest record: THREE of its own hand/engine slips caught
  during the review — most notably its own U4 hand pass
  derived fd = 15 where the engine and this draft both give 14
  (the t₁/t₂ bits verified SEPARATELY instead of jointly — the
  joint-feasibility hand-error pattern, now confirmed THREE
  times independently (this draft's I2 pass, the spot-check's
  U4 anchor table, the second hand's U4 pass) — the pattern is
  itself evidence for the machine-first discipline).

## §1 The question

Can the deep FD/structure machinery (exp-007/015 → exp-022's
structural key → exp-023's dictionary — the M009 program's
instrument) be ported to d = 3 by a thin dated wrapper layer
(two geometric hooks + the ambient-dim criteria), with the
port certified by (a) a byte-identical d = 2 parity gate over
the whole registered exp-022 universe, and (b) hand-derived
d = 3 anatomy tables? And what does the FIRST genuine-d3 FD
anatomy show?

## §2 The port design (the wrapper `math/d3deep.py`)

The frozen chain and its d = 2 bias (located by the preserved
spot-check `math/m009_d3feas_spotcheck.py`):
- `e3.build_dadd_full` gates every joint through
  `rp.feasible2d` (the pairwise-intersection lemma, 2-D);
- `e7.deep_path_data` computes all dims through `e4.dim2d`
  (a literal 2-D projection: pairwise intersections over the
  first two coordinates);
- the FD criteria `dims1 == 2` / `path dim == 2` (e7/e15)
  hardcode the ambient dimension.

The wrapper reimplements the three functions verbatim with:
- `feasible_d(cons, d)` / `dim_d(cons, d)`: d-subset vertex
  enumeration. Soundness (bounded systems, box always
  included): a nonempty bounded polyhedron in R^d has a vertex;
  every vertex is a feasible d-subset intersection with
  independent normals; constants (a = 0, b < 0) kill directly;
  a linear constraint is tight everywhere iff tight at all
  vertices; dim = d − rank(implicit-equality normals).
- `build_dadd_full_d` (feasible_d), `deep_path_data_d` (dim_d),
  `structure_d` (FD criteria `== d`, `_full_dim_level2_states_d`
  `== d`), `struct_key_d` (verbatim key logic, dimension-free).
- The sigma algebra (`e2b.state_key` / `unit_cons_from_state` /
  `transition`) and `rp.Net` / `rp.box_constraints` are the
  frozen dimension-generic pieces, imported read-only verbatim.

## §3 The parity protocol (P-A4) — the port's certification

Instance set = the REGISTERED exp-022 universe, all d = 2:
- U1: r₁=(1,1), r₂=(1,−1), d₂=0; (δ₁,ν) over DS×NUS (17×8 = 136);
- U2: r₂=(1,−1+t) over TS (7), δ₁=−3, ν=1;
- U3: axis level-1, δ₁=−3; (ν₁,ν₂) ∈ NUS² (64);
- U4: axis level-1, δ₁=0, d₂=0; (ν₁,ν₂) ∈ NUS² (64);
- U5: U1 skeleton, δ₁ ∈ {−3,−1,1,3}; ν ∈ NUS (32).
Total 303 instances.

For each: `e15.structure(net)` (frozen) vs
`d3deep.structure_d(net)` (fresh, d = 2 path) — the FULL
structure dict must agree byte-exactly: dims1 (all values incl.
None), paths (key set and every dim), fd (the exact (s,t) set),
terms (every terminal state key), raw, fdk2, key1, trans0.
FALSIFIER: any single mismatch → the port FAILS (recorded
honestly; the unit does not proceed to claims).

## §4 The predictions (frozen BEFORE the run; each falsifiable)

**P-A0 (the geometry cross-check, 112 checks).** At d = 2:
`dim_d(cons, 2) == e4.dim2d(cons)` on the dims1 constraint
systems of the two deep anchors (U3 and U4 at (1/4,3/2); 4
patterns each — 8 checks); at d = 3:
`dim_d(cons, 3) == d3mach.dim3d(cons)` on the dims1 systems of
I2 and I3 at (1/4,3/2) (8 patterns each — 16 checks); AND the
second hand's parity-hole guard: the same d = 3 cross-check on
ALL 88 live PATH systems (U3-lift 16 + U4-lift 32 + I2 8 +
I3 32 — frozen data; the level-2 normals (1,−ν,0) exercise
non-axis geometry, dependent subsets, and implicit equalities
the dims1 systems do not).

**P-A1 (THE NEUTRAL-LIFT LAW; derived; checked at ALL 303
instances + 2 deep anchors).** The x₃-neutral lift of any
registered net (level-1 rows padded with a zero third column;
all else verbatim) ignores x₃, so every sign cell = the d = 2
cell × [−2,2] (nonempty cells dim +1; None stays None); the FD
criterion (== d) compensates the +1 exactly. PREDICTIONS per
instance: (i) fd(d3) == fd(d2) as (s,t) sets; (ii) the terminal
merge partition identical (same grouping of the same paths);
(iii) dims1(d3) == dims1(d2) + 1 on nonempty cells, None→None;
(iv) fdk2 equal. Deep anchors (U3 and U4 at (ν₁,ν₂) =
(1/4,3/2)): U3-lift dims1 = {(0,0):3, (0,1):3, (1,0):None,
(1,1):None}, partition sizes [1,8]; U4-lift dims1 = ALL FOUR
patterns 3 (U4-d2 is all-2), partition sizes [1,1,2,10] (the
registered v2 anatomy at A2 lifts verbatim); both fd sets ==
the d2 fd sets; the ABSOLUTE fdk2 values FROZEN (the second
hand's note): fdk2(U3) = 2, fdk2(U4) = 4 (both the d2 value
and the lift's); trans0/key1 lift-CONSERVED under the
zero-padding — SELF-CONTAINED DEFINITIONS (the second hand's
note): key1 = the level-1 state key = (the tuple of the
level-1 sigma's coefficient rows, the bias tuple); trans0 = the
level-1 transition map {(key1, s1) → the transported level-2
state key} restricted to live s1; the lift-conservation claim:
the lift's key1 == the d2 key1 with each sigma row tuple
gaining a trailing zero, and the lift's trans0 == the d2 map
under that padding (parent keys, bit patterns, AND child
level-2 keys — the level-2 transported sigmas inherit the zero
third column). FALSIFIER: any of (i)–(iv)
failing at any instance (a lift-law failure — would refute the
derivation or the port; parity P-A4 distinguishes which).

**P-A2 (THE ALWAYS-ON THIRD UNIT I2; the sign-definite
boundary-slice law; 4 quadrant instances).** Skeleton [3,3,3,1]:
level-1 u₁ = x₁−3, u₂ = x₂, u₃ = x₃+3 (biases (−3,0,3)); level-2
rows (1,−ν₁,0), (1,−ν₂,0), (0,0,1), biases 0; output row
(1,−1,1), bias 0. At (ν₁,ν₂) in the four sign quadrants
{(1/4,3/2), (−3/2,1/2), (1/2,−2), (−1/2,−2)}:
- dims1 = {(0,0,1): 3, (0,1,1): 3, all other 6 patterns None}
  (u₁'s bit-1 and u₃'s bit-0 cells are box-empty);
- fd = exactly 5 paths: the four t ∈ {(0,0,1),(0,1,1),(1,0,1),
  (1,1,1)} from parent (0,0,1) (its level-2 rows 1,2 restrict to
  ≡ 0 — both bits live; row3 = x₃+3 bit-1 nonbinding, bit-0
  empty) and the single t* = (t₁*,t₂*,1) from parent (0,1,1),
  where t₁* = [ν₁ < 0], t₂* = [ν₂ < 0];
- THE BOUNDARY-SLICE LAW (the unit's central new mechanism,
  machine-confirmed at the spot-check after the first-hand
  error): the transported forms −ν₁x₂, −ν₂x₂ are sign-definite
  on the u₂-on parent cell (x₂ ≥ 0), so the opposite-sign bits
  are dim-2 boundary slices — exactly one full-dim t per sign
  pattern;
- the terminal partition: the (0,0,1)-parent's four paths +
  ((0,1,1), t*) share the terminal iff t₁* = t₂* = 0: partition
  [5] at (+,+); [4,1] at the other three quadrants, with the
  singleton terminal = the closed form
  **(0, −ν₁·[ν₁<0] + ν₂·[ν₂<0], 1)·x + 3**
  (the d = 3 mirror of exp-022's v2 p11 quadrant law); the
  4-group terminal always (0,0,1)·x + 3; and the ABSOLUTE
  fdk2 = 2 at all four quadrants (the second hand's frozen
  value).
FALSIFIER: any cell of any quadrant table off (dims, fd set,
partition sizes, either terminal form, the closed form, or
fdk2).

**P-A3 (THE SPLITTER I3; one instance (1/4,3/2)).** Skeleton as
I2 but u₃ = x₃ (bias 0). PREDICTIONS: dims1 = {(0,s₂,s₃): 3 for
all four live patterns; (1,·,·): None}; fd = 15 paths; the
terminal partition **[10, 5]**: the 10-group is the ZERO
terminal (≡ 0) — the (0,0,0)-parent's all 8 t's (all three
level-2 rows restrict to ≡ 0 when every level-1 unit is off)
plus the (0,1,0)-parent's 2 full-dim t's (rows 1,2 sign-definite
boundary-sliced; row3 ≡ 0) — MIRRORING the d = 2 U4
zero-terminal group's size 10 (p00's 8 + p10's 2) with the SAME
mechanism; the 5-group is the x₃ terminal (0,0,1)·x + 0 — the
(0,0,1)-parent's 4 full-dim (row3 = x₃; bit-1 nonbinding) plus
the (0,1,1)-parent's 1. THE LIVE-CENSUS SHARPENING (the second
dated note below): at I3, row3's zero-plane x₃ = 0 lies INSIDE
the parent cells, so NO t₃ = 0 joint is absent — the (0,1,1)
parent has all 8 t's live (1 full-dim, 4 at dim 2, 3 at dim 1)
and the (0,0,1) parent all 8 (4 full-dim, 4 at dim 2) — the
absent-vs-boundary distinction is decided by the zero-plane's
position relative to the PARENT CELL (at I2 the plane x₃ = −3
lies outside the box, so those joints ARE absent).
FALSIFIER: any of dims1, fd size, the partition sizes, the two
terminal forms, or any live-census cell off. fdk2(I3) = 4
(the second hand's frozen value). The 16 items deliberately
include cheap independent re-derivations (the boundary vs live
censuses; the group sizes vs the partition; the group count)
— disclosed redundancy so a single typo cannot hide (the
second hand's note 3).

## §5 The count contract (frozen; recomputed from the engine
before the run and reported)

- P-A0: 112 (8 at d = 2 — the U3/U4 anchor dims1 systems; 16 at
  d = 3 — the I2/I3 dims1 systems; 88 — the live-path-systems
  parity-hole guard).
- P-A4 parity: 303 (one full-dict equality per instance).
- P-A1 census: 303 × 4 = 1212 (fd, partition, dims1-shift, fdk2).
- P-A1 deep anchors: 2 × 8 = 16 (dims1 table, fd set, fd size,
  partition sizes, the frozen absolute fdk2, all-FD-paths
  dim 3, trans0 and key1 lift-conservation under the
  zero-padding).
- P-A2: 4 × 14 = 56 (dims1 dict, fd set, partition sizes, the
  x₃-group terminal+size, the singleton terminal closed form
  (or the merge at (+,+)), the frozen fdk2 = 2, the 4
  (0,0,1)-path dims, the t* dim, the 3 boundary dims).
- P-A3: 16 (dims1, fd size, partition sizes, zero-group size,
  x₃-group size, per-parent FD counts, all-FD-dims, the (0,1,0)
  boundary census, the (0,1,1) live census, the (0,0,1) live
  census, the (0,1,0) live census, the zero-group membership,
  the x₃-group membership, the frozen fdk2 = 4, the (0,0,0)
  live census, the group count).
**TOTAL = 112 + 303 + 1212 + 16 + 56 + 16 = 1715 checks.**
The engine (`math/m009_unitA_run.py`) recomputes the count
statically BEFORE the run (`static_count()`, from the data
definitions — the probe-51 discipline) and asserts the
accumulated checks == 1715 after; either mismatch aborts.

## §6 Cost accounting (registered plan)

Per instance: the d = 2 parity pair (frozen + fresh) and the
d = 3 lift (fresh only, ~5–20× a d = 2 call). Estimated total
20–50 CPU-minutes on the Apple M1, all exact, no randomness.
The I2/I3 specimens: seconds. Wall-clock recorded; CPU
reported.

## §7 Honest limits

- The port is certified at d = 2 (parity) and on the two d = 3
  specimen anatomies ONLY; no d = 3 WALL-INVENTORY claims
  (that is unit B: the U1–U5 sweeps at d = 3).
- P-A1's lift law is DERIVED from x₃-neutrality (a proof sketch
  + a 303-instance machine census, not a general theorem over
  arbitrary lifts).
- P-A2/P-A3 are anatomy specimens at registered loci, not a
  census; the I2 quadrant law is stated for THIS skeleton
  (axis level-1, the (1,−ν,0)/(0,0,1) level-2 rows).
- The boundary-slice law is machine-confirmed at the four I2
  quadrants and I3; its general statement (transported-form
  sign-definiteness on parent cells forcing single-full-dim-t
  liveness) is CONJECTURE-GRADE pending unit B's census.
- dims1 semantics: sign cells are generically FULL-dimensional
  (half-spaces do not lower dimension; only emptiness or
  implicit degeneracy does) — verified against the frozen
  machinery's behavior this unit.

## §8 The pre-registration spot-check record

`unitA_spot.py` (throwaway, temp dir, dated 2026-11-19):
(a) parity on 5 instances (U3×2, U4×2, U1) — 5/5 SAME;
(b) the U3 neutral lift — FD equal, partition [1,8] both, fdk2
2/2, dims +1; (c) I2 at (1/4,3/2) — CAUGHT the first-hand error
(this §0); (d) the I2 quadrants + I3 — all corrected hand
derivations confirmed (the tables frozen in §4 are the
machine-confirmed ones — the predictions are therefore
DOUBLE-ANCHORED: hand derivation + spot-check, with the honest
note that the spot-check instrument is the same fresh engine
the run will use; the second hand below is the independent
check).

## §9 Registration plan

Draft (this file) → THE GENUINE SECOND HAND (a GLM-5.3#low
compute-first self-contained-prompt review: the lift-law
derivation, the boundary-slice law, the I2/I3 hand tables, the
geometry soundness lemmas, the count contract, the parity
protocol's well-posedness) → dated corrections → REGISTRATION
(commit; predictions frozen) → the run (m009_unitA_run.py,
results to math/m009-unitA-results/ + verbatim output) →
records (STATE finding, CRITIC unit, cycles bracket, M009
dated note).

— drafted 2026-11-19 (main agent; the probe-51-window + 1
window; all predictions frozen at the registration commit;
no frozen file altered).
