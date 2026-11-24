# Critic audit — exp-019 (the d = 3 extension probe)

Date: 2026-11-18 (same day as the registered run). Protocol:
knowledge/CRITIC-PROTOCOL.md (chunked mechanism; re-run/review
chunk types only, per the exp-016/017/018 envelope: review prompts
short, max 2 attempts, then main-agent-side execution +
minimal-prompt confirmation). Every finding verified first-hand by
the main agent before acceptance; every accepted fix applied and
logged the same day. STATUS: A19 + B19 COMPLETE; C19/D19/E19 chunk
verdicts pending at draft time — their rows and any resulting
repairs are appended below before this audit is closed.

## Chunk outcomes

| chunk | type | outcome |
|---|---|---|
| A19 | RE-RUN | **PASS** — probe re-run byte-identical except 4 wall-clock `s` values; run re-run identical except 2 wall-clock values (all class/width/zero/pair numbers byte-identical: 3161/3161, {0:40,1:160,2:3040}, 40, 820); results.json data identical modulo run.date + run.elapsed_seconds (field-level diff verified); the re-run-rewritten results.json was restored to the committed version (hygiene: the committed artifact must correspond to the preserved run-output.txt). |
| B19 | RE-RUN (chunk confirmation of a main-agent-side independent script) | **PASS** — audits/scratch-critic/e19_b19_recompute.py is genuinely independent: no d3mach, probe_smoke, or rp anywhere in the import closure (fresh forward evaluators, fresh KEY construction implemented from the README §1 spec, fresh pool/net builders, artifact-level JSON parsing). 16/16 checks ALL_PASS, main-agent run 21.6 s, chunk re-run byte-identical (22.6 s). |
| C19 | REVIEW | **PASS — NO BIAS** (chunk ses_e1059a0ddffe…, landed on first attempt): all four vectors plus additional ones checked; see C19 section below. |
| D19 | REVIEW | **PASS** (chunk ses_e1059a0daffe…, landed on first attempt): items 1–6 PASS; item 7 found real record-precision gaps — verdict count "15" (record: 14), hand-net count "26" (machine truth: 28), and E-019-b missing from analysis.md §5's erratum list. All confirmed first-hand against results.json before acceptance. |
| E19 | REVIEW | **PASS — 2 accepted precision repairs** (chunk ses_e105acc31ffe…, landed on first attempt): items (a)/(b)/(c) NO FLAW with independent confirmations; item (e) FLAW CONFIRMED (the queued witness-point issue: (100,0,100) is in C̄′, not the open cell); item (d) FLAW (the "by convexity" citation is insufficient — accessibility lemma needed). Both repairs applied to analysis.md per the E18 F-5 precedent. |

## B19 detail (the independent evidence)

- **B19.1** fresh key partition over all 3240 nets == the stored
  artifact: key SETS equal, class count 3161, per-class member
  counts equal, stored member lists ⊆ fresh member sets.
- **B19.2** every pool net == its canonical form on the 125-point
  integer grid AND on the independent 64-point half-integer grid
  ((Z+½)³ ∩ [−2,2]³) — the second grid is NEW evidence beyond the
  registered run (which only used the integer grid; the machinery's
  Theorem-1 claim is about all of B, so this is a genuine
  out-of-registration test, passed 3240/3240).
- **B19.3** fresh signature partition (direct forward evaluation)
  == 3161 == fresh key partition.
- **B19.4** zero class == exactly the 40 same-primitive
  opposite-weight pairs, f ≡ 0 on BOTH grids (fresh derivation from
  the pool spec, fresh evaluation).
- **B19.5** witness algebra by direct substitution: x₃ = 100 foot,
  M2 = 100/99, M = 10198/99, 100 > 298/99 (the 2D-style box provably
  misses the cell).
- **B19.6** G1 == relu(relu(x₁)+relu(x₂+x₃)) −
  relu(relu(x₁)−relu(x₂+x₃)) on all 189 test points — validates the
  hand derivation the frozen G1 table was built from.
- **B19.7** the 12 embedded nets: f_d3(x₁,x₂,0) == f_d2(x₁,x₂) on a
  fresh 25-point grid each (the embedding construction itself), AND
  artifact-vs-artifact: the committed exp-019 results.json readouts
  == the registered exp-017 results.json values (M, glued
  [P_B,Q_B,ref_B,f_B], P_R via glob[5] (grid nets) / glob[6]
  (D-nets, 7-entry format), per-parent fields [0,1,2,3,5] of d=2
  == [0,1,2,3,4] of d=3).
- **B19.8** collision pair: 125/125 integer-grid equal, differ at
  (−½,0,0) as 0 vs ½.
- **B19.9** run-output.txt claims == results.json fields (RUN PASS
  79/0; all 14 verdicts true).

Audit-side honesty notes: (i) B19 run-1 FAILED — my own audit
script's G1 closed form used unactivated level-1 outputs (z₁ =
x₁+w instead of relu(x₁)+relu(w)); the registered G1 table was
consistent with the TRUE closed form all along (my registered piece
analysis used masked σ-forms correctly); audit-script-only error,
fixed, re-run clean. This is the audit catching a slip in the
auditor — recorded per the discipline. (ii) the ν-net P_R²
comparison line contains a short-circuit `and` fallback that is
dead code for the 6-entry grid-net glob format (would IndexError
if ever evaluated); the first comparison matched for all six
ν-nets, so the check is valid as executed, but the fallback was
sloppy code — noted for the record.

## C19 main-agent-side adversarial content — chunk verdict: NO BIAS

The chunk's independent review landed on the first attempt and
CONFIRMS all four vectors with its own derivations; highlights:

1. **Separation non-circularity:** CONFIRMED — the substantive
   direction is falsifiable (a grid-equal-but-key-different pool
   pair or a key-splitting bug would break the count equality);
   the partition identity is reconstructed two-sidedly in the
   analysis (820/820 complete within-key coverage, cap unused;
   equal counts force the reverse inclusion); the only un-catchable
   failure mode (a key bug merging exactly grid-equal nets) is
   ruled out by the lattice argument the run confirms and exposed
   out-of-pool by the P-A5 witness.
2. **Pool-brittleness honesty:** CONFIRMED — "pool-BRITTLE by
   design" was registered at prediction time, not post-hoc; the
   out-of-pool witness is mechanically verified; no claim that grid
   signatures determine keys for unrestricted normals.
3. **Claim scoping:** CONFIRMED — every claim anchored to its
   finite universe in the same sentence; the forbidden territories
   disclaimed symmetrically; even unflattering details disclosed
   (the latent d=2 zero-normal edge case; the 855 KB artifact
   exceeding the README §5 size estimate).
4. **P_R³ semantics:** CONFIRMED — certified-box glued counts
   throughout, ν=0's Q_B = 1 vs Q_R² = 2 subtlety instantiates the
   box-dependence caveat rather than hiding it; no equation of P_R³
   with an unbounded R³ count anywhere.
5. **Additional vectors the chunk checked:** erratum discipline
   real (run-1 FAILs preserved, G-coll-a correction preserves
   P-A5); the pre-run addendum is d=2-side only and frozen before
   the d=3 run (no timing taint); arithmetic identities re-derived
   (40 zero-pairs = 80/2 opposite-weight partners; width counts
   {0:40, 1:160, 2:3040} decompose as 80 singles + 80 same-form
   non-opposite pairs + 3040 distinct-form pairs; 820 = C(40,2) +
   40; hand widths match the registered table including G-par's
   use of the corrected operative flip condition from
   E-019-pre-1).

The main-agent-side items 1–8 below were prepared before the chunk
landed and are consistent with its verdict.

1. **Separation non-circularity:** keys are computed algebraically
   (primitive reduction, crossing trichotomy, jump grouping,
   4-point residual fit); signatures by direct 125-point forward
   evaluation — disjoint code paths, and the B19 fresh
   implementation provided a third path reproducing both partitions
   (3161 each) with member-subset checks. The P-A3iii equality was
   PREDICTED pre-run from the integer-lattice derivation (README
   §1), not extracted from the machinery. No circularity.
2. **"2D-style certificate" fairness:** at d=2 the certificate's
   terms are exactly the face codimensions: codim-1 (intercepts) +
   codim-2 (pairwise line intersections = vertices). The correct
   naive port to d=3 is intercepts + triple intersections. On the
   witness the triple term is EMPTY (only two planes) and M2 =
   100/99, so ANY certificate whose terms are functions of
   intercepts and triple intersections alone yields radius ≤
   2 + 100/99 < 100 ≤ x₃ everywhere in C′ — the necessity claim is
   witnessed and the comparison is against the correct port, not a
   strawman.
3. **Zero-class derivation:** all pool units crossing ⟹ f ≡ 0 on
   the open box forces every group's jump to vanish ⟹ only
   same-primitive opposite-weight pairs — algebra plus mechanical
   confirmation on BOTH grids (B19.4).
4. **P_R³ semantics:** certified-box glued count, identical
   convention to exp-017's registered P_R²; the box-vs-global
   gluing caveat (a shared face could in principle live off-box)
   is disclosed in analysis.md §5; the embedded consistency
   verifies box == registered values operationally for all 12
   instances. No overclaim.
5. **Claim scoping:** "M004 verified at d=3" is stated with its
   universes (15 hand groups + 3240-net pool); the theorems
   themselves are dimension-generic proofs in M004 — the experiment
   validates the construction machinery against them on the
   specified universes. NO wall-inventory, NO storage/eval, NO
   paths/FD claims at d=3 — each explicitly excluded in analysis.md
   §5 with pointers to exp-020/021.
6. **820-pair claim:** class-size histogram {1: 3120, 2: 40, 40: 1}
   ⟹ total within-class pairs = 40·1 + C(40,2) = 820 = the run's
   number: the "sampling cap 2000" never truncated — the run
   achieved COMPLETE within-key pair coverage, stronger than the
   registered "≤ 2000" wording.
7. **Timing variance:** 21.0 s vs 25.2 s across re-runs — wall
   clock only, all values identical (A19).
8. **Embedded-table feedback loop check:** the run's expected
   tables were frozen PRE-run (from exp-017 committed artifacts +
   the fresh frozen-d2 addendum computed with the frozen tropics.py
   before the d=3 run); the B19.7 comparison is artifact-vs-artifact
   (exp-019 JSON vs exp-017 JSON), independent of both codebases'
   in-memory values. No feedback loop.

## D19 main-agent-side record check — chunk verdict: PASS with findings

The chunk's independent verification landed on the first attempt
and CONFIRMS items 1–6 (its own reading of every artifact,
including the internal footer arithmetic 5 + 388 = 393 and the
probe_smoke.py fix locations at lines 156/165). Its item-7
found three record-precision gaps beyond the main agent's own
check, each verified first-hand against results.json before
acceptance:

- **Verdict count:** analysis.md line 3 says "ALL 15 prediction
  verdicts"; results.json has exactly 14 verdict entries (P-A3
  splits into i–v). Prose error introduced at write time. → FIX
  (queued for the analysis.md repair pass).
- **Hand-net count:** analysis.md (lines 14, 127) and STATE.md
  (2 places) say "26 hand nets"; the machine truth is 28 (Σ
  n_nets over the 15 groups = [4,3,3,3,1,3,1,2,1,2,1,1,1,1,1]).
  STATE.md fixed now; analysis.md queued (E19 still reading it).
- **E-019-b absent from analysis.md §5's erratum list** (it was
  discovered and logged during this audit, after analysis.md was
  written). → FIX queued (add to §5 with a one-line audit note).
- The chunk also confirmed: the E-019-b §0 entry exists only in
  the working tree (expected — committed at audit close);
  results-run1.json is legitimately absent (README §5's
  preserve-on-main-run-FAIL policy never triggered — the main run
  passed first try, both issues probe-caught); no deleted negative
  results; all other cross-artifact numbers agree everywhere.

The main-agent-side items 1–8 below were prepared before the chunk
landed and are consistent with its verdict (its findings extend
item 2's §0-log check and add the count discrepancies).

1. probe-output-run1.txt: exactly 5 FAILs preserved — 4×
   "A2 G-const5[*] canon-none/min-none" (the probe-side empty-form
   comparison bug) + 1× "A1 G-coll-a[0] key" (E-019-a). Matches the
   documented two-cause diagnosis. PASS.
2. README §0 log: E-019-a entry present with corrected key, rescan
   statement, P-A5-impact statement. PASS. **FINDING (fixed):** the
   probe-side comparison bug was fixed but UNLOGGED in §0 at audit
   start — appended as **E-019-b** (constant-class checks compared
   f to 0 instead of the key's constant c; the G-const5 class key
   ([],(0,0,0),5) was correct all along; no frozen content
   involved). Fixed same day per the discipline.
3. README §1 G-coll-a row shows the corrected key
   ([(((1,0,0),½),2)], (0,0,0), 0), width 1 — consistent with the
   probe's E_COLLA. PASS.
4. M004 note contains erratum E-M004-1 (self-caught pre-run,
   displayed flip-span set sign). PASS.
5. probe-output.txt: ALL_PASS 393 checks, 0 fails. run-output.txt:
   RUN PASS: 79 checks, 0 fails. PASS.
6. results.json: all 14 verdicts true, n_fails 0, n_checks 79
   (B19.9 machine-checked). PASS.
7. Cross-artifact numbers agree everywhere (B19.1/B19.7 field
   comparisons). PASS.
8. No deleted negative results: probe-output-run1.txt and
   run-output.txt (the 21.0 s registered run) both committed at
   d662f44. PASS.

## E19 verdict (proof review — chunk landed first attempt)

The chunk reviewed the committed analysis.md §2/§3 and returned:

- **(a) NO FLAW** (F1's two-tight-planes argument): confirmed with
  its own proof — if only H_i were tight at relint-point q, the
  2-dim disk B_ε(q) ∩ H_i ⊆ P̄ around q forces q's minimal face
  ≥ 2-dim, contradicting dim F = 1; and distinct planes with
  parallel normals are disjoint, so a tight pair containing a
  nondegenerate segment must have a_i × a_j ≠ 0.
- **(b) NO FLAW** (foot arguments): |·|² on any affine subspace is
  strictly convex (Hessian 2I ≻ 0 on the direction space), so a
  local min is the unique stationary point; the line-foot is the
  unique solution of the 3×3 system (det = ‖a_i × a_j‖² > 0) —
  exactly the M0(ii) definition.
- **(c) NO FLAW** (M2 bound): ‖a‖₂ ≥ |a_j| gives |c|/‖a‖₂ ≤
  |c|/a_j|, and some j with a_j ≠ 0 exists.
- **(e) FLAW (CONFIRMED — this audit had already queued it):**
  (100, 0, 100) is NOT in the open cell (x₁ − x₃ = 0 violates the
  strict side); §3 defined C′ with ≤/≥ (the closure). The
  disjointness half was correct all along. **Repair applied:**
  §3 now defines C′ with strict sides, cites the interior point
  (20199/200, 0, 101), keeps (100,0,100) as the closest point of
  C̄′ in the mechanism discussion, and the §1 P-B3 evidence row
  now phrases the checks in closure/interior semantics (which the
  run used throughout: dim3d = 3 ⟺ interior nonempty). Interior
  point mechanically verified post-repair: x₁−x₃ = −1/200 < 0,
  x₁−(99/100)x₃ = 201/200 > 1, ‖·‖_∞ = 101 < M; dim3d(C̄′-forms ∧
  full box) = 3; dim3d(C̄′-forms ∧ 2D-style box) is None.
  *Honesty note:* this audit's own draft cited (20201/200, 0, 101)
  — an arithmetic slip (101 − 1/200 = 20199/200); the chunk's
  point was correct and is the one verified and applied.
- **(d) FLAW (minor, accepted):** "by convexity" is an invalid
  citation for [q,p) ⊆ R since p ∉ R (convexity alone gives only
  w_t ∈ R̄; the chunk gave the counterexample {x > 0} ∪ {0}).
  **Repair applied:** the accessibility lemma (x ∈ int C, y ∈ cl C
  ⟹ [x,y) ⊆ int C; Rockafellar Thm 6.1), applied with C = R; the
  norm estimate was confirmed fine as written.

## Findings and fixes (running log — all CLOSED)

1. **(D19, FIXED)** probe-side empty-form comparison bug unlogged
   in README §0 → appended as E-019-b.
2. **(B19, audit-side, FIXED)** audit script's G1 closed-form slip
   (unactivated level-1 outputs) — audit-only, registered content
   unaffected.
3. **(D19 chunk, FIXED)** prose verdict count "15" → 14: cycles.md
   fixed with a logged correction note; analysis.md header fixed in
   the repair pass (STATE.md wording re-checked — clean).
4. **(D19 chunk, FIXED)** hand-net count "26" → 28: STATE.md
   (phase paragraph + finding 23), cycles.md note, and analysis.md
   (§1 evidence row + §4.1) all fixed.
5. **(D19 chunk, FIXED)** E-019-b added to analysis.md §5's
   erratum list.
6. **(E19, FIXED)** analysis.md §3's example point (100,0,100) is
   the closest point of the CLOSED cell, not a point of the open
   cell; §3 repaired (strict sides; interior point (20199/200, 0,
   101) — mechanically verified post-repair; the audit's draft
   numerator 20201/200 was itself a slip, corrected from the E19
   chunk's 20199/200). §1's P-B3 evidence row re-phrased in the
   closure/interior semantics the run actually used.
7. **(E19, FIXED)** §2's "by convexity" → accessibility lemma
   (Rockafellar Thm 6.1) with the C = R application spelled out.

Zero findings touched any registered prediction, table value,
check verdict, or the run's mechanical semantics; every repair is
prose-precision-grade per the E18 F-5 precedent.

## Verdict

**CLOSED — 0 outstanding FLAW.** A19 (re-run byte-identity),
B19 (fully independent recompute incl. the second-grid canonical
equality and artifact-vs-artifact embedded comparison, chunk
re-run confirmed), C19 (NO BIAS, chunk), D19 (records, chunk),
E19 (proof review, chunk: (a)/(b)/(c) sound, (d)/(e) accepted and
repaired) — **all five chunks landed on the first attempt**, the
first audit in the programme where every review-type chunk
survived (exp-016/017: generate-and-derive 0/3; exp-018: E18 died
2/2 + confirmation). The ≤ ~12-line short-prompt discipline
adopted after E18 is corroborated: short, single-question review
prompts with named check items land. Envelope note for the next
audit: keep review prompts at this shape.

Accepted changes, all logged: README §0 E-019-b; analysis.md
audit-precision block + §1/§2/§3/§4/§5 repairs; STATE.md + cycles.md
count corrections with logged notes; audits/scratch-critic/
e19_b19_recompute.py preserved as the B19 record.
