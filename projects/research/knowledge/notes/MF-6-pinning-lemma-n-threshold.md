# MF-6 — The pinning lemma and the exact n-threshold: the mechanism of the toy-scale storage closures, mechanized

**Status:** FIRST-CLASS MATH NOTE (pure-math question, per the LINK
DIRECTIVE; no new probe). Answers the open question MF-5
registered ("is L1+L2 a theorem at this scale?") — answer: **the
"still loses" half is now a THEOREM for constant arms and an
exact identity + measured premise for learned arms; the
n-threshold corollary proves the closures are NOT small-n
artifacts.** Proof two hands (pencil) + machine-pinned; every
procedure below is fully specified and reproducible with seed
20261122.

## 1. Plain-language question and unit

*Why exactly did every structural storage scheme lose to the
generic coder on all 22 fight nets across all four lanes — and
can that be proved rather than merely observed?* Goal property:
**understanding** (the mechanism behind the four measured
closures — MF-5's L1+L2). Its outcome changes a decision: it
upgrades the four lane closures from empirical regularities to
principled results, and it sharpens the user-gated real-corpus
question to two measurable quantities (structure present × n
above threshold) instead of a vague "maybe scale changes
things".

Setting: the MF-5 accounting. A stream of M integers is priced
by the empirical-surprisal product form NR/DR with NR = M^M and
DR = Π_v c_v^{c_v} over the distinct symbols' counts c_v (all
arithmetic exact integers; byte lengths by integer-power
comparison — no floats anywhere). Two-part arms add parameters
quantized to the integer data lattice, charged fixed-width
min_bits ≥ 10, plus charged choice bits.

## 2. The pinning lemma (T1, PROVED)

**Lemma.** For any integer k, the map x → x − k is a bijection
on the symbols of a stream; the multiset of counts {c_v} is
invariant; hence NR and DR — and therefore the empirical
surprisal — are exactly invariant under integer shifts.

**Pinning.** The constant arm's single coefficient is quantized
to the integer lattice (the machinery's rint of the rational
mean), so every prediction Q̂_i = that integer, and the residual
stream is x_i − Q̂: an integer shift of the value stream. By the
lemma, its surprisal EQUALS the value stream's surprisal —
exactly, always, for every bag.

**Corollary (the constant arm can never win).** The constant
two-part length = value-stream surprisal + min_bits + choice
bits > value-stream surprisal. So the constant arm loses to a
value-surprisal coder by exactly its overhead, and to any
stronger baseline (the sorted-gap coder of P-Q, the per-layer
empirical entropy of P-J38, whenever those beat the whole-bag
value coder) by more. Machine-pinned: 5000/5000 random bags,
product-form equality under rint(mean)-shift exact; 5000/5000
under generic integer shifts.

This mechanizes — exactly — why step-p1 was P-Q's best arm and
lost uniformly by 2–3 B (its overhead), why G0 was P-J38's best
family and lost by 7–9 B, and why h0 dominated P-N4 and still
lost: **the simplest arm is the floor of the whole family
because it is the one arm whose residual stream is pinned
equal to the values'; every other arm can only differ by paying
more parameters against a residual stream it must first
concentrate.**

## 3. The tradeoff identity and the exact n-threshold (T2, PROVED)

**Identity.** A k-parameter arm with coefficient bits B_par and
choice bits B_ch beats the value coder on a bag iff

    log2(NR_res/DR_res) + B_par + B_ch < log2(NR_val/DR_val),

i.e. iff its residual-surprisal DROP exceeds its parameter +
choice bits. This is an exact accounting identity, not a
heuristic. (A bad fit can also spread residuals — then the arm
loses by MORE than its overhead; the identity still governs.)

**n-threshold corollary (all-distinct bags, exact fits).** If a
bag's n values are all distinct (DR_val = 1) and a fit is EXACT
(residual stream all one symbol: log2(NR_res/DR_res) = 0), the
win condition collapses to n·log2(n) > B_par + B_ch. For the
degree-1 arm (k = 2, min_bits = 10, no choice delta vs the
constant): n·log2 n > 20 ⇔ n^n > 2^20. Since 7^7 = 823 543 <
1 048 576 < 8^8 = 16 777 216, the boundary is EXACTLY n = 8.
Machine-pinned on affine bags (perfect structure, exact fit):
0/60 wins for every n ≤ 7, 60/60 for every n ≥ 8 — the analytic
boundary, sharp on both sides.

**The corpus placement.** The toy fight nets carry n = 19–25
values per bag — well ABOVE the n = 8 threshold. Therefore the
four lanes' uniform nulls are NOT small-n artifacts: had affine
(or higher-degree exact) structure existed in these bags, the
learned arms would have won. The entire content of the closures
is the measured premise — the bags have no such structure
(P-N1's census: zero exact-fit floors; P-W2: canonical orders
are curve-neutral; the values near-all-distinct) — and the
structureless case makes the drop ≈ 0: on random bags the
degree-1 win condition fired 0/4000 times.

## 4. What the four lanes' closures now ARE

| Before MF-6 (MF-5's statement) | After MF-6 |
|---|---|
| L1: the simplest arm is always the family's best — empirical | PROVED consequence of T1: the constant arm is the pinned floor; learned arms must concentrate residuals to differ, and on this corpus cannot |
| L2: residual streams stay near-all-distinct — empirical | the exact identity T2 + the measured premise (no structure) + the threshold corollary (n = 19–25 > 8 ⇒ structure alone would have sufficed to win) |
| "theorem at toy scale?" — open | answered: still-loses = theorem (constant arms, all baselines a fortiori); learned-arm failure = identity + premise; remaining empirical residue = the premise itself |

## 5. Scope and honest novelty placement

Scope: the MF-5 accounting, integer lattice, min_bits ≥ 10,
n ≤ 25 bags; no claim beyond. The shift-invariance of empirical
entropy is folklore-immediate (entropy is invariant under
bijections of the alphabet); the n-threshold is the elementary
inequality n·log2 n > B_par. **No novelty is claimed for either
in isolation.** The contribution is their exact role in the
total-description accounting: charging the shift as
fixed-width parameters turns a free invariance into a strict
dominance — which is precisely the mechanism the four lanes
measured, and which two-part MDL theory states asymptotatically
(Rissanen: regret vs n^{−k/2}·poly) but not as a finite-n
exact-identity with charged structure and lattice-quantized
parameters. Nearest works and deltas: as in MF-5 §6 (Rissanen
two-part MDL — asymptotic, unpriced structure; NeRN/PQF/SBS —
lossy, accuracy-accepted, no charged structure; R-D
partitioning — distortion objective).

## 6. Consequences

1. **MF-5's open question is discharged** (its §5 updated
   accordingly): the law is now theorem + identity + premise,
   with only the premise itself empirical.
2. **The real-corpus question is sharpened to two measurable
   quantities**: does the corpus contain structure a
   few-parameter curve can hit exactly or near-exactly (the
   premise), and are its bags above the n-threshold (trivially
   yes at real-net scale, where instead parameter
   AMORTIZATION over thousands of weights — absent from the
   toy accounting — becomes the decisive new term). The MF-1
   certificate remains the standing screen for the first
   quantity.
3. **The pinning lemma generalizes**: any two-part arm whose
   integer-quantized predictions form a bijection-preserving
   transform of the values (shifts, reflections) is pinned;
   the corpus fact that such arms topped every family is
   therefore not an accident of the fit search but a
   consequence of the accounting.

## ADDENDUM 2026-11-22 (same day, pencil-only) — the
## granularity corollary: the grouped lanes' fit mechanism was
## ceiling-limited at the measured n_g

The n-threshold analysis, applied per group, bounds the
grouped-lane closures' EVIDENCE POWER (an honest limitation,
not a retraction — the closures are exact as measured):

For a group of n_g points, the residual-surprisal DROP any fit
can achieve is at most the group's total value surprisal,
<= n_g·log2(n_g) (all-distinct worst case). P-J38's groups
carried n_g <= 6 (whole-mode 10) with per-group charged
structure = coefficient min_bits >= 10 + grid + family +
index-factor shares. So at n_g <= 6 the drop ceiling
(15.5 bits at n_g = 6; 6.75 at n_g = 3) sits below the
per-group charged structure (~21+ bits), and even an EXACT
one-coefficient fit could not have paid per group. The P-J38
null is therefore OVERDETERMINED for the drop mechanism: the
scheme as specified could not have rewarded group structure at
this granularity even had it existed. What the lane honestly
shows: the fully-charged grouped scheme loses as charged; it
does NOT show absence of weak structure in the values (that
is shown by P-N1's zero-exact-fit census at whole-bag scale).

The separate PARTITION mechanism (Σ_g group-surprisal vs
Σ_L layer-surprisal under the empirical coder — whose
stream-size sensitivity makes Σ_g n_g log2 n_g < n log2 n
possible in principle for all-distinct streams) was measured
directly: no partition gain materialized (the scheme lost by
uniform 7–9 B with all per-stream counts/structure charged),
so the many-stream charges dominate any nominal partition
saving. Registered as understood-by-measurement, not yet as a
theorem: a future note could formalize the empirical coder's
stream-size sensitivity (the log2(M) per-symbol term) and the
exact per-stream charge that neutralizes it in this
accounting.
