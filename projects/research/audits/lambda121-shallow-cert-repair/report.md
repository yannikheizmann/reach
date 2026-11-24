# λ121 (unit 137) — WAVE-5 SEED W5-1: the shallow-certification repair for the census machinery (H026 follow-on #1 — the 1,067 clean-incomplete class)

**Lane**: λ121 (worker lane, PROVISIONAL under §28 — the orchestrator
adjudicates with first-hand re-verification). Fired by the orchestrator
2026-11-21 evening per `audits/lambda121-shallow-cert-repair-PROMPT.md`.
Task: the registered H026 follow-on #1 — characterize and REPAIR the
census-incompleteness mechanism on the clean stratum (1,067 incomplete
nets of the frozen λ105 universe census), turning the λ114
certification-depth observation into a constructive instrument
candidate.

**Status (this file)**: PREREGISTERED — skeleton + incompleteness-
mechanism conjecture + repair design + BOTH-WAY bars frozen at the
commit creating this file (WRITE-FIRST MANDATE: no measurement
computation on the frozen records preceded this commit; every number
cited below is a quoted anchor from already-adjudicated records,
cited as such). Results landed as dated layers below. **VERDICT
(2026-11-21 results layer, mechanical reading of the frozen bars):
ALL FOUR BARS FIRE — BAR-RESCUE / BAR-NEUTRAL / BAR-COST /
BAR-MECHANISM, each read exactly as frozen in §4. See the dated log.**

## 0. Prompt-garble check (λ100/λ101 lesson; recorded before any work)

No material garbles found. Precision notes, recorded before any work:

1. The prompt's "the 1,067 clean-incomplete nets" quote-checks the
   adjudicated λ105 record exactly: clean built = 8,821 (unflagged ∧
   status ok) = 7,754 census-complete + **1,067 clean
   census-INCOMPLETE**; build-fail 140 (all flagged, the λ92 skip
   class); built 9,860/10,000.
2. The prompt's H026 P2 datum (census-incompleteness 5.8×/5.2× the
   universe rate on P2A/P2B — 84.5%/76.2% vs 14.7%; "substantially a
   certification-depth effect — degenerate nets have few cells")
   quote-checks H026 and the λ114 report (P2A 87/103, P2B 128/168 vs
   the built-universe rate 1,446/9,860 = 0.1467).
3. The prompt's per-net field names (`n_undetermined_walls`,
   `census_box_exceeds_certified`, the oracle depth) all exist in the
   frozen records and the frozen census machinery
   (`audits/lambda105-census-base-rate/base_rate_census.py`,
   `ground_census` / `mode_summary` — read in full, positioning).
4. Scope precision (declared): "clean" is the λ105 clean stratum =
   unflagged ∧ built (8,821 nets), which spans the λ114
   machinery-safety classes CLEAN (8,491) and DUP (330). The
   per-machinery-safety-class breakdown (BAR-MECHANISM) recomputes
   M(N) independently (copied-verbatim `detectors_l92`); the λ114
   atlas anchors to reproduce first-hand are CLEAN-incomplete 1,036 /
   DUP-incomplete 31 (sum 1,067). The FLAGGED strata (KINK/GLUE/P2A/
   P2B — whose incompleteness involves the λ92 missing-wall/misroute
   defect faces) are OUT OF SCOPE for the repair by the prompt's remit
   (the 1,067 clean-incomplete class only); honest scoping, recorded.
5. The prompt's BAR-RESCUE rationale example ("e.g. ≥ 50%") is an
   example, not a directive; this lane freezes 90% with its own
   recorded rationale (§4, BAR-RESCUE) — declared before any result.
6. The frozen `census-records.jsonl` (10,000 records, ~12.6 MB) is
   READ ONLY: its sha256 is recorded at first use and re-checked after
   every run of this lane (BAR-NEUTRAL N1); all work happens on
   in-memory copies and lane-local artifacts.

## 1. The object and the frozen inputs

- **Universe** (λ92/exp-039, carried by the frozen records): pinned
  LCG stream seed 20261120, values F(next(g) % 5 − 2), draw order
  W1(4), b1(2), W2(4), b2(2), outw(2); 10,000 [2,2,2,1] nets; 1-based
  ids, net n ↔ params[n−1].
- **Frozen input (READ-ONLY)**:
  `audits/lambda105-census-base-rate/census-records.jsonl` — the
  adjudicated 10,000-record census (per net: id, par_key, exact-
  Fraction params, status ∈ {ok, build_fail}, λ92 detector stratum
  flags, and for status ok the census block: n_walls, n_onbox,
  n_functional, n_dead_on_box, n_off_box, n_anomalous_subseg,
  n_undetermined_walls, undetermined_walls, origin_violations,
  piece_merge_walls, piece_merge_net, flats_func (xy, k, walls,
  origins, cross_axis, axes, k_allwalls), n_flats_func, n_flats_all,
  flat_rich, certified_M, census_box_exceeds_certified, oracle_check
  {n_checked, n_match}, walls (line, on_box, n_subseg,
  n_zero_jump_subseg, n_anomalous_subseg, functional, origins),
  build_seconds, census_seconds).
- **Census machinery** (λ105, frozen): `base_rate_census.py` — the
  census box M_BOX = F(4); the per-net completeness predicate
  `complete()` = (n_anomalous_subseg == 0) ∧ (n_undetermined_walls ==
  0) ∧ (no origin_violations) ∧ (oracle n_checked ≥ 8) ∧ (n_match ==
  n_checked) ∧ (NOT census_box_exceeds_certified).
- **Build machinery** (exp-018 `reps.py` → exp-017 `tropics.py`, both
  read in full, positioning): `reps.build(net)` computes the region
  (walls/pieces/pattern table/terms) on the net's certified box
  [−M, M]², where `tropics.certified_box(net)` returns
  **M = 2 + M0 + M2** with M0 = max |coordinate| over pairwise
  intersections of the collected lines (level-1 kink lines + live
  masked-form zero lines + monomial-difference lines) and M2 = max
  axis intercept |c/a_i| over those lines. The census records store
  this per-net M (`certified_M`) and flag
  `census_box_exceeds_certified = (M < 4)`.
- **Machinery loading plan (sanctioned idiom)**: `reps` loaded
  read-only via the λ105/exp-041 idiom (`sys.dont_write_bytecode =
  True`; `_load("fc1", experiments/exp-028-hinge-expansions/run_fc1.py)`
  → `fc1.reps`); run_fc1.py's main guard (λ105 verified l.595) is
  re-verified first-hand and recorded before any run. `probe_l92.py`
  and `l78-fg-p1-verify2.py` are NEVER imported (stateful module-level
  execution); `profile.py` is never imported either — the stream and
  detector code are COPIED VERBATIM into the lane script with fresh
  local generators (the λ105 precedent), and `build_params()` is
  called EXACTLY ONCE per process, its result indexed (the λ109
  single-call rule).

## 2. THE INCOMPLETENESS-MECHANISM CONJECTURE (frozen BEFORE this
## lane's measurement; falsifiable per net)

**Published anchor (λ105's adjudicated results layer, quoted, not
re-measured by this lane yet)**: "every one of the 1,067 fails for the
single reason `census_box_exceeds_certified` (the net's certified M
does not cover the [−4,4]² census box; 357 of them are 0-wall nets).
Among those 1,067 there are zero anomalous subsegments, zero
undetermined walls, zero origin violations, zero oracle mismatches — a
certification-depth limitation, not a data-integrity failure."

**This lane's conjecture (mechanism, per-net field predictions —
verified first-hand in the characterization step, seconds, from the
frozen records; any deviation is recorded as an honest FAIL of the
conjecture):**

- **(C1) Single-mechanism class.** The λ105 completeness predicate
  fails on every one of the 1,067 for the box conjunct ONLY: per net,
  `census_box_exceeds_certified = true`, `n_undetermined_walls = 0`,
  `undetermined_walls = []`, `n_anomalous_subseg = 0`,
  `origin_violations = []`, oracle `n_checked ≥ 8` (predicted = 10)
  and `n_match = n_checked`. The mechanism partition (BAR-MECHANISM)
  is predicted 100% `box_exceeds_only`.
- **(C2) The depth arithmetic.** For every one of the 1,067:
  `certified_M = 2 + M0 + M2 < 4`, i.e. **M0 + M2 < 2** — the net's
  entire collected-line arrangement is shallow: all pairwise
  intersections within |·| < 2 of the origin and/or all lines passing
  within |·| < 2 of it (0-wall nets: no genuine lines at all → M0 =
  M2 = 0, M = 2; λ105's published 357 0-wall subset is the extreme).
  This is the constructive form of the λ114 "certification-depth
  effect": degenerate profile structure (dead/saturated/f≡0/
  ridge-collapse directions, and the shallow-DUP minority) ⇒ few
  cells ⇒ shallow certified box ⇒ the census box exceeds it.
- **(C3) Class composition.** The 1,067 decompose by λ114
  machinery-safety class as CLEAN 1,036 / DUP 31 (the λ114 atlas
  anchors); the incomplete fraction is dominated by the degenerate
  T-directions (the λ114 flat-poor types: LL|E,E,E,E, LL|M,M,N,N,
  LC-types, LL|P,Q,Q,R …), NOT by the coincident direction — the same
  dead/saturated asymmetry λ114 measured for flat-richness.
- **(C4) Consequently, the incompleteness is a bookkeeping depth
  flag, not a routing failure — so a BOUNDED DEEPENING rescues it.**
  Because the certified structure lies inside [−(M0+M2), M0+M2]² ⊂
  (−2, 2)² ⊂ [−4, 4]², rebuilding the region machinery directly ON
  the census box [−4, 4]² is a pure extension of the M-box region:
  predicted per net, the deepened build (i) returns without the
  f_B==pieces assert, (ii) emits the IDENTICAL wall set (every
  arrangement cell already intersects the M box by the certified_box
  certificate argument — so no new walls; no lost walls since ±4 ⊇
  [−M,M]), (iii) reproduces every stored determined field
  byte-for-byte (on_box, functional flags, n_zero_jump_subseg,
  subsegment counts, flats incl. k/cross_axis/k_allwalls, oracle
  block — the oracle uses the frozen seed 90210+net_id and its skip
  conditions are unchanged), and (iv) yields a pattern table that
  covers EVERY pattern realized on the census box (a box point's cell
  trivially intersects the box), i.e. the census is certified complete
  there. **Predicted rescue fraction ≈ 100%; a material subpopulation
  of assert failures or field mismatches falsifies (C4) and will be
  counted honestly.**
- **(C5) The instrument payoff (descriptive rider, no bar).** After
  rescue the λ105 primary denominator extends from 7,754 (clean
  census-complete) to 8,821 (all clean built): the certified flat-rich
  rate becomes the λ105 robustness number 3,902/8,821 = 0.44235
  (stored flat_rich is already determined on the 1,067 — zero
  undetermined walls per (C1) — the rescue CERTIFIES it). The
  certification-depth censoring excluded flat-poor degenerate nets
  and thereby biased the primary rate UP (0.4819 → 0.4424); the
  BAR-SURPRISING reading strengthens (enrichment 2.07× → 2.26×).
  Reported as a rider either way.

**Alternative hypothesis (the bars must be able to select it):** a
material subpopulation of the 1,067 carries genuine routing failures
(oracle depth < 8, undetermined walls, anomalies) or deepening-blocked
structure (assert failures, wall-set changes) — then the mechanism
partition shows it, BAR-RESCUE falls below its threshold honestly,
and the repair is recorded as partial with per-net reasons.

## 3. THE REPAIR DESIGN (declared; frozen at this commit)

**Chosen: BOUNDED DEEPENING** — not the degenerate-case shortcut —
because the shortcut (waiving the box conjunct wherever the stored
record shows zero anomalies) would certify nothing new: it
reinterprets stored evidence instead of extending the machinery. The
deepening is constructive: the region machinery itself is re-derived
ON the census box, producing a table that provably covers every
pattern realized there, and the result is verified by an independent
second engine. The bound is exact and frozen: **the deepening target
is the census box [−4, 4]² and nothing beyond** (the same M_BOX the
census walks; no unbounded certification, no net-dependent growth).

**Per-net repair procedure (on a COPY of the frozen record):**

- **Phase A (reproduce, by construction byte-identical):** the frozen
  record's census block is carried VERBATIM into the repaired record
  (the frozen file itself is never touched — read-only). For the
  byte-match determinism floor (§5 V4) phase A is additionally
  re-computed from scratch by the lane's copied census machinery on
  preregistered slices of already-complete nets and byte-compared to
  the frozen records.
- **Phase B (rescue; fires ONLY on phase-A-incomplete nets, i.e. the
  1,067):**
  1. `deep_build(net, M_target = 4)`: the `reps.build` body re-derived
     VERBATIM (dated provenance header) with exactly one change —
     `big, M = certified_box(net)` is replaced by the explicit census
     box constraints (±4, the bound); the f_B==pieces cross-assert is
     KEPT (on the ±4 box). An assert failure = honest per-net FAIL.
  2. The frozen census walk (copied verbatim from λ105's
     `ground_census` core: subsegment cuts, 5-point sampling, oracle
     with seed 90210+net_id, flats, origins) re-run on the deepened
     region → the deepened census fields.
  3. **Zero-contradiction check:** every stored DETERMINED field is
     compared to the deepened re-derivation (walls as sorted canonical
     line tuples; on_box; functional; n_zero_jump_subseg; n_subseg;
     flats: xy/k/walls/origins/cross_axis/k_allwalls; oracle
     n_checked/n_match; n_* counts). ANY mismatch = contradiction →
     net NOT rescued, recorded with the differing fields. (A
     previously-undetermined wall (functional = null) filled by the
     deepened walk is a RESCUE, not a contradiction — engine 2 must
     confirm it.)
  4. **Engine 2 (independent second engine — the λ109 standard):**
     direct exact evaluation of the network itself (forward pass,
     `rp.forward`), sharing NO routing/table logic, re-derives on its
     own code path: per-subsegment functional status by exact second
     differences (for sample point p on wall d with normal n:
     f(p+εn) + f(p−εn) − 2f(p) ≠ 0 ⟺ gradient jump ≠ 0 — equivalent
     to the table's sides_jump by the term-difference-is-λ·(line)
     identity, ε chosen per point as an exact Fraction safe against
     all other walls and the box); its own concurrence enumeration
     (triple-intersection based, not the pairwise `flats_of` code)
     for flats among its own functional on-box walls; its own origin
     classification from the params (L1/L2 line sets); its own on-box
     test; hence its own flat_rich, piece_merge_net, n_* counts.
  5. **Joint value check:** every walk sample point, oracle point and
     a declared exact grid over [−4,4]² (step 1/2 → 17×17 = 289
     points): engine-1 routed value (deepened table) == engine-2
     direct value, 100% agreement required.
  6. **Repaired completeness predicate P′(net):** deepened build
     returned ∧ zero contradictions ∧ deepened walk 0 anomalies ∧ 0
     undetermined walls ∧ stored/deepened origin_violations empty ∧
     oracle (frozen seed) n_checked ≥ 8 ∧ n_match = n_checked ∧
     engine-2 full agreement ∧ joint value check 100% ⇒
     **`census_complete: true`** in the rescue block.

**Repaired-record schema** (`repaired-records.jsonl`, one per
rescue-attempted net): {net, par_key, reasons_original (the frozen
mechanism class), census_block_original (VERBATIM copy), rescue:
{mechanism_class, region_box_M: "4", deepened: {…all re-derived
fields + walls_match + oracle…}, engine2: {…per-check agreement
counts…}, joint_grid: {n_points, n_agree}, contradictions: 0,
census_complete: bool, rescued_fields: […]}}. The repaired record
NEVER rewrites a frozen field; `census_complete` is a NEW field
certified by P′. `certified_M` in the copied census block keeps the
net's formula value (a property of the net); the rescue block records
region_box_M = 4 separately — honest semantics, no retro-editing.

## 4. PREREGISTERED BOTH-WAY BARS (FROZEN at this commit)

- **BAR-RESCUE fires iff ALL of:**
  (R1) ≥ **90%** of the 1,067 (≥ 961 nets) end the repair with
  `census_complete: true` under P′ (§3.6);
  (R2) two-engine rule: EVERY rescued net's re-derived fields agree
  between engine 1 (deepened table machinery) and engine 2 (direct
  exact evaluation) — per-wall functional flags, per-wall
  n_zero_jump_subseg, flats (coordinates, k, membership, cross_axis,
  k_allwalls), flat_rich, piece_merge_net, n_onbox, n_dead_on_box,
  n_flats_func, n_flats_all — **0 disagreements summed over all
  rescued nets**;
  (R3) zero contradictions: 0 mismatches between the deepened
  re-derivation and every stored determined field across all 1,067
  (not just the rescued); the copied census blocks are byte-verbatim.
  **Rationale at freeze:** conjecture (C4) predicts ≈ 100%; a result
  below 90% means a ≥ 10% subpopulation carries a different mechanism
  (assert failures, wall-set changes, routing failures) — i.e. the
  conjecture is materially wrong and the bar must fail. Both ways
  falsifiable; no bar-shopping.
- **BAR-NEUTRAL fires iff ALL of:**
  (N1) the frozen `census-records.jsonl` is byte-unchanged (sha256
  recorded before the first run == re-checked after the last run;
  `git status` clean on every path outside this lane directory);
  (N2) byte-match determinism floor: the full pipeline re-run (phase A
  re-computed from scratch by the lane's copied census machinery;
  phase B verified NOT to fire) on the frozen λ105 500-id sample ∩
  complete slice (**394 nets**, the frozen consistency sample) —
  reproduces every stored record byte-for-byte under canonical-JSON
  comparison, with exactly ONE declared exclusion class: the two
  wall-clock float fields {census.build_seconds,
  census.census_seconds} (impossible to byte-match by construction;
  this scoping is frozen HERE). 0/394 mismatches elsewhere;
  (N3) deepening shadow: on complete nets with certified_M == "4"
  (the exact-equality class, where the deepened box IS the original
  build box; capped at the FIRST 500 IN ID ORDER — preregistered
  bound), the ±4 deepened re-derivation reproduces every stored
  census field (walls, on_box, functional, n_zero_jump_subseg,
  n_subseg, flats incl. k/cross_axis/k_allwalls, oracle block, n_*
  counts) — 0/500 diffs. (Complete nets with M > 4 are outside the
  deepening's scope BY DEFINITION — the census box lies strictly
  inside their certified box; declared.)
  **Falsified by ANY diff.**
- **BAR-COST fires iff ALL of:**
  (C-1) the repair's total CPU time (phase B: deepened build +
  deepened census + engine 2, summed over the 1,067) ≤ **3.0 × B**,
  where B = the frozen records' own summed (build_seconds +
  census_seconds) over the same 1,067 nets — the original census
  path's measured cost on exactly this population (measured in the
  characterization step, before the repair run);
  (C-2) the repair run's total wall-clock ≤ **900 s** (single
  process, nice 19, ps-audit first).
  Both measured honestly and reported either way. Rationale: the
  repair re-derives the build AND carries a full second-engine
  verification; ≤ 3× the original per-net path (including
  verification) is proportionate; anything grossly larger is a failed
  repair instrument.
- **BAR-MECHANISM fires iff:**
  the decomposition attributes **1,067/1,067** (no unattributed net)
  to mechanism classes from the frozen records' own fields — the
  partition {box_exceeds_only, +oracle_depth (n_checked < 8),
  +undetermined_walls, +anomalous_subsegs, +origin_violations,
  +oracle_mismatch, multi-reason} — reported with the per-machinery-
  safety-class breakdown (M(N) recomputed independently via the
  copied detectors_l92; cross-checked against λ114's
  `atlas-join.json`, read-only), the certified_M value histogram,
  the M = 2 + M0 + M2 depth decomposition (M0/M2 recomputed per net
  by the copied certified_box arithmetic), and wall-count/type
  context. The bar is on COVERAGE (complete attribution), not on
  which class dominates; the dominance picture is reported either
  way.

## 5. Verification protocol (pre-commit; frozen)

- **V1 (record + stream integrity):** 10,000/10,000 records; ids
  exactly {1..10,000}; every record's par_key == recomputed from its
  own params; the copied verbatim stream (fresh local LCG) called
  EXACTLY ONCE equals every record's params net-by-net (10,000/
  10,000) and the recomputed par_keys byte-match the frozen
  `experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json`.
- **V2 (two-engine, every rescued field):** as BAR-RESCUE R2 +
  the joint value check (§3.5) on every rescued net.
- **V3 (red/green sensitivity — RUN-INVALID if it fails):** seeded
  corruptions must be REJECTED by the two-engine agreement machinery:
  (i) a perturbed wall (one wall line's constant coefficient c →
  c+1) on the first 5 rescued nets in id order — the engine-1/
  engine-2 agreement check must flag every one; (ii) a flipped
  functional flag on the same 5 — must flag every one; (iii) green
  control: the uncorrupted records pass. If any corruption is
  accepted, the validator is insensitive and the run is RUN-INVALID.
- **V4 (byte-match determinism floor):** as BAR-NEUTRAL N2/N3;
  additionally the repair itself is deterministic: the repair re-run
  twice on the first 50 rescued nets in id order produces
  byte-identical rescue blocks (0 diffs).
- **V5 (frozen anchors reproduced first-hand):** the characterization
  reproduces from the frozen records, with independent counting code:
  140 build-fails (all flagged); clean 8,821; complete 7,754;
  incomplete 1,067; flat-rich 3,737/7,754; flat k-histogram {3:
  5,625, 4: 35}; the 29 PM-counterexample ids; the per-class
  incomplete split CLEAN 1,036 / DUP 31 (vs λ114 atlas-join.json);
  the flat-rich-among-all-clean-built 3,902/8,821 (the (C5) rider
  baseline).
- **V6 (independent recount):** every headline number in the results
  layer is reproduced by a second, independently structured code path
  (`verify.py`: fresh parse of the frozen + repaired records,
  independent re-derivation of classifications/counters, nothing
  imported from the lane's main script). Same-author caveat recorded:
  "independent" = second implementation + second parse, not a second
  author; the orchestrator's adjudication is the external check.
- **V7 (compute discipline):** ps audit recorded BEFORE the repair
  run (exp-042 holds the heavy-serial slot; the λ117 census is a
  worker job — neither is touched); single process, `nice -n 19`,
  `python3 -u`; wall-clock recorded per mode; the frozen records and
  every path outside `audits/lambda121-shallow-cert-repair/` are
  read-only; probe_l92.py / l78-fg-p1-verify2.py never imported;
  targeted git add only.

## 6. Compute plan (frozen decision tree; no silent truncation)

- Characterization: seconds (pure JSON parse + exact Fraction
  arithmetic over 10,000 records; certified_box recomputation over
  the 1,067 only).
- Byte-match floor (N2, 394 nets re-census) + M=4 shadow (N3, ≤ 500
  nets): each a single process, minutes-scale.
- Repair run: **pilot first** = the first 20 of the 1,067 in id
  order; projection = pilot mean × 1,067. If projection ≤ 900 s → run
  ALL 1,067. If projection > 900 s → run the FIRST 500 OF THE 1,067
  IN ID ORDER (frozen bound) and report the bound explicitly — never
  a silent truncation; BAR-RESCUE then reads the bounded population
  with the bound declared in the verdict.
- Red/green + determinism re-run: seconds-scale.

## 7. Deliverables (planned)

- `shallowcert.py` — the lane script (verbatim-copied machinery with
  dated provenance headers; modes: characterize / pilot / repair /
  neutral / shadow / redgreen / determinism).
- `characterize.json` + `characterize-output.txt` — the mechanism
  decomposition (BAR-MECHANISM).
- `repaired-records.jsonl` — the 1,067 repaired records (schema §3).
- `repair-output.txt`, `neutral-output.txt`, `shadow-output.txt`,
  `redgreen-output.txt`, `determinism-output.txt` — verbatim
  transcripts.
- `verify.py` + `verify-output.txt` — the independent recount (V6).
- This report's dated results layer + the mechanical verdict per the
  frozen bars.

## Dated log

- 2026-11-21 (evening): skeleton created and committed (WRITE-FIRST
  mandate honored: no measurement preceded this commit; a prior
  session of this lane exited silently BEFORE this skeleton —
  recorded per the continuation prompt — and is superseeded by this
  restart from scratch). VERDICT: PENDING.

## Dated results layer (2026-11-21, late evening — the full lane run)

All numbers below are this lane's first-hand measurements unless
quoted as anchors. Machinery provenance as declared in the skeleton
and in `shallowcert.py`'s dated header; the frozen records were
READ-ONLY throughout (sha256
`8b45c6258a9015c0938b949309a880c8a5b59de7db6f7fd7fd4fdcca69626fdd`
recorded before the first run, re-checked after every mode —
unchanged every time; `git status` clean outside this directory).

### D1. Characterization (2.0 s; from the frozen records only)

**V1 integrity — 10,000/10,000 on every check**: stream params ==
record params; par_key(stream) == stored par_key; par_key(record
params) == stored par_key; stored par_key == frozen
keys-fg-p1b.json. The pinned stream builder was called EXACTLY ONCE
per process (module-level `get_stream()` guard enforces the λ109
single-call rule).

**V5 anchors — all reproduced exactly, with independent counting
code**: build_fail 140 / built 9,860 / clean 8,821 / complete 7,754 /
**incomplete 1,067**; flat-rich complete 3,737/7,754; flat k-hist
{3: 5,625, 4: 35}; the 29 PM-counterexample ids byte-equal to frozen
λ105 summary.json; flat-rich among all clean built 3,902/8,821;
frozen-500∩complete slice 394. Independent detector recount vs
stored stratum.flagged: 9,860/9,860 agree.

**Conjecture C1 — CONFIRMED exactly.** Mechanism partition over the
1,067: **{box_exceeds: 1,067}** — 100% single-mechanism. Per-field
incidence: undetermined-walls nets 0; anomalous-subseg nets 0;
origin-violation nets 0; oracle-depth<8 nets 0; oracle-mismatch nets
0. Oracle n_checked == 10 on ALL 1,067 (histogram {10: 1067}).

**Conjecture C2 — CONFIRMED.** The copied certified_box arithmetic
recomputes M = 2 + M0 + M2 matching the stored certified_M on
1,067/1,067, and **M0 + M2 < 2 on all 1,067** (0 violations).
certified_M histogram (exact values, all < 4): {3: 351, 7/2: 265,
11/3: 95, 15/4: 75, 5/2: 59, 2: 51, 13/4: 35, 10/3: 30, 18/5: 20,
11/4: 24, 17/6: 11, 29/8: 9, 31/8: 9, 23/6: 6, 9/4: 4, 39/10: 2,
8/3: 2, 27/8: 2, 19/6: 2, and 1 each of 37/10, 47/12, 41/12, 19/8,
25/8, 19/5, 23/8}. Honest note: 0-wall nets = 357 (anchor 357 ✓) but
certified_M == "2" on only 51 — dead level-1/level-2 lines with
nonzero intercepts contribute M0/M2 without realizing any wall;
recorded as measured (the skeleton's parenthetical "0-wall ⇒ M = 2"
was an illustration, not a frozen prediction; the bar is on the
decomposition coverage, which is complete).

**Conjecture C3 — CONFIRMED.** Per-M-class independent recount:
**CLEAN 1,036 / DUP 31** (exact λ114 anchors; 0 flagged); atlas-join
cross-check 1,067/1,067 agree. Top T-types among the 1,067 (atlas
labels, context): LL|M,M,M,N 215, LL|M,M,N,N 183, LL|P,P,Q,R 106,
LL|E,E,E,E 96, LC|M,M,N,N 76, LC|P,P,R,R 58 … — dominated by the
degenerate dead/saturated directions, exactly the λ114 flat-poor
asymmetry.

**BAR-COST baseline**: B = 94.197 s (summed stored build+census
seconds over the 1,067). BAR-MECHANISM coverage: 1,067/1,067
attributed — **the bar's coverage condition is met by the
characterization alone**; the repair then tested C4.

### D2. Implementation + the engine-2 red-flag incident (recorded
### honestly)

`shallowcert.py` committed BEFORE any run (8685910): verbatim-copied
frozen machinery with dated provenance headers (λ105 census core
parameterized by a passed-in rep + a declared sample-point collection
hook; `deep_build` = reps.build body with the box replaced by ±4,
f_B==pieces assert KEPT; `certified_box_parts` exposing M0/M2),
engine 2 (direct exact evaluation: own clip/cuts/ε-second-difference
jump probing, own triple-based concurrence, own origins), all modes.

**Pilot (first 20): 19/20 rescued — and the 20th convicted engine 2,
not the machinery.** Net 56 showed 6 engine-2 disagreements with
zero engine-1 contradictions and a perfect joint check. Pointwise
diagnosis: engine 2's own Cramer solver `e2_intersect` had BOTH
numerators sign-flipped — it returned the point NEGATION of the true
intersection — placing subsegment cuts at the mirrored point
((−1/2, 1/2) instead of (1/2, −1/2) for net 56's triple concurrence)
and pulling one sample point into the true kinking region.
Tiny-ε direct probing (ε = 1/64) sided with the frozen table on
every point. This is precisely the failure mode the two-engine
regime exists to catch, and it did. Code audit during the diagnosis
additionally found: (a) a latent `e2_seg` bug — the constant
coordinate was not range-checked when alpha == 0, so an off-box
horizontal/vertical line would wrongly count as on-box (frozen
clip_interval returns empty there); (b) the ε-probe constrained only
against the in-box wall list — reworked to constrain against the
GLOBAL arrangement lines (L1 ∪ L2 state-masked form lines, which
contain f's global kink set), making the second difference exact
everywhere. All three fixed, each documented in the code header;
committed (c78c77e). **Pilot re-run: 20/20, 0 disagreements, 0
contradictions, joint 20× perfect. Projection 37 s ≤ 900 s → FULL
RUN per the frozen decision tree (no bound needed, no truncation).**

### D3. The full repair run (1,067/1,067; wall 54.0 s, CPU 54.0 s)

ps-audit first (exp-042 PID 78473 holds the heavy-serial slot —
present, untouched); single process, nice 19. **Rescued 1,067/1,067
= 100% with `census_complete: true`** under P′; **contradictions
total 0** (the deepened ±4 re-derivation reproduced EVERY stored
determined field on every net — C4's byte-for-byte prediction,
including wall sets, on_box, functional flags, n_zero_jump_subseg,
subsegment counts, flats with k/cross_axis/k_allwalls, origins, all
n_* counts, and the oracle block: n_checked/n_match identical on
all — the predicted zero oracle-depth rescues confirmed, since the
deep table is a superset and every stored oracle was already 10/10);
**engine-2 disagreements total 0** across all 1,067 re-derived field
sets; **joint value check 332,658/332,658 points agree** (17×17
exact grid + every walk sample point + every oracle point per net),
0 bad. 0 deep_build assert failures. Slowest net 2.98 s; mean
0.05 s.

**BAR-COST: CPU 54.0 s = 0.573 × B ≤ 3.0 × B (282.6 s) — fires;
wall 54.0 s ≤ 900 s — fires.**

### D4. BAR-NEUTRAL + sensitivity + determinism

- **N1**: frozen census-records.jsonl sha256 unchanged before/after
  every mode (verified 5×); git clean outside the lane directory.
- **N2 byte-match floor**: the original-path census re-computed from
  scratch on the 394-net frozen-500∩complete slice — **394/394
  byte-equal** to the frozen records under canonical-JSON comparison
  modulo exactly the two declared wall-clock fields; phase-B
  would-fire count 0.
- **N3 deepening shadow**: 932 complete certified_M=="4" nets
  eligible; first 500 in id order re-derived on the ±4 box —
  **500/500 with 0 diffs** (walls, on_box, functional, subsegment
  fields, flats, oracle block, all counts).
- **V3 red/green (RUN-INVALID guard)**: witnesses 12, 13, 19, 27,
  37 — every seeded corruption REJECTED (perturbed wall c→c+1:
  6/6/6/6/1 disagreements; flipped functional flag: 1 each), green
  controls 5/5 with 0 disagreements. The validator is sensitive.
- **V4 determinism**: repair re-run on the first 50 rescued nets —
  **50/50 byte-identical rescue blocks**.

### D5. Independent verification (verify.py — V6; zero code shared
### with shallowcert.py)

**35/35 checks PASS** (verify-output.txt), including its own recount
of every anchor above, the mechanism partition, the per-class split,
the 394/932 populations, all 1,067 repaired records (id set,
census_block_original verbatim 1,067/1,067, the deepened block
itself satisfying the λ105 completeness predicate 1,067/1,067,
reasons_original == box_exceeds 1,067/1,067), both BAR-COST
inequalities, and the sha. Same-author caveat as frozen in V6.

### D6. (C5) rider — the instrument payoff, now certified

After rescue the λ105 primary denominator extends from 7,754 to all
8,821 clean built: the flat-rich rate is **3,902/8,821 = 0.44235**
(165 of the 1,067 rescued nets are flat-rich — their stored
flat_rich, determined already per C1, is now certified by the
deepened machinery + engine 2). The certification-depth censoring
had biased the primary rate UP (0.4819 → 0.4424), strengthening the
λ105 BAR-SURPRISING reading (flat-rich enrichment 2.07× → 2.26×).

### D7. VERDICT (mechanical, per the frozen bars — §4, unreworded)

- **BAR-RESCUE: FIRES.** R1: 1,067/1,067 = 100% ≥ 90% with
  census_complete true under P′. R2: 0 engine-2 disagreements summed
  over all rescued nets. R3: 0 contradictions; census blocks
  carried verbatim (1,067/1,067 byte-checked in verify.py).
- **BAR-NEUTRAL: FIRES.** N1 sha unchanged; N2 394/394 byte-match
  modulo exactly the two declared timing fields, phase-B would-fire
  0; N3 500/500 shadow diffs 0.
- **BAR-COST: FIRES.** CPU 0.573 × B ≤ 3.0 × B; wall 54.0 s ≤ 900 s.
- **BAR-MECHANISM: FIRES.** 1,067/1,067 attributed — partition
  {box_exceeds: 1,067}, zero incidence of every other mechanism
  field; per-class breakdown CLEAN 1,036 / DUP 31 (atlas-confirmed);
  certified_M histogram + M0/M2 decomposition complete (M = 2+M0+M2
  recomputed == stored on all, M0+M2 < 2 on all); 357 0-wall; oracle
  10/10 on all.

**All four bars fire. The λ105 clean-incompleteness is 100% a
certification-depth bookkeeping limitation — no clean net carries a
routing failure — and the bounded deepening to the census box
rescues it completely, verified by an independent second engine
that caught and convicted its own first-draft intersection-solver
bug before any result was accepted.** The 1,067-net class is a
constructive instrument candidate: a census-complete extension of
the λ105 primary denominator to all 8,821 clean built nets, with
the flat-rich rate 3,902/8,821 = 0.44235.

Honest scope notes (unchanged from the skeleton): the FLAGGED
strata (KINK/GLUE/P2A/P2B) are out of the repair's remit; results
are PROVISIONAL under §28 — the orchestrator adjudicates. Schema
note: the as-built rescue block uses the planned §3 fields under
the names delivered in `repaired-records.jsonl` (rescue.deepened /
rescue.engine2 / rescue.joint / rescue.contradictions /
rescue.census_complete / rescue.rescued_fields / plus
rescue.oracle_rescue_depth), a faithful realization of the planned
schema; timings live in `repair-timings.json`, never in the rescue
blocks (exact values only there).

Artifacts: shallowcert.py, verify.py, characterize.json,
characterize-output.txt, pilot-output.txt, repaired-records.jsonl,
repair-output.txt, repair-timings.json, neutral-output.txt,
shadow-output.txt, redgreen.json, redgreen-output.txt,
determinism-output.txt, verify-output.txt.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (night): ACCEPT — ALL FOUR BARS FIRE, first-hand re-verified (repair re-run byte-deterministic; verify.py 35/35 on the orchestrator's own run; the extended stratum rates computed first-hand); the C5 rider AMENDS the exp-042 landing comparators (a dated layer on H019 + a dated note on the λ94 staged prompt)

First-hand re-verification performed before acceptance:

1. **verify.py (V6, the independent engine) — 35/35 PASS on the
   orchestrator's own run**, including the anchor recounts
   (140/9,860/8,821/7,754/1,067; flat-rich 3,737+165=3,902;
   k-hist {3: 5,625, 4: 35}), the mechanism partition
   ({box_exceeds: 1,067}), and both BAR-COST inequalities.
2. **Full repair RE-RUN by the orchestrator (53.9 s, nice 19):**
   1,067/1,067 rescued; contradictions 0; engine-2 disagreements
   0; joint bad 0; frozen census-records.jsonl sha256 unchanged
   (byte-verified before and after). The regenerated
   repaired-records.jsonl is **byte-deterministic: 0 record diffs
   across all 1,067 nets** vs the committed artifact (restored
   after comparison).
3. **The C5 arithmetic + every λ105 anchor reproduced by the
   orchestrator's own recomputation from the frozen records with
   λ105's own cohort definitions** (ok ∧ ¬flagged = clean 8,821;
   the complete() predicate → 7,754/1,067; flat-rich complete
   3,737/7,754 = 0.48194 = the binding p̂; incomplete flat-rich
   165; extended 3,902/8,821 = 0.44235).
4. **The extended stratum rates computed first-hand (the exp-042
   landing comparators):** matched LL stratum 3,902/8,216 =
   **0.47493** (complete-only 0.50527 ✓); fully-live (LL ∧
   n_dead=0 ∧ n_const_rows=0) 2,805/4,943 = **0.56747**
   (complete-only 2,734/4,644 = 0.58872 ✓ — the binding 0.5887
   definition confirmed); universe 0.48194 → **0.44235**. All
   three comparators move DOWN (the certification-depth
   censoring had biased each UP) — every discriminative margin
   in the λ105/H019 story STRENGTHENS.
5. **The engine-2 incident adjudicated as exactly the §28
   process working worker-side:** the pilot caught the worker's
   own first-draft intersection-solver bug (point-negated Cramer
   solution, net 56) BEFORE any result was accepted, convicted
   it by tiny-ε direct probing, and the code audit during
   diagnosis found and fixed two further latent engine-2
   defects. The frozen machinery was never the suspect it
   should have been; the two-engine regime did its job.

**Adjudicated results:**

- **The λ105 clean-incompleteness is 100% a single-mechanism
  certification-extent artifact** (box_exceeds on all 1,067; zero
  undetermined walls/anomalies/origin violations; oracle 10/10
  everywhere) — the λ114 "certification-depth effect" is now a
  precise, fully-attributed bookkeeping limitation, NOT a
  routing failure. The H026 follow-on #1 lands POSITIVE.
- **The bounded-deepening repair (census box → ±4) rescues
  100% at 0.573× the original census cost**, with the
  neutrality floor intact (frozen sha unchanged; 394/394
  byte-match on the original path; 500/500 deepening shadow
  with 0 diffs; red/green 5/5; determinism 50/50 + the
  orchestrator's own full re-run).
- **The instrument payoff (C5): the λ105 primary denominator
  extends to all 8,821 clean built nets — the true flat-rich
  base rate is 0.44235** (the complete-only 0.48194 is the
  censored value; both now on the record with exact
  denominators). The cohort enrichment strengthens 2.07× →
  2.26×. The 0.4819 figure REMAINS VALID as "among
  census-complete nets" — every prior use is honest as scoped,
  and the λ121 rider EXTENDS rather than corrects.

**VERDICT: ACCEPT — W5-1 lands POSITIVE; H028 opens at
SEED-TESTED (POSITIVE). A fresh §29 debt flag is recorded on
H028: the repair itself is machinery (λ105 conventions, no
external novelty claim), but any future elevation of the
EXTENDED base rate 0.44235 as a headline datum must re-audit
against λ105's own §29 record (the nearest-works analysis
there covers the measurement; the extension changes
denominators, not the object).**
