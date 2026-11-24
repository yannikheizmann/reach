# A20V — Independent audit of the A20 byte-identity re-run claim (exp-020)

**Auditor:** independent audit critic (fresh session, first-hand re-verification)
**Date:** 2026-11-18
**Claim under audit:** A main-agent re-run of `run_exp020.py` (experiment exp-020-d3-wall-inventory) reproduces the committed registered run byte-for-byte (modulo timing lines in stdout and `meta.cost` in results.json), with the committed artifacts restored untouched.

## Verdict

**VERIFIED — no issues found.**

## Evidence per step

### Step 1 — Re-run artifacts and comparison logic

1.1 Read `audits/scratch-critic/e20_a20_rerun.sh` (49 lines). The script:
- Backs up the committed artifacts to `e20-a20-backup-results.json` / `e20-a20-backup-run-output.txt` (lines 11–12),
- Re-runs `python3 run_exp020.py` from the experiment dir with stdout captured to `e20-a20-fresh-run-output.txt` (lines 14–15), deliberately without `set -e` so a FAIL exit still triggers restore + comparison (header comment, lines 4–6),
- Copies the fresh `results/results.json` to `e20-a20-fresh-results.json` (line 17), then restores the committed artifacts via `mv` (lines 19–20),
- Compares stdout with timing lines stripped (regexes `\(\d+s\)$`, `sweep: \d+s$`, `wall time: \d+s$`, `elapsed \d+\.\d+s$`; lines 26–35) and results.json with `meta.cost` popped from both (lines 36–41), printing `A20_VERDICT: PASS/FAIL` (line 47),
- Finally re-checks `git status --short` on the results dir (line 49).

This matches the described procedure (cp backups → re-run → cp fresh results → mv-restore → compare) that was executed step-by-step after the .sh itself was permission-blocked.

1.2 Read `audits/scratch-critic/e20-a20-fresh-run-output.txt` (23 lines). The **last line is exactly `RUN: ALL_PASS`** (line 23). Other content: 408-net Parts A+B sweep with progress/timing lines, P-A5/P-B4/P-C4 probe checks (`18 OK`), P-A5/P-B4/P-C2 measurability lines, and `checks: pass=6071 fail=0` (line 21) with `total wall time: 251s` (line 22).

1.3 Read `audits/scratch-critic/e20-a20-fresh-results.json` (large file, spot-checked structure: `fails: []`, `meta` with `cost` = `{"part_C_seconds": 79.9, "parts_A_B_seconds": 153.0, "wall_seconds": 250.9}`, `partA`/`partB`/`partC` row data). Consistent with the fresh stdout (e.g. P-A5 keys=18 / changes=266 / coincidences=0 matches `partA.P-A5_report`).

1.4 **Re-ran the comparison myself** (python snippet loading `experiments/exp-020-d3-wall-inventory/results/results.json` and `audits/scratch-critic/e20-a20-fresh-results.json`, popping `"cost"` from both `meta` dicts):
- committed cost: `{'part_C_seconds': 85.3, 'parts_A_B_seconds': 157.1, 'wall_seconds': 260.6}`
- fresh cost: `{'part_C_seconds': 79.9, 'parts_A_B_seconds': 153.0, 'wall_seconds': 250.9}`
- **`IDENTITY minus meta.cost: True`** — the two dicts are equal after removing only `meta.cost`. No other keys differ (a key-level diff loop confirmed no `DIFFERS` lines).

### Step 2 — Committed artifacts are the originals

2.1 `git status --short experiments/exp-020-d3-wall-inventory/results/` → **empty output** (no modifications, no untracked files): the backup/restore cycle left the committed results directory exactly as committed.

2.2 `git log --oneline -1 -- experiments/exp-020-d3-wall-inventory/results/results.json` → **`e14f483`** "exp-020: registered run ALL_PASS (6,071 checks / 0 fails / 952 nets / 260.6 s) ...". Matches the required commit hash and the committed cost dict above (260.6 s wall).

### Step 3 — Fresh stdout vs committed run-output.txt (timing lines ignored)

Re-ran the comparison myself with a python snippet stripping only lines matching `\(\d+s\)$` / `sweep: \d+s$` / `wall time: \d+s$`:
- committed lines: 12 | fresh lines: 12 (after stripping)
- **`STDOUT_IDENTITY (timing-stripped): True`** — the line lists are exactly equal; no diff hunks.

## Verified list

- The `.sh` script logic matches the individually-executed steps and is sound (backup → run → copy → restore → compare; no `set -e` so restore happens even on FAIL).
- Fresh run stdout's last line is `RUN: ALL_PASS`, with `checks: pass=6071 fail=0`.
- Fresh `results.json` equals the committed `results.json` **identically after popping `meta.cost` from both** (verified by my own independent comparison; the only difference anywhere is the timing values inside `meta.cost`).
- Committed artifacts are untouched originals: `git status --short` on the results dir is empty; last commit touching `results/results.json` is `e14f483`.
- Fresh stdout equals committed `results/run-output.txt` after ignoring only the three timing-line patterns `(NNNs)`, `sweep: NNNs`, `wall time: NNNs`.

No issues found; the byte-identity claim (modulo the stated, reasonable timing exceptions) is confirmed first-hand.

A20V: VERIFIED
