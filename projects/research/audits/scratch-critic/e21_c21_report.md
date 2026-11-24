# C21 Chronology / No-Bias Audit — exp-021 (REGION-at-d3)

Date: 2026-11-18 · Auditor: C21 subagent (read-only git audit; this report is the only file written)
Scope: commit order, README diff hygiene, run-1 FAIL artifacts, working-tree cleanliness for
`experiments/exp-021-region-at-d3/`.

---

## Item 1 — Commit order: 4f49f82 → 73aee09 → 69584eb → d5245e8

**VERIFIED**

`git rev-list --ancestry-path --reverse 4f49f82..d5245e8` returns exactly:

```
73aee0975f0acd216785418938be02c7c30a25a6
69584ebfb21d0abb0f2b2ac22756f737d1e95360
d5245e883e24abbd48b3e873027807833dcd48f3
```

`git log --format='%h %p %ci %s' 4f49f82~1..d5245e8` confirms the linear parent chain:

| commit | parent | timestamp (+0100) | subject |
|---|---|---|---|
| 4f49f82 | 8735242 | 2026-11-18 19:47:23 | registration FROZEN (README + reps3 machinery + probe ALL_PASS 291/291 on 18 witnesses; §0 E-021-pre-1/2) |
| 73aee09 | 4f49f82 | 2026-11-18 19:47:23 | registered run script (committed before execution) — adds ONLY `run_exp021.py` (219 insertions, `git show --stat`) |
| 69584eb | 73aee09 | 2026-11-18 19:51:08 | E-021-1: run-1 FAIL preserved (238/18227, nu=-1 dupe class); corrected four-class CELLS registration; 3 witnesses added; re-probe ALL_PASS 339/339 |
| d5245e8 | 69584eb | 2026-11-18 19:53:46 | run-2 ALL_PASS: 18227/0 checks, 952 nets, 143.0s |

Chronology corroboration: 73aee09 contains only the run script (no output artifacts); the run-1
output artifacts (`run-output-run1.txt`, `results/results-run1.json`) appear first in 69584eb
(`git log --oneline -- ...run-output-run1.txt ...results-run1.json` → 69584eb only). File mtimes
are consistent (run script 19:47, run-1 output 19:49–19:50, correction commit 19:51, run-2 19:53).
The frozen README at 4f49f82 still reads "NOTHING OF THE REGISTERED SWEEP HAS RUN"; STATUS is
updated to the run-1-FAILED state only at 69584eb. No evidence of any execution before the
script-commit 73aee09.

## Item 2 — README diff 4f49f82 → 69584eb scope

**VERIFIED**

`git diff --stat 4f49f82 69584eb -- experiments/exp-021-region-at-d3/README.md`:
1 file changed, **75 insertions(+), 26 deletions(-)** (101 changed lines).

The diff contains exactly **9 hunks** (`@@` headers at old lines 26, 185, 211, 264, 277, 288, 299, 330, 370),
all within the documented E-021-1 correction scope:

1. `@@ -26,6 +26,41 @@` — **§0 append**: the full E-021-1 entry (run-1 FAIL record, diagnosis, corrected
   four-class CELLS values A/B 791/727/661/661, C 1771/1579/1381/1381, explicit list of corrections applied).
2. `@@ -185,24 +220,32 @@` — **§3.2 CELLS ν-class counts** three→four classes (k_(0,1) split into ν ∉ {0,−1} vs
   ν ∈ {0,−1}; non-prism Σk 13 (ν ∉ {0,−1}) / 10 (ν ∈ {0,−1})) — only the CELLS counting prose.
3. `@@ -211,9 +254,9 @@` — **§3.2 expected-bytes_CELLS table** header annotation + table widened from
   three columns (ν>0 | ν<0 | ν=0) to four (ν>0 | ν<0, ν≠−1 | ν=0 | ν=−1), each with values 791/727/661/661
   and 1771/1579/1381/1381; plus the d=2-coincidence note.
4. `@@ -264,7 +307,8 @@` — **§4 header**: "18 witnesses" → "21 witnesses (… three ν=−1 dupe-class witnesses added by E-021-1)".
5–7. `@@ -277,6 +321,7 @@`, `@@ -288,6 +333,7 @@`, `@@ -299,6 +345,7 @@` — **§4 witness additions**: exactly one
   new row per family, `(1,3,−1) [E-021-1]`, embedded/tilted CELLS `4,4,36,661`, non-prism `10,8,43,1381`.
8. `@@ -330,8 +377,10 @@` — **§5 P-D wording only**: piecewise-table reference restated over four classes,
   with run-1 recorded as data (238 FAILs). Adjacent P-C, P-E, P-F prediction lines untouched in this hunk.
9. `@@ -370,9 +419,9 @@` — **STATUS**: probe-complete text replaced by run-1-FAILED status with pointer to
   preserved artifacts.

Deleted-line review (all 26 `-` lines): every removed line belongs to the three-class CELLS tables
(§3.2 k/Σk/ΣC prose, expected-bytes table, §3 summary bytes column), the "18 witnesses" §4 header,
the old three-class §5 P-D wording, or the old STATUS paragraph. **No other prediction (P-A, P-B,
P-C, P-E, P-F, M-formula, REGION/NET ops/bytes constants 14/35/202/352, 21/48/396/464, margins) is
edited anywhere in the diff** — constants re-appear unchanged on the `+` side. No silent edits.

Corroborating: the sibling code fix `git diff 73aee09 69584eb -- .../run_exp021.py` (19 lines) is
exclusively `CELLS_BY_NU` three→four classes (adds `"neg1": (4,4,661)` / `(10,8,1381)`) and the
`nu_class()` dispatch adding the `nu == -1` branch — i.e., the same documented correction, nothing else.

## Item 3 — Run-1 FAIL artifacts

**VERIFIED**

Existence: `experiments/exp-021-region-at-d3/run-output-run1.txt` (7,626 bytes) and
`experiments/exp-021-region-at-d3/results/results-run1.json` (279,933 bytes) both exist and were
committed in 69584eb (fail-preserving commit; `git log` for both paths shows 69584eb as the adding
commit) and are unmodified in the working tree (see Item 4).

`run-output-run1.txt` content audit:

- Lines beginning `FAIL`: **exactly 238** (`grep -c '^FAIL'` = 238). The only other line containing
  "FAIL" is the final verdict line `RUN: FAIL` (line 271) — so total `grep -c 'FAIL'` = 239, of which
  238 are per-check FAIL lines, matching the summary `checks: 18227   fails: 238`.
- Check distribution: `P-D sum_k` = 119, `P-D bytesC` = 119 (uniq count) — **only these two checks**
  fail; no other check name appears in any FAIL line.
- Net distribution: FAIL lines are 102 A + 102 B + 34 C = 238, covering exactly **119 distinct nets**
  (51 A + 51 B + 17 C, consistent with the README's "51 A + 51 B + 17 C"), i.e., 119 nets × 2 checks.
- ν distribution: all 238 FAIL tuples have third coordinate `−1`
  (`sed` extraction of tuples → `awk -F','` third field: 238 × `-1`, zero anything else).
- Summary block: `checks: 18227 fails: 238`, `nets: 952 wall: 147.9s`, Part A/B/C each → 1 canonical
  REGION object, final `RUN: FAIL`, `wrote results/results.json` (run-1 path later preserved as
  results-run1.json per the commit).

`results/results-run1.json` independent corroboration (parsed with python3):

- Top level: `n_checks 18227, n_fails 238, n_nets 952, verdict FAIL, wall 147.9`.
- 952 rows across parts A/B/C; ν distribution per part: 119 rows each for ν ∈ {−1, −1/2, −2, 0, 1, 1/2, 2, 3/2}.
- Exactly **119 rows with nu == '-1'** (51 partA + 51 partB + 17 partC); their actual machine values are
  `(sum_k, bytesC)` = (4, 661) for 102 embedded/tilted rows and (10, 1381) for 17 non-prism rows —
  precisely contradicting the old three-class registration (Σk 5 → 727 / Σk 13 → 1579 for generic ν<0)
  and matching the corrected four-class table.
- All 833 non-ν=-1 rows: `grid_fails == 0`, no FAIL anomalies — confirming nothing else failed.

Conclusion: run-1 shows exactly 238 FAILs, all at ν=−1 nets, only on the two checks `P-D sum_k`
and `P-D bytesC`, and the artifacts are preserved as committed.

## Item 4 — Working tree clean for the directory

**VERIFIED**

`git status --porcelain experiments/exp-021-region-at-d3/` returns **no output** (exit 0): no
modified, staged, deleted, or untracked files under the experiment directory (the on-disk
`__pycache__` is git-ignored and does not appear). Untracked files exist only under
`audits/scratch-critic/` (scratch artifacts of the parallel audit chunks themselves — e.g.
`a21_rerun.sh`, `e21_b21_*`, `e21_*_ref.*` — plus this report), none inside the audited experiment
directory and none modifying any registered exp-021 artifact. The full-repo `git status --porcelain`
shows these `audits/scratch-critic/` files and nothing else.

---

## Verdict

**All four items VERIFIED — no issues found.** Chronology is strictly 4f49f82 (freeze) → 73aee09
(script, before execution) → 69584eb (E-021-1 correction with run-1 FAIL artifacts preserved) →
d5245e8 (run-2 ALL_PASS); the README diff is exactly the documented E-021-1 correction scope
(75+/26−, 9 hunks, no silent edits to other predictions); run-1 artifacts exist and show exactly
238 FAILs at ν=−1 on only `P-D sum_k`/`P-D bytesC` (119 nets × 2, corroborated independently by the
JSON); the experiment directory is clean in the working tree.
