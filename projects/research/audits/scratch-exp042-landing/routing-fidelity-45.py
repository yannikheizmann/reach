#!/usr/bin/env python3
"""SUPERSEDED 2026-11-21 (do NOT run as-is): the naive rebuild-all-45
design costs ~7.6 h of reps.build (exp-024's own sec_convert records:
rnd-a2-s2 alone 14,659 s). The detector-first replacement completed
INSTEAD, seconds-scale, with a STRONGER conclusion:

  audits/scratch-exp042-landing/detector-screen-45.py screened all
  45 nets with the adjudicated λ92 coincidence detectors:
  44/45 have NO coincidence configuration (certified correct by the
  λ92 §2.5 sufficient-simple condition); 1/45 (fold-a0-s1) was
  flagged with two A!=B regime-B classes and then verified EXACTLY
  clean first-hand: both class lines are coincident-rescued (their
  line_norms match existing walls) and the step-1/2 certified-box
  grid check (M = 219.852) returned 0 fails.

  Conclusion registered: exp-042's census records ride CORRECT
  region machinery for all 45 nets; the λ92 rider is DISCHARGED
  for this cohort. Kept for provenance; the original naive body is
  in git history (commit 6d04f67).
"""
