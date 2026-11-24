# M007 probe 27 — DESIGN DRAFT: the not-hosted I4-d3 (c1) route on the T1 node

[2026-11-19, session 26. Queue item (ii) of the (λ24) Part F queue:
"a not-hosted T1 child with dim(θ₀) = 0 (the (c1)/(c2) route on a
T1 node)". Status: DESIGN (passes 1–3 below; registration after
pass 3; no machine run before registration.)]

## 0. The design question and the discovered answer

The T1-assembly theorem ((λ24) Part E) enumerated the not-hosted
child as a DERIVED route: "the ORIGINAL I4 forcing then runs — a
box-strict witness exists — and the route is I4-d3 with the
(λ15)(c1)/(c2) wrinkles, derived + (λ16)-realized; the formal
write-up QUEUED". The wrinkles have machine specimens at k = 1
nodes (D1 for (c1) stationary; D3-floor for (c2) — both HOSTED
children of their parents), but NO specimen puts a NOT-HOSTED
dim(θ₀) = 0 child under a genuine T1 node. This unit designs that
specimen.

**The answer discovered this unit: the specimen ALREADY SITS IN
THE FROZEN D4 FAMILY (probe 22) — at the c₀ = 0 and c₀ = −2 cells
— but on the UNREGISTERED second endpoint of the θ₀ attainer
plateau.** The registered T1 type map ((λ23) Part D) read the θ₀
attainer at the box corner (0,0) (slice coords (q,s) = (x₁+2,
x₃+2)), where the active matrix entries are {B, F} and both lemma
children (branch_B, N_F) are WALL-HOSTED. But the θ₀ maximizer
locus of branch_A at t = 0 is the PLATEAU SEGMENT {0} × [0,2]
(margin 0 attained at every point — a positive-dimensional
maximizer set), and the μ2p-B ridge-following terminates at EITHER
endpoint, BOTH nonsingular:

- (0,0): the box-box corner (T1-typed: two tight box walls), the
  release tie {B, x₁+2, x₃+2} (+F = 0 exactly at t = 0);
- (0,2): a box-matrix point (T2-typed: ONE tight box wall q = 0;
  the MATRIX entry G ties as the second closer), the tie
  {B, G, x₁+2} — the tie systems have det = −3 ≠ 0 at BOTH.

The (0,2) endpoint's active matrix entries are {B, G}, and the
G-child is N_G = the pin {A, G} — whose θ₀ slice is the line
{x₁ = x₂, x₃ = −t} → at θ₀ the segment {x₁ = x₂, x₃ = 0}: **NO box
slack is identically 0 on it (the dropped-set census is EMPTY) —
N_G is the NOT-HOSTED child; its θ₀ region collapses to the single
edge point (−2,−2,0) (dim(θ₀) = 0) — the (λ15)(c1) case-(B)
endpoint-of-S₀ structure with TWO co-vanishing wall slacks
(x₁+2, x₂+2) and the third coordinate MID-BOX (x₃ = 0).**

And the I4-d3 DICHOTOMY is realized ACROSS THE c₀-REGIME MAP on
this one child:

- **c₀ = 0 (the T1α cell, quiet point side DOWN): the FIRING
  branch.** N_G's down margin = J = t(2−t) < 0 — the WALL-CLIP
  evaluation at u = 0 (the B-zero u_B = J/2 < 0 exits the box; the
  clip value = (B-slope −2)·(the gap) = J exactly; first-order
  slope 2): the not-hosted child FIRES AT DEPTH 1. I4 step (3)'s
  "if t_N fires, done".
- **c₀ = −2 (the T1β cell, quiet DEATH side UP): the RIGIDITY
  branch.** N_G's margin = J = −t² both sides: SILENT at depth 1
  (the (λ22) jet cancellation IS the I4 rigidity: the pinch zero
  u_B = −t²/2 has zero first-order motion, matched to the fixed
  wall u = 0). I4 step (4) then forces the k = 0 child: LEAF_G
  fires AT DEPTH 2 with the W-JUMP 2 → −t²/2 — |Δm|/|t| =
  (2 + t²/2)/|t| → ∞, the infinite one-sided slope, VERBATIM the
  I4 step-(4) algebra (the kept θ₀ value c = 2; the other pinch
  element's value at the child point = the gap = −t²/2 = O(λ²),
  ≢ 0 near; the further-active x₂+2 the same O(λ²) co-candidate).

**Headline law: the T1 assembly's not-hosted route is
machine-realized END-TO-END — both branches of the I4-d3 (c1)
dichotomy, on one frozen family, at adjacent regime cells.**

## 1. Pass 1 — the derivation

Notation: slice coords (q,s) = (x₁+2, x₃+2) for branch_A (x₁ = x₂
on the A-slice); u = x₁+2 for the k = 1 children; J = t(2+c₀−t);
J_F = t(t+c₀); grid t ∈ {−1/2,−1/4,0,1/4,1/2}, c₀ ∈
{0,2,−1,−2}. Machine conventions EXACTLY as pinned in probes
22/26 (E39/E41): drop iff grad ≡ 0 ∧ const ≡ 0 on the per-t slice
(value-based at k = 0); walk-node LP domain = slice ∩ box;
k ≥ 1 constant wall < 0 ⟹ None; k = 0: no domain kill, margin =
kept-min at the pinned point; region (dims) = LP domain ∩ {matrix
rows ≥ 0}; firing = first-order one-sided departure from m(0) or
unbounded relative slope.

### 1.1 The branch_A θ₀ plateau (c₀-free)

At t = 0: B|slice = −2q, F = s, G = 2−s, slacks q, q, 4−q, 4−q,
s, 4−s. The min at (q,s) ≤ B = −2q ≤ 0 on the box, = 0 iff q = 0;
on {q = 0}: min = min(0, s, 2−s, 0, 0, 4, 4, s, 4−s) = 0 for ALL
s ∈ [0,2] (F = s ≥ 0 and G = 2−s ≥ 0 there). So m_A(0) = 0,
attained on the FULL SEGMENT {0}×[0,2]; the region R_A(0) = {q = 0}
∩ {s ∈ [0,2]} (B ≥ 0 forces q = 0; F,G cut s to [0,2]) — the
maximizer set IS the region here. Endpoint active sets:

- (0,0): B = 0, F = 0, x₁+2 = 0, x₂+2 = 0, x₃+2 = 0 active; G = 2
  slack. Active MATRIX entries: {B, F}.
- (0,2): B = 0, G = 0, x₁+2 = 0, x₂+2 = 0 active; F = 2, x₃+2 = 2
  slack. Active MATRIX entries: {B, G}.

Hull certificates (gradients at t = 0 in (q,s): ∇B = (−2,0), ∇F =
(0,1), ∇G = (0,−1), ∇x₁+2 = ∇x₂+2 = (1,0), ∇x₃+2 = (0,1)):

- (0,0): α = (1/3 on B, 1/3 on x₁+2, 1/3 on x₂+2; 0 on F, x₃+2):
  Σα∇ = (−2+1+1)/3·... = (1/3)(−2,0)+(1/3)(1,0)+(1/3)(1,0) =
  (0,0); Σα = 1. ✓
- (0,2): α = (1/3 on B, 1/3 on x₁+2, 1/3 on x₂+2; 0 on G): same
  sum = (0,0). ✓ (G's gradient (0,−1) enters with coefficient 0 —
  a degenerate hull member; the hull test passes.)

Nonsingularity (the 3×3 tie systems in (q,s,v), rows f_i − v = 0):

- (0,0), {B, x₁+2, x₃+2}: rows (−2,0,−1), (1,0,−1), (0,1,−1):
  det = −3 ≠ 0. ✓
- (0,2), {B, G, x₁+2}: rows (−2,0,−1), (0,−1,−1), (1,0,−1):
  det = −3 ≠ 0. ✓

The type census at the two endpoints (r = the number of tight
BOX walls of the LP domain [0,4]²): (0,0): q ≥ 0 and s ≥ 0 both
tight: r = 2 = k: T1 (the registered Part D reading). (0,2): only
q ≥ 0 tight (s = 2 is interior to the box wall s ≤ 4; G ≥ 0 is a
MATRIX wall): r = 1 < k: T2. **The plateau runs from a T1
box-corner to a T2 wall-rider; the not-hosted child comes from the
T2 end.** (New structural datum beyond the registered Part D.)

### 1.2 The T1 cell hypotheses at the two cells

- c₀ = 0: dims (0,0,1,2,2) (frozen ADIM[0]); down side: R_A(t<0)
  = {(0,0)} exactly (B = −2q+ts ≥ 0 with ts < 0 forces q = 0 then
  s = 0) — a POINT side; m_A down ≡ 0 QUIET; up side live (dim 2),
  m_A = J/(3+t) = t(2−t)/(3+t) FIRES at N. (H0)–(H3) ✓ — the
  registered T1α cell; the flip side is DOWN.
- c₀ = −2: dims (2,2,1,None,None) (frozen ADIM[−2]); up side:
  DEATH (J = −t² < 0 kills B ≥ 0... precisely: B = −2q+ts−2t ≥ 0
  needs q ≤ (ts−2t)/2 = t(s−2)/2 ≤ 0 for t > 0, s ≤ 2−t < 2:
  t(s−2)/2 ≤ t(−t)/2 < 0: q < 0: empty); m_A up = J/(1+t) =
  −t²/(1+t) SILENT (order 2, ratio t/(1+t) → 0); down side live,
  m_A = c₀t/(3−t) = −2t/(3−t) FIRES at N. (H0)–(H3) ✓ — the
  registered T1β cell; the flip side is UP.

### 1.3 The not-hostedness census (the θ₀ dropped-set detector)

HOSTEDNESS DETECTOR (machine-clean): a k = 1 child's θ₀-slice is
wall-hosted iff ≥ 1 box slack is DROPPED at θ₀ (≡ 0 on the
θ₀-slice). Census at t = 0 (c₀-free — the rides carry c₀t/2 = 0
constants at t = 0):

- branch_B (pins A,B): θ₀-slice = {q = 0, s free}: x₁+2 ≡ 0,
  x₂+2 ≡ 0: dropped = {x₁+2, x₂+2} — EDGE-HOSTED (the registered
  (λ24) V = 1 instance; the kept-tent max over F = s, G = 2−s is
  min(s,2−s) max = 1 at s = 1: V = 1).
- N_F (pins A,F): θ₀-slice = {x₃ = −2, x₁ = x₂ free}: x₃+2 ≡ 0:
  dropped = {x₃+2} — FACE-HOSTED.
- N_G (pins A,G): θ₀-slice = {x₁ = x₂, x₃ = 0}: every slack
  varies or is a nonzero constant: dropped = ∅ — **NOT HOSTED.**
  The pin landing x₃ = −t → 0 at θ₀ is MID-BOX (both x₃-slacks = 2
  > 0) — the TRANSVERSAL ENTRY PIN.

### 1.4 The (c1) case-(B) taxonomy at N_G

S₀ = the θ₀ LP domain = slice ∩ box = the u-segment [0,4] (dim 1;
the x₃ const-walls 2−t, 2+t are ≥ 3/2 > 0 at all grid t — no
domain kill; the WALL check of catch #22 applied: no live wall
cuts here). The region R_{N_G}(θ₀) = S₀ ∩ {B ≥ 0, F ≥ 0}: B =
−2u (t = 0) ≥ 0 ⟹ u = 0: the single point w*₀ = (−2,−2,0) —
dim(θ₀) = 0 ✓ (frozen NGDIM θ₀ row). The point is an ENDPOINT of
S₀ (u = 0 = the domain lo) and a box EDGE point: exactly TWO
co-vanishing wall slacks (x₁+2 = x₂+2 = 0), the third coordinate
mid-box — the (λ15)(c1) case-(B) structure verbatim: "an endpoint
of S₀ can be an EDGE point (two co-vanishing box slacks)"; the
actives close the segment AT the endpoint (B's restricted
gradient −2 < 0 points outward: {B ≥ 0} ∩ [0,4] = {0}); the pinch
pair = (the outward active B, the wall slack x₁+2) with the SECOND
wall slack x₂+2 as co-candidate. Full active census at w*₀:
{B, x₁+2, x₂+2} = 0; F = 2, x₃+2 = 2, 4−x₃ = 2, 4−x₁ = 4−x₂ = 4
> 0.

### 1.5 The child-trace lemma at the (0,2) attainer (c₀ = 0)

p* = (0,2) = the point (−2,−2,0). (i) p* ∈ R_A(0) ✓ (on the
plateau). (ii) both active-e children contain p* at θ₀: p* ∈
R_{branch_B}(0) (the branch_B θ₀ region = {q = 0} ∩ [0,2] ∋ s =
2: F = 2 ≥ 0, G = 0 ≥ 0 ✓) and p* ∈ R_{N_G}(0) (p* = w*₀ ✓). The
F-child is NOT a child from this attainer (F(p*) = 2 ≠ 0). (iii)
the dim triples (side, θ₀, live):

- branch_B: (0, 1, 1) — the side point (0,0) satisfies B = c₀t = 0
  (c₀ = 0), so the side cut is the point itself (dim 0); the θ₀
  cut is the full hosted segment (B ≡ 0 on the θ₀ slice); the live
  cut dim 1. NON-constant ✓ (the registered (λ24) machine
  check).
- N_G: (None, 0, 1) — the side point (0,0) has G = 2−t ≠ 0, so
  the side cut is EMPTY; θ₀ dim 0; live dim 1. NON-constant ✓.

Tangent-triple non-trigger: for e = G: e_t at the side trajectory
(0,0) is 2−t ≢ 0 (first clause fails) ✓; for e = B: e_t(p*(t)) ≡ 0
on the side (c₀ = 0) — the first clause HOLDS for B, but the
second clause fails (the θ₀ cut R_A(0) ∩ {B = 0} is the full
1-dimensional segment, not {p*}) ✓ no exception either way. At
c₀ = −2 the death-side clause applies: NO exception possible;
every active-e child flips (branch_B (1,1,1,None,None), N_F
(None,None,0,None,None), N_G (None,None,0,None,None) — all
non-constant ✓ frozen).

### 1.6 The FIRING branch at c₀ = 0 (depth 1)

N_G entries on the slice (u ∈ [0,4]): B = −2u + J; F = 2−2t (live
const; = 0 only at t = 1, off-grid); x₁+2 = x₂+2 = u; 4−x₁ =
4−x₂ = 4−u; x₃+2 = 2−t (live const); 4−x₃ = 2+t (live const).
Drop census: ∅ at every grid t (no grad-0-const-0 entry). The
margin = max over u ∈ [0,4] of min(−2u+J, u, 4−u, 2−2t, 2−t, 2+t).

- J < 0 (all t < 0, all four c₀; and c₀ = −2 both sides): the
  (B,u) tent crossing u* = J/3 < 0 is OUT-OF-BOX; B decreases in
  u; the max is the WALL CLIP at u = 0: min(J, 0, 4, ...) = J.
  THE WALL-CLIP MECHANISM: the B-zero u_B = J/2 < 0 has exited the
  box through the edge wall u = 0; the clip value = B(0) = J =
  (the B-slope −2)·(the gap 0 − u_B) — the I4 step-(3) "clip value
  = ±gap" EXACTLY (no higher terms: the slice entries are affine
  in u). First-order motion of the gap (u_B = J/2: slope
  (2+c₀)/2) forces first-order motion of the clip: m = J, slope
  2+c₀.
- J ≥ 0 (t > 0 at c₀ ∈ {0,2,−1}): the tent crossing u* = J/3 ∈
  box, value J/3 ≤ F = 2−2t at all grid cells (largest J/3 = 7/12
  at c₀ = 2, t = 1/2 vs F = 1 ✓): m = J/3.

Table (== frozen NGM_TAB everywhere — the pass-2 cross-check):
c₀=0: (−5/4, −9/16, 0, 7/48, 1/4); c₀=2: (−9/4, −17/16, 0, 5/16,
7/12); c₀=−1: (−3/4, −5/16, 0, 1/16, 1/12); c₀=−2: (−1/4, −1/16,
0, −1/16, −1/4) (= J everywhere: the c₀ = −2 corner regime).

Firing at c₀ = 0 DOWN: m(0) = 0, m = J < 0: ratios |J|/|t| =
2−t = (5/2, 9/4) → 2: FIRST-ORDER FIRING at depth 1 ✓ (the
not-hosted route). Up: J/3 > 0: ratios (2−t)/3 = (7/12, 1/2) →
2/3: fires too (redundant — m_A fires up at N).

### 1.7 The RIGIDITY branch at c₀ = −2 (depth 1 silent → depth 2 jump)

c₀ = −2: J = −t²: N_G margin = J = −t² BOTH sides (the corner
regime): |Δm|/|t| = |t| = (1/2, 1/4, 1/4, 1/2) → 0: **SILENT at
depth 1** — and the silence IS the I4 rigidity: the pinch zero
u_B = J/2 = −t²/2 has ZERO first-order motion (u_B/t = −t/2 → 0),
stationary to first order, matched to the fixed wall u = 0; the
two adjacent wall slacks at the attainer u = 0 are ≡ 0 (the
attainer stays ON the edge for all t: z(t) = (−2,−2,−t) — the
edge-SLIDE with velocity (0,0,−1) ≠ 0 but zero slack-response:
the (c1) "slides-along-the-edge" geometry, here with the B-row
carrying the gap).

I4 step (4): stack the pinch entry B → LEAF_G (pins A,G,B), the
pinned point z₁(t) = (J/2−2, J/2−2, −t) (solve A=0, G=0, B=0:
u = J/2). The child margin at θ₀: the value-based drops at
z₁(0) = (−2,−2,0) remove {x₁+2, x₂+2} (value 0); kept: F = 2,
x₃+2 = 2, 4−x₃ = 2, 4−x₁ = 4−x₂ = 4: m₁(0) = c = 2 ∈ (0, ∞).
Near θ₀: the re-entered x₁+2 = x₂+2 = J/2 = −t²/2 = (the other
pinch element's value) = (slope)·(the gap) = O(λ²) ✓ ≢ 0 for
t ≠ 0 ✓ (if the gap vanished on a neighborhood, R_{N_G} would
stay a point/empty there and dim would be locally constant — it is
not: (None,0,None) flips). So m₁(t) = min(2−2t, −t²/2, 2−t,
4+t²/2, 2+t) = −t²/2 (the unique negative), and
|m₁(t) − c|/|t| = (2 + t²/2)/|t| ≥ 2/|t| → ∞: **LEAF_G FIRES AT
DEPTH 2 with infinite one-sided slope** — the W-jump 2 → −t²/2,
the (λ9b) vacuity-jump family, and VERBATIM the I4 step-(4)
conclusion ("|Δm₁| ≥ c − O(λ^m), hence |Δm₁|/λ → ∞"). The
further-active clause: the second wall slack x₂+2 re-enters with
the SAME O(λ²) value −t²/2 — "one more O(λ²) candidate in the min,
changes nothing" ✓.

Ratios: t = ±1/4: (2 + 1/32)·4 = 65/8; t = ±1/2: (2 + 1/8)·2 =
17/4. All four > 4; the 1/|t| divergence signature holds
(65/8 > 17/4 on each side).

[(λ22) PHRASING CLARIFICATION, dated 2026-11-19 — NOT a value
correction: N22-9's parenthetical "at c₀=−2: −t²/2 BOTH sides —
the leaf goes silent with the jet" and N22-12's "the J-nodes fire
at ORDER 2 (... LEAF_G −1/2)" are VALUE-correct (the away-form
−t²/2, m/t² = −1/2) but the FIRING CENSUS they suggest is wrong
in both directions: root/branch_A/N_G at c₀ = −2 are SILENT
(order-2 departures from m(0) = 0: ratios → 0 — NOT firings per
the machine convention), while LEAF_G at c₀ = −2 FIRES (the
W-jump from m(0) = 2: unbounded relative slope). Probe 27
registers the precise census (P27-13). No registered VALUE is
touched.]

### 1.8 The four-cell not-hosted route column + the redundancy census

- c₀ = 0: the not-hosted route FIRES AT DEPTH 1 DOWN (J, slope
  2). The hosted co-route ALSO fires at depth 1 (branch_B: the
  jump 1 → 0 — the (c1′) window: at t < 0 the ride wall
  t(c₀+w)/2 = tw/2 ≥ 0 collapses the branch_B domain to w = 0 and
  the margin to the evaluation 0). REDUNDANT but REAL.
- c₀ = 2: N fires both sides (down m = c₀t = 2t, slope 2; up
  J/(3+t), slope 4/3): the side routes are unneeded; N_G also
  fires both sides (down J = t(4−t), slope 4; up J/3, slope 4/3).
- c₀ = −1: N fires both sides (down c₀t/(3−t), up J/(3+t)): N_G
  also fires both sides (down J = t(1−t), slope 1; up J/3, slope
  1/3).
- c₀ = −2: N silent up; the not-hosted route: depth 1 SILENT,
  depth 2 the W-jump FIRING; the hosted co-routes fire too
  (branch_B up: the jump 1 → −t, ratios 5, 3; N_F up: 0 → J_F =
  t(t−2) < 0, ratios 2−t = 7/4, 3/2; LEAF_F up: the jump 2 →
  J_F/2, ratio 71/8 at 1/4).

Honest census: **the not-hosted route is never UNIQUELY
load-bearing in D4** — at every quiet-side cell a hosted co-route
fires at depth ≤ 1. Structural coupling remark (DRAFT, dated, NOT
a proved claim): within the slab class, a not-hosted G-pin forces
a positive F/G gap at θ₀ (s ∈ [0,2] at c₀ = 0), and the hosted
B-child's kept-tent over that gap has V = 1 > 0, so the (c1′)
window fires it on any peel side — the not-hosted and hosted
depth-1 routes are COUPLED in this skeleton. A uniquely
load-bearing not-hosted route would require the hosted co-route
to be stay-hosted (the (r1) residue) or V = 0-quiet (the (r2)
residue) — both are their own queue items.

### 1.9 The (c2)-flavor scoping (honest negative + the (λ15) erratum note)

The (c2) case-(C) (S₀ itself a single box point, THREE
co-vanishing slacks) NOT-hosted requires the slice LINE to touch
the box in one point with NO wall-plane containment — the
direction must have ALL components ≠ 0, and the touch point must
be clamped in every line-fixed coordinate. The skeleton's θ₀
pin-pair directions (cross products; ∇A = (1,−1,0), ∇B =
(−1,−1,0), ∇F = (0,0,1), ∇G = (0,0,−1) at t = 0):

  {A,B}: (0,0,−2) — vertical; {A,F}: (−1,−1,0); {A,G}: (1,1,0);
  {B,F}: (−1,1,0); {B,G}: (1,−1,0); {F,G}: (0,0,0) — degenerate
  (parallel planes; the F∧G slice is empty at θ₀: t−2 = −t has
  no solution at t = 0 except the excluded t = 1).

EVERY nondegenerate direction has ≥ 1 zero component. The A-child
directions: vertical lines meet the box in full x₃-segments
(length 4); the diagonal directions (±1,±1,0) on the A-plane
(x₁ = x₂ forced) meet the box in the SYMMETRIC interval
[−2−x₁⁰, 2−x₁⁰] (positive length ∀ x₁⁰ ∈ [−2,2]) — **NO A-child
slice can be a single-point box touch: the not-hosted (c2) flavor
is UNREALIZABLE for T1 children within the skeleton.** It needs a
class-extension entry with a MIXED θ₀-normal (x₁+x₂ and x₃
components both present, e.g. normal (−1,−1,1)-type) — QUEUED to
the I4-d3 write-up with the class question.

[(λ15) PART C ERRATUM NOTE, dated 2026-11-19: the (c2)
parenthetical "a line meets a 3-box in one point only at an
extreme point: both segment directions exit ⟹ p extreme ⟹
vertex" is FALSE for general lines (counterexample: the line
{(2+u, −2+u, 0)} touches [−2,2]³ only at the EDGE point
(2,−2,0)). It is TRUE for the A-slice children of this class: the
direction (−c,−c,a+b) has EQUAL first components, the A-pin
forces p₁ = p₂, so coordinates 1,2 block the SAME travel
direction, coordinate 3 must block the other, forcing p₃ = ±2 —
with p₁ = p₂ = ±2: a VERTEX. The (λ15) claim should be read
with this in-class restoration; the I4-d3 formal write-up must
state the corrected hypothesis (the pin-forced equal-direction
structure, not general-line extremality).]

The (c2) flavor DOES exist in the class OFF the A-walk: the
{B,F} slice at θ₀ (pin B = 0, F = 0, no A) is the single vertex
{(−2,−2,−2)} (x₁+x₂ = −4 has the unique box solution (−2,−2);
x₃ = −2) — with the direction (−1,1,0): u > 0 exits via x₁ <
−2, u < 0 via x₂ < −2. But a POINT slice is degenerately
maximally-hosted (every entry constant on it; the three wall
slacks ≡ 0 and dropped) — NOT a not-hosted specimen. Registered
as a census datum (P27-11).

## 2. Pass 2 — the independent re-derivation

Every load-bearing quantity above was re-derived a second time
independently, and — the strongest available independent check —
the pass-1 closed forms were evaluated cell-by-cell against the
FROZEN probe-22 tables BEFORE this draft was finalized:

- N_G margins: my law (J if J < 0 [always at t < 0 and always at
  c₀ = −2]; J/3 if J ≥ 0) reproduces ALL TWENTY frozen NGM_TAB
  cells. Examples re-computed by direct u-evaluation:
  c₀=0, t=−1/2: max_u min(−2u−5/4, u, ...) at u = 0 = −5/4 ✓;
  c₀=0, t=1/4: the tent at u* = 7/48: value 7/48 ✓; c₀=−2,
  t=1/2: u = 0: −1/4 ✓.
- LEAF_G margins: min(2−2t, J/2, 2−t, 4−J/2, 2+t) = J/2 at all
  sixteen t ≠ 0 grid cells (J/2 the unique negative or the
  smallest positive-vs-2−2t comparison: at c₀=2, t=1/2: J/2 = 7/8
  < 1 = 2−2t ✓); θ₀: drops {x₁+2, x₂+2} ⟹ kept-min 2 ✓ —
  reproduces ALL frozen LGM_TAB cells.
- LEAF_F margins: min(2−2t, J_F/2, t) reproduces the frozen
  LFM_TAB piecewise verdicts (c₀=0: t down / t²/2 up; c₀=2: t both
  sides; c₀ ∈ {−1,−2}: J_F/2 up (negative), t down).
- branch_A margins: J/(3+t) [c₀ ∈ {0,2,−1} up], J/(1+t) [c₀=−2
  up], c₀t/(3−t) [c₀<0 down], c₀t [c₀>0 down], 0 [c₀=0 down,
  θ₀] — reproduces the frozen AM_TAB and the (λ23) Part D
  six-cell type table.
- The new quantities (not in any frozen table) re-derived:
  firing-ratio tables (§1.6, §1.7, §1.8: e.g. 65/8 = (2+1/32)·4
  re-computed as 65/32·4; 17/4 = 17/8·2; 71/8 = (2+7/32)·4 for
  LEAF_F at c₀=−2, t=1/4: |−7/32 − 2| = 71/32, ·4 = 71/8 ✓);
  the hull certificates (both: (1/3)(−2,0)+(1/3)(1,0)+(1/3)(1,0)
  = (0,0) ✓); the tie-system dets (both −3: re-expanded by the
  first-row cofactor both times); the dropped-set censuses (the
  rides' c₀t/2 constants vanish at t = 0 ∀c₀ ⟹ the branch_B
  census is c₀-free ✓); the point-side vertex sets at t =
  −1/2, −1/4 (B = −2q+ts ≥ 0 with t < 0: q ≤ ts/2 ≤ 0 forces q =
  0 then F: s ≥ t and G: s ≤ 2−t leave s = 0 as the only
  feasible? NO — careful: s ranges [max(t,0)... ] at c₀ = 0:
  q = 0 needs ts ≥ 0: s ≤ 0: so s = 0 ✓ the single point, both
  negative samples).

NO discrepancy between pass 1 and pass 2. (Design-catch tally
this unit: none — the two passes and the frozen-table anchor
agreed on first collision; the riskier items below were
pre-checked per the catch-#22 WALL lesson, see pass 3.)

## 3. Pass 3 — the convention audit (pre-registration)

1. DROP RULE: grad ≡ 0 ∧ const ≡ 0 per-t slice; value-based at
   k = 0. Applied: N_G's live constants F = 2−2t, x₃+2 = 2−t,
   4−x₃ = 2+t are KEPT at all grid t (would drop only at t = 1,
   2, −2 — off-grid). branch_B's rides: (t/2)w + c₀t/2: grad
   t/2 ≠ 0 at t ≠ 0, const c₀t/2 = 0 at t = 0 with grad 0: the
   θ₀ dropped-set {x₁+2, x₂+2} ✓ c₀-free.
2. LP DOMAIN vs REGION: N_G down margins are DEFINED over
   slice ∩ box (u ∈ [0,4] — the x₃ const-walls 2−t, 2+t ≥ 3/2 at
   grid t: no kill) while the REGION is dead at t < 0 (u ≤ J/2 <
   0) — the D2-lesson distinction, dims (None,0,1) at c₀=0 ✓.
   THE WALL CHECK (catch #22): at N_G there are NO t-dependent
   domain walls besides the box (the x₃-walls are constant 2±t ≥
   3/2 > 0 at the grid) — no attainer-cut risk. At branch_B the
   ride wall DOES cut (c₀=0 down: the domain collapses to w = 0)
   — accounted (the (c1′) window mechanism, the jump 1 → 0).
3. k = 0 RULES: no domain kill at the leaves (the LEAF_G point
   (J/2−2, J/2−2, −t) has u = J/2 < 0 OUTSIDE the box at t < 0 —
   the margin is still the kept-min: negative values legal ✓ —
   matches the frozen LGM_TAB down cells). Value-based drops at
   θ₀: LEAF_G {x₁+2, x₂+2}; LEAF_F {x₁+2, x₂+2, x₃+2} (x₃+2 = t
   = 0 at θ₀!) — the kept-min 2 = min(G = 2, 4, 4, 4) ✓ (N22-8:
   "the triple vacuity + G = 2 kept ⟹ 2" ✓).
4. FIRING convention: first-order one-sided departure from
   m(0) (ratio bounded away from 0), or unbounded relative slope
   (the jumps: the 1/|t| divergence signature — the ratio at
   |t| = 1/4 STRICTLY exceeds the ratio at |t| = 1/2 per side).
   THRESHOLD CONSTANTS (the catch-#22 lesson): LEAF_G c₀=−2:
   weakest ratio 17/4 ⟹ register "> 4" (NOT "> 7" — that was
   P26-10's weaker-cell threshold for D5's 29/4); LEAF_G c₀=0:
   weakest 13/4 ⟹ "> 3"; LEAF_F c₀=−2: weakest 19/4 ⟹ "> 4".
   N_G c₀=0 down: ratios 9/4, 5/2 ⟹ first-order gate "≥ 2" (the
   closed form 2−t ≥ 7/4 on the grid... register the exact values
   + the closed form, no loose threshold needed).
5. CROSS-CHECKS vs FROZEN: probe 22's NGM_TAB, LGM_TAB, LFM_TAB,
   AM_TAB, BM_TAB, NFM_TAB, ADIM, NGDIM, LFDIM, LGDIM (imported
   read-only; the probe-26 pattern). Any mismatch = a design
   error, not a table error (those tables are twice-frozen).
6. COUNTING: "ALL PASS N" = the true per-check PASS-line count;
   the verdict line is additional.

## 4. The pre-registered law list (P27-1 … P27-13)

(Values below are the pre-registered predictions; the machine
must reproduce them EXACTLY. Full grid: TS = (−1/2,−1/4,0,1/4,
1/2); C0S = (0,2,−1,−2).)

- **P27-1** the T1α cell (c₀=0): branch_A dims == ADIM[0] ==
  (0,0,1,2,2); margins == AM_TAB[0] == (0,0,0,7/52,3/14); the
  down region vertex set == {(0,0)} at t = −1/2 AND −1/4 (the
  POINT side); the up margins == t(2−t)/(3+t) with ratios
  (2−t)/(3+t) == (7/13, 3/7) (N fires up).
- **P27-2** the θ₀ plateau census: the region vertex set at
  t = 0 == {(0,0), (0,2)}; the margin value 0 attained at all five
  sample points (0, s), s ∈ {0, 1/2, 1, 3/2, 2}; the active-matrix
  census: at (0,0): (B,F,G) == (0,0,2); at (0,2): (B,F,G) ==
  (0,2,0); the hull certificates at both endpoints (the explicit
  α = (1/3,1/3,1/3) rows: Σα∇ == (0,0), Σα == 1); the tie-system
  dets == −3 at both; the r-census: at (0,0): the box-wall values
  (q,s) == (0,0) [r = 2]; at (0,2): q == 0 ∧ s == 2 (interior to
  the box walls) [r = 1, G the matrix closer].
- **P27-3** the hostedness census (c₀-free, checked at all four
  c₀): dropped(N_G, θ₀) == ∅; dropped(branch_B, θ₀) ==
  {x1+2, x2+2}; dropped(N_F, θ₀) == {x3+2}; and V = the branch_B
  θ₀ kept-tent == m_branch_B(0) == 1.
- **P27-4** the (c1) case-(B) taxonomy at N_G (θ₀, all four c₀):
  the LP domain == [0,4] (dim 1); the region dim == 0; the
  collapse point == (−2,−2,0) (the unique region point, u = 0 ==
  the domain lo — the ENDPOINT); the active census at the point:
  (B, x1+2, x2+2) == (0,0,0) ∧ (F, x3+2, 4−x3, 4−x1, 4−x2) ==
  (2,2,2,4,4); the mid-box pin landing: x₃ == 0, both x₃-slacks
  == 2.
- **P27-5** the child-trace verification at p* = (0,2) (c₀=0):
  p* ∈ R_NG(0) (min-entries ≥ 0 at p*); p* ∈ R_branch_B(0); F(p*)
  == 2 ≠ 0 (N_F not a child from this attainer); the dim triples:
  branch_B == (0,1,1), N_G == (None,0,1) — both non-constant; the
  tangent-triple non-trigger: G at the side point (0,0) == 2−t ≠
  0 at t ∈ {−1/2,−1/4}; B at the side point == 0 there.
- **P27-6** the DEPTH-1 WALL-CLIP FIRING (c₀=0): N_G margins ==
  frozen NGM_TAB[0]; down: the B-zero u_B == J/2 == (−5/8,
  −9/32) < 0 (out-of-box) and the clip identity m == 2·u_B == J
  at both; the ratios |m|/|t| == (5/2, 9/4) (the closed form
  2−t, first-order slope 2); the attainer u* == 0 (the min at u=0
  == m) ∧ the tent candidate J/3 < 0 out-of-domain; up: m ==
  J/3, ratios == (7/12, 1/2) (closed form (2−t)/3).
- **P27-7** the T1β cell (c₀=−2): branch_A dims == ADIM[−2] ==
  (2,2,1,None,None); margins == AM_TAB[−2] == (2/7,2/13,0,−1/20,
  −1/6); the up region EMPTY at t ∈ {1/4,1/2} (the DEATH side);
  the up silence: ratios t²/(1+t)/|t| == t/(1+t) == (1/5, 1/3),
  both < 1/2 and increasing in |t| (the → 0 signature); the down
  firing at N: ratios == 2/(3−t) == (4/7, 8/13).
- **P27-8** the not-hosted child at c₀=−2: margins == frozen
  NGM_TAB[−2] == (−1/4,−1/16,0,−1/16,−1/4); the SILENCE: ratios
  |m|/|t| == (1/2, 1/4, 1/4, 1/2) at the four t ≠ 0, and
  m/t² == −1 at all four (the order-2 signature); dims == frozen
  NGDIM[−2] == (None,None,0,None,None) — the death-side clause:
  the child FLIPS (0 vs None) with NO exception possible.
- **P27-9** the RIGIDITY-BRANCH FIRING at depth 2 (c₀=−2,
  LEAF_G): the gap law u_B == J/2 == −t²/2 at the four t ≠ 0 with
  u_B/t == −t/2 == (1/4, 1/8, −1/8, −1/4) → 0 (zero first-order
  motion); the pinned point == (J/2−2, J/2−2, −t) (the exact 3×3
  solve); margins == frozen LGM_TAB[−2] == (−1/8,−1/32,2,−1/32,
  −1/8); the θ₀ drops == {x1+2, x2+2} ∧ the kept-min == 2 (the
  I4 constant c = 2); THE FIRING: ratios |m−2|/|t| == (17/4,
  65/8, 65/8, 17/4) at (−1/2,−1/4,1/4,1/2), ALL > 4, with the
  1/|t| divergence (65/8 > 17/4 per side); the gap ≢ 0 at the
  samples; the kept entries at θ₀ strictly positive.
- **P27-10** the four-cell route column: N_G margins == frozen
  NGM_TAB at c₀ ∈ {2,−1} (10 cells); the N_G firing ratios:
  c₀=2: down (9/2, 17/4) [4−t], up (5/4, 7/6) [(4−t)/3]; c₀=−1:
  down (3/2, 5/4) [1−t], up (1/4, 1/6) [(1−t)/3]; branch_A
  margins == frozen AM_TAB at c₀ ∈ {2,−1} (10 cells); the
  branch_A ratios: c₀=2: down == (2,2) [c₀t], up (15/13, 1)
  [(4−t)/(3+t)]; c₀=−1: down (2/7, 4/13) [1/(3−t)], up (3/13,
  1/7) [(1−t)/(3+t)]; the hosted co-route firing ratios:
  branch_B c₀=0 down |m−1|/|t| == (4, 2); branch_B c₀=−2 up ==
  (5, 3); N_F c₀=−2 up == (7/4, 3/2) [2−t]; the depth-column
  verdict flags: c₀=0: not-hosted depth-1 down ✓; c₀ ∈ {2,−1}:
  N fires both sides (route redundant); c₀=−2: depth-1 silent,
  depth-2 ✓.
- **P27-11** the (c2)-scoping census: the six pin-pair θ₀
  directions == {(0,0,−2), (−1,−1,0), (1,1,0), (−1,1,0), (1,−1,0),
  (0,0,0)} (cross3); every nondegenerate one has ≥ 1 zero
  component; the vertical extent == 4 > 0 ∀ box points; the
  A-plane diagonal extent [−2−x₁⁰, 2−x₁⁰] has positive length ∀
  x₁⁰ ∈ [−2,2] (sampled); the {B,F} θ₀ slice == {(−2,−2,−2)} (the
  unique solve) with dropped ⊇ {x1+2, x2+2, x3+2} (degenerately
  point-hosted).
- **P27-12** the LEAF_G depth-2 census at c₀=0 (the redundant
  leaf firing): margins == frozen LGM_TAB[0] == (−5/8,−9/32,2,
  7/32,3/8); ratios |m−2|/|t| == (21/4, 73/8, 57/8, 13/4), ALL >
  3, divergence per side (73/8 > 21/4, 57/8 > 13/4).
- **P27-13** the c₀=−2 firing census (the (λ22) clarification):
  the root up silence: margins == frozen S_TAB[−2] up cells with
  ratios |m|/|t| == (1/4, 1/2) → 0; LEAF_F margins == frozen
  LFM_TAB[−2] == (−1/2,−1/4,2,−7/32,−3/8); the LEAF_F FIRING:
  ratios |m−2|/|t| == (5, 9, 71/8, 19/4) at (−1/2,−1/4,1/4,1/2),
  ALL > 4, divergence per side; the verdict flags: root/branch_A/
  N_G SILENT at c₀=−2 (up for root/branch_A/N_G per the registered
  sides), branch_B/N_F/LEAF_F/LEAF_G FIRE.

Estimated total: ~250 checks (the exact count fixed at
registration; counting per the pass-3 convention).

## 5. What this unit CLAIMS (and does not claim)

CLAIMS (machine-verified if the probe passes):
1. The not-hosted route of the T1 assembly is machine-realized
   END-TO-END on family D4: a T1 node (branch_A, c₀ = 0: quiet
   point side; c₀ = −2: quiet death side) whose child-trace lemma
   child N_G is NOT wall-hosted with dim(θ₀) = 0, and the I4-d3
   (c1) forcing fires it — at depth 1 (the wall-clip firing
   branch, c₀ = 0) and at depth 2 via the rigidity branch (the
   LEAF_G W-jump, c₀ = −2).
2. The θ₀ plateau census: the branch_A maximizer locus at θ₀ is a
   segment with TWO nonsingular μ2p-B endpoints of DIFFERENT
   types (T1 box-corner; T2 wall-rider) and different active-matrix
   sets ({B,F}; {B,G}); the not-hosted child comes from the T2
   end. (A refinement of the registered (λ23) Part D reading —
   which stays correct at its own endpoint.)
3. The hostedness detector law: hosted ⟺ nonempty θ₀ dropped-set
   (the machine vacuity census); the D4 child census: branch_B
   edge-hosted, N_F face-hosted, N_G not hosted.
4. The c₀ = −2 firing census (root/branch_A/N_G silent; the
   leaves + branch_B + N_F fire) — the precise reading behind the
   (λ22) N22-9/N22-12 phrasings, as a dated clarification (no
   registered value touched).
5. The (c2)-flavor scoping: the not-hosted (c2) is unrealizable
   for A-children in the skeleton (the direction census); the
   (λ15) general-line extremality claim is an erratum OUTSIDE the
   class, restored within it by the pin-forced equal-direction
   structure; the {B,F} vertex point-slice exists off-walk,
   degenerate-hosted.

DOES NOT CLAIM:
- NOT a proof of I4-d3 (the formal write-up stays QUEUED; this is
  the machine specimen for it, per the (λ15) Part C
  "probe-candidacy" plan).
- NOT a load-bearing-ness claim (the not-hosted route is
  redundant in D4 at every cell — §1.8; the coupling remark is
  DRAFT).
- NOT a new family: D4 is frozen (probe 22); this probe
  re-verifies with fresh builders + engines and cross-checks
  against the frozen tables (the probe-26 architecture).
