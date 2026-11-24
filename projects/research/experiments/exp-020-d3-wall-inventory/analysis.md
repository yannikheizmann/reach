# exp-020 analysis — the registered d=3 wall inventory (M005 §7.5)

Run: 2026-11-18, `run_exp020.py` (committed 371f8ab BEFORE execution),
output preserved in `results/run-output.txt`, artifacts in
`results/results.json`. **RUN: ALL_PASS — 6,071 checks, 0 fails,
952 nets (408 A + 408 B + 136 C), 260.6 s wall** (Parts A+B 157.1 s,
Part C 85.3 s), exact Fractions, no randomness, CPU (Apple M1).

## 1. The headline answer to M005 §7.5

**NO new strength-wall type appears in any of the three designed
families at d=3** — the honest, universe-limited negative result the
experiment was designed to test:

- The two strength walls are **UNMOVED** in all three families:
  ν=0 (reader-sign: Q_B 2@ν=0 internal — 1 in the ν=0 external/neg
  rows — and Q_R³ 5/2/8 by ν) and ν=1 (composition: P_B and P_R³
  drops; internal P_B 8→5, a drop of exactly 3 = three simultaneous
  cross-parent merges, P-C4 28/28).
- Everything else in the observed change locus is **boundary-
  visibility class** (box-geometry, not strength): the level-1 edges
  |δ|=2|w| and the corner walls. The corner wall MOVES in the prism
  family (δ=2ν+2|w| → δ=4ν+2|w|, the t-extent doubling, P-B4) and
  SPLITS into a two-level structure in the non-prism family
  (single-coordinate parents δ=2ν+2|w|, double-coordinate parents
  δ=4ν+2|w|) — genuinely new d=3 GEOMETRY, but not new wall TYPE.

## 2. Verdicts (15 registered predictions, all PASS)

| prediction | checks | verdict |
|---|---|---|
| P-A0 (M == formula, embedded) | 408 | PASS |
| P-A1 (per == registered) | 408 | PASS |
| P-A2 (glued + M == registered) | 816 | PASS |
| P-A3 (P_R³ == registered P_R²) | 408 | PASS |
| P-A4 (global == fresh frozen addendum) | 408 | PASS |
| P-A5 (measurability, embedded) | 409 + report | PASS |
| P-B1 (shadow reduction, 2 codebases) | 816 | PASS |
| P-B2 (M: d3mach == formula == tropics) | 408 | PASS |
| P-B3 (global == d=2 global) | 816 | PASS |
| P-B4 (measurability, stretched map) | 1 + report | PASS |
| P-B5 (strata) | 3 | PASS |
| P-C1 (9 frozen witness/stratum tuples) | 36 | PASS |
| P-C2 (locus == §4.3 set) | report | PASS |
| P-C3 (structural: regions_f=1, f_B=4, ref_R³=8, z_all, M) | 680 | PASS |
| P-C4 (mechanisms on 7 internal rows) | 28 | PASS |

(P-C2's verdict is the report: 0 constancy violations, 91/91 change
pairs classified, 0 unclassified — the tally only records failures
by construction.)

**Part A** closes the exp-019 six-representative gap to the full
census universe: the embedded d=3 readouts reproduce EVERY
registered exp-017 d=2 artifact (per [0,1,2,3,5], glued, M, P_R²)
on 408/408, and the fresh addendum (Q_R³, ref_R³, f_R³) matches the
frozen tropics machinery on 408/408. **The embedded wall inventory
IS the d=2 inventory** — with a striking strengthening: the
(census class, ν-piece) partition is not just a measurability key
but the EXACT signature partition (266 change-pairs, **0
between-key coincidences**).

**Part B** validates the shadow-reduction lemma at full scale:
d3mach(N₃) == frozen tropics N on the STRETCHED box [−2,2]×[−4,4],
408/408 (per + glued), M equality three ways, global == d=2 global.
The stretched class map holds with the moved corner wall — the
discriminator rows ((1,3,1/2): (3,3,3,2) vs d=2's (2,2,2,2), etc.)
all confirmed. Data: the moved wall EMPTIES the (CIIb, high) key —
every d=2 below-wall high-ν net sits ABOVE the stretched wall
(ν > (δ−2|w|)/4) — so Part B has 17 nonempty keys vs Part A's 18,
with again **0 coincidences** (257 changes).

**Part C**: the frozen §4.1 analytic map (per-parent criteria, the
two-level corner structure, the E-020-1 external Q-law, the
global-layer law) reproduces the machinery on all 136 nets (C-map
408/408), the nine witness/stratum tuples exact (P-C1), pc_pred
reproduces all 18 frozen probe rows, and the w↦−w cube-symmetry
conjugacy verified mechanically on the nine witness points
(C-mirror-thm 9/9 — a theorem check, not a prediction).

## 3. The observed Part C locus (P-C2)

27 regime keys; 91 adjacent change-pairs, every one classified:

- ν=0 reader-sign: 30 (pure) + 4 (with corner walls) [E-020-5:
  was misbooked as 5; the pure double-wall pair (3,1/2)→(4,1/2)
  belongs to the bullet below]
- ν=1 composition: 28 (pure) + 6 (with corner walls)
- |δ|=2 level-1 edges: 16 (pure) + 1 (with the single wall)
- corner-wall-double δ=4ν+2|w|: 1 (pure) + 8 (combined) [E-020-5:
  was misbooked as 7]
- corner-wall-single δ=2ν+2|w|: 4 (pure) + 9 (combined)

The **10 between-key coincidences** are exactly the predicted
allowed coincidences, enumerated:

- 7 × edge+ ≡ ext at every ν ≠ 1/2 — the E-020-3(b) bite-domain:
  the level-1 edge δ=+2 bites from the LEFT in all 8 ν-rows
  (C-bite 8/8) and from the RIGHT only at ν=1/2 = ν_s(3).
- (4,1/2) ~ (5,1/2): the W6 stratum (ON the double wall,
  below-wall value) ≡ the strictly-below-wall row.
- (4,1) ~ (5,1): S2 ≡ W4 — the ν=1 composition merge makes the
  edge+ and intermediate-regime tuples coincide.
- (5,3/2) ~ (7,3/2): both just below the single-coordinate wall.

Bite-domain checks (C-bite 9/9) confirm the corrected E-020-3/E-020-4
structure: composition ν=1 is a B-LAYER no-op in the neg regime
(glued (4,1,4,4) on both sides, all 5 silent δ — while the GLOBAL
layer still splits: P_R³ 8→5); the silent side δ<−2|w| is uniform
(8/8 rows (−3,ν) ≡ (−2,ν)); δ=−2 bites only from the RIGHT (8/8 rows
(−2,ν) ≠ (−3/2,ν)) — the E-020-4 direction-word correction.

**The B-layer vs global-layer split of the ν=1 wall** is the run's
sharpest structural observation: composition cancellation is
box-UNIFORM in the global layer (P_R³ = 5 at ν=1 for ALL δ — the
certified box restores every parent with u-floor 0) but box-LOCAL in
the B-layer (it bites only where (1,·,·) parents exist, δ > −2|w|).
The registered d=2 CIII rows show the identical pattern (glued
(2,1,2,2) on both sides; P_R² 4→3 at ν=1 — calibration C5), so this
is a dimension-stable law of the size layer, not a d=3 artifact.

## 4. The M formula (E-020-pre-1) at d=3

M = 2 + |δ/w| + max(|δ/w|, |δ/ν|, |δ/(1−ν)|, |δ/(1+ν)|)
(zero denominators skipped) holds on 408 + 408 + 136 = 952 nets
across all three families — the pencil-point mechanism (every
collected plane — kinks AND P/Q monomial-differences — contains
P* = (−δ/w, 0, 0), forcing M0 = |δ/w|) is dimension-robust: prism
and non-prism certificates coincide because the pencil does all the
work.

## 5. Pre-run calibrations (calibrate_pred.py, ALL_PASS, preserved
in results/calibration-output.txt)

- C1: exp-017 class field == exp-013 cell_of, 408/408.
- C2/C3: the registered d=2 signature (per, glued, P_R²) AND the
  full signature with the fresh addendum global tuple are constant
  within all 18 (class, ν-piece) keys — M excluded per the frozen §0
  signature definition (it legitimately varies within a class).
- C4: registered w-mirror 136/136.
- C5: the silent-regime global ν=1 split confirmed in the
  registered CIII rows (the input to the P-C2 key design: the ν=1
  flag belongs in every regime key).

## 6. Process record (append-only log; nothing silently fixed)

- E-020-pre-1 (pre-freeze): M formula corrected from kink-only to
  include P/Q monomial-difference planes; calibrated 408/408 against
  registered M values BEFORE the freeze.
- E-020-pre-2 (pre-freeze): P-B5 stratum list corrected to the
  bite-domain {(1,4,1/2), (−1,4,1/2)}.
- E-020-1 (probe-caught, run-2's 6 FAILs preserved): the external
  Q-law — every T-cell carries a 0-term Q-piece: Q_B(ext) =
  4 + [any T-cell present]; Q_B(ext, ν=0) = 1. W6's pass confirmed
  the mechanism.
- E-020-2 (probe-caught): a probe-table f-spot slip (f(−1,1,1)=2,
  f is x₁-independent); the README §4.1 closed form was correct.
- E-020-3 (pre-run): bite-domain refinements for the remaining
  walls + the measurability formalization of P-A5/P-B4/P-C2
  (constancy within analytic keys; change-pairs cross key
  boundaries; coincidences allowed and reported).
- E-020-4 (pre-run): direction word in E-020-3(b) transposed —
  δ=−2|w| bites only from the RIGHT (the silent side is uniform);
  caught by operationalizing the bite claims as adjacency checks;
  no predicted value changed.

Probe arc: run-1 import crash (d3mach path), run-2 257/263 (the 6
FAILs → E-020-1/2), run-3 263/263, run-4 278/278 (ν<0 rows),
run-5 **306/306** (C_MAP regime rows) — all outputs preserved
(probe-output-run1..5.txt).

## 7. Honest scope (unchanged from the registration)

- Universe-limited: three designed families ([3,2,3,1] embedded,
  [3,2,3,1] tilted, [3,3,3,1] non-prism); the negative result is
  about THESE families, not a theorem. The wall-TYPE claim is
  supported at family scale exactly as exp-012/013/017 were.
- Census-visibility is only testable through Part A (no census
  layer at d=3).
- Part C has no independent second machinery: its anchors are the
  frozen witnesses + the mechanism predictions + the probe rows;
  Part C's map is a hand-derived + machinery-confirmed object.
- P_R semantics inherited (certified-box glued counts; the
  box-vs-global gluing caveat of exp-017 carries over).
- paths_s/FD counts remain unported at d=3 (exp-019 scope).

## 8. Machine truths (for prose; counted from the run)

15 registered predictions, all PASS. 6,071 checks, 0 fails. 952
nets. 266/257/91 change-pairs (A/B/C); 0/0/10 between-key
coincidences; 18/17/27 keys. 9 frozen witness/stratum tuples; 18
frozen probe rows reproduced. 7 internal δ-rows × 4 mechanism
checks. Costs: 157.1 s (A+B) + 85.3 s (C) sweeps; 260.6 s total
wall time, including the prediction-check phase outside the two
sweeps [E-020-5: previously miswritten as an equation; the parts
sum to 242.4 s]. Worst-case
per-net d=3 readout ≤ 1.4 s (probe). Artifacts: results.json 160 KB — no
member lists, per the disk discipline.

## 9. Consequences for the programme

- The size layer's wall inventory is dimension-STABLE in wall TYPE
  (two strength walls, both sign-census-invisible) while being
  dimension-SENSITIVE in corner geometry (moved prism wall;
  two-level non-prism walls) — the strongest evidence yet for
  M005 Remark 3's constructibility principle at the size layer.
- The B-layer/global-layer split of the ν=1 wall gives a clean new
  family-scale law: composition cancellation is a certified-box
  (global) wall everywhere and a small-box wall only on the
  (1,·,·)-parent side — box geometry, not strength, decides local
  visibility.
- exp-021 (REGION-at-d3) is unblocked: the readout machinery and
  the wall/minimality question can now be asked at d=3 with the
  two-level corner structure as a stress case for wall minimality.
