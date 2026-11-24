# PREREGISTRATION FC-P4 — the K=4 additive census + the per-net grade-uniformity datum (successor to FC-P2; 28-net)

**Registered 2026-11-20 (window 8, late), BEFORE any registered
run.** Probe status (pre-prereg, first-hand, this window):

- **K=4 calibration, 3/3 INCONSISTENT with directly-verified
  certificates**: rand02 (105 weights @443 over 6845 atoms);
  rand03 (106 weights @898 over 6845); rand15 (124 weights @399
  over 4523).  The depth ladder deepens: no probed net is
  representable at any additive grade tested (K≤4).
- **Grade-uniformity REFUTED on rand02**: its K≤3 certificate
  (55 weights, regenerated and re-verified: 1565/1565 atoms,
  ∫f dμ = 1) annihilates only 3900/5280 K=4 quads and
  12367/14784 K=5 quints — the K≤3 annihilator does NOT lift;
  separation is GRADE-ESSENTIAL (the per-grade certificates are
  genuinely different measures).

## The questions

1. **Primary (the K=4 census):** do all 28 exp-037-certified nets
   fail additive representation at K=4 (quadruple hinge-products
   over each net's own library)?  Probe says 3/3 fail; the census
   measures the cohort.  If confirmed: the depth landscape closes
   at "NO census net is representable by additive hinge products
   of its own library at any grade tested (K≤4)".
2. **Secondary (the grade-uniformity datum, per net):** does ANY
   net's K≤3 certificate annihilate its full K=4 quad set?
   (Calibration: rand02 does not — 1380/5280 survive.)  Registered
   expectation: 0/28.  A single YES would be the exceptional
   structure worth its own cycle.

## Registered procedure (per net)

- **Atoms**: full K≤4 over the net's deduped library forms:
  fc1 K≤2 (c/x1/x2/s/p) + r37 triples (t, 8 sign variants) +
  quadruples (q, 4 forms, 16 sign variants).  Sizes 4523–6845.
- **Adjudication**: the exp-037 grid ladder (1/2 base; 1/4, 1/8,
  1/16 held-out; caps 40 iterations / 4000 points);
  INCONSISTENT → dual certificate + DIRECT verification (every
  atom annihilated, ∫f dμ = 1) → THEOREM by the restriction
  argument.  LADDER-CLEAN → the COMPLETE cell-wise coefficient
  check with the DEGREE-≤4 extension (MONOS4, 15 monomials; the
  q-restriction), cross-validated before the run on rand13's
  known-good K≤2 expansion (must PASS with the same cell count
  as the degree-≤3 machinery) and on a deliberately-perturbed
  candidate (must FAIL); cell enumeration = the exp-038b
  witness-scan (exact, feasibility-proven this window).
- **Secondary arm**: regenerate the net's K≤3 certificate
  (deterministic ladder replay) and evaluate it against every
  quad atom; record the surviving fraction.
- **Census targets**: the 28 exp-037-certified nets.  rand13/28
  (K≤2-representable) EXCLUDED from the primary but INCLUDED in
  the secondary datum (their K≤3 certificates do not exist —
  the ladder is consistent; recorded as N/A).

## Registered predictions (before the run)

- **Primary**: 28/28 INCONSISTENT with verified certificates
  (weights 50–200, points 350–1000; rand03-style outliers
  possible — its ladder needed 898 points at K=4).
- **Secondary**: 0/28 uniform.
- **Alternative outcomes recorded honestly**: any RESCUE
  (cell-wise-proven at K=4) is a major split finding — the first
  "needs exactly 4" net; any uniform YES likewise.

## Gates (pre-committed)

- **K1 (resolution)**: every net ends RESOLVED (certificate
  theorem or cell-wise proof or cell-wise-refuted-then-resolved
  via the falsifier continuation as in exp-037/038).  CAP → K1
  FIRES (verbatim).
- **K2 (verification)**: every certificate directly verified;
  every rescue cell-wise-proven; the degree-4 cell-wise extension
  passes BOTH cross-validation gates before adjudicating any
  ladder-clean candidate.

## Cost (honest)

Probe throughputs: 10–45 min/net primary (heavy Fraction RREF at
4.5–6.8k atoms); secondary ~2–5 min/net.  Total ≈ 6–15 h single
CPU.  Sequenced AFTER exp-038 (in flight) to avoid CPU
contention.

## Scope honesty

Claims cover: additive hinge-product atoms over each net's OWN
library at K≤4, the 28-net LCG cohort, box [−4,4]².  NOT
claimed: K≥5 (the union-span membership question is registered
as the mathematical target; per-grade failure is the measurable
proxy); non-additive completions (exp-038's dual forms are the
parallel registered arm); other architectures / trained nets.

## Two-hands / provenance

Designer: this prereg + the window-8 probe chain (K=4 on
rand02/03/15 with verified certificates; the rand02
grade-uniformity refutation).  Executor: first-hand script
importing the FROZEN exp-028/037 machinery + the dated exp-038b
witness-scan layer (cross-validated this window).  Second hand
(λ77): re-verify all certificates; re-derive the degree-4
restriction algebra; adversarially examine the uniformity test
(the support of μ₃ is the K≤3 ladder point set — is evaluating
higher-grade atoms on THAT point set the right test, i.e., does
μ₃'s failure to extend measure nonexistence of ANY uniform
certificate, or only nonexistence of one supported on those
points?  The registered claim is the WEAK one: the specific μ₃
does not lift); examine the cell-wise extension
cross-validation; examine the compute-boundary honesty (K=5
census cost ~3× K=4 — feasible single-net, deferred).
