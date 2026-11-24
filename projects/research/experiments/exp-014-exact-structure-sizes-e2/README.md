# exp-014 — E2: exact structure sizes vs exponential maxima (the
# Hanin–Rolnick consistency probe, the path/region law, and the
# function-vs-computation decoupling)

Status: **RUN (2026-11-16); original pre-registration and amendments
preserved below. Post-run corrections appear at the end.** The standing
E2 direction, promoted to the queue top after the two phase
diagrams (exp-012/013) delivered controlled exact counts.

## The standing question and the honest scope

Hanin–Rolnick (NeurIPS 2019, arXiv:1906.00904, S-07
verified-verbatim): at initialization, expected activation-region
DENSITY in a cube is bounded (Thm 5: E[#regions]/vol ≤
(T·#neurons)^{n_in}/n_in!, continuous biases required);
trained-network claims are empirical. Our toy scale CANNOT probe
the exponential regime (5 units, 2 inputs: the naive path bound is
2^5 = 32 and the geometric bound is smaller) — so no quantitative
tension test is possible. What E2 CAN deliver, exactly:

1. **A sharp law** about the QDADD's size (below) — proof-grade,
   mechanically verified at scale.
2. **The function-vs-computation decoupling**, mechanically: f's
   TRUE region count vs the parameterization's FD path count within
   one function fiber (f = σ(x₂): 2 regions; paths span 3–18).
3. **Exact per-net structure sizes for random cohorts** (what HR
   bound on average, we compute exactly per net) + sparsity ratios
   vs the naive maxima (pilot consistency: 1.5–25% of 2^m).
4. **The local-constancy property** (M005): the size functions are
   constructible, locally constant, with algebraic walls — a
   property of the EXACT count that HR's average-case framework
   does not address (orthogonal refinement, no tension claimed).

## The path/region law (hand-proved here, verified mechanically)

At a full-dim parent pattern s of a [2,2,3,1] net, the level-2
rows have masked affine forms m₁, m₂, m₃ (sigmas of the DADD state).
Define:
- **z_s** = #rows whose masked form is ≡ 0 (the zero function),
- the **distinct nonzero forms** (grouped by identity as affine
  functions); **k_lin** = #distinct forms with nonzero linear part
  (the actual LINES),
- **cells_s** = #full-dim sign-combo regions of the distinct-form
  arrangement ∩ parent (computed exactly: dim2d over 2^k combos of
  the reduced sigma),
- **paths_s** = #full-dim (s,t) paths (the QDADD contribution).

**Law (P-1).** paths_s = cells_s · 2^{z_s}.
*Proof.* Group rows by form identity. For a nonzero form with
multiplicity m ≥ 2, two rows differing in their bits force the
region into {f = 0} (1-dim) — never FD — so on FD paths all rows of
a form share the cell's sign: each geometric cell realizes exactly
one sign pattern on the nonzero forms. A constant-nonzero form
contributes exactly its forced side (the other is empty). Each
zero-form row contributes NOTHING to the constraints, so its bit is
free: 2 per zero row, independently, all realizing the same
geometric cell (and the same terminal map: zero rows contribute 0
to the output). ∎

**Bound (P-2).** cells_s ≤ 1 + k_lin + C(k_lin, 2) (the plane line
arrangement bound; k_lin ≤ 3 ⟹ ≤ 7 per parent). Global path bound:
≤ 4 parents × 8 = 32 (trivial; equality would need every parent
full-dim with maximal multiplicity — report observed maxima).

## f's true region count (the gluing construction)

f is affine on each geometric cell (closed). Build a graph:
**vertices = geometric cells** — per full-dim parent s, the
full-dim sign-combos over the distinct NONZERO masked forms, i.e.
exactly the objects the Law counts as cells_s (the t-multiplicity
from zero forms collapses by construction: zero-form rows
contribute nothing to constraints or to the map); **edges** =
pairs of cells with (a) EQUAL terminal maps (a cell's map = the
terminal of any FD path realizing it; zero-form bits are free and
map-irrelevant) AND (b) a shared full-dim-1 boundary piece:
dim2d(region(c) + region(c′)) == 1, computed exactly. Same-parent
pairs and single-bit-neighbor parents are checked; parents
differing in ≥ 2 bits meet inside {u_j = 0} ∩ {u_k = 0} = a point
or empty, so those pairs provably have dim ≤ 0 and are skipped.
**f_regions = #connected components.** This is exact — no caveat.

**Pre-run erratum + refinement (2026-11-16, before any run).**
The first draft of this section built the graph on FD PATHS with
(i) same-geometric-cell pre-gluing, (ii) same-parent single-bit
t-flips, (iii) cross-parent SAME-t matching, plus an "upper bound
in degenerate cases" caveat. While implementing — before any run —
I found the caveat is REAL, via two concrete holes:
1. **Boundary-function rows.** A level-2 row reading only u_j
   (masked form = s_j·u_j up to scale, zero bias) has its bit
   FORCED to s_j on the {u_j ≥ 0} side and to 1−s_j on the other
   (the wrong side is the boundary line itself: never FD). Same-t
   matching then finds NO common t across that boundary and every
   cross-edge there is lost. This fires on EVERY fiber net (row 3
   of both families reads only u₂ across the s₂ boundary).
2. **Repeated masked forms.** Two rows with the identical nonzero
   form m (the dupe rows): the two geometric sides are realized
   only by the combos (1,1)/(0,0) on those rows; single-bit t-flips
   produce only the infeasible (1,0)/(0,1) (the kink line), so the
   shared line {m = 0} adjacency between the two FULL-DIM sides is
   lost.
The geometric-cell criterion above is immune to both (vertices are
cells, not paths; the dim check is symmetric and makes no bit
assumptions), so f_regions is EXACT and the caveat is retired.
P-3's validation target is unchanged and becomes an exact claim.

**Second pre-run erratum (2026-11-16, caught by the pre-run smoke
test on hand-verifiable specimens — C_0 returned f_regions = 4, not
2 — before the registered run).** The first implementation glued
cells only on dim==1 shared boundary pieces and skipped parent
pairs differing in ≥ 2 bits (assuming "two boundaries ⟹ meet in
points"). Both are wrong in one degenerate case: a CONSTANT
level-1 row, u_j ≡ 0, makes {u_j = 0} the whole box — the two
patterns s_j ∈ {0,1} then cover the SAME region (the double-cover:
C_0's four patterns = two regions), so (a) coinciding cells with
equal maps have dim-2 intersections and were not glued, and (b)
two-bits-apart parents can share full-dim-1 pieces. Fix (sound,
implemented): glue on equal maps AND dim2d(intersection) ∈ {1, 2};
dim==2 same-map overlap arises ONLY in the u ≡ 0 double-cover case
(non-constant u_j forces the intersection into the line {u_j = 0})
and is always a correct glue — two affine maps agreeing on an open
set are the same map (f is single-valued), so the union carries one
affine piece. No skip; every equal-map pair is checked.

**P-3 (machinery validation + decoupling):** for every fiber net
(595 nets, all computing σ(x₂), function-verified in
exp-009/012/013): f_regions == 2 EXACTLY (the {x₂ < 0} side glues
to one 0-map region; {x₂ > 0} to one x₂-map region; the s₂-flip
boundary separates them). Any deviation = a machinery bug or the
caveat firing — diagnosed honestly. Then the decoupling statement:
across the SAME 595 nets, FD paths span 3–18 while f_regions == 2:
function-level counting is blind to the parameterization's
computation structure.

## Cohorts (all exact Fractions)

- **FIBER**: the exp-012 grid (187: w × δ at ν = 1) + the exp-013
  grid (408: w × δ × ν) — 595 nets, f = σ(x₂) known.
- **R7** (generic-ish): 150 random [2,2,3,1] nets, all 19 entries
  drawn iid from {k/7: k ∈ [−7..7]} (includes 0; near-general
  position, HR's continuous-bias spirit).
- **R1** (degenerate-prone): 150 nets, entries from
  {−2, −1, 0, 1, 2} (small-grid coincidences: duplicate rows, zero
  forms, forced bits).

## Predictions (pre-registered)

- **P-1 (sharp, proved):** the Law holds for every net and every
  full-dim parent (~3000 parent instances across cohorts). A
  violation = a derivation or machinery error — diagnose.
- **P-2 (sharp, proved):** the cells bound holds; report observed
  per-parent maxima and global path maxima per cohort.
- **P-3 (sharp):** FIBER: f_regions == 2 for 595/595; decoupling
  (2 vs paths 3–18). RANDOM: the sandwich f_regions ≤
  Σcells_s ≤ paths for every net; distributions reported.
- **P-4 (cohort contrast, qualitative + exact reporting):**
  zero-form parent-instances (z_s > 0) are rarer in R7 than R1
  (exact cancellation is likelier on the 5-value grid). NO
  direction is pre-registered for mean path counts: genericity
  cuts more lines (more cells) but blooms multiply paths by
  2^{z_s} (more zero rows) — the two effects push opposite ways.
  [Pre-run amendment 2026-11-16: the first draft guessed "R7 mean
  ≥ R1 mean"; withdrawn as under-justified, before any run.] The
  histograms are the deliverable.
- **P-5 (sparsity, exact reporting):** per cohort: mean/max of
  paths/32 (the naive bound) and naive state counts
  (levels[0]/[1]/[2] sizes) — consistency with the pilot's
  1.5–25% observation and the naive-junk theme (naive ≫ FD on
  degenerate cohorts).
- **P-6 (HR scope, no mechanical claim):** the honest paragraph —
  toy scale cannot probe the exponential regime; Thm 5 is
  average-case with continuous biases; our contributions are the
  per-net exactness, the Law, the decoupling, and the
  local-constancy-with-walls property (M005) — orthogonal
  refinements; no tension with HR is claimed or tested.

## Scope and honest limits

- Single architecture [2,2,3,1] (the programme's deep specimen
  shape); d = 2; the box B = [−2,2]².
- f_regions is exact by construction (the pre-run erratum above
  retired the draft's upper-bound caveat); the fiber's 595/595
  validates the machinery on known functions spanning every wall
  type (edge, corner, sign, bloom, origin).
- The exponential-regime claim of the maxima literature is
  untestable here; E2 closes the standing direction with exact
  toy-scale facts and honest scope, not with an asymptotic test.

## Post-run audit (2026-11-16; supersedes incorrect prose above)

- The implemented criterion checks ALL equal-map pairs and glues
  intersection dimensions 1 OR 2; the earlier dim-1/neighbor-only
  paragraph is superseded by the smoke-test correction. Even two
  nonconstant level-1 forms can be proportional: their boundaries
  then coincide, invalidating the old two-bit skip independently
  of the zero-row example.
- The first erratum's boundary-function explanation is WRONG:
  at s_j=0 the masked row is zero, so BOTH t bits are available,
  not a forced opposite bit. That example does not establish a
  same-t failure. The repeated-form obstruction is valid. This
  prose error does not affect the implemented all-pair criterion.
- Function regions mean connected open local-affinity components
  in int(B), not necessarily convex regions. See M005 §7 for the
  proof of the graph criterion. The dimension-two arrangement
  bound is not dimension-independent; only the factorization is.
- The R7/R1 grids are DISCRETE and do not satisfy HR's continuity
  assumptions. Counts are descriptive, not a test of that theorem.
- This completes the structure-size probe, NOT the broader E2
  point-location/evaluation-efficiency direction, which remains open.
- The amended registered checks passed. The smoke-test failure,
  withdrawn prediction, and post-run prose corrections remain part
  of the record; a 'clean streak' is not a validation standard.
