# M007 probe 29 — DESIGN DRAFT (the class-extension census unit, (λ28))

Status: DESIGN (passes 1–3 below; registration after the second
hand; NO machine run before registration). Date: 2026-11-19.

## 0. The census question and the answer

The (λ26) Part E queue item (b), as reframed: realize and
classify the single-point θ₀-slice (C)-node with NO annihilation
side — a pin pair whose θ₀-slice ∩ box is a single point, but
whose per-t slices stay ALIVE for BOTH signs of t. D4 cannot
realize it: both D4 single-point pairs die on at least one side
({B,G}: J = t(2+c₀−t) has the linear term (2+c₀)t, killing one
sign at every c₀; {B,F}: the constant wall x3+2 = t < 0 kills
down at every c₀). The (λ25) D(iii) correction already
localized the need: only this flavor needs a class extension.

THE ANSWER (this unit): the minimal extension D6 — change ONE
entry's driver to be EVEN in t:

  D6 := D4 with  B″ := −x1 − x2 − 4 + (1+c₀)t²
                   (A, F, G unchanged: A = x1−x2,
                    F = x3+2−t, G = −x3−t)

The t-dependence of B″ is a pure constant driver of degree 2
(μ1p allows frame/const degree ≤ 2; ∇B″ = (−1,−1,0) is now
CONSTANT — no frame rotation on B, which is what removes the
linear term). Set J := (1+c₀)t² — note B″ has no x3-coupling,
so the SAME relaxation J governs BOTH single-point slices.

θ₀: B″(0) = −x1−x2−4 = B₀ — the θ₀-forms are IDENTICAL to D4,
so the entire registered six-pair θ₀ census (probe 28 P28-1)
carries over verbatim.

## 1. Pass 1 — the derivations

### 1.1 The {B,G} node in D6 (the BOTH-SIDED specimen)

Slice: G = 0 pins x3 = −t (in-box for |t| ≤ 1/2); B″ = 0 pins
x1+x2 = −4+J. Param p := x1+2, so x2 = −p−2+J:

  A      = 2p − J          x1+2 = p        2−x1 = 4−p
  F      = 2−2t (const)    x2+2 = J−p      2−x2 = 4−J+p
  x3+2   = 2−t (const)     2−x3 = 2+t

Domain: p ∈ [0,4] ∧ p ≤ J (from x2+2 ≥ 0; p ≥ J−6 auto) ⟹
dom = [0, J] when J ≥ 0, else None. THE BOTH-SIDED MAP:

  c₀ = 2:  J = 3t²  > 0 both sides   — ALIVE BOTH SIDES
  c₀ = 0:  J = t²   > 0 both sides   — ALIVE BOTH SIDES
  c₀ = −1: J = 0    always           — FROZEN (dom = [0,0] every t)
  c₀ = −2: J = −t²  < 0 both sides   — DEAD-DEAD

The first two rows are the CENSUS REALIZATION: no annihilation
side. Region: A ≥ 0 ⟺ p ≥ J/2 ⟹ region = [J/2, J].

Margins — the uncapped (A, x2+2)-tent (same structure as
probe 28): crossing at 2p−J = J−p ⟹ p* = 2J/3, value J/3.
Caps at p* (|t| ≤ 1/2, J ≤ 3/4): F = 2−2t ≥ 1 > 1/4 ≥ J/3 ✓;
x1+2 = 2J/3 > J/3 ✓ (J > 0); 2−x2 = 4−J/3 > 3 ✓; x3+2 = 2−t
≥ 3/2 ✓; 2−x3 = 2+t ≥ 3/2 ✓; the ends: min at p=0 is −J < 0,
at p=J is 0 < J/3. So m = J/3 = (1+c₀)t²/3 at every alive cell.

MARGIN TABLE (t-ordered −1/2, −1/4, 0, 1/4, 1/2):

  c₀=2:  (1/4,  1/16, 0, 1/16, 1/4)      [m = t²]
  c₀=0:  (1/12, 1/48, 0, 1/48, 1/12)      [m = t²/3]
  c₀=−1: (0, 0, 0, 0, 0)                 [FROZEN: m ≡ 0]
  c₀=−2: (None, None, 0, None, None)     [dead-dead]

DIMS TABLE:

  c₀ ∈ {2, 0}: (1, 1, 0, 1, 1)   — THE FIRST BOTH-SIDED (C)-ROWS
  c₀ = −1:     (0, 0, 0, 0, 0)   — NO (H0) FLIP AT ALL (frozen)
  c₀ = −2:     (None, None, 0, None, None)

Firing verdicts (closed forms, per the dated convention note):
m = (1+c₀)t²/3 ⟹ m/t² = (1+c₀)/3 (= 1 resp. 1/3) — SILENT
(quiet) BOTH SIDES at c₀ ∈ {2, 0}; ratio |m|/|t| = (1+c₀)|t|/3:
c₀=2: (1/2, 1/4, 1/4, 1/2); c₀=0: (1/6, 1/12, 1/12, 1/6) over
TSNZ — the → 0 signature on BOTH sides. The frozen row: m ≡ 0
— eternally quiet (not even second-order movement).

### 1.2 The {B,G} child {A,B,G} in D6

3×3 solve (same rows as probe 28: A (1,−1,0|0); B″ (−1,−1,0 |
4−(1+c₀)t²); G (0,0,−1|t)): x3 = −t; x1 = x2 = J/2−2. Point
(J/2−2, J/2−2, −t) — the SAME formula as LEAF_G with the new J.

k=0 entries at the point: F = 2−2t; x1+2 = J/2; x2+2 = J/2;
x3+2 = 2−t; 2−x1 = 4−J/2; 2−x2 = 4−J/2; 2−x3 = 2+t.

  m1 = min(2−2t, J/2, 2−t, 4−J/2, 4−J/2, 2+t)

CHILD MARGIN TABLE:

  c₀=2:  (3/8, 3/32, 2, 3/32, 3/8)      [m1 = 3t²/2 = J/2 both sides]
  c₀=0:  (1/8, 1/32, 2, 1/32, 1/8)      [m1 = t²/2 = J/2 both sides]
  c₀=−1: (3/2, 7/4, 2, 3/2, 1)          [m1 = 2+t down, 2−2t up]
  c₀=−2: (−1/8, −1/32, 2, −1/32, −1/8)  [m1 = −t²/2 = J/2]

The c₀=−1 row derivation: J/2 = 0, so x1+2 and x2+2 have value
0 at the point and DROP (value-based k=0); kept-min = min(2−2t,
2−t, 4, 4, 2+t): up (t > 0) the F-entry 2−2t binds (t=1/4: 3/2;
t=1/2: 1); down the 2−x3 slack 2+t binds (t=−1/4: 7/4; t=−1/2:
3/2). The frozen node's child fires FIRST-ORDER BOTH SIDES via
the SMOOTH flavor (no W-jump: m1(t) → 2 = c smoothly, slopes
−2 up / +1 down — bounded nonzero ratios).

The c₀ ∈ {2, 0} rows: the W-JUMP 2 → J/2 = (1+c₀)t²/2 on BOTH
sides — the depth-2 LOAD-BEARING child firing both sides.

CHILD DIMS (k=0: any entry < 0 ⟹ None):

  c₀ ∈ {2, 0, −1}: (0, 0, 0, 0, 0)     — NO dead cells at all
  c₀ = −2:          (None, None, 0, None, None)

(c₀ ∈ {2,0}: J/2 > 0 and all other values > 0; the point is
in-box: J/2−2 ≥ −2 ⟺ J ≥ 0 ✓. c₀=−1: all kept ≥ 0 ✓.)

CHILD FIRING RATIOS |m1−2|/|t| (TSNZ order):

  c₀=2:  (13/4, 61/8, 61/8, 13/4)
  c₀=0:  (15/4, 63/8, 63/8, 15/4)
  c₀=−1: (1, 1, 2, 2)                   — BOUNDED, nonzero
  c₀=−2: (17/4, 65/8, 65/8, 17/4)       == the D4 row (J = −t² both)

The c₀=−2 rows (margins, dims, ratios) coincide EXACTLY with
the frozen probe-22 anchors LGM_TAB[−2] = (−1/8, −1/32, 2,
−1/32, −1/8) and LGDIM[−2]: at c₀=−2 the D4 relaxation
J = t(2−2−t) = −t² equals the D6 J = −t². A free cross-check.

### 1.3 The {B,F} node + child in D6 (the vertex-geometry rows)

Slice: F = 0 pins x3 = t−2; B″ pins x1+x2 = −4+J (SAME J — no
x3-coupling in B″). Param p := x1+2, x2 = −p−2+J:

  A = 2p−J; G = 2−2t (const); x2+2 = J−p; 2−x2 = 4−J+p;
  x3+2 = t (CONSTANT — kills down at every c₀); 2−x3 = 4−t;
  x1+2 = p; 2−x1 = 4−p.

Domain: [0, J] ∧ t ≥ 0. Down DEAD at every c₀ (the co-kill —
the {B,F} down-kill is the F-pin's translation, NOT B's driver:
changing the driver does not rescue it, exactly as the census
flavor (ii) predicts). Up alive iff J ≥ 0: c₀ ∈ {2, 0}: [0, J];
c₀ = −1: [0, 0] (the FROZEN VERTEX — alive, dim 0 every up-t);
c₀ = −2: dead-dead.

NODE MARGINS (tent p* = 2J/3, value J/3; caps: x3+2 = t ≥ 1/4 >
(1+c₀)t²/3 for the grid ✓):

  c₀=2:  (None, None, 0, 1/16, 1/4)
  c₀=0:  (None, None, 0, 1/48, 1/12)
  c₀=−1: (None, None, 0, 0, 0)          [frozen up: dom [0,0], m=0]
  c₀=−2: (None, None, 0, None, None)

NODE DIMS:

  c₀ ∈ {2, 0}: (None, None, 0, 1, 1)
  c₀ = −1:     (None, None, 0, 0, 0)    [dim 0 at every up cell]
  c₀ = −2:     (None, None, 0, None, None)

CHILD {A,B,F}: point (J/2−2, J/2−2, t−2); entries G = 2−2t,
x1+2 = J/2, x2+2 = J/2, x3+2 = t, 2−x1 = 2−x2 = 4−J/2, 2−x3 =
4−t:

  m1 = min(2−2t, J/2, t, 4−J/2, 4−J/2, 4−t)

CHILD MARGINS:

  c₀=2:  (−1/2, −1/4, 2, 3/32, 3/8)   [down m1 = t; up m1 = 3t²/2]
  c₀=0:  (−1/2, −1/4, 2, 1/32, 1/8)   [down m1 = t; up m1 = t²/2]
  c₀=−1: (−1/2, −1/4, 2, 1/4, 1/2)    [m1 = t BOTH sides: J/2 = 0
                                       drops x1+2/x2+2, t binds]
  c₀=−2: (−1/2, −1/4, 2, −1/32, −1/8) [down m1 = t; up m1 = −t²/2]

CHILD DIMS: down t < 0 kills (x3+2 = t < 0); up: c₀ ∈ {2,0,−1}
all values ≥ 0, c₀=−2: J/2 < 0 kills:

  c₀ ∈ {2, 0, −1}: (None, None, 0, 0, 0)
  c₀ = −2:          (None, None, 0, None, None)

CHILD RATIOS |m1−2|/|t| (TSNZ):

  c₀=2:  (5, 9, 61/8, 13/4)
  c₀=0:  (5, 9, 63/8, 15/4)            == the D4 row (JF = t² = J)
  c₀=−1: (5, 9, 7, 3)                  [m1 = t both sides: the jump
                                        2 → t on BOTH sides]
  c₀=−2: (5, 9, 65/8, 17/4)

The c₀=0 child rows coincide with the D4 LEAF_F rows: D4's JF
at c₀=0 up is t², equal to D6's J. Free cross-checks against
LFM_TAB[0] = (−1/2, −1/4, 2, 1/32, 1/8) and the ratio row.

## 2. Pass 2 — the independent re-derivations (and the slips)

Columnar re-derivation of every table cell from the restricted
forms (done 2026-11-19, second pass; the first pass was the
scratch derivation in the (λ28) planning):

- The domain computation re-done in the x1-variable (not p):
  x1 ∈ [−2, 2] ∧ x2 = −4+J−x1 ∈ [−2, 2] ⟺ x1 ≤ J−2 (from
  x2 ≥ −2) ∧ x1 ≥ J−6 (auto) — SCRATCH SLIP (caught in the
  self-audit, pre-registration): the first pass wrote the
  chord condition as "x1 ≤ J", which would give a nonempty
  interval at J ∈ [−2, 0) — WRONG. The correct condition is
  x1 ≤ J−2, i.e., the interval [−2, min(2, J−2)], nonempty
  ⟺ J ≥ 0. In the p-variable: p ∈ [0, min(4,J)], nonempty
  ⟺ J ≥ 0 ✓ (both passes agree in p; the x1-pass slip is
  recorded here as the dated scratch note — NOT a
  design-catch, nothing was registered on the wrong form).
- The margins table re-derived via the end/crossing audit
  (candidates p ∈ {0, J, 2J/3} plus in-domain crossings of
  every kept pair — no other crossings fall in (0,J) for the
  grid parameters): max = J/3 at p* = 2J/3 ✓ all 16 alive
  cells + the frozen row (dom {0}, min = 0) ✓.
- The child min-formula evaluated cell-by-cell at all 40
  {A,B,G} cells and all 40 {A,B,F} cells, with the drop
  censuses at J = 0 cells (c₀=−1 and t=0) — all match §1.
- The ratio rows re-computed from the margin tables ✓; the
  c₀=−2 {A,B,G} and c₀=0 {A,B,F} anchor coincidences
  verified against the frozen probe-22 tables directly ✓.

## 3. The two laws (hand level; the addendum-19 write-up is
the formal registration)

### 3.1 THE CHORD-VISIBILITY LAW (PROVED, elementary)

For the sum-slice geometry (any family whose {P,Q} per-t
slice has the form {x3 = φ(t)} ∩ {x1+x2 = −4+J(t)} with
φ(t) ∈ (−2, 2) — the {B,G}/{B,F} θ₀-slice shapes of the
six-pair census): the slice ∩ box is NONEMPTY iff J(t) ≥ 0,
and is then the segment p ∈ [0, min(4, J)].

Proof: x3 = φ(t) is in-box. x1 = p−2 ∈ [−2,2] ⟺ p ∈ [0,4];
x2 = J−p−2 ∈ [−2,2] ⟺ p ≤ J ∧ p ≥ J−6; the second bound is
automatic (p ≥ 0, |J| ≤ 6 on any admissible grid). So the
feasible set is [0, min(4,J)], nonempty iff min(4,J) ≥ 0 iff
J ≥ 0. ∎

### 3.2 THE PARITY FORCING + THE NO-FIRST-ORDER-BOTH-SIDED LAW

If the family is degree ≤ 2 in t (the μ1p bound) and the
slice is nonempty for BOTH signs of small t ≠ 0, then
J(t) = βt + αt² with J(0) = 0 has β = 0 (any β ≠ 0 makes J < 0
on one side, killing that side by §3.1) and α ≥ 0. So
BOTH-SIDED ALIVENESS FORCES THE EVEN RELAXATION J = αt².

If α > 0: the node is alive both sides with m = J/3 = αt²/3
(the uncapped tent of §1.1; the caps hold for αt² ≤ 3/4) —
SILENT at first order on both sides (m/t² = α/3 bounded,
|m|/|t| = α|t|/3 → 0). If α = 0: the frozen flavor (m ≡ 0).

COROLLARY (the census-closing law): a two-wall-corner
single-point (C)-node in a degree-≤2 sum-slice family CANNOT
fire first-order on BOTH sides. The both-sided realizations
are necessarily rigid (quiet at depth 1, the child carrying
both sides at depth 2) or frozen.

THE FIVE-FLAVOR CENSUS at the {B,G}-corner (now COMPLETE,
every flavor machine-realized):

  (i)   first-order ONE-SIDED    β ≠ 0            — D4 {B,G}, c₀ ∈ {2,−1,0}
  (ii)  rigid ONE-SIDED          β = 0, α > 0 + co-kill — D4/D6 {B,F} up, c₀ ∈ {2,0}
  (iii) rigid BOTH-SIDED         β = 0, α > 0      — D6 {B,G}, c₀ ∈ {2,0}   [NEW]
  (iv)  FROZEN                  α = 0             — D6 c₀ = −1             [NEW]
  (v)   DEAD-DEAD                α < 0 (or co-kill both sides) — c₀ = −2 rows

The (λ26) reframed census item is thereby CLOSED: the
no-annihilation single-point node EXISTS (D6 realizes (iii)
and (iv)) and is NECESSARILY quiet at first order (§3.2).

SCOPE (honest): the law covers the sum-slice corner geometry
of the six-pair census (the only single-point shapes there:
{B,G} edge-touch and {B,F} vertex). No claim about other
corner geometries, other d, or non-sum slices. The D6 family
is a class EXTENSION: D6's other nodes (root, branch_A, N_F,
N_G, the walk tree) are NOT registered by this unit and no
claim is made about them; probe 29 covers only the two
single-point nodes, their children, and the θ₀ census
carry-over.

## 4. The pre-registered law list (P29-1 … P29-6)

Check counts in brackets (FINAL, reconciled at registration,
pre-run, per the probe-28 discipline; the pass-1 provisional
counts were superseded before the probe docstring was
finalized — dated note below). TS = (−1/2, −1/4, 0, 1/4,
1/2); TSNZ = the four t ≠ 0 cells.

P29-1 THE θ₀ CARRY-OVER: the driver identity at θ₀ (J6(c0,0)
      == 0 == J4(c0,0), all four c0) [4]; the six-pair cross3
      vectors == the frozen census [6]; the {B,G}/{B,F}
      slice-line box-intersections == the D4 touch points
      (−2,−2,0)/(−2,−2,−2) with collapse [4]; the line-level
      dropped-sets ({B,G} ∅; {B,F} {x3+2}) [2]; the child θ₀
      drop censuses + kept-min c == 2 [4]. [20]

P29-2 THE {B,G} BOTH-SIDED TABLE: dims [20]; margins [20];
      the tent p* == 2J6/3 ∈ dom [16] ∧ min-at-p* == J6/3 ==
      m [16] at the 16 alive cells; κ == 2/3 [1] ∧ m == κ·gap
      (gap = J6/2) [16]; the QUIET signature m/t² == (1+c0)/3
      [16]; the ratio tables |m|/|t| == (1+c0)|t|/3 [16] with
      the → 0 signature both sides [4]; the frozen row (dom ==
      (0,0) [4]; m ≡ 0 [4]); the dead-dead row (dom None) [4].
      [137]

P29-3 THE {B,G} CHILD {A,B,G}: the 3×3 solves == the points
      [20]; margins == the table [20]; dims == the table
      [20]; the firing ratios [16]; m1 == J6/2 at the 16
      alive cells (the W-jump 2 → J6/2 both sides) [16]; the
      jump divergence per side [4]; the FROZEN child: m1 ==
      2−2t up [2] ∧ m1 == 2+t down [2] ∧ the SMOOTH flags
      1 ≤ ratio ≤ 2 [4]; the c0=−2 anchors == the frozen
      p22.LGM_TAB[−2] [5] ∧ p22.LGDIM[−2] [5]. [114]

P29-4 THE {B,F} VERTEX ROWS: node dims [20] ∧ margins [20];
      the tent at the 8 up-alive cells [16]; the child solves
      [20] ∧ margins [20] ∧ dims [20] ∧ ratios [16]; the
      frozen-vertex flags at c0=−1 [4]; the c0=0 rows == the
      frozen D4 anchors p22.LFM_TAB[0] [5] ∧ p22.LFDIM[0]
      [5]. [146]

P29-5 THE CHORD LAW (machine face): domain(BG6) == [0, J6]
      iff J6 ≥ 0, at all 20 cells [20]; the evenness
      J6(−t) == J6(t) at all four c0 [4]; the D4 contrast
      J4(−t) ≠ J4(t) at c0 ∈ {2,−1,0} [3]. [27]

P29-6 THE CENSUS VERDICTS: (iii) both-sided rigid at c0 ∈
      {2,0} [2]; (iv) frozen at c0=−1 [1]; (v) dead-dead at
      c0=−2 [1]; (i) the D4 odd driver (J4(t)·J4(−t) < 0)
      [1]; (ii) the co-kill ({B,F} down None at every c0)
      [1]; the census-complete composite [1]. [7]

Total pre-registered checks: 451. [SUPERSEDED — see the
correction note below: the true total is 395.]

[DATED PRE-REGISTRATION NOTE (2026-11-19, pre-run): the §4
counts above were reconciled to the implemented probe
(math/m007_sidefree_probe29.py) BEFORE any run — the pass-1
draft counts (443 provisional) were superseded at
registration; the docstring law list and the counts here
agreed. The E46 second hand condition was satisfied by the
MAIN-AGENT FALLBACK (the background subagent returned
SILENT — see the E46 outcome in CRITIC-PROTOCOL; the D6
tables were verified by the fresh x1-parametrized
implementation math/e46_recompute.py, VERDICT 273/273
PASS, before the run).]

[DATED POST-RUN CORRECTION (2026-11-19, after run 1): the
reconciled count 451 contained an ARITHMETIC SLIP — the
"16 alive cells" of P29-2/P29-3 are 8 (2 c0 × 4 TSNZ), and
the P29-4 up-alive tent covers 4 cells [8 checks]; the
pre-run static audit REPEATED the same slip (same mental
arithmetic, no independent recomputation of the loop
sizes). RUN 1 exposed it honestly: 395 PASS lines, 0
content failures, VERDICT FAIL only on the count contract
— preserved verbatim as
m007_sidefree_probe29-run1-FAILED.txt per the
negative-results discipline. NO predicted value was wrong.
The CORRECTED total is 395: P29-1 [20], P29-2 [97],
P29-3 [106], P29-4 [138], P29-5 [27], P29-6 [7] (the
per-law sub-count corrections: tent [8]+[8], κ·gap [8],
QUIET [8], ratios [8] at the 8 alive cells; child m1 == J/2
[8]; the {B,F} tent [8] at the 4 up-alive cells). Run 2
(the specimen): ALL PASS 395/395. A count slip is a code
fix per the probe-27/28 precedent, NOT a design-catch —
tally stays TWENTY-TWO — but the pre-run audit's failure
to catch it is recorded here as a process observation: the
static audit must RECOMPUTE loop sizes from the code, not
re-read its own design arithmetic.]

## 5. What this unit CLAIMS (and does not claim)

CLAIMS: (a) the D6 family realizes the no-annihilation
single-point (C)-node (both-sided rigid + frozen) — a
machine registration (probe 29) of hand-derived tables
(twice-hand, §1–§2); (b) the chord-visibility law and the
parity forcing are PROVED at hand level (elementary; the
addendum-19 write-up is the formal registration) for the
sum-slice corner geometry; (c) the five-flavor census at the
{B,G}-corner is COMPLETE with machine-realized specimens.

DOES NOT CLAIM: anything about D6's walk tree (unregistered);
anything about corner geometries outside the six-pair census;
that the census items (r1)/(r3) are addressed (they stay
queued); no new probe-22-family values are touched (D4
frozen tables used read-only as anchors).
