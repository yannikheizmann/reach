# λ126 (unit 142) — WAVE-6 SEED W6-1: CANON-EVAL — the SC1 flat-expansion as an exact EVALUATION representation (ops_SC1 vs ops_D)

**Status: EXECUTED (the skeleton was written and committed BEFORE any
implementation or run — commit 42ec1b3, the write-first mandate; the
phased implementation landed 2026-11-21 late-night continuation #3 in
incremental commits 2a8cf80/A → 985aaf3/B → a58fa2b/C → 3dcdbf5/D,
one phase per commit so every step survives a session exit; two prior
continuations exited silently with NOTHING landed — recorded
honestly). Worker lane; results PROVISIONAL (§28); the orchestrator
adjudicates with first-hand re-verification.** Binding spec:
knowledge/frontiers/FH/PREREGISTRATION-CANDIDATE-CANON-EVAL.md (frozen
NOT-YET-FIRED draft, λ125 lane, 2026-11-21 late night — read in full) +
audits/lambda125-creative-candidates/report.md §C-1 (survey context) +
audits/lambda126-canon-eval-PROMPT.md (the orchestrator's firing prompt).
Read-only on the repo EXCEPT this directory. Bars below are VERBATIM quotes
from the frozen prereg §3; they were frozen before this lane existed and are
not touched here.

## 0. Prompt-fidelity / garble check (λ100/λ101 lesson)

No material garbles found in the firing prompt. Two interpretation notes,
resolved and frozen here BEFORE any run:

1. **"(≤ 20 CPU-min, nice 19)" vs the frozen substrates' rebuild cost.** The
   prereg's L2 estimate ("the 28-net λ112 census took 19 s; 45 trained nets
   are bigger; ≤ ~15 CPU-min") predates knowledge that the exp-024 frozen
   JSON stores wall COUNTS and strata but not the wall LINES or the trained
   weights. The trained nets are deterministically rebuildable (census.py's
   frozen pipeline: fixed seeds, float64 training, exact rationalization —
   all registered), and the wall lines re-derive cheaply via the frozen
   machinery (the pre-table portion of reps.build — see §2); the EXPENSIVE
   part of a full reps.build is the 2^W dense-pattern table loop, which is
   NOT an input to the SC1 builder. Cost guards and honest attrition rules
   are preregistered in §5 below; nothing will be silently truncated.
2. **"dead strata" (the prompt) vs the prereg's bars.** The bars gate on
   ops_SC1 vs ops_D per net; the dead-strata connection (H022/λ116: dᵢ = 0
   ⟺ never-active-on-box) is the MECHANISM, not a bar input. The exp-024
   frozen dead_units columns are reported alongside as mechanism context.

## 1. The object (restated; bar quotes VERBATIM from the frozen prereg)

The SC1 evaluation representation: the evaluation map of the frozen SC1
global form (H019 box-scoped Kahlert–Chua expansion, λ103 SC1 convention —
canonical at k=3 flats, declared star convention at any k≥4 flat):

  f(x) = α₀ + α₁x₁ + α₂x₂ + Σᵢ hᵢ·|lᵢ(x)| + Σ_F β_F·φ_F(x),

all coefficients exact Fractions. Measured per-net invariants: **ops_SC1(N)**
(exact query-op count under the frozen λ115 convention), **supp(N)** :=
#{i : hᵢ ≠ 0} + #flats, and the crossover law datum. Comparators: **ops_D**
(the λ115 D = 7w+10 direct-forward census; measured 24/31/38/45 at
w=2/3/4/5; the exp-018 ops_net model — identical arithmetic — is the frozen
exp-024 column: 31/33/42 at [2,2,3,1]/[2,3,2,1]/[2,4,2,1]).

**Bars (frozen BEFORE any run; verbatim from the prereg §3):**

- **BAR-PRIM-LOSE**: "ops_SC1 > ops_D on ≥ 20/28 LCG nets — the op-model
  prediction (median supp ≈ 5.5 live terms vs w = 2); firing REGISTERS the
  crossover's location on the primary side."
- **BAR-PRIM-UPSET**: "ops_SC1 < ops_D on ≥ 8/28 LCG nets — refutes the op
  model on its own predicted-lose cohort (a datum either way; never
  re-scoped post hoc)."
- **BAR-DEADWIN**: "ops_SC1 < ops_D on ≥ 12/36 trained exp-024 nets (the
  dead-heavy mechanism fires at trained tiny scale)."
- **BAR-DEADLOSE**: "ops_SC1 ≥ ops_D on ≥ 30/36 trained nets (the compute
  leg closes honestly negative: the canonical form is storage-only at this
  scale; the crossover datum is the deliverable)."
- "Intermediate outcomes are the registered third branch (report the
  measured crossover supp\*(w), no bar-shopping)."

Ties: ops_SC1 and ops_D are per-net integers; classification by the bars'
own operators (LOSE/DEADLOSE use ≥, UPSET/DEADWIN use strict <; a tie
counts for no side on the strict bars, and for the LOSE side on the ≥
bars — the frozen wording is applied literally, not re-interpreted).

**Falsifiers (named, verbatim):** "F1 — an SC1 solve failure on a trained
net under the declared conventions (scope shrinks to solvable nets,
reported); F2 — dual-counter disagreement (abort, no verdict); F3 — any
SC1-eval ≠ forward pass (KILL the candidate, not the run)."

**G1 kill-bar (verbatim):** "SC1-eval values must equal the machinery
forward pass exactly on the frozen λ115 query sets (or, if query points
are not reconstructible, on a declared fresh exact grid + the λ112
verification points) — ANY mismatch kills the probe (the representation
would be invalid, not merely slow)." The λ115 query sets ARE
reconstructible (the machinery is frozen and cheap); resolution below.

## 2. Machinery provenance (verbatim-copied, NOT re-derived; dated)

All copied code carries dated provenance headers at its site. Nothing is
re-derived; declared adaptations are marked ADAPTED at the site, never
silent.

- **The SC1 builder** — VERBATIM COPY from
  audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py (adjudicated
  λ112/ACCEPT; machinery there dated 2026-11-21, itself copied from λ103
  with its own dated provenance): line_points, box_cons, cons_for,
  cells_of, shared_edge_nondeg, rank_exact, dim_S, cell_poly,
  cell_constraint_pts, solve_exact, hinge_fns, cmp_angle, rays_of,
  sector_samples, grad_at (with the declared eps ladder),
  switching_vector, det_class, prop_factor, valid_maxes, canon_key,
  norm_sign, _rescaled_gen, sc1_gens_for_flat (the frozen SC1 rule:
  k=3 strict + rescaled fallback; k≥4 star basis with hub preference),
  verify_rule_determinism, build_sc1_form. DECLARED ADAPTATIONS (marked
  at site): (i) the byte-model cross-asserts against the exp-050/051
  frozen columns and the bytes_region/bytes_SC1 accounting are NOT run —
  this probe measures OPS, not bytes, and no such frozen columns exist
  for the trained cohort (the bytes leg is λ112's, closed and
  adjudicated); (ii) the V2a dim_S structural check (measured dim S ==
  3+n+Σδ) is run for nets with n_walls ≤ 10 and recorded as
  V2A-SKIPPED (honest, per-net) above that — the measured cost guard of
  §5; the V2b solve-rank check (rank == 3+n+Σδ, all coefficients
  resolved) and the V2c fresh-point sweep remain MANDATORY on every net;
  (iii) rep inputs: the LCG leg uses reps.build(net) verbatim (cheap at
  W ≤ 7); the trained leg uses the walls-path copy (next item).
- **The walls path (trained leg)** — VERBATIM COPY of the pre-table
  portion of experiments/exp-018-exact-rep-efficiency/reps.py build()
  (lines 148–209 there: sigma1, masked_forms_direct, certified_box,
  subset_cells, the same-parent one-bit and cross-parent one-u-bit
  adjacency, canonical_line, the union-find) yielding walls, M, pieces
  and the cells. DECLARED ADAPTATION: the 2^W dense-pattern table loop
  (reps.py lines 223+) is NOT run — it is not an input to the SC1 builder
  and it is the exp-024-measured cost blowup (mean 427 s/net at
  [2,4,2,1]). REGRESSION GATE: the re-derived W and P must equal the
  FROZEN exp-024 columns (results-run3.json) on every net — the
  frozen-columns check, the λ112 V1 discipline. The output-bias dated
  layer (census.py fix_output_bias) is NOT applied because the SC1
  builder never evaluates rep terms — f enters only via reps.net_eval
  (the true forward pass); walls/pieces are shift-invariant (exp-024
  finding 100, adjudicated).
- **The ops model (ops_D + the op unit convention + the query set)** —
  VERBATIM COPY from
  audits/lambda115-point-location/run_pointloc.py (adjudicated
  λ115/ACCEPT; frozen at commit 11dda74): the unit convention (1 unit per
  exact rational binary multiplication, addition/subtraction, or
  comparison/sign-test; integer/index control flow not counted; split
  (mul, add, cmp)); eval_D (the direct exact forward pass: per hidden
  unit k mul + k add + 1 ReLU cmp; output k mul + k add; unpacks exactly
  3 weight matrices — all probe nets are [2,·,·,1]); rederive_cells +
  cell_vertices (the cell-subdivision vertices); make_queries (V ∪ G ∪ P:
  all refined cell vertices; the frozen 1/4-step 33×33 grid on [−4,4]²
  filtered to the certified box; 200 pinned LCG points, seed 20261121,
  multiples of 1/80 in [−4,4], first 200 in-box; exclusions counted).
  REGRESSION GATES: the instrumented ops_D must equal the frozen λ115
  D column (results-pointloc.json: 24.0 on all 28 primaries) and the
  frozen exp-024 ops_net column on the trained cohort (31/33/42), and
  7w+10 = 24 at the primaries' w=2.
- **The trained-net pipeline** — VERBATIM COPY from
  experiments/exp-024-trained-net-scale-probe/census.py (REGISTERED
  2026-11-19, run-3 adjudicated via λ75): teacher (T1 pwl3 / T2 xor4 /
  T3 fold / T4 bump), TASK_SEED, make_task (np.random.default_rng(seed),
  300 uniform points in [−2,2]²), ARCHS, the TRAIN-SEED rule (1000 +
  100·task + 10·arch + seed_idx), train_mlp (float64, full-batch SGD +
  momentum, 400 epochs, lr 0.1, mu 0.9, N(0,0.8) weights, N(0,0.5)
  biases, linear output, MSE), rat (the registered tie rule
  floor(256v+1/2)/256), rationalized_net, and random_net (the registered
  exact random rule, seeds 7000+10·arch+seed). REGRESSION GATE: the
  rebuilt rationalized nets must reproduce the FROZEN exp-024 drift
  values (exact Fraction match) — an end-to-end determinism check of
  the training pipeline on this machine. census.py is COPIED, never
  imported (module-level machinery loads; the λ112 copy-not-import
  discipline).
- **Frozen substrates (read-only):** λ112 results-l112.json (the frozen
  SC1 coefficient vectors + flats + walls counts + flags for the 28 LCG
  nets — L1's primary substrate, per the prereg: "a counting evaluator
  over the frozen λ112 coeffs"); λ115 results-pointloc.json (the frozen
  D column); exp-024 results-run3.json (frozen W/P/ops_net/dead_units/
  drift columns); exp-028 run_fc1.py (guarded loader: random_net(k),
  the fresh per-call LCG stream — the SINGLE-CALL rule is structurally
  moot for this builder, noted per λ115; probe_l92.py is NEVER imported
  and no import path reaches it; l78-fg-p1-verify2.py is never imported
  or read as code).

## 3. The frozen counting table (prereg §3 L1, verbatim) + the declared
   conventions resolving its silences (frozen BEFORE any run)

Verbatim: "hinge line value lᵢ(x) = a·x₁ + b·x₂ + c → 2 mul + 2 add; |·| →
1 cmp; term hᵢ·|lᵢ| → 1 mul + 1 add; affine part → 2 mul + 2 add; per flat:
φ_F = max(0, ±lᵢ, ±lⱼ) reusing computed line values → 2 cmp; β_F·φ_F + acc →
1 mul + 1 add. Zero coefficients are SKIPPED (the support is the point)."

The table is silent on three points; each is resolved by a DECLARED
convention, frozen here before any run (the λ115 tie-convention discipline):

- **C1 (shared line values).** A line value is computed once per query for
  every DISTINCT wall line used by at least one LIVE term (a live hinge
  hᵢ ≠ 0, or the ±pair lines of a live generator β_F ≠ 0), at the table's
  own cost 2 mul + 2 add. A live flat whose pair line has a ZERO hinge
  therefore still pays that line's 4 ops (the "reusing computed line
  values" phrase covers hinge-live lines; silently free-loading a
  dead-hinge line would undercount exactly on the stratum this probe
  studies). PRIMARY convention. The literal per-term reading (flat pair
  lines free when not hinge-live) is reported as a declared SENSITIVITY
  column (ops_SC1 minus 4·#flat-used-lines-with-zero-hinges); it does
  NOT gate the bars.
- **C2 (k≥4 flats).** The table's per-flat cost covers the k=3 shape (one
  generator per flat). At a k≥4 flat the frozen star basis yields k−2
  generator terms; DECLARED: the 2 cmp + 1 mul + 1 add are counted PER
  LIVE GENERATOR (each is a φ term with its own β), pair-line values per
  C1, shared lines counted once.
- **C3 (rescaled generators).** Strict generators' inputs are ±l (unary
  sign flips — DECLARED free: not a binary rational op under the λ115
  unit convention). The λ103 C2-B3r rescaled family's inputs are K·l
  with constant K ∉ {−1,0,1}: DECLARED 1 mul per scaled input (2 per
  rescaled live generator). The λ112 frozen flags show the LCG 28 are
  all-strict (rescaled_any false, kge4_any false); any occurrence on the
  trained leg is counted under C3 and flagged in the record.
- **C4 (skips).** Any term with zero coefficient (hinge or generator) is
  skipped entirely — no ops — and its lines enter the line-value pass
  only if another live term uses them. max(0, u, v) costs exactly 2 cmp.
  Accumulation: every term pays its own 1 add (the table's "+ acc"),
  uniformly, including the first term.
- ops_SC1(N) is therefore query-INDEPENDENT (the evaluation is branch-free:
  every live term is evaluated unconditionally; |·| is 1 cmp either way) —
  a per-net integer, reported with the (mul, add, cmp) split. The λ115
  per-query mean machinery still runs for the VALUES (G1), and the dual
  counters verify the count on every query.

## 4. Verification plan (pre-committed)

1. **Two engines, zero shared code.** Engine E1 (site-level): the op count
   computed from the form's structure by a counter walk implementing §3
   (integer arithmetic over the term list; the machinery's own function
   objects supply the generator structure). Engine E2 (arithmetic-level):
   an independent CountingFraction wrapper (a fresh Fraction subclass
   counting every binary rational +, −, ×, comparison) driving a
   separately-written evaluator over the SERIALIZED form (walls, affine,
   hinges, flat (pair, signs, scale constants, β)) on the full frozen
   query set — E2 both counts and produces VALUES. No counting or
   evaluation code is shared between E1 and E2; per-query count equality
   is asserted (F2 aborts on any disagreement).
2. **G1 (kill-bar).** SC1-eval values == reps.net_eval (the machinery
   forward pass) on the frozen λ115 query set Q(net) = V ∪ G ∪ P per net,
   both legs, plus the λ112 V2c fresh-point sweep (inside the builder).
   ANY mismatch = the run is KILLED (F3) and recorded as such.
3. **Red/green.** A seeded perturbation — one zero hinge coefficient
   flipped live (a changed support bound, per the prompt's example) —
   must (a) CHANGE both engines' op count and (b) produce ≥ 1 G1 value
   mismatch on Q(net). If either fails, the validator is insensitive →
   RUN-INVALID. Run on a declared subsample (3 LCG nets incl. a
   zero-hinge net + 3 trained nets) and recorded per net.
4. **Determinism.** Re-run a bounded subsample (5 LCG + 5 trained nets)
   in a fresh process; byte-match the per-net records (all fields;
   timing fields excepted).
5. **Machinery regressions (frozen-column checks).** LCG leg: the
   re-solved SC1 coefficients must equal the FROZEN λ112 coeffs
   (results-l112.json) string-exact, 28/28 — the strongest available
   provenance check of the copied builder on the frozen inputs; ops_D ==
   the frozen λ115 D column (24.0) and == 7w+10. Trained leg: re-derived
   W and P == the frozen exp-024 columns, 36/36; ops_D == the frozen
   ops_net column; the rebuilt nets reproduce the frozen drift values.
   Any failure = machinery-regression failure → recorded, no bar lands.

## 5. Compute plan + cost guards (honest; ≤ 20 CPU-min total, nice 19;
   ps-audit done: exp-042 (PID 78473) holds the heavy-serial slot; this
   lane runs minutes-scale at nice 19)

- **L1 (LCG leg, seconds):** the 28 frozen primaries. Substrate: the
  FROZEN λ112 coeffs (results-l112.json) for ops_SC1; the copied λ112
  machinery re-solves each form as the regression check; Q(net) per the
  λ115 convention; dual counters; ops_D via the copied eval_D + frozen
  columns.
- **L2 (trained leg, minutes):** the 36 frozen exp-024 trained nets (the
  bars' denominator). Rebuild each net via the copied census.py pipeline
  (training ~0.02 s/net per the frozen record; the drift gate re-checked);
  walls via the copied pre-table path (exp-024-measured: the pre-table
  path is tens of dim2d calls — seconds); the SC1 build (λ112 machinery
  verbatim; cell enumeration 2^W with W ≤ 15 on the trained cohort — the
  dominant cost, estimated single-digit CPU-min for the whole cohort);
  op-count + G1 as in L1.
- **The random-9 leg (context only; NOT bar-gating):** the prereg scopes
  the trained leg as the 45-net cohort but both trained bars read over
  36; the 9 random nets are run ONLY if the running CPU total stays
  under budget after the 36; any not-run net is recorded as such
  (BUDGET-EXCLUDED), never silently dropped. Their W range (6–17)
  includes the two heaviest enumerations (2^16, 2^17).
- **Per-net guards (declared):** V2a skipped above n_walls = 10 (recorded
  per net); if any single net's cell enumeration exceeds a 300 CPU-s
  soft cap, that net is halted and recorded as TIME-CAPPED-EXCLUDED with
  its partial state (F1-adjacent honest attrition; the bar denominators
  then shrink with the attrition reported — the exp-024 survivor
  discipline). No silent truncation anywhere.
- Expected total: L1 < ~2 CPU-min; L2 ~5–15 CPU-min; verification
  batteries included. If the projection is exceeded mid-run, the order
  of sacrifice is preregistered: (1) the random-9 leg, (2) V2a on
  remaining large-W nets, (3) a preregistered bounded trained subsample
  — each recorded honestly in the results layer.

## 6. Bars table (frozen; the run fills the counts; no bar-shopping)

| bar | reading (frozen) | count | FIRES? |
|---|---|---|---|
| BAR-PRIM-LOSE | ops_SC1 > ops_D on ≥ 20/28 LCG nets | **26/28** (0 ties) | **FIRES** |
| BAR-PRIM-UPSET | ops_SC1 < ops_D on ≥ 8/28 LCG nets | **2/28** (rand11 22<24, rand14 23<24) | **FALSIFIED** |
| BAR-DEADWIN | ops_SC1 < ops_D on ≥ 12/36 trained nets | **11/36** (strict <; one vote short) | **FALSIFIED** |
| BAR-DEADLOSE | ops_SC1 ≥ ops_D on ≥ 30/36 trained nets | **25/36** (23 strict > + 2 ties) | **FALSIFIED** |

Ties per the frozen §1 wording: the two trained ties (xor4-a1-s1
33==33, fold-a0-s1 31==31) count for no side on the strict bars and
for the LOSE side on the ≥ bar. **The trained side is therefore the
registered third branch**: both trained bars are falsified, no
bar-shopping, and the measured crossover supp\*(w) is the
deliverable (§7.3). **VERDICT: BAR-PRIM-LOSE FIRES — the op model's
predicted-lose reading registers the crossover's location on the
primary side; BAR-PRIM-UPSET, BAR-DEADWIN and BAR-DEADLOSE are
FALSIFIED (exact counts above; the trained leg reads intermediate).**

## 7. Results layer (registered run: results-l126.json,
## det-results.json, random9-results.json, run-output.txt)

### 7.1 Verification battery (all pre-committed checks, exact)

- **G1 kill-bar (F3 would kill the run): PASS.** 0 value mismatches
  on ALL 83,547 l1+l2 probe points (per net: the frozen λ115 query
  set Q(net) = V ∪ G ∪ P — cell vertices, the 33×33 1/4-step grid
  filtered to the certified box, 200 pinned LCG points — plus the
  λ112 V2c 9×9 fresh-point sweep inside the builder, per net, both
  legs), plus ~10.5k more on the random-9 leg. SC1-eval ==
  reps.net_eval exactly everywhere.
- **F2 dual-counter (abort, no verdict): PASS.** 0 disagreements:
  E1's structural count == E2's RF-arithmetic per-query count on
  every query of every net (mul, add, cmp AND total; div bucket 0),
  and the copied λ115 site-counter eval_D == E2's independently
  written e2_eval_D per query (counts and values).
- **Red/green (§4.3): PASS 6/6** (declared subsample: the first 3
  cohort-order nets per leg with ≥ 1 zero hinge — LCG rand02,
  rand05, rand06; trained pwl3-a0-s0, pwl3-a1-s1, pwl3-a2-s0). Each:
  both engines' counts changed (e.g. rand02 55→62) and ≥ 1271 G1
  value mismatches; perturbed F2 = 0.
- **Determinism (§4.4): PASS 10/10 byte-match** (fresh process;
  declared subsample: first 5 LCG + first 5 trained, cohort order;
  all fields, t_*/cpu timing fields excepted).
- **Machinery regressions (frozen-column checks, §4.5): ALL PASS.**
  LCG leg: re-solved SC1 coefficients == the frozen λ112 coeffs
  string-exact 28/28 (plus n_walls/n_flats/delta/pieces 28/28);
  ops_D == the frozen λ115 D column (24.0) and == 7w+10 = 24, 28/28.
  Trained leg: rebuilt nets reproduce the frozen exp-024 drift values
  EXACT-Fraction 36/36 (an end-to-end determinism check of the
  float64 training pipeline on this machine); re-derived W and P ==
  the frozen run-3 columns 36/36 (and n_cells 36/36); ops_D == the
  frozen ops_net column (31/33/42) 36/36.
- **F1 solve failures: 0** — the SC1 form solved on 36/36 trained
  nets (scope never shrank; nothing attrited from the bar
  denominators).
- **V2a:** RUN on 60 nets (28 LCG, all n_walls ≤ 7; 32 trained with
  n_walls ≤ 10 — dim S == 3+n+Σδ exact on every one); V2A-SKIPPED
  honestly recorded on the 4 declared nets above the §5 guard
  (xor4-a2-s1 W=13, fold-a2-s0 W=11, bump-a1-s0 W=11, bump-a2-s1
  W=15). V2b/V2c MANDATORY on all 64 bar-relevant nets: PASS.
- **C2/C3 exercised:** no k≥4 flat exists on any probe net
  (kge4_any false 64/64 — the star convention never triggered,
  recorded honestly); the C3 rescaled path fired for real on exactly
  one net (fold-a0-s1, a tie at 31==31 — its scale-muls are counted
  under C3 by both engines, F2=0).
- **Attrition honesty:** the only exclusion is the random-9 leg's
  rnd-a2-s2 (W=17): TIME-CAPPED-EXCLUDED at 351 CPU-s > the 300 CPU-s
  soft cap, recorded with partial state (W/P re-derived == frozen).
  That leg is context-only (never bar-gating); both bar denominators
  are intact (28/28, 36/36).

### 7.2 Per-leg readouts (mechanical; full tables in results-l126.json)

- **L1 (28 LCG primaries, ops_D = 24 uniformly):** ops_SC1 ∈
  [22, 59], median 47; supp ∈ [2, 8], median 6.0 (the op model's
  frozen guess was "median supp ≈ 5.5 live terms" — close); 26 lose /
  2 upset / 0 ties. The two upsets are the smallest-support nets
  (rand14 supp=2, 23 ops; rand11 supp=3, 22 ops).
- **L2 (36 trained nets, ops_D = 31/33/42 by arch):** ops_SC1 ∈
  [4, 133], median 40.5; supp ∈ [0, 22]; 11 win / 2 tie / 23 lose.
- **Random-9 (context only):** the 8 run nets all lose (ops_SC1
  48–134 vs ops_D 31–42); the 9th is the recorded TIME-CAP.

### 7.3 The crossover datum (the registered third branch's deliverable)

Measured crossover **supp\*(w)** — the support level at which the
canonical form stops winning compute against the direct forward pass:

- **Primary side (w=2, ops_D=24):** the form wins only at supp ≤ 3,
  and supp=3 is already mixed (rand11 22<24 wins; rand05/rand10
  30>24 and rand23 35>24 lose) — supp\* ≈ 2–3, uniform loss from
  supp=5 up. The op-model law ops_SC1 ≈ 5·supp + O(#flats) vs
  ops_D = 7w+10 predicts supp\* ≈ (24−4)/5 ≈ 4; the measured
  crossover sits BELOW the naive model because the true marginal
  cost per live term is ≈ 7 ops, not 5: C1 charges each DISTINCT
  line's 2 mul + 2 add exactly once (a live hinge pays 3 term ops +
  a 4-op line value unless its line is shared; a live generator pays
  4 term ops + shared line values), so the measured law on the
  primaries is ops_SC1 ≈ 4 + 7·supp minus line-sharing discounts —
  e.g. supp=5 → 36, supp=6 → 48, supp=7 → 47–52, supp=8 → 51–59 —
  giving supp\* ≈ (24−4)/7 ≈ 2.9, exactly the measured mixed zone.
- **Trained side (ops_D = 31/33/42):** the form wins uniformly on
  the dead floor — all 8 supp=0 nets (the fully-dead W=0 constant
  nets: ops_SC1 = 4 = the affine part alone) and both supp=2 nets;
  the first losses appear at supp=4 (0/4), with one late win at
  supp=6 against the a2 arch's ops_D=42 (fold-a2-s1, 40<42). So
  supp\*(w) ≈ 3–4 at trained tiny scale: **the canonical form is
  storage-only there — it wins compute exactly on the dead-heavy
  floor and loses everywhere else**, which is BAR-DEADLOSE's
  mechanism story made quantitative, one vote short of its frozen
  threshold.

### 7.4 Mechanism context (H022/λ116, reported; not a bar input)

All 11 DEADWIN votes carry ≥ 2 dead units (dead ∈ {2,3,5,6}); 8/11
are the all-dead supp=0 nets. The 2 ties: xor4-a1-s1 (dead=5),
fold-a0-s1 (dead=1, the C3 net). Dead-heavy structure is necessary
but not sufficient: bump-a0-s2 (dead=5) still loses (supp=8) —
deadness pays only when it kills the WALL SUPPORT (supp), not the
unit count alone.

### 7.5 Convention sensitivity (declared C1 column; REPORTED, NOT bar-gating)

Under the literal per-term reading (flat pair lines free when not
hinge-live — the frozen §3 C1 SENSITIVITY column), the counts move
to: LCG 5/28 < 8 (BAR-PRIM-UPSET still FALSIFIED) but **trained
15/36 ≥ 12 — the BAR-DEADWIN threshold would be met under the
sensitivity reading** (the 4 extra nets: bump-a1-s2 34→26,
pwl3-a1-s1 34→26, pwl3-a2-s2 49→41, xor4-a0-s2 42→26, all
vs ops_D 31–42). The PRIMARY C1 convention was frozen BEFORE the
run and gates the bars: the verdict reads FALSIFIED for BAR-DEADWIN
(11/36). The convention-dependence of that one bar is flagged here
for the adjudicator — no bar-shopping either way.

### 7.6 Cost accounting (honest)

ps-audit FIRST (run-output.txt): exp-042 PID 78473 in flight, 100%
CPU, nice 19, 329:33 CPU-min at audit — UNTOUCHED throughout; this
lane ran minutes-scale at nice 19 in the session foreground.
l1 23.1 CPU-s + l2 125.8 CPU-s = 149.2 CPU-s for both bar legs;
determinism subsample ~45 CPU-s; random-9 leg 528.3 CPU-s INCLUDING
the capped 351 CPU-s attempt. Total ≈ 12 CPU-min ≤ the 20 CPU-min
budget; no silent truncation anywhere.

## Dated log

- 2026-11-21 (late night): skeleton written and committed BEFORE any
  implementation or run (the write-first mandate). Bars frozen verbatim
  from the C-1 prereg. PENDING.
- 2026-11-21 (late night, continuation #3): two prior continuations
  exited silently with NOTHING landed after the skeleton (42ec1b3);
  diagnosis — the implementation phase was too large for one session
  turn; the fix — incremental per-phase commits. PHASE A (2a8cf80):
  the SC1 machinery copied verbatim with dated provenance headers
  (the λ112 SC1 builder + the λ115 ops model + the exp-018 walls path
  + the exp-024 trained pipeline; declared adaptations marked at
  site; smoke: rand02 == frozen λ112 coeffs string-exact, eval_D ==
  24 == 7w+10). PHASE B (985aaf3): engines E1 + E2 (zero shared
  counting code) + the G1 wiring + red/green (smoke: E1==E2,
  G1 0/1306, red/green OK). PHASE C (a58fa2b): the runner (modes
  l1/l2/random9/determinism/detcompare/all; all frozen-column gates;
  dev-smoke on trained nets + the W=15 net). PHASE D (3dcdbf5): the
  registered run — all gates PASS, G1 0/83,547, F2 0, red/green 6/6,
  determinism 10/10, random-9 8/9 + 1 TIME-CAP, results committed.
  PHASE E (this commit): the results layer + the verdict per the
  frozen bars — BAR-PRIM-LOSE FIRES 26/28; BAR-PRIM-UPSET FALSIFIED
  2/28; BAR-DEADWIN FALSIFIED 11/36; BAR-DEADLOSE FALSIFIED 25/36;
  trained leg = the registered third branch, crossover supp\*(w)
  ≈ 2–3 (primary, w=2) / 3–4 (trained tiny scale) delivered.
  Results PROVISIONAL (§28); the orchestrator adjudicates.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (night): ACCEPT — every bar count, gate, and regression re-verified first-hand from the per-net records; the frozen verdict stands (BAR-PRIM-LOSE FIRES; the other three FALSIFIED — DEADWIN one vote short at the preregistered convention); the same-net storage+compute winner hypothesis is REFUTED with the crossover law as the registrable output

First-hand re-verification performed before acceptance:

1. **All four bar counts + both sensitivity columns recounted
   independently by the orchestrator from the per-net items**:
   LCG lose 26/28, upset 2/28 (the supp-2 and supp-3 nets only),
   tie 0; trained win 11/36, lose 25/36; sensitivity 5/28 and
   15/36 — every count exact.
2. **The integrity gates:** G1 total mismatches 0 (the
   kill-bar clean across both legs); the F2 dual-counter 0
   disagreements; the frozen-column regressions 28/28 (λ112
   coefficients, λ115 D column); red/green and determinism per
   the lane's committed outputs.
3. **The crossover structure verified cell-level:** the LCG
   wins sit exactly at supp ∈ {2, 3}; the trained wins at
   supp ∈ {0 ×8, 2 ×2, 6 ×1} — and the supp=6 late win
   (fold-a2-s1, 40 < 42) is mechanically real: 6 support
   terms over only 4 used lines (line-sharing beats the
   count), correctly narrated in the report's §7.3 crossover
   law rather than hidden.
4. **The C1 convention discipline verified:** the PRIMARY
   convention (distinct-line charging) was frozen BEFORE the
   run as bar-gating, the literal per-term column pre-declared
   as a SENSITIVITY non-gating column — the lane read the
   frozen verdict (BAR-DEADWIN FALSIFIED at 11/36) and flagged
   the convention-dependence (15/36 under the sensitivity
   reading) without bar-shopping either way. Exactly the §27
   standard.
5. **The cost accounting verified honest** (the truthful
   ps-audit — exp-042 in flight at 329:33, untouched; the
   TIME-CAP honestly recorded on the non-gating random-9 leg;
   ~12 CPU-min ≤ 20 budget).

**Adjudicated results:**

- **The C-1 candidate's central hope is REFUTED: the SC1
  canonical form is NOT a same-net storage+compute winner.**
  It wins storage (the frozen λ112 datum) but LOSES compute on
  26/28 primaries (median ops_SC1 47 vs ops_D 24), and on the
  trained cohort it wins compute only on the dead-heavy floor
  (11/36: the 8 fully-dead W=0 constant nets at ops_SC1 = 4 +
  two supp=2 nets + one line-sharing supp=6 late win).
- **The registrable output is the measured crossover law** (the
  λ125 C-1 prereg's third branch, delivered): the true marginal
  cost is ≈ 7 ops per live term (C1 distinct-line charging),
  so ops_SC1 ≈ 4 + 7·supp minus line-sharing discounts vs
  ops_D = 7w+10, giving supp\* ≈ 2.9 on the primaries — the
  canonical form is storage-only at scale, compute-competitive
  exactly on the dead floor and the lowest-support strata.
- **The BAR-DEADWIN convention-dependence is recorded as a
  first-class datum** (11/36 vs 15/36 under the two frozen
  columns): the dead-strata compute story is real but sits at
  the convention boundary — any future use of the deadwin
  claim must carry both columns.

**VERDICT: ACCEPT — W6-1 lands as an honest NEGATIVE on the
compute leg with a clean measured mechanism. H030 opens at
SEED-TESTED (NEGATIVE-COMPUTE / crossover-law positive). The
phased-implementation process (five incremental commits, every
phase surviving session ends) is itself recorded as the working
fix for turn-budget-bound lanes.**
