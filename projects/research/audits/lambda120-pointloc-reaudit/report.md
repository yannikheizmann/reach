# λ120 (unit 136) — §29 NOVELTY RE-AUDIT of H024's application package: exact NN evaluation compiled over a certified arrangement, with an exact-op-count census and the both-way-bar'd boundary datum

Status: **VERDICT LANDED (worker grade; PROVISIONAL per §28 until orchestrator
adjudication) — BAR-PARTIAL FIRES** (the compilation concept over PWL
functions is partially covered by the explicit-MPC evaluation literature —
the different-terminology trap FIRED a sixth time, here under "evaluation of
piecewise affine control via binary search tree"; the NN application, the
exact-op-count census vs the forward pass, the boundary datum, and the
both-way-bar'd frame are NOT covered by any engaged source). Skeleton
pre-registered and committed (943a1a1, 2026-11-21) BEFORE any engagement
(write-first mandate honored); bars below frozen at skeleton time and
unchanged since. Worker lane fired by the orchestrator 2026-11-21 late
afternoon. Read-only on the repo except this directory.

## 0. Prompt-fidelity / garble check (λ100/λ101 lesson)

The staged prompt (audits/lambda120-pointloc-reaudit-PROMPT.md) was read in
full. No material garbles. One interpretation note, resolved and frozen here
BEFORE any engagement:

- The prompt's claim-under-audit list says "**c\* = 6 cells**" and
  "**D = 7w+10**" — both verified against the sources BEFORE freezing the
  bars (hypotheses/H024-point-location-evaluation.md l.42 and l.55–57;
  audits/lambda115-point-location/report.md §3 crossover datum, adjudicated
  layer: c\* = c\*_D = 6 cells; D = 7w+10 measured 24/31/38/45 at w=2/3/4/5).
  No discrepancy between prompt and sources. The prompt's "frozen 40-net
  cohort" phrase covers the 28 primary + 12 secondary nets of the λ115 run;
  consistent with the report.

## 1. The claim under audit (read in full first: hypotheses/H024-point-location-evaluation.md + audits/lambda115-point-location/report.md, all layers incl. the orchestrator adjudication)

**The APPLICATION PACKAGE (three components, JOINTLY):**

1. **The compilation:** exact NN evaluation compiled over a CERTIFIED region
   arrangement (the frozen region-rep machinery: live cells with exact
   half-plane constraints + per-cell affine terms on the certified box) into
   a point-location structure (per-slab binary search, impl A;
   Sarnak–Tarjan persistent sweep, impl B) whose per-query evaluation is
   exact-affine on the located cell — for piecewise-rational nets in exact
   (rational) arithmetic.
2. **The measurement:** an EXACT-OP-COUNT census (rational mul+add+cmp; two
   independent counters, site-level + arithmetic-level, agreeing exactly)
   of structure-vs-forward-pass-vs-scan per-query costs over a frozen
   40-net cohort ([2,2,w≤5,1], h ≤ 7), with the boundary datum
   c\* = c\*_D = 6 cells and the width-scaling mechanism (D = 7w+10 exactly;
   the win grows with width, ~2.6× at w=5).
3. **The both-way-bar'd verdict frame:** BAR-WIN / BAR-NEGATIVE /
   BAR-CONSTANTS preregistered before the run (frozen at commit 11dda74).

**The machinery is classical and FULLY CREDITED — never claimed:** Lee–Preparata
(slab point location, 1977), Sarnak–Tarjan (persistent sorted sets, 1986),
Kirkpatrick (hierarchical triangulation, 1983 — the not-chosen alternative),
plus the trapezoid-map textbook treatment (e.g., de Berg et al.).

**The novelty question:** does any engaged source compile NNs (or PWL
functions) over certified arrangements for exact evaluation, and/or measure
exact per-query evaluation op costs against the direct forward pass as a
census — under ANY terminology?

## 2. Known failure mode (pre-registered): the different-terminology trap

Fired FIVE times previously in this programme (most recently on the word
"flat" itself, per the λ119 lane). EXPECTED here per the staged prompt: the
nearest literature may live under "knowledge compilation", "model serving",
"compiled inference", "tabulation", "decision-diagram compilation", "fast
exact inference", "arrangement query" — and, added by this lane's own
different-terminology hunt (the PWL-control world uses point location over
polyhedral partitions as its daily bread): **"explicit model predictive
control online evaluation"**, **"point location in polyhedral partitions"**,
**"piecewise affine control law evaluation"**, **"parametric programming
solution lookup"**. The trap is hunted explicitly under every alias below.

## 3. Engagement plan (≥3 nearest works, FIRST-HAND; all claims quote-checked at their locators; attributions verified — authors AND claims, per the [Pet-19]/λ116 lesson)

1. **Knowledge compilation / compiled inference (Front 1):** Darwiche's
   SDD/OBDD line (compiling models into forms supporting polytime queries;
   the Bayesian-network compilation line); "compiled classification"
   (Domingo et al.); ANY line compiling neural networks or PWL functions
   into decision diagrams for evaluation (searches: "neural network decision
   diagram", "BDD neural network verification" — e.g. NeuroSCC or successors;
   "compiled neural network inference"). DISTINGUISH: verification ENCODINGS
   (BDD/SMT as proof tools) from EVALUATION-compilation (per-query serving).
2. **Model serving / compiler literature (Front 2):** TVM, XLA, TensorRT —
   operation-graph optimization for latency; do ANY measure exact-arithmetic
   op counts or arrangement-based evaluation? (Expected: wall-clock/
   throughput framing, different in kind — VERIFY, don't assume.)
3. **The linear-region literature's evaluation leg (Front 3):** Serra et al.
   2018; Hanin–Rolnick 2019; the survey line — do any MEASURE evaluation cost
   per query via located regions? (Expected: counting only — VERIFY.)
4. **Computational-geometry application lines (Front 4):** CGAL's 2D
   Arrangements point-location documentation; "space partitioning for
   function evaluation"; "planar point location for model evaluation"
   searches.
5. **The PWL-approximation/serving lines (Front 5):** LUT-based NN serving
   (e.g., LUT-NN MobiCom 2023; "neural network quantization lookup") —
   DISTINGUISH approximate lookup from EXACT certified location.
6. **The PWL-control different-terminology front (this lane's addition,
   Front 6 — highest trap risk):** explicit MPC / parametric QP: the
   polyhedral-partition + per-region-affine-law object, its ONLINE
   EVALUATION as point location (binary search trees over partitions etc.),
   and any cost census there (expected: wall-clock/memory framing; baseline
   = online QP, not a forward pass; no exact rational op census — VERIFY).
7. **In-repo nearest neighbors re-verified at their locators:** OpenBox
   (Chu et al., KDD 2018) [A-22], Robinson–Rasheed–San 2019 [A-24/R-2019]
   (already first-hand fetched by the orchestrator 2026-11-21 — cited with
   its deltas), the arXiv:2506.05834 regional/lattice/logical
   representations line (GOAL.md §29).

Also scan: "compiled model evaluation", "point location inference", "exact
inference compiled", "trapezoid map neural", "piecewise linear serving
exact".

## 4. Pre-registered both-way bars (FROZEN at skeleton time, BEFORE any engagement; unchanged after)

- **BAR-NOVEL:** no engaged source makes the application package
  (exact-evaluation compilation over certified NN arrangements, or the
  exact-op-count census vs the forward pass) → H024's measurement-level
  claim survives its §29 gate (recorded; citable at FINDING-eligible scope
  with the machinery credit intact).
- **BAR-ANTICIPATED:** some engaged source makes the package (any
  terminology) → record the locator verbatim; H024 repositions with credit.
- **BAR-PARTIAL:** partial coverage (e.g., compilation without cost census;
  serving optimization without exactness or certification) → record exactly
  what is and is not covered; scope accordingly.

**Working note (non-binding, pre-engagement expectation, to be tested not
assumed):** Front 6 (explicit MPC/PWA-control evaluation) is the likeliest
partial-overlap candidate for the COMPILATION component over PWL control
laws (their object is exactly a certified polyhedral partition + per-region
affine evaluation, located online by point location); the NN application,
the certified-arrangement-over-NN provenance, and the exact-op-count census
vs a forward pass are the expected deltas. Fronts 2/3/5 are expected
different-in-kind. This note does not gate anything.

## 5. Constraints honored

Read-only on the repo EXCEPT this directory; no edits to any record, the
portfolio, or STATE; the NOVELTY-SCAN-LOG line is recorded HERE for the
orchestrator to propagate (this lane cannot write knowledge/frontiers/).
NO heavy compute (reading + websearch + seconds-scale checks only). exp-042
(in flight), the λ117 lane (census running), and the λ117/λ115 directories
untouched. Websearch results cited with URLs; in-repo sources quote-checked
at their locators; ATTRIBUTIONS verified (authors AND claims).

## Dated log

- 2026-11-21 (late afternoon/evening): skeleton written and committed BEFORE
  any engagement work (write-first mandate). Verdict PENDING.
- 2026-11-21 (evening): engagement completed (16 first-hand engagements
  across all six fronts + the negative-scan terms via the arXiv API);
  results layer landed below; verdict BAR-PARTIAL (worker grade,
  PROVISIONAL).

---

# RESULTS LAYER (post-engagement; every quote checked at its URL by this
# lane on 2026-11-21 evening; attributions verified — authors AND claims)

## 0. Tooling honesty (recorded per the λ100/λ101 lesson)

- The websearch tool intermittently returned "No search results found" for
  multiple well-formed queries mid-session (it worked for the session's first
  several queries). Workaround: the arXiv API (export.arxiv.org/api/query),
  the Crossref API, and the Semantic Scholar API were used directly — all
  first-hand. ScienceDirect (403) and Unpaywall (422) blocked fetches; the
  Crossref/S2/arXiv-HTML equivalents were used instead. No load-bearing claim
  rests on a blocked page.
- The staged prompt's Front-1 lead "'compiled classification' (Domingo et
  al.)" could NOT be located under that name in any search (three query
  phrasings tried). Recorded honestly as an UNLOCATABLE prompt lead; the
  front is carried by the Darwiche KC line and the BDD lines below, which are
  the substantive nearest works. "NeuroSCC" likewise did not surface under
  search; the BNN→BDD line is represented first-hand by BDD4BNN (below), and
  the verification-vs-evaluation distinction the prompt asks for is verified
  there.

## 1. THE DIFFERENT-TERMINOLOGY TRAP: FIRED (F-T1) — the explicit-MPC /
## PWA-evaluation literature

The prompt predicted the nearest literature might live under "compiled
inference", "tabulation", "arrangement query", etc. It does — but under a
name this lane added to the hunt BEFORE finding it (§3 Front 6 of the
skeleton, pre-registered as the highest trap risk): **"evaluation of
piecewise affine control"** in the model-predictive-control world. This is
the sixth firing in this programme.

**The line, first-hand:**

- **Tøndel, Johansen & Bemporad 2003, "Evaluation of piecewise affine
  control via binary search tree", Automatica 39(5):945–950, DOI
  10.1016/S0005-1098(02)00308-4** [Crossref record fetched first-hand:
  api.crossref.org/works?query.bibliographic=Evaluation+of+Piecewise+Affine+Control+via+Binary+Search+Tree;
  Semantic Scholar record: paperId 25602c2b29a9c2e688114f842a331fdce081f12f,
  title verified as "Technical Communique: Evaluation of piecewise affine
  control via binary search tree", citationCount 408]. Authors verified at
  TWO independent records (Crossref; S2): **P. Tøndel, T.A. Johansen,
  A. Bemporad** — note: one secondary snippet (a ScienceDirect citation
  preview) listed only "Petter Tøndel · Tor Arne Johansen"; both primary
  metadata records AND Knyazev et al.'s bibliography (below) include
  Bemporad. The [Pet-19]/λ116 attribution lesson applied: author lists
  verified against two primaries, not one snippet.
- **Knyazev, Zhu & Di Cairano 2015, "Explicit model predictive control
  accuracy analysis", IEEE CDC 2015, arXiv:1509.02840** [full HTML body
  fetched first-hand]. The load-bearing quote, verbatim from §I:
  "for linear systems subject to linear constraints and cost function based
  on 1-norm, ∞-norm, or squared 2-norm, the EMPC results in a polyhedral
  piecewise affine (PWA) feedback law. Thus, during the on-line execution,
  the EMPC controller first identifies which polyhedral region contains the
  current state, and then computes the control action by evaluating the
  corresponding affine control law. The identification of the polyhedral
  region is referred to as the point location problem [11], which can be
  solved by sequential search and binary search tree see, e.g., [12],
  [13]." — where their [12] is Tøndel–Johansen–Bemporad 2003 and their [13]
  is **Bayat, Johansen & Jalali 2011, "Using hash tables to manage the
  time-storage complexity in a point location problem: Application to
  explicit model predictive control", Automatica 47(3):571–577**.
- **Schulze, Bertol & Raffo 2022, "Fast computation of binary search tree
  for PWA functions representation using intersection classification",
  Automatica 141:110217, DOI 10.1016/j.automatica.2022.110217** [Crossref
  record fetched first-hand]. Its verified reference list maps the whole
  evaluation-structure line: Baotić et al. 2008 ("Efficient on-line
  computation of constrained optimal control", SIAM J. Control Optim.
  47:2470); Bayat et al. 2012 ("Flexible piecewise function evaluation
  methods based on truncated binary search trees and lattice representation
  in explicit MPC", IEEE TCST 20:632); Fuchs, Jones & Morari 2010
  ("Optimized decision trees for point location in polytopic data sets —
  application to explicit MPC", ACC 2010); Mönnigmann 2011 ("Fast explicit
  MPC with multiway trees", IFAC); Xiu et al. 2018 ("Grid k-d tree approach
  for point location in polyhedral data sets — application to explicit
  MPC", Int. J. Control 93:872); Zhang et al. 2018 ("K-d tree based
  approach for point location problem in explicit model predictive
  control", J. Franklin Inst. 355:5431); Zhang et al. 2016 (two-level
  structure, Asian J. Control); Herceg et al. 2013 (Multi-Parametric
  Toolbox 3.0, ECC 2013).
- **Bemporad, Morari, Dua & Pistikopoulos 2002, "The explicit linear
  quadratic regulator for constrained systems", Automatica 38(1):3–20,
  DOI 10.1016/S0005-1098(01)00174-1** [authors/title/venue verified via the
  ScienceDirect abstract snippet + Knyazev et al.'s bibliography [6] +
  Schulze et al.'s reference list b3]: "We show that the control law is
  piece-wise linear and continuous for both the finite horizon problem
  (model predictive control) and the usual infinite time..."] — the origin
  of the object (PWA feedback law over a polyhedral partition, computed
  off-line by multi-parametric QP).

**What this line HAS (the overlap, stated generously):** compiling a
partition that is certified by construction (exact multi-parametric QP) into
a point-location/search structure (binary search tree, hash table, k-d tree,
lattice representation, multiway tree, graph traversal) whose per-query
evaluation is exactly the located region's affine law — i.e., **component
(1) of H024's package, for PWL control laws**. The framing "the identification
of the polyhedral region is referred to as the point location problem" is
verbatim in a 2015 IEEE CDC paper. This is a mature literature (Automatica/
IEEE TCST/SIAM J. Control, 2003–2022, hundreds of citations).

**What this line LACKS vs H024's package (the deltas, stated exactly):**

1. **No neural networks anywhere in the line.** The compiled object is an
   mp-QP control law, not a net's arrangement; there is no forward pass and
   no region-extraction-from-NN step. (The NN→PWA bridge papers — RRS 2019,
   OpenBox, Preto–Finger, engagements E8 below — extract regions for
   interpretation/control reuse but do NOT compile them into evaluation
   structures or cost censuses.)
2. **No exact-arithmetic op-count census.** Cost metrics in the line are
   storage/memory, tree depth / expected number of comparisons, and
   wall-clock latency on microcontrollers; Knyazev et al. frame cost as
   memory BITS and quantization accuracy. No source counts exact rational
   mul+add+cmp per query, no dual independent counters, and no baseline
   "direct forward pass" exists to compare against (their baseline is
   on-line QP solving, a different alternative entirely).
3. **No boundary datum and no preregistered bars.** No c* crossover
   analysis, no width-scaling mechanism (D = 7w+10-style analytic models
   against measured curves), no both-way-bar'd verdict frame.
4. **Engineering practice is floating-point**, with quantization-error
   analysis as the accuracy mechanism — not certified exact rational
   evaluation with 0-mismatch gates.

## 2. Per-engagement verdicts (all first-hand; authors AND claims verified)

### E1 — Darwiche's SDD/knowledge-compilation line (Front 1)

Source: the SDD package page, http://reasoning.cs.ucla.edu/sdd/ [fetched
first-hand]. Verbatim: "The SDD package is an open-source system for
constructing, manipulating and optimizing Sentential Decision Diagrams
(SDDs)... with additional code that uses the library for compiling CNFs and
DNFs into SDDs." Paper attribution verified on-page: Adnan Darwiche, "SDD: A
New Canonical Representation of Propositional Knowledge Bases", IJCAI 2011,
pp. 819–826 (plus Xue–Choi–Darwiche AAAI 2012; Van den Broeck–Darwiche AAAI
2015; Bova AAAI 2016; Oztok–Darwiche IJCAI 2015). The in-repo record
([A-13] Darwiche–Marquis knowledge compilation map 2002 + SDD 2011,
sources.md l.269) is consistent with this. **Verdict: DIFFERENT IN KIND.**
Knowledge compilation targets BOOLEAN/probabilistic queries (model counting,
marginals, entailment) on propositional theories; the compiled object is a
sentential diagram, not a geometric arrangement; queries are polytime symbolic
operations, not numeric function evaluation; no per-query arithmetic-op
census exists anywhere in this line. No anticipation of any package
component.

### E2 — BDD4BNN, the BNN→BDD line (Front 1; the verification-vs-evaluation distinction)

Source: https://arxiv.org/abs/2103.07224 [abstract fetched first-hand].
Authors verified: **Yedi Zhang, Zhe Zhao, Guangke Chen, Fu Song, Taolue
Chen** (CAV 2021). Claim quote-checked: "Our approach is to encode BNNs into
Binary Decision Diagrams (BDDs)... we develop a quantitative verification
framework for BNNs where precise and comprehensive analysis of BNNs can be
performed... quantitative robustness analysis and interpretability."
**Verdict: VERIFICATION ENCODING, not evaluation-compilation** — exactly the
distinction the prompt required: the BDD is a proof/analysis tool over the
input space (robustness counting), not a per-query serving structure; no
arrangement, no exact arithmetic, no op-count census vs a forward pass.
("NeuroSCC" itself did not surface in searches; this line, plus the network-
verification NDD (USENIX NSDI'25) surfaced alongside it, represents the
BDD-adjacent space. The λ115 report's "BDD-serving variants" anticipation
risk is thereby discharged for the engaged space: no BDD line serves
real-valued NN evaluation.)

### E3 — TVM / XLA / TensorRT, the serving-compiler line (Front 2)

- **TVM:** https://arxiv.org/abs/1802.04799 [abstract fetched first-hand].
  Authors verified: Tianqi Chen, Thierry Moreau, Ziheng Jiang, Lianmin Zheng,
  Eddie Yan, Meghan Cowan, Haichen Shen, Leyuan Wang, Yuwei Hu, Luis Ceze,
  Carlos Guestrin, Arvind Krishnamurthy (NeurIPS 2018). Claim quote-checked:
  "we propose TVM, a compiler that exposes graph-level and operator-level
  optimizations to provide performance portability... high-level operator
  fusion... memory latency hiding... learning-based cost modeling."
- **XLA:** https://www.tensorflow.org/xla [fetched first-hand]: "XLA
  (Accelerated Linear Algebra) is an open-source compiler for machine
  learning... optimizes the models for high-performance execution across
  different hardware platforms"; benefit framing verbatim: "Maximize and
  scale performance".
- **TensorRT:** https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html
  [fetched first-hand]: "an SDK for optimizing deep learning inference on
  NVIDIA GPUs. It takes trained models... and compiles them into engines...
  Measure latency and throughput on your own model and hardware"; mixed
  precision FP32/FP16/BF16/FP8/INT8/FP4/INT4.

**Verdict (all three): DIFFERENT IN KIND, as expected — verified, not
assumed.** Cost framing is wall-clock latency/throughput/FLOPs under
floating/mixed precision at operator-graph level. NO source measures
exact-arithmetic op counts, and NO source uses arrangement/point-location
evaluation; TensorRT's "accuracy considerations" are precision-tolerance
engineering, the opposite of certified exactness. No anticipation of any
package component.

### E4 — The linear-region literature's evaluation leg (Front 3)

- **Serra, Tjandraatmadja & Ramalingam, "Bounding and Counting Linear Regions
  of Deep Neural Networks", ICML 2018, arXiv:1711.02114** [abstract fetched
  first-hand; authors verified]. Claim quote-checked: "we study the number of
  linear regions, i.e. pieces, that a PWL function represented by a DNN can
  attain, both theoretically and empirically... a first method to perform
  exact enumeration or counting of the number of regions by modeling the
  DNN with a mixed-integer linear formulation."
- **Hanin & Rolnick, "Deep ReLU Networks Have Surprisingly Few Activation
  Patterns", NeurIPS 2019, arXiv:1906.00904** [abstract fetched first-hand;
  authors verified]. Claim quote-checked: "the average number of activation
  patterns for ReLU networks at initialization is bounded by the total
  number of neurons raised to the input dimension."

**Verdict: COUNTING ONLY — verified.** Neither measures per-query
evaluation cost via located regions; no compiled structure, no op census, no
forward-pass comparison. (Consistent with the in-repo [Serra-18]/[HR-19]
records and λ119's engagement of the same sources.) The λ115 mechanism
finding ("realized arrangements are coarse relative to capacity") is
CONVERGENT with Hanin–Rolnick's few-patterns thesis — a relation worth
recording as context, not as anticipation.

### E5 — CGAL 2D Arrangements point location (Front 4)

Source: https://doc.cgal.org/latest/Arrangement_on_surface_2/index.html
[documentation fetched first-hand]. Quote-checked: "Arr_trapezoid_ric_point_location...
implements an improved variant of Mulmuley's point-location algorithm...
The arrangement faces are decomposed into simpler cells each of constant
complexity, known as pseudo trapezoids, and a search structure (a directed
acyclic graph) is constructed on top of these cells, facilitating the search
of the pseudo trapezoid (hence the arrangement cell) containing a query point
in expected logarithmic time" — plus walk, landmark, triangulation, and
naive strategies. **Verdict: MACHINERY-CLASSICAL context CONFIRMED.** The
arrangement-query framing is a mature engineering domain (textbook credit:
de Berg et al., cited by CGAL as [bkos-cgaa-00]); its applications are
arrangements of curves, with NO NN evaluation and no op-count census. This
engagement CONFIRMS the machinery credit in H024/λ115 (Lee–Preparata /
Sarnak–Tarjan / Kirkpatrick never claimed) and adds the Mulmuley-RIC and
CGAL engineering line as creditable context. (The deeper machinery context —
the linear decision tree line, [D-23] in sources.md: Meiser 1993,
Kane–Lovett–Moran, Ezra–Sharir — was already recorded in-repo and is
consistent; not re-engaged here.)

### E6 — LUT-based serving (Front 5)

- **LUT-NN:** https://arxiv.org/abs/2302.03213 [abstract fetched first-hand].
  Authors verified: **Xiaohu Tang, Yang Wang, Ting Cao, Li Lyna Zhang, Qi
  Chen, Deng Cai, Yunxin Liu, Mao Yang** (Microsoft; MobiCom 2023). Claim
  quote-checked: "the results of the closest centroids with the inputs can
  be read directly from the table, as the **approximated** outputs without
  computations... three levels of **approximation**... LUT-NN reduces the
  cost at all dimensions, including FLOPs (≤ 16x), model size (≤ 7x),
  latency (≤ 6.8x)".
- **ReducedLUT** (the LUT-NN hardware successor line): Cassidy, Andronic,
  Coward & Constantinides, arXiv:2412.18579, FPGA 2025 [arXiv API abstract
  fetched first-hand]: "don't cares... enable greater compression with
  minimal model accuracy degradation... test accuracy drop of no more than
  0.01 accuracy points."

**Verdict: APPROXIMATE LOOKUP, distinct in kind from EXACT certified
location — verified.** The λ115 report's own framing ("LUT-NN: approximate
table-lookup inference vs our exact arrangement-compiled evaluation") is
confirmed first-hand. No anticipation.

### E7 — The explicit-MPC / PWA-evaluation line (Front 6 — the trap; see §1)

**Verdict: PARTIAL COVERAGE of component (1) for PWL CONTROL LAWS;
NO coverage of the NN application, the exact-op-count census, the boundary
datum, or the both-way-bar'd frame.** Locators in §1.

### E8 — The NN-side extraction lines (the bridge papers — extraction without compilation)

- **OpenBox:** Chu, Hu, Hu, Wang & Pei, "Exact and Consistent Interpretation
  for Piecewise Linear Neural Networks: A Closed Form Solution", KDD 2018,
  arXiv:1802.06259 [abstract fetched first-hand; authors verified — matches
  the in-repo [S-10]/[A-22] record]. Claim quote-checked: "we propose an
  elegant closed form solution named OpenBox to compute exact and consistent
  interpretations for the family of Piecewise Linear Neural Networks (PLNN).
  The major idea is to first transform a PLNN into a mathematically
  equivalent set of linear classifiers, then interpret each linear
  classifier by the features that dominate its prediction." **Verdict:**
  interpretation motive; extracts regions, does NOT compile them into a
  query structure and measures NO evaluation cost. Consistent with the
  λ115 report §9 and sources.md l.212–231 (the correction anchor).
- **RRS 2019:** Robinson, Rasheed & San, "Dissecting Deep Neural Networks",
  arXiv:1910.03879 — first-hand fetched by the orchestrator 2026-11-21
  (sources.md l.279, the dated [A-24/R-2019] adjudication); re-checked at
  its in-repo locator this session. **Verdict (standing):** extraction for
  control-theory reuse; naive per-region H-representation; NO evaluation
  compilation, NO cost census. Motivation "control" makes it the CLOSEST
  bridge between the NN world and the MPC evaluation world — and it stops
  exactly at the boundary between them: it neither builds the MPC-style
  point-location structure over its regions nor measures query costs.
- **Preto & Finger, "Regional, Lattice and Logical Representations of Neural
  Networks", LSFA 2024 / EPTCS 421 (2025), arXiv:2506.05834** [abstract
  fetched first-hand; authors verified — matches in-repo [S-11]/[A-23]].
  Claim quote-checked: "A possible path to the **interpretability** of
  neural networks is to (approximately) represent them in the regional
  format of piecewise linear functions... We also empirically investigate
  the complexity of regional representations outputted by our method."
  **Verdict:** representation-SIZE complexity study for interpretability
  (and approximate), not per-query evaluation cost; no compiled query
  structure; no census.

### E9 — Aytekin 2022 (the nearest NN-side evaluation-cost statement)

**"Neural Networks are Decision Trees", Çağlar Aytekin, arXiv:2210.05189**
[abstract fetched first-hand; author verified]. Claim quote-checked: "any
neural network with any activation function can be represented as a decision
tree. The representation is equivalence and not an approximation, thus
keeping the accuracy of the neural network exactly as is... tree
representation can also achieve some computational advantages for small
networks." Cross-checked against the in-repo verified-verbatim record
([S-09], sources.md l.195–208): (§2.1, Algorithm 2, §3) strictly a TREE
(unfolding; no merging/sharing of equal suffixes); (Table 1) toy-scale
inference-op savings on ≤ 6-hidden-filter nets WITH STORAGE INCREASE; the
abstract restricts claims to "small networks". **Verdict: NEAREST NN-SIDE
MISS.** An exact-equivalence tree representation with claimed computational
advantages at toy scale exists (2022) — but: no arrangement/certified
partition (a per-path unfolding, exponentially duplicating, not a slab
structure over a certified cell subdivision), no exact rational op-count
census (single informal op count), no scan/structure/forward three-way
comparison, no boundary datum, storage LOSS recorded, claims explicitly
small-network-scoped. This is the engagement that any H024 novelty
statement MUST cite alongside the MPC line.

### E10 — Negative-scan terms (the prompt's registered phrases; arXiv API, first-hand)

- `abs:"point location" AND abs:"neural network"` → **24 hits, NONE
  relevant** (all are unrelated senses: point clouds, keypoint/landmark
  detection, mesh relocation, GeoAI location encoding...). The NN-meets-
  point-location application does NOT exist under this phrasing in the
  arXiv abstract corpus.
- `abs:"trapezoid" AND abs:"neural"` → 18 hits, none relevant (numerical
  integration, device shapes, planners).
- `abs:"lookup table" AND abs:"piecewise linear"` → 3 hits (ReducedLUT —
  E6; GenBaB, a verification branch-and-bound tool — verification encoding;
  an FPGA accelerator using PWL approximation for transcendental functions —
  approximate). None is exact certified NN evaluation.

## 3. The both-way-bar adjudication (worker grade; PROVISIONAL per §28)

Applying the bars frozen at skeleton time (§4), unchanged since:

- **BAR-NOVEL: does NOT fire.** Component (1)'s core concept — compile a
  certified partition into a point-location structure whose per-query
  evaluation is the located cell's affine law — IS in the literature for
  PWL functions: Tøndel–Johansen–Bemporad 2003 and its successors compile
  mp-QP partitions into binary search trees / hash tables / k-d trees /
  lattices exactly for fast exact evaluation. The prompt's own bar
  language ("compiles NNs (or PWL functions) over certified arrangements
  for exact evaluation") is met by the PWL-functions clause.
- **BAR-ANTICIPATED: does NOT fire in full.** No engaged source makes the
  package: the NN application (a net's arrangement, certified by exact
  region machinery on a certified box), the exact-op-count census vs the
  direct forward pass with dual counters, the c* = 6-cells boundary datum
  + D = 7w+10 width-scaling mechanism, and the preregistered both-way
  verdict frame appear NOWHERE — not in the MPC line (no NN, no forward
  pass, no exact op census), not in the NN lines (extraction/trees without
  certified-arrangement compilation or censuses), not in serving/KC/BDD/
  LUT/CGAL lines (different in kind, verified above).
- **BAR-PARTIAL: FIRES.** Exact coverage split (what is / is not covered):

| package component | explicit-MPC line (E7) | NN-side lines (E8, E9) | serving/KC/LUT/CGAL (E1–E6) |
|---|---|---|---|
| (1) compilation: certified partition → point-location structure → exact per-query affine evaluation | **COVERED for mp-QP control laws** (BST/hash/kd-tree/lattice; 2003–2022) | NOT covered: extraction only (E8); Aytekin's tree is an uncertified per-path unfolding (E9) | not covered (different in kind) |
| (1′) the NN/arrangement instance: regions certified from a net by exact machinery | not covered (no NNs) | NOT covered (no one compiles) | not covered |
| (2) exact-op-count census (rational mul+add+cmp, dual counters; S vs L vs D over a frozen cohort) | NOT covered (storage/depth/wall-clock vs on-line QP) | NOT covered (Aytekin: informal single count, toy scale, storage loss) | NOT covered (FLOPs/latency approximations) |
| (2′) boundary datum c* + width-scaling (D = 7w+10) | NOT covered | NOT covered | NOT covered |
| (3) both-way-bar'd preregistered verdict frame | NOT covered | NOT covered | NOT covered |

**Consequence for H024 (repositioning, per §29 rule 15/18 — retitle/scope,
never delete):** the application-package claim survives its §29 gate at
FINDING-eligible scope ONLY as the NARROWED claim, with TWO credit lines:

1. **The machinery credit (already in the record, confirmed):** Lee–Preparata
   1977 / Sarnak–Tarjan 1986 / Kirkpatrick 1983 (+ Mulmuley-RIC / CGAL /
   de Berg et al. textbook engineering context, E5).
2. **NEW required credit — the PWL-evaluation application precedent:** the
   explicit-MPC evaluation line OWNS "compile a certified polyhedral
   partition into a point-location/search structure for exact per-query
   affine evaluation" for control laws — anchor citation Tøndel, Johansen
   & Bemporad, Automatica 2003; supporting line: Baotić 2008; Bayat 2011/
   2012; Fuchs–Jones–Morari 2010; Mönnigmann 2011; Zhang 2016/2018; Xiu
   2018; Schulze–Bertol–Raffo 2022; context: Bemporad–Morari–Dua–
   Pistikopoulos 2002; Knyazev–Zhu–Di Cairano 2015.

The narrowed novelty statement (recommended language for H024's next dated
layer, orchestrator to adjudicate): *"The application of certified-arrangement
point-location compilation to NEURAL NETWORK evaluation — compiling a net's
exact region representation (frozen certified-box machinery) into slab/
persistent point-location structures for exact per-query evaluation —
together with the first EXACT-OP-COUNT census (rational mul+add+cmp, dual
independent counters) of structure-vs-scan-vs-forward-pass costs over a
frozen net cohort, the c* boundary datum and the D = 7w+10 width-scaling
mechanism, under preregistered both-way bars. The partition-to-search-
structure compilation itself is classical in computational geometry and is
an established application in explicit MPC for control laws (Tøndel–
Johansen–Bemporad 2003 et seq.); the NN instance, the exact-arithmetic
census against the forward pass, and the boundary datum are the delta."*

Scope notes binding the delta honestly: (a) the census is tiny-scale, 2D,
h ≤ 7, exact-arithmetic (never wall-clock; §27 no-trained-scale-claim
intact); (b) the Aytekin 2022 tree line must be cited as the nearest
NN-side exact-representation-with-toy-op-savings precedent; (c) the
Hanin–Rolnick/Serra convergence (coarse arrangements) is mechanism context,
not ours; (d) scan-grade negatives (E10) are recorded as of 2026-11-21 and
are never load-bearing without re-scan at any future elevation.

## 4. Locator list (the verdict deliverable)

- Tøndel, Johansen & Bemporad 2003 — Automatica 39(5):945–950, DOI
  10.1016/S0005-1098(02)00308-4 (Crossref + S2 paperId 25602c2b…; quoted via
  Knyazev et al. 2015 §I + bibliography [12]).
- Knyazev, Zhu & Di Cairano 2015 — arXiv:1509.02840 (CDC 2015), §I quote
  verbatim (point location / sequential search / binary search tree), refs
  [12][13].
- Schulze, Bertol & Raffo 2022 — Automatica 141:110217, DOI
  10.1016/j.automatica.2022.110217 (Crossref reference list = the line map).
- Bemporad, Morari, Dua & Pistikopoulos 2002 — Automatica 38(1):3–20, DOI
  10.1016/S0005-1098(01)00174-1.
- Darwiche 2011 SDD — http://reasoning.cs.ucla.edu/sdd/ (IJCAI 2011, pp.
  819–826).
- Zhang, Zhao, Chen, Song & Chen 2021 (BDD4BNN) — arXiv:2103.07224.
- Chen et al. 2018 (TVM) — arXiv:1802.04799 (NeurIPS 2018).
- XLA — https://www.tensorflow.org/xla; TensorRT —
  https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html.
- Serra, Tjandraatmadja & Ramalingam 2018 — arXiv:1711.02114 (ICML 2018).
- Hanin & Rolnick 2019 — arXiv:1906.00904 (NeurIPS 2019).
- CGAL 2D Arrangements —
  https://doc.cgal.org/latest/Arrangement_on_surface_2/index.html.
- Tang, Wang, Cao, Zhang, Chen, Cai, Liu & Yang 2023 (LUT-NN) —
  arXiv:2302.03213 (MobiCom 2023); Cassidy, Andronic, Coward &
  Constantinides 2024 (ReducedLUT) — arXiv:2412.18579 (FPGA 2025).
- Chu, Hu, Hu, Wang & Pei 2018 (OpenBox) — arXiv:1802.06259 (KDD 2018);
  in-repo [S-10] at sources.md l.212–231.
- Robinson, Rasheed & San 2019 — arXiv:1910.03879; in-repo [A-24/R-2019]
  at sources.md l.279.
- Preto & Finger 2025 — arXiv:2506.05834 (EPTCS 421, LSFA 2024); in-repo
  [S-11] at sources.md l.233–242.
- Aytekin 2022 — arXiv:2210.05189; in-repo [S-09] at sources.md l.195–208.
- Negative-scan records (arXiv API, 2026-11-21): "point location"+"neural
  network" (24 hits, none relevant); "trapezoid"+"neural" (18, none);
  "lookup table"+"piecewise linear" (3, none exact-NN-evaluation).

## 5. Scan-log line for the orchestrator to propagate (this lane cannot
## write knowledge/frontiers/; per §5 constraints)

NOVELTY-SCAN-LOG candidate line — λ120 (unit 136; H024 §29 application-
package re-audit; FIRST-HAND): [query: "compile NN/PWL over certified
arrangement for exact evaluation + exact op census vs forward pass", all
terminology variants incl. "evaluation of piecewise affine control"]
→ [sources: Tøndel–Johansen–Bemporad Automatica 2003 (10.1016/S0005-1098(02)
00308-4); Knyazev–Zhu–Di Cairano arXiv:1509.02840; Schulze–Bertol–Raffo
Automatica 2022 (10.1016/j.automatica.2022.110217); Bemporad–Morari–Dua–
Pistikopoulos Automatica 2002; Aytekin arXiv:2210.05189; Chu et al.
arXiv:1802.06259; Robinson–Rasheed–San arXiv:1910.03879; Preto–Finger
arXiv:2506.05834; Zhang et al. arXiv:2103.07224 (BDD4BNN); Chen et al.
arXiv:1802.04799 (TVM); Serra et al. arXiv:1711.02114; Hanin–Rolnick
arXiv:1906.00904; Tang et al. arXiv:2302.03213 (LUT-NN); CGAL
Arrangement_on_surface_2 docs] → [verdict: BAR-PARTIAL — PWL-partition→
point-location compilation for exact evaluation OWNED by the explicit-MPC
line (different-terminology trap fired a 6th time); NN instance + exact
rational op-count census vs forward pass (dual counters) + c* boundary
datum + both-way bars = the delta; H024 repositions with the MPC credit
added; machinery credit unchanged].

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (evening): ACCEPT — BAR-PARTIAL; H024 repositions with the mandatory MPC credit line; the narrowed claim adopted verbatim as the record's §29 layer

First-hand re-verification performed before acceptance:

1. **The decisive locator (Tøndel–Johansen–Bemporad 2003) verified
   FIRST-HAND by the orchestrator** at the author's own hosted PDF
   (Bemporad, IMT Lucca) + the OpenAlex record: Automatica 39(5):945–950,
   DOI 10.1016/S0005-1098(02)00308-4 — "an algorithm for generating a
   binary search tree that allows efficient computation of piecewise
   affine (PWA) functions defined on a polyhedral partition ...
   logarithmic in the number of regions in the PWA partition." This is
   EXACTLY component (1) of H024's package (compile a certified
   polyhedral partition into a point-location structure for exact
   per-query affine evaluation), owned for PWA control laws since 2003
   (409 citations). The BAR-PARTIAL verdict is correct and the trap
   catch is genuine — the lane pre-registered Front 6 as the highest
   risk in its skeleton BEFORE the engagement, and it fired.
2. **The delta verified as real:** no engaged source instantiates the
   compilation for NEURAL NETWORKS over certified region
   representations, and none censuses exact rational op counts
   (mul+add+cmp, dual counters) of structure-vs-scan-vs-forward-pass
   over a frozen cohort, and none reports the c\* boundary datum or the
   D = 7w+10 width-scaling mechanism. The MPC line's baselines are
   storage/tree-depth/wall-clock vs on-line QP (no forward pass exists
   there — different in kind, verified); the NN-side lines extract
   regions or unfold trees without certified-arrangement compilation
   or exact censuses; the serving compilers are wall-clock graph
   optimizers; LUT-NN is approximate lookup; BDD4BNN is a verification
   encoding.
3. **The narrowed claim language adopted** (the record's dated §29
   layer follows, essentially verbatim from the lane's recommended
   statement — the orchestrator approves it as written).
4. **Tooling honesty and the unlocatable prompt leads** ("compiled
   classification (Domingo et al.)", "NeuroSCC") — correctly
   recorded-and-proceeded; the fronts were carried by verified
   alternates. The NOVELTY-SCAN-LOG candidate line propagated to
   knowledge/frontiers/NOVELTY-SCAN-LOG.md by the orchestrator (the
   lane is read-only outside its directory).

**VERDICT: ACCEPT. H024's §29 gate lands BAR-PARTIAL — the sixth
trap-fire of the programme (explicit MPC, "evaluation of piecewise
affine control"), caught by the front the lane itself registered as
the highest risk. The claim survives at FINDING-eligible scope ONLY
as the narrowed statement with BOTH credit lines (the classical
machinery credit unchanged; the NEW explicit-MPC evaluation- precedent
credit, anchor Tøndel–Johansen–Bemporad 2003) and Aytekin 2022 cited
as the nearest NN-side precedent. The wave-4 measurement pattern
holds: the machinery and the application-precedent are other people's;
the measurement, the boundary datum, and the bar'd census frame are
ours.**

---

## DATED NOTE (per the λ122 adversarial review, adjudicated 2026-11-21 night): the TJB-2003 abstract quote's extraction provenance

The abstract sentence quoted in the adjudication layer above
("an algorithm for generating a binary search tree that allows
efficient computation of piecewise affine (PWA) functions
defined on a polyhedral partition ... logarithmic in the number
of regions in the PWA partition") was verified by the
orchestrator against a TEXT EXTRACTION of the author-hosted PDF
(the cse.lab.imtlucca.it copy), which carries ligature artifacts
("a ne", "e cient"). The λ122 reviewer reports the preprint
wording deviating at three word positions ("evaluation ...
partitioning ... PWA function"); the published Automatica
abstract is paywalled and has not been verified verbatim by
either party. **The load-bearing facts are not in dispute and
verify bibliographically at three independent primaries** (the
title itself — "Evaluation of piecewise affine control via
binary search tree"; the venue, authors, and DOI; the
logarithmic-in-regions content): the component-(1) ownership
statement rests on those, not on the abstract's exact wording.
The quoted sentence should be read as an extraction-sourced
paraphrase with possible artifacts.
