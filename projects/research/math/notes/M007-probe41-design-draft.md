# M007 probe 41 — DESIGN DRAFT (the k ≥ 2 interplay at the
# clean edge-quiet level, (λ40) — THEOREM C_k: the k-general
# edge-quiet closed forms + the k-SCALING of the Puiseux
# classification)

Status: DESIGN (passes 1–2 complete at draft-write, honestly
dated; the k = 1 reduction cross-checked against the frozen
probe-40 output; registration after the second hand; NO
registered machine run before registration). Date: 2026-11-19.
Queue authority: addendum 28 (G) item (iv) — the k ≥ 2
interplay; addendum 30's queue carries it.

## 0. The question and the answer

The (λ37) configuration defined the coincidence constant k:
σX⁰ = −k·r⁰_j, k > 0 — and Theorems A/B were stated general
in k, but EVERY registered specimen had k = 1 (D15–D23). The
queued question (iv): how does k ≥ 2 interact with the
quiet laws? THE ANSWER, twice-handed:

- **The FIRST-ORDER law is k-BLIND**: S⁺ = −2b′, S⁻ = 0 —
  independent of k (the sum's k·r¹ term is forced by the
  edge-quiet condition c = k, which exactly cancels the
  carrier's own k-scaled tilt).
- **The SECOND-ORDER-AND-BEYOND laws SCALE LINEARLY in k**:
  C₀ = −kβ; the order-2 coefficient ab′−kβ; the order-3
  coincidence ab′ = kβ with coefficient −αkβ; the edge-match
  retreat (t, ta) with the k-scaled slope.
- The k = 1 reduction is Theorem C VERBATIM (the frozen
  probe-40 grids are the STAND faces).

## 1. The k-general clean chart

Coordinates (u, x₂, w); σA_t = −(1+αt)w + ta; **σB_t =
−k(1+βt)u + b′tw + kt**; σ = (−1,−1); region = box ∩
{u ≥ t}; the piece P = {u = 0, −2 ≤ w ≤ 0} (the zero plane
of σB⁰ = −ku is STILL {u = 0} for every k > 0 — k scales
the steepness, not the geometry; Z₀ is k-blind). THE SUM
(Theorem A): sum = σB¹ + k·r¹ = (−kβu + b′w + c) + k(−1) =
−kβu + b′w + (c−k): on the piece, sum = b′w + (c−k), so the
EDGE-QUIET condition forces **c = k** (the constant of σB_t
is exactly kt) and b′ < 0: sum = b′w ≥ 0 on P, inf = 0 at
the both-zero edge — S⁺ = −2b′, S⁻ = 0, BOTH k-BLIND. This
is the (iv) headline: the k-scaled carrier and the k-scaled
constant cancel EXACTLY in the first-order law.

## 2. THEOREM C_k (the k-general edge-quiet closed forms;
both sides exact, global)

**Statement.** At the k-general edge-quiet slice (c = k,
b′ < 0, k > 0), for |t| ≤ 1/2 with 1+αt > 0, 1+βt > 0:
- UP (t > 0): **s⁺(t) = min(2 + (2α+a)t, −kβt² − 2b′t)**.
- DOWN (t < 0): **s⁻(t) = t²(ab′ − kβ − αkβt)/(1 + (α+b′)t)**,
  attained at (u, w)(t) = (t, t(a+kβt)/(1+(α+b′)t)).

**Proof (twice-hand; the (λ39) structure verbatim with the
k-scales).** UP: σA strictly decreasing in w, σB strictly
decreasing in u (slope −k(1+βt) < 0) and in w (b′t < 0):
the far-corner min at (t, −2): σA(−2) = 2+(2α+a)t; σB(t,−2)
= −k(1+βt)t − 2b′t + kt = −kβt² − 2b′t (the kt cancels). ∎
DOWN: σB maximized in u at the row u = t, where σB(t, w) =
−k(1+βt)t + b′tw + kt = **−kβt² + b′tw** (again the kt
cancels) — strictly increasing in w against σA decreasing:
the tent crossing w* = t(a+kβt)/(1+(α+b′)t), and the value
expansion (term-by-term, both passes):
v·(1+(α+b′)t) = −(1+αt)·t(a+kβt) + ta·(1+(α+b′)t)
= t[−a − kβt − αat − αkβt² + a + αat + ab′t]
= **t²(ab′ − kβ − αkβt)**. ∎ At k = 1: Theorem C verbatim.

## 3. The k-general Puiseux classification + the k-scaled
edge-match

From the down closed form (b′ < 0 fixed, k > 0):
- **ab′ ≠ kβ: ORDER 2**, sign (ab′−kβ).
- **ab′ = kβ (codim-1): ORDER 3**, s⁻ ~ **−αkβt³** — the
  order-3 coefficient SCALES LINEARLY in k. The k-scaling
  face across the registered instances: (α,β) = (−1,−1)
  fixed, k = 1 → −1 (D18), k = 2 → −2 (K1), k = 3 → −3 (K5).
- **ab′ = kβ ∧ αkβ = 0 (codim-2): s⁻ ≡ 0 EXACT — the
  EDGE-MATCH**, planes {α = 0, ab′ = kβ} ∪ {β = 0, a = 0}
  (k > 0 preserved both plane decompositions). The
  contradiction proof mirrors with the k-scale: first
  plane, σA = −w + ta: σA > 0 ⟺ w < ta; σB(t, w) =
  −kβt² + b′tw = b′t(w − at) (β = −ab′/k) — b′t > 0, so
  σB > 0 ⟺ w > at: contradiction; equality at the
  **k-scaled parallel retreat (t, ta)**. Second plane
  (β = 0, a = 0): σA > 0 ⟺ w < 0, σB = b′tw > 0 ⟺ w > 0:
  contradiction; equality at (t, 0). ∎

## 4. The unification (b′ = 0: Theorem B at k ≥ 2)

The b′ = 0 limit of the down law: t²(0 − kβ − αkβt)/(1+αt)
= **−kβt² = C₀t² with C₀ = −kβ** — the general C₀ = −μ·r¹
(μ = −kβ, r¹ = −1) ✓; the first k ≥ 2 piece-quiet
specimen **J1 = (α,β,a,b′,k) = (−1,−1,1,0,2)**: s = 2t²
BOTH sides (the up law: min(2−t, −kβt²) = min(2−t, 2t²) =
2t² at the grid). The piece-quiet level scales C₀ linearly
in k; the k = 1 members D15 (C₀ = 1), D17 (C₀ = 0) stand.

## 5. The controlled specimens (the D18 geometry, the
tilts and k vary)

- **K1** (−1,−1,2,−1,2): ORDER 3 + (ab′ = −2 = kβ, αkβ =
  2): s⁻ = −2t³/(1−2t): dn (1/8, 1/48); up (5/8, 3/2);
  balance (−5/12, 1/48); S⁺ = 2.
- **K2** (−1,−1,1,−1/2,2): ORDER 2 + (ab′−kβ = 3/2):
  s⁻ = t²(3/2−2t)/(1−(3/2)t): dn (5/14, 1/11); up (3/8, 1);
  balance (−3/11, 1/11); S⁺ = 1.
- **K3** (−1/2,−1,1,−3,2): ORDER 2 − (ab′−kβ = −1):
  s⁻ = t²(−1−t)/(1−(7/2)t): dn (−1/22, −1/40); up (13/8,
  2 — the f-cap BITES at t = 1/2); balance (−1/5, −1/40);
  S⁺ = 6.
- **K4** (0,−1,2,−1,2): THE k = 2 EDGE-MATCH (αkβ = 0 ∧
  ab′ = kβ): dn ≡ (0, 0); up (5/8, 3/2); the balance = the
  k-scaled parallel retreat (t, 2t) = (−1/4, −1/2), v = 0;
  S⁺ = 2.
- **K5** (−1,−1,3,−1,3): ORDER 3 + at k = 3 (ab′ = −3 =
  kβ, αkβ = 3): s⁻ = −3t³/(1−2t): dn (3/16, 1/32); up
  (11/16, 7/4); balance (−5/8, 1/32); S⁺ = 2. The
  coefficient-scaling face: D18 −1, K1 −2, K5 −3.
- **J1** (−1,−1,1,0,2): PIECE-QUIET C₀ = −kβ = 2: s = 2t²
  both sides: dn (1/2, 1/8); up (1/8, 1/2); the balance
  formula gives (−3/10, 1/8) — NOTE: at b′ = 0 the tent is
  DEGENERATE (g_t constant in w; the value is attained on
  the segment {w : f(w) ≥ −kβt²}, not a unique crossing);
  the balance face is recorded as arithmetic only.
- **STAND (k = 1, the frozen probe-40 grids re-run under
  the k-general engine)**: D18 dn (1/16, 1/96) up (9/16,
  5/4); D20 dn (1/7, 3/88) up (5/16, 3/4); D21 dn (−1/20,
  −3/112) up (17/16, 3/2); D22 dn (−1/16, −1/96) up (7/16,
  1/2); D23 dn (0, 0) up (9/16, 5/4).
- Ratios: K1 s⁻(−1/4)/t³ = −4/3 = −αkβ/D; K5 = −2.

## 6. Passes (honest log)

PASS 1 (2026-11-19, this window): the k-general chart (the
c = k forcing via the sum), Theorem C_k both sides, the
k-general classification, the k-scaled edge-match proofs,
the C₀ = −kβ unification, the specimen derivations and
grid values, the k = 1 reduction check against the (λ39)
law. PASS 2 (2026-11-19, same window): the value expansion
re-derived term-by-term (the v·(1+(α+b′)t) identity); each
specimen's balance recomputed DIRECTLY (f(w*) evaluated,
not just the closed form) and each up value recomputed at
the far corner directly (K3's f-cap confirmed: f(−2) = 2 <
g at t = 1/2); then a Fraction-arithmetic ASSIST script
(one shell python, NO LP engine, NO probe file) run
PRE-DRAFT to cross-check the hand tables — ALL cells
matched (K1–K5, J1, the D18 k=1 STAND). HONEST NOTE: this
assist is a machine arithmetic confirmation BEFORE
registration, not a derivation — the tables were
hand-derived first; recorded here so the registration is
honest about its evidence chain. No unsettled items at
draft.

## 7. Probe 41 (registration plan; static count pre-run)

File math/m007_sidefree_probe41.py; output …-output.txt;
TS grid; exact Fractions; the probe-40 engine pattern with
the k-parameter (the 4-var margin LP: rows σA ≥ v, σB ≥ v
(the k-scaled g-row), the row u ≥ t, the 6 box walls;
C(9,4) = 126 vertex solves per LP; 55 LPs). Parts and
CHECK COUNT (recounted at code-write):

- P41-0: s(0) = 0 (K1–K5, J1 + the five k=1 STANDs) = 11
- P41-A: down closed form vs LP at t = −1/2, −1/4
  (K1–K5, J1) = 12
- P41-B: up closed form vs LP at t = 1/4, 1/2 (K1–K5,
  J1) = 12
- P41-C: the balance point f(w*) == g(t,w*) == closed at
  t = −1/4 (K1–K5, J1; J1 flagged arithmetic-only) = 6
- P41-D: the classification sign/zero faces at both down
  t (K1–K5, J1 ×2) = 12
- P41-E: the order arithmetic (ab′ vs kβ, αkβ per class;
  J1 piece-quiet C₀ = −kβ = 2) = 6
- P41-F: the order-3 ratio faces s⁻(−1/4)/t³ == −αkβ/D
  (K1, K5) = 2
- P41-G: the k = 1 STAND: D18, D20, D21, D22, D23 down+up
  closed vs LP under the k-general engine = 20
- P41-H: the K4 parallel retreat (t, 2t): f = g = 0 = 1
- P41-I: the sum faces K1–K5: S⁺ = −2b′ > 0 ∧ S⁻ = 0 ∧
  b′ ≤ 0 (k-blindness noted) = 10

TOTAL: 92 checks.

PREDICTIONS (pre-registered, §5 verbatim). FAILURE
HANDLING: any FAIL → preserve verbatim
(-runN-FAILED/-runN-CRASH), diagnose, correct with a dated
(p41-k) note, re-run; never edit a prediction silently.

Post-run note (added after the run): the registered
probe 41 ran 92/92 FIRST-RUN CLEAN (the static count 92
recomputed at code-write matched the draft: 11+12+12+6+
12+6+2+20+1+10; no crash files; one pre-run wiring
blemish — a double-tuple g-row that parsed correctly —
fixed BEFORE the run, no prediction affected). The
predictions all stood: every k-general closed form
matched the global LP at every grid t for all six new
families (the composite checks LP == table == closed);
the k = 1 STAND faces reproduced the frozen probe-40
grids VERBATIM through the k-general engine (20 LP
faces); the balance points exact (K1 (−5/12, 1/48), K2
(−3/11, 1/11), K3 (−1/5, −1/40), K4 (−1/2, 0) — the
k-scaled retreat, K5 (−5/8, 1/32), J1 (−3/10, 1/8) —
arithmetic-only at b′ = 0 as flagged); the classification
faces (orders 2/3/match, signs, the k-scaled ratios −4/3
and −2); the K4 retreat face (f = g = 0 at (t, 2t)); the
k-blind sum faces (S⁺ = −2b′, S⁻ = 0, independent of k).
The second hand (ses_e0dadb11dffepTm6WzEfkq1NuQ)
completed SILENTLY with no text — the thirteenth launch
failure, the second consecutive completed-empty; the
main-agent twice-hand fallback was the second hand.
Records: M007 addendum 31; STATE finding 90;
CRITIC-PROTOCOL unit 38; the cycles bracket.
