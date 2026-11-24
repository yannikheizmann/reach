# PREREGISTRATION-CANDIDATE-ORBIT-DEDUP-CCA — the canonical compiled atlas: orbit-level storage dedup + one shared point-location structure per exact function class

**Status: NOT-YET-FIRED DRAFT (λ125 creative lane, 2026-11-21 late
night). PROVISIONAL (§28). No H-number / λ-number assigned — the
orchestrator adjudicates promotion. Nothing in this file is a
FINDING; the novelty section is SCAN-GRADE ONLY.** Lane report:
audits/lambda125-creative-candidates/report.md §C-2.
**Recommendation of the lane: HOLD — fire after the queued exp-039
integrity sweep lands (see §5); the probe is firing-eligible earlier
only on the certified-clean subset, at the orchestrator's
discretion.**

## 1. The object (precise definition + scope)

For a corpus C of exact rational nets on the frozen box, the
**canonical compiled atlas**:

  **CCA(C) := { one stored canonical seed per exact f-identity
  class }, where each seed = (the class's canonical SC1 global form
  (λ103 convention) + its compiled point-location structure S
  (λ115 machinery) + the per-member atlas move-chain deltas
  (λ109/λ117 chain convention) ), and every class member's f is
  computed EXACTLY by the shared seed.**

The f-identity classes are computed at two declared grades:
- **key grade (computable lower bound):** func_key byte-equality
  (exp-039/FG-P1 convention; keys frozen in
  experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json) —
  byte-identical region JSONs ⟹ same f on the box (the converse
  fails: the registered canonicality defect);
- **certified grade (sample):** the λ78 ground truth — 91 pairs /
  12 groups proven f-equal by the arrangement-vertex test on
  [−2,2]².

**What it claims to improve:** CORPUS STORAGE (class-level dedup —
measured against per-net storage), QUERY COST (one compiled S per
class serves every member: the λ115 win multiplied by class size),
and INTERPRETABILITY (one queryable kink geometry per distinct
function: wall positions + canonical β coefficients). **Scope:**
the frozen 10k-ensemble keys (clean-list-scoped per the λ92/λ97
riders) + the λ78 12-group ground truth; byte accounting under the
λ112 FING encoding (declared, convention-sensitive, reported with
the A-UNI16 neutral encoding alongside); op accounting under the
λ115 frozen convention. NO trained-scale claim (§27); 2D; exact
arithmetic only.

## 2. Mechanism intuition (grounded in frozen data — no hand-waving)

- **The function population is CONCENTRATED (the load-bearing
  datum):** exp-039/FG-P1 (frozen, adjudicated λ78): among 9,860
  survivors of the 10k ensemble there are only **7,930 distinct
  func_keys** — 1,930 nets are byte-level duplicates — and the
  **top func_key class holds 1,503 nets (15.24%)**
  (top_func_share = 1503/9860, frozen in results-fg-p1.json;
  H(func)/H(par) = 0.868). Per-net storage of the universe is
  therefore massively redundant BY MEASUREMENT.
- **The per-class seed is lean:** λ112: bytes_SC1 85–180 (median
  141) vs bytes_region 304–904 (median 656), 28/28, ratio
  0.175–0.306, convention-stable.
- **Chains exist and are verified:** λ109: 31/91 pairs connected at
  the certified-box tier (70/91 at [−2,2]²), every chain 8–16
  steps, every step 2-engine verified; λ117: C-R\* exactly admits
  wall-repositioning (15,511/15,511 stream corroboration) and
  discharges 7/14 witnesses; 5/14 witnesses already SHARE a
  func_key (byte-identical region JSONs — pair-level dedup
  measured).
- **Mechanism:** corpus bytes under CCA ≈ Σ_classes
  (bytes_SC1(seed) + S-build storage) + Σ chain bytes, vs
  #nets × bytes_region. With 1,930 duplicates and a 141-vs-656
  lean seed, the dedup term is large unless chain bytes dominate —
  which is exactly the genuinely uncertain, both-way question the
  probe measures (8–16 steps × ~3–6 bytes/rational vs 141
  bytes/form can break either way).

## 3. The seed probe (CPU-minutes; both-way bars frozen)

**L1 (seconds) — the universe join:** class-size distribution of
func_key over keys-fg-p1b.json, scoped to the λ92/λ97 clean list
(riders verbatim; corrupt-list nets excluded and counted). Output:
the dedup byte table — (a) per-net region corpus bytes; (b)
per-net SC1 corpus bytes; (c) CCA bytes = #classes × bytes_SC1
(median and per-class seed where computable) + Σ chain bytes for
the certified groups.

**L2 (seconds) — the chain-vs-form byte race:** over the λ78 12
groups, using ONLY frozen λ109/λ117 chains: serialize each chain
step per the atlas convention (the edit's changed entries as exact
rationals, λ112 serialization rules); measure mean chain bytes vs
mean member SC1-form bytes. This leg decides whether the atlas's
move families are a STORAGE encoding or an interpretability-only
structure.

**L3 (seconds) — shared-evaluation integrity (kill-bar):** for
every certified pair used in L2, the shared seed's machinery must
compute both members' f exactly (grid f-equality per the λ117
pair-74 precedent: exact grids, declared conventions, e.g. the
#532-vs-#380 spec at step 1/4 on [−2,2]²). ANY mismatch kills.

**Bars (frozen BEFORE any run):**
- **BAR-CCA-STORAGE:** CCA corpus bytes ≤ 0.85× the per-net region
  corpus bytes on the clean-list join (the 1,930 duplicates alone
  predict ≈ 19.6% count reduction; the bar fires iff the byte
  table confirms the prediction end-to-end).
- **BAR-CCA-CHAIN-LOSE:** mean chain bytes > mean member SC1-form
  bytes (the atlas-delta encoding LOSES to storing each member's
  form directly — then CCA's storage claim NARROWS to key-level
  dedup and the chains are declared interpretability-only; this is
  a registered honest outcome, not a failure of the probe).
- **BAR-CCA-EVAL:** shared-seed evaluation integrity must be 100%
  on certified pairs (kill-bar; firing it kills the candidate).
- A middle outcome (chains cheaper than forms on some groups,
  costlier on others) is the registered third branch: report the
  group-level split, no bar-shopping.

**Falsifiers (named):** F1 — chain verification failure on any
claimed-shared member (KILL); F2 — the queued exp-039 integrity
sweep contradicting > 5% of class assignments (dated re-derivation
rider; all L1 numbers carry "provisional until the sweep lands");
F3 — λ123 landing new connections that change L2's chain sets
(dated re-derivation rider; never a silent re-scope).

**Cost (honest):** all three legs are joins/serializations on
frozen artifacts. **Total ≤ 5 CPU-minutes; effectively zero-risk
compute.**

## 4. Novelty pre-scan (SCAN-GRADE ONLY — PROVISIONAL; first-hand §29 gate owed before any FINDING-level claim)

Queries (2026-11-21 late night): "neural network models computing
identical functions storage deduplication fingerprint equivalence
classes"; "reduced ordered binary decision diagram canonical form
structural sharing isomorphic subgraphs". Nearest 3 works:

1. **arXiv:2611.07233 (Nov 2026), "Neural Compression over
   Equivalence Classes: Exact Gauges and Functional
   Rate-Distortion"** — FOUND BY THIS SCAN; the live
   different-terminology instance. They search exact
   function-preserving transformations to pick a cheaper
   REPRESENTATIVE WITHIN one trained net's gauge orbit, scored by
   unchanged physical codecs (up to 23.4% on LLM checkpoints).
   **Exact delta claimed:** CCA dedupes ACROSS a corpus by exact
   f-identity CLASSES (many independent nets → one canonical form
   + one compiled structure + chain deltas), exact-rational NN
   cohorts, byte censuses under declared encodings — a corpus-level
   object, not within-orbit representative selection; and CCA's
   class notion (func_key byte-equality + certified
   arrangement-vertex classes) is function-identity on a box, not
   parameter-gauge freedom. A FIRST-HAND READ of 2611.07233 is
   MANDATORY before any promotion (its Appendix A.11 "quotient-space
   view" must be checked for exactly this corpus-level reading).
2. **Zou et al., "Serving Deep Learning Models with Deduplication
   from Relational Databases" (VLDB 2022)** — tensor-block
   similarity dedup across models for serving (LSH, approximate,
   accuracy-aware). Delta: exact function-identity classes, no
   approximation, canonical forms, tiny exact cohorts, byte tables.
3. **Bryant 1986, reduced ordered BDDs (shared "strong canonical
   form")** — the classical analogue: canonicity enables
   cross-function structural sharing and equality-by-identity.
   Delta: Boolean/PWL gap, exact-rational NN instance, orbit/gauge
   classes with move chains, measured byte censuses. (The F-D line's
   E-FD026-b lesson — the reduced DAG is a compressed trie unless
   value-degenerate — is the in-house precedent for why the
   PWL-side dedup question is nontrivial.)

**Verdict (scan-grade): SCOPED-NOVEL at composition/measurement
level. Trap risk HIGH** (2611.07233 is one month old and adjacent;
also unchecked adjacent genres: model-registry/content-addressed
model storage, checkpoint dedup in ML infra). Per §29 rules 15–17
this verdict is never load-bearing.

## 5. Dependency check (machinery + queue screen) — why the lane recommends HOLD

- Frozen substrates: keys-fg-p1b.json (per-net par/func/struct
  keys, 10,000 rows — first-hand verified this lane); λ78 ground
  truth (91 pairs / 12 groups); λ109/λ117 frozen chains + step
  conventions; λ112 serializer + byte conventions; λ115 S-build +
  op conventions.
- **Live dependency (a):** the queued exp-039 integrity sweep +
  λ97 repair govern the keys file's clean list. The L1 join is
  scoped to the known clean list NOW, but the sweep may move nets
  across the clean/corrupt boundary → all L1 numbers are
  PROVISIONAL until it lands (dated re-derivation rider, F2).
- **Live dependency (b):** λ123 (row-direction family) is IN
  FLIGHT (directory untouchable; read-only honored). Its landing
  may extend connectivity (changing which members a chain reaches)
  → L2 carries rider F3. No duplication: λ123 derives/admits a
  MOVE FAMILY; CCA measures storage/eval composition of already-
  frozen chains.
- Queue screen: nothing queued measures orbit-dedup bytes or
  shared-structure evaluation; H021's registered follow-ons are
  move-family derivations; H027 closed the per-net storage
  question (CCA is the corpus-level question).
- **HOLD rationale:** both live dependencies touch exactly this
  candidate's substrates; firing after the sweep + λ123 landing
  yields strictly cleaner numbers at the same trivial cost. If the
  orchestrator wants it earlier: run L1/L3 on the certified-clean
  subset only, L2 unchanged (frozen chains), with both riders
  pre-attached.
