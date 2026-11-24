# H046 — Cut communication: the deterministic communication complexity of the region index across a layer split (embryonic; scan-cleared)

**Status:** CONFIRMED (TOY) 2026-11-23 — H046-P1 landed with all
four preregistered bars met (the census validated against the
certified H044 complexes first-hand; the fingerprint-coarsening
profile on all 10 universe nets; the piece-visibility census
with the dated wall→piece refinement; the law s₂-classes ==
invisible-piece-adjacency components passing 10/10) and the
anchor theorem repairing the record's original question.
**Consolidated as knowledge/notes/NOTE-15-cut-communication-
fingerprint-coarsening.md (§27 quota, 2026-11-23).** Family:
COMMUNICATION COMPLEXITY — outside the exact-representation
family (§28 rule 14 mandate). Originally EMBRYONIC (registered
2026-11-23; rule-16 scans LANDED 2026-11-23, verdicts SCOPED-
NOVEL — see knowledge/frontiers/NOVELTY-SCAN-LOG.md; nearest
works with deltas below).

## Plain-language question (§30 rule 22)

**"If a network is split between two processors at a layer
boundary, how many bits — in the worst case over inputs — must
cross the cut before the second processor knows which affine
piece the input lies in?"** Goal property: COMPUTE (a lower-bound
quantity for split/distributed inference); scale: TOY (2-input
rational nets, exact region structure, brute-force computable).

## Central insight and mechanism

The programme's frozen region complexes give, for small nets,
the exact cell→term map. Split a net at a layer cut: the first
half induces a partition of the input box (the "cut fingerprint"
— the set of distinct half-outputs that matter to the second
half), and the region index of the full net is a function of the
input that FACTORS through the first-half output. The
deterministic communication complexity CC(r) of the region-index
function r (public net, Alice holds x, Bob must output r(x) after
Alice sends bits about x) is sandwiched: CC(r) ≥ log |Im(r)| on
one side, and the interesting question is whether CC(r) is ever
STRICTLY below log(#cells-reachable-at-cut) — i.e., whether the
region structure compresses the cut traffic below the naive
fingerprint size, and by how much. The hypothesis: for the toy
universe, CC(r) equals (up to an additive constant) the
log-cardinality of the cut-fingerprint partition, and the
MEASURED gap profile (when it appears) is governed by which walls
of the second half are already resolved by the first half's
kinks.

## Nearest works and the exact delta (≥3, §29 rule 17)

1. **Gazelle (Juvekar et al., USENIX Security 2018); CrypTFlow2;
   Meteor; CoPriv/PrivQuant (2023–24)** — the 2PC secure-inference
   line measures and optimizes PROTOCOL BYTES (garbled circuits,
   secret shares, ReLU-count proxies). Delta: engineering cost of
   cryptographic protocols, NOT the combinatorial deterministic
   communication complexity of the region-index function; no
   exact worst-case quantity, no region-structure law.
2. **SplitLLM / split-inference systems line (2024)** — optimal
   layer placement for throughput. Delta: systems optimization;
   no lower-bound theory tied to the function's piece structure.
3. **Kushilevitz–Nisan, Communication Complexity (1997)** — the
   classical theory (rank/disclosure lower bounds). Delta: never
   applied to piecewise-affine region indices; our setting gives
   an exactly computable toy where the partition is a certified
   geometric object.
4. **Grohe et al., Query Languages for ML Models (ICDT 2025 /
   STACS 2026)** — logic-based queries over FNN functions.
   Delta: declarative query evaluation, not communication.

## Cheapest informative test

On the frozen toy nets (2 inputs, ≤ 3 layers): compute exactly,
by brute force over a fine rational grid refined by the cell
structure, (a) the cut-fingerprint partition at each layer cut,
(b) the deterministic protocol partition number for r, and
compare CC(r) with log |fingerprint|. A falsifier: an instance
where CC(r) diverges from the fingerprint law by more than the
tolerance — which is a FINDING either way (the gap profile is
the new quantity).

## Falsifiers / support

Support = the sandwich is tight on the universe with a clean
wall-visibility law. Weaken = instances where the naive
fingerprint overcounts persistently (structure-driven
compression — also a finding). Refute = the measured CC is not
governed by any first-order quantity of the region complex
(no law at toy scale ⇒ no paper).

## Consequences if it works

A new exact lower-bound quantity for split inference (the cut
fingerprint), computable from the canonical region complex —
an interchangeability datum (§26 rule 3): the stored complex
gains a COMPUTE-relevant derived object, feeding the §27
boundary theory from the communication side.

## Binding riders

1. Toy-scale only (exact 2-input nets); no real-net claims.
2. Mandatory citations: Gazelle/CrypTFlow2/Meteor (protocol
   bytes — the contrast class), Kushilevitz–Nisan, Grohe ICDT'25.
3. The communication model must be stated before measuring
   (Alice holds x; net public; deterministic zero-error;
   worst case over the box).

## DATED PROBE REGISTRATION 2026-11-23 (H046-P1; bars fixed
## before fire) — with a K-class REPAIR of the central question

**The model (rider 3), stated before measuring.** Alice holds
x ∈ box; the net is public; deterministic zero-error one-way
protocol; Bob outputs the region index r(x); worst case over
the box. Under this model:

**Anchor theorem (trivial, both directions one line):**
CC(r) = ⌈log₂ |Im(r)|⌉ = ⌈log₂ #cells⌉. Lower: Bob must
distinguish all realized cells, and distinct cells are distinct
outputs. Upper: Alice sends the cell's index. **Consequence —
the record's central question REPAIRS (K-class, dated):** as
stated ("is CC(r) ever strictly below the fingerprint size?"),
the answer is NO by the anchor — no measurement needed. The
nontrivial quantity the record's mechanism points at is the
**FINGERPRINT-COARSENING PROFILE**: partition the box's cells by
their SECOND-HALF sign pattern (the second half's own kinks —
the only structure the downstream processor can intrinsically
resolve from its input h₁); the number of cells per
fingerprint class measures FIRST-HALF-ONLY structure — kinks
the second half cannot see, i.e., the cut traffic beyond the
second half's intrinsic resolution. The hypothesis (repaired
form of the record's): the coarsening is governed by WALL
VISIBILITY — a first-half wall is second-half-invisible iff
crossing it never changes any downstream sign bit.

**Plain-language question (repaired, rule 22):** "When you
split a small network between two processors, how many of its
kink-regions can the second processor tell apart by itself —
and are the ones it cannot tell apart exactly those separated
by first-half kinks it never sees?" COMPUTE; TOY scale.

**Instrument (exact, no grids, no aliasing).** Universe nets
verbatim (pencil, pencil2, 8 ν-family variants spanning exp-
013's classes; the tr-* corpus members are OUT of this probe's
scope, noted honestly). Exact cell census by pattern
feasibility: for every (s₁, s₂) sign pair, the region is a
convex polygon in the box (with s₁ fixed, all downstream sign
constraints are linear in x); compute it exactly (Fraction
halfplane intersection), keep it iff positive area; witness =
centroid. Fingerprint class = s₂ evaluated at the witness
(exact). Wall-visibility census: for each wall piece, compare
the s₂-patterns of the two adjacent cells (point-in-polygon
containment, exact).

**W (support):** (i) INSTRUMENT VALIDATION: the cell census
matches the certified H044 complexes first-hand (pencil: 2
cells, 1 wall; pencil2: 4 cells, 3 walls; degenerate ν
nu-1|-7|0: 2 cells, 1 wall {y=0} — read from results-h044.json,
not from memory); (ii) the fingerprint-coarsening profile
measured on all 10 nets (N_cells, N_fingerprints, cells-per-
class distribution); (iii) the visibility census per wall with
the mechanism stated; (iv) the LAW CHECK: within every
fingerprint class, the s₁-variants are exactly the cells
separated by second-half-invisible walls — verified per class,
or the gap mechanism named if not.

**K (weaken):** the profile exists but wall visibility does not
fully explain the coarsening — the refined law is booked as
the finding.

**X (refute):** no first-order quantity of the region complex
governs the coarsening profile at toy scale — the strand parks
per its own falsifier section (the anchor theorem and the
measured profile are still booked as the record's content).

**Cost cap (stated):** one bounded battery, ≤ ~5 min wall at
nice 19 (pattern feasibility is 2-D exact LP over ≤ 64 patterns
× 10 nets — seconds).

## DATED PROBE RESULTS 2026-11-23 (H046-P1 fired, 0.0 s) — W MET;
## promoted CONFIRMED (TOY)

**Smoke before fire:** 20/20 hand-derived checks passed on the
validation nets (pencil 2/2; CI 5 cells / 4 fp / sizes
[1,1,1,2] / law PASS / the invisible adjacency flipping only
s₁[0]; CIIIo 2/2; pencil2 4/4; CIm 4 cells / 3 fp) — nothing
booked from an untested instrument. **The instrument, full
output, and results JSON are preserved in
audits/h046-cut-communication/** (unlike the temp-only H047/
H048 probes — a verifiability improvement per §24, applied
from this record on).

**Full fire (exact, Fractions only, no grids):**

| net | class | N_cells | N_fp | class sizes | vis/invis pieces | law | CC | intrinsic |
|---|---|---|---|---|---|---|---|---|
| pencil | – | 2 | 2 | [1,1] | 1/0 | PASS | 1 | 1 |
| pencil2 | – | 4 | 4 | [1,1,1,1] | 3/0 | PASS | 2 | 2 |
| nu-1\|-1\|1 | CI | 5 | 4 | [1,1,1,2] | 4/1 | PASS | 3 | 2 |
| nu-1\|-1\|0 | CIo | 4 | 4 | [1,1,1,1] | 4/0 | PASS | 2 | 2 |
| nu-1\|-1\|-1 | CIm | 4 | 3 | [1,1,2] | 3/1 | PASS | 2 | 2 |
| nu-1\|2\|1 | CIIa | 3 | 3 | [1,1,1] | 2/0 | PASS | 2 | 2 |
| nu-1\|2\|0 | CIIb | 2 | 2 | [1,1] | 1/0 | PASS | 1 | 1 |
| nu-1\|-3\|1 | CIII | 2 | 2 | [1,1] | 1/0 | PASS | 1 | 1 |
| nu-1\|-7\|0 | CIIIo | 2 | 2 | [1,1] | 1/0 | PASS | 1 | 1 |
| nu-1\|-3\|-1 | CIIIp | 2 | 2 | [1,1] | 1/0 | PASS | 1 | 1 |

**Adjudication (first-hand).**
- **W(i) MET:** the census matches the certified H044
  complexes read from results-h044.json this window — pencil
  n_cells_realized = 2, pencil2 = 4, nu-1|-7|0 = 2 — all three
  exact matches.
- **W(ii) MET:** the profile on all 10 nets. Gaps (a class of
  size > 1) appear in exactly two nets: CI and CIm — both via
  the SAME mechanism: the dupe/corner structure makes the
  reader wall's upper piece second-half-invisible while its
  lower piece (below the corner junction) stays visible.
- **W(iii) MET with a dated PIECE-LEVEL refinement:** the
  registered wall-level phrasing ("a first-half wall is
  second-half-invisible iff crossing it never changes any
  downstream sign bit") is IMPRECISE — CI's reader wall x=1 is a
  direct counterexample to wall-level granularity (one visible
  piece flipping s₂[0,1] below the corner junction (1,0), one
  invisible piece above it flipping only s₁[0]). The measured
  law is at wall-PIECE level: a piece is invisible iff crossing
  it flips no s₂ bit; the class-2 cells in both CI and CIm are
  exactly the pairs sharing one invisible piece (flip_s2 = []
  verified in the results JSON).
- **W(iv) MET:** the law check — s₂-classes == connected
  components of the invisible-piece adjacency graph — passes
  10/10 nets. Within every fingerprint class the s₁-variants are
  exactly the cells separated by invisible pieces.
- **K never fired** (visibility fully explains the coarsening
  at piece level); **X never fired** (a first-order quantity —
  piece visibility — governs the profile).

**Honest scope (§15).**
1. The anchor theorem is trivial (both directions one line) —
   its value is that it REPAIRS the record's original question,
   whose literal answer is NO with no measurement needed.
2. The piece-visibility law is a MEASURED toy-scale regularity
   (10/10 nets), NOT a proven general lemma. Candidate lemma
   left open: for 2-hidden-layer ReLU nets, s₂-classes are
   invisible-piece-path-connected — plausible via bent-wall
   junction structure, unproven here.
3. The ceiling'd "extra cut bits" quantity (CC − intrinsic) is
   COARSE at toy scale: only CI shows extra = 1; CIm's size-2
   class does not move ⌈log₂⌉. The raw class-size profile is
   the finer datum.
4. The tr-* trained corpus members (48–147 certified cells in
   results-h044.json) are out of this probe's registered scope
   (their weights live in the WPH corpus machinery); the
   natural follow-up is running the same exact census on them.
5. Cut-after-layer-2 is degenerate for this universe (second
   half = output layer, no kinks → a single trivial class) —
   noted, not measured.

**Interchangeability booking (§26 rule 3):** the canonical
stored complex gains a COMPUTE-relevant derived object: the
per-cut fingerprint-coarsening profile + the piece-visibility
census (both exactly computable from the complex). The
second half's intrinsic resolution is ⌈log₂ N_fp⌉ bits; the
extra traffic to pin the full index is the class-size
profile — the first measured STORAGE→COMPUTE bridge datum on
the communication side, feeding the §27 boundary theory.

**Status:** promoted EMBRYONIC → CONFIRMED (TOY) 2026-11-23.
All three bars' content is measured and machine-checked; the
load-bearing nearest-work deltas hold (Grohe et al. verified
first-hand in the H048 window; the K-N and 2PC entries are
contrast-class positioning, no specific theorem attributed).
Open residue: the general-lemma question (scope item 2), the
tr-* census (scope item 4), and any real-net leg (user-gated
per STATE.md).

## DATED FOLLOW-UP REGISTRATION 2026-11-23 (H046-P2; bars fixed
## before fire) — the tr-* census (scope item 4)

**Plain-language question (rule 22):** "Do the coarsening law
and the piece-visibility mechanism survive on TRAINED networks
— real weights from real gradient descent, not hand-built
geometry — or are they artifacts of the hand nets?" COMPUTE;
TOY scale (the corpus members are still 2-input exact-rational
nets, trained float64 then rationalized; this is NOT a
real-net leg — no user gate applies).

**Instrument.** The three corpus members with certified H044
complexes: tr-bump-a0-s0 ([2,2,3,1], certified 48 cells),
tr-bump-a1-s0 ([2,3,2,1], 70), tr-bump-a2-s1 ([2,4,2,1], 147)
— rebuilt deterministically from the frozen exp-024 machinery
(registered seeds; rat = floor(256v+1/2)/256), then the
committed H046-P1 enumerator verbatim (audits/h046-cut-
communication/h046_probe.py): exact pattern-region census,
fingerprint classes, piece-visibility, the law check.

**W (support):** (i) INSTRUMENT VALIDATION at trained scale:
the census matches the certified counts (48 / 70 / 147, read
from results-h044.json); (ii) the profile + visibility census
on all three; (iii) the LAW CHECK passes on all three — the
candidate lemma (scope item 2) gains trained-net corroboration.

**K (weaken):** counts match but the LAW FAILS on some tr-net
— the failing instance is the finding: it fences the law's
scope (the toy-scale regularity is not universal) and the
candidate lemma is FALSE as stated; the mechanism named.

**X (refute the instrument):** census MISMATCHES a certified
count — the enumerator has a trained-scale bug; fix, re-smoke,
dated amendment, clean re-fire; nothing booked from the buggy
run.

**Cost cap:** one bounded battery ≤ ~10 min at nice 19
(≤ 256 pattern clips × 3 nets + an O(n²) adjacency pass at
n ≤ 147 — pure-Python Fractions).

## DATED AMENDMENT 2026-11-23 (H046-P2, before any booking) — the
## W(i) bar REPAIRED after the smoke caught a registration error

**The smoke fired once and failed against the bar as written
(a0 census 4 ≠ certified 48). NOTHING was booked from that
run.** First-hand diagnosis:

1. **The certified `n_cells_realized` is NOT the sign-pattern
   cell count for the tr-nets.** Proof: tr-bump-a0-s0 is
   [2,2,3,1] — at most 2^(2+3) = 32 sign patterns exist — but
   its certified n_cells_realized = 48 > 32. The h44 machinery's
   cell BFS explores the CANDIDATE-line arrangement (11
   candidate lines for a0; ≤ 67 cells), which strictly
   over-refines the true kink arrangement. On the hand nets
   (pencil, pencil2, the ν-nets) candidates = true walls, so
   the two counts coincide — which is exactly why the H046-P1
   validation worked there. My P1 bar wrongly equated them.
2. **The P1 instrument is CORRECT at trained scale.** The
   correct corpus rebuild (bump = task index 3 → seed 1300,
   not the debug shell's literal 1000) gives an a0 net whose
   census = 4 positive-area (s₁,s₂) regions — one per s₁
   pattern, both layer-1 walls crossing the box — and ALL FOUR
   REGIONS CARRY THE IDENTICAL OUTPUT TERM (0, 0, 83/256): f
   is constant on the box (the entire second layer is dead:
   s₂ = (0,0,0) everywhere). This EXACTLY matches the
   certified term-structure fields read first-hand from
   results-h044.json: walls_real = 0, n_real_pattern_keys = 1,
   pieces_stored = 1 — one term piece, no term walls.

**Repaired W(i):** (a) a0: the certified prediction (f a
single affine piece, 0 real walls) confirmed by the instrument
(all regions' terms equal); (b) a1/a2: EXACT EVALUATION
AGREEMENT as the ground-truth check — every region's output
term formula must equal the net's exact evaluation
(reps.net_eval) at ≥ 5 exact interior probe points per region
(convex combinations of polygon vertices — always interior),
0 mismatches tolerated; plus the inequality #distinct terms ≤
certified n_real_pattern_keys (42 for a1, 59 for a2) checked.
**W(ii)/(iii) unchanged.** The X-bar's spirit is preserved: any
evaluation-agreement mismatch = instrument bug → fix, re-smoke,
dated amendment, clean re-fire.

**Honest note pre-registered:** a0's second layer is DEAD —
it is a degenerate trained net (a constant function; trained
on the nonconstant bump teacher, the fit collapsed). Its law
datum (extreme coarsening: one fingerprint class, ALL cut
traffic is first-half-only) is valid, but the trained-net
corroboration of the law rests on a1/a2.

## DATED PROBE RESULTS 2026-11-23 (H046-P2 fired post-amendment,
## 0.1 s) — K LANDED: the law is FENCED; the candidate lemma is
## FALSE

**Smoke (post-amendment): CLEAN** — a0: 4 cells, 1 distinct
term, 16/16 eval probes, certified (walls 0, keys 1, pieces
1) — the instrument reproduces the certified term structure
exactly. **Fire:**

| net | sizes | cells | fp | max class | vis/invis | law | terms ≤ keys | eval |
|---|---|---|---|---|---|---|---|---|
| tr-bump-a0-s0 | [2,2,3,1] | 4 | 1 | 4 | 0/4 | PASS | 1 ≤ 1 ✓ | 16/16 |
| tr-bump-a1-s0 | [2,3,2,1] | 16 | 4 | 6 | 11/14 | **FAIL** | 14 ≤ 42 ✓ | 64/64 |
| tr-bump-a2-s1 | [2,4,2,1] | 17 | 3 | 7 | 8/19 | PASS | 14 ≤ 59 ✓ | 67/67 |

**Validation (repaired W(i)) MET on all three:** exact
evaluation agreement 147/147 interior probes (0 mismatches —
every region's output term equals the net's ground-truth
evaluation); #distinct terms ≤ certified n_real_pattern_keys
on all three; a0's certified prediction (f affine, 0 walls, 1
piece) confirmed exactly.

**The law check: 2/3 — K LANDED, and the failure is the
finding.** tr-bump-a1-s0's class s₂ = (0,1) = cells {2, 7, 11}
SPLITS into two invisible-components: pocket {2, 11} (joined
by one invisible piece flipping only s₁[0]) and pocket {7}
(isolated). First-hand mechanism: cell 7's ONLY wall crossing
is the visible piece into cell 6 (s₂ bit 1 flips 1→0); the
all-inactive band {6, 10, 14} (s₂ = (0,0)) separates the two
pockets, and every path between them crosses walls that
INDIVIDUALLY flip s₂ bits (down, then back up — a bit-parity
round trip). The second-half pattern (0,1) is realized in two
disconnected input-space pockets because the per-s₁ affine
forms of the layer-2 units differ across layer-1 walls — the
same downstream pattern need not be invisible-connected.

**Adjudicated consequences (honest scope, §15):**
1. **The candidate lemma (scope item 2) is FALSE as stated.**
   s₂-classes are NOT always invisible-piece-path-connected —
   a1 is the machine-verified counterexample. The record's
   open residue item 2 is RESOLVED NEGATIVELY.
2. **The repaired law:** invisible-piece components always
   REFINE s₂-classes (crossing an invisible piece preserves s₂
   — machine-checked on all 13 nets measured across P1+P2);
   EQUALITY (the P1 toy law) holds iff every class is
   POCKET-FREE. The hand universe (10/10) and 2/3 of the
   trained corpus are pocket-free; a1 has a two-pocket class.
   The pocket count per class is a new measured quantity of
   the coarsening profile.
3. **The trained-corpus profile stands:** substantial
   coarsening on genuinely trained nets (a1: a 6-cell class;
   a2: a 7-cell class; a0: the extreme — 4 cells in ONE class
   with a dead second half, intrinsic resolution 0 bits, all
   cut traffic first-half-only).
4. **a0's degeneracy (pre-registered):** its datum counts for
   the law and the profile, not for "trained nets behave like
   hand nets" — the corroboration is carried by a1/a2, and a1
   is precisely where the toy law broke.

**Decision changed (rule 21):** the law is no longer a
candidate theorem — it is a fenced regularity with the
refinement direction stated (components ⊆ classes, equality ⇔
pocket-free), one machine-verified counterexample, and the
pocket count as the profile's new structural datum. The tr-*
census (residue item 4) is DONE.

**P2 artifacts:** audits/h046-cut-communication/h046p2_probe.py
(+ h046p2-results.json, full output) — the P1 instrument
verbatim plus the amendment's evaluation-agreement check.

**Status:** remains CONFIRMED (TOY) — P1's content stands as
measured; P2 adds the trained-corpus profile and the fence.
Open residue: any real-net leg (user-gated per STATE.md); the
pocket-count question at corpus scale (all 36 trained corpus
members, a natural future battery).

## DATED FOLLOW-UP REGISTRATION 2026-11-23 (H046-P3; bars fixed
## before fire) — the corpus-wide pocket census (NOTE-15 open
## problem 1; new-wave batteries resumed per §27's own terms)

**Plain-language question (rule 22):** "Across the whole
trained corpus — every task, architecture, and seed — how
often do the second half's fingerprint classes split into
pockets? Is pocket-freeness the rule or the exception, and
does TRAINING make pockets more or less common than RANDOM
initialization?" COMPUTE; TOY scale (the corpus is 2-input
exact-rational nets; not a real-net leg).

**Population (fixed before fire).** All 36 trained corpus
members (4 tasks pwl3/xor4/fold/bump × 3 architectures
[2,2,3,1]/[2,3,2,1]/[2,4,2,1] × 3 seeds, the exp-024
registered seeds) PLUS the 9 random members (rnd-a{0,1,2}-
s{0,1,2}, seeds 7000+10·ai+si) = 45 nets. Instrument: the
committed P1 enumerator verbatim + the P2 evaluation-agreement
check as the per-net ground-truth validation.

**Preregistered aggregates (fixed before fire, no post-hoc
metric picking):**
- **Primary: pocket incidence** — the fraction of nets with
  ≥ 1 multi-pocket fingerprint class (per family: trained vs
  random; the trained-vs-random delta is the secondary
  headline).
- **Secondary: mean pockets per multi-cell class** (the
  coarsening profile's structural column, corpus-averaged).
- **Tertiary: per-arch and per-task breakdowns** of incidence.

**W (support):** 0 evaluation mismatches on all 45 (the
per-net ground-truth check) AND a decisive aggregate (an
incidence clearly bounded away from both 0 and 1, or a clear
trained-vs-random delta) — the pocket count is booked as a
standard column of the coarsening profile.

**K (weaken):** eval clean but the aggregates are ambiguous
(e.g., incidence near 1/2 with no trained/random difference,
or effects the corpus is too small to resolve) — booked as
the census result with honest uncertainty labels.

**X (refute the instrument):** any evaluation mismatch on any
net — fix, re-smoke, dated amendment, clean re-fire; nothing
booked from the bad run.

**Cost cap:** one bounded battery ≤ ~30 min wall at nice 19
(36 trainings ~1–2 s each + 45 exact enumerations ≤ 64
pattern clips each + O(n²) adjacency, n bounded by the
[2,4,2,1] arch's reach).

## DATED PROBE RESULTS 2026-11-23 (H046-P3 fired, 0.9 s) — W on
## the primary aggregate; pockets are REAL but RARE; the delta
## honestly labeled underpowered

**Smoke:** pwl3-a0-s0 (6 cells, 21/21 eval) + rnd-a0-s0 (3
cells, 11/11) — clean before the fire. **Fire: 45 nets,
evaluation agreement 45/45 (0 mismatches — every region's
term equals ground-truth evaluation).** Full table in
audits/h046-cut-communication/h046p3-results.json; headline
per-net rows:

- **Pocketed (3/36 trained, 8.3%):** bump-a1-s0 (the P2
  counterexample, 1 pocketed class of 5 components), fold-
  a1-s2 (2 pocketed classes), fold-a2-s0 (1). Pockets recur
  across TWO tasks and TWO archs — not a single-net fluke.
- **Random: 0/9 pocketed.**
- Cell counts 1–17 (rnd-a0-s2 is a single-cell net — all
  walls outside the box).

**Preregistered aggregates (first-hand):**
- **Primary — pocket incidence (trained): 3/36 = 8.3%**,
  clearly bounded away from both 0 (existence, recurring) and
  1 (33/36 pocket-free). **The pocket count is booked as a
  standard column of the coarsening profile.**
- Secondary — mean pockets per multi-cell class: **1.2**
  (pocketed classes are almost always a single extra pocket).
- Tertiary — per-task: fold 2/9 (22%), bump 1/9 (11%), pwl3
  0/9, xor4 0/9; per-arch: a0 0/15, a1 2/15, a2 1/15.

**Adjudication.** W's disjunction is met by the primary
aggregate (the preregistration offered "incidence bounded
away from both 0 and 1, OR a clear trained-vs-random delta");
the delta itself (8.3% vs 0%) is SUGGESTIVE BUT UNDERPOWERED
at n = 9 random nets — honestly labeled, not claimed. The
per-task/per-arch patterns are likewise labeled suggestive at
n = 9/15 per cell: pockets concentrate on the CONTINUOUS
teachers (fold's |x₁|−x₂/2, the smooth bump) and on archs
with k₁ ≥ 3 layer-1 units.

**Conjecture-grade hint for the pocket-free theorem-form
condition (NOTE-15 open problem 2, sharpened here, NOT
claimed):** arch 0 ([2,2,3,1], k₁ = 2 layer-1 units) has ZERO
pocketed nets across all 15 members — every pocketed net in
the corpus has k₁ ≥ 3. Mechanism story (consistent with
a1's first-hand P2 mechanism): wrapping a layer-2 active
region into disconnected same-pattern pockets plausibly
needs ≥ 3 layer-1 walls. A candidate lemma: **k₁ ≤ 2 ⟹
pocket-free** for 2-hidden-layer nets — unproven, untested
beyond this corpus, flagged as the natural next probe.

**Decision changed (rule 21):** the coarsening profile now
carries the pocket column with corpus-scale calibration
(rare-but-real, ~8% of trained nets, ~1.2 pockets per
affected class); the theorem-form question is sharpened from
"when is a class pocket-free?" to the concrete k₁ ≥ 3
candidate condition.

**P3 artifacts:** audits/h046-cut-communication/h046p3_probe.py
(+ results JSON, full output) — the P1 enumerator verbatim
plus the P2 eval-agreement check per net.

**Status:** remains CONFIRMED (TOY). Open residue: the k₁ ≤ 2
candidate lemma (the natural next bounded probe); real-net
legs user-gated.

## DATED FOLLOW-UP REGISTRATION 2026-11-23 (H046-P4; bars fixed
## before fire) — the k₁ ≤ 2 falsification battery (the P3
## conjecture-grade hint, stressed)

**Plain-language question (rule 22):** "Can a fingerprint class
ever split into pockets when the FIRST hidden layer has at most
two units — or is the wrap mechanism that builds pockets
impossible below three first-layer walls? And can a battery that
finds pockets at k₁ ≥ 3 fail to find any at k₁ ≤ 2?" COMPUTE;
TOY scale (exact-rational random and trained toy nets; not a
real-net leg).

**Population (fixed before fire; all seeds fresh, no collision
with the corpus bases 1000–1352 / 7000–7022).**
- **Arm A — the lemma's population, trained:** arch [2,2,3,1]
  (k₁ = 2) on the two pocket-prone tasks (fold, bump), 100
  seeds each = 200 nets. Seeds 30000 + 100·bti + si (bti:
  fold=0, bump=1; si 0–99).
- **Arm B — trained power check (k₁ ≥ 3):** [2,3,2,1] and
  [2,4,2,1] on fold and bump, 50 seeds each = 200 nets. Seeds
  32000 + 100·ai′ + 10·bti + si (ai′ 0/1; si 0–49).
- **Arm C — random k₁ ≤ 2:** [2,1,4,1], [2,1,8,1] (k₁ = 1
  lower control, 50 seeds each); [2,2,3,1], [2,2,4,1],
  [2,2,6,1], [2,2,8,1] (100 seeds each), [2,2,12,1] (40 seeds)
  = 540 nets. Seeds 40000 + 1000·ci + si.
- **Arm D — random power check (k₁ ≥ 3):** [2,3,2,1],
  [2,3,8,1], [2,4,2,1], [2,4,8,1], 100 seeds each = 400 nets.
  Seeds 50000 + 1000·ci + si.
- Box: the pinned [−2,2]²; instrument: the committed P1
  enumerator + the P2/P3 evaluation-agreement validation per
  net (0 mismatches required).

**Preregistered aggregates (fixed before fire):** pocket
incidence per arm (A; B per arch; C per arch incl. the k₁ = 1
control; D per arch). No post-hoc metric picking.

**Bars:**
- **K-land (lemma FALSE):** ≥ 1 pocketed net anywhere in arms
  A/C or the k₁ = 1 control → the machine-verified
  counterexample + its mechanism booked first-hand; the
  candidate lemma dies; the question moves to the boundary
  (is k₁ = 3 minimal?).
- **W (strong falsification fence):** 0 pocketed k₁ ≤ 2 nets
  AND ≥ 1 pocketed net in the trained power arm B (the regime
  where the corpus pockets live). Booked as: the candidate
  lemma is a CONJECTURE WITH FENCE — labeled fence ≠ proof,
  battery ≠ proof; a proof attempt is the natural next unit.
- **AMBIGUOUS (underpowered):** 0 pocketed k₁ ≤ 2 AND no
  pockets in arm B → booked honestly as an underpowered
  battery (the lemma stays open with the P3 corpus fence
  only); the next step would be a hand-constructed stress
  family.
- **X (refute the instrument):** any evaluation mismatch →
  fix, re-smoke, dated amendment, clean re-fire; nothing
  booked from the bad run.

**Positive control in the smoke (before the fire):** tr-
bump-a1-s0 (corpus seed 1310 = 1000+100·3+10·1+0, the P2
counterexample) MUST be re-detected as pocketed — the
instrument must prove it can FIND pockets; pencil (hand) must
PASS the law; two fresh random nets must show 0 eval
mismatches.

**Cost cap:** one bounded battery ≤ ~30 min wall at nice 19
(500 trainings ≈ 10 s total at corpus speed + ~1340
enumerations, the [2,2,12,1] arm the heaviest at 2¹⁴ pattern
clips × 40 nets).

**Dated amendment 2026-11-23 (smoke, before the fire):** the
first smoke run crashed on a one-line adapter misuse
(net_pencil() already returns the P1 tuple convention; the
rp.Net adapter must not wrap it) — an instrument bug, not a
bar change; nothing was booked, the fire never started;
fixed, re-smoked, clean re-fire. Bars unchanged.

## DATED PROBE RESULTS 2026-11-23 (H046-P4 fired, 56.1 s) —
## K-LAND: the k₁ ≤ 2 candidate lemma is FALSE; the boundary
## moves to k₁ = 1

**Smoke clean before the fire** (pencil law PASS; the a1
positive control re-detected pocketed — the instrument proved
it can FIND pockets; two fresh random nets eval-clean).
**Fire: 1340 nets, evaluation agreement 1340/1340** (0
mismatches — every region's term equals ground-truth
evaluation on every net of every arm).

**The preregistered K-land bar is met: pockets occur at
k₁ = 2 in EVERY k₁ = 2 arm.** Per-arm incidence (first-hand
from h046p4-results.json):

- **Arm A (trained k₁ = 2): 12/200 = 6.0%** (fold 3/100,
  bump 9/100).
- **Arm C (random k₁ = 2): 13/440 = 2.95%** — per arch:
  [2,2,3,1] 2/100, [2,2,4,1] 3/100, [2,2,6,1] 3/100,
  [2,2,8,1] 2/100, [2,2,12,1] 3/40 (7.5% — the deepest k₂
  arm, suggestive only at n = 40).
- **The k₁ = 1 control: 0/100 — CLEAN.** k₁ = 1 is the new
  pocket-free candidate (below).
- **Power arms (the battery demonstrably could find
  pockets): B 16/200 = 8.0%** (k₁ = 3: 6/100; k₁ = 4:
  10/100); **D 14/400 = 3.5%.** Total 55/1340.

**THE P3 CONJECTURE-GRADE HINT IS RETRACTED (dated honesty).
** "Arch 0 has zero pocketed nets across all 15" was an
UNDERPOWERED ARTIFACT: at the now-measured 6% trained k₁ = 2
rate, P(0 pocketed in 12 nets) ≈ 0.94¹² ≈ 48% — the corpus
census said nothing. The preregistered 200-net arm settles
it. This is the falsification discipline working as
designed: a suggestive hint was preregistered as a
falsifiable candidate and the battery killed it.

**First-hand counterexamples (machine-verified, booked per
the K-land bar):**
1. **rnd-[2,2,4,1]-s44 (seed 40000+3000+44 = 43044):** class
   s₂ = (1,1,1,1) — ALL four layer-2 units active — realized
   as cells 4 (s₁ = (1,0)) and 8 (s₁ = (1,1)): TWO
   invisible-components. Mechanism: the cells sit in adjacent
   quadrants, but their traces on the shared layer-1 wall
   are DISJOINT — every crossing between the pockets flips
   an s₂ bit (cell 4's wall neighbors are cell 3 with s₂ =
   (0,1,1,1) and cell 7 with s₂ = (1,1,0,1); the all-active
   band wraps around a visible moat).
2. **Trained bump-k1z2-s8 (seed 30108):** class s₂ = (0,0,0)
   — the all-INACTIVE class — as cells 1 (s₁ = (0,1)) and 5
   (s₁ = (1,1)): two components; the a1-style dead-band
   mechanism, now with only two first-layer walls.

**The sharpened boundary: k₁ = 1.** 0/100 in the control arm,
plus a proof route (orchestrator analysis, next unit): at
k₁ = 1 the s₁ = 0 piece has EVERY layer-2 form constant
(all ReLUs dead → g_j = b2_j), so each class ≠ σ⁻ lives only
in the convex s₁ = 1 piece as a single convex cell; the σ⁻
class is the s₁ = 0 piece itself plus its near-wall strip on
the active side — connected pending the boundary/bloom case
analysis. **Candidate theorem (next unit): pockets require
k₁ ≥ 2.**

**Incidence is roughly FLAT in k₁ ∈ {2,3,4}** (trained 6%,
6%, 10%; random ~3.0%, 3.5%) — the "more walls wrap more"
story is dead. Pockets are a GEOMETRIC phenomenon — wall-
trace decoupling — not a wall-count phenomenon. Structural
context (orchestrator analysis, labeled unverified, the
theorem-form question's correct shape): in (a₁,a₂)-
coordinates the layer-2 forms are separable by definition
(g_j = b2_j + W₂[j,0]·u⁺ + W₂[j,1]·v⁺ — trivial algebra),
which forces per-class cells into rigid shapes whose axis
traces coincide IN THE PLANE; the observed pockets arise
exactly where the box geometry decouples those traces —
consistent with both booked mechanisms.

**Decision changed (rule 21):** the k₁ ≥ 3 candidate
condition is FALSIFIED and retracted; the coarsening
profile's pocket column is calibrated at 3–10% across
k₁ ∈ {2,3,4} with the wall-trace-decoupling mechanism
identified first-hand; the pocket-free theorem-form question
is now concrete: prove k₁ = 1 ⟹ pocket-free (the boundary
case), and characterize when class traces on a shared wall
decouple (the general case).

**P4 artifacts:** audits/h046-cut-communication/h046p4_probe.py
(+ h046p4-results.json, full output) and h046p4_adjudicate.py
— the first-hand dissection script. Adjudication note: the
dissection initially used the wrong seed (43444 vs 43044 —
an adjudication-side typo); the 540/540 arm-C reproduction
check caught it BEFORE booking; nothing was booked from the
wrong net; the typo is fixed in the committed script.

**Status:** remains CONFIRMED (TOY) — P1's measured content
and P2's fence stand; P3's census stands; P3's conjecture-
grade hint is retracted by P4 per its own preregistered
bars. Open residue: the k₁ = 1 boundary theorem (the natural
next unit); the general trace-decoupling characterization;
real-net legs user-gated.

## DATED FOLLOW-UP REGISTRATION 2026-11-23 (H046-P5; bars fixed
## before any verification work) — the k₁ = 1 boundary theorem
## (a PROOF unit)

**Plain-language question (rule 22):** "With only ONE
first-layer unit, can the second half's fingerprint classes
ever split into pockets — and can the reason be PROVED?" This
closes the threshold question opened by P4: if the theorem
holds, pockets require k₁ ≥ 2 EXACTLY (P4 measured them at
k₁ = 2 at 6%/3%).

**Theorem (candidate, to be proved and machine-checked):**
for any 2-hidden-layer exact net with k₁ = 1 first-layer
unit, on the pinned box: (a) every s₂-fingerprint class is a
single invisible-piece-adjacency component (pocket-free);
(b) the law (classes == invisible-components) holds.

**Proof plan (fixed before verification):**
1. One wall ℓ = {a₁ = 0}; two s₁-pieces: P⁻ = {a₁ ≤ 0} ∩
   box (convex), P⁺ = {a₁ > 0} ∩ box (convex).
2. On P⁻ every ReLU is dead → every layer-2 form is
   CONSTANT: g_j = b2_j → s₂|P⁻ ≡ σ⁻ (σ⁻_j = 1 iff b2_j > 0,
   the ≤ 0 → 0 convention). Only the class σ⁻ can have a
   P⁻-cell, and that cell is the whole piece.
3. Any class σ ≠ σ⁻: its cells lie in P⁺ only; within P⁺ the
   g_j are AFFINE → the σ-region is convex → exactly ONE
   cell → trivially pocket-free.
4. The class σ⁻: cells C⁻ = P⁻ and (possibly) C⁺ = the σ⁻-
   region in P⁺. If C⁺ = ∅: connected trivially. If C⁺ ≠ ∅:
   per-unit near-wall analysis shows C⁺ contains a thin
   strip along relint(ℓ ∩ box): units with b2_j ≠ 0 keep
   their sign for small a₁ > 0; units with b2_j = 0 have
   g_j⁺ = W2[j,0]·a₁ — constant sign on all of P⁺: if
   W2[j,0] > 0 then s_j = 1 ≠ σ⁻_j = 0 on all of P⁺ (so C⁺
   would be EMPTY — contradiction with C⁺ ≠ ∅); if ≤ 0 the
   constraint holds everywhere. Hence C⁺–C⁻ share
   relint(ℓ ∩ box), positive length, invisible (flips only
   s₁[0]) → one component.
5. Degenerate branches: wall missing/tangent to the box
   (single-piece box → each class one convex region); dead
   units (b2_j = 0 ∧ W2[j,0] = 0 → no constraint); the
   σ⁻-only net (all classes trivial).

**Machine verification design (fixed before running):**
(a) HAND-BRANCH NETS — one constructed net per proof branch:
   (i) generic b2 ≠ 0 strip case; (ii) b2_j = 0, W2[j,0] > 0
   (C⁺ = ∅ branch); (iii) b2_j = 0, W2[j,0] < 0 (no-
   constraint branch); (iv) dead unit branch; (v) wall
   tangent to the box; (vi) wall missing the box. Each: law
   must PASS, pocket-free, eval agreement 0 mismatches.
(b) EMPIRICAL BELT-AND-SUSPENDERS — 300 fresh random k₁ = 1
   nets (k₂ ∈ {2, 4, 8}, 100 each, seeds 60000 + 1000·ci +
   si): all must be pocket-free with 0 eval mismatches.

**Bars:**
- **W (theorem stands):** proof complete with all branches
  covered + all hand-branch nets verified + 300/300 random
  clean → the theorem is BOOKED (with the P4 counterexamples
  as the matching upper bound: the pocket threshold is
  k₁ = 2 EXACTLY at toy scale).
- **K (hole in the proof):** a branch resists, or any
  verification net shows a pocket or eval mismatch in the
  ANALYSIS → the theorem is weakened/fenced with the hole
  stated; nothing overclaimed.
- **X (instrument):** eval mismatch on a verification net →
  fix, re-smoke, dated amendment, re-run.

**Cost cap:** trivial — ≤ 2 min wall (hand nets + 300
small enumerations at nice 19).

## DATED PROBE RESULTS 2026-11-23 (H046-P5 fired, 2.5 s) — W:
## THEOREM BOOKED — at k₁ = 1 every fingerprint class is
## pocket-free; with P4 the pocket threshold is k₁ = 2 EXACTLY

(Instrument note: the first run crashed pre-verification on
a module-attribute typo (CEN.rp.Net, not CEN.R.Net) — fixed,
clean re-run; nothing was booked from the crashed run.)

**Verification (first-hand):** all six hand-branch nets OK
(generic strip 3 cells/2 fp; b2=0∧W>0 3/3; b2=0∧W<0 3/2;
dead unit 3/2; wall tangent 1/1; wall missing 1/1 — each
law PASS, pocket-free, eval 0 mismatches) AND 300/300 fresh
random k₁ = 1 nets clean. Full output + JSON committed.

**THEOREM (booked; proof below, branches machine-checked).**
For any 2-hidden-layer exact-rational net with k₁ = 1
first-layer unit, on the pinned box: every s₂-fingerprint
class is a single invisible-piece-adjacency component
(pocket-free), and the law (classes == invisible components)
holds.

**Proof.** Let a₁ be the first unit's pre-activation, ℓ =
{a₁ = 0} its wall, P⁻ = {a₁ ≤ 0} ∩ box and P⁺ = {a₁ > 0} ∩
box the two s₁-pieces (both convex; either may be empty).
Layer-2 unit j has pre-activation g_j = b2_j + W2[j,0]·
ReLU(a₁) — a continuous piecewise-affine function of x.

(1) On P⁻, ReLU(a₁) = 0, so g_j = b2_j is CONSTANT: the s₂
pattern on P⁻ is σ⁻ := (σ⁻_j), σ⁻_j = 1 iff b2_j > 0 (the
pre ≤ 0 → s = 0 convention). Hence only the class σ⁻ can
have a P⁻-cell, and that cell is the entire piece P⁻ (one
convex cell).

(2) Any class σ ≠ σ⁻ has all its cells in P⁺. On P⁺, each
g_j = W2[j,0]·a₁ + b2_j is affine, so the σ-region
{pre > 0 if σ_j = 1, pre ≤ 0 if σ_j = 0, all j} ∩ P⁺ is an
intersection of halfplanes with the convex box-piece —
CONVEX. So the class has exactly ONE cell → trivially
pocket-free, one component.

(3) The class σ⁻: cells are C⁻ = P⁻ and possibly C⁺ = the
σ⁻-region in P⁺. If C⁺ = ∅ the class is C⁻ alone ✓. Suppose
C⁺ ≠ ∅. Per unit on P⁺: if b2_j ≠ 0 then g_j = W2[j,0]·a₁ +
b2_j keeps sign(g_j) = sign(b2_j) = σ⁻_j for all small a₁ >
0; if b2_j = 0 then g_j = W2[j,0]·a₁ has CONSTANT sign on
P⁺ — W2[j,0] < 0 gives s_j = 0 = σ⁻_j everywhere (no
constraint), W2[j,0] = 0 gives g_j ≡ 0 → s_j = 0 (dead unit,
no constraint), and W2[j,0] > 0 would give s_j = 1 ≠ σ⁻_j =
0 on ALL of P⁺, contradicting C⁺ ≠ ∅. So every unit's σ⁻-
condition holds on a thin strip of P⁺ along relint(ℓ ∩ box)
(finitely many units → intersect the strips, still positive
width; positive length since the wall crosses the box with
P⁺ nonempty). The strip is in C⁺ and shares relint(ℓ ∩ box)
with C⁻: a positive-length wall piece whose crossing flips
only the s₁ bit — INVISIBLE adjacency. So the class σ⁻ is
one component ✓.

(4) Degenerate geometry: if ℓ misses or is tangent to the
box, one piece is empty and the box is a single s₁-piece;
every class is one convex region (by (2)'s affine argument
on whichever side is nonempty, or (1)'s constancy) ✓.

All classes are single invisible-components; the law holds.
∎

**Corollary (the threshold, with P4).** Pockets require
k₁ ≥ 2 EXACTLY at toy scale: k₁ = 1 never pockets (theorem),
k₁ = 2 pockets at 6.0% trained / 2.95% random (P4's
machine-verified counterexamples, wall-trace decoupling).
The P3 hint ("k₁ ≥ 3") is retired; the theorem-form question
for k₁ ≥ 2 is the general trace-decoupling characterization
(open).

**Decision changed (rule 21):** the H046 pocket story is now
a closed pair — a proven lower bound (k₁ = 1 pocket-free,
with mechanism: layer-2 constancy on the all-dead piece) and
measured pocket incidence at the threshold (k₁ = 2) with the
decoupling mechanism machine-verified first-hand.

**P5 artifacts:** audits/h046-cut-communication/h046p5_probe.py
(+ results JSON, full output).

**Status:** remains CONFIRMED (TOY). Open residue: the
general k₁ ≥ 2 trace-decoupling characterization; real-net
legs user-gated.

## DATED NOVELTY BLOCK 2026-11-23 — the pocket content's
## geometry-side nearest works (scan logged in
## knowledge/frontiers/NOVELTY-SCAN-LOG.md; verified
## first-hand; independent of P6's outcome)

The P1 nearest works position the thread on the
COMMUNICATION side; the pocket content (P4/P5, and the
fingerprint-class geometry generally) is load-bearing on the
GEOMETRY side and now carries its own verified set:

1. **Hanin–Rolnick, NeurIPS 2019 (arXiv:1906.00904).** Their
   Lemma 2 — activation regions are the connected components
   of the input space minus the bent hyperplanes — is the
   governing frame: a fingerprint class is a UNION of their
   components, and the pocket question is exactly when such
   a union is connected. Delta: they count components and
   characterize their FACE structure (their Appendix C
   "partial activation regions" pin k neurons AT their
   breakpoints — lower-dimensional faces, NOT wildcarded
   projections); connectivity of projection unions is never
   posed. NAMING HAZARD: this record never calls the
   classes "partial activation regions."
2. **Gaines–Bi, ICLR 2026 (Characterizing the Discrete
   Geometry of ReLU Networks).** The region complex's
   connectivity graph (nodes = regions, edges = shared
   faces; average degree ≤ 2·input-dim; diameter bounds).
   Delta: global graph parameters of the FULL complex; a
   pocketed net is unremarkable in their parameters — the
   projection-class connectivity question is invisible
   there, and there is no communication reading.
3. **Serra et al., ICML 2018.** Activation patterns "up to a
   layer l" — the PREFIX coarsening, used for
   one-layer-at-a-time counting bounds. Delta: counting
   only; no connectivity analysis of any coarsening; the
   communication object here is the SINGLE-LAYER projection
   (the second layer's pattern with the first WILDCARDED).
4. **Moser et al., IJCAI 2022 (+ Bianchini–Scarselli 2014).**
   Hamming-space connectedness of activation-pattern sets;
   Betti-number complexity. Delta: combinatorial and
   topological invariants of pattern SETS, not input-space
   adjacency connectivity of the regions realizing them.

Verdict (scan-grade, logged): SCOPED-NOVEL — the
layer-projection-class connectivity (measured incidence, the
wall-trace-decoupling mechanism, the exact k₁ = 2 threshold)
has no found occupant.

## DATED FOLLOW-UP REGISTRATION 2026-11-23 (H046-P6; bars
## fixed before fire; registration to be committed before
## results exist, the P4 pattern) — the box-geometry
## question: is the wall-trace decoupling the ONLY pocket
## route at k₁ = 2?

**Plain-language question (rule 22):** "The k₁ = 2 pockets
found in P4 sit in adjacent quadrants whose shared-wall
traces are decoupled by the BOX. If the box is made so large
that it contains every wall crossing and bend, does the law
ALWAYS come back — for every net that pocketed on the pinned
box, and for fresh nets?" This tests the load-bearing
mechanism claim of P4 (wall-trace decoupling as the pocket
route) against the alternative that pockets are intrinsic to
the weight structure.

**The in-plane rigidity story (orchestrator analysis,
labeled unverified — the analysis this probe falsifies):**
in (a₁,a₂)-coordinates the layer-2 forms are separable
(g_j = b2_j + W2[j,0]·u⁺ + W2[j,1]·v⁺), forcing each
class's cells into rigid shapes (two axis-strips V, H and
one quadrant polygon D, plus the σ⁰ corner cell) whose wall
traces COINCIDE in the plane; a positive-area V-cell forces
D's existence adjacent to it (the V-lift: points lift off
the axis by continuity of the separable forms; same for H);
hence IN THE PLANE every class is connected, and pockets
require the box to cut the traces.

**Population and design (fixed before fire):**
1. **Reproducibility gate:** rebuild ALL 1340 P4 nets
   verbatim (P4.build_arms), re-profile at the pinned box,
   and assert the pocketed-tag set equals the committed
   h046p4-results.json's (55 tags). Any mismatch → X
   protocol.
2. **The W/K population:** the 25 k₁ = 2 pocketed nets (13
   random + 12 trained), re-profiled at BOX = 100 (the huge
   box; every wall/bend of these weight scales lies well
   inside), each with eval agreement.
3. **Fresh battery:** 300 fresh random [2,2,k₂,1] nets, k₂ ∈
   {3,4,8} × 100 seeds (seeds 70000 + 1000·ci + si), profiled
   at BOX = 100.
4. **Exploratory (no W/K dependence, recorded only):** the 30
   k₁ ≥ 3 pocketed P4 nets (16 trained + 14 random) at
   BOX = 100 — the separable-forms analysis is k₁ = 2
   specific; no claim is registered for k₁ ≥ 3.

**Bars:**
- **W (the box-geometry law stands):** gate passes AND all
  25 k₁ = 2 pocketed nets become POCKET-FREE at BOX = 100
  AND all 300 fresh nets pocket-free AND 0 eval mismatches
  anywhere → BOOKED: "k₁ = 2 pockets are a box-geometry
  effect (trace decoupling); the in-plane class structure is
  rigid" as a measured law, with the lift-lemma analysis
  still labeled unverified proof-sketch; the exact
  characterization (which box cuts create which pockets)
  remains open.
- **K (the story is wrong):** any k₁ = 2 pocket survives at
  BOX = 100 or appears among the fresh 300 → the in-plane
  rigidity claim is FALSE as stated; the surviving
  counterexample + mechanism booked first-hand; the P4
  mechanism story revised.
- **X:** any eval mismatch or gate failure → fix, re-smoke,
  dated amendment, clean re-fire; nothing booked from the
  bad run.

**Cost cap:** ≤ ~10 min wall at nice 19 (the 1340-net gate
re-run ≈ 1 min + 25 + 30 huge-box re-profils + 300 fresh
enumerations at ≤ 2¹⁰ patterns).

## DATED ADJUDICATION 2026-11-23 (H046-P6) — K-LAND; THE
## MECHANISM DISSECTED FIRST-HAND; THE LAW SHARPENED INTO A
## THREE-TIER STRUCTURE

**Outcome per the registered bars: K** — a k₁ = 2 pocket
survives at BOX = 100. The registered box-geometry law
("all pocket-free at the huge box") is FALSE as stated.

**The numbers (h046p6_probe.py, gate + arms verbatim):**
- Reproducibility gate PASSED: the 1340 rebuilt P4 nets
  reproduce exactly the committed 55 pocketed tags.
- W/K population: 23/25 k₁ = 2 pocketed nets become
  pocket-free at BOX = 100. Survivors: **bump-k1z2-s92**
  (1 pocketed class, eval 45/45) and **rnd-[2,2,12,1]-s18**
  (2 pocketed classes, eval 143/143).
- Fresh battery: **12/300** fresh k₁ = 2 nets pocket at
  BOX = 100 — incidence RISES with k₂: k₂ = 3: 3/100,
  k₂ = 4: 4/100, k₂ = 8: 5/100. Zero eval mismatches
  anywhere (1340 + 325 + 300 profiles all clean).
- Exploratory k₁ ≥ 3: 10/30 still pocketed at BOX = 100
  (recorded, no bar).

**Dissection (first-hand; h046p6_adjudicate.py, all three
survivors):** det(W1) ≠ 0 in every dissected survivor —
the walls are NON-parallel; the parallel-wall escape is not
the mechanism. The bump-k1z2-s92 mechanism, derived by hand
from the dissected weights: the pocketed class σ = (0,1,0)
has cells {Q01, Q10, Q11}; the Q01–Q11 invisible edge exists
(their shared-wall chord reaches), but the Q10 strip (V) is
isolated. On the shared wall {a₂ = 0} the coordinate
u = (469x − 16611)/21248 spans only [−2.99, **1.4253**] at
BOX = 100, while the class's V-side trace interval starts at
u = **64/35 ≈ 1.8286** (g₀ = −35/128·u + ½ ≤ 0): the shared
wall segment between V and D is EMPTY — the wall chord is
too short to carry the trace. Where the in-plane rigidity
story went wrong: the V-lift argument is valid IN THE PLANE,
but the box's image under layer 1 is a thin slanted
parallelogram (edge ratio ≈ 9 : 324 for s92) — "the box
contains every crossing" does NOT imply "the image carries
the in-plane adjacencies"; the image's chords are short in
the u-direction.

**The razor (mechanism confirmed at unit resolution):** the
chord end u_max(B) = (469B − 16611)/21248 grows linearly in
B, so the pocket must heal at B* where u_max = 64/35:
**B\* = 1941257/16415 ≈ 118.26**. Machine (h046p6_verify.py):
s92 POCKETED at B ∈ {100, 117, 118}, POCKET-FREE at
B ∈ {119, 120, 150} — exactly at the hand-computed threshold,
eval 45/45 at every box.

**The corrected law (machine-verified on all 14 k₁ = 2
BOX = 100 survivors):** non-parallel k₁ = 2 pockets live in
BOUNDED box-windows. Escalation: at B = 200, 6/14 still
pocketed; at B = 10⁴ and B = 10⁶, **0/14**. BOOKED (toy
law): for k₁ = 2 with det(W1) ≠ 0, every fingerprint-class
pocket heals at finite box scale — the wall chords sweep the
trace intervals linearly in B. The P4 wall-trace-decoupling
mechanism is thereby REFINED, not refuted: a k₁ = 2 pocket is
exactly a finite-box window in which an image chord falls
short of the class's trace interval.

**The k₁ ≥ 3 discontinuity (exploratory, no bar — the next
unit's question):** all 10 k₁ ≥ 3 nets still pocketed at
BOX = 100 REMAIN pocketed at **B = 10⁶** — 10/10. The
healing phenomenon does not extend past two walls. Conjecture
(labeled): at k₁ ≥ 3, class cells in different chambers can
meet only at measure-zero wall intersections; uniform box
growth preserves measure-zero contacts, so those pockets are
PERMANENT.

**Standing three-tier pocket law after P6:** k₁ = 1:
pocket-free, proved (P5). k₁ = 2 (det ≠ 0): pockets exist but
only in bounded box-windows — transient, all heal (14/14 +
the s92 razor). k₁ ≥ 3: pockets persist at least to B = 10⁶
(10/10); permanence open.

**Next unit (H046-P7, to preregister before fire):**
plain-language question: "do three-wall pockets last forever,
and can the exact closing formula for two-wall pockets be
written down?" (i) the healing THEOREM: explicit B* from the
weights (the chord-vs-interval race), proof for every
non-parallel k₁ = 2 net — the lift lemma restated in the
image (fixing the plane-vs-image distinction P6 exposed);
(ii) the det = 0 (parallel-wall) case: the chord is
u-constant — permanent pockets predicted, construct or
refute; (iii) k₁ = 3 permanence: the point-contact mechanism,
an adversarial hand construction + escalation sweep. Goal
property: interpretability (how many pieces a fingerprint
class shatters into — the coarsening profile of the region
index); scale: toy.

## DATED REGISTRATION 2026-11-23 (H046-P7; bars fixed
## before any instrument or results; registration committed
## BEFORE the probe exists — the P4/P6 pattern) — the closing
## formula and the permanence tiers

**Plain-language question (rule 22):** "When you zoom the
viewing box out, do the disconnected pieces of a network's
fingerprint classes reconnect — and can we predict the
EXACT zoom level where each reconnection happens? Which
pockets last forever?" Goal property: INTERPRETABILITY (the
coarsening profile of the stored region index — the pocket
column gains its scale law and a computable per-net closing
scale); scale: toy.

**Three legs, one battery:**

**L1 — the closing formula + healing theorem (k₁ = 2,
det(W1) ≠ 0).** Claim to test: for every 2-hidden-layer net
with k₁ = 2 and non-parallel layer-1 rows, there is an
explicit, exactly-computable box scale B\*_net (a max of
finitely many chord-vs-interval races, one per fingerprint
class per shared wall) such that for every B ≥ B\*_net the net
is pocket-free, and for B < B\*_net any pocket present is
one of the races not yet won. Mechanism (from the P6
dissection): the box-image parallelogram's chord along each
layer-1 wall grows linearly in B (positive slope iff
det(W1) ≠ 0); a class pockets exactly while some shared-wall
chord falls short of the class's trace interval on that wall.
Falsifier: compute B\*_net exactly (Fractions) for each of
the 14 P6 k₁ = 2 BOX = 100 survivors and run the razor at
floor(B\*)/ceil(B\*): the formula predicts POCKETED at
floor, POCKET-FREE at ceil — 14 independent two-sided
checks. A single razor failure = a missed branch = K on L1.

**L2 — the parallel-wall case (k₁ = 2, det(W1) = 0).**
Prediction (mechanism-derived, labeled): with parallel rows
u, v are both affine in one linear functional ℓ, so the
class's per-chamber ℓ-intervals are box-INDEPENDENT (the box
only truncates them); a pocket arising from non-chaining
intervals NEVER heals — permanent at k₁ = 2. Falsifier: an
explicit constructed parallel k₁ = 2 net, machine-verified
pocketed at B = 2 and profiled at B = 10⁶ (prediction:
still pocketed). If it heals, the parallel prediction is
wrong and the tier structure is revised.

**L3 — k₁ ≥ 3 permanence.** Prediction (mechanism-derived,
labeled): with ≥ 3 walls, class cells in different chambers
can meet only at measure-zero wall intersections (corners);
uniform box growth preserves measure-zero contacts, so such
pockets are PERMANENT. Falsifiers: (a) an explicit
constructed 3-wall point-contact net, machine-verified
pocketed at B = 2 and profiled at B = 10⁶ (prediction:
still pocketed); (b) first-hand dissection of ≥ 2 of the 10
P6-persistent k₁ ≥ 3 corpus nets (bump-k13-s4,
rnd-[2,3,8,1]-s24): the pocketed classes' cross-component
contacts must be measure-zero (point/corner, no
positive-length shared wall piece).

**Bars:**
- **W (three-tier law with mechanisms at every tier):**
  14/14 razors land exactly (pocketed at floor(B\*), free at
  ceil(B\*), eval clean at both) AND the L2 construction
  persists at 10⁶ AND the L3 construction persists at 10⁶
  with ≥ 2 corpus dissections showing measure-zero contacts
  → BOOKED: k₁ = 1 pocket-free (P5, proved); k₁ = 2
  non-parallel: transient with the exact closing formula
  B\*_net (a new computable per-net datum of the region
  index); k₁ = 2 parallel: permanent (construction); k₁ ≥ 3:
  permanent pockets exist (construction + corpus
  mechanism). The closing formula joins the coarsening
  profile as a derived column.
- **K (the story is wrong somewhere):** any razor fails
  (a missed branch — locate it, revise the formula) OR a
  construction heals at 10⁶ (permanence wrong at that tier —
  revise the tier structure) → book the deviation and the
  corrected mechanism first-hand.
- **X:** any eval mismatch or instrument failure → dated
  amendment; nothing booked from the bad run.

**Cost cap:** minutes-class (the 14 razors = 28 profiles;
constructions = hand nets × 2 boxes; dissections = the P6
adjudicate script reused) — bounded foreground battery at
nice 19, no heavy-queue impact.

## DATED ADJUDICATION 2026-11-23 (H046-P7) — W ON ALL THREE
## LEGS: THE CLOSING FORMULA IS EXACT (14/14 TWO-SIDED
## RAZORS), THE PERMANENCE TIERS ARE CONSTRUCTED, AND THE
## THREE-TIER POCKET LAW IS COMPLETE

**Outcome per the registered bars: W.** Instrument
(h046p7_probe.py, exact Fractions; smoke self-adjudicated:
the s92 formula value reproduces the hand-derived
1941257/16415 EXACTLY before the battery ran).

**L1 — the closing formula.** For k₁ = 2, det(W1) ≠ 0,
non-both-void nets: B\*_net = max over pocket-capable
fingerprint classes σ of B_racemax(σ) — the chord races:
raceV = the exact L∞-minimum of the preimage of
{v = 0, u ∈ I_σ} (the V–D shared-wall chord vs the class's
V-side trace interval), raceH on {u = 0, v ∈ J_σ}, and for
σ⁰ the wall-crossing point's L∞ norm — restricted to
classes whose second cell appears below B_racemax
(the never-pocketing exclusion). Pocket-capable class
pockets exactly on (B₂, B_racemax]. **14/14 two-sided
razors PASS**: every survivor POCKETED at floor(B\*),
POCKET-FREE at floor(B\*)+1, evaluation agreement clean at
both boxes, B\* ∈ [100.79, 916.20] (all exact rationals in
h046p7-results.json; internal consistency: the fresh
rnd-[2,2,4,1]-s75 has B\* ≈ 100.79 — its window just barely
contains the P6 box, as its BOX=100 pocket required).
**The closing scale B\*_net is hereby a computable per-net
datum of the region index.**

**L2 — permanent pockets at k₁ = 2, both escape routes.**
The parallel-wall construction (W1 rows (1,0),(2,0):
class (0,0) = {strip x ≤ −½} ∪ {middle (−½,−¼]} ∪ {x ≥ 1};
the interval endpoints are weight-fixed, so the middle and
outer cells never touch): POCKETED at B = 2 AND B = 10⁶,
eval clean. The σ⁰-void non-parallel construction (units
(1,−2,0),(−2,1,0) with b2 = (0,0) killing V\_{σ⁰} and
H\_{σ⁰}; class (0,0) = {Q00 whole, Q11 wedge} touching only
at the origin): POCKETED at 2 AND 10⁶ — and the formula's
both-void scope exclusion FIRED on exactly this net (the
scope restriction is real, not vacuous). Permanent pockets
at k₁ = 2 exist precisely on the two scope escapes.

**L3 — permanent pockets at k₁ = 3, construction + corpus.**
The 3-wall construction (walls x = 0, y = 0, x+y = 1; class
(0,0) = chamber (0,0,0) whole + triangle part + wedge part;
the (0,0,0) cell is isolated because the class is ABSENT on
both intermediate chambers): POCKETED at 2 AND 10⁶, eval
clean — the third wall is structural (it creates the
triangle chamber), not a spectator. Corpus dissections at
B = 10⁶ (bump-k13-s4, rnd-[2,3,8,1]-s24): each pocketed
class has 2 components with ZERO cross-component
positive-length shared wall pieces and POSITIVE minimum
separation (min squared distances 3.9e11 and 1.2e11 — the
components are ~6×10⁵ apart). **Mechanism label corrected
(honest):** the P6-block conjecture said point-contact
(measure-zero corner touches); the dissections show
CHAMBER-ABSENCE (the components do not touch at all — the
class is absent on every chamber between them, and those
memberships are weight-fixed, hence permanent). The
registered bar ("no positive-length shared wall piece") is
met with room to spare; the specific mechanism is the
absence one, and the constructed k₁ = 3 net realizes the
same mechanism — construction and corpus agree.

**THE THREE-TIER POCKET LAW (booked, complete at toy
scale):**
1. **k₁ = 1:** pocket-free at every box — PROVED (P5).
2. **k₁ = 2:** pockets exist (P4: ~6% trained, ~3% random);
   - det(W1) ≠ 0 ∧ not both-void: every pocket lives in a
     bounded box-window and heals at the exactly-computable
     closing scale B\*_net (P6 + P7: 14/14 razors);
   - det(W1) = 0 (parallel walls): permanent pockets exist
     (construction);
   - both-void (σ⁰ killed on both sides by b2 = 0 units):
     permanent pockets exist (construction).
3. **k₁ ≥ 3:** permanent pockets exist (construction
   persisting at 10⁶; 10/10 persistent corpus nets; the
   chamber-absence mechanism, machine-verified on corpus).
   Open residue (labeled): whether EVERY k₁ ≥ 3 pocket is
   permanent — existence is constructed and the corpus
   persists, but a transient k₁ ≥ 3 pocket is not refuted.

**Scope honesty:** all at toy scale (2-input, exact
Fraction nets, the P1 enumerator's sign convention); the
formula's proof obligations (the in-image lift lemma, the
chord-growth lemma, the aliveness-below-race inequality)
are machine-corroborated on 14 nets + 2 hand-checked cases
but not written as a formal proof — the record's next
consolidation step; real-net legs remain user-gated per
STATE.md.

**Correction to the P7 open-residue line (dated 2026-11-23,
first-hand reread of the P6-verify data):** "a transient
k₁ ≥ 3 pocket is not refuted" was stale — the P6-verify
exploratory arm already MEASURED them: of the 30 P4 nets
pocketed at BOX = 2, only 10/30 were still pocketed at
BOX = 100 — the other 20 are TRANSIENT k₁ ≥ 3 pockets
(healed between boxes 2 and 100). k₁ ≥ 3 pockets come in
both kinds. The refined open residue: whether the 10
persistent corpus nets are PERMANENT — the chamber-absence
dissection on two of them (weight-fixed class membership)
says yes, but healing beyond 10⁶ is not refuted. **RESOLVED
2026-11-23 (H046-P8): all 10 are PERMANENT — proved, not just
persisted; see the P8 results block below.**

## DATED PROBE REGISTRATION 2026-11-23 (H046-P8; bars fixed
## before any instrument or result)

**Plain-language question (rule 22):** "Do the box-persistent
k₁ ≥ 3 pockets heal at some larger box after all, or are they
truly permanent — and can PERMANENCE itself be decided exactly,
per net, at finite cost?" Goal property: INTERPRETABILITY (the
pocket law's tier-3 permanence — the boundary theory of when
the coarsening index stabilizes); scale: TOY (exact-arithmetic
corpus + constructions).

**The monotonicity lemma (proved here).** For a 2-input,
2-hidden-layer net: (1) each activation-pattern region is
convex (layer-1 halfplanes; layer-2 halfplanes affine given
s1), so a pattern realized at any box is realized at every
larger box — cell sets grow monotonically. (2) Invisible
adjacency (same fingerprint, s1 Hamming-1, positive-length
shared wall piece) is WEIGHT-DETERMINED: the unbounded shared
piece does not move; the box only truncates it, monotonically.
(3) Every shared piece is delimited by intersections of the
net's line family (layer-1 walls and the per-s1 layer-2 wall
lines) — all vertices of the per-s1 arrangements; hence at
B\\* := 2·max|vertex coordinate| + 2 (computed EXACTLY per net
over all per-s1 line pairs), every positive-length piece meets
box_{B\\*}, and the invisible-adjacency graph at B\\* IS the
UNBOUNDED graph. (4) Merges are monotone (a chained class stays
chained). CONSEQUENCE: a fingerprint class disconnected in the
unbounded graph is disconnected at every box — its pocket is
PERMANENT; connected — it heals by B\\*. Permanence is exactly
decidable per net at finite cost.

**Design.** The 10 persistent corpus nets (P6-verify: pocketed
at 10⁶; tags/seeds recomputed: bump-k13-s4/s45 = trained bump
[2,3,2,1] seeds 32014/32055; fold-k14-s11/s32 = trained fold
[2,4,2,1] seeds 32111/32132; rnd-[2,3,8,1]-s24/s78 = seeds
51024/51078; rnd-[2,4,8,1]-s14/s19/s51/s92 = seeds
52014/52019/52051/52092) plus the three P7 permanence
constructions (parallel, σ⁰-void, 3-wall). For each net: compute
B\\* exactly; enumerate at the check box max(B\\*, 10⁶); compare
the per-class component structure there against a fresh 10⁶
enumeration (which must reproduce P6-verify's pocketed-class
counts: 1/2/1/1/1/3/1/4/7/2). For B\\* ≤ 10⁶ the 10⁶ graph is
already the unbounded one and P6-verify's data plus the lemma
already settle permanence — the probe still re-verifies.

**W (support):** every pocketed class of all 13 nets has the
same component structure at the check box as at 10⁶ (no
healing anywhere) — tier-3 corpus permanence AND the three
construction permanences are PROMOTED from
"persists-at-10⁶ + mechanism" to PROVED-per-net (lemma + exact
unbounded graph); the three-tier law's permanence claims close.

**K (weaken; the refined law is booked):** any pocketed class
heals between 10⁶ and the check box — the "persistent" tier is
revised to transient-with-larger-closing-scale, the every-B*
closing-scale question opens as the follow-up, and the
chamber-absence mechanism reading is re-examined on that net
first-hand.

**X (instrument):** eval mismatch, or a monotonicity violation
(component count at the larger box EXCEEDING the 10⁶ count —
impossible by the lemma; indicates an instrument bug), or the
10⁶ re-enumeration failing to reproduce P6-verify. Nothing is
booked from a failed smoke (smoke: pencil law PASS; the 3-wall
construction pocketed at its check box; bump-k13-s4 reproducing
pocketed_cls = 1 at 10⁶).

**Cost cap:** one bounded battery, ≤ ~45 min wall at nice 19
(the P6-verify exploratory precedent: 30 nets at 10⁶); the
13-net check is strictly cheaper in the median (B\\* ~ 10³–10⁵).

**Honest scope:** the lemma is elementary (convexity +
monotonicity + finite arrangement); the contribution is the
decidability datum: permanence of the coarsening pockets is a
per-net decidable property, machine-checked on the full
persistent corpus — closing the three-tier law's open residue.

**DATED AMENDMENT 2026-11-23 (H046-P8; before the re-fire; first
fire VOID, nothing booked).** The registration's seed line
mis-derived the [2,4,8,1] family: in P4's arm D,
D_ARCHS = [[2,3,2,1], [2,3,8,1], [2,4,2,1], [2,4,8,1]], so
[2,4,8,1] is ci=3 — seeds **53014/53019/53051/53092**, not
52014/52019/52051/52092 (those are [2,4,2,1] seeds, ci=2). The
first fire X'd on its own P6-reproduction assert at
rnd-[2,4,8,1]-s51 (fresh 10⁶: 3 pocketed classes vs P6-verify
7); the corrected seeds were verified first-hand against
P6-verify (7/1/4/2 — all MATCH) before this amendment. Honest
warning recorded: the two earlier "matches" at s14/s19 were
COINCIDENTAL — the wrong [2,4,2,1] nets happened to carry the
same pocketed-class counts (1, 4) as the P6 tags; count-only
comparisons can pass on the wrong net, which is exactly why the
per-class structure comparison and the s51 strictness were
load-bearing. The probe's seed table is corrected; re-fire from
smoke.

## DATED PROBE RESULTS 2026-11-23 (H046-P8) — W; THE TIER-3
## PERMANENCE CLAIMS ARE PROVED

Battery: 4.2 s wall at nice 19 (the 45-min cap never near).
Instrument: audits/h046-cut-communication/h046p8_probe.py
(results json + full output alongside). The smoke self-
adjudicated (pencil law PASS; the 3-wall construction pocketed
at its check box with 39/39 eval; bump-k13-s4 reproducing
pocketed_cls = 1). The first fire X'd on its own P6-
reproduction assert (the seed-table slip — see the dated
amendment; first fire VOID, nothing booked); the clean re-fire
ran from smoke.

**W, met on every bar.** All 13 nets — the 10 persistent k₁≥3
corpus nets and the three constructions — show the SAME
per-class component structure at the check box as at 10⁶: no
healed class anywhere, no new cells (the cell sets are final),
and every fresh 10⁶ enumeration reproduces P6-verify's counts
exactly (1/2/1/1/1/3/1/4/7/2). Evals clean throughout (exact
per-net agreement on 20–332 interior probes).

**The sharper finding.** Every net's B\\* lies in [2, 190207]
— all far below 10⁶. By the monotonicity lemma this means the
P6-verify 10⁶ enumerations were ALREADY the unbounded adjacency
graphs: the corpus's "persists to 10⁶" was always "persists
forever". The 10⁶ box was ~5×10³–5×10⁵ times larger than
needed; the unbounded structure closes at weight-scale boxes.
Permanence of a coarsening pocket is thus a per-net DECIDABLE
property at negligible cost (the B\\* computation is a
line-pair vertex scan; seconds), and all 13 claimed-permanent
cases are now PROVED-per-net rather than persisted-at-scale:
the 10 corpus nets via lemma + exact unbounded graph, the
parallel and σ⁰-void constructions at B\\* = 2, the 3-wall
construction at B\\* = 4.

**Adjudication.** W (no healing anywhere; tier-3 corpus
permanence + all three construction permanences promoted to
proved-per-net); K never fired; X fired once pre-amendment
(the seed slip — the battery's own P6-reproduction assert did
its job, and the amendment records the honest warning that
two of the wrong-net counts coincidentally matched: count-only
comparisons can pass on the wrong net). The three-tier law's
open residue is CLOSED: k₁=1 pocket-free (proved); k₁=2
transient with exact B\\*ₙₑₜ / permanent (constructed, now
proved); k₁≥3 both kinds (20/30 transient by box 100, 10
PERMANENT — proved). Remaining: formal write-up of the
lift/chord lemmas; user-gated real-net legs.

Honest scope: the lemma is elementary (convexity, monotonicity,
finite arrangements); the contribution is the decidability
datum — permanence is decidable per net at negligible cost,
machine-checked on the full persistent corpus — and the
observed B\\* ≪ 10⁶ gap (weight-scale closure of the unbounded
graph), which no source in the scan treats.


## DATED ADDENDUM 2026-11-23 — the lift/chord lemmas are
## WRITTEN OUT (the P7 proof obligations discharged; soundness
## proved, sharpness honestly bounded by SIDE-CONDITION S)

The residue named above ("formal write-up of the lift/chord
lemmas") is landed as
audits/h046-cut-communication/closing-formula-lemmas.md.
Contents: Lemma A (the contact inventory — the corrected
in-image lift: the D-cell's wall trace is exactly
closure(I_σ)/closure(J_σ), so the V–D/H–D contacts are the
chords over the strip intervals and nothing else; convexity of
every per-chamber cell; the complete five-entry contact
inventory with the positive-length convention); Lemma B
(chord-growth: every race is an exact finite rational —
endpoint/kink minima on nondegenerate preimage lines — with
the strict opening criterion B > r(P) and monotone opening);
Lemma C (aliveness-below-race: pockets confined to
(B₂(σ), B_racemax(σ)]); and the soundness theorem (pocket-free
for every B > B\*_net, healing by floor(B\*)+1 at the
latest), with the both-void and parallel scopes restated.

**The write-up's own finding (first pass, first-hand):** the
first writing pass surfaced a σ⁰ side-contact subtlety the P7
razors never exercised: C00 can touch the V/H strips along
the RAYS {u = 0, v < 0} / {v = 0, u < 0} whenever
lo(I_σ⁰) = 0 (resp. lo(J_σ⁰) = 0) — contacts the formula's
race set does not carry explicitly (it carries the
corner-crossing norm B_cross for σ⁰). The repair is the
DOMINATION FACT: both rays contain the image point (0,0), so
their races satisfy m_(c), m_(d) ≤ B_cross — hence B_cross
dominates them, SOUNDNESS of B\*_net holds in full generality
(k₁ = 2, det ≠ 0, non-both-void), and the formula's
conservative σ⁰ handling costs only potential SHARPNESS. The
scratch diagnostic
(scratch-sigma0-side-contacts.py, adjudication-support
scratch) shows the enabler is UBIQUITOUS — lo(I_σ⁰) = 0 on
14/14 corpus survivors (with zero zero-bias units; the
±k/64, k ≥ 1 corpus rule forbids b2 = 0, so σ⁰ is
unambiguous) — yet the overestimate never binds: all 14
two-sided razors passed, so on every corpus net the argmax
class's binding contact was a genuine chord race or the
corner itself. SHARPNESS therefore remains
MACHINE-VERIFIED, NOT PROVED — stated as SIDE-CONDITION S in
the lemma document, with the per-net computable check
(compare m_(c), m_(d) against B_racemax whenever a σ⁰ class
argmaxes) recorded as the formula's one open side obligation.
A constructed ray-dominated counterexample would demote
sharpness to "sound upper bound only" without touching the
three-tier law's qualitative tiers. The user-gated real-net
legs remain gated.
