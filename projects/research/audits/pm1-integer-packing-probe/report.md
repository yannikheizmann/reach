# P-M1 integer-packing probe — report

- Lane: `audits/pm1-integer-packing-probe/`. PROVISIONAL §18/§28; the orchestrator
  adjudicates. Prereg: `skeleton.md` (committed and pushed before the run; bars
  frozen there). Executor: `executor.py` (committed before the run). Raw data:
  `results-pm1.json`.
- Clock stamps (verbatim from `date`): start `Sun Nov 22 12:26:48 CET 2026`,
  end `Sun Nov 22 12:26:48 CET 2026`. One process, nice 19, wall 0.1 s.

## Verdicts per frozen bars

- **Bar A — EXACT-COMPOSITION: REGISTERS.** Byte-identity of packed vs direct
  matrix arithmetic on ALL preregistered instances: 196/196 single-layer,
  256/256 two-layer (both fused matrix-product packing AND sequential
  extract–repack paths), 0 lemma-bound violations, byte-identity rate 1.000
  (452/452). The composition law registers: linear layers compose exactly under
  the encoding.
- **Bar B — NO-COMPRESSION: DOES NOT REGISTER.** packed_bits ≥ matrix_bytes on
  0/196 single-layer instances (0.0% < 80%). Under the frozen declared accounting
  (16 bytes/entry + 64), the packed form is SMALLER than the matrix on every toy
  instance. "Packing is compute-side only, never storage" does NOT register
  against that accounting; see the fair-accounting reversal below.

## What was proved (from scratch, in skeleton.md §2–§4)

- **Lemma 1.** With P(W) = Σ W_ij b^{iK+j}, X = Σ x_j b^{N−j}: one multiplication
  Z = P(W)·X, one addition of the precomputable constant Bal = M·Σ_b^e
  (M = nW̄x̄), and m digit reads recover y_i = Σ_j W_ij x_j exactly, provided
  N ≥ n−1, **K ≥ n** (proved via the pair-count bound T(e) ≤ n), and
  **b ≥ 2nW̄x̄+1** (balanced digit readout). Both constants are SHARP: RED
  controls fire at K = n−1 and at b = 2nW̄x̄; 5/196 random instances hit the
  base bound exactly (slack 0, ternary family, n ∈ {2,3,4}).
- **Lemma 2.** Composition: the fused path (pack W₂W₁, one multiply) and the
  sequential path (extract, repack, apply) are both byte-identical to direct
  arithmetic; P is NOT multiplicative (witness P(I)² = 15876 ≠ 126 = P(I)).
- **Lemma 3.** ReLU obstruction: no single-multiply-plus-window op computes
  pack(ReLU(Wx)) (affinity violated: witness f(1)+f(−1) = 4 ≠ 0 = 2f(0));
  ReLU requires unpacking (m digit reads + sign tests + repack) — verified
  exact end-to-end through a second linear layer. Composition law is linear-only.

## Headline numbers

- Byte-identity rate: **1.000 (452/452)**; determinism bit-identical on full
  regeneration; smoke battery PASS (hand case, RED controls F1/F2/F3, production
  write round-trip).
- Packed bits / matrix bytes: **0.047–0.699** (packed_bytes/matrix_bytes:
  0.059–0.289) across 196 single-layer instances — packing smaller everywhere
  under the declared accounting.
- Proved base bound (single-layer): b = 2nW̄_fam x̄_fam+1 ∈ [5, 4097] used;
  measured per-instance minimal base 2·M_act+1 ∈ [1, 1661]; slack 0–3176
  (0 on 5 instances → bound sharp in practice, not just by construction).
  Two-layer fused: b ∈ [9, 524289], measured min ∈ [1, 45679], slack 4–502754
  (never 0: the composite bound m₁W̄₁W̄₂ has multiplicative slack on random
  instances).
- Fair-accounting reversal (secondary, stated not shopped): against
  bound-AWARE matrix storage (log₂(2W̄+1) bits/entry), packing costs
  2.33× (pm16), 2.48× (bin), 2.51× (pm3), 2.51× (tern) more bits per entry —
  the carry headroom is pure padding, matching the INGEST prior direction only
  under this accounting.

## Surprises (recorded, not silent)

1. **The INGEST prior direction reverses under its own declared accounting.**
   "Size-neutral-to-larger" holds against fair bound-aware storage (~2.3–2.5×
   larger), but against the frozen 16-bytes-per-entry accounting the packed
   integer is 1.4–21× SMALLER than the matrix bytes on all 196 instances. The
   storage question is accounting-dependent; neither "compression" nor
   "no-compression" is unconditionally true. Bar B's frozen text adjudicated
   the declared accounting and did not fire.
2. **K ≥ n suffices; the INGEST sketch's K ≥ n+1 was slack by one.** Proved
   (T(e) ≤ n needs only K ≥ n), RED-verified at K = n−1, and the registered run
   used K = n on all 452 instances with zero cross-talk.
3. **The base bound is exactly sharp on random instances** (5 instances with
   zero slack), not merely on the constructed all-max instance; and it is
   never sharp for the fused two-layer family bound (multiplicative slack).
4. **Minor reporting artifact:** on 4 degenerate instances (M_act = 0) the
   per-instance formula 2·M_act+1 = 1 drops below the global assumption b ≥ 2;
   the honest per-instance minimum is max(2, 2·M_act+1). No effect on any bar.

## Falsifiers checked

- Carry leak (F1): fired only when deliberately provoked (b = 36 < 37); zero
  unintended mismatches.
- Bound failures (F2): 0 violations across all 452 instances (monitored as
  b_used ≥ 2·M_act+1); harness rejects violating parameters (RED-F3 verified).
- Claims beyond proved bounds (F3): P-multiplicativity and packed-ReLU
  single-word ops demoed false by the preregistered witnesses; no claim in
  this report goes beyond the proved lemmas.

## Cost and artifacts

- ≤ 5 CPU-min budget: used ~0.1 s wall, one process, nice 19. Report: this file
  (≤ 120 lines). Lane touches only `audits/pm1-integer-packing-probe/`.
- Commit chain: skeleton (prereg) → executor → results + this report.
