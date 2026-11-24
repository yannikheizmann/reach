# λ108 (unit 124) — H020's minimax affine coarsening: the registered future derivation obligation — 2026-11-21 (worker lane; PROVISIONAL per §28 two-hands)

Worker prompt: audits/lambda108-minimax-coarsening-PROMPT.md (fired by
the orchestrator 2026-11-21 afternoon). Object: H020's self-demoted
record's own registered future candidate — the MINIMAX AFFINE
COARSENING — which the §29 layer (2026-11-22 early hours) sharpened
into a binding forward obligation: "if the minimax affine coarsening
(argmin_g sup_C |f−g|) is ever derived, it MUST be positioned as the
classical best-approximation strategy (Lyche–Mørken 1987)
specialized to the arrangement setting, with the refined-vertex
exact computation as the only new mechanics" (H020 l.354–358,
verbatim). This lane discharges that derivation obligation. The H020
record itself is NOT edited (the orchestrator writes record layers).
Results PROVISIONAL (§28); the orchestrator adjudicates.

## Process note (recorded failure, per the restart instruction)

The first attempt at this lane exited silently after the background
absorption phase (reads of the H020 record, the frozen probe
audits/scratch-h020-zeroseg-join/h020_definitional_probe.py, the λ102
re-audit, the λ103 BAR-MIXED precedent, and the reps/tropics
machinery) and BEFORE the write-first skeleton was created — a
violation of the binding write-first mandate. No tool error and no
mathematical blocker was involved; the failure is recorded here
honestly and the lane restarted in the correct order: skeleton FIRST
(this commit), then derivation, then machine verification, then
verdict. Bars below were frozen at this commit, before any
derivation or machine work.

Prompt-garbling check (the prompt's own instruction): the prompt is
coherent; the registered anchors all reproduce from the frozen
records — wall 4 = x = 5/3 with subsegments [−4,2] (zero), [2,3]
(zero), [3,4] (nonzero, jump (11/6, 0)); the phantom-kink magnitude
11/6; the d-spread [385/348, 187/18] with ratio 986/105 ≈ 9.39×;
the coarsened pentagon C with vertices (−4,3), (5/3,3),
(395/174, 195/58), (73/33, 4), (−4, 4); A_L = ((0, −55/18), 55/6),
A_R = ((11/6, −55/18), 55/9); tropics.certified_box(net) returns
(constraints, M) with the scalar M SECOND (verified against
experiments/exp-017-tropical-sizes-probe/tropics.py l.277–330). One
terminology note, not garbling: the prompt's "DEAD/CK-const/SHEAF"
wall classes are the exp-042 census conventions (PREREGISTRATION-
H008-EXP042.md l.79–87; exp-042 run_exp042.py l.187–199), applied
here to the stored exp-041 per-subsegment jump data.

## Status: COMPLETE — verdict BAR-DERIVE with the mandatory BAR-PARTIAL quasi-uniqueness rider; 25/25 machine bars PASS (M1–M10); PROVISIONAL (§28; orchestrator adjudicates)

---

## The question (from the prompt; answered in order)

H020's registered naive coarsening definitions both FAILED on
partial-extent wall deletions (the frozen witness: net 2 wall 4):

- **D-ii (affine re-interpolation)** is not well-defined: the
  coarsened cell C (pentagon) admits NO affine function interpolating
  f's five vertex values (exact rank certificate — 5 conditions on
  3 affine dof).
- **D-i (hinge subtraction)** does not define a coarsening either:
  the global form retains a phantom kink of exactly 11/6 across the
  zero-jump extent; the local truncated form is discontinuous at the
  strip's side boundaries. (Both faces of the same Kahlert–Chua
  Eq.-(15) closed-path violation, per the λ102 V3 engagement.)
- The naive coarsening CHOICE spans d ∈ [385/348, 187/18] — a 9.39×
  spread (left-extension vs right-extension).

The record's own noted future candidate — the minimax affine
coarsening — is the classical fix:

  f_τ(C) := argmin_{g ∈ S(A_τ, C)} sup_{x ∈ C} |f(x) − g(x)|  per
  coarsened cell/extent;  d_τ := the value.

Deliverables (the prompt's four): (1) well-posedness on the
partial-extent deletion cases that broke D-i/D-ii — existence,
uniqueness, or the exact quasi-uniqueness characterization;
(2) the exact argmin, the exact minimax value d_τ, and the exact
τ-curve on the frozen witness (net 2 wall 4), via the refined-vertex
exact LP structure, compared against the frozen 9.4× spread;
(3) the τ-curve over the witness arrangement's wall classes
(DEAD/CK-const/SHEAF per the frozen census conventions), the
trade-off table, and the zero-jump stratum (d = 0) as the τ = 0
endpoint connecting H020's census to the canonical filtration;
(4) the Lyche–Mørken positioning with the only-new-mechanics
statement.

## Definitions (frozen up front, so the verdicts are unambiguous)

- **Arrangement A:** the rep's wall list (normalized rational lines
  (a, b, c), the line ax + by + c = 0; canonical_line form), as
  rebuilt through the production path (fc1.random_net, the pinned
  exp-038 stream; the frozen probe's idiom, copied with provenance —
  never importing probe_l92.py). Box B = [−M, M]²; for the witness
  computations the frozen probe's box [−4, 4]² is used (matching the
  stored exp-041 extents); tropics.certified_box(net) is the
  certified big box (returns (constraints, M), scalar second) and is
  used only for machinery provenance, not for the witness geometry.
- **S(A, B):** continuous PWL functions on B, affine on each cell of
  A's induced partition.
- **Coarsened arrangement A_τ:** A minus the walls (wall-level
  deletion) whose subsegment jump data falls under the tolerance τ;
  subsegment-level gluing at τ = 0 is the zero-jump stratum (H020
  part (a): 231/231 certified d = 0).
- **Coarsened cell C:** a cell of A_τ's induced partition on B
  (full-dimensional; for the witness, the pentagon C = the cell of
  the arrangement minus wall 4 containing (5/3, 7/2)).
- **S(A_τ, C):** the restrictions to C of the continuous PWL
  functions on the coarsened complex — on a single coarsened cell
  this is exactly the 3-dimensional space Aff(C) of affine functions
  on C.
- **The minimax affine coarsening (the derived definition):**
  f_τ|C := argmin_{g ∈ Aff(C)} sup_{x∈C} |f(x) − g(x)|;
  d_τ(C) := min_{g ∈ Aff(C)} sup_{x∈C} |f(x) − g(x)|;
  d_τ(f) := max over coarsened cells (cells not touching a deletion
  contribute 0 — f is affine there and is its own unique argmin).
- **Refined complex / refined vertices V(C):** C cut by the kink
  walls of f that cross its interior (for a cell of A_τ these are
  exactly the deleted walls crossing C); V(C) := the vertices of
  that refinement (vertices of C plus the deleted-wall crossings of
  ∂C). THE central mechanism: sup_C |f − g| for affine g is
  ATTAINED on V(C) (f − g is PWL on the refined complex).
- **Wall classes (frozen census conventions, exp-042):** per wall,
  from the stored exp-041 per-subsegment sampled jump data —
  DEAD: no sampled nonzero jump; CK-const: all sampled nonzero
  jumps equal; SHEAF: ≥ 2 distinct sampled nonzero jumps.
- **The certified coarsening distance:** d_τ(f) as a function of τ —
  the τ-filtration's canonical step function (deliverable 3).

## Derivation plan

1. **Well-posedness (deliverable 1):**
   (a) Lemma EXISTENCE: the argmin set is nonempty for every
   coarsened cell (compactness of sublevel sets in the 3-dim
   Aff(C); continuity of g ↦ sup_C|f−g|).
   (b) Lemma REFINED-VERTEX REDUCTION: sup_C |f − g| = max over
   V(C), exactly — making the problem a finite exact LP in
   (t, a, b, c) with 2·|V(C)| rational constraints. Machine-checked
   at the witness (vertex equality + fresh-grid sampling).
   (c) VALUE UNIQUENESS: d_τ(C) is a minimum of a convex function on
   a convex set — always a single exact rational.
   (d) ARGMIN STRUCTURE: the argmin set is the polytope
   P_d = {g ∈ Aff(C) : |f(v) − g(v)| ≤ d for all v ∈ V(C)} —
   nonempty, convex, compact. Uniqueness characterized exactly:
   any two minimizers differ by an affine function vanishing on the
   extremal set of their midpoint; three non-collinear extremal
   refined vertices force uniqueness. Aff(C) on a 2D cell is NOT a
   Haar space (a nonzero affine function vanishes on a whole line),
   so non-uniqueness is possible in general — an exact constructed
   instance is derived and machine-checked to characterize the
   quasi-uniqueness sharply (what is canonical: the VALUE always;
   the argmin up to the characterized degenerate stratum).
2. **Exact computation on the frozen witness (deliverable 2):**
   V(C) for the pentagon = 6 refined vertices; exact LP (all
   4-subsets of the 12 constraints solved in Fractions); the exact
   argmin, the exact d_τ; the dual/alternation certificate
   (explicit nonneg weights on the extremal vertices); the argmin
   polytope P_d enumerated (uniqueness decision); fresh-point
   reproduction (fresh rational points, two engines: net_eval vs
   route_eval); comparison against the frozen 385/348, 187/18, and
   the 986/105 spread.
3. **The τ-curve (deliverable 3):** per wall of the witness
   arrangement: class (DEAD/CK-const/SHEAF per the frozen
   conventions), τ-threshold (max sampled |jump|), merged-cell
   count, exact d_τ (per functional subsegment's merged cell), the
   trade-off table; the zero-jump stratum re-verified at net 2
   (zero subsegments glue with d = 0 exactly, J2–J4-style, code
   copied with provenance from the frozen zero-join probe) as the
   τ = 0 endpoint.
4. **Positioning (deliverable 4):** the Lyche–Mørken 1987 credit
   line verbatim; the only-new-mechanics statement.

## PRE-REGISTERED both-way BARS (frozen at this commit, BEFORE any derivation or machine run; mirroring the λ103 preregistration discipline)

- **BAR-DERIVE:** well-posedness proven (existence + refined-vertex
  reduction + value uniqueness + argmin-structure theorem) AND exact
  machine-verified values on the witness (the argmin, d_τ, the
  τ-curve points) with fresh-point reproduction — with the argmin
  UNIQUE on the frozen witness itself.
- **BAR-OBSTRUCT:** the minimax itself is ill-posed/non-unique ON
  THE WITNESS (exhibit it exactly — then the τ-filtration canonical
  story dies and the record must say so).
- **BAR-PARTIAL:** well-posed with characterized quasi-uniqueness —
  state exactly what is unique (the value d_τ; the argmin on the
  witness) and what is conventional (the argmin on the characterized
  degenerate stratum, with the exact freedom: affine directions
  vanishing on the extremal set) — mirroring the λ103 L3 BAR-MIXED
  precedent.

Bar-adjudication rule (pre-committed): the witness decides between
BAR-DERIVE and BAR-OBSTRUCT (unique vs non-unique/ill-posed argmin
on net 2 wall 4); the general theory layer decides whether the
verdict carries the BAR-PARTIAL quasi-uniqueness rider (if the
argmin is non-unique on some legitimate coarsening instance, the
rider is mandatory even under BAR-DERIVE).

Honesty pre-commitments (before any computation): exact Fractions
only, int line coefficients coerced at load (they produce silent
floats otherwise); no float contamination anywhere; every FAIL
recorded, never retro-fitted; positive and negative controls on the
machinery (the D-i/D-ii obstruction facts must REPRODUCE before any
new value is trusted; a constructed-instance control for the LP
solver where the answer is known by hand); read-only on the repo
except this directory; the H020 record, exp-042, and the λ105 lane
untouched; frozen probe code reused by COPYING with dated
provenance notes, never imported across module boundaries
(execution at import would overwrite frozen state); seconds-scale
compute only.

## DATED HAND-DERIVATION LAYER 2026-11-21 (evening): the witness worked by hand — predictions registered BEFORE the machine run

Exact Fractions throughout; every value below is a PREDICTION the
machine must independently confirm (the LP is solved by exhaustive
exact basis enumeration, a different algorithm than this hand
derivation). If the machine disagrees with any hand value, the
hand layer is recorded as failed and the machine value stands.

### The obstruction witness, re-derived (all reproducing the frozen probe)

Wall 4 = (1, 0, −5/3) (x = 5/3); coarsened cell C = the pentagon
with vertices v₁ = (−4,3), v₂ = (−4,4), v₃ = (5/3,3),
v₄ = (5/3,4), v₅ = (395/174, 195/58), v₆ = (73/33,4) — note v₄
lies on the box top edge (x = 5/3 crosses the top edge y = 4; the
frozen probe's P3 vertex list plus this crossing). Adjacent pieces:
A_L = ((0, −55/18), 55/6) — i.e. A_L(x,y) = −(55/18)(y−3),
independent of x; A_R = ((11/6, −55/18), 55/9) — i.e.
A_R(x,y) = (11/6)(x−5/3) − (55/18)(y−3). So ON THE COARSENED CELL:

  f|C = (11/6)·max(0, x − 5/3) − (55/18)(y − 3)   (exact).

f's values at the refined vertices: f(v₁)=f(v₃)=0,
f(v₂)=f(v₄)=−55/18, f(v₅)=0 (exact:
(11/6)(395/174) − (55/18)(39/58) + 55/9 = 0), f(v₆)=−407/198.

### The refined-vertex LP

The refined complex of C is C cut by x = 5/3 (the deleted wall is
the only kink inside C — C is a cell of the coarsened arrangement);
V(C) = {v₁,…,v₆} (5 pentagon vertices + the crossing (5/3,4)).
Problem: minimize t over (t, a, b, c) ∈ ℚ⁴ s.t.
|f(v_i) − (a·x_i + b·y_i + c)| ≤ t for i = 1..6.

### Hand solution (prediction)

Write the error e = f − g. Since f|C = H(x) − (55/18)(y−3) with
H(x) = (11/6)max(0, x−5/3), try g matching the y-slope (b = −55/18)
so e is independent of y: e(x) = H(x) − a·x − γ (γ := c − 55/6).
The 2D problem then reduces to the 1D Chebyshev problem on
x ∈ [−4, 395/174] (every x of C's x-range is realized, and with
e independent of y, sup_C|e| = sup over that x-interval), with H
PWL (0 then (11/6)(x−5/3)) and breakpoints −4, 5/3, 395/174. The
1D problem (a, γ) is Haar — unique, solved by 3-point alternation:

  e(−4) = +d,  e(5/3) = −d,  e(395/174) = +d.

Solving: a = 6d/17, γ = 7d/17, and
385/348 − (395/174)a − γ = d gives d = (385/348)·(493/1091), i.e.

  **PREDICTED d_τ(C) = 6545/13092 ≈ 0.4999237…**

  a = 385/2182, γ = 2695/13092, c = 55/6 + 2695/13092
    = 122705/13092, b = −55/18:

  **PREDICTED argmin g*(x,y) = (385/2182)x − (55/18)y + 122705/13092.**

Predicted extremal structure: e(v₁) = e(v₂) = +d (the whole left
edge x = −4), e(v₃) = e(v₄) = −d (the whole kink line x = 5/3
within C), e(v₅) = +d; e(v₆) = 1 − (385/2182)(73/33) − 2695/13092,
|e(v₆)| < d (interior). Alternation +,+,−,−,+ on 5 extremal
vertices.

Why no y-slope mismatch can help (u = b + 55/18 ≠ 0): the left part
of C is the rectangle [−4, 5/3]×[3,4] with full y-range at every x;
a nonzero u adds |u|/2 spread at every extremal x while the
extremal x-values (−4, 5/3, 395/174) are pinned by the 1D
alternation lower bound (the three points (−4,·), (5/3,·),
(395/174, ·) with values 0,0,385/348 force max error ≥ 6545/13092
regardless of u — the lower-bound argument is registered for the
machine to verify via the full 2D LP, which is the authority).

Predicted dual certificate (optimality): explicit nonnegative
weights supported on the extremal set {v₁,…,v₅} with signed basis
vectors summing to zero — from the x-equation
−4A + (5/3)B + (395/174)c₅ = 0 with B = A + c₅:
c₅ = (406/685)A; then c₄ = 4233/19855·A ≥ 0 with c₁ = A, c₂ = 0,
c₃ = B − c₄ > 0 (machine to verify exactly).

**[CORRECTED 2026-11-21, post-machine — the original prediction
immediately above is WRONG and stands unedited for the record.]**
The machine REFUSED these weights (M4 FAIL on the first run,
recorded in run-log history; not retro-fitted). The hand error: a
SIGN SLIP in the x-equation — the v₃/v₄ terms carry σ = −1, so the
equation is −4A − (5/3)B + (395/174)c₅ = 0, not +. The correct
machine-solved certificate (all weights positive) is
c₁ = 1, c₂ = 0, c₃ = 734/105, c₄ = 17/5, c₅ = 986/105 — note c₅
involves the frozen 986/105 spread ratio — with Σcᵢσᵢφ(vᵢ) = 0
exactly. All OTHER hand predictions (d, g*, the extremal pattern,
the quasi-uniqueness instance) were CONFIRMED by the machine. Per
the pre-commitment: the machine value stands; the hand failure is
recorded, not hidden.

Predicted uniqueness: the extremal set contains three non-collinear
vertices ⟹ any two minimizers differ by an affine function
vanishing on {v₁,…,v₅} ⟹ identically zero ⟹ **the argmin is UNIQUE
on the witness** (machine: the argmin polytope P_d enumerates to a
singleton).

### Predicted comparisons against the frozen naive spread

- d_τ = 6545/13092 vs left-extension 385/348 (the better naive
  choice): improvement factor (385/348)/(6545/13092) = 1091/493
  ≈ 2.2138×.
- vs right-extension 187/18: factor 2182/105 ≈ 20.78×.
- The minimax sits at roughly 45% of the smaller naive endpoint —
  the certified-approximation middle tier is REAL and exact on the
  obstruction witness (the D-i/D-ii spread was an artifact of the
  two registered naive definitions, as the §29 layer anticipated).

### The general quasi-uniqueness (hand; machine-checked sharpness instance)

Aff(C) on a 2D cell is not Haar (nonzero affine functions vanish
on lines), so non-uniqueness is possible in general. Constructed
sharpness instance: cell T = conv{(−1,0), (1,0), (0,1)}, kink wall
x = 0, f = 1 − y/2 − |x| on T (continuous PWL; values 0 at
(±1,0), 1 at (0,0), 1/2 at (0,1)). The three collinear line-points
force d ≥ 1/2 (1D alternation on y = 0), and EVERY g_β = 1/2 + βy
with |β| ≤ 1/2 attains d = 1/2: **a full segment of argmins**
(the free directions are exactly the affine functions vanishing on
the collinear extremal set y = 0). PREDICTION: the machine LP
reproduces the segment exactly. This instance is NOT a witness case;
it characterizes the quasi-uniqueness rider (canonical: the value;
conventional: the argmin choice on the collinear-extremal stratum —
no convention is needed on the witness, where the argmin is
unique).

## DATED RESULTS LAYER 2026-11-21 (evening): ALL MACHINE BARS PASS (M1–M10); run 2.1 s; log: run-log.txt; script: l108_minimax.py

Script: l108_minimax.py (this directory; provenance notes inside —
frozen probe code COPIED with dated notes, never imported across
module boundaries; probe_l92.py never imported; exp-042 and λ105
untouched; exact Fractions with int-coefficient coercion at load;
tropics.certified_box(net) consumed as (constraints, M) with the
scalar M SECOND — M_cert = 81 for net 2, recorded; the witness
geometry uses the frozen probe's data box [−4,4]², which is the
exp-041 extent box and lies inside the certified box).

**Machine bars (all PASS):**

- **M1 (machinery reproduction controls — the frozen probe's own
  facts must reproduce before any new value is trusted):** wall 4
  = (1,0,−5/3) with stored subsegments [−4,2] (zero), [2,3]
  (zero), [3,4] (nonzero, jump (11/6,0)) ✓; adjacent pieces
  A_L = ((0,−55/18), 55/6), A_R = ((11/6,−55/18), 55/9) at
  patterns 0110000/0110100 ✓; the coarsened pentagon's 5 vertices ✓;
  the D-ii rank certificate reproduces (no affine function
  interpolates f's five vertex values) ✓; the naive spread
  [385/348, 187/18], ratio 986/105 ✓.
- **M2 (refined vertices, two engines):** V(C) = the 5 pentagon
  vertices + the kink-line crossing (5/3, 4) — 6 refined vertices;
  f-values (0, −55/18, 0, −55/18, −37/18, 0) with
  f(395/174,195/58) = 0 and f(73/33,4) = −37/18 = −407/198 (the
  hand layer's unsimplified form); net_eval and route_eval agree
  on all 6 (6/6 routable, 0 disagreements).
- **M3 (the exact LP, exhaustive exact basis enumeration):**
  **d_τ(C) = 6545/13092** — equal to the hand prediction to the
  last digit; **argmin g\*(x,y) = (385/2182)x − (55/18)y +
  122705/13092** — equal to the hand prediction; the argmin
  polytope P_d enumerates to a SINGLETON — **the argmin is UNIQUE
  on the witness.**
- **M4 (dual/optimality certificate):** machine-solved nonneg
  weights c₁..c₅ = 1, 0, 734/105, 17/5, 986/105 on the five
  extremal vertices, signed basis sum (0,0,0) EXACTLY. (The
  hand-predicted weights were refused and corrected — see the
  [CORRECTED] note in the hand layer; the two-hands discipline
  worked as designed.)
- **M5 (extremal structure):** error pattern +d, +d, −d, −d, +d at
  ((−4,3), (−4,4), (5/3,3), (5/3,4), (395/174,195/58)) — the
  whole left edge +, the whole kink line −, the far vertex +; the
  sixth vertex interior with e(v₆) = 5287/13092 < d. Five
  extremal vertices containing three non-collinear ones (the
  uniqueness certificate structure).
- **M6 (fresh-point reproduction + comparisons):** 1,675 fresh
  in-cell rational points; sup|f−g\*| over the fresh grid =
  6545/13092 ≤ d with equality attained on the extremal left edge
  (worst fresh point (−4, 27/8)); route_eval agrees with net_eval
  on all 1,675 routable fresh points (two engines, 0
  disagreements). Exact comparisons: the minimax beats the naive
  left-extension 385/348 by **1091/493 ≈ 2.213×** and the naive
  right-extension 187/18 by **2182/105 ≈ 20.78×**; d_τ ≈ 0.499924
  sits at ≈ 45.2% of the smaller naive endpoint.
- **M7 (quasi-uniqueness sharpness instance — the negative
  control for uniqueness):** the constructed triangle instance
  (T = conv{(−1,0),(1,0),(0,1)}, f = 1 − y/2 − |x|) gives
  d = 1/2 with argmin polytope = the full SEGMENT
  {(0, β, 1/2) : |β| ≤ 1/2} — NON-UNIQUE, exactly as predicted;
  285 fresh triangle points confirm |f − g_β| ≤ 1/2 for
  β ∈ {−1/2, 0, 1/2}. The extremal structure there is confined to
  the collinear triple on y = 0 — the exact degeneracy the
  characterization predicts.
- **M8 (positive control):** a synthetic affine input returns
  d = 0 and recovers the function exactly — the LP solver behaves
  on the trivial case.
- **M9 (the τ-curve, frozen census conventions):** J1 order join
  reproduces; per-wall classes, per-merged-cell exact LPs:

  | wall | line | class | τ_w | zero/nonzero subsegs | d_τ (wall) | merged cells (refined vertices, d) |
  |---|---|---|---|---|---|---|
  | 0 | y = 10 | off-box | — | — | **0** | no in-box kink (line misses [−4,4]²; verified) |
  | 1 | y = 2 | CK-const | 1/4 | 3/1 | **3/28** | one cell, V=6, d=3/28 |
  | 2 | y = 3 | CK-const | 55/18 | 3/1 | **55/72** | one cell, V=6, d=55/72 |
  | 3 | (1,−5/3,10/3) | CK-const | 55/18 | 2/3 | **2387/3888** | three cells: V=5 d=385/912; V=6 d=74/183; V=6 d=2387/3888 |
  | 4 | x = 5/3 | CK-const | 11/6 | 2/1 | **6545/13092** | one cell, V=6, d=6545/13092 (the witness) |
  | 5 | (11/6,0,−79/18) | CK-const | 11/4 | 3/1 | **3/7** | one cell, V=5, d=3/7 |
  | 6 | (11/6,1/6,−85/18) | CK-const | 11/4 | 1/3 | **7/36** | three cells: V=5 d=1/9; V=5 d=553/3712; V=6 d=7/36 |

  Machine notes: every sampled gradient jump is CONSTANT within
  its subsegment (the theorem cross-check: the jump of two affine
  pieces is a constant vector) — M9d. 1,444 fresh points across
  ALL merged cells: |f − g_cell| ≤ d_cell everywhere, route_eval
  agrees — M9e. Net 2's census structure: ALL six on-box walls
  are CK-const (net 2 has NO DEAD and NO SHEAF wall — those
  classes live at cohort scale, e.g. the exp-042 strata); every
  on-box wall is PARTIAL-EXTENT (each has ≥ 1 zero-jump
  subsegment) — consistent with the record's part-(c) finding that
  the cohort contains no full-extent functional wall. The off-box
  wall 0 (line y = 10, outside [−4,4]²) is free at every τ on the
  data box: d_τ = 0 (its kink structure lives outside; it IS
  functional on the certified box, out of the frozen witness
  scope).
- **M10 (the zero-jump stratum — the τ = 0 endpoint):** net 2's
  14 zero-jump subsegments ALL verify J2–J4 clean (0 failures) —
  the glue is a certified no-op, d = 0 exactly at τ = 0. The
  canonical τ-curve therefore starts at (τ, d) = (0, 0): H020's
  part-(a) census (231/231 at cohort scale; 14/14 here) is the
  τ = 0 stratum of the minimax filtration, now by construction
  (on a zero-jump-merged piece f is affine and is its own unique
  argmin).

**The canonical step function (witness net, per-wall envelope):**
(0, 0) → (1/4, 3/28 ≈ 0.107) → (11/6, 6545/13092 ≈ 0.500) →
(55/18, 55/72 ≈ 0.764) → (11/4, 55/72). A genuine GRADED middle
tier: the smallest jump (1/4, wall 1) costs only 3/28; the phantom-
kink witness wall (11/6) costs 0.4999; the most expensive single
deletion (wall 2, jump 55/18) costs 55/72. Scope note (honest):
these are INDIVIDUAL wall deletions — the registered deliverable;
JOINT multi-wall deletion levels (e.g. all on-box walls at
τ = 11/4 → the whole-box minimax affine) are the same per-cell LP
machinery but were NOT run in this lane (the whole-box refined-
vertex LP has ~39 vertices; the exhaustive exact basis enumeration
leaves the seconds-scale budget). Flagged as the natural next
computation, not a claim.

## The well-posedness theorems (deliverable 1; proofs + machine legs)

**Theorem 1 (Existence).** For every continuous PWL f and every
full-dimensional coarsened cell C, the argmin set
argmin_{g ∈ Aff(C)} sup_C |f − g| is nonempty and compact.
*Proof.* Φ(g) = sup_C|f−g| is continuous on the 3-dimensional
space Aff(C). Fix any g₀ (e.g. an adjacent piece's affine term);
the sublevel set K = {g : Φ(g) ≤ Φ(g₀)} is closed by continuity
and bounded: for g ∈ K, sup_C |g| ≤ Φ(g₀) + sup_C|f|, and on a
full-dimensional cell the three affine coefficients are bounded
by a constant multiple of sup_C|g| (evaluation at C's ≥ 3 non-
collinear vertices is an injective linear map with bounded
inverse on its image). K is closed and bounded in finite
dimensions, hence compact, and Φ attains its minimum on K. ∎

**Lemma 2 (Refined-vertex reduction — the record's noted
mechanism, now proved).** For every affine g:
sup_{x∈C} |f(x) − g(x)| = max_{v ∈ V(C)} |f(v) − g(v)|.
*Proof.* h = f − g is continuous PWL on C, affine on each cell of
the refined complex (C cut by f's kink walls crossing C's
interior — for a coarsened cell these are exactly the deleted
walls crossing it). The sup of a continuous function on compact C
is attained; on the refined cell R containing an argmax, h is
affine, and an affine function on a polytope R attains its max at
a vertex of R. The vertices of the refined cells are exactly
V(C).* Machine legs: M2/M6/M9e (fresh grids never exceed the
vertex max; equality attained at vertices; two engines agree).
**This is the only new mechanics** (see Positioning).

**Theorem 3 (Value and argmin structure).** The minimax value
d_τ(C) is a single exact rational (a attained minimum). The
argmin set is EXACTLY the convex compact polytope
P_d = {g ∈ Aff(C) : |f(v) − g(v)| ≤ d for all v ∈ V(C)}
— by Lemma 2 every member of P_d is a minimizer and conversely —
and P_d is computable exactly by vertex enumeration in
coefficient space (the machine's argmin_polytope; M3c, M7a).

**Theorem 4 (Quasi-uniqueness — the exact characterization).**
(i) If g₀ ≠ g₁ are minimizers and m = (g₀+g₁)/2, then
h = g₁ − g₀ is a nonzero affine function vanishing at EVERY
extremal vertex of m, E(m) = {v ∈ V(C) : |f(v) − m(v)| = d}.
*Proof.* At v ∈ E(m), (f−m)(v) = ((f−g₀)(v) + (f−g₁)(v))/2 = ±d
with both summands in [−d, d], forcing both to equal ±d with the
same sign; hence (f−g₀)(v) = (f−g₁)(v), i.e. h(v) = 0. ∎
(ii) If SOME minimizer has three non-collinear extremal vertices,
the argmin is unique (an affine function vanishing at three
non-collinear points is zero). — Fired on the witness (M5b).
(iii) Conversely, non-uniqueness is REAL in general: Aff(C) is
not a Haar (Chebyshev) subspace of C(C) in two variables (a
nonzero affine function vanishes on an entire line), so by the
classical characterization of Chebyshev systems uniqueness for
all f FAILS; the exact degenerate stratum is exhibited by the
M7 instance, whose extremal structure is confined to the
collinear triple on y = 0 with free direction h = y — a full
segment {(0, β, 1/2) : |β| ≤ ½} of argmins at value d = 1/2.
(iv) **What is canonical vs conventional:** the VALUE d_τ is
canonical and unique ALWAYS; the argmin is canonical (unique) on
the witness and generically (three non-collinear extremals); on
the characterized degenerate stratum (collinearly-confined
extremal structure) the argmin is a positive-dimensional polytope
and a representative choice there is CONVENTIONAL — no convention
is needed anywhere in this lane's witness computations.

**Corollary (the D-i/D-ii obstruction, resolved by
construction).** On the partial-extent deletion cases that broke
both registered naive definitions, the minimax coarsening is
well-posed: existence (Thm 1), a unique canonical value (Thm 3),
and on the frozen witness a unique argmin (Thm 4(ii), machine
singleton M3c). The 9.4× naive spread [385/348, 187/18] is an
artifact of the two registered definitions; the canonical
coarsening sits at 6545/13092 ≈ 0.4999 — below the better naive
endpoint by 2.213×. The Kahlert–Chua Eq.-(15) closed-path
obstruction (λ102 V3) blocks "delete one wall, freeze the rest"
CONSTRUCTIONS of the coarsening; it does not block the
best-approximation DEFINITION, which never asks for a
freeze-others edit in the first place — exactly as the H020 §29
layer anticipated ("the classical best-approximation strategy …
RESOLVES the question by construction").

## Positioning (deliverable 4; binding credit)

**The Lyche–Mørken credit line (verbatim; provenance: λ102's
[VERIFIED-TEXT-RENDER via the MaRDI render of the primary PDF —
see audits/lambda102-h018-h020-novelty-reaudit/report.md, V4
section, quoted there first):** Lyche–Mørken 1987, "Knot removal
for parametric B-spline curves and surfaces" (CAGD 4:217–230):

> "When a spline series is used to represent a function, the
> nonlinear parameters are the knots of the spline. Hence, for
> data reduction or efficiency in transmitting information, it is
> sometimes necessary to remove some of the knots, PROVIDED THAT
> THE RESULTING SPLINE FUNCTION IS STILL WITHIN A CERTAIN GIVEN
> TOLERANCE. This paper studies the knot removal problem for
> parametric spline curves and tensor-product surfaces. The
> approximation method is based on BEST APPROXIMATION in the ℓp
> norm."

**Positioning of this derivation (binding, per the H020 §29
forward obligation, l.354–358):** the minimax affine coarsening
derived and machine-verified here IS Lyche–Mørken 1987's
best-approximation strategy (knot removal within a certified
tolerance; best approximation in the ℓ∞ norm from the coarser
spline space) specialized to the arrangement setting: the
"spline" is the continuous PWL function on its canonical wall
arrangement; the "knots" are the wall subsegments carrying kinks;
the "coarser spline space" is S(A_τ) — on each coarsened cell the
affine functions; the certified tolerance is the exact rational
d_τ; and the zero-error removal special case (the classical
necessary-and-sufficient removability tier: Tiller 1992,
Eck–Hadenfeld 1995) is H020's zero-jump stratum, now the τ = 0
endpoint of the same filtration (M10). **The ONLY new mechanics
are the per-cell refined-vertex exact LP** (Lemma 2: in the
arrangement setting the sup-distance between a PWL f and the
affine functions on a merged cell is attained at the refined
vertices — C cut by its deleted walls — turning the classical
best-approximation step into a small exact rational LP,
exhaustively basis-enumerated in Fractions, with the argmin
polytope and the dual/alternation certificate computed exactly).
No claim is made on the classical strategy itself; the
arrangement-side instances (the witness values, the τ-curve, the
quasi-uniqueness stratum) are this lane's data.

## Verdict: **BAR-DERIVE fires, with the MANDATORY BAR-PARTIAL quasi-uniqueness rider** (PROVISIONAL per §28 two-hands; orchestrator adjudicates)

Per the pre-committed adjudication rule (frozen at f0b115d):

- **The witness decides BAR-DERIVE vs BAR-OBSTRUCT:** the minimax
  affine coarsening is WELL-POSED on the frozen obstruction
  witness — existence (Thm 1), the refined-vertex reduction
  (Lemma 2), a unique canonical value **d_τ(C) = 6545/13092**, and
  a UNIQUE machine-certified argmin
  **g\* = (385/2182)x − (55/18)y + 122705/13092** with the exact
  dual certificate, fresh-point reproduction (1,675 points, two
  engines), and the full per-wall τ-curve with the zero-jump
  τ = 0 endpoint. **BAR-DERIVE fires. BAR-OBSTRUCT does NOT
  fire** — the obstruction that killed D-i/D-ii is an artifact of
  the two registered naive definitions, not an impossibility of
  canonical coarsening; the middle tier is exact, canonical, and
  graded on the witness.
- **The general theory layer forces the BAR-PARTIAL rider
  (pre-committed as mandatory if non-uniqueness is real on any
  legitimate coarsening instance):** Aff(C) is not Haar in 2D, and
  the constructed instance (M7) exhibits the exact non-uniqueness
  — a full segment of argmins at the canonical value —
  characterized precisely: the argmin is unique iff the extremal
  structure pins three non-collinear refined vertices; the
  non-uniqueness directions are exactly the affine functions
  vanishing on the collinearly-confined extremal set. What is
  canonical: the VALUE always, the argmin on the witness and
  generically; what is conventional: the argmin representative on
  the characterized degenerate stratum (not needed anywhere in
  this lane's computations).

Honesty ledger for this lane: one silent-exit process failure
(recorded at the top, restarted per mandate); one hand-layer
mathematical slip (the dual-certificate weights — sign slip +
arithmetic slip — REFUSED by the machine, corrected
machine-solved, recorded inline and here); two script bugs caught
by the bars themselves (an LP tracker index; an off-box range
computation that sampled outside the box — both fixed, both
visible in the run history); scope limits recorded (joint
multi-wall deletion levels not run — the per-wall curve is the
registered deliverable; whole-box endpoint flagged as the natural
next computation). The H020 record is untouched; all layers
here are PROVISIONAL (§28) pending orchestrator adjudication.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — BAR-DERIVE fires with the mandatory BAR-PARTIAL quasi-uniqueness rider

First-hand re-verification performed before acceptance:

1. **Independent hand re-derivation of the witness solution.** I
   re-derived the 1D alternation reduction independently (match
   b = −55/18; e(x) = H(x) − a·x − γ on x ∈ [−4, 395/174]; the
   three-point alternation e(−4) = +d, e(5/3) = −d,
   e(395/174) = +d gives a = 6d/17, γ = 7d/17, and
   385/348·(493/1091) = d): **d_τ(C) = 6545/13092 CONFIRMED by my
   own exact arithmetic** (385 = 5·7·11; 348 = 4·3·29; the
   cancellation is exact), as are a = 385/2182, γ = 2695/13092,
   c = 55/6 + 2695/13092 = 122705/13092, and the improvement
   factors 1091/493 and 2182/105.
2. **Full machine re-run (orchestrator's own process):** ALL BARS
   PASS (M1–M10) with every value byte-matching the report —
   d_τ = 6545/13092; the argmin (385/2182, −55/18, 122705/13092);
   the argmin polytope SINGLETON (uniqueness on the witness); the
   machine-solved dual weights (1, 0, 734/105, 17/5, 986/105) with
   the exact signed basis sum; the M7 sharpness instance (d = 1/2,
   the full argmin segment, the collinear-triple degeneracy); the
   complete per-wall τ-curve table (all values reproduced); the
   off-box wall-0 verification; the 14/14 zero-jump τ = 0 endpoint.
   I also verified the M7 instance by hand (d ≥ 1/2 forced by the
   collinear triple; every g_β attains it).
3. **Discipline audit:** the ordering is correct (bars frozen at
   f0b115d BEFORE any derivation; the hand-derivation layer c1814b0
   registered BEFORE the machine run); the hand sign-slip in the
   dual-certificate weights was REFUSED by the machine and stands
   corrected as a dated layer with the original left unedited —
   the two-hands discipline functioning exactly as designed; the
   provenance notes are in place (frozen probe code copied, never
   imported across boundaries; probe_l92.py never touched; the
   re-run left the working tree clean).
4. **Positioning verified:** the Lyche–Mørken 1987 credit line is
   verbatim λ102's VERIFIED-TEXT-RENDER (I verified that render at
   the λ102 adjudication); the only-new-mechanics statement
   (Lemma 2's per-cell refined-vertex exact LP) is correct and
   honestly scoped; the K-C Eq.-(15) corollary (the obstruction
   blocks freeze-others CONSTRUCTIONS, not the best-approximation
   DEFINITION) matches the H020 §29 layer's anticipation.

**Verdict: ACCEPT. The H020 registered future derivation obligation
is DISCHARGED:** the minimax affine coarsening is well-posed on the
partial-extent deletion cases that broke D-i/D-ii (existence Thm 1;
refined-vertex reduction Lemma 2; unique canonical value always,
Thm 3; unique argmin on the witness and generically, with the
non-uniqueness exactly characterized as the collinear-extremal
stratum, Thm 4 + M7); the certified middle tier is REAL, exact, and
graded on the witness (d_τ = 6545/13092 ≈ 0.4999, 2.213× below the
better naive endpoint); the zero-jump census (231/231 at cohort
scale) is the τ = 0 endpoint of the same filtration by
construction. The orchestrator writes the H020 record's dated
discharge layer. Scope note carried forward honestly: JOINT
multi-wall deletion levels (the whole-box minimax affine) were NOT
run and remain flagged as the natural next computation.
