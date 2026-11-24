# Scan h043 — Identifiability / degenerate-locus symmetries of shallow ReLU nets
Date: 2026-11-22 (dir label 2026-11-24). Method: websearch/webfetch only; abstracts fetched first-hand.

## 1. QUERY LOG

1. `identifiability of shallow ReLU networks up to permutation and positive scaling symmetries`
   - arXiv:2604.14037 — "A Complete Symmetry Classification of Shallow ReLU Networks": complete classification, shallow case (direct occupant).
   - arXiv:2107.09370 / Constr. Approx. 57:853–899 (2023) — Stock & Gribonval: shallow identifiability, necessary & sufficient conditions from a bounded set.
   - arXiv:2306.06179 — Grigsby, Lindsey, Rolnick: hidden symmetries exist; some parameters have none.
2. `"modification symmetries" neural networks parameter space inscribed`
   - arXiv:2506.13018 — Lim et al. survey (TMLR 12/2025): taxonomy; explicitly states known symmetries are incomplete for ReLU.
   - arXiv:2405.20231 — Lim et al., NeurIPS 2024: architectures with reduced parameter symmetries.
   - arXiv:2609.39078 — parameter symmetries and representational geometry.
3. `"Identifying and Mitigating Symmetries in ReLU Networks" Rolle` (anchor check)
   - No paper of that title found (nearest names: Rolnick → Grigsby-Lindsey-Rolnick ICML 2023; Bökman-Kahl NeurIPS 2023, different topic). Anchor appears to be a conflation; the taxonomy role is filled by the 2506.13018 survey.
4. `Petzka 2020 two-layer ReLU networks no additional symmetries permutation positive scaling degenerate hyperplanes arXiv`
   - Petzka, Trimmel, Sminchisescu, "Notes on the Symmetries of 2-Layer ReLU-Networks", NLDL 2020, DOI 10.7557/18.5150 — complete characterization for 2-layer; extra transformations only in degenerate cases.
   - Phuong & Lampert, ICLR 2020 (OpenReview Bylx-TNKvH) — perm+scale are the only symmetries, non-increasing widths, constructed networks.
5. `Bona-Pellissier ReLU networks function equality permutation scaling sufficient conditions arXiv 2023`
   - arXiv:2112.12982 / Mach. Learn. 112:4431–4493 (2023) — sufficient conditions: function agreement on subset Ω ⇒ parameter equivalence (perm+rescale).
   - arXiv:2606.02826 — Flinth, Mereta, Pernice: identifiable subset of shallow ReLU nets computed explicitly; maximal identifiable subset semi-algebraic.
6. `algorithm decide exact functional equivalence two ReLU networks canonical form rational arithmetic certified`
   - arXiv:2602.00266 — Zhang & Bölcskei: complete identification of deep ReLU nets via Łukasiewicz (MV) logic on the unit cube, integer/rational/real weights.
   - arXiv:2605.18319 — Gegenfurtner, Grillo, Montúfar: generic 3-layer fibers characterized; polynomial-time equivalence test; coNP-hardness once genericity dropped (citing Froese et al.).
   - arXiv:2503.12744 — Xia & Xu: finite samples insufficient for ReLU identification; equivalence broader than perm+scaling (their Thm 5.1).

## 2. THE 5 NEAREST WORKS

1. **A Complete Symmetry Classification of Shallow ReLU Networks** — Pranavkrishnan Ramakrishnan, 2026, arXiv:2604.14037 (v2 Jul 2026).
   Establishes (abstract, fetched): exploits ReLU non-differentiability "to provide a complete classification of the symmetries in the shallow case"; dense set of parameters whose fiber is the perm+positive-scaling group H_n; explicit counterexamples where degenerate fibers are NOT H_n (via σ(x)−σ(−x)=x); a "minimal form" determining fiber behavior, "computable via a program" (§6).
   Delta vs claim: occupies the classification of degenerate-locus symmetries for shallow nets, including a computable normal form; leaves local identifiability from genericity conditions "as conjecture" and does not frame results as an exact-rational certified identity test on a box.

2. **Notes on the Symmetries of 2-Layer ReLU-Networks** — Petzka, Trimmel, Sminchisescu, 2020, NLDL 1:6, DOI 10.7557/18.5150.
   Establishes (abstract, fetched): "complete characterization for fully-connected networks with two layers. Apart from two well-known transformations, only degenerated situations allow additional transformations that leave the network function unchanged"; reduction steps remove only part of the degenerate cases; non-degenerate continuous symmetries exist in deep nets.
   Delta vs claim: anticipates the existence and case-by-case classification of degenerate-locus symmetries (incl. the ψ− "flip" from σ(x)−σ(−x)=x) for 2-layer nets on R^d; no exact-arithmetic certification procedure or box-restricted identity test.

3. **Complete Identification of Deep ReLU Networks through Łukasiewicz Logic** — Yani Zhang, Helmut Bölcskei, 2026, arXiv:2602.00266 (v2 Sep 2026; JMLR submission).
   Establishes (abstract, fetched): complete characterization of parameter nonuniqueness; two non-degenerate ReLU nets realize the same function on the unit cube iff interderivable by MV axioms — integer, divisible MV (rational), and Riesz MV (real) weights; extraction/completeness/construction algorithms; all single-layer and deep symmetries characterized.
   Delta vs claim: occupies "complete function-identity characterization on a box with exact rational arithmetic" — but explicitly for NON-degenerate networks; the degenerate locus is precisely what its completeness theorem excludes.

4. **The Symmetries of Three-Layer ReLU Networks** — Gegenfurtner, Grillo, Montúfar, 2026, arXiv:2605.18319.
   Establishes (abstract, fetched): complete characterization of generic parameter fibers for 3-layer bottleneck architectures, explicit semi-algebraic descriptions, "a polynomial time algorithm for deciding functional equivalence of two parameters"; companion discussion shows functional equivalence becomes coNP-hard when genericity is dropped (bottleneck, nongeneric; citing Froese et al.).
   Delta vs claim: supplies a certified equivalence test but only for GENERIC parameters; shows the degenerate-locus extension to depth ≥ 2 is computationally blocked, not merely unclassified.

5. **Hidden Symmetries of ReLU Networks** — Grigsby, Lindsey, Rolnick, ICML 2023 / arXiv:2306.06179.
   Establishes (abstract, fetched): parameter settings with no hidden symmetries exist for all layers ≥ input width; mechanisms through which hidden symmetries arise; functional dimension varies non-uniformly, even within fibers.
   Delta vs claim: proves existence and mechanisms of degenerate-locus ("hidden") symmetries and their inhomogeneity; no classification and no decision/certification procedure.

## 3. TRAP HITS (near but not on-target)

- Lim et al., "The Empirical Impact of Neural Parameter Symmetries", NeurIPS 2024, arXiv:2405.20231 — mostly training/loss-landscape empirics; its Prop. 1 (2-layer, invertible square weights) is exact-function-level but a different, restricted regime. Not the degenerate-locus classification.
- Phuong & Lampert, ICLR 2020 — perm+scale-only theorem via constructed networks with non-increasing widths; existence of identifiable parameters, degenerate locus untouched.
- Stock & Gribonval, arXiv:2107.09370 — identifiability for "admissible"/generic parameters; the excluded measure-zero degenerate set is not described (their own footnote).
- Xia & Xu, arXiv:2503.12744 — finite-sample identification (negative result); sample-based, not parameter-side rational certification, though Thm 5.1 confirms equivalence exceeds perm+scaling.
- Gokavarapu, arXiv:2512.24339 — exact rational certificates, but for safety properties, not pairwise function identity.
- Bökman & Kahl, arXiv:2305.17017 — group equivariance encoding, a different "symmetry" sense.

## 4. VERDICT: **anticipated-by** (with one thin unoccupied sliver)

The existence of degenerate-locus symmetries beyond permutation+positive-rescaling in shallow ReLU nets has been published since Petzka et al. 2020 and is common knowledge by Grigsby et al. 2023, and the complete shallow-case classification with a computable minimal form is claimed by Ramakrishnan (arXiv:2604.14037). The only precisely unoccupied slot found: an exact rational-linear-algebra decision procedure, proved sound AND complete over the degenerate locus (which Zhang–Bölcskei explicitly exclude and Ramakrishnan leaves conjecture-adjacent), for function identity at fixed architecture on a bounded box — where box-equality must be distinguished from R^d-equality, and where the ≥2-hidden-layer extension is blocked by coNP-hardness (arXiv:2605.18319). A prereg may only occupy that sliver; the classification-existence framing as stated is already in the record.

## 5. BINDING RIDERS

1. **Mandatory citations & reframing**: cite Petzka-Trimmel-Sminchisescu (10.7557/18.5150), Ramakrishnan (arXiv:2604.14037), Zhang-Bölcskei (arXiv:2602.00266), Grigsby-Lindsey-Rolnick (arXiv:2306.06179), Stock-Gribonval (arXiv:2107.09370), Gegenfurtner et al. (arXiv:2605.18319); the claim must be reframed from "networks can contain additional symmetries, classifiable" to "a certified degenerate-inclusive identity test on a box" — the discovery framing is dead.
2. **Scope limit**: one hidden layer, fixed architecture, bounded box only; the prereg must explicitly disclaim depth ≥ 2, since degenerate functional equivalence is coNP-hard there (Gegenfurtner et al., citing Froese et al.), so "complete test" claims beyond shallow are false as stated.
3. **Box-vs-R^d obligation**: equality on a box is strictly weaker than on R^d; the prereg must state which relation is being decided, position it against Zhang–Bölcskei's unit-cube completeness for non-degenerate rational-weight nets, and isolate "degenerate-locus completeness" as the sole delta.

## FALSIFIER

The claim is false as a contribution if Ramakrishnan's computable minimal form (arXiv:2604.14037, §6) already decides shallow-net function identity on degenerate fibers — since Petzka 2020 and Zhang–Bölcskei 2026 then leave nothing but the arithmetic flavor (rational linear algebra vs. program/logic) as our delta.
