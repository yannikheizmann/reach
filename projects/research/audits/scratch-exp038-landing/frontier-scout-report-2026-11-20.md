# FRONTIER SCOUT REPORT — Novel Representations of Neural Networks
**Filed 2026-11-20 (worker ses_e04efd050ffe92pIK81gsHm1P1, background
general subagent; first-hand orchestrator conversion). Worker-produced;
PROVISIONAL per the two-hands regime until landing adjudication. Scan
sources verified by the worker via websearch/webfetch; no files
modified, no compute run, no git by the worker.**

**Purpose:** identify unoccupied research territory adjacent to the
programme, feeding the measurable-improvement leg (interpretability /
storage / query cost), which is OPEN programme-wide.

---

## PART I — Territory-by-territory gaps (a), and our fit (b)

### Territory 1 — Brandenburg–Grillo–Hertrich, *Decomposition Polyhedra of Piecewise Linear Functions* (D&CG 2026; arXiv:2410.04907v2)

**(a) Open gap (their own words):** The paper's §1.1.6 "Limitations" states: *"the focus of our paper is fundamental research… our paper does not imply any direct improvement for a practical task, but it might prove helpful for that in the future."* The entire polyhedron D_𝒞(f) framework — decompositions form a polyhedron = intersection of two translated cones; irreducible ⟷ bounded faces; minimal ⟹ vertex — is realized **only in theory**: no implementation, no experiments, no per-instance certificates, no measurements. Additionally, their disproof of Tran–Wang is explicitly "beyond two dimensions" — **R² is left standing as the surviving zone of the Tran–Wang minimal-representation program** (see Territory 5).

**(b) Our fit:** Their "fixed polyhedral complex 𝒞" is precisely our canonical region data structure. Their LP-vertex characterization of minimal decompositions is a *one-sided sufficient* story (a vertex is minimal *within* D_𝒞(f), which is itself a restriction); nobody has built the computational object or measured anything about it. We hold exactly the missing pieces: exact-rational LP over net-geometry-induced complexes, per-instance census methodology, and dual certificates. A per-instance, certificate-backed, *measured* version of their decomposition polyhedron in R² is unoccupied.

### Territory 2 — Rueß et al., *Shallower ReLU Network Representations via Exact Linear Algebra* (arXiv:2607.21651) + Wang–Basu, *Representing MAX functions using two-hidden-layer ReLU networks* (arXiv:2608.25221)

**(a) Open gap (their own words):** Wang–Basu, Remark 2.2: *"a solution to the corresponding linear system is a sufficient certificate for representation using ReLU networks with two hidden layers; it is not a complete characterization. In other words, nonexistence of a solution does not imply nonexistence of such a representation."* This is the cleanest published statement of the **sufficient-only gap** — and it is the same gap our failed-search dual certificates were built to close. Two further conceded gaps: (i) **compute inaccessibility** — Wang–Basu could not solve the MAX₉/MAX₁₀ systems in exact rational arithmetic (51,984×210,540 and 112,837×216,428); (ii) **width is untouched** — Rueß et al. Appendix C concedes their constructions "are designed for a tractable search for two-hidden-layer representations; width is not optimized," with second-layer width up to s·n! (factorial) versus Safran's quadratic lower bound — an exponential-size hole between the only known upper and lower bounds.

**(b) Our fit:** Their methodology is methodologically our twin (exact rational arithmetic, computer-searched certificates, standalone verifiers — their Reproducibility Statement mirrors our verification discipline), but strictly one-sided. Our distinctive two-sided capability (failed adversarial search + landing dual certificate) is exactly the completion they concede not having — *within a stated dictionary*. And their factorial-vs-quadratic width hole is a minimal-width question, which is our home turf.

### Territory 3 — Brunck–Hertrich–Rueß–Stade–Yehudayoff, *Two ReLU Layers is All You Need* (arXiv:2610.28587, Oct 2026)

**(a) Open gap:** The theorem CPWL_n = ReLU_{n,2} collapses the depth hierarchy but — as the paper itself frames and the community immediately noted — *"the claim concerns which functions are exactly representable. It says nothing about the width, parameter count, trainability, or runtime of two-layer networks."* The proof (homological fillings / simplex subdivision) gives no size control. **Per-instance minimal width at depth 2 is the gaping hole left by the field's newest flagship result.** Related: Grillo–Montúfar, *Most ReLU Networks Admit Identifiable Parameters* (arXiv:2605.03601, May 2026) proves generic depth-hierarchy and functional-dimension results, but genericity explicitly does *not* yield per-instance size bounds (Safran, arXiv:2608.23877: generic statements *"yield neither an unconditional depth separation nor a quantitative size lower bound"*).

**(b) Our fit:** Minimal-width theory with exact per-instance certification is literally one of our named capabilities, and R² two-layer nets are the smallest nontrivial instance class of the post-collapse question: *"given f, what is the certified minimal width of a 2-hidden-layer representation?"* Nobody else can currently answer this for a single concrete net; our ladder+dual machinery answers it per-instance by construction.

### Territory 4 — Del Grande–Brune–Carioni, *A Dual Certificate Approach to Sparsity in Infinite-Width Shallow Neural Networks* (arXiv:2603.17785)

**(a) Open gap:** All results are asymptotic/structural: sparsity bounds depend on data-arrangement geometry; uniqueness requires a **non-degeneracy condition (ND) that is assumed, never verified**; experiments (§5) are floating-point numerics. There is no exact arithmetic, no per-instance certificate that a computed solution is optimal/minimal, and no measurement of the cost of actually computing the sparse minimizer.

**(b) Our fit:** They and we both use "dual certificates + arrangement-induced regions," but their regions are **data-induced** and ours are **net-geometry-induced**; their certificates prove existence/structure, ours prove *optimality thresholds per instance in exact arithmetic*. A finite-cohort, exact-rational, two-sided version of their sparsity theory (with ND actually verified rather than assumed) is open territory our census methodology could occupy — the "dual-pair crossing-point" failure result in our current work is exactly the kind of per-instance closure they never attempt.

### Territory 5 — Tran–Wang, *Minimal representations of tropical rational functions* (Algebraic Statistics 2024)

**(a) Open gap:** BGH (Territory 1) disproved their program **beyond two dimensions** — which by contraposition leaves their R² minimal-representation theory as the surviving, and now isolated, case. No one has since built the algorithmic per-instance theory in R²: no canonical-form computation with certificates, no census of when the minimal tropical-rational form is actually achieved, no measured comparison to naive tropicalization.

**(b) Our fit:** We are an R²-exact program with function-identity tests and canonical region data structures — the exact computational apparatus their 2D theory lacks. This is low-risk adjacency but potentially low novelty (see adversarial note in Part III, F5).

### Territory 6 — Zeger–Wang–Mishkin–Ergen–Candès–Pilanci, *A Library of Mirrors* (SIMODS 2026; arXiv:2403.01046)

**(a) Open gap:** The training-equivalence theorem is proven for **1-D data** (2-D stated as aspiration in the intro, not delivered). Their dictionaries are **data-induced** (breakpoints at training points, reflection features); nothing is said about (i) exact function identity between the Lasso solution and the network *off the data*, (ii) minimality or certificates of the dictionary description, (iii) 2-D dictionaries where breakpoints become line arrangements. Their follow-up survey (Zeger–Pilanci, IEEE SPM 006) lists "remaining challenges" — the multi-dimensional dictionary problem among them.

**(b) Our fit:** Net-geometry-induced vs data-induced dictionaries is a genuinely unexplored axis: our wall-line atom vocabularies are the natural 2-D analog of their ramp/reflection features, and our exact-identity machinery can test the off-data equivalence they never address. But their home turf is training theory, not representation certificates — adjacency is real, fit is moderate.

### Territory 7 — Masden, *Algorithmic Determination of the Combinatorial Structure of Linear Regions* (SIAGA 2025)

**(a) Open gap:** Her algorithm computes the full canonical complex combinatorics and decision-boundary topology, but: numerically (not exact-rational), with no function-identity tests, no representation sparsity, no certificates, no cost measurements. Crucially, the neighboring result — *The Computational Complexity of Counting Linear Regions* (arXiv:2505.16716, NeurIPS 2025) — proves **NP- and #P-hardness already for one hidden layer**, and its own open-questions section asks: is counting in EXPTIME for some definitions? which definitions are fixed-parameter tractable? **The boundary between the #P-hard world and the exactly-tractable islands is unmapped.**

**(b) Our fit:** Our census methodology *is* the exact-tractable island for two-layer R² nets, and our certificates make the tractability *verifiable per instance*. Mapping "which of the six region definitions are exactly computable, with certificates, for 2-layer R² nets, at what measured cost" is a well-posed, unoccupied question that our machinery answers almost for free.

## PART II — The three measurable-improvement vectors (2025–2026 scan)

**(i) Certified lower bounds / non-representability certificates.** State of the art: Mukherjee–Basu (MAX₃ ∉ ReLU_{3,1}) remains essentially the only clean unrestricted low-dimensional non-representability result; Averkov–Hojny–Merkert (ICLR 2025) give N-ary-fraction depth lower bounds — **partially contradicted at n = 10–12 by Rueß et al.'s constructions**, demonstrating how fragile restricted-class lower bounds are; Grillo–Hertrich–Loho give Ω(log log n) under braid-fan compatibility; Safran (COLT 2026) proves the first unconditional super-linear *width* lower bounds for MAX at depth ≥ 3 via Turán's theorem, with unoptimized constants; Krishnan–Mossel (arXiv:2606.18540) get w^d = Ω(2^n) for exact computation on Boolean inputs via ℚ-linear independence. **Nobody, anywhere, has a per-instance two-sided non-representability certificate at bounded width/K — i.e., exactly our failed-ladder + dual-certificate methodology. Our current 28-net census is the only object of its kind in the literature.**

**(ii) Storage/query-cost measurements for PWL/region representations vs dense weights.** **This is a vacuum.** Closest neighbors: Re3 (Machine Learning, 2026) measures the cost of exact per-region affine extraction; Serra et al. count regions via MIP without measuring representation cost; Gaines–Bi (ICLR 2026) study connectivity graphs but concede "calculating the complex exactly is intractable for most networks" and approximate; PWLQ-style quantization papers measure storage *bits per weight* but for quantization, not alternative exact representations. **No published work measures bytes or per-query evaluation cost of an exact region/atom-based representation against dense-weight forward evaluation. Nobody owns this because nobody has both an exact representation and a certificate that it equals the net — we do.**

**(iii) Interpretability metrics computed exactly.** OpenBox (KDD 2018) and TropEx extract exact per-region linear classifiers but with no minimality, sparsity, or certificates; Re3 (2026) achieves "exact interpretability with manageable computational cost" but its authors concede exact extraction is "impractical for anything but very small networks"; Taimeskhanov–Garreau (arXiv:2505.24729) derive closed-form *exact* attributions for ReLU nets — but with no description-length minimality and no optimality certificates; APD (arXiv:2501.14926) minimizes "mechanistic description length" **heuristically**. **No one defines interpretability as a certified-minimal exact description — a description whose optimality is itself a checkable certificate. Our dual certificates convert "sparse exact description" from an empirical observation into a certified lower-bound-backed quantity. This is a genuinely new metric.**

## PART III — Ranked candidate NEW frontiers

### 🥇 Frontier 1: Certified Description Length (CDL) — exact interpretability with proof of minimality

- **Sits next to:** OpenBox/TropEx/Re3 (exact extraction, no minimality); Taimeskhanov–Garreau (exact attribution, no description length); APD (heuristic description length).
- **Precise unoccupied gap:** Interpretability for PWL nets is exact but never *certified minimal*. No existing method can attach a checkable artifact proving "no sparser exact description of f exists within vocabulary V than the one shown." Our dual certificates do exactly this per instance; the failed adversarial search supplies the matching lower-bound leg. The metric — *the certified-minimal number of atoms (and rational bits) needed to describe f exactly in its own geometry-induced vocabulary* — does not exist in the literature in any form.
- **Why our capabilities fit:** This is a direct re-dress of the 28-net census result. The census already shows hinge+crossing vocabularies fail to complete at K≤2 with dual certificates certifying sparse landings (~9% weights-to-atoms). Reframed: each dual certificate is an *interpretability certificate*. Nobody else in the scan has two-sided per-instance certificates over net-geometry vocabularies.
- **Falsifiable path-to-goal (draft):** On the 28-net census + one fresh random cohort (~100 nets), compute for each net its certified-minimal sparse description in the wall-line vocabulary; measure (m₁) description size vs OpenBox/Re3-style exhaustive region enumeration and vs raw weights, (m₂) independent third-party verification time of the certificate (must be exact-arithmetic, seconds-scale), (m₃) stability under re-randomized cohort draws. **Utility is proven if certified descriptions are simultaneously smaller than region-enumeration baselines AND verifiable exactly in seconds; utility is falsified if the sparse descriptions are not smaller than the net's own weight count or if verification costs exceed minutes per instance.**
- **Rough CPU cost:** Minutes per net for the dual side; ladder searches the census already pays for. Full cohort study: hours on CPU, exact rational arithmetic throughout.
- **Adversarial dead-end reason:** *The XAI community may refuse the metric.* Atoms (hinge products, crossing-point forms) may be judged no more human-readable than weights — "certified minimal" could be dismissed as representation theory wearing an interpretability costume, with no adoption path into the venues that matter for the measurable leg.

### 🥈 Frontier 2: Certified Minimal Width after the Depth Collapse — the width bill of CPWL_n = ReLU_{n,2}

- **Sits next to:** Brunck–Hertrich–Rueß–Stade–Yehudayoff (arXiv:2610.28587); Rueß et al. Appendix C (factorial upper vs Safran's quadratic lower); Grillo–Montúfar (generic, non-quantitative identifiability).
- **Precise unoccupied gap:** The October 2026 collapse theorem explicitly says nothing about width or parameter count. The only bounds in existence for two-hidden-layer width of MAX_n are quadratic (lower, Safran COLT 2026) vs factorial (upper, Rueß et al.), and *for general CPWL functions even that gap is undefined*. Per-instance certified minimal width at K = 2 is a hole at the center of the field's newest result, and nobody has the machinery to fill even the 2-D case — except us.
- **Why our capabilities fit:** Our minimal-width theory + ladder searches + dual certificates were built for exactly this question on f: R²→R. R² nets are the canonical test class: small enough for exact census, rich enough that Two-ReLU-Layers' construction is nontrivially instantiated. Our two-sided certification is the only known way to produce a *certified* answer ("f needs width ≥ w, and here is a width-w representation, both checkable") rather than an unverified optimization output.
- **Falsifiable path-to-goal (draft):** Extend the census pipeline to compute, for each cohort net, the certified minimal first-layer width w₁ and second-layer width w₂ of K = 2 representations over a stated atom dictionary; then measure storage (exact-rational bit count) and query cost of the certified-minimal-width representation vs (a) the original net's dense weights, (b) Rueß-style unoptimized symmetrized realizations (the factorial-width end). **Utility proven if certified minimal widths are measurably below the unoptimized constructions (≥2× parameter reduction, median) while retaining exactness certificates; falsified if certified minima coincide with trivial upper bounds (i.e., certification adds nothing) or if searches don't terminate at R² scale.**
- **Rough CPU cost:** Ladder searches over width-bounded dictionaries in R²: seconds–minutes per net; full cohort: hours. Scaling any single case to higher dimension or MAX_n-style problems: days and likely intractable (the #P-hardness results loom).
- **Adversarial dead-end reason:** *The certified minimum may be vacuous.* If minimal-width K=2 representations of R² nets systematically require ≥ as many parameters as the original net (plausible — depth buys compression), the honest measured answer is "no improvement," and the frontier collapses into a pure-theory curiosity about a class (R²) too small for anyone to care about the width bill.

### 🥉 Frontier 3: The First Storage/Query-Cost Benchmark for Exact PWL Representations ("region-based vs dense weights, measured")

- **Sits next to:** Masden (SIAGA 2025) and Serra et al. (region computation, no cost measurement); arXiv:2505.16716 (intractability, no tractable-case measurements); Gaines–Bi (ICLR 2026, approximate connectivity).
- **Precise unoccupied gap:** Vector (ii) is a confirmed vacuum — zero published measurements of exact-representation storage/evaluation cost against dense weights. We are the only group with the required ingredients simultaneously: exact alternative representations, certificates of equality to the net, and a random-cohort census to measure on.
- **Why our capabilities fit:** Canonical region data structures + exact arithmetic + census cohorts = a controlled, reproducible measurement study with a falsifiable deliverable: crossover curves showing when (if ever) region/atom representations beat dense evaluation on bytes and per-query cost, per cohort, with exactness certified both ways.
- **Path-to-goal (one line):** Measure exact-rational bit-storage and per-query evaluation cost (point-location in the wall-line arrangement vs dense forward pass) across the census and synthetic cohorts, on identical hardware; utility proven if any measurable axis shows a reproducible region-representation win with certified exactness; falsified if dense weights win on all axes (a real possibility the study must be prepared to report).
- **Rough CPU cost:** Minutes–hours; the cheapest frontier to execute.
- **Adversarial dead-end reason:** *The honest result may be "dense weights win everywhere in R²."* Small-nets-in-2-D is exactly the regime where a 3-term dot product is unbeatable, and the #P-hardness results imply the win, if it exists, lives in dimensions and scales we don't operate in.

### 4th: Two-Sided Closure of the Exact-Linear-Algebra Searches (completing Rueß/Wang–Basu with dual infeasibility certificates)

- **Sits next to:** Wang–Basu's explicit concession ("nonexistence of a solution does not imply nonexistence") and Rueß et al.'s unsolvable MAX₉/MAX₁₀ systems.
- **Gap & fit:** Our dual certificates could, in principle, convert their failed searches into checkable infeasibility proofs over stated dictionaries — and a *separating functional* (LP dual/Farkas) is exactly the kind of object that verifies in seconds where their search takes hours. Measurable: verification-cost vs search-cost ratios.
- **Path-to-goal (one line):** Construct dual infeasibility certificates for the orbit-restricted MAX_n sub-dictionaries where their searches fail, publishable iff verification cost ≪ search cost and the certificate transfers across symmetry-reduced instances.
- **Cost:** Hours–days CPU (dictionaries are large but duals need only a separating functional).
- **Adversarial dead-end reason:** *Restricted-dictionary duals certify the restriction, not the representation class.* A dual certificate for "no solution in the symmetrized orbit span" restates a search failure inside an artificially small dictionary and says nothing about ReLU_{n,2} membership — reviewers will (correctly) call it the same insufficient claim with better packaging. Our 28-net result is stronger precisely because our dictionaries are net-geometry-canonical; theirs are not.

### 5th: Certified Minimal Tropical Representations in R² (closing the surviving Tran–Wang case)

- **Sits next to:** Tran–Wang (2024) + BGH's "beyond two dimensions" disproof.
- **Gap & fit:** The only dimension their program survives is the one we live in; nobody has built the per-instance certified algorithmic version (canonical minimal tropical-rational form, with two-sided certificates, on a census).
- **Path-to-goal (one line):** Implement certified Tran–Wang minimalization on the census; measure description-size reduction vs naive tropicalization; utility proven iff certified-minimal forms are measurably smaller and uniquely attained.
- **Cost:** Hours.
- **Adversarial dead-end reason:** *R² may already be tacitly solved.* Tropical geometers may consider the 2-D case closed-and-boring, and per-instance minimality in 2-D may fall to known combinatorial arguments — leaving us re-deriving folklore with heavier machinery.

### Footnote frontier (low priority): Tractable-Island Cartography vs the #P-Hardness Wall

The NeurIPS 2025 region-counting hardness paper lists explicit open questions (EXPTIME membership per definition, fixed-parameter tractability). Our census demonstrates that two-layer R² nets admit exact counting, identity testing, and certified minimal representation *in practice*. A systematic statement + measurement of "what is exactly computable with certificates in this island, and where does it provably end" would be the first tractable-case answer to their program. **Dead-end risk:** the tractable cases may be trivially characterized by known poly-time algorithms, making this a survey, not a discovery.

## PART IV — Scout's bottom line

The single strongest fact from this scan: **the two capabilities that make us unusual — per-instance two-sided certification and exact census methodology on random cohorts — are each cited as *missing* by name in the adjacent literature.** Wang–Basu concede non-completeness ("nonexistence of a solution does not imply nonexistence"); BGH concede no practical/computational realization; Brunck et al.'s collapse theorem concedes no width/size control; Del Grande et al. concede an unverified non-degeneracy assumption; and the storage/query-cost vector is a total vacuum. The frontier with the best combination of novelty, defensibility, and direct service to the programme's open measurable-improvement leg is **Certified Description Length (Frontier 1)**, with **Certified Minimal Width after the depth collapse (Frontier 2)** as the higher-risk, higher-visibility ride on the field's newest result. Frontier 3 is the cheapest honest experiment and should be run *regardless*, since its measurement infrastructure is shared with Frontiers 1–2 — but it must be pre-registered as falsifiable, because "dense weights win in R²" is a live and publishable-killer outcome.

---

**Orchestrator note (2026-11-20, first-hand):** candidate frontiers are NOT yet registered. Registration requires: (1) a first-hand novelty re-audit with ≥3 nearest works per GOAL §29 (the scout's report is worker-produced second-hand evidence); (2) falsifiable path-to-goal wording per GOAL §26; (3) landing adjudication sequencing (these are candidates for the post-landing portfolio, not blockers for F-38.1). A first-hand verification pass over the scout's key citations is queued behind landing (fold into the λ74-adjacent audit lane or a dedicated scan worker).

---

**[DATED CORRECTION 2026-11-20 (citation-verification worker
ses_e04ecec79ffem8dPGc1zrW3z7A; full report:
citation-verification-report-2026-11-20.md):]**
1. Territory 2, "Remark 2.2" is WRONG — the sufficient-only
   concession quote is verbatim-correct but lives in **§6
   (Conclusion)** of Wang–Basu arXiv:2608.25221; their actual Remark
   2.2 is about non-uniqueness of the MAX₅ representation. The
   MAX₉/MAX₁₀ system sizes are verbatim-confirmed (§1.3).
2. Territory 3, "Safran, arXiv:2608.23877" is the WRONG PAPER for
   the width-lower-bound claim — that is Safran's *Every Layer
   Counts* (exponential L₂ depth hierarchy). The COLT 2026 max-width
   paper is **arXiv:2601.01417**, *A Depth Hierarchy for Computing
   the Maximum in ReLU Networks via Extremal Graph Theory* (PMLR
   v336:5721–5742), whose "first unconditional super-linear lower
   bound" quote is verbatim-true. The "generic statements yield
   neither an unconditional depth separation nor a quantitative size
   lower bound" quote attributed to 2608.23877 needs re-pinning to
   the correct paper before any registered use.
3. Territory 1 (BGH), Territory 6 (Library of Mirrors "2-D listed
   as open") and Re3's self-concession: substance confirmed or
   plausible, two sub-claims unconfirmed from primary text (access
   limits) — see the verification report, items 2, 8, 10.
4. **All three vacuum claims SURVIVED the adversarial search**
   (report item 11, queries listed): (a) no published
   storage/query-cost measurement of exact region/atom
   representations vs dense weights; (b) no certified-minimal
   exact-description interpretability metric (APD is heuristic MDL,
   explicitly excluded); (c) no per-instance two-sided
   non-representability certificate anywhere — corroborated by
   Wang–Basu and Rueß et al. conceding one-sidedness in writing.
   This banks the §29 novelty evidence for candidate frontiers
   F-CDL / F-CMW / F-BENCH (registration decision at landing
   adjudication, first-hand).
