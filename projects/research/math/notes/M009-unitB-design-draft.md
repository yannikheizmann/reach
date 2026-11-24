# M009 UNIT B — THE WALL INVENTORY AT d = 3
## Design draft (pre-registration), dated 2026-11-19

Unit B of the M009 queue-item-1 scope note (the d = 3 box
extension): with the deep machinery PORTED AND CERTIFIED (unit A,
finding 102, (λ52) — the wrapper math/d3deep.py byte-identical to
the frozen d = 2 machinery on all 303 registered instances), the
wall inventory now sweeps to d = 3 in three arms.

## §0 Conventions and the dated record

- All arithmetic exact (Fractions); CPU (Apple M1); no floats; no
  randomness. The port (math/d3deep.py) and the frozen modules
  imported READ-ONLY; NO frozen file edited. The wall instrument
  (walls_on_line / wall_set_check semantics / fine) is a FRESH
  verbatim-logic copy of the registered exp-022 helpers (the
  bisection depth 20, the same sample grids DS / NU_LINE /
  T_LINE / DUPE_LINE / OFF_LINE / SWEEP), so the P-B1 faces are
  directly comparable to the registered run-3 ground truth.
- The structural key: exp-022's registered drift-free key
  (P.struct_key at d = 2; the port's struct_key_d at d = 3) — the
  dims tables, the path dims, the FD pattern set, and the FD
  terminal merge partition; coefficient VALUES do not enter, so
  the key is drift-free and its parameter-locus changes are the
  WALLS.
- **[Dated honest record 2026-11-19, pre-freeze — the
  design-time catch]** The first hand pass predicted the G2
  ν₁ = −1 sweep walls as {0}; re-derivation DURING design (before
  any machine run) caught the miss: the (1,1,0)-parent's
  (1,1,·)-terminal = (ν₂−ν₁)x₂ (u₃ OFF — no x₃ term) vanishes at
  the dupe ν₂ = ν₁ = −1, so the (−,−)-dupe zero-merge IS a wall
  for G2 (at d = 2 U4 the +1·x₂ passthrough shift — the third
  level-2 row reading u₂ — protected the dupe in (−,−); removing
  it exposes the merge). Corrected to {−1, 0} BEFORE the smoke.
- **[Dated honest record 2026-11-19, pre-freeze — the smoke]** The
  pre-registration smoke (the full face set, informal, EXPECTED
  unset; the same engine math/m009_unitB_run.py) ran 85/85 ALL
  PASS in 221.1 s — ZERO catches (contrast unit A's twelve: the
  tables here were derived with the unit-A lessons applied —
  joint feasibility checked, zero-plane positions relative to
  PARENT CELLS, terminals composed through the u₃ bit). The
  frozen predictions below are the smoke-confirmed tables; the
  genuine second hand (below) is the independent check; the
  registered run re-runs formally.

- **[Dated honest record 2026-11-19, pre-freeze — THE GENUINE SECOND\n  HAND ((λ53), ses_e0ca5d654ffeabRLN9BpIuvgKy, GLM-5.3#low; one\n  silent-return recovery)]** Verdict: **READY TO REGISTER —\n  every frozen wall set, control, and anatomy table\n  machine-confirmed exactly (0 prediction discrepancies)**, by\n  its own Fourier–Motzkin-elimination engine + its own wall\n  instrument (it even ran ALL 136² + 64² + 64² class-partition\n  pairs: the d2⟺d3 class equality held for every pair; the\n  exploratory U4 grid class count = 17 at BOTH dimensions). Its\n  extra adversarial checks beyond the brief (all PASS): the U4\n  ν₁ = −1 sweep {−2,0} (identical brackets), all four U5 lines\n  {0}, the U1 strength wall {−4,4,6} at ν = 3/2, the shadowing\n  at ν = 0. FIVE notes, ALL INCORPORATED below (E1–E5; none\n  touches a frozen prediction): E1 — the §4 derivation formula\n  corrected (the d2 t*-terminal is (|ν₁|·[ν₁<0] − |ν₂|·[ν₂<0]\n  + 1)x₂ — the draft's (|ν₁|−|ν₂|+1)x₂ held only in (−,−),\n  and its own engine proved the ν₁ = 1/2 transverse zero at\n  ν₂ = −1, not −3/2 — the frozen control {−1,0} was RIGHT, the\n  formula sentence was WRONG); E2 — the explicit 85-item\n  check enumeration published (§5); E3 — U2's rotating row is\n  the LEVEL-1 row r2 = (1,−1+t) (the reading that yields\n  {1/2}; the level-2-row reading would give {0,1,2}); E4 — the\n  dupe wording: the (1,0)/(0,1) t-cells do not die, they LOSE\n  FULL DIMENSIONALITY (closed cells stay nonempty at d−1);\n  E5 — the grid definitions stated in §5. ITS OWN honest\n  record: three of its own bugs caught during the review (a\n  non-drift-free key encoding; a Fourier–Motzkin position bug\n  that kept cancelled variables; and a hand-derivation error —\n  the UNMASKED transport, fd = 33, falsely indicting the draft\n  anchor until its engine corrected it to 27) — the\n  transport-masking hand-error pattern now confirmed FOUR times\n  independently across three different agents.

## §1 The question

Does the exp-022 WALL INVENTORY (the parameter loci where the
drift-free structural key changes) carry to d = 3 — (a) verbatim
under x₃-neutrality (the derived law), and (b) what CHANGES for
genuine 3-input participation? The unit's central objects: the
COINCIDENCE-WALL MECHANISMS (zero-merges and live-set switches)
under the third row reading u₃ instead of u₂.

## §2 P-B1 — the neutral-lift wall law (derived; 61 checks)

THE LAW: the x₃-neutral lift (level-1 rows zero-padded) conserves
the FD set, the merge partition, fdk2, and shifts every nonempty
cell dim by +1 (unit A, 1212/1212) — and since the drift-free
key's discriminating components are exactly the FD set + the
partition (+ uniformly shifted dims), two parameters carry the
SAME d = 3 lift key iff they carry the same d = 2 key. Hence the
class partition of the parameter space is lift-invariant, and the
wall loci — the class-change boundaries — are IDENTICAL; with the
same deterministic bisection, the bracket LISTS are identical.

Faces (each line: (a) the d = 2 control re-verified against the
REGISTERED prediction; (b) the d = 3 lift wall set against the
SAME prediction; (c) the exact bracket-list equality):
- U1: the δ₁-lines (samples = the DS grid) at all 8 registered ν;
  the registered predictions {−4, 4} (+ the strength wall 6 at
  ν = 3/2); the shadowing class(−6) == class(−5); the class count
  14 over the 136-point grid (d = 2, d = 3, and the full
  class-partition equality over all 136² pairs).
- U5: the ν-lines (NU_LINE) at δ₁ ∈ {−3,−1,1,3}; predicted {0}.
- U2: the rotation line (T_LINE); predicted {1/2}. [E3, second\n  hand: the rotating row is the LEVEL-1 row r2 = (1,−1+t) —\n  the registered reading; the level-2-row reading would give\n  {0,1,2}.]
- U3: the class count 12 over the 64-point grid (× the partition
  equality); the dupe-line {0}; the off-diagonal {0,1,2}.
- U4: the v3-2 sweeps: ν₁ = 1 → {−1,0,1}; ν₁ = −1 → {−2,0}; the
  grid class counts d2 == d3 (+ the partition equality).
FALSIFIER: any (a) failure = the registered d = 2 record or the
fresh instrument is wrong (a serious event, recorded); any (b)/(c)
failure = the lift law fails at the walls — refuting the unit-A
law's extension to loci, or the port.

## §3 P-B2 — the G2-family (genuine d3, all-crossing; 14 checks)

The skeleton [3,3,3,1]: W0 = I₃, b0 = (0,0,0) (ALL THREE axis
units cross the box); W1 rows (1,−ν₁,0), (1,−ν₂,0), (0,0,1) —
THE THIRD LEVEL-2 ROW READS u₃ (not u₂ as at d = 2); output
(1,−1,1), b = 0. THE MECHANISM (the unit's central law): the
(1,1,s₃)-parents' (1,1,·)-terminal = (ν₂−ν₁)x₂ + s₃·x₃ — the d = 2
form (ν₂−ν₁+1)x₂ gains +x₃ and LOSES the +1·x₂ passthrough shift.
Consequences, all hand-derived and smoke-confirmed:
- THE GLOBAL WALL ν₂ = ν₁−1 DIES: the (ν₂−ν₁)x₂+x₃ and
  (ν₂−ν₁)x₂ forms never vanish identically (the x₃ coefficient is
  1; the +1 shift that produced the d = 2 zero at ν₂ = ν₁−1 is
  gone).
- THE (−,−)-DUPE ZERO-MERGE WALL IS BORN: at ν₁ = ν₂ < 0 the
  (1,1,0)-parent's (1,1,·)-terminal = (ν₂−ν₁)x₂ ≡ 0 → merges into
  the zero group (at d = 2 U4 the +1 shift made it x₂ ≠ 0 — NOT
  a wall there; the registered v3-1 law's "(−,−) not a wall" is
  REVERSED at d = 3 by the row change).
- THE (+,+)-DUPE LIVE-SET WALL SURVIVES: the (1,0)/(0,1) t-cells
  LOSE FULL DIMENSIONALITY at the dupe (they stay nonempty at
  dimension d−1 under the closed-cell convention — E4, second
  hand; what changes is FD status, the live set 3→2 across the
  (t₁,t₂) pairs) — the same transverse mechanism as d = 2.
- The blooms νᵢ = 0 survive (zero-form degenerations).
PREDICTIONS (frozen, smoke-confirmed): the ν₁ = 1 sweep → walls
{0, 1} (the d = 2 {−1,0,1} LOSES −1 — the ν₂ = ν₁−1 wall's death
at a locus where it was registered); the ν₁ = −1 sweep → {−1, 0}
(the (−,−)-dupe wall's birth at ν₂ = −1); the dupe-line itself →
{0} (the dupe structures are constant ALONG the line; only the
bloom at 0); the d = 2 U4 dupe-line control (a NEW d = 2 claim,
derived: constant-along + the bloom) → {0}.
THE ANATOMY ANCHOR at (1/4, 3/2) (frozen): fd = 27 paths (the
per-parent counts 8/2/2/4/6/1/1/3); the terminal partition
**[1, 1, 2, 2, 7, 14]**: the ZERO group 14 (the (0,0,0)-parent's
8 all-off paths + the (1,0,0)-parent's 2 (the x₁−x₁ dupe cancel)
+ the (0,1,0)-parent's 2 (both ν-rows sign-definite-inactive) +
the (1,1,0)-parent's (0,0,·) 2); the x₃ group 7 (the
(0,0,1)-parent's 4 + the (1,0,1)-parent's 1 (x₁−x₁+x₃) + the
(0,1,1)-parent's 1 + the (1,1,1)-parent's (0,0,1) 1); the
(ν₂−ν₁)x₂ group 2 and the x₁−ν₁x₂ group 2 (the (1,1,0)-parent's
(1,1,·)/(1,0,·)); the singletons (ν₂−ν₁)x₂+x₃ = (0,5/4,1)x+0 and
x₁−ν₁x₂+x₃ = (1,−1/4,1)x+0 (the (1,1,1)-parent's); fdk2 = 8
(all eight transported level-2 sigmas distinct at generic ν).
FALSIFIER: any sweep wall set off, any anchor cell off.

## §4 P-B3 — the I3-family (genuine d3, u₁-dead; 10 checks)

The skeleton: b0 = (−3,0,0) (unit A's I3 family). The (0,s₂,s₃)
parents only (u₁ never activates); the (0,1,0)-parent's t*-paths
terminal = c·x₂ where **c = −ν₁·[ν₁<0] + ν₂·[ν₂<0]** (no x₃ term
— u₃ off); the (0,1,1)-singleton's terminal = c·x₂ + x₃. The d = 2
U3 analog terminal was (|ν₁|−|ν₂|+1)x₂ — the +1 shift again.
Consequences (hand-derived, smoke-confirmed):
- The d = 2 zero-merge wall (the global line ν₂ = ν₁−1 in (−,−),
  crossing the transverse ν₁ = −1/2 line at ν₂ = −3/2) DIES at
  the x₃-reading rows.
- A NEW (−,−)-dupe zero-merge wall is BORN: c = −ν₁+ν₂ = 0 at
  ν₁ = ν₂ < 0 (the (0,1,0)-parent's t*-paths land the ZERO
  terminal; the (0,1,1)-singleton lands x₃, merging with the x₃
  group) — the merge RELOCATES from the global line to the dupe.
- In (+,+) the c = 0 merge holds QUADRANT-WIDE (no wall locus). **[E1, second hand's dated
correction 2026-11-19, pre-freeze]** The draft's first formula
"(|ν₁|−|ν₂|+1)x₂ = 0 at |ν₂| = |ν₁|+1" was correct ONLY in
(−,−); the correct d = 2 t*-terminal is
**(|ν₁|·[ν₁<0] − |ν₂|·[ν₂<0] + 1)·x₂** — so in (+,−) the
zero-merge sits at |ν₂| = 1 (ν₂ = −1 for EVERY ν₁ > 0), which is
exactly why the frozen transverse control ν₁ = 1/2 → {−1, 0}
was RIGHT while the formula sentence was WRONG (the second
hand's engine proved it: U3-d2 (1/2,−3/2) → (−1/2)x₂ ≠ 0). The
frozen predictions were never affected; the sentence is
corrected here, not silently.
PREDICTIONS (frozen): the dupe-line → {0}; the off-diagonal
(ν₁+ν₂ = 1) → {0, 1} (the d = 2 {0,1,2} LOSES 2 — the p01-analog
zero-merge's death); the transverse ν₁ = −1/2 → {−1/2, 0} (the
dupe zero-merge at ν₂ = ν₁, NOT the d = 2's −3/2); the transverse
ν₁ = 1/2 → {0} (the (+,−) side never merges; the (+,+) side is
constant). THE NEW d = 2 U3 CONTROLS (hand-derived: the d = 2
t*-terminal (|ν₁|−|ν₂|+1)x₂ = 0 at |ν₂| = |ν₁|+1, the global
line's transverse crossings): the transverse ν₁ = −1/2 →
{−3/2, 0}; the transverse ν₁ = 1/2 → {−1, 0}. THE ANCHOR at the
(−,−)-dupe (−1/2,−1/2): fd = 15; the partition **[10, 5]** (the
zero group 10 = the (0,0,0)-parent's 8 + the (0,1,0)-parent's 2
t*-paths; the x₃ group 5 = the (0,0,1)-parent's 4 + the
(0,1,1)-singleton 1).
FALSIFIER: any wall set, control, or anchor cell off.

## §5 The count contract (frozen; the explicit enumeration — E2)

The grids (E5): DS = (−7, −5, −4, −3, −2, −3/2, −1, −1/2, 0,
1/2, 1, 3/2, 2, 3, 4, 5, 7) (17 points); NUS = (−2, −1, −1/2,
0, 1/2, 1, 3/2, 2) (8); NU_LINE = DUPE_LINE = SWEEP =
fine(−2,2,32); T_LINE = fine(0,3,24); OFF_LINE = fine(−1,2,24).

The 85 checks, explicitly:
- P-B1 (61): U1 lines at the 8 NUS ν — 3 each (d2 control, d3
  lift, bracket equality) = 24; U1 class counts (d2 = 14,
  d3 = 14, the 136²-pair partition equality) = 3; U1 shadowing
  (d2, d3) = 2; U5 lines at δ₁ ∈ {−3,−1,1,3} — 3 each = 12;
  U2 rotation — 3; U3 class counts (d2 = 12, d3 = 12, the
  64²-pair partition equality) = 3; U3 dupe-line — 3; U3
  off-diagonal — 3; U4 sweep ν₁ = 1 — 3; U4 sweep ν₁ = −1 — 3;
  U4 grid (d2 == d3 class counts, the 64²-pair partition
  equality) = 2.
- P-B2 (14): the anchor anatomy = 10 (the fd set, the partition
  sizes, the zero-group existence+size, the x₃-group, the
  (ν₂−ν₁)x₂ group, the x₁−ν₁x₂ group, the two singleton
  memberships, the zero-group membership, fdk2 = 8); the three
  wall faces (ν₁=1, ν₁=−1, the dupe-line) = 3; the d2 U4
  dupe-line control = 1.
- P-B3 (10): the four line faces (dupe, off-diagonal,
  transverse ν₁=−1/2, transverse ν₁=1/2) = 4; the two d2 U3
  transverse controls = 2; the anchor (fd size 15, partition
  [10,5], the zero-group, the x₃-group) = 4.
**TOTAL = 85 checks.** The engine recomputes the count statically
BEFORE the run and asserts the accumulated checks == 85 after.

## §6 Cost accounting

The smoke: 221.1 s wall-clock (the whole face set, both
dimensions, all lines and grids). The registered run: the same
± the class-partition pair loops (negligible). Honest estimate:
~4 CPU-min.

## §7 Honest limits

- The genuine-d3 claims are for THESE skeletons (axis level-1
  rows; the (1,−ν,0)/(0,0,1) level-2 rows; the (1,−1,1) output)
  — the "third row reads u₃" mechanism is the row change, and
  the wall-death/birth claims are the CONSEQUENCES for these
  families, not a general d = 3 wall law.
- The wall faces are line-sweep evidence on the registered/new
  lines; the wall-BIRTH/DEATH mechanisms are derived and
  machine-confirmed at the line loci, but no full (ν₁,ν₂)-plane
  wall CARTOGRAPHY is claimed (that would need a 2-D scan — a
  natural later unit).
- The U4 d2 dupe-line and the U3 d2 transversals are NEW d = 2
  claims (controls), derived here and machine-confirmed by the
  smoke; they extend the registered d = 2 record and will be
  recorded as such.
- The class-count faces verify EQUALITY (d3 == d2); the absolute
  U4 grid class count is recorded exploratory, not claimed.

## §8 Registration plan

Draft (this file) → THE GENUINE SECOND HAND ((λ53); GLM-5.3#low
compute-first self-contained prompt: its own Fourier–Motzkin
engine + its own bisection instrument from the semantics;
verify the lift-law derivation, the G2/I3 wall mechanisms, the
anatomy tables, the new d2 control claims, the count) —
**LANDED (one silent-return recovery): READY TO REGISTER, 0
prediction discrepancies, E1–E5 incorporated above, extra
adversarial checks beyond the brief all PASS** → dated
corrections applied → REGISTRATION (commit; EXPECTED = 85
frozen) → the run (math/m009_unitB_run.py; output verbatim to
math/m009-unitB-results/run-output.txt) → records (STATE finding
103, CRITIC unit 73, cycles, the M009 dated note).

— drafted 2026-11-19 (main agent; the unit-A window + 1; all
predictions frozen at the registration commit; no frozen file
altered).
