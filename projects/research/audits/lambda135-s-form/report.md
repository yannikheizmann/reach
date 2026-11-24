# λ135 (unit 151) — C-1 S-FORM lane (λ133 wave-7 register, conservative #2, adjudicated FIRE): the canonical FING-SC1 stream as point-location compile substrate

- **Status**: IN PROGRESS — preregistration skeleton (this document) committed
  FIRST per the write-first mandate, BEFORE any implementation or run.
- **Fired**: 2026-11-21 (night), by the orchestrator (λ133 wave-7 register, C-1).
- **Lane**: λ135 / unit 151. Results PROVISIONAL (§28 two-hands regime) until
  the orchestrator's first-hand adjudication.
- **Second-hand lane**: λ140 (R1/R3) — its untracked files are NOT mine; the
  targeted-git-add discipline binds every commit.
- **Mode**: minutes-scale compute lane (≤ 15 CPU-min total, nice 19; ps-audit
  done at lane start: no heavy jobs in flight — the exp-039 integrity sweep
  PID 32606 is no longer running).

## 0. The gate (DISCHARGED — read first, first-hand, this lane)

`audits/scratch-orch-l135gate/2611.20346-first-hand-read.md` — read in full
BEFORE any work. The orchestrator's first-hand read of arXiv:2611.20346
(Finkel–Fu–Wu, "Canonical activation patterns and ReLU pattern varieties",
v1 16 Nov 2026) discharges the C-1 mandatory first-hand-read gate:

- CONFIRMED first-hand: the paper contains NO byte-or-op census, NO
  storage/compute accounting, NO compiled point-location structure, NO
  canonical byte stream — its measurements are algebraic (dimensions,
  ideals, equivalence classes). λ135 may fire at its bars directly.
- FOUR MANDATORY CREDITS for any promotion prose (engaged in §Novelty
  below): (i) the unbiased canonical pattern machinery (C(θ), A_θ) as the
  nearest parameter-side neighbor; (ii) the bending relations as the nearest
  jump-equality formalism; (iii) the paper's explicit pattern-vs-function
  equivalence separation; (iv) Chua–Deng via the shared canonical-PWL lineage.
- **TJB-2003 (Tøndel–Johansen–Bemporad)** carries the MANDATORY credit for
  the compiled-evaluation component (classical, via λ120 §29); this lane's
  delta is the SUBSTRATE question ONLY.

## 1. The object (frozen, transcribed from the λ133 register C-1)

**S-FORM(N) := the frozen FING-SC1 byte stream of N (the λ112 convention,
bytes_SC1) READ AS THE COMPILE SUBSTRATE for the λ115 point-location
structure S** — the claim that the stream alone (lines + M + affine
coefficients + hinges + flat triples) determines a compiled point-location
structure whose per-query exact op count MATCHES (or improves on) the frozen
λ115 S column, WITHOUT the region-rep pipeline. Two evaluation regimes over
ONE storage: (a) form-eval (λ126's crossover law — already measured
compute-negative 26/28; NOT this lane's question); (b) DERIVED-STRUCTURE
eval (this lane's candidate: S compiled from the stream at load, compute
amortized). The claim to test: BOTH AXES on the same nets — storage =
bytes_SC1 (the frozen 21% win, unchanged: 141 vs 656 bytes median, 28/28)
AND compute = ops of the derived structure vs the frozen S column
(S 15.12 vs D 24.0 avg ops, 28/28).

SCOPE (frozen, binding): the 28 LCG primaries (exp-038 NETS list, [2,2,2,1]);
the λ112 streams + λ115 S/D columns + query sets, all frozen; exact op counts
under the frozen λ115 convention; 2D; NO wall-clock claim (§27). The declared
distinction (binding): C-1 is about the canonical stream's SUFFICIENCY as a
compile substrate, NOT the point-location structure's granularity — the
H024 piece-level variant (glued equal-term cells) is a different, unqueued
question; this lane does NOT drift into it (no gluing anywhere in the derive
path).

## 2. Prompt-fidelity / garble check (λ100/λ101 lesson; recorded BEFORE any work)

1. **BAR-BOTH-AXES phrasing discrepancy (declared, resolved, no
   bar-shopping).** The firing prompt paraphrases BAR-BOTH-AXES as
   "storage bytes_SC1 ≤ D's bytes AND derived ops ≤ the frozen S column ops";
   the λ133 register's C-1 row (§4 C-1 item 3, `audits/lambda133-creative-candidates/report.md`)
   freezes it as "on ≥ 20/28 primaries, bytes_SC1 < bytes_region AND
   ops_S-from-stream < ops_D". These differ on BOTH axes (strictness of the
   storage comparison; which compute column gates). RESOLUTION (pre-committed
   BEFORE any measurement): the register row is the frozen gating source —
   its verbatim bars gate; the firing prompt's stricter compute reading
   (derived ops ≤ frozen S column) and its non-strict storage reading are
   recorded as pre-committed SECONDARY readings (§4.S), reported either way.
   Both readings are computed on the same per-net table; neither is
   bar-shopped after the fact.
2. **BAR-COMPILE-LOSE threshold semantics.** The firing prompt directs:
   "pin the exact threshold semantics from the λ115/λ126 records before
   running; if the register row is the only source, pre-commit your reading
   in the skeleton BEFORE any measurement." First-hand check done: the λ126
   report contains NO compile-bar language (grep: no match for
   compile/build_ops/BAR-COMPILE/both-axes); the λ115 report has no
   BAR-COMPILE-LOSE. The λ133 register row is therefore the ONLY source:
   "BAR-COMPILE-LOSE: derive ops > λ115's structure build ops on ≥ 20/28".
   PRE-COMMITTED READING: per net, derive_ops_total (this lane's full
   stream→structure derive path, measured under the λ115 CountingFraction
   wrapper convention, INCLUDING the div tally exactly as λ115's
   build_ops_total = mul+add+cmp+div does) compared against λ115's frozen
   `build_ops_total` field (results-pointloc.json; primary cohort range
   597–1,593). The bar fires iff #{N : derive_ops_total(N) >
   build_ops_total(N)} ≥ 20/28.
3. All other prompt facts quote-checked first-hand: the frozen columns
   (bytes_SC1 85–180 median 141 vs bytes_region 304–904 median 656 — l112
   report table + results-l112.json; S mean-of-means 15.12, D = 24 on every
   primary net, Q* 51–225, build_ops_total 597–5,713 primary 597–1,593 —
   λ115 report + results-pointloc.json); the λ112 serialization convention
   (FING-SC1 `SC1:<netid>|<M>|<LINES>|<AFFINE>|<HINGES>|<FLATS>` — l112
   report §THE SERIALIZATION CONVENTION + ser1/ser2 in
   l112_bytes_sc1_census.py, read first-hand); the λ115 op-accounting
   convention (§5 of run_pointloc.py's prereg: 1 unit per exact rational
   mul/add/cmp, dual counters, splits reported); the query-set recipe
   (V ∪ G ∪ P, lcg seed 20261121 — run_pointloc.py make_queries, read
   first-hand).

## 3. The substrates (located first-hand; F0 checked BEFORE this skeleton)

All under `audits/`, read first-hand this lane:

- **λ112 (the stream + storage columns)**:
  `audits/lambda112-bytes-sc1-census/report.md` +
  `results-l112.json` (per-net records: net, M, n_walls, pieces, flats (pt +
  line indices + flags), delta, dim_S, n_cells_dimS, coeffs
  {affine, hinges, flats} as canonical Fraction STRINGS, bytes_SC1,
  bytes_region, bytes_mom, kge4_any) +
  `l112_bytes_sc1_census.py` (the frozen serializer + the λ103 generator
  rule copied lineage: valid_maxes / canon_key / norm_sign /
  sc1_gens_for_flat / switching_vector / det_class / prop_factor /
  cells_of / cell_poly / cell_constraint_pts / box_cons / cons_for /
  hinge_fns / solve_exact / ser1_bytes_SC1 — all read first-hand this lane).
- **λ115 (the S/D columns + query sets + op convention + build ops)**:
  `audits/lambda115-point-location/report.md` +
  `results-pointloc.json` (per-net: mean_S/mean_D as float STRINGS — see
  the exactness note below — plus perq_ops (exact per-query (mul, add, cmp)
  site counters for S/L/D/R/B), q_counts, n_query, n_cells, n_lines,
  n_slabs, sum_seps, build_ops {mul,add,cmp,div}, build_ops_total,
  bytes_region, M, red/green counts) +
  `run_pointloc.py` (the frozen structure conventions: build_structure
  (impl A slab/trapezoid), eval_S, eval_D, make_queries, lcg_stream,
  rederive_cells (reps.build's cell loop verbatim), the CF CountingFraction
  wrapper, cfify/uncf, tie conventions — read first-hand in full).
- **λ126 (the crossover law + form-eval lineage)**:
  `audits/lambda126-canon-eval/report.md` (BAR-PRIM-LOSE 26/28, the
  crossover law ops_SC1 ≈ 4+7·supp−discounts vs 7w+10, the adjudicated
  both-axes open question) + `engine2.py` (e2_eval_sc1 — the serialized-form
  evaluator lineage, read first-hand).
- **Frozen loaders**: `experiments/exp-028-hinge-expansions/run_fc1.py`
  (main-guard verified first-hand by λ115 at l.595 and re-verified by grep
  this lane; provides fc1.random_net(k) and reps) →
  `experiments/exp-018-exact-rep-efficiency/reps.py` (reps.build,
  net_eval, the region rep). `probe_l92.py` is NEVER imported (verified:
  run_fc1.py's import chain does not reach it; my code adds no path to it;
  sys.dont_write_bytecode set before any importlib load).

**The stream object — reconstruction declaration (honest, pre-committed).**
The λ112 lane froze the stream CONVENTION + the byte column + the
coefficient strings, but results-l112.json does NOT store the serialized
strings themselves (the raw wall-line triples are not JSON fields). The
frozen stream per net is therefore RECONSTRUCTED by the frozen λ112
serialization path (rep build via the frozen loaders → walls in the frozen
rep's sorted order → the λ112 SC1 form → ser1), and pinned against THREE
frozen anchors per net: (a) bytes_SC1 == the frozen column (28/28);
(b) the coefficients (affine/hinges/flats) string-exact vs the frozen
`coeffs` field (28/28); (c) n_walls / n_flats / delta / flats (pt + line
indices) / M / kge4_any == the frozen record fields (28/28). The λ112 lane
verified determinism (V5 dual serializers; the orchestrator's adjudicated
re-run byte-matched). The DERIVE path (§5) reads ONLY the parsed stream —
never the net, never the rep. Substrate reconstruction cost is NOT part of
the derive cost (declared; the stream is frozen data, and the λ133 register's
object is what the STORED stream determines).

**Exactness note on the frozen S/D columns.** λ115 stored mean_S/mean_D as
str(float) (Python int/int division), but ALSO stored the exact per-query op
triples (perq_ops). This lane RECOMPUTES the frozen exact per-net means as
exact Fractions from perq_ops (mean = Fraction(Σ per-query totals, n_query))
and verifies the float strings agree to display precision; all bar
comparisons use the exact recomputed values (pre-committed here).

## 4. THE FROZEN BARS (transcribed VERBATIM from the λ133 register's C-1 row,
   `audits/lambda133-creative-candidates/report.md` §4 C-1 item 3; two-way,
   no bar-shopping; thresholds numeric and frozen at THIS commit)

- **G1 VALUE KILL-BAR** (firing prompt, binding): every derived-structure
  evaluation must be EXACT (byte-identical values to f on the frozen query
  sets, Fractions in the decision path) — any value divergence on any net =
  KILL, all bars moot. (Operationalized per the λ115 convention: derived
  eval_S values == reps.net_eval on the FULL frozen Q(net), 0 mismatches,
  every net; plus dual-counter agreement per query; plus red/green validator
  sensitivity.)
- **BAR-BOTH-AXES**: on ≥ 20/28 primaries, bytes_SC1 < bytes_region AND
  ops_S-from-stream < ops_D — the first measured same-net both-axes winner
  (the λ126 open question resolves POSITIVE).
- **BAR-STREAM-INSUFFICIENT**: the derived structure's ops ≠ the frozen
  λ115 S column on ≥ 8/28 (with G1 clean) — the stream-derived arrangement
  is a DIFFERENT (e.g. coarser) structure: reported as its own datum (the
  canonical stream's structure-content differs from the region pipeline's),
  never averaged; if the derived S is cheaper, the both-axes claim
  strengthens and the S column gains a provenance note; if G1 ever fails,
  KILL.
- **BAR-COMPILE-LOSE**: derive ops > λ115's structure build ops on ≥ 20/28
  (the stream is compile-hostile — the region pipeline was the efficient
  route after all; the both-axes claim narrows to "storage win + amortized
  compute win with a worse compile").
- **Pre-committed SECONDARY readings (declared per §2.1, computed either
  way, never gating over the register's bars):**
  - **S2a (the firing prompt's stricter both-axes reading):** ≥ 20/28 nets
    with bytes_SC1 ≤ bytes_region AND derived ops ≤ the frozen S column ops
    (per-net exact Fraction comparison vs the recomputed frozen mean_S).
  - **S2b (the object's "matches or improves" axis):** the raw count
    #{N : ops'(N) ≤ frozen mean_S(N)}, and its complement (derived LOSES
    compute vs the frozen S column), reported with the per-net deltas.
- **Falsifiers (frozen):**
  - **F0** a substrate file cannot be located or its convention pinned
    first-hand: STOP, record. (Checked at skeleton time: all located — §3.)
  - **F1** any float in a decision path: KILL. (Fractions everywhere in
    values, structure, and bar comparisons; floats appear ONLY in λ115's
    inherited float-string columns, which are display cross-checks, never
    decision inputs.)
  - **F2** derived ops tie or diverge from the frozen S column where match
    was expected: report the per-net table honestly — the DIVERGENCE ITSELF
    may be the finding (BAR-STREAM-INSUFFICIENT), never round it away.
  - **F3** the compile cost (derive at load) must be reported honestly
    (amortized-claim discipline: the derive cost per net is stated once,
    never hidden in the per-query number).
  - **(register F2-register)** dual-counter disagreement: abort.
  - **(register F3-register)** the λ112/λ115 frozen-column regressions
    failing (SC1 coefficients string-exact 28/28; ops_D == 24.0 —
    machinery provenance only): substrate/machinery break — halt, record.

## 5. The derive-algorithm plan (frozen BEFORE any implementation or run)

Input: the parsed FING-SC1 stream of N ONLY (nid, M, wall lines in the
frozen order, affine triple, hinge coefficients, flat entries i,j,m=β).
The net, the region rep, and net_eval are used ONLY for substrate
reconstruction (§3) and validation (§7) — never inside the derive path.
No gluing of equal-term cells anywhere (the H024 piece-level variant is
out of scope, binding).

- **D1 Parse.** Split the stream per the frozen convention; all values to
  Fractions. Internal-consistency asserts: len(walls) == len(hinges); flat
  entry indices in range; every entry's three indices distinct; k≥4 star
  detection (two entries sharing ≥ 2 indices) → HALT + record (V7-style
  contingency; the frozen cohort is all k = 3, kge4_any False 28/28);
  per entry: lines i,j non-parallel, FPT = their crossing, ALL of i,j,m
  vanish at FPT (the stream's own concurrence claim).
- **D2 Generator reconstruction (the stream + the frozen public rule).**
  Per entry: flat_lines = [walls[t] for t in sorted({i,j,m})] (the frozen
  ascending order — identical to λ112's construction); FPT from the stored
  lines; gens = sc1_gens_for_flat(flat_lines, FPT) (copied VERBATIM from
  l112_bytes_sc1_census.py with dated provenance — needs NO net and NO f);
  assert exactly one generator (k = 3) and its global sub-triple == the
  stored (i,j,m); φ_e := gens[0]["fn"] (the SC1-normalized generator; the
  stored β multiplies exactly this function per the λ112 solve).
- **D3 Stream expansion.** f_stream(x,y) = a0 + ax·x + ay·y +
  Σ_w γ_w·|ℓ_w(x,y)| + Σ_e β_e·φ_e(x,y) — the λ112 global form, evaluated
  exactly.
- **D4 Derived cells.** cells_of(walls, box_cons(M)) (copied VERBATIM — the
  λ103/λ112 lineage): ALL full-dim cells of the arrangement of the stream's
  stored wall lines on the certified box, i.e. the stream's subdivision,
  zero-hinge walls INCLUDED (the register's anticipated divergence source).
  Cross-check: derived cell count == the frozen λ112 n_cells_dimS field
  (28/28) — an independent frozen anchor for the enumeration.
- **D5 Per-cell affine terms (from the stream alone).** Per derived cell:
  polygon vertices (cell_poly copied) → exact angular sort (the λ115
  cell_vertices comparator lineage) → centroid c0 → STRICTLY-INTERIOR sample
  points m_t = (c0 + v_t)/2 (centroid-to-vertex midpoints; strictly inside
  a full-dim convex polygon) → pick 3 non-collinear (deterministic
  consecutive search, exact cross ≠ 0) → exact 3×3 solve for (t0,t1,tb)
  from f_stream at the 3 points → VERIFY the fitted affine term at EVERY
  remaining interior midpoint, every polygon edge-midpoint, and every
  polygon vertex of the closed cell (the cellwise-affinity check — the
  Kahlert–Chua expansion is affine per arrangement cell by theory; any
  mismatch = the affinity check fails = KILL-grade finding, recorded, never
  bypassed). Constraints converted to λ115's ((a0,a1), bb) ≤-form.
- **D6 Structure.** build_structure(derived_cells, M) copied VERBATIM from
  λ115 run_pointloc.py (slab boundaries = derived-cell vertex x-coordinates
  + ±M; per-slab separators = distinct non-vertical lines carrying cell
  edges, vertex-to-vertex piece splitting, ordered by exact y at the slab
  midpoint; BG2 trapezoid-sample uniqueness; BG3 strict in-slab y-order).
  Tie conventions identical to λ115 (query x₁ on a slab boundary → the
  RIGHT slab; separator sign ≥ 0 → above).
- **D7 Evaluation.** eval_S copied VERBATIM from λ115 (slab binary search:
  1 cmp per boundary test; separator binary search: 2 mul + 2 add + 1 cmp
  per test; affine term: 2 mul + 2 add) — the frozen op-unit convention,
  site-level counters + the CF arithmetic-level wrapper re-run, exact
  agreement required per query (F2-register).

## 6. The op-accounting and compile-cost convention (frozen)

Per λ115 §5 verbatim: 1 unit per exact rational mul / add-sub / cmp; integer
and index control flow uncounted; splits reported (mul, add, cmp); per-net
cost = MEAN over the frozen Q(net); dual counters (site + CountingFraction)
must agree per query. Divisions (build-only) tallied separately.

**Derive cost (F3 discipline):** the derive path D1(parse excluded — string
splitting is integer/control flow, declared)–D6 re-run under the CF wrapper
on cfified stream content; derive_ops reported per net with the PHASE
DECOMPOSITION (D4 cell enumeration / D5 fits / D6 structure build), the div
tally, and derive_ops_total = mul+add+cmp+div (the SAME convention as λ115's
frozen build_ops_total). The CF-derived structure must equal the
plain-Fraction structure (slab/separators/trapezoid tables byte-equal) —
else abort. The derive WALL-CLOCK and the SKIPPED region-rep build
wall-clock (λ115's t_repbuild_s column, frozen) are reported separately,
once per net, never amortized into per-query numbers; no wall-clock claim
is made (§27). The amortization datum Q*' := derive_ops_total /
max(1, D_mean − S'_mean) is reported per net alongside λ115's frozen Q*.

## 7. Verification battery (pre-committed; every count from a battery whose controls behave)

- **R1 (λ112 substrate regression):** reconstructed stream bytes_SC1 ==
  frozen column 28/28; coeffs string-exact 28/28; n_walls/n_flats/delta/
  flats(pt+lines)/M/kge4_any == frozen 28/28 (F3-register; any failure =
  substrate break, halt).
- **R2 (λ115 query-set regression):** rederived λ115 cells (rederive_cells,
  copied verbatim) + make_queries (copied verbatim) reproduce the frozen
  q_counts (vertices/grid/lcg), n_query, and n_cells per net 28/28.
- **R3 (λ115 D-column regression):** eval_D (copied verbatim) on Q(net)
  gives per-query ops == the frozen perq_ops D column (28/28, per query),
  exact mean 24 per net; recomputed exact frozen mean_S/mean_D agree with
  the stored float strings to display precision.
- **R4 (derived enumeration anchor):** derived cell count == frozen
  n_cells_dimS per net 28/28.
- **G1 (the kill-bar):** derived eval_S values == reps.net_eval on the FULL
  frozen Q(net) on all 28 nets, 0 mismatches. ANY mismatch on ANY net =
  KILL (all bars moot, reported as such).
- **G1.2 (dual counters):** CF re-derived structure equals the plain
  structure; per-query site == arithmetic counts, 0 disagreements (any =
  abort).
- **G1.3 (red/green validator sensitivity):** one derived cell's affine
  t0 perturbed (+1) in a copy → the derived-eval-vs-net_eval cross-check
  must produce ≥ 1 mismatch on Q(net) per net — else the validator is
  insensitive and the run is RUN-INVALID (λ115's discipline, copied).
- **V-aff (cellwise affinity):** the D5 verification points all agree per
  cell per net (any failure = KILL-grade, recorded honestly — a genuine
  counterexample to cellwise affinity of the stored expansion would be a
  finding, not a bug to fix around).

## 8. The measurements (frozen plan)

1. **The per-net 28-row table:** net | M | n_walls (stream) | derived cells |
   frozen λ115 n_cells | derived slabs / Σseparators | frozen S
   slabs/Σseps | bytes_SC1 (frozen) | bytes_region (frozen) | ops' mean
   (derived, exact Fraction + display) | frozen mean_S (recomputed exact) |
   mean_D (24) | per-net verdicts on each bar column.
2. **Bar readings:** BAR-BOTH-AXES (register-verbatim, gating);
   BAR-STREAM-INSUFFICIENT (ops' ≠ frozen mean_S per net, exact
   Fractions); BAR-COMPILE-LOSE (derive_ops_total vs frozen
   build_ops_total per net); the secondary readings S2a/S2b. All read both
   ways; the per-net table reported in full; no averaging away of
   divergence (F2).
3. **The compile-cost accounting:** per-net derive_ops decomposition + div
   tally + derive_ops_total vs frozen build_ops_total; derive wall-clock;
   the skipped rep-build wall-clock (frozen column); Q*' amortization vs
   frozen Q*.
4. **The provenance note** (§10 below, completed with measured numbers).
5. **The novelty/credits section** engaging the four mandatory 2611.20346
   credits + TJB-2003 + the classical structure credits.

## 9. Cost budget (honest, pre-committed)

≤ 15 CPU-min total (the register's cap): rep builds 0.1–1.5 s/net × 28
(substrate reconstruction + validation); derive per net seconds-scale
(2^7 combos, ≤ ~29 arrangement cells, ≤ ~10 fit points/cell); CF re-derive
≈ same again; queries ~1,300/net × (derived eval site + CF + D + net_eval +
red/green). λ115's 40-net full census (including the persistent-tree impl
B) took 228 s; this lane drops impl B and the secondary cohort. Run under
`nice -n 19`. If any net's projected cost exceeds the budget it is halted
and recorded, never silently shrunk.

## 10. The S-column provenance note (the register's free cross-instrument join — skeleton; completed post-run)

- WHERE the frozen S column's ops were counted (first-hand, this lane):
  λ115's S = implementation A (per-slab sorted separator arrays + manual
  binary search) built over λ115's COMPUTATION-LEVEL cells — the region
  rep's live cells from `reps.build`'s cell loop (rederive_cells), i.e.
  the OUTPUT of the region-rep pipeline (net → tropics/certified box →
  masked forms → subset cells), with per-cell affine terms from the rep's
  own terms; evaluated on Q(net) = V(the λ115 cell subdivision's refined
  vertices) ∪ G(1/4 grid on [−4,4]², box-filtered) ∪ P(200 pinned-LCG
  points); ops under the §5 unit convention, dual-countered; build_ops_total
  counted on the cfify+build_structure(A)+sweep(B) path ONLY — the rep build
  (0.1–1.5 s/net wall) and the cell rederivation are OUTSIDE it
  (presupposed inputs).
- What the derived structure SHARES with the frozen S: the structure
  convention (build_structure + eval_S code, copied verbatim), the tie
  conventions, the op-unit convention and dual counters, the query set
  (reconstructed verbatim), the ground-truth validator (net_eval), the
  certified box M.
- What it does NOT share: the CELL SET (derived = full-dim arrangement
  cells of the stream's stored wall lines, zero-hinge walls included;
  frozen S = the rep's computation-level cells — e.g. rand02: 7 stored
  lines vs λ115 n_cells 10 / n_lines 5), the per-cell affine terms (derived
  by exact sampling fits of the stream expansion; λ115's from the rep),
  and the build pipeline (derived: parse → cells → fits → structure, no
  region-rep step; λ115: net → region rep → cells → structure).

## 11. Machinery provenance (declared BEFORE implementation)

- COPIED VERBATIM with dated provenance notes (copied 2026-11-21, this
  lane): from `audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py`:
  box_cons, cons_for, cells_of, cell_poly, line_points, cmp_angle,
  rays_of, sector_samples, grad_at, switching_vector, det_class,
  prop_factor, valid_maxes, canon_key, norm_sign, _rescaled_gen,
  sc1_gens_for_flat, hinge_fns, ser1_bytes_SC1; from
  `audits/lambda115-point-location/run_pointloc.py`: rederive_cells,
  cell_vertices (the exact angular sort), build_structure, eval_S, eval_D,
  make_queries, lcg_stream, the CF wrapper + cfify/uncf, ops counters.
  NOT import-statefully — copied, per the register's dependency check.
- Frozen loaders imported UNMODIFIED: run_fc1.py (guarded, verified) →
  reps. `probe_l92.py` NEVER imported. `l78-fg-p1-verify2.py` NEVER
  imported.
- Exactness guard: ALL values Fractions; no float in any decision path
  (F1); assertions everywhere (concurrency, affinity, uniqueness).

## 12. Novelty / credits (engagement pre-declared; completed post-run)

- **TJB-2003 (Tøndel–Johansen–Bemporad 2003)** — MANDATORY credit (the
  λ120 §29 gate): compiling a certified polyhedral partition into a
  point-location structure for exact per-query affine evaluation is
  CLASSICAL; this lane's delta is the SUBSTRATE question ONLY (a canonical
  global-form byte stream as the compile substrate; the byte census + the
  both-axes accounting on the same nets).
- **arXiv:2611.20346** — the four mandatory credits from the discharged
  gate (§0), engaged in the results layer: (i) its canonical pattern
  machinery is the nearest parameter-side neighbor (this lane works
  function-side, single-net, biased); (ii) its bending relations are the
  nearest jump-equality formalism (the λ112 hinge expansion is the
  function-side, single-net analogue); (iii) its explicit
  pattern-vs-function equivalence separation independently supports the
  programme's claim that the substrate/compile question is distinct from
  parameter-side equivalence; (iv) Chua–Deng via the shared canonical-PWL
  lineage (with Kahlert–Chua as the form's own credit). Confirmed
  first-hand by the orchestrator's gate note: NO byte census, NO compiled
  structure there — no overlap with this lane's measurements.
- **Lee–Preparata 1977 / Sarnak–Tarjan 1986 / Kirkpatrick 1983** — the
  classical point-location machinery credits (λ115's, inherited verbatim).
- **λ112 / λ115 / λ126** — the programme's own frozen instruments (the
  stream convention; the S/D columns + op convention; the crossover law
  and the both-axes open question).

## Dated log

- 2026-11-21 (night): lane fired. Gate note read first (§0). λ133 register
  C-1 row read in full; λ112 report + results-l112.json +
  l112_bytes_sc1_census.py (serializer + generator rule) read first-hand;
  λ115 report + results-pointloc.json + run_pointloc.py read first-hand in
  full; λ126 report checked for BAR-COMPILE-LOSE semantics (absent — the
  register row is the only source, reading pre-committed §2.2); ps-audit
  clean. THIS skeleton written and committed BEFORE any implementation or
  run. Bars frozen at this commit.

---

# RESULTS LAYER (post-run; every number derives from results-l135.json
# via analysis.py — reproducible; run 2026-11-21 night, 27.6 s wall,
# nice 19, single CPU — well under the ≤ 15 CPU-min budget)

## 1. Verification — the full battery PASSES

- **R1 (λ112 substrate regression) 28/28**: reconstructed FING-SC1
  streams byte-count == the frozen bytes_SC1 column on every net;
  coefficients/affine/hinges/flats string-exact vs the frozen coeffs
  fields; n_walls/n_flats/delta/M/kge4_any all match; every flat entry's
  stored lines concur exactly at the frozen flat point. The parse→derive
  input is the frozen stream content.
- **R2 (λ115 query-set regression) 28/28**: rederived λ115 cells +
  make_queries reproduce the frozen q_counts (vertices/grid/lcg),
  n_query (~1,301–1,306), and n_cells per net exactly.
- **R3 (λ115 D-column regression) 28/28**: eval_D (copied verbatim)
  reproduces the frozen per-query D op column **per query** (list
  equality, not just the mean); exact mean 24 per net; the recomputed
  exact frozen mean_S/mean_D agree with the stored float strings.
- **R4 (derived enumeration anchor) 28/28**: derived arrangement cell
  count == the frozen λ112 n_cells_dimS on every net (e.g. rand02: 22).
- **G1 — the value KILL-BAR does NOT fire**: the stream-derived
  structure returns values EXACTLY equal to `reps.net_eval` on ALL
  frozen queries of ALL 28 nets (~36,400 queries; 0 mismatches), exact
  Fractions in every decision path. The G0 81-point expansion sweep
  also passed 28/28 pre-loop.
- **G1.2 dual counters**: site-level and CF arithmetic-level op counts
  agree on every query (0 disagreements) — the F2-register abort never
  triggered.
- **G1.3 red/green validator sensitivity**: fires on every net
  (49–446 mismatches when one affine term is corrupted).
- **V-aff (cellwise affinity)**: every D5 fit verified at all interior
  midpoints + edge midpoints + vertices of every derived cell — 0
  failures (the Kahlert–Chua expansion is exactly affine per
  arrangement cell of the stored lines, as the theory requires).

**The stream is VALUE-SUFFICIENT as a compile substrate.** The parsed
stream alone (lines + M + affine + hinges + flat triples + the frozen
public λ103 generator rule — no net, no region rep) compiles to a
structure answering f exactly everywhere tested.

## 2. The census (per-net 28-row table; exact Fractions in the JSON,
display floats here; dC/l115C = derived/λ115 cells; dSb·dSep/lSb·lSep =
slabs·Σseparators; ops' = derived mean per-query ops; frozS = the
recomputed exact frozen λ115 S mean; Q*' = derive-ops amortization)

| net | nW | dC | l115C | dSb | dSep | lSb | lSep | ops' | frozS | D | S'/S | bytes_SC1 | bytes_region | derive_ops | λ115 build | Q*' |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rand02 | 7 | 22 | 10 | 9 | 42 | 4 | 11 | 21.97 | 16.86 | 24 | 1.303 | 174 | 808 | 289831 | 1512 | 142514 |
| rand03 | 5 | 12 | 7 | 5 | 13 | 3 | 5 | 16.88 | 15.15 | 24 | 1.114 | 136 | 616 | 74583 | 693 | 97107 |
| rand05 | 4 | 9 | 6 | 5 | 8 | 4 | 5 | 15.08 | 13.44 | 24 | 1.121 | 101 | 504 | 39179 | 653 | 50972 |
| rand06 | 7 | 22 | 10 | 9 | 43 | 4 | 11 | 21.98 | 16.82 | 24 | 1.307 | 169 | 904 | 289497 | 1513 | 75559 |
| rand15 | 4 | 9 | 6 | 5 | 13 | 3 | 5 | 16.98 | 14.94 | 24 | 1.136 | 94 | 456 | 39797 | 612 | 51776 |
| rand22 | 7 | 22 | 10 | 10 | 34 | 6 | 13 | 20.26 | 16.92 | 24 | 1.197 | 173 | 904 | 287290 | 1593 | 37520 |
| rand23 | 6 | 18 | 8 | 10 | 34 | 5 | 10 | 19.29 | 16.08 | 24 | 1.200 | 134 | 696 | 160586 | 1105 | 20940 |
| rand27 | 6 | 18 | 8 | 8 | 30 | 4 | 9 | 19.06 | 14.60 | 24 | 1.306 | 151 | 744 | 158747 | 1086 | 20701 |
| rand30 | 4 | 9 | 6 | 3 | 9 | 2 | 4 | 16.28 | 14.29 | 24 | 1.139 | 114 | 504 | 39157 | 615 | 50943 |
| rand07 | 7 | 22 | 9 | 8 | 30 | 4 | 7 | 19.68 | 14.43 | 24 | 1.364 | 172 | 760 | 285818 | 1207 | 37242 |
| rand08 | 7 | 22 | 10 | 6 | 24 | 5 | 12 | 20.76 | 16.97 | 24 | 1.223 | 180 | 904 | 284272 | 1571 | 46407 |
| rand09 | 7 | 22 | 10 | 7 | 27 | 5 | 12 | 19.23 | 15.97 | 24 | 1.204 | 170 | 904 | 285422 | 1579 | 23262 |
| rand10 | 4 | 9 | 6 | 4 | 7 | 3 | 4 | 15.22 | 11.95 | 24 | 1.273 | 96 | 504 | 39434 | 619 | 25652 |
| rand11 | 3 | 6 | 6 | 4 | 6 | 3 | 5 | 15.90 | 15.80 | 24 | 1.006 | 93 | 304 | 20826 | 612 | 27095 |
| rand12 | 6 | 18 | 8 | 10 | 34 | 5 | 10 | 20.78 | 16.61 | 24 | 1.251 | 151 | 696 | 159810 | 1102 | 10420 |
| rand14 | 3 | 6 | 6 | 2 | 4 | 3 | 4 | 14.89 | 13.38 | 24 | 1.112 | 85 | 304 | 20631 | 619 | 89470 |
| rand16 | 4 | 9 | 6 | 3 | 9 | 2 | 4 | 16.00 | 14.79 | 24 | 1.082 | 111 | 504 | 38959 | 615 | 50686 |
| rand17 | 7 | 22 | 9 | 8 | 29 | 4 | 7 | 19.39 | 13.13 | 24 | 1.477 | 150 | 856 | 286608 | 1208 | 46717 |
| rand18 | 6 | 18 | 8 | 8 | 30 | 4 | 9 | 19.95 | 16.36 | 24 | 1.219 | 143 | 600 | 158782 | 1088 | 10353 |
| rand19 | 7 | 22 | 10 | 7 | 27 | 5 | 12 | 18.79 | 15.19 | 24 | 1.237 | 180 | 904 | 284817 | 1572 | 18599 |
| rand20 | 7 | 22 | 9 | 10 | 34 | 5 | 8 | 19.73 | 15.73 | 24 | 1.254 | 177 | 856 | 287428 | 1238 | 67305 |
| rand21 | 5 | 12 | 7 | 3 | 9 | 3 | 5 | 16.62 | 13.93 | 24 | 1.194 | 132 | 616 | 73881 | 698 | 10017 |
| rand24 | 5 | 12 | 7 | 3 | 9 | 3 | 5 | 16.54 | 14.74 | 24 | 1.122 | 134 | 616 | 73764 | 676 | 9887 |
| rand26 | 6 | 18 | 9 | 7 | 27 | 4 | 10 | 20.02 | 15.95 | 24 | 1.255 | 144 | 744 | 158449 | 1432 | 39834 |
| rand29 | 6 | 18 | 9 | 6 | 24 | 4 | 10 | 18.70 | 15.62 | 24 | 1.197 | 150 | 792 | 157341 | 1438 | 29672 |
| rand01 | 4 | 9 | 6 | 5 | 13 | 3 | 5 | 16.98 | 15.36 | 24 | 1.106 | 110 | 504 | 39977 | 611 | 5697 |
| rand04 | 6 | 18 | 8 | 6 | 24 | 3 | 7 | 17.63 | 13.78 | 24 | 1.279 | 139 | 600 | 157065 | 1100 | 24652 |
| rand25 | 4 | 9 | 6 | 5 | 13 | 3 | 5 | 16.98 | 14.67 | 24 | 1.157 | 106 | 456 | 39708 | 597 | 5658 |

Aggregates: **derived ops' mean-of-means 18.2697 (range 14.889–21.981)**
vs frozen S 15.1238 (range 11.953–16.970) vs D = 24 on every net.
Per-net ratio S'/S: 1.0063–1.4769 (mean 1.2085). Derived cells 6–22 vs
λ115 cells 6–10 (derived ≥ λ115 on 28/28, strict on 26/28 — the two
n=3 nets coincide in count but NOT in geometry: rand11/14 still have
different slab/separator layouts and ops).

## 3. The bars, read both ways (all exact-Fraction decisions)

- **G1 VALUE KILL-BAR: does NOT fire** — 0 divergences on any net.
- **BAR-BOTH-AXES: FIRES 28/28 ≥ 20** (register-verbatim reading):
  bytes_SC1 < bytes_region on 28/28 (the frozen 21% storage win,
  unchanged) AND derived ops' < ops_D = 24 on 28/28. **The λ126
  both-axes open question resolves POSITIVE at the register's reading**:
  the canonical FING-SC1 stream — the same 85–180-byte object λ112 froze
  — compiled at load into the λ115-convention slab structure, wins BOTH
  columns against (region rep + direct forward evaluation) on every one
  of the 28 nets. Per-net compute margin vs D: 1.09–1.61× (24 → 14.9–22.0).
- **BAR-STREAM-INSUFFICIENT: FIRES 28/28 ≥ 8, G1-clean** — the derived
  structure's ops ≠ the frozen λ115 S column on EVERY net, and the
  divergence is uniformly in the DEARER direction (S2b 0/28: the
  derived structure never matches or improves the frozen column;
  S2a — the firing prompt's stricter both-axes reading — FAILS 0/28).
  The register's anticipated mechanism is confirmed and measured: the
  stream stores ALL certified wall lines (zero-hinge walls included —
  e.g. rand02's γ_w = 0 at two of its 7 walls), so the stream-derived
  arrangement is a FINER subdivision (6–22 cells vs 6–10; the frozen
  column's cells come from the region machinery's computation-level
  walk, which uses computation walls the stream does not carry and
  merges/drops kink walls the stream does carry). The two subdivisions
  are INCOMPARABLE refinements of f's piece structure — even at equal
  cell count (rand11/14) the slab geometry differs. **Honest conclusion:
  the frozen S column is NOT a function of the canonical stream alone
  under the frozen cell-level λ115 conventions** — the "matches the S
  column" half of the C-1 object claim FAILS while the "improves on D"
  half HOLDS. Reported per net, never averaged (F2 discipline: the
  divergence IS the finding).
- **BAR-COMPILE-LOSE: FIRES 28/28 ≥ 20** — derive_ops_total 20,631–289,831
  vs λ115's frozen build_ops_total 597–1,593 (33–237×). Decomposition
  (mean per net): cell enumeration 66,675 ≫ structure build 50,863 ≫
  affine fits 31,019 ≫ generator reconstruction 2,574 ops; the div
  tally is reported separately per the λ115 convention (mean 9,546).
  **Amortization (F3 discipline): Q*' = 2,264–143,375 queries** (vs the
  frozen Q* 51–225): the derived structure repays its own compile only
  after ~10³–10⁵ exact queries. INTERPRETATION CAVEAT, recorded
  prominently and NOT bar-shopped: λ115's build_ops counts only
  cfify+structure-build and PRESUPPOSES the region-rep build + cell
  rederivation (0.067–1.26 s wall per net, op-count never measured by
  λ115), while derive_ops counts the ENTIRE stream→structure pipeline
  and skips the rep entirely — the bar compares a full pipeline
  against a partial one, exactly as the register pre-committed it. As
  declared wall-clock context only (NO wall-clock claim, §27): the
  derive ran 0.009–0.122 s/net (plain) vs the skipped rep build
  0.067–1.379 s — the stream route is wall-clock-cheaper end-to-end
  at this scale, and the derive's brute-force 2^n enumeration (the
  66.7k-op dominant phase) is an implementation ceiling, not a lower
  bound on a stream compiler's cost.

## 4. The compile-cost accounting (F3: stated once, never hidden)

Per net: derive_ops_total (CF-wrapped, divs included, the λ115
convention) 20,631–289,831; the λ115 structure build it REPLACES
(frozen) 597–1,593; the region-rep build it SKIPS (frozen wall-clock
0.067–1.26 s; λ115 never counted its ops); Q*' 2.3k–143k queries vs
frozen Q* 51–225. The derived structure's per-query numbers (ops',
splits, medians, maxima) contain NO compile cost — the amortized-claim
discipline is: **storage = bytes_SC1 (frozen), compute = ops'
(amortized after Q*' queries), compile = derive_ops once per net.**

## 5. The S-column provenance note (the register's free cross-instrument join — completed)

- **Where the frozen S column's ops were counted**: λ115's impl A
  (per-slab separator arrays + binary search), built over the
  COMPUTATION-LEVEL cells of the region rep (net → tropics certified
  box → masked forms → per-L1-state subset cells — `reps.build`'s cell
  loop), with per-cell affine terms taken from the rep's own terms;
  evaluated on Q(net) = V(λ115-cell refined vertices) ∪ G ∪ P under the
  §5 op convention; build_ops counted on cfify+build(A)+sweep(B) ONLY.
- **Shared with this lane's derived structure**: the structure code
  (build_structure + eval_S, copied verbatim modulo the dated merge
  fix below), tie conventions, op-unit convention + dual counters, the
  frozen query set (reconstructed and anchored per query), the
  ground-truth validator (net_eval), the certified box.
- **NOT shared**: the cell set (derived = full-dim arrangement cells
  of the stream's stored wall lines, zero-hinge walls included; λ115 =
  the computation-level walk — which carries L1 computation walls the
  stream does not store, and does not use all stored kink walls as
  separators), the affine terms (stream-expansion sampling fits vs the
  rep's terms), the build pipeline (stream→cells→fits→structure with
  the rep build SKIPPED, vs net→region-rep→cells→structure).
- **Cross-instrument datum (recorded for the orchestrator)**: λ115's
  committed `merge_intervals` contains a chain-drop defect (a touching
  chain (a,b),(b,c),(c,d) collapses to (c,d), dropping coverage —
  found by this lane's smoke, fixed here to the docstring's declared
  maximal semantics, dated in l135_sform.py). Measured effect on the
  FROZEN λ115 column: **NONE — the fixed-merge rebuild reproduces the
  frozen n_slabs/Σseps/mean_S exactly on all 28 nets** (and λ115's G1
  was clean 52,185/52,185 with the orchestrator's byte-identical
  re-run) — the defect was value-invisible on λ115's cohort (their
  computation cells cluster near [−4,4]²; the dropped pieces never
  intersected a frozen query on the wrong side) but corrupted this
  lane's full-certified-box derived cells pre-fix (rand02 smoke:
  158/1306 value mismatches, caught by G1 itself). λ115's adjudicated
  results are unaffected; the frozen comparator this lane's bars read
  against is sound.

## 6. Implementation-bug log (bring-up, recorded honestly)

Two bugs, both found by the lane's own smoke/debug validation BEFORE
any registered run, both recorded in l135_sform.py; neither touched bar
logic (the bars were frozen at the skeleton commit 992d52e and read
only after the post-fix registered run):

1. **The λ115 merge_intervals chain-drop** (copied verbatim from
   run_pointloc.py; the defect is in λ115's committed code, latent on
   its frozen cohort — see §5). Effect on this lane pre-fix: missing
   separators in most slabs → 158/1306 G1 mismatches on the rand02
   smoke. Fixed to the declared maximal-merge semantics
   (`out[-1][0:5] + (t[5],)` — keep the EXISTING interval's lo).
2. **My pass-2 comparison bug**: eval_S returns (value, j, cell);
   the first draft stored only the value in pass 1 but compared the
   uncf'd TUPLE against it — 1306 spurious "disagreements" that were
   never counter drift (site == arith was exact everywhere). Fixed to
   λ115's tuple-storage shape.

Plus two declared CF-compatibility adaptations of copied λ112
machinery (box_cons, norm_sign — duck-typed value coercion, in-file
dated, value-identical) required for the CF derive-cost pass.

## 7. Novelty / credits (engagement of the discharged gate's mandatory
credits + the classical credits; CANDIDATE-grade)

- **TJB-2003 (Tøndel–Johansen–Bemporad)** — MANDATORY (the λ120 §29
  gate): compiling a certified polyhedral partition into a point-
  location structure for exact per-query affine evaluation is
  CLASSICAL; nothing here claims the compilation idea. This lane's
  measured delta is the SUBSTRATE question ONLY: a canonical global-
  form byte stream (the λ112 FING-SC1 object) shown to be a
  VALUE-SUFFICIENT compile substrate, with the byte census and the
  both-axes op accounting on the same nets — and the measured
  NON-sufficiency datum (the stream does not determine λ115's cell
  subdivision; the derived structure is uniformly ~1.2× dearer than
  the pipeline-built S while still beating D everywhere).
- **arXiv:2611.20346 (Finkel–Fu–Wu)** — the four gate credits,
  engaged: (i) its canonical pattern complex C(θ)/pattern set A_θ is
  the nearest parameter-side neighbour — this lane is function-side,
  single-net, biased, and measures bytes/ops, exactly the disjoint
  the orchestrator's first-hand read pinned; (ii) its bending
  relations are the nearest jump-equality formalism — the λ112
  hinge+flat expansion this lane compiles from is the function-side,
  single-net analogue; (iii) its explicit pattern-vs-function
  equivalence separation independently supports this lane's sharpest
  finding — the stream (a function-side canonical object) provably
  does NOT encode the computation-level subdivision (a pattern-side
  datum): f-equality does not determine the S column's geometry, in
  the same spirit as the paper's "pattern equivalence does not require
  equality of the realized functions" run in reverse; (iv) Chua–Deng
  via the shared canonical-PWL lineage, with Kahlert–Chua as the
  expansion's own credit (the λ112 convention).
- **Lee–Preparata 1977 / Sarnak–Tarjan 1986 / Kirkpatrick 1983** — the
  classical point-location machinery credits (inherited verbatim from
  λ115's convention).
- **λ112 / λ115 / λ126** — the programme's own frozen instruments this
  lane joins (the stream convention + storage columns; the S/D columns
  + op convention + query sets; the crossover law's both-axes open
  question, which this lane resolves at the register's reading).

## 8. Honest scoping (CANDIDATE-grade, the small-n discipline)

1. 28 tiny [2,2,2,1] exact-rational nets, 2D, frozen cohort; exact op
   counts under the frozen λ115 convention; NO wall-clock claim (§27);
   NO trained-scale inference claim anywhere.
2. The both-axes verdict is READING-DEPENDENT and both readings are
   reported: vs (bytes_region, ops_D) — the register's frozen bar — it
   is a 28/28 win; vs the frozen S column — the firing prompt's
   stricter paraphrase — it is a 0/28 loss. The stream is a sufficient
   substrate for a both-axes winner over the INCUMBENT PAIR (region
   storage + direct eval), NOT a reproducer of the pipeline-built S.
3. The compile-lose reading compares a counted full pipeline against
   λ115's structure-only build_ops (which presupposes an uncounted rep
   build); the caveat is recorded, the bar read as pre-committed.
4. All results PROVISIONAL (§28) until the orchestrator's first-hand
   adjudication; the orchestrator's re-verification route: re-run
   `l135_sform.py` (deterministic; wall-clock fields only will differ)
   and `analysis.py` from the committed JSON.

## Dated log (continued)

- 2026-11-21 (night): skeleton committed + pushed BEFORE any
  implementation (992d52e). Runner implemented; smoke bring-up found
  and fixed the two recorded bugs (23cd379). Registered run executed
  (28 s wall, nice 19, 28/28 nets, 0 gate violations); results +
  this layer landed. All commits pushed; targeted git adds only
  (other lanes' untracked files untouched throughout).

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — the bars verified exactly on the orchestrator's independent recomputation; value-sufficiency extended beyond the frozen query sets on adversarial fresh points; the finding is registered CANDIDATE-grade with its caveats binding

1. **The bar arithmetic recomputed exactly from the committed
   per-net table**: BAR-BOTH-AXES (register verbatim: bytes_SC1 <
   bytes_region AND ops' < D) = **28/28** (storage leg alone 28/28;
   mean-of-means ops' = 18.2697 vs D 24.0 vs frozen S 15.12);
   BAR-STREAM-INSUFFICIENT = **28/28** (S'/S min 1.0063, max 1.4769,
   mean 1.208463); BAR-COMPILE-LOSE = **28/28** (derive 33.3–237.3×
   the λ115 build; Q*' amortization thresholds 2,264–143,375
   queries); SECONDARY S2a/S2b = 0/28 both — the firing prompt's
   stricter compute reading fails everywhere, consistently with the
   stream-insufficiency datum. The derived-cell range 6–22 vs λ115's
   6–10 confirms the incomparable-subdivision reading.
2. **G1 extended first-hand (the orchestrator's own adversarial
   points)**: 91 fresh points NOT in any frozen query set — both
   sides of every stream wall line at ±1/1000 offsets (where a
   merge/separator bug would bite) plus a fresh 7×7 interior grid —
   **0 mismatches** vs exact net_eval. The value-sufficiency claim
   holds beyond the registered 0/36,490. (Prose note: the lane's
   tail registration says "0/36,400"; the true committed total is
   36,490 — LOW, prose-only.)
3. **The non-vacuity mechanism verified**: the red/green corruption
   test fires on every net (e.g. rand02: the corrupted structure
   mis-evaluates 362/1,306 — G1 detects injected corruption; the
   validation is not vacuous).
4. **The λ115 merge_intervals chain-drop catch ACCEPTED and
   registered cross-instrument** (dated note landed on the λ115
   report): the defect is real, latent, and value-invisible on
   λ115's frozen cohort — the fixed-merge rebuild reproduces the
   frozen n_slabs/Σseps/mean_S exactly on all 28 nets, so λ115's
   adjudicated results STAND; the defect corrupted only λ135's
   full-certified-box derived cells pre-fix, and G1 itself caught
   it (158/1,306 on the rand02 smoke). An exemplary catch chain.
5. **The prompt-fidelity catch is ALSO the orchestrator's
   (self-catch #12)**: the λ135 firing prompt PARAPHRASED the
   register's frozen bars and drifted on both axes (storage
   strictness; which compute column gates). λ135 caught the drift
   and pre-committed both readings before measuring — the correct
   resolution. LESSON (binding, the #9/#11 species): firing prompts
   must TRANSCRIBE frozen bar text verbatim or point at its line,
   never paraphrase it.

**REGISTERED READING (CANDIDATE-grade; 28 LCG primaries, 2D, frozen
λ115 op convention, NO wall-clock claim §27)**: the canonical
FING-SC1 byte stream is a **VALUE-SUFFICIENT compile substrate** for
a point-location structure that **wins BOTH AXES vs the incumbent
pair on every net** — storage (the frozen 21% byte win, 28/28) AND
compute (ops' < D on 28/28, mean 18.27 vs 24.0) — resolving the λ126
open question POSITIVE in the derived-structure regime: the
programme's first measured same-net both-axes winner. **The caveats
are binding on any restatement**: (i) the stream does NOT recover
λ115's S column — the derived structure is uniformly ~1.21× dearer
per query (the computation-level cell walk is NOT stream-derivable;
the "matches S" half of the C-1 object claim FAILS, "improves on D"
HOLDS); (ii) the compile itself costs 33–237× λ115's build,
amortized over the recorded per-net Q*' thresholds; (iii) the
finding is exact-op-count-grade only. Credits: TJB-2003 (compiled
evaluation, classical) + the 2611.20346 four gate credits — the
delta is the substrate question and its measured non-sufficiency
face, per the lane's engagement.

---

## ORCHESTRATOR DATED AUDIT LAYER (2026-11-22, night) — the two single-route
## residuals audited: (i) the λ115 merge-fix value-invisibility re-verified
## at the column level, 28/28; (ii) the fresh-point coverage question
## SUPERSEDED by λ148's G1

(i) Per net, from results-l135.json: lambda115_refixed_mean_S ==
mean_S_frozen_exact AND lambda115_refixed_{slabs,sum_seps} ==
lambda115_{slabs,sum_seps} on **28/28 nets** — the fixed-merge rebuild
reproduces the frozen λ115 columns exactly (the merge_intervals chain-drop
defect is value-invisible at column level on the whole cohort, not just
rand02), matching the dated defect note's claim. (ii) The adjudication's
fresh-point test covered only rand02 (91 points); λ148's G1 has since
evaluated the derived structure against net_eval on **45,648 points per
net on 28/28 nets** (the frozen Q sets ∪ 11,568 fresh adversarial FG
points, 0 mismatches both sides, fault-injection control firing 28/28) —
with the reduced stream == the full stream byte-identically and the
derive-repro control reproducing THIS lane's frozen columns end-to-end.
The value-sufficiency question is thereby covered at a strength the
original single-net test could not reach; the residual single-route
surface (the eval_S implementation itself) is noted honestly and is
inherited by any future consumer of the derived-structure evaluation.
