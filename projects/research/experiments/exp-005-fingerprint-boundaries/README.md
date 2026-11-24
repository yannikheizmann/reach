# Exp-005: fingerprint boundary cases and the KM (output-dead kink-move)
# verification — M003 lemmas under mechanical test

Date: 2026-11-16 · Status: pre-registered before any mechanical run ·
exact arithmetic (Fraction) throughout. All predictions hand-derived in
M003 (§0 L1, §3.4, §1 Rem 1.4); the run is the independent verification.

## Test objects

**(F) Thin-face pair** (M003 L1): netS = [2,1,1] with form x₁−2, v=1,
C=0 (computes σ(x₁−2) = 0 on B); netZ = [2,1,1] zero net (v=0, C=0).
Same function on B; the σ-net's active-pattern region {x₁ ≥ 2} meets B
only in the face {x₁ = 2} (dim 1).

**(K) KM trio** (M003 Lemma 3.4): [2,3,1] nets, C=0, units:
 1: (1,0), b=0,  v=0  — the output-dead unit whose kink moves
 2: (−1,0), b=0, v=1  — computes σ(−x₁)
 3: (0,1), b=0,  v=0
- netK0: unit 1 form x₁   (kink at x₁ = 0)
- netK1: unit 1 form x₁−1 (kink at x₁ = 1, inside B)
- netK3: unit 1 form x₁−3 (kink at x₁ = 3, outside B → box-dead, D1)
All three compute σ(−x₁) on B.

**(A) Fingerprint-bound pair** (M003 Rem 1.4): netP: [2,2,1], forms
x₁ and −x₁, v=(1,1), C=0 → f = |x₁|; netM: v=(−1,−1) → g = −|x₁|.
DIFFERENT functions on B.

## Pre-registered predictions

- **P-F1:** netS and netZ function-equal on B (exact sampling).
- **P-F2:** naive terminal sets DIFFER (netS: {((0,0),0), ((1,0),−2)};
  netZ: {((0,0),0)}) — the thin-face pattern is feasible (closed
  nonemptiness) and contributes a map determined OUTSIDE B.
- **P-F3:** fingerprints (full-dim-witnessed terminal sets) EQUAL:
  both {((0,0),0)} — M003 L1/the T-FP witness definition working.
- **P-K1:** the KM trio pairwise function-equal on B; naive feasible
  joint bit-sets all DIFFER — netK0: 8 combos, netK1: 6 (the (1,1,·)
  combos die: {x₁≥1}∩{x₁≤0}=∅), netK3: 4 (bit 1 forced 0; the (1,0,·)
  full-dim combos of netK0/netK1 are KILLED in netK3).
- **P-K2:** terminal state sets EQUAL across the trio
  ({((0,0),0), ((−1,0),0)}); full-dim edge structure (level-1 state →
  reachable-from-full-dim-joints terminal keys) EQUAL across the trio
  — the killed combos' edges survive via complementary bits (KM lemma).
- **P-A1:** netP and netM function-DIFFER (exact sampling assertion).
- **P-A2:** naive terminal sets EQUAL (3 = 3: {((1,0),0), ((−1,0),0),
  ((0,0),0)} — the degenerate combos' ((0,0),0) map is shared);
  fingerprints EQUAL (2 = 2). **Fingerprint equality does NOT imply
  function equality** (M003 Rem 1.4 instantiated).
- **P-A3:** the joint→terminal assignments DIFFER (netP: bits (1,0) ↦
  ((1,0),0); netM: bits (1,0) ↦ ((−1,0),0)) — Level-2 structure
  (joint-labeled) is strictly more informative than the fingerprint;
  this is the honest content of the Level-2 retention problem.
- **P-R:** fingerprint equality re-confirmed on all documented
  same-function pairs (twins θ₁/θ₂: 5 = 5; dupes netA/netB: 4 = 4).
- **Falsification:** any mismatch invalidates the corresponding M003
  derivation; investigate before further claims.

## Scope

Shallow nets only; the deep-net frontier (swallowed kinks, M003
Remark 3.5) is NOT tested here. Raw: results/results.json.
