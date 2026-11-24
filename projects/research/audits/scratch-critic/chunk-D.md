# CHUNK D — record-discipline audit of exp-015

You are an independent audit agent with no prior context. Verify the
record-integrity claims about the experiment
exp-015-admissible-sign-census in the repo at
/Users/yannikheizmann/github/research. Do not invent problems; a
no-issue verdict is a fine outcome. A FLAW requires demonstrated
evidence.

CHECKS:
D1. Read
    /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/analysis.md
    and confirm it claims: (a) run 1 caught a stratum split
    (C_IIb-edge, 9+3 by nu-sign) via the key-uniformity check;
    (b) run 1 had two check-implementation bugs (P-D empty-set
    equality with 976 false bads; P-A overwrite aggregation);
    (c) run 1's output is preserved.
D2. Verify the preserved artifact: read
    /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results-run1.json
    (a large JSON; you may use python to load it) and confirm:
    - P_H_reduction -> key_uniform_bad contains "CIIb-edge"
    - P_D_eps1 -> n_bad is 976
    - P_A_classes shows the observed count for CIIb-edge as 3 (the
      aggregation-bug symptom) while the predicted is 12
    - ALL_PASS is false
D3. Read the README's corrections section
    /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/README.md
    and confirm SEVEN corrections are recorded (1 bloom/undercount,
    2 M-R eps1, 3 axis fold, 4 wall-automorphism law, 5 U/C merge,
    6 stratum member counts 16/12/56/12, 7 the C_IIb-edge0 nu-split),
    plus the run-code errata note and the model-refinement note.
D4. Read the final results
    /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results.json
    and confirm ALL_PASS is true and P_H_reduction -> key_uniform_bad
    is empty.
D5. Honesty cross-check: does analysis.md's section 6.5 record TWO
    post-commit proof-text errata (E-1: Thm eps-A's T1-survivor
    gap; E-2: Thm eps-B's F0 "output weight 0" disjunct) as
    self-caught, and state that the census data was never affected?
    (It should.)

Write your findings to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-D.md
(per-check verdicts with the exact evidence you saw, then a final
line "OVERALL: <N> FLAW / <N> VERIFIED" describing any FLAW).

Do not modify any repository file except out-D.md. Do not run git.
Reply with "D-DONE" and the OVERALL line.
