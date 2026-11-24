# Orchestrator first-hand verification battery for λ94's CATCH-1 (2026-11-21 late night)

The orchestrator's own sampling-free exact route deciding λ94's
CATCH-1 on the exp-042 landing, INDEPENDENT of both the exp-042
census (its frozen conventions) and λ94's re-census (its §5 stage-1).

**The test**: for a continuous PWL f, a wall is functional at a
subsegment iff the second difference
f(m+εn̂) + f(m−εn̂) − 2f(m) ≠ 0
at the subsegment midpoint m, with n̂ = the wall's normal (a,b) and
ε an exact rational below half the nearest perpendicular crossing
of another recorded wall (continuity forces the gradient jump
parallel to n̂, so the test is exact — no sampling, no rep tables,
no sliver conventions). CK-const ⟺ all fired subsegments share one
jump value D/(2ε); SHEAF ⟺ ≥2 distinct. Nets rebuilt by the
verified deterministic replay (mse byte-match asserted per net) +
the frozen 1/256 rationalization; the random control by the
registered exact rule. Wall inventories: the exp-042 records'
recorded lines (both censuses agree on them; 2 of fold-a1-s0's
lines verified ≡ the rationalized unit lines up to the census's
sign normalization).

## Results (the two battery outputs, t14-battery.txt + ctl-battery.txt)

1. **CATCH-1 CONFIRMED IN FULL, including the 8/14**: the TRUE
   matched concurrence-point-flat prevalence over the 14 non-collapsed
   T1∪T3 nets is **8/14 = 4/7 ≈ 0.5714** — the SAME 8-net set as
   λ94's stage-1 census (fold-a0-s1, fold-a1-s0, fold-a2-s0,
   fold-a2-s2, pwl3-a0-s0, pwl3-a0-s1, pwl3-a2-s0, pwl3-a2-s2), by
   a third, fully independent route. The H019 landing layer's 1/14
   numerator (the sip measure) is incommensurable with the
   concurrence-point-flat comparators — the sip net (fold-a0-s0,
   2 walls) cannot concur by construction.
2. **The exp-042 census under-detects wall functionality — a
   convention failure mode, NOT an implementation bug**: walls
   recorded DEAD/NO-SEG that are truly CK-const (13 on the trained
   cohort incl. fully-sampled segments: e.g. fold-a1-s0 walls 3–4,
   n_sampled = n_segs), one recorded CK-const truly DEAD, and
   SHEAF↔CK-const confusions in BOTH directions (3 on the control).
   λ94's §3 duty-2 census reproduced the exp-042 classes bit-exact
   (shared rep machinery) — the conventions are faithfully
   implemented and wrong on these arrangements.
3. **BAR-3's measured number is wrong but the bar holds**: the
   control's CK-wall fraction is truly **33/94 ≈ 0.3511**, not
   19/94 ≈ 0.2021 (14 missed CK walls) — still strictly < 1/2, so
   BAR-3 (the tilt statement) survives with a thinner margin.
4. **The sip classification of fold-a0-s0 STANDS** (its 2 walls
   verify CK-const; no census-miss on the net) — the H008 core
   (BAR-1's 1/14) has positive evidence so far; full cohort
   re-derivation delegated to the repair lane.
5. The trained-cohort flat count is box-dependent (λ94's
   G±2 = 4/14 vs G±4 = 8/14); the comparators' census box is ±4 —
   the matched box — confirming 8/14 as the commensurable number.

---

## DATED ERRATUM (2026-11-21 late night; λ139 critic catches 1–3, CONFIRMED by the orchestrator's recount of the very files below)

This README's results section understated two counts and
mis-joined one exemplar:
- "**13** on the trained cohort" is WRONG — the t14 battery records
  **20** DEAD/NO-SEG→CK-const walls on the T1∪T3 cohort (12 DEAD +
  8 NO-SEG); 13 is the CONTROL's count (11 NO-SEG + 2 DEAD, per
  ctl-battery.txt). The battery outputs below were always correct;
  this README's prose swapped the cohorts.
- "fold-a1-s0 walls 3–4, n_sampled = n_segs": only wall 3 is
  fully sampled (2/2); wall 4 is 3 segs/2 sampled. The
  fully-sampled failure mode has 10 genuine instances.
- "SHEAF↔CK confusions both directions (3 on the control)": the
  control has 7 (4 SHEAF→CK + 3 CK→SHEAF).
No verdict changes: the 8/14 flat-rich set, 33/94, the sip-net
verification, and every bar conclusion in the README stand as
written.
