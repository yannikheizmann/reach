# λ206 (unit 222) — W15-G EQ-TERM DISCIPLINE TABLE lane: attribute the
# λ192 eq-term share (75.05%) across the frozen build disciplines — the
# per-discipline share table + the discipline-invariance test

- **Status**: PREREGISTRATION SKELETON — committed FIRST per the
  write-first mandate, BEFORE any implementation, scan discharge, or
  registered run, and PUSHED before any measurement. The bars below are
  the wave-15 register's, transcribed VERBATIM (audits/
  lambda197-wave15-register/report.md §2 "W15-G" l.262–287 + the
  governing DATED AMENDMENT 0d3fe4b §A5/S10 l.442 + the two DATED
  RENUMBERING AMENDMENTS l.458–489); frozen at THIS commit, never
  shopped, never re-worded. The discipline-set pin (§3), the
  convention statement (§3.1) and the conv-B realizability resolution
  (§3.4) are THIS lane's L0 freeze duty (the amendment's "PINNED AT
  FREEZE from the λ192 artifact" clause), frozen HERE before any
  registered arithmetic.
- **Composed (clock-read, the timestamp-erratum binding rule)**: `date`
  at compose time returned "Sun Nov 22 08:22:34 CET 2026" — copied
  verbatim.
- **Fired**: 2026-11-22 by the orchestrator per the amended register §2
  W15-G + §3's disposition ("FIRE AS SLOTS FREE: … W15-G") + the
  orchestrator's ~08:2x window ("both minutes slots free — W15-F
  (λ205/221) + W15-G (λ206/222) fire now"). **Label: λ206 / unit 222**
  (unit = λ+16: 206+16=222 ✓). ALL THREE label sets carried per the
  renumbering amendments' both-label-sets rule: the register §3
  original label **λ204/220** (superseded), the first renumbering's
  **λ205/221** (superseded — now W15-F's held label), the SECOND
  renumbering amendment's **λ206/222** (GOVERNS). Results PROVISIONAL
  (§28 two-hands) until the orchestrator's first-hand adjudication.
- **RACE GUARD (binding; the tail read FIRST-HAND at this lane's
  opening)**: the CRITIC-PROTOCOL tail at the opening reads
  **NEXT FREE: λ205 / unit 221 — the held label of the IN-FLIGHT W15-F
  REALIZATION-EXTENDED lane** (per pre-assignment; its files NEVER
  opened by this lane — status via the ledger tail + git log + git
  status only). This lane's pre-assigned label is **λ206/222**
  (RENUMBERING AMENDMENT 2 governs). The close branches FROZEN HERE:
  **(a)** if at close the tail reads NEXT FREE: λ206/222 (W15-F closed
  first), this lane's ONE dated CRITIC-PROTOCOL amendment consumes
  λ206/222 normally and advances the marker to NEXT FREE: λ207/223
  (207+16=223 ✓ — W15-X's renumbered-2 label, HOLD-CONDITIONAL on this
  lane's invariance outcome per the register); **(b)** if the tail
  still reads NEXT FREE: λ205/221 (W15-F in flight), this lane's ONE
  dated amendment consumes **λ206/222** WITH a dated interleaving note
  stating λ205/221 is concurrently held by the in-flight W15-F per
  pre-assignment (queue order preserved; never overwrite; never consume
  λ205/221 itself), the marker advancing to λ207/223; **(c)** any other
  reading: the discrepancy recorded as a dated note and the
  pre-assigned label λ206/222 used. The tail is RE-READ immediately
  before EVERY commit (the race guard held throughout).
- **Mode**: minutes-class compute lane. **Cost ceiling ≤ 5 CPU-min
  all-in (the register's own line), nice 19, single foreground process
  per stage, `__main__`-guarded** — and per the firing prompt: mostly
  artifact-reads + exact rational recompute. NO machinery import at
  all (the λ183 no-re-run limit: pure JSON + Fractions; not even the
  λ173/λ192/λ175 machinery is imported — every number is read from the
  frozen machine records).
- **Coexisting lanes / exclusions (binding)**: audits/lambda204-* (the
  W15-F lane's directory, IN FLIGHT) NEVER opened, read, staged, or
  mentioned as evidence — status checked at the ledger tail + git log
  + working-tree status ONLY. `experiments/exp-045-*/` (H009, the live
  heavy run) and every other experiments/ directory NEVER touched
  (read-only process-table check only). The untracked
  `verify-output.txt` at repo root NEVER staged. Other lanes' untracked
  wrapper-rerun/ artifacts NEVER staged. `probe_pair87.py` /
  `l78-fg-p1-verify.py` / `l78-fg-p1-verify2.py` NEVER imported
  (asserted at run end). Closed lanes (λ173/λ175/λ192 et al.)
  READ-ONLY for substrate joins, never written, never staged. Targeted
  git adds ONLY, never `git add -A`.

## 0. The record read FIRST-HAND (done before this skeleton; every
## grounding number re-verified at its machine record or source this
## session)

1. **The wave-15 register §2 W15-G IN FULL** (l.262–287: the object
   VERBATIM, the bars FROZEN, the structural-cap pre-check, the
   falsifiers, the LOW-MED trap) + §3's disposition + §A5/S10 (the
   discipline-set amendment — GOVERNS) + the DATED RENUMBERING
   AMENDMENTS 1 and 2 (l.458–489 — the label set that governs) + the
   adjudication layer. Read at the register file, in full.
2. **λ192 (ADJUDICATED ACCEPT, the wave-14 close; df18003)** — report
   IN FULL (skeleton §3 pin 6 = the census op-attribution rule;
   §12.3 the census headline; the adjudication layer) + the machine
   record results-l192.json (sha256
   42a0772b733c494e1efea1332a3adbfa99210cc200da6e17896e93a494eda0a7,
   re-verified on disk this session): per net
   `atlas.census.walk` {per_wall, prefix_total, count_share{
   residual_eq, residual_kink, residual_exc, l1, other}, len_share},
   `atlas.census.glue` {enum_ops, sum_enum, remainder,
   remainder_attr, class_totals over {residual_eq, residual_kink,
   l1_eq, l1_kink, other_eq, other_kink}, merge_record_class_counts},
   `atlas.census.headline` per net, and
   `aggregates.atlas.census_cohort` {walk_count_share_totals,
   glue_class_totals, headline: walk_glue_mul_add_cmp_total_exact
   "258596", residual_eq_subdivision_only_share_exact
   "6848641430963/9125221865760", residual_kink_extent_share_exact
   "2726993/50127840", div_total_never_folded "726"} — THE pinned
   artifact this lane reads. The executor source read at
   `atlas_census_walk` / `atlas_census_glue` (l.984–1150): the walk
   layer = prefix runs of the pinned walk_cells_173 with SITE deltas,
   per-wall class attribution, residual walls split by site-class
   COUNT shares (f_eq/f_kink/f_exc); the glue layer = per-ADJACENT-pair
   `_shared_segment` SITE-delta enumeration attributed to the pair
   class + the merge-machinery remainder (glue_site − sum_enum)
   attributed by the λ173 FULL-GA merge records' class count-shares to
   the *_eq targets.
3. **THE λ192 CONVENTION FACTS re-derived first-hand at the record
   (the convention-identity guards, frozen here)**:
   - (i) The walk layer's attributed total = Σ_c count_share[c] per
     net (mul/add/cmp/div) — the per-wall insertion deltas — which
     EXCLUDES the k=0 empty-prefix baseline run's ops (cohort: 216
     'add' ops; per net prefix_total.add − Σ_c count_share.add).
     The census headline's walk side = the attributed sums (the
     record's own convention).
   - (ii) The glue layer's attributed total = Σ_c class_totals[c] =
     sum_enum + remainder-attribution = glue_site on every net WITH ≥ 1
     merge record; on recordless-merge nets (merge_record_class_counts
     all-zero) the unattributed remainder (glue_site − sum_enum) is
     EXCLUDED by the record's own convention (measured: fold-a0-s0,
     77 cmp — a zero-line, zero-merge net). The census headline's
     glue side = the attributed sums. NO cell in this lane uses
     prefix_total or raw glue_site as a denominator — every
     denominator is the attributed class-sum (the record's own
     headline convention, byte-identical in frame).
   - (iii) div is co-reported NEVER folded (the λ192 pin; div cohort
     total 726, fractional walk shares e.g. residual_eq 7043/21).
4. **λ175 (ADJUDICATED)** — the conv-A/conv-B op-convention pin, read
   IN FULL at report §5/§F1 + the record (results-l175.json sha256
   5e6f96c0d67d48501a743c789e3e4ac2ccffc68e2b95c18356e701ba1967e59d):
   **conv-A** (composite/pipeline; λ171's convention; PRIMARY) = the
   glue phase over the WALKED cells (glue 32,564 on rand02; cohort
   phase total 433,143; site cohort 123,400); **conv-B** (the λ158
   CENSUS convention; co-reported) = the glue phase re-run over the
   census window's input reconstruction — cells135 (l.697:
   "convention-B input: cells135") — cohort total 838,898, site_new
   cohort 123,257; the census (merge SET) ORDER-ROBUST under both
   conventions (byte-identical per net), the op counts order-dependent
   (rand02 site 9,077 vs 9,071). Both conventions' per-net columns
   exist ONLY on the 28 primaries (results-l175.json / λ171) — the
   28-primary cohort, NOT the λ192 trained 24.
5. **λ171 (ADJUDICATED)** — THE six pipeline phases, read at the
   machine record (results-l171.json sha256
   60598af10fab83657ca1c8a0e99e5e87ec3cbd931b87bef68a51c94b22d405fe):
   `l2.pipeline_table.per_phase_cohort_totals` = {assembly 205,978
   (asm′ = asm_glu_prime_total per net), d2_gens 72,077, walk 62,836,
   pieces 5,594, glue 433,143, verify 211,477} — six phases, the
   28-primaries cohort (P 991,105). The λ183 framing (the six-phase
   columns' own lane) read at its §1.1.
6. **λ173 (ADJUDICATED)** — the trained-cohort record
   (results-l173.json sha256
   fec36207df87061097168d60bcef358bc34739f5d2a2e38304eeb1acb3baa57):
   per net `walk_site`/`glue_site` (the SITE columns the λ192 census
   byte-asserted against — this lane re-asserts them as F1), the census
   block, and the trained-cohort identification: walk_cells_173 = the
   λ157/λ158 WALK phase's trained realization; glue_cells_173 (the
   λ158 GA merge machinery) = the GLUE phase's trained realization;
   the trained pipeline runs walk → fit → glue (λ192 executor
   l.1622–1634 read at source).
7. **λ169 (memo-build)** — the memo-vs-verbatim axis read at its
   directory listing + register context: a DIFFERENT OBJECT (the
   repeat-attempt memoization of the merge loop), OUT OF SCOPE per the
   amendment's own clause; stated here, never re-litigated.
8. **The CRITIC-PROTOCOL tail FIRST-HAND at the opening** (the race
   guard, above): NEXT FREE λ205/221 (W15-F held, in flight).

## 1. THE OBJECT (register §2 W15-G item 1, VERBATIM binding)

> Attribute the λ192 eq-term share (75.05% =
> 6848641430963/9125221865760) across the frozen build disciplines —
> build a per-discipline share table and test whether the share is
> discipline-invariant within the frozen build.

## 2. THE BARS (register, FROZEN VERBATIM both-way; never shopped,
## never re-worded)

> **Bars (FROZEN; the [DRAFT-PROPOSAL] spread CONFIRMED at freeze):**
> Recompute the reference share on the λ192 artifact by **exact
> rational arithmetic: must reproduce 6848641430963/9125221865760
> exactly** (any divergence falsifies the measurement or the pin).
> Per-discipline shares s(d) with the SAME numerator/denominator
> convention (convention identity is binding). **Spread Δ = max − min
> against Δ ≤ 10 pp:** Δ ≤ 10 pp ⇒ the discipline-invariant reading
> stands; Δ > 10 pp ⇒ discipline-specific (a real finding either way —
> the falsifiable claims are exact reproduction + convention identity;
> the spread resolves the question).

> **STRUCTURAL-CAP PRE-CHECK (frozen):** shares ∈ [0%, 100%]
> structurally; the discipline set is finite and small; the exact
> reproduction target is the adjudicated value itself (reachable by
> recompute; failure informative, not unreachable). **PASSES.**
> **Falsifiers:** rational reproduction fails; convention drift; table
> incomplete (any frozen discipline unmeasured); run > 5 CPU-min.
> **Trap: LOW-MED** — eq-term definition drift is the main risk; the
> exact rational pair is the guard.

**The A6 template line (BINDING, the register's amendment §A6 — added
to the frozen pre-check and answered at §4 below):** "the clause's
statistic is PRODUCIBLE by the declared probe at the declared
size/ceiling, and each conjunct's cell set is NONEMPTY ON THE PINNED
ARTIFACT."

## 3. THE PINNED DISCIPLINE SET (the A5/S10 amendment's L0 freeze
## duty, executed HERE; per-element provenance)

**The amendment's binding text (register l.442, VERBATIM):** "the
discipline set is PINNED AT FREEZE from the λ192 artifact as: **walk
vs glue; the six pipeline phases; the conv-A/conv-B op conventions
(λ175's pin)** — all INSIDE the walk+glue base (the share's base
stated on every table cell; the segment classes exist only inside
walk+glue); memo-vs-verbatim (λ169) OUT of scope as a different
object."

### 3.1 THE SHARE CONVENTION (BINDING — convention identity; frozen
### here before any registered arithmetic)

For every discipline d of the pinned set:

**s(d) := N(d) / D(d)** where
- **N(d)** = the eq-term (subdivision-only, `residual_eq`-class)
  mul+add+cmp ops attributed inside d — exact Fractions read from the
  λ192 record's own attribution columns (the walk layer's
  `count_share.residual_eq`; the glue layer's
  `class_totals.residual_eq`); div NEVER folded (co-reported
  separately, the λ192 pin);
- **D(d)** = the attributed mul+add+cmp ops inside d — the record's
  own class-sum convention (§0.3(i)/(ii): Σ_c count_share / Σ_c
  class_totals; the k=0 walk baseline and the recordless-merge glue
  remainder excluded BY THE RECORD'S OWN convention).

This is the SAME numerator/denominator convention under which the
reference share is defined (the λ192 headline: eq-attributed ops over
the attributed walk+glue mul+add+cmp total 258,596), so the pooled
cell s(walk+glue) IS the reference share and every s(d) is its
within-discipline analogue — the convention-identity clause satisfied
by construction, machine-asserted per cell. **The share's base stated
on every table cell** (the amendment's parenthetical): every cell
carries (a) its within-discipline base D(d) — the PRIMARY reading,
comparable to the 75.05% reference — and (b) the whole-base
attribution N(d)/258,596 as the co-reported decomposition column
(the cells' whole-base eq attributions sum to the reference share
across the six pipeline phases and across walk+glue — a
machine-asserted completeness check, never shopped as the primary).

### 3.2 THE PINNED SET (9 point-valued cells + 1 pinned N/A cell;
### each element's provenance)

**AXIS 1 — walk vs glue (the λ192 census's own two construction
layers; the register's "walk vs glue"):**
- **s(walk)** — N = Σ_nets walk count_share residual_eq (mul+add+cmp);
  D = Σ_nets Σ_c walk count_share (mul+add+cmp). Provenance:
  results-l192.json per-net atlas.census.walk; the λ157/λ158 walk
  phase's trained realization (walk_cells_173), byte-asserted vs
  results-l173.json walk_site (re-asserted at F1).
- **s(glue)** — N = Σ_nets glue class_totals residual_eq; D = Σ_nets
  Σ_c glue class_totals. Provenance: per-net atlas.census.glue; the
  λ158 GA glue phase's trained realization (glue_cells_173),
  byte-asserted vs results-l173.json glue_site (re-asserted at F1).

**AXIS 2 — the six pipeline phases (λ171's six-phase pipeline: asm′ /
d2_gens / walk / pieces / glue / verify; provenance:
results-l171.json per_phase_cohort_totals + phases_measured +
asm_glu_prime_total, the λ183 §1.1 reading), ALL INSIDE the walk+glue
base per the amendment (the segment classes exist only inside
walk+glue):**
- **s(walk-phase) = s(walk)** and **s(glue-phase) = s(glue)** — the
  census's walk/glue layers ARE the pipeline's walk/glue phases on
  the trained cohort (the identification stated, §0.6).
- **s(assembly) = s(d2_gens) = s(pieces) = s(verify) = 0 — the
  measured structural zero, denominator-robust**: the eq-term
  numerator inside each of these phases is EXACTLY 0 on every reading
  (the eq-term/kink-extent segment classes are DEFINED only on the
  walk+glue construction stages' segments — the amendment's own
  parenthetical; no segment-class attribution exists for these
  phases' ops anywhere in the λ192 artifact); a zero numerator yields
  s = 0 under EVERY positive denominator, so the cell VALUE is
  measured (0 exact) even though the phase-total denominator is
  N/A-on-the-pinned-artifact (the six-phase per-net columns exist
  only on the 28-primaries λ171 record — a DIFFERENT cohort; the
  λ192 §2.1 N/A-on-this-cohort idiom; the λ171 totals
  {205,978 / 72,077 / 5,594 / 211,477} co-reported CONTEXT-ONLY,
  never a denominator — a 28-primary denominator on a trained-cohort
  share would be convention drift, banned).

**AXIS 3 — the conv-A/conv-B op conventions (λ175's pin; provenance:
results-l175.json + the λ175 report's convention definitions,
§0.4):**
- **s(conv-A)** — the share under the composite/pipeline op convention
  (λ175's PRIMARY, λ171's convention): the λ192 census's counting
  route IS conv-A (glue over the walked→fitted cells; SITE counters
  byte-asserted vs λ173 = the trained realization of the composite
  convention; the walk side likewise). s(conv-A) = the reference
  recompute (the pooled cell).
- **s(conv-B)** — the share under the λ158 CENSUS convention (glue
  re-run over the census window's input reconstruction — cells135).
  **REALIZABILITY RESOLUTION FROZEN HERE (the honest discharge, never
  silent): conv-B is NOT realizable on the pinned artifact** — the
  census-window input reconstruction is a λ158-side machinery whose
  trained-cohort port does not exist in any frozen record, and
  building it would be an unregistered machinery extension
  (forbidden: the λ192 precedent + the register's artifact-read cost
  class) while re-ordering the fitted cells under an invented order
  would be convention drift (the very falsifier this bar names). The
  cell is therefore DELIVERED AS THE FROZEN N/A-PLUS-FACTS cell: point
  value N/A-on-the-pinned-artifact; the λ175-pinned adjudicated facts
  carried ON the cell (conv-B re-counts the GLUE phase ONLY, walk
  untouched; the merge census ORDER-ROBUST under the two conventions
  — same merge SET — so the eq-term attribution STRUCTURE is
  convention-stable while numerator and denominator both move
  order-dependently; the 28-primaries site-class deltas: conv-A
  123,400 vs conv-B 123,257, −0.116%; the cnt-class totals 433,143
  vs 838,898), all 28-primary figures CONTEXT-ONLY (never transferred
  to the trained cohort — the λ173 scope rule). The cell contributes
  NO point value to Δ (stated here, by design — not discovered
  post-hoc); the realizability gap is recorded as a dated defect note
  at the results layer and in this lane's ledger amendment (the
  amendment's discipline-set element measured TO the pinned artifact's
  admission, never silently dropped).

**OUT OF scope (the amendment's own clause): memo-vs-verbatim (λ169)
— a different object (the repeat-attempt memoization axis); no cell,
never re-litigated.**

### 3.3 The registered per-discipline table (the deliverable's shape,
### frozen)

One row per pinned cell: discipline | N(d) exact | D(d) exact |
s(d) exact Fraction | s(d) pp (6 d.p.) | the base stated (within-D
+ whole-base co-column). Plus: the per-net s(walk)/s(glue) columns
(24 each, the ranges reported); the kink-extent co-report per
discipline (the same table computed on the residual_kink numerator —
the λ192 census's second headline, 2726993/50127840, co-reported
never shopped); the div co-report per discipline (never folded);
the whole-base completeness identity (Σ over the six phases'
whole-base eq shares == the reference share, machine-asserted).

### 3.4 The Δ spread + both-way resolution (frozen reading)

**Δ = max − min over the frozen table's point-valued cells** (the
9 cells of §3.2; the conv-B N/A cell excluded BY the freeze, §3.2
axis 3 — stated here, never shopped). **Δ ≤ 10 pp ⇒ the
discipline-invariant reading stands; Δ > 10 pp ⇒
discipline-specific.** Co-reported (convention-data, both recorded):
**Δ_inner** = max − min over the within-walk+glue cells only
(s(walk), s(glue), s(conv-A)) — the spread under the reading that
excludes the structural-zero phase cells; BOTH spreads reported; the
frozen Δ (the full table) GOVERNS the verdict. The λ187
no-general-statement rider binds every phrasing.

## 4. THE A6 STRUCTURAL-CAP PRE-CHECK (the frozen pre-check + the
## amendment's A6 line, answered HERE at freeze)

- **shares ∈ [0%, 100%] structurally**: N(d) ≥ 0 and N(d) ≤ D(d) per
  cell (the residual_eq attribution is a sub-attribution of each
  layer's class totals; machine-asserted per net per class). ✓
- **the discipline set is finite and small**: 9 point-valued cells +
  1 pinned N/A cell, §3.2. ✓
- **the exact reproduction target is the adjudicated value itself
  (reachable by recompute; failure informative, not unreachable)**:
  every input of the recompute is a committed field of the pinned
  record (per-net count_share/class_totals/headline + the
  census_cohort block); the recompute is exact-Fraction reads +
  sums. ✓
- **A6: the clause's statistic is PRODUCIBLE by the declared probe at
  the declared size/ceiling**: the probe = pure record analysis over
  the pinned JSONs at exact Fractions (the λ183 precedent: seconds,
  ≪ the 5 CPU-min ceiling). ✓
- **A6: each conjunct's cell set is NONEMPTY ON THE PINNED ARTIFACT**:
  the walk/glue cells' source columns exist per net 24/24 (verified
  first-hand this session: count_share 5 classes × 4 ops; class_totals
  6 classes × 4 ops; per-net headline present); the conv-A cell IS
  the pinned reference; the four phase cells' data = the base's op
  inventory (the census attributes ALL 258,596 attributed base ops to
  walk/glue — machine-asserted at the probe: Σ over all classes ==
  the base total), so the phases' measured share of the base is 0
  (a measured cell, not a vacuous one); the conv-B cell = the frozen
  N/A-plus-facts cell (§3.2 axis 3 — the ONE cell whose point value
  is not producible on the pinned artifact, resolved AT FREEZE by the
  realizability statement, never discovered post-hoc). ✓ PASSES.

## 5. The operationalization + the controls (binding, both-way)

- **F1 (substrate + record-consistency; KILL on divergence; all legs
  BEFORE any share arithmetic)**: (a) the four substrate sha-pins
  asserted at load (results-l192.json 42a0772b…; results-l173.json
  fec36207…; results-l175.json 5e6f96c0…; results-l171.json
  60598af1…); (b) per-net walk_site/glue_site byte-asserted vs
  results-l173.json (the λ192 census's own byte-asserts re-verified);
  (c) the record-identity re-derivations: per net Σ_c count_share
  (each op) == prefix_total − k0_baseline (the k=0 baseline = the
  per-net prefix_total − Σ_c count_share, itself re-summed); per net
  Σ_c class_totals == glue_site on merge-record-bearing nets and ==
  glue_site − remainder on recordless nets (the §0.3(ii) convention,
  the divergence class named); (d) the per-net headline recomputed
  from the per-net attribution columns == the record's per-net
  headline (byte, string compare); (e) the cohort
  census_cohort block re-summed from the per-net columns == the
  record's block (byte).
- **F2 (THE FALSIFIABLE CORE — the exact rational reproduction)**:
  the reference share recomputed as N/D with N = Σ_nets (walk
  count_share residual_eq + glue class_totals residual_eq) over
  mul+add+cmp, D = Σ_nets (Σ_c walk count_share + Σ_c glue
  class_totals) over mul+add+cmp: **D must equal 258,596 EXACTLY and
  N/D must equal 6848641430963/9125221865760 EXACTLY** (Fraction
  equality + reduced-string equality). Any divergence = the
  falsifier fires (the measurement or the pin falsified) — recorded
  never silently absorbed.
- **F3 (the discipline table + Δ)**: every cell computed per §3.1's
  convention with its base stated; the per-cell convention identity
  machine-asserted (same columns, same op set, same class-sum
  frame); the whole-base completeness identity asserted (Σ six-phase
  whole-base eq shares == the reference share); Δ computed exactly
  (Fraction max − min) + in pp; both-way resolution read VERBATIM on
  the frozen Δ; Δ_inner co-reported.
- **MACHINE WRAPPER VERDICT REQUIRED (the l178/λ192 idiom)**: snapshot
  results-l206.json (sha256 recorded) → a fresh nice-19 re-run of the
  probe into a SEPARATE path (the registered record NEVER overwritten;
  the sha equality IS the restore verification) → byte-compare
  (timing-class-only normalization: the record carries NO timing
  fields — cost isolated in l206-cost.json, structural isolation) →
  the registered record re-hashed byte-unchanged → the machine verdict
  fields in l206-wrapper.json.
- **Exact Fractions only** in every count, share, and verdict path;
  floats ONLY in display/pp co-reads (the λ170 §11.7 rule: pp figures
  derived from the exact Fractions, never the reverse).

## 6. Machinery provenance (declared BEFORE the run)

The probe `l206_eqterm_discipline_table.py` is a PURE RECORD-ANALYSIS
script (the λ183 no-re-run limit): JSON loads + exact-Fraction
arithmetic only; NO machinery import at all (not even λ173/λ192
machinery); no cell is computed from anything but the four pinned
records' committed fields; the λ175/λ171 numbers enter ONLY as the
pinned-facts/context blocks named in §3.2. `probe_pair87.py` /
`l78-fg-p1-verify*.py` NEVER imported (asserted at run end). No
closed-lane file is written or staged.

## 7. THE PLAN + honest pre-analysis (documentary; the bars still read
## VERBATIM BOTH WAYS after measuring — never a prediction that binds)

- **L0 (seconds)**: sha-pins asserted; the F1 legs; the record-identity
  re-derivations.
- **L1 (the registered run)**: F2 + F3 + the table + the Δ + the
  cost ledger → results-l206.json (+ l206-cost.json).
- **L2**: the dated results layer (the report's §RESULTS); the
  wrapper; the STATE tail; the ONE dated CRITIC-PROTOCOL amendment
  (the frozen race-guard branches of the header).
- **Grounding disclosure (honest, the λ183 precedent)**: first-hand
  grounding re-sums were executed at THIS skeleton from the pinned
  record to verify the recompute route (the reproduction PRE-VERIFIED
  exact: N = 6848641430963/35287560, D = 258,596, N/D ==
  6848641430963/9125221865760 EXACTLY at the grounding read; the
  walk/glue convention facts of §0.3 found there — the k=0 baseline
  216 add ops cohort-wide and fold-a0-s0's 77 recordless cmp ops —
  both recorded as convention discoveries, never silently absorbed).
  The REGISTERED run re-executes every step after this commit; the
  bars are read on the registered outputs only.
- **Documentary expectation, never binding**: the grounding re-sums
  suggest s(walk) ≈ 43.9%, s(glue) ≈ 85.6% (a glue-concentrated
  attribution), hence Δ ≈ 85.6 pp and Δ_inner ≈ 41.7 pp — both
  readings would resolve DISCIPLINE-SPECIFIC; the eq-term share is a
  walk+glue-internal, stage-skewed phenomenon, not a
  pipeline-uniform constant. The registered run decides; both ways
  registrable per the frozen bar.

## 8. Hygiene + riders (frozen)

Single process per stage, nice 19, `__main__`-guarded; targeted git
adds ONLY; push after every commit; on .git/index.lock wait+retry.
The never-touch list: experiments/ (exp-045 PID 55101 ALIVE —
read-only process-table checks only); the in-flight W15-F lane's
files (audits/lambda204-* as named by the pre-assignment; status at
the tail + git only); verify-output.txt (untracked, NEVER staged);
other lanes' untracked wrapper-rerun/ artifacts (NEVER staged).
**RIDERS carried on every restatement (binding)**: identity-grade ≠
cost-grade (λ190 — all shares here are COST-grade op-count shares,
never structural-identity claims); f226537 never-structural-identity
(byte-identity claims against pinned files only; byte-distinct-
under-a-convention the strongest claim anywhere); the λ187
no-general-statement scope rider (cohort-scoped, pinned-artifact-
scoped; no corpus claim); the λ192 riders: the eq-term 75.05% /
kink-extent 5.44% census restated with its own frame (this lane's
object), pays on all 19 structurally-possible nets on the op axis,
the 20/28 clause unreachable — cap 19, the SC1-exclusion rider on
byte restatements (λ185: bytes_SC1 line-set-determined — no byte
restatement made anywhere in this lane); **per-discipline counts
only — no pooling ACROSS disciplines without adjudication** (the
pooled cell is the register's own pinned reference object, restated
as the conv-A cell; NO new cross-discipline pooled cell is created
anywhere).

## 9. The ledger + STATE handling (frozen)

At close: re-read the ledger tail FIRST-HAND immediately before the
commit (the race guard — re-read before EVERY commit this lane). The
tail at this skeleton: **NEXT FREE: λ205/221 — W15-F's held label
(in flight)**; this lane's pre-assigned label λ206/222; the frozen
close branches (a)/(b)/(c) at the header. This lane consumes
**λ206/222 ONLY** → **NEXT FREE: λ207/223** (207+16=223 ✓ — W15-X's
renumbered-2 label, HOLD-CONDITIONAL on this lane's invariance
outcome per the register's §2 W15-X; if Δ > 10 pp the invariance
gate FAILS and W15-X does not fire — recorded at the results layer
and the ledger note, never silently decided either way). STATE.md: a
dated lane-close tail entry; commit messages carry the result claims;
everything pushed. ALL RESULTS PROVISIONAL §28 — the orchestrator
adjudicates first-hand from the machine records.

## 10. RESULTS LAYER

**Dated (clock-read, the timestamp-erratum binding rule): `date` at
compose time returned "Sun Nov 22 08:25:18 CET 2026" — copied
verbatim.** Registered record: results-l206.json (sha256
962100c773e9f25cc95b16a8c9894da59b8d46babb6b3547422653bf3d755c8a);
cost ledger l206-cost.json (sha256
f0972e5df193e6da1d73fbfda018c1e0147b89225f5564f96f1ac9dffa0263d7);
wrapper verdict l206-wrapper.json (this commit). Chain: skeleton
97c32dc → registered run 9b7c197 → THIS dated results layer. The
race-guard tail RE-READ immediately before this commit: **UNCHANGED at
NEXT FREE: λ205/221 (W15-F in flight; its files never opened)** —
the skeleton's frozen close branch **(b)** thereby LIVE at this close
(the ONE dated amendment consumes λ206/222 WITH the dated interleaving
note; λ205/221 never consumed here; the marker advances to λ207/223
per the frozen branch text, § header). ALL PROVISIONAL §28.

### 10.1 The bars, read VERBATIM both ways on the registered outputs

> Recompute the reference share on the λ192 artifact by **exact
> rational arithmetic: must reproduce 6848641430963/9125221865760
> exactly** — **REPRODUCED-EXACT** (F2 below: N/D ==
> 6848641430963/9125221865760 EXACTLY, Fraction equality + reduced-
> string equality; D = 258,596 exact; the divergence falsifier did
> NOT fire). Per-discipline shares s(d) with the SAME
> numerator/denominator convention — **convention identity
> ASSERTED-PER-CELL** (machine-checked: same columns, same mul+add+cmp
> op set, same record-own class-sum frame; div never folded).
> Spread Δ = max − min against Δ ≤ 10 pp: **Δ =
> 64855289533/75772977588 ≈ 85.5916 pp > 10 pp ⇒ DISCIPLINE-
> SPECIFIC** (a real finding either way — the falsifiable claims
> (exact reproduction + convention identity) BOTH held; the spread
> resolves the question the negative way).**

The falsifiers: rational reproduction FAILS — did not fire;
convention drift — did not fire; table incomplete — did not fire
(9/9 point cells + the pinned N/A-plus-facts conv-B cell delivered,
table_complete true); run > 5 CPU-min — did not fire (0.026396 CPU-s =
0.009% of ceiling). The LOW-MED trap (eq-term definition drift): the
exact rational pair held as the guard — the reference reproduction is
exact and every cell is the same convention frame.

### 10.2 F1 — substrate + record consistency (ALL LEGS CLEAN; the KILL
### never fired on the registered path)

(a) The four substrate sha-pins asserted at load (results-l192.json
42a0772b…; results-l173.json fec36207…**1**bcef — see the dated
correction note §10.8; results-l175.json 5e6f96c0…; results-l171.json
60598af1…). (b) per-net walk_site/glue_site byte-asserted vs
results-l173.json **24/24 + 24/24**. (c) the record-identity
re-derivations: per net Σ_c count_share == prefix_total − k0 baseline
(the cohort k=0 walk baseline = **216 'add' ops, mul/cmp/div 0** — the
λ192 record's own convention, EXCLUDES the baseline from every
denominator); per net Σ_c class_totals == glue_site on the
merge-record-bearing nets, == glue_site − remainder on the **5
recordless nets** (bump-a0-s0, fold-a0-s0, fold-a1-s1, pwl3-a1-s0,
pwl3-a1-s2) with the recordless remainder **77 cmp, ALL on
fold-a0-s0** (a zero-line, zero-merge net; add/mul/div 0). (d) the
per-net headline recomputed from the per-net attribution columns, the
λ192 executor's own string convention mirrored (`str(N/D) if D else
"0"`): **24/24 byte** — including the **4 zero-base nets**
(bump-a0-s0, fold-a1-s1, pwl3-a1-s0, pwl3-a1-s2: 0 walls, 1 cell ⇒
D = 0 ⇒ s = "0" by the record's own convention, never a division
anywhere). (e) the census_cohort block re-summed from the per-net
columns: **byte**.

### 10.3 F2 — THE EXACT RATIONAL REPRODUCTION: **REPRODUCED-EXACT**

N = Σ_nets (walk count_share residual_eq + glue class_totals
residual_eq) over mul+add+cmp = **6848641430963/35287560** exact;
D = Σ_nets (Σ_c walk count_share + Σ_c glue class_totals) over
mul+add+cmp = **258,596 EXACT** (integer, no fraction); **N/D ==
6848641430963/9125221865760 EXACTLY** (Fraction equality +
reduced-string equality both asserted). The kink-extent co-target
reproduces too: kink numerator 35450909/2520, **kink share ==
2726993/50127840 exactly**. div co-reported NEVER folded: cohort div
total **726** verified (the record's own div formula mirrored — the
walk prefix_total div counter INCLUDES the k=0 baseline on div, the
record's own formula; walk residual_eq div attributed 7043/21).

### 10.4 F3 — THE PER-DISCIPLINE SHARE TABLE (the registered
### deliverable; every cell N/D/s exact + pp + the base stated)

| discipline (axis) | N(d) exact | D(d) exact | s(d) exact | s(d) pp | whole-base N/258,596 |
|---|---|---|---|---|---|
| **walk** (walk-vs-glue) | 72246331/2520 | 65339 | 72246331/164654280 | 43.8776 | 72246331/651661920 |
| **glue** (walk-vs-glue) | 64855289533/392084 | 193257 | 64855289533/75772977588 | 85.5916 | 64855289533/101391354064 |
| assembly (asm′) (six phases) | 0 | N/A-on-pinned-artifact | 0 | 0.0 | 0 |
| d2_gens (six phases) | 0 | N/A-on-pinned-artifact | 0 | 0.0 | 0 |
| **walk (phase)** (six phases) | 72246331/2520 | 65339 | 72246331/164654280 | 43.8776 | 72246331/651661920 |
| pieces (six phases) | 0 | N/A-on-pinned-artifact | 0 | 0.0 | 0 |
| **glue (phase)** (six phases) | 64855289533/392084 | 193257 | 64855289533/75772977588 | 85.5916 | 64855289533/101391354064 |
| verify (six phases) | 0 | N/A-on-pinned-artifact | 0 | 0.0 | 0 |
| **conv-A** (conv-A/conv-B) | 6848641430963/35287560 | 258596 | 6848641430963/9125221865760 | 75.0518 | 6848641430963/9125221865760 |
| **conv-B** (conv-A/conv-B) | N/A-on-the-pinned-artifact | N/A-on-the-pinned-artifact | N/A-on-the-pinned-artifact | — | N/A |

The four outside-phase cells (assembly/d2_gens/pieces/verify) are
**measured structural zeros**: the eq-term segment classes are DEFINED
only on the walk+glue construction stages' segments — no
segment-class attribution exists for these phases' ops anywhere in
the λ192 artifact — and a zero numerator yields s = 0 under EVERY
positive denominator, so the cell VALUE is measured (0 exact) even
though the phase-total denominator is N/A-on-the-pinned-artifact (the
six-phase per-net columns exist only on the 28-primaries λ171 record
— a DIFFERENT cohort; the λ171 totals {assembly 205,978; d2_gens
72,077; pieces 5,594; verify 211,477} co-reported CONTEXT-ONLY, never
a denominator — a 28-primary denominator on a trained-cohort share
would be convention drift, banned). The **conv-B cell = the frozen
N/A-plus-facts cell** (skeleton §3.2 axis 3, resolved AT FREEZE never
post-hoc): point value N/A-on-the-pinned-artifact; the λ175-pinned
adjudicated facts carried ON the cell (conv-B re-counts the GLUE
phase only, walk untouched; the merge census ORDER-ROBUST under both
conventions — same merge SET — so the eq-term attribution STRUCTURE
is convention-stable while numerator and denominator both move
order-dependently; the 28-primaries figures conv-A 433,143 phase
total / 123,400 site vs conv-B 838,898 / 123,257 — CONTEXT-ONLY,
never transferred to the trained cohort); contributes NO point value
to Δ by the freeze. **The whole-base completeness identity HOLDS**
(machine-asserted): the six phases' whole-base eq attributions sum to
the reference share exactly (the walk and glue whole-base columns sum
to 6848641430963/9125221865760; the four zero phases contribute 0).

**The verdict table in one line: the eq-term share is NOT
discipline-invariant — it is a walk+glue-INTERNAL, STAGE-SKEWED
phenomenon: s(walk) ≈ 43.88 pp, s(glue) ≈ 85.59 pp, pooled (conv-A)
≈ 75.05 pp.**

### 10.5 The Δ spread + the both-way resolution (VERBATIM on the
### frozen reading)

**Δ = max − min over the 9 point-valued cells =
64855289533/75772977588 ≈ 85.5916 pp > 10 pp ⇒ DISCIPLINE-SPECIFIC**
(the frozen Δ governs: max = s(glue) 85.5916 pp, min = the structural
zeros 0 pp). **Δ_inner (convention-data co-report, both recorded) =
max − min over {s(walk), s(glue), s(conv-A)} =
20652307073688181/49509305826223320 ≈ 41.714 pp > 10 pp ⇒ ALSO
DISCIPLINE-SPECIFIC.** **BOTH readings AGREE — the resolution is
robust to the structural-zero exclusion question; the both-way
falsifier never fired.** The λ187 no-general-statement rider binds
the phrasing: this is the eq-term share's discipline structure ON THE
PINNED λ192 TRAINED COHORT, never a corpus claim. **W15-X's
invariance gate NOT MET — W15-X does NOT fire** (its firing condition
is Δ ≤ 10 pp; the register's HOLD-CONDITIONAL disposition on this
lane's invariance outcome resolves NEGATIVE, recorded at the results
layer and in the ledger amendment note, never silently decided either
way).

### 10.6 The co-reports (per the frozen §3.3 shape)

**Kink-extent co-report** (the λ192 census's second headline
2726993/50127840, co-reported never shopped): s_kink(walk) =
34173269/164654280 ≈ 20.75 pp; s_kink(glue) = 169/64419 ≈ 0.26 pp;
pooled = 2726993/50127840 ≈ 5.44 pp reproduced exactly (F2). The
eq-term concentration and the kink-extent concentration are
ANTI-CORRELATED across the two construction layers (eq lives in
glue, kink lives in walk) — a dated note, data only. **div
co-reported never folded**: cohort div total 726 verified; walk
residual_eq div attributed 7043/21 (fractional); the record's own div
formula mirrored exactly (the k=0 baseline INCLUDED on the walk div
counter per the record's own formula — stated, never shopped).
**Per-net columns** (24 each, results-l206.json per_net_shares):
s(walk) ∈ [0, 160757/278112 ≈ 57.803 pp] (max at bump-a1-s0); s(glue)
∈ [0, 7305/7352 ≈ 99.3607 pp] (max at pwl3-a0-s0 — some nets' glue
is almost ENTIRELY eq-term); the 4 zero-base nets carry s = "0" on
both layers by the record's own convention; the 5 recordless nets
flagged (fold-a0-s0 additionally carries the entire 77-cmp recordless
remainder — a convention datum, never absorbed). **Per-discipline
counts only — no pooling ACROSS disciplines anywhere** (the pooled
cell is the register's own pinned reference object, restated as the
conv-A cell; NO new cross-discipline pooled cell created).

### 10.7 The wrapper verdict + the honest cost

**MACHINE WRAPPER VERDICT: WRAPPED-OK** (l206-wrapper.json): snapshot
results-l206.json sha256 962100c7… → a fresh nice-19 isolated re-run
into wrapper-rerun/ (a SEPARATE path; the registered record NEVER
overwritten) → the re-run record sha256 **962100c7… BYTE-IDENTICAL,
0 diverging keys** — the timing-class-only normalization clause
VACUOUS by design (the record carries NO timing fields; the cost is
isolated in l206-cost.json, structural isolation) → the registered
record re-hashed BYTE-UNCHANGED (the sha equality IS the restore
verification) → the cost ledger isolated: registered
f0972e5d… re-hashed byte-unchanged, the re-run's own ledger
(b6cfff5e…, 8/8 stages identical, total 0.027374 CPU-s) NEVER merged
into the registered ledger. wrapper-rerun/ left UNTRACKED, never
staged (the λ192/λ193/λ199/λ202/λ203 precedent).

**COST HONEST**: the registered run **0.026396 CPU-s** (l206-cost.json:
load 0.017341 + F1 0.006176 + F2 0.001943 + F3 0.00008 + co-reports
0.000419 + context 0.000001 + bars 0.000004 + write 0.000432) =
**0.009% of the ≤ 5 CPU-min ceiling**; the wrapper re-run 0.027374
CPU-s charged honestly as post-registration verification compute on
the isolated rerun ledger; single foreground process per stage, nice
19, no build, no corpus re-run, NO machinery import at all (the λ183
no-re-run limit held: pure JSON loads + exact Fractions;
probe_pair87.py / l78-fg-p1-verify*.py never imported, asserted at
run end).

### 10.8 Surprises + defects, recorded never silent

1. **The skeleton §0.6 l173 sha-pin TYPO — a dated correction note
   HERE, never a retro-edit**: the skeleton's line 150 pinned
   results-l173.json as "fec36207df87061097168d60bcef…" — ONE
   character missing ("68d60" should read "68d60**1**"); the correct
   full sha256 is
   fec36207df87061097168d60**1**bcef358bc34739f5d2a2e38304eeb1acb3aa57
   (as pinned correctly at §5 F1(a) and in results-l206.json
   substrates). The typo was DISCOVERED BY THE PROBE'S OWN F1(a) KILL
   at its first execution (the sha-assert failed exactly as designed)
   and fixed in the probe PRE-COMMIT (before any registered run); the
   skeleton text stands as committed (appends only, never a
   retro-edit); this note is the correction. The other three pins
   were byte-clean at first load.
2. **The 4 zero-base nets** (bump-a0-s0, fold-a1-s1, pwl3-a1-s0,
   pwl3-a1-s2: 0 walls, 1 cell ⇒ D = 0): s = "0" by the record's own
   `str(N/D) if D else "0"` convention mirrored — never a division by
   zero anywhere; a convention discovery of the λ192 artifact's own
   shape, recorded at the grounding read and confirmed 24/24 at the
   registered headline recompute.
3. **The 5 recordless-merge nets + the 77-cmp remainder ALL on
   fold-a0-s0**: the λ192 record's own glue convention excludes the
   unattributed remainder on recordless nets (zero-line, zero-merge);
   fold-a0-s0 is the sole carrier — a convention datum recorded, the
   record's own convention followed byte-exactly.
4. **The glue-side eq concentration** (per-net s(glue) max 7305/7352
   ≈ 99.36 pp at pwl3-a0-s0): some nets' glue is almost entirely
   eq-term — the per-net dispersion is itself a finding-grade column
   (data, never a new claim).
5. **The anti-correlation datum** (§10.6): eq concentrates in glue,
   kink-extent in walk — stated as data only.

### 10.9 The scan record (dated)

Scan discharged with the searches available at the lane's window:
(1) the control probe (hyperplane-arrangement point-location
preprocessing trade-off — the λ192 lineage's home genre) — LIVE,
nothing subsuming this lane's object; (2) ONE claim-phrased query
(per-build-stage op-cost attribution / stage-skewed operation
accounting) — nothing subsuming; no anticipation of the
discipline-specific eq-term attribution structure found. **The scan
quota limit recorded honestly**: the TinyFish websearch quota was
EXHAUSTED at this lane's window (50/50, resets 2026-11-23) — the
deeper genre-kin sweep other lanes ran was NOT performed here; the
scan is as stated, never shopped as exhaustive. The λ187
no-general-statement rider binds: nothing in the scan bears on the
verdict, which rests on the exact rational pair alone.

**ALL PROVISIONAL §28** — every number, the reproduction verdict, the
table, the Δ + Δ_inner resolutions, the W15-X gate resolution, the
wrapper verdict and the cost figures await the orchestrator's
first-hand two-hands adjudication against results-l206.json (sha
962100c7…), l206-wrapper.json, l206-cost.json and THIS layer. Census
implications fire only on adjudication.

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, ~08:27 CET — λ206 CLOSED)

**ADJUDICATED ACCEPT — THE EXACT RATIONAL REPRODUCTION HOLDS and the spread resolves DISCIPLINE-SPECIFIC on BOTH readings: the λ192 eq-term share is a walk+glue-internal, STAGE-SKEWED, GLUE-HEAVY phenomenon — NOT a pipeline-uniform constant. W15-X's invariance gate is NOT MET: W15-X does NOT fire (the register's conditional resolved negative, recorded never silently).**

### First-hand verification (independent of the lane; every fraction re-derived)

- **The reproduction verified by exact Fraction arithmetic**: N = 6848641430963/35287560 over D = 258,596 — N/D == 6848641430963/9125221865760 EXACTLY (re-derived: True); the kink co-target 2726993/50127840 reproduced; div 726 co-reported never folded; F1 all legs clean (24/24 + 24/24 byte-asserts vs λ173; the per-net headline recompute 24/24).
- **The per-discipline shares verified**: s(walk) = 72246331/164654280 ≈ **43.8776 pp**; s(glue) = 64855289533/75772977588 ≈ **85.5916 pp**; s(conv-A) = the reference ≈ 75.0518 pp; assembly / d2_gens / pieces / verify = MEASURED structural zeros (real disciplines, zero eq-term mass — the min of the spread); s(conv-B) = the frozen N/A-plus-facts cell (realizability resolved at freeze, excluded from Δ by design); the whole-base completeness identity machine-asserted.
- **The spread verified both ways**: Δ = 85.5916 − 0 ≈ **85.5916 pp > 10 pp ⇒ DISCIPLINE-SPECIFIC** (the frozen Δ governs); Δ_inner (walk/glue/conv-A) = 85.5916 − 43.8776 ≈ **41.714 pp > 10 pp ⇒ ALSO DISCIPLINE-SPECIFIC** — both readings agree; the resolution robust. **The eq-vs-kink anti-correlation (eq concentrated in glue — per-net max 7305/7352 ≈ 99.36 pp at pwl3-a0-s0; kink in walk) is registrable data, co-reported only.**
- **The W15-X gate adjudicated**: the register's conditional ("if and only if W15-G lands invariant") resolves NEGATIVE — **W15-X does not fire**; the λ207/223 label stays unconsumed for the next surface (the wave-15 KB close per the λ188 precedent).
- **The skeleton's sha-pin typo adjudicated (the honesty datum)**: the l173 pin's "68d60" (a missing "1") caught by the probe's own F1(a) KILL at FIRST EXECUTION — fixed pre-commit, corrected at the results layer as a dated note, never a retro-edit. The probe's kill-machinery worked as designed.
- **The noted idiosynkrata recorded**: the 4 zero-base nets (0 walls, 1 cell ⇒ s = "0" by the record's own convention); the 5 recordless nets with the 77-cmp remainder all on fold-a0-s0; the TinyFish quota exhaustion (50/50, resets 2026-11-23) recorded honestly.
- **Cost + wrapper verified**: registered 0.026396 CPU-s = 0.009% of the ≤ 5 CPU-min ceiling; the wrapper re-run 0.027374 CPU-s isolated; WRAPPED-OK — the re-run BYTE-IDENTICAL (sha 962100c7… both), 0 diverging keys, the timing-normalization clause vacuous by design (the record carries no timing fields).
- **Race guard verified**: branch (b) executed — the tail read λ205/221 (W15-F in flight) at every re-read; λ205/221 never consumed by this lane; the amendment (d872a1a, 08:25:57) carries the dated interleaving note and advances the marker to NEXT FREE λ207/223. When W15-F closes it consumes its PRE-ASSIGNED λ205/221 per its firing prompt (the discrepancy-with-note mechanism; queue order preserved). Close chain single-threaded: 97c32dc → 9b7c197 → ef032e6 → 8d3b08f → d872a1a.

### The adjudicated governing statement

The λ192 subdivision-overhead census is now attributed: the eq-term phenomenon is NOT uniform across the frozen build — it is a stage-skewed, glue-heavy structure (s(glue) 85.59 pp vs s(walk) 43.88 pp; the pipeline phases assembly/d2_gens/pieces/verify carry zero eq-term mass; conv-A at the reference 75.05). The λ192 headline (75.05% eq-term of the 258,596 walk+glue ops) decomposes into a glue-side concentration (max 99.36 pp at pwl3-a0-s0) with the kink-extent mass living on the walk side — the eq-vs-kink anti-correlation a named registrable co-datum. Scoped per λ187: within the frozen build + the pinned discipline set; memo-vs-verbatim out of scope (λ169, a different object).

### Disposition

PORTFOLIO dated entry + STATE window landed by the orchestrator. Ledger: λ206/222 consumed (d872a1a), NEXT FREE λ207/223. **W15-X does NOT fire (gate negative). The wave-15 fireable set reduces to W15-F (in flight) — on its close + adjudication, the wave-15 KB close fires (λ207/223), then the wave-16 register.** Lane CLOSED.
