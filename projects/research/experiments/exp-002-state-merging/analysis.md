# Exp-002 Analysis

Date: 2026-11-16 · Exact arithmetic (Fraction) · raw data: `results/results.json`.

## Verdict against pre-registered predictions (hypotheses/H001-…md)
- **PR1 (random nets: little/no merging): CONFIRMED, unambiguously.**
  S_2/F_1 = 1.000 on all 8 random configs: every feasible layer-1 prefix
  induces a *distinct* carried state (7/7, 11/11, 16/16, 18/18 …). Output
  merging is also nil-to-negligible: S_3 = F_2 on 6/9 configs; small dedup
  only where dead-at-output or coincident units exist (12/16, 32/35, 5/6 on
  the degenerate/tie-heavy configs).
- **PR3 (cross-validation of the state recursion): CONFIRMED.** Full-pattern
  feasible counts F_2 match pilot-001's independent brute enumeration on
  every config (10, 10, 16, 28, 15, 35, 50, 63, 6) — the prefix-recursion
  code path (layer-1 units' forms independent of later layers, per H001 P1)
  is consistent end-to-end.

## Secondary observations
- Feasible layer-1 prefixes are sparse relative to 2^{w_1}: 7/8, 11/16,
  16/32, 18/64 — geometric consistency filtering is strong already at the
  first hidden layer, in a 2-D box.
- Consequently the DADD on these toy nets has S_2 ≤ 2^{w_1} nodes at level 2
  with NO merging benefit; its value here is structural (canonical reachable
  state set), not size reduction. As pre-stated in H001: with S_l = F_l the
  diagram degenerates toward the pattern tree.
- The degenerate hand-built net collapses 6 patterns → 5 output maps (a
  dead-at-output unit) — the only exact ties observed.

## Consequence for the programme (decision D008)
- The trained-net case (PR2) is now the single decisive test of H001's
  compression claim → **exp-002b**: train tiny nets (numpy SGD) on synthetic
  2-D tasks; measure S_l with exact arithmetic via *level-wise* DADD
  construction (feasible prefixes per level, grouped by state), which also
  extends to 3 hidden layers without full-pattern enumeration.
- Control group: same-architecture random nets (already measured here).
- If trained nets also show merge ratio ≈ 1, H001's C2 is refuted in the
  toy regime and the programme pivots: state-merging joins the negative
  results; effort shifts to (a) the interpretability/canonicity value of the
  reachable-state view (C1), (b) E2 point-location compute claims, and
  (c) E3/E4 (tropical normal forms, canonicalization) pending Fronts C/D.

## Limitations
- Random nets, 2 hidden layers (the level-wise construction for deeper nets
  is exercised in exp-002b), d=2, small box, no training dynamics measured.
