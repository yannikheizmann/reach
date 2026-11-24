# λ105 (unit 121) — H019's C-CENSUS universe base rate (preregistration-first design+run lane; fired by the orchestrator 2026-11-22 early hours)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding). Task:
preregister and measure the UNIVERSE BASE RATE for H019's
C-CENSUS claim — the owed gate (recorded in the H019 record's
2026-11-22 layers and in STATE) before any FINDING-level
registration of the census. Results PROVISIONAL (§28); the
orchestrator adjudicates.

## WRITE-FIRST MANDATE + PREREGISTRATION DISCIPLINE (binding)

Before ANY computation: create
audits/lambda105-census-base-rate/report.md with the full
skeleton (background, METHODOLOGY RECONSTRUCTION, the
preregistered design, BOTH-WAY bars, PENDING verdict, dated) and
commit. Bars frozen after that commit — corrections only via
dated layers.

## What is being measured and why (context)

The trained-cohort census (H019's surviving novel claim,
exp-042-gated): 28/28 trained piece-merge nets are FLAT-RICH
(each has ≥1 in-box functional-wall concurrence — a "flat"), and
all 48 in-box flats are CROSS-AXIS (each involves a level-1 kink
wall AND a level-2 masked-form wall meeting at a shared
value-grid vertex). The owed comparator: the SAME census on the
UNTRAINED universe — the frozen [2,2,2,1] LCG universe (10,000
nets; params via the validated stream code in
audits/lambda99-h017-profile-seed/profile.py, build_params();
NOTE the indexing convention: λ92 net n ↔ params[n−1]).
Question: is 28/28 flat-rich SURPRISING (base rate ≪ 100%) or
UNIVERSAL (base rate ≈ 100%, killing the census's discriminative
value)? And the cross-axis mechanism's universe rate.

## Step 1 — METHODOLOGY RECONSTRUCTION (read-only; do this FIRST and record it precisely)

The base rate is only a valid comparator if it uses EXACTLY the
trained census's methodology. Reconstruct it from the frozen
artifacts:
- hypotheses/H019-flat-expansion-spline-normal-form.md — the
  census sections + all dated layers (the definitions of
  flat-rich, in-box flat, cross-axis, value-grid vertex).
- The exp-041 wall machinery and wall records (find them:
  experiments/exp-041* and/or audits/scratch-h019-dim-battery/
  — the census scripts used for the 28/48 numbers; the H019
  seed battery's witness scripts). The wall records carry lines
  as (a,b,c) Fraction strings + functional flags + subsegment
  fields; the λ92 defect is confined to reps.build's GLUING —
  walls themselves are sound (λ92 §2.2 exhaustiveness was
  verified).
- Pin and RECORD: the box (the census box; likely (−2,2)² —
  verify from the artifacts, do not assume), the wall classes
  used (DEAD/CK-const/SHEAF conventions as in the census), the
  exact concurrence test (walls meeting at a point, in-box,
  k ≥ 3? including which wall classes?), the cross-axis
  definition (level-1 kink wall × level-2 masked-form wall at
  a shared value-grid vertex — the vertex grid convention),
  and the flat-rich per-net criterion.
- REUSE by COPYING with dated provenance notes; never import
  probe_l92.py (module-level execution OVERWRITES frozen data).
  Frozen JSONs are READ ONLY. tropics.certified_box(net)
  returns (constraints_list, M) — scalar SECOND.
  Exact Fractions everywhere; int line coefficients divided in
  Python produce silent floats — coerce at load.

## Step 2 — preregister the design (declare BEFORE running)

- Sample: a declared frozen random subsample (declare the seed
  and size; suggest 300–500 nets for a rate estimate with tight
  binomial error, or the full universe if the per-net cost
  measures in seconds — declare which after a TIMING PILOT on
  ~10 nets, recorded). Exclusions must match the trained
  census's (state them; e.g., f≡0 nets — check what the
  trained census excluded).
- BOTH-WAY bars (§27 rule 8), e.g. (declare your final form):
  - BAR-SURPRISING: subsample flat-rich rate ≤ 60% (then 28/28
    trained is a ≥10× enrichment over the universe — the
    census's discriminative claim strengthens);
  - BAR-UNIVERSAL: rate ≥ 95% (then flat-richness is a property
    of the ARCHITECTURE/universe, not training — the census
    claim must be reframed, killing the "training creates
    concurrences" reading);
  - intermediate band: report the rate with exact binomial CI
    (Clopper–Pearson at the declared level) and the enrichment
    factor vs 28/28 — the FINDING language will be calibrated
    to the measured rate at the exp-042 landing adjudication.
  Also preregister the cross-axis universe rate target the same
  way.
- Declare the per-net census cost cap (if the timing pilot says
  the full universe exceeds ~20 minutes, subsample; if any
  single net exceeds ~5 s, note it).

## Step 3 — run + deliverables

- Timing pilot (~10 nets, recorded), then the main run
  (python3 -u; nice 19 if it is minutes-scale — you MAY use
  ONE auditor-compute slot concurrently with the in-flight
  exp-042 heavy job, but NOTHING heavier; if your pilot says
  the run needs the heavy-serial slot, STOP, record, and
  stage the run for the orchestrator instead of running it).
- Per-net census records (JSON under your audit dir); the rate
  tables; the exact binomial CIs; the enrichment factor vs the
  trained 28/28 + 48-flats figures; honest FAIL records; the
  verdict read against the FROZEN bars.
- Constraints: read-only on the repo EXCEPT
  audits/lambda105-census-base-rate/ (create it). Do NOT edit
  the H019 record or any record — the orchestrator writes
  record layers after adjudication. DO NOT touch
  experiments/exp-042-h008-pocket-tilt (a run is in flight).
  If anything in THIS prompt looks garbled, record the failure
  and proceed with correct anchors.
- Commit (prefix "λ105 base-rate:") incrementally; push; end
  with the concise verdict summary.
