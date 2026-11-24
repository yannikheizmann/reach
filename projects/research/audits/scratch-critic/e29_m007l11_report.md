# E29 — M007 §6.7 (λ11) apex-tangency laws: independent recompute audit

Target: math/notes/M007-wall-taxonomy.md §6.7(λ11), the "(λ11) The apex-tangency case"
block at lines 2911–2976, registered from math/m007_sidefree_probe14.py.
Box [−2,2]², t ∈ {−1/2, −1/4, 0, 1/4, 1/2}.

Method: fully independent recompute via
`audits/scratch-critic/e29_m007l11_recompute.py` (output:
`audits/scratch-critic/e29_m007l11_recompute-out.txt`) — python3 +
`fractions.Fraction` exact arithmetic only, no probe modules imported.
Family-T s(t) computed twice: (a) analytically on the line x₂ = −2 (u = 0),
crossing point x₁* = 4t/(2+t), with in-tongue verification against the interval
[2t/(1+t), 2t]; (b) by exact lifted 3-variable LP (max v s.t. e_A ≥ v, e_B ≥ v,
box) via exhaustive vertex enumeration (all C(6,3)=20 active-set triples,
exact 3×3 Gaussian elimination + full feasibility check).

## Results

### Item 1 — Family T: s(t) = 2t²/(2+t); registered table (1/3, 1/14, 0, 1/18, 1/5)

e_A = (1+t)(x₁−x₂) − 2 − 4t, e_B = −(x₁+x₂) − 2 + 2t. Both entries strictly
decrease in x₂ (∂e_A/∂x₂ = −(1+t) < 0, ∂e_B/∂x₂ = −1 < 0 for all five t), so the
optimum sits on x₂ = −2. Analytic crossing x₁* = 4t/(2+t), value 2t²/(2+t).

| t | tongue [2t/(1+t), 2t] | x₁* = 4t/(2+t) | x₁* in tongue | analytic s | LP s | registered | verdict |
|---|---|---|---|---|---|---|---|
| −1/2 | [−2, −1] | −4/3 | yes | 1/3 | 1/3 | 1/3 | MATCH |
| −1/4 | [−2/3, −1/2] | −4/7 | yes | 1/14 | 1/14 | 1/14 | MATCH |
| 0 | [0, 0] | 0 | yes | 0 | 0 | 0 | MATCH |
| 1/4 | [2/5, 1/2] | 4/9 | yes | 1/18 | 1/18 | 1/18 | MATCH |
| 1/2 | [2/3, 1] | 4/5 | yes | 1/5 | 1/5 | 1/5 | MATCH |

LP argmax at (x₁*, −2) in every case, coinciding with the analytic crossing.
All five t: **MATCH** (analytic = LP = registered table = formula 2t²/(2+t)).

### Item 2 — Family T apex = (t(2+t)/(1+t), −2 + t²/(1+t))

Solved the 2×2 zero-line system exactly ((1+t)(x₁−x₂) = 2+4t, x₁+x₂ = −2+2t):

| t | solved apex | registered | zero-check (e_A, e_B at apex) | verdict |
|---|---|---|---|---|
| −1/2 | (−3/2, −3/2) | (−3/2, −3/2) | (0, 0) | MATCH |
| −1/4 | (−7/12, −23/12) | (−7/12, −23/12) | (0, 0) | MATCH |
| 0 | (0, −2) | (0, −2) | (0, 0) | MATCH |
| 1/4 | (9/20, −39/20) | (9/20, −39/20) | (0, 0) | MATCH |
| 1/2 | (5/6, −11/6) | (5/6, −11/6) | (0, 0) | MATCH |

All five t: **MATCH**.

### Item 3 — Family T′ (control): s = t

e_A = x₁−x₂−2+t, e_B = −x₁−x₂−2+t. Exact LP values: t = −1/2 → −1/2; −1/4 →
−1/4; 0 → 0; 1/4 → 1/4; 1/2 → 1/2 (argmax (0, −2) throughout). Registered s = t
at all five t: **MATCH**.

### Item 4 — Family T″ (control): s = 0

e_A = x₁−x₂−2+2t, e_B = −x₁−x₂−2−2t. Exact LP values: s = 0 at all five t
(argmax on x₂ = −2 with e_A = e_B = 0, x₁ = −2t). Registered s = 0: **MATCH**.

### Item 5 — Cross-check against the note text

- Line 2958: "s(t) = 2t²/(2+t)" with line 2959 table "(1/3, 1/14, 0, 1/18, 1/5)" —
  matches computed values exactly (silent-positive both signs, zero at t = 0,
  quadratic in t).
- Line 2955: "apex = (t(2+t)/(1+t), −2 + t²/(1+t))" — matches the solved apex at
  all five t (also echoed at line 3013).
- Control laws T′: s = t (note line ~2935, "Machine T′: the first-order poke:
  s = t exactly") and T″: s ≡ 0 (line ~2940) — both reproduce exactly.

## Verdict

| item | description | result |
|---|---|---|
| 1 | Family T s(t) = 2t²/(2+t), table (1/3, 1/14, 0, 1/18, 1/5), x₁* in tongue, LP agrees | MATCH (5/5) |
| 2 | Family T apex (t(2+t)/(1+t), −2 + t²/(1+t)) | MATCH (5/5) |
| 3 | Family T′ s = t | MATCH (5/5) |
| 4 | Family T″ s = 0 | MATCH (5/5) |
| 5 | Note-text cross-check (lines 2955, 2958–2959) | MATCH |

Every computed value reproduces the registered (λ11) laws exactly, by two
independent exact methods (analytic + lifted LP vertex enumeration). No
discrepancies found.

E29 VERDICT: PASS
