# M007 probe 31 — DESIGN DRAFT (the (r3) pinned-inert leaf unit, (λ30))

Status: DESIGN (passes 1–2 complete; registration after the
second hand; NO machine run before registration). Date:
2026-11-19.

[POST-SECOND-HAND STATUS (2026-11-19, appended): the E48
second hand (the background subagent launch on this draft's
tables) returned LIVE — the first live return after the
three consecutive silent deaths E45–E47 — and PASSED all
six tables and all three claims (a)–(c), with four
additional observations consistent with the draft (the
mirror law's TWO mechanisms: c0=0 via F=−t with x3+2
dropped vs c0=−2 via G=−t; the down-side death census —
never via F or G; the θ₀ dropped-set growth exactly at the
registered cells; the L_B c0=−1 row the ONLY dim flip
through θ₀ among the twelve rows). The main-agent fallback
(math/e48_recompute.py, fresh x-space Cramer code, disjoint
from the probe builders) 268/268 ALL PASS — including the
parent {A,E1} anchors (the c0=0-up 7/20 cell re-verified
independently) and the pinned-inert censuses. NO
design-catch against the draft (the pass-2 L_G down-margin
slips were caught PRE-draft; the tally stays TWENTY-THREE
per the (λ28) precedent). The second-hand condition is
satisfied TWICE (E48 live + the fallback); the registered
probe-31 run follows.]

## 0. The question and the answer

The (λ24) Part D residue (r3), as localized by (λ26) Part B
and queued by (λ26)/(λ28)/(λ29): in the T1-assembly route
(iii) — a box-wall-hosted k = 1 child C with V = t_C(θ₀) = 0,
quiet on a side — the route passes to the LEAF TRICHOTOMY
(Lemma λ/(λ4) at d = 2; the (λ15)(c2) vertex variant at
d = 3): the leaf's θ₀ value is its kept-min (the
co-vanishing entries dropped, value-based at k = 0) and the
side re-binding forces the W-jump UNLESS PINNED-INERT — the
θ₀-co-vanishing entries' values at the moving leaf point
vanish IDENTICALLY, no re-binding ever opens. (λ24): "(r3)
the pinned-inert leaf itself" — no machine specimen; (λ26)
Part B: it can sit only on a NON-flip side, where no firing
is demanded.

THE ANSWER (this unit): REALIZED, in TWO flavors, both
machine-realizable in the (λ29) extension families, + a
structural reduction showing pinned-inert is a COORDINATE-
PINNING / CHANNEL-CLOSURE phenomenon decided by one STATIC
comparison, + the localization CONFIRMED (both quiet
specimens sit under non-flip parents; every firing
pinned-inert row sits under a parent that already fired at
depth 1). The residue DISSOLVES as an assembly threat.

  SPECIMEN A (the canonical route-(iii) flavor; the
    all-quiet chain): D7-{A,B,F} at c₀ = 0. The leaf point
    is the FIXED box vertex (−2,−2,−2); the θ₀-co-vanishing
    set {x1+2, x2+2, x3+2} is ≡ 0 at the point at EVERY t
    (all three IDENTICALLY — strict pinned-inert); the only
    moving kept entry is the matrix entry G (m = 2−t, finite
    slope); the parent {B,F} child is the FROZEN point
    (dims (0,0,0,0,0), m ≡ 0 = V — stay-hosted, V = 0,
    quiet both sides). NO node in the chain fires, and NO
    node needs to (no flip anywhere). These rows are ALREADY
    machine-registered (probe 30 P30-2/P30-3, the (r1)
    story); this unit adds the pinned-inert READING (the
    co-vanishing census + the all-quiet chain composite).

  SPECIMEN B (the vacuous-pin flavor; the constant-point
    attainer coincidence): D8-{A,E1,B} at c₀ = −1 — a NEW
    registration (the (λ29) scope explicitly left the D8
    walk beyond {A,E1} untouched). The leaf pins the
    θ₀-slice-vacuous entry B; the pin solve t·(w+c₀) = 0
    forces w = −c₀ T-INDEPENDENTLY: the leaf point
    (−2,−2,−2−c₀) = (−2,−2,−1) is CONSTANT and COINCIDES
    with the parent's θ₀ attainer (w* = 1); the θ₀-co-
    vanishing set {x1+2, x2+2, B} is ≡ 0 at the point on
    BOTH sides (the walls by the (λ29) FIXED-SET corollary
    B1; B by the pin); m = min(1−t, 1−t, 1, 3, 4, 4):
    quiet. The parent {A,E1} at c₀ = −1 has constant dim
    (1,1,1,1,1) — non-flip — and fires its own registered
    W-jump at depth 1: the leaf is the never-needed backstop.

## 1. The specimens' settings (machine conventions)

D8 := D4 + E1 = x1+2 (t-free, wall-aligned): A = x1−x2,
B = −x1−x2−4+t(x3+2)+c0·t, F = x3+2−t, G = −x3−t; box
[−2,2]³; walls x_i+2, 2−x_i. The {A,E1} child (registered,
probe 30 P30-4): slice = the FIXED box edge {(−2,−2,x3)},
w := x3+2 ∈ [0,4]; forms B = t(w+c0), F = w−t, G = 2−w−t,
x1+2 ≡ x2+2 ≡ 0 (BOTH stay-hosted — the fixed-set
corollary), 2−x1 = 2−x2 = 4, x3+2 = w, 2−x3 = 4−w; domain
[0,4] FIXED; θ₀: B ≡ 0 dropped (the matrix vacuity), region
[0,2], V = 1 at w* = 1.

D7 := D4 with F's driver removed (F = x3+2, t-free). The
{B,F} child (registered, probe 30 P30-2): slice {x3 = −2} ∩
{x1+x2 = −4+J}, J := c0·t; hosted by x3+2 at ALL t; at
c₀ = 0: J = 0, domain [0,0], region {0} = the point
(−2,−2,−2), kept-min 0: V = 0, dims (0,0,0,0,0), margins
(0,0,0,0,0) — the FROZEN point. The {A,B,F} leaf
(registered, P30-3): pins A, B, F; the point
(−2+c0·t/2, −2+c0·t/2, −2); at c₀ = 0 the FIXED vertex;
k = 0 entries: G = 2−t, x1+2 = x2+2 = c0·t/2 (dropped iff
0 — at c₀ = 0 dropped at every t), x3+2 = 0 dropped,
2−x1 = 2−x2 = 4−c0·t/2, 2−x3 = 4; m = min(2−t, c0·t/2,
4−c0·t/2, 4) with the c0·t/2 term dropped at c₀ = 0.

Grid: TS = (−1/2, −1/4, 0, 1/4, 1/2); C0S = (2, 0, −1, −2).
The k = 0 drop rule is VALUE-BASED (dropped iff the value at
the point is 0); firing verdicts from the exact closed forms
(the (λ27) convention); the k = 1 margin = the max over the
REGION (the dated (λ29) clarification), empty region ⟹ None.

[DATED CONVENTION NOTE (2026-11-19, pre-registration) — the
DEGENERATE-PIN FALLBACK at k = 0: when a leaf's third pin is
line-level ≡ 0 on the parent's θ₀ slice (rank 2 at t = 0:
the {A,E1,B} case), the leaf's θ₀ node IS the parent's θ₀
node (the pin is a no-op there: the slice, the entry list,
and the region coincide — B is dropped from the parent's
list at θ₀ and pinned out of the leaf's list, the same
effective list). The leaf's θ₀ cells therefore register
the PARENT's θ₀ values: dim 1, margin V = 1 (c₀-INDEPENDENT
— the walls are t-free and B ≡ 0 at t = 0 for every c₀; the
registered parent rows anchor this: dims θ₀-cell 1 and
margins θ₀-cell 1 at all four c₀). This is the first
registration of a leaf with dim 1 at θ₀; the fallback is
exact, not approximate.]

## 2. The D8 depth-2 leaf census (the {A,E1} subtree at
depth 2; twice-hand — see §5 for the pass-2 catches)

### 2.1 The three leaves and their pin solves

  L_B = {A,E1,B}: B = t(w+c0) = 0 ⟹ w = −c0 at t ≠ 0
        (T-INDEPENDENT); DEGENERATE at θ₀ (the gradients
        (1,−1,0), (1,0,0), (−1,−1,0) are rank 2) ⟹ the
        fallback. Point p(t) = (−2,−2,−2−c0), CONSTANT.
        Kept values at p (t ≠ 0): F = −c0−t, G = 2+c0−t,
        x3+2 = −c0 (dropped iff c0 = 0), 2−x3 = 4+c0,
        2−x1 = 2−x2 = 4; x1+2 = x2+2 = 0 dropped.
  L_F = {A,E1,F}: F = w−t = 0 ⟹ w = t (ALL t; rank 3 —
        genuine at θ₀: p(0) = (−2,−2,−2) the VERTEX).
        Point p(t) = (−2,−2,−2+t), MOVING up the edge.
        Kept: B = t(t+c0), G = 2−2t, x3+2 = t, 2−x3 = 4−t,
        4, 4; θ₀ dropped-set {x1+2, x2+2, x3+2, B}, kept-min
        β* = 2, dim 0.
  L_G = {A,E1,G}: G = 2−w−t = 0 ⟹ w = 2−t (ALL t; rank 3 —
        genuine at θ₀: p(0) = (−2,−2,0) the EDGE END).
        Point p(t) = (−2,−2,−t), MOVING. Kept: B = t(2−t+c0),
        F = 2−2t, x3+2 = 2−t, 2−x3 = 2+t, 4, 4; θ₀
        dropped-set {x1+2, x2+2, B}, kept-min β* = 2, dim 0.

### 2.2 L_B — the four-row census (dims; margins)

  c0= 2: dims (None, None, 1, None, None);
         margins (−2, −2, 1, −9/4, −5/2)
    [w = −2: the point (−2,−2,−4) is OUT OF BOX (x3+2 = −2
     kept negative ⟹ None); m = min(−2−t, 4−t, −2, 6, 4, 4)
     = −2−t up / −2 down — the constant out-of-box floor.]
  c0= 0: dims (0, 0, 1, None, None);
         margins (1/2, 1/4, 1, −1/4, −1/2)
    [w = 0: x3+2 ≡ 0 dropped; up: F = −t < 0 ⟹ the sign-flip
     death; down: m = |t| — the W-jump 1 → |t|.]
  c0=−1: dims (0, 0, 1, 0, 0);
         margins (1, 1, 1, 3/4, 1/2)
    [w = 1 = w*: THE ATTAINER COINCIDENCE — QUIET both
     sides: m = min(1−t, 1−t, 1, 3, 4, 4) = min(1−t, 1);
     the dim flips 1 ↔ 0 at θ₀ (the fallback) with the
     margin CONTINUOUS — the QUIET DIM FLIP, the
     degenerate-pin signature. NO FIRING.]
  c0=−2: dims (0, 0, 1, None, None);
         margins (1/2, 1/4, 1, −1/4, −1/2)
    [w = 2: the mirror of c₀ = 0 (up: G = −t < 0 ⟹ death;
     down: m = |t| — the W-jump). ROW-IDENTICAL to c₀ = 0
    — THE MIRROR LAW: the tent's F/G symmetry about w* = 1
    maps (c0, t) ↔ (−2−c0... here (0,·) ↔ (−2,·)).]

CLOSED FORM (t ≠ 0): m = min(−c0, −c0−t, 2+c0−t, 4+c0, 4)
with the value-based drops (x3+2 at c0 = 0; F at t = −c0; G
at t = 2+c0 — the last two never on the grid except F at
(c0,t) = (0,0), the θ₀ cell itself).

VERDICTS: quiet IFF c0 = −1 (both sides, finite slopes 1
and 0); c0 ∈ {0,−2}: the down-side W-jump (1 → |t|) + the
up-side sign-flip death; c0 = 2: the out-of-box death both
sides (the jump 1 → −2−t / −2).

### 2.3 L_F — the four-row census

  c0= 2: dims (None, None, 0, 0, 0);
         margins (−3/4, −7/16, 2, 1/4, 1/2)
  c0= 0: dims (None, None, 0, 0, 0);
         margins (−1/2, −1/4, 2, 1/16, 1/4)
  c0=−1: dims (None, None, 0, None, None);
         margins (−1/2, −1/4, 2, −3/16, −1/4)
  c0=−2: dims (None, None, 0, None, None);
         margins (−1/2, −1/4, 2, −7/16, −3/4)

  [Down-side ALWAYS dead: the point w = t < 0 exits the box
   (x3+2 = t < 0) — the box-exit floor m = min(t(t+c0), t):
   at c0 = 2 the B-value t(t+2) < t binds (−7/16, −3/4); at
   c0 ∈ {0,−1,−2} the floor t binds (−1/4, −1/2) — the
   (λ18) vertex-exit flavor, c0-INDEPENDENT. Up-side: the
   W-jump β* = 2 → O(t) at c0 ∈ {2, 0} — m = min(t(t+c0),
   t, 2−2t): at c0 = 2 the wall x3+2 = t binds (m = t); at
   c0 = 0 the B-vacuity binds with m = t² — the SECOND-
   ORDER rigid flavor (the (λ22) jet); at c0 ∈ {−1,−2} the
   B sign t(t+c0) < 0 kills the point (the B-sign death).]

### 2.4 L_G — the four-row census

  c0= 2: dims (None, None, 0, 0, 0);
         margins (−9/4, −17/16, 2, 15/16, 1)
  c0= 0: dims (None, None, 0, 0, 0);
         margins (−5/4, −9/16, 2, 7/16, 3/4)
  c0=−1: dims (None, None, 0, 0, 0);
         margins (−3/4, −5/16, 2, 3/16, 1/4)
  c0=−2: dims (None, None, 0, None, None);
         margins (−1/4, −1/16, 2, −1/16, −1/4)

  [Down-side ALWAYS dead via the B-SIGN (the point w = 2−t
   > 2 is INSIDE the box for t < 0 — x3 = −t = |t| ∈ (0,1/2]
   — the death is B = t(2−t+c0) < 0, the sign-flip
   EMPTIES, NOT a box exit): m = B = t(2−t+c0). Up-side: at
   c0 ∈ {2,0,−1} the W-jump β* = 2 → B = t(2−t+c0) = O(t)
   (the B re-binding; at c0 = 2, t = 1/2 the F-driver
   2−2t = 1 caps: m = 1); at c0 = −2: B = t(−t) = −t² < 0 —
   the B-sign death BOTH sides, the margins row EVEN in t
   (B = −t²).]

### 2.5 The pinned-inert channel census (the contrast law)

The θ₀-co-vanishing set of the {A,E1} parent node =
{x1+2, x2+2, B} (registered). At each leaf:

  L_B: x1+2 ≡ x2+2 ≡ 0 at the point (the B1 fixed-set
       inheritance — the walls vanish on the WHOLE slice at
       every t) AND B pinned: BOTH re-binding channels
       CLOSED at every c0 — pinned-inert at ALL FOUR rows.
       The quiet/firing split is decided ENTIRELY by the
       kept-entry channel vs the θ₀ node value (see 2.2).
  L_F: x3+2 = t ≢ 0 (the vertex-coincidence slack of the
       free coordinate RE-BINDS as the point moves) AND
       B = t(t+c0) ≢ 0 (the vacuity re-binds): BOTH channels
       LIVE — fires at every side-cell.
  L_G: B = t(2−t+c0) ≢ 0 re-binds (x3+2 = 2−t is a KEPT
       moving entry, not co-vanishing at θ₀): the B channel
       LIVE — fires at every side-cell.

So pinned-inertness is NOT generic at the depth-2 leaves —
it is the B-PIN (closing the vacuity channel) + the fixed-set
edge (closing the hosting channels) that produce it; the
L_F/L_G rows are the ordinary re-binding backstops.

## 3. The laws (hand, PROVED — the addendum-21 registration)

### 3.1 LAW P1 (the fixed-wall pin law)

At a k = 0 leaf, a box-wall slack s (gradient constant,
nonzero) with s(p(0)) = 0 satisfies s(p(t)) ≡ 0 on a side
iff the corresponding coordinate of p(t) is CONSTANT at the
wall value. Hence pinned-inertness in the wall slacks IS
coordinate pinning; if the leaf's θ₀ point is a box vertex
and ALL its wall slacks stay ≡ 0, then p(t) ≡ p(0) — the
leaf point is FULLY FIXED, and the only moving entries are
the kept matrix entries' t-drivers (Specimen A: m = 2−t).
PROOF: s is affine with ∇s ≠ 0; s(p(t)) ≡ 0 is a linear
equation on the coordinate. For the vertex case the three
slacks (one per coordinate, at the corner signs) pin all
three coordinates. ∎

### 3.2 LAW P2 (the fixed-set inheritance)

On a stay-hosted child covered by the (λ29) fixed-set
corollary B1 (L_t = the FIXED box edge E for all small |t|),
the hosting slacks are ≡ 0 on the ENTIRE slice at every t —
so at EVERY descendant leaf point, both signs, the
hosting-slack re-binding channel is CLOSED WHOLESALE. The
leaf's remaining departure channels: (a) the non-hosting
co-vanishing entries (θ₀-slice vacuities not pinned;
vertex-coincidence slacks of the free coordinate), (b) the
kept entries' own motion (t-drivers; sign crossings).
PROOF: immediate from B1 (the slacks vanish identically on
L_t; the leaf points lie on L_t). ∎

### 3.3 LAW P3 (the constant-point attainer dichotomy)

If the leaf's pin solve yields a T-INDEPENDENT point z0 (the
vacuous-driver solve: the pin equation t·(w+c0) = 0 forces
w = −c0 at every t ≠ 0), the leaf's side margins are the
STATIC kept-list evaluation at z0 perturbed only by the
kept t-drivers (O(t)); the θ₀ node value is (i) the leaf's
own kept-min β* (genuine rank-3 pins at θ₀) or (ii) the
parent's V (the degenerate-pin fallback). The leaf is QUIET
iff the static evaluation at z0 meets the θ₀ node value
continuously — in the fallback case IFF z0 is a θ₀-ATTAINER
of the parent: L_B at c0 = −1 (z0 = w* = 1, the evaluation
1 = V); at the tent ends (c0 ∈ {0,−2}: the evaluation
collapses to |t| or dies) or out of the box (c0 = 2) the
leaf DEPARTS — the W-jump/death backstop. [The
pinned-inert ≠ quiet refinement of Lemma λ case (3): the
lemma's "m(t) ≡ β* — quiet" presumes the kept margin static
and the θ₀ value the leaf's own; with moving kept matrix
entries (F, G carry −t drivers) and the attainer
displacement, the pinned-inert leaf still fires through the
kept-entry channel — machine: the L_B four-row census,
quiet ONLY at the attainer coincidence.] PROOF: the point
and the walls are t-free (P1/P2); every kept entry's value
is (static) + (its t-driver)·(1); the comparison of two
explicit one-variable lists. ∎

### 3.4 LAW P4 (the localization confirmed)

BOTH quiet pinned-inert specimens sit under NON-FLIP
parents: Specimen A's parent {B,F} at c0 = 0 is the FROZEN
point (dims (0,0,0,0,0) — no flip, no death); Specimen B's
parent {A,E1} at c0 = −1 has dims (1,1,1,1,1) — no flip
(and fires its own registered W-jump from V = 1 at depth 1:
the leaf is redundant). The FIRING pinned-inert rows (L_B
c0 ∈ {0,−2,2}) sit under flip/death-side parents — and
those parents ALREADY fired at depth 1 (the registered
(λ29) law: every alive side cell of the stay-hosted child
fires the W-jump from V = 1). One-directional law, machine-
confirmed over the census: QUIET pinned-inert leaf side ⟹
parent non-flip side. The ACTIVE-pin case of the exclusion
is PROVED ((λ26) Part B: all-co-≡ 0 forces dim ≡ 0 on the
interval); the VACUOUS-pin case is covered in-class by the
(λ29) route corollary (every stay-hosted flip side fires at
depth 1, so a quiet leaf hides nothing). NO general claim
beyond the registered class — the (r3) residue dissolves as
an assembly threat WITHIN the studied scope.

### 3.5 The verdict

(r3) CLOSED as REALIZED (two flavors: the canonical
route-(iii) frozen-vertex leaf D7-{A,B,F} c0 = 0 — the
all-quiet chain, the registered rows re-read; the
vacuous-pin constant-point leaf D8-{A,E1,B} c0 = −1 — the
new registration, the quiet dim flip) + REDUCED (P1: fixed-
wall pinned-inert = coordinate pinning, the vertex case
fully fixed; P2: the B1 inheritance closes the hosting
channels wholesale on the fixed-set edge; P3: the
quiet/firing split = the static attainer coincidence — a
d = 1 static comparison; pinned-inert ≠ quiet in general —
the kept-entry channel) + LOCALIZED (P4: the quiet specimens
under non-flip parents; the firing rows under already-
fired parents; the (λ26) Part B exclusion's assembly
instance confirmed on the machine).

## 4. Conventions and the count plan

Machine conventions: as §1 (the value-based k = 0 drop; the
region-window k = 1 margin for the parent anchors; the
degenerate-pin fallback DATED note above; exact Fractions;
no randomness). Firing verdicts from the exact closed forms
(§2.2–§2.4), the margin/dim rows corroborating.

Planned check blocks (the exact count to be RECOMPUTED from
the code at write time — the probe-29/30 process
observation):

  P31-1  Specimen A: the D7-{A,B,F} c0=0 pinned-inert
         reading + the all-quiet chain (the leaf census, the
         registered-row anchors, the parent {B,F} frozen
         rows, the no-firing composites).
  P31-2  The L_B four-row census (solve, dims, margins, the
         pinned-inert census at every row, the fallback
         cells, the mirror law, the attainer coincidence,
         the closed forms, the verdicts).
  P31-3  The L_F/L_G contrast rows (dims, margins, the
         genuine θ₀ nodes β* = 2, the re-binding contrast
         (B ≢ 0), the 16 departure verdicts).
  P31-4  The localization composite (the parent {A,E1}
         rows recomputed == the registered anchors; the
         per-side flip flags; the implication census
         "quiet leaf side ⟹ parent non-flip side" over all
         24 leaf side-cells; the two load-bearing
         instances).

## 5. Provenance (twice-hand; the dated catches)

PASS 1 (the design derivation) and PASS 2 (an independent
columnar re-derivation of every table) are complete. Pass
2 CAUGHT TWO pass-1 inline slips on the L_G down-side
margins (pre-draft, the (λ28) precedent — recorded, the
tally unchanged at TWENTY-THREE): pass 1 had evaluated
B = t(2−t+c0) at the DOWN grid points with the UP-side
offset (2−t+c0 read as 7/4+c0-family instead of 9/4+c0 at
t = −1/4), producing −9/16/−3/16-family values where the
true down margins are (c0=2): −17/16, −9/4; (c0=0): −9/16,
−5/4; (c0=−1): −5/16, −3/4; (c0=−2): −1/16, −1/4 (B = −t²,
the even row). All §2.4 values are the pass-2 (verified)
ones; the L_B and L_F tables agreed between the passes.

The E48 second hand (ONE background launch on this draft's
tables) + the main-agent fallback (the e47_recompute
pattern: fresh x-space pin-solve code, disjoint from the
probe builders) precede the registered probe-31 run; their
outcomes will be dated here and in the probe header.
