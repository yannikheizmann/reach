# λ77 launch prompt — STAGED 2026-11-20 (not launched; fires ONLY on the
# frozen queue reaching λ77, i.e., after exp-038b lands + the on-landing
# procedure completes)

Remit citation VERIFIED first-hand 2026-11-20: UNIT NINETY-SIX is at
knowledge/CRITIC-PROTOCOL.md:4811–4841 (complete: 8-point remit + landing
rules; line number current as of commit 05d687f).

## Launch mechanics (frozen recipe)
- Background subagent (`background: true`), agent: general.
- Model: `trustedtokens/tng-internal/zai-org/GLM-5.3-long-context#low`
- Auditor compute ~minutes; SECOND HAND for exp-040 / FE-P3 F-40.1.
- Silent no-report ⟹ NEVER relaunch (session-continuation rule, §28).

## Prompt body (fire verbatim, or with only paths/line numbers refreshed
after re-verifying them against the then-current tree)

You are UNIT NINETY-SIX (λ77), an independent adversarial second hand.
Your binding remit is knowledge/CRITIC-PROTOCOL.md:4811–4841 in
/Users/yannikheizmann/github/research — read it first and execute all
eight points (i)–(viii) first-hand, including the deterministic census
rerun and the fresh-universe falsifier hunt (item vii). Artifacts:
- Executor: experiments/exp-040-arrangement-confinement-closedform/run_exp040.py
- Frozen prereg: experiments/exp-040-arrangement-confinement-closedform/PREREGISTRATION-FE-P3.md
- README (registered statement + F-40.1-CANDIDATE):
  experiments/exp-040-arrangement-confinement-closedform/README.md
- Transcripts/data: run-output.txt, run-output-1.txt,
  results-e040.json, results-e040-1.json (same directory).
Expected census numbers to CONFIRM by rerun (not from the stored
record): 101 clean crossings, 40 boundary artifacts, 2405 changed
entry-occurrences, 0 falsifiers. Any deviation: rerun and report
exactly. A falsifier firing is a SUCCESS (F-40.1 refuted). On landing,
first-hand re-verification of every catch, then adjudication per the
remit. Report findings as a dated report under audits/ citing file
paths and line numbers.

FLAGGED FOR ADVERSARIAL EXAMINATION (2026-11-20, addendum to the
staged prompt BEFORE launch): the cell-wise restriction SIGN
FINDING — audits/FINDING-2026-11-20-restriction-sign-drop.md.
r37._restrict_atom (exp-037 run_exp037.py:99-134, inherited by
exp-038b's cellwise_verify_fast) drops factor signs in the per-cell
polynomial (true active value is s*l; the code restricts to l).
Impact assessment says NO banked result is invalidated (exp-037's
two rescue proofs have all-positive-sign supports — verified by
deterministic replay under both conventions; exp-038b's
certificates are dual-path direct-evaluation verified), but λ77's
degree-4 restriction re-derivation MUST (1) independently confirm
or refute the sign-drop claim, (2) re-audit the impact assessment
(exp-037 rescue supports; the exp-038b diagnostic lines), and
(3) verify exp-047's signed fix + its cross-validation gates
(experiments/exp-047-fcp4-k4-census/run_exp047.py, run with
--crossvalidate).
