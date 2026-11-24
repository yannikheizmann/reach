# NOTE-12 — Quadratic placement at bounded integer positions: the binary-T problem, its proved laws, and why it stays open

**Consolidated note (§30 rule 27) for the MF-4 binary-T arc, 2026-11-22 → 2026-11-23. Thread status: PARKED (probe-4 disposition) with all findings frozen; this note is the self-contained record.**

## 0. The plain-language question and why the programme cares

**"Given a bag of numbers and a limit T, can you always place the
numbers at integer positions 1..T so that they all lie exactly
on one quadratic curve — and is deciding that computationally
hard, or is there a fast algorithm?"** Goal property: STORAGE
(the positions are the "index axis" of a sparse-index
description in the mother-formulation thread MF-4: if indices can
be forced short, index bits are compressible; if not, there is a
provable floor). Scale: mathematical/toy; no trained-net claim.

Origin: the unary-T version (T written in unary) was RESOLVED in
P by the determining-anchor theorem (below), so the honest
residue is the binary-T decision problem. After five design
passes and four probes, the arc's outcome is: a set of PROVED
laws about the structure of quadratic placements, a precise
complexity PIN (pseudo-poly upper, NP membership, no known QP
algorithm, no constructible hardness reduction), and a clean
OPEN PROBLEM stated at the end.

## 1. Definitions (self-contained)

Let S be a multiset of N integers, T ≥ N a bound, and p ≥ 1.
**FEAS(p, S, T)**: do integers 1 ≤ t_1 < … < t_N ≤ T and a
polynomial g ∈ ℚ[x] with deg g ≤ p exist such that the multiset
{g(t_i)} equals S? (If a solution exists for some T' ≤ T we say
feasible at T.) **Binary-T** is FEAS(2, S, T) with T given in
BINARY: the position range 1..T is exponentially larger than
the input's bit-length L ≈ log T + Σ log|v|. **Span** T*(S) :=
min{T : FEAS(2, S, T)} (∞ if none). If a value v₀ occurs
exactly twice, an **anchor** exists: the two v₀-positions r < s
give g(x) − v₀ = a(x−r)(x−s) (a quadratic with two roots at
r, s), i.e. every other value satisfies, in the integer
m-coordinate m = 2t − r − s with d = s − r ≥ 1:

  **B·Δ = m² − d² for every value difference Δ = v − v₀,
  where B = 4/a.**

**Normalization facts (elementary).** (i) A value of
multiplicity ≥ 3 makes the instance infeasible (a nonconstant
quadratic takes each value at most twice). (ii) Integrality:
m² − d² ∈ ℤ for all values, so BΔ ∈ ℤ for all Δ, i.e.
**B ∈ (1/G)·(ℤ∖{0})**, G = gcd of the nonzero Δ's (B may be
NEGATIVE: a < 0 is a downward parabola). (iii) All m's share one
parity (m ≡ r+s mod 2), are distinct, and the anchor occupies
m = −d AND m = +d. (iv) Positions in [1, T] ⟺ all m's fit in
ONE window of width exactly 2T − 2.

## 2. The proved laws

**Theorem 1 (unary resolution; second-handed ACCEPT
2026-11-22).** For every FIXED p, FEAS(p, S, T) with T in unary
is decidable in polynomial time O((NT)^{p+1}·poly(N, log H)), H
the value heights. Mechanism (the determining-anchor algorithm):
every feasible multiset either has a repeated value (an anchor
determining the candidate gap structure up to O(T^{p+1)
enumeration) or all-distinct values, where the value ordering is
forced by g's monotonicity segments and the placement reduces to
a bounded gcd-walk. Proof and machine record: the MF-4 note
("DATED RESOLUTION 2026-11-22"); exact decision oracle:
audits/mf4-p2-anchor-algo (independently audited).

**Lemma 2 (NP membership).** Binary-T ∈ NP. Witness: the
position-order permutation, the gap list (integers ≤ T, O(N log
T) bits), and (a, b, c) ∈ ℚ³ — the unique interpolant of any
three placed pairs, with Cramer height poly(N)·H·T³, i.e.
poly(L) bits. Verification is exact rational arithmetic. This is
nontrivial: the SPAN can be exponential in L ({0,0,1,D+1}-type
families), but the witness is the compact gap list, not the
position range. ∎

**Lemma 3 (bitonic order).** In any feasible placement, the
position-order sequence of values is bitonic: after deleting
repeated values it has at most one sign change. Proof: g is
monotone on each side of its vertex; positions increase. ∎
Consequence: the solver's freedom is a two-sided PARTITION of
the multiset (order within each side is forced by sorting).

**Lemma 4 (window law; machine-validated).** For a candidate
(B, d) satisfying all per-value conditions m² = d² + BΔ, the
minimal window width over all sign choices is
**W = d + max(d, M_out)**, where M_out is the largest |m| among
values with |m| > d ("outside" the anchor roots: above-anchor
values when B > 0, below-anchor when B < 0); no outside values
⇒ W = 2d. Proof: a window containing ±d has width ≥ 2d, and
with outside values present, putting them all on ONE side gives
width M_out + d, while any split gives max_pos + max_neg ≥
M_out + (smallest split-side |m|) > M_out + d since every
outside |m| > d; inside values never extend beyond ±d. ∎
Validation: 130/130 instances (including mixed-sign
inside/outside-flip stress cases) agree exactly with an
independent full sign/window enumeration, 12/12 with the
audited oracle. Realizability at bound T is therefore
CLOSED-FORM per candidate: W ≤ 2T−2, one parity, distinctness
(a repeated value needs both signs in-window; m = 0 for a
repeated pair kills the candidate).

**Lemma 5 (span laws for the family {0,0,1,k}; proved +
machine-pinned).** For every k ≥ 2: **T* ≥ ⌈√k⌉ + 1** (proof:
the repeated 0 forces g(x) = a(x−r)(x−s); then
|(u−r)(u−s)| = k·|(t−r)(t−s)| ≥ k, so the four positions have
diameter ≥ √k). For every ODD k ≥ 3: **T* ≤ k+1** (explicit
placement: 0s at 1 and 1+(k−1)/2, 1 at 2+(k−1)/2, k at k+1).
The top is machine-pinned at T* = k+1 for all 7 probed primes
(13, 17, 19, 23, 29, 31, 37; every minimal placement extracted
and verified exactly), the bottom approached by smooth
composites (36 → 10). Role, kept straight: this family is a
certified SPAN-GROWTH witness (no algorithm can enumerate
positions up to poly(log T)) — NOT a decision-hardness witness.

**Lemma 6 (the affine/quadratic dichotomy; measured).** Most
large-span instances are "affine-explained" (their minimal span
equals the p=1 gcd-walk bound, a poly-decidable quantity — 6/7
random absorption counterexamples), but {0,0,1,k} with prime k
is machine-certified GENUINELY QUADRATIC (curvature-mandatory:
the repeated value makes affine infeasible; all 7 minimal
solutions extracted with a ≠ 0). Certified examples: k = 13 on
g(t) = t²/12 − t/4 + 1/6 at positions (1, 2, 5, 14);
{0,0,18,32} needs a NEGATIVE leading coefficient:
g(t) = −2(t−1)(t−11) with 0, 0, 32, 18 at 1, 11, 9, 10
(B = −2: (−2)·32 = 6² − 10², (−2)·18 = 8² − 10²).

## 3. The negative map — why binary-T stays open

**(a) The arithmetic core is quasipolynomial (SQS).** With B
fixed, the conditions m² = d² + C_i (C_i = BΔ_i) form the
SIMULTANEOUS SQUARE-SHIFT problem SQS. SQS ∈ NP ∩ QP for
VARIABLE N: pick any two distinct C's; K = |C_i − C_j| =
(m_i − m_j)(m_i + m_j); enumerate the ≤ 2^{O(L/log L)} divisor
pairs of K (one subexponential factorization), each pinning
m_i; test all remaining conditions in poly time. Witness bound:
d = (g−f)/2 < min C_i/2 (from fg = C_i, f ≥ 1) — no
Pell-type blowup. Hence an NP-hardness proof for SQS would give
NP ⊆ DTIME(2^{polylog}), refuting ETH: the genre's hardness is
FACTORING-flavored, not NP-flavored (the bounded N = 1 variant
is already factoring-hard: D(4pq) = {pq−1, |q−p|}).

**(b) The naive QP lift of binary-T fails.** The B-freedom is
exponential: candidates are (B, d) with |B| ≤ ~4T²/Δ̄, d ≤ T —
~T² = 2^{2L} of them; B is FORCED to Θ(k) on certified
families ({0,0,1,13}: B = 48 = Θ(k) in the certified minimal
solution, and range constraints cap B at O(T*²) on any
minimal-span realization); factor-pair enumeration over one
difference gives ~T² log T candidates — no compression.

**(c) The d-normalization lemma is FALSE (measured).** One might
hope feasible instances always admit near-minimal solutions with
small anchor gap d. Measured on the full grid {0,0,a,b},
1 ≤ a < b ≤ 40, T = 30 (682 feasible instances): 165 have NO
candidate within W*+2 of the minimal window with d ≤ ⌈√W*⌉+2.
Mechanism: inside-type (B < 0) instances have no outside values,
so the window law forces W = 2d — the anchor gap IS the span;
worst witness (18, 19): W* = 58 with UNIQUE near-minimal d = 29.
So the d-loop is forced to Θ(T) = 2^{Θ(L)} on certified
families.

**(d) Fixed-d compression holds but is moot.** At fixed d, the
B's passing all square conditions are O(1)-thin (median ≤ 1,
max 6 for values ≤ 40; divisor-structured). So binary-T is
decidable in Θ(T)·poly(L) — pseudo-polynomial, the d-scan
dominating — but no lever compresses the d-scan itself.

**(e) The placement-pruning measurement.** Per-value arithmetic
is never empty (Pell abundance: on all 780 grid instances the
per-value candidate set is nonempty — the arithmetic core never
decides), while full realizability prunes ~89% of arithmetic
candidates (window/spread constraints do ≈22k of ≈24k kills;
parity ≈1.4k), and 98 instances are genuinely infeasible despite
up to 51 arithmetic candidates. Placement carries real content —
but per-candidate it is one closed-form line (Lemma 4), so the
content sits in the candidate SET, not in the check.

**The complexity pin (the arc's summary).** Binary-T is in NP,
decidable in Θ(T)·poly(L), not known to be in QP, with both
naive compression levers dead and no reduction constructible
with current tools. A hardness proof faces the ETH-type
obstruction through the SQS core; a poly algorithm must beat
the forced-Θ(T) d-scan by a route none of the five passes found.

## 4. Nearest prior works and exact deltas (≥3, per §29 rule 17)

1. **Borodin–Tiwari, Computational Complexity 1991** — decidability
   of sparse univariate interpolation existence; their open
   complexity questions are the genre precedent. Delta: they fix
   structural constraints on the polynomial; our unknowns are
   the POSITIONS (an exponentially-bounded index choice), and
   our p = 2 case is fully resolved for unary T (Theorem 1).
2. **Manders–Adleman, JCSS 16 (1978)** — αx² + βy = γ over ℕ
   NP-complete; x² ≡ α (mod β) NP-complete even with β factored.
   Delta: their intrinsic poly-bounded-solutions template is why
   our NP membership is nontrivial; but our arithmetic core is
   QP, so their hardness does NOT transfer — the reduction they
   enable remains unconstructed (and ETH-obstructed through
   SQS).
3. **Lagarias, FOCS 1982** — variable-dimension simultaneous
   Diophantine approximation is NP-complete. Delta: the genre
   precedent for variable-N number-theoretic decision problems;
   our simultaneous condition is square-EXACTNESS, which is
   divisor-structured and collapses to QP — the genre's hardness
   provably does not pass through it.
4. **Baker–Davenport 1969; Bennett 1998; Cipu–Mignotte;
   Togbé–He** — fixed-dimension simultaneous Pell: finitely many
   solutions, effectively computable (Baker/Thue), NOT
   bit-complexity-classified. Delta: we classify the
   fixed-constants core (QP) and bound its witnesses.
5. **The turnpike / partial-digest family** — multiset → point-set
   reconstruction, NP-hard variants. Delta: distance multisets,
   not value multisets under polynomial consistency; our
   problem's witness is the gap list (compact) either way.
6. **Przybyłek–Siedlecki 2025 (arXiv:2603.21008)** — NP-complete
   phaseless polynomial retrieval at FIXED rational nodes.
   Delta: fixed nodes and phase ambiguity; our positions are the
   unknown and no phase freedom exists.
7. **Dujella et al., D(n)-tuples** — existence/size bounds
   (M_n ≤ O(log|n|)); delta: sizes, never decision complexity.

## 5. Honesty rails (binding on any use of this note)

1. Mathematical/toy scale only; the STORAGE line-of-sight is the
   index-axis floor argument, not a trained-net result.
2. Machine evidence: the second-handed exact oracle
   (audits/mf4-p2-anchor-algo) + probe artifacts
   (audits/mf4-binaryt-hunt/, audits/mf4-binaryt-span-probe/);
   aggregate probe-3 counts carry provisional weight (recomputed
   in sample); all booked laws are proved or exactly verified.
3. No NP-hardness claim of any kind is made or implied; the ETH
   obstruction is an argument about the SQS core only.
4. The prime-pinning curiosity (T* = k+1 ⟺ prime?) is OPEN and
   plays no load-bearing role.
5. Dated corrections are preserved in the MF-4 note (probe-2
   display bug; pass-1 non-minimal-ordering cubic; the B-sign
   correction) — this note states only the corrected forms.

## 6. The open problem, and re-open conditions

**Open problem.** Decide FEAS(2, S, T) with T in binary in
time sublinear in T (ideally poly(log T)). Everything above
pins where a solution must live: outside the (B,d)-candidate
scan (both compressions dead), or through a genuinely new
structure. The thread re-opens on: (i) a third compression
lever for the candidate set; (ii) a cross-pollination datum
from another strand (e.g., H046's communication-complexity
partition tools, or H047's finite-field fingerprints, could
in principle recast the candidate search); (iii) the parked
N=2 factoring-flavored sub-question (is "divisor-sum sets of
C and K meet" decidable without factoring K?).
