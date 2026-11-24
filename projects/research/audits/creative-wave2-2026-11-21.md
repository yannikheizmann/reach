# CREATIVE WAVE 2 — outside-family embryo proposals (§28 quota)

Date: 2026-11-21. Author: creative-worker subagent, wave 2 (generative role; no
record edits outside this file). Status of everything below: **EMBRYONIC —
no claims, no statuses.** The orchestrator adversarially filters; survivors go
through the standard prereg pipeline (H0xx record, probe, second hand).

Context verified against: GOAL.md §26–§29 (esp. §28 rule 14 outside-family
mandate, §29 rule 15–17 novelty standard), STATE.md (2026-11-20 night head),
hypotheses/PORTFOLIO.md (H001–H012, E1–E15), knowledge/frontiers/
NOVELTY-SCAN-LOG.md tail (CE-B spot-check, F-CDL/F-CMW/F-BENCH re-audit
2026-11-21), FRONTIERS.md (F-A..F-H). Cohort/instrument: the 28 certified
[2,2,2,1] nets with exact Fractions machinery at
experiments/exp-018-exact-rep-efficiency/reps.py (W1 = I; certified boxes,
per-net wall sets, cell structure, zero-certificate machinery).

Dead/staged lines avoided (per brief): walls-as-storage/efficiency at trained
scale (exp-024 falsified), cross-rung d2_min monotonicity, CE-A pocket-distance,
CE-C 10× cost premise, EC-DT/RENTT trees; and existing H-records H001–H012
(esp. H004 distill-and-verify, H005/H007/H010 entropy/AIT, H008 pocket tilt,
H009 training dynamics, H011 intervention, H012 identification query
complexity).

---

## 0. Candidates KILLED BY THE §29 SCAN BEFORE PROPOSING (scan-first discipline)

**K-1. Certified adaptive simplicial-mesh surrogate** (certified-approximation
family; the natural "obvious" idea: store a coarse triangulation of the box +
vertex values, with the exact wall-distance field giving certified L∞ error).
KILLED: the object is anticipated on all sides. (a) Geißler et al. 2013
adaptive PWL interpolation adding max-error points (surveyed in
https://arxiv.org/html/2503.10405v2, "Optimization techniques for modeling
with piecewise-linear functions"); (b) Certified Adaptive Triangulation
Sampling (CATS), MDPI Algorithms 2026 — adaptive simplicial PWL with a
*direct interpolation certificate*
(https://www.mdpi.com/1999-4893/19/6/476); (c) optimal triangulations with
prescribed L∞ error (Pottmann line, https://arxiv.org/abs/2604.04026v1);
(d) ReLU nets as certified/approximate surrogates is itself an active
certification genre (e.g. Grimstad et al., ReLU surrogates in MILP,
https://optimization-online.org/wp-content/uploads/2019/07/7276.pdf). The only
residual delta (exact-Fractions certificates from the net's own wall geometry,
cohort N(ε) census) is a measurement, not a representation contribution, and
it re-enters through H004's already-staged instrument anyway. Killed.

**K-2. The "identity book"** (algebraic family: represent a trained net by the
set of low-complexity functional equations it exactly satisfies — invariances,
equivariances, linear identities like f(x)+f(−x) ≡ c). KILLED at object level:
symmetry/equivariance discovery from trained nets is an occupied line —
(a) LieSD 2025, "Symmetry discovery for different data types" — discovers
invariance AND equivariance Lie-group symmetries *from trained networks*
(https://zhouchenlin.github.io/Publications/2025-NEUNET-LieSD.pdf,
https://www.sciencedirect.com/science/article/pii/S0893608025003600);
(b) AtlasD, ICML 2025, automatic *local* symmetry discovery
(https://icml.cc/virtual/2025/poster/44805); (c) LieGAN
(https://arxiv.org/html/2302.00236v4) and SymmetryGAN
(Phys. Rev. D 105, 2022, https://link.aps.org/doi/10.1103/PhysRevD.105.096031)
— equivariance discovery from data; (d) L-conv
(https://arxiv.org/abs/2109.07103). A rational-arithmetic replay of their
scope is not a new family. Residual (recorded for wave 3, not proposed):
NON-group functional identities — additive separability, odd/even-type
decompositions — are outside LieSD's charter; the separability leg survives
below as W2-D precisely because it is a decomposition, not a symmetry.

**K-3. Query-indistinguishability quotient** (q-query metric structure over
the model space) — DROPPED without scan as rehash-adjacent to H012
(exp-046 covers black-box identification cost; pairwise distinguishability is
a sub-question of identification). The orchestrator would filter it for the
same reason.

---

## Candidate W2-A — "Net-as-iterate": exact iterative-root factorization of ReLU nets

Suggested record: H013 (orchestrator's call). Family: **dynamical-systems /
algebraic (semigroup factorization)** — outside the exact-representation
family.

**(1) Central insight.** Treat f not as a region/arrangement object but as an
element of the semigroup of PWL self-maps of the certified box, and ask the
factorization question: does there exist a *shallower* (or equal-width,
half-depth) weight-tied net g with g∘g = f exactly (an iterative square; more
generally g^∘K = f)? The representation is the factorization witness
(g, K) — a "one step of dynamics, repeated" object. It preserves the function
exactly (exact function-identity standard, the programme's), and when it
exists it changes the *shape of the description*: depth-K iterates are stored
once and the storage story becomes bytes(g) vs bytes(f) = roughly 1/K, with
evaluation cost unchanged (two evaluations of a half-depth net ≈ one of the
full net).

**(2) Measurable-benefit claim + scope.** Two legs. (i) Boundary theory (the
honest likely leg, in the walls programme's post-exp-024 scope): a census of
WHICH trained/random functions are exact iterates of shallower maps — the
"iterable pocket" — with the same census-machinery grade as the K≤2 completion
census; an M010/M011-style forced-structure theorem is plausible (e.g., a
necessary parallel-pair or fixed-point signature for iterates). (ii) Storage,
scoped to the pocket only: if f = g∘g with g verified, storage = bytes(g)
(strictly smaller), compute neutral. Scale: the 28-net certified cohort first
(the only place exact claims are cheap); larger nets only via the boundary
theorem. Exactness standard: exact function identity on the certified box,
Fractions throughout.

**(3) Cheapest falsifiable probe (seconds-scale, machinery-only).** A
necessary-condition battery, exact, per cohort net, no solving:
(a) *Wall-set self-similarity signature*: if f = g∘g and W_g is g's fold set,
then W_g ⊆ W(f) AND g(W_g-piece preimages) ⊆ W(f) — i.e. f's certified wall
set must contain a subset together with its g-image; check the certified wall
sets for any decomposition into two "half-generation" classes (28 nets,
combinatorial check on ≤17 walls each — seconds).
(b) *Slope-algebra condition*: every distinct cell-slope J of f must factor as
J = B·B′ with B, B′ from g's (≤4) slope set; in particular the far-field
affine slope A of f must be a product of two elements of a 2-generator set —
weakest form: A admits a real square root compatible with ReLU folding
(exact 2×2 rational-canonical-form test — seconds).
If (and only if) some net passes the battery, escalate to a constructive exact
solve over Fractions for g — that is a minutes-scale design and would be
REGISTERED, not run, per the brief.

**(4) §29 scan (≥3 nearest works, one-line deltas).**
- "Iterative square roots of functions" (ETDS 2022, arXiv:2105.02171,
  https://arxiv.org/abs/2105.02171) — non-existence characterizations for
  general self-maps; delta: no architecture constraint, no ReLU/PWL-net
  family, set-theoretic.
- Iterated Narrow Networks (arXiv:2611.02840, Nov 2026,
  https://arxiv.org/abs/2611.02840) — weight-tied nets x_k = N(x_{k−1}) for
  Turing completeness/verification; delta: CONSTRUCTS iterates, never asks
  whether a given arbitrary net factors as one — the inverse problem is
  unclaimed there.
- Looped/weight-tied transformer line ("Inside the Loop", arXiv:2610.24135;
  dynamical phase selection, arXiv:2608.26556) — training-time looping
  benefits; delta: training regime, not exact factorization of a fixed net.
- Fixed points of iterated PWL nets (arXiv:2405.09878,
  https://arxiv.org/html/2405.09878v1) — counts fixed points of iterated
  nets; delta: forward dynamics, no factorization.
- Neural ODE (Chen et al. 2018) — continuous-time limit; different object
  (no discrete iterate identity).
Verdict: **scoped-novel at scan level** — the given-net factorization question
is unclaimed in every located neighbor; nearest formal machinery (iterative
roots) exists in 1D interval-map form only.

**(5) Not a rehash.** No H-record touches composition factorization or
iterates; no dead line does (exp-024 killed walls-as-efficiency at trained
scale, not iterate factorization; the K≤2/K≤3 census concerns spanning by
hinge-product libraries, a *different* decomposition — sum-of-atoms vs
composition-of-maps). The F-B tropical line arithmetizes forward evaluation,
not factorization.

**(6) Honesty line.** Fastest falsification: the necessary-condition battery
(3a)+(3b) kills all 28 cohort nets in seconds — then the storage leg is dead
at cohort scale (leaving only the boundary-theory leg, which itself must then
produce a theorem or park); second falsifier: even when roots exist, bytes(g)
≥ bytes(f) because the factor g's wall structure is more complex per layer.

---

## Candidate W2-B — Exact moment fingerprint: nets as linear functionals on polynomials

Suggested record: H014. Family: **information-theoretic / algebraic-invariant**
(comparison instrument), explicitly NOT the H005/H007/H010 entropy-key line
(see (5)).

**(1) Central insight.** On the certified box B, a net f defines the exact
rational moment sequence M_f(α) = ∫_B x^α f(x) dx, computable in closed form
per cell (f is PWL ⇒ ∫ polynomial × affine per cell is exact rational
arithmetic). Because polynomials are dense and f is continuous, the full
moment sequence determines f exactly on B: the representation is the sequence
itself, and any single moment inequality between two nets is a *cell-free
certificate of functional difference* — identity checking without arrangement
extraction. What it preserves: f exactly (in the limit), and at finite order a
canonical, parameterization-free separating fingerprint.

**(2) Measurable-benefit claim + scope.** Interpretability/comparison only, at
cohort scale, exact-arithmetic standard: (i) a canonical identity/
distinction instrument (two nets equal iff all moments agree — checkable to
any finite order as a one-sided filter); (ii) storage IF the minimal
separating moment vector at cohort resolution costs fewer bytes than
bytes_region/bytes_dag. Honest scope: NO compute leg (moments do not evaluate
f) — stated up front to avoid the exp-024 error mode.

**(3) Cheapest falsifiable probe (seconds-scale).** For all 28 cohort nets,
compute exact moments up to bidegree (say) M=8 (per-cell integration with the
reps.py cell machinery, Fractions): (a) minimal M at which all 28×27 pairs
separate; (b) byte cost of that minimal separating vector vs the frozen
bytes_region/bytes_dag columns. If separation needs the equivalent of the
full parameter count, or bytes exceed bytes_region, the fingerprint has no
standalone value. Design question to REGISTER (minutes-scale if pursued):
whether a layer-recursive exact integration exists that avoids composite
arrangement extraction (first-layer folds only, per-region affine closed
forms) — the probe above does NOT depend on it.

**(4) §29 scan (≥3 nearest works, one-line deltas).**
- Generative Moment Matching Networks (Li & Malik, ICML 2015,
  https://proceedings.mlr.press/v37/li15.pdf) and Moment Matching Distillation
  (Salimans et al., https://arxiv.org/abs/2406.04103) — statistical/loss-side
  moment matching for training; delta: approximate, sample-based, never an
  exact canonical encoding of a fixed function.
- Moment Varieties of Measures on Polytopes (arXiv:1807.10258,
  https://ar5iv.labs.arxiv.org/html/1807.10258) — exact rational moments of
  *measures* on polytopes; delta: object is a measure, not the function's
  integral moments as a net fingerprint.
- Moment ambiguity in robust stochastic optimization (arXiv:2609.31090,
  https://arxiv.org/html/2609.31090v2) — limits of knowing a distribution
  through its exact moment sequence; delta: decision-theoretic limits, no
  function-representation use.
- Classical backdrop (not a link-neighbour but the math anchor): the Hausdorff
  moment problem / determinacy of continuous functions; path signatures
  (Chen's iterated-integral identity, rough-path school) — exact canonical
  moment-type encodings of *parametrized paths*, not scalar fields on a box.
Verdict: **scoped-novel at scan level** — the exact rational moment encoding as
a per-net canonical fingerprint with byte accounting is unclaimed; the
underlying mathematics is classical (must be stated as such).

**(5) Not a rehash.** H005 asks a source-coding *lower bound* (H(type) vs
H(params)); H007 measures the H(func)−H(arrangement) decoration gap on
ensemble keys; H010 regresses ensemble measure against canonical byte models.
None of these is the moment sequence of the individual function; the moment
object is orthogonal to key-entropy and to the byte models. Not exact-family:
no arrangement is stored, and the instrument works (as a filter) without cell
knowledge in principle.

**(6) Honesty line.** Fastest falsification: moments are a *weaker* invariant
than the function at any finite order, so the probe is the whole game — if
minimal separating M at cohort scale is large (≥ param count) and bytes
≥ bytes_region, the candidate is dead as a representation and survives only as
a mildly cheaper distinction filter, which the orchestrator should then
reject. Secondary risk: the layer-recursive integration design question
collapses to "you need the full arrangement anyway" (probe (3a) is immune to
this; the design leg is not).

---

## Candidate W2-C — The comparison key: a net as its induced order type on a canonical anchor set

Suggested record: H015. Family: **combinatorial / information-theoretic**
(order structure, not regions).

**(1) Central insight.** Fix a canonical finite rational anchor set A on the
certified box (same grid for every net — canonicality comes from the box, not
from the net; avoids anchor-set non-canonicity). Represent f by its induced
total preorder ⪯_f on A: x ⪯ y ⟺ f(x) ≤ f(y), computed with exact Fractions.
The object preserves exactly everything downstream of *comparisons* on A:
threshold queries, which-input-wins questions, anchor-level counterfactual
ordering, monotonicity violations — a strictly coarser but *complete* answer
to that entire query class. As a representation it is finite, lossless for its
query class by construction, and function-identity-invariant.

**(2) Measurable-benefit claim + scope.** Interpretability at cohort/small-net
scale (the human-facing object is a ranking, not a region complex), plus a
storage question with a clean falsifier: does the order key, encoded
canonically (sorted ranks + tie structure), cost fewer bytes than
bytes_region, and does it separate the cohort as sharply as the func_key
column does? Exactness standard: exact comparisons; the *losslessness claim*
is definitional for the anchor query class and must be scoped honestly (NOT
lossless for the function — a grid-coarsening trap analogous to E-028-d is
flagged in the prereg if promoted).

**(3) Cheapest falsifiable probe (seconds-scale).** Extract exact order keys
for all 28 nets on the shared certified-box rational grid: (a) pairwise
separation matrix vs the func_key separation; (b) canonical byte encoding vs
bytes_region/bytes_dag; (c) compressibility (rank-vector entropy, Zipf-style
tail — reuses the exp-039/exp-043 byte-model tooling). Both bad outcomes kill:
keys fail to separate (many functions, one order type) OR keys separate but
cost more bytes than the region form.

**(4) §29 scan (≥3 nearest works, one-line deltas).**
- Goodman–Pollack order types (classical combinatorial geometry) — order
  types of *point configurations*; delta: function-induced order on a fixed
  anchor set, not geometric realizability of point orders.
- "Bayes-sufficient representations in supervised learning"
  (arXiv:2606.04045, https://arxiv.org/html/2606.04045v1) — general
  ℓ-sufficiency factorization theory; delta: our claim is a concrete exact
  finite object with byte accounting, not an abstract sufficiency condition;
  must cite as the framing nearest neighbor.
- "Anchor Points: Benchmarking Models with Much Fewer Examples" (EACL 2024,
  https://aclanthology.org/2024.eacl-long-95.pdf) — compresses the
  *benchmark* onto anchor examples; delta: opposite direction (evaluate on
  anchors) — we compress the *model's comparison behavior* into a canonical
  object.
- Ranking-by-classifier literature (e.g., naive Bayes ranking, Zhang,
  http://www.cs.unb.ca/~hzhang/publications/NBRanking.pdf) — uses a model's
  scores to rank *inputs*; delta: never proposes the induced order as the
  stored representation.
Verdict: **scoped-novel at scan level** — no located work treats the induced
comparison order as a canonical representation object with exactness/byte
accounting; the sufficiency framing exists abstractly and must be stood on.

**(5) Not a rehash.** Not exact-region (no cells stored); not H005/H007/H010
(entropy of keys ≠ order structure); not H012 (identification cost, not a
stored object); not the exp-024 storage line (the comparison is against the
frozen byte columns, with no claim about trained-scale inference efficiency —
that dead line stays dead).

**(6) Honesty line.** Fastest falsification: the probe's leg (a) — order
types on the shared grid are too coarse (≥2 cohort nets with distinct
func_keys share an order key) while simultaneously leg (b) shows no byte win;
then the object answers only threshold queries worse than the region form and
dies. The one-line killer: "the order key is both lossier AND bigger."

---

## Candidate W2-D — Exact additive-separability census: nets as sums of univariate functions

Suggested record: H016. Family: **functional-equation / certified-structure**
(algebraic family; the surviving non-group residual of killed K-2).

**(1) Central insight.** The additive-separability equation f(x₁,x₂) =
g₁(x₁) + g₂(x₂) is checkable EXACTLY for PWL f: it holds iff the mixed second
difference Δ₁Δ₂ f ≡ 0 on the box, and Δ₁Δ₂f is itself PWL — so the zero check
is exactly the programme's existing zero-certificate machinery (per-cell
witness verification, no sampling; immune to the E-028-d grid-slip trap).
The representation, when it holds, is the pair of univariate PWL maps
(g₁, g₂) — each stored as breakpoints+slopes (1D storage, no arrangement at
all), evaluated by two lookups, and drawn as two curves (full human
readability). What it preserves: f exactly, at (generically) a fraction of
the bytes.

**(2) Measurable-benefit claim + scope.** All three legs simultaneously, but
*only inside the separable pocket*: storage (univariate breakpoint encodings
vs bytes_region), compute (2 one-dimensional evaluations), interpretability
(GAM-style plots, exact not approximate). The census question — how big is the
pocket, trained vs random, and how does the *certified distance to the
additive family* distribute (‖Δ₁Δ₂f‖_∞ as a non-separability certificate
strength) — is the boundary-theory leg that survives even if the pocket is
empty. Scale: 28-net cohort (random side) + exp-024's trained cohort as the
random/trained differential when its artifacts are readable; exact standard
throughout.

**(3) Cheapest falsifiable probe (seconds-scale).** Per cohort net: compute
Δ₁Δ₂f exactly (cell-wise; Δ₁Δ₂f is PWL with the same or coarser cell
structure) and certify zero / measure ‖Δ₁Δ₂f‖_∞ exactly. Output: separable
fraction (random cohort) + exact certificate values. Trained-cohort pass is
minutes-scale (reads exp-024's frozen nets — REGISTER as design, do not run
now). Kill condition visible in seconds if even the degenerate-pocket nets
(exp-028's collapsed/degenerate family, where separability is most plausible)
are non-separable AND the distance spectrum is degenerate.

**(4) §29 scan (≥3 nearest works, one-line deltas).**
- Neural Additive Models (Agarwal et al., arXiv:2004.13912,
  https://arxiv.org/pdf/2004.13912) — builds additive nets by architecture;
  delta: never *tests* an arbitrary trained net for exact separability, never
  certifies.
- Neural interaction detection (Tsang, Cheng & Liu, arXiv:1705.04977,
  http://arxiv.org/abs/1705.04977) — detects interactions from learned
  weights heuristically; delta: weight-reading, approximate, no exact
  on-box certificate; plus Friedman–Popescu's H-statistic line (Ann. Appl.
  Stat. 2008) — sampled statistical interaction strength, not exact.
- GAM theory (Hastie–Tibshirani; classical) — the estimation framework;
  delta: fitting additive models ≠ deciding additivity of a fixed function.
- The interaction-explainability line's own 2026 survey work (e.g.
  arXiv:2611.11224, https://arxiv.org/html/2611.11224v1) — discusses
  interaction *complexity* effects on explainability; delta: still no exact
  separability decision procedure for fixed nets.
Verdict: **scoped-novel at scan level** — exact certified separability
census/decision for trained ReLU nets with byte accounting is unclaimed;
the approximate and architectural sides are heavily occupied and must be
stood on, not re-run.

**(5) Not a rehash.** Not H008 (pocket tilt measures gradient-jump constancy
on walls; this measures a global functional equation — different instrument,
different object, though both may land in "trained nets are more structured
than random"); not H004 (no surrogate fitting — the check is exact
identity/distance to an exactly-defined family); not H006 (no sheaf); not the
exact-region family (the representation when true is arrangement-FREE). The
exp-024 differential cohort is used as substrate only.

**(6) Honesty line.** Fastest falsification: the seconds probe shows 0/28
separable, near-zero variance in ‖Δ₁Δ₂f‖_∞ (no informative distance
spectrum), and the trained-cohort design (when later run) confirms the same —
then the pocket is empty at every scale tested and the candidate parks as a
one-line negative. Secondary risk: the pocket is exactly the degeneracy
pocket (all collapsed nets separable, no generic net ever) — then it is a
corollary of known degeneracy theory rather than a new family, and the
orchestrator should fold it into F-C's boundary theory rather than open a
frontier.

---

## Summary for the orchestrator

| ID | one-line object | family | probe cost | scan verdict | biggest risk |
|----|-----------------|--------|-----------|--------------|--------------|
| W2-A | given net = exact iterate of shallower map | dynamical/algebraic | seconds (necessary-condition battery); constructive solve = registered design | scoped-novel | all 28 fail battery → only boundary leg left |
| W2-B | exact rational moment sequence as canonical fingerprint | info/algebraic-invariant | seconds | scoped-novel (math classical) | minimal separating M ≈ param count, bytes ≥ region |
| W2-C | induced order type on canonical anchor set | combinatorial/info | seconds | scoped-novel | lossier AND bigger than region form |
| W2-D | exact additive-separability census + certificates | functional-equation/certified-structure | seconds (cohort); trained pass = registered design | scoped-novel (approx. side occupied) | pocket empty or = known degeneracy pocket |
| K-1/K-2/K-3 | mesh surrogate / identity book / query quotient | — | — | KILLED (anticipated / anticipated / H012-adjacent) | — |

All four survivors are outside the exact-representation family (rule 14),
cheap-probe-first (a falsifier firing is success), and none rehashes a dead
or staged line. Suggested next actions if any survive adversarial filtering:
H0xx records with these scan tables embedded (rule 15–17), seconds-scale
probes on the 28-net cohort, both-way bars preregistered before any run.

**[DATED ERRATUM 2026-11-21 (the λ89 §29 novelty re-audit, CATCH-1 —
cosmetic): the §W2-B scan line "Moment Matching Distillation
(Salimans et al., arXiv:2406.04103)" paraphrases the title. The
actual title, fetched first-hand by λ89 and re-verified by the
orchestrator: "Multistep Distillation of Diffusion Models via
Moment Matching" (Salimans, Mensink, Heek, Hoogeboom, 6 Jun 2024).
The attached content claim (moment matching as a distillation
loss; approximate/loss-side; never an exact canonical encoding of
a fixed function) is ACCURATE and stands. The H014 record itself
cites the bare arXiv id without the paraphrase — no record edit
required.]**
