# M007 probe 53 scoping — THE GAP-(ii) FORMAL UNIT (the all-quiet ⟹ collapse forcing)
(a scoping note, not a registration; dated 2026-11-19, the unit-C window + 1)

## §0 What this unit is

The FIRST theory-first unit of the M007 queue: a HAND PROOF
chain closing gap (ii) (the all-quiet ⟹ collapse forcing) in
the REGISTERED FRAME, with the machine corroboration as the
designed probe 53. Gap (iv) (the k ≥ 2-node matrix
interplay) is scoped in §5 but NOT attempted — separable per
the probe-52 scoping note's residue §3.

## §1 The corrected frame semantics (a first-session catch)

The probe-52 engine's region is the BOX ∩ THE CAPS ONLY —
A and B are the MARGIN FORMS, not region constraints (the
first-hand re-derivation initially misread them as walls;
the engine run at MC0/MC1 corrected it). So:

  s(t) = max over P(t) of min(B_t, C_t)

with P(t) = the (x₂,x₃) shadow polygon (the box square ∩ the
caps' traces — all rows x₁-free, t-affine), C_t := A_t(2,·)
(the poke form: A evaluated at the box top x₁ = 2; in the
registered frame C_t = t·(x₃−1) = t·C¹ with C¹ the
poke-RATE affine form), B_t the second margin form (x₁-free,
t-affine).

**LEMMA 1 (the x₁-reduction; PROVED this session, elementary).**
Since B_t is x₁-free and A_t is increasing in x₁ (coefficient
1), the inner max over x₁ ∈ [−2,2] of min(A_t, B_t) equals
min(B_t, A_t(2,·)) — the balance-vs-top argument (the
balance point x₁* exists whenever B_t > 0 ∧ A_t(−2,·) < B_t;
otherwise the top binds; both give the same closed value).

**MACHINE CONFIRMATION (the throwaway spot-check, this
session):** the Lemma-1 closed form
max_{P(t)} min(B_t, t·C¹) reproduces the REGISTERED laws:
- MC0 (the A-death): the max at the below-crossing cap
  x₃ = 1/2+t: s = t(1/2+t−1) = t²−t/2 ✓ (the engine's exact
  values at t ∈ {1/8, 1/16} confirmed; the first quick check
  at t=1/4 was degenerate-equal and the t=1/8 check
  discriminated).
- MC1 (the up-product): the binding cap x₃ ≤ 1+t/2: the
  C-side max t·(t/2) = t²/2; the B-side slack: s = t²/2 ✓
  (t ∈ {1/8, 1/4} confirmed) — L52a.
- MC5 (the all-quiet): B_t = x₃−1−t coincident with the cap
  x₃ ≤ 1+t: s ≡ 0 exactly (the coincidence carries the
  quiet) ✓ L52f.
- MC3 (the motion-switch): the B-side max 1−5t crosses the
  C-side t² at t* = 1/5 ✓ L52c (hand, same mechanism).

So Lemma 1 + the per-side closed forms DERIVE the registered
(λ10)/(λ54) specimen laws from the 2-d reduction — the
machine corroboration target for probe 53: the reduction
reproduces EVERY registered MC0–MC5 law value.

## §2 THE CENTRAL CATCH — the naive gap-(ii) statement is FALSE

The (λ14) Part B sentence: "ALL vertices quiet forces the
affine identities at ≥ 3 non-collinear vertices, hence
(affine interpolation) A¹ ≡ 0 on the plane + the matched
retreats: the global collapse."

**COUNTEREXAMPLE (constructed, then MACHINE-VERIFIED this
session — the throwaway engine run).** The single extra row
2 − x₂ − x₃ ≥ 0 (P = the box square ∩ the cut: the
PENTAGON with vertices (−2,−2), (2,−2), (2,0), (0,2),
(−2,2)); the margin forms B = x₂−t, C¹ = x₃−1 (the
registered frame's A). THE VERTEX CENSUS: at x₁ = 2 the
vertex values are −17/8, −3/8, −1/8, −1/8, −17/8 at
t = 1/8 — EVERY vertex value is ≤ 0 (no vertex can fire;
the vertex-only census reports max = −t < 0, a DEATH
misprediction). THE TRUE MARGIN: s = t(1−t)/(1+t) > 0
(MACHINE-CONFIRMED exact at t ∈ {1/8, 1/16, 1/32}: 7/72,
15/272, 31/1056) — **a FIRST-ORDER FIRE the vertex census
misses entirely, with the SIGN WRONG**: the maximizer is
the BALANCE POINT (2t/(1+t), 2/(1+t)) ON THE CUT EDGE (a
VR-1 edge candidate, not a polygon vertex; the balance
arithmetic: x₂−t = t(x₃−1) on x₂+x₃ = 2).

**THE CORRECTION:** the all-quiet hypothesis must run over
the VR-1 CANDIDATE SET (the polygon vertices ∪ the
balance-on-edge points) — exactly the registered
instrument's candidate set (probe 52's attainer census:
every candidate projects to the shadow boundary, 30/30).
[An honest definitional note: under the strict "vertex
value = O(t²)" reading of "quiet", boundary vertices with
C¹ < 0 (value t·C¹ = O(t) negative, e.g. (2,0) here) are
"not quiet" though they cannot fire — the strict reading
makes the naive hypothesis unsatisfiable at innocent
down-side vertices; under the natural reading ("no
first-order POSITIVE fire at the vertex") the pentagon is
a clean counterexample: all vertices non-firing, s > 0.
Both readings recorded; the corrected theorem uses the
VALUE formulation, not the vertex formulation.]

The corrected statement:

  **GAP (ii) (corrected): if EVERY VR-1 CANDIDATE of P(t)
  is quiet (value ≤ O(t²)) for all small t > 0, then s(t) ≤
  O(t²) (the root cannot fire); if moreover ≥ 3 NON-COLLINEAR
  candidates carry the C-side identity (C¹ = 0 at their
  t = 0 positions with the B-side slack), then C¹ ≡ 0 on
  the plane (affine interpolation) and s ≡ 0 EXACTLY — the
  strong collapse; the fire passes to the child.**

The proof chain (to be written in the draft):
- **Lemma 2 (the VR-1 reduction; the gap-(i) special case).**
  The max of min(B_t, C_t) over the polygon P(t) is attained
  at a vertex of P(t) or at a balance point (B_t = C_t) in
  the relative interior of an edge. [Elementary: min of two
  affine functions is concave; its max over a convex polygon
  is attained on the concave kink locus (the balance line)
  or at the polygon's boundary extremes; along the balance
  segment the value is affine in the position, so the max is
  at the segment's endpoints = edge points.]
- **Lemma 3 (the fire criterion).** s(t) > 0 for small t > 0
  ⟺ {x ∈ P⁰ : B_0(x) > 0 ∧ C¹(x) > 0} ≠ ∅ (up to the
  moving-polygon O(t) corrections); the first-order rate is
  the max over that region of min(B_0, C¹) — attained at a
  VR-1 candidate of the limit structure. The counterexample
  shows the region can be nonempty with all P-vertices
  outside it — hence the candidate set, not the vertex set.
- **Lemma 4 (the quiet trichotomy).** All-candidates-quiet
  splits into: (a) THE C-FORCING REGIME: the quiet candidates
  with the C-side binding have C¹ = 0 at their t = 0
  positions; ≥ 3 non-collinear such ⟹ C¹ ≡ 0 on the plane
  ⟹ C_t ≡ 0 ⟹ s(t) = max min(B_t, 0) = 0 EXACTLY (the
  strong collapse — the global quiet; the child fires per
  the registered (λ9b) facet-slack/vacuity mechanism — cited,
  not re-proved); (b) THE B-COINCIDENCE REGIME (MC5): the
  quiet carried by B ≡ 0 on the film — the film-collapse
  census (the (λ54) t = 0 finding) — the forcing hypothesis
  FAILS (the candidates degenerate/collinear) and the
  collapse is carried by the coincidence instead; (c) the
  degenerate-film regime (the probe-51 dim ≤ 1 strata).
- **Lemma 5 (the adversarial control law).** The ≥ 3
  NON-COLLINEAR hypothesis is load-bearing: 2 collinear
  C-identities do NOT force C¹ ≡ 0 (the null line is
  underdetermined); the designed control specimen must show
  a 2-quiet configuration with C¹ ≢ 0 and a working fire
  elsewhere on the film.

## §3 The probe-53 machine design (the corroboration)

Families (the registered frame: A = −t−2+x₁+t·x₃; B per
family; the rows per family; exact Fractions; the probe-52
engine pattern read-only):
- **P53-1 THE C-FORCING COLLAPSE SPECIMEN**: the t-linear
  degenerate poke A = x₁−2 (C_t ≡ 0 — the forcing
  hypothesis's conclusion REALIZED: per the theorem the
  hypothesis is self-collapsing under t-linear data) with a
  genuine 2-d film polygon (≥ 3 non-collinear candidates);
  the machine checks: the candidate values ≡ 0, the
  identities at all candidates, the non-collinearity, s ≡ 0
  at a t-grid. The CHILD-FIRING part is CITED from the
  registered (λ9b)/(λ14) F3c evidence, not re-machine-verified.
- **P53-2 THE ADVERSARIAL CONTROL (the §2 counterexample
  REALIZED, machine-verified pre-scoping)**: the single row
  2−x₂−x₃ ≥ 0 (the pentagon); B = x₂−t. The machine checks:
  the vertex census max = −t < 0 (every vertex non-firing),
  the true s = t(1−t)/(1+t) > 0 (the exact closed form, the
  balance point (2t/(1+t), 2/(1+t)) on the cut edge), the
  SIGN-MISPREDICTION face (the vertex-only census wrong in
  sign) — THE NAIVE STATEMENT'S FALSIFIER, registered as a
  positive law.
- **P53-3 THE 2-COLLINEAR CONTROL**: a film with exactly 2
  collinear C-identities and C¹ ≢ 0: the fire survives (the
  interpolation hypothesis load-bearing).
- **P53-4 THE MC5 RE-READ**: the B-coincidence regime: the
  candidates degenerate; the quiet carried by the
  coincidence (the regime-(b) evidence; cite (λ54), add the
  candidate-degeneracy census).
- **P53-5 THE REDUCTION TABLE**: Lemma 1's closed form vs
  the engine at ALL registered MC0–MC5 t-grid cells (the
  reduction reproduces every registered law value — the
  cross-validation face).

## §4 The count contract (draft-level; frozen at the draft)

Per family: the candidate census (the quiet/fire
classification per candidate), the s-table vs the closed
form, the identity positions (C¹-nulls), the non-collinearity
checks, the collapse/child faces. Bounded ~60–90; the static
count audit at the smoke (the (p52-0) discipline).

## §5 Gap (iv) — scoped, NOT attempted

The k ≥ 2-node matrix obstruction (I1's failure: restricted
gradients move; the dim ↔ margin-sign trichotomy fails at
k = 2 — "dim 2 ∧ t = 0 possible"). The separability holds:
gap (ii) lives at the ROOT level (the 2-d film geometry);
gap (iv) lives at the NODE-CLASS level. The probe-53 unit
does NOT touch it; the natural next unit: the k = 2 witness
specimen (a designed k = 2 node with dim 2 ∧ t = 0) + the
firing-lemma attempt. Recorded honestly as the queue's next
formal target.

## §6 Honest limits

- Theorem scope: the REGISTERED FRAME only (the rows x₁-free;
  A with x₁-coefficient 1 and t-linear data; the box top at
  the wall). The transversal x₁-coupling rows (the E4 caveat)
  are OUT of scope; the general (β) exclusion still needs
  gaps (i)/(iii) beyond the frame special case.
- Lemma 1/2 are elementary and proved; Lemmas 3–5 need the
  careful moving-polygon expansions (the draft's core work).
- The child-firing part of the collapse is CITED from the
  registered (λ9b) evidence, not re-proved.
- The counterexample of §2 makes the unit's headline: THE
  CORRECTED STATEMENT, with the naive one preserved verbatim
  in the (λ14) Part B text and a dated correction note
  appended there (no frozen text edited).

— scoped 2026-11-19 (the derivation session: the engine
semantics re-derived and machine-confirmed at MC0/MC1/MC5;
the §2 counterexample constructed, then CORRECTED (the
first version's triangle lay outside the box wall — the
realized quadrilateral fired at a vertex), then
machine-verified in the pentagon form with the exact closed
form s = t(1−t)/(1+t) and the SIGN-MISPREDICTION catch; the
lemma chain drafted; the probe-53 families designed; the
draft + second hand + registration the next window's work).
