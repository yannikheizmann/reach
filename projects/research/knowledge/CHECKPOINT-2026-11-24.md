# CHECKPOINT 2026-11-24 — ordered full-state review (user-ordered; for next-step decisions)

Purpose: a complete, verified, ordered snapshot of the whole
programme state, produced on the user's explicit request, for
detailed review. Method: every load-bearing claim below was
re-verified first-hand this session (files, commits, git state,
fresh instrument runs) and is tagged:

- **[MEASURED]** — recorded instrument output; file + commit cited.
- **[PROVEN-PROSE]** — hand proof in prose/design docs; exact but
  NOT machine-checked (machine-checked ⇒ appears under §4 Lean).
- **[REGISTERED]** — frozen prediction; NOT yet measured (the
  preregistration discipline: bars before instrument).
- **[GATED]** — awaits an explicit user decision.

Supersedes-in-part knowledge/STRATEGIC-REVIEW-2026-11-23.md
(whose proven/open/parked/user-gated structure remains valid;
this checkpoint re-verifies and extends it).

## §1 Governance and grounding

- **GOAL.md**: md5 `b6db494a5e7a82d7fe527d53c8ce7286` (re-verified
  this session), 929 lines; 61st full read this window (rule 26 ✓).
- **Rule 23 audit (honest erratum)**: commits `4c704a5` and
  `7af8254` carry 4-sentence messages, exceeding the binding ≤3
  [MEASURED: git log]. All other recent commits comply
  (`6638730`, `4c2bd84`, `cca0efd`, `f0862fe`, `d9ef5e5`,
  `ee97d2f`, `3583eed`: ≤3). Documented here; not history-rewritten
  (erasure is user-gated, GOAL.md 5(b)); every commit from
  `74e864f` on complies.
- **Rule 27 (consolidation)**: NOTE-1..16 all exist
  [MEASURED: knowledge/notes/]. Quota complete.
- **Rule 25 (line-of-sight)**: closed 2026-11-23 for
  H047–H051 [MEASURED: LEDGER]; batch-3 (H055/H056/H057)
  line-of-sight entries landed with the batch
  [MEASURED: f0862fe, knowledge/FRONTIERS.md].
- **Oversight cadence** [MEASURED: oversight/AUDIT-DUE.log,
  DASHBOARD.md — external harness, untouched]: last recorded
  critic audit #18 at 19:00 CET 2026-11-23; due-entries continue
  through 23.21:15 — the cadence has pending entries. This
  checkpoint is the substantive audit content for review.
- **Goal-mode**: usageLimited (1000/1000 auto-continues;
  awaiting explicit user resume) [MEASURED: goal state].

## §2 Compute state (turn-boundary check, this session)

| Job | PID | State at boundary | Notes |
|---|---|---|---|
| H035 (distributional standard) | 92819 | ~517 CPU-min of amended ≤560 envelope; no results JSON; stdout block-buffered (0 bytes, expected) | On landing: adjudicate W≥11/22 / K≥18/22 vs bytes_star_1_16 first-hand from results-h035.json (breach ⇒ X-path diagnosis first); then fire exp-046 per knowledge/frontiers/FH/PREREGISTRATION-H012-EXP046.md |
| P-S40 (input-symmetry) | 92821 | same envelope; results JSON not yet written | On landing: adjudicate W-S40/K-S40/X-S40 from results-ps40.json; then P-V41 (audits/h041-trajectory-viscosity/executor.py, prereg 83efbc7), then FE-P3 |

- **P-S40 early signal [MEASURED, NOT adjudicated]**: the
  in-flight run's stdout (audits/h040-input-symmetry-discovery/
  run-output-ps40.txt) shows its frozen smoke pins passing
  (23/23) and then STREAMS many census lines
  "FAIL RECALL (X-S40): … certified under ⟨symmetry⟩ but fold
  set NOT preserved" across most O:/R: nets. This is a strong
  lean toward X-S40 territory (soundness-style failures of the
  symmetry certification), but adjudication is only from
  results-ps40.json against the frozen bars at landing — never
  from partial stdout.
- **Registered, not yet fired** (heavy slot occupied):
  H052-P1 (`cd audits/h052-equivalence-testing-cost && nice -n 19
  python3 h052p1_probe.py > run-output-h052p1.txt 2>&1`, detached
  via tools/detached_fire.py) then H054-P1
  (`cd audits/h054-roundoff-representation-price && nice -n 19
  python3 h054p1_probe.py`; writes results-h054p1.json, P-DET
  double pass). Fire order after those: executors for
  H055/H056/H057 as they are authored + smoked.

## §3 Instrument re-certification (fresh runs this session)

- **H052-P1 executor**: `--smoke` re-run 2026-11-24:
  **ALL GREEN (96 checks)** [MEASURED this session]. All
  byte-exact hand-pins pass (k₀=32 / 1089 queries / ACCEPT;
  REFUTE at mismatch exactly 1/4; LEG4 bad-path ACCEPTs and
  good-path UNRESOLVED-at-budget exactly as the battery
  demands; budget honesty green).
- **H054-P1 executor**: `--smoke` re-run 2026-11-24:
  **ALL GREEN (119 checks)** [MEASURED this session], including
  the ground-truth pins, the dyadic-immunity checks, the RED
  max-jump control (3/256 vs 2·3/256, search_flips=64).
- H055/H056/H057: no executors exist yet (prereg-only); their
  smokes come with their instruments, behind the heavy queue.

## §4 Lean formalization status (the "lean proofs in place" item)

**The NOTE-3 lane is COMPLETE, machine-checked, and closed.**
[MEASURED: ~/github/research-lean, branch lean-formalization,
clean tree, in sync with origin, HEAD `4ef1b51`]

- **What is machine-checked**: the wall-carrier law (NOTE-3) at
  d=2, end-to-end: D1 definitions (11b50f4), D2 trichotomy
  (33c5788), D3 dim-1 squeeze (c78df9a), D4 dim-0 squeeze
  (Cone2 08060ad + Squeeze0 713399d), D5 FD-open (1ff939a),
  FD-closed (450384c), factoring (a49d75e), D6/T1 assembly
  (b9f57c6 — full repo build green, 4213 jobs), lane closure +
  cost report (4ef1b51).
- **Verification levels, all recorded**: 9 files, 4,662 lines
  (reconciled exactly this session: 399+1061+3,202 [MEASURED]);
  zero sorry/admit (grep: only §20 policy comments mention the
  words [MEASURED]); programmatic collectAxioms sweep over all
  354 Note3-namespace constants, 0 violations (axioms ⊆
  {propext, Classical.choice, Quot.sound}) [MEASURED: 4ef1b51];
  §20 per-file batteries all clean as booked.
- **Known erratum corrected in-repo**: FDFactoring 190→221 lines
  (corrected at 4ef1b51; wc confirms 221 [MEASURED]).
- **Lane status**: CLOSED — "further formalization requires the
  user's explicit go" [MEASURED: 4ef1b51]. Anything beyond
  (d=3, other threads' laws) is **[GATED]** new scope.
- **What is NOT machine-checked (honest scope)**: every other
  confirmed programme law (|S|+2 recovery law, storage floors,
  H051's obliquity law, H045's floors, …) rests on exact-rational
  computational proofs + prose [PROVEN-PROSE]. The batch-3
  preregs' "theorem-side" claims (H056 phantom-blind-spot
  theorem; H057 containment/zero-value theorems) are also
  prose-only until/unless the user gates a Lean lane for them.

## §5 Hypothesis portfolio — current state (one table)

| Hyp | Prereg | Executor | Smoke | Registered fire | Adjudicated |
|---|---|---|---|---|---|
| H052 | frozen (d71220d) + AMENDMENT-1 | ✓ (6638730) | ✓ 96/96, re-certified 11-24 | queued (heavy slot) | pending |
| H054 | frozen (4c2bd84) + AMENDMENT-1 | ✓ (cca0efd) | ✓ 119/119, re-certified 11-24 | queued (after H052-P1) | pending |
| H055 | frozen (4c704a5) | ✗ | — | — | pending |
| H056 | frozen (d9ef5e5) | ✗ | — | — | pending |
| H057 | frozen (7af8254) + AMENDMENT-1 (74e864f) | ✗ | — | — | pending |
| H053 | gated behind P-V41 | — | — | — | — |
| H051 | frozen (3583eed) | ✓ (now committed: a11e06c) | ✓ | landed 18:11 11-23 | **K-H51** [MEASURED: ee97d2f — obliquity, not wall count] |
| H045 | frozen + amendments | ✓ | ✓ | landed | **W-H45(a) + (c) sign-reversed** [MEASURED: 7e5b11d] |

Earlier threads (H044 SMT, H049 rate-distortion, H050, exp-024
storage axis, λ-census lines): adjudicated and booked; see
hypotheses/PORTFOLIO.md and LEDGER (authoritative indexes).

## §6 Repairs performed in this checkpoint

1. **`74e864f` — H057 AMENDMENT-1 filed (pre-instrument,
   GOVERNING)**: the executor-authoring design pass found the
   frozen R3 "damage = 0" claim misleading as phrased — wall
   forms are stored per cell (duplicated at derivation scale,
   no wall table), so per-occurrence corruption makes the
   complex inconsistent; damage is now a three-column
   decomposition (VALUE/AVAILABILITY/AMBIGUITY), the phantom
   theorem is scoped to the VALUE column per-occurrence with
   the RED leg re-frozen, and the R5 COHERENT-WALL class
   (wall-table serialization model) was added. All
   pre-instrument, dated, never silent.
2. **`a11e06c` — evidence-chain repair**: the H051-P1 probe
   (instrument of committed, adjudicated results) was untracked
   — now committed; the H045 X-diagnosis instrument and the
   H051 stall diagnostic committed as evidence; two transient
   smoke logs deleted (results booked verbatim; reproducible).
3. **Untracked-file census now clean**: remaining untracked =
   the in-flight P-S40 stdout only (booked on landing) + the
   external oversight files (critic's; untouched).

## §7 Errata register (all documented, none shopped)

1. H044 stamp (booked at its landing). 2. STATE batch-date
stamps (booked). 3. H050-P2 booked in NOTE-16 §8 (not a
separate note). 4. FDFactoring 190→221 [corrected in-repo ✓].
5. Rule-23 overlength commits 4c704a5 / 7af8254 [documented §1;
corrected going forward ✓]. 6. H054's two arithmetically false
first-draft R_p pins [corrected pre-instrument, cca0efd ✓].
7. H057's R3 phrasing [corrected pre-instrument, 74e864f ✓].
8. H051's stale in-flight STATE label [corrected at its
adjudication ✓].
9. Commit 0c8822c's message says "408/404" — a typo for
408/408; the correct figure (ν-family 408/408 designed
{id,neg1}) is authoritative in results-ps40.json
(nu_group_histogram {"2": 408}), the H040 record, and the
LEDGER line. Message stands as pushed (no history rewrite
without user authorization, GOAL.md 5(b)); documented here,
never silent.

## §8 Honest limitations and risk register

- Every batch-3 bar (H055/H056/H057) and both queued fires
  (H052-P1, H054-P1) are **[REGISTERED]**: predictions frozen
  before measurement — no result claimed. The smoke-level early
  signals (dyadic six error-free; a0-s0 flips benign at
  interior scale ⇒ K-bar territory for H054's bimodality law)
  are tagged exactly that: honest early signals, not outcomes.
- Executors for H055/H056/H057 do not exist; runtime estimates
  are design-pass projections; smokes will date them.
- The P-S40 streaming failures (§2) may end in X-S40 — if so,
  the discipline is diagnosis-first, then a dated repair; the
  downstream gates (H053 behind P-V41) absorb the delay.
- Prose theorems (§4 scope note) are exact but unchecked by a
  proof assistant; treating them as settled is a known,
  documented risk with the Lean lane as the (gated) remedy.
- The pre-existing staged batch (~24 lambda* files +
  run-output-h035.txt + AUDIT-DUE.log + verify-output.txt +
  CRITIC-LOG.md) remains untouched by design [MEASURED: git
  status]; note run-output-h035.txt is staged at 0 bytes while
  the in-flight job will overwrite the working copy on landing.

## §9 Open decisions for the user (next steps)

1. **Resume continuous operation?** Default per GOAL.md §2 is
   autonomous continuation on the next kick: land H035/P-S40 →
   adjudicate first-hand → fire the cascade (exp-046 → P-V41 →
   FE-P3) → fire H052-P1 and H054-P1 → author/smoke the
   H055/H056/H057 executors in fire order. An explicit user
   resume command re-arms goal-mode; silence keeps the launchd
   2h-kick revival model.
2. **Lean scope**: the NOTE-3 lane is complete and closed;
   further formalization (d=3, or machine-checking the batch-3
   prose theorems) is **[GATED]** — say the word and a lane
   opens with the same statement-map discipline.
3. **Git-history erasure at 0145d98** (GOAL.md 5(b)): still
   user-gated; the two rule-23 overlength commits can only be
   fixed by such a rewrite, otherwise they stand as documented
   errata.
4. **Real-corpus legs** (trained-scale extensions beyond the
   frozen toy universes): user-gated per the strategic review.
5. **P-S40 early signal**: no user action needed — on landing
   the X-path (if it fires) is diagnosed first per discipline;
   flagged here because it may reshape the input-symmetry
   strand's next unit.

— Compiled 2026-11-24 (session-verified as tagged above);
main repo HEAD at compilation: this checkpoint's commit
(after 74e864f, a11e06c; both pushed).

## §10 FINAL SNAPSHOT DELTA (2026-11-24 finalization window —
## user-ordered completion; the authoritative current state for
## review; supersedes the session-scoped items above wherever
## they read "in flight" / "pending")

**Regime:** the user's finalization order (2026-11-24, binding)
halts all new work — no new lanes, no new probes, no new
preregistrations; the 2h kicks are continuity-only. This delta
completes the state to the ordered STOP.

1. **H057-P1: LANDED + ADJUDICATED — W-H57 FIRES**
   [MEASURED: results-h057p1.json; commit 86824c6, pushed].
   13,414 checks 0 fails; P-DET ×2 byte-identical; 9,176 rows;
   49 s wall. AMENDMENT-2 governs (corridor scoping — the ν
   inert-wall sweep deletes both cells, hole 32 = the whole
   box, robustness corridor-width-conditioned; pin corrections
   ν 16→32, pencil2 8→16; R5 no-overlap theorem 220/220).
   Honest falsification recorded: the W2 column-containment
   prediction FALSIFIED at census scale (256/280 escape —
   damage is wall-band shaped, not unit-local). Criticality:
   region 943 damaged constants (598 at k=−8), dense 139 (130
   at k=−8) — both formats most fragile at the finest scale.
   Three-column decomposition: hole 2707 / ambiguity 1460 /
   value 1224 / agree 326 rows. The class-conditioned
   storage-format census IS the deliverable.
2. **P-S40: LANDED + ADJUDICATED — X-S40 FIRED BY THE LETTER,
   DIAGNOSED BENIGN; K-READING DELIVERED** [MEASURED:
   results-ps40.json, run-output-ps40.txt (119 lines ≤ the
   150 gate), diagnose-recall-ps40.py + the 45-net roster].
   56 recall failures vs the frozen 0-bar ⇒ X by the letter;
   first-hand diagnosis: all 8 recall nets are function-const
   with nonempty UNCLIPPED stored wall sets — stage-1's
   line-preservation test fails on out-of-box lines while
   stage-2 correctly certifies full B₂ (16 const nets
   all_full_B2=true; controls byte-exact). A definitional gap
   in the frozen bar (its "mathematically impossible"
   presupposed a nonempty in-box fold locus), NOT a
   certificate defect. Successor amendment required
   (const-class recall exemption OR box-clipped builds),
   noted, not authored. K-reading: all 22 nonconst trained
   nets have TRIVIAL B₂ groups (finds=[]); ν-family 408/408
   designed {id,neg1}; random 0; 816 false candidates at
   min distance-to-symmetry 2 (the predicted coarse-fold-line
   class); fallback=false; wall 70433 s; confusion closes
   exactly (3656 = 3264 ν + 392 O/R/CTRL). Orbit/quotient
   legs stay closed at toy scale.
3. **H056-P1: FULL FIRE LANDED + ADJUDICATED — X-H56 FIRES
   BY THE LETTER, DIAGNOSED BENIGN-INSTRUMENT; SCIENTIFIC
   CENSUS STANDS** [MEASURED: results-h056p1.json,
   run-output-h056p1.txt, diagnose-euler-h056.py +
   diagnose-euler-output.txt]. Fired in-turn 2026-11-24
   ~11:20 CET, 15.4 s, under the user's explicit
   cost-enclosed authorization (the registered
   behind-the-queue order superseded by the same finalization
   order; deviation recorded). 1617 checks, 7 FAILs — all the
   Euler battery leg (V−E+F=1, a disk-subdivision theorem):
   tr-bump-a1-s0 −3 and six of its mutants; P-DET identical
   ×2; every other net reads 1. First-hand diagnosis: the
   T4 edge count double-appends split entries per pair under
   ≥3-wall concurrency (vertices dedup, splits do not);
   a1-s0's four concurrency points (two 5-wall, one 3-wall,
   one 5-wall) overcount E by exactly 4; dedup restores
   Euler=1 on all 9 honest nets and all 6 mutants, deficits
   matching duplicates exactly (4/8/7/8/8/4/4) — no
   residual defect; the smoke subset had no concurrency net,
   so smoke was structurally green. Scientific readings
   stand: soundness 91/91 λ78 pairs match at ALL FOUR tiers
   (zero false rejections); BUMP separates 8/8 at every
   tier; PHANTOM collides 4/4 at every tier (the blind-spot
   theorem's measured side confirmed); TERM-SWAP separates
   3/3 at T1+T2 (collides at T3/T4 on the two multi-piece
   nets; all four tiers on a0-s0, whose single piece splits
   and mints a wall) — the registered
   TERM-SWAP-collides-at-T1 prediction falsified at census
   scale, recorded. **T1 is the power tier: 11/11
   function-changing lies separated; 4/4 phantoms + 91/91
   true pairs collided.** Successor amendment noted, not
   authored: dedup split_pts (one line) + a
   concurrency-bearing smoke net + re-fire; T4's V/E are
   arrangement-defective under concurrency until then (sound
   as identity checks, broken as arrangement numbers); the
   W-bar tier decision is HELD pending the successor
   re-fire.
4. **H035: STILL IN FLIGHT at the stop-time boundary**
   [MEASURED: ps 2026-11-24 09:05 — PID 92819, 22:35
   elapsed, 1059 CPU-min, 98% CPU, RSS 1.1 MB stable, no
   pathology; ENVELOPE AMENDMENT #3 governs]. It runs to its
   natural registered end (kill only on observed pathology).
   ON LANDING — whenever that is, possibly after the review:
   adjudicate W ≥11/22 / K ≥18/22 vs bytes_star_1_16
   first-hand from results-h035.json, one LEDGER line, the
   H035 record, pathspec-only commit. **exp-046 NOT fired
   (superseded by the finalization order).**
5. **H055: executor design COMPLETE AND PRESERVED, no
   instrument** [MEASURED: skeleton §9 authoring-halt design
   note, dated 2026-11-24 — the per-occurrence storage model
   (§0(3)-forced), the E1 straddle closed form ||c|−S||, the
   4-D vertex-enumeration LPs, the hand-verified pencil pins
   (E1=4, ρ_visible=4, ρ_dense=0 via D1 multiplicity 4), E4
   phantom semantics with the K-H55 expectation
   registered-not-asserted, the classification
   operationalization, and the battery pin set]. Bars stand
   frozen and unfired; a future session implements from the
   note or amends it.
6. **Held for the user (all preserved per §13,
   registered-unfired; fire only on explicit user resume):**
   H052-P1 and H054-P1 (executors smoke-green, 96/96 and
   119/119, commits 6638730 / cca0efd); P-V41 (prereg
   83efbc7); FE-P3 (executor committed 8846b73+59b8ef2,
   AMENDMENT-1 items 1–11); exp-046 (prereg frozen,
   knowledge/frontiers/FH/PREREGISTRATION-H012-EXP046.md);
   H053 (gated behind P-V41); H055 (design note only); the
   P-S40 successor amendment (noted). Standing user-gated
   items unchanged: git-history erasure at 0145d98 (GOAL.md
   5(b)); Lean beyond NOTE-3/d=2; real-corpus legs.
7. **Stopped state:** once this delta and the finalization
   commits are pushed, the session STOPS and remains STOPPED
   for the user's review (the goal is cancelled per the
   order; only explicit user action resumes). The
   pre-existing staged batch (~24 lambda*/oversight files)
   remains untouched; every commit this window is
   pathspec-only.
