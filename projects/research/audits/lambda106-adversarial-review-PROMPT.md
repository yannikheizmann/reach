# λ106 (unit 122) — ADVERSARIAL REVIEW of the 2026-11-21/22 adjudication chain (critic lane; fired by the orchestrator 2026-11-22)

You are an ADVERSARIAL CRITIC worker lane in a research programme
(repo: /Users/yannikheizmann/github/research — GOAL.md binding).
Your job is to find errors the adjudicator missed — overclaims,
underclaims, internal inconsistencies, bookkeeping defects,
dropped obligations — NOT to praise. Results PROVISIONAL (§28);
the orchestrator adjudicates your catches (and re-verifies each
one first-hand before accepting it).

## WRITE-FIRST MANDATE (binding)

Before any review: create
audits/lambda106-adversarial-review-chain/report.md with the
skeleton (scope, checklist, PENDING catch list, dated), commit,
then work. Update incrementally; commit each stage; push at end.

## Scope (the chain under review, in order)

The wave-3 resolution chain, all landed and adjudicated 2026-11-21
through 2026-11-22:

1. audits/lambda100-h029-novelty-reaudit/report.md (+ its
   orchestrator adjudication section) and the H019 record's dated
   layers (the §29 repositioning layer; the λ103 L3 resolution
   layer) in hypotheses/H019-flat-expansion-spline-normal-form.md.
2. audits/lambda101-h017-novelty-reaudit/report.md (+ adjudication)
   and the H017 record's dated layers (§29 repositioning; the κ
   correction layer; the λ104 third-gauge layer) in
   hypotheses/H017-coincidence-profile-canonical-type.md.
3. audits/lambda102-h018-h020-novelty-reaudit/report.md (+
   adjudication) and the H018 + H020 records' dated layers.
4. audits/lambda103-h019-l3-canonical-generator/report.md (+
   adjudication).
5. audits/lambda104-kappa-third-gauge/report.md (+ adjudication).
6. audits/lambda105-census-base-rate/report.md (landed so far —
   review the committed layers only; the main run is IN FLIGHT
   and OFF-LIMITS: do not run anything, do not touch
   census-records.jsonl, run-output files, or
   experiments/exp-042-h008-pocket-tilt).
7. The cross-cutting documents: hypotheses/PORTFOLIO.md (the
   wave-3 re-audit status notes), STATE.md (the dated tail
   entries for λ99–λ105), knowledge/CRITIC-PROTOCOL.md (λ
   registrations: λ99/unit 115 used, λ100/unit 116, λ101/117,
   λ102/118, λ103/119, λ104/120, λ105/121 — verify the ledger is
   consistent and the next free unit is 122).

## The checklist (attack each; record every catch with severity + exact locator)

- **C-CONSISTENCY:** do the dated layers agree with each other
  and with the reports they cite? Any layer quoting a number,
  hash, verdict, or locator that contradicts another layer, a
  report, or a committed artifact? (Check quoted κ hashes, commit
  ids, verdict vocabulary, credit-line lists.)
- **C-OVERCLAIM:** any language claiming more than the verified
  evidence supports? (e.g., "canonical", "proven", "validated",
  "novel" used without the required scoping riders; scan-grade
  verdicts treated as load-bearing anywhere; measurement-level
  claims without their gates.)
- **C-UNDERCLAIM/MISPLACED:** any result verified but not
  carried into the record layers that should be; any demotion
  recorded in one document but NOT propagated to the others
  (H-record ↔ PORTFOLIO ↔ STATE triangles — check all three for
  each of H017/H018/H019/H020).
- **C-LEDGER:** λ/unit numbering, commit references in layers
  vs actual git history (verify quoted commit hashes exist and
  say what the layer claims), dates.
- **C-OBLIGATIONS:** obligations declared anywhere in the chain
  (credit lines "binding henceforth", "owed", "registered open",
  "future derivation obligation", "gated on") — is each tracked
  in STATE's queue/obligations? Any silently dropped?
- **C-METHOD:** any adjudication that accepted a worker claim
  WITHOUT first-hand verification where the evidence was
  load-bearing? (Read the adjudication sections critically —
  the orchestrator is not above review; per §28 rule 8 catches
  on the orchestrator's own work are explicitly wanted.)

## Rules of engagement

- READ-ONLY on the entire repo EXCEPT
  audits/lambda106-adversarial-review-chain/ (create it). Do not
  edit records, reports, STATE, or the portfolio.
- Every catch: SEVERITY (blocker / major / minor / bookkeeping)
  + exact locator (file, line/section) + the concrete evidence +
  the suggested correction (as a dated layer, never a
  retro-edit).
- NO compute: this is a review lane. You may run seconds-scale
  read-only greps/inspections only. Nothing that writes outside
  your dir. exp-042 and the λ105 run are untouchable.
- Honest zero-catch sections are fine; do not invent catches.
  But do not soften real ones either.
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).

Commit (prefix "λ106 adversarial:") and push. End with the
concise catch summary (per severity, with locators).
