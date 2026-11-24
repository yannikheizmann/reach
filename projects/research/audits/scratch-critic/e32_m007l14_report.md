# E32 audit — M007 (λ14) d = 3 riding-2-face laws: independent recompute

Target: `math/notes/M007-wall-taxonomy.md` §6.7 (λ14) block (lines 3437 ff.), laws registered
from `math/m007_sidefree_probe17.py`. Box [−2,2]³, t-grid {−1/2, −1/4, 0, 1/4, 1/2};
riding wall = right box facet x₁ = 2; cap C: x₂ ≤ 1+t; cap C2: x₃ ≤ 1+t (F3b/F3c only);
A = x₁ + t·x₃ − t − 2 (σ+1); B per family (σ+1).

Method: independent script `e32_m007l14_check.py` (this directory), `python3`,
`fractions.Fraction` exact arithmetic ONLY, NO repo imports (the probe module was only read,
never imported). Each root s(t) is an exact 4-variable vertex-enumeration LP
(max v s.t. c·y ≥ k over (x₁,x₂,x₃,v), all basic solutions solved by exact Gaussian
elimination over Fractions, feasibility-checked, max v taken). Branch margins are exact
2-dim LPs (branch_A, over (x₂,x₃) ∈ box with x₁ = 2+t(1−x₃) substituted) and 1-dim LPs
(branch_B lines). Identically-zero entries dropped (facet slack ≡ 0 at t = 0; B ≡ 0 and
C2 ≡ 0 on the F3c branch_B line at all t). Registered values per the task statement and
confirmed present verbatim in `math/m007_sidefree_probe17.py` (lines 332–368).

## Results (computed vs registered)

| # | Item | t=−1/2 | t=−1/4 | t=0 | t=1/4 | t=1/2 | Verdict |
|---|------|--------|--------|-----|-------|-------|---------|
| 1 | F3a root s(t) | 1 | 3/4 | 0 | 1/4 | 1/2 | **MATCH** (reg 1, 3/4, 0, 1/4, 1/2) |
| 2 | F3b root s(t) | 1 | 3/4 | 0 | 1/16 | 1/4 | **MATCH** (reg 1, 3/4, 0, 1/16, 1/4) |
| 3 | F3c root s(t) | 0 | 0 | 0 | 0 | 0 | **MATCH** (reg ≡ 0) |
| 4 | F3a branch_A margin | 1/2 | 1/2 | 1/2 | 1/5 | 1/3 | **MATCH** (reg 1/2, 1/2, 1/2, 1/5, 1/3) |
| 5 | F3b branch_A margin | 1/2 | 1/2 | 1/2 | 1/20 | 1/6 | **MATCH** (reg 1/2, 1/2, 1/2, 1/20, 1/6) |
| 6 | F3c branch_A margin | 0 | 0 | 0 | 0 | 0 | **MATCH** (reg ≡ 0) |
| 7 | F3c branch_B margin | 1/4 | 1/16 | 1 | 1/16 | 1/4 | **MATCH** (reg 1/4, 1/16, 1, 1/16, 1/4) |
| 8 | F3b branch_B margin | 1 | 3/5 | 1 | 1/20 | 1/6 | **MATCH** (reg 1, 3/5, 1, 1/20, 1/6) |

All 40 point values (8 items × 5 t) computed exactly; every one equals its registered
value. OVERALL: ALL MATCH.

### Item notes (mechanism confirmed by the argmax points)

1. **F3a root**: s⁺ = t (argmax at the far box facet x₁ = 2, x₃ = ±2 — the (λ9)(iv) reach,
   slope 3 on the down side: A at x₃ = −2 gives −3t); s⁻ = min(−3t, 1) with the B-cap
   saturation at t = −1/2 (argmax x₂ = 1/2 = 1+t, B = 1 exactly). ✓
2. **F3b root**: up side t² exactly (argmax x₃ = 1+t = the cap2 plane: the tilt×retreat
   product, e.g. t = 1/4 → 1/16); down side identical to F3a (cap2 binds above the crossing
   plane only). ✓
3. **F3c root**: s ≡ 0 — feasible argmax points lie on x₃ = 1+t with x₁ ≥ 2−t², where
   B = x₃−1−t = 0; B ≤ 0 on the whole region (cap2), so v ≤ 0 and 0 is attained. ✓
4. **F3a branch_A**: down side the facet-slack∩box-bottom tent (t = −1/4: argmax
   (x₂,x₃) = (1/4, −1), facet slack (1−x₃)/4 ∩ x₃+2 gives 3/5, capped by the B/C tent at
   1/2); up side the facet∩box crossing (t = 1/4: x₃ = 9/5 → 1/5; t = 1/2: x₃ = 5/3 → 1/3).
   Facet slack ≡ 0 at t = 0 dropped (else the margin would be ≤ 0). ✓
5. **F3b branch_A**: up side the facet∩cap2 crossing t²/(1+t) (t = 1/4: x₃ = 6/5 → 1/20;
   t = 1/2: x₃ = 4/3 → 1/6) — the κ crossing laws lifted; down side as F3a. ✓
6. **F3c branch_A**: B = x₃−1−t and C2 = 1+t−x₃ are exactly opposed forms; min ≤ 0
   everywhere and 0 is attained at x₃ = 1+t with all other entries ≥ 0 (argmax
   (1+t, 1+t)-shaped). ✓
7. **F3c branch_B**: margins (1/4, 1/16, 1, 1/16, 1/4). **The t = 0 value is exactly 1**
   (argmax x₂ = 0): the C-tent min(1−x₂, x₂+2) peaks at 3/2 (x₂ = −1/2) but the LIVE
   CONSTANT box slack 2−x₃ = 1 caps it at 1 — the (p17-2) correction independently
   reproduced. Near t the constant facet slack t² binds (1/16 at ±1/4, 1/4 at ±1/2);
   implied slopes (1 − 1/16)/(1/4) = 15/4, matching the registered jump 1 → t². ✓
8. **F3b branch_B**: up side the facet∩cap2 crossing (t = 1/4: x₃ = 6/5 → 1/20; t = 1/2:
   x₃ = 4/3 → 1/6); down side the facet∩box-bottom crossing (t = −1/4: x₃ = −7/5 → 3/5),
   capped by C = 1 at t = −1/2 and t = 0 (facet slack ≡ 0 at t = 0 dropped). ✓

## Step 9 — note cross-check

Searched `M007-wall-taxonomy.md` at/around the (λ14) block (lines 3437–3566) and the
summary-table restatement (line 3881 ff.):

- `min(−3t, 1)` appears at **lines 3456** (F3a: "s⁺ = t, s⁻ = min(−3t, 1)"), **3469**
  (F3b: "s⁻ = min(−3t, 1)"), 3557 and 3887 (summaries) — matches computed F3a/F3b down-side
  tables (1, 3/4, 0, ·, ·), saturation at 1 at t = −1/2 confirmed.
- `1/16, 1, 1/16` appears at **line 3486** ("margins (1/4, 1/16, 1, 1/16, 1/4)") — matches
  my computed F3c branch_B table exactly, including the t = 0 value 1 (the (p17-2)
  live-constant cap, also stated at lines 3488–3490 and 3539–3543: "the peak of
  min(1−x₂, x₂+2) is 3/2 but the constant 2−x₃ = 1 caps it").
- F3b branch_A margins **line 3472** "(1/2, 1/2, 1/2, 1/20, 1/6)" — matches computed.
- F3a root **line 3455** "s⁺ = t" → (·, ·, 0, 1/4, 1/2) up side — matches; F3b root
  **line 3467** "s⁺ = t²" → (·, ·, 0, 1/16, 1/4) — matches; F3c root **line 3478**
  "Root s ≡ 0" — matches; F3c branch_A **line 3483** "margins ≡ 0" — matches.
- Registration source `math/m007_sidefree_probe17.py` lines 332–368 contains verbatim the
  same tables (F3a root 332–333; F3a branch_A 336–339; F3b root 346–347; F3b branch_A
  350–353; F3b branch_B 354–356; F3c root 360; F3c branch_A 363–364; F3c branch_B 365–368).

All registered tables in the note and the probe match the independently computed values.

## Verdict

PASS — all 8 items (40/40 point values) recomputed exactly and MATCH the registered laws;
the note text and the probe registration agree with the computation, including the
(p17-2)-corrected F3c branch_B t = 0 value of exactly 1.
