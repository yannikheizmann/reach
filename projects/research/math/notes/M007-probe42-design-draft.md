# M007 probe 42 — DESIGN DRAFT (the r¹ = +1 mirror chart,
# (λ41) — THEOREM C′_k: the mirror closed forms + THEOREM D:
# THE CHART DUALITY s[+1](t; β) = s[−1](t; −β) — the mirror
# chart contributes NO new margin laws at the clean level)

Status: DESIGN (passes 1–2 complete at draft-write, honestly
dated; the frozen probe-38/40/41 grids are the cross-check
authority — every mirror table below was verified BOTH as a
direct mirror derivation AND as the frozen dual's values;
registration after the second hand; NO registered machine
run before registration). Date: 2026-11-19. Queue
authority: addenda 30/31 — the r¹ = +1 mirror chart (the
D19 geometry).

## 0. The question and the answer

The (λ39)/(λ40) clean-chart theory (Theorems C and C_k)
lives in the r¹ = −1 chart (the row r_t = u − t RETREATS
as t goes down). The queued mirror question: what new
margin laws live in the r¹ = +1 chart (r_t = u + t, the
D19 geometry)? THE ANSWER, twice-handed: **NONE — by an
exact DUALITY.** Theorem D: the r¹ = +1 chart's margin
function with tilt parameters (α, β, a, b′, k) equals the
r¹ = −1 chart's margin with (α, −β, a, b′, k), EXACTLY, as
functions of t. The r¹-direction enters the margin laws
ONLY through the β-pairing; the mirror closed forms
(Theorem C′_k below) are the original ones under β ↦ −β;
the Puiseux classification transfers verbatim; C₀ = kβ in
mirror coordinates (D19: kβ = −1: s = −t² both sides ✓
the frozen law). The clean two-chart picture is CLOSED.

## 1. The mirror chart (r¹ = +1)

Coordinates (u, x₂, w); σA_t = −(1+αt)w + ta; σB_t =
−k(1+βt)u + b′tw + ct; σ = (−1,−1); region = box ∩
{u + t ≥ 0} (row r_t = u + t, r⁰ = u, r¹ = +1; σB⁰ = −ku
the carrier, k > 0). THE SUM (Theorem A): sum = σB¹ +
k·r¹ = (−kβu + b′w + c) + k = −kβu + b′w + (c+k): on the
piece P = {u = 0, −2 ≤ w ≤ 0}: sum = b′w + (c+k): the
EDGE-QUIET condition forces **c = −k** (the constant of
σB_t is exactly −kt — the OPPOSITE sign vs the r¹ = −1
chart's c = +k) and b′ < 0: sum = b′w ≥ 0 on P, S⁺ =
−2b′ > 0, S⁻ = 0 — k-blind, r¹-blind at first order.
THE RETREAT DIRECTION FLIPS: the row-tight point is
u = −t (advancing into the old slack region for t > 0,
retreating for t < 0).

## 2. THEOREM C′_k (the mirror closed forms; both sides
exact, global)

**Statement.** At the mirror edge-quiet slice (c = −k,
b′ < 0, k > 0), for |t| ≤ 1/2 with 1+αt > 0, 1+βt > 0:
- UP (t > 0): **s⁺(t) = min(2 + (2α+a)t, kβt² − 2b′t)**
  (the far-corner min at (u, w) = (−t, −2)).
- DOWN (t < 0): **s⁻(t) = t²(ab′ + kβ + αkβt)/(1 + (α+b′)t)**
  (the row-tight tent balance at w* = t(a − kβt)/(1+(α+b′)t)).

**Proof (twice-hand).** UP: σA strictly decreasing in w;
σB strictly decreasing in u (slope −k(1+βt) < 0) and in w
(b′t < 0): the max of the min is at (−t, −2): σA(−2) =
2+(2α+a)t; σB(−t,−2) = k(1+βt)t − 2b′t − kt = kβt² − 2b′t
(the kt cancels). ∎ DOWN: σB is maximized in u at the
row-tight u = −t, where σB(−t, w) = k(1+βt)t + b′tw − kt
= **kβt² + b′tw** (the kt cancels) — strictly increasing
in w (b′t > 0) against σA decreasing: the tent crossing
w* = t(a−kβt)/(1+(α+b′)t), value expansion (term-by-term,
both passes): v·(1+(α+b′)t) = −(1+αt)·t(a−kβt) +
ta·(1+(α+b′)t) = t[−a + kβt − αat + αkβt² + a + αat +
ab′t] = **t²(ab′ + kβ + αkβt)**. ∎

## 3. THEOREM D (the chart duality) — the unit's headline

**Statement.** For all (α, β, a, b′, k) in the mirror
edge-quiet slice and all grid t: the mirror margin equals
the original (r¹ = −1) margin at the flipped β:
**s[+1](t; α,β,a,b′,k) = s[−1](t; α,−β,a,b′,k)** — as
rational functions in t, both sides (up and down).

**Proof.** σA is u-free and σB is strictly u-decreasing in
BOTH charts (slopes −k(1±βt) < 0 at the grid), so each
margin reduces EXACTLY to the same 1-variable problem:
s(t) = max over w ∈ [−2,2] of min(σA(w), σB_slice(w)),
where σB_slice is σB at the chart's row-tight u (t for
r¹ = −1, −t for r¹ = +1). The r¹ = −1 slice at parameters
(α, β₀, a, b′, k) is −kβ₀t² + b′tw; the r¹ = +1 slice at
(α, β, a, b′, k) is kβt² + b′tw; at β = −β₀ these are
THE SAME function of (t, w), and σA is identical — so the
1-var problems, hence the margins, coincide. The closed
forms make it visible: the original dn t²(ab′−kβ₀−αkβ₀t)/D
at β₀ = −β is t²(ab′+kβ+αkβt)/D = the mirror dn; the up
mins likewise. ∎ **COROLLARIES.** (i) The mirror Puiseux
classification is the original's under β ↦ −β: order 2
(sign ab′+kβ), order 3 at ab′ = −kβ with coefficient
+αkβ (positive iff αkβ < 0 — the sign convention flips
with t³), edge-match at ab′ = −kβ ∧ αkβ = 0, planes
{α = 0, ab′ = −kβ} ∪ {kβ = 0, a = 0}, the k-scaled
parallel retreat **(−t, ta)** (the u-coordinate flips).
(ii) The mirror piece-quiet: C₀ = **kβ** (the general
C₀ = −μ·r¹: μ = −kβ, r¹ = +1 ✓): D19 (k=1, β=−1): s =
−t² BOTH sides ✓ the frozen law. (iii) The walk-side
questions transfer identically (the root margins
coincide). (iv) The x₂-coupled and multi-row
generalizations remain OPEN in both charts.

## 4. The controlled specimens (the duals of the frozen
families — every table = the frozen dual's values,
re-derived directly in the mirror chart)

- **MD18** = mirror(−1, +1, 1, −1, 1) [dual of D18,
  β₀ = −1]: ORDER 3 + (ab′+kβ = 0, αkβ = −1): dn (1/16,
  1/96); up (9/16, 5/4); balance (−5/24, 1/96); S⁺ = 2.
- **MD20** = mirror(−1, +1, 1, −1/2, 1) [dual of D20]:
  ORDER 2 + (ab′+kβ = 1/2): dn (1/7, 3/88); up (5/16,
  3/4); balance (−5/22, 3/88); S⁺ = 1.
- **MD21** = mirror(−1, +1, 1, −2, 1) [dual of D21]:
  ORDER 2 − (ab′+kβ = −1): dn (−1/20, −3/112); up (17/16,
  3/2 — the f-cap bites at t = 1/2); balance (−5/28,
  −3/112); S⁺ = 4.
- **MD22** = mirror(−1, −1, −1, −1, 1) [dual of D22,
  β₀ = +1]: ORDER 3 − (αkβ = +1): dn (−1/16, −1/96); up
  (7/16, 1/2 — the f-cap bites); balance (5/24, −1/96);
  S⁺ = 2.
- **MD23** = mirror(0, +1, 1, −1, 1) [dual of D23]: THE
  MIRROR EDGE-MATCH (ab′+kβ = 0 ∧ αkβ = 0): dn ≡ (0, 0);
  up (9/16, 5/4); the retreat (−t, ta) = (1/4, −1/4) at
  t = −1/4; S⁺ = 2.
- **MK1** = mirror(−1, +1, 2, −1, 2) [dual of K1, k = 2]:
  ORDER 3 + (αkβ = −2): dn (1/8, 1/48); up (5/8, 3/2);
  balance (−5/12, 1/48); S⁺ = 2.
- **D19** = mirror(−1, −1, 1, 0, 1) [NATIVE, piece-quiet]:
  b′ = 0, C₀ = kβ = −1: s = −t² BOTH sides: dn (−1/4,
  −1/16); up (−1/16, −1/4) ✓ the frozen probe-38 grid;
  the balance formula (−3/20, −1/16) — arithmetic-only
  (the degenerate b′ = 0 tent, as in J1).

## 5. Passes (honest log)

PASS 1 (2026-11-19, the prior window): the mirror chart
(c = −k forcing), the mirror down law and the D19 check
(−t² recovered), the C₀ = +kβ observation. PASS 2
(2026-11-19, this window): the up law derived (the far
corner (−t, −2), the kt cancellation); the value
expansion term-by-term; THE DUALITY discovered (the
slice argument — the 1-var reduction making the β-flip
visible); every specimen table computed TWO ways (the
direct mirror derivation AND the frozen dual's values).
PASS-2 ARITHMETIC FUMBLES, both self-caught IMMEDIATELY
by the frozen-value consistency checks and re-derived
correctly BEFORE any registration: (a) the MD20 balance
numerator mis-expanded (9/8 for 5/4) — flagged by the
mismatch with D20's frozen (−5/22, 3/88); (b) the MD20
dn inner term αkβt mis-signed (1/4 for 3/4) — flagged by
the mismatch with the frozen 3/88. Nothing was
registered while wrong; process hygiene, NOT design
catches (the tally stays TWENTY-TWO). No machine run
pre-draft this time (all tables hand-derived and
cross-checked against the frozen records). No unsettled
items at draft.

## 6. Probe 42 (registration plan; static count pre-run)

File math/m007_sidefree_probe42.py; output …-output.txt;
TS grid; exact Fractions; the probe-40/41 engine pattern
with the mirror wiring (the 4-var margin LP: rows σA ≥ v,
σB ≥ v (the mirror g-row: constant +kt), the ROW u ≥ −t
(the mirror r-row), the 6 box walls; C(9,4) = 126 vertex
solves per LP; 35 LPs). Parts and CHECK COUNT (recounted
at code-write):

- P42-0: s(0) = 0 (7 families) = 7
- P42-A: mirror dn closed vs LP at t = −1/2, −1/4 (7×2)
  = 14
- P42-B: mirror up closed vs LP at t = 1/4, 1/2 (7×2)
  = 14
- P42-C: THE DUALITY ARITHMETIC: mirror_dn(α,β) ==
  orig_dn(α,−β) ∧ mirror_up(α,β) == orig_up(α,−β) at
  t = ±1/4 (7×4) = 28
- P42-D: the balance points f(w*) == g(−t,w*) == closed
  at t = −1/4 (7; D19 flagged arithmetic-only) = 7
- P42-E: the classification sign faces at both dn t
  (7×2) + the order arithmetic (7) = 21
- P42-F: the D19 both-sides symmetry s⁺(t) == s⁻(−t)
  (composite) + C₀ = kβ arithmetic = 2
- P42-G: the MD23 mirror retreat (−t, ta): f = g = 0 = 1
- P42-H: the sum faces (6 edge families: S⁺ = −2b′ > 0,
  S⁻ = 0, k-blind, c = −k) (6×2) = 12

TOTAL: 106 checks.

PREDICTIONS (pre-registered, §4 verbatim). FAILURE
HANDLING: any FAIL → preserve verbatim
(-runN-FAILED/-runN-CRASH), diagnose, correct with a dated
(p42-k) note, re-run; never edit a prediction silently.

Post-run note (added after the run): the registered
probe 42 ran 106/106 FIRST-RUN CLEAN (the static count
106 recomputed at code-write matched the draft:
7+14+14+28+7+21+2+1+12; no crash files; 37 exact 4-var
LPs). The predictions all stood: every mirror closed form
matched the global LP at every grid t for all seven
families (the composite checks LP == table == closed);
THE DUALITY certified twice — at the arithmetic level
(mirror_dn == orig_dn at the flipped β, and mirror_up ==
orig_up, at t = ±1/4 for all seven families: 28 faces)
and at the LP level (all mirror LP values equal the
frozen original tables: MD18/MD20/MD21/MD22 = the
probe-40 grids, MK1 = the probe-41 K1 grid, D19 = the
probe-38 grid); the balance points exact (MD18 (−5/24,
1/96), MD20 (−5/22, 3/88), MD21 (−5/28, −3/112), MD22
(5/24, −1/96), MD23 (−1/4, 0) — the mirror retreat,
MK1 (−5/12, 1/48), D19 (−3/20, −1/16) — arithmetic-only
at b′ = 0 as flagged); the classification faces (orders
2/3/match/piece-quiet, the mirror sign conventions); the
MD23 retreat face (f = g = 0 at (−t, ta) = (1/4, −1/4));
the D19 both-sides symmetry (s⁺(t) == s⁻(−t), s = −t²);
the k-blind, c = −k sum faces. The second hand
(ses_e0daa5c17ffeyDGIsGZigYthhs) completed SILENTLY with
no text — the fourteenth launch failure, the third
consecutive completed-empty; the main-agent twice-hand
fallback was the second hand. Records: M007 addendum 32;
STATE finding 91; CRITIC-PROTOCOL unit 39; the cycles
bracket.
