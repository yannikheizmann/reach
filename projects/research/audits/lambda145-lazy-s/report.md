# λ145 (unit 161) — C-1 LAZY-S lane (λ143 wave-8 register, conservative #1, adjudicated FIRE NOW, commit d2d0630): per-slab, on-demand compilation of the canonical stream — the load-adaptive amortization surface

- **Status**: IN PROGRESS — preregistration skeleton (this document) committed
  FIRST per the write-first mandate, BEFORE any implementation or run.
- **Fired**: 2026-11-22 (late evening), by the orchestrator (λ143 wave-8
  register C-1, conservative #1; the register + the adjudication layer read
  FIRST-HAND this lane in full).
- **Lane**: λ145 / unit 161. Results PROVISIONAL (§28 two-hands regime) until
  the orchestrator's first-hand adjudication.
- **Coexisting lanes**: λ144 (exp-043 second hand, minutes) — its untracked
  files are NOT mine; the targeted-git-add discipline binds every commit.
- **Mode**: minutes-scale compute lane (≤ 15 CPU-min total, nice 19; ps-audit
  done at lane start: clean — no heavy jobs in flight; exp-044 has already
  landed per its CRITIC-PROTOCOL registration).

## 0. THE MANDATORY GATE (binding, at the head) — arXiv:2510.17622

The wave's highest-stakes flag. **arXiv:2510.17622 (Oct 2025), "Just-In-Time
Piecewise-Linear Semantics for ReLU-type Networks"** (surfaced by the λ143
scan; NOT read first-hand by λ143) must be read FIRST-HAND — the full text
fetched — BEFORE any novelty/FINDING prose in this lane. The discharge layer
(to land in §G below, before any results prose) must state precisely:

1. ITS measured object (what it measures, on what cohort, with what
   accounting);
2. what it does NOT measure — the line drawn against THIS lane's object:
   exact per-slab compile/op accounting on a frozen rational 2D corpus
   (the 28 LCG primaries), with per-net decision-grade two-way bars, against
   frozen measured comparator columns (D, form-eval ops_SC1, compiled-S′ +
   derive, Q*′), from a stored canonical byte stream;
3. **THE STOP CONDITION (F3)**: if its object subsumes lazy per-region
   compilation of canonical streams with exact op accounting — STOP, record,
   report; do NOT proceed to FINDING prose.

Credits MANDATORY in any novelty prose (register + adjudication): **Bayat–
Johansen–Jalali, Automatica 2011** (the online-time/memory trade-off genre
for PWA point location) + **TJB-2003 (Tøndel–Johansen–Bemporad)** (compiled
evaluation, classical via λ120 §29); λ135 additionally credits Lee–Preparata
1977 / Sarnak–Tarjan 1986 / Kirkpatrick 1983 (inherited) and engages
arXiv:2611.20346 per its own gate.

Gate plan (order binding): skeleton committed → **gate read (full text)** →
implementation → run → results prose (novelty prose only AFTER the gate
discharge layer is committed).

## 1. The object (frozen, transcribed from the λ143 register C-1 + the firing prompt)

**LAZY-S(N) := the on-demand point-location policy that stores ONLY the
FING-SC1 byte stream** (the λ112 serialization, bytes_SC1 — the frozen 21%
storage win intact) **and compiles the point-location structure PER SLAB,
ON FIRST VISIT**: for a query (x, y), the slab containing x is identified;
if that slab's cell intervals are not yet cached, they are derived on the
fly (the λ135 cell-derivation machinery restricted to one slab); the query
then completes by binary search within the slab. NO global compile. The
measured object is the **amortization surface**: total ops (slab-derives as
visited + per-query searches) / Q, as a function of the query load Q and a
DECLARED mixture family over the certified box, under the frozen λ115
exact-op convention (rational mul+add+cmp; dual counters; div tallied
separately for compile). The third evaluation regime: between λ126's
form-eval (zero compile, per-net constant ops_SC1, median 47 — loses to D
26/28) and λ135's fully-compiled S′ (ops′ 14.89–21.98 — beats D on 28/28,
but derive 20,631–289,831 ops = 33–237× λ115's build, amortized only over
Q*′ = 2,264–143,375 queries). The question: whether PARTIAL compilation
buys the compiled win at realistic small Q for concentrated loads —
whether the amortization threshold becomes LOAD-ADAPTIVE rather than a
single per-net constant.

SCOPE (frozen, binding): the 28 LCG primaries (exp-038 NETS list,
[2,2,2,1]); the λ112 streams + λ115 S/R/D columns + query sets + op
convention + λ126 ops_SC1 column + λ135 derive/ops′/Q*′ columns, all
frozen joins; exact op counts only; 2D; NO wall-clock claim (§27); NO
trained-scale inference claim anywhere. The declared distinction
(register, binding): LAZY-S changes WHEN/WHERE compilation happens — NOT
the structure's granularity (the H024 piece-level variant stays unqueued;
no gluing anywhere in the derive path).

## 2. THE FROZEN BARS (transcribed VERBATIM from the λ143 register §4 C-1
item 3 + the register table row; two-way, no bar-shopping; thresholds
numeric and frozen at THIS commit)

- **BAR-LAZY-WIN**: "on ≥ 20/28 primaries there EXISTS a declared mixture
  and a Q below that net's Q*′ with LAZY-S total/Q < 24 AND < ops_SC1 —
  partial compilation wins below the full-compile amortization threshold:
  the both-axes winner's compute claim extends to small concentrated loads
  (the Q*′ problem dissolves for those loads)."
- **BAR-LAZY-LOSE**: "on ≥ 20/28, at EVERY declared mixture and Q, LAZY-S
  total/Q ≥ min(ops_D, ops_SC1) — partial compilation never pays at this
  scale; compile is all-or-nothing (a registrable BOUNDARY on the
  on-demand paradigm: the slab structure's per-query search cost already
  consumes the derived win). Both outcomes registrable; no third branch
  (the middle zone is reported as the graded surface, never elevated)."
- **G1 VALUE KILL-BAR** (register L1, binding): "any value mismatch vs
  the machinery forward pass on the frozen λ115/λ135 query sets + a fresh
  exact grid = KILL: the partial derivation is wrong" — operationalized:
  every LAZY-S evaluation (per-slab compiled structure, cached slabs)
  must equal `reps.net_eval` exactly, as Fractions, on (a) the FULL
  frozen λ115 query set Q(net), (b) every mixture query point of every
  declared mixture at every grid Q (all 28 nets), and (c) a fresh exact
  grid (the 81-point λ112-style sweep at M·F(i−4,4), i,j ∈ 0..8 — the
  λ135 G0 convention). ANY mismatch on ANY net = KILL (all bars moot,
  reported as such with the per-net evidence).
- **L0 CALIBRATION** (register L0, binding): "calibration — reproduce
  λ115's frozen R and S columns on a 5-net audit subsample (machinery
  provenance; any divergence = STOP)" — operationalized below (§5 L0);
  any divergence = STOP, record (machinery defect).
- **The Q grid** (register L2, frozen): Q ∈ {64, 256, 1024, 4096}
  ("declared before any run; 4096 sits ABOVE some Q*′, 64–1024 below all
  of them").
- **The declared mixture family** (register object text: "uniform /
  concentrated-in-a-declared-fraction / adversarial single-cell") — MY
  operationalization, pre-committed in §4 BEFORE any measurement; never
  silently re-drawn (register F3: "the WIN branch must hold at every
  declared mixture in its class or name the mixture").

## 3. The substrates (located first-hand; F0 checked BEFORE this skeleton)

All under `audits/`, read/pinned first-hand this lane:

- **λ135 (the derive machinery + the per-net table)**:
  `audits/lambda135-s-form/report.md` (ALL layers incl. the adjudication)
  + `l135_sform.py` (read in full: build_stream, parse_stream,
  reconstruct_gens, make_f_stream, enumerate_cells, fit_terms,
  derive_structure(_cf), build_structure, eval_S, eval_D, eval anchors,
  the CF wrapper, cells_of, box_cons, cons_for, cell_vertices,
  cell_edge_pieces, merge_intervals (the dated FIXED merge — binding: the
  λ115 committed merge had the chain-drop, value-invisible on λ115's
  cohort, corrupting full-certified-box derived cells pre-fix),
  make_queries, lcg_stream) + `results-l135.json` (per-net: mean_S_derived
  (exact Fraction string), derive_ops phase decomposition + total,
  Qstar_derived (exact Fraction), derived_slabs, derived_sum_seps,
  derived_cells, perq_ops_S, n_query, q_counts, g1_pass1 — the frozen
  comparator/column source).
- **λ115 (the S/R/D columns + query sets + op convention)**:
  `audits/lambda115-point-location/report.md` + `results-pointloc.json`
  (per-net: mean_S/mean_D/mean_R float strings + perq_ops per-query
  (mul,add,cmp) lists for S/L/D/R/B — the exact frozen columns, recomputed
  exactly as Fractions per the λ135 §3 exactness note; ops_net_model = 24
  exact; build_ops_total; Qstar; n_slabs; sum_seps) +
  `run_pointloc.py` (eval_R read first-hand this lane — the exp-018 region
  dense-pattern evaluation, the L0 R-column target).
- **λ126 (the form-eval column)**: `audits/lambda126-canon-eval/report.md`
  + `results-l126.json` legs.lcg (per-net: ops_sc1 — **query-INDEPENDENT**
  (branch-free evaluation, report §3/C4: "a per-net integer, reported with
  the (mul, add, cmp) split"), range 22–59 on the 28 primaries; supp;
  reg_* anchors all true). The comparator "form-eval" = this frozen
  per-net integer; it is NOT recomputed by this lane (frozen join).
- **λ112 (the stream + storage columns)**:
  `audits/lambda112-bytes-sc1-census/report.md` +
  `results-l112.json` (per-net coefficients as canonical Fraction
  STRINGS, bytes_SC1, bytes_region, n_walls, flats, M, n_cells_dimS,
  kge4_any) + the serializer lineage via λ135's copies.
- **The streams**: NOT stored as raw strings (the λ135 §3 reconstruction
  declaration, inherited verbatim): the frozen FING-SC1 stream per net is
  reconstructed by the frozen λ112 serialization path (rep build via the
  frozen loaders → walls in the frozen rep's sorted order → ser1), pinned
  against the frozen anchors (bytes_SC1 == frozen 28/28; coeffs
  string-exact 28/28; n_walls/n_flats/delta/flats/M/kge4_any == frozen
  28/28). Substrate reconstruction cost is NOT part of any compile cost
  (the stream is frozen data).
- **Frozen loaders**: `experiments/exp-028-hinge-expansions/run_fc1.py`
  (main-guard verified by λ115/λ135; re-verified by grep this lane) →
  `experiments/exp-018-exact-rep-efficiency/reps.py` (reps.build,
  net_eval, the region rep — the L0 R-column machinery + the G1 ground
  truth). `probe_l92.py` is NEVER imported; `l78-fg-p1-verify2.py` is
  NEVER imported (stateful module-level execution).
- **The λ143 register + adjudication**: `audits/lambda143-creative-candidates/report.md`
  §C-1 + the register table row + the ORCHESTRATOR ADJUDICATION layer —
  the firing authority; the bars above are its verbatim text.

## 4. The operationalization (MY pre-committed choices, frozen at THIS
commit — the mixture family, the per-slab compile cost model, the Q grid,
the samplers, the accounting)

### 4.1 The per-slab compile cost model (the λ135 machinery restricted to one slab)

The LAZY-S machinery per net, reading ONLY the parsed frozen stream
(lines + M + affine triple + hinge coefficients + flat entries + the
frozen public λ103 generator rule — no net, no region rep inside any
compile path):

- **GLOBAL-ONCE steps** (charged ONCE per net, at the FIRST slab
  compilation; reported separately as `global_once_ops`):
  - **G-D2**: generator reconstruction from the stored flat entries —
    λ135's D2 verbatim (sc1_gens_for_flat per entry; exactly one k=3
    generator per entry; the frozen cohort is all k=3, kge4_any false
    28/28 — a k≥4 star detection HALTs + records). Needed before any
    affine fit can run (f_stream); a lazy compiler computes it once and
    caches — charged once, never per slab.
  - **G-BS**: the slab-boundary set `bs` = sorted({−M, M} ∪ {x : (x, y)
    an in-box pairwise intersection of the constraint lines
    walls ∪ the 4 box lines}) — computed by exact pairwise intersection
    (det ≠ 0) + box feasibility, WITHOUT any cell enumeration. STRUCTURE
    CLAIM (verified per net, see §5): this bs equals the λ135 global
    derived structure's bs on every net (every cell vertex is an in-box
    pairwise intersection, and conversely every in-box pairwise
    intersection is a vertex of an adjacent full-dim cell). The query's
    slab routing (binary search over bs) is global and identical to
    λ115/λ135's eval_S — so per-query ops are directly comparable to the
    frozen columns.
- **PER-SLAB compile** (charged PER SLAB on FIRST VISIT; cached; every
  slab of every net is compiled exactly once this run so the full
  per-slab cost column exists — mixtures charge only the slabs they
  actually visit):
  - **S-D4**: enumerate the full-dim cells of the arrangement of the
    stream's stored wall lines on the CLIPPED certified box
    [−M, M]² ∩ {b₀ ≤ x ≤ b₁} (cells_of with the 6-constraint box:
    box_cons(M) + (−1,0,b₀) + (1,0,−b₁)) — the λ135 D4 machinery
    restricted to the slab window; zero-hinge walls INCLUDED; NO gluing.
  - **S-D5**: per clipped cell, the exact 3-point Cramer affine fit from
    the stream expansion + the FULL affinity verification (every other
    interior centroid-to-vertex midpoint, every polygon edge-midpoint,
    every polygon vertex) — the λ135 D5 verbatim on the clipped polygon.
    Any affinity failure = KILL-grade, recorded (never bypassed).
  - **S-D6**: the slab's separator arrays — the clipped cells' edge
    pieces (cell_edge_pieces; vertical edges skipped per the slab
    convention), the λ135-FIXED merge_intervals, vertex-splits strictly
    inside the window, y-at-slab-midpoint sort, the BG2 trapezoid-sample
    uniqueness assert against the CLIPPED cells, the BG3 strict in-slab
    y-order assert. Output: the slab's separator array + trapezoid→
    (term) map — verified per net per slab to EQUAL the λ135 global
    derived structure's slab (array equality; term equality per
    trapezoid — see §5).
- **PER-QUERY**: eval_S verbatim (slab binary search over the global bs;
  separator binary search in the cached slab; affine term) — site
  counters + the CF dual counter per query.
- **ACCOUNTING**: compile ops are CF-counted (mul+add+cmp; the div tally
  reported separately exactly as λ115/λ135's build/derive convention);
  per-query ops are site-counted with per-query CF agreement required.
  LAZY total for (net, mixture, Q) := global_once_ops
  + Σ_{visited slabs} slab_compile_ops[s] + Σ_{k<Q} per_query_ops[k]
  — exact integers throughout; the surface entry is total/Q as an exact
  Fraction.

This model is the CONSERVATIVE reading of "the λ135 cell-derivation
machinery restricted to one slab": no lane-invented cheap machinery — the
per-slab derive re-runs the frozen pipeline on a clipped box, which is
dearer per slab than a global derive amortized over all slabs (clipping
adds constraints but does not shrink the 2^n combo enumeration). The
honest consequence, reported as its own datum: compiling ALL slabs lazily
costs MORE than one global compile (Σ per-slab + global_once vs
derive_ops_total, per net).

### 4.2 The declared mixture family (three classes; deterministic; exact)

Query points are exact Fractions; the sampler is the frozen lcg_stream
generator (λ115's, verbatim) seeded with the pinned seed **20261122**
(distinct from λ115's frozen query seed 20261121), fresh per (net,
mixture); the load of size Q is the PREFIX of length Q of the mixture's
point sequence (declared NESTING: the Q ∈ grid loads are prefixes, so
visitation is monotone in Q and the surface is a clean function of Q).

- **MIX-U (uniform over the certified box)**: x₁ = M·F(r₁ mod 1281 − 640, 640),
  x₂ = M·F(r₂ mod 1281 − 640, 640) — a uniform 1/640·M-spaced grid sample
  over [−M, M]²; every slab is visitable; the eager/lazy mixture is
  "all slabs eventually eager".
- **MIX-H (concentrated in a declared fraction)**: x₁ = M·F(r₁ mod 641 − 640, 640)
  ∈ [−M, 0] (the declared fraction: the LEFT HALF of the box width), x₂ as
  MIX-U — only slabs intersecting [−M, 0] are visited; the mixture is
  "half the box eager".
- **MIX-1 (adversarial single-cell)**: all Q queries at ONE declared
  point: the point of the frozen λ115 query set Q(net) at which the
  DERIVED structure's per-query op count is MAXIMAL (the adversarial
  worst-case per-query point for LAZY-S; the maximizer is taken over the
  frozen λ135 perq_ops_S column == this lane's recomputed per-query ops
  on the rebuilt global derived structure — the two are asserted equal
  per net first); ties → the lexicographically smallest point. The load
  concentrates in that point's slab and cell — the minimal-compile,
  maximal-per-query-cost corner of the surface; the mixture is "exactly
  one slab ever eager".

No other mixture exists in this prereg; any WIN evidence names its
mixture (register F3). The comparators are the FROZEN per-net columns
(D = 24 exact per query; ops_SC1 = the frozen λ126 per-net integer,
query-independent; compiled-S′ total/Q = mean_S_derived +
derive_ops_total/Q, the frozen λ135 columns) — never mixture-specific
re-quotes of the incumbents.

### 4.3 The bar arithmetic (pre-committed)

Per net, per mixture, per Q ∈ {64, 256, 1024, 4096}:
- **WIN(net)** := ∃ mixture ∈ {U, H, 1}, ∃ Q ∈ grid : Q < Q*′(net) AND
  LAZY_total/Q < 24 AND LAZY_total/Q < ops_SC1(net) (exact Fractions;
  Q*′ = the frozen exact Fraction Qstar_derived).
- **LOSE(net)** := ∀ mixtures, ∀ Q ∈ grid : LAZY_total/Q ≥
  min(24, ops_SC1(net)) (no Q*′ qualifier — the register's LOSE text has
  none).
- **BAR-LAZY-WIN** := #{WIN} ≥ 20; **BAR-LAZY-LOSE** := #{LOSE} ≥ 20.
  Both read on the same per-net 28-row table; the middle zone (nets in
  neither) is reported as the graded surface, never elevated.
- **Descriptive (no bar, deliverable either way)**: the Q-crossover row
  per (net, mixture): Q*lazy := (global_once + Σ visited-slab compiles) /
  (min(24, ops_SC1) − mixture-mean-per-query-ops) as an exact Fraction
  (defined when the denominator is positive; reported alongside the
  frozen Q*′ and λ115's Q*), plus the compiled-S′ total/Q column and the
  slab-visit census per (mixture, Q).

## 5. The verification battery (pre-committed; every count from a battery whose controls behave)

- **L0 (the register's calibration gate; STOP on any divergence)**: on the
  5-net audit subsample (the first five primaries in the frozen order:
  rand02, rand03, rand05, rand06, rand15): rederive the λ115 cells
  (rederive_cells verbatim) + build_structure (the FIXED merge) +
  make_queries (frozen seed), then (a) eval_S per-query op lists ==
  frozen perq_ops["S"] (list equality), exact frozen mean_S agrees with
  the stored float string; (b) eval_R per-query op lists == frozen
  perq_ops["R"], exact mean_R agrees with the stored float string (eval_R
  read first-hand this lane; the rep's dense-pattern route); (c) eval_D
  per-query ops == frozen perq_ops["D"], exact mean 24. Any divergence =
  STOP, record (F2/machinery defect). Extended (also gating, machinery
  provenance): my copied λ135 derive path on the same subsample
  reproduces the frozen results-l135.json columns (derive_ops_total,
  mean_S_derived, derived_slabs, derived_sum_seps, derived_cells)
  exactly.
- **R1 (λ112 substrate regression, all 28)**: reconstructed stream
  bytes_SC1 == frozen; coeffs string-exact; n_walls/n_flats/delta/
  flats(pt+lines)/M/kge4_any == frozen (inherited λ135 build_stream
  asserts).
- **R5 (λ135 column regression, all 28)**: my rebuilt global derived
  structure evaluated on the frozen Q(net) reproduces the frozen
  perq_ops_S column per query (list equality) and the frozen exact
  mean_S_derived.
- **BS-IDENTITY (all 28)**: the lazy G-BS boundary set == the rebuilt
  global derived structure's bs (list equality). Any divergence = STOP,
  record (machinery defect — the routing structure is not
  stream-first-derivable as modeled).
- **SLAB-IDENTITY (all 28, every slab)**: each per-slab compiled
  separator array == the global derived structure's slab array; each
  trapezoid's TERM == the global structure's trapezoid term (the clipped
  cell's fitted term must equal the global cell's term — both are the
  unique affine term of f on the region). Any divergence = STOP, record.
- **G1 (the kill-bar, all 28)**: LAZY-S evaluations (cached per-slab
  structures, mixed compiled/uncompiled visitation order) ==
  `reps.net_eval` EXACTLY on (a) the full frozen Q(net), (b) EVERY
  mixture query point at every grid Q (28 nets × 3 mixtures × 5,440
  points), (c) the fresh 81-point exact grid. Any mismatch = KILL (F4),
  per-net evidence recorded, all bars moot.
- **G1.2 (dual counters)**: per-query site == CF arithmetic counts on
  every LAZY-S evaluation (0 disagreements; any = abort, register
  F2-register).
- **G1.3 (red/green validator sensitivity, all 28)**: one compiled slab's
  affine term corrupted (+1) in a copy → the LAZY-S-vs-net_eval check
  must produce ≥ 1 mismatch on the frozen Q(net); else RUN-INVALID
  (λ115/λ135 discipline).
- **V-aff (cellwise affinity, per clipped cell)**: the S-D5 verification
  points all agree; any failure = KILL-grade, recorded honestly.

## 6. The measurements (frozen plan)

1. **The per-net 28-row table**: net | M | n_walls | derived cells (frozen)
   | slabs | Σseps | per-slab compile ops (min/median/max + per-slab list
   in the JSON) | global_once_ops (G-D2 + G-BS) | Σ all-slab compiles +
   global_once vs frozen derive_ops_total | frozen ops′ | frozen mean_S |
   D | ops_SC1 | Q*′ | WIN? (the winning mixture + Q + margins, named) |
   LOSE? — all exact Fractions in the committed JSON, display floats in
   the report table.
2. **The amortization surface**: per (net, mixture, Q): visited slabs
   (census), compile total, per-query total, LAZY_total/Q, the comparators
   (24, ops_SC1, ops′ + derive/Q), the exact verdicts vs both comparators.
3. **The Q-crossover rows**: Q*lazy per (net, mixture) alongside frozen
   Q*′ (and λ115's Q*), with the grid position marked.
4. **The bar readings** (§4.3) + the graded middle zone.
5. **The gate discharge layer** (§0) — BEFORE any results/novelty prose.
6. **The novelty/credits section** (Bayat 2011 + TJB-2003 mandatory;
   Lee–Preparata/Sarnak–Tarjan/Kirkpatrick inherited; 2611.20346 per the
   λ135 gate; 2510.17622 per THIS lane's gate) — CANDIDATE-grade language
   only, PROVISIONAL §28.

## 7. Cost budget (honest, pre-committed)

≤ 15 CPU-min total (the register's cap), nice 19, single core. Estimate:
rep builds 0.1–1.4 s/net × 28 (substrate + L0/R-column machinery, ~40 s);
global derived rebuilds + R5 (plain Fractions, ~0.1 s/net); per-slab
compiles ×2 (plain cache + CF ops; the clipped enumeration is ~1.4–1.8×
the global D4 per slab, n_slabs 2–10 per net — the dominant new cost,
~1–3 s/net); mixture query loops ≈ 16,320 points/net × (eval_S site +
CF + net_eval) ≈ 10–15 s/net; G1 grids + red/green + L0 small. Projected
≈ 6–10 min wall total. If any net's measured pace projects the total over
the cap, that net is halted and recorded — never silently shrunk (no
subsample fallback is declared for this candidate; the register gave C-1
none).

## 8. The falsifiers (frozen)

- **F0** a substrate not locatable / a convention not pinnable first-hand:
  STOP, record. (Checked at skeleton time: all located — §3.)
- **F1** any float in a decision path: KILL. (Fractions everywhere in
  values, structure, and bar comparisons; floats only as display
  cross-checks against λ115's stored float strings, never decision
  inputs.)
- **F2** the L0 calibration diverges from the frozen R/S columns (or the
  extended λ135 column regression fails): STOP, record (machinery
  defect).
- **F3** the gate read (arXiv:2510.17622) subsumes the object: STOP,
  record, report — no FINDING prose.
- **F4** G1 fires on any net: KILL, record the per-net evidence.
- **(register F2-register)** dual-counter disagreement: abort.
- **(register F3-register)** mixture-family sensitivity: the WIN branch
  names its mixture; the family is never silently re-drawn.
- **(BS-/SLAB-IDENTITY)** any routing/structure divergence from the
  rebuilt global derived structure: STOP, record (machinery defect).

## 9. THE GATE — DISCHARGED (read first-hand, this lane, BEFORE any measurement or results prose)

**arXiv:2510.17622 (Duan–Liu–Zhang–Liu–Wang, "Just-In-Time Piecewise-Linear
Semantics for ReLU-type Networks", v1 20 Oct 2025)** — the FULL TEXT read
first-hand this lane (the arXiv HTML, main body + the appendix cost model
§D.4/§G). The discharge:

1. **ITS measured object (stated precisely).** A JIT symbolic semantics
   for ReLU-type networks: the network is compiled into a Symbolic
   Weighted Transducer over the (CPWL, ⊕=max, ⊗=+) function semiring
   with a shared global guard library and a lazy expression DAG
   (e-graph); three atomic refiners (ENSURE_SIGN / ENSURE_WINNER /
   ENSURE_COMMON_REFINE) insert threshold/comparator hyperplanes ONLY
   on visited GuardSets, maintaining anytime lower/upper envelopes
   (DYN-1) with exactness on locally fully refined cells (DYN-2) and
   decidability under finite refinement (DYN-6). The downstream tasks
   are verification/geometry: region/Jacobian extraction, extrema,
   exact/certified Lipschitz, LP/SOCP robustness, equivariance,
   causal influence. Its measurements are FLOAT-SIDE on trained
   models: machine-precision forward equivalence (FFN 1.13e-6, CNN
   1.36e-7, GNN 2.17e-6), local-Lipschitz vs FGSM success (Top-50
   100% vs Bottom-50 14% at ε=0.25), 85% translation-equivariance,
   permutation equivariance, Imax-guided ablations. Its cost model is
   STRUCTURAL: budgeted big-O bounds in #splits/#guards (DYN-4) and
   LP/SOCP CALL COUNTS with cache hit rates (Thm. G.2: E[#LP] ≤
   (1−h_LP)·O((B_split+B_guard+|L|)·κ·A⋆)) — "repeated visits amortize
   to sublinear cost" refers to memoized solver calls, never to
   per-query arithmetic.
2. **What it does NOT measure (the line, drawn).** NO exact rational
   op-count accounting of any compile or query path (no mul/add/cmp
   census, no per-net integers); NO storage/byte accounting (guards
   stored by library index; no byte column); NO point-location
   evaluation-regime race (its exactness is per-leaf affine collapse
   feeding LP/SOCP solvers — never a compiled per-query binary-search
   structure raced against a direct forward pass and a branch-free
   form evaluation); NO amortization surface over query loads Q (no
   per-net break-even thresholds against measured comparator columns;
   the word "amortization" there is cache-hit-rate LP counting); NO
   frozen rational corpus, NO preregistered two-way decision bars; a
   float-side prototype (scipy.linprog, tie tolerance τ), not exact
   arithmetic. Its substrate is the network itself (guards from its
   own pre-activation/comparator hyperplanes); THIS lane's substrate
   is a STORED canonical byte stream (the λ112 FING-SC1 object) whose
   compile/eval economics are the object.
3. **The STOP condition does NOT fire.** Lazy per-region compilation of
   canonical streams with exact per-slab op accounting is NOT
   subsumed. The on-demand GENRE exists on the NN side (as the λ143
   register flagged — the motivation sentence "compile first, solve
   later infeasible" is λ135's pain point verbatim in spirit);
   2510.17622 is credited as the nearest genre neighbour, with the
   measurement-level deltas above. This lane proceeds.

**Credits (mandatory, engaged in §Novelty below):** Bayat–Johansen–Jalali
(Automatica 2011) — the online-time/memory trade-off parameterization for
PWA point location, the classical trade-off-genre anchor; TJB-2003
(Tøndel–Johansen–Bemporad) — compiled evaluation, classical (the λ120
§29 gate, inherited from λ135).

---

# RESULTS LAYER (post-run; every number derives from results-l145.json
# via analysis.py — reproducible; registered run 2026-11-22 late
# evening, 82 s wall, nice 19, single CPU — far under the ≤ 15 CPU-min
# budget; smoke + bring-up probes ≈ 20 s additional)

## 1. Verification — the full battery PASSES, 28/28 nets, 0 kill-bar fires

- **28/28 nets status ok; `killbar_fails` = {}** — no G1/L0/identity
  assert fired on any net (any fire would have marked the net FAIL).
- **R1 (λ112 substrate regression) 28/28**: reconstructed streams
  byte-count == frozen bytes_SC1; coefficients string-exact; all meta
  anchors (in-run asserts).
- **R2/R4 28/28**: the frozen query sets reproduce exactly (q_counts,
  n_query); the global derived rebuild's cell count == frozen
  n_cells_dimS on every net.
- **Extended L0 (λ135 column regression) 28/28**: the global CF derive
  re-run reproduces the FROZEN λ135 derive_ops phase decomposition and
  derive_ops_total EXACTLY on every net (e.g. rand02: 289,831), and
  the CF structure equals the plain rebuild (bs/slabs/trap/terms).
- **L0 (the register's calibration gate, 5-net subsample) PASSED**:
  per-query op-list equality vs the frozen λ115 S, R, and D columns on
  rand02/03/05/06/15 (R read via eval_R, first-hand this lane); exact
  means: rand02 S = 11012/653 (= 16.8637…), R = 39, D = 24; rand03
  S = 9860/651, R = 29, D = 24; rand05 S = 17490/1301, R = 24, D = 24;
  rand06 S = 21952/1305, R = 39, D = 24; rand15 S = 19441/1301, R =
  24, D = 24 — all agreeing with the stored float strings.
- **R5 (λ135 per-query column regression) 28/28**: the rebuilt global
  derived structure reproduces the frozen perq_ops_S column PER QUERY
  (list equality), values == net_eval (G1(a): 0 mismatches on the full
  frozen Q).
- **BS-IDENTITY 28/28**: the lazy G-BS boundary set (pairwise line
  intersections, no enumeration) EQUALS the λ135 global derived
  structure's bs on every net — the slab routing is
  stream-first-derivable exactly as modeled.
- **SLAB-IDENTITY 28/28 (every slab of every net)**: each per-slab
  compiled separator array equals the global structure's slab array;
  each trapezoid TERM equals the global cell's term; the CF re-compile
  equals the plain compile (seps/terms/cons). **The per-slab
  restriction of the λ135 machinery reproduces the λ135 structure
  exactly — the lazy route is the same instrument, paid slab by slab.**
- **G1 VALUE KILL-BAR does NOT fire**: 0 value mismatches anywhere —
  the full frozen Q(net) via BOTH routes (36,490 queries × 2), every
  mixture query point (28 nets × 3 mixtures × 4,096 prefix points =
  344,064 evaluations, net_eval-anchored), and the fresh 81-point
  exact grid. All values exact Fractions (F1: no float in any decision
  path).
- **G1.2 dual counters**: site == CF arithmetic on every lazy
  evaluation (0 disagreements; the smoke-caught tuple-comparison bug
  is logged in the runner header, fixed BEFORE the registered run).
- **G1.3 red/green**: fires on every net (1–446 mismatches under term
  corruption) — the validator is not vacuous.
- **V-aff**: every clipped-cell affinity verification passed (0
  failures).

## 2. The per-net census (28 rows; exact Fractions in results-l145.json,
floats here for display; Σslabs = Σ all-slab compiles + global_once;
Q*lazy(1) = the single-slab closed-form crossover at the adversarial
point; MIX-1@4096 = LAZY total/Q at the adversarial single-cell load)

| net | nW | slabs | per-slab compile (min–max) | Σslabs | frozen derive | ops′ | ops_SC1 | Q*′ | Q*lazy(1) | MIX-1@4096 tot/Q | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rand02 | 7 | 9 | 222,748–232,963 | 2,062,018 | 289,831 | 21.97 | 55 | 142,515 | 228,750 | 78.8 | LOSE |
| rand03 | 5 | 5 | 45,647–52,189 | 249,152 | 74,583 | 16.87 | 47 | 10,468 | 7,089 | 29.1 | LOSE |
| rand05 | 4 | 5 | 20,637–25,122 | 116,966 | 39,179 | 15.08 | 30 | 4,390 | 3,708 | 23.337 | **WIN** (H@4096 23.871; 1@4096) |
| rand06 | 7 | 9 | 222,100–232,771 | 2,067,312 | 289,497 | 21.98 | 51 | 143,375 | 228,841 | 78.9 | LOSE |
| rand15 | 4 | 5 | 24,980–29,496 | 139,844 | 39,797 | 16.98 | 36 | 5,671 | 3,913 | 23.688 | **WIN** (1@4096) |
| rand22 | 7 | 10 | 205,454–222,089 | 2,162,761 | 287,290 | 20.25 | 52 | 76,712 | 225,037 | 77.9 | LOSE |
| rand23 | 6 | 10 | 98,764–112,221 | 1,074,989 | 160,586 | 19.29 | 35 | 34,122 | 114,263 | 50.9 | LOSE |
| rand27 | 6 | 8 | 103,755–112,108 | 876,442 | 158,747 | 19.06 | 48 | 32,109 | 115,850 | 51.3 | LOSE |
| rand30 | 4 | 3 | 29,065–29,574 | 89,818 | 39,157 | 16.28 | 36 | 5,069 | 4,428 | 24.57 | LOSE |
| rand07 | 7 | 8 | 210,731–222,081 | 1,746,477 | 285,818 | 19.68 | 59 | 66,208 | 225,129 | 78.0 | LOSE |
| rand08 | 7 | 6 | 219,730–221,693 | 1,328,811 | 284,272 | 20.76 | 59 | 87,727 | 112,810 | 77.1 | LOSE |
| rand09 | 7 | 7 | 212,632–222,034 | 1,541,662 | 285,422 | 19.23 | 52 | 59,799 | 112,713 | 77.0 | LOSE |
| rand10 | 4 | 4 | 21,036–25,325 | 97,645 | 39,434 | 15.22 | 30 | 4,489 | 3,895 | 23.657 | **WIN** (1@4096) |
| rand11 | 3 | 4 | 12,388–15,770 | 58,343 | 20,826 | 15.90 | 22 | 2,571 | 3,514 | 21.29 | mid (beats both only ABOVE Q*′) |
| rand12 | 6 | 10 | 98,118–111,964 | 1,070,983 | 159,810 | 20.78 | 48 | 49,594 | 113,804 | 50.8 | LOSE |
| rand14 | 3 | 2 | 15,809–15,920 | 33,509 | 20,631 | 14.89 | 23 | 2,264 | 2,529 | 20.32 | mid (beats both only ABOVE Q*′) |
| rand16 | 4 | 3 | 29,018–29,462 | 89,725 | 38,959 | 16.00 | 36 | 4,872 | 4,421 | 24.56 | LOSE |
| rand17 | 7 | 8 | 211,983–221,645 | 1,745,901 | 286,608 | 19.39 | 52 | 62,207 | 226,499 | 78.3 | LOSE |
| rand18 | 6 | 8 | 103,830–112,147 | 876,562 | 158,782 | 19.95 | 41 | 39,199 | 115,889 | 51.3 | LOSE |
| rand19 | 7 | 7 | 212,893–221,707 | 1,540,279 | 284,817 | 18.79 | 59 | 54,637 | 112,592 | 77.0 | LOSE |
| rand20 | 7 | 10 | 204,986–222,142 | 2,157,204 | 287,428 | 19.73 | 52 | 67,305 | 224,850 | 77.9 | LOSE |
| rand21 | 5 | 3 | 51,034–52,298 | 158,060 | 73,881 | 16.62 | 47 | 10,017 | 7,818 | 30.4 | LOSE |
| rand24 | 5 | 3 | 50,992–52,325 | 157,967 | 73,764 | 16.54 | 47 | 9,887 | 7,807 | 30.3 | LOSE |
| rand26 | 6 | 7 | 104,497–112,178 | 772,392 | 158,449 | 20.02 | 48 | 39,834 | 57,601 | 50.1 | LOSE |
| rand29 | 6 | 6 | 109,722–112,212 | 668,100 | 157,341 | 18.70 | 48 | 29,672 | 56,980 | 49.8 | LOSE |
| rand01 | 4 | 5 | 24,966–29,569 | 140,098 | 39,977 | 16.98 | 36 | 5,697 | 3,913 | 23.688 | **WIN** (1@4096) |
| rand04 | 6 | 6 | 109,572–112,054 | 667,893 | 157,065 | 17.63 | 41 | 24,652 | 56,872 | 49.8 | LOSE |
| rand25 | 4 | 5 | 24,953–29,547 | 139,914 | 39,708 | 16.98 | 36 | 5,658 | 3,902 | 23.669 | **WIN** (1@4096) |

(Σslabs values are lazy_all_slabs_total = Σ per-slab compiles +
global_once, exact integers in the JSON.)

## 3. The bar readings (exact-Fraction decisions; read both ways, never shopped)

- **G1 VALUE KILL-BAR: does NOT fire** (0 divergences on any net).
- **BAR-LAZY-WIN: DOES NOT FIRE — 5/28 < 20.** The WIN nets are
  rand05, rand15, rand10, rand01, rand25 — every one via the declared
  **adversarial single-cell mixture at Q = 4096** (rand05 also at
  MIX-H@4096), each with Q = 4096 < that net's Q*′ (4,390–5,697). The
  register's F3 duty: the WIN evidence NAMES its mixtures —
  **all five wins are single-slab concentration** (one adds the
  half-box), none at the uniform load. The wins are THIN: per-query
  margins vs D of 0.129–0.663 ops (23.34–23.87 vs 24); margins vs
  form-eval are comfortable (6.1–12.3 ops).
- **BAR-LAZY-LOSE: FIRES — 21/28 ≥ 20.** On 21 primaries, at EVERY
  declared mixture and EVERY grid Q, LAZY-S total/Q ≥ min(D,
  ops_SC1). **Partial compilation never pays at this scale under the
  frozen per-slab cost model: compile is all-or-nothing.** The
  register's anticipated mechanism is CONFIRMED and measured twice
  over: (i) the per-query side — the worst-case frozen-Q point costs
  16–23 ops vs D's 24 (the derived win is nearly consumed; 10/28 nets
  have worst point 23, margin exactly 1); (ii) the compile side —
  S-D4's 2^n combo enumeration does NOT shrink with the slab window
  (82% of all per-slab compile ops are enumeration), so ONE slab's
  compile costs ~0.8× the ENTIRE global derive on the big nets
  (222k–233k vs 284k–290k on the 7-wall nets).
- **The graded middle zone (reported, never elevated):** rand11 and
  rand14 BEAT both comparators at MIX-1@4096 (21.29 < 22; 20.32 < 23)
  — but 4096 > their Q*′ (2,571 / 2,264), i.e. the full compile has
  ALREADY amortized by the Q where lazy wins: the win arrives too
  late to matter. Additionally rand30 and rand16 have single-slab
  crossovers Q*lazy(1) = 4,428 / 4,421 — 8% ABOVE the frozen grid top
  (4,096) and below their Q*′: they would enter just past the grid.
  No grid was re-drawn (the grid was frozen at the skeleton commit).

## 4. The amortization surface (the measured object; per-mixture slices)

- **The compile axis (the mixture-family accounting):** global_once
  (G-D2 + G-BS) is 1,780–5,294 ops/net (tiny); the per-slab compile is
  12,388–232,963 ops (min–max within a net varies ≤ 1.28×; max rand11
  1.273). Compiling ALL slabs lazily costs 1.62–7.53× the one-shot
  global derive (mean ≈ 4.5×; rand14 2 slabs 1.62× → rand22 10 slabs
  7.53×) — the honest price of the restriction: the enumeration is
  re-paid per slab.
- **The visitation census (the load-adaptivity datum):** MIX-U@4096
  visits 2–10 slabs (near-all); MIX-H@4096 visits 1–6; MIX-1 visits
  exactly 1 on every net. The declared prefix nesting makes visitation
  monotone in Q (e.g. rand02 MIX-U: 5 → 7 → 7 → 8 slabs across
  64/256/1024/4096).
- **The per-query axis:** LAZY per-query ops ≡ the frozen λ135 ops′
  column (structure identity verified) — mean 14.89–21.98; the
  adversarial point costs 16–23 (10 nets at 23, margin-1 vs D).
- **The regime ordering that lands (descriptive):** at Q ≤ 1024 the
  surface reads form-eval (22–59/query, zero compile) and D (24,
  zero compile) strictly below every LAZY cell on 28/28 nets; the
  compiled-S′ column crosses D only at Q ≈ Q*′ (frozen); LAZY's
  single-slab cell crosses D at Q*lazy(1), which is BELOW Q*′ on
  10/28 nets (3,708–7,818 vs 4,390–10,468 — the small nets) and
  ABOVE it on 18/28 (up to 228,750 vs 142,515 on rand02 — there the
  lazy route is dominated by the global compile it was meant to
  defer). **The third regime exists as a real intermediate ONLY on
  the small-wall nets under single-slab concentration; on the
  7-wall nets it is the worst of both worlds.**

## 5. The Q-crossover rows (the exact closed-form crossovers; full table
in results-l145.json `qstar_lazy`; Q*′ = the frozen λ135 column)

MIX-1 (single-slab): Q*lazy(1) range 2,529 (rand14) – 228,841 (rand06).
BETTER than the global-compile crossover Q*′ on 10/28 (rand03, 05, 15,
30, 10, 16, 21, 24, 01, 25: 3,708–7,818 vs 4,390–10,468); WORSE on
18/28 (the enumeration-dominated nets: e.g. rand02 228,750 vs
142,515). MIX-U/MIX-H crossovers span 1,890 (rand14 H) – 580,219 (rand06 U;
e.g. rand02 MIX-U ≈ 480k): 53/56 sit above the frozen grid top,
three inside it (rand14 H 1,890; rand14 U 3,775; rand05 H 4,050).
None of the three yields a uniform-load regime change at the measured
scale: rand14's grid cells beat both comparators only at Q = 4096,
which is ABOVE its Q*′ = 2,264 — its LAZY-U cell stays above the
compiled-S′ column there (22.30 vs 19.93; its LAZY-H cell does dip
below compiled-S′, 17.96, but only in the regime the full compile
already won) — and rand05's H crossing is the already-counted §3 WIN
cell (4,096 < 4,390). No MIX-U cell undercuts the compiled-S′
per-query column on ANY net at ANY grid Q — no uniform-load regime
change lands anywhere on the measured grid.

## 6. The model boundary (honest, binding on any restatement)

The per-slab compile cost is THE frozen λ135 machinery restricted to a
clipped box (the register's own words: "the λ135 cell-derivation
machinery restricted to one slab") — the CONSERVATIVE reading,
pre-committed at the skeleton BEFORE any measurement. Its dominant
term (82%) is the brute-force 2^n combo enumeration, which does not
shrink with the window: λ135's registered caveat ("the derive's
brute-force enumeration is an implementation ceiling, not a lower
bound on a stream compiler's cost") applies PER SLAB here. A
different, lane-invented per-slab compiler (e.g. the register's
germ-route sketch: wall/box intersections at the slab, sorted, affine
pieces from sampled stream gradients) could be tens of times cheaper
and could move the LOSE reading on the small-margin nets — but that
machinery is NOT the frozen λ135 lineage, was not preregistered, and
is NOT measured. The LOSE verdict is therefore a verdict about THIS
instrument (the programme's own frozen derivation machinery, paid
slab-by-slab), not about the on-demand paradigm's mathematical floor.
Both the verdict and its boundary are registrable as they stand.

## 7. Novelty / credits (CANDIDATE-grade; the gate discharged above)

- **Bayat–Johansen–Jalali (Automatica 2011)** — MANDATORY: the
  classical online-time/memory trade-off parameterization for
  explicit-MPC point location (a preprocessing knob sweeping between
  LUT and online search). This lane measures the EXACT-op surface of
  one concrete on-demand policy on a frozen canonical-stream
  substrate, against three measured regimes with per-net two-way bars
  — the trade-off curve made decision-grade on a rational corpus.
- **TJB-2003 (Tøndel–Johansen–Bemporad)** — MANDATORY (the λ120 §29
  gate): compiling a certified polyhedral partition into a
  point-location structure is classical; nothing here claims the
  compilation idea. The measured content is the LAZY variant's
  economics under the programme's own frozen machinery.
- **arXiv:2510.17622 (JIT-PWL)** — the nearest on-demand neighbour on
  the NN side (the gate §9): guarded-CPWL-transducer JIT refinement
  with e-graph sharing, anytime envelopes, budgeted B&B, LP/SOCP
  amortization by cache hit rates — no exact op census, no storage
  axis, no per-net break-even vs measured comparators, float-side.
  The genre overlap is real (its motivation is λ135's compile-pain
  verbatim in spirit) and is credited; the measurement objects are
  disjoint per the gate's line-drawing.
- **arXiv:2611.20346** + Lee–Preparata 1977 / Sarnak–Tarjan 1986 /
  Kirkpatrick 1983 — inherited verbatim from the λ135 gate/credits.
- **λ112 / λ115 / λ126 / λ135** — the programme's own frozen
  instruments joined here (the stream; the S/R/D columns + op
  convention + query sets; the form-eval column; the derive machinery
  + ops′/Q*′ columns — the extended L0 re-verified the latter
  end-to-end this lane).

## 8. Honest scoping (CANDIDATE-grade, the small-n discipline)

1. 28 tiny [2,2,2,1] exact-rational nets, 2D, frozen cohort; exact op
   counts under the frozen λ115 convention; NO wall-clock claim (§27);
   NO trained-scale inference claim anywhere.
2. The bars were frozen at the skeleton commit (16cb14b) with the
   mixture family, samplers, Q grid, and cost model pre-committed;
   nothing was re-drawn after measurement (the rand30/rand16
   near-misses sit above the frozen grid top and are reported as the
   graded surface, not absorbed).
3. The LOSE verdict is instrument-relative (the frozen λ135 machinery
   restricted per slab; §6 boundary) — restatements must carry it.
4. The WIN branch's five nets are thin-margin (0.13–0.66 ops vs D)
   and single-slab only; no uniform-load win exists on the cohort.
5. All results PROVISIONAL (§28) until the orchestrator's first-hand
   adjudication; re-verification route: re-run `l145_lazy_s.py`
   (deterministic; wall-clock fields only will differ) and
   `analysis.py` from the committed JSON.

## Dated log (continued)

- 2026-11-22 (late evening): the gate read FIRST-HAND in full
  (2510.17622) — STOP condition not fired, the line drawn (§9), BEFORE
  any measurement. Runner implemented (assembled VERBATIM from
  l135_sform.py lines 91-1142 + self_test + eval_R from
  run_pointloc.py; ONE dated adaptation: fit_terms box=). Smoke on
  rand02 found and fixed two machinery bugs (clip-constraint swap;
  uncf tuple-vs-value — the λ135 bug-#2 species), both logged in the
  runner header, committed (3be7019) BEFORE the registered run.
  Registered run executed: 28/28 nets ok, 82 s wall, nice 19, 0 gate
  violations; results-l145.json + run-output.txt + analysis.py landed
  with this layer. **BAR-LAZY-LOSE FIRES 21/28; BAR-LAZY-WIN does not
  (5/28, all single-slab, thin); G1 clean; L0 clean.**

---

## ORCHESTRATOR ADJUDICATION — 2026-11-22 (early hours): ACCEPT — every load-bearing number recomputed EXACTLY on the orchestrator's independent route; BAR-LAZY-LOSE registered FIRED; the 14-item integrity audit verified as the discipline working

1. **The bar counts recomputed exactly from the committed
   JSON**: WIN 5/28 (rand01/05/10/15/25 — the exact set; rand05's
   win evidence verified: MIX-H@4096 = 97,777/4,096 ≈ 23.87 and
   MIX-1@4096 = 47,795/2,048 ≈ 23.34, both < 24, thin margins
   0.129–0.663 as registered); LOSE 21/28 ≥ 20 FIRES; the
   partition is COMPLETE under the frozen semantics — 5 WIN +
   21 LOSE + 2 graded-middle (rand11/rand14) = 28. The
   graded-middle reading verified: both beat their comparators at
   MIX-1@4096 but PAST their Q*′ (2,571/2,264) — the win arrives
   after full-compile amortization; reported, never elevated; the
   grid was frozen at the skeleton commit and NOT re-drawn (the
   anti-bar-shopping form).
2. **The §5 rewrite verified to the digit**: the Q*lazy span
   1,890–580,219 exact; 53/56 U/H cells above the 4,096 grid top
   exact (the orchestrator initially miscounted 74/84 by including
   MIX-1 cells — the lane's denominator was the U/H family of the
   rewritten claim, and it is correct).
3. **The compile-side mechanism verified**: the corpus-wide S-D4
   enumeration share recomputes to 0.820 = 82% exactly; one
   big-net slab ≈ 0.77× the entire global derive (rand17:
   211,983–221,645 per-slab vs 286,608 derive total) — the
   "all-or-nothing" mechanism measured as claimed.
4. **The rand17 Σslabs audit fix verified CORRECT**: the table's
   1,745,901 = lazy_all_slabs_total exactly (per-slab 1,740,688 +
   global-once 5,213) — the orchestrator's initial suspicion (a
   5,213 delta vs sum_slab_compiles) resolved as its own
   field-misread; the lane's integrity audit inserted the right
   value under the right column.
5. **The kill-bar/G1/L0 columns verified**: killbar_fails empty;
   the red/green non-vacuity asserted in-code per net; the frozen
   comparators min(D, ops_SC1) behave as specified (rand11/14's
   comparators 22/23 = the ops_SC1 side).
6. **The 14-item integrity audit ACCEPTED as the §28 discipline
   working**: display-vs-JSON transcription slips machine-diffed
   and fixed BEFORE commit; the one false prose claim (the U/H
   crossover span) rewritten to the measured values with the
   conclusion surviving for the verified reason. This is the
   honest form — the audit trail itself is committed, not
   smoothed over.
7. **The gate layer (2510.17622) verified present at the head**
   (§0, committed before the results): first-hand discharged,
   its object delimited (float-side JIT SWT semantics with
   LP/SOCP cache-amortization bounds — no exact op census, no
   storage axis, no per-net break-even); STOP did not fire;
   credited as the nearest genre neighbour.

**REGISTERED READING (CANDIDATE-grade; the honest boundary
binding)**: BAR-LAZY-LOSE FIRES 21/28 — partial compilation
never pays at this scale under the frozen per-slab cost model;
compile is all-or-nothing (the 2^n enumeration does not shrink
with the slab window; one big-net slab ≈ 0.8× the entire global
derive). The win column is measured but below the bar (5/28,
all single-slab concentration, thin margins vs D, all at Q <
the net's Q*′); the graded middle (2 nets) wins only past
amortization. λ135's Q*′ pain point is NOT relieved by per-slab
laziness — the decisive negative at this scope. CAVEATS: the
verdict is instrument-relative (the frozen λ135 lineage paid
slab-by-slab; a cheaper per-slab compiler is not measured and
stays the named open surface); 28 LCG primaries, 2D, exact op
convention, no wall-clock claim.

---

## ORCHESTRATOR DATED AUDIT LAYER (2026-11-22, night) — the §9 gate
## discharge (2510.17622) VERIFIED against the full text first-hand; no
## hallucination; one micro-nuance registered

Under the standing external-paper audit directive, the orchestrator fetched
`https://arxiv.org/pdf/2510.17622` directly, extracted the full text
(`pdftotext -layout`), and re-verified the discharge layer's claims
(line anchors = the orchestrator's own extraction):

- Title/authors/v1 date: "Just-In-Time Piecewise-Linear Semantics for
  ReLU-type Networks", Duan–Liu–Zhang–Liu–Wang, v1 Mon 20 Oct 2025 ✓
  (abs page + txt l.6–12).
- Object: SWT over the function semiring (CPWL±∞, ⊕=max, ⊗=+) ✓ (l.45,
  l.120, l.686); lazy e-graph + global guard library ✓ (l.49); three
  refiners ENSURE SIGN / ENSURE WINNER / ENSURE COMMON REFINE ✓ (l.60–61);
  guards inserted only on visited GuardSets ✓ (l.50, l.254); DYN-1
  envelopes (l.78, Thm 3.2 l.288), DYN-2 local exactness (Thm 3.4 l.306),
  DYN-4 budgeted bounds (Thm 3.6 l.313), DYN-6 decidability (Thm 3.8
  l.325) ✓.
- Tasks: region/Jacobian/extrema/exact+certified Lipschitz/LP-SOCP
  robustness/equivariance/causal ✓ (l.27, l.89, l.525).
- All float numbers: FFN 1.13e-6 (l.486/l.2089), CNN 1.36e-7 (l.2141),
  GNN 2.17e-6 (l.2199), Top-50 100% vs Bottom-50 14% at ε=0.25
  (l.2093–2094), 85% translation-equivariance (0.850, l.2142),
  permutation equivariance (l.2190 ff.), Imax ablations (l.506–507) ✓.
- The cost model is structural exactly as recorded: Thm G.2 l.2029
  "E[#LP] ≤ (1 − hLP)·O((Bsplit + Bguard + |L|)·κ · A⋆)" — the discharge
  quoted this formula VERBATIM ✓; cache hit rate hLP (l.1853) ✓;
  "repeated visits amortize to sublinear cost" is the memoized-LP
  sentence (l.1383–1384), glossed correctly by the discharge ✓.
- The motivation sentence "'compile first, solve later' pipeline
  infeasible even for medium-size models" ✓ (l.42).
- The negative claims hold: NO byte/storage accounting anywhere (the
  only "byte" hit is a num_workers reproducibility note, l.2386); no
  exact op census; no per-query point-location regime race; no per-net
  break-even over query loads; float-side measurements throughout ✓.
- Tie tolerance τ ✓ (l.706, "tolerance τ (e.g., 10⁻⁷)").
- **ONE MICRO-NUANCE (non-load-bearing):** the discharge's parenthetical
  "(scipy.linprog, tie tolerance τ)" — the paper names "BranchAndBoundSolver
  using SciPy" (l.2245) and LP relaxations (l.2391), but the literal string
  "linprog" does not appear; the specific function name is an inference
  from SciPy's LP interface. Substantive claim (a SciPy-LP float-side
  prototype) CONFIRMED; wording noted for any future verbatim citation.

**GATE VERDICT: the discharge stands. The STOP condition correctly did
not fire. λ145's adjudicated results are unaffected.**

---

## ORCHESTRATOR DATED AUDIT LAYER #2 (2026-11-22, night) — the per-slab
## cost model's structural identities RECOMPUTED from results-l145.json:
## all reproduce; the LOSE verdict's arithmetic verified at structure level

From the raw per-slab records: Σ per-slab total_ops == the
sum_slab_compiles field on **28/28** nets; lazy_all_slabs_total ==
sum_slab_compiles + the slab-routing overhead (the gap reproducing the
adjudication's audited rand17 identity exactly: 1,740,688 + 5,213 =
1,745,901); the S-D4 2ⁿ enumeration share of per-slab compile ops
corpus-wide = 19,454,892/23,729,855 = **82.0%** (the claimed ≈82%);
rand17's Σ per-slab = 1,740,688 = **6.07×** its global frozen derive
(286,608) — per-slab compilation is structurally dearer than global at
this scale, exactly the LOSE mechanism the lane measured. The
instrument-relative caveat (a cheaper per-slab compiler remains the named
open surface) is unchanged.
