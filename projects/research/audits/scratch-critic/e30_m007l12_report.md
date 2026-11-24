# E30 — Mechanical audit chunk: M007 §6.7 (λ12) multi-parameter (β) laws

**Target:** `math/notes/M007-wall-taxonomy.md` §6.7 (λ12) block (lines 3045–3197), registered
from `math/m007_sidefree_probe15.py` (docstring Z-1…Z-9, T2-1…T2-4, T3-1; `pred_marginA`,
`pred_child`, `part_Zpp`, `part_T2`, `part_T3`).

**Method:** independent recompute with `python3` + `fractions.Fraction` (exact rational
arithmetic only). Own small script (`e30_m007l12_recompute.py`); the repo's probe modules are
NOT imported. Exact LPs (max–min of affine forms over a polygon in the box [−2,2]²) are solved
by exact 3-D vertex enumeration: all triples of the ≤ 8 constraint half-spaces in (x₁, x₂, v),
exact Gauss solve, feasibility check of every constraint, max v over feasible vertices. 1-D
slice margins (max–min of affine functions of one variable) are computed exactly by evaluating
the lower envelope at interval endpoints and all pairwise crossings. Box slacks on a point/slice
are 2∓x₁, 2∓x₂. Value-based vacuity: entries whose restriction to the slice is identically zero
(zero gradient along the slice AND zero constant) are DROPPED, per the registration.

**Registered laws under audit** (as stated in the task and implemented in the probe):
1. Z″ root: s(t₁,t₂) = min(t₁², t₂²) on the 5×5 grid {−1/2,−1/4,0,1/4,1/2}².
2. Z″ branch_A margin: t₁ = 0 → t₂²/(2−t₂); else min(t₂²/(2−t₂), t₁²/(1−t₁)).
3. Z″ apex child (k=0) margin: 2 at (0,0); exactly one of t₁,t₂ zero → the other wall value
   t₂²/(1−t₂) resp. t₁²/(1−t₁) (probe `pred_child`; the compressed "min" form applies with the
   same value-0 drop); both nonzero → min(t₁²/(1−t₁), t₂²/(1−t₂)).
4. T₂: s-value = 2s²/(2+s) with s = t₁−t₂ (box only).
5. T₃: s = 2t₁(t₁−t₂)/(2+t₁) (box only).

## Results

Script: `e30_m007l12_recompute.py` (this directory). Run: `python3 audits/scratch-critic/e30_m007l12_recompute.py`
→ **45 checks, 0 mismatches.**

### Step 1 — Z″ root s(t₁,t₂) vs min(t₁², t₂²), 5×5 grid (exact LP; 25 points)

LP: max v s.t. v ≤ t₁−(1−t₁)x₂, v ≤ t₂−(1−t₂)x₁, x₂ ≥ t₁, x₁ ≥ t₂, box [−2,2]².

| t₁ \ t₂ | −1/2 | −1/4 | 0 | 1/4 | 1/2 |
|---|---|---|---|---|---|
| **−1/2** | 1/4 | 1/16 | 0 | 1/16 | 1/4 |
| **−1/4** | 1/16 | 1/16 | 0 | 1/16 | 1/16 |
| **0** | 0 | 0 | 0 | 0 | 0 |
| **1/4** | 1/16 | 1/16 | 0 | 1/16 | 1/16 |
| **1/2** | 1/4 | 1/16 | 0 | 1/16 | 1/4 |

Every computed value equals min(t₁², t₂²) exactly (all 25: **MATCH**). The upper-bound argument
(−A ≤ t₁ − (1−t₁)·t₁ = t₁² since x₂ ≥ t₁ and 1−t₁ > 0 on the grid; −B ≤ t₂²) and attainment at
the corner (x₁,x₂) = (t₂,t₁) are both confirmed by the LP optimum. Axes (t₁=0 or t₂=0) give
s ≡ 0 — the quiet lines.

### Step 2 — Z″ branch_A margin on the slice {A = 0} (six points) — all MATCH

Slice x₂ = t₁/(1−t₁), x₁ ∈ [t₂, t₂/(1−t₂)]; entries (−B, x₁−t₂, x₂−t₁ [const t₁²/(1−t₁)],
box slacks), value-identically-zero entries dropped (this drops the constant F-slack exactly on
the t₁ = 0 rows, as registered).

| (t₁,t₂) | dropped | computed | registered |
|---|---|---|---|
| (0,0) | F(x₂−t₁) | 0 | 0 = t₂²/(2−t₂) — MATCH |
| (1/4,0) | — | 0 | 0 = min(0, 1/12) — MATCH |
| (0,1/4) | F(x₂−t₁) | 1/28 | 1/28 = t₂²/(2−t₂) — MATCH |
| (1/4,1/4) | — | 1/28 | 1/28 = min(1/28, 1/12) — MATCH |
| (−1/2,1/2) | — | 1/6 | 1/6 = min(1/6, 1/6) — MATCH |
| (1/2,−1/2) | — | 1/10 | 1/10 = min(1/10, 1/2) — MATCH |

(The optimum sits at the −B / (x₁−t₂) tent crossing, e.g. x₁ = 2/7 → 1/28 at the t₂ = 1/4
points, x₁ = −2/5 → 1/10 at (1/2,−1/2).)

### Step 3 — Z″ apex child (k=0) margin at the pair apex (six points) — all MATCH

Entries (x₂−t₁, x₁−t₂, four box slacks) at the apex (t₂/(1−t₂), t₁/(1−t₁)); value-0 entries
dropped; margin = min of the kept values.

| (t₁,t₂) | dropped | computed | registered (probe `pred_child`) |
|---|---|---|---|
| (0,0) | F, G (both 0) | 2 (box-only: 2,2,2,2) | 2 — MATCH (the double-vacuity jump) |
| (1/4,0) | G(x₁−t₂) | 1/12 | 1/12 = t₁²/(1−t₁) — MATCH |
| (0,1/4) | F(x₂−t₁) | 1/12 | 1/12 = t₂²/(1−t₂) — MATCH |
| (1/4,1/4) | — | 1/12 | 1/12 = min(1/12, 1/12) — MATCH |
| (−1/2,1/2) | — | 1/6 | 1/6 = min(1/6, 1/2) — MATCH |
| (1/2,−1/2) | — | 1/6 | 1/6 = min(1/2, 1/6) — MATCH |

**Audit note (reading of the compressed law):** the note's compressed form
"else min(t₁²/(1−t₁), t₂²/(1−t₂))" is exact where both wall values are nonzero (and, separately,
at (0,0) with box-only 2). At the two axis points among the six, the literal min would be 0;
the actual registration (`pred_child` in the probe, and the drop convention stated in the same
sentence of the task and in (λ12): "F-val = G-val = 0 … dropped") registers the OTHER, nonzero
wall value there. My independent recompute agrees with the actual registration (1/12 at both
axis points), so these are MATCHes; the box slacks (≥ 5/3 at all six apexes) never bind.

### Step 4 — T₂ (box only): s-value vs 2s²/(2+s), s = t₁−t₂ (four points) — all MATCH

| (t₁,t₂) | s | computed | registered |
|---|---|---|---|
| (1/2,0) | 1/2 | 1/5 | 1/5 — MATCH |
| (1/4,−1/4) | 1/2 | 1/5 | 1/5 — MATCH |
| (1/4,1/4) | 0 | 0 | 0 — MATCH (the quiet diagonal) |
| (0,−1/4) | 1/4 | 1/18 | 1/18 — MATCH |

### Step 5 — T₃ (box only): s-value vs 2t₁(t₁−t₂)/(2+t₁) (four points) — all MATCH

| (t₁,t₂) | computed | registered |
|---|---|---|
| (1/4,−1/4) | 1/9 | 1/9 — MATCH |
| (1/4,1/2) | −1/18 | −1/18 — MATCH (negative: the wedge dips below the facet; hand-cross-check: optimum on the e_A = e_B line x₂ = 9x₁+2 at x₁ = −4/9 gives −10x₁ − 9/2 = −1/18) |
| (1/4,1/4) | 0 | 0 — MATCH |
| (−1/2,−1/4) | 1/6 | 1/6 — MATCH |

## Verdict

All 45 independent exact-arithmetic recomputes (25 grid + 6 + 6 + 4 + 4) reproduce the
registered (λ12) laws with zero mismatches:

- **Step 1 (Z″ root, 25 pts): MATCH** — s = min(t₁², t₂²) exactly on the full 5×5 grid.
- **Step 2 (Z″ branch_A margin, 6 pts): MATCH** — including the F-vacuous drop on the t₁ = 0 rows.
- **Step 3 (Z″ apex child, 6 pts): MATCH** — including the double-vacuity jump (margin 2, box-only) at (0,0); axis points follow the probe's `pred_child` (nonzero wall value) under the same drop convention.
- **Step 4 (T₂, 4 pts): MATCH** — 2s²/(2+s) incl. the quiet diagonal.
- **Step 5 (T₃, 4 pts): MATCH** — 2t₁(t₁−t₂)/(2+t₁) incl. the negative value at (1/4,1/2).

No corrections to the (λ12) registration are required.

