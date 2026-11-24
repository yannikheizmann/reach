# M007 probe 30 — DESIGN DRAFT (the (r1) stay-hosted unit, (λ29))

Status: DESIGN (passes 1–2 complete; registration after the
second hand; NO machine run before registration). Date:
2026-11-19.

[POST-RUN STATUS (2026-11-19, appended): the E47 second
hand returned SILENT; the main-agent fallback
(math/e47_recompute.py, 323/323) satisfied the second-hand
condition and caught the c0=0-up closed-form slip + the
margin-convention gap pre-run (the DATED CORRECTIONS in
§2.3/§3 and §4's count note; the tally's TWENTY-THIRD
design-catch). Probe 30 run 1: ALL PASS 347/347,
first-run clean.]

## 0. The question and the answer

The (λ24) T1 residue (r1), as refined by the (λ26) Part E
queue item (c): a k = 1 child C, wall-hosted at θ₀ (≥ 1 box
slack ≡ 0 on the θ₀-slice), with a FLIP side on which the
hosting slack(s) STAY hosted (s_{σt} ≡ 0 on the side slice:
no window opens, the (c1′) peel route unavailable) —
REALIZABLE in the clean one-parameter d = 3 class? The
(λ24) Part D noted: "(r1) the STAY-HOSTED side (s_{σt} ≡ 0
on the side slice: no window; no machine specimen)".

THE ANSWER (this unit): YES — two minimal class extensions
realize both hostedness flavors, and a structural lemma
shows stay-hosted is necessarily a TWO-SIDED, FIXED-SET
phenomenon:

  D7 := D4 with F's driver removed:  F = x3 + 2  (t-free)
        (A, B, G unchanged; the θ₀-forms IDENTICAL to D4 —
         F₀ = x3+2 either way — so the six-pair θ₀ census
         carries over verbatim; only the F-slices change)
  D8 := D4 + the t-free wall-aligned entry  E1 = x1 + 2
        (A, B, F, G unchanged; the four original θ₀-forms
         untouched; the new pin pair {A, E1} is the unit's
         edge specimen)

  D7 realizes the FACE case: the {B,F} child's slice
      {x3 = −2} ∩ {x1+x2 = −4+J}, J := c0·t — a MOVING line
      inside the FIXED face plane {x3 = −2}: hosted by
      x3+2 for ALL t (stay-hosted). V = t_C(0) = 0 (the
      (r1)∩(r2) overlap, noted honestly).
  D8 realizes the EDGE case: the {A,E1} child's slice =
      the FIXED box edge {x1 = x2 = −2} (param w := x3+2 ∈
      [0,4]): hosted by x1+2 AND x2+2 for ALL t. V = 1 > 0
      — the PURE (r1) case: the (c1′) window route
      genuinely fails, and the fixed-slice reduction must
      carry the firing.

## 1. The STAY-HOSTED LEMMA and the FIXED-SET corollary
(hand, PROVED — the addendum-20 registration)

### 1.1 The lemma (stay-hosted is two-sided)

Let the family be in the clean one-parameter d = 3 class
(entries affine in x, all t-coefficients polynomial of
degree ≤ 2 — the μ1p bound). Let C be a k = 1 child with
pin pair (p1, p2) whose slice line L_t = {p1 = 0} ∩ {p2 = 0}
has rank 2 for all small |t|. Let s be a box slack. If
s ≡ 0 on L_{σt} for all small t of ONE sign σ, then
s ≡ 0 on L_t for all small |t| (BOTH signs).

PROOF. Write the pins p_i(x,t) = g_i(t)·x + c_i(t) with
g_i, c_i polynomial of degree ≤ 2. (a) The direction
d(t) = g_1(t) × g_2(t): each component is a difference of
products of two degree-≤2 coefficients — a polynomial of
degree ≤ 4. L_t ⊆ {s = 0} forces d(t)·∇s = 0, a polynomial
of degree ≤ 4. (b) A particular solution q(t) (Cramer on
any 2×2 minor with nonzero determinant D(t)): each
coordinate a ratio of degree-≤4 polynomials; s(q(t)) = 0
clears to the polynomial identity N(t) − 2D(t) = 0 (the
wall planes are x_i = ±2). Both (a) and the cleared (b)
vanish on the one-sided accumulating sequence {σt}, hence
are identically zero — so both conditions hold wherever
rank 2 holds, i.e., for both signs. ∎

### 1.2 The fixed-set corollary

If TWO INDEPENDENT slacks stay hosted (the edge-hosted
case — the machine situation of (λ24) Part D), then
L_t ⊆ the intersection of the two wall planes = the FIXED
box edge E; with rank 2, L_t = E for all small |t|: the
child is the FIXED-SLICE d = 1 problem — the box segment
E ∩ box FIXED, the entries affine in the edge parameter
with degree-≤2 t-coefficients, the hosting slacks
permanently dropped. If ONE slack stays hosted (the face
case), L_t is a moving line inside the fixed face plane.

### 1.3 The route corollary ((r1) closed)

On a stay-hosted flip side the (c1′) window argument is
genuinely UNAVAILABLE (no peel — that is correct), but the
lemma + corollary reduce the child to the d = 1 fixed-wall
problem: the margin is the μ2p candidate max over the
region interval (the ends + the pairwise tie crossings —
the (r+s = k+1) square-system generator instantiated at
k = 1 on a line, the machinery already PROVED in (λ22) as
the all-k candidate comparison), and the firing verdicts
read off the closed forms. The θ₀-dropped MATRIX entry
that re-enters for t ≠ 0 (the vacuity) supplies the W-jump
stratum — the (λ9b) isolated-vacuity-binding
discontinuity, generalized to all k in (λ22). So the T1
assembly's (r1) route is: FIXED-SLICE REDUCTION + the μ2p
d = 1 candidates + the (λ22) vacuity stratum. The residue
is CLOSED as REALIZED + REDUCED (the specimens below show
every alive cell firing).

## 2. Pass 1 / Pass 2 — the specimen derivations

### 2.1 D7 — the {B,F} FACE child (V = 0)

Slice: F = 0 pins x3 = −2 (in the wall {x3+2 = 0} —
hosted); B = 0 pins x1+x2 = −4+J with J := c0t (B's
t(x3+2) term contributes 0 on the slice). Param
p := x1+2, x2 = J−p−2. Restricted forms:

  A = 2p−J;  G = 2−t (const);  x1+2 = p;  2−x1 = 4−p;
  x2+2 = J−p;  2−x2 = 4−J+p;  x3+2 ≡ 0 (DROPPED —
  stay-hosted);  2−x3 = 4 (const).

Domain: p ∈ [0, 4] ∧ p ≤ J ⟹ [0, J] (None iff J < 0;
|J| ≤ 1 on the grid so min(4, J) = J). Region: A ≥ 0 ⟺
p ≥ J/2 ⟹ [J/2, J] (dim 1 iff J > 0; the point {0} iff
J = 0; None iff J < 0).

THE c0-MAP: c0 = 2 (J = 2t): up alive, down dead; c0 = 0
(J ≡ 0): the FROZEN point every t (no flip at all);
c0 = −1 (J = −t): down alive, up dead; c0 = −2 (J = −2t):
down alive, up dead. The flip sides: c0 ∈ {2, −1, −2}, one
side each — the (H0) flip with the hosting slack STAYING
dropped at every cell.

MARGINS — the uncapped (A, x2+2)-tent at p* = 2J/3, value
J/3 = c0t/3. Caps at p* (grid): G = 2−t ≥ 3/2 > 1/3 ≥ J/3
✓; x1+2 = 2J/3 > J/3 ✓; 2−x2 = 4−J+p ≥ 3 ✓; 2−x3 = 4 ✓;
ends give ≤ 0. So m = c0t/3 at every alive cell: the
FIRST-ORDER departure from V = t_C(0) = 0 (the θ₀ region
is the point (−2,−2,−2): kept-min 0 — A, x1+2, x2+2 all
vanish there).

TABLES (t-ordered −1/2, −1/4, 0, 1/4, 1/2):

  margins:  c0=2:  (None, None, 0, 1/6, 1/3)
            c0=0:  (0, 0, 0, 0, 0)
            c0=−1: (1/6, 1/12, 0, None, None)
            c0=−2: (1/3, 1/6, 0, None, None)
  dims:     c0=2:  (None, None, 0, 1, 1)
            c0=0:  (0, 0, 0, 0, 0)
            c0=−1: (1, 1, 0, None, None)
            c0=−2: (1, 1, 0, None, None)

Firing: m = c0t/3 at all six alive cells — first-order
(slopes 2/3, −1/3, −2/3). V = 0: the (r1)∩(r2) overlap
(honest note: the pure-(r1) specimen is the D8 edge case).

### 2.2 D7 — the {A,B,F} leaf (the depth-2 backstop)

Pins A, B, F: x1 = x2; x3 = −2; x1 = −2+c0t/2. Point
(−2+c0t/2, −2+c0t/2, −2). k=0 entries: G = 2−t;
x1+2 = x2+2 = c0t/2; x3+2 = 0 (dropped); 2−x1 = 2−x2 =
4−c0t/2; 2−x3 = 4. m_leaf = min(2−t, c0t/2, 4−c0t/2, 4).
θ₀: drops {x1+2, x2+2, x3+2}, kept-min 2 (c = 2).

  margins:  c0=2:  (−1/2, −1/4, 2, 1/4, 1/2)   [m = t]
            c0=0:  (5/2, 9/4, 2, 7/4, 3/2)      [m = 2−t]
            c0=−1: (1/4, 1/8, 2, −1/8, −1/4)    [m = −t/2]
            c0=−2: (1/2, 1/4, 2, −1/4, −1/2)    [m = −t]
  dims:     c0=2:  (None, None, 0, 0, 0)
            c0=0:  (0, 0, 0, 0, 0)
            c0=−1: (0, 0, 0, None, None)
            c0=−2: (0, 0, 0, None, None)

Firing: c0 = 2, −1, −2: the W-jump c = 2 → O(t) both sides
(the redundant depth-2 backstop, the (λ24) pattern); c0 = 0:
the SMOOTH first-order firing m = 2−t, slope −1 (the
frozen-parent leaf — the (λ28) frozen-child flavor again).

### 2.3 D8 — the {A,E1} EDGE child (V = 1: the pure (r1))

Slice: E1 = 0 pins x1 = −2; A = 0 pins x1 = x2 ⟹ the FIXED
edge {(−2, −2, x3)}. Param w := x3+2 ∈ [0, 4]. Restricted
forms:

  B = t·w + c0·t = t(w + c0);   F = w − t;   G = 2−w−t;
  x1+2 ≡ 0 (DROPPED);  x2+2 ≡ 0 (DROPPED);  2−x1 = 4;
  2−x2 = 4;  x3+2 = w;  2−x3 = 4−w.

Domain: [0, 4] FIXED (the dropped walls do not constrain —
the engine convention). Region = [0,4] ∩ {B ≥ 0, F ≥ 0,
G ≥ 0}: F ⟺ w ≥ t; G ⟺ w ≤ 2−t; B depends on sign(t)·(w+c0).

θ₀ (t = 0): B ≡ 0 (the MATRIX VACUITY — dropped!), region
= [0, 2] (dim 1), kept entries F = w, G = 2−w, x3+2 = w,
2−x3 = 4−w, 4, 4: V = the tent at w* = 1: min(1, 1, 1, 3,
4, 4) = 1. **V = 1 > 0** — the (c1′) hypothesis V > 0 HOLDS,
yet no window ever opens (both slacks stay hosted): the
pure (r1) configuration.

THE c0-ROWS (t-ordered −1/2, −1/4, 0, 1/4, 1/2):

  dims:  c0=2:  (None, None, 1, 1, 1)   [down: w ≤ −2: dead]
         c0=0:  (0, 0, 1, 1, 1)        [down: region {0}: THE
                                       DIM FLIP 1 → 0]
         c0=−1: (1, 1, 1, 1, 1)        [no flip; the margin
                                       still jumps]
         c0=−2: (1, 1, 1, None, None)  [up: w ≥ 2 > 2−t: dead]

  margins:  c0=2:  (None, None, 1, 3/4, 1/2)
            c0=0:  (0, 0, 1, 7/20, 1/2)   [DATED CORRECTION
                                        below: was 1/4]
            c0=−1: (1/3, 1/5, 1, 3/20, 1/6)
            c0=−2: (2/3, 2/5, 1, None, None)

CLOSED FORMS (the μ2p d = 1 candidates: the ends + the
pairwise ties; all values exact):

  c0=2, up:  the candidate set: the B×F tie w = 3t/(1−t)
        [value t(t+2)/(1−t)], the B×G tie w = (2−3t)/(1+t)
        [value t(4−t)/(1+t)], the F×G tie w = 1 [value
        min(3t, 1−t)]. In-region checks decide per cell:
        t = 1/4: ALL THREE ties COINCIDE at w = 1 (the μ3
        TRIPLE TIE: B(1) = F(1) = G(1) = 3/4) — m = 3/4;
        t = 1/2: only the F×G tie in-region — m = 1/2 =
        min(3/2, 1/2) = 1−t. So m = min(3t, 1−t) on the
        grid; near 0: m ≈ 3t.
  c0=0, up:  candidates: B×F tie w = t/(1−t) [value
        t²/(1−t)], F×G tie w = 1 [value min(t, 1−t) = t],
        B×G tie w = (2−t)/(1+t) [value t(2−t)/(1+t)], the
        G×x3+2 tie w = 1−t/2 [value capped by B =
        t−t²/2]. THE MAX is the B×G tie: m =
        t(2−t)/(1+t) — at t = 1/4: 7/20; at t = 1/2: 1/2
        (where it coincides with the w = 1 TRIPLE TIE B(1) =
        F(1) = G(1) = 1/2). [DATED CORRECTION (2026-11-19,
        pre-run): this closed form passed through THREE
        hand states — pass 1 had t²/(1−t) (G dropped
        from the min); the pass-2 "catch" then had m = t
        (the F×G tent) but MIS-EVALUATED G at the B×G tie
        candidate (3/20 written where G(7/5) = 2 − 7/5 −
        1/4 = 7/20) and wrongly discarded it — the claimed
        comparison t ≥ t(2−t)/(1+t) is FALSE for t < 1/2.
        The E47 second hand returned SILENT; the main-agent
        fallback (fresh x-space Cramer code, e47_recompute)
        computed m(0, 1/4) = 7/20 and exposed the slip
        BEFORE the registered run. THE TALLY's TWENTY-THIRD
        DESIGN-CATCH: a wrong predicted value in the
        twice-hand tables, caught by the fallback machine
        audit — both hand passes had missed it.]
  c0=0, down: region {0} — m = 0 (the collapse: B = 0 and
        x3+2 = 0 bind at the single point).
  c0=−1, up:  the B×G tie w = 2/(1+t), value t(1−t)/(1+t):
        t = 1/4 → 3/20; t = 1/2 → 1/6.
  c0=−1, down: the B×x3+2 tie w = |t|/(1+|t|), value
        |t|/(1+|t|): t = −1/4 → 1/5; t = −1/2 → 1/3.
  c0=−2, down: the B×x3+2 tie w = 2|t|/(1+|t|), value
        2|t|/(1+|t|) (beats the B×F tie, which x3+2 caps):
        t = −1/4 → 2/5; t = −1/2 → 2/3.

FIRING VERDICTS (from the closed forms, the (λ27)
convention): EVERY alive side cell has m(σt) = O(t) → 0
while V = 1: the W-JUMP — the child fires at depth 1 on
every alive side, via the (λ22) vacuity stratum (B ≡ 0 at
θ₀ re-enters the entry list for t ≠ 0 and caps the tent).
The c0 = 0 row: the DIM-FLIP side (1 → 0 down) fires via
the collapse (m: 1 → 0), the live side via the B×G tie
(m: 1 → t(2−t)/(1+t)). The c0 = 2 / −2 rows: the DEATH-side flips
(1 → None) with the opposite side firing the jump.

## 3. Pass 2 — the independent re-derivations

Columnar re-derivation of every table cell from the
restricted forms (2026-11-19): the D7 domain/region/margin
computation re-done in the x1-variable (x1 ∈ [−2,
min(2, J−2)]); the D8 candidate audit re-done as the full
min(B, F, G, x3+2, 2−x3, 4, 4) crossing enumeration (this
caught the pass-1 dropped-G slip but INTRODUCED its own:
the B×G candidate's G-value mis-evaluated 3/20 vs the true
7/20, so pass 2 wrongly concluded m = t — see the DATED
CORRECTION in §2.3; the E47 FALLBACK machine audit was
what finally fixed the row, 323/323 pre-run); the D8 caps
re-checked at every tie point; the D7
leaf min-formula re-evaluated at all 20 cells; the θ₀
censuses (drops, kept-mins, V) re-derived. All rows agree
with §2 as printed.

## 4. The pre-registered law list (P30-1 … P30-5)

Check counts in brackets (provisional; finalized at
registration, pre-run — the counts below RECOMPUTED from
the loop shapes per the probe-29 process note). TS =
(−1/2, −1/4, 0, 1/4, 1/2); TSNZ = the four t ≠ 0 cells.

P30-1 THE STAY-HOSTED/PEEL MACHINE FACES: the D7-{B,F}
      hosting wall x3+2 DROPPED at all 20 cells [20]; the
      D8-{A,E1} hosting walls x1+2 ∧ x2+2 dropped at all
      20 cells [20]; the PEEL contrast — the D4-{B,F}
      x3+2 NOT dropped at the 16 t ≠ 0 cells [16]; the
      D7 θ₀ carry-over (cross3 == the frozen six vectors
      [6]; the {B,F} θ₀ touch point (−2,−2,−2) + collapse
      [2]); the D8 θ₀-forms (A, B, F, G == the frozen
      GRAD0/CONST0 [4]; E1 == (e1, 2) [1]). [69]

P30-2 THE D7-{B,F} FACE CHILD: domains == [0, J] iff J ≥ 0
      [20]; dims table [20]; margins table [20]; the tent
      at the 6 alive cells (p* ∈ region [6] ∧ min-at-p* ==
      J/3 == m [6]); m == c0t/3 at the 6 alive [6];
      V == 0 [1]; the frozen row (dom == (0,0) [4] ∧
      m ≡ 0 [4] at TSNZ); the θ₀ dropped-set == {x3+2} [1];
      the alive census (alive ⟺ J > 0) [1]. [89]

P30-3 THE D7-{A,B,F} LEAF: the 3×3 solves == the points
      [20]; margins table [20]; dims table [20]; the θ₀
      drops {x1+2, x2+2, x3+2} [1] ∧ kept-min == 2 [1]; the
      closed forms at TSNZ (c0=2: m == t [4]; c0=0:
      m == 2−t [4]; c0=−1: m == −t/2 [4]; c0=−2:
      m == −t [4]). [78]

P30-4 THE D8-{A,E1} EDGE CHILD: the fixed-slice domain ==
      [0, 4] at all 20 cells [20]; dims table [20];
      margins table [20]; V == 1 [1] ∧ the θ₀ maximizer
      w* == 1 [1]; the θ₀ drop census == {x1+2, x2+2, B}
      [1]; the B-vacuity (B dropped iff t == 0) [20]; the
      closed forms at the 12 alive TSNZ cells [12]; the
      W-jump flags per c0 (m(σt) == O(t) vs V == 1, from
      the closed forms) [4]; the μ3 TRIPLE TIE at (c0=2,
      t=1/4): B(1) == F(1) == G(1) == 3/4 == m [1]. [100]

P30-5 THE (r1) VERDICT COMPOSITES: D7 realized + flip at
      c0 ∈ {2, −1, −2} [3]; D8 realized + V > 0 + flip at
      c0 ∈ {0, 2, −2} [3]; both specimens FIRE at every
      alive TSNZ cell (the closed forms) [2]; the
      two-sided stay-hosted machine face (the lemma's
      conclusion visible in both specimens) [2]; the
      census verdict: (r1) REALIZED + REDUCED [1]. [11]

Provisional total: 69 + 89 + 78 + 102 + 11 = 349.
(Final count reconciled at registration, pre-run.)

[DATED CORRECTION (2026-11-19, pre-run, at code-write time —
the probe-29 process note APPLIED): recomputing the P30-4
loop shape from the written code: the alive TSNZ cells of
D8-{A,E1} are 12 (c0=2: 2 up; c0=0: 4 both sides; c0=-1: 4
both sides; c0=-2: 2 down) — the provisional "14" was an
arithmetic mis-sum (2+2+2+2+2+2 = 12), and P30-4 is [100]
not [102]. FINAL PRE-REGISTERED TOTAL: 69 + 89 + 78 + 100 +
11 = 347. Corrected BEFORE any run; every block count
recomputed from the loop structures, not from this design
arithmetic.]

## 5. What this unit CLAIMS (and does not claim)

CLAIMS: (a) the stay-hosted lemma + the fixed-set corollary
are PROVED at hand level (elementary; the μ1p degree bound
is the only class hypothesis); (b) the (r1) residue is
REALIZED (D7 face case, D8 edge case — machine
registration = probe 30 run 1 ALL PASS 347/347; the tables
twice-hand derived + the E47-fallback machine audit, whose
pre-run catch is dated in §2.3);
(c) the (r1) route is REDUCED: the fixed-slice d = 1
problem + the μ2p all-k candidate machinery + the (λ22)
vacuity stratum; every alive cell of both specimens FIRES
(first-order or the W-jump).

DOES NOT CLAIM: that D7/D8's other nodes (walk trees, the
other new pairs of D8) are registered — they are NOT; the
D8 pairs {E1,B}, {E1,F}, {E1,G} are untouched; the general
d = 1 firing dichotomy is not re-proved here (it is the
(λ22) machinery cited, whose all-k statement is already
registered); the (r2) V = 0 and (r3) pinned-inert residues
stay QUEUED (the D7 specimen's V = 0 overlap is noted, not
claimed as a (r2) resolution).
