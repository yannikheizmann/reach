# M007 probe 51 — DESIGN DRAFT (the dim ≤ 1 port unit —
# THE MULTI-ROW dim ≤ 1 CLOSED FORMS: the confined
# dual-sup law + the coupler boundary; MC5 the single-row
# witness, now the k ≥ 1 multi-row theory)

2026-11-19. Standing context: addendum 35 (λ44; MC5 =
the parallel-tie mechanism witness, s⁻ = (γ_bind − b₁)t
= t; the dichotomy: the fire requires the B⁰ > 0 zone
CONFINED to the tying row's wall — parallel tie vs
transversal endpoint-touch); addendum 27 (λ36; the
dim-free cone slope law); addendum 40 (λ49; the queue
head restated: "the dim ≤ 1 port — the general
multi-row closed forms, the MC5 mechanism witness").

## 0. The question and the answer

**QUESTION (the port item).** Addendum 35 Part D(b)
localized the (λ10) mechanism at d = 3 to the dim ≤ 1
stratum and named the general multi-row closed forms
the standing port item. Concretely: with TWO OR MORE
cutting rows on a confined film (the B⁰ > 0 zone
squeezed onto ℓ_B), what is s(t) in closed form? Does
the single-row die law s⁻ = (γ_bind − b₁)t generalize —
which row binds, what happens at opposed motions, does
the transversal pinch (the measure-zero alternative of
the dichotomy) follow the same law, does a MOVING B
change the closed form, and where exactly does any
candidate general law BREAK?

**ANSWER — THE CONFINED DUAL-SUP LAW (L-51a).** On the
confined stratum, the max-min factors across the two
branches:

    s(t) = min( sup_{x∈M′_t} σA_t , sup_{x∈M′_t} σB_t )

— the max of the min equals the MIN OF THE PER-BRANCH
SUPREMA. The inequality s ≤ min(sups) is trivial; the
equality is the content, and its mechanism is the
SLICE FREEDOM: the σB-sup is attained on the binding
cap's slice {x₃ = cap(t)} with x₁ FREE along it, so
the A-branch can always be BALANCED onto the slice
(the Cramer balance x₁ = 2 + (σB-sup − jet·x₃)/(1+t),
feasible in the box down side); up side, when the
balance needs x₁ > 2 (blocked by the box), the A-branch
itself is the min and its own sup is attained AT the
σB-slice with σB above it — equality again. The law is
NOT a universal LP identity (the opposed pair A = x₁, B
= −x₁ on the box: s = 0 < min(sups) = 2 — cited as the
out-of-stratum scope boundary), and it is NOT
consequence-free within the stratum: a COUPLING row
that pins x₁ on the σB-slice below the balance level
breaks the slice freedom and the law FAILS with a
genuine dip (MR7: s = 2t(1+t) < min(sups) at t =
−1/4; boundary equality at t = −1/2 where the balance
lands exactly ON the coupler wall). The multi-row die
laws then fall out as the σB-sup closed forms: the
per-side binding row is the TIGHTEST cap, s = min(0,
σB-sup) on the A-collapsed families, and the
closed-form σB-sup = (B-scale)·min_j(γ_j t) for
parallel ties, = the apex height for the transversal
pinch.

## 1. The setting (the probe-45 geometry, verbatim)

Box [−2,2]³, A_t = (1+t)(x₁−2) (the A-collapse: σA ≤ 0
on the box, = 0 only on the facet x₁ = 2), B = x₃ (ℓ_B
= {x₃ = 0}; variants with moving B below), base cap
8+t−x₂−4x₃ ≥ 0, extra cutting rows per family. TS =
(−1/2, −1/4, 0, 1/4, 1/2). Region M′_t = box ∩ base cap
∩ rows. s(t) = max over M′_t of min(σA_t, σB_t), exact
Fractions. All seven films are CONFINED: L̄ = {x₁=2} ∩
M′_0 ∩ {B⁰ ≥ 0} lies ON ℓ_B (every facet vertex has x₃
= 0), the B⁰ > 0 zone EMPTY — the F3c boundary stratum.

## 2. The seven families (MR = multi-row dim ≤ 1)

All share A = (1+t)(x₁−2) and the base cap unless
stated. Extra rows (convention: c + c₁x₁+c₂x₂+c₃x₃ ≥ 0):

- **MR1** (the same-direction tie pair, γ = (1,2)):
  rows x₃ ≤ t, x₃ ≤ 2t. Both walls tied along ℓ_B at
  t = 0; the TIGHTEST cap binds per side (up: t ≤ 2t
  binds γ₁; down: 2t ≤ t binds γ₂) — the per-side
  binding-row SWITCH of the (λ10) map, now on a dim-1
  film at d = 3.
- **MR2** (the opposed pair, γ = (1,−1)): rows x₃ ≤ t,
  x₃ ≤ −t. Both walls tied along ℓ_B; the region caps
  at x₃ ≤ −|t|: BOTH sides die.
- **MR3** (the coincident transversal pinch): rows
  x₃−x₂ ≤ t, x₃+x₂ ≤ t. Both walls cross ℓ_B at the
  SAME point (0,0) from opposite transversal sides;
  the film at θ₀ is the single point (0,0) (dim 0 —
  the dichotomy's measure-zero alternative REALIZED);
  the σB-sup is the apex height t.
- **MR4** (moving B, single tie): row x₃ ≤ t; B_t =
  (1+t)·x₃. The moving-B correction: σB-sup = (1+t)·t.
- **MR5** (moving B + the tie pair): rows x₃ ≤ t, x₃ ≤
  2t; B_t = (1+t)·x₃. σB-sup = (1+t)·min(t,2t).
- **MR6** (the generic jet, the MC3-type face): rows
  x₃ ≤ t, x₃ ≤ 2t; A_t = (1+t)(x₁−2) + t·x₃ (A¹|F =
  x₃ ≢ 0 — the A-collapse BROKEN). Up side the box
  blocks the balance (x₁ = 2 + (t−t²)/(1+t) > 2) and
  the A-branch caps: σA-sup = t² up (attained at
  (2,·,t) with σB = t > t²), −2t down (attained at
  (2,·,−2) with σB = −2 below the min) — the dual-sup
  law's up-side mechanism exercised.
- **MR7** (the coupler, the NEGATIVE CONTROL): rows
  x₃ ≤ t (the tie) and x₁+x₃ ≤ 2+3t (the coupler; its
  t = 0 facet restriction COINCIDES with ℓ_B's, but at
  t ≠ 0 it pins x₁ on the σB-slice: x₁ ≤ 2+3t−x₃, so on
  x₃ = t: x₁ ≤ 2+2t — BELOW the balance level 2+t/(1+t)
  exactly when (c−1)(1+t) > 1 with c = 3, i.e. when
  2(1+t) > 1 ⟺ t > −1/2: at t = −1/4 (2·(3/4) = 3/2 >
  1) the balance is BLOCKED strictly below the wall; at
  t = −1/2 (2·(1/2) = 1) the boundary — the balance
  lands exactly ON the coupler wall; for t < −1/2 (off
  the grid) the pin would stop biting). The slice
  freedom FAILS and the dual-sup law with it; the
  closed form is the COUPLER-WALL BALANCE — the Cramer
  tie system {(1+t)(x₁−2) = x₃; x₁+x₃ = 2+3t} (D ∝
  2+t): s⁻ = 3t(1+t)/(2+t), attained at (2+3t−x₃*,
  x₂, x₃*) with x₃* = 3t(1+t)/(2+t) — the min RIDES
  the coupler wall BELOW the tie slice (x₃* ≤ t ⟺
  t ≥ −1, always on the grid; equality exactly at
  t = −1/2, the boundary cell where the balance lands
  ON the slice). The die is STEEPER than min(sups) =
  min(0, t) at t = −1/4 (s = −9/28 < −1/4).

## 3. The registered tables (hand-derived twice; frozen
BEFORE the run; entries s(t) at TS order (−1/2, −1/4,
0, 1/4, 1/2))

    MR1: (−1,  −1/2, 0, 0,    0   )
    MR2: (−1/2, −1/4, 0, −1/4, −1/2)
    MR3: (−1/2, −1/4, 0, 0,    0   )
    MR4: (−1/4, −3/16, 0, 0,   0   )
    MR5: (−1/2, −3/8,  0, 0,   0   )
    MR6: (−1,   −1/2,  0, 1/16, 1/4 )
    MR7: (−1/2, −9/28, 0, 0,   0   )

Hand derivations (the twice-done balance/cap logic):
MR1 down s = σB-sup = 2t (balance x₁ = 2+2t/(1+t) ∈
box; t=−1/2: x₁ = 0); up the strip alive: s = 0. MR2:
σB-sup = min(t,−t) = −|t|, balance feasible both sides
(down x₁ = 2+t/(1+t); up x₁ = 2+(−t)/(1+t) ≤ 2 ✓). MR3
down: σB-sup = t (apex (0,t); balance x₁ = 2+t/(1+t));
up: strip alive, 0. MR4 down: σB-sup = (1+t)t, balance
x₁ = 2+((1+t)t)/(1+t) = 2+t ∈ box. MR5 down: (1+t)·2t,
balance x₁ = 2+2t. MR6 down: σB-sup = 2t, balance x₁ =
2+(2t−2t²)/(1+t) = 2+2t(1−t)/(1+t) (t=−1/4: 7/6;
t=−1/2: −1); up: the box blocks the balance, the
A-cap: s = σA-sup = t² (attainer (2,−2,t), σB = t >
t²). MR7 down: the coupler-wall balance s = 3t(1+t)/
(2+t) (the Cramer tie {(1+t)(x₁−2) = x₃; x₁+x₃ =
2+3t}; the min rides the coupler wall below the tie
slice to x₃* = 3t(1+t)/(2+t) ≤ t with equality only
at t = −1/2; t=−1/4: x₃* = −9/28, x₁* = 11/7, σA =
σB = −9/28; t=−1/2: x₃* = −1/2 = t, x₁* = 1, the
boundary); up: strip alive, 0. [DATED CORRECTION
2026-11-19, pre-run, caught by the second hand: the
first draft wrote x₁* = 31/28 — an arithmetic slip
(2 + 3t − x₃* = 2 − 3/4 + 9/28 = 44/28 = 11/7, not
31/28); the balance VALUE σA = σB = −9/28 was already
correct and is untouched.] PRE-REGISTRATION
SPOT-CHECK (the "probe before registration" step,
2026-11-19): an independent throwaway R⁴ epigraph
vertex enumeration (temp file, NOT the probe engine,
never part of the record's machinery) confirmed all
35 table cells EXCEPT MR7 t = −1/4, where it caught
the first hand pass's error — the slice vertex value
2t(1+t) = −3/8 is NOT the max; the ridge descends the
coupler wall to the balance −9/28. The hand re-
derivation above is the corrected second pass; the
frozen table carries −9/28. The spot-check also
confirmed the σB-sup forms (L-51b), the σA-sup forms
(L-51c), and the dual-sup law's eq/neq pattern on all
35 cells BEFORE freezing.

## 4. The laws registered

- **(L-51a) THE CONFINED DUAL-SUP LAW**: s(t) =
  min(σA-sup, σB-sup) at ALL 30 cells of MR1–MR6. The
  equality mechanism: the slice freedom (the σB-sup
  slice leaves x₁ free for the A-balance, or the
  A-sup's own attainer carries σB above the min).
- **(L-51b) THE σB-CAP FORMS**: σB-sup per family:
  MR1/MR6: min(t, 2t); MR5: (1+t)·min(t, 2t); MR2:
  min(t, −t); MR3: t; MR4: (1+t)·t; MR7: t — all 35
  cells (exact vertex enumeration of the sup; affine ⟹
  vertex-attained). [DATED CORRECTION 2026-11-19,
  pre-run, caught by the genuine second hand
  (ses_e0cdcf56dffei2eA24ZMoGJnQG): the first draft
  grouped MR5 with MR1/MR6 as min(t, 2t), dropping
  MR5's moving-B factor (1+t) — the frozen TABLE
  (T1/MR5) was already correct (−1/2, −3/8, 0, 0, 0,
  consistent with the scaled form); the form line
  only is corrected. The spot-check script had the
  scaled form throughout.]
- **(L-51c) THE σA-CAP FORMS**: MR1–MR5, MR7: 0 (the
  A-collapse, box x₁ ≤ 2); MR6: −2t down / t² up / 0
  at t = 0 — all 35 cells.
- **(L-51d) THE COUPLER-WALL BALANCE (MR7's closed
  form)**: s⁻ = 3t(1+t)/(2+t) EXACTLY (both down
  cells — the Cramer tie {(1+t)(x₁−2) = x₃;
  x₁+x₃ = 2+3t}, D ∝ 2+t), s⁺ = 0; the dual-sup law
  FAILS at t = −1/4 (s = −9/28 < min(sups) = −1/4)
  and HOLDS at t = −1/2 (boundary: s = min(sups) =
  −1/2, the balance landing exactly ON the tie
  slice), HOLDS at t ∈ {0, 1/4, 1/2} (up: s = 0 =
  min(0, t) ≥ 0).
- **(L-51e) THE MULTI-ROW DIE LAW (the port's headline
  specialization)**: on the A-collapsed UNCOUPLED
  tying families (MR1–MR5), s(t) = min(0,
  σB-sup(t)) with σB-sup = the tightest cap's value —
  the (λ10) per-side binding row = the TIGHTEST wall
  (γ_bind⁻ = argmin over the caps' down-side values),
  the switch (MR1: γ₂ binds down, γ₁ up) changing
  the die slope, the opposed pair (MR2) dying both
  sides, the pinch (MR3) landing in the same law via
  the apex cap, and the moving-B (MR4/MR5)
  multiplying by (1+t) — the
  single-form statement generalizing MC5's s⁻ =
  (γ_bind − b₁)t to k ≥ 1 rows.
- **SCOPE (cited, not machine-registered)**: the
  opposed pair A = x₁, B = −x₁ on the box: s = 0 <
  min(sups) = 2 — the dual-sup law is NOT a universal
  LP identity; the confined geometry is load-bearing.
  The MR7 coupler is the IN-stratum boundary: the law
  needs the slice-uncoupling hypothesis.

## 5. The machinery (fresh engine, the probe-45
conventions verbatim)

- fam51(name, t) → A, B, cons (BOX + base cap + rows),
  rows (the extra rows). Exact Fractions; no numpy, no
  floats, no randomness; CPU-first; single process.
- VR-1: s_cand = max over Vert(M′_t) (3×3 Cramer
  vertex enumeration) ∪ the A=B balance-plane
  candidates (pairs of cons + balance) of min(σA, σB).
- The dual: s_k4 = the direct R⁴ K_t-vertex enumeration
  (epigraph lift; independent check) — P51-2: VR-1 ==
  s_k4 at all 35 cells.
- The facet census: facet_cons (box x₂/x₃ walls + ALL
  row restrictions incl. the base cap — the probe-45
  run-1 lesson + B⁰ ≥ 0); facet_census vertex
  enumeration; maxarea for the dim faces; the tie
  classification rest(r) vs ±rest(B).
- The sup faces: sup σX over M′_t = max over Vert(M′_t)
  of σX (affine ⟹ vertex-attained) — the L-51b/c
  engine.
- Attainers: per (family, t), the hand point checked
  feasible (all cons ∧ box) with min == the table
  entry.

## 6. The count contract (static, from the written
loops; frozen BEFORE the run)

    P51-0   s(0) = 0, all 7 families ........ 7
    P51-1   the seven tables (VR-1) .......... 35
    P51-2   VR-1 == R⁴ dual .................. 35
    P51-3   factoring (7) + sign law (7)
            + attainers feasible/min (35) .... 49
    P51-4   facet verts (7) + dim faces (7)
            + B⁰>0-zone empty (7)
            + tie classification (7) .......... 28
    P51-5   dual-sup law MR1–MR6 (30)
            + MR7 boundary faces (5) ......... 35
    P51-6   σB-sup forms (35) + σA-sup
            forms (35) ....................... 70
                                        ------
    TOTAL ............................... 259

Any FAIL → preserve verbatim (-runN-FAILED /
-runN-CRASH), diagnose, correct with a dated (p51-k)
note, re-run; never edit a prediction silently. Static
count recomputed from the code BEFORE run-1 and any
mismatch with 259 is a pre-run catch (fix before
running).

## 7. Falsifiers (what would refute the unit's claims)

- Any table cell mismatch (P51-1) — e.g. if MR1's
  down value were t (γ₁ binding) not 2t, the
  tightest-cap law dies; if MR2's up value were 0, the
  opposed-pair both-sides-die dies.
- VR-1 ≠ R⁴ anywhere (P51-2) — the candidate machinery
  broken by the multi-row regions (would falsify the
  VR-1 face, not the tables).
- Any dual-sup cell failing on MR1–MR6 (P51-5) — the
  central law refuted at a registered locus.
- MR7 holding at t = −1/4 (the failure cell not
  realized) — the coupler analysis wrong; MR7 failing
  at t = −1/2 (the boundary equality not realized) —
  the boundary analysis wrong.
- Any σB/σA-sup form mismatch (P51-6) — the cap closed
  forms wrong.
- MR3's film NOT the single point, or any family's
  film leaving ℓ_B (P51-4) — the confinement census
  wrong.

## 8. Honest log protocol

Design draft committed BEFORE the implementation and
the run (this file is the registration record). The
genuine second hand (compute-first subagent) reviews
the laws + tables BEFORE the run (the (λ49) pattern);
its verdict recorded here with a dated note. Run
history preserved verbatim: any pre-final crash or
FAIL run kept with -runN-FAILED/-CRASH suffixes and a
dated diagnosis; instrument bugs vs prediction
refutations separated explicitly. Cost accounting
recorded (CPU time, single process).

**[DATED NOTE 2026-11-19 (the genuine second hand,
ses_e0cdcf56dffei2eA24ZMoGJnQG, GLM-5.3#low
compute-first, FIRST TRY — the SEVENTH consecutive
clean landing): verdict — all 35 frozen table cells
(T1) CONFIRMED; the dual-sup law at all 30 MR1–MR6
cells (T4) CONFIRMED; the σA-sup forms (T3) all 35
CONFIRMED; the MR7 pattern (T5: fail exactly at
t = −1/4, boundary equality at t = −1/2) and the MR7
closed form 3t(1+t)/(2+t) (T6) CONFIRMED; the A2
scope counterexample (A = x₁, B = −x₁: s = 0 <
min(sups) = 2) CONFIRMED. TWO DATED CATCHES (both
folded in above, pre-run): (1) the L-51b σB-cap form
line had MR5 grouped with MR1/MR6 — MR5's moving-B
factor (1+t) dropped on the FORM line only (the
frozen TABLE already correct); (2) the MR7 t = −1/4
attainer coordinate x₁* = 31/28 an arithmetic slip
for 11/7. Its A1 REFINEMENT NOTES (the mechanism
story, accepted into the record): the slice is pinned
by the EXTRA x₃-rows (the base cap is slack at
x₂ = −2 — "binding cap" in §0 is loose wording);
the PER-FAMILY BALANCE-FEASIBILITY CHECK is the
load-bearing step the story must make explicit (it
is exactly what separates the law-abiders from MR7's
coupler-blocked balance — omitted from §0's sketch,
asserted by the tables); and MR6's balance equation
carries the t·x₃ term (x₁ = 2 + (σB − t·x₃)/(1+t),
not the bare 2 + σB/(1+t)). Its own engine bugs
disclosed honestly (three, none touching the
T-claims). The probe engine below implements the
registration as corrected.]**

**[DATED RUN-1 NOTE 2026-11-19 (probe 51 run-1:
254/259, 5 FAILs — ALL attainer-point instrument
slips, ZERO prediction refutations; the failed run
preserved verbatim as m007_sidefree_probe51-run1-
FAILED.txt): P1 tables 35/35 PASS, P2 dual 35/35,
P4 census 28/28, P5 the dual-sup law 35/35 (incl.
the MR7 fail-cell/boundary pattern), P6 cap forms
70/70, P3 factoring/sign 14/14, P0 7/7; the count
contract 259 executed exactly. The five FAILs, all
P3(iii): (p51-1) MR3's t ≥ 0 attainer was coded as
the strip families' (2,−2,0) — INFEASIBLE under
MR3's pinch rows (x₃−x₂ = 2 > t); the correct wedge
point (2,0,0) (feasible, min = 0 = table). (p51-2)
MR6's up attainer was caught by the code's generic
t ≥ 0 branch returning (2,−2,0) instead of the
registered A-cap point (2,−2,t) (the draft §3 had
(2,−2,t) throughout — the code alone slipped; the
returned point was feasible with min = 0 ≠ the
table's t²). Both corrected in the attainer function
with dated notes; the predictions UNCORRECTED
(all 35 frozen cells had already passed on the same
run); run-2 launched.]**
