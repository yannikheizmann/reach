# MF-4 — The sparse-index assignment structure (a registered first-class OPEN object)

**Mother-formulation note 4 (USER LINK DIRECTIVE 2026-11-22).
Status: REGISTERED OPEN — no theorem claimed, EXCEPT the p = 1
case: RESOLVED 2026-11-22 (tractable, closed-form; see the
DATED RESOLUTION below) and SECOND-HAND-CONFIRMED ACCEPT the
same day (session ses_dfaa6ec24ffeDz4qgYdG382caL). The doc's
alternating MIP/least-squares sketch is the candidate engine
(without global-optimality claims). Domain-independent pure
mathematics.**

## The object

Blocks b_1, …, b_N ∈ ℝ^d (from a slicing), a bound T, and a
degree-p polynomial predictor class. The **exact-fit
sparse-index question**: does there exist (an ordering π,
strictly increasing integer indices 1 ≤ t_1 < … < t_N ≤ T, and a
predictor g) such that every residual b_{π(i)} − g(t_i) is zero?
The **approximate** version replaces exactness with an error
budget. The **total-description** version additionally charges
the index map and the predictor (MF-3 makes the charging
mandatory).

## Structure (what is seen at a glance)

- For FIXED (π, t), the exact-fit condition is a polynomial
  interpolation/consistency system: the multiset {g(t_i)} must
  equal the block multiset coordinate-wise — an ASSIGNMENT
  problem (which block lands at which index) coupled with
  polynomial-feasibility constraints. The assignment component
  is the classical axial multidimensional-assignment shape; the
  coupling is what makes the object nonstandard.
- The scalar 1×1 case is FULLY UNDERSTOOD as the position-blind
  object: the exact identity fit is the sorted sequence itself
  and its honest price is the gap-entropy (MF-3 Corollary 2);
  the P-Q probe measures whether a few-parameter quantile
  function beats that generic coder on the same bag.
- MF-1 bounds the APPROXIMATE case from below (order- and
  index-invariantly) but says nothing about the exact case's
  combinatorial feasibility or the index map's description cost.

## Open questions (first-class, per the directive)

1. **Complexity:** is the exact-fit sparse-index question
   NP-hard (it plausibly contains exact-cover-like
   substructure)? What parameterizations are tractable
   (p = 1? d = 1 beyond the solved case? fixed T?)?
   **→ RESOLVED for p = 1 (any d): TRACTABLE, closed-form —
   see the dated resolution below. The NP-hardness question
   is thereby re-scoped to p ≥ 2 (and the approximate/
   total-description couplings).**
2. **Tight lower bounds:** MF-1 bounds fit error; what is the
   INDEX-COST floor — the minimum description of any feasible
   index map for a given instance? For sorted scalars it is the
   gap entropy; the general vector case is open.
   **→ RESOLVED for p = 1 (any d): see the corollary below —
   the integerized gap-entropy at the gcd step (MF-3/P-Q
   applies verbatim).**
3. **Efficient solutions:** does the joint (index, predictor)
   problem admit a polynomial-time (1+ε)-approximation under the
   total-description objective for any nontrivial family? The
   doc's alternating MIP/least-squares sketch is a heuristic
   engine, and its gaps are not yet characterized.
4. **The lattice interaction:** with lattice-valued blocks
   (exact arithmetic), the exact-fit conditions become integer
   constraints — connections to integer programming and to
   matching-with-precedence structures are unexplored.

## DATED RESOLUTION 2026-11-22 (orchestrator; elementary lemma,
## complete proof + exact machine corroboration; resolves Q1/Q2
## for p = 1; supersedes "no theorem claimed" for this case only)

**Lemma (p = 1 exact-fit feasibility; exact rational
arithmetic).** Blocks b_1, …, b_N ∈ ℚ^d, bound T, predictor
class the affine maps g(t) = a·t + c. Feasibility of (∃ order π,
strictly increasing integers 1 ≤ t_1 < … < t_N ≤ T, g with
g(t_i) = b_{π(i)} ∀i) is decidable in polynomial time, and when
feasible the minimal index span is computed in closed form:

- **Constant case** (a = 0): feasible iff all blocks are equal
  and N ≤ T.
- **Nonconstant case** (a ≠ 0): g is injective and its image is
  a line, so feasibility requires (i) all blocks pairwise
  distinct, (ii) all blocks collinear (rank of {b_i − b_1} ≤ 1),
  (iii) with τ the blocks' rational coordinate along the line
  and Δ_1, …, Δ_{N−1} the consecutive gaps of the sorted τ's
  (all positive), the span 1 + Σ_i (Δ_i / a*) ≤ T, where
  a* := gcd_ℚ(Δ_1, …, Δ_{N−1}) is the positive rational gcd.
  The step a = a* is span-minimal (any valid common rational
  step divides all Δ_i, hence is ≤ a*, hence has span ≥ the
  a*-span).

**Proof.** If a = 0 the image is a point: all blocks equal, and
any strictly increasing integer map needs N ≤ T. If a ≠ 0, g is
injective (blocks pairwise distinct) with image the line c + ℝa;
any two fitted blocks satisfy b_{π(i)} − b_{π(j)} =
(t_i − t_j)·a with t_i − t_j ∈ ℤ, so a = (b_i − b_j)/(t_i − t_j)
∈ ℚ^d is forced rational, c likewise; consecutive blocks along
the order differ by positive integer multiples of the single
vector a, so the order sorts the line coordinate and the gaps
are n_i·a with n_i ∈ ℤ⁺. In the line's rational chart this says
exactly: sorted-coordinate gaps share the rational step a, i.e.
a | Δ_i for all i; the largest such step is the rational gcd a*
(by definition of gcd_ℚ: write all Δ_i over a common denominator
q, a* = gcd(numerators)/q), giving n_i = Δ_i/a* ∈ ℤ⁺ and span
1 + Σ n_i. Converse direction: place t's at 1, 1+n_1, 1+n_1+n_2,
… and read off the fit. All steps are sort/rank/gcd in exact
arithmetic — polynomial. ∎

**Corollary (Q2 for p = 1 — the index-cost floor).** At the
span-minimal solution the index map is determined by the integer
sequence (n_1, …, n_{N−1}) together with (a, c); its honest
generic description is the gap-entropy of the integerized gaps
(n_i) plus L(a*) + L(c) — MF-3's degeneracy corollary (the
P-Q law) applies verbatim to the integerized gaps, and (a*, c)
are functions of the blocks, so no generic two-part savings
arise beyond the position-blind law. The scalar d = 1 case
recovered: always feasible for unbounded T (condition (ii)
vacuous), the P-Q baseline is the floor.

**Machine corroboration (exact, seconds-scale):** 300/300
random rational ground-truth instances (random a, c ∈ ℚ²,
random strictly increasing integer t-maps, N ∈ [3,12]) round-
trip feasible with span ≤ the ground-truth span (equality when
the constructor's step was already the gcd); negative controls
behave exactly as the case analysis requires (non-collinear →
infeasible; duplicate blocks with a nonconstant fit →
infeasible; constant blocks → feasible iff N ≤ T); the gcd step
is exact on all gaps. Script + output preserved:
`audits/mf4-p1-lemma-coro/verify-mf4-p1.py` +
`corroboration-output.txt`.

**Second-hand adjudication 2026-11-22 (session
`ses_dfaa6ec24ffeDz4qgYdG382caL`): ACCEPT — the lemma is
second-hand-confirmed.** The second hand's own independent
brute-force cross-check (all orders × all strictly increasing
integer t-maps, exact rationals) agrees with the closed form on
every edge case the original battery skipped: N = 2, unsorted
input, mixed-direction collinear blocks, vertical lines,
fractional steps, gcd > 1 cases, and minimality (valid steps =
common divisors of the Δ_i; the rational gcd is the largest;
span is strictly decreasing in the step). The corroboration
battery was extended the same day with the flagged classes
(closed-form == brute-force spans, 60/60, N ∈ [1, 4], mixed
collinear/non-collinear, unsorted inputs; the infeasible-T
class exercised) — now permanent in the script. Four DATED
WORDING/SCOPING CORRECTIONS (preserved, never silent):
(1) in the nonconstant branch the step is the SCALAR chart
coordinate α of the vector a (the Δ_i are chart scalars); the
sign of α is absorbed by replacing a → −a (the order is
existential); (2) gcd_ℚ of an empty gap list (N = 1) is
undefined — harmless, since a single block takes the constant
branch vacuously (span 1); (3) chart-invariance of the span:
rescaling the line chart rescales all Δ_i and a* together,
leaving the n_i = Δ_i/a* and the span invariant — used
implicitly, now stated; (4) the Corollary's "MF-3/P-Q applies
verbatim" imports MF-3's genericity hypotheses on the
integerized gaps without re-verification — a declared scoping
dependence, not re-proved here.

**Standing re-scope:** the NP-hardness question (Q1) now lives
entirely in p ≥ 2 (quadratic and higher predictors, where the
image is a curve and the order/monotonicity argument breaks) and
in the approximate/total-description couplings. The H038 gated
real-net leg's p = 1 engine is CLOSED-FORM (no MIP): at any
fixed collinear slicing, the optimal affine index map is the
gcd construction above. (Components classical — collinearity
rank, rational gcd, injectivity of affine maps; the claim is
the resolution of this note's registered question within the
unoccupied joint object per the H038 registration scan, not a
deep-result claim.)

## DATED PROBE 2026-11-22: the p = 2 selectivity census (the
## hardness hunt's design datum; batch-note level)

Plain-language question: "for values that must sit exactly on a
quadratic curve at integer positions, is finding a valid
placement generically easy or rare?" (Goal property: STORAGE —
the index axis of the total description; scale: mathematical.)
Exact-arithmetic brute-force census over orders × t-maps
(audits/mf4-p2-census/mf4-p2-census.py + census-output.txt):

- N = 3: always feasible (any 3 points fit a parabola — 40/40
  at every T probed), the analogue of the p = 1 free lunch.
- N = 4 (integer multisets): feasibility climbs with slack —
  6/40 at T = 4 (consecutive only) → 36/40 at T = 10.
- N = 5 (integer multisets): 3/40 at T = 5 → 14/40 at T = 11 —
  markedly rigid.
- N = 5 all-distinct random rationals: 0/20 at T = 5, 0/20 at
  T = 9, 1/20 at T = 11 — GENERIC data is essentially
  infeasible at these scales; the feasible instances are the
  small-integer coincidences (the Q4 lattice interaction is
  live).

Structural reading: unlike p = 1 (unbounded-T generic
feasibility trivial via the rational gcd), the p ≥ 2 constraint
system is a NONLINEAR Diophantine system in the index gaps
(second divided differences equal — N − 3 equations in N − 1
positive-integer unknowns per ordering, rational in the gaps)
that genuinely filters generic data. Consequences for the
frontier map: (1) the bounded-T p = 2 exact-feasibility question
is SELECTIVE (non-vacuous, not trivially-yes) — the
precondition for a meaningful hardness-vs-tractability result;
the hardness hunt is REGISTRABLE as a well-posed unit with the
bounded-T formulation; (2) multiplicity ≤ 2 is a necessary
condition (a nonconstant quadratic hits each value at most
twice); (3) the hunt is NOT fired yet — the in-flight frozen
prereg closes take priority. The rule-16(a) scan is DONE
(2026-11-22, NOVELTY-SCAN-LOG.md): the question is unoccupied
as posed; Borodin–Tiwari 1991 is the mandatory nearest citation
and turnpike/partial-digest the multiset-reconstruction prior
art; any reduction must distinguish itself from phaseless
retrieval's fixed-node structure (our unknowns are the
POSITIONS). The unit is REGISTERABLE with that design.

## DATED SECOND HAND 2026-11-22 (MF-4 p≥2 resolution): ACCEPT + four corrections

Independent auditor ses_dfa9d7b05ffea7YD1hzoKn7ibF (small-prompt/
file-paths regime): verdict **ACCEPT** — no proof gap (completeness
via Vandermonde uniqueness; matching soundness both directions,
multiplicities handled as separate vertices; degenerate cases
verified), no implementation bug (its own oracle: t-maps ×
Lagrange-basis fits × full multiset equality — a different code
structure, no discriminants, no matching — **94/94 agreement,
0 disagreements** over 60 random instances (N ∈ {3,4,5,6},
denominators 2/3/5, negatives, multiplicities to 3), 14
constructed ground-truths, 20 adversarial edges; the original
353/353 reproduces). Resolution PROMOTED to confirmed.

Four dated corrections (applied; preserved verbatim in intent):
1. The theorem statement now carries 1 ≤ t_1 explicitly (the
   algorithm needs it; "The object" already had it).
2. "Closed-form rational root candidates" is valid for p ≤ 2
   (quadratic formula); for p ≥ 3 the candidate positions come
   from poly-time rational-root extraction via ℚ[T]-factorization
   (or a unary-T scan at one extra NT factor).
3. The stated exponent assumes factoring-based root extraction
   (poly(log H, log T) per copy); the naive [1,T] scan gives
   (NT)^{p+2}, still polynomial.
4. SCOPE OF MACHINE EVIDENCE: the corroboration (353/353 +
   94/94) is p = 2 only; the general-p algorithm is unimplemented
   — the general-p claim rests on the proof, not on machine
   evidence.

## DATED PROBE 2026-11-22: the binary-T residue has CERTIFIED
## CONTENT — span absorption is selective, not universal

Plain-language: "when values CAN sit exactly on a quadratic at
integer positions, can the positions always be chosen SHORT,
independent of how big the values are?" (Goal property: STORAGE
— the index axis; scale: mathematical.) Oracle: the
second-handed determining-anchor decision procedure, exact.

**OUTCOME 1 — the strong absorption law is REFUTED.** 18/120
random integer multisets (N ∈ {4,5}, values 0..25) are feasible
at T = 18 but NOT at T = 12: minimal spans genuinely grow past
any constant even for tiny values.

**OUTCOME 2 — selective absorption holds.** {0,0,D,D} is
feasible at T = 5 for every probed D (up to 10^4, primes
included): positions (1,2,4,5), the symmetric parabola
g(t) = −(D/3)(t−3)^2 + 4D/3 — RATIONAL coefficients absorb the
value magnitude entirely. Contrast with p = 1, where the gcd
walk makes the minimal span grow linearly with value gaps:
curvature buys span compression for exactly the families it can
reorder.

**OUTCOME 3 — a certified linear-span family.** {0,1,D,D+1}:
machine-verified minimal span T* = D + 2 for D ∈ {4,5,6,9,11,13,
17,21,25} (the lone exception D = 7 has T* = 7 — an arithmetic
accident). The achieving construction is the AFFINE line
v = t − 1 at positions (1, 2, D+1, D+2) — the p = 1 gcd-walk
embedded in the p = 2 problem — and the quadratic cannot beat
it: two unit-difference pairs (0,1 and D,D+1) force adjacent
positions with chord slope ±1, and the wide middle gap
reconstructs the linear walk. T* = D + 2 is LINEAR in D against
an input size of O(log D) bits: feasible instances can require
spans EXPONENTIAL in bit-size.

**Consequence (frontier map).** The binary-T decision problem
("is there a solution with t_N ≤ T", T given in binary) has
genuine content: no algorithm that enumerates positions up to
poly(log T) can decide it, and the anchor algorithm is
pseudo-polynomial in T's VALUE, not its length. The revived
hardness question, now well-posed: is binary-T p = 2
feasibility in P (a poly-in-log algorithm exists) or NP-hard?
Any registration of that hunt takes its own rule-16(a) scan
first; nearest prior-art frame remains Borodin–Tiwari 1991
(small-solution bounds in interpolation existence problems) and
the turnpike family (pseudo-poly algorithms with NP-hard
binary-compact variants — the classical precedent for exactly
this unary/binary gap).

Evidence: audits/mf4-binaryt-span-probe/ (absorption-probe:
families + 18 counterexamples; hardfamily-probe: T* =
D+2 bisection table).

## DATED UNIT REGISTRATION 2026-11-22 — MF-4 Q1-binary: the
## binary-T p = 2 decision problem — NP-hard or poly?
## (scan-cleared 2026-11-22, NOVELTY-SCAN-LOG.md; Manders–Adleman
## genre; status: OPEN, design pass 1 recorded below)

Plain-language question (rule 22): "when the position bound is
written in binary — the natural way to write a large bound — is
deciding whether values can sit exactly on a quadratic at
integer positions within it computationally hard, or is there a
clever fast algorithm?" Goal property: STORAGE (the index axis
of the total description); scale: mathematical/toy. The
unary-T question is CLOSED in P (the determining-anchor
theorem above); this is the sharpened residue.

**Lemma (membership in NP).** The binary-T problem is in NP.
Witness: the position-order permutation π, the gaps n_1..n_{N−1}
(each an integer ≤ T — O(log T) bits each, O(N log T) total),
and the parabola (a, b, c) ∈ ℚ³. Given the placement, (a, b, c)
is the unique solution of a Vandermonde system in the placed
values and positions, so by Cramer its height is bounded by
poly(N)·(max|v|)·(max t)³ — poly(log H, log T) bits; alternatively
the witness includes (a, b, c) directly with that height bound.
Verification: positions t_i = 1 + Σ_{j<i} n_j ≤ T, strictly
increasing; g(t_i) = v_{π(i)} by exact rational arithmetic;
multiset equality. All poly-time. Note this is NON-TRIVIAL: the
span itself may be exponential in bit-size ({0,1,D,D+1} has
T* = D+2 on O(log D) input bits), but the WITNESS is the
compact gap list, not the position range. ∎

**Design pass 1 (2026-11-22; honest partials preserved).**
- The N = 4 constraint, in position-order value differences
  D_i = v_{i+1} − v_i and gaps n_i, is the single cubic
  Diophantine equation
  (D₂n₁ − D₁n₂)·n₃(n₂+n₃) = (D₃n₂ − D₂n₃)·n₁(n₁+n₂)
  with the bound n₁+n₂+n₃ ≤ T − 1 and n_i ≥ 1.
- The simplified family {0,0,1,k} (D = (−k, 0, 1); n₂ cancels)
  forces k·n₃(n₂+n₃) = n₁(n₁+n₂). Oracle sweep (audits/
  mf4-binaryt-hunt/probe1-output.txt): PERMISSIVE — all
  k ∈ [1,40] feasible by T = 60 — but ARITHMETICALLY
  STRUCTURED: primes force near-linear minimal spans
  (k = 29 → T* = 30; 31 → 32; 37 → 38) while composites
  compress dramatically (33 → 12; 36 → 10; 40 → 13; 30 → 26).
  The minimal span carries factorization-adjacent signal — a
  good probe ground, but primality-visibility alone is not an
  NP-hardness mechanism (factoring is not known NP-hard).
- Identified design difficulty (the reduction's core problem):
  the solver CHOOSES the parabola, so the construction must
  either PIN (a, b, c) (e.g. force the t² + c shape — the
  "squares" route, where planted square values make the
  congruence x² ≡ α (mod β) appear as the placement condition)
  or make every wrong-placement harmless. Pinning a parabola
  against all alternative placements is the unsolved step.
- Named reduction targets (scan): Manders–Adleman Thm 1
  (αx² + βy − γ = 0 over ℕ, NP-complete, binary coefficients,
  intrinsically poly-bounded solutions — the bound structure
  matches our witness compactness) and Thm 2 (bounded
  quadratic congruence, NP-complete even with the modulus
  factored — the natural fit for the squares route);
  secondary: Lipton's fixed-n divisibility problems
  (NP-complete for fixed n ≥ 5).
- Status: OPEN. Next steps (staged): (i) the many-gap route —
  N large gives N−3 interacting cubic equations; probe whether
  gap-choice freedom can encode a partition/congruence
  system; (ii) the squares route — design a value multiset
  whose ONLY realizations are t² + c parabolas; (iii) if both
  routes stall after honest effort, record the obstruction and
  keep the question open with the NP-membership lemma as the
  standing result.

## DATED PROBE 2026-11-22 (pass 2): the affine-vs-quadratic
## dichotomy RESOLVED — genuinely-quadratic linear-span families
## EXIST; the bitonic lemma; a probe-1 correction

**Correction to the pass-1 record (honest, dated).** The pass-1
simplified cubic was derived for position order (k, 0, 0, 1)
(D = (−k, 0, 1)) — a valid placement family, but NOT the one
achieving the minimal span. The probe-1 T* numbers stand (they
came from the placement-agnostic oracle); only the derived cubic
belonged to a non-minimal ordering. The correct cubic for the
minimal ordering (0, 0, 1, k) with gaps (n₁, n₂, n₃) is
**n₃(n₂+n₃) = ((k−1)n₂ − n₃)(n₁+n₂)**, machine-verified on the
extracted minimal solutions (k=13, gaps (1,3,9): 108=108;
k=17, gaps (2,3,12): 180=180).

**Lemma (bitonic order).** In any feasible solution, the
position-order sequence of values is bitonic: after deleting
zero differences it has at most one sign change. Proof: g is a
parabola, monotone on each side of its vertex; positions
increase, so placed values follow g's monotonicity pattern. ∎
Consequence: the solver's permutation freedom is exactly a
PARTITION of the multiset into two monotone sides (plus the
order within each side, forced by sorting) — the combinatorial
handle any reduction must exploit, and a 2^N-restricted search
space for algorithms.

**Dichotomy question and its resolution.** Is every large
minimal span "affine-explained" (the p=1 gcd walk, which is
poly-decidable in bit size — a line hits each value once, so
T*_affine = 1 + Σ sorted-gaps/gcd for distinct values, ∞ with
repeats)? If yes, the P-route for binary-T gains evidence.
Probe 2 (audits/mf4-binaryt-hunt/probe2-output.txt, exact
solution extraction via the extended oracle):
- **6/7 random absorption counterexamples are
  affine-explained** (T* = T*_affine exactly: 18=18, 17=17,
  15=15, 17=17, 18=18, 15=15) — most random large-span
  structure IS the gcd walk.
- **But {0,0,1,k} for prime k is machine-certified
  GENUINELY QUADRATIC with T* = k+1**: 7/7 primes (13, 17, 19,
  23, 29, 31, 37), every minimal solution extracted with
  curvature a = 1/m ≠ 0 (e.g. k=13: values (0,0,1,13) at
  positions (1,2,5,14) on g(t) = t²/12 − t/4 + 1/6; k=17 at
  (1,3,6,18) on a = 1/15). The repeated 0 makes the family
  affine-INFEASIBLE — the span growth is curvature-mandatory.
  (Curvature can also compress: {0,1,3} has T*_quad = 3 <
  T*_affine = 4 — but no poly-log compression of value-height
  spans is known.)

**Consequence for the hunt's design map.** The P-route
hypothesis ("large spans are always affine, hence poly") is
REFUTED: genuinely-quadratic value-height-driven spans exist
and are the certified obstruction witnesses — strictly better
than the affine-explained {0,1,D,D+1} family, which a skeptic
could dismiss as "p=1 in disguise". The hardness route stays
primary. Two concrete next steps recorded: (a) prove the prime
lower bound T*({0,0,1,k}) ≥ k+1 for prime k (a clean lemma
candidate: from the corrected cubic plus integrality); (b) the
many-gap subset-sum encoding exploiting the bitonic partition
handle. The chord-slope divisor picture (each gap forces
Δv_i/m_i ∈ ℤ⁺, so chord slopes are drawn from Δv_i's divisor
structure — quasi-poly many — with arithmetic-progression
compatibility across the vertex) is the algorithmic obstruction
any poly(log) algorithm must overcome.

Evidence: audits/mf4-binaryt-hunt/probe2-output.txt +
mf4-probe2-dichotomy.py (solution-extracting oracle variant).

## DATED THEORY UPGRADE 2026-11-23: the {0,0,1,k} span laws —
## a proved universal lower bound, a proved odd-k construction,
## and a probe-2 display correction

**Correction (dated, honest).** Probe 2's printer collapsed the
repeated value 0 in a value-keyed dict; its k=19 line printed an
inconsistent placement (value 1 at position 7). Probe 2b
(audits/mf4-binaryt-hunt/probe2b-output.txt) re-extracts with
the COMPLETE position→value map and re-verifies g at every
position by exact rational arithmetic before printing: the
committed prose examples (k=13 at (1,2,5,14), k=17 at (1,3,6,18))
were correct; k=19's verified placement is (1, 6, 8, 20) on
a = 1/14 (roots (1,6), value 1 where (t−1)(t−6) = 14 → t = 8).
The corrected cubic n₃(n₂+n₃) = ((k−1)n₂−n₃)(n₁+n₂) is verified
on k=19 as well (gaps (5,2,12): 12·14 = 24·7 = 168 ✓). All T*
bisections came from the trusted second-handed oracle throughout
and were never in question.

**Lemma 1 (universal span lower bound; proved).** For every k ≥ 2
and EVERY feasible placement of {0,0,1,k}: span ≥ ⌈√k⌉ + 1.
Proof: the repeated 0 forces a ≠ 0, so g(x) = a(x−r)(x−s) with
r, s the two 0-positions (distinct integers). Then
1 = a(t−r)(t−s) and k = a(u−r)(u−s) give
|(u−r)(u−s)| = k·|(t−r)(t−s)| ≥ k·1·1, so
max(|u−r|, |u−s|) ≥ √k; the four positions have diameter ≥ √k,
and span = diameter + 1. ∎
Machine-checked: holds on all 40 probe-1 instances and all 7
prime extractions. Consequence: the family's minimal span is
ALWAYS ≥ 2^{(log₂ k)/2} — exponential in the input's bit-size,
no primality needed.

**Lemma 2 (odd-k upper bound; proved).** For every odd k ≥ 3
there is a placement with span k+1: take d = (k−1)/2, g(x) =
(1/(k−d))·(x−1)(x−1−d) — i.e. 0s at positions 1 and 1+d, value 1
at position 2+d (where (d+1)·1 = k−d ✓), value k at position
k+1 (where k·(k−d)/(k−d) = k ✓). ∎ (For even k the probe table
gives T* ≤ 38 for all k ≤ 40; the general even-k upper bound
stays empirical.)

**Resulting span law for the family.** For odd k:
**⌈√k⌉+1 ≤ T*({0,0,1,k}) ≤ k+1**, both ends certified (lower
proved for all k; upper proved for odd k), with the top pinned
machine-verified at T* = k+1 for 7/7 probed primes (k = 13, 17,
19, 23, 29, 31, 37 — all placements verified exactly) and the
bottom approached by smooth composites (k = 36 → T* = 10 vs
bound 7). The prime-pinning conjecture (T* = k+1 ⟺ k prime?
k = 38 → T* = 37 = k−1 shows near-prime behavior for 2·19;
no clean iff is claimed) stays open.

**Role in the hunt (kept straight).** The family is a certified
SPAN-GROWTH witness: any binary-T decision algorithm cannot
enumerate positions up to poly(log T). It is NOT yet a decision-
hardness witness — for this family feasibility at T ≥ k+1 is
trivially YES by Lemma 2. Decision hardness (NP-hardness of
binary-T feasibility) still requires the reduction (the bitonic
partition handle + the many-gap encoding, recorded in the pass-2
section); the witness family strengthens the obstruction side of
that design.

Evidence: audits/mf4-binaryt-hunt/probe2b-output.txt +
mf4-probe2b-verify.py (verified-placement extraction) +
probe1-output.txt (the 40-instance bound sweep).

## DATED DESIGN PASS 3 + SCAN 2026-11-23: the root-factorization
## reframing — binary-T's repeat-anchored case IS a simultaneous
## SQUARE-SHIFT problem (genre: Lagarias-1982 / simultaneous
## Pell / D(n)-tuples; scan-cleared, unoccupied as a complexity
## question)

**The reframing (derivation).** Anchor at any repeated value
v₀ (multiplicity exactly 2 — a parabola hits each value at most
twice): g(x) − v₀ = a(x−r)(x−s) with r, s the two v₀-positions
(distinct integers). For every other value v_i, in the
midpoint-centered coordinate m_i = 2t_i − r − s (integer):
v_i − v₀ = a·(m_i² − d²)/4 with d = s − r. So feasibility of
the repeat-anchored multiset is EQUIVALENT to:
**∃ integers d, and rationals a, m_i (m_i ≡ r+s mod 2), with
m_i² = d² + 4Δ_i/a for every i** — where Δ_i = v_i − v₀ are
the given value-differences. A SIMULTANEOUS SQUARE-SHIFT: one
unknown shift d² and one scale a make N given numbers perfect
squares at once. ({0,0,1,k} is now transparent: T* is governed
by the smallest (d, a) making both 4/a and 4k/a square-shifts
of d².)

**Scan (2026-11-23, NOVELTY-SCAN-LOG.md):** the variable-N
decision complexity of simultaneous square-shifts is
UNOCCUPIED. Nearest works: (1) Lagarias, FOCS 1982 —
variable-dimension simultaneous Diophantine APPROXIMATION is
NP-complete (the genre precedent: variable-N simultaneous
number-theoretic conditions flip from classical to hard);
(2) Baker–Davenport 1969 / Bennett 1998 (≤ 3 solutions) /
Cipu–Mignotte — fixed-dimension simultaneous Pell: finitely
many solutions, effectively computable via Baker/Thue methods,
but NOT bit-complexity-classified; (3) the D(n)-tuple genre
(Dujella et al.) — existence and size bounds (M_n ≤ O(log n)),
not decision complexity. ≥3 nearest works with deltas ✓.

**Reduction architecture (recorded, unfired).** The hunt's
cleanest path: (i) target the a-normalized square-shift
sub-problem SQS: given integers C_1..C_N (binary), decide ∃d:
d² + C_i is a perfect square for all i — note the witness d
may need exponentially many bits in general (Pell-type least
solutions), so SQS is not obviously in NP [REFUTED 2026-11-23:
proved witness bound d < min C_i/2 — see the SQS AMENDMENT
below]; (ii) if SQS is
NP-hard (e.g., via a Lagarias-style or Manders–Adleman-style
construction), lift to binary-T (the multiset {v₀, v₀, v₀+C_i·
stuff} with the placement-range bookkeeping) — the NP
membership of binary-T survives because the WITNESS is the
compact gap list, not the position range; (iii) alternatively
the P-route: the m₁-determined structure (fixing any one
square root determines all others; the constraint sets are
divisor-structured) might yield a poly(log) algorithm — no
obstruction is currently visible on that side either. Both
routes recorded as staged next steps; honest status OPEN.

**Caution recorded (from the classical literature):** for
fixed N the problem is decidable by divisor enumeration
(quasi-polynomial in the C_i's bit-sizes); the hardness
question is strictly about VARIABLE N. Pell-type blowup means
any NP-hardness proof must respect the bit-size of witnesses
(as Manders–Adleman's intrinsically poly-bounded solutions do).
[Both cautions SUPERSEDED 2026-11-23 — see the SQS AMENDMENT
immediately below: the Pell-blowup worry is REFUTED by a proved
witness bound, and the QP decidability extends to variable N.]

## DATED SQS AMENDMENT 2026-11-23 (the SQS exploration LANDED;
## staged next step (i) KILLED by a principled obstruction;
## staged step (iii) advanced and REDIRECTED)

Background worker (subagent ses_dfa7d98acffe0zUB4rwtfTzfa5,
2026-11-23; its machine corroboration: exact d-set equality vs
brute force on 6,000 random N=2 pairs, 0 decision mismatches on
12,000 random (N = 2..5) + 4,000 planted + 894 smooth-difference
adversarial instances, semiprime factor-recovery checks; the
orchestrator re-derived the three load-bearing arguments
first-hand before booking):

1. **Witness bound (REFUTES the recorded Pell-blowup caution).**
   d = (g−f)/2 with fg = C_i, f ≥ 1 gives d < min_i C_i/2 —
   the witness never needs more bits than the input; SQS is
   IN NP trivially (witness = the divisor pairs). The pass-3
   line "not obviously in NP" above is wrong and stands
   superseded.

2. **Variable-N SQS ∈ QP (improves the fixed-N caution).** Take
   any two DISTINCT C's: K = |C_i − C_j| = (m_i − m_j)(m_i +
   m_j); enumerate the τ(K)/2 ≤ 2^{O(L/log L)} divisor pairs of
   K (subexponential-time factoring of ONE difference); each
   pair pins m_i, then test every m_i² + (C_k − C_i) for
   squareness in poly time. So variable-N SQS is
   quasipolynomial, not just fixed-N. Corollaries: all-equal
   instances reduce to C ≢ 2 (mod 4); instances whose C's have
   polynomially many divisors are in P by direct listing —
   hardness must hide behind a highly-composite difference.

3. **The NP-hardness route is DEAD (ETH-type obstruction).**
   SQS ∈ NP ∩ QP; NP-hardness under poly reductions would give
   NP ⊆ DTIME(2^{polylog}), refuting ETH. Staged next step (i)
   is closed by obstruction, not effort. What hardness this
   genre has is FACTORING-FLAVORED: the bounded variant
   (∃d ≤ T, N = 1) is already factoring-hard — D(4pq) =
   {pq−1, |q−p|} and binary search on min D(4K) recovers the
   factors (machine-verified on semiprimes).

4. **Scope + redirect (adopted).** The QP algorithm covers the
   a-normalized SQS CORE; binary-T additionally quantifies over
   a and the placement/permutation bookkeeping. Worker
   conclusion, adopted as the hunt's new architecture: if
   binary-T is hard, hardness must come from the
   PLACEMENT/PERMUTATION bookkeeping (the two-sided-partition
   freedom the bitonic lemma identified) — not from this
   arithmetic core. Remaining live sub-questions: (a) the N=2
   factoring-flavored core (decide whether the divisor-sum sets
   of C_1 and K meet WITHOUT factoring K; or prove
   factoring-hardness); (b) a placement-side encoding attempt.
   The prime-pinning question (T* = k+1 ⟺ prime?) stays parked
   as a probe-ground curiosity.

## DATED DESIGN PASS 4 2026-11-23: the B-NORMALIZATION and the
## SPREAD FORMULATION — the naive QP lift of binary-T is
## OBSTRUCTED; the hunt's premise survives its symmetric test

Process honesty first: both background workers on the
redirected question died context-overflow-class (no response,
2026-11-23 — the known failure mode, §28 rules 10–11); per the
split rule, the orchestrator ran task (A) itself first-hand,
and task (B) is re-fired as a single-task call.

**The normalization chain (all steps elementary, proved here).**
WLOG an anchor value v₀ has multiplicity exactly 2 (multiplicity
≥ 3 is trivially infeasible: a nonconstant parabola hits each
value at most twice). With the anchor at positions r < s:
g(t) − v₀ = a(t−r)(t−s); in the m-coordinate m = 2t − r − s with
d = s − r, every value satisfies **B·Δ_i = m_i² − d²** where
B = 4/a and Δ_i = v_i − v₀. Integrality of m_i² − d² forces
**B ∈ (1/G)ℤ, G = gcd of the nonzero Δ_i**; all m_i share the
parity of r+s, are distinct, and the anchor sits at m = ±d.
Range: t ∈ [1,T] ⟺ all m's in one window of width exactly
2T−2 (machine-verified: the certified k=13 minimal solution has
m-span 26 = 2·14−2).

**THE SPREAD FORMULATION.** Binary-T feasibility (repeat-
anchored) ≡ **∃B ∈ (1/G)ℕ and ∃d ≥ 1 such that the simultaneous
square-shift instance C_i = BΔ_i has a same-parity, distinct
solution set {m_i} ∋ ±d with total spread ≤ 2T−2.** This
ABSORBS the span laws as minimal-spread laws of the SQS
solution set: T* = (min feasible spread)/2 + 1, Lemma 1 is the
universal spread floor, Lemma 2 the odd-k construction. The
hunt's real question, restated once: **is the minimal-spread
function of the Δ-multiset computable in poly(log T) time?**

**Verdict on task (A) — the naive QP lift FAILS, three
mechanisms:**
1. **B-count is exponential.** |m| ≤ 2T and d < T bound
   B·Δ̄ ≤ ~4T², so B ranges over ~(1/G)·[1, 4T²/Δ̄] — ~T² = 2^{2L}
   candidates (L = bit-size), each individually QP-checkable via
   the SQS core. Product: no QP.
2. **Forced-large-B witness family.** On the certified minimal
   {0,0,1,13} solution (B = 48 = 4/a with a = 1/12;
   machine-verified: 48·1 = 49−1, 48·13 = 625−1, anchors at
   ±d = ±1, parity odd throughout), B = Θ(k) = Θ(2^L) in the
   certified realization, and the range caps B at O(T*²) = O(k²)
   on ANY minimal-span realization — no polylog bound on B
   exists from either side. The a-freedom is genuinely
   exponential.
3. **No pair-compression.** Enumerating B via factor pairs of
   B(Δ_i − Δ_j) = (m_i − m_j)(m_i + m_j) yields Σ_{n ≤ ~16T²}
   τ(n) ~ T² log T candidates — still exponential.

So the SQS core's QP result does NOT transfer: the B-choice
(leading-coefficient freedom) and the two-sided partition are
JOINTLY the remaining hardness locus, and the hunt's premise
survives its own decisive symmetric test at the naive level.
An actual hardness reduction remains unconstructed (honest
status: no known QP algorithm, no known reduction).
[CORRECTED 2026-11-23, probe 3 below: B may be NEGATIVE —
31/682 feasible instances in the measured grid require B < 0
(downward parabolas, all non-anchor values strictly between the
anchor roots); read B ∈ (1/G)·(ℤ∖{0}) throughout this section.]

## DATED PROBE 3 2026-11-23: the placement-pruning measurement —
## placement prunes HARD, and the killing mechanism is the
## SPREAD/WINDOW constraint, not parity

Long-context worker (ses_dfa6e88dcffe9XHFgMK3mRL5dS; full
780-pair grid {0,0,a,b}, 1 ≤ a < b ≤ 40, T = 30, ~8 min); the
orchestrator spot-verified the load-bearing claims first-hand:
(3,40) oracle-False, (1,2) oracle-True with the B = 24, d = 1
identities exact (24·1+1 = 5², 24·2+1 = 7², g(t) = (1/6)(t−1)(t−2)
realized at [1,2,4,5]), the (18,32) negative-B solution exact
(g(t) = −2(t−1)(t−11): anchors 0,0 at 1,11; 32 and 18 at 9,10;
B·32 = −64 = 6²−10², B·18 = −36 = 8²−10², parity even ✓), and
the fractional-B structure consistent with the (1/G)ℤ
formulation.

**Setup.** ARITH = (B, d) candidates (|B| ≤ 4T², d ≤ T) with
B·a + d² and B·b + d² both perfect squares (per-value
arithmetic, both signs); REAL = those also admitting distinct
same-parity m's within the 2T−2 window; every REAL candidate
re-verified by explicit g-construction; 46/46 oracle
cross-check agreement.

**Results (780/780 pairs, no subsampling):**
- **ARITH > 0 on EVERY pair** — per-value square-shift
  arithmetic is Pell-abundant and uninformative alone
  (independent corroboration of the SQS/QP redirect: the
  arithmetic core never decides).
- **Placement prunes at the candidate level essentially
  always**: REAL/ARITH ratio mean 0.111, median 0.102, NEVER 1;
  gap > 0 on all 780 instances (mean 30.3 candidates killed).
- **Mechanism**: window/spread constraints kill 18,199 +
  4,053 (combined-class) candidates vs 1,378 parity-only —
  **the spread constraint, not parity, is the filter.**
- **Instance level**: 682/780 feasible; 98 instances
  (97 coprime) genuinely INFEASIBLE despite up to 51
  arithmetic candidates each — placement prunes TO ZERO
  (representative-verified via the oracle).
- **The B-sign correction** (above): 31 feasible instances
  require B < 0.

**Consequences for the hunt.** The reduction handle is the
SPREAD (minimal-window) choice — exactly the quantity the
pass-4 formulation isolated: minimal spread is where the
combinatorial content lives; parity is secondary. A placement-
side hardness construction should embed its combinatorics in
FORCING SPREAD CHOICES (value sets whose arithmetic candidates
have systematically incompatible window requirements), not in
parity/gap bookkeeping. Design target, jointly set by pass 4 +
probe 3: a family where the minimal-spread function is provably
hard to compute — or accumulating evidence it is always
arithmetic.

**Caveat (honesty).** The worker's printed dead-candidate
examples contain one garbled pair ((3,40)'s second candidate is
internally inconsistent — the probe-2 display-bug class; never
book unverified prints). Booked: the spot-verified claims
(pruning-always, mechanism = window, the (3,40) infeasible,
B-sign, (18,32)/(1,2) solutions); the aggregate counts
(27,132/3,502, the 98-infeasible total) carry provisional
weight — recomputed only in sample.

## DATED DESIGN PASS 5 2026-11-23: the WINDOW LAW and the
## candidate-compression frame — placement is POLY PER
## CANDIDATE; the only exponential resource is the (B,d)
## enumeration

**The window law (proved at the design level; grid machine-
validation in flight).** For a candidate (B, d) passing the
per-value square conditions, the minimal window width is
**W = d + max(d, M_out)**, where M_out is the max |m| over
OUTSIDE values (B > 0: above-anchor; B < 0: below-anchor;
none ⇒ W = 2d). Proof: every outside |m| is strictly > d, so
putting all outside values on ONE side gives width d + M_out,
while any two-sided split gives max_pos + max_neg ≥ M_max +
max(d, second_max) > d + M_max — one side is strictly better.
Realizability within bound T is then CLOSED-FORM: W ≤ 2T−2,
all m's one parity, distinctness (a repeated value needs both
signs in-window; m = 0 for a repeated pair kills the candidate).
Hand-verified on both probe-3 certified examples: (1,2) B = 24,
d = 1: outside m = 5, 7 ⇒ W = 1 + 7 = 8 = the measured m-span
exactly; (18,32) B = −2, d = 10: both inside (|m| = 6, 8) ⇒
W = 20 = 2d = the measured m-span exactly.

**Consequence (the frame sharpens decisively).** Placement is
poly PER CANDIDATE — probe 3's window kills are one-line checks,
not combinatorial search. The ONLY exponential resource is the
(B, d) candidate enumeration (~T² candidates). So:
- **The P-route** would follow from two lemmas: (i) a
  d-NORMALIZATION theorem (feasible ⟹ feasible with d ≤
  poly(L); probe target: is there always a near-minimal-W
  solution with small d?) and (ii) FIXED-D COMPRESsion (for
  fixed d, the B's passing ALL square conditions number only
  polylog — the multi-value intersection collapses the search).
- **The hardness route** conversely needs the candidate set to
  be incompressible (a family where every small-d candidate
  fails and the large-d candidates are many).

Both probes are in flight (long-context worker: window-law
grid validation vs the oracle; d-distribution among
minimal-W achievers; fixed-d candidate-count scaling).

## DATED PROBE 4 2026-11-23 (late): window law VALIDATED;
## d-normalization FALSE (mechanism identified); fixed-d
## compression TRUE but moot — the binary-T hunt PARKS

Process: the worker completed all experiments but died before
reporting (overflow class); the orchestrator finished the
analysis from its frozen artifacts (exp2_rows.json) and ran
exp1b/exp3 from its scripts (nice 19). All numbers below are
first-hand.

1. **Window law VALIDATED.** 130/130 instances (100 grid +
   30 mixed-sign — the inside/outside-flip stress class):
   law ≡ the independent exact sign/window enumeration with
   ZERO candidate-level mismatches; 12/12 oracle agreement
   (incl. negneg/negpos). The pass-5 lemma is machine-
   corroborated.
2. **d-normalization FALSE.** 165/682 feasible instances have
   NO near-minimal (W ≤ W*+2) candidate with d ≤ ⌈√W*⌉+2.
   Mechanism, identified from the data: the violators are
   INSIDE-type (B < 0) instances where the window law forces
   W = 2d (no outside values), so d = W*/2 is forced — worst
   (18,19): W* = 58 with UNIQUE near-minimal d = 29. The
   d-loop is incompressible by normalization: d is forced to
   Θ(T) = 2^{Θ(L)} on certified families.
3. **Fixed-d compression TRUE.** At fixed d ∈ {1,3,5,9}, the
   B's passing all square conditions number median ≤ 1 (max 6)
   for values ≤ 40; median 0 (max 2) for values in [40,160] —
   per-d candidate sets are O(1)-thin (divisor-structured).
   Moot for the P-route: the d-loop dominates and is
   uncompressible (item 2).

**The decision-complexity pin (the hunt's final map).**
Binary-T (repeat-anchored, p = 2) is: decidable in Θ(T)·poly(L)
(pseudo-poly — the d-scan with O(1) work per d); in NP (compact
witnesses, proved); NOT known in QP (the pass-4 B-enumeration
obstruction); and the d-loop is measured-incompressible by
normalization (item 2). Both known compression levers are dead;
a hardness reduction is not constructible with current tools
(the arithmetic core is QP; unconditional lower bounds are
beyond reach).

**DISPOSITION (frontier-map change, §13/§21).** The binary-T
sub-thread PARKS: findings frozen (the spread formulation, the
machine-validated window law, the span laws, the forced-d
mechanism, the affine/quadratic dichotomy, the B-sign law, the
two QP obstructions, the measured candidate-compression map).
Re-openable only on a genuinely new idea (a third compression
lever, or a cross-pollination datum from another strand). The
N=2 factoring-flavored core stays parked as a sub-question.
The mother-formulation's RESOLVED content stands (the fixed-p
determining-anchor theorem, the certified families, the
dichotomy) and remains consolidation-eligible.

## DATED RESOLUTION 2026-11-22 (supersedes the hunt; Q1 closes for
## every FIXED p, unary T): the determining-anchor algorithm

Plain-language question (the hunt's own): "can a computer
quickly decide whether values can sit exactly on a polynomial
curve at integer positions within a bound?" — answer YES for
every fixed degree p (unary T). The hunt does NOT fire: it is
resolved at the design stage.

**Theorem.** Fix p ≥ 1. Given a multiset S of N rationals and
T (unary), decide: do integers 1 ≤ t_1 < … <
t_N ≤ T and a polynomial g of degree ≤ p exist with
{g(t_i)} = S. This is solvable in polynomial time,
O((NT)^{p+1} · poly(N, log H)) with H the value heights.

**Proof.** Completeness: in any feasible solution the
polynomial g is uniquely determined by ANY p+1 of its
(position, value) points (nonsingular Vandermonde system —
positions distinct). Enumerate every anchor = (p+1) distinct
value copies, (p+1) distinct positions in [1,T], and every
bijection between them: ≤ N^{p+1} · T^{p+1} · (p+1)!
candidates, and every feasible g is hit by at least one anchor
(any p+1 points of the solution). Sound: for a fitted
candidate g, each copy of value v has at most p candidate
positions (the integer roots of g(t) = v in [1,T], closed
form over ℚ; the constant-g case: all positions iff v = c);
placement of all N copies at distinct positions is then a
system of distinct representatives — decided exactly by
bipartite matching (Hall). Degenerate cases: N ≤ p+1 ⇒ always
feasible (any N points fit a degree ≤ N−1 ≤ p polynomial, T ≥
N assumed); g constant ⇒ all values equal; g affine ⇒ ≤ 1
root per value. ∎

Components are classical (Vandermonde interpolation, rational
quadratic formula, bipartite matching) — no novelty claim on
the algorithm; the content is the RESOLUTION of this note's
registered Q1 for fixed p.

**Exact corroboration** (audits/mf4-p2-anchor-algo/
mf4-p2-anchor-algo.py + corroboration-output.txt): the p = 2
anchor algorithm vs the independent orders-×-t-maps brute
force — 353/353 agreement, 0 disagreements, over the census
grid (N ∈ {3,4,5} × T ∈ {N, N+2, N+4, N+6}, 25 instances
each), 45 all-distinct rational instances (denominators 1/3/7),
and 8 degenerate edges (constant multiset, multiplicity-3
infeasibility, mult-2×2, N = 3, consecutive integers, t²+t
structured, T < N, adversarial negatives).

**Consistency with the census:** the census's selectivity
(generic infeasibility) is consistent with P — selectivity of
an instance family is not hardness of the decision problem.
Both facts stand: generic multisets are infeasible at small T,
yet deciding feasibility is polynomial.

**The honest boundary (what remains OPEN):** (i) BINARY-T /
minimal-span: the algorithm is polynomial in the numeric value
of T, not its bit length; whether a feasible instance always
admits a solution with T* ≤ poly(N, log H) is OPEN for p ≥ 2
(for p = 1 the gcd construction proves the poly bound
explicitly — the minimal solution is constructible). (ii)
VARIABLE p: the enumeration is (NT)^{p+1}, exponential in p.
(iii) The approximate/total-description couplings (Q3) and
the lattice interaction (Q4) are untouched by this argument.

**Consequences for the frontier map:** the MF-4 Q1 hardness
hunt (2026-11-22 scan: SCOPED-NOVEL as a question) is CLOSED
WITHOUT FIRING — the posed bounded-T decision question
resolves P. MF-4's open residue after this: the binary-T
minimal-span sliver (nearest to the Borodin–Tiwari genre:
is the SMALL solution poly-bounded?), variable p, Q3, Q4.

## Empirical entry point

The H038 lane (embryonic, `hypotheses/
H038-joint-slicing-index-selection.md`) is the empirical entry:
the doc's first discriminating experiment (fixed vs learned
slicing × consecutive vs gap indices) with the MF-1 certificate
as the per-slicing screen and index costs charged per MF-3.
Fires after the current queue per the CPU policy.

## Nearest works + exact deltas (≥3, §29 rule 17)

1. **Multidimensional assignment problems** (the classical
   NP-hard family): own the assignment component's complexity
   shape. Delta: the polynomial-feasibility coupling and the
   total-description objective are not part of that family's
   object.
2. **Alternating minimization / ALS** (classical): owns the
   engine pattern (fix variables, solve subproblems). Delta:
   no global-optimality or complexity characterization is
   inherited — declared, not claimed.
3. **The ingested formulation doc** (research_two/… §4): the
   source of the joint formulation and the alternating sketch;
   its own scan found the joint (slicing × index) selection
   under total bits unresolved in the literature (2026-11-22
   scan, the H038 registration; verified first-hand where
   decisive).

**Verdict: OPEN, registered; the scan found no occupant of the
joint object; no theorem is claimed in this note.**
