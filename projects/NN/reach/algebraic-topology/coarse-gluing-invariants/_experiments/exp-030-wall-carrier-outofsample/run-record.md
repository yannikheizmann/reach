# exp-030 — Wall-carrier classification + arrangement-confinement, out-of-sample (FE-P2)

**Landed 2026-11-19.** Executed the frozen prereg
`knowledge/frontiers/FE/PREREGISTRATION-FE-P2.md` (commit e523c31,
BEFORE any run).  Universe: 16 fresh (w, ν) combos entirely outside
the frozen exp-013 grid — w ∈ {3, 1/2, −1/2, −3},
ν ∈ {1/3, 3, 4, −1/3} — with δ chosen per-member by the prereg's run
design (60 gap-midpoint certified runs + 44 wall-crossing runs).
Executor: FIRST HAND (environment disclosure as in exp-029;
two-hands satisfied at registration).  Findings CANDIDATE pending
λ67 (queued behind λ62–λ66, environment-blocked).

## Result: ALL pre-registered predictions hold out-of-sample

- **P-FE2-1a (wall formula)**: 60/60 certified off-wall runs show
  (i) = ∅ — the wall formula W(w,ν) = {±2|w|} ∪ ({2ν+2|w|} if ν>0)
  is COMPLETE on every fresh combo (no bisection locator ever
  fired); 44/44 predicted-wall crossings CHANGE combinatorics —
  every predicted wall is real.  The exp-029 rescoped completeness
  claim now extends out-of-sample.
- **P-FE2-1b U-walls** (δ = ±2|w|): 680 changed entries across 32
  U-wall crossings, **0 non-u₁-adjacent** (union adjacency) — the
  carrier of a U-wall event is the u₁-line, confirmed.  Strict-only
  (old-region reading) flags: 140, all region-entry/exit events,
  recorded per-run in results-e030.json, not adjudicated.
- **P-FE2-1b A-walls** (δ = 2ν+2|w|, ν>0): 12 crossings, exactly 4
  changed entries each (the parent-(1,1) wedge paths), **0 carrier
  failures**: every changed entry is L_A-adjacent (old or new
  position), none is u₁-adjacent, none lies at a parent ≠ (1,1) —
  the carrier of the tilted wall is the co-moving L_A crease,
  with carrier specificity, confirmed.
- **P-FE2-2 (arrangement-confinement)**: 728/728 changed entries
  across all 44 crossings are adjacent to some δ-coupled moving
  kink line (old or new position).  **F-29.6 is CONFIRMED
  OUT-OF-SAMPLE**: changes of a δ-move are confined to the MOVED
  ARRANGEMENT, not the moved hyperplane.

## Hand-pins (pre-registered HP-1..HP-4, all consistent)

- HP-1 wedge life interval δ ∈ (−2|w|, 2ν+2|w|): confirmed by the
  A-wall firing pattern (no A-wall for ν = −1/3: those 4 combos have
  U-walls only and their crossings show pure u₁-carried changes).
- HP-2 corner exactness, fresh instance (hand-derived here):
  w=3, ν=3, A-wall δ=12: L_A at parent (1,1) is 3x₁−3x₂+δ = 0,
  i.e. x₂ = x₁ + δ/3 — at δ=12 it passes EXACTLY through the box
  corner (−2, 2): 2 = −2 + 12/3 ✓; the crossing 23/2 → 25/2 kills
  the wedge {3x₁+δ ≤ 3x₂, x₁ ≥ −δ/3, x₂ ≥ 0} ∩ box (at δ=25/2 the
  line's lowest box point (−2, 13/6) lies above the top edge).
- HP-3 (no A-wall for ν ≤ 0) and HP-4 (no wall at −2ν−2|w|; the
  masked-form post-ReLU argument): both stand — the off-wall
  midpoints cover those δ regions with zero changes.

## Findings (all CANDIDATE pending λ67)

- **F-30.1** — Wall formula complete + real out-of-sample
  (60/60 + 44/44).
- **F-30.2** — U-wall carrier = the u₁-line (680/680).
- **F-30.3** — A-wall carrier = the co-moving L_A crease, with
  carrier specificity (48/48, none u₁-adjacent, all at
  parent (1,1)).
- **F-30.4** — Arrangement-confinement law (exp-029's F-29.6)
  CONFIRMED by preregistered out-of-sample test (728/728; the
  in-sample 6147/6147 census was failure-informed post-hoc, this
  run is the pre-committed confirmation).
- **F-B bridge note (not a claim)**: the carrier classification is
  the geometric side of F-B's walls ⟺ pruned-type-jumps law; the
  type-side correspondence (a wall's pruned-type jump = its
  carrier's box-event) is the next F-B step, now with a tested
  geometric foundation.

## Bug record (honesty)

- Execution 1 (2026-11-19, pre-adjudication): an INVERTED CONDITION
  in the crossing-findings print (`if not cmp2["i_empty"]` fired
  when changes EXISTED) produced 44 spurious "predicted-wall miss"
  findings.  The per-record data (results-e030.json) was computed
  correctly throughout — the bug was print-only — and the
  adjudication aggregates were computed from the correct field.
  Fixed (dated comment); execution 2 is the frozen run; the code is
  deterministic so the per-record data is identical between
  executions.  This is the same negation-slip family as earlier
  ledger entries (i_empty semantics: True = NO change).
- Calibrations assert expected values (class-9 discipline): both
  passed.

## Costs

31 s wall-clock, single process, pure CPU, exact Fractions.

## Artifacts

- `run_exp030.py` — executor (pins PIN-A..PIN-G in header).
- `run-output.txt` — frozen run (execution 2) with adjudication.
- `results-e030.json` — per-combo records: walls, off-wall runs
  (with bisection slots, never used), crossings with per-entry
  union/strict/A/U/confinement adjacency results.
- Prereg: `knowledge/frontiers/FE/PREREGISTRATION-FE-P2.md`
  (committed e523c31 before any run; probe-before-registration:
  16/16 fresh combos verified to build + structure before the
  prereg).

## Follow-ups (candidate queue)

1. F-B type-side correspondence: prove/ refute "a wall's
   pruned-type jump happens exactly at its carrier's box-event"
   on the registered universe (now with F-30.1..F-30.4 as the
   geometric foundation).
2. Second A-wall carrier generality: nets where the level-2 rows
   are NOT the ν-family form (e.g. generic small random nets —
   does a tilted-wall-analogue always exist, or is it a
   family artifact?).
3. λ67 audit remit (CRITIC-PROTOCOL.md): independent re-derivation
   of HP-1/HP-2/HP-3/HP-4 + falsifiability check of the
   moving-line operationalization.
