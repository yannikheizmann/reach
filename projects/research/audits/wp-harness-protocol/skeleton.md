# WP-H — the SHARED SCORING HARNESS for the weight-prediction bake-off — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane, fired by the orchestrator 2026-11-22 per
`oversight/USER-DIRECTIVE-2026-11-22-broad-pivot.md` (the pivot's
critical path: every predictor lane gets scored by THIS instrument,
in the SAME units, against THIS row zero). All results PROVISIONAL
(§18/§28) until the orchestrator adjudicates.

**Plain-language question (§30 rule 22):** when we replace a trained
net's weights by a cheaper description, how many bytes does the
cheapest honest description cost at each level of certified
function-level error — starting from the floor set by plain entropy
coding? **Goal property: STORAGE; scale: trained toy corpus** (the
frozen exp-024 census corpus, the pivot directive's first regime).
**Unit test (rule 21):** the answer sets the mandatory comparison
floor for the whole bake-off (the directive: "the ENTROPY-CODING
BASELINE IS MANDATORY in every comparison"); a flat floor kills the
entire predict+residual programme at this scale, a steep floor
invites it. No pooled statements beyond the declared bar statistics;
per-net curves are the deliverable.

## 1. BINDING conventions (predictor lanes build on these)

### 1.1 Corpus (deterministic rebuild; no stored nets trusted)

The corpus is the **frozen exp-024 census population**: 36 TRAINED
nets (4 tasks {pwl3, xor4, fold, bump} × 3 archs {[2,2,3,1],
[2,3,2,1], [2,4,2,1]} × 3 seeds) + 9 RANDOM controls, tags and
content rebuilt DETERMINISTICALLY from the registration artifact
`experiments/exp-024-trained-net-scale-probe/census.py` — which is
IMPORTED (importlib, never re-transcribed) so teachers, sampling
seeds (T→101/202/303/404), training conventions (400 epochs, lr 0.1,
mu 0.9, init N(0,0.8)/N(0,0.5), linear output, MSE, train seed =
1000+100·task+10·arch+seed_idx), the random rule (seed 7000+10·arch+
seed_idx), and the rationalization tie rule (floor(256·v+1/2)/256,
ties toward +∞) are verbatim the registered ones. The population
object is the **RATIONALIZED net** (k/256-class exact weights), G-2
drift ≤ 1/16 — run-3 landed 45/45 survivors, attrition 0; this
harness RE-VERIFIES that (P3 below), it does not assume it.
**Loader-divergence controls (vs the frozen
`results/results-run3.json`):** (P1) trained key set == the 36 frozen
keys, random == the 9 frozen keys, exactly; (P2) per-net sizes equal;
(P3) recomputed drift (census.max_drift, the float64 convention
verbatim) BITWISE equal to the frozen drift_f on all 45, and ≤ 1/16;
(P4) recomputed final_mse bitwise equal on all 36 trained. Any
mismatch = the rebuild diverges = BLOCKER (recorded, run stops).

### 1.2 The certified-error instrument (the bake-off's one ruler)

For reference PLNN W and candidate PLNN W′ (both exact-rational
[2,·,·,1] ReLU nets, ANY hidden widths — predictor lanes may use any
architecture), the certified error is

  **ε_cert(W, W′) := sup_{x∈B} |f_W(x) − f_W′(x)|, B = [−2,2]²**

the EXACT supremum on the harness box, as a rational number.
**B = [−2,2]² is BINDING for all lanes** (the exp-024 domain box:
training data + the 64×64 probe grid extent; the machinery's per-net
big certified box is provenance only, NOT used here — the bake-off
needs one shared box).

**Instrument = overlay-vertex scan (pure evaluation, no LP).**
Line set of a net (all coefficients exact): the h1 layer-1 crease
lines w_i·x + b_i = 0, plus ALL masked-form lines of the layer-2
units over ALL 2^h1 layer-1 states (the tropics.masked_forms_direct
idiom: form_{s,j}(x) = (Σ_{s_i=1} W2[j][i]·W1[i])·x + b2[j] +
Σ_{s_i=1} W2[j][i]·b1[i]), zero-direction forms (r = (0,0)) skipped —
constant-sign units crease nowhere. Lines are canonicalized and
deduped (integer gcd + first-nonzero-positive, the
reps.line_norm idiom). The OVERLAY of W and W′ is the union of both
line sets + the 4 box-edge lines.

**Theorem (vertex sufficiency).** Δf := f_W − f_W′ is affine on
every cell of the overlay arrangement cut by B, and
sup_{x∈B}|Δf| = max over V of |Δf(v)|, where V = all pairwise
intersections of distinct overlay lines, filtered to the closed box
(box corners and line∩edge points included, since the edges are
overlay lines).

*Proof.* On a cell of the arrangement of one net's line set the full
activation state is constant (layer-1 lines pin the layer-1 signs;
within a layer-1 cell each layer-2 unit's crease IS its masked-form
line, which is in the set), so f_W is affine there; likewise W′; so
Δf is affine on every cell of the overlay, a fortiori on every
polygon cell of the overlay cut by B (convex: arrangement cell ∩
box). |Δf| is convex on each such compact convex polygon, so its max
is attained at a polygon vertex; every polygon vertex is the
intersection of two of its defining lines, which are overlay lines,
and lies in B — hence in V. If Δf is constant on a cell the max is
attained everywhere, in particular at V-points (V ≠ ∅: the 4 box
corners always qualify). ∎

**Exactness discipline:** trained float weights are exact dyadic
rationals, `Fraction(x)` exact; corpus weights are multiples of
1/256 (trained) or k/(64·fan-in) (random); ALL instrument arithmetic
is exact integer/Fraction — each net is scaled by the lcm D of its
weight denominators to INTEGER weights (positive scaling changes no
line and no f up to the tracked factor), vertex coordinates are
integer numerators over the integer determinant q, the forward pass
runs in integers with value num/q (weights integer ⟹ the denominator
stays q through ReLU layers since q > 0), and
ε_cert = max_v |n_W(v)·D′ − n_W′(v)·D| / (q·D·D′) — one exact
rational. **A float anywhere in a certified-error value path raises**
(declared type guard; RED-verified). Floats are permitted ONLY in
(a) the P3 drift recompute (mirrors census verbatim — it measures
float-vs-rational drift by design), (b) the entropy log₂ costs
(§1.3: coding lengths are cost-model reals, not certified
quantities), (c) display rounding. The integer forward path is
CROSS-CHECKED against the frozen machinery evaluator
(`reps.net_eval`, Fraction forward) byte-equal on declared samples
(P6), and the scan is cross-checked by grid domination (P8: the
vertex-scan sup must dominate the max of |Δf| over the whole 64×64
exp-024 probe grid — sup ≥ any sample).

### 1.3 The entropy baseline (row zero, mandatory)

**Quantization sweep (bit budgets b):** b ∈ {0,1,2,3,4,5,6,7,8,9,10},
applied uniformly to every weight and bias of the rationalized net:
q_b(v) = floor(2^b·v + 1/2)/2^b (the census tie-rule idiom, ties
toward +∞, exact Fractions). The candidate W′_b is the quantized
net, same architecture. Trained weights are multiples of 1/256, so
**b ≥ 8 is the identity on all 36 trained nets** — registered
instrument control: ε_cert(W, W′_b) must be EXACTLY 0 there (E0).
(Random controls have k/(64·3) weights — NOT dyadic at arch a1 — so
b ≥ 8 is not identity for them; their small residual error is data,
reported.)

**Coding model:** per-layer empirical entropy of the quantized
integer symbols k = q_b(v)·2^b — layer ℓ's stream is its W_ℓ rows
(row-major) then b_ℓ; p̂_s = count(s)/n_ℓ; the cost is ideal
arithmetic coding: Σ_w −log₂ p̂(k(w)) bits per layer, computed in
float64 (declared; deterministic on this machine).

**Byte accounting BOTH WAYS, never shopped (the H031/P-M1
accounting-dependence lesson — the P-M1 probe showed the storage
verdict FLIPS with the accounting, so both are declared and
reported):**
- **raw:** raw_bits = b·#p (#p = 3h1 + h1h2 + 2h2 + 1, the exp-024
  my_params convention), raw_bytes = ceil(raw_bits/8);
- **entropy:** ent_bits = Σ_ℓ Σ_w −log₂ p̂(k(w)), ent_bytes =
  ceil(ent_bits/8).
Model cost (the per-layer symbol histograms a decoder needs) is
EXCLUDED by the ideal-arithmetic-coding convention — declared, and
the bias direction stated: it LOWERS the baseline, i.e. makes the
bar HARDER for predictor lanes, the conservative direction for the
bake-off. No other accounting is used for any bar.

**Baseline curve (row zero of the bake-off grid):** per net, the
(b → raw_bytes, ent_bytes, ε_cert exact) table across the sweep; the
per-net floor function bytes*(ε) := min{ent_bytes(b) : ε_cert(b) ≤ ε}
(ε an exact rational; no monotonicity assumed — min over feasible b;
if no feasible b, recorded None).

## 2. Hand cases (fully computed here; the smoke battery's known answers)

- **HC1 (interior overlay wall):** A = tent on x₁,
  [2,3,1,1]: W1 = [[1,0],[1,0],[1,0]], b1 = [0,−1,−2];
  W2 = [[1,−2,1]], b2 = [0]; W3 = [[1]], b3 = [0]
  → f_A = relu(x₁) − 2·relu(x₁−1) + relu(x₂… tent: 0 for x₁ ≤ 0,
  x₁ on [0,1], 2−x₁ on [1,2], 0 for x₁ ≥ 2, peak 1 at x₁ = 1.
  B = the zero net [2,1,1,1]. Δf = tent(x₁); sup on [−2,2]² = **1**.
  A's line set = {x₁=0, x₁=1, x₂… x₁=2} exactly (the masked forms
  collapse to these three: e.g. s=(1,1,0) gives −x₁+2=0; s=(0,1,0)
  gives −2x₁+2=0; all dedup); B contributes none. Overlay vertices
  in-box: (x₁, ±2) for x₁ ∈ {−2,0,1,2} + corners; |Δf| = 1 exactly
  at x₁ = 1. **ε_cert = 1.**
- **HC2 (constant offset — the finding-100 class):** A = relu(x₁)
  ([2,1,1,1], W1=[[1,0]], b1=b2=[0], W2=[[1]], W3=[[1]], b3=[0]);
  B = A with b3 = 1/4 → f_B = relu(x₁) + 1/4. Δf ≡ −1/4.
  **ε_cert = 1/4** (attained at every vertex — the instrument must
  not drop the output bias, the exp-024 latent-bug class).
- **HC3 (distinct weights, zero error):** B = A(HC2) with
  W1=[[2,0]], W2=[[1/2]] → f_B = relu(relu(2x₁)/2) = relu(x₁) = f_A.
  **ε_cert = 0** — the instrument compares FUNCTIONS, not weights.
- **HC4 (quantization tie rule):** q_0(1/256) = 0; q_0(1/2) = 1
  (tie → +∞); q_0(−1/2) = 0 (tie → +∞); q_1(3/4) = 1 (exact);
  q_1(1/3) = 1/2.

## 3. RED controls (one per falsifier class) + smoke battery

Run BEFORE the registered run, same process; the registered run
proceeds only if the battery behaves as preregistered:

1. **Hand cases:** HC1 = 1, HC2 = 1/4, HC3 = 0, HC4 as listed —
   exact rational equality.
2. **RED-overlay (corrupted overlay MUST change the certified
   error):** HC1 with A's line set DROPPED from the overlay (only
   box edges remain) → the scan sees only the 4 corners → ε = 0 ≠ 1.
   MUST fire.
3. **RED-instrument (corrupted evaluation MUST change the certified
   error):** HC2 with B's output bias mis-read as 0 inside the
   evaluator (declared corruption hook, smoke-only) → ε = 0 ≠ 1/4.
   MUST fire.
4. **RED-float (a float in a value path MUST raise):** a net with a
   float weight, and a line with a float coefficient, each → the
   type guard raises. MUST raise.
5. **Machinery equality:** the integer forward path == reps.net_eval
   byte-equal on all HC nets × the 64×64 exp-024 probe grid.
6. **Determinism:** the battery re-run in-process → byte-identical
   serialized results.

## 4. Production self-checks (P-bars; any failure = KILL, record, stop)

- **P1/P2/P3/P4:** loader-divergence controls (§1.1), 36/36, 9/9,
  45/45 bitwise, 36/36 bitwise.
- **P5 (self-error):** ε_cert(W, W) = 0 exactly on all 45.
- **E0 (EXACTNESS BAR):** ε_cert(W, W′_b) = 0 exactly for b ∈
  {8,9,10} on all 36 trained (identity quantization). Registers iff
  100%; any nonzero = instrument KILL.
- **P6:** integer path == reps.net_eval byte-equal on 4 declared
  corpus nets (pwl3-a0-s0, fold-a1-s1, bump-a2-s2, rnd-a2-s0) × the
  full 64×64 probe grid.
- **P7 (determinism):** the full production computation run twice
  in-process → byte-identical serialization.
- **P8 (grid domination):** on declared net xor4-a2-s0, every b:
  ε_cert(b) ≥ max over the 64×64 probe grid of |Δf| (one-sided
  necessary condition).
- **P-F (floor order, derived):** ent_bytes ≤ raw_bytes for all
  b ≥ 4 (proof: per-layer entropy ≤ log₂ n_ℓ ≤ log₂ 12 < 4 bits ≤
  b per symbol, summed over the same #p symbols, ceil monotone).

## 5. Frozen both-way bars (never shopped)

- **Q1 (QUANTIZATION HEADROOM at the ε = 1/16 gate — the exp-024
  drift-gate tolerance, exact Fraction):** per trained net,
  ratio := bytes*(1/16)/ent_bytes(b=8) (b=8 = the exact-rebuild
  entropy floor reference). **HEADROOM registers iff median over
  the 36 trained ≤ 1/2** ("half the entropy bytes suffice at the
  1/16 gate"); **RESISTANT iff median > 1/2** (the honest record:
  trained toy weights resist quantization — the entropy floor is
  nearly flat). Reported alongside: the same at ε = 1/256 (context,
  no bar), raw-bytes variants (context), random-control curves
  (per-net, context). Honest middle allowed (report MIXED with
  exact numbers). Headline: the per-net floor bytes*(ε) at
  ε ∈ {1/16, 1/256} and the flatness mechanism below.
- **F0 (floor order at ALL b ≥ 1, expected NOT to register):**
  ent_bytes ≤ raw_bytes on every (net, b ≥ 1). Predicted FAIL —
  the small-alphabet crossover: tiny layers have H ≈ log₂ n_ℓ ≥ 3.6
  bits/symbol even when symbols are distinct, exceeding b at
  b ≤ 3. Stated so the crossover is data, not a surprise.
- **Predicted mechanism (stated before the run, both ways
  honest):** once all layer symbols are distinct (b ≳ 3), ent_bytes
  plateaus at Σ_ℓ n_ℓ·log₂ n_ℓ ≈ 80–107 bits/net regardless of b —
  so the baseline curve is expected nearly FLAT, and Q1 lands
  RESISTANT-side unless certified error tolerates b ≤ 3. This
  flatness, if confirmed, is itself the row-zero headline: the
  honest floor is symbol-count-limited, not precision-limited, and
  predictor lanes must beat ~Σ n_ℓ log₂ n_ℓ bits, not b·#p bits.

## 6. Executor + outputs

One script (`executor.py`), ONE process, `nice -n 19`, ≤ 10 CPU-min
budget (expected: 1–4 min wall — 45 trainings ≈ seconds, 45 drift
recomputes, 495 certified-error scans of ≤ 76-line overlays in pure
integer arithmetic). Smoke battery first, then the registered run,
then P-bars, then §5 bars + verdict. Outputs: `results-wph.json`
(per-net curves, exact Fraction strings, argmax vertices, bars),
`report.md` (≤ 150 lines; verdicts per frozen bars; the baseline
curves; surprises never silent; clock stamps verbatim from `date`).
Lane touches only `audits/wp-harness-protocol/`; targeted git add
only. Commit order: this skeleton FIRST, then executor, then run
artifacts; push each milestone.
