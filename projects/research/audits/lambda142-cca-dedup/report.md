# λ142 (unit 158) — C-2 CCA: orbit-level canonical dedup — the corpus storage ratio, the chain-vs-form race, the stratum-decomposed honest scope

**Lane:** λ142, unit 158, the C-2 CCA lane from the λ125 register
(λ125 §C-2 body + register table row; orchestrator disposition: HOLD
sweep-gated; fired as λ142 per the λ133 wave-7 disposition, STATE
2026-11-21 late night). **Status: PROVISIONAL (§28 two-hands regime)**
until the orchestrator's first-hand adjudication. CANDIDATE-grade
language throughout.

**GATE — DISCHARGED, verified first-hand this lane (commit presence in
`git log` + messages read):** exp-039 integrity sweep LANDED (a16975f:
140 skips / 247 corrupt / 9,613 clean), λ97 R1+R3 repair ADJUDICATED
ACCEPT (bfefeda: affected set 279 = 247 ∪ 32 sliver, disjoint), λ140
second hand ADJUDICATED ACCEPT (f8babd1: post-repair authoritative
column — distinct 7,923, 8 genuine cross-net key mergers registered),
λ141 κ_f composition datum ADJUDICATED ACCEPT (a35301f: BAR-STRUCTURED
both columns; the dedup win is 76.1% DEGENERATE + 23.8% LOW-WALL of
non-singleton mass, 100% DEGENERATE of big-class mass). The register's
HOLD condition is satisfied; the frozen bars are read NOW, at firing.

---

## 1. The object (λ125 register C-2, verbatim intent)

**CCA — orbit-level canonical dedup: store ONE shared canonical form
(+ one shared compiled structure) per f-class instead of per-net
forms** — the cross-net storage question: the corpus's func_key classes
(nets sharing an identical compiled region byte-stream) allow a
canonical representative per class with the rest stored as class
pointers. The claims: (i) a corpus storage ratio — does class dedup
bring total storage ≤ 0.85× of the per-net baseline? (ii) an
eval-chain accounting — the shared-structure evaluation regime vs the
per-net form-eval race (λ126's crossover law).

Register body (λ125 report §C-2 item 1, l.220–231):

> For a corpus C of nets on the frozen box: **CCA(C) := the set of
> exact f-identity classes** (computable lower bound: func_key
> byte-equality; certified sample: the λ78 arrangement-vertex-proven
> pairs), each class stored ONCE as (canonical SC1 seed form + its
> compiled S-structure + per-member atlas move-chain deltas). Claims:
> CORPUS STORAGE (class-level dedup), SHARED exact evaluation (every
> member computed by the class's single S), and interpretability (one
> queryable kink geometry per function — the atlas's canon states
> fused with H024's compiled structure). SCOPE: the frozen 10k
> ensemble keys (clean-list-scoped) + the λ78 12-group ground truth;
> byte and op accounting under the frozen conventions only.

## 2. The frozen bars (transcribed VERBATIM; read at firing)

Register body (λ125 report §C-2 item 3, l.254–265):

> **Bars (frozen)**: BAR-CCA-STORAGE: the class-dedup corpus bytes ≤
> 0.85× the per-net region corpus bytes on the clean-list join (the
> 1,930 duplicates alone predict ≈ 19.6% count reduction; the bar
> fires iff the byte table confirms it); BAR-CCA-CHAIN-LOSE: mean
> chain bytes > mean member SC1-form bytes (the atlas-delta encoding
> LOSES to direct forms — then CCA's storage claim narrows to key-level
> dedup and the move chains are interpretability-only); BAR-CCA-EVAL:
> shared-seed evaluation integrity 100% on certified pairs (kill-bar).
> The genuinely uncertain leg is the chain-vs-form byte race (8–16
> steps × ~3–6 bytes/rational vs 141 bytes/form — could break either
> way). **Cost: ≤ 5 CPU-minutes, all frozen joins.**

Register table row (λ125 report l.385):

> BAR-CCA-STORAGE ≤0.85×; BAR-CCA-CHAIN-LOSE (chain-vs-form race);
> BAR-CCA-EVAL kill-bar; ≤ 5 CPU-min

Register falsifiers (l.266–269): F1 chain verification failure on any
shared member (kill); F2 the exp-039 integrity sweep contradicting
> 5% of class assignments (dated re-derivation rider; discharged by
the sweep landing — the clean-list scoping below IS the rider's
reading, verified in §5).

## 3. THE COMPOSITION CAVEAT (pre-registered, load-bearing — from
## λ141's adjudicated finding, a35301f)

The non-singleton mass is **76.1% DEGENERATE + 23.8% LOW-WALL; all
big-class mass is 100% DEGENERATE** (λ141, two-route-confirmed). The
corpus-total dedup ratio is therefore largely a dead-stratum artifact.
The PRIMARY registrable question is the DECOMPOSED one: the dedup win
BY STRATUM (DEGENERATE / LOW-WALL / FLAT-RICH / GENERIC per λ141's
`group_of`), answering BOTH: (i) does the corpus-total bar fire
(register-frozen reading); (ii) does a LIVE-SIDE (nf ≥ 1) dedup win
exist at all, and at what ratio? Both answers are registrable; neither
may be silently merged.

## 4. THE OPERATIONALIZATION (pre-committed BEFORE any measurement;
## every reading declared, none chosen after data)

### 4.1 Scope + the two columns (binding)

- **Universe:** the frozen E-FD-027-d 10,000-net [2,2,2,1] ensemble
  (seed 20261120), net ids 1..10,000.
- **Survivors:** 9,860 nets with a stored func_key (140 `func: null`
  skips in keys-fg-p1b.json).
- **CLEAN LIST L (the join scope):** L := survivors − sweep-corrupt =
  9,860 − 247 = **9,613** (the built-vs-clean trap respected: the
  clean list is the SWEEP's `corrupt` array, never atlas status, never
  detector-clean, never census-complete).
- **(a) STORED column (the frozen-at-registration reading):**
  k_a(n) := keys-fg-p1b.json `func`, clean-scoped.
- **(b) POST-REPAIR column (the authoritative datum going forward):**
  k_b(n) := the repaired emission (battery-r1r3-cohort-results.json
  `sliver_corrupt[i].func`) for the 32 sliver nets, the stored key
  otherwise — assembled per λ141's committed `kf_join.py` pattern,
  byte-exact assembly verified (every emission's `stored` byte-matches
  the keys file; repaired keys full 64-hex; the 32 all in L, disjoint
  from the 247 corrupt). The 247 corrupt are OUTSIDE L, so within the
  clean scope only the 32 sliver replacements differ between (a) and
  (b).
- **F2 batteries (must pass before anything is trusted; failure ⟹
  STOP, substrate mismatch, not a finding):**
  - (a) full-survivor: distinct == 7,930; top class == 1,503 with
    share exactly 1503/9860; recomputed H_func/H_par ==
    0.8676512956287613 (float tolerance 1e-9; entropy floats live ONLY
    here and in declared descriptives). Clean-scope cross-check:
    distinct == 7,684, H_func_clean == 11.448044216985602.
  - (b) full-survivor (9,581 stored + 279 repaired): distinct ==
    7,923; H_func == 11.527527862565071; ratio ==
    0.8675329156210965; all 8 registered mergers byte-identical.
  - λ141 reproduction (my prompt's F2): clean-scoped (a) distinct ==
    7,684 and non-singleton nets == 2,177; clean-scoped (b) distinct
    == 7,683 and non-singleton == 2,179; the sole in-scope (b)-merger
    8981↔8244 spans DEGENERATE × LOW-WALL exactly as λ141 registered.
- **Strata:** SYS-4 per λ141's committed `group_of` (DEGENERATE nf=0 /
  LOW-WALL nf∈{1,2} / FLAT-RICH nf≥3 ∧ flat_rich / GENERIC nf≥3 ∧
  ¬flat_rich), from the census records (atlas==census verified on all
  field-bearing rows, the λ141 coverage duty re-run).
- **Class-uniformity check (first-hand, not assumed):** under (a),
  every fk-class is EXPECTED stratum-uniform (byte-identical region
  byte-streams ⇒ same walls ⇒ same census-derived fields); this is
  CHECKED and REPORTED in the run — **AMENDED pre-run per F4 (dated
  2026-11-22, before any measurement): a violation does NOT halt;
  it is recorded as a first-hand substrate datum** (region-key
  byte-identity ⇒ census-field identity is an empirical question —
  the (b)-column 8981↔8244 datum shows key-equality can cross
  n_functional), the pre-committed attribution rule (§4.3) handles
  any spanning classes either way, and every spanning class is
  reported individually. Under (b), the sliver replacements can
  create spanning classes; the λ141-registered structure (exactly
  one, the 8981↔8244 DEG×LOW class) is ASSERTED — a deviation there
  IS a substrate mismatch vs λ141's two-route-confirmed numbers
  (F2, STOP).

### 4.2 THE BYTE ACCOUNTING (pre-committed; F4 discipline — every
### convention stated BEFORE any measurement)

**Sources (λ112 records, pinned first-hand from
audits/lambda112-bytes-sc1-census/results-l112.json, 28 records):**
bytes_SC1 ∈ [85, 141, 180] (min/median/max); bytes_region ∈ [304,
656, 904]; bytes_mom ∈ [25, 28, 33] (fingerprint — carries NO
evaluation of f, the λ112 caveat; used only as context, never a
baseline). Per-net region bytes and per-class seed bytes are NOT
measured for the 10k ensemble (building 9,613 SC1 seeds is far outside
the ≤ 5 CPU-min ceiling) — the register's own L1 wording anticipates
this: "CCA bytes = #classes × bytes_SC1 (median and per-class seed
where computable)". The median model is therefore PRIMARY, with the
min/max columns as declared sensitivity.

**The model (PRIMARY, stated explicitly):**

- **Per-net region baseline (the register-frozen comparator):**
  B_region := |L| × 656 (the λ112 cohort median bytes_region).
- **Dedup-isolating baseline (MY pre-committed honest secondary; the
  same canonical form stored per net — isolates the class-dedup
  effect from λ112's already-banked SC1-vs-region encoding win):**
  B_SC1 := |L| × 141.
- **CCA bytes:** CCA := #classes × 141 + (|L| − #classes) × **P**,
  where P is the per-pointer cost: each non-representative member
  stores a class pointer; the representative's slot IS the class seed.
  **P := 8 bytes (PRIMARY, pre-committed): a 64-bit class index — the
  corpus has ≤ 10,000 nets / ≤ 7,930 classes (14 bits), so one
  machine word is the natural pinned convention.** No extra table
  overhead in the primary (the +8-structural-overhead-per-class
  variant, mirroring the exp-018 region model's +8, is a declared
  sensitivity column).
- **BAR-CCA-STORAGE S1 (register-frozen primary reading):** CCA /
  B_region ≤ 17/20 (0.85 exact as a Fraction) — exact integer/
  Fraction arithmetic.
- **S2 (dedup-isolating reading, pre-committed secondary):**
  CCA / B_SC1 ≤ 17/20.
- **Sensitivity grid (ALL reported, none bar-gating):** P ∈ {0, 4, 8,
  16, 32, 64} plus the EXACT break-even pointer cost P* := the
  largest integer P with CCA(P) ≤ (17/20)·baseline (computed exactly,
  per baseline, per column, per stratum, live-side); bytes_SC1 ∈ {85,
  141, 180}; bytes_region ∈ {304, 656, 904}; the +8-per-class
  overhead variant. The convention-dependence is thereby REPORTED as
  data (break-evens), never resolved silently.
- **Count-only reading (the register's own "19.6% count reduction"
  prediction):** #classes/|L| reported exactly per column.

### 4.3 The stratum decomposition + live-side (the PRIMARY
### registrable question, §3)

Per SYS-4 stratum s (per column): |s|, #classes wholly inside s,
spanning classes (reported individually), CCA(s) with the
**pre-committed attribution rule: each class's seed bytes are
attributed to the stratum of its REPRESENTATIVE, defined as the
smallest net id in the class (deterministic); pointers are attributed
to each member's own stratum.** Reported per stratum: the S1 ratio,
the S2 ratio, and P* per baseline. The live side: L_live := {n ∈ L :
nf(n) ≥ 1}; the same quantities restricted to L_live (classes = the
live-touching classes with the same attribution rule; a class
containing a live net and a dead net — possible only under (b) via the
8981↔8244 spanning class — is attributed per the same rule and
reported individually). **LIVE-SIDE ANSWER (ii): the live-side dedup
ratio under S1 and S2, with exact counts, at P=8 and at P*.**

### 4.4 BAR-CCA-CHAIN-LOSE — R-BYTE (the register body's frozen
### reading, PRIMARY)

> "mean chain bytes > mean member SC1-form bytes (the atlas-delta
> encoding LOSES to direct forms …)"

- **Chain set (frozen data only):** the λ109 results.json stored
  chains — **70 chains** (31 at the certified-box tier C, 38 at the
  [−2,2]² tier, 1 at the fixed [−4,4]² tier; lengths 8–16, sum 826
  steps; 79 distinct member nets, 9 distinct reps). Each stored step
  carries the move type, the full before-params and after-params
  tuples (exact rationals, JSON). **Rider (recorded, never silently
  merged):** λ117 extended connectivity to 37@C / 77@2 via C-R*
  bridges, but its results file stores NO step-level edits — those 6
  (+7) additional connections are counted as connectivity only, not
  byte-measured. The C-tier-31 subset is a declared sensitivity
  column.
- **The chain-step encoding (CH-MIN, PRIMARY, pre-committed
  exactly):** parameters flattened in the canonical order (W1
  row-major 4, b1 2, W2 row-major 4, b2 2, outw 2 = 14 slots,
  addresses 0..13). Per step: the diff of the before/after tuples;
  each changed entry = 1 address byte (a single char from the 14-symbol
  alphabet "0123456789ABCD") + len(str(Fraction(new_value))) + 1
  separator byte (','); steps joined by ';' (1 byte each,
  #steps − 1 per chain). NO move tag, NO header, NO desc (the edit is
  self-describing: address + new value). **Sensitivity columns
  (declared):** CH-TAG = CH-MIN + len(move-type tag) + 1 byte per
  step (the atlas move label retained); CH-FULLJSON = mean
  len(step['a']) — the cost if every step stored the whole after-net
  JSON as frozen (the storage upper bound). The register's own
  per-rational guess ("~3–6 bytes/rational") is checked against the
  measured distribution.
- **The form side:** bytes_SC1(member) per the λ112 FING-SC1
  convention (copied verbatim: `ser1` whole-string + `ser2`
  independent arithmetic serializer, must agree per net; the A-UNI16
  neutral column alongside), built by the λ126-copied SC1 builder on
  each member's own frozen rep (reps.build verbatim), nid = the
  member's stream id rendered "fs-<n>" / "fr-<n>" (the nid-length term
  is reported separately; the race is also reported nid-normalized —
  the nid term drops out of both sides' DIFFERENTIAL reading).
- **THE RACE (pre-committed):** over the 70 vs-members (each chain =
  one member's delta from its group rep): **FIRES (chains LOSE) iff
  mean_chain_bytes > mean_member_SC1_form_bytes** (exact Fractions of
  integer byte sums; the mean compared as a Fraction inequality —
  equivalently Σ chain bytes vs Σ form bytes over the same members).
  Firing ⟹ CCA's storage claim narrows to key-level dedup; the move
  chains are interpretability-only (a registered honest outcome, not a
  probe failure). Non-firing / mixed ⟹ the group-level split is
  reported (the register's third branch: no bar-shopping).
- **Chain integrity (register F1 + this lane's battery; AMENDED
  pre-completion per F4, dated 2026-11-22 — see below):** for every
  chain: step continuity (step_k.a == step_{k+1}.b, exact param
  equality), endpoints (chain[0].b == the rep's rebuilt params;
  chain[-1].a == the vs member's rebuilt params — both rebuilt from
  the frozen LCG streams via the λ78 `lcg`/`make_net`/`net_n`
  convention, copied verbatim per λ109's provenance chain), and the
  λ109 fk cross-check (my recomputed sha(region) per member == λ109's
  stored fk_rep/fk_vs columns, 79/79; sweep-corrupt members carry
  the dated-rider reading). **Endpoint or fk failure = KILL**
  (falsifies the shared-member wiring). **AMENDMENT (dated
  2026-11-22, after the first integrity run surfaced one junction
  defect, BEFORE the race/kill-bar readings): a STEP-CONTINUITY
  failure is NOT a register-F1 kill** — the register's F1 governs
  "chain verification failure on any SHARED MEMBER" (the f-identity
  claim), which is discharged by λ78's arrangement-vertex proof +
  λ109's E3 recompute + this lane's L3 kill-bar grid; the continuity
  battery is THIS lane's added integrity check, and its failure on
  a stored chain is recorded as a CROSS-INSTRUMENT DATA DEFECT (the
  λ115 merge_intervals precedent) with the race reported BOTH ways —
  the full 70-chain frozen set (primary) and the integrity-clean
  subset (declared sensitivity), exact counts, never silently
  resolved, never silently dropped.

### 4.5 BAR-CCA-EVAL — the kill-bar (L3, shared-seed evaluation
### integrity)

For every certified pair used in the L2 race (the 70 chained pairs):
the group rep's SC1 form (the SHARED SEED, built once per distinct
rep — 9 seeds) evaluated on the **pre-committed exact grid
G := {−2 + k/4 : k = 0..16}² (17×17 = 289 exact rational points on
the λ78 ground-truth box [−2,2]², inside every certified box since
M ≥ 2)** must equal **EVERY member's** own machinery forward pass
(`reps.net_eval`) at all 289 points, exact Fractions. ANY divergence =
KILL (BAR-CCA-EVAL fires; the dedup-scheme evaluation is not exact —
the candidate dies, recorded). The evaluation uses a copy of λ126's
E2 evaluator shape over the serialized form (plain Fractions; no
counting). 79 members × 289 points = 22,831 exact comparisons. (The
builder's own V2b/V2c gates already verify seed == f(rep) on its
certified box; the kill-bar adds the cross-member grid.)

### 4.6 The eval-chain accounting — R-EVAL (the prompt's gloss
### reading; λ126's crossover law; pre-committed as composition
### accounting, NOT a new corpus op measurement)

- **Per-net form-eval baseline (exact, from λ126's frozen records):**
  ops_D = 7w+10 with w = the output-layer input width = 2 on the
  whole [2,2,2,1] ensemble ⟹ **ops_D = 24 uniformly** (λ126: measured
  24/31/38/45 at w=2/3/4/5; the frozen λ115 D column 24.0 on all 28
  primaries).
- **Shared-structure eval under CCA:** a member's query is answered
  by its class's single shared seed ⟹ per-query ops = ops_SC1(seed),
  query-independent (λ126's C1–C4 conventions). For fk-classes the
  seed IS the member's own form (identical region byte-streams), so
  the per-class race IS λ126's per-net race: **the crossover law
  ops_SC1 ≈ 4 + 7·supp − line-sharing discounts vs ops_D = 24,
  supp\* ≈ 2.9 — the canonical form is storage-only at scale
  (λ126, adjudicated).**
- **Exact corpus-side component (pre-committed):** every DEGENERATE
  net (nf=0) is constant-on-box (λ141's adjudicated stratum
  definition) ⟹ supp = 0 ⟹ **ops_SC1(seed) = 4 exactly** (λ126's
  registered dead-floor identity: supp=0 ⟹ 4 = the affine part
  alone; structurally: all hinges and generators have zero
  coefficients and are skipped per C4, the affine part is
  unconditional) ⟹ shared eval on the degenerate stratum = 4 vs 24 =
  a 6× per-query win. By λ141 all big-class mass is 100% DEGENERATE:
  **the shared-structure eval win coincides exactly with the dedup
  win's stratum.**
- **Live-side component (law-grade, descriptive — never a bar
  decision):** live classes are ~all singletons (λ141: a live net's
  function key is unique with probability 4,740/4,743), so CCA's eval
  regime there is the λ126 per-net race with no sharing to amortize:
  mixed at supp ∈ {3,4}, uniform loss from supp = 5 (λ126's measured
  crossover), with nf ≥ 3 ⇒ supp ≥ 3 (a functional wall carries a
  live hinge) ⇒ FLAT-RICH/GENERIC shared eval is mixed-to-losing;
  LOW-WALL (nf ∈ {1,2}) can sit anywhere via flats.
- **Certified-sample measurement (first-hand, this lane):**
  ops_SC1 per built seed (9 group reps) by a structural site counter
  implementing λ126's frozen counting table verbatim (C1 shared line
  values 2 mul + 2 add per distinct live-used line; affine 2 mul +
  2 add unconditional; per live hinge 1 cmp + 1 mul + 1 add; per
  live generator 2 cmp + 1 mul + 1 add + C3 scaled-input muls).
  Regression anchor (assert): every supp=0 seed must count exactly 4
  (λ126's registered identity); degenerate seeds are expected among
  the 9 (λ117's degenerate-7 cohort datum).
- **Verdict shape:** R-EVAL is reported as the eval-chain accounting
  datum (the composition table: stratum × {per-net form-eval 24,
  shared-structure eval, win/lose}) — the registrable statement is
  the COINCIDENCE of the storage-dedup stratum and the eval-win
  stratum (both entirely DEGENERATE), scoped to this ensemble.

### 4.7 Falsifiers (pre-committed; my prompt's, transcribed)

- **F0** substrate not locatable / convention not pinnable first-hand
  ⟹ STOP, record. [Skeleton status: all located + pinned (§5).]
- **F1** any float in a decision path ⟹ KILL. All bar arithmetic
  exact integer/Fraction; floats ONLY in the F2 substrate
  verification (tolerance 1e-9 against registered values) and
  declared descriptives.
- **F2** the assembled post-repair column fails to reproduce λ141's
  two-route-confirmed numbers (7,923 distinct survivors-wide; the
  clean-list counts 7,684/7,683 distinct, 2,177/2,179 non-singleton)
  ⟹ STOP, record — substrate mismatch, not a finding.
- **F3** the two column-readings diverge on a bar ⟹ report the split
  with exact counts, never resolve silently. (a) carries the
  registered bar (frozen reading); (b) is the authoritative datum
  going forward.
- **F4** the dedup byte model turns out to hinge on an unpinnable
  convention ⟹ STOP, complete this skeleton, commit, THEN measure.
  [Discharged at skeleton time: the pointer cost P=8, the median
  model, the CH-MIN encoding, and the attribution rule are all
  pre-committed in §4.2–4.4; the break-even P* converts residual
  convention-dependence into reported data.]
- **Register F1 (chain verification failure on any shared member)**
  ⟹ KILL (§4.4 integrity battery).
- **BAR-CCA-EVAL kill-bar** (§4.5): any value divergence = KILL.
- **Coverage duty:** every join step's coverage reported (9,613/9,613
  strata joined; the 140 skips out of scope by construction,
  reported); gaps reported, never silently dropped.

## 5. Substrates + conventions pinned FIRST-HAND (all located; F0
## does not fire)

1. **keys-fg-p1b.json**
   (`audits/scratch-l87/replaytree/experiments/exp-039-fg1-entropy-headroom/`):
   10,000 records {n, par, func, struct}; 140 func-null skips;
   9,860 full-64-hex survivors (λ141's length lesson applied).
2. **integrity-sweep-results.json** (`audits/scratch-l92/`): 247
   corrupt (ids), 9,613 clean; registered clean H-values
   (11.448044216985602 / 13.230771018439848 / 0.865259039025795;
   distinct_func_clean 7,684).
3. **battery-r1r3-cohort-results.json**
   (`experiments/exp-018-exact-rep-efficiency/`): sliver_corrupt (32),
   gcorrupt (247); every `stored` byte-matches the keys file (λ141
   verified; re-verified in my run).
4. **results-fg-p1.json** (same dir as (1)): distinct_func 7,930;
   top_func_share 0.1524340770791075 = 1503/9860; ratio_func_par
   0.8676512956287613 (verified first-hand this lane).
5. **λ112 results-l112.json** (`audits/lambda112-bytes-sc1-census/`):
   28 per-net records; bytes_SC1 min/median/max = 85/141/180;
   bytes_region = 304/656/904; bytes_mom = 25/28/33; the FING-SC1
   serialization convention (ser1/ser2) pinned from the λ112 report
   §"THE SERIALIZATION CONVENTION" + the script (ser1/ser2/fmt_frac
   copied verbatim; two-serializer agreement asserted per net).
6. **λ126 records** (`audits/lambda126-canon-eval/`): the crossover
   law (ops_SC1 ≈ 4 + 7·supp − line-sharing discounts; supp\* ≈ 2.9 at
   w=2; ops_D = 7w+10 = 24; the supp=0 ⟹ 4 dead-floor identity; the
   C1–C4 counting conventions; report §3/§7.3). `sc1_machinery.py`
   (λ126's Phase-A module: the λ112 SC1 builder copied verbatim with
   declared adaptations; importable — loads only the guarded exp-028
   run_fc1 loader at module level) is IMPORTED as the builder;
   `engine2.py`'s `e2_eval_sc1` shape is copied for the L3 grid
   evaluator.
7. **λ109 results.json** (`audits/lambda109-gauge-orbit-atlas/`): 91
   pairs; 70 stored chains (b/a param tuples per step); fk_rep/fk_vs
   recomputed columns; E3/l78 equality 91/91.
8. **λ117 results.json** (`audits/lambda117-wall-repositioning/`):
   connectivity extension 37@C / 77@2 (no step-level edits stored —
   the §4.4 rider); the degenerate-7 cohort datum.
9. **λ78 ground truth**: l78-fg-p1-verify-results.json (91 pairs / 12
   groups, arrangement-vertex-proven on [−2,2]²); the stream
   convention (lcg/make_net/net_n; frozen-sub seed 20261120, fresh
   seed 20261122, raw 1-based index) — copied VERBATIM per λ109's
   provenance chain (l78-fg-p1-verify2.py is NEVER imported; its
   module-level execution is the registered hazard).
10. **census-records.jsonl** (`audits/lambda105-census-base-rate/`) +
    **atlas-join.json** (`audits/lambda114-stratum-atlas/`): the
    strata (n_functional, flat_rich); atlas==census verified on all
    field-bearing rows.
11. **λ141 lane** (`audits/lambda141-kf-class-structure/`): report.md
    (read FIRST, per the firing prompt), kf_join.py (the column
    assembly pattern inherited), results-l141.json (the numbers my
    F2 battery must reproduce: 7,684/7,683 clean-scoped distinct,
    2,177/2,179 non-singleton, the 8981↔8244 DEG×LOW spanning class).
12. **exp-027 run_fd27.py**: the import-safe machinery entry (guarded
    at l.486, verified first-hand this lane) exposing rp + reps
    (reps.build / net_eval / tropics).
13. **probe_l92.py / l78-fg-p1-verify2.py: NEVER imported** (stateful
    module-level execution).

## 6. Cost budget + discipline

- **Cost:** ≤ 5 CPU-min (the register's ceiling). Phase 0 (substrate
  joins + F2 batteries): seconds. Phase 1 (corpus dedup table, both
  columns, strata, live-side): seconds. Phase 2 (79 member builds +
  SC1 solves + serializations + chain bytes + integrity battery):
  the only non-trivial leg — estimated 1–3 CPU-min (λ109's whole
  91-pair census incl. builds took 103 s; exp-039's per-net build
  ~0.3 s). Phase 3 (kill-bar grids): seconds. Phase 4 (R-EVAL
  composition): trivial. `nice 19`; **ps-audit BEFORE anything
  heavy** (the exp-043 heavy executor coexists per the minutes-scale
  policy — minutes ≤ 2 concurrent, this lane is the only minutes
  lane); single run, incremental commits.
- **Discipline:** targeted git adds only (git status before EVERY
  commit; untracked strays — verify-output.txt, the exp-043
  executor's outputs — are NOT mine); exact integer/Fraction
  arithmetic in every decision path; read-only EXCEPT
  audits/lambda142-cca-dedup/ + the CRITIC-PROTOCOL tail registration
  at close (the tail read first; own labels λ142/unit 158; the stale
  NEXT FREE marker NOT consumed — the λ107..λ136 bulk-backfill debt
  stays noted); push every commit (rejected push ⟹ fetch, re-verify,
  push again); never exit silently — a PARTIAL marker is committed
  honestly if blocked.

## 7. Novelty (the register's credits + the own-scan duty)

- **arXiv:2611.07233** was engaged FIRST-HAND at λ125's δ-facts layer
  (the orchestrator's full-text read, dated on the λ125 record +
  STATE l.691): per-checkpoint WITHIN-ORBIT representative search
  with classical gauge families; NO corpus-level f-identity dedup
  anywhere (its D.3 dedup is byte-level Rabin chunking across
  checkpoint versions). CCA's cross-net class-dedup axis stakes its
  novelty there — **"gauge freedom as a compression resource" is NOT
  claimed novel** (the register's binding rule); 2611.07233 is cited
  as the nearest work, its measured 23.4% within-orbit gain as the
  plausibility-strengthening datum.
- **The classical compression/dedup lineage gets standard credit:**
  Zou et al., VLDB 2022 (approximate LSH tensor-block dedup across
  models vs this exact function-identity join); Bryant 1986 (ROBDD
  shared strong-canonical form — the classical cross-function sharing
  analogue, no corpus-stratum join); Sun & Toneva, ICLR 2026 /
  arXiv:2603.30002 (estimated cross-net INTERPRETIVE equivalence —
  engaged first-hand at λ141's δ-facts layer: no exact class census,
  no storage/dedup claim — no counterpart to the CCA object).
  Scan-grade SCOPED-NOVEL at composition level stands per the
  register (λ125 row; trap HIGH was the register's own grade, since
  discharged by the mandatory first-hand 2611.07233 read).
- **Own-scan duty (binding):** before any FINDING-level prose, this
  lane runs its own scan for fresh adjacent works (cross-model
  storage dedup by exact functional identity; canonical-form sharing
  across network corpora). Any fresh hit is FLAGGED
  mandatory-first-hand-read and discharged BEFORE the FINDING layer
  (recorded as this lane's δ-facts note).

---

## 8. STATUS: SKELETON — no measurement performed, no class count or
## byte sum computed beyond the substrate-location pins of §5 (all
## first-hand, all verifiable from the frozen records).

*Next: the measurement script (exact arithmetic), the F2 batteries,
the corpus dedup table (both columns, strata, live-side), the chain
byte race, the kill-bar grids, the R-EVAL composition — appended as
dated results layers.*

---

## 9. RESULTS LAYER (dated 2026-11-22; measured 2026-11-21 late
## night — supersedes §8's skeleton status; all numbers below are
## FIRST-HAND from the single committed run, exact integer/Fraction
## arithmetic in every decision path; floats only where declared)

**Run provenance:** single run of `cca_dedup.py` (committed 97a44ed +
7e86d59, provenance headers in-file), `nice 19`, ps-audit first (the
exp-043 executor coexisted throughout, PID 48814; this lane remained
the only minutes-scale lane). **Cost: 8.0 s wall, 5.8 s CPU — ≪ the
5 CPU-min register ceiling.** Full log: `run-output-l142.txt`;
machine record: `results-l142.json`. Both files are the frozen run
artifacts, committed unmodified. The writer process was verified EXITED
before either file was read (self-catch #8 discipline).

### 9.0 Phase 0 — F2 batteries: ALL PASS (no substrate mismatch)

- Coverage: 9,613/9,613 strata joined; one-sided absences 0; census/atlas
  field mismatches 0/0/0. The 140 func-null skips are out of scope by
  construction (reported, not dropped).
- **(a) stored:** 9,860 survivors → distinct 7,930 ✓ (reg 7,930); top
  class 1,503, share exactly 1503/9860 ✓; H_func 11.529100862057753
  (reg 11.52910086205841, within 1e-9); ratio 0.8676512956287993 ✓;
  clean-scope distinct 7,684 ✓, H_func_clean 11.448044216987624 ✓.
- **(b) post-repair:** 9,581 stored + 279 repaired → distinct 7,923 ✓;
  H_func 11.527527862564416 ✓; ratio 0.8675329156211345 ✓; all 8
  registered mergers reproduce byte-identically ✓.
- **λ141 reproduction duty:** clean-scoped distinct (a) 7,684 / (b)
  7,683 ✓; non-singleton nets (a) 2,177 / (b) 2,179 ✓ — the λ141
  two-route-confirmed numbers reproduce exactly. F2 does not fire.
- SYS-4 stratum sizes: DEGENERATE 1,684 / LOW-WALL 3,186 / FLAT-RICH
  4,190 / GENERIC 553 (sum 9,613 ✓).

### 9.1 BAR-CCA-STORAGE — **FIRES both columns** (the byte table
### confirms the register's count prediction)

**Corpus, column (a) stored** (|L| = 9,613; classes 7,684; pointers
1,929; CCA = 7,684×141 + 1,929×8 = **1,098,876 B**):

| reading | exact | ≈ | ≤ 17/20? |
|---|---|---|---|
| **S1** (register-frozen: CCA / B_region, B_region = 9,613×656 = 6,306,128) | 274719/1576532 | 0.174255 | **YES — FIRES** |
| **S2** (dedup-isolating: CCA / B_SC1, B_SC1 = 9,613×141 = 1,355,433) | 366292/451811 | 0.810720 | **YES — FIRES** |
| count-only | 7684/9613 | 0.799334 | (20.07% count reduction) |

**Corpus, column (b) post-repair** (classes 7,683; pointers 1,930; CCA =
**1,098,743 B**): S1 ≈ 0.174234 **FIRES**; S2 ≈ 0.810621 **FIRES**;
count-only 7,683/9,613 (20.08% reduction). The register's own
prediction ("the 1,930 duplicates alone predict ≈ 19.6% count
reduction" — over the 9,860 survivors) is confirmed at the clean-list
scope: 1,929 (a) / 1,930 (b) duplicate slots, 20.07/20.08% of |L|.
**The two columns do not diverge on this bar (F3 does not fire); the
sole (a)/(b) difference is the registered spanning class (§9.3).**

**Break-even pointer costs (exact):** P* = 2,217 B vs B_region / **35 B
vs B_SC1** (identical under (b): 2,216 / 35). Sensitivity grid (S1/S2,
both fire at every P ∈ {0,4,8,16,32,64}; full table in the run log):
P=0 → 0.171808/0.799334; P=8 → 0.174255/0.810720; P=64 →
0.191385/0.890417. The +8-structural-overhead-per-class variant:
S1 0.184003 / S2 0.856072 — still fires both. **Convention-dependence
reported as data:** at bytes_SC1 = 85 the ratios drop to
0.106019/0.493253; at bytes_SC1 = 180 S1 still fires (0.221777) but
**S2 = 1.031812 does NOT** — the dedup-isolating firing is seed-size-
dependent (fires at the pinned median 141 and min 85, not at the max
180), exactly the residual the pre-committed P*/grid columns exist to
expose rather than resolve.

**Stratum decomposition (a)** (classes attributed per the pre-committed
smallest-net-id representative rule; stratum CCA sums to the corpus CCA
exactly: 1,098,876 ✓):

| stratum | n | classes | wholly-in | nonsing nets | CCA | S1 | S2 | P* reg / sc1 |
|---|---|---|---|---|---|---|---|---|
| DEGENERATE | 1,684 | 39 | 39 | 1,657 | 18,659 | 0.016890 | **0.078583** | 567 / 119 |
| LOW-WALL | 3,186 | 2,903 | 2,903 | 518 | 411,587 | 0.196930 | 0.916214 | 4,831 / −98 |
| FLAT-RICH | 4,190 | 4,189 | 4,189 | 2 | 590,657 | 0.214891 | 0.999775 | 1,745,695 / −88,478 |
| GENERIC | 553 | 553 | 553 | 0 | 77,973 | 0.214939 | 1.000000 | None / −1 |

Under (b) the table is identical except DEGENERATE (38 classes,
1,658 nonsing, CCA 18,526, S2 0.078023) and LOW-WALL (2,902 wholly-in,
519 nonsing) per the spanning class (§9.3); the stratum CCA sum is
again exact (1,098,743 ✓). (a)-column class stratum-uniformity:
**VERIFIED, 0 spanning classes** (the §4.1 amendment's first-hand
datum — region-key byte-identity did imply census-field identity on
all 7,684 (a)-classes).

**THE COMPOSITION ANSWER (i):** the corpus-total S2 win is **entirely
DEGENERATE** — S2 fires in DEGENERATE (0.0786, P* = 119 B) and in NO
live stratum (LOW-WALL 0.9162, FLAT-RICH 0.9998, GENERIC 1.0; negative
P* throughout). Pointer savings: 1,645/1,929 = 85.3% DEGENERATE, 283
LOW-WALL, 1 FLAT-RICH, 0 GENERIC (under (b): 1,646/1,930). Top classes
by size (1,503 / 34 / 30 / 20 / 20) are 100% DEGENERATE-profile.
**λ141's dead-stratum-artifact caveat is CONFIRMED as the dominant
composition, now at byte level.** The register-frozen S1 fires in every
stratum — but that reading conflates class dedup with λ112's
already-banked region-vs-SC1 encoding differential (the S1/S2 gap
within a stratum is pure encoding win, not dedup).

### 9.2 THE LIVE-SIDE ANSWER (ii) — **NO live-side dedup win exists,
at ANY pointer cost** (the primary registrable negative)

Live scope L_live = {n ∈ L : nf(n) ≥ 1} — 7,929 nets (LOW-WALL 3,186 +
FLAT-RICH 4,190 + GENERIC 553), 7,645 classes, 284 pointers; CCA =
1,080,217 B. **Identical under (a) and (b)** (the sole spanning class
touches the live side through its LOW-WALL representative 8244 and is
unchanged in count; net 8981 is DEGENERATE, outside L_live):

- **S1 (register-frozen): 1080217/5201424 ≈ 0.207677 — FIRES** (but
  this is the encoding differential, §9.1's caveat).
- **S2 (dedup-isolating): 1080217/1117989 ≈ 0.966214 — does NOT fire.**
- **P* vs B_SC1 = −450 bytes/pointer:** no non-negative pointer cost
  brings the live side under the bar; even FREE pointers (P=0) give
  0.964182 > 0.85 (count-only 7,645/7,929). The +8/class variant is
  worse (1.020920).
- Live classes by representative stratum: LOW-WALL 2,903 / FLAT-RICH
  4,189 / GENERIC 553 — with 284 pointers over 7,929 live nets, live
  classes are ~all singletons (λ141's 4,740/4,743 datum), so there is
  **no class-dedup mass to harvest on the live side at all**.

**Both answers (i) and (ii) are reported, neither merged:** the
register's corpus-total bar FIRES (both columns, both S1 and S2 at the
pinned median), but the decomposed reading shows the win is a
DEGENERATE-stratum artifact; on the live side the dedup-isolating bar
never fires at any pointer cost. CCA's storage claim is real but its
scope is the dead stratum.

### 9.3 The (b)-column spanning class (registered structure,
reproduced exactly)

Under (b) exactly **one** class spans strata: **{8244, 8981}** — net
8981 is one of the 32 sliver nets (DEGENERATE, nf=0), net 8244 is a
clean stored net (LOW-WALL, nf=2), 8981's repaired emission byte-equals
8244's stored key (λ141's registered merger, reproduced). Representative
= smallest id 8244 ⟹ the class's seed bytes attribute to LOW-WALL
(2,903 classes as under (a)); DEGENERATE drops to 38. This is the sole
in-scope (a)/(b) difference anywhere in the lane.

### 9.4 BAR-CCA-CHAIN-LOSE (R-BYTE) — **FIRES: the chains LOSE**
### (CCA's storage claim narrows to key-level dedup; the move chains
### are interpretability-only — a registered honest outcome)

Frozen set: the 70 λ109 stored chains (tiers 38@[−2,2]² / 31@C / 1@C′;
lengths 8–16, Σ 826 steps; 79 distinct members, 9 distinct reps).
Member side: 79 SC1 builds via the λ126-imported builder, two-serializer
agreement per net, fk cross-check **140/140** (70 chains × 2 endpoints).

- **PRIMARY (CH-MIN):** mean chain bytes = **599/5 ≈ 119.80 B** vs mean
  member SC1-form bytes = **1054/35 ≈ 30.11 B** → chains LOSE by ~4×.
  Per-member: chains leaner on **1/70**, ties 0/70, forms leaner 69/70.
- **nid-normalized reading (declared):** mean form 836/35 ≈ 23.89 B —
  the race STILL loses (119.80 > 23.89). **No split exists.** (The run
  log's line "[nid-normalized reading flips the verdict — reported as
  a split]" is SPURIOUS — a diagnostic-PRINT defect in the guard
  `mc > mf_nonid != (mc > mf)`, which Python parses as the chained
  comparison `(mc > mf_nonid) and (mf_nonid != (mc > mf))`; the second
  clause compares a Fraction to a bool and is vacuously true. Both
  orderings lose; the authoritative machine record `results-l142.json`
  carries the single unambiguous verdict. Registered here dated
  2026-11-22; the committed executor is deliberately left untouched so
  script and frozen output stay in provenance sync. No bar logic was
  ever touched.)
- **Sensitivities (all LOSE):** CH-TAG mean 12869/70 ≈ 183.84 B;
  CH-FULLJSON upper bound 7619/7 ≈ 1,088.43 B; C-tier-31 subset
  4147/31 ≈ 133.77 vs 729/31 ≈ 23.52 B; **integrity-clean-69 subset
  (pair 16 excluded, reported not dropped): 8252/69 ≈ 119.59 vs
  693/23 ≈ 30.13 B.** The race's verdict is invariant across every
  pre-committed encoding, tier, and integrity cut.
- **The register's per-rational guess was HIGH:** changed-entry
  str(Fraction) bytes over all 70 chains — n = 2,410 entries,
  min/mean/max = 1 / 1.509 / 4 B (register guessed "~3–6 bytes/rational").
- Certified-sample CCA descriptive: Σ 9 seed forms 279 B + Σ 70 chains
  8,386 B = 8,665 B vs Σ 79 direct member forms 2,387 B — the
  seed+chains encoding loses ~3.6× on the certified sample too.

### 9.5 BAR-CCA-EVAL (the kill-bar) — **CLEAN: does NOT fire**
### (the candidate survives)

Pre-committed grid G = 17×17 = 289 exact rational points on [−2,2]²;
the shared seed (one build per distinct rep, 9 seeds) vs **every**
member's own machinery forward pass: **140 member checks × 289 points
= 40,460 exact Fraction comparisons, 0 divergences.** Shared-seed
evaluation integrity is 100% on all 70 certified pairs (both
endpoints). Endpoint integrity 140/140; the fk cross-check 140/140
with the fs-891 rider correctly asserted (§9.7). **The kill-bar does
not fire; the dedup scheme's evaluation is exact.**

### 9.6 R-EVAL — the eval-chain accounting (composition datum)

Per-seed structural op counts (λ126's frozen C1–C4 table, implemented
verbatim; ops_D = 7w+10 = 24 uniformly at w=2):

| seed | ops_SC1 | supp | vs 24 |
|---|---|---|---|
| fs-7 / fs-137 / fs-197 / fs-940 | 4 | 0 | WIN 6× |
| fs-181 / fs-380 / fs-542 / fs-1223 | 11 | 1 | WIN |
| fs-372 | 26 | 3 | **LOSE** |

The supp=0 → 4 dead-floor identity (λ126's registered anchor) is
**asserted and PASSES on all 4 supp=0 seeds**; fs-372 at supp=3 losing
26-vs-24 is exactly λ126's crossover law (supp* ≈ 2.9: mixed at 3–4).
**Composition:** every DEGENERATE class (39 under (a), 38 under (b)) is
constant-on-box ⟹ shared eval = 4 ops vs per-net 24 — a **6× exact
per-query win**; live classes (7,645, ~all singletons) have no sharing
to amortize and sit in λ126's mixed-to-losing regime. **The
shared-structure eval win and the storage-dedup win coincide exactly
on the DEGENERATE stratum** (λ141: 100% of big-class mass) — the
registrable composition statement, scoped to this ensemble.

### 9.7 Cross-instrument registrations (two; both latent for the
### shared-member claim, which stands on λ78 + λ109-E3 + this lane's
### L3 grid)

1. **fs-891 stale fk column (dated-rider event, fired exactly once):**
   λ109 pair 44's vs-side is one of the 247 sweep-corrupt nets; λ109's
   PRE-SWEEP fk column carries the old STORED defective key `c094495d…`
   there, while this lane's rebuild byte-equals the λ97 REPAIRED key
   `9daeede3…` (three independent routes agree: sweep rebuild + λ97
   repair + this lane). The cross-check asserts BOTH sides of the
   event; pair 44 stays valid for the race/kill-bar (its f-equality is
   λ78 arrangement-vertex-proven on the nets, never key-based).
2. **λ109 pair-16 junction defect (fs-197 → fs-1222):** step 7→8 of
   the stored chain is NOT param-continuous — step 7 ends at the
   all-zero constant-2 net, step 8 starts from a different state;
   the two are f-equal only on the ground-truth box [−2,2]² (0/289
   grid mismatches) but NOT on the certified box (M_rep = 15/4:
   217 mismatches); the stored chain (11 steps) also fails to
   reproduce λ109's own tier-C registration (chain_len 12). Recorded
   as a cross-instrument STORED-DATA defect per the λ115
   merge_intervals precedent; per the dated §4.4 amendment this is
   NOT a register-F1 kill (endpoint/fk batteries pass 140/140), and
   the race is reported both ways (70 primary / 69 clean — §9.4).

### 9.8 Novelty δ-facts note (own-scan duty, discharged BEFORE this
### results layer)

Own scan for fresh adjacent works (cross-model storage dedup by exact
functional identity; canonical-form sharing across network corpora),
dated 2026-11-22: **no fresh hits.** Nearest re-checked first-hand:
arXiv:2604.16426 (activation-region similarity — interpretive, no
exact class census, no storage claim). The λ125 δ-facts layer's
engagements (arXiv:2611.07233 within-orbit representative search;
Zou et al. VLDB 2022; Bryant 1986; Sun & Toneva ICLR 2026) carry
unchanged; scan-grade SCOPED-NOVEL at composition level stands per the
register.

### 9.9 Verdict summary (all first-hand, exact; PROVISIONAL /
### CANDIDATE until the orchestrator's adjudication)

| bar | verdict | the numbers |
|---|---|---|
| BAR-CCA-STORAGE | **FIRES** (corpus-total, both columns) | (a) S1 0.174255, S2 0.810720; (b) S1 0.174234, S2 0.810621; P* = 35 B (S2, median model) |
| — decomposed (i) | win is **entirely DEGENERATE** | DEG S2 0.078583 (P* 119); LOW 0.916214, FLAT 0.999775, GEN 1.0 — none fire |
| — live side (ii) | **NO win at any pointer cost** | S2 0.966214; P* = −450; P=0 gives 0.964182 |
| BAR-CCA-CHAIN-LOSE | **FIRES** (chains lose ~4×) | 599/5 ≈ 119.80 vs 1054/35 ≈ 30.11 B; 1/70 chains leaner; every sensitivity loses |
| BAR-CCA-EVAL (kill) | **CLEAN — does NOT fire** | 0/40,460 exact divergences; endpoints 140/140; fk 140/140 |
| R-EVAL | eval win ≡ dedup stratum (DEGENERATE) | shared 4 vs 24 = 6× exact on 39/38 classes; fs-372 (supp 3) the sole measured loser, per λ126's crossover |

**Scope honesty:** every reading is clean-list-scoped on the frozen
10k ensemble, byte model = λ112 medians (P=8, seed 141 B) with the
full convention grid reported (§9.1) — the S2 firing is median-model-
dependent (fails at seed=180), the S1 firing is not; the chain race is
measured on the 70 λ109-stored chains only (the λ117 connectivity
extension remains a recorded rider, never byte-measured); the live-side
negative is the dedup-isolating reading (the register-frozen S1
"fires" there only via the banked encoding differential). F0/F1/F2/F3
all do not fire (exact arithmetic throughout; both columns reproduce
λ141; no bar divergence between columns). Two cross-instrument data
defects registered (§9.7); one own diagnostic-print defect registered
(§9.4). CCA's honest scope, measured: **key-level dedup on the dead
stratum, exact shared evaluation there, chains as interpretability
only — no live-side storage win.**

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — the both-ways verdict verified to the digit; the byte model's λ112 median pinning re-verified from the raw records; the honest composition REGISTERED (key-level dedup concentrated on the dead stratum; NO live-side win at any pointer cost; chains interpretability-only)

1. **The ratio arithmetic recomputed exactly** from the committed
   results JSON: S1 = 274,719/1,576,532 = 0.174255; S2 =
   366,292/451,811 = 0.810720 (column a; (b) consistent to 4
   decimals); the stratum decomposition DEG 397/5,052 = 0.078583 /
   LOW 411,587/449,226 = 0.91623 / FLAT-RICH 0.999775 / GENERIC
   1.0 — none but DEG fire; the live side 1,080,217/1,117,989 =
   0.966214 with P*_sc1 = −450 EXACT (re-solved: even free
   pointers give 0.9642 > 0.85 — live classes are ~all singletons);
   pointer mass DEG 1,645/1,929 = 85.3%; the register's ≈19.6%
   count prediction confirmed at 20.07/20.08% clean scope.
2. **The byte model's conventions re-verified from the raw λ112
   records**: bytes_SC1 min/median/max = 85/141/180 and bytes_region
   = 304/656/904 — exactly as pinned. The convention-dependence
   (S2 fires at 85/141 but not at 180; S1 fires at every pinned
   convention) is reported as data with the full sensitivity grid —
   the honest treatment.
3. **The race verified**: mean chain 599/5 = 119.80 B vs member
   form 1,054/35 = 30.11 B (non-id sensitivity 836/35 = 23.89);
   chains leaner on 1/70; every pre-committed sensitivity loses.
   The register's 3–6 B/rational guess corrected by measurement
   (mean 1.509, max 4) — recorded, not buried.
4. **The kill-bar verified CLEAN** (0/40,460 = 140×289; endpoints
   140/140; fk 140/140 with the fs-891 rider asserted BOTH sides).
   R-EVAL verified: 4 ops vs 24 = 6× on the DEG classes (supp=0→4
   anchor 4/4); fs-372 (supp=3) the sole measured loser, 26 vs 24
   — exactly λ126's crossover law.
5. **The lane's own catch of the spurious "split" print line
   ACCEPTED** — a print-guard chained-comparison quirk; both
   readings lose; the JSON carries the single verdict; the
   executor deliberately left untouched for provenance sync.
   Honest and correct.
6. **Both cross-instrument registrations ACCEPTED** (dated notes
   landed on the λ109 record): the fs-891 stale-fk column (λ109's
   pre-sweep column carries the old corrupt key; three routes now
   agree on the λ97 repaired key) and the pair-16 junction defect
   (the sole non-param-continuous junction among 70 chains;
   f-equal on [−2,2]² only; the stored 11-step chain vs tier-C
   chain_len 12) — per the λ115 merge_intervals precedent:
   latent, results standing, future consumers warned.

**REGISTERED READING (CANDIDATE-grade; the λ141 composition caveat
now CONFIRMED at byte level)**: BAR-CCA-STORAGE fires corpus-total
(both columns) — but the dedup-isolating win is ENTIRELY
DEGENERATE (DEG S2 0.0786 fires; LOW/FLAT-RICH/GENERIC none; 85.3%
of pointer savings DEG); there is NO live-side dedup win at ANY
pointer cost (P* = −450); BAR-CCA-CHAIN-LOSE fires ~4× (chains are
INTERPRETABILITY-ONLY — the register's own honest branch); the
kill-bar is clean and the shared-eval win (4 vs 24) coincides
exactly with the dedup win's stratum. CCA's measured reality on
this ensemble: key-level dedup concentrated on the dead stratum,
exact shared evaluation there, and no live-side storage win —
the scope narrows exactly as the λ133 register forecast.
