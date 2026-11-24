# λ131 (unit 147) — H029 FOLLOW-ON: the κ_c residual structure — what explains the cell count beyond class? (fired by the orchestrator 2026-11-21 night; seconds-scale, all frozen joins)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding, read it
first). Task: the registered H029 open thread — λ127 measured
that the λ114 stratum class explains only PART of the realized
cell count's variance (R²(T) ≈ 0.4416; the middle band — class is
a partial predictor, not a decision rule). This probe asks: what
frozen feature structure explains the REST? Is there a better
single compile-decision key than (class, c)? Results PROVISIONAL
(§28); the orchestrator adjudicates with first-hand
re-verification.

## WRITE-FIRST + PREREGISTRATION (binding, in this order)

1. Create audits/lambda131-kc-residual/report.md with the
   skeleton: the object, the candidate-feature list (frozen —
   see below), the PRE-REGISTERED both-way bars with exact
   thresholds, PENDING verdict, dated. Commit (prefix "λ131
   kcresid:") BEFORE any machine work.
2. Then compute, verify, land per the bars.

## The data (all committed, READ ONLY for you)

- audits/lambda127-cell-census/census-records-cells.jsonl (the
  8,821-net denominator with per-net c_geo and n_cells) +
  rider-records-cells.jsonl + analysis.json (the per-T table,
  the stored exact R²(T) fraction, the gap join).
- audits/lambda114-stratum-atlas/atlas-join.json (the per-net
  stratum features: L1 class, n_dead, n_const_rows — the KNOWN
  TRAP: its `status` marks BUILT 9,860, NOT clean 8,821; clean =
  status ok ∧ ¬stratum.flagged per base_rate_census.py l.661/664;
  verify your cohort anchors (140/9,860/8,821/7,754/1,067) before
  trusting any join).
- The λ126 artifacts (audits/lambda126-canon-eval/results-l126.json:
  per-net supp, n_walls, used_lines, ops counts on the 28+36
  probe cohorts — a SMALLER cohort; usable as a side read, never
  as the denominator).

## The candidate features (declare the list in the skeleton, frozen)

From the frozen records per net (no new builds): the stratum
class (the baseline, R²(T) = 0.4416 exact); n_walls (the wall
count); the flat count; M; n_dead; n_const_rows; the pairwise
combinations class×(each single feature) — and any other feature
ALREADY COMMITTED in the frozen records (declare each with its
exact source locator). NO feature engineering beyond joins of
committed fields; no new experiments.

## The frozen both-way bars (declare exact thresholds in the skeleton)

- **BAR-BETTER-KEY (fires iff):** some single declared feature
  (or class×feature pair) achieves R² ≥ 0.60 against c (the
  same one-way ANOVA/total-variance convention as λ127's R²(T))
  over the same 8,821-net denominator — a strictly better
  compile-decision key than class alone by a preregistered
  margin. Falsified if none reaches 0.60.
- **BAR-NO-STRUCTURE (fires iff):** NO declared feature beats
  the class baseline by more than 0.05 R² (i.e., the best
  alternative ≤ 0.4916) — the residual is unexplained by any
  committed feature (noise or needs new instrumentation).
- Both legs reported exactly as frozen; the middle zone (0.4916
  < best < 0.60) is the declared third branch: report the
  ranking + the top feature's exact R² without elevating it.
- **Kill-bar:** reproduce λ127's stored exact R²(T) fraction for
  the class baseline from the raw records FIRST (any mismatch
  kills the run); determinism: a bounded subsample re-run
  byte-match.

## Constraints

- READ-ONLY on the repo EXCEPT audits/lambda131-kc-residual/
  (create it). The λ126/λ127 artifacts, the λ105 census records,
  and all adjudicated audit directories are READ ONLY.
- SECONDS-scale only (joins over committed JSONL; no minutes-scale
  runs; ps-audit FIRST and report exp-042's state TRUTHFULLY — it
  is IN FLIGHT ~358 min CPU, PID 78473; the λ128 lane (Phase B3)
  may run concurrently — coexistence is within policy).
- Exact Fractions for all variance/R² arithmetic (λ127's raw-sum
  SS algebra pattern); floats only for display.
- NEVER import probe_l92.py or l78-fg-p1-verify2.py (stateful
  module-level execution); the SINGLE-CALL rule for pinned stream
  builders (build_params() consumes a module-global LCG — call
  ONCE, index the result).
- UNTOUCHABLE: experiments/exp-042-h008-pocket-tilt (in flight),
  the λ128 lane's directory (in flight), and all adjudicated
  audit directories.
- TARGETED git add only (your own directory's files).
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).

Commit incrementally (prefix "λ131 kcresid:"), push, end with
the concise verdict summary per the frozen bars (each bar:
FIRES/FALSIFIED/THIRD-BRANCH + the exact R² ranking). If you exit
without committing the skeleton first, that is a mandate
violation — record any failure honestly rather than exiting
silently.
