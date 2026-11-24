# H038 — joint (slicing × index) selection, the toy-scale leg (arms 3–4) — PREREGISTRATION (write-first, frozen BEFORE any run)

Probe P-J38 (the mother-formulation's unprobed half; H038
`hypotheses/H038-joint-slicing-index-selection.md`; USER LINK
DIRECTIVE umbrella). Fired by the orchestrator 2026-11-22 after
P-Q's close unblocked it ("run P-Q FIRST among open probes").

**Plain-language question (rule 22):** *if the compression itself
chooses HOW to cut each trained network's weight matrices into
pieces — and where on a simple curve to place each piece — does
the whole package (curve + cutting instructions + positions +
leftovers) ever store the net in fewer bytes than entropy-coding
its weights directly?* **Goal property: STORAGE; scale: the
frozen exp-024 toy corpus (36 trained + 9 random), fight set =
the 22 non-const TRAINED nets.** **Unit test (rule 21): either
outcome changes the frontier map — a null closes the
weight-curve family on ALL axes at toy scale; a win opens the
programme's first positive storage lane.**

## The four arms (the H038 record's design; arms 1–2 BANKED)

1. Fixed slicing + chosen order + consecutive indices — BANKED:
   P-W1 (dead: the permutation wall, 0/45).
2. Fixed slicing + gaps (chosen order) — BANKED: P-W1's B2
   diagnostic (the perm-free cheap-curve signal exists only via
   value-sorted orders = the position-blind object, which P-Q
   has now definitively closed).
3. **NEW: restricted LEARNED slicing + consecutive indices.**
4. **NEW: learned slicing + SPARSE integer indices** (the doc's
   index axis).

## The restricted slicing family (frozen; honest toy-scale scope)

Per W-tensor (r×c), an EXACT equal-shape tiling with 1×1
EXCLUDED (the 1×1 slicing is P-Q's measured object, banked K-Q;
re-measuring it in structural order would re-run banked P-W1
arm S — both excluded by declaration, not by silence):

- **rows** (1×c blocks), **cols** (r×1 blocks), **whole**
  (the matrix as one block) — valid tilings only (no remainder
  tiles, no offsets; at toy sizes 2×2, 3×2, 1×3 the offset axis
  is VACUOUS for exact tilings — recorded honestly; strip-width
  interior tiles do not exist at these shapes; the richness of
  the family lives at real-net scale, which is corpus-gated).

Per net: W1 ∈ {rows, cols, whole} (3), W2 ∈ {rows, cols, whole}
(3), W3 ∈ {cols, whole} (rows ≡ whole for 1×3; 2) → **18 slicing
candidates**, **5 instruction bits** (⌈log₂3⌉+⌈log₂3⌉+⌈log₂2⌉).
Biases: ALWAYS the scalar group (one ℝ¹ group of all 6 bias
entries, canonical layer order — the P-W1 arm-C convention), 0
choice bits.

**Groups:** blocks of the SAME shape (same dimension d) from all
tensors form ONE group with ONE curve (the user's shared-space
clause: e.g. W1-rows + W2-rows join in ℝ²). **Order within a
group = the canonical structural order** (tensor order, then
row-major): FREE (code-resident). Binding basis: P-W1 measured
chosen orders are dead (perm wall) and P-W2 measured canonical
orders are curve-neutral — no order is optimized or charged
here (recorded; the order axis is closed at toy scale).

## The curve families (inherited VERBATIM from P-W1)

Fit in the NORMALIZED coordinate s = (t − t₁)/(tₙ − t₁) ∈ [0,1]
(t = the block's integer index; uniform strides are affine
reparameterizations — no loss for polynomials; NONUNIFORM gaps
survive the normalization; tₙ = t₁ ⇒ n_g = 1 ⇒ G0 only):

- **G0** constant (1 coef/dim); **G1/G2/G3** polynomials in s
  (2/3/4); **K2/K3** piecewise-linear splines, basis
  [1, s, (s−k)₊…] with P-W1's FIXED knots {1/3, 1/2} (K2, 4
  coefs) and {1/4, 2/4, 3/4} (K3, 5 coefs).
- **T3 (the tanh basis) is EXCLUDED at this scale** (declared:
  P-W1's own note — at n_g ≤ 9 a trained/basis family cannot
  win information-theoretically; its re-measurement is not this
  unit's question).
- Validity: n_g ≥ n_coefs (else the family is SKIPPED for the
  group — singular normal equations are a loud skip, never a
  silent fit).
- All LSQ fits EXACT in ℚ (normal equations over Fractions,
  pivoted Gaussian elimination).

## Restore + accounting (the P-Q exact-residual discipline)

Per group, family, index map t:
1. LSQ-fit per dimension (exact rationals).
2. **Quantize coefficients to the DATA lattice** (integer
   lattice units, 1/256 of value units — coefficients
   transmitted as plain lattice ints; the natural declared-grid
   choice at this scale; off-range coefficients ⇒ the candidate
   is SKIPPED, counted). Coefficient magnitudes in the
   normalized s-coordinate can reach ~12.6k lattice units, so
   the grid ladder is SEVEN power-of-two grids [−1,1] … [−64,64]
   (GRID_BITS 3; min_bits 10–16; coefficients beyond ±16384 ⇒
   skip).
3. Q̂ᵢ = lattice-round(g_q(sᵢ)); **residuals rᵢ = blockᵢ − Q̂ᵢ
   (exact lattice ints)** → restoration byte-exact ⇒ certified
   function error = 0 ≤ 1/16 trivially (the mother-formulation's
   exactness; P-W1's b-sweep does NOT apply here).
4. Pricing (all exact, the integer-power machinery imported from
   the committed P-Q executor, sha-pinned):
   - int_bits/net = HEADER 8 + SLICE 5 + GRID 3 + Σ_groups
     [FAM 3 + n_coefs·d·min_bits(gv*)] — group sizes are
     DERIVABLE from the slicing + architecture (code-resident,
     0 bits; the P-Q count charge was a symmetric constant on
     both sides, moot there, and is not charged here), where
     the candidate's grid gv* ∈ the seven-ladder is PART OF THE
     JOINT MINIMIZATION (charged 3 bits; a (family, index-map)
     fit is valid at gv* iff its coefficient ints fit gv*'s
     lattice range; the decoder needs gv* before the
     coefficients — so the choice is joint, never per-group).
   - Residual streams: ONE stream per group (all coordinates
     flattened), empirical-surprisal product form (NR, DR) —
     the P-Q generous symmetric machinery, IDENTICAL by
     construction (imported).
   - Arm 4 sparse-index charge: the index map is one of
     C(T, n_g) choices — **charged as the exact integer factor
     C(T, n_g) in the NR product** (log₂ of an integer; no
     float anywhere in the adjudication).
   - L(net, arm) = min j: (Π_NR·Π_C)·2^int_bits ≤ Π_DR·2^{8j}
     — the same fits()/L_of the P-Q run adjudicated with.
5. **Arm 4 = arm 3 + sparse indices:** t strictly increasing in
   [1..T], **T = 10 declared**, FULL enumeration per group
   (C(10, n_g) sequences), meaningful only for n_g ≥ 3 (n_g = 2
   normalizes to s = [0,1] regardless of t — identical fits,
   skipped); **groups with n_g > 6 are arm-3-only** (declared:
   the combinatorial space beyond is the real-net leg's
   alternating MIP; the cap BINDS on this corpus — the n_g = 9
   scalar groups of the h=2 nets and the n_g = 7 bias groups of
   the h=3 nets are arm-3-only, recorded per net in the
   results). The consecutive map is always available at 0
   charge (it is the canonical arm-3 option); every noncanonical
   map is charged the exact integer factor C(T, n_g).
   **Pruning (declared, deterministic):** arm-4 enumeration runs
   only within the top-4 slicing candidates by arm-3 bytes
   (tiebreak: int_bits, then candidate id). This is a frozen
   procedure choice (the P-N4 seeded-family precedent); global
   optimality over the full (slicing × index) product is NOT
   claimed — the family + procedure is the declared object.
6. Per net: L_best = min over (slicing × family × arm) — the
   JOINT objective's first toy instantiation.

## Baseline + bars (frozen)

- **Baseline = ent_bytes_b8** (row zero, results-wph.json, the
  per-layer empirical-entropy accounting at b=8 — the user's
  acceptance clause "ALWAYS against the per-slice entropy-coding
  baseline"; banked, never recomputed here; cross-checked 0
  mismatches against the imported WPH_JSON).
  Asymmetry note (declared): the banked baseline's number
  carries its own WP-H accounting conventions and no header
  byte; the scheme pays a header + all instruction bits. A
  +1-byte baseline sensitivity is reported alongside (at the
  expected ≥ 2× margins it cannot flip a verdict; if any net
  lands within 1 byte, the sensitivity line governs the claim).
- **W-H38:** ≥ 8/22 fight nets with L_best < ent_bytes_b8.
- **K-H38:** ≥ 15/22 fight nets unbeaten. Verdict W-J38 / K-J38
  as in the ladder.

## Controls (frozen)

- **P-BAG:** double traversal of the layers8 (reversed) — the
  bag multiset identical.
- **P-RECON:** decoder-path rebuild (slicing + per-group
  coefficients/indices/residuals → tensors) byte-equal on EVERY
  net; certified_error(original, rebuilt) = 0 on every net (the
  frozen instrument).
- **RED-residual:** a corrupted residual must break the rebuild.
- **RED-float:** any float reaching a value path raises (the
  lat() guard; the only floats are cost-model reals — NONE here:
  the accounting is all-integer products).
- **P-CONST:** the 14 TRAINED const tags reproduce (imported
  machinery).
- **P-DET:** production ×2, serialization byte-identical.
- **Gate:** results + report + run output ≤ 150 lines.
- Exit 0 clean / 1 control failure / 2 crash (executor-CRASH.txt).

## Smoke hand pins (pencil-verified before firing; machine must agree)

- **HC-A (G1 exact line, s-normalized):** blocks [0, 256, 512]
  (lattice), t = [1,2,3] → s = [0, ½, 1] → coefs [c₀, c₁] =
  [0, 512] (lattice ✓), residuals [0, 0, 0] (surprisal 0 bits).
- **HC-B (G1 + gap, quantization path):** same blocks, t =
  [1,2,4] → s = [0, ⅓, 1] → exact LSQ slope 3456/7, intercept
  256/7 → data-lattice-quantized integer coefs [37, 494] →
  g_q(s) = 37 + 494·s → Q̂ = [37, 202, 531] → residuals
  [−37, 54, −19] (all distinct → NR = 27, DR = 1 → 3·log₂3 bits).
- **HC-C (G2 exact quadratic):** blocks [0, 256, 768], t =
  [1,2,3] → s = [0, ½, 1] → coefs [0, 256, 512], residuals all 0.
- **HC-D (K2 exact spline):** blocks [0, 0, 256, 256], s =
  [0, ⅓, ⅔, 1] → coefs [0, 0, 1536, −1536], residuals all 0
  (hand-solved: the 4×4 K2 system at these knots).
- **HC-E (combinatorial charge):** the arm-4 index enumeration
  for n_g = 3, T = 10 yields exactly 120 sequences (C(10,3));
  the NR factor 120 is charged.
- **HC-F (net-level byte pin):** a single ℝ¹ group [0, 256, 512]
  via G1 arm-3: int_bits = 8 + 5 + 3 + 3 + 2×11 = 41 (group
  sizes derivable — no count charge; min_bits at the [−2,2]
  grid = 11 per the P-Q amended convention), residual stream
  all-zero (NR = DR = 1) → L = 6 bytes (exact integer-power
  check: 2⁴¹ ≤ 2^{8·6}).
- **HC-G (degenerate group):** n_g = 1 → G0 only; the block's
  G0 fit = itself; residual 0; coefficients = the block (charged
  min_bits·d — the lookup degenerate row, priced honestly).
- **HC-H (validity skips):** G2 with n_g = 2, K2 with n_g = 3
  → skipped (n_g < n_coefs); never fit.
- **HC-I (placement paths; DATED PRE-RE-FIRE AMENDMENT
  2026-11-22):** all three slicing modes' decoder-path placements
  pinned byte-equal on the hand net (rows/cols/whole). The first
  corpus fire crashed on the whole-mode placement (blk[0][…]
  treated the flat block as a list of rows) — a smoke coverage
  gap in the committed executor; fixed, all paths pinned; the
  crashed attempt wrote no results (clean re-fire; the registered
  run is the re-fire).

## Frozen predictions (both ways, BEFORE the run)

- **P-A (expected, per the ladder's uniform null):** K-J38 — the
  best (slicing × family × index) total stays above ent_bytes_b8
  on ≥ 15 nets. Mechanisms, both frozen: (M1) at n_g ≤ 9 the
  coefficient count (up to 5·d per group) + slicing/family/index
  overheads rival the data; (M2) the P-Q law — residual streams
  after any few-parameter fit stay near-all-distinct, so their
  surprisal ≈ the values' own.
- **P-B (the surprise that would open a lane):** some net wins —
  then the joint slicing axis is the first measured positive:
  characterize the winners (which slicing, which family, arm 3 or
  4) and the cheap predictors; the real-net leg gets a measured
  witness (still corpus-gated).
- Either way the frontier map changes (the record's own
  continuation rule); on P-A the weight-curve family closes on
  ALL axes at toy scale and H038 parks pending the real corpus.

## Cost

Minutes-class (18 slicings × ≤ 4 groups × ≤ 6 families arm-3
+ top-4 × eligible groups × C(10, n_g) arm-4, exact-ℚ fits at
n_g ≤ 9 — estimated 3–6 min wall at nice 19, ONE process,
coexisting with the in-flight H035 per the P-N2..P-Q precedent).
If the wall exceeds ~30 min the run aborts and the family is
pruned by a DATED amendment (never silently).
