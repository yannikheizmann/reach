# The W ≥ 5 non-simplicity theorem (CE-B, upgraded from observation to proof)
**Filed 2026-11-21 (orchestrator first-hand). This note PROVES the
non-simplicity law of ceb-probe-chirotope-count.py for all W ≥ 5 in
the census architecture, against the VERBATIM wall semantics of the
frozen machinery (reps.build, exp-018; masked_forms_direct,
tropics.py exp-017). Cohort assumptions verified first-hand across
all 28 census nets: W1 = identity, W2 has NO zero entries, outw has
NO zero entries (rand07's lone zero is in b1 — irrelevant here).**

## Statement

**THEOREM.** Let N be a [2,2,2,1] net with W1 = I (identity), all W2
entries nonzero, all outw entries nonzero. Let walls(N) be the wall
set produced by reps.build (the frozen exp-038 machinery, VERBATIM
semantics below). If |walls(N)| ≥ 5, then walls(N) contains two
distinct parallel supporting lines — in particular the wall
arrangement is NOT a simple type.

**COROLLARY 1.** No simple arrangement type on ≥ 5 elements is
realizable by the census architecture class. In particular NONE of
the ~135 simple stretchable 8-line types (literature count, flagged
for verification; all stretchable, since non-realizable rank-3 OMs
need ≥ 9 elements) is [2,2,2,1]-realizable. Strictness is STRUCTURAL
at W ≥ 5 — this is CE-B's resurrection-bar certificate, now by
proof rather than enumeration.

**COROLLARY 2 (the census W=8 dominance, upgraded).** The probe's
W=8 observation (N_net(8) = 1 vs ≥ ~135 simple stretchable) is not
an ensemble artifact: no ensemble of census-architecture nets can
EVER realize a simple 8-type.

**BOUNDARY.** W = 4 is the exact boundary: the parallel-free
configuration (level-1 x-wall + level-1 y-wall + one diagonal per
unit) exists in the class-structure and is simple-provided the
diagonals avoid all pair-crossings-on-walls; see the tightness
conjecture below. The theorem is therefore SHARP as a statement
about W.

## Machinery semantics used (verbatim)

reps.build collects walls from two adjacency events only:

1. **Same-parent** (one differing live-combo bit): the wall is
   canonical_line(r[0], r[1], bb) where (r, bb) is a DISTINCT live
   form of the parent s — i.e. (masked_forms_direct semantics) the
   masked affine form of a live level-2 unit j at level-1 state s:
   z_j|s(x) = (Σ_{s_i=1} W2[j][i]·W1[i])·x + (b2[j] +
   Σ_{s_i=1} W2[j][i]·b1[i]). With W1 = I and s ∈ {00, 01, 10, 11}:
   - s = (1,1): r = (W2[j][0], W2[j][1])  — "diagonal" class D_j
   - s = (1,0): r = (W2[j][0], 0)          — class X
   - s = (0,1): r = (0, W2[j][1])          — class Y
   - s = (0,0): r = (0,0) — no zero line; the form is constant
     (bb = b2[j] ≠ 0 by the zero-exclusion of distinct_live_forms
     for (0,0,0), and a constant-nonzero form contributes no wall
     event; if b2[j] = 0 the form is the excluded zero form).
2. **Cross-parent** (Hamming-1 states, one differing u-bit): the
   wall is the LEVEL-1 line canonical_line(W1[i][0], W1[i][1],
   b1[i]) — with W1 = I: the axis lines x = −b1[0] (class X) and
   y = −b1[1] (class Y).

So walls(N) ⊆ {level-1 lines} ∪ {zero lines of live units in
parents (1,0), (0,1), (1,1)} — every wall's normal lies in
X ∪ Y ∪ D_0 ∪ D_1 where X = span{(1,0)}, Y = span{(0,1)},
D_j = span{(W2[j][0], W2[j][1])}.

## Proof

A parallel pair is any two walls with proportional normals and
distinct supporting lines (canonical_line dedup collapses literal
coincidences to one wall, so two CLASS-IDENTICAL walls in the set
are automatically distinct parallel lines; coincidences reduce W,
never inflate it).

Suppose walls(N) is parallel-free. Then:

- **Class X** contains at most ONE wall (any two X-walls are
  parallel: normals (·,0) ∥ (1,0); this includes the level-1 x-wall
  itself, which is an X-wall).
- **Class Y** contains at most ONE wall (same, normals (0,·)).
- **Class D_0 and D_1**: a unit j contributes at most ONE diagonal
  (its (1,1)-parent zero line is unique). So ≤ 2 diagonal walls
  total. Two diagonals from different units are parallel iff the
  W2 rows are proportional — if proportional, even fewer walls are
  possible; either way ≤ 2.
- A diagonal (a, b) with a, b ≠ 0 is parallel to NO X- or Y-wall
  (nonzero W2 excludes b = 0 / a = 0), and X-walls are not parallel
  to Y-walls (perpendicular, in fact).

Hence parallel-free implies |walls(N)| ≤ 1 + 1 + 2 = **4**.
Contrapositive: |walls(N)| ≥ 5 ⟹ a parallel pair exists ⟹ the
arrangement is non-simple (a simple type has no parallel pair and
no triple concurrence). ∎

## Bonus identity (fell out of the proof)

The (1,1)-diagonal of unit j passes through the level-1 crossing
point P = (−b1[0], −b1[1]) iff b2[j] = 0:
z_j|(1,1)(P) = a_j(−b1[0]) + b_j(−b1[1]) + b2[j] + a_j b1[0] +
b_j b1[1] = b2[j]. So **every zero in b2 forces the diagonal
through P, creating a triple concurrence with the level-1 pair**
(when both level-1 walls are present). The census b2 vectors are
nonzero (checked) — but this identity is the W = 3/4 concurrence
mechanism for the degenerate strata, and connects directly to the
λ76-B zero-parameter pocket strata.

## Tightness conjecture (W = 4 boundary, follow-up)

A simple W = 4 arrangement is plausibly realizable: take both
level-1 walls + both units' (1,1)-diagonals with b2 ≠ 0 (diagonals
miss P by the identity above) and generic W2 rows (diagonals
mutually non-parallel, crossings off the walls). Whether the
in-box wall-event conditions of reps.build admit this configuration
requires a hand-constructed verification instance — listed as the
post-landing construction task (it would show the bound 5 is exact;
failure would push the theorem to W ≥ 4 and make the census's
W=4 par=1 signature FORCED rather than observed).

## Census cross-check (already banked, ceb-probe-output.txt)

28/28 census nets are consistent with the theorem: par ≥ 1 at every
observed W ≥ 4 (theorem proves it for W ≥ 5; W = 4 remains the
empirical boundary), zero coincident pairs, perp ≥ 1 (the level-1
perpendicular pair, present in every net).

## Status and consequences

- The non-simplicity LAW is now: THEOREM for W ≥ 5; empirical
  (28/28) at W = 3–4. The signature law (deterministic (par, perp,
  zero-triples) per W) remains empirical — the theorem explains the
  par ≥ 1 part at W ≥ 5 only.
- CE-B's promotion case now rests on: this theorem (structural
  strictness + certificate-cheap obstruction for all simple types
  at W ≥ 5), the W=4 tightness construction, the 10k-ensemble
  powered count, and first-hand §29 spot-checks — all post-landing
  items except the theorem, which is done and machine-checkable
  against the verbatim semantics above.
- Conjecture-vs-proof discipline: the theorem above is PROVEN (the
  proof references only verbatim machinery semantics + checked
  cohort assumptions); the tightness claim and the W = 3/4
  empirical laws remain CONJECTURES/OBSERVATIONS until constructed
  or proven. No results-layer text may state the W = 4 boundary as
  forced.

---

## DATED EMPIRICAL CROSS-CHECK 2026-11-21 (first-hand, seconds-scale)

All 154 walls across the 28 census nets were checked against the
predicted parallelism classes: **154/154 lie in X ∪ Y ∪ D₀ ∪ D₁,
zero out-of-class walls.** Class occupancy (primary class per wall):
X 56, Y 54, D₀ 20, D₁ 24 — the wall geometry is axis-dominated
(110/154 = 71% axis-parallel). The stored wall normals match the
masked-form gradients EXACTLY as the proof's semantics step predicts
(unit j's (1,0)-parent wall normal = (W2[j][0], 0); (0,1)-parent =
(0, W2[j][1]); (1,1)-parent = (W2[j][0], W2[j][1]); level-1 walls
= (1,0)/(0,1)). The theorem's machinery-semantics reading is not a
misreading.

## Census W-distribution vs the theorem (consistency)

Observed census W values: 3, 4, 5, 6, 7 (max 7; the W=8 net in the
probe was exp-027's X5). The theorem forces par ≥ 1 at W ≥ 5; the
observed signatures have par ≥ 2 at W ∈ {5, 6, 7} — consistent and
stronger than forced (the extra parallelism beyond the forced single
pair is empirical). At W = 4 (boundary): par = 1 observed in all 7
W=4 nets — NOT forced by the theorem (the parallel-free W=4
configuration exists in the class structure) — an empirical regular-
ity of the cohort, honestly labeled as such.

## ADDENDUM (2026-11-21, later same day — two corrections, both dated)

**(A) The 135 literature count: VERIFIED, flag RESOLVED.**
Concordant authoritative sources:
- Felsner & Goodman, "Pseudoline Arrangements", Handbook of Discrete
  Computational Geometry 3rd ed. (2017), Chapter 5, Table 5.6.1: simple
  arrangements of n lines (projective isomorphism classes), n = 3..11:
  1, 1, 1, 4, 11, **135**, 4381, 312114, 41693377 [attributed AK07].
- T. Christ, "Database of Combinatorially Different Simple Line
  Arrangements" (geometry.inf.ethz.ch/christt/linearr): realizable
  PROJECTIVE order types of n points: n = 4..11: 1, 1, 4, 11, **135**,
  4381, 312114, 41848591 — equal to the line counts by projective
  duality, as expected.
- The census comparison level matches: the CE-B chirotope is projective
  OM data (χ over line triples, up to relabeling/reorientation), so 135
  is the correct ambient size for W = 8. CAVEAT recorded: under AFFINE
  refinements (dissection types, unbounded cell distinguished — Christ's
  database) the 8-line count is 38,609, and the Handbook's marked
  Euclidean pseudoline row is larger still; these are NOT the right
  comparands for the chirotope comparison but are noted to preempt
  confusion. "~135" may now be stated as exactly 135 in the results
  layer, with the projective-classes qualifier.

**(B) BOUNDARY section above is CORRECTED: the W ≥ 5 theorem is NOT
sharp as a statement about W.** The sharp-bound probe
(ceb-sharp-bound-probe-2026-11-21.md, same day) established by
construction + 46/46 search: W = 4 IS realizable (T4: {x, y, axisX, D})
but ALWAYS with a parallel pair at b1 = 0 (complete case analysis) — the
"parallel-free W = 4 configuration" of the BOUNDARY paragraph is NOT
realizable; the actual boundary is W = 3 (realizable: T2/T3, always with
the bend triple; CONJECTURE: every W ≥ 3 realization is non-simple;
simple realized types top out at W = 2, exhibited by T1). The W ≥ 5
theorem statement and proof are UNAFFECTED (still proven); only the
sharpness remark is superseded. Results-layer duty: state W ≥ 5 as
PROVEN; state the W ≥ 3 sharp bound as CONJECTURE with the probe
evidence; do NOT state W = 4 as the boundary.
