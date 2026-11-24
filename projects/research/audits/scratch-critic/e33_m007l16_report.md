# E33 — Independent mechanical audit: M007 §6.7 (λ16), d = 3 dihedral edge-segment laws, family D1 (probe 18)

Target: `math/notes/M007-wall-taxonomy.md` §6.7 (λ16) block (lines 3832–3922), registered from
`math/m007_sidefree_probe18.py`. Setup: box [−2,2]³, t-grid {−1/2, −1/4, 0, 1/4, 1/2},
A = x₁ − x₂ + t(x₃−1), B = −x₁ − x₂ − 4 + t(x₃−1) (both σ+1),
region = box ∩ {x₃ ≤ 1+t} (cap C: 1+t−x₃ ≥ 0).

Method: fully independent recompute, `python3` + `fractions.Fraction` only (exact arithmetic),
own script `e33_m007l16_recompute.py` — NO repo probe modules imported. Exact LPs by vertex
enumeration (max c·y s.t. rows·y ≥ rhs: all m-subsets of rows, exact Gaussian solve, full
feasibility check), 4-variable for the root s-LP, 2–3 variable for the slice/line/chord margin
LPs, point evaluation for the leaf. Affine dims via implicit-equality detection (max of each
constraint row over the polytope == its rhs) + exact rank. Vacuity rule implemented per the
registered semantics (confirmed by reading, not importing, the probe helpers): an entry is
dropped iff its restricted form is identically 0 on the node's feasible set (value-based: grad ≡ 0
AND const = 0); margin = max over node∩box of min over kept entries (k=0: min over kept values at
the point). Full raw output: `e33_m007l16_recompute-out.txt`.

## Results — computed vs registered

### Step 1 — Root s(t) = max over region of min(A, B) — **MATCH**
4-variable exact LP (x₁,x₂,x₃,v), 9 constraints, all 4-subsets enumerated:

| t | LP s (computed) | law (t² up / −3t down / 0) | registered | verdict |
|---|---|---|---|---|
| −1/2 | 3/2 | 3/2 | 3/2 | MATCH |
| −1/4 | 3/4 | 3/4 | 3/4 | MATCH |
| 0 | 0 | 0 | 0 | MATCH |
| 1/4 | 1/16 | 1/16 | 1/16 | MATCH |
| 1/2 | 1/4 | 1/4 | 1/4 | MATCH |

Witnesses verified exactly: t<0: (−2,−2,−2) in region with A = B = −3t = s; t>0: (−2,−2,1+t) in
region (on the cap) with A = B = t² = s; t=0 witness (−2,−2,1), A=B=0=s. All five **MATCH**.

### Step 2 — Root dims — **MATCH**
Affine dim of R_M = region ∩ {A ≥ 0} ∩ {B ≥ 0} (entries A, B, C, box at level 0), computed by
exact implicit-equality detection + rank:
computed (3, 3, 1, 3, 3) = registered (3, 3, 1, 3, 3) — **MATCH** at all five t.
At t=0 the implicit equalities are exactly {x₁+2, x₂+2, A, B} (rank 2 → dim 1), and exact LPs give
max x₁ = max x₂ = −2 (both forced) with x₃ range exactly [−2, 1]: R_M(0) is precisely the box
EDGE SEGMENT {(−2,−2)} × x₃ ∈ [−2,1] as registered. At t≠0 no implicit equalities (dim 3).
Bonus: region (M′) dim = 3 at all five t (registered "M′ clean, dim 3 ∀t") — MATCH.

### Step 3 — branch_A margin (pin A; entries B, C, box slacks) — **MATCH**
2-dim exact LP over the slice {A=0} (substitute x₂ = x₁ + t(x₃−1), variables (x₁,x₃,v)).
- t-cancellation verified exactly: on {A=0}, B|slice = −2x₁ − 4 (grad (−2, 0), const −4,
  t-independent) — both symbolically and by direct evaluation of the full B formula at 25 exact
  sample points per t. MATCH with the registered "B = −2x₁−4".
- Margins computed: 0, 0, 0, 0, 0 at the five t = registered ≡ 0 — **MATCH** at all five t
  (B ≤ 0 on the whole box caps the max-min at 0; 0 is attained, e.g. at x₁=−2 with x₂ in box,
  where B = 0). No entries vacuous on the slice (none dropped).

### Step 4 — branch_B margin (pin A,B; line entries C, box) — **MATCH**
1-dim exact LP parametrized by x₃ over the line {(−2, −2+t(x₃−1), x₃)} ∩ box, entries C and the
six box slacks, value-based vacuous entries dropped (x₁+2 at all t; additionally x₂+2 at t=0):

| t | computed margin | registered | verdict |
|---|---|---|---|
| −1/2 | 1 | 1 | MATCH |
| −1/4 | 3/5 | 3/5 | MATCH |
| 0 | 3/2 | 3/2 | MATCH |
| 1/4 | 1/20 | 1/20 | MATCH |
| 1/2 | 1/6 | 1/6 | MATCH |

Cross-checks of the registered crossing laws: up side x₂+2 ∩ C crossing value t²/(1+t) = 1/20
(t=1/4), 1/6 (t=1/2) — equals the computed margins; down side x₂+2 ∩ (x₃+2) crossing value
3t/(t−1) = 1 (t=−1/2), 3/5 (t=−1/4) — equals the computed margins; t=0 tent min(x₃+2, 1−x₃)
peaks at 3/2 = computed margin. All **MATCH**.

### Step 5 — branch_B census — **MATCH**
- x₁+2 ≡ 0 on the crossing line at ALL five t (the line rides the wall x₁ = −2): verified
  exactly (restricted grad ≡ 0, const = 0) — vacuous everywhere on the line, as registered.
- x₂+2 = t(x₃−1): vacuous at t=0 (identically 0, dropped), live at t=1/4 (restricted grad
  t = 1/4 ≠ 0, max over line∩box = 1/2 > 0, kept and binding in the margin LP), live at the
  other t ≠ 0 as well. **MATCH** with the registered census.

### Step 6 — N margin (pin A,C; chord entries B, box) — **MATCH**
1-dim exact LP over w on the chord H_t = {(w−t², w, 1+t)} ∩ box (w-range [−2+t², 2]).
- Chord laws verified exactly: B|chord = −2w − 4 + 2t² and x₁+2|chord = w − t² + 2 at all five t
  (both live/kept). MATCH with the registered formulas.
- Margins computed: 0, 0, 0, 0, 0 = registered ≡ 0 — **MATCH** at all five t. Endpoint
  evaluation at w = −2+t² (exact): B = 0 AND x₁+2 = 0 there, with all other box slacks ≥ 0
  (x₂+2 = t², 2−x₂ = 4−t², x₃+2 = 3+t, 2−x₃ = 1−t, 2−x₁ = 4−t²), confirming the registered
  mechanism: both live entries hit 0 at the region endpoint, capping the max-min at 0, attained.

### Step 7 — LEAF margin (pin A,C,B; point q(t); entries: box slacks, value-based vacuity) — **MATCH**
Point q(t) solved exactly by my own 3×3 Gaussian (A=B=C=0): q(t) = (−2, −2+t², 1+t) at all five
t, in the box. Entries: box slacks only; x₁+2 = 0 at the point → vacuous (dropped) at ALL five t;
x₂+2 = t² → vacuous at t=0 (dropped), KEPT at t≠0 and binding:

| t | computed margin | kept entries (values) | registered | verdict |
|---|---|---|---|---|
| −1/2 | 1/4 | 2−x₁=4, x₂+2=1/4, 2−x₂=15/4, x₃+2=5/2, 2−x₃=3/2 | 1/4 | MATCH |
| −1/4 | 1/16 | x₂+2=1/16 (binding), others larger | 1/16 | MATCH |
| 0 | 1 | kept constants exactly (4, 4, 3, 1), min = 1 | 1 | MATCH |
| 1/4 | 1/16 | x₂+2=1/16 (binding), others larger | 1/16 | MATCH |
| 1/2 | 1/4 | x₂+2=1/4 (binding), others larger | 1/4 | MATCH |

t=0 value is exactly 1 (min over kept constants (4,4,3,1), capped by the live constant 2−x₃ = 1);
t=1/4 value is exactly 1/16 (= t²); t≠0 margin = t² (the x₂+2 two-slack-split entry). Computed
table (1/4, 1/16, 1, 1/16, 1/4) = registered — **MATCH** at all five t.

### Step 8 — Note cross-check of registered strings — **MATCH**
All strings found in `math/notes/M007-wall-taxonomy.md` inside the (λ16) block (lines 3832–3922)
and all equal my computed values:
- line 3847–3851: "s⁺ = t² … s⁻ = −3t … table (3/2, 3/4, 0, 1/16, 1/4)" ✓ (also "−3t" at lines
  3933/3974 within the same block's Parts B/C).
- line 3856: "Root dims (3, 3, 1, 3, 3)" ✓.
- lines 3878–3879: "margins (1, 3/5, 3/2, 1/20, 1/6)" (split across the line break) ✓.
- line 3896: "margins (1/4, 1/16, 1, 1/16, 1/4)" ✓.
- Probe pre-registration cross-check (read-only): `m007_sidefree_probe18.py` lines 175–182 carry
  the same tables s_tab (3/2, 3/4, 0, 1/16, 1/4), rdim_tab (3, 3, 1, 3, 3), bBm_tab
  (1, 3/5, 3/2, 1/20, 1/6), Lm_tab (1/4, 1/16, 1, 1/16, 1/4) — identical to the note and to my
  computed values.

## Verdict summary

| Item | Registered | Computed | Verdict |
|---|---|---|---|
| 1. Root s table + law + witnesses | (3/2, 3/4, 0, 1/16, 1/4), t²/−3t | identical | MATCH |
| 2. Root dims + t=0 edge segment | (3, 3, 1, 3, 3) | identical | MATCH |
| 3. branch_A margins + t-cancellation | ≡ 0, B=−2x₁−4 on slice | identical | MATCH |
| 4. branch_B margins | (1, 3/5, 3/2, 1/20, 1/6) | identical | MATCH |
| 5. branch_B census (x₁+2 wall ride; x₂+2) | as registered | identical | MATCH |
| 6. N margins + chord laws + endpoint | ≡ 0, −2w−4+2t² / w−t²+2 | identical | MATCH |
| 7. LEAF margins (t=0 = 1, t=1/4 = 1/16) | (1/4, 1/16, 1, 1/16, 1/4) | identical | MATCH |
| 8. Note string cross-check | all present in block | confirmed | MATCH |

Every audited registered law of the (λ16) block reproduces exactly under independent exact
arithmetic. No discrepancies found.

E33 VERDICT: PASS
