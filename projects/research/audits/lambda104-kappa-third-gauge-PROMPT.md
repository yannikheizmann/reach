# λ104 (unit 120) — H017's κ third-gauge probe (preregistration-first worker lane; fired by the orchestrator 2026-11-22 early hours)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding). Task:
preregister and run the THIRD-GAUGE PROBE for H017's κ(N) key —
the registered open question from the 2026-11-22 λ101
adjudication layer (hypotheses/H017-coincidence-profile-
canonical-type.md, read that layer IN FULL first): κ's invariance
is machine-verified only under the rescaling and permutation
gauges (λ99 J4); GLR-23's hidden symmetries (mechanism (iv):
continuous f-preserving moves on degenerate strata) externally
threaten gauge-completeness. The probe decides: does κ SURVIVE a
third, qualitatively different gauge, or does it BREAK (demoting
the key to a screen)? Results PROVISIONAL (§28); the orchestrator
adjudicates.

## WRITE-FIRST MANDATE + PREREGISTRATION DISCIPLINE (binding)

Before ANY computation:
1. Create audits/lambda104-kappa-third-gauge/report.md with the
   full skeleton (background, gauge design, PRE-REGISTERED bars,
   PENDING verdict, dated) and commit.
2. The bars MUST be declared BEFORE any run, both-way falsifiable
   (§27 rule 8): state exactly what outcome counts as κ-SURVIVES
   and what counts as κ-BREAKS, on which nets, with what counts.
   Frozen after commit — corrections only via dated layers.

## Background to absorb first (in this order)

- hypotheses/H017-coincidence-profile-canonical-type.md — the
   λ99 results layer + the 2026-11-22 §29 repositioning layer +
   the dated κ-correction layer.
- audits/lambda99-h017-profile-seed/ — profile.py (P(N)+κ(N);
   read the κ convention: line-referenced class data +
   unlabeled multisets) and join_seed.py (the J4 twin machinery:
   how the two tested gauges were applied and checked). REUSE by
   COPYING functions with dated provenance notes — do NOT import
   join_seed.py or probe_l92.py (probe_l92.py executes at module
   level and OVERWRITES frozen data). Frozen ground truth:
   audits/scratch-l92/probe-l92-results.json (READ ONLY).
- audits/lambda101-h017-novelty-reaudit/report.md — the GLR-23
   mechanism-(iv) threat and the gauge-completeness framing.

## The gauge design question (do this carefully, THEN preregister)

Enumerate the natural THIRD gauges — qualitatively different from
(rescaling, permutation) — that preserve f on the certified box
for [2,2,2,1] nets, specialized from GLR-23's degenerate-strata
mechanisms. Design candidates to consider (verify each is
actually f-preserving on the box BEFORE preregistering it; drop
any that are not):

- **G3a (off-box wall shift):** a level-1 unit that is
  ALWAYS-INACTIVE on the certified box (its kink line does not
  intersect the box, preactivation negative throughout): its
  wall can be moved CONTINUOUSLY (any perturbation keeping it
  box-inactive) with f|_box unchanged. Does P(N)'s level-1
  census count such lines? (Read profile.py's construction and
  STATE what it does — this is the crux: if P(N) counts only
  box-interacting lines, G3a is invisible to κ; if it counts all
  lines, G3a should BREAK κ. Either way the outcome is a real
  finding about κ's scoping.)
- **G3b (dead-unit absorption):** a zero W1 row (P2b stratum):
  the dead unit's weights are arbitrary (h≡0); f-preserving
  moves change the raw serialization but what happens to P(N)?
  (The P2b machinery-rescue semantics were the λ92 finding —
  check whether P(N) already normalizes dead rows invariantly.)
- **G3c (bias-slide on an out-of-box kink):** if a unit's kink
  line intersects the box only on a zero-measure corner (a
  grazing wall), small slides may preserve f on the box while
  moving the line — determine whether any frozen-universe net
  has a grazing wall (if none, G3c is vacuous on this universe;
  say so honestly rather than forcing it).

For each gauge that is REAL (f-preserving verified exactly on
sample witnesses): preregister the twin construction (N, N′ =
gauge-applied twin), the check (f|_box equal on the 17×17 exact
[−4,4] grid, the λ99 convention — plus a finer grid if the wall
grazes), and the κ comparison (κ(N) vs κ(N′), byte-level, same
convention as λ99 J4).

## Pre-registered bars (declare, freeze, THEN run)

- BAR-SURVIVES: κ(N) == κ(N′) on every witness pair for every
  real third gauge (with the f-preservation check passing) —
  κ's scope extends to the third gauge family (still
  gauge-family-scoped, never "full canonicity").
- BAR-BREAKS: at least one real third-gauge twin pair with
  verified f|_box-equality has κ(N) ≠ κ(N′) — the key demotes to
  a screen (record exactly WHICH profile field moved).
- BAR-VACUOUS: no frozen-universe net admits any real third
  gauge (all candidate gauges vacuous) — then κ's
  gauge-completeness is untestable on this universe and the
  open question stands (honest outcome; say which gauge was
  closest to real and what cohort would test it).

## Run + deliverables

- Witnesses: search the frozen 10,000-net universe for nets
  admitting each gauge (use the phaseB records' params; exact
  Fractions; coerce int coefficients at load). For each real
  gauge, construct ≥2 witness twins (if they exist). Verify
  f|_box equality exactly. Compute κ both ways (copied κ code
  with provenance notes). Read the bars against pre-committed
  thresholds. No retro-fitting.
- Scripts under audits/lambda104-kappa-third-gauge/ (seconds-scale
  only; nothing nice-19; DO NOT touch
  experiments/exp-042-h008-pocket-tilt — a run is in flight; do
  not run any long job).
- Report: the verdict + the P(N)-construction finding (what the
  census counts) + per-gauge tables + honest FAIL records.
- Commit (prefix "λ104 κ-gauge:") incrementally; push; end with
  the concise verdict summary.

## Constraints

- Read-only on the repo EXCEPT audits/lambda104-kappa-third-gauge/
  (create it). Do NOT edit the H017 record — the orchestrator
  writes record layers after adjudication.
- If any name/claim in THIS prompt looks garbled, record the
  failure and proceed with correct anchors (λ100/λ101 lesson).
