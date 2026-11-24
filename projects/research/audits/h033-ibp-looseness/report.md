# H033 — the IBP looseness probe — report

- Lane: `audits/h033-ibp-looseness/`. PROVISIONAL §18/§28; the
  orchestrator adjudicates. Prereg: `skeleton.md` (commit b378ec8,
  pushed BEFORE the executor, commit 778ff03, before the run). Raw
  data: `results-h033.json`, `run-output-h033.txt` (verbatim).
- Clock stamps (verbatim from `date`): start `Sun Nov 22 15:20:20 CET
  2026`, end `Sun Nov 22 15:20:31 CET 2026`. Wall 10.5 s, ONE
  process, nice 19, python 3.12.0, numpy 2.5.5. Total 1465 checks,
  0 FAILS. Smoke battery and full production each run twice
  in-process, byte-identical (P7). The census heavy slot (exp-045,
  PID 55101) untouched.

## Verdict per the frozen bars

- **VERDICT-IMPOSSIBLE @ ε = 1/16 REGISTERS** (frozen bar: ≥ 12/22
  nonconstant nets with min_{b ≤ 8} ε_IBP > 1/16): the actual count is
  **22/22** — and infeasible across the ENTIRE sweep b ∈ {0..10} on
  every one. Per-net best case min_b ε_IBP: median **3.70**, range
  0.184–9.79 ⇒ even the best bound on the best net is **2.95× the
  gate** (worst net: 157×). bytes*_IBP(1/16) = None on 22/22.
- **L = None** (undefined: 0/22 feasible, so the ≤ 2-byte SCALES bar
  is not evaluable — reported, not smoothed). **1/256 gate: 0/22
  feasible** (context).
- Per H033's frozen wording: **exactness is load-bearing**. The
  one-sided certified-ε gate does NOT admit plain IBP as its
  ε-standard, even at toy scale (two hidden layers, h ≤ 4, width-4
  box); the exact scan's toy scoping stands as necessary, and the
  real-net storage question is NOT un-parked by plain IBP.
  Frontier-map change, the impossibility direction.

## The challenger instrument + soundness

- Plain IBP on the difference network D = f_{W′_b} − f_W over
  B = [−2,2]²: exact rational intervals (float-free; DECLARED EXACT,
  no rounding anywhere in a value path), layer-wise propagation, no
  symbolic preprocessing, no correlation tracking, no cancellation.
- **P-S SOUNDNESS: PASS, 396/396** — ε_IBP ≥ the IMPORTED frozen
  ε_cert at every (net, b), exact Fraction comparison. The exact
  frozen ε values were imported from `results-wph.json` and never
  recomputed; byte curves likewise (P-import: stored bytes* ==
  re-derived from the imported curve, 36/36 both gates).
- Smoke: HC1/HC2/HC3 ε_IBP = 2 / 9/4 / 2, exactly the hand-computed
  values (each ≥ the exact 1 / 1/4 / 0); HC4 tie rule pinned;
  RED-enclosure (eager-ReLU corruption) fires (0 < 1 detected);
  RED-float raises.
- Corpus: rebuilt from the frozen `census.py` (imported); P1–P4
  bitwise vs frozen run-3 (36/36, 9/9, 45/45, 36/36). The 14/22
  certified-constancy classification imported from WP-P1 and
  partition-verified (P-class).

## Per-net table (the 22 certified-nonconstant nets; ε ≤ 1/16 gate)

bytes* = frozen exact floor; bytes*_IBP = IBP floor (**None on all
22**); min ε_IBP = the tightest bound plain IBP can state on the net
over the whole sweep; factor = ε_IBP/ε_cert at that argmin (exact;
"id" = argmin at identity b, where ε_cert = 0).

| net | bytes* | bytes*_IBP | min ε_IBP | argmin b | factor |
|---|---|---|---|---|---|
| bump-a0-s1 | 7 | None | 0.184 | 8 | id |
| bump-a1-s0 | 7 | None | 0.849 | 0 | 2.09 |
| bump-a1-s1 | 7 | None | 1.500 | 5 | 57.7 |
| bump-a2-s1 | 11 | None | 3.297 | 2 | 8.04 |
| fold-a0-s0 | 7 | None | 6.243 | 0 | 2.04 |
| fold-a0-s1 | 7 | None | 7.563 | 2 | 20.2 |
| fold-a0-s2 | 7 | None | 1.703 | 1 | 5.00 |
| fold-a1-s0 | 8 | None | 3.231 | 0 | 8.27 |
| fold-a1-s2 | 7 | None | 5.812 | 6 | 234 |
| fold-a2-s0 | 10 | None | 3.620 | 8 | id |
| fold-a2-s2 | 10 | None | 7.868 | 6 | 182 |
| pwl3-a0-s0 | 7 | None | 3.296 | 0 | =1 |
| pwl3-a0-s1 | 7 | None | 6.756 | 5 | 101 |
| pwl3-a0-s2 | 7 | None | 4.249 | 3 | 12.1 |
| pwl3-a2-s0 | 11 | None | 3.773 | 1 | 7.86 |
| pwl3-a2-s2 | 10 | None | 4.146 | 4 | 27.1 |
| xor4-a0-s0 | 6 | None | 1.512 | 0 | 2.90 |
| xor4-a0-s1 | 7 | None | 4.485 | 1 | 5.26 |
| xor4-a0-s2 | 6 | None | 1.497 | 2 | 12.2 |
| xor4-a1-s0 | 8 | None | 6.357 | 2 | 10.9 |
| xor4-a1-s2 | 7 | None | 1.031 | 6 | 156 |
| xor4-a2-s1 | 10 | None | 9.785 | 3 | 57.1 |

At the exact instrument's own working point b = 4 the looseness
factor ε_IBP/ε_cert is median **30.4×** (range 5.9–104×); at each
net's argmin, median **11.5×** (range 1–234×) over the 20/22 points
where ε_cert ≠ 0.

## Mechanism and surprises (recorded, not silent)

1. **Identity-blindness at corpus scale (E0-IBP).** At b ∈ {8,9,10}
   the exact instrument certifies ε = 0 on 36/36 (E0). Plain IBP
   certifies 0 on only **12/36** — all of them certified-constant
   nets whose layer-2 enclosures collapse to points (gates off across
   the box, so the doubled h2 × h2′ box cancels exactly). On **all
   22 nonconstant nets** ε_IBP(identity) > 0 (up to 39.6): plain IBP
   cannot confirm that a net equals ITSELF. The HC3 smoke witness,
   scaled up — the preregistered mechanism, confirmed.
2. **The price falls exactly where the bake-off lives.** The
   certified-constant class is cheap for IBP: 13/14 feasible at 1/16
   with penalty 0 (same bytes as row zero); 12/14 at 1/256. The one
   infeasible constant, **pwl3-a1-s1**, is certified-constant by
   ACTIVE CANCELLATION (live layer-2 enclosures): IBP bounds it 39.6
   at identity and > 1/16 at every b — even a constant function's
   description is uncertifiable when the constancy hides in
   cancellation. On the honest-fight population (the 22 nonconstant
   nets) plain IBP's certified-gate usefulness is exactly zero.
3. **One exactly tight point.** pwl3-a0-s0 at b = 0: factor = 1
   (ε_IBP = ε_cert = 864033/262144 ≈ 3.30). Verified mechanism: the
   b = 0 candidate collapses to the constant-0 function (its
   quantized layers force relu(−relu(·)) ≡ 0), so D = −f_W and the
   linear-form enclosure happens to be attained. Even this tightest
   possible IBP statement sits 53× above the 1/16 gate.
4. **Looseness is the dependency problem, not quantization noise.**
   ε_IBP is non-monotone in b (argmin b spans 0–10; on 2/22 nets the
   minimum sits at identity b where ε_cert = 0) — coarser budgets do
   not tighten the box-relaxation gap, which is structural: layer-1
   enclosures are exact per unit (as predicted in the prereg), and
   the blow-up is entirely the layer-2/3 treatment of correlated
   units as independent over the width-4 box.

## Consequences for the frontier map (the honest scope)

- The H033 SCALES direction does not register at toy scale: a
  certified-ε storage bake-off cannot substitute plain IBP for the
  exact scan as its ε-standard — the exact instrument's exponential
  vertex scan is load-bearing, not a convenience. The scoped
  impossibility datum is now MEASURED: median best-case bound 3.70
  vs gate 0.0625, 0/22 gate-feasible, L undefined.
- What the datum does NOT rule out: strictly richer certified
  enclosures (CROWN/α-class backward bounds, joint relaxations of the
  difference network, box subdivision, correlation-aware forms) —
  each strictly more expensive than plain IBP, which is the only
  challenger this prereg prices. The one-sided-gate observation
  stands; the measured byte-price of the cheap bound is the
  contribution, and at this scale the price is the whole gate.

## Cost and artifacts

- ≤ 10 CPU-min budget: used 10.5 s wall, ONE process, nice 19. No
  heavy-slot contention. Lane touches only
  `audits/h033-ibp-looseness/`; targeted git add only; `oversight/`
  never staged.
- Commit chain: skeleton (b378ec8) → executor (778ff03) → results +
  this report (line count verified by `wc -l` before commit).
