# λ148 (unit 164) — C-2 FUNC-STREAM lane (wave-8 register, conservative #2, adjudicated FIRE): the κ_v-reduced canonical stream — value-minimal substrate (storage AND compile) or the minimality boundary

- **Status**: PREREGISTRATION SKELETON — committed FIRST per the write-first
  mandate, BEFORE any implementation or run. Bars frozen at THIS commit.
- **Fired**: 2026-11-22 (early hours), by the orchestrator (λ143 wave-8
  register §C-2, adjudicated FIRE at the register's own adjudication; firing
  recorded at 4bb8d55). Lane λ148 / unit 164; the wave-8 register's C-2
  FUNC-STREAM lane. Register adjudication d2d0630 cited by the firing
  prompt; the λ143 register read IN FULL this lane (§C-2 verbatim below).
- **Results status**: PROVISIONAL (§28 two-hands regime) until the
  orchestrator's first-hand adjudication.
- **Mode**: minutes-scale compute lane (≤ 10 CPU-min ceiling, nice 19;
  ps-audited at lane start: no heavy python jobs in flight on this host —
  the exp-045 heavy run coexists per policy).
- **Scope of writes**: `audits/lambda148-func-stream/` ONLY (+ the
  CRITIC-PROTOCOL tail registration at lane close, own labels λ148/unit 164,
  stale NEXT FREE marker NOT consumed; the λ107..λ136 bulk-backfill debt
  stays noted). READ-ONLY everywhere else. verify-output.txt and all other
  lanes' untracked files are NOT mine. Targeted `git add` only; every
  commit pushed.

## 0. THE MANDATORY GATE — DISCHARGED FIRST-HAND (at the head, before any novelty-bearing prose)

**arXiv:2607.21651 (v1 22 Jul 2026; v2 1 Sep 2026, read), "Shallower ReLU
Network Representations via Exact Linear Algebra" — Rueß, Averkov, Brunck,
Grillo, Hertrich, Loho, Stade, Stargalla, Sun, Winter.** Full text read
first-hand this lane (abstract; §1 Introduction incl. §1.1–1.3; §2 symmetry
reduction to the sorted cone; §3 the exact search incl. §3.1–3.4 and Table 3;
§4 structured substitution + Theorem 4.1; §5 Conclusion and Open Problems;
the Reproducibility Statement; the reference list in full; Appendices A
(signed Minkowski identities), B (B.1 the necessary k lower bound, B.2
nestedness), C (width of the construction)).

**ITS object.** The DEPTH required by ReLU networks (unrestricted width) to
exactly represent continuous piecewise-linear functions, reduced via
Wang–Sun to the maximum functions max_n. Theorem 1.1: max_n is exactly
representable with TWO hidden layers for every 3 ≤ n ≤ 12 (previously n ≤ 5,
Bakaev et al. STOC'26), with rational weights. Corollary 1.2:
⌈log_6(n/2)⌉+1 hidden layers for max_n; Corollary 1.3: every CPWL function
on ℝ^d admits at most ⌈log_6((d+1)/2)⌉+1 hidden layers (two hidden layers
for d ≤ 11). The method: fix a finite candidate family (two-hidden-layer
rank-2 maxout blocks whose first layer computes pairwise maxima), impose
permutation symmetry (Prop. 2.1: check equality on the sorted cone),
expand to a finite linear system over ℚ (cancel the ReLU terms; match the
linear part), solve exactly, verify by an independent exact-arithmetic
verifier (certificates on GitHub).

**What it claims.** (i) Depth/arity records (Table 1: max_12 at depth 2,
max_72 at 3, max_432 at 4); (ii) a rational-vs-decimal-fraction weight-class
SEPARATION for depth (Cor. 3.3: for 10 ≤ n ≤ 12 rational weights suffice
with two hidden layers where decimal-fraction weights do not); (iii) within
their ansatz, a necessary lower bound k ≥ ⌊(n−1)/2⌋ (Cor. B.2, a polyhedral
dimension obstruction); (iv) Conjecture 1.4: two hidden layers suffice for
all of CPWL_d in every dimension — the depth-universality open problem.

**The δ-facts line, drawn precisely (first-hand).**
1. **CONFIRMED: a different minimality axis.** Their axis is DEPTH (hidden
   layers) at unrestricted width, with arity as the depth-equivalent; width
   is explicitly NOT optimized (Appendix C: the symmetrized realization
   has quadratic first-layer width and worst-case FACTORIAL second-layer
   width — "designed for a tractable search … width is not optimized").
   Nothing in the paper measures stored bytes, serialization cost, or
   per-query evaluation ops. No byte census, no op census.
2. **CONFIRMED: no stream-content question.** The paper never asks which
   hyperplanes a stored canonical representation must carry; no notion of
   non-functional walls, zero-jump lines, value-load-bearing storage, or
   substrate reduction. Their line/kink objects (braid arrangement, sorted
   cone, breakpoint compatibility in the cited lineage) are inputs to depth
   arguments, never stored-representation content.
3. **CONFIRMED: no cohort census.** No frozen corpus of nets, no per-net
   measurement over a cohort, no validation join. Their computation is a
   certificate search for ONE symmetric function family (max_n), verified
   per-identity by exact rational arithmetic.
4. **The genre IS live and adjacent — recorded as the honest positive.**
   Their central methodological move — "replace a direct nonlinear search
   over network parameters by exact linear algebra" over ℚ — is the same
   genre as this programme's λ112 exact overdetermined Kahlert–Chua solve;
   and their building block (max of affine forms; rank-2 maxout blocks,
   Lemma 1.5-convertible to ReLU layers) is formally kin to the λ103 SC1
   flat generators max(0, εᵢℓᵢ, εⱼℓⱼ) (rank-3 maxout of affine forms). A
   dated kinship credit: the flat-generator side of the FING-SC1 form is a
   fixed-arity instance of the max-of-affine-forms family their paper
   composes at depth; the questions (their depth vs our stored-substrate
   content) are orthogonal.
5. **Cor. 3.3 nuance (recorded):** their rational-vs-decimal depth
   separation is an exact-arithmetic-CLASS sensitivity datum in their axis
   — thematically adjacent to this lane's byte-cost questions (encoding
   class matters to representation cost), never a storage/eval claim.

**STOP condition: does NOT fire.** The register's stated stakes (λ143 §C-2
item 4: "exact-over-Q representation constructions (depth for max); a
different minimality axis (depth/arity); no stream-content question, no
cohort census — but the exact-arithmetic representation genre is live and
adjacent") are verified first-hand, not contradicted. λ148 proceeds to its
frozen bars directly. (The other two register novelty credits — 2108.05643
minimal-NEURON representations: parameter-count minimality, never
stored-substrate/byte/op minimality; and the polytope H-representation
redundancy-removal line: LP-per-hyperplane, float-side, per region — are
carried unchanged from the register and engaged in the results layer.)

## 1. THE OBJECT (transcribed from the λ143 register §C-2 item 1, verbatim)

**FING-SC1′(N) := the FING-SC1 byte stream with its stored wall LINES
reduced to the FUNCTIONAL walls** (per-wall zero-jump status decided exactly
— the λ134 κ_v machinery / the frozen census per-wall functional flags; the
stream's own zero-HINGE coefficients as the form-side cross-check), with
the HINGES block reduced accordingly and the FLAT structure recomputed over
the reduced line set under the λ103 SC1 convention (the k=3 canonical
stratum; the declared star convention at k ≥ 4). Claims: (i) STORAGE —
bytes_SC1′ < bytes_SC1 (the 21%-of-region win shrinks further if the
non-functional lines carry a real byte fraction); (ii) COMPILE — the
derived point-location structure over the reduced arrangement is COARSER
(fewer subdivision lines → fewer cells), so ops″ and the derive cost and
Q*″ all drop — possibly RECOVERING λ115's frozen S column (closing λ135's
1.21× gap at the source) or beating it; (iii) the MINIMALITY BOUNDARY — if
the value kill-bar fires, the canonical form's non-functional stored
content is VALUE-LOAD-BEARING (a structural datum: the K-C form needs its
zero-jump lines, e.g. for concurrence/flat structure). SCOPE: the frozen 28
LCG primaries (both routes to the functional flags declared: the census
join if the primaries are in the census universe, else the λ134 machinery
run directly — seconds); exact op/byte counts; 2D.

**DATED CONTEXT UPDATE (binding, from the orchestrator, carried):** the
register's grounding line "λ141 + λ142 (unadjudicated, flagged)" is
SUPERSEDED — λ141 is ADJUDICATED (a35301f: the n_functional cliff;
non-singleton mass 0.9840 at nf=0 → EXACTLY 0 at nf≥4, all 7 big classes
100% DEGENERATE) and λ142 is ADJUDICATED (9400071: the live-side closure
CONFIRMED at byte level — NO cross-net storage win at any pointer cost,
P* = −450 exact, S2 0.966). The negative-results bar is therefore STANDING,
not provisional: **no corpus-level claim anywhere; the storage claim is
strictly per-net, the only live route.**

## 2. Mechanism (grounded; register §C-2 item 2, carried)

λ112: the stream stores ALL certified walls and full coefficient vectors
INCLUDING measured zero hinges (rand02: 7 walls, hinges (−3/4, −1/8, **0,
0**, −11/24, −3/4, −3/4)) — supp < n_walls is real and frozen; the
adjudication's first-hand anchor re-pulled this lane: **48/154 zero-hinge
coefficients across the 28 primaries; 154 total walls; 56 flats (all k=3)**
— verified first-hand from results-l112.json this session. λ135:
BAR-STREAM-INSUFFICIENT 28/28 — the derived arrangement is a FINER
INCOMPARABLE subdivision (6–22 vs 6–10 cells) precisely because the stream
stores all kink walls incl. zero-hinges, and the derived structure is
uniformly 1.21× dearer than the frozen S (S′/S 1.0063–1.4769, mean 1.2085).
λ134: the per-wall functional decision is EXACT and parameter-side
(8,821/8,821 agreement with the census, ~1/70 the cost; direct-route
f-evaluation audit 856/856). λ141 (a35301f) + λ142 (9400071), both now
ADJUDICATED: the live-side corpus dedup is measured-closed — per-net
representation minimality is the ONLY live storage route. The mechanism is
a pure join + re-derivation; the open question is whether the zero-jump
lines are inert in BOTH axes or load-bearing (the concurrence structure of
non-functional lines could be required by the flat generators — genuinely
unmeasured).

## 3. THE FROZEN BARS (transcribed VERBATIM from the λ143 register §C-2
item 3; four-way, all registrable; thresholds frozen at THIS commit; read
exactly as written, no bar-shopping)

- **BAR-REDUCE-WIN**: G1 clean AND bytes_SC1′ < bytes_SC1 on ≥ 8/28 AND
  ops″ < ops′ on ≥ 20/28 — the both-axes winner improves on both axes by
  substrate reduction.
- **BAR-RECOVERS-S** (secondary, non-gating): ops″ ≤ the frozen λ115 S
  column on ≥ 20/28 — the λ135 stream-insufficiency caveat dissolves at the
  source (the S column was a functional-walls-only object all along).
- **BAR-MINIMAL-ALREADY**: G1 clean AND bytes_SC1′ = bytes_SC1 AND ops″ =
  ops′ on ≥ 20/28 — the non-functional content is inert in both axes (the
  canonical form was already value-minimal; the 1.21× gap is NOT a
  line-count effect — an honest refutation of the reduction mechanism).
- **BAR-VALUE-KILL**: G1 fails on ≥ 1 net — the stream's non-functional
  stored content is VALUE-LOAD-BEARING: the Kahlert–Chua form requires
  zero-jump walls for its flat/concurrence structure (the minimality
  boundary of the canonical representation, measured; the most
  mathematically interesting branch).

All four outcomes registrable; the probe is decisive in every branch. The
comparators (frozen, joined not recomputed): bytes_SC1, bytes_region from
results-l112.json; ops′ = the λ135 mean_S_derived column and derive/Q*′
columns from results-l135.json (exact Fractions); the frozen λ115 S column
= mean_S_frozen_exact (recomputed exactly from the frozen perq_ops, the
λ135 convention — never the float strings).

## 4. FALSIFIERS (frozen, transcribed verbatim from the register)

- **F1** a G1 failure traceable to a mis-joined functional flag (machinery
  defect — recompute by the direct route, never bar-shop).
- **F2** flat-derivation divergence between full and reduced streams not
  explained by line removal (definitional pin failure — descope honestly).
- **F3** dual-counter disagreement (abort).

## 5. THE SEED PROBE — L0/L1/L2 OPERATIONALIZATION (pre-committed BEFORE
any run; ≤ 10 CPU-min ceiling, nice 19)

### 5.0 The functional-flag ROUTE (decided first-hand at skeleton time)

**The primaries are NOT in the census universe — the λ134 machinery runs
DIRECTLY.** First-hand evidence (this session): the census universe is the
8,821-net clean built denominator of the exp-039 corpus (census records
keyed by corpus net ids, params stored per record); the 28 primaries are the
exp-038 LCG cohort (run_fc1.random_net(k), W1 = [[1,0],[0,1]] FIXED for
every primary); a first-hand scan of all 8,821 clean census records finds
**0 with identity W1** — no primary can be a census record. Route B of the
register's declaration ("else the λ134 machinery run directly — seconds")
is therefore THE route. The frozen census per-wall functional flags are
used ONLY as the census-side L0 cross-check semantics ([−4,4]² box, the
λ134 frozen M_BOX), never as the reduction's decision rule.

### 5.1 The box-scope ruling for the reduction's functional decision (the
definitional pin, pre-committed)

The κ_v machinery's frozen semantics decides functionality per wall by
exact 1D jump analysis along the wall's box-clipped segment (cut at
crossings with the other on-box inventory lines; jump decided at each
subsegment's interior midpoint; functional ⟺ ∃ subsegment with nonzero
two-sided gradient jump). The λ134 frozen box is the census box [−4,4]²;
the STREAM's domain is the certified box [−M,M]² (M = 47/3 … 595/2 on this
cohort, all ⊇ [−4,4]²). **PRE-COMMITTED RULE: a stream wall is REMOVED iff
the κ_v jump analysis on the CERTIFIED box [−M,M]² finds zero jump on every
subsegment** — the machinery's construction verbatim with the box parameter
set to the stream's own certified box (the box is a parameter of
seg_of_line; the inventory, dedup, cuts, midpoint decisions are unchanged).
Rationale (declared, not bar-relevant): the representation the reduced
stream must reproduce is f on ITS OWN domain; removing a wall that carries
a jump anywhere on the certified box would break value-sufficiency there by
construction, and the G1 fresh grids (below) cover the full certified box
and would catch it as a VALUE-KILL mis-attributed to the reduction rule.
The census-box [−4,4]² flags are computed and reported as the census-side
column; certified-vs-census-box flag disagreements are their own recorded
datum (expected mechanism: kinks living outside [−4,4]² but inside the
certified box — the two boxes are different objects, both reported).

### 5.2 L0 (seconds): the zero-hinge⟷non-functional cross-check + the
direct-route certification of every flag

Per net: κ_v census on the certified box AND on [−4,4]²; every stream wall
normalized to the λ134 primitive line key and looked up (a stream wall
absent from the κ_v candidate inventory is an F2-class machinery event,
recorded — the λ134 full-coverage precedent says it cannot happen). Per
wall recorded: the stream hinge γ_w (frozen λ112 coefficient), the
certified-box flag, the census-box flag, the wall's flat-entry roles (which
stored flat entries contain its index), and the direct-route jump audit:
**the λ134 F1 direct exact f-evaluation test (direct_jump — pure
parameter-side f at ε-offsets with exact no-line-crossing verification) at
EVERY subsegment midpoint of every stream wall, both box scopes** — the
reduction's flags are direct-route-certified BEFORE any reduction (this
pre-empts F1 by construction; a post-reduction G1 failure is a genuine
value datum unless a re-run of the direct route disagrees, which is then an
F1 event: recompute, record, never bar-shop). The cross-check datum: the
zero-hinge set vs the non-functional set per net, both directions of
disagreement enumerated per wall (the form-side and census-side notions of
"inactive wall" are different objects, both reported; disagreements
involving flat entries are flagged with the entry).

### 5.3 L1 (seconds): re-serialize the 28 reduced streams

Per net: kept lines = the certified-box-functional stream walls, in the
frozen stream order (indices renumbered 0..n′−1). FLATS recomputed over the
reduced line set by the λ112 enumeration VERBATIM (in-box concurrences of
≥3 kept lines; sorted (x_F,y_F)-then-indices); generators per the frozen
λ103 SC1 rule (strict valid-max first, rescaled fallback flagged,
determinism check per flat); **F2 operationalized: the reduced flat set
must be EXACTLY the full-stream flats whose line sets survive — line
removal can only LOSE concurrences, never create them; any NEW concurrence
in the reduced enumeration = F2 (definitional pin failure — descope
honestly)**. dim law asserted: dim S(reduced arrangement, certified box) ==
3 + n′ + Σδ′ (the classical K-C count, per net). Coefficients by the λ112
exact overdetermined solve (cell_constraint_pts of the REDUCED arrangement
on the certified box; f = the machinery forward pass net_eval — the ground
truth): affine′, hinges′ (kept walls), betas′. **A solve inconsistency, a
rank failure, or an 81-point fresh-sweep mismatch (λ112 V2c convention) =
the reduced basis cannot represent f = the VALUE-KILL branch (route A),
recorded per net with the removed walls and dropped flats identified.**
Serialize ser1 + ser2 (both λ112 serializers — F3 applies to bytes too);
the reduced stream string parsed back through the λ135 D1 asserts
(concurrency, distinctness, k<4). bytes_SC1′ recorded; the byte table
bytes_SC1′ vs bytes_SC1 vs bytes_region. Per-net datum: coefficient
stability (kept hinges′/betas′ vs the full stream's, string-exact or not).
Self-check: a net with NO removed wall must serialize BYTE-IDENTICAL to the
full stream (same solve ⇒ same coefficients ⇒ same string) — asserted.

### 5.4 L2 (seconds): recompile the point-location structure from each
reduced stream + the G1 kill-bar

Per net: the λ135 derive path D1–D7 VERBATIM on the REDUCED serialized
stream (parse_stream → reconstruct_gens → make_f_stream → cells_of →
fit_terms with the cellwise-affinity verification → build_structure impl A
→ eval_S), plus the CF derive-cost pass (derive″ ops with the D2/D4/D5/D6
phase decomposition; the CF structure must equal the plain one — F3).
Ops counted under the frozen λ115 convention (1 unit per exact rational
mul/add/cmp; site counters + the CF arithmetic wrapper must agree per
query — F3; divs tallied separately). Query sets: the FROZEN λ135 query
sets (make_queries on the rederived λ115 cells, seed 20261121; R2-anchored —
q_counts/n_query must reproduce the frozen values) PLUS the declared FRESH
EXACT GRIDS (pre-committed):
- **FG1**: the λ112-style 9×9 M-scaled sweep (81 points; the λ135 G0
  convention).
- **FG2**: a 17×17 M-scaled sweep (289 points).
- **FG3**: adversarial near-wall points — BOTH sides of EVERY stream line
  (kept AND removed) at every box-clipped subsegment midpoint (cut at
  crossings with all other stream lines), offset along the line normal by
  δ = (a,b)/(1000·(a²+b²)) (the exact rational 1/1000-scale normal offset);
  this targets exactly the removed lines' neighborhoods (the kill locus).

**G1 kill-bar**: reduced-stream derived-structure evaluation ==
reps.net_eval (the machinery forward pass) on the FULL frozen Q(net) + FG1
+ FG2 + FG3 of every net, 0 mismatches tolerated (eval_D also verified ==
net_eval as the ground-truth control). ANY mismatch on ANY net =
**BAR-VALUE-KILL** (route B), reported per net with the wall(s) identified
(the removed walls whose FG3 neighborhoods mismatch + the dropped flats).
Red/green validator sensitivity per net (one affine term corrupted must
produce ≥ 1 mismatch — else RUN-INVALID). The ops″/cells″/slabs″/Σseps″/
derive″/Q*″ table recorded per net.

## 6. Substrates (located + pinned first-hand this lane; F0 checked at
skeleton time: all located)

- **λ112**: `audits/lambda112-bytes-sc1-census/report.md` (read in full),
  `results-l112.json` (per-net: M, n_walls, flats (pt + line indices +
  flags), delta, dim_S, n_cells_dimS, coeffs {affine, hinges, flats} as
  canonical Fraction strings, bytes_SC1, bytes_region, kge4_any),
  `l112_bytes_sc1_census.py` (the frozen serializer ser1/ser2 + the λ103
  generator-rule copied lineage — valid_maxes/canon_key/norm_sign/
  _rescaled_gen/sc1_gens_for_flat/verify_rule_determinism/switching_vector/
  det_class/prop_factor/cells_of/cell_poly/cell_constraint_pts/box_cons/
  cons_for/hinge_fns/solve_exact/dim_S — all read first-hand this lane).
- **λ134**: `audits/lambda134-wallkey-kv/report.md` (read in full, incl.
  the orchestrator adjudication), `kv_probe.py` (the κ_v machinery read
  first-hand: canonical_line/clip_interval/seg_of_line/seg_point/seg_t/
  line_intersect/state_masked_forms/origin_lines/norm_line/_side_piece/
  kv_wall_jump/kv_census + the F1 direct route f_eval/direct_jump; the
  census-side semantics pin: functional ⟺ ∃ subsegment with nonzero
  sides_jump), the frozen census records (route check §5.0). COPIED, never
  imported-statefully.
- **λ135**: `audits/lambda135-s-form/report.md` (read in full, incl. the
  orchestrator adjudication), `l135_sform.py` (the derive path D1–D7 +
  the λ115 copied lineage — build_structure/eval_S/eval_D/make_queries/
  rederive_cells/cell_vertices/cell_edge_pieces/merge_intervals (the dated
  fixed-merge)/the CF wrapper + cfify/uncf/the OPS counters — read
  first-hand this lane in full), `results-l135.json` (the frozen ops′,
  derive_ops, Q*′, perq_ops_S, mean_S_frozen_exact columns), `analysis.py`.
- **λ115**: `audits/lambda115-point-location/results-pointloc.json` (the
  frozen perq_ops/build_ops_total/q_counts/n_query columns; read via the
  λ135 join conventions).
- **Frozen loaders**: `experiments/exp-028-hinge-expansions/run_fc1.py`
  (main-guard verified by λ115/λ135 and re-verified by grep this lane;
  provides random_net(k) and, via run_fc1.reps, the exp-018 reps.build /
  net_eval machinery). **probe_l92.py and l78-fg-p1-verify2.py are NEVER
  imported** (stateful module-level execution; sys.dont_write_bytecode set
  before any importlib load; my code adds no path to either).

## 7. Machinery provenance (declared BEFORE implementation)

- COPIED VERBATIM with dated provenance notes (copied 2026-11-22, this
  lane), never imported-statefully: from `l135_sform.py` (itself the
  verified λ112+λ115 copy): the full λ112/λ115 machinery block (lines
  91–867 of that file: line_points … ops counters) + the λ135 derive path
  (build_stream/parse_stream/reconstruct_gens/make_f_stream/
  enumerate_cells/fit_terms/derive_structure/derive_structure_cf). From
  `kv_probe.py`: the κ_v block (canonical_line … kv_wall_jump/kv_census) +
  the F1 direct route (f_eval/direct_jump). **Declared adaptations, each
  marked ADAPTED at its site, never silent: (i) the κ_v census's box is a
  PARAMETER** (the λ134 frozen form hardcodes M_BOX = 4; this lane runs
  the same construction on the certified box per §5.1 AND on [−4,4]² — the
  census-side column); **(ii) kv_census gains no new decision logic** —
  only the box bounds flow through seg_of_line's existing lo/hi parameters.
- Frozen loaders imported UNMODIFIED (run_fc1.py → reps). probe_l92.py /
  l78-fg-p1-verify2.py NEVER imported.
- NEW code (this lane's own, measurement-only): the reduction join (flag →
  kept-set), the reduced-stream re-solve + re-serialization (the λ112
  pipeline invoked on the reduced line set), the L0 cross-check table, the
  FG grid builders, the bar readings. No bar logic may be touched by any
  bring-up fix (the λ112/λ135 discipline).
- Exactness guard: ALL values Fractions; no float in any decision path;
  assertions everywhere (concurrency, affinity, uniqueness, rank).

## 8. Verification battery (pre-committed)

- **R1 (λ112 substrate regression)**: the full stream per net reconstructed
  and byte-pinned (bytes_SC1 == frozen column; coeffs string-exact;
  n_walls/flats/M/kge4_any == frozen) — the λ135 build_stream path.
- **R2 (λ115/λ135 query-set regression)**: rederived λ115 cells +
  make_queries reproduce the frozen q_counts, n_query, n_cells per net.
- **R3 (λ115 D-column regression)**: eval_D on Q(net) reproduces the
  frozen per-query D op column; exact mean 24 per net (ground-truth
  control).
- **R4 (κ_v inventory coverage)**: every stream wall present in the κ_v
  candidate inventory (primitive-key join), all 28 nets (an F2-class event
  if not — halt and record).
- **R5 (direct-route flag certification)**: every stream wall's certified-
  box flag confirmed by the direct exact f-evaluation jump test at every
  subsegment midpoint (skips only for exactly-on-foreign-line coincidences,
  recorded per wall — the λ134 F1 convention).
- **G1 (the kill-bar)**: as §5.4 — 0 mismatches on the frozen Q(net) ∪
  FG1 ∪ FG2 ∪ FG3 of every net, exact Fractions in every decision path.
- **G1.2 (dual counters)**: per-query site == CF arithmetic counts, 0
  disagreements (F3 abort); ser1 == ser2 bytes per stream (F3).
- **G1.3 (red/green sensitivity)**: one corrupted affine term must produce
  ≥ 1 mismatch on Q(net) per net.
- **V-red-dim (reduced dim law)**: dim S(reduced, box) == 3 + n′ + Σδ′ per
  net (asserted; a failure = machinery break, halt).
- **V-nochange (no-removal self-check)**: nets with zero removed walls
  serialize byte-identically to the full stream (§5.3).
- **V-aff (cellwise affinity)**: the D5 fit verification points all agree
  per reduced cell per net (any failure = KILL-grade, recorded — the
  λ135 convention).

## 9. Cost budget (honest, pre-committed)

≤ 10 CPU-min total (the register's cap). Estimate: rep builds 0.1–1.5
s/net × 28 (substrate reconstruction, outside derive); κ_v ×2 boxes ×28
(~ms each, the λ134 measured 0.8 ms/net median); the direct-route audit
(154 walls × ≤ ~10 subsegments × an ε-search — the λ134 audit cost scaled
to this cohort, seconds); reduced re-solves (2^n′ enumerations, n′ ≤ 7 —
seconds); the λ135 derive path plain + CF per net (~1 s/net measured by
λ135: 27.6 s for the full cohort); G1 ~1,800–2,000 points/net × eval_S +
net_eval (the λ135 G1 was 36,490 queries in 27.6 s total). Projected total
≈ 2–4 min wall, single core, nice 19. ps-audit before anything heavy; if
any net's projected cost exceeds the budget it is halted and recorded,
never silently shrunk.

## Dated log

- 2026-11-22 (early hours): lane fired. λ143 register §C-2 read IN FULL
  (object, grounding, seed probe, bars, falsifiers — transcribed verbatim
  above); λ112/λ134/λ135 reports + code read first-hand this lane (λ112
  serializer + pipeline; kv_probe.py in full; l135_sform.py in full); the
  λ115 join conventions pinned via the λ135 runner; CRITIC-PROTOCOL tail
  read (λ145's close the current tail); ps-audit clean. **The mandatory
  2607.21651 gate DISCHARGED FIRST-HAND at the head (§0), BEFORE this
  skeleton and any novelty-bearing prose** — the STOP condition does not
  fire. The route decision (§5.0) and the box-scope ruling (§5.1) pinned
  first-hand BEFORE any measurement. THIS skeleton committed and pushed
  BEFORE any implementation or run. Bars frozen at this commit.
- 2026-11-22 (same session): runner assembled per the λ145 precedent
  (commit ed23707 — verbatim machinery spliced programmatically from the
  pinned line ranges, splice verified byte-exact by containment diff:
  l135_sform.py l.87-867 + l.870-1142, l112_bytes_sc1_census.py
  l.164-321/618-642/649-657/670-698, kv_probe.py l.62-398; the ONE
  declared adaptation marked ADAPTED at site). rand02 smoke PASS before
  the registered run. **The registered run: 28/28 nets ok, 39 s wall /
  38 s CPU (nice 19, single core) — far under the ≤ 10 CPU-min budget
  and the §9 projection. Results layer below. §5's operationalization
  was followed exactly; NO bar logic touched after the skeleton.**

## 10. RESULTS (PROVISIONAL, §28 two-hands regime — CANDIDATE-grade
## until the orchestrator's first-hand adjudication)

The gate layer (§0) was committed at the skeleton, BEFORE every word of
this section; the δ-facts line drawn there is unchanged by the outcome
(the finding below is a stored-substrate content datum — their axis is
depth/arity; no stream-content question, no cohort census, exactly as
§0 records). The dated adjudications are cited as binding: **λ141
(a35301f** — the n_functional cliff; the primaries sit at the
all-functional extreme, nf = n_walls on every net**)** and **λ142
(9400071** — the live-side closure confirmed: NO cross-net storage win;
**the storage claim is strictly per-net, no corpus-level claim
anywhere**; this lane's outcome is per-net and uniform 28/28, no
corpus aggregation is claimed**)**.

### 10.1 The four-way bar reading (frozen §3, read exactly as written)

**G1 is CLEAN: 28/28 nets, 0 mismatches.** Total kill-bar volume
**45,648 exact query evaluations** per side (S and D): the frozen
λ135/λ115 Q sets (36,490 points, q_counts/n_query reproduced exactly —
R2) ∪ FG1 (2,268) ∪ FG2 (8,092) ∪ FG3 (1,208 adversarial both-sides
points at every box-clipped subsegment midpoint of every stream line,
0 off-box exclusions) — eval_S on the reduced-stream derived structure
== net_eval on all 45,648, eval_D == net_eval on all 45,648 (the
ground-truth control). Dual counters agree per query (G1.2: 0
disagreements, 28/28); red/green fires 28/28 (G1.3).

| bar | exact count | threshold | verdict |
|---|---|---|---|
| **BAR-REDUCE-WIN** | bytes_SC1′ < bytes_SC1 on **0/28**; ops″ < ops′ on **0/28** | ≥ 8/28 AND ≥ 20/28, G1 clean | **does NOT fire** |
| **BAR-RECOVERS-S** (secondary, non-gating) | ops″ ≤ frozen λ115 S on **0/28** | ≥ 20/28 | **does NOT fire** |
| **BAR-MINIMAL-ALREADY** | bytes_SC1′ = bytes_SC1 AND ops″ = ops′ on **28/28**, G1 clean | ≥ 20/28 | **FIRES 28/28** |
| **BAR-VALUE-KILL** | G1 fails on **0/28** | ≥ 1 net | **does NOT fire** |

**THE VERDICT IS BAR-MINIMAL-ALREADY — the honest refutation branch,
in its own frozen language: the canonical form was already value-
minimal; the 1.21× gap is NOT a line-count effect.** The measurement
sharpens the bar's premise from "the non-functional content is inert"
to something stronger and cleaner: **the non-functional stored content
is ABSENT — the zero-jump wall set is EMPTY on the certified box:
154/154 stored walls across all 28 primaries are functional** (κ_v
certified-box decision, §5.1; every flag direct-route-certified, §10.5).
The reduction had nothing to remove: on every net the reduced stream is
BYTE-IDENTICAL to the full stream (V-nochange asserted 28/28), hence
bytes_SC1′ == bytes_SC1 and ops″ == ops′ exactly (Fraction equality,
the bar count's own proof) on all 28.

### 10.2 The byte table (per net; bytes_SC1′ == bytes_SC1 on 28/28)

| net | walls kept/total | bytes_SC1′ (=bytes_SC1) | bytes_region | SC1/region |
|---|---|---|---|---|
| rand02 | 7/7 | 174 | 808 | 0.215 |
| rand03 | 5/5 | 136 | 616 | 0.221 |
| rand05 | 4/4 | 101 | 504 | 0.200 |
| rand06 | 7/7 | 169 | 904 | 0.187 |
| rand15 | 4/4 | 94 | 456 | 0.206 |
| rand22 | 7/7 | 173 | 904 | 0.191 |
| rand23 | 6/6 | 134 | 696 | 0.193 |
| rand27 | 6/6 | 151 | 744 | 0.203 |
| rand30 | 4/4 | 114 | 504 | 0.226 |
| rand07 | 7/7 | 172 | 760 | 0.226 |
| rand08 | 7/7 | 180 | 904 | 0.199 |
| rand09 | 7/7 | 170 | 904 | 0.188 |
| rand10 | 4/4 | 96 | 504 | 0.190 |
| rand11 | 3/3 | 93 | 304 | 0.306 |
| rand12 | 6/6 | 151 | 696 | 0.217 |
| rand14 | 3/3 | 85 | 304 | 0.280 |
| rand16 | 4/4 | 111 | 504 | 0.220 |
| rand17 | 7/7 | 150 | 856 | 0.175 |
| rand18 | 6/6 | 143 | 600 | 0.238 |
| rand19 | 7/7 | 180 | 904 | 0.199 |
| rand20 | 7/7 | 177 | 856 | 0.207 |
| rand21 | 5/5 | 132 | 616 | 0.214 |
| rand24 | 5/5 | 134 | 616 | 0.218 |
| rand26 | 6/6 | 144 | 744 | 0.194 |
| rand29 | 6/6 | 150 | 792 | 0.189 |
| rand01 | 4/4 | 110 | 504 | 0.218 |
| rand04 | 6/6 | 139 | 600 | 0.232 |
| rand25 | 4/4 | 106 | 456 | 0.232 |
| **Σ28** | **154/154** | **3869** | **18560** | **0.208** |

The register's claim (i) is resolved at the source: the non-functional
lines carry **NO byte fraction at all** (0/154 walls) — the λ112
21%-of-region win stands unshrunk (Σ28: 3,869 vs 18,560 = 20.8%).

### 10.3 The ops table (per net; ops″ == ops′ exactly on 28/28)

| net | ops′ (=ops″) | frozen λ115 S | ops″/S | cells″ (=cells′) | λ115 cells | derive″ (=derive′) | Q*″ (=Q*′) |
|---|---|---|---|---|---|---|---|
| rand02 | 14344/653 | 11012/653 | 1.3026 | 22 | 10 | 289831 | 1.43e+05 |
| rand03 | 21971/1302 | 9860/651 | 1.1141 | 12 | 7 | 74583 | 1.05e+04 |
| rand05 | 19614/1301 | 17490/1301 | 1.1214 | 9 | 6 | 39179 | 4.39e+03 |
| rand06 | 5737/261 | 21952/1305 | 1.3067 | 22 | 10 | 289497 | 1.43e+05 |
| rand15 | 22094/1301 | 19441/1301 | 1.1365 | 9 | 6 | 39797 | 5.67e+03 |
| rand22 | 26453/1306 | 11051/653 | 1.1969 | 22 | 10 | 287290 | 7.67e+04 |
| rand23 | 25159/1304 | 20965/1304 | 1.2000 | 18 | 8 | 160586 | 3.41e+04 |
| rand27 | 24849/1304 | 9517/652 | 1.3055 | 18 | 8 | 158747 | 3.21e+04 |
| rand30 | 21175/1301 | 18591/1301 | 1.1390 | 9 | 6 | 39157 | 5.07e+03 |
| rand07 | 25647/1303 | 18807/1303 | 1.3637 | 22 | 9 | 285818 | 6.62e+04 |
| rand08 | 13556/653 | 22163/1306 | 1.2233 | 22 | 10 | 284272 | 8.77e+04 |
| rand09 | 3134/163 | 20819/1304 | 1.2043 | 22 | 10 | 285422 | 5.98e+04 |
| rand10 | 19796/1301 | 15551/1301 | 1.2730 | 9 | 6 | 39434 | 4.49e+03 |
| rand11 | 20687/1301 | 20557/1301 | 1.0063 | 6 | 6 | 20826 | 2.57e+03 |
| rand12 | 13547/652 | 21665/1304 | 1.2506 | 18 | 8 | 159810 | 4.96e+04 |
| rand14 | 19371/1301 | 17413/1301 | 1.1124 | 6 | 6 | 20631 | 2.26e+03 |
| rand16 | 20820/1301 | 19236/1301 | 1.0823 | 9 | 6 | 38959 | 4.87e+03 |
| rand17 | 3161/163 | 8561/652 | 1.4769 | 22 | 9 | 286608 | 6.22e+04 |
| rand18 | 13007/652 | 21333/1304 | 1.2194 | 18 | 8 | 158782 | 3.92e+04 |
| rand19 | 12268/653 | 19833/1306 | 1.2371 | 22 | 10 | 284817 | 5.46e+04 |
| rand20 | 25747/1305 | 20527/1305 | 1.2543 | 22 | 9 | 287428 | 6.73e+04 |
| rand21 | 7215/434 | 195/14 | 1.1935 | 12 | 7 | 73881 | 1.00e+04 |
| rand24 | 3589/217 | 619/42 | 1.1222 | 12 | 7 | 73764 | 9.89e+03 |
| rand26 | 901/45 | 6938/435 | 1.2554 | 18 | 9 | 158449 | 3.98e+04 |
| rand29 | 4880/261 | 4076/261 | 1.1973 | 18 | 9 | 157341 | 2.97e+04 |
| rand01 | 22094/1301 | 19985/1301 | 1.1055 | 9 | 6 | 39977 | 5.70e+03 |
| rand04 | 5747/326 | 4493/326 | 1.2791 | 18 | 8 | 157065 | 2.47e+04 |
| rand25 | 22094/1301 | 19088/1301 | 1.1575 | 9 | 6 | 39708 | 5.66e+03 |

The register's claim (ii) is refuted exactly: ops″ == ops′ identically
(the ops″/S span 1.0063–1.4769 IS λ135's frozen S′/S span, digit for
digit), derive″ == derive′ (28/28, e.g. rand02: 289,831), Q*″ == Q*′
(28/28). **The λ135 1.21× derive gap is structural to the derive path,
NOT a stored-line-count effect — no ops are recoverable by stream
reduction, and the S column is not recovered (0/28 ≤).** The gap lives
in the derived arrangement's slab/separator structure vs λ115's cell
structure (cells″ = cells′ = 6–22 vs λ115's 6–10), a question λ145's
LAZY-S lane already measured from the load side.

### 10.4 The L0 cross-check datum (the mechanism finding)

- **154/154 stored walls FUNCTIONAL on the certified box** (κ_v
  decision, §5.1): the K-C canonical stream stores ZERO zero-jump
  lines on this cohort. The region representation's wall set is
  exactly f's kink set — no inert refinement lines exist to remove.
- **R5 direct-route certification: 154/154 agree, 0 skips, 0 F1
  events** (both box scopes; census scope: 146 on-box agree + 8
  off-box). Every reduction flag is certified by the independent pure
  f-evaluation jump test before any reduction — F1 pre-empted by
  construction.
- **The zero-hinge⟷non-functional cross-check: the two "inactive"
  notions are DIFFERENT objects, and on this cohort they are disjoint
  in the sharp direction.** All **48/154 zero-hinge coefficients sit
  on FUNCTIONAL walls** (48/48 zero-hinge-but-functional, 0
  nonfunctional-but-nonzero-hinge): every zero-hinge wall's kink is
  carried by a FLAT GENERATOR referencing that line (all 48 have
  nonempty flat-entry roles; e.g. rand02 walls 2,3 — γ=0 — carry
  their kinks via flat 0's β·max term on lines {2,3,4}). The register's
  §2 worry ("the concurrence structure of non-functional lines could
  be required by the flat generators") inverts cleanly: it is the
  flat-generator lines' HINGE coefficients that vanish — the flat
  entries pay those kinks, and the LINE must be stored either way (the
  flat entry references it by index). No byte is recoverable on the
  hinge-coefficient axis either: the "0" strings are the SC1
  convention's explicit bookkeeping for a kink paid elsewhere.
- **The box-scope ruling (§5.1) was decision-critical, not cosmetic.**
  10 walls disagree between the certified-box and census-box scopes:
  8 walls' kinks lie entirely OUTSIDE [−4,4]² but inside the certified
  box (rand02 w0, rand22 w0, rand08 w0+w2, rand17 w3, rand19 w4+w5,
  rand21 w2 — "offbox"), and **2 walls are census-box-nonfunctional
  but certified-box-functional (rand17 w2, rand19 w4)**: under a
  census-box reduction scope the lane would have REMOVED two
  load-bearing lines and read a FALSE BAR-VALUE-KILL on ≥ 2/28 nets
  (the FG3 adversarial neighborhoods target exactly those kinks). The
  pre-committed certified-box semantics is the correct one for
  stream-content claims, and any restatement of this lane's outcome
  is BOUND to it. (Consistency note: λ112's frozen kink-escape column
  is an aggregate per-net "some wall meets W" flag — no tension with
  the 8 per-wall off-box kinks; verified first-hand.)
- **F2 flat-derivation check: 0 new concurrences, 0 lost — 28/28.**
  With no lines removed the reduced flat enumeration reproduces the
  frozen flat set exactly; the definitional pin holds.

### 10.5 The verification battery — all PASS (exact, 28/28)

R1 (substrate pin: bytes_SC1 == frozen, coeffs/meta asserted in
build_stream) · R2 (q_counts/n_query reproduce the frozen λ115/λ135
values) · R3 (per-query D ops == the frozen λ115 D column, exact mean
24) · R4 (154/154 stream walls present in the κ_v inventory,
primitive-key join) · R5 (above) · G1 (45,648-point kill-bar, 0
mismatches both sides) · G1.2 (dual counters, 0 disagreements; ser1 ==
ser2 bytes per stream) · G1.3 (red/green fires 28/28) · V-red-dim (dim
law holds on the "reduced" arrangement = the full one, 28/28) ·
V-nochange (byte-identical strings, 28/28) · V-aff (cellwise affinity,
28/28, inside fit_terms) · **plus the non-gating FULL-STREAM derive
repro control**: this lane's verbatim machinery copy reproduces the
frozen λ135 columns end-to-end on all 28 nets (cells′/slabs′/Σseps′,
per-query ops, mean_S′ string-exact, derive′ equal, G1 values clean) —
the copied lineage is validated against the frozen artifact it reads.

### 10.6 The honest CANDIDATE-grade reading (what this outcome MEANS)

On the frozen 28-net LCG cohort, the Kahlert–Chua FING-SC1 canonical
stream is **AT the functional-wall minimum already**: its stored wall
set is exactly the value-bearing kink set (154/154, measured two ways
— the parameter-side κ_v machinery and the pure f-evaluation direct
route, agreeing on every subsegment of every wall on both box scopes).
The register's reduction mechanism has NO purchase on this cohort —
not because removal breaks value (the kill-bar never fires), but
because there is nothing non-functional to remove. The storage claim
stands at λ112's frozen 21%-of-region, per-net only (λ142 9400071
binding: no corpus-level claim); the compile claim is refuted at the
source (the 1.21× gap is not line-count); the minimality boundary is
measured from the clean side: the canonical form's stream content is
value-minimal, and the only remaining storage questions live in the
coefficient ENCODING (the 48 "0" hinge strings, the gcd-normalization
datum λ112 already reported), not in the line set. Per λ141 (a35301f)
context: the primaries sit at the all-functional extreme of the
n_functional axis — the corpus-level cliff machinery does not
transfer to them (and is not claimed to).

Falsifiers: **F0** (substrates located — checked at skeleton) **NOT
FIRED**; **F1** (mis-joined flag) **NOT FIRED** (0 events; the direct
route agrees everywhere); **F2** (flat-derivation divergence) **NOT
FIRED** (0 new, 0 lost concurrences); **F3** (dual-counter/serializer
disagreement) **NOT FIRED** (G1.2 clean, ser1 == ser2 on 28/28).

Artifacts: `l148_func_stream.py` (committed ed23707, splice
byte-verified), `results-l148.json` (the authoritative measurement
artifact — every number in this section diffed against it),
`run-full.log` (the verbatim run transcript).

*Status: RESULTS LANDED — PROVISIONAL (§28), CANDIDATE-grade. The
four-way bar reading is BAR-MINIMAL-ALREADY, 28/28, G1 clean; the
orchestrator's first-hand adjudication + second hand required for any
FINDING elevation.*

---

## ORCHESTRATOR DATED ADJUDICATION LAYER (2026-11-21, ~23:50 CET) —
## λ148 (unit 164) ADJUDICATED ACCEPT: every load-bearing number recomputed
## first-hand from results-l148.json + the frozen comparators; the decision-
## critical box-scope datum re-derived by an independent route on all 154
## walls; ONE prose slip corrected (dated, JSON authoritative)

**VERDICT: ADJUDICATED ACCEPT (lane-grade, CANDIDATE measurement).**
BAR-MINIMAL-ALREADY fires 28/28 exactly as the lane read it; G1 clean;
the three other bars correctly do not fire. Everything below was recomputed
by the orchestrator directly from the raw artifacts, not from the lane's
prose.

**1. The four-way bars, recomputed from the raw per-net fields:**
minimal_already_net = 28/28; bytes_win = 0/28; ops_win = 0/28;
ops_le_frozenS = 0/28; kills = 0/28; G1 mismatches S = 0, D = 0 across
all nets. Byte-identity (V-nochange) is the bar count's own proof: 154
stored walls, 0 removed, reduced stream == full stream on every net.

**2. The kill-bar volume arithmetic:** Σ n_union = 45,648 EXACT per side;
set-size totals Q = 36,490 (= the frozen λ135/λ115 true G1 total),
FG1 = 2,268, FG2 = 8,092, FG3 = 1,208; raw sum 48,058 → 45,648 distinct
after union dedup (the report's "∪" phrasing is exact). n_fg3_offbox = 0.

**3. The red/green field's semantics verified in the runner source**
(l148_func_stream.py l.2425–2460): it is a FAULT-INJECTION control — the
reduced structure is deliberately corrupted (cell term swapped / coefficient
bumped) and the assert requires the kill-bar to CATCH it (≥ 1 mismatch,
else RUN-INVALID). Σ redgreen_mismatches = 5,903 detections, firing on
28/28: the G1 bar is non-vacuous by construction. The lane's "red/green
fires 28/28" is correct.

**4. Frozen-comparator joins, all 28/28 exact (Fractions):** bytes_SC1 ==
λ112's bytes_SC1 and bytes_region (Σ28 = 3,869 vs 18,560 = 20.8% — the
21%-of-region storage claim stands unshrunk); mean_S_red == mean_S_prime ==
λ135's mean_S_derived; mean_S_frozen_exact == λ135's (the frozen λ115 S
column); derive_ops_red_total == λ135's derive total; derived_cells_red ==
λ135's derived_cells; M equal. Report-table spot values verified to the
digit on rand02/11/17/19/21 (ops′, frozen S, derive, Q*, cells, λ115 cells,
M — including Q*″ = 189259643/1328 ≈ 1.43e+05 on rand02).

**5. The L0 datum:** 48/48 zero-hinge coefficients on FUNCTIONAL walls,
all 48 with nonempty flat_roles; 0 nonzero-hinge-nonfunctional;
R5 154/154 agree, 0 skips. Verified from the raw per-wall records.

**6. THE STRONGEST CHECK — an independent re-derivation of ALL 154 wall
flags.** The orchestrator regenerated all 28 primaries from the committed
generator spec (run_fc1.py l.79–110: LCG seed 1000·k+7, x ← (1664525·x +
1013904223) mod 2³², rval = (draw mod 25 − 12)/6, nonzero-skip, W1 = I;
order b1, W2, b2, outw) and ran its own two-sided gradient-jump kink scan
along every wall (¼-spacing, exact Fractions, forward differences on both
sides, both box scopes, vertical/horizontal/slanted branches): **154/154
agree with the lane's dual-route flags, 0 disagreements** (20,844 probes).
Including the decision-critical pair: rand17 w2 and rand19 w4 have kinks
ONLY outside [−4,4]² and inside the certified box (41 and 37 kink sample
points respectively, none in the census box) — a census-box reduction
scope would have removed 2 load-bearing lines and read a false
BAR-VALUE-KILL on ≥ 2/28 nets. The pre-committed certified-box ruling is
verified end-to-end and remains BINDING on any restatement of this lane.

**7. Integrity note (the two-hands regime working in both directions,
recorded honestly):** the orchestrator's FIRST TWO probe designs were
WRONG and initially appeared to contradict the lane's census flags: (a) a
straddle-difference test, which detects the normal DERIVATIVE of an affine
wall, not a kink (falsely "jumping" at the rand17-w2 census midpoint);
(b) an asymmetric forward/backward difference pair creating spurious jumps
−2gδ on any nonflat wall; and after fixing those, (c) a parametrization
that silently skipped VERTICAL walls (56 = exactly 2/net false "no kink"
readings). All three were the orchestrator's own bugs; the lane's record
was RIGHT at every point of apparent disagreement. Recorded as a datum on
probe design, and as credit to the lane's subsegment-cut midpoint
machinery.

**8. ONE PROSE SLIP (dated correction; the JSON is authoritative; no
bearing on any bar or count):** §10.4's offbox enumeration reads "rand19
w4+w5"; the JSON says rand19 **w2**+w5 are the offbox walls (w4 is the
census-nonfunctional/certified-functional wall, correctly named in the
same sentence's second list). Correct reading: offbox = rand02 w0,
rand22 w0, rand08 w0+w2, rand17 w3, rand19 w2+w5, rand21 w2; the 2
census-nonfunctional-but-certified-functional walls = rand17 w2, rand19 w4.

**DISPOSITION.** The C-2 register branch closes with this outcome: the
canonical FING-SC1 stream is ALREADY at the functional-wall minimum on
this cohort (the zero-jump stored-wall set is EMPTY; 154/154 functional,
measured by three routes — the lane's κ_v machinery, the lane's direct
f-evaluation, and the orchestrator's independent scan). Register claim
(i) stands unshrunk at λ112's frozen 21%-of-region, per-net only (λ142
9400071 binding). Register claim (ii) is refuted at the source: the
λ135 1.21× derive gap is structural to the derive path (cells″ = cells′ =
6–22 vs λ115's 6–10), NOT a stored-line-count effect; no ops are
recoverable by stream reduction; the frozen λ115 S column is not
recovered (0/28). The two "inactive" wall notions — zero-hinge and
non-functional — are DISJOINT objects on this cohort. PORTFOLIO entry to
follow. The gate layer's δ-facts (§0, 2607.21651) are queued for the
orchestrator's standing external-paper audit and stand as recorded until
then.

---

## ORCHESTRATOR DATED AUDIT LAYER #2 (2026-11-22, night) — the §0 gate
## (arXiv:2607.21651) VERIFIED against the full text first-hand; no
## hallucination; every specific anchor reproduces

The orchestrator fetched `https://arxiv.org/pdf/2607.21651` (v2, 1 Sep
2026 — matching the gate's stated read version), extracted the full text,
and re-verified §0's claims (line anchors = the orchestrator's own
extraction):

- Title/authors: "Shallower ReLU Network Representations via Exact Linear
  Algebra", Rueß, Averkov, Brunck, Grillo, Hertrich, Loho, Stade,
  Stargalla, Sun, Winter ✓ (txt head); v2 1 Sep 2026 ✓.
- Theorem 1.1 ✓ (l.113–115: "For every integer 3 ≤ n ≤ 12, two hidden
  layers are necessary and sufficient to represent maxn exactly by a ReLU
  network. Moreover, such a representation exists with rational weights.");
  previously n ≤ 5 by Bakaev et al. STOC'26 ✓ (l.29, l.98).
- Cor 1.2 ⌈log_6(n/2)⌉+1 ✓ (l.135–140); base-3 → base-6 ✓ (l.121–122);
  Cor 1.3 ⌈log_6((d+1)/2)⌉+1, two hidden layers for d ≤ 11 ✓ (l.148–155).
- Table 1: max12 @ 2, max72 @ 3, max432 @ 4 ✓ (l.126–129).
- Cor 3.3's separation: "for 10 ≤ n ≤ 12, rational weights suffice …
  whereas decimal-fraction weights do not" ✓ (l.166–168, l.457).
- Cor B.2: k ≥ ⌊(n−1)/2⌋, the polyhedral dimension obstruction ✓
  (l.311–312, l.834–856).
- Conjecture 1.4 ✓ (l.173–174).
- Method: sorted-conne symmetry reduction (Prop 2.1; l.279, l.316) ✓;
  exact linear system over ℚ ✓; independent exact-arithmetic verifier
  (l.416, l.618–620: "The verifier is independent of the more complex
  search code") ✓; certificates on GitHub ✓ (l.481:
  github.com/kilianar/max-relu-certificates).
- Appendix C: the quoted "designed for a tractable search … width is not
  optimized" is VERBATIM at l.892–893 ✓; "quadratic width in the first
  hidden layer and, in the worst case, factorial width in the second"
  VERBATIM at l.912–913 ✓.
- The negative claims hold: no byte census, no op census, no stored-
  representation content question, no cohort census ✓ (all measurements
  are the single-family certificate search).

**GATE VERDICT: the §0 discharge stands in full — the δ-facts line was
drawn correctly; the STOP condition correctly did not fire. λ148's
adjudicated results (this report's preceding layer) are unaffected.**
