# H003 — Jump-vector identification of the wall skeleton from random probes (Hough/RANSAC for kink lines)

Status: **embryonic** (exploratory per GOAL.md §18 — not a research result).
Provenance: **user-intervention-originated** (2026-11-20, §28 creativity quota,
"C" directive); family = statistical identifiability / computational
geometry / computer-vision line detection. Prior-art anchors below are
UNVERIFIED until the record is developed (GOAL.md §9/§25) — verify before
relying on any novelty claim here.

## Central insight

The wall arrangement is a property of the FUNCTION alone (the machinery's
registered invariance), but the machinery extracts it from PARAMETERS. A
black-box alternative: ReLU nets are continuous and piecewise-affine, so the
gradient jump across a functional wall is a RANK-ONE object —

    ∇f⁺(x₀) − ∇f⁻(x₀) = c·n̂,   c ≠ 0, n̂ = the wall's normal,

for any point x₀ ON a functional wall (same-parent kink; continuity forces
the jump to live along the normal). So ONE probe pair straddling a wall
(x, x+εu) with both gradients read exactly yields the wall's NORMAL
DIRECTION exactly (the jump vector's direction), and a handful of crossings
of the same wall LOCATE the line/hyperplane. This is the Hough/RANSAC
mechanism (vision: detect lines from noisy edge samples) applied to the
skeleton — but with exact arithmetic the "noise" vanishes and only SAMPLING
sparsity remains.

The trade-off currency is CONFIDENCE, not exactness: N random probes
identify the skeleton with recall/precision that improve with N, with a
stated probability 1−δ — no parameter access, no exactness claim, a
sampling theory for the interpretability object itself.

## The claim family (each needs its own status)

- **P1 (jump-vector lemma).** For a [·,·,·,1] ReLU net on a box in ℝ^d, at
  every point of every FUNCTIONAL wall (a wall that separates two distinct
  realized affine terms somewhere along its line — the machinery's wall
  minimality), the one-sided gradient difference is nonzero and parallel
  to the wall's normal. DEAD walls (kink-cancelled, jump = 0) are invisible
  — which is exactly right for canonicity: they do not separate terms.
  *Expected support: elementary* (continuity + rank-one kink structure);
  cheapest test: hand-verify on the frozen 419-net census wall taxonomy +
  the ν-family (exp-013 machinery), including the kink-cancel strata
  (F-26.2's ν=1 class) where the lemma predicts invisibility.
- **P2 (d=2 identifiability curve).** With N uniform random ε-diameter
  probe pairs, ε ≪ wall separation, every functional wall of a cohort net
  is detected (recall 1) once N ≳ C·(box area)/(ε·total wall length)·
  W·log(W/δ); precision 1 by clustering jump directions (exact directions
  cluster perfectly unless two walls are exactly parallel — measure the
  near-parallel confusions). Cheapest test: the 28-net LCG cohort, exact
  ground truth from the frozen machinery (wall lists), exact-arithmetic
  probe pairs, recall/precision vs N at ε ∈ {1/4, 1/8, 1/16}. Falsifier
  firing = success: e.g., near-parallel walls merging, or interior wall
  SEGMENTS (the line is located but its active extent is not — segment
  extent needs cell-level probes; state what "identify" means: full lines
  first, segments as a refinement).
- **P3 (the anti-curse observation — the potential novelty).** Unlike
  interpolation (H002's n^(−1/d) curse), wall detection is codimension-1:
  the ε-tube measure of a wall is Θ(ε) in EVERY dimension d (area vs
  volume, both scale as ε^1 relative), so the probe budget for full
  skeleton recall scales like the WALL COUNT, not exponentially in d —
  up to the cost of locating hyperplanes (d independent crossings each)
  and clustering in direction space. If this survives prior-art search
  (change-point/kink estimation in high-d; active boundary estimation),
  it is a genuinely different sampling theory from H002's, and it
  sharpens H002: extract the skeleton FIRST (cheap, no curse), THEN read
  per-cell affine maps locally. Cheapest test: the d=2 curve (P2) + a
  dimension-scarcity argument written down; a d=3 toy only if P2 lands.
- **P4 (trained-scale barrier).** With float parameters, minimum jump
  magnitude c_min vs probe ε and finite differences: the practical
  identifiability threshold. State it as a measurable quantity on exp-024's
  trained nets (their certified W values give the scale). Not run until
  P1–P2 land.

## Prior art (anchors to verify firsthand before any novelty claim)

- Change-plane / ReLU boundary estimation: literature on estimating
  "change planes" in piecewise regression (e.g., "change-plane analysis"
  in epidemiology — Richardson et al; ReLU kink estimation in the
  interpretability literature). **Anchor-verify first.**
- Hough transform / RANSAC line detection (classical vision) — the
  mechanism being stolen (GOAL §4).
- One-bit/gradient-free identifiability: exact learning with membership
  queries (Klivans–Servedio-style), ReLU learning lower bounds (Goel et
  al.) — the SQ/lower-bound side that P3 must survive.
- The machinery's own witness-gradient read-off (exp-038 repair layer)
  is the exact-arithmetic cousin: it READS affine maps from witness
  gradients; H003 reads WALLS from straddling pairs. Interchangeability
  IN from F-A/F-C.

## Expected failure cases

- Near-parallel / concurrent walls (the certified cohort is FULL of triple
  points — exp-037's obstruction geometry): clustering may merge distinct
  walls with close normals; near-concurrent walls share crossing samples.
  Measure, don't assume away.
- Wall SEGMENT extent (a line is located but its functional extent is
  not): the skeleton's geometric layer is identified but not its carving
  into cells.
- ε too large vs wall separation: a pair straddles TWO walls; jump is the
  sum — a false direction. Requires ε ≤ min wall separation/2 (a known
  input to the bound, honest assumption).
- d≥3 location cost and direction-space clustering with finitely many
  samples: P3's optimism may die at the clustering step, not the tube
  measure.

## Success / refutation criteria

- Support: the P2 curve reaches recall 1 / precision 1 on the cohort at a
  measured N ≈ C·W²·log W / ε with the constant C reported, and the P3
  codimension argument survives anchor verification.
- Refutation: a cohort wall class systematically invisible or
  mis-clustered at every feasible N (record, park; the ν-family's
  kink-cancel invisibility is a PREDICTED exclusion, not a failure —
  dead walls are not canonical objects).
- Either outcome is a legitimate portfolio result (GOAL §13).

## Prior-art update (2026-11-20, websearch-verified at abstract level)

- **Rolnick & Kording, "Reverse-Engineering Deep ReLU Networks" (ICML
  2020)** — the closest prior art: recovers a ReLU net's structure from
  query access, leveraging that region boundaries are ReLU switch sets
  (they find critical points by following activation-change directions
  and RECOVER WEIGHTS). H003's differentiation must be stated against
  this: H003 does not recover parameters; it identifies the wall
  SKELETON as a canonical function-side object, with the sampling
  complexity (recall/precision vs N, the codim-1 anti-curse claim) as
  the measured object. Anchor-verified 2026-11-20 (abstract); first-hand
  read required before any probe prereg.
- **Change-plane regression literature** (Richardson et al, JASA 2018;
  Bayesian change-plane regression, arXiv:2604.23851; scalable
  nonparametric change-plane with random features, arXiv:2610.13290) —
  the statistical family: estimating hyperplanes where a regression's
  law changes. The jump-vector lemma (exact normal from ONE straddling
  pair, no local fit) is the structural lever these methods lack, but
  the GOAL is established prior art. Verified at abstract level.
- **Estimation/comparison of linear regions** (IJCAI 2022; Sattelberg
  et al 2023 "Locally linear attributes of ReLU networks") — empirical
  region estimation exists; positioning: none of these claims the
  confidence-bounded skeleton identification problem.

## Rolnick–Kording first-hand read (2026-11-20, abstract level; full
## text deferred to probe development — PDF fetch unsupported by the
## current toolchain)

Positioning refined against the abstract (PMLR v119, pp. 8178–8187):
- Their object: RECONSTRUCT the network's architecture, weights, and
  biases (up to isomorphism) from outputs — the PARAMETER side.
  Mechanism: dissect the region-boundary set into components
  associated with particular neurons, then recover each neuron's
  weights. Access is active/exact (critical-point search on
  boundaries).
- H003's object is DIFFERENT: the wall SKELETON as a function-side
  canonical object, never recovering parameters; the measured
  quantity is the RANDOM-SAMPLING complexity (recall/precision vs N
  at fixed ε, confidence 1−δ). The two are complementary: their
  "frequently possible" caveat and our dead-wall invisibility point
  at the same obstruction (dead neurons leave no boundary signature).
- The rank-one jump lemma itself is NOT claimed novel — it is
  classical continuous-PWL structure (implicit in hinge/tropical
  treatments). The candidate novelty is its role as a ONE-STRADDLING-
  PAIR sufficient statistic (the normal, exactly, from a single
  pair) driving a sampling-complexity theory for the skeleton, plus
  the codim-1 anti-curse claim (P3) and the dead-wall = canonical-
  filter identification.
- Consequence for the probe design (FG-P2 candidate): the cohort
  comparison must report BOTH (a) skeleton recall/precision vs N and
  (b) the parameter-recovery-free claim: verification against the
  machinery's wall lists WITHOUT any intermediate parameter
  reconstruction.

## DATED UPDATE 2026-11-20: the Rolnick–Kording first-hand read is
## COMPLETE; the prereg gate CLEARED

Full text read first-hand via the ar5iv HTML mirror of arXiv:1910.00744
v2 (= the ICML 2020 PMLR v119 pp. 8178–8187 version; abstract page also
fetched directly). Facts verified first-hand, replacing the
"abstract level" caveats above:

- Their object IS full PARAMETER recovery: architecture, weights,
  biases, up to permutation + scaling isomorphisms (their §3.1;
  Theorems 1–3). Their boundary components B_z are PER-NEURON,
  parameter-side objects; their algorithm dissects the boundary set
  INTO neurons and reads weights off bends — the opposite direction
  from H003's function-side skeleton.
- Their access model is ACTIVE + exact: random line SEGMENTS for
  candidate generation, but boundary LOCATION is binary search
  (PointsOnLine), hyperplane INFERENCE is local regression
  (InferHyperplane), and layer recovery follows boundaries across
  intersections (ClosestBoundary). Their own query bound (§5.1) is
  parameter-scaled and active: O(n_in · Σn_i · log n_1) for layer 1.
  The paper contains NO passive sampling-complexity statement (the
  only passive ingredient is "a long random line hits a fixed
  hyperplane with probability 1" — a coupon-collector observation
  feeding their ACTIVE line budget, not a recall/precision-vs-N
  theory with confidence 1−δ).
- Degeneracy handling: they ASSUME/EXCLUDE it — the "Linear Regions
  Assumption" (§3.2, with the Hanin–Rolnick caveat that it fails
  under whole-layer zeroing), a measure-zero exclusion in every
  theorem, and their §5.2 four co-boundary non-intersection cases
  (weights undetermined = additional isomorphisms). They do not
  CLASSIFY the degenerate regime. Our programme does (the folded F-D
  classification: three named codim-1 strata; ERRATUM E-027-audit).
  Consequence recorded for P1: their "additional isomorphism" cases
  should manifest in H003 as invisible/ambiguous walls — our
  degeneracy classification makes TESTABLE PREDICTIONS about their
  exclusions.
- Robustness: they note the method is "not robust to ... adding
  noise" — exact-arithmetic dependent, as H003's exact probe stage is
  (P4 remains our float-barrier leg).
- The jump-vector lemma (one straddling pair → exact normal) is NOT
  their primitive: their InferHyperplane needs O(n_in) queries per
  boundary point plus regression. The lemma itself remains
  deliberately unclaimed as novel (elementary continuity + rank-one
  structure); what is H003's to win or lose is the PASSIVE
  identifiability theory (P2's curve, P3's anti-curse) around it.

NET POSITION (after the gate): unchanged in substance, sharpened in
statement — H003 = the passive/probabilistic, function-side,
confidence-denominated complement of their active/exact,
parameter-side reconstruction. No prior-art collision found at the
level of P2/P3's measured object (recall/precision vs N at
confidence 1−δ for the canonical wall skeleton).

PREREGISTRATION WRITTEN (before any run): knowledge/frontiers/FG/
PREREGISTRATION-FG-P2.md (FG-P2: the P1+P2 legs; cohort = the frozen
exp-037/038 28-net census; ε-ladder {1/4, 1/8, 1/16}; first-hand
preconditions computed and recorded there: 146 on-box walls, 142
functional, min parallel separation 1/6). Run is GATED on a serial-
queue slot after the frozen post-queue order (λ77 → FG-P1b → λ78 →
λ79).

---

## DATED ADDENDUM 2026-11-20 (§29 novelty scan, P3's adversarial
## leg): the passive/active ReLU learning-theory line verified —
## P3's claim scoped against it

Claim-phrased scans run ("passive learning ReLU network exact
recovery from random samples query complexity boundaries";
"estimating change surface high dimensional piecewise regression
sampling rate"). All abstracts read firsthand this day. The
mandatory three (now cited wherever P2/P3 novelty is stated):

1. **Bakshi–Jayaram–Woodruff, "Learning Two Layer Rectified
   Neural Networks in Polynomial Time" (COLT 2019, PMLR 99)** —
   under Gaussian input marginals, noiseless PASSIVE random
   samples recover two-layer ReLU weights EXACTLY in strongly
   polynomial time (with full-column-rank U* and non-degeneracy
   assumptions). Consequence: "passive + exact + polynomial" is
   KNOWN at the parameter-recovery level for two-layer nets —
   H003's P3 must never be phrased as the first passive exact
   recovery result. Delta: their object is the PARAMETERS (rank
   assumptions, degeneracy excluded); ours is the canonical
   function-side WALL SKELETON with a measured recall/precision-
   vs-N confidence theory, degenerate regime INCLUDED and
   classified (dead-wall invisibility is a predicted exclusion).
2. **Chen–Gollakota–Klivans–Meka, "Hardness of Noise-Free
   Learning for Two-Hidden-Layer Neural Networks" (NeurIPS
   2022)** — superpolynomial SQ lower bounds for learning
   two-hidden-layer ReLU nets under Gaussian inputs EVEN
   NOISE-FREE. H003's cohort substrate is [2,2,2,1] — exactly
   this depth class. Consequence: P3's anti-curse claim is
   scoped to the EXACT-ACCESS model (exact gradient pairs at
   chosen points — a strictly stronger oracle than SQ), and must
   be stated as such; it is NOT a passive-PAC sample-complexity
   claim. No contradiction (different access model), but the
   hardness line is mandatory context.
3. **Diakonikolas–Kane–Ma, "Robust Regression of General ReLUs
   with Queries" (NeurIPS 2025)** — the modern active-vs-passive
   separation: passive poly(d,1/ε) vs d·polylog(1/ε) with
   queries, with pool-based active lower bounds Ω̃(d/ε). The
   query-complexity bookkeeping culture H003's P2 curve joins;
   neither their object (single-ReLU regression error) nor their
   measure (label complexity) is the wall-skeleton recall.

Also re-checked: the high-d change-POINT localization literature
(JMLR/PMLR line) is temporal/index-ordered, not spatial change-
surfaces — the change-PLANE regression anchors already in this
record (Richardson et al.) remain the statistical nearest.

**NET VERDICT (scoped-novel):** the exact-gradient,
confidence-denominated, canonical-skeleton identification
problem (P2's measured curve + P3's codim-1 tube-measure
observation in the exact-access model, degenerate strata
included and classified) remains unclaimed. The surrounding
landscape (passive exact recovery at depth 2; SQ-hardness at
depth 3; active/passive separations) is now cited as context.
P3's prose in this record is hereby SCOPED: replace "a genuinely
different sampling theory" with "a different sampling question
within the known passive/active landscape — skeleton recall in
the exact-access model". No prereg bar changes (FG-P2's bars are
internal); this addendum completes the ≥3-works novelty boundary
per GOAL.md §29 rule 17.

---

## Dated addendum — 2026-11-20 (night): FG-P2 executor + first-hand
## verification results (probe-grade, pre-launch)

Executor WRITTEN + VALIDATED, REGISTERED NOT LAUNCHED:
experiments/exp-041-fg2-jumpvector-skeleton/run_fg2.py (8
interpretation notes in the header, recorded BEFORE any launch).
First-hand verification (net_eval-only scratch,
audits/scratch-exp041-verify/) recorded in the exp-041 README:

1. GROUND-TRUTH ERRATUM (vs the FG-P2 prereg's frozen sampler
   note): nets 2 and 9 have NO dead on-box walls (all on-box
   walls verified functional with exact perpendicular jumps; net
   2's 7th wall genuinely off-box) — the "4 dead (nets 2/9/17/19)"
   shrinks to nets 17/19 (both verified zero-jump everywhere
   sampled).  Exact pass supersedes per the prereg's own honesty
   path.
2. The STRICT P1 bar WILL FIRE on the run: zero-jump subsegments
   ON functional walls are real and common (14/6/3 on nets 2/3/5,
   exact (0,0) jumps) — the elementary lemma is false-as-stated;
   corrected form visible: nonzero perpendicular jumps on the
   FUNCTIONAL EXTENT, dead walls zero everywhere (nets 17/19
   verified).  Adjudication at the run per the prereg's FLAW
   path (GOAL §13: the firing is a RESULT, not a failure).
3. Exact 28-net parallel-distance census: d_min = 1/6 (nets 1, 4)
   CONFIRMED exactly (ε = 1/16 parallel-safe on all 28); erratum
   2: the "next smallest 3/5 (net 22)" claim is wrong (true order
   1/3 net 20, 3/8 net 29, 2/5 net 30, 4/9 net 23, 5/11 net 27,
   6/11 net 7, …); sharpened stress prediction per the prereg's
   own clause: ε = 1/4 predicted precision-loss set {1, 4, 20, 29,
   30, 23, 27} (d < 2ε), ε = 1/8 stays {1, 4}.

No bar or scope change; queue order unchanged (λ77 first on
exp-038b landing).  These are probe-grade records for the run's
adjudication, not findings.

## DATED RESULTS LAYER (2026-11-21, D023): exp-041 FINAL

exp-041 (FG-P2) landed and was ADJUDICATED-FINAL via λ90 (D023,
commit fc08193; repair layer in experiments/
exp-041-fg2-jumpvector-skeleton/README.md). Verdicts at the frozen
scope (28 exp-038 nets, ε-ladder {1/4, 1/8, 1/16}, N=6400):

- **P1**: the elementary lemma is FALSE AS STATED (piece merging:
  zero-jump subsegments on functional walls, 28/28 nets); the
  CORRECTED statement — nonzero perpendicular jump exactly on the
  FUNCTIONAL EXTENT (union of nonzero-jump subsegments), zero on
  dead walls — holds on every sample of every net, independently
  confirmed by λ90's table-free value-level oracle (485 points).
- **P2-recall**: at the certified rung the bar FAILED on 3/144
  walls (nets 2/24/27, all at ε=1/16 only; ℓ_func = 1.000/2.561/
  1.203) — but the REFUTED branch (systematic undetected class)
  does NOT fire: the misses are the corrected coupon model's own
  tail (λ_wall = N·ℓ_func·ē_wall/A over the 48-point direction
  lattice, miss = P(Poisson ≤ 1) from the ≥2-vote cluster minimum;
  expected 2.32–2.39 cohort-wide vs 3 observed, P(≥3) ≈ 0.41 —
  net 2 wall 4 is the rank-1/144 risk wall). The F8 expected-miss
  census was REFUTED (two errors: constant ε vs ē; P(0) vs P(≤1)).
  Corrected sizing: N ≳ 15,827–16,314/ℓ_func at ε=1/16 (λ₀ = 6.638);
  finer ε TRADES localization against small-ℓ_func detectability
  (λ ∝ ε at fixed N — all three misses detected at 1/4 and 1/8).
- **P2-precision**: the registered bar HOLDS — precision=1 on all
  28 nets at ε=1/16, zero spurious. Coarse-rung spurious (17
  lines/14 nets at 1/4, 3 at 1/8) recorded and attributed; net 7
  belongs in the ε=1/4 stress set (see the correction below).
- Correction to the probe-grade census above (λ90 CATCH-4, verified
  first-hand): net 7's separation is 4/11 (not 6/11) and net 3's
  is 4/7 (not 7/11); the ε=1/4 predicted precision-loss set is
  therefore {1, 4, 7, 20, 23, 27, 29, 30} — net 7 observed with
  spurious at 1/4 ✓.

Status: ANSWERED-AT-SCOPE (E) — the passive jump-vector skeleton
identification WORKS at the certified rung for walls with
ℓ_func ≳ 2.5 (N ≈ 6400, ε = 1/16: precision 1, recall 1 on that
subpopulation), with the coupon sizing law now DERIVED and
machine-verified rather than assumed. Negative sub-results
registered: P1-as-stated false (corrected); recall bar honest
failure on small-extent walls; F8 refuted.
