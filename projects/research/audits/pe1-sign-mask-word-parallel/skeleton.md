# P-E1 — sign-parallel word-op evaluation — PREREGISTRATION
# (frozen BEFORE any run; orchestrator-drafted, lane-executed per
# the four-consecutive-launch-death protocol note below)

Lane: audits/pe1-sign-mask-word-parallel/. Executor implements THIS
file exactly; results are PROVISIONAL (§28) until the orchestrator
adjudicates. Unit class: batch probe, NO λ number (§30 rule 23).
Drafted first-hand by the orchestrator 2026-11-22 after four lane
launch deaths; the executor lane is the SECOND HAND on this draft:
it must REPORT any discrepancy/objection it finds (first-class,
dated), not resolve it unilaterally, and may refuse to run a
protocol it can show incoherent.

## 0. Plain-language question (§30 rule 22)

Can a small ReLU network be evaluated at a 64-point input grid
EXACTLY, with a data-independent (branch-free) operation budget, by
packing the 64 sign-tests of each wall into one machine word à la
chess bitboards — and under a declared op model that prices both
paths in the same units, does that word-parallel pass ever beat the
standard per-point evaluation? Goal property: COMPUTE. Scale: toy
(small-integer [2,2,2,1] and [2,3,3,1] nets; 8×8 grid on [−4,4]²).

Source: user idea 2026-11-22 §P-E1 (sign-parallel evaluation;
oversight/USER-IDEA-2026-11-22-bitboard-encoding.md, the AlphaZero
bitboard analogy), ingested at
oversight/INGEST-2026-11-22-bitboard-encoding.md with the BINDING
constraints: the word-op vs exact-rational accountings are NEVER
mixed in one comparison; the slot is THIN (BNN/XNOR own
word-parallel but approximate; OpenBox/MPC own exact but not
word-parallel) — this probe is an op-model boundary datum, not a
strand-bearer.

## 1. Declared op model (binding; both paths priced in the SAME units)

- A WORD-OP is one of {AND, OR, XOR, NOT, shift, add, subtract,
  compare} on an unsigned 64-bit integer: 1 op each.
- A BIG-INT op on a b-bit integer costs ⌈b/64⌉ limb-ops (the P-M1
  packed multiply is priced this way — the H031 compute side was
  explicitly unclaimed until a declared model existed; this is
  that model).
- A SCALAR op is one exact-Fraction or exact-integer
  {add, subtract, multiply, divide, compare}: 1 op each, counted
  PER POINT where the path processes points individually.
- Control flow (branches) is counted as the ops it actually
  executes in the WORST case over the instance class; a
  data-independent budget means the worst case equals the every
  case (branch-free). Per-point branches therefore make a path's
  budget data-dependent by construction.
- Sign-tie convention (binding): a grid point exactly ON a wall
  counts as s = 1 (pre-activation ≥ 0 ⇒ ReLU active side). RED-F1
  polices this.

## 2. The three evaluation paths (all EXACT; byte-identity required)

- **P-base** (the baseline): standard per-point layer-by-layer
  evaluation — for each of the 64 points: per layer ℓ, per unit u:
  the dot product (ops = fan-in multiplies + adds) + ReLU compare;
  final affine. Op count = 64 × Σ_ℓ,u (2·fan_in(ℓ,u) + 1) + 64 ×
  out-ops. Entirely scalar ops; data-dependent ONLY through ReLU
  compares (uniform: the formula is the worst case).
- **P-word** (the bitboard path): per LAYER ℓ and unit u, the 64
  pre-activation values are first obtained (this cost is shared
  with P-base logic — see the honest accounting note), then the 64
  sign bits are packed into one u64 by ONE branch-free compare
  per 64-bit PACKED word IF the values are integers packed 64-at-a-
  time (two's-complement trick: cmp-mask), else per-point packing
  (declared: integer pre-activations allow the packed compare; the
  packing itself = 1 shift+or per point). Cell/region masks = ANDs
  of wall masks (word-ops). OUTPUT = per located cell, the affine
  read on member points (scalar ops, per point) — the chess
  "masked affine read" does NOT become word-parallel for free in
  the plain model; the uniform-budget falsifier lives HERE.
- **P-packed** (the P-M1 synthesis): all 64 points' x-vectors
  packed into ONE big integer X with digit spacing per the P-M1
  lemma (b ≥ 2nW̄x̄+1, K ≥ n sharp — H031); per layer ONE big-int
  multiply P(W_ℓ)·X gives all 64 pre-activation vectors at digit
  slots; ReLU is the PROVED obstruction (H031 Lemma 3: no
  single-multiply window op) ⇒ per-point digit reads + sign
  tests + repack (scalar + word ops); price big-int multiplies at
  limb-ops. This path's honest cost = per-layer multiply(limbs) +
  the ReLU tax (64 × units per layer).

Byte-identity: all three paths must produce byte-identical output
tuples on every instance (canonical serialization, the P-M1
convention).

## 2b. DATED PRE-RUN CORRECTION (the executor's second-hand finding, 2026-11-22, before any run)

Executing the frozen §2 against the frozen §3 grid exposes an
incoherence in the draft: the grid points x_k = −4 + 8k/7 are
FRACTIONS, so every pre-activation is a Fraction — which forecloses
BOTH word-parallel mechanisms (§2 P-word's packed compare requires
integer values in the packed word; §2 P-packed's P-M1 multiply is an
integer-arithmetic lemma). As it stood, P-word's declared "IF the
values are integers" branch would never fire and P-packed was
ill-defined on this instance class. Correction (sign-preserving,
exact, committed BEFORE any run):

- **Integer pipeline:** evaluate at scaled coordinates x′ = 7·x ∈
  {−28, −20, …, 28} (integers), with per-layer scaled biases 7·b_ℓ
  for hidden layers and 7·b_out at the output (per-net amortized
  precomputation, not per-point). Induction: z₁′ = W₁x′ + 7b₁ = 7z₁
  ⇒ h₁′ := ReLU(z₁′) = 7h₁ (integer); z₂′ = W₂h₁′ + 7b₂ = 7z₂ ⇒
  h₂′ = 7h₂; y′ = W₃h₂′ + 7b₃ = 7y. All values integer, all sign
  tests on integers (same tie convention: s = 1 iff z′ ≥ 0), and
  y = y′/7 exactly. Byte-identity now required across FOUR paths:
  P-base (unchanged: direct Fraction evaluation at the original
  grid, §8's hand count 56 stands), P-word, P-packed (both on the
  integer pipeline, each carrying the honest final ÷7 in their op
  counts), and the direct Fraction oracle.
- **P-word sign packing (declared):** per layer, per unit: the 64
  integer pre-activations are computed per point (scalar ops,
  shared with P-base logic); packed into one big word (2 word-ops
  per point: digit-shift-mul + or); offset-add of the spread
  constant (1 big-int op, limb-priced); sign-bit gather by the
  halving fold (⌈log₂ 64⌉ = 6 shift+and+or rounds, limb-priced) →
  ONE u64 wall mask. Cell masks = word ANDs. The chess table-read:
  per FULL sign-pattern cell (≤ 2^{#hidden-units} cells), the
  composed affine coefficients are precomputed per net (amortized,
  counted honestly as per-net work), and the per-point output =
  the located cell's affine read (2 mul + 2 add in 2D).
- **P-packed (declared):** pack all 64 points' x′-vectors into one
  big integer with per-digit spacing b ≥ (max digit-sum bound,
  derived and numerically verified per instance; RED control:
  under-declared b must corrupt); per layer ONE big-int multiply
  P(W_ℓ)·X yields all 64 pre-activation vectors at digit slots
  (limb-priced); ReLU = the H031-proved single-multiply
  obstruction ⇒ per-point per-unit digit read + sign test +
  write-back (the ReLU tax, counted); repack between layers.
- §4 bars, §5 kills, §6 REDs are UNCHANGED; RED-F1's tie instances
  exist on the integer grid (e.g. the hand-case net's diagonal
  points, where z₁′ = x′₁ − x′₂ = 0 exactly).

## 3. Frozen instance set (declared before any run)

- Generator: the P-M1 lane's LCG idiom (audits/
  pm1-integer-packing-probe/executor.py, copied with dated
  provenance — never imported).
- Architectures: 64 instances of [2,2,2,1] (seed base 1000+idx) and
  32 of [2,3,3,1] (seed base 2000+idx); integer weights and biases
  uniform in [−3, 3].
- Grid: 8×8 points at coordinates x_k = −4 + 8k/7, k = 0..7
  (exact Fractions), on the frozen box [−4,4]².
- Expected instance-file: 96 instances, each with net + grid;
  determinism: regenerating twice gives byte-identical
  serialization.

## 4. FROZEN both-way bars (never shopped)

- **Bar A — EXACT-UNIFORM: REGISTERS if** all three paths are
  byte-identical on 96/96 instances AND the P-word location stage
  (sign masks + cell ANDs) has a data-independent worst-case op
  budget under the §1 model. The user's registered falsifier ("no
  uniform op budget without per-point branches") FAILS to fire.
- **Bar B — WORD-PARALLEL WINS: REGISTERS if** the full P-word
  evaluation (location + output) beats P-base by ≥ 25% on the
  median instance under the §1 op model. **REFUTES if** P-word
  ≥ P-base on the median (the output stage's per-point cost
  swallows the location stage's win).
- **P-packed reported separately**: registers/refutes vs P-base
  on the same 25% median rule, but NEVER pooled with P-word (two
  different mechanisms; the H031 ReLU obstruction predicts the
  ReLU tax dominates at this scale — the measured number is the
  boundary datum).
- Honest middle allowed; headline = median op ratios per path
  pair + the location-stage standalone ratio (the chess analogy's
  core: 64 sign answers for n_walls word-ops).

## 5. KILL falsifiers (any fires ⇒ record KILL, stop)

- **K1:** any byte-identity failure across paths on any instance
  (a genuine path divergence — record the instance, stop).
- **K2:** a RED control fails to fire (see §6) — machinery
  insensitivity.
- **K3:** any op count that is data-dependent for P-word's
  declared-uniform stages (worst ≠ every on a deliberately
  adversarial instance).
- **K4:** any float in a value path (type guard raises — exact
  Fractions/integers only).
- **K5:** determinism failure (regenerate + rerun byte-identical).

## 6. RED controls (must all fire before the registered run)

- **RED-F1 (tie convention):** the hand-case net below, grid point
  exactly ON the layer-1 wall (e.g. x = (1,1) on x1−x2=0 if in
  grid; else the declared 4-point mini-grid): flipping the
  convention (s=1 ↔ s=0) MUST change at least one output on at
  least one tie instance (else the tie case is vacuous — record
  honestly).
- **RED-F2 (mask sensitivity):** XOR-ing one wall's mask with a
  deliberately wrong constant on one instance MUST break
  byte-identity (cell location is load-bearing).
- **RED-F3 (type guard):** feeding a float through a value path
  MUST raise; same for the writer.
- **RED-F4 (op-counter sanity):** P-base's measured count on the
  hand case MUST equal the §2 formula evaluated by hand (counted
  digit-by-digit in the skeleton §8).

## 7. Hand case (orchestrator-verified digit-by-digit before freezing)

Net: W1 = [[1,−1],[1,1]], b1 = (0,0); W2 = [[1,1],[1,−1]], b2 =
(0,0); W3 = [[1,1]], b3 = (0). Points and outputs (hand-verified
through both ReLU layers):
- x = (2,−4): W1x = (6,−2) → h1 = (6,0); W2h1 = (6,6) → h2 = (6,6);
  y = 12.
- x = (−4,2): W1x = (−6,−2) → h1 = (0,0); → h2 = (0,0); y = 0.
- x = (2,2): W1x = (0,4) → h1 = (0,4); W2h1 = (4,−4) → h2 = (4,0);
  y = 4.
- x = (−2,−4): W1x = (2,−6) → h1 = (2,0); W2h1 = (2,2) → h2 =
  (2,2); y = 4.
The executor MUST reproduce these four outputs exactly (all
paths) before the registered run.

## 8. RED-F4 hand op count (P-base, this net, this mini-grid)

Per point: layer 1 unit 1: 2 mul + 1 add + 1 cmp = 4; unit 2: 4.
Layer 2 unit 1: 2 mul + 1 add + 1 cmp = 4; unit 2: 4. Output: 1
mul + 1 add = 2. Per point = 14. Four points = 56 scalar ops.
The measured P-base count MUST equal 56 on this case.

## 9. Honest pre-registration of the expected verdict (allowed; never shopped)

Prediction (from H031's proved laws + the ingest's thin-slot
verdict): Bar A REGISTERS (exactness is achievable; the location
stage is genuinely uniform and word-parallel); Bar B REFUTES for
P-word (the output stage's per-point affine reads dominate — the
bitboard analogy carries the LOCATION, not the EVALUATION); the
P-packed ReLU tax likewise refutes vs P-base at this scale, with
the limb-priced multiply reported as the crossover-relevant
datum. The interesting registered content is then the measured
location-stage ratio + the two failure mechanisms — the exact
op-model boundary datum the ingest ordered.

## 10. Executor + outputs

One script (executor.py), modes --smoke and --production.
Production self-checks: S1 hand case 4/4; S2 RED-F1..F4 all fire;
S3 determinism; S4 byte-identity 96/96 across paths; S5 op-count
formula check per architecture class. Then §4 bars, headline,
surprises. Outputs: results-pe1.json (per-instance op counts per
path, ratios, RED logs, verbatim date stamps), report.md (≤120
lines, verdicts per frozen bars, surprises never silent). Compute:
≤10 CPU-min, ONE process, nice 19; read-only outside this lane;
LCG idiom copied with dated provenance from the P-M1 lane, never
imported.
