# CHUNK B5 — mechanical consistency check of the census counts block

You are an independent verification agent with no prior context. Work
from the repo at /Users/yannikheizmann/github/research.

TASK. Read
/Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results.json
and locate the object P_BC_census -> counts. Its keys are "A>B" for
ordered table-class pairs; each value has "fd" and "full" admissible
counts. Check EVERY entry against this expected table (derived from
the experiment's published registration):

SELF-COUNTS (same class, both levels equal to this number):
  CI, CIo, CIm, CIIa-int, CIIa-edge, CIIb-int, CIIb-edge, CIIb-edge0,
  CIIb-tilted, tilted-axis: 2
  CIII-int, CIII-edge, CIIIp-int, CIIIp-edge: 6
  CIIIo-int, CIIIo-edge: 8
  origin+: 12, origin0: 16, origin-: 12
  UC: 4, R: 4, ID: 2, IL: 1, X: 1

COMPLEMENT PAIRS (both directions, both levels): CIII-int<->CIIIp-int: 6;
  CIII-edge<->CIIIp-edge: 6; origin+<->origin-: 12.

FD LEVEL EXTRA (cross-class, same FD-class — the "strata merge"):
  any pair among {CIIa-int, CIIa-edge}: 2
  any pair among {CIIb-int, CIIb-edge, CIIb-edge0, CIIb-tilted, tilted-axis}: 2
  any pair among {CIII-int, CIII-edge}: 6
  any pair among {CIIIo-int, CIIIo-edge}: 8
  any pair among {CIIIp-int, CIIIp-edge}: 6
FD LEVEL EXTRA (C_III-family x C_III'-family, ALL cross pairs, both
  directions): 6.

EVERYTHING ELSE: 0 at both levels.

Also verify: the same-class pairs satisfy counts[A>A]["fd"] ==
counts[A>A]["full"] (set-equality is claimed elsewhere; here just the
counts), and the total number of class-pair keys is 24*24 = 576.

METHOD: write a small Python script (in your scratch dir
/Users/yannikheizmann/github/research/audits/scratch-critic/ — do NOT
modify repository files elsewhere) that builds the expected table and
diffs it against the JSON. Report ALL mismatches (there should be
none) with pair, level, expected, observed.

Write your findings to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-B5.md
(the script, the mismatch list, the verdict line PASS or FAIL).

Do not run git. Reply with "B5-DONE" and your one-line verdict.
