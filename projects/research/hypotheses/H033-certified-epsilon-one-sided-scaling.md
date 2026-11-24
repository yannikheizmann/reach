# H033 — Certified-ε gates are one-sided: interval bound propagation can scale the bake-off instrument, at a measurable looseness price

**Status:** PROBED 2026-11-22 (same window as registration) —
**VERDICT-IMPOSSIBLE REGISTERS in the pre-registered "huge penalty"
direction; adjudicated ACCEPT first-hand.** Plain IBP cannot certify
the 1/16 gate on ANY of the 22 certified-nonconstant nets at ANY
budget in the sweep (22/22 infeasible; bar was ≥ 12/22); the best-case
per-net bound has median 3.70 vs the 0.0625 gate (best net 2.95× the
gate, worst 157×); L (the ≤ 2-byte scales price) is undefined — 0/22
feasible. Soundness verified first-hand: ε_IBP ≥ the imported exact
ε at all 396 (net, b) points, 0 violations (recomputed
independently at adjudication). **The mechanism:** identity-
blindness — plain IBP certifies ε = 0 at the identity budgets (b ≥ 8)
only on 12/36 nets (the point-collapsed-enclosure class); on all 22
fight nets its bound is strictly positive (up to 39.6) where the
exact instrument certifies exactly 0: it cannot confirm a nonconstant
net equals itself. The price lands exactly on the honest-fight
population (13/14 constants certifiable at 1/16 with penalty 0; the
one infeasible constant, pwl3-a1-s1, is constant-by-cancellation).
**Frontier consequence:** exactness is load-bearing — the one-sided
gate does not admit the plain polynomial class even at toy scale, so
the real-net certified-storage question stays parked for plain IBP.
The honest remainder (NOT ruled out by this probe, the open rungs):
CROWN/α-CROWN-class backward linear bounds, joint difference-network
relaxations, and subdivision (which fixes toy scale trivially — the
exact scan is its k → ∞ limit on a 2D box — but inherits the
dimension curse that motivates scaling in the first place). The
next decisive rung is the CROWN-class probe: same harness, backward
linear bounds; if it also fails the 1/16 gate at toy scale, the
impossibility datum generalizes across the standard certified-bound
hierarchy — a real boundary-theory law for the certified-ε
standard.
**H033b RUNG RESULT (2026-11-22, same window, orchestrator-executed
after two zero-artifact lane deaths; adjudicated at the machine
record): VERDICT-IMPOSSIBLE REGISTERS — the datum GENERALIZES.**
Fixed-rule CROWN (backward linear bounds, shared-x symbolic forms,
exact rationals) certifies the 1/16 gate on 0/22 nonconstant nets at
any budget (22/22 infeasible at all b ≤ 8); best-case bound median
2.74 vs the 0.0625 gate (best net 3.10×); identity-blind on 24/36
(up to ≈ 54.9 where the exact instrument certifies 0); soundness
396/396; and P-tight records that fixed-rule CROWN does NOT
dominate plain IBP pointwise (157 tighter / 131 equal / 108 looser
over 396 points) — the first two rungs of the standard hierarchy
are incomparable AND both unusable for the ε-standard at even toy
scale. **The two-rung law: for the certified-ε storage standard,
exactness is not a toy-scale convenience — it is the only measured
instrument that works; the certified-bound hierarchy's standard
classes cannot even confirm a nonconstant net equals itself.**
Honest remainder (not ruled out): α-slope optimization, joint
difference-network relaxations, subdivision (dimension-cursed).
Probe record: `audits/h033b-crown-looseness/` (skeleton f48511f +
two dated pre-run corrections — HC3's hand value 4/3→1 and the
RED pin 3/4→1/4, the latter caught by the smoke battery refusing to
run — executor 7500cf0/93a7349, registered run c02e886 + the
c291da8 line-count correction; 1467 checks 0 fails; 10.5 s wall).
**H033c RUNG RESULT (2026-11-22, same window-cluster; adjudicated
at the machine record): SUBDIVISION-DEEP REGISTERS — the three-rung
law is complete.** Adaptive quadtree subdivision + plain IBP per
leaf (exact rationals, 8192-leaf cap, three-smallest-ε_IBP scoping
pre-registered): **16/22 nonconstant nets cannot certify ε ≤ 1/16
within the cap** (13 at-cap on exact-feasible budgets — genuine
depth data; 3 by the pre-declared scoping precondition, the
scoping trio decomposed honestly); the 6 feasible minima
{55, 1405, 1651, 1717, 3631, 3697} have median 1684 vs the CHEAP
bar of 64. **All 22 are identity-infeasible at cap** — subdivision
cannot confirm a nonconstant net equals itself even at 8192-leaf
resolution (bump-a0-s1 certifies the GATE in 55 leaves yet still
cannot certify self-equality: the binding obstruction is the
INTERVAL DEPENDENCY problem, not the kink arrangement — the
orchestrator's prompt mechanism note ("IBP is exact on kink-free
subboxes") was WRONG, the lane corrected it pre-run with the HC3
witness, and the identity datum is the proof). **Recorded
surprise:** refinement repairs interval cancellation on the
constant class (pwl3-a1-s1 at 7 leaves, pwl3-a2-s1 at 19 —
strictly more powerful than full-box IBP there). **The
three-rung law (all rungs adjudicated, H033a/b/c): for the
certified-ε storage standard, the standard certified-bound
hierarchy — forward intervals, backward linear relaxations,
and their adaptive-subdivision refinement — cannot serve the
1/16 gate on the honest fight set (0/22, 0/22, 16/22) and cannot
confirm a nonconstant net equals itself at any measured budget;
exactness is load-bearing at every measured rung.** Remaining
unmeasured rungs (honestly open, cost-escalating): α-slope
optimization (needs an exact LP), joint difference-network
relaxations (needs pair-coupled reachable-set geometry).
Probe record: `audits/h033c-subdivision-depth/` (skeleton 33d4689
frozen pre-run; executor 30aa175; registered run a211168; 6311
checks 0 fails; P-R-396 machinery equality; 103 s wall).
Probe record: `audits/h033-ibp-looseness/` (skeleton b378ec8 frozen
pre-run with both-way bars; executor 778ff03 — exact rational
intervals on the difference network, soundness-checked pointwise
against imported frozen exact ε; artifacts 9fc439f; 1465 checks 0
fails; 10.5 s wall, one process, nice 19; determinism ×2
byte-identical).
**Goal property:** STORAGE (and any future certified-comparison claim);
**scale:** the price is measured at TOY scale, the payoff is REAL-NET.
**Plain-language question:** *Do we actually need the exact worst-case
error between two networks to certify "close enough" — or can a cheap
certified upper bound do the same job, and how many bytes does that
cheapness cost?* **Answered: the cheap plain class cannot do the job
at all — the exactness is not a convenience of the toy scale; it is
what makes the ε-standard usable.**

## The insight

Every ε-gate in the bake-off (and in NOTE-7's certified ladder) is
ONE-SIDED: the bars read ε_cert ≤ 1/16 (or ≤ 1/256). A certified
UPPER bound on sup_B |f − g| suffices; the exact value was used only
because the toy instrument (overlay-vertex scan in exact rationals)
could afford it. Upper bounds of PLNN outputs over a box are exactly
what interval bound propagation (IBP) and its descendants compute —
in time LINEAR in the network, polynomial in width/depth, at real-net
scale today. The exact scan is exponential in the box dimension and
is the binding reason the certified instrument is toy-scoped.

## The cheap falsifier (probe design)

For each of the 36 corpus nets and each quantization budget b: compute
IBP's certified upper bound on sup_B |q_b(w) − f| (propagate interval
enclosures of h = q_b(w) − f over B) and compare against the frozen
EXACT ε values in `results-wph.json`. Report the induced byte curves:
bytes*_IBP(ε) := min{ent_bytes(b) : ε_IBP(b) ≤ ε} vs the frozen
bytes*(ε). The **looseness penalty** L := median over nets of
(bytes*_IBP(1/16) − bytes*(1/16)) — a byte price, exactly measurable.

- **If L is small (≤ 1–2 budgets / ≤ 2 bytes median):** the certified
  instrument SCALES — real-net certified bake-offs become feasible
  with existing IBP-class machinery; the real-net storage question
  un-parks. Frontier-map change.
- **If L is huge (IBP bounds blow up with depth/width so the 1/16 gate
  becomes infeasible at any b ≤ 8):** the boundary theory's exactness
  is load-bearing, not a convenience — a scoped impossibility datum
  for cheap certification at depth, and the toy scoping stands as
  necessary, not incidental. Also a frontier-map change.

Either direction is a clean finding; the probe is minutes-class.

## Nearest works (≥3, exact deltas — the 2026-11-22 scan)

1. **Gründler, Maibaum & Petersen, "Certified and accurate
   computation of function space norms of deep neural networks"
   (arXiv:2603.06431, 2026)** — certified L^p/W^{1,p}/W^{2,p} norms
   via interval arithmetic on boxes + adaptive Dörfler marking +
   quadrature. OWNS: certified global function-space quantities for
   NNs at practical scale. DELTA: they certify integral norms of a
   SINGLE network; our gates need a certified SUP of the DIFFERENCE of
   two networks (a range-enclosure problem, coarser), and our probe
   measures the byte-price of the certified bound's looseness against
   exact rationals — a price their framework does not state (they
   target accuracy of the norm, not storage-budget trade-offs).
2. **IBP / CROWN / auto_LiRPA line (fast certified output
   enclosures)** — OWNS: polynomial-time certified output bounds at
   real-net scale (built for robustness). DELTA: applied to local
   adversarial balls around data points, never to (i) the difference
   of two candidate representations of the same function over a whole
   certified box, nor (ii) as the error standard of a storage
   comparison; the composition "IBP as the ε-standard for
   representation bake-offs" is unclaimed as far as the scan shows.
3. **Branch-and-Bound / MIP complete verification (Bunel et al.,
   JMLR 2020; GeoCert, Jordan et al., NeurIPS 2019)** — OWNS: exact
   verification of PLNN properties, with the recorded verdict that
   complete methods are NP-complete and "still far from scaling to
   realistic networks". DELTA: our exact vertex-scan instrument sits
   in exactly their intractability shadow; H033's point is that the
   bake-off never needed the exact side — the one-sided gate admits
   the polynomial class, which the verification literature's
   exact/approximate dichotomy does not surface for this use.

Scoped novelty claim: the observation that certified-ε STORAGE gates
are one-sided (upper bounds suffice) is elementary and probably
folk-known in verification-adjacent work; the MEASURED byte-price of
looseness at matched exact rationals is the probe's contribution, not
the machinery.

## Standing riders respected

Sampled/signature supports never ground laws (the probe compares
against FROZEN exact values, never sampling); identity ≠ cost; the
certified instrument stays the classifier of record (IBP is the
challenger being priced, not a replacement classifier for constancy
or identity claims).
