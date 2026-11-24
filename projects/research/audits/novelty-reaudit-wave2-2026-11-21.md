# Wave-2 novelty re-audit — §29 rules 15–17 (H013–H016)

Date: 2026-11-21. Auditor: WAVE-2 NOVELTY RE-AUDITOR (search-side only).
Object: the four worker-grade PROVISIONAL §29 scans embedded in the
newly promoted embryo records. Method: first-hand fetch of every cited
abstract (arXiv/publisher), plus fresh anticipation hunts with query
variants beyond the workers' one pass. Nothing in this report edited any
hypothesis file or NOVELTY-SCAN-LOG.md. All verdicts below are
search-side second-hand input for the orchestrator to spot-check; every
claim is paired with a URL so the check is one fetch away.

## Verdict table

| Candidate | Verdict | One-line reason |
|---|---|---|
| H013 iterative-root factorization | **SCAN-CONFIRMED** | All 6 cited works verified and correctly characterized; fresh hunt (functional square roots, semigroup/composition factorization, loop folding, depth-halving) found no work claiming given-net exact iterate factorization for ReLU nets. One non-blocking venue-year nit (§H013-E). |
| H014 exact-moment fingerprint | **SCAN-AMEND** | Delta survives, but two citation fixes and two missed *exact*-moments works must be folded in: Li–Swersky–Zemel misattributed as "Li & Malik"; exact closed-form moments of PL nets (2006.11776, 2601.22307) and exact ReLU-net identity characterization (2602.00266) are nearer neighbors the scan omitted. |
| H015 comparison-key order type | **SCAN-AMEND** | No anticipation located, but the "ranking-by-classifier (naive Bayes ranking)" bullet is not a locatable citable work as stated (replace with Probability Ranking Principle / label-ranking anchors), and the Anchor Points title/author citation needs correction. |
| H016 additive-separability census | **SCAN-AMEND** | Delta (exact certified decision + census + byte accounting for a fixed trained net) survives, but a substantially nearer work the worker missed — Di Cecco's Quadrilateral Loss (arXiv:2607.20201) — must be added and stood on; and the 2611.11224 recitation ("survey") is wrong in kind. The Δ₁Δ₂ criterion itself is classical and in active ML circulation; novelty must be scoped to the certification/census only. |

No candidate is ANTICIPATED: nothing located claims any of the four
objects at the registered scope (given-net, exact-arithmetic,
byte-accounted).

---

## H013 — iterative-root factorization

### Citation verification (all fetch first-hand)

- **arXiv:2105.02171** — Bhat & Gopalakrishna, *Iterative square roots of
  functions* — verified: non-existence characterizations for self-maps,
  density of root-less continuous maps, approximation results
  (https://arxiv.org/abs/2105.02171). Set-theoretic/topological, no
  architecture or PWL constraint. Worker's one-line delta ("unclaimed for
  ReLU-net families") is accurate. Venue nit: arXiv v2 (Mar 2022) says "To
  appear in Ergodic Theory Dynam. Systems"; the record's "ETDS 2022"
  conflates the arXiv revision year with publication — cite as
  "ETDS (to appear as of arXiv v2, 2022)" or look up the published volume
  before any FINDING-level citation.
- **arXiv:2611.02840** — Bournez, Cohen & Wurm, *Iterated Narrow Networks:
  Turing Completeness at Width 4 …* (NeurIPS 2026, submitted 2 Nov 2026) —
  verified: constructs weight-tied iterates for hardness of verification;
  forward direction only, never the inverse factorization problem
  (https://arxiv.org/abs/2611.02840). Worker's one-liner accurate.
- **arXiv:2610.24135** — Sesodia et al., *Inside the Loop: A Mechanistic
  Study of Looped Transformers on Permutation Traversal* (NeurIPS 2026) —
  verified: training-time looping, whether a loop simulates a deeper
  untied stack; no exact factorization of a fixed net
  (https://arxiv.org/abs/2610.24135).
- **arXiv:2608.26556** — Kim, *Dynamical phase selection controls compute
  scaling in looped transformers* — verified: inference dynamics of
  trained looped transformers; not factorization
  (https://arxiv.org/abs/2608.26556).
- **arXiv:2405.09878** — Beise, *Hyperplane Arrangements and Fixed Points in
  Iterated PWL Neural Networks* — verified: forward fixed-point counting
  via arrangements; no factorization (https://arxiv.org/abs/2405.09878).
- **Neural ODE (Chen et al. 2018)** — classical, well-known, correctly
  characterized (continuous limit).

### Hunt (fresh searches, none anticipated)

Queries run: "iterative/functional square root" + neural network / ReLU /
exact composition factorization; semigroup decomposition of neural
networks; weight-tied shallower-network exact iterate; looped-network
folding / depth-halving compression. Results: the functional-square-root
hits are all either pure-mathematics (Kneser tetration, half-iterates of
exp / 1+x², e.g. arXiv:2504.19999), a hobbyist approximate-half-iterate
question (stats.stackexchange.com/questions/481830), or hardware
Newton–Raphson square-root units. The compression hits (e.g. TWT layer
fusion, arXiv:2609.20100; strong-lottery-ticket half-depth *containment*)
are approximate or subnetwork-containment results, not exact
g∘g = f factorization of a given net. Nothing claims the inverse problem
(decide/compute an exact iterate root of a fixed trained PWL net), and
nothing does the necessary-condition boundary theory for net families.

### Verdict

**SCAN-CONFIRMED.** The given-net exact iterative factorization question is
unclaimed in every located neighbor; the worker's scan is accurate. The
ETDS year phrasing is a nit, not an amendment-worthy error.

---

## H014 — exact moment fingerprint

### Citation verification

- **"Li & Malik ICML 2015" — WRONG ATTRIBUTION.** The ICML 2015 moment
  matching paper is Yujia Li, Kevin Swersky, Richard Zemel, *Generative
  Moment Matching Networks*, ICML 2015 (arXiv:1502.02761,
  https://arxiv.org/abs/1502.02761; pmlr.com/v37/li15.html). No Li & Malik
  moment-matching paper located. The worker's *characterization*
  (approximate, loss-side, never an exact canonical encoding of a fixed
  function) is right for the correct paper.
- **arXiv:2406.04103** — Salimans et al., *Multistep Distillation of
  Diffusion Models via Moment Matching* — verified, correctly
  characterized (https://arxiv.org/abs/2406.04103).
- **arXiv:1807.10258** — Kohn, Shapiro & Sturmfels, *Moment Varieties of
  Measures on Polytopes* — verified; measures induced by polytope
  geometry, not per-function integral fingerprints
  (https://arxiv.org/abs/1807.10258).
- **arXiv:2609.31090** — Cristi, Russo & Zhang, *Moment Ambiguity and the
  Limits of Robust Stochastic Optimization* — verified; decision-theoretic
  impossibility under exact moment knowledge, no representation use
  (https://arxiv.org/abs/2609.31090). (Relevant honesty-line neighbor: it
  exhibits distinct measures sharing ALL moments — though on unbounded /
  general supports, not on a certified box with a continuous density, so
  it does not break H014's box-restricted identifiability.)
- Hausdorff moment problem / path signatures — classical, correctly
  flagged as such.

### Hunt — two *nearer* works the scan missed (must be added)

- **arXiv:2006.11776** — *Network Moments: Extensions and Sparse-Smooth
  Attacks* (https://arxiv.org/abs/2006.11776): derives **exact analytic
  expressions for the first and second moments of a piecewise-linear
  (Affine–ReLU–Affine) network under Gaussian input**. This is prior art
  for "exact closed-form moments of PWL nets", one search pass should have
  caught it. It does NOT anticipate the registered object: fixed-order
  (mean/variance) moments of the *input distribution pushed through the
  net*, not the full rational moment sequence of the net's own graph
  against monomials, and no identity/fingerprint/storage use. Same line:
  *Exact Gaussian Moment Matching for Residual Networks* (arXiv:2601.22307,
  https://arxiv.org/abs/2601.22307) and *ReLU Networks as Random
  Functions* (arXiv:2503.22082, https://arxiv.org/abs/2503.22082).
- **arXiv:2602.00266** — *Complete Identification of Deep ReLU Networks
  through Łukasiewicz Logic* (https://arxiv.org/abs/2602.00266): complete
  characterization of when two ReLU nets realize the same function on the
  unit cube — a direct neighbor for H014's *identity-instrument leg*
  (exact identity checking exists, via parameter transformations rather
  than moments). Does not anticipate the moment fingerprint or byte
  accounting, but the record must stand on it.

### Verdict

**SCAN-AMEND.** The delta (exact rational moment sequence as canonical,
parameterization-free per-net fingerprint with byte accounting) survives
the hunt — no located work uses moments as a stored per-net
representation or identity certificate. Required amendments: (1) fix the
Li–Swersky–Zemel attribution; (2) add 2006.11776 (+2601.22307,
2503.22082) as the exact-PWL-moments neighbors and 2602.00266 as the
identity-checking neighbor, each with the one-line delta above.

---

## H015 — comparison key / order type

### Citation verification

- **Goodman–Pollack** — classical (allowable sequences/order types of point
  configurations); the worker's delta ("function-induced order on a fixed
  anchor set, not realizability of point orders") is a fair one-liner.
- **arXiv:2606.04045** — Sevetlidis, *Bayes-Sufficient Representations in
  Supervised Learning* — verified; abstract ℓ-sufficiency/Bayes-quotient
  theory, no concrete stored finite object, no byte accounting
  (https://arxiv.org/abs/2606.04045). Correctly characterized as the
  framing neighbor.
- **Anchor Points (EACL 2024)** — verified, but the citation is imprecise:
  actual title *Anchor Points: Benchmarking Models with Much Fewer
  Examples*, authors Rajan Vivek, Kawin Ethayarajh, Diyi Yang, Douwe Kiela
  (https://aclanthology.org/2024.eacl-long.95/, arXiv:2309.08638). It is a
  coreset/benchmark-compression method, "opposite direction" as the worker
  says — substance right, title wrong in the record's paraphrase.
- **"Ranking-by-classifier (naive Bayes ranking)" — NOT LOCATABLE AS
  CITED.** No specific citable work found under this label; what exists is
  the classical Probability Ranking Principle (Maron & Kuhns 1960; van
  Rijsbergen 1979) and the label-ranking literature. This bullet must be
  re-anchored before FINDING-level use.

### Hunt

Queries run: order-type representation learning; comparison-query
representations; induced-ranking-as-stored-representation; anchor-set
model compression; "comparison-based" verification/interpretability. Hits:
LapSum (arXiv:2503.06242, differentiable soft ranking/sorting —
machinery, not a representation of a fixed net), preference-elicitation
and RLHF comparison-query literature (query side, not stored-representation
side), learning-to-rank (training, not representation). Nothing treats the
induced comparison order on a canonical anchor set as a canonical stored
representation object with byte accounting.

### Verdict

**SCAN-AMEND.** The delta survives; no anticipation located. Amendments:
(1) correct the Anchor Points citation (title/authors above);
(2) replace the untraceable "ranking-by-classifier (naive Bayes ranking)"
bullet with the Probability Ranking Principle (Maron & Kuhns 1960 / van
Rijsbergen 1979) or label-ranking literature; optionally note LapSum
(2503.06242) as order-type machinery.

---

## H016 — additive-separability census

### Citation verification

- **arXiv:2004.13912** — Agarwal et al., *Neural Additive Models* —
  verified; architecture-side, never tests an arbitrary trained net
  (https://arxiv.org/abs/2004.13912). Accurate.
- **arXiv:1705.04977** — Tsang, Cheng & Liu, *Detecting Statistical
  Interactions from Neural Network Weights* (ICLR 2018) — verified;
  weight-reading heuristic, no exact on-box certificate
  (https://arxiv.org/abs/1705.04977). Accurate.
- **Friedman–Popescu H-statistic (2008, Ann. Appl. Stat.)** — verified
  (sampled partial-dependence decomposition; A_jk is the squared mixed
  partial-dependence residual). Accurate, and NOTE: the H-statistic's
  numerator is the *same mixed-difference object* as H016's Δ₁Δ₂f, in
  sampled form — reinforces that the *criterion* is classical and must
  not be claimed as new.
- **arXiv:2611.11224 — MISCHARACTERIZED.** The paper is Refaeli, Elboher,
  Katz & Bassan, *Do Feature Interactions Break Explainability? Provable
  Explanations for Any-Order Neural Additive Models* (NeurIPS 2026,
  submitted 8 Nov 2026) — it is NOT a survey; it proves Σ₂ᴾ-hardness of
  minimal sufficient explanations for interaction-restricted NAM-like
  nets and gives tractable cases (https://arxiv.org/abs/2611.11224).
  It does not decide additivity of an arbitrary given net, so the delta
  survives, but the recitation "interaction-explainability surveys …
  complexity effects" must be corrected in kind and it should be
  recognized as the closest certified-explainability neighbor.
- **GAM theory (Hastie–Tibshirani)** — classical, correctly characterized.

### Hunt — one substantially nearer work the scan missed (must be added)

- **arXiv:2607.20201 — Di Cecco, *The Quadrilateral Loss: Additivity as a
  Measurable Behavior of Dense Neural Networks*** (22 Jul 2026,
  https://arxiv.org/abs/2607.20201). Uses the **same mathematical core**:
  a second-order mixed difference on coordinate-swapped point pairs which
  "vanishes if and only if the coordinate carries no interaction, remains
  informative for piecewise-linear networks", and it surveys routes to
  *exact* additivity, including behavioral penalties "optionally
  crystallized into exact structure". NOT anticipation: it is
  training-side / behavioral measurement on training-point pairs, not an
  exact certified decision procedure (Δ₁Δ₂f ≡ 0 on the whole certified
  box, per-cell witnesses, exact arithmetic) for a fixed given net, and it
  has no byte accounting or cohort census. But it is the nearest neighbor
  in the entire scan and the record MUST stand on it; the orchestrator
  should read its "crystallized into exact structure" route before any
  FINDING-level claim.
- Corroborating that the Δ₁Δ₂-criterion is in active circulation: a
  NeurIPS 2026 activation-patching paper states a unit-effect kernel is
  additively separable "iff every 2×2 mixed difference vanishes"
  (neurips.cc/virtual/2026/166046), and arXiv:2610.39147 uses "separable
  iff mixed second difference vanishes" for an explanation decomposition
  (https://arxiv.org/html/2610.39147v1). Both are use-sites of the
  classical criterion, not exact decision procedures for trained nets.

### Verdict

**SCAN-AMEND.** The registered object — an EXACT CERTIFIED
additive-separability decision (Δ₁Δ₂f ≡ 0 with per-cell witnesses, exact
arithmetic, immune to grid-slip) applied as a census over given trained
nets, with byte accounting — is unclaimed in every located work. But the
amendments are non-negotiable: (1) add Di Cecco 2607.20201 as the nearest
neighbor with the delta stated exactly as above; (2) fix the 2611.11224
recitation (not a survey); (3) prereg language must scope novelty to the
certification/census/storage package, NOT to the mixed-difference
criterion itself, which is classical (textbook functional-equation fact,
Friedman–Popescu's H-numerator in sampled form) and independently in
circulation in 2026 ML venues.

---

## Cross-cutting notes for the orchestrator

1. Three of four scans contain at least one citation error or a missed
   nearer neighbor — consistent with the PROVISIONAL worker-grade label;
   none of the four records should be promoted past embryo status without
   these amendments folded in.
2. No ANTICIPATED verdicts: no located work claims any of the four objects
   at the registered given-net / exact-arithmetic / byte-accounted scope.
   The two closest calls are H016 (Quadrilateral Loss, same criterion,
   different problem side) and H014 (Network Moments, same exactness,
   different moment object and no representation use).
3. Suggested spot-checks (one fetch each): arXiv:2607.20201 abstract
   (H016), arXiv:2006.11776 abstract (H014), and the EACL anthology page
   2024.eacl-long.95 (H015).
