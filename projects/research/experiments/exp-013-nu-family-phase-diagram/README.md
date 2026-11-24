# exp-013 — The ν-family phase diagram: reader-sign walls, the
# zero-form bloom, and the SIGNED-matching gap in the correspondence
# condition (second phase-diagram probe; stresses M005 beyond the
# dupe structure)

Status: **PRE-REGISTERED (2026-11-16), not yet run.** Everything
below was hand-derived BEFORE any mechanical run. This is the
STATE next-actions item-1 probe: a second family with (a) NEW wall
types beyond the w-family's, (b) evidence on the matching-generality
of M005 Prop 2 — which this probe's hand derivation already shows is
INCOMPLETE as stated (see §4: the signed-matching gap).

## The family

N(w, δ; ν) = [2,2,3,1]:
  L1: A₁ = [[w,0],[0,1]], b₁ = (δ, 0)        u₁ = w·x₁ + δ, u₂ = x₂
  L2: A₂ = [[1,−ν],[1,−ν],[0,1]], b₂ = (0,0,0)   (rows 1,2 DUPLICATE)
  out: W = (1,−1,1), C = 0

**Function (ALL (w, δ, ν)):** v₁ = σ(u₁) − νσ(u₂) = v₂, so the output
cancels the dupe pair for every ν; v₃ = σ(u₂) = σ(x₂);
**f ≡ σ(x₂) on all of ℝ³-parameter space** (the w-family is the
ν = 1 slice; exp-012's diagram is the ν = 1 plane). All members
violate BBM P.a/P.c (the u₁-kink is swallowed by the dupe pair) and
GM cancellation-freeness.

Masked forms at s = (s₁, s₂):
  m₁ = m₂ = s₁w·x₁ − ν·s₂·x₂ + s₁δ      m₃ = s₂·x₂

## Hand derivation (the (δ, ν) plane at fixed w ≠ 0)

**Side-trichotomy lemma.** For an affine form m on a 2-dim parent
polygon P: the {m ≥ 0} side is FD ⟺ max_P m > 0; the {m ≤ 0} side
is FD ⟺ min_P m < 0. (Vertex method; strict, so line-touches are
junk.) The dupe rows force t₁ = t₂ on FD paths unless m₁ ≡ 0 (the
zero-form case, where t₁ ≠ t₂ regions = the parent: FD — the
BLOOM). m₃ = s₂x₂ forces t₃ = 1 at s₂ = 1 and vanishes at s₂ = 0.

**Per pattern** (level-1 feasibility is ν-independent: s₁ sides by
|δ| vs 2|w|; s₂ always both):
- **(1,1)** [P = {u₁ ≥ 0, x₂ ≥ 0} ∩ B]: m₁ = wx₁ − νx₂ + δ; the
  foot (−δ/w, 0) always has m₁ = 0. Vertices: foot, (−δ/w, 2) with
  m₁ = −2ν, and the box corners (2|w| + δ > 0 side).
  - internal (|δ| < 2|w|): max > 0 always (corner 2|w|+δ > 0);
    min < 0 ⟺ −2ν < 0 ⟺ **ν > 0** (the (−δ/w, 2) vertex). So:
    ν > 0: 2 FD paths; ν = 0 (m₁ = u₁ ≥ 0 on P): 1 FD path
    (t = (1,1,1)); ν < 0 (min = 0 at the foot): 1 FD path
    (t = (1,1,1)).
  - external δ > 2|w| (P = {x₂ ≥ 0} ∩ B): max > 0 always;
    min < 0 ⟺ δ − 2|w| − 2ν < 0 ⟺ **ν > (δ − 2|w|)/2**
    (generalizing exp-009's |w| > 3/2 law = the ν = 1 slice: the
    corner wall is the LINE δ = 2ν + 2|w|). So: 2 paths iff
    ν > (δ−2|w|)/2, else 1.
  - ν ≤ 0 never cuts in the external regime (ν > (δ−2|w|)/2 ≥ 0
    impossible).
- **(1,0)** [P = {u₁ ≥ 0, x₂ ≤ 0} ∩ B]: s₂ = 0 kills ν: m₁ = u₁ ≥ 0
  on P (t₁ = 1 forced-FD; the t₁ = 0 side is the 1-dim/empty
  level-1 boundary), m₃ ≡ 0 frees t₃: **2 FD paths, ν-independent**
  — t = (1,1,0), (1,1,1).
- **(0,1)** [P = {u₁ ≤ 0, x₂ ≥ 0} ∩ B]: s₁ = 0 kills (w, δ):
  m₁ = −νx₂; m₃ = x₂ forces t₃ = 1.
  - ν > 0: m₁ ≤ 0 on P: t₁ = 0 forced: **1 path, t = (0,0,1)**.
  - ν < 0: m₁ ≥ 0 on P: t₁ = 1 forced: **1 path, t = (1,1,1)** —
    same count, DIFFERENT index.
  - ν = 0: m₁ ≡ 0: **THE ZERO-FORM BLOOM: 4 paths** (all (t₁,t₂)
    combos, t₃ = 1).
- **(0,0)**: m₁ ≡ m₃ ≡ 0: **8 paths**, ν-independent.

**Terminals on FD paths:** T = (t₁−t₂)·[m₁] + t₃·[m₃]; on FD paths
either t₁ = t₂ or m₁ ≡ 0 ⟹ T = t₃(0, s₂)·x — ν-independent given
the path index (x₂-map at s₂ = 1; 0-map at s₂ = 0).

## THE CLASS MAP (pre-registered; (δ, ν) at fixed w ≠ 0)

Grading order (1,1),(1,0),(0,1),(0,0). FD path sets given exactly.

| Class | Region | States | Paths | Grading | Key indices |
|---|---|---|---|---|---|
| C_I | internal, ν > 0 | 4 | 13 | 2,2,1,8 | (1,1): (1,1,1),(0,0,1); (0,1): (0,0,1) |
| C_I⁰ | internal, ν = 0 | 4 | 15 | 1,2,4,8 | (1,1): (1,1,1); (0,1): BLOOM×4 |
| C_I⁻ | internal, ν < 0 | 4 | 12 | 1,2,1,8 | (1,1): (1,1,1); (0,1): (1,1,1) |
| C_IIa | δ > 2\|w\| ∧ ν > (δ−2\|w\|)/2; ∪ wall δ=2\|w\| ∧ ν>0 | 2 | 4 | 2,2 | (1,1): both |
| C_IIb | δ > 2\|w\| ∧ ν ≤ (δ−2\|w\|)/2 (ALL ν ≤ 0 included); ∪ wall δ=2\|w\| ∧ ν≤0 | 2 | 3 | 1,2 | (1,1): (1,1,1) |
| C_III | δ ≤ −2\|w\|, ν > 0 | 2 | 9 | 1,8 | (0,1): (0,0,1) |
| C_III⁰ | δ ≤ −2\|w\|, ν = 0 | 2 | 12 | 4,8 | (0,1): BLOOM×4 |
| C_III′ | δ ≤ −2\|w\|, ν < 0 | 2 | 9 | 1,8 | (0,1): (1,1,1) |

**8 index-wise classes; 7 abstract signatures** (C_III and C_III′
share (2, 9, (1,8)) — see §4). Walls: |δ| = 2|w| (level-1 edge
wall), δ = 2ν + 2|w| (the TILTED corner wall, ν > 0), and **ν = 0
(the READER-SIGN wall — new type: the level-2 row stops reading u₂;
on it the zero-form bloom appears)**. The ν = 0 wall splits the
internal cone (13 | 15 | 12) and the silent side (9 | 12 | 9) but
NOT the δ > 2|w| regime (C_IIb across all ν ≤ (δ−2|w|)/2): the
sign of the reader only matters where s₁ = 0 patterns exist or the
parent is cut — a wall-type asymmetry.

## The signed-matching gap (pre-registered observation)

C_III (ν > 0) and C_III′ (ν < 0) have EQUAL signatures and
isomorphic QDADDs via the map: state-level identity, path-level
**bit-complement of the dupe rows** at (0,1): (0,0,1) ↦ (1,1,1),
identity at (0,0) (the 8-set is complement-invariant). Terminals
match. BUT no unit matching (π₁, π₂) induces this: π₁ must fix the
state (0,1) (π₁ = swap sends it to the absent (1,0)); and no
coordinate permutation π₂ maps (0,0,1) ↦ (1,1,1) (permutations
preserve Hamming weight: 1 ≠ 3). **Prediction: the correspondence
exists mechanically; all 12 (π₁, π₂) fail to transport it; hence
M005 Prop 2's matching family must be extended to SIGNED matchings
(per-unit negation data — the depth-2 shadow of M003 N1/2.3's
bitwise-complement correspondences). To be recorded as Prop 2′.**
(The internal cone does NOT have this pair: C_I vs C_I⁻ differ in
counts — genuinely distinct.)

## Predictions (pre-registered)

Grid: w ∈ {1, −1, 2} × δ ∈ {−7, −5, −4, −3, −2, −3/2, −1, −1/2, 0,
1/2, 1, 3/2, 2, 3, 4, 5, 7} × ν ∈ {−2, −1, −1/2, 0, 1/2, 1, 3/2,
2} — 408 points, exact Fractions.

- **P-1 MAP:** every point's FD pattern set, per-pattern grading,
  total, AND FD path index sets match the table above. 408/408
  expected; any miss is diagnosed honestly (map corrected or
  recorded, exp-010/011 precedent).
- **P-2 CENSUS (sharp):** class counts over the grid:
  C_I 100, C_I⁰ 25, C_I⁻ 75, C_IIa 28, C_IIb 76, C_III 52,
  C_III⁰ 13, C_III′ 39 (total 408; w=1 slice: 28/7/21/10/30/20/5/15,
  w=−1 identical, w=2: 44/11/33/8/16/8+4/2+1/6+3 — see run for the
  exact split).
- **P-3 WITHIN-CLASS:** 30 seeded pairs per class: FD sets, dims,
  terminals equal index-wise.
- **P-4 THE COMPLEMENT CORRESPONDENCE:** ≥ 10 seeded pairs
  (silent-side ν>0 net) × (silent-side ν<0 net): the bit-complement
  map (identity outside (0,1)) transports FD sets exactly, dims
  equal, terminals equal. AND the exhaustive negative check: none
  of the 12 (π₁, π₂) unit matchings transports any such pair
  (Hamming-weight obstruction, hand-argued above, verified
  mechanically).
- **P-5 SEPARATION:** distinct classes ⟹ distinct (signature +
  (0,1)/(1,1)-path indices); the ONLY signature collision is the
  pre-registered C_III/C_III′ complement pair. Abstract-iso classes:
  7; index-wise classes: 8.
- **P-6 FUNCTION:** all 408 compute σ(x₂) (n = 500 exact).
- **P-7 FINGERPRINT:** all 408 FD fingerprints = {0-map, x₂-map}.
- **P-8 W-ROBUSTNESS:** the w = −1 slice's per-point class equals
  the w = 1 slice's at the same (δ, ν) (136-point identity); the
  w = 2 slice follows the same formulas (2|w| = 4, corner wall
  δ = 2ν+4).
- **P-9 NAIVE (report only):** naive terminal sizes per point
  recorded; no sharp prediction (junk tracks parameter position).

## Scope and honest limits

- w = 0 excluded from the main grid (exp-012 covered the axis at
  ν = 1; the w = 0, δ = 0, ν ≠ 0 points re-derive exp-012's C_0
  structure — noted, not re-verified).
- The map is for THIS family; the constructibility principle gains
  a second instance with new wall types (sign walls, tilted corner
  walls), still not a general theorem.
- Prop 2′ (signed matchings) will be stated only after P-4
  confirms; its general form (which sign patterns are admissible)
  is NOT attempted here.
