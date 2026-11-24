# WP-P2 — position-indexed LINEAR/BILINEAR predictors — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane WP-P2 of the 2026-11-22 broad-pivot wave
(`oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md`; the "linear/bilinear
maps per layer" + simplest "hypernetwork g(layer, position)" family slot).
PROVISIONAL §18/§28 until the orchestrator adjudicates.

**Scoring is BINDINGLY the WP-H instrument** (`audits/wp-harness-protocol/`
skeleton + report, adjudicated ACCEPT): box **B = [−2,2]²**, overlay-vertex
certified error ε_cert (exact rational), per-layer empirical-entropy residual
coding (ideal arithmetic coding, model cost EXCLUDED — declared, conservative
AGAINST predictors), census tie rule q_b, corpus rebuilt via the frozen
imported `census.py` (loader discipline COPIED: P1–P4 controls vs
`results/results-run3.json`). **Row zero = `audits/wp-harness-protocol/
results-wph.json`** (per-net `bytes_star_*`, `ent_bytes_b8`, per-b curves),
imported as frozen data, never recomputed for the bars. Self-cost accounting
follows the WP-T ledger discipline (`audits/wp-theory-desclen/skeleton.md`):
**the predictor's OWN parameters are data — priced in the same units; per-net
predictors get NO amortization (K = 1)**; WP-T's L3/K=1 law (Corollary 3,
clause L2) predicts this family LOSES unless the parameter count is tiny vs
the radius gain — stated honestly as the self-prediction in §7.

**Plain-language question (§30 rule 22):** a trained net's weights sit in a
fixed position grid (layer ℓ, row i, column j). If the value at each position
were a simple FUNCTION of the position — a line α·i + β·j + γ, or a rank-1
bilinear u_i·v_j — then a decoder could be told ~13–21 numbers per net
instead of all ~19–25 weights, and only the leftover residual would need
coding. **Do trained weights actually obey any position-indexed law, enough
that predictor-parameters + exact residual beats plain entropy coding of the
raw quantized weights at matched certified error?** **Goal property: STORAGE;
scale: the frozen exp-024 trained toy corpus** (36 trained + 9 random
controls; the honest fight per WP-H = the **exact-nonconstant trained nets**
(WP-H's post-hoc count: 21; re-derived exactly here, §5 C-const)).

## 1. The corpus and the ruler (inherited verbatim from WP-H)

- Rebuild via imported frozen `census.py` (importlib, never re-transcribed);
  loader-divergence controls P1–P4 (36/36 trained keys, 9/9 random, sizes,
  bitwise drift ≤ 1/16, bitwise final_mse) run BEFORE anything else; any
  mismatch = BLOCKER, run stops.
- Trained weights are multiples of 1/256 (dyadic); random-control weights are
  k/(64·fan-in).
- ε_cert(W, W′) = sup_{x∈B}|f_W − f_W′|, B = [−2,2]², exact rational, by the
  WP-H overlay-vertex scan — **imported from WP-H's executor.py, never
  re-transcribed** (same `build_ipnet`, `certified_error`, `q_b`,
  `quantize_layers`, `entropy_accounting`, `rebuild_corpus`,
  `loader_controls`).
- Entropy coding convention (WP-H §1.3 verbatim): per-layer empirical entropy
  of the integer symbols of a stream, ideal arithmetic coding, float64 log₂
  (cost-model reals, declared), bytes = ceil(bits/8), model cost excluded.
- Certified-error value paths: exact integer/Fraction only; a float in a
  value path raises (RED-verified).

## 2. The predictor families (declared forms, cheapest-first; ALL self-costed)

Every parameter of the net belongs to one of 6 tensors: W1 (h1×2), b1 (h1),
W2 (h2×h1), b2 (h2), W3 (1×h2), b3 (scalar). Positions are 0-indexed
(i = row, j = col; for a 1-D tensor the position is (i, 0)).

- **g-lin (layer-local position-linear; ~3 params/tensor):** every tensor is
  predicted by
  - 2-D tensor T[i][j] ≈ α·i + β·j + γ  (3 params),
  - 1-D tensor T[i] ≈ α·i + γ           (2 params),
  - b3 ≈ γ                              (1 param).
  Exact rational least squares (normal equations solved in Fractions;
  positions are small integers so the designs are full-rank for all three
  archs — asserted). Parameter count **d = 13 per net, all archs**.
- **g-bil (rank-1 bilinear):** 2-D tensors T[i][j] ≈ u[i]·v[j] fitted by
  EXACT alternating least squares (ALS): init v = (1,…,1); u_i =
  Σ_j T[i][j]v_j / Σ_j v_j²; v_j = Σ_i T[i][j]u_i / Σ_i u_i²; iterate to
  EXACT objective fixpoint or 30 iterations (frozen cap). Gauge-fix the
  scale indeterminacy by s := max_i|u_i|: u′ = u/s, v′ = v·s (u′ = 0 kept if
  u ≡ 0). 1-D tensors (b1, b2) take the family's degenerate 1-D form u[i]·1 —
  a FREE VECTOR (honest note: this MEMORIZES the bias; the self-cost below
  prices it and the comparison will show the price — declared, not hidden).
  W3 (1×h2) is rank-1 = 1·v (gauge u = 1) — also free (h2 params). b3 free
  scalar. Parameter count: W1 (h1+2) + b1 (h1) + W2 (h1+h2) + b2 (h2) +
  W3 (h2) + b3 (1) = **3h1 + 3h2 + 3 per net**.

  > **Correction 2026-11-22, pre-run (recorded, not smoothed):** the first
  > draft of this count wrote "2h1 + 3h2 + 3 (16/15/17)" — an arithmetic
  > slip (W1 contributes h1+2 and W2 contributes h1+h2, so h1 appears three
  > times). Correct: d_bil = 3(h1+h2)+3 → **18 / 18 / 21** for
  > a0/a1/a2 ([2,2,3,1]/[2,3,2,1]/[2,4,2,1]). The declared FORMS are
  > unchanged; no run had happened when this was fixed.
- **g-shared (the ONLY amortizable variant, K rule declared):** the g-bil
  parameters are shared per **(task, arch) cell** across the 3 seeds
  (K = 3): joint exact ALS minimizing Σ_{k=1..3} Σ_{ij} (T_k[i][j] −
  u_i v_j)² (closed-form ALS steps as above with the 3-seed sums), same
  gauge, same caps; 1-D tensors = the cell MEAN vector (joint-LS shared free
  vector = the mean), b3 = cell mean. Per-cell one-time cost C(G) is
  amortized: registered per-net charge = C(G)/3 + own residual (one ceiling
  at the end, WP-T Cor-2 style); cell-level totals also reported (context).
  g-lin and g-bil are per-net: **K = 1, NO amortization** (WP-T ledger;
  the family map description is a corpus-format constant, cost 0 — same
  convention as row zero's excluded model cost, stated).

## 3. Fit coding + residual coding (the exact description scheme)

- **Parameter quantization (the fit must be coded in bytes):** every fitted
  parameter is quantized to the 1/256 grid by the census tie rule
  (floor(256·v + 1/2)/256, ties toward +∞). The predictor ĝ is the EXACT
  function of the QUANTIZED parameters: g-lin entries α̂·i + β̂·j + γ̂
  (already on the 1/256 grid); g-bil entries q_8(û_i · v̂_j) — products of
  two 1/256-grid params are on the 1/65536 grid and are rounded ONCE to the
  1/256 grid by the same tie rule (declared: the prediction is a grid net).
  Hence **residual r = w − ĝ is an integer multiple of 1/256 on trained
  nets** (on random controls, of 1/768 = lcm(256, 192); declared).
- **Parameter field (self-cost, WP-T T3 idiom):** per net (per cell for
  g-shared) all parameters are conveyed as signed two's-complement integers
  k = param·256 at ONE common fixed width w: a 5-bit header field carries
  w ∈ {1..32} (self-describing format, priced; run-time assert: every
  |k| < 2^{w−1}, an out-of-range parameter is a BLOCKER). **C(G) = 5 + d·w
  bits** per net (per cell for g-shared). No parameter is ever free by
  silence (anti-smuggling, WP-T §3 field 1).
- **Residual stream and budgets:** candidate at residual budget b:
  **W′_b := ĝ + q_b(w − ĝ)** (q_b the census tie rule on each residual).
  b sweeps {0..8} on trained nets (b = 8 is the IDENTITY on the 1/256-grid
  residuals → the description is EXACT there: W′_8 = w, ε_cert = 0 —
  control E0′) and {0..10} on random controls (identity at b = 10, since
  their residuals sit on the 1/768 grid; context only). Residual coding
  cost at b: per-layer empirical entropy of the integer symbols
  k = q_b(r)·2^b (WP-H `entropy_accounting` verbatim, applied to the
  residual tensors), ent_bytes(b) = ceil(bits/8).
- **Byte total (never shopped):** total_bytes(b) = ceil(C(G)/8) +
  ent_bytes(b). Both-way context reported alongside: raw residual variant
  (b·#p bits + C(G)/8) — the registered number is the entropy variant,
  matching row zero's registered accounting. The decoder reconstructs
  w exactly at b = 8 (trained): ĝ from the parameter field, residual from
  the stream — exactness is machine-verified (round-trip control R-rt).
- **Floor at matched certified error:** per net per family,
  **pred_bytes*(ε) := min{ total_bytes(b) : ε_cert(W, W′_b) ≤ ε,
  b in sweep }** (ε exact rational; b = identity always feasible). Row zero
  per net: bytes*(ε) imported from results-wph.json. The comparison IS
  WP-T Corollary 1 instantiated per net.

## 4. Population, constancy, and the honest fight

- Bars are evaluated on the **exact-nonconstant trained nets**: a net is
  functionally constant on B iff max f_W − min f_W = 0 over its OWN
  arrangement vertices + box corners (exact integer evaluation; the
  vertex-sufficiency theorem applied to f_W alone). Expected 21
  (WP-H: 15 constant; bump 5, pwl3 4, fold 3, xor4 3).
- **C-const control:** my exact classification is cross-checked against
  WP-H's post-hoc 15/21 decomposition. MISMATCH = recorded surprise
  (never silent); the EXACT classification governs the bars; the report
  flags the discrepancy prominently and investigates before adjudication.
- Constant nets and random controls: fitted and reported as CONTEXT (no
  bars); predictor lanes "get the constant nets for free" per WP-H —
  the honest fight is the nonconstant set.

## 5. Frozen bars (never shopped; all on the exact-nonconstant trained set)

Primary gate ε = 1/16 (the exp-024 drift gate); ε = 1/256 reported as
context for every bar. "Under row zero by ≥25%" is the exact integer test
**pred_bytes*·4 ≤ 3·rowzero_bytes*** at the same gate.

- **BAR-1 (family registers):** a per-net family (g-lin, g-bil) REGISTERS
  iff ≥ 11 of the nonconstant trained nets (expected 21; half, rounded up)
  are under row zero by ≥25% at ε ≤ 1/16. Both directions honest: few/zero
  hits = the kill record.
- **BAR-2 (any life at all):** a family registers iff ≥ 1 nonconstant net
  has pred_bytes*(1/16) < rowzero_bytes*(1/16) strictly (any margin).
- **BAR-S (g-shared, K = 3):** registers iff ≥ 11 nonconstant nets have
  amortized share ceil((C(G)/3 + res_ent_bits_k)/8) ≤ 0.75·rowzero at
  ε ≤ 1/16 (min over feasible b of the share). Cell-level totals (context,
  no bar): Σ_k share vs Σ_k row zero.
- **Context (no pass/fail):** median ratio pred/rowzero at 1/16 per family;
  the K=1 structural decomposition — nets where C(G) ALONE (d·w bits) ≥
  rowzero bytes* (dead even at zero residual, WP-T clause L2 instantiated);
  per-family residual-symbol distinct counts vs row zero's (does the
  predictor even dent the symbol-count-limited floor?); weight-space
  residual ℓ∞ radii ‖w − ĝ‖∞ per family (WP-T ρ feed).

## 6. RED controls + smoke battery (run BEFORE the registered run; any smoke FAIL = no registered run)

1. **R-Tnull (the mandatory null):** the trivial predictor g ≡ 0 (zero
   parameters, C(G) = 0) must reproduce row zero EXACTLY: per net, per b in
   the sweep, ent_bytes and ε_cert string-identical to the imported
   results-wph.json (this validates the whole residual pipeline —
   quantization, entropy, certified error — against the frozen harness).
   Any mismatch = smoke FAIL.
2. **R-fit-lin (hand-frozen known answer):** g-lin on T = [[1/2, 1],
   [3/2, 2]] must fit exactly (α,β,γ) = (1, 1/2, 1/2), quantize exactly,
   ĝ = T, residual ≡ 0.
3. **R-fit-bil (hand-frozen known answer):** g-bil (ALS + gauge) on
   T = [[1/2, 1], [1, 2]] must reach objective 0 at the exact fixpoint
   u = (1/2, 1), v = (1, 2) (dyadic, quantizes exactly, residual ≡ 0).
4. **R-fit-shared:** g-shared on two declared toy nets with identical
   tensors [[1/2, 1], [1, 2]] → shared fit residual 0 on both; shared 1-D
   cell-mean on b1-tensors (1/4, 1/2) and (3/4, 1/2) → mean (1/2, 1/2),
   residuals (−1/4, 0) and (1/4, 0) exactly.
5. **R-corrupt-fit:** on the declared corpus net xor4-a2-s0, corrupt the
   g-lin fit (add 1/256 to the quantized γ of the b3 output-bias group
   post-fit): the residual symbol stream MUST differ from the honest one
   AND the certified-error curve MUST differ at ≥ 1 budget. MUST fire.
   > **Correction 2026-11-22, pre-run (recorded, not smoothed):** the
   > first draft corrupted "the quantized α of W1" on this net — and the
   > smoke battery proved that control UNFIREABLE: xor4-a2-s0 is one of
   > the 15 functionally CONSTANT nets (verified here exactly: f ≡
   > 125/256, the xor4 box-mean), and its W1 rows 1–3 (every row α
   > touches) are functionally DEAD on the box — zeroing their weights
   *and biases entirely leaves ε_cert = 0, and ε(honest candidate,
   > corrupted candidate) = 0 at every budget. A corruption of dead
   > parameters is functionally invisible by construction. Re-targeted
   > to the output-bias group γ(b3), which is live on EVERY net (on a
   > constant net it is the only live parameter; HC2's lesson: the
   > instrument always sees the output bias): honest ε = 0 at every
   > budget (residual exact and zero), corrupted ε = 1/256 at every
   > b ≤ 7 (candidate bias shifts to 126/256 while all quantized
   > residuals of −1/256 round to 0). No run had happened when this was
   > fixed; the dead-structure of xor4-a2-s0 is recorded as data.
6. **R-float:** a float weight fed to the fit path, and a float in a
   certified-value path, each MUST raise (type guard).
7. **R-E0′:** ε_cert(W, W′_identity) = 0 EXACTLY on all 36 TRAINED nets ×
   all families at the identity budget b = 8 (residuals sit on the 1/256
   grid → W′_8 = w exactly), plus self-error ε_cert(W, W) = 0 on a
   declared net (instrument reuse).
   > **Correction 2026-11-22, pre-run (recorded, not smoothed):** the first
   > draft demanded ε = 0 at "b = 10" on random controls too — impossible
   > as written: random weights are k/(64·fan-in), NOT dyadic, so q_b is
   > never an exact identity on them (WP-H skeleton §1.3 says the same).
   > For random controls there is NO identity budget; their exactness
   > control IS R-Tnull (per-b reproduction of row zero), and per-family
   > ε at b = 10 is reported as data. No run had happened when this was
   > fixed.
8. **R-rt (round-trip):** for a declared net × each family, decode(encode)
   reproduces the weight tensor byte-identically at the identity budget
   (params + residual reconstruct w exactly).
9. **R-determinism:** the full registered computation run TWICE
   in-process → byte-identical serialization (P7 idiom).
10. Loader controls P1–P4 (imported, must pass) and C-const (§4).

## 7. Self-prediction (honest, stated before the run)

WP-T's K=1 law predicts ALL families FAIL BAR-1 and BAR-2 on the
nonconstant set: the flat row-zero floor is ~55–85 bits (~7–11 bytes), while
g-lin alone costs ≥ 13·w bits (w ≈ 10–12 at corpus weight scales) ≈ 16–20
bytes BEFORE any residual — dead even at zero residual (L2). g-bil is worse
per net (more params, and it memorizes the biases at fixed width, which the
residual route would entropy-code more cheaply — the declared handicap is
visible in the numbers). g-shared at K = 3 cuts C(G) to ~1/3 but still pays
~5–8 bytes of parameters against a ~7-byte floor, and the shared factors
must fit 3 differently-seeded trainings at once (seeds differ → residuals
grow). The interesting registered quantities are therefore the DECOMPOSITION
(structural-kill share, residual-radius and residual-entropy collapse vs row
zero) — if trained toy weights carry NO position-indexed signal, that is
the honest kill record the directive asks for (predictable-entropy but not
semantically-predictable). Any family registering BAR-1 would be a genuine
surprise, reported never smoothed.

## 8. Executor, budget, outputs, commit order

One script `executor.py`, ONE process, `nice -n 19`, ≤ 10 CPU-min (expected:
corpus rebuild ~14 s + fits (trivial exact arithmetic) + ~1.4k certified
scans ≈ 2–4 min). Smoke battery first; the registered run proceeds only if
the battery passes. Outputs: `results-wpp2.json` (per-net family curves,
exact Fraction ε strings, argmax vertices, C(G) bits, bars, cell totals),
`report.md` (≤ 150 lines, per-net table vs row zero, verdicts per frozen
bars, surprises never silent, clock stamps verbatim from `date`), run log
`run-output-wpp2.txt` (verbatim). Lane touches ONLY
`audits/wp-p2-position-linear/`; targeted git add only; nothing heavy
(exp-045 owns the heavy slot); `research-lean` and other lanes' dirs
untouched. Commit order: LIVENESS (done, 9847c25) → THIS SKELETON →
executor → run artifacts; push each milestone. If blocked: commit + report
the precise blocker, never die silently.

§29 novelty: no novelty claim is made for the predictor forms (position
linear/rank-1 fits are textbook); the lane's contribution is the honest
certified-error-scored measurement against row zero; the novelty audit for
any promotion claim is the wp-novelty-scan lane's deliverable.
