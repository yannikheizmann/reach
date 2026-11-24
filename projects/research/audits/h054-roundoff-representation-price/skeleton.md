# H054-P1 skeleton — the certified roundoff price of
# representation: dense net vs canonical region form at matched
# fixed-point precision

Registered 2026-11-23 (embryonic record:
hypotheses/H054-certified-roundoff-representation-price.md; scan
verdict SCOPED-NOVEL, NOVELTY-SCAN-LOG 2026-11-23, batch record 3
of 3). Bars FROZEN at this commit; no instrument exists yet.
Registration precedes the probe per the preregistration
discipline. Fires BEHIND the heavy queue (after the H052-P1
registered fire).

## §0 Registration-time design findings (dated, pre-instrument,
## never silent — the hand-verification pass that preceded this
## freeze)

1. **Matched quantized input isolates the procedure error.**
   Both arms receive the SAME entry-quantized query R_p(x) and
   the ground truth is the exact rational net evaluated AT
   R_p(x): f_true(R_p(x)). The shared input-quantization term
   then cancels from the comparison, and the measured error is
   purely the EVALUATION-PROCEDURE error of each
   representation. (Comparing against f_true(x) instead would
   contaminate both arms with an identical Lipschitz
   input-quantization term and blur the very separation being
   measured.)
2. **"Decoded exactly, only the arithmetic rounded" made
   operational.** Constants (weights; wall forms; terms) stay
   EXACT rationals; every arithmetic OPERATION's result is
   rounded to p fractional bits, half-ulp ties round toward
   +∞ (deterministic R_p). Comparisons (ReLU sign, wall sign)
   are exact tests on the current p-bit value — free and exact.
3. **The branch-jump risk is coefficient-arithmetic-dependent,
   not universal.** With exact constants and per-op rounding,
   a wall comparison flips only when a·x' + b·y' + c lands
   within half an ulp of 0 after rounding — which requires
   non-p-bit constants. Unit/dyadic-coefficient nets (pencil's
   x−y wall: R_p(x') − R_p(y') is EXACT p-bit arithmetic) are
   structurally flip-IMMUNE at every p. The corpus splits:
   6 immune (4 ν-nets, pencil, pencil2 — all dyadic constants,
   asserted by the census) / 3 flip-capable (the trained trio).
   The bimodality law is claimed ONLY for the flip-capable
   class. This sharpens the record's honest risk factor into a
   testable arithmetic dichotomy.
4. **Depth is fixed corpus-wide.** All 9 nets are 2-hidden-layer
   ([2,k1,k2,1]); the "depth law" cannot be measured
   cross-depth on this corpus. Measured honestly instead: the
   accumulation-chain CONSTANT C_dense(net) = E_dense(net,p)·2^p
   vs unit count (the trained trio's wider layers). A
   cross-depth leg (synthetic deeper nets) is a P2 gate, NOT
   claimed at P1.
5. **The no-match fallback is conceded, counted, never silent.**
   The fp location may reject every cell (inconsistent rounded
   signs). Fallback: the EXACT-located cell's term, evaluated in
   fp arithmetic; every fallback counted in the census.

## §1 The unit (§30 rules 21–22)

**Plain-language question:** "Evaluating the same function
through its dense parameter form versus its canonical region
form at the same fixed-point precision: which evaluation path
commits less CERTIFIED rounding error — and is the error
governed by representation structure (accumulation-chain length
vs one-affine-map-after-selection, plus the wall-comparison
branch risk) rather than by the arithmetic alone?" **Goal
property:** COMPUTE (certified accuracy at matched precision —
the compute axis of the REPRESENTATION; exp-024 falsified the
speed leg, this measures the accuracy leg). **Scale:** toy (the
frozen 9-net universe, exact rational ground truth,
minutes-class). **Decision the outcome changes:** whether the
canonical region form acquires a compute property (certified
interior accuracy + a certified boundary protocol = the hybrid)
or is confined to storage/interpretability; the trained-scale
numerical leg stays user-gated either way.

## §2 Frozen universe and machinery (reused verbatim)

The 9 nets of H044's `load_universe()` exactly as in
H049-P1/H051-P1/H052-P1 (loader committed 0eef35b). Region form:
`net_cells` + `cell_terms` (H049) — the same stored (walls +
terms) code objects H052-P1 verifies. Exact ground truth: direct
exact-rational forward evaluation of the true net
(H052-P1's `f_eval`, S0-gated against `cell_terms` per cell).
Grid: 65 × 65 exact rational points over [-2,2]²
(x_i = −2 + 4i/64). Precision ladder p ∈ {4, 8, 12, 16}
(fractional bits). Deterministic rounding R_p: round to NEAREST
multiple of 2^{-p}, ties (half-ulp) toward +∞.

## §3 The two arms' frozen micro-protocols (matched primitives)

- **Entry quantization (shared):** x' = R_p(x) for BOTH arms.
  Certified per-point error:
  E_arm(x) = |f_arm(x') − f_true(x')|, exact rational.
- **Dense arm (per layer):** for each unit: m_j = R_p(w_j·x'_j)
  (per input); s = R_p(m_1 + m_2); v = R_p(s + b); h = v if
  v > 0 else 0 (exact sign test on the p-bit value). The next
  layer consumes the p-bit h's identically; output layer same
  per-op rounding. Constant counts: 2 mults + 2 adds per unit
  + output — the whole chain is the accumulation path.
- **Region arm:** fp point-location with the stored cell/form
  order (first-match, as H052's locate): per form,
  v = R_p(R_p(R_p(a·x'_0) + R_p(b·x'_1)) + c) — 2 mults + 2
  adds, each rounded; exact sign test on the p-bit v. First
  cell passing all forms: its term evaluated as
  R_p(R_p(R_p(t0·x'_0) + R_p(t1·x'_1)) + t2). No-match
  fallback: exact-located cell's term in fp arithmetic (§0.5,
  counted).
- **Census per (net, p):** for every grid point, compare the
  fp-located cell with the EXACT-located cell at the same x':
  FLIP = index mismatch; JUMP = the exact value-jump
  |term_fp_cell(x') − f_true(x')| at flips (0 for continuity-
  matched neighbors). Reported: flip count, jump count
  (jump > 0), max jump, no-match count, and the max grid
  distance-to-nearest-stored-wall among flipped points (the
  hybrid band datum d(p)).

## §4 The measured quantities (FROZEN)

Per net × p: E_dense_max (max certified dense error over the
grid); E_region_max; E_region_interior_max (max over
non-flipped points); C_dense = E_dense_max·2^p and
C_region_int = E_region_interior_max·2^p (the ulp-scaled
constants); the census. Per net: T_max = max |term value| over
cells (the affine-magnitude scale). Expected forms (the laws
tested by the bars): interior region error ≤
(2·T_max + 1)·2^{-p} (one affine map: 4 rounded ops); dense
error with a larger constant growing in unit count; on
flip-capable nets a BIMODAL region profile (interior
O(2^{-p}) vs O(1) jumps) while the dense profile is unimodal.

## §5 Legs (any leg failure = X-H54)

1. **S0 exact-consistency gate:** every positive-area cell's
   term at its vertex-centroid == f_eval (H052-P1's S0 idiom);
   area sums 32 per net.
2. **R_p literals:** hand-derived pins, e.g. R_4(1/32) = 1/16
   (tie → +∞), R_4(3/64) = 0 (3/64 < 1/32), R_4(−1/32) = 0
   (tie → +∞), R_8(257/2^9) = 1/2 (tie up); the battery asserts
   the executor's R_p agrees on all pins.
3. **RED branch control:** on each trained net at p = 4, a
   deterministic fine-grid search (129² points) MUST find ≥1
   flip; at the first found flip: the jump recorded, the dense
   arm's error at the SAME point asserted ≤ 2 × its net-wide
   E_dense_max at the same p (the graceful-degradation
   contrast), and the census must contain that flip.
4. **Immunity assert:** flip count == 0 for pencil, pencil2,
   and all ν-nets at every p (the §0.3 dichotomy; a flip here
   is a finding ⇒ X-path diagnosis first).
5. **Ground-truth float-freedom:** the exact path re-evaluated
   at 5 pinned points must equal the H049/H052 machinery's
   values byte-exactly (both pure-Fraction).
6. **Completeness:** all 9 nets × 4 rungs × 4225 points
   present; no row trimmed; every census field populated
   (no-match count included, even if 0).
7. **P-DET:** fully deterministic; second pass
   byte-identical (timings excluded).

## §6 Bars

- **W-H54 (the decision datum):** the full certified table
  lands with all legs green AND the representation-structure
  laws confirm: (i) the one-affine-map law —
  E_region_interior_max(p) ≤ (2·T_max + 1)·2^{-p} for every
  net at every p; (ii) the accumulation law — C_dense(net) >
  C_region_int(net) for every net at every p, with C_dense
  strictly larger on the trained trio than on the synthetic
  six at matched p; (iii) the bimodality law on the trained
  trio — max jump ≥ 100 × E_region_interior_max at the same p,
  while the dense profile shows no spike (its flip-point errors
  stay within the §5.3 bound); (iv) the census dichotomy —
  zero flips on the immune six. The HYBRID VERDICT follows from
  (i)–(iii): the canonical form acquires the certified interior
  accuracy property + the measured boundary band d(p), and the
  hybrid (dense within d(p) of stored walls, region interior)
  is recorded as the validated compute protocol.
- **K-H54 (the null / park):** the two arms' certified profiles
  are structurally indistinguishable — C_dense(net) ≤ 2·
  C_region_int(net) for ≥ 2/3 of nets at every p, AND no
  bimodality on the trained trio — ⇒ representation does NOT
  govern evaluation accuracy at matched precision ⇒ the
  compute leg stays with exp-024's falsification and the
  region form is recorded as a STORAGE/INTERPRETABILITY-only
  artifact. Park with the null; corpus and instrument freeze.
- **X-H54 (falsifiers):** ANY §5 leg failure; any float in the
  exact/ground-truth path; any silent fallback (no-match
  points not counted); any silent change of precision,
  rounding mode, or micro-protocol; the census missing a
  battery-planted flip. Any X ⇒ no adjudication; diagnose
  first-hand, dated amendment, re-smoke, clean re-fire.

## §7 Smoke (before the registered fire)

pencil + tr-bump-a0-s0 at p ∈ {4, 8}: the S0 gate; the R_p
literals; the RED control (flip search + jump + dense contrast
on the trained net); the immunity assert (pencil); the 5-point
ground-truth recompute; a 25-point error-profile spot recompute
(both arms, hand-recheckable); P-DET two passes on the subset.

## §8 Outputs

results-h054p1.json (per net × p: E_dense_max, E_region_max,
E_region_interior_max, C constants, T_max, census fields,
leg results; P-DET flag) + run output. Adjudication first-hand
from the JSON against these frozen bars; one LEDGER line at
booking; commit message ≤ 3 sentences (rule 23). Minutes-class
CPU; fires BEHIND the heavy queue (after H052-P1's registered
fire), nice 19.

## §9 AMENDMENT-1 (dated 2026-11-23, PRE-INSTRUMENT — no
## executor or run existed at any item below; the amended text
## GOVERNS; the H044/H050/H052 pre-fire amendment idiom)

- **A1 (§5.2 R_p literal corrections — two first-draft pins were
  arithmetically FALSE, caught at executor bring-up by the
  hand-verification pass, dated, never silent).** The corrected
  pin set: R_4(1/32) = 1/16 (tie → +∞); R_4(−1/32) = 0 (tie →
  +∞); R_4(1/64) = 0 (below half-ulp 1/32); R_4(3/64) = 1/16
  (CORRECTION — the frozen pin "R_4(3/64) = 0 (3/64 < 1/32)"
  was false: 3/64 > 1/32, so it rounds UP; the error was in the
  freeze-time hand arithmetic, not in R_p); R_4(−3/64) = −1/16
  (added negative-value pin); R_8(257/512) = 129/256
  (CORRECTION — the frozen pin "= 1/2" was false: 257/512 is
  exactly halfway between 128/256 and 129/256 and ties round
  toward +∞). The battery asserts the corrected set.
- **A2 (§5.3 RED-control census clause corrected twice at
  bring-up, both pre-instrument, dated).** FIRST correction:
  the frozen clause "the census must contain that flip"
  conflated the 129² SEARCH grid with the 65² MAIN grid (a
  search-grid flip need not lie on the main grid). SECOND
  correction (the first smoke run): the first-FOUND flip on
  tr-bump-a0-s0 was BENIGN — a phantom-wall misclassification
  (a dead unit's wall, adjacent terms agreeing) whose "jump"
  sits AT the interior-error scale (3/256), so asserting
  jump > interior_max in the battery ASSUMED the hypothesis's
  result — a leg-design flaw. Final semantics: the FULL 129²
  search records the existence datum (≥ 1 flip, asserted) and
  the MAX-JUMP flip instance (recorded, with its dense-contrast
  asserted ≤ 2× net-wide E_dense_max at the same p — the
  graceful-degradation integrity claim); the jump-vs-interior
  separation is the measured BIMODALITY DATUM, reported per
  net and adjudicated against the frozen W-bar clause at
  landing — never a battery assert. The MAIN-grid census flip
  count is a reported datum; the W-bar bimodality clause is
  adjudicated from the RED instance's jump when the main-grid
  census is flip-free (law intent — ≥ 100× interior/jump
  separation per trained net — unchanged). The immunity
  assert on the dyadic six stands.
- **A3 (fp-locate prefilter choice, made explicit).** The fp
  location uses NO bbox prefilter: the fp arm sees the raw
  stored form data, and an fp-acceptance of a cell whose exact
  region excludes the query is itself a legitimate census flip
  (a prefilter would silently suppress the phenomenon the
  census exists to count).
