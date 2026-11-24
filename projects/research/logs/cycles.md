# Research Cycles

Format per cycle: question · hypothesis (with success criteria stated
before evaluation) · actions · outcome (what changed) · artifacts · next.

[Dated correction 2026-11-19: the previous '2026-11-20', '2026-11-21' and '2026-11-22' date labels in this file were systematic date slips — the labeled work verifiably occurred on 2026-11-19 (git commit timestamps 00:18–08:04 +0100 and the OpenCode session DB; the programme began 2026-11-16 and the current date is 2026-11-19). Labels mechanically corrected on 2026-11-19 per the user's binding intervention; no claim, table, or proof text altered.]

## Cycle 001 — 2026-11-16 — Setup, persistence test, workflow pilot
- Question: Does the programme's infrastructure work end-to-end (repo
  persistence, goal auto-continue, subagent literature fronts, exact
  small-scale experiment with verification)?
- Hypothesis (pre-registered success criteria):
  (i) GOAL.md pushed to origin/main and verified byte-identical remotely.
  (ii) A tiny 2-input ReLU network admits an exact representation as a finite
  list of (polyhedron, affine map) pairs indexed by activation patterns,
  constructible by exact enumeration, with 100% point coverage and *exactly
  zero* value disagreement under rational arithmetic.
  (iii) Honest accounting shows the naive pattern list is *not* more compact
  nor faster than the dense weights at this scale — establishing the baseline
  that motivates structured representations (merging, point location).
- Actions: environment audit; DNS failure diagnosed + workaround (D003);
  GOAL.md committed/pushed/verified (checksum match); scaffold written;
  4 literature fronts launched; pilot-001 implemented and run (see
  experiments/pilot-001-exact-region-representation/).
- Outcome (evidence: experiments/pilot-001-exact-region-representation/{results,analysis.md}):
  (i) PASSED — GOAL.md pushed, origin/main verified byte-identical (SHA match).
  (ii) PASSED — exact verification: 9/9 configs, 0 uncovered points, 0 value
  mismatches, on exact rational arithmetic (M001 exercised end-to-end).
  (iii) MEASURED, negative-for-naive-form as pre-registered: region lists are
  5.4–37× larger than dense weights and (on 8/9 configs) slower to evaluate;
  one edge-case compute win on the degenerate net (6 regions, dead units).
  Unexpected positive: feasible-pattern sparsity (1.5%–25% of 2^m) and heavy
  unit saturation even on random nets — feeds H001 directly. Two
  implementation bugs were caught by desk-check/first-run — falsification
  design works.
- Workflow status: persistence ✓, background shells ✓, exact experiment ✓;
  subagent reliability: 1/5 returned nothing on first attempt (Front B
  relaunched; still running at cycle close); fronts A/C/D delivered
  excellent location-anchored notes. Resume-check (re-verify artifacts from a
  fresh context) — first scheduled action of Cycle 002.
- Artifacts: experiments/pilot-001-exact-region-representation/ (all),
  math/notes/M001, hypotheses/H001, knowledge/methodology-notes.md,
  experiments/exp-002-state-merging/, experiments/exp-002b-trained-state-merging/,
  knowledge/litnotes/{A,C,D}-*.md, knowledge/litnotes/VERIFY-001-four-claims.md.
- Late-cycle results (evidence: exp-002*/analysis.md, results.json):
  * exp-002a: PR1 confirmed exactly (random nets: zero state merging,
    S_2/F_1 = 1.000 everywhere); PR3 confirmed (level-wise recursion
    reproduces brute enumeration on 9/9 configs).
  * exp-002b (trained nets): PR2c confirmed 24/24; PR2a half-refuted —
    trained nets DO merge exactly (down to 0.65 at deeper levels), but the
    diagnostic proves 100% of merging is dead-branch confluence
    (transition(σ,0)=(0,b) independent of σ; `states = joints − dead + 1`
    exact on every level); PR2b refuted — zero 6-digit approximate
    redundancy anywhere. C2 (compression) refuted at toy scale; C1
    (canonicity) is now H001's central claim.
  * VERIFY-001 (firsthand checks of load-bearing claims): Stargalla et al.
    #P-hardness confirmed-with-caveats (variable input dimension, degenerate
    arrangements, all of R^n; no contradiction with the general-position
    closed form); Hanin-Rolnick confirmed-with-caveats (initialization-time
    local-density average, continuous biases; global (neurons)^d form is a
    heuristic remark); TADS audit: DAGs with reduction laws, explicitly no
    canonicity; Aytekin confirmed (per-path effective matrices, pure tree,
    storage increases on toys — consistent with our pilot).
- Next (→ Cycle 002): (1) resume-check; (2) exp-003 gauge-canonicity
  (pre-registered: gauge-transform nets → DADD isomorphism test); (3) C1
  proof attempt on strictly-layered class, engaging TADS's anti-canonicity
  stance; (4) integrate Front B when it returns; (5) keep E2/E3/E4 alive
  (Front C confirmed the tropical canonical-form gap for E3).

## Cycle 002 — 2026-11-16 — (opening) Canonicity program
- Question: Is the merged DADD a canonical representation of the *function*
  of a strictly-layered ReLU network, modulo the natural gauge (positive
  within-layer rescaling + permutation)?
- Hypothesis (pre-registered): C1 as stated in H001. Success criteria:
  (a) exp-003: for nets transformed by gauge elements, the rebuilt DADDs are
  isomorphic under the induced relabeling/covariance (exact arithmetic);
  (b) a proof sketch for the strictly-layered class identifying exactly
  which properties (reachable-state structure, transition algebra) make the
  quotient canonical — or a concrete counterexample/obstruction.
- Planned actions: exp-003 implementation + run; M002 write-up of P1–P4;
  C1 proof attempt; Front B integration; resume-check.
- Actions executed so far (2026-11-16):
  * Resume-check: worktree clean at 37a4c05; spot-check of exp-002b
    results.json vs analysis.md **caught a real error** — "96
    level-reports" was wrong (actual: 54); fixed in analysis.md and H001.
  * Dead-branch population verification (`verify_deadbranch_all.py`,
    new): exact identity `states = joints − dead + [dead>0]` verified on
    ALL 24 nets / 54 levels → by M002 Lemma 5 the 100%-dead-branch claim
    now holds on the full population (was: 4 diagnosed nets).
  * exp-003 designed, pre-registered (README: predictions P-G, P-D,
    falsification criteria), implemented, run (exact arithmetic).
  * M002 written: P1–P4, Lemma 5 (confluence accounting), Lemma G1 (gauge
    covariance), Lemma D1 (box-dead invariance), Remark 8.1 (degenerate
    regions), Prop 8.2 (terminal fingerprint under general position).
  * Front B retry returned (24 verified entries);
    map.md §2 updated.
  * Identifiability litnote probe launched (subagent, in flight) — the key
    external input for C1's remaining risk (i).
  * Identifiability probe returned; integrated (map.md §5 new section;
    H001/STATE refined); VERIFY-002 done FIRSTHAND: BBM Thm 7 verbatim
    (2112.12982v2: same widths + conditions P on both + f=f̃ on Ω ⟹
    gauge-equivalent) and Ramakrishnan twins verbatim (2604.14037v2:
    θ₁/θ₂ exact parameters, σ(x)−σ(−x)=x mechanism, not gauge-related).
  * exp-004 designed, pre-registered (README: P-T1..4, P-D1..4 with
    hand-derivations), implemented, run (exact arithmetic).
- Outcome (evidence: exp-003/{README.md,analysis.md,results/results.json};
  M002; verify_deadbranch_all.py + results-deadbranch.json;
  exp-004/{README.md,analysis.md,results/results.json};
  knowledge/litnotes/VERIFY-002-identifiability-anchors.md):
  * exp-003 P-G **CONFIRMED 24/24** (gauge → DADD isomorphism under
    covariance; terminal state sets exactly equal); P-D **CONFIRMED 3/3**
    (box-dead non-gauge pairs → levels ≥ 2 *literally identical*);
    0 mismatches. Pre-registered falsifications: none triggered.
  * exp-004 **ALL pre-registered predictions confirmed exactly**: twins
    (non-gauge, same function) → DADDs correspond under the EXTENDED
    correspondence (σ,s) ↦ (−σ,1−s), terminal sets exactly equal — the
    DADD canonicalizes a documented non-identifiable pair; duplicate
    pair → naive isomorphism FAILS via degenerate-only terminal states
    (8 ≠ 4), degenerate quotient REPAIRS it (4 = 4, the function's
    affine pieces). C1 refined to **C1′** (see H001): correspondence
    group {gauge ∪ negation-complement ∪ free-parameter moves} +
    degenerate quotient; unconditional terminal fingerprint (sound, not
    complete — |x₁| vs −|x₁| bound recorded).
  * C1's risk (ii) removed; risk (iii) identified, bounded, and now
    INSTANTIATED with the repair verified; risk (i) resolved empirically
    in the shallow case. Prop 8.2 upgraded to the unconditional
    full-dim-witnessed fingerprint (M003 target: Theorem T-FP).
  * Front B: weight-level compression is lossy across the board;
    losslessness lives at the byte/coding layer (compression) or the
    execution level (FlashAttention, speculative decoding) — the exact
    function-level representation gap our programme targets is confirmed
    from the compression side too. Russell ICLR 2025 (lossless
    functional-equivalence-preserving compression heuristics, −70%/−60%)
    flagged for firsthand verification.
  * exp-005 designed, pre-registered (README: P-F, P-K, P-A, P-R with
    M003 hand-derivations), implemented, run (exact arithmetic).
  * M003 written (math/notes/M003-terminal-fingerprint-and-correspondences.md):
    Theorem T-FP (unconditional terminal fingerprint; thin-face lesson
    L1; junk-only-in-degeneracy lesson L2), Lemma N1 (negation-complement,
    iff: function-equality conditions = diagram-correspondence
    conditions), DUPE, D1′, D1″, KM lemmas, the |x₁| soundness bound,
    and C1′ formulated at two granularity levels (Level 1 fingerprint
    proved; Level 2 joint-labeled correspondence = open formulation
    problem, precisely stated).
- Outcome (continued):
  * exp-005 **ALL predictions confirmed exactly**: thin-face pair —
    naive terminal sets differ, fingerprints equal (T-FP witness
    definition works); KM trio — joint sets 8/6/4 pairwise different
    (bit-indexed structure is parameterization garbage) while terminal
    sets and full-dim edge structures are IDENTICAL (KM Lemma 3.4
    holds; killed-full-dim-combo edge survives via the complementary
    bit); |x₁| vs −|x₁| — different functions, equal fingerprints
    (sound-not-complete bound instantiated), joint assignments differ
    (Level 2 strictly more informative); twins/dupes fingerprints
    re-confirmed equal (5 = 5, 4 = 4).
  * C1′-shallow now needs exactly one thing for theorem-grade status:
    the classification anchor — VERIFY-003 (Ramakrishnan Thm 1–4
    firsthand + box-handling audit).
  * VERIFY-003 executed firsthand: fetched both papers in full
    (2604.14037v2, 2605.03601v2), extracted and verified every
    load-bearing statement verbatim; cross-checked the twins and dupe
    pairs against Theorem 3/Corollary 18 independently
    (`knowledge/litnotes/VERIFY-003-c1-anchors.md`).
  * M003 updated to Theorem 4.1 + Lemmas N1′, CA; H001/STATE updated.
- Outcome (final):
  * **VERIFY-003 decisive**: Ramakrishnan's complete classification
    (Thm 1–4) matches our generator list one-for-one — the GLOBAL
    shallow same-function relation = gauge ∪ {DUPE, KM, CA} ∪
    σ(x)−σ(−x); his minimal form is computable (his §6 code);
    Grillo–Montúfar: generic-regime fibers are pure gauge on open
    sets for EVERY architecture nᵢ ≥ 2 (Thms 4.11/4.13 — deep
    counterpart), their cancellation-free/LRA conditions confirm the
    kink-propagation family for deep Level-2, and their normal form
    is existential (no packaged algorithm) — T-FP's
    unconditional+effective position is honest and distinct.
  * C1′-shallow-global: THEOREM-GRADE on the ∼-part and on pure
    negation pairs. Remaining: the FACTORING LEMMA (case-2
    difference-nets ⟹ direct-move connectivity — the single remaining
    gap) and BOX-COMPLETENESS (his classification is global-only).
- Remaining for cycle closure (superseded 2026-11-16 later — see next
  block: the Factoring Lemma is now REFUTED; exp-006 reframed and run).

### Session 2026-11-16 (cont.) — Factoring Lemma RESOLVED (refuted); C1″-shallow proved

- Hand discovery: a fixed-width rigidity counterexample — the E-pair
  θ₁/θ₂ ∈ Ω(2,3,1), both computing x₁+σ(x₂) via σ(x)−σ(−x)=x
  cancellations at DIFFERENT hyperplanes ({x₁=0} vs {x₁+x₂=0}).
  Rigidity: orbit(θ₁) under {G1, DUPE, KM, CA, N1′} at width 3 equals
  its gauge orbit (products v_i a_i = {(1,0),(1,0),(0,1)} admit no
  nonempty zero-sum subset; no proportional pairs; no dead rows; so
  N1′/DUPE/KM/CA are never applicable) ⟹ the same-function pair is
  move-DISCONNECTED. THE FACTORING LEMMA IS FALSE (fixed width) —
  his Thm 3 case 2 governs the DIFFERENCE NET's class, not pair
  connectivity. Two sign slips during hand derivation were caught
  before the run (recorded in the README's falsification section).
- exp-006 pre-registered THEN run
  (`experiments/exp-006-factoring-rigidity/{README,analysis}.md` +
  `results/results.json`): **ALL 7 predictions confirmed exactly** —
  same function (θ₁ = θ₂ = reference, exact sampling; difference net
  ≡ 0 on B, already-reduced paired form, hand-checked), non-gauge both
  directions, FP equal ({((1,1),0), ((1,0),0)}; 2 = 2), naive
  terminal sets DIFFER via degenerate-only junk (θ₁-only {(2,0),(0,1)};
  θ₂-only {(2,2),(0,−1)}; shared junk {(2,1),(0,0)} — junk overlaps
  only PARTIALLY across parameterizations), QDADD star-isomorphism
  (1 level-1 state; full-dim edge targets = FP exactly), rigidity
  preconditions verified on both nets.
- Positive rescue + M003 revision: C1″ (direct abstract-graph
  canonicity) replaces the dead move-group formulation C1′.
  **C1″-shallow is now a THEOREM** (M003 Thm 4.2: a shallow QDADD is
  the single-source star onto FP — a T-FP corollary; any widths,
  box-equal functions, unconditional). M003 §4 fully rewritten (Thm
  4.1 relabeled as a sufficient-condition toolkit; new Thm 4.3
  (rigidity), Example 4.4 (the E-pair), the C1″-deep conjecture, and a
  varying-width-connectivity remark: the live-weight-profile
  obstruction dies under N1′-with-rescaling; open, remark-grade).
  H001/STATE updated.
- Remaining for cycle closure (updated): exp-007 (deep probes:
  twin-at-depth, swallowed-kink, box-completeness — the C1″-deep
  frontier); Russell ICLR 2025 firsthand verification; sources.md
  consolidation; E2/E3 probes.

### Session 2026-11-16 (cont. 2) — exp-007: unconditional C1″-deep REFUTED; the DADD's two-level semantics established

- Hand design (pre-registration): (A) the deep twin — the shallow-twin
  row structure transplanted onto a passthrough level 1 of a [2,2,3,1]
  net, with the N1 move applied at level 2 (v·A₂ = 0, C′ = v·b₂+C =
  −10): the layer-local N1 argument was hand-proved to transfer
  (terminal equality C′ − v·m = C is exact because v·A₂ = 0 kills the
  x-dependence of v·m). (B) the swallowed-kink family — [2,2,3,1]
  nets with duplicate level-2 rows (1,−1),(1,−1),(0,1), output
  W = (1,−1,1): all three compute σ(x₂) GLOBALLY (σ(u₁−u₂)−σ(u₁−u₂)
  cancels identically), so u₁ = x₁+δ is form-free (Remark 3.6's
  scenario: A₂[:,1] ≠ 0, D1″ inapplicable); δ ∈ {0, ½, 5} places the
  swallowed hyperplane inside B, inside B, outside B. Hand analysis
  predicted level-2 state counts 4/4/2 — i.e. a same-function pair
  with NON-isomorphic QDADDs — plus an in-box control (4↔4
  correspondence). (D) shallow cluster self-check grid (40 forms ×
  pairs × ±1 weights = 3280 nets).
- exp-007 run (pre-registered, exact): **Part A 7/7 CONFIRMED** — N1
  at depth closes level-by-level (level-1 states identical, level-2
  states negated, joints complemented, per-path dims identical,
  terminal sets equal). **Part B: the headline CONFIRMED —
  UNCONDITIONAL C1″-deep is FALSE** (same function globally; level-2
  states 4 vs 2, ALL full-dim-reachable; full-dim paths 13 vs 3; the
  in-box control holds: state keys biject, full-dim paths 13=13). The
  failure mechanism is the BOX-REGIME change (swallowed hyperplane
  exiting B forces a bit, collapsing the level-1 pattern structure),
  NOT the kink move. **P-B5 recorded as a pre-registration MISS in
  its naive reading** (naive terminal sets 9/9/2 — junk with ±½
  constants in the δ=½ net, and the δ=5 naive set equals its
  fingerprint exactly; hand analysis had covered only full-dim
  paths); the intended claim (fingerprints equal, matching the
  shallow reference FP of σ(x₂)) is CONFIRMED. **Part D: 2013
  verified same-function-on-B pairs — 0 fingerprint violations
  (T-FP machinery self-check at scale), 28/28 naive differences
  degenerate-only, 3568 FP-equal cross-function pairs (the soundness
  bound is COMMON).**
- Implementation honesty: the first Part-D run had a signature bug
  (rp.forward returns (output, pre-activations); the clustering
  grouped by internals) — caught via the bucket structure (2850
  near-singleton buckets), diagnosed, fixed to output-only, re-run;
  then 1209 of 3222 same-signature pairs FAILED dense verification —
  the 49-point grid misses the corner {x₁+x₂>3} ∩ B entirely (max
  grid sum 20/7 < 3), so all σ(x₁+x₂−3)-driven nets collide with
  genuinely-zero nets. The dense exact re-verification caught every
  collision; no claim rests on the pre-filter. Recorded in
  analysis.md as a methodological note.
- Theory updates: M003 Example 4.5 (the family + control + junk
  facts); deep-frontier section rewritten: T-FP is depth-unconditional
  (proof never used shallowness; Ex 4.5 is the depth-2 instance) —
  **the DADD's TWO-LEVEL SEMANTICS: terminals function-canonical at
  every depth, intermediates move-class-canonical only (traces of the
  parameterization's internal computation)**; C1″-deep-cond (refined
  conditional conjecture): kink-visibility/cancellation-free
  conditions are LOAD-BEARING (they exclude the Ex 4.5 mechanism a
  priori), not decoration. H001/STATE updated (finding 9).
- What changed in our understanding: the programme's honest claim at
  depth is no longer "the QDADD canonizes the function" but "the
  terminal level canonizes the function (unconditional), and the
  intermediate levels canonize the computation (modulo the move
  class)". For interpretability this is arguably the right semantics;
  for canonical-form purposes only the terminal level is
  function-canonical without conditions. The E-pair lesson ("seek
  direct correspondences, not move-chains") is now known to be
  incomplete at depth: conditions matter there.
- Remaining for cycle closure (updated): C1″-deep-cond formalization +
  cancellation-free deep-pair falsification probe (exp-008);
  box-completeness of the parameter-space move list (a shallow
  canonical-form algorithm would settle it constructively — E4
  candidate); Russell ICLR 2025 firsthand verification; sources.md
  consolidation; E2/E3 probes.

### Session 2026-11-16 (cont. 3) — exp-008 + the conditional deep canonicity theorems (C1″-deep arc closed)

- Interface discovery (hand, then proved): under a BBM-Def-3 gauge
  element at hidden level h (permutation + STRICTLY POSITIVE
  rescalings — negations are NOT ReLU gauge: σ(λu) = λσ(u) only for
  λ > 0), the level-(h+1) masked forms satisfy
  W′·diag(φ(s))·M′ = W·diag(s)·M LITERALLY — the λ's cancel between
  the compensated consumer column and the rescaled producer row, and
  the permutation un-permutes between the column index and the bit
  index. Hence the deep QDADD is gauge-invariant with a sharp
  structure: levels ABOVE the gauged one have literally equal state
  keys; the gauged level renames; regions identical; terminals
  literally equal. Recorded as M003 Lemma 4.6 (proof: level
  induction on the interface identity).
- Composition with the firsthand-verified external identifiability
  results: **Corollary 4.7 (C1″-deep-P)** — same widths + box-adapted
  BBM conditions P + same function on B ⟹ QDADDs isomorphic with
  equal terminal values (via BBM Thm 7); **Corollary 4.8
  (C1″-deep-generic)** — identifiable-regime version (via GM
  Thms 4.10/4.13). **Remark 4.9 (coherence)**: Example 4.5's
  refutation family violates P.a (widening widths), P.c and GM
  cancellation-freeness (duplicate-row swallowed kink) — the
  conditional theorems and the unconditional counterexample are
  consistent; the conditions are exactly what excises the
  counterexample stratum. The C1″-deep arc is now complete in its
  strong form: unconditional REFUTED + conditional PROVED +
  weakest-condition question open.
- exp-008 pre-registered then run ([2,3,2,1]; level-1 gauge
  λ = (2,3,½), φ = swap(1,2); compound level-2 gauge λ = (3,¼)):
  ALL predictions confirmed — level-2 keys literally equal 7 = 7
  under the level-1 gauge, renamed exactly as expected under the
  level-2 gauge, 14 = 14 full patterns with identical
  dims/keys/terminals, terminal keys literally equal (naive sets
  10 = 10 = 10, degenerate junk included), fingerprints equal. Honest
  note: the FIRST run failed P-1 (function equality) — malformed net
  literals (fraction pairs written as plain tuples inside row
  constructors became integer rows); the pre-registered check caught
  the construction error immediately; fixed and re-run clean. The
  failure was a typo, not the lemma (a two-line algebraic identity).
- Records: M003 (Lemma 4.6, Cor 4.7, Cor 4.8, Remark 4.9, §5,
  header), H001, STATE (finding 10), this log — all updated.
- Remaining for cycle closure (updated): weakest-condition probe
  (exp-009 candidate: cancellation-free same-function deep-pair
  search; is regime-preservation alone sufficient?); box-completeness
  of the parameter-space move list (shallow canonical-form algorithm
  — E4 candidate); Russell ICLR 2025 firsthand verification;
  sources.md consolidation; E2/E3 probes.

### Session 2026-11-16 (cont. 4) — Russell ICLR 2025 verified firsthand (Front B flag closed)

- The queued Front B verification is done (VERIFY-004 litnote). No
  arXiv version exists; the proceedings PDF is content-type-blocked
  and OpenReview bot-gated from this environment — the abstract was
  verified via TWO independent reproductions (mlanthology,
  connectedresearchers) cross-checked against proceedings-search
  fragments, all word-for-word consistent. Verified: the objects are
  neural representations OF BOOLEAN NETWORKS; the NP-hardness of
  lossless optimization is asserted as a PREMISE (uncited in the
  abstract); reductions are "UP TO" 70%/60% vs an unnamed
  "state-of-the-art" in that setting; 34.3×/5.9× are optimization-TIME
  speedups. Body-level status (citation for the premise, baselines,
  equivalence certification) recorded as access-limited, honestly.
- Consequences: the B-21 inference stands with sharpened premises
  (practical exactness = structural edits with local guarantees in
  the discrete setting — same shape as our programme, different
  domain); the 70%/60% numbers carry NO evidence about
  continuous-domain trained-ReLU compression (in-house evidence there
  remains exp-002b's dead-branch cap); map.md and B-21 updated with
  verified qualifiers. No existing claim needed correction.
- Remaining for cycle closure (updated): weakest-condition probe
  (exp-009 candidate); box-completeness / shallow canonical-form
  algorithm (E4 candidate); sources.md consolidation (now incl.
  VERIFY-004); E2/E3 probes.
- sources.md consolidated (same session, cont.): nine load-bearing
  sources with precise claim locations and a status legend
  (verified-verbatim / verified-abstract / scan-level) + a scan-level
  index by front with litnote pointers. During consolidation, Lee
  (arXiv:2610.11313) was upgraded to firsthand-verified: abstract
  fetched from arXiv directly, verbatim — every element of the B-21
  record confirmed (NP-hardness for every fixed d ≥ 1, m ≥ 1,
  1 ≤ p < ∞; the rational-target conditions; the 3-SAT gap 0 vs
  ≥ d+2; TPAMI 48(11) 2026, DOI 10.1109/TPAMI.2026.3711513) plus
  the proof mechanism recorded (polyhedral frustum functions +
  L^p-density of box-frustum combinations). sources.md is now the
  canonical bibliography index; STATE finding 12.
- Remaining for cycle closure (updated): weakest-condition probe
  (exp-009 candidate); box-completeness / shallow canonical-form
  algorithm (E4 candidate); E2/E3 probes (E3's GM engagement advanced
  via Cor 4.8; remaining E3 piece = the non-generic/box-restricted
  stratum, with Example 4.5 as the first specimen).

- exp-009 (same session, cont.): the weakest-condition probe EXECUTED
  and the item RESOLVED in its testable form. Pre-registered with
  full hand derivations (the w-family N(w,δ) generalizing Example
  4.5's u₁ = x₁+δ to u₁ = w·x₁+δ; the |w| > 3/2 corner-clipping law
  derived before the run; one pre-run correction from a direct
  probe: dupe-row t₁ ≠ t₂ paths are degenerate LINES — bit-0
  constraints are closed — not empty; exp-007's "degenerate-path
  junk" was right). Run (exact, 7 nets, 21 function pairs): 7/7
  core predictions confirmed. HEADLINES: (a) NON-NECESSITY —
  N(1,0), N(2,0), N(−1,0) correspond index-wise (identical full-dim
  path index sets, 13 = 13 = 13) despite all violating BBM P.a/P.c
  and GM cancellation-freeness: the Cor 4.7/4.8 conditions are
  sufficient and load-bearing (Ex 4.5) but NOT necessary; the
  non-generic stratum is heterogeneous; (b) unit-level
  regime-preservation REFUTED as the right condition — N(1,5) vs
  N(2,5): identical unit-level box-regimes (forced bit,
  box-external hyperplanes) yet non-isomorphic QDADDs (3 vs 4
  full-dim paths); the difference lives at the level-2 masked joint
  {wx₁−x₂+5 ≥ 0}, which clips {x₂ ≥ 0} ∩ B iff |w| > 3/2 — the
  operative geometry is JOINT-level (masked-form), not unit-level;
  (c) the fiber of σ(x₂) contains ≥ 3 pairwise-non-isomorphic
  QDADD classes sharing one fingerprint — the deep QDADD REFINES the
  function quantitatively (interpretability asset). Honest
  bookkeeping: one naive-size prediction MISS (δ=5 jump is 2 → 4,
  not 2 → 6 — the t₃ = 0 junk variants are empty because the junk
  line meets {x₂ = 0} at x₁ = −5/w ∉ B); one first-run bug (malformed
  shallow reference net — caught because all seven fingerprints
  were visibly equal while the comparison returned false — fixed
  and re-run green). M003 Remark 4.10 + §5 status/open-questions
  updated; STATE finding 13; H001 updated. Artifacts:
  experiments/exp-009-wfamily-non-necessity/.
- exp-010 design derived by hand (same session, recorded in M003
  §5 open-2 + STATE next-actions): the reducing moves {D1, D1′,
  DUPE, KM} are NOT confluent on same-function-on-B classes — the
  x₁-witness (irreducible in-box pair σ(x₁)−σ(−x₁) vs irreducible
  width-1 external form −σ(3−x₁)+3, same function on B, no
  reducing move connects them; N1′ inapplicable — every subset
  flip changes f by a non-constant term). Box-completeness
  therefore needs NEW width-changing box-relators; two derived:
  pair-externalization σ(u)−σ(−u)+C ↦_B σ(u+α)+(C−α) and the corner
  relator σ(u+α)−σ(−u) ↦_B σ(u)+α (hand-verified on B). exp-010 =
  canonical-form algorithm (reduce → externalize → normalize →
  sort) tested against the exp-007 Part D ground truth (3280 nets,
  2013 verified same-function-on-B pairs must reach identical
  canonical forms). Queued as next action 1.
- Remaining for cycle closure (updated): exp-010 canonical-form
  algorithm vs Part D ground truth (E4 candidate); the joint-level
  condition for the non-generic deep stratum (post-exp-009
  frontier); E2/E3 probes (E3's non-generic stratum now has its
  first quantitative map — the |w| > 3/2 threshold).
- exp-010 (same session, cont.): THE SHALLOW CANONICAL FORM ON B —
  the programme's first completed E4 deliverable, recorded as NEW
  THEORY NOTE M004. Pre-registered with the full construction
  derived by hand (canonical PWL decomposition: box trichotomy,
  primitive normalization, jump formula Jⱼ = wⱼ|λⱼ| with σ(−t) =
  σ(t) − t handling λ<0 units, hyperplane grouping, residual
  affine fit at 3 exact points; canonical form = one primitive
  σ-unit per functional kink + one canonical external affine unit
  σ(g·x + 2‖g‖₁+1)). Run on the full exp-007 Part D ground truth
  (3280 width-2 nets): core predictions ALL confirmed — Claim K
  both directions (2639 keys = 2639 canonical forms = 2639
  functions; within-key 2076/2076 sampled-equal; 1206 signature-
  collision pairs key-different, 0 violations; 2016 verified pairs
  key-equal, 0 Part D sampling artifacts; no key class spans two
  signature buckets); the E-PAIR θ₁ ≡ θ₂ canonicalized IDENTICALLY
  to {σ(x₂), σ(x₁+3)}, C=−3 (exp-006's rigidity pair unified at
  the function level — reconciled with M003 Thm 4.3: rigidity is
  a fixed-width move-graph fact, not a function-level one); the
  x₁-family (4 parameterizations incl. the right-external
  direction-flip) all ↦ {σ(x₁+3)}, C=−3. E4 accounting: function
  identity on B becomes exact and cheap (canonical key: 0
  collisions, O(width) exact ops + 3 forward evals vs the 49-pt
  signature's 1206 collisions on the same grid); storage: class
  representatives (zero class: 112 nets ↦ one empty form).
  HONEST ERRATUM: the pre-registered minimality lemma was WRONG —
  the run showed canonical width 3 from width-2 nets (1388/2639
  classes); mechanism = λ<0 affine remainders (a flipped kink unit
  doubles as the affine carrier); corrected MID-EXPERIMENT via
  orientation absorption (flip subset S with Σ_S Jᵢaᵢ = −g,
  C = c + Σ_S Jᵢβᵢ), re-verified: minimized widths {0: 3, 1: 236,
  2: 2400} (no class exceeds grid width; 1476 classes shrunk;
  3280/3280 minimized ≡ originals; hand-instances σ(x₁)+3−x₁ ↦
  {σ(−x₁)}, C=3 and {σ(x₁),σ(−x₂)} ↦ itself exact). M004 records:
  Thm 1 (canonical decomposition, ⟺), Thm 2 (exact minimal width
  = #functional + [g ∉ flip-span], corrected), Cor 3 (E-pair),
  Cor 4 (x₁-witness), the shallow/deep asymmetry framing (shallow
  nets HAVE a function-determined canonical parameter form; deep
  nets do not (M003 Ex 4.5, exp-009's ≥3 QDADD classes) — the DADD
  program measures the distance from the shallow ideal). Also
  flagged+superseded: the earlier hand-derived "corner relator
  σ(u+α)−σ(−u) ↦_B σ(u)+α" (wrong: u+α−σ(−u) = 2u+α−σ(u)) from
  the pre-exp-010 stub. M003 §5 open-2 marked resolved at the
  function level (move-chain completeness = exp-011 queued); STATE
  finding 14 + phase + next-actions refreshed.
- Remaining for cycle closure (updated): exp-011 move-chains
  (box-completeness closure); the joint-level condition for the
  non-generic deep stratum; E2/E3 probes; optional d > 2
  verification of M004.

## Session 6 (2026-11-16, continued) — exp-011: box-completeness SETTLED

- Read STATE.md + git log (clean at 8191c52); queue top = exp-011.
- Designed + pre-registered exp-011 (move-chain extraction →
  box-completeness) BEFORE any run: two new box-relators proved
  sound (OR: orientation flip u ↦ −u with affine-channel
  compensation w·u via σ(u) = σ(−u) + u; RAₖ: affine-channel
  re-anchoring, subsuming CA/N1′/D1′); the 8-phase deterministic
  extractor (KM → D1 → RAₖ → G1 → DUPE/KM → OR → DUPE/KM → PERM,
  + minimized extension via exp-010's deterministic flip set);
  sharp census predictions; 11 hand chains derived in the README.
  THREE honest pre-run corrections recorded in the README itself
  (θ₂'s deterministic flip order [OR, OR, DUPE, KM, KM];
  flip_absorb's minimized chain [OR, PERM, OR]; OR census 2624 →
  2560 after noticing Phase 5 merges i=j rows before Phase 6).
  Two implementation bugs caught during design (before any run):
  Phase-3 no-op cases must re-tag affine rows as the carrier (else
  realize() duplicates the channel) and Phase 6 must collect flips
  as a form-located todo list (else mid-loop carrier deletion
  shifts indices).
- Run (5.9 s, exact Fractions, ZERO sampling anywhere — every
  check is an exact key comparison or bit-exact tuple equality):
  S-0 key-mirror 3280/3280; P-A all states of all chains ≡_B (0
  failures, both modes); P-B canonical endpoints bit-exact
  3280/3280; P-B′ minimized endpoints bit-exact 3280/3280; P-C
  all 11 hand chains match exactly (incl. all pre-run-corrected
  ones); P-D D1 656 ✓ DUPE 192 ✓ RAₖ 328 ✓ G1 0 ✓, max chain
  length 4 (≤ 7 predicted); P-E 2076 same-key pairs (95
  multi-member classes, capped 30/class) replayed as concatenated
  chains end-to-end, 0 failures; E-pair composite 9-move θ₁→θ₂
  chain, all states ≡_B, endpoint parameter-bit-exact.
- Census MISSES (honest record, the programme's third
  prediction-miss class after exp-009's jump size and exp-010's
  minimality lemma): OR 2528 vs 2560 and KM 288 vs 64 — BOTH
  diagnosed as pre-registration bookkeeping errors, not code
  errors: opposite-sign i=j −t pairs cancel at the Phase-5 merge
  before any flip exists to emit (per −t form: 39×4 + 2 = 158
  flips; 16×158 = 2528 ✓); every DUPE merge zeroes+KMs the second
  row and zero-sum merges zero both (i=j crossing 192 + antipodal
  96 = 288 ✓). Bonus cross-check: zero class 112 = 64 (i=j
  opposite-sign crossing) + 40 (dead-dead) + 8 (affine-opposite).
- NEW THEORY (M004 §5): Lemma 5.1 (RAₖ), Lemma 5.2 (OR), THEOREM 3
  (box-completeness, shallow, ALL widths: M = {G1, DUPE, KM±, D1±,
  RAₖ, OR} is complete for same-function-on-B; proof: extractor
  chains + M004 Thm 1 + per-move invertibility). M003 §5 open-2
  fully CLOSED (the earlier list was NOT complete — the x₁-witness
  needs OR, re-anchoring needs RAₖ); the exp-006/M003-Thm-4.3
  rigidity reconciled CONSTRUCTIVELY (the E-pair is a 9-move
  box-chain through width 4: rigidity was a fixed-width-3,
  global-soundness fact — both truths stand). E4 addendum: chains
  are certificates (same-function claims checkable by exact move
  replay; O(W log W) extraction; zero collisions).
- STATE finding 15 + phase + next-actions (shallow arc now FULLY
  delivered: T-FP, C1″-shallow, canonical form, minimal width,
  box-completeness); remaining frontier: the deep arc
  (joint-level condition) + E2/E3 probes + optional d>2.
- Remaining for cycle closure (updated): the joint-level condition
  for the non-generic deep stratum; E2 exact-region DAG probe; E3
  non-generic mapping; optional d > 2 mechanical verification.

## Session 6 (2026-11-16, continued) — exp-012: the QDADD PHASE DIAGRAM (deep frontier answered at family scale)

- After exp-011 (box-completeness, pushed at 88b236a), moved
  immediately to the STATE next-actions item 1: the joint-level
  condition for the non-generic deep stratum. Decision: instead of
  one more specimen pair, derive the COMPLETE class map of the
  w-family over the ENTIRE (w,δ) plane — the family computes σ(x₂)
  everywhere (the dupe output-cancellation never reads u₁), so the
  plane is one fiber; the map makes the "condition" quantitative:
  correspondence ⟺ same cell of the wall arrangement.
- Hand derivation (recorded in the README BEFORE the run): level-1
  feasibility by |δ| vs 2|w| (with the w=0 axis: u₁ ≡ δ constant;
  δ=0: BOTH s₁ sides cover B — a double-cover); masked forms
  m₁ = m₂ = (s₁w,−s₂)x + s₁δ FORGET (w,δ) at s₁=0 (the silent
  side is uniform); per-pattern FD analysis by the VERTEX METHOD
  (internal vertical line: the (−δ/w, 2) vertex gives φ = 2 > 0 —
  cut always; external/axis: the corner condition δ < 2+2|w|, on
  the axis via m₁ = δ−x₂ and the cut {x₂ = δ}); terminal
  uniformity mechanism: on every FD path either t₁ = t₂ (dupe rows)
  or m₁ ≡ 0, so T = t₃(0,s₂)x — classes differ ONLY in feasibility
  grades. Result: 5 classes (C_I 4/13/(2,2,1,8) on the cone; C_IIa
  2/4/(2,2) incl. the δ=2|w| wall AND the axis segment 0<δ<2;
  C_IIb 2/3/(1,2) incl. the corner-touch wall; C_III 2/9/(1,8) on
  the whole silent side + axis δ<0; C_0 4/18/(1,8,1,8) at the
  origin). One honest pre-run ERRATUM recorded in the README: my
  first w=0 sketch said 1 FD path at (1,1) — WRONG: the masked
  BIAS s₁δ survives w=0, m₁ = δ−x₂, the axis segment 0<δ<2 has the
  {x₂=δ} cut and sits in C_IIa (the level-2 row reads the level-1
  bias even when the level-1 weight is zero).
- Run (4.8 s, exact): ALL predictions confirmed with ZERO misses —
  the programme's first fully-clean pre-registration (against the
  honest miss history: exp-009 naive-size, exp-010 minimality
  lemma, exp-011 census×2). P-1: 187/187 grid points (every cell,
  all 4 wall types, axis, origin) match the hand map EXACTLY; P-2:
  120 within-class pairs correspond INDEX-WISE (equal FD path
  sets, dims, terminals) — including cross-mechanism pairs
  (N(0,1) ≅ N(2,5): degenerate axis cut ≅ corner triangle) and
  far-spread silent-side pairs; P-3: the (states, paths, grading)
  signature determines the class (5 distinct signatures); P-4: all
  187 compute σ(x₂); P-5: all 187 fingerprints = {0-map, x₂-map};
  P-6 (report-only): naive terminal sizes are NOT class functions
  (C_III and C_IIa each show {4,9}) — the FD quotient is exactly
  what makes the phase diagram well-defined (4th structural
  confirmation of the quotient design).
- NEW THEORY (M005): Theorem 1 (the phase diagram, PROVED by the
  case analysis; mechanically confirmed at 187 points covering
  every regime type); Cor 1.1 (the fiber realizes EXACTLY 5
  classes — exp-009's "≥3" upgraded; specimens placed: δ=0 members
  C_I, N(1,5)/N(−1,5)/N(3/2,5) C_IIb, N(2,5) C_IIa); Cor 1.2 (NO
  function-level class determinant at depth: one function, one
  fingerprint, 5 classes — the shallow/deep asymmetry sharpened:
  shallow = function determines canonical parameters (M004); deep =
  function determines ONLY the fingerprint, the class is a
  parameter-level constructible observable); Prop 2
  (grade-profile correspondence, depth 2 — near-definitional by
  design, its value is LOCALIZATION: correspondence reduces to
  joint feasibility grades, not unit regimes, not geometry);
  Remark 3 (constructibility principle with ONE complete instance,
  honest scope: general-architecture walls + Prop 2's permutation
  generality remain open — flagged).
- M003 Remark 4.10 + §5 open-1 updated (ANSWERED at family scale);
  map.md positioning updated (shallow canonicity ours and complete;
  deep failure quantitative); STATE finding 16 + phase +
  next-actions (frontier shifts to: the general-architecture
  phase-diagram extension — a second family probe to stress the
  constructibility principle + permutation generality; E2/E3
  unchanged); H001 updated.
- Honest accounting: 2 of 2 experiments this session clean
  (exp-011: verification ALL-pass with 2 census prediction misses
  diagnosed+reconciled; exp-012: zero misses). Cost: exp-011 5.9s,
  exp-012 4.8s, both CPU-only exact arithmetic.

## Session 6 (2026-11-16, continued) — exp-013: the ν-family phase diagram + THE SIGNED-MATCHING GAP

- STATE next-actions item 1 executed: the second family probe,
  DESIGNED to stress the constructibility principle and the
  matching-generality of M005 Prop 2. The ν-family N(w,δ;ν)
  (level-2 dupe rows (1,−ν),(1,−ν),(0,1); f ≡ σ(x₂) for ALL ν —
  the w-family is the ν=1 slice).
- Hand derivation (README, BEFORE the run): the side-trichotomy
  lemma ({m ≥ 0} side FD ⟺ max_P m > 0; {m ≤ 0} side FD ⟺
  min_P m < 0) + vertex method over the (δ,ν) plane: 8 index-wise
  classes; TWO NEW WALL TYPES: the reader-sign wall ν=0 (m₁
  vanishes on the s₁=0 patterns → the dupe kink-line argument
  fails → the ZERO-FORM BLOOM: t₁≠t₂ paths become full-dim, the
  classes GAIN paths on the wall — C_I⁰ 15, C_III⁰ 12) and the
  tilted corner wall δ=2ν+2|w|; wall-type asymmetry (the sign
  wall splits the internal cone and silent side, not the
  external-δ regime). The designed gap-probe §4: C_III vs C_III′
  share a signature and correspond via the dupe-row
  BIT-COMPLEMENT at (0,1) — but NO unit matching can induce it
  (π₁ must fix (0,1); Hamming weight 1 ≠ 3), pre-registered as
  the expected finding.
- Run (11.9s, exact): ALL predictions confirmed, ZERO misses (the
  second fully-clean pre-registration in a row): P-1 408/408 at
  exact FD-path-INDEX granularity (stronger than exp-012's
  count-level checks); P-2 census exact at total AND per-slice
  granularity (100/25/75/28/76/52/13/39); P-3 240 within-class
  pairs 0 bad; P-4 the complement correspondence transports
  10/10 (FD sets, dims, terminals) AND the exhaustive negative
  check found 0/24 unit-matching transports per pair — THE GAP IS
  REAL; P-5 the only signature collision is the pre-registered
  pair; P-6/P-7 function + fingerprint uniform on all 408; P-8
  w-mirror 136/136; P-9 naive sizes {2,4,5,6,9,11,12} reported.
- NEW THEORY (M005 §6): Theorem 1′ (the second phase diagram,
  PROVED); **Prop 2′ — the correspondence condition CORRECTED:
  matchings must carry per-unit SIGN data**, Φ(s,t) =
  (π₁(ε₁⊕s), π₂(ε₂⊕t)); Prop 2 = the all-plus special case; the
  ν-case is strictly more general than an N1-type global
  form-negation too (the forms negate only ON THE FEASIBLE
  PATTERNS — the sign data lives in the correspondence, not in a
  parameter-level move): genuinely new correspondence structure.
  Remark 3 updated: two instances, three wall types (edge,
  corner, sign).
- M003 Remark 4.10 refined (signed matchings); STATE finding 17 +
  phase + next-actions (E2 promoted to item 1: the two diagrams
  give a controlled family of exact per-net counts with known
  wall structure — a new angle HR do not have: counts locally
  constant with algebraic walls; then the admissible-sign
  characterization for Prop 2′); cycles session 6.
- Honest accounting: 3 of 3 experiments this cycle clean at the
  verification level (exp-011: all verification passed, 2 census
  prediction misses diagnosed+reconciled; exp-012: zero misses;
  exp-013: zero misses). Costs: 5.9s + 4.8s + 11.9s, all
  CPU-only exact arithmetic.

## Session 7 (2026-11-16) — exp-014 structure-size probe and audit

- Added exact parent-local factorization paths=cells·2^z (M005 §7,
  Thm 2). All 2814 tested parents satisfy it; the planar arrangement
  bound is achieved at 7 cells. General-dimensional factorization is
  separate from the d=2 bound; no asymptotic experiment was performed.
- Geometric-cell graph counts connected open local-affinity components
  in int(B), possibly nonconvex. Equal affine labels glue on dimension
  1 intersections or dimension 2 double-covers. M005 supplies the
  two-direction argument; this is not a maximal-convex-region count.
- Original run: 895 nets, 14.4s exact CPU arithmetic; fiber 595/595
  has two function regions while FD paths span 3–18. R7/R1 zero-form
  parent rates 23/528 versus 117/506. These discrete cohorts do not
  satisfy Hanin–Rolnick's continuity assumptions.
- Preserved amendments and smoke failure: repeated forms defeat
  single-bit adjacency; C_0 exposed missing overlap gluing. Post-run
  audit rejected the draft's additional 'oppositely forced boundary
  bit' explanation: inactive masked rows have free bits. Proportional
  nonconstant parent boundaries also invalidate neighbor-only checks.
- Added executable post-run audit: seven analytically known fixtures
  pass, including a tent with disconnected equal-label regions; a
  deliberately wrong tent count is rejected. Net #48's global f=2
  certificate is algebraic (constant channel selected by output), not
  the earlier insufficient 25-point fit.
- Structure-size subprobe complete; broader E2 evaluation efficiency
  remains open. No new speed/storage improvement or absolute novelty
  is claimed. Continue admissible-sign analysis and E3; do not treat
  these intermediate results as completion of GOAL.md.
- Reproduction audit: reran all 895 nets (17.3s); EVERY non-timing
  result identical to the original JSON. Original timing data retained.

## Session 8 (2026-11-18) — exp-015: the admissible-sign census (ε characterization closed for the censused universe)

- Critic-protocol adopted (knowledge/CRITIC-PROTOCOL.md): independent
  self-contained critics, strong validation only, no manufactured
  issues, reports to audits/, verified first-hand before integration,
  flaws fixed immediately, no git for critics, ≥1 per new experiment.
  Four background launch attempts (2 original + 2 strict relaunches)
  ALL completed with no output — audits/ empty; foreground diagnostic
  pending (next session item). Nothing in the record depends on them.
- Two pre-run probe rounds (probe_smoke.py 48 OK/13 MISS;
  probe_smoke2.py 19 OK/6 MISS): all misses were hand-prediction
  errors (machinery never in doubt). Six pre-run registration
  corrections recorded: (1) bloom-freedom/forced-coset undercount →
  Thm ε-B with counts 6/12/16; (2) M-R admits ε₁=(0,1) (rows (1,0)
  don't read u₂); (3) axis C_IIa/C_IIb fold (box-positive u₁
  grade-inert); (4) the false "wall automorphism drop" refuted — law:
  same-table-class ⟹ adm_full = adm_fd; (5) U/C table-merge (unread
  vs constant u₁ → identical tables); (6) stratum member counts
  16/12/56/12 recomputed against the committed grid.
- Registered run (run_exp015.py): census over 429 nets (GRID 408 +
  AXIS 15 + MICRO 6), 24 table-classes, every ordered pair × both
  certificate levels (FULL = Prop 2′ literal; FD = FD-restricted) ×
  all (ε₁,ε₂,π₁,π₂). Run 1: census core PASS but the run's own
  key-uniformity check caught a GENUINE registration miss — the
  C_IIb-edge ν-split (correction 7: ν=0 δ-walls inherit sign-wall
  no-cut dupe forms; the ν=0 members form C_IIb-edge0, 3 members);
  two run-check implementation bugs also diagnosed (P-D empty-set
  equality; P-A overwrite aggregation). Run-1 output preserved
  (results/results-run1.json). Corrected re-run: ALL_PASS.
- Confirmed census: self-counts 2 (C_I-family, C_IIa, C_IIb incl.
  edge0/tilted/tilted-axis), 6 (C_III, C_III′), 8 (C_III⁰), 12
  (origin±), 16 (origin0), 4 (UC, R), 2 (ID), 1 (IL, X); complements
  C_III-int↔C_III′-int 6, C_III-edge↔C_III′-edge 6, origin+↔origin−
  12 with ε₂ always FORCED (e.g. (1,1,0)) and all viable π₂ free; FD
  level: all same-FD-class pairs merge; 28 mixed pairs fd>0 ∧ full=0
  (the certificate-vs-criterion separation — Prop 2′'s literal
  hypothesis is sufficient-not-necessary); zero ε₁≠0 over the whole
  GRID (Thm ε-A); 368/368 ε₂-sets are cosets with |F₀| ∈ {1,4}
  (Thm ε-B); raw/fdk2 states member-uniform with 96/96 extra wall
  states degenerate-only; reduction sound (member key-uniformity,
  non-representative point-pair spot checks, adm(U,C)=adm(U,U)).
- M005 §6.5 written: Thm ε-A (family ε₁-rigidity) PROVED; Thm ε-B
  (forced-coset law) PROVED; Thm 1″ (15 FULL strata; census-confirmed);
  Prop 2″-FD sound + complete within the universe + the separation
  corollary; the raw-state wall remark (one k2 per feasible pattern);
  Conjecture ε₁ (QDADD-invisibility) with mechanisms proved and the
  U/C-merge moral; Remark 3 updated (the open admissible-sign
  question CLOSED for the censused universe).
- STATE finding 19 + phase + next-actions (critic foreground attempt
  is item 1; E3 next); knowledge/CRITIC-PROTOCOL.md status note;
  scope unchanged: within the censused universe; general ε₁-necessity,
  depth > 2, other architectures all open. No GOAL.md success claim.

Session-8 post-commit errata (same day, self-caught during
critic-audit preparation — hand re-derivation of the new proof
texts plus probe_audit_self.py):
- E-1: M005 §6.5 Thm ε-A's written mechanism claimed T1 kills all
  ε₁≠0 candidates except internal-cone pairs — FALSE: mirror L0×L1
  pairs (ε₁=(1,0)/(1,1)) and same-side s₂-flips (incl. the
  complement pair at ε₁=(0,1)) PASS T1 and die at T2. Corrected:
  T1-survivor classification (three classes) + T2 slot-table
  mismatch mechanism; label downgraded to census-certified over
  the universe, general-parameter case analysis OPEN.
- E-2: M005 §6.5 Thm ε-B's FD-level F₀ "or output weight 0"
  disjunct alone is unsound (output-dead live rows have
  bit-dependent dims). Repaired: F₀ = dim-symmetric ∧
  terminal-invariant flips; all observed |F₀|=4 cosets are
  form-vanishing (mechanically confirmed). New testable prediction
  (QUESTION): an output-dead interior-cut row = a fourth
  invisibility mechanism, absent from the census universe.
- Both flaws are in WRITTEN MECHANISMS only; the census enumeration
  (the ground truth) already certified both theorem statements over
  the universe. Critic-mechanism diagnosis in the same session:
  subagent spawns work for small tasks (probe + medium probe
  succeeded) but silently die on long/multi-step audit tasks (5
  failed attempts incl. foreground); the chunked-critic workaround
  is prepared (audits/scratch-critic/brief-exp015.md) and launches
  next.

Session-8 critic-audit completion (same day): the exp-015 + M005
§6.5 audit ran via the CHUNKED mechanism (whole-task launches die
silently in this environment — 5/5 incl. foreground with a
file-based brief; trivial/medium probes prove spawning works).
Outcome (audits/critique-exp015-m005.md, chunks + outputs preserved
under audits/scratch-critic/): 7 chunk audits VERIFIED/PASS — A
fresh re-run + independent count recomputation (with a circularity
caveat honestly handled); B1 the mirror-pair T1/T2 mechanism (E-1);
B2m2 the F0 coset 8=2x4 with the bloom; B3 the correction-7 wall
tables; B5 ALL 576 census entries at both levels, zero mismatches;
C1c the Thm eps-A honest labeling + E-1 warrant; D record
discipline 5/5. One critic challenge (B2m "NOT-CONSISTENT") was
resolved as a CRITIC ERROR by first-hand machinery verification
(zero forms leave BOTH t-sides feasible — the form-vs-region
subtlety; B2m-resolution.md). One critic FINDING verified + fixed:
the README P-A count line had 16 numbers for 15 strata (duplicated
"3"); corrected to 100/25/75/16/12/56/9/3/8/40/12/10/3/30/9 = 408
and re-verified against the committed grid. Two chunks could not be
landed after retries (B4 origin derivation — independently covered
by B5's mechanical check; C1d E-2 definition statements — core
covered by B2m2, the output-dead sub-cases verified main-agent
side): recorded as coverage gaps. 0 outstanding FLAW; 1 QUESTION
carried forward (the E-2 fourth-mechanism prediction). STATE,
CRITIC-PROTOCOL.md and Next actions updated (E3 is now item 1);
critic whole-task launches deprecated; chunked mechanism is the
standing approach. git push still blocked (auth; see STATE).

## Session 9 (2026-11-18) — exp-016: the fourth-mechanism probe (the E-2 QUESTION answered: YES by design, NO in the fully-cutting class)

Design-and-probe cycle answering the QUESTION carried forward from
exp-015's erratum E-2. THREE honest falsification/correction
events, all preserved: (1) the round-1 hand model for the original
candidates D1/D1′ was FALSIFIED by the pre-run smoke probe
(probe-output-run1.txt) — three error classes: inactive-parent rows
are ZERO FORMS (σ kills their inputs) including LIVE rows (the
bloom at (0,0)); mixed-parent rows are forced-with-segment
DUPLICATES, not cuts; dropped constants (D3 row 2 = 2x1−x2+1) —
the machinery was right every time; (2) the first D5 design
(min-compensation mirror) was killed by my own re-derivation (the
corner argument: no parent can force the sign opposite to c_j
since every parent contains z_j = c_j points) — caught BEFORE
registration, redesigned as the constant-terminal compound; (3)
three post-run adjudication-CODE bugs (kill_stage off-by-one
stage semantics; P2 misreading eps2 for eps1; a 2-bit/3-bit zero
comparison) — the census and registered predictions were unchanged
across all three executions; all fixed and logged in README §9.
CORRECTED REGISTRATION round 2 (the frozen one): six nets —
D1/D1′/D2/D3 the round-1 candidates KEPT as machinery-verified
negative instances; D4 the redesigned PURE instance (always-active
u1 = x1+3 + dead-row bias −3 pulling the zero set into parent
interiors); D5 the compound instance (cut+bloom+mirror with
constant terminal, degenerate, flagged). The IMPOSSIBILITY hand
argument (Claim A: the pure mechanism is impossible in the
fully-cutting minimal class — corner argument for c_j ≠ 0
(airtight), boundary-segment + T3-corner for c_j = 0) registered
as CONJECTURE-GRADE with D1–D3 as negative witnesses and the
census-consistency check (all census nets have b2 = 0). REGISTERED
RUN: ALL SIX PREDICTIONS PASS (P1 self-counts (1,1)×4, (2,2) D4,
(4,4) D5 with exact admissible sets — the 4-tuple D5 set incl. the
((1,1),swap,00,id) map found by final hand enumeration;
P2 the D4 flip certified at both levels with identity parent-maps
only; P3 kill attribution SHAPE/T1/T2/T3 exactly as registered;
P4 coset law; P5 decoupling f(D1)=f(D2)=f(D3) + D1-vs-D1′
identical-tables-different-terms; P6 D1×D1′ killed ONLY at T3 —
exactly 2 T2-survivors per level, the first purely-terminal-killed
pair in the programme). Cross-validation transports()-vs-stage-
mirror PASS (3,968 checks, 0.10 s, exact Fractions). HEADLINES:
Q-E2 = YES (D4 realizes the fourth ε2-invisibility mechanism
PURELY — no bloom/dupe/forced compensation anywhere) and NO in
the fully-cutting minimal class (Claim A, conjecture-grade);
terminal keys pin parent orientation (D5's constant terminal
admits the swaps D1's distinct terminals reject); the certificate
stratifies WHERE equivalence breaks (T1/T2/T3/SHAPE). Records:
M005 §6.5 addendum (Claims A/B + corollaries), STATE finding 20 +
phase + next-actions (critic target = exp-016), map.md, this log.
git push still blocked (auth; retried at the commit checkpoint).

SESSION 9 ADDENDUM (same day) — the exp-016 critic audit + ERRATUM
E-3 (Claim A wording falsified by the adversarial search).

Chunked audit launched (A16 independent recount; B16 adversarial
Claim-A counterexample search; C16 record discipline). A16 LANDED:
VERIFIED first-hand (independent T1/T2/T3 re-implementation, no
transports() import — third agreeing implementation; four
load-bearing pairs exact). C16 LANDED: VERIFIED 7/7 (my own
mechanical check reproduced both cosmetic caption findings —
§9 elision, §7 Fraction-repr rendering; captions corrected to be
literally accurate). B16 failed SILENTLY three times (original +
two smaller relaunches — the do-the-search chunk type dies; the
re-run/review type lands). Per the exp-015 precedent the search
was executed MAIN-AGENT-SIDE (audits/scratch-critic/
exp016-B16-main.{py,md}, 630 unique designed candidates, classes
C1-C5, all in-class, exact arithmetic) with a small independent
re-run+review chunk to follow. OUTCOME — ERRATUM E-3: the search
REFUTED Claim A's registered headline sentence ("no eps2 flip is
T2-admissible unless form-vanishing at every parent or duplicate"):
the D1-pattern compound (bloom@(0,0) + forced-with-segment@mixed +
cut@(1,1)) admits the T2-passing flip ((0,0),(1,0),swap,id) — the
very passage Claim A's own step 2 verifies; machinery first-hand
check: stage T3, not in transports(). The claim's INTENDED content
survives and is now search-supported: 615 no-flip, 15 hits ALL the
D1-pattern compound, 0 PURE instances — the pure fourth mechanism
never occurs in the fully-cutting class; the compound occurs at T2
and reaches transport level only via terminal-constancy (D5).
Corrections applied under erratum discipline: exp-016 README §5
(Claim A corrected in place + E-3 note), analysis.md §1/§4, M005
§6.5 addendum, STATE finding 20(c). Registered P1–P6 verdicts
unaffected (the D1 flip's T2-passage/T3-kill is P6's own content).
The audit consolidation: audits/critique-exp016.md. This is the
programme's adversarial-search mechanism working as designed: a
conjecture-grade claim's wording was mechanically falsified the
same day it was registered, and the corrected boundary is sharper.

## Session 10 (2026-11-18) — exp-017: the tropical split sizes (E3/OQ4 settled at family scale; the census refined at exactly two QDADD-invisible walls)

Registration-and-probe cycle executing the E3/OQ4 plan designed in
the exp-017 DESIGN DRAFT (4f25ab1). The registration (README) was
corrected SIX times before the run — the honest trail: E-017-a..e
self-caught pre-probe during the machinery-convention audit
(definitional split P_R² vs pruned_hull; the piece-merge convention
inconsistency CIIa/CIII 5→4; the composition kinks of σ∘z₁ in Q_B
CI 2→3, CIIa 2→3, CIIb {1,2}; the ν=1 x₂-kink-cancellation splits
CIIa/CIIb P_B; P-D refined to P-D′ with the reader-sign witness
pair (1,3,0)/(1,3,−1/2)), and E-017-f PROBE-CAUGHT: the first
probe execution returned 18 FAILs out of 853 checks — ALL the ν=1
stratum — localizing that (i) E-017-d's "CI unaffected" claim was
wrong (the merging pair is P's B⁺-piece u₁ vs D⁺-piece
u₁+(1−ν)x₂ — I had compared σ(z₁)'s own form — and both pieces
live inside B throughout class CI: P_B(CI,ν=1) = 3) and (ii)
E-017-b's "P_R² = 4 for all classes" was wrong at ν=1 (the same
merge happens globally: P_R² = 3 in all four ν>0 classes; the CIII
box-vs-global gap drops 2→1). 835 other checks green (every
per-parent table, the six, all tilted walls, all ν=0 splits, all
cross-validations: per-parent LAW, f_B vs exp-014 analyze, FD vs
exp-013 EXPECTED_FD, f_B == f_R² == 2, certified-box-vs-small-box
on gap-0 classes). Corrected probe: ALL_PASS 853 checks (5.72 s);
both outputs preserved (probe-output-run1.txt, probe-output.txt).
MACHINERY: tropics.py — the exact core (subset cell counters with
the exp-014 conventions: closed constraints, distinct-nonzero-form
dedup, zero-form exclusion; union-find gluing by equal affine
forms with dim2d(consA+consB) ∈ {1,2}; the CERTIFIED big box
M = 2 + M0 + M2 from all pairwise kink-line intersections + axis
intercepts; per-parent pruned hulls via dim2d on the global
parent; exact Newton hull vertices). Masked forms computed
DIRECTLY from layer data (removing the machinery-state coverage
gap for always-active units like D4's u₁ — the big-box run needs
the far-side parents) and cross-ASSERTED equal to the
exp-007/002b machinery's sig2 on every state the machinery
provides. REGISTERED RUN (run_exp017.py, 28.3 s, exact, 408 grid +
six): ALL_TABLE_CHECKS_PASS — P-A: all 408 match §4.1 at every
full-dim parent (LAW + FD cross-checks green; an independent
re-verification of exp-013's P-1); P-B: all 408 match §4.2 with
every split rule; P-C: the six exact (D4's designed box-vs-global
gap 2-vs-4 confirmed); P-D′ ADJUDICATED: 15 reader-sign census
classes over the grid (exp-015 table_key), tropical signature
constant on 8, split on 7 — EVERY split exactly one of the two
registered mechanisms (reader-sign: the 56-member CIIb class has
3 signatures, the witness pair confirmed sharing its class with
Q_B 1-vs-2 — tropical-visible, QDADD-invisible; ν=1 cancellation:
P_B/P_R² splits in CI/CIIa/CIIb/CIII), 0 UNPREDICTED; P-E: f ≤
refinement ≤ FD in all 414 (refinement < FD strict everywhere;
f < refinement iff adjacent (P,Q)-cells with equal f-forms —
CI/CIo/CIm/CIIa strict, CIIb/CIII-family equal); P-F: every
pruned Newton polygon a point or segment (≤ 2 survivors of ≤ 8
monomials) — only the trivial factorization, no triangle ever.
Certified boxes M = 2..23 over the universe (the six: M ∈
{2,4,5,9}). HEADLINE: the tropical-size layer is a
strict refinement of the QDADD census at EXACTLY TWO strength
walls, both structurally invisible to sign tables — the census
reads combinatorics, not strengths; size-carrying representations
generically split census classes (M005 §7.5). Records: analysis.md,
M005 §7.5 addendum, STATE finding 21 + phase + in-flight +
next-actions (critic target = exp-017; E2 direction unblocked),
map.md, this log. git push still blocked (auth; retried at the
commit checkpoint).

Session 10 addendum — exp-017 CRITIC AUDIT (closed same session,
0 outstanding FLAW): five chunked fresh-context critics per
protocol. A17 (re-run + independent D4 recount): probe 853/0
ALL_PASS, run ALL_TABLE_CHECKS_PASS, six tuples byte-identical to
the committed run-output, D4 recount P_B=2/P_R2=4 — VERIFIED.
C17 (P-D' classifier review + independent census recomputation):
mechanisms exactly as registered, partition equal, strata pure —
VERIFIED. D17 (record discipline): three record-precision errors
found and fixed same day ("certified boxes M = 2..9" false — true
range 2..23 with 152/414 outside, origin: probe printed M only for
the in-range six; "75 family probe nets" -> 82; results.json
~650 KB not ~300 KB) across README/analysis/STATE/cycles/map —
none affects any prediction. E17 (adversarial machinery review +
exact sweep vs exp-014 + certificate stress at ~100x boxes):
conventions exact, certificate sound, n2-generic; ONE
out-of-family hard-code found (certified_box's u-line collection
`range(2)`, silently wrong for n1>=3 — concrete [2,3,1,1] instance
reproduced first-hand: M=2 -> P_B=1 vs true 2), fixed to
`range(net.sizes[1])` with the registered universe re-verified
byte-identical (probe 853/0, run ALL_TABLE_CHECKS_PASS, empty
results.json diff). B17 (neutral E-017-f re-derivation): chunk
family died 3/3 (the generate-and-derive type, matching the
exp-016 envelope) — executed main-agent-side (b17-out.md:
(a) P_B=3, P_R2=3; (b) P_B=1, P_R2=3) with a 1,726-check exact
verification script (b17v-check.py ALL_PASS), independently
CONFIRMED by the B17v2 re-run/review chunk. Envelope: re-run/
review 5/5 landed, generate-and-derive 0/3. Reports:
audits/critique-exp017.md; CRITIC-PROTOCOL status updated; STATE
in-flight/next-actions updated (E2 evaluation-efficiency now
first). git push retried at this checkpoint (auth still dead).

## Session 11 (2026-11-18) — exp-018: the E2 central result
- Designed and REGISTERED exp-018 (experiments/exp-018-exact-
  rep-efficiency/README.md): the exact-representation
  evaluation/storage efficiency experiment — the E2 direction now
  first in STATE next-actions. The three representations with
  registered cost models: NET (parameter circuit, dense ops =
  5n1+7n2, bytes = 16·#p+16), REGION (function-level: pieces +
  minimal wall lines + dense 2^W pattern table; ops = 5W+5;
  bytes = 16·3(P+W)+2^W+8), CELLS (computation-level: per-parent
  live forms + cells; ops = 5n1+5k_max+6; registered byte formula).
  Universe: 408 family + six. Hand-derived frozen tables §4.1-§4.4
  BEFORE any run; predictions P-A..P-F.
- The registration surprise (hand-derivation, pre-run): D1 ≡ D2 ≡ D3
  have the IDENTICAL function (exp-016's differences live in dead
  rows) — a built-in canonicalization test.
- Probe discipline worked AGAIN, catching two pre-run error classes:
  E-018-b (machinery: wall-constraint pairs built (bit1,bit0) but
  indexed by bit value — the pattern table was scrambled; the
  standing exp-017 bit/index warning applies) and E-018-a
  (registration: §4.3 claimed C(1,1)=2 universally; true iff ν>0 —
  z₁ = u₁−νu₂ > 0 forced for ν≤0; exp-017's frozen CIm table
  already had cells_full=1 at (1,1) and the registration failed to
  check it; 14 FAILs all bytes_cells, outputs preserved run1/run2).
  Probe run-3: ALL_PASS 447 checks (six full checks + 27 family
  representatives, all 16 class/stratum combos).
- Run: run-1 had one check-bug FAIL (the P-F magnitude check's hard
  bound 100 vs true median 99 — the registered claim is O(10²–10³),
  which 99 satisfies); run-2 passed all checks but crashed at the
  results.json dump (Fraction serialization — fixed); run-3:
  ALL_TABLE_CHECKS_PASS, 6,223 checks, 0 fails, 20.3 s, 414 nets,
  results.json 108 KiB.
- RESULT (finding 22, all registered predictions confirmed):
  P-A evaluation win 414/414 (REGION 10/15/5 vs NET 31/24; 1.6–4.8×);
  P-B storage 410/414 wins with the four losses exactly as
  registered (D1/D1p/D2/D4: function ≈ as complex as parameters);
  P-C canonicalization: 408-family → ONE object, D1≡D2≡D3
  byte-identical, 414 nets → 5 objects; P-D the three-way order
  function-level < computation-level < circuit (CELLS wins ops vs
  the circuit 414/414 but is the worst storage form); P-E all
  correctness gates (grid-exact routed evaluation on all 414 +
  big-box grids for the six; f_B cross-asserts); P-F conversion
  median 99 dim2d calls / 45 ms per net (one-time, honest).
- analysis.md F-1..F-6: the wall-minimality proposition (minimal
  routing line set = the wall lines, necessity/sufficiency
  argument, machine-checked via total pattern tables) and the
  conjecture-grade OQ6 thread (#walls as a lower bound on distinct
  query lines of any decision structure for f). Pilot-001's
  negative result refined, not contradicted: the minimal form
  loses ONLY where the function is as complex as the parameters.
- STATE: finding 22 + phase + in-flight + next-actions (audit
  exp-018 first, then d>2 ×3 threads, OQ6 sharpening new); map.md
  E2 entry updated (the question ANSWERED at censused-universe
  scale); STATE done-this-cycle.
- NEXT: chunked critic audit of exp-018 (re-run/review chunks
  only per the envelope; targets incl. adversarial review of the
  op/byte models for hidden anti-NET bias). git push retry at this
  checkpoint.
- Audit chunk record (E18): the mathematics-review chunk died
  silently 2/2 (ses_e10856262ffe…, ses_e1081d82affe…) — first
  observed deaths of the REVIEW type (previously only
  generate-and-derive died, 0/3 in exp-016/017). Executed
  main-agent-side per the B17 precedent (audits/scratch-critic/
  e18-report-main.md): A NECESSITY sound with a routine repair
  (choose the face point off the finitely many line crossings);
  B SUFFICIENCY sound with the vertex-fan repair (every boundary
  point of a piece lies on a wall line); C tie-correctness sound
  (tie→+ realized strictly in the adjacent + sector; continuity);
  D the OQ6 conjecture honestly labeled; E totality machine-checked
  as claimed. Both repairs added to analysis.md F-5 as
  audit-driven precision (conclusions/tables/verdicts unchanged).
  E18v2 confirmation chunk (re-run/review type) launched.
- Audit CLOSED (exp-018): 0 outstanding FLAW. A18/B18/C18/D18
  PASS first-try; E18 review-type chunk died 2/2 (first deaths of
  the type) → main-agent-side review (both F-5 gaps repairable,
  repairs applied as audit-driven precision) → E18v2 died →
  E18v3 minimal-prompt confirmation LANDED: CONFIRM. Envelope
  refined in CRITIC-PROTOCOL (review chunks: max 2 attempts, keep
  prompts SHORT, then main-agent-side + minimal confirmation).
  Consolidated: audits/critique-exp018.md. STATE next-actions
  re-ordered (d>2 threads now first). git push retried at this
  checkpoint (auth still dead).
## Session 12 (2026-11-18) — exp-019: the d=3 extension probe (M004 at d=3 verified; the certified-box certificate is provably different at d=3)

- Scope decision (STATE next-action 1, the d>2 threads): SPLIT
  into Part A (M004 at d=3 complete: KEY construction + Theorems
  1–2 mechanically verified, hand universe + systematic pool) and
  Part B (the d=3 core machinery: dim3d, masked forms/cells/
  gluing, tropical readouts, the 3D certified box). The systematic
  d=3 wall inventory is exp-020; REGION-at-d3 is exp-021 — both
  now UNBLOCKED (they reuse d3mach per the exp-017→018 precedent).
- Design (all hand-derived BEFORE any execution): the 3D
  certified-box theorem M = 2 + M0 + M2 with M0 = triple
  intersections + PAIRWISE LINE-FEET (proved by cases on the
  closest point of the cell's closure: interior 0 / 2-face foot
  ≤ M2 / 1-face line-foot / vertex triple); the designed necessity
  witness (planes x₁−x₃=0, x₁−(99/100)x₃=1: cell C′ lives at
  x₃ ≥ 100 while M2 = 100/99 ⟹ the 2D-style box provably misses
  it); the embedded-consistency tables (six ν-reps + six D-nets,
  registered d=2 values cited from exp-017 results.json + the
  fresh frozen d=2 certified-box addendum computed with FROZEN
  tropics.py before the run); G1 (genuinely-3D [3,2,2,1])
  hand-derived per-parent + glued (4,3,5,4) + M = 2; 15 Part-A
  hand groups; the derived pool-separation claim (integer-lattice
  kink argument) and the 40-net zero-class prediction.
- Registration corrections, honestly logged BEFORE the run:
  E-019-pre-1 = M004 Thm 2's DISPLAYED flip-span set sign-slipped
  vs the verified exp-010 code semantics (target −g) and M004's
  own proof text (Σ_flipped −Jᵢtᵢ) — fixed in M004 as E-M004-1
  (no result affected); E-019-pre-2 = two frozen-table display
  orders.
- Probe run-1: 5 FAILs — E-019-a (my G-coll-a hand key missed the
  primitive reduction: (2,0,0)β1 ↦ ((1,0,0),½), J = 2) + a
  probe-side comparison bug (empty canonical forms must compare
  to the key's constant c, not 0). Both fixed; probe run-2
  ALL_PASS 393 checks (1.8 s). Run-1 output preserved
  (probe-output-run1.txt).
- Run: RUN PASS 79 checks / 0 fails / 21.0 s, exact Fractions,
  no randomness. All 14 registered-prediction verdicts (P-A3 split
  into i–v) P-A1..P-B5 true. [D19 audit correction, 2026-11-18:
  this line originally said "15 prediction verdicts"; results.json
  has 14 verdict entries. Same audit: "26 hand nets" → 28 in
  STATE/analysis prose.]
  Pool: 3161 key classes == 3161 grid-signature classes (the
  derived d=3 separation CONFIRMED at scale); widths {0:40,
  1:160, 2:3040}; 820/820 within-key pairs grid-equal; zero class
  exactly the 40 predicted. 12 embedded nets reproduce EVERY
  registered d=2 readout. Witness numbers exact: M0 = 100, M2 =
  100/99, M = 10198/99; C′ ∧ {x₃ ≤ 99} infeasible.
- analysis.md: the FULL 3D certified-box proof (face-structure
  lemmas F2/F1/F0 with the measure/Baire covering argument, the
  case split, the strict-convexity foot arguments) + the
  necessity discussion (the first PROVED structural d=2↔d=3
  machinery difference) + the general-dimension pattern
  (remark-grade) + honest scope (no wall inventory, no storage
  claim, no paths/FD at d=3).
- STATE: finding 23 + phase + next-actions reordered (critic
  audit first, then exp-020/021 unblocked); map.md E2/E4 updated.
- NEXT: chunked critic audit of exp-019 (re-run/review envelope);
  then exp-020 (d=3 wall inventory) and exp-021 (REGION-at-d3).
  git push retried at this checkpoint (auth still dead).
- Audit CLOSED (exp-019, same day): 0 outstanding FLAW. A19
  re-run byte-identity (wall-clock lines only); B19 independent
  recompute (fresh evaluators + fresh KEY construction from the
  README spec, no d3mach/rp imports) 16/16 incl. second-grid
  (half-integer) canonical equality 3240/3240 and
  artifact-vs-artifact embedded tables, + chunk re-run
  confirmation; C19 NO BIAS (4 vectors + arithmetic identities
  re-derived); D19 records PASS with 3 real prose findings
  (15→14 verdicts, 26→28 hand nets, E-019-b list entry) all
  confirmed first-hand and fixed with logged notes; E19 proof
  review — (a)/(b)/(c) sound, (d) "by convexity" → accessibility
  lemma (Rockafellar 6.1), (e) witness point (100,0,100) is the
  closure's 1-face foot not an open-cell point → strict-cell
  repair with the verified interior point (20199/200, 0, 101),
  both applied per the F-5 precedent. ALL FIVE CHUNKS LANDED
  FIRST-ATTEMPT — the programme's first zero-death audit; the
  ≤ 12-line short-prompt discipline is corroborated (envelope
  note recorded in the critique report). B19 run-1 additionally
  caught an audit-side G1 closed-form slip (unactivated level-1
  outputs) — fixed and logged; the auditor audited.

## Session 13 (2026-11-18) — exp-020: the d=3 wall inventory (M005 §7.5 ANSWERED: NO new strength-wall type; corner walls move and split)

- Registration FROZEN before any run (commit 27ce43e): three
  parts — A (embedded ν-family, complete 408 sweep vs the
  registered exp-017 artifacts + fresh frozen-tropics addendum),
  B (tilted prism N₃ with the shadow-reduction lemma: d3mach ==
  frozen tropics on the STRETCHED box [−2,2]×[−4,4]; corner wall
  MOVED δ=2ν+2|w| → δ=4ν+2|w|), C (non-prism n₁=3 N₃ᶜ with the
  TWO-LEVEL corner structure: single-coordinate δ=2ν+2|w|,
  double-coordinate δ=4ν+2|w|; the genuinely-3D intermediate
  regime). 15 registered predictions; predicted negative result:
  no NEW strength-wall type.
- §0 correction log grew to six entries, all preserved:
  E-020-pre-1 (M formula corrected to include P/Q
  monomial-difference planes — collect_planes3 audit vs the
  frozen certified_box; calibrated 408/408 against registered M
  pre-freeze; the pencil-point proof M0 = |δ/w|), E-020-pre-2
  (P-B5 stratum bite-domain), E-020-1 (probe-caught: the external
  T-cell 0-term Q-law, Q_B(ext) = 4 + [any T-cell present]; W6's
  pass confirmed the mechanism), E-020-2 (probe f-spot slip),
  E-020-3 (bite-domain refinements + the MEASURABILITY
  formalization of P-A5/P-B4/P-C2: constancy within analytic
  keys, change-pairs cross key boundaries, coincidences allowed),
  E-020-4 (pre-run: E-020-3's δ=−2 direction word transposed —
  the silent side is uniform, the bite is on the RIGHT-neighbor
  pair; caught by operationalizing the bite claims as adjacency
  checks).
- Probe arc preserved (runs 1–5): import crash → 257/263 with 6
  FAILs → E-020-1/2 diagnosed via the W6 mechanism → 263/263 →
  ν<0 rows 278/278 → C_MAP regime rows 306/306 ALL_PASS. Costs
  measured (worst d=3 readout ≤ 1.4 s; full sweep ~5 min).
- Pre-run calibrations committed (calibrate_pred.py, ALL_PASS,
  output preserved): class field == cell_of 408/408; registered +
  fresh-addendum signature constancy within all 18 (class,
  ν-piece) keys (M excluded per the frozen §0 signature
  definition — first calibration attempt wrongly included M,
  diagnosed and rerun); registered w-mirror 136/136; the C5
  silent-global ν=1 split (glued stable, P_R² 4→3) — the d=2
  analog that put the ν=1 flag in every P-C2 regime key.
- REGISTERED RUN (run_exp020.py committed at 371f8ab BEFORE
  execution): **ALL_PASS — 6,071 checks, 0 fails, 952 nets
  (408+408+136), 260.6 s.** All 15 predictions PASS.
- Results: (i) NO new strength-wall type in any family — the two
  strength walls UNMOVED everywhere; (ii) embedded Part A: the
  (census class, ν-piece) partition is the EXACT signature
  partition (266 changes, 0 coincidences) — the d=2 analytic key
  structure transports to d=3 intact; (iii) Part B: shadow
  reduction 408/408 across two codebases; the moved wall EMPTIES
  the (CIIb, high) key (17 nonempty keys; 257 changes, 0
  coincidences); (iv) Part C: 27 regime keys, 91 changes all
  classified, exactly the 10 predicted between-key coincidences;
  the ν=1 wall is box-UNIFORM globally (P_R³ = 5 at ν=1 for ALL δ)
  but box-LOCAL at the B-layer (silent glued rows stable; the
  registered d=2 CIII rows show the identical pattern) — BOX
  GEOMETRY, NOT STRENGTH, DECIDES LOCAL WALL VISIBILITY
  (dimension-stable law); (v) M formula 952/952; (vi) mechanisms:
  Q_B(ν=0)=2 and P_B drop exactly 3 at ν=1 on all 7 internal
  rows; w↦−w conjugacy verified mechanically on the 9 witnesses.
- Records: finding 24; M005 §7.5bis; analysis.md; phase +
  next-actions updated (audit of exp-020 first, then exp-021
  REGION-at-d3).
- git push retried at this checkpoint: still auth-blocked (USER
  FIX outstanding: `gh auth login -h github.com`; not a research
  blocker).
- NEXT: chunked critic audit of exp-020; then exp-021.
- Audit CLOSED (exp-020, same day): 0 outstanding FLAW after
  repairs — see audits/critique-exp020.md. A20 re-run
  byte-identity (stdout + results.json modulo wall-clock/cost;
  committed artifacts restored git-clean; A20v chunk verified
  first-hand); B20 INDEPENDENT RECOMPUTE 3,785/0 — a fresh
  stdlib-only implementation (interval arithmetic, distinct-term
  gluing, frozen tables as pure ast data; no d3mach/tropics/
  probe imports) reproducing the full Part A chain to the
  registered d=2 artifacts (per fields [0,1,2,3,5]), all 136
  Part C nets + all 18 frozen rows, the P-C2 report (27 keys /
  0 violations / 91 changes / 10 coincidences / 0 unclassified),
  and the bite-domain structure; B20v chunk re-run + independence
  VERIFIED. C20 NO BIAS (chronology 27ce43e 19:02 → 371f8ab
  19:19 → e14f483 19:26; probe FAILs preserved; keys a pure
  parameter function). D20 found 2 real analysis.md prose slips →
  E-020-5 erratum (append-only §0; commit 9d6707d): by_type
  30+5→30+4 and 1+7→1+8 (the pure double-wall pair (3,1/2)→
  (4,1/2) misbooked into the ν=0 bullet) and the cost "equation"
  (sweeps 242.4 s; wall 260.6 s incl. prediction checks) — no
  machine datum, prediction, or verdict affected. E20 paper-math
  VERIFIED (three frozen derivations reproduced on the frozen
  witnesses; two audit-PROMPT label slips flagged — W1 is
  (1,1,2), and (1,7,1/2) is a run row, not a frozen witness).
  B20 run-1's own 73-check failure (u-cut not clipped to the box —
  an off-box u-floor of 0 instead of the true δ−2) was caught by
  the committed rows and is preserved in the transcript; the
  auditor audited.
- NEXT: exp-021 (REGION-at-d3) — registration next; design
  arithmetic preserved (DESIGN-NOTES.md).

## Session 14 — exp-021: the dimension lift answered (2026-11-18)

- exp-021 (REGION-at-d3) FULL ARC in one session, with one
  honest prediction failure preserved mid-arc:
  1. Design arithmetic (DESIGN-NOTES.md) re-derived from first
     principles; every expected value hand-derived BEFORE the
     probe (three f-collapses; d=3 op/byte models ops_NET
     13n1+9, ops_REGION 7W+7, bytes_REGION 16·4·(P+W)+2^W+8;
     the piecewise CELLS tables; F-5′ with honest labeling —
     necessity dimension-generic, sufficiency machine-checked,
     edge-touch case identified as the d=3 stress case).
  2. Frozen registration (commit 4f49f82) + reps3.py (fresh
     machinery port: build3 with adjacency/union-find/walls/
     pattern table + the exact wall-removal collision check) +
     probe ALL_PASS 291/291 FIRST ATTEMPT on 18 witnesses
     (0.17 s/net, median 36 dim3d calls). §0 pre-freeze entries
     E-021-pre-1 (two draft M-listing slips, values correct) and
     E-021-pre-2 (probe F-5′ check rewritten from a wrong
     value-comparison to the exact piece-collision check BEFORE
     first execution — would have false-positived on same-piece
     pairs).
  3. Run script committed (73aee09) BEFORE execution.
  4. RUN-1 FAIL — PRESERVED (run-output-run1.txt +
     results/results-run1.json): 238/18,227 checks, exactly the
     119 ν=−1 nets × the two CELLS checks, uniform across all
     three families; everything else (walls, grids 1.3M
     routings, canonicalization, ratios, load-bearing) passed
     952/952. Diagnosis machine-verified first-hand
     (diag_run1.py): the parameter-triggered z₁=z₃ dupe at every
     s₁=0 parent (z₁ = −νu₂ = u₂ = z₃) drops k_s — a PORTING
     OMISSION of exp-018's documented ν∈{0,−1} merged class
     (599/551/501 at d=2). Probe gap: no ν=−1 witness was
     frozen; witness-strata lesson recorded (cover every
     STRUCTURAL parameter class, not just sign strata).
  5. E-021-1 (§0, append-only): corrected four-ν-class CELLS
     registration (A/B: 791/727/661/661; C: 1771/1579/1381/
     1381 — the ν=0 zero-drop and ν=−1 dupe-merge classes
     coincide in totals at d=3 exactly as at d=2); 3 witnesses
     added (21 total); re-probe ALL_PASS 339/339 (69584eb).
  6. RUN-2 ALL_PASS (d5245e8): 18,227 checks / 0 fails / 952
     nets / 143.0 s. The finding-22 win SURVIVES d=3 and
     NARROWS (ops 2.50×/2.50×/2.29× vs 3.10×; bytes
     1.74×/1.74×/1.17× vs 2.08×); canonicalization
     dimension-robust (952 nets → 3 byte-identical objects);
     the ops-ordering FLIP measured (d=3 prism: REGION 14 <
     NET 35 ≤ CELLS 36; non-prism: 21 < 43 < 48); F-5′ holds at
     family scale (all walls load-bearing; edge-touch line
     routed by the ≥0 tie convention, tie points grid-tested).
  7. analysis.md + finding 25 (STATE) + STATE phase/next-actions/
     chain updated. `git push` retry at every checkpoint: still
     BLOCKED (auth dead; user fix pending; not a research
     blocker).
- NEXT: exp-021 critic audit (chunked envelope; A21 re-run,
  B21 independent recompute, C21 chronology incl. the run-1 →
  E-021-1 → run-2 arc, D21 prose-vs-rows, E21 paper-math; the
  witness-strata lesson audited explicitly), then OQ6.

### Session 14 (cont.) — exp-021 critic audit CLOSED (2026-11-18)

- All six chunks VERIFIED/PASS, 0 outstanding FLAW; every chunk
  finding verified FIRST-HAND by the main agent before acceptance
  (audits/critique-exp021.md; chunk reports in
  audits/scratch-critic/e21_*):
  - A21 re-run byte-identity PASS — main-agent-side (the chunk was
    shell-blocked; the A20 procedure): probe 339/339 byte-identical
    to probe-output-run2.txt; run 18,227/0 byte-identical to
    run-output.txt modulo wall-clock; results.json identical modulo
    wall-clock; committed artifacts restored git-clean. The first
    comparison script's two defects (stale 18-witness probe
    reference; ", Ns" wall-clock tails unfiltered) diagnosed,
    corrected, preserved.
  - B21 independent recompute PASS 462,882/0 (e21_b21_recompute.py,
    fresh stdlib-only code importing nothing from the repo):
    generic-sample term extraction with term==f cross-checks at
    446,698 points; one-bit-differing wall pairs; sample-witnessed
    combo counts + exact vertex-rank feasibility fallback. Every
    committed value for all 952 nets reproduced, including the
    ν=−1 dupe class — the run-1 mechanism confirmed by a second,
    mechanism-different implementation. The recompute's own smoke
    caught two B21-side bugs pre-verdict (parent-constraint RHS
    sign; candidates not deduped up to scaling) — fixed, preserved.
  - B21v VERIFIED (independence + soundness + numbers): fallback
    fired 7,090× recovering 18 grid-missed feasible combos, 0
    mismatches vs dim3d on ~10k systems; ≥27 straddle pairs/wall;
    main-agent 12-net stratified re-instrumentation concurs.
  - C21 no-bias VERIFIED: linear chain, README diff 75+/26− all
    E-021-1-scoped, run-1's 238 FAILs preserved with the TRUE
    machinery values in its rows (119 ν=−1 rows: (4,4,661)×102,
    (10,8,1381)×17).
  - D21 prose-vs-rows VERIFIED 8/8: every prose number matches the
    rows; C-table bit-order decode independently reproduced;
    n_checks decomposition re-derived (408·19+408·19+136·20+3).
  - E21 paper-math VERIFIED 8/8 (all §3 derivations hand-re-derived;
    F-5′ labeling honest) with ONE real prose flaw → E-021-2
    (append-only §0): the §3.2 non-prism per-parent k sentence
    wrongly gave k=2 for parent (1,0,0) (z₃≡0 dropped → k=1 every
    ν); NO registered total/table/prediction affected (Σk=13
    always correct). Second consecutive experiment where the
    paper-math chunk catches a prose-only flaw invisible to machine
    gates (cf. E-020-5).
- exp-021 fully closed: registration → run-1 FAIL (preserved) →
  E-021-1 correction → run-2 ALL_PASS → finding 25 → audit CLOSED.
  STATE next-actions now: OQ6 sharpening first (#walls lower bound
  on distinct query lines, with d=2+d=3 evidence bases), then the
  general-architecture wall inventory / third family, then
  Claim-A proof mini-project. Push still BLOCKED (auth; retried at
  every checkpoint).

## Session 15 — OQ6 resolved for the fixed model: M006 (2026-11-18)
- Question: OQ6's conjecture-grade note (exp-018 F-5, seconded by
  exp-021 F-5′): is #walls a lower bound on the distinct query lines
  of ANY halfspace-query decision structure for f — and OQ6's own
  flagged prerequisite: the formal model "must be fixed first".
- Hypothesis (success criteria, stated before the proof attempt):
  (i) a precise model class fixed, covering at minimum adaptive
  decision trees, oblivious routing (REGION), and the ReLU nets
  themselves; (ii) either a proof of the #walls lower bound within
  that model, or a counterexample; (iii) honest separation of what
  the proof does and does not give (ops/bytes asymptotics NOT
  claimed); (iv) exact machine corroboration tying the theorem to
  the measured 952-net universe.
- Actions:
  - Fixed the model as the class of sign-pattern structures: finite
    sets Q of nonzero affine functions whose arrangement refines f
    (f affine on every full-dimensional cell). Proved the class
    contains adaptive trees AND DAGs (path-constant-on-cells
    induction), oblivious pattern routing, cell-table routing, and
    ReLU nets of any depth (Q = the masked-form hyperplanes —
    exactly the exp-021 B21 candidate set).
  - Theorem 1 PROVED (elementary): local-necessity lemma (a wall-
    face interior point off every query hyperplane would have an
    affine neighborhood, contradicting the two distinct terms
    meeting every neighborhood) + finite closed-cover (elementary
    Baire) + hyperplane identity ((d−1)-open shared piece forces
    equality) ⇒ every wall hyperplane is a query hyperplane ⇒
    |Q|_H ≥ W(f), d ≥ 1, tie conventions irrelevant.
  - Prop 2a/2b PROVED: #leaves ≥ #distinct terms (any structure);
    #leaves ≥ #pieces (convex-leaf structures — the piece-merging
    argument: a convex leaf region meeting two same-term pieces
    merges them via the connected union, contradicting maximality).
    REGION attains both coordinates ⇒ hyperplane-optimal across
    the whole model AND leaf-optimal across convex-leaf structures.
  - Machine corroboration (not evidence): math/m006_corroboration.py
    over all 952 nets, exact arithmetic — 3,808/3,808 checks:
    |Q_net|_H ≥ W (net carries 2/3 hyperplanes at A/B, 4/7 at C —
    vs REGION's 1/2 walls; ν=0 nets collapse to 2/4 exactly as the
    masked-form analysis predicts), CELLS query set ≥ W, REGION
    table = pieces = distinct terms. Two porting defects in the
    corroboration script caught by its own first run (Net-object
    attribute access), fixed before any verdict.
  - Records: M006 written (model, theorem, props, corollaries,
    honest scope §6, open residue §7); OQ6 in open-questions.md →
    RESOLVED-for-the-model with residue; STATE finding 26 + phase +
    next-actions reordered (M006 audit first); Front D note below.
- Outcome: the programme's first PROVED lower-bound theorem.
  exp-018's conjecture-grade F-5 note is now a theorem for the
  fixed model; "decision complexity = (#pieces, #walls)" is a pair
  of lower bounds for the entire representation zoo in the model,
  with REGION attaining both. Scope honestly bounded: no
  op-count/storage bound, affine tests only, upper-bound generality
  (F-5 sufficiency) carries its registered labeling.
- Artifacts: math/notes/M006-query-hyperplane-complexity.md;
  math/m006_corroboration.py + math/m006_corroboration.txt;
  knowledge/open-questions.md (OQ6); STATE.md (finding 26).
- Next: critic paper-math audit of M006 (first-hand verified),
  then the general-architecture wall inventory / third family,
  F-5′-sufficiency general proof, Claim-A mini-project. Push still
  BLOCKED (auth; retried at every checkpoint).

Session 15 addendum — M006 audit CLOSED same day (0 outstanding
FLAW):
- E22a (independent chunk, landed after 2 silent deaths): §1 model
  + §3 Theorem-1/Lemma chain re-derived from first principles —
  3/3 VERIFIED, 0 FLAW. Three precision nits (piece-disjointness
  implicit; Lemma presupposes p ∈ int(B); "nonzero"→"nonconstant"
  d=1 wording), each first-hand verified main-agent-side before
  acceptance, folded into M006 §8(i)–(iii).
- E22b (§2 + §4): four launches all died silently → adversarial
  re-derivation executed MAIN-AGENT-SIDE per the exp-015/016
  precedent. It found and closed TWO genuine precision gaps the
  written proofs had (Prop 2a/2b must pick sample points OFF the
  query hyperplanes and run 2b's merge on int(R) ∩ int(B)) and
  added the equal-term-(d−1)-adjacency impossibility remark —
  whose first main-agent attempt itself had a vertex-contact gap,
  closed by choosing q off the finitely many crossing hyperplanes
  (the same trick as the Lemma). All precision-only; no
  conclusion changed. §8(iv)–(v); audits/critique-m006.md.
- Coverage gap recorded honestly: §2/§4 independent verification
  chunk scheduled at the next audit window. Envelope today:
  review chunks landed 1/5 — retries remain the remedy.
- Next: E22b retry, then the general-architecture wall inventory
  / third family (now framed by M006: the walls are an invariant
  lower bound across the whole representation zoo).

Session 15 second addendum — Theorem 2 + the straddle correction
(M006 §9; finding 27):
- Question: close M006 §7.1 — prove (or delimit) the F-5/F-5′
  sufficiency ("the wall set refines f") in general.
- Outcome: PROVED, and the attempt exposed a real over-claim.
  The sufficiency is a fan-walk: at any non-affine point, the
  local cells of a refining arrangement carry ≥ 2 terms (else f
  affine nearby), and the local adjacency graph (connected via
  the induced spherical cell complex; the cyclic order of arcs
  at d=2) forces a locally adjacent different-term pair — its
  shared face IS a wall face with the point in its closure
  (this RESOLVES the E18 vertex-case note (ii)). Segment
  gluing (locally affine + continuous on a convex cell →
  affine) completes Theorem 2: the wall set refines EVERY
  continuous PWAff f, all d ≥ 1. With Theorem 1:
  W = min #query hyperplanes, both sides unconditional;
  REGION's routing exact for every such f — the family-scale
  labeling on F-5/F-5′ sufficiency is lifted.
- The correction: stress-testing the leaf side found that pieces
  can STRADDLE wall hyperplanes (the hyperplane crossing a
  piece's interior where the term does not change), so the §4
  corollary's "REGION attains #pieces leaves" was
  family-observed. Machine-checked example
  max(0,x₂,x₃) = σ(x₂)+σ(x₃−σ(x₂)): 3 pieces, W=3, but 6
  oblivious patterns; a 4-leaf adaptive tree is exact; NO 3-leaf
  tree exists (any 3-leaf tree has one single-halfspace leaf,
  and none of the three wedge-pieces is a halfspace). So:
  #patterns ≥ #pieces with equality iff no piece straddles;
  adaptivity can beat obliviousness on LEAVES (4 < 6), never on
  hyperplanes (Thm 1), never below #pieces (2b). Corollary
  corrected in place; §6/§7 updated; new residue: adaptive leaf
  complexity.
- Envelope note: the first straddle-check script used a WRONG
  net identity (σ(x₂)+σ(x₃)−σ(x₂+x₃) is not max) — its own run
  failed 60/264, caught and corrected to σ(x₂)+σ(x₃−σ(x₂))
  before any verdict; both the failed run and the fix preserved
  (m006_straddle_check.py/.txt).
- Artifacts: M006 §9; math/m006_straddle_check.py + .txt;
  STATE finding 27; OQ6 residue (ii) closed, (iv) added.
- Next: E22b §2/§4 chunk retry + E23 §9 paper-math chunk (the
  §9 theorem is not audit-closed until they land), then the
  general-architecture wall inventory / third family. Push still
  BLOCKED (auth; retried at every checkpoint).

Session 15 third addendum — E23a audit of §9 landed (VERIFIED,
0 FLAW): the fan-walk independently re-derived (gallery-walk
connectivity replacing the compressed sphere phrasing — folded
into M006 §9.1/§9.3 together with three other wording notes);
Theorem 2's use of S1/S2 confirmed; W(f) < ∞ well-formedness
confirmed; all four adversarial constructions ruled out. M006
audit status: Theorem 1 + model (E22a) and Theorem 2/S1/S2 (E23a)
independently VERIFIED; remaining next-window gaps: E22b §2/§4
chunk, §9.2 no-3-leaf hand argument. Envelope today: 2/8
launches landed (E22a, E23a).

## Session 16 — exp-022 probe: the wall inventory generalizes
(2026-11-19)
- Question (M005 Remark 3 open part, STATE next-action #2): do
  the QDADD phase-diagram wall types (edge/corner/reader-sign)
  persist for GENERIC level-1 units, and do general
  architectures introduce new wall types?
- Actions: M006 audit-gap chunk retries (E22b 6/6 dead, E23b 2/2
  dead — gaps stay open, recorded in the protocol log); new
  experiment dir exp-022-general-unit-walls with a five-step
  probe (S0 machinery smoke on generic units; S1 (δ₁,ν) grid at
  r₁=(1,1), r₂=(1,−1); S2/S2b unit-degeneracy rotation with a
  drift-free STRUCTURAL key; S3 exact Fraction bisection of wall
  locations; S4 the dupe-break grid).
- Probe outcome (all exact; probe-output.txt):
  (i) the three wall types persist, UNIFIED as one law — walls
  are masked-form box-max degeneracies (strength: δ₁ = ±max_B
  |r₁·x| = ±4; corner: δ₁ = ±max_B|m₁|, confirmed to the digit at
  ν=3/2 → exactly 6, and at the alias regime |ν|≤1) plus
  zero-form loci (reader-sign ν=0 unchanged);
  (ii) unit degeneracies (parallel, axis-aligned) are
  class-INERT — the rotation's only structural wall bisects to
  exactly t=1/2, the m₁ box-max locus;
  (iii) 14 table-classes at generic units (vs 8 designed);
  (iv) breaking the level-2 dupe (ν₁≠ν₂): the structure survives
  (12 structural classes, heavy clustering), reader-sign walls
  generalize per-unit, the dupe-kill GENERALIZES to a
  proportional-form kill (z₁ ∥ z₂ kills mixed t-bits), AND a NEW
  wall type appears: terminal-merge coincidence loci (absent in
  designed families whose dupe forced parameter-free terminals).
- Measurement lesson (recorded): table_key drifts trivially
  under unit-row variation (terminal coefficient keys); the
  structural key (dims + feasibility + FD merge partition) is
  the drift-free instrument for wall inventory work.
- Next: freeze the exp-022 registration (P-1..P-5 in the README
  design sketch) BEFORE the registered run; the M006 audit-gap
  chunks continue to be retried at each window. Push still
  BLOCKED (auth; retried at every checkpoint).

### Session 16 ERRATUM (same day, appended per erratum discipline)
The session-16 entry's item (iv) claimed "a NEW wall type appears:
terminal-merge coincidence loci" based on an apparent (0,1/4]
event on the ν₁+ν₂=1 line. Two follow-ups falsified the reading:
(a) exact bisection pinches that event to EXACTLY ν₁=0 — it is
the reader-sign bloom wall itself (on-wall paired-event sampling
artifact, the S1 lesson again); (b) the machinery-verified
(parent- AND masking-aware) FD derivation shows the FD terminal
set on that line is CONSTANT ({0, x₂}; at parent (0,0) all masked
contributions vanish, z-forms are zero forms, and the
machinery's non-strict both-side constraints pass zero forms
through BOTH branches → 8 full-dim t-combos with terminal 0). NO
coincidence wall exists on the probed line. Corrected claim:
terminal-coincidence loci are a CANDIDATE wall type in the
both-units-alive regime (δ₁ internal, where FD terminals carry
two-coefficient ν-structure) — UNVERIFIED, to be pinned by the
exp-022 registered run at δ₁ = 0. Two hand-derivation errors
were caught by the machinery in sequence (parent-blind, then
masking-blind); both preserved in the probe README as recorded
lessons. The rest of the session-16 findings (the unified
box-max wall law with exact bisection matches, unit-degeneracy
inertness, structure surviving the dupe-break, per-unit blooms,
proportional-form kill) are UNCHANGED.

### Session 16, part 2 — exp-022 executed to completion (same day)
- Registration v1 FROZEN (d122ab7) with one dated pre-run
  amendment (0d6c022: the ±1/2 dupe-line m₁ walls are SHADOWED
  at δ₁=−3); run-1 executed and PRESERVED (25/13): a harness
  instrument defect (line-scan helpers returned the drifting
  table_key instead of the registered struct_key — confounded
  U2/U3-lines/U4-sweeps) AND genuine refutations of the v1
  p(1,1) anatomy (region-blind: parent (1,1) is the first
  quadrant, t₃ forced, cone counts 3/2/1 — the third
  hand-derivation error caught by the machinery).
- v2 registration (quadrant law; 10-path zero group; permanent
  merges; corrected candidate lines; NEW anatomy points) →
  run-2 (36/2): all v1 items PASS under the registered
  instrument (incl. the −6 shadowing witness and the off-diag
  endpoint-2 coincidence wall); all 16 anatomy checks PASS;
  the two sweep FAILs teach: ν₂=ν₁−1 is a GLOBAL wall (the
  always-live p11(1,1,1) terminal ≡ 0) and the dupe is a wall
  only in (+,+).
- v3 registration (corrected coincidence-wall law; NEW sweeps
  ν₁=±1) → run-3: **38 PASS / 0 FAIL** (ν₁=1 → {−1,0,1};
  ν₁=−1 → {−2,0}, dupe correctly absent).
- Records: finding 28 in STATE; analysis.md (findings F-1..F-7,
  proved-vs-conjecture separated, process lessons); phase
  updated; next-actions #2 now the exp-022 follow-ons (audit
  chunk; the box-max law as a general theorem; the coincidence
  law beyond the registered reader; d=3 coincidence inventory;
  ε₁-necessity). Costs: run-1 47 s, run-2 31 s, run-3 34 s
  wall-clock, CPU-only, exact Fractions throughout. Push still
  BLOCKED (auth; retried at every checkpoint).

### Session 17 — M007: the wall law at d=2 proved (2026-11-19)
- Audit window: all three pending chunks retried once — E22b
  (7/7 dead), E23b (3/3), E24 (3/3). Window dead (0/3); recorded
  in CRITIC-PROTOCOL. No verdict depends on them.
- Main work: STATE next-action #2b — the box-max wall law as a
  general theorem. Scope grew into M007 (the taxonomy theorem):
  the exp-022 "one law" candidate is now PROVED at d=2.
- Corroboration probe (family [2,3,1,1], u₃ = x₁+x₂−c, one
  parameter c): v1 hand prediction "walls exactly {−4, 0, 4}"
  recorded in the script header BEFORE the run; run-1 MISMATCH
  (machinery: five walls {−4,−2,0,2,4}) — PRESERVED VERBATIM
  (m007_corroboration-run1.txt). Re-derivation found the miss:
  APEX-EXIT walls at c=±2 (a wedge apex — the intersection of two
  constraint lines — exiting the box through a facet interior; a
  triple concurrency with a box line, away from corners). Fourth
  hand-derivation error caught by the machinery (process-lesson
  series: parent-blind, masking-blind, region-blind, now
  apex-blind).
- v2 (corrected prediction + full 8-pattern mechanism table,
  frozen before run-2): run-2 ALL PASS — brackets pair up exactly
  at {−4,−2,0,2,4}; 8/8 patterns cross their unique wall with dims
  (2,0,None) in the derived direction; 33/33 constancy checks.
  Instrument note: first v2 launch crashed on a KeyError
  (machinery keys patterns by 0/1 bits, not ±1 signs) — fixed
  before any prediction data was produced; documented in-script.
- M007 note written (math/notes/M007-wall-taxonomy.md) with the
  full proof chain: Prop 0 (semialgebraicity + line-finiteness,
  Tarski–Seidenberg) — formalizes M005 Remark 3's principle at
  d=2; Lemma 1 (SQUEEZE LEMMA: nonempty ∧ dim ≤ 1 region ⟹
  squeezing proportional pair or concurrent triple, via tangent
  cones + conic Carathéodóry) — retroactively explains exp-022's
  permanent dim-1 segments, permanent merges, blooms (λ→0
  boundary), both-branches semantics; Theorem 1 (K constant on
  components of Θ∖Λ; walls ⊆ Λ; the clopen/FD argument needs
  Λ_zero — zero forms are exactly where strict-witness openness
  fails, i.e. the bloom mechanism); Corollary 2 (finitely many
  wall types per architecture — M005 Remark 3's open part CLOSED
  at d=2); Prop 2 (structural identities are inert — the
  refinement that makes the theorem explain exp-022's chambers).
  Necessity/"where live" stays CONJECTURE-GRADE (§6,
  machine-witnessed); d≥3 stays CONJECTURE-GRADE (§9, proof
  architecture recorded). Claim ledger in the note.
- Every exp-022 wall typed into Λ (M007 §7 table): strength/
  corner walls = corner-tangency triples (the box-max arithmetic
  IS the corner-tangency condition); dupes/blooms/dupe-break =
  squeezing pairs; ν₂=ν₁−1 and ν₂=−1 = terminal equalities;
  shadowing = the one-directional caveat.
- Records: STATE finding 29 + next-actions (E25 audit chunk added
  to the pending queue; M007 follow-ons listed); open-questions
  OQ4 update; CRITIC-PROTOCOL queue updated. Push still BLOCKED
  (auth; retried at checkpoint).

### Session 17 (continued): the Λ-certificate machine scanner — bit-masking erratum, run-3 ALL PASS (finding 30)

- M007 follow-on (c) executed: a machine scanner that
  independently recomputes mask-indexed constraint lists + the
  four certificate types (zero / squeezing proportional pair /
  concurrent triple / terminal merge, exact terminals) per
  parameter point and gates against the registered exp-022 class.
- CONVENTION DISCOVERY (code reading + probes, decisive): the
  registered instrument uses BIT-masking — exp-002b transition()
  skips dead feeders; zero forms are vacuous constraints; the
  terminal is the bit-masked output state
  T_{s,t} = Σ_{j:t_j=1} out_j ż_j^s + b_out grouped by EXACT
  equality. M007 §1 as written (sign-masking) did not match the
  instrument. The session's earlier "positive-scale terminal
  classes" hypothesis RETRACTED (sign-masking arithmetic
  artifact). M007 §11 erratum written (dated, frozen text
  preserved): §1 restated; Λ_zero refined to NON-STRUCTURAL zeros
  (else Θ∖Λ = ∅ and Theorem 1 vacuous — structural zeros at
  all-dead-feeder masks); constant forms proved NOT walls (box
  compactness); theorems stand verbatim.
- Run-1 FAILED preserved (cache-keying poisoned all lines after
  L-P; sign-masking model). Run-2 FAILED preserved: self-check
  1173/1173 PASS (bit-model machine-verified at scale); six lines
  ALL PASS; L-I registration error CAUGHT BY THE INSTRUMENT (the
  ν₂=−1 p01≡0 wall — exp-022 F-5's law unapplied to ν₁=½; 5th
  hand-derivation-error class); L-G grid endpoint defect; a
  Cramer-sign mirror bug in the conc test probe-diagnosed
  (spurious parallel-line families, wall-type data unaffected).
  Run-3 ALL PASS: 8/8 lines, brackets exactly 2×walls (22 walls),
  P1 everywhere, 3 shadows class-constant (dupe shadows: pairs
  born / structural concs dying at the point), all 11 predicted
  isolated shadowed Λ-points observed (all conc), zero
  corrections, SELF-CHECK 1200/1200.
- §7 hand-table corrections confirmed (off-diagonal ν₂=−1 wall
  pure term; ν₁=1 line's ν₂=−1 wall {conc, term}); §7
  machine-typed completeness paragraph added; §8.5 scanner
  record; §10 ledger rows; Status header erratum pointer.
- Records: STATE finding 30 + next-actions 3(c) closed; this
  cycles entry. Audit chunks E22b/E23b/E24/E25: still
  dead-window this session (E25 retried twice, incl. one
  background launch — 0 replies, no report files; tally
  updated in CRITIC-PROTOCOL). Push retried at checkpoint
  (still auth-blocked).

### Session 17 (continued): liveness criterion machine-checked (finding 31)

- Liveness probe designed and registered BEFORE the run
  (math/m007_liveness_probe.py): a certificate at θ₀ is LIVE iff
  its region quantity is non-constant across θ₀ (conc:
  concurrency point in the cert's mask-region closure AND that
  region's dim non-constant; pair/zero: mask-region dim
  non-constant; term: merge group's FD/equality structure
  non-constant). Gates: every wall hosts ≥1 live cert; no
  shadow/isolated Λ-point hosts any.
- Run-1 ALL PASS (m007_liveness_probe-run1.txt preserved): 22/22
  walls hosted, 14/14 non-walls clean. Sharp discriminations:
  L-F ν₂=−1 — 58 conc certs in-closure, 0 at dim-changing masks
  (pure term wall); L-E shadow ½'s dying concs point (3,0)
  outside the box. Machine corrections of hand expectations:
  dead-unit blooms are zero(+term)-driven (pairs at dead-parent
  masks only); parent-death walls carry path-mask zero/pair
  BYSTANDERS (L-P −4 {conc,zero} vs +4 {conc}: dying parents
  (0,0,0) vs (1,1,1), s₀ bit decides the zeros); apex-exit
  facet-corner deaths ((0,1,0) → {(−2,0)}) verified by hand.
- Record arithmetic slips caught and fixed: 22 walls (not 21),
  11 isolated points (not 12) — STATE/M007/cycles all corrected.
- M007 updated: §6.5 (criterion + machine instance), §8.6
  (probe record), §10 ledger row, Status header. STATE finding
  31 + next-actions 3(a) annotated (formal proof remains).
- E24 audit chunk retried (background launch): dead again —
  no reply, no report file (checked first-hand); E24 now 5/5
  dead. Push retried at checkpoint.

### Session 17 (continued): the Liveness Theorem PROVED (finding 32)

- §6 necessity formalized and PROVED (M007 §6.6): walls ⟺ live
  certificates. Liveness defined by local constancy of the
  witnessed quantity (pair/conc: dim R_M; zero: branch dims;
  term: group FD/equality structure). Theorem L both
  directions, with tight placement (pair at relint, conc
  CONFINING at the isolated point, zero in the changing
  branch, term among FD paths).
- New proof tools: Lemma 2 (confinement ⟹ singleton, via
  tangent-cone + convexity; PLUS locality — nearby regions
  cannot escape the confinement site, uniform-margin argument;
  the key new observation), Lemma 3 (effective openness — the
  isolated form of Theorem 1 Step 2; nonemptiness closed;
  non-structural-zero hypothesis = the §11(2) reading),
  closedness-of-equality for terminals (partition changes are
  always grouped-at-θ₀-separate-nearby).
- Corollary L1: side-free conc test — confinement ⟹ wall
  unless the singleton is locally persistent. §6.5 retitled
  (sampled form, subsumed by Theorem L); §6 header rewritten
  (necessity PROVED); ledger rows; Status header.
- Self-audit before recording PROVED: every step re-verified
  first-hand, incl. the pairwise-non-parallel consequence of
  positive spanning (confining triples are genuine Λ_conc
  members) and the equivalence-relation pair-difference fact
  (Case 3 completeness).
- E25 audit chunk relaunched this window (background, with the
  §11 refinements in scope): dead again — no reply, no report
  file (checked first-hand); E25 now 4/4 dead.

### Session 17 (continued): proof-gap found + repaired in Lemma 1's dim-0 extraction (finding 33)

- Found by SELF-AUDIT while deriving the d≥3 architecture (not by
  any audit chunk — process honesty recorded): the §3 proof's
  "conic Carathéodory gives a 3-element positively-spanning
  subset" is FALSE. Counterexample: the cross-polytope {±e₁,±e₂},
  positively spanning, minimal, no spanning 3-subset —
  realizable as tight normals (region {x₁≥0}∩{x₁≤0}∩{x₂≥0}∩
  {x₂≤0} = {(0,0)}).
- Lemma 1's STATEMENT survives; Theorem 1, Corollary 2, Prop 2,
  Theorem L unaffected (statement-level citations). Repair fully
  proved (§11(6)): cyclic-gap calculus — minimal sets have size
  3 or 4 (m ≤ 4 via 2·360° ≥ m·180°); size-4 ⟹ all inequalities
  equal ⟹ antiparodal pairs ⟹ certificate (a); size-3 ⟹
  pairwise non-parallel ⟹ certificate (b). Discipline: frozen
  §3 text preserved; dated flag + §11(6) repair; ledger updated.
- d≥3 architecture corrected (§9(2)): certificate sizes k+1..2k
  (k = codim), not "at most d+1"; normal-projection observation
  recorded as the Lemma 1^d backbone.
- Also this session: Theorem L (§6.6) PROVED and committed
  (cf631bd) — walls ⟺ live certificates, necessity direction
  closed at the taxonomy level.
- E25 audit chunk dead again this window (4/4; no report file,
  checked first-hand). Ironic and recorded honestly: the flaw
  the chunks were tasked to find (E25's Item 1 was exactly
  Lemma 1's conic-Carathéodory step) was found by main-agent
  self-audit instead.

### Session 17 (continued): M008 created — the wall law at general d; second M007 proof flaw found + repaired (finding 34)

- M008-wall-law-general-d.md: Lemma 1^d (unified Squeeze Lemma,
  both directions, elementary), Theorem 1^d (wall law, any d,
  region-grounded Λ_conc^d — closed via the dependence-support
  argument), Theorem L^d (liveness, any d). The unification
  dissolves the pair/triple extraction problem (rank 1/2
  shadows; d=2 cross reduces to pairs per §11(6)).
- Registration self-audit caught and fixed TWO flaws in my own
  first drafts (the "likewise" false aside; "positive spanning
  is closed" — false: {e1,e2,-e1+eps e2} -> {e1,e2,-e1}), and
  exposed a SECOND M007 proof flaw: §4's "Λ is closed" is wrong
  (bare Λ_conc: same-orientation merging loses the certificate
  with no Λ landing). M007 Theorem 1 survives via the
  witness-based local-constancy repair (closedness never
  needed); §11(7) erratum + §4 flag + ledger row.
- Honest machine status: d ≥ 3 has NO machine corroboration;
  M008 is theorem-only. d=3 scanner registered as the next
  instrument (predictions before run, per discipline).

### Session 17 (continued): Prop 2 scrutiny addendum (M007 §5 + M008 §5)

- Third scrutiny event this session: M007 Prop 2's case-(i)
  parenthetical ("level-1 parents have only BOX co-constraints,
  trivially constant") is imprecise — parent lists contain the
  oriented u-constraints; parent dims are not trivially constant
  (opposed u-pairs at parent masks are genuine configurations).
  The PROPOSITION stands: it is the contrapositive of Theorem L
  (§6.6, proved after §5 was written). Flagged in §5 with a
  dated note; ledger row updated. M008 §5 states Prop 2^d
  cleanly as the Theorem-L^d corollary, with the per-type
  persistence arguments as remarks (the dim-constancy steps run
  on flip-needs-a-further-certificate = the Theorem-L logic).
- Severity honestly graded: sketch-level imprecision (flagged),
  not a false-claim event like §11(6)/(7) — no statement was
  wrong; only a justification shortcut was loose.

### Session 18: d=3 machine corroboration LANDED — M008 run-1 ALL PASS, 0 corrections (finding 35)

- Audit window: E25 relaunched with the full updated envelope
  (§3 + §11(6) + §11(7) + §6.6) — died silently again (5/5;
  no report file, checked first-hand). E22b, E23b, E24
  relaunched at window end (results pending).
- Probe-before-registration paid off BEFORE any run: while
  hand-designing the d=3 lines, discovered that M008 §7's
  registered "non-proportional opposed-projection pair"
  certificate type is a PHANTOM — two forms tight at a common
  point with opposed effective normals are forced proportional
  (the offset dies at the tight point; the §3 remark already
  proved the d=2 case and §7 contradicted it internally).
  Dated §7 correction written pre-run; corrected new-type
  list: conc3 (common-line triple), conc4 (simplex-4), crosses.
- Built math/m008_d3_scanner.py: general-d exact machinery
  (vertex-enumeration dim + implicit-equality rank over
  Fractions; region-grounded conc certificates at the relint
  vertex centroid, minimal spanning subsets sizes 3..min(2r,6);
  exact Fourier–Motzkin all-positive-dependence test for
  null dim >= 2 — needed for cross-type certificates).
  Registered run-1: D3-1 bloom, D3-2 extruded L-P, D3-3
  simplex-4 corners, D3-4 cross bloom; predictions in M008 §7
  (walls, brackets, types, conc attributes, P1, completeness,
  no shadows, no P2 exceptions).
- RUN 1 ALL PASS, 0 corrections (run file preserved verbatim;
  42.2 s CPU; 28,536 dim calls; 2,378 pos_span calls):
  - Probe: pos_span 10/10 (incl. FM cases), dim units 11/11,
    vs d3mach.dim3d 500/500 masks, d=2 gate 320/320 nets
    exact struct_key agreement (incl. the machinery's
    pooled-feasibility dim-None quirk).
  - D3-1: walls {0}, brackets 2, types {pair, zero, term}.
  - D3-2: walls {−4,−2,0,2,4}, brackets 10 (extrusion
    confirmed), rank-2 size-3 pair-free concs at every wall.
  - D3-3: walls {−6,−4,−2,2,4,6}, brackets 12, rank-3 size-4
    pair-free concs (simplex-4) at every wall — e.g. the
    (2,2,2) corner pinch, spot-verified first-hand.
  - D3-4: wall {0}, 29 non-persisting certs, the cross-4
    (rank 2, size 4, with pairs, null dim 2 — FM exercised).
  - P2: 0 exceptions; completeness: 0 gaps; no shadows.
- Record updates: M008 header dated flag + §7 run-1 results
  block + 3 ledger rows; STATE finding 35 + next-actions 3(b)
  marked DONE with residues; CRITIC-PROTOCOL E25 5/5 tally.

### Session 18 (continued): Size Lemma PROVED; Davis-5 probes closed; chunk tallies

- Post-run-1 probe: tried to exercise the scanner's size-5
  conc enumeration with designed Davis-5 (minimal positive
  basis of R^3, size 5) masks. Attempt 1 (correctly built):
  the tight 5-set {u0,u1,u2,z0,z1} at the origin pinch is
  correctly NOT recorded — its minimal witness is the triple
  {u1,u2,z1}; the machine matches the registered minimality
  rule (hand-verified). Attempt 2: I mis-built the z-rows
  (input-coefficient rows where unit-weight rows belong —
  the same trap caught at D3-4 design time); the machine
  analyzed the actual net correctly (dim 1, conc {u1,z0,z1}
  rank 2, pair (u2,z1) opposed-proportional — hand-verified).
- While analyzing WHY both attempts failed, proved the SIZE
  LEMMA (M008 §3 dated remark; STATE finding 36): any
  positively-spanning S with rank >= 2 and |S| >= 5 contains
  a proper subset T, |T| <= 4, positively spanning rank >= 2
  (extremal-ray argument over K = ker(V) ∩ nonneg orthant).
  So minimal conc certs at d=3 have size EXACTLY 3 or 4;
  sizes 5/6 are provably dead code at d=3; run-1's size
  spectrum is complete coverage. General-d sharpening of
  M007 §11(6). Ledger row added.
- Audit chunks this window: E25 5/5 dead (previously
  recorded); E22b died again (no reply, no report file,
  checked first-hand) — cumulative 9/9; E23b died again —
  4/4; E24 relaunched, still pending. Queue unchanged
  otherwise.

### Session 18 (continued): M008 run-2 (d=4) ALL PASS — first live size-5 certificates; run recorded

- Run-2 (math/m008_d4_scanner.py, registered pre-run in M008
  §7) completed: ALL PASS, 51.1 s CPU, 6,129 dim calls, 360
  pos_span calls. Probe 10/10 + 11/11 + R2-C 96 masks 0
  mismatches (first launch blocked by 2 bugs in MY probe
  test cases — preserved in -run2-probe-fail.txt).
- D4-B: parent dims 4→0→None across c ∈ {7/4,2,9/4};
  at c=2 the pinched one-positive parents host the FIRST
  LIVE SIZE-5 CERTIFICATES (simplex-5, rank 4, pair-free,
  nulldim 1) — the Size Lemma's live prediction confirmed.
  14 size-5 concs total; the registration parenthetical
  "t=0 paths are empty" CORRECTED (dated): 3 of the 14 come
  from t=0 paths at two-positive s₀=1 parents, pinching to
  NEW points where {u₀,z₀} is an opposed pair and z₀
  REPLACES u₀ in the spanning subset — a new certificate
  mechanism.
- D4-A: walls exactly {−4,−2,0,2,4}, brackets 10, rank-2
  size-3 pair-free concs + term at every wall, P2 0,
  completeness 0 — extrusion wall law machine-confirmed
  d=2→3→4.
- Before recording, wrote math/m008_d4_verify.py (ALL PASS,
  preserved in m008_d4_scanner-run2-verify.txt): V1
  machine-verifies the 14-count classification by
  set-equality against the hand derivation (I had mis-derived
  the split twice by hand — the classification 4 P + 4 t=1 +
  3 vacuous t=0 + 3 new t=0 is now machine-verified, not
  hand-waved); V2 re-derives the D4-A wall −4 parent (0,0,0)
  geometry INDEPENDENTLY of the run-1 machinery (own exact
  vertex enumeration, forcing argument, tight set, explicit
  pos-span witness, minimality) and cross-checks the
  machinery's certificate. One exactness fix to my own verify
  script mid-window (int/int division producing floats;
  coerced to Fractions).
- Recorded: M008 header update-2 + §7 run-2 results block +
  3 ledger rows; STATE finding 37 + in-flight entry removed +
  next-actions 3(b) updated (d≥4 DONE; d≥5 residue: size-6
  minimal certs first possible at rank ≥ 5). Commit + push
  retried at this checkpoint.

### Session 18 (continued): M008 run-3 (d=5) ALL PASS, 0 corrections — size spectrum COMPLETE

- Registered run-3 (D5-B simplex-6 event probe) with
  mandatory registration-time self-audit: at c=2 EXACTLY 18
  size-6 concs in four classes (the run-2 mechanism lifted
  one dimension: 5 P + 5 t1 + 4 vacuous t0 + 4
  z-replacement), 0 at 7/4 and 9/4, parent dims 5→0→None.
  Registration committed PRE-RUN (17b9e6a); the independent
  verify script was written BEFORE the result arrived.
- Run: ALL PASS, 0 corrections, 73.6 s (probe R3-A 10/10,
  R3-B 10/10, R3-C d4→d5 extrusion 96 masks 0 mismatches).
  The 18 matched the registered classification EXACTLY
  (set-equality per (mask, ids)). FIRST LIVE SIZE-6
  CERTIFICATES: simplex-6, rank 5, nulldim 1 — the Size
  Lemma's bound max(4, rank+1) TIGHT at rank 5. The
  machine-exercised minimal-size spectrum is now complete:
  {3,4} at d=3, {5} at d=4, {6} at d=5.
- First-hand verification ALL PASS (m008_d5_verify.py +
  -verify.txt): own vertex enumeration (no run-1 machinery)
  of the parent pinch (2,0,0,0,0) and the z-replacement
  pinch (0,2,0,0,0); own nullspace logic (μ = all-ones on
  the full 6; every 5-subset dependence-free; u-side has no
  positive dependence); machinery cross-checks identical.
  One bug in MY verify script fixed pre-use (dependence is
  the nullspace of the TRANSPOSE — left nullspace — not of
  the row matrix).
- Audit chunks this window: first wave E25/E22b/E24 all
  died silently (no reply, NO report file, verified
  first-hand) — E25 now 6/6, E22b 10/10, E24 7/7; E23b
  first launch still pending at recording time. All four
  relaunched in background. Recorded: M008 header update-3,
  §7 run-3 results block, ledger updates, STATE finding 38
  + in-flight (chunks only). Commit + push at this
  checkpoint.

### Session 18 (continued): E23b LANDS — first landed critic chunk of the queue

- E23b (M006 §9.2 no-3-leaf argument) landed on launch #5 after
  4 silent deaths: full report + archived check script/output
  (audits/scratch-critic/). VERDICT: VERIFIED, 0 FLAW. Every
  finding verified FIRST-HAND main-agent-side before
  integration: box-independence strengthening (3 pieces
  forces 0 ∈ int(B), the interior-corner ingredient); tie
  conventions harmless; §7.4 scope datum — tree min 4, DAG
  min 3 = #terms (explicit 3-leaf DAG hand-verified exact);
  false docstring identity in m006_straddle_check.py fixed
  (dated; code/preserved output always tested the correct
  identity; rerun PASS, output file untouched). M006 §9.4 +
  dated §7.4 note added. The critic's own coarse-grid artifact
  (56 spurious survivors, honestly self-reported) recorded in
  §9.4(5) — independent validation of exact-arithmetic +
  probe-before-registration discipline.
- Same window: E25 retry died (7/7), E22b retry died (11/11),
  verified first-hand by report-file absence; E24 retry
  pending. Chunk-class envelope refined: review chunks CAN
  land (proof: E23b); retry discipline retained.
- Side-free liveness main-line work started (see STATE
  in-flight): pair-criterion derivation in progress —
  definition observation (structural pairs can be live),
  clean-case LP reduction, fixed-witness criterion refuted by
  wedge-recovery example, first-order sufficiency shape
  identified. M007 §6.7 DRAFT write-up next window.

### Session 18 (continued): M007 §6.7 DRAFT written — side-free pair liveness

- Main-line thread (side-free liveness) landed as a dated
  DRAFT section in M007 §6.7, machine-probed BEFORE writing
  (probe-before-claim discipline): math/m007_sidefree_probe.py
  builds both example families as exact-Fraction nets and
  checks dims/pair sets against the run-1 general-d machinery —
  ALL PASS (9/9 checks; one probe-expectation formatting bug
  fixed pre-use and recorded; output preserved).
- Content: (A) structural pairs CAN be live (E1: squeeze
  persists, z-entry empties the region 1 → None; mask-relative
  liveness — same pair dead at the parent mask); dated pointer
  added at the §6.6 closing remark. (B) clean-case reduction:
  LP value function s(θ) = sup_{x∈R_{M′}(θ)} min(σ_aA, σ_bB),
  s(θ₀) = 0, taxonomy s>0 ⟺ dim d / s<0 ⟺ None / s=0 ∧ ≠∅
  ⟹ ≤ d−1 (convex-set-in-two-hyperplanes lemma). (C) E2 wedge
  recovery: witness moves (x₁* = t/2), s(a,c) = (a−c)/2 —
  fixed-witness criteria strictly weaker. (D) CONJECTURE:
  first-order sufficiency via LP basis-analyticity (rational-
  in-t caveat; shadow-price formulas inapplicable to
  matrix-affine perturbation); open residues γ–η registered.
- Ledger row updated (OPEN → PARTIAL). STATE finding 40. Next
  on thread: t²-style necessity counterexample, zero-entry
  two-region LP analogue. E24 retry still in flight (scratch
  files e24_verify.py etc. appeared in audits/scratch-critic/ —
  the chunk is alive and working; report file not yet written).

### Session 18 (continued): E24 LANDS (launch #2) — exp-022 record verified; F-1 corner clause corrected (dated)

- E24 retry landed with a full report (59/59 critic checks;
  byte-identical run-3 reproduction; provenance corroborated).
  Integrated after FIRST-HAND verification: the FLAW (F-1
  corner clause false for ν<−1) machine-confirmed by my own
  check on the registered instrument (verify_e24_corner_flaw.py
  ALL PASS incl. the ν>1 control); dated correction block added
  to analysis.md (ν>1 vertex-feasibility gate; no registered
  prediction affected). Spike-wall methodological finding + U4
  phrasing note recorded in the same block; run_exp022.py
  docstring nit fixed dated (compile OK).
- Honest self-record: my C4 check went through two refuted
  expectations (naive boundaries; spike misreading refuted by my
  own side-equality subcheck) before the correct through-wall +
  isolated-on-wall-class structure. Explicit subchecks beat
  eyeballing.
- E3 cone probe (m007_sidefree_probe2.py) ALL PASS: the s≡0
  stratum channel is machine-real (parent dim 1 → 0 with
  s ≡ 0; structural pair live; bonus: conc cert (u1,u2,u3) at
  t≠0 pinning the apex singleton, absent at t=0 — Cor L1
  coherence). §6.7(Dγ) update next.
- Chunk tally: E23b landed #5, E24 landed #2; E25 7/7, E22b
  11/11 dead — retry next window.

### Session 18 (continued): M007 §6.7(Dγ/E) — the s≡0 stratum realized; first-order necessity refuted

- E3 cone example folded into M007 §6.7 as observation (E),
  with (Dγ) updated from "open" to "realized by example" and
  (Dε) necessity marked REFUTED. New sharp residual question
  registered: OFF-stratum first-order completeness (d=1-style
  hint: crossing value affine, clamp values with affine
  denominators — no t²-family found in the clean case; not
  proved). Ledger row refreshed; STATE finding 42 + dated
  bracket in finding 40; in-flight thread updated (next:
  stratum-recursive criterion, then zero/term analogues).
- Honest probe record: probe2's first run crashed on a
  diagnostic-printing bug (cert tuples not fixed-width) —
  fixed pre-use, predictions untouched; and the E24-window
  C4 check burned two wrong expectations before the correct
  through-wall + isolated-on-wall-class structure (recorded
  in the script's docstring and CRITIC-PROTOCOL).

### Session 18 (continued): §6.7(F) — stratum recursion FORMULATED; chunk retries dead

- E25 (8/8) and E22b (12/12) retries both died silently,
  verified first-hand (no report/scratch files); tallies
  recorded. Retry both next window. Session landing record:
  E23b (#5), E24 (#2).
- Stratum recursion formulated as §6.7(F) DRAFT: level-2
  system M″ (M′ restricted to the moving cut hyperplane +
  the other pair entry), margin t(θ) = max_{x∈H_θ}
  min_{e∈M′} σ_e e_θ(x), same three-way taxonomy one
  dimension down, ≤ d-level termination. Both sides run (no
  side-constancy lemma needed). E3 re-reads as the level-2
  zero-form branch — the recursion unifies the (δ) non-clean
  phenomena as per-level certificate branches. Draft flags:
  parametrization rigor, per-level zero-branch details;
  whole-procedure completeness ⟺ off-stratum first-order
  completeness at every level. STATE finding 43; ledger row
  refreshed. NEXT on the thread: machine-probe the level-2
  reduction (E3's cut system + a fresh 2-level example).

### Session 18 (continued): probe 3 — level-2 reduction MACHINE-CORROBORATED (both branches)

- math/m007_sidefree_probe3.py ALL PASS. Part A: E3's
  level-2 zero-branch directly (cut 1→0; margin ≡ 0;
  restricted other-entry coeffs literally (0,0)). Part B:
  the fresh CLEAN stratum example E4″ ([3,4,1,1], rows
  u₀=u₁=x₁ pinned, u₂=x₁−t·x₂+x₃, u₃=x₁−t·x₂−x₃): dim R_M
  1 → 2 (live, machinery), pairs exactly the structural
  (u₀,u₁), M′ clean (dim 3 ∀t). Part C: level-2 margin
  s₂(t) = 2|t| analytic (bound + witness, no grids) —
  level-1 blind, level-2 fires ONE-SIDED through a |t|
  kink: the (D) one-sided criterion is the right notion.
- Honest probe records: (1) first B3 checked the WRONG
  object — a mask constrains every row; "M minus entries"
  is realized by a 2-row sub-net, not a sub-mask (the
  machinery was right about the dim-1 mask); (2) the
  degenerate on-point (t=0) hosts a conc certificate
  (u₁,u₂,u₃) in BOTH E3 and E4″ — recurring coherence.
- Draft remark folded into §6.7(F): affine-width
  flattening is dead within the stratum; stratum examples
  need the parameter in restricted forms' coefficients
  (the |t| is an LP-value phenomenon). §6.7(F) + ledger
  updated; finding 43 extended. NEXT on thread: zero/term
  analogues at level 1; then formalize the recursion
  (extend chunk E25's target when it lands).

### Session 19 (2026-11-19): §6.7(G) — zero/term analogues; clean-case side-free architecture COMPLETE (draft)

- Window open: relaunched both chunk retries in background
  (E25 #9, E22b #13, detailed report-mandatory prompts). BOTH
  died silently again — verified first-hand by report-file
  absence (e25_m007_report.md, e22b* absent). Tallies: E25
  9/9, E22b 13/13. Never load-bearing; retry next window.
  Next E25 envelope: include M007 §6.7 (draft-grade, the
  highest-value unaudited surface).
- Main line, item (iii) of the side-free thread: derived the
  zero and term analogues of the s-reduction at level 1.
  ZEROS: two regions COINCIDE at the on-point; off it, parent
  masks give ONE base + two opposed halfspaces with margins
  m₊ = max σe, m₋ = −min σe; same three-way taxonomy per side
  (m₊ = 0 clause via SINGLE-hyperplane inclusion — simpler
  than the pair case; needs σe ≢ 0, with the zero-stratum
  {e ≡ 0} a proper affine subspace on which the cert is
  inert); range identity m₊ + m₋ = range ≥ 0; the witnessed
  dim pair is decided by the sign pattern of one form over
  one polytope — two LPs, trivially side-free. TERMS: closed
  form — merged locus = affine subspace of θ-space;
  equality-liveness ⟺ registered non-structurality; pure
  linear algebra, complete both directions (corroborated by
  E24's exp-022 loci: ν₂ = ν₁−1 is literally an affine line).
  With conc (Cor L1): all four certificate types have
  clean-case side-free tests — the architecture is COMPLETE
  at draft level.
- Probe 4 (math/m007_sidefree_probe4.py) ALL PASS: family Z
  [2,2,1,1], u₁ = a·x₁ − 3a — witnessed pair (2,2) →
  (2,None)/(None,2) LIVE with side-flip; zero census 12
  non-structural u1-certs exactly at a=0 vs 4 STRUCTURAL
  empty-mask z0-certs persisting ∀a; margins analytic with
  range identity 2|a| + sign consistency against machinery
  dims; one-sided derivatives −1/+3 (first-order visible).
- Honest probe-iteration record (all fixed pre-use,
  docstring + outputs preserve): (1) forgot the structural
  empty-mask z-zeros in the first census prediction;
  (2) margin check evaluated max(−f) at the same witness as
  max(f) — right identity, wrong witness; (3) literal (0)/(1)
  vs 1-tuples (0,)/(1,) silently broke a set comparison —
  the probe-2 fixed-shape lesson again.
- Registration-time self-audit of (Gi) caught and fixed two
  imprecisions pre-commit: the m₊ = 0 clause's wrong
  "convex-cover" label (single hyperplane suffices) + the
  missing σe ≢ 0 hypothesis and zero-stratum remark; (Gii)'s
  "inert" narrowed to the equality component.
- M007 §6.7(G) written + header status + ledger row updated;
  STATE finding 44 + finding 43's stale tail given a dated
  probe-3 update bracket; In-flight + next-actions refreshed.
  NEXT on the thread: (iv) formalize the recursion's level-2
  lemmas + parametrization rigor; then (ii) off-stratum
  first-order completeness.

### Session 19 (continued): (iv) DONE — §6.7(F′) formalization + the (F)-margin correction (probe 5 ALL PASS)

- Formalizing (F) by re-derivation found TWO defects in the
  draft's level-2 margin formula (min over M′ only):
  (a) the EXTRA pair entry σ_bB|_H omitted — bites for
  non-structural governed pairs; (b) slice-zero-form
  (vacuous) entries dragging the min ≤ 0. Both invisible in
  probe 3's instances (structural governing pairs) — probe
  3's numbers remain valid under the corrected definition.
- Built E5 — the FIRST non-structural-governed s≡0 stratum
  (rows x₂; x₁; x₁−t·x₂; x₁+t·x₂; exact LP value s = 0 ∀t,
  M′ clean, pairs exactly at t = 0) — on which the
  as-written margin MISPREDICTS BOTH WAYS (t=0: defect b;
  t=+1/4: defect a; accidentally right at −1/4 — not even
  side-symmetric). E3's own non-structural pair (u₁,u₂)
  demonstrates defect (b) at t=0. Corrected margin (min
  over non-slice-vacuous M″-entries, extra entry included)
  reads every instance correctly.
- Probe 5 (math/m007_sidefree_probe5.py) ALL PASS first try:
  A1–A6 (machinery dims/pairs, M′ sub-net, exact LP s-value
  via 3-var vertex enumeration, both cut systems' dims =
  dim R_M (Prop F1), margins corrected vs as-written, both
  mispredictions demonstrated); B1–B3 (E3 re-read; span
  census = direct census). Bonus (unpredicted, recorded):
  E5 hosts conc certs at t ≠ 0 only — E3's apex-confinement
  coherence pattern.
- §6.7(F′) written: Prop F1 (stratum decomposition, PROVED),
  Sub-lemma F2a (finite convex-cover via private points,
  PROVED), Lemma F2 (corrected margin + unconditional
  taxonomy, PROVED), Lemma F3 (no-moving-frames: span
  conditions, per-level semialgebraicity, LP rationality,
  finitely-branching ≤ d-level termination, PROVED). Honest
  boundary: firing direction only; per-level completeness
  (level-≥2 Theorem-L analog) OPEN. Dated correction block
  inserted in (F); ledger row + §6.7 header updated; STATE
  finding 45 + In-flight bracket; next-actions refreshed.
- Honest probe-5 pre-use fixes recorded: the "+∞/all
  vacuous" branch prediction was wrong (box slacks are
  always non-vacuous); the first A4 check was a vacuous
  stub — replaced by the exact LP value.
- NEXT on the thread: (ii) off-stratum first-order
  completeness; (v) per-level completeness (new residue).

### Session 20: §6.7(H) — off-stratum completeness PROVED (bias case); E6 + probe 6 ALL PASS; chunks 0/3

- Pre-registration self-audit of the planned (H) convexity
  derivation (from the session-19 window notes) caught it
  FALSE before anything was registered: with θ in the W0
  COEFFICIENTS the pair constraints are BILINEAR in (θ,x),
  so U := {(θ,x): M′ ≥ 0, pair > 0} is NOT convex and
  {s > 0} need not be convex — the argument is valid only
  for bias (RHS-only) perturbations. Recorded in the note
  as an honest pre-registration catch.
- The bias case then closed STRONGER than the false
  generalization: Lemma H1 (PROVED) — RHS-only perturbation
  ⟹ the s-LP dual is θ-independent and pointed ⟹ the value
  function is concave PIECEWISE-LINEAR (dual-vertex
  formula); one-sided derivatives exist side-free in every
  direction; OFF-STRATUM COMPLETENESS by Case A (chord) /
  Case B (active-piece). The (Dε) residual is PROVED-YES
  for bias-affine families; (D)'s nondegenerate-dual
  hypothesis is unnecessary there.
- NEW family E6 ([2,3,1,1]; u₀ = x₁, u₁ = (1+t)x₁ − t·x₂,
  u₂ = t − x₂ cap; parent (1,0,1); pair (u₀,u₁) exactly at
  t = 0; M′ clean): exact s(t) = t²/(2+t) / 0 / −2t/(2+t) —
  the FIRST second-order departure (s′₊(0;+1) = 0:
  first-order-INVISIBLE right recovery) with the left side
  LINEAR (s′₊(0;−1) = 1): one-sidedness FORCED; {s > 0}
  convexity REFUTED for matrix perturbations (s(±1/4) > 0,
  s(0) = 0); dims (2,1,2) = an isolated dim-DIP (new wall
  shape); moving-cap vs fixed-box-wall witness geometry
  machine-seen; degenerate segment optimal face at t = 0.
- Probe 6 (math/m007_sidefree_probe6.py) ALL PASS (after one
  honest pre-use census fix: zero certs live at PATH masks
  only — predicted 12, machine 8, first-hand confirmed;
  parent lists carry no z-entries). 15 pre-registered
  prediction groups: dims/pairs/censuses (pairs 20 vs 4;
  conc empty; zeros 8 structural; terms {4,2} vs {6,4};
  deg_missing []), exact LP values, closed forms at nine t,
  slope sequences + exact limit identities, witnesses +
  binder pinning, optimal-face degeneracy, K-change.
- §6.7(H) written into M007 (H1; the bilinearity honesty
  block; E6 observation; CONJECTURE H3 with the pinch
  mechanism — persisting-witness route / moving-optimizer
  residue / pinch with three recorded failed both-sides
  constructions / line-reduction strategy); (D)'s (ε) item
  given a dated update bracket; §6.7 status header + the
  §10 ledger row updated; STATE finding 46 + In-flight
  bracket + next-actions; CRITIC-PROTOCOL tallies.
- Chunks: E25 retry #10, E22b retry #14, E26 first launch
  (the NEW §6.7 chunk) — ALL died silently (0/3; tallies
  E25 10/10, E22b 14/14, E26 1/1; report-file absence
  verified first-hand). Never load-bearing. Next window:
  retry all three; E26's envelope extended with (H).
- NEXT on the thread: (v) per-level completeness (the
  level-≥2 Theorem-L analog: dims change ⟹ some branch
  fires at some level).

### Session 20 (end-of-window addendum): (v) per-level completeness — proof architecture DERIVED (not yet registered)

- Derived while stress-testing (H)'s limits; recorded here to
  preserve it; NOT yet registered in the note (needs its own
  write-up + self-audit + probe): the BIAS-AFFINE per-level
  completeness induction. Claim shape: clean case, bias-
  affine data; dim R_M not locally constant at θ₀ ⟹ some
  level-ℓ branch margin has a nonzero one-sided derivative
  AT θ₀.
- Architecture: induction down the (F′)/(F3) tree. At each
  level: margin ≢ 0 near θ₀ ⟹ fires at θ₀ (H1 applies at
  EVERY level in the bias case: the slice moves AFFINELY in
  θ — fixed-gradient stack with affine constants ⟹ the
  level-ℓ LP is again RHS-only ⟹ concave PL margin).
  Margin ≡ 0 near θ₀ ⟹ the F2a cover: region = finite union
  of tight-entry pieces, dim = max over pieces ⟹ some piece
  non-constant ⟹ recurse (piece = same class, one more
  stack equality, NV-non-vacuity persists NEAR θ₀ for
  θ₀-non-vacuous entries — span conditions are closed).
- BASE CASE (stack dim 0, a moving point; the new argument
  this window): in the bias case the slice point x*(θ) =
  −G⁻¹c(θ) is AFFINE in θ, so the leaf margin m = min of NV
  entries at x* is concave PL; leaf dim = 0 iff m ≥ 0, None
  iff m < 0. Three cases at θ₀: (i) m(θ₀) = 0: H1 Case A/B
  ⟹ fires; (ii) m(θ₀) < 0 with m ≥ 0 somewhere near: the
  slopes of a concave PL function are nonincreasing along a
  line, so the first slope toward that point must be > 0
  (else m never rises) ⟹ fires at θ₀; (iii) m(θ₀) > 0:
  continuity ⟹ m > 0 on a ball ⟹ the leaf dim is ≡ 0
  there — the leaf contributes NO dim non-constancy AT θ₀
  (this case is excluded by the hypothesis, and the same
  observation handles intermediate levels: margin(θ₀) > 0
  ⟹ that branch's dim is locally constant).
- REMAINING GAPS to close before registration (flagged
  honestly): (a) the θ-VARYING NV sets (entries newly
  non-vacuous NEAR θ₀ add branches — the E5 phenomenon);
  the cover at each θ uses NV(θ), the induction compares
  dims across θ — needs a θ₀-anchored branch bookkeeping;
  (b) "branch fires at θ₀" vs "at its base point" locality
  (all levels anchored at the SAME θ₀ — the stack is
  evaluated at θ₀ along the recursion, but the branch
  regions are θ-dependent); (c) the matrix case inherits
  H3 (and the base case's x* moves rationally, so case (ii)
  needs the rational-function one-sided argument — open).
- NEXT on the thread: write §6.7(I) DRAFT with this
  architecture + flags; design a probe for the base case
  (a moving-point family with a sign-flipping leaf margin
  exhibiting case (ii)).

### Session 21: §6.7(I) — per-level completeness PROVED (bias case); probe 7 ALL PASS; chunks 0/3

- Session-20's flagged residue (v) closed for bias-affine
  data. Theorem I: dim R_M not locally constant at θ₀ ⟹
  some θ₀-anchored tree-node margin fires (root via H1,
  nodes via the cone-PL firing lemma I2, leaves via I3
  with the EXPLICIT firing direction w = −∇(σ α)).
- The three flagged gaps of the session-20 addendum:
  (a) CLOSED by Lemma I1 (slice-lemma: restricted gradients
  θ-independent in the bias case ⟹ branch-hosting set
  θ-independent ⟹ uniform F2a cover near quiet nodes);
  (b) DISSOLVED (all firing is a one-sided slope AT θ₀ —
  the recursion grows stacks, not base points); (c) remains
  OPEN as the matrix case (I1 fails there: restricted
  gradients move with θ — the node-level E5 phenomenon).
- Two registration-time self-audit catches in the (I) text,
  fixed BEFORE committing: I3's β_e(θ₀) = 0 justification
  (IVT gives a mid-segment zero; the correct argument is
  positive-distance-of-the-dip-locus) and the constructive
  walk sentence (the contrapositive alone doesn't guarantee
  the non-quiet node is nonempty at θ₀ — the walk does).
- F2 re-audit: the registered VALUE-BASED vacuity test is
  exactly right (keeps violated slice-constants); the
  gradient-only variant machine-demonstrated WRONG (probe 7
  B5: margin 1 over an empty region) — the trap the main
  agent itself hit this window and caught at
  pre-registration. F2(iii)'s hyperplane parenthetical
  refined by a dated remark.
- Probe 7 (math/m007_sidefree_probe7.py) ALL PASS — 73
  checks: slice-lemma phenomena (A), node taxonomy battery
  + trap (B), cone-PL slopes incl. cap-active and silent
  directions (C), leaf firing (D), H1 root smoke test (E).
  Four pre-use corrections recorded (2 helper bugs, 1
  instance error, 1 call-site slip).
- Chunks: E25 #11, E22b #15, E26 #2 — ALL died silently
  (tallies 11/11, 15/15, 2/2; report-file absence verified
  first-hand). Never load-bearing.
- NEXT on the thread: matrix-case obstruction sharpening
  for H3/I1 (can the node-level E5 phenomenon be pushed to
  refute matrix-case per-level completeness, or does a
  one-sided analogue survive?); (I) decision-procedure
  packaging; keep retrying the three chunks.
- Session-21 ADDENDUM (later in the window): the k = 1
  matrix-case analog resolved into EXACT algebra (remark (η)
  in §6.7(I)): pinch value v(t) = t(A+tB)/(C+tD); A = 0 ⟺
  rigid common-velocity translation ⟹ v even-dominated
  (sign-stable) ⟹ silent dim-dip (1,0,1) or silent
  isolated-point (None,0,None) walls with ALL one-sided
  slopes zero — non-firing non-constant margins. E6's right
  side retro-explained as the (A=0,B=1,C=2,D=1) instance.
  The k = 1 analog now reduces to a JOINT 3-linear-condition
  satisfiability (pinch + both wall binders zero-drift)
  under cleanliness: construct the refuting family or prove
  the obstruction — the next main-line task.
- Session-21 ADDENDUM 2 (end of window): construction
  attempt on the (η) reduction → remark (θ): the wall-drift
  conditions dissolve (box slacks self-cap wall candidates
  at ≤ 0 — one silence condition, not three); all silent-dip
  routes tried are self-defeating (M′-pinch cleanliness
  obstruction; corner-pinch; B|_H-pinches force the new
  WALL-RIDING persistent-stratum mechanism; leaf
  vacuity-jump firings and child sign-flip firings in every
  route). CONJECTURE: the k = 1 analog is TRUE at d = 2 —
  matrix-case per-level completeness at d = 2, companion to
  the bias-case Theorem I. Next window: formalize the case
  analysis (i)–(vi) into a proof or find the surviving
  counterexample; probe 8 whichever way it lands.

## Session 22 (2026-11-19)

- Window opened per STATE: three audit chunks relaunched in
  background (E25 #12, E22b #16, E26 #3 with the
  (H)+(I) envelope) — all three died silently again
  (no reports; verified first-hand; tallies now E25 12/12,
  E22b 16/16, E26 3/3).
- MAIN LINE — the (θ) formalization, and it over-delivered:
  (1) Formalized the k = 1 firing lemma with two upgrades
  over the (θ) draft: margins near a collapse are finitely
  many RATIONAL crossing/clip values in the pinch gaps
  (rigidity ⟺ silence, NO (η) affine-in-(w,t) hypothesis
  needed — the bilinear case only changes the exact closed
  form, not the first/second-order structure); and ACTIVE
  entries automatically have nonzero restricted gradients
  (slice-constants never cut) ⟹ pinch children are
  θ₀-anchored tree children. Designed families W (dip) and
  W′ (isolated point) to machine-exercise both firing
  modes.
- (2) While pre-registering W′'s predictions, discovered W′
  IS A COUNTEREXAMPLE TO CONJECTURE H3 AS WRITTEN: clean
  parallel pair, s(t) = −t²/(1−t) EXACT — silent both
  sides, dims (None,0,None). Verified the registered H3
  statement has no proportionality exclusion; verified
  cleanliness analytically (interior witnesses ∀ t < 2/3);
  re-audited against route (a) (persisting-set margin
  m(1/4) = s(1/4) = −1/12 — (a) blind, not contradicted).
  The refutation resolves H3(d) (first s < 0 second-order
  departure, both-sided) and redirects the question: root
  FIRING is false in general; PER-LEVEL firing is the
  correct statement (W′ fires at depth 2).
- (3) Probe 8 written with all predictions pre-registered
  (hand-derived; docstring); three pre-use corrections:
  two root-LP sign errors caught by re-derivation against
  probe 7's part-E rows BEFORE the run; the node-margin
  domain convention decided (registered box-CONSTRAINED
  F2 definition for k ≥ 1; k = 0 evaluation) with the
  convention-distinction demo (C0) added; one machine-
  caught correction at run time (child-dim entry lists must
  include ALL node entries — P9 FAIL with the prediction
  correct; the omission is harmless exactly for
  stack-implied entries). RESULT: ALL PASS, 126 checks.
- (4) Registered: §6.7(H3-verdict) block + H3 status line
  (original preserved in a dated bracket); §6.7(ι) with
  Lemma I4 (PROVED, 4-step proof) + Corollary I5 (d = 2
  matrix per-level completeness PROVED modulo the (β) gap
  = H3′(c)) + the convention remark + honest scope; status
  header, ledger row, STATE finding 48 + session-22
  bracket; CRITIC-PROTOCOL tallies. Committed and pushed.
- NEXT: H3′(c) — the (β) gap (non-proportional pair, s
  silent, s ≥ 0 near, s > 0 arbitrarily near) is now the
  SOLE d = 2 residue and is load-bearing for matrix-case
  per-level completeness at d = 2; then d ≥ 3 (I1's
  failure first matters at k ≥ 2; new-branch escapes);
  side-free packaging; chunk retries with the extended E26
  envelope ((H3-verdict)+(ι)).

## Session 23 (2026-11-19)

- (1) Window open: relaunched the three audit chunks in
  background (E25 #13, E22b #17, E26 #4). ALL THREE died
  silently again (report files absent — verified first-hand;
  tallies E25 13/13, E22b 17/17, E26 4/4). Never
  load-bearing.
- (2) Main line: attacked H3′(c) — the (β) gap — in the
  riding-wall SANDWICH geometry. MID-DERIVATION SELF-CATCH:
  the first "matched-velocity" silence construction
  (b₁ = q(h*−b₀)) was an ALGEBRA ERROR — a dropped term
  qt(b₀−h*) in the down-side crossing value; corrected law
  s⁻(t) = qt[(b₀−h*)+b₁t]/(1−qt): FIRST-ORDER whenever the
  B-edge is strictly below the crossing height. The naive
  (β)-attempt therefore FIRES down (family V: s = t² up /
  −t down, clean). The self-catch happened at
  re-derivation time, BEFORE any machine run (the machine
  never saw the buggy prediction; probe 9's V1b would have
  FAILed it).
- (3) The corrected dichotomy, worked through completely:
  down-side silence forces the down binder to the crossing
  height at θ₀ — M′-cap ⟹ coincident-opposed with the up
  cap ⟹ UNCLEAN (family V′: the FULL (β) root signature
  s = t² both sides achieved but M′ dim 1); B-edge ⟹
  COLLAPSE (family Vc: quiet root s ≡ 0 under the rigid
  γ₁ = b₁ velocity match, branch M″_B dim-FLIP with silent
  margin t²/2, apex child triple-vacuity jump 1 → t² —
  Lemma I4's child-firing with a NON-proportional pair);
  anything else ⟹ first-order root firing. NEW FIRING MODE
  found and machine-verified (family V): a CONSTANT-dim
  k = 1 branch firing by the riding-wall VACUITY JUMP
  (W exactly-vacuous on the slice at t = 0: t_A(0) =
  (h*−b₀)/2 vs t_A = qγ₁t²/(1+qt) → 0; |Δ|/|t| → ∞) on
  the side where the ROOT margin is silent.
- (4) Probe 9 written with all predictions pre-registered
  (hand-derived closed forms for all three families in the
  docstring, including the (κ1) correction record). RESULT:
  ALL PASS, 134 checks, 0 FAIL, first run.
- (5) Registered: §6.7(κ) — Proposition κ (riding-wall
  sandwich exclusion; PROVED in the 1-parameter d = 2
  ansatz, registration-time adversarial self-audit:
  exhaustiveness of the binder trichotomy, the γ₁-vs-b₁
  sub-case map, in-range verifications for each closed
  form, b₀ > h* forces s(0) < 0); a dated pointer in (ι)'s
  honest scope; status header; ledger row; STATE finding 49
  + session-23 bracket + next-actions; CRITIC-PROTOCOL
  tallies. Committed and pushed.
- NEXT: (β) outside the sandwich ansatz (multi-contact
  geometries, apex-tangency openings, multi-parameter
  directions — the box-hosted down-side extension is a hand
  remark only), then d ≥ 3 (k ≥ 2 nodes); side-free
  packaging; chunk retries with the extended E26 envelope
  ((κ) added).

## Session 24 (2026-11-19): M007 §6.7(λ) — the (β) is REAL in
the matrix class (moving corner) and HARMLESS (probe 10)

- (0) Window open: three audit chunks relaunched per protocol
  (E25 #14, E22b #18, E26 #5) — all three died silently
  again (no report files; verified first-hand). Never
  load-bearing.
- (1) Main line: the (β) gap CORNER analysis (the θ₀-locus
  the apex of a transversal two-wall corner of R_{M′}).
  Designed the fixed-corner program: the first-order law at
  a corner (PROVED: s(t) = t·min(β₁) for t > 0 but
  t·max(β₁) for t < 0 + O(t²), with β₁ the co-moving bias
  slopes ∇σ⁰·c¹ + σ¹(c) — the MIN/MAX FLIP: two-sided
  silence forces β₁ᴬ = β₁ᴮ = 0); at a FIXED corner β₁ = 0
  plus the hug structure plus transversality gives the
  |u| ≤ tC|u| CONE SQUEEZE: every value-≥0 point is the
  corner itself, and s ≡ 0 EXACTLY — pinned-inert, (β)
  EXCLUDED at fixed corners. Probe 10 v1 written and run
  with families Y (fires, s = t), Y′ (pinned, s ≡ 0), X
  (scope control) — ALL PASS 266 checks (with the
  pre-registered corrections (p10-1)–(p10-4), all
  recorded in the docstring before use).
- (2) THE DISCOVERY (mid-write-up of the registration, the
  (λ2b) correction record): the planned claim — a FULL
  matrix-class corner exclusion — was WRONG. Re-deriving
  the co-moving bias slope exposed the moving-corner case:
  silence still forces β₁ = 0, but at a corner MOVING at
  first order this is RIGID TRACKING (the pair's edges
  ride the moving walls at matched velocity), and the
  co-moving bias is then EVEN QUADRATIC (β₂ = ∇σ¹·c¹ +
  ∇σ⁰·c², free to be positive) — affine wall motion ×
  affine coefficient motion = quadratic behavior: the
  (β) configuration REALIZABLE with genuinely θ-affine
  data. Recorded as the probe docstring (p10-5) discovery
  record BEFORE any registration; family Z′ designed and
  hand-derived in full (root s = t² exactly both sides,
  dims (2,2,0,2,2), M′ clean, det = −(1−t)² ≠ 0; branch
  frames/margins t²/(2−t) silent; apex margins t²/(1−t)
  with the t = 0 double-vacuity value 2).
- (3) Probe 10 v2: family Z′ added with ALL predictions
  pre-registered in the docstring; run — ALL PASS 337
  checks, 0 FAIL (first run; one post-run docstring
  correction (p10-6): an arithmetic slip in the
  pre-registered det value table — the FORMULA −(1−t)² was
  correct and is what the machine confirmed; the checked
  property (det ≠ 0) passed on the first run). Family Z
  (the quadratic-constant class: exactly the depth ≥ 1
  slicing class — frame motion × θ-dependent coefficients)
  machine-verified in v1 as the bridge specimen.
- (4) Lemma λ isolated and PROVED (k = 0 corner-apex
  double-vacuity firing): a k = 0 child whose θ₀ point is
  a transversal corner apex with both wall-values exactly 0
  (vacuous, dropped: box-only margin β* > 0) fires by the
  VACUITY JUMP (β* → ct^m, infinite slope) or empties,
  unless pinned-inert (values ≡ 0) — no fourth case
  (piecewise-rationality of the wall values along the
  moving point). This is the depth-2 firing mode of BOTH
  (β) specimens: I4 branch dim-flips (1,1,0,1,1) with
  silent margins + the apex jump. Per-level completeness
  holds in every specimen across probes 8–10; the (β)
  threat is realized by its own descendants.
- (5) Registered: §6.7(λ) — (λ1) first-order law (PROVED);
  (λ2a) fixed-corner exclusion (PROVED); (λ2b) the
  correction record (original wrong claim preserved);
  (λ3) families Z + Z′ (machine laws); (λ4) Lemma λ
  (PROVED) + the depth-≤-2 corollary; (λ5) the
  CLASSIFICATION CONJECTURE (every d = 2 matrix (β) fires
  at depth ≤ 2 — the new main-line target); (λ6) honest
  scope (quadratic-descent I4-extension audit OPEN).
  Dated brackets: (κ3) and (ι)'s honest scope updated
  (originals preserved); status header; ledger row; STATE
  finding 50 + session-24 bracket + next-actions;
  CRITIC-PROTOCOL tallies (E25 14/14, E22b 18/18, E26
  5/5). Committed and pushed.
- (6) The (λ6)(iii) I4-extension audit, CLOSED the same
  window: re-derived Lemma I4 against the
  quadratic-constant descent class. Findings: the PEAK
  IDENTITY (t_N = κ(t)·gap, κ = −a₁a₂/(a₁−a₂) > 0 — an
  identity valid in the bracketing, empty, and
  moving-gradient cases alike; repairs I4's step-(3)
  "fixed smooth function" phrasing to an equivalence), the
  ORDER-FREE child firing (step (4) needs only gap ≢ 0:
  the child fires with infinite slope at the gap's lowest
  nonvanishing order m ≥ 1; the k = 0 evaluation convention
  makes it robust to parent emptiness), and Corollary I4-q
  (PROVED: I4 verbatim-in-conclusion for the
  quadratic-constant class — and any bounded-degree
  polynomial θ-data). Probe 11 (families Q, Q2;
  predictions pre-registered): run-1 FAILED on a root-LP
  row encoding error (the b-sign flipped — the probe-8
  correction class; preserved verbatim), correction (p11-1)
  recorded, re-run ALL PASS 81 checks. Registered as
  §6.7(λ7) with dated brackets at (λ6)(iii) and I4's proof
  (originals preserved); STATE finding 51.
- (7) The (λ5) root-level attack, STARTED AND PARTLY CLOSED
  the same window: §6.7(λ8) — the ROOT-SHAPE DICHOTOMY
  (PROVED): any d = 2 clean non-proportional (β) locus is
  a corner-clamped POINT (wedge apex clamped by ≥ 2 walls)
  or a riding-wall SEGMENT (the pair edge forced to
  coincide with a wall by the supporting-line
  proportionality argument — an interior witness would give
  s(θ₀) > 0; the argmax is convex; same-zero-line affine
  forms are proportional); dim-2 loci impossible. And the
  CORNER CASE OF (λ5) CLOSED IN FULL GENERALITY (λ8b,
  assembled): two-sided silence + corner ⟹ rigid tracking
  (fixed corners are pinned-inert, contradicting (β)'s
  positivity); witnesses at s > 0 parameters cannot be
  wall-isolated (the wall-segment argument: along each
  wall the entries stay > 0 ⟹ dim R ≥ 1 near vs 0 at θ₀)
  ⟹ some branch non-locally-constant ⟹ I4-q ⟹ the apex
  child fires by Lemma λ unless pinned, and pinned keeps
  the sliver shut (s ≡ 0) — contradiction. Every
  corner-clamped (β) fires at depth ≤ 2, all
  moving-corner geometries (Z′ the machine specimen).
  Registered with the (λ5) dated bracket, the status
  header, the ledger row; STATE finding 52. The (λ5)
  RESIDUE: box-hosted riding walls (the pinned-inert
  conjecture: silence against a FIXED facet forces zero
  first-order edge motion) + multi-cap slivers +
  multi-parameter + d ≥ 3.
- NEXT: the (λ5) residue attack: (α) the box-hosted
  riding-wall pinned-inert lemma (the 1-d-along-wall
  squeeze — silence against a fixed facet, affine
  co-moving bias along the segment); (β) the multi-cap
  sliver writing (κ's crossing law per crossing, compound
  silence); then multi-parameter + d ≥ 3. Chunk retries
  with the extended E26 envelope ((λ) incl. (λ7)/(λ8)
  added); remaining threads: exp-023 coincidence law,
  Conjecture ε₁, adaptive leaf complexity, Claim-A,
  d ≥ 5 grids, multi-parameter d = 3, d ≥ 3 side-free.
- Session-24 continuation (2026-11-19, same window, second
  window-open): CHUNKS — three relaunches at window open
  (E25 #15, E22b #19, E26 #6 with the (λ)/(λ7)/(λ8)
  envelope). ALL THREE LANDED — the programme's first
  full three-chunk landing: E26 PASS (independent exact
  recompute of the peak identity on Q/Q2 + the Z′ laws,
  own script, all items MATCH); E25 FAIL on two prose
  count slips only (33/33 constancy → 32; 40/40 liveness
  events → 36), both verified first-hand against
  byte-identical re-runs, dated errata issued at both
  M007 locations — the audit mechanism catching record
  defects the main agent had not; E22b PASS (3808 +
  264/264 re-runs byte-identical; needed a
  session-continuation after ending mid-task). Reports:
  audits/scratch-critic/{e25,e22b,e26}_*.md, all verified
  on disk.
  MAIN LINE — the (λ5) residue item (α) CLOSED:
  §6.7(λ9) registered. The box-hosted riding case is
  INSIDE the κ ansatz: a box wall is an M′ entry with
  ZERO MOTION, w₁ = 0 / γ₁ = 0 are legitimate parameter
  values, every κ closed form degenerates continuously
  (the up product qγ₁t² → 0 exactly when the fixed cap
  degenerates the up-sliver to a point), and the
  crossing law never uses the wall's identity. Sub-case
  map: b₀ < h* fires down; b₀ = h* matched incl. the
  FULLY-STATIC box/box limit (quiet-ZERO — the
  conjectured "pinned-inert" outcome IS this case, hence
  MOOT as a separate lemma: not a (β) at all); moving
  cap ⟹ apex child fires at depth 2; binder at the
  crossing height ⟹ coincident-opposed UNCLEAN (and a
  box binder there impossible: facets at ±2, h*
  interior); anything else fires first-order. SECONDARY
  (dated correction (λ9b), machine-verified): the κ
  remark's parenthetical "a box slack never vanishes on
  the slice" is WRONG as stated — the RIDING facet's
  slack IS ≡ 0 on the coincident branch slice at t = 0
  (dropped by the registered value-based convention), so
  the branch vacuity jump fires VERBATIM with a
  box-facet riding wall; only the cap-side entry is
  wall-identity-specific. PROBE 12 (families VB, VBc —
  the box-hosted twins of V/Vc; predictions pre-registered
  before run-1): run-3 ALL PASS 88 checks; TWO preserved
  failed runs with dated docstring corrections:
  (p12-1) a cap-form encoding sign-flip (25 checks —
  caught pre-registration, predictions unaffected);
  (p12-2) a mis-predicted DOWN-side branch law (for
  t < 0 the facet slack is DECREASING, so the down-side
  tent peak is the B∩W crossing: t_A = −t FIRST-ORDER,
  not the up-side t²/(1+t); they coincide only at
  t = −1/2, masking the error at that grid point;
  conclusion unchanged — matches the registered κ(i)
  prose "O(|t|) down"). CONSEQUENCE: (λ5) is PROVED for
  corner loci (λ8b) + M′-hosted riding (κ) + BOX-hosted
  riding (λ9) = the FULL single-contact riding-wall
  class; honest residue: multi-cap slivers, 
  multi-parameter, d ≥ 3. Registration with
  adversarial self-audit (six audit points: no wall
  motion/M′-ness required anywhere in κ; the box-cap
  loophole checked at both boundary instances;
  translation covariance; the outside-the-ansatz
  geometries = exactly the surviving residue; the
  first-order down-side branch margin strengthens
  firing; frozen-version discipline with dated
  brackets). STATE finding 53.
- NEXT (updated): the (λ5) residue attack continues with
  (β) MULTI-CAP riding slivers (κ's crossing law per
  crossing; compound silence should tighten the
  exclusion — the κ-style sliver analysis with several
  caps binding simultaneously); then (γ) multi-parameter
  + d ≥ 3. NEW chunk candidates: (λ8) closure, (λ9)
  closure (both PROVED + probed, unaudited); E22b/E25/E26
  now all landed. Remaining threads: exp-023 coincidence
  law, Conjecture ε₁, adaptive leaf complexity, Claim-A,
  d ≥ 5 grids, multi-parameter d = 3, d ≥ 3 side-free.
- Session-24 continuation 2 (2026-11-19, same window): the
  (λ5) residue item (β) CLOSED — §6.7(λ10) registered.
  Derivation: in the multi-cap riding ansatz (finitely many
  affine caps, all other κ hypotheses unchanged), the
  effective cap cap(t) = min_i(h_i + γ_i t) is a finite min
  of affine forms — piecewise affine, hence affine near 0
  on each side — so κ's case analysis applies PER SIDE with
  the per-side binding cap. Sub-case map: a cap strictly
  below the crossing height empties the up side (the
  up-sliver lives only above h*); slack caps contribute
  constant-order positive values and never bind the peaks
  for small |t|; tying caps require the collapse b₁ =
  γ_bind on BOTH signs — a motion switch makes γ_bind
  non-constant across 0 and the mismatched side EMPTIES
  with the exact closed form s = (γ_bind − b₁)t; all tying
  caps sharing one motion = single-cap κ. NO clean
  multi-cap (β); the compound-silence intuition confirmed
  in the sharp per-side form. PROBE 13 (families MC0
  [below-cap: s⁺ = −t/2 at the cap-facet corner, s⁻ fires],
  MC1 [slack-cap: VB's laws verbatim at ±1/4 + the honest
  TS-boundary engagement at t = −1/2 where the doubled
  cap descends onto the tent: branch margin 1/4,
  pre-registered], MC2 [down-side switch kill: up quiet,
  down s = t < 0], MC2b [mirrored: down quiet, up s =
  −t < 0]): run-1 ALL PASS 60 checks, 0 corrections —
  every prediction confirmed first run. Registration with
  the seven-point adversarial self-audit (incl. the
  both-sides-quiet dichotomy: b₁ = γ_bind⁺ ∧ b₁ =
  γ_bind⁻ ⟺ no switch ⟺ single-cap; the scope honesty:
  apex-tangency openings + multi-parameter + d ≥ 3
  remain). STATE finding 54.
- NEXT (updated): the (λ5) residue is now APEX-TANGENCY
  openings (κ3's item: the wedge peeling off a wall it
  merely touches at the apex — both edges' tangent
  structure) + multi-parameter directions + d ≥ 3.
  The apex-tangency attack: classify the tangency
  degeneration (the A-edge tangent to the wall at the
  locus's end vs crossing it transversally — κ assumed a
  transversal crossing); the quadratic tangency law
  should give either first-order firing or the
  (λ2a)-style squeeze along the wall. NEW chunk
  candidates: (λ8), (λ9), (λ10) closures (all PROVED +
  probed, unaudited). Remaining threads: exp-023
  coincidence law, Conjecture ε₁, adaptive leaf
  complexity, Claim-A, d ≥ 5 grids, multi-parameter d = 3,
  d ≥ 3 side-free.
- Session-24 continuation 2, apex-tangency HAND SKETCH
  (UNREGISTERED — probe 14 comes first; recorded here as the
  derived attack plan). The κ3 "apex-tangency opening":
  the wedge apex grazing ONE wall (the locus = the apex
  point; NOT a corner clamp, NOT a riding segment —
  genuinely outside (λ8b)/κ/(λ9)/(λ10)). Setup: apex on
  the bottom facet, wedge opening DOWN (outside the box),
  so R_M(θ₀) = {apex} and s(θ₀) = 0. THE ROTATION
  DICHOTOMY (matrix class): the tongue (wedge ∩ box,
  above the facet) exists only if the cone tips up or the
  apex lifts off. (i) Any FIRST-ORDER rotation of an edge
  (coefficient motion a₁ ∦ a₀) gives a tongue of width
  ~4φ₁t at the box top: max-min ~ O(t): FIRST-ORDER:
  FIRES (excluded as (β)). (ii) No rotation (a₁ ∥ a₀ for
  both edges: pure translation): the apex motion must be
  along the facet to first order (else first-order
  poke/lift: fires/empties); THEN the second-order apex
  lift ε₂t² > 0 (the affine×affine co-moving composition,
  exactly Z′'s mechanism — the apex = the rational
  solution of the 2×2 affine system) opens a tongue of
  height ε₂t²: max-min ~ Cε₂t² BOTH SIDES: a SILENT-
  POSITIVE (β) CANDIDATE — the tangency twin of Z′, and
  the firing route is the SAME machinery: root dims
  (2, 0, 2) dip; branch dims (1, 0, 1) flip with a silent
  ~t² margin (the branch region = the t²-segment from the
  lifted apex down to the facet); I4 (PROVED, matrix,
  d = 2) fires the k = 0 child; the apex child's facet
  slack = ε₂t² ≠ 0 near (kept) vs vacuous at t = 0
  (dropped, box-only margin O(1)): the vacuity jump,
  slopes → ∞. So the EXPECTED OUTCOME: the tangency (β)
  is REAL (if realizable) and HARMLESS — the (λ5) pattern
  again. KEY REALIZABILITY QUESTION for probe 14: can the
  parallel-translation + along-facet + ε₂ > 0 conditions
  be met with clean M′ and det(t) ≠ 0? (The conditions
  are linear/affine except ε₂ which is quadratic — the
  same structure that produced Z′.) CONTROL FAMILIES: T′
  (first-order rotation: fires ~O(t)), T″ (pure
  translation, ε₂ = 0: s ≡ 0 quiet-zero: excluded), T
  (the lift: the (β) candidate + the depth-2 firing
  chain). NEXT: probe 14, pre-registered.
- Session-24 continuation 3 (2026-11-19, same window): the
  APEX-TANGENCY case CLASSIFIED — §6.7(λ11) registered, and
  with it the ONE-PARAMETER d = 2 (λ5) PROVED IN FULL
  (corollary λ11c). The work followed the recorded sketch:
  (a) the algebra of the co-moving graze solved exactly
  (the 2×2 affine system: q₁ = 0 is one linear condition;
  q₂ ≠ 0 REQUIRES coefficient motion — pure-bias families
  have apex linear in t; family T: α=1, β=0, b_A=−4,
  b_B=2 ⟹ apex lifts at t²/(1+t) both signs); (b) the
  rotation dichotomy: first-order departure fires/empties
  (T′: s = t exactly), pure translation is quiet-zero
  (T″: s ≡ 0, dims constant 0), the second-order lift is
  the genuine (β) (T: s = 2t²/(2+t) EXACTLY both sides,
  root dims (2,2,0,2,2), det = −2(1+t) ≠ 0, M′ = box
  clean); (c) the firing chain machine-verified: BOTH
  branches dim-flip silently (1,1,0,1,1) with EXACT
  t²-margins 2t²/(3(1+t)) (branch_A) and 2t²/(3+2t)
  (branch_B) — I4's hypothesis precisely — and the apex
  child fires by the facet-slack VACUITY JUMP (margin 2
  box-only at t = 0 [the facet slack exactly vacuous,
  dropped] → t²/(1+t) near, slopes 23/3 and 39/5 at ±1/4).
  The tangency (β) is REAL and HARMLESS — the third (β)
  specimen on record (Z, Z′, T), each firing at depth 2 by
  the same I4 + apex-child machinery. RECORD DISCOVERY: the
  (λ8a)(ii) point-locus enumeration was incomplete — the
  single-wall graze is a THIRD point-locus type (a
  straddling cone would give a segment locus; the one-wall
  point locus forces the full far-side cone): dated
  bracket issued; the (κ3) scope list bracketed (all its
  d=2 items now closed). PROBE 14: run-2 ALL PASS 79
  checks; run-1 preserved FAILED (correction (p14-1): a
  code-side dim-table mis-wiring — the (p10-4) class;
  every mathematical law passed on run-1). COROLLARY
  (λ11c): for 1-parameter θ-affine data at d = 2, clean,
  non-proportional, EVERY silent-positive (β) fires at
  depth ≤ 2 — assembled from λ8b (corners) + κ/λ9/λ10
  (riding walls, all hostings, multi-cap) + λ11
  (tangency). Honest residues: MULTI-PARAMETER directions
  (the silence conditions are direction-wise; the
  uniformization question is the next main-line target)
  and d ≥ 3 (incl. the M′-hosted tangent-wall extension,
  hand-labeled). STATE finding 55; the (λ8a)(ii) and (κ3)
  brackets; status header addendum 3; ledger row.
- NEXT: the MULTI-PARAMETER uniformization attack: given
  a (β) silent along a LINE θ₀ + t·d for every direction
  d (the true (β) definition is the 2-sided silent-positive
  condition in the FULL parameter space — the 1-parameter
  families are directional slices), does the directional
  analysis uniformize? The natural route: the (λ1) min/max
  flip and the co-moving calculus are direction-wise
  linear conditions; the (β) forces them for ALL d —
  overdetermined ⟹ the rigid-tracking/collapse structure
  becomes CONSTRAINED to a fixed linear subspace of
  motions ⟹ either the configuration is pinned (s ≡ 0 in
  a neighborhood) or some direction fires. Candidate
  statement (multi-parameter (λ5)): a clean d=2 matrix
  (β) (silent-positive in a full neighborhood
  parametrization) fires at depth ≤ 2 — attack via the
  direction-space linear algebra at each contact type.
  Chunk results (E27/E28) to be processed on landing.
  Remaining threads: exp-023 coincidence law, Conjecture
  ε₁, adaptive leaf complexity, Claim-A, d ≥ 5 grids,
  multi-parameter d = 3, d ≥ 3 side-free.
- Session-24 continuation 4 (2026-11-19, same window): the
  MULTI-PARAMETER (λ5) hand sketch (UNREGISTERED — probe 15
  comes first). The question: (λ11c) is 1-parameter (per
  directional slice); does the FULL multi-parameter (β)
  (s(θ₀) = 0, s ≥ 0 near, s > 0 arbitrarily near, and
  SILENCE s = o(|θ−θ₀|) in every direction) fire at depth
  ≤ 2? THE OBSTRUCTION (why it is NOT an immediate
  corollary): a naive per-direction argument fails against
  the cusp pathology — a semialgebraic s can be
  silent-in-every-direction with every LINE through θ₀
  quiet-zero while s > 0 inside a curved cusp (e.g. s =
  max(0, min(θ₂, θ₁²−θ₂)) on θ₁ > 0: positive in
  {0 < θ₂ < θ₁²}, ≡ 0 on every line). THE ROUTE AROUND IT
  (three pieces, all provable):
  (A) THE NO-THIRD-ORDER LEMMA (LP-basis argument): for
  θ-AFFINE data, every directional germ s(θ₀+td) is
  piecewise (degree ≤ 2 polynomial)/(polynomial nonzero at
  0) — because the sliver/tongue/margin LP has an affine
  constraint matrix: on a fixed optimal basis, value =
  c·adj(B(t))·b(t)/det(B(t)) with B, b affine ⟹ the
  numerator has degree ≤ 2 — hence the germ's leading
  order is 1, 2, or it is ≡ 0: THIRD-AND-HIGHER-ORDER
  SILENT-POSITIVE GERMS ARE IMPOSSIBLE. The cusp pathology
  needs order ≥ 3: killed.
  (B) THE UNIFORM JET IDENTITIES: every first-order
  silence condition in the 1-parameter case maps is a
  LINEAR identity in the direction d (the data's ∂_θ-jets
  contracted with d: the min/max flip's β₁(d), the
  collapse conditions b₀(d) = h*(d), γ_bind(d) = b₁(d),
  the tangency lift q₁(d) = 0). Silence in EVERY direction
  forces these identities for ALL d — i.e. the rigid-
  tracking/collapse conditions hold as identities on the
  jets, independent of direction; the contact type is a
  direction-independent property of the θ₀ configuration.
  On the rigid/collapse locus, the per-direction
  second-order coefficient is a fixed QUADRATIC FORM Q(d)
  in d (the co-moving products are quadratic in the jets),
  with Q ≥ 0 (positivity along lines), and riding-wall
  configurations are quiet-zero in every direction on the
  collapse locus (no multi-parameter riding (β) at all).
  (C) THE VANISHING ARGUMENT: if Q ≡ 0, then by (A) every
  line's germ is ≡ 0, so s(θ) = 0 for every point near θ₀
  (each point lies on a line) — contradicting positivity.
  Hence Q ≢ 0: some direction d₀ has Q(d₀) > 0: the slice
  along d₀ is a genuine 1-parameter (β): (λ11c) fires it:
  some θ₀-anchored node's margin departs non-silently
  along d₀ — the multi-parameter FIRING.
  CONCLUSION (sketch level): the multi-parameter (λ5) at
  d = 2 follows from (λ11c) + (A) + (B) + (C); the (β)s
  live only at corners and tangencies, with a quadratic-
  form positivity cone. OPEN ITEMS before registration:
  the precise statement + proof of (A) (basis selection at
  0±, the denominator's nonvanishing on the germ's side);
  the uniform (λ1)-flip statement in (B) written per
  contact type; the interaction of (A) with the branch/
  child margins (the same lemma applies per node — the
  margins are the same LP-structured functions, so their
  directional germs are also order ≤ 2 or ≡ 0: the I4/
  vacuity-jump machinery is per-direction and uniform).
  PROBE 15 plan: a 2-parameter corner (β) (Z″: Z′ with the
  wall motion and coefficient motion split into two
  independent parameters): verify s = a Q-form + o(|θ|²)
  with the predicted Q; the directional slices' closed
  forms; the firing node's margin departing along the Q>0
  cone; plus a 2-parameter tangency T₂ likewise.
- NEXT: probe 15 (pre-register, run), then register (λ12)
  with the (A)/(B)/(C) lemmas; then d ≥ 3. Chunk results
  (E27/E28) processed on landing.
- Session-24 continuation 5 (2026-11-19, same window): the
  MULTI-PARAMETER (λ5) at d = 2 CLOSED — §6.7(λ12)
  registered, and with it the FULL d = 2 corollary (λ12c):
  every clean, non-proportional, θ-affine (β) at d = 2 —
  one-parameter OR multi-parameter — fires at depth ≤ 2.
  TWO HONEST CORRECTIONS to the continuation-4 sketch,
  registered inside (λ12): (a) the directional coefficient
  c(d) is 2-homogeneous PIECEWISE-quadratic across type
  strata, NOT necessarily a single quadratic form — the
  machine specimen Z″ exhibits exactly the piecewise case
  (c(d) = min(d₁², d₂²)); (b) the sketch's LP-basis
  no-third-order argument is INSUFFICIENT as written (a
  3×3 lifted basis has numerator degree ≤ 3, which would
  NOT exclude t³-leading silent-positive germs) and is NOT
  used — the exclusion rests on the PROVED per-type closed
  forms, whose numerators are products of first-order jet
  factors (linear in θ), hence quadratic in θ. The
  assembly: silence in every direction forces the
  rigid/collapse jet identities identically (they are
  direction-linear); positivity excludes Q_S ≡ 0 on all
  adjacent strata (else s ≡ 0 on a neighborhood, since
  each near point lies in a stratum whose closed form is
  identically zero); a stratum with Q_S ≢ 0 gives a
  two-sided positive direction whose slice is a genuine
  1-parameter (β) in the same θ₀-local type — (λ11c)
  fires it. PROBE 15 (run-1 ALL PASS 279 checks, 0
  corrections): Z″ — the GENUINE 2-parameter corner (β)
  (walls x₂ ≥ t₁, x₁ ≥ t₂ moving independently; s =
  min(t₁², t₂²) EXACT on the 5×5 grid; the axes are
  kernel QUIET-LINES — the cusp pathology's
  all-lines-quiet case is real here but positivity lives
  off the axes, exactly as the architecture predicts; root
  dims 2 → 1 (axes) → 0 (origin) — the stratum structure;
  branch dims governed by the OPPOSITE parameter; branch
  margins min(t₂²/(2−t₂), t₁²/(1−t₁)) with the F-vacuous
  drop on the t₁ = 0 rows; the apex child's DOUBLE-VACUITY
  JUMP 2 → min(t₁²/(1−t₁), t₂²/(1−t₂)) at (0,0)); T₂ (the
  tangency representative, honest reparametrization
  s = t₁−t₂: rank-1 quadratic-form coefficient
  c = (d₁−d₂)², the quiet diagonal kernel); T₃ (the
  INDEFINITE control: c = d₁(d₁−d₂), s =
  2t₁(t₁−t₂)/(2+t₁) exact at 11 points, < 0 on the cone
  {t₁(t₁−t₂) < 0} — the c ≥ 0 constraint is load-bearing,
  T₃ is NOT a (β)). Chunk news: E28 LANDED (PASS, 0
  mismatches, two independent exact methods; it found and
  fixed a sign error in its own cross-check LP — the
  registered (λ9)/(λ10) laws unaffected); E27 died silently
  twice, relaunched (in flight). STATE finding 56; status
  header addendum 4; ledger row; (κ3)-consequence bracket.
- NEXT: the (λ5) residue is d ≥ 3 ONLY. The natural attack:
  (a) the d = 3 geometry inventory (the locus shapes: the
  (λ8a) dichotomy becomes point / segment / 2-face; the
  contact types: corners, edges, riding 2-walls, tangency
  to faces/edges); (b) the k ≥ 2-node matrix cases (I1's
  failure at k ≥ 2 — the known obstruction); (c) the
  per-type closed-form port (the quadratic-numerator
  structure should carry: the numerators are still jet
  products). Remaining threads unchanged: exp-023
  coincidence law, Conjecture ε₁, adaptive leaf
  complexity, Claim-A, d ≥ 5 grids, multi-parameter d = 3
  families.
- Session-24 continuation 6 (2026-11-19, same window, chunk
  news): E27 LANDED — VERDICT PASS (third attempt, via
  session-continuation completing the scaffold report): the
  (λ8a) dichotomy re-derivations SOUND, the (λ8b) chain's
  every ingredient located and PROVED ((λ1), (λ2a), Lemma
  λ/(λ4), I4-q/(λ7c), Prop F1), the conclusion-follows check
  passed, and the (λ8a)(ii) third-point-locus bracket
  verified present with sound reasoning. With E27+E28 both
  landed this window, the (λ8)/(λ9)/(λ10) closures are ALL
  chunk-audited; (λ11)/(λ12) are the next window's chunk
  candidates. Window closes: HEAD ec9d5c4 + this record
  commit; probes 7–15 ALL PASS; the (λ5) residue is d ≥ 3
  only.

## Session 25 (2026-11-19): M007 §6.7(λ13) — the d ≥ 3 scope OPENED

- Window open: chunk launches E29 (the (λ11) laws recompute)
  + E30 (the (λ12) laws recompute) — both LANDED on first
  launch, both PASS (reports on disk, read first-hand; see
  CRITIC-PROTOCOL session-25 window 1). The
  (λ8)/(λ9)/(λ10)/(λ11)/(λ12) closures are now ALL
  chunk-audited.
- Continuation 1 (the main line, d ≥ 3): the first question
  is the d = 3 locus-shape dichotomy — the (λ8a) lift. Hand
  derivation: L = argmax min(σA, σB) convex; L ⊆ plane_A ∪
  plane_B; the strict-interpolation argument kills
  both-planes loci (L in ONE plane or the dihedral line);
  the ball-cover argument kills dim 3; and dim 2 forces the
  RIDING coincidence via a NEW argument that is SIMPLER
  than the d = 2 endpoint enumeration: at a rel-int point
  with σ_bB > 0 (exists by non-proportionality + hull
  openness), p is a region boundary point, an active wall
  exists, and p ± εv ∈ L for every hull direction v forces
  ∇g·v = 0 — EVERY active wall's plane contains the 2-dim
  hull, hence coincides with the pair's plane (two distinct
  planes meet in ≤ a line). The pair at d = 3 intersects in
  a LINE: the apex point becomes the APEX LINE; taxonomy
  (descriptive): 2-face riding, segment (thin riding piece /
  dihedral-edge with end-clamps), point (clamped / tangent /
  in-plane / vertex).
- Family design, by hand before any machine: P3 = the
  PRODUCT Z′ × free line (does the d = 2 machinery carry,
  at what depth, with which dims?) — s = t² verbatim; the
  θ₀ region is the apex LINE (root dims dip to 1, not 0);
  branch_A flips 2→1 silently; the child is the LINE node
  with CONSTANT dims and the double-vacuity jump 2 →
  t²/(1−t) — the free direction never pinned, firing depth
  STAYS 2. C3 = the GENUINE specimen (B = (1−t)x₁ + t·x₂ −
  t couples the third coordinate; a crossing wall x₂ ≥ 0
  clamps the apex line to a segment): s = t² both sides;
  branch_A margins per-side (up: the THREE-WAY tent t²/2 —
  a genuinely d=3-specific coefficient; down: t²/(1−t));
  child jump 1 → t²-side values (F, G₁ vacuous at t = 0,
  G₂ LIVE).
- Probe 16, the honest run record: run-1 FAILED 25 — (p16-1)
  code-side: the child frame must stack [A, B] (frame_ok
  requires len(Z) = d − #stack; the (p14-1) wiring class),
  and (p16-2) a slope-table transcription swap; every
  wiring-independent law PASSED on run-1. Run-2 FAILED 2 —
  (p16-3) GENUINE prediction error: my t²/2 tent law was
  derived under the t > 0 sign structure; at t < 0 the
  x₂-coefficient of −B flips sign, the tent topology
  changes (x₂ → the box cap; the F-const binds): the
  down-side law is t²/(1−t). The probe CAUGHT it — the
  discipline working. Lesson recorded: check the tent
  TOPOLOGY per sign. Run-3 ALL PASS 108 checks. Failed runs
  preserved.
- Registered (λ13) in M007 §6.7 (Part A dichotomy PROVED +
  Part B specimens + Part C run record + Part D seven-point
  adversarial self-audit + (λ13c) corollary with explicit
  NOT-claimed scope); status header addendum 5; ledger row;
  STATE finding 57 + in-flight/next-action brackets.
- NEXT (the d ≥ 3 attack, ordered): (a) the RIDING-2-FACE
  (β) law — the film-over-a-facet geometry (thickness
  affine in the two along-plane coordinates; the κ-structure
  at the crossing LINE; the max over the 2-face polygon at
  a vertex: predict the co-moving composition is needed
  again); (b) the k ≥ 2-node matrix obstruction (I1's
  failure at k ≥ 2 — the known gap; the P3/C3 specimens
  only exercised k = 1 line-nodes so far); (c) the per-type
  closed-form port (the numerators are still jet products —
  quadratic in θ — so the (λ12) germ architecture may be
  dimension-blind; the multi-parameter assembly would then
  carry); (d) the depth question for general d (P3 suggests
  the along-line direction never pins — probe it). Chunk
  candidate for next window: (λ13)/probe 16 recompute.
  Remaining threads unchanged: exp-023 coincidence law,
  Conjecture ε₁ (M005 §6.5), adaptive leaf complexity (M006
  §7.4), Claim-A formal proof (exp-016), d ≥ 5 full grid
  lines, multi-parameter d = 3 families.
- Continuation 2 (same window, the SECOND d ≥ 3 unit):
  the riding-2-face geometry — the (λ13)(a4) shape made
  concrete. Design by hand from the (λ9)/(λ10) template
  (probe 12's VB/VBc re-read first): the pair's A-plane
  rides the box facet x₁ = 2; B crosses the facet in a
  line; the tilt along either facet direction is the
  genuinely-d=3 branching. Three families derived fully
  by hand before the machine: F3a (transverse tilt,
  uncapped — the film reaches the far box facet at
  first order: s⁺ = t, s⁻ = min(−3t, 1), the reach
  coefficient 3, saturation at the B-cap); F3b (capped
  tilt — the κ up-product s⁺ = t² verbatim; the down
  reach still first-order); F3c (the full collapse, the
  VBc twin — B's zero plane = the cap2 plane at all t:
  root quiet s ≡ 0 over the 2-dim sliver; branch_A
  quiet via the B/C2 OPPOSED pair (VBc-C5 one level
  up); the branch_B line node fires at depth 2 via the
  (λ9b) facet-slack vacuity jump).
- Probe 17, the honest run record: run-1 FAILED 11 —
  (p17-1) code-side, the (p12-1) class AGAIN: the LP
  row constant-sign convention inverted for σ = +1
  pairs and cap walls (probe 16 used σ = −1 pairs
  whose rows I had copied; writing σ = +1 rows from
  scratch I negated the RHSes; the cap row ran
  backwards: x₂ ≤ −1−t); (p17-2) GENUINE prediction
  error, the (p16-3) class extended: the F3c branch_B
  tent at t = 0 forgot the LIVE CONSTANT box slack
  2−x₃ = 1, which caps the C-tent peak 3/2 at 1 — the
  jump is 1 → t² (slopes 15/4). LESSON recorded: in a
  node margin, enumerate ALL live constant entries —
  a constant caps the tent even when it never crosses
  anything. Run-2 ALL PASS 160 checks; run-1
  preserved.
- Registered (λ14) in M007 §6.7 (Part A the three
  geometries + (λ14c) the no-clean-(β) corollary +
  Part B the general vertex-reduction architecture at
  DRAFT level with named rigor gaps (LP vertex
  projection; all-quiet ⟹ collapse; multi-cap; k ≥ 2
  nodes) + Part C the run record + Part D the
  seven-point adversarial self-audit); status header
  addendum 6; ledger row; STATE finding 58.
- The d = 3 picture after two units: every contact
  type now has machine specimens — corners/genuine
  edges (P3/C3: the (β) REAL, HARMLESS at depth 2) and
  the riding 2-face (F3a/F3b/F3c: no clean (β), fires
  or quiet-zero) — and no NEW silent mechanism has
  appeared at d = 3. The classification (λ5) at d = 3
  reduces to: the general vertex-reduction exclusion +
  the k ≥ 2-node matrix obstruction + the per-type
  closed-form port + the multi-parameter assembly.
- NEXT: (a) the (λ14) general exclusion (the
  vertex-projection lemma + the all-quiet forcing —
  both are clean affine-geometry arguments, the
  natural next hand unit); (b) the k ≥ 2-node matrix
  obstruction (I1's failure — the only known genuine
  gap in the walk machinery); (c) chunk candidates
  (λ13)/(λ14) at next window open. Remaining threads
  unchanged: exp-023 coincidence law, Conjecture ε₁
  (M005 §6.5), adaptive leaf complexity (M006 §7.4),
  Claim-A formal proof (exp-016), d ≥ 5 full grid
  lines, multi-parameter d = 3 families.
- Window-close addendum: E31 (the (λ13)/probe 16 laws)
  and E32 (the (λ14)/probe 17 laws) LAUNCHED as
  background recompute chunks at window close (the
  mid-window launch practice that worked for E27/E28);
  reports to be verified first-hand at next window open.
  Window closes: HEAD cff1bd5 + this record commit;
  probes 7–17 ALL PASS; tree clean.
- Chunk news (same window, post-close): E32 LANDED —
  VERDICT PASS (the (λ14)/probe 17 laws: 8 items, 40/40
  exact recomputes MATCH, incl. the (p17-2)-corrected
  F3c branch_B value of exactly 1); report
  e32_m007l14_report.md verified first-hand. E31 (the
  (λ13)/probe 16 laws) still in flight.
- Chunk news (same window, final): E31 LANDED — VERDICT
  PASS (the (λ13)/probe 16 laws: 30/30 exact recomputes
  MATCH, incl. the (p16-3) per-side tent-topology law
  independently reproduced and the t = 0 double-vacuity
  child values 2 and 1 re-verified with explicit
  witnesses); report e31_m007l13_report.md verified
  first-hand. Both window chunks (E31/E32) landed on
  first launch; the (λ13)/(λ14) registrations are now
  chunk-audited. Recompute-type chunk score this
  session: 6/6 first-launch PASS (E27 continued aside —
  it was a hand-derivation chunk).
- Continuation 3 (same window, the THIRD unit — the
  architecture unit): the k ≥ 2-node matrix obstruction
  CLARIFIED into the (λ15) reduction. Read the full d = 2
  matrix-case chain first ((γ) → (ζ) → (η)/(θ) → (ι): I4 +
  I5) and verified line-by-line: Theorem I's text is
  dimension-free (I2's core verbatim: "an LP with θ in the
  right-hand sides only" — no d anywhere), (λ5)/(λ12c) is
  MATRIX-class-inclusive, and the k ≤ 1 trichotomy is
  case-free. Then re-ran I5's proof trace at d = 3 and
  found exactly ONE break: the branch B* is a k = 2 node
  (I4 is k = 1; I2's concavity is bias-only; the k ≤ 1
  trichotomy fails at k = 2 — dim 2 ∧ t = 0 is possible,
  the (λ13c)/(λ14) collapse geometries being instances).
  RESULT: d = 3 matrix completeness = GAP A (the k = 2
  firing lemma) + GAP B (the (λ13)/(λ14) root-(β)
  program) + the case-free levels; the BIAS case = GAP B
  alone. UNIFYING OBSERVATION: GAP A ≡ the "per-type
  closed-form port" — the k = 2-node margin (max over a
  MOVING polygon slice of a many-entry min) is exactly
  the depth-1 object GAP B needs (probe 16/17's branch
  margins are its first machine instances); the d = 2
  (λ9)/(λ10)/(λ12) machinery re-runs RELATIVE to the
  polygon with three named novelties (many-entry mins;
  moving walls; the k = 2 trichotomy failure). Also
  derived at draft level: I4's port to d = 3 k = 1
  nodes — two box-geometry wrinkles (edge-point
  endpoints: two co-vanishing slacks; single-point
  slices force box VERTICES: three co-vanishing slacks,
  since a line meets a 3-box in one point only at an
  extreme point), both resolving through the same
  sign-flip/stationary-jump dichotomy; probe-18
  candidacy: edge-endpoint + vertex families.
- Registered (λ15) in M007 §6.7 (Parts A/B/B′/C/D); an
  insertion mistake (the addendum landed mid-ledger-row)
  was caught immediately by inspection and fixed in the
  same edit sequence (the row now carries the two-gap
  organization; addendum 7 sits after addendum 6 in the
  status header); ledger row sources extended to
  (λ15); STATE finding 59 + the (λ5)-item bracket
  reorganized around GAP A/GAP B.
- E31 LANDED mid-unit: VERDICT PASS (30/30 exact
  recomputes, independent coordinate-space cross-checks,
  the (p16-3) per-side law reproduced, the t = 0
  double-vacuity child values re-verified with explicit
  witnesses); report verified first-hand. Both window
  chunks (E31/E32) first-launch PASS; with E27–E32 every
  M007 machine law family (λ8)–(λ14) is chunk-audited.
- NEXT (in order): (1) GAP A's first per-type k = 2
  closed forms — probe 18 (the I4-d3 wrinkle families:
  edge-endpoint + vertex collapses at k = 1 first since
  they are fully derived, then the k = 2 crossing/wall-
  clip laws); (2) GAP B's vertex-reduction (the (λ14)
  draft gaps); (3) the multi-parameter assembly. The
  remaining threads unchanged: exp-023 coincidence law,
  Conjecture ε₁ (M005 §6.5), adaptive leaf complexity
  (M006 §7.4), Claim-A formal proof (exp-016), d ≥ 5
  full grid lines.
- Probe-18 design start (hand, same window, recorded for
  the next unit): the EDGE-ENDPOINT geometry. Line
  L₀ = p + R·u with p = (2, 2, 1) an edge point, u =
  (1, 1, 0) (inward for r < 0): S₀ = L₀ ∩ box = r ∈
  [−4, 0], p the endpoint. DESIGN OBSERVATIONS: (i) on
  the PARENT line the two adjacent slacks (2−x₁, 2−x₂)
  coincide as functionals of r (both = −r) — any two
  affine functions of one parameter vanishing at p are
  automatically proportional, so the parent-side
  rigidity sees ONE effective gap (simpler than the
  (λ15)(c1) sketch suggests); the wrinkle's genuine
  content lives in the CHILD's 3-dim slide z(θ) =
  H_θ ∩ {e = 0}, where the two slack gradients (−1,0,0),
  (0,−1,0) are INDEPENDENT functionals of the
  displacement z − p (as registered in (λ15)(c1)). (ii)
  The child margin at p: the live CONSTANTS 2−x₃ = 1,
  x₃+2 = 3, x₁+2 = 4, x₂+2 = 4 are kept and the tent
  is capped by 2−x₃ = 1 — the (p17-2) lesson applies
  verbatim at k = 1 vertices/edges: enumerate the live
  constants before claiming any child jump value. (iii)
  The single-active collapse: e = r (zero at p, outward)
  gives region {r ≥ 0} ∩ [−4, 0] = {p} at t = 0 — the
  case-(B) shape; the stationary-jump variant needs the
  child's gap entry ≢ 0 near (the re-opening of the
  region along the line is O(t²) — the rigid
  common-velocity condition on the effective gap).
  Remaining design work: the full host system (the
  quiet root + the branch planes whose intersection is
  L_t + the entries), the moving-line parametrization
  L_t (matrix data: the slice plane(s) must move so the
  child slide is nontrivial), the vertex-family analog
  (p = (2,2,2), three slacks), and the sign-flip
  variant (nonzero slide velocity).
- Continuation 4 (same window, the FOURTH unit): family
  D1 designed, probed, and registered as (λ16). The
  design went through TWO sign errors caught by the
  hand-derivation discipline (witness-point feasibility
  re-checks): (i) the t < 0 side condition on R_M
  inverted (t(x₃−1) ≥ 0 ⟺ x₃ ≤ 1 for t < 0) — briefly
  made the family look like a root-quiet persistent-zero
  with an empty down side; corrected: R_M 3-dim both
  sides, s⁻ = −3t first-order (the family fires at the
  root: NOT a (β)); (ii) the leaf-system solve with
  t(x₃−1) = −t² — briefly produced a W′-type sign-flip
  leaf; corrected: q(t) = (−2, −2+t², 1+t) stays in the
  box, the leaf fires the W-type positive jump. Both
  recorded in the probe docstring BEFORE run-1.
- Probe 18: run-1 ALL PASS 99 checks, ZERO corrections —
  the first clean first-run since probe 15. Post-run
  code-side fix (no law affected): two trivially-true
  placeholder slope checks replaced by exact
  slope-identity checks (branch_B 29/5 and 18/5; leaf
  15/4); re-run ALL PASS 99; the preserved output is the
  fixed version.
- The D1 law set (all machine-confirmed): the κ s-law is
  STRATUM-BLIND (s⁺ = t², s⁻ = −3t from the box-edge
  stratum — the F3b two-side law, dims (3,3,1,3,3),
  R_M(0) = the box EDGE segment); branch_A quiet via the
  region-on-the-entry's-zero-set structure (the
  t-CANCELLATION on the slice: B = −2x₁−4); branch_B =
  the box-wall-riding line (x₁+2 vacuous at all t)
  firing the (λ9b) κ jump 3/2 → t²/(1+t) at depth 1;
  the LEAF: the (λ15)(c1) two-slack split, stationary
  variant (x₁+2 rides, x₂+2 opens at t²; along-edge
  slide velocity (0,0,1); W-type jump 1 → t², dim
  constant 0) + the LEVEL-DISTINCTION machine-witnessed
  (the same point quiet at k = 1 — live entries B and
  x₁+2 cap the chord max-min at 0 — and jumping at
  k = 0 — both entries vacuous at the point-slice).
- Registered (λ16) in M007 §6.7 (Parts A/B/C: the laws +
  the honest run record + the seven-point self-audit);
  addendum 8; ledger row; STATE finding 60. The GAP B
  dihedral port: three machine families, all
  κ-conforming (P3/C3 + D1). The (λ15) probe-18
  candidacy PARTIALLY discharged: the (c1) stationary
  variant done; the (c1) SIGN-FLIP variant and the (c2)
  VERTEX family remain.
- NEXT: (a) the (c1) sign-flip + (c2) vertex families
  (completing the I4-d3 wrinkle corroboration — small
  designs, the D1 machinery reuses directly); (b) GAP
  A's first per-type k = 2 closed forms (the moving-
  polygon crossing/wall-clip laws); (c) E33 chunk
  candidacy (the (λ16)/probe 18 laws, recompute-type) at
  next window open. Remaining threads unchanged: exp-023
  coincidence law; Conjecture ε₁ (M005 §6.5); adaptive
  leaf complexity (M006 §7.4); Claim-A formal proof
  (exp-016); d ≥ 5 full grid lines; multi-parameter
  d = 3 families.
- Window state: probes 7–18 ALL PASS at this checkpoint
  (the full suite re-verified); E33 (the (λ16)/probe 18
  laws, recompute-type) LAUNCHED as a background chunk;
  report to be verified first-hand on landing. HEAD
  a7b277c + this record commit; tree clean.
- Chunk news: E33 LANDED — VERDICT PASS (the (λ16)/D1
  laws: 8/8 steps MATCH, incl. the t-cancellation
  verified symbolically, both branch_B crossing laws,
  and the leaf values t = 0 → exactly 1, t = 1/4 →
  exactly 1/16); report verified first-hand.
  Recompute chunks now 7/7 first-launch PASS this
  session (E29–E33); all machine law families
  (λ8)–(λ16) chunk-audited.
- D2 design notes (hand sketch, recorded for the next
  unit — the (c1) SIGN-FLIP variant): to make the
  leaf/branch crossing line EXIT the box wall at FIRST
  order (the W′-mechanism at an edge), the added
  t-term must NOT vanish on the crossing wall. D1's
  t-structure cancels on {A = 0} (B|slice = −2x₁−4),
  keeping the ride exact; adding +t(x₁+2) to B is
  INVISIBLE (≡ 0 on {x₁ = −2} — the degenerate lesson:
  the crossing stays x₁ = −2 identically); adding
  +t·x₂ breaks the cancellation: B|slice = (t−2)x₁−4+
  t²(x₃−1), the crossing x₁ = (4−t²(x₃−1))/(2−t) ≈
  −2−t+O(t²): x₁+2 ≈ −t: FIRST-ORDER exit through the
  x₁-wall (t > 0: outside; t < 0: inside) — the
  sign-flip candidate D2: A = x₁−x₂+t(x₃−1), B =
  −x₁−x₂−4+t(x₃−1)+t·x₂, region box ∩ {x₃ ≤ 1+t}.
  Full law set (root s, dims, branch margins, the
  leaf sign flip c → −O(t) with the dim flip 0 →
  None) to derive from scratch next unit — the D1
  workflow verbatim. The (c2) VERTEX family (a k = 1
  chord collapsing to a box VERTEX with three
  co-vanishing slacks): same workflow.
- Continuation 5 (same window, the FIFTH unit): family D2
  designed, probed, and registered as (λ17) — the (c1)
  sign-flip question RESOLVED for the D1 stratum class. The
  design discovered the PIVOT DICHOTOMY: up-side root silence
  forces β₀ = 0, which forces the leaf velocity
  (−α₀/2, +α₀/2, 1) — equal-and-opposite adjacent-slack
  motion — so a ONE-SIDED first-order leaf exit is impossible
  (the d = 2 W′ does not port to the d = 3 edge); the two
  variants are D1 stationary (opens at t²) vs D2 pivot (exits
  through both adjacent walls on opposite sides). D2 = D1
  with A := x₁−x₂+t·x₃ (the α ≡ 1 perturbation on the
  NON-BINDING form: s⁺ = t² intact). New machine laws: the
  branch_A stratum flip (dim 1 → 2 down / None up; the
  W′-type sign-flip margins with asymmetric slopes 1/3, 1);
  the branch_B broken ride (live-constant cap |t|/2: the
  inverted vacuity jump 3/2 → |t|/2; up-side None — the line
  entirely outside the box); the N closing window (region
  nonempty iff t = 0 or t ≤ −1/2; non-monotone margins); the
  leaf pivot table with the t = −1/2 on-wall re-entry (the
  vacuous dropped slack ⟹ margin 1/4, not 0).
- Probe 19: run-1 109/110 — the single failure (p19-1): the
  leaf down-slope constant 17/2 mis-stated (correct 17/4; a
  derived-constant slip; every substantive law passed);
  run-1 preserved as -run1-FAILED.txt; correction dated in
  the docstring; run-2 ALL PASS 110. Three derivation-time
  errors caught pre-registration (recorded in the docstring):
  the +t·x₂/+t·x₁ root-death tension (which LED to the
  dichotomy), the v₂ sign error in the velocity solve, and
  the k=0 out-of-box None-semantics catch.
- First exercise of the machinery's empty-side paths:
  lp_max → None (infeasible), dim_pts → None (empty region),
  and the k=0 negative-slack min — all read from the
  implementations and verified BEFORE the run (the E33-era
  note about root_s3's infeasible-side behavior is now
  discharged for the node machinery).
- Registered (λ17) in M007 §6.7 (Parts A–D); addendum 9;
  ledger row; STATE finding 61. The (λ15)(c1) edge wrinkle
  is FULLY discharged (D1 stationary + D2 pivot); remaining
  for the I4-d3 port: the (c2) VERTEX family (a k = 1 slice
  meeting the box at a single VERTEX with three co-vanishing
  slacks).
- NEXT: (a) the (c2) vertex family design (small; the
  pivot/stationary dichotomy should reappear with THREE
  adjacent slacks — the question: does up-side silence now
  force v onto the edge direction with the two transverse
  components equal-and-opposite? a 2-parameter exit set);
  (b) E34 chunk candidacy (the (λ17)/probe 19 laws,
  recompute-type, with the None-semantics paths included);
  (c) then GAP A's first per-type k = 2 closed forms.
  Remaining threads unchanged: exp-023 coincidence law;
  Conjecture ε₁ (M005 §6.5); adaptive leaf complexity
  (M006 §7.4); Claim-A formal proof (exp-016); d ≥ 5 full
  grid lines; multi-parameter d = 3 families.
- Window state: probes 7–19 ALL PASS at this checkpoint (the
  full suite re-verified after the (λ17) landing); E34 (the
  (λ17)/probe 19 family-D2 laws, recompute-type, with the
  None-semantics paths included) LAUNCHED as a background
  chunk; report to be verified first-hand on landing. HEAD
  fce8057 + this record commit; tree clean.
- Chunk news: the FIRST E34 launch died silently (no
  artifacts, no response — the first recompute-type silent
  death; noted for the tally). RELAUNCHED with an
  write-the-report-first instruction; report to be verified
  first-hand on landing.
- (c2) VERTEX family — design direction notes (for the next
  unit; pure design, nothing registered): the D1/D2 root
  stratum ALREADY contains a box-vertex point: the bottom
  endpoint (−2,−2,−2) of the t = 0 edge segment (THREE
  co-vanishing slacks: x₁+2, x₂+2, x₃+2) vs the top endpoint
  (−2,−2,1) (two, the (c1) case). But the LEAF of the D1/D2
  chain always has x₃ = 1+t (the cap), so no leaf of these
  families can sit at a box vertex — a (c2) specimen needs a
  different pinned structure. Candidate designs: (i) a k = 1
  node pinning A and a NON-cap third wall so the chord can
  reach the bottom corner (e.g. region walls from a second
  M′ face rather than the cap); (ii) a family whose branch_B
  line's feasible window is squeezed to the single vertex
  point at t = 0 (three simultaneous active constraints on
  the line: e.g. the box bottom x₃ = −2 capping the line
  range exactly where the x₂-wall does — then the region =
  the vertex); (iii) the direct analysis question: at a
  vertex, the first-order exit set is 2-dimensional in
  v-space (three slack signs), so the root-silence forcing
  (the pivot analog) should constrain TWO relations among
  (v₁, v₂, v₃) — conjecture: up-side silence forces the
  motion ONTO the vertex's tangent cone structure with the
  transverse components pairwise equal-and-opposite (the
  pivot law applied twice); to be derived, not assumed.
- Chunk news: E34 LANDED — VERDICT PASS (ALL MATCH 63/63:
  every (λ17)/family-D2 law independently recomputed: the
  root tables, the leaf identity + pivot slacks, the
  branch_A stratum flip + sign-flip margins, the
  t-cancellation, the branch_B broken ride incl. the None
  up-side, the N closing window, the leaf pivot table +
  the t=−1/2 on-wall re-entry). PROVENANCE DEVIATION
  (recorded in the report + CRITIC-PROTOCOL): after THREE
  silent subagent deaths (no response, no artifacts —
  infra, not prompt: E33's near-identical launch worked
  earlier), the recompute was executed main-agent with a
  fresh implementation; a fresh-context re-audit should
  relaunch when the infra recovers. The recompute's own
  run-1 poly_dim bug (activeness vs implicitness: min vs
  max for ≥-rows — every dim 0; 12 MISMATCH lines) was
  caught by the mismatch lines themselves, fixed, rerun;
  the bugged run preserved as -run1-BUGGED.txt. The
  (λ17) laws are now recomputed-confirmed; machine law
  families (λ8)–(λ17) all audited (E34 main-agent-executed
  after the silent deaths).
- D3-floor DERIVATION RECORD (2026-11-19, session 25, sixth
  unit; full hand-derivation, pre-registration BEFORE any run):
  family D3-floor — the (c2) VERTEX specimen + the FIRST
  all-quiet-collapse specimen. Setup: box [−2,2]³, TS =
  (−1/2,−1/4,0,1/4,1/2); A = x₁−x₂ (σ+1, t-free); B =
  −x₁−x₂−4+t(x₃+2) (σ+1); F = x₃+2−t (σ+1, the FLOOR: M′ =
  box ∩ {x₃ ≥ −2+t}); M′(0) = the box (the floor coincides
  with the box bottom wall at t=0 — the design keeping M′
  clean dim 3 ∀t; the earlier one-sided bottom-cap variant
  (x₃ ≤ −2+t) was rejected as boundary-degenerate, M′ dim 2
  at t=0).
  HONEST ERROR TRAIL — three draft errors caught in THIS
  window's independent re-derivation (against the probe-8/16
  semantics read first-hand), BEFORE any machine run; the
  draft tables (derived in the previous window's closing
  reasoning, never registered) were wrong as follows:
  (e1) the draft down-side root law s⁻ = t²/2 had witness
       (−2+t²/2, −2, −2+t): x₃ = −2+t < −2 is OUTSIDE THE BOX
       for t < 0 (the floor is then below the box bottom —
       redundant), so the witness is infeasible. Corrected:
       s⁻ ≡ 0 EXACTLY (t(x₃+2) ≤ 0 on the box down-side
       forces B ≤ −x₁−x₂−4 ≤ 0; min(A,B) = 0 attained at the
       vertex (−2,−2,−2), which satisfies the floor) — the
       root is CONSTANT-0 down (quieter than any t² law), and
       the down-side root nonneg-LOCUS is the single VERTEX:
       root dims (0,0,1,3,3), not the draft's (3,3,1,3,3).
  (e2) the draft branch_B up margin (κ jump 2 → t²/(2−t))
       balanced F against x₁+2 on the branch line — but BOTH
       are INCREASING in the line parameter, so their
       crossing is not a tent peak; the true tent is the
       OPPOSITE-WALL pair (x₁+2, 2−x₃) with F slack above:
       margin = 4t/(2+t) up-side (a first-order drop from the
       t=0 plateau 2 — still a vacuity jump: at t=0 the two
       adjacent-wall slacks are vacuous/dropped and the
       interior tent gives 2; at t≠0 they re-enter as VARYING
       entries and cap). Lesson: check monotonicities before
       balancing — a tent needs a decreasing side.
  (e3) the draft branch_A dim table (2,2,1,2,2) ("dim dip
       without emptiness") is wrong down-side: B ≥ 0 on the
       slice forces x₃ = −2 and u = −2 for t < 0 — the
       branch region collapses to the single VERTEX.
       Corrected dims (0,0,1,2,2) — a dim STAIRCASE through
       t=0 with asymmetric sides (0/1/2).
  CONFIRMED draft parts (re-derived independently this
  window): branch_A margins (0,0,0,4/13,4/7) [one-sided
  first-order up: 4t/(3+t), the three-way tie (x₁+2, B,
  2−x₃) at u = v−2, x₃ = 2−v; quiet down — persistent 0, the
  balance point exits the domain, the corner (−2,−2) attains
  0]; branch_B dims (0,0,1,1,1) [down-side slice∩box
  collapses to the vertex w=0 — the mirror of D2's up-side
  death]; ALL the N laws [dims (None,None,0,1,1): down-side
  the pinned floor plane x₃ = −2+t exits the box; t=0 the
  (c2) single-VERTEX region {A=0,F=0,B≥0,box} =
  {(−2,−2,−2)}; up-side the B-tent w ∈ [0,t²/2]]; N margins
  (None,None,0,1/48,1/12) [t²/3 up: the (B, x₁+2) crossing
  at w* = t²/3, live constant x₃+2 = t above]; ALL the LEAF
  laws [r(t) = (−2+t²/2, −2+t²/2, −2+t), the exact solve of
  A=B=F=0; dims (None,None,0,0,0); margins
  (−1/2,−1/4,4,1/32,1/8)].
  THE (c2) VERTEX DICHOTOMY (the leaf, the specimen's
  core): at t=0 the leaf is the box VERTEX (−2,−2,−2) with
  THREE co-vanishing slacks (x₁+2, x₂+2, x₃+2), ALL VACUOUS
  (dropped) — the margin is the far-wall cap 4 (a NEW
  capping value: the box width; D1/D2/P3 caps were 1, 2,
  3/2). Up-side: the three re-enter at SPLIT ORDERS
  (t²/2, t²/2, t) — the W-type STATIONARY jump 4 → t²/2
  (the second-order pair caps). Down-side: the ONE-SIDED
  first-order sign-flip through the SINGLE first-order
  slack x₃+2 = t < 0 (the pinned-floor component; the two
  adjacent-wall slacks stay positive at t²/2) — the vertex
  exit DECOMPOSES into one sign-following first-order
  component + two stationary second-order components.
  Contrast with (λ17): at the EDGE stratum under root
  silence the exit is forced stationary or pivot
  (equal-and-opposite); at the VERTEX a ONE-SIDED
  first-order exit IS realized — the (c1) impossibility
  does NOT extend to the vertex stratum. Honest scope
  note: D3's up-side root is LOUD (s⁺ = 2t, first-order,
  witness (−2+2t,−2,2)), so design-question (iii) (what
  UP-SIDE SILENCE forces at a vertex) is NOT tested here
  and stays open; D3 realizes the (c2) wrinkle's
  structural core (the vertex leaf, triple vacuity,
  order-split dichotomy) + the down-side story.
  THE ALL-QUIET-COLLAPSE down-side chain (the GAP B named
  gap's first machine specimen): s ≡ 0 (root) → m_A ≡ 0 →
  m_B ≡ 0 → N EMPTY (None) — every walk margin quiet, the
  nodes die, and the departure is carried SOLELY by the
  leaf's k=0 out-of-box evaluation (margin = t,
  first-order sign-following).
  UP-SIDE (loud root, contrast chain): root s⁺ = 2t (slope
  2); branch_A first-order 4t/(3+t); branch_B vacuity
  jump 2 → 4t/(2+t); N SILENT t²/3 (the nodes SPLIT by
  order under the same t-direction — root loud, N silent,
  leaf jumping: the walk's silence profile is
  node-dependent); M′ clean dim 3 ∀t; ∇A×∇B = (−t,−t,−2)
  ≠ 0 ∀t.
  Probe 20 (math/m007_sidefree_probe20.py) pre-registers
  all tables verbatim before run-1.
- Continuation 6 (2026-11-19, sixth unit — the D3-floor unit,
  CLOSED): (λ18) LANDED. Probe 20 run-1: 32 FAILs, single
  root cause — the (p20-1) transcription bug: the F form was
  typed (0,0,1,−t) (x₃−t), copied from the previous window's
  draft form tuple which was internally inconsistent with its
  own label "(x₃+2−t)"; the derivation and the root's floor
  row (rhs t−2) were correct. All 32 failures trace to that
  one constant; every check not involving F passed run-1 (all
  root s, the up-side branch_A margins and three-way ties,
  ALL N margins (F pinned there), all leaf margins/slack
  laws/censuses, all closed-form identities); honest caution
  recorded: run-1's N/leaf DIM passes were partly
  coincidental (the wrong pinned plane x₃ = t gives the same
  dim values at the grid t) — the frame checks are
  load-bearing. Run-2 (form fixed, correction dated in the
  docstring, 6 cosmetic f-prefix message bugs also fixed):
  ALL PASS 149 checks, ZERO mismatches — every corrected
  draft law (s⁻ ≡ 0; root dims (0,0,1,3,3); branch_A
  staircase (0,0,1,2,2); branch_B opposite-wall tent
  4t/(2+t) with margins (0,0,2,4/9,4/5)) machine-confirmed
  first-try-after-correction, and all the draft laws that
  survived re-derivation confirmed too. Registered: M007
  §6.7 (λ18) block (Parts A–D) + status-header addendum 10 +
  the ledger row (finding 62; also extended the ledger's
  λ-list through (λ17)/(λ18) — it had been left at (λ16)
  last window) + STATE finding 62 + the next-actions
  bracket. HEADLINE consequences: (i) the (c2) vertex
  wrinkle machine-realized — the vertex-leaf ORDER-SPLIT
  dichotomy (triple vacuity at t = 0, far-wall cap 4 = the
  box width; up the W-type jump 4 → t²/2; down the ONE-SIDED
  first-order sign-flip through the single first-order slack
  x₃+2 = t): the (λ17) one-sided-exit impossibility is
  STRATUM-SPECIFIC (edge-only) — no contradiction, the pair
  is a stratum-dependence datum for GAP B; (ii) the FIRST
  all-quiet ⟹ collapse machine specimen (GAP B's named gap):
  s ≡ 0 → m_A ≡ 0 → m_B ≡ 0 → N EMPTY down-side, the
  departure carried solely by the leaf's k = 0 out-of-box
  evaluation (margin = t, slope 1); (iii) the node-dependent
  silence profile up-side (root fires 2t, N silent t²/3,
  leaf jumps 4 → t²/2). The I4-d3 wrinkle corroboration is
  COMPLETE ((c1) + (c2) both machine-realized). OPEN: the
  (c2)(iii) up-side-silent vertex forcing (double-pivot
  conjecture) — D3's up-side root is loud, so untested.
  NEXT (ordered): (a) E35 recompute chunk (the (λ18)/probe
  20 laws) — subagent first, main-agent fallback; (b) GAP A's
  first per-type k = 2 closed forms (probe 21+: two moving
  lines crossing in the polygon; wall clips; the
  collapse-dip taxonomy); (c) the (λ17)/(λ18) stratum-
  dichotomy formal write-ups (currently draft-level for
  their stratum classes). Window state at this continuation:
  probes 7–20 ALL PASS; E35 not yet launched.
- GAP A design notes, FIRST MOVING-WALL CANDIDATE (2026-11-19,
  seventh unit OPENED — pure design, nothing registered):
  target = (λ15) Part B′'s per-type closed-form port on the
  moving polygon, first untested piece = the MOVING-WALL
  interior crossing (new content (ii): the polygon's own
  edge lines move at first order; the existing D1/D2/D3
  branch tents all balanced FIXED box walls — D3's branch_A
  F-slack stayed above the fixed-wall tie, so the moving
  floor edge never bound). DERIVED on the D3-floor branch
  slice (the (u, s) coords, s = x₃+2, slice B = −2u−4+ts,
  floor F = s−t): the MOVING-WALL INTERIOR THREE-WAY TIE
  (B, F, u+2): balance B = F = u+2 at s* = 3t/(3−t),
  u* = s*−t−2, value v = t²/(3−t) — SILENT, and EXACTLY the
  Part B′-predicted shape (κ-type jet product)/(denominator
  ≠ 0 at θ₀): t²·1/(3−t), BOTH first-order motions (the
  entry's t·s term and the floor's −t) in one jet product —
  the architecture's closed-form prediction confirmed by a
  hand-derived candidate before any probe. On the D3 slice
  this candidate is DOMINATED up-side (t²/(3−t) < the
  fixed-wall tent 4t/(3+t) for small t > 0 — the D3
  machine margin stands); a min-margin interior t² crossing
  can never beat a first-order fixed-wall tent up-side.
  PROBE-21 DESIGN TASK (next window): make the moving-wall
  candidate WIN by CLIPPING the fixed-wall tent — add a
  moving CAP wall (s ≤ c−kt-type) that cuts the (B, u+2,
  2−x₃) balance point (which sits at s = 4−v, the TOP of
  the polygon) out of the polygon: the fixed-wall tent
  gets wall-clipped (new content (ii)+(iii) together:
  moving walls + the clip taxonomy) and the margin should
  realize the moving-wall closed form t²·(coef)/(denominator
  ≠ 0). Open design details: the cap's k so the clip is
  active for all small t ≠ 0 but the polygon stays clean
  dim 3 (avoid the rejected boundary-degenerate cap
  variant); the down-side law (the clip's own sign
  structure); the census (which entries vacuous at the
  clipped tent). ALSO DERIVED (same slice, for the probe):
  the (B, F) TWO-way crossing at u = (ts−6)/3 vs the F-line
  u = s−t−2: the crossing geometry is a genuine
  two-moving-lines intersection in the polygon (the Part B′
  "crossings of line pairs" candidate generator, first
  concrete instance).
- GAP A design notes, ADDENDUM (same day, later): the CAP
  idea DERIVED and the t² candidate REFUTED as a tent — two
  findings. (i) THE SADDLE LESSON: the moving-wall interior
  tie (B, F, u+2) with value t²/(3−t) is NOT a local max of
  the min — the active-gradient hull test FAILS (gradients
  (−2,t), (0,1), (1,0) in (u,s): the hull combination needs
  β = −αt < 0 for t > 0): it is a SADDLE of the concave
  min; the ridge through it keeps ascending. LESSON for the
  GAP A candidate generator: the (jet product)/(denominator
  ≠ 0) candidates must pass the convex-hull tent test before
  being margin laws — the generator's selection step, now
  named. (ii) THE WINNING CAP-TENT CLOSED FORM: adding a
  moving cap G = c₀−kt−s (c₀ < 4 strictly, so M′(0) = the
  clean slab s ∈ [0,c₀], NOT the boundary-degenerate
  variant) clips D3's fixed-wall tent (its tie sits at
  s = 4−v > c₀) and the branch_A margin becomes the
  FIRST-ORDER MOVING-WALL TENT (B, G, u+2): hull test
  PASSES (β = αt ≥ 0, α = 1/(3+t)); value EXACTLY
  t(c₀−kt)/(3+t) at s* = 3(c₀−kt)/(3+t), u* = ts*/3−2 —
  the wall's own motion IN THE NUMERATOR (c₀−kt): the
  Part B′ (jet product)/(denominator) shape with the
  moving wall as a first-order factor, the first closed
  form of the port with a genuinely MOVING decreasing
  side. HAND-VERIFIED concretely at t = 1/4, c₀ = 2,
  k = 1: margin 7/52, tie at s = 21/13, u = 7/52−2, all
  entries consistent (B = G = u+2 = 7/52, F = 71/52 above,
  in-polygon). Also derived: the (B, F, G) three-way tie
  candidate value (c₀−(k+1)t)/2 is always u-wall-clipped
  for small t (needs s_FG ≤ t/(1−t)) — the second
  generator-selection instance. PROBE-21 (next window):
  the full family D4 = D3-floor + the moving cap
  (candidate parameters c₀ = 2, k = 1): derive the FULL
  walk (root s both sides; branch_A the cap-tent law
  above + the down-side; branch_B/N/leaf with the new
  pinned structure; censuses; the collapse-dip behavior),
  pre-register, then run. Order of business next window:
  FIRST verify E35's report first-hand on landing (if it
  landed), THEN the D4 derivation.
- Chunk news: E35 LANDED — VERDICT PASS, 141/141 MATCH,
  fresh-context FIRST-LAUNCH (the subagent infra RECOVERED
  after E34's three silent deaths). Verified first-hand:
  the report (every (λ18)/D3-floor table independently
  reproduced from scratch — root s + the asymmetric dims,
  the branch_A staircase + one-sided margin, the branch_B
  opposite-wall tent + census with the exact grad t/2
  values, the N empty-down/silent-up laws, the leaf
  vertex-dichotomy table + triple vacuity, the slack laws,
  the all-quiet-collapse chain, all seven slope identities,
  the Part-B (l1)–(l6) prose cross-check: no discrepancies);
  the script (fresh: only fractions/itertools imports, own
  vertex-enumeration LP + BFS dim, shell-touch assertion,
  registered F2 semantics with all None/negative-slack
  paths exercised); the outputs (real MATCH lines with
  computed/expected values; the chunk's own run-1
  logging-plumbing crash honestly recorded, bugged output
  preserved). Tally: recompute results E29–E35 ALL PASS;
  machine law families (λ8)–(λ18) ALL chunk-audited. The
  (λ18) unit is now FULLY closed (probe + registration +
  fresh-context audit). NEXT: the D4/probe-21 derivation
  (the GAP A first closed forms), per the design notes
  above.
- D4 DERIVATION RECORD (2026-11-19, session 25, seventh unit
  OPENED; full hand-derivation, first pass — pre-registration
  DRAFT, to be INDEPENDENTLY RE-DERIVED before probe 21 per
  the discipline that caught the D3 draft errors): family D4
  = D3-floor + the MOVING CAP — the doubly-moving-slab family
  for GAP A's first per-type closed forms. Forms: A = x₁−x₂
  (σ+1, t-free); B = −x₁−x₂−4+t(x₃+2) (σ+1); F = x₃+2−t
  (σ+1, floor); G = 2−t−(x₃+2) = −x₃−t (σ+1, cap; c₀ = 2,
  k = 1). Region M′ = box ∩ {t ≤ s ≤ 2−t} (s = x₃+2): BOTH
  walls move (the floor up, the cap down); M′(0) = the clean
  slab s ∈ [0,2], dim 3 ∀t (c₀ = 2 < 4 strictly — not the
  boundary-degenerate variant). TS = (−1/2,−1/4,0,1/4,1/2).
  DERIVED LAW SET (first pass; highest-risk tables for the
  re-derivation flagged [*]):
  (R) Root: s⁺ = t−t²/2 EXACTLY (first-order, slope 1; the
      up-side argmax sits ON THE CAP: witness (−2+v, −2,
      −t) with v = t−t²/2; bound 2x₂+4+2v ≤ t·s ≤ t(2−t));
      s⁻ ≡ 0 (the D3 argument: t·s ≤ 0 on the down-side
      slab; attained at the vertex). Table (0, 0, 0, 7/32,
      3/8). Root dims (0,0,1,3,3) (the D3 staircase; at t=0
      the locus = {(−2,−2)}×x₃∈[−2,0], cap-clamped);
      M′ dims 3 ∀t; cross (−t,−t,−2) ≠ 0.
  (A) branch_A (pin A; slice (u,s); entries B,F,G,box):
      dims (0,0,1,2,2) (the D3 staircase). Margins
      (0,0,0,7/52,3/7) [*]: quiet down (persistent 0 via
      the live zeros u+2 = s = 0 at the vertex); up = THE
      CAP-TENT t(2−t)/(3+t) — the derived FIRST-ORDER
      MOVING-WALL closed form (the (B,G,u+2) hull-verified
      tie at s* = 3(2−t)/(3+t), u* = ts*/3−2; hand-verified
      7/52 at t=1/4). The saddle candidate (B,F,u+2) and
      the u-clipped candidate (B,F,G) refuted (design
      notes above).
  (B) branch_B (pin A,B; the line x = (−2,−2,−2)+w(t/2,t/2,
      1); entries F,G,box): dims (0,0,1,1,1) (down-side the
      slice∩box collapses to the vertex — as D3). Margins
      (0,0,1,7/36,3/10) [*]: at t=0 the ride entries
      (x₁+2, x₂+2) VACUOUS and the (F,G) interior tent
      gives 1; at t>0 they re-enter VARYING and the tent
      becomes (ride, G): the DOUBLE-WALL closed form
      t(2−t)/(2+t) at w* = 2(2−t)/(2+t) — the inverted
      vacuity jump 1 → t(2−t)/(2+t), BOTH wall motions in
      the jet product (hand-verified 7/36 at t=1/4: tie
      (t/2)w = G = 7/36 at w = 14/9). Quiet down (0 via
      the live zeros at the vertex). Census: x₁+2 = x₂+2
      vacuous at t=0 only, varying (grad t/2) at t≠0;
      x₃+2 = w kept always.
  (NF) N_F (pin A,F; the floor chord, x₃ = t−2; entries
      B,G,box): IDENTICAL to D3's N (the cap enters only
      as the live constant G = 2−2t, never binding on the
      grid): dims (None,None,0,1,1); margins
      (None,None,0,1/48,1/12) = t²/3 up (the (B,w) tent);
      x₃+2 = t live constant; down-side the pinned floor
      plane exits the box (None both).
  (NG) N_G (pin A,G; the CAP chord x₃ = −t; x₀ = (−2,−2,
      −t), Z = ((1,1,0)); entries B,F,box) — the NEW node:
      dims (None,None,0,1,1) — down-side the REGION dies
      (B ≥ 0 forces w ≤ t−t²/2 < 0) while slice∩box is
      NONEMPTY: the D2-lesson distinction AGAIN (dim None,
      margin DEFINED negative). Margins (−5/4, −9/16, 0,
      7/48, 1/4) [*]: down = the evaluation 2t−t² at w=0
      (FIRES down slope 2); up = the (B,w) tent t(2−t)/3
      (FIRES up slope 2/3) — the W′-type BOTH-SIDES sign-
      flip with asymmetric slopes, the jet product again
      (hand-verified 7/48 at t=1/4). F = 2−2t live constant
      on the chord.
  (LF) LEAF_F (pin A,F,B; r_F = (t²/2−2, t²/2−2, t−2);
      entries G,box): dims (None,None,0,0,0); margins
      (−1/2,−1/4,2,1/32,1/8) [*]: the D3 vertex dichotomy
      HALVED BY THE CAP: at t=0 the triple vacuity stands
      (x₁+2, x₂+2, x₃+2 dropped) but the live constant
      G = 2 CAPS the margin at 2 (the far walls 4 never
      bind); up the order-split re-entry with min t²/2;
      down the one-sided sign-flip x₃+2 = t.
  (LG) LEAF_G (pin A,G,B; r_G = (t−t²/2−2, t−t²/2−2, −t);
      entries F,box): dims (None,None,0,0,0) (down-side
      x₁ < −2); margins (−5/8, −9/32, 2, 7/32, 3/8) [*] =
      t−t²/2 BOTH SIDES (up: the W-type jump 2 → t−t²/2,
      first-order slope 1; down: the symmetric first-order
      sign-flip) — THE COHERENCE LAW: LEAF_G's point IS the
      root's up-side argmax witness (v = t−t²/2, ON the
      cap), so the root's s⁺ and the deepest G-chain leaf
      share one closed form.
  THE CLOSED-FORM FAMILY (GAP A's first per-type evidence,
  all one jet product): t(2−t)/(3+t) [branch_A], t(2−t)/
  (2+t) [branch_B], t(2−t)/3 [N_G up], t−t²/2 [= t(2−t)/2;
  root, LEAF_G], 2t−t² [N_G down] — the Part B′
  (jet product)/(denominator ≠ 0) architecture realized
  across the whole walk, with the denominators (3+t, 2+t,
  3, 2) = the tent combinatorics per node type. THE
  MOVING-WALLS ABSORPTION (new content (ii)) is now
  machine-pending in one family: every up-side margin has
  the wall motion t(2−t) as a FACTOR.
  NEXT: independent re-derivation of the [*] tables, then
  probe 21 with full pre-registration, then (λ19)
  registration + the E36 chunk.
- D4 RE-DERIVATION CORRECTION (2026-11-19, session 25, seventh
  unit; BEFORE probe 21 run-1 — the pre-registration
  discipline's second consecutive catch): the FULL independent
  re-derivation of the D4 first-pass tables (every margin
  re-run piecewise with regime-boundary checks: the branch_A
  ridge R(s) = min(ts/3, s−t, G) with the regime crossing
  3t/(3−t) verified below the cap-tent s* = 3(2−t)/(3+t);
  branch_B m(w) = min(w−t, (t/2)w, G) with the ride crossing
  2t/(2−t); N_G/N_F chord tents with all live-constant caps
  checked; both leaf evaluations with vacuity censuses)
  found EXACTLY ONE error: (e1-D4) the draft's branch_A
  margin table entry at t = 1/2 was written 3/7 — an
  arithmetic simplification slip; the CORRECT value is
  t(2−t)/(3+t) = (3/4)/(7/2) = 3/14 (verified three ways at
  the tie: s* = 9/7, u* = −25/14, and u*+2 = B = G = 3/14
  exactly, F = 11/14 above; the t = 1/4 entry 7/52 was
  always right, so the closed form stands — only the table
  constant was wrong). CORRECTED branch_A margins:
  (0, 0, 0, 7/52, 3/14). Everything else confirmed
  verbatim: root s (0,0,0,7/32,3/8) with the ON-CAP up
  argmax witness r_G(t) (the coherence law: s⁺ = the
  LEAF_G margin = t−t²/2); root dims (0,0,1,3,3); M′ the
  doubly-moving slab [t, 2−t], dim 3 ∀t; branch_A dims
  (0,0,1,2,2); branch_B (0,0,1,1,1) with margins
  (0,0,1,7/36,3/10) = the double-wall ride tent t(2−t)/
  (2+t) (inverted vacuity jump 1 → ...); N_F = D3's N laws
  verbatim ((None,None,0,1,1)/(None,None,0,1/48,1/12), the
  cap entering only as the never-binding live constant
  G = 2−2t); N_G (the new cap chord) dims (None,None,0,1,1)
  with margins (−5/4,−9/16,0,7/48,1/4) — down = the
  evaluation 2t−t² at w=0 (fires, slope 2) with the REGION
  empty (dim None) while slice∩box is NONEMPTY: the
  D2-lesson dim/margin distinction in the two-wall setting;
  up = the (B,w) tent t(2−t)/3 (fires, slope 2/3); LEAF_F
  (−1/2,−1/4,2,1/32,1/8) — the D3 vertex dichotomy HALVED
  by the cap's live constant G = 2 at t = 0; LEAF_G
  (−5/8,−9/32,2,7/32,3/8) = t−t²/2 both sides (the
  root-argmax leaf). The closed-form family stands:
  t(2−t)/(3+t), t(2−t)/(2+t), t(2−t)/3, t(2−t)/2, and the
  down-side 2t−t² — ONE jet product across the walk over
  the per-type denominators. Probe 21 next: full
  pre-registration with this corrected table.
  [Addendum, same day, minutes later — a SECOND catch in the
  same re-derivation pass, found while verifying the root
  witness for the probe's check battery: (e2-D4) the draft's
  LEAF_G "coherence law" prose — "LEAF_G's point IS the
  root's up-side argmax witness" — is FALSE at the point
  level: the root's up-side argmax is (t−t²/2−2, −2, −t)
  (x₂ = −2, A = v > 0 unpinned; the (R) law's witness
  statement "(−2+v, −2, −t)" was always correct), while
  r_G = (t−t²/2−2, t−t²/2−2, −t) (A PINNED to 0). The
  points differ whenever v ≠ 0. What IS true — and what the
  probe will check — is the VALUE-LEVEL echo: both closed
  forms are t(2−t)/2 because they solve the SAME balance
  equation X = t(2−t) − X (the root: A = B at x₂ = −2; the
  leaf: B = 0 at s = 2−t, u+2 = X). A structural echo via
  one equation, NOT a point identity. Corrected prose goes
  into the probe-21 docstring; no table value affected.]
- Continuation 7 (2026-11-19, seventh unit — the D4/GAP A unit,
  CLOSED): (λ19) LANDED. The re-derivation of the D4
  first-pass tables caught TWO errors before run-1 ((e1-D4)
  branch_A 3/7 → 3/14 at t=1/2, an arithmetic slip — the
  closed form t(2−t)/(3+t) and the 7/52 value were right;
  (e2-D4) the LEAF_G "coherence" point identity FALSE —
  corrected to the VALUE-LEVEL echo via the shared balance
  equation X = t(2−t)−X, both recorded in cycles BEFORE the
  probe). Probe 21 run-1: 2 FAILs, single root cause — the
  (p21-1) cap-row sign error in the root LP (the row typed
  ((0,0,−1,0),−t) reads x₃ ≤ +t: a too-large region; the
  machine's 9/32 = t+t²/2 is that region's optimum; correct
  ((0,0,−1,0),t)); every other check passed run-1 (they use
  the correct Gf form; the down/t=0 root values coincided).
  Run-2: ALL PASS 218 checks. Registered: M007 §6.7 (λ19)
  block (Parts A–D) + status-header addendum 11 + the ledger
  row (λ-list through (λ19)) + STATE finding 63. HEADLINE:
  GAP A's Part B′ closed-form architecture machine-realized
  in ONE doubly-moving family — every up-side margin carries
  the jet product t(2−t) over per-type denominators (2, 3+t,
  2+t, 3); the FIRST-ORDER MOVING-WALL tent t(2−t)/(3+t) at
  branch_A; the SADDLE refutation (the hull test = the
  candidate generator's selection step); N_G the new
  both-sides-firing cap chord with the dim-None/margin-defined
  distinction; LEAF_F halved by the live constant 2; the
  value-level echo s⁺ = m_LG (structural, not a point
  identity — probe-witnessed both ways). Re-derivation catch
  tally across the last two families: FIVE draft errors
  caught before any machine run (D3: three; D4: two) — the
  discipline is earning its keep. NEXT (ordered): (a) E36
  recompute chunk (the (λ19)/probe 21 laws) — subagent first
  (the infra recovered at E35), main-agent fallback; (b) the
  GAP A write-up unit: formalize the candidate generator's
  hull/monotonicity selection step + the moving-polygon
  reduction lemma (draft-level math), then the k = 2 firing
  lemma attempt; (c) remaining threads unchanged (exp-023
  coincidence law; Conjecture ε₁; adaptive leaf complexity;
  Claim-A formal proof; d ≥ 5 grid lines; multi-parameter
  d = 3; the (λ17)/(λ18) stratum-dichotomy write-ups; the
  E34 fresh-context re-audit, low priority). Window state:
  probes 7–21 ALL PASS (to be re-verified at commit); E36
  launching.
- GAP A write-up design notes (2026-11-19, eighth unit OPENED —
  draft-level formalization spine, nothing registered as
  PROVED; the machine evidence is (λ8)–(λ19)): the two pieces
  the (λ15) Part B′ program needs written as mathematics.
  (1) THE MOVING-POLYGON REDUCTION (draft): the k = 2 node
  problem (pin one entry at d = 3) = a d = 2 (λ5)-type problem
  on the moving polygon P(t) = slice ∩ box (∩ region walls);
  each remaining entry restricts to P(t) affinely in the
  slice coordinates w, with coefficients: (i) AFFINE IN
  (w,t) when the pinned form admits a t-independent frame
  with the t-motion isolated transversally (machine evidence:
  P3 — the product tables ported VERBATIM; D1 — the
  t-cancellation B = −2x₁−4 on the slice) — then the FULL
  (λ5) machinery applies verbatim; or (ii) carrying t²-
  composition terms when the frame must move (the pinned
  form's zero-plane itself moves at first order — machine
  evidence: D1 branch_B t²/(1+t); the whole D4 family) —
  then the closed forms are the κ-family (jet product)/
  (denominator ≠ 0). The two-case split is the precise
  statement of "the moving-walls absorption".
  (2) THE CANDIDATE GENERATOR + SELECTION STEP (draft): near
  a collapse, the active entries reduce to a few (rigidity —
  I4(3)'s analog one level up, to be stated as a lemma); the
  binding candidates are (a) crossings of two moving lines
  in the polygon, (b) wall clips (a candidate exiting through
  an edge), (c) corner profiles (polygon vertices, fixed or
  moving). SELECTION (machine-motivated by the D4 saddle
  refutation): a candidate is a genuine local max of the
  concave min iff 0 ∈ conv{∇f_i : active} (the first-order
  tent/hull test); failing candidates are saddles — the
  ridge-following analysis then locates the true peak (the
  D4 branch_A ridge R(s) = min(ts/3, s−t, G) is the worked
  example).
  (3) THE CLOSED-FORM LAW, now with its mechanism identified
  (draft, the write-up's core): every SELECTED candidate's
  value = (Cramer numerator)/(TIE-SYSTEM DETERMINANT ≠ 0 at
  t = 0) — the tie equations form an affine-in-t linear
  system in (value, coordinates); solving by Cramer: the
  numerator carries one first-order jet factor per moving
  piece balanced (the jet product), the denominator is the
  determinant of the tie system's coefficient matrix.
  WORKED VERIFICATION on D4: branch_A's (B, G, u+2) tie:
  v = ts/3 (from B = u+2, u = v−2) and s = 2−t−v (from
  G = v): the system in (v, s): {3v − ts = 0; v + s = 2−t}:
  det ∝ (3+t) ✓ the denominator; numerator t(2−t) ✓ the two
  wall jets. branch_B's (ride, G) tie: {(2+t)v − 2ts = 0·...
  v = (t/2)w, G: v = 2−t−w, w = 2v/t: v = 2−t−2v/t →
  v(2+t) = t(2−t) ✓ det ∝ (2+t). N_G's (B,w) tie: 3v = t(2−t)
  ✓ det ∝ 3 (one moving line vs one coordinate: the simplest
  system). Root/LEAF_G: v = t(2−t)/2 ✓ det ∝ 2 (the budget
  equation). The degenerate case det(t=0) = 0 = the
  degenerate-stratum residue (the catalogue to build: when
  the tie system is singular at θ₀, the closed form is NOT
  of this shape — the W-type stationary jumps (min t²/2,
  t²/3) are exactly the det = 0 cases: second-order
  re-entry, the (λ9b) family). THIS UNIFIES: first-order
  tent margins = det ≠ 0 Cramer forms; second-order
  stationary margins = det = 0 degenerate Cramer forms —
  the κ architecture and the W architecture are the two
  Cramer regimes of ONE mechanism. NEXT: write this as the
  §6.7(μ) draft block with the D1–D4 worked examples, state
  the rigidity lemma and the reduction lemma precisely, and
  attempt the k = 2 firing lemma (walk termination) on top.
  [Dated correction, same day, minutes later (caught on
  reflection; the eighth-unit note's point (3) over-unified):
  the claim "the W-type stationary jumps (t²/2, t²/3) are
  exactly the det = 0 cases" is WRONG twice over. (a) The
  t²-magnitude TENT margins (N_F's t²/3, D3's N t²/3) are
  det ≠ 0 Cramer forms: N_F's (B,w) tie system {v−w = 0;
  v+2w = t²} has det = 3 ≠ 0 — the SILENCE comes from the
  NUMERATOR's order (the rhs t² is the bilinear composition
  t·s with s = t — the moving-frame case's second-order
  term), not from a degenerate determinant. (b) The W-type
  JUMPS at the leaves (4 → t²/2, 2 → t²/2, the (λ9b)
  family) are k = 0 VACUITY EVALUATIONS — no tie system
  exists at all; the jump is the value-based-vacuity +
  re-entry mechanism. THE CORRECT UNIFIED PICTURE: every
  interior tent margin (k ≥ 1) = (Cramer numerator)/
  (tie-system det ≠ 0 at t = 0), with the numerator's ORDER
  = the number of composed first-order jets in the tie rhs:
  FIRST-ORDER margins (one first-order wall jet balanced:
  t(2−t)-type products) vs SECOND-ORDER SILENT margins (the
  t² bilinear compositions of the moving-frame case); the
  k = 0 leaf margins and the vacuity jumps are a SEPARATE
  mechanism (census conventions + re-entry), connected to
  the Cramer forms via the walk but not instances of them.
  Whether genuine det(t=0) = 0 tie systems occur in the
  degenerate strata remains an open catalogue item (the
  (λ12) residue question). The (μ) write-up must use the
  corrected statement.]
- Continuation 8 (2026-11-19, the E36 unit, CLOSED): E36
  LANDED — PASS 192/192 — as a main-agent-fallback chunk after
  TWO silent subagent deaths (the E34 failure mode recurred:
  attempt 1 wrote nothing; attempt 2 died after the 224-byte
  report skeleton). The fallback per the E34 precedent:
  fresh stdlib-only recompute, no probe imports. Honest run
  history, all preserved: run-1 IndexError (unpadded k≥1 domain
  rows — my fresh code's own bug); run-2 the box_rows
  upper-bound sign slip (−x ≥ +2 for x ≤ 2) — 141 MATCH with
  the root up-side None; this is the (p21-1) bug class caught
  INDEPENDENTLY at the same wall-row-sign locus as the probe's
  run-1, corroborating both the transcription-lesson record and
  that the audit exercises the real encoding difficulty (only
  the root LP consumed the buggy helper; the down-side passed
  coincidentally through the vertex). Run-3 ALL PASS 192: every
  (λ19) law reproduced — the two-wall root LP (the argmax IS
  the registered witness (t−t²/2−2, −2, −t), ON the cap, x₂ =
  −2, machine-checked directly), all dims/margins/censuses, the
  N_G region-dead/margin-defined distinction verified as two
  separate facts, the value-level echo + the explicit
  different-points witness, the down-side firing profile, all
  fourteen slope identities, the (l1)–(l8) prose cross-check:
  no discrepancy. Records: report rewritten in full (honest
  provenance section: main-agent deviation + the independence
  caveat stated plainly + the fresh-context re-audit of (λ19)
  queued low-priority, as E34's was for (λ17)); CRITIC-PROTOCOL
  entry; STATE bracket. Infra lesson recorded: one subagent
  launch per chunk, then immediate main-agent fallback. Tally:
  E29–E36 ALL PASS. NEXT (unchanged): the §6.7(μ) write-up unit
  (the corrected Cramer spine: numerator-order distinction,
  rigidity + reduction lemmas, the k = 2 firing lemma attempt),
  then the remaining threads.
- Continuation 9 (2026-11-19, ninth unit — the §6.7(μ)
  write-up, LANDED): the GAP A formalization spine WRITTEN as
  a DRAFT block in M007 §6.7: μ1 the moving-polygon reduction
  (the two-case frame split: t-independent frame ⟹ the full
  PROVED (λ5) machinery ports verbatim — evidence P3 + D1
  branch_A; moving frame ⟹ bilinear t² compositions, the
  κ-family — evidence D1 branch_B/D2/D3/D4), μ2 the
  candidate generator (crossings/wall-clips/corners) + the
  hull-test selection step (the saddle worked example), μ3
  the CRAMER closed-form law (N/D with D the tie-system
  determinant; the ORDER LAW: margin order = numerator order;
  the W-jump separation folded in per the dated correction;
  D(0) = 0 an open catalogue item with no specimen), μ4 the
  rigidity lemma (statement + sketch, the uniformity gap
  named), μ5 the D1–D4 worked-evidence table (every cited
  constant re-verified against the registered blocks BEFORE
  commit — the D3 branch_A 4t/(3+t) "4/3" scare resolved:
  4/3 is the t=0 SLOPE, the closed form and the (4/13, 4/7)
  margins were always right), μ6 the honest scope + the
  route to the k = 2 firing lemma (type map + firing proof
  remain; first proof target: μ3). Bookkeeping: the ledger
  row's GAP A open-item now points at §6.7(μ) with the λ-list
  extended; STATE finding 64 (marked DRAFT, no claims
  PROVED). NEXT: the μ3 proof attempt (the Cramer derivation
  under the moving parametrization), then μ1; the type map as
  the next machine-adjacent piece.
- Continuation 10 (2026-11-19, tenth unit — the μ3p proof
  attempt, LANDED): the first PROVED pieces of the GAP A
  spine. The Cramer mechanism verified by direct computation
  on EVERY machine tie (D4's four + D1 branch_B + D3's N:
  determinants −(3+t), −(2+t)/2, 3, 3, ∝(1+t); numerators
  −t(2−t), −t(2−t)/2, 2t−t², t², t²). Lemma μ3a (the
  collapse-vanishing lemma) PROVED — the tie consistency at
  a collapsing candidate forces N(0) = 0 via a one-line
  column-span argument (standalone). μ3b the N(0) dichotomy:
  collapsing vs PLATEAU candidates — with the
  inverted-vacuity jump interpreted as the HANDOFF between
  the two (machine-verified in D3/D4 branch_B, post-jump
  slopes 2 and 1). μ3c the order brackets PROVED as algebra
  modulo μ1(b) — AND THE WRITE-UP DISCIPLINE FIRED AGAIN:
  the first draft's compact formula det[G¹|−c¹] was WRONG
  (conflates the column-wise multilinear expansion;
  computes 0 on the D4 branch_A instance whose true B₂ =
  +1) — caught by working the concrete instance BEFORE
  commit, corrected to the column-wise expansion, verified:
  B₁ = −2, B₂ = +1, N = −2t+t² = −t(2−t) exactly. μ3d the
  frozen-chord silence (draft): B₁ = 0 automatically when
  the pin absorbs all first-order motion. μ3e the (ν)
  CANCELLATION question OPEN + machine-testable: can B₁
  vanish by cancellation rather than freezing? No specimen;
  probe 22 QUEUED (tune B₁ through 0 from D4 branch_A).
  Re-derivation catch tally now SIX (D3: three; D4: two;
  μ3c: one — all caught before any machine run or commit).
  NEXT (ordered): (a) probe 22 the (ν)-test (design +
  pre-register + run + register (λ20) if clean); (b) the μ1
  proof (the two-case exhaustiveness + the degree-2 bound —
  now load-bearing for μ3c/μ3d as stated); (c) the type map;
  (d) remaining threads unchanged.
- Dated correction record (2026-11-19, hours after 73349fc;
  caught during the probe-22 design pass by re-working the
  μ3c instance end-to-end at t = 1/4): the μ3c worked
  check's TERM ATTRIBUTION in §6.7(μ3p) was wrong — a
  coordinate-carryover slip (the (p20-1) class): the
  x-coordinate rhs (4−2t, t, −2) was carried into the
  slice-coordinate tie system instead of the correct (4,
  t−2, −2). On the branch_A slice B's constant is −4
  EXACTLY (the t-terms cancel — a μ1 case-(i)-style
  cancellation), so the B-row rhs is 4; the G-row rhs is
  t−2. THE TOTALS WERE ALWAYS RIGHT (B₁ = −2, B₂ = +1,
  N = −2t+t² = −t(2−t); re-verified by direct determinant
  at t = 1/4: N = −7/16; and μ3a's identity holds exactly:
  rhs⁰ = (4,−2,−2)ᵀ = G(0)w*(0) at the candidate limit
  w*(0) = (−2,2), where all three active entries vanish).
  The corrected attribution: det[cols⁰|rhs¹] = 0 and
  det[cols⁰ with s¹|rhs⁰] = −2 — the D4 branch_A
  first-order margin is carried ENTIRELY by the MOVING
  GRADIENT COLUMN (B's s-gradient t), not the moving rhs.
  Correction appended in-file (dated bracket); the μ3c
  proposition statement itself is unaffected. CONSEQUENCE
  for the (ν)-test design: the cancellation landscape
  includes gradient-carried first-order margins — the
  probe-22 family must move B₁ through 0 by tuning BOTH
  the gradient-motion and the rhs-motion rates.
  Catch tally now SEVEN, all pre-machine/pre-commit or
  caught-on-rework: D3 (three), D4 (two), μ3c compact form
  (one, pre-commit), μ3c attribution (one, post-commit
  caught within hours by the standing re-derivation
  reflex).
- Continuation 11 (2026-11-19, eleventh unit — probe 22 the
  (ν)-test, (λ20) LANDED): the B-rate c₀-shift family
  D4(ν; c₀), c₀ ∈ {0,2,−1,−2}, margins twice-hand-derived
  (pass 1 + the convention-corrected pass 2) + a third
  entry-by-entry box-audit. THE CONVENTION CATCH ((ν1),
  the biggest design discovery): pass 1 wrongly treated
  the region walls (F, G) as DOMAIN rows for walk-node
  margins; the registered D4 evidence overthrew it (N_G
  down dim None with the margin −5/4 defined; branch_A
  down's live zeros at the BOX floor s=0) — all margins
  re-derived over slice∩box with walls as pure ENTRIES;
  this overturned pass-1's branch_A-up (−t² → the (B,G)
  RIDGE at the box corner z=0, J/(1+t) = −t²/(1+t) — a
  NEW regime-dependent denominator, (ν2)) and branch_B-up
  at c₀=−2 ("dead" → ALIVE at the box corner w=−c₀ with
  the G-entry value −t, dim None via the dead region —
  the D2-lesson structure, (ν3)). Also caught pre-run:
  the J(c₀=2, t=1/2) = 7/4 arithmetic scare ((ν4)) and
  the third-pass box-audit items ((ν5): the root-down
  c₀>0 A=B balance point OUTSIDE the box — the vertex
  wins with c₀t; the box floor s ≥ 0 killing the phantom
  down-sliver; the shifted-frame ride t(c₀+w)/2). RUN-1
  (824 checks: 820 PASS, 4 FAIL, preserved VERBATIM at
  math/m007_sidefree_probe22-run1-FAILED.txt): (i) a
  witness-branch code bug (c₀=0, t<0 fell into the DEAD
  branch; margins/dims right); (ii) a GENUINE PREDICTION
  ERROR — the branch_B up (ride,G) tent J/(2+t) at
  c₀=2, t=1/2 is F-dominated (F(w*) = 3/10 < 7/10); the
  machine revealed the branch_B UP REGIME SWITCH at
  t = 2/(3+c₀) ⟺ w* = 1 (the three-way (F,ride,G) tie at
  the t-free w=1): below the boundary the (ride,G) tent
  J/(2+t); above it the STATIC (F,G) INTERIOR TENT at
  w=1 with value 1−t — J-INDEPENDENT, continuously
  extending the t=0 value 1; the min-law
  BM = min(J/(2+t), 1−t) for c₀ ∈ {0,2,−1}; the near-0
  order law intact (the (ride,G) regime governs t → 0+,
  slope (2+c₀)/2 = 2 at c₀=2). Dated correction (p22-1)
  in the probe docstring; run-2 ALL PASS 826. REGISTERED:
  (λ20) as §6.7 addendum 12 (the jet law, the (ν)-answer,
  the regime table, the honest record); the μ3e bracket
  RESOLVED in §6.7(μ3p); the ledger finding-66 entry +
  the λ-list extended through (λ20); STATE finding 66 +
  the next-actions bracket. THE (ν)-ANSWER: the B₁ =
  −(2+c₀) CANCELLATION at c₀=−2 is ALGEBRAICALLY REAL
  (both column-motion dets nonzero: −c₀ = +2 and −2,
  machine-checked; N = t²−(2+c₀)t = −J — the jet IS the
  Cramer numerator) but the Cramer candidate is
  BOX-INFEASIBLE (the tie contains the box slack
  u+2 = v ⟹ v ≥ 0; the hull test passes for ALL c₀ —
  the exclusion is geometric); the node fires via the
  ridge/corner HANDOFF with the same jet numerator — THE
  ORDER LAW SURVIVES; the c₀=−2 silence is the JET-LEVEL
  ORDER DROP (dJ/dt|₀ = 2+c₀ = 0), uniform across the
  J-nodes (root, branch_A, N_G, LEAF_G order 2) while the
  J_F-nodes and branch_B's corner stay order 1. μ3e
  resolves on the "possible" side WITH the geometric
  caveat: the cancellation stratum exists in the Cramer
  algebra but is box-clipped at k ≥ 1 — the silent
  margins still have the frozen-chord characterization
  UNLESS a wall/box-active candidate intervenes. Catch
  tally now ELEVEN (pre-machine: D3 three, D4 two, μ3c
  compact one, μ3c attribution one, probe-22 design four
  — the convention, the J-slip, the root-down balance,
  the phantom sliver; plus the (p22-1) machine-caught
  prediction error, honestly a MISS of the pre-registration
  but caught and corrected per discipline with the failed
  run preserved). Cost: probe 22 run-1 + run-2 ~6 s CPU
  total, pure Python/Fractions, no randomness; registration
  + records one working session. NEXT (ordered): (a) E37
  recompute chunk (the (λ20)/probe 22 laws) — ONE subagent
  launch then IMMEDIATE main-agent fallback; (b) the μ3b
  handoff mechanism write-up under the resolved dichotomy
  (the ridge/corner handoff named in the μ spine; then the
  μ1 proof — the two-case exhaustiveness + the degree-2
  bound, load-bearing for μ3c/μ3d); (c) the type map;
  (d) remaining threads unchanged (GAP B, exp-023
  coincidence law, Conjecture ε₁, adaptive leaf complexity,
  Claim-A formal proof, d ≥ 5 grids, multi-parameter d=3
  families, the (λ17)/(λ18) stratum-dichotomy write-ups,
  the low-priority fresh-context re-audits of (λ17)/(λ19),
  the (c2)(iii) double-pivot question).
- Continuation 12 (2026-11-19, twelfth unit — E37, CLOSED):
  the (λ20)/probe 22 recompute chunk LANDED — VERDICT PASS
  325/325 — as a main-agent-fallback chunk after exactly ONE
  silent subagent death (no artifacts; the one-launch
  discipline held — no relaunch loops wasted). The fallback:
  fresh stdlib-only, DIFFERENT architecture from the probe —
  a 4-variable (x, v) vertex-enumeration LP in x-space (pins
  as two-sided domain rows, the walls as pure entries, the
  box as domain; completeness: the domain is bounded so the
  max face is a polytope whose vertices have active rank 4
  and are found by nonsingular 4-subsets; no feasible vertex
  ⟺ empty), dim as the affine hull of the enumerated vertex
  set, an exact span-test vacuity drop (g vacuous ⟺ g in the
  span of the pins — the registered identically-zero-on-slice
  criterion carried exactly), and an independent SECOND
  method for branch_B (the 2-variable (w, v) line
  enumeration) agreeing at all 20 grid points. Honest run
  history, both preserved: run-1 8 MISMATCH — ALL at
  branch_B t=0, a single AUDITOR-SIDE vacuity-convention bug
  (the ≡0 ride entries x₁+2 = x₂+2 kept in the min, forcing
  0 where the registered convention drops them and the (F,G)
  interior tent at w=1 gives 1) — the E36 lesson recurring
  from the auditor's side: the conventions are load-bearing
  and the comparison design catches their mis-implementation
  before any law judgment; run-2 ALL PASS 325/325 (~5 s,
  deterministic). Every (λ20) claim reproduced: the 140
  margins + 140 dims across the four c₀ columns with every
  None distinction (dim-None vs margin-defined, verified as
  separate facts), the branch_A Cramer identities
  (D = −(3+t), N = t²−(2+c₀)t = −J at all 8 (c₀, t>0) — the
  jet IS the Cramer numerator), the cancellation dets
  (det[u⁰,s⁰,rhs¹] = −c₀, det[u⁰,s¹,rhs⁰] = −2; both nonzero
  at c₀=−2: +2, −2), the c₀=−2 Cramer-candidate
  box-infeasibility + the ridge witness (B = G = J/(1+t) at
  the box corner z=0) + the branch_B corner (G = −t) + the
  tent infeasibility (w* < 2), the (p22-1) min-law
  BM = min(J/(2+t), 1−t) with the regime boundary
  t* = 2/(3+c₀) = 2/5 verified to lie strictly between the
  grid points with both tents equal (3/5) there — the
  regime switch confirmed by BOTH methods independently —,
  the order-signature ratios (J-nodes order 2; J_F-nodes and
  branch_B order 1 at c₀=−2), and the c₀=0 regression against
  (λ19)/D4. NO registered value needed correction. Records:
  the report with the honest-provenance section (the
  deviation + the independence caveat: main agent registered
  the tables this session; the evidentiary value is the
  independent code path) at
  audits/scratch-critic/e37_m007l20_report.md, verified
  first-hand; the CRITIC-PROTOCOL E37 OUTCOME entry; the
  STATE twelfth-unit bracket. Tally: E29–E37 ALL PASS;
  main-agent-provenance entries E34, E36, E37;
  fresh-context re-audits of (λ17)/(λ19)/(λ20) queued
  low-priority. NEXT (unchanged from continuation 11): the
  μ3b handoff-mechanism write-up under the resolved
  dichotomy (then μ1), or GAP B; remaining threads as listed.

- Continuation 13 (2026-11-19, thirteenth unit — the μ3b′
  write-up, CLOSED): the μ3b interpretation completed into
  the candidate-invariant ORDER LAW on the (λ20)/E37 machine
  base (§6.7(μ3b′); STATE finding 67): the FEASIBILITY
  HANDOFF named as the second handoff type (interior Cramer
  candidate geometrically excluded — the tie contains a
  box slack ⟹ v ≥ 0, the hull test passing for all c₀ —
  the margin transferring to a box/wall-active boundary
  candidate); the branch_A ridge inherits the order (2×2
  tie on the box face, ±t² numerators) while the branch_B
  corner does NOT (the G-entry's own order-1 jet −t); the
  clean statement: the margin's order = the order of the
  numerator of the SELECTED candidate's tie system, with
  μ2's selection (crossings/clips/corners + hull test +
  FEASIBILITY) as the arbiter; the complete candidate-type
  picture (collapsing / plateau / boundary, with the census
  jump mediating (i)↔(ii) and the feasibility handoff
  (i)↔(iii)); μ3e's other side sharpened (a silent firing
  requires frozen-chord OR an order-2 jet; the cancellation
  stratum box-clipped before the attained margin). Every
  cited number machine-checked by probe 22 run-2 + E37. No
  new machine claims; DRAFT-level synthesis. NEXT: the μ1
  proof attempt (the two-case frame-split exhaustiveness +
  the degree-2 bound μ1(b) — the current GAP A keystone,
  load-bearing for μ3c/μ3d), or GAP B.
- Continuation 14 (2026-11-19, fourteenth unit — the μ1p
  proof, CLOSED): the GAP A keystone PROVED. μ1(a) the
  two-case split exhaustive AND characterized: a constant
  frame exists ⟺ (a¹,c¹) = λ(a⁰,c⁰) ⟺ A_t = (1+λt)A₀ ⟺
  the pin's zero-plane t-invariant as a set; the draft's
  "transverse-direction" parenthetical corrected (dated) —
  a first-pass derivation error caught at hand-proof time
  (a fixed point cannot ride a translating plane: λ = 0
  forces c¹ = 0). μ1(b) the degree-2 bound: linear frames
  constructed explicitly in the translation case and the
  rotation case (v₁ ∈ ker a⁰ ∩ ker a¹; the surjectivity of
  a⁰·|_{ker a¹}); the composition formulas displayed;
  degree ≤ 1 in case (i). THE REFINEMENT (dated; the
  draft's (b) FALSE without it): the rescale-translate
  sub-case admits NO affine frame — restricted constants
  P_f/(1+λt) — but the (1+λt) row-clearing restores
  polynomial degree ≤ 2 with UNCHANGED tie solutions; no
  machine family instantiates it; probe 23 QUEUED. μ1(c)
  the (λ5) port literal in case (i) ((λ11c) applies
  verbatim); cases (ii) feed exactly μ3c's hypothesis.
  Multi-pin remark proved for the machine configurations
  (the D4 branch_B wiring IS the (ii-β) construction:
  cross3 = (−t,−t,−2)); pin-annihilation registered beside
  D(0) = 0. μ3c/μ3d now UNCONDITIONAL (the μ3p register
  updated); the μ spine's load-bearing residue = the
  μ2/μ4 candidate comparison. Derivation catches this
  unit: TWO (twelve and thirteen in the tally). Records:
  §6.7(μ1p) + the register update + the ledger extension
  + STATE finding 68. NEXT: probe 23 (the
  rescale-translate corroboration), then the μ2/μ4
  candidate-comparison proof, or GAP B.
- Continuation 15 (2026-11-19, fifteenth unit — probe 23 /
  (λ21), the μ1p machine corroboration, CLOSED): run-3 ALL
  PASS 90 checks; runs 1–2 preserved verbatim with the
  dated corrections (p23-1)/(p23-2). Verified: the
  constant-frame cases (the t-cancellation const_B = −4;
  the (1+2t)(x₁−x₂) rescaling pin — identical
  restrictions, parallel gradients); the pure-translation
  pin (no constant point; the linear frame; the degree-2
  composition const_E = −t²/2 = t²·(a_E¹·x₀¹) EXACT); the
  rotation pin (the μ1p construction machine-realized;
  both composition formulas coefficient-by-coefficient,
  the t¹ const coefficient exactly 0); THE
  RESCALE-TRANSLATE REFINEMENT (the no-affine-frame
  inconsistency swept; const_E = −t²/(2(1+2t)) rational;
  P_E = −t²/2 polynomial; THE ROW-CLEARING: identical tie
  solutions from the rational and cleared systems at
  every grid t; all cleared coefficients polynomial
  degree ≤ 2); the D4 branch_A standing hypothesis
  value-by-value. Honest record: (p23-1) a frame-origin
  carryover — the (p20-1) class, now MACHINE-CAUGHT;
  (p23-2) three machine-caught slips (the P23-4 origin
  dropping −c⁰ — the origin must satisfy the pin; a
  cleared_E sign slip; the P23-6 F/G constant swap in the
  pre-registration itself — the correct values match the
  registered tie rows). No μ1p LAW changed (frame-
  covariant). Derivation catch tally: SEVENTEEN.
  Registered as §6.7 addendum 13 + the ledger extension +
  STATE finding 69; E38 QUEUED in the protocol. NEXT: the
  μ2/μ4 candidate-comparison proof (the remaining μ spine
  keystone), or GAP B.
- Continuation 16 (2026-11-19, sixteenth unit — the
  μ2p/μ4p proof, CLOSED): the candidate comparison PROVED;
  THE μ SPINE PROVED END-TO-END. (A) the hull test both
  directions (the convex-combination global bound; strict
  separation with the explicit ridge direction). (B) the
  rigidity + uniformity: the ε-window derived from t=0
  data (subsequential compactness); two hypotheses
  surfaced — node existence (H1) and non-binding isolated
  vacuities (H2) — and the BINDING alternative is the
  (λ9b) W-jump mechanism GENERALIZED TO ALL k (a
  constructed counterexample; the D4 ride specimen
  machine-checked non-binding). (C) the comparison: the
  square-system generator (r+s = k+1 ties + corner
  evaluations); m(t) = the finite max of capped values,
  attained — the rank argument (unique solution ⟹
  nonsingular square subsystem) + the ridge-following
  with flatness-by-contradiction. Corollary: the order of
  m(t) decided among finitely many hull-passing
  candidates (μ3c candidate-wise) — the firing-lemma
  input. Residues registered (identically-singular
  systems; the (λ9b) stratum at k ≥ 1; node annihilation);
  the μ3p register updated (item (b) discharged); μ6
  bracketed; GAP A's residue = the TYPE MAP + walk
  termination. Twice-derived; no machine claims; probe 24
  QUEUED (Part C on the D-slices). Records: STATE finding
  70. NEXT: probe 24, then the TYPE MAP, or GAP B.
- Continuation 17 (2026-11-19, seventeenth unit — probe 24 /
  (λ22), the μ2p/μ4p machine corroboration, CLOSED): run-1
  ALL PASS 513 checks (first run clean, 1.2 s). The
  candidate comparison verified on the full D4 walk: the
  fresh generator complete at every cell (m_cand == m_LP ==
  the registered tables, the None cells via empty-domain
  walls); attainment cap-inactive at a nonsingular tie
  candidate + the relative hull passing at every non-None
  k ≥ 1 cell (the c₀=−2 attainer = the registered (λ20)
  ridge witness); the saddle specimen (the bare crossing
  t²/(3−t), hull fails, the ascent direction (1,9), value
  below the margin); the winner's hull weights = the (λ20)
  witnesses (1,t,2)/(3+t). One design-time catch (the
  AM_TAB/RDIM table conflation, caught against the closed
  form pre-code). THE μ SPINE PROVED END-TO-END AND
  MACHINE-CORROBORATED (μ1p+(λ21), μ3p, μ2p/μ4p+(λ22)).
  Registered as §6.7 addendum 14 + STATE finding 71; E39
  QUEUED. NEXT: the TYPE MAP, then the k=2 firing-lemma
  assembly, or GAP B.
- Continuation 18 (2026-11-19, eighteenth unit — μ7 +
  (λ23), the port principle + the type map, GAP A piece
  (a), CLOSED): (A) the walk-coincidence lemma (the k=2
  node's descendants = the restricted problem's own d=2
  walk; E37-cited); (B) the corner identity generating
  the three (λ20) closed forms one line each, the
  feasibility gates = the regime boundaries; (C) the
  type map theorem (exhaustive via μ2p-B: the face
  trichotomy + the ridge-reduced plateau + the gate
  subtypes); the six-cell D4 type table with the D1
  t-cancellation EXPLAINED (both closed forms carry the
  c₀ factor). Probe 25 run-1 ALL PASS 87 (first run
  clean): the four-family hand table complete at all 20
  cells; the gates; the census. Three design-pass
  catches, all pre-probe (tally EIGHTEEN). GAP A's
  residue: solely piece (b), the per-type firing-lemma
  assembly. Registered as §6.7 addendum 15 + landing
  bracket + STATE finding 72; E40 QUEUED. NEXT: the T1
  firing-lemma assembly, then T2/T3, or GAP B.
- Continuation 19 (2026-11-19, nineteenth unit — (λ24),
  GAP A piece (b) opened: the T1 firing-lemma assembly):
  (A) the two conventions fixed against the frozen
  tables (firing = the margin event; per-t-slice-
  identical vacuity drops — both machine-proved via
  BM_TAB[F(0)][0]=1 / down=0); (B) the (λ20) branch_B
  route DATED-CORRECTED — the child margin JUMPS
  (1→0 down at c₀=0; 1→−t up at c₀=−2): branch_B fires
  at DEPTH 1 (the μ4p vacuity-jump stratum at k=1),
  the I4 citation inapplicable (edge-hosted θ₀-slices:
  no box-strict witness; dim(θ₀)=1 non-constant despite
  t_C(θ₀)=1) — GAP A STRENGTHENS (both instances at
  depth 1); design-catch NINETEEN (pre-write); (C) the
  CHILD-TRACE LEMMA PROVED (p* ∈ the region at θ₀;
  every active-matrix-entry child non-constant except
  the tangent triple; death sides exception-free);
  (D) the (c1′) WALL-PEEL wrinkle PROVED on peel sides
  with V>0 (the window argument: both slice-
  coefficients O(t) + the boxed parameter ⟹ the signed
  range O(t) ⟹ the child fires at depth 1); residues
  r0–r3 enumerated; (E) the T1-ASSEMBLY THEOREM stated
  (the V>0 hosted route PROVED end-to-end, both machine
  instances on it; not-hosted = I4-d3 pending; the
  six-cell route table machine-COMPLETE). NO new run
  (the evidence was already registered). Registered as
  §6.7 addendum 16 + STATE finding 73; E41 QUEUED.
  NEXT: probe 26 candidacy (V=0 hosted; not-hosted
  dim(θ₀)=0 T1 child; stay-hosted), the I4-d3 formal
  write-up, then T2/T3, or GAP B.
  [Same continuation, later: E38 (the (λ21)/probe 23
  recompute chunk) DONE — VERDICT PASS 132/132
  (main-agent fresh-implementation fallback after the ONE
  silent subagent death, the fourth infra failure; tally
  E29–E38 ALL PASS). The auditor's independent closed forms
  for the I5 tie (s = (t²−t+2)/(t−1), v = 2t/(t−1)) match all
  registered values; the μ1p composition formulas verified
  coefficient-by-coefficient on every instance; the
  (p23-2)(iii) corrected F/G constants confirmed. Queue: E39,
  E40, E41.]
  [Continuation 20, 2026-11-19: E39 (the (λ22)/probe 24
  recompute chunk) DONE — VERDICT PASS 366/366
  (e39_recompute.py + e39_m007l22_report.md; main-agent
  fresh-implementation per the one-launch-then-fallback
  discipline, ONE background subagent launch
  ses_e0e6631c8ffeZexiyuoRzSnX6e — RESOLVED: silent death,
  no text response, no file written, the FIFTH
  consecutive infra failure, no relaunch).
  The candidate-comparison corroboration independently
  rebuilt: the exact LP + the μ2p-B square-system
  generator + the μ2p-A relative hull test from the D4
  forms with the conventions re-read from the registered
  source; the finite generator COMPLETE on the full walk
  (m_cand == m_LP == tables at all 80 cells, None == None
  at the 10 dead cells); attainment 70/70 (the c₀=−2
  branch_A attainer EXACTLY the (λ20) ridge witness); the
  saddle specimen genuine (1/44 and 1/10, hull FAIL,
  ascent (1,10)); the winner's hull weights EXACTLY
  (1,t,2)/(3+t); the leaves 40/40. Two audit-side pre-run
  slips (frame-origin class, third instance: parameters
  measured from the NODE BASE POINT — the N_G u-domain
  [0,4]; the branch_B w ≥ 2 wall), both caught against the
  registered source, the registered tables RIGHT both
  times — no registered value corrected. Tally: E29–E39
  ALL PASS. Queue: E40 (probe 25), E41 (addendum 16).]
  [Same continuation, later: the E39 subagent launch
  RESOLVED — silent death (no text response, no file
  written), the FIFTH consecutive infra failure; the
  main-agent E39 verdict (PASS 366/366) governs; provenance
  notes updated in the report + ledgers; no relaunch.]
  [Same continuation, later: E40 (the (λ23)/probe 25
  recompute chunk) DONE — VERDICT PASS 220/220
  (e40_recompute.py + e40_m007l23_report.md; main-agent
  fresh implementation; the ONE background subagent launch
  ses_e0e63c954ffeNEswtkQFa49LlR RESOLVED: silent death,
  no text response, no file written — the SIXTH
  consecutive infra failure; the main-agent verdict
  governs; no relaunch). The μ7 type-table rebuilt in the
  (q,s) slack frame: corner identity from the original
  form, the three closed forms via exact solves, the
  four-family fully-capped hand table == AM_TAB == LP at
  all 20 cells, gates 40/40, census 20/20, per-regime
  active-set laws + LAW4 all PASS. No audit-side
  mathematical slips (the frame-origin lesson applied); no
  registered value corrected. Tally: E29–E40 ALL PASS.]
  [Same continuation, later: E41 (the (λ24)/addendum-16
  recompute chunk) DONE — VERDICT PASS 75/75
  (e41_recompute.py + e41_m007l24_report.md; main-agent
  fresh implementation; ONE background subagent launch
  ses_e0e618a0bffexeKqhNQYFmJ989 — RESOLVED: silent
  death, no text response, no file written, the SEVENTH
  consecutive infra failure; no relaunch). The addendum-16
  machine claims rebuilt: the Part-A conventions (the
  edge-hosted branch_B θ₀-slice x₁ = x₂ = −2 identically;
  the per-t-slice drops giving BM_TAB[F(0)][0] = 1; the
  pointwise-0 slacks NOT dropped, BM down = 0 with the
  domain collapsed to w=0); the Part-C child-trace (p* =
  the corner (−2,−2,−2) attains m = 0 on branch_A at both
  c₀; p* ∈ R_N(0), R_{C_B}(0), R_{C_F}(0); the active
  matrix entries {B, F} = (H1) at both c₀; the dim
  patterns (0,0,1,1,1), (1,1,1,None,None),
  (None,None,0,1,1) via a FRESH interval-intersection
  engine; the triples (0,1,1)/(None,0,1); the I4 contrast
  dim=1 with V=1); the Part-D window (a(t) = c₀t/2,
  b(t) = t/2, both degree 1, vanishing at θ₀; the O(t)
  window bounds; the firing divergences 1/|t| and
  (1+t)/t) — PLUS the supplementary finding: the
  divergence signature holds on ALL FOUR live sides of
  the two hosted instances (c₀=0 up m = t(2−t)/(2+t);
  c₀=−2 down m = c₀t/(2−t)), exactly as the window lemma
  predicts for every peel side; the Part-B backstops
  (LFM down = t, LGM down = t−t²/2, divergences 5→9 and
  21/4→73/8). Three pre-run code fixes (a Unicode-operator
  syntax slip, a dead line, the corner entry list), no
  mathematical slips, no registered value corrected.
  Tally: E29–E41 ALL PASS. THE CHUNK QUEUE IS EMPTY. NEXT:
  probe 26 candidacy, the I4-d3 write-up, T2/T3, or GAP B.]
  [Same continuation, later: the E41 subagent launch RESOLVED —
  silent death (no text response, no file written), the
  SEVENTH consecutive infra failure; the main-agent E41
  verdict (PASS 75/75) governs; provenance updated in the
  report + CRITIC-PROTOCOL + this log; no relaunch.]
  [Same continuation, later: PROBE 26 CANDIDACY — the first +
  second hand passes on the D5 (r2) V=0 hosted specimen DONE
  (math/notes/M007-probe26-design-draft.md; pre-registration,
  no machine run). D5 := D4 with G′ = G−2: the hosted child
  has V = 0 and is quiet at every c₀ (the (r2) core:
  V = 0 ⟹ no firing machine-wide); the parent branch_A quiet
  (m(0)=0 at the corner, ALL THREE matrix entries active,
  dims (0,0,0,None,None), point/death sides — child-trace
  hypotheses hold); the siblings N_F (None, 4/3, −2t) and
  N_G′ (−t, 4/3, None) FIRE via the const-entry
  VACUITY-JUMP stratum at all c₀; both leaves FIRE via the
  re-bound-slack W-jumps ((t, 4, −2t) and (t(c₀−t)/2, 4,
  −2t)). One family, both T1 residues. Discipline: c₀=0
  twice-derived; the extensions once; PASS 3 by the shift
  method (G′ = G−2 vs the frozen D4 closed forms) required
  before the probe-26 registration. NEXT: pass 3 → the
  probe-26 registration; the (c1)/(c2) and (r1) design items
  open.]
  [Same continuation, later: PASS 3 on the D5 design —
  DESIGN-CATCH No. 20 (the u→q +4 slip in pass 2's N_F/N_G′
  B-rows; the spurious "vacuity-jump sibling firings"
  RETRACTED; corrected tables (None, 0, −2t) and
  (t(c₀−t)/3 / c₀t−t², 0, None), both quiet; corrected rows
  hand-derived twice in-pass then machine spot-checked);
  the full c₀≠0 dim rows derived (branch_A 2D down at
  c₀<0; child-trace hypotheses hold only at c₀ ∈ {0,2});
  NEW LAW CANDIDATE: the vacuity re-bind NON-firing
  (re-bind + θ₀ cap 0 ⟹ quiet). The corrected picture: the
  whole k≥1 walk quiet, only the leaves fire — the purest
  (r2) specimen. All tables now twice-derived; NEXT: the
  probe 26 registration. Tally: TWENTY design catches.]
  [Same continuation, later: PROBE 26 REGISTERED AND RUN —
  run 1 FAIL 13/500 (preserved verbatim at
  m007_sidefree_probe26-run1-FAILED.txt), the failure being
  DESIGN-CATCH No. 22, the first MACHINE-caught design error:
  the branch_B up wall at c₀ ∈ {−1,−2} (the re-bound ride
  wall cuts the θ₀ attainer out of the domain; both hand
  passes had checked entry values but not the wall) — the
  hosted child FIRES UP AT V=0 via the wall re-bind, m =
  c₀−t. THE (r2′) REFINEMENT: V=0 kills the window-lemma
  route but not the wall-re-bind route; quiet ⟺ the θ₀
  attainer stays feasible. The c₀=0 GAP-A column was untouched
  (run 1 passed it fully). Corrected rows twice-hand-re-derived
  (domain-floor + direct evaluation), re-registered (498
  checks), RUN 2: VERDICT PASS 498/498. No contradiction with
  (λ24) — the firing cells sit outside the child-trace
  hypotheses (2D parent down region at c₀<0). Also
  machine-confirmed: the vacuity re-bind non-firing at N_F;
  the G-shift-invariant release/ride balances vs the frozen
  D4 tables. Tally: TWENTY-TWO design catches. NEXT: the
  (c1)/(c2) not-hosted specimen design; the (r1) question;
  I4-d3 write-up; T2/T3; GAP B.]
  [Same continuation, later: PROBE 27 — the not-hosted T1
  route on the FROZEN family D4 (route-level registration,
  NO new family) — DESIGN PASSES 1–3 (twice-hand; NO
  design-catch; the frozen-table anchor as the second
  hand after the E42 subagent SILENT DEATH — the EIGHTH
  consecutive, E34–E42, no artifacts), REGISTRATION
  (P27-1…P27-13; the pre-run audit fixed a dead-code parse
  hazard, three tautological pseudo-checks, and the
  registered-count slips 269 → 280 — code fixes, NOT
  design-catches), RUN 1: VERDICT PASS 280/280
  (math/m007_sidefree_probe27.py + -out.txt). THE
  SPECIMEN: branch_A's θ₀ maximizer locus is the PLATEAU
  SEGMENT {0}×[0,2] with two nonsingular μ2p-B endpoints
  of DIFFERENT types — (0,0) T1 box-corner {B,F} (the
  (λ23) reading) and (0,2) T2 WALL-RIDER {B,G} (new) —
  and the T2-endpoint child N_G (pin A,G) is the
  NOT-HOSTED child (θ₀ dropped-set ∅ — the HOSTEDNESS
  DETECTOR law; pin mid-box x₃=0; the region collapses to
  the edge point (−2,−2,0), dim(θ₀)=0 — the (λ15)(c1)
  case-(B) structure). BOTH I4-d3 DICHOTOMY BRANCHES on
  this one child across the c₀ map: c₀=0 the FIRING
  branch (the DEPTH-1 WALL-CLIP: u_B = J/2 out-of-box, m
  = (−2)·gap = J = t(2−t), slope 2, the tent J/3 < 0
  out-of-domain — I4 step (3)); c₀=−2 the RIGIDITY branch
  (N_G SILENT order-2, m = −t², m/t² = −1 — the (λ22)
  jet cancellation IS the I4 rigidity; I4 step (4)
  forces the k=0 child: LEAF_G fires at DEPTH 2 with the
  W-JUMP 2 → −t²/2, ratios (17/4,65/8,65/8,17/4) all >
  4 with the 1/|t| divergence — the step-(4) algebra
  VERBATIM: c=2, the gap −t²/2 = O(λ²) ≢ 0, the
  co-candidate x2+2 the same). TWO DATED NOT-VALUE
  CLARIFICATIONS registered: the (λ22) firing-census
  phrasing (root/branch_A/N_G SILENT at c₀=−2; LEAF_G
  fires via the jump) and the (λ15) Part C (c2) ERRATUM
  (the general-line one-point⟹vertex claim FALSE outside
  the A-skeleton — counterexample (2+u,−2+u,0) at
  (2,−2,0) — restored in-class by the pin-forced
  equal-direction structure). The (c2) not-hosted SCOPED
  OUT of the skeleton (the direction census; the {B,F}
  box-vertex slice off-walk, degenerate); the
  class-extension entry QUEUED to the write-up. HONEST
  REDUNDANCY: the not-hosted route never uniquely
  load-bearing in D4 (a hosted co-route fires at depth ≤
  1 at every cell; the V=1>0 coupling remark DATED
  DRAFT). All quoted frozen tables verified FIRST-HAND
  pre-run. Tally: TWENTY-TWO (unchanged). NEXT: the
  I4-d3 formal write-up ((c1)/(c2)/(c1′) + (r2′), with
  the erratum correction + the class question), the (r1)
  stay-hosted question, (r3) pinned-inert, T2/T3, GAP B.]

  [Same continuation, later: the I4-d3 FORMAL WRITE-UP (the
  (λ25) Part E queue item EXECUTED) — REGISTERED as §6.7
  addendum 18 + the λ-ledger (λ26). Lemma I4-d3 PROVED (the
  k = 1 firing port at d = 3): the forcing step d-free
  verbatim; the collapse taxonomy with the j′ ∈ {1,2,3}
  closing-wall census + the single-point case; the (λ7)
  ≍-equivalence PORTED with the multi-closer structure (g > 0
  ⟹ m = κg, the uncapped bracketing tent, κ =
  −b_λb_{e*}/(b_λ−b_{e*}) > 0, incl. the SWAPPED-pair
  orientation; g < 0 ⟹ m ≤ −c₀|g|, the squeeze bound, both
  slope signs always present among the closers); the
  ORDER-FREE child step with the all-co-≡ 0 exclusion — THE
  (H1) HYPOTHESIS DROPPED from the lemma (the exclusion
  itself forces the child point into the box: annihilation
  sides cannot hide; (H1) survives as the None-margin census
  qualifier only); the (r3) pinned-inert residue LOCALIZED
  to non-flip sides. DATED CLARIFICATION of the (λ15) Part C
  "both gaps" rigidity phrasing (the conclusion stands, the
  mechanism reading corrected: silence forces only the
  bracketing gaps; the co-gaps are handled by the step-(4)
  dichotomy — that is what makes it a fortiori). THE (c2)
  CORRECTION PACKAGE: the face-point exclusion PROVED (one
  point ⟹ ≥ 2 closing walls; the erratum confirmed); the
  in-class vertex forcing PROVED for equal-pair pins (the
  proof of the (λ25) D(ii) restoration phrase); the PIN-PAIR
  CENSUS complete over the six pairs with the NEW {B,G}
  NOT-HOSTED single-point EDGE touch (the erratum geometry
  REALIZED in-class, off-walk: dims (None,None,0,1,1) at
  c₀=0 with the hand margin J/3 firing up — the FIRST
  disjunct on a (C) node; (None,None,0,None,None) at c₀=−2 —
  double annihilation, (H0) with NO defined margin side; the
  child {B,G}+A = LEAF_G by the pin-set coincidence — both
  dichotomy branches machine-anchored) and the {B,F}
  HOSTED-vertex clarification (the dropped-set is {x3+2});
  the (λ25) Part D(iii) class-extension sentence CORRECTED
  (the not-hosted (c2)-edge is IN-CLASS at {B,G}; only the
  no-annihilation single-point needs the class extension —
  REFRAMED as a census item). Corollary I5-d3 ASSEMBLED
  (routes (i) I4-d3 / (ii) (c1′) V>0 PROVED / (iii) (r2′)
  machine+derived; residues (r0)–(r3) enumerated, (r3)
  localized; the D4 redundancy honesty unchanged). E43 = the
  FIRST LIVE SUBAGENT RETURN after E34–E42 (eight
  consecutive silent deaths): 9/9 PASS on the census
  arithmetic (the six-pair table, the {B,G} emptiness
  asymmetry, J = −t², the 3-pin solve (J/2−2, J/2−2, −t),
  κ = 2/3). NO new machine run; the {B,G} node margins stay
  DERIVED-HAND (probe-28 candidacy). Tally: TWENTY-TWO
  (unchanged). NEXT: probe 28 (the off-walk {B,G}/{B,F}
  census), the (r1) stay-hosted question, (r3) pinned-inert
  (non-flip sides only), T2/T3, GAP B.]
  [Same continuation, later: PROBE 28 (the off-walk census
  unit, the (λ27) ledger entry) DONE — RUN 1 ALL PASS
  412/412, FIRST-RUN CLEAN, tally unchanged (TWENTY-TWO).
  The (λ26) Part E queue item (a) EXECUTED:
  math/m007_sidefree_probe28.py + -out.txt, design record
  math/notes/M007-probe28-design-draft.md (passes 1–3; the
  §4 counts reconciled to the final registration PRE-RUN).
  REGISTERED: (A) the six-pair θ₀ table (cross3; box types;
  the LINE-LEVEL dropped-sets — the hostedness census; the
  point-level zero-sets per P27-11; the EXIT censuses — both
  touch points close through the two DIFFERENT walls with
  OPPOSITE slopes, the hosted x3+2 never an exit wall; the
  active censuses); (B) the {B,G} node (margins m = J/3 on
  the six up-alive cells, the uncapped (A,x2+2)-tent at
  p* = 2J/3; dims == the frozen NGDIM rows at all four c₀;
  down-None annihilation at every c₀; dead-dead at c₀=−2);
  (C) the {B,F} node (margins m = JF/3 on the four
  up-alive cells; dims == the NFDIM rows; the
  constant-wall x3+2 = t down-kill at every c₀; dead-dead
  at c₀ ∈ {−1,−2} — a SECOND double-annihilation
  realization); (D) the pin-set coincidences ({A,B,G} =
  LEAF_G, {A,B,F} = LEAF_F: fresh 3×3 solves == the builder
  points at all 20 cells each; child margins == LGM_TAB/
  LFM_TAB at all 40 cells; kept-min c = 2 at both θ₀);
  (E) the depth-2 firing columns (the NEW load-bearing
  cell: {B,F} c₀=0 — the QUIET node's child LEAF_F fires
  BOTH sides, ratios (5,9,63/8,15/4); the dead-dead
  children at {B,G} c₀=−2 and {B,F} c₀ ∈ {−1,−2});
  (F) the two design-time laws: (L1) THE MIRROR LAW ({B,X}
  == the one-sided N_X — the NGDIM/NFDIM dims rows at all
  four c₀ + the NGM/NFM up-columns wherever the one-sided
  node is alive: the same μ3 tie shape 3v = J, the same
  κ = 2/3 and gap J/2 on both slice families) and (L2)
  THE FLAVOR-SPLIT LAW (the (λ7) order note on BOTH
  flavors in-class at c₀=0: {B,G} FIRES depth-1, slope
  2/3 — the first-order gap J/2 = t(2−t)/2; {B,F} QUIET
  depth-1 — the RIGID gap JF/2 = t²/2, m = t²/3, m/t² =
  1/3, the first in-class HOSTED single-point second-order
  node — child firing at depth 2; the firing ORDER is
  entirely the GAP order). DATED CONVENTION NOTE (P28-8):
  the {B,F} c₀=2 up cell has an INCREASING ratio table
  with a NONZERO limit (2/3) — the ratio-monotonicity
  signature is NOT order-equivalent in general; verdicts
  from the exact closed forms. PROVENANCE: twice-hand
  (passes 1–3); ALL 40 frozen LEAF cells verified
  first-hand pre-run; the pass-2 scratch min-slip (9/32
  vs 1/4 at c₀=2, t=1/4) caught BY THE ANCHOR — a dated
  note, NOT a design-catch; E44 (background subagent,
  second consecutive live return) 15/15 PASS on the
  design tables pre-run. Ledgers: M007 (λ27) + STATE
  finding 76 + CRITIC-PROTOCOL E44 outcome. NEXT: the
  reframed class-extension census item (the single-point
  θ₀-slice with NO annihilation side — the mixed-normal
  rotation family); (r1) stay-hosted; (r3) pinned-inert
  (non-flip sides only); E45 candidacy (the probe-28 laws
  recompute); T2/T3 assemblies or GAP B.]

[2026-11-19, Continuation 22 — the (λ28) unit + the E45/E46
  chunk outcomes. THE CLASS-EXTENSION CENSUS ITEM CLOSED.
  (a) E45 (the probe-28 laws recompute chunk): the
  background subagent returned SILENT (the first after the
  two live returns E43/E44) — the MAIN-AGENT FALLBACK
  governs: math/e45_recompute.py (fresh code: the
  x1-parametrization, Cramer, an independent max-of-min
  engine) VERDICT 249/249 PASS — every registered probe-28
  law reproduced by a third code path; one tautological
  pseudo-check caught at write time (code fix, not a
  design-catch; tally TWENTY-TWO). (b) THE (λ28) UNIT:
  addendum 19 in M007 (the D6 family — the minimal
  even-driver extension of the frozen D4, B″ =
  −x1−x2−4+(1+c0)t² — REALIZES the no-annihilation
  single-point (C)-node: c0 ∈ {2,0} BOTH-SIDED alive with
  the first (C)-rows (1,1,0,1,1), c0=−1 the FROZEN flavor
  m ≡ 0 with NO (H0) flip at all, c0=−2 dead-dead with the
  J6 = −t² = D4-J coincidence); THE CHORD-VISIBILITY LAW
  PROVED (the sum-slice ∩ box nonempty iff J ≥ 0) + THE
  PARITY FORCING + THE NO-FIRST-ORDER-BOTH-SIDED COROLLARY
  (both-sided aliveness forces the even relaxation J =
  αt², α ≥ 0 ⟹ m = αt²/3 SILENT both sides) — the
  FIVE-FLAVOR corner census COMPLETE, every flavor
  machine-realized ((i) first-order one-sided D4, (ii)
  rigid one-sided the co-kill, (iii) rigid both-sided D6
  [NEW], (iv) frozen D6 [NEW], (v) dead-dead). Pass-2
  self-audit caught one scratch slip pre-registration (the
  chord condition x1 ≤ J−2, not x1 ≤ J — dated note, not a
  design-catch). (c) E46 (the D6 second hand): SILENT (the
  second consecutive) — the MAIN-AGENT FALLBACK governs:
  math/e46_recompute.py (fresh x1-parametrized code) 273/
  273 PASS on every D6 design table, pre-run. (d) PROBE 29
  REGISTERED (m007_sidefree_probe29.py, 395 checks after
  the dated post-run correction — run 1 exposed an
  ARITHMETIC COUNT SLIP (the "16 alive cells" are 8; 395
  PASS lines, 0 content failures, verdict FAIL only on the
  count contract, preserved verbatim as
  m007_sidefree_probe29-run1-FAILED.txt); run 2 ALL PASS
  395/395 — first-run-clean content). Ledgers: M007
  addendum 19 (λ28) + the status row clause; STATE finding
  77; CRITIC-PROTOCOL E45 + E46 outcome blocks (the
  twenty-fourth + twenty-fifth units). NEXT: the (r1)
  stay-hosted realizability question; (r3) pinned-inert
  (non-flip sides only); the unnumbered probe-27 recompute
  candidacy; T2/T3 assemblies or GAP B (the (λ14) general
  vertex-reduction).]


[Same continuation, later: the (λ29)/(r1) stay-hosted unit.
Pass 1 (design scratch) + pass 2 (columnar re-derivation)
of the D7/D8 specimens; the design draft written; the E47
subagent launch (the chunk's ONE second hand) returned
SILENT (the third consecutive) — the main-agent fallback
math/e47_recompute.py (fresh x-space Cramer code) ran
323/323 PRE-RUN and caught the D8 c0=0-up closed-form slip
(the twice-hand passes had t²/(1−t) then m = t; the TRUE
form the B×G tie t(2−t)/(1+t), m(0, 1/4) = 7/20) —
DESIGN-CATCH TWENTY-THREE — plus the margin-convention
gap (the D8 dead-side cells: live fixed domain, empty
region ⇒ the dated REGION-window clarification) and the
count reconciliation 349→347 caught at code-write time.
Addendum 20 written (the STAY-HOSTED LEMMA + the FIXED-SET
corollary PROVED; the specimens + firing routes; the
(r1) verdict REALIZED + REDUCED with the dated
corrections). PROBE 30 run 1: ALL PASS 347/347,
first-run clean. Ledgers: M007 addendum 20 (λ29) + the
status row clause; STATE finding 78; CRITIC-PROTOCOL the
E47 launch+outcome block (the twenty-sixth unit). NEXT:
(r3) pinned-inert (non-flip sides); (r2) the V=0
configuration; the probe-27 recompute candidacy;
T2/T3 assemblies or GAP B (the (λ14) general
vertex-reduction).]


[Same continuation, later: the (λ30)/(r3) pinned-inert-leaf
unit. Pass 1 (design scratch) + pass 2 (columnar
re-derivation) of the two specimens + the three-leaf D8
census — pass 2 caught two pass-1 L_G down-margin slips
PRE-draft (the (λ28) precedent; the tally stays
TWENTY-THREE); the design draft written. The E48 subagent
launch (the chunk's ONE second hand) returned LIVE — the
first after the three consecutive silent deaths E45–E47 —
all six tables + the three claims (a)–(c) PASS; the
main-agent fallback math/e48_recompute.py (fresh x-space
Cramer code) 268/268 PRE-RUN (the parent anchors incl. the
7/20 cell re-verified; the pinned-inert censuses); no
design-catch against the draft. Addendum 21 written (the
laws P1–P4 PROVED — P1 the fixed-wall pin law, P2 the
fixed-set inheritance, P3 the constant-point attainer
dichotomy with the PINNED-INERT ≠ QUIET refinement of
Lemma λ case (3), P4 the localization; the dated
DEGENERATE-PIN FALLBACK convention). PROBE 31: run 1 FAIL
16 — one code-side family slip (the fresh D7 solve checks
used the D8 F-pin x3+2−t instead of D7's t-free x3+2;
452/452 content checks passed) — preserved verbatim as
-run1-FAILED.txt; the dated fix; run 2 ALL PASS 468/468
(P31-1 [86] Specimen A: the all-quiet chain; P31-2 [149]
the L_B census + the quiet dim flip; P31-3 [158] the
L_F/L_G contrast rows; P31-4 [75] the localization
composite). The (r3) verdict: REALIZED (both flavors) +
REDUCED + LOCALIZED — (r3) CLOSED; dissolves as an
assembly threat. Ledgers: M007 addendum 21 (λ30) + the
status row clause; STATE finding 79; CRITIC-PROTOCOL the
E48 launch+outcome block (the twenty-seventh unit). NEXT:
(r2) the V=0 all-leaves-kept-min-≤0 configuration; the
probe-27 recompute candidacy; T2/T3 assemblies or GAP B
(the (λ14) general vertex-reduction).]

[UNIT TWENTY-EIGHT — the (λ31)/(r2) all-leaves-kept-min-≤0
unit, 2026-11-19: the LAST OPEN T1-ASSEMBLY RESIDUE CLOSED.
The (λ24) Part D residue (r2) — if every leaf of a hosted
V=0 flipping child had kept-min ≤ 0, no leaf could W-jump
and route (iii) would supply NOTHING — DISSOLVED: Q1′
(cited; V=0 alive ⟹ dim 0, the single attainer p*) + Q2
(cited with the DATED (V0)-note: the (λ26) step-(4)
preamble never uses (V0) — β* > 0 ⟺ in-region, β* < 0
outside, β* = 0 NEVER, hosted parents included) + Q3 (NEW,
PROVED: the kept-min attainer entry has NONZERO
restricted slope ⟹ the stacked boundary-pin leaf is
automatically GENUINE with β* > 0 — the all-≤0
configuration UNREALIZABLE) + THE HOSTED EXCLUSION PORT
(the main new proof: the (λ26) step-(4) exclusion ported
to hosted parents — the stay-hosted lemma's matrix-entry
extension, the finite-exception refinement, the
pinch-pair squeeze at a non-exceptional flip point ⟹ a
pinned-inert-quiet leaf under a flipping hosted parent is
impossible — route (iii) CLOSED IN SCOPE). The
firing-criterion senses disambiguated (assembly vs
swallow; the (λ31) verdicts name the sense); the (λ28)
flavor-(ii) erratum dated (NFM_TAB[2] β = 2/3: the
D4-{B,F} c₀=2 up row is flavor (i) FIRST-ORDER).
DESIGN-CATCH #24 (the tally TWENTY-FOUR): the draft T2
x2m row β* = −4 WRONG — the KEPT entry A = −8 binds at
(−6,2,−2); caught by the E49 fallback pre-registration;
dated-corrected (β* ∈ {−4,−8}); the census unaffected
structurally. SECOND HANDS: E49 SILENT (the FOURTH silent
death — no text returned); the main-agent fallback
e49_recompute v3 859/859 ALL PASS PRE-RUN (fresh x-space
Cramer path; its audit caught #24; the anchor
identifications + the margin-convention coincidence
registered). PROBE 32: run 1 ALL PASS 657/657 first-run
clean (P32-1 [112] the Q1′ θ₀ census + the D8 V=1/dim=1
contrast; P32-2 [118] the third-pin census — the
threefold in-region actives β*=2, the outside β* ∈
{−4,−8}, the degenerate pins machine-tied, the
(fam,c₀)-free confirmation; P32-3 [38] the all-≤0 absence
composite; P32-4 [389] the chains + the P4 census over
the 16 (r2) side-cells — the D4 c₀=0 quiet-flip with the
leaf firing both sides (the ratio tuple (5,9,63/8,15/4)),
the D6 chains, the D6-{B,G} not-hosted contrast, the D7
c₀-map with the c₀=0 all-quiet composite, the P4
implication quiet ⟹ non-flip with no counterexample);
the §5 counts date-superseded 416 → 657 pre-run. The
(r2) verdict: CLOSED — the T1 residue list fully
dispositioned ((r0) named exception; (r1)/(λ29);
(r2)/(λ31); (r3)/(λ30)). Ledgers: M007 addendum 22 (λ31)
+ the status row clause; the design draft with the dated
post-run note; STATE finding 80; CRITIC-PROTOCOL the E49
launch+outcome block (the twenty-eighth unit). NEXT: the
probe-27 recompute candidacy; T2/T3 assemblies or GAP B
(the (λ14) general vertex-reduction + multi-parameter
assembly).]


[Same continuation, later: the E50 probe-27 laws recompute
unit (the queued candidacy, renumbered behind E45). The E50
launch died silently (no text, NO artifacts — the fifth);
the main-agent fallback IS the second hand:
math/e50_recompute.py — fresh raw-x-space machinery (flat
builders, k=0/1/2 generators, fresh Cramer, the root M'-LP
edge generator + the 10-plane vertex enumerator; the
frozen tables read-only + hand-embedded anchors). RUN
HISTORY: two precompute crashes (unpack bugs), the
PRESERVED run-1 (288/90 + crash — ALL 90 traced to the
fallback's own cramer3-transposition and k=2-upper-wall-sign
bugs, ZERO registered-law discrepancies), one further
invocation 378/0 + the P27-5 evalx crash; the FINAL run
589/589 ALL PASS (output preserved), first-run-clean
content; the count contract EXPECTED = 589 statically
audited and matched exactly. THE CONVENTION FINDING:
S_TAB = the N22-1 M'-LP (max over box ∩ {F,G ≥ 0} of
min(A,B) — the walls-in-objective reading IMPOSSIBLE at
(0,1/4); the witness (J/2−2, −2, −t) gives exactly J/2 =
7/32; the c₀=−2 up law J at the corner; the down law
piecewise c₀t/2, c₀t, 0); RDIM = the walk-root region —
both machine-verified fresh (60/60 root checks); every
frozen probe-22 table re-derived fresh (260 margin/dim
checks + 40 Cramer leaf points + 7 anchors); the 13
probe-27 law faces re-verified (282 checks). The (λ25)
registration is now double-anchored. No design-catch
(verification unit). Ledgers: M007 the dated E50
verification note after addendum 22; STATE finding 81;
CRITIC-PROTOCOL the E50 launch+outcome block (the
twenty-ninth unit). NEXT: T2/T3 assemblies or GAP B (the
(λ14) general vertex-reduction + multi-parameter assembly);
the longer threads unchanged.]
[E51 + probe 33 + (λ32) window (2026-11-19, later): the
E51 design-table launch died silently (the SIXTH: no text,
no artifacts); the main-agent fallback e51_recompute.py
verified the probe-33 design tables 143/143 (run-1 141/143:
the 2 FAILs = the D9 blanket-feasibility design-catch,
preserved verbatim; the draft dated-corrected to the GATED
law); the probe-33 registration m007_sidefree_probe33.py
207/207 ALL PASS FIRST-RUN CLEAN (the count contract
staticically audited from the written loops: 58+47+47+40+
15 = 207); the third-path machinery caught the fallback's
x₂-trace dom imprecision (dated; margins unaffected). The
(λ32) T2/T3 assembly registered: the pinned-wall theorem,
the riding-entry t-structure classification (the D1 frozen
riding / the D2 wall-split re-tie / the D3 corner
departures / the D4 slab citations), the T3 scoping
corollary + the D9 interior-attainer specimen (the first
registered T3 θ₀ attainer, the gated feasibility, the
first-order firing both sides). Ledgers: M007 addendum 23;
STATE finding 82; CRITIC-PROTOCOL the E51 block (the
thirtieth unit); the design draft's post-run note. NEXT per
the queue: the tangency T3 specimen (the (λ11) port
construction) or GAP B (the (λ14) general vertex-reduction +
multi-parameter assembly); the longer threads unchanged.]

[E52 + probe 34 + (λ33) window (2026-11-19, later): the
E52 design-table launch died silently (the SEVENTH: no
text, no artifacts); the main-agent fallback
e52_recompute.py verified the probe-34 design tables
93/93 (run-0 a TypeError crash; run-1 88/93 — the 5 FAILs a
float-equality code bug in the fallback's own jet
comparison, NOT a design catch, preserved verbatim; run-2
clean); the probe-34 registration
m007_sidefree_probe34.py 125/125 ALL PASS FIRST-RUN CLEAN
(the count contract statically audited from the written
loops: 31+25+39+21+9 = 125; the draft-era EXPECTED 127
corrected to 125 by the main agent's own pre-run recount).
The (λ33) tangency T3 specimen registered: D10 (B =
−x₁−x₂−3+t², C = x₃+2+t) — m(t) = (1+t²)/3, the movement
t²/3 SECOND-ORDER both sides (THE SILENT T3), with the
apex lift (the C-end attainer slides at first order while
the value is unmoved) and the along-ridge tangency
condition (the tie form x₃+2+t−u is
(x₃,t)→(x₃−1,t+1)-invariant); the TWO-TRIPLE OBSTRUCTION
LEMMA (both wall-end Cramer values stationary ⟺ δ′ = γ′ =
0 — the exact-cancellation tangency unrealizable via the
wall-side coupling; the D10b witness v₁ ≡ 1/3 exact /
v₂′(0) = −10/3); the (λ11) apex-tangency port CLOSED BY
CONSTRUCTION; the T3 picture complete in scope (D9 fires
both first-order / D10 silent both second-order). Ledgers:
M007 addendum 24; STATE finding 83; CRITIC-PROTOCOL the
E52 block (the thirty-first unit); the design draft's
post-run note. NEXT per the queue: the general T2 (β, c,
φ) taxonomy draft or GAP B (the (λ14) general
vertex-reduction + multi-parameter assembly); the longer
threads unchanged.]


[E53 + probe 35 + (λ34) window (2026-11-19, later): the
riding-2-face general vertex-reduction registered: VR-1 the
LP candidate reduction (s(t) = max over Vert(M′_t) ∪
Bal(t); the K_t (p,v)-polytope active-count arithmetic;
machine-cross-checked against the independent R⁴ K_t-vertex
enumeration 25/25); THE FAT-CASE (β)-EXCLUSION THEOREM
(silence ⟹ AQ-1 the vertex identities (the tracked vertex
stays on the t-fixed facet, jet exactly t·A¹(p_i)) ⟹ AQ-2
the 3-point interpolation ⟹ AQ-3 the factoring + the box
sign law ⟹ s ≤ 0 near: fire/collapse/death, the
silent-positive (β) unrealizable in the fat case); the NEW
fat stratum machine-realized (D11 the pentagonal facet
piece with 3 non-collinear B⁰>0 vertices, s ≡ 0 quiet, the
chain walked end-to-end; D12 the DELAYED DEATH at the
between-grid threshold t* = 2/5); the frozen F3a/F3b/F3c
tables re-derived through the general machinery VERBATIM;
probe 35 123/123 (run-2; run-1's single check-slice bug
preserved verbatim); the E53 EIGHTH silent death + the
fallback second hand 92/92 (run-0's two code bugs preserved
verbatim). Ledgers: M007 addendum 25; STATE finding 84;
CRITIC-PROTOCOL the E53/probe-35 block (the thirty-second
unit); the design draft's post-run note. NEXT per the
queue: the THIN-CASE EXCLUSION (the crossing-zone jet laws,
F3a/F3b-corroborated) — then the dihedral/corner port (dim
L ≤ 1), the multi-cap wrinkle, the multi-parameter
assembly; the longer threads unchanged.]


[E54 + probe 36 + (λ35) window (2026-11-19, later): the
thin-case unit RESOLVED BY COLLAPSE — the draft
math/notes/M007-probe36-design-draft.md (commit e539d8f)
registers AQ-0 THE FIXED-FIBER-POINT FORCING (any q* in
the 2-dim piece {B⁰ > 0} ∩ relint(L̄) feasible at all
small ±t with min = t·A¹, so s(t) ≥ t·A¹(2, q*)
unconditionally; both-sides quietness divides to A¹ ≡ 0
on the piece), THE SLOPE LAW (s(t)/t → sup/inf of A¹ on
the piece, both sides; the converse via VR-1 with the
corner-crossing resolution ℓ ∩ ∂L̄ ⊆ closure(piece) — the
load-bearing convexity segment argument, twice-hand), the
per-side TRICHOTOMY (fires / quiet / dies), THE UNIFORM
RIDING-2-FACE (β)-EXCLUSION (fat or thin — the (λ34)
fat/thin dichotomy collapses; the fat-case theorem the
dated special case), and D13 the NEW
one-sided-first-order-death specimen (the table (1, 1,
0, −1/4, −1/2); s⁺ = −t exact; s⁻ = min(−5t, 1); (S⁺,
S⁻) = (−1, −5)); the reach coefficients UNIFIED with the
piece sup/inf. The E54 launch the NINTH silent death; the
fallback e54_check.py the second hand 84/84 pre-run; the
registered probe 36 73/73 first-run clean (22+15+22+10+4 =
73; one pre-run static-read code catch: the mirror
down-side classification cls(−S⁻) — not a design catch;
the tally NINETEEN). Ledgers: M007 addendum 26; STATE
finding 85; CRITIC-PROTOCOL unit 33 (the E54/probe-36
block); the design draft's post-run note. NEXT per the
queue: the DIHEDRAL/CORNER PORT (dim L ≤ 1 — now the ONLY
riding stratum without a sharp root law; assemblable from
GAP A + the P3/C3 machinery), then the multi-cap wrinkle
(iii), the k ≥ 2 interplay (iv), the multi-parameter
assembly; the longer threads unchanged.]


[(λ36) window (2026-11-19; continuations ~91–95): the
DISHEDRAL/CORNER PORT closed by generalization — THE
CONE SLOPE LAW (dim-free, the unified root law: S± =
sup/inf over Z₀ × the first-order cones of the
zero-branch bindrate; the exact all-affine forcing; the
VR-1 completion with the both-zero self-selection; the
ε-poke structural lemma deriving the carrier
one-sidedness) + THE ROW-RIDING DISCOVERY (D15: the
carrier wall a MOVING row, s = t² exact, THE (β) REAL
AT dim L = 2 via retreat-cancellation — the census
headline: the carrier-type dichotomy reopens dim-2
(β)-realizability; the records STAND, scope checked
verbatim) + the dim-1 census (the segment argument; the
dihedral P3/C3/F3c vs the clipped wedge D14/D14w with
the WEDGE-RETREAT SLOPE SHIFT −3 → −5/2; pass-1's
case-(ii) claim corrected). Artifacts: the draft
03f055c; the E55 TENTH silent death → the fallback
e55_check.py 427/427 (run-1 the count-audit arithmetic
slip, preserved); the registered probe 37 210/210
first-run clean (44+45+76+19+26 audited pre-run). The
design-catch tally NINETEEN → TWENTY (the zero-branch
strictness catch — caught at the draft-write pass
before any run, the same event as the D15 discovery).
Ledgers: M007 addendum 27; STATE finding 86;
CRITIC-PROTOCOL unit 34; the draft's post-run note.
NEXT per the queue: the ROW-RIDING CLASSIFICATION (the
carrier-type dichotomy theorem + D15's depth-2
children), then the multi-cap wrinkle (iii), the k ≥ 2
interplay (iv), the multi-parameter assembly; the longer
threads unchanged.]


[(λ37) window (2026-11-19; continuations ~94–95): the
ROW-RIDING CLASSIFICATION unit. The queue head per addendum
27 Part H: the carrier-type (β) dichotomy theorem — CLOSED
as THEOREM (twice-handed + machine): (A) the sum law
S± = sup/inf over the piece of σX¹ + k·r¹ (the (λ35) twin
with the retreat built in); (B) the piece-quiet law
s(t) = C₀t² EXACT (C₀ = −μ·r¹; the form identity σX_t =
(μt−k)r_j(t) + C₀t²) with the (β) dichotomy: C₀ > 0 real /
C₀ = 0 all-orders match / C₀ < 0 quiet-negative. THE
CONTROLLED FAMILY: D16 (fires/dies, s = t+t²), D17
(all-orders, s ≡ 0), D19 (C₀ = −1, s = −t²), D18 (mixed,
s⁺ = 2t+t²) — four new specimens on D15's exact Z₀ geometry.
THE EDGE-QUIET DISCOVERY (UNSCRIPTED): D18's down side
s⁻ = −t³/(1−2t) — THE FIRST THIRD-ORDER MARGIN LAW (quiet at
orders 1 and 2, positive, Puiseux order 3; the branch-
balance mechanism at the both-zero edge). The fifteen-family
census updated ((β)-REAL = {P3, C3, D15}; quiet-s≤0 =
{D11, D12, F3c, D17, D19}). Artifacts: the draft 4673d53;
the E56 ELEVENTH silent death → the fallback e56_check.py
283/283 (run-0 crash preserved: the box-constant code
catch); the registered probe 38 178/178 first-run clean
(the pre-run static-audit recount 49 → 44, 183 → 178; the
design-catch tally STAYS TWENTY). Ledgers: M007 addendum 28;
STATE finding 87; CRITIC-PROTOCOL unit 35; the draft's
post-run note. NEXT per the queue: D15's depth-2 children +
the edge-quiet/Puiseux general law; then the multi-cap
wrinkle (iii), the k ≥ 2 interplay (iv), the multi-parameter
assembly; the longer threads unchanged.]


[(λ38) window (2026-11-19): the queue head item — D15's
depth-2 children. Conventions re-loaded source-exact
(probe-16 wiring; validated against all four frozen
probe-16 tables by hand); the walk derived twice-hand
(pass-2 catching the pass-1 dim-convention error — design
catch 21, tally TWENTY-ONE); the SECOND HAND ALIVE
(ses_e0db697b1ffeqeNpRk16bwvyLI — the first alive launch in
twelve; every table independently confirmed; its root-dim
ambiguity resolved by the source and recorded); the draft
43db28c; the registered probe 39 (static count 78 audited
pre-run) 78/78 FIRST-RUN CLEAN. Records: M007 addendum 29
(THE DEPTH-1 CARRIER-BRANCH W-JUMP: D15's (β) fires at
depth 1 — the earliest registered (β) firing; the
(β)-REAL census {P3, C3, D15} closed complete-harmless at
depth ≤ 2, firing depths split 2/2/1 by wall multiplicity,
the general law OPEN); STATE finding 88; CRITIC-PROTOCOL
unit 36; the draft's post-run note. NEXT per the queue: the
edge-quiet/Puiseux general law; then the multi-cap wrinkle
(iii), the k ≥ 2 interplay (iv), the multi-parameter
assembly, the multi-row/mixed-carrier strata; the longer
threads unchanged.]


[(λ39) window (2026-11-19): the queue head item — the
edge-quiet/Puiseux general law. THEOREM C derived
twice-hand (pass 2 catching the D17 β-mislabel — design
catch 22, tally TWENTY-TWO; the frozen probe-38 grids the
cross-check authority); the second hand
ses_e0db17060ffePzBKw4orC33cfA completed SILENTLY with NO
TEXT (the twelfth launch failure, a new mode; no retry,
the main-agent fallback is the second hand); the draft
ee95019; the registered probe 40 (static count 67 audited
pre-run) 67/67 FIRST-RUN CLEAN. Records: M007 addendum 30
(THEOREM C: the edge-quiet closed forms both sides exact;
the Puiseux classification orders 2/3/≡0; ab′ = β the
order-3 coincidence, −αβ the coefficient; the codim-2
EDGE-MATCH s⁻ ≡ 0 with s⁺ linear — a new all-orders-match
shape outside the piece-quiet stratum; C₀ = −β the
unification); STATE finding 89; CRITIC-PROTOCOL unit 37;
the draft's post-run note. NEXT per the queue: the
multi-cap wrinkle (iii), the k ≥ 2 interplay (iv), the
multi-parameter assembly, the multi-row/mixed-carrier
strata; the edge-quiet generalizations (the x₂-coupled
case, the r¹ = +1 mirror, the D20–D23 walks); the longer
threads unchanged.]


[(λ40) window (2026-11-19): the addendum 28 (G) queue
item (iv) — the k ≥ 2 interplay. THEOREM C_k derived
twice-hand (pass 2 with the term-by-term expansion, the
direct balance/far-corner recomputations, and a recorded
pre-draft Fraction-arithmetic assist cross-check of all
hand tables); the second hand
ses_e0dadb11dffepTm6WzEfkq1NuQ completed SILENTLY with
NO TEXT (the thirteenth launch failure, the second
consecutive completed-empty; no retry, the main-agent
fallback is the second hand); the draft b953700; the
registered probe 41 (static count 92 audited pre-run)
92/92 FIRST-RUN CLEAN. Records: M007 addendum 31
(THEOREM C_k: the first-order law k-blind; the closed
forms and the Puiseux classification scale in k —
C₀ = −kβ, the order-3 coefficient −αkβ (D18 −1, K1 −2,
K5 −3 machine-frozen), the edge-match retreat (t, ta);
J1 the first k ≥ 2 piece-quiet specimen: s = 2t²);
STATE finding 90; CRITIC-PROTOCOL unit 38; the draft's
post-run note. NEXT per the queue: the multi-cap
wrinkle (iii), the multi-parameter assembly, the
multi-row/mixed-carrier strata; the r¹ = +1 mirror; the
x₂-coupled case; the longer threads unchanged.]


[(λ41) window (2026-11-19): the queued r¹ = +1 mirror
chart item. THEOREM C′_k (the mirror closed forms) derived
twice-handed and THEOREM D (THE CHART DUALITY
s[+1](t; β) = s[−1](t; −β)) discovered and proved via the
1-variable reduction; every specimen table computed two
ways (the direct mirror derivation + the frozen dual's
values); two pass-2 arithmetic fumbles self-caught by the
frozen-value consistency checks pre-registration (process
hygiene; the tally stays TWENTY-TWO); the second hand
ses_e0daa5c17ffeyDGIsGZigYthhs completed SILENTLY with NO
TEXT (the fourteenth launch failure, the third consecutive
completed-empty; no retry, the main-agent fallback is the
second hand); the draft 3ef098f; the registered probe 42
(static count 106 audited pre-run) 106/106 FIRST-RUN
CLEAN. Records: M007 addendum 32 (THEOREM D: the mirror
chart contributes NO new margin laws at the clean level;
the classification transfers under β ↦ −β; C₀ = kβ; D19
s = −t² both sides the frozen law; the clean two-chart
picture CLOSED); STATE finding 91; CRITIC-PROTOCOL unit
39; the draft's post-run note. NEXT per the queue: the
multi-cap wrinkle (iii), the multi-parameter assembly,
the multi-row/mixed-carrier strata; the x₂-coupled case
(one derivation suffices for both charts by the duality);
the longer threads unchanged.]


[(λ42) window (2026-11-19): the queued x₂-coupled general
case (the last clean-chart generalization; one derivation
covers both charts by Theorem D). THEOREM E derived
twice-handed: the d₂-forcing (the sum law forces d₂ = 0
on the edge-quiet slice — the carrier coupling is
FORBIDDEN for quiet walks, the slack coupling FREE), the
c₂-law (the effective-tilt shift a → a−2|c₂| — the
entire uncoupled classification transfers along the
a-axis; the piece-quiet c₂-robust; the edge-match shifted,
destroyed at fixed a, restored on the shifted plane), the
d₂-law (the exact firing form with the first-order
loud-positive term −2|d₂|t; not a pure effective-a
shift), and the NEGATIVE RESULT: the naive crossing-line
lemma FALSE — the counterexample inside the chart family
(true margin 4 > crossing max 3 at t = 1/4), the
both-coupled case OPEN. Four pass-1 fumbles self-caught
in-window pre-registration (process hygiene; the tally
stays TWENTY-TWO); the pass-2 Fraction-arithmetic assist
cross-checked every hand table pre-draft (the (λ40)
precedent, recorded in the draft's pass log); the second
hand ses_e0da5a9eaffe4AHP7zMHII5I24 completed SILENTLY
with NO TEXT (the fifteenth launch failure, the fourth
consecutive completed-empty; no retry, the main-agent
fallback is the second hand); the draft b020da0; the
registered probe 43 (static count 88 audited pre-run
from 24 call sites) 88/88 FIRST-RUN CLEAN. Records: M007
addendum 33 (THEOREM E; the counterexample; the duality
extension s[+1](t; β, c₂, d₂) = s[−1](t; −β, c₂, d₂));
STATE finding 92; CRITIC-PROTOCOL unit 40; the draft's
post-run note. NEXT per the queue: the multi-cap
wrinkle (iii), the multi-parameter assembly, the
multi-row/mixed-carrier strata, the both-coupled case,
the wall-multiplicity/firing-depth law; the longer
threads unchanged.]


[(λ43) window (2026-11-19): the queued (iii) both-coupled
case (OPEN from addendum 33 with the counterexample on
record). THEOREM F (the box max-min census lemma) derived
twice-handed and machine-frozen: max_B min(f,g) = the max
over the 4 corner minima and the ridge {f=g} ∩
box-boundary common values (≤6 candidates; the exact
closed form); both proofs on record (the epigraph-LP
vertex census; the exchange/ridge argument; all
degenerate configurations); the naive crossing-line
lemma FALSE but superseded — the CEx counterexample is
corner-dominance and the census is the exact repair; the
x₂-coupled general case COMPLETE. Three pass-1
endpoint-evaluation slips and two assist census-code bugs
— all self-caught by the f = g ridge cross-checks and the
frozen-value consistency checks pre-registration (process
hygiene; the tally stays TWENTY-TWO; the f = g assert
made an internal engine invariant); the second hand
ses_e0d9f4927ffexrLnnnrgiXt1gz completed SILENTLY with NO
TEXT (the sixteenth launch failure, the fifth consecutive
completed-empty; no retry, the main-agent fallback is the
second hand); the draft 0d2fe9c; the registered probe 44
(static count 70 audited pre-run from 11 call sites)
70/70 FIRST-RUN CLEAN — the census reproduces every
frozen probe-43 margin (the master-law certification)
and freezes the new both-coupled tables (BC1, BC2, H0,
H1, CEx) with the full dominance census. Records: M007
addendum 34; STATE finding 93; CRITIC-PROTOCOL unit 41;
the draft's post-run note. NEXT per the queue: the
multi-cap wrinkle (iii), the multi-parameter assembly,
the multi-row/mixed-carrier strata, the
wall-multiplicity/firing-depth law (the census is its new
exact 2-var tool); the longer threads unchanged.]


[(λ44) window (2026-11-19): the queued multi-cap
wrinkle (gap (iii)) unit — THE ABSORPTION THEOREM. The
automatic-slack lemma (both hands: perturbation; faces):
at dim L̄ = 2 every relint(L̄) point is strictly positive
against every cutting row — cap LINES cannot cover a
2-dim open piece — so AQ-0 is ROW-COUNT-FREE and the
addendum-26 uniform (β)-exclusion stands for any finite
k and any motion pattern (MC2's motion switch ABSORBED:
(0,0,0,0,0); the d = 2 contrast: the frozen probe-13 MC2
fires s = t); A¹|F ≢ 0 ⟹ two-sided quietness impossible
(MC3: s⁺ = 2t). The (λ10) mechanism localized at d = 3 to
the PARALLEL-TIE dim ≤ 1 configurations (MC5: s⁻ = t, the
(γ_bind − b₁) die, the attainer on the balance plane;
MC4's transversal touch quiet — the degenerate film
translates). Design-stage: the parallelism-based census
claim refuted (the coincident-crossing pinch) — the
census dim-based. Probe 45: run-1 3 FAILs (ONE engine
census code bug — the base cap omitted from facet_cons;
preserved verbatim; predictions uncorrected), run-2
111/111 clean (VR-1 == R⁴ 25/25; the θ₀ censuses: the
pentagon + the two segments; the ASL points; the switch
faces; the d = 2 frozen citation). The launch: the
SEVENTEENTH silent death (sixth consecutive
completed-empty); the assist 71/71 the fallback second
hand. Records: M007 addendum 35; STATE finding 94;
CRITIC-PROTOCOL unit 42; the draft's post-run note. Gap
(iii) CLOSED — leaves the queue. NEXT per the queue: the
multi-parameter assembly; the multi-row/mixed-carrier
strata; the wall-multiplicity/firing-depth law (the
census its exact 2-var tool); the dim ≤ 1 port (the MC5
mechanism witness recorded); the longer threads
unchanged.]


[(λ45) window (2026-11-19): the multi-row/mixed-carrier
unit (addendum 28 scope (i)) — THE MULTI-ENTRY REDUCTION
at the row-riding stratum. The tight-set structure lemma
(same-side rows FORCED PROPORTIONAL at dim 2; a tight box
wall = the coincident mixed carrier); THEOREM A′ (the
per-side sum law: ρ⁺ = max, ρ⁻ = min of the normalized
motions — the binding row per side; the (λ10) switch REAL
at the stratum: MD2 DIES up slope −1/2 / QUIET down t²,
the up closed form −t/2 + 3t²/2 exact); THEOREM B′ (the
per-side second-order law: C₀ˢ = μˢρˢ; single-row
recoveries D15/D17/D19 ✓); the OPPOSITE-SIDE INERTNESS
lemma (the monotone carrier max AT the bottom wall: wide
= verbatim, tied = s unchanged, crossed = the empties —
the d = 2 contrast recorded: the (λ9) cap was
load-bearing, the d = 3 interference dissolves); the
coincident MIXED carrier (the (λ9)-sliver's d = 3 lift:
the INVERTED orientation's sliver law S⁺ = σX¹ + kc — the
naive static-film reading REFUTED; MD5 s⁺ = t exact; MD6
the all-orders match s⁺ = 0). Probe 46: 94/94 FIRST-RUN
clean (0.33 s; VR-1 == R⁴ 30/30 incl. None == None; the
static count 94 audited at code-write and matched at
run); the predictions uncorrected. The pass-2 assist
44/44 after three assist-code row-encoding catches (one
producing a spurious pass, caught via the parallel code
path — the feasibility checks made discriminating);
process hygiene, the hand derivation never wrong. The
launch: the EIGHTEENTH silent death (seventh consecutive
completed-empty); no retry; the assist the fallback
second hand. Records: M007 addendum 36; STATE finding 95;
CRITIC-PROTOCOL unit 43; the draft's post-run note.
Addendum 28 scope (i) CLOSED — leaves the queue. NEXT per
the queue: the wall-multiplicity/firing-depth law (the
named OPEN target, addendum 29 (B) — NOW STATABLE, the
(λ43) census its exact 2-var tool; the walk-depth
machinery re-load); the multi-parameter assembly; the
dim ≤ 1 port; the longer threads unchanged.]


[(λ46) window (2026-11-19): the
wall-multiplicity/firing-depth unit (addendum 29 (B), the
named OPEN target from (λ38)) — THE WALL-MULTIPLICITY/
FIRING-DEPTH LAW. The entry-tracking law at depth 1
(catch 23's face machine-frozen: MD6 fires at depth 1
despite s ≡ 0); the CATCH-24 discovery: the tracking tie's
veto is NOT walk-silence — the MD3 child fires at depth 2
via the BOX-DRIFT (the non-tight box walls capping the
translating slice; the drift law formula exact at all five
grid t); the deferral clause (μ = 1 + tie → depth 2); the
universal: EVERY family fires by depth 2 (six walks + the
frozen P3/C3); the crossing lemma re-cited (μ = 2). Probe
47: 482/482 run-2 clean (0.70 s; the count contract 482
audited at code-write, matched at both runs; run-1 481/482
on one want-LITERAL typo in the P47-H harness face,
preserved -run1-FAILED, dated (p47-1), no prediction
touched); the predictions uncorrected. Pass 2 the
(λ40)-precedent assist: 289/289 after catching the MD3
walk-silence claim (catch 24), the MD4 t=1/2 TS-vacuity
cells (catch 25), the MD2 −1/44 slip (hygiene), and its own
code bugs (the B₁ registry transcription; the LP v-padding;
the det base-case closure — everything None, caught by the
None-want/pass pattern; the 5/3-vs-7/4 cell caught BY the
independent LP); the tally TWENTY-THREE → TWENTY-FIVE; the
draft §7(4) MD5 mis-attribution corrected by the dated
(p47-2) note (an assist-code bug — pass 1 had the facet
vacuity right). The launch: the NINETEENTH silent death; no
retry; the assist the fallback second hand. Records: M007
addendum 37; STATE finding 96; CRITIC-PROTOCOL unit 44; the
draft's post-run note. NEXT per the queue: the
multi-parameter assembly; the dim ≤ 1 port; the longer
threads unchanged.]


(λ47) THE MULTI-PARAMETER ASSEMBLY (GAP B piece 1) —
CYCLE CLOSED CLEAN. [2026-11-19] The queue head taken
from the (λ46) (G) queue: the projection lemma, the
jet-cone lemma, and the per-direction census over two
genuine 2-parameter d=3 specimens. Pass 1: the MP1/MP2
closed forms derived in-head, twice-derived in-window
(the bb box-floor coincidence x₃* = −1 value 1
t-independent; the crossed-cone negative tents; the
diagonal == MD3 form-by-form). Pass 2 (the assist, the
independent engine): 631/631 ALL PASS after ONE
prediction-transcription fix (the crossed-cone margins:
None → defined-negative; the engine right; hygiene,
pre-draft). The draft (bdf9976) committed+pushed BEFORE
the probe file existed. Launch #20: SILENT DEATH; no
retry; the assist the fallback second hand. Probe 48
written on the probe-47 pattern (the frozen probe-8
engine; the frozen probe-47 MD3 TABS read at runtime;
the 2-param FAM registry; the literal tables; the count
contract 623 = 2 + 550 + 31 + 40 audited at code-write),
registered (b0426ee), RUN-1: 623/623 ALL PASS (2.80 s,
exit 0, predictions uncorrected, no crash files). The
unit's content: P1 (the walk along a ray = the
projected family's walk — the multi-parameter question
reduces to (λ46) per direction), P2 (the jets
homogeneous in d — the ties are cones: hyperplane
complements first-order, algebraic cones all-orders),
P3 (the census: MP1 fires at depth 2 in EVERY direction
— the double-vacuity child, even along the s-quiet
axes; MP2 depth-1 off the tie diagonal {d₁ = d₂}, the
MD3 deferral ON it — the frozen TABS recovered
verbatim — and the REAL half-cone {t₂ ≥ t₁} the honest
m ≥ 2 scope face; the per-ray criterion note: the 2D
far-corner cell an amplitude artifact). Records: M007
addendum 38; STATE finding 97; CRITIC-PROTOCOL unit 45;
the draft's post-run note. NEXT per the queue: MP3 (the
MD2-type directional binding-switch, piece 2); the dim
≤ 1 port; the longer threads unchanged.]

(λ48) THE DIRECTIONAL BINDING-SWITCH (GAP B piece 2) —
CYCLE CLOSED CLEAN. [2026-11-19] The queue head taken
from the addendum-38 (G) queue: MP3, the MD2-type
directional binding-switch. Pass 1: the closed forms
derived in-head, twice-derived in-window (the cone split
at 2t₁ = 3t₂; the two-crossing tent analysis with the
R-slack requirements at both crossings; the binding-cap
inequality r₂ ≥ r₁ on cone1 unconditional; the 10
film-EMPTY cells; the diagonal == MD2 and the switch
ray == MD1 verified cell-by-cell against the frozen
probe-47 tables BEFORE any machine run; the queue-text
"d₁ = 2d₂" slip caught at design time — the correct ray
(3, 2), dated in the draft §0). Pass 2 (the assist, the
independent engine): 420/420 ALL PASS after ONE
assist-side want-bug fix (my A5 switch-ray face used the
(3/2, 1) amplitude where the ray was written (3, 2) —
the engine and the A3 anchor checks already right;
hygiene, pre-draft). The draft (0f577ca) committed+pushed
BEFORE the probe file existed. Launch #21: SILENT DEATH;
no retry; the assist the fallback second hand. Probe 49
written on the probe-48 pattern (the frozen probe-8
engine; the frozen probe-47 MD2/MD1 TABS read at runtime;
the 2-param FAM registry extended with the R₂
((2,0,0,0), 0, −3) row; the literal tables from the
assist-verified generator, the assembled TABS49
spot-checked by direct import — one spot-CHECK
expectation error corrected, the table right; the count
contract 381 = 1 + 275 + 33 + 40 + 32 audited at
code-write), registered (0c23355), RUN-1: 381/381 ALL
PASS (2.56 s, exit 0, predictions uncorrected, no crash
files). The unit's content: the BINDING FAN (the
parameter space splits into cones, one governing row
each — (λ47) P2's homogeneity PER CONE; the switch
rays = coincident-wall loci where the family degenerates
to a registry-verbatim 1-parameter family); the jets PWL
across the fan (the s-jet min(0, d₁ − 3d₂/2), the
bb-cap jet min(0, 2d₁ − 3d₂)); THE MD1/MD2 UNIFICATION
(two of the six frozen census walks = two rays of ONE
2-parameter family — the registry organizes into
direction fans); the census depth-1 firing in every
direction via the carrier branch bB, the mechanism
CONE-RESOLVED (R₁ second-order on cone1, R₂ first-order
on cone2, both on the ray); honest scope: the
far-amplitude artifact recurrence at (0, −1/2) (the
per-ray criterion, second registered instance), the
clean set semialgebraic not conic ((λ47) P3's statement
= region-nonemptiness only), the 10 None-dim cells with
defined margins. Records: M007 addendum 39; STATE
finding 98; CRITIC-PROTOCOL unit 46; the draft's
post-run note. NEXT per the queue: the multi-row ≥ 3 /
mixed-slope binding fans; the dim ≤ 1 port (the general
multi-row closed forms, the MC5 mechanism witness); the
sliver lifts; the longer threads unchanged (exp-023
coincidence law; Conjecture ε1 M005 §6.5; adaptive leaf
complexity M006 §7.4; Claim-A formal proof exp-016;
d ≥ 5 grids; the (λ17)/(λ18) write-ups; the (c2)(iii)
up-side-silent vertex forcing — OPEN).]

(2026-11-19, later) THE USER INTERVENTION — VERIFICATION
INTEGRITY + RESTART-DOC REPAIR + PORTFOLIO REBALANCING. [The
user's three binding directives; the (λ49) MP4 pass-1 paused
mid-window.] Cycle output: (1) the launch-death ROOT CAUSE
proven from the session DB — every silent death is
finish:length: the subagent burned its entire 32k output
budget on internal reasoning and emitted no text (~28
sessions; a trivial-prompt launch returns normally); (2) the
REPAIR validated: prevention (GLM-5.3#low + compute-first
prompts) and recovery (session continuation — proven by
landing the ACTUAL (λ48) third hand: its own engine, 403
checks, 0 failures, 9/9 claims VERIFIED, two technical
remarks recorded at M007 addendum 39); the evaluator
calibration (GOAL §24): GLM-5.3#low caught a planted
closed-form error exactly; gpt-oss-120b DISQUALIFIED (zero
tool calls, a fabricated verification table); (3) STATE.md
repaired: the Verification status section (findings 78–87,
89–97 relabeled PROVISIONAL — self-verified; 88 genuine; 98
audited; the era map incl. the pre-78 fallback units), the
header/Current phase/Next actions refreshed to the true
frontier, the 2026-11-20/21/22 date slips corrected
(git+DB evidence: sessions 21–25 all occurred 2026-11-19
00:18–01:39), the Portfolio checkpoint (GAP A/B honest
remaining cost ~6 units to the census-complete milestone;
explicit abandonment criteria; the ~25%/window sampling
cadence; exp-024 the trained-net probe UNPARKED; the
min(v_k) tent-law → exp-023 transfer hypothesis); (4)
CRITIC-PROTOCOL: the dated self-audit disclosure + unit 47.
The (λ49) MP4 pass-1 scratch preserved (temp dir
p49b_mp4_scratch.md). NEXT: the audit backlog (2–3
units/window, highest-value first), exp-024 design +
registration, the bounded parked-thread samples, MP4
resumed ALONGSIDE — not instead of — them.]
- (2026-11-19, later still) AUDIT BATCH 1: (λ44)/finding 94
  INDEPENDENTLY AUDITED (ses_e0d4ac40affe…, GLM-5.3#low,
  landed first try — the prevention protocol works): all five
  probe-45 specimen tuples verified by the auditor's own exact
  LP engine; ASL both hands + the absorption chain sound (the
  A⁰|F ≡ 0 hypothesis made explicit); the vertex-max method
  caution recorded (use the max-min LP). Records: M007
  addendum 35 dated note; STATE finding 94 second tag;
  CRITIC unit 48. NEXT: batches (λ46) + (λ47) next window;
  then (λ45), then the rest.
- (2026-11-19, later still) AUDIT BATCH 2: (λ46)/finding 96
  INDEPENDENTLY AUDITED (ses_e0d483a0affe…, GLM-5.3#low, landed
  first try): 240/240 walk-table comparisons exact (incl. every
  None cell), the drift law, the vacuity face, the firing census
  all VERIFIED by the auditor's own engine; the carrier-node
  strict-drop precision + the two None mechanisms recorded (M007
  addendum 37 dated note; STATE finding 96 second tag; CRITIC unit
  49). Batch 3 ((λ47), launched in parallel) in flight.
- (2026-11-19, latest) AUDIT BATCH 3: (λ47)/finding 97
  INDEPENDENTLY AUDITED (ses_e0d4740daffe…, GLM-5.3#low,
  landed first try — the third consecutive clean landing):
  MP1/MP2 0/200+0/200 vs frozen TABS48; the MD3 diagonal
  recovery 0/40; the P1 projection lemma mechanically confirmed
  on both sample rays (incl. off-grid s = ±1/2); P2 assessed
  sound with its covered-types scope honest; ONE dated prose
  correction recorded at M007 addendum 38 (the ba_m
  special-axis label: the punctured t₂-axis, not the open
  t₁-axis — the registered tables correct throughout; the
  same class as the MD2 −1/44 and the (λ48) switch-direction
  slips). Records: M007 addendum 38 dated note + correction;
  STATE finding 97 second tag + Verification status + header;
  CRITIC unit 50. THE HIGH-VALUE AUDIT QUEUE HEAD IS CLEARED
  ((λ48), (λ44), (λ46), (λ47) all audited). NEXT: batch 4
  = (λ45)/finding 95; then findings 78–87, 89–93, 95, 97 per
  the remaining list; exp-024 second hand + registration; MP4
  pass-2 (p50_assist).
- (2026-11-19, latest) AUDIT BATCH 4 + THE exp-024 SECOND
  HAND (both landed first try — the fourth and fifth
  consecutive clean landings):
  (λ45)/finding 95 INDEPENDENTLY AUDITED
  (ses_e0d40f910ffe…): the six s(t) tables 30/30 by TWO
  independent methods matching both frozen records; all
  closed forms exact incl. off-grid amplitudes; the B′
  recoveries; ONE precision caveat recorded at addendum 36
  (A′ same-side scoping — crossed pairs bind geometrically,
  machine-checked at t=1/8). Records: addendum 36 dated
  note; STATE finding 95 second tag + Verification status;
  CRITIC unit 51. FIVE λ-units now independently audited
  ((λ48), (λ44), (λ46), (λ47), (λ45)).
  exp-024 SECOND HAND (ses_e0d419faaffe…): verdict NOT-READY
  with a GENUINE BLOCKING CATCH — the draft's derived H-A
  (“W ≤ h1”) REFUTED by a machine-verified counterexample
  (σ(σ(x₁)+σ(x₂)−1) at [2,2,1,1]: W = 5 > 2); all
  blocking + minor items incorporated with dated §0 notes
  (H-A downgraded to empirical with falsification
  thresholds; H-D's three bounds named; denominators
  floored; tie rule + grid spec; the G-3 cross-assert);
  §2 recitations + numerics verified CLEAN. CRITIC unit 52.
  NEXT: the (17 remaining) PROVISIONAL units per the
  Verification status list; exp-024 G-1 regression +
  REGISTRATION; MP4 pass-2 (p50 assist, in progress).
- (2026-11-19, latest) THE (λ49) MP4 UNIT CLOSED — probe
  50 registered + run clean: the multi-row ≥ 3 /
  mixed-slope fan. The draft (2f8c9fa) committed with the
  twice-hand canon; the p50 assist 437/437 (run-2; run-1's
  40 failures = the assist's own A2 TS-index bug, honestly
  logged); the GENUINE second hand ses_e0d3c2579ffe…
  landed FIRST TRY (the sixth consecutive clean landing)
  — VERIFIED, all six tasks, zero mismatches; ONE remark
  (the r₃ vacuity at (1/2,−1/2)) which the main agent had
  flagged independently by hand re-derivation BEFORE
  reading the verdict — recorded as the draft's dated
  correction (the parenthetical was JOINT-only; registered
  tables correct throughout). PROBE 50 REGISTERED
  (3839933; TABS50 transcription-checked 200/200;
  count contract 373) and RAN 373/373 CLEAN run-1 (3.90
  s; output preserved). THE UNIT'S LAWS: the single-form
  root law; the binding census 3+9+9+2+1+1; THE GENERAL
  TENT LAW ba_m = min(v1,v2,v3) (LP-feasibility proved;
  the (λ48) cone-forms = the on-grid specialization; the
  off-grid undercut (2/5,17/60) = the dated (λ48)
  refinement); no far-amplitude artifact (bb_m < 1 at
  all 24; MP3's (0,−1/2) recurrence killed); bb == ch at
  all 24; the honest half-diagonal MD2 anchor (t<0 NOT
  MD2). Records: addendum 40; finding 99 (INDEPENDENTLY
  AUDITED AT BIRTH — the first pre-run clean subagent
  second hand in the probe series); CRITIC unit 53;
  Verification status. NEXT per the queue: the dim ≤ 1
  port (the general multi-row closed forms, the MC5
  mechanism witness); the sliver lifts; audit batch 5
  (findings 78–87, 89–93); exp-024 G-1 + registration;
  the longer threads unchanged.
- (2026-11-19, latest) AUDIT BATCH 5 (the PROVISIONAL backlog
  units; both landed FIRST TRY — the seventh and eighth
  consecutive clean landings): (λ29)/finding 78/probe 30
  (ses_e0d333b01ffe…): VERIFIED, all four tasks, 247
  cell-checks, zero mismatches — the three tables, the
  closed forms incl. the E47-fallback catch reconfirmed,
  the stay-hosted/peel faces, the composites; the dated
  region-window convention confirmed essential.
  (λ30)/finding 79/probe 31 (ses_e0d333afbffe…): VERIFIED,
  482/482, zero mismatches — Specimen A, the L_B census
  (the degenerate-pin fallback, the mirror law, the quiet
  dim flip), the L_F/L_G contrast, the localization; ONE
  convention note (the param-relative 4−xᵢ labels; no
  mismatch). EIGHT λ-units now independently audited
  ((λ48), (λ44), (λ46), (λ47), (λ45), (λ49), (λ29),
  (λ30)); the PROVISIONAL backlog is now findings 80–87,
  89–93 i.e. (λ31)–(λ37), (λ39)–(λ43). Records: the
  addendum 20/21 end notes; findings 78/79 second tags;
  Verification status; CRITIC units 54+55. NEXT: batch 6
  (2–3 of findings 80–87, 89–93); the exp-024 G-1
  regression + REGISTRATION (in progress — the census
  script being written); the dim ≤ 1 port.
- (2026-11-19, latest) exp-024 G-1 RAN AND CAUGHT A LATENT BUG
  (finding 100): the [2,4,2,1] shape smoke failed grid_check
  4096/4096 (got = want + 1 at every point) — the frozen
  exp-018 reps machinery omits the output bias b3 from the
  REGION piece terms (evaluation-constant-only: all 414 exp-018
  nets have b3 = 0, and every registered number is
  shift-invariant — gluing by term equality, walls, W, P,
  table, ops/bytes all unaffected; the frozen record SAFE,
  machine-verified). The correction: a dated layer in exp-024's
  census.py (fix_output_bias), the frozen files untouched;
  dated notes at the exp-018 README end and exp-024 §0.
  Re-gate: G-1 PASSES 28/28 (family regression exact at 3
  picks; both shape smokes clean, the [2,3,2,1] smoke
  re-registered at b3 = 1/2 to exercise the corrected path).
  exp-024 REGISTERED (census.py frozen: teachers T1 pwl3 =
  relu(x1+1)−relu(x1−1)+x2/2, T4 bump = 1/(1+x1²+x2²),
  seeds, the random rule, tie rule, probe grid, census
  readings, G-3 count contract 28 + 9·surv + 2);
  predictions §5 frozen; NO run yet. NEXT: the exp-024 run
  (G-2 within); audit batch 6; the dim ≤ 1 port.
- (2026-11-19, latest) AUDIT BATCH 6, UNIT 1 ((λ31)/finding
  80/probe 32, ses_e0d2a9f87ffe…): VERIFIED, all four tasks,
  ~700 recomputed checks, ZERO mismatches — the θ₀ V=0
  census, the third-pin β* census (−4/−8/−2/2, the
  machine-ties, the slopes), the all-≤0 absence composite
  (the Q2 dichotomy exact), the quiet-flip/depth-2 chains
  + the P4 census. NEW FAILURE MODE + RECOVERY: the first
  return arrived MALFORMED (a bare preamble, no report) —
  the by-sessionID continuation landed the complete verdict
  (the mechanism's first live malformed-return recovery,
  passed; the auditor honestly disclosed two transient
  bugs in its OWN rebuild, both self-fixed). NINE
  λ-units now independently audited; the PROVISIONAL
  backlog is now findings 81–87, 89–93 i.e. (λ32)–(λ37),
  (λ39)–(λ43). Records: the addendum 22 end note; finding
  80 second tag; Verification status; CRITIC unit 57.
  ALSO THIS WINDOW: exp-024 run-1 crashed on a census.py
  dead_units row-length bug (h1-coincidence; preserved
  verbatim as census-run1-CRASH.txt + run-output-run1.txt;
  the dated code fix; run-2 in flight). NEXT: the exp-024
  run-2 recording (the §5 hypothesis verdicts); batch 6
  unit 2; the dim ≤ 1 port.
- (2026-11-19, latest) AUDIT BATCH 6, UNIT 2 ((λ32)/finding
  82/probe 33, ses_e0d246becffe…): VERIFIED first try, all
  four tasks, ZERO mismatches — the pinned-wall census; the
  T2 release tables (D1 the x₂-trace-cut extents exact; D2
  the wall-split re-tie; D3 the interior departure); the D9
  T3 table (the Cramer identities, the GATED feasibility
  with the v₁ floor gate at (3−√5)/2 confirmed between
  the grid points, the slopes 1/9 and 11/9); the composites.
  P33-4 (the probe-22 citations) honestly noted out of
  audit scope. TEN λ-units now independently audited; the
  PROVISIONAL backlog now: finding 81 (the E50 recompute)
  + findings 83–87, 89–93 = (λ33)–(λ37),
  (λ39)–(λ43) (the PROVISIONAL gloss precision-fixed:
  finding 81 is the E50 unit, not a λ-unit). Records: the
  addendum 23 end note; finding 82 second tag; Verification
  status; CRITIC unit 58. IN FLIGHT: the (λ33) audit (batch
  6 unit 3, at the bound) + the exp-024 run-2.
- (2026-11-19, latest) AUDIT BATCH 6 COMPLETE — 3-FOR-3.
  UNIT 3 ((λ33)/finding 83/probe 34, ses_e0d240b92ffe…):
  VERIFIED first try, all four tasks, 77/77, ZERO
  mismatches — the θ₀ census (the attainer value sets
  exact, empty zero-sets); the (1+t²)/3 margin law with
  the APEX LIFT (the SILENT T3: second-order value,
  first-order attainer slide at velocity −1; the
  tie-form invariance machine-checked); the two-triple
  obstruction lemma (the exact jets, the det-30
  dichotomy, the D10b witness v₁ ≡ 1/3 / v₂′(0) =
  −10/3); the side-swap + the verdicts. The auditor
  honestly disclosed three transient failures in its OWN
  scratch verifier — all self-fixed, zero
  registered-value discrepancies. ELEVEN λ-units now
  independently audited (batches 1–6: only ONE recovery
  needed across the entire campaign — the (λ31)
  malformed-return). The PROVISIONAL backlog now: finding
  81 (the E50 recompute) + findings 84–87, 89–93 =
  (λ34)–(λ37), (λ39)–(λ43). Records: the addendum 24
  end note; finding 83 second tag; Verification status;
  CRITIC unit 59; STATE header/Next-actions. IN FLIGHT:
  the exp-024 run-2 (the last open item of the window).
- (2026-11-19, latest) PORTFOLIO CADENCE ITEM PREPARED: the
  exp-023 coincidence-transfer sample's PRE-REGISTRATION DESIGN
  DRAFT written (experiments/exp-023-coincidence-transfer/
  README.md). The dictionary walk-machinery→wall-inventory is
  forced precisely: rows = the FD terminal forms; v_k = the
  terminal's affine class on the live parent region; the three
  walk wall mechanisms (feasibility flip / vacuous zero-merge /
  proportional-row switch ray) map onto exp-022's F-5
  coincidence-wall inventory; six falsifiable predictions
  E23-P1..P6 pre-registered (the global ν₂=ν₁−1 and p01
  ν₂=−1 walls are ZERO-MERGES not ties; the dupe ν₂=ν₁ in
  (+,+) is the TRUE switch ray; cone-gating explains the
  (−,−) inertness; the strength/corner walls are feasibility
  flips NOT ties; the E24 on-wall spikes = the ray picture);
  completeness + soundness as the transfer verdict; registered
  loci ONLY, ≤ 10 CPU-min, fresh v_k engine, exp-022 imported
  read-only. Freeze + run next window (the ≤25% cadence item).
  The run-2 census still in flight at this line's write.
- (2026-11-19, latest) AUDIT BATCH 7, UNIT 1 ((λ34)/finding
  84/probe 35, ses_e0d1e5c00ffe…): VERIFIED first try, all
  tasks, 125 checks, ZERO registered-value mismatches — the
  dual-engine VR-1 (candidate + direct R⁴ K_t) EXACT
  agreement at all 25 (family, t) points; the five s-tables;
  the θ₀ census (F3c degenerate, THIN/FAT lists, det −1);
  the AQ chain end-to-end; the firing side; the composites.
  ONE PROMPT BUG honestly disclosed by the auditor (the
  F3b x₃=−2 corner 'infeasibility' — feasible-but-never-
  optimal; MY prompt's error, absent from the registered
  probe, zero effect on any s-value). TWELVE λ-units now
  independently audited. The PROVISIONAL backlog now:
  finding 81 (the E50 recompute) + findings 85–87, 89–93 =
  (λ35)–(λ37), (λ39)–(λ43). Records: the addendum 25
  end note; finding 84 second tag; Verification status;
  CRITIC unit 60; STATE header. IN FLIGHT: the (λ35) audit
  (batch 7 unit 2) + the exp-024 run-2.
- (2026-11-19, latest) AUDIT BATCH 7, UNIT 2 ((λ35)/finding
  85/probe 36, ses_e0d1dc613ffe…): VERIFIED first try, all
  four tasks, ZERO mismatches — the six s-tables incl. the
  NEW D13 (1, 1, 0, −1/4, −1/2); the D13 R⁴ cross-check
  5/5; the AQ-0 forcing (75 checks, zero failures; the F3c
  EMPTY piece confirmed); the slope law with the off-grid
  limit checks (F3a −3 near 0; D13 −5 near 0; the
  saturations flagged); the trichotomy; the uniform
  (β)-exclusion walked on D11; the D12 window law; the
  supersession. TWO prompt-scope notes honestly recorded
  (the D13 box-wide bound t ≥ 0-scoped; the down saturation
  at both grid points). THIRTEEN λ-units now independently
  audited. The PROVISIONAL backlog now: finding 81 (the E50
  recompute) + findings 86–87, 89–93 = (λ36)–(λ37),
  (λ39)–(λ43). Records: the addendum 26 end note; finding
  85 second tag; Verification status; CRITIC unit 61; STATE
  header. NEXT: batch 7 unit 3 ((λ36), fully hand-prepped:
  D14 (1,−3), D14w's wedge-retreat −3→−5/2 via v₁ ≥ 1/2,
  D15's retreat-cancellation rate_B = 1−v₁ with the t²
  residue, the C3 B-index reading resolved by machine) —
  launching; the exp-024 run-2 still in flight.
- (2026-11-19, latest) AUDIT BATCH 7 COMPLETE — 3-FOR-3.
  UNIT 3 ((λ36)/finding 86/probe 37, ses_e0d190970ffe…):
  the launch returned SILENT (completed, no text) and the
  BY-SESSIONID CONTINUATION landed the full verdict — the
  mechanism's SECOND live recovery, PASSED. VERIFIED, all
  four tasks, ZERO mismatches: the five NEW tables (D14,
  D14w, D15/P3/C3) with candidate ≡ R⁴ at all 25 cells;
  the full 22-cell S-matrix; the slope limits (to ±1/64;
  the quiet checks to ±1/1024); the D15 retreat-cancellation
  + the strictness demo (10 vs 0); the wedge retreat −3 →
  −5/2; the β-census {P3, C3, D15}; the (λ35) reduction;
  the ε-poke; the carrier-type dichotomy. TWO honest
  footnotes (the D12 near-zero scope; the prompt's demo
  vector sign error, auditor-substituted, the registered
  demo stands). FOURTEEN λ-units now independently audited
  (batches 1–7; two recoveries, both landed). The PROVISIONAL
  backlog now: finding 81 (the E50 recompute) + finding 87
  (λ37) + findings 89–93 = (λ39)–(λ43). Records: the
  addendum 27 end note; finding 86 second tag; Verification
  status; CRITIC unit 62; STATE header/Next-actions. IN
  FLIGHT: the exp-024 run-2 (the window's remaining open
  item).
- 2026-11-19 (window 20, continuation): AUDIT BATCH 8 COMPLETE
  3-for-3 — SEVENTEEN λ-units now independently audited.
  Unit 1 (λ37)/finding 87 (probe 38, the row-riding
  classification): the launch returned SILENT and the
  BY-SESSIONID CONTINUATION landed the full verdict — the
  mechanism's THIRD live recovery (all three campaign
  recoveries PASSED); VERIFIED, all five tasks, zero failing
  cells; two non-refuting scope notes (the strictness
  side-scope; the naive-demo vector v = (0,0,2)). Unit 2
  (λ39)/finding 89 (THEOREM C, probe 40): first try;
  VERIFIED, ~200 checks, zero registered-value failures; one
  labeling correction (the edge-match THREE-plane union; the
  prompt's D17 scribe propagated the docstring's two-plane
  incompleteness); a NEW exact auditor face (s⁺(t)/t − S⁺ =
  −βt). Unit 3 (λ40)/finding 90 (THEOREM C_k, probe 41):
  first try; VERIFIED, all 44 cells + closed forms + balances
  + classification + unification + k-scaling, zero
  mismatches (the auditor's T5 ratio-line 2× slip noted, T3
  authoritative; D15/D17 deferred to the (λ39) audit).
  Records: M007 addenda 28/30/31 end notes; findings
  87/89/90 second tags; Verification status (PROVISIONAL now
  = finding 81 + (λ41)–(λ43) only); CRITIC units 63/64/65;
  STATE header + Next-actions refreshed. Also: the STATE
  in-flight checkpoint (e14b9ae) recorded the three auditor
  sessionIDs BEFORE they landed (the recovery-lifeline
  practice, vindicated by unit 1's silent return). Still in
  flight: exp-024 run-2 (PID 11101).
---
2026-11-19 (window, later): exp-023 EXECUTED TO COMPLETION — the
frozen v2 registration (7651d2e) sampled per the Portfolio
cadence: run-1 (108/128; all 20 FAILs diagnosed as instrument
defects D1–D5, preserved verbatim), run-2 (an authoring crash,
preserved), run-3 ALL PASS 122/122 (62.5s, exact Fractions):
E23-P1..P6 CONFIRMED, completeness 50/50 (exactly one dictionary
type per registered wall), soundness 17/17 (the fresh v_k engine
PREDICTS every registered wall set exactly — the equality-locus
program machine-validated as the attack route for conjecture
(ii)); honest records incl. the U3 (1,0) negative (the global
carrier dead at ν₁>0 at U3 — a future-sweep consequence).
CRITIC unit 66. exp-024 run-2 still in flight (45+ CPU-min,
healthy; per-net census cost profiled 0.8–151s, superlinear in
W/P).
---
2026-11-19 (window, later still): the exp-023 arc extended —
(1) M007 ADDENDUM 41 (commit 9bc0a65): the transfer CONFIRMED
wired into the conjecture-(ii) program (the equality-locus
route machine-validated); (2) the addendum-41 consequence
E23-A1 REGISTERED (exp-023 README §6, pre-freeze diagnostics
disclosed) + run e23a1-run1 12/12 PASS first try — the U3
global half-line law CONFIRMED (the global line fires as the
zero-merge on-wall spike only at nu1<0, the single carrier
(0,1),(1,1,1); silent at nu1>0; the (1,0) bloom intersection
recorded). exp-024 run-2 still in flight (49+ CPU-min,
healthy).
---
2026-11-19 (window, latest): M009-equality-locus-program.md
OPENED — conjecture (ii)'s attack route stated precisely (the
five-type dictionary; the (a)-(d) equality loci; the
predict-then-verify protocol; the machine evidence S 17/17 +
completeness 50/50 + E23-A1; the honest scope + falsifiers +
the d=3 / level-2 / M007-bridge testable queue). Audit batch 9
in flight (3 background auditors, sessionIDs in STATE);
exp-024 run-2 at 53+ CPU-min (healthy).
---
2026-11-19 (window, latest): AUDIT BATCH 9 COMPLETE — 3-for-3,
ALL FIRST-TRY, zero registered-value failures: (λ41)/finding
91 (Theorem C'_k mirror forms + Theorem D duality: 113 exact
4-var LPs across both charts, VERIFIED), (λ42)/finding 92
(Theorem E coupling laws + the counterexample: 237 checks,
VERIFIED, incl. the independent NOT-a-pure-shift confirmation),
(λ43)/finding 93 (Theorem F census lemma: the 170-instance
stress test census == LP everywhere + the 14-family master-law
reproduction, VERIFIED; the auditor's engine preserved at
audits/). All three auditors disclosed their own pre-verdict
engine bugs honestly (float contamination / box-sign / census
guards — all caught by their own cross-checks). CRITIC units
67-69; dated notes at M007 addenda 32/33/34 ends; STATE
verification status + header refreshed. THE AUDIT CAMPAIGN NOW
STANDS AT TWENTY λ-units INDEPENDENTLY AUDITED. Remaining
PROVISIONAL: finding 81 (the E50 recompute) — heads batch 10.
exp-024 run-2 still in flight (56+ CPU-min, healthy).

PROBE 51 — THE dim <= 1 PORT CLOSED (2026-11-19, same day,
later): the multi-row dim <= 1 closed forms executed as probe
51 ((lambda50)/finding 101). THE CONFINED DUAL-SUP LAW s =
min(sigmaA-sup, sigmaB-sup) confirmed at all 30 cells of
MR1-MR6 (the slice-freedom mechanism; NOT a universal LP
identity — the A = x1, B = -x1 counterexample confirmed); the
multi-row die law (the tightest cap: MR1's switch s^- = 2t;
MR2's opposed pair -|t|; MR3's transversal pinch in the same
law; the moving-B factor (1+t)); the MR7 COUPLER boundary
(the negative control: the dual-sup law FAILS at t = -1/4
with the Cramer coupler-wall balance s^- = 3t(1+t)/(2+t), the
boundary cell t = -1/2 landing the balance ON the tie slice).
Process: the pre-registration spot-check caught the first
hand pass's MR7 slice-vertex error (-3/8 -> -9/28) BEFORE
freezing; the genuine second hand (ses_e0cdcf56dffei2eA24ZMoGJnQG)
landed FIRST TRY (the SEVENTH consecutive) with two dated
pre-run catches (the L-51b MR5 form-line slip; the attainer
31/28 -> 11/7); run-1 254/259 (ALL FAILs = the two
attainer-point instrument slips, ZERO prediction refutations,
preserved verbatim); run-2 259/259 ALL PASS, 1.06 s, count
contract 259 held. Addendum 42; CRITIC unit 70. NEXT: the
sliver lifts; exp-024 run-2 still in flight (74+ CPU-min);
batch 10 = finding 81 next window.

AUDIT BATCH 10 UNIT 1 — THE BACKLOG MILESTONE (2026-11-19,
same day, later): (lambda51)/finding 81 (the E50 recompute)
INDEPENDENTLY AUDITED, landed FIRST TRY (ses_e0cd13b0fffexJprIDhfmBP5WW,
GLM-5.3#low compute-first, 351 checks, ZERO mismatches, its own
epigraph engine — a different algorithm class from the audited
tent/candidate law): the S_TAB M'-LP convention reading at all
20 cells; the N22-1 closed forms + the (0,1/4) witness; the
walls-in-objective refutation now MACHINE-PRECISE (7/68 < 7/32;
the interior four-way tie box-infeasible at x2 = -21/8); RDIM
+ the hand anchors; the FULL 11-column x 20-cell node
recompute incl. the leaf dim tables; the leaf points; the
seven anchors. Four semantic disclosures accepted; zero
own-engine bugs; the 282 probe-27 law faces covered
indirectly via full-column table agreement (scope disclosed).
THE PROVISIONAL BACKLOG IS NOW EMPTY: TWENTY-TWO lambda-units
independently audited; every registered lambda-unit carries
an independent audit; future units audited at birth per the
(lambda49)/(lambda50) pattern. CRITIC unit 71; the dated note
at the M007 E50 block end; STATE refreshed. exp-024 run-2
still in flight (74+ CPU-min, healthy).

M009 QUEUE-ITEM-1 SCOPING — THE d=3 BOX EXTENSION COSTED
HONESTLY (2026-11-19, same window, after the batch-10
milestone): the feasibility spot-check (preserved:
math/m009_d3feas_spotcheck.py) found the deep machinery RUNS at
d=3 but is NOT dimension-generic — the bias precisely located:
e4.dim2d is a literal 2-D projection (pairwise intersections
over the first two coordinates), rp.feasible2d gates every
build_dadd_full joint, the ==2 FD criteria hardcode the
ambient dim — exactly exp-019's registered deferral, now
confirmed. RE-ESTIMATE: TWO units (unit A: the dated wrapper
port — exp-019's audit-closed dim3d + a d=3 feasibility + the
==3 criteria — gated by a d=2 PARITY check reproducing every
frozen d=2 readout byte-identically; unit B: the U1–U5 sweep
at d=3, BOTH sub-designs — the x3-neutral lift [3,2,3,1] (the
inventory verbatim d=2, dims +1: the parity anchor) and the
genuine-d3 family [3,3,3,1] (the new ground: do the wall law,
shadowing, and the dictionary classes survive a genuinely
3-dimensional input)). The dated scope note added to M009 §7;
STATE refreshed. exp-024 run-2 still in flight at the check.

M009 UNIT A — THE d=3 DEEP-MACHINERY PORT REGISTERED (2026-11-19,
the batch-10+1 window, later): commit 5bc957a. The fresh wrapper
math/d3deep.py (d-generic d-subset vertex enumeration; the two
2-D hooks swapped — rp.feasible2d in build_dadd_full, e4.dim2d
in deep_path_data — and the ==d FD criteria; NO frozen file
edited; the scope note's dim3d deviation recorded: fresh
generic enumeration so the d=2 parity is method-independent).
The engine math/m009_unitA_run.py with the static count
contract 1715 (P-A0 112 incl. the 88 live-path-systems d=3
cross-check vs the audit-closed d3mach.dim3d; P-A4 the 303-
instance byte-identical d=2 parity; P-A1 the 1212-check
neutral-lift census; P-A1a/P-A2/P-A3 the hand tables). THE
PRE-FREEZE HONEST RECORD: (1) the spot-check caught the first
hand's I2 anatomy error — 8/[5,1,1,1] predicted vs the truth
5/[5] — yielding the SIGN-DEFINITE BOUNDARY-SLICE LAW (the
transported forms are sign-definite on the parent cell; the
opposite-sign bits are dim-2 boundary slices) + the I2
quadrant closed form (singleton terminal = (0, -nu1[nu1<0] +
nu2[nu2<0], 1)x + 3); (2) the instrument smoke caught TWELVE
pre-freeze failures (two face-instrument errors — the
trans0/key1 padding impossibility and the all-live-paths-dim-3
error; the U4 anchor table copied from U3; the I3
zero-plane-inside-parent absent-vs-boundary sharpening); (3)
the GENUINE SECOND HAND (ses_e0cbf85baffeosVw8T5gnTp4G0,
GLM-5.3#low, one silent-return recovery) landed READY TO
REGISTER: its own independent engine reproduced every numeric
table; five notes incorporated (the frozen fdk2 values
U3=2/U4=4/I2=2/I3=4; the self-contained trans0/key1
definitions; the P-A3 redundancy disclosure; the 88-system
parity-hole guard; the contract 1715); its own U4 hand slip
(fd 15 vs 14, bits verified separately not jointly) — the
joint-feasibility hand-error pattern now confirmed THREE times
independently. Light faces 200/200. THE RUN LAUNCHED
(backgrounded, output to math/m009-unitA-results/run-output.txt,
unbuffered). exp-024 run-2 still in flight at the check.

M009 UNIT A COMPLETE — THE d = 3 DEEP-MACHINERY PORT CERTIFIED
(2026-11-19, same window): RUN-1 1715/1715 ALL PASS, 29.8 s
wall-clock (the count contract 1715 held; the 20-50 CPU-min
cost estimate ~2 orders conservative — recorded honestly).
THE PORT: the fresh wrapper reproduces the frozen d=2
machinery byte-identically on all 303 registered instances;
the fresh geometry == the audit-closed dim3d on all 112
cross-check systems incl. the 88 live-path systems (the
second hand's parity-hole guard). THE LAWS: the neutral-lift
law (1212/1212: FD set, partition, fdk2 (the frozen 2/4),
dims +1, trans0/key1 conserved under the zero-padding); the
SIGN-DEFINITE BOUNDARY-SLICE law at I2 (56/56, with the
quadrant closed form (0, -nu1[nu1<0] + nu2[nu2<0], 1)x + 3 —
the d=3 mirror of the v2 p11 law); the I3 anatomy (16/16:
partition [10,5], the zero-group mirror of U4's 10, the
absent-vs-boundary sharpening — the zero-plane's position
relative to the PARENT CELL decides). Finding 102; the
FINDING-101 pointer block backfilled for ledger continuity;
(l52) the at-birth second hand recorded in the verification
ledger (TWENTY-THREE lambda-units audited); CRITIC unit 72;
M009 completion note; STATE refreshed. UNIT B (the U1-U5
sweeps at d=3) UNBLOCKED. exp-024 run-2 still in flight.

2026-11-19 (window n+2, unit-B window): M009 UNIT B END-TO-END
COMPLETE — QUEUE ITEM 1 (THE d=3 BOX EXTENSION) DONE, BOTH
UNITS. The hand derivations written to the draft FIRST (the
summary-only risk closed); the engine math/m009_unitB_run.py
(fresh walls_on_line instrument, the registered grids; static
count contract). A DESIGN-TIME CATCH before any machine run
(the G2 nu1=-1 sweep: the (-,-)-dupe zero-merge — first pass
{0}, corrected to {-1,0}: the x3-reading third row removes the
d2 +1*x2 shift that protected the dupe). The pre-registration
smoke: 85/85 ALL PASS 221.1 s, ZERO catches. THE GENUINE SECOND
HAND ((lambda53), ses_e0ca5d654ffeabRLN9BpIuvgKy, GLM-5.3#low,
ONE silent-return recovery — the sixth recorded instance):
READY TO REGISTER, ZERO prediction discrepancies, its own
Fourier-Motzkin engine + its own wall instrument, ALL
136^2+64^2+64^2 class-partition pairs run, four extra
adversarial checks beyond the brief all PASS (the exploratory
U4 grid class count 17 at both dims); E1 the substantive
derivation catch (the d2 t*-terminal
(|nu1|[nu1<0]-|nu2|[nu2<0]+1)x2 — the draft's formula held only
in (-,-); the frozen control {-1,0} proved right by its engine);
E2-E5 metadata (the explicit 85-item enumeration; U2's rotating
row = the level-1 row; the lose-full-dimensionality wording;
the grids) — all incorporated as dated corrections BEFORE the
registration commit d947ba8. Its own record: three own bugs
incl. the UNMASKED-TRANSPORT hand error (fd 33 -> 27) — the
transport-masking pattern 4x/3 agents. RUN-1: 85/85 ALL PASS,
214.5 s, count contract 85 held, EXIT=0 (verbatim at
math/m009-unitB-results/run-output.txt). FINDING 103 recorded:
P-B1 61/61 the NEUTRAL-LIFT WALL LAW (all 17 registered lines
identical wall sets AND bracket lists; class counts U1 14 /
U3 12 / U4 17 both dims; the full partition equalities; the
shadowing); P-B2 14/14 the G2-family (THE GLOBAL nu2=nu1-1
ZERO-MERGE WALL DIES — the nu1=1 sweep {0,1} vs the registered
{-1,0,1}; THE (-,-)-DUPE ZERO-MERGE WALL IS BORN — {-1,0}; the
(+,+) live-set dupe wall survives; the anchor fd 27,
partition [1,1,2,2,7,14], fdk2 8); P-B3 10/10 the I3-family
(the zero-merge RELOCATES to the dupe — the transverse
{-1/2,0} vs the new d2 control {-3/2,0}; the off-diagonal
{0,1} vs {0,1,2}; the anchor [10,5]). NEW d2 control claims:
the U4 dupe-line {0}; the U3 transversals {-3/2,0}, {-1,0}.
CRITIC unit 73; the M009 completion note (the unit-A/unit-B
note order fixed after an anchor collision); STATE refreshed
(header, ledger TWENTY-FOUR lambda-units, finding 103, Current
phase, Next actions). exp-024 run-2 STILL IN FLIGHT (PID
11101, 158+ CPU-min, state R, no intervention criterion; on
landing the full §5 census recording). Next: exp-024 watch;
the M009 level-2 lift (item 2); the sliver lifts scoping.

2026-11-19 (window n+3, the scoping window): exp-024 run-2
checked first (161:50 CPU-min, state R, output buffered — no
intervention criterion). THE SLIVER LIFTS SCOPED — the M007
queue head's precise definition pinned
(math/notes/M007-probe52-scoping.md): the archaeology (the
k-sandwich slivers + the four d=2 sliver laws; the already-
lifted inventory — the (lambda9)-sliver d=3 lift (addendum
36), the three F3 representatives (probe 17), the D-series
((lambda16)/(lambda17)/(lambda18)), the mu-spine (GAP A),
the dim <= 1 port films (probe 51), the MP/MD assemblies)
and the residue ((lambda14) Part B's rigor gaps: (i) the
vertex-projection lemma, (ii) all-quiet => collapse, (iii)
the multi-cap wrinkle at d = 3 — NOT covered by the dim <= 1
films, (iv) the k >= 2 interplay). THE DEFINITION: probe 52
= the d = 3 MULTI-CAP SLIVER LAW at FULL 2-face film
dimension (the (lambda10) per-side binding-cap reduction on
the riding-2-face sliver with several caps) + the gap-(i)
projection corroboration at every specimen + a designed
all-quiet specimen for the gap-(ii) forcing chain; the
families MCd3-0..MCd3-Q planned in the probe-45/51 geometry.
STATE Next actions refreshed. Next: the probe-52 design
draft (the hand derivations, the spot-checks, the second
hand (lambda54), the registration, the run).

2026-11-19 (window n+3 continued — PROBE 52 COMPLETE, the
sliver-lifts unit 1): exp-024 run-2 checked first (185:24
CPU-min, state R, output buffered — no intervention
criterion; still in flight at the window's end). THE SLIVER
LIFTS: scoped (math/notes/M007-probe52-scoping.md — the
archaeology + the pinned definition: the (kappa3)/(lambda14)
Part B residue, gaps (i)-(iv)); then executed end-to-end the
same window: the six families MC0-MC5 hand-derived twice,
the pre-registration spot-check ZERO catches, the design
draft frozen, the GENUINE SECOND HAND ((lambda54),
ses_e0c77b020ffeI77KWA5DxQjXkT) FIRST TRY — all frozen
numbers confirmed, TWO text blockers caught pre-registration
(E1 the R4 HYPOGRAPH construction; E2 the attainer-boundary
law FALSE at the t=0 cells — its universal interior-attainer
LP found the film-collapse degeneration), E3-E5 incorporated;
the SMOKE CATCH (p52-0): the count contract 187 -> 186 (the
static-count audit discipline); registration b22cd2f; RUN-1
186/186 ALL PASS 4.5 s first-run clean. FINDING 104, M007
ADDENDUM 43, CRITIC 74, the (lambda54) at-birth audit entry,
the ledger at TWENTY-FIVE lambda-units, STATE refreshed
(header/Next actions/finding). NEXT: exp-024 landing watch;
the M007 formal gaps (ii)/(iv) (the all-quiet forcing + the
k >= 2 interplay — the natural probe 53); the M009 level-2
lift + the bridge language unification; the M006 §7.4
portfolio sample.

2026-11-19 (window n+3 continued — THE M007-BRIDGE LANGUAGE
UNIFICATION (M009 §7(3)) EXECUTED): the synthesis note appended
to math/notes/M009-equality-locus-program.md — the shared
two-step language (solve the degeneracy equations of the
carrier set, then certify the type), the dictionary GAINING
the d = 3 entries from finding 103 (CARRIER-DEATH /
CARRIER-BIRTH / CARRIER-RELOCATION), the unified law "WALLS
ARE PROPERTIES OF CARRIER SETS, NOT OF PARAMETER LINES" (three
independent machine confirmations), the M007 side read in the
dictionary language, and the level-2 meeting point scoped as
the second payload. No new machine claims (a synthesis; every
item cited to its registered evidence). STATE Next actions
refreshed: the M009 remainder is now THE LEVEL-2 LIFT (queue
item 2). exp-024 run-2 still in flight at the last check
(190:25 CPU-min, state R, no intervention criterion).

WINDOW (2026-11-19, the unit-C window): exp-024 checked
first on open (still in flight, 195→225 CPU-min across the
window, state R, healthy, no intervention criterion; the
ONLY standing in-flight obligation). THE M009 LEVEL-2 LIFT
(queue item 2) EXECUTED END-TO-END AS ONE UNIT: the scoping
(every registered exp-022 family freezes the level-2
reader biases at zero — the un-lifted piece identified from
the machinery semantics); the hand derivations (the
composed-form-on-parent-cell degeneracy equations; the
strength/corner/carrier-position laws); the pre-registration
spot-check v1 CAUGHT a genuine first-hand error (the L2-D
−2 wall — a non-FD joint death the hand pass missed by
tracking only FD-relevant events) + the 0-double refinement;
v2 ALL MATCH; the design draft frozen (LC-1..LC-6, the
59-face contract). THE GENUINE SECOND HAND ((λ55),
ses_e0c121082ffeVy1stJNV2Ic24u) landed after one
silent-return recovery: all tables + ranges + the count
CONFIRMED; four catches ADJUDICATED — E1/E2/E4 ACCEPTED
(the (None,0,1) triple; THE FD BIRTH AT −2 (the draft's
"FD unchanged" retracted — the COMPOUND wall); the
slice-extremum restatement of LC-1), E3 HALF-REFUTED (its
−1 wall was its own ν-slip — refuted by the first hand's
machinery + hand re-derivation; its NO-ALIASING finding
CONFIRMED — the level-2 corner wall at 4ν for ν ∈
{1/2,1,3/2}, no |ν|<1 plateau, because the parent cell
excludes the box corners that attain the level-1 maximum —
L2-F PROMOTED to a frozen family on it; contract 59 → 72
re-audited statically). The anchors pre-checked (the
machinery records dim-0 joints; both FD diffs; the L2-F
spikes; the dead-unit dims1). REGISTRATION 7dd40ae. RUN-1
FAILED 52/72, PRESERVED VERBATIM — three ENGINE bugs (the
constraint bias-sign swap, invisible at d=0; the P-C3
exact-equality on bisection midpoints; the P-C4 count
granularity — the 52≠72 assertion caught it), every
prediction-bearing face PASSED (P-C1 6/6, P-C2 16/16, P-C5
4/4; the 4 P-C4 fails all the sign bug); the dated fix
layers committed (b24f596). RUN-2: 72/72 ALL PASS, 9.8 s,
the count contract held. FINDING 105 RECORDED (the M009
§7(2) completion note: the dictionary LIFTS through the
composition, the corner closed-form regime-diverges per
LC-1′ — the carrier-set law's sharpest confirmation; the
honest locus-bounded new-type negative; the compound-wall
law; the 16-wall spike census); CRITIC unit 75; STATE
refreshed (header, Current phase, Next actions; the audit
ledger at TWENTY-SIX). THE M009 §7 QUEUE IS NOW COMPLETE
(items 1, 2, 3). Next: the M007 formal gaps (ii)/(iv) =
probe 53; the M006 §7.4 portfolio sample; exp-024 on
landing.

WINDOW (2026-11-19, the probe-53 scoping window): exp-024
checked first on open and mid-window (227–228 CPU-min,
state R, 90% CPU liveness-confirmed over a 10 s sample, no
intervention criterion; the only standing in-flight
obligation). PROBE 53 (the M007 formal gaps (ii)/(iv))
SCOPED AS A THEORY-FIRST UNIT: the full gap-(ii) re-derivation
in the registered frame — THE CENTRAL CATCH: the naive
(λ14) Part B statement ("ALL VERTICES quiet forces the
collapse") is FALSE — first a triangle counterexample was
constructed, then honestly CORRECTED (its vertex (0,3) lay
outside the box wall; the realized quadrilateral fired at
a vertex), then the PENTAGON version machine-verified: the
single row 2−x₂−x₃ ≥ 0; the vertex census max = −t < 0 (a
DEATH misprediction) while the true margin s = t(1−t)/(1+t)
> 0 fires FIRST-ORDER at the edge balance point
(2t/(1+t), 2/(1+t)) — the vertex-only census gets the SIGN
wrong; the corrected hypothesis must run over the VR-1
CANDIDATE SET (vertices ∪ balance-on-edge points). LEMMA 1
(the x₁-reduction: s = max over the shadow of
min(B_t, A_t(2,·))) DERIVED and MACHINE-CONFIRMED against
the registered laws: MC0's A-death t²−t/2, MC1's
up-product t²/2, MC3's motion-switch 1−5t, MC5's s ≡ 0 all
reproduced from the single 2-d reduction (the engine's
semantics first MISREAD — A/B are the MARGIN FORMS, not
region walls; the MC0 run corrected it — the honest
process record in the note §1). The corrected gap-(ii)
theorem chain drafted (Lemmas 1–5: the reduction, the
VR-1 reduction, the fire criterion, the quiet trichotomy
(C-forcing / B-coincidence / degenerate-film), the
adversarial 2-collinear control); the P53-1..5 machine
families designed; gap (iv) scoped as separable (§5, the
next formal unit). The scoping note committed
(math/notes/M007-probe53-scoping.md); the draft + the
genuine second hand ((λ56)) + registration = the next
window's work.

WINDOW (2026-11-19, the probe-53 scoping→draft→second-hand
window): exp-024 checked first on open (227 CPU-min, state
R) and mid-window; THE USER ASKED "is the shell stale?" —
answered with evidence: 95% CPU, 9.0 CPU-s per 10 wall-s,
monotone cputime (227→256 CPU-min), and a 5 s STACK SAMPLE
showing 52% of samples inside exact-Fraction gcd in an all()
verification comprehension — NOT stale, compute-bound
legitimate exact arithmetic (the heavy-seed blowup
hypothesis confirmed at stack level); committed as a dated
note in the exp-024 README (the cost overrun is DATA for
the §5 census). PROBE 53 (the M007 formal gaps (ii)/(iv))
EXECUTED THROUGH THE SECOND HAND IN ONE WINDOW: (1) the
scoping note (commit f842dd1): the engine semantics
re-derived (A/B are the MARGIN FORMS, not region walls —
the first hand's own initial misread caught by the MC0
engine run); Lemma 1 (the x₁-reduction) derived and
machine-confirmed against the registered MC0/MC1/MC3/MC5
laws; THE CENTRAL CATCH: the naive (λ14) Part B "ALL
VERTICES quiet" statement FALSIFIED — first a triangle
counterexample (honestly corrected: its vertex lay outside
the box wall), then the PENTAGON machine-verified: the
vertex census max = −t < 0 (a DEATH misprediction) while
the true margin s = t(1−t)/(1+t) > 0 fires first-order at
the edge balance point (2t/(1+t), 2/(1+t)) — the
vertex-only census gets the SIGN wrong; the corrected
VR-1-candidate hypothesis. (2) The design draft (952b5a9):
the full proof chain (Lemmas 1–2 proved; Lemma 3 the
two-sided first-order fire law; the all-quiet theorem with
the (Q2′) mid-proof self-catch preserved; the trichotomy;
the P53-1..5 faces) + three pre-freeze self-audit catches
recorded in §0. (3) THE GENUINE SECOND HAND ((λ56),
GLM-5.3#low, ses_e0be90463ffelrG5zrbOtpGgvY via one
silent-return recovery): PASSED Lemmas 1–2 + audits
(a)/(c)/(d) (with a SIMPLER regime-(a) proof, adopted) + the
pentagon falsifier in full + every registered closed form
reproduced exactly by its own engine — AND REFUTED Lemma
3's equality under moving rows (audit (b)): witness A the
REGISTERED MC5 family (σ₁⁺ = −1 vs true rate 0), witness B
its designed SPEC specimen (formula-quiet, (Q1)/(Q2′) hold,
s = t exactly) — REFINED to the fully proved static-rows
version; CATCH 2: the first hand's own §0 catch (3) was
itself wrong (the MC1 cap 1+t/2 at t=0 reads x₃ ≤ 1: σ₁⁺ =
0, not −1/2); CATCH 3: THE REGISTERED L52c SWITCH-POINT
ERROR (t* = (√29−5)/2 ≈ 0.1926, not 1/5; the E5 un-sampled
claim machine-refuted at t = 39/200) — both catches
FIRST-HAND machine-confirmed before acceptance (the (λ55)
two-way adjudication discipline). (4) The adjudication +
the v2 corrected statements committed as draft §10/§11
(3880663) — THE FIRST FULL SECOND-HAND REFUTATION OF A
FIRST-HAND CLAIM IN THIS RECORD, ACCEPTED ON EVIDENCE (the
verification mechanism has now refuted in BOTH directions
— demonstrably load-bearing, not ceremonial); the P53-6
SPEC family adopted with attribution; the gap-(ii)′
moving-rows sliver formula registered as the successor
target; the L52c correction addendum due at the
registration. CRITIC 76 appended; STATE refreshed (header,
the in-flight line, the probe-53 slot). NEXT WINDOW: the
probe-53 REGISTRATION (engine + frozen docstring + the v2
count contract ~90–120 + addendum 44) → the run → finding
106; exp-024 landing watch continues.

CONTINUATION (same window, the probe-53 registration + run):
the v2 statements settled in-context (the derivations
fresh), the registered engine written with ALL
predictions pre-registered in the frozen docstring (the
169-check count contract); THE SMOKE pre-freeze caught
THREE engine-side defects — (p53-0a) the missing
P53-3/P53-4→MC1/MC5 mapping; (p53-0b) the probe-52
fam() returns (A, B, BOX+rows), not bare rows — the
engine's own x₁-free assert caught the box walls in
rows4; (p53-0c) THE SEMANTIC ONE: σ term 1 is the sup
over the STRICT B₀-positive set, and the first
implementation's closure reading wrongly gave σ₁⁺ = 0
for MC5/SPEC (the strict set EMPTY → the term is −∞),
fixed via the vertex-max nonemptiness test — NONE a
prediction failure (all predictions were
double-machine-confirmed pre-registration); a sloppy
in-flight edit (the arc_eval block briefly deleted)
caught immediately by the NameError and recorded.
REGISTRATION commit 12cb9c3 (the smoke catches recorded
as the dated docstring layer). RUN-1 (the official):
169/169 ALL PASS, 0.45 s, exit 0, count contract 169
HELD, first-run clean (output preserved:
m007_probe53_run-output.txt). RECORDS: FINDING 106 =
ADDENDUM 44 in M007-wall-taxonomy.md (the full unit:
the frame correction, Lemmas 1–2, the pentagon
falsifier, Lemma 3 v2 static-rows, the moving-rows
boundary, the (λ56) adjudication, the L52c SWITCH
CORRECTION t* = (√29−5)/2 ≠ 1/5 with the E5 un-sampled
claim machine-refuted at t = 39/200, the trichotomy v2);
the (λ14) PART B DATED CORRECTION POINTER placed at the
falsified naive "ALL VERTICES quiet" sentence; STATE
refreshed (header + item 3); exp-024 checked throughout
(271 CPU-min, state R, no intervention criterion). THE
UNIT IS COMPLETE: gap (ii) closed in the static-rows
scope, the gap-(ii)′ moving-rows formula + gap (iv) the
successor formal targets; the M006 §7.4 portfolio sample
is the next queue action per the cadence.

CONTINUATION (same window, the M006 §7.4 portfolio sample — the
~25%/window cadence slot): the sample designed and executed:
(A) THE NO-CUTTING LEMMA (hand): an #terms-leaf exact adaptive
tree's every query line MEETS no term region — the two-step
proof (each term exactly one leaf; a meeting query forces two
same-label leaves) — with the corollary conv(T_i) ⊆
closure(T_i): nonconvexity alone forbids equality. (B) THE
CHARACTERIZATION (convex regions): non-cutting ⟺ the query's
int(B)-trace lies in the WALL SET; an #terms-leaf tree ⟺ a
recursive wall-line splitting tree — the obstruction is the
wall set's LINE structure (|x|+|y|: full-line walls ✓
attains #terms). (C) THE ALL-CONVEX WEDGE SPECIMEN: three proper
sectors at an apex (0/x/y terms, the 90°/135°/135° partition),
all convex, yet min tree = 4 = #terms + 1: the wall set is
three RAYS (the lines' other halves are sector INTERIORS — the
(−1,0) pseudo-wall witness) so no non-cutting nontrivial line
exists. (D) THE REALIZABILITY COLLAPSE: an opposed boundary
pair (a halfplane sector) forces two terms to coincide (∝y ∧ ∝x
⟹ ≡0) — so EVERY realizable 3-sector apex partition has min
tree exactly 4. MACHINE: the fresh script
audits/m006_s74_portfolio_sample.py (exact Fractions, the 47-
check contract): 47/47 ALL PASS — the grid census (576
primitive lines, 568 meeting int(B), ZERO non-cutting), the
three wall lines' exact cut patterns, the 4-leaf witness at 30
off-line grid points, the collapse's exact linear algebra. TWO
smoke catches pre-commit (recorded in the docstring): the C5
count arithmetic 31→30 (the triple-intersection term — the
(p52-0) class) and the C6 determinant blocks first written with
the wrong matrix pattern (ZeroDivision crash → the
nonsingularity checks). The §9.5 note appended (dated; the
claims PROVISIONAL); the (λ57) second hand LAUNCHED in the
background (ses_e0bc1f7eeffe0qClT73g5EEs3w) to audit the four
hand claims + re-run the census independently on a wider grid
(|a|,|b|,|c| ≤ 6) — the adjudication lands when it reports.
THE VERDICT: ALIVE — the full unit (the wall-set line-structure
law, the nonconvex-vs-directional taxonomy, the gap > 1
question, the non-concurrent-wall boundary) queued behind the
M007 formal units. exp-024 run-2 still healthy (271 CPU-min at
the last check). Commits this window so far: 3dfe384 (probe 53
complete) + this checkpoint.

CONTINUATION (same window, the (λ57) adjudication): the second
hand returned SILENTLY (the finish:length class) — recovered
via the by-sessionID continuation (the fourth recovery of this
class, all successful). ITS REPORT: a genuinely rich one —
Claim 3 (the wedge law), Claim 4 (the collapse), and Claim 5
(the machine incl. the census WIDENED to |a|,|b|,|c| ≤ 6:
1728 lines / 1704 meeting int(B) / ZERO non-cutting, plus a
dense 2139-point witness grid) ALL CONFIRMED with zero
discrepancies against the first hand's numbers; BUT CLAIM 1's
global form and CLAIM 2's iff REFUTED with an explicit 4-term
all-convex counterexample (a child query line y=x meeting the
open T₁ at (−1,−1) while T₁ routes left at the root — the first
hand's step (b) wrongly assumed the meeting term routes through
the query's node). FIRST-HAND HAND-VERIFICATION of the
counterexample BEFORE ACCEPTANCE (exact region-by-region,
continuity on all four wall segments, the meeting point
confirmed open): ACCEPTED — THE SECOND CONSECUTIVE SECOND-HAND
REFUTATION OF A FIRST-HAND CLAIM, both this day, both accepted
on evidence; the two-hand mechanism now 2-for-2 in both
directions. THE REFINED STATEMENTS (§9.5a, the dated
correction): the on-path no-cutting lemma (its generic-point
repair also fixing the tie-convention and on-line-point nits) +
THE ROOT-ONLY LOWER-BOUND TOOL (min > #terms whenever no line's
chord avoids all term regions — the sharpened unit device);
the characterization's ⟸ direction stands, the m = 3 ⟹
supplied provisionally, the unit reframed NODE-RELATIVE; the
wedge law's proof repaired to the root-only invocation
(conclusion unaffected); the collapse's existence gap FILLED
(the general 4-leaf construction, accepted with attribution).
CRITIC 77; STATE refreshed (header + item 4); the
specimen-level claims PROMOTED TO AUDITED; the portfolio
verdict stays ALIVE with the node-relative characterization as
the unit target. exp-024 run-2 crossed 5 CPU-hours (300:05,
state R, no intervention criterion). NEXT: Claim-A (exp-016);
then the gap-(ii)′/(iv) formal units.
2026-11-19 (window 22, continuation 2): THE CLAIM-A PORTFOLIO
SAMPLE EXECUTED — ERRATUM E-4, FINDING 107 (PROVISIONAL pending
the (λ58) second hand, in flight at commit). Opened as the
formal-proof scoping (queue: "Claim-A (exp-016)"); the block-
algebra framework derived in-window (the parent-map/bit-map
invariance semantics; the (0,0)-block {2,None}-subcube rigidity;
the corner argument sharpened to sign(c_j)-inheritance at every
parent) produced a DESIGNED REFUTATION of the E-3-corrected
escape classification BEFORE any proof attempt: the ANTI-SIGNED
STRICTLY-FORCED PAIR (both rows strictly one-signed at every
parent, c₁c₂ < 0) — parent-independent single-slot tables ⟹ the
swap-compensated ε₂=(1,1) flip with π₂=swap is T1+T2-admissible
(8 tuples) and T3-TRIVIAL for σ=id ⟹ a FULL TRANSPORT at both
levels with NON-CONSTANT f. Machinery-verified BEFORE recording:
round-1 spot-check preserved at 17/24 (three honest smoke
catches, all in my checks: the permutation-tuple encoding slip
×2 — data right, checks wrong; and my WRONG hand T3 prediction
— σ=id trivializes T3 on single-FD-pattern tables, the machinery
corrected the hand model); round-2 29/29 ALL PASS incl. the
same-sign control (c₂=+1 ⟹ ZERO hits — the escape is exactly
the anti-signed configuration) and the D1/D4 calibrations
(reproducing the registered exp-016 verdicts). Per the B16
search's OWN refutation criterion: REFUTES (flipped rows
neither form-vanishing nor duplicates). STANDS: the pure-
mechanism impossibility (trivial at (0,0)); Thm ε-B's coset law
(F₀ trivial); the P1–P6 verdicts; the 630-search's own data
(its grids never entered the |w|·span < |c| regime for BOTH
rows of a non-proportional anti-signed pair). REFRAMED formal
target: the COMPLETED escape classification theorem via the
block-algebra framework — queued as its own unit. Artifacts:
audits/exp016-E4-antisigned-pair/ (4 files); E-4 recorded in
exp-016 README §5 (dated layer) + M005/analysis.md pointers;
CRITIC 78; STATE refreshed (header + Current phase + portfolio
thread + item 4). exp-024 run-2 healthy at window checks
(302:48 CPU-min, 85–99% CPU, state R; no intervention
criterion). NEXT: adjudicate (λ58) on landing; then exp-022's
conjectures (i)/(iii) as the next sample; the
completed-classification formal unit; gap-(ii)′.

2026-11-19 (window 22, continuation 3 — the (λ58)/(λ59)
adjudication window + the third-species discovery): (λ58) LANDED
AND ADJUDICATED — ACCEPTED (finding 107 AUDITED: escape-list
incompleteness REAL; the causal story corrected — the B16 t12
ARGUMENT-ORDER BUG (ε₂/π₁ transposed at the call site; ERRATUM
E-5: the frozen search evidence INVALID AS RECORDED, the
verbatim copy byte-for-byte faithful; corrected 630-grid: 568
no-flip / 68 exempt / 47 refutations = 15 D1 + 24 anti-signed
in-grid (b1=(−3/2,1/2), rows ((1,−1);−1),((1,1);1)) + 8
C1-compound; artifacts audits/scratch-critic/exp016-B16-corrected/;
the registered P1–P6 run UNAFFECTED). Lemma E (mixed-parent
strict cut ⟹ not strictly forced at (1,1)) TRUE +
machine-corroborated (334 events, 0 violations) after my own
probe root-formula bug "refuted" the TRUE lemma twice (the saga
recorded in CRITIC 80). FINDING 108 (CC-X, the cross-cutter):
machinery-verified (2 ε₂≠0 T1+T2 hits, non-exempt rows,
terminal-constancy-only transports) → the (λ59) second hand
(transport-timeout class ×2; recovered via the FILE-DUMP
short-reply strategy — playbook entry) hand-reproduced X1–X6
exactly, ACCEPTED X7 at hand grade with two corrections (both
first-hand-verified and applied: the λ=−1 ratio text — λ=−1
fits NO w component, w₂=−swap(w₁), non-duplicate rests on the
three inconsistent ratios −2/3, −3/2, −1; the genus-menu
mixed-block dichotomy not certifiable) and ONE OPEN RISK —
"configuration T" — WHICH THE FIRST-HAND PRE-REGISTERED MACHINE
PROBES THEN RESOLVED AS REAL: FINDING 109 (S3, the
far-edge-toucher; b1=(1,1), rows ((1/3,1/6);−1), ((−1/6,−1/3);+1):
forced-with-segment mixed blocks τ-conjugate under pure parent
swap; exactly ONE ε₂≠0 hit ((0,0),(1,1),swap,swap) at both
levels; both rows non-exempt per B16's own functions;
transports ONLY at terminal-constancy; f NON-CONSTANT at every
live outw; same-sign control zero hits; CC-X control
reproduced). The anti-signed genus now has THREE pinned species
(S1 strictly-forced transports generically with non-constant
terminal; S2 cross-cutter and S3 far-edge-toucher are T2-only,
reaching transport level only through terminal-constancy — the
family conjecture sharpened). THE MACHINERY CAUGHT THE FIRST
HAND TWICE MORE (the pure-swap-vs-translation σ confusion,
THIRD strike; the T3 dim-1-joint model — the exp-015 source
line 123 pins T3 to FD terms at both levels): both prediction
failures pre-registered and preserved verbatim in the probe
outputs. E-6 dated layer in exp-016 README §5; worklog
corrections + §7.5 (the S3 results) + §10 (the adjudication +
process lessons) in math/notes/M005-claimA-v3-worklog.md; CRITIC
80 (closed: finding 108 second-hand-accepted) + 81 (finding
109); the (λ60) second hand LAUNCHED (file-dump protocol built
in). exp-024: run-2 KILLED EXTERNALLY at 366 CPU-min (harness
server restart — live at every checkpoint, no intervention
criterion; attrition + cost note dated in the README); RUN-3
RELAUNCHED DETACHED (PID 47778, nohup+disown; healthy at
commit: 95% CPU). STATE refreshed (header + Current phase +
Next-actions item 2); commit+push. NEXT: collect (λ60) on
landing; the design draft (the corrected menu
point/diagonal/far-edge-touching + Lemmas A–E full proofs + the
D1/D2 sub-case map); exp-022's conjectures (i)/(iii).

2026-11-19 (window 22, continuation 4 — the exp-022 (i)/(iii)
PORTFOLIO SAMPLE + the (λ60) relaunch): the second hand for
finding 109 ((λ60)) completed SILENTLY with an empty scratch
dir — the by-sessionID continuation relaunched with the
tasking restated (in flight at this line). THE PORTFOLIO SAMPLE
EXECUTED: the unit exp-025-wall-type-theory OPENED — scoping
note (math/notes/M005-remark3-wall-theory-scoping.md: conjecture
(i) as the four-type completeness theorem with the gate
ordering; the Step-1 sign-locus proof skeleton; conjecture (iii)
finiteness + the census plan) + the PRE-REGISTERED T3-family
census probe (r₁=(1,1), r₂=(2,−1) — genuinely new tilt
geometry): **23/23 PASS (17.5 s): NO measured wall outside the
candidate law — the four-type taxonomy {W1 box-extremal, W2
zero-form, W3 live-set, W4 terminal-coincidence} SURVIVES the
third family** (the census's primary sought outcome, positive).
Measured inventory: walls {±4, ±3} at every ν (+6ν at ν=1) —
the ν-independent ±3 pair is a NEW W1 vertex-geometry instance
(u₂-line/box-edge fixed vertices (1,2)/(−1,−2)); the ν-varying
corner candidates 2ν−4/4−2ν/−6ν shadowed (the (1,2)-pocket
persistence mechanism, hand-verified at ν=1, δ₁=−2). TWO
HONEST FIRST-HAND CORRECTIONS recorded in the README: the
P-T3-2 governing-vertex attribution (the set prediction was
right; the attribution replaceable — corrected per measured
evidence) and the wrong pre-run "boundary-absorbed" scratch
call (the flip is carried by the (1,1)-region, not the (0,1)-
region — the E24-class lesson: check ALL parent regions). Unit
NEXT: the Step-3 gated-transversality lemma; the (ν₁,ν₂)
coincidence sub-census; the formal registration + the second
hand at birth. exp-024 run-3 healthy (detached, PID 47778).
STATE header updated; commit+push.

— continuation-5 (2026-11-19, later): (λ60) LANDED AND
ADJUDICATED — the full two-hand cycle closed this window.
Finding 109 (S3, far-edge-toucher) ACCEPT-WITH-CORRECTIONS; two
claim-text corrections first-hand re-verified
(lambda60-verify.py, 45/45 PASS: the fd-level ε₂≠0 hit counts 2
(T-CROSS) / 8 (T-CORNER); the T-CORNER σ=id fd-level transport at
live outw=(0,1),(1,1) with f non-constant, max 3/2, 73 distinct —
the first hand's own configT2 output already contained it).
ERRATUM E-7 (exp-016 README §5): the E-6 family-sharpening
conjecture REFUTED twice over. FINDING 110 (S4, the SAME-PARENT
DOUBLE-TOUCHER) REGISTERED — second-hand-discovered
(λ60), first-hand-verified at birth (S4a + F1e end-to-end: the
same-parent (1,0) far-edge touches, the same-corner (2,−1)
R₁₁ corner-touches, B₁₁ τ-invariant under swap∘(1,1), the ONE
full-level ε₂≠0 hit ((0,0),(1,1),id,swap) — σ = id, the τ-trap
inverted; non-exempt; transports at both levels at all four outw;
f non-constant at live outw, max 2). The corner lemma PROVED +
machine-corroborated (140 seeded + 12 audited rows across both
hands). Standing kills verified + extended (the wedge kill + its
corner extension; the one-cut kill under the genus-pinned τ; any
λ<0 coincident-lines ⟹ duplicates). Counter-search (seed
20261119, N=300): no counterexample to 109; F2b = a third S3
instance. THE ANTI-SIGNED GENUS: FOUR species. Worklog §11 +
§6/§7.5 dated markers; CRITIC 81 closed + 82 opened; STATE
refreshed. exp-025 Step-3 addendum recorded the same window (the
±3 walls = the tilt-SPLIT parent-death walls {−4,−3,+3,+4}; the
compound events at the quadruple-line concurrence; 15/18 with
H4/H5 honestly failed — the (1,1)-region t₃=0-segment death
rides the same locus). exp-024 run-3 detached, healthy. Commit+
push (2 commits: exp-025 Step-3; the (λ60) adjudication package).

— continuation-6 (2026-11-19, later still): exp-025 Step-3b —
THE GATED-TRANSVERSALITY LAW stated and machine-corroborated
8/8 (exp025_step3b.py run 2, exact-root extraction; artifacts
copied into the experiment dir; run 1's honest 4/8 preserved
verbatim — the −3+2⁻²⁶ bisection-limit artifact). The law:
WALLS = L1 (u₁'s extrema over the u₂-arrangement faces:
{−4,−3,+3,+4}) ∪ L2 (the reader forms' STRICT extremal
crossings over the LIVE parent regions — the form-gate and
pocket-persistence SUBSUMED by the per-δ₁ geometry). DISCOVERY:
the −3 compound event has a ν-DEPENDENT THIRD component (the m₁
t₁=1-pocket BIRTH on the (1,1)-region for ν ≥ 1/2 — below −3
the region loses the (1,2) vertex and no vertex keeps
max m₁ > 0; for ν < 1/2 the (2,2) corner value stays positive).
The ν=1/2 top-edge coincidence and the +6ν wall both confirmed
as L2 loci; the shadowed candidates 2ν−4 (pocket persistence)
and 4−2ν/−6ν (form-gate) produce nothing at any ν. The W4
falsifier sought, not found — the law is COMPLETE for T3.
Fifth E24-class strike recorded (my −6ν hand error: reader
forms are per-parent; caught against the census BEFORE
registration). REMAINING in the unit: the (ν₁,ν₂) coincidence
sub-census; formal registration; second hand at birth. exp-024
run-3 healthy (detached). Commit + push.

— continuation-7 (2026-11-19, evening): exp-025 Step-3c — the
(ν₁,ν₂) coincidence sub-census: the exp-022 F-5 coincidence
law SURVIVES the T3 tilt, 15/15 sweeps (8 ν₂-sweeps + 7
ν₁-sweeps, pre-registered exact set predictions, all PASS).
The always-live terminal law ν₂=ν₁−1 verified GLOBAL in three
quadrants; the dupe wall (+,+)-only (inert in (−,−) on four
lines); the p01 ν₂=−1 law (+,−)-only; the shadowed ν₁=1 mirror
(terminal (1−ν₁)u₂ would need its (−,+) joint, which dies
exactly there) confirmed absent. RUN 1 was 0/15 — an instrument
READING error (the strict bracket-count rule vs the registered
on-wall paired-event semantics: every predicted locus lies ON
the 1/8 grid, so every wall doubles its brackets; run 1's own
data showed all brackets hugging predicted loci) — preserved
verbatim, corrected verdict rule re-run 15/15. The unit's
census deliverables are COMPLETE (23/23 census + 8/8 Step-3b +
15/15 Step-3c). NEXT: the formal registration (conjectures
(i)/(iii) verdicts + compound-event model + visibility gates) +
the second hand at birth. exp-024 run-3 healthy (detached).
Commit + push.

— continuation-8 (2026-11-19, evening close): exp-025 FORMAL
REGISTRATION written + frozen (REGISTRATION.md: R-1 the unified
wall law for T3 with the closed forms + the per-component
compound-event model + the gates subsumed; R-2 the
type-completeness census verdict — NO fifth type in three
instruments; R-3 the F-5 coincidence law tilt-invariant).
CRITIC unit 83 opened. THE SECOND HAND AT BIRTH LAUNCHED:
(λ61) (background, scratch l61/, report → lambda61-report.md)
with the OUT-OF-GRID ν spot-check remit (±1/4, ±3/4, ±5/4, ±5/2
— ν values the first hand never ran; pre-registered expected
sets from R-1) + the hand re-derivation of the closed forms +
the R-3 terminal-formula audit (per-bit masking) + the
claim-text defect search. ON LANDING: first-hand re-verification
of every catch, then adjudication per protocol. NEXT WINDOW
HEAD: collect (λ61); the Claim-A design draft against the
FOUR-species list (the (λ60) verdict unblocked the menu);
exp-024 run-3 landing watch. Commit + push.

WINDOW (2026-11-19, late cont.): (λ61) first launch DIED SILENTLY
(zero artifacts — the known failure mode; verified first-hand by
report/scratch absence); relaunched by sessionID continuation
with tasking restated → LANDED with a full report. VERDICT:
REFUTED, scoped to R-1's all-ν L2-visibility text. FIRST-HAND
RE-VERIFICATION (lambda61-verify.py, pre-registered before the
run): 16/16 — every catch CONFIRMED (the real wall at 2ν−4 on
0<ν<1/2 at ν ∈ {1/4, 1/3, 1/5} with the t-pocket-birth mechanism
(FD 10→11, m₁(2,2) strict crossing); the phantom 6ν wall absent
at 3/2 and 2; the +3 mirror on (0,1/2]) PLUS one second-hand
formula defect caught (their max-literal for the first term
refuted at the fresh discriminator ν=2/3: no wall at −8/3 —
the correct term is min). ADJUDICATED: ACCEPT-WITH-CORRECTIONS;
ERRATUM E-R1 (REGISTRATION.md dated layer) + README dated
addendum; artifacts frozen in exp-025 lambda61/ (second-hand
report + scratch + first-hand verify script/outputs, incl. the
ν=1/5 on-wall-key grid-artifact diagnostic); CRITIC 83 CLOSED
((λ61) = 33rd λ-unit; next 84); worklog §12; process lesson
(seventh recurring-error class): INTERVAL-BLIND CASE ANALYSES.
exp-024 run-3 alive (PID 47778, 35:16 CPU / 1:06:47). NEXT
WINDOW HEAD: the Claim-A design draft against the four-species
list; run-3 landing watch (ps + results/); the exp-025 follow-on
= the d ≥ 3 census. Commit + push.

WINDOW (2026-11-19, late cont. 2 — USER INTERVENTION + S5 DISCOVERY
+ MODE RESTRUCTURE): (1) S5/finding-111 candidate (the
CONJUGATE-CUTTER) DISCOVERED first-hand: the worklog §6 flagged
"crossing-outside ⟹ 3-point mixed missing slot" branch is REAL —
probe claimA_X3P.py 20/20 (CC-X calibration; X3P; same-sign +
nested-caps controls); one-cut/one-forced mixed blocks
τ-conjugate under σ = PURE swap (the one-cut/one-forced kill
binds only under σ = id); B₁₁ 3-point missing (1,0) τ-invariant;
EXACTLY ONE ε₂≠0 T1+T2 hit at both levels ((0,0),(1,1),swap,
swap); NON-EXEMPT per B16's own functions ⟹ the anti-signed
genus gains a FIFTH species. Frozen: exp-016 claimA_X3P.py +
output + the E-8 dated discovery layer (PROVISIONAL); worklog
§13; CRITIC 84 opened. (2) USER INTERVENTION recorded verbatim as
GOAL.md §26 (binding): 3–5 parallel creative frontiers; prior-
art search FIRST for every step; atomic proof pieces +
interchangeability; lean STATE.md (history must not crowd the
frontier post-compaction); exploration-weighted scheduling;
clean lines preserved. (3) RESTRUCTURE EXECUTED:
knowledge/FRONTIERS.md created (the orchestration doc: F-A
incumbent TIME-BOXED; F-B tropical, F-C hinge-polynomial, F-D
arrangement-compiled diagrams, F-E sheaf gluing — four prior-art
SCOUTS launched in background (FB..FE sessions); interchange-
ability ledger seeded; prior-art record section opened). STATE.md
rewritten LEAN (123 lines; was 7187): full verbatim history
preserved at logs/STATE-ARCHIVE-2026-11-19.md. (4) IN FLIGHT:
(λ62) S5 birth audit (first launch died silently, zero
artifacts; RELAUNCHED via sessionID continuation); the four
scouts; exp-024 run-3 (PID 47778, healthy ~36 CPU-min).
NEXT WINDOW HEAD: collect scouts → consolidate FRONTIERS.md
(prior-art tables + go/no-go + first atomic probes); collect
(λ62) → first-hand re-verify → adjudicate → register finding 111;
exp-024 landing watch. Commit + push.

WINDOW (2026-11-19, late cont. 3 — ALL FOUR SCOUTS LAND; FOUR
ATOMIC PROBES FUNDED + LAUNCHED): (1) Scout F-E landed first:
CONDITIONAL GO — applied literature is all FEATURE sheaves over
data (Hansen–Gebhart; Bodnar NSD; Grant–Wang); the standing pure
theory (Kapranov–Schechtman 1403.5800, quiver reps on the
sign-vector face poset = F-A's own poset); nearest neighbor
Seely 2511.11092 (H⁰/H¹ of LINEAR PC nets — no ReLU, no
arrangements); NO-HIT on the function sheaf over its own
arrangement + perturbation locality. FE-P1 funded (terminal-sheaf
H⁰/H¹ census + perturbation locality; pre-committed kill
criteria). (2) Scout F-B: GO scoped — correspondence fully
published (Zhang–Naitzat–Lim 2018); Lezeau 2405.20174; closest
work BLM 2403.11871 (parameter-space subdivision by tropical
decision-boundary type); uniqueness known + Lean-formalized;
Jukna circuit-complexity barrier; min-plus≡APSP walls the
semiring-speedup leg (NO-GO on (c)). Open pocket: the degenerate/
box-restricted regime where F-A + exp-017 live. F-B-1 funded
(Wall–Corner-Locus Equality Law). (3) Scout F-D: GO with honest
novelty re-scope — exact NN→TREE compilation NOT novel (RENTT
2511.09299 Nov 2025, unreadable trees conceded; Aytekin 2022;
BDD4BNN binarized-only); open core = REDUCED ORDERED DAG over
wall tests + covector-semantics canonicity (Bryant's proof
breaks — a genuinely open theorem) + sharing-aware size laws.
exp-FD-026 funded; no "first compiler" claims permitted. (4)
Scout F-C: GO — triangulated gap (tropical = closed form w/o
additivity/costs; MARS = atom class w/o exactness; KSR 1905.11428
= compression in unit counts; Lu 2101.11286 = nesting laws, plain
hinge sums NOT universal; Rueß 2607.21651 active 2026 line);
bent-polyline/subset-sum atom subtlety found; FC-P1 funded with
the mandatory Dahmen–Micchelli spanning-lemma gating check
assigned to the executor; honest expected compute LOSS
pre-registered (P-FC-3). (5) 7/7 load-bearing spot-checks PASS
first-hand. Reports frozen under knowledge/frontiers/{FE,FB,FD,
FC}/; FRONTIERS.md consolidated (statuses, 4 new ledger rows,
prior-art record); STATE.md refreshed. (6) LAUNCHED background:
probe executors F-B-1, exp-FD-026, FE-P1, FC-P1 (scratch fb1/
fd26/ fe1/ fc1/; pre-registration-first + incremental-artifact
protocols). (7) (λ62) fresh relaunch #3 (two silent deaths, zero
artifacts both times; incremental protocol added). (8) exp-024
run-3 still healthy (PID 47778). NEXT WINDOW HEAD: collect probes
→ first-hand re-verify → adjudicate → freeze + register; collect
(λ62) → adjudicate S5; exp-024 watch. Commit + push.

WINDOW (2026-11-19, late cont. 4 — SUBAGENT OUTAGE; FIRST-HAND
PIVOT; **F-B-1 COMPLETE, THE REFINED LAW CONFIRMED**): (1) Every
background launch after ~21:48 died (F-B-1/FD-026/FE-P1/FC-P1
executors + (λ62) attempts 1–4; ≤1 PROGRESS line each; earlier
scouts had all landed fine). House rule applied: probes are
first-hand work; two hands bind at REGISTRATION — so F-B-1 was
executed FIRST-HAND. (2) F-B-1 run 1 (pre-registered P1–P4)
REFUTED the naive law instructively: 42 partP-only ν=−1 jumps (my
key was finer than the spec's "pruned" — the raw-expansion
coincidence z₁|₍₀,₁₎≡z₃|₍₀,₁₎ at ν=−1), 4 shadowed tilted loci in
my W_FA (exp-022's shadowing refinement), my mirror transform
wrong ((−w,δ,ν), not (−w,−δ,ν)). Dated E-FB1-a/b/c correction
layer written BEFORE run 2. (3) Run 2 (KEY 2 / W_FA 2, ~3 min
CPU): **P1′ CONFIRMED — W_trop = W_FA exactly: 144=144 points,
falsifiers 0/0**; P2′ mechanisms (ν=1 pure glue-merges; CIII-side
reader-sign pure label-class structure where all counts constant;
frequencies parent(1,1) 147 / small-glob 124 / parent(0,1) 114 /
big-glob 88); P3′ all shadowed loci calm; P4′ mirror 136/136;
P5′ the three-way separation (raw expansion ⊋ canonical pruned
form = machinery walls; the only raw stratum is ν=−1, 45=51−6
points). (4) FROZEN as experiments/exp-026-wall-corner-locus-
equality/ (README + PREREGISTRATION + both scripts + both outputs
+ both JSONs, verbatim). Finding **112-CANDIDATE** (second hand
λ63 blocked on the outage). (5) Next: λ62 FOREGROUND attempt (one
shot, the last independent-hand path); then first-hand FD-026 →
FC-P1 → FE-P1. exp-024 run-3 still healthy. Commit + push.

WINDOW (2026-11-19, late cont. 5 — λ62 FOREGROUND ATTEMPT ALSO
DIES; FINDINGS 111/112 BLOCKED-ON-ENVIRONMENT): the foreground
(second-hand) attempt for (λ62) died identically to the four
background attempts (one PROGRESS line at 22:15, ~1 minute,
no response). The subagent path is down in BOTH modes — 5/5
deaths since ~21:48, while everything launched earlier landed.
Two-hands forbids self-audit, so S5 (finding 111) and the new
exp-026 law (finding 112) both WAIT for an independent hand.
Recovery protocol recorded in STATE: next window runs a CANARY
(trivial background task) before any full relaunch; if it lands,
(λ62) then (λ63) go out with the incremental protocol. Main-line
work continues FIRST-HAND regardless: next up exp-FD-026
(wall-DAGs) → FC-P1 (hinge expansion) → FE-P1 (sheaf census);
exp-024 run-3 still healthy. Commit + push.

WINDOW (2026-11-19, late cont. 6 — CANARY LANDS BUT HEAVY SUBAGENTS
STILL DIE; FD-026 EXECUTED FIRST-HAND AND LANDED AS exp-027):
(1) Canary test PASSED (l62-canary/CANARY.md "canary alive
2026-11-19T21:19:03Z") — the path is up for trivial tasks. (2) λ62
attempt 6 (slimmed reads) and λ63 (exp-026 second hand) both
launched with the incremental protocol — BOTH died with stub-only
artifacts (report skeleton + one PROGRESS line; λ62 spent ~55 min
reading before dying). Death signature sharpened: trivial no-read
tasks LIVE; repo-reading sessions DIE. (3) λ62 attempt 8 launched
with the ZERO-READ protocol (worklog §1/§5/§13 + the X3P docstring
pasted INLINE; importlib-only repo contact) — IN FLIGHT at window
close. 8/8 heavy deaths documented. (4) MAIN LINE: exp-FD-026
executed FIRST-HAND end-to-end: PREREGISTRATION (scout P1–P5
verbatim + boundary byte formulas pinned + the E-n1..n7 honest
calibration layer: the frozen tables show W ≤ 2, so P1/P4 predicted
FAIL on the designed universe; five engineered E-cohort nets X1–X5
pre-registered to exercise the machinery) → run_fd27.py (four
constructions A/C/C2/B + R2v-strict scan + permutation control +
path stats + struct_key cross-tab; gates G-1/2/3) → run1 (41 s, 419
nets, EXIT 0, every gate green) → E-FD026-a post-hoc layer
(geometric-relabeling adjudication). RESULTS: P1 REFUTED at census
scale (0/414; successor law bytes_DAG−bytes_REGION = 12(N+L)−2^W
−48(P−T); crossover DEMONSTRATED at W=8: ladder X5 wins by 52 B);
P2 PASS all clauses; P3 canonicity CONFIRMED non-vacuously
(A=C=C2=B byte-identical 419/419 both modes; R2v-strict NEVER
fires — Bryant does NOT break here); permuted orders: GENUINE
shape changes but (N,L) invariant under EVERY permutation (contra
ROBDD folklore — open theorem candidate); P4 split (mean path = W
on designed universe; cohort 5/5 PASS, exact pinned means
27/17, 47/17, 89/17, 722/289 all confirmed exactly); P5 PASS
(25 key groups, 0 falsifiers; 408 nets → 15 keys → 1 DAG: key
FINER than function). Every hand-pinned byte delta confirmed
exactly (+34/+80/+11/+124/+56/+92/−52). Frozen as
experiments/exp-027-reduced-wall-dags/ (README + PREREGISTRATION +
script + verbatim output + results.json + the E-FD026-a layer).
Findings 113+ CANDIDATE pending second hand (λ64, blocked).
(5) exp-024 run-3 still healthy (PID 47778). Commit + push.

ADDENDUM (same window): (6) λ62 attempt 8 (zero-read) DIED AT SPAWN
— wrote not one artifact (9/9 heavy deaths; relaunches STOPPED per
the pre-committed rule; audits blocked; STATE recovery conditions
updated). (7) E-FD026-b post-hoc analysis layer added to the frozen
exp-027 README: the (N,L) permutation-invariance is EXPLAINED — g is
piece-injective on 419/419, so no sharing is possible and the reduced
"DAG" is a full binary TREE (N = P−1, L = P; term-mode N = |S|−1,
L = T; all verified against results.json, zero violations). Honest
consequence recorded against the F-D narrative: absent
value-degeneracy the object is a Meiser-style compressed
point-location trie — the census-scale novelty claim is WEAKENED and
the frontier re-aims at the degenerate regime (= F-B's degeneracy
pocket; the ledger cross-link is updated). Sharpened open questions:
piece-injectivity theorem-or-counterexample; arrangement-
realizability of value-symmetric pattern sets (abstract
counterexample kills N = |S|−1 as a general law). Commit + push.

## Window 2026-11-19 late cont. 7 — FC-P1 EXECUTED FIRST-HAND: P-FC-1
REFUTED with certificates; exp-028 frozen

(1) Window-open checks: tree clean at 2dbe382; exp-024 run-3 still
healthy (PID 47778). Subagent relaunches stay STOPPED (9/9 deaths;
canary signature unchanged — no new launch).

(2) FC-P1 gating check executed LIVE, first-hand, BEFORE
registration (the scout's mandatory condition — unblocked now that
the harness websearch/webfetch work): MO q249691 (Richman: degree-1
hinge sums cannot escape arrangements); Koutschan 2305.16933 /
2406.02421 + Goujon–Campos–Unser 2203.05261 (max-side arity n+1
line); DM truncated powers / Holtz–Ron power ideals / De Concini–
Procesi–Vergne D(X)/DM(X) (configuration-dependent spanning).
Verdict registered: STANDING-ON-ADJACENT, NOT settled-classical —
P-FC-1 a genuine empirical question.

(3) exp-028 EXECUTED (first-hand; pre-registration-first with 4
pre-run corrections recorded): census 444 nets (408 family + 6
designed + 30 pinned-LCG randoms), K ≤ 2 hinge-product atoms over
the net pattern-line library, exact RREF solve, held-out 1/4-grid
verification, E-FC-a escalation, E-FC-b minimization. Run 157 s,
EXIT 0, transcripts verbatim. HEADLINE: **P-FC-1 REFUTED** — 25/30
randoms PROVEN non-representable (17 solve-inconsistent + 8 by
constraint generation), ALL with directly-verified separating-
measure certificates (the restriction argument turns each sampled
certificate into a global theorem); 414/414 degenerate nets + 2
randoms PROVEN representable by E-028-d CELL-WISE witness proofs
(no sampling). K=3 wall-forms refuted as rescue (66-weight
certificate). P-FC-3 confirmed NEGATIVE (0 ops wins vs REGION);
P-FC-5 PASS (414 → 5 canonical expansions); scoped storage wins
everywhere representable (family 120 < REGION 154 < NET 320 B).

(4) Process catches recorded honestly (dated layers, never silent):
the analysis layer found 132 held-out failing points inside the
census "consistent" cohort (escalation-guard gap) → E-028-c terminal
classification; E-028-c's dense 1/8 check unmasked the
GRID-VERIFICATION TRAP (rand01/04/25 exact on 1089 rational points,
false at 4225 — thin-cell slivers) → E-028-d complete cell-wise
proof method; E-028-b-c corrects the pre-registered scope note
(sampled non-membership IS conclusive globally — the note had the
duality direction backwards and underclaimed).

(5) Frozen: experiments/exp-028-hinge-expansions/ (24 artifacts).
STATE/FRONTIERS/CRITIC (unit 85 opened; λ65 queued behind
λ62/λ63/λ64) updated. Findings F-28.1..F-28.8 CANDIDATE pending
second hand. Frontier consequence: F-C closes as a UNIVERSAL
representation claim and re-aims at the degeneracy-pocket
characterization + the spanning-family question (full-library K=3;
DM dual-pair crossing-point forms) on the 30-net LCG standing
benchmark. Commit + push.

ADDENDUM (same window, post-exp-028): FE-P1 PRE-REGISTERED and the
prereg COMMITTED BEFORE ANY RUN (knowledge/frontiers/FE/
PREREGISTRATION-FE-P1.md — cryptographic pre-registration
timestamp; improvement over the exp-027/028 freeze-time-only
pattern).  Convention risk resolved by fetching Hansen–Ghrist
arXiv:1808.01513v2 live: the scout's function-restriction object is
an H–G cellular COSHEAF (Def 6); the prereg pins the DUAL sheaf
S_Θ (Def 4 + §2.2.2 coboundary recipe, quoted verbatim) as the
primary cohomology object with Γ(T_Θ) (the gluing space) reported
alongside and the convention fork recorded.  Hand-pins: Γ(T_Θ) ⊇
ℚ·f universally; = 1 predicted on all 414.  Family δ-perturbation
with registered-wall-distance ε certificates (fallback ε=1/12
with machine-verified invariance classification, honestly
recorded).  Execution next window. Commit + push.

=== CYCLE 2026-11-19 (post-exp-028, window 3): FE-P1 EXECUTED AND
FROZEN AS exp-029-terminal-sheaf-census — direction (b) CLOSED
(cohomology vacuous, the pre-committed falsifier fires); direction
(c) survives REFINED (off-wall locality perfect; single-hyperplane
confinement REFUTED at the tilted wall with a clean mechanism);
two more recurring-error classes caught by the gates/process. ===

(1) Execution honesty record: three runs, all preserved. Run 1
halted at G-FE-1 — sign-only line canonicalization gave the same
geometric facet two 1-cell ids ((0,−1) vs (0,−2) for z₁=2x₂); fix
prim_line (primitive-form line keys); the halt was the gate doing
its job. Run 2 completed the census but its crossing-confinement
half was invalid: BBOX sign typo ((−e_k, −2) instead of (−e_k, +2)
— the "box" was the single point (2,2)); symptom: calibration
PRINTED dim2d(box)=0 (a point!) and it was missed at smoke time →
ninth recurring-error class: CALIBRATIONS THAT PRINT WITHOUT
ASSERTING; 289/296 spurious "NOT confined" findings (the 7 passes
vacuous). Containment proven by usage-grep (calibration print +
joint_cons + dims1 confinement only); census/cohomology halves of
run 2 unaffected and re-verified identically by run 3. Run 3 (the
frozen run): BBOX fixed, calibration asserts, confinement adjacency
strengthened to the union reading (old-or-new region × old-or-new
line; the run-2 old-only count preserved as
confinement_bad_strict, 102 strict-only region-entry/exit flags,
not adjudicated, nothing hidden).

(2) Census adjudication (P-FE-1): G-FE-1/2/3 PASS 414/414.
Γ(T_Θ)=1 on 414/414 (the prereg's "414 × 1" hand-pin CONFIRMED).
H¹(X;S_Θ)=0 on 414/414 INCLUDING all 101 wall members and the
anti-signed carriers D4/D5 → the pre-committed falsifier fires:
cohomology is vacuous in this class; the predicted H¹-dichotomy
theorem is dead at this scope; the softness result recorded
(F-29.1). H⁰(S_Θ)=0 on 413, =1 on D5 (constant net) only. Controls:
Γ(T_Aff) ∈ {5,6} (naive "3" derivation retracted at smoke, note
preserved); H¹(S_Aff)=3 on 411, 2 on 3; H⁰(S_Aff)=0.

(3) Perturbation adjudication (P-FE-2): off-wall (i)=∅ on
352/352 certified ε-runs (registered wall set complete for the
compared data; falsifier does NOT fire). From-wall: 56/56 change.
Ops factor 2.1 uniform (measurable, modest → the full §5d kill
conjunction does NOT fire; F-E stays open, narrowed). Crossing:
class change 296/296 (frozen cell_of exact); u₁-line confinement
279/296 → REFUTED on 17 clean crossings, ALL tilted-wall
(δ=2ν+2|w|) crossings. Mechanism machine-verified 37/37 + hand-pin
(w=1,ν=1,δ:3→5): the tilted wall is the L_A-EXITS-BOX corner
event (L_A: x₂=x₁+δ passes through (−2,2) at δ=4); the u₁-line is
outside the box at both positions there; the changed entries are
exactly the L_A-adjacent wedge paths (1,1),(·,·,1). Post-hoc
census-wide ARRANGEMENT-CONFINEMENT: 6147/6147 changed entries on
all 296 clean crossings touch some δ-coupled moving kink line —
F-29.6 CANDIDATE, failure-informed post-hoc, preregistered
confirmation required before registration. Findings F-29.1..F-29.7
CANDIDATE pending λ66 (queued behind λ62–λ65,
BLOCKED-ON-ENVIRONMENT per the standing rule).

(4) Frontier consequence: F-E direction (b) (the
sheaf-cohomology interpretability layer) CLOSES at this scope as a
registrable negative — the categorical language formalized F-A's
piece-gluing data without adding content, exactly the scout's
honest closure note. F-E remains open narrowed to the locality/
wall-type thread: arrangement-confinement confirmation; wall-type
classification (each registered wall = which line's box-event) —
a direct feed into F-B's walls ⟺ pruned-type-jumps law (the
tilted wall being an L_A event, not a u₁ event, is the first entry
of that classification); softness scope probe (H¹ outside the
2-hidden-unit family).

(5) Frozen: experiments/exp-029-terminal-sheaf-census/ (run
script with PIN-1..PIN-8 + dated bug-fix layers, run3 output +
results, run1 halt, run2 bug evidence, smoke, seven debug scripts
with their output artifacts, README from real output).
STATE/FRONTIERS (F-E section + interchangeability ledger: the
H¹-dichotomy row marked DEAD, arrangement-confinement row added)/
CRITIC (λ66 born with a falsifiability-check remit for F-29.6;
ninth recurring-error class) updated. exp-024 run-3 STILL RUNNING
(PID 47778, checked this window; run-1 crash preserved). Commit +
push.

=== CYCLE 2026-11-19 (window 3, continued): FE-P2 PRE-REGISTERED,
EXECUTED AND FROZEN AS exp-030-wall-carrier-outofsample — ALL
pre-registered predictions hold OUT-OF-SAMPLE; arrangement-
confinement (F-29.6) upgraded to preregistered-confirmed F-30.4;
the wall-carrier classification lands as the tested geometric
foundation for F-B's wall law. ===

(0) Pre-freeze hygiene on exp-029 (same window): the committed
"wall set complete" claim was RESCOPED by a dated README addendum
— the 352 certified runs only certify ε-intervals; the sharpest
untested candidate δ = −2ν−2|w| was probed (no structure() jump;
masked-form argument: post-ReLU u₁ = 0 on s₁=0 parents kills the
L_A crease outside parent (1,1) permanently) — probe + output
frozen in the exp-029 dir; full-line completeness assigned to
FE-P2.

(1) FE-P2 prereg committed e523c31 BEFORE any run (out-of-sample
universe: w ∈ {3, 1/2, −1/2, −3}, ν ∈ {1/3, 3, 4, −1/3}; hand-pins
HP-1..HP-4; carrier definitions PIN-ed; kill criteria
pre-committed; probe-before-registration 16/16).

(2) Execution: run 1 had an INVERTED-CONDITION print bug (44
spurious "wall miss" findings; per-record data computed correctly
throughout — print-only; documented in the README). Run 2 (frozen):
31 s, exact Fractions. ADJUDICATION: P-FE2-1a 60/60 certified
off-wall invariant + 44/44 predicted walls fire (wall formula
complete and real out-of-sample); P-FE2-1b U-walls 680/680
u₁-adjacent (0 failures), A-walls 48/48 L_A-adjacent with
specificity (0 u₁-adjacent, 0 at parents ≠ (1,1)); P-FE2-2
arrangement-confinement 728/728. NO findings — every
pre-registered prediction holds. Strict-only flags 140
(region-entry/exit; recorded, not adjudicated). Hand-pin: w=3,
ν=3, δ=12 A-wall — L_A x₂ = x₁ + δ/3 through corner (−2,2)
exactly; wedge dead at δ=25/2.

(3) Consequence: the F-E locality thread now has a tested law —
walls = moving-line box events (u₁-edge / L_A-corner), the
carrier determines the change locus, changes confined to the
moved arrangement — in-sample (exp-029: 6147/6147 post-hoc) AND
out-of-sample (exp-030: 728/728 preregistered). The next F-B step
is the type-side correspondence (a wall's pruned-type jump = its
carrier's box-event), now with a tested geometric foundation.
Findings F-30.1..F-30.4 CANDIDATE pending λ67 (queue λ62–λ66
ahead, all environment-blocked). λ67 remit written with an
explicit circularity check on the carrier operationalization.

(4) Frozen: experiments/exp-030-wall-carrier-outofsample/ (script
+ run output + results + README with the bug record and the F-B
bridge note). STATE/FRONTIERS (F-E section + ledger row
upgraded)/CRITIC (λ67) updated. exp-024 run-3 STILL RUNNING (PID
47778). Commit + push.

=== CYCLE 2026-11-19 (window 4): F-26.6 CANDIDATE LANDED — the
component–carrier correspondence, descriptively confirmed on all
144 landed exp-026 jump points; the wall law now stands at census
grade in BOTH halves (geometric: exp-030 out-of-sample; type-side:
this analysis), and the general-statement proof skeleton is
written. ===

(1) No new net computation: a deterministic re-tabulation of the
landed fb1b-results.json (first-hand; the analysis note's numbers
are all re-derivable from that file). Cross-tab of wall stratum ×
jumped KEY-2 components over the 144 jump points:

- edge+ 24/24 EXACTLY {parent(0,0).cells, parent(0,1).cells,
  small_glob} — the dying parents, zero deviations;
- edge− 24/24 EXACTLY {parent(1,0).cells, parent(1,1).cells,
  small_glob} — the born parents, zero deviations;
- tilted unshadowed 8/8 EXACTLY {parent(1,1).cells, small_glob}
  — the wedge death; NO (0,·)/(1,0) components anywhere;
- reader-sign: survP/survQ at the reader parents always;
  parent(1,1).cells ⟺ wedge-sliver present (|δ| ≤ 2|w|; 48/51,
  the 3 exceptions are edge−-superposed birth events — the sliver
  law holds 48/48 on non-edge points);
- pure kink-cancel: big_glob 41/41 always; small_glob ⟺ u₁ live
  (δ > −2|w|): the 8 without are exactly the u₁-dead points 8/8;
- shadowed loci calm (F-26.3 stands).

(2) Sharpenings: two machine-verified sub-laws (sliver; u₁-live)
with hand-derivations; one RECORDED unexplained residue: at the 2
kink-cancel+tilted superposed points the big_glob mech is absent
— carrier superposition does not simply union (recorded as such,
not smoothed over).

(3) Record: ANALYSIS-FB2-carrier-correspondence.md (dated layer in
the frozen exp-026 dir — new file, nothing frozen edited);
CRITIC UNIT 86 opened with a λ63 REMIT ADDENDUM (independent
re-tabulation + a coarseness adversarial check: could "exact" rows
be artifacts of the mech vocabulary?); STATE/FRONTIERS ledger
updated. F-26.6 CANDIDATE rides with finding 112 on λ63 ACCEPT.

(4) Next: F-B-2 prereg (out-of-sample type-side confirmation on
fresh combos — machinery probe BEFORE the prereg); the
general-statement proof attempt with the two-halves skeleton:
(a) walls ⟺ carrier box-events (family-scoped census + hand
derivation), (b) component jumps ⟺ its carrier's box-combinatoric
jumps. exp-024 run-3 STILL RUNNING (99.4% CPU, 2h49m — healthy).
Commit + push.

=== CYCLE 2026-11-19 (window 4 cont.): FB-P2 EXECUTED AND LANDED
AS exp-031 — the Union Law of wall-jump components confirmed
OUT-OF-SAMPLE (fresh w), 144/144 preregistered predictions exact.
The F-B wall law is now confirmed out-of-sample in BOTH halves
(geometric: exp-030; type-side: exp-031). ===

(1) Pre-prereg UNION CALIBRATION (the probe that changed the
law): fb1b's recorded 'mech' is first-jumping-direction-only
(`if not mech:` in run_fb1b's loop — found by reading the source
before designing F-B-2).  A per-direction union recomputation at
all 144 in-grid wall points showed the "δ-wall dominance" rule
and the kink∧tilted "residue" were first-direction artifacts:
under union semantics superposition is a clean component-set
union with exactly two conditionals (reader sliver |δ| ≤ 2W;
kink u₁-live δ > −2W), fitting 144/144 in-grid with a closed
10-name vocabulary.  Recorded honestly as a PRECISION CORRECTION
+ UNION CALIBRATION addendum in the exp-026 ANALYSIS layer
(dated; nothing frozen edited; first-direction tabulations stand,
interpretation narrowed).

(2) FB-P2 preregistered (knowledge/frontiers/FB/
PREREGISTRATION-FB-P2.md, commit 50e5a4f) BEFORE any fresh-w
run: 144 registered points (w ∈ {3, 1/2, −1/2, −3}; fresh ν ∈
{1/3, 3, 4, −1/3} for δ-wall strata; in-grid ν ∈ {0, 1} at fresh
w for the ν-wall strata), exact-set predictions per point, kill
criteria K1–K4 pre-committed, calibration artifacts frozen with
the experiment.

(3) EXECUTION (first-hand; frozen exp-026 machinery imported
unmodified; calibrations ASSERTED incl. in-grid union
reproduction): 144/144 exact, K1=K2=K3=K4=0, 49.8 s CPU-only
exact arithmetic.  Spot-verified semantic structure: ν-walls jump
only in n±; δ-walls in the w/d axes; the kink∧tilted superposition
is now exactly PREDICTED ({big, p(1,1).cells, small}); the sliver
conditional is load-bearing (present at fresh sliver + boundary,
absent at non-sliver).  One pre-run executor crash (junk assert
line) fixed before any point; one prereg prose-count slip (kink
pure 12 not 16; calm 52 not 48) found at adjudication and recorded
in the README — the registered point LIST and per-point
adjudication unaffected.

(4) Record: exp-031 frozen (script, verbatim output,
results-e031.json with per-direction diffs, calibration layer,
README adjudication); CRITIC UNIT 87 opened, λ68 REMIT written
(queue λ62–λ68, all environment-blocked); STATE/FRONTIERS
updated; F-31.1-CANDIDATE (F-26.6 rides with λ63 as tasked).

(5) Next: the general-statement proof attempt (both halves now
have out-of-sample census-grade evidence); A-wall carrier
generality probe; beyond-2-hidden-units scope probes; F-C/F-D
follow-ups per queue; exp-024 run-3 watch continues.  Commit +
push.

=== CYCLE 2026-11-19 (window 5): THE WALL LAW IS DERIVED — exp-032
hand-derives a closed form for the entire canonical pruned tropical
type of the nu-family (552/552 census audit), and exp-033 (FB-P3,
preregistered) confirms it out-of-sample 400/400. ===

(1) THE DERIVATION (math-first, before any audit run): reading the
machinery semantics (masked_forms_direct, subset_cells, glue_count,
pruned_hull, certified_box; canonical/diff_parts) gave every
component as region algebra: presence [d<2W]/[d>-2W]; the L_A cut
[nu>0 & -2W<d<2W+2nu] (with the certified-box containment lemma:
M2 >= |delta/w| via the collected level-1 kink lines); the cells
tables; the surviving-class tables (3-case in nu per parent,
derived from monomial domination on the parent regions); and the
glue counts as explicit merge formulas (the only equal-key
boundary-sharing pairs in the family: the x2-terms across the
u1-line; the (1,0)/(1,1) term coincidences at nu=0 (Q) and nu=1
(P); f_B = 2 identically).  Big-box forms:
P_B(big) = 4 - [nu=1], Q_B(big) = 4 - [nu>=0] - [nu=0].

(2) THE COROLLARIES: C1 the wall locus = the indicator flip locus
(the F-B-1 equality law + shadowed-calm, now derived); C2 the
exp-031 Union Law term-by-term (the sliver and u1-live
conditionals are literally indicator factors); C3 the carrier
semantics (walls = carrier box-events is L1/L2; jumps =
carrier-attached components is L3/L4/L5).  The forward function
is constant (y = ReLU(x2)) — the entire structure lives in the
REPRESENTATION.

(3) THE AUDITS: census 552/552 exact (pre-prereg probe; all
previously-adjudicated points: 408 census + 144 exp-031; one
formula bug — the big-box Q_B nu<0 merge term — found and fixed
against the machinery, recorded).  FB-P3 preregistered (4686f7b:
400 fresh pinned-LCG triples, wall-anchored delta sets +
nu-anchored sets, kill criteria pre-committed) and EXECUTED:
400/400 exact (19.4 s).  F-33.1-CANDIDATE pending lambda69
(UNIT 88; queue lambda62-lambda69, all environment-blocked).

(4) Record: exp-032 (closed-form script with derivations in the
docstrings, audit output, README) + exp-033 (executor, verbatim
output, results, README) + PROOF-ATTEMPT-wall-law.md (the
mathematical write-up: Theorem, L1-L5, C1-C3, status, scope)
+ PREREGISTRATION-FB-P3.md all committed and pushed; STATE and
FRONTIERS updated.  exp-024 run-3 STILL RUNNING at window close.

(5) Next: the F-B frontier's in-family work is COMPLETE at
first-hand grade (scout -> equality law -> carrier classification
-> Union Law -> closed form), pending the audit queue.  Open
threads: beyond-nu-family generality (A-wall carrier on generic
nets; other architectures) — explicitly not claimed; F-C/F-D
follow-ups; exp-024 landing.  Commit + push.

## Window 6 (2026-11-19/20) — FB-P4: the generic Wall-Carrier Law (exp-034)

- CRASH DIAGNOSED (the window's first item): the tropical_box
  masked-form assert on the b1 probe = ERROR-LEDGER CLASS 10 —
  fb1b's id(net)-keyed deep_path_data memo aliases when type_key
  is called OUTSIDE key_at on short-lived nets (object-id reuse).
  The machinery's own cross-validation assert caught it exactly as
  designed. Contamination audit first-hand: ALL frozen results
  safe (fb1b census, exp-031 calibration, exp-032/033 audits go
  through key_at which clears per call; exp-029/030 use the raw
  uncached deep_path_data). Recorded in CRITIC-PROTOCOL; guardrail
  applied in all subsequent scripts.
- PROBE (pre-prereg, first-hand): 3 cohort nets x b1 sweep — jump
  loci at nice rational values; predictor (E1 presence + E2 z-line
  geometry, all linear in b1) verified: 11/11 jumps EXPLAINED with
  exact flip-confirmed walls (−2, 2, 32/11, −14/11, 30/11, −37/21,
  −10/7, 18/7); 13+ predicted events calm (shadowing is generic).
  Completeness argued: moving-u1-line vertex conditions are
  b1-independent; form coincidences structural (b1-independent
  rows) in this direction.
- FB-P4 PREREGISTERED (33b351f, BEFORE the run) with K1 (no
  unexplained walls; interval-resolution check) and K2 (mech
  attachment) kill criteria; E1/E2/E3 event taxonomy frozen in
  the prereg.
- EXECUTOR: run_exp034.py (frozen machinery + class-10 guardrail);
  smoke test on the 3 probe nets caught TWO executor bugs before
  launch (a regressed canon_at returning raw keys; a sign error in
  the vertical-line events) + fixed the glob-name normalization.
- RUN (exp-034, 493 s): 30 nets, 154 jumps, 155 walls, 282/436
  events calm. REGISTERED VERDICT: REFUTED/SCOPED — 1 K1 fail
  (net k=8, interval (47/16, 3)), 0 K2 fails.
- ADJUDICATION LAYER (dated, machine-verified): the single firing
  is an ENDPOINT AT-WALL-KEY criterion artifact: at b1 = 3 (a
  birth-type vertical-entering event) the at-wall key equals the
  LEFT side by structure; the registered check demanded the right
  side. Interior segments hold; corrected fine scan (step 1/2048;
  the first attempt was a no-op loop-bounds bug — caught, recorded,
  corrected) finds exactly the predicted walls. Corrected criterion
  (endpoint at-wall key may equal either side; interior segments
  strict) re-adjudicates 154/154 from freshly recomputed keys.
  NO POST-HOC RESCUE CLAIMED: the registered verdict stands;
  λ70 (UNIT 89) must adversarially examine the adjudication.
- F-34.1-CANDIDATE registered in FRONTIERS.md; CRITIC UNIT 89
  (λ70 remit) opened; STATE.md updated. Commit + push at this
  checkpoint. exp-024 run-3 STILL RUNNING at window close (~3h+,
  healthy; §5 census recording on landing).

## Window 7 (2026-11-20) — FB-P5: the second direction (w11; exp-035)

- PROBE (pre-prereg, first-hand): w11 sweep on nets 1-3 — 20/20
  jumps explained at exact predicted values; DISCOVERED the NEW
  E4 event class: at w11 = 0 the certified box M(w) ~ b10/|w|
  blows up: the dead-side parents are certified-present for all
  w != 0 but ABSENT at 0, and the AT-0 CANONICAL KEY DIFFERS FROM
  BOTH SIDES (a WALL-ONLY key — machine-verified; canon(-eps) ==
  canon(+eps)). E2'par/E2cross/E2'' calm in the probe. Mech
  attachment map machine-checked on all 20 probe jumps.
- FB-P5 PREREGISTERED (7ef427d, BEFORE the run): taxonomy E1/E2/
  E2'/E3/E4, two wall types (side + wall-only), K1/K2 with the
  exp-034-corrected endpoint convention and the wall-only
  confirmation step; grid required to contain E4 values (0 on the
  1/16 grid).
- EXECUTOR smoke test caught one indexing bug (row_dep) before
  launch; registered run: 30 nets, 995 s, 202 jumps.
- REGISTERED VERDICT: REFUTED/SCOPED — K1 = 0 FAILS (the taxonomy
  is COMPLETE: every wall at a predicted event, including all 60
  wall-only instances), K2 = 14 fails.
- ADJUDICATION LAYER (dated, machine-verified): all 14 K2
  firings are ONE under-specification — E4 (the single mechanism:
  the certified-box blow-up) attaches ALL certified-box semantics:
  dead-side presence + big_glob + SURV (omitted in the registered
  map). Corrected map re-adjudicates 202/202; anti-rescue boundary
  machine-verified 30/30 (E4 attaches NOTHING small-box; at-0
  mechs certified-box-only; at-0 surviving sets SUBSET of at-±eps
  sets 7/7). Also recorded: the descriptive calm tally was inflated
  by a loop-placement bug (true: 580/752 calm; K1/K2 unaffected).
- F-35.1-CANDIDATE registered in FRONTIERS.md; CRITIC UNIT 90
  (λ71 remit) opened — including the instruction that the
  wall-only datum bears on λ70's exp-034 adjudication (at-wall
  keys are wall-TYPE-dependent; the exp-034 "equals a side"
  convention is not universal). STATE.md updated. Commit + push.
  exp-024 run-3 STILL RUNNING at window close (~3h50+, healthy).

- WINDOW-7 ADDENDUM — outw[0] PROBE (pre-prereg, first-hand, recorded
  for next window's FB-P6): the third direction (output weight; ALL
  geometry fixed — pure algebra). Coarse scan (step 1/6, nets 1-3):
  the ONLY wall is outw[0] = 0 — the LIVENESS/P-Q-MEMBERSHIP FLIP,
  and it is a TRIPLE POINT (three distinct keys: Jm-side ≠ dead ≠
  Jp-side, sides also differ from each other: BOTH side-type AND
  wall-only). Mechs: 0-vs-−eps = all four parents' survQ + globs;
  0-vs-+eps = all four survP + globs. Fine scan (1/16): net k=2 has
  ADDITIONAL walls at ±11/4 — hand-verified as E3 term-coincidences
  at parent (1,0), where the masked rows (−1,0) and (11/6,0) are
  PARALLEL: the balance condition δ₀·outw[0]·(−1) + δ₁·outw[1]·
  (11/6) = 0 gives outw[0] = −11/4 exactly. FB-P6 taxonomy (next
  window): E0' liveness (triple point at 0) ∪ E3 parallel-masked-
  row term coincidences (linear; per-parent parallelism check) ∪
  E5 surv difference-line events (rows/biases linear in outw[0];
  vertex events linear). No E5 walls observed in the probe range.

## Window 8 (2026-11-20) — FB-P6: the third direction (outw[0]; exp-036)

- PROBE CONTINUATION (pre-prereg, first-hand): machine diagnosis of
  the k=2 −11/4 wall REFUTED window 7's hand story — the mech
  BETWEEN flanks is [] (canon(−11/4−ε) == canon(−11/4+ε)): −11/4
  is WALL-ONLY, not a side-type term-coincidence wall; the
  window-7 "parallel masked rows" hand verification produced only
  +11/4 candidates and does not explain the structure. True
  mechanism found: at o = −11/4 the weighted difference
  Q/f{0,1}−∅@(1,0) DEGENERATES (row → (0,0), constant −79/12); the
  certified box has a POLE around the value (M(±ε) ≈ 9.3e7 vs
  M(−11/4) = 176/3 — the E4 mechanism with INVERTED pole
  orientation vs the w₁₁ direction) and the at-wall key flips
  big_glob only (1,6,6,6 at-wall vs (1,7,7,7) sides); survQ
  correctly unchanged (hand-verified: Q{0,1} dominated for all
  o<0). The first E3 enumerator was BUGGY (term(o=0,combo c1) vs
  term(o=1,combo c2) conflation + a broken component check);
  recorded, rewritten with per-combo linear coefficients.
- CRITICAL PROTOCOL DISCOVERY: WALL-ONLY points OFF the grid are
  SCAN-INVISIBLE (equal flanking keys) — window 7's 1/16 fine
  scan missed k=1's 11/12 and k=3's −14/15, −1/12 exactly this
  way. FB-P6's grid must be AUGMENTED with all predicted event
  values; irrational quadratic roots are provably scan-invisible
  (registered argument).
- FULL ENUMERATOR built and verified on k=1..3: taxonomy ED0
  (liveness triple point at 0) / ED1 (single-component
  difference-row zeros = M2-pole values for P/Q; f calm) / ED2
  (full degenerations: line vanishes + certified-box pole) / ED3
  (parallelism: fixed-vs-moving linear, moving-vs-moving
  quadratic-rational) / ED4 (cross-parent cell-term coincidences).
  16/16 probe jumps explained on the augmented grid. Derived the
  b₁-WEIGHTED CROSS-PARENT IDENTITY: at a full-degeneration value
  the degenerate constant equals the (0,0)-cell term of the same
  class/bits (bias-difference = b₁[i]·(row combo) = 0), making
  the small_glob flip sign(b₂)-dependent — verified by hand at
  k=1/11/12 and −121/24 (both globs) vs k=2/−11/4 (big only).
- HONEST BUG RECORD (probe-grade, recorded before the run): the
  probe's ED3/ED4 arithmetic had two bugs (flat-tuple unpack in
  the fixed-vs-moving det; missing u-factor in ED4 row-1
  weights) — both produced only spurious predicted-CALM values;
  the probe's 16/16 wall verification ran through the correct
  ED1/ED2 and is unaffected. The executor recomputed both
  classes correctly; derived STRUCTURAL SUBSUMPTION: ED3/ED4 add
  NO values beyond ED1/ED2 in this architecture (fixed-row
  parallelism = component zeros; cross-parent coincidences forced
  by the b₁ identity at exactly those values).
- FB-P6 PREREGISTERED (79bf92d, BEFORE the run): the ED taxonomy,
  mandatory augmented grid, conditional machine-checked K2
  attachments (small_glob iff at-o* coincidence; surv iff
  per-parent diff), scan-invisibility argument, K1 endpoint
  convention.
- EXECUTOR smoke test on k=1..3: 16/16 resolved, 0 unattached —
  and it EXPOSED the probe's ED3/ED4 garbage values (5 true
  events/net vs the probe's 11-14): the small true event set
  makes the smoke's clean pass STRONGER evidence of completeness.
- REGISTERED RUN: 30 nets, 279 s, 118 jumps.
- REGISTERED VERDICT: **ALL PASS — 0 K1 + 0 K2 FIRINGS (the
  first fully-clean direction)**: 118/118 jumps resolved and
  attached; 60 side-type instances ALL at o=0 (the liveness
  TRIPLE POINT — left ≠ dead ≠ right); 29 non-zero WALL-ONLY
  degeneration walls; 95/154 predicted events calm; the
  conditional attachment map held everywhere (cells attached at
  0 on the nets where z₀ cuts a small-box parent; per-only mechs
  on 6 intervals = the at-wall constant-dominance case; both
  small_glob patterns per the sign(b₂) identity).
- F-36.1-CANDIDATE registered in FRONTIERS.md; CRITIC UNIT 91
  (λ72 remit) opened — incl. adversarial examination of the
  conditional attachment map, the subsumption claim, the
  scan-invisibility argument, and the probe-bug record.
  STATE.md updated. Commit + push at this checkpoint.
  exp-024 run-3 STILL RUNNING at window close (~4h33+, healthy;
  §5 census recording on landing).

- WINDOW-8 SECOND HALF — FC-P2: the T-28.6(a) spanning question
  (full-library K=3). PROBE (pre-prereg, first-hand): rand02
  forward INCONSISTENT @443 pts; 55-weight certificate extracted
  and DIRECTLY VERIFIED (1565/1565 atoms annihilated, ∫f = 1);
  rand03 "RESCUED" on the 1/4 grid — REFUTED at 1/8 (52/4225
  fails, a sliver at y = 31/8 — the F-28.5 trap at K=3) and
  INCONSISTENT @440 on the ladder; rand15 INCONSISTENT @345. The
  grid LADDER registered-mandatory.
- FC-P2 PREREGISTERED (47be9aa, BEFORE the run): 25-net primary
  + 3-straggler secondary; primary prediction (calibrated 3/3):
  all INCONSISTENT with verified certificates; registered
  implication: a K≤3 certificate also resolves the stragglers'
  K≤2 statuses.
- REGISTERED RUN (exp-037, 3970 s): PRIMARY 25/25 INCONSISTENT,
  certificates 47–119 weights, ALL directly verified, 0
  unresolved, 0 failures. Secondary: rand04 INCONSISTENT (126
  weights); rand01/25 LADDER-CLEAN candidates passing the ENTIRE
  1/16 grid (16641 pts) but FAILING the new complete cell-wise
  COEFFICIENT check (17/34 and 27/35 bad cells).
- DEVIATION DISCOVERED AT ADJUDICATION (recorded verbatim): the
  registered executor omitted the prereg's "FAIL → continue the
  ladder" step. DATED REPAIR LAYER (continuation_exp037.py):
  cell-wise-generated falsifiers added — rand01 INCONSISTENT
  @1004 (136 weights, verified); rand25 INCONSISTENT @690 (130
  weights, verified). Both resolve the primary direction; no
  rescue. Gates: K1 PASS 28/28 resolved, K2 PASS 28/28
  certificates verified.
- FINDINGS (F-37.1-CANDIDATE + F-37.2 methodology): (i) T-28.6(a)
  answered NEGATIVE — full-library K=3 does not span; the depth
  landscape is bimodal (K≤2 degeneracy pocket vs >K3; no net
  needs exactly 3); the exp-028 K≤2 census closes at 28/30 (only
  rand13/28 representable); (ii) the cell-wise coefficient
  method (exact polynomial restriction per arrangement cell +
  3-vertex affine reconstruction of f) is the ONLY complete
  verifier — sanity-PASSED on rand13's known-good expansion;
  (iii) the grid trap DEEPENS: 13 bad-cell instances had NO
  rational falsifier among their natural witnesses (nonzero
  degree-3 differences vanishing on all vertices/midpoints/
  centroids). K≥4 and DM dual-pair forms (T-28.6(b)) remain
  OPEN. F-37.1-CANDIDATE registered in FRONTIERS.md; CRITIC
  UNIT 92 (λ73 remit) opened; STATE.md updated. Commit + push
  at this checkpoint. exp-024 run-3 STILL RUNNING at window
  close (~6h45+, healthy; §5 census recording on landing).

- WINDOW-8 THIRD CYCLE — FC-P3 (T-28.6(b), the dual-pair forms)
  + exp-024 LANDING. (a) Obstruction geometry DIAGNOSED
  (first-hand): ALL 28 exp-037-certified nets' wall arrangements
  have >= 1 TRIPLE POINT (18/28 no parallel classes; census
  {(0,3):6,(0,2):7,(0,1):8,(1,3):3,(1,2):3,(1,1):1}) — the
  K<=2 hinge-basis refutations live at CONCURRENCIES, matching
  the classical power-ideal configuration-dependence story
  (general position would span, by the restriction argument).
  (b) DM dual-pair crossing-point forms probed (pre-prereg):
  lines through in-box wall-pair crossings, normals n_i+n_j and
  also n_i-n_j; 3/3 nets (rand02/03/15) x 2 rungs = 6/6
  INCONSISTENT with DIRECTLY-VERIFIED certificates (40/54/52/58/
  83/138 weights). Structural datum: rand15's certificate mass
  is NOT concentrated at its triple point (~6e-5 of |mu| within
  1/4; median support distance ~1.9) — the witness spreads
  globally. (c) FC-P3 PREREGISTERED (b357419, BEFORE the run):
  28-net census, both rungs, exp-037 adjudication stack +
  obstruction-localization record; K>=3-over-union recorded as
  the honest compute boundary (~1.2e5 atoms). (d) exp-038
  REGISTERED RUN LAUNCHED (smoke rand15 matched the probe
  exactly). (e) exp-024 RUN-3 LANDED (7.6h, 435-check contract
  PASS, FAILS 0, attrition 0): H-A FALSIFIED on all 3
  architectures (falsifiers 6/4/6 at W>=6/6/8; 20/36 ops wins);
  H-B FALSIFIED (win-fraction 0.278 < 0.50; random 0/9 as
  predicted); H-C CONFIRMED (0.25 < 0.390625; duplicate-mask
  0.306 MISSED its 0.50 bar; random dead-units 5/9 killed the
  "~0% random" gloss); H-D CONFIRMED (0 violations). Cosmetic +1
  in census.py's final print recorded (contract check PASSED
  435=435; the print double-counts; census.py frozen). exp-024
  README dated results layer written; FRONTIERS F-A row updated;
  CRITIC UNIT 93 (lambda75 remit) opened. Commit + push at this
  checkpoint. exp-038 census IN FLIGHT at window close.

- WINDOW-8 FOURTH ITEM — F-D: piece-injectivity CLOSED BY
  IN-CLASS COUNTEREXAMPLE (E-FD-027-c, dated post-hoc layer,
  script pre-registered in docstring before its run). Hand
  derivation first: within a parent a [2,2,2,1] net is a 2-hinge
  sum (within-parent injectivity holds); cross-parent term
  equality is FORCED when an outer unit reads exactly one inner
  unit (w_j = (alpha, 0)): same affine function in every parent
  where that inner is active — a CODIM-1 stratum. Constructed
  N* (W1=I, W2 rows (1,0),(1,-1), b2=(0,-1), outw=(1,1)):
  machine-verified 9 realizable patterns -> 4 distinct terms
  (0 shared x3, x shared x4; direct 3-witness per-pattern term
  verification, 0 mismatches); robust on a 6-point b2_2 family
  (6/6 non-injective). The 419/419 census observation EXPLAINED:
  the frozen LCG generator forces every W2/outw entry nonzero —
  the stratum is excluded BY CONSTRUCTION (the observation was a
  property of the generator, not a law of the architecture).
  DAG consequence (frozen exp-027 builder): R1 subtree sharing
  FIRES in piece mode — N = 6 != |S|-1 = 8, L = 4 (canon True,
  r2v 0): the E-FD026-b corollary is NOT a law; GENUINE IN-CLASS
  DAG CONTENT EXISTS; value-symmetric pattern sets ARE
  arrangement-realizable constructively (F-D open question (i)
  answered). CRITIC UNIT 94 (lambda76 remit) opened. Commit +
  push at this checkpoint. exp-038 census IN FLIGHT (rand06
  hit a LADDER-CLEAN candidate at 428 pts — cell-wise
  adjudication pending, the registered split-finding case).

- WINDOW-8 FIFTH ITEM — exp-038 repair layer + E-FD-027-c
  semantics addendum. (a) The registered executor's cell-wise check
  (2^n pattern enumeration, fine at exp-037's n<=11) is INFEASIBLE
  at the 27-32-form union arrangements — discovered at rand06's
  first LADDER-CLEAN candidate (428 pts, rank 212); halted,
  partial transcript preserved; dated repair run_exp038b.py
  implements the SAME registered check exactly: witness-scan cell
  enumeration (consecutive-breakpoint midpoints +/- box-exit- and
  line-distance-bounded rational offsets; corners excluded) +
  witness-gradient affine read-off of f (exact one-sided rational
  differences inside the cell). Two repair bugs found+fixed
  BEFORE any census result (module-namespace miss: the patch
  landed on the repair layer's own r37 copy, not the executor's —
  the smoke hang was the old 2^27 still running; inverted cons
  sign: falsifier vertices must follow the frozen
  ((-sigma*a,-sigma*b), sigma*c) = {sigma*l >= 0} convention).
  Cross-validated BOTH ways on rand13: verify agrees on good
  (35/35, PASS) and bad (35 bad) candidates; falsifiers identical
  (35 cells, 35 bad, 196 falsifiers), every fast falsifier
  re-verified genuine by direct evaluation. (b) Census relaunched
  (deterministic replay: rand02 40/54w, rand03 52/58w, rand05
  88/140w); rand06 rung-1 = first ladder-clean candidate
  adjudicated cell-wise FAIL 93/206 -> falsifier continuation (the
  registered protocol, no rescue). (c) E-FD-027-c semantics
  addendum: region["pieces"] = union-find components (maximal
  pieces); the counterexample refutes PATTERN->TERM injectivity
  but not maximal-piece injectivity (N*: 4 comps, 4 terms);
  bridge argument recorded: Mechanisms A/B cannot yield
  DISCONNECTED equal-term comps in [2,2,2,1] (unit-inactive sets
  along shared parent lines are common connected rays); new open
  question registered: can maximal-piece injectivity fail via
  codim-3 coincidence? (construct or prove). Commit + push.

- WINDOW-8 SIXTH ITEM — F-D: MAXIMAL-PIECE injectivity REFUTED
  in-class, same-window closure (E-FD-027-d). Probe (registered
  in docstring before run): 10,000-net deterministic LCG
  ensemble of small-integer [2,2,2,1] nets, zeros allowed (the
  frozen nonzero rule excludes exactly these strata — explaining
  419/419 at BOTH levels): 86 nets with DISCONNECTED equal-term
  piece components; 4,632 with pattern-level sharing; 140 skips
  recorded. Canonical find #80 frozen + machine-verified (7
  comps, 6 terms; constant-0 shared by comp 0 and comp 4 — the
  latter itself a 4-pattern merged comp: BOTH levels in one net;
  0 witness mismatches; midpath kink separation; W2[0][1]=0 =
  Mechanism-A stratum). Bridge argument of the E-FD-027-c
  addendum CORRECTED: unit-1's own kink can cross the bridge ray
  — Mechanism A DOES produce disconnected sharing; the E-FD026-b
  trie corollary has no in-class injectivity hypothesis left at
  either the pattern or the comp level. Open sub-question
  registered: the 86 finds' classification (Mechanism-A strata vs
  genuine codim-3 coincidences). CRITIC UNIT 94 addendum
  (vii)-(x) recorded. Commit + push. exp-038 census in flight
  (rand06 rung-2 grinding at 2530s, 536 pts).

- WINDOW-8 SEVENTH ITEM — FC depth rung K=4 probed (3/3) +
  grade-uniformity REFUTED; FC-P4 preregistered. (a) K=4 probe
  (quadruple hinge-products, 16 sign variants, 4523-6845 atoms):
  rand02 INCONSISTENT @443 (105w verified), rand03 @898 (106w),
  rand15 @399 (124w) — 3/3 with DIRECTLY-VERIFIED certificates;
  no probed net representable at any additive grade tested
  (K<=4). (b) Grade-uniformity test on rand02: the K<=3
  certificate (regenerated, re-verified 1565/1565, integral 1)
  annihilates only 3900/5280 quads and 12367/14784 quints — the
  K<=3 annihilator does NOT lift; separation is GRADE-ESSENTIAL
  (recorded weak-scope: this is nonexistence of a uniform
  certificate SUPPORTED ON THOSE POINTS, not a full nonexistence
  proof — the second-hand remit item). (c) FC-P4 PREREGISTERED
  (28-net K=4 census + per-net uniformity datum; degree-4
  cell-wise extension with pre-registered cross-validation on
  rand13 good+bad; sequenced AFTER exp-038). Commit + push.

## Window 8 (2026-11-20) continued — items 8–12: the serial-queue era,
## the adjudication wave, ERRATUM E-027-audit, the F-D demotion, the
## H00x sweep

- WINDOW-8 EIGHTH ITEM — PROCESS CYCLE: user interventions + the
  serial queue + the §28 orphan amendment. Mid-window CPU-load
  intervention froze all background compute (SIGSTOP, zero loss);
  second intervention ("resume, just not all at once") installed the
  SERIAL QUEUE (one compute job at a time, nice 19–20; watcher
  audits/serial-resume-watcher.sh PID 91210, 30s loop, log
  audits/serial-resume.log): K5 probe (78555) at head, λ73's
  certcheck replay (85983) next, exp-038b (75334) last; post-queue
  launch order frozen: λ77 → FG-P1b run → λ78 → λ79 → (later) FG-P2.
  λ76-B's first turn died silently, orphaning its ensemble process;
  §28 AMENDMENT (binding): silent-death recovery = session
  continuation AND a ps audit for orphaned compute from the dead
  turn; kill superseded-version orphans immediately, renice
  survivors to 19. What changed: compute discipline now survives
  agent-session deaths; the queue is policy-gated, not ad hoc.

- WINDOW-8 NINTH ITEM — ADJUDICATION WAVE: the §28 second-hand
  backlog cleared (units 84–95 all closed). Registered on ACCEPT
  (each after main-agent first-hand re-verification): F-30.1..4
  (λ67, exp-030 out-of-sample; ν-family scope), F-33.1 Wall Law
  closed form (λ69; ERRATA E-PAL-1/2; C2 sliver strict −2W<δ;
  honest 369 fresh + 18 re-confirmations), F-34.1 (λ70), F-35.1
  (λ71, 5/5), F-36.1 (λ72 with ERRATUM E-036-audit: K1 fail-closed
  fix; honest census 142/83 after 12 phantom predictions all calm;
  irrational-ED3 vacuous in-family), F-28.x (λ65 A+B with ERRATUM
  E-028-audit: T-28.1 FALSE as stated, superseded by the
  step-at-triple-points statement; shortage STRENGTHENED to
  any-arity), F-29.1..5/.7 + F-29.6 restated (λ66 A+B, ERRATUM
  E-029-audit; H¹-dichotomy REFUTED at scope — the softness
  result). Also recorded: exp-039 FG-P1 (P-A REFUTED at scope:
  H(func)/H(par) = 0.868 — at most ~13% saving in principle; P-C
  CONFIRMED 15.2%; P-B untested → FG-P1b with the exp-022
  struct_key, prereg frozen) and exp-040 FE-P3 CONFIRMED (0
  falsifiers / 2,405 symmetric entries; F-40.1-CANDIDATE pending
  λ77). What changed: every finding in the window now carries its
  second hand; three incumbent-family claims corrected by their
  auditors (the regime working as designed).

- WINDOW-8 TENTH ITEM — the dead-0 census + λ76-B + ERRATUM
  E-027-audit: mechanism glosses corrected, the codim-3 residue
  CLOSED. Dead-0 census (first-hand): 79/86 maximal-piece-sharing
  finds share the CONSTANT-ZERO term, 7/86 nonzero-only, 0 both.
  λ76-B (UNIT 94 chunk B; recovered from silent death per the
  amendment) landed a 513-line report with a FRESH full 10k
  ensemble re-run (independent code, 1311 s) reproducing
  10,000/86/140 and 79/7/0; four FLAWs, all explanation-layer, all
  re-run FIRST-HAND before the erratum: (F1) #80's
  Mechanism-A/W2[0][1]=0 attribution causally WRONG — the sharing
  survives every W2 break and dies under all 8 outw·b2-breaking
  perturbations; no kink crosses the open bridge ray; true cause =
  the {outw·b2=0} live-cancellation stratum (all-inner-dead cell,
  u ≡ b2) + the open both-dead config. (F2) b1origin geometrically
  MISLABELED (no hinge through any origin; the coded predicate is
  b1 ∥ W1-row) AND incidental (8/8 off-stratum survivors);
  w2prop incidental for #8608. (F3) the "Mechanism B =
  both-outer-dead" gloss wrong for 52/79 (verified decomposition 27
  dead-dead / 37 dead+live-cancel(u=b2) / 15 zero-outw). (F4)
  #7820 is NOT codim-3: it sits on the codim-1 stratum {outw·b2=0}
  (56-probe family, 0 violations; b2[1]/outw[1] kill too). ONE
  QUESTION: the 4,632 pattern-sharing figure UNVERIFIED-AS-RECORDED
  (its cited transcript maxpiece_output.txt absent from the repo;
  fresh counts 4,684 term-level / 4,637 comp-level; ~46% stands).
  STRENGTHENINGS: 140 skips fully classified (union-find adjacency
  overcounts, exhibits #774/#618; no skip hides a find); the third
  named stratum {outw·b2=0} (48/86) identified. ERRATUM E-027-audit
  written as a dated layer (exp-027 README; bodies preserved);
  commit f32c6a4. What changed: all census NUMBERS stand (twice
  reproduced), the mechanism STORY is now correct, and the codim-3
  open sub-question is CLOSED.

- WINDOW-8 ELEVENTH ITEM — §27 DEMOTION of F-D (a test firing, not
  a loss). F-D's path-to-goal test FAILED on the audited evidence:
  its residual class (genuine codim-3 coincidences, "like candidate
  #7820") is EMPTY — all 86 finds reduce to three named codim-1
  degenerate strata (75 zero-parameter + 6 w1prop duplicate-inner-
  row + 5 on {outw·b2=0}). Per the test's pre-committed consequence,
  F-D PARKED with findings preserved; the three-strata degeneracy
  classification FOLDS INTO F-C's boundary theory (the strata ARE
  boundary data: off-stratum piece-injective/canonical, on-stratum
  dead-value bookkeeping); revival conditions recorded (larger-W
  residual hunt on exp-024 nets; the S-shape realizability
  question). Commit 23deb82. What changed: the portfolio narrowed
  honestly — the degenerate-regime diagram theory is a region table
  plus bookkeeping on named strata, and that fact now FEEDS the
  boundary-theory frontier instead of sitting beside it.

- WINDOW-8 TWELFTH ITEM — the H00x development sweep (§28
  creativity quota maintenance): all embryo records brought to
  first-hand-verified status. H003: Rolnick–Kording read FIRST-HAND
  (full text via ar5iv; their object is active/exact PARAMETER
  recovery — no passive sampling-complexity theory; our degeneracy
  classification makes testable predictions about their
  exclusions) → PREREGISTRATION-FG-P2.md frozen before any run
  (P1 lemma check + P2 recall/precision-vs-N curve on the frozen
  28-net cohort; ε-ladder {1/4,1/8,1/16}; first-hand preconditions:
  146 on-box walls / 142 functional / min parallel separation 1/6;
  minutes-scale; queue-gated after λ79). H004: anchors verified
  first-hand (Klusowski–Barron FULL TEXT — single-ridge dictionary
  ≠ F-C hinge-product atoms, the instrument claim stands;
  PWA-abstraction 2602.06737; Siegel–Xu 2101.12365); prereg
  SEQUENCED with FC-P4 (its P1 certifier leg IS FC-P4's degree-≤K
  extension). H002: anchors verified first-hand (Wang–Moin–
  Iaccarino JCP 2010; LUT-NN MobiCom 2023; active-learning/OED
  placement) → PARKED, negative result confirmed (P4 collides AND
  dies on P3's wall-straddle mechanism; surviving content absorbed
  into H003-P3's skeleton-first pipeline). Also: the Claim-A design
  draft's D2.i residue HAND-KILLED + machine-corroborated
  (probe_d2i_closure.py; D2.i = S1 ∪ exempt exactly; D2.ii/E-iv
  remains the sole open D2 branch, λ79's hunt target). Commits
  671252a, 6d351e1, b52e3a5, dec8c61/bd0a50f. What changed: the
  §28 outside-the-family mandate is at its strongest state —
  H005 executed (FG-P1b pending), H003 preregged, H004 cleared and
  sequenced, H002 honestly buried; every H00x claim now rests on
  first-hand prior-art reads, not abstract-level guesses.

IN FLIGHT AT THIS ENTRY (restart pointers live in STATE.md): serial
queue K5 (78555, mid iter-8) → λ73 replay (85983) → exp-038b
(75334); post-queue λ77 → FG-P1b → λ78 → λ79 → FG-P2; FC-P4 after
exp-038 lands (H004 prereg rides it); the F-A census needs λ79
accept. λ73's report is on disk (§i tables await the replay).

- WINDOW-8 THIRTEENTH ITEM — K=5 DEPTH RUNG LANDED (K5 probe,
  pre-prereg docstring registration; artifacts preserved:
  audits/scratch-k5-rung/k5_probe.py + k5_rand02_output.txt;
  5.5 h wall-clock, sole queue compute at nice 20). Q1: K=5 does
  NOT rescue rand02 — iter 8 INCONSISTENT over 939 pts (rank 282,
  19031 s); certificate 211 weights, 21,629/21,629 atoms
  integrated, integral f = 1, verified=True (DIRECTLY-VERIFIED
  in-probe; PROVISIONAL per rule 13 until a second hand). The
  calibration prior ("expect INCONSISTENT with a larger certificate
  150–250w") confirmed at 211w (K=4 was 105w). Iteration ladder:
  fails oscillated 24/103/27/3/88/43/362 before the iter-8
  INCONSISTENT — no closure trend. Q2: the K≤5 certificate
  annihilates 25,801/29,568 K=6 sextuples — NOT uniform at 6
  (uniformity pattern: K≤3 not uniform 4/5, now K≤5 not uniform at
  6). CONSEQUENCE (F-C/FC-P4): the depth ladder does not close by
  K=5 and certificates grow with K — the "cert kills only X/Y"
  measurement pattern is the design precedent FC-P4's degree-≤K
  executor must handle (the non-closing regime is the expected
  reading, not the anomaly).

- WINDOW-8 FOURTEENTH ITEM — the H00x parallel creative wave
  (user-directed: work in parallel with the queue; §28 rule-14
  quota SATISFIED, three records from three families). H006
  (jump-sheaf storage): seeded, first-hand preconditions
  (272/502 nonzero-jump subsegments; piecewise-CONSTANT jumps —
  parametrization corrected; 169 nonzero runs; byte verdict
  flipped to a measured jump-side win) → then the DECIDING anchor
  resolved FIRST-HAND (Kahlert–Chua ERL M90/26 1990, full text
  via curl+pdftotext): their complete canonical PWL representation
  IS the anchor-region + per-section dyadic jumps + closed-path
  consistency object → NOVELTY REFUTED, PARKED before any probe
  spend; census numbers stand as measurements of a known
  representation; F-C gained a 1990 prior-namesake pointer + the
  school read list (dated note in FRONTIERS F-C). H007 (decoration
  gap): first-pass anchor check SURVIVED (no func/arrangement
  entropy decomposition in the NN-entropy or arrangement lines;
  Mingard 1909.11522 recorded as nearest neighbor, TO-VERIFY);
  probe queue-bound, minutes-scale. H008 (representation bias /
  pocket tilt; learnability family): seeded, anchors developed
  (Mingard 2006.15191 read FIRST-HAND — SGD≈Bayesian to first
  order, bias in the prior; frame ALIGNS with the differential
  design), TWO design corrections caught at prereg time (T2
  discontinuous → exploratory; T4 collapse stratum discovered),
  preconditions computed first-hand (pipeline bit-exact vs
  results-run3.json; fold-a0-s0 STRUCTURALLY IN-POCKET in hand),
  PREREG FROZEN (knowledge/frontiers/FH/PREREGISTRATION-H008-
  EXP042.md; BAR-1/2/3 + falsifiers A/B/C), F-H strand opened in
  FRONTIERS with a §27 path-to-goal test, executor WRITTEN +
  syntax-checked NOT launched (exp-042; serial-queue tail).
  Commits 122eb56, c2f3d45, b81eecd, 58d6e4e, ef627be, 3745e69,
  d89e4e9, d192b34.

- WINDOW-8 FIFTEENTH ITEM — H007 PREREGGED + executor registered
  (parallel creative work, queue untouched). The §9 lit-sweep debt
  DISCHARGED with recorded arXiv API queries (4 queries, URLs
  verbatim in the prereg: arrangement×entropy 1 irrelevant hit;
  parameter-function map = the two already-read Mingard/Valle-Pérez
  papers + 1 irrelevant; linear-regions×entropy = the anchor-listed
  ReLU transition-graph paper + 2 irrelevant; arrangement-of-
  hyperplanes×NN 0) — the func/arrangement entropy decomposition
  remains unclaimed. Preconditions computed first-hand (39 s
  300-net slice): pipeline verified, refinement same-func ⟹
  same-arr PASSES (0 violations), slice gap 2.3% of H(func)
  (pipeline datum, NOT a prediction — recorded as such), 6/238
  split arrangements. PREREGISTRATION-H007-EXP043.md frozen
  (binding JOIN vs FG-P1b keys fail-loud; refinement invariance =
  fail-loud falsifier B; bars <0.1·H(func) arrangement-dominant /
  >0.5 decoration-dominant; falsifier A support<50; §27 cap check
  recorded); run_exp043.py written + syntax-checked NOT launched
  (serial-queue final tail after exp-042; needs keys-fg-p1b.json,
  satisfied by the frozen order). H008's remaining anchor reads
  also completed first-hand (1805.08522 Zipf/AIT bound; 1909.11522
  counting-effect theorem; axis-distinction nuance recorded) —
  commit 52c86b2.

- WINDOW-8 SIXTEENTH ITEM — the pocket-domain theory burst
  (parallel work; queue untouched; all machine-verified
  seconds-scale probes, preserved in audits/scratch-ushallow-ck/
  and audits/scratch-udeep-sheaf/): (1) UNBIASED SHALLOW ⟹
  UNIVERSAL CK — elementary derivation from the Finkel–Fu–Wu
  Thm-B structure (jump cᵢ·wᵢ constant along first-layer
  hyperplanes), machine-verified on a [2,3,3,1] identity-emulation
  (ReLU idempotence); (2) BIAS-FREE SHEAF EXISTS — unbiased
  depth-2 witness where layer-2 masking variation across the
  origin's quadrants gives first-layer LINES different jumps per
  subsegment (my first hand-check had a sign error; the exact
  table lookup caught it); (3) the genericity gap CLOSED by a
  24-net unbiased depth-2 cohort census: 8.4% CK / 90.4% SHEAF,
  1/20 in-pocket — qualitatively identical to the biased LCG
  cohort (8.5/91.5, 0/28), so the census-level CK/sheaf label
  regime is DEPTH-governed, not bias-governed (numerical
  closeness recorded as suggestive, not asserted). Consequence
  fixed in advance for exp-042's interpretation layer: the
  out-of-pocket prior training must overcome is a depth
  phenomenon; prereg bodies unchanged. Also this turn: ERL M89/32
  read first-hand (F-C school read; Def. 8 degeneracy number =
  prior namesake for F-D's folded strata; H006 verdict
  double-anchored) and Finkel–Fu–Wu 2611.20346 read first-hand
  (F-A's draft-§4 prior-art anchor = their Thm D functional
  dimension; Thm C every-converse-fails hierarchy supports
  FG-P1b P-B1's direction). Commits 9e5d27a, 1141762, 6ad3e93.

- WINDOW-8 SEVENTEENTH ITEM — the SECOND creative wave (parallel
  with the λ73 replay resume; queue untouched; user directive
  "do not sleep — always enough work, e.g. new ideas"): three new
  embryonic records, three genuinely different families, all
  OUTSIDE the exact-representation family, seeding the next
  cycle's rule-14 quota early. **H009 skeleton-first convergence**
  (training-dynamics): does the canonical arrangement (arr_key)
  stabilize at τ_arr strictly before the function settles (τ_func)
  — the skeleton head start Δ, measured over exp-024's
  checkpointed training replay by per-epoch exact census; the
  exact-identity instrument is unclaimed (2310.12977 abstract
  READ FIRST-HAND: LC concentration statistic + late region
  migration; 2604.24393/2606.21687 geometry statistics — none
  track canonical key equality); both regimes have prior support
  (spectral bias → Δ>0; Humayun migration → never-stabilizes);
  minutes-scale, decisive; feeds the interpretability leg and
  H007 (post-freeze = decoration-only movement). **H010 AIT
  byte-frequency bridge** (H008's deferred P4 promoted): log₂
  P(func class) vs canonical byte models (bytes_region/bytes_dag/
  bytes_dag8) on the frozen 10k ensemble — does the measure favor
  what the representation stores CHEAPLY? P1 Zipf = pure exp-039
  JOIN; P2 bridge = minutes-scale top-M byte pass; P3 strata +
  shuffle control; nearest neighbor Neural Redshift 2403.02241
  (search-level: continuous-net bias via grid-sampled Fourier/
  Chebyshev/LZ proxies — the exact-byte regression unclaimed);
  either outcome redirects the storage thread. **H011
  pocket-directed regularization** (CONDITIONAL on exp-042, both
  branches recorded at seed): the intervention leg of the goal's
  success criterion — training-time jump-constancy penalty
  steering nets INTO the pocket; frozen bars (≥50% in-pocket at
  ≤10% fit cost ⟹ works); 2605.06300 region-seeding regularizer =
  genre-existence anchor at search level, opposite direction
  (capacity UP); the differentiable-surrogate design risk flagged
  at seed (flat dose-response = park as instrument failure);
  queue-bound AFTER exp-042, sharing its instrument verbatim.
  All three records carry per-anchor verification levels + §9
  sweep debt at development. PORTFOLIO E10–E12; FRONTIERS F-G +
  F-H dated pointers; H008 dated addendum (P4 → H010). §27: no
  cap tension — none is exact-representation family.

- WINDOW-8 EIGHTEENTH ITEM — H010 through the full
  development-to-launch-ready arc in one evening (parallel with
  the queue; zero queue impact): (1) top-class IDENTIFIED by a
  seconds-probe — the dominant 46/295 slice class is the TRIVIAL
  AFFINE STRATUM (0 walls, 1 piece, 57 bytes, constant-0
  dead-ReLU nets; both mass classes trivial, all wall-carrying
  classes singletons) — the P2 preview's cheap-bytes Spearman
  re-read as mostly that artifact, and the TRIVIAL-EXCLUSION
  frozen BEFORE the 10k run (the H002-P4 lesson applied in
  time); (2) 2310.12977 FULL TEXT read for H009 (their
  instrument = approximate density statistic, identity never
  tracked, novelty unclaimed at full-text level; their
  anti-stationarity datum recorded as the strongest prior
  against skeleton-first; the memorization-vs-exact-fit setting
  differential is the live question); (3) Neural Redshift
  2403.02241v3 MAIN BODY read for H010 ("essentially zero
  complexity variance" under their grid proxies MOTIVATES the
  exclusion design; the exact-byte axis is the untested fourth
  measure; H011 gained a third genre anchor: NRS §4.1
  architecture-level bias modulation); (4) 2605.15551 ABSTRACT
  read (CTM on quantized weights — parameter-side, orthogonal)
  + §9 sweeps with recorded queries (simplicity-bias ×
  piecewise-linear: ZERO hits); (5) H010 PREREG FROZEN
  (PREREGISTRATION-H010-EXP044.md: P1 Zipf descriptive; P2
  Spearman+1000-shuffle permutation, support ρ≤−0.3 ∧ p<0.01 ∧
  |R|≥30, refuted |ρ|<0.1 ∨ p≥0.01; trivial exclusion; strata
  secondary; falsifiers A/B/C) + EXECUTOR REGISTERED
  (exp-044-h010-ait-bridge/run_exp044.py, syntax-checked, NOT
  LAUNCHED) with the JOIN design (FG-P1b's keys-fg-p1b.json per-
  net func_keys + frozen-stream representative rebuilds with
  per-class bit-exactness + net-7 cross-check; ~2–4 min vs a
  redundant ~22-min census; exp-044 APPENDED to STATE's queue
  tail after exp-043). §27: information-theoretic family — no
  cap tension. Commits 60089d7, 7f44e15, 7c3c8e8, d1a7ca1.

19. (2026-11-20 evening, parallel creative — queue untouched)
  Wave-2 development continued while the serial queue ran
  (λ73 replay → landed 16:10; exp-038b auto-launched 4429):
  (1) Neural Redshift APPENDICES E.2/E.3 read from the saved
  full-text fetch: their training-trajectory section is a coarse
  complexity-VALUE path in (weight magnitude, Fourier) space —
  no identity, no stabilization timing, no func-vs-skeleton
  differential (H009's object untouched, now at full-paper
  level); their explicit refutation of causal init-persistence
  ("the architecture's bias prevails over the exact starting
  point") recorded as a prior-side anchor in H008's thread for
  exp-042's interpretation (positive tilt = against the
  generic sheaf regime, the more striking; null = partially
  explained by architecture dominance, a NAMED confound).
  (2) H009 PRECONDITION SMOKE (sanctioned 322 s, nice 19;
  audits/scratch-h009-ckpt-smoke/): checkpointed training
  replay validated BIT-FOR-BIT vs census.train_mlp on 3 nets;
  cost MEASURED (mean 6.20 s/census, MAX 89.2 s — heavy tail
  recorded; 36-net @K=25 ≈ 63 min planning, ~15 h max-tail
  bound); trajectory preview resolved ALL THREE regimes
  (pwl3 never-stabilizes through ep 399; fold co-stabilizes
  @100; bump collapses to the trivial affine class @25, key
  2417… = H010's identified stratum — consistent with the
  registered bump collapse). (3) 2605.06300 FULL TEXT read —
  the intervention family's closest prior art: Thm 1 (zero-set
  intersection + sign change ⟹ strict local region growth),
  Thm 2 (|z| < δ·‖a‖ ⟹ crossing — the differentiable handle),
  exact-enumeration validation on 2-D toy nets; H011's
  novelty boundary SHARPENED (their target = wall density near
  data, generic direction, stratum-agnostic; canonical-stratum
  steering unclaimed in their paper + related-work survey) and
  a surrogate design tool recorded (Eq. 8 dist = |z_i(x)|/‖a_i‖
  vocabulary; freezes at H011's prereg). (4) H009
  PREREGISTRATION FROZEN (PREREGISTRATION-H009-EXP045.md,
  BEFORE any cohort data: K=25 schedule, exp-043's keys
  verbatim, stratification incl. degenerate/unreliable/
  frozen-from-init/mutating, P2 bars |S|≥6 ∧ median(Δ/τ_func)
  ≥1/3 ∧ Δ>0 on ≥2/3 of S = skeleton-first / mutating ≥1/3 =
  mutating-tail, non-exclusive; P3 descriptive-only;
  falsifiers A/B/C) + EXECUTOR REGISTERED
  (exp-045-h009-skeleton-timing/run_exp045.py, syntax-checked,
  NOT LAUNCHED; exp-045 APPENDED to STATE's queue tail after
  exp-044). Both wave-2 records now LAUNCH-READY; anchor debts
  discharged first-hand. §27: both outside the
  exact-representation family — no cap tension. Rule 13: the
  smoke's 3-net preview is a pipeline datum, never bar
  evidence. Commits fa36190, 186034d, 349cd82, 21f8c11,
  4e3d3ff.

20. [2026-11-20 evening, item 20] λ73/UNIT 92 ADJUDICATION
  LANDED (two-session arc, report
  audits/critique-l73-f371-k3-census.md 632 lines + scratch):
  F-37.1 core CONFIRMED (28/28 certificates regenerated +
  independently verified; 26/26 exact count matches; stragglers
  NON-REPRESENTABLE; census 28/30; bimodal landscape correctly
  scoped) — with one FLAW filed: the _restrict_atom sign bug
  (E-037-e, runnable counterexample; cell-wise intermediates
  contaminated; the no-rational-falsifier phenomenon RETRACTED
  as recorded — 0 genuine instances, flip-to-clean 5/21; no
  registered FINAL verdict affected). CRITIC-PROTOCOL entry +
  FRONTIERS dated correction written. Commit fa78257 + the
  correction commit.
21. [item 21] H012 (fourth seed, learnability/query-complexity
  family): precondition smoke PASSED — the active
  identification instrument WORKS (11/11 walls, exact set
  equality vs census ground truth over the per-net CERTIFIED
  box; three design discoveries: certified-box scope, the
  a·x+b·y+c=0 wall convention, the exact dual-slope refinement
  after the v0 dyadic-midpoint lesson). Anchors discharged:
  Daniely–Granot full text (re-scope: our degenerate integer
  cohorts sit outside their theorems; H012's object =
  degenerate-regime + depth-3 bent-wall arrangement + exact
  termination + the Q_arr-vs-Q_weights differential) and the
  classical exact-learning sweep (0 relevant hits — the
  continuous arrangement question untouched). Commits bc0790d,
  f698c54, a7b51ec.
22. [item 22] H012 ADAPTIVE-ARM v1.1 WORKS: 141-274 queries/
  wall vs the naive 275-415/wall (exact-identification-
  correct AND 1.5-3x cheaper), through four diagnosed-and-fixed
  failure modes (fake exact-collinear support; the center-coin;
  the near-parallel jump-test fakes; the kink-at-zero inversion)
  — all recorded as prereg design laws. §28 compliance: the
  auditor's orphaned nice-0 reanalysis (PID 5234) renice'd to
  19 at turn-start ps audit; all probes seconds-scale at nice
  19; queue (exp-038b, PID 4429) untouched throughout. Commits
  7738177.

23. [2026-11-20 night, item 23] H012 PREREGISTERED (exp-046):
  prereg frozen BEFORE any cohort run; executor registered +
  validated on KNOWN data only (smoke nets 11/11 both arms
  under the v6 instrument — the stopping rule cut adaptive to
  588/352/756 queries; trained regeneration exact-matches
  exp-024's registered record: walls 9, M 64133035/177074,
  drift 0.0139). Two cohort-scale necessities designed in:
  hash-deduped candidates + the acceptance stopping rule
  (O(crossings^2) fake pairs at 32 sweeps) + box-scaled
  subdivision depth (trained certified boxes reach M~362).
  Bars: B1 adaptive8 EXACT >= 80% both cohorts; B2 median
  adaptive/naive Q ratio <= 0.80 on the trained cohort.
  Queue tail now ends at exp-046. Frozen files never edited.

24. [2026-11-20, item 24] §29 NOVELTY-AUDIT MANDATE EXECUTED
  (the user intervention, recorded in GOAL.md §29 + rules 15-19;
  run IN PARALLEL — the queue never paused, exp-038b kept
  grinding): the per-claim adversarial re-audit
  (audits/novelty-reaudit-2026-11-20.md) with every search
  claim-phrased + firsthand fetches. VERDICTS: C0 exact-region
  extraction trees-only CONTRADICTED (OpenBox KDD 2018 verified
  full-text; Preto-Finger 2025 verified; corrections applied to
  map.md/sources.md — entries S-10/S-11/S-12 added); C1 canonicity
  gap RETITLED to its scoped form (Chua-Deng 1988 1-D + tropical
  canonical balancing S-12 + convex coarsest complex cited; the
  unqualified statement retracted); C2 M004 scoped-novel
  (canonicity+minimal-width combination unclaimed); C3 M006
  scoped-novel (classical point-location LDT line [D-23] is
  mandatory citation — depth vs distinct-hyperplanes; the
  covering-lemma core acknowledged classical); C4 wall-carrier
  scoped-novel (Grigsby-Lindsey-Rolnick + loss-degeneracy line
  + Nurisso cited as nearest; deeper scan registered); C5
  exp-024 scoped-novel (qualitative core ANTICIPATED by
  OpenBox/Hanin-Rolnick/Preto-Finger and now cited as such).
  Positioning REWRITTEN in STATE.md + FRONTIERS.md (contribution
  = canonicality + exact function-identity + minimal-width +
  boundary laws, NOT extraction). The rescan cadence + >=3-works
  novelty standard INSTITUTIONALIZED: binding via GOAL.md §29 +
  knowledge/frontiers/NOVELTY-SCAN-LOG.md (today's 7 scan lines +
  the registered obligations); unaudited novelty statements
  downgraded PROVISIONAL-NOVELTY (scientific statuses untouched).
  OPEN FLAG: the user-cited "RRS 2019" identity not pinned in 4
  scan passes (best candidate Robinson et al. 2019 per the
  polyhedral survey) — flagged in the audit report; one line
  from the user resolves it; nothing depends on it.

25. [2026-11-20, item 25] §29 cadence continued — three more
  registered scan obligations DISCHARGED same-day (each
  claim-phrased with terminology variants, sources fetched
  firsthand): F-31.1 Union Law -> scoped-novel (the classical
  per-hyperplane jump-coefficient object is Kang-Chua 1977
  [C-28 added; Kahlert-Chua 1990 already in via H006];
  Griewank-Walther abs-linear kink structure +
  Brandenburg-Grillo-Hertrich facet-union breakpoints cited;
  unclaimed delta = parameter-space CARRIER attachment with
  byte-identity at census scale). F-29.6/F-40.1
  arrangement-confinement -> scoped-novel (Hanin-Rolnick 2019
  sawtooth-perturbation is qualitative; Patel-Montufar ICML 2025
  [D-26 added] AVERAGES over parameter perturbations;
  Grigsby-Lindsey/Brandenburg genericity is measure-zero — no
  per-move locality law anywhere; our delta = the exact
  confinement law, 2405/2405 out-of-cohort). F-37.1 K3 census
  -> scoped-novel WITH A MATERIAL FIND: exact region
  enumeration/counting is a mature, tooled line ([A-26] added:
  Serra et al. 2018 MILP counting; Xu/Liu/Vincent-Schwager/
  Gaines-Bi neighbor enumeration; Piwek tropical exact count;
  Lezeau et al.; Drammis et al. 2403.00860 parallel >100M
  cells; the maintained parx PyPI library 2026-09) — K3's
  novelty is scoped to the four unclaimed properties
  (function-side canonical object, equal-law merging,
  certified box, exact rational arithmetic + byte-identity);
  every future K3/census novelty statement must cite [A-26].
  Also REPAIRED (commit 009529a): the previous session's
  scan-log edit had silently failed while its commit message
  (b683ef9) announced it — honesty note recorded in the log.
  FRONTIERS rows for all three claims now carry dated
  >=3-works novelty annotations. Remaining obligations:
  wall-carrier 1-2 more passes, H009/H010/H003 + before any
  new record. The queue never paused: exp-038b continued
  (now iter 5+, 1h09m elapsed).

26. [2026-11-20, item 26] §29 cadence — the LAST THREE
  registered scan obligations DISCHARGED; the initial
  novelty-reaudit obligation register is now EMPTY (only the
  standing rules remain: ~5-cycle rescans + before any new
  record). H003 (P2/P3 passive skeleton identification) ->
  scoped-novel with MANDATORY new context [D-27 in sources.md]:
  the passive/active ReLU learning-theory line — Bakshi-Jayaram-
  Woodruff COLT 2019 (noiseless passive Gaussian samples recover
  two-layer ReLU weights EXACTLY — passive exactness KNOWN at
  the parameter level, so P3 is never "first passive exact
  recovery"); Chen-Gollakota-Klivans-Meka NeurIPS 2022
  (superpoly SQ lower bounds for NOISE-FREE two-hidden-layer
  ReLU learning — our [2,2,2,1] depth class; our exact-gradient
  oracle is strictly stronger, no conflict, mandatory context);
  Diakonikolas-Kane-Ma NeurIPS 2025 (active-vs-passive label
  complexity). Dated addendum in the H003 record scopes P3's
  prose ("a different sampling question within the known
  passive/active landscape"); no FG-P2 prereg bar changes.
  H009 + H010: their records' own extensive first-hand audits
  (full-text 2310.12977; Dingle-Louis/Neural-Redshift/2605.15551;
  arXiv API sweeps with recorded queries) already satisfied the
  >=3-works standard — formalized as scan-log lines, verdicts
  scoped-novel (identity-trajectory instrument; the
  frequency-vs-exact-canonical-bytes bridge). Queue never
  paused: exp-038b on iter 5+, 1h11m+ elapsed.

27. [2026-11-20, item 27] exp-038b LANDING PREFLIGHT (no compute
  touched; exp-038b mid-iter-6 on the same hard net, ~1h15m
  elapsed): (a) the frozen FC-P4 procedure re-read + all
  prerequisites verified on disk (run_exp038b.py syntax-OK and
  its witness-scan layer — cell_witness_map/cellwise_verify_fast/
  cellwise_falsifiers_fast — is the layer the FC-P4 executor
  will import; exp-037 machinery present and frozen); (b) the
  QUEUE-POSITION PIN recorded in STATE.md before landing: FC-P4's
  6-15h K=4 census RUN is registered-NOT-LAUNCHED and APPENDED
  after exp-046 at the frozen tail (rationale: the five tail jobs
  are minutes-to-1h and gate downstream preregs — inserting the
  long job ahead would stall the pipeline; the prereg only pinned
  "after exp-038b"); (c) the landing turn now executes
  mechanically: results layer + F-38.1-CANDIDATE -> write+register
  FC-P4 executor -> write H004 prereg (its gate opens) -> queue
  proceeds λ77 first. H004's record re-read (distill-to-structure
  with exact residual certification; the machinery as VERIFIER).

28. [2026-11-20, item 28] exp-038b mid-flight health check +
  honest ETA revision (first-hand transcript read, no compute
  touched): 3 nets fully resolved (rand02/03/05, 6 verified
  certificates: e.g. rand02 rung1 40w/971 atoms, rung2 54w/2051
  atoms, all integral f=1 verified=True, localization recorded)
  + rand06 rung-1 resolved (7th certificate); rand06 rung-2
  mid-ladder, per-iter times 92->2576 s, iter 6 still consistent
  at rank 366 over 536 pts (the known-hard net from the repair
  layer discovery). So-far trajectory MATCHES the registered
  prediction (7/7 rungs INCONSISTENT with verified certificates
  vs the calibrated 6/6 -> 28/28 expectation; no rescue yet).
  STATE's "~2-3 h ETA" revised to the measured pace: projected
  6-10 h total for 28 nets x 2 rungs (rand06-class outliers the
  tail risk). The landing procedure stays mechanical (item 27);
  FC-P3's registered predictions + gates re-read (primary:
  28/28 both rungs; K1 resolution, K2 verification; the
  K>=3-over-union compute boundary recorded in the prereg).

29. [2026-11-20, item 29] PORTFOLIO.md bookkeeping repair (no
  compute; exp-038b mid-flight on rand06 rung-2): (a) the
  E-NUMBER COLLISION found and fixed — the 14:33 commit (122eb56)
  reused E7/E8 for H006/H007 although E7/E8 already belonged to
  H004/H005 (09:54, 9f3b9c8); chronology verified via git log -S;
  the later duplicates renumbered E14 (jump-sheaf/H006) + E15
  (decoration-gap/H007), dated correction note added at the top,
  the FRONTIERS.md:742 pointer corrected, H-numbers declared the
  canonical identifiers; (b) stale statuses refreshed: E6 (H003)
  and E11 (H010) + E13 (H012) -> PREREGISTERED (FG-P2 / exp-044 /
  exp-046 frozen, queue-bound), E9 (H008) -> PREREGISTERED
  (exp-042), E15 (H007) preregistered note (exp-043); E6's §29
  scan status ([D-27], scoped-novel, P3 prose scoped) recorded
  in the portfolio line.
30. [2026-11-20, item 30] exp-041 (FG-P2 jump-vector probe) executor
  written + smoke-validated + REGISTERED NOT LAUNCHED (no queue
  touch; creative non-compute work while exp-038b grinds).
  run_fg2.py: fc1/reps verbatim read-only, exact Fractions, pinned
  LCG, 8 interpretation notes recorded pre-launch (seeds,
  per-ε derivation, strip definition, oracle-fail handling, P1
  sampling density, first-detection = rung, spurious attribution
  heuristic, float coupon fit).  Smoke (3 nets ground truth + one
  200-pair probe, seconds, nice 19): oracle crosscheck exact 25/25;
  machinery end-to-end OK.  First-hand verification scratch
  (net_eval-only, NO reps-table lookups, per-side non-collinear
  affine stencils): (a) SAMPLER ERRATUM — nets 2 and 9 have NO
  dead on-box walls (all on-box walls verified functional with
  exact perpendicular jumps; net 2's 7th wall genuinely off-box by
  the corner-extremum test); the FG-P2 prereg's frozen "4 dead
  (2/9/17/19)" note shrinks to nets 17/19 only (both dead walls
  verified zero-jump everywhere sampled) — the exact pass
  supersedes per the prereg's own honesty path.  (b) STRICT P1
  WILL FIRE — zero-jump subsegments ON functional walls verified
  real and common (14/6/3 on nets 2/3/5; exact (0,0) jumps): the
  elementary lemma is false-as-stated; corrected form (nonzero
  ⟂ jumps on the FUNCTIONAL EXTENT; dead walls zero everywhere)
  visible from the data — adjudication at the run per the prereg's
  FLAW path.  (c) scratch-stencil bug (parallel-line threading by
  sheared planes A1+(ν/2)(V−s|a|²)) found+fixed+documented in the
  probe header; nothing registered depended on the broken
  version.  STATE.md dated entry added; queue order UNCHANGED
  (λ77 first on exp-038b landing).
31. [2026-11-20, item 31] F6 exact parallel-distance census (all 28
  nets, probe-grade, light nice-19): sampler d_min=1/6 (nets 1, 4)
  CONFIRMED exactly -> eps=1/16 parallel-safe on all 28; erratum 2:
  "next smallest 3/5 (net 22)" wrong (true order 1/3 net 20, 3/8
  net 29, 2/5 net 30, 4/9 net 23, 5/11 net 27, 6/11 net 7, ...);
  "1/6 and 1/8" parenthetical garbled (both pairs at 1/6); stress
  prediction sharpened per the prereg's own clause: eps=1/4 loss
  set {1,4,20,29,30,23,27} (d<2eps), eps=1/8 stays {1,4}. Outputs
  archived in audits/scratch-exp041-verify/; exp-041 README F6
  section; STATE.md addendum.
32. [2026-11-20, item 32] exp-041 pipeline-mechanics validation
  (C0-C6, deterministic-prefix argument: the pinned LCG makes any
  validation prefix identical to the registered run's own
  computation, so no unregistered information is created): oracle
  25/25; per-rung recall grows 1/6@800, 2/6@1600; precision 1;
  matched walls genuine; spurious census + coupon-fit paths
  execute; direction-resample accounting matches the frozen
  48-point grid (337 vs 345.7 predicted/pair).  C6 vote-rate
  closure: 7 votes observed vs 31.8 full-length-model / 11.9
  functional-extent-model -> full-length decisively refuted;
  net 2's functional extent = 37.5% of on-box wall length (18.2
  of 48.6).  Scientific note: the passive jump probe sees the
  FUNCTIONAL skeleton — the canonicity-positive invisibility
  claim (dead+merged extents invisible) made quantitative at
  census level; both coupon-fit variants computable post hoc from
  stored per-subsegment data.  Executor UNCHANGED (no bug found);
  outputs archived in audits/scratch-exp041-verify/.
33. [2026-11-20, item 33] exp-041 F7 functional-extent census (28
  nets, ground-truth-only, probe-grade): (1) top-rung bar SAFE
  under corrected sizing — re-sizing N_req with FUNCTIONAL extents
  (A/(eps*l_func)*ln(W_func/0.05)) on all functional walls with
  full ell>=1/2: predicted-miss set at N=6400 EMPTY; the prereg's
  REFUTED branch not expected to fire from short-extent walls.
  (2) cohort-level invisibility datum: functional-extent fraction
  min 0.303 (net 11), median 0.633, max 0.795; ~1/3 of wall-line
  extent carries no jump signature — the canonicity-positive
  invisibility claim quantified at census level.  exp-041 pre-launch
  work now COMPLETE: executor + mechanics validation + exact
  pre-run expectations (stress sets, risk set, errata, P1-strict
  firing) all recorded in the README; the queue slot produces the
  registered numbers.
34. [2026-11-20, item 34] exp-041 F8 expected-miss census: per-wall
  p_miss=exp(-6400*(1/16)*l_func/64) over all bar-relevant walls ->
  no wall above 1%; expected cohort misses 0.007; P(clean
  all-28) = 0.993.  The strict recall bar is expected to PASS
  cleanly (the delta=0.05 sizing was conservative vs actual
  functional extents); adjudication baseline recorded (single
  miss = 0.7% model-inconsistent event; systematic class =
  REFUTED branch).  FG-P2 pre-launch prediction picture now
  complete: recall bar expected PASS, precision at eps=1/16
  expected PASS, stress-loss sets {1,4} at 1/8 and
  {1,4,20,29,30,23,27} at 1/4, P1-strict expected FIRE with
  corrected lemma visible, 2 sampler errata recorded.
35. [2026-11-20, item 35] exp-038b ETA sharpened (honest cost
  accounting; first-hand read of run_exp038.py's run_rung loop):
  per-iter transcript times are CUMULATIVE -> true deltas 681 s
  (iter 6), 808 s (iter 7), growth ~1.187x/iter; pts 571 +~50/iter
  -> the ITERATION cap (24) binds, not the 3000-pt cap (projected
  ~1421 pts at iter 24).  rand06 rung-2 alone: +3.8 h (flat) to
  +24.9 h (growth sustains); full run (28 nets x 2 rungs, ~24 nets
  remaining) honest range ~5 h to ~1.5+ days.  UNRESOLVED-CAP is a
  registered verdict; no correctness action needed; user may cap
  rand06 early + promote the queue with one line.  STATE.md dated
  addendum recorded.
36. [2026-11-20, item 36] exp-038b iter 8 landed: delta 852 s
  (growth 1.187 -> 1.055, slowing), ladder fails 49 -> 2 (rank 392,
  620 pts).  Rung-2 of rand06 near resolution — clean-ladder ->
  cell-wise path or INCONSISTENT plausibly within 1-3 more
  iterations (~15-45 min); the growth-sustains (+24.9 h) scenario
  now looks unlikely.  STATE ADDENDUM-2 recorded.
37. [2026-11-20, item 37] Pre-landing preparation arc (while
  exp-038b ran; ~1 h of gated time converted into record work):
  (a) queue-readiness manifest audits/queue-readiness-2026-11-20.md
  — all 11 frozen-queue launch artifacts verified present +
  syntax-OK first-hand; prereg paths pinned (H007-EXP043 and
  H010-EXP044 preregs live under FG/, not FH/); FC-P4 prereg
  second-hand label COLLIDES with frozen λ77 — new λ-number to be
  assigned at FC-P4 registration; witness-scan import mechanics
  pinned (run_exp038b.py __main__-guarded; patches must route
  through m38.r37/m38.cont or the fast check silently reverts);
  (b) results-layer TEMPLATE with a verified extraction recipe + 5
  blocking cross-checks; (c) first-epoch PREDICTION TABLE — b.txt's
  13 certificates net-attributed with exact localizations; b2's
  rand06 rung-2 iters 9-13 found BIT-IDENTICAL to b.txt (STATE
  ADDENDUM-4: iter-14 clean ladder -> cell-wise:False -> iter-15
  INCONSISTENT, 139w/3875 cert; ADDENDUM-3's cap-binds projection
  was wrong, kept per no-erase); iter-14 + cell-wise CONFIRMED
  mid-flight exactly as predicted (858/555/0; 507 cells, 435 bad);
  (d) λ74 GAP closed: FC-P3 names λ74 as exp-038's second hand but
  no unit existed — UNIT NINETY-NINE written + frozen pre-landing;
  launch prompts staged for all four post-landing audits
  (λ74/λ77/λ78/λ79); (e) §29 classical-prescription scan: the
  power-ideal/zonotopal line pinned as [C-29..C-31] (Holtz–Ron;
  Ardila–Postnikov Thm 4.18 subset-product spanning; de Concini–
  Procesi) — closes the FRONTIERS.md:327 citation gap; finding: no
  classical line-completion prescription with dual normals; l_S
  comparand handed to λ74.  Harness lesson recorded: pure
  monitoring turns trip the no-progress auto-pause; gated time
  must yield record work.

38. [2026-11-20, during rand06 iter-15 wait] λ74 toy-scale
  comparand baseline built while exp-038b's decisive iter-15
  solve ran (all probes sanctioned-light, exact Fractions,
  frozen fc1 machinery, nice 19; commits e41462f..dada13a):
  (a) grid-independence of the measured hinge-span ranks
  (stable 1/8 -> 1/32, 66k pts) — the hinge-vs-classical dim
  gaps are object-level; (b) two TOY LAWS on central n-line
  arrangements: dim(K=1 span) = n+3 (5 datapoints, n=2..6) and
  dim(K<=2 span) = 5n+3 for n>=3 (4 datapoints, n=3..6, n=2
  exceptional at 9) — every probe after part 4 was run as a
  REGISTERED PREDICTION and all hit exactly (n=5, n=6, generic
  n=4); (c) mechanism verified: K=1 span = {1,x,y,|l_i|}
  constructively (rank equality), pair marginal = exactly 4n
  greedy-measured — 5n+3 is fitted AND mechanism-verified; (d)
  genericity check: laws hold on a generic central arrangement
  (normals (2,1),(1,3),(3,2),(1,4)) — not a (1,k)-family
  artifact; (e) parallel-offset independence lemma (max(0,l),
  max(0,l-2) independent beyond affine) + honest
  self-correction: rule (b) drops same-line duplicates only,
  not parallel-offset pairs (my probe print was wrong; atom
  arithmetic 35 = 3+8+24 settles it); (f) structural contrast
  for the λ74 comparand: hinge spans grow LINEARLY in #lines
  at fixed grade vs classical l_S quadratic growth
  (C(n,2)+n+1). Baseline declared complete at part 9; filed as
  λ74 scratch input (audits/scratch-exp038-landing/
  l74-comparand-toy-probe-output.txt), no adjudication — that
  is λ74's job at landing.

39. [2026-11-20] TWO events this window-turn pair:
  (a) RAND06 COMPLETE: the b2 rung-2 certificate landed EXACTLY as
  predicted — 139 weights, 3875/3875 atoms, integral f = 1,
  verified=True; localization bit-identical to b.txt's.  8th banked
  certificate; the known-hard net resolves INCONSISTENT with
  direct verification (strictly better than the halted run's
  UNRESOLVED-CAP).  Deterministic-prefix argument confirmed
  end-to-end on the hardest net (iter-14 ladder, cell-wise:False,
  iter-15 INCONSISTENT, certificate — every line matching the
  b.txt-derived predictions).  Run proceeds to rand15 per the
  table.  (b) SIGN-DROP FINDING in the registered cell-wise
  machinery: exp-047's beyond-prereg restriction self-test caught
  r37._restrict_atom (exp-037:99-134, inherited by exp-038b's
  cellwise_verify_fast) building per-cell polynomials WITHOUT
  factor signs — true active value s*l, restricted as l.
  Impact assessed + closed first-hand: exp-037's two rescue
  proofs have all-positive-sign supports (deterministic replay of
  the exact registered path, clean_x = ladder x at :234; both
  pass 0-bad under BOTH conventions — rand13 35 cells, rand28 33)
  so their verdicts stand; exp-038b's certificates are dual-path
  direct-evaluation verified (convention-independent) and its
  cell-wise lines are diagnostics on already-invalid candidates.
  General hazard stands (false negatives/positives for
  negative-sign supports).  Fix: exp-047 _restrict_atom4 SIGNED,
  cross-validated per the frozen prereg gates (A: rand13 PASSES
  same 35 cells; B: perturbation FAILS; beyond-prereg S: all four
  kinds agree with direct evaluation; C: unsigned variant kept
  only as record).  Finding note: audits/
  FINDING-2026-11-20-restriction-sign-drop.md; λ77 staged prompt
  flagged (its degree-4 re-derivation must adversarially examine
  this).  exp-047 TODO now: secondary arm only.
