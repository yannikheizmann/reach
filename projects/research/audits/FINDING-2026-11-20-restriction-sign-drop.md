# FINDING 2026-11-20 — cell-wise restriction DROPS FACTOR SIGNS in the registered exp-037 machinery

**Status: verified first-hand (exact Fractions); recorded before any
FC-P4 run.  No banked result is invalidated (impact assessed and
closed below).**

## What

`r37._restrict_atom` (experiments/exp-037-k3full-library-census/
run_exp037.py:99-134), inherited verbatim by the exp-038b witness-scan
layer (`cellwise_verify_fast`, run_exp038b.py:193-229 via the same
restriction), builds the per-cell polynomial restriction of a
hinge-product atom from the raw form coefficients `(a1, a2, c)`
WITHOUT multiplying by the factor sign `s`.  The sign is used ONLY in
the activity test (`s * sigma[lidx] <= 0 -> None`).  The TRUE cell
value of an active factor is `s*l` (fc1.atom_value, run_fc1.py:220-
223); the restriction as implemented returns `l`.  For any active
atom with an odd number of negative-sign factors, the registered
machinery restricts it to the NEGATIVE of its true cell polynomial.

## How caught (first-hand, 2026-11-20)

exp-047's beyond-prereg restriction self-test (3-point
polynomial-vs-direct evaluation agreement on realized witness-scan
cells): kind "s" atom, form (0,1,5/6), s=-1, on rand13's arrangement
— polynomial evaluates to -28/66 at a cell-interior probe where the
atom's direct value is +28/66.  Exact-arithmetic reproduction,
assertion output preserved in the session record.

## Why the recorded verdicts stand (impact assessment, closed)

1. **exp-037's two rescue proofs (rand13, rand28)**: the rescue path
   feeds the ladder solve's `clean_x` DIRECTLY to `cellwise_verify`
   (run_exp037.py:234, 273-274 — no support minimization), and my
   deterministic replay of that exact path shows BOTH supports are
   all-positive-sign (rand13: constant + two s=+1 singles; rand28:
   constant + two s=+1 singles).  On an all-positive-sign support the
   unsigned restriction coincides with the true one, so the recorded
   PASS verdicts are correct facts.  Verified first-hand: both
   expansions pass 0-bad under BOTH conventions (rand13: 35 cells;
   rand28: 33 cells).
2. **exp-038b live run**: every cell-wise line so far is a
   DIAGNOSTIC on a candidate already known invalid by direct
   evaluation ("cell-wise: False over N cells (M bad)" with M>0);
   the False verdict stands under either convention, and every
   banked certificate is dual-path verified by DIRECT evaluation
   (atom values, convention-independent).
3. **The general hazard (why this matters)**: a candidate whose
   support contains negative-sign atoms is checked against wrong
   polynomials — a VALID candidate can FAIL (rescue missed: false
   negative) and a crafted INVALID candidate can PASS (unsound
   rescue "proof": false positive).  The registered "COMPLETE
   cell-wise coefficient comparison" (exp-038 README; exp-038b dated
   repair layer) is convention-defective for general supports.

## Fix (implemented + cross-validated, 2026-11-20)

experiments/exp-047-fcp4-k4-census/run_exp047.py `_restrict_atom4`
applies the sign (`a1, a2, c = s*a1, s*a2, s*c`) — the SIGNED
restriction is the ONLY one used for adjudication.  Cross-validation
(frozen FC-P4 prereg gates, run on KNOWN data only):
- GATE A: rand13's regenerated K<=2 expansion PASSES the signed
  degree-4 check, same 35 cells as the degree-3 machinery, 0 bad.
- GATE B: the deliberately-perturbed candidate FAILS (35 bad both
  machineries).
- SELF-TEST S (beyond prereg): signed MONOS4 polynomials agree with
  direct evaluation for all four atom kinds (s/p/t/q, 5 cells each).
- COMPARISON C: the verbatim-unsigned variant (kept ONLY for this
  record) also passes on rand13 — demonstrating the support-
  structure accident, not machinery correctness.

## Hand-off

λ77's staged remit already demands re-derivation of the degree-4
restriction algebra; the staged prompt (audits/
lambda77-launch-prompt-STAGED.md) now flags THIS finding so the
second hand adversarially examines the sign convention and the
impact assessment above.

## Addendum (2026-11-20, same day): LIVE-RUN operational risk closed

The live exp-038b census's falsifier continuation handles the
sign-artifact worst case explicitly: on a cell-wise False with a
VALID candidate, the direct-evaluation falsifier extraction
(cellwise_falsifiers_fast — witness points, DIRECT evaluation,
convention-independent) comes up empty, and run_exp038.py:186-190
breaks with the pre-anticipated verdict UNRESOLVED-NORATIONALFALSIFIER
— no hang, no infinite loop, no false claim.  Worst case: a valid
candidate is recorded UNRESOLVED instead of RESCUED; landing-time
adjudication (results layer + λ-audits) plus exp-047's SIGNED
machinery can re-verify any such row.  The live diagnostic lines
("cell-wise: False, N bad") keep their False verdicts (all
candidates so far invalid by direct evaluation); only the bad-CELL
COUNTS are convention-dependent (cosmetic, flagged here).
Verified first-hand by reading run_exp038.py:119-195.

## Hand-off completeness (2026-11-20)

λ78 (UNIT NINETY-SEVEN — exp-039 FG-P1 entropy/floor-lemma second
hand) and λ79 (UNIT NINETY-EIGHT — Claim-A design-draft math
audit) remits were read first-hand: NEITHER touches the cell-wise
machinery, so no additional flags beyond λ77's are needed.  The
finding's second-hand coverage is complete.
