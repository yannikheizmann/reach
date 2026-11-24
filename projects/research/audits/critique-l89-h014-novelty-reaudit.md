# λ89 — §29 FIRST-HAND NOVELTY RE-AUDIT: H014 (exact moment fingerprint)

Date: 2026-11-21. Auditor: λ89 (unit 109), non-compute audit lane
(reading/verification/literature only; no census runs).

Object under audit: the H014 record (hypotheses/
H014-exact-moment-fingerprint.md, ANSWER-AT-SCOPE, exp-050 FINAL,
λ86 ACCEPT/D016) and its candidate FINDING-level claim:

> "On this frozen 28-net [2,2,2,1] rational cohort, a single exact
> rational per net (the zeroth moment ∫_B f) is a complete cross-net
> distinction instrument, at 11–36× storage advantage over the
> incumbent exact region representation (pinned-encoding comparison)."

plus the instrument-level statement:

> "exact rational moment sequences are a canonical, cell-free
> separating fingerprint for PWL nets on a certified box."

All citations below were read FIRST-HAND (arXiv abstract pages,
ACL Anthology, or direct PDF/HTML passages fetched during this
audit; not search-result summaries alone — where a search tool
returned extended passages from a primary PDF, that is noted).

## Verdict table (FINAL)

| Question | Answer |
|---|---|
| (a) Does any examined work anticipate/subsume the scoped claim? | **NO.** No examined work computes moments of the net function itself (∫_B x^α f dx over a certified box, exact rational) as a canonical separating fingerprint for nets, nor reports any separation/storage question of this form. The classical *shape*-moment-fingerprint idea (Hu/Taubin–Cooper) anticipates the *genre* (moments as compact fingerprints of geometric objects), not the object or the use. |
| (b) Most nearly-anticipating work + exact gap | Two co-nearest: (1) **Zhang & Bölcskei, arXiv:2602.00266** — complete exact characterization of ReLU-net functional equivalence on the unit cube with a canonical substitution-graph normal form (the "canonical identity instrument" concept, occupied) — GAP: structural/symbolic complete normal form, not a moment projection; requires an extraction step (not cell-free); no finite-order cheap-filter reading; no storage/byte comparison. (2) **Kuang & Lin, arXiv:2601.22307** — exact closed-form moment computation through nets (the "exact moments of PL nets" genre, occupied) — GAP: moments of the *output distribution under Gaussian input noise* for uncertainty propagation; never moments of the fixed function as a fingerprint; no separation, canonicality, or storage questions. |
| (c) Required honest FINDING wording | See Part 4(c): classical-foundation attribution (Hausdorff/Weierstrass determinacy; classical exact polytope integration; moment-invariant fingerprints in pattern recognition), occupied-genre citations (Network Moments 2006.11776; Kuang & Lin 2601.22307; Zhang–Bölcskei 2602.00266), and scope flags (cohort fact not theorem; pinned FING convention; one-sided finite-order filter; box-relative canonicality; no compute leg). |
| (d) Citation slips in the record's scan | **One cosmetic catch (CATCH-1)**; zero substantive slips. The record's own earlier "Li & Malik" error was already self-corrected by the dated SCAN-AMENDMENT — re-verified here as ACCURATE. |

## Part 1 — First-hand re-verification of the existing §29 scan citations

Every citation in the H014 §29 scan (worker-grade layer), the dated
SCAN-AMENDMENT, and the wave-2 file's §W2-B scan was fetched and
read first-hand.

**P1.1 — Li, Swersky & Zemel, "Generative Moment Matching Networks",
arXiv:1502.02761** (fetched abstract page). EXISTS; authors Yujia Li,
Kevin Swersky, Richard Zemel; submitted 10 Feb 2015. Content as
claimed: MMD-based training of generative networks — "matching all
orders of statistics between a dataset and samples from the model,"
trained by backpropagation. Loss-side, sample-based, approximate.
The scan's characterization ("approximate, loss-side; never an exact
canonical encoding of a fixed function") is ACCURATE. Note: the wave-2
file (§W2-B, line "Generative Moment Matching Networks (Li & Malik,
ICML 2015, proceedings.mlr.press/v37/li15.pdf)") pairs the correct URL
with WRONG authors ("Li & Malik"); the H014 record's dated SCAN-AMENDMENT
already caught and fixed this ("Li, Swersky & Zemel, arXiv:1502.02761").
Re-verified: the amendment is correct. The URL v37/li15 is indeed the
GMMN ICML 2015 paper by Li, Swersky, Zemel. **Already-discharged catch;
amendment accurate.**

**P1.2 — Salimans et al., arXiv:2406.04103** (fetched abstract page).
EXISTS: actual title "**Multistep Distillation of Diffusion Models via
Moment Matching**", authors Salimans, Mensink, Heek, Hoogeboom
(submitted 6 Jun 2024). The wave-2 file calls it "Moment Matching
Distillation (Salimans et al.)" — a shortened/paraphrased title.
The substantive claim ("moment matching... for training/distillation;
never an exact canonical encoding of a fixed function") is ACCURATE
first-hand: the paper distills many-step diffusion models into few-step
ones "by matching conditional expectations of the clean data given noisy
data," explicitly interpreted "in terms of moment matching."
**CATCH-1 (cosmetic): wrong short title.** No content slip.

**P1.3 — Kohn, Shapiro & Sturmfels, "Moment Varieties of Measures on
Polytopes", arXiv:1807.10258** (fetched abstract page, v3). EXISTS.
Content as claimed first-hand: "the uniform probability measure on a
convex polytope induces piecewise polynomial densities on its
projections... the moments of these measures are rational functions in
the vertex coordinates"; the paper studies prime ideals of projective
"moment varieties." Object = measures on polytopes; no function
fingerprint use, no nets, no storage questions. Scan's delta
("measures, not function-integral fingerprints") ACCURATE.

**P1.4 — Cristi, Russo & Zhang, "Moment Ambiguity and the Limits of
Robust Stochastic Optimization", arXiv:2609.31090** (fetched abstract
page, v3, revised 21 Oct 2026). EXISTS. Content as claimed first-hand:
"families of distinct distributions sharing all moments yet inducing
radically different optimal decisions" — impossibility results for
decision problems under exact moment knowledge. Scan's delta
("decision-theoretic limits; no representation use") ACCURATE.
Relevant honesty note for the H014 claim: this line is the
measure-side reminder that moment sequences do not determine
arbitrary distributions; H014's determinacy rests instead on the
classical compact-support/continuous-density argument (polynomials
dense, f continuous ⇒ the FULL sequence determines f on B), which the
record already states. The 2609.31090 constructions do not transfer to
continuous signed densities of the form f·dx on a box.

**P1.5 — Alfadly, Bibi, Botero, Al-Subaihi & Ghanem, "Network Moments:
Extensions and Sparse-Smooth Attacks", arXiv:2006.11776** (fetched
abstract page). EXISTS (DBLP confirms the Al-Subaihi spelling). The
SCAN-AMENDMENT's delta re-verified FIRST-HAND: they "derive exact
analytic expressions for the first and second moments (mean and
variance) of a small piecewise linear (PL) network (Affine, ReLU,
Affine) subject to Gaussian input," generalizing Bibi et al.'s
second-moment expression, used to "construct sparse and smooth Gaussian
adversarial attacks." So: exact moments of the OUTPUT distribution
under input NOISE, for attack construction — NOT the deterministic
box-integral sequence ∫_B x^α f dx, not a fingerprint, no separation
or byte questions. **The amendment's delta claim is ACCURATE.**

**P1.6 — Kuang & Lin, "Exact Gaussian Moment Matching for Residual
Networks: a Second-Order Method", arXiv:2601.22307** (fetched abstract
page, v3, to appear NeurIPS 2026). EXISTS. The record's label ("the
moment line's continuation") verified: "propagating the mean and
covariance of a general multivariate Gaussian distribution through a
deep (residual) neural network using layer-by-layer moment matching,"
with exact moment matching for ReLU among other activations. Again:
moments of the output distribution under Gaussian input, for
uncertainty propagation and variational inference — not function
fingerprints. ACCURATE as a neighbor; examined as nearest work N2
below.

**P1.7 — Zhang & Bölcskei, "Complete Identification of Deep ReLU
Networks through Łukasiewicz Logic", arXiv:2602.00266** (fetched
abstract page, v2). EXISTS. The record's label ("exact ReLU-net
identity characterization neighbor") verified and — on first-hand
reading — this is a MORE important neighbor than the record's
one-line placement suggests (see N1 below). Two non-degenerate ReLU
networks "realize the same function on the unit cube if and only if
one is obtained from the other by finitely many applications of the
MV axioms" (integer weights) / divisible-MV (rational) / Riesz-MV
(real); a substitution-graph normal form "encodes the network
uniquely."

**P1.8 — Vivek, Ethayarajh, Yang & Kiela, "Anchor Points: Benchmarking
Models with Much Fewer Examples", EACL 2024** (fetched ACL Anthology
page incl. abstract). EXISTS, authors and content as described (small
evaluation subsets that "capture model behavior across the entire
dataset"). This citation belongs to the W2-C scan (H015), not H014's;
the duty brief's mention of it is a cross-reference, already
discharged separately. ACCURATE; not load-bearing for H014.

**P1.9 — Classical anchors in the record (Hausdorff moment problem;
path signatures).** Spot-verified first-hand via the signature primer
(arXiv:1603.03788, read during this audit): signatures are iterated
integrals of parametrized PATHS (Chen's identity; "signature of
piecewise linear path" via tensor exponentials) — the record's
statement "path signatures encode paths, not scalar fields" is
ACCURATE. The Hausdorff/Weierstrass determinacy anchor is classical
and correctly flagged as such by the record.

**Part-1 conclusion:** every citation in the H014 §29 scan and the
wave-2 §W2-B scan EXISTS and says what the scan claims, with one
cosmetic title paraphrase (CATCH-1) and one already-discharged author
error (self-corrected in the record). The worker scan's *deltas* all
survive first-hand reading. The scan's one substantive WEAKNESS
(inherited from the amendment, which partially fixed it): it
under-weights Zhang–Bölcskei 2602.00266, which occupies "canonical
exact identity instrument for ReLU nets on a box" at the structural
level, and it does not name the classical shape-moment-invariant
fingerprint literature (Hu/Taubin–Cooper), which is the true genre
ancestor of "moments as compact fingerprints." Both are handled in
Parts 2–4.

## Part 2 — ≥3 nearest works, examined first-hand

**N1. Zhang & Bölcskei — "Complete Identification of Deep ReLU
Networks through Łukasiewicz Logic" (arXiv:2602.00266, v2, Sep 2026).
[First-hand: full abstract page read.]** What it does: gives a
COMPLETE, exact characterization of when two (non-degenerate) ReLU
nets realize the same function on the unit cube — via a symbolic
calculus: an extraction algorithm turns a net into a substitution
graph whose formula has the net's input-output map as truth function;
equivalence/simplification becomes MV-logic derivation; a completeness
theorem makes interderivable = functionally equivalent; a construction
algorithm returns from graphs to networks. The substitution graph
"encodes the network uniquely" and induces "a new normal form for MV
logic." What it does NOT do: it does not propose a cheap finite
projection of the function as a distinguishing instrument (the normal
form is a full structural/symbolic object, not a scalar or short
vector); it is not cell-free (the extraction step is a structural
traversal of the net); it asks no storage/byte question and no
minimal-separating-order question; it is not moment-based. Distance:
NEAREST on the "canonical identity/distinction instrument for ReLU
nets on a box" half of the candidate claim — that CONCEPT (canonical,
complete, exact identity characterization of ReLU nets on a cube) is
occupied at the structural level. The moment instrument, the
cell-free property, and the storage comparison are the exact gap.
Any FINDING wording must cite this as the structural-identity
occupant.

**N2. Kuang & Lin — "Exact Gaussian Moment Matching for Residual
Networks" (arXiv:2601.22307, v3, NeurIPS 2026). [First-hand: full
abstract page read.]** What it does: derives EXACT closed-form
moment matching (mean and covariance propagation) for deep/residual
nets with ReLU, GeLU, probit, Heaviside, sine activations, used for
uncertainty propagation (variational Bayes nets, KL-vs-Monte-Carlo
improvements). What it does NOT do: the integrals are expectations
over a Gaussian input distribution of the net's OUTPUT (pushforward
moments), not ∫_B x^α f(x)dx of the function itself; there is no
fingerprint/canonical-encoding use, no separation question, no
per-cell box-integral structure, no byte accounting. Distance:
NEAREST on the "exact closed-form moments computed through piecewise
nets" genre — that GENRE is occupied; the object (function moments vs
output-distribution moments) and the use (fingerprint vs propagation)
are disjoint. Cite as occupied territory for exact-moment machinery.

**N3. Alfadly, Bibi, Botero, Al-Subaihi & Ghanem — "Network Moments"
(arXiv:2006.11776). [First-hand: full abstract page read.]** What it
does: exact analytic first/second moments of a small PL net under
Gaussian input, generalized from Bibi et al., used to build
sparse/smooth adversarial attacks; linearization studies for deeper
nets. What it does NOT do: everything N2 does not do, plus it is
explicitly small-scale (Affine-ReLU-Affine) and approximate for deep
nets. Distance: co-occupant with N2 of the exact-moments-of-PL-nets
genre; same object/use gap. The H014 record's SCAN-AMENDMENT delta is
confirmed first-hand.

**N4. Phuong & Lampert — "Functional vs. Parametric Equivalence of
ReLU Networks" (ICLR 2020; ISTA PDF read first-hand via extended
passages: Theorem 1, fold-set canonical representation).** What it
does: proves for non-increasing-width architectures that permutation
+ positive scaling are the ONLY function-preserving parameter
transformations, via a canonical representation of the fold set
(each piecewise hyperplane carries a unique layer superscript;
canonical representation "exists and is unique up to subscript
indexing"). What it does NOT do: no fingerprint object, no storage
comparison, no moment machinery; the object is parameter
identifiability from the function. Distance: moderate — it
establishes canonicality in the programme's own sense for a related
structure (fold sets), reinforcing that H014's fingerprint (a function
of the net's input-output map only, hence automatically invariant to
all parameter symmetries) answers a different question (distinction,
not identification).

**N5. The equivalence-verification line — VeryDiff (arXiv:2410.20207,
"Revisiting Differential Verification: Equivalence Verification with
Confidence") and geometric-path-equivalence verification
(arXiv:2112.06582). [First-hand: extended passages of both read.]**
What they do: verify ε-equivalence / Top-1 equivalence of two nets
over an input set via differential zonotope reachability (VeryDiff)
or by extending single-NN geometric path enumeration to multiple NNs;
2112.06582 proves ε-equivalence coNP-complete. What they do NOT do:
no integral/moment characterizations anywhere — all certificates are
pointwise-sup or path/cell-based (zonotope bounds, path enumeration,
Farkas-type per-cell witnesses). Distance: moderate-to-far on
mechanism; the neighborhood (a) probe confirms NO ONE in the
equivalence-checking literature uses moment/integral certificates.
This is the strongest negative evidence for the cell-free delta:
the incumbent equivalence instruments are all cell- or
supremum-based.

**N6. The exact-reachability line — Tran et al., "Star-Based
Reachability Analysis" (FM 2019) and the star-set FAOC 2021
extension. [First-hand: extended passages read, incl. the exact
stepReLU decomposition.]** What they do: exact (and approximate)
reachable-set computation for PWL nets by splitting polytope sets at
straddling neurons — complete, exact, cell-enumerative. What they do
NOT do: moments; fingerprints; storage. Distance: far on purpose,
but this is the neighborhood-(c) confirmation that "exact ∫f over
polytopes" per-cell machinery (the classical engine H014's exp-050
uses) is the standard verified-inference substrate — classical, not
a claimed contribution. The per-cell exact integration of
polynomial×affine over polytopes is classical (Lawrence-type signed
decompositions; Büeler–Enge–Fukuda exact volume; Lasserre's
integration-over-polytopes line) and must be attributed as such.

**N7. The model-fingerprinting/deduplication line — Unified Functional
Hashing (arXiv:2302.05433), REEF (arXiv:2410.14273), spectral
weight-level LLM fingerprinting (arXiv:2610.30626), and the
neural-similarity survey (arXiv:2305.06329). [First-hand: extended
passages of all four read.]** What they do: hash/compare models for
dedup, IP protection, reuse detection — UFH hashes floating-point
forward-pass outputs on a fixed canonical example subset (with fixed
seeding) to detect functionally equivalent candidates in AutoML
search; REEF and the spectral framework build similarity scores from
activations (CKA) or weight spectra. What they do NOT do: exact
guarantees (all float-empirical, collision-tolerant by design); none
uses exact rational arithmetic or integral characterizations; none
claims canonical weight-invariant COMPLETENESS for a function class;
none does byte-cost-of-fingerprint comparisons. Distance: nearest on
PURPOSE (distinguish/dedup models cheaply — the genre is occupied),
but the mechanism class (sample-based float hashes / CKA / spectra)
is disjoint from exact rational function moments, and the standard
(necessary-and-sufficient-in-the-limit, one-sided finite filter,
exact) is different. UFH is worth citing as the incumbent
empirical-grade counterpart: the H014 instrument is the exact,
canonical, provably-limit-complete analogue of what UFH does
empirically.

**N8. Classical genre ancestor — moment invariants in pattern
recognition (Taubin & Cooper, "Object Recognition Based on Moment
(or Algebraic) Invariants", chapter PDF read first-hand; the
Hu-moment lineage).** What it does: computes centered moments
∫ φ(x) μ(x) dx of a density/shape and constructs algebraic moment
invariants — "for each object to be recognized, a vector of moment
invariants is stored in a data base" — moments as COMPACT STORED
FINGERPRINTS of geometric objects, with the polynomial-pairing
integral M_φ = ∫ φ dμ identical in form to H014's M_f(α) = ∫_B x^α f.
What it does NOT do: objects are images/shapes (positive densities),
not parametric model families; moments are float-computed, not exact
rational; no separation-completeness theory, no per-net byte
accounting, no PWL-nets. Distance: the IDEA "store the moment vector
of an object as its canonical distinguishing fingerprint" is
CLASSICAL and must be attributed; the transfer to the net-function
object (signed density f·dx on a certified box, exact rational,
separating-cohort question, storage-vs-region-representation
comparison) is the delta. This is the honest framing: H014's
instrument is a genre transfer, not a new mathematical idea.

**N9. (Negative-evidence neighbor) Neural injectivity via finite
witnesses (NeurIPS 2023 slides read first-hand).** Contains the
proposition that for PWL ψ, the induced moment function on multisets
is not injective — i.e., "moments of PWL functions" appear in the
literature as NON-injective embeddings of multisets. Different
object (moments of data points under a learned map), but useful
one-line evidence that even the injectivity-negative side of the
moment literature has not touched the H014 use. Distance: far.

## Part 3 — Honest novelty position (three levels)

**(i) The classical mathematics — CLASSICAL, stated as such.**
(a) Moment determinacy: polynomials are dense (Weierstrass), f
continuous on compact B ⇒ the FULL moment sequence ∫_B x^α f dx
determines f — this is the Hausdorff-moment/measure-determinacy
corpus, classical; the record already labels it "must be stated as
such," and the first-hand verified 2609.31090 shows the measure-side
caveats that make the compact-support continuity argument the right
(and only) determinacy route here. (b) Exact integration over
piecewise-polytope structures: per-cell closed-form integration of
polynomials over polytopes (Lawrence sign decompositions,
Büeler–Enge–Fukuda, Lasserre) — classical; the star-set reachability
literature (N6) is the verified-inference packaging of the same
per-cell exactness. (c) Moments as stored compact fingerprints of
geometric objects (N8, Taubin–Cooper/Hu) — classical pattern
recognition. GOAL.md standard met only if all three are attributed.

**(ii) The instrument idea — SCOPED-NOVEL as a genre transfer, not as
new mathematics.** The specific statement — "the exact rational
moment sequence of the net FUNCTION itself (moments of the signed
density f·dx against the monomial basis on a CERTIFIED box),
computable per-cell in closed form, canonical (box-derived,
parameterization-free, invariant to every function-preserving weight
symmetry by construction), usable cell-free as a one-sided separating
filter, with a minimal-separating-order question and a byte-cost
comparison against exact region representations" — is NOT stated in
any work examined first-hand. The two occupied territories flank it:
the exact-moments-of-PL-nets genre (N2, N3) computes a different
integral (output moments under input noise) for different purposes;
the canonical-identity-instrument concept (N1) exists but
structurally, with extraction, without the cheap-projection/storage
reading. The shape-moment-fingerprint genre (N8) supplies the
conceptual template for a different object class. So: first-hand, the
instrument idea is unclaimed in this specific form — but its
honestest description is "the classical moment-fingerprint idea
transferred, with exact rational arithmetic, to a new object (PWL
net functions on a certified box), plus two genuinely new attendant
questions (minimal separating order on a cohort; fingerprint bytes
vs region bytes)." New use and new questions, not new machinery.
Verdict at instrument level: **scoped-novel (application-class
contribution); classical foundations must be named.**

**(iii) The cohort-level empirical fact — EXPERIMENT-SPECIFIC; no
literature needed.** M* = 0 (all 378 pairs separate at ∫_B f),
S_f = {(0,0)} for all 28 nets, b = 28/28 at 10.9×–36.2× (pinned FING
convention) is a fact about one frozen 28-net cohort under one
pinned byte convention. Plainly an empirical result; the only
literature duty is the incumbent comparison (region representation =
OpenBox-lineage exact extraction, KDD 2018, already repositioned per
GOAL §29 rule 18) and the honest caveat that zeroth-moment separation
is a cohort accident (a single scalar projection separating all pairs
is expected to be fragile with cohort growth, symmetries, or
adversarial pairs — two nets with equal ∫_B f collide by definition).
No work could "anticipate" a fact about this cohort; the novelty
question at this level is vacuous, and the claim must be worded so
that its content is the measured table, not a general phenomenon.

## Part 4 — Verdict for the orchestrator

**(a) Anticipation.** No examined work anticipates or subsumes the
candidate FINDING-level claim at its scoped wording. Nearest flanks:
Zhang–Bölcskei (structural canonical identity instrument, occupied;
moment/cell-free/storage reading absent), Kuang–Lin/Network-Moments
(exact closed-form moments through PL nets, occupied; different
integral, different purpose), Taubin–Cooper/Hu (moment fingerprints
of shapes, classical; different object).

**(b) Most nearly-anticipating work + gap.** Zhang & Bölcskei,
arXiv:2602.00266. Exact gap, in one sentence: they give the canonical
COMPLETELY-INFORMATIVE normal form (recovers all equivalent nets,
requires structural extraction, no cost accounting), whereas the
candidate claim is the complementary object — a deliberately
information-POOR canonical projection (a few exact rationals) that
suffices for separation on a cohort and undercuts the incumbent
representation in bytes, computable and checkable without any
arrangement/cell extraction. If a future reviewer reads 2602.00266
first, the H014 finding will read as the "cheap certificate"
complement to their "complete characterization" — which is the
correct and defensible positioning.

**(c) Required honest FINDING-level wording** (the claim must carry
all of the following):

1. Classical-foundation attribution: "determinacy of f on B by its
   full moment sequence is classical (Hausdorff moment problem /
   Weierstrass density); per-cell exact integration of PWL×monomial
   over polytopes is classical (signed-decomposition / exact
   polytope integration; the verified-inference star-set line
   packages the same per-cell exactness); moment vectors as stored
   compact fingerprints of geometric objects are classical in
   pattern recognition (Hu; Taubin–Cooper)."
2. Occupied-genre citations: "exact closed-form moment computation
   for piecewise nets is occupied territory, but for OUTPUT
   moments under Gaussian input noise (Network Moments,
   arXiv:2006.11776; Kuang & Lin, arXiv:2601.22307), not function
   moments as fingerprints; complete canonical identity
   characterization of ReLU nets on a cube is occupied at the
   structural level (Zhang & Bölcskei, arXiv:2602.00266); the
   incumbent exact region representation is OpenBox-lineage
   (Chu et al., KDD 2018); the empirical counterpart of cheap
   model distinction is sample-based functional hashing
   (UFH, arXiv:2302.05433) — none exact, none canonical, none
   moment-based."
3. Scope flags: "ONE frozen 28-net [2,2,2,1] rational cohort — no
   extrapolation; the 11–36× ratio is pinned-convention (FING)
   and convention-dependent (raw-B accounting also 28/28 per
   λ86); zeroth-moment separation is a COHORT FACT, not a
   theorem — no claim that ∫_B f separates nets in general (at
   any finite order the moment vector is strictly weaker than
   the function; the instrument is a one-sided filter whose
   completeness holds only in the infinite-sequence limit);
   canonicality is RELATIVE to the certified box; NO compute leg
   (moments do not evaluate f); the storage comparison is against
   the frozen region representation on this cohort only."
4. Suggested one-sentence FINDING form: "On the frozen 28-net
   [2,2,2,1] rational cohort, the single zeroth moment ∫_B f — an
   exact rational, computable per-cell by classical polytope
   integration — separates every one of the 378 net pairs, and its
   pinned encoding costs 10.9×–36.2× fewer bytes than the frozen
   exact region representation (28/28 nets); we claim novelty only
   for this scoped empirical fact together with the instrument
   concept (exact rational function moments as a canonical,
   cell-free, box-relative separating fingerprint for PWL nets,
   with the minimal-separating-order and fingerprint-byte
   questions), on classical foundations (Hausdorff determinacy;
   classical exact polytope integration; moment-invariant
   fingerprints) and beside occupied neighbors (output-moment
   line; Zhang–Bölcskei structural identification)."

**(d) Citation catches.**

- **CATCH-1 (cosmetic, in the wave-2 audit file
  audits/creative-wave2-2026-11-21.md §W2-B scan):** the line
  "Moment Matching Distillation (Salimans et al.,
  https://arxiv.org/abs/2406.04103)" gives a paraphrased short
  title. The actual paper (fetched first-hand) is "Multistep
  Distillation of Diffusion Models via Moment Matching" (Salimans,
  Mensink, Heek, Hoogeboom, 6 Jun 2024). The substantive content
  claim attached to the citation is accurate (moment matching as a
  distillation loss; never an exact canonical encoding of a fixed
  function). Cosmetic only; the H014 record itself cites the bare
  arXiv id without the wrong short title, so no record edit is
  required (and I do not edit files outside my remit).
- **Discharged (verified):** the worker scan's "Li & Malik ICML
  2015" author error was already caught by the record's dated
  SCAN-AMENDMENT; re-verified first-hand that the correct paper
  (arXiv:1502.02761, Li, Swersky, Zemel; ICML 2015 v37/li15) and
  the amendment's content are accurate. Also first-hand confirmed:
  the SCAN-AMENDMENT's Network Moments delta is accurate (Gaussian
  input noise, output moments, attack construction); the
  2601.22307 "continuation" and 2602.00266 "identity
  characterization neighbor" labels are accurate.
- **Scan-structure weakness (not a citation slip):** the record's
  scan under-cites two things any FINDING-level claim must add:
  the classical shape-moment-fingerprint genre ancestor (Taubin–
  Cooper/Hu) and the structural-identity occupant Zhang–Bölcskei
  (present in the amendment only as a one-line "to be stood on at
  prereg time" — it must be promoted to a named nearest neighbor).
  Both are incorporated in the Part 4(c) wording.

**Bottom line for the orchestrator:** the candidate FINDING-level
claim is publishable under this programme's standards at exactly the
scoped wording of Part 4(c) — verdict **scoped-novel** (classical
machinery, new object/use/questions, cohort-fact empirics), with
zero substantive citation slips in the record (one cosmetic catch in
the wave-2 file), and the §29 first-hand re-audit obligation for
H014 is hereby DISCHARGED by this report.

— λ89, 2026-11-21. COMPLETE.
