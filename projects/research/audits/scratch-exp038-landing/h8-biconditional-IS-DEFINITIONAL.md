# H8 biconditional is DEFINITIONAL, not empirical — first-hand proof note
**Filed 2026-11-21 (orchestrator first-hand, from the recording code
itself; supersedes the "H8 biconditional STRENGTHENED 37/37 → 41/41"
verdicts in reanalysis-hypotheses-2026-11-21.md and the scan-log
DATA-ANALYSIS entry — a rigor correction caught BEFORE landing.)**

## Claim under correction

The re-analysis tallied "mass=0 ⟺ d2_min > 1/16 holds 37/37 (now
41/41 certificates)" as a STRENGTHENED empirical hypothesis (H8).
**It is not an empirical hypothesis at all: given the recording
definitions in run_exp038.py (localization_record, lines 97–116),
it is a two-line identity.**

## Definitions (verbatim from the code, lines 102–116)

- `sup` = [(p, λ_p) : λ_p ≠ 0] — the certificate's support points
  with their EXACT weights (line 102–103).
- `total` = Σ_{sup} |λ_p| — positive L1 mass (line 104).
- For each support point p: d2(p) = min over wall triple points q
  of squared distance (lines 108–109).
- `near` = Σ_{sup, d2(p) ≤ 1/16} |λ_p| (lines 111–112); the
  recorded mass = near/total (line 116).
- `d2_min` = min over sup of d2(p) (line 113/115: ds[0]).

## Proof (both directions, assuming nonempty support)

(⇐) If d2_min > 1/16, then every p ∈ sup has d2(p) > 1/16, so no p
passes the ≤ test: near = 0, hence mass = 0. ∎

(⇒) If d2_min ≤ 1/16, let p* ∈ sup attain it. Then p* passes the ≤
test and contributes |λ_{p*}| > 0 (nonzero BY DEFINITION of sup),
so near ≥ |λ_{p*}| > 0; total > 0 since sup is nonempty and all
its |λ| are positive. Hence mass = near/total > 0. ∎

So mass = 0 ⟺ near = 0 ⟺ no support point within 1/4 of a triple
point ⟺ d2_min > 1/16. **The 41/41 tally is vacuous confirmation —
no possible certificate could violate it.** (Consistency check: the
two d2_min = 0 instances, rand06-r2 and rand17-r1, both have
positive mass, as the identity demands.)

## What remains genuinely empirical in H8

1. **d2_min = 0 ⟺ a triple point lies on the half-integer grid**
   (the grid-coincidence mechanism). Verified first-hand for both
   instances (degeneracy-flags-RESOLUTION.md); the converse (no
   grid triple point ⟹ d2_min > 0) is an empirical regularity of
   the cohorts — no proof is claimed.
2. The observed DISTRIBUTION of mass/d2 values across nets (the
   five non-localization rungs as instances of a tail phenomenon)
   is descriptive, not law-governed.

## Required record consequences (executed this date)

- CENSUS-SCOREBOARD.md non-localization section: relabel the
  biconditional as definitional; "pass" is vacuous by identity.
- PREDICTION-TABLE rand19 entry: same relabel.
- NOVELTY-SCAN-LOG / STATE: dated correction appended (the H8
  "STRENGTHENED" verdict downgraded to DEFINITIONAL-IDENTITY; the
  re-analysis worker's other verdicts are untouched).
- λ74 staged prompt: if any duty asks the second hand to verify
  the biconditional as an empirical finding, it must instead
  verify the identity proof above against the code (checked
  separately this date).
- RESULTS-LAYER-TEMPLATE: the landing instantiation must state
  the biconditional as a DEFINITIONAL REMARK with this proof, not
  as a census-confirmed law.
