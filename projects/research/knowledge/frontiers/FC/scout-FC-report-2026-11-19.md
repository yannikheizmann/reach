# F-C SCOUT REPORT — EXACT HINGE-POLYNOMIAL EXPANSIONS OF ReLU NETWORKS
Date: 2026-11-19. Repo read-only. Scratch: T/opencode/scoutFC/. Author: frontier scout F-C.

**Search-backend honesty note.** The harness `websearch` returned results for
exactly one query (the tropical query) and "No search results found" for ~7
retried/reformulated queries; Semantic Scholar's API was rate-limited (HTTP
429, recorded). All remaining queries were executed through the **arXiv API
via webfetch** (queries and raw XML responses in scratch). Consequence: arXiv
coverage is good; **non-arXiv literature (control theory, approximation
theory pre-2010, book literature) is only partially verified** — flagged per
item below. Prior art is therefore "verified-good", not "verified-complete".

---

## 1. PRIOR-ART SEARCH RECORD (query → sources → verdict)

| # | Query (backend) | Best sources (title, authors, year, URL) | Verdict |
|---|---|---|---|
| 1 | "tropical geometry deep neural networks ReLU tropical rational function" (websearch) | Zhang, Naitzat, Lim, *Tropical Geometry of Deep Neural Networks*, ICML 2018, https://arxiv.org/abs/1805.07091 | **ALREADY-DOES-X (representation exists)**: ReLU nets ≡ tropical rational maps; regions ↔ Newton-polytope vertices; zonotopes for 1-hidden-layer. No additive hinge-product normal form, no measured eval/storage costs, no coefficient reading rule. |
| 2 | abs:"exact representation" AND "piecewise linear" AND ReLU (arXiv) | Rueß, Averkov, Brunck, Grillo, Hertrich, Loho, Stade, Stargalla, Sun, Winter, *Shallower ReLU Network Representations via Exact Linear Algebra*, 2026, https://arxiv.org/abs/2607.21651 | **ADJACENT (active line)**: exact depth to represent CPWL functions (MAX_n with 2 hidden layers for n≤12; every CPWL on R^d in ≤⌈log_6((d+1)/2)⌉+1 layers). Existence/depth laws only — no per-net expansion, no costs. Companion: Wang & Basu, https://arxiv.org/abs/2608.25221. |
| 3 | abs:"linear regions" AND "exact" AND ReLU (arXiv) | Kumar, Serra, Ramalingam, *Equivalent and Approximate Transformations of Deep Neural Networks*, 2019, https://arxiv.org/abs/1905.11428 | **ADJACENT-STRONG (compression)**: deep→shallow exact transforms; exponential units in the worst case but "substantially smaller by only accounting for the patterns that define linear regions"; dead-unit (stable-unit) removal; loss-less compression via l1/adversarial training. Unit counts, not closed-form atoms; no coefficient interpretability. |
| 4 | abs:"enumerate" AND "linear regions" (arXiv) | Serra, Tjandraatmadja, Ramalingam, *Bounding and Counting Linear Regions of Deep Neural Networks*, ICML 2018, https://arxiv.org/abs/1711.02114 | **ALREADY-DOES-X (region counting)**: exact MILP enumeration; tighter bounds. Establishes region-count combinatorics = the trivial-size yardstick for atom counts. |
| 5 | all:"hinging hyperplanes" (arXiv) | Xu, Tao, Li, Xi, Suykens, Wang, *Efficient hinging hyperplanes neural network…*, 2019, https://arxiv.org/abs/1905.06518 | **ADJACENT (interpretability)**: EHH nets ↔ AHH trees; **interpretability via ANOVA/interaction-matrix decomposition** — a coefficient-style reading rule for hinge models. Not ReLU-net conversion; approximate training, not exact expansion. |
| 6 | all:"generalized hinging hyperplanes" (arXiv) | Lu, *A Note on the Representation Power of GHHs*, 2021, https://arxiv.org/abs/2101.11286 | **ALREADY-DOES-X (nesting-depth law)**: n nestings of |·|-hinges necessary, n+1 sufficient for universal CPWL representation; **one-hidden-layer (plain sum of hinges) is NOT universal on the whole domain** — the structural reason degree-1 atoms alone cannot carry deep nets. |
| 7 | abs:"Newton polytope" AND "neural" (arXiv) | Haase, Hertrich, Loho, *Lower Bounds on the Depth of Integral ReLU NNs via Lattice Polytopes*, ICLR 2023, https://arxiv.org/abs/2302.12553; Smyrnis & Maragos, *Tropical Polynomial Division and Neural Networks*, 2019, https://arxiv.org/abs/1911.12922 | **ADJACENT**: depth lower bounds via polytope volume parity; tropical division for net minimization. Size laws in the tropical/depth axis; no additive atom normal form. |
| 8 | abs:"closed form" AND "ReLU networks" AND "expansion" (arXiv) | — | **NO-HIT** (0 results). Supports the gap claim for a *closed-form additive expansion* of fixed trained nets. |
| 9 | abs:"hinge functions" AND "piecewise linear" AND "neural networks" (arXiv) | — | **NO-HIT** (0 results). |
| 10 | abs:"sum of hinge" (arXiv) | Mondal, Santra, Mukherjee, Chanda, *Morphological Network…*, 2019, https://arxiv.org/abs/1901.00109 | **ADJACENT**: morphological dilation/erosion blocks = sums of hinge functions; universal-approximation flavor. No exact expansion of ReLU nets. |
| 11 | abs:"max-affine" AND "neural network" (arXiv) | Balestriero, Baraniuk et al., *Mad Max / MASO line*, 2018–2019, https://arxiv.org/abs/1805.06576, https://arxiv.org/abs/1905.08443 (power diagrams); Perrett, Wood, Brown, 2023, https://arxiv.org/abs/2307.09602 | **ALREADY-DOES-X (per-region view)**: layers = max-affine spline operators; analytical composition form as **subdivided power diagrams** (region enumeration, exponential); 2023 paper converts nets to spline representations approximately. No region-free closed form. |
| 12 | abs:"point location" AND ReLU (arXiv) | — | **NO-HIT** (0 results). (Routed evaluation of region forms is F-A/exp-018 territory internally.) |
| 13 | abs:"decision diagram" AND "neural network" AND "exact" (arXiv) | Boniol et al., *Compressing ACAS-Xu LUTs with BDDs*, NFM 2026, https://arxiv.org/abs/2604.27008; Benamira et al., *TT-rules*, ECAI 2023, https://arxiv.org/abs/2309.09638 | **ADJACENT (F-D overlap)**: exact canonical compression of decision logic via BDDs; global+exact rule extraction for special net families. Not continuous CPWL atoms. |
| 14 | MARS / hinge-product basis (webfetch: Wikipedia → primary citation) | Friedman, *Multivariate Adaptive Regression Splines*, Ann. Statist. 19(1):1–67, 1991, doi:10.1214/aos/1176347963, https://en.wikipedia.org/wiki/Multivariate_adaptive_regression_spline | **ALREADY-DOES-X (the atom class)**: MARS models are exactly Σ c_i B_i with B_i ∈ {1, hinge, **product of hinges**} — the F-C atom class verbatim — fitted greedily from data, interpretability by term/coef reading, knots on input coordinates. **Approximate, data-driven, axis-aligned knots; NOT an exact conversion of a fixed trained ReLU net.** |
| 15 | Internal (F-A) — repo read | exp-018 README/analysis (exact op/byte models; region form 10 vs 31 ops, 154 vs 320 B on family; canonicalization 414→5 objects), pilot-001 analysis (naive region list 5.4–37× storage loss; region-scan loses to forward pass 8/9 configs) | **ALREADY-DOES-X (internal, routed form)**: measured exact eval/storage tradeoffs for the REGION representation. F-C's additive global form is the unmeasured third object. |

Additional context hits (secondary): Charisopoulos & Maragos, *A Tropical Approach to NNs with PWL Activations*, 2018, https://arxiv.org/abs/1805.08749 (tropical region-bound refinements); Serra & Ramalingam, *Empirical Bounds on Linear Regions*, AAAI 2020, https://arxiv.org/abs/1810.03370 (region counting is prohibitive → motivates region-free forms); Humayun, Balestriero, Baraniuk, 2023, https://arxiv.org/abs/2310.12977 (regions migrate off data during training → effective-arrangement shrinkage, relevant to atom compression); TetraSDF 2025, https://arxiv.org/abs/2511.16273 (analytic exact zero-level-set extraction — engineering use of region tracking).

**Unverified-but-known adjacent literature (flagged; websearch/S2 unavailable for it):**
- Breiman, *Hinging Hyperplanes for Regression, Classification, and Function Approximation*, 1993 (the HH model class behind hits #5/#6 — the arXiv hits cite it; primary not fetched).
- Classical multivariate-spline theory: Dahmen–Micchelli truncated powers / box splines; spline modules on hyperplane arrangements (Billera–Rose, Schenck). **This is the single most important unverified adjacency**: the statement "C⁰ piecewise-linear functions on a fixed line arrangement are spanned by products of hinges of the arrangement's defining forms" may be classical. The probe MUST check this before any novelty claim on the expansion's existence (see §3, §4).

---

## 2. THE SHARPEST EXISTING WORK

1. **Zhang–Naitzat–Lim 2018** (arxiv.org/abs/1805.07091). Proves ReLU nets = tropical rational maps; explicitly credits Arora–Basu–Mianjy–Mukherjee 2018 (Thm 2.1): every CPWL function is computable by a ReLU net of depth ⌈log₂(d+1)⌉+1. DOES: an exact, closed-form, region-free representation exists (max-plus). DOES NOT: no additive hinge-product normal form; no atom-count law per architecture; no exact-arithmetic construction; no evaluation/storage measurements; no interpretability reading rule.
2. **Kumar–Serra–Ramalingam 2019** (arxiv.org/abs/1905.11428). Exact deep→shallow transformation theory; identifies precisely WHEN the exponential unit blowup compresses (only patterns defining linear regions; stable/dead units; trained-net sparsity). DOES: compression conditions in unit-count currency. DOES NOT: no atom basis, no closed form, no exact coefficient semantics, no measured op/byte tradeoffs.
3. **Friedman 1991 (MARS)**. The exact atom class F-C proposes (constant, hinge, products of hinges) with coefficient interpretability, in wide practical use for 35 years. DOES: atoms + readable coefficients + interaction interpretability. DOES NOT: approximation from data with axis-aligned knots — never an exact representation of a given trained ReLU net; no size laws vs depth/width; no exactness.
4. **The 2018–2026 exact-representation-theory line** (Lu 2021 GHH nesting lower bound; Haase–Hertrich–Loho 2023; Rueß et al. 2026; Wang–Basu 2026). DOES: sharp depth/nesting laws for representing CPWL by nested hinges/abs — the *asymptotic size axis* of F-C question (a). DOES NOT: all existence/counting results; no constructive per-net expansion, no evaluation cost, no interpretability.

**Internal (F-A) baseline:** exp-018 already measured the exact ROUTED region form (10 ops vs 31 on the family; 154 B vs 320 B; 414→5 canonical objects) — the strongest known internal competitor. Any F-C claim must be measured against the region form, not only against the circuit.

---

## 3. THE NOVELTY GAP (scope-caveated)

Across 15+ recorded queries, the following operational package appears OPEN (no-hit):
> **Given a fixed, trained ReLU network, (i) construct its EXACT finite expansion as an additive sum of hinge-product atoms over the network's induced pattern-line forms — a single global closed form with no region enumeration and no routing; (ii) state and verify the atom-count law vs. (depth, width, weights), including exact compression conditions (zero/canceling coefficients ↔ dead rows, dupes, family collapse — the same degeneracies F-A's wall/escape taxonomy classifies); (iii) measure exact one-shot evaluation cost and storage vs. both the forward pass AND F-A's routed region form; (iv) read the network through exact ranked atom coefficients (an exact — not heuristic — feature-carriage statement); (v) dedup atoms across nets as a shared library.**

Caveats that bound the claim honestly:
- A closed-form exact representation **exists already** (tropical, #1). F-C's novelty is the **additive, interpretable, size-lawed, measured** form, not closed-formness per se.
- Atom-class novelty is nil (MARS, #14). Novelty is **exact conversion + size laws + costs + reading rules for trained ReLU nets**.
- The existence lemma ("hinge products over an arrangement span its CPWL functions") is probably classical in spline theory (Dahmen–Micchelli/arrangement-spline literature, unverified here). If so, it becomes a STANDING-ON result — which is exactly the programme's directive (use known math, sharpen the gap against it). The net-specific content (which arrangement — the tropical/pattern-line forms; which coefficients; measured tradeoffs) remains open either way.
- The interesting mathematical subtlety found while scouting: a depth-2 unit's zero locus is a **bent polyline**, so affine-argument atoms suffice only if the atom library includes the *subset-sum ("tropical monomial") affine forms* of each unit (2^m per unit in the worst case — the size-law tension of question (a)). Lu 2021 shows plain sums of hinges (degree-1 atoms) are insufficient in general at fixed input dim, so genuine products ARE needed. This gives F-C a concrete, non-trivial atom definition to pin before any run.

---

## 4. THE FIRST ATOMIC PROBE — FC-P1 (pre-registerable, CPU-only, exact)

**Concrete question.** For the [2,2,2,1] class on the box [-2,2]² (exact ℚ): does every net in a pre-registered universe admit an exact finite expansion
f(x) = c₀ + a·x + Σ_α c_α · Π_{k≤K} ReLU(s_k·(w_k·x − b_k)),
with affine arguments drawn from the net's induced pattern-line library (layer-1 lines; each layer-2 unit's subset-sum forms Σ_{j∈S} w_j l_j + b_j, |S|≤2, both signs; the output fold's subset forms), K ≤ 2; and what are the atom count, exact op/byte cost, and coefficient structure?

**Universe (all exact rationals; reuses F-A):** the 408-net ν-family (exp-013; known family collapse f = σ(x₂) — the compression positive control), the exp-016 designed nets D1, D1p, D2, D3, D4, D5 (known degeneracies — dead rows, dupes), + 30 seeded random rational nets (generic negative controls).

**Method.** (1) Build candidate atom library per net (≤ a few hundred candidates). (2) Solve for exact coefficients c_α by interpolation on a rational grid (exact Gaussian elimination in ℚ). (3) Validate: exact equality (zero tolerance) on a dense held-out exact grid (~10⁴ pts) against the forward pass, AND cross-check independently against F-A's per-region affine pieces (ground truth from exp-015/018 machinery). (4) Register counts: support size vs. trivial monomial bound; ops/eval under exp-018's registered dense op model (ops_NET = 24 for [2,2,2,1]); bytes under the registered 16B/rational + header model (bytes_NET = 256); coefficient ranking |c_α|·sup_box|atom_α|.

**Pre-registered predictions (falsifiable).**
- P-FC-1 (existence): exact expansion exists for 100% of the universe with K ≤ 2 over the pattern-line library. Any exact-solve failure refutes the atom definition and is the finding.
- P-FC-2 (size/compression): generic support ≤ ~15 atoms; family nets collapse to 1 hinge (σ(x₂)); D-nets expose their dead rows as structurally-zero coefficient slots; support < trivial bound exactly when F-A's escape/wall census predicts degeneracy.
- P-FC-3 (one-shot evaluation, honest negative expected): atom-form ops ≥ 24 (LOSS vs forward pass) on generic nets; wins only on collapsed/degenerate nets. The registered comparison target is F-A's routed region form (10 ops) — the atom form is expected to LOSE to it; its value leg is interpretability + storage, and the probe must say so.
- P-FC-4 (interpretability): the coefficient ranking constitutes an exact per-atom contribution decomposition f = Σ terms (verifiable per point); atom support recovers the same wall set as F-A's wall inventory (cross-strand consistency check).
- P-FC-5 (dedup preview): the 414-net universe yields few distinct atom expansions (mirroring exp-018's 414→5), now as canonical closed forms without routing tables.

**Cost.** Exact-Fraction linear algebra on ≤ few-hundred-atom systems over ~10⁴-point grids: seconds/net on M1 CPU; whole universe ≪ 1 CPU-hour. Fits the repo's no-torch, numpy/pure-Python environment and the two-hands λ-protocol (GLM-5.3#low second hand with a compute-first prompt per STATE.md's audited repair).

**Gating check before registration:** verify the classical-status of the spanning lemma (search the Dahmen–Micchelli / arrangement-spline literature directly — blocked this session by the websearch outage) and cite it as either STANDING-ON or NOVEL; register the atom definition with the bent-kink subtlety stated.

---

## 5. INTERCHANGEABILITY

**F-C reuses (IN):** exp-013/016 net families + exp-018's registered op/byte models (exact comparability, no re-derivation); exp-015/018 machinery's per-region affine pieces as independent ground truth; the exact grid-check idiom; the λ two-hands protocol; exp-024's trained-net census (when it lands) as the "do trained nets compress?" bridge.

**F-C gives back (OUT):**
- **To F-A:** the additive expansion is a candidate CANONICAL FORM for function-level identity (complement to struct_key: same-function ⟹ same expansion, a function-level fingerprint); zero-coefficient slots ↔ dead rows gives the escape/wall taxonomy a polynomial-side mirror.
- **To F-B (tropical):** a bridge lemma candidate — tropical monomials (max-plus) vs. additive hinge-product terms (usual algebra): the subset-sum forms are shared vocabulary; F-C is F-B's "normal-form in the other semiring."
- **To F-D (diagrams):** atoms as an alternative leaf content — if the atom form is exact and small, point-location routing becomes unnecessary; if it is big, the atom library is the diagram's shared-subexpression pool.
- **To F-E (sheaves):** the expansion is the GLOBAL SECTION written down explicitly — the sheaf's gluing law realized as coefficient cancellation; a natural F-E input.

---

## 6. GO/NO-GO

**GO — run probe FC-P1** (then re-evaluate). Reasons:
1. The operational package (exact conversion + size law + measured costs + exact coefficient interpretability + dedup) is a verified no-hit across 15+ queries, with the sharpest known adjacencies precisely delimited (tropical = closed form without additivity/costs; MARS = atom class without exactness; Kumar et al. = compression without atoms; exp-018 = costs without the global form).
2. The probe is cheap (≪ 1 CPU-h), exact, falsifiable, pre-registerable in the programme's standard idiom, and reuses F-A assets with a built-in cross-validation (region ground truth).
3. Interchange is concrete in four directions (§5).
4. Honest risk profile: the compute leg is expected to LOSE generically (P-FC-3 negative prediction is itself information, mirroring pilot-001/exp-018's pattern); the interpretability/size/dedup legs are where a registered novel finding plausibly lives; the existence lemma may collapse to classical spline theory — in which case the finding shifts to the net-specific size/compression laws, which are untouched.
5. Named risks: (i) atom-count blowup via subset-sum forms (2^m per unit) — bounded at [2,2,2,1] scale, and the blowup law IS frontier question (a); (ii) coefficient non-uniqueness (linear dependence among candidate atoms) — must be handled by an exact pivoting rule in the solve, pre-registered; (iii) websearch outage left classical-literature verification incomplete — the gating check in §4 is mandatory before any novelty registration.
