# WP-P1 — SHARED-TEMPLATE / MEAN predictors — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane WP-P1 (attempt 3; attempts 1–2 died after the liveness note —
this file is the continuation's first milestone) of the 2026-11-22
broad-pivot wave (`oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md`;
the directive's "linear/bilinear maps per layer — the cheapest baseline
that could possibly work" and "predicting deviations from a shared
template" slots; the template family named in the wave-1 firing). All
results PROVISIONAL §18/§28 until the orchestrator adjudicates.

**Scoring is BINDINGLY the WP-H instrument** (`audits/wp-harness-protocol/`,
adjudicated ACCEPT): box **B = [−2,2]²**, overlay-vertex certified error
ε_cert (exact rational), per-layer empirical-entropy residual coding (ideal
arithmetic coding, model cost EXCLUDED — declared, conservative AGAINST
predictors), census tie rule q_b, corpus rebuilt via the frozen imported
`census.py` (loader discipline COPIED from WP-H: P1–P4 controls vs
`results/results-run3.json`). **Row zero = `audits/wp-harness-protocol/
results-wph.json`**, imported as frozen data, never recomputed for the bars.
Judging law: **H032 Corollary 1 per net** — both sides exact integers; wins
are meaningful only net of C(G), the ρ-field, and the amortization regime;
the anti-smuggling clause binds (a smuggled copy of w at ρ = 0 scores the
raw cost).

**Plain-language question (§30 rule 22):** three trainings of the same
task with the same architecture differ only in their random seed. If their
weights were variations on a SHARED form — the average of the other two
seeds, a pooled cell mean, or just each layer's average value — then a
decoder could be told one small template plus a residual instead of all
19–25 weights. **Do trained weights actually cluster around any such
shared or per-layer mean, enough that template + exact residual beats
plain entropy coding of the raw quantized weights at matched certified
error?** **Goal property: STORAGE; scale: the frozen exp-024 trained toy
corpus** (36 trained + 9 random controls; the honest fight per WP-H = the
functionally nonconstant trained nets, exact count re-derived here, §4).

## 1. The corpus and the ruler (inherited verbatim from WP-H)

- Rebuild via imported frozen `census.py` (importlib, never re-transcribed);
  loader-divergence controls P1–P4 (36/36 trained keys, 9/9 random, sizes,
  bitwise drift ≤ 1/16, bitwise final_mse) run BEFORE anything else; any
  mismatch = BLOCKER, run stops.
- ε_cert(W, W′) = sup_{x∈B}|f_W − f_W′|, B = [−2,2]², exact rational, by
  the WP-H overlay-vertex scan — **imported from WP-H's executor.py, never
  re-transcribed** (same `build_ipnet`, `eval_int`, `certified_error`,
  `q_b`, `entropy_accounting`, `rebuild_corpus`, `loader_controls`, `CEN`;
  the imported instrument re-passes the WP-H hand cases HC1 = 1, HC2 = 1/4,
  HC3 = 0 in the smoke battery).
- Trained weights are multiples of 1/256 (dyadic); random-control weights
  are k/(64·fan-in) — templates are q₈-quantized (below), so trained
  residuals sit on the 1/256 grid (identity at b = 8) while random residuals
  sit on mixed grids (no identity budget claimed there; random controls are
  context-only).
- Entropy coding convention (WP-H §1.3 verbatim): per-layer empirical
  entropy of the residual symbol stream (layer ℓ's W_ℓ residual rows
  row-major then b_ℓ residual), ideal arithmetic coding, float64 log₂
  (cost-model reals, declared), bytes = ceil(bits/8), model cost excluded.
- Certified-error value paths: exact integer/Fraction only; a float in a
  value path raises (RED-verified). All template arithmetic is exact
  Fraction; floats appear only in entropy log₂ costs and display rounding.

## 2. The predictor family (declared forms, cheapest-first; ALL self-costed)

Net = 6 tensors: W1 (h1×2), b1 (h1), W2 (h2×h1), b2 (h2), W3 (1×h2), b3
(scalar); #p = 3h1 + h1h2 + 2h2 + 1 ∈ {19, 20, 25}. Cell = (task, arch):
3 seeds. All templates are quantized to the 1/256 grid by the census tie
rule q₈ (declared; quantizing a template can only push the residual
further from 0, never closer — the bias direction is stated and
conservative). Residual r = w − template per entry.

- **T0 (zero — the null predictor, RED control):** template ≡ 0, C(G) = 0
  (corpus-format constant, cost 0 — same convention as row zero's excluded
  model cost, stated). Residual ≡ w: the pipeline MUST reproduce row zero
  EXACTLY (R-null).
- **TB (bias — per-layer mean only):** template_ℓ := q₈(mean over ALL of
  layer ℓ's weights and biases pooled: the h1·2 + h1 entries of (W1, b1),
  h1h2 + h2 of (W2, b2), h2 + 1 of (W3, b3)); every entry of layer ℓ is
  predicted by the same value m_ℓ. d = 3. Per-net predictor, **K = 1**.
- **TM (mean — leave-one-out shared template, the wave's primary form):**
  per cell, the template for seed k is the per-ENTRY mean of the other two
  seeds' rationalized weights, template := q₈(LOO mean). d = #p.
  **K rule declared per H032 L3: a LOO template is used by EXACTLY ONE net
  (its own predicted seed), so the seeds that share it number K = 1 — NO
  amortization; C(G) is charged in full per net.** (The naive hope that a
  cell's three LOO templates are one shared object is false by
  construction; recorded here so the accounting is never shopped.)
- **TP (pooled — the genuinely shared template, the K = 3 amortization
  case the L3 clause targets):** per cell, template := q₈(mean over ALL 3
  seeds, self included — a conveyed field like any two-part MDL codebook,
  anti-smuggling satisfied since a template equal to w itself would cost
  the raw price). d = #p, shared by **K = 3**: C_cell = 5 + #p·w_cell bits
  charged ONCE per cell, per-net share = C_cell/3 (exact rational bits,
  WP-T Mode 2 — same convention as WP-P3's S4).
- **TJ (joint-cell sibling anchor — the cheapest honest route, Mentzer
  pattern, H032 nearest-work 3):** the cell is described JOINTLY: seeds
  s0, s1 are conveyed EXACTLY by the row-zero b = 8 scheme (ent_bytes_b8
  each, paid by those nets), and seed **s2** (frozen rule) is predicted
  from template := q₈(mean(s0, s1)) — which the decoder COMPUTES from the
  conveyed anchors: marginal template field cost **0** (no field is free
  by silence — the anchor cost is visible in the cell total; the template
  is a deterministic function of priced data, and it is genuinely
  leave-one-out: it does not depend on s2). d = 0 conveyed; per-net charge
  for s2 = residual bytes only; cell total = ent_bytes_b8(s0) +
  ent_bytes_b8(s1) + charge(s2) (context). Since TJ's template is
  construction-identical to TM's s2-template, **TJ ≡ TM minus the template
  field on the predicted seed** (asserted, P-TJ); rotations (s0 or s1
  predicted) are context, charges read off TM's curves.

**Parameter field (self-cost, WP-T T3 idiom, same as WP-P3):** every
conveyed parameter (TB: 3; TM: #p per net; TP: #p per cell) is a signed
two's-complement integer k = param·256 at ONE common fixed width w per
charged scope; w := max|k|.bit_length() + 1, self-described by a 5-bit
header (w ∈ {1..32}); C(G) = 5 + d·w bits. Run-time assert |k| < 2^{w−1}
and w ≤ 32; violation = BLOCKER. Family-map and anchor-assignment
descriptions are corpus-format constants, cost 0 (stated).

## 3. Residual coding + byte totals (the exact description scheme)

- **Candidate at residual budget b:** W′_b := template + q_b(w − template)
  (q_b the census tie rule per residual entry). Sweep **b ∈ {0..8}** on
  trained nets (**b = 8 is the IDENTITY on the 1/256-grid residuals →
  ε_cert = 0 there**, control R-E0′); b ∈ {0..10} on random controls
  (context only, NO identity claimed); T0 additionally swept at
  b ∈ {9, 10} on trained nets for the R-null reproduction.
- **Residual coding at b:** per-layer empirical entropy of the integer
  symbols k = q_b(r)·2^b, streams grouped exactly like row zero; WP-H
  `entropy_accounting` verbatim.
- **Byte totals (never shopped; entropy variant registered, matching row
  zero's registered accounting):**
  - T0: total(b) = ent_bytes(b);
  - TB: total(b) = ceil((5 + 3w)/8) + ent_bytes(b);
  - TM: total(b) = ceil((5 + #p·w)/8) + ent_bytes(b);
  - TP: charge(b) = ceil((C_cell/3 + ent_bits(b))/8), C_cell = 5 + #p·w_cell;
  - TJ: charge(b) = ent_bytes(b) (predicted seed only).
  Raw-residual variant (b·#p in place of ent_bytes) reported as context —
  never the registered number.
- **Floor at matched certified error:** per net per family,
  **pred_bytes*(ε) := min{ total(b) : ε_cert(W, W′_b) ≤ ε }** (ε exact
  rational; None if no feasible b). Row zero per net: bytes*(ε) imported
  from results-wph.json. The comparison IS H032 Corollary 1 per net, both
  sides exact integers.

## 4. Population, constancy, and the honest fight

- A net is functionally constant on B iff ε_cert(W, Z_c) = 0 where c :=
  f_W(2, 2) and Z_c is the zero net with b3 = c (the adjudicated
  instrument applied to W alone — exact, assumption-free).
- **Pre-freeze verification (recorded in LIVENESS.md, 2026-11-22): the
  exact certified decomposition is 14 constant / 22 nonconstant — NOT the
  WP-H report's 15/21.** WP-H's own frozen JSON matches neither its prose
  (the curve-signature count is 13) nor the certified truth: fold has
  exactly 2 constant nets (a1-s1, a2-s1 — the only fold curves equal to
  the b3-rounding signature), and **bump-a0-s2 is constant BY
  CANCELLATION** (certified f ≡ 83/256 = b3 with ACTIVE hidden structure —
  quantization breaks the cancellation, so the bias-signature method
  misses it) while **fold-a1-s0 is nonconstant** (b3 = 63/64 but certified
  error vs the constant 0.4065).
- **C-const control (registered):** the run re-derives the certified
  classification; the per-task counts are cross-checked against WP-H's
  prose (bump 5, pwl3 4, fold 3, xor4 3) — the fold MISMATCH (2 ≠ 3) and
  the cancellation specimen are recorded as surprises, never silent; the
  EXACT classification governs the bars; N_nc reported at runtime
  (frozen expectation 22); the curve-signature classification (expected
  13) is reported as context. Bars use threshold ceil(N_nc/2) = 11 either
  way (21 or 22) — the threshold is insensitive to the discrepancy,
  stated so the discrepancy cannot move a verdict.
- Constant nets and random controls: templates fitted and reported as
  CONTEXT (no bars) — predictor lanes "get the constant nets for free"
  per WP-H; the honest fight is the nonconstant set. TJ's bar population
  is the nonconstant predicted-seed (s2) nets (frozen expectation 7:
  fold-a0-s2, fold-a1-s2, fold-a2-s2, pwl3-a0-s2, pwl3-a1-s2, pwl3-a2-s2,
  xor4-a0-s2, xor4-a1-s2 — minus none; re-derived at runtime).

## 5. Frozen bars (never shopped; all on the exact-nonconstant trained set)

Primary gate ε = 1/16 (the exp-024 drift gate); ε = 1/256 reported as
context for every bar. "Under row zero by ≥ 25%" is the exact integer test
**4·pred_bytes* ≤ 3·rowzero_bytes*** at the same gate. Nets with
rowzero_bytes* = None are excluded (count reported).

- **BAR-1 (family registers):** TB / TM / TP each registers iff ≥
  ceil(N_nc/2) (expected 11 of 22) nonconstant trained nets are under
  row zero by ≥ 25% at ε ≤ 1/16. T0 is the null control and cannot
  register by construction (it IS row zero; stated, not a finding). Both
  directions honest: few/zero hits = the kill record.
- **BAR-2 (any life at all):** TB / TM / TP: ≥ 1 nonconstant net with
  pred_bytes*(1/16) < rowzero_bytes*(1/16) strictly (any margin).
- **BAR-J (TJ, the free-template route):** on the nonconstant
  predicted-seed nets (expected 7): registers iff ≥ ceil(n_pred/2)
  (expected 4) have TJ charge ≤ 0.75·rowzero at ε ≤ 1/16; plus TJ-strict
  (≥ 1 net strictly under, any margin) reported.
- **Context (no pass/fail):** median ratio pred/rowzero at 1/16 per
  family; ε = 1/256 variants; residual ℓ∞ radii ‖w − template‖∞ (exact
  Fractions, the H032 ρ feed); the b = 8 collision ledger — residual
  distinct-symbol counts vs row zero's per layer (the ONLY identity-budget
  win mechanism is residual-symbol collision; the pre-freeze probe found
  0 created and ≥ 6 DESTROYED — entry-wise templates break row zero's
  duplicate-weight collisions, +1 byte each); the provable TB
  shift-invariance law (uniform per-layer shift preserves the multiplicity
  structure ⟹ TB ent_bytes(8) ≡ rowzero ent_bytes(8), registered as
  control P-TB); structural-kill share (nets where ceil(C(G)/8) ALONE ≥
  rowzero bytes*(1/16), WP-T clause L2 instantiated); the L3 instantiation
  for TP (K* = C_cell/(per-net gain − per-net side), gain measured);
  raw-residual variants; TJ rotations and cell totals; random-control
  curves.

## 6. Hand cases (fully computed here; the smoke battery's known answers)

Toy nets are [2,1,1,1] (#p = 7) or HC2-A ([2,1,1,1], relu(x₁): W1 =
[[1,0]], b1 = b2 = b3 = 0, W2 = W3 = [[1]]).

- **HC-T1 (TB construction + certified error, pencil):** on HC2-A: layer
  means m₁ = (1+0+0)/3 = 1/3 → q₈(1/3) = 85/256; m₂ = (1+0)/2 = 1/2;
  m₃ = 1/2. Residuals: layer 1 = [171/256, −85/256 | −85/256], layers
  2–3 = [1/2 | −1/2] each. At b = 1: q₁ = [1/2, −1/2 | −1/2] (since
  floor(470/256) = 1, floor(−42/256) = −1), q₁(±1/2) = ±1/2 exact →
  candidate W1 = [[213/256, −43/256]], b1 = −43/256, W2 = [[1]], b2 = 0,
  W3 = [[1]], b3 = 0 → f = relu((213x₁ − 43x₂ − 43)/256). Δf = relu(x₁) −
  f is affine on the overlay cells; the both-active cell gives
  43(x₁+x₂+1)/256, maximized at (2,2) (the crease region
  213x₁ < 43x₂+43 caps the one-active term at 43/71 < 215/256):
  **ε_cert = 215/256, argmax (2,2)**. At b = 8 residuals are exact →
  candidate = HC2-A → ε_cert = 0 (identity).
- **HC-T2 (TM/LOO construction, bias-only toy cell):** seeds = zero nets
  with b3 = 1/4, 1/2, 3/4. TM template for s2: q₈(3/8) = 3/8; residual
  b3 = 3/8 (all other residuals 0). At b = 2: q₂(3/8) = 1/2 → candidate
  b3 = 7/8 → **ε_cert = |3/4 − 7/8| = 1/8** (bias-only nets). Template
  field: k = 256·3/8 = 96 → w = 8 → C(G) = 5 + 7·8 = 61 bits (8 bytes).
  Residual entropy: layers have symbols [0,0,0], [0,0], [0, 2] → 2 bits
  → 1 byte. TM total = 9 bytes.
- **HC-T3 (TP pooled, K = 3):** same cell: template b3 = q₈(1/2) = 1/2;
  residuals −1/4, 0, 1/4. At b = 1: candidates 1/2, 1/2, 1 → ε = 1/4,
  0, 1/4 (s1's pooled mean is EXACT — the toy's only free win). C_cell:
  k = 128 → w = 9 → C_cell = 5 + 7·9 = 68 bits; s1 charge = ceil((68/3 +
  0)/8) = ceil(2.84) = **3 bytes**.
  **DATED PRE-RUN CORRECTION (2026-11-22, before any registered run; the
  wp-p2 pre-run-correction precedent): the first frozen draft of this
  line said "9 bytes" — an arithmetic slip (68/3 is BITS ≈ 2.84 BYTES;
  the /8 was applied twice). Every other frozen hand number re-derived
  and unchanged: HC-T1 215/256 (61-bit-scale fields: HC-T2's C(G) = 61
  bits = 8 bytes is correct since 61 is the BIT count before a single
  /8), HC-T2 ε = 1/8 and total 9 bytes, HC-T4 charge 1 byte, HC-T5
  entropy 0 both ways.**
- **HC-T4 (TJ accounting):** same cell: anchors s0, s1 conveyed exactly
  (ent_bytes_b8 each — hand: their exact streams are all-zero-layer
  symbols plus b3 symbol; the charge is row zero's, imported); s2 charge =
  residual bytes = 1 byte (HC-T2's stream at b = 2), ε = 1/8; template
  field 0 marginal bits.
- **HC-T5 (TB shift-invariance law):** layer with duplicate weights
  W = [[1/4, 1/4]], b = [1/4]: row-zero b = 8 symbols [64, 64, 64]
  (entropy 0); TB mean 1/4 → residual symbols [0, 0, 0] (entropy 0) —
  the uniform shift preserves multiplicities; registered as P-TB on all
  36 trained nets (TB ent_bytes(8) ≡ rowzero ent_bytes(8)).

## 7. RED controls + smoke battery (run BEFORE the registered run; any smoke FAIL = no registered run)

1. **R-null (the mandatory null):** T0 must reproduce row zero EXACTLY:
  per net (45), per b ∈ {0..10}: ent_bytes AND the ε_cert string
  identical to the imported results-wph.json. Any mismatch = smoke FAIL.
2. **Instrument re-verification:** imported `certified_error` reproduces
  HC1 = 1, HC2 = 1/4, HC3 = 0 exactly (WP-H §2).
3. **Hand cases:** HC-T1 (215/256 at b = 1, argmax (2,2); 0 at b = 8),
  HC-T2 (1/8; C(G) = 61 bits; total 9 bytes), HC-T3 (ε = 1/4, 0, 1/4;
  s1 charge 9 bytes), HC-T4 (charge 1 byte, ε 1/8), HC-T5 (entropy 0
  both ways) — exact equality.
4. **R-corrupt (corrupted template MUST change results):** on
  pwl3-a0-s0 (first nonconstant net in the frozen tag order
  pwl3→xor4→fold→bump, a0→a1→a2, s0→s1→s2; nonconstant ✓): corrupt the
  TM template post-quantization (+1/32 on W1[0][0], declared entry) →
  the residual symbol stream MUST differ from the honest one AND the
  certified-error curve MUST differ at ≥ 1 budget. MUST fire.
5. **R-float:** a float fed to the template/residual path, and a float in
  a certified-value path, each MUST raise (type guard).
6. **R-E0′:** ε_cert(W, W′_8) = 0 EXACTLY on all 36 trained × {TB, TM,
  TP, TJ} (identity budget), plus self-error ε_cert(W, W) = 0 on
  pwl3-a0-s0 and xor4-a2-s1.
7. **R-rt (round-trip):** for pwl3-a0-s0 and xor4-a2-s1 × all families:
  parameter field (k's + width) + residual symbol stream decode to w
  byte-identically at b = 8.
8. **P-TB:** TB ent_bytes(8) == rowzero ent_bytes(8) on 36/36 (the
  shift-invariance law; violation = smoke FAIL).
9. **P-TJ:** TJ's s2 template == TM's s2 template and TJ's per-b ent/ε
  curves == TM's (12/12 cells; construction identity; violation = smoke
  FAIL).
10. **M-eq (machinery equality, light re-insurance):** imported
    `eval_int` == `reps.net_eval` byte-equal on pwl3-a0-s0 × the full
    64×64 probe grid.
11. **C-const:** the certified classification (expected 14/22) re-derived;
    WP-H-prose cross-check records the fold mismatch + bump-a0-s2
    cancellation specimen as surprises (never silent); exact governs.
12. **Loader controls P1–P4** (imported, must pass).
13. **R-det (determinism):** the smoke battery AND the full registered
    computation each run TWICE in-process → byte-identical serialization
    (P7 idiom).

## 8. Self-prediction (honest, stated before the run)

The row-zero floor is symbol-count-limited (Σ_ℓ n_ℓ log₂ n_ℓ ≈ 55–85 bits
≈ 7–11 bytes/net at every useful gate), and the template family can only
win by (a) residual-symbol COLLISIONS at the identity budget (entry-wise
templates only; TB is provably collision-neutral) — pre-freeze probe: 0
created, ≥ 6 destroyed on the corpus; or (b) coarser-budget collision
concentration — but row zero already showed 0/21 nonconstant nets
feasible at b ≤ 2, and the probe shows feasibility starting at b = 6–7
where entropy has plateaued at the same bytes. Predictions:
- **ALL families FAIL BAR-1.** TB pays 5 + 3w ≈ 4–6 bytes of template
  before a residual that provably ties row zero at b = 8 → strictly worse
  at the identity, and coarser feasible budgets save ≤ 2 residual bytes
  (WP-H's own headroom) — never 25% net. TM at K = 1 pays a full #p·w
  field ≈ 26–45 bytes (w ≈ 11–14; LOO template entries reach corpus
  scale) → structurally dead even at zero residual (L2 clause). **TP is
  the L3 instantiation: C_cell/3 ≈ 71–118 bits ≈ 9–15 bytes/net against
  a ~7-byte floor — refuted at K = 3** (per-net gain ≈ 0 ⟹ K* unbounded;
  recorded with the measured gain), exactly the anticipated "L3 small-K
  amortization law refutes at K = 3". TJ drops the field entirely — its
  charge ties row zero's residual-for-residual at feasible budgets
  (pre-freeze probe: 6/12 predicted nets tie exactly at b = 8, 6 LOSE a
  byte to collision destruction; 0 win) → BAR-J predicted FAIL, TJ-strict
  predicted 0, with isolated coarser-budget wins recorded as genuine
  surprises if they appear (never smoothed).
- Cross-seed chaos is the mechanism (recorded as the lane's finding):
  LOO residual ℓ∞ radii EXCEED the raw weight scale on most cells
  (pre-freeze probe: e.g. pwl3-a1 radius 8.19 vs raw 2.97; xor4-a2
  23.28 vs 24.66) — differently-seeded trainings do NOT share a weight
  template at this scale; the seeds agree in FUNCTION space (WP-H's 15
  constant nets), not in weight space.
- If confirmed, the honest kill record per the directive §2 is: trained
  toy weights are entropy-compressible but carry NO shared-template
  signal — "predict the mean" loses to "code the symbols" at every
  matched certified error on this corpus, with H032's L1/L2/L3 clauses
  instantiated by measurement.

## 9. Executor, budget, outputs, commit order

One script `executor.py`, ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected: corpus rebuild ~14 s + ~4k certified scans ≈ 2–4 min wall;
smoke battery first; the registered run proceeds only if the battery
passes). Outputs: `results-wpp1.json` (per-net family curves, exact
Fraction ε strings, argmax vertices, C(G) bits, widths, radii, collision
ledger, bars, context blocks), `run-output-wpp1.txt` (verbatim), and
`report.md` (≤ 150 lines; per-net table vs row zero; verdicts per frozen
bars; surprises never silent; clock stamps verbatim from `date`). Lane
touches ONLY `audits/wp-p1-shared-template/`; targeted git add only;
nothing heavy (exp-045 owns the heavy slot); `research-lean` and other
lanes' dirs untouched. Commit order: LIVENESS (772184a, updated) → THIS
SKELETON → executor → run artifacts + report; push each milestone. If
blocked: commit what exists + report the precise blocker, never die
silently.

§29 novelty: no novelty claim is made for the predictor forms (mean/LOO
templates, per-layer means, sibling-anchored residuals are textbook /
two-part-MDL classics); the lane's contribution is the honest
certified-error-scored measurement against row zero with fully-priced
self-costs and the H032 amortization ledger; the novelty audit for any
promotion claim is the wp-novelty-scan lane's deliverable.
