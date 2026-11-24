# PREREGISTRATION FE-P2 — Wall-carrier classification + arrangement-confinement out-of-sample

**Pre-registered 2026-11-19, commit pending (this file commits BEFORE
any FE-P2 run).**  Frontier: F-E (narrowed thread per exp-029);
feeds F-B's walls ⟺ pruned-type-jumps law.  Author = designer;
execution may be first-hand (the two-hands rule binds at
REGISTRATION, satisfied by this commit; the subagent path is
down per the standing environment disclosure).  Machinery: the
FROZEN exp-029 imports verbatim (net_wnu, structure, compare_nets,
deep_path_data, joint_cons semantics, union adjacency FIX-2,
prim_line, BBOX with asserted calibration).  Probe-before-
registration DONE (2026-11-19): net_wnu/structure generalize to
every fresh (w, ν) below (16/16 build + structure + fd counts
recorded in the run header when executed).

## §0 Universe (OUT-OF-SAMPLE by construction)

Fresh members outside the frozen exp-013 grid entirely:
- w ∈ {3, 1/2, −1/2, −3}  (frozen family had w ∈ {±1, ±2})
- ν ∈ {1/3, 3, 4, −1/3}   (frozen NUS had none of these)
- δ: chosen per-member by the run design in §3 (near predicted
  walls and at gap midpoints); the box stays [−2,2]² (registered).
16 (w, ν) combos.  Nothing in this universe was touched by any
prior run, including exp-029's post-hoc census (6147/6147 was
failure-informed IN-SAMPLE; this prereg is the out-of-sample
test).

## §1 The predictions

**P-FE2-1a (wall formula, fresh members).**  For every (w, ν) combo
the structure()-jump δ-walls are EXACTLY
  W(w, ν) = {2|w|, −2|w|} ∪ ({2ν + 2|w|} if ν > 0, else ∅).
Test: (i) certified off-wall runs at the midpoint of each gap
between consecutive predicted walls (and beyond the outermost),
ε = half the distance to the nearest predicted wall — predicted
(i) = ∅; (ii) one crossing run per predicted wall — predicted
(i) ≠ ∅.  A certified off-wall change is a RECORDED FINDING
(wall-formula incompleteness on fresh members) and triggers a
bisection locator (recorded, not adjudicated further).

**P-FE2-1b (carrier classification).**  At every predicted-wall
crossing, with union adjacency exactly as exp-029 FIX-2:
- U-walls δ = ±2|w|: carrier = the u₁-line (x-space form
  (w, 0, δ)).  PREDICTED: every changed entry (dims1/paths/fd)
  is u₁-adjacent (old or new line position).
- A-wall δ = 2ν+2|w| (ν > 0): carrier = the L_A crease at parent
  (1,1) (x-space z-row line, of the family form (w, −ν, δ)).
  PREDICTED: every changed entry is L_A-adjacent (old or new
  position) AND — when both crossing endpoints satisfy
  |δ| > 2|w| (u₁-line outside the box at both) — NO changed
  entry is u₁-adjacent.
- Both counts recorded per run (union + strict), nothing hidden.

**P-FE2-2 (arrangement-confinement, out-of-sample).**  Across ALL
crossing runs: every changed entry is adjacent to some δ-coupled
MOVING kink line (the u₁-line, or any z-row crease at the entry's
parent whose x-space position changes with δ; fixed lines
excluded), old or new position — the F-29.6 candidate law, now
tested on members designed with no prior exposure.

## §2 Hand-pins (derived before any FE-P2 run)

- HP-1 (wedge life interval): for w, ν > 0 the parent-(1,1) L_A
  wedge {w x₁ + δ ≤ ν x₂, x₁ ≥ −δ/w, x₂ ≥ 0} ∩ box is nonempty
  exactly for δ ∈ (−2w, 2ν+2w): born with parent (1,1) at the
  u₁-wall δ = −2w, dead at the corner event δ = 2ν+2w.  For
  w < 0 mirror (parent condition 2w+δ < 0 ⟺ δ < −2w = −2|w|;
  corner (2,2) at δ = 2ν+2|w|).
- HP-2 (corner exactness): at δ = 2ν+2|w|, L_A passes through
  (−2, 2) for w > 0 (w·(−2) + δ = 2ν = ν·2 ✓) and through
  (2, 2) for w < 0 (w·2 + δ = 2ν ✓).
- HP-3 (no A-wall for ν ≤ 0): the wedge degenerates to the triple
  point {x₂ = 0, w x₁ + δ = 0} — zero area; consistent with the
  frozen map (and exp-029's cell_of checks) having no tilted
  δ-wall for ν ≤ 0.  For ν = −1/3 the prediction is U-walls only.
- HP-4 (no wall at −2ν−2|w|): the post-ReLU masked-form argument
  (exp-029 dated addendum: z₁_pre = 0 − ν·u₂ ≤ 0 identically on
  s₁ = 0 parents for ν > 0; the L_A crease cannot exist outside
  parent (1,1)) — P-FE2-1a's gap midpoints cover the region and
  predict no jump there on fresh members too.

## §3 Run design

Per (w, ν) combo:
1. walls := W(w, ν) sorted; gaps := consecutive-wall gaps plus the
   two outer gaps (outer boundary: δ = ±(2ν+4|w|+4) — any wall
   beyond the tested range is outside the certified intervals by
   construction and recorded as untested-beyond).
2. Off-wall certified runs: δ₀ = each gap midpoint; ε = half the
   nearest-wall distance; compare_nets(net_wnu(w, δ₀, ν),
   net_wnu(w, δ₀+ε, ν)).  Predicted (i) = ∅.  Bisect on failure
   (locator only).
3. Crossing runs per wall: δ₁ = wall − h, δ₂ = wall + h with
   h = min(1/2, one third of the smaller adjacent gap) — clean by
   construction (single wall in the open interval, off-wall
   endpoints); record in_int/endpoint checks as in exp-029.
   Adjacency: union (adjudicated) + strict (recorded) per FIX-2.
   Moving-line set: u₁-line + all parent-local z-row lines that
   move (exp-029 debug_conf6 semantics, frozen by reference).
4. Calibration asserts (class 9 discipline): rref_solve, and
   DIM2D(BBOX) == 2.

## §4 Adjudication + kill criteria (pre-committed)

- Any certified off-wall change ⟹ P-FE2-1a closes NEGATIVE
  (wall formula incomplete out-of-sample; bisection localizes;
  exp-029's rescoped F-29.2 claim tightens to in-sample-only).
- Any U-wall crossing with a changed entry NOT u₁-adjacent, or
  any A-wall crossing with a changed entry NOT L_A-adjacent
  (union adjacency) ⟹ P-FE2-1b closes NEGATIVE in that clause.
- Any changed entry failing arrangement-confinement anywhere ⟹
  F-29.6 DIES (exp-029's post-hoc census stays an in-sample
  coincidence).
- A-wall crossings with both endpoints |δ| > 2|w| having a
  u₁-adjacent changed entry ⟹ the carrier-specificity clause of
  P-FE2-1b closes NEGATIVE.
- ALL POSITIVE ⟹ registrable (after second hand) as the
  WALL-CARRIER result on this scope: walls = moving-line box
  events (u₁-edge / L_A-corner), carrier determines the change
  locus, changes confined to the moved arrangement.  This is
  the geometric side of F-B's walls ⟺ pruned-type-jumps law.
- Any closure (positive or negative) is a registerable result;
  negatives do NOT kill the F-E thread (the thread continues at
  whatever scope the negatives leave standing).

## §5 Scope + honesty notes

- Universe: the 16 fresh combos, structure()-comparison data
  only (the exp-029 fork notes apply unchanged: S_Θ cohomology is
  closed at this scope and is NOT retested here).
- The A-wall endpoint |δ| > 2|w| condition: for combos where the
  A-wall sits between the U-walls (possible when 2ν+2|w| < 2|w|
  ⟺ ν < 0 — excluded here; all fresh ν > 0 have 2ν+2|w| > 2|w|,
  so every A-wall crossing has both endpoints beyond +2|w| or...
  no: endpoints wall ± h with wall = 2ν+2|w| > 2|w|: both
  endpoints have δ > 2|w| − h: the condition |δ| > 2|w| holds
  for both endpoints iff wall − h > 2|w| ⟺ 2ν + 2|w| − h > 2|w|
  ⟺ 2ν > h — always true here (h ≤ 1/2 < 2ν since ν ≥ 1/3).
  So the carrier-specificity clause applies to ALL A-wall
  crossings in this universe.)
- Costs: minutes of CPU, single process, exact Fractions.
- λ-unit: findings CANDIDATE pending a second hand (λ67, queued
  behind λ62–λ66; environment-blocked per the standing rule).
