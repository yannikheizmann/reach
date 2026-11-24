# Exp-002b Analysis

Date: 2026-11-16 · Exact arithmetic (Fraction) for all representation claims ·
float64 numpy only for training · Raw data: `results/results.json`;
mechanism data: output of `diagnose_collisions.py` (this directory).

## Verdicts against pre-registered predictions (README.md)

- **PR2c (construction validation): CONFIRMED, 24/24.** The level-wise DADD
  construction reproduces brute-force distinct output maps on every net,
  including the 3-hidden-layer architecture (`PR2c_check…=True` everywhere).
  Joints ≤ brute full patterns, with the difference exactly accounted for by
  state conflation (see mechanism below).
- **PR2a (exact merging ≈ none on trained nets): HALF-REFUTED, in the
  informative direction.** Level 1→2 merge ratios are exactly 1.000 on all 24
  nets (trained and random). Deeper levels show real exact merging in trained
  nets: 0.930–0.941 at L3 of 2-hidden-layer nets, **0.647–0.841 at L3/L4 of
  3-hidden-layer trained nets**, vs 0.806–1.000 for random controls. The two
  sub-90%-accuracy nets are excluded from interpretive claims (flagged), but
  show the largest confluence (0.353 at L4), consistent with the mechanism
  below (underfitting ⇒ larger dead regions).
- **PR2b (approximate-redundancy gap): REFUTED, surprising.** 6-significant-
  digit state clustering collapses nothing anywhere
  (`approx_over_exact = 1.000` on all 54 level-reports). Trained-net states
  are numerically well-separated; the redundancy that exists is *exact and
  structural*, not a 6-digit near-miss. (Pre-registered "brittleness" story:
  wrong — float64 training did NOT produce near-colliding states.)

## Mechanism (measured, not speculated — `diagnose_collisions.py`)

**Dead-branch confluence explains 100% of the observed exact merging.**
For the all-inactive pattern s = 0 of layer l:

  transition(σ, 0) = (W_{l+1}·diag(0)·M, W_{l+1}·diag(0)·v + b_{l+1})
                   = (0, b_{l+1})   — independent of σ.      (P4, trivial)

Group-level diagnosis on 4 nets showed each level's single colliding group is
the all-inactive group. **Population verification (`verify_deadbranch_all.py`,
exact arithmetic, ALL 24 nets / 54 levels): the identity
`states = joints − dead_joints + [dead_joints > 0]` holds exactly everywhere**
(`results-deadbranch.json`, `all_identity_ok=true`) — since the identity can
only hold when no *other* colliding group exists, dead-branch confluence is
100% of exact merging on the full population. No zero weight columns/rows
exist in any diagnosed net — the mechanism is *not* dead-at-output units.

Function-level meaning: on the (typically disconnected) union of regions
where the last hidden layer is fully inactive, the network computes the
single constant `b_out`. Extraction *trees* (Aytekin 2022; RENTT 2025)
duplicate that constant once per dead region; the DADD shares it once —
trained nets have larger/more numerous dead regions (negative biases), hence
merge more; underfit nets merge most.

## Consequences for H001 (→ decision D008)

1. **C2 (compression via state merging) in its strong form: refuted at toy
   scale.** Exact merging is structurally capped at one confluence point per
   layer (plus the forced dead chain); nothing near exponential sharing
   exists in float-trained nets, and there is no approximate sharing at the
   6-digit level either. Recorded as a negative result with full mechanism.
2. **What survives and is now sharper:**
   - The dead-branch terminal (0, b_out) is a *function-level* invariant
     ("default output on dead regions") — a genuine interpretability object
     that tree representations cannot share.
   - **C1 (canonicity modulo gauge) becomes the central H001 claim**: state
     merging is gauge-covariant, feasible-pattern structure is gauge-invariant
     under positive rescaling + within-layer permutation, so the merged DADD
     is a plausible canonical function certificate — exactly the gap TADS
     explicitly declines to fill ("we cannot guarantee canonicity";
     VERIFY-001, Claim 3).
   - P4 (dead-branch confluence) is a micro-theorem (proof above) worth
     stating in H001: it is *lossless* and *architecture-independent*.
3. **Next experiment (exp-003, pre-registered next):** gauge-canonicity —
   apply random positive rescalings + within-layer permutations to nets,
   rebuild DADDs exactly, and test isomorphism (a positive result supports
   C1; a witness of non-isomorphism is a concrete obstruction to publish in
   the record). Then engage TADS's anti-canonicity argument mathematically.

## Limitations
- Toy scale (≤12 hidden units, d=2, 2–3 hidden layers, 2 tasks, 2 seeds);
  exact merging beyond dead branches could still appear at larger scale —
  but nothing in the data hints at it, and the burden of proof now sits with
  the compression claim.
- Saturation on a bounded box; "dead region" prevalence depends on the box
  (recorded; box is part of the representation's scope).
- 6-digit clustering is a coarse diagnostic only; it bounds approximate
  redundancy from above at that precision, nothing more.
