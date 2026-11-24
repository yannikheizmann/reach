# H011 — Can training be steered into the degeneracy pocket?
# Jump-constancy regularization as a canonicity/storage
# intervention

Status: **embryonic** (exploratory per GOAL.md §18 — not a
research result), **CONDITIONAL** (explicit dependency: the
motivating premise is exp-042's outcome — see both branches below).
Provenance: research-agent-originated 2026-11-20, evening (§28
rule 14 — third new-family record this evening; user's
parallel-creative-work directive). Family: **learnability /
intervention** — OUTSIDE the exact-representation family.

## Central insight

The pocket (CK-representable degeneracy stratum — constant
gradient jumps per wall) is where walls confer canonicity: the
wall-jump form with compact certificates (Kahlert–Chua's domain,
read first-hand). The census says the pocket is RARE under the
random measure (8.5% CK / 91.5% sheaf on the biased cohort; 8.4/90.4
unbiased — depth-governed). exp-042 (H008, launch-ready) asks
whether TRAINING tilts nets toward the pocket. H011 asks the
INTERVENTION question — the one the goal's success criterion
actually wants:

    Add a training-time penalty on jump NON-constancy across
    walls. Do trained nets land in-pocket more often? At what fit
    cost? With what canonical byte counts?

Conditional branches (recorded now, before exp-042 lands):

- **exp-042 finds a tilt** ⟹ H011 is the amplification: turn the
  natural bias into a guarantee.
- **exp-042 finds NO tilt** ⟹ H011's prior weakens but does not
  die: an intervention can work without a natural tilt (the
  pocket may still be reachable by steering even if SGD does not
  drift there), and the T1–T3/T4 differential survives as the
  built-in control. Both branches prereg honestly.

Design risk flagged at seed time (the honest core of this
record): the exact census is NOT differentiable — the penalty
needs a SURROGATE (e.g., variance of ∇f along candidate wall
directions sampled near detected walls, recomputed per epoch),
or a non-differentiable intervention (selective restart/projection
toward constant-jump configurations). The surrogate must be
frozen in the prereg BEFORE any run; a dose-response flatline
means the surrogate does not couple to the exact structure —
instrument failure, park honestly.

Measured outcomes: in-pocket fraction (vs unconstrained control
at matched fit), wall counts, bytes_region/bytes_dag of steered
vs unsteered nets, and the fit cost. Programme-grade payoff if
positive: a MEASURED interpretability/storage win — trained nets
that are canonical AND compact by construction.

## The claim family (each needs its own status)

- **P1 (feasibility/dose-response).** The surrogate penalty moves
  the in-pocket fraction AT ALL, monotonically in the penalty
  weight (a flat dose-response = instrument failure).
- **P2 (the trade-off frontier).** In-pocket fraction vs fit cost
  across penalty values. Frozen bars (at prereg): ≥ 50% in-pocket
  at ≤ 10% fit cost ⟹ INTERVENTION WORKS at this scope; ≤ 10%
  in-pocket at any cost ⟹ REFUTED at this scope.
- **P3 (storage leg).** Canonical byte counts of steered vs
  unsteered nets at matched fit — the storage payoff number.

## Cheapest test (queue-bound, AFTER exp-042)

exp-024's training machinery + per-epoch exact census + the
frozen surrogate penalty; the 36-net cohort × a small penalty
ladder. Minutes-to-tens-of-minutes. The exp-042 instrument
(per-wall jump-constancy) is reused verbatim — prereg both
together or back-to-back; never duplicate the census machinery.

## Prior art (anchors, with verification levels as of 2026-11-20)

- **arXiv:2605.06300** ("Region Seeding via Pre-Activation
  Regularization") — search-level (substantial HTML sections read
  in search results, 2026-11-20): proves the GENRE exists — a
  training-time, geometrically-motivated regularizer shaping the
  realized affine-region partition — but pushes local region
  counts UP near data (capacity direction). H011's direction is
  the opposite: toward canonical constant-jump structure
  (canonicity/compactness, not capacity). Nearest neighbor.
- arXiv:2504.14356 (MIP exact/interpretable formulations with
  structural sparsity constraints) — search-level: parameter and
  connectivity sparsity via integer programming; not PWL
  canonical-jump structure.
- **Kahlert–Chua (1990/1992; Julián 1999–2003)** — READ FIRST-HAND
  (H006 development, 2026-11-20): the pocket's representation
  theory; NO training intervention anywhere in the school (the
  standing differentiation: parametric-representation program, no
  ensemble measurement or training-dynamics questions).
- TO-VERIFY at development (§9): recorded arXiv API queries
  (`all:regulariz* AND all:"linear regions"`; `all:"piecewise
  linear" AND all:canonical AND all:training`) to confirm the
  canonicity-directed intervention is unclaimed.

## Expected failure cases

- Surrogate does not couple to the exact jump structure (the
  differentiable/non-differentiable gap): P1 flatline — park as
  instrument failure.
- Landing in-pocket may destroy fit (the pocket is a measure-tiny
  stratum; teachers may force sheaf structure regardless): the
  T1–T3 (CK-representable teachers!) vs T4 (out-of-pocket
  teacher) differential is the built-in control — if even T1–T3
  resist steering, the intervention is dead at this scope.
- Over-steering into degenerate 0-wall nets (trivially CK,
  vacuous pocket): stratify by wall count; the pocket verdict
  requires walls PRESENT and jumps CONSTANT (non-vacuous pocket).

## Success / refutation criteria

- Support: the P2 frontier clearing the frozen bar + the P3 byte
  comparison at matched fit.
- Refuted: either branch recorded with the full dose-response
  artifact — a refuted intervention still redirects the
  programme (it would show the pocket is training-unreachable,
  sharpening exp-042's interpretation).

## Relation to the active programme

- The intervention leg of the goal's success criterion
  (measurably improved interpretability/storage within scope).
- Directly downstream of exp-042 (F-H); shares H009's
  checkpoint-census substrate if H009 promotes first.

---

## DATED UPDATE 2026-11-20 (evening, second): §9 sweep recorded —
## genre anchors multiply, all capacity-direction; the
## canonicity direction unclaimed at query level

Recorded arXiv API query (export.arxiv.org, 2026-11-20 evening):
Q4 `all:"regularization" AND all:"linear regions"` → notable
hits: "Provable Robustness of ReLU networks via Maximization of
Linear Regions" (2018, title-level: a training objective that
MAXIMIZES region counts — a SECOND genre anchor beside 2605.06300,
same capacity direction, opposite to H011's canonicity
direction); "Geometry-induced Regularization in Deep ReLU Neural
Networks" (2024, title-level, TO-VERIFY at development); several
less-relevant titles (curve-activation complexity metrics; ReLU
optimization analysis; equivalent/approximate transformations).
VERDICT: no arXiv-indexed work regularizes toward canonical
constant-jump wall structure at query level. The 2605.06300
full read remains owed at development before any novelty claim
beyond query level.

---

## DATED ADDENDUM 2026-11-20 (evening): Neural Redshift §4.1
## recorded as an ADDITIONAL genre anchor (architecture-level
## bias modulation — the intervention's cousin, different lever)

2403.02241v3 §4.1 (read first-hand, main body, 2026-11-20): they
MODULATE the preferred complexity via architecture components —
activation prefactors, Fourier-space parametrization, residual
connections, LayerNorm — and show generalization gains when the
architectural bias matches the target complexity. This is the
architecture-level lever; H011's lever is a training-time PENALTY
steering toward a specific CANONICAL stratum (constant-jump
walls) — same "controlling inductive biases" genre (their
words), different mechanism and different target (a
representation-theoretic stratum, not a complexity level). The
canonicity direction remains unclaimed; the genre now has three
anchors (2605.06300 region-seeding regularizer; the 2018
robustness-via-region-maximization; NRS architecture-level
modulation).

---

## DATED ADDENDUM 2026-11-20 (evening): 2605.06300 FULL TEXT read
## (Wei, Qi, Shen — Region Seeding via Pre-Activation
## Regularization) — the intervention family's closest prior art,
## H011's novelty boundary sharpened, and a design tool found

Full main body read first-hand (arXiv HTML, saved fetch): abstract,
§1–§2, §3 methodology incl. both theorems verbatim, §4 experiments,
§5 conclusion.

WHAT THEY DO: a plug-and-play regularizer = batchwise normalized
ℓ₂ of pre-activation tensors (Eq. 23), depth-weighted λ_ℓ,
epoch-annealed η(t) (strong early, relaxes late; Eq. 24–25).
Theory: Thm 1 — an additional neuron zero set intersecting a
convex neighborhood P_ε(x) (with a sign change inside it) forces
a strict local region-count increase (N ≥ N+1); Thm 2 — the
sufficient condition |z_{ℓ,i}(x)| < δ_ε(x, a_{ℓ,i})·‖a‖
(directional thickness × local normal length) ⟹ the zero set
crosses int(P_ε(x)). Validated by EXACT enumeration on 2-D toy
CPA nets (their realized-region counts rise) + ImageNet-1k
(early-accuracy gains, comparable finals). Their ViT/GELU
extension carries the explicit caveat "we do not attribute it
to an affine-region mechanism" — an honesty style to emulate.

GENRE SUPPORT for H011 (the strongest yet): they prove the
methodological shape H011 needs — a DIFFERENTIABLE FLOAT
OBSERVABLE (pre-activation magnitude) can steer an EXACT
ARRANGEMENT PROPERTY (realized region count, verified by exact
enumeration), with a theorem linking the observable to the
geometric event (zero-set crossing). H011's instrument-failure
risk (surrogate vs non-differentiable census) now has a
worked existence proof in the literature.

NOVELTY BOUNDARY (H011's claim survives, sharpened): their
target is wall DENSITY near data — MORE regions, the generic
direction, stratum-agnostic (any partition refinement counts).
H011's target is membership in a CANONICAL STRATUM — the CK
pocket, a specific low-dimensional arrangement family — the
anti-generic direction; no stratum-level steering claim appears
in their paper or their related-work survey (Patel–Montúfar
2025, Grigsby–Lindsey, Cohan, Balestriero–Baraniuk: all
data-dependent complexity or dynamics analysis, none steer
toward a canonical stratum). Recorded as the boundary that any
H011 novelty statement must cite.

DESIGN TOOL discovered for H011's prereg (recorded BEFORE the
prereg freezes the surrogate): their Eq. (8) input-space
distance formula dist(x, H_{ℓ,i}) = |z_{ℓ,i}(x)|/‖a_{ℓ,i}‖
gives the vocabulary for a pocket-directed surrogate: to pull
neuron i's switching surface toward a target wall location x*,
drive |z_i(x*)| → 0 (a differentiable penalty in the float
pipeline). A CK-target surrogate = Σ over (neuron, target-anchor)
pairs of |z_i(anchor)| — the anchor geometry coming from the
frozen pocket census. The surrogate choice itself still freezes
at H011's prereg (CONDITIONAL on exp-042; flat dose-response
remains the park-as-instrument-failure rule).

DIRECTION NOTE for exp-042 interpretation: their regularizer is
an EXISTING intervention that pushes nets toward MORE walls
near data (away from pockets, toward the sheaf direction in our
census terms); untrained-vs-trained wall-count comparisons in
the literature are thereby intervention-dependent, not fixed —
no change to any frozen bar.

---

## DATED RIDER 2026-11-21 (orchestrator, first-hand — the rarity
## prior's legs, post-λ92)

The motivating prior ("the pocket is RARE under the random measure")
has two legs, now with different epistemic status (first-hand screens
this session):

- **Biased leg (8.5% CK / 91.5% sheaf, 28-net W1=I cohort): CERTIFIED
  CLEAN.** Parameter-level λ92 detector screen over all 28 nets: zero
  coincidence configurations — the wall-class census data for this leg
  rides correct region machinery (λ92 §2.5 sufficient-simple
  condition).
- **Unbiased leg (8.4/90.4, 24-net zero-bias cohort): CORRUPT-IN-PART.**
  3/20 survivors carry certified actual misroutes on the census box
  (6/140/36 grid-fail points; see H008's dated correction rider for
  the full detail), 5 more sub-grid-ambiguous. The unbiased rarity
  number is uncertifiable as stated; re-measurement queued post-repair
  (seconds).

The record's CONDITIONAL structure (both branches pre-registered
honestly) is unaffected — only the motivating prior's unbiased leg
carries the caveat. If the post-repair re-census flips the qualitative
claim (it is not expected to), the revival path is the record's own
re-test clause.
