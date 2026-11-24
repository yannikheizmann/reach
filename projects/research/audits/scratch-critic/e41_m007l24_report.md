# E41 — the (λ24)/addendum-16 machine laws (recompute chunk)

**Date:** 2026-11-19, session 25, twentieth unit (third chunk of the
continuation).
**Target:** the bracketed machine claims of M007 §6.7 addendum 16
(math/notes/M007-wall-taxonomy.md) — the conventions, the child-trace
check, the window, and the backstops.
**Artifacts:** audits/scratch-critic/e41_recompute.py,
audits/scratch-critic/e41_recompute-out.txt, against the registered
tables in math/m007_sidefree_probe22.py (BM_TAB/BDIM/NFDIM rows,
LFM/LGM) and the addendum text.

## Verdict

**PASS 75/75** (fresh stdlib-only exact-Fractions implementation;
NO imports of any probe module or repo code; exit 0; zero FAILs).

Check census (75 = the true per-check count):
- BM ground rows: the fresh branch_B LP == BM_TAB at all 10 cells
  of c₀ ∈ {0, −2} (10).
- Part A (the two conventions, at c₀=0): the θ₀-slice is
  EDGE-HOSTED — x₁ ≡ −2 and x₂ ≡ −2 identically on the t=0 slice
  (1); the two wall slacks ≡ 0 there (the per-t-slice drops) and
  the kept-tent LP == 1 == BM_TAB[F(0)][0] (2); at t < 0 the slack
  x₁+2 = (t/2)w is NOT identically 0 (KEPT), the box domain
  collapses to w = 0 (verified by exact feasible-point scan), and
  the pointwise-0 slacks cap the min: margin == 0 == BM_TAB[F(0)]
  down (6).
- Part B (the child-trace at c₀ ∈ {0, −2}): p* = (−2,−2,−2) —
  the branch_A margin at t=0 is 0 and the CORNER attains it (2);
  p* ∈ R_N(0) (2); p* ∈ R_{C_B}(0) and p* ∈ R_{C_F}(0) (4); the
  active matrix entries at p* == {B, F} — hypothesis (H1) — at
  both c₀ (2).
- Part B4 (the dim patterns, fresh interval-intersection engine —
  each σ-signed matrix entry + box slack an affine w-constraint;
  empty ⟹ None, single point ⟹ 0, interval ⟹ 1): BDIM[F(0)] ==
  (0,0,1,1,1), BDIM[F(−2)] == (1,1,1,None,None), NFDIM[F(0)] ==
  (None,None,0,1,1), all 15 cells; each pattern NOT constant (3);
  the (down, θ₀, up) triples (0,1,1) [e=B] and (None,0,1) [e=F]
  (2); the I4 CONTRAST: dim R(θ₀) = 1 at c₀=0 DESPITE the
  kept-tent value V = t_C(0) = 1 > 0 (1); the same θ₀ dim 1 with
  V = 1 at c₀=−2 (1).
- Part C (the window): the hosting slack x₁+2|slice = a(t) +
  b(t)·w with a(0) = b(0) = 0, and a(t) = c₀t/2, b(t) = t/2
  exactly (degree 1 ≤ 2) at both c₀ (4); the peel-side windows: at
  c₀=0 down the domain collapses (lo == hi == 0) with the window
  top 0 and the margin ≤ 0; at c₀=−2 up the domain == [2,4] with
  the x₁+2 window [0, t] and the margin ≤ t (8); the firing
  divergences: |BM[F(0)]down − 1|/|t| == 1/|t| exactly (2 → 4)
  and |BM[F(−2)]up − 1|/t == (1+t)/t exactly (3 → 5) (2).
- Part B/D backstops: the fresh leaf evaluations LFM[F(0)] == (t, t,
  2) and LGM[F(0)] == (t − t²/2, t − t²/2, 2) at t ∈ {−1/2, −1/4,
  0} (6); the W-jump divergences |m−2|/|t| == 5 → 9 and 21/4 →
  73/8 (2).

## The supplementary finding (honest strengthening)

The registered Part D names TWO machine instances (c₀=0 down,
c₀=−2 up — the GAP A cells). The window LEMMA as proved claims
firing on EVERY peel side with V > 0. The audit therefore also
checked the other two live sides of the two hosted instances:
- c₀=0 UP: m(t) == t(2−t)/(2+t) (the fresh LP: 7/36, 3/10) with
  |m−1|/t == 29/9 → 7/5 growing as t ↓ 0;
- c₀=−2 DOWN: m(t) == c₀t/(2−t) (the fresh LP: 2/5, 2/9) with
  |m−1|/|t| == 6/5 → 28/9 growing as |t| ↓ 0.
All four live sides diverge — exactly what the lemma predicts. No
registered claim is contradicted; the record's two instances are
special cases of a four-for-four signature. (The closed forms
t(2−t)/(2+t) and c₀t/(2−t) were re-derived by hand from the
branch_B slice data before the machine check: the x₁+2-ride vs G
balance and the ride-vs-F balance respectively.)

## What was re-derived from scratch

- The branch_B/N_F/branch_A frames + the leaf pinned points from
  the D4 forms (the E39 architecture, rewritten fresh); the k=1/k=2
  margin LPs.
- The interval-intersection dim engine (NEW — a different method
  from E37's engine: k=1 regions as exact rational interval
  intersections), reproducing all three registered dim rows.
- The region-membership evaluations at p* (the child-trace (i)/(ii)
  checks as point verifications).
- The window coefficients by exact restriction of the x₁+2 form.
- The leaf backstops via the pinned-point evaluation with the
  value-based 0-drops.

## Audit-side process notes

- Three pre-run CODE fixes (a Unicode-operator syntax slip in the
  p* frame solve, a dead line from an earlier draft, and the corner
  evaluation's entry list extended from matrix-only to all live
  entries) — all caught at write-time review before any run; the
  first successful run was clean. No mathematical slips; no
  registered value corrected.
- One LOG-REPAIR during checkpointing (a cycles.md edit that
  initially consumed the E40 bracket's opening instead of
  appending; caught immediately on tail inspection and restored —
  the final log verified clean: the E40 DONE bracket with the
  subagent resolution folded in, then the E41 bracket). Recorded
  honestly.

## Provenance

Per the standing one-launch-then-fallback discipline: ONE subagent
launch (background, ses_e0e618a0bffexeKqhNQYFmJ989) with the full
E41 spec, working on separate e41_sub_* files; the main-agent fresh
implementation was written and run immediately without waiting (the
E34–E40 pattern). Subagent outcome (RESOLVED): COMPLETED WITH NO
TEXT RESPONSE AND NO FILE WRITTEN — the SEVENTH consecutive silent
infra death (E34/E36/E37/E38/E39/E40/E41); no relaunch performed
per the discipline. The main-agent fallback is the governing
provenance for this chunk's verdict.
