# CREATIVE SCOUT REPORT — Embryonic Research Candidates from Cross-Discipline Steals
**Filed 2026-11-21 (creative-scout subagent). PROVISIONAL — worker-produced;
promotion decisions, numbering, and registration reserved to the orchestrator.
Scan evidence via websearch (queries listed per candidate); no compute run, no
git, no record promotion by this worker. Small-n honesty: verdicts
conservative; two families were allowed to die at the scan stage and their
deaths are recorded below.**

**Method (GOAL §4 cross-discipline steal + §29 scan).** The programme's
central obstruction — exact sparse structured representations of PWL
functions fail generically, succeed only in a degeneracy pocket, with
per-instance exact-rational LP-dual (Farkas) certificates over restricted
dictionaries — was translated into each candidate discipline's native terms,
that discipline's solution machinery was stolen, and a claim-phrased novelty
scan was run per candidate (1–3 websearches each, phrased from the CLAIM, not
from project names).

**Forbidden-territory compliance check (explicit).** No candidate duplicates:
H001 (decision diagrams), H002 (probe surrogates), H003 (statistical skeleton
ID), H004 (certified-error distillation), H005/H007/H010 (entropy/AIT of
types), H006 (jump sheaves), H008/H009/H011 (learnability/training),
H012 (identification queries), F-CDL, F-CMW, F-BENCH, the F-G lane, the F-H
lane, or the tropical-type-key lane (F-B/F-C, E3, scout frontier 5).

**Families considered and rejected BEFORE scanning (recorded for honesty):**
1. *Compressed-sensing null-space/NSP over rational dictionaries.* Rejected
   at inception: our F-C machinery (hinge-product dictionaries + exact LP +
   per-instance dual certificates + sparsity thresholds) already IS the exact
   arithmetic analog of CS; a per-instance NSP re-dress would be a re-languaging
   of exp-037's certified non-spanning results, not a new family.
2. *Tropical geometry outside the type-key lane.* Rejected at inception: three
   occupied lanes surround it (F-B type keys, F-C hinge/tropical atoms, E3
   normal forms + scout frontier 5 = Tran–Wang R² closure). Any tropical
   candidate would have to fight on already-claimed ground.
3. *Metric-entropy of the pocket as a function class (Kolmogorov–Tikhomirov).*
   Rejected at inception: too close in spirit to H005 (ε-entropy frames were
   its recorded anchors) and H010; the delta would be a currency relabeling.

---

## SCOUT CANDIDATE 1 (CE-A working label) — Proof Complexity of Non-Representability: Feasible Interpolation for Dictionary-Membership Refutations

### (a) The obstruction in the discipline's native terms
Proof complexity studies the SIZE of certificates of unsatisfiability. Our
per-instance non-representability facts ("f ∉ span(V_K) over the exact cell
constraints, K ≤ 2") are, natively, refutations of linear infeasibility
problems — a single Farkas vector is a one-line cutting-plane refutation.
The generic-vs-pocket dichotomy becomes: for WHICH instances do small
refutations exist, and what does a small refutation *interpolate*? Key native
observation: realizability is MONOTONE in the dictionary (adding atoms never
destroys representability), so a refutation of "f ∈ span(V₁ ∪ V₂) given
f ∉ span(V₂)" is exactly a monotone disjointness pair — the structural
precondition under which feasible-interpolation theory applies verbatim.

### (b) The stolen solution
Steal Pudlák's feasible interpolation for cutting planes (extended to the REAL
setting by Filmus–Hrubeš–Lauria via monotone real circuits): a short CP
refutation of a monotone disjointness pair A(x,y) ∧ B(x,z) yields a small
MONOTONE REAL CIRCUIT computing the interpolant separating the two sides.
Applied here: from our dual certificates one can in principle extract a
monotone real circuit separating "functions in the K≤2 pocket" from "generic
functions" — and interpolation theory then PREDICTS that near the pocket
boundary the refutation structure should degenerate (the interpolant collapses
exactly where the pocket sits). The degeneracy pocket becomes a *predictable*
regime of certificate-size collapse rather than an empirical accident.

### (c) Precise claim sketch + currency
Claim: the per-instance refutation complexity (dual-certificate support
weight, coefficient bit-length, and extracted interpolant size) of
non-representability over net-geometry dictionaries is a measurable,
stratified quantity — flat and structureless for generic instances, and
collapsed/degenerate for instances near the pocket boundary. Currency:
**certificate bits and interpolant size** (a verification-cost and
explanation-length currency), explicitly NOT exactness — the exactness is
already banked in F-C; this candidate measures the *price* of the yes/no
facts. Honest trade-off to accept up front: the certificate certifies
non-membership in a STATED dictionary only (same scoping as F-C).

### (d) Novelty scan (§29)
Queries run (claim-phrased): "cutting planes proof complexity lower bounds
refutation size piecewise linear feasibility"; "feasible interpolation
monotone circuit extraction from cutting plane proofs LP duality"; "proof
complexity certificate neural network verification cutting planes refutation".
Nearest published works:
1. Pudlák, *Lower Bounds for Resolution and Cutting Plane Proofs and Monotone
   Circuits* (J. Symbolic Logic 1997; STOC'95 companion Bonet–Pitassi–Raz,
   DOI 10.1145/225058.225275) — the interpolation technique and exponential
   CP lower bounds via monotone (real) circuits. **Method stolen here.**
2. Filmus–Hrubeš–Lauria, *Semantic versus Syntactic Cutting Planes*
   (STACS 2016, LIPIcs 35; ECCC TR13-128) — interpolation for CP extended to
   monotone REAL circuits and semantic inference; the real-arithmetic version
   we need.
3. Isac–Katz–Mazzola–Pulina–Tacchella et al., *Neural Network Verification
   with Proof Production* (CAV/TACAS 2022, TU Wien thesis 2022) — Farkas-based
   UNSAT proof trees for DNN SAFETY queries.
4. *Proof-Carrying Verification for ReLU Networks via Rational Certificates*
   (arXiv:2512.24339, Jan 2026) — Farkas + entailment certificates over ℚ for
   PWL constraints, **including a theorem that infeasibility certificates
   admit sparse representatives depending only on dimension** — this
   anticipates the certificate-sparsity MECHANISM for verification queries.
5. *Proof Minimization in Neural Network Verification* (arXiv:2511.08198,
   Nov 2025) — measures and reduces proof size/checking time for DNN
   verification proofs.
Exact delta: (i) all of 3–5 certify SAFETY/refutation of verification
queries; nobody applies proof-complexity or interpolation theory to
REPRESENTATION-dictionary membership (non-representability) — our F-C dual
certificates are refutations of a different formula family; (ii) nobody
extracts or measures interpolants, or connects certificate degeneration to a
degeneracy pocket; (iii) the monotone-real-circuit interpolation framework
(1–2) has never been pointed at net-geometry dictionaries, where the
monotonicity precondition holds NATURALLY. Anticipation risk flagged: item
4's sparsity theorem shows the field is already measuring certificate size
for PWL objects.
**Verdict: scoped-novel** — the machinery is classical and the
certificate-size-measurement idea exists for safety proofs; the
non-representability application, the monotone-dictionary fit, and the
pocket-collapse prediction are unclaimed.

### (e) Cheapest falsifiable probe (seconds–minutes, CPU)
Pure re-analysis of banked artifacts: take the 25 existing K≤2 Farkas
certificates (exp-037 + exp-028 census). For each, compute (i) dual support
weight, (ii) rational coefficient bit-length, (iii) a per-cell decomposition
(restricted-atom duals) and its weight profile. Test the stratification
prediction: certificate weight/bit-profile should NOT be uniform across
instances, and near-pocket instances (the 3 former stragglers' neighborhood,
collapsed-net cohort) should show measurably distinct certificate structure.
**Falsifier (success = falsifier fires): all 25 duals are full-support with
uniform bit-length and no per-cell structure — then certificate complexity
is flat at our scale, the measurable claim is dead, and only the theory note
survives.** Seconds to minutes; reuses stored duals; exact arithmetic only.

### (f) Adversarial dead-end reason
At FIXED dictionary size, LP duality guarantees a polynomial-size Farkas
certificate for EVERY infeasible instance — so no size-separation theorem can
even in principle exist at census scale; interpolation theory bites only on
GROWING formula families, and our dictionaries do not grow (K ≤ 2, fixed
vocab). Worst case: the whole program degenerates into LP bit-complexity
accounting (an exercise, not a theory), while arXiv:2512.24339 already owns
the "sparse rational certificates for PWL" headline in the adjacent
verification venue.

---

## SCOUT CANDIDATE 2 (CE-B working label) — Architecture-Constrained Matroid Realizability: Final Polynomials for Wall-Arrangement Chirotopes

### (a) The obstruction in the discipline's native terms
Matroid theory's native version of our dichotomy: a combinatorial type
(chirotope) may fail to be REALIZABLE over ℚ/ℝ even when it is combinatorially
consistent — non-realizability holds generically in type space, succeeds
(realizes) only in structured pockets — and, decisively for us, non-realizability
admits polynomial-size ALGEBRAIC certificates (final polynomials in the bracket
ring). Translate: our wall arrangement's combinatorial type is chirotope data
(signs of determinants of exact rational line coordinates); the question
"which arrangement types can a [w,·,·] ReLU architecture produce at all?" is
a constrained-realizability question — the realization space must intersect
the image of the polynomial parameter map. The architecture is the degeneracy
condition; the pocket = the thin, non-generic slice of stretchable type space
that the architecture's parameter image can hit.

### (b) The stolen solution
Steal the Bokowski–Stursfels–Dress–Wenzel–Richter-Gebert **final polynomial**
method (bracket-ring certificates: a polynomial in the ideal of dependent
brackets lying in the semigroup of basis brackets proves non-realizability;
biquadratic final polynomials are found by an LP; the slack-realization-space
variant certifies via a single (d+2)-minor of the symbolic slack matrix).
These are exactly two-sided, per-instance, exact-arithmetic certificates of
the same species as our Farkas duals — but for COMBINATORIAL TYPES rather
than functions. The certified object becomes: "type T is (not) realizable by
any net of the stated architecture," witnessed by exact rational parameters
(yes-side) or a final-polynomial-style certificate (no-side).

### (c) Precise claim sketch + currency
Claim: the set of rank-3 chirotopes realized by the canonical wall
arrangements of a fixed small architecture class is a STRICT subset of the
stretchable types already at census-relevant element counts — and the
membership/non-membership per type is certifiable in exact arithmetic
(witness vs. final-polynomial obstruction). Measurable: the ratio
N_net-types / N_stretchable-types at matched wall count W across the frozen
ensembles; certificate bits for the first exhibited non-members. Currency:
**certificate bits + confidence** (type-level statements are coarser than
function identity — accepted trade-off, stated up front).

### (d) Novelty scan (§29)
Queries run: "final polynomial certificate matroid non-realizability line
arrangement bracket ring"; "oriented matroid line arrangement realizability
neural network linear regions".
Nearest published works:
1. Bokowski–Sturmfels, *Nonrealizability proofs in computational geometry*
   (Discrete Comput. Geom. 1990, DOI 10.1007/bf02187794) — introduces final
   polynomials; Theorem 6.5: non-realizability ⟺ rational-coefficient final
   polynomial. **Mechanism stolen here.**
2. *Every non-Euclidean oriented matroid admits a biquadratic final
   polynomial* (arXiv:math/0510500; Discrete Comput. Geom. 2009 extension) —
   the LP-findable subclass of certificates; also Finsenau/Schewe small-OM
   enumeration (arXiv:1204.0645) proving every non-realizable OM on ≤9-ish
   elements admits a biquadratic final polynomial.
3. *The slack realization space of a matroid* (Algebraic Combinatorics 2(4)
   2019, arXiv:1804.05264) — modern slack-ideal non-realizability
   certificates (single-minor checks).
4. Brandenburg et al., *The Real Tropical Geometry of Neural Networks for
   Binary Classification* — uses realizable oriented matroids (covectors of
   hyperplane arrangements) to subdivide NN PARAMETER space; does not ask
   which types are architecture-reachable, and certifies nothing per type.
5. *Oriented Matroids and Combinatorial Neural Codes* (arXiv:2002.03542) —
   representable OMs ↔ realizable convex neural CODES (place fields); closest
   conceptual neighbor connecting OM realizability to neural structures, but
   different object (codes, not ReLU region complexes) and no certificates.
6. Masden, *Algorithmic Determination of the Combinatorial Structure of
   Linear Regions* (SIAGA 2025) — computes region combinatorics numerically
   with no matroid framing and no realizability question.
Exact delta: final-polynomial certificates exist (1–3) for realizability of
types by ARBITRARY point/line configurations; nobody has asked, for ReLU
architectures, the constrained question "which arrangement types can this
architecture class realize," let alone certified non-membership per type. The
architecture-as-degeneracy-condition (the parameter-image constraint) is the
unclaimed translation of our pocket obstruction.
**Verdict: scoped-novel** — machinery fully classical and waiting; the
neural-side question unclaimed but conceptually simple enough that the
strictness theorem may be small — hence scoped, pending the cheap probe.

### (e) Cheapest falsifiable probe (seconds–minutes, CPU)
Counting probe on banked exact data: for every net in the frozen 10k ensemble
+ 28-net census, compute the chirotope of its wall arrangement from the
already-exact rational wall-line coordinates (signs of 3×3 determinants);
dedupe by isomorphism; obtain N_net(W). Compare with the published counts of
simple stretchable arrangements on the same element counts (known for small W
via pseudoline/OM enumeration tables). **Falsifier (success = falsifier
fires): at every observed W, N_net(W) equals (or trivially tracks) the
stretchable count — i.e., small architectures already realize every small
stretchable type (corner walls can mimic arbitrary lines) — killing strictness
at the scale where we could ever measure it.** The complementary
resurrection bar: a single exhibited stretchable type with a slack-final-
polynomial-style certificate of architecture-non-realizability. Reuses exact
machinery verbatim; minutes.

### (f) Adversarial dead-end reason
The chirotope is strictly COARSER than the struct_key we already canonically
store: two functionally distinct nets can share a matroid type, so the
certified type statement adds no storage, interpretability, or query value —
at best a clean theorem that nobody outside the programme needs. And the
strictness itself may be a one-line observation ("W lines in general position
plus corner coincidences — trivially characterized"), publishable nowhere as
a standalone result.

---

## SCOUT CANDIDATE 3 (CE-C working label) — Finite-Field Census: Freivalds-Style Probabilistic Verification of Canonical Arrangement Keys

### (a) The obstruction in the discipline's native terms
Our machinery's cost currency is exact-rational arithmetic; the obstruction's
certificates live over ℚ. In randomized-algebra terms, every identity we
check (arrangement key equality, cell-key equality, certificate verification)
is a polynomial identity with bounded-bit integer/rational data — and
polynomial identities are verifiable PROBABILISTICALLY by evaluation at
random points, or by balanced-residue arithmetic mod random primes. The pocket
translation: degenerate instances are exactly those with near-zero
intermediate integers (tiny determinants at near-parallel walls) — the data
where wraparound risk concentrates. Generically, mod-p agreement is safe; in
the degeneracy pocket, the probabilistic instrument is least trustworthy — a
built-in adversarial structure that any claim must handle honestly.

### (b) The stolen solution
Steal Freivalds' randomized matrix-product verification + Rabin fingerprinting
+ Schwartz–Zippel polynomial identity testing, in the balanced-residue 𝔽_p
form: compute the canonical struct_key (and all orientation tests it is built
from) with sign recovery via balanced residues mod a random 31/62-bit prime;
the wraparound-error model predicts disagreement probability ≈ (overflow
budget)/p; multi-prime agreement drives the census and the two-hands λ-check
at confidence 1−δ with exact-rational escalation ONLY on disagreement. The
exact protocol stays as arbiter; the mod-p pass is a cheap third hand.

### (c) Precise claim sketch + currency
Claim: on the frozen cohorts, mod-p struct_keys agree with the exact frozen
keys with disagreement rates matching the wraparound model P ≈ B/p (B =
intermediate bit budget), at a measured speedup factor S ≥ 10× over the
Fraction pipeline; per-instance confidence 1−δ is then EXPLICIT and
model-checked rather than assumed. Currency: **confidence 1−δ + measured
verification-cost ratio** — never exactness (exactness remains one escalation
away). Honest scope: this serves the same open COST leg as F-BENCH but
measures verification/computation cost of the census itself, not
representation storage/query cost — if F-BENCH registers first, this
degrades to an instrumentation sub-result of it (stated now, not later).

### (d) Novelty scan (§29)
Queries run: "randomized probabilistic verification rational arithmetic finite
field random prime collision Freivalds"; "verifying piecewise linear region
structure modulo prime probabilistic identity test line arrangement".
Nearest published works:
1. Freivalds, *Probabilistic Machines* / matrix-product verification (1977;
   standard treatment in Motwani–Raghavan and J. Thaler's fingerprinting
   lecture notes, people.cs.georgetown.edu/jthaler/fingerprinting.pdf) — the
   verification paradigm. **Mechanism stolen here.**
2. Rabin fingerprinting; survey *Michael Rabin's fingerprints across the
   theory of computation* (arXiv:2610.27314, 2026) — random evaluation as
   verification, the entire lineage.
3. Schwartz, *Fast probabilistic algorithms for verification of polynomial
   identities* (JACM 1980) + Zippel (1979) — the exact probability bound our
   wraparound model instantiates for bounded-integer data.
4. Bunel et al., *A Unified View of Piecewise Linear Neural Network
   Verification* (NeurIPS 2018; JMLR B&B 2020) — the exact-verification
   neighbors: nobody in this line randomizes the REGION-STRUCTURE
   computation; randomized checks there are over solution hypotheses, not
   arrangement keys.
Exact delta: the technique is textbook (a weakness — reviewers may call it
"Freivalds for your script"); the unclaimed part is the OBJECT — probabilistic
finite-field verification of canonical piecewise-structure keys (arrangement
identity data) with an explicit wraparound model tied to degeneracy, and a
confidence-exactness escalation protocol layered on a two-hands exact
programme. No hit in 12 queries touched arrangement/region-structure
computation mod p.
**Verdict: scoped-novel** (application unoccupied, mechanism classical —
novelty is in the instrument and its degeneracy-aware confidence model, not
the math).

### (e) Cheapest falsifiable probe (seconds–minutes, CPU)
Recompute the frozen 28-net cohort's struct_keys mod a handful of random
31-bit primes (balanced residues, sign recovery); compare against the frozen
exact keys; measure (i) disagreement rate vs the B/p model prediction,
(ii) wall-clock speedup vs the Fraction pipeline. **Falsifier (success =
falsifier fires) if EITHER the disagreement rate exceeds the model
(correlated cancellations inflate wraparound — the confidence calculus is
unsound) OR measured speedup < ~10× (Fraction overhead was never the real
bottleneck) — either way the instrument is dead on arrival.** Seconds-scale;
reuses the frozen keys as ground truth; no new census needed.

### (f) Adversarial dead-end reason
The instrument fails exactly where the programme lives: near-degenerate walls
(pocket-boundary instances) have small determinants whose numerator/denominator
bits overflow residues first — so the probabilistic fast path is least
reliable precisely on the degeneracy-pocket instances our certificates
cherish, and the honest deployment is a two-tier system whose slow tier
handles all scientifically interesting cases. Add the in-house grid-trap
history (1/16 grids passing provably-false candidates): cheap arithmetic has
already bitten this programme once; a systematic fast path is a
culture-level regression risk for a two-hands exact programme, and the
absolute stakes are small (hours → minutes) — plausibly an engineering note,
not a research result.

---

## SCOUT CANDIDATE 4 (CE-D working label) — Exact Tensor-Network Rank of Grid-Restricted Net Functions — **DIED AT SCAN STAGE**

Recorded death; the family was carried through a full §29 scan before
being killed.

### (a) Translation
Tensor-network native terms: restrict f to an N×N rational grid → a 2-D
tensor; sparse exact alternative representation ⟺ low exact tensor-train
(TT) rank; pocket ⟺ the hypothesis that pocket functions have anomalously
low rank; certificates: an exact nonzero (r+1)-minor determinant certifies
rank > r (per-instance, exact-rational, seconds — a stolen rank-certificate
species from exact linear algebra, applied to QTT/TT formats after
Oseledets).

### (b) Stolen solution
Oseledets TT (SIAM J. Sci. Comput. 2011) + quantized TT (QTT) of function
samples, with exact-rational matricization ranks in place of floating SVD.

### (c) Claim sketch (before death)
Exact TT/QTT rank profiles of trained-net grid tensors stratify by pocket
membership; rank certified by exact minors; storage currency = certified
bond ranks.

### (d) Novelty scan (§29) — queries run: "tensor train decomposition piecewise linear function exact rank grid samples"; "quantized tensor train rank explicit bounds piecewise constant sign function samples"; "tensor network representation expressiveness compared to ReLU neural networks function class". Nearest works:
1. Oseledets, *Tensor-Train Decomposition* (SIAM J. Sci. Comput. 33(2),
   2011) — the format.
2. Marcati–Schwab–Cho, tensor rank bounds for point singularities
   (Springer SISC 2022, DOI 10.1007/s10444-022-09925-7; ETH research
   collection 2022, "tensor ranks bounded polylogarithmically") — PWL/singular
   function classes ALREADY have polylog QTT rank bounds.
3. Kazeev–Khoromskij-line explicit QTT representations for structured
   matrices/functions (e.g., arXiv:2205.04335 for circulant inverses; the
   tensornetwork.org QTT-of-functions canon); plus
   *Compressed Sensing with QTTs* (arXiv:2609.36506, 2026) — the active line.
4. Sharir et al., *Neural tensor contractions and the expressive power of
   deep neural quantum states* (PRB 2022, arXiv:2103.10293) — TN↔NN mappings
   at the WEIGHT level, not function-grid level.
Cause of death: (i) the pocket-stratification hypothesis is plausibly
CONTRADICTED — polylog QTT-rank bounds for singularity classes cover ALL PWL
functions, pocket or not, so no separation can exist at the approximation
level; (ii) at the exact level, unfolding rank of a PWL grid tensor is
governed by the piece count — an already-measured in-house quantity (R/2^m,
cells), so the "new representation" reduces to a re-dress of piece-count
data with heavier machinery; (iii) the residual delta (exact-rational minor
certificates for bond ranks) is an instrument note, not a family.
**Verdict: anticipated-by (rank bounds) + reduced-to-known-quantities
(piece count) — DEAD at scan. Recorded; no probe run.**

---

## SCOUT CANDIDATE 5 (CE-E working label) — Symbolic-Dynamics Itinerary Languages of Region Crossings — **DIED AT SCAN STAGE**

Recorded death; full scan performed.

### (a) Translation
Symbolic-dynamics native terms: a query line through the wall arrangement
crosses walls in an order — an itinerary word over the wall alphabet; the
exact-combinatorics question "which words arise" is a language; sparse exact
representation ⟺ small minimal automaton for the language; the pocket
hypothesis: pocket nets have degenerate (product-form/commutation-class)
itinerary languages.

### (b) Stolen solution
Goodman–Pollack allowable sequences / Felsner–Weil sweep encodings of line
arrangements; Milnor–Thurston kneading-style itinerary rigidity for 1-D PWL
slices.

### (c) Claim sketch (before death)
The per-instance itinerary language of a net's arrangement along query lines
admits a minimal DFA whose size/structure is a certifiable descriptor, with
pocket/generic stratification; currency = description bits + query structure.

### (d) Novelty scan (§29) — queries run: "allowable sequences wiring diagrams line arrangements sweep permutations encoding"; "itinerary language regular piecewise linear map symbolic dynamics region sequence". Nearest works:
1. Felsner–Weil, *Sweeps, arrangements and signotopes* (Discrete Applied
   Math. 2001; TU-Berlin report 1998) — sweep/allowable-sequence encodings
   are a COMPLETE classical combinatorial encoding of arrangements.
2. Goodman–Pollack allowable-sequence framework (modern treatment e.g. the
   Dirac–Goodman–Pollack conjecture survey, arXiv:2204.06101) — ditto.
3. Simpson et al., *The necessity of the sausage-string structure for
   mode-locking regions of piecewise-linear maps* (arXiv:2312.03887;
   Physica D 2024); *Critical curves of a piecewise linear map* (arXiv:
   2104.07197) — itinerary/symbolic-dynamic analysis of PWL maps, fully
   developed for the 1-D dynamical case.
Cause of death: (i) the encoding object is classical AND complete — an
allowable sequence determines the arrangement type as thoroughly as (indeed
equivalently to) the in-house struct_key, so the "new representation" is a
re-notation of an object we already canonically compute; (ii) itinerary
languages for PWL dynamics are an established field with its own
(sausage-string) degeneracy theory — the pocket translation contributes no
new measurable that the census does not already record; (iii) the query-cost
payoff would re-enter E2/F-BENCH territory, which is claimed.
**Verdict: anticipated-by (both halves) — DEAD at scan. Recorded; no probe
run.**

---

## Scout's bottom line

Three live embryos, two recorded deaths. Of the live three, **CE-A (proof
complexity / feasible interpolation)** is the highest-content steal — the
monotone-dictionary observation makes the interpolation framework apply
naturally and gives the degeneracy pocket its first *predictive* theory hook,
with a seconds-scale re-analysis probe on banked certificates; its honest
risk is vacuity-at-fixed-scale. **CE-B (final polynomials for
architecture-realizable arrangement types)** is the cleanest mathematical
question and the one with the strongest classical machinery waiting
untouched; its counting probe is nearly free and either witnesses strictness
immediately or kills the candidate in minutes. **CE-C (finite-field census)**
is an instrument, not a theorem — but it is the cheapest to falsify, directly
serves the open cost leg, and its built-in adversarial structure (wraparound
concentrating exactly in the degeneracy pocket) makes even its death
informative. All three verdicts are scoped-novel; none is claimed as
unconditionally novel, and promotion decisions are reserved to the
orchestrator per the two-hands regime.
