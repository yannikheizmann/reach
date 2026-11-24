# PREREGISTRATION FB-P4 — the Wall–Carrier Law on GENERIC nets (the b₁ direction, 30-net pinned cohort)

**Registered 2026-11-19 (window 6), BEFORE any registered run.**
Probe status (pre-prereg, first-hand, this window): the law held
11/11 jumps on nets k=1..3 — every b₁-sweep type jump sits EXACTLY
at a predicted carrier-event value (bisection-free exact flip
tests).  The probe transcript is the session record; the registered
run below tests the full cohort with pre-committed kill criteria.
No post-hoc rescue.

## The claim under test (one-sided, interpretability form)

For a generic [2,2,2,1] net (identity W1; random W2, b₂, outw,
b₁ per the frozen exp-028 LCG cohort) moving ONLY b₁ = b₁[0]:
**every jump of the canonical pruned tropical type sits at a
predicted carrier event, and every jumping component is attached
to a carrier involved in an event at that value.**  (The converse
is NOT claimed: predicted events may be calm — shadowing is
expected, as in the ν-family.)

## The predicted event set E(net) (all values exact rationals, linear in b₁)

Let W = |w₁₁|·2 + |w₁₂|·2 (identity W1: W = 2); live rows
J = {j : outw[j] ≠ 0}.

**E1 (presence).**  b₁ = ±W: the u₁-line's box events; the
(0,·) resp (1,·) parents leave/enter the small box.  (The u₂-line
is fixed in b₁.)

**E2 (z-line geometry at the (1,·) parents).**
- (1,1)-lines: for j ∈ J, line a_j·x + (W2[j][0]·b₁ +
  W2[j][1]·b₁[1] + b₂[j]) = 0 with a_j = W2[j]:
  - line-through-vertex, for the 6 fixed-x candidate vertices
    (x, y) ∈ {−2, 2} × {−b₁[1], −2, 2} (the moving-u₁-line
    vertices give b₁-independent conditions: z_j restricted to
    the u₁-line is W2[j][1]·u₂ + b₂[j] — no events);
  - crossing-of-lines j,k on a region boundary: the crossing
    point is affine in b₁; boundaries x ∈ {−2, 2, −b₁},
    y ∈ {−b₁[1], −2, 2}: linear equations.
- (1,0)-lines (vertical): for j ∈ J with W2[j][0] ≠ 0:
  x₁ = −b₁ − b₂[j]/W2[j][0]: events at x₁ = ±2.
- The (0,·) parents' z-lines are b₁-fixed and their cut status
  vs the (0,·)-regions is b₁-independent (fixed x₂-extents):
  no E2 events there.

**E3 (term coincidences; the reader/kink analogs).**  For each
pair of cell-terms (P-terms: subsets of J⁺ = {j : outw[j] > 0}
with weights outw[j]; Q-terms: subsets of J⁻ with weights
−outw[j]; f-terms: subsets of J, weights outw[j]; ref-terms:
(P,Q) pairs) across all parents and sign-combos: if the
row-difference of the pair is identically (0, 0) (a structural
condition, b₁-independent), solve the bias-difference = 0
(linear in b₁; for ref-pairs both parts must vanish at the same
b₁).  Each solution is an event.

## Universe

The 30 frozen cohort nets (exp-028 random_net(k), k = 1..30;
pinned LCG, exact Fractions), b₁ swept over [−12, 12] at step
1/16 (385 grid points per net).

## Adjudication (kill criteria, pre-committed)

- Scan: canonical type at each grid point (frozen exp-026
  machinery via the cache-cleared direct call; the class-10
  guardrail).  Jump intervals = consecutive grid pairs with
  different canonical keys.
- **K1 (no unexplained walls).**  For each jump interval (a, b):
  collect events in [a, b]; a candidate v is a CONFIRMED WALL iff
  canonical(v − ε) ≠ canonical(v + ε), ε = 2⁻²⁰.  The interval is
  RESOLVED iff its confirmed walls w₁ < … < w_m satisfy
  canonical(a) = canonical(w₁−ε), canonical(wᵢ+ε) =
  canonical(wᵢ₊₁−ε), canonical(w_m+ε) = canonical(b).  Any
  unresolved interval = an unexplained wall → **K1 FIRES**.
- **K2 (mech attachment).**  Attachments: E1@±W → the presence
  side's parent cells parts + small_glob; E2 (1,1)-events →
  parent(1,1).cells + small_glob; E2 (1,0)-events →
  parent(1,0).cells + small_glob; E3 → the parents carrying the
  coinciding terms + small_glob.  For each jump interval: its
  mech (diff_parts, frozen) must be ⊆ the union of attachments of
  its confirmed walls.  Any unattached mech part → **K2 FIRES**.
  (survP/survQ/big_glob parts attach to nothing in E1∪E2∪E3:
  a jump whose mech contains them fails K2 — the honest scoping
  outcome, recorded verbatim.)
- Verdict: 30/30 nets with all intervals resolved (K1) and all
  mechs attached (K2) → the generic Wall–Carrier Law holds at the
  registered scope.  Any firing → the law is refuted/scoped by
  exactly the failing net/interval; recorded verbatim.
- Descriptive (no claim): fraction of predicted events that are
  calm; per-net jump counts; hull-mech jumps if any.

## Cost (honest)

30 nets × (385 scan keys + ~2·|events in range| flip-test keys)
≈ 30 × 420 type_key calls ≈ 25–50 min CPU-only, exact Fractions.
All outputs verbatim.

## Two-hands / provenance

Designer: this prereg + the probe (first-hand, pre-prereg).
Executor: first-hand script importing the frozen exp-026/028
modules unmodified (plus the class-10 cache guardrail).  The
probe that validated the predictor (11/11) ran BEFORE this
registration on nets k=1..3, which are part of the cohort — the
registered run re-adjudicates them under the pre-committed
criteria (the probe nets' outcomes are not excluded; a probe-net
failure counts).  Second hand: (λ70) (re-derive the event
taxonomy; adversarially hunt missing event classes; re-run).
