# F-E SCOUT REPORT — Sheaf-theoretic local-section/gluing representation of ReLU nets

Scout: F-E frontier (FRONTIERS.md §F-E). Date: 2026-11-19. Repo read-only; this report only.
Repo context used: GOAL.md, STATE.md, knowledge/FRONTIERS.md, knowledge/map.md,
experiments/exp-015 README (census machinery), exp-018 README (cost models, REGION form),
exp-014 gluing criterion (via exp-018 §2.2), exp-022/016 wall + escape machinery (via STATE.md).
Web prior-art search was AVAILABLE (14 distinct queries run; all verdicts below are source-backed).

---

## 1. PRIOR-ART SEARCH (query → best sources → verdict)

| # | Query | Best sources (title, authors, year, URL) | Verdict |
|---|---|---|---|
| 1 | sheaf theory neural networks representation | Survey "Sheaf theory: from deep geometry to deep learning" (Zhang et al., 2025, arxiv.org/abs/2502.15476); "Copresheaf Topological Neural Networks" (NeurIPS 2025, papers.nips.cc/paper_files/paper/2025/file/dc62cd4ec77f3bbec8e6245d0bd91d08) | ALREADY-DOES-X **but only for feature/data-level sheaves** (GNNs, diffusion, attention). The survey itself concedes "a dearth of papers depicting actual utility of cohomology in positive degrees for general sheaves" (§3.3.2). Nothing on the net's own function sheaf. |
| 2 | cellular sheaf machine learning | Hansen & Ghrist, "Learning Sheaf Laplacians from Smooth Signals" (2019, jakobhansen.org/publications/learningsheaves.pdf); Curry "Sheaves, Cosheaves and Applications" (2013, arxiv.org/abs/1303.3255) | ADJACENT (foundational cellular-sheaf toolkit: stalks/restrictions/sections/H⁰ over cell complexes — the *language* we would use; no NN-function application). |
| 3 | sheaf neural network | Hansen & Gebhart, "Sheaf Neural Networks" (2020, arxiv.org/abs/2012.06333); Bamberger et al. Bundle NNs (2024); "Sheaf Neural Networks: A Complete Research Guide" (alessioborgi.github.io/blog/sheaf/overview) | ALREADY-DOES-X (SNNs: sheaves over DATA graphs as architectures). Different object entirely. |
| 4 | neural sheaf diffusion | Bodnar et al., "Neural Sheaf Diffusion" (NeurIPS 2022, arxiv.org/abs/2202.04579); Barbero et al. Connection Laplacians (2022, arxiv.org/abs/2206.08702); Cooperative SNNs (ICLR 2026) | ALREADY-DOES-X (sheaf diffusion over graphs; H⁰=kernel of sheaf Laplacian = global sections of a FEATURE sheaf). Not the function sheaf over the arrangement. |
| 5 | sheaf ReLU network piecewise linear function hyperplane arrangement | Gaines & Bi, "Characterizing the Discrete Geometry of ReLU Networks" (ICLR 2026, arxiv.org/abs/2606.07728: region connectivity graph, avg degree ≤ 2d); Dhayalkar "ReLU Transition Graph" (2025, arxiv.org/abs/2505.11692) | ADJACENT (combinatorics of the region complex = the base space of our sheaf, no sheaf/cohomology, no compute claims). Confirms the base-space object is under-studied beyond region counts. |
| 6 | constructible sheaf hyperplane arrangement cohomology | Kapranov & Schechtman, "Perverse sheaves over real hyperplane arrangements" (2014, arxiv.org/abs/1403.5800); Bapat "Recollement for perverse sheaves on real hyperplane arrangements" (2018, asilatabapat.org/assets/papers/2018-bapat-recollements.pdf); Yuzvinsky lattice sheaf cohomology (arxiv.org/abs/2008.13700) | ALREADY-DOES-X **at the pure-math level**: constructible/perverse sheaves over real arrangements described by quiver reps on the SIGN-VECTOR FACE POSET (= exactly F-A's parent/joint poset). No neural-network connection, no compute. This is the standing theory our definition must engage, not re-invent. |
| 7 | category theory neural networks compositionality functor backprop | Fong, Spivak, Tuyéras, "Backprop as Functor" (2019, arxiv.org/abs/1711.10455); Gavranović "Fundamental Components of Deep Learning" (2024); survey arxiv.org/abs/2410.05353 | ADJACENT (compositionality of LEARNING (Para/Learn categories), not of the function's local pieces; no sheaves over arrangements). |
| 8 | sheaf data integration gluing Robinson consistency | Robinson, "Sheaves are the canonical data structure for sensor integration" (2017, sciencedirect.com/science/article/pii/S156625351630207X); Robinson geolocation UQ (2020, pmc.ncbi.nlm.nih.gov/articles/PMC7349656) | ADJACENT (gluing/consistency radius/cohomology-as-failure over DATA spaces; the template for "sections = consistent evaluations", but never applied to a network function over its own decomposition). |
| 9 | neural network sheaf over linear regions evaluation gluing sections | Grant & Wang, "Gluing Local Contexts into Global Meaning: A Sheaf-Theoretic Decomposition of Transformer Representations" (NeurIPS 2026, cwru-aism.github.io/gluing-lc-page/static/paper.pdf) | ADJACENT — the closest interpretability use: sheaf-decomposes transformer hidden states over paraphrase pairs, H⁰/H¹ of a sheaf Laplacian read as consistency/disagreement. Still a FEATURE sheaf over tokens, not the function sheaf over the input arrangement. |
| 10 | incremental update linear regions weight perturbation re-evaluation cost | Lee, Alvarez-Melis, Jaakkola "Towards Robust, Locally Linear Deep Networks" (ICLR 2019); Serra et al. region counting (2018); Milkert et al. (2025) region forcing | NO-HIT for the precise question (arrangement/sheaf update cost after small weight perturbation). Existing work perturbs inputs or counts regions; nobody measures how much of an exact per-region representation must be rebuilt after a weight perturbation. |
| 11 | sheaf cohomology interpretability invariant decision function | **Seely, "Sheaf Cohomology of Linear Predictive Coding Networks" (2025/26, arxiv.org/abs/2511.11092; PMLR v282:478-491)**; Seely et al. "Sheaf-ADMM" (ICML 2026, proceedings.mlr.press/v306/seely26a) | ALREADY-DOES-X **in the nearest form**: a network's forward/inference computation written as a cellular sheaf; H⁰/H¹ computed; H¹ = irreducible error patterns; Hodge decomposition diagnoses learning stalls. BUT: (i) LINEAR PC nets only (no ReLU, no arrangements), (ii) sheaf over the compute GRAPH, not the input-space cell complex, (iii) no function representation, no storage, no perturbation locality. |
| 12 | tropical geometry sheaf neural network max-plus gluing | Zhang, Naitzat, Lim "Tropical Geometry of Deep NNs" (ICML 2018); Lezeau et al. "A Computational Tropical Geometry Framework for Neural Networks" (arxiv.org/abs/2405.20174); TropNNC (arxiv.org/abs/2409.03945); Maragos tutorial (2025) | ADJACENT (the F-B incumbent's prior art; exact region algorithms + Hoffman constants exist). No sheaf/cohomology layer. |
| 13 | Grigsby Lindsey topology ReLU networks | Grigsby & Lindsey "On transversality of bent hyperplane arrangements…" (SIAM AG 2022, arxiv.org/abs/2008.09052); Grigsby-Lindsey-Rolnick "Hidden Symmetries" (ICML 2023); Liu-Cole-Peterson-Kirby "ReLU NNs, Polyhedral Decompositions, and Persistent Homology" (2023); Grigsby-Lindsey-Masden PL Morse complexity (arxiv.org/abs/2204.06062) | ADJACENT (topological invariants of decision regions / canonical polytopal complexes / PL Morse theory — the topological-interpretability strand). They build the canonical decomposition (= our base space) and study H⁎ of spaces/decision sets, NOT sheaf cohomology of the function's local-form data, and no compute/storage claims. |
| 14 | cellular sheaf piecewise affine extension obstruction polyhedral complex | Kastner, Shaw, Winz "Cellular sheaf cohomology in Polymake" (2016, arxiv.org/abs/1612.09526); Yokoyama "Relative Obstructions and Spectral Diagnostics for Sheaves on Cell Complexes" (2026, arxiv.org/abs/2601.19056); Curry (2013) | ADJACENT (computational infrastructure EXISTS: cellular sheaves on polyhedral complexes, cohomology in exact rational arithmetic — we do not need to build tooling from scratch conceptually). Yokoyama's caution is binding: "We do not use nonvanishing of H¹ by itself as a general obstruction criterion." |

Prior-art status: VERIFIED via live websearch (14 queries, 2026-11-19). Verdict pattern is
unambiguous: the applied-sheaf literature is enormous for **feature sheaves over data** (graphs,
tokens, sensors); the pure literature fully covers **constructible sheaves over real arrangements**
(Kapranov–Schechtman); and Seely 2025 covers **cohomology of a network's compute graph** for
linear PC nets. NO SOURCE found that (i) defines the sheaf of a ReLU network's OWN local affine
forms over its OWN arrangement cells, (ii) computes its H⁰/H¹, or (iii) measures perturbation
locality of that data. Standard caveat: absence of hits ≠ proof of absence.

---

## 2. THE SHARPEST EXISTING WORK (what they do / do NOT do)

1. **Kapranov & Schechtman 2014 (+Bapat 2018)** — Perv(Cⁿ, H) for a real arrangement H described
   as quiver reps on the real face poset with monomial relations read off the oriented matroid;
   stalks + "generalization maps" per sign-vector face. DO: complete categorical machinery for
   sheaves constructible w.r.t. exactly our stratification (sign vectors = F-A's closed-convention
   bits). DO NOT: anything neural — no local affine forms, no sections-as-evaluation, no compute,
   no H⁰/H¹ census for a CPWL function's data.
2. **Seely 2025/26 (PC sheaf cohomology)** — linear predictive-coding nets as cellular sheaves on
   the layer graph; δ⁰ = prediction errors; H⁰ = zero-error activation patterns, H¹ = irreducible
   error patterns; Hodge decomposition explains learning stalls. DO: the only prior work we found
   computing NN cohomology as a *diagnostic invariant* of a network's own weights. DO NOT: ReLU/
   piecewise structure, input-space arrangements, function representation, storage, incremental
   evaluation; H¹ is over the graph's edges, not over cell incidences of the function's domain.
3. **Grant & Wang (NeurIPS 2026) + P. Wang 2026 (explanations as presheaves, arxiv.org/abs/2603.17141)**
   — sheaf decompositions of representations/explanations; the latter PROVES gluing can fail
   (separated-but-not-sheaf), i.e., "local explanations need not assemble globally." DO:
   interpretability via section existence; the exact rhetorical slot our frontier sits in. DO NOT:
   the network-function object, exact small-class computation, cost claims.
4. **Robinson 2017/2020 (sensor sheaves)** — the canonical applied gluing calculus: sections =
   consistent readings, consistency radius for approximate sections, cohomology flags fusion
   problems. DO NOT: networks, arrangements, or any exact-CPWL content.

---

## 3. THE NOVELTY GAP (scope-caveated)

**Open, as far as 14 source-backed queries establish:** for the small-net class where F-A already
computes everything exactly, the *terminal sheaf* — a cellular sheaf on the arrangement complex
whose stalks are the FD masked-affine terminal data per cell and whose restriction maps are the
masking/sign projections — has never been defined, nor its H⁰/H¹ computed, nor its behavior
under weight perturbation measured. Concretely open questions:

(Q1) **Is H¹ of the terminal sheaf ever nonzero in the [2,2,2,1] fully-cutting class?** H⁰ = the
space of globally consistent selections of local terminal data = the space of CPWL functions
gluable from the net's own local forms (contains the net's f; its dimension measures terminal
degeneracy/dupes — cf. exp-014's gluing-by-equal-term criterion and the dupe/zero-form mechanisms).
A nonzero H¹ would be a genuine gluing obstruction carried by the net's OWN data. Predicted
witnesses: the five anti-signed escape species S1–S5 of exp-016 (their "ε-transports" are exactly
re-glueings of local masked-form data that agree on shared faces), and wall-stratum members.
Caveat honestly stated: the class is contractible 2D and the stalks are free vector spaces, so
H¹ ≡ 0 is a live possibility — which would itself be a registered theorem ("the terminal sheaf is
soft in this class") killing interpretation (b) at this scope.

(Q2) **Perturbation locality as a cost law.** F-A's wall machinery implies: off-wall, a small
perturbation of a single weight changes NO combinatorial data (struct_key is drift-free across
wall-free chambers — already an F-A empirical law), so the sheaf changes only in its numerical
stalk data, and only in stalks downstream of the perturbed weight; crossing a wall changes only
cells adjacent to the moved hyperplane. NO prior art measures "how much of an exact per-region
representation must be rebuilt after a one-weight perturbation" (query 10: NO-HIT). A precise,
scope-caveated claim ("incremental exact re-evaluation cost = O(changed cells), not O(cells)")
appears testable and unclaimed.

**What is NOT open (be brutal):** "evaluate-by-gluing" as a single-input compute primitive. For
one input, gluing is strictly worse than the F-D/exp-018 REGION form (point-location + affine
lookup) — a forward pass is O(#params) and no sheaf formalism changes that. Batching is also
already covered by the exact region tables. The sheaf's ONLY honest compute angle is the
incremental/perturbation one (Q2); its only honest interpretability angle is the cohomological
one (Q1). The functorial view (c) is open but risks being pure vocabulary unless it yields a
theorem the F-A tables cannot state (see §7).

---

## 4. THE FIRST ATOMIC PROBE (small, exact, CPU-only, pre-registerable)

**Name:** FE-P1 "Terminal-sheaf census + perturbation locality on the [2,2,2,1] class."

**Concrete question (pre-registered, falsifiable):**
For the 408-member ν-family + 6 designed nets (exp-015/016 universe, d=2, exact Fractions):
(a) define the terminal sheaf T_Θ on the FD-cell complex (stalk at FD cell c = the vector space
spanned by the output terms of all pieces incident to c, with the FD-terminal masked-form data of
exp-015 as generators; restriction to a face = the masking/sign projection the machinery already
evaluates; an "Aff sheaf" control with all-affine stalks runs in parallel);
(b) compute dim H⁰ and dim H¹ by exact cellular cochain linear algebra (the complex has ≤ ~10
cells per member — trivial CPU cost; cf. Polymake cellularSheaves for prior tooling);
(c) perturb one weight w by ε with ε below the exact distance to the wall set (computable from
F-A wall data), and separately ε crossing exactly one wall; count (i) FD cells with changed
joint-dim/parent tables, (ii) terminal forms requiring recomputation, (iii) exact op counts for
incremental rebuild vs full rebuild, under exp-018's registered cost model.

**Predicted outcomes (pre-registered):**
- P1 (cohomology): H⁰ = 1 + (#dupe/inactive pieces) per member, machine-checkable against
  exp-015's dupe censuses; H¹ = 0 for all interior (non-wall) members; H¹ ≠ 0 occurs ONLY on wall
  strata, and if at all, on members exhibiting the anti-signed escape species. FALSIFIER of the
  whole interpretability layer: H¹ ≡ 0 everywhere including wall members ⇒ cohomology is vacuous
  in this class (register the softness theorem, close direction (b) at this scope).
- P2 (locality): off-wall one-weight perturbation changes ZERO combinatorial entries (joint-dim
  tables, parent regions, struct_key) and only the arithmetically-downstream terminal forms;
  incremental rebuild ops < full rebuild ops by a measurable factor per member; wall-crossing
  changes confined to cells adjacent to the moved hyperplane's old AND new positions.
  FALSIFIER: any off-wall combinatorial change anywhere refutes locality (and would contradict
  the standing struct_key stability law — high prior confidence).

**Metrics:** exact-Fraction cohomology dims; exact op counts (exp-018 §2 models); counts of
changed cells/forms/pattern bits; wall-distance certificates for ε. Runtime: minutes, CPU-only.

**F-A asset reuse:** exp-015 census (parents, joint-dim tables, FD terminals, exact Fractions,
the 414-member universe), exp-022 wall sets (ε bounds, chamber membership), struct_key (combinatorial
constancy), exp-018 cost models (ops accounting), exp-016 species list S1–S5 (predicted H¹
witnesses). No new geometry engine needed — the sheaf is READ OFF the existing tables; only the
cochain complex + H⁰/H¹ solver is new code (small).

---

## 5. INTERCHANGEABILITY

**Reuses (in):** F-A machinery = the sheaf's stalks/restrictions verbatim (the ledger's claim that
"FD-terminal masked-form data serves F-E" is CONFIRMED by inspection of exp-015/018 semantics);
F-A walls = exact perturbation-chamber boundaries; F-A escape species = predicted obstruction
generators; F-D/exp-018 = the evaluation baseline any gluing claim must beat.

**Gives back (out):**
- → F-D: an H¹ ≡ 0-in-interior theorem (if P1 lands) = a *gluing-uniqueness* certificate for
  arrangement-compiled diagrams — local terminal data determines the global function uniquely on
  wall-free chambers, strengthening F-D's canonicity program; section-space dims as candidate
  representation-independent invariants companioning struct_key.
- → F-A: an obstruction-theoretic PROOF route for the ε-transport census (Prop 2′ / the five
  species): "admissible transport exists ⟺ a class in H¹ of the perturbed-mask sheaf vanishes" —
  turning exp-015's exhaustive machine census into a theorem candidate.
- → F-C: H⁰ / terminal-degeneracy counts = exact piece-count predictions for hinge-polynomial
  expansions (gluable vs non-gluable atom boundaries).
- → F-B: the stalk-restriction diagram on the face poset is a Kapranov–Schechtman-style quiver
  invariant — a candidate Newton-polytope-companion for tropical normal forms.
- → all: the Polymake-cellularSheaves line (arxiv 1612.09526) means F-E needs no new tooling
  paradigm, only exact small linear algebra in the house style.

---

## 6. GO/NO-GO

**CONDITIONAL GO — fund ONLY the atomic probe FE-P1 (both halves), time-boxed; NO-GO on the broad
"evaluate-by-gluing compute primitive" and on the open-ended functorial program until P1 lands.**

Reasons, brutal:
1. **Vocabulary risk is real and largest for (a) and (c).** The sheaf-of-the-network for a fixed
   small net IS the F-A/exp-018 table data re-indexed; stalks = FD terminals, restrictions =
   masking, sections = consistent evaluations. Absent new theorems, "networks as sheaves" is a
   re-labelling the applied-sheaf survey (2502.15476) would file as vocabulary — and that survey's
   own assessment is that positive-degree cohomology utility is largely undemonstrated. Seely's
   PC paper shows cohomology of a network's OWN wiring CAN be informative — but only for linear
   PC dynamics, a warning that the nontrivial content lives in specific structures, not the word
   "sheaf."
2. **What could make it mathematics:** (i) a proven dichotomy "H¹ vanishes off walls, and nonzero
   classes are exactly the escape species" — an obstruction-theoretic theorem explaining exp-016's
   five-species census, checkable against frozen artifacts; (ii) a measured incremental-rebuild
   cost law with exact certificates. Both are cheap, falsifiable, and re-use frozen machinery.
   Either outcome (nonzero H¹ found, or proved-soft with H¹ ≡ 0 + the locality law) is a
   registerable atomic result; the second is a legitimate negative result that closes (b) at this
   scope and still hands F-D the gluing-uniqueness certificate.
3. **What would make it vocabulary (pre-committed kill criteria):** P1(a) yields H¹ ≡ 0 with no
   correlation to the species census AND H⁰ carries nothing beyond exp-014's piece-gluing counts;
   P1(c) yields no measurable incremental advantage over naive rebuild. Then F-E closes as
   "formalized F-A data, no new content," with the honest note that the categorical language added
   proof machinery but no new theorems or cheaper compute.
4. **Strategic fit:** F-E is the only strand whose first probe is pure read-off + linear algebra
   over ALREADY-FROZEN artifacts (near-zero new-engine cost, minutes of CPU), so its
   information-per-cost is the best in the portfolio even under the brutal interpretation.

**Recommended status transition:** SCOUTING → PROBING (FE-P1 only; pre-register per the two-hands
protocol; reuse exp-015/022/018 artifacts as inputs; ~1 window of work).
