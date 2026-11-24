# NOTE-16 — The certified recovery exchange rate: rebuilding a 1D piecewise-linear complex costs |S|+2 adaptive queries exactly, and storing it wins by orders of magnitude at coarse granularity

**Consolidated note (§30 rule 27) for the H050 arc, registered
→ amended → fired → landed 2026-11-23. Thread status: P1 LANDED
W + K-trigger (all legs green); the 2D and trained-net cases stay
excluded under the arXiv 2609.27241 hardness rider (P2+ only).
This note is the self-contained record: definitions, the
certificate and its proofs, the measured table, the
position-only law, prior work with exact deltas, and the
store-vs-rederive decision.**

## 0. The plain-language question and why the programme cares

**"A trained network's exact region structure (its walls and
every region's linear formula) can be STORED as data or
RE-DERIVED on demand by querying the network. Which is cheaper,
and by how much — and how much does querying cleverly
( adaptively) help over querying at random?"** Goal properties:
COMPUTE (query cost of certified recovery) and STORAGE (the
store-vs-rederive decision). Scale: toy — 1D projections of
manufactured ReLU networks with analytically known truths; the
granularity ladder D ∈ {1, 48, 96, 384} models corpus arithmetic
precision. No trained-net claim.

This is the recovery rung of H048's discount table (the
black-box identity rung measured 1/μ queries to TELL two nets
apart; this rung measures REBUILDING the full structure).

## 1. Definitions (self-contained; jargon expanded)

A **piecewise-linear (PL) function** on a box interval, say
[-2, 2], is a continuous function that is affine (of the form
x ↦ slope·x + intercept) on each piece of a finite partition of
the interval by **walls** (also called breakpoints — the
finitely many points where the slope changes). A ReLU network
with 1D input computes a PL function exactly over the rationals.

The learner's **class knowledge** (the only truth it gets): all
walls lie in the Farey-style candidate lattice
**S_net = {p/q ∈ (-2, 2) : q ≤ D_net}** — all reduced rationals
with denominator at most the granularity D. Two elementary
facts: adjacent candidates are ≥ 1/D² apart (min-gap), and the
lattice size |S_net| grows as Θ(D²) — concretely 3 (D=1),
2,847 (D=48), 11,223 (D=96), 179,759 (D=384).

The **lattice gaps** are the |S_net| + 1 open intervals between
consecutive elements of {-2} ∪ S_net ∪ {2}. A **membership
query** asks the network for f(x) exactly at a rational x; the
answer is exact. The learner must halt on its OWN certificate
and is checked against the analytic truth afterward (no
truth-peeking is possible in the instrument: the learner code
receives only (query, answer) pairs plus the lattice).

## 2. The certificate: version-space uniqueness via pinning

**The problem this solves.** Certifying a recovery EXACTLY
means proving no other function consistent with the answers
exists within the class. An intuitive rule — "a segment is
breakpoint-free if all its samples fit one line" — is UNSOUND
when a segment contains ≥ 2 candidates: explicit counterexample
(booked 2026-11-23 before any instrument existed): on the
3-wall pencil function with segment (-2, 2) and samples at
-1.7, -1.5, 1.3, 1.6 (all value 0, one common affine), every
candidate {-1, 0, 1} has ≥ 2 samples on each side, yet three
true walls sit inside. Per-side counting cannot see interior
pieces.

**The correct certificate.** A halted output is sound iff the
queries determine f uniquely among all class functions. Write
any consistent alternative as f' = f + h where h is PL, zero at
every query, with h's kinks in S_net. On the G = |S_net| + 1
lattice gaps, h is one affine per gap (2G unknowns), continuous
at the G - 1 shared candidates (G - 1 equations), and zero at
each distinct query point (one equation each). Soundness is
exactly "this linear system has only the zero solution".

**Rank lower bound (every strategy, adaptive included).** The
system has 2G unknowns; continuity supplies G - 1 equations;
full rank therefore needs ≥ G + 1 = **|S_net| + 2** independent
query equations. Any strategy halting with fewer distinct
queries admits a nonzero h — a wrong complex consistent with all
answers. Certified recovery of a D-granularity 1D complex costs
Θ(D²) queries for EVERY strategy: adaptivity cannot beat the
exclusion floor (a naive hope that adaptive bisection achieves
O(log D) exclusion is impossible — booked as the corrected
sketch-law).

**The operational pinning fixpoint (what the instrument runs).**
A gap is **pinned** when it has ≥ 2 distinct constraints among
{its own distinct query points, its boundary candidates' values
once known}; pinning determines its affine exactly (2-point
linear algebra) and marks both boundary candidates known.
Iterate to fixpoint. Halt = every gap pinned; walls = candidates
where consecutive gap affines differ in slope; terms = the
affines. Soundness: all-pinned forces f' = f on every gap.
Exactness of the halt: a stalled fixpoint leaves a maximal run
of unpinned gaps whose h-system retains dimension ≥ 1 (an
explicit deviation is constructible), so halting any earlier is
provably unsound — the fixpoint completion IS the earliest sound
moment. Consequence: no bisection/location phase exists, and
term-fitting is free (LOCATION = TERMS = 0 uniformly — the
detection/location/term phase split of the naive sketch
collapses).

**Position-only law.** Whether a gap pins depends only on the
query POSITIONS, never on the answers. The halt moment is a
pure function of (query stream, grid, lattice) — the answers
only fill in the affine values. Confirmed two ways (§4).

## 3. The arms and the measured exchange rate

**Arm A (adaptive, deterministic):** 5 initial queries at
{-2, -1, 0, 1, 2}, then repeatedly query the midpoint of the
leftmost unpinned gap. Midpoints of lattice gaps are never
candidates (a candidate strictly inside a gap contradicts
adjacency). Measured totals (exact data, all runs halted
certified with walls + terms matching the analytic truths):

| net (walls) | D | \|S_net\| | arm A | arm R | R / A |
|---|---|---|---|---|---|
| pencil2 (3 walls) | 1 | 3 | **5** | 5 | 1.0× |
| ν-1\|-7\|0 (1 wall) | 1 | 3 | **5** | 5 | 1.0× |
| bump-1/2 (6 walls) | 48 | 2,847 | **2,849** | 20,074 | 7.05× |
| bump-1/8 (6 walls) | 48 | 2,847 | **2,849** | 20,074 | 7.05× |
| bump-1/32 (6 walls) | 96 | 11,223 | **11,225** | 117,605 | 10.48× |
| bump-1/128 (6 walls) | 384 | 179,759 | 16,384 (cap) | 262,144 (cap) | — |

**Arm A meets the rank bound EXACTLY: A = |S_net| + 2 on every
completing net.** Mechanism (proved, and visible in the run
data): the 5 initial queries pin the three wall candidates'
values; the scan then spends one query per remaining gap except
the three gaps whose both boundary candidates are already
known, and the last gap completes from its end-point plus a
cascade — 5 + (G - 4) = G + 1. The adaptive arm is provably
optimal, and its optimality is exact, not asymptotic.

**Arm R (random, seeded i.i.d. uniform on the dyadic grid
k/2^20):** the same fixpoint evaluated incrementally; halt at
the first all-pinned moment. R pays a coupon-collector-style
overshoot — every gap, including the width-~1/D² sliver gaps,
needs 2 distinct hits — and the R/A ratio grows along the
D-ladder (7.05× at D=48 → 10.48× at D=96), consistent with the
sliver widths shrinking as 1/D².

**Cap-exhaustion at D=384 (honest data, no certified claim).**
Arm A exhausts its 16,384-query cap with a 16,379-gap pinned
prefix (no walls inside it — the scan walked a wall-free
prefix). Arm R exhausts 262,144 with 124,998/179,760 gaps
pinned. Neither recovers the complex; both report pinned
extents, and any wall readable between two adjacent pinned gaps
is soundly located (a true statement about f in that region).

**The unanticipated cap datum.** At D=384 within budget, arm R
soundly located ALL SIX true walls (as pinned-adjacent slope
changes) while arm A located zero. At binding budget the arms
trade certification-completeness against wall-discovery: the
scan optimizes full certification (unattainable at D=384) and
buys no walls; the i.i.d. coverage buys all walls but only
69% certification. Open residue (P2 material): the
budget-constrained wall-DISCOVERY problem — what is the optimal
strategy for locating walls when full certification is out of
reach — is not addressed by either arm and is not covered by the
rank bound, which governs only certified recovery.

## 4. The position-only law, confirmed twice

(i) **Function-independence:** same-granularity nets with
DIFFERENT wall sets (pencil2 vs ν; bump-1/2 vs bump-1/8) have
identical A and R totals. (ii) **Positions-only replay:** a
20-line scratch replaying the seeded draw stream on each lattice
with NO oracle and NO values — pinning decided purely by
constraint counts — reproduces every fired R total exactly: 5,
20,074, 20,074, 117,605, and the 124,998-pinned cap datum at
D=384. The certificate's cost is a property of the lattice, not
of the network.

## 5. Nearest prior work and the exact deltas (rule 17; scan
2026-11-23, SCOPED-NOVEL instance-level only)

1. **Black, "Actively Learning Halfspaces without Synthetic
   Data" (PMLR v336, 2026).** Tight Θ(D + log n) query bounds
   for halfspaces with normals from a known size-D set. DELTA:
   known-candidate orientations with a single hidden boundary;
   here the entire multi-wall complex (all breakpoints AND all
   affine terms) is recovered with an exactness certificate,
   and the bound is met exactly by a concrete protocol.
2. **arXiv 2609.27241, "On the Sample Complexity of Active
   Learning with Membership Queries" (2026).** Their Theorem 1
   gives a 4-piece continuous class where every
   membership-query algorithm needs polynomially many samples —
   the BINDING RISK FACTOR for class-level claims. DELTA: this
   note makes no class-level claim; it measures per-instance
   certified cost on benign-geometry families, exactly the
   regime their hardness does not touch.
3. **Nowak, "The Geometry of Generalized Binary Search"
   (arXiv 0910.4397).** Greedy query complexity ∝ metric
   entropy of the class. DELTA: instance-level
   certified-exact recovery of a concrete complex with the
   optimal constant, vs class-level entropy bounds.
4. **Hanneke–Yang, "Testing Piecewise Functions" (2018).**
   Active property testing (far-vs-k-piece decisions). DELTA:
   testing ≠ certified-exact recovery of the full complex
   including terms.
5. **Bshouty, "Exact learning from membership queries" (ALT
   2013 survey).** The interpolation/exact-learning framework.
   DELTA: this note supplies the concrete per-family
   measurement (with optimality proof) that the survey's
   programme calls for, in the certified-exactness currency.

## 6. The decision this changes: store vs re-derive

H048's discount table gains its recovery row. For a
high-granularity net (|S_net| ≈ 1.8·10⁵ at D=384), STORING the
complex — six walls plus seven affine terms, a handful of exact
rationals — beats certified RE-DERIVATION by four orders of
magnitude within any comparable budget (neither arm certifies
at 262,144 random or 16,384 adaptive queries). Certified
re-derivation is feasible exactly when |S_net| + 2 fits the
query budget, and then the adaptive arm is exactly optimal:
**re-derivation costs |S_net| + 2 membership queries, no more,
no less.** The naive hope that adaptivity yields an exponential
(exclusion-free) advantage is refuted by the rank bound: the
Θ(D²) exclusion floor binds every strategy, adaptivity buys
the constant, and the random arm additionally pays the
coupon-collector factor.

## 7. Limitations, honestly stated

Toy 1D manufactured families with known truths; no trained-net
and no 2D claim (the 2609.27241 Theorem-1 rider excludes them
pending P2+). Granularity models corpus arithmetic precision, a
modeling choice, not a measured property of trained corpora.
Arm R is a single seeded stream per net (the coupon-collector
law is read off the D-ladder, not off seed replicates). The
wall-discovery-at-cap datum is a single-net observation, booked
as a question, not a law. Artifacts:
audits/h050-active-recovery/ (skeleton with the pre-fire §8
amendment, h050p1_probe.py, results-h050p1.json,
scratch-position-only-replay.py, run output); record:
hypotheses/H050-active-recovery-region-complex.md.

## 8. DATED ADDENDUM (2026-11-23): the completeness price — the marginal cost of KNOWING there are no more walls (H050-P2, landed K-trigger)

The P1 law priced full certified recovery. P2 split that price
into two parts and measured the split exactly. Plain language:
**"You found the walls — cheaply, even. How much MORE does it
cost to KNOW you found them all?"**

**Definitions.** t_disc = the first query at which every true
wall is soundly located (both adjacent lattice gaps pinned, the
slope change read off the pinned affines — the same extraction
as P1's observed_walls, maintained incrementally at pin events,
soundness asserted continuously: located ⊆ true at every
event). t_cert = the halt (the pinning fixpoint) = P1's totals.
Δ = t_cert − t_disc (the COMPLETENESS PRICE); ρ = t_disc/t_cert
(the discovery fraction). The §8-amended skeleton books t_disc
exactly for both arms (skeleton-p2 §1–§7 as amended; the
instrument imports the frozen P1 probe and never edits it).

**The exact table** (results-h050p2.json; 6-wall nets at D ∈
{48, 96}, 3- and 1-wall anchors at D = 1; both arms; the R
stream seed-frozen): pencil2 both arms Δ = 0; ν A Δ = 1
(t_disc 4 of 5), R Δ = 0; bump-1/2 A 2,139/2,849 (Δ = 710), R
9,229/20,074 (Δ = 10,845); bump-1/8 A 2,139/2,849 (Δ = 710), R
10,790/20,074 (Δ = 9,284); bump-1/32 A 8,421/11,225 (Δ =
2,804), R 24,787/117,605 (Δ = 92,818); bump-1/128 (D = 384):
both arms cap-exhausted — A located 0 walls in 16,384 queries, R
located all 6 at t_disc = 217,576 = 83.0% of its 262,144 cap
(pinned 124,998/179,760; certification needs |S|+2 = 179,761,
unattainable — Δ honestly not bookable).

**The law (arm-conditional booking — the pre-committed K bar;
the frozen universal W failed honestly on two clauses: ρ is
NOT decreasing on arm A, and Δ = 0 at D = 1 fails on ν arm A).**

1. **Δ is LATTICE-DOMINANT on both arms at fixed wall count.**
   The completeness price grows with |S|, not with the walls
   found: arm A pays the right-of-rightmost-wall scan tail —
   exactly ~25% of the lattice at every scale (710/2,847 ≈
   2,804/11,223 ≈ 0.25) — because the rank bound forces the halt
   to pin every gap, including all lattice to the right of the
   last wall; adaptivity cannot waive it (the certificate IS
   the price). Arm R pays the lattice-wide coupon remainder,
   superlinear in |S| (4× lattice → 8.6× price).
2. **Discovery fractions are strategy-pinned.** ρ_A ≈ 3/4
   constant (the rightmost wall's candidate-order position — a
   geometric constant of this universe; the Δ = 0 anchor holds
   iff that wall abuts the scan's end: pencil2 yes, ν no —
   Δ = 1). ρ_R decreases along the D-ladder (1 → 0.46/0.54 →
   0.21): random querying finds all walls EARLY and spends the
   rest certifying.
3. **t_disc is NOT position-only** (9,229 vs 10,790 on
   same-D, different-function nets): the P1 position-only law
   covers the halt moment t_cert only. A measured boundary of
   the P1 law, stated here so it is not over-read.
4. **Discovery and completeness are different price classes**
   (the exploratory three-tier curve, now exact at its
   endpoints): at D = 384, all six walls are located at 83.0%
   of the random arm's cap while certified completeness needs
   |S| + 2 — a different order of magnitude; at small |S| the
   two prices coincide (Δ = 0 at D = 1 on three of four
   anchor cells).

**Decision served:** the discount table's discovery-vs-certainty
row is now exact data. An interpreter with a budget reads ALL
walls at ≤ 21% of certified cost (arm R, D = 96) or by the ~3/4
mark of the optimal scan — but NO strategy in the frozen family
converts discovery into certified completeness for less than
the lattice: **the price of certainty is the space you must
rule out, not the structure you found.**

**Nearest prior work and exact deltas** (per the rule-16a
P2-candidate scan, knowledge/frontiers/NOVELTY-SCAN-LOG.md, the
H050-P2 line):
1. **Graf–Thuot (NeurIPS 2026, arXiv 2605.13252)** —
   local-spacing budget terms carrying the wall-DISCOVERY cost
   message in the noisy piecewise-constant currency. Delta:
   they (and the changepoint-localization genre) localize a
   KNOWN COUNT of change points and never certify "there are
   no more"; the rank bound |S|+2 is exactly that missing
   certificate, and Δ is its marginal price — the unclaimed
   object this addendum owns.
2. **The membership-query/exact-learning line already carried
   in §5** (Black 2026 halfspaces Θ(D + log n); Bshouty's ALT
   2013 survey framework; arXiv 2609.27241's four-piece
   hardness) — these price full exact recovery (P1's currency).
   Delta: P2 splits that price at the discovery boundary and
   shows the two parts scale differently (walls vs lattice).
3. **The generalized-binary-search / coupon-collector line
   (Nowak 2009, arXiv 0910.4397)** — the random arm's halt law.
   Delta: GBS bounds query complexity by metric entropy of the
   class; the completeness price is measured per-instance and
   shown superlinear in the instance's own lattice, not the
   class entropy.

**Scope, honestly.** One frozen manufactured universe, six
nets, two strategies, a single seeded R stream (the D-ladder,
not seed replicates, carries the trends); the arm-conditional
booking is the honest strength — the universal reading failed
on the two clauses above, as the frozen bars predicted it
might. Artifacts: audits/h050-active-recovery/ (skeleton-p2
with the pre-instrument §8 amendment at commit 732d505,
h050p2_probe.py, results-h050p2.json, run output); record:
hypotheses/H050-active-recovery-region-complex.md (the P2
landing block).
