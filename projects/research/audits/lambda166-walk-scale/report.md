# λ166 (unit 182) — C-4 WALK-SCALE (wave-10 register, λ159 adjudicated FIRE,
# higher-risk #1, pilot-gated): λ157's size-scaling open axis extended to the
# corpus high-wall stratum — does the walk's advantage keep growing, or saturate?

- **Status**: PREREGISTRATION SKELETON — committed FIRST per the write-first
  mandate, BEFORE any implementation or registered run. Bars/falsifiers
  transcribed VERBATIM from the register (never shopped, never re-worded).
  Nothing below is a finding.
- **Fired**: 2026-11-22, by the orchestrator per the wave-10 register
  (λ159, adjudicated disposition C-4 WALK-SCALE fires as λ166/unit 182,
  pilot-gated).
- **Lane**: λ166 / unit 182. Results PROVISIONAL (§28 two-hands) until the
  orchestrator's first-hand adjudication.
- **Mode**: minutes-scale compute lane (≤ 15 CPU-min hard ceiling, nice 19).
- **Coexisting lanes**: λ162 (C-5 BOX-LADDER, `audits/lambda162-box-ladder/`)
  in flight — NOT touched; exp-045 (H009,
  `experiments/exp-045-h009-skeleton-timing/`) heavy tail alive — NEVER
  touched, never relaunched. The untracked `verify-output.txt` at repo root
  is NOT this lane's and is never staged.

## 0. The register read FIRST-HAND (done before this skeleton)

The firing prompt's OBJECT, BARS, FALSIFIERS, MANDATORY READS, NEGATIVE BAR,
DISCIPLINE and LEDGER sections read in full and transcribed VERBATIM below
(§1, §2, §3, §7). The frozen substrates read first-hand this session, BEFORE
any writing: the λ157 report in full (incl. its orchestrator adjudication
layer) + `l157_derive_skip.py` (2,207 lines, the walk machinery, commit
864aa40) + `results-l157.json` frozen columns; `l135_sform.py`'s
`derive_structure_cf` phase decomposition + `results-l135.json` frozen
columns; the λ153 report (§1.6 C-RANK, §2 substrates, the crossover table,
the b318d97 reconciliation) + `l153_regimeuniverse.py` (`build_form_corpus`,
the corpus form-building route); the census records
(`lambda105-census-base-rate/census-records.jsonl`, 10,000 records; clean
filter = `status == "ok" and not stratum.flagged` → 8,821, verified by
direct count this session); the λ127 `census-records-cells.jsonl` c_geo
column (context only); STATE.md tail + the CRITIC-PROTOCOL ledger tail
(NEXT FREE: λ166 / unit 182 — confirmed first-hand, set by λ165's close
amendment).

## 1. THE OBJECT (register item 1, VERBATIM — binding)

λ157's graded middle split EXACTLY by wall count (19 nets with 3–6 walls at
0.52–0.71× derive′; 9 seven-wall nets at 0.42–0.44×) and the adjudication
named the walk's size-scaling as a registered open surface — but the
primaries cap at 7 walls. The corpus carries the axis onward: λ153's
crossover table shows supp 8–13 populated (168 nets) and W == nf on 95.87% of
the corpus with walls to 13. WALK-SCALE := the walk-vs-enumeration
replacement-share census on the corpus's high-wall stratum (all clean nets
with the on-box wall count ≥ 8; the count pinned first-hand at L0): per net,
the λ157 incremental walk (W1–W3) + pieces + verify against the
ENUM_GUARD-counted λ135-baseline enumeration (battery context, the λ157 F3
design), with the per-net replacement ratio r = walk_ops / d4_baseline_ops
measured and the stratum's band medians read against the 7-wall primaries'
measured band. Deliverables: the scaling table (r by wall band); the
continuation/saturation verdict; the product-identity + G1 kill-bars per net
(the λ157 F1 design, run net-locally: walked cells == enumerated cells, both
computed in-lane and cross-checked); the walk's polynomiality bound exercised
at scale. Claims: COMPUTE/mechanism — the graded middle's "advantage grows
with arrangement size" gains its measured extension: either the scaling law
CONTINUES through the corpus range (the composite rationale strengthens) or
it SATURATES at a measured wall count (the composition axis gains its
boundary). SCOPE: the declared high-wall stratum with pilot + declared
stratified subsample fallback; exact-integer ops under the λ115 convention;
C-RANK-class rank-deficient nets carried under the frozen λ153 §1.6
convention or descoped-with-report (declared at L0).

### 1.1 L0 pins (ALL first-hand this session, BEFORE this skeleton commit)

**P1 — THE STRATUM PIN (the load-bearing L0 correction).** The census
records' per-net on-box wall column (`census.n_onbox`, the registered W —
λ153's b318d97-reconciled convention, skeleton §1.3 item 3 of λ153, frozen
b22595b) over the 8,821 clean nets, counted first-hand this session:
**n_onbox 0:1,552 / 1:1,248 / 2:1,500 / 3:1,419 / 4:1,164 / 5:1,287 / 6:413
/ 7:205 / 8:33 — MAXIMUM 8.** The high-wall stratum (clean, n_onbox ≥ 8) is
**exactly 33 nets, ALL at W = 8** (net ids, pinned, sorted: 225, 292, 848,
1673, 1979, 2198, 2858, 3044, 3067, 3114, 3116, 3336, 3743, 3972, 4220,
4238, 4371, 4494, 5159, 5174, 5375, 5996, 6540, 7020, 7100, 7373, 7404,
7515, 7706, 7988, 8329, 8556, 8749). **No W ∈ {9..13} is populated under
the registered W**: the register's "walls to 13" premise attaches to the
SUPP column (the λ153 crossover table's supp 8–13 band, 168 nets — supp =
#{hinges ≠ 0} + #flats, a different quantity), NOT to the on-box wall count.
The probe's scaling axis therefore measures the stratum's single populated
band W = 8 against the 7-wall primaries' band; the register's "one per
populated W ∈ {8..13}" pilot structure collapses to the single populated
band (declared adaptation, recorded here — the stratum definition "on-box
wall count ≥ 8" is carried VERBATIM and executed first-hand). The 2^n
baseline cost model projects 2^8 = 256 combos per net (the register's
"at W = 13 … 8,192" premise corrects to the pinned reality; the pilot prices
the true cost).

**P2 — THE 7-WALL PRIMARIES' r BAND (re-derived at L0 from the frozen λ157
columns, never from prose).** r := walk_ops / d4_baseline_ops per net, exact
Fractions: `walk` = the frozen `results-l157.json` `derive_skip_phases.walk`
CF column (mul+add+cmp+div); `d4` = the frozen `results-l135.json`
`derive_ops.d4_cells` CF column (mul+add+cmp+div). The 9 seven-wall
primaries (n_walls == 7), pinned exactly:

| net | walk | d4 | r (exact) | r (dec, context) |
|---|---|---|---|---|
| rand06 | 3,406 | 142,118 | 1703/71059 | 0.023966 |
| rand02 | 3,410 | 142,118 | 1705/71059 | 0.023994 |
| rand09 | 3,511 | 144,398 | 3511/144398 | 0.024305 |
| rand17 | 3,558 | 144,318 | 593/24053 | 0.024655 |
| rand08 | 3,590 | 144,378 | 1795/72189 | 0.024866 |
| rand19 | 3,598 | 144,398 | 1799/72199 | 0.024917 |
| rand22 | 3,613 | 144,298 | 3613/144298 | 0.025034 |
| rand20 | 3,641 | 143,838 | 3641/143838 | 0.025313 |
| rand07 | 3,641 | 143,798 | 3641/143798 | 0.025319 |

**Band: min = 1703/71059, max = 3641/143798, MEDIAN = 1795/72189** (the
5th of the 9 sorted exact values; ≈ 0.024866). Context (frozen columns, all
28 primaries, reported never gating): the primaries' r is monotone
decreasing by wall count — W=3: 0.1423–0.1437; W=4: 0.1044–0.1142; W=5:
0.0661–0.0678; W=6: 0.0411–0.0425; W=7: the band above. This is the law
whose extension the probe measures.

**P3 — THE MACHINERY PINS (importlib-direct, sha-pinned, asserted at load;
NEVER reimplemented):**

- `audits/lambda157-derive-skip/l157_derive_skip.py` — sha256
  `41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38`
  (commit 864aa40 lineage). The λ157 walk machinery (W1–W3 `walk_cells`,
  `derive_pieces`, `verify_cells`, `derive_skip`, the copied λ135 baseline
  `reconstruct_gens`/`enumerate_cells`/`fit_terms`/`build_structure`/
  `derive_structure` with the F3 `ENUM_GUARD` sentinel in `cells_of`, the
  `CF` counter, `make_queries`, `eval_S`, `struct_divergences`,
  `ser1_bytes_SC1`, `parse_stream`, `build_stream`) — consumed VERBATIM,
  importlib-direct. `__main__`-guard verified in source (l.2206).
- `audits/lambda153-regime-universe/l153_regimeuniverse.py` — sha256
  `d223bcf2e1d152e76f54e1c3fcc34800fd49622497217932da60dfa318ca23bb`.
  The λ134/λ153 corpus form-building route (`build_form_corpus`: census
  params → on-box walls → flats → gens → V2b solve with the §1.6 C-RANK
  resolution → V2c mandatory sweep → serialized form). `__main__`-guard
  verified in source (l.849). Cost precedent: all 8,821 corpus forms in
  151.7 CPU-s (λ153's registered run).
- Transitively pinned by λ153's own PINS (asserted at its import):
  `kv_probe.py` 7f002402…a320, `sc1_machinery.py` e33a2140…7ead,
  `engine1.py` 77b4ada5…702a, `engine2.py` 36ccb836…cbaa, `cellcensus.py`
  18f7c247…3e91, `l150_regimekey.py` 4af18a4e…01d0, `run_fc1.py`
  a1e7fffb…52be (loaded transitively by l157 at its module level, the
  frozen λ112/λ126 idiom).
- `probe_pair87.py` NEVER imported (the λ136 incident); no import path in
  this lane reaches it (grep-verified; l153's own import-hygiene check
  additionally asserts this at run end). `l78-fg-p1-verify2.py` NEVER
  imported.

**P4 — THE RANK-DEFICIENCY / DESCOPE POLICY (frozen at L0, per the
register's "declared at L0").** The pre-skeleton bring-up smoke (λ153's own
honest-precedent class, recorded here BEFORE this skeleton; form-builds of
the 33 stratum nets via the pinned λ153 route, NO probe measurements taken):
**ALL 33 nets are STREAM-COMPATIBLE** — every in-box flat is a k=3
concurrence with exactly ONE generator (delta == n_flats on all 33; kge4
false on all 33; no two flat triples share ≥ 2 wall indices — impossible for
distinct k=3 concurrences, verified structurally), so the λ112/λ135 FING-SC1
stream convention carries the whole stratum and the **DESCOPE LIST IS
EMPTY**. **3 nets are C-RANK rank-deficient and are CARRIED under the frozen
λ153 §1.6 convention** (V2b consistent-but-deficient → the declared
free-parameter-at-zero resolution in the fixed preference order, V2c
MANDATORY on every net): net 292 (zeroed generator columns [11, 13]), net
2198 ([14]), net 7404 ([11, 12]) — each recorded per net in the results. If
any net nonetheless trips a machinery assert at run time, it is recorded per
net and descoped-with-report, never silently dropped, never patched.
Context columns (census, read-only): n_functional of the stratum nets
4–8; c_geo 9–27 (λ127 frozen column; context only).

**P5 — THE λ157 POLYNOMIALITY DATUM (the frozen anchor the probe
exercises at scale):** created ≤ 1 + n_walls·n_final held 28/28 on the
primaries (1,301 created / 459 killed / 702 crossings / 3,378 clip tests);
asserted per net here at W = 8.

**P6 — THE COMPARATOR CONVENTIONS (frozen):** r's denominator
`d4_baseline_ops` := the λ135-baseline enumeration phase measured IN-LANE per
net under the λ115 CF op convention (1 unit per exact rational mul/add-sub/
cmp; div tallied and included, exactly as λ135's frozen `derive_ops` columns
were measured) via l157's copied λ135 machinery run CF-wrapped with
per-phase CNT snapshots (the `derive_structure_cf` phase decomposition
reproduced over l157's byte-identical copies: d2_gens / d4_cells / d5_fits /
d6_structure) — battery context, ENUM_GUARD-counted (F3). r's numerator
`walk_ops` := l157's `derive_skip` walk phase (W1–W3) CF column, measured
per net. Exact integers everywhere; no floats in any decision path (floats
only in timing records, the census/λ134 convention).

## 2. THE BARS (register, VERBATIM — frozen at this commit; both-way read,
never shopped, never re-worded)

**BAR-SCALE-CONTINUES**: the median replacement ratio r over the W ≥ 8
stratum is strictly BELOW the 7-wall primaries' measured band (r's primaries
values re-derived at L0 from the frozen λ157 columns) AND PI + G1 clean on
every measured net — the size-scaling law EXTENDS through the corpus range;
the walk's advantage keeps growing (the graded middle's composition axis
gains its measured continuation).

**BAR-SCALE-SATURATES**: the stratum's median r is ≥ the 7-wall band's
median (the advantage stops growing — the saturation scale is MEASURED) —
OR PI fails on ≥ 1 net (recorded per net with the diverging cell identified;
the walk's product-identity guarantee has a scale boundary). Both
registrable.

**Falsifiers**: F1 PI divergence (KILL per net, recorded); F2 the pilot
projects over budget (the declared subsample fires, recorded — never
silent); F3 any 2^n-combo enumeration call inside the counted pipeline (the
ENUM_GUARD voids the probe — the λ157 sentinel design carried verbatim).

### 2.1 Bar-reading operationalization (pre-committed, exact Fractions only)

- **CONTINUES clause 1** ("strictly BELOW the 7-wall primaries' measured
  band"): median r over the measured stratum (exact median: odd n → the
  middle sorted value; even n → the exact mean of the two middle values,
  λ135's `median_frac` convention) is strictly below the band's MINIMUM
  (1703/71059, P2) — "strictly below the band" read as below the entire
  band. **Clause 2**: PI + G1 clean on EVERY measured net (the §4 gates, all
  of them, per net). **Clause 1 relaxed reading (reported, never gating):**
  median r below the band MEDIAN but inside the band.
- **SATURATES clause 1**: median r ≥ the band's MEDIAN (1795/72189, P2) —
  exact Fraction comparison. **Clause 2 (the OR)**: PI fails on ≥ 1 net
  (each failure recorded per net with the diverging cell identified).
- **THE PRE-COMMITTED GRADED MIDDLE (declared BEFORE any measurement; the
  λ153/λ157 precedent):** if the measured median r lands in the OPEN GAP
  [band min, band median) = [1703/71059, 1795/72189) — i.e. neither
  "strictly below the band" nor "≥ the band median" — NEITHER bar fires:
  the outcome is reported as the measured map (the scaling table + the
  monotonicity read), never elevated, never shopped. PI/G1 cleanliness is
  reported per net regardless of which clause is met.
- The stratum's "band medians" (object wording) at W = 8 = the single
  band's median (P1); the scaling table additionally reports the measured
  per-net r values, the W=8 band min/max/median, and the frozen primaries'
  bands by W (3–7) — the continuation/saturation verdict reads on the
  exact-Fraction comparisons above only.

## 3. Falsifiers (register, VERBATIM)

- **F1 PI divergence** (KILL per net, recorded) — the product-identity
  kill-bars per net, run NET-LOCALLY per the λ157 F1 design: walked cells ==
  enumerated cells, BOTH computed in-lane and cross-checked (§4 PI). Any
  divergence = KILL for that net, the diverging cell identified and
  recorded, never patched; the net's other columns stand, the product does
  not.
- **F2 the pilot projects over budget** (the declared subsample fires,
  recorded — never silent) — §5.
- **F3 any 2^n-combo enumeration call inside the counted pipeline** (the
  ENUM_GUARD voids the probe — the λ157 sentinel design carried VERBATIM):
  the counted pipeline is l157's `derive_skip` (D2′ + walk W1–W3 + pieces +
  verify + assembly, A-VERBATIM); `ENUM_GUARD["cells_of_calls"]` is
  snapshotted before and asserted unchanged after the counted pipeline per
  net (any firing = F3 = probe VOID, reported). The λ135-baseline
  enumeration (d2/d4/d5/d6) runs OUTSIDE the counted pipeline, in battery
  context, its `cells_of` calls counted and recorded per net (expected
  exactly 1 per net) — the declared baseline-only use, the λ157 F3 design
  verbatim.

## 4. THE PER-NET DESIGN (frozen; the λ157 machinery consumed VERBATIM,
importlib-direct — never reimplemented)

Per stratum net N (all 33 unless F2 fires):

1. **Form (λ153 route, sha-pinned, uncounted substrate — the cost
   precedent):** `l153.build_form_corpus(rec)` → the corpus K-C form
   (census box M = 4, on-box walls in stored census order, V2b + C-RANK
   resolution, V2c mandatory sweep). The form's walls/affine/hinges + the
   flat entries (the per-flat k=3 sub-triples, sorted, with the solved β —
   the λ112 stream convention, `l157.build_stream`'s entry construction) are
   serialized by `l157.ser1_bytes_SC1` and re-parsed by
   `l157.parse_stream` (D1) → `st`. In-lane anchors (no frozen λ112 record
   exists for corpus nets — the anchors are net-local, cross-checked
   in-lane): the parse roundtrips the form's walls/affine/hinges/entries
   exactly; `l157.reconstruct_gens(st)` re-derives the generators, and the
   composed generator pieces are asserted equal to the form's serialized
   generators on the λ157 GEN-battery sample points (per flat, both sides
   of all three walls; the λ157 `gen_battery` discipline).
2. **G0-class (uncounted):** the stream expansion `fstr` == `kv.f_eval`
   (the census record's params — the direct parameter-side evaluator, the
   λ153 A-153a convention) on the 9×9 exact V2c sweep; 0 mismatches.
3. **The counted pipeline:** `l157.derive_skip(st, wrap=False)` (plain
   product run, SITE counters) then `l157.derive_skip(st, wrap=True)` (CF
   cost run, F2 dual-counter asserts inside — SITE == CF on walk/pieces;
   verify == CF − fstr share, the λ157 convention). Plain/CF structure
   equality asserted. **ENUM_GUARD asserted untouched** (F3).
   **Polynomiality asserted:** `created ≤ 1 + n_walls·n_final` (P5
   exercised at W = 8).
4. **The λ135-baseline enumeration (battery context, ENUM_GUARD-counted):**
   l157's copied λ135 machinery run CF-wrapped with per-phase CNT snapshots
   (d2_gens / d4_cells / d5_fits / d6_structure; the `derive_structure_cf`
   decomposition over the byte-identical copies) → **d4_baseline_ops** (and
   d2/d5/d6 co-reported). The baseline's `cells_of` calls counted per net.
5. **PI per net (the F1 KILL-bar, net-local, both sides computed in-lane):**
   (a) walked final cell count == enumerated cell count (the baseline
   `enumerate_cells` output length); (b) per-cell walked cons/combo/term ==
   enumerated cons/combo/term (sorted per-cell comparison; the W3
   canonicalization asserted == `cons_for` per cell); (c) the assembled
   structures byte-equal: `struct_divergences(walk struct, enum struct)`
   empty (bs/slabs/trap/cells incl. per-cell cons/combo/term); (d) walked
   maintained polygon vertex sets == `cell_vertices(canonical cons)` per
   cell (the λ157 WALK battery); (e) per-query ops equality on the declared
   exact query set (§4.6): eval_S over the WALKED structure's per-query ops
   == eval_S over the ENUMERATED structure's per-query ops, PER QUERY, list
   equality (the R3 idiom, both sides computed in-lane).
6. **G1-class (the direct forward pass):** eval_S(walk struct)(q) ==
   `kv.f_eval(params, q)` on the declared query set, 0 mismatches, exact
   Fractions; **G1.3 red/green** (one term corrupted → the comparison
   detects it: red == n_query per net, green 0 — the validator must not be
   vacuous). The walked and enumerated structures are product-identical by
   PI, so one G1 pass serves both (asserted).
7. **r (the datum):** exact Fraction r = walk_ops / d4_baseline_ops; all
   phase totals (d2′/walk/pieces/verify/assembly vs d2/d4/d5/d6) recorded
   per net; assembly share co-reported (§7).
8. **Query set (declared, frozen):** `l157.make_queries(enum cells, M)` —
   the λ115 machinery (cell vertices ∪ the 33×33 quarter grid on the box ∪
   200 pinned-LCG points, the frozen λ115 query-set construction) over the
   ENUMERATED baseline cells; the same set for PI (e) and G1.

## 5. THE PLAN (frozen; the register's pilot structure adapted to the P1 pin)

- **PILOT (minutes):** the register's "6 nets (one per populated W ∈
  {8..13})" collapses to the single populated band (P1): **6 nets from the
  W=8 stratum**, drawn by seeded shuffle (seed 20261122, the λ153 idiom:
  shuffle within the band, net-id order in the output), full §4 battery per
  net; cost projection from the pilot's measured per-net costs → the F2
  decision. **F2 trigger: projected total (all 33 nets, incl. all cost
  already spent) > 13.5 CPU-min (90% of the ≤ 15 CPU-min ceiling) → F2
  fires, recorded never-silent; the fallback = the declared stratified
  subsample** (the register's "stratified ≤ 48-net subsample"; the stratum
  is a single 33-net band, so the operationalized fallback cohort = the
  20-net seeded-shuffle subsample of the band, reported as such). If F2
  does not fire: the full 33-net stratum is the registered cohort.
- **L1 (minutes):** the registered cohort, §4 per net, single process,
  nice 19.
- **L2 (seconds):** the scaling table (per-net r + phase decomposition +
  the W=8 band min/max/median against the frozen primaries' bands by W) +
  the monotonicity read + the bar read VERBATIM both ways (§2.1).

## 6. Cost budget (honest, pre-committed)

≤ 15 CPU-min hard ceiling, nice 19. Projection anchors (all frozen, read
first-hand): the λ157 registered run — 28 primaries, FULL battery incl. two
derive_skip passes + the λ135-machinery re-derivation + ~36k queries — 26.3
wallclock-s total, 1.9 s max/net at W ≤ 7; the λ153 corpus form-build —
8,821 forms in 151.7 CPU-s (~17 ms/net); the stratum's cells (c_geo context)
9–27/net, comparable to the primaries' 6–22. The stratum adds one wall (2^8
= 256 combos/net in the baseline d4) — per-net cost expected O(1–3 s) with
all batteries; 33 nets projected well under the ceiling. If any net's
measured cost would push the total over the F2 trigger, F2 fires (§5) —
recorded, never silently shrunk.

## 7. THE NEGATIVE BAR (binding; the λ157 §3.2.5 localization ruling carried)

This probe NEVER re-asserts enumeration-elimination as the pain point. The
assembly floor is CO-REPORTED (the walk share is the datum; the assembly
dominance carries — λ163's adjudicated anatomy: S1 = the three redundant
cell_vertices recomputes, 80.8–88.8% of assembly; the assembly floor is the
named target, co-reported as context): per net, the assembly share of
derive_skip (A-VERBATIM phase / total) is reported beside r, and the results
layer restates the λ157/λ163 localization (enumeration replaceable; the
structure build the load-bearing floor) on every restatement of the
walk-share datum. No claim anywhere in this lane promotes
enumeration-replacement as the compile-cost resolution.

## 8. Mandatory reads + scan (binding; discharged BEFORE this skeleton)

- **arXiv:2611.21599 (Hyperlyve, Nov 16 2026 — six days old)** — read
  FIRST-HAND in FULL (abstract page + the full HTML text, this session,
  before any scaling prose): a PARALLELIZED (worker-pool, subtree-
  independent) recursive FACET-CROSSING enumeration of the ReLU hyperplane
  arrangement for exact Lyapunov stability certification (CPA neural
  Lyapunov, CEGIS; sound+complete regional tests; co-NP-completeness
  proofs; "enumerates ReLU networks over 150× faster than competing
  tools"; 6.3M 8-dim regions < 16 min; floating-point numerics with a
  hole radius h = 10⁻⁶ around the origin; worst-case O(LMm^⌊p/2⌋),
  average-case Hanin–Rolnick O(Lm^p/p!)). **The declared delta, staked
  first-hand:** this lane is an EXACT-OP-COUNT census of an
  enumeration-FREE incremental construction (the λ157 walk) with
  product-identity kill-bars at frozen tiny scale (exact integers, 33-net
  stratum, exact-Fraction ratios) against a stored-substrate 2^n
  enumeration baseline — never a parallelized soundness-certification tool
  at practical scale, never wall-clock, never floating-point. Genre note
  (recorded, non-binding): Hyperlyve's own enumeration ALSO abandons
  per-neuron/combo iteration in favor of geometric facet traversal — the
  genre's freshest entry conjoins the traversal turn with wall-clock-class
  cost claims; the exact-integer op census remains this programme's
  distinctive instrument.
- **Serra–Tjandraatmadja–Ramalingam (arXiv:1711.02114, ICML 2018 — the
  THREE-author team) and Serra–Ramalingam (arXiv:1810.03370, AAAI 2020 —
  TWO authors)** — MANDATORY CREDIT with the wave-9 CORRECTED attribution,
  both re-verified FIRST-HAND this session (abstracts + author lists at
  arXiv): 1711.02114 = "Bounding and Counting Linear Regions of Deep Neural
  Networks" ("a first method to perform exact enumeration or counting of
  the number of regions by modeling the DNN with a mixed-integer linear
  formulation"); 1810.03370 = "Empirical Bounds on Linear Regions of Deep
  Rectifier Networks" ("enumerating these regions is prohibitive") — the
  region-enumeration-cost anchors. DELTAS (declared): MILP
  enumeration/counting and probabilistic bounds, never an exact-op census
  of an incremental construction vs a frozen enumeration baseline.
- **The classical incremental-arrangement line** (Edelsbrunner–O'Rourke et
  al.; the zone theorem — re-encountered in this session's scan, e.g. the
  UMD CMSC-754 lecture lineage and arXiv:2006.01428; de Berg 1994 lazy
  randomized incremental construction; O(n²) total for planar
  arrangements) — the ALGORITHM GENRE credited as classical (the
  λ120/TJB-2003 discipline); never an exact-op census vs a
  stored-substrate enumeration baseline on NN arrangements.
- **Fresh targeted scan (re-run this session, 2026-11-22; websearch LIVE
  control probe 3/3** — the control probe ran FIRST per the binding caveat;
  three targeted queries: exact-op-cost censuses of incremental arrangement
  construction / derivation-algorithm operation counting Nov 2026 /
  incremental arrangement + zone theorem + enumeration-free construction).
  **No fresh work found since 2026-11-21 on exact-op-cost censuses of
  incremental arrangement construction** — nearest surfacings recorded
  scan-grade: 2611.21599 (Hyperlyve — the mandatory first-hand read above),
  2602.15499 (ExLipBaB — exact Lipschitz computation, NP-hardness frame, no
  op census), 2603.20421 (Hawkeye — GPU arithmetic reproduction, no
  arrangement construction), 2502.20909 (pseudoline arrangement counting
  via the zone theorem — asymptotic combinatorics, no cost census). **NO
  scan is treated as exhaustive** (the register's ruling carried).

## 9. Verification battery summary (pre-committed; λ157's, inherited +
net-localized)

R1-class (stream anchors): parse roundtrip + GEN battery (per flat, both
sides of all three walls) — net-local (no frozen λ112 record for corpus
nets; the form-build's own V2b/V2c + the C-RANK zeroings recorded per net).
G0-class: stream expansion == kv.f_eval on the 9×9 sweep. PI (F1
KILL-bar): §4.5 (a)–(e), per net, both sides in-lane. G1: §4.6 + G1.3
red/green. WALK battery: maintained vertex sets == cell_vertices;
incremental hinge accumulator == one-shot coefficient sum per final cell
(λ157's `hinge_battery`). F2: λ157's dual counters (SITE == CF per phase).
F3: ENUM_GUARD untouched in the counted pipeline; baseline calls counted.
Polynomiality: P5 per net. Exactness: exact Fractions/integers everywhere;
floats only in timing records. probe_pair87.py / l78-fg-p1-verify2.py:
never imported, asserted.

## Dated log

- 2026-11-22: lane fired. Ledger tail read first-hand (NEXT FREE: λ166 /
  unit 182 — λ165's close amendment; no conflicting amendment). The
  register prompt + all frozen substrates read FIRST-HAND (§0). The stratum
  pinned first-hand (P1 — the W ∈ {9..13} premise corrected by the census
  columns; 33 nets, all W = 8); the 7-wall primaries' r band re-derived
  exactly from the frozen λ157/λ135 columns (P2); machinery sha-pinned
  (P3); the bring-up smoke run and recorded honestly BEFORE this skeleton
  (P4 — descope list empty; 3 C-RANK nets carried under the frozen λ153
  §1.6); the mandatory first-hand reads discharged (2611.21599 full text;
  1711.02114 + 1810.03370 with the corrected attribution; the classical
  line re-encountered in the scan) + the fresh targeted scan (websearch
  live 3/3; nothing fresh). THIS skeleton written and committed BEFORE any
  implementation or registered run. Bars frozen at this commit.
- 2026-11-22 (implementation + bring-up): `l166_walk_scale.py` — the §4
  executor, l157 + l153 consumed VERBATIM importlib-direct (shas asserted
  at load). Bring-up bugs #1/#2 (recorded, fixed BEFORE any registered
  run, the frozen prereg never touched): (1) `reconstruct_gens`'s
  (gens, params) tuple not unpacked in the CF baseline pass (TypeError);
  (2) `eval_S`'s 3-tuple compared against a scalar in the G1.2 value
  check (spurious dual_bad). Smoke (nets 225 + 292, incl. C-RANK net 292):
  ALL GATES GREEN (commit 8ef5ae9 with `l166-smoke.json`).

## 11. DATED RESULTS LAYER (registered run, 2026-11-22)

### 11.0 Run provenance

Registered run: `nice -n 19 python3 l166_walk_scale.py pilot` → `… full` →
`… det`, single process, this lane's machine slot; prereg skeleton 8ee3499;
machinery + smoke 8ef5ae9; machine records `l166-pilot.json`,
`results-l166.json`, `l166-det.json` (committed with the run commit 7a4e9b5).
The wrapper re-run protocol held: every load-bearing module sha-pinned and
asserted at every load; the frozen substrate dirs clean before + after
(only this lane's files + the other lanes' declared in-flight files moved);
the determinism stage byte-compares the re-run records against the
registered ones (timing fields stripped). Wall-clock/CPU context only (§27:
NO wall-clock claim, never gating): pilot 9.1 CPU-s (6 nets, mean 1.51 s/net,
projected total 49.8 CPU-s ≪ the 810-s F2 trigger), full 33 nets 51.4
CPU-s, det 3 nets ≈ 4.4 CPU-s; total lane cost incl. smoke ≈ 68 CPU-s ≈
1.13 CPU-min of the ≤ 15 CPU-min ceiling. Every verdict below is
exact-integer / exact-Fraction; zero floats in any decision path.

### 11.1 Falsifiers + verification battery (33/33 clean)

- **F1 product-identity: 0/33 kills.** PI net-local on every net, both
  sides computed in-lane: (a) walked cell count == enumerated cell count
  (9–27 cells == the λ135-machinery `enumerate_cells` output per net);
  (b) per-cell walked cons == `cons_for` recomputed (the W3 gate), combos
  byte-equal, terms byte-equal; (c) `struct_divergences(walk struct,
  enum struct)` empty on 33/33 (bs/slabs/trap/lines/cells); (d) the plain
  and CF `derive_skip` runs struct-identical, and the plain and CF
  BASELINE runs struct-identical; (e) per-query ops equality walk-vs-enum
  on the declared λ115 query set, PER QUERY, list equality, 42,682 queries
  total, 0 disagreements.
- **F2: does NOT fire** — the pilot's projection (49.8 CPU-s) never
  approached the 810-s trigger; the declared 20-net fallback did NOT fire;
  the full 33-net stratum is the registered cohort (recorded in
  `l166-pilot.json`, never silent).
- **F3 enumeration-free: holds on 33/33.** The runtime sentinel fired ZERO
  times inside the counted pipeline (`enum_guard_pipeline_calls` == 0 on
  every net); the baseline's battery-context calls counted == exactly 2
  per net (one plain + one CF `enumerate_cells`), the declared baseline-only
  use. The polynomiality bound (P5) held on 33/33: walk totals 2,972 cells
  created / 1,403 degenerate children killed / 1,241 crossings / 8,318
  clip tests; max per-net margin 45/73 of the 1 + n_walls·n_final bound —
  the walk's op counts grow with LIVE cells, not 2^W.
- **G1-class: clean 33/33.** eval_S(walk struct) == `kv.f_eval` (the direct
  parameter-side forward pass) on the full declared query sets: 42,682
  queries, 0 mismatches; G1.2 CF dual counters per query: 0 disagreements;
  G1.3 red/green: the corrupted control fired on every query of every net
  (red == n_query 33/33, green 0).
- **Lane batteries.** GEN: the reconstructed generators == the form's
  serialized generators on per-flat sector samples, 33/33 (with the
  stream roundtrip + the G0 9×9 sweep vs f_eval, 0 mismatches). WALK:
  incremental hinge accumulator == one-shot coefficient sum on every final
  cell; poly_battery: walk-maintained polygon vertex sets == λ115
  `cell_vertices`, full-dim CCW, 33/33. V-phase: 8,727 exact
  piece-vs-stream checks, all passed. The 3 C-RANK nets (292: [11, 13];
  2198: [14]; 7404: [11, 12]) carried under the frozen λ153 §1.6
  resolution, V2c mandatory clean, zeroed columns recorded per net — all
  three PI+G1 clean like the rest (their r values 2495/388769,
  2110/185587, 2638/381225 sit inside the stratum's range). Descope list
  stayed EMPTY. Import hygiene: probe_pair87.py / l78-fg-p1-verify2.py
  never loaded (asserted at run end). Determinism: 3-net re-run
  byte-identical mod timing (`l166-det.json`, byte_match TRUE).

### 11.2 THE SCALING TABLE (the deliverable)

Per-net replacement ratio r = walk_ops / d4_baseline_ops (exact
Fractions; the walk = the λ157 incremental walk W1–W3, the baseline d4 =
the ENUM_GUARD-counted λ135 2^W-combo cell enumeration, both measured
in-lane under the λ115 CF op convention). The primaries' columns are the
frozen λ157/λ135 records (P2); the W=8 column is this lane's registered
cohort (all 33 clean corpus nets with on-box wall count ≥ 8 — the corpus's
actual maximum, P1).

**By wall band (median r, exact-Fraction comparisons):**

| W | cohort | median r | band min | band max |
|---|---|---|---|---|
| 3 | 2 primaries (frozen) | 0.143003 | 0.142292 | 0.143713 |
| 4 | 7 primaries (frozen) | 0.105741 | 0.104405 | 0.114160 |
| 5 | 3 primaries (frozen) | 0.066309 | 0.066138 | 0.067828 |
| 6 | 7 primaries (frozen) | 0.042181 | 0.041054 | 0.042467 |
| 7 | 9 primaries (frozen) | 1795/72189 ≈ 0.024865 | 1703/71059 ≈ 0.023966 | 3641/143798 ≈ 0.025320 |
| **8** | **33 corpus nets (THIS LANE)** | **4491/379903 ≈ 0.011821** | **662/121339 ≈ 0.005456** | **4657/334843 ≈ 0.013908** |

The per-net stratum table (33 rows: net, cells, walk ops, d4 ops, r exact,
assembly share, C-RANK zeroings) is in `results-l166.json` and reproduced
in the run commit message; ranges: walk 1,986–5,030 ops (primaries:
576–3,641); d4 334,843–412,437 ops, median 371,908 (primaries: 4,008–
144,398); cells 9–27 per net against 2^8 = 256 enumerated combos;
derive_skip 55,233–234,531 ops; per-net skip/derive′ 0.128–0.345 (the
λ157 primaries: 0.42–0.71).

### 11.3 THE BAR READ (VERBATIM both ways; thresholds frozen at 8ee3499)

- **BAR-SCALE-CONTINUES** — "the median replacement ratio r over the
  W ≥ 8 stratum is strictly BELOW the 7-wall primaries' measured band
  (r's primaries values re-derived at L0 from the frozen λ157 columns)
  AND PI + G1 clean on every measured net": clause 1 — the stratum's
  median r = 4491/379903 ≈ 0.011821 is strictly below the band's minimum
  1703/71059 ≈ 0.023966 (4491/379903 < 1703/71059 exactly: 4491·71059 =
  319,361,769 < 1703·379903 = 646,974,409); in fact **the ENTIRE stratum
  sits strictly below the band** — the stratum's MAXIMUM r = 4657/334843 ≈
  0.013908 is also below the band minimum (4657·71059 = 330,863,763 <
  1703·334843 = 570,233,929), a fortiori the median. Clause 2 — PI + G1
  clean on all 33 measured nets (§11.1). **BOTH CLAUSES MET →
  BAR-SCALE-CONTINUES FIRES: the size-scaling law EXTENDS through the
  corpus range (the corpus's actual populated range — the single band
  W = 8 beyond the primaries' W ≤ 7); the walk's advantage keeps growing
  (the graded middle's composition axis gains its measured continuation).**
- **BAR-SCALE-SATURATES** — "the stratum's median r is ≥ the 7-wall band's
  median … OR PI fails on ≥ 1 net": clause 1 — 4491/379903 < 1795/72189
  (4491·72189 = 324,224,499 < 1795·379903 = 681,725,885), the median is
  strictly BELOW the band median; clause 2 — PI fails on 0 nets.
  **BOTH CLAUSES FALSE → BAR-SCALE-SATURATES DOES NOT FIRE.**
- **The pre-committed graded middle (§2.1): NOT reached** — the measured
  median did not land in the [band min, band median) gap; no graded-middle
  reading applies. No bar shopped; both bars read VERBATIM.

### 11.4 The measured mechanism (honest decomposition; the bars read on
r as defined, no adjustment)

The per-W median ladder is monotone decreasing through the whole measured
range — 0.143 (W=3) → 0.106 (4) → 0.066 (5) → 0.042 (6) → 0.0249 (7) →
**0.0118 (W=8)** — and the per-band median drop from W=7 to W=8 is
≈ 2.10×, the LARGEST single-wall drop in the ladder (W3→4 ≈ 1.35×;
W4→5 ≈ 1.60×; W5→6 ≈ 1.57×; W6→7 ≈ 1.70×). Decomposed honestly (both
components measured): the walk's ops grow with the LIVE cells actually
present (median walk ≈ 4.5k at W=8 vs ≈ 3.6k at W=7, ≈ 1.25×), while the
enumeration's d4 is pinned to the 2^W combo grid regardless of geometry
(median d4 ≈ 372k at W=8 vs ≈ 144k at W=7, ≈ 2.6×). The corpus stratum's
nets realize only 9–27 of the 256 combos as full-dim cells (density
3.5–10.5%), vs the primaries' 22/128 = 17.2% at W=7 — the corpus's
geometric redundancy (parallel/near-parallel and box-clipped wall
configurations the exp-038 primaries lacked) widens the walk-vs-enumeration
gap BEYOND the pure per-wall scaling. The measured r at W = 8 therefore
carries both the scale axis (one more wall) and the cohort-geometry axis
(census [2,2,2,1] nets vs exp-038 primaries) — both components reported,
the bar arithmetic untouched. The λ157 adjudication's composite rationale
(λ158's glued product compiled by the walk) strengthens as measured: the
walk-vs-enumeration replacement share at the corpus's high-wall stratum
is 2.0× better than the primaries' best, and per-net derive_skip sits at
0.128–0.345× the enumerated derive (primaries: 0.42–0.71×).

### 11.5 The negative bar honored (the assembly floor CO-REPORTED — never
a re-assertion of enumeration-elimination)

The assembly share of derive_skip on the stratum is **70.6–83.9%**
(mean 75.0%; per-net exact Fractions in `results-l166.json`) — the
enumeration-free derive is even MORE assembly-dominated at W = 8 than the
primaries were (64.8–72.8%), so the λ157/λ163 localization CARRIES and
SHARPENS at the corpus stratum: the walk removes the enumeration's
combinatorial share, and the remaining floor is the product-assembly
stage. λ163's S1 anatomy (the three redundant `cell_vertices` recomputes,
80.8–88.8% of assembly on the primaries) is corroborated at scale by this
lane's A-RIDE secondary (non-gating): assembly consuming the
walk-maintained polygons costs only 12.5–30.3% of A-VERBATIM (per net,
product-identical) — i.e. the cell_vertices-recompute share of assembly
is 69.7–87.5% on the stratum, matching λ163's measured anatomy. The
assembly floor remains the named target (λ163); this lane's datum is the
walk share, reported with that context on every restatement.

### 11.6 Scope + status

The register's "walls to 13" premise was corrected FIRST-HAND at L0 (P1):
under the registered W convention (census n_onbox) the corpus's wall axis
ENDS at 8 — the 8–13 range in λ153's crossover table is the SUPP column,
a different quantity. The scaling law's measured extension therefore runs
from the primaries' W ≤ 7 to the corpus's actual maximum W = 8 (the full
declared stratum, 33/33, zero descopes); bands W ≥ 9 are NOT populated
under the registered convention and remain unmeasured — the composition
axis's continuation beyond 8 is an open surface for a future register
(e.g. a synthetic-wall cohort or the supp-axis), never silently claimed
here. ALL RESULTS **PROVISIONAL (§28)** pending the orchestrator's
first-hand adjudication against `results-l166.json`, `l166-pilot.json`,
`l166-det.json`, and this layer. Nothing here is elevated to a
registrable finding beyond the bar read as measured.

---

## ORCHESTRATOR ADJUDICATION LAYER (2026-11-22, ~19:00 CET) — λ166
## ADJUDICATED ACCEPT: BAR-SCALE-CONTINUES FIRES (both clauses);
## BAR-SCALE-SATURATES DEAD (both) — the walk's advantage KEEPS
## GROWING through the corpus range

First-hand recompute by the orchestrator (every leg against the
raw and frozen records, never the lane's own verdicts):

1. **The stratum pin verified at source**: the clean corpus's
   n_onbox tops at W=8; the stratum (clean, n_onbox ≥ 8) is
   EXACTLY 33 nets, all at W=8, none at 9–13 (recomputed from
   census-records.jsonl) — the register's walls-to-13 premise was
   a SUPP-column artifact, corrected at L0 first-hand by the
   lane. The honest scope: the law extends to the corpus's
   ACTUAL max W; no claim beyond.
2. **The 7-wall primaries' band re-derived EXACTLY from the
   frozen columns** (r = walk/d4_cells; walk from λ157's phase
   totals, d4_cells from λ135's derive_ops): min 1703/71059,
   median 1795/72189, max 3641/143798 — all three byte-equal to
   the lane's L0 pin.
3. **The measurement verified exact**: stratum r min 662/121339,
   median 4491/379903, max 4657/334843 — all byte-equal;
   r == walk/d4 self-consistent on 33/33.
4. **The bar arithmetic**: clause 1 — the stratum median is
   STRICTLY below the band min in exact Fractions, and the
   ENTIRE stratum sits below the band min (stronger than the
   bar requires); clause 2 — PI clean 33/33 (walked ==
   enumerated per cell, per-query ops equality, structures
   byte-equal) and G1 clean 33/33. **BAR-SCALE-CONTINUES
   FIRES.** SATURATES dead both clauses (median < band median;
   PI 0 failures).
5. **F3 verified**: ENUM_GUARD 0 pipeline calls total, exactly 2
   battery cells_of calls per net — the sentinel carried
   verbatim, the counted pipeline enumeration-free.
6. **The co-reports verified exact**: assembly share 70.6–83.9%,
   mean 75.0% (the NEGATIVE BAR honored — λ157's localization
   ruling co-reported, never re-asserted; the assembly floor
   stands, corroborating λ163's S1 anatomy at corpus scale);
   A-RIDE 12.5–30.4% (display rounding vs the lane's 30.3 — the
   exact Fractions agree); composite skip/derive′ 0.128–0.345
   (the composite rationale strengthens: the glued product's
   compile advantage grows with W); polynomiality held 33/33
   with totals created 2,972 / killed 1,403 / crossings 1,241 /
   clip tests 8,318 and max margin 45/73 — all exact.
7. **The wrapper re-run by the orchestrator**: DETERMINISTIC —
   199 diffs, ALL timing-class, zero others; the median r
   reproduces (4491/379903); import hygiene clean
   (probe_pair87/l78 never loaded); the committed record
   restored byte-exact.

**THE REGISTERED RESULT (candidate-grade, now adjudicated)**:
λ157's graded middle — "the walk's advantage grows with
arrangement size" — EXTENDS through the corpus range: on the
33-net W=8 stratum (the corpus's actual maximum), the
enumeration-free incremental walk replaces the 2^n baseline at
median 4491/379903 ≈ 1.18% of its cost (min 0.55%, max 1.39%),
strictly below the 7-wall primaries' band minimum ≈ 2.40% —
the ENTIRE stratum below the band, no saturation. The per-W
median ladder is monotone with the W7→W8 drop the largest; the
mechanism decomposed (the walk pays live cells ~1.25×; d4
pinned to 2^W ~2.6×; stratum combo density 3.5–10.5% vs
primaries 17.2% — scale AND corpus geometry both reported). The
assembly floor co-reported (70.6–83.9%): the compile-side floor
STANDS — the pain point is the assembly stage (λ163's S1
redundant recomputes), never enumeration. λ157's cost map gains
its measured corpus-scale extension; the composite branch's
pre-registered rationale strengthens.

**WAVE-10 DISPOSITION**: five of six candidates landed and
adjudicated (C-1 closed-form rule / C-2 carried containment /
C-3 grid-robustness / C-4 scale-continuation / C-6 complexity
floor — five fires + one honest non-fire); C-5 (λ162) in flight
(wake attempt 2, mid-run). On its close, wave-10 is COMPLETE
and the wave-11 creative register fires with the full picture
(the S1-memoization target; the F-1 extension axes; the
widened-scope storage law; the walk's measured corpus-scale
law).
