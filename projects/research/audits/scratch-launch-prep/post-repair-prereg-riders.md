# POST-REPAIR PREREG RIDERS — launch-review prep notes (orchestrator, 2026-11-21 late)

**Status: PREP NOTES for the D024 post-repair launch reviews of
exp-043/044/045/046. Not decisions — each rider is adjudicated and dated
at ITS experiment's launch review, never retro-edited into a frozen
prereg. First-hand evidence below; every code citation re-verified this
session.**

## Why these exist

D024 (cf0cbcc) inserted the R1+R3 repair BEFORE exp-043/044/045/046
because all four consume the defective region machinery. But the repair
DELIBERATELY changes some nets' emissions (the corrupt list — G-CORRUPT's
own expectation is "emitted func key DIFFERS from the stored (non-null)
key"), while stored keys/results (exp-039's keys-fg-p1b.json, exp-018's
tables) are frozen pre-repair artifacts (§7 dated-layer discipline: never
retro-edited). Two of the four executors verify against those stored
pre-repair emissions — their verification clauses need launch-review
dated layers or they will fire spuriously on the repaired machinery.

## Per-experiment findings (first-hand)

### exp-043 (H007 decoration gap) — GUARANTEED ABORT as written
- Executor `run_exp043.py` l.138-155: the join collects MISSING-ROW and
  FUNC-KEY mismatches against keys-fg-p1b.json and ABORTS on ANY
  mismatch (`JOIN MISMATCH ABORT`).
- Frozen prereg (FG/PREREGISTRATION-H007-EXP043.md l.72-76): "verify
  per-n func_key equality — ANY mismatch = convention-drift anomaly:
  record, FAIL LOUD, abort the analysis".
- Post-repair consequence: EVERY corrupt-list net (non-null stored func
  key, repaired emission differs — the sweep's list, est. 250-350) will
  mismatch → guaranteed abort at launch. Not a defect of the prereg
  (written pre-λ92, when the machinery was assumed correct); a machinery
  history the prereg could not anticipate.
- LAUNCH-REVIEW RIDER (to adjudicate then): scope the fail-loud
  byte-equality to the CLEAN list (per the sweep's
  integrity-sweep-results.json); corrupt-list nets are recorded as
  EXPECTED DIVERGENCES (repaired key recorded alongside the stored key),
  never counted as convention drift. Adjudication framing: the clause's
  purpose is convention-drift + determinism detection; the clean list
  (n_clean ≈ 9,510-9,610 nets) validates that EXACTLY as before; the
  corrupt list's mismatch is the sweep-adjudicated machinery defect, not
  drift. Falsifier B (refinement invariance, same-func ⟹ same-arr) is
  computed WITHIN the run's own emissions — UNAFFECTED by this scoping.
  Falsifier A (arrangement support) unaffected. The skip accounting
  (FG-P1's 140/10,000 precedent) becomes VACUOUSLY SATISFIED post-repair
  (expected skips 140 → 0; fewer-than-precedent = pass, no freeze
  invalidation — D024's clause).

### exp-044 (H010 AIT bridge) — CONDITIONAL spurious FALSIFIER C
- L.131: the join is SOFT (reads rows, reports `JOIN OK: %d rows, %d
  func_keys` — no per-n equality). No abort risk there.
- BUT the net-7 cross-check pins a PRE-REPAIR emission:
  `sha(rep7["region"]).startswith("2417dec8a6")` + walls 0 + bytes 57
  (l.135-140). Post-repair this holds IFF net 7 is on the CLEAN list
  (G-NOREG byte-identity on clean nets is the repair's own guarantee);
  it breaks iff net 7 is corrupt.
- LAUNCH-REVIEW RIDER: FIRST check net 7's status in the sweep's
  integrity-sweep-results.json. Clean → no rider needed (G-NOREG
  covers it; say so in the launch review). Corrupt → dated layer
  re-pinning FALSIFIER C to the repaired emission (recomputed first-hand
  at the launch review, pinned exactly: full sha, wall count, bytes).

### exp-045 (H009 skeleton timing) — no stored-key tension
- Consumes exp-043's OUTPUT (which by D024's queue order is produced on
  repaired machinery); no keys-fg-p1b.json references (grep-verified).
- LAUNCH-REVIEW note only: its func_key inputs are post-repair keys;
  any cross-references to FG-P1b-era keys in its prose must be read
  through the same clean/corrupt scoping as exp-043's.

### exp-046 (H012 identification cost) — no join; membership note
- Cohorts build regions FRESH (l.516/540: walls from `reps.build(net)`
  directly; no stored-key comparison). Post-repair it simply gets
  CORRECT walls.
- ONE nuance: cohort_a (l.507-520) takes the FIRST 50 nets that build
  out of ≤300 attempts (skip-on-exception). Post-repair some previously
  skipped nets build → the SAMPLE MEMBERSHIP differs from what a
  pre-repair run would have drawn. Since exp-046 has NOT run, there is
  no frozen membership to conflict with — the run defines its cohort at
  run time.
- LAUNCH-REVIEW note: record in the results layer that cohort_a
  membership is defined on the repaired machinery (expected skip drop
  140-convention → ~0 within the first 300 stream nets).

## The sweep dependency

Every rider above keys off the sweep's `integrity-sweep-results.json`
(the exact corrupt list + clean list). This is the second reason
(among D024's first: integrity of an adjudicated record outranks new
collection) the sweep holds its serial slot ahead of the repair.
