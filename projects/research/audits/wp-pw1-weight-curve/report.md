# WP-PW1 — the weight-curve scheme AS STATED (H036 P-W1) — report

- Lane: `audits/wp-pw1-weight-curve/`. PROVISIONAL §18/§28; the
  orchestrator adjudicates below. Prereg: `skeleton.md` (commit
  15fe0d1, §1–§4 frozen BEFORE the run; §5 = three dated pre-run
  amendments; §6 = dated post-run correction, commit c2bf1f6).
  Executor: `executor.py` (15fe0d1 + c2bf1f6), WP-H machinery
  copied verbatim (loader / overlay-vertex instrument / q_b /
  per-layer entropy accounting), census imported, never
  re-transcribed.
- Registered run 2 (the operative one): start `Sun Nov 22 19:22:06
  CET 2026`, end `Sun Nov 22 19:23:01 CET 2026`, wall 55.8 s, ONE
  process, nice 19, python 3.12.0, numpy 2.5.5. **412 checks,
  0 FAILS.** Raw: `results-pw1.json` (recomputed twice, byte-
  identical; write round-trip clean), `run-output-pw1.txt`.
- Run 1 is preserved verbatim, flagged: `results-pw1.run1-permbug.
  json` — its with-perm bars are INVALID (see the integrity note).

## Integrity note (amendment 4, nothing silent)

Run 1 (wall 56.5 s, 401 checks 0 fails) reported one B1 "hit"
(trained/bump-a0-s1, 6 vs 7 bytes). Adjudication caught a unit bug:
`perm_bytes` divided `lgamma(n+1)` (natural log n!) by `log2(2)`=1
instead of `ln 2` — the permutation was charged in NATURAL-LOG bits,
~30% under (n=19: 5 bytes charged vs 8 correct). The hit was
exactly the artifact (correct arm: 9 vs 7). Fixed + the missing
hand-cases added (perm_bytes(2)=1, (19)=8, (25)=11; smoke 55 checks
green); run 1 preserved; run 2 supersedes the with-perm bars. B2/B3
were unaffected (perm-free / no perm in path lengths) and are
IDENTICAL across both runs — verified.

## Headline verdicts (frozen bars, run 2)

- **B1 (the scheme as stated): DEAD-AT-TOY — 0/45 nets.** No
  (granularity × orderer × family) arm transmits a net in fewer
  bytes than the per-slice entropy baseline at certified ε ≤ 1/16
  on B, once the ORDER is honestly charged. The pre-registered
  falsifier FIRES; per §28 rule 14 a falsifier firing is the
  registered success. **Mechanism M1, measured:** the permutation
  alone costs ⌈log₂(n!)⌉/8 = 7 bytes (n=19) / 8 (n=20) / 11 (n=25)
  — at or above the ENTIRE baseline floor it must beat (5–11
  bytes). The payload the curve would save (best perm-free excess:
  25 nets save a median 29% of baseline bytes) is smaller than the
  price of the ordering freedom that produces it.
- **B2 (perm-free diagnostic): CHEAP-CURVE-SIGNAL — 25/45 nets**
  (16/36 trained, 9/9 random). Ignoring the (unwaivable) permutation
  charge, curve + residual bytes beat the baseline symbol entropy
  at the same certified gate on 25 nets: median ratio 0.71 trained,
  0.33 random. **All 25 wins are arm S (scalars); all but one at
  coarse budgets b ≤ 3; the column arm C wins 1 net (noperm only).
  Mechanism M2, measured:** arm C is byte-dead — per-layer column
  counts (2–4) never support a curve cheaper than the data.
- **B3 (P-W3's datum): greedy = exact optimum everywhere.** Arm S
  gap 1.0 (median, n=45): the closed-form sorted route IS optimal
  under L1 (range-bound proof, asserted in-run) and all-starts
  greedy matches it; arm C gap 1.0 on every net (exact by brute
  force, greedy matches). **"Greedy suffices" — recorded either
  way, per the addendum.** Ordering EFFORT buys zero bytes at toy
  scale; the scalar ordering problem is closed-form, not a search.

## Controls (all green)

- **T0 row-zero:** recomputed baseline sweeps match
  `results-wph.json` byte-for-byte (err + ent_bytes, every b) on
  the 3 declared nets (pwl3-a0-s0, fold-a1-s1, rnd-a2-s0).
- **Loader P1–P4:** corpus rebuild reproduces the frozen exp-024
  run3 population (keys, sizes, drift ≤ 1/16, final MSE).
- **B4 (table ≡ row zero):** the degenerate lookup-table g's symbol
  stream EQUALS the baseline symbol multiset (exact, not tolerance)
  on the 3 declared nets.
- **RED-permutation:** the reversed order changes the arm-S residual
  symbol sequence (address-indexed; the multiset is provably
  reversal-invariant for mirror-symmetric bases — declared
  in-code).
- **WP-H battery verbatim:** HC1–HC4, RED-overlay/RED-instrument/
  RED-float, machinery equality vs `reps.net_eval` over the full
  64×64 grid — all fire/pass.
- **Determinism:** smoke ×2 and production ×2 byte-identical.

## What the B2 signal actually is (honest mechanism)

The scalar arm's optimal order is the SORT. A curve g(index) through
sorted scalar weights IS the empirical quantile function of the
weight distribution. The 25 wins say: at coarse quantization
budgets, a 2–4-parameter curve fits the quantile function well
enough that (coef + residual) entropy beats per-layer empirical
symbol entropy at the SAME certified function error. Three facts
pin the mechanism as **parametric distribution modeling of the
weight values**, NOT ILWP-style depth smoothness:

1. Random nets win MORE than trained nets (median ratio 0.33 vs
   0.71) — anti-correlated with any trained structure.
2. 24/25 wins sit at b ≤ 3 — the gain exists only where the
   quantizer's alphabet is coarse enough for a few parameters to
   summarize it.
3. Arm C — where a genuine cross-slice curve would have to live —
   is null (M2): there is no column-to-column curve structure to
   exploit at this width.

Consistent with LayerFusion/ILWP's published per-net variability,
the bimodality is real (16/36 trained nets admit cheap curves at
the gate, 20 do not) but its predictor is the shape of the weight
VALUE distribution, not the task or the depth.

## Decisions changed (rule-21 audit)

1. **H032's boundary law extends across the ordering axis:** with
   the predictor's side information charged (here the permutation),
   predict-then-residual does not beat entropy coding at matched
   certified error on ANY corpus net — the ordering freedom does
   NOT rescue the fixed-index families' failure; it adds cost of
   its own that exceeds any gain it enables. Toy-scale boundary
   recorded.
2. **P-W2's question is now sharp and two-sided:** the B2 gain
   lives in the SORT order, which is value-derived and hence NOT
   transmittable cheaply (decoder-side sorting of the values it
   has not yet decoded is circular). A code-resident order (the
   canonical address order) is not a sort, so the sharpened null
   prediction: canonicalization does NOT unlock the quantile
   gain — and P7's dead-unit removal strips exactly the value
   multiplicity the quantile curve feeds on. If P-W2 nevertheless
   finds the canonical order curve-friendly, that is a real
   positive surprise; either way the canonicity-as-compression-
   precondition question (the lane's headline, scoped vs ILWP's
   training-time regularizer) gets its measured answer.
3. **P-W3 at toy scale is CLOSED:** the orderer's gap datum is
   banked (greedy = optimum, both granularities); the ordering
   subproblem on scalars has a closed-form solution; ordering
   effort never pays in bytes here. What remains of P-W3 is its
   formalization as a definition + the recorded gap law (cheap).
4. **Scale-up leg note (not registered, classical framing):** the
   permutation-free exploitation of the B2 mechanism is a
   distribution-prior arithmetic coder (transmit g's parameters,
   code symbols against p_g) — two-part/prior coding owned by
   Rissanen-class theory; noted as the honest baseline family any
   scale-up must beat, not as a novel direction.

## Adjudication (orchestrator, 2026-11-23, this lane)

PROVISIONAL → **LANDED**: run 2's bars stand as the P-W1 record
(controls green, determinism green, the run-1 bug honestly
preserved). P-W1's outcome: **the scheme as stated is dead at toy
scale by the measured permutation wall (M1) + granularity wall
(M2); the surviving cheap-curve signal is weight-DISTRIBUTION
structure, available only through value-sorted orders, which are
not cheaply transmittable.** The lane proceeds to P-W2 with the
sharpened two-sided bar above.
