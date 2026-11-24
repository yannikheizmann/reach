# WP-P4 — VAE-LATENT predictors (learned latent code + decode + exact residual) — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane WP-P4 of the 2026-11-22 broad-pivot wave
(`oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md`; the
directive's "VAE/latent autoencoder (SANE/D2NWG-style) — the
field's default" predictor slot). All results PROVISIONAL §18/§28
until the orchestrator adjudicates.

**Scoring is BINDINGLY the WP-H instrument** (`audits/
wp-harness-protocol/`, adjudicated ACCEPT), imported never
re-transcribed: box **B = [−2,2]²**, overlay-vertex certified error
ε_cert (exact rational), per-layer empirical-entropy residual coding
(ideal arithmetic coding, model cost EXCLUDED — declared,
conservative AGAINST predictors), census tie rule q_b, corpus
rebuilt via the frozen imported `census.py` (loader discipline
COPIED from WP-H's executor.py: P1–P4 controls vs
`results/results-run3.json`). **Row zero =
`audits/wp-harness-protocol/results-wph.json`**, imported as frozen
data, never recomputed for the bars. Judging law: **H032 Corollary 1
per net** — both sides exact integers; wins meaningful only net of
C(G), the latent field, and the declared K; the anti-smuggling
clause binds (a decoder that memorizes its own nets pays the full
field price — that clause is the entire point of this lane's
accounting, see §2).

**Plain-language question (§30 rule 22):** the field's default
recipe says trained weights live near a low-dimensional latent
manifold: compress each net to a tiny code z (1–2 numbers), decode
z through a learned decoder into a template net, and pay only
template + exact residual. At this corpus's scale the honest
instantiation is absurd on its face — a VAE trained on THREE
seed-siblings per cell, or on 22 nets per corpus — and this lane
declares that farce openly and measures anyway: **does a learned
latent code + decoder template + exact residual beat plain
per-layer entropy coding of the raw quantized weights at matched
certified error, once the decoder field, the latents, and the
residual are ALL priced?** **Goal property: STORAGE; scale: the
frozen exp-024 trained toy corpus** (36 trained + 9 random
controls; the honest fight = the 22 functionally nonconstant
trained nets, exact count re-derived at runtime, §7 C-const).
**Unit test (rule 21):** the row-zero floor is ~6–11 bytes/net at
the ε ≤ 1/16 gate; a latent family registers only if its fully
priced total lands ≥ 25% under that on ≥ half the 22 — every other
outcome is the kill record.

## 1. The corpus and the ruler (inherited verbatim from WP-H/WP-P1)

- Rebuild via imported frozen `census.py` (importlib, never
  re-transcribed); loader-divergence controls P1–P4 (36/36 trained
  keys, 9/9 random, sizes, bitwise drift ≤ 1/16, bitwise
  final_mse) run BEFORE anything else; mismatch = BLOCKER.
- ε_cert via the imported WP-H overlay-vertex scan; entropy via
  imported `entropy_accounting`; quantization via imported `q_b`.
  The imported instrument re-passes WP-H's hand cases HC1 = 1,
  HC2 = 1/4, HC3 = 0 in this lane's smoke battery.
- Trained weights are multiples of 1/256; random controls are
  k/(64·fan-in) (NOT dyadic at a1 — no identity budget claimed
  there; random controls context-only, per WP-P1 precedent).
- Certified-error value paths: exact integer/Fraction only; a
  float in a value path raises (RED-verified). Floats appear ONLY
  in (a) VAE training (declared training-only; every deployed
  object is rationalized before any value path, §3), (b) entropy
  log₂ costs (cost-model reals, declared), (c) display rounding.

## 2. The family (deployed object; anti-smuggling reading)

Per net the description is THREE priced fields:
**(i) the decoder g** — a shared field, conveyed once per scope,
priced C_dec and amortized over its K users (the H032 G-field);
**(ii) the latent z** — d ∈ {1, 2} rationals per net, coded exactly
(C_z); **(iii) the exact residual** r = w − template, coded per
WP-H's per-layer empirical entropy at swept budgets. The ENCODER
is compressor-side machinery and is NOT conveyed (the decoder never
sees it; z itself is conveyed exactly, so no information rides the
encoder) — declared, cost 0 by the same convention as row zero's
excluded model cost, and the bias direction is stated: this is
generous TO the predictor.

**The anti-smuggling reading, stated before the run:** with 3
nets/cell and d = 2, a per-cell decoder will approximately
MEMORIZE its own training nets (3 points fit a 2-plane); that is
not a cheat — it is the H032 G-field clause doing its job: the
memorized copies live IN the decoder field and pay C_dec/K per
net. The per-cell scope is the memorization kill (clause L2/L3);
the corpus scope (22 nets, K = 22) is the chaos kill: WP-P1
measured cross-seed weight radii EXCEEDING raw scale, so a shared
decoder cannot leave small residuals. Both kills are predicted in
§9 with numbers.

## 3. Designs, scopes, K rules, training spec (all declared)

**Decoder forms (cheapest-first):**
- **lin:** template vector ŷ = A·z + c, A ∈ R^{#p×d}, c ∈ R^{#p};
  n_params = #p·(d+1) ∈ {38, 40, 50} (d=1) / {57, 60, 75} (d=2).
- **mlp:** ŷ = D₂·relu(D₁·z + b₁) + c, hidden width H = 4 fixed;
  n_params = 4d + 4 + 4·#p + #p ∈ {110, 115, 140} (d=1) /
  {114, 119, 144} (d=2).
- **d ∈ {1, 2}** (the directive's "tiny latent, 1–2 dims").

**Scopes and K (the H032 L3 rule, declared):**
- **VC (per-cell):** decoder trained on its cell's 3 seed-nets,
  IN-SAMPLE (the family's best case; LOO would charge the full
  field per net at K = 1 — strictly dominated under the law, stated
  and not run). **K = 3**; per-net share = C_dec/3 bits.
- **VS (per-corpus):** ONE decoder per variant over ALL 22
  nonconstant nets, unified across archs by ZERO-PADDING weight
  vectors to #p = 25 (padding slots are decoder params and are
  PRICED; templates use the net's first #p entries) — the unified
  form is the family's best amortization case. **K = 22**
  (the decoder field serves exactly the 22 bar-population nets;
  the 14 constants are NOT charged as users — conservative AGAINST
  the predictor, since serving them too would drop the share to
  C_dec/36; stated bias direction).
- Corpus training set = the 22 nonconstant nets (constants are
  free per WP-H and would drag the decoder trivial; declared).

**Training spec (honest at this scale = the declared farce):**
data = the scope's rationalized weight vectors as float64 (layout:
W1 row-major, b1, W2 row-major, b2, W3, b3 — the WP-H stream order);
encoder μ_z = W_e·(x − x̄) (linear, compressor-side, free);
reparameterized sample z = μ_z + σ·ε, ε ~ N(0, I_d) from a SEEDED
`np.random.RandomState` (seed = Σ ord(c) of scope tag · 1000 +
variant index · 7 + 13, declared formula); decoder as above; loss =
mean‖x − ŷ(z)‖² + β·Σ½(μ² + σ² − ln σ² − 1); **σ = 0.25, β = 1e-4,
Adam lr 0.05, 500 steps, init W_e ~ N(0, 0.1/√#p), A/D ~ N(0,
0.05), c = training mean, b₁ = 0** — all declared constants, no
sweep (any hyperparameter "search" at n = 3 is noise; the farce is
declared, not dressed up). Latent scale is NOT rescaled post-hoc:
the exact coding of z self-polices it (large z pays a wide C_z).
Deployed latent = the encoder MEAN, rationalized (no noise at
deployment; the noise is training regularization only) — declared.

**Rationalization rules (floats banned from value paths):** every
trained decoder parameter → `census.rat` (the registered tie rule,
k/256); every latent → `census.rat`; template = q₈ applied
ENTRY-WISE to the exact-Fraction evaluation of the rationalized
decoder at the rationalized z (all-Fraction arithmetic; q₈ of the
output puts templates on the 1/256 grid, so trained-net residuals
are multiples of 1/256 and **b = 8 is the identity** — control
R-E0′). Quantizing the template can only push the residual further
from 0 (conservative; WP-P1's stated bias direction).

## 4. Byte accounting (never shopped; matches WP-P1 conventions)

- **Decoder field:** all decoder params are signed k/256; one
  common two's-complement width per scope, w_dec = max|k|.
  bit_length() + 1, self-described by a 5-bit header (w ∈ {1..32});
  **C_dec = 5 + n_params·w_dec bits**; run-time assert |k| <
  2^{w−1}, w ≤ 32; violation = BLOCKER. Per-net share = C_dec/K
  (exact rational bits, WP-T Mode 2 / WP-P1 TP idiom).
- **Latent field (per net):** k_z = 256·z per dim, one width
  w_z = max|k_z|.bit_length() + 1, 5-bit header; **C_z = 5 + d·w_z
  bits**. The zero-latent control pins z ≡ 0 and conveys NO latent
  field: C_z = 0.
- **Residual:** candidate W′_b = template + q_b(w − template);
  per-layer empirical entropy of symbols k = q_b(r)·2^b, streams
  grouped exactly like row zero; imported `entropy_accounting`.
  Sweep b ∈ {0..8} on trained nets (b = 8 identity, R-E0′); b ∈
  {0..10} on random controls (context only, no identity claimed).
- **Total:** total_bytes(b) = ceil((C_dec/K + C_z + ent_bits(b))/8)
  (float64 cost-model sum, the declared WP-P1 TP convention).
  **pred_bytes\*(ε) := min{ total_bytes(b) : ε_cert(W, W′_b) ≤ ε }**
  over b ∈ {0..8}; None if infeasible. Row zero per net:
  bytes\*(ε) imported from results-wph.json. The comparison IS
  H032 Corollary 1 per net, both sides exact integers.
- Raw-residual variant (b·#p in place of ent_bytes) reported as
  context — never the registered number.

## 5. Registered columns (8 + 1 control)

VC-lin1, VC-lin2, VC-mlp1, VC-mlp2 (per-cell, K = 3); VS-lin1,
VS-lin2, VS-mlp1, VS-mlp2 (per-corpus, K = 22); all swept on the 22
nonconstant nets at b ∈ {0..8}. **VL-0 (zero-latent control):**
the VS-lin2 decoder evaluated at z ≡ 0 — template = the decoder
bias ≈ a corpus mean template — MUST reproduce a WP-P1-style kill
(the mean-template family is dead there); its expected pattern is
declared in §9 and its measured outcome recorded (if VL-0 WINS
anywhere, that is a red flag, investigated and recorded, never
smoothed). Context populations: constants × VS-lin2 only; randoms
× VS-lin2 only (declared cost bound).

## 6. Hand cases (fully computed here; the smoke battery's known answers)

- **HC-V1 (memorization priced; lin, d=1, cell scope):** toy cell =
  3 zero-nets [2,1,1,1] with b3 = 1/4, 1/2, 3/4 (#p = 7). HAND
  decoder (rationalized, not trained): A = (0,0,0,0,0,0,1), c ≡ 0;
  latent for s2: z = 3/4. Template = q₈(A·z + c) = s2 exactly →
  residual ≡ 0 → ε ≡ 0 at EVERY b; ent ≡ 0. C_dec: k max = 256 →
  w_dec = 10 → C_dec = 5 + 14·10 = **145 bits**, share 145/3;
  C_z: k_z = 192 → w_z = 9 → C_z = 5 + 9 = **14 bits**. Total =
  ceil((145/3 + 14)/8) = ceil(62⅓/8) = **8 bytes** — versus a
  row-zero floor of ~1 byte for this net: the smuggled copy pays.
  **Check: ε ≡ 0, total_bytes ≡ 8, C_dec = 145, C_z = 14.**
- **HC-V2 (zero-latent mean template; lin, K = 1 declared):**
  target = HC2-A (relu(x₁)); decoder A ≡ 0, c = the per-layer
  pooled-mean template (85/256 ×3 | 1/2 ×2 | 1/2 ×2) — identical
  to WP-P1's HC-T1 TB template, so its verified numbers are the
  cross-check: at b = 1 the candidate is W1 = [[213/256, −43/256]],
  b1 = −43/256, W2 = [[1]], b2 = 0, W3 = [[1]], b3 = 0 →
  **ε = 215/256, argmax (2,2)**; at b = 8 candidate = HC2-A →
  ε = 0. C_dec = 5 + 14·9 = **131 bits** (k max = 128 → w = 9);
  C_z = 0 (z ≡ 0).
  **DATED PRE-RUN CORRECTION (2026-11-22, before any registered
  run; the WP-P1 667c1b7 precedent): the first frozen draft
  above said ent_bits = 8.754888 — a pencil slip (layer-1
  symbols [1,−1,−1] have counts {1:1, −1:2}: bits = 1·log₂(3/1)
  + 2·log₂(3/2) = 2.754888, NOT 4.754888). Corrected pencil:
  layer1 = 2.754888 bits, layers 2,3 = 2 bits each →
  ent_bits(1) = 6.754888 bits**; same distinctness at b = 8
  ([171,−85,−85 | 128,−128 | 128,−128] → 2.754888 + 2 + 2) →
  **ent_bits(8) = 6.754888 bits**. Totals: ceil((131 +
  6.754888)/8) = **18 bytes at both b = 1 and b = 8** (the
  byte totals are UNCHANGED by the correction). **Check:
  ε(1) = 215/256, ε(8) = 0, ent_bits(1) = ent_bits(8) =
  6.754888, total_bytes(1) = total_bytes(8) = 18, C_dec = 131.**
- **HC-V3 (mlp decoder, exact ReLU evaluation):** d = 1, H = 2;
  rationalized decoder D₁ = (2, −1), b₁ = (−1/2, 0), D₂ rows ≡
  (0,0) except the b3 slot row = (1, 1), c ≡ 0; z = 1/2. Exact
  evaluation: h = [relu(2·½ − ½), relu(−½)] = [1/2, 0]; b3 output
  = 1/2 → template = the target zero-net with b3 = 1/2 → residual
  ≡ 0, ε ≡ 0 every b, ent ≡ 0. k max = 512 → w_dec = 11 → C_dec =
  5 + 25·11 = **280 bits** (n_params = 2+2+14+7 = 25); C_z = 14.
  Total = ceil((280 + 14)/8) = ceil(36.75) = **37 bytes**.
  **Check: ε ≡ 0, total = 37, C_dec = 280** (an mlp decoder pays
  37 bytes to "compress" a ~1-byte-floor net — the mlp
  memorization kill in miniature).
- **HC-V4 (latent/param rationalization ties):** census.rat(1/512)
  = 1/256; rat(−1/512) = 0 (tie → +∞); rat(3/1024) = 1/256;
  q₈(v) on Fraction inputs identical to census ties. **Check:
  exact equality of all four.**

## 7. RED controls + smoke battery (run BEFORE the registered run; any smoke FAIL = no registered run)

1. **R-null (T0, the mandatory null):** template ≡ 0 → candidate ≡
   row zero's quantized net: per net (45), per b ∈ {0..10}:
   ent_bytes AND the ε_cert string identical to imported
   results-wph.json. Any mismatch = smoke FAIL.
2. **Instrument re-verification:** imported `certified_error`
   reproduces HC1 = 1, HC2 = 1/4, HC3 = 0 exactly.
3. **Hand cases:** HC-V1, HC-V2, HC-V3, HC-V4 — exact equality
   (§6's pencil numbers).
4. **R-corrupt (hand decoder):** HC-V2's decoder corrupted
   post-rationalization (c[0] k: 85 → 101, declared +16/256) →
   the residual symbol stream MUST differ AND ε at b = 1 MUST
   differ from 215/256. MUST fire.
5. **R-corrupt′ (trained decoder, production):** VS-lin2's
   rationalized A corrupted (first entry +16/256) on pwl3-a0-s0 →
   residual stream differs AND the ε curve differs at ≥ 1 budget.
   MUST fire.
6. **R-float:** a float decoder param into template construction,
   and a float into `canon_line`, each MUST raise (type guard).
7. **R-E0′ (identity):** all 36 trained × 8 columns at b = 8:
   candidate ≡ w ENTRY-WISE exact Fraction equality; plus ε_cert =
   0 scans on a declared subset (pwl3-a0-s0, xor4-a1-s2, fold-a2-s0,
   bump-a1-s1 × 8 columns).
8. **R-rat (rationalization exactness):** every deployed decoder
   param and latent is a multiple of 1/256 after rationalization
   (param·256 ∈ ℤ exactly; Fraction auto-reduction means the
   reduced denominator DIVIDES 256 — the first draft's
   "denominator exactly 256" was wrong for even k, corrected by
   this dated note); every template entry and trained-net residual
   is a multiple of 1/256 — asserted globally at build time.
9. **R-train-det:** one declared training (corpus scope, lin d=2)
   run twice → bitwise-identical rationalized k arrays.
10. **C-const:** certified classification re-derived (ε_cert(W,
    Z_c) = 0, c = f_W(2,2)); expected **14 constant / 22
    nonconstant**, per-task {bump 5, pwl3 4, fold 2, xor4 3}
    (WP-P1/WP-P2's corrected decomposition incl. the bump-a0-s2
    cancellation specimen and nonconstant fold-a1-s0); mismatch =
    recorded surprise, exact classification governs.
11. **Loader controls P1–P4** (imported, must pass).
12. **M-eq:** imported `eval_int` == `reps.net_eval` byte-equal on
    pwl3-a0-s0 × the full 64×64 probe grid.
13. **R-det (determinism):** the smoke battery AND the full
    registered computation each run TWICE in-process →
    byte-identical serialization (P7 idiom).

## 8. Frozen bars (never shopped; all on the exact-nonconstant trained set)

Primary gate ε = 1/16 (the exp-024 drift gate); ε = 1/256 reported
as context for every bar. "Under row zero by ≥ 25%" = the exact
integer test **4·pred_bytes\* ≤ 3·rowzero_bytes\*** at the same
gate. Nets with rowzero_bytes\* = None are excluded (count
reported).

- **BAR-1 (family registers):** each of the 8 columns registers
  iff ≥ ceil(N_nc/2) (expected 11 of 22) nonconstant nets are
  under row zero by ≥ 25% at ε ≤ 1/16. Both directions honest:
  few/zero hits = the kill record.
- **BAR-2 (any life at all):** ≥ 1 nonconstant net with
  pred_bytes\*(1/16) < rowzero_bytes\*(1/16) strictly (any margin).
- **BAR-S (structural kill, the L2 instantiation):** a column is
  STRUCTURALLY KILLED iff ceil((C_dec/K + C_z)/8) ALONE ≥
  rowzero_bytes\*(1/16) on ≥ 11 of 22 (dead at zero residual).
  Reported per column with the measured field-share share bytes.
- **Context (no pass/fail):** median ratio pred/rowzero at both
  gates per column; the L3 instantiation: per-net measured gain g =
  8·rowzero_bytes\*(1/16) − ent_bits(argmin b), side = C_z,
  **K\* = C_dec/(g − C_z)** when g > C_z else K\* = ∞; residual ℓ∞
  radii ‖w − template‖∞ (exact Fractions, the H032 ρ feed); the
  b = 8 collision ledger (residual distinct-symbol counts vs row
  zero's per layer — the only identity-budget win mechanism);
  trained-float reconstruction MSE before rationalization (the
  fit-quality disclosure); raw-residual variants; random-control
  curves (VS-lin2 only); constant-net curves (VS-lin2 only);
  VL-0's measured outcome vs §9's declared expectation.

## 9. Self-prediction (honest, stated before the run)

The floor is symbol-count-limited (~6–11 bytes/net at the gate;
WP-H's flatness finding). Pricing the fields with w_dec ≈ 10–12,
w_z ≈ 9–12:

- **VC (per-cell, K = 3) is structurally dead (L2/L3):** lin d1
  share ≈ (5 + 40·11)/3 ≈ 147 bits ≈ 18 B; lin d2 ≈ (5 + 60·11)/3
  ≈ 220 bits ≈ 28 B; mlp d1 ≈ (5 + 115·11)/3 ≈ 422 bits ≈ 53 B —
  ALL ≥ the whole 6–11 B floor before any residual, and d2/mlp
  will additionally MEMORIZE (residual → 0) so the field is the
  entire charge: BAR-S registers on all four VC columns, BAR-1
  0/22, BAR-2 0.
- **VS (per-corpus, K = 22) is killed by the residual (chaos):**
  lin d1 share ≈ (5 + 50·11)/22 ≈ 25 bits ≈ 3.2 B; lin d2 ≈ 37.5
  bits ≈ 4.7 B; mlp d1 ≈ 58 bits ≈ 7.2 B; mlp d2 ≈ 68 bits ≈ 8.5 B
  — mlp dead on field alone; lin pays share + C_z ≈ 4.5–7 B
  before a residual that CANNOT collapse: WP-P1's cross-seed
  chaos says a corpus-mean-anchored template leaves residuals at
  raw scale, so residual entropy ≈ row zero's ± collision noise,
  and entry-wise templates tend to DESTROY row zero's
  duplicate-weight collisions (WP-P1: 0 created, ≥ 6 destroyed).
  Predicted totals ≈ 1.2–1.8× row zero. **Predicted: BAR-1 0/22
  on all 8 columns; BAR-2 0 (isolated strict wins, if any, recorded
  as genuine surprises, never smoothed); BAR-S registers on all
  four VC columns and both VS-mlp columns.**
- **VL-0 must reproduce the WP-P1-style kill:** z ≡ 0 → template
  ≈ corpus mean → predicted 0/22 under, charge ≥ row zero on ≥
  20/22 (the TP pattern). If VL-0 wins anywhere: investigate,
  record, never smooth.
- If confirmed, the honest kill record per the directive §2 is
  the field's-default family dead at this scale by TWO distinct
  mechanisms (memorization-priced-field at K = 3; chaos-priced-
  residual at K = 22), with H032's L2/L3 clauses instantiated by
  measurement and the K\* ledger reported — a publishable
  negative with the law as yardstick. **This lane predicts its
  own death; the run exists to price it exactly.**

## 10. Executor, budget, outputs, commit order

One script `executor.py`, ONE process, `nice -n 19`, ≤ 10 CPU-min
(expected: corpus rebuild ~14 s ×3 (smoke + 2 production passes),
52 trainings ≈ seconds, ~4.6 k certified scans ≈ 2–4 min wall;
smoke battery first; the registered run proceeds only if the
battery passes). Outputs: `results-wpp4.json` (per-net column
curves, exact Fraction ε strings, argmax vertices, C_dec/C_z bits,
widths, radii, collision ledger, K\* ledger, bars, context blocks),
`run-output-wpp4.txt` (verbatim), `report.md` (≤ 150 lines;
per-net table vs row zero; verdicts per frozen bars; surprises
never silent; clock stamps verbatim from `date`). Lane touches
ONLY `audits/wp-p4-vae-latent/`; targeted git add only; nothing
heavy (exp-045 owns the heavy slot); `research-lean` and other
lanes' dirs untouched. Commit order: LIVENESS (624550d) → THIS
SKELETON → executor → run artifacts + report; push each milestone.
If blocked: commit what exists + report the precise blocker, never
die silently.

§29 novelty: no novelty claim is made for the predictor forms
(latent weight autoencoders are SANE/D2NWG classics; the directive
names them the field's default); the lane's contribution is the
honest certified-error-scored kill record against row zero with
fully-priced fields and the H032 amortization/memorization ledger;
the novelty audit for any promotion claim is the wp-novelty-scan
lane's deliverable.
