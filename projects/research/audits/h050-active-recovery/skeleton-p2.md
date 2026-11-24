# H050-P2 skeleton — the completeness price: how much more than
# finding the walls does it cost to KNOW you found them all?

Registered 2026-11-23 (P2 of the H050 thread; the P1 arc landed
W + K, NOTE-16 consolidated; the exploratory wall-arrival curve
and the rule-16a P2-candidate scan are the parents — the scan's
BINDING RIDER: this unit claims ONLY the certified-completeness
currency; the flank-width discovery message is anticipated by
Graf–Thuot (arXiv 2605.13252) and is used here as a MECHANISM,
never claimed as a law). Bars FROZEN at this commit; no P2
instrument exists yet. The P1 certificate machinery is inherited
VERBATIM (pinning fixpoint; no new certificate is introduced).

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "Finding a network's walls can be
cheap — but how much MORE querying does it cost to know you've
found them ALL? Is the price of that certainty proportional to
the walls you found, or to the lattice you had to rule out?"
**Goal property:** INTERPRETABILITY (what a budget-limited
interpreter actually buys: located walls vs the certainty of
completeness) + COMPUTE (the marginal certified cost). **Scale:**
toy — the inherited P1 universe only. **Decision the outcome
changes:** the discovery-vs-certainty row of the discount table:
whether the completeness price is LATTICE-DOMINANT (grows with
|S| at fixed wall count — the Θ(D²) exclusion floor made
concrete as a marginal cost) and how the two arms pay it.

## §2 Universe and machinery (inherited, FROZEN VERBATIM from P1)

The 6-net universe (pencil2, bump-1/2, bump-1/8, bump-1/32,
bump-1/128, ν-1|-7|0), the D-ladder (1, 48, 48, 96, 384), the
hard-pinned truths, the class knowledge S_net, the pinning
certificate, the caps (arm A 2^14, arm R 2^18 = 262,144), the
seed (random.Random(20261123)), the dyadic grid k/2^20. All
P1 legs 1–3 re-run at load. The instrument IMPORTS the frozen
P1 probe (h050p1_probe.py, commit 3f9ec19) and never edits it.

## §3 The measured quantities (FROZEN)

- **t_disc** — the query index at which EVERY true wall has
  been soundly located (both its adjacent gaps pinned, the
  slope change read off the pinned affines). Adjudication-side
  quantity: it uses the frozen truths; the LEARNER never peeks
  (auditable: the learner code is the P1 Learner verbatim).
- **t_cert** — the halt index (all gaps pinned) = P1's measured
  totals (re-measured, not transcribed).
- **Δ = t_cert − t_disc** (the COMPLETENESS PRICE); **ρ =
  t_disc / t_cert** (the discovery fraction).
- **Checkpoint cadence (FROZEN):** arm A — every query (cheap,
  deterministic); arm R — every 2^13 = 8,192 draws (the same
  cadence as the exploratory curve, for comparability). t_disc
  is reported as a BRACKET [last checkpoint before all-walls,
  first checkpoint at-or-after] — the bracket is part of the
  honest datum; no number is booked finer than its bracket.
- **Mechanism predictions (testable, never assumed):** at fixed
  wall count (6), Δ GROWS with D along the ladder for BOTH arms
  (lattice-dominant) and ρ shrinks with D; at D = 1 the anchor
  t_disc = t_cert (Δ = 0). Arm A's t_disc ≈ the scan position of
  the rightmost wall (leftmost-first scan: discovery is
  ORDER-dependent); arm R's t_disc ≈ the worst flank coupon
  (order-free). At D=384 (cap-exhaustion): the bracketed t_disc
  and pinned-% are reported as data, never as certified.

## §4 Legs (any leg failure = X-P2)

1. **Soundness:** at EVERY checkpoint, located walls ⊆ true
   walls (a false location = a soundness break = X); every
   halted output equals the frozen truth (P1 leg 1 inherited).
2. **Class containment + truth-in-class** (P1 legs 2–3, re-run).
3. **Determinism + P-DET:** the checkpointed cores computed
   twice, byte-identical modulo timings.
4. **Pinned control:** pencil2, both arms: t_disc = t_cert = 5
   (Δ = 0 anchor) and the halt is certified.
5. **Positions-only cross-check:** the R-arm t_cert matches the
   validated positions-only replay at load.

## §5 Bars

- **W-P2:** the completeness-price table lands for every
  completing run (per net × arm: t_disc bracket, t_cert, Δ, ρ,
  pinned counts) plus the honest D=384 cap datum (bracketed
  t_disc, pinned %, walls located), and the LAW's shape is
  decidable from exact data: Δ lattice-dominant, ρ decreasing
  along D, Δ = 0 at D = 1.
- **K-P2:** if Δ is dominated by strategy-specific pathologies
  (e.g., arm A's scan order making t_disc position-dependent in
  a way that confounds the D-trend), the law books as
  ARM-CONDITIONAL — the two completeness prices stated
  separately with their mechanisms — a weaker but honest law.
- **X-P2:** any §4 leg failure; any located wall outside the
  truth; any checkpoint number booked finer than its bracket;
  any float in the measurement core; ANY claim of the
  discovery-cost law (scan-rider violation).

## §6 Smoke (before the registered fire)

pencil2 + bump-1/2, both arms, full protocol: pencil2 must hit
the Δ = 0 anchor; bump-1/2 both arms complete with brackets;
legs 1–3 green. All green before the universe fires.

## §7 Outputs

results-h050p2.json (per net × arm: t_disc, t_cert, Δ, ρ,
pinned_gaps, G, status, the retained arm-R 8,192-checkpoint
located-count table, log digest, timings) + run output.
Adjudication first-hand from the JSON against these frozen
bars; one LEDGER line at booking; commits ≤ 3 sentences
(rule 23).

## §8 DATED AMENDMENT 2026-11-23 (pre-instrument, pre-fire;
## committed before any P2 instrument exists)

First-hand derivation while designing the instrument (against
the frozen P1 probe it imports) found frozen §3/§4 MUTUALLY
UNSATISFIABLE at the D=1 anchors: at 8,192-draw cadence a
5-draw run yields a single halt-eval checkpoint, so t_disc for
pencil2 arm R is only the bracket [0, 5] — while §4 leg 4
demands the exact datum t_disc = t_cert = 5. REPAIR
(granularity refinement only; the W/K/X substance, the
mechanism predictions, and the caps are untouched, and NO
prediction was added, removed, or re-tuned): the located-wall
set is maintained INCREMENTALLY at pin events — a wall enters
exactly when both its adjacent gaps are pinned and the two
pinned affines' slopes differ, the same extraction as P1's
observed_walls() (cross-asserted equal at every halt) — which
makes the all-located crossing a per-query O(#walls)
measurement for BOTH arms. t_disc is therefore booked EXACT
for both arms (§3's bracket protocol is superseded wherever
the true granularity is exact). The 8,192-draw located-count
table for arm R is RETAINED verbatim (comparability with the
exploratory arrival curve). The X-bar's granularity clause
rewords to its intent: no number booked finer than the
measurement's TRUE granularity. Soundness STRENGTHENS:
located ⊆ true is asserted at EVERY pin event (continuously,
not merely per checkpoint). Leg 4 is now satisfiable exactly
as frozen. The cap-exhausted D=384 arm runs keep their honest
framing: t_cert unattainable there is reported as such and Δ
is not bookable on them.
