# λ185 (unit 201) — C-3 COST-MINIMAL PLURALITY [WILDCARD — labeled] lane
# (the wave-13 register's creative-split wildcard,
# audits/lambda179-wave13-register/report.md table row l.166, ADJUDICATED
# "C-3 FIRE (labeled wildcard)" — the λ175 convention-dependence
# headline's natural continuation; genuinely two-way)

- **Status**: PREREGISTRATION SKELETON — committed + PUSHED FIRST per
  the write-first mandate, BEFORE any implementation, scan pass, or
  run. Bars below are transcribed VERBATIM from the register row
  (l.166) and are frozen at THIS commit, never shopped.
- **Composed (clock-read, the timestamp-erratum binding rule)**: `date`
  at compose time returned "Sun Nov 22 05:08:25 CET 2026" — copied
  verbatim.
- **Lane**: λ185 / unit 201 (unit = λ+16: 185+16=201 ✓). Results
  PROVISIONAL (§28 two-hands) until the orchestrator's first-hand
  adjudication.
- **Mode**: minutes-scale compute lane (**≤ 10 CPU-min hard ceiling,
  all-in honest cost**, nice 19, single foreground process per stage).
- **Coexisting lanes**: the C-5 DECORATION-ANATOMY lane
  (λ184/unit 200) is IN FLIGHT (its skeleton 3ca76ac + scan layer
  a1d22d8 are on the wall) — `audits/lambda184-decoration-anatomy/`
  is NEVER opened, read, staged, or screened against as if free by
  this lane; its status is checked at the CRITIC-PROTOCOL tail + git
  log + git status ONLY. exp-045 (H009, the live heavy run) and every
  other experiments/ directory are NEVER touched. The untracked
  `verify-output.txt` at repo root is NOT this lane's and is never
  staged.

## 0. The record read FIRST-HAND (done before this skeleton)

1. **The register row l.166 (VERBATIM source of this lane's object,
   bars, discipline)** — read at
   `audits/lambda179-wave13-register/report.md` l.166 + the register's
   §7 ledger plan (l.120–124) + the orchestrator adjudication layer
   (l.195–223, the dispositions ruling "then C-3").
2. **The f226537 defining record, re-verified at source**:
   `hypotheses/PORTFOLIO.md` l.762 — the λ158 DATED CORRECTION: "the
   λ158 entry's parenthetical '(the glued subdivision IS the λ115
   subdivision on those nets)' OVERSTATES — mean-cost equality does
   not imply structural identity. The cell-count join (run at this
   correction): 10/15 ν=1 nets have n_glued == λ115's cell count; the
   other 5 (rand15 5v6, rand25 5v6, rand12 7v8, rand23 7v8, rand26
   8v9) achieve the SAME mean per-query cost with a STRICTLY COARSER
   glued structure — a sharper datum than the corrected claim
   (equal-cost coarser-than-compiled subdivisions exist on this
   cohort), reported as measured, never elevated without per-query
   column analysis." **BINDING on every restatement this lane makes:
   NEVER claim structural identity — the equal-cost class members
   are structurally distinct by construction until measured
   byte-identical, and even then "byte-identical under a convention"
   is the strongest claim permitted.**
3. **The F-1 entry (PORTFOLIO l.766)** — the ν=1 cohort fact (15 nets
   glued_mean == S_mean EXACT; 10 cell-count coincident; 5 strictly
   coarser), the MF-1 exact miss gaps, the scope rider (the frozen 28,
   the frozen op convention, the frozen Q(net)).
4. **The λ170 §11.7 rule** (`audits/lambda170-synth-walls/report.md`
   l.763–788): per-net claims are made from the exact record columns
   with exact arithmetic, never from display floats; corrections land
   as dated layers. This lane's per-query-column equality test is at
   record grade BECAUSE of this rule (L0 pin 4).
5. **The frozen cost records, re-read at the machine records this
   date** (first-hand, exact):
   - **λ115** `audits/lambda115-point-location/results-pointloc.json`:
     per-query op columns `perq_ops.{S,L,D,R,B}` per net; means;
     `n_cells`, `pieces`, `walls`, `bytes_region`; impl-A is "the
     primary cost datum", impl-B "reported alongside" — and the two
     DISAGREE per net (e.g. rand03 mean_S 15.1459 vs mean_B 13.7481;
     rand29 15.6169 vs 16.2414) — **the λ115 convention-dependence
     risk is REAL and is this lane's live falsifier (F3)**.
   - **λ135** `audits/lambda135-s-form/results-l135.json`:
     `perq_ops_S` (the DERIVED structure S′'s per-query column),
     `mean_S_derived`, `mean_S_frozen_exact` == λ115's S re-fixed
     exactly, `derived_cells`.
   - **λ158** `audits/lambda158-piece-glue/results-l158.json`:
     `means.glued_exact` per net (15/28 == `mean_S_frozen_exact`
     EXACT — re-verified first-hand this lane), `n_glued_cells`,
     `census`, `perq_glued_max`.
   - **λ112** `audits/lambda112-bytes-sc1-census/results-l112.json`:
     the frozen `bytes_SC1` column; the serializer + SC1 generator
     rule read at source (`l112_bytes_sc1_census.py` — itself a
     declared copy of the λ103 machinery; NOT import-safe: top-level
     census — this lane COPIES it, provenance §5).
   - **exp-018** `experiments/exp-018-exact-rep-efficiency/reps.py`:
     the `bytes_region` frozen formula
     `16·3·(pieces + walls) + 2^W + 8` (l.132–133) and the region-rep
     construction read at source; the frozen `bytes_region` columns
     agree across exp-050/exp-051/λ112 (the λ112 V1 control).
6. **The per-net landscape, verified first-hand from the frozen
   columns this date** (the bounded-candidate sanity screen, exact):
   S mean-of-Q span 11.95–16.97; D = 24 constant; L 46.3–77.5; R =
   5W+4 with W ≥ 3 ⇒ R ≥ 19; S′/S ∈ 1.0063–1.4769 (strictly > 1 on
   28/28); glued vs S: 15 ==, 10 <, 3 >. So the minimal-cost class
   on every net lives inside {S, S′, glued} — but this is VERIFIED
   PER-NET EXACTLY at the run (never assumed from this screen).

## 1. THE OBJECT (register VERBATIM + this lane's operationalization)

**Register verbatim (l.166)**: "Does the minimal-per-query-cost class
K(N) contain byte-distinct members under bytes_SC1/bytes_region?
(the f226537 5/28 equal-cost class the known seed)".

**Operationalization (frozen here, BEFORE any implementation)**:

- **A candidate member** of K(N) is a STORED STRUCTURE from the
  frozen λ115/λ158 structure classes: **S** (the λ115 compiled
  point-location structure over the cell-level computation cells),
  **S′** (the λ135-derived location structure over all certified
  stream walls incl. zero-hinge walls), **glued** (the λ158
  equal-term-convex-merged structure). The evaluator-only classes
  **D, L(S), R** are cost BENCHMARKS in the enumeration (they are
  not stored subdivisions; no byte artifact is defined for them and
  none is ever needed — they are verified never-minimal per net).
- **The per-query cost** of a candidate at op convention C ∈ {impl-A,
  impl-B} = the λ115 unit convention VERBATIM (1 unit per exact
  rational mul/add-sub/cmp; integer/index control flow uncounted;
  per-net cost = MEAN over the frozen Q(net); dual counters site+CF
  agreement on every NEW decision path), measured with the FROZEN
  evaluators: eval_S / eval_SB for the slab structures; eval_L, D,
  R as registered. impl-A is the primary cost datum (λ115's own
  declaration); impl-B is the co-reported convention.
- **K_C(N)** := the set of candidates whose measured mean per-query
  cost at convention C is EXACTLY EQUAL (Fraction equality) to the
  minimum over the bounded candidate set at C (L0 pin 1).
- **A member's byte measure** under a byte convention is that frozen
  convention APPLIED TO THE MEMBER'S OWN STORAGE (L0 pins 2–3):
  - `bytes_region(M)` := the exp-018 frozen formula
    `16·3·(pieces_M + W_M) + 2^{W_M} + 8` over the member's own
    cell count and stored line set;
  - `bytes_SC1(M)` := the λ112 FING-SC1 string built over the
    member's own stored line set (the λ103 SC1 generator rule + the
    exact solve, box-parameterized, verbatim λ112 with the declared
    adaptations of §5).
- **byte-distinct(M1, M2)** := the canonical serialized artifacts of
  M1 and M2 under **bytes_region OR bytes_SC1** differ (ANY-convention
  distinctness, primary; the per-convention columns are co-reported
  in the four-way table). **byte-uniform** := identical under BOTH.
  (The two definitions are complementary by construction; frozen
  here, never shopped.)

## 2. THE FROZEN BARS (VERBATIM from the register, l.166; both-way)

> "**BAR-CLASS-LIVE** iff ≥ 2 byte-distinct members on ≥ 5/28 AND
> the per-query columns verified equal; **BAR-CLASS-RIGID** iff
> byte-uniform/singletons on ≥ 23/28 (a rigidity law)." Graded
> middles (the live class on 6–22 nets) reported as the measured
> per-net table.

**Bar-reading protocol (frozen at THIS commit)**:

- The unit of counting is the NET (denominator 28, the frozen exp-038
  cohort). Per net and per op convention C:
  - **live_C(net)** := |K_C(N)| ≥ 2 AND the members of K_C(N) are
    byte-distinct (≥ 1 byte convention) AND the members' per-query
    columns are verified equal at convention C (L0 pin 4, record
    grade: FULL per-query (mul,add,cmp) list equality, query by
    query, exact).
  - **rigid_C(net)** := |K_C(N)| = 1 (singleton) OR all members of
    K_C(N) are byte-uniform (identical artifacts under BOTH byte
    conventions).
  - **middle_C(net)** := neither (a plurality exists at mean grade —
    ≥ 2 members, byte-distinct — but the per-query columns are NOT
    equal; the mean-equal-only class). Reported per net, never
    collapsed into either bar.
- **BAR-CLASS-LIVE at C** fires iff #{net : live_C(net)} ≥ 5.
- **BAR-CLASS-RIGID at C** fires iff #{net : rigid_C(net)} ≥ 23.
- **Graded middle**: neither bar fires at C — the measured per-net
  table is the deliverable. If BOTH fire (arithmetically possible
  only at exactly live=5, rigid=23, middle=0), both are reported;
  the bars are read independently, never traded off.
- **The register's parenthetical "(the live class on 6–22 nets)"**:
  transcribed verbatim above; pinned reading — a live-class size in
  6..22 is still a LIVE firing under the frozen "≥ 5/28" text; the
  parenthetical names the band in which the measured per-net table
  (the graded-middle deliverable) remains the orchestrator's primary
  object. Never a threshold, never shopped.
- **Convention matrix (the four-way table, mandatory)**: the two bars
  are read at BOTH op conventions {impl-A, impl-B} × BOTH byte
  conventions {bytes_region, bytes_SC1} (the per-byte-convention
  columns: live/net under region-distinctness alone and under
  SC1-distinctness alone, plus the primary any-convention column).
  **PRIMARY = impl-A** (λ115's own "primary cost datum" declaration).
  Any disagreement of the bar verdict across the four cells is
  **convention-data** — reported as measured, never adjudicated by
  preference (the λ175 headline's own rule).

## 3. L0 PINS (all frozen BEFORE any run)

1. **The K(N) membership test**: a candidate member at convention C
   is IN K_C(N) iff its measured mean per-query cost (exact
   Fraction over the frozen Q(net), the λ115 unit convention, dual
   counters) is EXACTLY the minimum over the bounded candidate set
   at C. Mean-grade membership (the registered cost notion);
   the per-query-COLUMN grade is the bar's additional requirement
   (pin 4), reported separately — a mean-equal member that fails
   the column test is a member of K_C(N) that does not COUNT toward
   the live bar (it lands the net in the middle class).
2. **bytes_region re-derived at source**: the exp-018 frozen formula
   `16·3·(pieces + walls) + 2^W + 8` (reps.py l.132–133), applied to
   the member's own (cell count, stored line set). POSITIVE CONTROL
   (per net, before any member read): the formula over
   rep["region"]'s (pieces, walls) reproduces the frozen
   `bytes_region` column 28/28 (λ115 record; == exp-050 ==
   exp-051, the λ112 V1 control).
3. **bytes_SC1 re-derived at source**: the λ112 serializer pair
   (ser1 string-build + ser2 independent arithmetic, asserted
   equal) + the λ103 SC1 generator rule (d = det_class in frozen
   line order; strict rule first, rescaled fallback flagged; k ≥ 4
   star basis) + the exact solve over cell_constraint_pts — copied
   with declared adaptations (§5), applied to the member's own line
   set + the net's certified box. POSITIVE CONTROL (per net): the
   construction over rep["region"]["walls"] reproduces the frozen
   `bytes_SC1` column 28/28 (λ112 record) — the copy is validated
   against the thing it copies at every net before any member read.
   The member's line set is the distinct canonicalized geometric
   lines of its cells' stored cons, EXCLUDING the four box-edge
   lines, deduplicated by the scale-invariant line_norm key (the
   exp-018 storage convention; degenerate (0,0) tuples excluded,
   the dated addendum); the exact solve's consistency IS the
   artifact-level product identity (a failing solve is recorded,
   never forced — F1).
4. **The per-query-column equality test at record grade (the λ170
   §11.7 rule)**: for every net with |K_C(N)| ≥ 2, the members' FULL
   per-query op columns (the (mul,add,cmp) triple lists over Q(net),
   in frozen query order) are compared with list equality, exact.
   The strict reading is PRIMARY (record grade); the mean-grade
   reading (the frozen mean columns, exact Fraction equality) is
   co-reported so both readings of the frozen bar text are on the
   wall. Never shopped after this commit.
5. **The enumeration bound (declared BEFORE any run)**: per net,
   ≤ 3 stored structures {S, S′, glued} × 2 op conventions of
   measured per-query columns + 3 evaluator benchmark columns
   {D, L(S), R} (machinery-invariant; included at both conventions
   with the same column) — 9 bounded cost columns, each over the
   frozen Q(net) (1,301–1,306 queries); ≤ 4 byte-artifact
   constructions (3 member line sets + 1 region-walls positive
   control) each a bounded cells_of enumeration over ≤ 2^{W_member}
   sign combos (W_member bounded by the member's own stored cons
   count ≤ 6·n_cells, itself ≤ 132 on this cohort); pairwise
   byte-comparisons only inside K_C(N) (≤ 3 pairs) with the full
   3-member byte matrix co-reported as context. NO SEARCH ANYWHERE;
   every stage is a bounded enumeration over frozen inputs.
6. **The frozen substrates**: the 28-net exp-038 cohort (NETS list
   verbatim); nets via fc1.random_net(k); Q(net) via the frozen
   make_queries (q_counts + n_query verified against the λ115
   record per net); the λ157/λ158 machinery imported sha-pinned;
   the frozen record columns read-only (never rewritten).

## 4. Falsifiers + controls (binding, both-way)

- **F1 — product identity kill-bar (every member)**: every
  candidate's stored structure must reproduce its net's exact
  function — (a) eval-level: eval on the full frozen Q(net)
  (impl-A and impl-B) == net_eval, 0 mismatches, every member, every
  net; (b) artifact-level: the member's bytes_SC1 solve is
  consistent and reproduces f on the λ112-style exact sweep
  (fresh-point reproduction); (c) the λ-reproduction controls: the
  rebuilt S column == λ115's frozen perq column, the rebuilt S′
  column == λ135's frozen perq_ops_S, the rebuilt glued structure
  reproduces λ158's registered census + n_glued_cells + glued mean
  + perq_glued_max byte-consistently. ANY divergence = KILL, all
  bars moot, recorded per net with the witness.
- **F2 — the per-query-column equality test at record grade (the
  λ170 §11.7 rule)**: the f226537 class's cost equality is
  RE-VERIFIED at the frozen columns BEFORE any byte comparison
  (glued_exact == mean_S_frozen_exact on the tie nets, exact
  Fractions, first-hand from the records; the tie-net set identified
  from the records, never from display floats) — and the full
  per-query column comparisons (pin 4) run at record grade. Any
  mean/columns discrepancy vs the frozen records is recorded as a
  dated note (never a retro-edit of them).
- **F3 — the λ115 convention-dependence co-report**: both op
  conventions, both byte conventions — the four-way table. Any
  convention-dependent verdict (LIVE at one op convention but not
  the other; byte-distinct under region but not SC1) is reported as
  convention-data, never adjudicated by preference, never hidden.
- **MACHINE WRAPPER VERDICT REQUIRED** (the λ176 prose-only gap never
  repeats): snapshot the registered record sha → fresh nice-19
  re-run of the full probe to a SEPARATE out-path (the registered
  record never overwritten; the sha equality IS the restore
  verification) → byte-compare the two records normalized on
  timing-class fields ONLY (any non-timing diff = wrapper FAIL,
  recorded) → restore byte-exact → any persistent cost ledger
  ISOLATED on the re-run (the λ172 stale-ledger lesson: the re-run
  writes only to its own path).

## 5. Machinery provenance (declared BEFORE the run)

- `audits/lambda158-piece-glue/l158_piece_glue.py` IMPORTED
  importlib-direct, sha-pinned at load (itself sha-pins λ157, which
  carries the copied λ115/λ135 machinery verbatim: rederive_cells,
  build_structure, eval_S, eval_D, make_queries, derive_structure,
  build_stream, parse_stream, glue_cells, make_ctx, ops counters).
  Import safety read first-hand: main-guarded, module-level
  execution read-only (verified this date).
- `audits/lambda115-point-location/run_pointloc.py` IMPORTED
  importlib-direct for build_structure_B + eval_SB (impl-B) —
  import-safe (main-guarded, verified this date).
- The λ112 SC1 machinery **COPIED, NOT imported** (l112 runs its
  census at module top level — NOT import-safe; the λ112→λ103
  copy-provenance chain is carried in the copy's docstring).
  DECLARED ADAPTATIONS (each marked at its site): (i) the census
  loop is replaced by per-member construction (the frozen
  build_sc1_form body reused verbatim with the wall-set input
  parameterized — the one line λ112 itself parameterized the box
  over); (ii) the member's line set arrives ALREADY deduped by
  line_norm and sign-canonicalized (the exp-018 storage convention),
  so the V7b duplicate contingency is retained as an assertion;
  (iii) the kink-escape column check is a NET-level positive control
  only (R50), never a member gate (a member line set is not the
  net's certified-wall inventory). No other change; the SC1 rule,
  det-class sign convention, eps ladder, solvers, and both byte
  serializers are verbatim.
- `probe_pair87.py` / `l78-fg-p1-verify*.py` NEVER imported (no
  import path reaches them; asserted at run end). exp-045 and every
  other lane's files never opened; closed lanes read-only for
  substrate joins only, never written, never staged.

## 6. The scan plan (MANDATORY, scan-grade only)

- **The control probe FIRST** (the standing control query:
  "hyperplane arrangement point location preprocessing trade-off") —
  websearch; the integration's liveness recorded, failures recorded
  never silent.
- **The register's targeted query re-run VERBATIM**: "distinct
  structures identical query cost equivalence class exact
  representation neural network multiple minimal solutions" — the
  register's nothing-found reading (l.148: "nothing on byte-plurality
  inside minimal-cost structure classes (C-3)") re-verified fresh.
- ≥ 2 additional C-3-phrased queries (from the CLAIM, not the
  project: e.g. tie-breaking among equally cheap exact
  representations; byte-size plurality of minimal-cost decision
  structures). Every scan verdict is SCAN-GRADE ONLY, never
  load-bearing; the standing engaged set (2611.07233 — parameter-
  gauge compression classes vs function-side measured equal-cost
  classes, the delta declared; GENNI genre note; the Nov 11
  parameter-symmetries covering-number entry) is carried, not
  re-litigated; no scan is treated as exhaustive.

## 7. Compute plan + cost honesty

Single process, nice 19, exact Fractions in every decision path
(floats display-only). Bring-up smoke on 2 nets (recorded, honest)
BEFORE the registered run. Registered run: the full 28-net bounded
enumeration (§3 pin 5). Wrapper: the fresh re-run to a separate
path. ALL-IN cost (smokes + registered + wrapper) reported against
the ≤ 10 CPU-min ceiling; the minutes-compute cap is respected —
nothing else fires on the minutes slot without the orchestrator.

## 8. The ledger plan + the RACE GUARD (binding, from the firing prompt)

- **Single consumption**: this lane consumes ONLY **λ185/unit 201**
  at its close (185+16=201 ✓). NEVER a retro-edit; any discrepancy
  is a NEW dated note.
- **THE RACE GUARD (binding)**: the marker currently stands at
  **NEXT FREE λ184/200, held by the in-flight C-5 lane
  (audits/lambda184-decoration-anatomy/)**. BEFORE EVERY COMMIT
  this lane re-reads the CRITIC-PROTOCOL tail and reconciles:
  - if C-5's amendment has landed (consuming λ184/200, marker →
    λ185/201), this lane's dated amendment consumes **λ185/201**
    advancing the marker to **λ186/202** (186+16=202 ✓);
  - if NOT, this lane's consumption is recorded as a **held-label
    note** consuming λ185/201 IN PLACE WITHOUT moving the marker
    backward (the λ177/λ183 precedent; never double-consume;
    appends only);
  - any discrepancy: a dated note, never a retro-edit.
- The ledger tail is re-read immediately before every commit of this
  lane; `audits/lambda184-decoration-anatomy/` is never opened.

## 9. Exclusions + hygiene (binding)

`experiments/exp-045-h009-skeleton-timing/` (live heavy run) and all
other experiments/ directories NEVER touched; the untracked
`verify-output.txt` NEVER staged; targeted git adds ONLY (never
`git add -A`); push after every commit; the wrapper's cost ledger
isolated; all results PROVISIONAL §28 — the orchestrator adjudicates
from the machine records.

## 10. RESULTS LAYER

[Lands as a dated layer below AFTER the run: the bar read both ways
at all four convention cells; the measured per-net table (K
membership, per-query column equality, byte artifacts, byte
distinctness, class verdict per net); the four-way convention table;
F1/F2/F3 outcomes; the wrapper verdict; the scan record; the honest
cost; surprises.]

---

## 10. RESULTS LAYER (dated, registered run; clock-read at compose:
`date` returned "Sun Nov 22 05:20:08 CET 2026" — copied verbatim)

**Mode**: minutes-scale compute lane held throughout — nice 19, single
foreground process per stage, exact Fractions in every decision path
(floats display-only), all-in ≈ 3.0 CPU-min of the ≤ 10 CPU-min
ceiling (the honest ledger §10.7, including every superseded leg).
Machine records: `results-l185.json` (THE registered record, sha
3c1a66092b4d20eba3f924883e71e787ce419494ce262a266226ff23f72b05b2),
`results-l185.bringup.json` (the bring-up smoke, recorded honest),
`results-l185.wrapper.json` + `results-l185.wrapper-verdict.json`
(the machine wrapper). Driver `l185_probe.py`; SC1 library
`l185_sc1_lib.py` (the λ112 copy, provenance + ERRATUM in its header).

### 10.0 Defects recorded never silent (all pre-commit, zero registered
compute affected unless stated)

1. **Lib provenance header erratum**: the first draft of
   `l185_sc1_lib.py`'s header claimed a verbatim copy of λ112
   l.54–935 "including norm_line_triple + build_sc1_form";
   first-hand verification (function inventory + tail read) showed
   the copy actually ends at `integral_over_W` (λ112 l.54–757,
   stopping at λ112's census separator). Caught at the implementation
   stage, pre-run. Fixed: the header carries a dated ERRATUM note
   stating the true range; `norm_line_triple` (λ112 l.759–779) is
   copied VERBATIM below the end-marker; `build_sc1_form`'s body is
   implemented as the ADAPTED `build_sc1_form_member` exactly per
   the skeleton §5 (which never named a line range — the error lived
   only in the header). The copy was then validated against the
   thing it copies: the region-walls reconstruction reproduces the
   ENTIRE frozen λ112 record (bytes_SC1, dim_S, n_cells_dimS, delta,
   n_flats, both sensitivity datums, coeffs, flats) on 28/28 nets
   (§10.4 control).
2. **Bring-up CF-dual value-compare bug**: the first bringup's dual
   pass compared `uncf(eval_SB(...))` — the full `(v, j, cell)`
   return tuple — against the stored VALUE, firing 4 false F2-dual
   KILLs on the bringup smoke only. Fixed (`val[0]`); the smoke
   re-ran clean; no registered compute existed yet.
3. **Stage-0 landscape screen iteration-scope defect**: the
   records-only F2 pre-stage iterated the WHOLE λ115 record, which
   also contains the NON-COHORT secondary nets (sec_w3..w5_*, D
   means 31/38/45) — `D_constant_24` false-fired in the first
   registered record. Found at results-layer compose time from the
   registered record itself. Fixed: every stage-0 screen is
   cohort-scoped (the frozen 28) and computed EXACTLY from the
   frozen per-query columns (λ170 §11.7). The registered run + the
   wrapper were RE-RUN IN FULL pre-commit (the superseded records
   overwritten in place, never committed); their compute is charged
   honestly in §10.7.
4. A half-applied edit swallowed a newline joining two statements
   (instant SyntaxError, caught by the interpreter, fixed); zero
   compute affected.

### 10.1 THE BAR READ BOTH WAYS (VERBATIM from the register l.166)

> "**BAR-CLASS-LIVE** iff ≥ 2 byte-distinct members on ≥ 5/28 AND
> the per-query columns verified equal; **BAR-CLASS-RIGID** iff
> byte-uniform/singletons on ≥ 23/28 (a rigidity law)."

- **BAR-CLASS-LIVE FIRES at BOTH op conventions**: **impl-A (PRIMARY):
  live on 15/28 ≥ 5/28**; **impl-B: live on 16/28 ≥ 5/28**. On every
  live net, the members of K are byte-distinct under BOTH byte
  conventions (region AND SC1) AND their FULL per-query (mul, add,
  cmp) columns are verified equal at record grade.
- **BAR-CLASS-RIGID does NOT fire**: rigid 13/28 at impl-A, 12/28 at
  impl-B (both < 23). No net is byte-uniform-with-plurality and no
  net lands the middle class.
- **Graded middle**: the live counts 15 and 16 sit INSIDE the
  register's "(the live class on 6–22 nets)" parenthetical band —
  under the pinned reading (§2) these are LIVE firings, and the
  measured per-net table below is the deliverable the parenthetical
  names. No threshold shopped; the bars read independently at every
  convention cell.

### 10.2 THE FOUR-WAY CONVENTION TABLE (F3, mandatory)

| op conv × byte conv | live (region-distinct alone) | live (SC1-distinct alone) | live (ANY-convention, PRIMARY) | rigid | middle |
|---|---|---|---|---|---|
| **impl-A (PRIMARY)** | 15 | 15 | **15** | 13 | 0 |
| **impl-B** | 16 | 16 | **16** | 12 | 0 |

- The verdict is **LIVE in ALL FOUR cells** — no byte-convention
  disagreement anywhere: on every plurality net the members differ
  under region AND under SC1 simultaneously (live_region_only ==
  live_sc1_only == live lists at both op conventions; 0
  string-distinct-but-count-equal cases — the co-reported SC1
  strings differ exactly when the byte counts differ).
- **Convention-data (recorded, never adjudicated by preference)**:
  (i) **rand19's VERDICT is op-convention-dependent**: rigid at
  impl-A (K={glued}, the exact S−glued gap 5/1306 of the frozen
  mean) → LIVE at impl-B (K={glued, S}, the means tie EXACTLY at
  9934/653 both, columns equal) — an exact impl-B tie absent at
  impl-A. (ii) **rand02's singleton FLIPS**: K={S} at impl-A →
  K={glued} at impl-B (glued 18353/1306 < S 22024/1306 at B; glued
  11069/653 > S 11012/653 at A) — rigid both ways, but the minimal
  member changes with the op convention.
- impl-A live set == **the f226537 class exactly**: the 15 tie nets
  (10 cell-count coincident + 5 strictly coarser, §10.3); impl-B
  adds rand19.

### 10.3 THE MEASURED PER-NET TABLE (28/28, exact Fractions; K
membership, column equality, byte artifacts, verdicts)

pieces = the member's own cell count; W = the member's stored line
set (its cells' stored cons, box edges excluded, line_norm-deduped);
br = bytes_region = 16·3·(pieces+W)+2^W+8; sc1 = bytes_SC1 (the λ112
serializer pair, asserted equal both ways). verdict per the frozen
bar-reading protocol; "cols==" = FULL per-query column equality at
record grade inside K.

| net | K_A | K_B | v_A | v_B | cols== A/B | p_S/p_S′/p_G | W_S/W_S′/W_G | br_S/br_S′/br_G | sc1_S/sc1_S′/sc1_G |
|---|---|---|---|---|---|---|---|---|---|
| rand01 | G,S | G,S | live | live | ✓/✓ | 6/9/6 | 8/4/4 | 936/648/504 | 184/110/110 |
| rand02 | S | G | rigid | rigid | n/a | 10/22/8 | 8/7/7 | 1128/1528/856 | 190/174/174 |
| rand03 | G,S | G,S | live | live | ✓/✓ | 7/12/7 | 6/5/5 | 696/856/616 | 167/136/136 |
| rand04 | G | G | rigid | rigid | n/a | 8/18/7 | 8/6/6 | 1032/1224/696 | 182/139/139 |
| rand05 | G,S | G,S | live | live | ✓/✓ | 6/9/6 | 8/4/4 | 936/648/504 | 182/101/101 |
| rand06 | G | G | rigid | rigid | n/a | 10/22/10 | 8/7/7 | 1128/1528/952 | 187/169/169 |
| rand07 | G | G | rigid | rigid | n/a | 9/22/6 | 8/7/7 | 1080/1528/760 | 191/172/172 |
| rand08 | G | G | rigid | rigid | n/a | 10/22/9 | 8/7/7 | 1128/1528/904 | 203/180/180 |
| rand09 | S | S | rigid | rigid | n/a | 10/22/10 | 8/7/7 | 1128/1528/952 | 191/170/170 |
| rand10 | G,S | G,S | live | live | ✓/✓ | 6/9/6 | 8/4/4 | 936/648/504 | 173/96/96 |
| rand11 | G | G | rigid | rigid | n/a | 6/6/4 | 8/3/3 | 936/448/352 | 179/93/93 |
| rand12 | G,S | G,S | live | live | ✓/✓ | 8/18/7 | 8/6/6 | 1032/1224/696 | 189/151/151 |
| rand14 | G | G | rigid | rigid | n/a | 6/6/4 | 8/3/3 | 936/448/352 | 173/85/85 |
| rand15 | G,S | G,S | live | live | ✓/✓ | 6/9/5 | 8/4/4 | 936/648/456 | 169/94/94 |
| rand16 | G,S | G,S | live | live | ✓/✓ | 6/9/6 | 8/4/4 | 936/648/504 | 193/111/111 |
| rand17 | G | G | rigid | rigid | n/a | 9/22/8 | 8/7/7 | 1080/1528/856 | 172/150/150 |
| rand18 | S | S | rigid | rigid | n/a | 8/18/7 | 8/6/6 | 1032/1224/696 | 187/143/143 |
| rand19 | G | G,S | rigid | live | n/a/✓ | 10/22/9 | 8/7/7 | 1128/1528/904 | 200/180/180 |
| rand20 | G | G | rigid | rigid | n/a | 9/22/8 | 8/7/7 | 1080/1528/856 | 197/177/177 |
| rand21 | G,S | G,S | live | live | ✓/✓ | 7/12/7 | 8/5/5 | 984/856/616 | 188/132/132 |
| rand22 | G | G | rigid | rigid | n/a | 10/22/10 | 8/7/7 | 1128/1528/952 | 193/173/173 |
| rand23 | G,S | G,S | live | live | ✓/✓ | 8/18/7 | 8/6/6 | 1032/1224/696 | 166/134/134 |
| rand24 | G,S | G,S | live | live | ✓/✓ | 7/12/7 | 8/5/5 | 984/856/616 | 191/134/134 |
| rand25 | G,S | G,S | live | live | ✓/✓ | 6/9/5 | 8/4/4 | 936/648/456 | 187/106/106 |
| rand26 | G,S | G,S | live | live | ✓/✓ | 9/18/8 | 8/6/6 | 1080/1224/744 | 186/144/144 |
| rand27 | G,S | G,S | live | live | ✓/✓ | 8/18/8 | 8/6/6 | 1032/1224/744 | 189/151/151 |
| rand29 | G,S | G,S | live | live | ✓/✓ | 9/18/9 | 8/6/6 | 1080/1224/792 | 190/150/150 |
| rand30 | G,S | G,S | live | live | ✓/✓ | 6/9/6 | 8/4/4 | 936/648/504 | 193/114/114 |

Rigid-singleton detail: at impl-A, 10 nets K={glued} (glued strictly
cheaper: rand04,06,07,08,11,14,17,19,20,22) + 3 nets K={S} (glued
strictly costlier: rand02,09,18); at impl-B, 10 × {glued} + 2 × {S}
(rand02 flips to {glued}; rand19 becomes live). S′ never enters K on
any net at either convention. Benchmarks verified never-minimal per
net at both conventions (D = 24 cohort-constant EXACT from the frozen
columns; R min 19 > S max 22163/1306; L min 60248/1301).

### 10.4 F1 — product identity kill-bar: PASS, 0 kills cohort-wide

- **(a) eval-level**: 0 value mismatches for every member (S, S′,
  glued) at BOTH op conventions over the full frozen Q(net), 28/28
  nets (and 0 for the D/L/R benchmark evaluators). Q(net) frozen
  verified: q_counts + n_query == the λ115 record on 28/28.
- **(b) artifact-level**: all 28×3 member SC1 constructions consistent
  (the λ112 V2a dim count, V2b exact solve, V2c 81-point fresh-point
  reproduction — no solve failed anywhere; recorded, never forced);
  PLUS the per-net positive control: the region-walls SC1
  reconstruction reproduces the ENTIRE frozen λ112 record (bytes_SC1,
  dim_S, n_cells_dimS, delta, n_flats, bytes_SC1_A16,
  line_gcd_delta, coeffs, flats) on 28/28.
- **(c) λ-reproduction controls (record grade, list equality)**:
  rebuilt S column == λ115 perq_ops.S ✓; rebuilt B column == λ115
  perq_ops.B ✓; rebuilt S′ column == λ135 perq_ops_S ✓; D/L/R columns
  == λ115 ✓; glued: census deep-equal + n_glued_cells + glued mean +
  perq_glued_max == the λ158 registered record ✓ — all 28/28.
- **Dual counters on every NEW decision path**: the only new measured
  paths (impl-B columns of S′ and glued) carry a FULL CF dual pass,
  the λ115 pass-2 construction (member struct rebuilt from CF-wrapped
  cells): site == CNT == the plain column and values equal on EVERY
  query of every net (e.g. rand02: 1306/1306 both members). S's
  impl-B column agreement transfers with the frozen-column
  reproduction (λ115's registered pass-2). Line-set checks: S′ line
  set == the region walls on 28/28; glued line set ⊆ S′'s on 28/28
  (in fact == on 28/28, §10.6); no region wall coincides with a box
  edge on 28/28.
- `probe_pair87.py` / `l78-fg-p1-verify*.py` NEVER imported (asserted
  at run end); no enumeration anywhere (the bounded cells_of windows
  are the declared λ112 constructions).

### 10.5 F2 — the f226537 class re-verified at the frozen records
BEFORE any byte comparison: PASS

Stage 0 (records only, exact): glued_exact == mean_S_frozen_exact on
the 15 tie nets (10 cell-count coincident: rand01/03/05/10/16/21/24/
27/29/30; 5 strictly coarser: rand12 7v8, rand15 5v6, rand23 7v8,
rand25 5v6, rand26 8v9 — **the PORTFOLIO l.762 dated correction
re-verified verbatim**); glued < S on 10, > S on 3 (rand02/09/18);
S′/S > 1 on 28/28. The full per-query column comparisons then ran at
record grade: **on every net where the means tie, the FULL per-query
columns are EQUAL (15/15 at impl-A, 16/16 at impl-B incl. rand19) —
the equal-cost class is COLUMN-equal on this cohort, never merely
mean-equal; 0 middle nets.** The f226537 correction remains BINDING
on every restatement: column-equal is still NOT structural identity —
the byte artifacts differ on every one of these nets (§10.6), and
"byte-distinct under a convention" is the strongest claim made.

### 10.6 Surprises + structural observations (measured, never
headline-shopped)

1. **bytes_SC1 is LINE-SET-DETERMINED**: the FING-SC1 artifact is the
   function's canonical form over the member's stored LINE SET — the
   cell partition does not enter it. Measured consequence: glued and
   S′ serialize IDENTICALLY under bytes_SC1 on 28/28 nets (the glue
   merges never remove a line from the union line set on this cohort
   — dropped per-cell entries always survive in some other cell);
   bytes_region separates them only via the pieces count. All SC1
   byte-distinctness inside K comes from S's EXTRA lines (below).
2. **S's stored-cons line set strictly contains the region walls on
   every net**: W_S = 8 on 27 nets (6 on rand03) vs the region walls
   W = 3–7 — the λ115 compiled computation cells carry 1–5 lines
   beyond the certified region walls (σ1-state unit lines), so S's
   byte artifacts exceed the region rep's on every net under BOTH
   conventions. The byte plurality inside K is (S: extra lines +
   more cells) vs (glued: the certified wall inventory + merged
   cells) — two genuinely different storages of the same function.
3. **The glued member is byte-SMALLER than S on every live net under
   BOTH conventions** (e.g. rand15: 456 vs 936 region bytes, 94 vs
   169 SC1 bytes): equal per-query cost, strictly smaller artifact.
4. **rand19's exact impl-B tie** (S−glued gap 5/1306 at impl-A closes
   to 0 at impl-B) and **rand02's singleton flip** — both
   convention-data, §10.2.
5. The bring-up smoke (2 nets, recorded in results-l185.bringup.json)
   projected the full run within cost (3.4 CPU-s for 2 nets).

### 10.7 Cost honesty (all-in, nice 19, single process per stage)

Bring-up smokes 3.41 + 3.38 + 3.42 CPU-s (three: the first with the
§10.0-2 defect, its fix-verify, and the post-§10.0-3 re-verify);
registered runs 42.15 (superseded by the §10.0-3 fix) + 42.15 (the
registered record); wrappers 42.28 (superseded) + 42.253 (the PASS
verdict); records-only pre-stage reads ≈ 3 CPU-s. **All-in ≈ 181.7
CPU-s ≈ 3.03 CPU-min of the ≤ 10 CPU-min ceiling**, including every
superseded leg charged honestly (the λ180 defect-run-charge
precedent). The wrapper legs (84.5 CPU-s incl. the superseded one)
are alternatively readable as post-registration verification compute
per the λ177/λ180/λ183 precedent — the registered-side reading is
≈ 1.8 CPU-min. The minutes-compute cap is FREE at this close.

### 10.8 MACHINE WRAPPER VERDICT: **PASS** (mandatory §4 duty)

Snapshot of the registered record sha256
`3c1a66092b4d20eba3f924883e71e787ce419494ce262a266226ff23f72b05b2` →
fresh nice-19 full 28-net re-run to the ISOLATED out-path
`results-l185.wrapper.json` (the registered record NEVER overwritten;
the wrapper's cost ledger writes only its own paths) → **byte-compare
normalized on timing-class fields ONLY: byte-EQUAL** (stripped
top-level {cost, stamp_clock_read, mode} + per-net times_sec — the
run-identity label "mode" is the ONE non-timing normalization,
declared in the verdict record's normalization_rule, never silent) →
**restore verified: the registered record re-hashed byte-UNCHANGED**
(the sha equality IS the restore verification). Verdict record:
`results-l185.wrapper-verdict.json`. The same bars, the same
per-net verdicts, the same columns both runs.

### 10.9 The scan record (§6, performed pre-implementation this date;
scan-grade only, never load-bearing, no scan treated as exhaustive)

- **Control probe FIRST (LIVE)**: the standing control query
  ("hyperplane arrangement point location preprocessing trade-off")
  returned the point-location literature (arXiv 1712.02913 et al.) —
  the integration live.
- **The register's targeted query re-run VERBATIM** ("distinct
  structures identical query cost equivalence class exact
  representation neural network multiple minimal solutions"): the
  nothing-found reading re-verified fresh — only Bayesian-network
  equivalence-class genre hits; nothing on byte-plurality inside
  minimal-cost structure classes.
- **≥ 2 claim-phrased queries** (the §6 examples, from the CLAIM not
  the project: tie-breaking among equally cheap exact
  representations; byte-size plurality of minimal-cost decision
  structures): nothing found on the object.
- **Genre neighbours recorded (object-disjoint, delta declared)**:
  arXiv 2607.18930, Brandenburg–Grillo–Herich (ICLR 2025), Carette
  (2007), arXiv 2406.02421 — different objects/mechanisms
  (representation-equivalence genres; none measures byte-plurality
  inside a minimal per-query cost class of an exact PWL atlas).
- The standing engaged set is CARRIED, not re-litigated (2611.07233
  — parameter-gauge compression classes vs this lane's
  function-side measured equal-cost class, the delta declared; the
  GENNI genre note; the Nov 11 parameter-symmetries covering-number
  entry).

### 10.10 Summary for the orchestrator

**BAR-CLASS-LIVE fires at both op conventions (15/28 PRIMARY, 16/28
impl-B; ≥ 2 byte-distinct members with per-query columns verified
equal at record grade on every live net); BAR-CLASS-RIGID does not
fire (13/12 of 28). The minimal-per-query-cost class K(N) DOES
contain byte-distinct members — and they are byte-distinct under BOTH
frozen byte conventions simultaneously, with the equal-cost class
measured COLUMN-equal (never merely mean-equal) and the members
structurally distinct by construction (the f226537 correction held on
every restatement: no structural-identity claim made anywhere).**
The plurality is always {S, glued}: the λ115 compiled structure vs
the λ158 glued structure, same per-query op column, different
storage — S carrying extra σ1 lines and more cells, glued strictly
smaller under both byte measures on every live net. One verdict is
op-convention-dependent (rand19: rigid → live, an exact impl-B tie);
one singleton flips (rand02); the byte conventions agree everywhere.

ALL PROVISIONAL §28 — the bar read both ways, the per-net table, the
four-way table, F1/F2/F3, the wrapper verdict, the cost ledger, and
every number above await the orchestrator's first-hand two-hands
adjudication against the machine records.

---

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~05:2x CET — λ185 CLOSED)

**ADJUDICATED ACCEPT — BAR-CLASS-LIVE FIRES (15/28 impl-A PRIMARY,
16/28 impl-B co-reported); BAR-CLASS-RIGID does not fire; the middle
is EMPTY — the equal-cost class is COLUMN-equal, never merely
mean-equal. The f226537 correction held on every layer: the
strongest claim anywhere is byte-distinct-under-a-convention; no
structural-identity claim exists.**

### First-hand verification (independent of the lane)

- **The live class verified == the f226537 tie class EXACTLY**: the
  15 impl-A live nets are precisely the coincident 10 ∪ strictly
  coarser 5 (rand12 7v8, rand15 5v6, rand23 7v8, rand25 5v6, rand26
  8v9 — PORTFOLIO l.762 re-confirmed at record grade); impl-B adds
  rand19 only.
- **The middle verified EMPTY from the record**: no net anywhere has
  columns_all_equal = False — mean-equality coincides with strict
  full-list column equality on every plurality net, both
  conventions. A strictly stronger datum than the bar demanded.
- **The plurality structure**: K = {S, glued} on every live net,
  both impls; **glued is byte-SMALLER than S on every live net under
  BOTH byte conventions** (verified 15/15 × 2); S′ never minimal
  (Sp/S > 1 on 28/28); benchmarks never-minimal (D = 24
  cohort-exact, R ≥ 19 > S max 22163/1306, L min 60248/1301).
- **bytes_SC1 is LINE-SET-DETERMINED, verified**: glued ≡ S′
  bytes_SC1 identical on **28/28** (the glue never drops a line from
  the union line set — G_subset_of_Sp true, Sp_equals_region_walls
  true); bytes_region separates via pieces. The SC1 plurality inside
  K comes from S's extra σ1-state lines: W_S = 8 on 27 nets, 6 on
  rand03 (verified from members_byte across all 28).
- **The convention flips verified at exact values**: rand19's
  impl-A gap S − glued = 5/1306 (19833/1306 − 19828/1306) closes to
  the exact impl-B tie 9934/653 both members; rand02's singleton
  flips {S}(A) → {glued}(B). Recorded as convention-data, never
  headline.
- **F1 clean cohort-wide**: 0 kill witnesses; the region-walls
  reconstruction reproduces the entire frozen λ112 record 28/28;
  the rebuilt columns == the frozen λ115/λ135 columns; glued census
  == λ158 registered; full CF dual pass on the new impl-B decision
  paths.
- **Wrapper PASS verified**: registered sha 3c1a6609… byte-unchanged
  (restore_byte_exact true); the one declared non-timing
  normalization = the run-identity label; first_divergence null.
- **Cost honest**: ≈ 181.7 CPU-s ≈ 3.03 of ≤ 10, including every
  superseded leg; three defects recorded never silent, all
  pre-commit, two requiring full re-runs that were charged.

### The adjudicated governing statement

The minimal-per-query-cost class is NOT a singleton: on 15/28 nets
(the f226537 tie class) at least two byte-distinct structures — the
compiled S and the strictly-coarser glued — achieve IDENTICAL full
per-query (mul, add, cmp) cost columns, with the tie exact at column
level (the empty middle). The cost function is therefore NOT
injective on representation, and the plurality is realized by the
COARSER member being byte-smaller under both conventions — cost
equality does not track byte size. Convention-dependence is
confined to the class boundary (rand19's flip), never to the
plurality itself.

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator.
Ledger: λ185/201 consumed singly (326193f) → NEXT FREE λ186/202
(the landed-C-5 branch of the race guard executed exactly). Lane
CLOSED.
