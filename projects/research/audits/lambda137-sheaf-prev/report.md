# λ137 — SHEAF-PREV: the exact built-vs-trained sheaf census (unit 153, wave-7 candidate C-4)

**Status: SKELETON — write-first, frozen and committed BEFORE any
substantive work (the λ79/λ90/λ134/λ136 lesson). Results append below as
dated layers. PROVISIONAL (§28) until the orchestrator's first-hand
adjudication (the two-hands regime).**
**Date opened: 2026-11-21. Spec basis: `audits/lambda133-creative-candidates/report.md` §C-4 (frozen) + its ORCHESTRATOR ADJUDICATION (C-4 FIRE after C-2; machinery inheritance) + the λ137 firing register (this lane's prompt; binding). Lane: λ137, unit 153. Inherits: λ134's wall-key κ_v machinery (LANDED + adjudicated ACCEPT at the ceiling).**

---

## 0. BINDING GATES (declared before any work)

1. **ADJACENCY TRAP (HIGH, binding)**: arXiv:2609.32695 is adjacent in
   BOTH terminology AND question. BEFORE writing any FINDING-level
   language, re-engage its actual measured object FIRST-HAND (fetch if
   needed) and state precisely what it does NOT measure — our object:
   the exact per-wall multi-jump census + built-vs-trained rates on a
   frozen biased-LCG corpus. If the paper's object is again
   parameter-space identifiability / expectational counting rather than
   wall-jump census/rates, the scoped-novel verdict holds; the
   engagement is recorded either way (§8).
2. **L1 VALIDATION BAR (binding, BEFORE the census)**: my machinery
   must reproduce the known per-wall classes on a validation subset
   BEFORE the built census — validated against the now-AUTHORITATIVE
   true-class tables: `audits/lambda138-exp042-trueclasses/l138-trueclasses.json`
   + the orchestrator's committed battery outputs
   (`audits/scratch-orch-l94verify/`: README + t14-battery.txt +
   ctl-battery.txt) — **NOT the superseded exp-042 census class columns**
   (the census conventions under-detect functionality — the λ94/λ138
   adjudicated defect; using the frozen census classes as validation
   ground truth would be WRONG).
3. **Compute policy**: minutes-scale only, nice 19; ≤ 15 CPU-min at
   register grade; no heavy jobs; coexistence with the λ94 continuation
   (the other minutes-scale lane) within policy.
4. **Discipline** (binding): exact Fractions everywhere in decision
   paths (F1: floats in any decision path = KILL; the mse replay
   byte-match assertion is the registered replay-integrity check, same
   as λ138/λ94 — floats appear ONLY there and in timing records); wall
   line convention **a·x + b·y + c = 0** (the census emission — pinned
   first-hand from the emission code: `run_exp042.py` grad_at/seg_pts,
   `census.py`/reps.py `certified_box` line construction `c = −b`, and
   λ134's kv_probe lineage — never memory; the λ138 adjudication's
   mirror-line bug is the recorded counter-lesson); never import
   probe_l92.py or l78-fg-p1-verify2.py; census.py importable as library
   (the registered replay/init machinery — the λ138 precedent);
   λ134's kv_probe.py core is COPIED VERBATIM with provenance into this
   lane's probe file (never imported as the verification engine);
   read-only EXCEPT `audits/lambda137-sheaf-prev/`; targeted git adds
   only (never `git add -A`); commit incrementally (prefix "λ137:"),
   push every commit (rejected push ⟹ fetch, re-verify, push again).

---

## 1. THE OBJECT (frozen from λ133 C-4 + the firing register)

The **exact built-vs-trained sheaf census** — the scope-conditional
representation claim's missing leg: **IS THE SHEAF TRAINED-NATIVE?**
I.e., is the SHEAF wall class (walls with ≥ 2 distinct fired jump
values) the trained-net representation structure, at rates comparable
to the built universe — the question the H019 landing framed and its
(now-refuted) training-suppression claim mis-answered.

- **SHEAF** (TRUE-class semantics, the orchestrator's committed
  battery convention): a wall whose fired (nonzero-jump) subsegments
  take ≥ 2 distinct jump values on the ±4 census box. **CK-const**: all
  fired subsegments share ONE jump value (dead subsegments do NOT break
  constancy — the fired-only rule, λ138 F0 MODEL S, verified against the
  committed battery). **DEAD**: never fires on the ±4 box.
- **Built side**: the census corpus
  (`audits/lambda105-census-base-rate/census-records.jsonl`, 10,000
  nets, params frozen, architecture [2,2,2,1], biased-LCG universe) —
  each net's walls classified SHEAF vs CK-const via the exact
  parameter-side 1D-jump machinery (inherited from λ134).
- **Trained side**: the frozen exp-042 cohort (36 trained + 9 random
  control; architectures a0/a1/a2 = [2,2,3,1]/[2,3,2,1]/[2,4,2,1]) under
  the AUTHORITATIVE true classes (λ138's tables; commit 81643cb).
- **A sheaf-net** = a net with ≥ 1 TRUE-SHEAF wall (the λ138 L3
  descriptive convention that produced the authoritative rates).

## 2. THE FROZEN BARS (λ133 register, verbatim semantics; two-way, no bar-shopping)

- **BAR-TRAINED-NATIVE**: built-universe sheaf rate ≤ half the T4 rate
  → the sheaf is trained-native (training produces it at ≥ 2× the built
  rate).
- **BAR-BUILT-PREVALENT**: built rate ≥ the T4 rate → the sheaf is
  built-prevalent (training does not elevate it).
- **Third branch** (neither): graded honestly as the mixed reading.

**THE TRUE RATES AT FIRING TIME (adjudicated authority, commit 81643cb
— supersedes the register's stale grounding and λ132's tainted
numbers)**: the trained sheaf-NET rates under true classes, among
non-collapsed (recorded W > 0) nets: **T4 (bump) 4/7; T2 (xor4) 2/7;
T1 (fold) 1/8; T3 (pwl3) 2/6** (control, descriptive: 3/9). So at
NET level: **BAR-TRAINED-NATIVE fires iff built ≤ 2/7;
BAR-BUILT-PREVALENT iff built ≥ 4/7.**

## 3. THE MACHINERY (inherited, exact)

- **λ134's wall-key κ_v lane** (LANDED; adjudicated at the ceiling:
  8,821/8,821 per-wall functional-set agreement with the frozen census;
  F1 856/856 pointwise direct-f cross-validation; the
  `jump-pieces-sidecar.jsonl` committed as this lane's substrate):
  the exact 1D jump analysis over the census corpus, parameter-side,
  sampling-free. Per wall, per box-clipped subsegment (cut at crossings
  with the other on-box inventory lines), the two-sided gradient jump
  of f is computed by exact rational affine algebra (per-side L1
  activation states, live-reader masked states, one-sided affine
  pieces; reader masking, cross-reader cancellation, coincident-wall
  aggregation all exact; continuity self-check asserted per
  subsegment).
- **Generalization (declared)**: the exp-042 cohort is NOT [2,2,2,1]
  (a0/a1/a2 = [2,2,3,1]/[2,3,2,1]/[2,4,2,1] — verified first-hand from
  `census.py` ARCHS). The κ_v core is generalized to (n1 L1 units,
  n2 readers): L1 unit walls for all units with nonzero rows;
  per-L1-state masked forms of LIVE readers (outw_j ≠ 0) for all
  s ∈ {0,1}^n1; the [2,2,2,1] specialization must be IDENTICAL to
  λ134's committed machinery — verified by a full piece-level
  cross-check against the committed sidecar on the entire clean
  denominator (8,821 nets, every wall, every subsegment — the
  inheritance check; any difference: STOP, F0-class).
- **TRUE-class classification from the pieces**: SHEAF ⟺ ≥ 2 distinct
  nonzero jump vectors; CK-const ⟺ exactly 1; DEAD ⟺ 0. The fired-only
  rule matches the battery's convention exactly (dead subsegments do
  not break constancy). Jump-vector distinctness ⟺ battery-lam
  distinctness (the jump is parallel to the wall normal, so jump =
  μ·(a,b) with μ = sd/(ε·(a²+b²)) = λ138's lam convention exactly — the
  per-wall fired-μ sets are comparable value-for-value with
  λ138's `true_lams`).
- **Refinement invariance (declared argument, measured by L1)**: my
  subsegment partition cuts at ALL parameter-side inventory lines
  (unit walls + all-state live-reader mask lines — complete by
  construction on any box); the battery's partition cut at the
  recorded wall lines only. The fired-VALUE SET is invariant under
  refinement by inventory extras (crossing an extra line never changes
  f's one-sided pieces — that is what makes it non-functional), so the
  two routes must agree per wall; the L1 validation measures this on
  all 45 cohort nets.
- **Validation-leg extras (trained cohort only)**: for recorded walls
  with no ±4-box segment, the certified-box exploration (λ138's
  semantics): clip to [−M, M]² (M = `R.tropics.certified_box`), cut at
  the full inventory, decide firing at subsegment midpoints (my route
  needs no ε — the per-side state computation is exact at the
  midpoint); fires → OFFBOX, never fires → NO-SEG (no certified-box
  segment → NO-SEG). Verified first-hand: every cohort net has
  M ≥ 4 (min over the 45 nets = 3339380249347185/163522405038118 >
  4), so the ±4 box is inside every net's certified box.

## 4. L1 VALIDATION (F0) — the plan, frozen BEFORE the run

Rebuild all 45 cohort nets exactly per the registered replay
(`census.py` as library: `make_task` → `train_mlp` → `rationalized_net`,
**mse byte-match asserted per trained net**; control via the
registered exact rule `random_net(sizes, 7000+10·ai+si)`); classify
EVERY wall of EVERY net with my machinery (the recorded wall
inventories from the frozen exp-042 records — both censuses agree on
them); compare per wall against the AUTHORITATIVE true classes
(`l138-trueclasses.json`):

1. **Per-wall class agreement** on ALL 45 nets (the register's "≥ 5
   named validation nets" is EXCEEDED — the named five, pre-committed:
   fold-a0-s0 (the standing sip net), fold-a0-s1 (true-SHEAF walls),
   fold-a2-s2 (the λ138 flip net), pwl3-a0-s1 (true-SHEAF wall 2),
   bump-a1-s0 (3 true-SHEAF walls) — covering the flip set, sheaf nets,
   the sip net, and all three architectures).
2. **Fired-value-set agreement**: my per-wall distinct fired μ set ==
   λ138's `true_lams` set, per wall (the λ-convention identity above).
3. **The authoritative rates reproduce from MY classification**: per-task
   sheaf-net counts among non-collapsed (bump 4/7, xor4 2/7, fold 1/8,
   pwl3 2/6; control 3/9) and the collapsed sets (W = 0).
4. **STOP rule (F0)**: ANY divergence → STOP, investigate, record
   (never proceed on a divergent standard; never silently proceed to
   the built census).

## 5. THE BUILT CENSUS (pre-committed BEFORE the run)

- **Population (pre-committed)**: the FULL 10,000-net census corpus
  (the firing register's built universe), κ_v parameter-side
  classification of every net's on-box inventory walls on the ±4 census
  box (the census's own box, `M_BOX = 4`), exact Fractions. This
  includes the 140 `build_fail` nets (params present, standard
  [2,2,2,1] shape — verified first-hand; κ_v decides them
  parameter-side where the census machinery failed) and the flagged
  stratum (1,179). Subsegment counts and per-wall jump pieces computed
  fresh by my generalized machinery; cross-checked against λ134's
  committed sidecar on the clean denominator (all 8,821, full
  piece-level identity required).
- **Cost (pre-committed)**: κ_v measured ~0.8 ms/net on this corpus
  (λ134 L2) → full 10,000-net projection ~10 s ≪ the 15 CPU-min budget.
  **Fallback (pre-declared, triggers ONLY if a 100-net pilot projects
  > 15 CPU-min)**: the deterministic every-10th-net subsample in
  net-id order (1,000 nets), reported as SUBSAMPLE-GRADE with the
  exact-confidence note (the exact binomial tail at the nearest bar
  threshold, pure Fractions), never silently full-graded.
- **Denominator facts (verified first-hand, recorded for honesty)**:
  10,000 records: 9,860 status ok + 140 build_fail; flagged 1,179;
  clean denominator (ok ∧ ¬flagged) = 8,821; among nets with census
  blocks: 1,750 have n_functional = 0; among the clean denominator:
  1,572 have n_functional = 0, of which 1,552 have NO on-box census
  wall at all and 20 have on-box walls but none functional.

## 6. THE RATE READINGS (pre-committed BEFORE the census; no bar-shopping)

**NET-LEVEL (the register's frozen bar level — HEADLINE).** A
sheaf-net = ≥ 1 TRUE-SHEAF wall. Built sheaf-net rate measured over
FOUR pre-committed denominators, all reported:

- **R1 (PRIMARY — the firing register's built universe)**: all 10,000
  census-corpus nets, raw.
- **R2 (the λ133 register's original built side)**: the 8,821 clean
  denominator, raw.
- **R3 (collapse-matched)**: nets with census-recorded wall inventory
  W_built > 0 (`n_walls > 0`; the same-machinery analog of the trained
  side's non-collapsed condition W > 0; coverage: the 9,860 nets with
  census blocks — the 140 build_fail nets have no census W and are
  excluded from R3's denominator with this exact note; recorded, never
  buried).
- **R4 (functional-matched sensitivity)**: nets with ≥ 1 on-box
  functional wall (κ_v-decided; the "nets that can carry a sheaf on
  the box" reading). NOTE (honesty): this is NOT the trained
  denominator's exact semantics — bump-a2-s0 sits in the trained
  non-collapsed denominator with true_func = 0 (verified first-hand);
  R4 is reported as a sensitivity, never as the matched reading.

**Bar reading (net level)**: R1 vs the frozen thresholds (≤ 2/7 →
BAR-TRAINED-NATIVE; ≥ 4/7 → BAR-BUILT-PREVALENT; between → third
branch). R2/R3/R4 read the same thresholds and are co-reported; ANY
divergence of branch across readings → F2 (report all branches
honestly, never pick one silently; the headline is reported WITH the
split, downgraded to "split verdict" — never bar-shopped).

**WALL-LEVEL (co-equal, pre-committed — measured both sides).**
Built: **W1 = Σ SHEAF walls / Σ functional on-box walls** over the
corpus (the λ133 register's wall-level definition), plus the
sensitivity **W2 = Σ SHEAF / Σ on-box inventory walls**. Trained-side
matched rate: from the AUTHORITATIVE λ138 tables, among non-collapsed
T4 nets, **ρ_w = Σ TRUE-SHEAF / (Σ TRUE-CK-const + Σ TRUE-SHEAF)** —
computed by the probe from the committed tables (first-hand
pre-computation for the skeleton: 10/38 = 5/19; the probe re-derives
it and must agree). **Wall-level bar reading**: built W1 ≤ ρ_w/2 →
trained-native at wall level; W1 ≥ ρ_w → built-prevalent at wall
level; between → third branch. Divergence vs the net-level headline →
F2 (both reported, never silently reconciled).

## 7. FALSIFIERS (pre-committed)

- **F0**: any divergence from the authoritative true classes on the
  validation nets (L1) or from λ134's committed sidecar pieces on the
  clean denominator (inheritance check) → STOP, investigate, record.
- **F1**: floats in any decision path → KILL. (Declared float
  exemptions, not decision paths: the registered mse byte-match replay
  assertion; timing records.)
- **F2**: if the per-wall and per-net rates (or R1–R4) give DIFFERENT
  bar verdicts → report both honestly — never pick one silently.
- **F3**: a subsample whose verdict differs from a larger sample's →
  report the discrepancy, never bury it (relevant only if the
  fallback triggers).

## 8. THE ADJACENCY TRAP — engagement plan (binding; §0 gate 1)

Re-engage **arXiv:2609.32695** ("Affine Geometry of Gaussian ReLU
Networks via Conditional Kac–Rice Formulas") FIRST-HAND before any
FINDING-level prose (fetch the full text; λ134's §8.2 δ-facts layer is
the inherited baseline but the re-engagement is THIS lane's own dated
layer): state precisely ITS measured object and what it does NOT
measure (our object: exact per-wall multi-jump census + built-vs-
trained rates on a frozen biased-LCG corpus, exact rational, per-net
decision-grade). If its object is again expectational
parameter-space counting + one-dataset empirical switch statistics
rather than a wall-jump census/rates on a frozen corpus, the
scoped-novel verdict holds. Recorded either way in the dated layer
(§10.0).

## 9. HONEST GRADE (pre-committed)

CANDIDATE-only (the register's own small-n discipline): trained side
n ≤ 9 per task cell (T4 n = 7); the trained rates carry exact-count
honesty but no inferential elevation; the built side is a full corpus
(10,000) but the comparison is cross-architecture by design (built
[2,2,2,1] vs trained a0/a1/a2 — the frozen exp-042 design; recorded as
a scope caveat, never silently dismissed). The report's verdicts are
CANDIDATE-grade per §28, for the orchestrator's adjudication.

## 10. RESULTS (written incrementally as dated layers; nothing below this line existed before the skeleton commit)

### §10.0 δ-FACTS LAYER — the first-hand re-engagement of arXiv:2609.32695 (2026-11-21, discharged BEFORE any FINDING-level prose; §0 gate 1)

**Method**: the paper fetched and read first-hand THIS lane (abstract +
§1–§6 in full, including Theorems 2.1/2.2, the §3 proof-overview
mechanism, §4's initialization verification, §5's trained study, §6's
limitations, Appendix A's Definitions/Lemmas, Appendix F's scope
statement, Appendix G's exploratory Wisconsin report, and the G.5
reproducibility notes; full text via arxiv.org/html/2609.32695v1).
λ134's §8.2 δ-facts layer is the inherited baseline; this layer is my
own re-engagement, as the firing register requires.

**ITS measured object, precisely:**

1. **Theorems (initialization only)**: exact finite-width CONDITIONAL
   Kac–Rice identities for the EXPECTED number of activation switches
   along a 1D input interval (Thm 2.1: 𝔼R_N(I) = Σ_ℓ n_ℓ∫ρ_ℓ + o(N),
   Cauchy-type layerwise intensities under proportional-width growth);
   for d ≥ 2, the analogous expected (d−1)-Hausdorff measure of the
   scalar-kink set (Thm 2.2). Expectational and asymptotic: "we do not
   prove concentration, rates for the o(N) terms, growing-dimensional
   limits, or post-training analogues" (§6); the theorems are NOT
   asserted for trained weights.
2. **Trained-side empirical object**: switch COUNTS along prescribed
   1D chords/segments on Breast Cancer Wisconsin (d = 30 standardized
   features), widths (64,64)/(64,64,64) (plus 128-width exploratory),
   50 split–seed combinations, full-batch Adam: within-class switch
   counts −24.1%/−22.5%, between-class +18.6%, off-manifold control
   −4.3% — "training redistributes rather than merely contracts affine
   complexity." Aggregate, class-conditioned relative changes in
   chord-wise switch counts on ONE real dataset.
3. **Its per-net device (the nuance λ134 recorded, re-verified
   first-hand here)**: "all switches are located exactly by solving
   linear equations on inherited cells" (§5.1/G.1 — no grid in the
   path parameter) — an exact per-net 1D chord computation, the same
   mathematical family as our 1D jump machinery. BUT the
   switch→scalar-kink visibility step is decided by a FLOATING-POINT
   slope-comparison test with relative tolerance 10⁻⁸ (G.5:
   wisconsin_replication.py "compares the one-sided slopes with
   relative tolerance 10⁻⁸"); the six exceptions (all in one trained
   network, "slope change at the switch has relative size about 10⁻⁹
   and therefore falls below the tolerance of the slope-comparison
   test") are their own recorded tolerance artifacts (§5.2, verified
   verbatim). No exact rational arithmetic anywhere in their decision
   path.
4. **Genericity**: Lemma A.2 ("Finite Gaussian geometry") excludes
   almost surely — via nonzero polynomials under the Gaussian measure —
   exactly the degenerate strata our frozen corpus contains and our
   machinery decides exactly: coincident switches, exact downstream
   cancellation, fully-blocked downstream layers. Their device is never
   asked to decide a degenerate configuration.

**What it does NOT measure (our object's deltas, stated precisely):**

1. **No per-wall jump-structure classification.** Their object counts
   switch/kink LOCATIONS along 1D chords. The SHEAF/CK-const
   distinction — whether a single 2D wall's two-sided gradient jump
   takes ONE value along the wall (CK-const) or ≥ 2 distinct values
   (SHEAF), the per-wall 1D sub-segment structure of each wall on a
   box — is not their object at any point (no such quantity is defined
   in the paper; keyword-checked: no per-hyperplane jump-value
   analysis).
2. **No census, no frozen corpus, no base rate, no rate comparison.**
   No stored per-net corpus, no built-universe sampling distribution,
   no prevalence rate of ANY wall-structure class, and a fortiori no
   built-vs-trained prevalence comparison. Their trained study reports
   relative % changes in aggregate chord counts, never a structure
   class's rate on a corpus.
3. **No exact rational decision route.** The visibility/kink decision
   is tolerance-based floating-point (10⁻⁸); our machinery is exact
   Fractions end-to-end, deciding the degenerate strata their Lemma
   A.2 excludes almost surely (the λ134-adjudicated δ-fact, confirmed
   first-hand again here).
4. **Different regime**: their experiment is d = 30, width 64–128, one
   real dataset; our corpus is d = 2, widths 2–4, a frozen 10,000-net
   biased-LCG census universe + a 45-net trained cohort at three tiny
   architectures. Their theory is initialization-expectational; our
   measurement is per-net decision-grade on trained AND built nets.

**Conclusion of the engagement (recorded; the orchestrator
adjudicates)**: 2609.32695's object is chord-wise switch counting with
an analytic Gaussian-initialization benchmark plus one-dataset
class-conditioned redistribution statistics — NOT parameter-space
identifiability (it does possess the exact per-net 1D device) and NOT
wall-jump census/rates (no per-wall jump-structure classification, no
corpus, no base-rate comparison exists in it). The adjacency trap is
discharged: the paper is genuinely adjacent in terminology
("activation boundaries", "kinks", "training reorganizes affine
geometry") and in the broad question, but the λ137 object — the exact
per-wall multi-jump census + built-vs-trained sheaf rates on a frozen
biased-LCG corpus — has no counterpart in it. The scoped-novel verdict
holds at the measurement level (CANDIDATE-grade, subordinate to the
orchestrator's adjudication of this layer).

- [x] L1 validation (F0): §10.1 — PASSED, 0 failures, 45/45 nets
- [x] the built census + inheritance cross-check: §10.2 — LANDED, all 10,000 nets, 0 piece diffs
- [x] the bars, read both ways, both levels: §10.3 — BAR-TRAINED-NATIVE fires at every pre-committed reading

### §10.1 L1 — the F0 validation leg (2026-11-21, PASSED: 0 failures)

Run: `nice -n 19 python3 l137_sheaf.py validate` →
`l137-validation.json` (1.5 s wall). **ALL 45 cohort nets (36
trained + 9 control — the register's "≥ 5 named validation nets"
EXCEEDED; the named five fold-a0-s0 / fold-a0-s1 / fold-a2-s2 /
pwl3-a0-s1 / bump-a1-s0 all pass, as does every other net), 0
failures:**

1. **Per-wall TRUE-class agreement, 45/45 nets, every wall** (all
   three exp-042 architectures [2,2,3,1]/[2,3,2,1]/[2,4,2,1]):
   my generalized κ_v classification (parameter-side exact jump
   algebra, cuts at the full inventory) == λ138's authoritative
   `true` class per wall — DEAD / CK-const / SHEAF on the ±4 box AND
   OFFBOX / NO-SEG on the certified-box leg. The refinement
   invariance (my finer cut set vs the battery's recorded-wall cuts)
   is hereby MEASURED, not just argued: identical fired-value sets.
2. **Fired-μ-set agreement, value-for-value**: my distinct fired μ
   set == λ138's `true_lams` set on every wall (e.g. fold-a0-s1
   walls 0/1/2: {17423/16384, 203/16384} / {179/32768, 3451/4096} /
   {123/128} — exact). The μ = lam identity (prereg §3) holds
   exactly as derived.
3. **The replay gates**: mse byte-match asserted per trained net
   (36/36); control seeds per the registered rule (9/9); recorded
   W matches the exp-042 wall lists (45/45); the trueclass table's
   stored lines match the exp-042 records' lines per wall.
4. **The authoritative trained-side rates reproduce from MY
   classification alone**: bump 4/7, xor4 2/7, fold 1/8, pwl3 2/6
   sheaf-nets among non-collapsed; control 3/9; collapsed sets
   {pwl3 3, xor4 2, fold 1, bump 2} — all exact.
5. **The trained-side wall-level T4 rate re-derived from the
   authoritative tables**: Σ SHEAF 10, Σ CK-const 28 → **10/38 =
   5/19 ≈ 0.2632** (matches the skeleton's pre-computation; the
   probe asserts it).

**F0 does NOT fire. The census may proceed.** (Inheritance smoke
before the leg: census net 2's per-wall pieces byte-identical to
λ134's committed sidecar — the [2,2,2,1] specialization of the
generalized machinery is exact.)

### §10.2 — the built census (2026-11-21, LANDED: all 10,000 nets)

Run: `nice -n 19 python3 l137_sheaf.py census` →
`l137-built-census.jsonl` (per net: per-wall class + fired-μ sets;
the measured data) + `l137-census-summary.json`. **9.05 s wall** —
the 100-net pilot projected 32 s full ≪ the 15 CPU-min budget, so
the FULL 10,000-net corpus ran exactly as pre-committed; **the
every-10th-net fallback did NOT trigger (F3 moot — no subsample
exists)**.

- **The inheritance cross-check: 0 piece differences on all 8,821
  clean-denominator nets** — every wall key, every subsegment
  (u, v, d0, d1), every functional flag byte-identical to λ134's
  committed `jump-pieces-sidecar.jsonl`. The generalized machinery
  IS λ134's machinery on [2,2,2,1].
- **The census-record functional-count join: 0 differences on all
  clean nets** (Σ n_functional = 23,180 over the clean denominator —
  λ134's total reproduced exactly by an independently written file).
- **278 flagged-stratum functional-count differences, ALL in the
  direction κ_v > census (278/278, all flagged, 0 clean)** — on the
  flagged stratum the stored census under-detects functional walls
  exactly as the λ94/λ138 defect family would predict (e.g. nets 17:
  2→3, 50: 5→6, 622: 5→6); κ_v decides them parameter-side. Recorded
  per net in the census JSONL; not gating (the flagged stratum's
  stored flags were never the validation target — the sidecar join
  was).
- **The 140 `build_fail` nets (no census block) are classified
  parameter-side for the first time**: 21 of them are sheaf-nets;
  they enter R1/R4 (their census W is unknown, so R3 excludes them —
  declared in the prereg, exactly as pre-committed).
- Denominator facts (measured): 10,000 nets; 8,821 clean; 8,157
  with census W > 0; 8,273 with ≥ 1 on-box functional wall; 1,572
  clean collapsed-analogs (n_functional = 0, of which 1,552 have no
  on-box census wall at all).

### §10.3 — THE BARS, read both ways, both levels (2026-11-21)

Frozen thresholds: NET-LEVEL trained-native iff built ≤ 2/7 ≈
0.2857, built-prevalent iff ≥ 4/7 ≈ 0.5714 (the T4 authority rate
4/7, commit 81643cb). WALL-LEVEL: T4 rate ρ_w = 5/19 ≈ 0.2632
(measured §10.1.5); trained-native iff ≤ 5/38 ≈ 0.1316, built-
prevalent iff ≥ 5/19.

| reading | measured | value | vs threshold | branch |
|---|---|---|---|---|
| **R1 full corpus (PRIMARY)** | 1490/10000 | 0.1490 | ≤ 2/7 ✓ | **BAR-TRAINED-NATIVE** |
| R2 clean denominator | 1214/8821 | 0.1376 | ≤ 2/7 ✓ | BAR-TRAINED-NATIVE |
| R3 collapse-matched (census W>0) | 1469/8157 | 0.1801 | ≤ 2/7 ✓ | BAR-TRAINED-NATIVE |
| R4 functional-matched (sensitivity) | 1490/8273 | 0.1801 | ≤ 2/7 ✓ | BAR-TRAINED-NATIVE |
| W1 wall-level, full corpus | 1882/26220 | 0.0718 | ≤ 5/38 ✓ | BAR-TRAINED-NATIVE |
| W1 wall-level, clean | 1540/23180 | 0.0664 | ≤ 5/38 ✓ | BAR-TRAINED-NATIVE |
| W2 sensitivity (SHEAF / on-box walls) | 1882/46479 | 0.0405 | — (reported) | — |

**BAR-TRAINED-NATIVE FIRES AT EVERY PRE-COMMITTED READING — the
verdict is unanimous; F2 does not fire (no split exists to
report).** The elevation ratios: T4 net-level 4/7 vs R1 = 3.83×;
vs R3 (collapse-matched, the most conservative matched reading) =
3.17×; T4 wall-level 5/19 vs W1 = 3.67×; vs W1-clean = 3.96×. All
comfortably above the frozen 2× bar, at both levels, under every
denominator convention.

**Exact small-n tail statements (pure Fractions, no floats)**: under
H₀ "the bump-trained sheaf-net rate equals the built rate", the
observed ≥ 4/7 has exact binomial tail P(X≥4 | n=7, p=R1) =
590769050195899951/50000000000000000000 ≈ **0.0118** (vs R2:
≈ 0.0089; vs R3: ≈ 0.0232; vs R4: ≈ 0.0232) — the T4 elevation over
the built universe is in the tail at every built reading. Under H₀
"the bump rate equals the CONTROL rate (3/9)", P(X≥4 | n=7, p=1/3)
= 379/2187 ≈ **0.173 — NOT in the tail**: at n=7 the bump-vs-control
elevation is not separable (honest; recorded). The fold task's low
rate (1/8) is fully consistent with the built rate (P(X≤1 | n=8,
p=R3) ≈ 0.563) — no suppression signal, just no elevation.

**The per-task honest picture (net-level sheaf-nets among
non-collapsed; wall-level = ΣSHEAF/(ΣCK+ΣSHEAF) from the
authoritative tables):**

| stratum | net-level | wall-level |
|---|---|---|
| T4 bump (n=7) | **4/7 ≈ 0.571** | 10/38 = 5/19 ≈ 0.263 |
| T3 pwl3 (n=6) | 2/6 ≈ 0.333 | 2/27 ≈ 0.074 |
| T2 xor4 (n=7) | 2/7 ≈ 0.286 | 3/28 ≈ 0.107 |
| T1 fold (n=8) | 1/8 = 0.125 | 2/37 ≈ 0.054 |
| control (n=9, exp-042 archs) | 3/9 ≈ 0.333 | 5/38 ≈ 0.132 |
| **built universe (R3, [2,2,2,1])** | **1469/8157 ≈ 0.180** | **W1 ≈ 0.072** |

The sheaf elevation is **TEACHER-SPECIFIC**: concentrated in bump
(3.2–3.8× the built rate), moderate in pwl3/xor4 (~1.6–1.9× vs R3),
and ABSENT in fold (1/8 = 0.125 — below every built reading: R2
0.1376, R1 0.149, R3/R4 0.180). The control (registered random nets
at the exp-042 architectures, unbiased) sits ABOVE the built biased-
LCG universe (3/9 ≈ 0.333 vs 0.149–0.180 net-level; wall 5/38 ≈
0.132 vs 0.072) — an architecture/distribution capacity component is
real, and the trained-vs-built gap decomposes descriptively as
built→control (capacity) then control→T4 (training on bump), with
the training component the larger factor at both levels (net 0.333
vs 0.571; wall 0.132 vs 0.263 — exactly 2×) but NOT separable at
n=7/9 (the 0.173 tail above). All descriptive; CANDIDATE-grade.

### Honest verdict (CANDIDATE-only, per the pre-committed grade)

**BAR-TRAINED-NATIVE FIRES — the sheaf is trained-native (measured,
CANDIDATE-grade).** The SHEAF wall class — walls whose jump takes ≥ 2
distinct fired values — occurs in the built universe at
**1,490/10,000 ≈ 14.9%** of nets (raw; 18.0% collapse-matched;
wall-level 7.2% of functional walls), versus **4/7 ≈ 57.1%** of
non-collapsed bump-trained nets (wall-level 26.3%): training on the
bump teacher produces sheaf structure at ~3.2–3.8× the built rate —
above the frozen 2× bar at every one of the six pre-committed
readings, with the built side a full-corpus exact census and the
trained-side elevation in the exact binomial tail (≈ 0.009–0.023)
against every built reading. The scope-conditional representation
claim's missing leg lands, with TWO honest riders the measurement
itself adds:

1. **Teacher-specificity (the registered falsifier's own
   language)**: the elevation is NOT universal — fold-trained nets
   show NO elevation (1/8, below every built reading), pwl3/xor4 are
   intermediate. The trained-native statement is a statement about
   the bump teacher (the T4 comparison the frozen bars pinned), and
   the per-task table above is its honest scope. H019's scope
   statement gains its complement WITH this table, not instead of
   it: flats describe the built universe; sheaves describe
   bump-trained nets; fold-trained nets are described by neither
   structure preferentially.
2. **The capacity confound is real and recorded**: the random
   control at the exp-042 architectures already sits ~1.8–2.2× above
   the built universe, so part of the trained-vs-built gap is
   architecture/distribution capacity, not training per se; the
   bump-training component over the control (0.571 vs 0.333 net;
   0.263 vs 0.132 wall) is the training-specific factor and is NOT
   small-n-separable from the control (tail ≈ 0.173). The frozen
   bar (T4 vs the built universe) is unaffected — it fired against
   the built universe exactly as frozen.

**Caveats (pre-registered + measured)**: cross-architecture by
design (built [2,2,2,1] vs trained a0/a1/a2 pooled — the frozen
exp-042 design; the control comparison partially addresses it);
trained-side n ≤ 9 per cell (all rates exact counts, no inferential
elevation — CANDIDATE per §28); the built side is the frozen
biased-LCG census universe (the programme's own "built universe",
not an unbiased prior); OFFBOX walls are excluded from wall-level
rates by construction on both sides (no ±4 segment ⇒ never SHEAF).

**Falsifiers, final accounting**: F0 did NOT fire (45/45 exact); F1
clean (floats only in the declared non-decision exemptions — the mse
replay gate + timing); F2 did NOT fire (unanimous across all six
readings — reported table is complete, nothing silently picked); F3
moot (no subsample was taken; the full corpus ran).

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT — BAR-TRAINED-NATIVE registered as FIRED at probe grade with BOTH riders carried; the built census spot-verified per wall on the orchestrator's independent route; the wall-level convention verified commensurable

1. **The built census spot-verified (4/4 per-wall agreement)**: the
   orchestrator rebuilt nets 1, 9, 2500, 9999 from the LCG stream and
   classified every wall with its own exact second-difference route —
   every wall class agrees with λ137's census, including BOTH SHEAF
   classifications (net 9's wall with jump set {−2, −1}; net 9999's
   sheaf wall) and the DEAD/CK separations.
2. **The bars arithmetic verified**: R1 1490/10000 = 0.1490, R2
   1214/8821, R3 1469/8157, R4 1490/8273 — every reading ≤ 2/7
   (0.2857) → BAR-TRAINED-NATIVE at all four net-level readings;
   W1 1882/26220 ≈ 0.0718 ≤ 5/38-halved → the wall-level reading
   agrees. No split (F2) — the verdict is unanimous.
3. **The wall-level convention verified COMMENSURABLE**: λ137's
   denominator is SHEAF/(CK-const + SHEAF) — the on-box functional
   classes, the SAME convention on both sides. Trained T4 = 10/38 =
   5/19 exactly (re-derived from λ138's authoritative table);
   control = 5/38 (33 CK + 5 SHEAF). Elevations: T4/built = 3.67×,
   control/built = 1.83× — both recomputed.
4. **The binomial tails recomputed exactly**: P(X≥4 | n=7) at the
   four built readings = 0.011815 / 0.008866 / 0.023169 / 0.023174;
   bump-vs-control tail P(X≥4 | n=7, p=1/3) = 0.1733. All as
   reported.
5. **The riders verified from the authoritative tables and REGISTERED
   AS PART OF THE FINDING (not footnotes)**: (i) TEACHER-SPECIFICITY
   — fold's sheaf-net rate 1/8 = 0.125 sits BELOW every built reading
   (0.1376–0.1801): the fold teacher shows NO sheaf elevation; pwl3
   (2/6) and xor4 (2/7) intermediate. (ii) THE CAPACITY CONFOUND —
   the random control (3/9 net, 5/38 wall) sits 1.83× above built,
   and bump-vs-control is not small-n-separable (tail 0.173): a
   capacity/architecture effect cannot be excluded at this n.
6. **The δ-facts layer accepted**: 2609.32695's objects (init-only
   expectational Kac–Rice identities; one-dataset aggregate
   switch-count deltas with a 10⁻⁸ float tolerance in the decision
   path) are disjoint from this lane's measured object (exact
   per-wall multi-jump census + built-vs-trained rates on a frozen
   biased-LCG corpus) — the scoped-novel verdict holds on two
   first-hand reads.
7. **A cross-check noted**: λ137's census flagged 278 nets where its
   functional-wall count differs from the census records — the same
   population as λ97's 279-net affected set (independent machinery,
   same conclusion: the census's wall bookkeeping was defective on
   exactly those nets).

**REGISTERED READING (CANDIDATE-grade, riders carried)**:
BAR-TRAINED-NATIVE FIRES — the built universe's sheaf rate
(0.1376–0.1801 net-level across readings) is ≤ half the bump
teacher's (4/7), unanimous at every pre-committed reading and both
measurement levels. The scope-conditional representation claim's
missing leg now has its measured answer, and the answer is
SCOPE-LIMITED: the sheaf wall class is bump-teacher-native, NOT
universally trained-native (fold shows none), and the elevation is
entangled with capacity (the control is not separable from bump at
this n). The original H019-era universal framing ("the sheaf is
what training produces") is hereby replaced by the measured,
scope-limited datum. Feeds the portfolio as a CANDIDATE with both
riders binding on any future restatement.
