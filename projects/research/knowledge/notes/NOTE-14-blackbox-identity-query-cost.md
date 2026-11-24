# NOTE-14 — Black-box identity query cost: the 1/μ(D) law, the certificate gap, and the measured public-artifact discount

**Consolidation of the H048 thread** (hypotheses/H048-
blackbox-identity-query-cost.md, CONFIRMED (TOY) 2026-11-23)
per the §27 consolidation quota (second of the three notes due
for the newly confirmed threads; NOTE-13 covers H047).
Self-contained: every term defined on first use; every number
was read first-hand by the orchestrator from the probe output
(h048-full-output.txt) or produced by the probe's exact
arithmetic. Statuses are explicit; the elementary parts are
labeled elementary.

## 1. Plain-language question and the scale line-of-sight

**Question.** If two networks disagree only on a tiny region
of input space, how many test inputs must you evaluate before
you can tell them apart — and how much cheaper does identity
checking become if you have STORED the networks' region maps?

**Why it matters for the programme's objective.** Byte-
canonical forms (the storage line) are one way to make
identity checking cheap; black-box testing (the compute line)
is the alternative. This note prices the alternative exactly,
at a scale where the ground truth is certified: the result is
the programme's first measured INTERCHANGEABILITY datum between
stored structure and test computation (§26 rule 3), and it
quantifies what byte-canonicality is worth. Scale: TOY — the
frozen universe's certified region complexes on the pinned box
[−2, 2]²; no distributional claims beyond the stated sampling
model; real-net legs are user-gated and not attempted.

## 2. Definitions

- **Oracle access.** Query access to f and g pointwise (the
  value at any chosen input); no internal access. The region
  complex (the certified cell decomposition with per-cell
  affine terms) may be PUBLIC or ABSENT — two regimes,
  reported in separate columns, never mixed.
- **Disagreement set.** D(f, g) := {x ∈ box : f(x) ≠ g(x)} —
  at toy scale a finite union of cells, MEASURABLE EXACTLY.
- **μ(D).** The uniform (Lebesgue) measure of D on the box.
- **G-lattice and μ̂_G.** The uniform grid of G×G points on
  the box (G ∈ {100, 400, 800}); μ̂_G := the fraction of grid
  points in D — the only measurable proxy at finite G.
- **Expected vs worst-case cost.** E[#q] := expected number
  of i.i.d. uniform queries until a disagreement is found (a
  geometric random variable); the worst-case ADAPTIVE cost
  is a separate quantity (§7).
- **The pair spectrum.** (a) f-EQUAL pairs: six ν-family
  pairs (the frozen universe's ν-nets, spanning the phase
  classes), provably function-equal by the dupe-row
  cancellation f = ReLU(t) − ReLU(t) + ReLU(ReLU(y)) =
  ReLU(y), yet certified-structurally DIFFERENT wall
  complexes. (b) f-DIFFERENT large-μ pairs: pencil vs
  pencil2, pencil vs ν-net. (c) GRADED SLIVERS (manufactured,
  labeled as such): pencil2 vs pencil2 ⊕ bump_a with
  bump_a(x) = ReLU(x+a) − 2ReLU(x) + ReLU(x−a) — disagreement
  support the band |x| < a of width 2a, ANALYTIC μ(D) = a/2,
  for a ∈ {1/2, 1/8, 1/32, 1/128} (μ spanning three orders
  of magnitude with known truth).
- **Instrument.** Exact arithmetic throughout (per-layer
  integer scaling — the H047-P1 instrument pattern of
  NOTE-13; cross-multiplied integer comparisons; no
  floating point anywhere in a load-bearing comparison).

## 3. The elementary law (labeled elementary)

For i.i.d. uniform queries, the first disagreement arrives on
query q with P(q = k) = (1−μ)^{k−1}μ — a geometric
distribution — so **E[#q] = 1/μ(D)** exactly. This is
elementary mathematics (the folklore distinguishing bound's
geometric instantiation): each query hits D independently
with probability μ. The probe's contribution is NOT this law;
it is what the certified geometry adds on top (§4–§6): exact
μ per pair from certified or labeled geometry, the finite-G
aliasing law, the resolution floor, and the two structural
datums (blindness, discount). The law's content at toy scale:
whether SHAPE or POSITION of D ever enters beyond μ —
measured: they do not (no interior-shape term survived).

## 4. Machine-verified datums (probe H048-P1, 28.1 s, first-hand)

**(i) Identity blindness.** All 8 ν-nets: f = ReLU(y) EXACT
at every one of 160,801 grid points each (0 mismatches);
all 6 ν-pairs: 0 disagreements. **The datum: nets with
certified-DIFFERENT wall complexes and provably equal
functions have INFINITE black-box query cost — structural
distinguishability coexists with query-indistinguishability.**
No amount of testing separates what certified geometry
separates for free.

**(ii) The aliasing law.** μ̂_G → analytic μ = a/2 for every
width, error O(1/G); the coarse-grid error has BOTH SIGNS
from one mechanism (whole-column counting): overshoot when
the band straddles a grid column (a = 1/32 straddles x = 0:
μ̂_{100} = 0.0198 vs μ = 0.0156), undershoot when it hides
between columns (a = 1/128, see (iv)). Boundary terms only —
no interior-shape term survives.

**(iii) The law check.** Simulated E[#q]·μ̂ ratios 1.013 /
0.946 / 0.978 / 1.018 across the four widths (300 trials
each, 300/300 hits). The −5.4% at a = 1/8 is 0.93σ for 300
geometric trials — the preregistration's flat ±5% window was
under-wide at that μ (a calibration remark, booked openly);
all four are within 1σ. This check validates the disagreement
measurement itself (for i.i.d. queries the law is exact by
definition).

**(iv) The certificate gap — the sharpest number.** a = 1/128
at G = 100: μ̂ = 0 EXACTLY while μ = 1/256 — the disagreement
sliver hides entirely between grid lines. k grid agreements
at resolution 4/G certify NOTHING about features thinner
than the grid spacing; at G = 400 the same sliver is still
undercounted by 36% (0.00249 vs 0.00391). **Grid testing has
a resolution floor, and the floor is a boundary mechanism,
quantified.**

**(v) The public-artifact discount.** With the region
artifact public, every sliver is distinguished by ONE
deterministic evaluation (exact band-center values 71/48,
53/48, 97/96, 379/384); oracle-only expected costs: 4.0,
16.0, 61.6, 267.0 queries (matching 1/μ̂_{800} within 1σ).
**The measured STORAGE-vs-COMPUTE discount spans 2.6 orders
of magnitude at toy scale and grows without bound as slivers
thin.**

## 5. Honest scope

- The i.i.d. law (§3) is elementary; the record's surviving
  novelty is the certified-geometry datum structure: exact μ
  from certified complexes, the aliasing law with its
  one-mechanism explanation, the blindness asymmetry, the
  resolution floor, and the discount.
- Toy-scale only, under the STATED sampling model (uniform on
  the G-lattice, the continuous law as G → ∞). No
  distributional claims beyond it.
- The sliver pairs are manufactured and labeled as such —
  they are the law's ground truth, not a claim about trained
  nets.
- The smoke caught a bump-bias SIGN BUG (ReLU(x−t) needs
  bias −t; the first version centered the bump at −c); fixed
  and re-smoked before the fire — nothing was booked from
  the buggy run.

## 6. Nearest prior work and exact deltas (§29 rule 17)

1. **Teuber–Kleine Büning–Kern–Sinz (arXiv:2112.06582, ICTAI
   2021).** ε-equivalence of NNs is coNP-complete; geometric
   path enumeration for equivalence verification. Delta: the
   WHITE-BOX decision problem given both nets as circuits,
   vs our ORACLE query-cost axis — complementary (white-box
   hardness coexists with a clean black-box cost law).
   Verified first-hand at the abstract; cited as prior art,
   never re-derived.
2. **Blais–Kane, tight bounds for testing k-linearity
   (2012).** Ω(k) adaptive / 2k−o(k) non-adaptive query lower
   bounds for Boolean k-linear testing. Delta: discrete
   tolerance testing over F₂ vs our exact continuous
   piecewise-affine geometry with certified cells. Honest
   note: our i.i.d. law is the geometric instantiation of the
   folklore distinguishing bound — this entry frames WHY the
   datum structure, not the bare law, is the content.
3. **Grohe–Standke–Steegmans–Van den Bussche (ICDT 2025,
   arXiv:2408.10362).** Black-box (FO over the reals) vs
   white-box (weighted-graph FO(SUM)) query access to NNs —
   incomparable in general; their main result: white-box
   subsumes black-box for linear constraint queries over
   fixed-depth piecewise-linear FNNs. **Sharpened connection:
   their qualitative access-divide theorem is the ANCESTOR of
   our discount — this probe makes it quantitative and
   geometric per-pair.** Delta: expressive power of logics vs
   measured query-count separation for one decision problem.
4. **Schwartz–Zippel / polynomial identity testing.** Random
   testing cost governed by DEGREE for polynomials. Delta:
   for piecewise-affine nets the disagreement is geometric
   (measure and cell structure) — 1/μ(D) is the piecewise
   analogue of the degree story.

## 7. Open problems

1. **The adaptive oracle-only complexity (the thread's
   designed-but-unmeasured residue).** With the complex
   public, worst-case point location is binary search:
   O(log #cells) — designed, not yet measured. The honest
   open pair: worst-case ADAPTIVE oracle-only cost WITHOUT
   the artifact (is it also Θ(1/μ)-governed, or do adaptive
   probes exploit value information to beat it?).
2. **Real-net legs** (user-gated per STATE.md): does the
   blindness/discount structure survive when D is estimated,
   not certified?
3. **Cross-feeds.** H047's lift (NOTE-13) is the exact-
   arithmetic substrate the query simulations run on;
   H046's fingerprint-coarsening profile is the
   communication-side sibling of this storage-side
   valuation — together they are the boundary theory's two
   measured interchangeability datums.

## 8. Provenance

- Record: hypotheses/H048-blackbox-identity-query-cost.md
  (registration, scan verdict, probe preregistration with the
  five bars, results, rider-4 verification, promotion —
  read in full at consolidation).
- Probe: h048_probe.py (scratch, preserved with full output
  h048-full-output.txt under the session's temp artifacts);
  battery 28.1 s wall at nice 19.
- Booked: knowledge/LEDGER.md, H048 entries 2026-11-23
  (probe d5f9c98; promotion 6b2a6fc).

**Dated addendum (2026-11-23, post-P2): the open problem 1 pair
is closed.** H048-P2 (registration committed before the
instrument) measured both sides exactly. Public complex: the
optimal wall-test point-location depth equals ⌈log₂ #cells⌉ on
every certified pair measured (greedy matches optimal; every
probe and a 2601-point lattice check land cleanly) — the
"binary search" intuition is information-optimal at these
scales, kinked layer-2 boundaries included. Oracle-only
adaptive: the hull lemma (proved in the record — each
non-winning query shrinks the consistent-position hull by
strictly less than the band width on at most one end) gives
worst-case = ⌊1/μ⌋, and the machine confirms with zero slack:
{4, 16, 64, 256} at the four widths, each trace realized by an
exhibited member and exact forward passes. So the discount
table reads: i.i.d. 1/μ; adaptive ⌊1/μ⌋ (rounding, not order);
public ⌈log₂ #cells⌉ — the stored complex is worth an
unboundedly growing order factor against the BEST black-box
tester, not just the random one. Provenance update: the P1
scratch probe is now preserved verbatim as
audits/h048-blackbox-identity/h048p1_probe.py, with the P2
instrument, results, and full output in the same directory.
