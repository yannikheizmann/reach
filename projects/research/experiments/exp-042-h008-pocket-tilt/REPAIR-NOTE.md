# REPAIR-NOTE — exp-042 wall-class census (λ138, 2026-11-22)

The descriptive data in `results/exp042-results.json` is TAINTED —
the census's frozen wall-jump conventions (the shared rep
pattern-table route) UNDER-DETECT wall functionality. Established
at the λ94 CATCH-1 adjudication (orchestrator commit 8865d22); the
records here are FROZEN: never retro-edited, kept clearly labeled.

The corrected per-net, per-wall class table — produced by
re-implementing the orchestrator's exact sampling-free
second-difference test (the TRUE standard,
`audits/scratch-orch-l94verify/`) and reproducing its committed
battery outputs EXACTLY (F0 gate: 0 failures; ε-robustness
falsifier passed; no floats in the decision path) — lives in:

  audits/lambda138-exp042-trueclasses/

  - `report.md` — the full repair record (F0/L1/L2/L3/L4 layers,
    dated; honest verdict incl. all reconstruction decisions and
    provenance notes)
  - `l138-trueclasses.json` — the corrected per-wall class table
    (all 45 nets; recorded class, TRUE class, exact TRUE jump
    values, segment/sample counts, miss directions)
  - `l138-strata.json` — TRUE strata + exact flat-cell analysis
  - `l138-bars-l34.json` — the bars and H019 notions re-read

Headline corrections (full detail in the lane report):

- 44 walls across the cohort are not-live→functional under TRUE
  classes (20 on the T1∪T3 cohort, 11 on T4, 13 on the control);
  1 wall is functional→not-live (fold-a1-s2 wall 7).
- **fold-a2-s2's stratum changes: out-of-pocket →
  structural-in-pocket** (all 10 walls truly CK-const; exact
  pocket flat cells present) — the T1∪T3 sip fraction is 2/14, not
  1/14. fold-a0-s0's sip classification stands. No bar verdict
  changes (BAR-1 still fails at 2/14 ≪ 2/3; BAR-2 holds, 2/14 >
  0/7; BAR-3 holds, 33/94 battery-rule / 23/94 census-strict,
  both < 1/2).
- Wall-class note: the recorded classes are ±2-box classes (this
  census's LO/HI); the TRUE classes are ±4-box classes (the
  matched comparators' box per the battery README §5).
