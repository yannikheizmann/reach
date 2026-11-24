# CE-A probe result — certificate bit-complexity is NOT flat at census scale
**Filed 2026-11-21 (orchestrator first-hand, seconds-scale exact-arithmetic
probe per creative-embryos-2026-11-21.md §CE-A(e); PROVISIONAL embryo
evidence — promotion still requires the full falsifier spec + first-hand
§29 spot-checks). Data: 18 banked K≤2 Farkas dual weight vectors (16 from
exp-028 certificates-census.json + rand02's two arms from
certificates.json; the remaining 7 of the "25" live in exp-037 records as
counts only, no weight vectors — recoverable only by recompute).**

## Measured profile (per dual: support size, per-coefficient rational
bit-length = numerator bits + denominator bits, exact Fraction arithmetic)

| instance | support | min | median | max | total bits |
|---|---|---|---|---|---|
| rand07 | 37 | 6 | 27 | 53 | 1029 |
| rand08 | 33 | 5 | 22 | 50 | 752 |
| rand09 | 29 | 4 | 17 | 40 | 528 |
| rand10 | 57 | 4 | 45 | 60 | 2218 |
| rand11 | 57 | 7 | 20 | 46 | 1224 |
| rand12 | 46 | 6 | 41 | 91 | 1979 |
| rand14 | 51 | 11 | 41 | 93 | 2339 |
| rand16 | 36 | 3 | 14 | 45 | 604 |
| rand17 | 34 | 3 | 11 | 42 | 503 |
| rand18 | 24 | 6 | 22 | 48 | 528 |
| rand19 | 25 | 3 | 18 | 32 | 469 |
| rand20 | 46 | 4 | 29 | 95 | 1499 |
| rand21 | 44 | 10 | 36 | 71 | 1663 |
| rand24 | 36 | 10 | 45 | 79 | 1555 |
| rand26 | 34 | 4 | 14 | 51 | 653 |
| rand29 | 54 | 28 | 62 | 107 | 3459 |
| rand02 (K≤2-full arm) | 29 | 4 | 18 | 30 | 521 |
| rand02 (K3wall arm) | 66 | 7 | 37 | 80 | 2584 |

## Findings

1. **NOT full-support**: supports 24–66 of 203–245 atoms (10–28%),
   2.75× spread.
2. **NOT uniform bit-length**: median 11–62 bits (5.64× spread),
   mean 28.8, stdev 14.0; max coefficient up to 107 bits (rand29).
3. **Internal structure**: Pearson r(support, median bits) = +0.620;
   r(support, total bits) = +0.831 — heavier-support certificates
   also carry heavier coefficients (N = 18, small-n honesty).
4. Heaviest: rand29 (3459 total bits, median 62); lightest:
   rand17/rand16/rand26 (503/604/653 bits, medians 11–14) — the
   same light trio that appears in the exp-038 iter-count analysis
   as fast-resolving small-atom nets. Bit-complexity co-varies with
   the same instance-scale covariates as every other measured
   quantity (collinearity caveat applies).

## Verdict against CE-A's falsifier

The falsifier ("all duals full-support with uniform bit-length and
no structure — then certificate complexity is flat at our scale and
the measurable claim is dead") **DOES NOT FIRE on the uniformity
clause**: the profile is decisively stratified. The measurable-
quantity claim (CE-A(c)) gets its first supporting datum.

## Honest caveats

1. The **near-pocket stratification axis** — the actual interpolation
   prediction (certificate collapse approaching the degeneracy
   pocket) — is NOT yet tested: pocket members (the 414 collapsed
   nets) are K≤2-REPRESENTABLE, hence have NO dual certificates at
   all (no refutation exists for a representable instance — the
   pocket side is structurally certificate-empty). Testing the
   boundary-collapse prediction requires a pocket-DISTANCE measure
   on the non-representable side (e.g., parameter distance to the
   named collapsed strata) — a designed follow-up, not a banked
   re-analysis.
2. The **per-cell decomposition** clause of the falsifier spec
   (restricted-atom duals per cell) is NOT yet run (heavier; needs
   the exp-028 atom machinery).
3. N = 18 of 25; the missing 7 are exp-037-arm duals whose weight
   vectors were not persisted.

## Consequence for the promotion decision

CE-A survives its cheapest falsifier clause with positive evidence.
Remaining before any H01x promotion: the pocket-distance follow-up
design, the per-cell profile, and the first-hand §29 spot-checks of
the worker's nearest-works table (all post-landing window items).
