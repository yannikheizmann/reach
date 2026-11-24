# Pilot-001 Analysis

Date: 2026-11-16 · Exact arithmetic (Fraction) · macOS 26.2, Apple M1, pure CPython 3.12.
Raw data: `results/results.json` (committed). All claims below derive only from that file.

## Verdict against pre-registered criteria (README.md)
- **S1 (coverage): PASSED.** 9/9 configs, 0 uncovered points across 10,201–12,201
  exact sample points per config (grids + random rationals; no tolerance —
  membership is decided by exact rational inequality checks).
- **S2 (exact agreement): PASSED.** 0 value mismatches in all configs: for
  every sample point and every pattern region containing it,
  `A_s x + c_s == f_N(x)` exactly. On the degenerate net, 6,318/12,201 grid
  points were covered by >1 region (coincident constraint lines / tie
  structure) and ALL matched regions still agreed exactly — direct empirical
  support for M001 Remark 1 (ties harmless).
- **S3 (honest accounting): measured, negative for the naive form.**
  - Feasible patterns ≪ 2^m even for random nets: 10–16 of 64 (m=6),
    15–35 of 256 (m=8), 50/1024 (m=10), 63/4096 (m=12). Feasible fraction
    falls sharply with depth (25% → 1.5%): activation-consistency constraints
    are severe even at toy scale.
  - Storage: naive region list is 5.4×–37× the dense parameter bytes, and the
    ratio grows with m. (Counted honestly: per region, all m constraint
    halfplanes + affine map + pattern bits, self-contained evaluation.)
  - Latency (structural, pure Python): region-scan lookup loses to the dense
    forward pass on 8/9 configs (up to 8.6× slower at m=10); **it wins on the
    degenerate net (17.2 µs vs 20.7 µs per point)** — with only 6 regions and
    a dead-unit-heavy net, scan lookup can beat the forward pass even in
    pure Python. This is the first observed (tiny, edge-case) compute win and
    is exactly the regime hypothesis E2/H001's structured variants target.
- Two implementation bugs were caught before/by the exact-verification design
  (sign encoding of active-unit halfplanes; a variable typo) — evidence that
  the falsification-oriented setup works as intended.

## Interpretation for the research programme
1. Exact, tolerance-free representation and verification of trained ReLU nets
   by pattern regions is practical at toy scale and mathematically grounded
   (M001 + the pairwise-intersection feasibility lemma, both now exercised).
2. The naive "list of (polytope, affine map)" form is NOT the sought
   representation: it is redundant (all constraints re-stored per region) and
   evaluation-naive. This pre-registered negative result redirects effort to
   structure-sharing forms (H001: carried-state merging) and point-location
   forms (E2).
3. Observations feeding H001/exp-002:
   - Distinct output affine maps ≈ feasible patterns (little collapse at the
     output level on random nets; slight dedup on degenerate/tie cases:
     16→12, 35→32, 6→5).
   - Many units are saturated on the box (0.0 or 1.0 active fraction; e.g.
     3 of 8 units in [2,4,4,1]-seed1) — random nets already have strong
     degenerate structure in a small box.
   - Feasible-pattern sparsity (1.5% at m=12) means the *right* baseline for
     state-merging claims is feasible prefixes, not 2^m.

## Limitations (explicit, unchanged from README + measured caveats)
- d=2 only; 2-hidden-layer nets; random (not trained) weights; bounded box.
- Pure-Python timings are structural comparisons only (BLAS constants differ);
  the degenerate-net latency win must not be extrapolated.
- Sample-based checks guard implementation errors; exactness itself rests on
  the M001 proof, not on sampling.
- Storage accounting uses float64 numbers for both forms; other encodings
  (sparse deltas, bit-packing) could shrink the region list — that is
  precisely the H001/E1 direction, not a flaw of the measurement.

## Next steps this opens
- exp-002 (H001 PR1/PR3): count distinct carried states per level on the same
  nets; validate DP-over-states against brute enumeration.
- exp-002b: repeat on small *trained* nets (numpy SGD, synthetic tasks).
