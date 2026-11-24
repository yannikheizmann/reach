# CHUNK A — mechanical re-run audit: findings

- **Agent:** independent verification agent (subagent), no prior context.
- **Repo:** `/Users/yannikheizmann/github/research`
- **Date:** Wed Nov 18 2026
- **Task source:** `audits/scratch-critic/chunk-A.md`

## 1. Fresh re-run (step 1–2)

Command (run exactly as instructed, from the repo root):

```
cd /Users/yannikheizmann/github/research && python3 experiments/exp-015-admissible-sign-census/run_exp015.py
```

Full stdout of the run:

```
universe: 429 nets
P-A  classes: PASS (bad=0)  counts_match=True
P-A2 grid FD-grouping: PASS (8 groups: True)
P-B/C census: PASS (bad=0, seteq_bad=[])
P-D  eps1: PASS (bad=0, grid_eps1_hits=0)
P-E  cosets: PASS (checked=368, bad=0)
P-F  states: PASS (raw_bad=0, degen_bad=0)
P-G  separation: PASS (pairs=28, bad=0)
P-H  reduction: PASS (key=True, spot=True, uc=True)
ALL_PASS: True   cost: 5.7s
```

- `ALL_PASS: True` — **printed. ✔**
- All eight per-prediction PASS lines present and PASS:
  P-A ✔, P-A2 ✔, P-B/C ✔, P-D ✔, P-E ✔, P-F ✔, P-G ✔, P-H ✔.
- Runtime ~5.7 s, within the stated 5–30 s window; pure Python, exact
  `fractions.Fraction` arithmetic, no network access.

## 2. Spot-comparison against `results/results.json` (step 3)

File: `experiments/exp-015-admissible-sign-census/results/results.json`.

**Comparison 1 — stored `P_A_classes.predicted_counts` vs `observed_counts`:**
identical dictionaries, all 24 classes, entry by entry (CIIIp-int 32,
CIIIo-int 12, CIII-int 42, CIIIp-edge 9, CIIIo-edge 3, CIII-edge 12, CIm 75,
CIo 25, CI 100, CIIb-edge 9, CIIb-edge0 3, CIIa-edge 12, CIIb-int 60,
CIIb-tilted 8, CIIa-int 17, origin- 1, origin0 1, origin+ 1, tilted-axis 1,
UC 2, R 1, ID 1, IL 1, X 1). Counts sum to 429 = universe size; 24
table-key classes; every class has exactly 1 key group. ✔

**Comparison 2 — agreement with the fresh run's reported counts:**
the fresh run reports `P-A classes: PASS (bad=0) counts_match=True`, i.e.
the run asserts predicted == observed for P-A. Because the script's stdout
does not print per-class counts, I additionally re-derived them
independently: in a separate process I imported `run_exp015.py` as a module
(without calling `main()`, so nothing was written), rebuilt the full
universe (408 GRID + 15 AXIS + 6 MICRO = 429 nets) from the script's own
parameter lists, and recomputed both the stratum-predicted counts and the
table-key-observed counts. The recomputed counts equal the stored
`predicted_counts` and `observed_counts` exactly (all 24 classes), and
recomputed predicted == recomputed observed (0 mixed-key groups). ✔

**Comparison 3 — stored `ALL_PASS` field:** `true` (also every per-section
`pass` field is true: P_A_classes, P_A2_grid_fd_grouping, P_BC_census incl.
`same_class_set_equality_pass`, P_D_eps1, P_E_cosets, P_F_states,
P_G_separation, P_H_reduction), consistent with the fresh run's printed
`ALL_PASS: True`. ✔

## 3. Caveats (recorded for audit honesty)

- `run_exp015.py` **overwrites `results/results.json` on every run**
  (lines 515–518 of the script, by design). The chunk instructed me to run
  it, so the stored results file now holds the output of my re-run; I could
  not diff against the pre-run copy (git use was forbidden). The
  over-write makes "stored vs fresh" partially self-referential, which I
  mitigated by the independent recomputation described in Comparison 2
  (fresh process, module import, no `main()`), which reproduces all stored
  P-A counts exactly. The script is fully deterministic (exact rational
  arithmetic, `"randomness": "none (deterministic)"` in its cost block),
  so re-runs reproducing the stored content is expected; the only
  run-varying fields are the timing entries (`wall_seconds`, etc.).
- No repository file was modified by me other than this `out-A.md`; the
  `results.json` rewrite was a side effect of the script I was instructed
  to execute.

## 4. Verdict

**PASS** — the re-run printed `ALL_PASS: True` with all eight per-prediction PASS lines (P-A, P-A2, P-B/C, P-D, P-E, P-F, P-G, P-H); the stored `P_A_classes` predicted_counts, observed_counts, and independently recomputed counts all agree exactly across all 24 classes (sum 429); and the stored `ALL_PASS` field is true — with the sole caveat that the script by design rewrites `results.json` on each run, so "stored vs fresh" was verified via an independent recomputation rather than a pre-run snapshot.
