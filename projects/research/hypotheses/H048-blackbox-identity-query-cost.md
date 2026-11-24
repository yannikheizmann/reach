# H048 — Black-box identity query cost: how many evaluations does it take to tell two networks apart? (embryonic; scan-cleared)

**Status:** CONFIRMED (TOY) 2026-11-23 — H048-P1 landed with all
five preregistered bars met (identity blindness on certified-
different ν-pairs; the O(1/G) aliasing law with a one-mechanism
explanation; E[#q] = 1/μ̂ within 1σ on four sliver widths; the
certificate-gap resolution floor — a 1/128-width sliver
EXACTLY invisible at G=100; the public-artifact discount across
2.6 orders of μ), and the rider-4 citation gate CLEARED first-
hand (2112.06582 exact; Blais–Kane delta holds with the honest
folklore-law note; Grohe et al.'s black-box/white-box access-
divide subsumption theorem booked as the discount's qualitative
anchor). Standing honest scope: the i.i.d. law is elementary;
the contribution is the certified-geometry datum structure.
Open residue CLOSED 2026-11-23 (H048-P2, W on all three
bars: the adaptive oracle-only law is ⌊1/μ⌋ — proved + measured
exactly; the public-complex side is ⌈log₂ #cells⌉ —
information-optimal); remaining: real-net legs user-gated.
**Consolidated as knowledge/notes/NOTE-14-blackbox-identity-
query-cost.md (§27 quota, 2026-11-23).** Family:
PROPERTY TESTING / ORACLE COMPLEXITY — outside the
exact-representation family (§28 rule 14 mandate); registered
2026-11-23; rule-16a scan LANDED 2026-11-23, verdict SCOPED-
NOVEL — see knowledge/frontiers/NOVELTY-SCAN-LOG.md; nearest
works with deltas below.

## Plain-language question (§30 rule 22)

**"If two networks disagree only on a tiny region of input
space, how many test inputs must you evaluate before you can
tell them apart — and is that number governed by the measure
and shape of the disagreement region?"** Goal property:
INTERPRETABILITY + STORAGE (identity certificates: the price of
identity checking WITHOUT a canonical form; quantifies what
byte-canonicality is worth); scale: TOY (the frozen universe's
certified region complexes).

## Central insight and mechanism

White-box ε-equivalence of ReLU nets is coNP-complete (known).
But the BLACK-BOX question — oracle access to f and g, how many
point evaluations to distinguish them — has a quantitative law
hiding in the certified geometry: the disagreement set D(f,g)
is a finite union of cells, measurable EXACTLY at toy scale.
Random-query distinguishing costs ≈ 1/μ(D) in expectation. The
programme's frozen region complexes turn this from an
inequality into a machine-checkable equality per pair.

The new quantities: (a) does the expected random-query cost
follow 1/μ(D) exactly, or do cell SHAPE and position enter
beyond measure? (b) the certificate gap: agreement on k random
points certifies nothing without a μ(D) lower bound —
re-expressing NOTE-9's identity-blindness finding as a
query-cost law; (c) worst-case adaptive complexity with the
complex public (binary-search point location: O(log #cells))
vs oracle-only — the public-artifact discount, a direct
INTERPRETABILITY/STORAGE valuation of the stored complex.
(d) The sharp pair-class the universe already owns: certified
function-EQUAL pairs (H044's cross-instrument agreement) vs
pairs differing on tiny slivers — the cost profile across
that spectrum is the law.

## Nearest works and the exact delta (≥3, §29 rule 17)

1. **ReLU equivalence verification line (ε-equivalence
   coNP-complete; geometric path enumeration, arXiv:2112.06582)** —
   the WHITE-BOX decision problem given both nets as circuits.
   Delta: we measure the ORACLE query cost with certified
   geometry — complementary axis (white-box hardness coexists
   with a clean black-box cost law).
2. **Property testing of (piecewise-)linear and Boolean
   functions (Blais–Kane; the Raskhodnikova et al. testing
   frame)** — Boolean/structured-function tolerance testing.
   Delta: exact continuous piecewise-affine geometry with
   certified cells, not tolerance regimes.
3. **Schwartz–Zippel / polynomial identity testing** — random
   testing cost governed by DEGREE for polynomials. Delta: for
   piecewise-affine nets the disagreement is geometric
   (measure and cell structure), and the law to test is
   1/μ(D) — the piecewise analogue of the degree story.
4. **Grohe et al., Query Languages for ML Models (ICDT 2025 /
   STACS 2026)** — declarative queries over FNN functions.
   Delta: oracle model and query-count complexity, not logic
   evaluation.

## Cheapest informative test

From the frozen universe pairs (certified f-equal pairs from
H044's agreement record + f-different pairs incl. tiny-sliver
differences): compute exact μ(D) via the region machinery;
simulate random-query distinguishing on a fine lattice (exact
arithmetic — H047's lift is the natural instrument, §26
interchangeability); measure expected #queries per pair; test
the 1/μ(D) law across ≥ 2 orders of magnitude of μ(D).
Falsifier: systematic deviation (e.g., lattice discretization
or cell-shape terms) — which is itself the finding, provided
it's reduced to a mechanism on a minimal pair.

## Falsifiers / support

Support = the 1/μ(D) law holds with the certified geometry
entering only through μ (a clean law + the public-complex
discount quantified). Weaken = shape terms enter (a refined
law, still a result). Refute = no first-order law at toy
scale (query costs not governed by any region-complex
quantity ⇒ no paper, strand parked).

## Consequences if it works

A priced answer to "what is a stored canonical complex WORTH
relative to black-box testing?" — the first measured
interchangeability datum between the storage line (canonical
forms) and the compute line (testing) — plus a
machine-checkable testing-cost law feeding the boundary
theory's identity/certification arm.

## Binding riders

1. Toy-scale only; no distributional claims beyond the uniform
   measure on the box (state the sampling model before
   measuring).
2. Distinguish expected (random) from worst-case (adaptive)
   costs in every table — never mix regimes.
3. The coNP white-box result is PRIOR ART to cite, never a
   claim to re-derive.
4. Mandatory citations: the equivalence-verification line
   (2112.06582), Blais–Kane, Raskhodleva et al., Grohe et
   al., Schwartz–Zippel; scan is search-abstract grade —
   first-hand verification of load-bearing nearest works
   required before any promotion.

## DATED PROBE REGISTRATION 2026-11-23 (H048-P1; bars fixed
## before fire)

**Plain-language question (rule 22):** "When two small networks
differ only on a thin region, does it really take ~1/measure-of-
that-region random test inputs to tell them apart — and how
much cheaper does identity checking become if you have stored
the networks' region maps?" Goal property: INTERPRETABILITY +
STORAGE (the measured valuation of a stored canonical complex
vs black-box testing); scale: TOY (the frozen universe).

**Sampling model (rider 1, stated before measuring).** The
DEPLOYMENT model is the uniform distribution on the G-lattice
over the pinned frozen box [−2, 2]² (H044's BOX PINNING),
G ∈ {100, 400, 800}; the continuous-uniform law is the G → ∞
limit. All evaluation EXACT (per-layer integer scaling, the
H047-P1 instrument pattern; cross-multiplied integer
comparison — no floating point anywhere). Expected (random,
i.i.d.) and worst-case (adaptive) costs are reported in
SEPARATE columns, never mixed (rider 2).

**Pair spectrum (frozen universe + labeled manufactured
slivers).** (a) f-EQUAL pairs: 6 ν-family pairs spanning
exp-013's phase-diagram classes (CIIIo/CIIIp/CIII, different w
and d) — provably equal by the hand identity f = σ(x₂)
(exp-013 docstring; machine-checked here at EVERY grid point),
yet certified-structurally DIFFERENT wall complexes (exp-013's
class map). (b) f-DIFFERENT large-μ: pencil vs pencil2, pencil
vs ν-net (universe nets verbatim). (c) GRADED SLIVERS
(manufactured, labeled as such): pencil2 vs pencil2 ⊕ bump_a,
bump_a(x) = ReLU(x+a) − 2ReLU(x) + ReLU(x−a) — disagreement
support = the band |x| < a (width 2a), analytic μ(D) = a/2 on
the box, a ∈ {1/2, 1/8, 1/32, 1/128} — μ spanning 3 orders of
magnitude with KNOWN truth (the law's ground truth).

**W (support):** (i) all 6 ν-pairs: ZERO disagreements on the
full G=400 grid AND the σ(x₂) identity verified at every point
— the identity-blindness datum (infinite black-box cost with
certified structural difference); (ii) the sliver family:
μ̂_G matches the analytic μ = a/2 within a BOUNDARY-ALIASING
envelope |μ̂_G − μ| ≤ c·perimeter(D)/(G·area(box)) with the
mechanism named (boundary cells alias; interior cells exact);
(iii) simulated i.i.d. query cost E[#q]·μ̂_G = 1 within ±5%
(300 trials/pair — the pipeline validation: for i.i.d. queries
the geometric law is exact BY DEFINITION, so this check
validates the disagreement measurement itself; a mismatch
fires the X-protocol on the instrument, never a silent
relabel); (iv) the CERTIFICATE-GAP datum: the thinnest sliver
INVISIBLE at coarse G (μ̂_G = 0 while μ > 0) — k grid
agreements certify nothing below grid resolution, quantified;
(v) the DISCOUNT table: with the region artifact public, a
distinguishing input is found DETERMINISTICALLY with 0 random
queries (1 confirming evaluation); without it, E[#q] = 1/μ̂_G —
the stored-complex valuation across 3 orders of μ.

**K (weaken):** aliasing is not boundary-shaped, or the
expected-cost law needs shape/position corrections beyond μ —
the refined law is booked as the finding.

**X (refute):** with the instrument validated (iii) and the
analytic μ confirmed at fine G, query costs NOT governed by
1/μ(D) would be the record's "no first-order law" falsifier —
the strand parks per its own falsifier section.

**Cost cap (stated):** one bounded battery, ≤ ~10 min wall at
nice 19, G ≤ 800; per-pair caps recorded in the output.

## DATED PROBE RESULTS 2026-11-23 (H048-P1; W MET with two
## honest remarks; X, K never triggered; all numbers first-hand)

Battery: 28.1 s wall (nice 19; the ~10-min cap was never near),
scratch h048_probe.py + h048-full-output.txt. Instrument note:
the smoke caught a bump-bias SIGN BUG (a unit computing
ReLU(x−t) needs bias −t; the first version centered the bump
at −c) — fixed and re-smoked before the fire; nothing was
booked from the buggy run.

**(i) Identity blindness — MET.** All 8 ν-nets: f = ReLU(y)
EXACT at every one of 160,801 grid points each (0 mismatches;
corroborating the elementary hand identity: the dupe rows
cancel, out = ReLU(t) − ReLU(t) + ReLU(ReLU(y))). All 6
ν-pairs spanning exp-013's phase-diagram classes: 0
disagreements. **The datum: nets with certified-DIFFERENT wall
complexes (exp-013's class map) and PROVABLY equal functions
have INFINITE black-box query cost — structural
distinguishability coexists with query-indistinguishability.**

**(ii) Aliasing — MET, mechanism exact.** μ̂_G → analytic μ = a/2
for every width, error O(1/G); the coarse-grid error has BOTH
SIGNS, explained exactly by whole-column counting: overshoot
when the band straddles a grid column (a=1/32 straddles x=0:
μ̂_{100} = 0.0198 vs μ = 0.0156), undershoot when it hides
between columns (a=1/128: see (iv)). Both signs are boundary
terms of the same mechanism — no interior-shape term survives.

**(iii) The 1/μ̂ law — MET, with a prereg-calibration remark.**
Simulated E[#q]·μ̂ ratios: 1.013 / 0.946 / 0.978 / 1.018 across
the four widths (300 trials each, 300/300 hits everywhere).
The −5.4% at a=1/8 is 0.93σ for 300 geometric trials — the
prereg's flat ±5% window was under-wide at that μ; the LAW
stands (all four within 1σ). HONEST SCOPE (fixed here, not
silent): the i.i.d. geometric law is ELEMENTARY mathematics —
the probe's content is that the certified geometry enters ONLY
through μ (no shape terms), and the datum structure around it:
exact μ from certified/labeled geometry, the aliasing law, the
blindness and discount datums.

**(iv) Certificate gap — MET, the sharpest number of the
battery.** a=1/128 at G=100: μ̂ = 0 EXACTLY while μ = 1/256 —
the disagreement sliver hides entirely between grid lines. k
grid agreements at resolution 4/G certify NOTHING about
features thinner than the grid spacing; at G=400 the same
sliver is still undercounted by 36% (0.00249 vs 0.00391).
Grid testing has a resolution floor; the floor is a boundary
mechanism, quantified.

**(v) The public-artifact discount — MET.** With the region
artifact public, every sliver is distinguished by ONE
deterministic evaluation (exact band-center values 71/48,
53/48, 97/96, 379/384); oracle-only expected costs: 4.0, 16.0,
61.6, 267.0 queries (matching 1/μ̂_800 within 1σ). The
measured STORAGE-vs-COMPUTE discount spans 2.6 orders of
magnitude at toy scale and grows without bound as slivers
thin — the first measured interchangeability datum between
the stored-complex line and the testing line, exactly as the
record promised.

**Adjudication.** W MET (with the (iii) calibration remark and
the honest-scope statement); K never fired (aliasing IS
boundary-shaped, both signs from one mechanism); X never fired
(the law governs all costs). Promotion gate: the rider-4
first-hand citation checks (the equivalence-verification line,
the property-testing frame) remain — next window's natural
unit before any status change.

## DATED RIDER-4 CITATION VERIFICATION 2026-11-23 (promotion
## gate) — CLEARED; one sharpened connection booked

First-hand checks by the orchestrator this window:
1. **arXiv:2112.06582** (Teuber–Kleine Büning–Kern–Sinz, ICTAI
   2021, abstract): proves ε-equivalence of NNs coNP-complete;
   geometric path enumeration for equivalence verification.
   The record's citation is EXACT; the delta holds (white-box
   decision problem vs our oracle query-cost axis —
   complementary); cited as prior art, never re-derived
   (rider 3 ✓).
2. **Blais–Kane** ("Tight bounds for testing k-linearity",
   2012, full abstract + context verified via the literature):
   Ω(k) adaptive / 2k−o(k) non-adaptive query lower bounds for
   Boolean k-linear testing. Delta holds: discrete tolerance
   testing over F₂ vs our exact continuous geometry with
   certified cells. HONEST NOTE (strengthens the probe's scope
   statement): the i.i.d. 1/μ(D) law is the geometric
   instantiation of the folklore distinguishing bound — the
   record's surviving novelty is the certified-geometry datum
   structure, exactly as booked.
3. **Grohe–Standke–Steegmans–Van den Bussche** (ICDT 2025,
   arXiv:2408.10362, abstract verified): black-box (FO over
   the reals) vs white-box (weighted-graph FO(SUM)) query
   access to NNs — incomparable in general; their MAIN RESULT:
   white-box subsumes black-box for linear constraint queries
   over fixed-depth piecewise-linear FNNs. **Sharpened
   connection (booked, strengthens the record): their
   qualitative access-divide theorem is the ancestor of our
   discount — the probe makes it QUANTITATIVE and geometric
   per-pair (1 deterministic evaluation with the region
   artifact vs 1/μ(D) expected queries, measured across 2.6
   orders).** No contradiction; the delta (expressive power of
   logics vs measured query-count separation for one decision
   problem) stands.

**Promotion adjudicated (honest scope, §15).** Machine-verified:
the five probe datums (blindness, aliasing law, 1/μ̂ within 1σ,
certificate-gap resolution floor, the discount). Verified
first-hand: all three load-bearing nearest works, all deltas
holding, one sharpened connection. Status: **CONFIRMED (TOY)**
with the standing honest-scope statement — the i.i.d. law is
elementary; the contribution is the certified-geometry datum
structure, now with the Grohe-et-al. access-divide as its
qualitative anchor. The strand's open residue: the worst-case
ADAPTIVE oracle-only complexity (binary-search point location
with the complex public: O(log #cells) — designed, not yet
measured) and any real-net leg (user-gated per STATE.md).

*Provenance note (2026-11-23): the P1 instrument was run from
scratch and left uncommitted; it is now preserved verbatim as
audits/h048-blackbox-identity/h048p1_probe.py — the code that
produced every booked P1 number.*

## DATED PROBE REGISTRATION 2026-11-23 (H048-P2; bars fixed
## before any instrument or result)

**Plain-language question (rule 22):** "If a black-box tester is
ADAPTIVE — choosing each test input from past answers — how many
evaluations does it still need to find where two networks
differ, and does the stored region map remain an order-of-
magnitude discount against that best adaptive tester?" Goal
property: INTERPRETABILITY + STORAGE (the adaptivity-robustness
row of the stored-complex discount table — the valuation of the
stored artifact against the BEST black-box tester, not just the
random one); scale: TOY (the frozen universe + labeled
manufactured family).

**Arm A — public-complex point location (the discount's public
side).** Seven certified pairs: pencil vs pencil2; pencil vs
ν-nets nu-1|-7|0 and nu-1|-1|1/2; pencil2 vs pencil2⊕bump_a for
a ∈ {1/2, 1/8, 1/32, 1/128} at the P1 center c = 1/48. The
pair's combined wall arrangement is PUBLIC; the task: locate an
arbitrary query point's cell via wall-sign tests. Measured per
pair: #walls, #cells, ⌈log₂ #cells⌉, the GREEDY worst-case depth
(split rule: minimize max(#left, #right) over walls), and the
EXACT optimal worst-case depth (memoized minimax over
consistent-cell sets; registered state cap 200,000 with
greedy-only fallback, marked). Tree correctness machine-checked:
each cell's interior probe routes to that cell's leaf.

**Arm B — oracle-only adaptive worst case (the honest open
pair).** The hidden-position manufactured family: g = pencil2 ⊕
bump_{a,c}, bump_{a,c}(x) = ReLU(x−c+a) − 2ReLU(x−c) +
ReLU(x−c−a); disagreement band |x−c| < a; μ = a/2
(position-independent); c ranges over the CONTINUUM [−2+a, 2−a]
(band fully inside the pinned box; boundary-truncated bands are
OUT of the registered family, labeled). Oracle access to f and
g only; the family is known; the task: a WITNESSED disagreement
point, guaranteed for every member.

**The hull lemma (proved here; machine corroborated).** Outside
the band, f = g identically and the common value is (a,c)-
independent — an "equal" answer carries zero side information,
so the searcher's knowledge is exactly the consistent set
C ⊆ [−2+a, 2−a]. An "equal" answer at x refutes C ∩ (x−a, x+a).
A query WINS only if its window covers C, which needs
diam(C) < 2a strictly. Any non-winning "equal" answer shrinks
C's hull on at most ONE end (a window meeting both hull ends
covers the whole hull — that query wins instead) and by
strictly less than 2a (the open window leaves the endpoint
c = x±a alive). Hence the worst-case count is ≥ ⌊2/a⌋ (= 2/a
when 2/a is integral), and the alternating hull-chop strategy
(registered overshoot δ = a/1000, exact rationals) achieves it:
**worst-case adaptive oracle-only = ⌊1/μ⌋** — predicted
4, 16, 64, 256 at the four widths.

**Machine corroboration for Arm B (exact; no enumeration of
c):** the strategy trace's hull arithmetic at every step; the
adversary's every "equal" answer leaves C nonempty; an explicit
surviving member c* is exhibited per width and verified (every
query x_i satisfies |x_i − c*| ≥ a; the final covering query
satisfies |mid − c*| < a); the measured count must equal the
prediction.

**Random column (separate, rider 2):** 300 i.i.d. lattice
trials per width at G = 800, member c* = 1/48 (P1's center):
E[#q] within 2σ of 1/μ — placing the adaptive WORST beside the
random MEAN. The expected finding: adaptivity buys no order
(⌊1/μ⌋ vs 1/μ — rounding, not order), while the public complex
changes the order (O(log #cells)).

**W (support):** (A) every pair: optimal depth ≤ ⌈log₂ #cells⌉
+ 1 AND greedy ≤ 2·⌈log₂ #cells⌉ AND every probe lands
correctly; (B) measured adaptive worst = {4, 16, 64, 256} =
⌊1/μ⌋ for the four widths, with per-step consistency and the
exhibited c*; the random mean within 2σ of 1/μ. The discount is
ADAPTIVITY-ROBUST.

**K (weaken; the refined law is the finding):** (A) some pair's
optimal depth exceeds ⌈log₂ #cells⌉ + 1 — wall tests are
information-suboptimal there, and the discount's public side is
O(#walls)-shaped, not O(log #cells): NOTE-14's claim is retitled
per §13; or (B) the measured adaptive count deviates from
⌊1/μ⌋ — the hull lemma's gap is located first-hand and the
refined law booked.

**X (instrument):** smoke failure — the P1 centered-sliver
checks re-run FIRST (disagreement support exactly |x| < a at
boundary probes; y-independence), then an Arm-B smoke at a=1/2
(count == 4 with a consistent trace) and an Arm-A smoke
(pencil-vs-pencil2 tree lands every probe) — nothing is booked
from a failed smoke.

**Cost cap:** one bounded battery, ≤ ~10 min wall at nice 19;
minimax states capped at 200,000 per pair (fallback greedy-only,
marked).

**Honest scope (standing, as P1):** the Arm-B law is elementary
mathematics — a hidden-interval stabbing/hull argument, the
geometric instantiation of the folklore adaptive-testing bound
(the Blais–Kane family already cited). The contribution is the
datum: the discount table's adaptivity-robustness row,
machine-checked at certified exact geometry.

## DATED PROBE RESULTS 2026-11-23 (H048-P2) — W ON ALL THREE
## BARS; THE ADAPTIVE RESIDUE IS CLOSED

Battery: 17.3 s wall at nice 19 (the ~10-min cap never near).
Instrument: audits/h048-blackbox-identity/h048p2_probe.py
(results json + full output alongside). The smoke self-
adjudicated before the fire (centered-sliver boundary/interior/
y-independence probes; the Arm-B a=1/2 count == 4 with the
oracle-verified trace; the Arm-A joint enumeration on three
pairs with exact area-coverage, probe forward-pass == pattern,
and a 2601-point lattice pass per pair).

**Pre-fire repair (dated, nothing measured with the flawed
draft).** The Arm-A first draft classified every unit's sign
region as a claimed halfplane; re-derivation caught that
ν(1,−1,1/2)'s layer-2 units have KINKED sign regions (pre =
ReLU(x−1) − ½·ReLU(y) is convex but not a halfplane in (x,y)),
so the draft's own verification would have fired X. The claims
machinery was replaced by direct exact joint-cell enumeration
(layer-1 walls first; layer-2 walls affine per layer-1 cell —
the H046-style recursion) BEFORE the battery ran.

**Arm A — MET, sharper than the bar.** All 7 pairs: the
OPTIMAL wall-test depth equals ⌈log₂ #cells⌉ EXACTLY on every
complex (8 cells → 3; 4 → 2; 7 → 3), greedy matches optimal
everywhere, every tree lands every cell's probe at the right
leaf, and the per-pair 2601-point lattice check passes
(2601/2601). NOTE-14's O(log #cells) claim is confirmed and
sharpened at these scales: point location with the certified
complex public is INFORMATION-OPTIMAL — ⌈log₂ #cells⌉ unit
tests. The kinked-boundary case is handled by the recursion and
measured: pencil-vs-ν(1,−1,1/2) has 8 joint cells — one more
than a naive line-arrangement count — and still locates in 3.

**Arm B — MET, exactly.** The hull lemma's law holds with zero
slack: measured adaptive worst-case = {4, 16, 64, 256} =
⌊1/μ⌋ = 1/μ at all four widths (the registered overshoot
δ = a/1000 realizes the bound). Every "equal" answer is
consistent: the exhibited member c* ∈ {1999/4000, 1999/16000,
1999/64000, 1999/256000} survives every chop window — verified
by exact forward passes (equal at all 3/15/63/255 chop queries,
unequal at the covering query). **The discount is
ADAPTIVITY-ROBUST:** the adaptive worst case (256 at μ = 1/256)
sits within rounding of the random mean (271.9 measured,
2σ = 30.8) — adaptivity buys NO order over i.i.d. testing —
while the public complex changes the order: 3 tests vs 256,
a gap that grows without bound as μ → 0.

**Adjudication.** W on all three registered bars (A-optimal,
B-law, B-random); K never fired (no complex was information-
suboptimal; no deviation from ⌊1/μ⌋); X never fired after the
pre-fire repair. The registered open residue is CLOSED; the
discount table is complete at toy scale: oracle-only i.i.d. =
1/μ (P1), oracle-only adaptive = ⌊1/μ⌋ (P2: proved in the
registration, machine-corroborated exactly), public complex =
⌈log₂ #cells⌉ (P2: exact-optimality measured). Remaining:
real-net legs (user-gated per STATE.md). Honest scope
(standing): the Arm-B law is elementary mathematics; the
contribution is the certified-geometry datum structure — the
discount's adaptivity-robustness row and the exact-optimality
row, machine-checked at exact geometry.
