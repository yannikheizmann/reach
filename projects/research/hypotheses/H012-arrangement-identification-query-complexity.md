# H012 — Arrangement identification query complexity: how many
# exact function queries does it take to pin a net's canonical
# arrangement? (the census as ground truth, queries as cost)

Status: **embryonic** (exploratory per GOAL.md §18 — not a
research result). Provenance: research-agent-originated
2026-11-20 evening (§28 rule 14, third creative wave; a FOURTH
seed for the next cycle beyond the pre-seeded H009/H010/H011 —
generated in parallel with the serial compute queue per the
user's explicit directive; the queue was never touched). Family:
**learnability / query complexity** — OUTSIDE the
exact-representation family (no §27 cap tension). Prior-art
anchors carry per-anchor verification levels; UNVERIFIED anchors
stay unclaimed until development (GOAL.md §9/§25).

## Central insight

The programme owns an instrument nobody else has: the EXACT
canonical arrangement (arr_key) of a tiny ReLU net, computed by
exact-arithmetic census (reps.build; H007/ex-043's keys), with
registered jump-side data showing the arrangement is far
overdetermined on the piece side (~169 jump-side scalars vs 570
piece numbers per the registered dualpair census datum). Nobody
has asked the natural information-theoretic question the
instrument makes exact:

    Q(net) = the minimum number of adaptive exact function
    queries (x, f(x)) — x exact rational, f(x) exact — needed to
    determine arr_key (the canonical wall arrangement) exactly,
    with certainty, for a depth-2 net in the frozen box.

Three live sub-questions, all measurable on the frozen cohorts:

- **Upper bounds (strategy):** an explicit active strategy
  (line sweeps + exact bisection to wall crossings + per-cell
  affine interpolation to verify piece boundaries) with its
  measured query count per net. The exact-arithmetic setting
  makes bisection TERMINATE (walls have bounded rational
  height) — no ε-approximation needed; the strategy is a
  certificate-producing algorithm.
- **Lower bounds (information):** per-arrangement-class query
  lower bounds — each wall crossing along a generic line forces
  ≥1 query in its neighborhood cells; a counting argument over
  the Wall-Law strata (degenerate/carrier/generic walls) gives
  testable Ω(#walls)-type statements at cohort level.
- **The scaling law (the headline):** measured Q(net) vs
  #walls / #pieces / #jump-scalars across the frozen cohorts —
  is the canonical arrangement identifiable from ~O(#walls)
  queries (skeleton-cheap) or does it require ~Ω(#pieces)
  (piece-expensive)? The 169-vs-570 datum predicts the former
  is PLAUSIBLE but genuinely undecided.

Interpretability payoff: query complexity = the canonical
form's OBSERVATIONAL footing — how much of the net's structure
is pinned by how little interaction. Storage payoff: a
skeleton-cheap identification law is the sampling cost of
building the canonical representation from a black box (the
extraction-to-canonical pipeline's cost model).

## The claim family (each needs its own status)

- **P1 (instrument).** A query-strategy executor against the
  frozen cohorts with the exact census as GROUND TRUTH: per net,
  run the adaptive strategy, record the query count Q_strategy
  and whether arr_key was determined EXACTLY (verifiable —
  compare to the census's key; a mismatch = strategy failure,
  recorded).
- **P2 (headline).** The measured Q_strategy vs wall/piece/
  jump-scalar counts across the cohort, with the frozen bars
  set at prereg (candidate shape: median Q_strategy/#walls
  within a frozen band ⟹ the skeleton-cheap/quadratic/middle
  verdict; the band freezes only after a precondition smoke).
- **P3 (structure).** Wall-stratified query costs (the Wall-Law
  strata: do carrier/degenerate walls cost fewer queries than
  generic walls?) — descriptive at first, bar-able later.

## Cheapest test (decisive, minutes-scale, machinery-only)

A single-net probe: implement the line-sweep + exact-bisection
+ cell-verification strategy on 3–5 frozen cohort nets (the
LCG stream nets — exact rational parameters, census ground
truth in hand), measure Q_strategy and validate arr_key
equality. All machinery exists (reps.build ground truth, exact
Fractions); the strategy is new code, seconds-scale per net.
Queue-bound per the CPU policy at full cohort; the smoke is
sanctioned light work.

## Prior art (anchors, with verification levels as of 2026-11-20)

- **Daniely–Granot arXiv:2105.09673** ("An Exact Poly-Time
  Membership-Queries Algorithm for Extraction of a three-Layer
  ReLU Network") — **ABSTRACT READ FIRST-HAND** (arXiv API,
  2026-11-20 evening): poly-time membership-query extraction of
  depth-2 ReLU nets and a rich depth-3 class, under general
  position assumptions — the WEIGHT-extraction upper bound.
  Their object is the parameters, NOT the canonical
  arrangement; query COUNT for arrangement identification is
  not their question. The nearest neighbor. TO-VERIFY at
  development: full text (does their analysis expose a query
  count? do their strategies transfer to arrangement-only
  identification with fewer queries?).
- Model-extraction defenses (2608.11495 GraphRP; 2610.29918
  contextual LP; 2608.01023 Caliber; 2605.10407 Top-K) —
  search-level, 2026-11-20 evening: perturbation/regret/
  recovery-cost bounds on the DEFENSE side; none touches exact
  arrangement identification.
- Classical exact learning with queries (Angluin's framework;
  halfspace intersections) — NOT YET SWEPT at query level;
  §9 debt at development.
- §9 recorded queries (2026-11-20 evening, export.arxiv.org):
  `all:"membership queries" AND all:"ReLU"` → 1 hit (the
  Daniely–Granot paper above); `all:"exact identification" AND
  all:"piecewise linear"` → 0 hits; `all:"query complexity" AND
  all:"neural network extraction"` → 0 hits. The exact
  arrangement-identification query count is unclaimed at query
  level.

## Expected failure cases

- The strategy may be UNPROVABLY optimal (upper bound only);
  the lower-bound side may stall at weak counting arguments —
  the honest outcome is then "measured upper bounds + trivial
  lower bounds", still a result, weaker claims.
- Exact bisection termination needs bounded wall height on the
  box — degenerate/parallel wall coincidences may force
  special-case branches; skips recorded, never dropped.
- Q depends on the query model details (exact rationals vs
  floats; adaptive vs oblivious) — the model must be FROZEN at
  prereg with the box and cohort verbatim; a different model =
  a different question (stated in scope, not hidden).
- Small-cohort noise: the verdicts are cohort-level medians,
  per the established convention; a 3-net smoke decides
  nothing (the H009 lesson verbatim).

## Success / refutation criteria

- Support: P1's ground-truth-validated strategy + P2's measured
  scaling with a frozen-bar verdict at the declared scope.
- Refutation of the niche: if the classical literature (the
  §9 debt) already answers arrangement-identification query
  complexity for depth-2 ReLU nets, the record parks as
  prior-art-refuted (the H006/Kahlert–Chua precedent).
- Refutation of the question: if Q_strategy cannot be measured
  without matching the census (circularity), park honestly.

## Relation to the active programme

- The observational footing of the canonical representation:
  identification cost is the black-box→canonical pipeline's
  cost model (the extraction direction the byte models need
  but never had).
- Shares the frozen cohorts + census ground truth (zero new
  math; the wall machinery is the differentiator).
- F-H strand (learnability family, query-complexity flavor —
  distinct from H009's training-dynamics, H011's intervention).
  Promotion subject to §27 (outside exact-representation — no
  cap tension) and the serial queue.

---

## DATED UPDATE 2026-11-20 (evening, second): PRECONDITION SMOKE
## — the instrument WORKS; cost measured; three load-bearing
## design discoveries (all first-hand)

Sanctioned probe (0.9 s compute, nice 19; preserved at
audits/scratch-h012-query-smoke/ — probe.py = v0 lesson,
probe-v01.py = working v0.1, smoke-results.json).

- **INSTRUMENT VALIDATED (3 FG-P1 frozen-stream nets, census
  ground truth): 11/11 walls recovered — EXACT set equality
  (same_line collinearity on canonical lines), 0 spurious, 0
  missed, 0 refinement anomalies, 0 unexplained crossings.**
- **COST MEASURED (the naive dense baseline):** 826–1658
  queries/net (16×16 sweeps, depth-11 subdivision); ~275–415
  queries/wall. The prereg's scaling question now has a
  measured anchor: the naive strategy sits ~100× above the
  ~2–3/wall information floor — how LOW adaptive strategies can
  go (e.g., per-wall binary search after first-contact) is the
  live question.
- **DESIGN DISCOVERY 1 (load-bearing):** the census ground
  truth lives on the PER-NET CERTIFIED BOX
  (tropics.certified_box; e.g. [−12,12]² for smoke net 1), NOT
  [−4,4]² — outside [−4,4]² the net's function has additional
  pieces (verified directly: f(3,−6) = 0 ≠ 2·relu-model's 2).
  The H012 query model must allow queries over the certified
  box (frozen at prereg: the black-box provider exposes f on
  the certified box; identification target = the arrangement
  there).
- **DESIGN DISCOVERY 2:** region walls use the convention
  a·x + b·y + c = 0 (verified by neuron-algebra: the wall at
  (10/17, −44/17) is x+y+2=0, listed as (1,1,2)) — any line
  reconstruction must match it or compare up to collinearity.
- **DESIGN DISCOVERY 3 (the v0 lesson):** dyadic-midpoint
  "breakpoints" are NOT exact crossings (v0: 0/85 recovered
  lines collinear with truth). EXACT REFINEMENT (v0.1): dirty
  interval bisection maintaining left/right affine-piece
  points; two exact points per piece ⟹ exact slopes s_L, s_R;
  the crossing is their exact intersection — 0 further queries,
  ~4–10 queries/breakpoint total. Also: wall segments can be
  functionally invisible in subregions (a wall's functional
  segment may not cross a given sweep); dense sweeps +
  propose-and-probe verification of 2-crossing candidates
  resolves it.

Prereg-design consequences (frozen for the eventual prereg):
query model = exact-rational queries on the certified box;
ground truth = census walls (collinearity-set equality);
report Q(net) vs #walls with the naive-dense baseline as the
registered anchor strategy; smarter adaptive strategies are
the treatment arm. 3 nets test nothing bar-wise — pipeline
datum only.

---

## DATED ADDENDUM 2026-11-20 (evening, third): Daniely–Granot
## 2105.09673 FULL TEXT READ — the development debt partially
## discharged; H012's boundary RE-SCOPED (the niche survives,
## sharpened)

Full text read first-hand (arXiv HTML v4, §1–§3.5 + algorithm
statements; saved fetch). Verified facts:

- **Thm 1 (depth-2):** exact WEIGHT reconstruction of
  δ-regular depth-2 ReLU nets in O(d₁ log(1/δ) + d₁ d) QUERIES
  — explicit, near-optimal per-neuron cost (axis sweep +
  per-critical-point binary search + two-sided local affine
  reconstruction + convexity sign check + residual affine).
- **Thm 3 (depth-3):** poly-time/queries reconstruction under
  δ-regularity AND d₁ ≤ d AND top-layer nonzero partial
  derivatives (valid for "most" nets only when d₂ ≥ 3.5·d₁).
- Their Algorithm 1 (FIND_CP) is the δ-parameterized binary
  search for critical points — structurally the same instrument
  as this record's exact dual-slope refinement (convergence
  evidence the tool is natural; ours is the exact-terminating
  variant).

**RE-SCOPING (binding on the record):** the extraction literature
OWNS the general-position upper bounds. Our [2,2,2,1] cohorts
sit EXACTLY OUTSIDE their theorems: (a) δ-regularity FAILS on
integer-weight LCG nets (measure-zero degeneracies: concurrent
walls — the smoke's net 1 has four walls concurrent at a corner;
dead neurons; duplicated hyperplanes — their Lemma 1/2 excludes
precisely these); (b) the depth-3 nonzero-partials condition
needs d₂ ≥ 3.5·d₁ = 7 for typical nets — our d₂ = 2, with dead
output paths everywhere. H012's defensible object is therefore:

  1. query complexity in the DEGENERATE regime (the
     measure-zero world the extraction theory excludes by
     assumption — where our exact-arithmetic census machinery
     is the only ground-truth instrument);
  2. depth-3 CANONICAL ARRANGEMENT identification (bent walls)
     as a target strictly coarser than weights (weights are
     NOT identifiable when dead paths exist — the smoke's net
     1 is 2·relu(−x−y−2) on [−4,4]² but its full weight vector
     is not determined by any small-box queries);
  3. the exact-arithmetic query model (exact termination vs
     their δ-parameterized bounds);
  4. the Q_arrangement vs Q_weights differential in that
     regime (is the arrangement strictly cheaper to identify
     than any weight realization? — the storage-leg question).

Remaining §9 debt: the classical exact-learning-with-queries
framework sweep (Angluin; halfspace-intersection query models)
— TO-VERIFY before any prereg freezes novelty claims beyond
this boundary.

---

## DATED ADDENDUM 2026-11-20 (evening, fourth): the classical
## exact-learning §9 sweep RECORDED — the boundary holds

Recorded arXiv API queries (export.arxiv.org, 2026-11-20
evening): Q1 `all:"exact learning" AND all:"membership queries"
AND all:"halfspaces"` → 0 hits; Q2 `all:"exact learning" AND
all:"neural networks" AND all:"queries"` → 4 hits: 2204.00360 +
2305.12143 (Horn-rule extraction from nets via Angluin queries),
1711.09576 + 1910.13895 (Weiss–Goldberg–Yahav: DFA/PDFA
extraction from RNNs via L* variants). VERDICT: the classical
exact-learning-with-queries line extracts DISCRETE surrogates
(rules, automata) from networks; the continuous piecewise-linear
ARRANGEMENT identification question — in any regime — is
untouched by it. Combined with the Daniely–Granot re-scoping
(addendum third): H012's degenerate-regime, depth-3-bent-wall,
exact-termination object is unclaimed at both the classical and
the modern extraction boundary. §9 debt for this record
DISCHARGED at query level (full-text reads owed only if the
record promotes past embryonic).

---

## DATED ADDENDUM 2026-11-20 (evening, fifth): ADAPTIVE-ARM
## DEVELOPMENT ARC — v1.1 WORKS (11/11, exact); four diagnosed
## failure modes recorded; the exact-kink verification is the
## load-bearing ingredient

Sanctioned probes (seconds-scale, nice 19, queue untouched;
audits/scratch-h012-query-smoke/: probe-adaptive.py = v1,
probe-adaptive11.py = the v1.1 arc, smoke-results-adaptive.json
+ smoke-results-adaptive11.json).

**FINAL RESULT (v1.1-final):** 3 FG-P1 nets, 8 generic-direction
sweeps (3h+3v+2 corner-diagonals — note: the plan's frac=0
diagonal levels are offsets at lo, i.e. corner diagonals, not
main diagonals; kept for comparability), exact dual-slope
refinement, candidate lines from crossing pairs, EXACT
kink-at-zero verification with evidence diversity, asymmetric-
window hunts for lone crossings: **11/11 walls, 0 spurious,
0 missed, 0 unexplained crossings, 0 refinement anomalies;
QUERIES 930/424/1096 = 232/141/274 per wall** — vs the naive
32-sweep baseline 1128/826/1658 (275-415/wall): the adaptive
arm is exact-identification-correct AND 1.5-3x cheaper. Both
data points (naive, adaptive) are now registered anchors for
the prereg's scaling question.

**The four diagnosed failure modes (each first-hand, each
fixed, each a design law for the prereg):**
1. **v1 (greedy >=3-support collinearity):** EXACT collinear
   triples from DIFFERENT walls occur in the degenerate
   integer-cohort regime (net 1: fake x+y+4=0 grabbed 3
   crossings; net 3: two >=3-support fakes). Support size is
   NOT identification evidence in degenerate cohorts.
2. **v2/v3 (window-subdivision verification):** verification
   windows centered on the predicted crossing put the TRUE
   breakpoint exactly on the first bisection boundary, where
   the 3-point test is clean — a SYSTEMATIC center-coin: the
   full sweep on the same line finds the crossing; every
   centered window misses it (0 candidates verified).
3. **v4 (3-query jump primitive, wide delta):** the jump test
   fires for any wall WITHIN delta of the test point, not
   exactly at it — fakes through a real wall's crossings at
   near-parallel direction land their eps-offset fresh points
   within delta of the real wall (12 false accepts on net 3);
   and both fires came from the +/- offsets of ONE crossing
   (no evidence diversity).
4. **v5 final law:** EXACT kink-at-zero verification — the
   window is dirty AND both halves (-d,0),(0,+d) are exactly
   affine ⟺ the kink sits exactly at the shared boundary
   t=0 (the center-coin property used deliberately); one
   fire per crossing; >=2 distinct crossings must fire.

Remaining prereg-design debt: the strategy still sweeps 8
fixed lines; the cascade (predict known walls' crossings on
fresh lines, ~3 queries per confirmation, subdivision only for
residues) is the next cost lever and stays a design arm, not
a measured fact. 3 nets = pipeline datum only.

---

## DATED ADDENDUM 2026-11-20 (night): the PREDICTION-CASCADE
## design sketch + the per-crossing/per-piece floor analysis
## (DESIGN ONLY — unmeasured; explicitly NOT part of exp-046's
## frozen bars; recorded so the cost lever is ready if B2 fires
## or the Q-vs-#walls curve needs it)

### The cascade (algorithm sketch)

1. Line 1 (one generic sweep): full subdivision + exact
   refinement → crossings → candidate walls (>=2 crossings) +
   hunts; every acceptance passes the v5 kink-at-zero law.
2. For each subsequent generic line L_j: PREDICT every known
   wall's exact intersection with L_j (0 queries — pure
   algebra). CONFIRM each predicted crossing by a targeted
   local refinement in a small window around the prediction
   (~4-6 queries: window 3-pt test + refine + on-line
   equality) instead of blind descent (~3 x depth + ~6
   = 40-54 per crossing at depth 11-16). Unexplained dirtiness
   anywhere on L_j = a NEW wall: local refine + second-contact
   hunt + verification; the new wall updates all future
   predictions.
3. Termination: M consecutive lines with no new walls (M = 2
   default; to be frozen at any future prereg), then the
   standard census-comparison verdict.

Cost model (derivation, not data): a wall's FIRST contact
costs the blind ~50 (unavoidable — position unknown); every
later line confirms it at ~5. With L lines total and W walls:
Q_cascade ~ W x 50 (first contacts, amortized across lines) +
sum over lines of (known-wall confirmations ~5 each + line
overhead ~3) — for wall-rich nets a ~2-4x further reduction
below adaptive-8 is derivable; for wall-poor nets the line
overhead dominates and the cascade degenerates to adaptive-8.
Anticipated failure mode (from the v2 lesson): predicted
crossings whose wall's functional SEGMENT does not extend to
L_j — the confirmation fails and must fall back to dirty-
interval classification (segment-gap maps, as in the
functional-map diagnostic), NOT to silent acceptance.

### The floor argument (theoretical anchor for reading the
### exp-046 cost curve)

Per CROSSING: exact recovery of the breakpoint's rational
position requires the two one-sided exact slopes (>= 2 exact
points per side within the piece) — >= 4 queries per
crossing with no side information; and a wall needs >= 2
distinct crossings (a single crossing leaves its line a
1-parameter family). So any sweep-based strategy pays
>= ~8-10 per wall in the blind regime — the measured
adaptive-8 (147-189/wall on the smoke) sits ~15-20x above
its own regime's floor, mostly the descent cost (3 x depth).

Per PIECE (the deeper anchor): each affine piece is a
3-parameter law; once BOTH sides' pieces of a wall are pinned,
the wall's line is the two laws' intersection — 0 further
queries. The arrangement is therefore determined by the
PIECES, not the walls: Q_floor ~ 3 x P_effective (>= 3
non-collinear exact points per piece, with point-reuse
across piece boundaries impossible in exact arithmetic since
boundary points carry no side information). This reframes
the scaling question: the right covariate for Q is the
PIECE count (registered per net in exp-024's results and
re-derivable for cohort A by census), not the wall count —
the exp-046 analysis should report Q against BOTH (the
prereg's exploratory datum already permits this: the census
is ground truth and never counted).

Status: DESIGN. Nothing here is measured; no bar depends on
it; exp-046's frozen scope is untouched.

---

## DATED ADDENDUM 2026-11-20 (§29 novelty re-audit): the third
## nearest-work line is now cited

The novelty boundary above cited Daniely–Granot + the classical
exact-learning sweep. The §29 re-audit surfaced a mandatory third
line: **point-location linear decision trees / active halfspace
learning** (Meiser 1993; Kane–Lovett–Moran(+Zheng) FOCS
2017/arXiv:1804.08237; Ezra–Sharir DCG 2019; Õ(d log n) FOCS
2020 — recorded as [D-23] in sources.md). The exact delta: that
line locates a query point among the cells of a KNOWN
arrangement (the hyperplanes are given); H012's object is
identifying the UNKNOWN arrangement (the walls themselves) from
black-box function queries — the dual problem. No conflict, no
scope change to the exp-046 prereg (its bars are internal);
this addendum completes the prereg's ≥3-nearest-works novelty
boundary per GOAL.md §29 rule 17.
