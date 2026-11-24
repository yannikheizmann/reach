# exp-038b RESULTS-LAYER TEMPLATE — written 2026-11-20 BEFORE landing

**STATUS: TEMPLATE.** No numbers below are results; every `⟨TBD⟩`
is filled ONLY from the landed transcript (run-output-b2.txt) and the
landed JSON (results-e038.json) at instantiation time. This file
exists so the landing step is mechanical. Do NOT edit frozen preregs;
this template is a working layer, superseded by the instantiated
results layer + the FRONTIERS.md F-C dated registration block.

## Extraction recipe (verified first-hand against run_exp038.py)

- Per-net header: `NET randNN: W walls, T triple points` (grep
  `^NET rand`).
- Rung-1 ladder block follows; rung-2 runs ONLY IF rung-1 verdict is
  INCONSISTENT (main() gating) — a net with no second ladder block is
  legitimately single-rung.
- Verdict lines to grep, in precedence order:
  - `iter N: INCONSISTENT ...` → rung resolves INCONSISTENT; the next
    `certificate:` line carries weights/atoms/integral; `verified=True`
    required for the n_inc tally; `localization:` follows.
  - `cell-wise: True ...` → RESCUED-CELLWISE-PROVEN (a genuine split
    finding vs the registered prediction).
  - `cell-wise: False` with no rational falsifier →
    UNRESOLVED-NORATIONALFALSIFIER.
  - 24 iterations exhausted with nonzero ladder fails → UNRESOLVED-CAP
    (NO certificate line; inferred from iter 24 present + absence of
    the above; verdict also lives in results-e038.json).
- Final transcript line: `VERDICT: X nets INCONSISTENT-both-rungs-
  with-verified-certificates, Y RESCUED, Z other; total Ts`.
- Cross-checks (ALL must hold or the landing is BLOCKED on
  reconciliation, not adjudicated) — five total, #5 from
  PREDICTION-TABLE-first-epoch.md:
  1. Transcript VERDICT line == JSON tally.
  2. Per-net transcript verdicts == JSON per-net records.
  3. Certificate lines == JSON cert fields (weights, verified).
  4. Net count == 28; header order matches NETS list.
  5. Every re-run net's b2 certificate + localization line ==
     PREDICTION-TABLE-first-epoch.md exactly (the 13 first-epoch
     certificates; rand23 rung-2 and later nets have no entry).

## Instantiated-results layer sections (fill at landing)

1. **Census table**: one row per net: randNN | walls | triple points |
   rung-1 verdict (cert weights, verified Y/N) | rung-2 verdict (same
   or N/A-single-rung) | classification (INC-BOTH / RESCUED / OTHER).
2. **Census totals**: the VERDICT line verbatim + total wall time.
3. **Gate adjudication vs PREREGISTRATION-FC-P3.md** (frozen):
   registered prediction — all 28 nets INCONSISTENT both rungs; any
   rescue = genuine split finding; union form set reaches 32 forms;
   K=3-over-union compute boundary (≈1.2×10⁵ atoms) stands as
   recorded. Adjudicate: MATCH / DEVIATION (with the deviation
   exhibit).
4. **F-38.1-CANDIDATE statement**: the dual-pair crossing-point form
   census finding, scoped exactly as the prereg's claim space; status
   CANDIDATE pending its second hand (a NEW λ-number, NOT λ77 — see
   queue-readiness obs.1).
5. **Errata / notes**: any sampler or executor errata discovered at
   instantiation (dated; never retro-edited).
6. **Cost accounting**: total run time across both epochs (fresh
   relaunch 16:10:06 CET after the server restart killed the first
   epoch; run-output-b.txt preserved), per-net times from the JSON.
7. **Cross-refs**: PREREGISTRATION-FC-P3.md (frozen), PREREGISTRATION-
   FC-P4.md (successor; K=4 + grade-uniformity), transcripts
   run-output-b.txt (first epoch, halted) + run-output-b2.txt
   (registered completion), results-e038.json, decision-log entry,
   STATE.md queue pin.
8. **Candidate-pattern observations** (from the FINAL regenerated
   scoreboard; statuses MUST follow the dated corrections — this
   section is the target of λ74 duty (v')): (a) rung-2 sparsity
   tendency with NAMED exceptions; (b) the cross-rung d2_min
   monotone candidate FALSIFIED as a universal — BOTH
   counterexamples stated (rand17 grid-coincidence; rand19 fully
   non-degenerate ×10.3 jump), never as a law, no exclude-zeros
   refinement; (c) descriptive localization patterns
   (non-localization rungs, identical-localization instances) as
   OBSERVATIONS only; (d) the P-addition count law and the
   mass=0 ⟺ d2_min > 1/16 biconditional as DEFINITIONAL REMARKS
   with pointers to audits/scratch-exp038-landing/
   h1-paddition-IS-DEFINITIONAL.md and h8-biconditional-IS-
   DEFINITIONAL.md — NEVER as census-confirmed laws; (e) small-n
   honesty block (rungs of one net not independent; collinear
   covariates).

## Post-instantiation obligations (the frozen on-landing procedure)

(1) commit transcript + JSON + results layer + the D010
    decision-log entry (logs/decisions.md: the landing
    adjudication, gate outcomes, and queue-drain order); (2) FRONTIERS.md F-C
dated registration block incl. F-38.1-CANDIDATE; (3) WRITE the FC-P4
executor (import mechanics per queue-readiness obs.2/5) + register
NOT LAUNCHED; (4) write the H004 prereg; (5) launch λ77 (staged
prompt); (6) resume the frozen queue in order.

**[NOTE 2026-11-20, pre-landing]** Obligation (3) is ALREADY
SATISFIED: the FC-P4 executor exists complete at
experiments/exp-047-fcp4-k4-census/run_exp047.py (SIGNED degree-≤4
restriction per the sign-drop finding; cross-validation A/B and
beyond-prereg self-test S all pass; secondary arm = verbatim
exp-037 ladder mirror + dual cert; rand02 banked-data assertion
built in). It is registered NOT LAUNCHED via the `LAUNCHED=False`
gate — the queue's FC-P4-run step is the one-line flip
`LAUNCHED=True`, no writing required at landing. Obligation (4)'s
sequencing gate is the landing itself (binding decision in
hypotheses/H004-distill-verify-surrogate.md).
