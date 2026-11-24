# F-D SCOUT REPORT — ARRANGEMENT-COMPILED DECISION DIAGRAMS
Scout: F-D (frontier compiled from GOAL.md + knowledge/FRONTIERS.md F-D brief).
Date: 2026-11-19. Repo: READ-ONLY consultation; scratch: …/T/opencode/scoutFD/.
Verdict up front: **GO** (with an honest novelty re-scope: "exact compilation of a
NN to a decision TREE" is NOT novel — RENTT (Nov 2025) and Aytekin (2022) do it;
the novel core is the REDUCED, ORDERED **DAG** (shared, BDD-style) over arrangement
point-location tests, its **canonicity theorem** under covector semantics, and
**exact size laws** on a controlled exact-rational universe).

---

## 1. PRIOR-ART SEARCH RECORD (query → best sources → verdict)

websearch/webfetch WERE available; all items below were verified against live
sources (URLs given). Verdicts: ALREADY-DOES-X / ADJACENT / NO-HIT.

| # | Query | Best sources | Verdict |
|---|---|---|---|
| 1 | "decision diagram exact representation neural network ReLU compilation" | **RENTT**: Monke, Fresz, Bernreuther, Chen, Huber, *Efficiently Transforming Neural Networks into Decision Trees: A Path to Ground Truth Explanations with RENTT*, arXiv:2511.09299 (Nov 2025), https://arxiv.org/abs/2511.09299 | **ALREADY-DOES-X** (exact equivalent decision TREE of NNs incl. ReLU/CNN/RNN, runtime+memory-efficient, code public; abstract concedes trees are "multivariate and thus possibly too complex to understand") |
| 2 | "BDD binarized neural network verification exact" | **BDD4BNN**: Zhang, Zhao, …, Song Fu et al., CAV 2021, https://link.springer.com/doi/10.1007/978-3-030-81685-8_8 + journal version *Precise Quantitative Analysis of Binarized Neural Networks: A BDD-based Approach*, https://doi.org/10.1145/3563212; **EEV**: Jia & Rinard, NeurIPS 2020, https://proceedings.neurips.cc/paper/2020/hash/1385974ed5904a438616ff7bdb3f7439-Abstract.html (verified: SAT-based exact verification, not diagram representation) | **ADJACENT** (exact BDD compilation exists — but only for BINARIZED nets on BOOLEAN input; verification/counting use only; no affine leaves, no size laws, no canonicity goal) |
| 3 | "piecewise linear function decision diagram representation" | *Learning with continuous piecewise linear decision trees* (G)PWL-DT, https://www.sciencedirect.com/science/article/abs/pii/S0957417420309404 (LEARNED trees, not exact compilation) | **NO-HIT** (no exact-diagram-for-PWL work found) |
| 4 | "point location hyperplane arrangement data structure query time" | Meiser, *Point Location in Arrangements of Hyperplanes*, Inf. Process. Lett. 1993 (https://www.semanticscholar.org/paper/315740b6a610d9e263d723f31900474e84b16e65); Chazelle–Friedman TR-333-91 (O(n^d) space, O(log n) query, https://cs.princeton.edu/research/techreps/TR-333-91); *A Nearly Quadratic Bound for Point-Location in Hyperplane Arrangements in the Linear Decision Tree Model*, https://link.springer.com/article/10.1007/s00454-018-0043-8; *Decomposing Arrangements of Hyperplanes: VC-Dimension, Combinatorial Dimension, and Point Location*, http://link.springer.com/10.1007/s00454-019-00141-7 | **ADJACENT** (classical: adaptive point location O(log n) query with O(n^d) storage; NOT a representation of the FUNCTION, no affine leaves, no canonicity, no ReLU tie-in) |
| 5 | "canonical representation piecewise-linear functions Chua" | Chua & Kang 1977 (Proc. IEEE 65), *Section-wise PWL functions: canonical representation*; Chua & Deng 1988 *Complete canonical PWL representation*; Julián et al., *A canonical representation of high-dimensional continuous PWL functions*, https://doi.org/10.1109/81.964426; *A canonical representation for piecewise-affine maps*, https://www.researchgate.net/publication/3184299 | **ALREADY-DOES-X** (canonical PWL forms exist — but ALGEBRAIC (sums of hinges/abs values), not decision diagrams; pre-ReLU-era; no architecture-relative size laws) |
| 6 | "linear decision diagram threshold gate branching program complexity lower bounds" | Björner & Lovász, *Linear decision trees, subspace arrangements and Möbius functions*, JAMS 7(3):677–706, 1994, https://www.ams.org/journals/jams/1994-07-03/S0894-0347-1994-1243770-0/; *Lower Bounds for Linear Decision Lists*, arXiv:1901.05911 (MAJ∘XOR needs 2^{0.18n}); *Alternation Depth of Threshold Decision Lists*, ICALP 2026, https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.148/LIPIcs.ICALP.2026.148.pdf | **ADJACENT** (exact size/depth LOWER-BOUND machinery for linear-test decision structures exists — tree/list models only; nothing on reduced DAGs for ReLU-net functions) |
| 7 | "number of linear regions ReLU network exponential Telgarsky sawtooth" | Telgarsky 2015, arXiv:1509.08101; Serra et al. 2018, arXiv:1711.02114; *The Computational Complexity of Counting Linear Regions in ReLU NNs*, arXiv:2505.16716; *Characterizing the Discrete Geometry of ReLU Networks*, arXiv:2606.07728 (region graph with input-dimension-independent diameter bound) | **ALREADY-DOES-X** (region-count exponentiality + hardness of counting; these are the SIZE-LAW constraints: #pieces can be exp. in depth, and counting it is computationally hard → compilation cost caveat) |
| 8 | "reduced ordered binary decision diagram canonicity uniqueness Bryant" | Bryant 1986/1992, https://cs.ubc.ca/~ajh/courses/cpsc513/bryant-bdd-acmcs92.pdf (ROBDD = canonical under fixed variable order); Somenzi survey | **ALREADY-DOES-X** (for BOOLEAN functions over independent binary variables — the theorem F-D must ADAPT, not re-prove; its proof breaks where "variables" are affine tests with oriented-matroid-constrained joint realisability and continuous tie handling) |
| 9 | "Manino inactive canonical form ReLU locally exact" | Manino, *Towards Global NN Abstractions with Locally-Exact Reconstruction*, arXiv:2210.12054 / Neurocomputing 2023, https://www.sciencedirect.com/science/article/pii/S0893608023003039 | **ADJACENT** (exact ReLU transformation + global overapprox bounds; not a diagram, no size laws vs weights, no reduced-form canonicity) |
| 10 | "linear decision tree OR branching program piecewise linear function arrangement" | Dobkin–Lipton 1979 volume/topological bounds, https://portal.acm.org/citation.cfm?doid=129712.129730; Agarwal, *Surface Approximation and Geometric Partitions* (linear decision tree constructions) | **ADJACENT** (same objects in computational geometry, different questions) |
| 11 | "exact enumeration linear regions ReLU rational arithmetic small networks" | Piwek et al. 2023 (exact #boundary/affine pieces via tropical methods, cited in https://arxiv.org/pdf/2405.20174); *Continuous Exact Explanations of Neural Networks* (exact per-subregion linear models; https://repository.kaust.edu.sa/bitstreams/f459dfad-63b0-4ba2-bb72-9a25320f18cd/download); *A Computational Tropical Geometry Framework for NNs*, arXiv:2405.20174 | **ADJACENT** (exact arrangement/piece enumeration known, incl. at rational arithmetic — the compilation ENGINE is known; none study the diagram as a data structure with size/canonicity laws) |
| 12 | "transforming neural networks into decision trees exact equivalence 2023" | **Aytekin, *Neural Networks are Decision Trees*, arXiv:2210.05189 (2022)**, https://arxiv.org/abs/2210.05189 (any activation, exact, incl. conv/skip; "computational advantages for small networks") — the work RENTT generalizes; also *Exact and Cost-Effective Automated Transformation of NN Controllers to DT Controllers*, ar5iv 2304.06049 (soft-DT, controller focus) | **ALREADY-DOES-X** (exact equivalence NN↔tree established; NO reduction/sharing theory, NO canonicity, NO exact size laws) |
| 13 | "OBDD ordered binary decision diagram ReLU network exact compilation if-then-else" | Kennesaw State group: *Using Logic to Explain and Formally Verify the Behavior of ReLU Neural Networks*, https://digitalcommons.kennesaw.edu/cgi/viewcontent.cgi?article=1716&context=cday (claims "first compiler to convert a ReLU NN into an OBDD" via triviality/membership tests); *Anytime Compilation of Binary Neurons to OBDDs*, https://www.researchgate.net/publication/398716453; *UR-0227 Compilation of Binary Neurons to OBDDs* | **ALREADY-DOES-X (weak venue)** — a ReLU→OBDD compiler exists as an undergrad-research lineage; NOT a reduced canonical form, no size laws, no measured query cost, weak peer review. MUST be cited; it caps the raw "first ReLU→diagram compiler" novelty claim |
| 14 | "minimal canonical form piecewise affine unique maximal affine regions" | *Minimal Representations of Tropical Rational Functions*, arXiv:2205.05647 (d=1: unique minimal representation, Prop. 17); Koutschan et al., *Representing PWL Functions by Functions with Minimal Arity*, arXiv:2406.02421 / RICAM rep 23-07, 24-11 | **ADJACENT** (uniqueness of minimal representation KNOWN for univariate tropical forms and for lattice-polynomial forms — none for reduced ordered DIAGRAMS of multivariate ReLU functions) |
| 15 | "Shih Darwiche compiling binarized neural network OBDD" | Shih, Darwiche, Choi, *Verifying BNNs by Angluin-style learning*, SAT 2019; Choi, Shi, Shih, Darwiche, *Compiling neural networks into tractable Boolean circuits*, AAAI-SS 2019, https://www.andyshih.com/assets/pdf/CSGDfomlas20.pdf; *On The Reasons Behind Decisions*, arXiv:2002.09284 (OBDD compiled FROM a BN classifier, guaranteed same decision) | **ADJACENT** (compilation-to-diagram as exact-equivalence tool: established for Boolean/Boolean-input models; the semantic domain there is discrete, avoiding exactly the real-input/covector difficulties) |
| 16 | (fetch) RENTT / Aytekin / EEV abstracts | full abstracts read | confirmed verdicts above |

Summary of the landscape: **exact compilation of NNs to decision TREES is done
and current (RENTT 2025)**; **exact OBDDs for BNNs are done (CAV 2021, SAT 2019)**;
**a ReLU→OBDD compiler exists in weak form (Kennesaw)**; **canonical PWL forms exist
but algebraic (Chua school)**; **point-location data structures exist (Meiser 1993)**;
**linear-decision-tree lower bounds exist (Björner–Lovász 1994)**. NO-HIT
everywhere for: reduced ordered DAG over arrangement tests with affine
leaves + canonicity theorem + exact architecture-relative size laws + measured
query cost on real-input ReLU nets.

## 2. THE SHARPEST EXISTING WORK (what they do / do NOT do)

1. **RENTT (Monke et al., arXiv:2511.09299, Nov 2025)** — exact equivalent
   multivariate decision TREE for ReLU (and CNN/RNN/other-activation) nets,
   runtime- and memory-efficient construction, rigorous proofs, public code
   (github.com/HelenaM23/RENTT); used for ground-truth (global/regional/local)
   feature importance vs LIME/SHAP. Does NOT: share subpaths (a tree, so
   identical subtrees are duplicated — no merge/eliminate rules, no DAG);
   state or prove any canonicity; give architecture-relative size LAWS
   (scalability experiments only); measure diagram query cost against the
   forward pass as a representation claim (runtime efficiency is of the
   CONSTRUCTION per the abstract); the tree's interpretability collapse is
   conceded in the abstract itself.
2. **Aytekin (arXiv:2210.05189, 2022)** — proof that any NN (any activation)
   = a decision tree, exactly; notes computational advantages for small
   nets. Does NOT: reduce/share, canonicalize, or state size laws.
3. **BDD4BNN (CAV 2021; TOSEM doi 10.1145/3563212) + Shih/Darwiche/Choi SAT 2019
   lineage** — exact OBDDs for BINARIZED nets on Boolean domains; quantitative
   verification (robustness counts) and explanations. Does NOT: handle
   real-input ReLU nets or affine leaves; study reduced-form uniqueness
   (BDD canonicity is inherited from Boolean semantics, unexamined);
   size-vs-weights laws; query cost vs forward pass.
4. **Kennesaw ReLU→OBDD compiler (C-Day 2023–2025, undergrad research)** —
   claims first ReLU NN → OBDD via triviality/membership tests. Weak venue,
   no reduced-canonical-form theory, no measurements as a representation
   study. Binding consequence: F-D's claim must be canonicity + size laws +
   exact measured trade-offs, NOT "first compiler".
5. **Supporting pillars (not competitors)**: Meiser 1993 (point location
   O(log n) query, O(n^d) space); Björner–Lovász 1994 (topological lower
   bounds for linear decision trees via subspace arrangements); Bryant 1986
   (ROBDD canonicity — the template to adapt); Telgarsky 2015 / Serra 2018 /
   arXiv:2505.16716 (region-count exponentiality and counting hardness —
   the adversarial cases any size law must scope around); Chua–Kang/Julián
   canonical PWL and tropical minimal-representation results 2205.05647
   (d=1 uniqueness — the competing algebraic canonicity, and a testable
   equivalence partner for F-B).

## 3. THE NOVELTY GAP (scope-caveated)

**Open, to the best of this search**: for real-input ReLU networks, the
decision-DAG (not tree) over arrangement point-location tests with affine
leaves, equipped with:
 (a) **Size laws per architecture**: exact node/leaf counts of the REDUCED
     diagram vs weight count — prior art gives tree blowups (exponential
     region counts, Björner–Lovász-type lower bounds) and NO sharing-aware
     upper/lower analysis. Note the honest tension: RENTT's trees already
     scale surprisingly per their experiments; the open question is whether
     DAG sharing is polynomially (or even constantly) smaller, and WHERE the
     phase boundary sits (prediction: sharing gain ≈ the exp-018 glue
     structure — pieces P << cells C is exactly what DAG sharing exploits).
 (b) **Canonicity theorem** (THE core novelty): Bryant's ROBDD uniqueness
     proof requires every variable assignment to be realizable and the
     semantics to be a function of the bit vector. For arrangement tests the
     sign patterns are covectors of an oriented matroid (constrained,
     non-independent) and the function lives on x, not on signs; unrealizable
     path prefixes must be handled by cell semantics; boundary (x ON a
     hyperplane) is ternary yet function-determined by continuity. The
     precise open question: *under a fixed orientation-canonical order of
     the wall hyperplanes, do merge+eliminate reduction rules yield a
     UNIQUE diagram for each continuous PWL function?* The proof does not
     transfer verbatim — the residual "subfunction" at a node is a function
     on a cell complex, not on free bits; the natural statement is
     uniqueness modulo the oriented matroid of the arrangement + the piece
     partition of f. Nothing found in the literature addresses this.
     (Contrast: d=1 tropical minimal-form uniqueness is known,
     arXiv:2205.05647 Prop. 17 — the multivariate diagram version appears
     open.)
 (c) **Query cost accounting** as a representation claim: diagram
     path-adaptive evaluation (expected ops ~ mean path length · 5 + 4)
     vs the dense exp-018 REGION rep (5W+5) and the forward pass — prior
     art (Kennesaw, RENTT) does not measure this against exact op models.
 (d) **Interpretability as paths**: each root-to-leaf path is a signed
     conjunction of hyperplane tests identifying one maximal affine piece —
     a reading rule absent from the tree literature (which concedes tree
     unreadability and falls back to feature importance).

## 4. THE FIRST ATOMIC PROBE (small, exact, CPU-only, pre-registrable)

**exp-FD-026 (proposed): "Reduced wall-diagrams of the [2,2,2,1] classes —
size, canonicity, query cost".**

- **Universe**: the F-A censused exact-rational nets already frozen: the
  ν-family members of exp-013/018 (408 nets) + the six designed exp-016 nets
  (d=2, box [-2,2]² certificate). Pure reuse — no new training.
- **Object**: a decision DAG whose tests are the exp-018 WALL lines in the
  registered orientation-canonical order (fixed convention = the "variable
  order"), whose leaves are exp-018 PIECE ids (affine (a,b) terms). Built
  from the exp-015 cell + term machinery via census.py's fix_output_bias
  dated layer (finding 100 — b3 must be added; verified).
- **Reduction rules (pre-registered definitions)**: (R1) merge isomorphic
  subtrees (same test index, same children); (R2) eliminate a node whose
  both branches reach the same PIECE for all realizable continuations
  (cell-semantics check against the covector set, exact Fractions).
- **Concrete questions + predictions (all falsifiable, exp-018 §2 cost
  models recited verbatim)**:
  - P1 (SIZE): `bytes_DAG < bytes_REGION = 16·3·(P+W) + 2^W + 8` on ≥90% of
    the universe (the 2^W dense routing term is what the DAG removes).
    Boundary formula analog of exp-018 F-2 to be stated exactly before runs.
  - P2 (SANITY/BOUNDS): DAG node count ≤ CELLS rep byte count on most of the
    universe; DAG ≥ W tests (each wall is required — exp-018 minimality
    transfers) and leaves = P exactly.
  - P3 (CANONICITY — the load-bearing hypothesis): three independent
    constructions (naive full covector tree then reduce; bottom-up memoized
    per-cell assembly; reduction under different cell-enumeration orders)
    yield byte-identical reduced DAGs (hash equality) for every net tested.
    Deliberate negative control: permuted wall orders yield DIFFERENT
    reduced diagrams (order-sensitivity, the ROBDD analog).
  - P4 (QUERY COST): mean path length over the registered probe grid <
    W (strictly fewer tests than the dense REGION evaluation) with exact
    mean ops recorded; and honest recording that at micro scale
    ops_DAG > ops_NET (expected — exp-018 already shows the forward pass
    wins ops at this size; the claim is relative to REGION, not to NET).
  - P5 (CROSS-CHECK): nets with equal exp-022 struct_key yield identical
    reduced DAGs (canonicity ↔ drift-free invariant alignment; any
    mismatch = a discovery about either object).
- **Metrics**: exact ops/bytes (exp-018 conventions: 16 bytes/rational,
  per-op counts), node/leaf/path-length statistics, uniqueness hashes,
  conversion cost (dim2d-call counts + wall-clock). **Cost**: pure Python
  + Fractions, minutes of CPU, no new deps (torch unavailable — numpy only).
- **F-A asset reuse**: exp-015 arrangement/terms machinery; exp-018 reps.py
  + §2 cost models + §4 frozen tables (regression gate à la exp-024 G-1);
  exp-022 struct_key; census.py conventions (grid, tie rules); the
  pre-registration → second hand (GLM-5.3#low compute-first) → run →
  frozen-records protocol from CRITIC-PROTOCOL.md.
- **Falsifier stakes**: P1 failing (DAG ≥ dense bytes) kills the storage
  claim at this scale; P3 failing is NOT a failure — it would localize
  exactly WHERE Bryant's proof breaks (unrealizable-prefix semantics) and
  sharpen the theorem to repair.

## 5. INTERCHANGEABILITY

**From F-A (consumed)**: the compilation engine (exp-015/017/018 exact
cells, walls, pieces, terms); exp-024's in-flight trained-net census = the
decisive external input (if trained nets have small EFFECTIVE arrangements,
F-D's representations become practical rather than micro-scale curiosities);
struct_key as behavioral-equality oracle; exact cost models; λ-protocol.
**Given back**:
- → F-A/exp-018: the reduced DAG is the missing ROUTING layer — it removes
  the 2^W dominant byte term; the exp-018 F-2 storage boundary gets a
  diagram-corrected successor law (P1's boundary formula).
- → F-B (tropical): at d=1 the reduced diagram's merge structure should
  correspond to the unique minimal tropical form (2205.05647 Prop. 17) —
  a testable equivalence theorem candidate; walls (F-A W1..W4 taxonomy) are
  simultaneously tropical corners and diagram test loci.
- → F-C (hinge expansions): diagram leaves carry exactly the live atom
  coefficients per region — the DAG is the index of which expansion atoms
  are live where; size laws for the two representations can be compared
  atom-for-atom on the same universe.
- → F-E (sheaves): the DAG is a finite traversal of the sheaf (nodes =
  restriction data along walls; leaves = stalks); a canonical reduced DAG
  would BE a canonical sheaf presentation — cohomology invariants read
  off the reduced graph.
- → any strand: the canonicity question (§3b) is a standalone piece of
  mathematics (oriented-matroid-adapted BDD theory) importable elsewhere.

## 6. GO/NO-GO

**GO.** Reasons: (1) the compilation engine and universe already exist
(F-A, frozen, exact) — the probe is pure assembly + one new reduction
routine, minutes of CPU; (2) the core question (canonicity of reduced
arrangement diagrams under covector semantics) is precisely posed, not
answered anywhere found in 16 queries, and is decisive either way (theorem
or localized obstruction); (3) the storage claim is mechanically measurable
against exp-018's published dense-table law with a pre-registerable
boundary formula; (4) interchange is dense (routing layer for F-A,
d=1 bridge to F-B, atom-index for F-C, sheaf presentation for F-E).
Caveats kept binding: no "first exact compilation" claim is available
(RENTT/Aytekin/BDD4BNN/Kennesaw own that space); ops-at-micro-scale will
lose to the forward pass (exp-018 already documents this honestly) — F-D's
honest value proposition at this scope is STORAGE (dense-table removal),
CANONICITY, and PATH-INTERPRETABILITY, with scale prospects gated on
exp-024's outcome.
