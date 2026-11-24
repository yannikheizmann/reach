# NOVELTY RE-AUDIT — 2026-11-20 (the §29 mandate; adversarial, claim-phrased)

Trigger: the user's independent literature check found the
knowledge base stating the exact-extraction line is trees-only
(Aytekin 2022, RENTT 2025) — FALSE/STALE. Exact closed-form
region extraction of PLNNs exists since 2018 (OpenBox). This
report is the per-claim adversarial re-audit, run the same day,
with every search phrased FROM THE CLAIM (not from the project),
including the terminology variants the user listed. All web
fetches below were read firsthand THIS session (not from memory);
OpenBox was fetched at full-text level (arXiv:1802.06259 HTML),
Preto–Finger at abstract+listing level, the others at
abstract/extended-snippet level as noted.

Verdict vocabulary (§29): **novel / scoped-novel /
anticipated-by / contradicted** (the last = the claim as recorded
is wrong and gets corrected; findings are retitled, never
deleted, §13).

---

## Claim 0 — "Exact extraction of a PLNN is mature and TREES-ONLY
## (EC-DT → Aytekin 2022 → RENTT 2025)" (knowledge/map.md §1)

**Verdict: CONTRADICTED (as recorded). Corrected same day.**

Queries run: "OpenBox exact region representations piecewise
linear neural networks Chu KDD 2018 closed form local linear
classifiers"; "RRS 2019 rule set neural network region extraction
OpenBox builds on"; "Chu Pei rule set 2019 KDD neural network
interpretability exact regions local linear"; "complexity
regional representation piecewise linear neural network
empirical study regions versus parameters".

The three nearest published works + exact deltas:

1. **OpenBox — Chu, Hu, Hu, Wang, Pei, "Exact and Consistent
   Interpretation for Piecewise Linear Neural Networks: A Closed
   Form Solution", KDD 2018, pp. 1244–1253, DOI
   10.1145/3219819.3220063; arXiv:1802.06259 (v2 2019-09-12)**
   [fetched full-text HTML this session]. Establishes: PLNN ≡ a
   set of LOCAL LINEAR CLASSIFIERS (LLC = linear classifier F_h
   + convex polytope P_h); Theorem 4.1: each activation-
   configuration region P_h is a convex polytope given by 2N
   linear inequalities; the LLC set is computed in CLOSED FORM
   per configuration; Algorithm 1 enumerates the ACTIVE subset
   from training instances. EXACT and CONSISTENT are their words.
   **Delta vs our programme:** (i) their regions are
   ACTIVATION-CONFIGURATION polytopes — adjacent regions with
   the same effective affine law are never merged; our census
   pieces are the FUNCTION's connected local-affinity
   components (strictly coarser; our machinery treats the gap);
   (ii) net-determined artifact — NO canonicity claim (two
   functionally-equal nets give different LLC sets), no
   minimality, no function-identity invariance; (iii) DATA-
   driven active-subset enumeration, not a complete certified
   partition on a certified box; (iv) no degeneracy/boundary
   theory, no storage comparisons.
2. **Preto & Finger, "Regional, Lattice and Logical
   Representations of Neural Networks", LSFA 2024 / EPTCS 421
   (2025), pp. 64–79, arXiv:2506.05834** [abstract + metadata
   fetched this session]. Translation algorithm of ReLU nets
   into the REGIONAL format (regions ↔ linear functions) + the
   lattice/logical formats obtainable from it under a specific
   property, with an EMPIRICAL complexity study of the regional
   representations vs network size. **Delta:** per-net
   translation + complexity empirics; no canonicity,
   function-identity, minimality, or degeneracy claims.
3. **The exact-interpretation line around OpenBox**, mapped
   firsthand in Huchette–Muñoz–Serra–Tsay, "When Deep Learning
   Meets Polyhedral Theory: A Survey" (arXiv:2305.00241v4,
   2025) §3.6.4: Sudjianto et al. 2020, Glass et al. 2021
   (local linear model trees), **Robinson et al. 2019**
   (explicit representation of the network function by
   ENUMERATION of its linear regions — the closest match to
   the user's "RRS 2019" reference we could identify; the
   acronym "RRS" itself resisted four identification attempts
   and is flagged below), Trimmel et al. 2021. **Delta:** all
   per-net, non-canonical, activation-region level.

Corrections applied: map.md §1 retitled (trees = ONE artifact
family; the LLC/regional line = a second family, now cited as
the prior owner of exact region extraction); sources.md gains
the entries; STATE.md/FRONTIERS.md positioning rewritten (§29
rule 18). The trees-only sentence is preserved with a dated
correction marker (not deleted).

OPEN FLAG for the user: "the RRS 2019 line it builds on" could
not be uniquely identified (4 scan passes). Best candidate:
Robinson et al. 2019 (explicit linear-region enumeration, per
the polyhedral-theory survey). If RRS is a different specific
paper, one line from the user pins it; nothing in the re-audit
depends on its identity.

---

## Claim 1 — "No canonical form exists for continuous-input
## piecewise-linear functions. ESTABLISHED (gap)" (map.md §1,
## the KC/TADS paragraph)

**Verdict: CONTRADICTED as an unqualified statement → RETITLED
to the scoped gap; the scoped claim survives as scoped-novel.**

Queries: "canonical normal form piecewise linear function unique
representation polyhedral complex equivalence"; "canonical form
piecewise linear Chua Deng"; (terminology variants: tropical
normal form, canonical representation of polyhedral complexes).

The three nearest published works + exact deltas:

1. **Chua & Deng 1988, "Canonical piecewise-linear
   representationization" (IEEE TIT line; the canonical-PLR
   classical family), as cited and used by "Representing
   Piecewise-Linear Functions by Functions with Minimal Arity"
   (IEEE Trans. Inf. Theory, 2026; DOI 10.1109/tit.2026.3705562)
   [fetched at abstract level this session]** — the classical
   CANONICAL piecewise-linear representation exists in ONE
   dimension (univariate). **Delta:** univariate only; not
   function-identity-canonical across nets; not box-restricted;
   no degenerate-regime claims at depth; not a computable
   byte-canonical multivariate object.
2. **"Minimal Representations of Tropical Rational Functions"
   (arXiv:2205.05647; published version 2024) [fetched at
   extended-snippet level this session]** — canonical balancing
   for conewise-linear functions on R², CALLED "the canonical
   representation" by the authors; minimal w.r.t. monomial
   complexity (Prop 1); unique minimal representation in d=1
   (Prop 17) and, under irreducibility of the non-linearity
   fan, in d=2 (Thm 1); Prop 9: V(φ)=V(ψ) as weighted
   polyhedral complexes ⟺ φ, ψ differ by a LINEAR function.
   **Delta:** their canonicity is (i) up-to-linear (not
   function-identity-exact), (ii) fan/conewise-linear scope
   (R²; conditional in higher d, conjectural beyond), (iii) a
   mathematical normal form, not a computable byte-canonical
   data structure with census machinery, certified boxes, and
   degenerate-regime (dead-path, duplicate, always-on) handling.
3. **Grillo & Montúfar 2026 (arXiv:2605.03601, already S-03)**
   — generic-regime function-side normal form (canonical
   polyhedral complex + tropical facet weights), packaged
   existentially, generic regime only. **Delta:** recorded
   already; our T-FP/census is its unconditional +
   exactly-computable shadow in the DEGENERATE regime.

Also standard: convex CPWL functions always admit the unique
coarsest compatible complex (e.g., stated in "Decomposition
Polyhedra of Piecewise Linear Functions", arXiv:2410.04907
[fetched this session]) — another canonicity instance we must
cite.

**Retitled claim (now the recorded form):** "No
function-identity-exact, box-restricted, degenerate-regime,
byte-canonical COMPUTABLE form for continuous-input PL functions
is known." That scoped gap remains unclaimed in the literature
found; verdict **scoped-novel** for our canonicity programme.

---

## Claim 2 — "Shallow canonicity is now OURS and complete — the
## function-determined canonical form on B with exact minimal
## width (M004)" (map.md §5)

**Verdict: scoped-novel (the completion assertion is scoped to
the audited universe; the ≥3-works + delta entry is now
recorded).**

Queries: "minimum width ReLU network exact representation
piecewise linear function necessary hidden units"; "canonical
minimal representation piecewise linear normal form"; plus the
canonicity batch above.

The three nearest published works + exact deltas:

1. **Ramakrishnan (S-02, arXiv:2604.14037) — shallow minimal
   form θ_min** (parameter-space; recorded). **Delta:** parameter
   space, shallow, no box restriction, no byte-canonical
   function-side object, no census.
2. **arXiv:2205.05647 (above)** — minimal TROPICAL
   representations: monomial-complexity minimality (a size
   measure on the algebraic representation), d=1 unique / d=2
   conditional. **Delta:** minimality measure ≠ WIDTH (hidden
   units); scope conditional; not function-identity-exact; not
   computable-canonical.
3. **The exact-representation width/depth line: Hertrich,
   Rolnick, et al. "Towards Lower Bounds on the Depth of ReLU
   Neural Networks" (NeurIPS 2021) — width p^{O(n²)} for exact
   depth-minimal representation; Chen et al. NeurIPS 2022 —
   quadratic-in-pieces width; the minimum-width-for-UNIVERSAL-
   APPROXIMATION line (e.g., ICLR 2024, max{d_x,d_y,2})**.
   **Delta:** all are worst-case/non-canonical size bounds for
   representing a GIVEN CPWL function or for approximation;
   none gives a CANONICAL form whose width is provably minimal
   FOR THE FUNCTION'S EQUIVALENCE CLASS on a restricted box,
   with a complete move-set and byte-identity corroboration
   (our M004 Thm 1–3, exp-010/011).

What remains unclaimed (the surviving novelty): canonicity
combined with exact minimal width for the function-identity
class on a restricted box, at every audited depth/dimension,
with the box-completeness of the move set. Verdict:
**scoped-novel** (scope: the censused universes + the proved
statements in M004; no asymptotic/worst-case claim).

---

## Claim 3 — M006: "#walls = the minimum number of distinct
## query hyperplanes of ANY exact sign-pattern structure for f
## (adaptive trees AND DAGs AND oblivious AND cell tables AND
## nets)" (map.md §4, finding 26+27)

**Verdict: scoped-novel — the geometric core is classical in
essence; the packaging, the exact-minimum characterization, and
the leaf-separation are unclaimed. The classical context is now
mandatory citation.**

Queries: "point location hyperplane arrangement linear decision
tree lower bound must query every hyperplane"; (variants:
linear decision tree complexity, polytope membership).

The three nearest published works + exact deltas:

1. **The point-location-in-arrangements LDT line: Meiser
   (Inf. Comput. 1993; O(d⁵ log n) depth); Kane–Lovett–Moran
   (+Zheng), FOCS 2017 / arXiv:1804.08237 (generalized
   comparison trees, depth O(d⁴ log d log n)); Ezra–Sharir
   (DCG 2019, DOI 10.1007/s00454-018-0043-8, Õ(d² log n));
   Chen–Klakow?/Kane–Lovett (FOCS 2020, near-optimal Õ(d log n)
   active halfspace learning)** [all fetched at abstract level
   this session]. They minimize DEPTH of linear decision trees
   for computing the full sign vector A_H(x) of an arrangement,
   using exponentially many DISTINCT off-arrangement query
   hyperplanes along paths. **Delta:** their measure is tree
   DEPTH (queries per input); M006's measure is the number of
   DISTINCT query hyperplanes in the whole structure. The two
   do not conflict (polylog depth is compatible with ≥ #walls
   distinct queries in total — in fact the classical covering
   argument FORCES every arrangement hyperplane to appear among
   the distinct queries of any convex-cell refinement), but the
   classical line is the closest neighbor and must be cited in
   M006's record.
2. **KLMZ17's restricted-query Ω(|H|) example** (in
   arXiv:1804.08237's rendering): comparison trees restricted to
   label/comparison queries can require depth Ω(|H|). **Delta:**
   a depth lower bound for a RESTRICTED family; M006's Theorem
   1 is a distinct-hyperplane NECESSITY for the UNRESTRICTED
   convex-leaf model at the function level.
3. **The elementary classical lemma (implicit throughout the
   arrangement-partition literature): a hyperplane cannot be
   covered by finitely many other hyperplanes — hence any
   partition into convex cells refining an arrangement must use
   every arrangement hyperplane among its cell faces.** M006
   Theorem 1's core is this lemma applied at generic wall
   points, extended from arrangements to FUNCTIONAL walls
   (coarsened arrangements, adjacent-equal-law regions merged)
   — the function-level reduction is the unclaimed step.

What remains unclaimed: (i) the FUNCTION-level formulation
(necessity holds for the coarsened functional wall set, not
just the full arrangement); (ii) the EXACT-equality
characterization W(f) = min #distinct query hyperplanes across
the broad fixed model (trees/DAGs/oblivious/cell tables/nets
with masked-form hyperplanes); (iii) the fan-walk sufficiency
theorem (the wall set refines every continuous PWAff f);
(iv) the adaptive-vs-oblivious LEAF separation (Prop 2a/2b, the
max(0,x₂,x₃) witness: 3 pieces, 6 oblivious patterns, minimal
adaptive tree 4 leaves). Verdict: **scoped-novel** (scope:
the fixed model as defined; no depth lower bounds claimed; no
asymptotic size claims — already recorded in the notes).

Corrections applied: sources.md gains the LDT-line entry;
M006's notes and map.md §4 gain the classical-context pointer
(dated layers).

---

## Claim 4 — The Wall–Carrier Law (F-34.1/F-35.1/F-36.1: every
## canonical-type jump sits exactly at a predicted carrier
## event; the E1–E4 taxonomy; shadowing)

**Verdict: scoped-novel (plausibly novel; the adjacent space is
crowded; a dedicated deeper scan is registered as owed).**

Queries: "parameter space degeneracy hyperplane arrangement
structural representation change ReLU network loss landscape
boundaries"; "hidden symmetries parameter space canonical
polyhedral complex".

The three nearest published works + exact deltas:

1. **Grigsby, Lindsey, Rolnick, "Hidden Symmetries of ReLU
   Networks" (ICML 2023, arXiv:2306.06179)** [fetched at
   abstract+intro level this session] — parameter-space
   degeneracy MECHANISMS (per-neuron scaling/permutation
   actions, hidden symmetries, functional dimension;
   empirical functional-dimension estimates). **Delta:** they
   study degeneracy as symmetry/fiber structure of the
   parameter-function map; NO wall taxonomy of WHERE THE
   CANONICAL STRUCTURAL TYPE of the representation jumps, no
   carrier-event laws, no shadowing statistics. Their
   genericity machinery is complementary (they work in the
   generic regime; our walls are precisely the NON-generic
   loci).
2. **The loss-landscape degeneracy line: Cooper 2018; "Using
   Degeneracy in the Loss Landscape for Mechanistic
   Interpretability" (arXiv:2405.10927, 2024); Zhao, Walters,
   Yu, "Symmetry in Neural Network Parameter Spaces" (survey,
   arXiv:2506.13018, 2025)** [fetched at abstract+snippet level
   this session]. **Delta:** degeneracy = free
   directions/manifolds of the loss landscape; nobody gives
   codim-1 loci where a canonical representation's TYPE changes
   with a predictive carrier law (our E1 presence / E2 z-line /
   E3 corner / E4 certified-box events, 154/154 and 202/202).
3. **Nurisso, Leroy, (Petri,) Vaccarino — "Topological
   obstruction to the training of shallow ReLU networks"
   (NeurIPS 2024) + "Topology and geometry of the learning
   space of ReLU networks" (ICLR 2026)** [fetched at abstract
   level this session] — singularities of the parameter space
   under gradient flow, connectedness of the learning space.
   **Delta:** training-geometry singularities (conserved
   quantities, invariant hyperquadrics), not representation-
   canonical-type jump laws; different observable.

No source found that predicts representation-structure changes
from a parameter-space event taxonomy with exact confirmation.
Verdict: **scoped-novel** (scope: the ν-family + generic-cohort
regimes at [2,2,2,1]-scale as registered; the deeper dedicated
scan is a registered obligation under §29 rule 16, not a
downgrade trigger).

---

## Claim 5 — exp-024 trained-net findings (H-A/H-B falsified;
## H-C/H-D confirmed)

**Verdict: scoped-novel (the exact quantitative findings and
the differential are unclaimed; the QUALITATIVE core is
anticipated and must be cited as such).**

Queries: "complexity regional representation piecewise linear
neural network empirical study regions versus parameters"
(+ the OpenBox/survey fetches above).

The three nearest published works + exact deltas:

1. **OpenBox's own empirical region counts (KDD 2018, Table 3 +
   §5.4)** — the number of ACTIVE LLCs is much less than k^N.
   **Delta:** sampled/active counts on classification nets;
   our census is the complete certified-box partition in exact
   arithmetic, with walls as the functional object.
2. **Hanin–Rolnick 2019 (S-07)** — region counts far below
   exponential at initialization (and empirically after
   training). **Delta:** average-case density bounds +
   sampling; no exact census, no storage/ops trade-off
   inequality, no trained-vs-random exact differential.
3. **Preto–Finger 2025 (above)** — empirical complexity of
   regional representations vs network size. **Delta:**
   per-net translation size growth; no exact entropy
   bookkeeping (our H(func) = 11.529 vs H(par) — exp-039), no
   registered falsifiable hypotheses like H-A/H-B.

Honest consequence recorded: exp-024's H-A/H-B FALSIFICATIONS
(training does NOT keep walls small / does NOT beat parameter
storage at this scale) QUALITATIVELY CONFIRM the published
picture that trained-net region counts are far below the
exponential ceiling but large and growing — the value of
exp-024 is the EXACT quantification (R/2^m medians, the
storage win/lose criterion, W ≤ |Q_H| / cells / P laws = H-D on
trained nets, attrition-0 census), NOT qualitative discovery.
All FRONTIERS/STATE statements updated accordingly (dated).

---

## Additional scan finds recorded in this audit (not among the
## five named claims, but load-bearing)

- **Stargalla–Hertrich–Reichman (S-06) already in sources** —
  region-counting #P-hardness at one hidden layer; consistent.
- **arXiv:2505.16716v4 (2026-10) region-counting complexity
  survey-line update** — none of it touches canonicity.
- **The exp-039 entropy datum** (H(func)/H(par) = 0.868):
  found NO exact-entropy-for-PLNN prior in this batch; per
  §29 rule 17 it is marked **provisional-novelty** until its
  dedicated 3-works scan lands (registered obligation).
- **H012's arrangement-identification query count**: today's
  scan surfaced a MANDATORY new nearest neighbor: the
  Kane–Lovett(+Zheng)/Ezra–Sharir point-location LDT line
  (membership-query point location, Õ(d log n) depth) —
  H012's prereg novelty boundary (Daniely–Granot + classical
  sweep) must gain this line as a cited nearest work; the
  DELTA: they locate a point among KNOWN hyperplanes
  (arrangement given); H012 identifies the arrangement itself
  from a black-box function (the hyperplanes are the unknown).
  Prereg scope is unaffected (the bars are internal), but the
  novelty boundary paragraph now cites three lines.

## Downgrades applied per §29 rule 17 (provisional-novelty
## until each claim's own 3-works audit lands)

The Wall Law closed form (F-33.1), the Union Law (F-31.1), the
arrangement-confinement law (F-29.6), F-40.1, F-37.1, F-26.6,
and the H009/H010/H012 embryo novelty statements: all retain
their CONFIRMED/REGISTERED *scientific* status (the measurements
and proofs are untouched by a novelty audit) but their NOVELTY
characterizations carry the provisional-novelty marker until
their per-claim scans land (the scan log registers the
obligations). Claims 0–5 above are the first five audited.

## The repositioning (§29 rule 18) — the programme's contribution
## stated exactly

NOT: "exact region representation" (OpenBox KDD 2018 owns
exact, closed-form, per-net region extraction; Preto–Finger own
the regional/lattice/logical translation line).

INSTEAD: (1) **canonicity** — a function-identity-invariant,
byte-canonical object (same function ⇒ byte-identical
artifact; dead paths, duplicates, always-on units, ±-pairs
resolved; box-restricted where needed), with the shallow
classification theorems and the census machinery; (2) **exact
function-identity** as the equivalence standard (not
approximation, not activation-pattern identity); (3)
**minimal-width theory** (M004) and the **query-hyperplane
optimality theorem** (M006) for the canonical object;
(4) **the boundary laws** — the wall taxonomy in parameter
space (M007), the Wall Law closed form (F-33.1), the
Wall–Carrier laws (F-34/35/36.1), the confinement law
(F-29.6/F-40.1), the union law (F-31.1) — a degeneracy
theory of WHERE and WHY the canonical representation changes;
(5) the trained-scale boundary results (exp-024: exactly WHEN
the region form loses; exp-039 entropy headroom). This
positioning is copied into STATE.md and FRONTIERS.md (dated).

---

## FOLLOW-UP DISCHARGES (same day, 2026-11-20, later sessions) —
## the registered obligation register is now EMPTY

Per §29 rule 16, every load-bearing claim registered at audit
time has now been scanned claim-phrased with ≥3 nearest works +
exact deltas recorded (all lines in
knowledge/frontiers/NOVELTY-SCAN-LOG.md):

- F-33.1 wall locus closed form → **scoped-novel**; mandatory
  nearest neighbor [C-27]: Brandenburg–Loho–Montúfar
  arXiv:2403.11871 (parameter-space subdivisions by
  DECISION-BOUNDARY combinatorial type; our observable is the
  canonical representation's structural class at
  function-identity level).
- exp-039 function-side exact entropy → **scoped-novel**;
  [B-25..B-27] Bernstein–Yue / Blier–Ollivier / Zhang et al.
  (all parameter/data-side; the exact function-object entropy
  bookkeeping unclaimed).
- F-31.1 Union Law → **scoped-novel**; [C-28] Kang–Chua 1977
  (the classical per-hyperplane jump-coefficient object);
  unclaimed delta = the parameter-space CARRIER attachment with
  byte-identity at census scale.
- F-29.6/F-40.1 arrangement-confinement → **scoped-novel**;
  Hanin–Rolnick 2019 (qualitative sawtooth), [D-26]
  Patel–Montúfar ICML 2025 (perturbation AVERAGES), genericity
  machinery — the exact per-move confinement law unclaimed.
- F-37.1 K3 census → **scoped-novel with a MATERIAL scope
  note**: exact region enumeration/counting is a mature, tooled
  line [A-26] (Serra 2018 MILP; Piwek 2023 tropical; Drammis
  2024 parallel >100M cells; the maintained parx library);
  K3's novelty = the four unclaimed properties (function-side
  canonical object, equal-law merging, certified box, exact
  rational arithmetic + byte-identity).
- C4 wall-carrier deeper scan (pass 2) → **verdict STANDS
  (scoped-novel)**; four query batches converge on the
  genericity/symmetry/averaging cluster; no carrier law.
- H003 passive skeleton identification → **scoped-novel with
  [D-27]**: the passive/active learning-theory line
  (Bakshi–Jayaram–Woodruff COLT 2019 passive-exact two-layer
  recovery; Chen–Gollakota–Klivans–Meka NeurIPS 2022 SQ-hardness
  at our depth class — our exact-gradient oracle is stronger, no
  conflict; Diakonikolas–Kane–Ma NeurIPS 2025) — P3's prose
  scoped in the H003 record's dated addendum.
- H009 identity trajectories → **scoped-novel** (formalized
  from the record's own full-text audit of 2310.12977).
- H010 measure-vs-bytes bridge → **scoped-novel** (formalized
  from the record's own first-hand Dingle–Louis /
  Neural-Redshift / 2605.15551 audit).

Standing regime (GOAL.md §29, permanent): claim-phrased scan
BEFORE any new thread/hypothesis record; ≥1 scan per active
claim every ~5 cycles; no "novel" without ≥3 nearest works +
exact delta (else provisional-novelty); audits never pause the
queue. Enforcement point: knowledge/frontiers/NOVELTY-SCAN-LOG.md.
