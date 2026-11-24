# Exp-003 analysis — gauge-canonicity of the box-DADD

Date: 2026-11-16 · Exact arithmetic (Fraction) throughout · seeds pinned in
`run_exp003.py` (gauge: 1000+draw; box-dead: 2000+draw; λ ~ U(0.2, 5.0)).

## Outcome vs. pre-registered predictions

- **P-G (gauge → isomorphism under covariance): CONFIRMED 24/24.** Every
  gauge draw (3 per base net × 8 base nets) satisfied all checks exactly:
  (a) 200-point exact sample equality of outputs; (b) per level h ≤ H the
  reachable state sets correspond exactly under σ ↦ diag(λ^h)·P_h(σ);
  joint sets correspond under bits ↦ bits∘π^{-1}; transitions commute;
  (c) terminal state sets exactly equal (not just isomorphic) — as derived
  in Lemma G1: the output-layer transition cancels the last hidden layer's
  gauge, so terminal affine maps are *identical* across the gauge class.
- **P-D (box-dead → isomorphism): CONFIRMED 3/3, in a stronger form.**
  For the two trained nets with a box-dead layer-1 unit (xor4-[2,6,6,1]-s0
  unit 0; circle-[2,6,6,1]-s0 unit 0) and the hand-built box-dead net
  (unit 2), the perturbed nets produced **exactly equal** reachable state
  sets, joints, and transitions at every level ≥ 2, exactly equal terminal
  states, and identical level-1 joint bit-sets with the dead bit 0 in all
  of them — literal equality, not merely isomorphism, because the dead
  unit's row is masked out of every feasible composition (Lemma D1).
- Five base nets had no box-dead layer-1 unit (recorded as skips). The
  degenerate pilot net's always-on unit (zero row, b=1) is box-ALIVE, not
  box-dead — correctly not a candidate.
- **Falsifications: none.** No mismatch at any level of any pair.

## Reading (honest scope)

1. exp-003 does **not** prove C1. Both transform families are
   same-function *by construction* (proofs in README / M002 Lemmas G1,
   D1). What the run establishes: the DADD quotient is *consistent* with
   the two proven equivalence classes — the covariance algebra is exactly
   right, merging interacts correctly with the gauge (equal states stay
   equal after covariance), and non-gauge degenerate reparameterizations
   leave the reachable structure untouched. This removes C1 risks (ii)
   ("gauge-equivalent nets could have different reachable state sets")
   and the box-dead degeneracy from risk (i).
2. The box-dead result is the scientifically stronger of the two: it is a
   *non-gauge* same-function-on-box pair, and the DADD ignores precisely
   the parameters the function ignores (arbitrary incoming weights of
   never-active units). Training created box-dead units in 2 of 4 trained
   nets — so this degeneracy is not exotic; the DADD handles it by
   construction.
3. What remains open for C1: same-function parameterizations beyond
   gauge + box-dead (duplicated/redundant units, width redundancy,
   cross-layer degeneracies), i.e., the identifiability question — litnote
   probe in flight; proof attempt next (M002 §8 flags the one genuine
   mathematical subtlety found during the derivations: *lower-dimensional
   feasible pattern regions* admit non-function-determined affine
   extensions, so terminal-state invariance needs a general-position
   assumption or an isomorphism-formulation of C1).
4. Corollary of G1 worth naming (recorded in M002): within the gauge
   class, the multiset of terminal affine maps is a parameterization-
   independent fingerprint of the function's linear regions (under general
   position) — the seed of an exact equivalence certificate.

## Cost

~6 min wall-clock, single-threaded CPU (Apple M1), exact rational
arithmetic; 8 base nets, 24 gauge pairs + 3 box-dead pairs, each pair two
full box-DADD builds. Raw: `results/results.json`.
