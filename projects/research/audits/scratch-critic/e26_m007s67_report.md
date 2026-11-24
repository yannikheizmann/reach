# E26 Mechanical Audit — M007 §6.7(λ7) peak identity & (λ3) family Z′ laws

**Target:** `math/notes/M007-wall-taxonomy.md` §6.7(λ7a)/(λ7b) families Q, Q2
(peak identity, child margins) and §6.7(λ3) family Z′ (s(t) = t², apex wall values).

**Method:** fully independent recompute, exact arithmetic (`fractions.Fraction`),
own script `audits/scratch-critic/e26_audit.py` (no repo probe modules imported).
Tent peak computed exactly by candidate enumeration {−2, 2, crossing-if-in-box}
(valid since min of two affine functions is concave PL, so its max over an interval
is attained at a breakpoint or endpoint). Z′ s(t) by exact maximization of the
affine σ_aA over the region.

---

## 1. Family Q: e₁ = (1+t)w + t, e₂ = −w − t, box w ∈ [−2, 2]

### (a) Tent peak t_N (independent exact recompute)

| t | t_N (computed, exact) | argmax w | registered −t²/(2+t) | MATCH |
|---|---|---|---|---|
| −1/2 | −1/6 | 2/3 | −1/6 | MATCH |
| −1/4 | −1/28 | 2/7 | −1/28 | MATCH |
| 0 | 0 | 0 | 0 | MATCH |
| 1/4 | −1/36 | −2/9 | −1/36 | MATCH |
| 1/2 | −1/10 | −2/5 | −1/10 | MATCH |

### (b) Peak identity t_N == κ·g

| t | w₁ | w₂ | g = w₂−w₁ | κ = −a₁a₂/(a₁−a₂) | κ·g | t_N | identity | registered g = −t²/(1+t), κ = (1+t)/(2+t) | MATCH |
|---|---|---|---|---|---|---|---|---|---|
| −1/2 | 1 | 1/2 | −1/2 | 1/3 | −1/6 | −1/6 | EXACT | −1/2, 1/3 | MATCH |
| −1/4 | 1/3 | 1/4 | −1/12 | 3/7 | −1/28 | −1/28 | EXACT | −1/12, 3/7 | MATCH |
| 0 | 0 | 0 | 0 | 1/2 | 0 | 0 | EXACT | 0, 1/2 | MATCH |
| 1/4 | −1/5 | −1/4 | −1/20 | 5/9 | −1/36 | −1/36 | EXACT | −1/20, 5/9 | MATCH |
| 1/2 | −1/3 | −1/2 | −1/6 | 3/5 | −1/10 | −1/10 | EXACT | −1/6, 3/5 | MATCH |

Identity t_N = κ·g holds EXACTLY (Fraction equality) at all five parameters.

### (c) Child point z₁ = w₁ and child margin m₁

Child point z₁ = −t/(1+t) matches registered at all t (−1/2·? values: t=−1/2 → z₁=1;
t=−1/4 → 1/3; t=0 → 0; t=1/4 → −1/5; t=1/2 → −1/3). Kept entries at z₁: entry e₁ is
vacuous (value exactly 0) and dropped; kept = {e₂(z₁), z₁+2, 2−z₁}.

| t | e₂(z₁) = −t²/(1+t) | box slacks | m₁ (computed) | registered m₁ | MATCH |
|---|---|---|---|---|---|
| −1/2 | −1/2 | 3, 1 | −1/2 | −t²/(1+t) = −1/2 | MATCH |
| −1/4 | −1/12 | 7/3, 5/3 | −1/12 | −1/12 | MATCH |
| 0 | (vacuous: 0, dropped) | 2, 2 | **2** | **2** | MATCH |
| 1/4 | −1/20 | 9/5, 11/5 | −1/20 | −1/20 | MATCH |
| 1/2 | −1/6 | 5/3, 7/3 | −1/6 | −1/6 | MATCH |

- m₁(0) = 2 exactly (both wall entries vacuous at θ₀, dropped by the value-based
  convention; box-only margin = 2). **VERIFIED.**
- Slopes (2 − m₁)/|t| at the four nonzero t: t = −1/2 → 5; t = −1/4 → 25/3 ≈ 8.33;
  t = 1/4 → 41/5 = 8.2; t = 1/2 → 13/3 ≈ 4.33. Monotone blow-up as |t| → 0
  (≈ 2/|t| growth, m = 2 sign-flip mode, m₁ < 0 for t ≠ 0): **grows without bound — VERIFIED.**

---

## 2. Family Q2: e₁ = (1+t)w + t², e₂ = −(1−t)w + t², box w ∈ [−2, 2]

### (a) Tent peak t_N

Crossing at w = 0 (in-box) at all t; e₁ increasing, e₂ decreasing → peak there.

| t | t_N (computed) | registered +t² | MATCH |
|---|---|---|---|
| −1/2 | 1/4 | 1/4 | MATCH |
| −1/4 | 1/16 | 1/16 | MATCH |
| 0 | 0 | 0 | MATCH |
| 1/4 | 1/16 | 1/16 | MATCH |
| 1/2 | 1/4 | 1/4 | MATCH |

### (b) Peak identity

| t | w₁ | w₂ | g = w₂−w₁ | κ | κ·g | t_N | identity | registered g = 2t²/(1−t²), κ = (1−t²)/2 | MATCH |
|---|---|---|---|---|---|---|---|---|---|
| −1/2 | −1/2 | 1/6 | 2/3 | 3/8 | 1/4 | 1/4 | EXACT | 2/3, 3/8 | MATCH |
| −1/4 | −1/12 | 1/20 | 2/15 | 15/32 | 1/16 | 1/16 | EXACT | 2/15, 15/32 | MATCH |
| 0 | 0 | 0 | 0 | 1/2 | 0 | 0 | EXACT | 0, 1/2 | MATCH |
| 1/4 | −1/20 | 1/12 | 2/15 | 15/32 | 1/16 | 1/16 | EXACT | 2/15, 15/32 | MATCH |
| 1/2 | −1/6 | 1/2 | 2/3 | 3/8 | 1/4 | 1/4 | EXACT | 2/3, 3/8 | MATCH |

Identity t_N = κ·g holds EXACTLY at all five parameters (note g and κ are even in t,
matching the registered closed forms).

### (c) Child point z₁ = w₁ = −t²/(1+t) and child margin m₁

Kept entries at z₁: e₁ vacuous (dropped); at t = 0, e₂(z₁) = 0 is ALSO vacuous and
dropped (double vacuity). m₁ = min(kept wall values, box slacks z₁±).

| t | e₂(z₁) = 2t²/(1+t) | box slacks | m₁ (computed) | registered m₁ | MATCH |
|---|---|---|---|---|---|
| −1/2 | 1 | 3/2, 5/2 | 1 | 1 | MATCH |
| −1/4 | 1/6 | 23/12, 25/12 | 1/6 | 1/6 | MATCH |
| 0 | (vacuous: 0, dropped) | 2, 2 | **2** | **2** | MATCH |
| 1/4 | 1/10 | 39/20, 41/20 | 1/10 | 1/10 | MATCH |
| 1/2 | 1/3 | 11/6, 13/6 | 1/3 | 1/3 | MATCH |

- m₁(0) = 2 exactly. **VERIFIED.**
- Slopes (2 − m₁)/|t|: t = −1/2 → 2; t = −1/4 → 22/3 ≈ 7.33; t = 1/4 → 38/5 = 7.6;
  t = 1/2 → 10/3 ≈ 3.33. Blow-up as |t| → 0 (m = 2 vacuity-jump mode, m₁ > 0 shrinking
  to 0 while m₁(0) = 2): **grows without bound — VERIFIED.**

---

## 3. Family Z′ (§6.7(λ3)): walls x₂ ≥ t, x₁ ≥ t; A = (1−t)x₂ − t,
B = (1−t)x₁ − t; σ = (−1, −1); box |x| ≤ 2

### s(t) = t² exactly (at t ∈ {1/4, −1/2})

σ_aA = t − (1−t)x₂ is affine, decreasing in x₂ (coefficient 1−t = 3/4 resp. 3/2 > 0).
Exact maximization over the region slice x₂ ∈ [t, 2] (walls + box):

| t | max over x₂ ∈ [t, 2] of t − (1−t)x₂ | attained at | t² | registered s(t) = t² | MATCH |
|---|---|---|---|---|---|
| 1/4 | 1/16 | x₂ = t = 1/4 | 1/16 | 1/16 | MATCH |
| −1/2 | 1/4 | x₂ = t = −1/2 | 1/4 | 1/4 | MATCH |

Hence σ_aA ≤ t² on {x ≥ t} (and identically σ_bB ≤ t² by symmetry), so
min(σ_aA, σ_bB) ≤ t²; equality is attained at the corner (t, t) where both entries
equal t − (1−t)t = t². Therefore **s(t) = t² EXACTLY — VERIFIED** at both parameters.
This also confirms the registered inequality σ_aA = t − (1−t)x₂ ≤ t − (1−t)t = t².

### Apex point wall values

Apex p = (t/(1−t), t/(1−t)):

| t | apex p | wall value F: x₂ − t | wall value G: x₁ − t | t²/(1−t) | > 0? | MATCH |
|---|---|---|---|---|---|---|
| 1/4 | (1/3, 1/3) | 1/12 | 1/12 | 1/12 | yes | MATCH |
| −1/2 | (−1/3, −1/3) | 1/6 | 1/6 | 1/6 | yes | MATCH |

Both wall values equal t/(1−t) − t = t²/(1−t) > 0 exactly — **VERIFIED.**

---

## 4. Cross-check against registered text in M007-wall-taxonomy.md

- **"t²/(2+t)"** (family Q): present, line 2405 — "t_N = −t²/(2+t) — SILENT-NEGATIVE
  both sides" (§6.7(λ7) probe-11 specimen block). My exact t_N values equal
  −t²/(2+t) at all five t. **MATCH.**
- **"2t²/(1+t)"** (family Q2): present, line 2417 — "child margins 2 → 2t²/(1+t)".
  My exact child margins equal 2 at t = 0 and 2t²/(1+t) at all nonzero t. **MATCH.**
  (Line 2416's registered κ = (1−t²)/2, g = 2t²/(1−t²) and line 2413's t_N = +t²
  also all match my tables exactly.)
- **"t²/(1−t)"** (Z′ apex): present, lines 2225/2228 — "margins t²/(1−t)" and
  "t/(1−t) − t = t²/(1−t) — the EVEN, SECOND-ORDER product"; also line 2220's
  "s(t) = t² EXACTLY both sides (σ_aA = t − (1−t)x₂ ≤ t − (1−t)t = t² on the region,
  equality on the corner line)". My exact recomputes agree on every value. **MATCH.**

---

## 5. Verdict table (all items)

| Item | Result |
|---|---|
| Q: t_N = −t²/(2+t) exact, 5 params | MATCH (5/5) |
| Q: peak identity t_N = κ·g exact | MATCH (5/5, exact Fraction equality) |
| Q: κ = (1+t)/(2+t), g = −t²/(1+t), z₁ = −t/(1+t) | MATCH (5/5) |
| Q: m₁(0) = 2; m₁ = −t²/(1+t) else | MATCH (5/5) |
| Q: (2−m₁)/|t| → ∞ as t → 0 | VERIFIED (5, 25/3, 41/5, 13/3 at ±1/2, ±1/4) |
| Q2: t_N = +t² exact, 5 params | MATCH (5/5) |
| Q2: peak identity t_N = κ·g exact | MATCH (5/5) |
| Q2: κ = (1−t²)/2, g = 2t²/(1−t²) | MATCH (5/5) |
| Q2: m₁(0) = 2; m₁ = 2t²/(1+t) else | MATCH (5/5) |
| Q2: (2−m₁)/|t| → ∞ as t → 0 | VERIFIED (2, 22/3, 38/5, 10/3) |
| Z′: σ_aA ≤ t² on region; s(t) = t² exactly (t = 1/4, −1/2) | MATCH (2/2) |
| Z′: apex wall values t²/(1−t) > 0 | MATCH (2/2) |
| Registered strings present & consistent (lines 2405, 2413–2417, 2220–2228) | MATCH |

**Overall: all computed values match the registered tables; peak identity verified
as an exact identity at every tested parameter; both child-margin firing modes
(sign-flip for Q, vacuity-jump for Q2) show unbounded (2−m₁)/|t| as t → 0.**

Audit script: `audits/scratch-critic/e26_audit.py` (self-contained, Fraction-exact).

E26 VERDICT: PASS
