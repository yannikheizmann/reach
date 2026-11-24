# λ118 (unit 134) — ADVERSARIAL REVIEW of the 2026-11-21 adjudication chain

Dated: 2026-11-21 (afternoon). Reviewer: λ118 adversarial lane (spawned by
the orchestrator; second hand under CRITIC-PROTOCOL.md). Results PROVISIONAL
per GOAL.md §28; the orchestrator adjudicates all catches with first-hand
re-verification. Catches on the orchestrator's own work are explicitly the
most wanted.

STATUS: **REVIEW COMPLETE 2026-11-21 (afternoon)** — skeleton committed
under the write-first mandate BEFORE any review work (2616a44); findings
below. Results PROVISIONAL per §28 — the orchestrator adjudicates.

## The review surface (eight orchestrator adjudications + two critic passes,
all landed 2026-11-21 in a single window at unusual velocity)

1. **λ105** (audits/lambda105-census-base-rate/report.md — adjudication
   layer at the end) + the H019 base-rate layer + the H019 interpretation
   rider: the split verdict (p̂ = 0.4819, 2.07×; q̂ = 0.9873; PM-converse
   falsified, 29/3,763).
2. **λ109** (audits/lambda109-gauge-orbit-atlas/report.md — census +
   adjudication): BAR-PARTIAL; the 14-witness class; CATCH-λ78 (54/91);
   the H021 record.
3. **λ110** (audits/lambda110-importance-spectrum/report.md —
   adjudication): the MIXED verdict; the zero-stratum equivalence; the H022
   record.
4. **λ111** (audits/lambda111-resolution-ladder/report.md —
   adjudication): BAR-HEADROOM 44/45; the two-ladder garble resolution;
   the H023 record.
5. **λ112** (audits/lambda112-bytes-sc1-census/report.md —
   adjudication): the MIXED verdict; the SC1-vs-region closing datum; the
   H027 record.
6. **λ113** (audits/lambda113-witness-class-reaudit/report.md —
   adjudication): BAR-ANTICIPATED (BBM Ex 11); the H021 repositioning
   layer.
7. **λ114** (audits/lambda114-stratum-atlas/report.md — verdict +
   adjudication + the DATED ORCHESTRATOR ADDENDUM): BAR-PREDICT; the k=4
   duplicate-form datum; the H026 record.
8. **The orchestrator critic pass** (the H019 rider + the λ114 addendum;
   STATE entries): the matched-stratum correction (LL 0.5053 → 1.98×;
   fully-live 0.5887 → 1.70×; "all flat-rich are LL").
9. The PORTFOLIO dated blocks + the H021/H022/H023/H026/H027 records'
   consistency with their audits.

## The verification plan (binding, per the task remit)

For EACH surface item:
- Re-verify every LOAD-BEARING number first-hand from the frozen artifacts
  (the records JSONs, the atlas-join, the λ105 census records) — seconds-scale
  recount scripts of my own; MINUTES budget max total.
- Hunt the λ106 failure mode specifically: COHORT/STRATUM/CLAIM ATTRIBUTION
  errors — does every quoted number belong to the cohort/stratum/denominator
  the prose says it does? (The day's own lesson chain: cohort attribution →
  cohort identification → stream statefulness → stratum filtering + claim-
  definition lookup.)
- Verify the DATED-LAYER discipline: no retro-edits (git log is the
  authority: every layer must append, never rewrite — check the diff history
  of the touched records; prose-date/commit-hash skew is known and accepted,
  hashes are the ordering authority).
- Verify the orchestrator's own error-accounting: are the four
  verification-direction lessons recorded where they bind (the λ/unit
  ledger in CRITIC-PROTOCOL.md is NOT to be edited — flag if the lessons
  are missing from the reports' layers)?
- Verify the correction arithmetic of the critic pass (3,737/7,396;
  2,734/4,644; 1.98×/1.70×; all-flat-rich-are-LL) from the frozen join +
  census records.
- Check the exp-042 landing rider's internal consistency: the three
  comparators (1.00 / 0.5053–0.5887 / 0.4819) — is any comparator
  mislabeled or mis-derived?
- Classify every finding: BLOCKER / MAJOR / MINOR / BOOKKEEPING, with the
  exact locator and the proposed dated-layer fix.

## Constraints honored

- READ-ONLY on the repo EXCEPT audits/lambda118-adversarial-review-chain/.
- NO heavy compute (seconds-scale recounts only; exp-042 and the
  λ115/λ116/λ117 lanes untouchable).
- Never import probe_l92.py (stateful module-level execution).
- SINGLE-CALL rule for pinned stream builders (build_params() consumes a
  module-global LCG — call ONCE, index the result).
- If anything in the remit prompt looked garbled, record it and proceed
  (λ100/λ101 lesson). [Note: the remit's surface list says "λ109–λ114,
  λ113" in the spawning summary and enumerates items 2–7 as λ109–λ114
  inclusive of λ113 — internally consistent; the enumeration controls.]

## DATED FINDINGS LAYER 2026-11-21 (afternoon): the review executed in full — every load-bearing number re-verified first-hand from the frozen artifacts; 0 blockers / 1 major / 1 minor / 3 bookkeeping

### What was re-verified and reproduced exactly (all recounts my own code, `recount.py`, seconds-scale)

- **λ105 (frozen census records + summary):** 3,737/7,754 = 0.481945
  (CP95 [0.470767, 0.493136] consistent); 2.07× enrichment; PM-converse
  3,763/3,734/29 with the 29 counterexample net ids byte-matching the
  frozen summary (243, 833, 852, 950, 2462, … 8952); cross-axis
  5,660/5,588/72, q̂ = 0.987279; k-histogram {3: 5,625, 4: 35}; flagged
  stratum 1,039 built / 393 flat-rich / 660 complete; walls context
  (mean 2.870, max 8, 1,195 zero-wall, 1,215 no-functional-wall, 1.515
  flats per flat-rich net); all 70 flagged-stratum origin-violation nets
  correctly inside the flagged stratum.
- **The lane's completeness criterion** (base_rate_census.py l.664–672)
  is stricter than a naive one (origin-violations + oracle depth ≥ 8 +
  box-exceeds included). An apparent 825-vs-660 divergence I first hit
  was MY naive criterion's error, not the lane's — resolved in the
  lane's favor and recorded here per the honest-FAIL rule.
- **The frozen 500-id sample draw independently reproduced** from the
  seed alone (lcg_stream(20261122), verbatim logic, no module import):
  pilot ids [3082, 7813, 1844, 6439, 5246, 329, 360, 155, 8242, 6941]
  match pilot-output.txt; the full 500-id set reproduces; the frozen-500
  consistency slice recomputes to **190/394 = 0.4822** — matching the
  report's claim exactly.
- **λ114 (atlas-join):** M-classes {CLEAN 8,491, KINK 683, DUP 330,
  P2A 183, P2B 168, GLUE 145} (partition 10,000); build-fails 140 (P2A
  80 / GLUE 56 / KINK 4, 140/140 flagged); k=4 flats all-DUP 35;
  T-structure 125 types / top-16 = 88.75%; census↔join zero mismatches.
- **The orchestrator critic-pass arithmetic, first-hand from the frozen
  join + census records:** LL∧clean∧complete 3,737/7,396 = 0.5053
  (cohort contrast 1.98×); fully-live LL 2,734/4,644 = 0.5887 (1.70×);
  **all flat-rich clean-complete nets are LL — 0 exceptions** (the
  structural-zero claim holds).
- **The exp-042 landing rider's three comparators:** H019 rider
  (l.706–714) and STATE (l.3712–3714) agree exactly — 1.00 cohort
  floor / 0.5053–0.5887 matched LL stratum / 0.4819 all-degeneracies
  universe — each correctly labeled and correctly derived; no
  mislabeling; the binding rider protects the landing.
- **λ109:** 91 pairs; 54 fk-differs; verdicts {CONNECTED-ALL-TIERS 31,
  SCOPE-ARTIFACT 39, UNCONNECTED-DEGENERATE 7, WITNESS 14}; 9 strict
  witnesses; pair 74 = frozen-sub 380/532; 27/37 same-fk twins; 38/39
  scope artifacts connected only @Atlas-2; pair 9 the unique @4-not-@C.
- **λ110:** 4/112 zeros all parameter-certified; U_eff {4:24, 3:4};
  U_eff16 {4:22, 3:6}; C₂ [0.590, 0.847] median 2/3; rand11 77/108 with
  one zero; d₁/R median 1.0000 range [0.72, 1.23]; both way-bars fail →
  MIXED is the correct mechanical reading.
- **λ111:** 44/45 r≤64 with the r-histogram matching; 5 non-monotone
  pairs on exactly the claimed nets; xor4-a1-s0 r = 128; v0 PASS; 385
  integrity checks 0 fails.
- **λ112:** bytes_SC1 85/141/180; bytes_region 304/656/904; bytes_mom
  25/28/33; per-net SC1/region ratios 0.175–0.306 median 0.211; lean 0 /
  fat 0; MIXED correct.
- **λ113's BBM Example 11 locator verified at the primary source**
  (arXiv:2112.12982v2 HTML fetched THIS session): §4.3.2 Example 11 —
  architecture K = 3, one neuron per layer; parameterization M²=1,
  b²_a=a; M¹=1, b¹_a=−1−a; M⁰=1, b⁰_a=0 for a > 0; f = σ(x−1) on ALL
  of ℝ (their Eq. (12)); (M,b_a) ≁ (M,b_a′) for a ≠ a′; their gloss
  verbatim as recorded ("we do not 'observe' the non differentiability
  induced by the first hidden neuron"). The BAR-ANTICIPATED verdict and
  the H021 repositioning rest on a correctly-quoted source.
- **The four verification-direction lessons recorded where they bind:**
  λ106 cohort attribution (STATE ledger l.3503–3504 + the H019 re-anchor
  layer); λ110 cohort identification (report l.485–495); λ109 stream
  statefulness (report l.696–708, the SINGLE-CALL rule); λ114 stratum
  filter + claim-definition lookup (report l.571–582, the full chain
  restated). CRITIC-PROTOCOL.md left untouched per the remit.
- **Dated-layer discipline (git log/numstat on every touched record):**
  H019, H021–H023, H026, H027, PORTFOLIO, STATE, and all seven lane
  reports — every layer appends; the only deletions in the window are
  PENDING-placeholder removals inside the lanes' own skeletons; H019's
  history is clean; commit hashes used as the ordering authority
  throughout (the known prose-date skew).

### CATCH-1 (MAJOR): the declared-WRONG "largely a composition effect" reading survives without correction layers in the H026 record and the PORTFOLIO wave-4 block

- **Locators:** `hypotheses/H026-degeneracy-stratum-atlas.md` l.37–39
  ("**The λ105 2.07× cohort enrichment is largely a COMPOSITION
  effect** — a sharpening of H019's discriminative leg") and
  `hypotheses/PORTFOLIO.md` l.557–559 (wave-4 second-block status:
  "the λ105 2.07× enrichment largely a composition effect, sharpening
  H019's discriminative leg").
- **Evidence:** the orchestrator's own critic pass (commit 1c5892e;
  H019 rider l.696–705; STATE l.3698–3707) declares exactly this
  reading WRONG — "OVERSTATES": the matched-stratum contrast is 1.98×
  (1.70× fully-live), so the discriminative leg SURVIVES nearly intact;
  the composition decomposition explains the base rate's INTERNAL
  structure, not the cohort contrast. The correction layers reached H019
  (the rider) and the λ114 report (the addendum) but NOT the H026
  record (opened at the λ114 adjudication, 584cf8a, four minutes before
  the critic pass) and NOT the PORTFOLIO wave-4 block. Both now carry a
  declared-wrong interpretive claim with no dated correction appended.
  H026 is §29-gated (λ116 BAR-NOVEL) and citable at FINDING-eligible
  scope; a reader of H026 alone would conclude the discriminative leg
  was mostly dissolved — the opposite of the corrected finding — and
  this touches the load-bearing exp-042 comparators. (The landing itself
  is protected: the binding rider in H019 is correct.) STATE l.3688
  carries the same phrasing inside the λ114 adjudication entry, but the
  critic-pass entry in the same file corrects it — dated layers, no
  action needed there.
- **Proposed fix (append-only, no retro-edit):** dated correction
  riders — (a) on H026: one line on the P3 bullet pointing at the H019
  interpretation rider (composition explains internal structure; the
  cohort contrast moves 2.07× → 1.98×/1.70×, the discriminative leg
  survives); (b) on PORTFOLIO: a dated wave-4 correction line with the
  same content.

### CATCH-2 (MINOR): λ112's "≈ 4.7x leaner" conflates per-token leanness with total-encoding leanness — the correct total ratio is 3.34× (3.50× on medians), and the report's own parenthetical already implies it

- **Locator:** `audits/lambda112-bytes-sc1-census/report.md` l.360–363
  ("The pinned FING encoding is therefore ≈ 4.7x leaner than a
  uniform-16 encoding of the same form (median 141 vs A-UNI16 median
  494)").
- **Evidence (frozen results-l112.json, 28 nets):** bytes_SC1 sum
  3,869 / median 141; bytes_SC1_A16 sum 12,936 / median 494. Total-
  encoding leanness = 12,936/3,869 = **3.34×** (per-net mean ratio
  3.34×; median ratio 494/141 = **3.50×**). The quoted 4.7 = 16/3.4 is
  the per-TOKEN leanness (uniform 16 bytes per token vs the measured
  mean 3.4 bytes per FING token) — it does not transfer to the total
  because the structural bytes (1,232 of 3,869, ≈ 32%) are
  convention-invariant. The report's own parenthetical "(median 141 vs
  A-UNI16 median 494)" implies 3.50×, contradicting the "4.7x" in the
  same sentence.
- **Verdict impact:** none — the MIXED verdict and both
  convention-stability claims (SC1 < region on 28/28 under A-UNI16;
  SC1 ≫ mom) are unaffected; the error is in the decomposition prose.
- **Proposed fix:** dated correction layer in the λ112 report: total
  leanness ≈ 3.3–3.5×; per-token leanness 16/3.4 ≈ 4.7×; structural
  bytes ≈ 32% are the reason the two differ.

### BOOKKEEPING-1: remit enumeration garble (recorded, proceeded per λ100/λ101)

The remit's spawning summary says "λ109–λ114, λ113" — internally
consistent (λ113 inside the range and re-listed); the enumeration
controls; already recorded in §Constraints honored. No action.

### BOOKKEEPING-2: the λ105 "10×" prompt garble — already correctly handled by the lane

The λ105 report itself records the spawning prompt's "10×" parenthetical
as garble and reads 1/0.4819 ≈ 2.07× (report l.529–531). Verified
correct; no action.

### BOOKKEEPING-3: this lane's recount.py was swept into the orchestrator's λ116 commit

Commit 3aca681 ("λ116 adjudicated ACCEPT …") includes
`audits/lambda118-adversarial-review-chain/recount.py` (258 lines) —
this lane's in-progress recount script, staged while the orchestrator
committed its own λ116 work (its message describes only λ116). The file
was this lane's property and was destined to be committed here anyway;
content is intact and correct. Append-only (a pure add), so no
dated-layer violation; recorded for lane-boundary hygiene. No fix
needed (hashes are the ordering authority).

---

## CATCH REGISTER (final — 0 BLOCKER / 1 MAJOR / 1 MINOR / 3 BOOKKEEPING)

| # | Severity | Locator | Catch (evidence) | Proposed fix |
|---|----------|---------|-------------------|--------------|
| 1 | **MAJOR** | H026 l.37–39; PORTFOLIO l.557–559 | Stale "largely a composition effect" — declared WRONG by the orchestrator's own critic pass (1c5892e: matched-stratum contrast 1.98×/1.70×, discriminative leg survives) — survives in the just-opened H026 record and the PORTFOLIO wave-4 block with no correction layer; H026 is now §29-gated FINDING-eligible | Append dated correction riders to H026 (P3 bullet) and PORTFOLIO (wave-4 line), pointing at the H019 interpretation rider; no retro-edits |
| 2 | MINOR | λ112 report l.360–363 | "≈ 4.7x leaner" is per-token leanness (16/3.4); total-encoding leanness is 3.34× (totals 12,936/3,869) / 3.50× (medians 494/141) — the report's own parenthetical contradicts its headline number; verdict unaffected | Append a dated correction layer to the λ112 report (3.3–3.5× total; 4.7× per-token; structural bytes ≈ 32%) |
| 3 | BOOKKEEPING | remit prompt | Enumeration "λ109–λ114, λ113" — internally consistent; enumeration controls | Recorded; none |
| 4 | BOOKKEEPING | λ105 report l.529–531 | The spawning prompt's "10×" garble — already recorded and corrected by the lane itself (2.07×) | None |
| 5 | BOOKKEEPING | commit 3aca681 | This lane's in-progress recount.py (258 lines) was swept into the orchestrator's λ116 commit under a foreign message — pure add, no dated-layer violation; lane-boundary hygiene note | None (file was destined for commit here; hashes order) |

Everything else re-verified clean: every load-bearing number in the
λ105/λ109–λ114 chain, the critic-pass arithmetic, the exp-042
three-comparator rider, the λ113 BBM Ex 11 primary-source locator, the
four-lesson chain, and the dated-layer discipline (git-verified
append-only) all reproduce exactly from the frozen artifacts. The
untracked `run_pointloc.py` under `audits/lambda115-point-location/` is
λ115-lane property (in flight) and was left untouched.

**PROVISIONAL (§28) — the orchestrator adjudicates.**

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (afternoon): ACCEPT — 0 blockers; the MAJOR catch is CONFIRMED and fixed (a propagation failure by the ORCHESTRATOR); the MINOR catch confirmed with corrected arithmetic; all fixes landed as dated layers

First-hand re-verification performed before acceptance:

1. **Catch 1 (MAJOR) CONFIRMED — and it is a catch on the
   orchestrator's own work:** the H026 record (l.37–39) and the
   PORTFOLIO dated block (l.558) both carry "the λ105 2.07×
   cohort enrichment is largely a COMPOSITION effect" WITHOUT
   the correction. The orchestrator wrote both BEFORE the
   critic pass (1c5892e) and, when landing the correction,
   appended riders to the H019 record and the λ114 report but
   FAILED TO PROPAGATE to the two downstream copies. Since H026
   is §29-gated and FINDING-eligible, the uncorrected phrasing
   read alone INVERTS the corrected finding (the discriminative
   leg survives at 1.98×/1.70×). Exactly the failure mode the
   adversarial review exists for. Dated correction riders
   appended to both (below).
2. **Catch 2 (MINOR) CONFIRMED with the exact arithmetic
   (orchestrator's own recount):** the λ112 report's "≈ 4.7×
   leaner" headline is the PER-TOKEN ratio (16 bytes/token vs
   FING median 3.4 bytes/token = 4.7×), while its own
   parenthetical (median 141 vs A-UNI16 median 494) exhibits
   the TOTAL-encoding leanness — 3.50× at the medians, 3.34×
   at the cohort totals (12,936/3,869, the orchestrator's
   recount of the frozen results JSON). The sentence conflates
   the two quantities; the honest statement records both.
   Dated correction note appended to the λ112 report. The
   verdict is unaffected (the claim's role is
   convention-sensitivity reporting, not a bar).
3. **Bookkeeping items verified:** the remit garble and the
   λ105 "10×" garble were both correctly recorded-and-proceeded;
   the recount.py sweep into commit 3aca681 is a pure add with
   no content violation — **the hygiene lesson is adopted
   (binding): the orchestrator uses TARGETED git add, never
   `git add -A`, while worker lanes are in flight.**
4. **The reviewer's own verification claims spot-checked:**
   the 500-sample draw reproduction (190/394 = 0.4822) matches
   the λ105 record; the exp-042 rider's three-comparator
   consistency between H019 and STATE confirmed (the
   orchestrator wrote both); the four verification-direction
   lesson locators confirmed; the BBM Ex-11 re-verification
   matches the orchestrator's own earlier primary-source check.
   The reviewer's honest-FAIL note (its one apparent divergence
   was its own error) is the right call.

**VERDICT: ACCEPT. The review's value demonstrated again (the
λ106 precedent): the chain's numbers are clean; the catches are
in PROPAGATION and PRESENTATION — the exact places velocity
hides errors. All fixes landed as dated layers (never
retro-edits); the H026 and PORTFOLIO riders restore the
corrected finding wherever it is restated.**
