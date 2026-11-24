# H019 — The flat expansion: a net's function as affine + wall hinges +
## flat-localized max generators (a canonical normal form that works
## OUTSIDE the pocket, with the pocket as its sparse stratum)

Status: **SEEDED (registered)** — orchestrator ADJUDICATION 2026-11-21
late (creative wave 3, λ98, fired 2026-11-21 per GOAL.md §7/§28 rule
14; exploratory per GOAL.md §18 — not a research result; adjudicated:
PROMOTED from SEEDED-DRAFT after first-hand review — see the
adjudication layer in audits/lambda98-creative-wave3/report.md; the
adjudication adds a battery-scope note: the L1 dimension battery must
also cover a PARALLEL-lines case, still simple, not yet in the seed's
n-list). Family: **approximation-theoretic
algebra / spline-module structure** (exact-representation family; the
wave's HIGHER-RISK, bigger-if candidate). Seeded jointly by [C-28]–
[C-31] (knowledge/sources.md l.274, l.277), the H008 domain laws, and
exp-041/D023.

## Central insight

Three of this week's assets are three views of one structure. (1) The
H008 domain law (hypotheses/H008-… l.321–354, l.372–417): unbiased
shallow nets are UNIVERSALLY CK (constant per-wall jumps — every
f = Σcᵢσ(wᵢ·x) is a hinge sum), and depth alone produces sheaf-type
jumps. (2) exp-041/D023 (experiments/exp-041-fg2-jumpvector-skeleton/
README.md l.44–59, l.201–215): a wall's jump is constant per
SUBSEGMENT — it changes only at points where the adjacent-cell
structure changes, i.e. at crossing points of walls. (3) The
Kahlert–Chua line [C-28] + the H006 dated verdict: the CK pocket is
exactly the constant-jump class. The unifying claim (derivable,
seconds-checkable): **in 2D, the sheaf phenomenon is FLAT-LOCALIZED —
the deviation of any continuous PWL f (kinks within its functional
arrangement A) from the hinge class lives entirely at NON-SIMPLE
flats, i.e. points where ≥ 3 walls concur.** Hand derivation at seed
(λ98, needs machine corroboration): for a SIMPLE arrangement of n
lines, dim S(A) = n + 3 = dim(affine ⊕ hinges) — so every f is a
hinge combination and constant-jump (CK is EVERYTHING on simple
arrangements; checked by exact constraint counting at n = 1, 2, 3, 4);
a k-fold concurrent point adds exactly δ = k − 2 dimensions —
Kahlert–Chua's classical degenerate-node count (the H008 record
already cites "δ = #lines − 2", l.395–396). An explicit flat-star
generator witness: on the concurrent triple {x = 0, y = 0, x + y = 0},
the function g = max(0, x, −y) has kink support exactly on three
arrangement RAYS from the flat, jump across x = 0 equal to (1, 0) on
the y > 0 ray and 0 on the y < 0 ray (verified by hand at seed) — a
single exact rational coefficient localizes and quantifies one sheaf
deviation.

## The proposed representation (the mathematical object)

For a net f with canonical functional wall arrangement A on box B
(λ92-correct glued machinery; scale-invariant line normalization):

**The flat expansion of f** := the coefficient vector of f in a fixed
canonical generating system of S(A, B) — the vector space of
continuous PWL functions on B that are affine on each cell of A:
- 3 affine generators (1, x₁, x₂), one hinge |lᵢ| per distinct wall
  line (n of them), and
- **flat generators**: per non-simple flat F (a point where k_F ≥ 3
  wall lines concur), a canonical basis of the δ_F = k_F − 2
  dimensional flat complement, chosen from the flat-star max family
  {max(0, ±lᵢ, ±lⱼ)}-combinations whose kink support lies on rays
  from F (the generator-choice rule is a derivation obligation —
  Ovchinnikov-style non-uniqueness is the known hazard).

The representation of f := (canonical wall set, the finite exact
rational coefficient vector (α_affine, α_hinge, β_flat)). Derived
complexity axes: #flats with β ≠ 0 (sparsity) and ‖β‖ (magnitude); the
correspondence theorem (L4 below): f is CK (constant per-wall jumps)
⟺ ALL β = 0 — the degeneracy pocket is exactly the flat-sparse
stratum, now with a quantitative boundary.

## Mechanism (what structure is exploited, and what it buys)

- **Storage:** coefficient count = 3 + n + Σ_F (k_F − 2) exact
  rationals — a GLOBAL linear-algebraic object vs the region rep's
  per-cell term tables and the jump-sheaf's per-subsegment tables;
  for simple arrangements the expansion collapses to n + 3 numbers
  (one per wall + affine).
- **Interpretability:** hinge coefficients = the CK reading (one
  interaction per wall, Kang–Chua's hᵢ); each nonzero β_F is an
  EXACT, LOCALIZED interaction certificate — "walls i, j, … interact
  at F with strength β" — the exact-arithmetic analogue of
  interaction attribution; the H008 pocket census becomes the β = 0
  census with measured distances ‖β‖.
- **Boundary theory (§27 leg ii):** the stratification by flat
  structure (which nets are flat-free, flat-poor, flat-rich) is the
  quantitative boundary of when exactness is cheap.

## Scope

[2,2,2,1]–[2,4,2,1] exact-Fraction nets, boxes [−2,2]²/[−4,4]², the
frozen cohorts (exp-038 28-net LCG, exp-024 45-net trained); 2D only —
3D flats are lines and the flat structure is categorically richer
(explicitly out of scope). No inference-efficiency claim at trained
scale (§27 binding amendment); the compute leg exists only as the
trivial observation that evaluation is 3 + n + #flats max/affine
operations at tiny scale.

## Relevant prior work + suspected novelty (§29-style, scan-grade)

1. **Kahlert–Chua 1990 complete canonical PWL representation** (the
   H006 anchor; verified first-hand there) + **Kang–Chua 1977 [C-28]**
   (knowledge/sources.md l.274 — per-hyperplane jump coefficients,
   sign-sequence sets): their complete form stores PER-SECTION jump
   tables with closed-path consistency conditions, and the
   degenerate-node δ = #lines − 2 count is theirs (credited). Delta:
   H019 stores a FIXED GLOBAL BASIS with one coefficient per (wall,
   flat) — jump tables become coefficients of localized generators,
   closed-path consistency becomes automatic, and the flat-coefficient
   sparsity/magnitude is a complexity axis nobody measures.
2. **The spline-module line** (Billera–Rose, dimension series for
   multivariate splines 1991; Rose, graphs/syzygies/splines 2004;
   splines on arrangement fans with smoothness distributions,
   arXiv:2606.18298 — all confirmed by websearch 2026-11-21): computes
   dimensions/Hilbert series of spline spaces over arrangements.
   Delta: no canonical PWL expansion of a GIVEN trained net's
   function, no flat-coefficient census, no representation use.
3. **The zonotopal/power-ideal line [C-29]–[C-31]** (knowledge/sources.md
   l.277: Holtz–Ron; Ardila–Postnikov Thm 4.18 l_S spanning products;
   Dahmen–Micchelli; de Concini–Procesi wonderful models): the
   classical flat prescriptions are ideal-theoretic (products of the
   arrangement's own forms; blowups at flats). Delta (matching the
   programme's λ74 scan finding): the C⁰ PWL case over the function's
   OWN arrangement with max-type flat generators is not the classical
   object; the pocket = flat-free stratum correspondence is the
   programme's own.

Also recorded: Ovchinnikov [C-22] (max-min representation — exists,
non-canonical, no flat locality); Balestriero–Baraniuk [C-04];
Parhi–Nowak [C-05]; **arXiv:2604.02480** (2026, arrangement-compatible
nets via discriminantal arrangements — the closest modern occupant:
circuit-constrained function spaces for expressivity, not per-net
localized expansions). Verdict: **scoped-novel at scan level** — the
generator mathematics is classical (must be stated as such); the
suspected open niche is the flat-coefficient normal form of a fixed
net's exact function + the pocket correspondence. Worker-grade per
§28 rule 13; first-hand re-audit owed.

## Required assumptions (derivation obligations — this is why it is
## the high-risk candidate)

- **L1 (simple-arrangement theorem):** for a SIMPLE 2D arrangement,
  S(A, B) = affine ⊕ hinges (dim n + 3; hand count at n ≤ 4 at seed).
- **L2 (flat dimension):** a k-fold concurrent point adds exactly
  k − 2 (classical Kahlert–Chua degenerate-node count).
- **L3 (spanning + canonical choice):** flat-star max generators span
  each flat complement, and a fixed rule makes coefficients
  well-defined (the Ovchinnikov non-uniqueness hazard).
- **L4 (pocket correspondence):** constant per-wall jump ⟺ all β = 0.
- L5: the wall arrangement is the λ92-correct canonical one (the
  silent-misroute stratum corrupts wall sets; H017's screen is the
  natural companion).

## Expected failure cases

- L1 is false as stated (e.g. box-boundary generators needed) — the
  flat story dilutes; rescope or kill.
- The generator choice is irreducibly non-canonical (coefficients
  well-defined only up to a flat-local gauge) — the record then
  demotes to the quotient invariant (the β-SPACES per flat), a weaker
  but still exact object.
- Live tension to resolve (the candidate's own best falsifier): L1
  says simple arrangements are universally CK, yet exp-041 measured
  universal piece-merge (28/28 nets) and the LCG census measured
  91.5% sheaf walls — by L1/L2 both REQUIRE non-simple functional
  arrangements (triple points or partial-extent coincidences) on
  essentially every cohort net. Plausible (the LCG universe draws
  weights from F(−2..2) — a tiny grid where concurrent lines are
  common; the λ92 census found 828/10,000 nets with regime-B
  coincidence classes) but UNVERIFIED at census level: a
  seconds-scale triple-point census of the frozen wall data decides.
  If the cohort's arrangements turn out simple while piece-merge
  persists, L1 is refuted and the candidate dies by its own
  mechanism. State-before-run: this is the cheapest informative test.
- Coefficient bytes inflate (huge-M far-field rationals — the H014/
  H016/λ96 byte lessons).

## Cheapest falsifiable test (seconds; frozen artifacts + tiny
## known functions)

(a) **Dimension battery (exact linear algebra, Fractions):** for n ∈
{1, 2, 3-concurrent, 3-general, 4-general, 4-with-one-triple} line
arrangements on a rational box, compute dim S(A, B) by exact
constraint counting and compare to n + 3 + Σ(k_F − 2). The
3-concurrent case must give exactly n + 3 + 1. (b) **Witness
expansions:** expand the H008 udeep-sheaf witness (3 concurrent
first-layer lines — its flat coefficient at the origin must equal
the measured jump difference (0,−1) vs (0,+1), l.386–399), the
in-pocket net fold-a0-s0 (all β must be exactly 0 — the pocket
correspondence's positive control), and the hand-verified generator
max(0, x, −y) above. (c) **The triple-point census (the L1-vs-
exp-041 tension):** join the stored exp-041 per-wall/subsegment cut
data with exact concurrency tests: count non-simple flats per cohort
net; if simple nets show piece-merge, KILL. All three run in seconds.

## Support / weaken / refute

- Support: the battery passes; witnesses expand exactly; the census
  confirms flat-richness wherever sheaf/piece-merge was measured —
  then the flat expansion is the exact normal form the programme's
  three lines (jump-sheaf, pocket census, decoration entropy)
  converge to.
- Weaken: L1 holds but flat generators are non-canonical (demote to
  quotient invariant), or boundary generators creep in (rescope).
- Refute: a simple-arrangement net with sheaf labels (L1 dead), or a
  clean-witness expansion failure (basis wrong), or β ≠ 0 on a
  CK-verified net (L4 dead).

## Broader consequences if it succeeds

A canonical exact normal form for ALL continuous PWL functions on 2D
boxes (not just in-pocket), with the degeneracy pocket as its sparse
stratum — the §27 leg (i) candidate with quantitative teeth: pocket
membership becomes a finite coefficient condition, the H008 tilt
question becomes "does training zero out flat coefficients", and the
jump-sheaf storage question becomes "how sparse is β". A sharp
cross-prediction for exp-042's landing (flagged, grid-dependent, not
pre-judged): trained rationalized nets (1/256 grid, generic-reals)
should be far less flat-rich than the small-grid LCG baseline —
measurably higher CK fraction. If it fails, the negative sharpens
representation theory: the obstruction to canonicalizing PWL normal
forms is localized exactly at flats.

## Not a rehash

Not H006 (the jump-sheaf stores per-subsection jump TABLES — a data
structure; H019 stores global basis COEFFICIENTS — a linear-algebraic
normal form with a sparsity axis; H006 is parked on Kahlert–Chua
object-level collision, H019's object is the basis + census package);
not H008 (no training-dynamics claim; H019 supplies the invariant
H008's census measures); not H014 (moments are nonlocal integral
invariants — orthogonal); not H016/H016B (no separability); not
[C-28]/Kahlert–Chua (per-section tables vs fixed global basis + new
complexity axis); not [C-29]–[C-31] (C⁰ max generators over the
function's own arrangement vs polynomial inverse systems).

---

## DATED RESULTS LAYER 2026-11-21 late (orchestrator, first-hand): the §"Cheapest falsifiable test" part (a) dimension battery — ALL PRE-COMMITTED BARS PASS

Run: audits/scratch-h019-dim-battery/h019_dim_battery.py (exact
Fractions; per-cell affine unknowns, 2 exact continuity constraints
per nondegenerate shared edge — validated 1D interval test — exact
Gaussian elimination; box [−2,2]²). Honesty note: the script's first
two runs were VACUOUS (0 edges — an over-strict edge dedup guard and
an inverted constant-constraint sign in the interval test, plus
lower-dimensional sign regions accepted as cells); all three bugs
were found and fixed BEFORE any bar was evaluated — the bars below
were read only from the fixed script, whose n1 case reproduces the
hand-verified dim 4 and whose n2-general reproduces the adjudicator's
first-hand 5.

| case | n | cells | edges | dim measured | formula | bar | verdict |
|---|---|---|---|---|---|---|---|
| n1 | 1 | 2 | 1 | 4 | 4 | 4 | PASS |
| n2-general | 2 | 4 | 4 | 5 | 5 | 5 | PASS |
| n3-general | 3 | 7 | 9 | 6 | 6 | 6 | PASS |
| n3-parallel (orchestrator-added case) | 3 | 4 | 3 | 6 | 6 | 6 | PASS |
| n3-concurrent | 3 | 6 | 6 | 7 | 7 | 7 | PASS |
| n4-general (two crossings outside the box) | 4 | 8 | 10 | 7 | 7 | 7 | PASS |
| n4-triple | 4 | 9 | 11 | 8 | 8 | 8 | PASS |
| n3-concurrent-outside-box (descriptive) | 3 | 4 | 3 | **6** | 7 all-flats / 6 in-box | none | **box-local** |

Findings:
1. **L1 corroborated at seed grade** — every simple case measures
   exactly n + 3, including the parallel-lines case and the case
   where two pairwise crossings lie outside the box (hinges stay
   independent on B regardless).
2. **L2 corroborated at seed grade** — a k = 3 concurrence adds
   exactly 1 dimension (7 and 8 measured), the Kahlert–Chua δ = k − 2
   count, at exact arithmetic.
3. **BOX-LOCALITY (new, the descriptive case's answer):** three lines
   concurring OUTSIDE the box (all crossing the box) measure dim = 6
   = the IN-BOX-flats formula, NOT 7. Flats outside the box
   contribute NO flat generators on B; the final L1/L2 statement must
   scope the flat sum to flats within the box. This sharpens the
   candidate's own spec and is recorded as a derivation obligation
   addendum: L2-final := "each k-fold concurrence IN B adds k − 2".

Still owed (per the record): part (b) witness expansions (udeep
sheaf net; fold-a0-s0 β = 0 positive control; the max(0, x, −y)
generator) and part (c) the triple-point census on frozen exp-041
wall data (the L1-vs-piece-merge tension resolver) — queued with the
wave-3 seed tests. n ≤ 4 seed grade only; general-n L1/L2 remain
derivation obligations. NO FINDING-level claim made.

---

## DATED RESULTS LAYER 2026-11-21 late (orchestrator, first-hand): part (c) triple-point census — the L1-vs-piece-merge tension RESOLVES IN FAVOR of the candidate

Run: audits/scratch-h019-dim-battery/h019_triple_point_census.py
(seconds; joins the frozen exp-041 per-net wall data — exact (a,b,c)
line parameters, `functional` flags, per-wall zero-jump-subsegment
counts — with exact-Fraction concurrence tests on the census box
[−4,4]²; the 28-net biased cohort is premise-recheck-certified clean,
so the stored wall data is trustworthy; off-box walls excluded — a
line missing the box cannot host or form an in-box flat).

**Result: 28/28 piece-merge nets are flat-rich** (≥ 1 in-box flat
among FUNCTIONAL walls; every net has 1–3 flats, all k = 3; on every
net the functional-wall flats coincide with the all-wall flats —
the cohort's concurrence structure lives entirely on functional
walls). The pre-committed KILL condition (a piece-merge net with a
simple functional arrangement) did NOT fire. By the record's own
logic, partial-extent jumps (zero on one side of a crossing,
nonzero on the other) require flat-star structure: on a simple
arrangement every hinge jump is constant along its whole line, so
piece-merge is impossible there. The census confirms the converse
direction holds on the measured cohort.

**HONEST POWER CAVEAT (recorded, not elided):** the within-cohort
power of this test is limited — all 28 nets show piece-merge, and no
simple-arrangement net exists in the cohort to serve as a negative
control; a base-rate argument (how often F(−2..2)-coefficient line
sets carry in-box triple points at all) is NOT computed, so "flats
are incidental, not causal" is not excluded by this census alone.
The DISCRIMINATING test is the registered exp-042 cross-prediction:
trained rationalized nets (1/256 grid, generic-reals) are predicted
to be less flat-rich AND less piece-merging than this LCG baseline —
evaluated at the exp-042 landing (descriptive, grid-dependent, not
pre-judged).

Seed grade; parts (a) + (c) now pass first-hand; part (b) witness
expansions (udeep sheaf net; fold-a0-s0 β = 0 control;
max(0,x,−y) generator) remain owed. NO FINDING-level claim made.

**ADDENDUM (same date, same session): the power caveat SHARPENS —
the flats are STRUCTURAL, not incidental.** Exhaustive detail pass
over all 28 nets: 48 in-box flats total, and **48/48 are
cross-axis** (every concurrence involves BOTH a level-1 kink wall
(axis 0) and a level-2 masked-form wall (axis 1); zero single-axis
flats). The mechanism is exactly the candidate's flat-star picture:
the F(−2..2) value grid makes level-2 kink lines pass EXACTLY
through level-1 crossing vertices with high probability (e.g. net 1:
flat at (−11/6, 1/3); net 11: its entire 3-wall arrangement is one
flat), and those shared vertices are precisely where per-wall jumps
change (piece-merge/sheaf). The "incidental random concurrence"
reading is excluded by the exhaustive cross-axis pattern; what
remains open is the universe-level base rate (unmeasured) and the
trained-net discriminator (the exp-042 cross-prediction — now
mechanistically sharper: trained 1/256-grid nets have level-1
vertices at 1/256-offset coordinates with generic-coefficient
level-2 lines, so exact vertex concurrence should be far rarer →
fewer flats → more CK).

**PART (b) WITNESS #1 MACHINE-VERIFIED (same date, orchestrator,
first-hand):** audits/scratch-h019-dim-battery/h019_witness_hingespan.py
— basis-free formulation of the flat-component test (f ∈
span{1, x, y, |l_i|}? via an exact overdetermined system over all
cell vertices + centroids; NO canonical-generator choice needed —
L3 stays an open derivation obligation). RESULT: the record's
hand-verified generator g = max(0, x, −y) on the concurrent triple
{x=0, y=0, x+y=0} is OUTSIDE the hinge span (26 exact equations,
basis rank 6, inconsistent — nonzero flat component, exactly as
the record's hand derivation predicts); positive controls |x|+|y|
and 2|x+y|−|x| are IN span. The checker is red/green self-validated:
the controls initially FAILED, exposing silent float contamination
(int-coefficient line tuples divided to Python floats; the battery's
dyadic test values had kept it accidentally exact) — fixed by
Fraction coercion at load in BOTH scripts; the dimension battery
re-run under exact-by-construction arithmetic confirms ALL BARS
PASS unchanged. Witness #2 (udeep sheaf net: flat coefficient =
the measured (0,−1)/(0,+1) jump difference at the origin) and #3
(fold-a0-s0: β = 0 positive control) remain owed — the checker is
reusable for both.

---

## DATED RESULTS LAYER 2026-11-21 (night): parts (b) witnesses #2 + #3 — ALL THREE witness expansions machine-verified; ALL THREE cheapest-test parts now pass first-hand

**Witness #2 (udeep sheaf net):** audits/scratch-h019-dim-battery/
h019_witness_udeep.py — B1–B5 ALL PASS. The witness net ([2,3,3,1],
W1 rows (1,0),(0,1),(1,2), zero biases) has rep walls EXACTLY the 3
concurrent first-layer lines; the H008 measured jumps re-derived
first-hand ((0,−1) at x1=−1, (0,+1) at x1=+1 across x2=0); f is
OUTSIDE the hinge span (basis-free); and the full expansion under
the DECLARED flat-star generator φ = max(0, x1, x1+2x2) (pairwise
ties exactly the arrangement — an explicit L3 data point: for a
3-flat where l3 = l1 + 2·l2, max(0, l1, l3) is a valid flat
generator) is CONSISTENT with **β = 1 and d2 = −1/2 EXACTLY** —
both values DERIVED FIRST-HAND BEFORE the run from the measured
jumps (only |x2| and φ kink across x2=0 near (±1,0), forcing
2·d2 = −1 and 2·d2 + 2β = +1) and confirmed by the machine. The
flat term IS the entire measured jump difference (0,2) between
rays; the |x2| hinge carries the constant part. Interpretation
note (declared, no retro-edit of the frozen part-(b) phrasing):
the record's "flat coefficient equals the measured jump
difference" holds under this declared φ-normalization as β=1 with
β·φ accounting for the full inter-ray change.

**Witness #3 (fold-a0-s0, the pocket positive control):**
audits/scratch-h019-dim-battery/h019_witness_folda0s0.py — K1–K5
ALL PASS, through the PRODUCTION PATH (exp-024 census.py itself:
teacher fold, make_task(300, 303), train_mlp([2,2,3,1], seed
1200), rationalized_net): reconstruction byte-joins frozen run3
(final_mse 0.020391856687752383, drift_f 0.014243287861711362
both exact; W=2, P=4). Both walls CK-const (gradient jumps equal
across both cell pairs per wall, from the rep's own affine terms
— and independently implied by the hinge membership). Arrangement
flat-free (2 distinct crossing walls). **f IN the hinge span of
its walls (consistent, rank 5): β = 0 exactly** — the pocket
correspondence's positive control, first-hand. (Honest scope note:
with n=2 walls the flat-free side is automatic; the control
exhibits the pocket stratum's β=0 and the production-path
byte-join, and pairs with witness #2's β≠0 to bracket both
strata.)

**H019 seed-test status: (a) battery ALL BARS PASS (+ box-locality
finding), (b) all three witnesses machine-verified (β = 1 exact on
the sheaf witness; β = 0 on the in-pocket control), (c) census
CORROBORATED (28/28 flat-rich; 48/48 cross-axis structural).**
Remaining before any FINDING-level claim: the §29 full novelty
re-audit (≥3 nearest works; current verdicts are scan grade), the
L3 canonical-generator derivation obligation (witness #2's
max-family construction is a data point, not a solution), the
universe base rate (unmeasured), and the exp-042 cross-prediction
evaluation at the landing. Seed grade only.

---

## DATED §29 RE-AUDIT ADJUDICATION LAYER 2026-11-22 (early hours): the mathematical core is ANTICIPATED — H019 repositioned as the classical Kahlert–Chua representation applied per-net; C-CENSUS is the surviving novel claim (exp-042-gated)

Full re-audit: audits/lambda100-h029-novelty-reaudit/report.md
(λ100, worker) + orchestrator adjudication appended there (ACCEPT;
every decisive primary-source locator re-verified first-hand by the
orchestrator against the PDF at
www2.eecs.berkeley.edu/Pubs/TechRpts/1989/Archive/ERL-89-32.pdf).

**Verdicts (binding on this record henceforth):**

- **L1/L2 are NOT open derivation obligations — they are the
  2D-scalar, box-scoped form of the classical complete canonical
  PWL representation of Kahlert–Chua** (UCB/ERL M89/32, 1989:
  Def. 8 "degeneracy δ = #boundaries containing P, minus two";
  Theorem 1: every continuous PWL function = affine ⊕ one hinge
  term per boundary ⊕ per-node localized g-generators, δⱼ of them
  per node; "no redundant parameters"; constructive unique-
  coefficient algorithm, §4, the same 2×2 jump-difference systems
  as the witness derivations; any dimension, vector-valued). The
  non-degenerate clause (simple arrangement ⟹ affine ⊕ hinges ⟹
  CK is everything) is Chua–Deng 1988 / Kang–Chua 1978. The seed
  battery machine-CONFIRMED a classical theorem at exact
  arithmetic — valuable as machinery validation and as NN-instance
  data, worth nothing as novelty.
- **The record's earlier scan-grade description of Kahlert–Chua
  ("their complete form stores per-section jump tables") is
  WRONG and is corrected here** (the λ98 scan-grade novelty
  verdict was wrong; the §29 gate collected the debt): their final
  form is a fixed global functional form with localized per-node
  generators and uniquely solved coefficients — structurally
  isomorphic to this record's affine ⊕ hinges ⊕ flat-star form.
- **C-BOX-LOCALITY:** corollary-grade (an immediate consequence of
  their node-local switching mechanism under domain restriction;
  never stated classically because boxes are not their setting);
  registered as a scoping note only.
- **C-WITNESS-EXACTNESS:** the β=1/β=0 witness expansions are
  instantiations of Kahlert–Chua §4's constructive proof (and, for
  the β=0 side, of the classical consistent-variation equivalence,
  independently Fu's toric Theorem 3, arXiv:2509.05894 §7 — whose
  worked example is the SAME concurrent-triple arrangement with a
  max-difference flat generator and the same 3+1/4 dimension
  split). The datum of record is the NN instance, not the
  mathematics.
- **C-CENSUS SURVIVES — NOVEL at measurement level, provisional**
  (28/28 flat-rich; 48/48 cross-axis; the value-grid vertex-
  coincidence mechanism): no engaged source (Grigsby–Lindsey 2022
  transversality — the generic-flat-POOR complement; GLR 2023;
  Haase–Hertrich–Loho 2023; Jakub–Nica 2024; D'Adderio–Moci;
  the quantization line) measures trained-net wall concurrence,
  exhibits the cross-axis mechanism, or predicts a grid-resolution
  contrast. Gated: exp-042's cross-prediction (descriptive,
  landing pending) + a computed universe base rate (owed) before
  any FINDING-level registration. Binding credit lines per §14/§17:
  Kahlert–Chua 1989/90 (the representation — including whenever
  the flat expansion is mentioned at all); Chua–Deng 1988 +
  Kang–Chua 1978; Fu 2509.05894; Billera–Rose 1991 / Checa et al.
  2606.18298; Ovchinnikov + the power-ideal line (non-canonicity);
  for census statements: Grigsby–Lindsey 2022, GLR 2023,
  Haase–Hertrich–Loho 2023, Jakub–Nica 2024, D'Adderio–Moci.
- **L3 (canonical generator choice) is confirmed as the ONE open
  mathematical item**, now anchored by two published
  non-canonicity witnesses (Ovchinnikov's non-canonical max-min
  representation [C-22]; Fu's explicit "after choosing a
  complementary subspace") plus Kahlert–Chua's nested-absolute-
  value g-parametrization as the classical non-max alternative.

**Repositioning adopted (supersedes the record's framing without
deleting any frozen layer):** H019 := the box-scoped 2D
specialization of the classical Kahlert–Chua complete canonical
representation, with a max-family generator parametrization,
applied per-net as the programme's pocket/sheaf census object.
H006's object-level verdict extends verbatim to H019's
mathematical object. The L4 pocket correspondence is reframed as
a MEASUREMENT question ("does training zero out flat
coefficients?") — its mathematics is the classical
consistent-variation equivalence. No FINDING is registered from
C-L1/L2, C-BOX-LOCALITY, or C-WITNESS-EXACTNESS. The one candidate
FINDING in the H019 package is the exp-042 cross-prediction, and
it stays seed-grade and descriptive until that landing + base
rate.

**Honest ledger note:** the seed battery's "ALL PARTS PASS"
outcome stands as what it is — a machine confirmation of
classical mathematics plus first-hand NN-instance verification
data (the witnesses β=1/β=0 exactness, the census structure) — and
that data now feeds the repositioned candidate's actual claim
(the measurement package). The audit system worked as designed:
the scan-grade promotion carried an explicit §29 debt, and the
full re-audit (worker + orchestrator both against the primary
source) collected it before any FINDING-level claim was made.

---

## DATED L3 RESOLUTION LAYER 2026-11-22 (early hours; λ103 adjudicated ACCEPT): L3 RESOLVED as BAR-MIXED — canonical at k = 3, choice-laden BY THEOREM at k ≥ 4; the L3 derivation obligation is DISCHARGED

Full lane: audits/lambda103-h019-l3-canonical-generator/report.md
(λ103, worker) + orchestrator adjudication appended there (ACCEPT;
battery re-run clean; the D4 obstruction verified two independent
ways — the machine-measured M(ρ)² = −I and the first-principles
gradient-negation argument; the Q1 Kahlert–Chua choice-point
locators verified verbatim by the orchestrator). Binding on this
record henceforth:

- **Q1 (anticipation):** Kahlert–Chua supply a canonical
  COEFFICIENT MAP per finite, discrete, per-node gauge (their own
  choice points: the Eq. (19) node-local index map; the basis-pair
  sign WLOG "−a₁ and/or −a₂ may equally be used as basis
  vectors"; the two principal types mod overall sign; the free
  sign pick at δ ≥ 2) — NOT a choice-free canonical basis. At
  δ = 1 all gauges parametrize the SAME flat-complement line
  (machine-confirmed): the classical gauge is class-irrelevant
  at 3-flats.
- **k = 3 stratum: CANONICAL (BAR-DERIVE-quality).** Every
  valid 3-term max generator — and every Kahlert–Chua gauge —
  realizes the SINGLE canonical det-class
  d = (det(a₂,a₃), det(a₃,a₁), det(a₁,a₂)); the SC1 scale
  convention (s(φ) = d) is itself a valid max generator and
  makes the flat coefficient β unique and
  REPRESENTATIVE-INDEPENDENT (machine: β_SC1 identical across
  all 6 valid generators at each generic triple); the class is
  equivariant under all arrangement symmetries (rotations +1,
  reflections −1 — forced sign only). CONSEQUENCE FOR THE CENSUS:
  k = 3 flat coefficients are comparable across nets — adopt SC1
  as the census convention at 3-flats (the dominant stratum:
  all 48 in-box flats of the frozen census are k = 3).
- **k ≥ 4 stratum: EXISTENCE + UNIQUE COEFFICIENTS YES;
  EQUIVARIANT CANONICITY IMPOSSIBLE (proven lemma).** The
  C(k,3) zero-padded sub-triple det-classes span the (k−2)-dim
  switching space; a declared star convention yields unique,
  f-independent coefficients. But at symmetric arrangements NO
  basis of the flat complement — in the max family or ANY family —
  can be equivariant: at the D4 pencil the 90° rotation acts on
  the switching space by M(ρ) with M(ρ)² = −I (char poly λ²+1),
  so no real invariant line exists, and equivariance would
  require one. Recorded as a proven small lemma
  (corollary-grade; no external novelty claim made — any such
  claim would first require its own §29 spot-check against
  Ovchinnikov, Fu §7, and the equivariant-basis literature).
  Censuses at k ≥ 4 flats must DECLARE a basis convention (star
  is the natural choice); class-level data s(f) is canonical
  for every f regardless.
- **BAR-HAZARD does not fire:** no f-dependent Fu-type
  complementary-subspace freedom arises — the canonical
  switching-data complement eliminates it (sharpening Fu §7's
  non-canonicity: the non-canonicity in our setting is a finite,
  f-independent basis gauge, not a per-function choice).
- **Witness #2's φ = max(0, x₁, x₁+2x₂):** class-canonical,
  representative-conventional (one of exactly 2 strict choices at
  its flat); β_φ = 1 re-derived first-hand; canonical β_SC1 =
  −1/2. The declared-convention data point is RESOLVED: the
  convention was representative-level, not class-level.
- **Box-locality re-confirmed on the new machinery:** an
  out-of-box concurrence adds nothing (dim 6 = 3 + 3 on the
  C4b case; the would-be flat generator restricted to the box
  lies in the hinge span, 12 exact equations).

With this, the L3 derivation obligation registered in the
2026-11-22 repositioning layer is DISCHARGED. H019's remaining
gates are unchanged: the C-CENSUS finding path (exp-042's
landing + the universe base rate) and, per the repositioning,
no FINDING from the mathematics.

---

## DATED CORRECTION LAYER (cohort attribution of C-CENSUS; per the λ106 adversarial review, adjudicated): the 28/28 + 48/48 census is on the UNTRAINED biased-LCG cohort; the trained-net statement is the registered exp-042 cross-prediction

Caught by the λ106 adversarial review lane (audits/
lambda106-adversarial-review-chain/report.md, catch 1, MAJOR;
adjudicated ACCEPT after first-hand re-verification): the λ100
re-audit chain — the ORCHESTRATOR's staged prompt (l.36: "trained
piece-merge nets are flat-rich"), the worker's report (l.66 and
the novelty framing l.417/458/579/707: "no source measures
TRAINED-net concurrence"), and THIS RECORD's own §29 repositioning
layer ("no engaged source ... measures trained-net wall
concurrence") — all MISDESCRIBED the census cohort as trained.
The record's own census sections were always correct: the 28/28
flat-rich + 48 in-box flats (all k = 3, 48/48 cross-axis) were
measured on the UNTRAINED small-grid biased-LCG baseline cohort;
the trained rationalized (1/256-grid, generic-reals) cohort is
the subject of the REGISTERED exp-042 CROSS-PREDICTION ("trained
nets predicted less flat-rich AND less piece-merging than this
LCG baseline", descriptive, grid-dependent, not pre-judged).

**Corrected claim statement (binding henceforth):** C-CENSUS
measures wall concurrence on the untrained biased-LCG cohort —
flat-richness 28/28, all in-box flats k = 3 and cross-axis
(level-1 kink wall × level-2 masked-form wall at a shared
value-grid vertex) — with the trained-cohort comparison as the
exp-042-gated cross-prediction. The novelty verdict is
RE-ANCHORED, not weakened: no engaged source measures NN wall
concurrence on ANY cohort (trained or untrained), exhibits the
cross-axis mechanism, or predicts a grid-resolution contrast.
The gates are unchanged (exp-042's landing + the λ105 universe
base rate). Process lesson recorded: quote-checks must verify
the COHORT ATTRIBUTION, not just the numbers — this
misdescription survived both the λ100 worker's quote-check and
the orchestrator's locator-level adjudication, and was caught
only by the λ105 methodology-reconstruction lane and then by
the adversarial reviewer.

---

## DATED UNIVERSE BASE-RATE LAYER (λ105 landed + adjudicated 2026-11-21 afternoon): flat-richness is 2.07× cohort-enriched; cross-axis structure is a near-universe law; the piece-merge converse is falsified at universe level

The λ105 universe base rate (audits/lambda105-census-base-rate/,
main run 10,000/10,000 nets, 1254.8 s; adjudicated ACCEPT after
first-hand orchestrator re-verification: coverage, byte-identical
summary re-run, mechanical bar reading, and a hand-verified
counterexample) measures the C-CENSUS claims against the full
frozen universe (the preregistered §5.4 bars, frozen at 2fd9c24):

- **Flat-richness base rate: p̂ = 3737/7754 = 0.481945**
  [CP95 0.470767, 0.493136] over clean census-complete nets
  (7,754; 1,067 clean census-incomplete FAIL records, all
  certified-M/box-depth limitations, zero integrity anomalies;
  140 build-fails = the λ92 skip class). The frozen cohort's
  28/28 is a **2.07× enrichment** — BAR-SURPRISING fires
  STRONG: flat-richness at the cohort's scope is genuinely
  selection-discriminative. BAR-UNIVERSAL does not fire
  (0.482 ≪ 0.95): flat-richness is NOT an architecture law.
- **Cross-axis base rate: q̂ = 5588/5660 = 0.987279** [CP95
  0.984007, 0.990034] over the universe's in-box
  functional-wall flats — BAR-X-UNIVERSAL fires STRONG: the
  value-grid vertex-coincidence mechanism is near-universal at
  this architecture/scope (72/5,660 honest single-axis
  exceptions, recorded net-by-net). **The cross-axis claim is
  hereby REFRAMED from a cohort signature to an
  architecture/universe law** — the correct scope rider for all
  future claims.
- **The piece-merge converse is FALSIFIED at universe level** (a
  new registered negative result): 29 counterexamples among
  3,763 clean census-complete piece-merge nets (99.23% hold — a
  regularity, never a law). The first counterexample (net 243)
  was re-verified BY HAND by the orchestrator: duplicate
  level-2 rows (u₁ = u₂ — the piece-merge wall), functional
  wall y = −4 (L2 origin), dead wall x = −1/2, the single in-box
  flat bounded by the DEAD wall — an all-wall flat, not a
  functional-wall flat.
- **Consistency datum for the λ103 convention:** the universe
  flat k-histogram is {k=3: 5,625, k=4: 35} — k=3 covers 99.4%
  of flats; the SC1 census convention (adopted at 3-flats as
  "the dominant stratum") is confirmed dominant at universe
  scale.

**Consequence for C-CENSUS's status:** the claim survives its
base-rate gate with BOTH legs sharpened — the discriminative leg
(2.07× enrichment, strong) and the mechanism leg (near-universal
cross-axis, now architecture-scoped). The remaining gate is
exp-042's landing (the trained-cohort cross-prediction:
trained rationalized nets predicted less flat-rich than the LCG
baseline — now calibrated against the measured base rate 0.4819:
"less flat-rich than 100%" was always certain; the prereg's
sharpened reading is whether trained nets sit BELOW the universe
base rate itself, evaluated at the landing).

---

## DATED INTERPRETATION RIDER (orchestrator critic pass, 2026-11-21 afternoon; λ114 follow-up): the 2.07× enrichment is ROBUST to the composition adjustment — the matched-stratum comparator is 1.70–1.98×, NOT dissolved; the exp-042 landing evaluates against ALL THREE rates

A first-hand orchestrator computation (profile-class join of the
frozen λ105 records with the λ114 atlas classes) sharpens the
base-rate layer above before exp-042 lands on it:

- **The architecture-matched comparator:** the biased-LCG cohort
  is a W1 = I family — two LINE rows, non-proportional by
  construction — so its guaranteed universe stratum is the LL
  class. Measured: **flat-rich 3,737/7,396 = 0.5053 over the
  clean census-complete LL stratum** (cohort contrast: 1.98×);
  over the fully-live LL restriction (no dead units, no const
  rows): 2,734/4,644 = 0.5887 (cohort contrast: **1.70×**).
- **A structural datum:** ALL 3,737 flat-rich clean-complete
  nets are LL-class — flat-richness structurally requires the
  non-proportional two-line configuration (a k ≥ 3 flat needs ≥
  2 non-parallel live walls); the degenerate classes are
  flat-rich structural zeros by mechanism, not by accident.
- **The correction to the λ114 wording (and to the orchestrator's
  own λ114 adjudication, which repeated it):** "the 2.07× cohort
  enrichment is largely a composition effect" OVERSTATES. The
  per-TYPE rates do range 0.832 → 0 (λ114's P3, correct), but the
  cohort's guaranteed stratum sits near the aggregate (0.5053 vs
  0.4819), so the composition adjustment moves the contrast only
  2.07× → 1.98× (1.70× at the fully-live restriction). The
  discriminative leg SURVIVES; the composition decomposition
  explains the base rate's INTERNAL structure, not the cohort
  contrast.
- **Binding for the exp-042 landing:** the trained-cohort
  cross-prediction is evaluated against ALL THREE comparators,
  reported together: the cohort's own 28/28 (= 1.00), the
  all-degeneracies universe rate 0.4819, and the matched LL
  rates 0.5053 / 0.5887. "Less flat-rich than the baseline"
  against 1.00 is the preregistered floor; sitting below the
  matched stratum rates 0.5053/0.5887 is the substantive
  discriminative reading; the universe rate 0.4819 is the
  loosest. Residual caveat (recorded, unchased): the W1 = I
  cohort's walls are AXIS-ALIGNED; no clean universe substratum
  matches that exactly (the universe's random rows are almost
  never axis-aligned), so the matched rate could in principle be
  still higher — a bounded residual, noted not adjudicated.

---

## DATED §29 GATE LAYER (per λ119, adjudicated 2026-11-21 afternoon): the C-CENSUS measurement claim PASSES its §29 gate — BAR-NOVEL on the core claim, with two mandatory riders and a terminology rule; the FINDING path is unblocked for exp-042's landing

The §29 re-audit (audits/lambda119-census-reaudit/, adjudicated
ACCEPT after the orchestrator verified the decisive locators
verbatim at the primary sources) engaged eleven first-hand
sources: **no engaged source measures wall concurrence /
arrangement-vertex degeneracy incidence on NN cohorts, under
any terminology, exact or empirical.** The scan-grade verdict
is hereby upgraded to a passed §29 gate.

**Mandatory riders for every FINDING-level restatement:**

- **RIDER 1 (the analytic prong — GLM 2204.06062, Grigsby–
  Lindsey–Masden):** they prove ANALYTIC prevalence bounds for
  their "flat cells" — which are CONSTANT cells (Def. 3.7, the
  Banchoff lineage): Thm 2/Cor 3.17 (the PL-Morse probability)
  and Lemma 3.20 (flat-cell probability ≥ 2^{-n_m} for
  symmetric i.i.d. parameters). Theory only; no cohort
  measurement. CREDITED at every mention of constant-region
  prevalence. **Terminology rule (binding):** H019's object is
  a **concurrence-point flat** — an in-box 2D arrangement cell
  on whose closure f is constant, hosted by functional-wall
  concurrence — never "flat cell" unqualified (GLM's reserved
  term for their object; the trap fired on this exact word and
  was caught).
- **RIDER 2 (the empirical prong):** Hanin–Rolnick 2019
  (region counts, boundary volumes), Wang IJCAI-22 (the
  activation↔linear-region gap = aggregate piece-merge
  counts), Gaines–Bi ICLR 2026 (degree/volume statistics
  under a genericity assumption that EXCLUDES the degenerate
  strata) measure crossings-ADJACENT cohort statistics without
  any concurrence census. CREDITED as the nearest empirical
  neighbors.
- The Kahlert–Chua lineage (the theory this programme extends)
  is theory-only — orchestrator-grep-verified (zero measurement
  language in the ERL text).

**Consequence:** upon exp-042's landing, the C-CENSUS claim may
be stated at FINDING-eligible scope with: the λ105 base-rate
layer + the matched-stratum interpretation rider (the
1.98×/1.70× composition-robust contrast), the λ114 composition
decomposition, and these two §29 riders — all intact and dated.
No other gate remains between the measurement and the record.

---

## DATED AMENDMENT LAYER (per λ121, adjudicated 2026-11-21 night): the three-comparator table gains an EXTENDED column — the certification-depth censoring had biased every comparator UP; all discriminative margins strengthen

λ121 (W5-1, the certification-extent repair — see
H028-certification-extent-repair.md) machine-established that
the λ105 clean-incompleteness (1,067 nets) is 100% a
certification-extent artifact and rescued all of them with a
bounded deepening, extending the primary denominator to all
8,821 clean built nets. The exp-042 landing cross-prediction
therefore evaluates against BOTH columns:

| comparator | frozen-as-of-prereg | EXTENDED (λ121) |
|---|---|---|
| all-degeneracies universe rate | 0.4819 (3,737/7,754) | **0.44235** (3,902/8,821) |
| matched LL stratum | 0.5053 (3,737/7,396) | **0.47493** (3,902/8,216) |
| fully-live | 0.5887 (2,734/4,644) | **0.56747** (2,805/4,943) |

(The orchestrator recomputed every cell first-hand from the
frozen records with λ105's own cohort definitions; the
complete-only cells reproduce the frozen values exactly.)

**Reading discipline (binding):** the extended column is NOT a
retro-correction of the prereg — the frozen comparators remain
the preregistered evaluation and the landing layer reports
against them; the extended column is reported ALONGSIDE as the
censoring-free context. Since all three extended comparators
are strictly LOWER, any cross-prediction margin that clears the
frozen comparators clears the extended ones a fortiori. The
cohort-floor comparator (1.00, 28/28) is unaffected. The λ119
riders (concurrence-point-flat terminology; the GLM credit)
bind any FINDING language exactly as before.

---

## DATED CORRECTION RIDER on the amendment layer above (per λ124, adjudicated 2026-11-21 night): the "a fortiori" sentence was directionally WRONG for the substantive leg — the two-directional truth

The amendment layer above (per λ121) states: "any
cross-prediction margin that clears the frozen comparators
clears the extended ones a fortiori." That implication holds
ONLY for above-direction legs. **The substantive discriminative
leg of this cross-prediction is trained-BELOW-the-comparators**
(the layer this rider corrects quotes it verbatim: "sitting
below the matched stratum rates 0.5053/0.5887 is the substantive
discriminative reading"), and for below-direction legs the
LOWER extended column is the TIGHTER bar: extended-clearance
⟹ frozen-clearance, NOT the converse. Concretely: a trained
flat-rich rate of 0.49 sits below the frozen LL comparator
0.5053 (clears) but ABOVE the extended 0.47493 (fails) — the
interval **(0.47493, 0.5053]** (LL) and **(0.56747, 0.5887]**
(fully-live) is frozen-only clearance.

**Binding landing discipline (supersedes the amendment's
single-direction sentence):** the landing layer reports the
trained rate against BOTH columns and classifies each leg
explicitly —

- above-direction legs (the λ105-internal enrichment legs; any
  trained-above comparator): frozen-clearance ⟹
  extended-clearance (the original a fortiori holds);
- the substantive below leg (trained flat-rich rate below the
  stratum comparators): the EXTENDED column is the more
  demanding test — extended-clearance ⟹ frozen-clearance, and
  clearance in the between-columns interval is frozen-only
  (reported as such, never as full clearance);
- margin direction: under the extended column the below leg's
  margin (comparator − trained) NARROWS — the λ121
  adjudication's "every discriminative margin strengthens" is
  corrected to: the λ105-internal enrichment legs strengthen
  (2.07× → 2.26×); the trained-below leg's evidence becomes
  MORE demanding, not weaker.

The extended-comparator cells themselves are unimpaired (λ124:
60/60 independent recounts, all exact; the built-vs-clean trap
checked and avoided). The error was in the direction logic of
the surrounding prose, caught before exp-042 landed on it.

---

## DATED TIE-CLARIFICATION NOTE (per λ129, adjudicated 2026-11-21 night): boundary semantics of the two-directional discipline

The λ124 correction rider's clearance intervals
(0.47493, 0.5053] and (0.56747, 0.5887] are notation for the
frozen-only zone and presuppose the strict-inequality reading
of the leg ("sitting below" = strictly below). Explicitly:
**the trained rate t clears a column iff t is STRICTLY below
that column's comparator; an exact tie t = c clears NEITHER
column and would need its own preregistered reading** (none is
anticipated — no measured cell sits on a boundary). Under this
reading: t < c_ext clears both (extended-clearance ⟹
frozen-clearance); c_ext < t < c_frozen clears frozen only;
t ≥ c_frozen fails the leg. No result in the record changes.

---

## DATED CROSS-PREDICTION LANDING LAYER (2026-11-21 night; per exp-042's landing; the orchestrator's first-hand verification: landing-check.py ALL PASS both modes) — THE SUBSTANTIVE TRAINED-BELOW LEG CONFIRMED IN BOTH COLUMNS: the concurrence-point-flat prevalence collapses in the trained strata (1/14 ≈ 0.0714) — far below every comparator, frozen and extended; the structure is built-universe-prevalent and training-suppressed at this scale

Per the binding two-directional discipline (the λ124 correction
rider + the 5c-erratum; the λ121 extended comparators), the
measured trained rate — structural-in-pocket fraction among
non-collapsed T1∪T3 trained nets = **1/14 ≈ 0.07143** (landing-
check verified: exact 1/14) — is evaluated against ALL THREE
comparators in BOTH columns, reported together:

| comparator | frozen column | extended column (λ121 C5) | measured 0.07143 |
|---|---|---|---|
| the cohort floor (LCG primaries, 28/28) | 1.00 | — | below (the preregistered floor leg clears) |
| matched LL stratum | 0.5053 | 0.47493 | below both |
| fully-live LL restriction | 0.5887 | 0.56747 | below both |
| all-degeneracies universe | 0.4819 | 0.44235 | below both |

**The substantive trained-BELOW leg (H019 l.710–712 verbatim:
"sitting below the matched stratum rates"): CONFIRMED — in BOTH
columns, with the extended column the tighter bar as the
discipline requires, and the margin so large (0.07143 vs the
tightest extended comparator 0.44235 — a 6.2× gap) that the
frozen-only clearance intervals (0.47493, 0.5053] and
(0.56747, 0.5887] are moot: the measured rate sits below every
comparator in every column, not inside any between-column zone.**

**The registrable reading (CANDIDATE grade, second hand λ94 in
flight — not yet FINDING-level):** the concurrence-point-flat
structure (never "flat cell" unqualified; GLM 2204.06062
credited for the analytic constant-cell prevalence) is prevalent
in the BUILT universe (0.44–0.59 across the comparator table)
but COLLAPSES in the trained strata at this scale (1/14 among
non-collapsed T1∪T3; 0 among T4, which differentiates into the
sheaf instead — 4/7). Training is not a pocket attractor (H008's
mechanism refuted, its own landing layer); the flat structure is
a property of the random-parameter space's geometry that training
suppresses rather than reproduces. The H019 representation's
interpretability scope statement sharpens accordingly: its
objects describe the built/analyzed universe's function
landscape; trained nets at this scale escape the structure
almost entirely.

**Statistical honesty (pre-registered):** differential probe
grade, n small (14 positive-stratum non-collapsed instances);
CANDIDATE evidence feeding F-C; FINDING-level requires the
second hand.

---

**[DATED ERRATUM 2026-11-21 (late night) — λ132's CATCH-1, CONFIRMED
first-hand: the landing layer above says "0 among T4, which
differentiates into the sheaf instead — 4/7". Per the prereg T4 =
bump (3/7 non-collapsed sheaf); the 4/7 is xor4's (the T2 exploratory
stratum). Corrected reading: 0 sip among BOTH tasks' non-collapsed
nets; the sheaf differentiation is 3/7 (bump) and 4/7 (xor4). The
layer's substantive conclusion (the trained strata escape the
concurrence-point-flat structure; T4-class differentiation goes to
the sheaf, never the pocket) is unchanged.]**

---

## DATED CORRECTION LAYER (2026-11-21 late night; the λ94 second hand's CATCH-1 CONFIRMED first-hand by the orchestrator — two independent routes, identical results) — THE CROSS-PREDICTION LANDING LAYER ABOVE IS REFUTED: the substantive trained-BELOW leg clears NEITHER column under the comparators' own criterion; the "training-suppressed" claim is WITHDRAWN; the corrected claim is TRAINED-COMPARABLE (no suppression at this scale)

**What the landing layer did wrong**: it evaluated the
structural-in-pocket fraction (1/14 — H008's preregistered BAR-1
measure) against six comparator cells measured with λ105's
OPERATIVE concurrence-point-flat criterion (flats_of(func): ≥ 3
functional on-box lines concurring in-box, census box ±4). The
two measures are INCOMMENSURABLE — and disjoint on this cohort:
the single sip net (fold-a0-s0) has exactly 2 walls and cannot
host a ≥3-line concurrence by construction. The "6.2× margin"
was an artifact of the substituted numerator; the landing-check
verified the arithmetic and the comparators' provenance but not
the semantic commensurability of numerator and comparators.

**The matched measurement (verified by two independent routes —
λ94's stage-1 census and the orchestrator's sampling-free exact
second-difference battery, committed at
audits/scratch-orch-l94verify/ — the IDENTICAL 8-net set)**: the
concurrence-point-flat prevalence among non-collapsed T1∪T3
trained nets is **8/14 = 4/7 ≈ 0.5714** (fold-a0-s1, fold-a1-s0,
fold-a2-s0, fold-a2-s2, pwl3-a0-s0, pwl3-a0-s1, pwl3-a2-s0,
pwl3-a2-s2). Box note: at the ±2 grid box the count is 4/14; the
comparators' census box is ±4 — the matched box — confirming
8/14 as the commensurable number.

**The corrected two-directional table (measured 0.5714, strict-below
per cell, all six cells):**

| comparator | frozen | extended | 0.5714 |
|---|---|---|---|
| cohort floor (LCG primaries 28/28) | 1.00 | — | **below — the floor leg STILL clears** |
| matched LL stratum | 0.5053 | 0.47493 | above both |
| fully-live LL restriction | 0.5887 | 0.56747 | below frozen / **above extended** |
| all-degeneracies universe | 0.4819 | 0.44235 | above both |

The substantive trained-BELOW leg (H019 l.710–712, "sitting below
the matched stratum rates") clears **1 of 6 cells** (frozen
fully-live only): **REFUTED — neither column clears.** The frozen-
only clearance intervals are moot as before, now for the opposite
reason (the measured rate sits ABOVE the extended fully-live
comparator).

**The corrected registrable reading (REPAIRED, CANDIDATE grade,
two-hand verified)**: the concurrence-point-flat structure
(never "flat cell" unqualified; GLM 2204.06062 credited) is
prevalent in the BUILT universe (0.44–0.59 across the comparator
table) AND **TRAINING-COMPARABLE at this scale — trained nets host
it at rates indistinguishable from their matched built strata
(8/14 sits inside the comparators' range; n = 14, so the
distinction is not resolvable at this cohort size)**. The
structure is a property of the parameter space's geometry that
training REPRODUCES rather than suppresses. The preregistered
FLOOR leg survives (8/14 < 1.00: trained nets are less flat-rich
than the pocket-biased LCG primaries — the biased cohort is
genuinely special, the matched strata are not). The registered
trained-BELOW prediction (l.807) is falsified and enters the
negative-results ledger. H008's own pocket finding (sip 1/14 —
the degeneracy-POCKET structure is what training avoids) is
untouched: it is its own verified object.

**The λ132-erratum above is PARTIALLY OVERTAKEN by this layer**:
its last sentence ("the layer's substantive conclusion — the
trained strata escape the concurrence-point-flat structure — is
unchanged") is refuted here; its T4/xor4 sheaf-count correction
stands as bookkeeping, with the sheaf counts themselves now
pending the λ138 true-classes repair (the exp-042 census's wall
classes carry a convention defect — registered on H008 and at
audits/scratch-orch-l94verify/).

**The orchestrator-prose lesson (the 7th instance of the species;
binding)**: a comparator join must pin the MEASUREMENT CRITERION
of both sides, not just trace the numbers — landing-check's
comparator tracing verified provenance and arithmetic exactly as
designed, and the incommensurable numerator passed through it
untouched. The two-hands second hand (λ94) caught what the first
hand's own kit could not see.

---

## DATED CLARIFICATION NOTE (2026-11-21 late night; λ139 critic catches 5–6, confirmed first-hand)

Two sentences in the correction layer above need precise reading:

1. "H008's own pocket finding (sip 1/14 — the degeneracy-POCKET
   structure is what training avoids) is untouched: it is its own
   verified object." — TRUE as stated (the sip net's own walls
   verify CK-const by the exact route), but it must NOT be read as
   closing H008's open λ138 item: whether ANY OTHER net's sip flag
   or stratum changes under true classes is λ138's live L2
   question, open until that lane lands. The verified object here
   is the MEASURED sip classification of the one net, not the full
   cohort's stratum column.
2. "The registered trained-BELOW prediction enters the
   negative-results ledger." — the programme has no single
   artifact named a "negative-results ledger"; the falsification
   is REGISTERED in this correction layer itself (the prediction
   at l.807 is falsified, with the two-route evidence) and in
   PORTFOLIO's dated correction entry (REFUTED status). Read the
   sentence as "is registered as falsified in this layer and
   PORTFOLIO", not as a pointer to a further artifact.

---

## DATED PER-NOTION CORRECTION (2026-11-21 late night; λ138's true-classes repair adjudicated ACCEPT — the orchestrator's first-hand re-verification) — the pocket-restricted notion's trained rate is 2/14, not 1/14 (fold-a2-s2 joins); the sip measure cited above is likewise 2/14; direction and verdicts unchanged

Per λ138's adjudicated repair (and the orchestrator's independent
exact route): under TRUE wall classes the T1∪T3 sip set is
{fold-a0-s0, fold-a2-s2} — fold-a2-s2's recorded out-of-pocket
stratum was an artifact of the census's under-detection (all 10
of its walls are truly CK-const; 5 exact flat cells on ±2).
Consequences for THIS file's layers:

1. The correction layer above says "H008's own pocket finding
   (sip 1/14 — the degeneracy-POCKET structure is what training
   avoids) is untouched: it is its own verified object." — the
   MEASURE is now **2/14** (the object itself, the sip net
   fold-a0-s0, remains verified; the second instance is
   λ138-verified). The READING survives and slightly strengthens:
   training still avoids the pocket at probe grade (2/14 ≈ 0.143
   ≪ the 2/3 BAR-1 leg; the honest-mixture verdict is unchanged).
2. The pocket-restricted per-notion rate (H019's third notion):
   **1/14 → 2/14**. The three notions' relationship gains a named
   witness: fold-a2-s2 sits in ALL THREE at once
   (concurrence-point-flat-rich AND constant-cell-flat-rich AND
   pocket-restricted) — the notions are NOT disjoint on the
   cohort; any disjointness sentence in the layers above reads
   with this dated correction.
3. The descriptive sheaf counts superseded by the true-class
   re-measurement: **bump 4/7, xor4 2/7** (λ132's erratum
   numbers 3/7 and 4/7 were SHEAF↔CK-tainted; λ132's bookkeeping
   stands, the numbers do not).

Authority: audits/lambda138-exp042-trueclasses/ (report +
l138-trueclasses.json + l138-strata.json), two-route verified.

---

## DATED CORRECTION (2026-11-21 late night; at the λ94 continuation's landing, adjudicated) — the original landing layer's T4-leg claim is REFUTED: the concurrence-point-flat rate is TEACHER-HOMOGENEOUS at exactly 4/7 on every leg (T1∪T3, T4, T2)

The original landing layer's residue claimed T4 (bump) at ZERO
concurrence flats — a teacher-differentiation reading. λ94's
completed ext-2 census (bump-a2-s1, xor4-a2-s1 built; 28/28
coverage) measures **all three legs at exactly 4/7** (orchestrator
spot-verified both ext-2 nets first-hand: bump-a2-s1 has 8 exact
concurrence points; xor4-a2-s1 has its flat cells in the
constant-cell notion but 0 concurrence points, consistent with the
leg join). Consequences:

1. The teacher-differentiation residue is DEAD: no task leg
   differentiates the concurrence-flat rate; 4/7 is a base-rate
   property of the trained cohort, not a fold-specific effect.
2. This STRENGTHENS the reversal layer: the T1∪T3 leg's 8/14 = 4/7
   sits at the universal trained base rate — TRAINED-COMPARABLE
   reads now as TRAINED-HOMOGENEOUS across tasks.
3. The per-leg numbers (single-route on T4/T2, two-route on
   T1∪T3) join λ94's committed stage-1/ext-2 results as the
   authoritative per-leg concurrence table.
