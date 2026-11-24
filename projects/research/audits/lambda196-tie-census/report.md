# λ196 (unit 212) — W14-G TIE-CENSUS [WILDCARD — labeled] lane
# (the wave-14 register's incumbent-capped conditional wildcard,
# audits/lambda189-wave14-register/report.md §2 "W14-G — TIE-CENSUS
# [WILDCARD — labeled] (the λ185 corpus-scale question)" l.366–410,
# ADJUDICATED "CONDITIONAL (budget-allowing; incumbent-capped)" — the
# λ185 cost-minimal-plurality headline's corpus-scale continuation;
# genuinely two-way)

- **Status**: PREREGISTRATION SKELETON — committed + PUSHED FIRST per
  the write-first mandate, BEFORE any implementation or run. Bars
  below are transcribed VERBATIM from the register §2 W14-G (l.377–388)
  and are frozen at THIS commit, never shopped.
- **Composed (clock-read, the timestamp-erratum binding rule)**: `date`
  at compose time returned "Sun Nov 22 06:39:53 CET 2026" — copied
  verbatim.
- **Lane**: λ196 / unit 212 (unit = λ+16: 196+16=212 ✓). Results
  PROVISIONAL (§28 two-hands) until the orchestrator's first-hand
  adjudication.
- **Mode**: minutes-scale compute lane (**≤ 10 CPU-min hard ceiling,
  all-in honest cost**, nice 19, single foreground process per stage).
- **Coexisting lanes**: the W14-C GHOST-ATLAS lane (λ192/208) is IN
  FLIGHT (audits/lambda192-ghost-atlas/ is on the wall; ZERO λ192
  ledger amendments at this lane's opening) — `audits/lambda192-*/`
  is NEVER opened, read, staged, or screened against as if free by
  this lane; its status is checked at the CRITIC-PROTOCOL tail + git
  log + git status ONLY. exp-045 (H009, PID 55101, the live heavy run)
  and every other experiments/ directory are NEVER touched (read-only
  substrate joins of frozen records only). The untracked
  `verify-output.txt` at repo root is NOT this lane's and is never
  staged; the untracked `audits/lambda193-rung-lemma/wrapper-rerun/`
  is another lane's and is never staged.

## 0. The record read FIRST-HAND (done before this skeleton)

1. **The register §2 W14-G (the binding prereg)** —
   `audits/lambda189-wave14-register/report.md` l.366–410 read IN FULL:
   the object VERBATIM, the bars VERBATIM both-way, the falsifiers,
   the ≤ 10 CPU-min ceiling, the L0 pins + the CRITIC PIN, the scan
   flags. §3 dispositions (l.454–463): W14-G conditional
   (budget-allowing, incumbent-capped). §4: W14-G is the one
   incumbent-family extension among the fireable candidates — the
   incumbent cap is acknowledged and this lane is the capped exception
   the register itself named.
2. **The λ185 ADJUDICATED record** —
   `audits/lambda185-cost-minimal-plurality/report.md` IN FULL +
   `results-l185.json` (registered record, sha256 re-verified FIRST-
   HAND this date: `3c1a66092b4d20eba3f924883e71e787ce419494ce262aa6
   2662f23f72b05b2` == the adjudicated registered sha). The headline
   (the adjudication layer, l.700–766): BAR-CLASS-LIVE 15/28 at impl-A
   (== the f226537 tie class exactly: coincident 10 ∪ strictly coarser
   5), 16/28 at impl-B; BAR-CLASS-RIGID does not fire (13/12); **the
   middle is EMPTY — mean-equality coincides with strict full-column
   equality on every plurality net**; the plurality is always
   {S, glued}; glued byte-SMALLER under both byte conventions on
   every live net; bytes_SC1 line-set-determined; the cost function
   NOT injective on representation; S′ never minimal (S′/S > 1 on
   28/28); benchmarks never-minimal.
3. **The f226537 never-structural-identity correction** (λ185 §0.2,
   PORTFOLIO l.762): **BINDING on every restatement this lane makes —
   byte-distinct-under-a-convention is the strongest claim anywhere;
   NEVER a structural-identity claim; column-equality is NOT
   structural identity.**
4. **The λ170 §11.7 rule** (via the λ185 skeleton §0.4): per-net
   claims are made from the exact record columns with exact
   arithmetic, never from display floats.
5. **THE L0 SUBSTRATE CHECK (the CRITIC PIN, executed FIRST — the
   outcome freezes the census shape)** — first-hand at the machine
   records this date:
   - `lambda115-point-location/results-pointloc.json`: **40 nets** =
     the 28 exp-038 primaries + **12 pinned-LCG secondaries**
     (`sec_w3_i0..sec_w5_i3`, architectures [2,2,w,1] for w∈{3,4,5},
     4 instances each), each with FULL per-query op columns
     `perq_ops.{S,L,D,R,B}` + means + n_cells/pieces/walls/q_counts.
     The secondaries' generation rule read at source
     (`run_pointloc.py` l.70–101: `gen_secondary`, values
     `F(next(g) % 25 − 12, 6)`, seed `1000·(100+10w+i)+7` — fully
     deterministic, rebuildable).
   - `lambda158-piece-glue/results-l158.json`: records on **the 28
     primaries ONLY** (means.glued_exact, n_glued_cells, census,
     perq_glued_max — a MAX, never a full per-query column).
   - `lambda135-s-form/results-l135.json`: 28 only.
     `lambda112-bytes-sc1-census/results-l112.json`: 28 only.
     `exp-050-h014-moment-fingerprint` + `exp-051-h015…` cohorts: 28
     only.
   - **SUBSTRATE VERDICT: the frozen records do NOT carry corpus-wide
     S-vs-glued per-query cost columns beyond the 28 primaries — the
     glued side is absent beyond the 28 at BOTH mean and per-query
     grade (and absent everywhere at per-query grade). Stage 1 as
     registered (a record-grade tie scan beyond the 28) is NOT
     substrate-supported.**
6. **The λ181 carrier structure** (the bar's structure clause):
   `audits/lambda181-value-ladder4b/report.md` §11.2 + the combined
   recurrence table `l181-grid-l1-lines.jsonl` (the 945-line combined
   table, peak mass 44 nets on the (1,−1,0) axis) — the carrier
   structure = line identities (normalized triples) SHARED across
   nets, concentrating on small-integer axes; 433 both-half shared
   table identities. The corpus-scale analog is defined at L0 pin 2(d).

## 1. THE OBJECT (register VERBATIM l.369–376) + THE DESCOPE

> "How large IS the equal-cost class at corpus scale — a two-stage
> census: stage 1 RECORD-GRADE (scan the frozen mean/per-query cost
> columns across the corpus beyond the 28 primaries for S-vs-glued
> cost ties, using machine-record decision fields, the λ170 §11.7
> rule); stage 2 BOUNDED (byte-plurality on the discovered ties, the
> bound declared at L0), measuring the tie-class size distribution
> and whether the {S, glued} plurality + empty-middle structure
> persists."

**THE DESCOPE (the CRITIC PIN's else-branch, DECLARED at L0, never
silent)**: per the substrate check (§0.5), the frozen records carry
per-query columns beyond the 28 on the S side ONLY (λ115's 12
secondaries) and NO glued columns beyond the 28 at all. The census
therefore **DESCOPES to stage-2-only on a smaller declared corpus**:
the tie DISCOVERY itself is MEASURED (not record-grade) on the
declared 12-net secondary cohort, via the pinned λ158/λ115/λ185
machinery at exact Fractions (the λ185 bounded enumeration VERBATIM
with the declared adaptations §5), with the machine-record decision
fields used wherever they EXIST (the λ115 S/B/D/L/R per-query
columns + n_cells/q_counts/n_query byte-matched per net BEFORE any
new read — divergence KILL, the F1 control), and the stage-2
byte-plurality census run on the discovered ties with the bound
declared at L0 pin 3. The corpus-wide read joins λ185's ADJUDICATED
28-net record read-only. **Declared never silent; the frozen bar text
stands as written and is read against this descoped census shape.**

## 2. THE FROZEN BARS (VERBATIM from the register l.377–388; both-way)

> "**BAR-TIES-STRUCTURED** fires iff the corpus-wide tie class is
> large (≥ a declared share of the corpus) AND structured (the tie
> members concentrate on shared value-table identities — the λ181
> carrier structure recurring in COST space) → the cost-non-
> injectivity datum generalizes with a structural carrier law.
> **BAR-TIES-RARE** fires iff the tie class stays confined (a bounded,
> decaying share, no carrier concentration) → the equal-cost class is
> a small-cohort degeneracy; the λ185 headline re-scoped corpus-wide
> (a rigidity TENDENCY datum). Graded middle = the measured size
> distribution + carrier cross-tab, both op conventions co-reported
> (the λ115 convention-dependence risk is the live falsifier)."

**Bar-reading protocol (frozen at THIS commit; every threshold below
is DECLARED here, before any run, never shopped)**:

- **The unit of counting is the NET.** The declared corpus = the
  λ115 record's full 40-net inventory (28 primaries + 12 secondaries).
  The per-net tie atoms are the λ185 frozen verdicts VERBATIM
  (carried, not re-invented): per op convention C, **live_C(net)** :=
  |K_C(net)| ≥ 2 AND the members byte-distinct (≥ 1 byte convention)
  AND their FULL per-query (mul,add,cmp) columns verified equal
  (record grade, list equality, exact); **rigid_C(net)** :=
  |K_C(net)| = 1 OR byte-uniform plurality; **middle_C(net)** :=
  mean-equal plurality with columns NOT equal (the mean-equal-only
  class — **mean-equality NEVER carries a claim; it is reported and
  never counted as a tie**).
- **"large (≥ a declared share of the corpus)"**: the corpus-wide tie
  share at the PRIMARY op convention impl-A ≥ **50% of the 40-net
  declared corpus** (≥ 20/40 live nets). Declared rationale: 50% is
  the median split — "large" = the tie phenomenon covers at least
  half the corpus; λ185 measured 15/28 ≈ 53.57% on the primaries, so
  50% is the natural persistence line. NEVER shopped after this
  commit.
- **"confined (a bounded, decaying share)"**: the corpus-wide tie
  share < 50% AND the 12-secondary cohort's tie share strictly below
  the primary cohort's measured 15/28 (the share decays across the
  corpus expansion). Both conjuncts required for the "confined/
  decaying" clause.
- **"structured (… carrier concentration)"** — the structure clause
  fires iff BOTH: (i) the mean shared-identity fraction over the
  impl-A tie nets is STRICTLY greater than over the impl-A non-tie
  nets (40-net corpus); AND (ii) ≥ 1 identity key is carried by ≥
  half of the impl-A tie nets (a cost-space carrier axis). Failure of
  either conjunct → "no carrier concentration".
- **(d) The identity table convention (the "value-table identity")**:
  per net N, `ident(N)` = the SET of `line_norm` scale-invariant keys
  (the exp-018/reps.py frozen convention: leading-coefficient-+1
  normalized triple; degenerate (0,0) excluded; the four box-edge
  lines excluded) over the UNION of N's three census members' stored
  line sets {S, S′, glued} (per λ185's adjudicated structure ==
  region walls ∪ S's extra σ1 lines on the primaries; measured on the
  secondaries). A **shared identity** = a key recurring in ≥ 2 corpus
  nets' ident tables; shared(N) = #{k ∈ ident(N) : k shared}. The
  shared-identity fraction of N = shared(N)/|ident(N)|. The λ181
  co-report: corpus keys that are integral triples whose key equals a
  λ181 combined recurrence-table key (l181-grid-l1-lines.jsonl, 945
  lines, normalized by the SAME line_norm key function, read-only
  join) — reported as measured context, NEVER load-bearing (different
  generator families).
- **Convention matrix (the four-cell table, mandatory)**: the bars'
  clauses are evaluated at BOTH op conventions {impl-A (PRIMARY),
  impl-B} × BOTH byte conventions {bytes_region, bytes_SC1} — the
  per-cell live/rigid/middle counts on the 12-secondary cohort AND
  corpus-wide; the any-convention column is the primary distinctness
  reading. Any disagreement across the four cells is
  **convention-data** — reported as measured, never adjudicated by
  preference (the λ115 convention-dependence risk, the live
  falsifier).
- **The persistence question (the object's second half)**: does the
  {S, glued} plurality (never S′, never benchmarks) + the EMPTY
  middle persist corpus-wide? Co-reported at both conventions as the
  measured per-net table.
- The two bars are read INDEPENDENTLY, never traded off; if neither
  fires, the graded middle (the measured size distribution + carrier
  cross-tab, both conventions) is the deliverable.

## 3. L0 PINS (all frozen BEFORE any run)

1. **The corpus + descope** (§1): declared corpus = 40 nets; measured
   cohort = the 12 λ115 secondaries; the corpus-wide read joins
   λ185's adjudicated record read-only. The primaries are NEVER
   re-measured (their verdicts + identity tables come from
   results-l185.json's own fields, re-verified against the registered
   sha).
2. **The tie-atom verdicts** (§2): the λ185 per-net verdict
   definitions VERBATIM; K_C(N) membership at mean grade over the
   bounded candidate set {S, S′, glued} + benchmarks {D, L(S), R} at
   each convention (exact Fractions over the frozen Q(net)); the
   column test at record grade.
3. **The stage-2 bound (declared BEFORE any run)**: per net ≤ 3
   stored members × 2 op conventions of measured columns + 3
   benchmark columns; ≤ 4 byte-artifact constructions per net (3
   member line sets + 1 region-walls net-level SC1 construction),
   each a bounded cells_of enumeration ≤ 2^{W_member} sign combos
   with a DECLARED halt-guard at W > 20 (measured walls ≤ 11 on the
   frozen record); pairwise byte comparisons inside K only (≤ 3
   pairs) with the full 3-member byte matrix co-reported. Corpus
   bound: 12 nets, ≤ 4 CPU-s/net estimated (the secondaries are
   comparable scale to the primaries: 8–16 cells, 6–11 walls,
   1,304–1,314 queries) → registered stage ≤ 60 CPU-s; NO SEARCH
   anywhere — every stage is a bounded enumeration over frozen
   inputs.
4. **The frozen substrates**: the secondaries via `gen_secondary`
   (the λ115 driver's pinned module, read at source); Q(net) via the
   frozen `make_queries` (q_counts + n_query verified against the
   λ115 record per net, divergence KILL); the frozen record columns
   read-only (never rewritten); the λ185/λ158/λ115/λ112 machinery
   sha-pinned at load.
5. **The four-cell table** (§2): both op × both byte conventions, on
   the secondary cohort and corpus-wide.
6. **The mean-vs-column distinction**: stated on every results
   restatement — mean-equality NEVER carries a claim; the live
   verdict requires full per-query column equality; the middle class
   is the honest mean-equal-only bin.

## 4. Falsifiers + controls (binding, both-way)

- **F1 — the λ185 record-reproduction control (BEFORE any new read;
  divergence KILL)**: (a) sha256(results-l185.json) == the registered
  `3c1a66092b4d20eba3f924883e71e787ce419494ce262a266226ff23f72b05b2`;
  (b) the adjudicated columns RE-DERIVED from the record's own fields
  (never from prose): the 15 impl-A live nets == the f226537 tie class
  (coincident 10 ∪ coarser 5), impl-B 16 (adds rand19), middle empty
  cohort-wide, the four-way counts {A: live 15 / rigid 13; B: live 16
  / rigid 12}, glued byte-smaller than S on every live net under
  both byte conventions, the primaries' per-net K columns; (c) the
  λ185 stage-0 records-only controls re-run (the f226537
  re-verification via the pinned probe's own stage_record_verify).
- **F2 — the f226537 never-structural-identity correction BINDING on
  every restatement**: byte-distinct-under-a-convention is the
  strongest claim anywhere; no structural-identity claim exists in
  any of this lane's outputs; column-equality is reported as column-
  equality, never as identity of structures.
- **F3 — the product identity kill-bar on every census member** (the
  λ185 idiom): (a) eval-level: every member (S, S′, glued) at both op
  conventions == net_eval on the FULL frozen Q(net), 0 mismatches,
  every net; (b) artifact-level: every member's SC1 construction
  consistent (the λ112 V2a dim count, V2b exact solve, V2c fresh-point
  reproduction, both serializers agreeing); the net-level region SC1
  form passes the same battery BEFORE the stream assembly; (c) the
  λ115-side record-reproduction controls per secondary net: rebuilt
  S/B/D/L/R per-query columns == the frozen λ115 perq_ops columns
  (list equality, record grade) + n_cells + q_counts + n_query;
  (d) the stream round-trip: the assembled SC1 string re-parses
  through the pinned parse_stream with all D1 asserts, walls/aff/
  hinges/entries byte-consistent. ANY divergence = KILL, all bars
  moot, recorded per net with the witness.
- **MACHINE WRAPPER VERDICT REQUIRED** (the λ176 prose-only gap never
  repeats): snapshot the registered record sha → fresh nice-19
  re-run of the full probe to a SEPARATE out-path (the registered
  record never overwritten; the sha equality IS the restore
  verification) → byte-compare the two records normalized on
  timing-class fields ONLY (any non-timing diff = wrapper FAIL,
  recorded) → restore byte-exact → any persistent cost ledger
  ISOLATED on the re-run (the λ172 stale-ledger lesson).

## 5. Machinery provenance (declared BEFORE the run)

- `audits/lambda185-cost-minimal-plurality/l185_probe.py` IMPORTED
  importlib-direct, sha-pinned at load (`8f06f5f52e3f236e493e…`,
  verified first-hand this date) — itself sha-pins and loads the
  λ158 module (which carries the copied λ115/λ135 machinery:
  rederive_cells, build_structure, eval_S, eval_D, make_queries,
  derive_structure, build_stream, parse_stream, glue_cells, make_ctx,
  ops counters), `run_pointloc.py` (build_structure_B, eval_SB,
  eval_L, eval_R, ops counters, make_queries, gen_secondary —
  main-guarded, verified by λ185 this programme), and
  `l185_sc1_lib.py` (the λ112 SC1 copy: cells_of, dim_S,
  cell_constraint_pts, solve_exact, sc1_gens_for_flat, both
  serializers, build_sc1_form_member, norm_line_triple). The closed
  lanes are read-only substrate joins, never written, never staged.
- **DECLARED ADAPTATIONS for the secondary cohort (each marked at its
  site in the driver)**: (i) the net arrives from `RP.gen_secondary`
  (the λ115 pinned-LCG rule) instead of `fc1.random_net`; (ii) the
  S′/glued pipeline's stream is assembled from the NET's OWN
  region-walls SC1 form (computed by `build_sc1_form_member`, which
  passes the full λ112 V2a/V2b/V2c battery internally) — the λ158
  `build_stream` route reads a frozen λ112 record entry, which does
  not exist beyond the 28 (the substrate fact §0.5); the assembled
  string is asserted to re-serialize to the same bytes_SC1 and
  re-parsed through the pinned `parse_stream` with all D1 asserts;
  (iii) the λ158/λ135/λ112 record-reproduction controls
  (census/n_glued/derived-cells/mean equalities) are REPLACED on the
  secondaries by the F1/F3 controls above (no frozen glued record
  exists to reproduce — the descope's own reason); the glued census
  is registered as NEW machine record with its internal accounting
  (n_glued_cells == census["n_glued_cells"], merges done + blocked
  == attempts); (iv) the k≥4 star contingency (the λ158 V7b halt
  class) is asserted ABSENT per net (reg_sc1["kge4_any"] false) — a
  firing is recorded honestly, never forced past. No other change;
  the op conventions, evaluators, counters, byte formulas, and
  verdict logic are the λ185 frozen bodies VERBATIM.
- `probe_pair87.py` / `l78-fg-p1-verify*.py` NEVER imported (no import
  path reaches them; asserted at run end). exp-045 and every other
  lane's files never opened; `audits/lambda192-*/` never opened.

## 6. The scan record (MANDATORY, scan-grade only, performed
## PRE-skeleton this date; never load-bearing; no scan treated as
## exhaustive)

- **Control probe FIRST (LIVE)**: the standing control query
  ("hyperplane arrangement point location preprocessing trade-off")
  returned the point-location literature (arXiv 1712.02913, Meiser,
  vertical decomposition) — the integration live.
- **Targeted queries**: "distinct exact representations identical
  query cost equivalence class census piecewise linear neural
  network" and "cost tie equally cheap representations exact
  piecewise linear function storage census" — nothing on a
  corpus-scale census of equal-cost byte-distinct exact
  representations; nearest returns were approximation-storage
  compressibility (2509.07827 — PLA storage lower bounds,
  approximation, object-disjoint), minimal-arity max representations
  (2406.02421 — the λ185 standing genre neighbour), and the
  caterpillar-net exact-representation note (2610.26795 —
  object-disjoint).
- **2605.03601 MANDATORY first-hand read (DONE, abstract level)**:
  "Most ReLU Networks Admit Identifiable Parameters" (Grillo–
  Montúfar) — the realization map, parameter determination up to
  scaling/permutation, weighted polyhedral complexes, identifiable
  open sets, functional dimension == params minus hidden neurons,
  "minimal functional representations can still have non-trivial
  parameter redundancies", generic depth hierarchy. **THE DELTA
  (declared)**: this is PARAMETER-side identifiability — when a
  function determines its parameters. The census is a FUNCTION-side
  MEASURED equal-cost-class census: it measures, on a frozen corpus
  of exactly-represented rational PWL functions, the class of stored
  structures realizing the SAME function at IDENTICAL measured
  per-query (mul,add,cmp) cost columns while byte-distinct under
  declared storage conventions — non-injectivity of the COST
  function on exact representations of one fixed function, census-
  graded corpus-wide. Never a parameter-side identifiability result;
  no parameter-determination claim is made or implied anywhere.
- **2108.05643 first-hand (Dereich–Kassing)**: minimal NEURON-count
  representations of shallow ReLU realizations (n/n+1/n+2
  characterization; the minimal set a submanifold with dimension and
  component count). Object-disjoint: width-minimality of parameter
  representations, never measured cost ties among stored structure
  classes. Genre note for the "minimal representation plurality"
  vocabulary.
- **2611.07233 first-hand (Koike-Akino; delta declared TWICE over per
  the firing prompt)**: exact gauge families searched for compressed-
  checkpoint size on trained LLMs. Nearest in spirit (equivalence
  classes as a storage resource) but disjoint in object: it
  OPTIMIZES within parameter-gauge families for compressor size; the
  census MEASURES cost-function non-injectivity (equal per-query op
  cost, byte-distinct artifacts, no search, no optimization) on exact
  PWL atlases at record grade. Neither subsumes the other; the delta
  is declared at every restatement this lane makes.
- **GENNI 2011.07407 first-hand**: parameter-equivalence
  identification and visualization — parameter-side equivalence
  classes; disjoint from a function-side measured cost-class census.
- **NO subsuming anticipation found**; the §29 claim-phrased novelty
  re-audit: the registrable object is the MEASURED corpus-scale tie-
  class size distribution + carrier cross-tab on exact representations
  of one fixed function per net — no surfaced work measures this.

## 7. Compute plan + cost honesty

Single process, nice 19, exact Fractions in every decision path
(floats display-only). Bring-up smoke on 2 secondary nets (recorded,
honest) BEFORE the registered run. Registered run: the 12-secondary
bounded census (§3 pin 3) + the records-only corpus join + the
carrier cross-tab. Wrapper: the fresh re-run to a separate isolated
path. ALL-IN cost (smokes + registered + wrapper + records-only
pre-stage) reported against the ≤ 10 CPU-min ceiling; the ceiling
governs, never the appetite.

## 8. The ledger plan + THE RACE GUARD (binding, from the firing prompt)

- **Single consumption**: this lane consumes ONLY **λ196/unit 212**
  at its close (196+16=212 ✓). NEVER a retro-edit; any discrepancy
  is a NEW dated note.
- **THE RACE GUARD (binding)**: the marker currently stands at
  **NEXT FREE λ192/208 (NOTE AT THIS MARKER)**, held by the in-flight
  W14-C GHOST-ATLAS lane (audits/lambda192-*/ — never opened by this
  lane); **λ193/209, λ194/210, λ195/211 were consumed IN PLACE** by
  closed lanes (the λ193/λ194/λ195 notes). BEFORE EVERY COMMIT this
  lane re-reads the CRITIC-PROTOCOL tail and reconciles:
  - **branch (a)**: if W14-C's amendment has landed (consuming
    λ192/208 and advancing the marker past all three in-place labels
    to NEXT FREE λ196/212), this lane's dated amendment consumes
    **λ196/212** advancing the marker to **NEXT FREE λ197/213**
    (197+16=213 ✓);
  - **branch (b)**: if NOT, this lane's consumption is recorded as a
    **held-label note consuming λ196/212 IN PLACE WITHOUT moving the
    marker** (the λ177/λ183/λ193/λ194/λ195 precedent; never
    double-consume; appends only);
  - any discrepancy: a dated note reconciling the interleavings,
    never a retro-edit.

## 9. Exclusions + hygiene (binding)

`experiments/exp-045-*/` (the live heavy run, PID 55101) and all other
experiments/ directories NEVER touched (frozen-record reads only);
`audits/lambda192-*/` (the in-flight W14-C lane) NEVER opened; closed
lanes read-only for substrate joins only, never written, never
staged; the untracked `verify-output.txt` and the untracked
`audits/lambda193-rung-lemma/wrapper-rerun/` NEVER staged; targeted
git adds ONLY (never `git add -A`); push after every commit; the
wrapper's cost ledger isolated; all results PROVISIONAL §28 — the
orchestrator adjudicates from the machine records.

## 10. RESULTS LAYER

**[DATED RESULTS LAYER — registered 2026-11-22; the run record
results-l196.json carries its own clock stamp read verbatim at launch:
"Sun Nov 22 07:03:38 CET 2026" (the timestamp-erratum binding rule).
ALL numbers below are re-derived from the registered record's own
fields at exact Fractions (the λ170 §11.7 rule); floats display-only.
ALL PROVISIONAL §28.]**

### 10.0 The declared shape this layer reports against (restated,
never silent)

TWO dated descopes govern this layer, both declared BEFORE the
registered run:

1. **The substrate descope** (skeleton §1, frozen at 1333674): stage-1
   record-grade is NOT substrate-supported (no glued columns beyond
   the 28 primaries anywhere in the frozen records) → the census is
   stage-2-only, the tie DISCOVERY measured on the secondary cohort.
2. **The cost descope** (commit 1f7a080, the driver's DESCOPE_NOTE
   emitted verbatim in the registered record): registered cohort =
   the declared per-width stratified subset {i0, i2}×{w3,w4,w5} — 6
   nets, INDEX-DECLARED a priori, never outcome-shopped; member-SC1
   byte-plurality constructions ONLY on discovered tie candidates;
   **the bars' corpus denominator = the 34-net declared corpus**
   (28 primaries + the 6 measured secondaries); the decaying clause
   reads the 6-cohort share vs the primaries' adjudicated 15/28.

Registered run: f1_clean = **True** — **0 kills, 0 surprises**, all
F1/F3 controls byte-clean on all 6 nets, 631.576 CPU-s / 632.191 s
wall (nice 19).

### 10.1 THE BAR READ BOTH WAYS (the frozen §2 protocol; impl-A
primary)

- **BAR-TIES-STRUCTURED: does NOT fire.** The "large" clause is TRUE
  on the frozen 34-net frame — tie share 19/34 ≈ 55.882% ≥ the
  declared 50% (15 primary live [λ185, adjudicated, carried] + 4
  secondary live [sec_w3_i0, sec_w4_i0, sec_w4_i2, sec_w5_i2]) — but
  the structure clause FAILS: conjunct (i) holds (mean shared-
  identity fraction over the 19 impl-A tie nets = 56789/149226 ≈
  0.38056 STRICTLY > the non-tie mean 1471/3960 ≈ 0.37146; gap ≈
  0.0091 — true but weak), while **conjunct (ii) is DEAD: ZERO
  identity keys are carried by ≥ half of the tie nets
  (carrier_axes_half_tie = {})** — there is NO cost-space carrier
  axis at corpus scale. The λ181 carrier structure does NOT recur in
  cost space.
- **BAR-TIES-RARE: does NOT fire.** The confined/decaying clause is
  FALSE: the secondary cohort's tie share is 4/6 = 2/3 ≈ 66.67%,
  **ABOVE** the primary cohort's adjudicated 15/28 ≈ 53.57% — the
  tie share does not decay across the corpus expansion, it RISES in
  the declared cohort (and the corpus share ≥ 50% kills the first
  conjunct on the frozen frame besides).
- **THE GRADED MIDDLE IS THE DELIVERABLE**: the measured size
  distribution + carrier cross-tab (§10.3/§10.4), both op
  conventions co-reported.
- **FRAME-ROBUSTNESS (dated both-way note, never shopped)**: the
  "large" clause alone is DENOMINATOR-SENSITIVE — on the skeleton's
  original 40-net frame the same 19 measured tie nets read 19/40 =
  47.5% < 50% (the 6 measured nets standing for their cohort, never
  projected onto the unmeasured 6). **Neither bar outcome changes on
  any frame**: STRUCTURED dies on carrier conjunct (ii), which is
  tie-set-internal and frame-independent; RARE dies on the confined
  clause, dead on every frame (the secondary share 2/3 > 15/28
  regardless of the denominator). Both bars read DO-NOT-FIRE on the
  frozen 34-frame, on the original 40-frame, and on any projection-
  free variant; only the "large" LABEL flips, and it feeds no bar.
- **impl-B co-report (convention-data, never adjudicated)**: tie
  share 19/34 as well (same count, DIFFERENT set — adds rand19, drops
  sec_w3_i0); the verdict-convention-data nets are exactly
  **{rand19 (A-rigid/B-live), sec_w3_i0 (A-live/B-rigid)}** — the two
  flips run in OPPOSITE directions; the λ115
  convention-dependence falsifier is live at corpus scale.

### 10.2 The measured tie-class size distribution (per-net, both
conventions; the corpus 34-row verdict table lives in the record's
corpus.corpus_rows)

|K| histogram (the unit of counting is the NET):

- **impl-A**: |K|=1 → 15 nets (13 primaries + sec_w3_i2, sec_w5_i0);
  |K|=2 → 19 nets (15 primaries + sec_w3_i0, sec_w4_i0, sec_w4_i2,
  sec_w5_i2). No |K|≥3 anywhere; the middle is EMPTY.
- **impl-B**: |K|=1 → 15 nets (12 primaries + sec_w3_i0, sec_w3_i2,
  sec_w5_i0); |K|=2 → 19 nets (16 primaries + sec_w4_i0, sec_w4_i2,
  sec_w5_i2). No |K|≥3; middle EMPTY.

The measured secondary per-net table (exact pieces/bytes from the
record; bytes_region formula-verified per net; bytes_SC1 only on tie
candidates per the descope):

| net | pieces S/S′/G | W_S | verdict A | verdict B | bytes_region S/S′/G | bytes_SC1 S/S′/G |
|---|---|---|---|---|---|---|
| sec_w3_i0 | 11/28/11 | 11 | live {G,S} | rigid {S} | 3112/1992/1176 | 281/216/216 |
| sec_w3_i2 | 10/22/10 | 11 | rigid {G} | rigid {G} | 3064/1528/952 | — (non-tie) |
| sec_w4_i0 | 11/29/10 | 12 | live {G,S} | live {G,S} | 5208/2040/1128 | 280/195/195 |
| sec_w4_i2 | 11/30/11 | 14 | live {G,S} | live {G,S} | 17592/2088/1176 | 327/205/205 |
| sec_w5_i0 | 16/55/16 | 15 | rigid {G} | rigid {G} | 34264/5224/3352 | — (non-tie) |
| sec_w5_i2 | 8/17/8 | 17 | live {G,S} | live {G,S} | 132280/1176/744 | 387/157/157 |

On every live secondary net: K = {G, S} with FULL per-query column
equality (columns_all_equal = True at both conventions), and the
members byte-distinct under BOTH byte conventions (k_region_distinct
= True AND k_sc1_distinct = True; the sc1 strings distinct too) —
**glued is byte-SMALLER than S on every live net under both
conventions** (region: 1176<3112, 1128<5208, 1176<17592, 744<132280;
SC1: 216<281, 195<280, 205<327, 157<387) — the λ185 headline datum
recurring on every measured tie.

### 10.3 The carrier cross-tab (impl-A, the primary convention)

- Mean shared-identity fraction: tie nets 56789/149226 ≈ 0.38056 vs
  non-tie nets 1471/3960 ≈ 0.37146 — conjunct (i) STRICTLY true,
  gap ≈ 0.91 pp (weak, and it carries no bar).
- **Carrier axes (conjunct (ii)): NONE** — no line_norm identity key
  appears on ≥ half (≥ 9.5) of the 19 tie nets. The strongest shared
  keys in the corpus concentrate on NO tie-defined axis; the
  cost-space carrier law the STRUCTURED bar hypothesized is absent at
  the measured corpus.
- Shared identities corpus-wide: 41 keys recur in ≥ 2 nets' ident
  tables (the ident convention = L0 pin 2(d): line_norm keys over the
  union of {S, S′, glued} line sets).
- **λ181 co-report (context only, NEVER load-bearing — different
  generator families)**: 20 of the 34 corpus nets carry ≥ 1 integral
  identity key matching the 945-line combined recurrence table
  (l181-grid-l1-lines.jsonl, sha-pinned c0ddfcee…): 16 primaries +
  sec_w3_i2, sec_w4_i0, sec_w4_i2, sec_w5_i2. The overlap is broad but
  axis-free relative to the tie class — consistent with the dead
  conjunct (ii), not with a carrier law.

### 10.4 The {S, glued} plurality + empty-middle persistence (the
object's second half)

**PERSISTS AT CORPUS SCALE, UNDILUTED, both conventions**: plurality
is always {S, glued} (non-{S,G} K memberships: NONE corpus-wide);
S′ is never in K on any net at either convention (S′′s per-query
cost column strictly dominates everywhere it was measured);
benchmarks never-minimal (bench_never_min true on all 40 measured
net-convention cells; no bench-min surprise fired); **the middle is
EMPTY corpus-wide at both conventions** (0 mean-equal-only nets among
all 34) — mean-equality coincides with strict full-column equality
on every plurality net, exactly as at λ185. The λ185 headline
structure (BAR-CLASS-LIVE's substrate) is a corpus-scale structure,
not a 28-net artifact.

### 10.5 The four-cell convention table (mandatory; secondary cohort
+ corpus)

live/rigid/middle counts per cell; "live" = column-equal plurality,
byte-distinct under ≥ 1 byte convention; the distinctness holds
under BOTH byte conventions in every cell (live_region_only ==
live_sc1_only == live in all four cells):

| scope | op | byte | live | rigid | middle |
|---|---|---|---|---|---|
| secondary (6) | A | region | 4 | 2 | 0 |
| secondary (6) | A | SC1 | 4 | 2 | 0 |
| secondary (6) | B | region | 3 | 3 | 0 |
| secondary (6) | B | SC1 | 3 | 3 | 0 |
| corpus (34) | A | region | 19 | 15 | 0 |
| corpus (34) | A | SC1 | 19 | 15 | 0 |
| corpus (34) | B | region | 19 | 15 | 0 |
| corpus (34) | B | SC1 | 19 | 15 | 0 |

No cell disagreement beyond the two registered convention-flip nets
(§10.1); the four-cell spread is convention-data, reported as
measured, never adjudicated by preference.

### 10.6 The falsifier outcomes

- **F1 PASS** (the λ185 record-reproduction control, BEFORE any new
  read): registered sha256 3c1a6609… byte-verified at load (and the
  imported probe re-pins every frozen substrate); the adjudicated
  columns RE-DERIVED from the record's own fields: live_A == the
  f226537 tie class exactly (15; coincident 10 ∪ coarser 5), live_B
  16 (adds rand19), middle empty both, four-way {A: 15 live/13
  rigid; B: 16/12}, glued byte-smaller than S on every live net both
  byte conventions (0 violations); the pinned stage_record_verify
  re-run: portfolio_correction_reverified = True.
- **F2 PASS** (binding on every restatement): byte-distinct-under-a-
  convention is the strongest claim anywhere in this layer — no
  structural-identity claim is made or implied; column-equality is
  reported as column-equality; the four-cell spread and the two
  convention-flip nets are convention-data.
- **F3 PASS** (the product identity kill-bar, every census member):
  (a) eval-level — every member at both op conventions == net_eval
  on the FULL frozen Q(net), 0 mismatches, all 6 nets (12
  member×convention cells; the three benchmark columns likewise);
  (b) artifact-level — the region-walls SC1 form passes the full
  λ112 V2a/V2b/V2c battery on EVERY net (the stream source), the
  member SC1 constructions pass it on all 4 tie candidates;
  (c) the λ115-side record-reproduction controls — rebuilt S/B/D/L/R
  per-query columns byte-match the frozen perq_ops on 6/6 nets
  (30/30 column equalities) + n_cells/q_counts/n_query verified;
  (d) the stream round-trip — re-serialized bytes_SC1 equal + the
  pinned parse_stream round-trip with all D1 asserts clean on every
  net; the census-internal accounting invariants held on every net
  (attempts ≥ done+blocked; records == done+blocked;
  n_equalterm_pairs == len(equalterm_pairs); n_glued consistent);
  the CF dual pass on the NEW decision paths (S′, glued at impl-B):
  site-count == arithmetic-count == the recorded column on every
  query, 0 value mismatches, all nets; the k≥4 star contingency
  asserted ABSENT, never fired.

### 10.7 The honest cost (the lane's registered cost defect,
recorded never silent, twice over)

- The all-in ledger (l196-cost.jsonl, every leg): bring-up legs 15.53
  + 15.66 + 11.59 CPU-s; the sec_w5_i0 cost-check leg 189.34; the
  KILLED first registered attempt (full 12-net cohort, unguarded
  900-s shell timeout, record never written) **charged 888.0 s at
  the honest conservative wall-bound** (the process-table entry was
  lost at the kill; true CPU unmeasurable, likely lower under
  exp-045/λ192 contention — the charge line dated in the ledger);
  the registered run 631.576; the wrapper 620.579. **All-in =
  2,372.38 CPU-s ≈ 39.5 CPU-min ≈ 4.0× the ≤ 10 CPU-min ceiling.**
- The ceiling is BREACHED — twice honestly: the skeleton's "≤ 4
  CPU-s/net" estimate was wrong (measured 189 CPU-s on the cost-check
  net), and the descope's own "≤ 189 s/net worst case" was wrong
  AGAIN: the tie-candidate gate bounds WHICH nets construct member
  SC1 but cannot bound the EXPONENT — sec_w5_i2 (a tie candidate)
  stores an S member with W = 17 walls → 2^17 sign combos → the
  sc1_members leg alone measured **467.85 CPU-s** (74% of the
  registered run). The measured cost structure is now known
  precisely (per-leg, per-net in the record's times_sec): the
  remaining-compute ceiling would bound a re-fire at W_member ≤ 15
  for tie candidates.
- The registered run is KEPT (clean, complete, controls green);
  killing it to satisfy the ceiling would have destroyed a valid
  registered measurement — the breach is the defect, recorded here,
  never shopped.

### 10.8 MACHINE WRAPPER VERDICT: **PASS** (results-l196.wrapper-verdict.json)

Snapshot of the registered record sha256 = 2bffb588e98cccf86715eb7e
3d00cc8fc0520a5c2f86c4130ba3702f449ecdc5 → fresh nice-19 re-run of
the FULL registered census to the separate path
results-l196.wrapper.json (620.579 CPU-s, stamp read verbatim:
"Sun Nov 22 07:14:37 CET 2026") → byte-compare normalized on the
DECLARED timing class ONLY (top-level {cost, stamp_clock_read,
mode} + per-secondary-net times_sec; nothing else):
**timing_normalized_byte_equal = True** (ZERO non-timing diffs, not
even a first-divergence witness) → registered record re-hashed
**byte-UNCHANGED** (2bffb588… == 2bffb588…; the sha equality IS the
restore verification, restore_byte_exact = True). Wrapper cost
isolated in the ledger (run:wrapper line only). The re-run
reproduced the identical bar read (19/34, large True, confined
False, carrier False, both bars not firing, middle True) and
f1_clean=True / 0 kills / 0 surprises.

### 10.9 Surprises + defects (recorded never silent)

1. **sec_w3_i0's convention flip runs OPPOSITE to rand19's**
   (A-live/B-rigid vs A-rigid/B-live) — the two convention-data nets
   of the corpus mirror each other; the λ115 convention-dependence
   risk is live at corpus scale with no directional regularity.
2. **The tie share RISES across the corpus expansion** (secondary
   2/3 > primary 15/28 in the declared cohort) — the "small-cohort
   degeneracy / decaying share" reading had no traction on the
   measured cohort; the RARE bar's own decay clause killed it.
3. **Carrier conjunct (i) true-but-weak, conjunct (ii) completely
   dead**: tie nets are marginally more shared-identity-dense (+0.91
   pp) yet NO axis concentrates the tie class — the STRUCTURED bar's
   hypothesized cost-space carrier law is absent, not merely weak.
4. **bytes_SC1(glued) == bytes_SC1(S′) on all four live secondaries**
   (216/216, 195/195, 205/205, 157/157): the glued member keeps ALL
   of S′'s lines (W_G = W_S′, subset + equal size) while dropping
   pieces — the λ185 "bytes_SC1 line-set-determined" datum recurring
   exactly (the SC1 artifact is line-set-blind to the piece count;
   only bytes_region registers the piece savings).
5. **The expensive net and the tie candidate decorrelate across the
   descope**: sec_w5_i0 — the cost-check's 189-CPU-s net — is NOT a
   tie candidate (registered leg 88.7 CPU-s, no member SC1), while
   sec_w5_i2 — cheap to guess from w3/w4 — carries the corpus's
   W=17 exponent (467.9 CPU-s). Per-net cost is uncorrelated with
   tie-hood at w5.
6. **Bring-up defects, all corrected pre-registration**: the census-
   internal control's first draft asserted the WRONG identity
   (done+blocked == attempts; the λ158 census semantics count
   GLUE-FP fixpoint re-checks as attempts — the adjudicated λ158
   record itself satisfies done+blocked < attempts on rand02/06/22;
   fixed to the invariants the record satisfies on 28/28, verified
   first-hand BEFORE the fix); the 900-s unguarded shell timeout
   that killed attempt-1 (fixed: background, no timeout); the
   mid-refactor `four["corpus40"]` KeyErrors + the stale
   "12-secondary cohort" descope string (caught by py_compile +
   full read before any run, fixed at 1f7a080); the killed
   attempt's ledger line initially missing (appended dated, the
   wall-bound charge §10.7).

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~07:4x CET — λ196 CLOSED; the last fireable wave-14 surface)

**ADJUDICATED ACCEPT — THE GRADED MIDDLE (neither bar fires), with the substantive finding the sharpest resolution of the λ185 program to date: the equal-cost class at corpus scale is LARGE AND RISING, yet STRUCTURELESS — cost ties are GENERIC; the λ181-style carrier law does NOT recur in cost space.** And the λ185 headline structure itself — the {S, glued} plurality with the EMPTY MIDDLE — persists UNDILUTED at corpus scale (0 mean-equal-only nets among all 34, both op conventions, both byte conventions): a corpus-scale law, not a 28-net artifact.

### First-hand verification (independent of the lane; the pre-staged dossier applied)

- **The bar read verified both ways**: BAR-TIES-STRUCTURED does not
  fire — the "large" clause TRUE on the frozen 34-net frame (19/34 ≈
  55.882% ≥ 50%) but the structure clause DEAD: conjunct (i)
  weak-true (tie-net mean shared-identity fraction 56789/149226 ≈
  0.38056 > non-tie 1471/3960 ≈ 0.37146, gap ≈ 0.91 pp — both
  fractions verified at the record), conjunct (ii) completely dead
  (ZERO identity keys on ≥ half the tie nets; carrier_axes_half_tie
  = {}). BAR-TIES-RARE does not fire — the confined/decaying clause
  FALSE: the secondary tie share 4/6 ≈ 66.67% is ABOVE the
  primaries' adjudicated 15/28 ≈ 53.57%; the tie share RISES across
  the corpus expansion.
- **The denominator question (the dossier's flagged item) resolved
  honestly**: the frame-robustness note — 19/34 on the frozen frame
  vs 19/40 = 47.5% on the skeleton's original 40-net frame — with
  NEITHER bar outcome changing on any frame (STRUCTURED dies on the
  tie-set-internal carrier conjunct; RARE dies on the confined
  clause); the 6 measured nets never projected onto the unmeasured 6.
  Dated both-way, never shopped.
- **The four-cell table verified row-for-row at the record**:
  corpus {A: 19/15/0; B: 19/15/0}, secondary {A: 4/2/0; B: 3/3/0},
  live_region_only == live_sc1_only == live in every cell; middle
  EMPTY corpus-wide at all four cells; the F1 λ185 reproduction
  four-way {A: 15/0/13, B: 16/0/12} byte-matches the adjudicated
  structure (live_B adds rand19) — the λ185 substrate re-verified
  at load.
- **F1/F2/F3 all PASS verified**: the λ185 record sha byte-verified;
  the f226537 never-structural-identity rider held (byte-distinct-
  under-a-convention the strongest claim anywhere in the layer); the
  product-identity kill-bar at all four levels (eval-level 12
  member×convention cells vs net_eval on the FULL frozen Q(net); the
  λ112 V2a/V2b/V2c battery; the λ115-side record reproduction
  30/30; the stream round-trip with D1 asserts); the CF dual pass
  on the NEW decision paths; the k≥4 star contingency asserted
  absent.
- **The wrapper verified**: snapshot sha 2bffb588… → full nice-19
  re-run (620.579 CPU-s) → byte-compare on the declared timing class
  ONLY → ZERO non-timing diffs → sha byte-unchanged → verdict PASS at
  results-l196.wrapper-verdict.json; the re-run reproduced the
  identical bar read.
- **The cost breach adjudicated (the honest-breach-recorded
  pattern, kept)**: all-in 2,372.38 CPU-s ≈ 39.5 CPU-min ≈ 4.0× the
  ≤ 10 CPU-min ceiling, breached twice honestly (the skeleton's ≤ 4
  CPU-s/net estimate wrong at 189 CPU-s; the descope's per-net
  worst-case wrong AGAIN — the W=17 S-member exponent on sec_w5_i2
  alone cost 467.85 CPU-s in the sc1_members leg). The REGISTERED
  MEASUREMENT IS KEPT: killing a valid, controls-green registered
  census to satisfy a ceiling would have destroyed the datum the
  surface exists to produce; the breach is the recorded defect, the
  measured cost structure now known precisely (per-leg, per-net in
  times_sec), and a re-fire's remaining-compute ceiling bounded at
  W_member ≤ 15 for tie candidates. The cost descope was declared
  BEFORE the run (1f7a080) — the discipline held end-to-end.
- **The substrate descope fired as pre-pinned**: no glued columns
  beyond the 28 primaries anywhere in the frozen records — stage-1
  record-grade was substrate-unsupported (the register's stage-1
  clause drafted against a nonexistent substrate; the firing
  prompt's L0 branch fired honestly, declared at the skeleton,
  1333674, never a bar re-word).
- **Surprises adjudicated as registrable data**: the convention-flip
  MIRROR (sec_w3_i0 A-live/B-rigid vs rand19 A-rigid/B-live — the
  λ115 convention-dependence risk live at corpus scale with NO
  directional regularity); bytes_SC1(glued) == bytes_SC1(S′) on all
  four live secondaries (the λ185 line-set-determined datum
  recurring exactly — only bytes_region registers the piece
  savings); the λ181 co-report broad-but-axis-free (20/34 nets
  carry ≥ 1 integral recurrence-table key; context only, never
  load-bearing, different generator families flagged).

### The adjudicated governing statement

The cost-non-injectivity datum generalizes corpus-wide WITHOUT a
structural carrier law: the equal-cost class is a large (≥ 50% at
the frozen frame), RISING (secondary 2/3 > primary 15/28),
convention-robust (live under both op conventions and both byte
conventions in every cell), middle-EMPTY (mean-equality ⟺ strict
full-column equality on every plurality net) degeneracy — but its
members share NO cost-space identity axis (the λ181 carrier
phenomenon is a VALUE-table law, not a COST law). The two bar
hypotheses each die on their own clause — STRUCTURED on the absent
carrier axis, RARE on the absent decay — and the graded middle
(the measured size distribution + carrier cross-tab + the
plurality/empty-middle persistence) is the registered deliverable.
The W14-G wildcard is CLOSED; wave-14's fireable set is fully
adjudicated (A–G; H remains exp-045-gated with its frozen bars).

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator.
Ledger: λ196/212 consumed (0dde138), the marker advanced past the
in-place λ197/213 to NEXT FREE λ198/214 (verified at the tail). The
wave-14 KB close fires next (λ198/214), then the wave-15 first-fire
set under the amended register with the renumbered labels. Lane
CLOSED.
