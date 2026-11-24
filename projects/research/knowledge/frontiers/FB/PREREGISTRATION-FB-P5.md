# PREREGISTRATION FB-P5 — the Wall–Carrier Law, SECOND direction (w₁₁ rotation, 30-net cohort)

**Registered 2026-11-20 (window 7), BEFORE any registered run.**
Probe status (pre-prereg, first-hand, this window): nets k=1..3,
w₁₁ swept over [−4, 4] step 1/8 — **20/20 jumps explained** by the
extended taxonomy below, INCLUDING a genuinely NEW phenomenon
absent from the b₁ direction: a **WALL-ONLY KEY at w₁₁ = 0** (the
canonical key at the event differs from BOTH sides; the two sides
are equal).  Every confirmed wall sits at an exact predicted
rational value; mechs attach per the map below (machine-checked).
No post-hoc rescue.

## The claim under test (one-sided, same form as FB-P4)

For the 30 frozen cohort nets (exp-028 random_net(k); identity W1
BASE, W2/b₂/outw/b₁ random; here we SWEEP w₁₁ = W1[0][0], W1 row 1
and all else fixed; cohort w₁₂ = 0): **every jump of the canonical
pruned tropical type sits at a predicted carrier event, and every
jumping mech part attaches to a carrier event at that wall.**
Predicted events may be calm (shadowing) — not claimed otherwise.

## The predicted event set E(net) (exact rationals)

Notation: b10 = b₁[0], b1v = b₁[1], r_j2 = W2[j][1] (cohort w₁₂=0),
c_j = W2[j][0]·b10 + W2[j][1]·b1v + b2[j] (the (1,1)-masked bias,
constant in w), live rows J = {j : outw[j] ≠ 0}.

**E1 (small-box region exit).** |b10| = 2|w₁₁| + 2|w₁₂| → w₁₁ =
±b10/2.  The u₁-line leaves the small box; the dead-side parents'
small-box cells die.  (b10 > 0 → dead-positive → the (0,·) parents
die; b10 < 0 → the (1,·) die.)

**E2 (z-line geometry; all linear in w₁₁).**
- (1,1)-vertex: for j ∈ J, x ∈ {−2, 2}, y ∈ {−b1v, −2, 2}:
  w = −(r_j2·y + c_j)/(W2[j][0]·x) when the denominator ≠ 0.
  (Moving-u₁-line vertex conditions are w-independent: the
  w·(−b10/w) products cancel — verified in the probe derivation.)
- (1,0)-vertical: for j ∈ J with W2[j][0] ≠ 0: the vertical line
  x1*(w) = −(W2[j][0]·b10 + b2[j])/(W2[j][0]·w): events at
  x1* = ±2: w = ∓(W2[j][0]·b10 + b2[j])/(2·W2[j][0]).
- crossing-on-boundary: for live pairs j,k with
  det0 = W2[j][0]·r_k2 − r_j2·W2[k][0] ≠ 0: the crossing point
  p(w) = (num0/(det0·w), num1/det0) with num0 = −c_j·r_k2 + c_k·r_j2:
  p₂ is constant (no y-boundary events); p₁ = ±2 gives
  w = num0/(±2·det0); p₁ = −b10/w is w-independent.
- E2' parallelism/row-degeneration: det(w₁₁) = w₁₁·det0 = 0 and
  the (1,0)-row (W2[j][0]·w₁₁, 0) = 0: both at w₁₁ = 0 exactly.
  (Observed CALM in the probe: the at-0 small-box parts equal the
  sides; the crossing is outside the region there.)

**E3 (term/row coincidences).**  Subset-sum row combinations are
linear in w₁₁: two component equations in one unknown — enumerate
exactly (generically inconsistent; b₁-direction E3 never fired).

**E4 (certified-box blow-up; WALL-ONLY wall type).**  At w₁₁ = 0
the u₁-row is zero: u₁ ≡ b10.  For every w ≠ 0 the certified box
M(w) ≈ b10/|w| + 2 + M₂ outpaces the receding u₁-line, so the
dead-side parents are CERTIFIED-PRESENT for all w ≠ 0 and ABSENT
at w = 0 (machine-verified: M(+ε) = 12,058,626 for net k=1 vs
M(0) = 1799/36).  The key at w = 0 differs from BOTH sides — a
wall-only key.  Attachments: the dead-side parents' PRESENCE parts
+ big_glob (NOT small_glob — the small-box parts are continuous).
Special case b10 = 0: u₁ ≡ 0: no event.

## Wall types and the adjudication criteria (pre-committed)

- **Side-type wall** w: canon(w−ε) ≠ canon(w+ε), ε = 2⁻²⁰.
- **Wall-only wall** w: canon(w) ≠ canon(w−ε) AND canon(w) ≠
  canon(w+ε) (the sides may be equal or not).
- Scan: w₁₁ ∈ [−6, 6], step 1/16 (193 points; the grid MUST
  contain every predicted E4 value — 0 is a grid point; this
  requirement is part of the registration).
- **K1 (no unexplained walls).**  A jump interval (a, b) is
  RESOLVED iff for its confirmed walls w₁ < … < w_m (candidates =
  predicted events in [a, b]): canon(a) = canon(w₁−ε) unless a is
  itself a confirmed wall (then no left-segment constraint);
  canon(wᵢ+ε) = canon(wᵢ₊₁−ε) for consecutive interior walls;
  canon(w_m+ε) = canon(b) unless b is itself a confirmed wall.
  Any unresolved interval → **K1 FIRES**.
- **K2 (mech attachment).**  Attachments: E1 → dead-side parent
  CELLS parts + small_glob; E2(1,1)/E2cross/E2'(1,1-parts) →
  parent(1,1).cells + small_glob; E2(1,0) → parent(1,0).cells +
  small_glob; E3 → the parents carrying the coinciding terms +
  small_glob; E4 → dead-side parent PRESENCE parts + big_glob.
  Every mech part of every jump interval must be in the union of
  attachments of its confirmed walls, else **K2 FIRES**.
- Expected-honest-outcome note: a jump whose mech is purely
  surv/big with no predicted event would fire K1 — the taxonomy
  deliberately does NOT include a certified-box moving-M z-line
  class (E5); the probe saw no such jumps; if one fires, the law
  is scoped exactly there (recorded verbatim, no rescue).
- Verdict: 30/30 nets, all intervals resolved (K1), all mechs
  attached (K2) → the second-direction law holds at the registered
  scope.  Any firing → refuted/scoped by the failing net/interval.

## Cost (honest)

30 nets × (193 scan keys + ~2·|events in range| flip keys) ≈
30 × 240 ≈ 7,200 canonical-key computations, ~15–25 min CPU-only,
exact Fractions.  All outputs verbatim.

## Two-hands / provenance

Designer: this prereg + the pre-prereg probe (nets k=1..3,
20/20, recorded in the session transcript; the probe nets are
part of the cohort and are re-adjudicated under the pre-committed
criteria).  Executor: first-hand script importing frozen
exp-026/028 machinery unmodified + the class-10 cache guardrail.
Second hand: (λ71) — re-derive the E-taxonomy (including the
E4 blow-up argument and the w-independence cancellations), hunt
missing classes (especially any E5-type certified-box event),
re-run, and adversarially check the wall-only key semantics
(which also bears on λ70's exp-034 remit: at-wall keys are
side-type for vertex/presence walls but wall-only at E4 — the
"equals a side" fact is wall-TYPE-dependent, not universal).
