# WP-PW1 — the weight-curve scheme AS STATED (H036 P-W1) — PREREGISTRATION (write-first, frozen BEFORE any run)

Worker lane, fired by the orchestrator 2026-11-23 per
`oversight/USER-ADDENDUM-2026-11-23-weight-curve-scheme.md` (BINDING:
the user's EXACT slice→order→fit→restore→acceptance scheme, its own
preregistered lane, NOT diluted into any generic g(layer-index)
family) and `hypotheses/H036-weight-curve-slice-order-fit.md`. All
results PROVISIONAL (§18/§28) until the orchestrator adjudicates.
Binding conventions INHERITED VERBATIM from
`audits/wp-harness-protocol/skeleton.md` (the frozen harness, commit
2c0be62 + executor 176bef9): box B = [−2,2]², the overlay-vertex
certified-error instrument (exact rational; a float in a value path
raises), the q_b census tie rule, per-layer empirical-entropy
accounting (ideal arithmetic coding, cost-model reals declared),
the frozen exp-024 census corpus rebuilt via the IMPORTED
`experiments/exp-024-trained-net-scale-probe/census.py` (never
re-transcribed), and `results-wph.json` as ROW ZERO. The loader,
instrument, and accounting are COPIED VERBATIM from the frozen WP-H
executor; any divergence from row zero on the reproduction controls
is a KILL (control T0 below).

**Plain-language question (§30 rule 22):** if we cut each trained
network's weight matrices into small pieces, arrange the pieces in a
cleverly chosen order, and store a simple curve through the ordered
pieces plus the leftover errors, is that ever SMALLER — at certified
function error ≤ 1/16 on the box — than just entropy-coding the
pieces directly? **Goal property: STORAGE; scale: the trained toy
corpus** (the frozen exp-024 census population, 36 trained + 9
random controls). **Unit test (rule 21):** the answer kills or
confirms the user-ordered H036 lane's approximate core at toy
scale, either way changing the frontier map (the falsifier firing
is the recorded success); the run also banks the P-W3 datum
(greedy-vs-optimized ordering gap, measured) and the bimodality
diagnostic (do SOME nets admit cheap curves?).

**H032 ledger honesty (declared before the run):** the bake-off's
predictor-negative law predicts this arm likely FAILS at toy scale.
The predicted failure mechanisms, both frozen and MEASURED here:
(M1) the ORDER is per-net information — a chosen Hamiltonian path
must be transmitted (⌈log₂(n!)⌉ bits), and at n ≈ 19–25 parameters
that alone (≈ 62–84 bits ≈ 8–11 bytes) exceeds the whole baseline
floor (median 7 bytes at the 1/16 gate); (M2) the curve families
have coefficient counts comparable to the per-layer slice counts
(n_ℓ ≤ 4), so the curve cannot win information-theoretically at
this granularity. The scientific deliverable is the DECOMPOSITION
(order bytes vs curve bytes vs residual bytes vs baseline bytes,
per net, per family) + the bimodality diagnostic + the P-W3 gap —
the honest answer may be "dead at toy scale, mechanism measured";
either way the record changes the lane's next decision (P-W2's
gauge-fix twist becomes the only live continuation at toy scale,
or the lane parks until the real-net corpus exists).

## 1. The scheme, instantiated verbatim-faithfully (H036 §"The scheme")

1. **Slice** — two granularities, both declared in the addendum:
   - **Arm S (1×1 blocks, scalars):** every weight AND bias of the
     net is a point in the shared space ℝ¹; one ordered sequence of
     n = #params (19/20/25) scalar slices per net.
   - **Arm C (columns):** per layer ℓ, the columns of W_ℓ as points
     in ℝ^{fan-in(ℓ)} (layer-1: 2 points in ℝ^{h1}; layer-2: h1
     points in ℝ^{h2}; layer-3: h2 points in ℝ¹). One curve per
     layer. Biases (b1, b2, b3) are NOT matrix pieces: they ride the
     baseline per-layer entropy accounting at the same b, charged
     into the arm's bytes (declared; the alternative — bias columns
     — is noted for the scale-up leg).
2. **Order** — the explicit solvable problem: given the slice points
   and the Euclidean metric d, find the Hamiltonian PATH (open,
   direction fixed by a declared tie rule) minimizing total path
   length L = Σ d(p_{π(i)}, p_{π(i+1)}).
   - **Baseline orderer:** greedy nearest-neighbor from EVERY
     possible start point; keep the best (the addendum's named
     baseline).
   - **Optimized orderer:** exact shortest Hamiltonian path by
     Held–Karp subset DP when n ≤ 14 (arm C: n ≤ 4, exact by
     brute force over permutations); for n > 14 (arm S, n = 19–25)
     the optimized orderer is 2-opt improvement from the greedy
     solution until no improving 2-move exists (local optimum;
     the optimality account is exact-below-14 / local-above,
     declared). The **greedy-vs-optimized gap is MEASURED**: path
     lengths, and — the byte-level question — final arm bytes at
     the gate under each orderer (does ordering effort ever pay in
     bytes?).
   - **Tie rule (frozen):** points are compared by their exact
     rational tuple (lexicographic) — the DP/2-opt/greedy iterates
     in a deterministic order, so the produced permutation is a
     deterministic function of the slice multiset. Direction:
     the permutation is canonically oriented lexicographically
     (the reverse path costs the same L; one orientation is
     transmitted, no direction bit).
3. **Approximate** — explicit g(index)→slice families through the
   ordered sequence (index mapped to t = i/(n−1) ∈ [0,1], n ≥ 2;
     the n = 1 degenerate layer keeps its single point as a
     constant):
   - **G0** constant per slice-dimension (1 coefficient);
   - **G1/G2/G3** polynomials degree 1/2/3 (2/3/4 coefficients);
   - **K2/K3** piecewise-linear splines with 2/3 interior knots at
     FIXED declared positions (t = 1/3, 1/2 for K2; t = 1/4, 2/4,
     3/4 for K3), LSQ-fit;
   - **T3** the "tiny MLP" family at toy scale, instantiated as a
     fixed code-resident nonlinear basis (3 tanh features
     tanh(9t−4.5), tanh(4t−2), tanh(2t−1); declared seeds, never
     transmitted) + LSQ rational readout — the trained-MLP family
     itself is DEFERRED to the scale-up leg (at n ≤ 25 a trained
     MLP has more free parameters than the data; it cannot win at
     toy scale — declared, not measured to death here).
   All LSQ fits are solved EXACTLY in ℚ (normal equations over
   Fractions via Gaussian elimination, pivoted); the fitted
   coefficients are then quantized with the SAME q_b rule as the
   data (transmitted symbols).
4. **Restore** — the decoder receives: the arm tag + family +
   orderer (code-resident enums, zero bytes — declared, the P7
   architecture-tag precedent), the permutation (charged:
   ⌈log₂(n!)⌉/8 bytes, cost-model real via lgamma, declared), the
   quantized curve coefficients (charged: per-layer/dim empirical
   entropy of the coefficient symbols, b-grid), and the quantized
   residuals r_i = w_i − ĝ_b(t_i) (charged: empirical entropy of
   the residual symbols at the SAME b). The reconstructed net is
   built from exactly these rationals (quantized coefficients +
   quantized residuals; biases per arm C rule) — every value path
   exact, certified error measured by the frozen instrument on
   EVERY candidate. Exactness is NOT claimed here (no exact-residual
   add-on in P-W1); the P-M1/H031 integer packing for exact
   restoration is the scale-up leg's clause, noted in the report.
5. **Acceptance** — certified function-level error ε_cert on B vs
   parameter budget (bytes), per net: the arm's bytes*(1/16) = min
   over the residual/coefficient sweep b ∈ {0..10} of arm bytes
   s.t. ε_cert ≤ 1/16 — ALWAYS against row zero's bytes*(1/16)
   (the per-slice entropy-coding baseline, results-wph.json) AND
   against the degenerate lookup-table g (g = table = transmit the
   slice values themselves = row zero's accounting; B4 control
   verifies the equivalence to declared tolerance).

## 2. Frozen bars + controls

- **B1 (the headline falsifier):** does ANY (granularity × orderer ×
  family) arm achieve bytes*(1/16) < row-zero bytes*(1/16) on ANY
  corpus net? NO net ⇒ the approximate core is DEAD at toy scale;
  the death is recorded with its mechanism decomposition (which
  cost term dominates), H032's boundary law extends across the
  ordering axis, and the lane's toy-scale continuation narrows to
  P-W2. ANY net ⇒ bimodality: characterize the winner nets and the
  cheap features that predict them (arch, #params, #lines, baseline
  floor) — recorded either way.
- **B2 (bimodality diagnostic, the perm-free counterfactual):**
  ignoring the permutation charge (clearly-labeled DIAGNOSTIC, not
  an arm — the transmitted-order cost is NOT waivable in any arm),
  is the best (family, b) residual+coefficient byte cost below the
  baseline symbol cost at the gate for ANY net? This is the
  "cheap-curve" signal that survives to P-W2 (where the canonical
  order is code-resident and genuinely free); per-net values
  reported.
- **B3 (P-W3 datum):** per net × granularity: greedy path length
  vs optimized path length; greedy-ordered arm bytes vs
  optimized-ordered arm bytes at the gate. Honest verdicts: "greedy
  suffices" recorded if the gap never changes bytes.
- **B4 (degenerate table = row zero):** the lookup-table arm's
  byte accounting must reproduce row zero's per-layer entropy
  accounting at the same b (identity of symbol multisets — checked
  exactly, not to tolerance) on 3 declared nets, and the T0
  reproduction control below re-verifies the baseline sweep.
- **T0 (row-zero reproduction):** recompute the full baseline sweep
  for 3 declared nets (pwl3-a0-s0, fold-a1-s1, rnd-a2-s0) and match
  results-wph.json byte-for-byte on err and ent_bytes at every b.
- **RED-permutation:** replacing the computed order with a fixed
  wrong permutation (declared: reverse) must change the arm's
  residual symbol multiset (or the arm is vacuous — flagged).
- **RED-instrument:** the frozen RED controls from WP-H (dropped
  overlay → error changes; corrupted eval → error changes; float in
  a value path → raises) re-run in THIS executor before the
  registered run.
- **Determinism:** the smoke battery and the full production
  computation each run TWICE in-process, byte-identical (P7
  precedent); production write round-trip clean.
- **Value-path guard:** floats appear ONLY in cost-model reals
  (log2/lgamma bytes), the path-length diagnostics (float
  reporting of exact quantities), and display. Any float reaching a
  reconstruction/certification path raises.

## 3. Registered populations + runtime

- 36 trained + 9 random, all nets, both arms, both orderers, all
  families (G0/G1/G2/G3/K2/K3/T3), sweep b ∈ {0..10}. Estimated
  ~10⁴ certified-error calls; the instrument is pure exact-rational
  evaluation (overlay-vertex scan); expected wall minutes at nice 19,
  ONE process. If the wall exceeds ~2 h the run aborts and the arm
  list is pruned by a DATED skeleton amendment (never silently).

## 4. Frozen predictions (both ways, before the run)

- P-A (expected, per H032): B1 fires for ALL nets — arm S by M1
  (perm ≈ 8–11 bytes > baseline floor ≈ 7), arm C by M2
  (coefficients ≈ data). The decomposition + B2/B3 are then the
  deliverables.
- P-B (the surprise that would confirm the lane): some trained net
  where B1 does NOT fire — then bimodality is real at toy scale and
  the cheap-curve predictors go to the scale-up leg with a measured
  witness.
- Either outcome changes a decision (the lane's continuation rule:
  P-A ⇒ P-W2 becomes the only toy-scale continuation + the
  real-net leg is parked on corpus availability; P-B ⇒ the lane
  promotes a measured bimodality law).

## 5. DATED PRE-RUN AMENDMENTS (skeleton amendments BEFORE any run; the L-W3 precedent)

- **[2026-11-23, amendment 1 — T3 basis rationalization]:** the
  tanh feature values are not rational; the code-resident basis is
  therefore the float64 tanh values ROUNDED to the fixed grid
  2^16 (F(round(tanh(·)·2^16), 2^16)). The rounding grid is
  code-resident and deterministic; the decoder recomputes the same
  rational features, so no float ever reaches a reconstruction or
  certification path (the value-path guard applies downstream of
  the basis). Family semantics otherwise unchanged.
- **[2026-11-23, amendment 2 — arm-S optimized orderer is EXACT by
  closed form]:** for scalar slices under the L1 distance the
  optimal Hamiltonian path is the SORTED order (any path visits
  both extremes, so L ≥ max − min; a monotone path achieves it) —
  the arm-S optimized orderer is the sorted order with the
  range bound CHECKED (L_sorted == max − min asserted), a strictly
  stronger optimality account than the frozen 2-opt route. The
  Held–Karp route (n ≤ 14) stays implemented and smoke-checked
  against brute force; 2-opt remains the declared fallback for
  vector slices with n > 14 (unused on this corpus, where arm C
  has n ≤ 4 and is exact by brute force).
- **[2026-11-23, amendment 3 — declared metric]:** the slice
  distance for ALL arms is the L1 (Manhattan) distance on the
  slice vectors — exact rational on ℚ-valued slices, a true metric
  (the Euclidean sqrt is not rational-exact; L1 is declared in its
  place). Scalar L1 = |Δ|. The orderers optimize total L1 path
  length.

## 6. DATED POST-RUN CORRECTION (2026-11-23, amendment 4 — perm-byte unit bug, caught in adjudication AFTER run 1)

Run 1 (start Sun Nov 22 19:19:58 CET 2026, wall 56.5 s, 401 checks
0 fails) is PRESERVED VERBATIM as `results-pw1.run1-permbug.json` /
`run-output-pw1.run1-permbug.txt`, but its WITH-PERM bars are
INVALID: `perm_bytes` divided `lgamma(n+1)` (natural log of n!) by
`log2(2)` = 1.0 instead of `ln 2` = 0.6931 — the permutation was
charged in natural-log bits, ~30% under (n=19: 5 bytes charged,
8 correct; n=25: 7 vs 11). The single run-1 B1 "hit"
(trained/bump-a0-s1, 6 vs 7 bytes) is an ARTIFACT of exactly this
undercharge (correct: 9 vs 7). The B2 perm-free diagnostic and the
B3 path-length gap are UNAFFECTED (perm-free by construction /
no perm in path lengths). FIX: `perm_bytes(n) =
ceil(lgamma(n+1)/ln(2)/8)` (float cost-model real, declared, same
class as entropy log2), plus the missing smoke hand-cases
(perm_bytes(2)=1, perm_bytes(19)=8, perm_bytes(25)=11) that would
have caught the bug pre-run. The registered run is REPEATED with the
fixed executor; the re-run's bars supersede run 1's. Arm-C layer
perms (n_l ≤ 4) are unchanged by the fix (1 byte either route).
