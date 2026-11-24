# λ146 — FIRING-DECISION MEMO for the orchestrator

**H011 surrogate-freeze prereg draft — adjudication input only.**
The decision (FIRE / HOLD / PASS, and the queue placement) is the
orchestrator's. The draft: `PREREGISTRATION-H011-DRAFT.md` (same
directory). Half a page, honestly.

## The prior

Weak but alive — by the seed record's own pre-registered branch
structure, not by hope. Exp-042 (adjudicated through λ138) landed
the NO-tilt branch: BAR-1 measures 2/14 on non-collapsed T1∪T3,
nowhere near ≥ 2/3; falsifier A's spirit is nearly realized — the
pocket looks like a training REPELLER at this scale. The seed
record's counter-consideration is genuine, though: an intervention
can work without a natural tilt (SGD not drifting somewhere does
not prove the somewhere is unreachable by directed pressure), and
the T1–T3/T4 differential survives as the built-in control. Also
genuinely weakening: the H008 notes' architecture-dominance
argument (NRS E.2/E.3) partially explains nulls at this scale, and
the pocket is a measure-tiny, depth-governed stratum (8–9% of walls
CK even unbiased). A positive here is the programme's highest-value
trained-side datum (the goal's success criterion literally wants
this intervention leg); the negative is still informative — it
would show the pocket repels even directed pressure, sharpening
exp-042's interpretation per the seed record's own words.

## Surrogate-drift risk ranking (the experiment's central threat)

1. **Crease-line invisibility (HIGH).** The frozen surrogate anchors
   only the h1 first-layer hyperplanes — the one stable,
   differentiably-parametrized anchor set. Sheafness living on
   crease lines is invisible to the penalty; a net can be
   perfectly penalized yet fail to land. This is the most likely
   cause of a valid-coupling-but-no-steer outcome.
2. **Float-to-exact gap (MEDIUM-HIGH).** Steering happens in
   float64; the instrument reads the 1/256-rationalized net. Near-CK
   float walls can read SHEAF after rationalization. Bounded by the
   G-2 drift gate (≤ 1/16), not eliminated.
3. **Unrecorded-crease ε-mixing during training (MEDIUM).** The
   safe-ε rule can't see creases mid-training, so jump estimates
   can be polluted exactly where the depth mechanism makes them
   interesting.
4. **Soft- vs fired-only masking (LOW-MEDIUM).** The δ = 1e-4 soft
   mask mirrors the fired-only rule; mismatch is possible on
   zero-and-nonzero walls (the λ138 fold-a2-s2 class).
5. **Penalty-box vs data-box asymmetry (LOW).** By design (the
   surrogate steers on ±4, where the instrument reads); declared.

The guard is structural, not hopeful: BAR-SV reads the EXACT
instrument FIRST, and its failure fires the drift guard — the
surrogate is reported non-valid and NO pocket-landing claim is
made. The experiment cannot launder a broken instrument into a
positive claim.

## Cost

≈ 270 CPU-min mean-anchored (4.6 CPU-h), ceiling 540 CPU-min with a
pre-committed two-step descope ladder; one hours-scale serial slot —
comparable to exp-042's realized 411 CPU-min, dominated by R.build
(148.7 s/net mean, 4,046 s tail). Training itself is trivial
(< 7 s total). Well within the queue's heavy class.

## Recommendation: **FIRE** — at the serial-queue tail (the next
hours-scale slot after exp-044, in queue order, never jumping)

Reasoning: (a) decisive both ways — every bar has a pre-committed
registrable negative, and the drift guard makes the worst outcome
an honest instrument finding rather than wasted compute; (b) the
cost is one moderate hours-scale slot; (c) the positive payoff is
the goal's own success-criterion leg (trained nets canonical AND
compact by construction — nothing else queued or posed touches
it); (d) the freeze discipline (this draft + the orchestrator's
amendments at promotion) removes the seed record's central worry —
the surrogate is pinned, the validation bar runs first, and the
dose-response flatline park rule is inherited. The one condition I
would attach: the run is worth its slot ONLY with BAR-SV enforced
as a hard gate — if the orchestrator's adjudication weakens §4.1,
my recommendation drops to HOLD, because without the validation
gate the experiment's central threat is unguarded.
