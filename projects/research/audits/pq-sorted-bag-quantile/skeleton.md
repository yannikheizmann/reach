# P-Q — Position-blind sorted-bag quantile compression (frozen prereg)

**Registered 2026-11-22 (USER ADDENDUM-3, binding on read:
`oversight/USER-ADDENDUM-2026-11-22c-position-blind-quantile.md`;
lane record `hypotheses/H039-position-blind-quantile.md`).**
Run BEFORE any other open probe (the addendum's explicit order).
Executor: `executor.py` in this directory (sha pinned at commit).

## Plain-language question (rule 22)

If we sort one trained net's weights into a list and let a short
formula — a few-number quantile curve — predict each weight from
its rank position, storing only the formula and the exact leftover
errors, does that ever take fewer bits than the best generic way
of storing the sorted list itself (gap coding)? **Goal property:
STORAGE. Scale: toy (the frozen exp-024 cohort), per-net.**

## The object and the airtight framing (the addendum's, verbatim in
## intent)

Per net: bag = ALL b=8 quantized weight entries (every layer
matrix row and bias), sorted: s_1 ≤ … ≤ s_N (lattice integers,
units of 1/256; N = the entry count). **Both sides encode the
IDENTICAL bag.** The position payload (which weight goes where)
is OUT OF SCOPE ON BOTH SIDES by construction — the P-W1
permutation wall is not smuggled back into either account; the
addendum's acceptance is bag-vs-bag and this prereg freezes
exactly that comparison. The sort itself costs ~nothing to
transmit (the sorted sequence is a function of its index).

## The baseline (gap-entropy of the same bag)

L_gap = ceil(B_gap / 8) with
B_gap = count_bits + grid_bits(2) + header(8)
      + min_bits(s_1 at the declared grid) + gap surprisal bits,
gaps d_i = s_{i+1} − s_i (nonneg lattice ints), priced by the
imported integer-surprisal product form (empirical first-order
surprisal of the gap multiset — the declared generic coder).
min_bits = ceil(log2(grid range in lattice units)).

## The scheme (few-parameter quantile function Q + exact residuals)

L_scheme = ceil(B_scheme / 8) with
B_scheme = count_bits + grid_bits(2) + header(8) + choice_bits(4)
         + param_bits(Q) + residual surprisal bits,
u_i = i/(N+1); Q̂(u) = lattice-round(Q(u)) (the P-N4
quantized-forward discipline: Q's raw output may be rational or
float, its TRANSMITTED face is lattice-rounded — 0 bits, a scheme
constant); residual e_i = s_i − Q̂(u_i), an exact lattice integer.
Variants (13 → choice_bits = 4):

1. **spline-CDF** k ∈ {2,3,4,5,8}: knots at uniform levels
   p_j = j/(k+1) with values v_j = s_{ceil(p_j·N)} (deterministic
   empirical quantiles, exact ints; endpoints s_1, s_N included →
   k+2 knot values); Q = piecewise-linear interpolation (exact
   rationals). Skipped if k+2 > N. param_bits = (k+2)·min_bits.
2. **mixture-of-Gaussians** m ∈ {1,2,3}: fit by moment matching
   (m=1) or deterministic quantile-split-init Lloyd (20 iterations,
   no RNG) on floats; params quantized to DECLARED grids (the
   P-N4 discipline): means → 1/256 lattice values priced min_bits
   each (clipped to the grid, clip count recorded); sigmas → the
   declared set {1/8, 1/4, 1/2, 1, 2, 4, 8} (7 values → 3 bits
   each); weights → multiples of 1/16 ((m−1) free weights × 4
   bits). Q(u) = mixture quantile via deterministic bisection on
   the mixture CDF (math.erf), lattice-rounded. Floats live ONLY
   on this declared compute path; the value path (residuals,
   knots, gaps) raises on floats.
3. **step-pieces** p ∈ {1,2,4,8}: p equal bins of u; piece value
   c_b = lattice-round(mean of the bag values whose u_i falls in
   bin b); empty bins take value 0 (decoder-known). param_bits =
   p·min_bits.
4. **full-lookup** (CONTROL ONLY, excluded from the scheme's floor
   min — the addendum's "g = table = no win by construction"): cost
   = the values' own empirical surprisal, 0 params. Recorded per
   net; a lookup < L_gap anywhere is a recorded finding (expected
   never).

The scheme's floor = min over variants 1–3 (the few-parameter
families). All variant fits are deterministic (no RNG anywhere).

## Pricing discipline (frozen; both sides symmetric)

Residual AND gap pricing = empirical integer surprisal (the
imported product form), **generous-to-the-scheme on BOTH sides
symmetrically**: neither side charges its empirical distribution
table. A strict symmetric accounting is ALSO computed and
reported (table_bits = D·min_bits + D·count_bits for D distinct
symbols, charged to each side's own stream): L_scheme_strict,
L_gap_strict. The BARS adjudicate on the generous accounting
(frozen); any W verdict is reported WITH its strict status — a
generous win that inverts under strict accounting is recorded as
such (it cannot be claimed as storage-positive alone).

Symmetric constants (charged to both sides, they cancel):
count_bits = ceil(log2(N+1)); grid_bits = 2; header = 8.
Scheme-only: choice_bits = 4 (conservative — generous-to-baseline).

Declared grids (4 → 2 bits): [−1,1], [−2,2], [−4,4], [−8,8] in
value units (512/1024/2048/4096 lattice units → min_bits
9/10/11/12). The encoder picks the smallest covering grid; a bag
outside [−8,8] fails loudly (crash-grade — the family declaration
does not cover it).

## Bars (frozen)

Fight set: the 22 TRAINED non-const nets (the 14 const_tags
excluded; random-const nets are context only, never bars).
Win: L_scheme < L_gap (bytes, strict).
**W-Q fires iff ≥ 8/22 fight nets win. K-Q fires iff ≥ 15/22
unbeaten.** MIXED otherwise. Per the addendum: a win anywhere at
toy scale = the programme's first storage-positive candidate
(subject to the strict-accounting reporting above); a null closes
the position-blind scheme definitively.

## What predicts winners (the addendum's reporting requirement)

Per net, record: N, distinct-value count, value surprisal bits,
gap surprisal bits, best variant family, L_scheme, L_gap, strict
both, win, margin. The report carries one analysis line on what
distinguishes winners if any exist (heavy tails? mixture
structure? dead-unit spikes?).

## Controls (frozen)

- P-BAG: the bag is recomputed by a second, differently-ordered
  traversal; Counters must match.
- P-RECON: rebuild the bag from (variant, params, residuals);
  byte-equal serialization against the original sorted bag.
- RED-residual: a corrupted residual must break the rebuild.
- RED-float: a float on the value path raises.
- P-CONST: the 14 trained const tags reproduce (imported
  convention); random-const = context.
- P-GAPNEST: the lookup control never beats L_gap (recorded;
  a violation is a finding, not a crash).
- P-DET: full production ×2, byte-identical serialization.
- Smoke hand pins (frozen below) must pass before production.

## Frozen hand pins (pencil-verified 2026-11-22)

Pin bag S = [−256, 0, 0, 256] (values −1, 0, 0, 1), N=4, grid
[−1,1] (min_bits 9), count_bits 3:

- HC-Q1 baseline: gaps {256:2, 0:1} → NR=27, DR=4 → 2.755 bits;
  B_gap = 3+2+8+9+2.755 = 22.755 → **L_gap = 3 bytes**.
- HC-Q2 spline k=2: knots [−256, 0, 0, 256]; residuals
  {−154:1, 0:2, 154:1} (u=1/5: Q̂=−102; u=2/5,3/5: Q̂=0; u=4/5:
  Q̂=102) → NR=256, DR=4 → 6 bits; B = 3+2+8+4+36+6 = 59 → **8
  bytes**.
- HC-Q3 step p=1: constant c = 0; residuals {−256:1, 0:2, 256:1}
  → 6 bits; B = 3+2+8+4+9+6 = 32 → **4 bytes**.
- HC-Q4 scheme floor on the pin bag: **4 bytes, best variant =
  step-p1** (spline k≥3 skipped: k+2 > N; step p=2: 43 bits → 6;
  p=4: 53 → 7; p=8: 87 → 11).
- HC-Q5 lookup control: value surprisal 6 bits; B = 23 → **3
  bytes; no lookup win** (3 ≥ 3, tie).
- HC-Q6 RED-residual fires; HC-Q7 spline determinism (double eval,
  identical residuals); HC-Q8 mixture m=1 structural (residuals
  lattice ints, byte-equal rebuild, params priced min_bits+3).

## Cost + launch

Seconds-class (36 nets × 13 deterministic fits on bags of ≤ a few
hundred values). Launch (registered):
`cd audits/pq-sorted-bag-quantile && nice -n 19 python3 executor.py
> run-output-pq.txt 2>&1` (direct redirect; 0-byte output until
exit is normal). Exit 0 clean / 1 control failure / 2 crash
(executor-CRASH.txt). Output gate: results + report wc -l ≤ 150.

## DATED PRE-RUN AMENDMENT 2026-11-22 (before the registered run
## fired; three corrections, all conservative for any win claim;
## pencil pins recomputed by hand)

1. **min_bits off-by-one:** a grid spanning R lattice units has
   R+1 representable values, so min_bits = R.bit_length() —
   [−1,1] → 10 bits (not 9), …, [−32,32] → 15. The committed
   table's 9/10/11/12 was off by one.
2. **The baseline folds the minimum value into the gap stream as
   an offset from grid_min** (single-stream gap-entropy: one
   empirical-surprisal stream of N nonneg lattice ints =
   [s_1 − grid_min, s_2 − s_1, …]): the identical coder machinery
   on both sides, no mixed fixed/surprisal pricing, and STRICTLY
   STRONGER than the committed fixed-width-min version
   (conservative for the scheme).
3. **The declared grid set is SIX power-of-two grids** [−1,1],
   [−2,2], [−4,4], [−8,8], [−16,16], [−32,32] (GRID_BITS = 3):
   the corpus range probe found b=8 values spanning
   [−24.66, +12.95] — the committed four-grid set does not cover
   the corpus. A bag outside [−32,32] fails loudly
   (crash-grade).

**Corrected pencil pins** (hand bag S = [−256, 0, 0, 256], N=4,
grid [−1,1] → min_bits 10, count_bits 3, GRID_BITS 3):

- HC-Q1 baseline: gap stream [0, 256, 0, 256] → counts
  {0:2, 256:2} → NR=256, DR=16 → 4 bits; B = 3+3+8+4 = 18 →
  **L_gap = 3 bytes**.
- HC-Q2 spline k=2: knots [−256, 0, 0, 256]; residuals
  {−154:1, 0:2, 154:1} → NR=256, DR=4 → 6 bits; B =
  3+3+8+4+40+6 = 64 → **8 bytes**.
- HC-Q3 step p=1: piece 0; residuals {−256:1, 0:2, 256:1} → 6
  bits; B = 3+3+8+4+10+6 = 34 → **5 bytes**.
- HC-Q4 scheme floor: **5 bytes, best = step-p1** (tb 28 + 6 =
  34 bits; mixture m=1: tb 31 + 8 = 39 → 5 bytes, loses the
  tie-break; spline k ≥ 3 skipped, k+2 > N; step p=2: 46 → 6;
  p=4: 58 → 8; p=8: 98 → 13).
- HC-Q5 lookup control: B = 3+3+8+4+6 = 24 → **3 bytes; no
  lookup win** (3 ≥ 3; strictly more bits than the baseline's
  18).
- HC-Q8 mixture m=1 (moment fit: mean 0 → lattice 0; sigma
  ≈ 0.707 → declared 1/2): Q̂(u) = round(256·½·Φ⁻¹(u)) → preds
  [−108, −32, 32, 108] → residuals {−148:1, 32:1, −32:1,
  148:1} → 8 bits; B = 3+3+8+4+13+8 = 39 → **5 bytes**;
  pbits = 10+3 = 13.
- HC-Q1s strict accounting (reported, not barred): gap table
  D=2 → 2·10+2·3 = 26 bits → strict B = 44 → 6 bytes.
- HC-Q6 (RED-residual), HC-Q7 (determinism double-eval) as
  committed.

The fit procedures (empirical-quantile knots; moment matching;
quantile-split-init hard-Lloyd, 20 iterations, no RNG) are part
of the FROZEN family definitions — the floor is over the declared
families with the declared fits (the P-N4 seeded-Adam precedent).
