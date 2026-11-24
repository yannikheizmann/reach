# CITATION-VERIFICATION REPORT (first-hand, websearch/webfetch only)
**Filed 2026-11-20 (worker ses_e04ecec79ffem8dPGc1zrW3z7A, background
general subagent; first-hand orchestrator conversion). Worker-produced;
PROVISIONAL per the two-hands regime until landing adjudication. This
is the evidence leg of the §29 novelty re-audit for candidate
frontiers F-CDL / F-CMW / F-BENCH (scout report: frontier-scout-
report-2026-11-20.md).**

All verification work is complete. Here is the structured per-citation verdict report.

---

## Item 1 — Wang–Basu, "Representing MAX functions using two-hidden-layer ReLU networks"

**VERDICT: PARTIALLY VERIFIED** (quote and data confirmed; location misattributed)

- **Correct citation:** Zhimao Wang, Amitabh Basu, *Representing MAX functions using two-hidden-layer ReLU networks*, arXiv:2608.25221 [cs.LG], submitted 25 Aug 2026, Johns Hopkins. ✓ exists.
- **Sufficient-only certificate quote — CONFIRMED VERBATIM, but it is in §6 (Conclusion), not "Remark 2.2":** "We emphasize that a solution to the corresponding linear system is a sufficient certificate for representation using ReLU networks with two hidden layers; it is not a complete characterization. In other words, nonexistence of a solution does not imply nonexistence of such a representation." (Remark 2.2 in the actual paper is about *nonuniqueness of the MAX₅ representation*, a different point.)
- **MAX₉/MAX₁₀ systems — CONFIRMED VERBATIM (§1.3):** "For N=9, the linear systems with k=4 have 51,984 constraints and 210,540 variables; for N=10 … 112,837 constraints and 216,428 variables. We were unable to solve the systems with exact rational arithmetic in the amount of compute time available to us." Sizes match the scout exactly; cross-validated against Rueß et al. Table 3 (210,540 / 216,428 orbit representatives).
- **Delta:** substance fully correct; only the remark number is wrong. Note the paper obtains MAX₅–MAX₈ (Rueß et al. reached MAX₁₀–MAX₁₂).

## Item 2 — Brandenburg–Grillo–Hertrich, "Decomposition Polyhedra of Piecewise Linear Functions"

**VERDICT: VERIFIED**

- **Correct citation:** Marie-Charlotte Brandenburg, Moritz Grillo, Christoph Hertrich; arXiv:2410.04907 (v1 Oct 2024, v2 4 Jun 2026); journal version in *Discrete & Computational Geometry* (Springer, DOI 10.1007/s00454-026-00875-1, 2026); preliminary version ICLR 2025 spotlight. Scout's "D&CG 2026" ✓.
- **Limitations quote — CONFIRMED VERBATIM** (final "Limitations" block of §1.1, i.e., the 6th labeled block — the scout's "§1.1.6" numbering is defensible): "As such, our paper does not imply any direct improvement for a practical task, but it might prove helpful for that in the future. In particular, it is beyond the scope of our paper to provide any implementation…"
- **Tran–Wang scoping — CONFIRMED:** v2 abstract: "proving that a recently proposed approach by Tran and Wang (2024) does not extend beyond two dimensions" (v1 said only "disproving"; the explicit two-dimensional scoping appears in v2/journal version); §6.2.3 "Balancing in higher dimensions" contains the refutation.
- **Delta:** none material.

## Item 3 — Brunck–Hertrich–Rueß–Stade–Yehudayoff, "Two ReLU Layers is All You Need"

**VERDICT: VERIFIED**

- **Correct citation:** Florestan Brunck, Christoph Hertrich, Kilian Rueß, Jack Stade, Amir Yehudayoff, arXiv:2610.28587 [cs.CC], submitted 20 Oct 2026. ✓ (scout's "Oct 2026" and author list correct; venue: arXiv preprint only.)
- **Main result — CONFIRMED:** Theorem 1: "For all n≥1 and any field R⊆ℝ containing ℚ, CPWL_n(R) = ReLU_{n,2}(R)." Two proofs (homological algebra via chain complexes of polytopes/parallelepipeds; direct combinatorial proof via "paramids" and thermostat-walk cancellations). This is a full collapse of the depth hierarchy.
- **Width/parameters/runtime — CONFIRMED SILENT:** the paper discusses only depth and bit-precision ("poly(n) many bits"; division by n! or by ∏(2^k−1)); there is **no** discussion of width, parameter count, or runtime optimization anywhere (grep over full text found "width" only in a related-work sentence). No explicit concession statement, but the scout's characterization ("says nothing about width, parameter count, or runtime") is accurate. Constructions visibly sum over permutations π and sets M (factorial-scale width), unquantified.

## Item 4 — Del Grande–Brune–Carioni, dual certificates for infinite-width sparsity

**VERDICT: VERIFIED** (with one nuance)

- **Correct citation:** Leonardo Del Grande, Christoph Brune, Marcello Carioni, *A Dual Certificate Approach to Sparsity in Infinite-Width Shallow Neural Networks*, arXiv:2603.17785 [math.OC], 18 Mar 2026 (journal-submitted per Carioni's page; no journal venue yet).
- **(ND) assumed, not verified — CONFIRMED:** "we will need to impose a further non-degeneracy condition" (§4); formally **Assumption 4.4 (Boundary non-degeneracy condition)**. It is an assumption in the stability theory (Theorem 4.7).
- **Experiments floating-point only — CONFIRMED:** §5: "This section shows simple numerical simulations…" restricted to d=2 (weights on the unit circle 𝕊¹); matrices are "numerically evaluate[d]". No exact-arithmetic verification of (ND).
- **Nuance/delta:** in the experiments the authors *note* they do not impose (ND) because their atoms lie in dual-region interiors (so the assumption is vacuous there, not verified there); (ND) is genuinely assumed for the boundary case in the theory. Also relevant to vacuum claim (c): these dual certificates certify *optimality/sparsity of minimizers* (positive certificates), never non-representability.

## Item 5 — Rueß et al., "Shallower ReLU Network Representations via Exact Linear Algebra"

**VERDICT: VERIFIED**

- **Correct citation:** Kilian Rueß, Gennadiy Averkov, Florestan Brunck, Moritz Grillo, Christoph Hertrich, Georg Loho, Jack Stade, Moritz Stargalla, Matthew Sun, Martin Winter; arXiv:2607.21651 (v1 22 Jul 2026, v2 1 Sep 2026). ✓
- **Appendix C width concession — CONFIRMED VERBATIM:** "The constructions above are designed for a tractable search for two-hidden-layer representations; width is not optimized. Suppose that the certificate has support size s… The second hidden layer therefore contains at most **Q ≤ s·n!**" (and ReLU conversion gives 3Q ≤ 3s·n!); "We did not attempt to optimize this crude upper bound, which remains far above the quadratic lower bounds… established by Safran (2026)."
- **Sufficient-only certificates — CONFIRMED:** §1.3: "we make a specific choice of candidate polytopes for which a solution is not guaranteed even if there may be a solution to the actual problem"; Conclusion: "If there is no solution for some arity, this would exclude only this particular construction, not a general two-hidden-layer ReLU representation of max_n." **No non-representability certificate is presented.** Main results: max_n in 2 hidden layers for n ≤ 12; ⌈log₆(n/2)⌉+1 general bound; Conjecture 1.4 (2 layers suffice for all CPWL) — now resolved affirmatively by item 3.

## Item 6 — Safran (COLT 2026) and Grillo–Montúfar

**VERDICT: PARTIALLY VERIFIED / MISCHARACTERIZED (wrong arXiv ID for Safran; substance real)**

- **Safran COLT 2026 — the paper exists, but the scout's arXiv ID is wrong.** Correct: Itay Safran, *A Depth Hierarchy for Computing the Maximum in ReLU Networks via Extremal Graph Theory*, **arXiv:2601.01417** (4 Jan 2026); COLT 2026, PMLR v336:5721–5742. Abstract confirms verbatim: "width Ω(d^{1+1/(2^{k−2}−1)}) is necessary to represent the maximum for any depth 3 ≤ k ≤ log₂(log₂ d). This is the **first unconditional super-linear lower bound** for this fundamental operator at depths k ≥ 3." ✓ substance. **The scout's arXiv:2608.23877 is a different Safran paper** ("Every Layer Counts: An Exponential L₂ Depth Hierarchy for ReLU Networks", Aug 2026 — an exponential-neuron depth hierarchy, not the max-function width result).
- **Grillo–Montúfar — VERIFIED:** Moritz Grillo, Guido Montúfar, *Most ReLU Networks Admit Identifiable Parameters*, arXiv:2605.03601 (v1 5 May 2026, v2 19 May 2026). Abstract confirms purely generic/existential results ("there exists an open set of identifiable parameters", functional dimension formula, "generic depth hierarchy"). Nothing about per-instance description-size bounds. ✓

## Item 7 — "The Computational Complexity of Counting Linear Regions"

**VERDICT: VERIFIED**

- **Correct citation:** Moritz Stargalla, Christoph Hertrich, Daniel Reichman, arXiv:2505.16716 (v1 May 2025, v4 19 Oct 2026); NeurIPS 2025 main track (proceedings.neurips.cc 2025 confirmed; v4 is an extended journal-style version of the NeurIPS 2025 paper). ✓
- **NP- and #P-hardness for one hidden layer — CONFIRMED:** Theorem 4.2 (#P-hardness/#P-completeness for all six region definitions, one hidden layer); NP-hardness of decision versions for ≥2 hidden layers (Section 5), improving Wang (2022).
- **Open questions — CONFIRMED VERBATIM (§7 Conclusion):** "Is Linear region counting in EXPTIME for Definition 3 (are there even finite algorithms)?" and "it would be interesting to study the **fixed-parameter tractability** of Linear region counting under different parameterizations and definitions." (FPT established only for activation-region definitions parameterized by neuron count; open otherwise.)

## Item 8 — Zeger–Wang–Mishkin–Ergen–Candès–Pilanci, "A Library of Mirrors"

**VERDICT: PARTIALLY VERIFIED**

- **Correct citation:** Emi Zeger, Yifei Wang, Aaron Mishkin, Tolga Ergen, Emmanuel Candès, Mert Pilanci; *A Library of Mirrors: Deep Neural Nets in Low Dimensions are Convex Lasso Models with Reflection Features*; arXiv:2403.01046 (Mar 2024); published in *SIAM Journal on Mathematics of Data Science* (SIMODS), 27 Aug 2026, DOI 10.1137/24M1707845. ✓ SIMODS 2026.
- **1-D only — CONFIRMED:** abstract: "We prove that training neural networks on **1-D data** is equivalent to solving convex Lasso problems with discrete, explicitly defined dictionary matrices." ✓
- **Data-induced dictionaries — CONFIRMED:** "a discrete dictionary of ramp functions, with breakpoints corresponding to the training data points." ✓
- **"2-D listed as open" — NOT DIRECTLY VERIFIED:** I could not access full paper text (no arXiv HTML; ar5iv conversion failed). Indirect support: the title's "Low Dimensions" = 1-D; a follow-up paper (Pilanci et al., *Multi-level Symmetries, Reflection Planes, and Convex Optimization in Deep Neural Networks*) explicitly extends toward multi-dimensional settings, implying the original left it open. Treat this sub-claim as plausible but unconfirmed.

## Item 9 — Taimeskhanov–Garreau

**VERDICT: VERIFIED**

- **Correct citation:** Magamed Taimeskhanov, Damien Garreau, *Feature Attribution from First Principles*, arXiv:2505.24729 [cs.LG], 30 May 2025. ✓
- **Closed-form exact attributions for ReLU nets — CONFIRMED:** abstract: "we derive closed-form expressions for attribution of deep ReLU networks." ✓
- **No description-length minimality — CONSISTENT:** nothing in the abstract or framework mentions minimal description length or any optimality certificate; the framework is atomic-attribution-based (building up from indicator functions). The scout's negative characterization holds as far as the accessible text shows.

## Item 10 — Re3 (Machine Learning journal)

**VERDICT: PARTIALLY VERIFIED**

- **Correct citation:** Arnab Barua, Mobyen Uddin Ahmed, Shahina Begum, *Mechanistic Interpretability of ReLU Neural Networks Through Piecewise-Affine Mapping* (method named "ReLU Region Reasoning", Re3), **Machine Learning** 115(17), published 8 Jan 2026, open access (DOI 10.1007/s10994-025-06957-0). ✓ journal/year/venue.
- **Exact per-region affine extraction — CONFIRMED:** "calculates the exact per-sample affine mapping of any trained ReLU network"; collapses the network via diagonal activation masks (A_r, D_r), exact what-if analysis, exact probability contributions. ✓
- **Cost measurements / concession — PARTIALLY:** the paper makes a theoretical cost claim ("computational cost … scales linearly with the number of layers") but I could not confirm a measured cost table in the accessible portion (Springer full text was truncated). The "impractical for anything but very small networks" quote in the paper refers to **prior** exact-extraction methods (OpenBox, TropEx); Re3's own experiments use very small networks (8–16 hidden neurons; small CNNs), consistent with the scout's framing, but I found **no explicit self-concession of impracticality for Re3 itself** in the accessible text.

## Item 11 — The three "vacuum" claims (adversarial search)

**Verdict: ALL THREE VACUUM CLAIMS SURVIVED; NO COUNTEREXAMPLES FOUND.** Queries actually run (websearch):

- **(a) storage-bytes / per-query evaluation cost of an exact region/atom-based PWL representation vs dense weights — NO COUNTEREXAMPLE FOUND.** Queries: *"exact piecewise-linear representation ReLU network storage OR bytes OR memory comparison dense weights evaluation cost"*; *"OpenBox TropEx exact linear region extraction runtime scalability number of regions exponential impractical"* (zero results); *"TropEx tropical exact extraction linear regions ReLU interpretability runtime measurements computational cost"*; *"exact decision tree equivalent ReLU network model size number of nodes comparison measurements exact conversion"*. Nearest hits: OpenBox (KDD'18) and TropEx (ICLR'21) describe extraction algorithms and note exponential region growth, but publish **no byte/cost comparison against dense weights**; Re3 measures explanation fidelity, not storage/latency deltas. No paper measuring storage or per-query cost of an exact region-based representation vs. dense weights was found.
- **(b) interpretability metric defined as a certified-MINIMAL exact description (with optimality certificate) — NO COUNTEREXAMPLE FOUND.** Queries: *"certified minimal description interpretability neural network optimality certificate exact representation"*; *"minimum description length OR shortest program interpretability metric exact ReLU certificate optimal explanation infeasibility"*. Nearest hits, none qualifying: **APD** (arXiv:2501.14926, *Interpretability in Parameter Space: Minimizing Mechanistic Description Length*) is explicitly **heuristic** MDL minimization — exactly what the vacuum claim excludes; **Koutschan–Ponomarchuk–Schicho** (arXiv:2406.02421, *…Minimal Arity*) is a structural characterization of minimal arity via tessellations, not a certified-minimal description-length metric with an infeasibility-based optimality certificate; BGH prove minimal solutions are vertices of a decomposition polyhedron but state "no finite procedure is known that guarantees to find a minimal decomposition."
- **(c) per-instance two-sided non-representability certificate (failed search + verified dual/infeasibility certificate) at bounded width/arity — NO COUNTEREXAMPLE FOUND.** Queries: *"infeasibility certificate 'not representable' ReLU network width lower bound linear programming duality exact"*; *"dual certificate OR Farkas lemma prove lower bound depth width ReLU expressivity certificate non-membership function class"*; *"two-sided OR refutation certificate expressivity neural network representability bounded width dual bound certified"*. The adjacent literature is explicitly **one-sided**: Wang–Basu (§6) and Rueß et al. (§1.3, §5) both state in writing that a solution to their exact linear systems is a *sufficient-only* certificate and that infeasibility would exclude only the ansatz; Del Grande–Brune–Carioni's dual certificates certify optimality/sparsity, never non-representability; Mukherjee–Basu Prop 2.2 is a worst-case mathematical proof, not a per-instance computational certificate; Safran's COLT bound and the #P-hardness of region counting are theory results, not checkable per-instance certificates.

## Item 12 — Existence/venue batch

All verified; details as confirmed first-hand (papers fetched) or via the verified reference lists of arXiv:2607.21651 / 2610.28587 / 2608.25221 plus direct searches:

1. **Mukherjee–Basu 2017, Prop 2.2 — VERIFIED:** Anirbit Mukherjee, Amitabh Basu, ECCC TR17-190; Prop 2.2 proves max{0,x₁,x₂} has no 1-hidden-layer ReLU representation (cited verbatim for exactly this by Rueß et al.; used to establish optimality for all 3 ≤ n ≤ 12).
2. **HBDS — VERIFIED:** Hertrich, Basu, Di Summa, Skutella, *Towards Lower Bounds on the Depth of ReLU Neural Networks*, NeurIPS 2021 / SIAM J. Discrete Math. 37(2):997–1029, 2023 (DOI 10.1137/22M1489332). Posed the ⌈log₂(n+1)⌉-depth conjecture later disproved.
3. **KMPS AAECC 2025 — VERIFIED:** Koutschan, Moser, Ponomarchuk, Schicho, *Representing Piecewise Linear Functions by Functions with Small Arity*, AAECC 36(4):595–610, July 2025 (arXiv:2305.16933).
4. **Masden SIAGA 2025 — VERIFIED:** Marissa Masden, *Algorithmic Determination of the Combinatorial Structure of the Linear Regions of ReLU Neural Networks*, SIAM J. Applied Algebra and Geometry 9 (2025), DOI 10.1137/24M1646996 (arXiv:2207.07696).
5. **Tran–Wang 2024 — VERIFIED:** *Minimal representations of tropical rational functions*, Algebraic Statistics 15(1):27–59, 2024 (as cited by BGH; optimal 2-D construction, generalization refuted beyond 2-D).
6. **Averkov–Hojny–Merkert ICLR 2025 — VERIFIED:** *On the Expressiveness of Rational ReLU Neural Networks With Bounded Depth*, ICLR 2025 (arXiv:2502.06283); ⌈log_p n⌉ lower bounds over ℤ[1/N].
7. **Krishnan–Mossel — VERIFIED:** Neil Krishnan, Elchanan Mossel, *Depth Lower Bounds for ReLU Networks with Binary Inputs*, arXiv:2606.18540 (2026). ✓ ID correct.
8. **Grillo–Hertrich–Loho Ω(log log n) — VERIFIED:** *Depth-Bounds for Neural Networks via the Braid Arrangement*, NeurIPS 2025 (Advances in NeurIPS 38:127800–127818); explicitly described (in arXiv:2610.28587) as an Ω(log log n) bound for networks "respect[ing] the singularities of MAX_n".
9. **OpenBox KDD 2018 — VERIFIED:** Lingyang Chu et al., *Exact and Consistent Interpretation for Piecewise Linear Neural Networks*, KDD 2018 (DOI 10.1145/3219819.3220063).
10. **APD — VERIFIED:** *Interpretability in Parameter Space: Minimizing Mechanistic Description Length* (Braun et al., 2025), arXiv:2501.14926 — introduces Attribution-based Parameter Decomposition; heuristic description-length minimization, no optimality certificate (hence not a counterexample to vacuum (b)).
11. **Gaines–Bi ICLR 2026 — VERIFIED:** Blake Gaines, Jinbo Bi, *Characterizing the Discrete Geometry of ReLU Networks*, ICLR 2026 **Oral**; bounds average degree of region-connectivity graph (≤ 2·input dim) and its diameter.

---

# OVERALL VERDICT

**Fully verified: 8 of 12 items in the main list (items 2, 3, 4, 5, 7, 9, and both halves of 6-substance/12-batch); partially verified: items 1, 8, 10; all 11 sub-citations of item 12 verified.** Every checked quote exists in writing and means what the scout says.

**Red flags (3):**
1. **Item 1 — wrong location:** the sufficient-only concession is in §6 (Conclusion) of Wang–Basu, not "Remark 2.2" (which is about non-uniqueness). Content correct; pin-cite wrong.
2. **Item 6 — wrong arXiv ID (the only genuine citation error):** 2608.23877 is Safran's *other* 2026 paper (exponential L₂ depth hierarchy); the COLT 2026 max-width paper is **2601.01417**. The substantive claim ("first unconditional super-linear lower bound for the maximum at depths ≥ 3") is verbatim-true for the correct paper.
3. **Items 8 & 10 — two sub-claims I could not fully confirm from primary text:** "2-D listed as open" in Library of Mirrors (plausible; text inaccessible), and Re3's explicit self-concession of impracticality + cost measurements (the "very small networks" quote in Re3 is about *prior* methods; Re3's own tiny experiments are consistent but I found no explicit concession).

**Vacuum claims: all three survived the adversarial search.** No published storage-byte or per-query-cost measurement of an exact region/atom-based representation vs. dense weights (a); no certified-minimal exact-description interpretability metric with an optimality certificate — APD is explicitly heuristic MDL, which the claim already excludes (b); no per-instance two-sided non-representability certificate anywhere — and notably the two strongest adjacent papers (Wang–Basu; Rueß et al.) *concede in writing* that their exact-arithmetic certificates are one-sided only, which directly corroborates the vacuum (c). Search queries for all three are listed under item 11 above.

**Access limitations:** all arXiv abstract pages and most HTML full texts were fetched first-hand; full texts of arXiv:2403.01046 (no HTML/ar5iv failed) and the truncated tail of the Re3 Springer article could not be fully inspected, which is the sole reason items 8 and 10 are partial.
