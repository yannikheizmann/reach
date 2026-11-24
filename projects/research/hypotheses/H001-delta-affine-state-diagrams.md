# H001 — Delta-affine state diagrams (DADD): exact layered ReLU networks as merged carried-state DAGs

Status: **in test — C1 (canonicity) now the central claim.** PR1/PR3 confirmed
(exp-002a); PR2 tested by exp-002b (2026-11-16): **C2 refuted in its strong
form at toy scale with a fully characterized mechanism** (dead-branch
confluence = 100% of exact merging, now verified on the full population by
M002 Lemma 5 + `verify_deadbranch_all.py`; no 6-digit approximate
redundancy); PR2c construction validated 24/24. See exp-002b/analysis.md and
P4 below. **P1–P4 now formally proved in M002, together with Lemma G1 (gauge
covariance), Lemma D1 (box-dead invariance) and — under general position —
Prop 8.2 (terminal states = the function's affine pieces: a parameterization-
independent fingerprint). exp-003 (2026-11-16): G1 confirmed 24/24, D1
confirmed 3/3, zero mismatches.** C1 supported on two proven equivalence
classes; the identifiability question (are there others?) is the open core.
Prior-art check: Fronts A/D done — nearest neighbors are TADS (DAG with
reduction laws, explicitly NO canonicity: "we cannot guarantee canonicity",
VERIFY-001 Claim 3) and the exact-tree line (Aytekin 2022, RENTT 2025, no
sharing). The canonicity gap is real and confirmed by the primary sources.

## Central insight
Pattern-region lists (pilot-001 / M001) represent the network exactly but can
be exponential in DEPTH. However, a partially-assigned activation pattern has
a *small* residual state: everything about the not-yet-tested units is
determined by an affine map ("carried state") from the input to the next
untested layer. Identical carried states can be merged losslessly, giving a
DAG whose size is governed by the number of *reachable states*, not by the
number of full patterns. Within a layer, tests are mutually independent, so
each state's gadget is a chain with additive rank-one edge weights.

## Definitions (fix: strictly-layered ReLU net, sizes d = w_0, w_1, ..., w_L)
- **Carried state at level l**: σ_l = (M_l, v_l), M_l ∈ R^{w_l×d}, v_l ∈ R^{w_l};
  the masked pre-activation forms of layer l: g_{l,·}(x) = M_l x + v_l.
  (σ_1 = (W_1, b_1) always.)
- **Transition**: for a full pattern s_l ∈ {0,1}^{w_l} of layer l:
  σ_{l+1} = (W_{l+1} diag(s_l) M_l, W_{l+1} diag(s_l) v_l + b_{l+1}).
- **Rank-one deltas**: σ_{l+1} = base + Σ_{j: s_l[j]=1} (ΔM_j, Δv_j), where
  base = (0, b_{l+1}), ΔM_j = W_{l+1}[:,j] ⊗ M_l[j,:], Δv_j = W_{l+1}[:,j] v_l[j].
- **DADD(N)**: the directed acyclic graph whose nodes are the *reachable*
  carried states σ_1, σ_2, ..., σ_L (deduplicated by exact equality), with
  edges σ_l → σ_{l+1} labeled by (pattern s_l) — equivalently expanded into
  per-unit test chains (test = row j of σ_l against 0; "active" edge carries
  (ΔM_j, Δv_j), "inactive" edge carries 0). Terminal σ_L composes with W_L to
  the output: f(x) = W_L diag(s_{L-1}) (M_{L-1} x + v_{L-1}) + b_L... (i.e.,
  the output affine map is the final carried state).
- **Size**: node count = Σ_l S_l where S_l = #reachable states at level l;
  test-chain cost per state = w_l binary tests; storage ≈ Σ_l S_l·(w_l(d+1) +
  w_l·w_{l+1}) numbers (states + deltas).

## Propositions (PROVED — full proofs in math/notes/M002, 2026-11-16)
- **P1 (state sufficiency).** The restriction of f_N to any set of inputs on
  which a prefix of patterns (layers < l) is fixed depends on that prefix
  only through σ_l. *Proof idea*: masked forms of layers ≥ l are functions of
  σ_l and the later patterns alone (induction via the transition formula). ∎
- **P2 (rank-one delta decomposition).** As above; immediate from
  diag(s) = Σ_j s_j e_j e_j^T and bilinearity. ∎
- **P3 (exactness).** DADD(N) represents f_N exactly: descending along the
  pattern of x accumulates the correct σ_l at every level (same induction as
  M001(a)); the tests are the true pre-activations. Evaluation cost equals a
  forward pass (the tests ARE the pre-activations; each active test adds one
  rank-one update to the carried state). ∎
- **P4 (dead-branch confluence; measured to be the ONLY merging at toy
  scale).** For the all-inactive pattern s = 0 of any level:
  transition(σ, 0) = (0, b_{l+1}), independent of σ. *Proof:* diag(0)
  annihilates M and v in the transition formula. ∎ Hence all states with a
  feasible all-dead continuation conflate at that branch; function-level
  reading: f ≡ b_out on the (possibly disconnected) union of last-layer-dead
  regions, which the DADD shares once where extraction trees duplicate the
  constant per dead region. Empirically (exp-002b, 24 nets): dead-branch
  confluence accounts for exactly 100% of observed exact merging
  (`states = joints − dead_joints + 1` holds on every level of every net).

## Conjectures (explicitly NOT proved)
- **C1 (canonicity modulo gauge) — CENTRAL OPEN CLAIM.** For fixed layer
  widths and unit order, two parameterizations of the same function f
  (within the same strictly-layered ReLU family) yield DADDs whose reachable
  states are related by the natural scaling/permutation gauge. Hence
  DADD-isomorphism (modulo gauge) is an exact function-equivalence
  certificate. Supporting structure: feasible-pattern structure is
  invariant under positive rescaling (λ>0 preserves pre-activation signs)
  and within-layer permutation; state values transform covariantly; merging
  is exact-equality so the quotient is well-defined modulo the gauge.
  Nearest prior structure TADS explicitly declines canonicity ("we cannot
  guarantee canonicity", VERIFY-001 Claim 3) — its reduction laws are
  semantic-equivalence checks, not a normal form; the gap is confirmed by
  the primary source.
  **Status after exp-003 + M002 (2026-11-16): supported on two proven
  equivalence classes.** G1 (gauge covariance: DADDs isomorphic, terminal
  state sets *exactly equal* across the gauge class) — proved (M002 §6),
  confirmed 24/24 exactly (exp-003). D1 (box-dead invariance: non-gauge
  same-function-on-box pairs leave levels ≥ 2 *literally identical*) —
  proved (M002 §7), confirmed 3/3 (exp-003), including 2 trained nets
  where training created box-dead units.
  Remaining risks (refined after exp-004, 2026-11-16 — all pre-registered
  predictions confirmed exactly):
  (i) ~~the same-function equivalence class may be larger than
  gauge ∪ box-dead~~ RESOLVED EMPIRICALLY in the shallow case: the
  documented non-identifiable pairs behave exactly as the DADD theory
  predicts — Ramakrishnan's σ(x)−σ(−x) twins (non-gauge, same function)
  correspond under the EXTENDED correspondence (σ, s) ↦ (−σ, 1−s)
  (terminal sets exactly equal; exp-004 T-pair), and duplicated-unit
  pairs break naive isomorphism only via degenerate-only terminal
  states, repaired by the degenerate quotient (exp-004 D-pair);
  (ii) ~~gauge-equivalent nets could have different *reachable* state
  sets~~ REMOVED — refuted by G1 + exp-003;
  (iii) degenerate (lower-dimensional) feasible pattern regions admit
  non-function-determined affine extensions (M002 Remark 8.1) — now
  INSTANTIATED exactly (exp-004 D-pair: netA 8 terminal states vs netB 4;
  the 4 extras are degenerate-only; quotient repairs). The general-
  position assumption (GP) or the quotient formulation both work.
  **Provable shadow established** (M002 Prop 8.2): under (GP), the
  terminal states of DADD(N) are exactly {f|_R : R a maximal linear region
  of f meeting B} — a pure function-level invariant of the network
  *function*, requiring no gauge quotient at all. **exp-004 upgrades
  this: the full-dim-witnessed terminal states are function-determined
  with NO conditions (GP only certifies absence of extra junk states);
  and the fingerprint is sound but not complete (f = |x₁| vs g = −|x₁|
  share the piece-map set).**
  **C1′ (refined central claim, shallow form — SUPERSEDED 2026-11-16,
  see the exp-006 reframe to C1″ at the end of this block):**
  same function on B ⟹ degenerate-quotiented box-DADDs isomorphic up to
  the correspondence group {gauge (G1) ∪ negation-complement (N1) ∪
  free-parameter moves (D1 box-dead, D1′ box-alive-output-dead)}.
  Supporting evidence: exp-003 (G1, D1), exp-004 (N1 + quotient, both
  exact). For the shallow case Ramakrishnan's classification
  (σ(x)−σ(−x) is essentially the only nontrivial symmetry beyond
  gauge/duplicates) makes C1′-shallow plausibly provable; for deep nets,
  intermediate states additionally need kink-propagation conditions
  (BBM P.c-type) — the open frontier. **M003 written (2026-11-16):
  T-FP proved (unconditional fingerprint, sound-not-complete with the
  |x₁| bound), N1 (iff), DUPE, D1′, D1″, KM lemmas proved, C1′
  formulated at two levels (Level 1 fingerprint proved; Level 2
  joint-labeled correspondence = precisely-stated open formulation
  problem). All lemmas mechanically verified: exp-003, exp-004, exp-005
   — every pre-registered prediction confirmed exactly. VERIFY-003 done
   firsthand: Ramakrishnan Thm 1–4 + ∼ generators verified verbatim —
   the GLOBAL shallow same-function relation is completely classified
   by {gauge, duplicate-merging, output-dead row freedom, constant
   absorption} ∪ {σ(x)−σ(−x)} = exactly our {G1, DUPE, KM, CA, N1′}.
   C1′-shallow-global was THEOREM-GRADE on the ∼-part and on pure
   negation pairs; the proposed bridge to the full theorem — the
   FACTORING LEMMA (case-2 difference-nets ⟹ direct-move connectivity)
   — is now REFUTED (exp-006, 2026-11-16, ALL 7 pre-registered
   predictions confirmed exactly): the E-pair θ₁/θ₂ (both compute
   x₁+σ(x₂), same width 3) is move-DISCONNECTED at fixed width —
   orbit(θ₁) under {G1, DUPE, KM, CA, N1′} equals its gauge orbit
   (direction-rigidity: v_i a_i ∈ {(1,0),(1,0),(0,1)} admits no
   nonempty zero-sum subset, no dupe pairs, no dead rows; M003 Thm 4.3)
   — yet the pair is QDADD-isomorphic with terminal sets exactly equal
   (FP = {((1,1),0), ((1,0),0)}; naive terminal sets differ via
   degenerate-only junk). REFRAME: C1″ (direct abstract-graph
   canonicity) — same function on B ⟹ QDADDs isomorphic as abstract
   level-graded graphs with terminal values exactly equal.
   **C1″-shallow is a THEOREM (M003 Thm 4.2: shallow QDADD =
   single-source star onto FP; T-FP corollary; the E-pair is the
   demonstrative instance).** C1″-deep (intermediate states under
   kink-propagation conditions — external shape confirmed firsthand:
   Grillo–Montúfar cancellation-free/LRA regime) is the open frontier;
   box-completeness of the move list: RESOLVED (exp-011 + M004 §5
   Thm 3): M = {G1, DUPE, KM±, D1±, RAₖ, OR} is COMPLETE for
   same-function-on-B at all widths (OR = orientation flip with
   affine-channel compensation; RAₖ = affine re-anchoring; CA,
   N1′, D1′ subsumed); explicit verified chains to the canonical
   and minimized forms for every grid net + hand instances; the
   E-pair is a 9-move box-chain (rigidity Thm 4.3 was a
   fixed-width-3 global-soundness fact — both truths stand).**
   **exp-007 (2026-11-16, all pre-registered predictions confirmed,
   exact; one recorded P-B5 naive-junk miss): UNCONDITIONAL C1″-deep
   is REFUTED** (M003 Example 4.5): the swallowed-kink family — three
   [2,2,3,1] nets, ALL computing σ(x₂) globally, with a
   duplicate-level-2-row output cancellation making the u₁ = x₁+δ form
   free — has level-2 state counts 4/4/2 (all full-dim) as the
   swallowed hyperplane sits inside B (δ = 0, ½) vs outside (δ = 5,
   forced bit, level-1 patterns 4→2). Same function, non-isomorphic
   QDADDs at depth; the in-box control (δ=0 vs δ=½: state keys biject,
   full-dim path sets equal 13=13) isolates the mechanism as the
   BOX-REGIME change, not the kink move. Corollaries: (i) T-FP is
   depth-unconditional (all three fingerprints equal the shallow
   reference FP of σ(x₂)) — the TERMINAL level is the function-canonical
   object at every depth; (ii) intermediate levels are
   move-class-canonical (the parameterization's internal computation:
   N1-at-depth closes level-by-level, exp-007 Part A, 7/7) but NOT
   function-canonical — the DADD's two-level semantics; (iii) naive
   terminal junk is parameterization-unstable at depth (±½ constants in
   the δ=½ junk; the δ=5 naive set equals its fingerprint exactly) —
   the full-dim quotient is necessary. Refined frontier:
   C1″-deep-cond (kink-visibility conditions are load-bearing, not
   decoration — they exclude the Example 4.5 mechanism a priori).
   Part D scale self-check: 2013 verified same-function-on-B width-2
   pairs, 0 fingerprint violations (T-FP machinery sound at scale),
   28/28 naive differences degenerate-only, 3568 FP-equal
   cross-function pairs (the soundness bound is common).
   **CONDITIONAL DEEP CANONICITY PROVED (same session, exp-008 +
   M003 Lemma 4.6 + Corollaries 4.7/4.8):** the bridge lemma —
   BBM-Def-3 gauge elements (permutations + STRICTLY POSITIVE
   rescalings; negations are NOT ReLU gauge) leave the deep QDADD
   invariant with levels above the gauged one LITERALLY EQUAL
   (interface computation W′·diag(φ(s))·M′ = W·diag(s)·M: λ cancels,
   φ un-permutes) — composed with BBM Thm 7 (conditions P, box-□)
   and GM Thms 4.10/4.13 (identifiable open set per architecture):
   C1″-deep-P and C1″-deep-generic. Coherent with the refutation
   (M003 Remark 4.9): Ex 4.5 violates P.a/P.c/cancellation-freeness —
   the conditions excise exactly the counterexample stratum.
   Mechanical instance exp-008: ALL predictions (level-2 keys
   literally equal 7=7 under a level-1 gauge; renamed under a
   level-2 gauge; 14=14 full patterns; terminals 10=10=10 including
   junk; fingerprints equal; first run's malformed net literal caught
   by the pre-registered P-1 check). **exp-009 (2026-11-16, 7/7 core
   predictions, exact, one naive-size miss recorded): the
   weakest-condition probe RESOLVED in its testable form (M003
   Remark 4.10).** The w-family N(w,δ) (u₁ = w·x₁+δ, the exp-007
   family generalized) shows: (a) the BBM/GM conditions are NOT
   necessary — N(1,0)/N(2,0)/N(−1,0) correspond index-wise
   (13=13=13 full-dim paths) entirely outside the identifiable
   strata; the non-generic stratum is heterogeneous (N(1,0) vs
   N(1,5) fails, N(1,0) vs N(2,0) holds, all in the fiber of
   σ(x₂)); (b) unit-level regime-preservation is REFUTED as the
   right weakening — N(1,5) vs N(2,5): identical unit-level
   box-regimes, non-isomorphic QDADDs; the operative geometry is
   the level-2 MASKED joint {wx₁−x₂+5 ≥ 0}, clipping {x₂≥0}∩B iff
   |w| > 3/2 (exact threshold; degenerate corner-touch at |w|=3/2);
   (c) ≥ 3 pairwise-non-isomorphic QDADD classes in one function
   fiber with one fingerprint — the deep QDADD refines the function
   quantitatively. Remaining open: a positive JOINT-level
   (masked-form) condition for the non-generic stratum.
   **exp-011 + M004 §5 (2026-11-16): box-completeness settled at
   the shallow end — the move set completed (OR orientation-flip
   with affine-channel compensation; RAₖ affine re-anchoring) and
   PROVED complete for same-function-on-B at all widths; the E-pair
   is a 9-move box-chain (rigidity Thm 4.3 was fixed-width-3,
   global-soundness — both truths stand).**
   **exp-012 + M005 (2026-11-16, ALL predictions confirmed, ZERO
   misses — the first fully-clean pre-registration): the
   joint-level condition ANSWERED at family scale and made
   quantitative.** The (w,δ) QDADD PHASE DIAGRAM over the whole
   plane: the w-family computes σ(x₂) EVERYWHERE yet realizes
   EXACTLY 5 QDADD classes with explicit algebraic walls (|δ|=2|w|,
   δ=2+2|w|; the silent side δ≤−2|w| is uniform — masked rows
   forget (w,δ) at s₁=0; the origin is its own class: u₁≡0
   double-cover, 18 FD paths); correspondence = same cell
   (grade-profile equality, M005 Prop 2 — the operative condition,
   now stated precisely and verified: 187/187 map, 120 within-class
   index-wise pairs incl. cross-mechanism N(0,1) ≅ N(2,5);
   signature determines class). Corollary: NO function-level data
   determines the deep QDADD class (one function, one fingerprint,
   5 classes) — at depth the function determines only the
   fingerprint (T-FP); the class is a parameter-level CONSTRUCTIBLE
   observable. C1″'s remaining content at depth: choose a
   constructible section of the class map (canonicity as section
   choice, not function-level form). Honest flags: pre-run w=0
   erratum recorded in the README (surviving s₁δ bias); Prop 2's
   permutation-matching generality untested; single-family evidence
   for the constructibility principle.
   **exp-010 + M004 (2026-11-16): the parameter-level complement
   at the shallow end.** The canonical PWL decomposition on B
   (key ⟺ function, grid-verified both directions) + the exact
   minimal-width theorem give shallow nets a FUNCTION-DETERMINED
   canonical parameter form — with the E-pair (H001's C1′-killer
   specimen) canonicalizing identically. So: shallow — canonical
   parameters EXIST (M004); deep — they do not (Ex 4.5 +
   exp-009's ≥ 3 QDADD classes in one fiber). C1″'s two-level
   semantics is the deep shadow of this asymmetry; the DADD
   program measures a given architecture's distance from the
   shallow ideal. (One pre-registered lemma refuted and corrected
   mid-run — λ<0 affine remainders — recorded in M004 §2.)
- **C2 (trained-state sparsity / compression via merging): refuted at toy
  scale in its strong form (2026-11-16, exp-002b).** Random nets: merge
  ratio exactly 1.000 (exp-002a, PR1). Trained nets: exact merging exists
  (merge ratios down to 0.65 at deeper levels; always < random at same
  architecture) but is *entirely* dead-branch confluence (P4) — structurally
  capped at one confluence point per layer plus the forced dead chain; and
  there is NO approximate (6-significant-digit) redundancy either
  (approx/exact = 1.000 on all 54 level-reports). Consequence: DADD is not a
  storage/compute win at this scale; its residual value is the canonical
  function-level structure (C1) plus the shared dead-branch semantics.
  Larger-scale/other-architecture compression questions stay open but the
  burden of proof now sits with the claim.

## Pre-registered predictions (stated 2026-11-16, before measurement)
- PR1: On pilot-001's random tiny nets, S_l will be large (close to the
  number of feasible prefixes), i.e. merging saves little — random nets are
  near worst-case. **Outcome: CONFIRMED exactly (S_2/F_1 = 1.000 on all
  configs, exp-002a).**
- PR2: On small *trained* nets (exp-002b), S_l will be orders of magnitude
  below the prefix-pattern count; distinct output affine maps ≪ feasible
  full patterns. **Outcome: REFUTED in strong form, mechanism fully
  characterized — merging is real but modest and 100% dead-branch
  confluence (P4); no approximate redundancy at 6 digits. See
  exp-002b/analysis.md.**
- PR3: Region/affine-map counts computed by DP over the DADD match
  pilot-001-style brute enumeration on the toy nets (validation of P1–P3).
  **Outcome: CONFIRMED 24/24 (exp-002b `PR2c` checks all true).**

## What would refute / weaken H001 (status after exp-002a/b)
- ~~S_l exponential in depth even for trained nets~~ → **realized in weak
  form**: no exponential *sharing* exists at toy scale (C2 refuted); the DADD
  degenerates toward the pattern tree except for dead-branch confluence.
  H001's compression story is dead at this scale; recorded as negative
  result. What remains live:
- **C1 (canonicity) is now the load-bearing claim.** It dies if the gauge is
  unmanageable (larger than rescaling/permutation in an essential way) or if
  gauge-equivalent nets yield non-isomorphic DADDs. exp-003 + proof attempt
  decide this.
- Prior art: checked (Fronts A/D + VERIFY-001). No prior structure provides
  a canonical merged form for continuous-input PWL functions; TADS has
  reduction laws but explicitly no canonicity; exact-extraction line is
  trees-only. P1–P4 are not stated as a named structure anywhere we found —
  but P1/P3 overlap in content with Aytekin's effective-matrix construction
  (he proves tree correctness; the layer-boundary state dedup and P4 are
  ours).

## What follows if C1 succeeds
- Interpretability: reachable states = "operating modes"; the dead-branch
  terminal is the shared "default output" b_out on all dead regions — a
  function-level invariant trees cannot express compactly; per-region
  semantics via rank-one attribution.
- Computation: exact function queries (equivalence checking by DADD
  isomorphism modulo gauge, region counting by DP over the DAG — polynomial
  in the DADD size, which is polynomial for fixed input dimension) without
  touching parameters. Note the hardness wall (Front D / VERIFY-001):
  equivalence is coNP-complete and region counting #P-hard in general
  (variable d), so any general canonicity result must be consistent with
  those bounds — the DADD for fixed d is exactly the regime where they do
  not bite.
- Storage: no raw parameter win (C2 refuted); the value is canonical
  function-level structure; ties into E4.

## Nearest prior work (updated 2026-11-16 from Front A litnotes; audit of
TADS/Aytekin details under verification — VERIFY-001)
- **Aytekin 2022 (arXiv:2210.05189)**: exact oblique-split TREES via per-path
  effective matrices — our carried state σ_l is exactly the layer-boundary
  deduplication of his per-path matrices; he keeps a tree (2^N pre-pruning),
  we merge equal states into a DAG and add edge-local rank-one deltas.
- **RENTT (2025, arXiv:2511.09299)**: exact trees, general architectures,
  efficient construction; still trees, no sharing/canonicity; pivots to
  feature importance for interpretability.
- **TADS (Schlüter et al., STTT 2023, arXiv:2301.08013)**: semantically
  equivalent typed affine decision structures from symbolic execution;
  **audit complete (VERIFY-001, Claim 3): TADS are DAGs (Def 3.4) with
  semantic + vacuity reduction laws but EXPLICITLY no canonicity ("we
  cannot guarantee canonicity"); exponential worst case, size linear in
  region complexity; "typed" = (n,m) dimension-type discipline on affine
  functions.** This is the nearest prior structure; H001 differs by:
  layer-boundary state merging via the carried-state theorem (P1) with
  exact-equality certificates, the rank-one delta encoding (P2), the
  dead-branch confluence law (P4), measured merge rates, and the C1
  canonicity program.
- **Shi et al. KR 2020**: BNN→OBDD/SDD; per-neuron cost 2^{n/2} — evidence
  that naive diagram encodings of neurons blow up; our level-wise
  construction avoids per-neuron diagrams entirely.
- **Ye-Say-Sanner 2018 (XADD, §4.3)**: ReLU nets as XADD case structures for
  optimization — ad-hoc, no canonicity/size theory.
- **SyReNN (2019)**: exact per-input-region partition; recomputed per query
  (per-query, not per-network).
- **Hardness context**: region counting #P-hard (claimed even at depth 1;
  scope under verification); Hanin-Rolnick: trained/initialized nets realize
  ≪2^N patterns (~#neurons-scaled; NeurIPS 2019 bound (neurons)^d average at
  init). Together they suggest: exact compile-once representations are
  feasible precisely when realized structure is small (trained, low-d), and
  size certification cannot rely on global enumeration.

## Cheapest informative test (exp-002, designed; run after pilot-001)
Extend pilot-001's enumeration: for each feasible full pattern, compute the
layer-wise carried states σ_l and count DISTINCT states per level (exact
Fractions). Report S_l vs prefix-pattern count, per config. Later: train tiny
nets (numpy SGD) on small synthetic data and repeat (exp-002b).
