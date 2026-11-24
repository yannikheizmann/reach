# H050 — Active recovery of the region complex: the exchange rate between storing structure and re-deriving it (embryonic; scan verdict SCOPED-NOVEL, instance-level only)

**Status:** EMBRYONIC (registered 2026-11-23; §28-C generation
batch, record 2 of 3). Family: EXACT LEARNING / active learning
with membership queries — outside the exact-representation
family (§28 rule 14), and distinct within the query-cost space
from H048's property-testing family: H048 asked "is THIS net
that net" (identity testing); this record asks "rebuild the
WHOLE complex" (interpolation/exact recovery), the natural next
rung of the discount table. Rule-16a scan LANDED 2026-11-23
(queries phrased from the claim: "reconstructing piecewise
linear function membership queries"; sources.md checked): verdict
**SCOPED-NOVEL — instance-level only**; the class-level
membership-query landscape is heavily occupied and one of its
results is a BINDING RISK FACTOR (nearest work 2). NOVELTY-SCAN-
LOG entry booked alongside this record.

## Plain-language question (§30 rule 22)

**"H048 closed the identity table: telling two nets apart costs
1/μ queries (adaptivity buys only rounding), while a public
complex answers point-location in ⌈log₂ #cells⌉. But RECOVERING
the complex from scratch — certifying every wall and every
cell's affine term exactly — is a different quantity. How many
certified evaluations does full recovery take on the corpus
nets, and does adaptivity help here as it did (only partly)
for identity? The answer is the exchange rate between STORING
the complex and RE-DERIVING it on demand: it decides when
storage is pointless."** Goal property: COMPUTE (query cost of
structure recovery) + STORAGE (the store-vs-rederive decision).
Scale: toy (corpus nets + manufactured families with known
complexes; minutes-to-hours exact computation).

## Prior work and the honest novelty position (scan
2026-11-23; orchestrator-verified at the abstracts via the
search results)

1. **Black, "Actively Learning Halfspaces without Synthetic
   Data" (PMLR v336, 2026).** Tight Θ(D + log n) for halfspaces
   whose normals come from a known set of size D; optimal
   O(d + log n) for decision stumps. DELTA: known-candidate
   normals, single orientation; our walls have unknown
   real-valued normals inside an arrangement with per-cell
   affine payload.
2. **arXiv 2609.27241, "On the Sample Complexity of Active
   Learning with Membership Queries" (2026).** Membership
   queries give 2D halfspaces exponential rates; intervals
   stay hard. **BINDING RISK FACTOR — their Theorem 1: a
   continuous class with exactly FOUR linear pieces for which
   any membership-query algorithm needs polynomial sample
   complexity. PWL recovery can be genuinely hard at class
   level.** DELTA therefore: this record makes NO class-level
   claim; it measures per-instance certified recovery cost on
   μ-separated corpus families, where the wall geometry is
   benign by construction (trained nets, the H048 currency).
3. **Nowak, "The Geometry of Generalized Binary Search"
   (arXiv 0910.4397).** GBS: greedy query complexity ∝ metric
   entropy of the hypothesis class. The framework the adaptive
   arm instantiates; DELTA: instance-level certified-exact
   recovery of a concrete complex vs class-level bounds.
4. **Hanneke–Yang, "Testing Piecewise Functions" (2018).**
   Active/passive property testing of k-piecewise functions on
   the line (far-vs-k-piece decisions). DELTA: testing ≠
   certified-exact recovery of the full 2D complex + terms.
5. **Bshouty, "Exact learning from membership queries" (ALT
   2013 survey).** The interpolation/exact-learning framework
   H048-P1 already sits in. DELTA: this record supplies the
   concrete per-family measurement the survey's programme calls
   for, in the certified-exactness currency.
6. In-repo: H048-P1/P2 (the identity table this generalizes);
   H012 (arrangement-identification query complexity — the
   dormant ancestor; its LDT-line citation obligation carries
   over to any prereg).

**The unclaimed delta:** certified-exact recovery of the full
region complex (wall set AND per-cell affine terms, exact
rational arithmetic, certified complete when the decoder halts)
measured per-instance against the exact 1/μ random law, with
the DETECTION-vs-LOCATION split made explicit (certifying a
wall exists vs pinning it to certified precision) — no such
per-instance measurement exists for the corpus families.

## Cheapest informative test (probe design sketch; no
## instrument exists yet)

Universe: the H048 pair universe + ~6 corpus nets with frozen
complexes (walls, terms, μ all exactly known). Arms:
(a) RANDOM recovery — sample until the induced complex
stabilizes and is certified equal to the truth; measure queries.
(b) ADAPTIVE recovery — GBS-flavored + hull-chop-flavored
strategies (adaptive boundary search along lines once a
disagreement is found; term-fitting inside certified cells).
Measure per net: total certified queries, split into
detection / location / term-fitting phases. Predicted law to
test: adaptive ≈ Θ(#walls · log(1/μ)) vs random ≈ Θ(#walls/μ)
(location is where adaptivity CAN pay, unlike H048 identity
where it couldn't). The probe measures which regime holds.

## Support / weaken / refute (rule 21: the outcome changes a
## decision)

- **W (support):** a clean separation lands (e.g., the
  log(1/μ)-vs-1/μ law) → DECISION: the store-vs-rederive
  exchange rate is now a measured curve; for nets whose
  recovery cost ≪ storage bits, storage is pointless — the
  discount table gains its recovery row.
- **K (weaken):** adaptive ≈ random on some families (the
  2609.27241 hardness phenomenon showing up per-instance) → the
  honest boundary datum: recovery is identity-hard at instance
  level too; storage retains its value there.
- **Refute-as-a-contribution:** no strategy can beat 1/μ per
  wall even for location (the hull lemma extends) → books the
  stronger negative law.

## Failure cases and honest risks

The 4-piece counterexample of 2609.27241 is the standing warning
that PWL recovery may be polynomially hard even when identity
is easy — the probe must treat per-family blowup as a live
outcome, not a bug. Thin slivers/near-parallel walls stress
detection. No completeness claim beyond halted-and-certified.

## Binding riders (from the scan; a prereg must carry all)

1. Mandatory citations: Black (PMLR v336 2026), arXiv
   2609.27241 (WITH its Theorem-1 counterexample quoted as the
   risk factor), Nowak (0910.4397), Hanneke–Yang, Bshouty
   (2013), plus H012's LDT-line citation obligation.
2. Instance-level claims only; NO class-level recovery
   theorem.
3. Recovery certificates must be exact-rational; "halted =
   certified equal" is the only completion criterion.
4. Carry H048's μ definitions verbatim; no re-derivation drift.

## Line of sight (§30 rule 25)

This unit moves COMPUTE and STORAGE jointly: it completes
H048's discount table with the recovery row — the exchange rate
that decides when storing the complex is pointless because
re-derivation is cheaper. Toy scale; minutes-to-hours; the
H048 instrument's evaluators are directly reusable.


## DATED DESIGN NOTE 2026-11-23 — H050-P1 shaping (no bars
## frozen yet; no instrument exists; this note records the
## first-hand design decisions reached so the eventual
## preregistration starts from a probed base, not a blank page)

**Scope decision (provisional):** P1 reduces to the certified
exact recovery of a 1D piecewise-linear complex on the
H048-P1 manufactured family (pencil2, the four pencil2+bump
sliver nets at widths 1/2, 1/8, 1/32, 1/128, and ν-1|-7|0
axis-swapped — all functions of x alone), on the box
interval, from exact point queries. The multi-wall trained
nets are EXCLUDED from P1: the 2609.27241 Theorem-1 hardness
warning applies with full force to version-space methods
over multi-wall complexes (the candidate space exponentiates
in #walls); they enter at P2+ only if the 1D exchange rate
lands cleanly.

**The candidate-class framing (the key move):** exact
recovery from finitely many queries is impossible over
arbitrary PL functions (H048-P1's identity blindness), so
the learner is given the standard exact-learning knowledge:
breakpoints lie in the frozen candidate set S_net = {p/q ∈
[-2,2] : q <= D_net}, with D_net = the family's true
denominator bound (the corpus granularity — the same
knowledge H048-P1's μ-hat used). Two consequences, both
honest:

1. **The exclusion-granularity term.** Certifying a segment
   EMPTY (no breakpoint) requires excluding every candidate
   inside it: a segment is certified affine iff its sample
   set is globally affine-coherent AND has >= 2 samples on
   each side of every candidate in it (with < 2 per side,
   two distinct pieces can still pass through all samples —
   pinned by hand; with >= 2 per side and global coherence,
   the two pieces share 2 points each and must coincide).
   The random arm pays exclusion at candidate density —
   Θ(|S_net|)-ish samples — the adaptive arm pays it at
   log: quartile-recursion certifies an empty segment in
   O(log(range/min-candidate-gap)) queries, since each level
   excludes the interior candidates by hull-coherence and
   recurses only into the two end-gaps.
2. **The confound.** For the bump family the exclusion term
   (D ~ lcm(48,128) = 384 → |S| ~ D^2-scale) dominates the
   detection term (1/μ ~ 128) for the random arm — the
   record's sketch-law (R ~ #walls/μ vs A ~ #walls·log(1/μ))
   CONFOUNDS the two. The probe must therefore MEASURE THE
   PHASE SPLIT (detection / exclusion / location / terms) —
   the sketch-law gets tested per phase, and the exclusion
   term is a genuine part of the exactness currency, not an
   artifact to hide.

**The two arms (protocol skeleton, not yet frozen):**
- Arm A (adaptive): quartile-recursion segment certification
  (3 queries per level; empty segments recurse to
  candidate-free gaps); on a straddle, bisection along the
  segment brackets the crossing to width < 1/(2 D^2·range),
  where Farey/continued-fraction uniqueness pins the exact
  candidate — located exactly, certified by the learner's
  own uniqueness argument, never by truth-peeking; terms by
  linear algebra (3 samples per piece) + global consistency
  with every sample. Halt = full certificate.
- Arm R (random): seeded-i.i.d. queries (deterministic given
  the seed); the SAME certificate criterion evaluated on the
  growing sample set; halt = the sample set first certifies.
- Legs (candidate): recovered complex == frozen truth
  (probe-side check of the learner's certificate-bearing
  output); determinism; P-DET; the 1/128 sliver either
  recovered-within-cap or honestly missed (both are data);
  per-phase query accounting reported.

**Predicted shape (to test, never to assume):** Arm A ~
O(#breakpoints · log D + log D) queries; Arm R ~
Θ(|S|-exclusion + 1/μ-detection); the exchange rate
exponential in the denominator depth — the query-complexity
family's answer to "when is re-deriving the complex cheaper
than storing it". Bars W/K/X get frozen ONLY when this
protocol is re-derived carefully and written as a full
skeleton; nothing here is a frozen bar and no instrument
exists.


## REGISTRATION — H050-P1 (2026-11-23; bars frozen BEFORE any
## instrument exists; supersedes the design note above)

Unit P1 registered: the certified recovery exchange rate —
random vs adaptive exact recovery of a 1D piecewise-linear
complex from point queries on the frozen 6-net manufactured
family (pencil2, the four bump slivers, nu-1|-7|0
projected), under the frozen candidate-class knowledge
(breakpoints in q <= D_net rationals; the D-ladder 1, 48,
48, 96, 384), with the certificate rules frozen in the
skeleton (the >= 2-samples-per-side empty-segment
certificate, bisection-to-bracket-uniqueness location,
linear-algebra terms with global consistency), the two arms
(adaptive end-gap recursion; seeded-i.i.d. over the dyadic
k/2^20 grid), frozen caps (A 2^14, R 2^18, exhaustion
reported honestly), and mandatory per-phase accounting
(detection / exclusion / location / terms). Frozen W/K/X
bars — including the certificate-soundness catch (any
certified-wrong output = X) and the K case where D = 384
exclusion dominates so heavily the sketch-law's 1/mu vs
log(1/mu) comparison stays unresolved — at:
**audits/h050-active-recovery/skeleton.md**. No instrument
exists at this commit; smoke before the registered fire.
The 2D and trained-net cases stay excluded (the 2609.27241
hardness rider carries; they enter at P2+ only if P1 lands
cleanly).

**DATED AMENDMENT 2026-11-23 (pre-instrument, pre-fire):**
first-hand derivation while building the instrument proved
the frozen §3 empty-segment certificate UNSOUND (explicit
pencil2 counterexample: 4 coherent samples in the outer
pieces satisfy the >= 2-per-side rule while three walls sit
inside) and replaced it with the version-space-uniqueness
certificate (pinning fixpoint over the candidate-lattice
gaps), which is provably minimal: a rank bound of
|S_net| + 2 queries for every strategy, adaptive included,
with arm A's frozen protocol predicted to meet it exactly.
The sketch's O(log D) adaptive exclusion is impossible;
exclusion is Θ(D²) for both arms and adaptivity buys the
exact constant plus the coupon-collector factor only; the
detection/location split collapses (the corrected certificate
depends only on query positions). Caps, legs, W/X bars, and
smoke unchanged; K's trigger stands with its bookable law
corrected. Full text: skeleton §8, committed before any
instrument exists.

**P1 LANDED W + K-TRIGGER, 2026-11-23 (fired clean on the
amended certificate; adjudicated first-hand from
audits/h050-active-recovery/results-h050p1.json; all §4 legs
green — leg 1 on all 10 halted runs, leg 4 P-DET
byte-identical, leg 5 pass at A(pencil2) = 5).** The measured
exchange-rate table (exact data): arm A = **|S_net| + 2
queries on every completing net** — 5 (pencil2), 5 (ν), 2,849
(bump-1/2), 2,849 (bump-1/8), 11,225 (bump-1/32) — the §8
rank bound met EXACTLY (optimal); arm R = the same
coupon-collector law at 5, 5, 20,074, 20,074, 117,605 —
ratios 7.05× (D=48) → 10.48× (D=96) growing along the
D-ladder. bump-1/128 (D=384, |S| = 179,759): BOTH arms
CAP-EXHAUSTED honestly (A 16,384 with a 16,379-gap pinned
prefix and 0 walls located; R 262,144 with 124,998/179,760
gaps pinned) — booked as data, never as certified. Two
confirmations of the §8 mechanism landed beyond the bars:
(i) **function-independence** — same-D nets with different
walls (pencil2 vs ν; bump-1/2 vs bump-1/8) have IDENTICAL
arm totals on both arms, and a positions-only replay of the
seeded draw stream (scratch-position-only-replay.py, no
oracle, no values) reproduces every R total exactly (5,
20,074, 20,074, 117,605, and the 124,998-pinned cap datum) —
the certificate's halt moment is a pure function of (seed,
grid, lattice); (ii) at D=384 cap-exhaustion arm R soundly
located ALL SIX true walls (pinned-adjacent slope changes)
while arm A's left-to-right scan located zero — at binding
budget the two arms trade certification-completeness
against wall-discovery, a datum the frozen bars did not
anticipate. K-TRIGGER books (with the §8-corrected law, not
the frozen sketch law): D=384 exclusion dominates both arms
(A 16,384/16,384 exclusion; R 261,065/262,144), the
detection/location comparison is unresolvable at the caps,
and the EXCLUSION law is Θ(D²) for every strategy with
adaptivity buying exactly the constant |S|+2. Decision
changed: H048's discount table gains its measured
store-vs-rederive row — for high-granularity nets (|S| ≈
10⁵ at D=384) STORING the complex (6 walls + terms) beats
re-deriving it by four orders of magnitude; certified
re-derivation is feasible only when |S|+2 is within the
query budget, where the adaptive arm is exactly optimal.
LOCATION = TERMS = 0 uniformly (the §8 fusion, recorded
honestly). No X fired (no leg failure, no cap-exhausted
number booked as certified, no truth-peeking — the learner
code receives only (query, answer) + the lattice; exact
rationals throughout, timings excluded from P-DET).

**Rule-27 consolidation pointer (2026-11-23):** the confirmed
laws of this arc are consolidated self-contained in
knowledge/notes/NOTE-16-certified-recovery-exchange-rate.md
(definitions, the pinning certificate with its soundness/
exactness/rank proofs, the measured exchange-rate table, the
position-only law with its two confirmations, the five nearest
prior works with exact deltas, the store-vs-rederive decision,
and the honest limitations incl. the budget-constrained
wall-discovery open residue).

**EXPLORATORY followup (2026-11-23; §20-labeled — informs a
hypothesis, books no law; scratch-wall-arrival-curve.py):** the
wall-arrival curve of arm R on bump-1/128 under the frozen cap
(checkpoints every 8,192 draws) shows THREE PRICE TIERS — the
3 coarse integer walls (−1, 0, 1; wide ~1/D flanking gaps) are
soundly located by 8,192 draws (3.1% of cap, 0.2% of gaps
pinned); the fine sliver walls (Farey-cluster flanks ~1/D²)
arrive at 90,112 draws (5 of 6) and 221,184 draws (all 6, 84%
of cap); and certified completeness is a third price altogether
(|S|+2 = 179,761, unattainable at cap). Every located wall is
true at every checkpoint (0 false locations — partial outputs
stay sound), but located ≠ certified-complete: without full
pinning the learner cannot know that no further walls exist.
Candidate P2 question (needs its own rule-16a scan + frozen
bars before any instrument): wall-discovery cost scales with
the wall's flanking gap widths — coarse walls nearly free, fine
walls pay their local coupon, certification pays the whole
lattice; an interpreter with a small budget reads the MACRO
structure almost immediately. Single-seed, single-net — grist,
not law.

**P2 posture after the rule-16a scan (2026-11-23; scan line in
NOVELTY-SCAN-LOG):** the plain flank-width discovery law is
ANTICIPATED-BY Graf–Thuot (NeurIPS 2026, arXiv 2605.13252) —
their local-spacing budget terms carry the same message in the
noisy piecewise-constant currency, so no P2 may claim it. The
DISTINCT, unclaimed delta is the COMPLETENESS price: the
changepoint-localization literature localizes N known-count
change points and never certifies "there are no more"; the
H050-P1 rank bound is exactly that missing certificate, and the
three-tier curve measures the discovery→completeness gap
(coarse walls 3.1% of cap; all walls 84%; completeness
unattainable at cap). A P2 prereg, if opened, claims ONLY the
certified-completeness currency (e.g., the marginal budget that
converts a located set into a certified-complete set, vs the
rank bound). No P2 thread is opened at this booking — the
question is recorded and parked until a window's minority-cap
budget frees a slot.

**P2 REGISTERED 2026-11-23 (the completeness-price unit; opened
per the user's PROTOCOL CORRECTION releasing the next-unit
choice + the orchestrator's §2 decision):** the parked question
above becomes a frozen prereg at
**audits/h050-active-recovery/skeleton-p2.md** (as amended by
its §8, dated pre-instrument and committed before any P2
instrument exists — the §8 repair books t_disc exactly for both
arms via incremental pin-event location, superseding the bracket
protocol where granularity is exact, and strengthens soundness
to every pin event). Bars W/K/X frozen there; the BINDING SCAN
RIDER carries: this unit claims ONLY the certified-completeness
currency (the marginal price of the "no more walls" certificate
over discovery — the changepoint-localization literature's
unclaimed gap; the rank bound IS that certificate), never the
flank-width discovery law (Graf–Thuot's). Universe, caps, seed,
and certificate machinery inherited verbatim from P1; the
instrument imports the frozen h050p1_probe.py and never edits
it. Smoke (pencil2 + bump-1/2, both arms, the Δ=0 anchor) must
be green before the registered fire; the fire goes through
tools/detached_fire.py.

**P2 LANDED K-TRIGGER (ARM-CONDITIONAL BOOKING), 2026-11-23**
(fired clean on the §8-amended instrument 2026-11-23 ~11:15 CET;
93.3 s wall; smoke green; P-DET double pass byte-identical; leg 1
pass on all 10 completing runs; leg 4 anchors pass (pencil2 both
arms t_disc = t_cert = 5); leg 5 re-confirms EVERY P1 total
byte-exact incl. both cap data (16,384/16,379; 262,144/124,998) —
the positions-only law re-validated by the re-run; the continuous
soundness assert (located ⊆ true at every pin event) never fired —
0 false locations; exact rationals throughout, ρ as exact
fractions). THE EXACT COMPLETENESS-PRICE TABLE: pencil2 both arms
Δ=0; ν A Δ=1 (t_disc 4 of 5), R Δ=0; bump-1/2 A 2,139/2,849
(Δ=710), R 9,229/20,074 (Δ=10,845); bump-1/8 A 2,139/2,849
(Δ=710), R 10,790/20,074 (Δ=9,284); bump-1/32 A 8,421/11,225
(Δ=2,804), R 24,787/117,605 (Δ=92,818); bump-1/128 both arms
cap-exhausted (A: 0 walls located; R: all 6 located, t_disc =
217,576 = 83.0% of cap, pinned 124,998/179,760 — Δ honestly not
bookable). **The frozen W reading FAILS on two clauses, honestly:
ρ is NOT decreasing on arm A (constant ≈ 3/4 — 2139/2849 ≈
8421/11225 ≈ 0.750, the rightmost wall's candidate-order
position, a geometric constant of this universe) and Δ=0-at-D=1
fails on ν arm A (Δ=1: the single wall located at query 4, halt
at 5 — the right-end tail, exactly the scan-order mechanism).**
**K-P2 FIRES — the law books ARM-CONDITIONAL:** (1) the
COMPLETENESS PRICE Δ IS LATTICE-DOMINANT ON BOTH ARMS at fixed
wall count (6 throughout): arm A pays the right-of-rightmost-wall
tail = ~25% of the lattice EXACTLY (710/2,847 ≈ 2804/11,223 ≈
0.25); arm R pays the lattice-wide coupon remainder, superlinear
in |S| (4× lattice → 8.6× price) — the price of KNOWING there are
no more walls is proportional to the lattice you must rule out,
NOT to the walls you found, and NO strategy in the frozen family
escapes it (even the exactly-optimal arm pays an |S|-scale tail —
the rank bound IS the price); (2) discovery fractions are
strategy-pinned: ρ_A constant at the rightmost wall's order
position (the Δ=0 anchor holds iff that wall abuts the scan's
end: pencil2 yes, ν no), ρ_R decreasing along D (1 → 0.46/0.54 →
0.21) — and t_disc is NOT position-only (9,229 vs 10,790 at the
same D): the P1 position-only law extends to t_cert ONLY, a
measured boundary; (3) at D=384 the exact discovery datum: R
locates all 6 walls at 83.0% of cap while certification needs
|S|+2 (unattainable) — the exploratory three-tier curve is now
exact-certified at its endpoints; A locates zero within its cap
(the budget trade of P1, now with exact R-side discovery times).
DECISION CHANGED: the discount table's discovery-vs-certainty row
is exact data — an interpreter reads all walls at ≤21% of
certified cost (R, D=96) or at the ~3/4 scan mark (A), but
converting discovery into certified completeness costs the whole
lattice on every strategy. No X (no leg failure, no false
location, no float in the core, no discovery-cost claim — the
scan rider held throughout).
