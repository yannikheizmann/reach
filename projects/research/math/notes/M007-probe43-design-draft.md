# M007 probe 43 — DESIGN DRAFT (the x₂-coupled clean
# chart, (λ42) — THEOREM E: the two one-sided coupling
# laws (the c₂ effective-tilt shift; the d₂ firing law) +
# the both-coupled counterexample: the naive crossing-line
# lemma FALSE, the (iii) case OPEN)

Status: DESIGN (passes 1–2 complete at draft-write, honestly
dated; the pass-2 Fraction-arithmetic assist cross-checked
ALL hand tables pre-draft — recorded in the pass log as at
(λ40): the tables were hand-derived first, the assist only
confirmed arithmetic, the LP engine untouched
pre-registration; by Theorem D one derivation covers both
charts). Date: 2026-11-19. Queue authority: addenda 30–32 —
the x₂-coupled general case (the last clean-chart
generalization).

## 0. The question and the answer

The (λ39)–(λ41) clean theory assumed the x₂-direction
uncoupled. The queued question: what do x₂-couplings in
the σ-entries' t-tilts do to the quiet laws? THE ANSWER,
twice-handed: the couplings split into exactly two
one-sided regimes with EXACT closed forms, plus a genuine
negative result at the boundary:

- **The d₂-coupling (in the carrier σB¹) is FORBIDDEN on
  the edge-quiet slice**: the sum gains d₂x₂, S⁻ =
  −2|d₂| < 0, and (the sign convention s⁻ ≈ S⁻·t,
  cross-checked against D16's frozen law t+t²: S⁻ = 1 ⟹
  s⁻(−1/4) = −3/16 < 0) the down margin fires
  LOUD-POSITIVE at first order. The exact law is derived
  anyway (Theorem E(ii)).
- **The c₂-coupling (in the slack entry σA¹) is FREE and
  acts ONLY as the effective-tilt shift a ↦ a − 2|c₂|
  (down) / a + 2|c₂| (up)** (Theorem E(i)): the ENTIRE
  uncoupled theory — the closed forms, the Puiseux
  classification, the order-3 coincidence, the edge-match
  — transfers verbatim along the a-axis; the b′ = 0
  piece-quiet is c₂-ROBUST; the edge-match is NOT
  c₂-robust (destroyed at fixed a) but PERSISTS on the
  shifted plane (restored at a + 2|c₂|), with the match
  point at the x₂-box edge.
- **The both-coupled case (iii) resists the naive
  analysis**: the crossing-line lemma (max min = the
  crossing-line max) is FALSE — a counterexample INSIDE
  the chart family (t = 1/4: (α,β,a,b′,c₂,d₂,k) =
  (0,0,−4,−4,8,4,1): the true margin 4 at the corner
  (−2,2) vs the crossing-line max 3). The exact
  both-coupled law is OPEN (queued).

## 1. The x₂-coupled chart

σA_t = −(1+αt)w + c₂t·x₂ + ta; σB_t = −k(1+βt)u + b′tw +
d₂t·x₂ + kt (c = k); region = box ∩ {u ≥ t}; the piece
P = {u = 0, −2 ≤ w ≤ 0, x₂ ∈ [−2,2]}. THE SUM: sum = σB¹ +
k·r¹ = −kβu + b′w + d₂x₂: on P: inf = min(0, −2|d₂|): the
EDGE-QUIET slice forces **d₂ = 0** (else S⁻ = −2|d₂| < 0:
loud at first order, outside the slice). S⁺ = −2b′,
S⁻ = 0 — both c₂-INVISIBLE (the sum does not see σA¹).

## 2. THEOREM E(i) (the c₂-law; d₂ = 0; both sides exact)

**Reduction.** g_s(w) = −kβt² + b′tw is x₂-free, so for
fixed w: max over x₂ of min(σA(w,x₂), g_s(w)) =
min(max_{x₂} σA(w,·), g_s(w)) = min(σA(w, x₂*), g_s(w))
with **x₂* = 2·sign(c₂t)** (σA's x₂-slope c₂t). ∎
**Statement.** With a_eff := a − 2|c₂| (down, t < 0) resp.
a + 2|c₂| (up, t > 0):
- DOWN: **s⁻(t) = t²((a−2|c₂|)b′ − kβ − αkβt)/(1+(α+b′)t)**
  (the tent at w* = t(a−2|c₂|+kβt)/(1+(α+b′)t), x₂* =
  2·sign(c₂t)).
- UP: **s⁺(t) = min(2 + (2α+a+2|c₂|)t, −kβt² − 2b′t)**
  (the far corner (t, −2, x₂*)).

**The classification shift.** The whole (λ39)/(λ40)
theory transfers with a → a−2|c₂|: the order-2 coefficient
((a−2|c₂|)b′−kβ); the order-3 coincidence (a−2|c₂|)b′ =
kβ (coefficient −αkβ unchanged); the edge-match plane
{α = 0, (a−2|c₂|)b′ = kβ} with the match point **(t,
t(a−2|c₂|), −2·sign(c₂))** — at the x₂-box edge; the b′ = 0
piece-quiet laws c₂-ROBUST (the c₂-term vanishes:
C₀ = −kβ unchanged). The match is destroyed at fixed a
(X4) and restored on the shifted plane (X3).

## 3. THEOREM E(ii) (the d₂-law; c₂ = 0; outside the
slice, exact anyway)

**Reduction.** σA is x₂-free (c₂ = 0), so for fixed w:
max over x₂ of min(σA(w), g_s(w,x₂)) = min(σA(w),
g_s(w, x₂**)) with x₂** = 2·sign(d₂t). ∎
- DOWN (t < 0): g̃(w) = −kβt² + b′tw + 2|d₂t| = −kβt² +
  b′tw − 2|d₂|t: the tent at w* = t(a+2|d₂|+kβt)/D:
  **s⁻(t) = [−2|d₂|t + t²(ab′ − kβ − 2α|d₂| − αkβt)]/
  (1+(α+b′)t)** — the FIRST-ORDER FIRING TERM −2|d₂|t
  (= S⁻·t, S⁻ = −2|d₂|: loud-positive for t < 0) plus
  the corrected second-order term.
- UP (t > 0): **s⁺(t) = min(2+(2α+a)t, −kβt² − 2b′t +
  2|d₂|t)** (the far corner).

NOTE: the d₂-coupling is NOT a pure effective-a shift
(the t²-inner shifts by −2α|d₂|, not +2|d₂|b′, plus the
linear term) — a genuinely different deformation: it
breaks the quietness itself. The |d₂|-symmetry: the laws
depend on d₂ only through |d₂| (X6 = X7 verbatim).

## 4. The (iii) both-coupled case: the naive lemma FALSE

The tempting crossing-line lemma (max_B min(f,g) = max
over {f=g}∩B of the common value, when nonempty) is
FALSE. COUNTEREXAMPLE, inside the chart family at t = 1/4:
(α,β,a,b′,c₂,d₂,k) = (0,0,−4,−4,8,4,1): the slice problem
is min(−w+2x₂−1, −w+x₂) on [−2,2]²; the crossing line is
{x₂ = 1} with common value −w+1, max 3 (at w = −2); but
the true max of the min is **4** at the corner (w,x₂) =
(−2,2) (σA = 5, σB = 4), where the g-maximizing corner
carries σA above the crossing value. The exact
both-coupled law (the epigraph-LP vertex analysis) is
OPEN — queued as the (iii) item.

## 5. The duality note

Theorem D extends verbatim: c₂ and d₂ live in the
σ-entries' t-tilts; the 1-var/2-var reduction and the
slice functions are chart-independent, so
s[+1](t; β, c₂, d₂) = s[−1](t; −β, c₂, d₂) — one
derivation covers both charts (as promised in addendum
32's queue note).

## 6. The controlled specimens (the verified tables; grid
down (−1/2, −1/4), up (1/4, 1/2), balance at t = −1/4)

(i)-families (d₂ = 0):
- **X1** (−1,−1,1,−1,|c₂|=1,1): D18 LIFTED off the
  coincidence (order 2 +): dn (5/16, 3/32); up (9/16,
  5/4); balance (w*, x₂*, v) = (1/8, −2, 3/32).
- **X2** (−1,−1,3,−1,1,1): the SHIFTED ORDER-3 (a: 1 → 3
  restores the coincidence): dn (1/16, 1/96); up (9/16,
  5/4); balance (−5/24, −2, 1/96).
- **X3** (0,−1,3,−1,1,1): THE SHIFTED EDGE-MATCH: dn ≡
  (0, 0); up (9/16, 5/4); the match point (−1/4, −1/4,
  −2).
- **X4** (0,−1,1,−1,1,1): THE MATCH DESTROYED (the
  D23-class a = 1, c₂ = 1): dn (1/3, 1/10) ≠ 0; up
  (9/16, 5/4); balance (3/20, −2, 1/10).
- **X5** (−1,−1,1,0,1,2): the piece-quiet c₂-ROBUST (J1 +
  c₂): dn (1/2, 1/8); up (1/8, 1/2) = 2t² both sides;
  the balance (1/10, −2, 1/8) — arithmetic-only (the
  degenerate b′ = 0 tent).
(ii)-families (c₂ = 0):
- **X6** (−1,−1,1,−1,|d₂|=1,1): the loud-positive firing:
  dn (13/16, 41/96); up (17/16, 3/2 — the f-cap bites at
  t = 1/2); the crossing (−13/24, −2, 41/96).
- **X7** (d₂ = −1): |d₂|-symmetry: identical tables, the
  crossing x₂** = +2.
STAND (c₂ = d₂ = 0): D18, D23 under the general engine ==
the frozen probe-40 grids.
The (iii) counterexample: the CEx family at t = 1/4: the
slice h(−2,2) = 4 > max_L = 3; the full LP margin == 4.

## 7. Passes (honest log)

PASS 1 (2026-11-19, this window): the d₂-forcing (the sum
law), the sign-convention check (s⁻ ≈ S⁻·t cross-checked
against D16's frozen t+t²: S⁻ = 1 ⟹ −3/16 at t = −1/4 ✓),
the two reductions, both closed forms, the classification
shift, the counterexample discovery. PASS-1 FUMBLES, all
self-caught IMMEDIATELY within the working session and
BEFORE any registration: the X4/X1 conflation (X4's α = 0
changes D — caught by recomputing dn); a kβt² sign slip
in the w*·D crossing check (caught by the −13/24 vs −11/24
mismatch); a 1/20-vs-1/10 arithmetic slip (caught by
re-evaluating F(w_c)); the S⁻ sign-convention wobble
(resolved by the D16 frozen cross-check, not by
relabeling). Process hygiene, NOT design catches (nothing
registered while wrong; the tally stays TWENTY-TWO). PASS
2 (2026-11-19, same window): the value expansions
re-derived term-by-term; every specimen table recomputed
by the Fraction-arithmetic assist script (the (λ40)
precedent — arithmetic confirmation AFTER hand
derivation, BEFORE the draft; all cells matched: the
X1–X7 tables, the balance identities f(w*,x₂*) ==
g_s(w*,x₂*) == closed, the |d₂|-symmetry, the
counterexample 4 > 3). No unsettled items at draft.

## 8. Probe 43 (registration plan; static count pre-run)

File math/m007_sidefree_probe43.py; output …-output.txt;
TS grid; exact Fractions; the 4-var margin LP with BOTH
couplings (the f-row gains c₂t on x₂; the g-row gains
d₂t on x₂); C(9,4) = 126 vertex solves per LP; 39 LPs.
Parts and CHECK COUNT (recounted at code-write):

- P43-0: s(0) = 0 (X1–X7 + D18 + D23 + CEx) = 10
- P43-A: (i) dn closed vs LP (X1–X5 × 2) = 10
- P43-B: (i) up closed vs LP (X1–X5 × 2) = 10
- P43-C: (ii) dn closed vs LP (X6, X7 × 2) = 4
- P43-D: (ii) up closed vs LP (X6, X7 × 2) = 4
- P43-E: (i) balances f(w*,x₂*) == g_s == closed (5;
  X5 flagged arithmetic-only) = 5
- P43-F: (ii) crossings (2) = 2
- P43-G: (i) classification: order arith (5) + signs
  (10) = 15
- P43-H: (ii) firing: S⁻ = −2|d₂| < 0 arith (2) +
  loud-positive signs (4) = 6
- P43-I: the shifted-match faces: X3's match point (1) +
  the X4 destruction pair (1) = 2
- P43-J: the STAND: D18, D23 dn+up under the general
  engine (8) = 8
- P43-K: the (i) sum faces (c₂-invisibility: S⁺ = −2b′,
  S⁻ = 0; X1–X4 × 2) = 8
- P43-L: the (iii) counterexample: h(−2,2) = 4 + max_L =
  3 + 4 > 3 + the LP == 4 = 4

TOTAL: 88 checks.

PREDICTIONS (pre-registered, §6 verbatim). FAILURE
HANDLING: any FAIL → preserve verbatim
(-runN-FAILED/-runN-CRASH), diagnose, correct with a dated
(p43-k) note, re-run; never edit a prediction silently.

Post-run note (added after the run): the registered
probe 43 ran 88/88 FIRST-RUN CLEAN (the static count 88
recomputed at code-write matched the draft:
10+10+10+4+4+5+2+15+6+2+8+8+4 from 24 check call sites;
no crash files; 47 exact 4-var LPs, C(9,4) = 126 vertex
solves each; 89 PASS lines = 88 checks + the ALL PASS
banner, 0 FAILs). The predictions all stood: every
closed form matched the global LP at every grid t for
all seven X-families (the composite checks LP == table
== closed, both sides); the balance identities exact
(X1 (1/8, 3/32), X2 (−5/24, 1/96), X3 (−1/4, 0) — the
shifted match point with f = g = 0, X4 (3/20, 1/10), X5
(1/10, 1/8) flagged arithmetic-only in the label, X6/X7
(−13/24, 41/96) with the x₂**-corner flip verified);
the classification faces (X1/X4 (2,+): the shifted
coefficient 2 ≠ 0; X2 (3,+): the shifted coincidence
(a−2|c₂|)b′ = kβ with αkβ = 1; X3 (match): the
coefficient 0 with αkβ = 0; X5 (pq): b′ = 0 with C₀ =
−kβ = 2 — the c₂-robustness, s = 2t² both sides); the
destruction pair (D23's dn(−1/4) = 0 vs X4's 1/10 ≠ 0);
the firing faces (S⁻ = −2|d₂| < 0; the loud-positive
signs (13/16, 41/96) > 0 both t, both signs of d₂); the
sum faces (S⁺ = −2b′ > 0, S⁻ = 0 — c₂-invisible); the
STAND reduction (D18, D23 under the general engine ==
the frozen probe-40 grids, LP level); the counterexample
faces (h(−2,2) = min(5,4) = 4; the L-max point (−2,1)
with f = g = 3; 4 > 3; the true LP margin == 4). The
second hand (ses_e0da5a9eaffe4AHP7zMHII5I24) completed
SILENTLY with no text — the fifteenth launch failure,
the fourth consecutive completed-empty; the main-agent
twice-hand fallback was the second hand. Records: M007
addendum 33; STATE finding 92; CRITIC-PROTOCOL unit 40;
the cycles bracket.
