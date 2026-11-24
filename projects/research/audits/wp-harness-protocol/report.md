# WP-H — the shared scoring harness + entropy row zero — report

- Lane: `audits/wp-harness-protocol/`. PROVISIONAL §18/§28; the orchestrator
  adjudicates. Prereg: `skeleton.md` (commit 2c0be62, pushed BEFORE the run).
  Executor: `executor.py` (commit 176bef9, before the run). Raw data:
  `results-wph.json`, `run-output-wph.txt` (verbatim).
- Clock stamps (verbatim from `date`): start `Sun Nov 22 13:25:08 CET 2026`,
  end `Sun Nov 22 13:25:21 CET 2026`. Wall 13.7 s, ONE process, nice 19,
  python 3.12.0, numpy 2.5.5. Total 685 checks, 0 FAILS.

## Verdicts per frozen bars

- **E0 (EXACTNESS): REGISTERS.** Certified error EXACTLY 0 at b ∈ {8,9,10}
  on 36/36 trained nets (identity quantization), plus self-error 0 on 45/45
  (P5). The overlay-vertex instrument is exact where exactness is provable.
- **Q1 (QUANTIZATION HEADROOM @ ε = 1/16): RESISTANT.** Median ratio
  bytes*(1/16)/ent_bytes(8) = **0.955** over 36 (> 1/2 ⇒ the honest record:
  trained toy weights resist quantization). Range 0.455–1.0; median floor
  bytes: 7 (1/16 gate), 8 (1/256 gate) vs 8 at exact b=8. Predicted
  mechanism CONFIRMED — see surprises.
- **F0 (floor order at ALL b ≥ 1): DOES NOT REGISTER** — 81 violations,
  all at b ∈ {1,2,3} (43/37/1), exactly the predicted small-alphabet
  crossover (tiny layers carry H ≈ log₂ n_ℓ ≥ 3.6 bits/symbol even when
  symbols are distinct). **P-F (b ≥ 4): PASS** (0 violations), as derived.

## The certified-error instrument (binding for all predictor lanes)

- ε_cert(W, W′) = sup_{x∈[−2,2]²}|f_W − f_W′|, exact rational, by the
  overlay-vertex scan (skeleton §1.2 theorem: pairwise line intersections
  of both nets' layer-1 + all-state masked-form lines + box edges, filtered
  to the box; pure evaluation, no LP). Box **B = [−2,2]² BINDING**.
- Verified: hand cases 1 / 1/4 / 0 exact; RED controls all fire (dropped
  overlay → error changes; corrupted eval → error changes; float in a value
  path → raises); machinery equality — the integer path == frozen
  `reps.net_eval` byte-equal on 5 HC nets + 4 corpus nets × the full 64×64
  probe grid (P6, 0 mismatches); grid domination (P8) clean at every b;
  argmax vertices recorded (exact strings) for every curve point.
- Corpus integrity: rebuild from the frozen `census.py` (imported, never
  re-transcribed); P1 key sets 36/36 + 9/9, P2 sizes 45/45, P3 drift
  BITWISE equal to frozen run-3 on 45/45 (all ≤ 1/16), P4 final_mse bitwise
  36/36. The corpus rebuilds deterministically on this machine.
- Determinism: smoke battery and full production computation each run twice
  in-process, byte-identical (P7); production write round-trip clean.

## Row zero — the baseline curves (the bake-off floor)

Entropy accounting (ideal arithmetic coding, model cost excluded — declared,
conservative for predictors); raw = b·#p both reported, never shopped.

- Per-arch medians (trained): [2,2,3,1] bytes*(1/16) = 7 vs ent(8) = 7;
  [2,3,2,1] 7 vs 8; [2,4,2,1] 10 vs 11 (#p = 19/20/25). At b = 8 every
  layer's symbols are ALL distinct (e.g. 12/12, 10/10, 3/3) ⇒ H_ℓ = log₂ n_ℓ
  exactly ⇒ the floor is **Σ_ℓ n_ℓ·log₂ n_ℓ bits ≈ 55–85 bits/net**, NOT
  precision-limited: ent_bytes plateaus from b ≈ 3–6 onward and the 1/16 and
  even 1/256 gates cost the SAME bytes (median 7 nonconstant nets at both).
- Entropy beats raw at b = 8 on 45/45 (e.g. 11 vs 25 bytes at [2,4,2,1]);
  vs the frozen NET accounting (16·#p + 16 = 320–416 bytes) the true
  entropy floor is ~40–60× lower — all "compression" claims in the bake-off
  must be measured against THIS row, not the padded convention (the
  H031/P-M1 accounting-dependence lesson, applied).
- Random controls (context): median ratio 0.75, bytes*(1/16) = 6 — random
  nets are slightly MORE quantizable but sit on the same flat floor.

## Surprises (recorded, not silent)

1. **The smoke battery caught a real instrument bug BEFORE the run.** First
   implementation scaled all weights by one global D — which re-scales each
   layer's VALUE by D again (D² inflation); HC2 exposed it (121/4 vs 1/4).
   Fixed with per-layer denominators + running value denominator (dated code
   note in executor.py), then re-verified against the frozen machinery.
   Sub-mystery, also recorded: the buggy path coincidentally produced the
   CORRECT curve for bump-a2-s2 — because that net is functionally constant
   (all layer-2 gates off, so the inflation cancels exactly at every
   vertex). Registered numbers come only from the fixed, verified path.
2. **15/36 trained nets are functionally CONSTANT on the box** (f ≡ the
   output bias; exact-grid sampled; every curve signature matches
   bias-rounding only). The constants are the teachers' box-means — the
   MSE-optimal constant: xor4 → 125/256 ≈ 1/2, fold → 63/64 ≈ 1,
   bump → 83/256 ≈ 0.324, pwl3 → 31/32 (per-task, identical across seeds:
   bump 5, pwl3 4, fold 3, xor4 3 nets). exp-024's dead-unit census
   (86% ≥ 1 dead unit) understated this: entire FUNCTIONAL collapse to the
   mean. Consequences: (a) the frozen Q1 median (0.955) mixes two
   populations — DESCRIPTIVE decomposition (post-hoc, not a bar):
   nonconstant 21 nets median ratio = **1.0** (totally flat floor),
   constant class 0.82; (b) predictor lanes get the 15 constant nets for
   free (the whole function is ONE rational + "predict the mean"); the
   honest fight is the 21 nonconstant nets.

   > **Dated correction 2026-11-22 (orchestrator's first-hand certified
   > closure, at the WP-P1/WP-P2 adjudications — never smoothed):** the
   > exact certified count is **14 constant / 22 nonconstant**, not
   > 15/21. The curve-signature constancy test used above misclassified
   > **fold-a1-s0**, which is NONCONSTANT but near-constant: certified
   > max deviation from b3 = 106555/262144 ≈ 0.4065, attained at the box
   > corner (2,2) (only 9 distinct values on a 65×65 exact grid — the
   > variation hides in a corner sliver, which is why the signature
   > matched). Per-task constants: bump 5, pwl3 4, **fold 2** (not 3),
   > xor4 3 = 14. Method retired: signature tests do not classify
   > constancy; the sound test is the certified instrument vs the
   > constant-b3 net (certified error 0 ⟺ constant), now applied
   > first-hand to all 36 nets (14 certified-constant — including
   > **bump-a0-s2, constant BY CANCELLATION**: f ≡ 83/256 = b3 with
   > active hidden structure, so quantization wakes dead gates — its
   > row-zero b=1 candidate errs 173/256 vs the ≈45/256 bias-rounding
   > scale of the other 13 constants, the WP-P2 lane's verified datum).
   > No registered number changes: row zero (results-wph.json) is
   > per-net and untouched; the honest fight is the **22** nonconstant
   > nets; the predictor lanes' bar thresholds (11 of 22) were already
   > computed on the exact set.
3. **The floor is flat exactly as predicted** (skeleton §5): quantization
   cannot undercut the entropy floor at any useful gate — coarser budgets
   save ≤ 2 bytes but break the 1/16 gate on every nonconstant net
   (0/21 nonconstant feasible at b ≤ 2). The floor is symbol-COUNT-limited
   (Σ n_ℓ log₂ n_ℓ), not precision-limited.
4. F0's failure is the predicted crossover, nothing else (all 81 violations
   at b ≤ 3; zero at b ≥ 4).

## Bake-off consequences (what predictor lanes must beat)

At ε = 1/16 (and even 1/256): a nonconstant trained [2,h1,h2,1] net's
cheapest honest description costs median 7 bytes (10 at [2,4,2,1]) by plain
per-layer entropy coding — ~55–85 bits, dominated by symbol counts.
"Predict + exact residual" beats row zero only if the predictor + residual
together come in under that. Recommended scoring convention for lanes:
report bytes at matched certified error vs THIS row (results-wph.json,
per-net, per-b), plus weight-MSE as context only.

## Cost and artifacts

- ≤ 10 CPU-min budget: used 13.7 s wall, one process, nice 19. No heavy
  slot contention (exp-045 untouched). Lane touches only
  `audits/wp-harness-protocol/`; targeted git add only.
- Commit chain: skeleton (2c0be62) → executor (176bef9) → results + this
  report. Artifacts: skeleton.md, executor.py, results-wph.json,
  run-output-wph.txt, LIVE.md (spawn marker), report.md.
