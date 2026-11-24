# λ100 H019 §29 FULL NOVELTY RE-AUDIT — 2026-11-21/22 (worker lane; PROVISIONAL per §28 two-hands)

Worker prompt: audits/lambda100-h019-novelty-reaudit-PROMPT.md (fired by
the orchestrator 2026-11-21 night). Object under audit: the H019
candidate (hypotheses/H019-flat-expansion-spline-normal-form.md), the
gate required before ANY FINDING-level claim from it. All four claims
are quote-checked from the frozen record (PROMPT §"The claims to
re-audit"). Write-first mandate satisfied (skeleton committed first,
this commit completes the stages).

Verdict vocabulary (§29 / this prompt): per work —
**ANTICIPATED-BY** (the work already establishes the claim — kills
novelty) / **ADJACENT** (related, stated difference) / **DISTANT**;
per claim overall — **NOVEL / NOVEL-AS-COMBINATION / ANTICIPATED**
(with the precise demotion text the record would need).

Verification levels are labeled per item: [VERIFIED-TEXT] = fetched
and read first-hand this session (pdftotext of the primary PDF, or the
arXiv HTML body); [VERIFIED-ABSTRACT] = arXiv abstract page fetched;
[BIB-LEVEL] = bibliographic existence/locators confirmed via search
renders but body not fetched; [RECORD] = already verified in the
programme's own records (sources.md/litnotes) and used without
re-fetch.

## Executive summary (the one-paragraph answer)

The Kahlert–Chua line — read at FULL depth from the primary PDF (ERL
M89/32, 1989) — **decides the prompt's central question AGAINST
novelty for the mathematical core**: their "complete canonical PWL
representation" is already a fixed GLOBAL functional form affine ⊕
hinges ⊕ per-node localized generators with Def. 8's degeneracy
δ = #boundaries − 2, a constructive unique-coefficient algorithm, and
an explicit no-redundant-parameters (minimality) claim, in ANY
dimension, for ALL continuous PWL functions. C-L1/L2 is a d=2 box
specialization of that theorem, not an open derivation obligation.
The record's scan-grade delta ("their complete form stores per-section
jump tables vs our fixed global basis") is WRONG as a description and
must be corrected: their final form IS global-basis-like and is
structurally isomorphic to H019's (affine + one hinge per wall + δ_F
localized generators per flat). What survives H019 honestly: the
NN-measurement package — the flat-census on trained nets (C-CENSUS,
novel at measurement level, still seed-grade and exp-042-gated), the
exact-rational machine verification of the classical construction on
net witnesses (C-WITNESS, a verification credit, not a mathematical
claim), the box-scoping observation (C-BOX-LOCALITY, corollary-grade),
and one genuinely open mathematical item: L3, the canonical generator
choice (with Ovchinnikov non-uniqueness and Fu's "after choosing a
complementary subspace" as the two independent statements of the same
hazard).

## Claims under audit (frozen, quote-checked)

- **C-L1/L2 (normal-form statement):** for continuous PWL f (kinks
  within its functional arrangement A) on a rational box: dim S(A) =
  n + 3 on simple arrangements of n lines (every f is affine ⊕ hinges
  — constant-jump/CK is everything on simple arrangements), and a
  k-fold concurrent point adds exactly δ = k − 2 dimensions (flat-star
  generators). Machine-verified at seed for n = 1..4 + the concurrent
  triple.
- **C-BOX-LOCALITY:** out-of-box concurrences add nothing — the
  expansion is box-local (dated finding from the dimension battery).
- **C-WITNESS-EXACTNESS:** the flat coefficient exactly accounts for
  measured sheaf jump-differences (β = 1 on the udeep witness with
  declared φ = max(0, x₁, x₁+2x₂); β = 0 on the in-pocket control) —
  machine-verified first-hand.
- **C-CENSUS:** trained piece-merge nets are flat-rich (28/28; 48/48
  in-box flats CROSS-AXIS: each involves a level-1 kink wall AND a
  level-2 masked-form wall at a shared value-grid vertex — structural,
  not incidental; 1/256-grid + generic level-2 coefficients make exact
  concurrence far rarer for trained nets — exp-042 cross-prediction,
  descriptive, landing pending).

## Verdict matrix (claim × work)

| Claim \ Work | W1 Kang–Chua '78 + Chua–Deng '88 | W2 Kahlert–Chua '89/'90 (+Julián '03) | W3 Billera–Rose '91 + spline line (+Schumaker '84; 2606.18298) | W4 Fu 2509.05894 (toric) | W5 Das 2604.02480 | W6 Cooke '23 (2304.13812) | W7 Plate '26 (2609.31380) | W8 LEO (1905.11428/2001.00218) | W9 D'Adderio–Moci '13 + Fink | W10 Guo '26 (2610.16020) | W11 GL '22/GLR '23 (+Jakub–Nica; HHL '23) | W12 Ovchinnikov + power-ideal + B–B/P–N [RECORD] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-L1/L2 | **ANTICIPATED** | **ANTICIPATED** | ADJACENT | ADJACENT | ADJACENT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | ADJACENT (L3 hazard) |
| C-BOX-LOCALITY | ADJACENT (implied) | ADJACENT (implied) | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT |
| C-WITNESS-EXACTNESS | ADJACENT | **ANTICIPATED** | DISTANT | ADJACENT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | ADJACENT |
| C-CENSUS | DISTANT | DISTANT (object source) | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | DISTANT | ADJACENT (language) | ADJACENT-context | **ADJACENT** | DISTANT |

---

## Per-work engagement (full depth)

### W1. Kang–Chua 1978 + Chua–Deng 1988 — the non-degenerate classical anchors

[VERIFIED-TEXT, via the primary PDF fetched for W2] Kahlert–Chua,
"The Complete Canonical Piecewise-Linear Representation", UCB/ERL
M89/32 (23 March 1989), references list (report p. 26): [1] S.M. Kang
and L.O. Chua, "A global representation of multi-dimensional
piecewise-linear functions", IEEE Trans. Circuits Syst. CAS-25 (1978),
938–940; [2] L.O. Chua and A.-C. Deng, "Canonical piecewise-linear
representation", IEEE Trans. Circuits Syst. CAS-35(1) (1988), 101–111.
(The programme's [C-28] "Kang–Chua 1977" ERL-m-77-51 and sources.md
l.274 jump-coefficient formalism is the memo predecessor of [1];
[C-24] = [2].)

What exactly they establish, per Kahlert–Chua's own text (report §1–2,
pp. 1–10): the canonical representation for continuous PWL functions

> F(x) = b + Bx + Σᵢ cᵢ |⟨aᵢ, x⟩ − βᵢ|  (their Eq. 1, from [1])

is, quote (p. ~5, extracted text l.108–110): "it can be proved [2]
that any non-degenerate linear partition of the domain space gives
rise to such a representation" — i.e., **on a simple (non-degenerate)
arrangement, EVERY continuous PWL function is affine ⊕ hinges**, in any
dimension, on all of Rⁿ, with the hinge geometry fixed by the
arrangement and one free coefficient vector cᵢ per boundary. Quote
(p. ~10, l.417–419): "as was shown in [2], all continuous PWL
functions without degenerate intersections of boundaries can be
described by (1)"; the same page derives that the gradient jump across
a boundary is forced to be parallel to the boundary normal (the
rank-one/dyad structure — the classical form of H003's lemma), and the
"consistent variation property" (constant per-boundary jumps) is
their necessary and sufficient condition for Eq.-1 representability.

**Engagement vs C-L1/L2:** this IS L1's content — "dim S(A) = n + 3
on simple arrangements; every f is affine ⊕ hinges; CK is everything
on simple arrangements" is the d=2 scalar special case of the [2]
completeness claim plus the [1] form. H019 presented L1 as a
derivation obligation; it is a 1978/1988 classical fact. **Verdict:
ANTICIPATED (C-L1/L2).** For C-BOX-LOCALITY: adjacent-implied — no
classical source restricts to a box, but the statement is an immediate
consequence of applying [2] to the restricted partition. For
C-WITNESS: adjacent (the constant-jump ⟺ hinge-membership direction).
For C-CENSUS: distant (no neural nets anywhere in this school).

### W2. Kahlert–Chua 1989/1990 (+ Julián 2003) — the complete canonical representation; THE decisive classical work

[VERIFIED-TEXT] Full PDF fetched and read first-hand this session:
https://www2.eecs.berkeley.edu/Pubs/TechRpts/1989/Archive/ERL-89-32.pdf
(2.3 MB, OCR-clean; pdftotext extraction retained at session temp).
Published line: Kahlert–Chua, "A generalized canonical piecewise-linear
representation", IEEE Trans. Circuits Syst. 37(3) (March 1990), 373–
(the IEEE abstract was located; the H006 record already read the
successor report ERL M90/26/Published Part I first-hand on 2026-11-20
and quotes it, H006 l.226–259 — double-anchored). Follow-up: P. Julián,
"The complete canonical piecewise-linear representation: Functional
form for minimal degenerate intersections", IEEE TCSI 50(3) (2003),
387–396 [BIB-LEVEL + search-snippet: "Lemma 1: A minimal degenerate
intersection is formed by minimal degenerate intersections of order
…"]; Part I (geometry) same volume; IEEE PDFs paywalled this session —
abstract-level access only, honestly noted.

What exactly the work states/proves (locators = the 1989 report's
printed pages):

1. **Scope:** continuous PWL F: Rⁿ → Rᵐ (c's are vectors; B a matrix —
   MORE general than H019's scalar d=2), domain partitioned by
   complete hyperplane boundaries into full-volume regions ("the only
   assumption we make is that all regions in domain space have a
   non-zero volume in Rⁿ", §2 p. 10). Global on Rⁿ; no box.
2. **Def. 8 (p. 12):** "The degeneracy δⱼ of a direct intersection P is
   the number of boundaries containing P as subsets, minus two."
   Non-degenerate intersections have δ = 0. **This is exactly H019's
   δ = k − 2.**
3. **Theorem 1 (pp. 12–13, Eq. 20):** ALL continuous PWL functions
   (including degenerate intersections) are representable as
   F(x) = b + Bx + Σᵢ rᵢ(x) + Σⱼ Σₖ g^(k)ⱼ(x) — affine + one
   rᵢ (absolute-value/hinge) term per boundary + per node j an inner
   sum whose length is set by the node's degeneracy (for a
   q-boundary node: δⱼ = q − 2 g-terms) — **and "Moreover, (20)
   contains no redundant parameters"** (minimality). The g's are
   NESTED-ABSOLUTE-VALUE functions of the boundary linear forms at
   the node (Eq. 22–23), vanish in two of the sectors, and "the local
   contributions from the different nodes independently sum up in F"
   (p. 13) — node-LOCALIZED generators with kink support on the
   node's boundaries.
4. **Constructive unique-coefficient algorithm (§4, pp. 17–19, Lemma 2
   + Steps 1–4):** the coefficient vectors are SOLVED from the
   measured Jacobian jumps; "Since all associated equations have
   unique solutions, we have not only shown the completeness of (25)
   but also that the vectors c … correspond one-to-one". Step 2 is
   literally a 2×2 linear system per node recovering the switching
   coefficient from the jump DIFFERENCE between the two sides of the
   node — the classical original of H019's witness-derivation
   equations ("2·d2 = −1 and 2·d2 + 2β = +1", H019 l.383–384).
5. **Lemma 3 (p. 19):** arbitrary degeneracy at a node via
   "introducing a summation over the j-indices" (δⱼ g-terms); §5
   (pp. 20–21): several degenerate intersections, including
   boundaries connecting multiple nodes; a no-higher-hierarchy
   argument (rank-one jumps share the same normal per boundary, so
   "there is no need for any further elements").
6. Their own positioning (p. ~5): the degenerate intersections "are
   not even dense in the class" — non-generic strata require the
   extension; parameter-minimality "the exact number of parametric
   degrees of freedom … (much) smaller than the number of entries in
   the Jacobians of a conventional representation."

**Engagement, claim by claim:**

- **C-L1/L2: ANTICIPATED.** The dimension statement dim S(A) = n + 3 +
  Σ_F (k_F − 2) (in-box scoped) is what Theorem 1 + Def. 8 + the
  unique-solvability + the no-redundant-parameters claim AMOUNT TO in
  the d=2 scalar box case: with the arrangement (aᵢ, βᵢ) fixed, the
  free parameters are b (1), B (2), one scalar cᵢ per wall (n), and
  one scalar per g (Σ δ_F) — count n + 3 + Σ(k_F − 2); completeness
  + injectivity + linearity in the parameters = the dimension
  equality. The L2 clause "a k-fold concurrent point adds exactly
  k − 2" is Def. 8 + the inner-sum structure, verbatim, in any
  dimension. The L1 clause (simple ⟹ affine ⊕ hinges; CK is
  everything) is W1's [2]. The L4 correspondence (constant per-wall
  jumps ⟺ all β = 0) is their consistent-variation ⟺ Eq.-(1)
  representability. **Critically, the record's scan-grade delta is
  refuted:** their complete form is NOT "per-section jump tables";
  per-subsection jump data is their intermediate bookkeeping, while
  the final representation is a fixed global functional form with
  localized per-node generators and uniquely determined coefficients
  — structurally isomorphic to H019's (affine ⊕ hinges ⊕ flat-star
  basis). The genuinely remaining deltas are: (i) the box scoping +
  the out-of-box corollary (see C-BOX-LOCALITY); (ii) exact-rational
  machine verification at seed (a confirmation, not new math);
  (iii) the max-family parametrization of the flat generators (a
  change of basis within their per-node complement; canonicity OPEN
  — see W12); (iv) the NN-construction application (computing the
  coefficients for a TRAINED net's functional arrangement) and the
  census/complexity axes built on it — an application program, not a
  representation-theoretic novelty.
- **C-WITNESS-EXACTNESS: ANTICIPATED (as mathematics).** The witness
  derivations in H019's dated layer (deriving β and d2 from the
  measured inter-ray jump difference, then machine-confirming) are
  an instantiation of §4's constructive proof, including the exact
  shape of Step 2's 2×2 system. Residue: the NN-instance datum (an
  exact-rational flat coefficient computed on a real depth-2 net
  witness) — a verification/measurement credit.
- **C-BOX-LOCALITY: ADJACENT (implied, never stated).** Their g's are
  built to have jumps that "switch" exactly AT the node; away from the
  node the jump along a boundary is constant (their Table-1
  calculus). A concurrence outside the domain box therefore
  contributes a g whose restriction to the box has constant per-wall
  jumps — i.e., lies in the hinge span — so the in-box space sees no
  flat generator. This mechanism is entirely visible in their text;
  boxes are simply not their setting. The battery's
  n3-concurrent-outside-box measurement (dim 6, not 7) instantiates
  this consequence.
- **C-CENSUS: DISTANT** as a work (no neural nets), but W2 is the
  SOURCE of the object being counted; any census writeup must credit
  it as such.

### W3. Billera–Rose 1991 + the spline-module line (Rose follow-ups; Schumaker 1984; Checa–DiPasquale et al. 2606.18298)

- **[VERIFIED-ABSTRACT]** Billera–Rose, "A dimension series for
  multivariate splines", Discrete Comput. Geom. 6(2) (1991), 107–128
  (Springer abstract page fetched): for a polyhedral subdivision Δ of
  a region in d-space, the vector space C^r_k(Δ) of C^r piecewise
  polynomial functions of degree ≤ k has dimension series
  Σ_k dim C^r_k(Δ) λᵏ = P(λ)/(1−λ)^{d+1} with P computable by Gröbner
  basis methods; "a further application is given to the theory of
  hyperplane arrangements". Related anchors confirmed
  bibliographically from the fetched reference list: Billera, "The
  algebra of continuous piecewise polynomials", Adv. Math. 76 (1989),
  170–183; Rose's PhD thesis (Cornell 1988) "The Structure of Modules
  of Splines over Polynomial Rings"; Rose–Terao, "Hilbert polynomials
  and geometric lattices".
- **[VERIFIED-ABSTRACT]** Checa–DiPasquale–Mazón–Nguyen–Sega–
  Udanshive–Van Tuyl–Villamizar, "Trivariate Splines on Fans of
  Hyperplane Arrangements and Koszul Homology", arXiv:2606.18298
  (math.CO, 15 Jun 2026): spline spaces S^r(Σ^A) over the FAN of a
  central hyperplane arrangement in R³ with smoothness
  distributions; Hilbert-function bounds via Koszul homology; exact
  dims for generic arrangements with ≤ 5 hyperplanes; explicitly
  framed as the 3D generalization of "planar cross-cut partitions".
- **[BIB-LEVEL via Springer/search render]** Schumaker, "Bounds on the
  dimension of spaces of multivariate piecewise polynomials", Rocky
  Mountain J. Math. 14(1) (1984), 251–: covers "a simple cross cut
  partition … obtained by drawing L lines across Q" — the classical
  spline-literature home of the dim S(A)-type question for
  line-arrangement (cross-cut) partitions; PDF fetch failed this
  session (application/pdf unsupported by the fetch tool), so content
  is confirmed only via the publisher snippet.

**Engagement vs C-L1/L2: ADJACENT.** This line owns the
"dimension-of-spline-space-over-an-arrangement" QUESTION in the
polynomial-spline setting (all degrees, smoothness distributions,
module/Hilbert-series machinery), and its 2D cross-cut terminology
covers H019's partitions. But their objects are graded polynomial
spline modules (mostly smoothness ≥ 1 or generic arrangements in the
modern line); none of the fetched statements isolates the C⁰
degree-1 count with concurrency corrections (n + 3 + Σ(k_F − 2)); that
elementary corner is instead owned by W1/W2 (circuit theory, not
spline theory). Stated difference: H019's count is a classical
corollary in the W2 line, adjacent to this line's subject matter; no
basis-of-localized-generators statement, no per-net function
expansion, no neural nets. vs C-BOX-LOCALITY /
C-WITNESS / C-CENSUS: DISTANT (fans/global modules; no boxes, no
coefficients-of-a-function, no nets).

### W4. Fu, "Toric geometry of ReLU neural networks" (arXiv:2509.05894v2, 13 Nov 2026)

[VERIFIED-TEXT] Full HTML body fetched and read (3517 lines, saved
locally). What exactly it establishes:

- Setting: UNBIASED feedforward ReLU nets with RATIONAL weights
  (central rational fans — "canonical polyhedral complex" /
  "ReLU fan" Σ_fθ, Definition 5.1, following Grigsby–Lindsey's
  construction); f interpreted as the support function of a ℚ-Cartier
  divisor (the "ReLU Cartier divisor" D_f, Def 5.6) on the "ReLU toric
  variety" (Def 5.5); realizability is well-defined only up to
  affine-linear terms (their Theorem 1: adding an affine g preserves
  realizability — the divisor class quotients by linear terms).
- **Theorem 3 (§7):** for f realizable by an unbiased SHALLOW net,
  the intersection numbers of D_f with the torus-invariant curves of
  any two walls τ₁, τ₂ ⊆ Hᵢ⁽¹⁾ of the same first-layer hyperplane are
  EQUAL — "intersection numbers measure the change of slope of the
  support function across codimension-one walls", so this is exactly
  the CONSTANT-PER-WALL-JUMP (CK) condition in toric language.
- **Theorem 4 (§7, converse):** a finitely-PWL f whose codim-1
  nonlinear loci extend to full hyperplanes forming a fan, with EQUAL
  intersection numbers for walls of the same hyperplane, IS
  shallow-realizable (unbiased, rational weights). Together: a
  complete constant-jump ⟺ shallow characterization.
- **The shallow/non-shallow decomposition (§7):** via Picard groups,
  D = D_shallow + D_non-shallow, i.e., "for any piecewise linear
  function f (modulo linear terms), we may decompose
  f = f_shallow + f_non-shallow" with f_shallow shallow-realizable and
  f_non-shallow not. Their WORKED EXAMPLE (saved text l.2579–2679):
  a fan from THREE concurrent hyperplanes through the origin in R²
  (the H019 concurrent-triple arrangement!), dim Pic = 4, the
  shallow-realizable subspace has dimension 3, the complementary
  non-shallow part is 1-dimensional, and
  **f_non-shallow = max{0, x, x−y} − max{0, x, y}** — a difference of
  3-term max functions, structurally the same object as H019's
  flat-star generators {max(0, ±lᵢ, ±lⱼ)}. The dimension count
  matches H019's modulo the affine part: H019 dim 7 − 3 affine = 4 =
  their dim Pic, with the same 3-vs-1 split (hinges vs flat).

**Engagement, claim by claim:** vs **C-L1/L2: ADJACENT** — a modern,
NN-specific, published shallow⊕non-shallow decomposition of exactly
the hinge/flat type exists, including the concurrent-triple case with
max-type generators. Stated differences (all verifiable from the
fetched body): (i) unbiased/central-fan only — no biases, no boxes,
global fans on Rⁿ; (ii) the decomposition is divisor-class-theoretic,
up-to-linear, and NON-CANONICAL — "after choosing a complementary
subspace" (saved text l.2579) — the same L3 hazard H019 faces;
(iii) no general per-flat dimension/count theorem (no k − 2 count;
the 4-vs-3 example is not abstracted into a formula); (iv) no
localized per-flat generator basis, no coefficient extraction for a
given net's function, no census or sparsity axis; (v) expressivity
realizability is the question, not representation/storage. vs
**C-WITNESS-EXACTNESS: ADJACENT** — Theorems 3/4 give the β = 0 ⟺
CK side in the unbiased setting, but no exact per-flat coefficient
accounting. vs C-BOX-LOCALITY, C-CENSUS: DISTANT.

### W5. Das, "Piecewise linear functions and neural network expressivity via discriminantal arrangements" (arXiv:2604.02480v1, 2 Apr 2026)

[VERIFIED-TEXT] Full HTML body fetched and read (1539 lines, saved
locally). What exactly it establishes: circuit-constrained SET-FUNCTION
spaces F_A = {F: 2^[n] → R | Möbius transform vanishes on all matroid
circuits} (Defs 2.1–2.2, 3.1 — uniform matroid rank-k "discriminantal
type" model, explicitly an abstraction, Remark 2.4); a correspondence
with arrangement-compatible CPWL functions via evaluation on 0/1
indicator vectors (Theorem 3.5, under a spanning condition the author
flags as "not immediate" for the model, Remark 3.6); dim F_A = #independent
sets (Theorem 4.6); a canonical Möbius basis (Theorem 4.9); for k = 2,
dim ≤ 1 + n + C(n,2) with surjectivity onto the CPWL side OPEN
(Remark 5.5); expressivity-limitation theorems for A-conforming
networks (Theorems 6.3, 6.6, 6.7).

**Engagement vs C-L1/L2: ADJACENT.** A 2026 NN-expressivity paper
whose subject is literally "dimension of function spaces associated
to hyperplane arrangements", confirming the record's scan-grade
verdict ("circuit-constrained function spaces for expressivity, not
per-net localized expansions") at full depth. Stated differences:
the spaces are Boolean-lattice set functions constrained by
uniform-matroid circuits — no concurrence geometry, no k − 2 counts,
no hinge/flat generators, no box, no per-net expansion, and even the
CPWL-side dimension is only bounded (equality open). vs the other
three claims: DISTANT.

### W6. Cooke–Mo–Xiang, "Guaranteed Quantization Error Computation for Neural Network Model Compression" (arXiv:2304.13812, 2023)

[VERIFIED-ABSTRACT]. Merged-network + reachability methods to
BOUND the output error of quantized nets. No arrangement-structure,
wall, or concurrence content anywhere in the abstract. **All four
claims: DISTANT** (listed in the prompt as the quantization-error
anchor; relevant to the programme's Front-B context only).

### W7. Plate–Ganzer–Hahn–Klimek–Liu–Sager–Sundmacher–Wilhelm, "Optimization with Region-Reduced ReLU Neural Networks" (arXiv:2609.31380, 25 Sep 2026)

[VERIFIED-ABSTRACT]. A survey + method: reduce the NUMBER OF LINEAR
REGIONS by stabilizing unstable neurons and merging redundant ones
(with error compensation), for faster downstream MILP optimization;
40–50% solve-time gains on superstructure problems. Activation
geometry is treated only through region counts. **All four claims:
DISTANT** (adjacent to the programme's storage/efficiency axis, which
is not under audit here; no wall-level structure theory).

### W8. The LEO line — Serra–Kumar–Ramalingam (arXiv:1905.11428, 2019; arXiv:2001.00218, CPAIOR 2020)

[VERIFIED-ABSTRACT, both]. LEO = Lossless Expressiveness Optimization:
MILP identification of stably-active/inactive ReLUs for LOSSLESS
unit/layer removal; 1905.11428 adds equivalent/approximate
transformations and the ⌈log₂(n₀+1)⌉+1 exact-representation bound
line, with ℓ₁/adversarial training shown to reduce region counts.
Parameter-side compression; no functional-arrangement decomposition,
no flat/concurrence objects. **All four claims: DISTANT.**

### W9. The arithmetic-matroid line — D'Adderio–Moci 2013; Fink

[BIB-LEVEL via multiple independent search renders] D'Adderio–Moci,
"Arithmetic matroids, the Tutte polynomial and toric arrangements",
Adv. Math. 232 (2013), 335–367; Fink, "Matroids over a ring" (2016)
and related Fink–Moci works. The formalism in which the ARITHMETIC
(lattice/multiplicity) data of a vector configuration — not just its
matroid — controls arrangement combinatorics (toric arrangement region
counts via the arithmetic Tutte polynomial).

**Engagement vs C-CENSUS: ADJACENT (as language, not as prior
measurement).** H019's cross-axis mechanism is an arithmetic
phenomenon: small value-grids (F(−2..2); 1/256) make level-2 kink
lines pass exactly through level-1 crossing vertices with high
probability — arithmetic coincidences of grid-valued data. The
arithmetic-matroid literature is the classical mathematical home of
"arithmetic properties of the defining data change the combinatorics",
but no work in this line applies it to neural-network wall
arrangements or measures trained-net concurrence. vs the other three
claims: DISTANT. (Honest note: engaged at bibliographic level only;
no body text fetched this session.)

### W10. The quantization-theory line — Guo (arXiv:2610.16020) + GPFQ/OPTQ [RECORD/scan]

[VERIFIED-ABSTRACT] Guo, "When Does Compensating Inherited
Quantization Error Help? …" (12 Oct 2026): mean-square layer-wise
quantization guarantees; with ReLU activations the compensation
guarantees fail for two independent reasons (activation-state
changes; error moved across the active/inactive boundary). No
arrangement/degeneracy census. **vs C-CENSUS: ADJACENT-context** —
this is the current quantization-theory frontier for grid-valued
weights, the setting of exp-042's trained-cohort side (1/256 grid);
it neither predicts nor measures wall concurrence. GPFQ/OPTQ remain
[scan-level] per sources.md. Other claims: DISTANT.

### W11. The NN-arrangement-genericity/degeneracy line (C-CENSUS's nearest neighbors)

- **Grigsby–Lindsey 2022** "On Transversality of Bent Hyperplane
  Arrangements…" [RECORD, GL-22 in sources.md l.278, fetched in the
  M010/M011 spot-check]: per-layer genericity ⟹ transverse (simple)
  bent arrangements for generic parameters — the classical complement
  of C-CENSUS: GENERIC nets should be flat-POOR; flat-richness is a
  non-generic structural property of the small-grid cohort.
- **Grigsby–Lindsey–Rolnick 2023** "Hidden Symmetries of ReLU
  Networks" (ICML 2023) [RECORD, GLR-23]: genericity definitions,
  redundancy/symmetry fibers.
- **[VERIFIED-ABSTRACT]** Jakub–Nica, "Depth Degeneracy in Neural
  Networks: Vanishing Angles…" (arXiv:2302.09712v3; JMLR 25(239)
  2024): at initialization, the angle between two INPUT vectors
  collapses with depth — a measured "degeneracy" phenomenon in ReLU
  nets, but the object is input-space angle collapse, not wall
  concurrence. ADJACENT-thematic, DISTANT-substantive.
- **[BIB-LEVEL]** Haase–Hertrich–Loho, "Lower Bounds on the Depth of
  Integral ReLU Neural Networks via Lattice Polytopes" (ICLR 2023,
  arXiv:2302.12553): integral weights ⟹ lattice-polytope volume
  separations — the arithmetic/integral-weight axis of NN expressivity;
  no wall-concurrence census. ADJACENT-arithmetic.

**Engagement vs C-CENSUS: ADJACENT (all).** No fetched or record
source measures trained-net wall concurrence, exhibits a
cross-axis value-grid mechanism, or predicts a small-grid-vs-fine-grid
flat-rate contrast. Grigsby–Lindsey is the mandatory citation for the
generic complement (and hence for exp-042's framing: the prediction is
that the trained 1/256-grid cohort sits CLOSER to the transverse
generic regime); Haase–Hertrich–Loho and the arithmetic-matroid line
are the arithmetic-language citations; Jakub–Nica is the honest
"other degeneracy measurements exist in nets" citation. Other
claims: DISTANT.

### W12. Record-verified adjacents (no re-fetch needed; sources.md-first)

- **Ovchinnikov [C-22]** (max-min representation of PWL functions,
  2002): exists, non-canonical — the L3 hazard; relevant to C-L1/L2's
  generator-choice clause and C-WITNESS.
- **Power-ideal/zonotopal line [C-29]–[C-31]** (Holtz–Ron; Ardila–
  Postnikov Thm 4.18 l_S-products; Dahmen–Micchelli; de Concini–
  Procesi wonderful models): the classical ideal-theoretic
  prescriptions for arrangement-function modules — ADJACENT to
  C-L1/L2's module framing; no C⁰ max-type flat generators, no
  per-net expansion (the λ74 scan finding stands).
- **Balestriero–Baraniuk [C-04]** (spline theory of deep nets) and
  **Parhi–Nowak [C-05]** (ridge splines): NN-spline representation
  theory — ADJACENT to C-WITNESS/C-L1/L2 context; neither gives a
  per-flat localized expansion or dimension counts of the H019 type.

### Note on "Oote/Bolt van?" (prompt item)

Four search attempts failed to identify any PWL-circuit-theory author
"Oote" or "Bolt van"; the name appears garbled or hallucinated in the
prompt. The school coverage is instead complete via: Chua–Kang 1977
(Section-wise PWL, [4] in the ERL reference list), Kang–Chua 1978
[1], Chua–Deng 1988 [2], Kahlert–Chua 1989/1990, Julián 2003, and the
max-lattice line (Tarela–Martinez 1999, "Region configurations for
realizability of lattice Piecewise-Linear models" [BIB-LEVEL via
search render]).

---

## Per-claim verdicts (honest, with demotion text)

### C-L1/L2 — **ANTICIPATED**

The normal-form statement is a d=2-scalar box specialization of
classical circuit-theory mathematics: simple-arrangement completeness
(affine ⊕ hinges; "CK is everything on simple arrangements") is
Chua–Deng 1988 via Kang–Chua 1978; the k − 2 per-concurrence count,
the per-node localized generators, the constructive unique
coefficients, and the no-redundant-parameters minimality are Kahlert–
Chua 1989 (ERL M89/32 Def. 8 + Theorem 1 + §4) / 1990 IEEE, in GREATER
generality (any n, vector-valued, arbitrary degeneracies, multiple
nodes). The seed battery machine-verifies a classical theorem (a
confirmation with exact arithmetic — worth recording as such, worth
nothing as novelty).

**Demotion text the record would need:** "L1 and L2 are not open
derivation obligations: they are the 2D-scalar, box-scoped form of the
classical complete canonical PWL representation of Kahlert–Chua
(ERL M89/32, Def. 8 + Thm 1; IEEE TCS 37(3) 1990), whose
non-degenerate case is Chua–Deng 1988 / Kang–Chua 1978. The
contribution claimed here is NOT the representation or the dimension
count; it is (a) the box-local scoping of the flat sum
(C-BOX-LOCALITY), (b) the exact-rational machine verification at seed
grade, (c) the max-family parametrization of the flat-star generators
(canonical choice still open — L3), and (d) the NN application
package: computing the classical coefficients for a trained net's
functional arrangement and using them as the pocket/sheaf census
object."

Corrections the record owes: the scan-grade claim that Kahlert–Chua's
complete form "stores PER-SECTION jump tables" (H019 l.102–104) is
inaccurate — their final representation is a fixed global functional
form with localized per-node generators and uniquely-solved
coefficients; the claimed delta "jump tables become coefficients of
localized generators, closed-path consistency becomes automatic"
(l.107–110) collapses (their g-form already does both). H006's
2026-11-20 object-level verdict ("the core object is KNOWN,
Kahlert–Chua 1990") extends verbatim to H019's mathematical object.

### C-BOX-LOCALITY — **ANTICIPATED (corollary-grade; register as a scoping note, not a finding)**

No classical source states a box-restricted count — none of them
consider boxes — but the statement is an immediate consequence of the
classical picture: Kahlert–Chua's g-generators have per-wall jumps
that switch exactly at the node, so a concurrence outside B restricts
to a constant-jump (hinge-span) function on B, and the induced
in-box partition of concurrent-outside lines is simple (Chua–Deng
completeness applies). The battery's descriptive case (dim 6 not 7)
machine-confirms the corollary. **Demotion text:** "Box-locality is a
scoping observation instantiating the classical node-local switching
mechanism (Kahlert–Chua 1989, §3–4) under domain restriction; recorded
to fix the final L1/L2 statement's scope (flat sum over in-box
flats), not claimed as a novelty."

### C-WITNESS-EXACTNESS — **ANTICIPATED as mathematics; residue is the NN-instance verification datum**

The exact accounting of a measured inter-ray jump difference by a
flat coefficient (β = 1 with the declared φ on the udeep witness; the
(0,−1)/(0,+1) jump pair) is an instantiation of Kahlert–Chua §4's
constructive proof (Steps 1–4: unique coefficient solution from
measured jumps, including the same 2×2-system shape), in the
max-parametrization; the β = 0 positive control is the classical
consistent-variation ⟺ Eq.-(1) membership, and independently Fu's
Theorem 3 (constant intersection numbers ⟺ shallow) in the unbiased
setting. **Demotion text:** "The witness expansions are machine
verifications of the classical Kahlert–Chua construction (and of Fu's
toric constant-jump characterization for the unbiased witness) on
neural-net witnesses, in exact rational arithmetic; the datum of
record is the NN instance, not the mathematics."

### C-CENSUS — **NOVEL (measurement-level, provisional; exp-042-gated)**

Nearest works engaged: Grigsby–Lindsey 2022 (transversality — the
generic-net complement: generic nets are flat-POOR, so the 28/28
flat-richness is a structural property of the biased small-grid
cohort), Grigsby–Lindsey–Rolnick 2023, Haase–Hertrich–Loho 2023
(integral/lattice axis), Jakub–Nica 2024 (a different measured
degeneracy in nets — flagged to prevent conflation),
D'Adderio–Moci 2013 + Fink (the arithmetic-matroid language for
value-grid coincidences), the quantization line (Guo 2610.16020;
Cooke 2304.13812 — grid-valued-weight context only). None measures
trained-net wall concurrence, none exhibits the cross-axis mechanism,
none predicts the grid-resolution contrast. The verdict is NOVEL as a
measurement claim about neural-network universes, with these binding
caveats already in the record and confirmed by this audit: seed
grade, one frozen cohort (28 nets), no in-cohort negative control, no
universe base rate, and the discriminating test (exp-042's
cross-prediction) pending. Per §14/§17, any future statement of
C-CENSUS must cite ≥ 3 of the above with these deltas.

---

## Development recommendation (for the orchestrator's adjudication layer)

1. **Do not register a FINDING from C-L1/L2, C-BOX-LOCALITY, or
   C-WITNESS-EXACTNESS.** Their mathematics is classical (W1/W2) or
   corollary-grade; H019's mathematical object shares H006's fate:
   KNOWN at the object level. The record must reposition H019 from
   "candidate novel normal form" to "classical complete canonical
   representation (Kahlert–Chua) applied as a per-net coefficient
   object for the programme's cohorts" — the honest framing of what
   the seed battery and witnesses actually verified.
2. **The surviving claim structure is measurement-level:** (a) the
   flat-coefficient census on frozen cohorts (C-CENSUS, novel,
   provisional, exp-042-gated); (b) exact-rational verification
   instances on net witnesses (a classical-construction verification
   credit); (c) the pocket correspondence L4 REFRAMED as a
   measurement question ("does training zero out flat coefficients?"
   — H019's own sharper phrasing) — the mathematics of L4 is the
   classical consistent-variation equivalence.
3. **The one open mathematical item is L3** (canonical generator
   choice). Two independent published witnesses of the same hazard:
   Ovchinnikov's non-canonical max-min representation [C-22], and
   Fu's explicitly non-canonical complementary-subspace choice
   (2509.05894 §7, "after choosing a complementary subspace"). If L3
   is pursued, it must be positioned against both, plus W2's nested-
   abs g-parametrization as the classical non-max alternative.
4. **Required credit lines** (≥3 works + delta, per §14/§17, wherever
   the flat expansion is mentioned): Kahlert–Chua 1989/1990 (the
   representation, Def. 8, Thm 1); Chua–Deng 1988 + Kang–Chua 1978
   (simple-arrangement completeness); Fu 2509.05894 (the modern
   shallow/non-shallow decomposition, concurrent-triple example);
   Billera–Rose 1991 / Checa et al. 2606.18298 (the spline-module
   dimension line); Ovchinnikov + power-ideal line (generator
   non-canonicity and the ideal-theoretic alternatives). For
   C-CENSUS statements: Grigsby–Lindsey 2022; GLR 2023; Haase–
   Hertrich–Loho 2023; Jakub–Nica 2024; D'Adderio–Moci.
5. **Language the record must use:** replace "the flat expansion"
   novelty phrasing with "the box-scoped 2D specialization of the
   classical Kahlert–Chua complete canonical representation, with a
   max-family generator parametrization, applied per-net"; replace
   "machine-verified at seed" claims' implication of new-mathematics
   with "machine-confirmed a classical theorem at exact arithmetic";
   keep C-CENSUS language descriptive and grid-scoped exactly as the
   record already does.
6. **Consequences for the exp-042 reading:** the cross-prediction
   (trained 1/256-grid nets less flat-rich) is the one claim in the
   H019 package that, if it lands, would constitute a novel
   measurement FINDING — adjudicate it with Grigsby–Lindsey's
   transversality theorem as the published generic-regime anchor,
   and with a computed universe base rate (still owed) before any
   FINDING-level registration. Until then: seed grade, no FINDING.

---

## Appendix: fetch/search log (what was checked, at what level)

Fetches (all this session, 2026-11-21/22):

1. Kahlert–Chua ERL M89/32 PDF —
   http://www2.eecs.berkeley.edu/Pubs/TechRpts/1989/Archive/ERL-89-32.pdf
   — downloaded (2.3 MB), pdftotext, full read; locators: Abstract;
   §1 pp. 1–5 (Eq. 1, "not even dense"); §2 pp. 10–11 (closed paths,
   consistent variation, [2] completeness); §3 pp. 12–13 (Def. 8,
   Theorem 1/Eq. 20, "no redundant parameters"); §4 pp. 17–19
   (Lemma 2/Eq. 25, Steps 1–4, unique solutions, Lemma 3); §5 pp. 20–21
   (several degenerate intersections); refs p. 26. [VERIFIED-TEXT]
2. Berkeley tech-report index page for ERL M89/32 —
   https://www2.eecs.berkeley.edu/Pubs/TechRpts/1989/1197.html
   [VERIFIED, metadata].
3. Kahlert–Chua IEEE 1990 abstract —
   https://ieeexplore.ieee.org/document/52731/ (fetch returned no
   content; abstract confirmed via search renders: "An extension of
   the well-known canonical representation for continuous
   piecewise-linear functions"). [BIB-LEVEL]
4. Julián 2003 Part II PDF attempt —
   https://ieeexplore.ieee.org/iel5/81/26749/01193020.pdf (paywalled
   HTML). Bibliographic + snippet only. [BIB-LEVEL]
5. Billera–Rose 1991 —
   https://link.springer.com/article/10.1007/BF02574678 — abstract +
   full reference list read. [VERIFIED-ABSTRACT]
6. Checa–DiPasquale–Mazón–Nguyen–Sega–Udanshive–Van Tuyl–Villamizar,
   arXiv:2606.18298 — https://arxiv.org/abs/2606.18298 — abstract.
   [VERIFIED-ABSTRACT]
7. Fu, arXiv:2509.05894 — https://arxiv.org/abs/2509.05894 and
   https://arxiv.org/html/2509.05894v2 — full HTML body read and
   saved; locators: Thms 1–4 (§1/§7), Def 5.1/5.5/5.6, §7 decomposition
   (l.2313–2679 of the saved render: "after choosing a complementary
   subspace"; "f_non-shallow = max{0,x,x−y} − max{0,x,y}"; dim Pic = 4
   vs 3-dim shallow subspace). [VERIFIED-TEXT]
8. Das, arXiv:2604.02480 — https://arxiv.org/abs/2604.02480 and
   https://arxiv.org/html/2604.02480v1 — full HTML body read and
   saved; locators: Defs 2.1–2.2/3.1, Thm 3.5, Thms 3.7/3.9, Thms
   4.6/4.9, Remark 5.5, Thms 6.3/6.6/6.7. [VERIFIED-TEXT]
9. Cooke–Mo–Xiang, arXiv:2304.13812 — abstract. [VERIFIED-ABSTRACT]
10. Plate et al., arXiv:2609.31380 — abstract. [VERIFIED-ABSTRACT]
11. Serra–Kumar–Ramalingam, arXiv:1905.11428 and arXiv:2001.00218 —
    abstracts (LEO line). [VERIFIED-ABSTRACT]
12. Guo, arXiv:2610.16020 — abstract. [VERIFIED-ABSTRACT]
13. Jakub–Nica, arXiv:2302.09712 — abstract. [VERIFIED-ABSTRACT]
14. Schumaker 1984 — ProjectEuclid PDF (fetch failed: unsupported
    content type); publisher snippet only. [BIB-LEVEL]
15. Haase–Hertrich–Loho, arXiv:2302.12553 — search renders only.
    [BIB-LEVEL]
16. D'Adderio–Moci, Adv. Math. 232 (2013) 335–367; Fink "Matroids over
    a ring" — search renders only. [BIB-LEVEL]

Web searches run (queries → outcomes): "Kahlert Chua ERL M89/32"
(→ PDF located); "Kahlert Chua generalized canonical PWL IEEE 1990"
(→ abstract + citation count 159); "Julián minimal degenerate
intersections 2003" (→ Part II confirmed, snippet); "canonical PWL
degenerate intersections Oote/Bolt" (NO RESULTS — name not
identifiable, recorded); "Billera Rose modules of splines hyperplane
arrangements" ×2 variants (→ 1991 paper + 2606.18298 + DiPasquale
line); "dimension linear spline cross-cut partition singular vertices"
(→ Schumaker 1984 + the cross-cut spline literature — confirms
"cross-cut partition" is the established term for line-arrangement
partitions); "degenerate hyperplane arrangement coincident activation
boundaries trained ReLU network concurrent hyperplanes" (→ Grigsby–
Lindsey, GLR, Masden, Elbrächter/Petersen — no trained-net concurrence
census exists); "quantized lattice-valued weights neural network
linear regions degeneracy grid" (→ Haase–Hertrich–Loho, Jakub–Nica);
"Depth Degeneracy Vanishing Angles" (→ JMLR 2024); "integral ReLU
lattice lower bounds Hertrich" (→ arXiv:2302.12553).

Programme-internal sources used (read-only): H019 record (claims,
dated layers, scan-grade section); H006 record l.72–314 (the
first-hand Kahlert–Chua verdict + ERL M89/32 Def. 8 note — the
programme's own prior verification, which this audit confirmed
independently from the same primary PDF); H008 record l.310–429 (the
CK/sheaf domain laws, the udeep witness, the "δ = #lines − 2" citation
l.395–396); sources.md l.24–279 (S-01..S-12, [C-22]/[C-24]/[C-28]/
[C-29]–[C-31], [GL-22]/[GLR-23], scan log); GOAL.md §29 (the mandate).

Honesty statement: every ANTICIPATED verdict above rests on text read
first-hand this session (ERL M89/32 full text; Fu and Das full HTML
bodies) or on the programme's own first-hand verification records
(H006 for the same Kahlert–Chua documents). Items labeled
[BIB-LEVEL] were NOT read at body level and are used only as
adjacency context, never as the sole basis of a verdict.

Status: COMPLETE (pending orchestrator adjudication; PROVISIONAL per
§28 two-hands).

---

## ORCHESTRATOR ADJUDICATION — 2026-11-22 (early hours): ACCEPT (verified first-hand at every decisive locator)

I fetched and pdftotext'd the primary PDF myself (the same URL;
extraction retained at the session temp) and verified the
load-bearing passages verbatim against the worker's citations:

- **Def. 8** (extracted text l.589): "The degeneracy δⱼ of a direct
  intersection P is the number of boundaries Sₗ containing P as
  subsets, minus two" — exactly H019's δ = k − 2. VERIFIED.
- **Theorem 1** (l.625 ff): "All continuous PWL functions can be
  represented in the form F(x) = b + Bx + Σrᵢ(x) + Σⱼ Σₖ gⱼ^(k)(x)"
  — affine ⊕ per-boundary hinge terms ⊕ per-node localized
  generators. VERIFIED.
- **l.661**: "Moreover, (20) contains no redundant parameters." —
  the minimality claim, VERIFIED verbatim.
- **l.670 ff**: "the first three terms on the right-hand side are
  identical to (1) … the final expression contains a summation over
  all nodes and over all boundaries making these intersections
  degenerate. Thus, non-degenerate P yield no contribution and a
  setup where all δ = 0 gives us back the old canonical
  representation." — the structural isomorphism to H019's
  affine ⊕ hinges ⊕ flat-star form, VERIFIED.
- **l.1066**: "These 2x2 linear equations can be solved uniquely…"
  and **l.1135**: "Since all associated equations have unique
  solutions…" — the constructive unique-coefficient algorithm
  (§4 Steps), including the same 2×2 jump-difference system shape
  as the H019 witness derivations. VERIFIED.
- **l.1458**: "To sum up, any continuous PWL function in Rⁿ is
  uniquely characterized…" — the any-dimension scope. VERIFIED.

The verdicts follow from the source. Additional adjudication
notes:

1. **The λ98 scan-grade novelty verdict for H019 was WRONG** — the
   record's earlier description of Kahlert–Chua's complete form
   ("stores per-section jump tables") is inaccurate, as the worker
   found and I confirm; the correct reading of their final form
   makes C-L1/L2, C-BOX-LOCALITY (corollary-grade), and
   C-WITNESS-EXACTNESS (as mathematics) ANTICIPATED. The §29 gate
   worked exactly as designed: the scan-grade promotion carried an
   explicit re-audit debt, and the re-audit — verified against the
   primary source by both the worker and the orchestrator —
   collects it. This also RESOLVES the standing tension with H006's
   own 2026-11-20 object-level verdict ("the core object is KNOWN,
   Kahlert–Chua 1990"), which extends verbatim to H019's
   mathematical object.
2. **A second defect in MY staged prompt, caught by the worker:**
   the prompt's "Oote/Bolt van?" author name was a garbled
   rendering (most likely of the real PWL circuit author van
   Bokhoven). The worker handled it correctly: four failed searches
   recorded, school coverage completed via the genuine anchors
   (Chua–Kang 1977, Kang–Chua 1978, Chua–Deng 1988, Kahlert–Chua
   1989/90, Julián 2003, Tarela–Martinez 1999). Recorded per §28
   rule 8.
3. **C-CENSUS survives as the only registrable claim** (novel at
   measurement level, provisional, exp-042-gated, universe base
   rate still owed, credit lines as listed in the report's
   recommendation §4). L3 (canonical generator choice) is confirmed
   as the one open mathematical item, now anchored by two published
   non-canonicity witnesses (Ovchinnikov; Fu's complementary-
   subspace choice) plus Kahlert–Chua's nested-abs parametrization
   as the classical alternative.

**VERDICT: ACCEPT in full.** The H019 record's demotion/
repositioning layer follows (dated, no retro-edits); the
development recommendation is adopted: no FINDING from
C-L1/L2 / C-BOX-LOCALITY / C-WITNESS; the exp-042 cross-prediction
(anchored to Grigsby–Lindsey transversality + a computed base
rate) is the one candidate FINDING in the H019 package, and it
remains seed-grade and DESCRIPTIVE until that landing.
