# M011 — The sharp bound: wall-arrangement non-simplicity at W ≥ 3 (census architecture)

**Status: PROVEN** (first-hand full case trees + c = 0 stratum
extension; adversarially verified second-hand by λ80 in three passes
— pass 1 full re-derivation + 150-net randomized falsification
search; pass 2 post-repair re-check, all items CONFIRMED exact; pass
3 wording-faithfulness confirmation, verdict PROMOTION-READY.
Cumulative: 234 exact-arithmetic nets, zero counterexamples.
Adjudicated at the exp-038b landing, 2026-11-21, which ACCEPTS
λ80's report: audits/scratch-exp038-landing/
ceb-sharp-bound-VERIFICATION-lambda80.md).

## Statement

In the census architecture ([2,2,2,1], W1 = I, rationals,
pairwise-distinct nonzero W2 entries), quantified over nets on which
the frozen machinery's `reps.build` returns: every net whose wall
set has W ≥ 3 walls has a NON-SIMPLE arrangement (a parallel pair
or a concurrent triple). The realizable simple types are exactly
W ∈ {0, 1, 2}:

- W = 2, {L_0, L_1}: exhibited (T1 construction).
- W = 2, {D_0, D_1}: exhibited via concentration-cancellation
  (rows (1,−1)/(2,−1), b2 = (−2,−4), outw = (1,−1); both diagonals
  through the common bend (2,0)).
- W = 1: exhibited via outw-column cancellation (census net 21).
- W = 0: exhibited (identical units, antiparallel outw — λ80's M3).

The architecture realizes NO simple arrangement type on ≥ 3 elements.
FULL SCOPE: no b1 exclusion (every level-1 bias) and no b2 exclusion
(the c = 0 stratum is closed by §10 of the proof draft).

## Key machinery facts (proved; see the proof draft for derivations)

- **BEND**: axisX_j ∩ D_j ∈ L_1 and axisY_j ∩ D_j ∈ L_0 at every
  b1; certified-box no-hiding (M = 2 + M0 + M2 keeps every relevant
  intersection in-box).
- **Coincidence regime split**: equal masked forms (regime A) dedup
  to one combo bit — the coincident line FIRES iff the class outw-sum
  ≠ 0; proportional-distinct forms (regime B, λ ≠ 1) never fire.
- **L-FIRE at c ≠ 0**: L_i fires ⟺ some constant-activity in-box
  segment has nonzero PARTIAL column sum Σ_{j active} outw_j·W2[j][i].
  Corollaries: single crossings have no escape; the only crossing-
  escape is concentration-cancellation; a crossing-free silence
  channel exists (always-active + column sum 0).
- **c = 0 stratum**: axis zero lines degenerate onto the level-1
  lines (no axis walls); the diagonal passes through the corner P'
  and crosses both level-1 lines there; the one-side channel is real
  exactly here (zero-form exclusion); positive same-sign c = 0 rows
  are ACTIVATORS (a first-hand prediction falsified by the machine
  and corrected — recorded in §10).
- **W = 4**: full 9-assignment tree, all parallel-free assignments
  closed (Case 2 machine-validated: the (4,0,1) BEND triple).
- **W = 3**: full tree (a)–(d), all closed; escapes reach only W ≤ 2.

## Scope flags (carried into every reuse)

1. The wall-set notion is machinery-specific (fired deduped lines of
   the certified cell structure) — NOT the full bent-hyperplane
   arrangement of the literature.
2. Quantified over nets where `reps.build` returns. A NONEMPTY
   machinery-assert stratum exists and is FLAGGED, not resolved:
   misaligned coincident REGIME-B (λ = −1 antiparallel proportional)
   axis pairs with outw_0 = λ·outw_1 make reps.py:268–269 raise
   (`f_B != pieces` — the term-equal gluing divergence at
   reps.py:205–206). Machine exhibit M1; aligned twin M1b builds.
3. Tiny fixed architecture: the theorem is about [2,2,2,1] with
   W1 = I; no claim about wider architectures.

## Novelty (first-hand §29 spot-check, 2026-11-21)

SCOPED-NOVEL — see knowledge/frontiers/NOVELTY-SCAN-LOG.md (entry of
2026-11-21): the nearest lines (Grigsby–Lindsey genericity; counting
literature; Hanin–Rolnick average case; Petersen parametrization
degeneracy) neither classify arrangement types realizable by a fixed
architecture nor state forced-degeneracy results; the closest line
explicitly defers the non-generic regime.

## Evidence pointers

- Proof draft (full trees, §§1–10, repaired + wording-passed):
  audits/scratch-exp038-landing/ceb-sharp-bound-PROOF-DRAFT-2026-11-21.md
- λ80 three-pass verification:
  audits/scratch-exp038-landing/ceb-sharp-bound-VERIFICATION-lambda80.md
- Probes: ceb-sharp-bound-probe-2026-11-21.py/.md/.txt;
  lambda80-verify-probe.py; lambda80-recheck-probe.py (this
  directory).
- Repaired-§5 chain: commits 06428a8 (repair), 353b015 (re-check +
  wording pass), 5d53eac (pass-3 residual clause).
