# E40 — the (λ23)/probe 25 μ7 type-table laws (recompute chunk)

**Date:** 2026-11-19, session 25, twentieth unit (second chunk of the
continuation).
**Target:** the registered (λ23) corroboration of μ7 on D4 branch_A —
math/m007_sidefree_probe25.py (run-1 ALL PASS 87).
**Artifacts:** audits/scratch-critic/e40_recompute.py,
audits/scratch-critic/e40_recompute-out.txt, against the registered
probe + math/m007_sidefree_probe22.py (the D4 forms, AM_TAB).

## Verdict

**PASS 220/220** (fresh stdlib-only exact-Fractions implementation;
NO imports of any probe module or repo code; exit 0; zero FAILs).

Check census (220 = the true per-check count):
- I: the corner identity at all 20 cells — B|slice == c₀t + t·s − 2q,
  re-derived by restricting the ORIGINAL 3-variable form
  (a = (−1,−1,t), c = −4+2t+c₀t) to the auditor frame
  x = (q−2, q−2, s−2): grad (−2, t), const c₀t (20).
- CF: the three closed forms from the exact square solves at all 20
  cells: up-tie v = J/(3+t), release-tie v = c₀t/(3−t), wall-tie
  v = J/(1+t) (60).
- P25-7: at all 20 cells the max over the FOUR hand families (each
  box-feasibility-checked, each FULLY capped over the seven live
  entries) == AM_TAB (20) AND == the exact vertex-enumeration LP
  margin (20). The hand table is COMPLETE on D4 branch_A.
- GATE: at all 20 cells, the up-tie and release-tie points are
  box-feasible EXACTLY iff their v ≥ 0 (40) — the regime gates are
  the feasibility boundaries.
- P25-8 the census: at all 20 cells the predicted-regime family
  attains the max with the predicted face count r (t=0 → corner r=2;
  up c₀>−2 → up-tie r=0; up c₀=−2 → wall r=1; down c₀<0 → release
  r=0; down c₀≥0 → corner r=2) (20).
- The per-regime laws: P25-1 (t=0: corner active ⊇ {B, bx1p, bx3p}
  all 0, and F = 0 too) (8); P25-2 (up c₀>−2: active ⊇ {B, G, bx1p},
  v = J/(3+t); the wall family's capped value strictly below the
  margin) (12); LAW4 (the wall family never attains when its v > 0)
  (6); P25-3 (up c₀=−2: the single tight wall is the q-wall
  (grad (1,0)); active == {B, G} exactly; v = J/(1+t) < 0; cap
  inactive with bx1p = 0 > v) (4); P25-4 (down c₀=0: m = 0, r = 2,
  BOTH closed forms vanish) (2); P25-5 (down c₀=2: corner active ==
  {B} exactly, m = c₀t; release v < 0 and box-infeasible) (4);
  P25-6 (down c₀ ∈ {−1,−2}: release active ⊇ {B, bx1p, bx3p},
  v = c₀t/(3−t) > 0) (4).

## What was re-derived from scratch

- The auditor frame (q, s) with q = u+2 = x₁+2, s = x₃+2 (the box
  rows q, s ∈ [0,4]) — the frame-origin lesson from E39 APPLIED from
  the start this time: the parameters are measured as the positive
  slacks, so the walls are q, 4−q, s, 4−s.
- The corner identity B|slice = c₀t + t·s − 2·q by exact restriction
  of the original form (not by copying the registered statement).
- The seven live entries (the six σ-signed slacks dedup to four on
  the A-slice: x₁+2 = x₂+2 = q, 2−x₁ = 2−x₂ = 4−q) + B, F, G.
- The four hand families as EXACT square solves (3×3 in (q, s, v)),
  each with the honest FULL cap (min over all seven live entries at
  the family point), box-feasibility via the four walls.
- The LP: exact vertex enumeration over 3-subsets of [walls ∪
  (entry − v) rows] (11 rows) — the E37/E39 architecture, rewritten
  fresh.
- The census r = the tight-wall count at the predicted-regime
  candidate; the active set = the live entries whose value equals
  the family max there.

## First-hand hand derivations (auditor, independent of the machine)

- The three closed forms re-derived on paper from the corner
  identity before coding: up v(3+t) = J; release v(3−t) = c₀t;
  wall v(1+t) = J — all three confirmed by the machine solves.
- The up-tie interior gate: s = 2−t−v ≥ 0 ⟺ t(3+c₀) ≤ 6 (slack on
  the grid), so feasibility reduces to q = v ≥ 0; the release gate
  q = s = v ∈ [0,4] ⟺ v ≥ 0 (v ≤ 4 slack). The machine gate checks
  confirm the equivalence cell-by-cell.
- Spot cells: c₀=0 t=1/4 → 7/52 (up-tie); c₀=−2 t=1/4 → −1/20 (wall,
  with up −1/52 and release −2/11 both infeasible); c₀=−1 t=−1/2 →
  1/7 (release, v = c₀t/(3−t) = (1/2)/(7/2)); c₀=2 t=−1/2 → −1
  (corner, m = c₀t, release −2/7 < 0 infeasible); c₀=0 t=−1/2 → 0
  (quiet corner, release v = 0 degenerate AT the corner point);
  t=0 → 0 (corner, active ⊇ {B, q, s, F} all 0). All match the
  machine and AM_TAB.
- The wall-family cap: when v_wall < 0 the full cap equals v exactly
  (F = 2−2t−v > v and s, 4−s > v), reproducing the registered
  "min(v, 0)" shorthand in the silent regime; when v_wall ≥ 0 the
  tight q-entry caps at 0 (and sometimes F caps lower, e.g. c₀=2
  t=1/2: F = −1/6), so the wall never attains against a positive
  margin — LAW4 confirmed mechanically at all 20 cells.

## Census honest note (attainer multiplicity)

At t = 0 and at down c₀ = 0 the max is attained by MORE than one
family (e.g. at t = 0 the up-tie point (q,s) = (0,2) also attains 0
with r = 1; at down c₀ = 0 the release point IS the corner, r = 2).
The registered probe's P25-1/P25-8 are statements about ITS
cand_gen's selected attainer; this audit reformulates them as the
mathematical existence claim: the predicted-regime candidate attains
the max with the predicted r and the stated active-set properties.
That claim is confirmed at all 20 cells; the census values (2, 0, 1,
0, 2) are realized by the predicted-regime candidates. No
discrepancy with the registered run.

## Audit-side process notes

- NO mathematical slips this chunk: the E39 frame-origin lesson
  (parameters measured from the node base point / as positive
  slacks) was applied from the start, and the first run was clean.
- One trivial code literal (an escaped-quote syntax error in the
  check helper) caught by the interpreter before any run; fixed; no
  intermediate output existed. Recorded honestly.
- No registered value needed correction. The registered probe-25
  run (ALL PASS 87) is corroborated by an independent engine at a
  finer per-check granularity (220 checks).

## Provenance

Per the standing one-launch-then-fallback discipline: ONE subagent
launch (background, ses_e0e63c954ffeNEswtkQFa49LlR) with the full
E40 spec, working on separate e40_sub_* files; the main-agent fresh
implementation was written and run immediately without waiting (the
E34–E39 pattern). Subagent outcome (RESOLVED): COMPLETED WITH NO
TEXT RESPONSE AND NO FILE WRITTEN — the SIXTH consecutive silent
infra death (E34/E36/E37/E38/E39/E40); no relaunch performed per
the discipline. The main-agent fallback is the governing provenance
for this chunk's verdict.
