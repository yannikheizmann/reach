# Critic audit — exp-020 (the d = 3 wall inventory)

Date: 2026-11-18 (same day as the registered run). Protocol:
knowledge/CRITIC-PROTOCOL.md (chunked mechanism; re-run/review
chunk types only, per the exp-016..019 envelope: short prompts,
background chunks, main-agent-side execution with chunk
verification where the environment blocks or kills the chunk).
Every chunk finding was verified FIRST-HAND by the main agent
before acceptance; every accepted repair was applied and logged
the same day. STATUS: ALL FIVE CHUNKS COMPLETE — AUDIT CLOSED,
0 outstanding FLAW after the E-020-5 repair.

## Chunk outcomes

| chunk | type | outcome |
|---|---|---|
| A20 | RE-RUN (main-agent-side; the wrapper script was permission-blocked, the identical steps executed individually) | **PASS** — registered run re-run (exit 0): stdout byte-identical after stripping only wall-clock values (`(NNNs)`, `sweep:`, `wall time:`, `elapsed`); results.json identical modulo `meta.cost` (committed 260.6 s wall vs fresh 250.9 s). Committed artifacts backed up → restored → `git status` clean; results commit remains e14f483. |
| A20v | REVIEW | **VERIFIED** — re-ran both identity comparisons independently (12/12 stdout lines; JSON identity True); confirmed the restore is genuine (clean tree, last results commit e14f483). |
| B20 | INDEPENDENT RECOMPUTE (main-agent-written per the B19 precedent, fresh code, stdlib-only imports) | **PASS — 3,785 checks / 0 fails (0.2–0.4 s)** |
| B20v | RE-RUN + REVIEW | **VERIFIED** — re-run byte-identical (3,785/0); import closure stdlib-only (no d3mach/tropics/probe_smoke/run_exp020 anywhere); frozen tables ast-extracted as PURE DATA (verified: single assignment each, literals + `F(int)` only); check arithmetic independently re-derived (480+5+2448+818+29+5 = 3,785; grids 408/408/136 = 952). |
| C20 | REVIEW (no-bias / overfitting / circularity) | **VERIFIED — no bias**: prediction-before-run confirmed by commit chronology (27ce43e 19:02:20 frozen registration incl. W1–W6/S1–S3/P-A..P-C → 371f8ab 19:19:30 run script + calibrations → e14f483 19:26:37 run results); probe FAILs preserved verbatim (probe-output-run2.txt: 6 FAIL lines + FAIL verdict, committed at freeze); `fails: []` and all-zero tally summing to 6,071; the P-C2 regime keys are a pure parameter function (regimes neg/int/edge+/ext from δ=±2\|w\|; ν-flags vs 0, 1, ν_d=(δ−2)/4, ν_s=(δ−2)/2) matching the frozen §4.1 criteria — not fittable to sweep data. One honest observation (disclosed, not a flaw): E-020-3's measurability re-formalization was post-freeze but strictly pre-run, disclosed in §0, wall set unchanged. |
| D20 | REVIEW (record discipline) | **FLAW — 2 real prose slips in analysis.md, repaired as E-020-5 (commit 9d6707d)**: (a) §3 by_type bullets "30 + 5" → 30 + 4 and "1 + 7" → 1 + 8 (the pure corner-wall-double pair (3,1/2)→(4,1/2) at ν=1/2 was misbooked into the ν=0 bullet); totals 91 pairs / 107 flag-memberships and every machine datum correct; (b) §8 cost line miswritten as an equation (157.1 + 85.3 = 242.4 s sweeps ≠ 260.6 s total wall, which includes the prediction-check phase). Both confirmed first-hand against results.json by_type and meta.cost before acceptance. All other mandated cross-checks verified (952/6,071/0, 266/257/91, 0/0/10, 18/17/27, §0 append-only — 27ce43e→current diff is pure additions for E-020-1/2; E-020-3/4 first appear in 371f8ab, so the erroneous E-020-3 wording was never silently edited). D20 also independently recomputed the whole Part C locus from key_sigs + keyC (247 pairs → 91/10/0, by_type reproduced field-for-field). |
| E20 | REVIEW (paper math, no machinery executed) | **VERIFIED** — all three frozen Part C derivations re-derived from σ piecewise linearity and reproduced exactly on the frozen witnesses: (1) the (1,1,1) cell law (u_min = δ−2 for δ>2 else 0; cells = 2 iff u_min−4ν<0) on S1/W4/W2-class rows; (2) the ν=1 composition drop (per-parent P-terms m₁+m₃ = u+(1−ν)T and T; at ν=1 all four (1,·,·) sum-forms equal u — exactly 3 merges, P_B 8→5, Q_B/ref_B unchanged with merged sum-cells keeping distinct Q-parts) on W1 (1,1,2) gl (8,5,8,4) and (1,1,1) gl (5,5,8,4); (3) the E-020-1 external Q-law (Q_B = 4 + [any T-cell], the all-0-pieces-glue-to-one mechanism confirmed by W5's three T-cells → 5; Q_B(ν=0) = 1) on (1,3,0), (1,5,1), W5, W6, S1/S2/S3, and the C_MAP edge/ν≤0 rows. Two scope notes about the AUDIT PROMPT's labels (not the frozen material): the prompt miswrote W1 as (1,1,1/2) (the frozen W1 is (1,1,2)) and cited (1,7,1/2) as a frozen-table witness (it is not one; the prediction is corroborated by the regime-identical frozen row (1,5,1/2)→(1,1,1,1,0) and is the only value consistent with the committed run row gl (4,4,4,4)). |

## B20 detail (the independent evidence)

- **B20.1** Part C, all 136 nets: fresh (per, glued, global, M)
  == the committed rowsC; and fresh per+gl+big+M == ALL 18 frozen
  probe-table rows (C_TABLE/C_NEG/C_MAP), extracted as pure data.
- **B20.2** Part C keys + measurability recomputed from the FRESH
  signatures: 27 keys, 0 constancy violations, 91 change-pairs,
  exactly 10 coincidences, 0 unclassified — == the committed
  P-C2 report.
- **B20.3** Part A, the full chain on 408 nets: fresh ==
  rowsA == the REGISTERED exp-017 artifacts (per fields
  [0,1,2,3,5]; gl == glob[:4]; big[0] == glob[5]; M) — the
  d=2→d=3 per-field mapping independently re-validated.
- **B20.4** Part B artifact-side, 408 nets: big[0] == glob[5],
  M == registered M; both strata (±1, 4, 1/2) hold gl (2,2,2,2),
  M 14. DISCLOSED SCOPE: Part B per-parent tuples are NOT freshly
  recomputed (the tilted u₂ = x₂+x₃ cut makes parent regions
  non-box polytopes; not reimplemented) — the shared
  family-readout code path is fully exercised by the 408-net
  Part A chain, and Part B machinery-side is covered by A20's
  byte-identity re-run.
- **B20.5** bite-domain structure from FRESH signatures: silent
  side uniform; δ=+2 left-bites all 8 ν-rows, right-bites only at
  ν=1/2; neg-regime ν=1 B-layer no-op WITH the global layer still
  splitting (P_R³ 8→5) — the headline dimension-stable law
  re-derived independently of the run machinery.
- **B20.6** results.json internal consistency: fails []; tally
  6,071/0; ok flags 952; A5/B4 reports clean (18/17 keys, 0
  constancy violations, 0 coincidences).

## Audit-side honesty notes

- B20 run-1 FAILED 73 checks — MY OWN audit script's bug: the
  u-cut interval (−δ/w, 2] was not clipped to the box, so
  external-δ nets took an off-box u-floor of 0 instead of the
  true on-box floor δ−2; the committed rows caught it (this is
  exactly the corner-wall geometry the frozen pc map encodes,
  e.g. the S1 stratum (1,3,1/2) whose (1,1,0) parent has an
  inactive cell iff 2ν > δ−2). Fixed (clip los/his to [−R, R])
  and re-run to 3,785/0; the failing first run is preserved in
  the session transcript. The auditor audited.
- The A20 wrapper script (e20_a20_rerun.sh) was permission-blocked
  by the environment; the identical backup→re-run→restore→compare
  procedure was executed as individual commands, and chunk A20v
  verified the restore and re-ran the comparisons first-hand.
- My E20 prompt contained two label slips (W1 miswritten as
  (1,1,1/2); (1,7,1/2) presented as a frozen-table witness);
  chunk E20 worked from the frozen file and flagged both. No
  frozen material affected.

## Repairs applied (same day, logged)

- **E-020-5** (README §0, append-only; commit 9d6707d): the two
  analysis.md prose slips quoted verbatim (by_type 5→4 and 7→8
  with the misbooked pair named; the cost "equation" replaced by
  sweeps-vs-wall wording), analysis.md corrected with inline
  erratum pointers. No machine datum, registered prediction,
  check, or verdict affected.

## Verdict

AUDIT CLOSED — 0 outstanding FLAW. The registered run is
reproducible byte-for-byte modulo wall-clock values; Parts A and C
are confirmed by a genuinely independent no-machinery recompute
(the full Part A chain to the registered d=2 artifacts included);
the records are unbiased, prediction-before-run is
commit-timestamped, the correction log is append-only through six
entries plus E-020-5, and every quoted count in the records now
recomputes exactly from the committed artifacts.
