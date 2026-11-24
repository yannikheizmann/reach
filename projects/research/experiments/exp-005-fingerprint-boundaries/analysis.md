# Exp-005 analysis — fingerprint boundary cases; KM lemma verified

Date: 2026-11-16 · exact arithmetic · all predictions pre-registered in
README.md before the run · raw: `results/results.json`.

## Outcome vs. pre-registered predictions — ALL CONFIRMED

- **P-F1..F3 ✓ (thin face).** netS/netZ same function on B; naive
  terminal sets DIFFER (netS carries the extra map ((1,0),−2) from the
  face-only pattern {x₁ ≥ 2} ∩ B, dim 1); fingerprints EQUAL
  ({((0,0),0)} both). M003 L1 verified: the dim-witnessed definition
  exactly excludes outside-B-determined maps.
- **P-K1..K2 ✓ (KM trio).** All three pairwise same function; naive
  feasible joint sets 8 / 6 / 4 — pairwise different (the bit-indexed
  joint structure is NOT canonical: it moves with the output-dead
  unit's kink); terminal sets EQUAL across the trio
  ({((−1,0),0), ((0,0),0)}); full-dim edge targets EQUAL. Details
  match the derivations exactly: in K1 the (0,0,·) combo becomes
  full-dim ([0,1] band) while (1,1,·) dies; in K3 bit-1 is forced 0 —
  the full-dim combo (1,0,·) of K0/K1 is KILLED in K3 and its edge
  survives via (0,0,·) with the same terminal. **KM Lemma 3.4 (M003)
  holds mechanically: garbage bits move, the QDADD state graph does
  not.**
- **P-A1..A3 ✓ (fingerprint bound).** |x₁| vs −|x₁|: functions differ;
  naive terminal sets EQUAL (3 = 3); fingerprints EQUAL (2 = 2);
  joint→terminal assignments differ. **Fingerprint equality does NOT
  imply function equality** (M003 Remark 1.4 instantiated); the
  joint-labeled Level-2 structure is strictly more informative.
- **P-R ✓ (replay).** Twins: FP 5 = 5 equal; dupes: FP 4 = 4 equal.

## What this secures

1. **T-FP (M003 Theorem 1.1) is now theorem + mechanical evidence**:
   the full-dim-witnessed terminal fingerprint is function-determined,
   unconditional, exactly computable — and its two boundary behaviors
   (thin-face exclusion; sound-not-complete) are both instantiated
   exactly.
2. **The correspondence lemmas of M003 (N1, DUPE, D1, D1′, KM) all have
   verified mechanical instances** — every known same-function move
   preserves the QDADD state graph + terminal sets exactly. Junk lives
   only in degenerate/thin structure (M003 L2) — now tested in four
   independent ways (dupes, thin face, KM garbage bits, |x₁| degenerate
   combos).
3. C1′-shallow's missing piece is exactly the classification anchor:
   VERIFY-003 (Ramakrishnan Thm 1–4 firsthand) is the next load-bearing
   verification; then C1′-shallow upgrades from conjecture to theorem
   (or dies honestly).

## Cost

< 5 s wall-clock, single-threaded CPU, exact rational arithmetic.
