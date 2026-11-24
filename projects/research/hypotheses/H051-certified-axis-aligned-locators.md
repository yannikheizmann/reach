# H051 — The certified price of axis-aligned interpretability: TREPAN-style locators vs the exact complex (embryonic; scan verdict SCOPED-NOVEL)

**Status:** EMBRYONIC (registered 2026-11-23; §28-C generation
batch, record 3 of 3). Family: LEARNED SURROGATES / pedagogical
tree extraction — outside the exact-representation family (§28
rule 14). This is the arc-closure record: the user's original
decision-tree inspiration, now priced honestly against the
programme's certified complex. Rule-16a scan LANDED 2026-11-23
(queries phrased from the claim: "decision tree distillation
fidelity"; "TREPAN born-again trees"; sources.md checked — the
tree-extraction line is ALREADY in sources.md at [A-06]/[A-07]/
[A-09]/[A-10]/[A-11]): verdict **SCOPED-NOVEL** — the
pedagogical-tree literature measures SAMPLED fidelity on data
distributions; the certified sup-norm, whole-box, exact-
arithmetic comparison of axis-aligned locators against the
exact complex — pegged to the measured information bound — is
unclaimed. NOVELTY-SCAN-LOG entry booked alongside this record.

## Plain-language question (§30 rule 22)

**"The exact point-location tree over a net's region complex
uses oblique (arbitrary-angle) halfplane tests and measures
exactly ⌈log₂ #cells⌉ deep (H048-P2: information-optimal). The
axis-aligned decision tree is what the interpretability field
actually hands to humans — but its quality is always reported
as sampled fidelity on a dataset. Question: on the toy corpus,
what is the CERTIFIED worst-case error and depth of the best
axis-aligned locator for each net at error budget ε — i.e., the
exact price, in depth and in certified error, of restricting
tests to human-readable axis-aligned splits? Does a clean
depth-premium law in the wall angles exist?"** Goal property:
INTERPRETABILITY (can the human-readable artifact be
certified, and at what measured cost). Scale: toy (corpus
nets; minutes-class exact computation).

## Prior work and the honest novelty position (scan
2026-11-23; sources.md already carries the tree line; new
entries verified at the abstracts)

1. **TREPAN (Craven–Shavlik, NeurIPS 1995 / Machine Learning
   1996) — [A-06] in sources.md.** Oracle-queried tree
   extraction from trained networks; fidelity measured on data
   distributions. The founding paradigm. DELTA: sampled
   fidelity; no certified sup-norm over the input box; no
   information-theoretic depth peg.
2. **TREPAN Reloaded (Guidotti et al. 2019, arXiv 1906.08362)
   + the continuous-oracle TREPAN variant (Mouring 2011).**
   Modernized extraction, ontology-aided; fidelity still
   sampled. DELTA: same paradigm, same gap.
3. **Nguyen–Kasmarik–Abbass 2020 — [A-07] in sources.md.**
   EXACT tree representations of networks (the
   exact-representation pole of the tree line). DELTA: exact
   trees are not the interpretability artifact in question;
   this record prices the APPROXIMATE axis-aligned pole
   against the certified complex.
4. **Born-again decision trees (Vidal–Schiffer 2020) — [A-10]
   in sources.md; soft decision-tree distillation (2017).**
   Distillation with sampled fidelity. DELTA: no certified
   error, no exact-arithmetic evaluation.
5. **In-repo:** H048-P2 (the ⌈log₂ #cells⌉ measured bound this
   record uses as the peg); NOTE-9's certified-ε three-rung
   law and H033 (the certified-ε machinery re-pointed here
   from parameter perturbation to tree surrogates); H024
   (point-location evaluation).

**The unclaimed delta:** certified sup-norm tree-vs-function
error on the WHOLE box, exact rational arithmetic, evaluated by
the same instrument that certifies the complex — with depth
reported against the measured information bound. The crisp
candidate law: each oblique wall of angle θ to the nearest
axis forces an axis-aligned locator into a staircase of
~⌈1/tan θ⌉-class splits to hold certified error ε, so the
depth premium over the oblique optimum is a function of the
wall-angle spectrum — measurable exactly at toy scale.

## Cheapest informative test (probe design sketch; no
## instrument exists yet)

For each corpus net and ε ∈ {1, 1/2, 1/4, 1/8, …}: build the
optimal axis-aligned refinement tree (split axis-aligned until
every leaf's certified function error ≤ ε — leaf error computed
exactly by the certified-ε machinery over the leaf's rectangle),
measure depth/size; compare against the exact oblique tree's
⌈log₂ #cells⌉; regress the premium against the wall-angle
spectrum. Also the ε→0 behavior: does the premium diverge on
oblique walls (predicted: yes — exactness demands oblique
structure, the F-A thesis in miniature)? Minutes-class per net.

## Support / weaken / refute (rule 21: the outcome changes a
## decision)

- **W (support):** the angle-premium law lands in closed form
  → DECISION: certified interpretability has a measured price
  schedule; axis-aligned surrogates ARE certifiable at toy
  scale, and the price is readable off the wall geometry.
- **K (weaken):** premium present but no clean angle law (e.g.
  term-interaction dominates) → still decision-changing: the
  price exists but must be computed, not estimated.
- **Refute-as-a-contribution:** the certified-ε machinery
  cannot evaluate axis-aligned leaf rectangles exactly (it
  should — rectangles are boxes; if not, that is itself an
  instrument bug to fix, not a finding).

## Failure cases and honest risks

Nets with only axis-aligned walls should show NO premium (the
law's null control). Nearly-axis-aligned walls (tiny θ) probe
the staircase blowup honestly. No claim beyond toy scale; no
claim that sampled-fidelity trees are useless (the paradigm is
mature and acknowledged); no human-subject interpretability
claim — the record prices CERTIFIABILITY, not readability.

## Binding riders (from the scan; a prereg must carry all)

1. Mandatory citations: TREPAN [A-06] (both 1995 and 1996
   versions), TREPAN Reloaded + Mouring 2011, Nguyen–Kasmarik–
   Abbass [A-07], Vidal–Schiffer [A-10], soft-tree distillation
   (2017); the sampled-fidelity paradigm is acknowledged as the
   mature prior — the record's delta is the certified
   evaluation, never "we invented tree extraction".
2. All error numbers are certified sup-norm over the whole box;
   sampled fidelity numbers may appear only as clearly-labeled
   context, never as evidence.
3. The ⌈log₂ #cells⌉ peg is cited to H048-P2's measured
   results, not re-derived.
4. Scope: toy corpus; the ε→0 divergence prediction is stated
   as a prediction, not assumed.

## Line of sight (§30 rule 25)

This unit moves the INTERPRETABILITY goal at its origin: the
programme began from "networks as decision trees"; this probe
measures, in certified terms, exactly what the human-readable
axis-aligned tree costs against the exact structure — the
honest scale limits of the founding analogy. Toy scale;
minutes-class; the certified-ε and complex machinery are
directly reusable.


## REGISTRATION — H051-P1 (2026-11-23; bars frozen BEFORE any
## instrument exists)

Unit P1 registered: the certified dyadic-greedy axis-aligned
locator vs the exact oblique complex on the frozen 9-net H044
universe — frozen ε ladder {8, 4, 2, 1, 1/2, 1/4, 1/8, 1/16,
1/64, 1/256, 0} with a 2¹⁴-leaf node budget (budget exhaustion
reported as EXACTNESS-NOT-REACHED, never trimmed), the
center-anchor affine leaf predictor, exact certified leaf
errors via the H049-P1 rectangle∩cell pattern, the oblique peg
⌈log₂ #cells⌉ recomputed live, and the wall-geometry spectrum
(obliqueness + offset-dyadicity) per net. Frozen W/K/X bars +
pinned hand controls at:
**audits/h051-axis-aligned-locators/skeleton.md**. The unit's
decision: whether the human-readable axis-aligned surrogate
can be certified at toy scale and at what measured depth
premium per wall-geometry class. No instrument exists at this
commit; smoke before the registered fire.

## ADJUDICATION — H051-P1 (2026-11-23, first-hand from
## results-h051p1.json against the frozen skeleton.md bars)

VERDICT: **K-H51 FIRES (as pre-stated); W-H51's datum table
lands complete; NO X-H51 falsifier.** All §5 legs green
(pinned in-cell-zero / straddle-positive controls; peg =
⌈log₂ #cells⌉ recomputed exactly; dyadic area checks at every
halting; budget honesty — exhaustion reported as
EXACTNESS-NOT-REACHED, never trimmed); P-DET: both passes
byte-identical; every number an exact Fraction; cpu 18919.8s
over both passes.

The measured law (the certified price of axis-aligned tests):

- **Wall COUNT is free; wall OBLIQUITY is everything.**
  tr-bump-a0-s0: 14 walls, ALL axis-aligned ⇒ certified
  exactness (ε = 0) at depth 0. pencil2 (axis-aligned walls):
  depth 2. All four ν-nets (axis-aligned): depth 1.
- **A single 45° wall already breaks bounded-depth
  certified exactness.** pencil (2 cells, ONE oblique wall):
  EXACTNESS-NOT-REACHED at the 2¹⁴-leaf budget for EVERY
  ε ≤ 1/2 (the pure staircase; the ε = 0 frontier min error is
  an exact positive rational ~2^-16381 — the wall is
  approachable but never dyadically resolvable).
- **Trained oblique complexes inherit the price.**
  tr-bump-a1-s0 (16 cells): XNR for every ε ≤ 1/8;
  tr-bump-a2-s1 (17 cells): XNR for every ε ≤ 1/8. Meanwhile
  the oblique point-location peg stays ⌈log₂ #cells⌉ ≤ 5 —
  the exact-complex locator is logarithmic; the
  human-readable axis-aligned surrogate cannot be certified
  exact at ANY bounded dyadic depth on these complexes.

Booked as the founding analogy's honest scale limit
(interpretability currency, toy scale): axis-aligned
decision trees — the artifact the field hands to humans —
carry a certified-exactness cost that is infinite in depth
(justifying the ε-approximate regime) on oblique complexes
and zero on axis-aligned ones, with the geometry-law verdict
read directly off the exact table. Parked per the K-bar with
the measured divergence rate in the JSON (per-ε depth/leaf
table, exact frontier errors).
