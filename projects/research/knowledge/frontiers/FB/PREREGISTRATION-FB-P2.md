# PREREGISTRATION FB-P2 — the Union Law of wall-jump components, out-of-sample (fresh w)

**Registered 2026-11-19 (window 4), BEFORE any fresh-w run.**
Designer = this document; executor = a first-hand script importing
the FROZEN exp-026 machinery (run_fb1b.py) unmodified.  Second
hand at birth for any registered finding: λ68 (queued behind the
standing audit queue).

## Hypothesis under test (F-26.6 type side, out-of-sample)

The **Union Law** (in-grid 144/144 machine-verified by the
pre-registration calibration, frozen in
experiments/exp-031-type-side-correspondence-outofsample/):
at every wall point of the ν-family net, the set of KEY-2
components that jump (union over the six axis perturbations)
equals the union over the strata present of the stratum's
canonical pattern, with conditionals evaluated at the point:

- edge+ (δ = 2W):      {p(0,0).cells, p(0,1).cells, small_glob}
- edge− (δ = −2W):    {p(1,0).cells, p(1,1).cells, small_glob}
- tilted (δ = 2ν+2W, ν>0): {p(1,1).cells, small_glob}
- reader-sign (ν=0):  {big_glob, p(0,1).survP, p(0,1).survQ,
                       p(1,1).survP, p(1,1).survQ, small_glob}
                       ∪ ({p(1,1).cells} iff |δ| ≤ 2W)
- kink-cancel (ν=1):  {big_glob} ∪ ({small_glob} iff δ > −2W)
- shadowed loci (δ = ±(2ν+2W) off the registered walls):
  contribute nothing.

Component names exactly as diff_parts emits them (the 10-name
vocabulary above; nothing else may appear).  W = |w| throughout.
**F-B-2 tests this law at FRESH w, out of sample.**

## Universe (fresh in w; ν mixed fresh/in-grid BY DESIGN)

- w ∈ {3, 1/2, −1/2, −3} (fresh — same w set as exp-030).
- ν ∈ {1/3, 3, 4} fresh positive (edge/tilted strata);
  ν = −1/3 fresh negative (edges + shadowed loci);
  ν = 0 and ν = 1 in-grid ν at fresh w (reader-sign /
  kink-cancel strata — w-freshness is their out-of-sample axis).

Test points per w (W = |w|, exact Fractions):

- ν ∈ {1/3, 3, 4}:  δ ∈ {−2W, +2W, 2ν+2W, −(2ν+2W), 0, 2ν+2W+3}
- ν = −1/3:         δ ∈ {−2W, +2W, 2ν+2W, −(2ν+2W), 0, 2W+3}
- ν = 0:            δ ∈ {−2W, +2W, 0, 3W, 4W+1}
- ν = 1:            δ ∈ {−2W, +2W, 2+2W, −(2+2W), 0, −3W, 4W+2}

144 points, machine-checked pairwise distinct, no accidental wall
coincidences (checked: no fresh (w,ν) puts a tilted wall on an
edge; W ≠ 2 so the ν=1 dead-side point −3W never hits
−(2+2W)).  At ν ∈ {0,1} EVERY point is on its ν-wall (all
predicted to jump); no-jump controls exist only at ν ∉ {0,1}.

Predicted point classes (counts): edge+ 24, edge− 24, tilted 12,
kink∧tilted 4, reader pure 12 (6 sliver + 6 non-sliver), kink
pure 16 (8 u₁-live + 8 u₁-dead), kink∧shadowed 4, shadowed loci
+ controls 48.  Empty predicted union ⟺ predicted NO jump.

## Protocol (mirrors fb1b exactly)

eps = 1/256; six axis perturbations (w±, d±, n±); exact
Fractions; KEY 2 = fb1b.type_key, canonical = fb1b.canonical,
diff_parts = fb1b.diff_parts, key_at = fb1b.key_at (frozen
exp-026 code, imported unmodified).  Per point: base key + 6
perturbed keys; per-direction component diffs; UNION = set union
over jumping directions.  Also record run_fb1b.wall_strata tags
per point (bookkeeping only; adjudication is against the frozen
wall formulas above, and any tag/formula discrepancy is reported
verbatim).

## Kill criteria (pre-committed; no post-hoc rescue)

- K1: any point whose UNION differs from the law's prediction
  (missing or extra component) — recorded verbatim.
- K2: any jump at a predicted-calm point (empty predicted union).
- K3: any predicted-jump point with an empty observed union.
- K4: any component outside the 10-name vocabulary at any point.
- Verdict: ALL points exact → the Union Law holds out-of-sample
  (fresh w), and F-26.6's type side upgrades from descriptive
  in-grid to preregistered out-of-sample confirmation.  ANY
  deviation → the law is scoped/refined by exactly what failed;
  every deviation is recorded verbatim and reported.

## Cost accounting (honest)

144 points × 7 type_key calls = 1008 keys, CPU-only, exact
arithmetic, single process.  The in-grid calibration (144 jump
points × 7) took 50 s; the fresh run is expected in the same
range (both logged verbatim).

## Two-hands provenance

The in-grid union calibration ran BEFORE this registration
(probe-before-registration; its artifacts are frozen alongside
exp-031 and its numbers are quoted in the ANALYSIS layer of
exp-026).  It touched ONLY in-grid points — every fresh-w
prediction in this document is untested until the registered run.
The executor writes no files before the run log; the run output is
frozen verbatim; results adjudicated against THIS document only.

---

## DATED ERRATUM (2026-11-20, second-hand λ68, prose-count only; the
## registered δ-lists, law, kill criteria, and run are UNAFFECTED)

The "Predicted point classes" sentence above says "reader pure 12
(6 sliver + 6 non-sliver)". From the registered δ-lists the split
is **4 sliver (δ = 0) + 8 non-sliver (δ = 3W, 4W+1)**; the
exp-031 README's shape table already records the correct 4/8. This
is a third prose-count slip in the same sentence family as the
two recorded at execution (kink 16→12, calm 48→52 — those two
cancel in the 144 total; this one does not affect any total). The
adjudication was per-point against the formula, never against
prose counts. Caught by second hand λ68 (audits/
critique-l68-f31-union-law.md, Item 1); verified against the
frozen universe reproduction (144/144) and the README's own shape
table.
