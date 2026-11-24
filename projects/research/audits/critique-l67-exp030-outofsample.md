# Critique λ67 — exp-030-wall-carrier-outofsample (FE-P2), independent second hand

**Auditor:** λ67, spawned 2026-11-20 under the repaired second-hand mechanism
(CRITIC-PROTOCOL.md §10/2026-11-20: small-prompt rule, selective reading,
GLM-5.3-long-context, compute-first).  **Method:** all checks below are my own
exact-arithmetic scripts run against the frozen imports
(`/private/var/.../T/opencode/fe1/run_exp029.py`, which itself loads the frozen
exp-013/015/007 machinery verbatim).  Scratch: `audits/scratch-l67/`
(`l67_audit.py`, `l67_part2.py`, outputs `l67_audit_output.txt`,
`l67_part2_output.txt`, `e4/`).  No git commands were run (rule 7).

---

## Item 1 — Hand-pins HP-1..HP-4 re-derived from first principles

**Hand re-derivation (mine, from the family form).**  In `net_wnu` the level-1
rows are u₁ = w·x₁ + δ, u₂ = x₂; the level-2 z-rows are z₁ = z₂ = u₁ − ν·u₂
(x-space crease line (w, −ν, δ)) and z₃ = u₂ (fixed line (0,1,0)).  The
parent-(1,1) L_A wedge is {u₁ ≥ 0, u₂ ≥ 0, u₁ − νu₂ ≤ 0} ∩ box, i.e.
{w x₁ + δ ≤ ν x₂, x₁ ≥ −δ/w (w>0; mirrored for w<0), x₂ ≥ 0} ∩ [−2,2]².

- **HP-1** — with w, ν > 0 the wedge is full-dimensional exactly while the
  tilted line's low end is inside the box below the top edge: born when
  u₁ = 0 first admits x₁ < 2 (δ > −2w... precisely: alive for δ ∈ (−2|w|,
  2ν+2|w|), degenerate at both endpoints).  **Exact check:** I encoded the
  wedge as a constraint list and used the frozen `DIM2D` (dimension 2 ⇔
  full-dim feasible) on a ½-step δ-grid for five (w,ν) combos including
  w<0: `alive == grid ∩ (−2|w|, 2ν+2|w|)` exactly, endpoints degenerate.
  Output: `w=3,nu=3: alive==grid∩(-6,12): True (alive -11/2..23/2)`; same
  `True` for (1/2,1/3), (−1/2,3), (−3,4), (−1/2,4).
- **HP-2** — line (w, −ν, 2ν+2|w|): value at the claimed corner: w=3 →
  `(−2,2): 0` ✓, `(2,2): 12 ≠ 0` ✓; w=1/2 → `(−2,2): 0` ✓; w=−1/2 →
  `(2,2): 0`, `(−2,2): 2 ≠ 0` ✓; w=−3 → `(2,2): 0` ✓.  Corner is (−2,2)
  for w>0, (2,2) for w<0, exactly as preregistered — both signs check.
  README's fresh instance re-derived by hand: at δ=25/2 the line
  x₂ = (3x₁+δ)/3 has lowest box point (−2, 13/6) — recomputed 13/6 ✓,
  above the top edge (13/6 > 2) ✓; kill algebra: wedge needs δ ≤
  max_box(3x₂−3x₁) = 12; 23/2 ≤ 12 (alive) ✓, 25/2 > 12 (dead) ✓.
- **HP-3** — for ν ≤ 0 the wedge constraints are contradictory off a
  measure-zero triple point: on the parent region u₁ ≥ 0 and x₂ ≥ 0, the
  crease side requires w x₁+δ ≤ ν x₂ ≤ 0, forcing w x₁+δ = 0 = ν x₂.
  **Exact check:** DIM2D sweep over δ ∈ [−15, 15] at ½-step for all four
  ν=−1/3 fresh combos and (3, ν=0): zero full-dim wedges at every δ.
  Data side: stored walls for ν=−1/3 members are exactly the U-walls
  {−2|w|, 2|w|}, 0 A-wall crossings on those members.
- **HP-4** — direct crossing probes at the mirror candidate δ = −2ν−2|w|
  with h = 1/8 for all 12 ν>0 fresh combos: `i_empty=True` in all 12
  (predicted: no wall there).  Hand argument: the L_A crease cannot exist
  at a parent with u₁ ≤ 0 when ν > 0, since then z₁_pre = u₁ − νu₂ ≤ 0
  identically on the parent cell, so the masked form has no z₁-kink to
  move — no tilted wall on the negative side.

**Check against stored data:** all 16 stored wall lists equal my
independently recomputed W(w,ν); aggregates recomputed from
results-e030.json: offwall=60 fail=0; crossings=44 fired=44;
u_total=680 u_bad=0; a_total=48 a_bad=0; conf=728/728; strict flags=140
(matches README's 140); U crossings=32, A crossings=12, every A crossing
has exactly 4 changed entries, all at parent (1,1), all non-u₁-adjacent.

**VERIFIED** (script: `l67_audit.py` §ITEM 1, `l67_part2.py` HP-1 block;
outputs `l67_audit_output.txt`, `l67_part2_output.txt`).

## Item 2 — Recompute certified runs + crossings by direct compare_nets

I re-derived the run design (PIN-A gap midpoints, PIN-B h = min(½, gap/3),
PIN-C/D/E adjacency) from the prereg text and recomputed **all 16 combos**
(not just the required ≥2+≥2) with my own script calling the frozen
`compare_nets`, `structure`, `deep_path_data`, `joint_cons`, `touches`
directly — 60 off-wall certified runs and 44 crossings, comparing
`i_empty`, `n_changed`, `delta_from/to`, type, and every adjacency list
(`bad`, `bad_strict`, `a_bad`, `u_bad`, `conf_bad`) against the stored
per-record data.

Output: `full independent recompute of all 16 combos: mismatches=0`.

**VERIFIED** (script: `l67_audit.py` §ITEM 2).

## Item 3 — Carrier-circularity of PIN-E's u₁-line exclusion

PIN-E takes L_A = moving z-row lines at parent (1,1) excluding
`(l1,l2) = (w,0)` (the u₁-line).  Concretely:

- **In-family the exclusion is vacuous as a filter and principled as a
  definition.**  The z-row crease has direction (w, −ν) with ν > 0 at every
  A-wall, so `(w,−ν) ≠ (w,0)`; the exclusion removes exactly one line —
  the u₁-line — which is the prereg §1's *distinct* U-carrier, not a
  member of the L_A crease set.  Verified for all 12 ν>0 combos.
- **The exclusion cannot rig the A-wall test, because it works in the
  strict direction.**  The adjudication marks an entry `a_bad` (RECORDED
  FINDING) if it is *not* L_A-adjacent **or** u₁-adjacent **or** at a
  parent ≠ (1,1).  Removing the u₁-line from the carrier set makes
  `la_adj` *harder* to satisfy, and u₁-adjacency is itself a failure
  condition — an entry that passed only via the u₁-line would be flagged,
  not hidden.  Empirical demonstration: at every stored A-wall crossing,
  all 4 changed entries are recorded in `bad` (non-u₁-adjacent) and
  `a_bad` is empty — the data shows the strict test firing zero times in
  48 entries, under a test that was free to fire.
- **The test is non-trivial:** the carrier set at parent (1,1) for
  (w=3, ν=3, δ: 23/2→25/2) prints as exactly {(3,0,23/2), (3,0,25/2),
  (3,−3,23/2), (3,−3,25/2)} — the moved u₁ and L_A lines only; nothing
  in the operationalization forces a changed entry to touch the tilted
  line (the wedge could in principle have carried changes at other
  parents or along the box edges; none occurred, and any that did would
  have been recorded as a finding).

The exclusion is the prereg's own definition (carrier = the parent-(1,1)
crease, a different geometric line from the u₁-line), implemented so
that u₁-line adjacency counts *against* the A-wall carrier.  Not
circular.

**VERIFIED** (script: `l67_audit.py` §ITEM 3 + stored-data checks).

## Item 4 — Print-only nature of execution 1's inverted-condition bug

I reproduced both executions from the frozen source:

- **Determinism / reproducibility:** a faithful rerun of `run_exp030.py`
  in scratch reproduces `results-e030.json` **byte-identically**
  (`records == stored: True`, `findings == stored: True`); the only diff
  against the frozen `run-output.txt` is wall-clock second counts in the
  progress lines (expected timing noise, no mathematical content).
- **The inverted variant:** I patched exactly the claimed slip
  (`if not cmp2["i_empty"]` instead of `if cmp2["i_empty"]` in the
  crossing miss print) and ran it: per-record JSON **identical** to the
  stored data (`records == stored: True`), findings list = exactly **44**
  spurious "predicted-wall miss" entries, one per crossing that actually
  fired (44/44), and **0** other findings.  This is precisely the
  claimed execution-1 behavior: the bug flips only which *finding
  strings* get printed; no adjudicated field (which reads
  `i_empty`/adjacency lists, computed before the print branch) changes.

The per-record data was computed correctly throughout, and the bug could
not have masked a real miss (a real miss would have produced a
*missing* finding in exec 1, and exec 2 + my rerun both adjudicate from
the correct field).

**VERIFIED** (script: `l67_part2.py` §ITEM 4; diff in
`e4/run-output.txt` vs frozen).

## Item 5 — Adversarial fresh case (outside both grids)

I attacked the classification on five (w, ν) combos chosen adversarially
— none in exp-013's grid {w ∈ ±1, ±2}, none in exp-030's grid — including
the stressing configurations: tiny ν (A-wall 2.7 nearly coinciding with
the U-wall 2.5), large ν, negative w, negative ν, and awkward prime
denominators (w=2/7, ν=5/9; w=9/5, ν=−3/8).  Two probes per combo:

1. **Full prereg-style case** (off-wall midpoints + all crossings +
   complete carrier/confinement adjudication): w=5/4,ν=7/5 ·
   w=−5/4,ν=7/5 · w=5/4,ν=1/10 · w=−7/3,ν=9/2 · w=7/3,ν=−2/7 —
   `issues=NONE` in all five (no off-wall change, every wall fires, every
   changed entry carried by the predicted line class, confinement 100%).
2. **Stronger completeness attack** (not in the prereg): ¼-step δ-sweep
   over the full registered range with 14-step bisection localization —
   every localized change-bracket must contain a predicted wall, and
   every predicted wall must be covered.  All five combos pass: e.g.
   w=−7/3, ν=9/2 localizes 5 brackets, all containing a predicted wall
   (the extras are walls landing exactly on sweep grid points, giving two
   adjacent brackets sharing the wall as endpoint — verified at full
   fraction precision, e.g. bracket [917501/196608, 14/3] and
   [14/3, 917507/196608]).  My first-pass run flagged this as a hit;
   full-precision re-analysis showed it was my own truncation/open-
   interval test artifact, and the corrected closed-containment test
   passes on all combos.  No genuine falsifier exists in what I tried.

**Outcome:** I genuinely tried and found **no failing fresh case**.
Consistent with the wedge/crease derivation above, the wall formula and
carrier classification appear to be *properties of the 2-hidden-unit
ν-family form itself* (`net_wnu`), not grid artifacts — but per the
remit I scope this finding **to that family form**: whether a
tilted-wall analogue with the same carrier law exists for generic
(non-ν-family) level-2 rows remains open, and the repo already scopes it
correctly (README follow-up #2; FRONTIERS.md lists "family artifact or
generic?" as the open remaining thread).  No falsifier fired; that is a
(weak) success for the law within its declared scope, and my probes
extend it to five genuinely fresh combos.

**VERIFIED (scoped: no counterexample found in the ν-family form; the
"family artifact?" question is outside this form and correctly left open
by the repo).**

## Item 6 — F-B bridge note stated as a note, not a claim

- `experiments/exp-030-.../README.md`: "**F-B bridge note (not a
  claim)**: the carrier classification is the geometric side of F-B's
  walls ⟺ pruned-type-jumps law; the type-side correspondence ... is the
  next F-B step" — explicitly labeled, and the type-side law is stated as
  a *next step*, not a result.
- `knowledge/FRONTIERS.md` line 365: the type-side correspondence is
  listed under "remaining thread" (open); line 449 records F-30.4 as
  "the tested geometric foundation for F-B's ... law" — a statement about
  the geometric layer only, with the exp-030 side explicitly "rides on
  λ67, in flight" (pre-audit phrasing; this report supplies that side).
- The prereg (§4) registers only the geometric scope ("the geometric
  side of F-B's law") under ALL POSITIVE.

The bridge is consistently recorded as a note/foundation with the
correspondence itself left open; no overclaim found.

**VERIFIED.**

---

## Verdict summary

| Remit item | Verdict |
|---|---|
| (1) HP-1..HP-4 re-derivation + stored-data check | **VERIFIED** |
| (2) Recomputed certified runs + crossings (all 16 combos, 0 mismatches) | **VERIFIED** |
| (3) Carrier u₁-exclusion: principled, strictness-preserving, not circular | **VERIFIED** |
| (4) Print-only inverted-condition bug: reproduced exactly, records identical | **VERIFIED** |
| (5) Adversarial fresh cases: no falsifier in the ν-family form (finding scoped to that form) | **VERIFIED (scoped, no counterexample)** |
| (6) F-B bridge stated as note, not claim | **VERIFIED** |

**No issues found.** All pre-registered predictions of FE-P2 hold under
independent exact recomputation; the bug record is accurate and its
print-only nature is demonstrated, not merely asserted.  exp-030's
CANDIDATE findings F-30.1..F-30.4 are supported at their declared scope
(2-hidden-unit ν-family form, 16+5 fresh combos).
