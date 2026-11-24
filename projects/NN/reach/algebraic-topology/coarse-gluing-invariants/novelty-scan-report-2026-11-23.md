# Adversarial novelty scan — Direction C: gluing/local-to-global invariants of ReLU functions as function-distinguishing tools

Date: 2026-11-23. Stance: adversarial (find prior work that already does the claim, under any terminology).
Claim under test: computable local-to-global (sheaf-theoretic) invariants of the *function* (local-section extension classes, gluing data of per-region affine pieces, cohomological/combinatorial invariants assembled from local data over the fold set / polyhedral decomposition) can distinguish network functions that (a) parameter-based invariants (weights mod permutation/rescaling) and (b) region-arrangement invariants fail to distinguish.

## 1. Query log

| # | Query / fetch | Result |
|---|---|---|
| 1 | websearch: `"cellular sheaf" neural network piecewise linear function` | Bosca–Ghrist "Neural Networks as Local-to-Global Computations" (arXiv:2603.14831); Sheaf-NN/GNN line (Bodnar, Barbero, Hansen–Gebhart); Seely "Sheaf Cohomology of Linear Predictive Coding Networks" (PMLR v282); Bosca et al. "Topological Signatures of ReLU NN Activation Patterns" (PMLR v321) |
| 2 | websearch: `sheaf cohomology ReLU neural network activation patterns invariant` | Same cluster; plus Alexandr–Montúfar "Constraining the outputs of ReLU neural networks" (arXiv:2508.03867, ReLU pattern varieties); Agrawal–Ostrowski "A Classification of G-Invariant Shallow Neural Networks" (arXiv:2205.09219, group cohomology H^1); "Neural Networks as Local-to-Global Computations" again |
| 3 | websearch: `"gluing" OR "gluing data" "piecewise linear" function classification invariant local sections` | Only generic PWL representation/approximation papers (Chen–Garudadri–Rao; Tao et al. survey; Koutschan–Ponomarchuk–Schicho; Toriello–Vielma). Nothing on gluing invariants of PL functions |
| 4 | websearch: `"constructible sheaf" machine learning neural network piecewise linear` | Nothing bridging constructible sheaves to NN functions; SNN graph line again |
| 5 | websearch: `"real log canonical threshold" neural network Watanabe singularity invariant distinguishing` | Watanabe's SLT line (JMLR 2013, EMS 2012, monograph), Wei et al. "Deep Learning Is Singular", Kosta–Windisch "Classification of real hyperplane singularities by real log canonical thresholds" (arXiv:2411.13392) — all parameter-space statistical invariants |
| 6 | webfetch arXiv:2611.20346 (Finkel–Fu–Wu) | Abstract read first-hand (§2) |
| 7 | webfetch arXiv:2603.14831 (Bosca–Ghrist) | Abstract read first-hand (§2) |
| 8 | webfetch arXiv:1805.07091 (Zhang–Naitzat–Lim) | Abstract read first-hand (§2) |
| 9 | webfetch arXiv:2003.02332 (guessed ID for Robinson) | **Wrong ID** — unrelated condensed-matter paper (Carvalho–Biancalana). Not Robinson's paper |
| 10 | websearch: `Robinson "Sheaves are the canonical data structure for sensor integration" arXiv` | Correct ID arXiv:1603.01446; abstract + full text obtained (data-fusion side) |
| 11 | webfetch arXiv:2508.03867 (Alexandr–Montúfar) | Abstract read first-hand (§2) |
| 12 | webfetch arXiv:2509.05894 (Fu, toric geometry) | Abstract read first-hand (§2) |
| 13 | websearch: `tropical geometry ReLU "patching" OR "gluing" invariant function equivalence` | Zhang–Naitzat–Lim; Maragos–Charisopoulos; Lezeau et al. computational tropical geometry; **Fu "Toric geometry of ReLU neural networks" (arXiv:2509.05894)** — function-side, closest algebraic-geometric work; no gluing-invariant separation results |
| 14 | websearch: `"local-to-global" invariant "piecewise linear" OR "piecewise affine" function cohomology distinguish` | Only textbook sheaf expositions; Adeeb–Troitsky (order structure of locally PA functions); nothing on NN functions |
| 15 | websearch: `Kahlert Chua "canonical piecewise-linear" representation complete parametric` | Kahlert–Chua Berkeley ERL reports M89/32 & M90/26 (abstracts read); Chua–Deng 1988; consistent-variation-condition line. Representation/parameter-counting program, no distinguishing invariants |
| 16 | websearch: `sheaf of piecewise linear functions polyhedral complex extension cohomology obstruction global section` | Robinson "Nyquist theorem for cellular sheaves" (sheaf of PL functions on graphs, sampling obstructions — signal processing); **Kashiwara–Schapira "Piecewise linear sheaves" (arXiv:1805.00349)**; Gross–Siebert-style "gluing data"/MPL sheaves in log/tropical geometry (different object, see §4); Di Rocco et al. splines |
| 17 | websearch: `"linear regions" arrangement does not determine function ReLU "same arrangement" OR "identical linear regions" different functions` | Grigsby–Lindsey–Rolnick "Hidden Symmetries of ReLU Networks" (ICML 2023); Hanin–Rolnick "Surprisingly Few Activation Patterns"; Stargalla–Hertrich–Reichman (NeurIPS 2025, counting complexity); Gaines–Bi "Characterizing the Discrete Geometry of ReLU Networks" (ICLR 2026, connectivity graphs of the region complex). All arrangement/parameter side |
| 18 | webfetch arXiv:2205.09219 (Agrawal–Ostrowski) | Abstract read first-hand (§2) |
| 19 | webfetch arXiv:1805.00349 (Kashiwara–Schapira) | Abstract read first-hand (§2) |

Searches 3, 4, 14 (the claim verbatim under several phrasings) returned **nothing** that constructs a gluing invariant of a network *function* over its input-space decomposition.

## 2. Nearest works (abstracts read first-hand)

### N1. Bosca & Ghrist, "Neural Networks as Local-to-Global Computations" — arXiv:2603.14831 (math.AT, Mar 2026)
What it does: builds a cellular sheaf from a feedforward ReLU network with one vertex per intermediate quantity of the forward pass (pre-activations, activations, output) and restriction maps encoding each computational step. The relevant cohomology **vanishes** (unitriangular coboundary ⇒ relative cohomology = 0); the forward pass is the unique harmonic extension; sheaf heat equation used for bidirectional training without backprop.
**Exact delta vs our claim:** the sheaf lives on the *computation graph*, not on the input-space polyhedral decomposition of the function; the cohomology is trivial by construction, so it is explicitly NOT a distinguishing invariant; nothing is separated beyond parameters/arrangements. Closest terminological collision ("local-to-global", ReLU, sheaf), completely different object.

### N2. Finkel, Fu & Wu, "Canonical activation patterns and ReLU pattern varieties" — arXiv:2611.20346 (math.CO, Nov 2026)
What it does (confirmed known neighbor): studies polynomial relations among coefficients of affine maps for prescribed activation patterns; introduces pattern stability; resolves a problem of Alexandr–Montúfar (defining ideal of the pattern variety when the wall graph is connected); establishes a hierarchy of progressively weaker equivalence relations (labeled combinatorial equivalence ↔ equality/permutation equivalence of canonical pattern sets ↔ equivalences of associated varieties); functional dimension ≤ dim of canonical pattern variety, with exact formulas for nondegenerate shallow nets.
**Exact delta:** all invariants live on the parameter/coefficient side (varieties of coefficient tuples, pattern sets) and on combinatorial data of the arrangement; no sheaf/gluing invariant of the function over its fold set is constructed, and no claim of separating functions with identical arrangements and identical parameter-orbits is made. This is the strongest adjacent equivalence-hierarchy program; our claim is strictly on the function side and strictly gluing-theoretic.

### N3. Alexandr & Montúfar, "Constraining the outputs of ReLU neural networks" — arXiv:2508.03867 (math.AG, 2025/rev. 2026)
What it does: ReLU output/pattern varieties — algebraic varieties from the piecewise-linear structure of outputs across activation regions (rank constraints on outputs within each region); polynomial equations characterizing representable functions; dimension results.
**Exact delta:** parameter-space algebraic constraints (what output tuples are achievable), not local-to-global invariants of a fixed function; no separation of arrangement-equivalent functions; no sheaf theory.

### N4. Fu, "Toric geometry of ReLU neural networks" — arXiv:2509.05894 (math.AG, Sep 2025, rev. Nov 2026)
What it does: given a CPWA function f and an architecture, defines the ReLU fan, ReLU toric variety, and ReLU Cartier divisor of a network; gives a **complete characterization of functions realizable by unbiased shallow ReLU nets with rational weights via intersection numbers of ReLU Cartier divisors with torus-invariant curves**; decomposes PL functions into shallow/non-shallow components. Explicitly notes examples of PL functions with "a symmetric bent hyperplane arrangement" that are NOT realizable — i.e., arrangement data alone underdetermines realizability.
**Exact delta:** this is the nearest *function-side* algebraic-geometric invariant program. Intersection numbers are global invariants assembled from local (cone-wise divisor) data — structurally "local-to-global". BUT: (i) the invariant answers a *realizability* question (is f in the image of an architecture), not a *distinguishing* question (separate f, g that params/arrangements conflate); (ii) restricted to unbiased shallow nets with rational weights; (iii) no sheaf/cohomological machinery, no section-extension classes, no claim of strictly exceeding arrangement+parameter invariants. Our claim is unaddressed, but this paper is the one to cite as nearest and to differentiate against carefully.

### N5. Zhang, Naitzat & Lim, "Tropical Geometry of Deep Neural Networks" — arXiv:1805.07091 (ICML 2018)
What it does (confirmed known neighbor): ReLU networks ≡ tropical rational maps; linear regions ↔ vertices of associated polytopes; decision boundaries ↔ tropical hypersurfaces; depth/expressivity bounds.
**Exact delta:** representation theorems and counting/expressivity; no gluing invariants, no function-distinguishing equivalence theory.

### N6. Kashiwara & Schapira, "Piecewise linear sheaves" — arXiv:1805.00349 (IMRN 2019)
What it does: microlocal characterization of derived PL sheaves (constructible sheaves constant on finitely many convex polyhedra of a real vector space); the triangulated category of PL sheaves is generated by convex-polyhedra sheaves; PL gamma-sheaves. Motivation: polyhedra as building blocks for high-dimensional barcodes.
**Exact delta:** pure sheaf-theoretic machinery over polyhedral stratifications of R^n — the natural home for our instruments — but no connection to neural networks or to PWL *functions* anywhere; no invariants computed, nothing distinguished. A different-terminology trap (see §4).

### N7. Bodnar, Di Giovanni, Chamberlain, Liò, Bronstein, "Neural Sheaf Diffusion" (NeurIPS 2022) + follow-ups (Barbero et al. 2022; Bayesian SNNs; Cooperative SNNs, ICLR 2026)
What it does (confirmed known neighbor): cellular sheaves over *graphs* to model heterophily/oversmoothing in GNNs; sheaf Laplacians learned from data.
**Exact delta:** data/graph side (input is a graph with features); sheaf is a model architecture, not an invariant of a network function; confirmed delta as suspected.

### N8. Robinson, "Sheaves are the canonical data structure for sensor integration" — arXiv:1603.01446 (Info. Fusion 2017)
What it does (confirmed known neighbor): sheaves encode heterogeneous local sensor observations; consistency radius, approximate sections, H^1 measures obstruction to fusing local data.
**Exact delta:** the "local sections + gluing obstruction" toolkit is present, but sections are sensor readings over an environment, not affine pieces of a network function; no NN content. Note: the internally circulated arXiv ID 2003.02332 is wrong.

### N9. Bosca, Rask, Tanweer, Tawfeek, Stone, "Topological Signatures of ReLU NN Activation Patterns" — PMLR v321 (TAG-DS 2025)
What it does: computes the polytope decomposition of feature space induced by a trained network; Fiedler partition of the dual graph of the cell complex correlated with decision boundaries; **homology of the cellular decomposition** correlated with training loss/cell count.
**Exact delta:** topological invariants *of the region complex itself* — i.e., refinements of arrangement data — not gluing data of affine pieces; invariants used for correlation with training, not to separate functions that arrangements conflate. If homology-of-arrangement counted as "local-to-global of the function" the claim would be weakened; it does not, because the homology is of the arrangement complex alone and ignores the affine pieces' attachment data.

### N10. Agrawal & Ostrowski, "A Classification of G-Invariant Shallow Neural Networks" — arXiv:2205.09219 (NeurIPS 2022)
What it does: classifies all G-invariant shallow ReLU architectures via signed permutation representations; classification equivalently by **first group cohomology classes H^1(G,M)**; proves architectures in inequivalent cohomology classes coincide in function space only for zero weights.
**Exact delta:** cohomology of the symmetry group G classifying *weight-sharing architectures*; not cohomology over the function's input decomposition; not a function invariant (the cohomology class labels parameter-space components). Terminology trap: "cohomology classifies networks" sounds adjacent but is orthogonal.

### N11. Kahlert & Chua, "The Complete Canonical Piecewise-Linear Representation" (UCB/ERL M89/32, M90/26, 1989–90) + Chua–Deng 1988
What it does (confirmed known neighbor): canonical absolute-value/nested representation of ALL continuous PWL functions; exact count of independent parameters from boundary geometry (degenerate k-th order intersections of region boundaries); consistent-variation condition for canonical representability.
**Exact delta:** representation and parameter-counting program; the parameter count is derived from the *arrangement*, hence cannot exceed arrangement information; no function-distinguishing gluing invariants.

### N12. Watanabe's RLCT line (JMLR 14, 2013; EMS 2012; Wei et al., "Deep Learning is Singular") + Kosta–Windisch arXiv:2411.13392 (rlct of real hyperplane arrangements, Sage implementation)
What it does: real log canonical threshold (learning coefficient) as a birational/local singularity invariant of the KL function K(w) in parameter space; used for model selection, effective dimension; Kosta–Windisch give computable combinatorial formulas for hyperplane arrangements.
**Exact delta:** local singularity invariants of the *parameter-to-distribution* map relative to data, not of the input-space PL function; RLCT is never used to distinguish two network functions, and it requires a truth/prior triple. Combinatorial-computability precedent only.

### Also checked (arrangement/parameter baseline, abstracts seen via proceedings)
- Grigsby–Lindsey–Rolnick, "Hidden Symmetries of ReLU Networks" (ICML 2023): parameter-space symmetries vs function space — sharpens our baseline (a); no function-side invariants.
- Gaines–Bi, "Characterizing the Discrete Geometry of ReLU Networks" (ICLR 2026): connectivity graphs of region complexes, degree/diameter bounds — arrangement-side combinatorics.
- Stargalla–Hertrich–Reichman (NeurIPS 2025): #P-hardness of counting regions; notes two activation regions can share an affine function (arrangement richer than function invariants there), but complexity-theoretic, not invariant-theoretic.
- Seely, "Sheaf Cohomology of Linear Predictive Coding Networks" (PMLR v282): cohomology of *linear* PC networks' inference dynamics; dynamics side, not function distinguishing.

## 3. Verdict

**SCOPED-NOVEL.**

No found work constructs or uses a gluing/local-to-global invariant of the network *function* (sheaf over the input-space polyhedral/fold-set decomposition, section-extension classes, gluing data of the affine pieces) to distinguish functions that parameter- and arrangement-based invariants fail to distinguish. The three nearest works and their exact deltas:

1. **Fu, arXiv:2509.05894 (toric geometry)** — nearest function-side invariant program: intersection numbers of ReLU Cartier divisors (local cone data assembled globally) characterize *realizability* by shallow unbiased rational-weight nets; not a separating invariant for arrangement-equivalent functions, no sheaf/cohomology, shallow-only.
2. **Finkel–Fu–Wu, arXiv:2611.20346** — nearest equivalence-hierarchy program: pattern-variety equivalences and canonical pattern sets live on the parameter/coefficient side; no gluing invariant of the function; does not claim separation beyond arrangement+parameter data.
3. **Bosca–Ghrist, arXiv:2603.14831** — nearest sheaf-of-a-ReLU-network construction, but over the computation graph with vanishing cohomology; explicitly not an invariant, used for training dynamics.

Why SCOPED and not unqualified NOVEL: (i) the sheaf-over-polyhedral-decomposition machinery exists and is mature (Kashiwara–Schapira PL sheaves, Robinson's section/consistency toolkit, cellular sheaf formalism), so the claim's novelty is in the *construction + distinguishing application*, not in the instruments; (ii) the neighborhood is unusually active (three 2025–26 arXiv papers within one move of the claim), and Fu arXiv:2509.05894 already demonstrates that arrangement data underdetermines the function class (its non-realizable symmetric-arrangement examples) — a reviewer could ask why gluing invariants are needed rather than toric intersection numbers; (iii) if any invariance statement is proven, it must be checked against Finkel–Fu–Wu's hierarchy (their equivalence relations are exactly the ones a gluing invariant must be shown to refine).

Not CONTRADICTED: nothing asserts the contrary (that arrangements+parameters always suffice, or that gluing invariants cannot distinguish). Not ANTICIPATED-BY: no single work, nor the union of those found, performs the claimed construction + application.

## 4. Different-terminology traps

1. **"PL sheaf" / "piecewise linear sheaf"** (Kashiwara–Schapira, and the Kashiwara–Schapira school) means a *constructible sheaf constant on polyhedra* — not a sheaf of PL functions, not gluing data of affine pieces. Searches for "PL sheaf neural network" would surface this line and look deceptively on-target.
2. **"Cellular sheaf" in the NN literature** = sheaf on a graph (computation graph or data graph): Bodnar et al., Bosca–Ghrist, Seely. The base space is never the input-space decomposition of the function.
3. **"Gluing data"** in tropical/logarithmic geometry (Gross–Siebert program; "open/closed gluing data", MPL sheaves, Chern classes of multi-valued PL functions — e.g., arXiv:2004.00523) is a precise, unrelated technical term for fan/affine-manifold transition data. Same phrase, different field; a keyword search on "gluing data piecewise linear" drowns in it.
4. **"Local-to-global"** in the sheaf-NN context (Bosca–Ghrist title) refers to harmonic extension of boundary data along the forward pass — not to sheaf cohomology over the function's linearity regions.
5. **"Cohomology classifies neural networks"** (Agrawal–Ostrowski) = group cohomology of the symmetry group G, classifying weight-sharing patterns — not sheaf cohomology of a function.
6. **"Topological signature of activation patterns"** (Bosca et al., PMLR v321) = homology of the region complex — an arrangement refinement, ignoring the affine pieces; superficially close to "combinatorial invariants assembled from local data".
7. **"Learning coefficient" / RLCT** sounds like a computable local singularity invariant of a "learning machine", and Kosta–Windisch even compute it combinatorially for hyperplane arrangements — but the arrangement is in *parameter space* (KL zero set), and the invariant is statistical, not function-side.
8. **"Local sections"** in Robinson's sensor sheaves = local sensor readings; in Bosca–Ghrist = diffusion states. Neither is a section of the network function over a region decomposition.

## 5. Access notes

- All abstracts in §2 were read first-hand (arXiv abstract pages fetched; PMLR/IEEE pages via search-result full text of the publisher pages). arXiv:2003.02332 was fetched in error (wrong ID, unrelated paper) and corrected to arXiv:1603.01446 for Robinson.
- Kahlert–Chua reports accessed as Berkeley ERL tech-report scans (abstracts read from the PDFs); Chua–Deng 1988 abstract read from IEEE page.
- No paywalled paper was characterized from title alone; the few journal items (Watanabe EMS chapter, Chua–Deng) were verified via freely available abstracts/PDF preprints. Nothing was inaccessible to the point of blocking the verdict.
