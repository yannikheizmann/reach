# H042 — Exact function-space dedup rates among independently trained networks (toy leg CLOSED; scan-cleared)

**Status:** TOY LEG CLOSED 2026-11-23 — **P-D42 landed K-D42**
(commit follows; audit: `audits/h042-function-space-dedup/`):
0/3240 nonconstant cross-seed collisions across the 81-net
universe (36 orig-trained + 9 random + 36 fresh, 0 attrition,
full certified pairwise census); trivial class = 31 box-const
nets collapsing to 6 attractor const values (99 pairs) — the
Phuong–Lampert predicted null confirmed at toy scale with the
exact overlay-vertex instrument, including the increasing-width
arch [2,2,3,1] where their theorem does not apply (19 nonconst
nets, 0 collisions). REAL-NET LEG: user-gated (per the standing
real-corpus gate; a scale-up is a new user-gated decision).
Registered 2026-11-23; rule-16 scan LANDED —
verdict SCOPED-NOVEL with a BINDING adversarial prior below.
Family: DISTRIBUTIONAL / function-space statistics — outside
the exact-representation family (§28 rule 14; F-G).

## Plain-language question (§30 rule 22)

**"If you train two networks from different random seeds on the
same small task, do they ever end up computing EXACTLY the same
function (on a bounded input box) — and how often? If yes, a
collection of independently trained models could store each
distinct function only once."** Goal property: STORAGE (zoo
dedup) + INTERPRETABILITY (the function-space analogue of mode
connectivity: what do seeds actually converge to?). Scale: toy
probe; real-net leg the aspiration.

## Central insight

The programme owns a **byte-canonical form** (the P7 machinery:
any two nets computing the same function on the box compile to
identical bytes — the adjudicated WP-P7-R win) — i.e. an exact
function-identity hash. That turns "do independently trained
nets ever compute the same function?" from a philosophical
question into a **counting measurement**: train a cohort,
canonicalize each net, count distinct canonical forms. The
dedup rate is simultaneously (a) the storage saving of a model
zoo under function-level dedup, and (b) the exact-instrument
version of the mode-connectivity question, asked in function
space instead of parameter space.

**AMENDMENT (2026-11-23, pre-first-fire, from the P-D42 smoke
battery):** the "byte-canonical form" sentence is OVERSTATED for
arm A and is scoped as follows: `canonicalize_A` is
DEGENERACY-CANONICAL (dead-unit removal, duplicate handling) but
NOT gauge-canonical on generic nets (the smoke measured a
function-identical gauge pair canonicalizing to DIFFERENT keys,
while the certified sup-error on the pair was exactly 0). The
function-identity instrument for this probe is therefore the
WP-H certified overlay-vertex sup-error (== 0 ⟺ identical on
the box), applied pairwise; the canonical form is retained as a
cheap degeneracy-visible collision SIGNAL with its recall
reported. Full gauge-canonical canonicity remains the
M003/M004/F-A line's machinery and its claim is untouched. The
prereg (audits/h042-function-space-dedup/skeleton.md
AMENDMENT-1) carries the binding details.

## Prior work and the binding adversarial prior (scan, first-hand 2026-11-23)

1. **Ainsworth, Hayase, Srinivasa, Git Re-Basin,
   arXiv:2209.04836 (2022)** — parameter space modulo
   permutations is (nearly) one basin; zero-barrier mode
   connectivity between independently trained nets. DELTA:
   approximate parameter alignment only; never exact function
   identity, never a dedup rate. (Adjacent: Lubana et al.
   arXiv:2211.08422 — mechanistic connectivity, no exact
   identity; Zhao et al. arXiv:2505.23681 — symmetry topology.)
2. **Phuong & Lampert, ICLR 2020 (OpenReview Bylx-TNKvH) — THE
   ADVERSARIAL PRIOR:** for NON-INCREASING-width ReLU
   architectures, permutations + positive rescalings are the
   ONLY function-preserving reparametrizations, with a
   functional-equivalence decision algorithm. DELTA: global
   functions, no bounded-box/local equivalence, no empirical
   rates — and its PREDICTION IS BINDING ON THE PROBE: distinct
   seeds should give ~0 exact dedup in that architecture
   class. The probe's null is the literature-predicted result;
   the contribution can only be the measured rate + the
   instrument + the decomposition below.
3. **Farrugia-Roberts, arXiv:2305.05089 (2023)** — functional
   equivalence classes beyond permutations (unit redundancies)
   for one-hidden-layer tanh nets; classes are
   path-connected PL sets. DELTA: pure theory, no
   training-from-seeds experiment, no hashing, no rates.
   NOTE: unit-redundancy classes are exactly where
   INCREASING-width nets could admit nontrivial exact
   collisions.
4. **Shen, arXiv:2305.11417 (2023)** — functional-equivalence
   covering numbers: overparameterized function space much
   smaller than effective parameter space. DELTA: theory of
   sizes; never counts exact distinct functions in a realized
   seed population.
5. **Storage/hash adjacents** — Zhou et al. VLDB 2022
   (tensor-level model dedup), Cui et al. 2023 (perceptual
   model hashing, approximate), GINNACER 2024 (locally-exact
   canonical ReLU layers). DELTA: none compares
   independently trained nets by exact function identity or
   quantifies function-level zoo savings.

**Verdict: SCOPED-NOVEL.** The measurement, the storage
quantification, and the function-space-connectivity framing
appear unpublished. **Binding honesty rails:** (i) the ~0-dedup
outcome for non-increasing-width nets is the LITERATURE'S
PREDICTED result — reporting it is an empirical confirmation,
never a surprise; (ii) the plausible nonzero-dedup sources must
be DECOMPOSED: trivial coincidences (nets that are constant/
dead ON THE BOX — our own corpus's 14 CONST_TAGS show this
class is real) vs nontrivial collisions (same non-constant
function from different seeds).

## The one genuinely open slot

Our toy architectures [2,h,3,1] with h ∈ {3} are
**increasing-width** (2→3) — OUTSIDE Phuong–Lampert's theorem —
exactly the class (per Farrugia-Roberts's redundancy theory)
where nontrivial exact collisions are not excluded. The probe's
real question: **does nontrivial exact dedup ever occur, and
does its rate differ between non-increasing-width and
increasing-width architectures at fixed task?**

## Cheapest informative test (probe design)

Reuse the WP-P7-R precedent (fresh-seed cohorts are cheap):
train ~30 nets per architecture per task (the exp-024 task
suite; both width classes), canonicalize each with the P7
machinery (the instrument is FROZEN and adjudicated — no new
machinery needed), count distinct canonical forms, decompose
trivial (const-on-box) vs nontrivial dedup. Minutes-to-an-hour
class. Falsifier as pre-stated: 0 nontrivial dedup everywhere
⇒ the zoo-dedup axis closes at toy scale with the
Phuong–Lampert empirical confirmation attached; any nontrivial
collision is a find (function-space mode connectivity made
exact).

## Support / weaken / refute

Support = any nontrivial exact collision (especially
increasing-width vs non-increasing rate asymmetry). Weaken =
instrument corner cases (canonicalization failures on fresh
nets — the WP-P7-R replication showed the instrument transfers,
15/21 strict, so risk is low). Refute the framing = if
distinct-seed nets collide only in the trivial class at every
scale and architecture, the storage question reduces to
dead-net bookkeeping (a boundary-law datum, honestly closed).

## Broader consequences

The dedup instrument is H040's self-dedup case (an exact input
symmetry of f is f colliding with itself under re-input) — one
instrument, two discovery directions (interchangeability). A
positive rate would give model zoos a sublinear storage law
(store per function, not per net) and give the
training-dynamics line (F-H/H008) a new exact observable: what
training converges TO, not how it moves.
