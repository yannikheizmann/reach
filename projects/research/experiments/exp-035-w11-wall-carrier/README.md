# exp-035 — FB-P5: the Wall–Carrier Law, SECOND direction (w₁₁ rotation, 30-net cohort)

**Registered against `knowledge/frontiers/FB/PREREGISTRATION-FB-P5.md`
(commit 7ef427d, BEFORE this run).** Executor: `run_exp035.py` (first-hand;
frozen exp-026/028 machinery unmodified; class-10 cache guardrail).
Universe: the 30 pinned-LCG cohort nets, w₁₁ = W1[0][0] swept over
[−6, 6], step 1/16; W1 row 1, b₁, W2, b₂, outw fixed per net.

## Registered verdict (frozen in `run-output.txt`)

**REFUTED/SCOPED: 0 K1 fails, 14 K2 fails.**

- **K1 = 0 fails as registered: the event taxonomy is COMPLETE.**
  All 202 jump intervals resolve; every wall (142 side-type + the
  wall-only E4 point at w₁₁ = 0, 60 wall-instances) sits at an
  exact predicted rational event. No unexplained wall anywhere.
- K2 fired 14 times — all one phenomenon (below).

## Adjudication of the 14 K2 firings (dated layer, machine-verified)

All 14 firings are at the E4 wall-only point w₁₁ = 0 on 7 nets
(10, 12, 14, 17, 26, 27, 29), all the same form: the **survP/survQ
canon of the live-side (1,·) parents** changes at 0, while the
registered E4 attachment map listed only dead-side PRESENCE +
big_glob.

`adjudication_exp035.py` (`adjudication-e035.json`) machine-verifies:

1. **30/30**: at w = 0, canon(−ε) = canon(+ε) (wall-only structure)
   and the 0-vs-±ε mech contains ONLY certified-box parts
   (presence/surv/big_glob) — the small-box semantics are continuous
   across 0. The corrected attachment BOUNDARY is machine-verified:
   E4 attaches nothing small-box.
2. **7/7**: at the failing nets the at-0 surviving sets are strict
   SUBSETS of the at-±ε sets — the certified box M(w) ~ b10/|w|
   blows up away from 0 and lets additional monomial classes'
   dominance regions be full-dim. The single mechanism (M blow-up)
   explains presence + big_glob + surv together.
3. **202/202** intervals attach under the corrected E4 map
   (E4 → dead-side presence + big_glob + surv of any parent).

The corrected map is PRINCIPLED, not fitted: E4 is one event —
the certified-box blow-up at the u₁-row zero — and the certified
box is an input to exactly three type semantics (presence, big-box
glue, surv canon); the registered map omitted surv, an
under-specification discovered by K2 exactly as designed. The
anti-rescue boundary (E4 never absorbs small-box parts) is
verified 30/30. HONEST STATUS: the registered verdict stands as
registered; this adjudication is the dated post-hoc layer; the
second hand (λ71) must adversarially examine both the map and
its boundary.

Also recorded: the run's descriptive calm-event tally (3790) was
inflated by a loop-placement bug (tally inside the jump loop);
true counts recomputed: **580/752 predicted events calm**
(shadowing is heavy in this direction). K1/K2 unaffected.

## The finding (F-35.1-CANDIDATE, pending λ71)

**The generic Wall–Carrier Law, second direction (w₁₁ rotation,
30-net cohort):** every canonical-type jump sits exactly at a
predicted carrier event, every jumping component attaches to a
carrier at the wall. Two directions now landed (b₁ translation,
w₁₁ rotation) with a unified taxonomy:

- E1 small-box region exits (|b10| = 2|w₁₁| + 2|w₁₂|);
- E2 z-line geometry (vertex passings, vertical-line box edges,
  crossing-on-boundary) — all linear in the swept parameter;
- E2' parallelism/row-degeneration (w₁₁ = 0; calm in-cohort);
- E3 row-combination coincidences (linear systems; none fired);
- **E4 certified-box blow-up (NEW class, w₁₁ = 0): WALL-ONLY
  keys** — the at-0 canonical key differs from BOTH sides; the
  blow-up M(w) ~ b10/|w| keeps the dead-side parents
  certified-present for all w ≠ 0 and absent at 0, and lets more
  classes survive at w ≠ 0. Wall-only keys never occurred in the
  b₁ direction — at-wall keys are wall-TYPE-dependent, a datum
  that directly bears on λ70's exp-034 remit.

## Cost

30 nets × (193 scan keys + flip keys) ≈ 7,600 canonical-key
computations, 995 s CPU-only, exact Fractions; adjudication layer
~8 min (incl. the per-event calm recomputation). All outputs
verbatim (`run-output.txt`, `results-e035.json`,
`adjudication-output.txt`, `adjudication-e035.json`).

## Provenance

Prereg (7ef427d) committed before the run; pre-prereg probe (nets
k=1..3, 20/20 jumps explained, the E4 wall-only phenomenon
discovered and machine-verified there) recorded in the session
transcript and cited in the prereg; probe nets re-adjudicated
under the pre-committed criteria. Executor applies the class-10
cache guardrail. Second hand: λ71 (UNIT 90) queued
(environment: heavy-subagent deaths 9/9; retry only on canary
change).
