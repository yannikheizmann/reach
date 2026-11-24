# λ150 (unit 166) — C-6 REGIME-KEY lane (λ143 wave-8 register §C-6, adjudicated "FIRE STAGGERED behind C-1", register adjudication d2d0630; C-1 LANDED — λ145 LAZY-LOSE, adjudicated e928a05 — so BOTH prereg phases fire)

- **Status**: RESULTS LANDED (dated layer below) — PROVISIONAL (§28)
  pending the orchestrator's first-hand adjudication. The skeleton below
  is the frozen preregistration (commit 02b4e52, BEFORE any
  implementation or run).
- **Fired**: 2026-11-22 (late night), by the orchestrator (λ143 wave-8
  register §C-6; the register §C-6 lines 110–117 + the register table row +
  the two adjudications read FIRST-HAND this lane).
- **Lane**: λ150 / unit 166. Results PROVISIONAL (§28 two-hands regime) until
  the orchestrator's first-hand adjudication.
- **Coexisting lanes**: exp-045 (H009) RUNNING on the heavy slot (PID-level
  live) — `experiments/exp-045-h009-skeleton-timing/` NOT touched by this
  lane; the untracked `verify-output.txt` at repo root is NOT this lane's to
  commit; targeted git add only.
- **Mode**: minutes-scale compute lane, **≤ 2 CPU-min HARD ceiling** (the
  cheapest probe in the wave-8 register), nice 19, single core.

## 0. The frozen object (transcribed from the λ143 register FIRST-HAND,
## §C-6 REGIME-KEY, `audits/lambda143-creative-candidates/report.md` lines
## 110–117 — the gating source; quoted/pointed, never paraphrased)

**§C-6 item 1 (the object), register l.112, verbatim quote of the operative
sentence:**

> "**κ_regime(N, Q) := the argmin over the measured evaluation regimes**
> {form-eval (the frozen λ126 column), compiled-S′ (the frozen λ135 column +
> derive, i.e. the Q*′ model), D (7w+10), L (frozen), R (frozen), and LAZY-S
> (C-1's column, if fired)} of the TOTAL exact ops for a declared query load
> Q — computed per net as a closed-form affine cost model from the frozen
> columns, then read as a DECISION question: **is the regime boundary
> key-decidable?** The candidate keys, all parameter-side-exact: supp (the
> stream's support size), n_functional (the κ_v count), c_geo, and their
> declared pairs."

**§C-6 item 3 (the seed probe + THE FROZEN BARS), register l.114, verbatim:**

> "Seed probe (prereg spec; ≤ 2 CPU-min, pure frozen-column join + the C-1
> column). L1 (seconds): the closed-form total-cost model per regime per net
> (compile/derive term + per-query term; the frozen columns; ties declared
> and reported as ties). L2 (seconds): the regime map over the declared Q
> grid; the key-structure test — for each candidate key and key-pair, the
> exact fraction of (net, Q) cells where the key's threshold rule matches
> the measured argmin. **Bars (frozen)**: **BAR-KEY-DECIDES**: a declared
> one- or two-parameter key predicts the measured-cheapest regime on
> ≥ 95% of (net, Q) cells, with the key parameter-side-exact — the
> representation-selection rule lands (the compile-decision rule; λ125 C-3's
> ambition, resolved at the regime level). **BAR-KEY-SCATTER**: no declared
> key reaches 95% — the regime boundaries are INTERACTION-DOMINATED
> (net-idiosyncratic geometry decides; selection requires the measurement) —
> the honest negative, complementing κ_c's class-only-0.4416 and λ131's
> feature table with a third measured "no key here" datum. Descriptive (no
> bar): the Q-crossover surface table (each net's regime ordering as Q
> varies; the SURFACE is a deliverable either way). Falsifiers: F1 a
> closed-form model disagreeing with any frozen column it was built from
> (machinery defect, STOP); F2 C-1 unfired at L2 time (the declared descope
> to the three frozen regimes — reported, never silently widened); F3 regime
> ties (declared tie-break, reported as ties). **Cost ceiling: ≤ 2 CPU-min.**"

**§C-6 item 4 (novelty pre-scan, register l.115) — the mandatory credits**
(engaged in §Credits below): the approximate LUT-inference line (LUT-NN
arXiv:2302.03213; TabConv arXiv:2404.05872; LUT Tensor Core arXiv:2408.06003)
— table-vs-matmul trade-offs, approximate and architectural, never exact
per-net regime maps with parameter-side keys; Bayat–Johansen–Jalali 2011 —
the classical online-time/memory trade-off parameterization for PWA point
location (the genre anchor; no decision-key question); arXiv:2404.12484 —
amortized inference at survey level, no exact-op accounting. Verdict
scan-grade SCOPED-NOVEL at measurement level; trap risk LOW-MEDIUM.

**§C-6 item 6 (register l.117, the firing authority):** "Disposition
recommendation: FIRE STAGGERED behind C-1 (composition-gated) — prereg
frozen now with the two-phase scope; fires with the LAZY-S column if C-1
lands, else descope-declared."

**The negative-results bar this lane must clear (register l.116, verbatim):**

> "The negative-results bar it must clear: the λ131/λ127 key negatives —
> the bars are EXACT decision-reconciliation bars (95% argmin-match), never a
> statistical R² join; BAR-KEY-SCATTER is the symmetric honest negative and
> would make the third registered 'no cheap key' datum (κ_c class-only,
> λ131 feature-table, regime scatter) — a convergent negative the programme
> can cite."

**F2 status at firing time (recorded, per the falsifier's own wording):**
C-1 FIRED and landed (λ145, adjudicated e928a05) — **both phases are live**;
L1 = the frozen-regime map, L2 = the map + the LAZY-S column (four-regime
per the firing prompt's count; six-regime per the register's own set — see
§1). The descope branch is NOT taken; this record is the F2 discharge.

## 1. Prompt-fidelity / garble check (λ100/λ101/λ135 lesson; recorded
## BEFORE any work; pre-committed resolutions, no bar-shopping)

1. **The regime-set discrepancy (declared, resolved).** The firing prompt
   says "L1 (the three frozen regimes: form-eval …, compiled-S′ …,
   D = 7w+10, with L and R frozen as declared) and L2 (adding the LAZY-S
   column … the four-regime map)". The register's own object sentence
   (l.112, quoted in §0) puts FIVE regimes in the L1 argmin — {form-eval,
   compiled-S′, D, L, R} — and six at L2 (LAZY-S added). RESOLUTION
   (pre-committed BEFORE any measurement, per the λ135 §2 precedent: the
   register row is the frozen gating source): **PRIMARY reading = the
   register's set** (L1: 5 regimes; L2: 6 regimes). **SECONDARY reading =
   the prompt-literal set** (L1: {form-eval, compiled-S′, D}; L2: + LAZY-S,
   the four-regime map). Both computed on the same per-cell cost table; the
   bars read on BOTH; any disagreement reported honestly, never shopped.
   Blast-radius note (pre-analysis, no measurement needed): L (linear scan,
   frozen means 46.31–77.49) is never an argmin on this cohort; R (route
   eval, 24–39) can only TIE D at 24 — so the two readings can differ only
   on F3 tie cells, which are reported as ties either way.
2. **The "(net, Q) cells" operationalization (declared).** The frozen bar
   text counts "(net, Q) cells" — but C-1's frozen LAZY-S column
   (`results-l145.json … surface[mixture][Q]`) is MIXTURE-PARAMETERIZED
   (the declared load family U/H/1, λ145 §4.2). The load is a declared
   PAIR (Q, mixture); the mixture dimension cannot be silently dropped and
   cannot be silently collapsed. RESOLUTION (pre-committed): **PRIMARY L2
   cell set = (net, mixture, Q)** — 28×3×4 = 336 cells; L1 cells =
   (net, Q) — 28×4 = 112 (the five L1 regimes are mixture-independent).
   **SECONDARY L2 cell set = (net, Q)** — 112 cells, with the LAZY-S column
   read per cell as the mixture-MINIMUM total (λ145's own WIN semantics:
   "∃ a declared mixture"; "C-1's column" as the measured best-case
   envelope). Both reported; the PRIMARY gates; disagreement reported.
3. **The declared Q grid (declared BEFORE any measurement).** Q ∈
   {64, 256, 1024, 4096} — inherited VERBATIM from λ145's frozen grid
   (λ143 register C-1 L2: "Q ∈ {64, 256, 1024, 4096} (declared before any
   run; 4096 sits ABOVE some Q*′, 64–1024 below all of them)"). No new grid
   is drawn: the LAZY-S column exists only at these four Q per mixture, and
   the crossover structure BEYOND the grid is closed-form descriptive
   deliverable (§5.2), never bar-gating. L1 uses the same grid (declared for
   cross-phase comparability).
4. **"D = 7w+10" pinned.** w = the last-hidden-layer width = sizes[2] = 2
   on all 28 primaries (λ126 `ops_d_expected = 7 * net.sizes[2] + 10`,
   `reg_ops_d_7w10` true 28/28; λ115 `mean_D` = 24.0 exact) → **D = 24
   exact per query on every primary**. The λ115 stored `ops_net_model` = 24
   agrees.
5. **c_geo pinned (the definitional question, resolved to the λ131
   lineage).** λ131's pinned bar-relevant definition (λ131 report:
   "all bars are evaluated on the GEOMETRIC definition (c_geo)", from
   λ127 §2.1): the number of 2D cells of the arrangement of the on-box
   wall lines within the **census box [−4,4]²** (all stored walls
   on_box = true, functional and non-functional alike, canonicalized +
   deduplicated, chord-degenerate/inert lines skipped; counted by the
   λ127 incremental formula c = 1 + Σ over placed lines (1 + #distinct
   strictly-interior crossing points)). PRIMARY key column: computed per
   primary by this formula over the κ_v on-box inventory (the κ_v
   machinery's inventory == the census wall inventory, λ134-validated
   8,821/8,821 on n_functional; this lane re-validates 200/200 vs
   `census-records-cells.jsonl` c_geo — §6). SECONDARY descriptive key
   columns (never bar-eligible, reported in the key table): λ115 `n_cells`
   (the certified-box count; λ127's three-engine calibration E1=E2=E3=
   target on ALL 40 calibration nets — geometric counting == n_cells
   exactly on the primaries' certified box), λ135 `derived_cells`,
   λ127 `calibration.json` `c_geo_walls`, λ126 `n_walls`.
6. **n_functional pinned.** The κ_v count (register: "n_functional (the
   κ_v count)"): computed by the FROZEN λ134 machinery
   (`kv_probe.py::kv_census` — exact parameter-side 1D piecewise-affine
   jump analysis on the census box [−4,4]²) on the 28 primaries'
   parameters. This lane's provenance battery: (i) 200-record spot
   re-validation vs `census-records.jsonl` census `n_functional`
   (λ134's own frozen validation was 8,821/8,821); (ii) the
   primary-loading f-check (§6 G3).
7. All other prompt facts quote-checked first-hand this lane: the λ145
   LAZY-LOSE verdict + its frozen columns (results-l145.json read; the
   five WIN nets rand05/15/10/01/25 all via the single-cell mixture at
   Q = 4096); λ126 (ops_sc1 22–59, query-independent per-net integers;
   supp); λ135 (Q*′ 2,264–143,375; derive 20,631–289,831; mean_S_derived
   exact Fraction strings); λ115 (S 15.12 mean-of-means, L 60.44, R
   24–39, D 24; perq_ops per-query (mul,add,cmp) lists).

## 2. The substrates (located first-hand; F0 checked BEFORE this skeleton)

All under `audits/`, read/pinned first-hand this lane:

- **λ126 (form-eval column)**: `results-l126.json` `legs.lcg[net]` —
  `ops_sc1` (the frozen per-net form-eval integer, query-independent),
  `ops_sc1_mul/add/cmp` (F1 sum check), `supp` (KEY), `ops_d` (= 24;
  `reg_ops_d_7w10` = true), `n_walls` (secondary key).
- **λ115 (L/R/D columns)**: `results-pointloc.json` `[net]` —
  `perq_ops["L"|"R"|"D"]` (exact per-query (mul, add, cmp) triples; the
  means are RECOMPUTED EXACTLY as Fractions — Σ(mul+add+cmp)/n_query — per
  the λ135 §3 exactness note: the stored `mean_*` float strings are display
  cross-checks, NEVER decision inputs), `n_cells` (secondary key),
  `mean_L`/`mean_R` display strings.
- **λ135 (compiled-S′ columns)**: `results-l135.json` `results[net]` —
  `derive_ops_total` (the compile/derive term), `mean_S_derived` (exact
  Fraction string; the per-query term), `Qstar_derived` (exact Fraction; F1
  recompute check), `derive_ops` (phase dict; F1 sum check),
  `derived_cells` (secondary key).
- **λ145 (the LAZY-S columns; C-1's frozen results)**:
  `results-l145.json` `results[net]` — `surface[mix][Q]`
  {`visited_slabs`, `compile_ops`, `query_ops`, `total_ops`, `per_query`}
  (the measured LAZY-S column at the frozen grid; mix ∈ {U, H, 1}),
  `global_once_ops.total`, `slab_costs[i].total_ops`,
  `sum_slab_compiles`, `lazy_all_slabs_total`, `qstar_lazy[mix]` (exact
  Fractions), `ops_sc1_frozen`/`qstar_p_frozen`/`mean_ops_p_frozen`
  (cross-join anchors vs λ126/λ135), `L0_mean_S_exact`/
  `L0_mean_R_exact`/`L0_mean_D_exact` (5-net anchors), `mix1_point`,
  `frozen_visit_slabs`.
- **The keys (κ_v)**: `audits/lambda134-wallkey-kv/kv_probe.py` (read
  first-hand; `kv_census(params_n)` — the frozen exact parameter-side
  functional-wall census on [−4,4]²), validated against
  `lambda105-census-base-rate/census-records.jsonl` (census
  `n_functional`, walls) and `lambda127-cell-census/
  census-records-cells.jsonl` (`c_geo`, joined by `par_key`).
- **The 28 primaries + frozen loaders**: exp-038 order pinned from λ135
  `l135_sform.py` l.60–61: [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10,
  11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]; nets via
  `experiments/exp-028-hinge-expansions/run_fc1.py::random_net(k)`
  (main-guard verified, the λ115/λ135/λ145 loading lineage).
- **λ145's own report** (read in full first-hand): §4.2's comparator
  convention ("The comparators are the FROZEN per-net columns (D = 24
  exact per query; ops_SC1 = the frozen λ126 per-net integer,
  query-independent; compiled-S′ total/Q = mean_S_derived +
  derive_ops_total/Q)") is INHERITED VERBATIM as this lane's cost model —
  the incumbents are never mixture-specific re-quotes.
- Machinery bring-up smokes (pre-skeleton, NO regime values measured):
  kv_census(rand02) → n_functional 6, 7 on-box walls (1.8 ms); census
  record net 1 → n_functional 2 == census 2; the c_geo counter 38/38
  exact on the census spot rows present. All recorded, none bar-relevant.

## 3. The closed-form total-cost model (per regime per net; exact
## Fractions everywhere; every join pinned to file+field)

Total cost of regime r for net N under load (Q[, mixture]):

| regime | compile/derive term | per-query term | source fields (pinned) |
|---|---|---|---|
| **form-eval** | 0 | `Q · ops_sc1(N)` | λ126 `legs.lcg[N].ops_sc1` |
| **compiled-S′** | `derive_ops_total(N)` | `Q · mean_S_derived(N)` | λ135 `results[N].derive_ops_total`, `.mean_S_derived` (exact Fraction) |
| **D** | 0 | `Q · 24` (= 7w+10, w = sizes[2] = 2) | λ115 `perq_ops["D"]` recomputed mean == 24 exact; λ126 `ops_d` |
| **L** | 0 | `Q · mean_L(N)` (exact, recomputed) | λ115 `perq_ops["L"]` |
| **R** | 0 | `Q · mean_R(N)` (exact, recomputed) | λ115 `perq_ops["R"]` |
| **LAZY-S** (L2) | — the frozen MEASURED column: `surface[mix][Q].total_ops` (= `global_once_ops.total` + Σ visited-slab `slab_costs.total_ops` + the measured mixture query ops) — | (per_query = total/Q, exact Fraction in the JSON) | λ145 `results[N].surface[mix][Q]` |

Declared notes (honest, binding):

- **compiled-S′ per-query term = the frozen exact MEAN** (`mean_S_derived`)
  — the register's own Q*′ model does exactly this (λ135:
  `Qstar_derived = derive_ops_total / (24 − mean_S_derived)`); λ145's
  comparator formula is the same affine model, inherited verbatim.
- **L and R enter with ZERO compile term** under the frozen λ115
  convention: the region rep is the STORED artifact (bytes_region), and
  λ115 §7 explicitly never amortized the machinery's rep build (wall-clock
  only; NO frozen op column exists to charge). Recorded honestly; the
  zero-compile reading is the only first-hand pinning.
- **LAZY-S is consumed as the frozen measured column** (λ145's
  `total_ops` per (mixture, Q)), not re-modeled: forcing an affine model on
  it would require inventing visitation plateaus beyond the frozen grid.
  At the four grid Qs the measured column IS the frozen column. Its
  internal consistency is F1-checked (§6).
- The incumbents (form-eval, D, L, R, compiled-S′) are **load-independent
  per-net columns** — never mixture-specific re-quotes (λ145 §4.2
  convention, inherited); the mixture-sensitivity asymmetry (LAZY's
  measured mixture totals vs the incumbents' net-wide means) is exactly
  λ145's own comparator convention.

## 4. The regime map + the key-structure test (pre-committed spec)

### 4.1 The measured winner per cell

- Cell totals: exact Fractions per §3, over the phase's regime set
  (PRIMARY/SECONDARY readings per §1.1).
- **Measured winner** w(cell) := the argmin regime by exact Fraction
  total. **Ties (F3): the full argmin SET is the winner; ties are reported
  as ties.** Declared tie-break (the single representative, for the
  fraction arithmetic and the realized rules): the register's own regime
  listing order {form-eval, compiled-S′, D, L, R, LAZY-S}.

### 4.2 The candidate keys (frozen at the register; parameter-side-exact)

- Singles: **supp** (λ126), **n_functional** (κ_v, λ134 machinery),
  **c_geo** (the λ127 §2.1 census-box geometric count, §1.5).
- Declared pairs: **(supp, n_functional)**, **(supp, c_geo)**,
  **(n_functional, c_geo)** (the λ131 near-sufficient key).
- Secondary descriptive columns (reported in the key table, NEVER
  bar-eligible): λ115 `n_cells`, λ135 `derived_cells`, λ127
  `c_geo_walls`, λ126 `n_walls`.

### 4.3 The key's threshold rule (declared operationalization)

- A threshold rule on key k may depend only on k(N) and the load slice.
  Load slices: L1 → the Q slice; L2-PRIMARY → the (mixture, Q) slice;
  L2-SECONDARY → the Q slice. Within a slice, any threshold rule is a
  function of the key value on the nets.
- **The oracle level-set rule (declared)**: within each load slice, the
  predicted regime for a net = the PLURALITY measured winner among the
  nets sharing its exact key level (level set) in that slice; plurality
  ties within a level set → the declared regime order (§4.1). This rule
  is the MAXIMAL threshold rule (the sup over all key-functions per
  slice): if it fails 95%, NO threshold rule on that key can reach 95%
  (SCATTER is then proven at the key, no post-hoc rule shopping is
  possible); if it reaches, the realized per-slice rules are reported
  explicitly as the landed decision rule (the deliverable).
- **Match**: predicted == measured winner. Tie cells: PRIMARY (lenient)
  match iff predicted ∈ the argmin set; the strict tie-broken reading
  (predicted == the §4.1 representative) reported as a secondary fraction.
- **fraction(k)** := #matched / #cells, an exact Fraction.

### 4.4 The two-way bar read (VERBATIM bars, §0; both read, never shopped)

- **BAR-KEY-DECIDES** fires iff some declared single key or declared pair
  has fraction ≥ 95/100 on the cell set (read on PRIMARY and SECONDARY
  cell sets + PRIMARY and SECONDARY regime sets; all four fractions
  reported; the register-set/PRIMARY-cell reading gates, disagreements
  reported).
- **BAR-KEY-SCATTER** fires iff no declared key or pair reaches 95% —
  given the oracle operationalization the two bars are exact complements
  on the gating reading; the descriptive Q-crossover surface lands either
  way.
- All keys' and pairs' fractions reported in full (no selection); the
  secondary descriptive columns reported but never gating.

## 5. Deliverables (frozen)

1. **The regime map**: the per-cell winner table (L1: 28×4; L2: 28×3×4
   PRIMARY + 28×4 SECONDARY) with ties flagged; the per-net regime
   ordering as Q varies.
2. **The Q-crossover surface table** (DESCRIPTIVE, no bar — the register:
   "the SURFACE is a deliverable either way"): per net, the exact
   closed-form break-evens: compiled-S′-vs-D = `Qstar_derived` (frozen
   λ135); compiled-S′-vs-form-eval = `derive_ops_total /
   (ops_sc1 − mean_S_derived)` (exact Fraction, defined when
   ops_sc1 > mean_S_derived); LAZY-vs-min(24, ops_sc1) per mixture =
   `qstar_lazy` (frozen λ145); the zero-compile ordering (argmin of
   {24, ops_sc1, mean_L, mean_R}); the grid position of each crossover
   marked.
3. **The key table**: every candidate key and pair — the exact fractions
   (all four readings), the realized per-slice rules, the per-slice
   level-set purity census.
4. **`results-l150.json`**: every value an exact Fraction/integer; floats
   display-only (F1-float: any float in a verdict path = KILL).

## 6. The verification battery (F1 checks — every consumed column
## verified against its source; any disagreement = F1 STOP)

- **F1a (λ126 internal)**: `ops_sc1 == mul+add+cmp`; `ops_d == 24 ==
  7·sizes[2]+10` — 28/28.
- **F1b (λ115 exact means)**: per-query sums recomputed from
  `perq_ops["S"|"L"|"D"|"R"]` as exact Fractions; D == 24 exact 28/28;
  float(exact means) == the stored `mean_*` display strings 28/28.
- **F1c (λ135 internal)**: `mean_S_derived` == the exact recomputation
  from `perq_ops_S`; `Qstar_derived == derive_ops_total / (24 −
  mean_S_derived)` exactly; `derive_ops_total` == the phase sums — 28/28.
- **F1d (λ145 internal)**: per (mix, Q): `total_ops == compile_ops +
  query_ops`; `compile_ops == global_once_ops.total + Σ
  slab_costs[visited].total_ops`; `per_query == total_ops / Q` exactly;
  `lazy_all_slabs_total == sum_slab_compiles + global_once_ops.total`;
  `sum_slab_compiles == Σ slab_costs[i].total_ops` — 28×3×4 and 28/28.
- **F1e (cross-joins)**: λ145 `ops_sc1_frozen` == λ126 `ops_sc1`;
  `qstar_p_frozen` == λ135 `Qstar_derived`; `mean_ops_p_frozen` ==
  λ135 `mean_S_derived`; λ145 L0 exact anchors (rand02/03/05/06/15) ==
  the λ115 recomputed exact means — 28/28 (anchors 5/5).
- **G1 (κ_v machinery spot re-validation)**: 200 census records
  (declared spot sample: the first 200 lines of `census-records.jsonl`)
  → `kv_census(params).n_functional == census n_functional` — 200/200
  required (λ134's frozen full validation: 8,821/8,821).
- **G2 (c_geo counter validation)**: the same 200 records → my λ127-formula
  count on the census's own on-box walls == `census-records-cells.jsonl`
  `c_geo` (par_key join; records absent from the 8,821 clean denominator
  are counted as N/A, never as passes) — 200/200 of the joinable required.
- **G3 (primary-loading f-check)**: the params_n handed to κ_v represent
  THE nets of the frozen columns: for every primary, `kv_probe.f_eval`
  (the κ_v machinery's own parameter-side f) == `reps.net_eval` (the
  frozen machinery ground truth) exactly, as Fractions, on a declared
  5-point exact grid per net (the box corners (±4, ±4) + the origin)
  — 28×5/28×5 required.
- **G4 (κ_v inventory sanity)**: per primary, n_functional ≤ n_walls_onbox
  ≤ |inventory|; c_geo ≥ 1; all exact.
- Determinism: the full run twice → byte-identical canonical JSON.

## 7. The falsifiers (frozen at the register, §0)

- **F1** a closed-form model disagreeing with any frozen column it was
  built from (the §6 battery) — machinery defect, STOP.
- **F2** the declared descope — NOT taken (C-1 landed); phases recorded
  (§0).
- **F3** regime ties — declared tie-break (§4.1), reported as ties; tie
  cells enumerated in the map.
- **(programme-wide F1-float)** any float in a verdict path = KILL.

## 8. Cost budget (honest, pre-committed)

≤ 2 CPU-min HARD ceiling (register), nice 19, single core, `time.process_time`
recorded. Estimate: 28 κ_v (~2 ms each) + 200 census spot κ_v (~0.1 s) +
c_geo counting (small arrangements, the 200-record spot + 28 primaries,
seconds) + pure JSON joins (trivial) — far under the ceiling. If any step
projects over, the lane halts and records — never silently shrunk.

## 9. Credits (mandatory, per the register §C-6 item 4; CANDIDATE-grade
## language only, PROVISIONAL §28)

- **LUT-NN (arXiv:2302.03213), TabConv (arXiv:2404.05872), LUT Tensor Core
  (arXiv:2408.06003)** — the approximate LUT-inference line: table-vs-
  matmul trade-offs on trained NNs, architectural and approximate; never
  exact per-net regime maps with parameter-side keys on a frozen rational
  corpus. Credited as the nearest genre; the measurement-level delta is
  the exact decision-reconciliation map.
- **Bayat–Johansen–Jalali (Automatica 2011)** — the classical
  online-time/memory trade-off PARAMETERIZATION for PWA point location
  (the genre anchor; no decision-key question there).
- **arXiv:2404.12484** — amortized inference at survey level (the
  amortization concept; no exact-op accounting).
- Inherited programme credits: TJB-2003 (Tøndel–Johansen–Bemporad)
  compiled evaluation, classical (via λ120 §29); λ145's own gate
  discharge for the LAZY column (arXiv:2510.17622 JIT-PWL — the on-demand
  genre neighbour; λ145 §9 drew the line first-hand; this lane ADDS NO
  novelty claim beyond the regime-map + key-decidability measurement —
  the LAZY column is consumed as a frozen adjudicated substrate).

## Dated log

- 2026-11-22 (late night): skeleton created and committed (WRITE-FIRST,
  BEFORE any implementation or run); substrates located first-hand; the
  §1 prompt-fidelity resolutions pre-committed; machinery bring-up smokes
  recorded (no regime values measured).
- 2026-11-22 (late night, continued — the decomposed committed chain):
  cecd948 (step 2: L1 cost-model assembly + F1 battery — 28/28 × 5 checks,
  F1 does NOT fire) → 024feba (step 3a: key columns + G1–G4 battery — all
  PASS; the c_geo reimplementation defect CAUGHT pre-use by G2, replaced
  by λ127's own frozen Engine-1 loaded importlib-direct, sha-pinned) →
  step 3b (L1 map + key test) → step 4 (L2 map + LAZY-S) → step 5 (the
  two-way bar read + the crossover surface) → THIS results layer.

---

# RESULTS LAYER (post-run; dated 2026-11-22 late night; every number
# derives from results-l150.json — reproducible via
# `nice -n 19 python3 l150_regimekey.py bars`; registered run 2.2 CPU-s
# total (measured process_time) against the ≤ 2 CPU-min HARD ceiling;
# single core, nice 19)

## 1. Verification — the full battery PASSES; no falsifier fires

- **F1 (the register's machinery falsifier): does NOT fire.** The §6
  F1a–F1e column-agreement battery passes 28/28 on every check: λ126
  internal (ops_sc1 splits; ops_d = 7w+10 = 24), λ115 exact means
  recomputed from `perq_ops` (D = 24 exact; display strings
  cross-checked), λ135 internal (mean_S_derived recomputed from
  perq_ops_S; `Qstar_derived == derive/(24 − mean)` EXACTLY; phase sums),
  λ145 internal (total == compile + query; compile == global_once +
  Σ visited slabs; per_query == total/Q; slab sums 28/28 across all
  28×3×4 surface cells), and the cross-joins (λ145's frozen quotes ==
  the λ126/λ135 columns; the L0 anchors on rand02/03/05/06/15).
- **G1 (κ_v spot re-validation): 200/200** of the clean denominator
  (226 census lines scanned to reach 200 clean records — the 4 non-clean
  lines among the first 200 are recorded as skipped, never passes;
  deviation from the skeleton's literal "first 200 lines" pin recorded
  here, never silent).
- **G2 (c_geo counter): 200/200** — via λ127's OWN frozen Engine 1
  (`count_incremental`/`canon_lines`/`box_cons`, loaded importlib-direct,
  sha pin 18f7c247…93e91). **Honest machinery datum, recorded**: this
  lane's first c_geo implementation (a fresh Zaslavsky transcription
  from the λ134 primitives) OVERCOUNTED on 5/200 spot rows — sign-only
  dedup missed λ127's scale-canonical geometric dedup, and the
  strict-interior chord semantics differ from closed-chord clipping.
  The spot check caught it BEFORE any bar-relevant use; the reimplementation
  was DISCARDED (not patched) in favour of the frozen engine — strictly
  stronger provenance (the λ147 13a6f9b idiom).
- **G3 (primary-loading f-check): 0 mismatches** (28 nets × 5 exact
  points; `kv.f_eval == reps.net_eval` as Fractions) — the parameters
  handed to κ_v are THE nets of the frozen columns.
- **G4 sanity: ok.** Determinism: the `bars` run twice → the results
  payload is byte-identical (all fields except the `cpu_seconds`
  timing record — the λ105/λ134 timing-record convention).
- **F2: discharged** (C-1 landed; both phases ran — skeleton §0).
- **F3: ties reported as ties** (declared tie-break, register regime
  order): L1 28 tie cells, L2-PRIMARY 78 — all exact {D,R} ties at
  per-query cost 24 ≡ 24 on the 4-wall nets; enumerated in the JSON.
- **F1-float: no float in any verdict path** (exact Fractions throughout;
  floats display-only).

## 2. The key columns (first per-primary measurement of the κ_v keys)

| net | supp | n_functional | c_geo(±4) | net | supp | n_functional | c_geo(±4) |
|---|---|---|---|---|---|---|---|
| rand02 | 8 | 6 | 20 | rand12 | 6 | 6 | 25 |
| rand03 | 7 | 5 | 16 | rand14 | 2 | 3 | 20 |
| rand05 | 3 | 4 | 26 | rand16 | 5 | 4 | 20 |
| rand06 | 8 | 7 | 20 | rand17 | 7 | 5 | 20 |
| rand15 | 5 | 4 | 20 | rand18 | 5 | 6 | 26 |
| rand22 | 7 | 6 | 20 | rand19 | 8 | 4 | 12 |
| rand23 | 3 | 6 | 25 | rand20 | 7 | 7 | 27 |
| rand27 | 6 | 6 | 26 | rand21 | 7 | 4 | 16 |
| rand30 | 5 | 4 | 27 | rand24 | 7 | 5 | 18 |
| rand07 | 8 | 7 | 26 | rand26 | 6 | 6 | 20 |
| rand08 | 8 | 5 | 15 | rand29 | 6 | 6 | 27 |
| rand09 | 7 | 7 | 20 | rand01 | 5 | 4 | 27 |
| rand10 | 3 | 4 | 26 | rand04 | 5 | 6 | 26 |
| rand11 | 3 | 3 | 27 | rand25 | 5 | 4 | 27 |

n_functional ranges 3–7; c_geo(±4) ranges 12–27 — a genuinely NEW
column on the primaries, distinct from every certified-box column
(n_cells 6–10; derived_cells 9–22; c_geo_walls 9–22; n_walls 3–7).

## 3. L1 — the frozen-regime map (112 (net, Q) cells)

- **Measured winners (PRIMARY 5-regime reading)**: D on 104 cells, **R
  on 8 cells — exactly rand11/rand14, all four Q** (the 3-wall nets:
  R = 5W+4 = 19/query beats form-eval's 22/23 and D's 24), 28 exact
  {D,R} tie cells (the 4-wall nets, R = 24 ≡ D). **form-eval never
  wins; compiled-S′ never wins on the grid** (Q*′ > 4096 on 26/28).
- **The register's L/R inclusion is LOAD-BEARING**: R — a column the
  firing prompt's three-regime paraphrase omits — flips the zero-compile
  boundary on the small nets. Under the SECONDARY (3-regime) reading
  the winners there become form-eval (6 cells) and compiled-S′ (2 cells:
  rand11/14@4096) — both maps reported, never merged.
- **The key-structure test (L1)**: **n_functional ALONE is a PERFECT
  decision key — 112/112 = 100%** (lenient and strict). Realized rule,
  Q-independent on the whole grid: **n_functional = 3 → R; 4–7 → D.**
  supp 27/28 ≈ 96.43% (its level-3 set is split by rand11); c_geo 13/14
  ≈ 92.86% (below the bar); ALL THREE declared pairs 112/112 (any pair
  containing n_functional is perfect). Secondary descriptive columns:
  derived_cells, c_geo_walls, n_walls also 100% at L1 (the L1 map is
  wall-count-decidable); n_cells(λ115) 13/14.
- **A λ126-law refinement, measured**: the register's mechanism cites
  supp as "already a measured single-regime predictor" (the supp* ≈ 2.9
  crossover law). At the REGIME level supp is NOT the decider (96.43%,
  below the bar at L2) — the λ131 key (n_functional) is, and the boundary
  it decides is the WALL-count boundary R = 5W+4 vs D = 24 vs ops_SC1,
  not the supp boundary.

## 4. L2 — the map + LAZY-S (C-1's frozen column)

**PRIMARY reading (register set, 6 regimes, 336 (net, mixture, Q)
cells):** winners D 306 / R 23 / **LAZY-S 7** / ties 78. The seven
LAZY-S cells: the five λ145-WIN nets at (MIX-1, Q=4096) — rand05
(also at (H,4096)), rand15, rand10, rand01, rand25 — **plus
rand14@(H,4096)**, where λ145's frozen LAZY-H column (17.96/query)
dips below every incumbent including compiled-S′ (19.93) — this lane's
independent join reproduces λ145's own §5 finding exactly. R wins every
rand11 cell and rand14 except (H,4096).

- Key fractions (L2-PRIMARY): **n_functional 330/336 = 55/56 ≈ 98.21%**;
  supp 319/336 ≈ **94.94% — a near-miss, reported**; c_geo 306/336 ≈
  91.07%; **all three declared pairs 333/336 = 111/112 ≈ 99.11%** (the
  pair resolves rand19/rand21, which supp separates).
- **The one genuinely split level set** (the interaction the SCATTER
  branch feared, measured and localized): n_functional = 4 at
  (MIX-1, Q=4096) — 5 LAZY-S winners (rand05/15/10/01/25, the λ145 WIN
  nets) vs 4 D winners (rand30/16/19/21) — plurality picks LAZY-S, the
  4 D-cells are the mismatches; plus two (H,4096) splits (level 3:
  rand11 R vs rand14 LAZY; level 4: rand05 LAZY vs 8 D).

**SECONDARY reading (prompt-literal four-regime set, 112 (net, Q)
cells, LAZY at its mixture-minimum envelope):** winners D 99 / form-eval
6 (rand11/14 at Q ≤ 1024) / LAZY-S 6 / compiled-S′ 1 (rand11@4096).
Key fractions: **n_functional 107/112 ≈ 95.54% — above the bar but
THIN**; all three pairs 110/112 = 55/56 ≈ 98.21%; supp 13/14 ≈ 92.86%;
c_geo 99/112 ≈ 88.39%. The realized four-regime rule: n_functional = 3
→ form-eval below Q*′, compiled-S′ at Q = 4096; n_functional = 4 → D
except LAZY-S at Q = 4096 (single-slab concentration); ≥ 5 → D
everywhere.

## 5. THE BAR READ (the frozen bars, §0, read both ways — never shopped)

- **BAR-KEY-DECIDES: FIRES on ALL FOUR readings** (PROVISIONAL, §28):
  L1-PRIMARY 100% (n_functional and every pair containing it), L1
  -SECONDARY 100%, L2-PRIMARY 111/112 ≈ 99.11% (all three declared
  pairs), L2-SECONDARY 55/56 ≈ 98.21% (all three pairs). The
  representation-selection rule lands — λ125 C-3's ambition, resolved at
  the regime level: **κ_regime on this cohort is a function of
  n_functional (the κ_v count, parameter-side-exact at ~2 ms/net),
  Q-independent except at the top of the frozen grid, where exactly two
  mixture-dependent exceptions appear.**
- **BAR-KEY-SCATTER: does NOT fire on any reading.** The honest
  near-misses are reported in full: supp alone (the λ126 single-regime
  predictor) misses at L2-PRIMARY by 319/336 ≈ 94.94% < 95%, and c_geo
  misses everywhere — the census-box cell count does not decide the
  regime map (a NEW negative for the c_geo column specifically,
  complementing λ131's feature table where n_functional → c_geo at
  R² 0.9728: the KEY decides the map, its R²-target does not).
- **Honest scope boundary on the DECIDES verdict (binding on any
  restatement)**: the map is measured on the frozen grid Q ≤ 4096,
  where compile terms never win except on rand11/rand14 (the only nets
  with Q*′ inside the grid: 2,570.9 and 2,264.0 — reproduced from the
  frozen λ135 column by this lane's independent join). At this scale
  the "compile-decision rule" the bar lands is a DON'T-COMPILE rule
  with a zero-compile boundary: route-eval (R) on 3-wall nets, D
  elsewhere, LAZY-S only under single-slab concentration on the five
  λ145-WIN nets (+ rand14 at half-box). The compile side of the map
  (compiled-S′ vs D above Q*′) is closed-form descriptive deliverable
  (§6) — it does not gate the bar and was not re-measured beyond the
  grid.

## 6. The Q-crossover surface (descriptive, no bar — deliverable either way)

Per-net rows in results-l150.json (`bars.q_crossover_surface`), all
exact Fractions. The structure, in brief:

- **Zero-compile ordering**: argmin{ops_SC1, 24, mean_L, mean_R} = D on
  26/28 nets, R = 19 on rand11/rand14; the 4-wall nets sit at the exact
  D ≡ R = 24 boundary (the 78+28 tie cells).
- **Q*′ (compiled-S′ vs D, frozen λ135)**: 2,264.0 (rand14) and 2,570.9
  (rand11) INSIDE the grid; 4,489–143,375 above it on the other 26 —
  the grid top 4096 crosses Q*′ on exactly the two 3-wall nets.
- **compiled-S′ vs form-eval**: derive/(ops_SC1 − ops′) — 877–15,795,
  inside the grid only on rand11 (≈ 3,414) and rand14 (≈ 2,543).
- **LAZY crossovers (frozen λ145 qstar_lazy)**: inside the grid only on
  the small-wall nets (rand11 MIX-1 3,514; rand14 MIX-1 2,529 / H 1,890
  / U 3,775; rand05 H 4,050 — the three λ145-registered in-grid cells,
  reproduced); all others above the grid top.
- **The regime ordering as Q varies, per net (the SURFACE)**: on 21/28
  nets the ordering is constant across the whole measured scale —
  D (tie R on the 4-wall nets) everywhere on the grid, compiled-S′
  crossing D only at Q*′ far above it, LAZY-S crossing nothing in-grid.
  On rand11/rand14 the surface is genuinely graded: R (or form-eval in
  the 4-regime reading) → compiled-S′/LAZY at the top of the grid; on
  the five λ145-WIN nets LAZY-S enters only at (MIX-1, 4096).

## 7. Novelty / credits (CANDIDATE-grade, PROVISIONAL §28)

- **LUT-NN (arXiv:2302.03213) / TabConv (arXiv:2404.05872) / LUT Tensor
  Core (arXiv:2408.06003)** — the approximate table-vs-matmul
  trade-off line: architectural, approximate, float-side; none measures
  an exact per-net regime map with parameter-side keys on a frozen
  rational corpus. This lane's delta is the decision-grade measurement:
  the argmin over SIX measured evaluation regimes as an exact decision
  object, with a two-way 95% bar on a declared key family.
- **Bayat–Johansen–Jalali (Automatica 2011)** — the classical
  online-time/memory trade-off PARAMETERIZATION for PWA point location;
  the genre anchor. The decision-KEY question (is the trade-off surface
  a function of cheap parameter-side keys?) is not posed there; here it
  is answered measurably (and the answer is affirmative at this scale,
  via the functional-wall count).
- **arXiv:2404.12484** — amortized inference at survey level: the
  amortization concept without exact-op accounting; this lane's Q*′ /
  qstar_lazy / Q-crossover surface is the exact-op version of the
  amortization threshold question.
- **TJB-2003** (compiled evaluation, classical, via λ120 §29) and
  **λ145's gate discharge** (arXiv:2510.17622 JIT-PWL — the on-demand
  genre neighbour) — inherited; this lane adds no claim beyond the
  regime-map + key-decidability measurement on frozen adjudicated
  columns.
- **λ131's n_functional (the κ_v count)** is the measured winner of the
  key race — the register's "strongest parameter-side structural key"
  LIFTS from the R² feature table to the exact decision-reconciliation
  bar; this is the constructive companion to the λ131/λ127 key
  negatives the register named as the bar to clear (there the keys
  failed; here the same family is read as an EXACT argmin-match, and
  n_functional clears 95% on every reading while supp and c_geo do
  not).

## 8. Deviations recorded (honest, complete)

1. The G1/G2 spot sample scanned 226 census lines to reach 200
   clean-denominator records (4 of the first 200 lines are non-clean) —
   recorded in the JSON (`skipped_non_clean`), never silent.
2. The c_geo reimplementation defect + replacement by λ127's frozen
   Engine-1 (§1 above) — caught by the pre-committed spot check before
   any bar-relevant use.
3. The dual regime-set/cell-set readings were resolved EXACTLY as
   pre-committed in the skeleton §1 (register-set PRIMARY /
   prompt-literal SECONDARY; both computed; the bars read on both; the
   verdict agrees across all four readings).

---

## ORCHESTRATOR DATED ADJUDICATION LAYER (2026-11-22, ~01:55 CET) —
## λ150 ADJUDICATED ACCEPT: **BAR-KEY-DECIDES FIRES on all four readings;
## BAR-KEY-SCATTER does not fire** — every load-bearing number re-verified
## on the orchestrator's own independent route

**VERDICT: ADJUDICATED ACCEPT (CANDIDATE-grade).** The orchestrator rebuilt
the entire lane output from the frozen sources with its own code before
accepting:

1. **Machinery and keys.** All four sha pins re-verified at load
   (kv_probe 7f002402…, run_fc1 a1e7fffb…, reps 25b56075…, cellcensus
   18f7c247…); the 28 primaries reloaded via fc1.random_net and the key
   columns REBUILT via λ134's kv_census and λ127's frozen Engine-1:
   **n_functional 28/28, c_geo 28/28, n_walls_onbox 28/28 byte-identical
   to the lane's keys dict; supp vs λ126 28/28.** (The lane's G2 catch —
   discarding its own c_geo reimplementation for the frozen engine —
   was the right call.)
2. **The cost model rebuilt from frozen columns.** form-eval = Q·ops_sc1
   (λ126); D = Q·24 (7w+10, w = sizes[2] = 2, uniform); L = Q·(Σ perq_L
   / 1306) (λ115 — the rand02@Q=64 total 2262272/653 reproduces exactly);
   R = Q·(5W+4) (28/28 formula check against λ126 walls ∧ λ115 mean_R);
   compiled-S′ = derive_ops_total + Q·mean_S_derived (λ135 — the affine
   fit gives C = 289,831 and s = 14344/653 EXACTLY, and C/(24−s)
   reproduces λ135's Qstar_derived = 189259643/1328 identically);
   LAZY-S = λ145's frozen measured surface totals.
3. **All 672 map cells agree** (L1-primary 112, L1-secondary 112,
   L2-primary 336, L2-secondary 112): the orchestrator's per-cell
   winners AND representatives are identical to the lane's — zero
   disagreements.
4. **The oracle level-set key test re-run** with the declared plurality
   rule: **all 24 fractions (6 keys/pairs × 4 readings) reproduce to the
   exact Fraction** (the orchestrator's "1/1" vs the lane's "1" is
   display-only). The mismatch lists are identical cell-by-cell:
   6 cells for n_functional at L2-PRIMARY (rand05@H, rand14@H,
   rand30/16/19/21@1, all Q=4096); 3 cells for every pair key at
   L2-PRIMARY (rand05@H, rand15@1, rand30@1); 2 cells at L2-SECONDARY
   (rand15, rand30).
5. **Structural claims verified**: Q*′ inside-grid EXACTLY {rand11,
   rand14}, both 3-wall nets (R = 19/query); zero-compile argmin R on
   those two and D on the other 26 (28/28); the 5 λ145-WIN nets =
   {rand05, rand15, rand10, rand01, rand25}, all n_functional = 4 ✓;
   rand14's LAZY-H@4096 dips below compiled-S′ (73,556 < 81,618) ✓; the
   tie structure (28 tie cells at L1-primary = the 7 four-wall nets × 4Q
   at D ≡ R = 24; 78 at L2-primary; 0 on the secondary readings) ✓.
6. **Integrity**: F1 not fired (the consumed-column joins re-verified by
   the rebuilds above); F2 discharged (both phases ran — C-1 landed);
   F3 clean (the orchestrator's entire recompute ran in exact Fractions);
   2.2 CPU-s ≪ the 2 CPU-min ceiling.

**PROSE CORRECTIONS (dated layer; the frozen sections above are NOT
retro-edited — the results JSON was correct all along):**

- **l.573 and l.591: the Q*′ decimals are garbled.** The exact frozen
  values are rand14 = 8946977/3951 ≈ **2,264.48** and rand11 =
  27094626/10537 ≈ **2,571.38** (both INSIDE_GRID, exactly as the JSON
  records). The prose "2,264.0" and "2,570.9" are transcription slips —
  the word "exactly" in l.573 attaches to the JOIN (which does reproduce
  exactly), not to those decimals.
- **l.592: the other-26 lower bound** is rand05's 50971879/11610 ≈
  **4,390.34**, not "4,489" (the upper bound 143,375 is correct).
- **l.561–562: "exactly two mixture-dependent exceptions" is ambiguous
  as written.** The measured censuses: the pair-key mismatches at
  L2-PRIMARY number THREE cells across TWO mixture values (rand05@H,
  rand15@1, rand30@1); at L2-SECONDARY they number TWO cells (rand15,
  rand30). Both censuses are unambiguous in the JSON and both reproduce
  on the orchestrator's route; the prose should have named its reading.

**Registered (the deliverables, now adjudicated):** the landed decision
rule — κ_regime on the frozen grid is a function of **n_functional**
(the κ_v count, parameter-side-exact): at L1 a pure Q-independent step
(3 → R; 4–7 → D); at L2 confined to the grid-top interaction pocket.
λ125 C-3's representation-selection ambition, resolved at the regime
level. The two decision-negatives: **supp does not lift** to the regime
map (319/336 ≈ 94.94% at L2-PRIMARY — the single-regime predictor), and
**c_geo misses everywhere** — a NEW column-specific negative
complementing λ131 (the key's R²-0.9728 predictor decides the map; its
R²-target does not). R's inclusion load-bearing (the 3-wall nets at
19/query flip the zero-compile boundary the supp*≈2.9 law predicted).
The DON'T-COMPILE scope boundary stands as written and is BINDING on
any restatement (grid-bound Q ≤ 4096; the compile side above Q*′ is the
descriptive surface, never bar-gating).

**Grade: CANDIDATE** (register-scoped; measured on the 28 primaries and
the frozen grid; every number re-verified here). PORTFOLIO entry to
follow. λ150 closes as a lane. The wave-8 register is now fully
adjudicated on every fired candidate (C-1 λ145, C-2 λ148, C-3 λ147,
C-4 λ149, C-6 λ150; C-5 remains scope-gated, unfired).

