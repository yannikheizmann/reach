# λ140 (unit 156) — SECOND-HAND verification of the λ97 R1+R3 repair landing

**Status: COMPLETE. All five duties executed first-hand. Verdict:
CATCHES-FOUND (3 recorded, none load-bearing for the repair's
semantics; every load-bearing axis CONFIRMED). This report is the
second-hand record for the orchestrator's adjudication under the §28
two-hands regime; nothing here is authority until the orchestrator
adjudicates. λ140 does NOT adjudicate and does NOT fix anything.**

Session: second hand, fired by the orchestrator's staged prompt (λ140 /
unit 156). HEAD at start: aded105 (orchestrator ACCEPT at bfefeda
already landed). Prereg
`experiments/exp-018-exact-rep-efficiency/REPAIR-PREREG-R1R3.md` read
IN FULL first-hand (750 lines). λ97's record
`audits/lambda97-r1r3-repair-executor.md` read in full (incl. its 6
errata + the grid-label erratum). Plan committed write-first (c5e34ff).
Concurrent lane: λ137 (minutes-scale, its own audit dir only — expected
coexistence; no interference observed; both lanes' commits interleave
cleanly on origin/main).

All arithmetic in every decision path: exact `Fraction`s / integer /
string comparisons. Floats only inside Shannon entropy (log2 — the
registered convention). Nothing heavy was run (largest single job
~2 min nice 19; total ≈ 6 CPU-min, well inside the minutes-scale lane).

---

## D1 — CODE-DIFF AUDIT (`git diff 3721a37..HEAD -- reps.py`): CONFIRMED

The 346-line diff is exactly four sanctioned changes + the dated
header; nothing else in the file moved (cell construction, cost
models, `route_eval`/`net_eval`/`grid_check`, region assembly all
byte-unchanged; verified against the diff hunks and a full read of the
repaired file).

- **§2.1 (class rule, pass 2a)**: proportionality classes over
  `per_parent[s]["distinct"]` (the distinct live masked forms) with the
  EXACT μ-test of the spec (μ = r_e[0]/r_d[0] resp. r_e[1]/r_d[1];
  bias matched; any μ ≠ 0 — correct, since class lines must merge
  negative-λ forms like M1's (0,−1,1)/(0,1,−1)); constant-nonzero
  forms form no class; representative `d₀ = min(C)`; fires on |D| ≥ 2
  cell pairs with D inside one class; same `dim2d ∈ {1,2}` test; equal
  term → union, different → new-source wall via the §2.3 dedup. The
  one-bit fast path is kept VERBATIM (branch (a) unchanged).
  Dead-defensive skips audited: D[0] constant-nonzero (impossible for
  coexisting cells per λ92 §2.2), classless |D| ≥ 2 (dim ≤ 0 per the
  losslessness argument — and the kept f_B assert cross-checks the
  enumeration on every build).
- **§2.2 (branch (b))**: landed as pass-1-hamming-1-verbatim + pass-2b
  prefiltered |I| ≥ 2 (λ97 erratum 2's recorded shape; the examined
  pair SET is exactly §2.2's; ordering preserves union-find root
  evolution on clean nets per the corollary — audited and agreed).
  The `∈ {1,2}` prefilter over `pcons = unit_cons + big` matches
  §2.5 dev 1. (b1): I′ proportionality check via line_norm equality
  with `WallExtractionError` on failure; `|I′| = 1` inserts EXACTLY
  today's uline old-source (the mixed zero-row pair's uline is
  shadowed by its hamming-1 twin — audited: identical closures ⟹
  identical masked forms ⟹ twin in `by_parent` ⟹ pass 1 already
  inserted the same tuple under the same cell-level conditions);
  `|I′| ≥ 2` new-source under the dedup; representative i₀ = min(I′).
  (b2): unions at dim 2 ONLY; different term at dim 2 raises
  WallCompletenessError (per prereg); dim-1 contacts delegated to
  branch (a) (§2.5 dev 3). All defensive checks RAISE loudly — none
  masks a real failure. One dead-defensive path audited: a
  constant-nonzero differing row cannot occur between two full-dim
  parents (one sign's closure is infeasible), so the silent
  `line_norm → None` reject in `_insert_new_source_wall` for such a
  candidate is unreachable; mixed cases raise.
- **§2.3 (line_norm + storage-vs-key)**: `line_norm` is the spec
  verbatim (g = first nonzero of (a1,a2); (a1/g, a2/g, c/g)) plus the
  binding dated addendum ((0,0) → None). It is invariant under ALL
  nonzero rescalings (signed division), which is REQUIRED for the
  (b1) proportionality check (coincident zero-sets can be negatively
  proportional, e.g. n5287's κ=−1 rows (−2,−2,−1)/(2,2,1) — both
  normalize to (1,1,1/2)); the prereg's "positive rescaling" phrasing
  understates the implementation, which is the correct one.
  Storage-vs-key honored: old sources insert with plain `walls.add`
  (no geometric check — byte-identity); new sources via
  `_insert_new_source_wall` (dedup by key; degenerate stored tuples
  skipped in the scan; None-key candidates rejected).
- **§2.4/R3**: the pattern loop collects EVERY dim-2 hitting cell;
  >1 distinct term raises `WallCompletenessError` (subclass of
  AssertionError) with the machine-readable payload (W, bits,
  piece ids + terms, witness cells s/combo/cons) — verified live in
  the §4.5 case; else FIRST-hit assignment (byte-identical table on
  clean nets). The removed l.243-244 assert was dead code (sanctioned
  by the prereg).
- **No-regression corollary requirements**: pass ordering
  (today's (a), today's (b)-h1, 2a, 2b) keeps root evolution today's on
  clean nets (pass 2 provably no-op there); `adj_checks`,
  `dim2d_calls`, `DEDUP_SCANS` are outside the region JSON (the
  census hashes region only) — recorded as residual (c).
- **Silent behavior changes beyond scope**: none found. **Ambiguities
  resolved without erratum**: none found — the one cosmetic quirk
  (duplicate straddle probe points from the x-sweep/y-sweep base
  coincidence on diagonal walls; inflates the 656/9989/5554 witness
  LISTS) is probe-set redundancy, not a relaxation (see CATCH-C for
  its one real consequence).

## D2 — BATTERY RE-RUN: CONFIRMED (first-hand, both directions)

- **GREEN** (`battery_r1r3.py all` at HEAD, nice 19): ALL PASS,
  output BYTE-IDENTICAL to the committed
  `battery-r1r3-output-GREEN.txt` (modulo the machinery-load timing
  float). Artifacts: `green-rerun.txt`.
- **RED**: re-run FIRST-HAND against the pre-repair machinery via the
  battery's documented checkout-swap path (`git checkout 3721a37 --
  reps.py`, run, restore; tree verified clean after) — ALL PASS,
  BYTE-IDENTICAL to the committed `battery-r1r3-output-RED.txt`. This
  is NOT merely a check against λ97's committed outputs: the pre-repair
  machinery reproduced every pinned failure in my own session.
  Artifacts: `red-rerun.txt`. The battery's RED-side expectations are
  textually unchanged since 3721a37 (diff-audited; λ97's erratum-3
  "RED-side byte-identical" claim verified).
- **Battery-law compliance**: the battery's `sha` is fg_p1b l.63-65
  VERBATIM and the emission call is l.92-94 verbatim (verified against
  the census source first-hand). **§4.5 second-hand case (prereg: "run
  by the second hand as its battery-law red/green") — CONFIRMED**
  (`d5_sec45_revert.py`, battery-only patch written OUTSIDE the repo,
  never committed): with R1's class rule reverted and R3 kept, M1b
  RAISES WallCompletenessError with the full machine-readable payload;
  a clean-list control net still builds green under the revert (the
  corollary's no-op claim verified behaviorally). **Vacuity check
  (remit iii) — NOT VACUOUS**: the n=113 par pin is convention-free by
  construction (pure string lists); the convention-sensitivity lives
  in the region emission, where the pinned pre-repair U0 emission
  reproduces under the census convention and BREAKS under both drifted
  conventions (no `sort_keys`; no `default=str` — the latter cannot
  even serialize Fractions) — a regressed production call site goes
  RED. Artifacts: `d5-sec45-output.txt`.

## D3 — SPOT RE-DERIVATIONS (own LCG replay, own code): CONFIRMED

`d3_rederive.py` — λ140's own LCG replay (pinned from
battery_r1r3.py's census_net: seed 20261120, 14 draws/net, order
W1(2x2),b1(2),W2(2x2),b2(2),outw(2), F(next%5−2)), own truth
evaluation `my_f` (from-scratch ReLU, cross-validated EXACTLY equal to
the registered rp.forward at every decision point), own line_norm,
own second-difference probes, own grid-blindness arithmetic. The
machinery modules were used only through their registered entry points
(build/route_eval); the pre-repair side via the committed
`audits/scratch-l97/reps_pre_l97.py`, which I verified byte-equal to
`git show 3721a37:...reps.py` modulo the single documented HERE line.

- **Sliver nets 205, 656, 9989** (3 of the 32): par_keys cross-check
  OK; post emissions == recorded func keys; pre emissions == stored
  keys; pieces AND terms byte-identical pre/post; no lost line keys;
  recorded new walls confirmed (205: (0,4,−2); 656/9989: (2,−2,0)).
  TRUE kinks proven by my own exact second differences with one-sided
  affineness holding at both base points per wall (205: D2 = −3/5 at
  (−6,1/2) and (−3,1/2) — the y = 1/2 kink; 656: D2 = 4/5; 9989:
  D2 = 1/10 — the y = x kink). Misroute witnesses re-verified exactly
  (205: 2 unique, true −2/5 vs pre-routed 1/5; 656: 3 unique; 9989:
  3 unique); post-repair routing correct at every witness.
  Grid-blindness: pre-repair own-box step-1/2 grids are 0-fail on all
  three (the sweep's blindness confirmed first-hand), post-repair 0;
  slab arithmetic: witnesses sit at s = 1/5 (205, wall-lattice step
  2), s = 1/10 (656/9989, step 1) — strictly inside the grid-free
  slab between the new wall and the next lattice-parallel line; the
  exact fine scans bound the misroute strips (205: strip extent
  s = 479/240 < 2 ⟺ y ∈ (1/2, 1), exactly λ97's recorded strip;
  656: 239/480; 9989: 479/480).
- **Corrupt-list nets 17, 50, 129** (3 of the 247): par_keys OK; post
  keys == recorded cohort emissions, ≠ stored; pre keys == stored;
  pre-repair own-box grid fails == the sweep's own records EXACTLY
  (18/16/41 — battery↔sweep cross-validation reproduced first-hand).
- **Skip-list nets 114, 180, 285** (3 of the 140): par_keys OK; the
  pre-repair machinery raises `f_B != pieces` on every one (6≠7,
  7≠8, 2≠3 — the benign skip face); post-repair builds green with
  keys == recorded g140 emissions.
- 0 divergences. Artifacts: `d3-rederivation-results.json`.

## D4 — 279 ARITHMETIC + D018 RECOMPUTATION: CONFIRMED, with CATCH-A and CATCH-B

Load-bearing arithmetic ALL CONFIRMED first-hand (`d4_entropy.py`,
`d4-entropy-results.json`): 247 ∪ 32 disjoint = 279, all inside the
9,860 survivors; 9,581 + 279 = 9,860; the 279 emitted keys pairwise
distinct (at 64- AND 20-hex); every replacement is a real per-net
change (emitted ≠ own stored on all 279); my entropy code reproduces
the sweep's registered stored values EXACTLY (H_func_withcorrupt
11.52910086205841, H_func_clean 11.448044216985602, distinct 7,930 /
7,684, log2(1e4)).

**CATCH-A (convention inconsistency in the orchestrator's registered
D018 numbers — recorded, NOT adjudicated).** The orchestrator's
bfefeda numbers
    H_func post-repair = 11.529303701814351, ratio = 0.8676665608414741,
    distinct 7,930 → 7,931
reproduce ONLY under a key-length-MIXED column — emitted keys
truncated to 20-hex against full-64 stored (or the transpose; both
mixed variants give the identical multiset structure; my reproduction
Δ = 6.5e-13 / 4.9e-14). The census's OWN frozen convention
(fg_p1b: func_key = full 64-hex sha256; the stored column IS 64-hex —
both keys-fg-p1b.json copies byte-identical, lengths {64}; the
registered pre-repair H reproduces exactly on full keys) gives

    H_func post-repair = 11.527527862565071
    ratio              =  0.8675329156210965
    distinct           =  7,923.

λ140's own remit premise ("stored keys are 20-hex prefixes — truncate
the emitted 64-hex to 20 for convention parity") is likewise WRONG and
was refuted first-hand. The truncation step has no convention basis;
it makes all 279 replacements count as novel by STRING-LENGTH
MISMATCH, hiding the 8 genuine key mergers of CATCH-B. The
orchestrator's quoted robustness gap |Δratio| = 1.53e-5 is the
mixed-convention gap; the frozen-convention gap is 1.18e-4. **The D018
verdict is unaffected under either reading** (both ratios inside the
adjudicated bounds [0.850, 0.877]; the 0.5 bar untouched; the datum
robust to the repair) — but the registered numbers and the stated
"frozen census convention" are inconsistent with each other, and
which column is authoritative is the orchestrator's call.

**CATCH-B (the "ZERO collisions" sentence is refuted).** The
orchestrator's spot-verification record says "all 279 emitted
post-repair keys distinct (20-hex prefix), ZERO collisions with the
9,581 unchanged stored keys." Actual: **8** of the 279 emitted keys
are sha256-equal to stored keys of UNCHANGED (gnoreg-matched) nets —
emitted-net → stored-net: 357→1410, 458→224, 2228→6017, 2307→{3420,
8425}, 3092→4981, 6616→{3048, 5791}, 8128→7646, 8981→8244 (8 distinct
emitted keys; 10 pairs). Confirmed FIRST-HAND by independent rebuild
on (357, 1410) and (8981, 8244) (`d4_collision_confirm.py`): the two
nets of each pair emit byte-identical region JSONs while their par
keys differ. Cross-net region coincidence is unremarkable at this
census's duplication rate (9,860 survivors → 7,930 distinct stored
keys); NO per-net or multiset arithmetic is affected — but the
sentence as written is false.

Observations (no requirement violated): the 140 skip-net emitted keys
are 100 distinct (40 share regions with other skip nets — degenerate
coincidences; nothing requires them distinct; they stay out of H_func
per the frozen format). The g140 tier == the stored null-func set
exactly; skips counter = {'AssertionError': 140}.

## D5 — §4.4 RULE APPLICATION: CONFIRMED, with CATCH-C

Full-record machine check (`d5_records.py`) over ALL 32 sliver
records: every one has proven=true, pieces AND terms byte-identical
pre/post, NO lost line keys, pre_func == stored == the keys column,
non-empty new walls, emitted ≠ stored, and every recorded "witness"
is a genuine misroute (pre_routed ≠ true). My three spot re-derivations
(D3) confirm the rule was applied with the exact-Fraction machinery
the prereg pins — not a relaxed variant. The battery's `proven`
criterion (≥1 misroute witness at exact straddle probes + no lost
lines) matches the pre-registered rule's letter; pieces/terms identity
is additionally recorded and machine-checked.

**CATCH-C (the "≥2 witnesses everywhere" bookkeeping claim is false at
n=5554).** λ97's report (d), the CRITIC registration, and the
orchestrator's adjudication all state "≥2 exact misroute witnesses"
for EVERY one of the 32. Actual at **n=5554**: 1 UNIQUE witness —
(141/40, 139/40), pre-routed −2/5 vs true −1/5 — recorded TWICE in the
list (the duplicate is the battery's double-sweep probe-generation
quirk, which also pads the probe lists of 656/9989). The
PRE-REGISTERED rule does not demand ≥2 (proof = exact point probes +
no lost lines), and λ140's first-hand re-derivation of 5554
(`d5_n5554.py`) confirms the clean→corrupt adjudication is SOUND:
true kink on (2,−2,0) (D2 = 1/5 at base (139/40,139/40), 3/20 at
(0,0), one-sided affine both), genuine witness, own-box (M=7)
pre-repair grid 0-fail (grid-blind), post-repair clean, pieces/terms
byte-identical — and the misroute region is actually LARGE in the
offset direction (239/240 sampled diagonals misroute somewhere); the
battery's 5 probe bases simply mostly missed it. So the ADJUDICATION
stands; only the uniform "≥2" sentence is false.

## Adversarial search (remit iv): CLOSED on all three faces

1. *Repaired pieces ≠ f_B*: all λ140 builds green (pieces == f_B);
   the cohort pass built all 10,000 nets with the f_B assert live —
   the equality lemma's cross-check never fired post-repair.
2. *A repaired build with a wall still missing (R3 must fire)*: the
   cohort's 10,000/10,000 non-raise under the live R3 invariant
   certifies no net in the repaired machinery has a dim-2 pattern
   region overlapping two terms (the silent face is self-certifying
   now); the §4.5 revert proves R3 actually FIRES when a wall is
   missing (M1b, first-hand).
3. *A byte change on a clean-list net without §4.4 adjudication*:
   the cohort's 9,581 byte-match + 32 adjudicated = 9,613/9,613, no
   unadjudicated mismatch; λ140's independent re-derivations confirm
   205/656/9989 (+5554) as genuine grid-blind slivers and reproduce
   three corrupt-list and three skip-list records exactly.

## Verdict per duty

| duty | verdict |
|---|---|
| D1 code-diff audit | **CONFIRMED** (0 unrecorded ambiguity resolutions; 0 silent scope changes; all defensive checks loud; 1 cosmetic probe-duplication quirk → CATCH-C's root) |
| D2 battery re-run | **CONFIRMED** (GREEN byte-identical at HEAD; RED byte-identical first-hand via checkout-swap at 3721a37) |
| D2b §4.5 + vacuity (remit iii) | **CONFIRMED** (WallCompletenessError fires with R1 reverted, R3 kept; battery NOT vacuous) |
| D3 spot re-derivations | **CONFIRMED** (9 nets, 0 divergences; kinks, witnesses, grid-blindness arithmetic, sweep cross-validation all reproduce) |
| D4 279 + D018 | **CONFIRMED load-bearing**; **CATCH-A** (registered numbers computed under a length-mixed key convention; frozen-convention values recorded above) + **CATCH-B** (8 collisions; "ZERO collisions" refuted) + remit-premise correction (stored keys are 64-hex) |
| D5 rule application | **CONFIRMED** (all 32 records satisfy the pre-registered rule; spot re-derivations confirm exact-Fraction application); **CATCH-C** (n=5554: 1 unique witness, not ≥2; adjudication independently re-confirmed sound) |

## OVERALL SECOND-HAND VERDICT: CATCHES-FOUND

The repair landing itself (dated layer, battery, cohort tier) is
CLEAN on every load-bearing axis λ140 could test first-hand — the
semantics match the frozen prereg, both battery directions reproduce
byte-identically, the 140-skip stratum closes, the 279 arithmetic is
exact, and every spot re-derivation confirms λ97's evidence. The three
catches are all in the ADJUDICATION/REGISTRATION LAYER, not the
machinery:

- **CATCH-A — severity MEDIUM** (registered-number defect): the
  orchestrator's D018 rule-(ii) registered numbers were computed under
  an inconsistent mixed key-length convention; the frozen-convention
  values are H=11.527527862565071, ratio=0.8675329156210965,
  distinct=7,923. D018's verdict is robust under both. The
  orchestrator should decide which column/numbers are authoritative.
- **CATCH-B — severity LOW** (false descriptive sentence): "ZERO
  collisions with the 9,581 unchanged stored keys" — actual 8
  (first-hand rebuilt).
- **CATCH-C — severity LOW** (false descriptive sentence): "≥2 exact
  misroute witnesses" on every one of the 32 — actual 1 unique at
  n=5554 (first-hand re-derived; the adjudication itself is sound).

λ140 does not adjudicate these; per the two-hands regime they pass to
the orchestrator. No fixes were made — λ140 is the second hand, not a
third repair.

## Artifacts (all under audits/lambda140-r1r3-second-hand/)

report.md (this file); green-rerun.txt; red-rerun.txt;
d3_rederive.py + d3-rederivation-results.json;
d4_entropy.py + d4-entropy-results.json; d4_collision_confirm.py;
d5_records.py + d5-records-output.txt; d5_sec45_revert.py +
d5-sec45-output.txt; d5_n5554.py.

## Commits (prefix "λ140:", targeted adds only, pushed incrementally)

- c5e34ff — write-first plan (duties 1–5, falsifiers, cost discipline)
- 932ef4f — D2 GREEN+RED battery re-runs byte-identical (both directions)
- 89bb6cc — D3+D4 re-derivations + CATCH-A/CATCH-B
- (this commit) — D5 + §4.5/vacuity + n=5554 re-derivation + final report
- CRITIC-PROTOCOL tail registration follows this commit (the NEXT
  FREE marker is stale since λ106; per the λ94/λ97 pattern this block
  does not consume it)
