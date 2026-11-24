# WP-T theory lane — report

Run: 2026-11-22, 13:23:35 CET (`date` verbatim, in results-wpt.json).
Artifacts: `skeleton.md` (frozen statement + proof), `executor.py`,
`results-wpt.json`, this report. Proof is the deliverable; the run corroborates.

## The statement (plain language)

For quantized weights on a grid of N = 2W̄+1 values per coordinate, if a net's
n-coordinate integer vector w lies within certified grid radius ρ of a predictor
ĝ that the decoder reconstructs from a C(G)-bit description, then w is described
EXACTLY by

  L_pred = C(G) + ⌈log₂N⌉ + ⌈n·log₂(2ρ+1)⌉ bits

(every side field priced: predictor, radius field ⌈log₂N⌉, enumerative residual
field; per-coordinate variant n·⌈log₂(2ρ+1)⌉; corpus-radius Mode 2 amortizes the
radius field). In real units: radius r at resolution ε gives ρ ≤ ⌊r/ε + 1/2⌋ (Lemma
C1), recovering the directive's target form n·⌈log₂(2r/ε+1)⌉ at r = με exactly.

## Win / lose conditions (proved, both ways)

- **WIN vs EVERY prefix code (optimal entropy coder included), in expectation**,
  per net, whenever C(G)/K + ⌈log₂N⌉ + ⌈n·log₂(2ρ+1)⌉ < H(W) (Corollary 2; with
  independent coordinates, H(W) = n·H_marg) — margin ≥ Δ = H(W) − that quantity.
- **Per-instance win vs the mandated baseline** (no probability needed, Corollary
  1): C(G) + ⌈log₂N⌉ + res(ρ) < min(⌈n·log₂N⌉, Σ⌈−log₂p(w_i)⌉).
- **LOSE (L1, radius):** ρ = W̄ ⇒ predict is structurally worse than even raw
  fixed-length storage, at every corpus size; no win unless the residual box is
  information-theoretically smaller than what it replaces
  (log₂(2ρ+1) < H_marg net of slacks). Break-even radius ≈ (2^{H_marg}−1)/2.
- **LOSE (L2, model cost / dimension):** per-net d-parameter predictors win iff
  d·⌈log₂M⌉ + C_map + side < the radius gain; break-even dimension d_be given
  exactly in Corollary 3. Small n kills it.
- **LOSE (L3, amortization):** one-time templates win only above
  K* = C(G)/(per-net radius gain − per-net side fields).
- Cheat-proof accounting: anything smuggled through G is priced at C(G) (a
  transmitted copy of w at ρ=0 scores exactly the raw cost — no win recorded).

## Proof status

All toolkit lemmas (T1 log facts, T2 pigeonhole, T3 enumerative field coding with
explicit rank/unrank, T4 Kraft via dyadic intervals — nested ⟺ prefix proved both
directions, T5 Shannon construction/Kraft converse, T6 E[L] ≥ H via Gibbs, T7
subadditivity, C1 grid rounding, C2 clip-safety) are proved from first principles
in skeleton.md §2; Theorem A §3, Theorem B §4 (raw enumerative, per-coordinate
Shannon, the strong mandated baseline min, the prefix-code floor with honest
McMillan scope note), Corollaries 1–3 + hybrid A″ §5, lose clauses §6. PROVISIONAL
until orchestrator proof-audits from scratch.

**One recorded correction (the run's catch, dated in skeleton §2.5):** the T5
construction sorts by INCREASING length; the first draft's "decreasing" had the
divisibility inference backwards. Caught before any registered artifact.

## Example numbers (hand-checked, machine-reproduced)

n = 8, W̄ = 7 (15 values), uniform marginal: baseline = 32 bits exactly (both
baseline schemes agree).
- **E1 WIN:** K = 3 nets, shared 32-bit template, ρ = 1: PRED total 83 vs BASE 96
  (win 13 bits, 13.5%); K = 1 loses 49 vs 32; break-even K* = 3 (K = 2: 66 vs 64).
- **E2 LOSE (radius):** ρ = 7 with a FREE template: per-net 36 vs 32, loses by 4
  structurally at every corpus size; radius cliff at ρ ≤ 4 win / ρ = 5 tie /
  ρ ≥ 6 lose (margins 28, 15, 9, 5, 2, 0, −2, −4).
- **E3 LOSE/WIN (budget):** per-net d×b-bit parameters at ρ = 1: win ⟺ d·b < 15 —
  2×7 bits wins by 1 (31 bits), 2×8 bits loses by 1 (33), 1×15 ties exactly (32).
  Break-even budget table: 28, 15, 9, 5, 2, 0, then negative (radius first,
  then budget).

## Machine corroboration (all bars registered)

- Bar A EXACTNESS: 1407/1407 round-trips byte-identical, 1407/1407 field lengths
  equal formulas (exhaustive boxes ≤ 256 elements + seeded sweeps n ≤ 4,
  W̄ ≤ 4, ρ ≤ 4, frozen LCG).
- Bar B FORMULA-MATCH: 26/26 — power table, R(ρ) = [0,13,19,23,26,28,30,32],
  R′(ρ) = [0,16,24,24,32,32,32,32], all E1–E3 numbers above.
- Bar C RED-EDGE: under-declared radius corrupts 170/170 and passes 180/180 at
  the true radius; one-bit-short residual field has exhaustive pigeonhole
  collisions 8/8 boxes; Kraft violators rejected 4/4, feasible lengths built
  prefix-free 5/5; uniform-p Shannon = raw fixed lengths; enumerative ≤
  per-coordinate on the full (n, W̄, ρ) grid.
- Determinism: battery re-run in-process bit-identical; JSON re-parse stable.
- Cost: seconds, nice 19, one process.

## Honest status

- The statement is weight-space description length only; NO trained-corpus
  claim, NO predictor-existence claim, NO function-level error claim, NO
  compute claim, NO machinery-novelty claim (scope §9). The certified-error
  connection is stated honestly: the residual ball is both what the residual
  field prices and what the certified instrument consumes; the theorem does not
  quantify the latter.
- Expectation-mode results assume i.i.d. nets (and independent coordinates
  where stated); per-instance Corollary 1 is assumption-free.
- PROVISIONAL; ready for orchestrator proof-audit from scratch. The proof
  (skeleton.md) is the deliverable; the machine part corroborates it.

Commit chain: 3d0340f (liveness) → 5f50e64 (skeleton frozen) → a57c22b
(correction + executor + results ALL PASS).
