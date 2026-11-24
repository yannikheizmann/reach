# exp-029 — Terminal-sheaf census + perturbation locality (FE-P1)

**Landed 2026-11-19.** Executed the frozen prereg
`knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md` (commit 1f9acd1,
pre-registration timestamp recorded there).  Universe: the frozen
408-member ν-family + the six designed nets (D1, D1p, D2, D3, D4, D5),
exact Fractions, box [−2,2]².  Executor disclosure: FIRST HAND (the
subagent path is down, 9/9 heavy-launch deaths, relaunches stopped by
the pre-committed rule; two-hands was satisfied AT REGISTRATION — the
prereg was committed before any run; every finding below is CANDIDATE
pending the λ66 second-hand audit).

## What ran (three runs, all preserved)

- **Run 1** halted at G-FE-1: the first census member exposed a real
  identification bug — sign-only line canonicalization assigned two
  distinct 1-cell ids to the same geometric facet (proportional
  constraint vectors (0,−1) vs (0,−2) for the facet z₁ = 2x₂).  Fix:
  `prim_line` (primitive-form line keys: first nonzero component of
  (l1,l2) scaled to 1).  `run1-output-GFE1-HALT.txt`.
- **Run 2** completed the census but its crossing-confinement half was
  invalid: `BBOX` had a sign typo — the negated entries carried b = −2
  (i.e. x ≥ 2) instead of b = +2 (i.e. x ≥ −2), so the "box" was the
  single point (2,2).  Every region∩box was empty, `touches` returned
  False everywhere, and 289/296 clean crossings were spuriously
  flagged "NOT confined" (the 7 "passes" were vacuous skips).  The
  calibration had *printed* `dim2d(box) = 0` without asserting the
  expected value — missed at smoke time (new recurring-error class 9:
  a calibration that prints without asserting).  Preserved:
  `run2-output-CONF-BUG.txt`, `results-e029-run2-CONF-BUG.json`.
  Usage-grep proof of containment: BBOX touched only the calibration
  print, `joint_cons`, and the dims1 confinement check — the
  census/cohomology/gate halves of run 2 were unaffected, and run 3
  re-verified them with identical values.
- **Run 3 (the frozen run)**: BBOX fixed (pilot-001
  `box_constraints` form), calibration now ASSERTS `dim2d(BBOX)==2`,
  and confinement adjacency strengthened to the faithful union
  reading (old-or-new region × old-or-new line position; the run-2
  old-region-only count is preserved per-run as
  `confinement_bad_strict` for transparency).  `run3-output.txt`,
  `results-e029.json`.

## Gates

- **G-FE-1 PASS** 414/414 (after the prim_line fix; geometric
  identification of facets/vertices/edges now exact).
- **G-FE-2 PASS** — zero disagreements against frozen exp-018
  `results.json` (pieces/walls/M for the family; pieces/walls/M for
  the six; fd vs exp-013 `EXPECTED_FD`).
- **G-FE-3 PASS** — Γ(T_Θ) = 1 on 414/414, matching the prereg's
  hand-pin.

## P-FE-1 (cohomology content) — FALSIFIER FIRES; direction (b) closes at this scope

Machine values (run 3, exact linear algebra over ℚ):

- Γ(T_Θ) = 1 on **414/414** — the prereg's pinned H⁰ prediction
  ("414 × 1") is CONFIRMED: gluing is exactly the global scaling λ·f,
  no independent gluings anywhere in the universe.
- H¹(X;S_Θ) = 0 on **414/414**, including all 101 family wall members
  (56 δ-on-wall, the ν = 0 reader-sign wall members) and the
  anti-signed species carriers D4, D5.  H²(X;S_Θ) = 0 everywhere.
- H⁰(X;S_Θ) (dual-sheaf sections, recorded under the prereg's
  convention fork) = 0 on 413 members, = 1 on D5 only (the constant
  net f ≡ 1 — the global constants).
- Controls: Γ(T_Aff) ∈ {5, 6}; H¹(X;S_Aff) = 3 on 411 members, 2 on 3;
  H⁰(X;S_Aff) = 0 on all.  (The naive "Γ(T_Aff) = 3" derivation was
  RETRACTED at smoke time — per-cell line-form jumps across interior
  faces; hand-verified 3 + #interior-edges − cycle-closure rank.)

**Adjudication (prereg §5b, verbatim criterion):** "H¹ ≡ 0 everywhere
including wall members ⇒ cohomology is vacuous in this class
(register the softness theorem, close direction (b) at this scope)."
The falsifier condition fires exactly.  Registrable negative
(F-29.1, CANDIDATE pending λ66): on the FD-cell complex of the exact
region representation, the terminal-form cosheaf glues uniquely up to
global scaling (Γ = 1 uniformly) and the dual sheaf S_Θ is acyclic in
degree 1 on every member — sheaf cohomology detects NOTHING about
walls or species; the categorical layer formalizes F-A's piece-gluing
data without adding content.  Scope: the frozen 2-hidden-unit
universe; acyclicity beyond it is untested.

## P-FE-2 (perturbation locality) — off-wall locality CONFIRMED; single-hyperplane confinement REFUTED at the tilted wall

- **Off-wall certified ε (= d/2)**: 352 runs, (i) = ∅ on **352/352**
  — zero combinatorial changes anywhere; the registered wall set is
  complete for the structure()-compared data.  The §5c falsifier does
  NOT fire.
- **From-wall (56 δ-on-wall members, ε = 1/12)**: all 56 change
  combinatorics — the walls are genuine.
- **Ops (registered cost model)**: incremental/full rebuild factor =
  **2.1** (min = median = max) — measurable, modest.
- **Crossing (352 runs, 296 clean single-wall off-wall-endpoint)**:
  the frozen class map `cell_of` changes class on **296/296** ✓ — the
  registered map is exactly right.  u₁-line confinement:
  **279/296** → the prereg's clause ("changes confined to cells
  adjacent to the moved hyperplane's old AND new positions") is
  **REFUTED** on 17 clean crossings — every one of them a tilted-wall
  (δ = 2ν + 2|w|) crossing.  Strict-only flags: 102 (the old-region
  reading; all region-entry/exit events, recorded per-run in
  `confinement_bad_strict`, not adjudicated).

### Mechanism (machine 37/37 + hand-pin)

All 17 failures share one pattern: the changed entries are the
L_A-adjacent wedge paths `(1,1),(·,·,1)` (30 path entries, plus 7
fd-loop entries — `mechanism-check.txt`, `fd-findings-check.txt`):
**37/37 changed entries touch the co-moving L_A line (old or new
position); 0/37 touch any u₁-line position.**  At the tilted wall the
u₁-line is OUTSIDE the box at both old and new positions (|δ| ≥ 2|w|
there), while the co-moving L_A line — z₁'s kink line at parent
(1,1), of the form x₁ − x₂ + δ = 0 in the family — sweeps out of (or
into) the box corner: **the tilted wall δ = 2ν+2|w| is the
L_A-exits-box event, NOT a u₁-line event.**

HAND-PIN (w=1, ν=1, δ: 3 → 5): L_A is x₂ = x₁+3, crossing the box as
the segment (−2,1)→(−1,2); the changed path (1,1),(0,0,1) has region
the triangle (−2,1),(−2,2),(−1,2) (dim 2) whose boundary contains
L_A; at δ=5, L_A is x₂ = x₁+5 ≥ 3 > 2 — outside — and the region is
empty.  The u₁-line is x₁ = −3 → −5, both outside the box.  At the
wall δ = 4, L_A passes exactly through the corner (−2,2): 2 = −2+4 ✓.

### Post-hoc arrangement-confinement (disclosed post-hoc)

`debug_conf6.py` / `posthoc-arrangement-confinement.txt`: on all 296
clean crossings, **6147/6147 changed entries** are adjacent to some
δ-coupled moving kink line (the u₁-line or any z-row line at the
entry's parent; fixed lines excluded).  CANDIDATE refinement law
(F-29.6): *δ-move changes are confined to the MOVED ARRANGEMENT, not
the moved hyperplane.*  This check was designed AFTER seeing the 17
failures, so it is NOT a pre-registered test; registration requires a
fresh preregistered confirmation run.

## Kill-criterion note (prereg §5d)

The full §5d conjunction does NOT fire: its second conjunct requires
"no measurable incremental advantage over naive rebuild", and 2.1× is
measurable.  Direction (b) nevertheless closes via its own §5b
falsifier (H¹ ≡ 0 including wall members).  F-E therefore remains
OPEN with narrowed scope: the sheaf-cohomology layer is dead at this
scope (registrable negative); the live content is the locality law
(off-wall invariance + arrangement-confinement) and the wall-type
connection exposed by the refutation (tilted wall = L_A corner event;
cf. exp-025 wall-type theory — candidate follow-up: classify every
registered wall by which line's box-event it is, feeding F-B's
walls ⟺ pruned-type-jumps law).

## Findings (all CANDIDATE pending λ66)

- **F-29.1 (negative)** — Softness/vacuity: Γ(T_Θ)=1 uniform, H¹(S_Θ)
  ≡ 0, H⁰(S_Θ) = 0 except D5 (=1); cohomology detects nothing about
  walls/species on the frozen universe.  Direction (b) closes.
- **F-29.2 (positive)** — Off-wall locality: (i) = ∅ on 352/352
  certified runs; registered walls complete for the compared data.
- **F-29.3 (positive)** — Class map exactness: 296/296 clean crossings
  change the frozen `cell_of` class.
- **F-29.4 (refutation)** — Single-hyperplane confinement refuted:
  17/296 clean crossings (all tilted-wall) have changes not adjacent
  to the moved u₁-line.
- **F-29.5 (mechanism)** — Tilted wall = L_A-exits-box event; changes
  carried by the co-moving L_A line; machine 37/37 + hand-pin.
- **F-29.6 (candidate, post-hoc)** — Arrangement-confinement:
  6147/6147 changed entries adjacent to the moved arrangement;
  preregistered confirmation required before registration.
- **F-29.7 (measurement)** — Incremental/full ops factor 2.1 (uniform).

## Costs

Run 3: 87 s wall-clock, single process, pure CPU, exact Fractions.
Run 2: 82 s.  All debug/mechanism/post-hoc checks: < 5 min total.
Cumulative exp-029 machine time well under 15 min CPU.

## Artifacts

- `run_exp029.py` — the run script (PIN-1..PIN-8 header + dated
  bug-fix layers BUG-1/FIX-2, prim_line fix with in-code date).
- `run3-output.txt` + `results-e029.json` — the frozen run.
- `run1-output-GFE1-HALT.txt` — run-1 halt (preserved).
- `run2-output-CONF-BUG.txt` + `results-e029-run2-CONF-BUG.json` —
  run-2 (BBOX bug) evidence.
- `smoke_e029.py` + `smoke-output.txt` — smoke (census/cohomology/
  perturbation coverage; the crossing-confinement path had NO smoke
  coverage — process lesson: the bug class lived exactly in the
  uncovered path).
- `debug_gfe1.py` — G-FE-1 duplicate-facet investigation.
- `debug_conf.py` — BBOX-bug reproduction (touches=False on a
  manifestly touching region).
- `debug_conf2.py` — region-entry case (union vs strict adjacency).
- `debug_conf3.py`, `debug_conf4.py` — exploratory turns, preserved
  for the debugging trail (conf3's L_A extraction double-composed
  with W1 — level-2 sigmas are already x-space; conf4 is the geometry
  dump that exposed the mechanism).
- `debug_conf5.py` + `mechanism-check.txt` — mechanism on the 17
  findings (path entries 30/30 L_A-adjacent, 0/30 u₁-adjacent).
- `debug_conf7.py` + `fd-findings-check.txt` — the 7 fd-loop findings
  (7/7 L_A-adjacent).
- `debug_conf6.py` + `posthoc-arrangement-confinement.txt` —
  post-hoc census-wide arrangement-confinement (6147/6147).

## Follow-ups (candidate queue)

1. Preregistered confirmation run for arrangement-confinement (fresh
   prereg; the post-hoc census is supportive but failure-informed).
2. Wall-type classification of the registered wall set (which line's
   box-event each wall is) — feeds F-B's general wall law.
3. Softness scope probe: does H¹(S_Θ) stay 0 on any non-degenerate
   net outside the 2-hidden-unit family? (Cheap negative-scope
   extension; the F-29.1 negative is explicitly universe-scoped.)

---

## DATED ADDENDUM 2026-11-19 (post-freeze, same window): wall-set
## completeness claim rescoped + the −2ν−2|w| probe

The P-FE-2 section above says the registered wall set "is complete
for the structure()-compared data".  As written that is stronger
than the run-3 evidence: the 352 certified ε-runs certify only the
intervals [δ, δ±ε] up to each member's NEAREST pinned wall; a wall
beyond the nearest one (never crossed by any FE-P1 run) was outside
the run's resolution.  The sharpest such candidate, δ = −2ν−2|w|
(naive line geometry: the L_A crease would enter the box through
corner (2,−2) there), was probed post-freeze
(`probe-wall-completeness.py` + output): NO structure() change
across it, either direction, at coarse (±1) and fine (±1/2)
resolutions — while the registered wall −2 fires as control.

The masked-form argument closes the candidate permanently: u₁, u₂
are POST-ReLU (≥ 0 everywhere), so on any parent with s₁ = 0 the
form z₁_pre = 0 − ν·u₂ ≤ 0 holds identically (ν > 0) — the L_A
crease CANNOT exist outside parent (1,1).  The L_A wedge is born
together with parent (1,1) at the u₁-wall δ = −2|w| and dies at
the corner event δ = 2ν+2|w|; for ν ≤ 0 it degenerates to a point
(consistent with the frozen map having no tilted wall there).

RESCOPED CLAIM: no (i)-change within any certified ε-interval
(run 3, 352/352); the sharpest untested wall candidate probed
negative (this addendum); wall-set completeness across the FULL δ
line is not established by exp-029 and is assigned to FE-P2's
P-FE2-1a (bisection scans on fresh members).  Nothing else in
this README is affected; F-29.2's wording inherits the rescope.

---

## Dated layer 2026-11-20 (E-029-audit): SECOND-HAND λ66 (both chunks)
## ACCEPTED — F-29.1..F-29.5, F-29.7 REGISTERED; F-29.6 registered in
## its REFUTABLE RESTATEMENT with the thinness qualification; the
## changed-entry census extended to B-side (2091, all pass)

λ66 chunk A (cohomology): 4/4 VERIFIED — the recipe re-derived from
Hansen–Ghrist §2.2.2 (live-fetched); hand-computed members match;
a FULLY INDEPENDENT reimplementation reproduced ALL 414/414 stored
records with zero differences; the δ-wall set re-derived from the
frozen cell_of; BBUG containment verified; run-2/run-3 census
halves identical on every field.

λ66 chunk B (falsifiability): (5) all 21 L_A hand-pin coordinate
claims VERIFIED (note: the auditor's scratch script has a
comparison-type artifact on one check — `corners_of_cell(...) ==
set()` where the machinery returns `[]`; the underlying d=5-empty
claim is TRUE, verified first-hand both by the machinery's []
return and by max(x2−x1) = 4 < 5); (6) the debug_conf6 circularity
is STRUCTURALLY REAL but NOT REALIZED — closed-form parameter-
derived moving-line sets equal the deep_path-derived sets in
1016/1016 both-feasible cases and are supersets otherwise;
**the real coverage gap: the changed-entry census was A-side-only
— 2091 B-only path changes were never tested by the run**; the
auditor tested them: ALL PASS; a REFUTABLE closed-form restatement
of F-29.6 is provided (the required fresh preregistered run stays
as the follow-up obligation); (7) F-29.6 is FALSIFIABLE AND NOT
VACUOUS (moving sets small: 1 line for 5749 entries, 2 for 398;
failure realizable — 68 unchanged entries fail the same test) but
THIN: base rate 98.4% (paths) / 97.1% (dims1), and 6100/6147
passes are trivial u₁-adjacency already covered by the REFUTED
clause — F-29.6's genuinely new content is the 47 L_A-carried
entries (0.8%), i.e. F-29.5's mechanism restated census-wide;
(8) the "softness theorem" naming is the prereg's own phrase,
the negative is universe-scoped in three places; two QUESTION-level
wording defects recorded (the 37/37 count conflates distinct cases
with the run's own 47-item conf_bad lists — conclusion
independently confirmed at 47/47; "6147/6147 changed entries"
labels an A-side-only census).

Main-agent first-hand verification: audit67_census.py RE-RUN —
296 clean crossings, 6147/6147 reproduced, the 2091 B-only gap
confirmed with all passing, base rates 0.9837/0.9713 reproduced;
audit5_handpin.py re-run (the one failure is the scratch
comparison artifact noted above).
