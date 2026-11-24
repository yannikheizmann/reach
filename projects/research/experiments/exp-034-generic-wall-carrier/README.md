# exp-034 — FB-P4: the Wall–Carrier Law on GENERIC nets (b₁ direction, 30-net cohort)

**Registered against `knowledge/frontiers/FB/PREREGISTRATION-FB-P4.md` (commit
33b351f, BEFORE this run).** Executor: `run_exp034.py` (first-hand; frozen
exp-026/exp-028 machinery unmodified; the error-ledger class-10 cache
guardrail applied). Inputs frozen: the 30 pinned-LCG cohort nets
(exp-028 `random_net(k)`, k = 1..30), b₁ ∈ [−12, 12], step 1/16.

## Registered verdict (frozen in `run-output.txt`)

**REFUTED/SCOPED: 1 K1 fail, 0 K2 fails** — 154 jump intervals, 155
confirmed walls, 436 predicted events in range, 282 calm (shadowing).
All 154 mechs are purely small-box (`parent(s).cells` + `small_glob`):
no surv/big/hull part jumped anywhere in the cohort.

## Adjudication of the single K1 firing (dated layer, machine-verified)

The firing is net k = 8, interval (47/16, 3). `adjudication_exp034.py`
(`adjudication-e034.json`) verifies, from freshly recomputed keys:

1. **Interior segments hold**: canon(47/16) = canon(71/24 − ε) and
   canon(71/24 + ε) = canon(3 − ε) — no hidden wall.
2. **The at-wall key at b₁ = 3 equals the LEFT side** (canon(3) =
   canon(3 − ε) ≠ canon(3 + ε)). Wall 3 is the z₀|(1,0) vertical line
   entering the box at x₁ = 2 as b₁ decreases... as b₁ INcreases past
   3 the line v = −b₁ + 5 enters from the right edge: a BIRTH-type
   event; at the wall the {z₀ ≥ 0} sliver is degenerate (dim 1), so
   the at-wall key equals the no-cut (left) side — by structure.
3. **Corrected fine scan** (step 1/2048) over (47/16, 3]: exactly one
   interior jump bracket, (6058/2048, 6059/2048), which brackets the
   predicted wall 71/24 exactly. (The first fine-scan attempt was a
   no-op — loop bound `3*128` instead of `3*2048`, an empty range;
   caught before any use and corrected; recorded.)
4. **Re-adjudication of ALL 154 intervals under the corrected
   criterion** (freshly recomputed keys): **154/154 resolved.**

The corrected criterion differs from the registered one only at
walls that sit exactly at a jump interval's grid endpoint: the
registered check demanded canon(w_m + ε) = canon(b) — the at-wall key
must equal the RIGHT side — which is false BY STRUCTURE for
birth-type endpoint walls. The corrected criterion demands the
at-wall key equal ONE of the two sides (a structural fact of this
family's wall types), and strict equality for all interior segments.
It is applied uniformly to all 154 intervals, not fitted to the
failing one. HONEST STATUS: the registered verdict stands as
registered; the adjudication layer is dated post-hoc analysis. The
second hand (λ70) must adversarially examine whether the corrected
criterion is principled or a rescue — this is the load-bearing
adjudication step of this experiment.

## The finding (F-34.1-CANDIDATE, pending λ70)

**The generic Wall–Carrier Law (b₁ direction, 30-net cohort):**
every jump of the canonical pruned tropical type sits exactly at a
predicted carrier event, and every jumping component is attached to
a carrier involved in an event at that value.

- 154/154 jump intervals resolved: every wall is a predicted event
  (E1 presence |b₁| = 2·|w₁₁| + 2·|w₁₂|; E2 z-line geometry:
  line-through-vertex, crossing-on-boundary, vertical-line box-edge
  — all linear in b₁; E3 term coincidences — none fired in this
  cohort/direction, consistent with the structural analysis that
  form coincidences are b₁-independent here).
- K2: all 154 mechs ⊆ attachments of confirmed walls (0 fails as
  registered — the endpoint artifact affected only K1's segment
  check, never the attachment test).
- Shadowing is generic: 282/436 in-range predicted events are calm
  (e.g. net k=1: 16 predicted, 3 walls). Calm events include
  box-events of lines that do not cut their parent's region (the
  ν-family "shadowed-calm" phenomenon, now observed generically).
- Scope (honest): identity W1, the b₁[0] direction only, the 30-net
  pinned cohort, |b₁| ≤ 12, [2,2,2,1] nets. NO claim beyond this
  (other directions/architectures are open).

## Cost

30 nets × (385 scan keys + flip-test keys) = ~13.2k canonical-key
computations, 493 s CPU-only, exact Fractions, plus the adjudication
layer (~2 min). All outputs verbatim (`run-output.txt`,
`results-e034.json`, `adjudication-e034.json`).

## Provenance

- Designer ≠ executor discipline: the prereg (33b351f) committed
  before the run; the pre-prereg probe (nets k=1..3, 11/11 jumps
  explained by exact predicted event values) is recorded in the
  prereg and the session transcript; the registered run
  re-adjudicates those nets under the pre-committed criteria.
- The two-hands rule binds at registration: prereg + probe BEFORE
  this run; second hand (λ70) queued (environment: heavy-subagent
  deaths 9/9; retry only on canary change).
- Machinery guardrail: every direct `type_key` call bracketed by
  `fb._dp_cache.clear()` (error-ledger class 10, recorded this
  window after the probe crash; contamination audit: all frozen
  results safe — they go through `key_at`, which clears per call).
