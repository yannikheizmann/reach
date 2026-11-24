# Second-hand adjudication — P-G43 (H043 gauge-membership), 2026-11-24

Independent second-hand adjudicator; bars = skeleton §5 verbatim
(W-H43 / K-H43 / X-H43). No landed artifact modified; plain executor
never run (all re-runs read-only or in-memory).

## 1. What I re-ran / re-derived first-hand

- **Smoke** (`executor.py --smoke`): 14/14 `ok` (S1–S10 incl. C1–C3 on
  both sources, C4 dead-unit, C5 negative, subset P-DET).
- **Full measurement re-derived in-process** (module imported with
  `sys.argv=["x"]`; `measure(pairs, subset=False)` twice; no writes):
  passes byte-identical (P-DET holds) and **byte-identical to the
  landed results-h043.json** — tally independently reproduced: ALL
  0/91/0, NONCONST 0/17/0, CONST 0/74/0.
- **Tally arithmetic**: 91 pairs, all NOT-IN-GAUGE (74 const + 17
  nonconst); `cert` null for all; every pair has branch_kinds =
  4×REFUTED; no X-CLASS/X-CONSISTENCY verdicts; groups 0–6 const
  (11,11,11,11,11,11,8), groups 7–11 nonconst (4,4,3,3,3).
- **Spot pairs re-certified**: certified_err(base,vs) = 0 for all three
  spot pairs; base/vs class agreement (const/const, nonconst/nonconst
  ×2). C5 precondition re-certified: err(frozen-sub 1, 2) = 4 > 0.
- **Integrity**: executor.py sha16 `e43abce345b0fcfd`, skeleton.md
  `763da5842fd2ef2b` — both match the registered hashes in the H043
  hypothesis record; all 5 source pins pass at import.

## 2. Spot-check table (12 branch comparisons)

Branch order (π1,π2): (01,01),(01,10),(10,01),(10,10). "Mine" = my own
exact solve of the §3 L1/L2/L3 system (full Gaussian elimination over
ℚ in (c1[0],c1[1],c2[0],c2[1]); NOT solve_branch) + my own forcing
derivation for the reason.

| pair (class) | branches 0–3 mine | recorded | reason match |
|---|---|---|---|
| frozen-sub 7 vs 14 (const) | REFUTED ×4 — system inconsistent in all 4 (no assignment exists at all, positivity aside) | REFUTED ×4 | 4/4 verbatim (L3 forced c2[0]=0 / =−1 nonpositive) |
| frozen-sub 1223 vs fresh 6 (nonconst) | REFUTED ×4 — inconsistent in all 4 | REFUTED ×4 | 4/4 verbatim (L3 forced c2[1]=0 / c2[0]=0 nonpositive) |
| frozen-sub 380 vs 532 (nonconst, base 380) | branch 0: REFUTED (inconsistent) — L1 row i'=0 not proportional | REFUTED | verbatim |
| same | branch 1: REFUTED — L3 forced c2[0]=0 nonpositive | REFUTED | verbatim |
| same | branch 2: REFUTED — L1 forced c1[0]=0 nonpositive | REFUTED | verbatim |
| same | branch 3: REFUTED — L3 forced c2[0]=0 nonpositive | REFUTED | verbatim |

**Divergences: 0/12.** My linear solve shows each spot branch is
refuted even without positivity (system inconsistent outright).

## 3. Verdict against the bars

- **W-H43 arm (b)**: ≥1 NONCONST pair NOT-IN-GAUGE — ALL 17 nonconst
  pairs (groups 7–11) are NOT-IN-GAUGE: certified depth-2, box-scoped
  BEYOND-GAUGE witnesses on nonconstant functions; the λ78 func_key
  defect is structural on the decision-relevant class. Arms (a), (b′),
  (c) unoccupied (zero gauge certificates; AMBIGUOUS empty).
- **K-H43**: not occupied (not all-AMBIGUOUS; probe does not park).
- **X-H43**: did NOT fire. Controls: C1/C2/C3 both sources + C4
  dead-unit GAUGE-CERTIFIED with f_equal true; C5 negative
  NOT-IN-GAUGE (precondition err = 4 > 0, re-certified first-hand).
  Gates: cross_check, pair_count_is_91, controls_pass, class_agreement,
  consistency_all_zero all true. P-DET: two full passes byte-identical
  (re-verified). No crash.

## 4. Objections (preserved, none falsifying)

1. **Consistency gate vacuous on the witness universe**
   (n_consistency_checks = 0): zero GAUGE-CERTIFIED pairs means the
   "certified pairs re-certify f-equal" gate never exercised on real
   witness pairs. A pass per the frozen gate text; controls (C1–C4) and
   my 3 first-hand spot re-certifications (err = 0) cover the
   instrument, but the 91 witnesses' f-equality is carried by the
   frozen λ78 record + cross-check, not re-certified wholesale here.
2. **Residual label caveat, resolved by audit**: the final
   re-verification can attach "violated with forced assignment" to an
   assignment in which a free unknown was defaulted to 1 (not forced).
   Audit: a defaulted unknown can only enter fully degenerate
   equations (its forcing columns/rows are checked first), so a default
   can never manufacture a violation; and zero L2-labeled reasons occur
   in the landed record — 364/364 reasons are L1/L3 (census 302 L3 +
   62 L1, matching the record's own claim; templates: forced-c2
   nonpositive via w3 ×218, w3'=0-but-w3≠0 ×84, forced-c1 nonpositive
   ×39, row-not-proportional ×21, alive-A/dead-B ×2). All five are
   definition-level forced violations (c uniquely forced by a nonzero
   coefficient, or 0=nonzero involving no unknown). **No soundness gap.**
3. **Overstatement in landing prose** (STATE.md / hypothesis record;
   report.md is clean): "function-side canonical-by-construction is
   the only route" overreaches — the probe certifies only that the
   STANDARD gauge action (permutation + positive rescaling) fails on
   these 91 instances of one [2,2,2,1] box-scoped cohort (riders 2–3);
   it does not exclude richer parameter-side normalizations or other
   architectures.
4. report.md is thin (tally lines only) but accurate against the
   JSON; the interpretive weight sits in the hypothesis record, whose
   class split and refutation census match the data exactly.

## 5. One-line status

**CONFIRM** — W-H43 arm (b) (all 17 nonconst — and all 74 const — pairs
NOT-IN-GAUGE with definition-level forced refutations; controls, gates,
P-DET, tally arithmetic, 12/12 spot branches independently reproduced;
X-H43 did not fire), with the vacuous-consistency-gate and scope-wording
objections above preserved on the record.
