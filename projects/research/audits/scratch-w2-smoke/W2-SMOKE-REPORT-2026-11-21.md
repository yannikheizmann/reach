# W2 PROBE-SMOKE REPORT — 2026-11-21

**EXPLORATORY ONLY (GOAL.md §18). No claims, no statuses.** Observations
from a first-hand feasibility smoke of the four newly promoted embryonic
candidates' probe batteries (H013, H014, H015, H016; proposals in
audits/creative-wave2-2026-11-21.md, records in hypotheses/). Everything
below feeds eventual prereg designs; nothing here is a FINDING.

Worker: W2 probe-smoke subagent. Subsample: **rand02, rand11, rand25**
(3 of the 28 exp-037-certified cohort nets, LCG loader
`exp-028-hinge-expansions/run_fc1.py::random_net`, imported unmodified).
Machinery: `exp-018-exact-rep-efficiency/reps.py` + its `tropics`
(exp-017) namespace, imported unmodified via importlib (pattern of
audits/scratch-exp038-landing/lambda80-verify-probe.py). All arithmetic
exact `Fraction`s.

CPU discipline: run at `nice 15` concurrent with FG-P1b. **Total smoke
wall time: 0.38 s** (plus 0.1 s self-tests). No single computation came
within two orders of magnitude of the 30 s abort cap; the ~10 min budget
was never approached. Nothing was aborted.

Artifacts in this directory: `w2_smoke.py` (the probe, with built-in
self-tests), `w2_smoke_log.txt` (run log), `w2_smoke_output.json` (raw
results). No frozen record, hypothesis file, knowledge file, or
STATE.md was touched.

---

## Method notes (read first — they qualify every observation)

- **Light-weight cell/wall extraction.** `reps.build` was NOT run (its
  dense 2^W pattern table and `tropical_box` cross-check are the heavy
  parts). Instead `w2_smoke.py::analyze` replicates `reps.build`'s
  cell-enumeration and wall-adjacency loops verbatim (masked forms →
  per-parent `subset_cells` → same-parent one-bit + cross-parent one-bit
  adjacency → `canonical_line` dedup) and stops before the pattern
  table. Sanity per net: 3/3 sampled cell affine terms agree with
  `net_eval` at the cell centroid; wall lists are the same objects the
  frozen machinery produces.
- **Scratch geometry is NEW code, self-tested.** Exact polygon vertex
  enumeration (the `dim2d` pattern: pairwise line intersections
  satisfying all `a·x ≤ b` constraints), exact CCW ordering, exact
  Sutherland–Hodgman clipping, and an exact Green's-theorem polygon
  monomial integral. Self-tests in the script (all passed): unit square
  and triangle monomial integrals; five known 2×2 rational-square-root
  cases; the H016 procedure certifies a KNOWN separable net
  (relu(x1)+relu(x2)) and rejects a KNOWN non-separable one (with
  positive rigorous lower bound). Two scratch bugs were found and fixed
  during the smoke (a Green's-formula orientation slip and a Python
  `id()`-based cache collision) — noted here because the eventual prereg
  should re-derive these engines independently rather than trust this
  scratch file.
- **Certified boxes are huge relative to the kink structure** (M = 81,
  595/2, 521/66 for the three nets). Several observations below are
  dominated by far-field behavior for that reason; the prereg must
  decide the normalization (per-box vs per-kink-region) before any
  spectrum comparison means anything.

---

## 1. H016 — additive separability (PRIORITY 1)

**What ran (per net, exact):** a *decision procedure*, not just a
measurement. Fix the anchor (0,0) and the two axis slices u(x1) :=
f(x1,0), v(x2) := f(0,x2). Then

  f separable on B  ⟺  H(x) := f(x) − u(x1) − v(x2) + f(0,0) ≡ 0 on B,

because H ≡ 0 exhibits f as a sum of univariate functions, and any
separable f makes H vanish identically. H is continuous PWL and affine
on each (f-cell × vertical strip × horizontal strip); the strips are
cut at the wall crossings of each slice (u's slope can only change at
wall crossings, since walls are exactly the term-changing lines — and a
1/4,1/2,3/4 collinearity spot-check on every interval passed for both
slices on all three nets). H ≡ 0 was therefore certified by exact
evaluation at ALL vertices of ALL full-dim subregions (14–33 per net,
seconds-scale), and non-separability by any single nonzero vertex
value (a rigorous witness, since separability forces H ≡ 0).

For non-separable nets a **rigorous lower bound** on the L∞ distance to
the additive family was computed exactly: for any separable s,
‖f−s‖∞ ≥ |Δ|/4 where Δ is the four-corner mixed difference of f on any
rectangle in B (Δ(s) ≡ 0, |Δ(g)| ≤ 4‖g‖∞). Rectangles were sampled on
the slice-breakpoint grid (±1 interval steps, exact evaluation).

**Timings:** rand02 0.06 s, rand11 0.02 s, rand25 0.03 s.

**Observations (no claims):**

| net | certified separable? | witness (H ≠ 0) | max abs H at subregion vertices | rigorous LB on dist(f, additive family), L∞ | LB / (2M) (approx.) |
|-----|----------------------|------------------|----------------------------|----------------------------------------------|----------------------|
| rand02 | **no** | H(395/174, 195/58) = 385/348 | 1291/9 | 2233/72 | 0.191 |
| rand11 | **no** | H(−595/2, 17/6) = 7/27 | 3094/27 | 2065/72 | 0.048 |
| rand25 | **no** | H(20/33, −7/6) = −7/27 | 3647/297 | 273/88 | 0.196 |

- 0/3 separable on this subsample, each with a small exact rational
  witness *near the kink structure* (witness points are subregion
  vertices close to wall crossings, not far-field points).
- The absolute LB values are box-scale-dominated (witness rectangles sit
  near the box corners, far field); the box-normalized values spread
  over roughly 0.05–0.20 — i.e. the normalized spectrum is NOT
  obviously degenerate at n=3. This is an observation about 3 nets
  only; the 28-net spectrum is a prereg question.
- The exact-both-ways decision procedure above is *stronger* than the
  proposal's "per-cell Δ₁Δ₂" sketch (which is affine-zero on every cell
  by construction and so cannot decide anything by itself). **Surprise
  worth preregistering:** the slice-residual H-procedure is a genuine
  exact separability decision procedure at cohort scale at ~20–60 ms
  per net, and it reuses only frozen machinery + elementary exact
  geometry.

**Needs registered design:** the 28-net census + the trained-cohort
differential (exp-024 substrate); the choice of normalization for the
distance spectrum; independent second-hand re-derivation of the
geometry engines; the degenerate-family (exp-028 collapsed configs)
stratum where the pocket is most plausible.

---

## 2. H013 — iterative-root factorization, necessary-condition battery

**What ran (per net, exact):** (a) wall-class census per the M010
vocabulary (X: vertical, a1=0; Y: horizontal, a2=0; D0/D1: normal
parallel to W2 row 0 / row 1 — W1 = I in this architecture); parity and
class-union halving observations; (b) the far-field slope algebra.

**Timings:** < 0.01 s per net.

**Observations:**

| net | W | census X/Y/D0/D1/OTHER | W parity | class-union subsets of size W/2 |
|-----|---|------------------------|----------|-------------------------------|
| rand02 | 7 | 3 / 2 / 1 / 1 / 0 | odd | none possible |
| rand11 | 3 | 1 / 1 / 0 / 1 / 0 | odd | none possible |
| rand25 | 4 | 2 / 1 / 1 / 0 / 0 | even | {X} and {Y,D0} |

- No wall fell outside the four M010 classes (expected — that class
  statement is already PROVEN machinery-side; recorded as corroboration
  only, not evidence).
- Half-generation signature, exploratory proxies: rand02 and rand11
  have odd W, so no exact two-class halving of the wall set exists at
  all (a free necessary-condition kill for those nets *under any
  reading that demands an equal split*); rand25 (W=4) admits class-union
  halvings. These are proxies only: the real condition (W_g ⊆ W(f) plus
  g-image closure) needs a candidate g and is a registered-design
  object.
- **(b) slope-algebra — a definitional surprise worth preregistering:**
  the proposal's leg (b) as written ("the far-field affine slope A of f
  … exact 2×2 canonical-form test") is **ill-typed for this cohort's
  architecture**: f is [2,2,2,1], i.e. a scalar map ℝ²→ℝ, so its
  far-field slope is a 1×2 row (recorded exactly: rand02 (−11/12,
  −119/36); rand11 (−5/3, −1/18); rand25 (−53/18, 3/2)), and g∘g = f
  would require g: ℝ²→ℝ². The literal battery cannot even be stated for
  scalar-output nets; the prereg must first define the intended
  composition type (e.g. vector-output variants, or a typed notion of a
  "half-step" map whose twice-iteration equals f). As the nearest
  meaningful 2×2 object, the hidden map's far-field Jacobian W2 was
  tested instead: **none of the three admits a rational square root**
  (det W2 = −29/9, −8/9, −37/18 — all negative, hence never rational
  squares; the 2×2 canonical-form test used is self-tested against five
  known cases, including the derogatory scalar case where roots always
  exist, e.g. B=[[0,λ],[1,0]] for λI).

**Needs registered design:** a well-typed statement of the necessary
condition for scalar-output nets; the real g-image wall-closure check;
any constructive solve (explicitly out of smoke scope per the brief).

---

## 3. H014 — exact moment fingerprint

**What ran (per net, exact):** moments M(α) = ∫_B x₁^α₁ x₂^α₂ f(x) dx
to **bidegree 4** (15 moments; the brief's light version, not the
proposal's M=8), by exact per-cell Green's-theorem integration of the
cell's affine term against each monomial (degree ≤ 5 integrals, pure
Fractions).

**Timings:** rand02 0.03 s, rand11 0.02 s, rand25 0.02 s (including the
area cross-check).

**Built-in exactness check:** Σ cell areas = (2M)² for every net
(26244, 354025, 271441/1089 — all match), so the cell tiling used by
the integrator is a genuine partition of the certified box.

**Observations:**

- **All three pairwise comparisons separate at the very first moment
  α = (0,0)** (i.e. ∫_B f already differs), and in fact all 15/15
  moments differ in each pair. On this subsample the low-order
  fingerprint separates maximally — the interesting prereg question
  (the minimal separating order for *hard* pairs, e.g. same-|outw| or
  degenerate-family nets, and the byte accounting vs bytes_region) is
  untouched by a subsample where everything separates at order 0.
- Moment numerators get large fast (the certified boxes are huge, and
  x⁴-moments over an M=297 box carry ~20-digit numerators): the raw
  Fractions are in w2_smoke_output.json. A byte-cost comparison against
  bytes_region/bytes_dag at these box scales will be dominated by
  integer-size, not moment count — a design observation the eventual
  prereg must handle (e.g. normalized/scaled moments, or a fixed
  small working box like exp-038's [−4,4]² for comparability).

**Needs registered design:** the 28-net minimal-separating-order census
(the actual probe (3a) of the record); byte accounting vs the frozen
columns; the layer-recursive integration question; the box choice.

---

## 4. H015 — comparison key / order type

**What ran (per net, exact):** 9×9 canonical grid on the certified box
(x_k = −M + k(2M)/8, exact rationals), f evaluated exactly at all 81
anchors; order key = strict-rank vector in canonical row-major order +
tie structure (distinct-value groups with multiplicities); canonical
encoding `R:<ranks>|T:<value*mult>`, raw UTF-8 byte length recorded.

**Timings:** < 0.01 s per net.

**Observations:**

| net | distinct values among 81 anchors | max tie multiplicity | canonical encoding bytes |
|-----|-----------------------------------|----------------------|--------------------------|
| rand02 | 25 | 25 | 520 |
| rand11 | 9 | 59 | 284 |
| rand25 | 21 | 30 | 460 |

- **The three order keys differ pairwise** (as full preorders: rank
  vector + tie structure; recorded as `H015_order_keys_differ` in the
  JSON). On this subsample the key separates.
- **Grid-coarsening trap, live and quantified (E-028-d analogue — worth
  preregistering as the concrete trap instance):** on the huge
  certified boxes the 9×9 grid mostly samples the far field, where f is
  affine; ties are massive (up to 59/81 anchors in one value class),
  and the rank patterns are near-cartesian (e.g. rand02's rank rows
  repeat `56,56,56,56,56,46,34,20,5` per grid row — the key is mostly
  encoding a monotone far-field, not the kink region). The order key's
  content is thus extremely sensitive to the box/grid choice: same net,
  different canonical grid ⇒ qualitatively different key. The eventual
  prereg must fix the grid by a rule tied to the kink structure (not
  the box), or record the key per grid as part of the object.
- Tie structure itself is informative here (nets differ in tie-group
  count: 25 vs 9 vs 21), but on far-field-dominated samples this is
  mostly a statement about the affine far-field slope.

**Needs registered design:** grid-choice rule; the 28-net separation
matrix vs func_key; byte-cost comparison vs bytes_region; the
compressibility leg (rank-vector entropy) with exp-039/exp-043 tooling.

---

## Summary for the orchestrator (observations only)

1. **All four batteries are machinery-feasible at seconds scale** on
   the subsample (whole smoke: 0.38 s). Nothing hit the abort cap;
   nothing needs a registered design *on cost grounds* — the full
   28-net versions stay seconds-to-minutes scale.
2. **H016 (P1):** the smoke produced an exact both-ways separability
   *decision procedure* (slice-residual H, vertex-exact on the
   cell×strip refinement) stronger than the proposal's sketch; 0/3
   separable, exact rational witnesses near kink structure, rigorous
   L∞ lower bounds with a non-degenerate box-normalized spread
   (≈0.05–0.20) at n=3. Prereg-ready observations, pending the
   normalization choice and the degenerate-family stratum.
3. **H013:** wall census behaves (all walls in M010 classes; odd-W nets
   admit no wall-set halving at all); but leg (b) as proposed is
   **ill-typed for scalar-output nets** (f: ℝ²→ℝ) — a definitional gap
   that must be fixed before any prereg; the nearest 2×2 object (W2)
   admits no rational square root on any of the three (negative dets).
4. **H014:** exact bidegree-4 moments work, exactness cross-checked by
   area identity; all pairs separate at order 0 — the informative
   questions (hard pairs, minimal order, byte cost) need the full
   cohort and a box-comparability decision (huge certified boxes make
   raw moment bytes box-dominated).
5. **H015:** keys separate pairwise, but the grid-coarsening trap is
   live and quantified: on certified-box-scaled grids the key is mostly
   a far-field ranking with massive ties (up to 59/81). The prereg must
   tie the anchor grid to the kink structure, not the box.
6. **Surprises (each a prereg-registration success per the brief):**
   the H-procedure upgrade for H016; the H013(b) type obstruction; the
   box-domination of both H014 bytes and H015 keys.

**[DATED NOTE 2026-11-21 (λ84 SMOKE-REC, adjudicated): the §2
"far-field slope" records for rand11 and rand25 are the ALGEBRAIC
all-active rows outw·W₂ (w2_smoke.py:488–490, no realization
check) — unrealizable for those two nets (their fully-active
regions are provably empty; see the H013 repair lane's row-sign
proofs). Only rand02's row is a realized far slope. The recorded
values are therefore fictitious as "far-field slopes" for
rand11/rand25 (true far rows differ). Nothing registered rests on
them: the smoke's leg (b) was adjudged ill-typed and superseded by
the H013 design-repair.]**
