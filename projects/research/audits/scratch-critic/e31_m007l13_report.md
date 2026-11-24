# E31 — M007 §6.7(λ13) d=3 specimen-law audit (probe 16: P3 / C3)

**Target:** `math/notes/M007-wall-taxonomy.md` (λ13) block (lines 3237–3356), registered from
`math/m007_sidefree_probe16.py`. Box [−2,2]³, t-grid {−1/2, −1/4, 0, 1/4, 1/2}.

**Method (independent recompute):** standalone script `audits/scratch-critic/e31_m007l13_recompute.py`
(no repo probe modules imported), python3 + `fractions.Fraction` ONLY. Every quantity re-derived as
an exact vertex-enumeration LP: max v s.t. c·y ≥ k over y = (x₁,x₂,x₃,v), all 4-subsets of the
active constraint set enumerated, exact Gaussian solve, full feasibility check. Each branch/child
result was additionally re-solved in an independent coordinate space ((x₁,x₂,v) for branch slices,
(x₂,v)/(w,v) for child lines, w the exact line parametrization x₂ = t²+w(t−1), x₁ = t+t²+wt) — all
cross-checks agreed. Value-based vacuity: entries identically zero on a slice/line are dropped
(exactly the registered drops: F at t = 0 on both branch slices; F and G / F and G₁ at t = 0 on the
P3 / C3 child lines). Full run output: `e31_m007l13_recompute-out.txt`. Registered tables were
also cross-checked against the registered closed forms per t (self-consistent, all six families).

## Step 1 — P3 root s(t) (registered s = t² at all five t) — MATCH
Computed by LP: (1/4, 1/16, 0, 1/16, 1/4) = t² at all five t. Witness (t,0,t) has
−A = −B = t² exactly. **5/5 MATCH.**

## Step 2 — P3 branch_A margin (registered t²/(2−t); table (1/10, 1/36, 0, 1/28, 1/6)) — MATCH
Computed: (1/10, 1/36, 0, 1/28, 1/6); closed form min(t²/(2−t), t²/(1−t)) = t²/(2−t) confirmed
(t²/(2−t) < t²/(1−t) for t ≠ 0 — the F-const never binds, as registered). Entry F dropped at
t = 0 (F ≡ 0 on the slice), kept elsewhere — vacuity rule applied as stated. Cross-check LP in
(x₁,x₂,v): identical values. **5/5 MATCH.**

## Step 3 — P3 child margin (registered (1/6, 1/20, 2, 1/12, 1/2); 2 at t = 0, box-only) — MATCH
Computed on the line {x₁ = x₃ = t/(1−t)}: (1/6, 1/20, 2, 1/12, 1/2) = t²/(1−t) with the
double-vacuity value 2 at t = 0 (F ≡ G ≡ 0 there, both dropped, box-only). Explicit witness at
t = 0: (0,0,0), all six box slacks = 2, so the max min is 2 at x₂ = 0 — as registered. Cross-check
LP in (x₂,v): identical values. **5/5 MATCH.**

## Step 4 — C3 root s(t) (registered s = t² at all five t, attained at (t,0,t)) — MATCH
Computed by LP: (1/4, 1/16, 0, 1/16, 1/4) = t² at all five t. Witness (t,0,t) is region-feasible
and has −A = −B = t² exactly, so the max is attained there — as registered. **5/5 MATCH.**

## Step 5 — C3 branch_A margin (registered per-side: UP t²/2, DOWN t²/(1−t); table (1/6, 1/20, 0, 1/32, 1/8)) — MATCH
Computed: (1/6, 1/20, 0, 1/32, 1/8) — i.e. t²/(1−t) down (t < 0), t²/2 up (t > 0), 0 at t = 0.
The (p16-3) per-side law reproduces exactly: for t > 0 the three-way tent at the interior triple
crossing −B = x₁−t = x₂ gives value t²/2 (verified: at t = 1/4, x₂ = 1/32, x₁ = 9/32; at t = 1/2,
x₂ = 1/8, x₁ = 5/8 — interior, −B = t²/2); for t < 0 the x₂-coefficient of −B is positive, and
the constant F = t²/(1−t) binds (1/6, 1/20). Entry F dropped at t = 0. Cross-check LP in
(x₁,x₂,v): identical values. **5/5 MATCH.**

## Step 6 — C3 child margin (registered (1/6, 1/20, 1, 1/16, 1/4); 1 at t = 0 at x₂ = 1) — MATCH
Computed on the line {x₃ = t/(1−t), (1−t)x₁ + t·x₂ = t} (exact parametrization asserted in-script:
x₂ = t² + w(t−1), x₁ = t + t² + wt): (1/6, 1/20, 1, 1/16, 1/4) — down t²/(1−t), up t², and at
t = 0 (F ≡ 0, G₁ ≡ 0 dropped, G₂ live) the box-and-G₂ margin 1, attained at x₂ = 1 (witness
(0,1,0): G₂ = 2−x₂ = 1). Cross-check LP in (w,v): identical values. **5/5 MATCH.**

## Step 7 — Note cross-check ("t²/2" near the (λ13) block) — CONFIRMED
`t²/2` appears in the (λ13) block at lines 3334–3335: "at the triple crossing −B = x₁−t = x₂ =
t²/2 (interior), min with F: margin t²/2 — a NEW d=3-SPECIFIC coefficient", within the per-side
law registered at lines 3332–3340: UP (t > 0) margin t²/2, DOWN (t < 0) margin t²/(1−t), table
(1/6, 1/20, 0, 1/32, 1/8). Line 3368 records the (p16-3) correction history ("the C3 branch_A
margin law t²/2 was derived under the t > 0 sign structure ... the down-side law is t²/(1−t)"),
and line 3874 (block log) repeats "t²/2, the per-sign tent topology flip; run-3 ALL". The per-side
law is registered exactly as stated in the task. **CONFIRMED.**

## Verdict
All 30 recompute checks (6 families × 5 t-values) MATCH the registered laws, with independent
coordinate-space cross-checks agreeing throughout; the registered closed forms are
self-consistent with the registered per-t tables; witness/attainment claims (t,0,t); (0,0,0) at
t = 0 for P3 child; (0,1,0) at t = 0 for C3 child) all verified; the note's "t²/2" per-side law
cross-check confirmed. No discrepancy found.

**E31 VERDICT: PASS**
