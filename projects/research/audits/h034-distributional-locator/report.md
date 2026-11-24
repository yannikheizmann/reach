# H034 — the distributional query axis over the compiled locator — REGISTERED RUN REPORT

**Verdict: MIXED** (the frozen both-way bars, skeleton §7, never shopped):
- **W-DIST does NOT register: 6/22 hits** (bar ≥ 11) — per-net test
  4·E_gt ≤ 3·E_Au (≥ 25% expected-ops improvement vs NOTE-7's
  worst-case locator figure under the training distribution).
- **W-NULL does NOT register: 16/22** (bar ≥ 18) — per-net
  (entropy ratio H_train/log₂ n_B ≥ 0.9) or (not a W-DIST hit).
- Between the bars: MIXED with exact numbers, per the hypothesis.

Run: one process, `nice -n 19`, two in-process passes, **9 s/pass**,
byte-identical serialization (R-det ✓). 3738 checks, 0 fails. All
results PROVISIONAL until the orchestrator adjudicates.

## 1. The headline (the registered attribution columns, §7)

**The distributional axis is closed at this scale — the registered
decomposition kills the distributional reading of every apparent win:**

- **Pure rewiring gain: 0/22 at the 25% bar.** Median E_gt/E_gu =
  **1.0008** — the entropy-weighted tree built under the training
  distribution is *slightly WORSE* than under uniform at the median
  (13 worse, 8 better, 1 equal; every difference sub-one-test scale;
  identical trees on 17/22). Knowing the net's own training data buys
  the locator nothing here.
- **Pure distribution gain on NOTE-7's own structure: 0/22.** Median
  E_At/E_Au = 1.000 — structure A queried under the training
  distribution costs the same as worst-case-uniform.
- **The 6 W-DIST hits are STRUCTURAL, not distributional.** On every
  hit, E_gu ≈ E_gt (the uniform-weight tree is already as cheap); the
  gain vs E_Au is the comparison tree vs the slab binary search,
  present at uniform weights. All 6 hits sit at n_B ≤ 6.
- **Why no skew exists:** the training data is uniform on B BY
  CONSTRUCTION (`make_task` draws `rng.uniform(−2,2)`). Measured:
  median |H_train − H_unif| = **0.038 bits** (max 0.106) over the 22
  nets — the empirical cell mass is the area mass plus multinomial
  noise, exactly the skeleton's self-prediction.
- Median E_gt/E_Au = 0.9018: the tree beats NOTE-7's structure
  mildly at the median (E_gu < E_Au on 18/22), losing only at the
  widest partitions (n_B ≥ 10 with many slivers).

## 2. The W-NULL honest reading (both prongs recorded)

The entropy-ratio prong fires on **0/22** (median ratio **0.739**,
range 0.465–0.877): this is a PARTITION-GEOMETRY effect, not training
skew — the cell AREAS themselves are unequal (H_unif is already below
log₂ n_B on every net; e.g. fold-a0-s0: H_unif 1.72 vs log₂ 4 = 2),
with 22 zero-mass sliver cells across 13 nets adding concentration
that takes 0 of the 300 points. The substantive "uniform-class"
reading holds where it should be asked — the training distribution
vs the area distribution (median ΔH = 0.038 bits, §1) — but the
frozen ratio statistic is what it is, and all 16 W-NULL counts come
from the fallback prong (per-net W-DIST failure). MIXED stands; both
readings are data.

## 3. The floor and the forward pass

- **P-H held 44/44** (E[tests] ≥ H(cells), both distributions; Kraft
  law, exact Fractions vs float64 H). Greedy-vs-floor gap: median
  E_tests − H = 0.49 bits (uniform) / 0.52 bits (training), range
  0.01–1.69 — the H + O(√H)-class regime at toy scale.
- **E_gt < ops_D on 22/22** (median E_gt 16.42 vs 31/33/42 per arch):
  the locator's compute win over the forward pass survives
  distributional pricing on every net.

## 4. Per-net table (exact-op expectations; n_B = B-relevant cells)

| net | n_B | 0-mass | E_gt | E_gu | E_Au | E_At | ops_D | H_t | ratio | hit |
|---|---|---|---|---|---|---|---|---|---|---|
| bump-a0-s1 | 3 | 0 | 10.10 | 10.06 | 17.00 | 17.00 | 31 | 0.86 | 0.541 | Y |
| bump-a1-s0 | 16 | 5 | 25.38 | 25.28 | 21.17 | 21.61 | 33 | 2.59 | 0.647 | . |
| bump-a1-s1 | 10 | 2 | 21.38 | 21.07 | 20.99 | 20.93 | 33 | 2.71 | 0.817 | . |
| bump-a2-s1 | 17 | 3 | 22.85 | 22.88 | 21.71 | 22.10 | 42 | 2.96 | 0.725 | . |
| fold-a0-s0 | 4 | 0 | 14.00 | 14.00 | 16.48 | 16.55 | 31 | 1.72 | 0.859 | . |
| fold-a0-s1 | 5 | 0 | 16.33 | 16.02 | 17.00 | 17.00 | 31 | 2.04 | 0.877 | . |
| fold-a0-s2 | 4 | 0 | 12.45 | 12.71 | 19.51 | 19.68 | 31 | 1.67 | 0.833 | Y |
| fold-a1-s0 | 6 | 1 | 17.85 | 17.69 | 17.01 | 17.92 | 33 | 1.59 | 0.615 | . |
| fold-a1-s2 | 8 | 3 | 16.52 | 16.54 | 18.01 | 18.02 | 33 | 1.40 | 0.465 | . |
| fold-a2-s0 | 10 | 0 | 20.55 | 20.57 | 21.35 | 21.64 | 42 | 2.69 | 0.809 | . |
| fold-a2-s2 | 8 | 2 | 19.00 | 16.95 | 20.68 | 20.82 | 42 | 1.59 | 0.529 | . |
| pwl3-a0-s0 | 6 | 1 | 13.58 | 13.44 | 23.65 | 23.46 | 31 | 1.61 | 0.622 | Y |
| pwl3-a0-s1 | 5 | 1 | 13.93 | 14.10 | 18.00 | 17.98 | 31 | 1.49 | 0.643 | . |
| pwl3-a0-s2 | 3 | 0 | 12.93 | 13.05 | 18.46 | 18.41 | 31 | 1.05 | 0.665 | Y |
| pwl3-a2-s0 | 4 | 0 | 10.87 | 10.76 | 21.59 | 21.50 | 42 | 1.19 | 0.597 | Y |
| pwl3-a2-s2 | 11 | 2 | 20.45 | 20.47 | 21.67 | 21.70 | 42 | 2.60 | 0.753 | . |
| xor4-a0-s0 | 6 | 0 | 15.57 | 15.54 | 17.00 | 16.86 | 31 | 2.07 | 0.801 | . |
| xor4-a0-s1 | 7 | 0 | 16.93 | 16.66 | 20.95 | 19.93 | 31 | 2.15 | 0.765 | . |
| xor4-a0-s2 | 6 | 0 | 15.38 | 15.46 | 17.45 | 17.34 | 31 | 2.03 | 0.785 | . |
| xor4-a1-s0 | 11 | 2 | 20.87 | 20.78 | 20.85 | 20.83 | 33 | 2.75 | 0.794 | . |
| xor4-a1-s2 | 3 | 0 | 10.68 | 10.72 | 18.00 | 18.00 | 33 | 0.95 | 0.598 | Y |
| xor4-a2-s1 | 7 | 0 | 17.72 | 18.35 | 19.96 | 20.19 | 42 | 2.20 | 0.783 | . |

(hit = W-DIST per-net hit; all six hits have hit_rewire = False —
structural.) NOTE-7's 15.12 is the untrained-cohort figure under its
own query convention — context only, never a per-net denominator here.

## 5. Integrity (the smoke battery + P-bars, all pre-registered)

P0 INSTR-SRC 5/5 byte-identical to HEAD; loader P1–P4 (45/45 bitwise);
WP-H instrument re-passes HC1 = 1, HC2 = 1/4, HC3 = 0; C-const triple
agreement (certified ε_cert classification = 14 constant / 22
nonconstant = WP-P6's frozen NONCONST = cell-term test, 36/36);
hand cases HC-G1/2/3 + HC-cert exact; RED-tree and RED-ops fired;
R-float raises; CF dual-counter agreement (20 walks); M-eq value
equality on 22×300 points × (eval_S, eval_D); P-area 22/22 (Σ = 16
exactly), P-disj, P-term, P-cover (certified M ≥ 2, 22/22); walk-region
validity certificates 44/44 trees over all of B; boundary hits 0/6600;
walk mismatches 0; build fails 0; P-H 44/44; determinism byte-identical
×2. reps.build deliberately not run (§2); partition certified directly
on B.

## 6. Surprises (never silent)

1. Training-weighted trees are (mildly) WORSE than uniform-weighted at
   the median — greedy balance on noisy empirical masses adds tests
   without information; recorded, expected 0 boundary hits confirmed.
2. The entropy-ratio shortfall is area-driven first (H_unif < log₂ n_B
   on 22/22) with slivers adding on 13 nets — the frozen "near-uniform"
   statistic measures partition geometry, not the training
   distribution, on this corpus.
3. A tree-vs-slab structure crossover on the trained corpus: the
   balanced comparison tree wins below n_B ≈ 8 even at uniform
   weights (18/22 overall), structure A wins on the widest
   partitions — a c*-class boundary datum for the locator family.

Artifacts: `results-h034.json` (per-net exact Fractions, trees,
counts, bars), `run-output.txt` (verbatim), `executor.py`,
`skeleton.md` (prereg @ c3c44e1 + e83eddb).
