# PREREGISTRATION H007/EXP-043 — the decoration gap: H(func) −
# H(arrangement) over the frozen 10k ensemble (walls-only key,
# refinement-chain integrity, splits census)

Written 2026-11-20, BEFORE any run. Binding bars below. Probe-grade
(first-hand execution acceptable; any FINDING-level claim requires
the second hand per the standing regime). Hypothesis record:
hypotheses/H007-decoration-gap.md (seeded, anchors verified
first-hand — nearest neighbors 1909.11522 / 1805.08522 read in full,
both coarse-grained-labeling objects, distinct at every level).

## Scope (binding)

Measured object: the decoration gap H(func) − H(arr), where
func_key = sha256 of the FULL canonical region (FG-P1's convention
verbatim: walls + terms + routing table of reps.build) and arr_key =
sha256 of the walls-only canonical tuple (sorted [[str(a),str(b),
str(c)]] over the region's canonical line set — all term decoration
forgotten), both over the frozen E-FD-027-d ensemble (LCG seed
20261120, 10,000 nets, FG-P1's net construction and order verbatim).
No claims beyond this ensemble and this parametrization. The
arrangement here is the FUNCTIONAL WALL SET as delivered by the
machinery (its registered invariance: functional walls are readable
from f alone) — no parameter-side claims.

## Preconditions (computed first-hand BEFORE freezing; 39 s slice
## smoke + recorded arXiv API sweep)

- **300-net slice smoke** (light work, single pass): pipeline runs
  (machinery via run_fd27, rp/reps); skips 5/300 (AssertionError —
  the machinery's registered skip class; recorded, never dropped);
  **refinement integrity same-func ⟹ same-arr PASSES** (0 violations
  over 295 non-skip nets); slice datum H(func) = 7.3365 bits,
  H(arr) = 7.1713 bits, gap = 0.1652 bits = **2.3% of H(func)**;
  6/238 arr classes split into ≥ 2 func classes, the largest carries
  5. HONEST CAVEAT: at N = 300 most classes are singletons, so the
  slice UNDERSTATES both entropies and its gap fraction is a
  pipeline datum, NOT a prediction — the 10k run decides (its
  collision structure is the measurement).
- **Cost projection:** measured 39 s / 300 nets → ~22 min for 10k
  (single core; exact wall-clock recorded at run time).
- **Lit sweep DISCHARGED with recorded queries** (arXiv API,
  export.arxiv.org, 2026-11-20; URLs verbatim):
  - Q1 `search_query=all:"hyperplane arrangement" AND all:entropy`
    → totalResults 1: "Logarithmic asymptotics for polynomial
    threshold functions" (counting/metric asymptotics of PTF
    classes — not a key-entropy decomposition).
  - Q2 `search_query=all:"parameter-function map"` → 3: the two
    Mingard/Valle-Pérez papers (read first-hand; coarse-grained
    labeling objects — different at every level) + "Quasi-Equivariant
    Metanetworks" (irrelevant).
  - Q3 `search_query="linear regions" AND all:"entropy"` → 3: the
    ReLU transition-graph paper (already in the anchor list) + 2
    irrelevant physics papers.
  - Q4 `search_query=all:"arrangement of hyperplanes" AND
    all:"neural networks"` → 0.
  **Conclusion:** no arXiv-indexed work measures Shannon entropy of
  arrangement classes over an NN function ensemble or the
  func/arrangement entropy decomposition. The first-pass anchor
  check (H007 record, dated) is thereby upgraded from search-level
  to query-recorded status.

## Frozen pipeline

Executor: experiments/exp-043-h007-decoration-gap/run_exp043.py.
Machinery loaded via run_fd27 (rp, reps — fg_p1b's convention
verbatim). Ensemble: LCG(20261120), v() = F(next(g) % 5 − 2), net
[2,2,2,1] with layers (W1,b1),(W2,b2),(outw,[0]), n = 1..10000 in
order. Per net: region = reps.build(net)["region"]; exceptions
counted by type (skips recorded, never silently dropped); func_key
= sha(region) (FG-P1 verbatim); arr_key = sha(sorted walls-only
tuple). **JOIN (binding):** load FG-P1b's keys-fg-p1b.json
(exp-039; per-net rows (n, par_key, func_key, struct_key)) and
verify per-n func_key equality — ANY mismatch = convention-drift
anomaly: record, FAIL LOUD, abort the analysis (no silent
reconciliation). par/struct keys are taken from the file (the
recorded design note: SHARE FG-P1b's run artifacts, do not
duplicate compute). Also verify the file-side refinement
same-func ⟹ same-struct (FG-P1b's P-B1 object) as a recorded
cross-check.

Outputs: entropies H(func), H(arr) over the non-skip 10k
distribution; gap := H(func) − H(arr) (chain rule: the conditional
decoration entropy H(func | arr class)); arrangement support size
(distinct arr classes) reported honestly (the expected-failure
guard: if support is tiny, H(arr) is ENSEMBLE-limited and the
verdict is scoped as such); splits census: same-arr classes with
≥ 2 func classes — count, size distribution, minimal-pair EXHIBITS
(net indices + shared wall tuple + differing terms), the largest
classes exhibited first.

**Refinement-chain integrity CHECK (registered as a machinery
finding if violated):** same-func ⟹ same-arr must hold exactly
over all 10k. A violation is NOT a measurement — it is an
invariance anomaly in the machinery itself and fails the probe
loudly.

## Registered predictions + binding bars (from the H007 record,
## frozen)

- **gap < 0.1·H(func)** ⟹ ARRANGEMENT-DOMINANT regime: the wall
  arrangement carries ≥ 90% of the function's ensemble information;
  walls-first storage formats get a measured information ceiling at
  this scope (CONFIRMED for the F-G storage thread).
- **gap > 0.5·H(func)** ⟹ DECORATION-DOMINANT: walls-first formats
  are information-starved by construction; the "store the walls,
  decorate cheaply" family is killed at this scope (the H002-P4
  lesson applied prospectively).
- **Between** ⟹ the measured middle, reported as-is, no rounding
  to either story.

Registered secondaries (reported, no bars): skip census by type;
split-size distribution; per-stratum decomposition conditional on
cheap derivability (any stratum split must be declared at analysis
time with its derivation recorded — no post-hoc strata); the
singleton fraction (how injective the ensemble is at each key
level).

Falsifiers (pre-registered; firing is a successful probe):
- **A (ensemble artifact):** arrangement support so small (e.g.
  < 50 distinct classes over 10k nets) that H(arr) is
  ensemble-limited, not function-limited → the gap number is
  scoped to the ensemble and the niche records the artifact.
- **B (machinery anomaly):** any refinement-chain violation → the
  probe fails loudly; the machinery's invariance registration gets
  an ERRATUM before any entropy claim.

## Cost accounting + launch condition (CPU policy, binding)

~22 min projected (measured rate); single core; serial queue slot.
LAUNCH CONDITION: AFTER exp-042 (the current queue tail) AND after
FG-P1b has produced keys-fg-p1b.json (FG-P1b runs 2nd in the
frozen post-queue order, so this is ordering-free). §27 cap check
(recorded): H007 is exact-representation-family-adjacent; this
window's incumbent-family probes (exp-043 + FC-P4) remain a
minority against the outside-family set (FG-P1b, FG-P2, exp-042).
Results: experiments/exp-043-h007-decoration-gap/results/ +
README layers; findings → H007 dated updates + the F-G storage
thread; any FINDING-level claim requires the second hand.
