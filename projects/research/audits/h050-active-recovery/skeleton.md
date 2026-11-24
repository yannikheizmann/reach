# H050-P1 skeleton — the certified recovery exchange rate:
# random vs adaptive exact recovery of a 1D piecewise-linear
# complex from point queries (the store-vs-rederive row of
# H048's discount table)

Registered 2026-11-23 (embryonic record:
hypotheses/H050-active-recovery-region-complex.md; scan
verdict SCOPED-NOVEL INSTANCE-LEVEL ONLY, NOVELTY-SCAN-LOG
2026-11-23, batch record 2 of 3; design note of 2026-11-23
committed 35f5816 — this skeleton supersedes it with frozen
bars). Bars FROZEN at this commit; no instrument exists yet.
Registration precedes the probe per the preregistration
discipline.

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "Telling two nets apart costs
1/μ random queries (H048-P1). REBUILDING the exact region
complex from scratch is a different quantity: how many
certified point queries does it take to recover a
piecewise-linear complex EXACTLY — every wall and every
cell's affine term, with the learner's own certificate — and
how much does adaptivity help? The answer is the exchange
rate between STORING the complex and RE-DERIVING it on
demand." **Goal property:** COMPUTE (query cost of certified
recovery) + STORAGE (the store-vs-rederive decision).
**Scale:** toy — the 1D-projected manufactured family only
(the 2609.27241 Theorem-1 hardness warning applies with full
force to multi-wall 2D version spaces; trained nets enter at
P2+ only if this lands cleanly). **Decision the outcome
changes:** when re-deriving the complex is cheaper than
storing it — today unknown, after this unit a measured
per-family exchange-rate row.

## §2 Frozen universe (6 nets, 1D functions, known truths)

All functions of one variable on the box interval [-2, 2]
(exact rationals): pencil2 (walls {-1, 0, 1}); the four
sliver nets bump|1/48|a for a in {1/2, 1/8, 1/32, 1/128}
(pencil2 + the 3-wall bump, sliver walls at c-a, c, c+a,
c = 1/48 — the H048-P1 family verbatim); and ν-1|-7|0
(f = ReLU(y), projected to the y axis, wall {0}). The
frozen TRUE complexes (breakpoint lists + per-piece affine
terms) are known analytically and hard-pinned in the probe,
with an eval-consistency check against the net (interior +
breakpoint-adjacent samples). The 2D nets (pencil, tr-bumps)
are EXCLUDED from P1 — recorded honestly; the oblique/2D
candidate classes are P2+ material.

**Per-net known knowledge (the exact-learning class,
FROZEN):** breakpoints lie in S_net = {p/q in [-2, 2] :
q <= D_net}, with the D-ladder FROZEN: pencil2 D=1;
bump-1/2 D=48; bump-1/8 D=48; bump-1/32 D=96; bump-1/128
D=384; ν D=1. (The true walls' denominators divide D_net by
construction — asserted as a leg. This is the same corpus-
granularity knowledge H048-P1's μ-hat used; no truth beyond
the class is available to either arm.)

## §3 The game and the certificate rules (FROZEN)

A query is a rational x in [-2, 2]; the answer is f(x)
exactly. Both arms play the SAME game with the SAME class
knowledge and must halt on their OWN certificate (never by
consulting the frozen truth; the probe checks the halted
output against the truth afterward as a leg).

**The empty-segment certificate (the core rule).** A segment
(l, r) is certified FREE of breakpoints when its sample set
within (l, r) is affine-COHERENT (all sample values fit one
affine g) AND every candidate p in S_net ∩ (l, r) has >= 2
samples on each side of it. Correctness: with >= 2 samples
per side of p, a hypothetical break at p forces two
distinct piece-affines g1, g2, each pinned by 2 samples to
the SAME g — contradiction. (Pinned by hand in the design
note; the probe leg is the converse catch — see X below.)

**The location rule.** A straddling bracket (adjacent
samples with incoherent piece-affines) is narrowed by
bisection until it contains EXACTLY ONE candidate (possible
since distinct q <= D rationals are >= 1/D² apart); the
unique candidate is then the breakpoint — certified by
uniqueness within the bracket, never by peeking. Multiple
breakpoints inside one bracket are split by the same
bisection (leftmost-first, deterministic).

**The term rule.** After all breakpoints are exact, each
piece's affine is determined by linear algebra from 3
in-piece samples and certified by GLOBAL consistency (every
collected sample must fit its piece's affine exactly).

**Halting.** The learner halts when the segment between
every consecutive pair of located breakpoints — and both
box-end segments — is certified free, every located
breakpoint is bracket-unique, and every piece's term is
globally consistent. Output = the breakpoint list + terms.

**Arm A (adaptive).** Quartile/end-gap recursion: 5 initial
samples (l, r, 3 interior); a coherent round covers every
candidate having >= 2 samples per side, leaving only the two
END-GAPS (between the segment boundary and its two nearest
samples) uncovered. Each additional query at an end-gap's
midpoint covers the gap's far half (any candidate there
now has the boundary sample plus the midpoint on one side)
and halves the uncovered remainder, so an end-gap becomes
candidate-free after O(log(gap·D²)) queries. On
incoherence, bisect leftmost-first. Deterministic.

**Arm R (random).** Seeded-i.i.d. (random.Random(20261123))
queries, uniform over the dyadic grid k/2^20 in [-2, 2]
(grid spacing ~9.5e-7 << the 1/D² ~ 6.8e-6 candidate
min-gap for D=384 — exclusion achievable on the grid,
frozen). After each query the SAME certificate rules are
re-evaluated on the accumulated sample set; halt at the
first certified moment. Deterministic given the seed.

**Caps (FROZEN):** arm A 2^14 queries per net; arm R 2^18 =
262,144 per net. Exhaustion is reported as
CAP-EXHAUSTED-honest (data, never a failure of the run).

**Per-phase accounting (FROZEN):** every query is charged
to exactly one phase — DETECTION (queries before the first
straddle/coverage event on a segment that turns out to
contain breakpoints), EXCLUSION (coverage queries on
segments certified free), LOCATION (bisection queries),
TERMS (in-piece fit/consistency queries). The attribution
rule is frozen in the instrument before the fire; both
arms' totals decompose.

## §4 Legs (any leg failure = X-H50)

1. **Certificate soundness catch:** any learner-certified
   halt whose output differs from the frozen truth = the
   certificate rules admitted a wrong complex = X (this is
   the converse test of §3's correctness argument).
2. **Class containment:** every true wall's denominator
   divides D_net (else the class knowledge is a lie).
3. **Truth-in-class eval check:** the frozen truths match
   the nets at interior + breakpoint-adjacent samples.
4. **Determinism + P-DET:** arm A's trajectory and arm R's
   query sequence reproducible; the deterministic core
   computed twice byte-identical (timings excluded).
5. **Pinned control:** on pencil2 the A arm must recover
   exactly {-1, 0, 1} with all pieces exact, within <= 100
   queries (hand-verifiable order of magnitude; the exact
   count is reported, not pinned).

## §5 Bars

- **W-H50 (the decision datum):** for every universe net,
  both arms halt certified (or report CAP-EXHAUSTED
  honestly), all §4 legs green, and the exchange-rate table
  — per net: R-total, A-total, the phase splits, against the
  a-ladder (1/2 → 1/128) and the D-ladder (1, 48, 96, 384)
  — is decidable from exact data. The DIRECTION (exponential
  gap, no gap, or 2609.27241-style per-instance hardness)
  is the result; no direction is assumed.
- **K-H50 (weaken/park):** the table lands but on the
  D=384 net the EXCLUSION term dominates both arms within
  caps so heavily that the detection/location terms (the
  sketch-law's 1/μ vs log(1/μ) comparison) cannot be
  resolved at the frozen caps — the record's sketch-law
  stays open and the EXCLUSION law (Θ(D²) vs O(log D))
  books instead.
- **X-H50 (falsifiers):** ANY §4 leg failure; any number
  booked from a cap-exhausted run as if certified; any
  truth-peeking in a halting decision (auditable: the
  learner code receives only (query, answer) pairs + the
  class); any sampled/floating-point number in the
  measurement core. Any X ⇒ no adjudication; diagnose
  first-hand, dated amendment, re-smoke, clean re-fire.

## §6 Smoke (before the registered fire)

pencil2 + bump|1/48|1/2 at full protocol + the §4 legs 1-3
on them (the A arm's pencil2 recovery asserted against the
pinned control; the R arm's pencil2 halt asserted). All
green before the full universe fires.

## §7 Outputs

results-h050p1.json (per net, per arm: total queries, phase
splits, halt/cap status, recovered complex, timings) + run
output. Adjudication first-hand from the JSON against these
frozen bars; one LEDGER line at booking; commits <= 3
sentences (rule 23).

## §8 DATED AMENDMENT — 2026-11-23 (pre-instrument; no probe
## exists at this commit; repairs §3's certificate BEFORE the
## first fire; §3's frozen text is retained above, superseded
## by this section)

While deriving the instrument from §3 first-hand, the frozen
empty-segment certificate turned out to be UNSOUND, and the
sound replacement — derived below — is strictly stronger,
cleaner, and optimal. Since no fire has happened and no
instrument exists, the repair lands here, before the probe.

**(a) The frozen certificate is unsound (explicit
counterexample).** On pencil2 (walls {-1, 0, 1}, D=1), take
the segment (-2, 2) with samples at -1.7, -1.5, 1.3, 1.6 (all
values 0, affine-coherent). Every candidate in {-1, 0, 1}
has 2 samples on each side, so §3's rule certifies the
segment free — yet f has three walls inside. The hand proof
pinned in the design note is valid only for single-candidate
segments (the per-side samples pin the two pieces adjacent to
the break); with >= 2 candidates in the segment, all per-side
samples can lie on outer pieces, leaving interior pieces
unpinned.

**(b) The correct certificate is version-space uniqueness,
and it carries a rank lower bound.** A halted output is sound
iff the queries determine f uniquely among all class functions
(walls in S_net). Deviations are exactly the nonzero PL
functions h with kinks in S_net that vanish at every query:
f' = f + h is consistent iff h(q) = 0 for all queries q, and
f' stays in the class because h's kinks lie in S_net. On the
lattice gaps (the G = |S_net| + 1 intervals between
consecutive elements of {-2} ∪ S_net ∩ (-2, 2) ∪ {2}), h is
one affine per gap with continuity at the G - 1 shared
candidates: 2G unknowns, |Q| query equations + (G - 1)
continuity equations. Soundness requires full rank, hence
**|Q| >= G + 1 = |S_net| + 2 for every strategy, adaptive
included.** The §3 rule fails this bound outright (the
counterexample halts at |Q| = 4 < 5).

**(c) The sound operational certificate (supersedes §3's
empty-segment, location, and halting rules).** Maintain per
gap its distinct query points, and per candidate whether its
f-value is known. A gap is PINNED when it has >= 2 distinct
constraints among {its query points, its known-valued
boundary candidates}; pinning determines the gap's affine
exactly (2-point linear algebra, exact rationals) and marks
both boundary candidates' values known. Iterate to fixpoint
(worklist). HALT = every gap pinned; the recovered f is the
join of the gap affines; walls = candidates where consecutive
gap affines differ in slope; piece terms = the affines
(merging slope-and-intercept-equal neighbors). Soundness:
all gaps pinned ⇒ any consistent f' agrees with f on every
gap ⇒ f' = f. Completeness of the criterion: a fixpoint stall
is a maximal run of unpinned gaps; counting its h-system
(2m unknowns against its queries, interior continuities,
known candidates, and pinned-flank zero-values) always
leaves dim >= 1, so a nonzero h exists and any halt there
would be unsound — the fixpoint completion is EXACTLY the
earliest sound moment. The §3 bisection location rule never
fires under this certificate (walls are read off the pinned
function; no bracket ever needs narrowing).

**(d) Arm A mechanism (supersedes §3's end-gap recursion,
which was internally inconsistent with its own certificate).**
Keep the frozen initial 5 samples at {l, r, 3 interior
quartiles} = {-2, -1, 0, 1, 2} (quartile samples at
candidates are legal queries and pin those candidates'
values). Then loop: run the fixpoint; while unpinned gaps
remain, query the midpoint of the leftmost unpinned gap
(a Farey-gap midpoint is never itself a candidate — a
candidate strictly inside a lattice gap would contradict
adjacency — and is strictly interior). Deterministic. This
protocol's total is predicted to equal the rank bound G + 1
exactly (the initial 5 pin the two box-end gaps and the
candidates -1, 0, 1; the scan then queries every remaining
gap once except the two gaps whose both boundaries are
already known); the probe MEASURES the total, it does not
assume it. Arm R unchanged in spirit: seeded-i.i.d. draws
over the dyadic grid, the SAME fixpoint evaluated
incrementally after each draw, halt at the first
all-pinned moment. Draws landing exactly on candidates pin
those candidates' values; draws at the box ends are queries
of the adjacent boundary gap; duplicate draws count as
spent queries but add a constraint only on first occurrence.

**(e) Consequence for the bars: the K-bar's bookable exclusion
law is corrected.** The exclusion floor is Θ(|S_net|) =
Θ(D²) for EVERY strategy (rank bound (b)) — the frozen
sketch's O(log D) adaptive exclusion is impossible. Arm A
meets the floor with the exact constant (G + 1); arm R pays
the single-coverage coupon-collector overshoot, dominated
by the smallest Farey gaps (width ~ 1/D²). The sketch-law's
detection/location split (1/μ vs log(1/μ)) collapses at
certified exactness: the certificate depends only on the
query POSITIONS (rank), never on the answers, so walls cost
no dedicated detection or location queries — they are read
off the pinned function. W and X stand unchanged; the caps
(2^14 / 2^18) stand unchanged; the K TRIGGER stands as
written (D=384 exclusion dominates both arms within caps),
with its bookable law restated as: exclusion is Θ(D²) for
both arms; adaptivity buys the exact constant plus the
coupon-collector factor and nothing more.

**(f) Per-phase attribution (frozen now, before the fire;
uniform for both arms; learner-side only).** At halt (or at
cap), charge each query to exactly one phase: a gap query
whose gap has a located wall as a boundary candidate →
DETECTION; any other gap query → EXCLUSION; a query landing
exactly on a candidate → DETECTION if that candidate is a
located wall, else EXCLUSION; a query at a box end →
EXCLUSION. LOCATION = 0 and TERMS = 0 by construction (no
bisection queries exist under (c); terms are the pinned
affines) — reported honestly as the fusion the correction
implies. Duplicates count toward their phase.

**(g) Unchanged by this amendment:** the universe and truths
(§2), the class knowledge and D-ladder, the caps, the §4 legs
(leg 1 now tests certificate (c) — the catch role stands),
the §5 W/X bars, the §6 smoke, the §7 outputs.
