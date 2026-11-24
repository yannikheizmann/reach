# A18 RE-RUN AUDIT — exp-018-exact-rep-efficiency (independent critic, 2026-11-18)

## Exact commands run (cwd = experiments/exp-018-exact-rep-efficiency)
1. `python3 probe_smoke.py > audits/scratch-critic/a18-probe-rerun.txt 2>&1` — exit 0
2. `cmp probe-output.txt audits/scratch-critic/a18-probe-rerun.txt` — exit 0
3. `python3 run_exp018.py > audits/scratch-critic/a18-run-rerun.txt 2>&1` — exit 0
4. `diff <(grep -v "wall-time\|^  \.\.\." audits/scratch-critic/a18-run-rerun.txt) <(grep -v "wall-time\|^  \.\.\." run-output.txt)` — exit 1 (details below; filtered copies kept as a18-run-rerun-filtered.txt / a18-registered-filtered.txt)

## Probe outcome
- cmp: **byte-identical** (exit 0, no output). probe-output.txt tail = `checks: 447  fails: 0` then `PROBE ALL_PASS`. Required markers present.

## Run outcome
- Both filtered outputs are 14 lines; unfiltered files are 19 lines each (filtered-out = 4× `  ... N/408` progress + `total wall-time`: 21.5 s vs 20.3 s).
- Filtered diff exit 1: differences on 4 lines, **only** in embedded wall-clock `sec` values:
  - `[D2]`/`[D3]`/`[D4]`: sec 0.02/0.04/0.02 (rerun) vs 0.03/0.07/0.03 (registered); pieces/walls/M/d2d identical on all.
  - P-F line: `sec total 17.9 med 0.046 max 0.119` vs `16.9 med 0.045 max 0.076`; `dim2d med 99 max 116` identical.
- All other 10 filtered lines byte-identical, incl. D1/D1p/D5 rows and check block. Rerun contains `ALL_TABLE_CHECKS_PASS` and `checks: 6223  fails: 0`.
- Corroboration the `sec` fields are run-variable, not content: registered `run-output-run1.txt` vs `run-output.txt` differ in exactly the same sec fields (and run1's older FAIL was already superseded by the registered final).

## results/results.json aggregates (python3 json.load)
- n_nets = 414 ✓ · pB_wins = 410 ✓ · pB_losses = ["D1","D1p","D2","D4"] exact ✓
- family_objects = 1 ✓ · distinct_objects = 5 ✓
- pF: dim2d min/med/max = 68/99/116 — consistent with run stdout line.

## Verdict rationale
Probe reproduces byte-identically. Run reproduces with every deterministic (mathematical) line byte-identical; sole deviations are wall-clock timings on 4 stdout lines — same non-determinism class as the wall-time line the audit envelope itself declares legitimate, and present between the registered outputs themselves. No content mismatch demonstrated; all required markers and aggregates confirmed.

A18 VERDICT: PASS
