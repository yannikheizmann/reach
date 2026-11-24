# P-N4 — learned single-net compressor control: can a tiny
# predictor trained on ONE net's own weights beat the entropy
# floor? PREREGISTRATION (write-first, frozen BEFORE any run)

Probe lane for `hypotheses/H037-pernet-joint-optimization.md`
(USER ADDENDUM-2 binding; the fourth and FINAL rung — the honest
control separating "structure exists" from "a learned g finds it
cheaply"). All results PROVISIONAL (§18/§28) until adjudicated.
**Both-way bars frozen below; either direction is a clean finding.**

**Plain-language question (rule 22):** if a tiny predictor g is
trained to predict ONE trained net's own weights (g's parameters
counted in the total), do predictions + exact residuals store the
net in fewer bits than the entropy floor at the matched exact
boundary? **Goal property: STORAGE. Scale: the frozen exp-024
trained cohort (36 nets; bars on the 22 certified-nonconstant
fight set).**

**Control's role (the addendum's own words):** expected to fail at
toy scale (overfit ≈ no gain) — the honest control. Combined with
P-N1/P-N2/P-N3's structural floors, its outcome completes the
lane's falsification ladder: a null across ALL FOUR = the honest
close of the per-net scheme.

## 1. BINDING imports (never re-derived)

1. The WP-H machinery + row zero via the P-N1 executor
   (sha-pinned `bc3a5d6ff927f5db`); `ent_bytes_b8` primary.
2. `results-wpp7.json` const_tags (14; P-CONST trained-only).
3. Prior art: the H037 registration scan arm (Deep Compression
   family — trained codebooks; learned weight prediction is the
   NN-quantization literature's home turf: H Nguyen et al. TMLR
   2024, APQ, learned step-size lines) — classical+owned; the
   delta: PER-NET single-net training with the predictor's OWN
   bits counted against the tensor's entropy floor at the
   certified exact boundary, exact rational accounting.

## 2. The scheme (frozen)

Per net:

- **Address map:** every weight + bias of the b=8 tensor gets a
  fixed architecture-constant address (never transmitted).
- **g:** a tiny MLP address → predicted lattice value. Frozen
  architecture family (swept, the floor takes the best): one-hot
  address input → dense hidden (tanh or ReLU, swept) of size
  h ∈ {1, 2, 4} → scalar output. Parameters trained per net on
  the net's own b=8 weight sequence.
- **Training protocol (deterministic, recorded):** seeded uniform
  init (seed = 20261122 + net index), Adam (fixed lr 0.05), fixed
  400 full-batch steps, float32 — **floats live ONLY in the
  training loop; every accounting number is exact** (the declared
  separation; RED-float enforces it on the accounting path).
- **Transmission:** g's parameters QUANTIZED to the b=8 lattice
  (the honest transmitted form; predictions RECOMPUTED from the
  quantized g, then rounded to the lattice; residuals = the exact
  signed deltas (lattice integers).
- **Prices (the lane conventions):** g's quantized parameters raw
  8 bits/value; residuals empirical surprisal under the net's
  residual multiset (the product form; generous-to-the-scheme
  caveat declared, consistent with P-N2/P-N3); header 8 bits.
  **L = ceil(L_bits/8)**; the floor = min over h ∈ {1, 2, 4}
  (plus the h=0 degenerate: g predicts the constant median value
  — in the sweep).
- **Baselines:** `ent_bytes_b8` (primary, matched exact boundary);
  contexts: raw b=8, `bytes_star_1_16`.

## 3. Bars (frozen)

- **W-N4 fires iff the floor L < ent_bytes_b8 on ≥ 8 of the 22**
  fight nets.
- **K-N4 fires iff the floor L ≥ ent_bytes_b8 on ≥ 15 of the 22.**
- Between: MIXED. **A K here COMPLETES the ladder: a null across
  ALL FOUR probes = the addendum's honest close of the per-net
  scheme** (record + park; the scale-up question remains parked on
  real-corpus availability). Degenerate attribution: h=0 floors
  and all-zero-residual floors counted, split-reported.

## 4. Controls (all must fire; silence = FAIL)

- **P-RECON:** quantized g + residuals rebuild the tensor
  byte-equal (exact Fractions on the accounting path).
- **P-DET:** the seeded training is byte-identical across the
  double-run (the whole serialization, not just the verdict).
- **P-CONST / P-B8EXACT / P-RAWCONV:** as the lane convention.
- **RED-float:** any float on the accounting path raises.
- **RED-residual:** a corrupted residual must break P-RECON.
- **P-GUARD:** g's parameter count is charged honestly (a hand
  case where the naive count would omit the bias terms).

## 5. Smoke battery (hand pins, frozen)

- **HC-N4-A (h=0 pin):** on P-N1's hand net A, the h=0 floor =
  constant-median predictions + residuals — hand-computed under
  the frozen pricing.
- **HC-N4-B (quantization pin):** a 2-parameter toy g quantized to
  b=8: the quantized values, the recomputed predictions, and the
  residual multiset all asserted by hand.
- **HC-N4-C (surprisal pin):** the residual product form on a hand
  multiset.
- REDs + P-GUARD.

## 6. Cost

36 nets × (h ∈ {0,1,2,4}) × 400 Adam steps on ≤ 30 targets:
seconds-class per net on CPU (numpy or pure-Python vectorless loops
at these sizes); minutes-class total. Fires LAST per the addendum's
probe order (after P-N3 lands).

## 7. Output

`results-pn4.json` + `report.md`; combined wc -l ≤ 150 verified
before commit.

## §2-amendment (dated 2026-11-22, PRE-RUN, executor-authoring
## verification — the §12 pattern)

Two design corrections, both caught before any run:

1. **ReLU only (tanh removed).** tanh is transcendental: a
   rational input does not yield a rational output, so a tanh-g's
   predictions could never be exact lattice values and P-RECON
   (byte-equal rebuild in exact arithmetic) would be impossible
   without a float on the accounting path — forbidden. The
   activation family is ReLU ONLY (piecewise-linear: rational in
   → rational out, the exactness certificate preserved).
2. **Scalar-address sub-family added.** The one-hot address input
   alone gives g ≥ n_params parameters (more than the whole net
   at toy scale — the memorizer, trivially hopeless, kept in the
   sweep as the declared ceiling case). The scheme's leanest
   honest learned compressor at these sizes is the SCALAR-address
   MLP (normalized address index → hidden ReLU(h) → scalar), with
   3h+2-ish parameters. The frozen sweep is now: h = 0 (constant
   median) ∪ {scalar-address, h ∈ {1, 2, 4}} ∪ {one-hot address,
   h ∈ {1, 2}}. The floor takes the min over all of them — the
   K-verdict-robust generous form.
3. **Parameter quantization frozen:** per-net min-max affine
   grid at 2^8 levels; the (min, max) endpoints transmitted as
   exact rationals priced by packed-integer bit length
   (numerator + denominator + sign); each parameter 8 bits on the
   grid. Predictions are RECOMPUTED from the quantized g in
   exact rational arithmetic, then rounded to the b=8 value
   lattice; residuals are the exact signed deltas.

## §2-amendment-2 (dated 2026-11-22, PRE-RUN, executor-authoring
## verification)

The min-max affine grid of amendment-1.3 is REPLACED: float-derived
endpoints are exact rationals with ~2^55-scale denominators, whose
honest packed-integer price would swamp g entirely (a fake
disadvantage — no real scheme transmits float endpoints). The
frozen replacement: **fixed declared grids [-1,1], [-2,2], [-4,4]**
at 2^8 levels, SWEPT with the choice charged (2 bits); the grid is
a scheme-constant (like the b=8 value lattice — 0 bits to
transmit); each parameter is one 8-bit level; parameters outside
the grid are clipped (the residual cost is borne by the scheme —
recorded per net). Endpoints are never transmitted. Everything
else in amendment-1 stands.

## §5-amendment (dated 2026-11-22, PRE-RUN, executor-authoring
## verification)

HC-N4-A's "constant-median" wording is pricing-vacuous; the
executor pins the exact form: for ANY constant c the residual
count profile equals the value count profile (d_i = d_j iff
v_i = v_j), so the h0 price is c-INVARIANT and the constant is
fixed to the smallest observed value. Corollary (structural,
recorded): the h0 arm is always baseline-surprisal + >= 2 bytes
overhead — it can never win; only the learned arms can. Pencil
corrected in the same pass: P-N1 hand net A has n = 11
address-order targets (counts {1/2:4, 0:4, 1:3}), NR = 11^11,
DR = 1769472, L = 5.

## Dated nearest-works amendment 2026-11-22 (PRE-RUN, critic
## delivery; bars unchanged)

The learned-predictor control's nearest prior is NeRN
(arXiv:2212.13554, ICLR 2023 — verified first-hand at the
abstract): a predictor network mapping kernel coordinates →
weights, trained per net, smoothness-constrained; also nearest:
SBS (arXiv:2509.07373). P-N4's deltas vs NeRN: (i) g's
parameters counted in the SAME total bits as the residuals
(NeRN reports predictor size separately, never a total
description length); (ii) EXACT lattice residuals with byte-equal
P-RECON (NeRN is lossy, accuracy-accepted); (iii) acceptance vs
the tensor's own entropy floor at certified function-level error.
The control's EXPECTED null is consistent with NeRN's own
corpus-scale requirement — P-N4 measures the toy-scale boundary
of exactly that. Full text in the H037 record's dated amendment.
