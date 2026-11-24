# exp-040 — FE-P3: the arrangement-confinement law in its refutable
# closed form, on a FRESH pinned universe

Preregistration: `PREREGISTRATION-FE-P3.md` in this directory
(frozen, commit c84e863; PIN-3a dated layer 5d40bc0 — both BEFORE
the run). Executor: `run_exp040.py` (first-hand; findings
CANDIDATE pending the second hand per the prereg's own §0). The
tested statement is VERBATIM the λ66-B refutable restatement: the
moving carriers are enumerated in CLOSED FORM from net parameters
alone (u₁-lines + z-row kink lines; no deep_path_data in the
prediction), on a fresh pinned-LCG universe (seeds 1000k+80009,
40 (w,ν) pairs, disjoint from exp-029's 414 members and exp-030's
16 combos — asserted in-code), with the changed-set census taken
SYMMETRICALLY (A-side, A-only, B-only, fd, dims1).

## RESULTS (2026-11-20, first-hand; CANDIDATE pending the second hand)

**§6 PRIMARY: CONFIRMED at this fresh universe — 0 falsifiers over
the full symmetric census of 2,405 changed entry-occurrences**
(146 dims1 + 845 A-side path entries — all of them A-only — +
893 B-only + 521 fd) across **101 clean crossings** (40
boundary artifacts — tie/clustered-wall mirror constructions,
per PIN-3a — preserved in the results JSON with their
wall-in-interval lists; 141 members total, 2 freshness redraws
per PIN-2a).

Post-run robustness checks (first-hand scripts, run-output
preserved):

1. **Superset direction:** the closed-form moving set differs
   from the deep_path-derived set on 316/2,405 entries — ALL
   316 are closed ⊇ deep (conservative supersets: the closed
   form emits z-row lines at parents the deep-path trans map
   omits; matches λ66-B's in-cohort observation). None
   incomparable; no closed-form line is missing vs deep.
2. **The harder test:** re-running the adjacency test with the
   SMALLER deep-path sets passes 2,405/2,405 with 0 fails — the
   confirmation is NOT an artifact of the superset prediction.
3. **Attribution:** closed-form (u₁ 1,749 / both 544 / zrow-only
   112); deep (u₁ 2,065 / both 228 / zrow-only 112). The
   zrow-only (L_A-carried) core is IDENTICAL under both
   predictions: 112 entries carried by the L_A line alone —
   F-29.5's mechanism, now confirmed out-of-cohort.
4. **Base rates (honesty constraint per §6):** unchanged-entry
   pass rates 0.8942 (paths) / 0.8614 (dims1) — LOWER than the
   in-cohort 0.9837/0.9713, i.e. the law's separation from the
   no-change null is STRONGER out-of-cohort, not weaker.

## Executor erratum (recorded before freezing; data unaffected)

Run 1's printed summary line "CHANGED entries: 1512" omitted the
893 B-only entries from the printed TOTAL (the falsifier logic
and the JSON sub-counts always included them; the §6 PRIMARY
verdict was correctly computed over all 2,405). The summary line
was fixed and the run repeated (deterministic): run-1's
artifacts preserved verbatim (`run-output-1.txt`,
`results-e040-1.json`); the canonical artifacts are
`run-output.txt` + `results-e040.json` (identical data except
the corrected total fields). Census sizes per class identical
across both runs.

## Consequences

F-29.6's registration upgrades: the arrangement-confinement law
now holds (a) in a circularity-free closed-form operationalization
(the prediction uses net parameters only), (b) out-of-cohort
(fresh universe, disjoint seeds), (c) with the symmetric census
(the B-side gap λ66-B found is closed: 893 B-only entries all
pass), at (d) stronger base-rate separation than in-cohort.
Recorded as **F-40.1-CANDIDATE** (the closed-form
arrangement-confinement law, fresh-universe confirmation) in
knowledge/FRONTIERS.md; registration (merging with F-29.6's
registered scope) pending the second hand.

## Honest cost accounting

Run 1: 99 s; corrected run 2: 73 s; the two post-run robustness
scripts: ~3 min total. Single-core, exact Fractions throughout,
deterministic (pinned LCG; full outputs preserved).

**[ADJUDICATED 2026-11-21:** λ77 (UNIT NINETY-SIX) ACCEPT — zero
catches; the adjudicator additionally re-ran the census independently
(101/40/2405/0, base rates, 0 per-entry diffs, 51 s). **F-40.1 →
REGISTERED**, merged with F-29.6's refutable scope; dated block at
knowledge/FRONTIERS.md (arrangement-confinement row). Report:
audits/critique-l77-f401-confinement-census.md.]
