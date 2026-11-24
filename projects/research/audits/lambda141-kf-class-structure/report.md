# λ141 (unit 157) — C-5 CLASS-STRUCTURE (κ_f): the corpus f-class ↔ stratum join

**Lane:** λ141, unit 157, the C-5 lane from the λ133 wave-7 register
(λ133 register row C-5, `audits/lambda133-creative-candidates/report.md`
§C-5 + register table row; orchestrator adjudication: HOLD sweep-gated,
bars frozen at registration, read at firing).
**Status:** PROVISIONAL (§28 two-hands regime) until the orchestrator's
first-hand adjudication. CANDIDATE-grade language throughout.

**GATE — DISCHARGED, verified first-hand this lane (commit presence +
messages):** exp-039 integrity sweep LANDED (a16975f: 140 skips /
247 corrupt / 9,613 clean), λ97 R1+R3 repair ADJUDICATED ACCEPT
(bfefeda: affected set 279 = 247 ∪ 32 sliver, disjoint), λ140 second
hand ADJUDICATED ACCEPT (f8babd1: post-repair authoritative column
full-64 convention — distinct 7,923, 8 genuine cross-net key mergers
registered). The register's HOLD condition is satisfied; the frozen
bars are read NOW, at firing.

---

## 1. The object (λ133 register C-5, verbatim intent)

**κ_f := the join of the exp-039 func_key class structure with the
λ114 stratum classes and the λ131 wall-count key over the
clean-scoped corpus** — the per-net func_key (keys-fg-p1b.json)
joined to atlas-join strata + census n_functional, scoped to the
CLEAN LIST per the frozen riders. Claims: (i) an interpretability
INDEX — is the corpus's functional redundancy STRUCTURALLY ORGANIZED
(large f-classes concentrate in specific strata — degenerate,
low-wall, flat-rich) or UNIFORM (function-space redundancy
independent of parameter-side structure)? (ii) a composition datum
for CCA (λ125 C-2): if big classes concentrate in degenerate strata,
CCA's dedup win is largely a dead-stratum artifact and its honest
scope narrows; if classes span strata, the class atlas gains a
corpus-level organizing use the cost key could not deliver (κ_c's
class-only-0.4416, λ127 — the negative-results bar this lane must
clear or fail).

## 2. The frozen bars (transcribed VERBATIM from the register)

Register body (§C-5 item 3, `report.md` l.98):

> **Bars (frozen)**: BAR-STRUCTURED: the non-singleton fraction
> differs across strata by a declared exact margin (e.g. the
> degenerate/low-wall strata's non-singleton fraction ≥ 2× the
> fully-live generic's, with all exact counts reported) — the corpus
> redundancy is structurally organized; CCA's scope statement narrows
> honestly. BAR-UNIFORM: every stratum's non-singleton fraction lies
> within a declared ±20% band of the corpus mean — the redundancy is
> structure-independent (the class taxonomy carries NO corpus-level
> signal — a second honest negative for the stratum atlas,
> complementing κ_c's). Third branch: graded reporting, no
> elevation. Falsifiers: F1 the keys-file clean-list scope shifting
> materially under the sweep's corrupt findings (the DATED
> re-derivation rider — λ125 C-2's F2, inherited verbatim); F2 join
> coverage gaps reported (never silently dropped). **Cost: ≤ 2
> CPU-min.**

Register table row (l.110):

> BAR-STRUCTURED (≥ 2× non-singleton concentration, exact counts) /
> BAR-UNIFORM (±20% band); ≤ 2 CPU-min — pure joins

Registered headline numbers the STORED column must reproduce
(register l.96, l.110): **7,930 distinct keys / 9,860 survivors; top
class 1,503 = 15.24%; H(func)/H(par) = 0.868.** First-hand pin:
`results-fg-p1.json` top_func_share = 0.1524340770791075 = exactly
1503/9860 = 15.2434% (the registered "15.24%" is the truncation);
ratio_func_par = 0.8676512956287613 (rounds to 0.868); distinct_func
= 7,930; survivors = 9,860.

## 3. THE OPERATIONALIZATION (pre-committed BEFORE any join — the
## register's first duty; ALL readings pre-committed, none chosen
## silently after data)

### 3.1 Scope (the frozen riders)

- **Universe:** the frozen E-FD-027-d 10,000-net [2,2,2,1] ensemble
  (seed 20261120), net ids 1..10,000.
- **Survivors:** 9,860 nets with a stored func_key (the 140 skips
  carry `func: null` in keys-fg-p1b.json — verified first-hand:
  exactly 140 null records; all non-null func keys are full 64-hex,
  length check 9,860/9,860).
- **CLEAN LIST L (the join scope, the frozen rider reading):**
  L := survivors − sweep-corrupt = 9,860 − 247 = **9,613** nets.
  Verified first-hand this lane: the sweep's 247 corrupt ids are all
  survivors; the clean count is exactly 9,613. The built-vs-clean
  trap respected: clean = the SWEEP's list (integrity-sweep-results
  `corrupt` array), NEVER atlas `status`, NEVER detector-clean
  (8,821), NEVER census-complete (7,754).
- **Class structure per column (see §4):** classes = key-equality
  partition of L; `class_size(n)` := |{m ∈ L : key(m) = key(n)}|
  (clean-scoped sizes — the register's "scoped to the clean list").
- **Non-singleton net:** class_size(n) ≥ 2. **Big class:**
  clean-scoped class_size ≥ 10 (the register L2's own threshold:
  "big-class (size ≥ 10) stratum profiles").

### 3.2 The concentration statistic (declared exactly)

Per stratum s ⊆ L (each stratum system below defines its strata as
subsets of L):

- **NS(s)** := (# non-singleton nets in s) / |s| — an exact
  Fraction. The register's "non-singleton fraction".
- **NS_corpus** := (# non-singleton nets in L) / |L| — exact
  Fraction.
- **MCS(s)** := (Σ_{n∈s} class_size(n)) / |s| — mean clean-scoped
  class size of a net in s — exact Fraction.
- **BIG(s)** := (# nets in s with class_size ≥ 10) / |s| — exact
  Fraction (the big-class membership rate).
- Descriptive (floats allowed here, NOT in bar decisions): distinct
  classes touching s; classes wholly inside s; H(func | s) vs
  H(func) (register L2); per-class stratum profiles for the top 10
  classes by clean-scoped size.

### 3.3 Stratum systems (ALL pre-committed; every system measured,
### every bar read on every system, all reported)

- **SYS-1 (the λ131 wall-count key — PRIMARY):** one stratum per
  realized `n_functional` value (expected levels 0–8 per the frozen
  λ131 record's table; realized levels + exact counts pinned from
  the join at measurement). Source: census records
  `census.n_functional` (authoritative per the register; C-2/λ134
  has NOT fired — staggered behind this lane per STATE 85dc374 — so
  the census column is used directly, per the register's own
  fallback). Join integrity: atlas-join `n_functional` must equal
  census `n_functional` on all 10,000 rows (checked; any gap →
  reported, per the coverage duty).
- **SYS-2 (λ105 census-stratum booleans):** flat_rich
  (`census.flat_rich`), piece_merge (`census.piece_merge_net`),
  census-incomplete (`census.census_box_exceeds_certified`), each
  with its complement (6 sets; overlapping, not a partition — NS
  computed within set and complement, both reported).
- **SYS-3 (λ114 machinery-safety class):** atlas-join `M` ∈ {KINK,
  GLUE, P2A, P2B, DUP, CLEAN} — a true partition of all 10,000
  (parameter-side, box-free); scoped to L.
- **SYS-4 (the register's named composite groups — the
  BAR-STRUCTURED example's own terms; first-match-wins partition of
  L):**
  1. **DEGENERATE** := n_functional = 0 (the λ105/λ114
     no-functional-wall stratum — constant-on-box functions, the
     census's own "degenerate" stratum);
  2. **LOW-WALL** := n_functional ∈ {1, 2} (declared: the
     sub-generic functional-wall counts — below the generic
     full-count band; the low half of the realized level set 0–8);
  3. **FLAT-RICH** := n_functional ≥ 3 ∧ flat_rich;
  4. **GENERIC** (the "fully-live generic") := n_functional ≥ 3 ∧
     ¬flat_rich.
  All four exact counts reported; empty bands reported as empty,
  never silently dropped.

### 3.4 BAR-STRUCTURED — ALL pre-committed readings of "≥ 2×
### non-singleton concentration"

- **R1a (PRIMARY — the register body's own example reading):**
  NS(SYS-4: DEGENERATE ∪ LOW-WALL) ≥ 2 × NS(SYS-4: GENERIC), exact
  counts reported. Fires ⟹ the redundancy is structurally
  organized.
- **R1b (spread reading — "differs across strata by a declared
  exact margin"):** max_s NS(s) ≥ 2 × min_s NS(s) over SYS-1 levels
  with |s| ≥ 20 (the declared margin reading; tiny strata excluded
  by the declared min-size). Raw all-levels variant reported
  alongside; if only the raw variant fires (a tiny stratum drives
  it), that is reported, not promoted.
- **R1c (vs-corpus reading):** ∃ s ∈ {SYS-1 levels, |s| ≥ 20} ∪
  {SYS-3 classes, |s| ≥ 20} ∪ {SYS-2 sets, |s| ≥ 20}:
  NS(s) ≥ 2 × NS_corpus.
- **R2 (big-class enrichment reading — "large f-classes concentrate
  in specific strata", the per-class and aggregate enrichment):**
  ∃ s ∈ SYS-4 groups: BIG(s) ≥ 2 × BIG(L). Per-class enrichment
  profile reported for the top 10 clean-scoped classes: for class K
  and stratum s, share_K(s) := |K ∩ s| / |K| vs the corpus marginal
  |s|/|L|; classes with some SYS-4 stratum share ≥ 2× its corpus
  marginal are counted and listed (the declared per-class
  enrichment reading).

### 3.5 BAR-UNIFORM — ALL pre-committed readings of "±20% band of
### the corpus mean"

- **U1 (primary — every stratum, relative band):** ∀ SYS-1 levels s:
  (4/5)·NS_corpus ≤ NS(s) ≤ (6/5)·NS_corpus — exact Fraction
  arithmetic.
- **U2 (named groups):** the same band over the four SYS-4 groups.
- **U3 (tiny-strata sensitivity):** U1 restricted to SYS-1 levels
  with |s| ≥ 20.
- **U4 (absolute-band alternative reading of "±20%"):** ∀ SYS-1
  levels s: |NS(s) − NS_corpus| ≤ 1/5 (20 percentage points).
- **U-M3 (SYS-3 variant):** the U1 band over the six SYS-3 classes
  (tiny classes flagged, not hidden).

### 3.6 The verdict rule (pre-committed)

Per column: **STRUCTURED iff R1a fires** (the register's example
reading; R1a and U2 are mutually exclusive — a 2× ratio cannot fit
inside a ±20% band, whose max internal ratio is 1.5). **UNIFORM iff
U1 ∧ U2 both hold** (and R1a does not — automatic). Otherwise:
**THIRD BRANCH** (graded reporting, no elevation — the register's
own third branch). Every other reading's verdict reported with
exact counts under both columns; divergences between readings are
reported as splits, never resolved silently (F3).

## 4. The two-column duty (binding; the register's headline numbers
## are PRE-REPAIR)

- **(a) STORED column (the frozen-at-registration reading):** key
  k_a(n) := keys-fg-p1b.json `func`, clean-list-scoped. SUBSTRATE
  CHECK (F2, must pass before the join is trusted): over ALL 9,860
  survivors with stored keys — distinct == 7,930; top class ==
  1,503 with share exactly 1503/9860; recomputed H_func/H_par ==
  0.8676512956287613 to float tolerance 1e-9 (the registered
  value; entropy floats live ONLY in this substrate-verification
  step and in §3.2 descriptives — never in a bar decision path).
  Failure ⟹ STOP: substrate mismatch, not a finding.
- **(b) POST-REPAIR column (the authoritative datum going forward):
  clean-list-scoped, the 32 sliver keys corrected.** k_b(n) := the
  repaired emission (battery-r1r3-cohort-results.json
  `sliver_corrupt[i].func`) for the 32 sliver nets, the stored key
  otherwise. Byte-exact assembly check (binding): every sliver
  entry's `stored` == the keys-file `func` for that net (verified
  TRUE first-hand at skeleton time for all 32; re-verified in the
  measurement script); repaired keys are full 64-hex; the 32 are
  all in L (sweep-blind: verified ⊆ clean) and disjoint from the
  247 corrupt. The 247 corrupt nets are OUTSIDE L, so within the
  clean scope ONLY the 32 sliver replacements differ between (a)
  and (b).
- **(b)-full SUBSTRATE CHECK:** the assembled post-repair FULL
  survivor column (9,581 stored + 279 repaired = 247 `gcorrupt` + 32
  `sliver_corrupt` emissions) must reproduce the registered
  post-repair numbers: distinct == 7,923; H_func ==
  11.527527862565071; ratio == 0.8675329156210965 (float tolerance
  1e-9); and the 8 registered cross-net mergers (357↔1410, 458↔224,
  2228↔6017, 2307↔{3420,8425}, 3092↔4981, 6616↔{3048,5791},
  8128↔7646, 8981↔8244) must appear as byte-identical key
  equalities. Failure ⟹ STOP, record.
- **The 8 mergers as descriptive input to the join (registered
  corpus datum, exp-039 README dated erratum):** each merger pair's
  clean-scope membership is computed and its effect on the
  clean-scoped class structure under (a) and (b) is reported
  (which mergers are IN-scope pairs — both nets ∈ L — and which
  are censored by the clean scope).
- **Both bar verdicts reported. If (a) and (b) diverge on the bar:
  F3 — report the split with exact counts; (a) carries the
  registered bar (frozen reading), (b) is the authoritative datum
  going forward.**

## 5. Substrates + conventions pinned FIRST-HAND (all located; F0
## does not fire)

1. **keys-fg-p1b.json**
   (`audits/scratch-l87/replaytree/experiments/exp-039-fg1-entropy-headroom/`):
   list of 10,000 records `{n, par, func, struct}`; 140 `func:
   null` (the skips — sample n=113); all 9,860 non-null func keys
   are FULL 64-hex (the λ140 lesson pinned: length checked from the
   raw file, 9,860/9,860).
2. **integrity-sweep-results.json** (`audits/scratch-l92/`):
   par_match 10,000; func_match 9,860; n_skips 140; n_corrupt 247
   (ids in `corrupt`); n_clean 9,613; registered H/entropy fields
   (with-corrupt 11.52910086205841 / 13.287712379549449 /
   0.8676512956287613; clean 11.448044216985602 / 13.230771018439848
   / 0.865259039025795; distinct_func_clean 7,684).
3. **battery-r1r3-cohort-results.json**
   (`experiments/exp-018-exact-rep-efficiency/`): `sliver_corrupt`
   (32 entries `{n, func (repaired 64-hex), stored (64-hex), W,
   pieces, evidence}`), `gcorrupt` (247, same shape), `g140` (140),
   `gnoreg_matched` 9,581. Verified first-hand: every `stored` in
   both lists byte-matches the keys file; the 32 sliver ids are
   exactly the README's list; sliver ⊆ clean, disjoint from
   corrupt.
4. **atlas-join.json** (`audits/lambda114-stratum-atlas/`): 10,000
   rows `{net, M, T, L1, codes, ..., flat_rich, piece_merge,
   n_walls, n_functional, ...}` — the λ114 stratum classes.
5. **census-records.jsonl**
   (`audits/lambda105-census-base-rate/`): per-net record with the
   census block (`n_functional`, `flat_rich`, `piece_merge_net`,
   `census_box_exceeds_certified`, ...), `par_key`, `params`,
   `status`, `stratum`. The λ105 conventions frozen.
6. **λ131 lane** (`audits/lambda131-kc-residual/`): the wall-count
   key is `n_functional` (R² 0.972808 alone; T×n_functional
   0.976026; realized levels 0–8 per its frozen table; the
   class-only-0.441579 negative datum is λ127's, carried in §1).
7. **λ114 report** (`audits/lambda114-stratum-atlas/report.md`):
   M-class taxonomy KINK/GLUE/P2A/P2B/DUP/CLEAN (first-match-wins
   partition, parameter-side box-free); census strata; the atlas
   conventions.
8. **exp-039 README** (same dir as (1)): the dated layers — sweep
   landing, λ97 repair, λ140 erratum (the post-repair column's
   registered numbers + the 8 mergers).
9. **probe_l92.py / l78-fg-p1-verify2.py: NEVER imported** (stateful
   module-level execution).

## 6. Falsifiers (pre-committed)

- **F0** substrate not locatable / convention not pinnable ⟹ STOP,
  record, report. [Skeleton status: all located + pinned — no
  fire.]
- **F1** any float in a decision path ⟹ KILL. All bar arithmetic in
  exact integer/Fraction. Floats appear ONLY in substrate
  verification (§4, tolerance 1e-9 against registered values) and
  descriptives (§3.2).
- **F2** reading (a) fails to reproduce the registered headline
  numbers (7,930 / top class 1,503 = 1503/9860 / ratio
  0.8676512956287613) ⟹ STOP, record — substrate mismatch, not a
  finding. Same for the (b)-full check (7,923 /
  11.527527862565071 / 0.8675329156210965 + the 8 mergers).
- **F3** the two column-readings diverge on the bar ⟹ report the
  split with exact counts — never resolve it silently.
- **F4** the operationalization turns out under-determined at
  measurement time ⟹ STOP, complete this skeleton, commit, THEN
  measure.
- **Coverage duty (register's F2, binding):** every join step's
  coverage reported — 9,613/9,613 strata joined; any gap reported,
  never silently dropped.

## 7. Cost budget + discipline

- **Cost:** ≤ 2 CPU-min (the register's ceiling) — pure in-process
  JSON joins over 10,000 records, seconds; `nice 19`; ps-audit
  before the run; coexists with λ135 + the exp-043 executor per the
  minutes-scale policy.
- **Discipline:** targeted git adds only (git status before every
  commit; untracked strays — verify-output.txt, λ135's files — are
  NOT mine); exact integer/Fraction arithmetic in every decision
  path; read-only EXCEPT this lane dir + the CRITIC-PROTOCOL tail
  registration at close; push every commit (rejected push ⟹ fetch,
  re-verify, push again); never exit silently — a PARTIAL marker is
  committed honestly if blocked. Labels: λ141/unit 157; the stale
  NEXT FREE marker debt is noted in the record — no stale marker
  consumed.

## 8. Novelty (scan-grade, non-load-bearing)

Register's three (cited all): (i) arXiv:2611.07233 (within-orbit
representative selection — ENGAGED FIRST-HAND by λ125's δ-facts
layer; the cross-net class axis is this object's own; the
distinction drawn there); (ii) Zou et al., VLDB 2022 (cross-model
tensor-block dedup — approximate, block-level vs this exact
function-identity join); (iii) Bryant 1986 (ROBDD shared canonical
form — the classical cross-function sharing analogue; no
corpus-stratum join). Verdict per the register: SCOPED-NOVEL at
composition level; trap LOW-MEDIUM.

**My own scan (this lane, before any FINDING-level prose) surfaced
one fresh adjacent work:** Sun & Toneva, "Tracking Equivalent
Mechanistic Interpretations Across Neural Networks", ICLR 2026 /
arXiv:2603.30002 — **FLAGGED mandatory-first-hand-read and
discharged BEFORE the results layer's FINDING prose** (engagement
recorded there as a δ-facts note).

---

## 9. STATUS: SKELETON — no join performed, no class-size or
## stratum statistic computed beyond the substrate-location pins of
## §5 (all first-hand, all verifiable from the frozen records).

*Next: the measurement script (exact arithmetic), the substrate
checks (F2), the join, both columns, both bar verdicts, the
stratum-concentration table, the 8-merger descriptive note, the
CCA composition datum — appended as dated results layers.*

---

## 10. RESULTS (dated 2026-11-22, first-hand execution; PROVISIONAL
## pending the second hand per the probe-grade rule)

Executor: `kf_join.py` (this dir; pure in-process joins, single
run, seconds of CPU, `nice 19`, coexisting with the exp-043 heavy
executor — ps-audited before the run). Artifacts:
`run-output-l141.txt` (verbatim), `results-l141.json` (all exact
statistics, Fractions as [num, den]).

### 10.0 δ-facts layer (the own-scan flag discharged BEFORE any
### FINDING-level prose)

The skeleton's own-scan flag: **Sun & Toneva, "Tracking Equivalent
Mechanistic Interpretations Across Neural Networks", ICLR 2026 /
arXiv:2603.30002** — engaged first-hand (abstract + framework +
case-study text via the arXiv HTML/PDF, this lane) BEFORE this
results prose. Their object: *interpretive equivalence* — whether
two models share a common mechanistic INTERPRETATION (a succinct
algorithmic-process description), WITHOUT producing the
interpretation, via an ESTIMATED algorithm (Congruity) with
necessary/sufficient conditions on representation similarity, on
Transformer models (toy n-Permutation + pretrained LMs). The
deltas from κ_f, registered: (i) theirs is an estimated pairwise
equivalence DECISION at the lossy-interpretation level; κ_f is an
EXACT byte-identity func_key class CENSUS over a frozen 10,000-net
corpus (the certified-box equality machinery, λ78's C2 caveat
carried: fk-classes refine true function classes — an upper bound
on true sharing); (ii) theirs has NO parameter-side stratum
taxonomy and NO corpus-level concentration statistic — the κ_f
join (does class structure respect the wall-count/census taxonomy?)
has no counterpart there; (iii) no composition claim for a
storage/dedup scheme. **No overlap with this lane's FINDING;
scoped-novel at composition level stands (scan-grade,
non-load-bearing).** The register's three (2611.07233 — engaged
first-hand by λ125's δ-facts layer, the within-orbit vs cross-net
distinction drawn there; Zou et al. VLDB 2022 — approximate
block-level tensor dedup vs this exact function-identity join;
Bryant 1986 — ROBDD shared canonical form, no corpus-stratum join)
remain the nearest three, cited per the register.

### 10.1 F2 substrate checks — BOTH PASS (no fire)

- **(a) stored column over all 9,860 survivors:** distinct =
  **7,930** ✓; top class = **1,503**, share = exactly **1503/9860
  = 0.1524340771** (registered 0.1524340770791075 = 15.24%) ✓;
  recomputed H_func = 11.529100862057753 / H_par =
  13.287712379548110 / ratio = **0.8676512956287993** — matches the
  registered 0.8676512956287613 to 4e-14 (summation order; well
  inside the declared 1e-9) ✓. Cross-check vs the sweep's
  registered clean numbers: clean-scoped distinct = **7,684** ✓,
  H_func_clean = 11.448044216987624 vs registered
  11.448044216985602 ✓.
- **(b) assembled post-repair full column (9,581 stored + 279
  repaired, byte-exact assembly: every one of the 279 emissions'
  `stored` field byte-matches the keys file):** distinct =
  **7,923** ✓; H_func = 11.527527862564416 (registered
  11.527527862565071) ✓; ratio = 0.8675329156211345 (registered
  0.8675329156210965) ✓; **all 8 registered mergers reproduce as
  byte-identical post-repair key equalities** ✓.
- **Join coverage:** atlas==census on every field-bearing row
  (n_functional / flat_rich / piece_merge: 0 mismatches each);
  9,613/9,613 clean nets carry all stratum fields; the 140
  atlas build-fail rows carry no census fields and are exactly the
  140 exp-039 skips — outside the join scope by construction
  (no func keys), reported not dropped; 0 one-sided absences.
- **Cost:** seconds of CPU (≪ the 2 CPU-min ceiling); one run; no
  heavy job launched.

### 10.2 The join (both columns, clean-scoped |L| = 9,613)

Per-column clean-scoped corpus numbers:

| quantity | (a) stored | (b) post-repair |
|---|---|---|
| distinct keys in scope | 7,684 | 7,683 |
| non-singleton nets | **2,177/9,613** = 0.226464 | **2,179/9,613** = 0.226672 |
| big-class (≥10) nets | 1,644/9,613 = 0.171018 | 1,644/9,613 (unchanged) |
| big classes | 7 (sizes 1503, 34, 30, 20, 20, 19, 18) | 7 (same) |
| top clean-scoped class | 1,503 | 1,503 |

**The stratum-concentration table (SYS-1 = n_functional levels;
identical stratum populations both columns; NS = non-singleton
fraction, exact Fraction; MCS = mean clean-scoped class size; BIG_n
= # nets in classes of size ≥ 10):**

| n_functional | n | NS (a) | NS (b) | MCS (a) | BIG_n |
|---|---|---|---|---|---|
| 0 | 1,684 | 1657/1684 = **0.98397** | 829/842 = **0.98456** | 1343.60 | 1,644 |
| 1 | 1,447 | 444/1447 = **0.30684** | 444/1447 | 1.41 | 0 |
| 2 | 1,739 | 2/47 = **0.04255** | 75/1739 = 0.04313 | 1.05 | 0 |
| 3 | 1,604 | 1/802 = **0.00125** | 1/802 | 1.0012 | 0 |
| 4 | 1,274 | **0** | 0 | 1.0 | 0 |
| 5 | 1,256 | **0** | 0 | 1.0 | 0 |
| 6 | 404 | **0** | 0 | 1.0 | 0 |
| 7 | 178 | **0** | 0 | 1.0 | 0 |
| 8 | 27 | **0** | 0 | 1.0 | 0 |

**SYS-4 (the register's named groups; first-match partition):**

| group | n | NS (a) | NS (b) | BIG_n |
|---|---|---|---|---|
| DEGENERATE (nf=0) | 1,684 | 1657/1684 = **0.98397** | 829/842 = 0.98456 | 1,644 |
| LOW-WALL (nf∈{1,2}) | 3,186 | 259/1593 = **0.16259** | 173/1062 = 0.16290 | 0 |
| FLAT-RICH (nf≥3 ∧ flat_rich) | 4,190 | 1/2095 = **0.00048** | 1/2095 | 0 |
| GENERIC (nf≥3 ∧ ¬flat_rich) | 553 | **0/553 = 0** | 0/553 | 0 |

SYS-3/SYS-2 NS (a) [→(b) where changed]: CLEAN 1968/8491
[1969/8491]; DUP 66/330; GLUE 13/88; KINK 55/514; P2A 6/22 [7/22];
P2B 69/168; census_incomplete 514/1236 [516/1236]; flat_rich
2/4190; piece_merge 2/4219; complements in run-output.

### 10.3 The bars (every pre-committed reading, both columns)

BAR-STRUCTURED:

- **R1a (PRIMARY): FIRES both columns** — NS(DEG∪LOW) = 2175/4870
  = 0.4466 (a) / 2177/4870 = 0.4470 (b) ≥ 2×NS(GENERIC) = 0.
  **Degenerate-comparator caveat (reported, not hidden):**
  NS(GENERIC) = 0 exactly, so the multiplicative bar is trivially
  cleared; the SUBSTANTIVE margins: NS(DEG)/NS(LOW) = **6.05×**
  (both nonzero), NS(DEG)/NS_corpus = **4.34×**, additive spread
  NS(DEG)−NS(GENERIC) = 0.984. No reading of the frozen text fails
  to fire: even the most conservative nonzero-vs-nonzero
  comparison clears 2× by 3×.
- **R1b: FIRES both columns** — max NS = NS(nf=0) = 0.984 vs min
  NS = 0 (levels 4–8); degenerate-min caveat reported (min = 0
  exactly; additive spread 0.984). Raw all-levels variant: same.
- **R1c: FIRES both columns** — nf=0 alone has NS ≥ 2× the corpus
  mean (0.984 ≥ 2×0.2265 = 0.4529); no other |s|≥20 stratum does
  (census_incomplete 0.416, P2B 0.411, ~flat_rich 0.401 all fall
  short of 2× = 0.4529) — reported exactly.
- **R2: FIRES both columns** — BIG(DEGENERATE) = 1644/1684 =
  411/421 = 0.9763 ≥ 2×BIG(corpus) = 2×0.1710 = 0.3420. **All 7
  big classes are 100% DEGENERATE** (share 1/1 vs corpus marginal
  1684/9613 = 0.175): per-class enrichment 7/7.

BAR-UNIFORM: **fails every reading, both columns, by wide margins**
— U1/U3: all nine levels out of the ±20% relative band
[0.1812, 0.2718] (nf=0 at 0.984; nf≥4 at exactly 0); U2: all four
SYS-4 groups out (0.984 / 0.163 / 0.00048 / 0 vs band); U4
(absolute 20pp): 7 of 9 levels out; U-M3: GLUE, KINK, P2A, P2B out
(CLEAN and DUP inside). Under U4, nf=1 (0.307) and nf=2 (0.0426)
sit inside the absolute band — reported, not promoted.

**VERDICT (pre-committed rule, both columns): BAR-STRUCTURED —
STRUCTURED.** No F3 split: the two column-readings AGREE on the
verdict; they differ by exactly one in-scope class event (§10.4).
The frozen reading (a) carries the registered bar; the corrected
reading (b) is the authoritative datum going forward — and they
land identically.

### 10.4 The 8-merger descriptive note (registered corpus datum,
### carried as descriptive input)

Of the 8 registered cross-net byte-identical key mergers, **7 are
censored by the clean scope** (their repaired nets — 357, 458,
2228, 2307, 3092, 6616, 8128 — are sweep-corrupt, outside L; the
partner sides 1410, 224, 6017, {3420, 8425}, 4981, {3048, 5791},
7646 are all in L but their merger counterpart is absent). **The
sole in-scope merger: 8981 ↔ 8244** — net 8981 is one of the 32
sliver nets (in L, sweep-blind), net 8244 is a clean stored net
(nf=2, LOW-WALL); under (a) their keys differ (class sizes 1, 1);
under (b) 8981's repaired emission is byte-identical to 8244's
stored key — a genuine 2-class **spanning DEGENERATE (8981, nf=0)
and LOW-WALL (8244, nf=2)**. This is the only one of the 32 sliver
replacements that changes any in-scope class size (1→2 for both
nets); it accounts for the full (a)→(b) delta: distinct 7,684 →
7,683, non-singleton nets 2,177 → 2,179 (both nets flip), DEG and
LOW each +1 non-singleton net. The giant class (1,503) is untouched
by the repair — no corrupt or sliver net belongs to it (it is
entirely clean under (a), and the registered full-column top class
1,503 equals the clean-scoped top class).

### 10.5 FINDING (CANDIDATE-grade, §28; both claims of the
### register's object)

**(i) The interpretability INDEX: the corpus's functional
redundancy is STRUCTURALLY ORGANIZED — and the organizing variable
is the wall-count key, at maximum sharpness.** The non-singleton
fraction is a monotone cliff in n_functional: 0.984 (nf=0) → 0.307
(nf=1) → 0.043 (nf=2) → 0.0012 (nf=3) → exactly 0 (nf≥4; 3,139
nets with ZERO cross-net function-identity sharing). The 4,743
fully-live nets (nf≥3, 49.3% of the clean corpus) carry 3
non-singleton nets among them (2 in FLAT-RICH — one 2-class —
and 1 at nf=3); the GENERIC stratum is functionally injective in
practice (0/553). **Every one of the 7 big classes — including
the 1,503-net degenerate atom of exp-039 P-C — lives entirely
inside the DEGENERATE stratum.** The exp-039 README's P-C
hypothesis ("dead-value/collapsed nets concentrate on few simple
functions") is confirmed at the stratum level and gains a precise
address: the top class is 100% no-functional-wall (constant-on-box)
nets. Descriptive: H(func | SYS-4) = 9.7206 bits vs H(func) =
11.4480 — the four-group taxonomy buys ≈ 1.73 bits of conditional
structure; H(func | DEGENERATE) = 0.9019 bits (the degenerate
stratum's internal function distribution is nearly concentrated
on its few atoms).

**(ii) The composition datum for CCA (λ125 C-2): CCA's dedup win
is a dead-stratum + low-wall artifact, and its honest scope
narrows exactly as the register's BAR-STRUCTURED branch
forecasts.** Of the 2,177 non-singleton nets (column (a)), 1,657
(76.1%) are DEGENERATE, 518 (23.8%) LOW-WALL, 2 FLAT-RICH, 0
GENERIC; of the 1,644 big-class nets, 100% are DEGENERATE (5.7×
their 17.5% corpus share). Per-class storage (CCA's seed-per-class
scheme) therefore buys essentially nothing on the live corpus: a
live net's function key is unique with probability 4,740/4,743
≈ 0.99937. BUT the register's complementary branch also lands:
the class atlas (func_key classes) DOES deliver a corpus-level
organizing use the cost key could not measure — not by organizing
the live strata, but by *localizing* the redundancy precisely: the
function-side redundancy of this universe is a property of its
degenerate stratum, and the wall-count key n_functional (λ131's
own finding on the cost side: cost information is nearly all in
the wall count) is even sharper on the function side, where it
separates a 98.4%-redundancy stratum from five exact-zero strata.
κ_c's class-only-0.4416 negative (λ127) is cleared in the
structured direction: the stratum taxonomy organizes the corpus's
function structure, with the T-class coding (SYS-3) strictly
weaker than the wall-count key (SYS-3 spread 0.107–0.411, an order
of magnitude short of SYS-1's 0 → 0.984).

**Honest caveats (binding):** (1) the multiplicative 2× bars are
degenerate at both ends (comparators exactly 0) — reported as
such; the verdict rests on the nonzero-vs-nonzero margins (6.05×,
4.34×, 5.7×) and the exact-zero strata, not on the trivial
multiplications. (2) The func_key class structure refines true
function classes (λ78 C2: equal-key ⟹ equal-function holds;
equal-function ⟹ equal-key does not) — so the measured redundancy
is a LOWER bound on true function-identity redundancy: the
exact-zero live strata are exact zeros of fk-sharing, and true
function sharing there can only be LARGER (the degenerate
concentration is certified sound by region soundness; the live-side
uniqueness is if anything understated). (3) Small-strata
volatility across columns (P2A 22 nets: 6→7 non-singleton) is
reported and does not touch any |s|≥100 reading. (4) CANDIDATE-grade
per the small-n discipline: all numbers exact and reproducible
from the committed artifacts; the interpretive claims are scoped
to THIS ensemble ([2,2,2,1], small-integer, seed 20261120) per the
D018 scope discipline.

**Falsifier dispositions: F0 no (all substrates pinned first-hand,
§5); F1 clean (every bar decision exact-Fraction; floats only in
§10.1 verification + declared descriptives); F2 both substrate
batteries PASS (§10.1); F3 no split (both columns STRUCTURED,
§10.3); F4 one edge surfaced and resolved by declared rule
(R1a/R1b degenerate comparators — the committed inequalities are
well-defined without division; the degenerate readings reported
with caveats, never silently resolved); coverage duty clean
(§10.1).**

*Status: this results layer is the lane's deliverable for
orchestrator adjudication. PORTFOLIO/STATE effects (D-number
registration, the CCA scope note, the atlas-use datum) are left to
the orchestrator per the wave-7 division.*

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — the core finding recomputed EXACTLY on the orchestrator's independent join route; both F2 batteries two-route-confirmed; BAR-STRUCTURED registered FIRED with the honest degenerate-comparator reading

1. **The cliff recomputed exactly (column a, clean-scoped, the
   orchestrator's own join from the raw substrates)**: non-singleton
   fraction by n_functional bucket = **0.9840 (nf=0, 1,684 nets) /
   0.3068 (nf=1) / 0.0426 (nf=2) / 0.0012 (nf=3) / EXACTLY 0 (nf≥4,
   3,139 nets)** — every digit as registered. Stratum table:
   DEGENERATE 1,657/1,684; LOW-WALL 518/3,186; FLAT-RICH 2/4,190;
   GENERIC 0/553 — all as registered.
2. **The big-class concentration verified**: the top-7 classes
   (1,503 + 34 + 30 + 20 + 20 + 19 + 18) are 100% DEGENERATE on my
   recomputation — the 1,503-net degenerate atom included; the
   next classes down are LOW-WALL size-4s. The margins recompute:
   DEG/LOW 0.984/0.1626 = 6.05×; DEG/corpus 0.984/0.2265 = 4.34×;
   big-class enrichment 100%/17.5% = 5.7×; non-singleton mass DEG
   1,657/2,177 = 76.1% + LOW 518/2,177 = 23.8% — the CCA
   composition datum verified exactly.
3. **Both F2 batteries two-route-confirmed**: the stored-column
   headline (7,930 distinct / 1,503 / ratio 0.8676512956287613) and
   the post-repair numbers (7,923 / 11.527528 / 0.867533) are the
   orchestrator's OWN registered computations from bfefeda/f8babd1
   — λ141 reproduced both from the raw files. The 8 registered
   mergers' byte-identity: confirmed by the orchestrator at f8babd1
   (two pairs rebuilt first-hand by λ140).
4. **The 8981↔8244 merger strata verified**: DEGENERATE ×
   LOW-WALL (nf=0 × nf=2) exactly as registered; both singletons
   under (a) — the (a)→(b) delta (7,684→7,683 distinct; 2,177→2,179
   non-singleton) is consistent with a single class merger plus
   sliver-key splits.
5. **The honest degenerate-comparator caveat ACCEPTED as
   load-bearing honesty, not a defect**: GENERIC's non-singleton
   count is exactly 0, so the frozen "≥ 2×" multiplicative reading
   against it is degenerate — the verdict properly rests on the
   nonzero margins (6.05×, 4.34×, 5.7×) and the exact-zero
   strata. The 2,177 non-singleton count and the 0.2265 corpus
   baseline both verified.
6. **The Sun & Toneva (2603.30002) δ-facts layer ACCEPTED**: a
   real first-hand engagement — their object (estimated
   interpretive-equivalence decisions via Congruity on
   Transformers) is precisely delimited from κ_f's exact
   byte-identity class census + stratum join; no counterpart
   there. §29 satisfied: the register's three credits + this
   fresh engagement.

**REGISTERED READING (CANDIDATE-grade, both caveats binding)**:
BAR-STRUCTURED FIRES at every pre-committed reading, both columns
— the corpus's functional redundancy is STRUCTURALLY ORGANIZED by
the parameter-side wall-count taxonomy: a monotone cliff in
n_functional (98.4% sharing at nf=0 falling to EXACTLY ZERO at
nf≥4), all big-class mass 100% inside the DEGENERATE stratum.
(i) INTERPRETABILITY INDEX: n_functional localizes the
function-side redundancy — the atlas gains the corpus-level
organizing use κ_c's class-only-0.4416 measured it could not
deliver (the T-class coding is strictly weaker). (ii) CCA
COMPOSITION DATUM: the dedup win is a dead-stratum + low-wall
artifact (76.1% + 23.8% of non-singleton mass; 100% of big-class
mass) — CCA's honest scope narrows exactly as the λ133 register
forecast. CAVEATS: fk-classes refine true function classes (an
upper bound on live-side sharing — λ78's C2 caveat carried); the
multiplicative bars are degenerate against the exact-zero
comparators and the verdict rests on the nonzero margins + exact
zeros.

---

## ORCHESTRATOR DATED AUDIT LAYER (2026-11-22, night) — the 8 registered
## cross-net mergers VERIFIED on the ORCHESTRATOR'S OWN ROUTE (the missing
## third hand; closes the standing audit item)

The 8 merger groups ([357,1410], [458,224], [2228,6017], [2307,3420,8425],
[3092,4981], [6616,3048,5791], [8128,7646], [8981,8244]; 18 nets) were
previously verified only by lanes (λ140's catch + two pair rebuilds; λ141's
F2 column check; λ142's consumption). The orchestrator has now recomputed
them INDEPENDENTLY from parameters: fresh LCG regeneration of all 18 nets
(seed 20261120, x ← (1664525·x+1013904223) mod 2³², v = F(draw mod 5 − 2),
order W1,b1,W2,b2,outw — the emission pinned verbatim from
exp-039/fg_p1b_struct_entropy.py l.52–105) + the λ97-REPAIRED machinery
(experiments/exp-018-exact-rep-efficiency/reps.py, the post-repair dated
layer; func_key = sha256(json.dumps(reps.build(net)["region"],
sort_keys=True, default=str))): **all 18 recomputed keys match the
post-repair column byte-for-byte** (including the 8 members among the 279
repaired: 357, 458, 2228, 2307, 3092, 6616, 8128 gcorrupt + 8981 sliver —
the repaired machinery reproduces the battery's repaired keys exactly from
parameters), and **all 8 groups are byte-identical on this route**. The
merger datum now has three agreeing hands: λ140 (catch), λ141 (column),
orchestrator (parameter-side recompute). The λ141/λ142/C-Δ consumptions
stand on verified ground.
