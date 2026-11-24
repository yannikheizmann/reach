# E-020 critic audit (independent, paper math only) — Part C
## frozen derivations README §4.1/§4.2 vs frozen tables in probe_smoke.py

Auditor context: independent subagent; NO machinery executed. Sources
read: `experiments/exp-020-d3-wall-inventory/probe_smoke.py` (C_TABLE
line 288 ff., plus the frozen C_NEG/C_MAP dicts in `part_c`),
`experiments/exp-020-d3-wall-inventory/README.md` (§0 E-020-1, §4.1,
§4.2, §4.2b), `experiments/exp-019-d3-extension/d3mach.py`
(definitions only: `masked_forms_direct3`, `subset_cells3`,
`glue_count3`, `tropical_box3` — read to fix the counting
conventions, never run). One read-only cross-reference into the
already-committed registered-run artifact
`results/results.json` (Part C row "(1,7,1/2)") is used BELOW as
clearly-labeled corroboration for a test point that has no frozen
probe-table entry; it is not part of any verification chain.

### 0. Ground semantics (from d3mach.py, read not run)

- Level-1 forms: u₁ = w·x₁+δ, u₂ = x₂, u₃ = x₃ (net_n3c). Parent
  s ∈ {0,1}³ = {u_i ≥ 0 (s_i=1) / u_i ≤ 0 (s_i=0)} ∩ B = [−2,2]³,
  kept iff full-dim (`dim3d(cons1) == 3`).
- Masked level-2 forms (`masked_forms_direct3`): on parent s,
  m₁ = [s₁](w x₁+δ) − ν·T, m₂ = m₁ (z₂ = z₁ dupe row), m₃ = T,
  with T = [s₂]x₂ + [s₃]x₃ ∈ {0, x₂, x₃, x₂+x₃}. σ(·) piecewise
  linear: on each sign cell the tropical sub-function is the affine
  sum of the bit-1 forms.
- Readout definitions (`tropical_box3`): out weights (1,−1,1) ⟹
  P = σ(z₁)+σ(z₃) (rows {0,2}), Q = σ(z₂) (row {1}), live = all
  three rows; f = σ(z₁)−σ(z₂)+σ(z₃). Zero forms are EXCLUDED from
  arrangements (they contribute a forced 0-term and +1 each to
  z_all). Duplicate rows (m₂ = m₁) are deduped to ONE arrangement
  form, but keep separate output weights.
- Cells = full-dim sign-combo regions of the distinct nonzero forms
  within the parent. Glued counts (`glue_count3`) = connected
  components after gluing cell pairs with EQUAL piece-form (the
  `term`) sharing a dim-2 face or dim-3 overlap; ref_B keys cells by
  the PAIR (P-term, Q-term); f_B keys by the f-term.
- Key structural consequence (used throughout): v := σ(z₃) has
  masked form T with [s₂]x₂+[s₃]x₃ ≥ 0 on every parent, and its ≤ 0
  side is {x₂=x₃=0}-type (dim ≤ 1) — never full-dim. Hence on every
  full-dim cell the m₃-bit is forced to 1, so per parent the P-terms
  are exactly {m₁+m₃ (z1-side form + v-form) on the m₁ ≥ 0 side,
  m₃ (v-form) on the m₁ < 0 side}, the f-term is T (regions_f = 1
  per parent), and the dupe cancels in f.

### 1. Derivation 1 — per-parent (1,1,1) cell law (README §4.1
### "m₁-side criteria")

Derivation (w = 1; parent (1,1,1) = {x₁+δ ≥ 0, x₂ ≥ 0, x₃ ≥ 0} ∩
[−2,2]³, exists iff δ > −2):

- m₃ = x₂+x₃ ≥ 0 on the parent with zero set a line ⟹ 1 side.
- m₁ = (x₁+δ) − ν(x₂+x₃). max m₁ = (2+δ) − ν·0 = δ+2 > 0 always
  (point (2,0,0), attained for all δ > −2; affine + full-dim parent
  ⟹ the > 0 side is full-dim).
- min m₁ = u_min − ν·T_max with T_max = 4 (x₂=x₃=2) and
  u_min = min parent u = 0 if the u-constraint binds (δ ≤ 2, i.e.
  −δ ≥ −2 inside the cube) and δ−2 if slack (δ > 2). I.e.
  **u_min = δ−2 if δ>2 else 0** — the audited formula, confirmed.
- Since m₁ ≠ 0-form and the parent is a full-dim polytope,
  min m₁ < 0 ⟺ {m₁ ≤ 0} ∩ parent is full-dim (perturb the min
  vertex toward an interior point) ⟹ **cells = 2 iff
  u_min − 4ν < 0, else 1**. (= 0 ⟹ the ≤ 0 side degenerates to a
  face/segment/point ⟹ 1 cell — the E-020-pre-2 stratum discipline;
  ν ≤ 0 ⟹ u_min − 4ν ≥ 0 ⟹ 1 cell.)
- Same argument on the single-coordinate parents (1,1,0)/(1,0,1)
  gives T_max = 2, i.e. cells = 2 iff u_min − 2ν < 0; (1,0,0) is
  forced to 1 (m₁ = u ≥ u_min ≥ 0, and if u_min = 0 the zero set is
  the parent face). These are the audited "T-cell" criteria.

Witness tests (cells of the (1,1,1) parent):

| (w,δ,ν) | u_min | u_min−4ν | predicted | frozen table entry | match |
|---|---|---|---|---|---|
| (1,3,1/2) | 1 | 1−2 = −1 < 0 | 2 | C_TABLE S1 per (1,1,1) = (2,2,2,1,0) | ✓ |
| (1,5,1) | 3 | 3−4 = −1 < 0 | 2 | C_TABLE W4 per (1,1,1) = (2,2,2,1,0) | ✓ |
| (1,2,1/2) | 0 (δ=2 not >2; u=0 on the box face x₁=−2) | 0−2 = −2 < 0 | 2 | C_MAP (1,2,1/2) per (1,1,1) = (2,2,2,1,0) | ✓ |
| (1,7,1/2) | 5 | 5−2 = 3 > 0 | 1 | **no frozen entry** (see note) | ✓* |

*Note (honest scope, not a flaw): (1,7,1/2) appears in probe_smoke.py
only as the worst-case COST parameter (line 190; Part A spot) — it is
not one of the frozen witness/stratum/C_MAP rows, so there is no
frozen per-entry to compare directly. Two corroborations:
(a) the regime-identical frozen row (1,5,1/2) (also external,
below both corner walls since (δ−2)/4 = 3/4 > ν = 1/2) has
u_min = 3, 3−2 = 1 > 0 ⟹ predicted 1, frozen C_MAP per (1,1,1) =
(1,1,1,1,0) ✓; (b) the committed registered-run artifact
results.json Part C row "(1,7,1/2)" has gl = (4,4,4,4), which is
only consistent with cells(1,1,1) = 1: a 2-cell (1,1,1) parent would
add the v-form piece x₂+x₃ to the P-fan, forcing P_B = 5, not the
observed 4. The full tuple prediction for (1,7,1/2) is
(1,1,1): (1,1,1,1,0) (cells_Q = cells_live = 1 by the same
1-sidedness, regions_f = 1, z_all = 0).

Full-tuple cross-checks for the three frozen witnesses also pass:
cells_Q = 2 ⇔ m₁ 2-sided (Q = σ(z₂) is cut by the same single
form), cells_live = cells_P (live arrangement {m₁,m₃} ≡ P
arrangement {m₁,m₃} after dupe-dedup), regions_f = 1, z_all = 0 on
(1,1,1) — all matching the frozen five-tuples row-by-row, including
the (1,1,0)/(1,0,1) stratum rows of S1 ((1,3,1/2): u_min−2ν =
1−1 = 0 ⟹ 1 cell, the segment stratum of §4.2b) and W4
((1,5,1): 3−2 = 1 > 0 ⟹ 1 cell, below the single-coordinate wall)
and the (1,0,0) rows (1,1,1,1,1) with z_all = 1 (m₃ ≡ 0).

**Verdict 1: VERIFIED.** Formula and all comparable witnesses agree;
the (1,7,1/2) test point simply has no frozen table entry (scope
note above), and every indirect comparison agrees.

### 2. Derivation 2 — composition wall ν=1, internal P_B 8→5
### (README §4.1 "Composition wall"; witnesses W1, W2)

Derivation (internal: δ ∈ (−2,2), all 8 parents; ν ≠ 0):

- Per §0, per parent the P-terms are (m₁+m₃) and (m₃), with
  m₁+m₃ = [s₁]u + (1−ν)T ("z1-side form + v-form") and m₃ = T
  ("v-form"); the m₁ < 0 (v-form) side is realized iff the parent is
  a T-cell; the m₁ ≥ 0 side is always realized.
- Internal T-cells for ν > 0: (1,1,1),(1,1,0),(1,0,1)
  (u_min = 0: min m₁ = −4ν or −2ν < 0). (1,0,0) contributes only
  u (T ≡ 0). (0,·,·): m₁ = −νT ≤ 0 ⟹ only the v-form T.
  (0,0,0): P ≡ 0.
- ν ≠ 1 (e.g. W1, ν=2): distinct P-forms =
  {u+(1−ν)T : T ∈ {x₂+x₃, x₂, x₃}} ∪ {u} ∪ {x₂+x₃, x₂, x₃} ∪ {0}
  = {u−T, u−x₂, u−x₃, u, x₂+x₃, x₂, x₃, 0} — 8 distinct affine
  forms (u-carrying forms have x₁-coefficient 1, v-forms 0; the
  (1−ν)-coefficients separate them for ν ≠ 1). Same-key cells glue
  (v-form cells meet their (0,·,·) twins across x₁ = −δ, a dim-2
  face; the four u-side cells chain through {x₂=0}/{x₃=0} faces).
  **P_B = 8** ⟹ W1 gl P_B = 8 ✓ (frozen: W1 (1,1,2) gl (8,5,8,4)).
  [Task-prompt typo noted: the prompt wrote "W1=(1,1,1/2)"; the
  frozen W1 is p=(1,1,2), ν=2 — the gl tuple quoted, (8,5,8,4), is
  correct for the frozen entry.]
- ν = 1 (W2): m₁+m₃ = u + (1−ν)T = **u for ALL FOUR (1,·,·)
  parents** (including (1,0,0), where T ≡ 0 gives u as well). The
  three forms u−T, u−x₂, u−x₃ each coincide with the already-present
  u-key — **exactly 3 merges** — and no other coincidences arise
  (u, x₂+x₃, x₂, x₃, 0 mutually distinct). **P_B = 5** ⟹ W2
  (1,1,1) gl P_B = 5 ✓ (frozen: (5,5,8,4)). Drop 8→5 ✓.
- Q_B unchanged at ν=1: Q-terms = {m₁ = u−T, 0} on (1,1,1),
  {u−x₂, 0}, {u−x₃, 0}, {u} on (1,0,0), {0} on (0,·,·), {0} on
  (0,0,0) ⟹ 5 distinct {u−T, u−x₂, u−x₃, u, 0} — the 0-key cells
  chain into one component (faces x₁ = −δ and x₂=0/x₃=0).
  **Q_B = 5** ✓ both W1 (ν=2: {u−2T, u−2x₂, u−2x₃, u, 0} = 5 ✓)
  and W2 ✓.
- ref_B = 8 at both: pair-keys (P-term, Q-term): W1:
  (u−T,u−2T), (T,0), (u−x₂,u−2x₂), (x₂,0), (u−x₃,u−2x₃), (x₃,0),
  (u,u), (0,0) = 8 ✓; W2: (u,u−T), (T,0), (u,u−x₂), (x₂,0),
  (u,u−x₃), (x₃,0), (u,u), (0,0) = 8 ✓ — the ν=1 P-merge does NOT
  collapse ref because the merged u-cells carry distinct Q-parts
  (u−T, u−x₂, u−x₃ vs u), exactly the frozen README claim
  ("the sum-cells' Q-parts stay distinct").
- f_B = 4 (f-terms T, x₂, x₃, 0) ✓ both.
- Per-parent rows identical between W1 and W2 (frozen says so):
  at ν=1 internal, (1,1,1): min m₁ = 0−4 = −4 < 0 ⟹ 2 cells;
  (1,1,0)/(1,0,1): −2 < 0 ⟹ 2; (1,0,0): 1; (0,·,·): m₁ = −T ≤ 0
  ⟹ 1; (0,0,0): 1 with z_all = 3 ✓ — all match the frozen rows.

**Verdict 2: VERIFIED.** P_B 8→5 = exactly 3 merges at ν=1;
W1 gl (8,5,8,4) and W2 gl (5,5,8,4) both reproduced from first
principles, including Q_B = 5, ref_B = 8, f_B = 4 and the
per-parent rows.

### 3. Derivation 3 — E-020-1 external Q-law
### (README §0 E-020-1; rows W4, W5, S1–S3, W6, (1,3,0))

Derivation (external: δ > 2|w|; the (0,·,·) side {u ≤ 0} misses the
cube since u ≥ δ−2 > 0 ⟹ exactly the four (1,·,·) parents —
consistent with the frozen W4/W5/S1–S3 per-tables having only
(1,·,·) rows):

- Q = σ(z₂) = σ(m₁), m₁ = u − νT per parent. max m₁ = δ+2 > 0
  always ⟹ the m₁ ≥ 0 side is always realized, carrying the
  Q-term m₁ = u−νT (T ∈ {x₂+x₃, x₂, x₃} per parent) and, on
  (1,0,0), m₁ = u.
- T-cell (m₁ 2-sided, i.e. the z₁ kink plane cuts the parent
  full-dim on both sides) iff min m₁ < 0 iff
  u_min − ν·T_max < 0 with T_max = 4 for (1,1,1) and 2 for
  (1,1,0)/(1,0,1) — the audited criteria. On a T-cell ONLY, the
  m₁ < 0 side is full-dim and contributes the additional Q-term 0
  (σ(m₁) = 0 there): this is the 0-term Q-piece E-020-1 added.
- ν ≠ 0: the four always-present Q-terms u−ν(x₂+x₃), u−νx₂, u−νx₃,
  u are pairwise distinct (distinct T-parts; vs u needs ν ≠ 0) and
  none is the 0-form (u carries x₁-coefficient w = 1). The 0-terms
  of ALL T-cells share the single key 0 and glue into ONE
  component (the (1,·,·) 0-cells meet pairwise through the
  {x₂=0}/{x₃=0} portions of the m₁ ≤ 0 region — dim-2 faces — and
  one T-cell's 0-piece is a single cell). Hence
  **Q_B(ext, ν≠0) = 4 + [any T-cell present]** — the count is
  4 + (0 or 1), NOT 4 + #T-cells.
- ν = 0: m₁ = u ≥ δ−2 > 0 on all four parents ⟹ Q = u identically
  ⟹ **Q_B(ext, ν=0) = 1**.

Tests:

- **(1,5,1) [W4]**: u_min = 3. T-cells: (1,1,1): 3−4·1 = −1 < 0 ✓;
  (1,1,0)/(1,0,1): 3−2·1 = 1 > 0 ✗. Q_B = 4+1 = **5** ✓ (frozen
  W4 gl (2,5,5,4)). Full row reproduced: P_B = 2 (at ν=1 the four
  z1+v forms all equal u — one merged key — plus the single
  v-form x₂+x₃ from (1,1,1)'s T-cell) ✓; ref_B = 5 (pair-keys
  (u,u−T), (x₂+x₃,0), (u,u−x₂), (u,u−x₃), (u,u)) ✓; f_B = 4 ✓;
  per-parent rows: (1,1,1): (2,2,2,1,0), (1,1,0)/(1,0,1):
  (1,1,1,1,0) [3−2·1 = 1 > 0 ⟹ 1 cell, the intermediate regime],
  (1,0,0): (1,1,1,1,1) ✓ all match frozen.
- **(1,3,0) [C_MAP]**: ν = 0 ⟹ Q_B = **1** ✓ (frozen gl (4,1,4,4)).
  Full row: P_B = 4 (P-terms u+T, u+x₂, u+x₃, u — m₁ = u ≥ u_min =
  1 > 0 is 1-sided everywhere, so no v-form side) ✓; ref_B = 4
  (pairs (u+T,u), (u+x₂,u), (u+x₃,u), (u,u)) ✓; f_B = 4 ✓; per rows
  all (1,1,1,1,0) except (1,0,0): (1,1,1,1,1) ✓.
- Law cross-checks on the remaining frozen external rows (all
  reproduced by hand): W5 (1,5,2): T-cells at (1,1,1) (3−8<0),
  (1,1,0) (3−4<0), (1,0,1) ⟹ 3 T-cells but Q_B = 4+1 = 5 ✓
  (frozen (7,5,7,4); P_B = 7 = 3 z1+v forms + 3 v-forms + u, ref_B
  = 7 — all reproduced ✓); S1 (1,3,1/2): T-cell only at (1,1,1)
  (1−2<0); (1,1,0): 1−1 = 0 ⟹ NOT (stratum) ⟹ Q_B = 5 ✓ (frozen
  (5,5,5,4)); S2 (1,4,1): (1,1,1): 2−4<0 ✓, (1,1,0): 2−2 = 0 ⟹ not
  ⟹ Q_B = 5 ✓ (frozen (2,5,5,4)); S3 (1,5,3/2): (1,1,1): 3−6<0 ✓,
  (1,1,0): 3−3 = 0 ⟹ not ⟹ Q_B = 5 ✓ (frozen (5,5,5,4)); W6
  (1,4,1/2) ON the moved double wall: (1,1,1): 2−2 = 0 ⟹ NOT a
  T-cell ⟹ no 0-piece ⟹ Q_B = 4 ✓ (frozen (4,4,4,4)) — W6 was
  already correct pre-E-020-1, which indeed CONFIRMS the mechanism
  (the 0-piece appears exactly when a T-cell appears, i.e. on
  crossing the corner walls; no new wall position); (1,2,1/2)
  [C_MAP, level-1 edge δ=2, u_min = 0]: T-cells at all three
  (u_min−4ν = −2 < 0; u_min−2ν = −1 < 0) ⟹ Q_B = 5 ✓ (frozen
  (7,5,7,4)); ν ≤ 0 external rows (1,2,0), (1,2,−1): no T-cells
  possible (u_min−νT_max ≥ 0) ⟹ Q_B = 4 / and ν=0 gives 1 ✓
  (frozen (4,1,4,4) resp. (4,4,4,4)) — all match.

**Verdict 3: VERIFIED.** Q_B(ext) = 4 + [any T-cell present] and
Q_B(ext, ν=0) = 1 are derived from the per-parent z₁ two-sidedness
criteria; (1,3,0) gl (4,1,4,4) and (1,5,1) gl (2,5,5,4) and every
other frozen external/edge row (W5, W6, S1–S3, C_MAP rows) are
reproduced exactly, including the stratum boundary cases where
u_min − νT_max = 0 correctly yields no 0-piece.

### Summary

Verified (paper math, no machinery executed):

- Derivation 1 (per-parent (1,1,1) cell law u_min = δ−2 if δ>2 else
  0; cells = 2 iff u_min−4ν < 0): witnesses (1,3,1/2), (1,5,1),
  (1,2,1/2) match the frozen rows exactly; (1,7,1/2) has no frozen
  probe-table entry (probe cost parameter only) — prediction (1
  cell) corroborated by the regime-identical frozen row (1,5,1/2)
  and consistent with the committed run row gl (4,4,4,4).
- Derivation 2 (ν=1 composition: internal P_B 8→5 via exactly 3
  merges of the u+(1−ν)T forms into u): W1 gl (8,5,8,4) and W2 gl
  (5,5,8,4) fully reproduced, with Q_B = 5, ref_B = 8 (distinct
  Q-parts), f_B = 4 and identical per-parent rows.
- Derivation 3 (E-020-1 external Q-law Q_B = 4 + [any T-cell],
  Q_B(ext, ν=0) = 1): (1,3,0) gl (4,1,4,4) and (1,5,1) gl
  (2,5,5,4) fully reproduced; law additionally confirmed against
  W5, W6 (the no-T-cell stratum confirming the mechanism), S1, S2,
  S3 and the C_MAP edge/ν≤0 rows.

Minor notes (about the audit prompt, not flaws in the frozen
material): the prompt's "W1=(1,1,1/2)" is a typo — the frozen W1 is
(1,1,2) (the quoted gl tuple (8,5,8,4) is the correct frozen value
for it); and (1,7,1/2) is outside the frozen witness tables (scope
note in §1). No issues found in the frozen derivations or tables;
nothing manufactured.

E20 line (see reply): VERIFIED.
