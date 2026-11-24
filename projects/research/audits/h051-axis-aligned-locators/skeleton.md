# H051-P1 skeleton — the certified price of axis-aligned
# interpretability: the dyadic-greedy axis-aligned locator vs
# the exact oblique complex

Registered 2026-11-23 (embryonic record:
hypotheses/H051-certified-axis-aligned-locators.md; scan
verdict SCOPED-NOVEL, NOVELTY-SCAN-LOG 2026-11-23, batch
record 3 of 3). Bars FROZEN at this commit; no instrument
exists yet. Registration precedes the probe per the
preregistration discipline.

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "The exact point-location tree
over a net's region complex uses oblique halfplane tests and
measures exactly ⌈log₂ #cells⌉ deep. The axis-aligned
decision tree is the artifact the interpretability field
actually hands to humans, but its quality is always reported
as sampled fidelity. Question: on the frozen 9-net universe,
what is the CERTIFIED worst-case error and depth of the
canonical dyadic-greedy axis-aligned locator at error budget
ε — the exact, measured price of restricting tests to
human-readable axis-aligned splits — and how does the depth
premium over the oblique peg depend on the wall geometry
(obliqueness and offset dyadicity)? Can the axis-aligned tree
be certified EXACT (ε = 0) at bounded depth at all?"
**Goal property:** INTERPRETABILITY (the arc-closure
measurement: the founding decision-tree analogy priced in
certified terms). **Scale:** toy (the frozen 9-net H044
universe; minutes-class exact computation). **Decision the
outcome changes:** whether the human-readable surrogate can
be certified at toy scale, and at what measured depth premium
per wall-geometry class — today unknown, after this unit a
measured table; the "interpretable ⇒ approximate, sampled-
fidelity only" default gains its certified counterpart.

## §2 Frozen universe and machinery (reused verbatim)

The 9 nets of H044's `load_universe()` (4 ν + 3 trained
tr-bump + pencil + pencil2), box [-2,2]², exactly as in
H049-P1 (audits/h049-rate-distortion/h049p1_probe.py's
loader, committed 0eef35b). Machinery reused verbatim:
H048-P2's clip_halfplane / poly_area2 / net_cells; H049-P1's
cell_terms (exact per-cell affine terms) and its
rectangle∩cell certified-error pattern (clip the leaf
rectangle by true-cell forms; vertex maxima of the affine
difference; exact Fractions throughout). The oblique peg per
net: ⌈log₂ #cells⌉ with #cells recomputed live by net_cells
(self-contained; must equal H049-P1's committed n_cells).

## §3 The tree protocol (FROZEN — the canonical dyadic-greedy
## axis-aligned locator)

- **Leaf predictor (anchor rule):** each leaf rectangle R
  predicts the affine term t_anchor of the true cell whose
  closure contains R's CENTER point (canonical cell order;
  wall-coincident centers resolve to the first cell in
  order). The certified leaf error = sup over R of
  |f − t_anchor|, computed exactly: clip R by every true
  cell's forms; on each nonempty piece the difference
  (t_cell − t_anchor) is affine; its max of |·| sits at the
  piece's vertices. (This is H049-P1's certified_error with
  the rectangle replacing the box.)
- **Split rule:** at each leaf, the two candidate MIDPOINT
  splits (x-mid, y-mid). Evaluate both children's certified
  errors exactly; choose the split minimizing the MAX child
  error; ties break to the x-split. Deterministic,
  reproducible, no lookahead: the CANONICAL dyadic-greedy
  tree — an upper bound for the optimal axis-aligned tree,
  never claimed optimal.
- **Halting:** a leaf is finished when its certified error is
  ≤ ε (for ε > 0) or EXACTLY 0 (the ε = 0 leg: error 0 iff
  every piece's affine difference vanishes identically on
  the piece).
- **ε ladder (FROZEN):** ε ∈ {8, 4, 2, 1, 1/2, 1/4, 1/8,
  1/16, 1/64, 1/256, 0}. Node budget: 2¹⁴ leaves per net per
  ε-leg (the ε = 0 leg may exhaust it — that outcome is
  reported as EXACTNESS-NOT-REACHED, the honest K datum,
  never silently trimmed).
- **Wall-geometry spectrum per net:** for each wall (a, b, c),
  obliqueness := min(|a|, |b|) / max(|a|, |b|) ∈ [0, 1]
  (0 = axis-aligned, 1 = 45°), and offset-dyadicity
  (whether the wall's axis-intercepts are dyadic rationals).
  Reported alongside the premium.

## §4 Measured quantities (per net, per ε)

Greedy depth (max leaf depth), leaf count, certified max
leaf error at halting (must be ≤ ε; the achieved value
reported), the premium = depth − peg and depth/peg, the
oblique peg ⌈log₂ #cells⌉, and the wall-geometry spectrum.
The qualitative law to test: the depth premium at ε = 0
grows with wall obliqueness and non-dyadic offsets, while
nets with only axis-aligned dyadic-offset walls (the ν
family, pencil2) show near-minimal premium (the null
control), and pencil (45° single wall) isolates the pure
staircase cost. DIRECTION IS THE RESULT; no direction is
assumed in the bars.

## §5 Legs (any leg failure = X-H51)

1. **Pinned hand control (ε = 0):** on a leaf rectangle
   entirely inside one true cell, the certified leaf error is
   EXACTLY 0 (the anchor machinery's identity case); on a
   leaf straddling a wall between two cells with distinct
   terms, the error is EXACTLY > 0. Both pinned on pencil at
   the smoke stage.
2. **Peg consistency:** the recomputed per-net #cells equals
   H049-P1's committed n_cells for all 9 nets.
3. **Coverage:** at every halting, the leaf rectangles tile
   the box exactly (dyadic partition — area-sum = 32 and
   pairwise-disjoint by construction; asserted).
4. **Budget honesty:** an exhausted ε = 0 leg reports
   EXACTNESS-NOT-REACHED with the budget leaf's minimum
   error; never trimmed, never booked as certified.
5. **P-DET:** fully deterministic; second pass
   byte-identical (timings excluded).

## §6 Bars

- **W-H51 (the decision datum):** for every universe net and
  every ε in the ladder, the greedy tree halts within budget
  (or reports EXACTNESS-NOT-REACHED honestly), all §5 legs
  green, and the per-net premium table (depth vs
  ⌈log₂ #cells⌉ vs the wall-geometry spectrum) is decidable
  from exact data — the certified price of the axis-aligned
  surrogate becomes a measured table and the geometry-law
  verdict (monotone in obliqueness/offset-dyadicity vs the
  null control) is stated from the table, whichever way it
  points.
- **K-H51 (weaken/park):** the ε = 0 leg cannot certify
  exactness within the 2¹⁴ budget on the oblique-wall nets
  while the oblique peg stays ⌈log₂ #cells⌉ — the honest
  interpretability price: certified-exact axis-aligned
  surrogates do not exist at bounded depth for oblique
  complexes (the staircase blowup made exact); park with the
  measured divergence rate (min leaf error vs depth).
- **X-H51 (falsifiers):** ANY §5 leg failure; any leaf error
  booked above its halting bound; any sampled/floating-point
  number in the measurement; any silent budget trim. Any X ⇒
  no adjudication; diagnose first-hand, dated amendment,
  re-smoke, clean re-fire.

## §7 Smoke (before the registered fire)

pencil + pencil2 + ν-1|-7|0 at ε ∈ {1, 1/16, 0}: pinned
controls (§5.1), peg consistency (§5.2), budget honesty on
pencil's ε = 0 leg (the pure 45° staircase — expected deep
but within budget; if it exhausts, that is DATA, and the
smoke still passes if reported honestly). All legs green
before the full ladder fires.

## §8 Outputs

results-h051p1.json (per net: per-ε rows — depth, leaves,
achieved max error or EXACTNESS-NOT-REACHED, premium, peg;
the wall-geometry spectrum; legs; P-DET flag) + run output.
Adjudication first-hand from the JSON against these frozen
bars; one LEDGER line at booking; commits ≤ 3 sentences
(rule 23).
