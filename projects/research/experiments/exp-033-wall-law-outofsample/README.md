# exp-033 — FB-P3: the Wall Law closed form, OUT-OF-SAMPLE (fresh random parameters)

Status: **EXECUTED (registered run) + FROZEN.  ALL 400
PRE-REGISTERED PREDICTIONS HOLD.**  Finding **F-33.1-CANDIDATE**
(the closed form of the canonical pruned tropical type confirmed
out-of-sample) pending second hand (**λ69**, with the derivation
audit of exp-032; see CRITIC-PROTOCOL.md).

## What was tested (adjudicated against PREREGISTRATION-FB-P3.md, commit 4686f7b, BEFORE the run)

The exp-032 closed form (statement: PROOF-ATTEMPT-wall-law.md §1)
at 400 fresh pinned-LCG parameter triples (seeds 1000k+70007,
k=1..40; rationals with denominator 6): set A = 240 wall-anchored
δ-points (δ ∈ {2W, −2W, 2ν+2W, −(2ν+2W)} at fresh (w, ν), plus 2
generic δ per draw), set B = 160 ν-anchored points (ν ∈ {0, 1} at
fresh (w, δ), plus 2 generic ν per draw).  Wall coincidences
between the anchored values (e.g. at ν = 0) were predicted
superpositions, not exclusions.

**Result: 400/400 exact (19.4 s, CPU-only, exact Fractions).**
Every triple's full canonical key (per-parent surv/cells + small +
certified glue counts) matches the frozen exp-026 machinery
exactly.  Calibrations asserted before the run (2 adjudicated
points reproduced).

## Where this leaves the Wall Law (honest grade)

- Hand derivation: PROOF-ATTEMPT-wall-law.md (L1–L5, note-level
  rigor; two formula bugs found and fixed during development,
  recorded).
- Census audit: 552/552 (exp-032, pre-prereg probe).
- Out-of-sample: 400/400 (this run, preregistered).
- The corollaries C1 (wall locus = indicator flip locus; the
  shadowed loci calm), C2 (the Union Law term-by-term), C3
  (carrier semantics) now stand at derivation + census +
  out-of-sample grade — all first-hand; second hand λ69 pending
  with the standing audit queue (all BLOCKED-ON-ENVIRONMENT).

## Provenance

Designer: PREREGISTRATION-FB-P3.md + the committed exp-032 closed
form (893ea20).  Executor: first-hand (this window; subagents
remain dead 9/9).  Machinery: exp-026 run_fb1b.py + exp-032
fb2_closed_form.py, both frozen, imported unmodified.  Run output
frozen verbatim (run-output.txt); per-triple records
(results-e033.json).

## Dated layer 2026-11-20 (E-033-audit): SECOND-HAND λ69 ACCEPTED —
## F-33.1 REGISTERED; the freshness claim CORRECTED (369 distinct
## fresh triples, not 400; 400/400 exact stands)

The second hand (λ69, session ses_e07d52988ffegenCABZjYdis7M; report
audits/critique-l69-wall-law-closed-form.md) independently re-derived
L1–L5 from the machinery source, exhaustively enumerated the L5 glue
adjacency at 264 adversarial points, machine-checked the L2
certified-box containment at 480 points, and RE-RAN both audits
(552/552 and 400/400 exact — the main agent re-ran the 552-point
census first-hand: 552/552, 0 mismatches). CORRECTION (verified
first-hand from the frozen constructions): this run's 400 comparison
occurrences are 382 DISTINCT triples, of which 13 distinct (18
occurrences) were previously adjudicated in exp-032 — the honest
out-of-sample count is **369 distinct fresh triples + 18
re-confirmations**. The 400/400 exact verdict and the closed form
are unaffected. Full erratum: E-PAL-1/E-PAL-2 in
knowledge/frontiers/FB/PROOF-ATTEMPT-wall-law.md (dated layer).
