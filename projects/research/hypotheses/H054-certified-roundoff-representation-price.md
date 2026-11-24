# H054 — The certified numerical price of representation: dense net vs. canonical region form at matched fixed-point precision (embryonic; scan verdict SCOPED-NOVEL)

**Status:** P1 REGISTERED (skeleton frozen 2026-11-23,
audits/h054-roundoff-representation-price/skeleton.md — bars before
instrument; the embryonic record and scan stand as registered;
see the P1 registration section at the tail). Family: NUMERICAL ANALYSIS / backward
error — outside the exact-representation family (§28 rule 14;
the currency is certified evaluation accuracy, not a new exact
representation). Rule-16a scan LANDED 2026-11-23 (queries
phrased from the claim; abstracts verified first-hand):
verdict **SCOPED-NOVEL** — rounding-error analysis of neural
network forward passes is an active line (deterministic +
probabilistic, componentwise condition numbers, mixed
precision), but it analyzes ONE representation (the dense
parameter form); the certified COMPARISON of two exact
representations of the SAME function as evaluation
procedures — the representation as the unit of error
analysis — is unoccupied. NOVELTY-SCAN-LOG entry booked
alongside this record.

## Plain-language question (§30 rule 22)

**"Evaluating the same function through its dense parameter
form versus its canonical region form at the same fixed-point
precision: which evaluation path commits less CERTIFIED
rounding error — and is the error governed by representation
structure (piece count, term magnitudes, composed-activation
depth, comparison-to-wall conditioning) rather than by the
arithmetic alone?"** Goal property: COMPUTE (accuracy at
matched precision — a compute-axis property of the
REPRESENTATION; exp-024 falsified the speed leg at trained
scale, but certified numerical accuracy at matched precision
has never been measured anywhere in the programme). Scale:
toy (corpus nets; exact rational ground truth; minutes-class).

## Prior work and the honest novelty position (scan
2026-11-23; abstracts verified first-hand)

1. **Higham's backward-error / condition-number framework
   ("forward error ≲ condition × backward error" + the
   Accuracy and Stability monograph).** The rule that makes
   the comparison well-posed: both representations evaluated
   at matched precision against exact rational ground truth.
   DELTA: framework for algorithms on a GIVEN
   representation; the cross-representation comparison of
   exact twins is the new unit.
2. **Beuzeville et al., "Deterministic and probabilistic
   rounding error analysis of neural networks"
   (hal-04663142).** Backward error analysis of the dense
   forward pass. DELTA: one representation; no
   alternative-representation comparator.
3. **arXiv:2503.15568 — mixed-precision accumulation guided
   by componentwise forward error analysis (inner-product
   condition numbers per component).** DELTA: precision
   scheduling WITHIN the dense form; the question "which
   representation" never arises.
4. **Fixed-point NN code generation (ACM 3563945) + the
   quantization line.** DELTA: quantized training/inference of
   the dense form; the region form as an evaluation procedure
   is absent.
5. **In-repo:** H049-P1 (the LOSSY-storage currency: weights
   beat the complex as a code object, complex brittle under
   entry quantization — a different axis: this record's
   currency is exact-function EVALUATION error, both
   representations decoded exactly, only the arithmetic
   rounded); H045 (exact-regime bits); NOTE-6 (the
   trained-scale boundary); H031/H032 (the pricing
   discipline both arms must follow — every constant
   charged).

**The unclaimed delta:** per-net certified evaluation-error
profiles of two exact representations of the SAME function at
matched fixed-point precision (exact rational ground truth;
certified per-point error over the standard grid; both arms
charged every constant — storage of the region form's wall
list, the point-location comparisons, and the dense form's
composed-activation accumulation chains all counted). The
crisp candidate laws: (a) the region form's error scales with
per-piece term magnitudes (no composed activation
accumulation — one affine map after selection); (b) the
dense form's error scales with layer-composition depth;
(c) HONEST RISK FACTOR (stated at registration, per §9
discipline): the region form pays a point-location BRANCH —
a query landing ε-close to a stored wall misclassifies the
piece and commits a JUMP error (a discontinuity), where the
dense form degrades gracefully; the measured question is
which effect dominates and whether a certified hybrid (dense
near walls, region interior) exists.

## Decision relevance (§30 rule 21) and falsifiers

The outcome changes the compute-leg decision: if the canonical
form wins certified accuracy at matched precision, the
canonical object acquires a compute property (beyond storage
+ interpretability) and the trained-scale numerical leg
becomes a user-gated candidate with a toy-scale law behind it;
if the branch risk dominates and no hybrid rescues it, the
region form is recorded as a STORAGE/INTERPRETABILITY-only
artifact and the compute leg stays with exp-024's
falsification. Falsifier (kills the representation-matters
premise): certified error profiles within arithmetic noise
across the corpus at every tested precision. Kill/park: park
with the null if no law; the corpus and instrument freeze.

**No instrument exists at this commit; fires only through a
full preregistration (bars before instrument; RED controls
mandatory on the branch-misclassification class — a
near-wall query where the region form provably jumps while
the dense form stays within its accumulation bound; fires
behind the heavy queue).**

## P1 registration (2026-11-23; skeleton frozen at
audits/h054-roundoff-representation-price/skeleton.md, bars
frozen pre-instrument)

The preregistration landed with no executor in existence; the
instrument + smoke fire behind the heavy queue (after H052-P1's
registered fire). The hand-verification pass that preceded the
freeze sharpened the record's honest risk factor into a testable
arithmetic dichotomy and fixed the comparison's well-posedness
(skeleton §0, dated, never silent): (1) MATCHED QUANTIZED INPUT
— both arms receive the same R_p(x) and the ground truth is
f_true(R_p(x)), so the shared input-quantization term cancels
and the measured error is purely each representation's
EVALUATION-PROCEDURE error; (2) "decoded exactly, only the
arithmetic rounded" made operational — constants stay exact,
every operation RESULT rounds to p fractional bits (half-ulp
ties toward +∞, deterministic R_p), comparisons are exact
tests on p-bit values; (3) the BRANCH-JUMP RISK is
coefficient-arithmetic-DEPENDENT, not universal — with exact
constants and per-op rounding a wall comparison can flip only
when the form value lands within half an ulp of 0, which
requires non-p-bit constants: the dyadic-constant six (4
ν-nets, pencil, pencil2) are structurally flip-IMMUNE at every
p, the trained trio carries the bimodality law — the census
asserts the dichotomy; (4) depth is FIXED corpus-wide (2 hidden
layers) — the accumulation law is measured honestly as the
ulp-scaled constant C_dense(net) vs unit count, and a
cross-depth leg is a P2 gate, not claimed at P1; (5) the
fp-location no-match fallback is conceded exact location,
counted, never silent.

Frozen design in brief (skeleton §2–§8 is governing): grid
65 × 65 exact rationals; precision ladder p ∈ {4, 8, 12, 16};
arms = the dense per-op-rounded forward chain vs the fp
point-location + one-affine-term chain (both over the same
H049 stored code objects, H052's f_eval ground truth, S0-gated);
census = fp-located vs exact-located cell per point (flips,
value jumps, max jump, no-match count, and the flip band
distance d(p) — the hybrid datum); seven legs incl. hand-pinned
R_p literals, the RED branch control (a flip MUST be found on
each trained net at p = 4, with the dense arm's error at the
flip point ≤ 2× its net-wide max — the graceful-degradation
contrast), the immunity assert (zero flips on the dyadic six —
a flip there is a finding ⇒ X-path first), and P-DET. Bars:
W-H54 = the certified table + four laws (one-affine-map
interior bound, C_dense > C_region everywhere with the trained
trio strictly larger, bimodality ≥ 100× on the trained trio,
zero-flip dichotomy) ⇒ the HYBRID (dense within d(p) of stored
walls, region interior) recorded as the validated compute
protocol; K-H54 = the null (profiles within 2× everywhere, no
bimodality) ⇒ representation does not govern evaluation
accuracy ⇒ the compute leg stays exp-024-falsified, region form
confined to storage/interpretability, park with the null;
X-H54 = any leg failure, any float in the exact path, any
silent fallback or protocol change.
