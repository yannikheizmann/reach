# M007 probe 28 — DESIGN DRAFT: the off-walk census ({B,G}/{B,F} nodes + the six-pair table)

[2026-11-19, the (λ26) Part E queue item (a). Status: DESIGN
(passes 1–3 below; registration after pass 3; no machine run
before registration.)]

## 0. The design question and the discovered answer

Addendum 18 ((λ26)) Part C registered the pin-pair census and the
{B,G}/{B,F} stress tests as DERIVED-HAND: every quoted LEAF-side
value was machine-anchored (LGM_TAB/LFM_TAB, probes 22/27), but
the two OFF-WALK single-point nodes themselves — {B,G} (the
not-hosted EDGE touch) and {B,F} (the hosted VERTEX touch) — had
no machine registrations: their margins, dims, annihilation
censuses, and dichotomy behavior existed only as hand
derivations. This probe turns those items into machine
registrations, on the FROZEN family D4 (probe 22; NO new family;
fresh builders/engines cross-checked against the frozen tables,
the probe-26/27 architecture).

The frozen D4 entry forms (probe 22, t-forms, c₀-parameter):

    A  = x1 − x2                    (t-free)
    B  = −x1 − x2 − 4 + t(x3+2) + c0·t
    F  = x3 + 2 − t
    G  = −x3 − t

box [−2,2]³; grid c₀ ∈ {0, 2, −1, −2} × t ∈ TS = {−1/2, −1/4,
0, 1/4, 1/2}; exact Fractions; no randomness; J = t(2+c₀−t),
JF = t(t+c₀).

**TWO LAWS DISCOVERED AT DESIGN TIME (both to be registered):**

**(L1) THE MIRROR LAW.** The off-walk node {B,X} is the "one-sided
N_X": across all four c₀ cells, {B,G} has EXACTLY the NGDIM dims
rows and the NGM_TAB UP-column (the J/3 tent), and {B,F} has
EXACTLY the NFDIM dims rows and the NFM_TAB UP-column on its
up-alive cells (c₀ ∈ {2, 0}); the two-sided N_X nodes stay alive
on their dead sides by the WALL-CLIP (N_G down: m = J < 0; N_F up
at c₀ ∈ {−1,−2}: m = JF < 0), while the one-sided {B,X} nodes
have NO domain there (None). The value identity is the same μ3
tie-system shape: both up tents solve 3v = J (resp. 3v = JF) —
the (B, x1+2)-tie on the N_X slice {x1 = x2}, the (A, x2+2)-tie
on the {B,X} slice {x1+x2 = −4+J}: the SAME κ = 2/3 and the SAME
gap (J/2 resp. JF/2), so the SAME tent value.

**(L2) THE FLAVOR-SPLIT LAW (the (λ7) order note realized
in-class, BOTH flavors).** At c₀ = 0 the two floor-touch nodes sit
at the two ends of the dichotomy: {B,G} has the first-order gap
g = J/2 = t(2−t)/2 (the m=1 flavor): the node FIRES at depth 1
(m = J/3, slope 2/3); {B,F} has the RIGID gap g = JF/2 = t²/2
(the m=2 flavor): the node is QUIET at depth 1 (m = t²/3,
m/t² = 1/3) and its child LEAF_F fires at depth 2 BOTH sides
(the W-jump 2 → min(JF/2, t)). The same κ = 2/3 tent identity
m = κ·g carries both — the firing ORDER is entirely the GAP order,
exactly the addendum-18 step-(3)+(4) reading.

## 1. Pass 1 — the derivation (the builders and the tables)

### 1.1 The {B,G} node (pins B, G; k = 1)

Slice: G = 0 ⟹ x₃ = −t; B = 0 ⟹ x₁+x₂ = −4+J. Parametrize
p := x₁+2 (so x₁ = p−2, x₂ = −p−2+J, x₃ = −t). Restricted forms
(twice-hand; pass 2 columnar below):

    A   = x1−x2 = 2p − J          F   = x3+2−t = 2−2t
    x1+2 = p                      2−x1 = 4−p
    x2+2 = J − p                  2−x2 = 4−J+p
    x3+2 = 2−t  (constant)        2−x3 = 2+t  (constant)

Domain (walls): [max(0, J−4), min(4, J)] = [0, J] on the grid
(|J| ≤ 9/4 < 4); the constants 2±t ≥ 3/2 never kill. So the
domain is nonempty iff J ≥ 0: **at every c₀ cell the DOWN side is
dead (J = t(2+c₀−t) < 0 for t < 0, c₀ > −2), and at c₀ = −2
BOTH sides are dead (J = −t²)** — the annihilation census of
addendum 18 Part C(d), now as an exact domain computation.
Drops: NO entry is ≡ 0 on the slice at any grid cell (A has
slope 2; the constants are 2−2t, 2±t ≠ 0 on the grid; at t = 0:
x2+2 = (−1,)+0 ≢ 0) — the NOT-HOSTED census (dropped-set ∅).

Margin (k=1: max over [0,J] of the kept-min; candidates = the
ends + the in-domain crossings): the tent is the (A, x2+2)-tie:
2p−J = J−p ⟹ p* = 2J/3 ∈ [0,J] (J > 0), value v = J/3. Caps at
p*: x1+2 = 2J/3 > J/3; F = 2−2t ≥ 1 > 7/12 ≥ J/3 (grid max
J/3 = 7/12 at c₀=2, t=1/2); 4−p ≥ 5/2; 4−J+p ≥ 25/12; 2−t ≥ 3/2;
2+t — the tent is UNCAPPED at every alive grid cell. The other
candidates sit below: the ends evaluate ≤ 0 (at p=0: A = −J < 0;
at p=J: x2+2 = 0); the (A, x1+2)-crossing is the hi end; the
(A, x3+2)/(x2+2, x3+2) crossings (in-domain only at c₀=2, t=1/2)
evaluate at 1/8 resp. < 0 < 7/12. So:

    m{B,G}(c₀,t) = J/3 at every alive cell; None on dead sides;
    m(θ₀) = 0 (at t=0: domain [0,0], min at p=0 = 0).

Margins table (TS order), rows c₀ ∈ {2, −1, 0, −2}:

    c₀=2 : (None, None, 0, 5/16,  7/12)     [J/3, J = t(4−t)]
    c₀=−1: (None, None, 0, 1/16,  1/12)     [J/3, J = t(1−t)]
    c₀=0 : (None, None, 0, 7/48,  1/4)      [J/3, J = t(2−t)]
    c₀=−2: (None, None, 0, None,  None)     [J = −t² < 0, t≠0]

The up-columns == NGM_TAB up-columns at ALL FOUR c₀ (7/48, 1/4;
5/16, 7/12; 1/16, 1/12; and at c₀=−2 both dead) — the mirror
law (L1). Firing: dm/dt = (2+c₀−t)/3 ≠ 0 at c₀ ∈ {2, −1, 0}:
FIRST-ORDER up-firings with slopes 4/3, 1/3, 2/3; the ratio
tables |m|/|t| = (2+c₀−t)/3 = (5/4, 7/6), (1/4, 1/6), (7/12,
1/2) — decreasing in |t| at all three (the corrections (−t)/3
< 0). DOWN: None at every cell (no defined margin, no firing
claimed — the (H1)/None census qualifier of the lemma).

Dims (region = [0,J] ∩ {A ≥ 0} ∩ {F ≥ 0} = [J/2, J]):
nonempty iff J ≥ 0 (J/2 ≤ J ⟺ J ≥ 0): (None, None, 0, 1, 1) at
c₀ ∈ {2, −1, 0}; (None, None, 0, None, None) at c₀ = −2 — ==
the NGDIM rows at all four c₀ (L1). (H0) holds at every cell
(dim 0 at θ₀, flips to 1 or None arbitrarily near).

### 1.2 The {B,F} node (pins B, F; k = 1)

Slice: F = 0 ⟹ x₃ = t−2; B = 0 ⟹ x₁+x₂ = −4+t·t+c₀t = −4+JF.
Parametrize p := x₁+2 (x₁ = p−2, x₂ = −p−2+JF, x₃ = t−2):

    A   = 2p − JF                 G   = −x3−t = 2−2t
    x1+2 = p                      2−x1 = 4−p
    x2+2 = JF − p                 2−x2 = 4−JF+p
    x3+2 = t  (constant!)         2−x3 = 4−t  (constant)

Domain: [max(0, JF−4), min(4, JF)] = [0, JF] AND the constant
wall x3+2 = t ≥ 0: **the DOWN side is killed by the constant wall
at every c₀ (t < 0 ⟹ None), the UP side dies iff JF < 0 (c₀ = −1:
JF = t(t−1) < 0; c₀ = −2: JF = t(t−2) < 0 for small t > 0), and
c₀ ∈ {2, 0} are up-alive** (JF = t(t+2) resp. t² > 0). So the
{B,F} node is: up-alive-only at c₀ ∈ {2,0}, DEAD-DEAD at
c₀ ∈ {−1, −2} — the second double-annihilation realization
(addendum 18 had c₀ = −2; c₀ = −1 joins it).
Drops: at t = 0 the hosted slack x3+2 ≡ 0 (const t = 0) DROPS —
the HOSTED census (dropped-set {x3+2}); at t ≠ 0 no drops.

Margin: the (A, x2+2)-tent: p* = 2JF/3, value JF/3; caps: x1+2 =
2JF/3 > JF/3; G = 2−2t ≥ 1; the constant entry x3+2 = t > JF/3
on the alive cells (t²/3 < t; (t²+2t)/3 < t ⟺ t² < t ⟺ t < 1);
4−x2 = 4−JF/3 ≥ 43/12; the in-domain (A, x3+2)/(x2+2, x3+2)
crossings (c₀=2 cells) evaluate strictly below JF/3 (5/32 resp.
1/16 at t=1/4; 3/8 resp. 1/4 at t=1/2). So m = JF/3 on the alive
cells; the ends ≤ 0; m(θ₀) = 0 (at t=0: domain [0,0], the kept
min at p=0 = 0 — A = x1+2 = x2+2 = 0 there).

Margins table:

    c₀=2 : (None, None, 0, 3/16, 5/12)      [JF/3, JF = t(t+2)]
    c₀=0 : (None, None, 0, 1/48, 1/12)      [JF/3 = t²/3]
    c₀=−1: (None, None, 0, None, None)      [JF < 0 up; t<0 down]
    c₀=−2: (None, None, 0, None, None)      [dead-dead]

Up-columns == NFM_TAB up-columns at c₀ ∈ {2, 0} (3/16, 5/12;
1/48, 1/12) — (L1). FIRING ORDERS (the design's central census):
dm/dt = (2t+c₀)/3 at t=0+: c₀=2: 2/3 ≠ 0 ⟹ FIRST-ORDER firing
up; c₀=0: 0 ⟹ m = t²/3, m/t² = 1/3: SILENT at depth 1 (the
RIGID-GAP flavor, the first in-class HOSTED single-point
second-order node). The ratio tables: c₀=2: |m|/|t| = (t+2)/3 =
(3/4, 5/6) — INCREASING in t (the +t/3 correction): the
monotonicity signature is NOT order-equivalent in general (the
limit is 2/3 ≠ 0: first-order); c₀=0: (t/3) = (1/12, 1/6) —
increasing, limit 0: the → 0 signature, SILENT. [DATED
CONVENTION NOTE: the addendum/machine firing DEFINITION is
"first-order one-sided departure from m(0) OR unbounded relative
slope"; the ratio-decreases-in-|t| signature belongs to the
JUMP divergence and happens to fit negative-correction
first-order cases; the {B,F} c₀=2 up cell is the in-family
counterexample to reading it as the first-order test — verdicts
here are drawn from the exact closed forms, with the ratio
tables as corroboration.]

Dims: region = [JF/2, JF] (A ≥ 0; G = 2−2t > 0 on the grid):
(None, None, 0, 1, 1) at c₀ ∈ {2, 0}; (None, None, 0, None,
None) at c₀ ∈ {−1, −2} — == the NFDIM rows at all four c₀ (L1).

### 1.3 The pin-set coincidences (the child anchors)

The lemma's child on {B,G} = stack A: the 3×3 solve {A,B,G}:
x₁ = x₂, x₃ = −t, 2x₁ = −4+J ⟹ **(J/2−2, J/2−2, −t) == the
LEAF_G builder point** (probe 22/27) — the pin-set coincidence
{B,G}+A = LEAF_G. Likewise {B,F}+A = LEAF_F: {A,B,F} ⟹ x₁ = x₂,
x₃ = t−2, x₁ = JF/2−2: **(JF/2−2, JF/2−2, t−2) == the LEAF_F
builder point.**

The child margins (k=0: kept-min at the pinned point, NO domain
kill): LEAF_G: m₁ = min(2−2t, J/2, 2−t, 4−J/2, 2+t) = J/2 on the
grid (|J/2| ≤ 9/8 < 2−2t·limits…; verified cell-wise) — ==
LGM_TAB all 20 cells; LEAF_F: m₁ = min(2−2t, JF/2, t, 4−JF/2,
4−t) = min(JF/2, t) on the grid — == LFM_TAB all 20 cells. The
θ₀ censuses: LEAF_G drops {x1+2, x2+2}, kept-min c = 2; LEAF_F
drops {x1+2, x2+2, x3+2}, kept-min c = 2 — the lemma's constant
c = 2 at both children.

The DEPTH-2 firing columns (|m₁−2|/|t|, TS order):
LEAF_G: c₀=0: (21/4, 73/8, 57/8, 13/4) [== P27-12]; c₀=2:
(25/4, 81/8, 49/8, 9/4); c₀=−1: (19/4, 69/8, 61/8, 15/4);
c₀=−2: (17/4, 65/8, 65/8, 17/4) [== P27-9]. LEAF_F: c₀=0:
(5, 9, 63/8, 15/4) [NEW — the quiet {B,F} node's child fires
BOTH sides at c₀=0, the load-bearing depth-2 cell]; c₀=2: (5, 9,
7, 3); c₀=−1: (5, 9, 67/8, 17/4); c₀=−2: (5, 9, 71/8, 19/4)
[== P27-13]. All diverge per side (the |t|=1/4 ratio strictly
exceeds the |t|=1/2 ratio, same side).

### 1.4 The six-pair θ₀ table (addendum 18 Part C(c), machine form)

θ₀-forms A₀ = x₁−x₂, B₀ = −x₁−x₂−4, F₀ = x₃+2, G₀ = −x₃; the
machine census per pair: cross3 (nonsingularity), the slice line,
the box intersection (interval type: segment/point/empty), the
LINE-LEVEL dropped-set (slacks ≡ 0 on the whole θ₀-slice —
NOT the point-level zero-set of P27-11):

    {A,B}: cross3 (0,0,−2); line {x1=x2=−2, x3=s}; segment;
           dropped {x1+2, x2+2} (edge-hosted).
    {A,F}: cross3 (−1,−1,0); line {x1=x2=s, x3=−2}; segment;
           dropped {x3+2} (face-hosted).
    {A,G}: cross3 (1,1,0); line {x1=x2=s, x3=0}; segment;
           dropped ∅ (NOT-hosted — the probe-27 specimen N_G).
    {B,F}: cross3 (−1,1,0); line {x1+x2=−4, x3=−2}; box
           intersection the SINGLE point (−2,−2,−2); dropped
           {x3+2} (face-hosted; the point-level zero-set is
           {x1+2,x2+2,x3+2} — P27-11 — the line-level census is
           the addendum-18 distinction).
    {B,G}: cross3 (1,−1,0); line {x1+x2=−4, x3=0}; box
           intersection the SINGLE point (−2,−2,0); dropped ∅
           (NOT-hosted — the NEW registration, the erratum
           geometry in-class).
    {F,G}: cross3 (0,0,0) (∇F₀ = −∇G₀); the slice is EMPTY
           (F₀+G₀ ≡ 2 ≠ 0) — degenerate, excluded.

The exit census at the two touch points (the (C)-case geometry):
{B,G} touch (−2,−2,0), direction (1,−1,0): the forward ray
exits through the x₂+2 wall (x₂ < −2 for s > 0), the backward
ray through x₁+2 — TWO DIFFERENT closing walls with OPPOSITE
restricted slopes (+1, −1). {B,F} touch (−2,−2,−2), direction
(−1,1,0): forward exits x₁+2, backward x₂+2 — same structure;
the third vanishing slack x₃+2 is HOSTED (≡ 0 on the slice, does
not close). The active censuses: at (−2,−2,0): (A,B,G,F) =
(0,0,0,2), walls (0,0,2,4,4,2); at (−2,−2,−2): (A,B,F,G) =
(0,0,0,2), walls (0,0,0,4,4,4).

## 2. Pass 2 — the independent re-derivation (columnar)

Redone from the frozen forms, coordinate-wise, arranging the
algebra differently (solutions substituted back into the raw
entries rather than the builder restrictions):

- {B,G}: substitute x₃ = −t and x₂ = −x₁−4+J into the RAW forms:
  A = x₁−x₂ = 2x₁+4−J; with p = x₁+2: A = 2p−J ✓ (slope 2, zero
  at p = J/2 — the bracketing LEFT end of the region [J/2,J] ✓);
  F = (−t)+2−t = 2−2t ✓; x2+2 = −x₁−2+J = J−p ✓; 2−x₂ =
  6−J+x₁ = 4−J+p ✓. The tent: max-min at the A/x2+2 tie: 3p =
  2J ⟹ p* = 2J/3, A(p*) = J/3 ✓; end evals: A(0) = −J < 0,
  A(J) = J ∧ x2+2(J) = 0 ⟹ ≤ 0 ✓.
- {B,F}: x₃ = t−2, x₂ = −x₁−4+JF: A = 2p−JF ✓; G = −(t−2)−t =
  2−2t ✓; x3+2 = t ✓ (the hosted slack, linear in t — the
  c₀-free first-order window driver); tent p* = 2JF/3, value
  JF/3 ✓; the caps census re-evaluated cell-wise: the binding
  comparison is x3+2 = t vs JF/3: at (2, 1/4): 1/4 vs 3/16 ✓;
  at (2, 1/2): 1/2 vs 5/12 ✓; at (0, 1/4): 1/4 vs 1/48 ✓ — the
  tent survives everywhere ✓.
- The child solves re-done by elimination (not Cramer): from A:
  x₂ = x₁; B: 2x₁ = −4+t(x₃+2)+c₀t; G: x₃ = −t ⟹ 2x₁ = −4+J
  ⟹ x₁ = J/2−2 ✓; F-variant: x₃ = t−2 ⟹ 2x₁ = −4+t²+c₀t ⟹
  x₁ = JF/2−2 ✓.
- The frozen-anchor verification (ALL 40 LEAF cells read from
  the probe-22 tables and reproduced by the formulas m₁ =
  J/2 resp. min(JF/2, t)): 20/20 LGM + 20/20 LFM ✓ — including
  the pass-2 correction: the scratch evaluation
  min(9/32, 1/4) at (c₀=2, t=1/4) initially mis-read as 9/32;
  the frozen LFM_TAB[2] = (…, 1/4, …) corrected it (min = t =
  1/4). The slip never entered a registered table (the LFM
  cells are ANCHORS here, not predictions) — recorded as a
  dated pass-2 note, NOT a design-catch (the probe-27
  precedent: anchor-caught scratch slips are notes;
  registration-corrupting slips are catches). Tally stays
  TWENTY-TWO.
- The dims rows re-derived from the region intervals
  ([J/2, J] resp. [JF/2, JF]) and matched against NGDIM/NFDIM
  row-by-row (the L1 law) ✓ 4+4.

## 3. Pass 3 — the convention audit (pre-registration)

1. DROP CONVENTION: drop iff coeffs ≡ 0 ∧ const ≡ 0 on the
   per-t slice. {B,G}: no drops at any grid cell (incl. t=0:
   x2+2 = (−1,)+0 survives — NOT hosted) ✓. {B,F}: x3+2 = t
   drops EXACTLY at t=0 (const 0) — the hosted census ✓. The
   pins B, G (resp. B, F) are excluded from the entry lists by
   construction (the probe-27 builder convention) ✓.
2. DOMAIN: constant wall < 0 ⟹ None — exercised by {B,F} down
   (x3+2 = t < 0) at every c₀ ✓. lo > hi ⟹ None — exercised by
   both nodes on the J<0/JF<0 sides ✓. k=0: NO domain kill (the
   child margins at out-of-box pinned points are still defined:
   LEAF_G down cells have a = J/2 < 0, margin −5/8 etc. ✓ ==
   the frozen tables) ✓.
3. MARGIN candidates: the k=1 engine takes the domain ends +
   ALL in-domain pairwise crossings — the hand census of the
   non-attaining crossings (§1.1/§1.2) is a verification aid,
   not relied upon: the engine max is exact regardless ✓.
4. FIRING VERDICTS from the exact closed forms (the DATED
   CONVENTION NOTE of §1.2): first-order ⟺ dm/dt(0±) ≠ 0;
   quiet ⟺ m = O(t²) with m/t² ≠ 0; the ratio tables registered
   as corroboration with the monotonicity caveat at {B,F} c₀=2
   up. Jump firings (the children): the 1/|t| divergence
   signature, ratio(1/4) > ratio(1/2) per side ✓.
5. OFF-WALK SCOPE: {B,G}/{B,F} are CLASS-level k=1 nodes (no
   registered walk parent: their parents would be the
   unregistered pin-{B}/pin-{G}/pin-{F} k=2 nodes). The engine
   conventions apply verbatim; the probe claims nothing about
   walk-tree coverage — only the class-level census +
   corroboration of the addendum-18 (C)-case analysis ✓.
6. θ₀-ONLY anchors: the six-pair table is c₀-free (t=0 forms) —
   checked once, not per c₀ (the addendum census is θ₀-level;
   the moving-slice behavior is covered by the node tables) ✓.

## 4. The pre-registered law list (P28-1 … P28-8)

Check counts in brackets. TS = (−1/2, −1/4, 0, 1/4, 1/2);
tables quoted TS-ordered.

P28-1 THE SIX-PAIR θ₀ TABLE: cross3 == the six registered
      vectors ((0,0,−2), (−1,−1,0), (1,1,0), (−1,1,0),
      (1,−1,0), (0,0,0)) [6]; the slice lines + box
      intersections: {A,B}/{A,F}/{A,G} segments of positive
      length, {B,F} the point (−2,−2,−2), {B,G} the point
      (−2,−2,0), {F,G} EMPTY [8]; the line-level dropped-sets:
      {x1+2,x2+2} / {x3+2} / ∅ / {x3+2} / ∅ / n-a [5]; the
      point-level zero-sets at the two touches (the P27-11
      census: {B,F} → {x1+2,x2+2,x3+2}; {B,G} → {x1+2,x2+2})
      [2]; the exit censuses (two different walls, opposite
      slopes, the hosted x3+2 never an exit wall) [7]; the
      active censuses [4]. [32]

P28-2 THE {B,G} TABLE: dims == (None,None,0,1,1) at
      c₀ ∈ {2,−1,0}, (None,None,0,None,None) at c₀=−2 [20] ∧ ==
      the frozen NGDIM rows (L1) [4]; margins == the table of
      §1.1 [20]; the domain == (0,J) at the six alive cells +
      (0,0) at θ₀ [7]; the tent: p* == 2J/3 ∈ dom [6] ∧
      min-at-p* == J/3 == m [6] at the six alive cells; the
      up-column == NGM_TAB (L1) [6]; the firing verdicts:
      first-order up at c₀ ∈ {2,−1,0} with slopes 4/3, 1/3,
      2/3, ratios (5/4,7/6), (1/4,1/6), (7/12,1/2) ==
      (2+c₀−t)/3 [6] decreasing [3]; down None at all four c₀
      (the annihilation census) [4]. [82]

P28-3 THE {B,F} TABLE: dims == the §1.2 rows [20] ∧ == the
      frozen NFDIM rows (L1) [4]; margins == the §1.2 table
      [20]; the domain == (0,JF) [4] ∧ p* == 2JF/3 ∈ dom [4] ∧
      min-at-p* == JF/3 == m [4] at the four alive cells; the
      up-column == NFM_TAB at c₀ ∈ {2,0} (L1) [4]; the ORDER
      CENSUS: c₀=0 up m == t²/3 [2], m/t² == 1/3 [2], ratios
      (1/12, 1/6) == t/3 [2], increasing [1], the QUIET flag
      [1]; c₀=2 up: m == (t²+2t)/3 [2], ratios (3/4, 5/6) ==
      (t+2)/3 [2], INCREASING [1], the FIRST-ORDER flag (the
      dated convention note: verdict from the closed form) [1];
      the dead-dead census: JF<0 at the four up cells [4] + row
      flags [2]. [80]

P28-4 THE (H0)/(H1) CENSUS: both nodes dim-0 at θ₀ with flips
      at every c₀ cell [8]; the defined-margin sides: {B,G}
      up-only (c₀ ≠ −2) / none (c₀=−2); {B,F} up-only
      (c₀ ∈ {2,0}) / none else [8]; the double-annihilation
      realizations: {B,G} c₀=−2, {B,F} c₀ ∈ {−1,−2} [3]. [19]

P28-5 THE PIN-SET COINCIDENCES: the fresh 3×3 solves == the
      LEAF builder points at all 20 cells each [40]; the child
      margins == LGM_TAB/LFM_TAB at all 20 each [40]; the θ₀
      drop censuses + kept-min c == 2 both children [4]; the
      child dims == LGDIM/LFDIM at all 20 each [40]. [124]

P28-6 THE DEPTH-2 FIRING COLUMNS: the ratio tables |m₁−2|/|t|
      for LEAF_G (4 c₀ × 4 t) [16] and LEAF_F [16] == the §1.3
      values; the per-side divergence flags (ratio(1/4) >
      ratio(1/2)) [16]; the LOAD-BEARING cells: {B,F} c₀=0 up
      (the quiet node's child fires — NEW), {B,G} c₀=−2, {B,F}
      c₀ ∈ {−1,−2} (the dead-dead nodes' children fire) [4].
      [52]

P28-7 THE FLAVOR-SPLIT LAW (L2): κ == −b_λ·b_e*/(b_λ−b_e*) ==
      2/3 both nodes [2]; m == κ·gap at all ten alive cells
      ({B,G}: (2/3)·(J/2); {B,F}: (2/3)·(JF/2)) [10]; the gap
      orders: {B,G} c₀=0 gap/|t| == (2−t)/2 ≠ 0 [2], {B,F}
      gap/t² == 1/2 (the rigid t²/2) [2]; the verdict pair at
      c₀=0: {B,G} FIRES depth 1 (slope 2/3), {B,F} QUIET depth
      1 + child fires depth 2 [2]. [18]

P28-8 THE CONVENTION NOTES (registered as checked facts): the
      {B,F} c₀=2 up increasing-ratio cell with nonzero limit
      (the monotonicity-signature caveat: increasing ∧
      ratio(1/4) == 3/4 ≥ 1/2) [1]; the {B,F} hosted drop at
      t=0 only (dropped == {x3+2} at θ₀, ∅ at t=1/4) [2]; the
      k=0 no-domain-kill exercised by the down-cell child
      margins (point out-of-box ∧ margin defined) [2]. [5]

Total pre-registered checks: 412.

[DATED PRE-REGISTRATION NOTE (2026-11-19, pre-run): the §4
counts above are the FINAL pre-registration, reconciled to
the implemented probe at registration time (the pass-1/2
draft counts were provisional; the reconciliation happened
BEFORE the registration header of
math/m007_sidefree_probe28.py was finalized and BEFORE any
run — the probe docstring law list and the counts here now
agree cell-for-cell). The independent second hand E44 (the
background subagent) RETURNED LIVE pre-run: 15/15 PASS on
the design tables (the builders, domains, all margin/dims
rows, the tent identities + caps, the child solves + all 40
child-margin cells — including the same 9/32-vs-1/4 min
subtlety at (c₀=2, t=1/4) — the firing ratios, and the
six-pair census); the second consecutive live return after
the eight consecutive silent deaths E34–E42.]

## 5. What this unit CLAIMS (and does not claim)

CLAIMS: the addendum-18 Part C(c)/(d) DERIVED-HAND items become
MACHINE registrations (the six-pair hostedness table at line
level; the {B,G}/{B,F} margins/dims/annihilation censuses; the
pin-set coincidences; the depth-2 firing columns); the two
design-time laws (L1 the mirror law, L2 the flavor split) are
registered with the c₀-map evidence; the (λ7) order note and the
addendum-18 step-(3) tent identity m = κg are corroborated on
the two (C)-flavor nodes.

DOES NOT CLAIM: no new mathematics is proved (the lemma is
PROVED in addendum 18; this probe corroborates); no walk-tree
coverage claim (the nodes are off-walk class-level nodes); no
new family (D4 frozen); the class-extension census item (the
no-annihilation single-point slice) stays QUEUED; the (r1)/(r2)
residues untouched.
