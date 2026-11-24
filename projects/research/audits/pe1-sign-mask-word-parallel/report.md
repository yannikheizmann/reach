# P-E1 — sign-parallel word-op evaluation — report

- Lane: `audits/pe1-sign-mask-word-parallel/`. Orchestrator-drafted prereg
  (2434626), dated pre-run corrections (e51c855 + executor C-notes C1–C4d),
  orchestrator-executed (six silent lane launch deaths; skeleton §0 protocol
  note). Raw: `results-pe1.json`.
- Clock stamps (verbatim): smoke `2026-11-22T13:40:01` (11 checks, 0 fails),
  production start `13:40:01`, end `13:40:03` CET. Wall 2 s, ONE process,
  nice 19. PROVISIONAL §28 pending the standard audit trail (this run is
  first-hand; the RED battery + cross-path byte-identity acted as the
  mechanical second hand; the critic audits on cycle).

## Verdicts per frozen bars (§4)

- **Bar A — EXACT-UNIFORM: REGISTERS.** Byte-identity 96/96 across all four
  paths (Fraction oracle, op-instrumented P-base, integer-pipeline P-word,
  P-packed stacked Lemma-1 multiply). The location stage's op count is
  data-independent per family (uniform across all instances, verified).
  The registered falsifier ("no uniform op budget without per-point
  branches") FAILS TO FIRE: branch-free exact word-parallel evaluation
  exists at the declared op model.
- **Bar B — WORD-PARALLEL WINS: REFUTES.** Median P-word total / P-base =
  **11.21** (≥ 1.0 on the median). The bitboard path loses by an order of
  magnitude at toy scale.
- **P-packed (reported separately, never pooled): REFUTES.** Median
  P-packed / P-base = **9,578**. The stacked P-M1 multiply is
  astronomically worse than scalar evaluation under limb pricing at toy
  scale — the H031 compute-side reservation ("one big multiplication is
  not compared against m·n small multiply-adds on any realistic cost
  model") is now QUANTIFIED in a declared model.
- **Location-stage standalone: 59.25× WORSE.** The chess core itself
  (64 sign answers per wall) loses: packing + gather + locate ≈ 59× the
  64 scalar compares it replaces.

## The refutation mechanism (sharper than the §9 prediction)

§9 predicted the OUTPUT stage kills the word path. The measured truth is
stronger: **the location stage dies first**, at the packing toll. Getting
64 integer pre-activations INTO a machine word costs ~2 limb-ops per point
on a ~576-bit accumulator (~18 limb-ops/point), and the per-point sign
gather costs as much again — versus ONE scalar compare per point for the
plain path. The bitboard analogy's premise (state natively in words) does
not transfer: chess state is BORN in bitboards; network values are born as
scalars and pay the packing toll at every layer. In chess terms: the
"board" must be re-painted after every move, at 60× the cost of the
queries it accelerates.

## RED battery outcomes (all fired)

- RED-F1 (ties): the flip changes the sign BOOKKEEPING (cell labels) but
  leaves outputs INVARIANT — provably (ReLU(0) = 0 on both branches), so
  the tie case is output-vacuous exactly per §6's parenthetical; recorded
  as an honest positive: the bitboard path is robust to wall ties.
- RED-F2: corrupting one wall mask (XOR 0b0101) breaks byte-identity ✓.
- RED-F3: float injection raises ✓. RED-F4: measured P-base = 96 on the
  hand case (the corrected constant; see C1) ✓. Determinism ✓.
- RED-PK: K = 1 under-declaration (Lemma-1 sharpness) detected ✓.

## Executor's dated corrections to the frozen prereg (never smoothed)

- C1: op-count convention — hidden unit 2f+1 (bias loaded into the
  accumulator), output 2f; §8's 56 was inconsistent (it elided the bias
  add and the hand case's literal-1 multiplies). RED-F4 constant 56→96.
  The correction INCREASES P-base, i.e. favors the word path — the
  refutation survives it with an order-of-magnitude margin.
- C2: big-int multiply priced schoolbook ⌈a/64⌉·⌈b/64⌉ (§1 was silent).
- C3: offset-binary packing replaces the two's-complement+offset sketch
  (output-equivalent, honestly counted).
- C4a–d (all smoke/production-caught): the stacked-64 Lemma-1 extension
  (stride S = (m−1)K+2n−1 keeps blocks disjoint; proved within by Lemma 1);
  signed values packed AS-IS (masking corrupted negatives); digit-base
  shifts carry the factor bl (the first draft shifted by e BITS — all
  digits corrupt, witness recorded); Lemma 1 computes only the LINEAR
  part — the bias 7b_i is added at the read (the hand case's zero biases
  hid this; production caught it).

## Honest scope

- The ratios are accounting-dependent (limb pricing, schoolbook multiply,
  the family digit widths). Both-way: under a model where packed values
  arrive free (chess-native representation), the location stage would win
  by construction — the datum is the boundary, not a universal claim.
- Scale: toy (96 small-integer nets, 64-point grids). The multiply's
  disadvantage is scale-DEPENDENT (subquadratic in limbs vs linear in
  points) — a crossover, if any, lives far above toy scale; not claimed,
  not measured here.
- Verdict: the exact-word-parallel slot is REAL (Bar A) but offers no
  op-count win at toy scale under any of the three declared paths
  (Bar B, P-packed, location-stage: all REFUTE). The bitboard encoding
  strand (F-I) has its boundary datum: record and park.

## Cost

2 s wall (production), 11 smoke checks, 96 instances × 4 paths, all exact.
