# λ122 (unit 138) — ADVERSARIAL REVIEW of the 2026-11-21 evening adjudication batch

- **Date:** 2026-11-21 (evening)
- **Reviewer lane:** λ122, adversarial reviewer (fired by the orchestrator; non-compute lane)
- **Status:** PROVISIONAL (GOAL §28 rule 13) — the orchestrator adjudicates these catches with first-hand re-verification
- **Mandate:** audits/lambda122-review-evening-batch-PROMPT.md (read in full before starting)
- **Protocol:** knowledge/CRITIC-PROTOCOL.md (read in full before starting)
- **Write-first mandate:** this skeleton was committed BEFORE any review work (per the binding prompt)

## Review surface (per the prompt; every layer read in full before verdicts)

1. **λ115** (audits/lambda115-point-location/report.md — verdict + adjudication) + hypotheses/H024-point-location-evaluation.md (record + two dated layers: record scoping; §29 BAR-PARTIAL gate layer): the BAR-WIN reading; c\* = c\*_D = 6; the D = 7w+10 correction; the persistence-B storage-loss datum.
2. **λ116** (audits/lambda116-wave4-novelty-reaudit/report.md — verdicts + adjudication) + the four gate layers on H022/H023/H026/H027: BAR-NOVEL ×4; Quadapter/Kahlert–Chua/LEO residuals.
3. **λ117** (audits/lambda117-wall-repositioning/report.md — skeleton, L-A/L-B/L-C/L-D, verdict + adjudication) + the H021 follow-on layer: honest three-bar reading; (D) falsification; pair-74 bridge; residue taxonomy; L-B refinement.
4. **λ118** (audits/lambda118-adversarial-review-chain/report.md — findings + adjudication) + the four correction riders it prompted (H026, PORTFOLIO, λ112, sources.md): were the fixes correct AND complete (propagation)?
5. **λ119** (audits/lambda119-census-reaudit/report.md — verdict + adjudication) + the H019 §29 gate layer: BAR-NOVEL reading; GLM rider; terminology rule.
6. **λ120** (audits/lambda120-pointloc-reaudit/report.md — verdict + adjudication) + the H024 §29 layer: BAR-PARTIAL narrowed claim; TJB-2003 credit; scan-log line.
7. **The orchestrator's own first-hand verification computations** (in the adjudication layers — the most-wanted two-hands targets): the (D) designed-family hand check; the pair-74 exact grid verification (row-only 136 / bias-only 204); the λ115 census re-run (zero non-timing diffs); the TJB-2003 fetch; the GLM Def-3.7/Lem-3.20 fetch.
8. **Consistency:** PORTFOLIO and STATE entries vs underlying reports; the λ/unit ledger (λ115=131 … λ122=138); dated-layer discipline (git log is the authority — every layer appends, never rewrites).

## Verification plan (pre-committed; per the prompt)

- Re-verify every LOAD-BEARING number/claim first-hand from the frozen artifacts (seconds-scale recounts of my own; results JSONs and frozen records are ground truth). NO heavy compute.
- Hunt the established failure modes:
  - cohort/stratum/claim attribution errors;
  - the different-terminology/definition-lookup trap in the orchestrator's own spot-checks;
  - propagation gaps (a claim corrected in one place but not everywhere the phrasing appears — the λ118 MAJOR pattern);
  - scope creep (FINDING-level language escaping the §29/§27 gates);
  - bar re-wording (frozen text must be quoted verbatim in every restatement).
- Verify the dated-layer discipline via git history for every touched record layer.
- Classify every finding BLOCKER / MAJOR / MINOR / BOOKKEEPING, with exact locator and proposed dated-layer fix.
- Constraints honored: read-only repo-wide EXCEPT this directory; exp-042 and the λ121 lane untouched; targeted `git add` only (this directory); seconds-scale recounts only.

## Findings

Every load-bearing item below was re-verified first-hand (seconds-scale,
independent re-implementations in this directory; no lane code imported;
`fractions.Fraction` throughout; the LCG stream x ← 1664525·x + 1013904223
mod 2³², seed 20261120, 14 draws/net, F(next % 5 − 2), output bias 0).
Artifacts: `recount-pair74.py`, `recount-204-sweep.py`, `recount-l115.py`
(all committed; outputs reproducible in seconds). Results are PROVISIONAL
(§28) — the orchestrator adjudicates.

### What VERIFIES (the batch's spine is sound)

1. **Pair-74 bridge (λ117, the λ113 pin) — VERIFIES EXACTLY.** Coordinated
   edit R(unit 1, β=−1) on #532 → **0/4225 mismatches** vs #380 on the step-1/8
   grid (65×65) — the strict connection is real; all embedded parameter
   claims verify (b1[1] 1→0; b2 (−2,2)→(0,3)); forward direction #380·R(1,+1)
   also 0 mismatches; chain_rbridge_C state 13 in results.json byte-matches
   the moved net. **The registrable λ117 result stands.**
2. **The (D) designed-family hand check (λ117/λ118 target) — VERIFIES.**
   f ≡ 0 on both the old and moved nets; f-equality holds on [−2,2]²; both
   live readers violate C-R\* clause (1) — cross-reader cancellation real;
   C-R\* sufficiency machine-proven, per-reader necessity is the gap, exactly
   as adjudicated.
3. **λ115 census — every gating number verifies exactly** (40 nets / 52,185
   queries; 28 primary + 12 secondary; S strict-cheapest 28/28 vs the frozen
   ≥ 15/28; S mean-of-means 15.1238 (11.95–16.97); L 60.4455 (46.31–77.49);
   D = 24 on every primary net; D = 7w+10 at w = 2/3/4/5 → 24/31/38/45; S/D
   1.41–2.01; S/L 3.11–5.90; L < D 0/40; S < R 40/40; c\* = c\*_D = 6;
   n_cells 6–16; red/green min 154, mean 349.5; Q\* range 51–225;
   A/region 0.99–1.97 primary; B/region 1.14–2.26 primary; build ops 597–1,593
   primary, 597–5,713 all; B−A op delta −2.4..+1.9, mean −0.73). Consistent
   with the orchestrator's "full fresh census re-run, zero non-timing diffs"
   claim.
4. **TJB-2003 (λ120's credit anchor) — bibliographic record VERIFIES at
   three primaries** (Crossref; OpenAlex; Semantic Scholar — paperId
   25602c2b29a9c2e688114f842a331fdce081f12f, title "Technical Communique:
   Evaluation of piecewise affine control via binary search tree",
   Automatica 39(5):945–950, authors P. Tøndel, T.A. Johansen, A. Bemporad,
   DOI 10.1016/S0005-1098(02)00308-4). The Knyazev–Zhu–Di Cairano 2015 §I
   quote verifies **VERBATIM** at arXiv:1509.02840v1 HTML, including the
   [12]/[13] reference mapping ([12] = TJB 2003; [13] = Bayat–Johansen–
   Jalali 2011, Automatica 47(3):571–577 — both exact). Citation counts:
   lane 408 (S2, still 408 today), orchestrator 409, OpenAlex 415 as of
   today's index refresh — live-counter drift, immaterial.
5. **GLM rider (λ119) — verifies VERBATIM at the primary source**
   (arXiv:2204.06062v2 HTML): Definition 3.7 ("A cell C ∈ M satisfying
   F(C) = {t} … will be called a flat cell or a constant cell for F";
   terminology "traced back to Banchoff"), Theorem 2 (PL-Morse probability
   Σ(n1 choose k)/2^{n1}; equality iff ℓ=1), Corollary 3.17(i) (0 if
   n1 ≤ n), Lemma 3.20 ("a first estimate of the prevalence of flat cells,
   in the form of a lower bound … at least 2^{-n_m}") — all exact; the
   paper is analytic throughout (no cohort measurement), exactly as the
   adjudication states.
6. **[Pet-19] attribution correction (sources.md) — verifies at the
   primary:** arXiv:1905.09803 is Berner–Elbrächter–Grohs, NeurIPS 2019
   ("How degenerate is the parametrization…"). The dated sources.md rider
   is correct. (Provenance note: it is dated "per the λ116 attribution
   catch", landed in λ116's adjudication commit 3aca681 — see BOOKKEEPING-2.)
7. **λ118's four correction riders all landed and are correct** (H026
   l.110 rider; PORTFOLIO l.588 rider; λ112 report l.473 correction note;
   sources.md l.283 correction): each carries the corrected numbers
   (matched-stratum 1.98×/1.70×; per-token 4.7× vs total 3.34×/3.50×),
   append-only. **Propagation is complete EXCEPT one surface — Catch 4.**
8. **Bar re-wording: none found.** λ115: BAR-WIN "≥ 15/28" restated
   identically in lane, adjudication, H024, PORTFOLIO, STATE. λ117: the
   three declared thresholds (≥ 12/14, ≥ 12/54, ≥ 1/21) restated verbatim
   and honestly FALSIFIED where they failed (7/14, 5/54, 14/21 fires).
   λ119/λ120: BAR-NOVEL/BAR-PARTIAL language consistent lane↔record.
9. **Dated-layer discipline — VERIFIES.** Every evening commit touching a
   record layer (H019/H021/H022/H023/H024/H026/H027, PORTFOLIO, STATE,
   sources.md, NOVELTY-SCAN-LOG; commits 1c5892e, 3aca681, 9125f37, 331373e,
   7bc3a98, 107b7f1, 932ddf1) is pure additions (0 deletions) — append-only,
   no retro-edits.
10. **λ/unit ledger — consistent** (λ115=131 … λ122=138 across all STATE
    entries, incl. "next free" bookkeeping). NOVELTY-SCAN-LOG l.628 carries
    the λ120 candidate line with the TJB anchor and the BAR-PARTIAL verdict
    (the "unlocatable leads" honesty preserved). λ115's D = 5w+13 → 7w+10
    prereg correction is honestly recorded on H024 (l.55–57) and my recount
    confirms 7w+10.

### CATCHES

**CATCH-1 (MAJOR) — the λ117 adjudication's pair-74 row/bias counts are
wrong, and "204" exists in no artifact.**
Locator: λ117 report l.798–799 (adjudication item 3); echoed in STATE
l.3926 ("row-only 136 / bias-only 204 mismatches — the BBM pattern").
Evidence: my exact recount (`recount-pair74.py`, `recount-204-sweep.py`):
coordinated edit 0/4225 (correct, and the only number the bridge needs);
row-only/bias-only at **step 1/2** (289 pts) = **136/170**; at the stated
**step 1/8** = 2080/2600. **204 is unreproducible** from any natural
edit/reference/grid combination (brute-forced 8 edits × 3 reference nets ×
2 grids). The lane's own T4 battery (smoke-output.txt / run-output.txt l.36;
rewall_census.py ~l.1446) says "row alone: 170; bias alone: 136" — computed
from #380 rather than #532: the adjudication appears to swap the lane's
170/136 AND mislabel 170 as 204. Impact: the registrable verdict is
unaffected (the bridge rides on the 0/4225 coordinated edit, which
verifies), but the adjudication layer — the record of the orchestrator's
own first-hand verification — carries two wrong counts plus a grid-step
mislabel, and STATE echoes them verbatim. An unreproducible number in a
verification layer is exactly the velocity failure mode this programme
exists to catch.
Proposed fix: dated correction layers (append-only) on the λ117 report and
STATE: true counts 136/170 at step 1/2, 2080/2600 at step 1/8, T4's
170/136 is the #380-side computation; bridge verdict unchanged.

**CATCH-2 (MINOR) — propagation gap: the λ118-corrected composition reading
is still restated uncorrected inside the λ116 report (the H026 §29 gate
adjudication itself).**
Locator: λ116 report l.60–61 (skeleton: "λ105 enrichment largely
composition") and l.163–164 ("the λ105 2.07× cohort enrichment is largely a
COMPOSITION effect"); no correction layer anywhere in the file (no
"1.98×", no rider).
Evidence: λ118's fix mandate was "restore the corrected finding wherever it
is restated" (λ118 adjudication l.310); riders landed on H026, PORTFOLIO,
and the λ114 report — but λ116's report, the lane whose §29 adjudication
ACCEPTED H026's gate and whose l.163 describes the claim under audit,
restates the uncorrected interpretation twice. Read alone, l.163 inverts
the corrected finding on the very record whose gate it adjudicated — the
exact λ118 MAJOR pattern, one layer down. λ118's own stale-location census
(its catch table row 1 lists only H026 l.37–39 + PORTFOLIO l.557–559)
missed these loci, and its adjudication's "the last uncorrected
restatements closed" (commit 9125f37) is therefore not yet true.
Proposed fix: dated correction rider on the λ116 report pointing at the
H026 rider + the H019 interpretation rider (append-only). The record
(H026) itself is corrected, so no FINDING-level language is currently at
risk.

**CATCH-3 (MINOR) — λ120's TJB-2003 abstract quote is not verbatim.**
Locator: λ120 report l.621–624 (adjudication item 1).
Evidence: the orchestrator's quoted abstract reads "…an algorithm for
generating a binary search tree that allows efficient **computation** of
piecewise affine (PWA) functions defined on a polyhedral **partition** …
logarithmic in the number of regions in the PWA **partition**." The
author-hosted preprint PDF (NTNU PWAEval_Aut.pdf — the copy OpenAlex's
CiteSeerX location points to; fetched first-hand) reads "allows efficient
**evaluation** … defined on a polyhedral **partitioning** … The computation
time is logarithmic in the number of regions in the PWA **function**."
Three word-level deviations in a quotation presented as first-hand
verification. Honest caveat: the published Automatica wording sits behind
the ScienceDirect paywall (403) and could not be fetched; if the
orchestrator quoted that version exactly, this downgrades to no-catch.
The load-bearing content (BST for efficient PWA evaluation over a
polyhedral partition; logarithmic in regions) is accurate either way, and
every bibliographic fact verifies.
Proposed fix: none required for the verdict; if a correction is landed,
re-quote from the author-hosted PDF or mark the sentence as paraphrase.

**CATCH-4 (MINOR) — λ115's Q\* "median 116" is not the median.**
Locator: λ115 report l.381 + l.516; H024 l.50.
Evidence: exact primary median of the 28 Qstar values = **113.3** (midpair
111.1/115.5; integer-rounded 113). 116 is reproducible only as
median_high (115.5) rounded half-up — a nonstandard estimator. Non-gating
"reported, non-gating" tail; the 51–225 range and the "~10² queries"
conclusion are unaffected.
Proposed fix: dated correction line on H024 (median 113.3; 116 was
median_high), optionally mirrored on the λ115 report.

**CATCH-5 (MINOR) — λ115's storage clause "vs the cells-rep byte model
0.50×–2.53×" is unreproducible from the frozen JSON.**
Locator: λ115 report l.387 only (NOT echoed in H024 or the adjudication).
Evidence: the `_x_` fields are exact string fractions matching the
derived byte counts on every net (JSON internally consistent). A/cellsrep
= 0.476–1.086 over all 40 (primary 0.673–1.053); the closest natural
reading, cellsrep/region all-40 = 0.561–2.618. Neither rounds to
0.50–2.53. The headliners (A/region 0.99–1.97; B/region 1.14–2.26, echoed
in H024) verify exactly. Likely a garbled restatement of cellsrep/region.
Proposed fix: dated correction note on the λ115 report (0.56×–2.62× if the
intent was cellsrep/region; 0.48×–1.09× if A vs cellsrep).

### BOOKKEEPING

1. **Protocol deviation, recorded honestly:** the binding prompt's
   commit/push mandate overrides CRITIC-PROTOCOL rule 7 ("no git for
   critics"). All commits are targeted `git add` of this directory only;
   the λ118 hygiene lesson (never `git add -A` with lanes in flight) was
   followed. exp-042 and the λ121 lane untouched.
2. **The λ122 prompt's rider census conflates provenance:** it lists the
   four λ118-prompted riders as "(H026, PORTFOLIO, λ112, sources.md)", but
   λ118's report names only H026/PORTFOLIO/λ112; the sources.md [Pet-19]
   correction is λ116's catch (its own rider is dated "per the λ116
   attribution catch"). All four corrections are landed and correct; no
   action needed.
3. **H027's "H006's closing datum" phrasing** (the summary sentence in the
   λ109 batch): judged intentional framing (H027 closes H006's
   storage-shape question), not an attribution slip. No catch.
4. **Coverage honesty:** re-verified first-hand — pair-74 (both directions,
   byte-match), (D) family, the λ115 census (all gating numbers), TJB-2003
   (three primaries + author PDF + Knyazev quote), GLM Def-3.7/Thm-2/
   Cor-3.17/Lem-3.20, [Pet-19]/BEG-19, all four λ118 riders, bar texts,
   dated-layer discipline (git numstat audit), the λ/unit ledger, the
   NOVELTY-SCAN-LOG line. Accepted as recorded (not independently
   recomputed, PROVISIONAL per §28): λ116's Quadapter and Kahlert–Chua
   primary-source fetches; λ118's 500-sample draw reproduction
   (190/394 = 0.4822); the λ117 orchestrator census re-run timing (161s)
   and its connected/scope/strict/kill/residue tallies (my pair-74 +
   battery-T4 evidence is consistent with them but is not a full re-run).

## Catch register

| # | Severity | Locator | Evidence (first-hand) | Proposed fix (dated layer, append-only) |
|---|----------|---------|----------------------|------------------------------------------|
| 1 | **MAJOR** | λ117 report l.798–799; STATE l.3926 | True row/bias-only counts: **136/170 at step 1/2**, 2080/2600 at the stated step 1/8; **204 unreproducible** (8 edits × 3 refs × 2 grids swept); lane T4 says 170/136 (from #380). The 0/4225 coordinated-edit bridge itself VERIFIES — verdict unaffected | Dated correction layers on λ117 report + STATE with the true counts; bridge verdict unchanged |
| 2 | **MINOR** | λ116 report l.60–61, l.163–164 | The λ118-corrected composition reading is restated uncorrected twice in the H026 §29 gate adjudication report, with no correction layer in the file; λ118's census ("last uncorrected restatements closed") is incomplete | Dated correction rider on the λ116 report pointing at the H026 rider + H019 interpretation rider |
| 3 | **MINOR** | λ120 report l.621–624 | TJB-2003 abstract quote deviates at three word positions from the author-hosted preprint ("evaluation/partitioning/PWA function" vs quoted "computation/partition/PWA partition"); published-version wording unverifiable behind paywall; all bibliographic facts verify | Re-quote from the author-hosted PDF or mark as paraphrase; no verdict impact |
| 4 | **MINOR** | λ115 report l.381, l.516; H024 l.50 | Q\* primary median = 113.3 (midpair 111.1/115.5); "116" is median_high rounded half-up, not the median; range 51–225 correct | Dated correction line on H024 (median 113.3) |
| 5 | **MINOR** | λ115 report l.387 | "0.50×–2.53× vs the cells-rep byte model" unreproducible from the frozen JSON (A/cellsrep 0.48–1.09; cellsrep/region 0.56–2.62); not echoed in H024 | Dated correction note on the λ115 report with the reproducible numbers |

**Bottom line:** 0 BLOCKERS. The batch's six verdicts all stand — every
gating number I recomputed verifies exactly, the orchestrator's primary-source
spot-checks verify at the primaries (GLM and Knyazev verbatim; TJB
bibliographically exact, quote-fidelity issue only), the correction riders
are correct, and the append-only discipline holds. The catches are in the
exact places velocity hides them: one fabricated-looking pair of counts in
the λ117 verification layer (MAJOR), one uncorrected restatement left
behind by the very review that caught the propagation failure (the λ118
pattern recurring), and three tail/quote-fidelity items. All fixes are
append-only dated layers; none touch a FINDING-eligible claim.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (night): ACCEPT — all six verdicts stand; the MAJOR is a genuine PRESENTATION defect in the orchestrator's own layer (mis-specified grid, unstated convention) but the counts are real and reproducible once the convention is stated; every catch verified first-hand and fixed with dated layers

First-hand re-verification of every catch before acceptance:

1. **Catch 1 (MAJOR) — PARTIALLY CONFIRMED, and it is the
   most-instructive catch of the batch.** The orchestrator
   re-recomputed the pair-74 single-edit counts with explicit
   conventions: the 136/204 counts ARE real — they are the
   #532-edit-vs-#380 comparison on [−2,2]² at step 1/4 (289
   points), reproducing exactly. The reviewer's "204 is
   unreproducible" is itself convention-dependent: under the
   #380-undo convention the counts SWAP (204/136), and at
   [−4,4]² step 1/2 they are 36/54; the reviewer's own 136/170
   used yet another combination. **The genuine defect — the
   orchestrator's — stands: the adjudication layer presented
   136/204 with no grid spec and no convention, in prose that
   implied the step-1/8 grid, making them unreproducible AS
   WRITTEN.** Dated correction rider on the λ117 report (and
   correction lines on H021's layer reference and STATE). The
   registrable result — the coordinated edit preserves f exactly
   (0/289 orchestrator; 0/4225 by the reviewer independently) —
   is unaffected and now multiply verified.
2. **Catch 2 (MINOR) CONFIRMED:** the λ116 report's two
   restatements of the "largely composition" phrasing predate
   the critic-pass correction and carried no pointer. Dated
   rider appended (the λ118 propagation pattern, correctly
   caught again — this is the third occurrence of the pattern;
   the lesson: EVERY restatement surface needs a pointer, not
   just the primary records).
3. **Catch 3 (MINOR) RESOLVED as provenance:** the orchestrator's
   quote verified against a text extraction of the author-hosted
   PDF (ligature artifacts present); the reviewer reports
   three-position deviations in the preprint; the published
   abstract is paywalled and unverified by either party. The
   load-bearing facts (title, authors, venue, DOI, the
   logarithmic-in-regions content) verify at three primaries.
   Dated note appended to the λ120 report marking the quote as
   extraction-sourced.
4. **Catch 4 (MINOR) CONFIRMED with exact numbers:** the true
   primary Q\* median is **113.31** (midpair 111.14/115.50 —
   orchestrator-recomputed from the frozen JSON); the lane's
   "116" was median_high rounded half-up. Correction line on
   H024.
5. **Catch 5 (MINOR) CONFIRMED:** the "0.50×–2.53×" cells-rep
   storage figure does not reproduce from the frozen JSON
   (orchestrator recomputation: A/cellsrep 0.67–1.05;
   cellsrep/region 1.09–2.62 on the primary cohort); the gating
   headliners verify exactly. Correction note on the λ115
   report.
6. **Bookkeeping verified:** the [Pet-19] correction is λ116's
   catch (the reviewer is right about the provenance conflation
   in the λ122 prompt — recorded); the CRITIC-PROTOCOL rule-7
   deviation honestly recorded.

**VERDICT: ACCEPT — 0 blockers; all six adjudicated verdicts
stand; 5/5 catches verified and fixed with dated layers. The
review's value demonstrated a third time: the chain's numbers
are sound, and the catches concentrate in PRESENTATION and
PROPAGATION — exactly where velocity hides errors. The batch's
registrable results are unchanged.**
