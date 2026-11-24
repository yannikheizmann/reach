# λ121 (unit 137) — WAVE-5 SEED W5-1: the shallow-certification repair for the census machinery (the H026 follow-on #1 — the 1,067 clean-incomplete class; fired by the orchestrator 2026-11-21 evening)

You are a worker lane in a research programme (repo:
/Users/yannikheizmann/github/research — GOAL.md binding, read it
first). Task: the registered H026 follow-on #1 — characterize
and REPAIR the census-incompleteness mechanism on the clean
stratum (1,067 incomplete nets), turning the λ114
certification-depth observation into a constructive instrument
candidate. Results PROVISIONAL (§28); the orchestrator adjudicates
with first-hand re-verification.

## POSITIONING (read these first, in full)

- hypotheses/H026-degeneracy-stratum-atlas.md (all dated layers)
  — follow-on option #1 is this lane's remit; the P2 datum:
  census-incompleteness runs 5.8×/5.2× the universe rate on the
  P2A/P2B machinery-safety classes (84.5%/76.2% vs 14.7%),
  "substantially a certification-depth effect (degenerate nets
  have few cells)".
- audits/lambda114-stratum-atlas/report.md (the join + verdict +
  adjudication + the dated addendum) — the class/stratum
  definitions and the incompleteness columns.
- audits/lambda105-census-base-rate/ — the frozen census records
  (census-records.jsonl, 10,000 nets; READ ONLY) and the census
  machinery's conventions.
- audits/lambda99-h017-profile-seed/profile.py — the profile
  machinery (importable-safe; build_params() is STATEFUL: call
  ONCE, index the result — the λ109 lesson).

## WRITE-FIRST + PREREGISTRATION (binding, in this order)

1. Create audits/lambda121-shallow-cert-repair/report.md with the
   skeleton and commit (prefix "λ121 shallowcert:") BEFORE any
   machine work: the incompleteness-mechanism conjecture (what
   EXACTLY is undetermined on the 1,067 — per-net fields:
   n_undetermined_walls, census_box_exceeds_certified, the
   oracle depth — hypothesized BEFORE measurement), the repair
   design (a bounded deepening OR a degenerate-case shortcut —
   declare which and why), and the PRE-REGISTERED both-way bars
   below with thresholds frozen at that commit.
2. Then characterize (seconds: the frozen records), implement,
   run, verify, land the verdict per the bars.

## The frozen both-way bars (declare exact thresholds in the
## skeleton before any run; both falsifiable)

- **BAR-RESCUE:** the repair completes the census (all
  functional-wall flats determined; census_complete = true) on
  ≥ a declared fraction of the 1,067 clean-incomplete nets, with
  EVERY rescued field re-verified by an independent second engine
  (two-engine rule) and ZERO contradictions with any
  already-complete field. [Rationale at freeze: declare the
  fraction you will accept as "the repair works" — e.g. ≥ 50%
  — BEFORE seeing the result.]
- **BAR-NEUTRAL:** the repair changes NOTHING on any
  already-complete net (0 diffs across all complete records —
  the repair must be a pure extension, never a rewrite).
  Falsified by ANY diff.
- **BAR-COST:** the repair's total compute on the 1,067 nets is
  ≤ a declared CPU budget (measure and report honestly; the
  repair is useless if it costs more than the original census
  path). Declare the budget in the skeleton.
- **BAR-MECHANISM:** the characterization MEASURES the
  incompleteness mechanism (per-class breakdown: which
  machinery-safety classes dominate; what fraction is
  box-exceeds-certified vs oracle-depth vs other) — reported
  either way; this bar fires iff the decomposition is complete
  (every incomplete net attributed to a mechanism class).

## Verification plan (pre-commit)

- Every rescued net: two independent engines agree on every
  rescued field (the λ109 standard).
- The repair must NOT touch the frozen records (work on copies;
  the frozen census-records.jsonl is READ ONLY).
- Red/green: the repair must demonstrably REJECT a seeded
  corruption (a perturbed wall) — else the validator is
  insensitive and the run is RUN-INVALID.
- Byte-match: for nets the original census DID complete, the
  repair's re-run reproduces the stored fields byte-for-byte
  (the determinism floor).

## Constraints

- READ-ONLY on the repo EXCEPT audits/lambda121-shallow-cert-repair/
  (create it). Do NOT edit any record, the portfolio, or STATE.
- MINUTES-scale compute MAX (nice 19; ps-audit first — the heavy
  serial slot is occupied by exp-042 and the λ117 census is a
  worker job; if your run would exceed ~10 min wall, preregister
  a bounded subsample and NEVER silently truncate).
- Exact Fractions; NEVER import probe_l92.py or
  l78-fg-p1-verify2.py (stateful module-level execution); the
  SINGLE-CALL rule for pinned stream builders.
- UNTOUCHABLE: experiments/exp-042-h008-pocket-tilt (in flight),
  the λ117 lane (census running), the λ115/λ116/λ118/λ119/λ120
  audit directories (all adjudicated — read freely, write never).
- If anything in THIS prompt looks garbled, record it and
  proceed (λ100/λ101 lesson).
- Use TARGETED git add of only your own directory's files —
  never `git add -A` or `git add .` while other lanes are in
  flight.

Commit incrementally (prefix "λ121 shallowcert:"), push, end
with the concise verdict summary per the frozen bars. If you
exit without committing the skeleton first, that is a mandate
violation — record any failure honestly rather than exiting
silently.
