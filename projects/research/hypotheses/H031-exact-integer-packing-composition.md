# H031 — Exact integer-packing layer composition (linear-only)

**Status: CONFIRMED at toy scale (proved + machine-verified + first-hand
adjudicated 2026-11-22); scoped-novel (the framing, not the mechanics —
see nearest works). Storage leg refuted by a structural law.**

**Plain-language question (rule 22):** can a layer's integer weight
matrix be stored as ONE big number so that applying the layer is just
multiplying by another big number — exactly, with no cross-talk — and
does that ever save space? Goal properties: compute (exact
composition) + storage (refuted). Scale: toy (synthetic small-integer
families; no real-net claim).

**Origin:** user idea 2026-11-22 (critic channel,
oversight/USER-IDEA-2026-11-22-bitboard-encoding.md, §P-M1), ingested
at oversight/INGEST-2026-11-22-bitboard-encoding.md; probe lane
audits/pm1-integer-packing-probe/ (skeleton.md = the proof record;
executor.py; results-pm1.json; report.md). Orchestrator proof audit:
LEDGER 2026-11-22 (commit 17db191) — all three lemmas re-derived
first-hand before the run; RED-control numbers re-derived by hand at
landing; cross-process reproduction bit-identical (all 452 instances,
smoke log, determinism; only wall_seconds differs).

## The claim (scoped)

For W ∈ ℤ^{m×n}, x ∈ ℤ^n, pack P(W) = Σ W_ij·b^{iK+j}, X = Σ x_j·b^{N−j}.
One big-integer multiplication Z = P(W)·X, one addition of the
precomputable constant Bal = M·Σ_{e=e_min}^{e_max} b^e (M = n·W̄·x̄),
and m digit reads recover y = Wx EXACTLY, provided N ≥ n−1,
**K ≥ n (sharp)**, **b ≥ 2nW̄x̄ + 1 (sharp)**. Linear layers compose
exactly under the encoding by two routes (pack the composite W₂W₁, or
extract–repack–apply); the composition law is **LINEAR-ONLY**: ReLU
admits no single-multiply+window op on the packed form (affinity
witness), and costs m digit reads + sign tests + repack. P itself is
provably NON-multiplicative (P(I)² = 15876 ≠ 126 = P(I)): the encoding
lives at the apply-op level, not the object level.

**Machine corroboration (frozen bars, adjudicated on frozen text):**
Bar A EXACT-COMPOSITION registers at 452/452 byte-identity (196/196
single-layer + 256/256 two-layer, both paths), 0 bound violations,
determinism bit-identical, RED controls fire exactly at the proved
bound edges (K = n−1 corrupts via cross-term leak AND carry-wrap;
b = 2nW̄x̄ corrupts via carry-chain; both pass one notch above).

## The storage law (refutation, sharpened at adjudication)

Packing NEVER beats bound-aware storage, and the penalty is
STRUCTURAL, not a toy-scale artifact: a digit slot must hold an
n-fold sum of products, so the packed form spends
≈ (2w + log₂ n) bits per w-bit entry against the bound-aware
w bits — a factor ≥ 2 that WORSENS with layer width n. Measured at
toy families: 2.33× (16-entry), 2.48–2.51× (binary/ternary/3-bit).
Under a generous 16-bytes/entry accounting the packed form is
smaller everywhere (bits/bytes ratio 0.047–0.699) — the storage
verdict is accounting-dependent, but under the fair bound-aware
accounting the refutation is essential (the carry headroom is pure
padding; information content is the invariant — the same separation
NOTE-7 recorded for the certified tier, resurfacing in this family).
Adaptive per-instance packing (b = 2·M_act+1) is measured (slack
0–3176; the family bound is attained exactly on 5/196 random
instances — sharp in practice, never sharp for the fused two-layer
composite bound) and saves only instances whose actual sums run
below worst case.

## Nearest works and exact deltas (≥3, per §29 rule 17; scan lines in
## knowledge/frontiers/NOVELTY-SCAN-LOG.md, 2026-11-22)

1. **Dumas–Lecerf–Roch–Tisserand 2008** (arXiv:0809.0063 §7,
   "Simultaneous Modular Reduction and Kronecker Substitution"):
   packs MATRIX entries into single machine words and compresses
   both operands of a modular matrix product. Delta: they pursue
   word-sized modular compression for polynomial linear algebra; no
   layer-composition law, no nonlinearity obstruction, no storage
   byte accounting, no sharpness analysis (K ≥ n, b ≥ 2nW̄x̄+1 both
   sharp, RED-verified).
2. **The classical Kronecker-substitution line** (Kronecker 1882;
   vzGG03 §8.4; Harvey 2009 multipoint KS, arXiv:0712.4046; FLINT's
   nmod_poly_mat_mul_KS / fmpz_mat_mul entry-size family): owns the
   carry-isolation bounds and signed-digit readout as computational
   algebra. Delta: same as (1) — toolkit, not an NN representation;
   this record's contribution is the framing: apply-level exact
   layer composition, the proved ReLU boundary, and the storage law.
3. **BNN/XNOR-Net line** (Courbariaux et al. 2016, arXiv:1602.02830;
   Rastegari et al., ECCV 2016): word-parallel NN evaluation on
   bit-packed operands, but APPROXIMATE — binarization replaces the
   network with a surrogate. Delta: H031 is exact function-identity
   on arbitrary small-integer matrices, with the composition law
   and the proved linear-only boundary.
4. Context (occupied approximate/lossy genre): Weightless (Reagan
   et al., ICML 2018); structured-sparse ternary LUT coding (Boo &
   Sung 2017, arXiv:1707.03684 — citation corrected per the P-M2
   survey lane's first-hand check); structured-matrix survey
   (Kissel–Diepold 2023).

## Limitations and extensions

- Toy families only (entries ≤ 16, dims ≤ 8); no real-net claim. The
  storage law's ≥2 factor is entry-size-robust (derived above), so
  the refutation is expected to persist at real-net scale.
- Compute side is unclaimed here: one big multiplication is not
  compared against m·n small multiply-adds on any realistic cost
  model (big-integer multiply cost grows with P(W)'s bits; the probe
  counted byte-identity, not op optimality). A compute-cost claim
  needs its own op model — the P-E1 probe (queued) carries the
  declared word-op model requirement.
- Adaptive packing (per-instance b from measured M_act) and
  composition-aware base bounds (the fused bound's multiplicative
  slack, measured ≥ 4, never sharp) are open micro-questions —
  batch class, not units.

## Discharge and consumption

- Consumes the P-M1 probe of the 2026-11-22 user-idea delivery.
- F-G/user-idea strand: P-M1 leg CLOSED (composition law confirmed,
  storage leg refuted structurally); P-M2 survey in flight;
  P-E1 unblocked (its word-parallel readout can build on the
  verified packing machinery); P-E2/E3 queued; P-M3 deferred.
