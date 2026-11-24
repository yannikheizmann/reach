# λ80 launch prompt — staged and fired 2026-11-21 (grind window, during
# exp-038b; NOT a serial-compute-queue item — reading/verification work
# only, precedented by the λ-wave-during-compute pattern)

Purpose: adversarial second-hand verification of the CE-B sharp-bound
proof draft BEFORE the exp-038b landing, so the landing adjudication
can act on a verified result instead of queueing one more task.

## Launch mechanics (mirrors the frozen λ77 recipe)
- Background subagent, agent: general.
- Model: trustedtokens/tng-internal/zai-org/GLM-5.3-long-context#low
- Silent no-report ⟹ NEVER relaunch (session-continuation rule, §28).
- HARD CONSTRAINT (user CPU policy): exp-038b is RUNNING (PID 4429).
  Verification may use seconds-scale exact-arithmetic probes ONLY
  (fractions, small grids, direct machinery calls on hand-constructed
  nets). NO minutes-scale compute of any kind.

## Prompt body (fired verbatim below)

You are λ80, an independent adversarial second hand for the CE-B
sharp-bound proof draft. Work in
/Users/yannikheizmann/github/research.

READ FIRST (the claim under verification):
- audits/scratch-exp038-landing/ceb-sharp-bound-PROOF-DRAFT-2026-11-21.md
  (§§1–10; the draft claims: in the [2,2,2,1] census architecture, every
  wall set with W >= 3 is non-simple — full scope, no b1/b2 exclusion —
  with realizable simple types exactly W in {0,1,2}. W >= 5 is PROVEN
  separately in audits/scratch-exp038-landing/ceb-nonsimplicity-THEOREM.md
  and is NOT your remit except where the draft invokes it.)

MACHINERY (verbatim semantics the draft argues against; line numbers
verified current at commit 711ae42):
- experiments/exp-018-exact-rep-efficiency/reps.py — build() at lines
  145 ff. (walls, region structure, cell/adjacency extraction).
- experiments/exp-017-tropical-sizes-probe/tropics.py —
  masked_forms_direct() at lines 64 ff.; certified_box() at lines 277 ff.
- experiments/exp-037-k3full-library-census/run_exp037.py — fc1 shim
  (Net constructor, random_net, reps binding) for probe scripts.

YOUR REMIT — adversarial verification, point by point:
(i) Re-derive each named lemma (BEND, CONCENTRATION, D-SIGN, L-FIRE,
    the certified-box no-hiding law, the corner/diagonal identities)
    from the verbatim machinery semantics. Flag ANY gap between the
    draft's prose and what build() actually computes (especially:
    one-side pair existence near bends, the escape conditions'
    ALIGNED-activity-side refinement, column-cancellation arguments).
(ii) The W = 3 case tree (§6) and W = 4 case tree (§7): check every
    case closure. Look specifically for missed configurations
    (coincidences, dead/always-active units, same-unit vs cross-unit
    axis pairs, partial-escape states the trees assume away).
(iii) The c = 0 stratum extension (§10, freshest section, LEAST
    verified): the axis-degeneration claim, the corner-triple argument,
    the both-c=0 escape analysis, and the positive-same-sign activator
    correction. Try to construct a c = 0 counterexample to W >= 3 ⟹
    non-simple using seconds-scale exact probes via the exp-037 shim.
(iv) Attempt counterexamples to the full theorem: hand-construct
    parallel-free W = 3 or W = 4 nets (any b1, any b2 including zeros)
    and run them through reps.build. A counterexample with trip = 0 and
    par = 0 at W >= 3 FALSIFIES the draft — report it immediately and
    prominently.
(v) Check the draft's §8 caveats for completeness: list any additional
    unstated assumptions you find.

WRITE your verification report (verdicts per section: CONFIRMED /
GAP(found+quoted) / FALSIFIED(counterexample) / UNVERIFIABLE(why)) to:
- audits/scratch-exp038-landing/ceb-sharp-bound-VERIFICATION-lambda80.md
Also append a 5-line summary to audits/serial-resume.log prefixed
"[λ80]".

Discipline: cite exact file:line for every machinery-semantics claim.
Record falsifications of the DRAFT prominently (they are results too).
Your own report is second-hand and will be adjudicated at the exp-038b
landing; do not edit the proof draft itself — report only.
