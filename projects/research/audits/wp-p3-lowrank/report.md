# WP-P3 — low-rank / factorized implicit-weight predictors — report

- Lane: `audits/wp-p3-lowrank/`. PROVISIONAL §18/§28 until adjudicated.
  Prereg: `skeleton.md` frozen at 7c9f0e1 (before any run). **Executor:
  orchestrator-executed** after FOUR silent lane deaths (attempts 1 and 4
  died liveness-only; attempt 2 died post-skeleton; the executor attempt
  died with zero artifacts) — the standing P-E1-pattern decision: the probe
  gets the orchestrator's own hands. Executor committed c8e83ae before the
  run; the run used it plus FOUR post-commit mechanical fixes (R-rt `.get()`
  guards, two `s4_curve` argument passes, S1 per-tensor objectives in the
  context entry, meta stamps moved out of the R-det comparison) — none touch
  the frozen conventions, fits, bars, or any registered value; the exact
  file that produced the artifacts is committed WITH them.
- Clock stamps (verbatim): start `2026-11-22T14:00:14.385951`, end
  `2026-11-22T14:02:43.160359`, wall 148.8 s, ONE process, nice 19
  (budget ≤ 10 CPU-min). Raw: `run-output-wpp3.txt` (verbatim),
  `results-wpp3.json`.
- Battery: **17 checks per battery, run TWICE byte-identical; 0 fails**;
  the registered computation ran TWICE byte-identical (R-det). R-null
  reproduces row zero EXACTLY (45 nets × every frozen curve point:
  ent_bytes AND ε strings); R-full exact; H1–H4 hand cases exact; R-corrupt
  FIRES (stream and ε curve both differ); R-E0′ b=8 identity 36×4 +
  HC1–HC3 re-pass; R-rt decodes; M-eq 0 mismatches; P1–P4 imported.

## Verdicts per frozen bars (gate ε ≤ 1/16; threshold 11 of the 22
exact-nonconstant nets; "under" = pred·4 ≤ 3·rowzero)

- **BAR-1 S3 (per-channel): DOES NOT REGISTER — 0/22**; BAR-2: 0 strict
  wins; median ratio **3.71**. At ε ≤ 1/256: identical (0, 0, 3.71).
- **BAR-1 S1 (rank-1): DOES NOT REGISTER — 0/22**; 0 wins; median
  **3.86** (1/256: identical).
- **BAR-1 X (cross-layer): DOES NOT REGISTER — 0/22**; 0 wins; median
  **4.14** (1/256: identical).
- **BAR-1 S2 (rank-2 exact): DOES NOT REGISTER — 0/22**; 0 wins; median
  **5.43** (1/256: identical).
- **BAR-S S4 (shared, K = 3 amortized): DOES NOT REGISTER — 0/22**;
  0 wins; median charge ratio **3.14** (cells: c_cell 65–71 bits,
  c_seed 120–130 bits; cell totals as context in the JSON).
- **Structural kill (WP-T clause L2 instantiated): 22/22 for ALL FOUR
  per-net families** — the parameter field ALONE (C(G) = 5 + d·w bits)
  exceeds row zero's bytes* (5–11 B) on every nonconstant net. The
  §7 self-prediction held in full.

## The decomposition (the registered deliverable, §7)

The kill is NOT a fit failure — **the fits succeed**:
- X (cross-layer) fits W2 from W1 to residual radius **1/256** on
  pwl3-a0-s0 (the trained W2 rows are essentially exact affine images of
  the W1 rows); S2 reproduces W1/W2 EXACTLY (radius 0 — these tensors are
  rank ≤ 2, the declared S2 vacuity confirmed as memorization at a loss);
- ALS matches Eckart–Young to machine epsilon (gaps ~1e-17/0.0 — the fit
  machinery was never the problem);
- yet the self-cost is the entire kill: C(G)-alone 20–48 bytes vs the
  ~7-byte entropy floor; even the cheapest amortized family (S4) pays
  ~21–26 bytes/net against 5–11.
Trained toy weights DO carry low-rank and cross-layer signal — the signal
is unpayable at this scale because conveying the predictor (incl. the
"free" tensors) dwarfs what row zero pays for the symbols themselves.

## Surprises (never silent)

1. **C-const mismatch recorded (expected, dated note C-const-expected):**
   the lane's own vertex-sufficiency classifier finds **14 constant /
   22 nonconstant** (bump 5, fold 2, pwl3 4, xor4 3) against the §4
   expectation 15/21 — a THIRD independent confirmation of the
   orchestrator's certified closure; the exact classification governs
   (threshold 11 of 22, as the sibling lanes already used).
2. **Random-identity arch-dependence (context only):** the skeleton's
   "residuals on random nets sit on the 1/768 grid; no budget is an
   identity" holds only for arch a1 (W2 fan-in 3 → 1/192 grid; err at
   b=10 = 423/2097152 ≠ 0); a0/a2 predicted-tensor grids divide 256, so
   b=8 IS an identity there. No bar depends on it (random = context).
3. **Skeleton table slips (dated notes C-X-d, C-H2):** the §2.3 X row's
   d = 19/21 are slips (declared scope gives 20/23 — the larger charged,
   against the predictor); H2's stated intermediates are init-inconsistent
   (the frozen init reaches u = (7/24, 7/12), c = (6/7, 12/7, 3/7)) — the
   control's load-bearing values (objective 0, post-gauge conveyed
   ((1/2,1),(1/2,1,1/4))) hold exactly.

## Headline

**The third and last wave-1 family is killed by measurement:
low-rank/factorized prediction of trained weights loses everywhere at
matched certified error** — 0 bar hits, 0 strict wins across five
self-costed families and both gates — and the kill mechanism is sharper
than "no signal": the signal exists (residual radii to 1/256, exact
rank-2 fits) but the per-net parameter field (H032 Corollary 1 / clause
L2) prices it out against the ~7-byte entropy floor. H032's law now holds
predictively across all three wave-1 lanes.

## Cost and discipline

148.8 s wall, one process, nice 19; exp-045 (PID 55101) untouched (own
heavy slot); targeted git add only; only `audits/wp-p3-lowrank/` touched.
**Status: PROVISIONAL** — orchestrator-executed with the RED battery as
the mechanical second hand; the critic's audit pending.
