# CHUNK A — mechanical re-run audit

You are an independent verification agent with no prior context. Work
from the repo at /Users/yannikheizmann/github/research.

TASK:
1. Run: cd /Users/yannikheizmann/github/research && python3 experiments/exp-015-admissible-sign-census/run_exp015.py
   (pure Python, exact rational arithmetic, no internet; ~5-30 s).
2. Record whether it prints "ALL_PASS: True" and the per-prediction
   PASS lines (P-A, P-A2, P-B/C, P-D, P-E, P-F, P-G, P-H).
3. Spot-compare against the stored results file
   /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results.json:
   the "P_A_classes" predicted_counts and observed_counts must agree
   with each other and with the fresh run's reported counts; the
   "ALL_PASS" field must be true.
4. Write your findings (the command's full output, the three
   comparisons, and a one-line verdict PASS or FAIL with reasons) to
   /Users/yannikheizmann/github/research/audits/scratch-critic/out-A.md

Do not modify any repository file except out-A.md. Do not run git.
