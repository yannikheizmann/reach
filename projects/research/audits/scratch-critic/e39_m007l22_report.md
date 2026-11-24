# E39 — the (λ22)/probe 24 candidate-comparison laws (recompute chunk)

**Date:** 2026-11-19, session 25, twentieth unit.
**Target:** the registered (λ22) corroboration of μ2p/μ4p on the machine
family D4(ν; c₀) — math/m007_sidefree_probe24.py (run-1 ALL PASS 513).
**Artifacts:** audits/scratch-critic/e39_recompute.py,
audits/scratch-critic/e39_recompute-out.txt (this chunk), against the
registered probe + math/m007_sidefree_probe22.py (the D4 family and the
margin tables) and the E38 architecture reference.

## Verdict

**PASS 366/366** (fresh stdlib-only exact-Fractions implementation; NO
imports of any probe module or repo code; exit 0; zero FAIL lines).

Check census (366 = the true per-check count; the verdict line is not
grep-counted):

- P24-0 frames: 80 (4 walk nodes × 20 cells: base on the pins, dirs in
  the pins' kernels — all PASS).
- P24-1..4 the three-way comparison: 160 (at every (c₀, t) of the four
  walk nodes: m_cand == m_LP == the registered AM/BM/NFM/NGM table,
  None == None included).
- P24-6 attainment: 70 (at every non-None k ≥ 1 cell: SOME nonsingular
  TIE candidate attains the max with the cap INACTIVE and the relative
  hull test PASSES).
- P24-5 leaves: 40 (LEAF_F/LEAF_G: the k=0 pinned-point evaluation with
  value-based 0-drops == LFM_TAB/LGM_TAB).
- P24-6b the (λ20) ridge witness: 2 (c₀=−2, t ∈ {1/4, 1/2}: the branch_A
  attainer IS the one-wall + (B,G)-tie candidate at u = −2 with
  v = −t²/(1+t) — the point (−2, −t/(1+t)), i.e. the registered witness).
- P24-7 the saddle + winner specimens: 14 (c₀=0, t ∈ {1/4, 1/2}: the
  bare (B, F, x₁+2) crossing value t²/(3−t) (1/44, 1/10), the crossing
  interior, the hull FAIL on {g_B, g_F, g_x₁p}, the integer ascent
  d = (1, 10) with all three directional derivatives > 0 ((1/2, 10, 1)
  at t=1/4; (3, 10, 1) at t=1/2), the value below the margin, and the
  winner (B, G, x₁+2) tie value J/(3+t) with hull weights exactly
  (1, t, 2)/(3+t) — (4/13, 1/13, 8/13) and (2/7, 1/7, 4/7)).

## What was re-derived from scratch

- The D4(ν; c₀) forms: A = x₁−x₂, B = −x₁−x₂−4+t(x₃+2)+c₀t,
  F = x₃+2−t, G = −x₃−t; box [−2,2]³; the six σ-signed slack entries.
  The σ-structure re-read from the registered source
  (m008_d3_scanner.box_entries(3)): bx%dp = (x_j+2, σ+1), bx%dn =
  (x_j−2, σ−1) — i.e. the effective entry VALUES are {x_j+2, 2−x_j},
  all positive slacks, matching the (λ22) assumption.
- The walk frames: branch_A (k=2, base (0,0,0), dirs (1,1,0)/(0,0,1),
  entries B,F,G), branch_B (k=1, base (c₀t/2−2, c₀t/2−2, −2), dir
  (t/2,t/2,1), entries F,G), N_F (k=1, base (−2,−2,t−2), dir (1,1,0),
  entries B,G), N_G (k=1, base (−2,−2,−t), dir (1,1,0), entries B,F);
  LEAF_F (pins A,B,F; entries G+slacks), LEAF_G (pins A,B,G; entries
  F+slacks).
- node_margin_box's conventions re-read from the registered source
  (probe 8): the vacuity drop is `grad == 0 AND const == 0` — the
  identically-zero-ON-THE-SLICE rule (per-t-slice), which at k = 0
  degenerates to the value-based drop automatically; the box domain
  rows are x_j(w) ∈ [−2,2] — i.e. the WALLS of the LP/generator are the
  six restricted slack functions ≥ 0 (duplicates deduped; constant
  wall < 0 ⇒ empty domain ⇒ None).
- The LP engine: exact vertex enumeration over all (k+1)-subsets of
  [wall rows ∪ (entry − v) rows] (the E37 architecture, rewritten
  fresh) — m_LP.
- The μ2p-B generator: all SQUARE (r walls + s entries, r+s = k+1,
  s ≥ 1) tie systems (nonsingular; v_c = the common tie value; capped
  value = min over ALL live entries at the candidate point) + the
  corner evaluations (k walls; value = the live-entry min at the
  vertex); feasibility = the point ∈ slice ∩ box — m_cand. The
  equality m_cand == m_LP at every cell is the machine check of the
  generator's COMPLETENESS (μ2p-B); it is not automatic: the two
  engines optimize differently (the generator caps at candidate
  points; the LP maximizes v subject to all entries), and a generator
  gap would show up as a strict inequality. None found — 80/80 cells.
- The relative hull test (μ2p-A): the minimal face of slice∩box at the
  attainer (tight walls), the tangent space T = ∩ ker grad(tight
  wall), projections of the ACTIVE entries' restricted grads onto T,
  0 ∈ conv via exact Carathéodory (≤ dim+1 points; dim-0 faces pass
  trivially). At all 70 non-None k ≥ 1 cells SOME attaining tie
  candidate with cap inactive passes — including the two structural
  archetypes hand-verified below.
- The leaf evaluation: exact 3×3 solve of the pins for the pinned
  point (r_F = (J_F/2−2, ·, t−2), r_G = (J/2−2, ·, −t), both
  re-derived), value-based 0-drops, min of the rest.

## First-hand hand derivations (auditor, independent of the machine)

- The saddle: solving B = F = x₁+2 = v on the branch_A slice gives
  v(t−3) + t² = 0, i.e. v = t²/(3−t) — 1/44 at t=1/4 ✓ machine ✓
  registered. Hull: αt + β = 0 with β ≥ 0, α ≥ 0 forces β < 0 at t > 0
  — FAIL ✓. Ascent: g_B·d = −2+10t > 0 exactly for t > 1/5 (both grid
  t) ✓.
- The winner weights: 1·g_B + t·g_G + 2·g_x₁p = (−2+2, t−t) = 0 with
  Σ = 3+t ✓ — the unique barycentric solution, matching the machine
  solve exactly.
- The ridge witness (c₀=−2): wall u+2 = 0 with the (B,G) tie gives
  s̃ = −t/(1+t), v = −t²/(1+t) ✓ machine found exactly this candidate
  as the attainer at both t.
- Spot margins re-derived by hand before the run: branch_A c₀=0 t=1/4
  → 7/52; branch_B c₀=0 t=1/4 → 7/36 (the x₁+2-ride vs G balance at
  w = 14/9); branch_B c₀=−2 t=1/2 → −1/2 (the w ≥ 2 wall domain); N_F
  c₀=2 t=1/4 → 3/16 (the B-vs-u balance at u = 3/16); N_G c₀=0 t=1/4
  → 7/48; N_G c₀=2 t=−1/2 → −9/4 (the u = 0 evaluation, B decreasing).
  All six match the machine and the registered tables.
- The dead cells: N_F down (8 cells) via the constant wall x₃+2 = t <
  0; branch_B c₀=2 down (2 cells) via the ride wall vs w ≥ 0
  infeasibility — both engines return None exactly there ✓.

## Audit-side slips caught BEFORE any verdict (no registered value
touched)

Both slips were the (p20-1)/(p23-1) frame-origin class — now the THIRD
instance; the standing rule stays: constants and domains are
frame-origin data; the w/u-parameters are measured from the NODE BASE
POINT, never from the box origin.

1. The N_G c₀=2 down cell: my first hand reconstruction used u ∈
   [−2,2] and got 7/12 vs the registered −9/4. Re-reading the
   registered node_margin_box source showed the domain rows are
   x_j(w) ∈ [−2,2] — with the N_G base (−2,−2,·) the u-domain is
   [0,4]. The registered −9/4 (= B at u=0, J) was RIGHT; my
   reconstruction was wrong. Caught pre-run, against the source.
2. The branch_B c₀=−2 up cell: my first hand value −1/10 forgot the
   x₁+2 wall (w ≥ 2), which caps the margin at −1/2 (G at w=2).
   Again the registered table was right.

No correction to any registered artifact was needed. The registered
probe-24 values and the (λ22) laws are INDEPENDENTLY CORROBORATED:
the finite square-system generator is complete on the full D4 walk
(m_cand == m_LP at all 80 walk cells), attainment is always at a
nonsingular tie candidate with the cap inactive and the relative hull
passing (70/70), the saddle specimen is a genuine non-attaining
hull-failing crossing with a feasible integer ascent (2/2 grid t),
and the leaf tables reproduce from the pinned-point evaluation (40/40).

## Provenance

Per the standing one-launch-then-fallback discipline: ONE subagent
launch (background, ses_e0e6631c8ffeZexiyuoRzSnX6e) with the full E39
spec; the main-agent fresh implementation was written and run
immediately without waiting (the E34–E38 pattern). Subagent outcome
(RESOLVED): COMPLETED WITH NO TEXT RESPONSE AND NO FILE WRITTEN — the
FIFTH consecutive silent infra death (E34/E36/E37/E38/E39); no
relaunch performed per the discipline. The main-agent fallback is the
governing provenance for this chunk's verdict.

## Counting-convention note

366 = the number of per-check PASS lines (grep -c "^PASS" = 366); the
final verdict line is additional. The E38 report's convention (the
registered "90" = 89 PASS lines + the verdict line, grep-inclusive)
does NOT apply here: the registered probe-24 "513" and this audit's
"366" are both true check counts in their respective scripts.
