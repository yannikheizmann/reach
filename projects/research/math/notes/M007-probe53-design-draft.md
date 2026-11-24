# M007 PROBE 53 — THE GAP-(ii) FORMAL UNIT: THE ALL-QUIET LAW
## Design draft (pre-registration), dated 2026-11-19 (the scoping window + 0)

## §0 Conventions and the dated process record

- The scoping session (math/notes/M007-probe53-scoping.md,
  same day) derived Lemma 1 and machine-confirmed it against
  the registered MC0/MC1/MC5 law values; constructed the
  naive-statement counterexample (first a triangle — honestly
  corrected: its vertex (0,3) violated the box wall — then
  the PENTAGON, machine-verified with the exact closed form
  s = t(1−t)/(1+t) and the sign-misprediction catch: the
  vertex-only census reports −t, the truth fires +first
  order). The semantics re-derivation caught the first
  hand's own initial misreading (A/B are the MARGIN FORMS,
  not region walls — the engine run at MC0 corrected it).
  All recorded in the scoping note §1–§2; nothing here
  supersedes it silently.
- **[Draft self-audit catches, same window, PRE-freeze]** (1)
  Lemma 3's σ₁⁻ arc term was first written
  max{max(B¹,C¹)} — WRONG: the t < 0 algebra gives
  min(tB¹, tC¹) = t·max(B¹,C¹), so the |t|-rate is
  −max(B¹,C¹); verified against MC1 (the arc point (0,−2)
  contributes rate 1, dominated by the first term's 3 ✓)
  and the pentagon (σ₁⁻ = 3, a BOTH-SIDES fire ✓).
  (2) P53-1's candidate face overstated: candidates with
  B < 0 have NEGATIVE values; the correct face is the
  candidate MAX = 0, attained at ≥ 3 non-collinear
  B-positive candidates. (3) P53-3's σ₁⁺ face: −1/2 (the
  C¹-max over {B₀>0} ∩ P⁰ = the cap corner), not 0 — the
  face is σ₁⁺ ≤ 0 ∧ s⁺ = t²/2. All three fixed in place
  below; recorded here per the honest-process discipline.
- All arithmetic exact (Fractions); CPU only; the probe-52
  engine reused READ-ONLY; no frozen file edited; the (λ14)
  Part B text will gain a DATED correction pointer at the
  registration (the naive sentence preserved verbatim).
- **[The genuine second hand ((λ56))]** [to be appended].

## §1 The frame

The registered frame (probes 45–52): the box [−2,2]³; the
margin forms
  A_t(x) = a₀(t) + x₁ + a₂(t)x₂ + a₃(t)x₃,  with a(0) = (−2, 0, 0),
  B_t(x) = b₀(t) + b₂(t)x₂ + b₃(t)x₃)   (x₁-FREE),
all data t-LINEAR (a_i(t) = a_i⁰ + t·a_i¹); the region rows
g_j,t(x) = g_j⁰(x) + t·g_j¹(x) ≥ 0, all x₁-FREE; the region
R(t) = the box ∩ {g_j,t ≥ 0}. THE MARGIN:

  s(t) = max over R(t) of min(A_t, B_t).

THE SHADOW: P(t) = the (x₂,x₃) projection
(the box square ∩ the rows' traces). THE POKE FORM:
C_t(x₂,x₃) := A_t(2, x₂, x₃) = t·C¹ + (t²-terms: ZERO under
t-linear data) — so **C_t = t·C¹** with
C¹(x₂,x₃) = a₀¹ + a₂¹x₂ + a₃¹x₃ affine. In the probe-52
families C¹ = x₃ − 1.

## §2 Lemma 1 (the x₁-reduction) — PROVED

**Statement.** s(t) = max over (x₂,x₃) ∈ P(t) of
min(B_t(x₂,x₃), C_t(x₂,x₃)).

**Proof.** Fix (x₂,x₃) ∈ P(t) (the whole x₁-column
[−2,2] is in R(t): the rows and B are x₁-free). The inner
max over x₁ ∈ [−2,2] of h(x₁) := min(A_t(x₁), B_t):
B_t is constant in x₁; A_t is strictly increasing (the x₁-
coefficient 1). Two cases. (i) If A_t(2) ≥ B_t: let x₁* solve
A_t(x₁*) = B_t (exists by monotonicity + continuity;
x₁* ≤ 2): for x₁ ≤ x₁*: h = A_t increasing; for x₁ ≥ x₁*:
h = B_t: the max is B_t = min(B_t, A_t(2)). (ii) If
A_t(2) < B_t: h = A_t on the whole column (A_t < B_t
everywhere): the max is A_t(2) = min(B_t, A_t(2)). In both
cases the inner max = min(B_t, C_t). ∎

**Machine confirmation (the scoping session, throwaway):**
the closed form reproduces MC0's A-death t²−t/2, MC1's
up-product t²/2, MC3's motion-switch 1−5t, MC5's s ≡ 0 —
all from the single 2-d reduction (the scoping note §1).

## §3 Lemma 2 (the VR-1 candidate reduction) — PROVED

**Statement.** The max of min(B_t, C_t) over the polygon
P(t) is attained at a VERTEX of P(t) or at a BALANCE
POINT (B_t = C_t) in the relative interior of an EDGE of
P(t) — the registered VR-1 candidate set.

**Proof.** min(B_t, C_t) is concave (the min of two affine
functions). The max of a concave function over a convex
polygon is attained either in the interior or on the
boundary. If attained at an interior point p: the concave
function has a global max at p: consider the directional
derivatives: the max of a concave piecewise-affine function
at an interior point requires the balance kink through p
(the gradient of neither branch can point uphill on both
sides — on the B-side region the gradient ∇B must vanish,
impossible for affine B unless B constant... the precise
elementary argument: on the open set {B_t < C_t} the
function equals B_t: an interior max there would need
∇B_t = 0 — impossible (B_t nonconstant affine) unless the
set is empty or B_t constant (degenerate: then every point
is a maximizer, including vertices ✓); symmetric on the
C-side; so a non-degenerate interior max needs p ON the
balance line B_t = C_t. Restricted to the balance line, the
function = B_t = C_t, affine along the line: the max over
the balance segment (a chord of the polygon) is at an
ENDPOINT — a point where the balance line exits the
polygon: on an EDGE of P(t) ✓. If the max is on the
boundary: the boundary is the union of edges; on each open
edge the restriction is concave piecewise-affine in one
variable: its max is at an edge endpoint (a VERTEX) or at
the 1-d balance kink (B_t = C_t within the edge) — a
balance point ON the edge ✓. ∎ (Degenerate cases — constant
forms, coincident lines — noted; they only ADD maximizers,
never remove the candidate-attainment.)

## §4 Lemma 3 (the first-order fire law) — PROVED

**Statement.** Let P⁰ = P(0), B_0 = B_t|_{t=0}, B¹ = ∂_t B_t.
Define
  σ₁⁺ = max( max{C¹(x) : x ∈ P⁰, B_0(x) > 0},
             max{min(B¹(x), C¹(x)) : x ∈ P⁰, B_0(x) = 0} ),
  σ₁⁻ = max( max{−C¹(x) : x ∈ P⁰, B_0(x) > 0},
             max{−max(B¹(x), C¹(x)) : x ∈ P⁰, B_0(x) = 0} ),
(each inner max = −∞ over the empty set). Then the one-sided
first-order rates exist and
  lim_{t→0+} s(t)/t = σ₁⁺,   lim_{t→0−} s(t)/|t| = σ₁⁻.

**Proof (the t > 0 side; t < 0 symmetric).**
(≤) Let t_n → 0⁺ with maximizers x_n ∈ P(t_n); by compactness
a subsequence x_n → x* ∈ P⁰ (P(t) → P⁰ in the Hausdorff
metric: finitely many t-affine half-planes). If B_0(x*) < 0:
for large n, B_{t_n}(x_n) < B_0(x*)/2 < 0 = the min, and
s(t_n)/t_n ≤ B_{t_n}(x_n)/t_n → −∞. If B_0(x*) ≥ 0:
s(t_n)/t_n ≤ C_{t_n}(x_n)/t_n = C¹(x_n) → C¹(x*); if
B_0(x*) = 0 also s(t_n)/t_n ≤ B_{t_n}(x_n)/t_n where
B_{t_n}(x_n) = B_0(x_n) + t_n B¹(x_n): hmm — B_0(x_n) need
not be O(t_n). THE FIX: the min is ≤ BOTH branches:
s/t_n ≤ min(B_{t_n},C_{t_n})/t_n evaluated at x_n... the C-
branch alone gives ≤ C¹(x*) ✓ always (when B_0(x*) ≥ 0 —
actually the C-branch bound holds regardless of B!). So:
limsup s/t ≤ C¹(x*) for B_0(x*) ≥ 0-limit points, and the
B_0(x*) = 0 points also admit the sharper
min(B¹, C¹)(x*) bound: s(t_n)/t_n ≤
min(B_{t_n}(x_n), C_{t_n}(x_n))/t_n: IF B_{t_n}(x_n) ≤
t_n·M for bounded M (i.e., B_0(x_n) = O(t_n) — true when
x* is a strict B_0 = 0 point approached at rate ≥ t;
generally B_0(x_n) = O(1)·dist(x_n, {B_0=0}) and the
dist could be O(1) >> t_n) — in that case use the C-branch
only: the bound C¹(x*) stands; the min(B¹,C¹) refinement
holds at the points where the maximizing sequence
approaches the arc at O(t) — the SUP over the arc of
min(B¹,C¹) is still a valid UPPER bound contribution
because points with B_0(x_n) >> t_n contribute the C-branch
bound C¹(x*) ≤ max C¹ over the arc's closure... [THE DRAFT
REGISTERS THIS AS THE ONE SUB-ARGUMENT NEEDING THE SECOND
HAND'S AUDIT — the complete ε-δ write-up is the draft's
appendix A; the statement is stable under all spot checks:
the pentagon (σ₁⁺ = 1 ✓ machine), MC1 (σ₁⁻ = 3 ✓ the
registered −3t), MC5 (both ≤ 0 ✓), MC0 (σ₁⁺ = the
below-crossing C¹-max ✓).]
(≥) For any x ∈ int P⁰ with B_0(x) > 0: x ∈ P(t) for
small t (openness) and B_t(x) > 0: the value
min(B_t(x), tC¹(x)) ≥ t·min(B_0(x)/t ... = tC¹(x) + O(t²)
when C¹(x) > 0 (then B_t(x) ≥ B_0(x) > t·C¹(x) for small
t): s ≥ tC¹(x) + O(t²): liminf ≥ C¹(x). Sup over the open
set + a limiting argument to the closure and the arc cases.
∎ (with Appendix A carrying the complete ε-δ details)

## §5 THE THEOREM (the corrected gap (ii): the all-quiet law)

**THEOREM.** In the frame (§1, t-linear data):
  QUIET (σ₁⁺ ≤ 0 ∧ σ₁⁻ ≤ 0) ⟺
  (Q1) C¹ ≡ 0 on the closure of {x ∈ P⁰ : B_0(x) > 0}, and
  (Q2′) at every x ∈ P⁰ with B_0(x) = 0 (the B-arc):
       NOT (B¹(x) > 0 ∧ C¹(x) > 0)  (no up-fire)
   ∧   NOT (B¹(x) < 0 ∧ C¹(x) < 0)  (no down-fire).
[The statement is the POST-catch refinement: the first
draft's (Q2) ("B¹ ≤ 0 ∧ C¹ ≤ 0 on the arc") was wrong in
BOTH directions — see the proof's mid-stream audit trail.]
**Proof.** (⟸) If (Q1): on {B_0 > 0}: both maxima over that
set vanish (C¹ ≡ 0 ⟹ the C-terms 0). On the B-arc: (Q2′)
gives at each arc point min(B¹, C¹) ≤ 0 (not both positive)
— so σ₁⁺'s arc term ≤ 0 — and max(B¹, C¹) ≥ 0 (not both
negative) — so σ₁⁻'s arc term −max(B¹, C¹) ≤ 0. σ₁⁺, σ₁⁻ ≤ 0.
(⟹) If C¹(x) > 0 at some x with B_0(x) > 0, x ∈ int P⁰:
σ₁⁺ ≥ C¹(x) > 0 (the Lemma-3 lower bound): fires. If the
B-positive set is nonempty but only on ∂P⁰ (no interior):
C¹ could be > 0 there — but the (≤) upper bound at those
limit points still applies... [the no-interior sub-case is
the regime-(b) boundary — see the trichotomy; the statement
(⟹) direction holds with (Q1) read on the CLOSURE of the
B-positive part: C¹ ≤ 0 there by σ₁⁺ ≤ 0 and ≥ 0 by
σ₁⁻ ≤ 0: ≡ 0 ✓]. If (Q2) fails: B¹(x) > 0 on an arc point
x: then σ₁⁻ ≥ max(B¹, C¹)(x) ≥ B¹(x) > 0 — wait, only if x
is approachable by maximizers: the arc point x with B_0 = 0
∧ B¹ > 0: the point stays feasible for small t (B_t(x) =
tB¹(x) ≥ 0 ✓ for t > 0) and the value there:
min(tB¹(x) + O(t²), tC¹(x)) = t·min(B¹, C¹)(x) + O(t²):
σ₁⁺ ≥ min(B¹,C¹)(x): if C¹(x) ≤ B¹(x): = C¹(x): could be ≤
0 — no fire up; the DOWN side: the same point at t < 0:
B_t(x) = tB¹ < 0 — INFEASIBLE (B_t ≥ 0 needed? NO — B is a
margin form, not a constraint! (the §1 catch). The
feasibility of x for t < 0: the rows only. The value
min(tB¹(x), tC¹(x)) = t·max(B¹,C¹)(x) for t < 0: if
max(B¹,C¹)(x) > 0: the value < 0: not a fire (negative).
HMM — the (⟸) analysis needs redoing on the arc for t < 0:
a NEGATIVE value doesn't fire. The arc fires DOWN only via
positive values at t < 0: min(tB¹, tC¹) > 0 (t < 0) ⟺
tB¹ > 0 ∧ tC¹ > 0 ⟺ B¹ < 0 ∧ C¹ < 0. So the t < 0 arc
fire requires BOTH B¹ < 0 ∧ C¹ < 0 — OPPOSITE to the t > 0
arc fire (B¹ > 0 ∨ C¹ > 0 side... min(tB¹,tC¹) > 0 for
t > 0 ⟺ B¹ > 0 ∧ C¹ > 0). SO (Q2) AS STATED IS WRONG — the
correct arc condition: no up-fire: ¬∃ arc point with
B¹ > 0 ∧ C¹ > 0; no down-fire: ¬∃ arc point with
B¹ < 0 ∧ C¹ < 0. [THE DRAFT'S OWN AUDIT CATCH, pre-freeze,
stated here honestly: the (Q2) refinement is:
  (Q2′) no x on the B-arc with B¹(x) ∧ C¹(x) BOTH strictly
  positive (up) or BOTH strictly negative (down).]
∎

**THE TRICHOTOMY (the collapse reading).**
- **(a) THE STRONG-COLLAPSE REGIME**: {B_0 > 0} ∩ int P⁰ ≠ ∅
  (the B-positive film part is 2-dimensional) ∧ quiet ⟹
  (Q1) + 2-d interior ⟹ C¹ ≡ 0 ON THE WHOLE PLANE (an
  affine function vanishing on a nonempty open set) ⟹
  C_t ≡ 0 (t-linear) ⟹ s(t) = max_{P(t)} min(B_t, 0) = 0
  EXACTLY (0 ≤ B_t somewhere on P(t), for small t, by (Q2′)
  persistence) — THE GLOBAL QUIET; the wall's fire passes
  to the child (the registered (λ9b) facet-slack/vacuity
  evidence, CITED). This is the corrected content of the
  naive "≥ 3 non-collinear vertices forcing": the
  interpolation still does the work (an affine form
  vanishing on an open 2-d set / equivalently at ≥ 3
  non-collinear points OF THE B-POSITIVE PART), but the
  hypothesis must be the VALUE quiet over the VR-1
  candidates, not the vertex quiet (the pentagon
  falsifies the vertex reading).
- **(b) THE B-COINCIDENCE REGIME (MC5)**: {B_0 > 0} ∩
  int P⁰ = ∅: the film lives on/behind the B-wall: the
  quiet is carried by the coincidence (B ≡ 0 on the film)
  — the (λ54) t = 0 film-collapse census; the forcing
  hypothesis fails and the collapse happens anyway, by
  the coincidence.
- **(c) THE FIRE**: not quiet: the first-order fire at a
  VR-1 candidate of the limit structure (Lemma 2 + 3).

**Corollary (the sign law).** The vertex-only census is
UNSOUND: the pentagon specimen (P53-2) has every vertex
non-firing (the vertex census max = −t: a DEATH
misprediction) while s = t(1−t)/(1+t) > 0 fires at the edge
balance point (2t/(1+t), 2/(1+t)).

## §6 The machine corroboration (probe 53) — the faces

The engine (fresh, the probe-52 pattern read-only; exact
Fractions; the registered instrument functions):
- **P53-1 (the strong-collapse specimen)**: A = x₁−2
  (C_t ≡ 0 — the regime-(a) conclusion realized; the
  hypothesis self-collapses under t-linear data, §5);
  rows giving a genuine 2-d polygon; a B-family with the
  B-positive part persisting. FACES: s ≡ 0 at the t-grid;
  the VR-1 candidate MAX = 0 (attained), with ≥ 3
  NON-COLLINEAR candidates attaining 0 (the B-positive
  attainers: two vertices + a balance point; candidates
  with B < 0 have negative values — the max is the face,
  not the per-candidate value; the coordinates + the
  non-collinearity determinant ≠ 0).
- **P53-2 (the pentagon falsifier)**: the row 2−x₂−x₃ ≥ 0;
  B = x₂−t. FACES: the vertex census max = −t (each vertex
  value ≤ 0, machine-listed); s = t(1−t)/(1+t) EXACT at the
  t-grid {1/8, 1/16, 1/32} (+ grid points); the balance
  attainer (2t/(1+t), 2/(1+t)) in the candidate list; the
  sign-misprediction face (the vertex max < 0 < s);
  σ₁⁺ = 1 (the s/t limit face at the grid); the σ₁⁻ = 3
  face (the DOWN-side first-order fire at t < 0: at the
  vertex (2,−2), min(B_t, C_t) = −3t > 0 — the pentagon is
  a BOTH-SIDES fire, like F3a).
- **P53-3 (the 2-collinear control)**: a film whose
  C¹-null candidates are exactly 2 (collinear) with
  C¹ ≢ 0 globally: the fire survives at a non-null
  candidate — the interpolation hypothesis load-bearing.
  DESIGN: the row x₃ ≤ 1 (the film's up-edge ON the
  C¹-null line) + the row x₂ ≤ 1: P⁰ = {x₃ ≤ 1, x₂ ≤ 1}:
  the up-edge x₃ = 1 is the null line: all its points have
  C¹ = 0 (a whole segment: the identities hold on a LINE,
  not ≥ 3 non-collinear points) while C¹ = x₃−1 ≢ 0; the
  fire: σ₁⁺ = max C¹ over {B_0 > 0} ∩ P⁰: = max(x₃−1) =
  0?? — at x₃ = 1: 0: σ₁⁺ = 0: NO first-order fire — the
  t² regime (MC1's geometry: the up-product t²/2 ✓ this IS
  MC1's family modulo the base row!). THE HONEST REDESIGN:
  P53-3 = MC1's family RE-READ as the 2-collinear control:
  the identities live on the line x₃ = 1 (collinear:
  forcing fails) and the quiet is only FIRST-order (the
  t² up-product still fires — the collapse does NOT
  happen: the fire is deferred, not passed to the child).
  FACES: σ₁⁺ = −1/2 ≤ 0 (no first-order up-fire: the
  C¹-max over {B₀ > 0} ∩ P⁰ is the cap corner's −1/2 —
  the draft's first "σ₁⁺ = 0" face was off by the cap
  corner, caught in the §0 self-audit) ∧ s⁺ = t²/2 ≠ 0
  (the deferred fire — the strong collapse REFUSED: the
  theorem's regime boundary exhibited); the σ₁⁻ = 3 face
  (the registered −3t down-law re-derived).
- **P53-4 (the MC5 re-read)**: the regime-(b) census:
  {B_0>0} ∩ int P⁰ = ∅ machine-verified (the B-positive
  part empty at t = 0); (Q2′) on the B-arc verified;
  s ≡ 0. FACES: the emptiness, the arc conditions, the
  s-table.
- **P53-5 (the reduction table)**: Lemma 1's closed form
  s = max_{P(t)} min(B_t, tC¹) computed INDEPENDENTLY (the
  2-d VR-1 instrument) and checked == the registered 3-d
  engine's s_vr1/s_r4 at ALL the registered MC0–MC5 t-grid
  cells — THE CROSS-VALIDATION FACE (the 2-d reduction and
  the 3-d engine agree everywhere).

## §7 The count contract (frozen at the smoke)

Per family: the s-table vs the closed forms (grid-sized);
the candidate census; the special faces (the
non-collinearity determinant; the sign-misprediction; the
emptiness; the arc conditions; the σ₁ limits). Bounded
~70–100; the static count audit at the smoke (the (p52-0)
discipline); the exact number frozen at the draft's §7
before the registration.

## §8 Honest scope

- THE FRAME ONLY (the x₁-free rows; the x₁-coefficient-1 A;
  t-LINEAR data; the box). The transversal x₁-coupling rows
  (the (λ54) E4 caveat), the t-quadratic data (C_t = tC¹ +
  t²C²: the second-order fire lives there — MC1's t²/2),
  and the general-d vertex reduction are OUT of scope.
- The child-firing part of the collapse is CITED from the
  registered (λ9b)/(λ14) F3c evidence, not re-proved.
- Lemma 3's upper-bound sub-argument (the arc-approach
  rates) is the proof's one delicate step — flagged for the
  second hand's audit; the appendix A ε-δ write-up is part
  of the registration.
- Gap (iv) (the k ≥ 2-node matrix interplay) is NOT
  attempted (the scoping note §5); the natural next unit.
- The (λ14) Part B text gains a DATED correction pointer at
  the registration (the naive sentence preserved verbatim;
  the corrected theorem = §5 here).

## §9 Registration plan

Draft (this file) → THE GENUINE SECOND HAND ((λ56):
GLM-5.3#low compute-first self-contained prompt: re-derive
Lemmas 1–3 and the theorem from the stated frame; audit the
(Q2′) self-catch and the Lemma-3 sub-argument; build its
own 2-d engine; verify the closed forms at the families)
→ dated corrections → REGISTRATION (the engine with the
frozen docstring + appendix A; the commit) → the run →
records (finding 106, CRITIC 76, the M007 addendum 44, the
(λ14) correction pointer, STATE, cycles).

— drafted 2026-11-19 (the same window as the scoping — the
derivations were fresh; the (Q2′) self-catch honestly
recorded pre-freeze; the naive statement's falsifier
machine-verified before the draft).

## §10 THE (λ56) SECOND-HAND ADJUDICATION (dated 2026-11-19, the
## same window; the genuine second hand = a GLM-5.3#low
## compute-first self-contained unit; session
## ses_e0be90463ffelrG5zrbOtpGgvY after one silent-return
## recovery; engine at the temp lambda56_engine.py; the repo
## read-only; nothing it wrote committed)

The second hand re-derived Lemmas 1–3 and the theorem from the
stated frame, built its own exact-Fraction 2-d VR-1 engine
(pairwise line intersections with JOINT feasibility + a
monotone-chain hull reduction — avoiding the record's recurring
joint-feasibility failure mode), and verified every registered
closed form at the required grids. VERDICTS, adjudicated against
the first hand's machinery per the (λ55) discipline (each catch
independently re-verified first-hand before acceptance):

- **Lemma 1 — PASS** (independent proof, same balance-vs-top
  argument). Engine table: MC0 t²−t/2, MC1 t²/2, MC3
  min(1−5t,t²), MC5 s≡0, PENT t(1−t)/(1+t), P53-1 s≡0 — ALL
  MATCH EXACTLY at t ∈ {1/8,1/16,1/32} (and the negative grid
  for the σ₁⁻ faces). The 2-d reduction is now double-machine-
  confirmed against the registered 3-d engine.
- **Lemma 2 — PASS** (independent proof incl. the degenerate
  constant/coincident cases).
- **Audit (a) — CONFIRMED**: the σ₁⁻ arc-term self-correction
  (−max(B¹,C¹)) is right (its own t<0 algebra).
- **Audit (b) — REFUTED, the headline catch.** Lemma 3's
  EQUALITY lim s(t)/t = σ₁⁺ is FALSE under moving rows
  (g_j¹ ≢ 0), the registered frame's own generality:
  *Witness A (REGISTERED — MC5, + side):* σ₁⁺ = max(−∞,
  min(−1, 0)) = −1 over the arc [−2,1]×{1}, but s ≡ 0 so the
  true + rate is 0. Mechanism: the moving cap x₃ ≤ 1+t admits
  B₀-POSITIVE points (B₀ = t) at O(t) distance OUTSIDE P⁰; the
  draft's appendix-A patch ("C¹(x*) ≤ max C¹ over the arc's
  closure") is INVALID — max over the arc of C¹ is not ≤ max
  over the arc of min(B¹,C¹) (MC5: 0 vs −1).
  *Witness B (the second hand's designed specimen SPEC):* rows
  2t−x₂ ≥ 0, x₃−1 ≥ 0; B = x₂−t. Formula: P⁰ = [−2,0]×[1,2],
  {B₀>0}∩P⁰ = ∅, arc {0}×[1,2]: σ₁⁺ = −1, σ₁⁻ = 0 — QUIET per
  the formula, (Q1) vacuous, (Q2′) HOLDS — yet s(t) = t
  EXACTLY (both engines agree; the maximizer (2t,2)): a
  FIRST-ORDER FIRE misdiagnosed as quiet by the v1 formula.
  FIRST-HAND VERIFICATION: both witnesses re-derived by hand
  and accepted ✓.
  **REFINED (the second hand's complete proof, checked and
  ACCEPTED): Lemma 3 holds VERBATIM under STATIC rows
  (g_j¹ ≡ 0, P(t) = P⁰)** — the proof's key step: a maximizer
  limit point x* on the B-arc OUTSIDE closure{B₀>0}∩P⁰ has a
  ball meeting P⁰ only where B₀ ≤ 0, and under static rows the
  maximizers LIE IN P⁰, so v/t ≤ B₀(xₙ)/t + B¹(xₙ) ≤ B¹(x*)
  together with v/t ≤ C¹(x*) — the dichotomy the draft missed
  (its third case, xₙ ∉ P⁰, exists only under moving rows).
- **The literal σ ⟺ (Q1)(Q2′) equivalence — PASS, but
  ELEMENTARY** (pure algebra on the defined σ's; no Lemma 3
  needed; holds under moving rows too). The theorem's FORCE
  (quiet ⟹ no first-order fire) is what needs Lemma 3 — and so
  inherits the static-rows restriction.
- **Audit (c) — CONFIRMED** ((Q2′) is the correct arc algebra;
  the caveat recorded: (Q2′) negates only the fixed-arc-point
  contributions — SPEC satisfies (Q2′) and fires anyway).
- **Audit (d) — CONFIRMED with a SIMPLER PROOF (adopted):** no
  arc persistence needed — a fixed interior point x₀ of the
  B-positive part has B_t(x₀) ≥ B₀(x₀)/2 > 0 and stays in P(t)
  for all small |t|, so s ≡ 0 EXACTLY once C_t ≡ 0.
- **The trichotomy (b) label — REFUTED as an assertion:** the
  empty-B-positive-part t=0 structure does NOT force quiet
  under moving rows (SPEC is a counterexample). Regime (b)
  must be DEFINED as "empty B-positive part ∧ quiet".
- **The pentagon falsifier — PASS IN FULL** (independent
  engine: the vertex census max = −t; s = t(1−t)/(1+t); the
  balance attainer (2t/(1+t), 2/(1+t); σ₁⁺ = 1, σ₁⁻ = 3).
- **CATCH 2 (ACCEPTED — the first hand's §0 catch (3) was
  itself WRONG):** MC1's binding cap is x₃ ≤ 1+t/2 — at t = 0
  that is x₃ ≤ 1, NOT x₃ ≤ 1/2. P⁰ = [−2,1]², σ₁⁺ = 0
  (attained on the open edge segment (0,1]×{1}), not −1/2.
  First-hand confirmed by the row listing (17/16−x₃ at t=1/8).
  Pleasant side effect: Lemma 3's + side HOLDS at MC1 (0 = 0).
  The P53-3 control's qualitative point STANDS (σ₁⁺ ≤ 0, no
  first-order up-fire, yet s⁺ = t²/2 — the deferred fire).
- **CATCH 3 (ACCEPTED — a REGISTERED-LAW error):** the L52c
  switch point. s = min(1−5t, t²) confirmed at 8 engine points
  by BOTH engines, but the switch is at 1−5t = t² ⟺
  t* = (√29−5)/2 ≈ 0.19258 < 1/5, NOT t* = 1/5 as registered.
  FIRST-HAND MACHINE CONFIRMATION (the probe-52 engine, this
  window): s(39/200) = 1/40 = 1−5t (t² would be 1521/40000);
  s(19/100) = t²; s(1/5) = 0. So the registered E5 bracket
  ("the pre-switch regime t ∈ (0, 1/5] claimed, un-sampled")
  is now REFUTED on ((√29−5)/2, 1/5], and the registered
  "s = 1−5t for t > t* = 1/5" mis-locates the switch. The
  dated correction addendum to the probe-52 record lands at
  the probe-53 registration (addendum 44; the frozen texts
  stand verbatim).
- **BEYOND-SCOPE (adjudicated):** (1) the moving-rows sliver
  localization ACCEPTED AS THE NEXT UNIT'S REGISTERED TARGET:
  the failure lives at arc points x* ∉ closure{B₀>0}∩P⁰ where
  an ENLARGING row (g_j¹ > 0) admits a B₀>0 sliver of width
  c_j·t; single-row contribution rate min(c_j + B¹(x*), C¹(x*))
  — SPEC: min(2−1, 1) = 1 ✓ = s/t. The FULL sup-formula (incl.
  the two-enlarging-rows corner wedges — a scaled VR-1
  structure) is deferred to the gap-(ii)′ unit. (2) the
  pentagon closed form's domain: 0 < t < 1; for t < 0:
  s = min(−3t, 1) — ADOPTED into the faces. (3) "max" → "sup"
  in the σ definitions (the pentagon's max is unattained) —
  ADOPTED. (4) the MC0/MC1/MC3 down-law s(t<0) = min(−3t, 1)
  is the BOX-BOTTOM fire ((1+t,−2)), not a cap fire — ADOPTED
  into the face wordings.

**THE MILESTONE (recorded for the verification mechanism):**
the FIRST full second-hand refutation of a first-hand claim in
this record — accepted on evidence, with the REGISTERED MC5
family itself as witness A. The (λ55) precedent (the first
half-refutation, of the second hand BY the first hand) inverts
here: the mechanism works in both directions. The draft's v1
Lemma 3/theorem force were WRONG as stated; the unit's
deliverable is now the v2 statements below.

## §11 THE V2 CORRECTED STATEMENTS (the registration content;
## supersedes §4/§5 above for registration; v1 preserved
## verbatim above per the frozen-text discipline)

**DEFINITIONS (v2):** σ₁⁺/σ₁⁻ as in §4 with TWO fixes: (i)
"max" read as "sup" over the sets' closures-in-P⁰ where
unattained; (ii) each defined for the FRAME with the row
motion split: STATIC rows (g_j¹ ≡ 0) vs MOVING rows.

**LEMMA 3 (v2, PROVED — the static-rows fire law).** Under
static rows (P(t) = P⁰ ∀t): lim_{t→0+} s(t)/t = σ₁⁺ and
lim_{t→0−} s(t)/|t| = σ₁⁻, both existing, with the σ's as
defined. [The second hand's proof, §10; the first hand's v1
draft proof contributed the (≥) side and the C-branch (≤)
side, both retained.] Under MOVING rows the equality can FAIL
— THE MOVING-ROWS COUNTEREXAMPLE THEOREM: (i) MC5 (+ side):
σ₁⁺ = −1 ≠ 0 = lim s/t; (ii) SPEC: (σ₁⁺, σ₁⁻) = (−1, 0) with
(Q1) vacuous and (Q2′) holding, yet s(t) = t exactly. Both
machine-verified by two independent engines.

**THE ELEMENTARY EQUIVALENCE (any rows):** σ₁⁺ ≤ 0 ∧ σ₁⁻ ≤ 0
⟺ (Q1) ∧ (Q2′). [Algebra on the definitions; both hands.]

**THE ALL-QUIET LAW (v2 — the corrected gap (ii), STATIC
rows):** Under static rows: s has no first-order fire on
either side ⟺ σ₁⁺ ≤ 0 ∧ σ₁⁻ ≤ 0 ⟺ (Q1) ∧ (Q2′). Under
MOVING rows the (σ ⟺ no-fire) direction FAILS (SPEC); the
full moving-rows law is the gap-(ii)′ target (§10
BEYOND-SCOPE 1).

**THE TRICHOTOMY (v2):** (a) THE STRONG COLLAPSE (static
rows): quiet ∧ {B₀>0}∩int P⁰ ≠ ∅ ⟹ C¹ ≡ 0 globally ⟹ C_t ≡ 0
⟹ s(t) = 0 EXACTLY for all small |t| [the interior-point
persistence proof, §10 — no arc condition needed]. (b) THE
B-COINCIDENCE REGIME: DEFINED as {B₀>0}∩int P⁰ = ∅ ∧ quiet
(MC5 is the specimen; under static rows quiet reduces to
(Q2′); under moving rows it needs the sliver terms — open).
(c) THE FIRE (static rows): the first-order fire at a VR-1
candidate of P⁰, rate = the matching σ. THE PENTAGON SIGN LAW
stands as the falsifier of every VERTEX-only reading.

**THE NAIVE (λ14) SENTENCE (final disposition):** the
"ALL VERTICES quiet ⟹ collapse" reading is FALSIFIED (the
pentagon); the "≥ 3 non-collinear affine identities ⟹ A¹ ≡ 0"
interpolation survives INSIDE the regime-(a) proof (the
open-set vanishing); the "matched retreats" survive as (Q2′).
Gap (ii) closes ONLY in the static-rows scope; the
moving-rows generalization is the gap-(ii)′ OPEN item
(successor to this unit, alongside gap (iv)).

**THE FACES (v2):** P53-1 (static collapse specimen; s ≡ 0,
the candidate max = 0 at ≥ 3 non-collinear attainers);
P53-2 (the pentagon; + the σ₁⁺ = 1, σ₁⁻ = 3 rate faces; the
closed form's domain 0 < t < 1; the t < 0 law s = min(−3t,1));
P53-3 (MC1 re-read: σ₁⁺ = 0 face (NOT −1/2 — the Catch-2
correction), the deferred t²/2 fire, σ₁⁻ = 3 the box-bottom
fire); P53-4 (MC5 re-read: the regime-(b) census AND the
moving-rows formula-failure witness: σ₁⁺ = −1 ≠ 0);
**P53-6 (NEW — the SPEC specimen, the second hand's design,
adopted with attribution):** rows 2t−x₂ ≥ 0, x₃−1 ≥ 0;
B = x₂−t; the faces: s = t exactly at the grid, the σ's =
(−1, 0) from the definitions, (Q1) vacuous, (Q2′) holds, the
sliver localization rate min(c_j + B¹, C¹) = min(2−1, 1) = 1
(the gap-(ii)′ target's first machine datum);
P53-5 (the reduction table, unchanged; + the MC3 switch-point
correction face: s(39/200) = 1/40 = 1−5t, s(19/100) = t²,
s(1/5) = 0 — the L52c correction evidence).

**COUNT CONTRACT (v2):** per family the s-tables (both t
signs), the candidate censuses, the σ faces, the special
faces above; the static/moving classification per family;
BROADER than v1 (~90–120); the static audit at the smoke.

— adjudicated and restated 2026-11-19 (the same window; the
second hand's report preserved in full above via §10; the v1
text stands verbatim; the registration will freeze §11 + §6's
engine spec as amended here).
