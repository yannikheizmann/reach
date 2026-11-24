# P-M1 integer-packing probe — preregistration skeleton

- Lane: `audits/pm1-integer-packing-probe/` (BATCH probe; no λ numbers, no ledger files).
- Question (from `oversight/USER-IDEA-2026-11-22-bitboard-encoding.md` §P-M1 and
  `oversight/INGEST-2026-11-22-bitboard-encoding.md`): can a layer's integer matrix
  be stored as ONE big integer such that applying the layer is multiplying by another
  big integer — exactly, no cross-talk between output channels — and does that
  encoding ever save bytes?
- Status: PROVISIONAL §18/§28. The orchestrator's hand sketch in the INGEST is
  re-derived from scratch below and NEVER trusted; where my derivation disagrees
  with the sketch, the derivation and a RED control decide.
- Adjudication: the orchestrator adjudicates; this file freezes the bars before any run.

## 1. Definitions and notation

All objects are exact integers (Python `int`, unbounded). Indices are 0-based.
For W ∈ ℤ^{m×n}: rows i ∈ {0..m−1}, columns j ∈ {0..n−1}. W̄ := max_ij |W_ij|;
x̄ := max_j |x_j|. Base b ≥ 2, slot width K ≥ 1, input offset N ≥ 0 are integers.

- Matrix packing: `P(W) := Σ_{i=0}^{m−1} Σ_{j=0}^{n−1} W_ij · b^{iK+j}`.
- Input packing: `X := Σ_{j=0}^{n−1} x_j · b^{N−j}`.
- Direct reference: `y_i = Σ_j W_ij x_j` (plain integer matrix–vector product).

## 2. Lemma 1 (packing lemma: one multiplication, exact isolated readout)

**Claim.** Let W ∈ ℤ^{m×n}, x ∈ ℤ^n with m, n ≥ 1, and choose integers b, K, N with

- (C-N) N ≥ n − 1,
- (C-K) K ≥ n,
- (C-b) b ≥ 2nW̄x̄ + 1.

Set M := nW̄x̄ and Z := P(W)·X. Then the outputs y_i = Σ_j W_ij x_j are exactly
recoverable from Z by ONE big-integer multiplication followed by ONE addition of a
precomputable constant and m digit reads:

  y_i = ( ⌊(Z + Bal)/b^{iK+N}⌋ mod b ) − M,
  Bal := M · Σ_{e=e_min}^{e_max} b^e, e_min := N−(n−1), e_max := (m−1)K+N+(n−1).

**Proof.** Expand the product and group by exponent:

  Z = Σ_{e} c_e b^e,  c_e = Σ_{(i,j,j'): iK+j+N−j' = e} W_ij x_{j'}.

*Step 1 (exponent range).* j ∈ {0..n−1}, j' ∈ {0..n−1}, i ∈ {0..m−1}, so
e = iK+N+(j−j') ∈ [N−(n−1), (m−1)K+N+(n−1)] = [e_min, e_max]. (C-N) makes e_min ≥ 0,
so X and Z are honest nonnegative-exponent integers.

*Step 2 (pair count bound: T(e) ≤ n).* For fixed i and e, the contributing pairs
(j, j') satisfy j−j' = δ_i(e) := e − (iK+N), and #{(j,j'): j−j'=δ} = n−|δ| when
|δ| ≤ n−1, else 0. So the triple count T(e) = Σ_i (n−|δ_i(e)|)^+.
The δ_i(e) form an arithmetic progression in i with common difference −K. Suppose
rows i < i' both contribute: |δ_i| ≤ n−1 and |δ_{i'}| ≤ n−1, so (i'−i)K ≤ 2(n−1) < 2K
(using K ≥ n > n−1), hence i'−i < 2, i.e. i' = i+1. So AT MOST TWO adjacent rows
contribute to any exponent. One row gives T(e) ≤ n (triangle peak). Two adjacent rows
i, i+1 give T(e) = (n−|δ|) + (n−|δ−K|) with δ := δ_i(e). Both terms positive forces
δ ∈ [K−(n−1), n−1] (from |δ−K| ≤ n−1), which is nonempty only if K ≤ 2n−2; on that
interval δ ≥ K−n+1 ≥ 1 ≥ 0 and δ ≤ n−1 < K, so |δ| = δ and |δ−K| = K−δ, whence
T(e) = 2n − K ≤ n (using K ≥ n). In all cases **T(e) ≤ n**, so **|c_e| ≤ W̄x̄·T(e) ≤ M**
for every e. ∎ (pair count)

*Step 3 (output-digit isolation).* The exponent e = iK+N arises from (i', j, j') with
j−j' = (i−i')K. For i' = i this forces j = j', contributing exactly W_ij x_j; for
i' ≠ i it forces |j−j'| = |i−i'|K ≥ K ≥ n, impossible since |j−j'| ≤ n−1. Hence
c_{iK+N} = Σ_j W_ij x_j = y_i. ∎

*Step 4 (balanced digit readout).* Bal ≥ 0 and Z + Bal = Σ_{e=e_min}^{e_max}
(c_e + M) b^e with 0 ≤ c_e + M ≤ 2M ≤ b−1 (by C-b). Each "digit" c_e+M lies in
[0, b−1], so by uniqueness of the base-b expansion of a nonnegative integer, digit e
of Z+Bal is exactly c_e+M for e ∈ [e_min, e_max] (and 0 below e_min). Digit read at
e = iK+N gives c_{iK+N}+M = y_i+M, so y_i = digit − M. ∎

*Uniformity (family form).* The bound M = nW̄x̄ only enters through W̄ ≤ W̄_fam and
x̄ ≤ x̄_fam, so one triple (b, K, N) with b ≥ 2nW̄_fam x̄_fam + 1, K ≥ n, N = n−1
serves EVERY instance of a family. This is the registered parameter policy.

**Sharpness (both constants are tight, tested by RED controls).**
- K = n−1 FAILS: with m ≥ 2, W = [[1,2],[3,4]], x = [5,6], n = 2, K = 1, N = 1,
  the cross term (i=0, j=1, j'=0) has j−j' = 1 = K and lands exactly on row 1's
  output digit: c_{N+1} = y_1 + W_{0,1}x_0 = 39+10 = 49 ≠ 39. No b can save this.
- b = 2nW̄x̄ FAILS: W = all-3s (2×2), x = [3,3], n = 2 → M = 18, b = 36. Then
  y_0 = 18 = M and also c_2 = 18 = M (cross coefficient), so digits c_e+M = 36 = b
  at e = 1 and e = 2 carry into row 1's output digit at e = 3 and corrupt it.
  b = 2M+1 = 37 passes on the very same instance (digits ≤ 36 = b−1). So the
  universal bound b ≥ 2nW̄x̄+1 is exact.

**Relation to the INGEST sketch.** My derivation gives **K ≥ n** where the sketch
said K ≥ n+1: the sketch's condition is valid but slack by one; K ≥ n is the sharp
threshold (RED control 2 fires at K = n−1 and the registered run uses K = n).
The sketch's "b > 2·max slot content" matches C-b exactly, with the closed-form
max slot content M = nW̄x̄. The sketch's P(W) and X definitions are confirmed
verbatim. The sketch is otherwise CORRECT; nothing in it fails, it is just not
tight in K.

## 3. Lemma 2 (composition: linear layers compose exactly under the encoding)

Two layers: W₁ ∈ ℤ^{m₁×n₁}, W₂ ∈ ℤ^{m₂×m₁}, y = W₂(W₁x).

**(a) Fused path (matrix-product packing).** W := W₂W₁ ∈ ℤ^{m₂×n₁} has integer
entries with |W_ik| = |Σ_k W₂_ik W₁_kj| ≤ m₁W̄₁W̄₂ =: W̄_comp. Applying Lemma 1 with
K = n₁, N = n₁−1, b ≥ 2n₁W̄_comp x̄ + 1 to the composite matrix W yields
y = Wx = W₂W₁x — byte-identical to direct arithmetic, by Lemma 1 plus exact
associativity of integer matrix multiplication. The composite of two packable
layers is packable; the encoding is closed under composition of linear layers.

**(b) Sequential path (extract, repack, apply).** Layer 1 applied packed extracts
y⁽¹⁾ = W₁x exactly (Lemma 1). Repack X₂ = Σ_j y⁽¹⁾_j b^{N₂−j}, N₂ = m₁−1, and apply
layer 2 packed with K₂ = m₁ and b₂ ≥ 2m₁W̄₂ȳ+1 where ȳ = max|y⁽¹⁾| ≤ n₁W̄₁x̄
(proved: |y⁽¹⁾_j| = |Σ W₁_jk x_k| ≤ n₁W̄₁x̄). Lemma 1 gives W₂y⁽¹⁾ = W₂W₁x. Exact.

**(c) P is NOT multiplicative (the encoding lives at the apply-op level, not the
object level).** P(W₂W₁) ≠ P(W₂)·P(W₁) in general. Witness: m = n = 2, W₁ = W₂ = I,
b = 5, K = 2, N = 1 (all conditions hold): P(I) = 1 + 5³ = 126, but
P(I)·P(I) = 15876 ≠ 126 = P(I·I). So composition is NOT "multiply the packings";
it is "pack the composite" or "apply in sequence" — both exact.

## 4. Lemma 3 (ReLU obstruction: precisely what breaks)

**Claim.** Fix W, b, K, N and the Lemma-1 machinery. There is NO operation of the
form T(x) = window(R·(P(W)·X(x))) — one extra big-integer multiplication by a
constant R (depending only on W, b, K, N) followed by a fixed digit-window read —
that equals the packed ReLU output pack(ReLU(Wx)) on any family F that is closed
under the witness below and satisfies the Lemma-1 bounds.

**Proof.** Under the no-overflow condition on R·Z (the same currency as Lemma 1),
the window value of R·Z(x) is Σ_{e∈window} c'_e(x)·b^{e−lo} where c'_e(x) =
Σ_j r_{e,j} x_j is ℤ-linear in x with uniformly bounded values — i.e. T is a fixed
ℤ-affine function of x (the constant term comes from R·Bal). But x ↦ pack(ReLU(Wx))
is not affine on F: take W = [[1],[−1]] (m = 2, n = 1, K = 1, N = 0, b = 3) and
F ∋ x ∈ {−1, 0, 1}: f(x) = ReLU(x)·b^0 + ReLU(−x)·b^{K+N}. Then f(1)+f(−1) = 1+b
= 4 ≠ 0 = 2f(0), violating affinity (hence also additivity). No such (R, window)
exists. ∎

**What breaks and what survives.** The per-channel sign test needs per-channel
information: ReLU under the packing requires UNPACKING — m digit reads, m small-int
sign tests, and a repack — an O(m) exact path (verified end-to-end in the run), but
never a single-word op. After repacking, the next LINEAR layer applies packed as
before (Lemma 2b); the obstruction is local to the nonlinearity. The exact
composition law of this encoding is LINEAR-ONLY.

## 5. Declared byte accounting (FROZEN, never shopped)

- **Packed side:** `packed_bits := bit_length(P(W)) + 1` (the +1 is the sign bit;
  P(W) may be negative). `packed_bytes := ceil(packed_bits/8) + 32` (32 bytes of
  metadata: b, K, N, m, n, family bounds).
- **Matrix side:** `matrix_bytes := 16·m·n + 64` (16 bytes per entry — 8 for the
  int64 value + 8 declared slot overhead — plus 64 bytes of shape/metadata
  overhead).
- The REGISTERED bar below compares the packed BIT-LENGTH against matrix BYTES
  exactly as the frozen bar text states; the byte/byte comparison is also reported
  as secondary. Both stated, never shopped.

## 6. Frozen both-way bars

- **Bar A — EXACT-COMPOSITION (registers iff 100%).** On ALL preregistered
  instances — single-layer AND two-layer, both the fused and the sequential packed
  paths — the extracted outputs are byte-identical (canonical serialization
  equality of the integer tuple) to direct integer matrix arithmetic. If this
  holds, the composition law registers.
- **Bar B — NO-COMPRESSION (registers iff ≥ 80%).** The packed bit-length
  (packed_bits) is ≥ matrix_bytes on ≥ 80% of single-layer instances. If this
  holds, "packing is compute-side only, never storage" registers.
- Both may fire; both may fail; the honest middle is allowed.
- **Falsifiers:** (F1) any output mismatch (carry leak) on an instance whose
  parameters satisfy the lemma's conditions; (F2) any lemma bound failing on an
  instance where it is claimed to hold (K, N, b conditions violated by the
  measured data); (F3) any claim beyond the proved bounds (e.g. asserting
  compression, multiplicativity of P, or packed ReLU).

## 7. Instance preregistration (frozen before any run)

- Families (entry ranges): `pm3` = {−3..3}, `pm16` = {−16..16}, `bin` = {0,1},
  `tern` = {−1,0,1}. Inputs x drawn from the SAME family as W.
- Single-layer: all (m, n) ∈ {2..8}² — 49 pairs × 4 families = **196 instances**.
- Two-layer: all (m₁, n₁, m₂) ∈ {2, 4, 6, 8}³ — 64 triples × 4 families =
  **256 instances**. Total 452 ≥ 200.
- Synthetic generation: pinned LCG, state' = (1103515245·state + 12345) mod 2³¹,
  entry = lo + (state' mod (hi−lo+1)). Seeds (frozen): W-seed =
  20261122 + 100000·family_id + instance_index; x-seed = 777000000 + same offset.
- Parameter policy (from Lemma 1): K = n (the SHARP bound — deliberately at the
  edge), N = n−1, b = 2nW̄_fam x̄_fam + 1 (family bound, uniform per family).
  Two-layer fused: K = n₁, N = n₁−1, b = 2n₁·(m₁W̄₁W̄₂)·x̄_fam + 1. Sequential:
  per-layer bounds with ȳ_fam = n₁W̄₁x̄_fam.
- Measured per instance (never shopped): actual max slot coefficient
  M_act = max_e |c_e|; measured minimal base 2·M_act+1; packed_bits; matrix_bytes;
  byte-identity verdicts; ratio packed_bits/matrix_bytes (and byte/byte ratio).

## 8. RED controls (one per falsifier class) and smoke battery

Run BEFORE the registered run, in the SAME process; the registered run proceeds
only if all smoke checks behave as preregistered:

1. **Hand case (known answer, computed in §9 below):** W = [[1,2],[−1,0]],
   x = [3,−1] must extract to y = [1, −3].
2. **RED-F1 (carry leak):** all-3s W (2×2), x = [3,3], K = 2, N = 1, b = 2M = 36
   (one below the bound) MUST produce a mismatch; the same instance at b = 37 MUST
   pass. (Sharpness of C-b.)
3. **RED-F2 (K bound fails):** W = [[1,2],[3,4]], x = [5,6], K = n−1 = 1 MUST
   produce a mismatch (cross term on row 1's output digit); K = 2 on the same
   instance MUST pass. (Sharpness of C-K.)
4. **RED-F3 (claims beyond bounds):** the harness must REJECT parameters violating
   C-N/C-K/C-b for registered runs (exception raised); P-multiplicativity and
   packed-ReLU single-word claims are demoed false by the §3c and §4 witnesses.
5. **Determinism:** the full battery re-run in-process must be bit-identical.
6. **Production write end-to-end:** results JSON serialized to the registered path
   must re-parse and equal the in-memory record.

## 9. Hand case, fully computed (the smoke battery's known answer)

W = [[1,2],[−1,0]], x = [3,−1]: m = n = 2, W̄ = 2, x̄ = 3 → K = 2, N = 1,
b = 2·2·2·3+1 = 25, M = 12.

- P(W) = 1·b⁰ + 2·b¹ − 1·b² = 1 + 50 − 625 = −574. X = 3·b − 1 = 74.
- Z = P(W)·X = −42476 = −3b³ + 7b² + 1·b − 1 → coefficients
  c₀..c₄ = [−1, 1, 7, −3, 0] (e_min = 0, e_max = 4).
- c_{iK+N}: c₁ = 1 = y₀ ✓ (direct y₀ = 1·3+2·(−1) = 1); c₃ = −3 = y₁ ✓ (direct −3).
- Bal = 12·(b⁵−1)/(b−1) = 4882812; Z+Bal = 4840336; base-25 digits of Z+Bal at
  e_min..e_max are [11, 13, 19, 9, 12] = c_e+M ✓; readout y₀ = 13−12 = 1,
  y₁ = 9−12 = −3. ✓

## 10. Predictions (honest both ways, stated before the run)

- **Bar A:** predicted PASS (100% byte-identity) — the lemma is proved; the run is
  a verification that the implementation matches the proof, and a hunt for
  boundary effects the proof might have missed.
- **Bar B:** predicted FAIL (does not register). Arithmetic prediction from §5:
  on toy families packed_bits ≈ ((m−1)K+n)·log₂b ≈ 8–13 bits/entry, versus
  matrix_bytes ≈ 16·(bytes/entry)+64 — the packed form is SMALLER than the declared
  16-bytes-per-entry matrix accounting on essentially all toy instances. The
  INGEST's prior ("size-neutral-to-larger") appears to hold only against
  bound-AWARE matrix storage (log₂(2W̄+1) bits/entry), against which the carry
  headroom factor log₂(2nW̄x̄+1)/log₂(2W̄+1) ≈ 2.4–4.1× makes packing LOSE. Both
  comparisons will be reported; the registered bar adjudicates on the frozen text.
- **Surprises expected:** the K ≥ n sharpening (vs the sketch's n+1), and the
  direction reversal of the storage question under the two accountings.

## 11. Cost and reporting policy

Registered run: ONE process (`executor.py`), nice 19, ≤ 5 CPU-min (expected:
seconds). Report ≤ 120 lines, clock stamps verbatim from `date`. All surprises
recorded, never silent. Artifacts: `executor.py`, `results-pm1.json`,
`report.md`, this skeleton. Commit order: skeleton (this file) FIRST, then
executor, then run artifacts.
