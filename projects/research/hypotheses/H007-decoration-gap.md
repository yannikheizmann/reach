# H007 — The decoration gap: how much of the function's information
# lives in the bare wall arrangement? H(func) − H(arrangement) on the
# frozen ensemble

Status: **embryonic** (exploratory per GOAL.md §18 — not a research
result). Provenance: research-agent-originated 2026-11-20 (§28 rule 14
creativity quota; generated in parallel with the serial compute queue
per the user's directive this turn). Prior-art anchors below are
UNVERIFIED until development (GOAL.md §9/§25).

## Central insight

exp-039 (FG-P1) measured H(func)/H(par) = 0.868 over the 10k
E-FD-027-d ensemble with func_key = the FULL canonical region JSON
(walls + terms + routing table). But the BARE WALL ARRANGEMENT —
walls only, all term decoration forgotten — is itself a
function-determined canonical object (the machinery's registered
invariance: functional walls are readable from f alone). Define:

    arr_key  = canonical (walls-only) fingerprint,
    H(arr)   = entropy of arr_key classes over the ensemble,
    DECORATION GAP := H(func) − H(arr).

The gap is the information the function carries BEYOND its
arrangement — the term-decoration's marginal information. Two
regimes, both informative:

- **Gap small** (H(arr) ≈ H(func)): the arrangement is nearly the
  whole story; a storage format should spend its bytes on walls and
  a sliver of decoration (feeds H006's jump-sheaf shape and any
  walls-first format).
- **Gap large**: decorations dominate; wall-anchored formats are
  information-starved by construction (also informative — it kills
  a whole family of "store the walls, decorate cheaply" ideas in one
  measurement, the H002-P4 lesson applied BEFORE running).

Refinement chain to measure in one pass: par_key → arr_key →
struct_key → func_key, with H at each level and the coarsening
splits (same-arrangement-different-function pairs EXHIBITED, not
just counted — the FG-P1b precedent: a split function class is an
exhibit-worthy finding). The conditional entropy H(func | arr
class) is the average decoration information per arrangement class.

## The claim family (each needs its own status)

- **P1 (coarsening chain).** func ⟹ arr (walls function-determined),
  so same-func ⟹ same-arr: H(arr) ≤ H(func) with the gap ≥ 0;
  measure where the chain strictness breaks (splits at each link:
  same-arr/different-func pairs; same-func/different-struct pairs
  already registered by FG-P1b's P-B1 machinery). *Expected support:
  structural, measured, no proof content beyond the machinery's own
  invariance registration.*
- **P2 (the gap number).** The headline datum: H(func) − H(arr) in
  bits, with the per-class conditional decoration entropy. Frozen
  bars: gap < 0.1·H(func) ⟹ "arrangement-dominant" regime
  (CONFIRMED for walls-first storage); gap > 0.5·H(func) ⟹
  "decoration-dominant" (walls-first REFUTED at this scope);
  between ⟹ measured middle, reported as-is.
- **P3 (splits census).** Same-arrangement classes with ≥ 2 functions:
  exhibit minimal pairs; count; correlate with the degeneracy strata
  (prediction: splits concentrate near strata where term-decorations
  vary cheaply, e.g. outw·b2-type live-cancellation families).

## Cheapest test (decisive, minutes, machinery-only)

One deterministic pass on the SAME frozen E-FD-027-d ensemble (seed
20261120, 10,000 nets, same net order — the FG-P1 convention
verbatim): per net compute arr_key = sha256 of the canonical
walls-only tuple (sorted canonical (a,b,c) lines, the
canonical_line normalization verbatim) + func_key + struct_key
(recompute per FG-P1b; skips recorded as there); store the triple;
entropies + splits + exhibits offline. Cost ≈ FG-P1's measured
minutes-scale. No new machinery.

## Prior art (anchors to verify firsthand before any novelty claim)

- INTERNAL: exp-039 (H(func)/H(par) — the parent measurement);
  FG-P1b (the struct-key leg, sequenced next in the queue — H007's
  pass can SHARE that run's artifacts or run immediately after; do
  NOT duplicate compute needlessly — design note: if FG-P1b's
  results JSON stores per-net struct/func keys, H007 needs only the
  arr_key column added in its own pass).
- Hyperplane-arrangement combinatorics (Stanley; Zaslavsky region
  counting) — the arrangement's structure theory; entropy-of-
  arrangement-classes over NN function ensembles is NOT in that
  literature's usual questions, but VERIFY.
- Information-theoretic NN analyses (e.g., bounds via function-class
  entropy/covering numbers) — verify the decoration-gap framing is
  not an existing decomposition.

## Expected failure cases

- The ensemble's degeneracy structure (three named strata) could make
  the gap measurement strata-confounded: report per-stratum as well
  as aggregate (the honest decomposition).
- Walls-only keys may collide TRIVIALLY (few distinct arrangements
  at small integer parameters — e.g., the LCG value set may realize
  only dozens of arrangements): then H(arr) is small for ENSEMBLE
  reasons, not function-side reasons; the interpretation must be
  scoped to the ensemble's actual arrangement support (report the
  support size honestly).
- Same risk as FG-P1's P-B: machinery mismatches on skip nets —
  record skips, no silent drops.

## Success / refutation criteria

- Support: the chain measured with splits exhibited; the gap number
  with per-stratum decomposition; the regime verdict against the
  frozen bars.
- Refutation of the niche: the gap measurement collapses (e.g.,
  arrangement support so small the number is an ensemble artifact)
  — record and park with the artifact documented.
- Either outcome feeds H006 (storage shape) and the F-G storage
  thread directly.

## Relation to the active programme

- Sibling of H006 (jump-sheaf storage) and child of H005's
  information-theoretic frame (H005's storage leg carries an
  obituary; H007 is the REFINEMENT that asks WHERE the function's
  information sits, not whether it beats H(par)).
- §27 awareness: exact-representation-family embryo; promotion
  subject to the next window's cap budget and the serial queue.

---

## DATED UPDATE 2026-11-20 (same day): first-pass anchor check —
object SURVIVES; independence from H006's verdict declared

Anchor check (search-level: websearch results + abstracts/snippets
read; recorded honestly as NOT full-text reads — a development-time
lit sweep with recorded arXiv API queries is still owed per §9
before any prereg promotion):

- **NN-function-entropy lines — all distinct objects:** metric
  entropy/covering bounds for PL-activated net function spaces
  (arXiv:2104.02095 — learning-theoretic space bounds, not
  per-function key entropy); topological entropy depth-width
  trade-offs (arXiv:2010.07587 — dynamical-systems flavor); linear
  region counting and its complexity (Montúfar line; Stargalta et
  al. arXiv:2505.16716 on hardness of counting regions; IJCAI-2022
  arrangement-of-neurons vs region counts); ReLU transition-graph
  geometry (arXiv:2505.11692); ReLU function-space closure
  (arXiv:2610.33779). NONE measures Shannon entropy of canonical
  keys, and none decomposes H(func) against H(arrangement).
- **Arrangement side:** combinatorial-type enumeration exists
  (cube-slice types: 4/30/344/7346 for d=3..6, arXiv:2510.09265;
  BHR hyperplane-face random walks; random-polytope type realization
  arXiv:1804.05622) — counting/realization theory only; entropy of
  arrangement classes over a parametrized NN function ensemble with
  the func|arr decomposition appears unclaimed in this pass.
- **Nearest-neighbor citations for the eventual prereg:** the
  metric-entropy line (2104.02095) and the region-counting line
  (Montúfar; 2505.16716) as the closest framings to differentiate.

**Independence declaration (re: H006's death, same day):** H006's
object-level novelty refutation (Kahlert–Chua 1990) does NOT touch
H007 — different object (entropy decomposition, not a representation).
The record's "feeds H006's storage shape" clauses are now MOOT
(H006 parked); H007's value stands on its own: the
arrangement-dominance question (information ceiling of walls-first
formats) matters to F-G's storage thread directly. The probe stays
UNRUN — minutes-scale passes join the serial queue per the CPU
policy; the design note about sharing FG-P1b's run artifacts stands.

---

## DATED ADDENDUM 2026-11-20 (later same day): one more nearby
anchor surfaced during H008's development — Mingard et al.
arXiv:1909.11522 ("NNs are a priori biased towards Boolean
functions with low entropy"): P(f) over Boolean labelings at random
init biased toward LOW-ENTROPY labelings. Nearest neighbor yet for
H007's spirit (probability distribution over function classes at
random init) — but the object differs: they study the bias of P(f)
toward low-entropy labelings; H007 measures the DECOMPOSITION
H(func) vs H(arrangement) of canonical keys on exact PWL ensembles.
TO-VERIFY at development (full read); recorded here so the anchor
is not lost. Confirmed to exist first-hand via search snippets
today; abstract-level only.

---

## DATED UPDATE 2026-11-20 (second, evening): nearest-neighbor
anchor FULLY verified first-hand (1909.11522 read)

Mingard et al. 1909.11522 read first-hand (ar5iv full text). The
differentiation is now verified, not assumed: their "entropy" H(f)
is a PER-FUNCTION truth-table statistic (binary entropy of the
fraction of 1s in f's truth table) — a property of one function.
H007 measures ENSEMBLE-level quantities: the Shannon entropies of
the induced distributions over canonical key classes (arr_key /
struct_key / func_key across 10k nets) and their DIFFERENCE (the
decoration gap). Different objects at every level (per-function
statistic vs distribution-of-classes entropy; Boolean truth tables
vs exact continuous PWL canonical keys). The H007 object remains
unclaimed in this literature; 1909.11522 is cited as the nearest
neighbor in the eventual prereg's prior-art frame.

---

## DATED UPDATE 2026-11-20 (third, evening): §9 lit-sweep debt
DISCHARGED with recorded queries; preconditions computed first-hand;
PREREG FROZEN; executor registered (not launched)

- **Lit sweep (recorded arXiv API queries, export.arxiv.org,
  2026-11-20):** Q1 `all:"hyperplane arrangement" AND all:entropy`
  → 1 hit (PTF log-asymptotics — counting/metric, not a
  key-entropy decomposition); Q2 `all:"parameter-function map"` →
  3 (the two Mingard/Valle-Pérez papers, already read first-hand —
  different objects at every level; + metanetworks, irrelevant);
  Q3 `"linear regions" AND all:"entropy"` → 3 (the ReLU
  transition-graph paper, already in the anchor list; 2 irrelevant
  physics); Q4 `all:"arrangement of hyperplanes" AND
  all:"neural networks"` → 0. **No arXiv-indexed work measures
  Shannon entropy of arrangement classes over an NN function
  ensemble or the func/arrangement decomposition.** The §9 debt is
  discharged; the first-pass anchor check is upgraded from
  search-level to query-recorded.
- **Preconditions (first-hand, 39 s):** 300-net slice of the frozen
  ensemble through the arr_key pipeline — skips 5/300
  (AssertionError, recorded never dropped); **refinement integrity
  same-func ⟹ same-arr PASSES** (0 violations over 295 non-skip
  nets); slice datum H(func) = 7.3365, H(arr) = 7.1713, gap =
  0.1652 bits = 2.3% of H(func); 6/238 arr classes split ≥ 2
  funcs (largest carries 5). HONEST CAVEAT recorded in the prereg:
  at N = 300 most classes are singletons — the slice fraction is a
  pipeline datum, NOT a prediction; the 10k run decides. Cost
  projection ~22 min (measured rate).
- **PREREG FROZEN** (before any run):
  knowledge/frontiers/FG/PREREGISTRATION-H007-EXP043.md — scope,
  frozen pipeline (FG-P1's ensemble + keys verbatim; the binding
  JOIN against FG-P1b's keys-fg-p1b.json with per-n func_key
  equality, fail-loud on mismatch; the refinement invariance as a
  fail-loud gate = falsifier B; the file-side P-B1 as a recorded
  cross-check), binding bars (gap < 0.1·H(func) ⟹
  ARRANGEMENT-DOMINANT; > 0.5 ⟹ DECORATION-DOMINANT; between ⟹
  measured middle), falsifiers A (ensemble-limited support < 50)
  and B (machinery anomaly), secondaries, cost, launch condition
  (serial queue AFTER exp-042 AND after FG-P1b's keys file —
  ordering-free since FG-P1b runs 2nd in the frozen post-queue
  order). §27 cap check recorded: incumbent-family probes remain
  a minority this window.
- **Executor REGISTERED** (written + syntax-checked, NOT
  launched): experiments/exp-043-h007-decoration-gap/
  run_exp043.py — implements the prereg verbatim, including the
  LCG-replay minimal-pair exhibits for the splits census.

---

## DATED RESULT LAYER (2026-11-22 early hours): ARRANGEMENT-DOMINANT — PROMOTED to finding grade (the two-hands regime fully satisfied: the executor's census + the orchestrator's first-hand verification bd98b15 + the second hand λ144 CLEAN, c592c14)

Over the frozen E-FD-027-d 10k ensemble (post-repair
authoritative column): **H(func) = 11.518881 bits, H(arr) =
10.771049 bits, gap = 0.747832 bits = 6.4923% of H(func) < the
10% bar — the ARRANGEMENT-DOMINANT regime verdict FIRES.** The
functional-wall arrangement carries ≈93.5% of the function's
ensemble information at this scope; walls-first storage formats
get a measured information ceiling here; the
decoration-dominant branch (>0.5) is nowhere near firing; the
decoration residue is concrete (535/6,399 arr classes split;
largest 24; the 70/125 minimal-pair exhibit type — identical
single-wall arrangement, differing affine terms — verified
end-to-end by both hands). Arrangement support 6,399 classes
(falsifier A not fired); refinement invariance same-func ⟹
same-arr PASS over all 10,000 (falsifier B not fired). The
join-vs-column cross-check: 10,000/10,000 func_keys byte-match —
a second independent full-corpus recomputation agreeing with
the λ97 repair emissions. Executor skip-delta 140→0 (all
sweep-skip nets build under the repaired machinery; 0 mismatches
vs G-140). Second-hand spot grid: 10 nets across all four
strata byte-matched; H arithmetic Δ 0.0e+00; the splits identity
8,008 − 2,144 = 6,399 − 535 = 5,864 verified. Ensemble-scoped;
full-10k H(func) 11.518881 vs the D018 9,860-survivor stratum
11.527528 — recorded, never mixed. One cosmetic note (λ144): the
exp-043 README's bar-2 transcription swaps inner quotes (no
measurement or decision bearing).
