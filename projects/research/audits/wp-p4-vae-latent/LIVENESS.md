# WP-P4 VAE-LATENT lane — liveness note

Worker: WP-P4 (VAE-latent predictor family), PROVISIONAL until orchestrator adjudicates.
Started: 2026-11-22. This file is the first commit of this lane.

Lane alive. Reading the binding documents next:
- oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md (breadth order)
- audits/wp-harness-protocol/skeleton.md + executor.py (scoring conventions, loader discipline)
- hypotheses/H032-predict-exact-residual-description-length.md (judging law)
- audits/wp-p1-shared-template/report.md, audits/wp-p2-position-linear/report.md (adjudicated kills)

Plan (write-first discipline):
1. skeleton.md frozen+committed BEFORE any run: question, goal property (STORAGE), designs,
   two-way bars, RED controls, honest self-prediction (H032 L2/L3 expected to kill this family).
2. executor.py + smoke battery + registered run (<=10 CPU-min, ONE process, nice 19).
3. results-wpp4.json + report.md, committed after every milestone.

Committing and pushing after every milestone. Will not die silently: if blocked,
commit what exists + report the precise blocker.
