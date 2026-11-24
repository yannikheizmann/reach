# λ129 (unit 145) — Adversarial review of the 2026-11-21 NIGHT adjudication batch

- **Date opened:** 2026-11-21
- **Reviewer:** λ129 lane (adversarial reviewer, non-compute), fired by the orchestrator
- **Status:** REVIEW COMPLETE (2026-11-21 night) — skeleton was committed
  first per the write-first mandate (commit e00a36d, before any review work);
  findings + catch register below. Results PROVISIONAL §28 — the orchestrator
  adjudicates catches with first-hand re-verification.
- **Prompt:** audits/lambda129-review-night-batch-PROMPT.md (read in full; one counting slip recorded in Findings — "seven" adjudications vs six enumerated — no other garble)
- **λ129 verification artifacts (this directory):** `verify_pair86_chain.py`
  (the pair-86 chain re-derivation + λ129's own exact evaluator; run output
  preserved in `verify-pair86-output.txt`), `recount_l121_l126_l127.py`
  (the own-code recounts of the λ121/λ124 comparator cells + anchors +
  partition + BAR-COST + the λ126 bar counts + the λ127 aggregates + own
  ANOVA R²; output in `recount-output.txt`). Lane verifiers re-run by λ129
  read-only: λ121 verify.py (35/35), λ127 verify-analysis.py (0 failures).

## Review surface (from the prompt; every layer to be read in full)

1. **λ121** — audits/lambda121-shallow-cert-repair/report.md (skeleton, D1–D7,
   adjudication) + H028 (both layers incl. the λ124 correction riders): the
   four-bar reading; the C5 extension; the census-box correction.
2. **λ124** — audits/lambda124-verify-l121-chain/report.md (catch register +
   adjudication) + the H019 dated correction rider (two-directional discipline)
   + the λ94 staged prompt's notes 5c + 5c-erratum: verify the direction logic
   is stated correctly EVERYWHERE it appears (λ118/λ122 propagation pattern —
   hunt restatement surfaces).
3. **λ123** — audits/lambda123-row-direction/report.md (all layers) + the
   H021 follow-on layer #2: the three-bar reading; the (V)-necessity proof
   statement; the direction-essential taxonomy; the ps-audit correction.
4. **λ125** — audits/lambda125-creative-candidates/report.md (register +
   adjudication) + the three PREREGISTRATION-CANDIDATE-* skeletons:
   FIRE/HOLD/DROP dispositions; the scan-grade discipline.
5. **λ127** — audits/lambda127-cell-census/report.md (all layers incl. the
   second-hand pass) + H029: the middle-band reading; the F2 scope correction;
   the four exact-count fixes.
6. **λ126** — audits/lambda126-canon-eval/report.md (all layers) + H030: the
   four-bar reading; the C1 convention-dependence handling; the crossover law.
7. **The orchestrator's own verification computations (MOST-WANTED):**
   - the λ123 pair-86 chain grid verification (12 steps × 1089 points);
   - the λ123 double census re-run + the string-embedded-timing determinism lesson;
   - the λ126 independent bar recounts from the per-net records;
   - the λ127 verify-analysis.py re-run;
   - the extended comparator cells (λ124-covered — check the corrections
     propagated).
   Each to be re-verified first-hand.
8. **Consistency:** PORTFOLIO and STATE entries vs the underlying reports; the
   λ/unit ledger (λ121 = 137, λ123 = 139, λ124 = 140, λ125 = 141, λ126 = 142,
   λ127 = 143, λ128 = 144 in flight, λ129 = 145); append-only discipline (git
   log is the authority); frozen-bar texts quoted verbatim in every
   restatement.

## Verification plan (pre-committed)

- Seconds-scale recounts of my own from the FROZEN artifacts only; no
  minutes-scale runs (the λ126/λ127 runs are done — recount from their
  committed results JSONs).
- Hunt the established failure modes:
  - direction/claim attribution (the λ124 MAJOR species — check every
    margin/clearance sentence against its actual leg direction);
  - cohort/stratum definitions;
  - propagation gaps (corrected in one place, not another — λ118/λ122 pattern);
  - presentation defects (counts without grids/conventions — the λ122 MAJOR
    species);
  - scope creep past §29/§27 gates;
  - bar re-wording (frozen texts must be verbatim).
- Classify every finding: BLOCKER / MAJOR / MINOR / BOOKKEEPING, with exact
  locators and proposed dated-layer fixes.
- Constraints honored: READ-ONLY on the repo except this directory; no edits
  to records, hypotheses, PORTFOLIO, STATE, or staged prompts; exp-042 and the
  λ128 lane off-limits; targeted git add only (this directory); no heavy
  compute.

## Findings

**Status: REVIEW COMPLETE (2026-11-21 night).** Every surface layer read in
full; every most-wanted target re-verified FIRST-HAND with λ129's own code
(scripts `verify_pair86_chain.py` + `recount_l121_l126_l127.py` in this
directory; outputs preserved below). Prompt-garble check (λ100/λ101): one
counting slip — the prompt says "seven orchestrator adjudications" but
enumerates six (λ121, λ124, λ123, λ125, λ127, λ126); "λ124's own catches" is
a sub-item of the λ124 adjudication, not a seventh. Recorded, proceeded; all
six enumerated lanes + their record layers (H028, H029, H030, the H021
follow-on layer #2, the H019 two-directional rider, λ94 5c/5c-erratum) were
reviewed in full. No other garble.

### 1. λ121 + H028 — VERIFIED (all layers)

- All four bars re-read as frozen; **verify.py re-run by λ129: 35/35 PASS**
  (my own run, seconds-scale).
- My own recount from the frozen census records with λ105's own cohort
  definitions (complete() read first-hand at base_rate_census.py l.664):
  anchors 140/9,860/8,821/7,754/1,067 exact; mechanism partition
  {box_exceeds: 1,067} with zero incidence of every other mechanism field;
  oracle n_checked==10 on all 1,067; BAR-COST B = 94.197 s, 54.0/B = 0.5733,
  3B = 282.6 s; flat-rich 3,737 complete / 3,902 all-clean; the 165 rescued
  flat-rich all-LL; every flat-rich clean net LL (0 counterexamples);
  enrichment 2.0749 → 2.2606. All exact.
- The census-box correction (H028 rider item 1) verified: the frozen census
  box is [−4,4]² (M_BOX = F(4) at base_rate_census.py l.87, read first-hand).

### 2. λ124 + H019 rider + λ94 5c/5c-erratum — VERIFIED with CATCH-1 below

- The CATCH-1 direction logic re-derived by me and CONFIRMED CORRECT: the
  substantive exp-042 leg is trained-BELOW (H019 l.710–712 verbatim), so the
  LOWER extended column is the tighter bar (extended-clearance ⟹
  frozen-clearance, not the converse); the amendment's original a-fortiori
  sentence was indeed wrong for that leg. The riders on H019/H028/λ94 are
  present, correct, and binding.
- Restatement-surface hunt (grep across all .md): the correction is carried
  on H019 (the binding rider, directly beneath the corrected layer —
  append-only correct), H028 (rider), λ94 (5c-erratum), STATE (the λ124
  adjudication entry, adjacent to the λ121 entry it convicts, plus the H019
  rider explicitly names the λ121 adjudication's sentence). ONE surface
  restates the convicted claim with no pointer anywhere in its file:
  **PORTFOLIO.md l.667 — see CATCH-1.**
- Numbers: zero propagation drift on any extended-comparator cell across all
  layers (grep + my exact recounts).

### 3. λ123 + H021 follow-on layer #2 — VERIFIED (most-wanted targets included)

- **Pair-86 chain (the most-wanted orchestrator computation) — re-verified
  FIRST-HAND by λ129's OWN evaluator** (no lane verify code used): the lane's
  deterministic d_bridge re-derives the chain in seconds; 12 steps, exactly
  one D-step `D(unit 1 → (0,1), b′=−3) [D-KILL]`; **0 f-mismatches across all
  12 steps × 1089 points** ([−2,2]² at step 1/8, 33×33 — the grid spec
  matches the adjudication's); endpoint anchors f(step1.b) vs net 223 and
  f(step12.a) vs net 1169: 0 mismatches each; the D-step's after-state
  z1 max over the box = −1 < 0 (dead on the whole box, wall y=3), and the
  move is pure (only W1[1]/b1[1] changed — before row (2,0), direction (1,0)
  exactly the reported rep-only direction).
- The **string-embedded-timing determinism lesson verified at the mechanism
  level**: rowdir_census.py l.2025–2032 embeds `{proj2000:.0f}s` inside the
  `fallback` STRING; the committed results.json carries
  stream.fallback = "full scope n ∈ [1,2000] (pilot projected 192s ≤ 480s)"
  while the timing lives in separate numeric keys (pilot_seconds,
  projection_seconds_2000, full_seconds) — a key-based strip filter cannot
  see the embedded "192s". The gotcha is real exactly as recorded.
- The frozen results.json reproduces every adjudicated census number:
  connected@C 37 / scope@C 45 / unconnected@C 9 / connected@2 82; bars all
  FIRES with the residue list [87, 88, 17, 20, 21, 32, 48, 63, 70];
  bridge move census D:2/inv:D:5 as reported.
- The (V)-necessity hand proof re-derived by me: sound (open visibility set
  → ball U; forced identity σ(z′)=z on U → z′−z affine zero on an open set →
  a′=a, contradiction; symmetric Vis_new argument identical; lemma (α) by
  the same structure; the L-B tangency concern correctly dissolved by
  openness). The ps-audit correction (the orchestrator's one catch) is
  properly recorded in the adjudication; the false statement remains in the
  L-D layer beneath its correction, per append-only discipline.

### 4. λ125 + the three preregistration skeletons — VERIFIED

- Register/skeleton consistency: C-1 CANON-EVAL → λ126 (fired), C-3
  CELL-CENSUS → λ127 (fired), C-2 CCA HOLD (exp-039-gated + mandatory
  arXiv:2611.07233 first-hand read) — skeletons present at
  knowledge/frontiers/FH/PREREGISTRATION-CANDIDATE-{CANON-EVAL,CELL-CENSUS,
  ORBIT-DEDUP-CCA}.md and consistent with the register sections.
- Scan-grade discipline: every novelty verdict labeled SCAN-GRADE/never
  load-bearing; both-way bars proper pairs; queue-duplication screen checks
  out against STATE's frozen queue; §27 discipline present (no trained-scale
  inference claim anywhere in the candidates).

### 5. λ127 + H029 — VERIFIED (most-wanted target included)

- **verify-analysis.py re-run by λ129: PASS, 0 failures** (my own run) —
  including the R²(T) exact recomputation, the F2 ordering-comparison scope
  (3 strata: LL|M,M,M,N + rider GLUE/KINK), the p10/p90 robustness, the
  40/40 kill-bar.
- **My OWN raw-sum ANOVA R²(T)** from census-records-cells.jsonl joined to
  the λ114 atlas (independent of both the lane's mode_analyze and
  verify-analysis.py): **exactly equal to the registered 37-digit fraction**
  (integer equality verified); 24 denominator T-types; mean 53550/8821;
  c_geo ≥ 6: 4,164; n_cells ≥ 6: 4,736; min 1 / max 27; gap join 3,605
  negative / 2,067 zero.
- The middle-band reading is the frozen third branch read exactly (R² 0.4416
  ∈ [0.10, 0.50); PREDICT FALSIFIED on the R² conjunct; SCATTER FALSIFIED;
  legs separate). The F2-scope second-hand correction is sound (the frozen
  F2 words target strata in the ordering comparison; the generic is the
  reference side; the verdict is unchanged under either reading — both
  include LL|M,M,M,N, GLUE, KINK).

### 6. λ126 + H030 — VERIFIED (most-wanted target included)

- **All bar counts + both sensitivity columns + the crossover structure
  recounted by my own code from results-l126.json per-net records — every
  count exact**: LCG lose 26/28, upset 2/28 (rand11 22<24 supp 3; rand14
  23<24 supp 2), 0 ties; trained win 11/36 (supp {0×8, 2×2, 6×1} — the
  supp=2 pair is bump-a2-s0/fold-a0-s0; the supp=6 late win fold-a2-s1
  40<42 exact), strict lose 23 + ties 2 (xor4-a1-s1 33==33, fold-a0-s1
  31==31) = 25/36; sensitivity 5/28 and 15/36; medians 47 / 40.5 / supp
  6.0; ranges 22–59 / 4–133; all 11 wins ≥ 2 dead units; 8/11 supp=0 at
  ops_SC1 = 4; G1 mismatches sum 0; F2 disagreements sum 0; random-9: 8 run
  nets all lose (ops_SC1 48–134 vs ops_D 31–42) + rnd-a2-s2
  TIME-CAPPED-EXCLUDED.
- **Bar texts VERBATIM**: λ126 §1's bar quotes and λ127 §4's blockquotes
  compared text-for-text against the frozen preregs (CANON-EVAL §3 /
  CELL-CENSUS §3) — no re-wording anywhere; the C1-convention
  primary/sensitivity split and the F2 scope subtlety are pre-declared
  non-gating/operationalization items, not bar-shopping.
- The C1 convention-dependence (11/36 vs 15/36) honestly recorded as a
  first-class datum, exactly as the §27 standard requires.

### 7. Consistency: PORTFOLIO / STATE / ledger / append-only

- STATE's six adjudication entries (λ121/λ124/λ123/λ125-embedded/λ127/λ126)
  are consistent with the underlying reports (numbers, verdicts, riders).
- λ/unit ledger verified in STATE: λ121 = 137, λ123 = 139, λ124 = 140,
  λ125 = 141, λ126 = 142, λ127 = 143, λ128 = 144 (in flight), λ129 = 145
  (this lane) — matches the prompt's ledger exactly; next-free chain
  unbroken (…→λ124/140→λ125/141→…→λ127/143→λ128/144→λ129/145).
- Append-only/write-first verified via git history: every lane's skeleton
  commit precedes implementation and results (λ121 a46fcc1; λ123 15f9073;
  λ124 7424ae3; λ125 fd0926c; λ126 42ec1b3; λ127 dc17d77); layers appended
  incrementally; the λ127 two-hands structure (original session results →
  second-hand correction → adjudication) is fully visible in history; no
  rewrites.
- Compute discipline: exp-042 (PID 78473) in flight at ~99.8% CPU / 348:53
  CPU-min at my audit — untouched; the λ128 lane untouched (not accessed);
  all λ129 runs seconds-scale, nice 19, single process; no writes outside
  this directory (git status clean except this directory).

## Catch register

**CATCH-1 (MINOR — propagation gap; the λ118/λ122/λ124 pattern recurring at
one uncorrected surface).**
Locator: `hypotheses/PORTFOLIO.md` l.667 (the W5-1 dated update): "the
exp-042 landing comparators gain an EXTENDED column (LL 0.47493, fully-live
0.56747, universe 0.44235 — all lower, all margins strengthen; frozen
comparators remain the preregistered evaluation)".
Evidence: "all margins strengthen" is the exact sentence species λ124
CATCH-1 (MAJOR) convicted — true only for the above-direction (LCG
enrichment) legs; the substantive exp-042 leg is trained-BELOW, where the
LOWER extended column is the TIGHTER bar and the margin NARROWS. The
correction riders landed on H019 + H028 + λ94-5c-erratum + STATE, but grep
confirms NO pointer exists anywhere in PORTFOLIO.md (no λ124, no
"two-directional", no "tighter bar"). The λ124 lane read this very line (its
cosmetic #2 quotes it) yet flagged only the clean-built-qualifier cosmetic;
its proposed fix listed pointers for H028 + λ94 only. The programme's own
λ122 lesson ("every restatement surface needs a pointer") makes this a
standing-rule violation. Severity MINOR not MAJOR: the binding landing
surfaces all carry the correction and PORTFOLIO l.667 does not gate the
exp-042 landing; no number is wrong.
Proposed fix (orchestrator's hand): a one-line dated pointer appended to the
l.667 update, e.g. "[λ124: 'all margins strengthen' holds only for the
above-direction enrichment legs; the exp-042 trained-BELOW leg has the
extended column as the TIGHTER bar — see the H019 dated correction rider]".

**CATCH-2 (BOOKKEEPING — boundary precision in a BINDING discipline text).**
Locator: the H019 dated correction rider l.815–816 ("the interval
**(0.47493, 0.5053]** (LL) and **(0.56747, 0.5887]** (fully-live) is
frozen-only clearance"); mirrored in the λ124 adjudication
(lambda124 report l.316–317), λ94 note 5c-erratum l.158–159, and
STATE l.4004–4005.
Evidence: the registered substantive reading is "sitting BELOW the matched
stratum rates 0.5053/0.5887" (H019 l.710–712) — strict comparison, as the
rider's own example uses ("0.49 … sits below 0.5053 (clears)"). Under
strict-below, a trained rate EXACTLY EQUAL to 0.5053 (or 0.5887) clears
NEITHER column; the written right-CLOSED interval misclassifies that single
point as frozen-only clearance. Equality is exactly representable
(0.50527… = 3,737/7,396), so the tie convention should be pinned in the
binding text.
Proposed fix: a dated one-token erratum on the H019 rider (pointers where
quoted): right-OPEN intervals (0.47493, 0.5053) / (0.56747, 0.5887) under
the strict-below registered semantics, or an explicit tie sentence ("a rate
exactly equal to a comparator clears no leg and is reported as a tie").

**CATCH-3 (BOOKKEEPING — commit-message typo; no record affected).**
Locator: git commit 90a3435 (λ127 "V2 kill-bar PASS 40/40") message: "c_geo−
n_cells gap uniformly positive (0..+116)".
Evidence: the calibration.json committed AT THAT REVISION already reads max
gap = **+106** (sec_w5_i2; verified by checking out the file at 90a3435);
every landed record layer (results layer, §7 addendum, H029, adjudication)
says +0..+106. The commit message's "116" is a digit transposition; commit
messages are immutable under append-only discipline and the records are
correct — recorded here for completeness only, no action.

**Informational (no action):**
- λ124's own cosmetic #2 (PORTFOLIO l.667 dropping the "clean-built"
  qualifier) remains as λ124 registered it (recorded, not fixed) — noted, not
  re-caught.
- The prompt's "seven" vs six enumerated adjudications (recorded above).
- λ127's ORDERING-NAMED rider (the flagged-built 1,039 population) is a
  pre-run DECLARED operationalization resolving the prereg's
  named-classes-∩-clean = ∅ tension — honest, caveated, never bar-gating;
  not scope creep. No §29/§27 gate crossed anywhere in the batch.

**Clean-sweep attestation:** every most-wanted orchestrator computation
re-verified first-hand by λ129's own code and REPRODUCES EXACTLY — the
pair-86 12-step chain (0 mismatches, my own evaluator), the
string-embedded-timing determinism mechanism, the λ126 bar counts +
sensitivity + crossover structure, the λ127 R²(T) fraction (integer-exact)
+ verify-analysis re-run (0 failures), the λ121 verify.py re-run (35/35),
and the λ124-covered extended comparator cells + anchors + partition +
BAR-COST + 165/LL + enrichment. The batch's numbers are sound; the catches
are one uncorrected restatement surface (CATCH-1) and two bookkeeping
items. Results PROVISIONAL (§28); the orchestrator adjudicates the catches
with first-hand re-verification.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (night): ACCEPT — the clean sweep stands (the second consecutive review confirming the verification chain computationally); CATCH-1 (MINOR) CONFIRMED and fixed (the propagation species' fourth occurrence — the PORTFOLIO pointer landed); CATCH-2 (BOOKKEEPING) RESOLVED with the explicit tie-semantics note; CATCH-3 noted as history-honesty only

First-hand re-verification before acceptance:

1. **CATCH-1 CONFIRMED:** PORTFOLIO l.667 carries "all lower,
   all margins strengthen" — written in the λ121-adjudication
   update BEFORE λ124's direction catch; the binding surfaces
   (H019, H028, the λ94 staged prompt) all carry correction
   riders, but PORTFOLIO was missed. Dated correction pointer
   appended (the fix). The reviewer's severity call (MINOR, not
   MAJOR — no number wrong, nothing gates on it) is correct.
   **The propagation species now has four occurrences
   (λ118, λ122, λ124, λ129) — all in restatement surfaces, all
   in prose written faster than the verification beneath it.
   The countermeasure is now standing: every batch review
   greps every restatement surface for the corrected claims.**
2. **CATCH-2 RESOLVED:** the right-closed interval notation
   presupposed the strict-below reading without saying so. The
   dated tie-clarification note landed on H019 (strict
   inequality per column; exact ties clear neither; no measured
   cell sits on a boundary). No result changes.
3. **CATCH-3 noted:** the commit-message/committed-file drift
   in the λ127 lane's history (0..+116 vs +106 at the same
   revision) is recorded as history-honesty — the records are
   correct; no action.
4. **The clean sweep corroborated:** the reviewer's own code
   reproduces the pair-86 chain, the anchor arithmetic, the
   λ126 bar counts, the λ127 recounts, and the two verifier
   re-runs exactly. Combined with λ122's computational clean
   sweep, the programme's verification chain has now survived
   two full adversarial re-derivations with zero computational
   catches — the catches concentrate entirely in prose
   propagation and notation.
5. **The prompt's "seven"-vs-six enumeration** noted (the
   reviewer is right; the review covered the full surface
   regardless).

**VERDICT: ACCEPT — all three verdicts-carrying lanes of the
night batch stand; the record is strengthened. The λ129 review
closes the night batch.**
