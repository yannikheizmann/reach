# WP-P3 — LOW-RANK / FACTORIZED implicit-weight-function predictors — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane WP-P3 (attempt 2; attempt 1 died after the liveness note —
this file is the continuation's first milestone) of the 2026-11-22
broad-pivot wave (`oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md`;
the "hypernetwork g(layer, position) in factorized/low-rank form" slot
plus the directive's per-channel factorization example). PROVISIONAL
§18/§28 until the orchestrator adjudicates.

**Scoring is BINDINGLY the WP-H instrument** (`audits/wp-harness-protocol/`,
adjudicated ACCEPT): box **B = [−2,2]²**, overlay-vertex certified error
ε_cert (exact rational), per-layer empirical-entropy residual coding
(ideal arithmetic coding, model cost EXCLUDED — declared, conservative
AGAINST predictors), census tie rule q_b, corpus rebuilt via the frozen
imported `census.py` (loader discipline COPIED from WP-H: P1–P4 controls
vs `results/results-run3.json`). **Row zero = `audits/wp-harness-protocol/
results-wph.json`** (per-net `bytes_star_*`, `ent_bytes_b8`, per-b curves),
imported as frozen data, never recomputed for the bars. Self-cost
accounting follows the WP-T ledger discipline
(`audits/wp-theory-desclen/skeleton.md`): **the predictor's OWN
parameters are data — priced in bytes at fixed width; per-net predictors
get NO amortization (K = 1)**; WP-T clause L2 predicts this family LOSES
outright at n = 19–25 — the honest self-prediction is §7.

**Plain-language question (§30 rule 22):** a trained net's weight matrix
has rows and columns; if the entries were a LOW-RANK object — every column
of a layer proportional to one shared template vector (per-channel
factorization), the whole matrix a product of two thin factors, or the
layer-2 weights a linear function of the layer-1 weights they read from
(smoothness across depth) — then a decoder could be told ~15–33 numbers
per net instead of all 19–25 weights, plus only a residual. **Do trained
weights actually have any such low-rank / cross-layer structure, enough
that factor-parameters + exact residual beats plain entropy coding of the
raw quantized weights at matched certified error?** **Goal property:
STORAGE; scale: the frozen exp-024 trained toy corpus** (36 trained + 9
random controls; the honest fight per WP-H = the exact-nonconstant
trained nets, expected 21, re-derived exactly here, §4 C-const).

## 1. The corpus and the ruler (inherited verbatim from WP-H)

- Rebuild via imported frozen `census.py` (importlib, never
  re-transcribed); loader-divergence controls P1–P4 (36/36 trained keys,
  9/9 random, sizes, bitwise drift ≤ 1/16, bitwise final_mse) run BEFORE
  anything else; any mismatch = BLOCKER, run stops.
- Trained weights are multiples of 1/256 (dyadic); random-control weights
  are k/(64·fan-in) — residuals on random nets sit on the 1/768 grid and
  **no budget is an identity there** (declared; random controls are
  context-only, §4).
- ε_cert(W, W′) = sup_{x∈B}|f_W − f_W′|, B = [−2,2]², exact rational, by
  the WP-H overlay-vertex scan — **imported from WP-H's executor.py,
  never re-transcribed** (same `build_ipnet`, `eval_int`,
  `certified_error`, `q_b`, `quantize_layers`, `entropy_accounting`,
  `rebuild_corpus`, `loader_controls`, `CEN`).
- Entropy coding convention (WP-H §1.3 verbatim): per-layer empirical
  entropy of a symbol stream (layer ℓ's W_ℓ residual rows row-major then
  b_ℓ), ideal arithmetic coding, float64 log₂ (cost-model reals,
  declared), bytes = ceil(bits/8), model cost excluded.
- Certified-error value paths: exact integer/Fraction only; a float in a
  value path raises (RED-verified). Fits are PURE Fraction arithmetic
  (no numpy in any fit or value path; the float64 SVD of §2.1 is a
  context-only real, declared, never near a certified or byte quantity).

## 2. The predictor families (declared forms, cheapest-first; ALL self-costed)

Net = 6 tensors: W1 (h1×2), b1 (h1), W2 (h2×h1), b2 (h2), W3 (1×h2),
b3 (scalar). A tensor OUTSIDE a family's factorized form is **free**:
conveyed as its own parameters (never free by silence; anti-smuggling,
WP-T §3 field 1 — the price is visible in the numbers, WP-P2's honest
handicap note applies verbatim).

- **S3 (chan — per-channel factorization, the directive's example, the
  cheapest):** all of a layer's channels — INCLUDING its bias column —
  are proportional to one per-unit template: **[W1|b1] ≈ u₁·c₁ᵀ** (an h1×3
  matrix, columns = channels), **[W2|b2] ≈ u₂·c₂ᵀ** (h2×(h1+1)). [W3|b3]
  is free (its one row makes the form pure overhead: h2+1 params).
  d = 15/15/17 (a0/a1/a2). Fit: exact-Fraction ALS (§2.4), frozen init
  c₀ = (1,…,1).
- **S1 (svd1 — rank-1 per 2-D tensor):** W1 ≈ u·vᵀ, W2 ≈ u·vᵀ (rank-1 =
  per-channel WITHOUT the bias column); b1, b2, W3, b3 free.
  d = 18/18/21. Fit: exact-Fraction ALS, frozen init v₀ = (1,…,1).
- **X (xlayer — cross-layer, the smoothness-across-depth conjecture):**
  **W2[j][i] ≈ a_j·W1[i][0] + b_j·W1[i][1] + c_j** — the weight with
  which layer-2 unit j READS layer-1 unit i is an affine function of
  unit i's incoming weights (its W1 row): the hypernetwork
  g(layer, position) with the conveyed layer-1 weights as inputs.
  W1, b1, b2, W3, b3 free (W1 is conveyed anyway — the decoder needs it
  before predicting W2; ĝ_W2 is computed from the QUANTIZED conveyed W1,
  decoder-side). d = 22/19/21 (3h2 for the W2 map). Fit: per-j exact
  least squares on the design (W1[i][0], W1[i][1], 1), i = 1..h1 —
  normal equations in Fractions; if the 3×3 system is singular/underdetermined
  (e.g. h1 = 2), the frozen rule is the exact Moore–Penrose minimum-norm
  solution (Gaussian elimination in Fractions, deterministic). Exact
  LS = provably optimal for this form (per-j ordinary least squares).
- **S2 (svd2 — rank-2 per 2-D tensor):** W1, W2 factored at rank ≤ 2.
  **On this corpus S2 is structurally VACUOUS and that is the honest
  record, stated before the run:** every 2-D corpus tensor has
  min-dim ≤ 2 (W1: h1×2; W2: h2×h1 with h2 ≤ 3), hence rank ≤ 2, hence
  the BEST rank-2 Frobenius fit is the tensor ITSELF (Eckart–Young at
  r ≥ rank, objective 0). The registered fit is therefore the EXACT
  optimal one, constructed by Gaussian elimination in Fractions (basis =
  leftmost-pivot columns; free variables 0; frozen), and its parameters
  (2(m+n) worst case) EXCEED the raw entry count (mn) — S2 memorizes at
  a loss, the L2 law instantiated maximally. Run anyway: it is the
  declared identity-class data point and exercises the pivot accounting.
  Because the conveyed factorization is data-dependent, the decoder must
  be told the rank/pivot pattern per tensor: a **4-bit pivot-pattern
  field per 2-D tensor** (r′ ∈ {0,1,2} + pivot columns; C(2,0..2) = 4
  patterns for W1, ≤ 11 for W2 — both ≤ 16; priced, 8 bits total).
  b1, b2, W3, b3 free. d = 27/28/33 (+ 8 pivot bits).
- **S4 (shared — the ONLY amortizable variant, K rule declared):** per
  (task, arch) cell across the 3 seeds (**K = 3**), the per-channel
  template is SHARED and only the channel scalars are per-seed:
  [W1|b1]_k ≈ u₁·c₁,kᵀ, [W2|b2]_k ≈ u₂·c₂,kᵀ with u₁, u₂ shared across
  the cell; [W3|b3]_k free per seed. Joint exact-ALS: given u,
  c_{k,j} = Σᵢ T_k[i,j]uᵢ / Σᵢuᵢ²; given c's, uᵢ = Σ_k Σ_j c_{k,j}
  T_k[i,j] / Σ_k Σ_j c²_{k,j}; frozen init u₀ = (1,…,1) (c-update
  first), fixpoint/30-iteration cap, zero-guards as §2.4. One-time cell
  cost C_cell = 5 + (h1+h2)·w (the two shared templates + the width
  header, charged ONCE per cell and amortized /3, WP-T Mode 2);
  per-seed d = 10/10/11 (c₁: 3, c₂: h1+1, [W3|b3]: h2+1).

### 2.1 Fit optimality, honestly labeled per family

- S1/S3/S4 (rank-1 ALS): **heuristic, not proven optimal.** The global
  best rank-1 fit is the top singular pair (Eckart–Young), generally
  IRRATIONAL — not exactly conveyable; exact-Fraction ALS is the
  registered stand-in. Context reported (never a bar): per tensor, the
  exact ALS objective vs the float64 SVD's Eckart–Young bound
  Σ_{k≥2}σ_k² (cost-model reals). Declared frozen-ALS pathology: with
  init (1,…,1), ALS can stall at the ZERO saddle when all row sums
  vanish (e.g. T = [[1,−1]]); on the zero-guard the fit is the zero
  matrix with conveyed u ≡ 0, v ≡ (1,…,1) (canonical). No restart
  shopping — the frozen init is binding.
- S2: **optimal by construction** (§2, the vacuity note).
- X: **optimal per row** (ordinary least squares, exact).

### 2.2 Frozen ALS conventions (S1, S3, S4)

One iteration = u-update then v-update (S4: c-update then u-update).
Objective obj_t = ‖T − u_t v_tᵀ‖²_F, exact Fraction. Stop when
obj_t == obj_{t−1} (exact equality) or t = 30 (frozen cap). Zero-guards:
a zero denominator (v ≡ 0 or u ≡ 0) stops the fit at the zero matrix
(canonical conveyed params as above). **Gauge (frozen, applied at the
END, before quantization; same rule every net — never shopped):**
s := max_i |u_i| (if u ≢ 0); conveyed u′ := u/s, v′ := v·s (u′ = 0 kept
if u ≡ 0). All arithmetic exact; determinism machine-verified (R-det).

### 2.3 Parameter counts (max d per arch; S2's actual d is r′-dependent)

| family | a0 [2,2,3,1] | a1 [2,3,2,1] | a2 [2,4,2,1] | K |
|---|---|---|---|---|
| S3 chan | 15 | 15 | 17 | 1 |
| S1 svd1 | 18 | 18 | 21 | 1 |
| X xlayer | 22 | 19 | 21 | 1 |
| S2 svd2 | 27 (+8b pivots) | 28 (+8b) | 33 (+8b) | 1 |
| S4 shared: cell d_u / per-seed d | 5 / 10 | 5 / 10 | 6 / 11 | 3 |

## 3. Fit coding + residual coding (the exact description scheme)

- **Parameter quantization:** every fitted parameter is quantized to the
  1/256 grid by the census tie rule (floor(256·v + 1/2)/256, ties toward
  +∞). The predictor ĝ is the EXACT function of the QUANTIZED
  parameters (decoder-side). Products/affine sums of 1/256-grid params
  land on finer grids and are rounded **ONCE** to the 1/256 grid by the
  same tie rule: ĝ[i,j] := q₈(Σ_k Û[i,k]·V̂[k,j]) (S2, ≤ 2 terms),
  q₈(û_i·v̂_j) (S1), q₈(û_i·ĉ_j) (S3, S4 per seed),
  q₈(â_j·ŵ1[i][0] + b̂_j·ŵ1[i][1] + ĉ_j) (X, ŵ1 = conveyed W1).
  Hence **residual r = w − ĝ is a multiple of 1/256 on trained nets**
  (1/768 on random controls; declared).
- **Parameter field (self-cost, WP-T T3 idiom):** all parameters of the
  charged scope (per net; per cell + per seed for S4) are conveyed as
  signed two's-complement integers k = param·256 at ONE common fixed
  width w: a 5-bit header carries w ∈ {1..32} (self-describing, priced).
  **C(G) = 5 + d·w bits** per net (S2 adds the two 4-bit pivot fields;
  S4: C_cell = 5 + d_u·w one-time per cell, C_seed = d_seed·w per net).
  Run-time assert: every |k| < 2^{w−1} and w ≤ 32; violation = BLOCKER.
  Family-map description = corpus-format constant, cost 0 (same
  convention as row zero's excluded model cost, stated).
- **Candidate at residual budget b:** **W′_b := ĝ + q_b(w − ĝ)** (q_b
  the census tie rule on each residual). Sweep b ∈ {0..8} on trained
  nets (**b = 8 is the IDENTITY on the 1/256-grid residuals → the
  description is EXACT there: W′_8 = w, ε_cert = 0**, control R-E0′)
  and b ∈ {0..10} on random controls (context only; NO identity budget
  exists there — the 1/768 residual grid does not divide 1/1024; ε_cert
  is still exact at every b).
- **Residual coding at b:** per-layer empirical entropy of the integer
  symbols k = q_b(r)·2^b over the residual tensors grouped exactly like
  row zero (per layer: W_ℓ residual rows row-major, then b_ℓ residual),
  WP-H `entropy_accounting` verbatim; ent_bytes(b) = ceil(bits/8).
- **Byte total (never shopped):** per-net families:
  total_bytes(b) = ceil(C(G)/8) + ent_bytes(b). S4 registered per-net
  charge = ceil((C_cell/3 + C_seed + ent_bits(b))/8) (WP-T Mode 2,
  K = 3; cell-level totals also reported as context). Raw-residual
  variant (b·#p + C(G)) reported as context — the registered number is
  the entropy variant, matching row zero's registered accounting.
- **Floor at matched certified error:** per net per family,
  **pred_bytes*(ε) := min{ total_bytes(b) : ε_cert(W, W′_b) ≤ ε,
  b in sweep }** (ε exact rational; the identity budget is always
  feasible on trained nets). Row zero per net: bytes*(ε) imported from
  results-wph.json. The comparison IS WP-T Corollary 1 per net.
  Round-trip control R-rt: params + residual reconstruct w byte-identically at b = 8.

## 4. Population, constancy, and the honest fight

- Bars are evaluated on the **exact-nonconstant trained nets**. A net is
  functionally constant on B iff f_W takes the SAME exact value at all
  vertices of its OWN arrangement ∩ box (own crease lines + box edges;
  the WP-H vertex-sufficiency theorem applied to f_W alone: f affine on
  cells, all-cell-vertices-equal ⟹ f constant; exact integer eval).
  Expected 15 constant / 21 nonconstant (WP-H: bump 5, pwl3 4, fold 3,
  xor4 3).
- **C-const control:** my exact classification is cross-checked against
  WP-H's 15/21 decomposition (total AND per-task counts). MISMATCH =
  recorded surprise (never silent); the EXACT classification governs
  the bars; N_nc reported; bar threshold = ceil(N_nc/2) recomputed
  (frozen expectation: 11 of 21).
- Constant nets and random controls: fitted and reported as CONTEXT (no
  bars) — predictor lanes "get the constant nets for free" per WP-H; the
  honest fight is the nonconstant set.

## 5. Frozen bars (never shopped; all on the exact-nonconstant trained set)

Primary gate ε = 1/16 (the exp-024 drift gate); ε = 1/256 reported as
context for every bar. "Under row zero by ≥25%" is the exact integer
test **pred_bytes*·4 ≤ 3·rowzero_bytes*** at the same gate.

- **BAR-1 (family registers):** a per-net family (S1, S2, S3, X)
  REGISTERS iff ≥ ceil(N_nc/2) (expected 11/21) nonconstant trained nets
  are under row zero by ≥25% at ε ≤ 1/16. Both directions honest:
  few/zero hits = the kill record.
- **BAR-2 (any life at all):** a family registers iff ≥ 1 nonconstant
  net has pred_bytes*(1/16) < rowzero_bytes*(1/16) strictly (any margin).
- **BAR-S (S4, K = 3):** registers iff ≥ ceil(N_nc/2) nonconstant nets
  have amortized per-net charge (§3) ≤ 0.75·rowzero at ε ≤ 1/16 (min
  over feasible b of the charge). Cell totals (context, no bar).
- **Context (no pass/fail):** median ratio pred/rowzero at 1/16 per
  family; the K=1 structural decomposition — nets where C(G) ALONE
  (5 + d·w bits) ≥ rowzero bytes* (dead even at zero residual, WP-T
  clause L2 instantiated); residual ℓ∞ radii ‖w − ĝ‖∞ per family (exact
  Fractions; the WP-T ρ feed); residual distinct-symbol counts vs row
  zero's (does any factorization dent the symbol-count-limited floor?);
  S1's ALS-vs-Eckart–Young objective gaps (§2.1); ε = 1/256 variants;
  random-control curves; S4 cell totals.

## 6. RED controls + smoke battery (run BEFORE the registered run; any smoke FAIL = no registered run)

1. **R-null (the mandatory null — the lane's pipeline must reproduce row
   zero):** the trivial predictor g ≡ 0 (zero parameters, C(G) = 0)
   must reproduce row zero EXACTLY: per net, per b in the sweep,
   ent_bytes AND the ε_cert string identical to the imported
   results-wph.json (validates residual quantization, entropy, and the
   certified-error instrument against the frozen harness). Any
   mismatch = smoke FAIL.
2. **R-full (rank-full ≡ identity):** the full-rank factorization
   (U := tensor, V := identity — exact by construction) must give
   residual ≡ 0 and **ε_cert(W, W′_b) = 0 EXACTLY at every b** on all
   45 nets (the fit path reproduces the net; the instrument sees the
   identity). Any nonzero = smoke FAIL.
3. **H1 (rank-1 ALS hand case):** T = [[1/2, 1], [1, 2]], init
   v₀ = (1,1) → EXACT fixpoint after 2 iterations u = (3/4, 3/2),
   v = (2/3, 4/3), objective 0; gauge s = 3/2 → conveyed
   (u′, v′) = ((1/2, 1), (1, 2)); residual ≡ 0.
4. **H2 (per-channel with bias):** [W|b] = [[1/4, 1/2, 1/8],
   [1/2, 1, 1/4]], init c₀ = (1,1,1) → exact fixpoint u = (7/48, 7/24),
   c = (12/7, 24/7, 6/7), objective 0; gauge s = 7/24 → conveyed
   (u′, c′) = ((1/2, 1), (1/2, 1, 1/4)); residual ≡ 0.
5. **H3 (cross-layer, exercising the min-norm path):** net [2,2,1,1],
   W1 = [[1,0],[2,0]], b1 = (0,0), W2 = [[1,2]], b2 = (0), W3 = [[1]],
   b3 = 0: per-row LS is underdetermined (h1 = 2) → frozen min-norm
   solution (a,b,c) = (1, 0, 0), predicted W2 = [[1,2]] = actual,
   residual ≡ 0.
6. **H4 (shared cell, 2-seed toy stand-in for the K = 3 rule):** T_1 =
   [[1,3],[2,6]], T_2 = [[1/2,1],[1,2]], init u₀ = (1,1) → exact
   fixpoint u = (2/3, 4/3), c_1 = (3/2, 9/2), c_2 = (3/4, 3/2),
   objective 0 on both seeds; gauge s = 4/3 → conveyed
   (u′, c′_1, c′_2) = ((1/2, 1), (2, 6), (1, 2)); residuals ≡ 0.
7. **R-corrupt (corrupted fit MUST change results):** on the FIRST
   exact-nonconstant net in the frozen tag order (pwl3→xor4→fold→bump,
   a0→a1→a2, s0→s1→s2; the chosen tag recorded in results): corrupt the
   S3 fit post-fit (+1/32 on one declared quantized u₁ entry) → the
   residual symbol stream MUST differ from the honest one AND the
   certified-error curve MUST differ at ≥ 1 budget. MUST fire.
8. **R-float:** a float fed to the fit path, and a float in a
   certified-value path, each MUST raise (type guard).
9. **R-E0′:** ε_cert(W, W′_8) = 0 EXACTLY on all 36 trained × all 5
   families (identity budget), plus self-error ε_cert(W, W) = 0 on the
   R-corrupt net and xor4-a2-s0 (instrument reuse; the imported
   instrument also re-passes WP-H hand cases HC1 = 1, HC2 = 1/4,
   HC3 = 0 exactly).
10. **R-rt (round-trip):** for the R-corrupt net and xor4-a2-s0 × all
    families: params + residual stream decode to w byte-identically at
    b = 8.
11. **M-eq (machinery equality, light re-insurance for the imported
    integer path):** eval_int == `reps.net_eval` byte-equal on the
    R-corrupt net × the full 64×64 probe grid.
12. **R-det (determinism):** the smoke battery AND the full registered
    computation each run TWICE in-process → byte-identical
    serialization (P7 idiom).
13. Loader controls P1–P4 (imported, must pass) and C-const (§4).

## 7. Self-prediction (honest, stated before the run)

WP-T's K=1 law (clause L2, Corollary 3) predicts ALL families FAIL
BAR-1 and BAR-2 on the nonconstant set, and the L2 dimension law
refutes at exactly this corpus's n = 19–25: the flat row-zero floor is
~55–85 bits (~7–11 bytes/net); even the cheapest family S3 pays
5 + 15w bits at w ≈ 10–12 (u normalized to |u| ≤ 1 by the gauge but c
scalars reach corpus scale) ≈ 19–24 bytes BEFORE any residual — dead
even at zero residual. S1/X/S2 are strictly worse per net (S2 vacuous
by construction, §2). S4 amortizes the templates to ~2–3 bytes but still
pays ~10–11 per-seed scalars + [W3|b3] + residual against a ~7-byte
floor, and the shared template must fit 3 differently-seeded trainings
at once (seeds differ → residuals grow). The registered deliverable is
therefore the DECOMPOSITION: structural-kill share, residual-radius and
residual-entropy collapse vs row zero, the ALS-vs-optimum gaps, and the
per-channel vs plain-rank-1 comparison (does folding the bias into the
factorization help or hurt?). If trained toy weights carry NO low-rank
or cross-layer signal, that is the honest kill record the directive
asks for (entropy-compressible but not semantically predictable). Any
BAR-1/BAR-2 hit is a genuine surprise, reported never smoothed.

## 8. Executor, budget, outputs, commit order

One script `executor.py`, ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected: corpus rebuild ~14 s + exact fits (trivial Fractions) +
~2.1k certified scans ≈ 2–4 min). Smoke battery first; the registered
run proceeds only if the battery passes. Outputs: `results-wpp3.json`
(per-net family curves, exact Fraction ε strings, argmax vertices, C(G)
bits, widths w, bars, cell totals, context blocks),
`run-output-wpp3.txt` (verbatim), `report.md` (≤ 150 lines; per-net
table vs row zero; verdicts per frozen bars; surprises never silent;
clock stamps verbatim from `date`). Lane touches ONLY
`audits/wp-p3-lowrank/`; targeted git add only; nothing heavy (exp-045
owns the heavy slot); `research-lean` and other lanes' dirs untouched.
Commit order: LIVENESS (done, b9cb5f3) → THIS SKELETON → executor →
run artifacts; push each milestone. If blocked: commit what exists +
report the precise blocker, never die silently.

§29 novelty: no novelty claim is made for the predictor forms (rank
approximation, per-channel factorization, cross-layer regression are
textbook); the lane's contribution is the honest certified-error-scored
measurement against row zero with fully-priced self-costs; the novelty
audit for any promotion claim is the wp-novelty-scan lane's deliverable.
