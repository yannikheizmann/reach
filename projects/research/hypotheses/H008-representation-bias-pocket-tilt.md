# H008 — Representation bias: does training tilt nets toward the
# degeneracy pocket? (the CK-census as a simplicity-bias instrument)

Status: **embryonic** (exploratory per GOAL.md §18 — not a research
result). Provenance: research-agent-originated 2026-11-20 (§28 rule
14 creativity quota — the third new record this cycle, from a
genuinely different mathematical family: learnability/statistical,
trade-off = distributional, not exactness). Prior-art anchors below
are UNVERIFIED until development (GOAL.md §9/§25).

## Central insight

Today's census (H006 dated update, first-hand): on the random
function universe, 130/142 walls (91.5%) are sheaf-type — random
nets sit FAR outside the exact-representation pocket (Kahlert–Chua
"consistent variation" = the classical single-ridge form; verified
first-hand same day). The simplicity-bias literature claims SGD
tilts toward "simple" functions, but its simplicity measures are
coarse (Boolean function classes, low rank, sharpness). The
boundary theory gives a NEW, sharper instrument: the per-wall
jump-constancy census. The question with a differential built in:

  Do exp-024's TRAINED nets show elevated CK-tilt (fraction of
  walls with constant gradient jump, and reduced sheaf data)
  relative to the matched RANDOM control — and does the tilt
  track the teacher?

**The differential (the design's strength):** exp-024's teachers
are stratified BY CONSTRUCTION:
- T1 pwl3 = relu(x1+1) − relu(x1−1) + x2/2 — single-ridge sum:
  FULLY CK-representable.
- T2 xor4 (quadrant function) — CK-expressible (|x1+x2|, |x1−x2|
  style); wall jumps constant.
- T3 fold = |x1| − x2/2 — CK.
- T4 bump = 1/(1+x1²+x2²) — SMOOTH; its PWL approximants are
  generically OUT-of-pocket (no single-ridge structure to find).

Predictions at prereg time (frozen there, not here): if the thesis
holds, T1–T3-trained nets show elevated CK-tilt vs the random
control AND vs T4-trained nets; T4 shows none. Either outcome is
informative — the probe is decisive both ways.

## Why this matters to the programme

exp-024's registered finding: walls exist at trained scale but
confer no efficiency (H-A/H-B falsified, H-C/H-D confirmed). H008
asks the COMPLEMENTARY question: does training move nets toward the
regime where walls COULD confer it (the pocket)? If yes, F-C's
boundary theory gains its first TRAINED-SIDE empirical anchor
(currently all exact math + random-universe measurements). If no,
the negative is equally registered: SGD at this scale does not find
pocket structure even when the target is in the pocket — sharpening
exp-024's story.

## The claim family (each needs its own status)

- **P1 (instrument port).** The 2026-11-20 census pass (walls →
  on-box segments → per-subsegment gradient jumps via the pattern
  table → CK-type vs sheaf-type classification + nonzero-run
  counts) runs on exp-024's frozen nets verbatim: rationalized
  params (grid_check-certified), certified walls (W ≤ 15 trained /
  17 control), box (−2,2). 36 trained + 9 random control.
  *Expected support: mechanical — same code, larger W (runtime
  ~O(W³) exact intersections; minutes-scale total).*
- **P2 (the tilt measurement).** Per net: CK-wall fraction,
  nonzero-run count, sheaf-data size; aggregate per teacher and
  vs the random control. Falsifier A (negative result): no tilt
  anywhere (T1–T3-trained ≈ control). Falsifier B: tilt appears
  for T4 too (training-generic effect, not pocket-directed).
  Falsifier C: the random control itself is CK-heavy on this
  universe (baseline artifact from different init scales — the
  e2b N(0,0.8)/N(0,0.5) inits vs the LCG universe's 8.5%).
- **P3 (pocket-distance refinement, optional).** Exact
  near-stratum distances for trained nets (e.g. min |outw·b2| over
  normalization) — do trained nets sit NEAR codim-1 strata more
  often than control? Correlates P2 with F-C's folded strata.

## Cheapest test (decisive, minutes, queue-bound)

One census pass over the 45 frozen nets (exp-024 results-run3.json
'params' + the machinery), one summary table. CPU policy: joins the
serial queue (minutes-scale; NOT seconds-class). Executor: a new
exp-042 probe at prereg time (frozen bars there, per the FG-P2
convention: preconditions, predictions, falsifiers — prereg BEFORE
any run).

## Prior art (anchors to verify firsthand before any novelty claim)

- Simplicity bias: Valle-Pérez–Louis–Arditi (prior over functions,
  P(f) insensitive to reasonable Ppar); Mingard et al.
  (arXiv:2006.15191); low-rank bias line (arXiv:2103.10427);
  sharpness/SAM bias (arXiv:2410.16401). Search-level confirmed to
  EXIST 2026-11-20; full reads owed. NONE measures wall-jump
  constancy — H008's instrument is new, the family is not.
- Linear regions of TRAINED nets (counts vs random) — a line I
  believe exists (TO-VERIFY: locate the specific papers); H008
  differs by measuring jump STRUCTURE, not region counts.
- Kahlert–Chua consistent variation — the instrument's mathematical
  basis, verified FIRST-HAND 2026-11-20 (see the H006 dated
  verdict for passage quotes).
- INTERNAL: exp-024 (the substrate: frozen cohort, random control,
  certified walls, registered findings); the 2026-11-20 census
  methodology (reusable verbatim); F-C's boundary theory (the
  pocket definition).

## Expected failure cases

- Trained nets approximate teachers only coarsely (final MSE > 0):
  the tilt may exist but be diluted by approximation error —
  report tilt vs final_mse correlation, not just aggregates.
- Float→rational drift: exp-024 certified drift ≤ 0.029419
  (registered) — jumps near strata could flip classification at
  this drift scale; state the sensitivity honestly (a wall with
  jump "constant up to drift ε" needs an ε-tolerant tie-breaking
  rule, preregistered).
- W=15 exact-rational census cost: if the pass exceeds the
  minutes-scale estimate, it stays in-queue and simply takes longer
  — no scope change.

## Success / refutation criteria

- Support: the differential lands (T1–T3 tilt, T4 none, control
  baseline clean) — a candidate finding for F-C's trained-side
  anchor; registered as F-C-adjacent evidence, second-hand
  verified before any claim.
- Refutation of the niche: Falsifier A or C fires — recorded
  honestly as the exp-024-complementary negative ("training does
  not find the pocket"), which itself sharpens the programme's
  trained-scale story.

## Relation to the active programme

- Family: learnability/statistical — genuinely different from
  H006 (exact-representation, parked) and H007
  (information-theoretic); §28-C's "different trade-off" clause
  satisfied; §27 awareness: measurement rides an EXISTING frozen
  universe, no new compute beyond one minutes-scale pass.
- Feeds F-C (trained-side anchor) and exp-024's follow-up story.
- The §4 method applied: simplicity bias is the other discipline's
  solution to "which functions does training find"; our obstruction
  (representations expensive out-of-pocket) gets its stolen
  instrument: the CK-census.

---

## DATED UPDATE 2026-11-20 (later same day): anchors developed —
Mingard et al. read FIRST-HAND; the Bayesian frame ALIGNS with the
differential design; AIT bridge noted as optional P4

Anchor development (provenance precise):

- **Mingard, Valle-Pérez, Skalse & Louis, "Is SGD a Bayesian
  sampler? Well, almost." (arXiv:2006.15191) — read FIRST-HAND**
  (ar5iv full text, §1–§4 + methods). Verified key claims: (a)
  P_SGD(f|S) ≈ P_B(f|S) across FCN/CNN/LSTM × MNIST/Fashion/IMDb/
  Ionosphere × SGD/Adam/Adagrad/Adadelta/RMSprop — SGD behaves to
  first order like a Bayesian sampler; the inductive bias is
  primarily in the PRIOR P(f) of the untrained parameter-function
  map, not the optimizer; (b) P_B(f|S) varies over hundreds of
  orders of magnitude, exponentially biased toward low-error/
  low-complexity functions; (c) their function objects =
  coarse-grained BINARY LABELINGS of a finite test set E
  (|E| = 50–100), complexity measured by CSR (critical sample
  ratio) or LZ/Kolmogorov approximations on binary strings. NEVER
  continuous PWL functions, never wall/jump structure — H008's
  instrument difference stands.
- **Valle-Pérez–Camargo–Louis (arXiv:1805.08522)** and **Mingard
  et al. "NNs are a priori biased towards Boolean functions with
  low entropy" (arXiv:1909.11522)**: confirmed to exist with the
  simplicity-bias bound P(f) ≲ 2^{−(b·K(f)+a)} (K = computable
  Kolmogorov approximation); full reads still owed.
  **"DNNs have an inbuilt Occam's razor" (arXiv:2304.06670)**: the
  AIT/coding-theorem framing confirmed to exist.

**Theoretical alignment (frames, sharpens the design):** Mingard's
"bias is in the prior, training ≈ posterior sampling" predicts
exactly H008's differential structure: our random-init census shows
the PRIOR at this scale is heavily OUT-of-pocket (91.5% sheaf-type
walls; 0/28 cohort nets in-pocket), so any pocket tilt in trained
nets must come from the DATA conditioning (the teacher). Hence:
T1–T3 (CK teachers) → posterior should pull in-pocket, measurable;
T4 (smooth teacher, no pocket to pull toward) → no tilt (negative
control); random control → the prior baseline. If T1–T3-trained
nets show in-pocket wall structure, that is a QUANTITATIVE
measurement of the data-conditioned pull overcoming an out-of-pocket
prior — a first test of the Bayesian-simplicity frame at
exact-representation granularity. HONEST CAVEAT: the Mingard frame
is derived at classification/coarse-graining granularity; its
transfer to our tiny-net MSE-regression world is a framing
hypothesis, not a derived prior — the probe tests it, not assumes
it (falsifier B in the record covers the case where the frame's
transfer fails).

**Optional new leg (P4, AIT bridge, flagged for prereg):** the
coding-theorem prediction P(func-class) ∝ 2^{−K̂(class)} with K̂ =
our EXACT byte models (bytes_DAG / bytes_sheaf / bytes_region) —
computable-complexity vs measured class frequencies over the 10k
random ensemble, all from EXISTING artifacts (exp-039 keys + byte
models). No new compute beyond a join. This would connect the
simplicity-bias literature to the programme's exact byte accounting
directly — the first time our byte models become a K̂(f) in the AIT
sense. Decide at prereg (cheap, rides the same artifacts).

---

## DATED CORRECTION + SMOKE PRECONDITIONS 2026-11-20 (before prereg):
T2 demoted (discontinuous teacher); T4 collapse stratum discovered;
pipeline bit-reproducible; prereg FROZEN

Two design corrections from writing the prereg (the record's own
scrutiny discipline firing):

1. **T2 xor4 was mislabeled "CK-expressible" in this record's
   founding text.** The xor4 teacher is a DISCONTINUOUS step
   function — not expressible by continuous PWL at all, hence not
   CK. DEMOTED to an exploratory/descriptive stratum with no
   pre-registered prediction (what do continuous approximators of
   a step look like, wall-wise? — either answer is a datum). The
   positive controls are T1 (pwl3: two hinges + affine — exactly
   CK) and T3 (fold: one absolute value — exactly CK); T4 (bump,
   smooth) remains the negative control.
2. **The trivially-pocket stratum exists:** the first smoke net
   (bump-a0-s0, mse 0.030) COLLAPSED to affine on the box (W = 0,
   P = 1) — an affine function is trivially in the CK class. The
   prereg therefore counts "structural in-pocket" (W > 0, all
   walls CK-const) separately from "collapsed", and never scores
   a collapse as pocket evidence. The T4 negative control is
   likewise evaluated on non-collapsed instances only.

Smoke preconditions (first-hand, 0.5 s, machinery read-only +
deterministic retraining replay): the full pipeline (census.py's
train_mlp → rationalized_net → fix_output_bias → R.build → the
wall-jump census) runs end-to-end and reproduces results-run3.json
BIT-EXACT (final_mse / W / P / drift_f all match). fold-a0-s0:
mse 0.0204, 2 walls, 4 pieces, **both walls CK-const with nonzero
jumps — STRUCTURALLY IN-POCKET, in hand before any cohort run**
(first positive-control instance; one datum, not evidence — the
cohort run decides). Cohort profile from the frozen JSON: trained
W ∈ [0,15] (197 walls), P ∈ [1,19] (240 pieces); control W ∈
[6,17] (94), P ∈ [8,22]; attrition 0; retraining cost trivial
(0.9 s total).

**PREREG FROZEN** (before any run): knowledge/frontiers/FH/
PREREGISTRATION-H008-EXP042.md — scope, frozen census conventions,
strata definitions, binding bars BAR-1/2/3, falsifiers A/B/C,
registered secondaries (mse–tilt correlation; learned-subset
threshold 0.1; T2 descriptive; run counts; per-arch), cost
accounting, and the launch condition (serial-queue tail only
AFTER the frozen post-queue order — never jumps).

---

## DATED UPDATE 2026-11-20 (second, evening): anchor verification
COMPLETE (1805.08522 + 1909.11522 read first-hand); the
axis-distinction nuance sharpened

Both remaining anchors read FIRST-HAND (ar5iv full texts):

- **Valle-Pérez–Camargo–Louis 1805.08522**: verified — the AIT
  simplicity-bias bound P(f) ≲ 2^{−(b·K̃(f)+a)} (Dingle et al. 2018
  machinery); the Boolean-DNN rank plot fits a parameter-free Zipf
  law with P(f) spanning ~39 orders of magnitude; high-probability
  functions have low LZ complexity; CSR correlates with GP-estimated
  P(f) for CNNs; PAC-Bayes with a FUNCTION-space prior; direct
  SGD-vs-Bayesian-sampling agreement experiments.
- **Mingard et al. 1909.11522**: verified — the perceptron theorem
  P(T=t) = 2^{−n} (uniform over the truth-table weight t; the
  entropy bias is a COUNTING effect: few functions exist at extreme
  t, so per-function probability 2^{−n}/|F_t| is higher there);
  within-class bias toward low complexity (LZ-correlated, and a
  cone-volume argument in parameter space); K_Bool bound;
  Theorem 5.5: ReLU depth monotonically strengthens the low-entropy
  bias (infinite-width GP limit).

**Instrument differentiation now FULLY first-hand verified:** every
complexity measure in this literature operates on COARSE-GRAINED
labelings (truth tables of Boolean functions, CSR on finite sample
sets, LZ on bit strings) — never on continuous PWL functions,
never on wall/jump structure. H008's census is a genuinely
different instrument.

**The axis-distinction nuance (new, sharpens the interpretation
layer):** the literature's simplicity axes (truth-table entropy,
LZ, CSR) and H008's pocket axis (CK representability of the exact
continuous function on the box) are DIFFERENT axes — a net can have
a "simple" coarse-grained labeling while its exact wall structure
is sheaf-heavy (the random-universe census: 91.5% sheaf walls).
H008's question is therefore NOT "does simplicity bias exist"
(answered: yes, on their axes) but "does the EXACT-REPRESENTATION
axis carry a teacher-directed pull at all at this scale." A no-tilt
outcome (falsifier A) would mean the pocket axis is ORTHOGONAL to
the training pull at this scale — itself an informative datum for
the F-C story (exact representability is a refinement the training
dynamics does not see), distinct from "simplicity bias is false."
The prereg is UNCHANGED (falsifier A covers the case operationally;
this note fixes the interpretation layer in advance). P4 (the AIT
bridge: class frequency vs exact byte complexity over the 10k
ensemble — the coding-theorem prediction ON OUR AXIS) is the
natural companion measurement and directly probes the same
axis question in the random ensemble.

---

## DATED DECISION NOTE 2026-11-20 (evening): the P4 AIT-bridge leg
— decided at prereg: NOT in exp-042; deferred as a candidate

The record's anchor update flagged P4 (class frequency vs exact
byte complexity over the 10k random ensemble — the coding-theorem
prediction on OUR axis) as "decide at prereg." DECISION, recorded:
exp-042 is deliberately single-purpose (the pocket-tilt
differential on exp-024's cohort) — P4 is NOT included. Reasons:
(a) different substrate (the 10k LCG ensemble + the exp-039 byte
models, vs exp-024's trained cohort); (b) the serial queue already
carries five sequenced probes after exp-038b; (c) P4 needs its own
prereg (its own falsifiers — e.g., the byte models may not be
strict K̂ proxies). P4 remains a REGISTERED CANDIDATE for a future
prereg (exp-044+), not queued, not spent.

---

## DATED THEORETICAL NOTE 2026-11-20 (evening): unbiased shallow ⟹
UNIVERSAL CK (elementary derivation, machine-verified); the pocket
question's true domain; a census-convention soundness datum

Source: Finkel–Fu–Wu arXiv:2611.20346 read FIRST-HAND today
(introduction + Theorems A–D). Their Theorem B's generators are
literally equalities of MATRIX jumps across activation hyperplanes
("bending relations"), with the 2×2 minors of Δ_k = the rank-1
constraint — the algebraic-geometric form of the jump-normal law.

**Derivation (elementary).** For an unbiased shallow net
f = Σᵢ cᵢ·σ(wᵢ·x), every functional wall is a first-layer
hyperplane H_i; crossing H_i flips only σ(wᵢ·x)'s slope, so the
gradient jump is cᵢ·wᵢ, CONSTANT along H_i. Hence EVERY unbiased
shallow function is CK-type — the CK pocket is the ENTIRE
shallow-unbiased function space.

**Machine-verified (first-hand, seconds-scale probe, preserved at
audits/scratch-ushallow-ck/):** a [2,3,3,1] identity-emulation of
the shallow unbiased net (ReLU idempotence σ∘σ = σ, so W2 = I
changes nothing) through reps.build + the frozen census
conventions: exactly 3 walls, all CK-const, jumps EXACTLY the
predicted cᵢ·wᵢ — (1,0), (0,−1), (2,4) — MATCH on all subsegments.

**Consequence (interpretation layer for exp-042; prereg body
unchanged):** the CK/sheaf distinction has content ONLY for biased
nets and/or ≥ 2-hidden-layer nets (crease walls that cross
lower-layer walls vary the jump — the 91.5%-sheaf measurement is a
bias-and-depth phenomenon, not a generic one). Both H008
substrates qualify (exp-024's biased 2-hidden-layer cohort; the
biased LCG baseline universe), so the pocket-tilt question is
well-posed for them. A deep-unbiased refinement (first-layer walls
universally CK; creases can be sheaf) is derivable but NOT explored
here — only if H008 survives its probe.

**Convention soundness datum (recorded for the exp-042/exp-043
instruments):** the probe's first version sampled the FULL on-box
segment WITHOUT corner cuts; the origin sample (all three central
hyperplanes meet there) sat exactly ON another wall and mixed its
flip into the measured jump — a FALSE "SHEAF" label. With the
frozen convention applied correctly (corner cuts FIRST, one
midpoint per OPEN subsegment) the labels are CK-const and match.
Soundness argument (elementary): for a line arrangement, the
midpoint of an open subsegment between consecutive cuts provably
lies on NO other wall (any wall through an interior point would
itself have produced a cut there). The cut-first design is exactly
what makes single-midpoint sampling exact; all cohort censuses
used cut-first, so nothing already measured is affected.

---

## DATED THEORETICAL NOTE 2 2026-11-20 (late evening): bias-free
SHEAF EXISTS — depth alone breaks the CK pocket (machine-witnessed;
companion to the shallow theorem above)

The shallow theorem left one domain question open: is the census-level
sheaf phenomenon a BIAS phenomenon, or does depth alone produce it?
Machine answer: **depth alone produces it.** Witness (probe preserved
at audits/scratch-udeep-sheaf/): the unbiased [2,3,3,1] net (same
W1 as the shallow probe; generic W2; all biases zero) — reps.build
returns ONLY the 3 first-layer hyperplanes as wall lines (the
layer-2 crease of h2_3 = σ(x1) − σ(x1+2x2) degenerates to lie ON
the x2=0 line for x1>0, and h2_1, h2_2 vanish identically in the
third-quadrant region — no-cut rules apply), and the per-line
census labels ALL THREE **SHEAF**: the jump across each line
differs between its two origin-cut subsegments — e.g. across
x2=0: (0,−1) at x1=−1 vs (0,+1) at x1=+1.

**Mechanism (derived, first-hand):** crossing a first-layer line
flips a layer-1 unit; but the total functional jump also includes
the flips of any layer-2 units whose creases coincide with (or
cross) the line — WHICH layer-2 units those are depends on the
layer-2 masking pattern, which differs between the origin's
quadrants — so the jump differs across the origin corner
(a Kahlert–Chua degenerate node, δ = #lines−2 > 0, since all
first-layer walls pass through the origin in a central
arrangement). Hand-verified end-to-end at x1=1: the (−)-side has
all three layer-2 units active (h2_3 = −2x2 > 0 at x2<0), the
(+)-side has unit 3 inactive — jump (0,+1) = the exact rational
table lookup. (My first hand pass had a sign error; the machine
caught it — recorded as a small demonstration of why exact
arithmetic is the referee.)

**Domain characterization now complete (census-level CK pocket):**
unbiased shallow ⟹ universal CK (machine-confirmed, note 1);
unbiased depth-2 ⟹ sheaf EXISTS even on first-layer lines
(machine-witnessed here; genericity plausible but UNMEASURED —
a cohort census would be needed and is NOT run); biased cohorts
(the LCG universe, exp-024) ⟹ sheaf-heavy (91.5%, measured).
The pocket is therefore a STRONG structural constraint that
depth alone generically violates — which sharpens exp-042's
reading: a trained depth-2 biased net landing structurally
in-pocket (as fold-a0-s0 did) is landing in a class its
architecture generically escapes — the tilt, if confirmed, is
against BOTH bias and depth. Prereg body unchanged (substrates
and bars untouched); this note fixes the interpretation layer
in advance, per the record's discipline.

---

## DATED MEASUREMENT 2026-11-20 (late evening): the genericity gap
CLOSED — unbiased depth-2 cohort census: sheaf GENERIC, 8.4% CK /
90.4% SHEAF, 1/20 nets in-pocket

The "genericity unmeasured" gap in note 2 is now closed by a
cohort measurement (probe preserved at
audits/scratch-udeep-sheaf/unbiased_deep_cohort_probe.py): 24
unbiased [2,3,3,1] LCG nets (seed 20261121, values F(−2..2), zero
biases, generic W1/W2/outw), 20 survivors + 4 AssertionError skips
(recorded, the machinery's registered skip class), census per the
frozen conventions. RESULT: 83 walls total — **CK 7 (8.4%), SHEAF 75
(90.4%), DEAD 0; all-CK nets 1/20; crease lines DO appear in the
generic wall lists (W ranges 1–6, beyond the 3 first-layer
hyperplanes)**.

Comparison with the biased 2-hidden-layer LCG cohort (28 nets,
8.5% CK / 91.5% sheaf / 0-in-pocket): the label distribution at
this census level is qualitatively IDENTICAL and numerically
strikingly close. HONEST SCOPING: different cohorts (24 vs 28),
different constructions (random W1 here vs the fc1 W1=I pinned
rule there) — the numerical closeness is suggestive, NOT asserted
as equality; the shared qualitative claim (sheaf-dominant,
single-digit CK-wall fraction, near-zero structural pocket
membership) is what the two measurements jointly establish.

**Domain characterization (final, all machine-measured):** census-
level CK pocket = unbiased shallow (universal); one hidden layer
more (bias-free!) already collapses it to single-digit CK-wall
fractions. The pocket is a DEPTH-governed constraint at this
census level; bias shifts geometry but not the label regime. For
exp-042 this sharpens the prior-side interpretation once more:
the out-of-pocket prior that training would have to overcome is
a depth phenomenon — and a T1/T3-trained depth-2 net landing
structurally in-pocket (fold-a0-s0) is landing against its own
architecture's generic regime. Prereg body unchanged.

---

## DATED ADDENDUM 2026-11-20 (evening, second creative wave): P4
## promoted to its own record

The deferred P4 AIT-bridge leg (registered candidate here,
deliberately unspent) is now seeded as H010
(`hypotheses/H010-ait-byte-frequency-bridge.md`) per the user's
parallel-creative-work directive. The promotion does NOT touch
this record's or exp-042's frozen prereg: exp-042 measures the
TRAINING-dynamics question (does training tilt toward the
pocket); H010 measures the PRIOR question (does the ensemble's
measure already favor cheap-byte classes) — complementary legs,
separate records, separate probes. H010's anchor base reuses this
record's first-hand reads (1805.08522, 1909.11522); its nearest
NEW neighbor (Neural Redshift 2403.02241) is recorded there at
search level with the §9 sweep owed at development.

---

## DATED ADDENDUM 2026-11-20 (evening, second): Neural Redshift
## E.2/E.3 — "the architecture's bias prevails over the exact
## starting point" — a prior-side anchor for exp-042's
## interpretation layer

2403.02241v3 appendix E.2/E.3 read first-hand: they disprove the
causal-persistence claim of their ref [59] (init complexity does
NOT persist through training/fine-tuning; pretraining effects
vanish with enough iterations; initializing GD at a complex
function does not yield a complex solution after training on
simple data). For exp-042: the depth-2 architecture's generic
regime is SHEAF (today's unbiased-cohort census: 90.4%) — if the
architecture-level prior is as dominant as NRS argues (on their
coarse axis), then any teacher-directed pocket pull measurable
by BAR-1/2/3 would be landing against the architecture's generic
regime, making a POSITIVE tilt result the more striking; and a
NULL result would be partially explained by architecture-level
dominance (a confound the interpretation layer must name). The
T1–T3 differential remains the discriminating instrument either
way (CK-representable teachers make the pocket the data-side
preference). No change to the frozen prereg bars.

---

## DATED CORRECTION RIDER 2026-11-21 (orchestrator, first-hand —
## the unbiased-depth-2 measurement note above is CORRUPT-IN-PART)

The "DATED MEASUREMENT 2026-11-20" note (unbiased depth-2 cohort
census: 8.4% CK / 90.4% SHEAF, 1/20 in-pocket) measured wall sets and
labels through `reps.build` — the λ92-adjudicated defective machinery —
and its labels were computed by ROUTING (`rep["table"]`/`rep["terms"]`),
not by direct forward evaluation. First-hand re-screen (parameter-level
λ92 detectors + step-1/4 grid on the census's own [−2,2]² box, all 24
nets reconstructed from the pinned LCG stream seed 20261121):

- 20 survivors + 4 assert-skips reproduce exactly.
- **3/20 survivors carry ACTUAL misroutes on the census box**:
  net 5 (6 grid-fail points), net 6 (140), net 10 (36) — their wall
  lists are missing genuine kink lines and their route-derived labels
  are uncertifiable. 15% of the cohort, certified corrupt.
- 5 more survivors (nets 7, 9, 13, 18, 20) have A≠B class lines not in
  their wall sets but no step-1/4 fails (sub-grid strips unresolved —
  PROVISIONAL pending the R1+R3 repair).
- 12/20 survivors: clean (no coincidence configuration, or all class
  lines coincident-rescued in walls).

Consequences, stated honestly:
- The **unbiased leg (8.4/90.4) does NOT stand as a certified
  measurement**. The qualitative claim (sheaf-dominant for unbiased
  depth-2) is PLAUSIBLE (12+ certifiable nets remain sheaf-dominant
  in the original census) but must be re-measured post-repair — a
  seconds-scale re-census (same pinned stream), QUEUED as a post-repair
  item.
- The **biased leg (28-net W1=I cohort, 8.5/91.5) is CERTIFIED CLEAN**:
  the orchestrator's parameter-level detector screen over all 28
  exp-038-stream nets found ZERO coincidence configurations (level-1
  excluded by the pinned W1=I; level-2 proportional-distinct pairs:
  none) — certified correct per the λ92 §2.5 sufficient-simple
  condition, stronger than the earlier 17×17 grid check.
- **exp-042's bars are UNAFFECTED**: BAR-3's baseline is the run's OWN
  random control (self-contained), measured on the 45-net cohort that
  is independently certified clean (detector screen c4cfc6b: 44/45
  no-coincidence + fold-a0-s1 exactly clean).
- Curiosity recorded: udeep net 0's built region contains a literal
  (0,0,0) wall tuple (always-true no-op constraint; routing-benign;
  flagged to the λ97 repair — the line_norm dedup key must guard the
  degenerate case).

---

## DATED LANDING LAYER (2026-11-21 night; exp-042 complete: exit 0, 24,649.6 s; the orchestrator's first-hand verification: landing-check.py ALL PASS in BOTH modes — aggregate re-derivation from raw records AND the 3-net deterministic replay, byte-matching seeds and final MSEs; the replay fix dated in the tool itself) — THE HONEST MIXTURE: BAR-1 FALSIFIED — pocket-pull NOT confirmed at probe grade; H008 parks with a negative-leaning mixture; the second hand (λ94) is IN FLIGHT

The prereg bars, read exactly as frozen (PREREGISTRATION-H008-EXP042.md):

- **BAR-1 (pocket-pull, primary): FALSIFIED.** The
  structural-in-pocket fraction among non-collapsed T1∪T3 trained
  nets is **1/14 ≈ 0.0714** (n_t13_noncollapsed = 14, n_sip = 1) —
  strictly above the random control's 0.0 but nowhere near the
  ≥ 2/3 the mechanism required. Training does NOT find the pocket
  at scale.
- **BAR-2 (teacher differentiation): FIRES.** 1/14 > 0.0 = the
  non-collapsed T4 fraction, strictly.
- **BAR-3 (prior-baseline sanity): FIRES.** The random control's
  CK-wall fraction is **19/94 ≈ 0.2021 < 1/2** — the universe's
  init prior is not CK-heavy; tilt statements stand absolute,
  not universe-relative.
- **Falsifiers A/B/C: ALL NEGATIVE.** A (no tilt) does not fire
  only because ONE net (1/14, among the learned subset — mse <
  0.1: 10 nets, exactly 1 sip) lands structural-in-pocket; B
  does not fire (T4 does not match T1∪T3: 0 < 1/14); C does not
  fire (BAR-3 holds). The honest reading: falsifier A's SPIRIT
  is nearly realized — the pocket is a training repeller at this
  scale, not an attractor.
- **VERDICT: pocket-pull CONFIRMED at probe grade = FALSE** —
  the honest mixture per the prereg's own verdict clause.

**Descriptive structure recorded (pre-registered side reads):**
the T4/xor4 stratum differentiates NOT into the pocket but into
the SHEAF (4/7 non-collapsed T4 nets show sheaf structure, 0
sip); collapse counts pwl3 3 / xor4 2 / fold 1 / bump 2 (8/36
collapsed). The single sip net is in the learned subset.

**Statistical honesty (pre-registered, binding):** n is small
(≤ 18 positive-stratum instances before collapses); this is a
differential probe, not a powered study — the result feeds F-C as
CANDIDATE evidence only; any FINDING-level claim requires the
second hand (λ94 IN FLIGHT, fired from the staged prompt with
all dated notes 5b/5c/5c-erratum).

**H008 parks:** the pocket-tilt mechanism is refuted as the
explanation for concurrence-point-flat prevalence in trained
strata at this scale. The H019 cross-prediction (the substantive
discriminative leg) is evaluated in its own dated landing layer
on H019 — the two landings are related but distinct: H008's
mechanism is dead; H019's scope claim confirms.

---

**[DATED ERRATUM 2026-11-21 (late night) — λ132's CATCH-1, CONFIRMED
first-hand by the orchestrator's own recount: the descriptive-structure
paragraph above misattributes the 4/7 sheaf count. Per the prereg
(l.55–57): T4 = bump (3/7 non-collapsed sheaf: a1-s0, a1-s1, a2-s1);
xor4 — the T2 EXPLORATORY stratum, demoted per the prereg — has the
4/7 (a0-s0/s1/s2, a1-s0). "The T4/xor4 stratum" conflates two tasks;
the correct statement: BOTH bump (T4, 3/7) and xor4 (T2-exploratory,
4/7) differentiate into the sheaf, never the pocket; 0 sip holds for
both. No bar or verdict reads on this descriptive datum (BAR-2's T4
sip rate 0.0 was and remains correct).]**

---

## DATED INSTRUMENT-DEFECT REGISTRATION (2026-11-21 late night; found by the orchestrator at the λ94 CATCH-1 adjudication, verified by its committed exact battery at audits/scratch-orch-l94verify/) — the exp-042 census's frozen wall-jump conventions UNDER-DETECT functionality on trained/control nets: a CONVENTION failure mode, not an implementation bug; BAR-3's number corrected (19/94 → 33/94, the bar HOLDS); the sip classification has positive verification; the full-cohort repair delegated to λ138 (in flight)

**The defect**: the exp-042 census decides wall jumps via the
shared region-rep pattern-table route (the λ105-lineage
conventions: subsegment sampling, the sliver rule, NO-SEG
handling). On the trained/control arrangements this route
misroutes: walls recorded DEAD or NO-SEG whose true jump is
nonzero — the orchestrator's sampling-free exact second-difference
test (no rep tables, no sampling; midpoint second differences
with exact safe-ε; nets rebuilt by the verified deterministic
replay + the frozen 1/256 rationalization, mse byte-matched)
finds **13 truly-CK-const walls recorded DEAD/NO-SEG on the
T1∪T3 cohort alone — including fully-sampled segments (e.g.
fold-a1-s0 walls 3–4: n_sampled = n_segs, recorded DEAD, truly
CK-const: the pattern table returned zero where the true jump is
nonzero)** — one reverse miss (recorded CK-const, truly DEAD),
and SHEAF↔CK-const confusions in BOTH directions (3 on the
control). λ94's duty-2 census reproduced the exp-042 classes
BIT-EXACT (shared rep machinery): the conventions are faithfully
implemented; the convention itself fails on these arrangements.
The built-universe census (λ105) never exposed this failure mode
(0 anomalies on 10,000 nets) — the trained nets' arrangements do.

**BAR-3 corrected, still holds**: the control cohort's CK-wall
fraction is truly **33/94 ≈ 0.3511, not 19/94 ≈ 0.2021** (14
missed CK walls). The bar's threshold is < 1/2: **BAR-3 (the tilt
statement) SURVIVES with a thinner margin** (0.351 vs 0.5).

**What has positive verification so far**: the sip classification
of fold-a0-s0 (BAR-1's numerator) STANDS — its 2 walls verify
CK-const by the exact route, no census-miss on the net; λ94's
stage-2 detector screen agreed flag-for-flag over all 45 nets;
λ94's §4 re-adjudication re-derived all stored bar values from
the records with 0 failures. **Open (delegated to λ138, in
flight)**: the full 45-net true-class table; whether ANY sip
flag or stratum changes under true classes (the miss directions
make more nets all-CK-const; the pocket-flat condition
discriminates); the corrected sheaf counts (the landing layers'
bump 3/7 / xor4 4/7 descriptive datum is TAINTED by the
SHEAF↔CK noise); the final bar re-reads with corrected data.
This registration and the repair are APPEND-ONLY: the frozen
records and prereg are never retro-edited; the repair lands as
dated layers.

---

## DATED ERRATUM (2026-11-21 late night; λ139 critic catch, CONFIRMED first-hand by the orchestrator's recount of its committed battery files) — THREE numeric corrections to the instrument-defect registration above; the corrections STRENGTHEN the registration; no bar verdict changes

1. **COHORT-SWAP (the load-bearing-adjacent one)**: the registration
   above says "13 truly-CK-const walls recorded DEAD/NO-SEG on the
   T1∪T3 cohort". The truth (orchestrator recount of
   t14-battery.txt): **the T1∪T3 cohort has 20 such walls (12
   recorded-DEAD + 8 recorded-NO-SEG, all truly CK-const); 13 is the
   CONTROL cohort's count (11 NO-SEG + 2 DEAD)** — the two counts
   were swapped in the registration's drafting. The trained-cohort
   defect was UNDERSTATED (20 > 13). The reverse miss (1 CK-const
   truly DEAD, fold-a1-s2 wall 7) and BAR-3's corrected 33/94 were
   stated correctly and stand. λ138's in-flight F0 gate reproduces
   against the battery outputs themselves, so this erratum cannot
   collide with it — but any prose joining the trained-cohort
   defect must now read 20, not 13.
2. **The fully-sampled exemplar**: "fold-a1-s0 walls 3–4:
   n_sampled = n_segs" is imprecise — only wall 3 is fully sampled
   (2 segs/2 sampled); wall 4 is 3 segs/2 sampled (a LEFT-UNSAMPLED
   segment, the census's default-to-DEAD failure mode, not the
   fully-sampled one). The fully-sampled phenomenon itself is real
   and has **10 instances** on the T1∪T3 cohort (walls with
   n_sampled = n_segs where the rep table returned zero on
   nonzero-jump segments — e.g. fold-a1-s0 wall 3, fold-a2-s0
   wall 2, fold-a2-s2 walls 7 and 8, and 6 more in the battery).
3. **The control's SHEAF↔CK confusions**: "in BOTH directions
   (3 on the control)" understates — the control has **7** such
   confusions (4 SHEAF→CK-const + 3 CK-const→SHEAF); "3" was one
   direction only.

**No bar verdict changes**: BAR-3's corrected number (33/94 true
CK, still < 1/2) was already computed from the true classes; the
sip-net evidence is unchanged; the defect registration's substance
(the conventions under-detect functionality; λ94's bit-exact
reproduction proves faithful implementation) is STRENGTHENED by the
corrected counts.

**Propagation pointer (λ139 catch-4, confirmed)**: the frozen
"H008 parks" paragraph above still reads "H019's scope claim
confirms" — that scope claim is REFUTED by the H019 reversal (the
λ94 CATCH-1 correction layer on H019; PORTFOLIO's dated correction
entry). The frozen paragraph is never retro-edited; this pointer
is its dated overtaking notice.

**Open item restated (λ139 catch-5)**: the sip-side flags have
positive evidence only (the sip net's own walls verified; three
consistency checks); whether ANY sip flag or stratum changes under
true classes remains λ138's open L2 question — no H008-side or
H019-side sentence should be read as closing it before λ138 lands.

## DATED REPAIR LAYER (2026-11-22; λ138 landed — the full-cohort TRUE-classes repair, F0-gated against the orchestrator's committed battery: audits/lambda138-exp042-trueclasses/, report + l138-trueclasses.json + l138-strata.json + l138-bars-l34.json) — THE OPEN L2 QUESTION ANSWERED: YES, one T1∪T3 sip flag changes (fold-a2-s2 out-of-pocket → structural-in-pocket); NO bar verdict changes; the honest negative stands

λ138 re-implemented the orchestrator's exact sampling-free
second-difference test (the TRUE standard) and REPRODUCED the
committed battery outputs exactly (F0: 0 failures — t14-battery.txt
and ctl-battery.txt line-for-line, the 8/14 flat-rich set, 33/94,
fold-a0-s0's both-walls-CK-const; ε-robustness falsifier passed at
crossing/8; no floats in the decision path). The full 45-net
corrected table and every derivation live in the λ138 lane; the
frozen exp-042 records stay tainted-labeled, never retro-edited.

**The L2 answer (the open item above is now closed)**:

1. **fold-a2-s2: out-of-pocket → STRUCTURAL-IN-POCKET.** All 10
   walls are truly CK-const (its 3 recorded-SHEAF walls are
   zero-and-nonzero walls whose fired subsegments share one jump —
   the battery README's fired-only rule; its 5 recorded
   NO-SEG/DEAD walls are under-detected CK walls), and it HAS
   exact pocket flat cells (5 zero-gradient cells on the ±2 box,
   26 on ±4 — verified by exact f evaluation, never the pattern
   table). The T1∪T3 sip fraction is **2/14** (fold-a0-s0 +
   fold-a2-s2), not 1/14.
2. **fold-a0-s0's sip classification STANDS** (orchestrator-verified
   and re-verified by λ138).
3. **xor4-a0-s0 (T2, descriptive): out-of-pocket → sip** (all 4
   walls truly CK-const). Control: NO sip net under either OFFBOX
   reading (rnd-a0-s2 functional-affine → mixed; rnd-a2-s1 mixed →
   out-of-pocket).

**Bars re-read from TRUE classes, exactly as frozen**: BAR-1
2/14, still far below ≥ 2/3 → STILL FALSIFIED — H008 stays parked
with the negative-leaning mixture; BAR-2 2/14 > T4's 0/7 → HOLDS
(wider margin than the recorded 1/14 > 0/7); BAR-3: control CK-wall
fraction 33/94 (the battery's fired-only rule) and 23/94 (the
census-strict all-sampled-equal rule applied to the exact
subsegments) — BOTH < 1/2 → HOLDS, convention-robust. Falsifiers
A/B/C: all unchanged (none trigger).

**Descriptive corrections propagated**: non-collapsed sheaf-net
counts bump 3/7 → **4/7**, xor4 4/7 → **2/7** (the λ132-corrected
numbers were SHEAF↔CK-tainted); learned-subset (mse < 0.1) sip
rate 1/10 → **2/10**; collapsed counts unchanged. H019's
per-notion flat rates under TRUE classes: concurrence-point 8/14
(unchanged, third independent route), constant-cell 12/14
(confirmed exactly; λ94's z1 counts match λ138's exact flat-cell
counts on every covered net), pocket-restricted 1/14 → **2/14**,
and fold-a2-s2 sits in ALL THREE notions at once — the H019
landing layer's disjointness/scope sentences need their own dated
correction (REFERENCED AS PENDING — λ138 did not touch H019, per
the mandate).


---

## DATED ERRATUM (2026-11-21 late night; at the udeep re-census's landing — the orchestrator's staged post-repair probe, pre-committed bars, commit a155f36) — the unbiased depth-2 cohort's census numbers are corrected; the qualitative conclusion is UNCHANGED

The cohort census recorded above ("83 walls total — CK 7 (8.4%),
SHEAF 75 (90.4%), DEAD 0; all-CK nets 1/20") was measured with the
PRE-REPAIR region machinery: 4 of the 24 cohort nets did not build
at all (nets 2, 3, 16, 17 — the loud f_B≠pieces failures), and 3 of
the 20 survivors carried corrupt regions (nets 5, 6, 10 — the
certified misroutes). The staged re-census (pre-committed both-way
bars, run after the λ97 repair landed and passed its second hand):

- **POST-REPAIR BAR: PASSES** — all 24 nets build (the 4 baseline
  skips included — the repair fixed their builds, consistent with
  G-140's census-side closure of all 140 skips), and every net has
  ZERO grid fails on the [−2,2]² step-1/4 exact grid, including the
  certified-corrupt 5, 6, 10.
- **The corrected census (all 24 nets, 0 skips, 98 walls)**:
  **CK 8 (8.2%), SHEAF 89 (90.8%), DEAD 0; all-CK nets 1/24** —
  the in-pocket net is net 6 (W=2, both walls CK), now verified on
  a CLEAN build (it was one of the corrupt-region nets pre-repair,
  so its in-pocket status is now clean-verified rather than
  corrupt-region-read).
- The skip-set delta (4 → 0) is repair-consistent (descriptive,
  adjudicated per the staging note).

**The interpretation layer's conclusions are UNCHANGED and now
clean-verified**: depth-2 bias-free ⟹ sheaf GENERIC (90.8% of
walls); the closeness to the biased LCG cohort tightens slightly
(8.2/90.8 vs 8.5/91.5); the census-level CK/sheaf label regime
remains DEPTH-governed, not bias-governed; the l.488 inference
("the regime is SHEAF — today's unbiased-cohort census: 90.4%")
reads with the corrected 90.8%. The CRITIC-PROTOCOL registration
occurrence of the old numbers is historical; this erratum is the
authority.
