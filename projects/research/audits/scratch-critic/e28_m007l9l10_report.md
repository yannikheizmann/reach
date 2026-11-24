# E28 mechanical audit — M007 §6.7 (λ9)/(λ10): box-hosted and multi-cap riding-wall laws

**Target.** The riding-wall laws registered in
`math/notes/M007-wall-taxonomy.md` §6.7(λ9)/(λ10) (families VB from
`math/m007_sidefree_probe12.py`, families MC2/MC2b from
`math/m007_sidefree_probe13.py`).

**Method.** Fully independent recompute (no repo probe imports): own
exact-arithmetic machinery (`fractions.Fraction` only), script at
`audits/scratch-critic/e28_m007l9l10_recompute.py` (output preserved at
`audits/scratch-critic/e28_m007l9l10_recompute-out.txt`).

- `s(t) = max over region of min(A,B)`: exact candidate enumeration
  (region vertices from pairs of constraint lines + A=B crossings on
  constraint lines, all feasibility-checked) — the lifted-LP vertex set.
  Independently cross-checked by an exact 3-variable (x₁, x₂, v) LP
  vertex enumeration. **Both methods agreed on every value below.**
- Branch margin `t_A(t)`: slice {A=0} parametrized x₁ = 2+t−t·x₂,
  x₂ = w; entries (B, cap value, all four box slacks incl. the riding
  facet slack W = 2−x₁) restrict to affine functions of w; exact
  1-D candidate enumeration (interval endpoints + pairwise crossings)
  over slice∩box, with the registered value-based vacuity convention
  (entries identically zero on the slice are DROPPED — this is the
  convention stated in the note's (λ9b) and in probe 12's B4/B6).
  Independently cross-checked by an exact 2-variable (w, v) LP. Both
  agreed on every value.
- Region (box∩caps) nonempty at all audited t for all three families.

TS = (−1/2, −1/4, 0, 1/4, 1/2); box [−2,2]²; caps x₂ ≤ 1+t and (MC only)
x₂ ≤ 1+2t.

---

## 1a. Family VB root law s(t)  (A = x₁+t·x₂−t−2; B = x₂−t; cap x₂ ≤ 1+t)

Registered: s = −t for t<0, s = t² for t>0, 0 at t=0; probe 12 table
B1 / note line 2699 "(1/2, 1/4, 0, 1/16, 1/4) = t² up / −t down".

| t | computed (candidates) | computed (LP) | registered table | registered closed form | verdict |
|---|---|---|---|---|---|
| −1/2 | 1/2 | 1/2 | 1/2 | −t = 1/2 | **MATCH** |
| −1/4 | 1/4 | 1/4 | 1/4 | −t = 1/4 | **MATCH** |
| 0 | 0 | 0 | 0 | 0 | **MATCH** |
| 1/4 | 1/16 | 1/16 | 1/16 | t² = 1/16 | **MATCH** |
| 1/2 | 1/4 | 1/4 | 1/4 | t² = 1/4 | **MATCH** |

## 1b. Family VB branch_A margin t_A(t)

Registered: t_A(0) = 1/2, t_A(t) = t²/(1+t) for t>0, t_A(t) = −t for
t<0 (probe 12 B4 table (1/2, 1/4, 1/2, 1/20, 1/6); note (λ9b) lines
2668–2670, computed with the facet slack dropped at t = 0).

| t | slice∩box domain in w | computed kept (1-D) | computed kept (LP) | computed ALL entries (no drop) | registered | closed form | verdict |
|---|---|---|---|---|---|---|---|
| −1/2 | [−2, 1] | 1/2 | 1/2 | 1/2 | 1/2 | −t = 1/2 | **MATCH** |
| −1/4 | [−2, 1] | 1/4 | 1/4 | 1/4 | 1/4 | −t = 1/4 | **MATCH** |
| 0 | [−2, 2] | 1/2 | 1/2 | 0 | 1/2 | 1/2 (special) | **MATCH** |
| 1/4 | [1, 2] | 1/20 | 1/20 | 1/20 | 1/20 | t²/(1+t) = 1/20 | **MATCH** |
| 1/2 | [1, 2] | 1/6 | 1/6 | 1/6 | 1/6 | t²/(1+t) = 1/6 | **MATCH** |

- At t = −1/2 both closed forms give 1/2 (−t = t²/(1+t) = 1/2),
  exactly as the registration states — **MATCH**.
- The ALL-entries column shows the drop is load-bearing only at t = 0
  (W ≡ 0 there); at t ≠ 0 the facet slack W = t(w−1) is kept and binds
  (up: W∩C crossing → t²/(1+t); down: B∩W crossing at w = 0 → −t),
  reproducing the (p12-2) correction narrative verbatim.

## 1c. Vacuity census at t = 0 (exactly)

| item | restricted form on slice (grad, const) | vacuous? | verdict |
|---|---|---|---|
| box-facet slack W = 2−x₁ | (0, 0) | identically 0 → vacuous (dropped) | **MATCH** |
| B = x₂−t | (1, 0) | not vacuous | **MATCH** |
| cap value (1+t)−x₂ | (−1, 1) | not vacuous | **MATCH** |

Margin at t=0 with ALL entries = 0 (the identically-zero W caps the
min); with the vacuous entry dropped = 1/2 = the B/C tent peak
(h*−b₀)/2 = 1/2. Exactly the registered (λ9b) account — **MATCH**.

## 2. Family MC2 root law s(t)  (B = x₂−1−t; caps x₂ ≤ 1+t, x₂ ≤ 1+2t)

Registered: s = 0 for t ≥ 0, s = t for t < 0 — "s = (γ_bind − b₁)t"
with γ_bind = 2, b₁ = 1 (probe 13 M2-1 table (−1/2, −1/4, 0, 0, 0);
note (λ10a)(c) lines 2808–2812).

| t | computed (candidates) | computed (LP) | registered table | closed form (γ_bind−b₁)t | verdict |
|---|---|---|---|---|---|
| −1/2 | −1/2 | −1/2 | −1/2 | t = −1/2 | **MATCH** |
| −1/4 | −1/4 | −1/4 | −1/4 | t = −1/4 | **MATCH** |
| 0 | 0 | 0 | 0 | 0 | **MATCH** |
| 1/4 | 0 | 0 | 0 | 0 | **MATCH** |
| 1/2 | 0 | 0 | 0 | 0 | **MATCH** |

The box∩caps region is NONempty at all five t (e.g. x₂ ≤ 0 at
t = −1/2 with x₂ ≥ −2); the computed s = t < 0 on the down side is the
registered "down side empties" signal (the {A ≥ 0, B ≥ 0} wedge is
empty there — attained at the down binding cap x₂ = 1+2t, x₁ = 2, with
A = 2t² ≥ 0, B = t, exactly the closed form's attainer described in
(λ10a)(c)).

## 3. Family MC2b root law s(t)  (B = x₂−1−2t; same caps)

Registered: s = 0 for t ≤ 0, s = −t for t > 0 — mirrored switch,
γ_bind = 1, b₁ = 2 (probe 13 M2b-1 table (0, 0, 0, −1/4, −1/2); note
line 2812–2813).

| t | computed (candidates) | computed (LP) | registered table | closed form (γ_bind−b₁)t | verdict |
|---|---|---|---|---|---|
| −1/2 | 0 | 0 | 0 | 0 | **MATCH** |
| −1/4 | 0 | 0 | 0 | 0 | **MATCH** |
| 0 | 0 | 0 | 0 | 0 | **MATCH** |
| 1/4 | −1/4 | −1/4 | −1/4 | −t = −1/4 | **MATCH** |
| 1/2 | −1/2 | −1/2 | −1/2 | −t = −1/2 | **MATCH** |

## 4. Cross-check against the note's registered closed forms (grep)

- `"s = (γ_bind−b₁)t"` / `"s = (γ_bind − b₁)·t"` present at note
  lines 627, 2599, 2808, 2809, 3245 (as of this audit; the note gained
  a concurrent (λ11) registration mid-audit, shifting some line
  numbers). MC2/MC2b machine values at lines 2811–2813 ("MC2: down
  side s = t < 0 (γ_bind = 2, b₁ = 1) … MC2b mirrored: up side
  s = −t < 0 (γ_bind = 1, b₁ = 2)") — **match** my computed tables
  2 and 3.
- `"t_A(0) = 1/2"` present at note line 2668 ((λ9b), with
  "t_A(t) = t²/(1+t) up / −t down" at line 2670 and the machine VB
  s-table "= t² up / −t down" at line 2699) — **match** my computed
  tables 1a/1b.
- Probe sources: `m007_sidefree_probe12.py` (s_tab lines 194–195 =
  (1/2, 1/4, 0, 1/16, 1/4); ta_tab lines 202–203 = (1/2, 1/4, 1/2,
  1/20, 1/6); B6 census lines 243–250), `m007_sidefree_probe13.py`
  (M2 s_tab lines 249–250 = (−1/2, −1/4, 0, 0, 0); M2b s_tab lines
  258–259 = (0, 0, 0, −1/4, −1/2)); both output files end "ALL PASS".
  All registered values match my independent recompute.

---

## Audit-code defect note (own LP cross-check path; resolved)

An interim run of this audit's own 2-variable (w, v) margin
cross-check LP in `e28_m007l9l10_recompute.py` produced spurious
values (lp-kept = −3/2, −7/4, −2 at t = −1/2, −1/4, 0 and `None`
at t = 1/4, 1/2), momentarily flagging VB t_A as MISMATCH. Root
cause, concretely: the box-domain row for `w ≤ 2` was encoded as
`((−1, 0), 2)` — i.e. the constraint `−w ≥ 2`, which forces
`w ≤ −2` — a sign error on the right-hand side (it must read
`((−1, 0), −2)`, i.e. `−w ≥ −2`). With the wrong row, the LP's
slice∩box domain collapsed to w = −2 for t < 0 (margins evaluated
at a single wrong endpoint, giving the negative values) and became
infeasible for t > 0 (w ≥ 1 from the x₁ ≤ 2 row conflicting with
w ≤ −2, giving `None`). This was a defect in MY audit code's row
convention only: the 1-D kept path — the correctly-modeled
comparison against the registered law, with the registered
value-based vacuous-drop convention — matched the registered
t_A = (1/2, 1/4, 1/2, 1/20, 1/6) at all five t throughout, and the
registered laws were never implicated. After the one-line fix, the
LP path reproduces the 1-D kept values exactly at all five t (see
the preserved final output
`e28_m007l9l10_recompute-out.txt`; the first run's numbers survive
only in this note and in the session record). All MATCH/MISMATCH
verdicts in this report are judged on the correctly-modeled
comparison (1-D kept path, and post-fix LP as a confirming
cross-check), per the audit spec.

---

## Verdict

Every audited item — VB s(t) (5 values × 2 methods), VB t_A(t) (5
values × 2 methods, both vacuity conventions reported), the t = 0
vacuity census (3 items + both margin variants), the t = −1/2
closed-form coincidence, MC2 s(t) and MC2b s(t) (5 values × 2 methods
each) — **MATCHES** the registered tables and closed forms exactly,
in exact rational arithmetic. 0 mismatches.

**E28 VERDICT: PASS**
