# exp-012 — The (w, δ) QDADD PHASE DIAGRAM: the deep QDADD class as a
# constructible function of parameters (joint-level condition, first
# complete computation)

Status: **PRE-REGISTERED (2026-11-16), not yet run.** Everything below
was hand-derived BEFORE any mechanical run, continuing exp-009's
family N(w, δ) but over the ENTIRE parameter plane (including w = 0
and δ < 0, never tested before).

## The question (the deep-frontier item, STATE next-actions 1)

What is the joint-level (masked-form) condition that separates
corresponding from non-corresponding QDADDs in the non-generic
stratum? exp-009 established: unit-level regime preservation is
REFUTED as the right formulation; the operative geometry lives at the
JOINT (masked-form hyperplane) level. This experiment makes that
fully quantitative for the specimen family: a COMPLETE map of the
QDADD isomorphism class over the whole (w, δ) plane, with explicit
algebraic walls — the first computed "QDADD phase diagram". The
fingerprint stays function-canonical (T-FP) on the whole plane; the
class varies. The map IS the answer at family scale:
correspondence ⟺ same cell of the wall arrangement.

## The family (exp-009's, extended to all (w, δ) ∈ ℝ²)

N(w, δ) = [2,2,3,1]:
  L1: A₁ = [[w,0],[0,1]], b₁ = (δ, 0)          u₁ = w·x₁ + δ, u₂ = x₂
  L2: A₂ = [[1,−1],[1,−1],[0,1]], b₂ = (0,0,0)  (rows 1,2 DUPLICATE)
  out: W = (1,−1,1), C = 0

**Function (ALL (w, δ), including w = 0):** v₁ = σ(u₁) − σ(u₂),
v₂ = v₁, so the output cancels the dupe pair; v₃ = σ(u₂) = σ(x₂);
f = σ(v₃) = σ(σ(x₂)) = σ(x₂). The u₁-cancellation never reads u₁:
**f ≡ σ(x₂) on the ENTIRE plane** (one fiber; the family is a
2-parameter probe of the fiber).

**Conditions violated (all points):** BBM P.a (widths 2→3 increase),
P.c (the u₁-kink is swallowed by the duplicate level-2 pair), GM
cancellation-freeness. The whole plane is outside Corollaries 4.7/4.8.

## Hand derivation of the class map (recorded before the run)

### Level-1 feasibility (parent regions ∩ B, closed constraints)

s₁ = 1 needs {u₁ ≥ 0} ∩ B full-dim ⟺ max_B u₁ > 0 ⟺ **δ > −2|w|**;
s₁ = 0 needs min_B u₁ < 0 ⟺ **δ < 2|w|**; s₂ = 0/1: always both
full-dim ({x₂ ≷ 0} cuts B). So:
- |δ| < 2|w| (w ≠ 0): 4 patterns; δ > 2|w|: s₁ forced 1 (2 patterns);
  δ < −2|w|: s₁ forced 0 (2 patterns); the walls δ = ±2|w|: the
  empty side is a 1-dim segment (degenerate junk, not full-dim) —
  full-dim structure matches the adjacent external side.
- w = 0: u₁ ≡ δ constant: δ ≠ 0 forces s₁ (one side EMPTY, not
  degenerate); **δ = 0: u₁ ≡ 0, BOTH s₁ sides = all of B: 4
  full-dim patterns (a double-cover)**.

### Level-2 masked forms (at pattern s = (s₁, s₂))

m₁ = m₂ = (s₁w, −s₂)·x + s₁δ    (the dupe rows)
m₃ = (0, s₂)·x + 0

KEY: at s₁ = 0 the masked forms FORGET (w, δ) entirely; at s₁ = 1
they carry BOTH. (The level-2 layer probes u₁ only when u₁ fires —
the δ-asymmetry of the map below is this, made visible.)

### Per-pattern full-dim path analysis

- **(1,1)** [parent P = {u₁ ≥ 0, x₂ ≥ 0} ∩ B]: m₃ = x₂ ≥ 0 on P:
  t₃ = 1 forced (t₃ = 0 is the 1-dim axis). m₁ = wx₁ − x₂ + δ with
  line L = {x₂ = wx₁ + δ}. Dupe rows ⟹ t₁ = t₂ on full-dim paths
  (t₁ ≠ t₂ = the kink line {m₁ = 0}, 1-dim). t₁ = 1 (below L): always
  full-dim (points near the u₁ > 0 part of the axis — EXCEPT at the
  origin where u₁ ≡ 0 and the below-L side is empty). t₁ = 0 (above
  L): full-dim ⟺ max_P φ > 0 for φ = x₂ − wx₁ − δ, checked at P's
  vertices:
  - vertical line box-internal (|δ| < 2|w|, w ≠ 0): the vertex
    (−δ/w, 2) gives φ = 2 > 0 — **CUT ALWAYS**;
  - box-external or w = 0 (P = {x₂ ≥ 0} ∩ B): corners give
    max φ = 2 + 2|w| − δ — **cut ⟺ δ < 2 + 2|w|** (w = 0: cut ⟺
    δ < 2, via m₁ = δ − x₂ and the line {x₂ = δ});
  - at the origin (w = 0, δ = 0): L = the axis = P's boundary:
    below-L empty, above-L = P: **1 path, t = (0,0,1)**.
  So (1,1): 2 FD paths ⟺ [internal] or [external with δ < 2+2|w|];
  else 1 FD path.
- **(1,0)** [P = {u₁ ≥ 0, x₂ ≤ 0} ∩ B]: m₁ = u₁ ≥ 0 on P: t₁ = 1
  forced (t₁ = 0 = the level-1 boundary segment: 1-dim junk if
  internal, EMPTY if external); m₃ ≡ 0: t₃ free. **2 FD paths**
  (t = (1,1,0), (1,1,1)) — EXCEPT at the origin: m₁ ≡ 0 there:
  zero form ⟹ t₁, t₂ all-free with full-dim regions (t₁ ≠ t₂ regions
  = P itself): **8 FD paths**.
- **(0,1)** [P = {u₁ ≤ 0, x₂ ≥ 0} ∩ B]: m₁ = −x₂ ≤ 0 on P: t₁ = 0
  forced; m₃ = x₂: t₃ = 1. **1 FD path** (t = (0,0,1)) — (w,δ)-free.
- **(0,0)**: m₁ ≡ m₃ ≡ 0: **8 FD paths** — (w,δ)-free.

### Terminals on FD paths (class-uniformity mechanism)

T(s,t) = (t₁ − t₂)·[m₁ affine] + t₃·[m₃ affine]. On FD paths either
t₁ = t₂ (dupe) or m₁ ≡ 0 (zero-form paths) — either way the m₁ term
vanishes; m₃ = (0, s₂): **T = t₃·(0, s₂)·x**: x₂-map at s₂ = 1
patterns, 0-map at s₂ = 0. Class-terminal profiles are
(w,δ)-invariant GIVEN the FD index sets: the classes differ ONLY in
feasibility grades. (The two-level semantics, sharply: function-level
data uniform; class data = graded joint structure.)

## THE CLASS MAP (pre-registered)

Grading column = FD paths per FD pattern, order (1,1),(1,0),(0,1),(0,0).

| Cell | Condition | States | FD paths | Grading | Terminals |
|---|---|---|---|---|---|
| **C_I** | \|δ\| < 2\|w\|, w ≠ 0 | 4 | **13** | 2,2,1,8 | x₂@11, x₂@01, 0-rest |
| **C_IIa** | δ > 2\|w\| AND δ < 2+2\|w\|; also wall δ = +2\|w\|; also w = 0, 0 < δ < 2 | 2 | **4** | 2,2 | x₂@11 ×2, 0@10 ×2 |
| **C_IIb** | δ ≥ 2+2\|w\| (incl. the corner-touch wall); also w = 0, δ ≥ 2 | 2 | **3** | 1,2 | x₂@11, 0@10 ×2 |
| **C_III** | δ ≤ −2\|w\| (incl. wall); also w = 0, δ < 0 | 2 | **9** | 1,8 (at (0,1),(0,0)) | x₂@01, 0@00 ×8 |
| **C_0** | w = 0, δ = 0 | 4 | **18** | 1,8,1,8 | x₂@11,0@01? — see below |

C_0 terminals: (1,1): t=(0,0,1): T = x₂-map; (1,0): 8 paths all
0-map; (0,1): t=(0,0,1): x₂-map; (0,0): 8 paths 0-map.

**Walls (algebraic):** δ = 2|w| (C_I ↔ C_IIa side: C_IIa), δ = −2|w|
(C_III side), δ = 2+2|w| (corner-touch; C_IIb side), the w = 0 axis
(ABSORBED: 0<δ<2 → C_IIa; δ ≥ 2 → C_IIb; δ < 0 → C_III), the origin
(C_0). The δ < 0 half-plane is UNIFORMLY C_III beyond the cone — no
corner-cut wall exists on the silent side (s₁ = 0 kills (w,δ) in the
masked forms). **Exactly 5 classes in the fiber of σ(x₂).**
exp-009's "≥ 3 classes" upgrades to exactly 5; its tested points sit
in C_I (δ=0 members), C_IIb (N(1,5), N(−1,5), N(3/2,5) — the touch
wall), C_IIa (N(2,5)).

**Pre-run erratum (honest record, before the run):** my first w = 0
sketch said "(1,1) has 1 FD path for all δ > 0 (m₁ = −x₂ forced)" —
WRONG: the masked-form BIAS s₁δ survives w = 0, giving m₁ = δ − x₂
and the cut line {x₂ = δ}: for 0 < δ < 2 the (1,1) pattern has TWO FD
paths and the axis segment belongs to **C_IIa**, not a new class.
The vertex analysis above is the corrected derivation. Lesson: the
level-2 row reads the level-1 BIAS even when the level-1 WEIGHT is
zero.

## Predictions (pre-registered)

Grid: w ∈ {−4, −2, −3/2, −1, −1/2, 0, 1/2, 1, 3/2, 2, 4} ×
δ ∈ {−7, −5, −4, −3, −2, −3/2, −1, −1/2, 0, 1/2, 1, 3/2, 2, 3, 4,
5, 7} — 187 points, covering every cell, every sampled wall (δ =
±2|w| at 4+4 points; δ = 2+2|w| at 3 points), the w = 0 axis, and
the origin. All exact Fractions.

- **P-1 MAP CORRECTNESS:** every point's (FD pattern set, per-pattern
  FD grading, total FD paths) matches the class map above. 187/187
  expected; any miss = a hand-derivation error, to be diagnosed and
  the map corrected mid-experiment (exp-010 precedent) or recorded.
- **P-2 WITHIN-CLASS CORRESPONDENCE:** for each class, pairs of
  sampled members (all pairs if ≤ 12, else 30 seeded-sampled):
  FD path INDEX sets equal, per-path dims equal, per-path TERMINALS
  equal (exact state keys) — index-wise correspondence, including
  cross-axis pairs (w = 0 vs w ≠ 0 in C_IIa) and cross-sign pairs
  (w = ±|w|), and the far-spread C_III pairs (e.g. N(1,−5) vs
  N(0,−1) vs N(−2,−4)).
- **P-3 CROSS-CLASS SEPARATION:** any two classes' signatures
  (states, FD paths, grading) differ; at family scale the signature
  DETERMINES the class.
- **P-4 FUNCTION:** all 187 compute σ(x₂) (n = 500 exact sample vs
  the reference net).
- **P-5 FINGERPRINT (T-FP):** all 187 FD fingerprints equal
  {0-map, x₂-map} = the reference σ(x₂) net's fingerprint.
- **P-6 NAIVE/JUNK (report only, NO sharp prediction):** naive
  terminal-state sizes vary within classes and across walls (junk
  segments appear/disappear with the level-1 line's position);
  recorded per point for the honest naive-vs-QDADD contrast.
- **P-7 NEW-REGION HEADLINES (all previously untested):**
  - δ < −2|w|: C_III uniform — N(1,−5): 2 states, 9 FD paths,
    grading (1,8); N(1,−5) ≅ N(−3,−1) ≅ N(0,−1) index-wise.
  - δ < 0 internal (e.g. N(−3,−1), N(−1,−1/2)): C_I — 13 FD paths,
    4 states — the C_I cone extends symmetrically below δ = 0.
  - w = 0 axis: N(0,1): C_IIa (4 FD paths — the corrected
    surprise); N(0,3): C_IIb (3); N(0,−1): C_III (9); N(0,0): C_0
    (4 states, 18 FD paths).
  - Walls: N(1,2) [δ=2|w|]: C_IIa (4); N(1,4) [δ=2+2|w|]: C_IIb
    (3); N(1,−2) [δ=−2|w|]: C_III (9); N(1/2,3) [touch]: C_IIb (3).

## Scope and honest limits

- The map is for THIS family (the σ(x₂) fiber probe with the dupe
  structure); the general principle (grade-profile constructibility,
  local constancy, algebraic walls) is stated as a framing
  PROPOSITION in the notes after verification, not claimed for all
  nets.
- The correspondence checks are INDEX-WISE (matching = identity on
  unit indices); permutation-induced correspondences are not
  exercised by this family (the dupe rows fix π₂ up to swapping
  rows 1,2 — a harmless symmetry).
- Naive-DADD junk is reported, not predicted (P-6).
