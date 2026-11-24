# M007 probe 44 — DESIGN DRAFT (the (λ43) unit — THEOREM F:
# the box max-min CENSUS lemma — the (iii) both-coupled
# case CLOSED; the naive crossing-line lemma FALSE but
# superseded by the exact ≤6-candidate law)

Status: DESIGN (passes 1–2 complete at draft-write, honestly
dated; the pass-2 Fraction-arithmetic assist cross-checked
ALL tables pre-draft — recorded in the pass log as at
(λ40); the LP engine untouched pre-registration; the
slice-reduction caveat (σB u-decreasing, 1+βt > 0) as
always). Date: 2026-11-19. Queue authority: addendum 33 —
the both-coupled (c₂∧d₂) case (OPEN with the counterexample
on record).

## 0. The question and the answer

Addendum 33 left the (iii) both-coupled case OPEN: the
naive crossing-line lemma (max_B min(f,g) = the
crossing-line max) is FALSE — the counterexample inside the
chart family (t = 1/4: (0,0,−4,−4,8,4,1): the true margin
4 at the corner (−2,2) vs the crossing max 3). THE
ANSWER, twice-handed: **THEOREM F (the census lemma)** —
an EXACT closed form for max over a box of the min of two
affine functions, as a max over ≤6 explicit candidates:
the 4 box corners (value min(f,g)) and the ≤2 endpoints of
the ridge {f = g} ∩ box (value f = g there). The naive
lemma is the ridge-dominance special case; the
counterexample is the corner-dominance case; the census is
the exact repair. The (iii) case is CLOSED: the
x₂-coupled general case is now COMPLETE (the (i)/(ii)
structured quiet-slice laws + the (iii) census).

## 1. THEOREM F (the box max-min census lemma)

**Statement.** Let f, g: ℝ² → ℝ affine, B = [−2,2]² (any
box). Then max_B min(f,g) = max V, where V = {min(f(c),
g(c)): c ∈ the 4 corners of B} ∪ {f(p): p ∈ {f = g} ∩ ∂B}
(the ridge's crossings with the box boundary; if the
ridge misses B, V = the corners alone; if f − g ≡ const,
V = the corners alone suffice — h = min(f,g) is then one
affine function on all of B).

**Proof, hand 1 (the epigraph-LP vertex census).** h =
min(f,g) = max{v: (w,x₂,v) ∈ B × ℝ, f ≥ v, g ≥ v} — an LP
in (w,x₂,v) with 6 halfspaces {w ≥ ±·2 bounds, x₂ bounds,
f − v ≥ 0, g − v ≥ 0}; feasible (v → −∞) and bounded
(v ≤ max_B f), so the optimum is attained at a vertex, and
every vertex has 3 active constraints. Census of the
vertex types: (i) two box sides + one σ-row: a corner c
with v = f(c) or g(c); feasibility forces v =
min(f(c),g(c)) (the other row must hold with ≥); if both
σ-rows are active, f(c) = g(c) = v — the same value.
(ii) one box side + both σ-rows: a ridge point on that
side, v = f(p) = g(p) ≥ 0-feasible by construction.
(iii) no box side: only 2 active constraints — not a
vertex. ∎ The optimum is therefore the max over V.

**Proof, hand 2 (the exchange/ridge argument).** Let p be
a maximizer. If f(p) < g(p): h = f on a neighborhood of p
(f − g has a strict sign, preserved locally); a local max
of h at p then locally maximizes the affine f — possible
only if f is constant in every feasible direction; pushing
along the box's faces, either p is a corner of B, or f is
constant along p's face and the same maximal value is
attained at that face's corners (or the ridge {f = g}
crosses the face — then a ridge point carries the value;
see below). Symmetric if g(p) < f(p). If f(p) = g(p): p
is on the ridge; h = f = g there, and f restricted to the
ridge line is affine, so the ridge's max over ridge ∩ B is
attained at the segment's endpoints — which lie on ∂B
(the ridge misses B entirely: no ridge candidates; the
ridge ∩ B is a point: it lies on ∂B or is a degenerate
touch — all covered). Degenerate configurations: f − g ≡
c > 0: h ≡ g on B (affine): corner max; c < 0: h ≡ f:
corners; f ≡ g: h affine: corners. Constant ridge values
(both endpoints equal): covered — the max is that value.
∎ Both hands agree on every configuration.

**The repair of the naive lemma.** The crossing-line lemma
holds exactly when the ridge-max ≥ every corner value
(ridge-dominance); the counterexample is corner-dominance.
The census is the exact two-term law: **margin = max(ridge
endpoint values, corner minima).**

## 2. The chart specialization (the (iii) closure)

With f = −(1+αt)w + c₂t·x₂ + ta, g = −kβt² + b′tw +
d₂t·x₂, the ridge is **A·w + B·x₂ = C** with A =
−(1+(α+b′)t), B = (c₂−d₂)t, C = −t(a+kβt) (so f − g =
A·w + B·x₂ − C). The four geometries:
- **Tilted** (A ≠ 0 ≠ B): the ridge crosses the box
  sides; ≤2 endpoint candidates.
- **Vertical** (B = 0 ⟺ c₂ = d₂): w* = C/A — the
  familiar balance abscissa; endpoints (w*, ±2).
- **Horizontal** (A = 0 ⟺ 1+(α+b′)t = 0): x₂* = C/B;
  endpoints (±2, x₂*).
- **None** (A = B = 0 ⟺ f − g ≡ constant): h is one
  affine function on B; the corners alone.
The corner candidates: (ε_w, ε_x) ∈ {±2}²: min(f_ε, g_ε).
The census is the MASTER law: the (i)/(ii) one-sided
balance points are exactly the dominant ridge endpoints
(X1: the tilted ridge exits at (1/8, −2) — the frozen
balance ✓; X6: at (−13/24, −2) — the frozen crossing ✓),
and the up-side far-corner laws are the corner-dominance
cases (X1@1/4: the corners (−2, ±2) both carry 9/16 = the
frozen up value ✓).

## 3. The specimens (twice-hand tables; grid (−1/2, −1/4,
1/4, 1/2); every ridge endpoint cross-checked f = g; every
table confirmed by the pass-2 assist)

The census REPRODUCES the frozen probe-43 margins: X1
(5/16, 3/32, 9/16, 5/4), X2 (1/16, 1/96, 9/16, 5/4), X3
(0, 0, 9/16, 5/4), X4 (1/3, 1/10, 9/16, 5/4), X5 (1/2,
1/8, 1/8, 1/2), X6 = X7 (13/16, 41/96, 17/16, 3/2), D18
(1/16, 1/96, 9/16, 5/4), D23 (0, 0, 9/16, 5/4) — the
census algorithm, run independently of the LP, returns
every machine-frozen value. The NEW both-coupled tables:
- **BC1** (−1,−1,1,−1, c₂=1, d₂=1, k=1) — the vertical
  ridge (c₂ = d₂): (17/16, 49/96, 17/16, 9/4):
  ridge-dominated down (49/96 at (−5/24, −2)), corner-
  dominated up (17/16 at (−2,2); 9/4 at t = 1/2 — the
  A=B=0 no-ridge case: f − g ≡ +1/4 ⟹ h ≡ g).
- **BC2** (−1,−1,1,−1, c₂=−1, d₂=1, k=1) — the tilted
  ridge with the sign-flipped c₂: (9/16, 11/32, 17/16,
  11/8): ridge-dominated at −1/2, −1/4, and 1/2 (the
  A=0 horizontal ridge x₂ = 1/4: 11/8 at (−2, 1/4));
  corner-dominated at 1/4 (17/16).
- **H0** (0,−1,1,−2, 1, 1, 1) — b′ = −2: vertical ridge:
  (7/8, 11/24, 25/16, 13/4): ridge down, corner up; at
  t = 1/2 the A=B=0 case (f − g ≡ +1/4 ⟹ h ≡ g: 13/4).
- **H1** (0,−1,1,−2, 1, −1, 1) — the sign-flipped d₂:
  (−1/8, 1/8, 25/16, 19/8): ridge at −1/2 (the CONSTANT
  ridge: both endpoints −1/8), −1/4 (1/8 at (−7/8, 2)),
  and 1/2 (the horizontal ridge x₂ = −1/4: 19/8); corner
  at 1/4 (25/16).
- **CEx** (0,0,−4,−4, 8, 4, 1) — the counterexample
  family: (8, 7/2, 4, 8): corner-dominated at 1/4 (4 —
  the frozen counterexample margin), ridge at −1/4 (7/2
  at (3/2, −2)), and the RIDGE-CORNER TOUCHES at ±1/2
  (the ridge exits exactly at the corner: (2,−2) resp.
  (−2,2), f = g = 8 there — corner and ridge tie).
The dominance census (which candidate wins) is recorded
per (family, t) for the geometry faces.

## 4. Honest scope

The census lemma is generic (any two affine functions on
a box); the CHART application inherits the standing
slice-reduction caveat (σB strictly u-decreasing:
1+βt > 0 — all specimens satisfy it; the CEx family has
β = 0). The lemma supersedes the naive crossing-line
lemma and completes the x₂-coupled general case: the
(i)/(ii) laws remain the structured statements inside the
quiet slice; the census is the exact law everywhere on
the grid domain (no tent-interior or far-corner regime
assumptions — the census is regime-free).

## 5. Passes (honest log)

PASS 1 (2026-11-19, this window): the lemma stated and
proved BOTH hands (the epigraph-LP vertex census; the
exchange/ridge argument with every degenerate
configuration); the chart specialization (A, B, C); the
specimen tables hand-derived with an f = g cross-check at
EVERY ridge endpoint and corner tables everywhere. THE
ENDPOINT-EVALUATION SLIP CLASS, three instances (X1's
ridge endpoint (−13/24, +2) first mis-evaluated as −2 —
the direct f−g check exposed it instantly, since f − g =
1 ≠ 0 at the wrong point; two similar endpoint slips in
the H1 tables; one g-sign slip in the X6@−1/4 corner
check) — ALL caught IMMEDIATELY by the f = g ridge
cross-checks and the frozen-value consistency checks,
re-derived correctly BEFORE anything was registered:
process hygiene, NOT design catches; the tally stays
TWENTY-TWO. The slip class motivated making the f = g
assert an INTERNAL INVARIANT of the census engine (a
violation crashes the probe — preserved verbatim per
protocol). PASS 2 (2026-11-19, same window): the
Fraction-arithmetic assist (the (λ40) precedent —
arithmetic confirmation AFTER hand derivation, BEFORE the
draft; the LP untouched). The assist's FIRST run had TWO
census-code bugs (the vertical-ridge branch missing
entirely; a premature break dropping the horizontal
ridge's endpoints) — caught INSTEDIATELY by the frozen
D18/D23 cross-checks and the hand tables (every B = 0 or
A = 0 family mismatched), fixed, and the corrected assist
confirmed EVERY table: the 9 frozen reproductions and the
5 new twice-hand tables, with all internal ridge asserts
passing. Assist-code bugs are process hygiene (the lemma
was never wrong; nothing was registered). No unsettled
items at draft.

## 6. Probe 44 (registration plan; static count pre-run)

File math/m007_sidefree_probe44.py; output
…-output.txt; TS grid; exact Fractions; the LP copied
verbatim from probe 43 (margin_LP_x); the NEW census
engine (the ≤6-candidate enumeration with the internal
f = g ridge assert). Parts and CHECK COUNT (recounted at
code-write):

- P44-0: s(0) = 0 for the new families (BC1, BC2, H0,
  H1) = 4
- P44-A: the master certification: X1–X7 + D18 + D23:
  census == LP == the frozen probe-43 tables (9 × 4) = 36
- P44-B: BC1, BC2: census == LP == the hand tables (2 ×
  4) = 8
- P44-C: H0, H1: census == LP == the hand tables (2 ×
  4) = 8
- P44-D: CEx: census == LP == the hand tables (t = 1/4
  == 4 the frozen counterexample margin) (4) = 4
- P44-E: the geometry/dominance faces (arithmetic on the
  census internals): the CEx corner-dominance (ridge-max
  3 < corner 4); BC1@−1/4 ridge-dominance (49/96 > 1/16);
  the A=B=0 no-ridge cases (BC1@1/2, H0@1/2: f − g ≡
  +1/4 ⟹ h ≡ g); the A=0 horizontal ridges (H1@1/2:
  19/8 > corner 3/2; BC2@1/2: 11/8); the constant ridge
  (H1@−1/2: both endpoints −1/8); the ridge-corner touches
  (CEx@±1/2); the tilted-ridge endpoints == the frozen
  balances (X1@−1/4: (1/8, −2) = 3/32; X6@−1/4: (−13/24,
  −2) = 41/96) = 10

TOTAL: 70 checks (60 exact 4-var LPs, C(9,4) = 126
vertex solves each).

PREDICTIONS (pre-registered, §3 verbatim). FAILURE
HANDLING: any FAIL → preserve verbatim
(-runN-FAILED/-runN-CRASH), diagnose, correct with a
dated (p44-k) note, re-run; never edit a prediction
silently.

Post-run note (added after the run): the registered
probe 44 ran 70/70 FIRST-RUN CLEAN (the static count 70
recomputed at code-write matched the draft: 4 + 56 + 10
from 11 check call sites; no crash files; 60 exact 4-var
LPs, C(9,4) = 126 vertex solves each; 70 PASS lines ==
70 checks, 0 FAILs). The predictions all stood: the
composite checks LP == census == table at all 14
families × 4 grid t — the census algorithm, run
independently of the LP vertex enumeration, reproduced
every frozen probe-43 margin (X1 (5/16, 3/32, 9/16,
5/4), X2 (1/16, 1/96, 9/16, 5/4), X3 (0, 0, 9/16, 5/4),
X4 (1/3, 1/10, 9/16, 5/4), X5 (1/2, 1/8, 1/8, 1/2),
X6 = X7 (13/16, 41/96, 17/16, 3/2), D18 (1/16, 1/96,
9/16, 5/4), D23 (0, 0, 9/16, 5/4)) AND the CEx@1/4 == 4
frozen counterexample margin; the new both-coupled
tables machine-frozen (BC1 (17/16, 49/96, 17/16, 9/4),
BC2 (9/16, 11/32, 17/16, 11/8), H0 (7/8, 11/24, 25/16,
13/4), H1 (−1/8, 1/8, 25/16, 19/8), CEx (8, 7/2, 4,
8)); the geometry faces verified (E1 the CEx
corner-dominance 4 > 3 — the naive lemma fails; E2 the
BC1 ridge-dominance 49/96 > 1/16; E3/E4 the A=B=0
no-ridge cases with f−g ≡ +1/4 ⟹ h ≡ g (9/4, 13/4);
E5/E6 the A=0 horizontal ridges x₂ = −1/4 (19/8 > 3/2)
and x₂ = 1/4 (11/8); E7 the constant ridge (both
endpoints −1/8); E8 the ridge-corner touches at ±1/2
(f = g = 8 at (2,−2) resp. (−2,2)); E9/E10 the
tilted-ridge dominant endpoints == the frozen balances
(1/8, −2) = 3/32 and (−13/24, −2) = 41/96). The
internal f = g ridge invariant held throughout (no
assert trips). The second hand
(ses_e0d9f4927ffexrLnnnrgiXt1gz) completed SILENTLY with
no text — the sixteenth launch failure, the fifth
consecutive completed-empty; the main-agent twice-hand
fallback was the second hand. Records: M007 addendum 34;
STATE finding 93; CRITIC-PROTOCOL unit 41; the cycles
bracket.
