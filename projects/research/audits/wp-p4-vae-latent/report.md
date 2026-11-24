# WP-P4 report — VAE-latent predictors (learned latent + decode + exact residual), self-costed

Frozen prereg `skeleton.md` (d0cfe47 + correction b630b12, both BEFORE
any run). Executor: `executor.py` (28909e7 + dated fixes 2c969a1,
8c86e72, 3dd78e9, c0c3e7c — control/layout only, no scored quantity
touched; the first complete production pass correctly SELF-FAILED
rather than blessing defective controls). Instrument = the imported
WP-H overlay-vertex scan; row zero = `results-wph.json`, imported,
never recomputed for the bars. Judge: H032 Corollary 1. §18/§28.

**Verbatim stamps** (registered run, ONE process, `nice -n 19`): start
`Sun Nov 22 14:13:40 CET 2026` → end `Sun Nov 22 14:14:00 CET 2026`,
wall 20.0 s, CPU 19.39 s, 3126 checks, 0 FAILS, exit 0, P7
byte-identical. Standalone smoke `14:11:34`→`14:11:41`, wall 7.1 s,
2272 checks, 0 fails (re-run in-process ×2 before production).

## Headline

**The field's default family is dead at this scale, by TWO distinct
measured mechanisms, exactly as preregistered (§9 held in full).**
Per-cell VAEs (K=3) MEMORIZE their 3 training nets — cell recon MSE as
low as 0.061 (pwl3-a0 lin d2) with residuals collapsing — but H032's
G-field clause prices the memorization: the decoder field alone
(C_dec/3 ≈ 14.5–27.4 B) exceeds the whole 6–11 B row-zero floor on
**22/22** nonconstant nets for all four VC columns (the L2/L3 kill).
Per-corpus VAEs (K=22, the family's best amortization) pay a small
share but the residual CHAOS kills them: corpus recon MSE 11.2–18.5,
residual ℓ∞ radii at raw scale (71/64–437/256 on vs-lin2 samples —
WP-P1's cross-seed weight chaos, now from a learned decoder), totals at
**1.57–2.71× row zero, 0/22 at the 25% bar, 0 strict wins**, at both
gates. K\* ledger: vs-lin1/vs-lin2/vs-mlp2 have NO net with finite K*
(gain never exceeds the latent side ⇒ K* = ∞); the best finite K*
anywhere is 20.9 vs the corpus's K = 3/22 — L3 refuted by ~3×–∞.
VL-0 (zero-latent) reproduced the WP-P1-style kill as demanded: 0 hits,
charge ≥ row zero 22/22 (predicted ≥ 20). Trained toy weights carry no
latent-manifold signal that pays for its decoder.

## Per-net table — 22 nonconstant trained, bytes*(ε ≤ 1/16)

| net | rz | vl0 | vs-l1 | vs-l2 | vs-m1 | vs-m2 | vc-l1 | vc-l2 | vc-m1 | vc-m2 |
|---|---|---|---|---|---|---|---|---|---|---|
| bump-a0-s1 | 7 | 10 | 11 | 13 | 17 | 19 | 26 | 30 | 50 | 53 |
| bump-a1-s0 | 7 | 12 | 12 | 15 | 17 | 20 | 27 | 34 | 65 | 55 |
| bump-a1-s1 | 7 | 12 | 12 | 14 | 18 | 20 | 27 | 37 | 66 | 62 |
| bump-a2-s1 | 11 | 14 | 14 | 17 | 20 | 23 | 31 | 39 | 65 | 61 |
| fold-a0-s0 | 7 | 11 | 11 | 15 | 17 | 20 | 25 | 34 | 49 | 55 |
| fold-a0-s1 | 7 | 11 | 11 | 14 | 17 | 19 | 25 | 34 | 48 | 54 |
| fold-a0-s2 | 7 | 11 | 12 | 14 | 17 | 19 | 25 | 33 | 52 | 49 |
| fold-a1-s0 | 8 | 12 | 12 | 15 | 18 | 21 | 30 | 35 | 61 | 67 |
| fold-a1-s2 | 7 | 12 | 12 | 15 | 18 | 21 | 30 | 41 | 67 | 67 |
| fold-a2-s0 | 10 | 14 | 15 | 18 | 21 | 24 | 33 | 45 | 69 | 70 |
| fold-a2-s2 | 10 | 14 | 15 | 18 | 21 | 24 | 31 | 44 | 72 | 70 |
| pwl3-a0-s0 | 7 | 11 | 11 | 14 | 17 | 20 | 25 | 33 | 55 | 52 |
| pwl3-a0-s1 | 7 | 11 | 12 | 14 | 17 | 20 | 25 | 34 | 56 | 55 |
| pwl3-a0-s2 | 7 | 11 | 11 | 14 | 18 | 20 | 25 | 32 | 51 | 54 |
| pwl3-a2-s0 | 11 | 14 | 15 | 17 | 20 | 24 | 36 | 44 | 66 | 71 |
| pwl3-a2-s2 | 10 | 14 | 15 | 17 | 21 | 23 | 34 | 47 | 65 | 71 |
| xor4-a0-s0 | 6 | 11 | 11 | 14 | 17 | 19 | 22 | 28 | 49 | 56 |
| xor4-a0-s1 | 7 | 11 | 11 | 14 | 18 | 19 | 24 | 32 | 52 | 57 |
| xor4-a0-s2 | 6 | 11 | 11 | 14 | 17 | 19 | 22 | 29 | 46 | 58 |
| xor4-a1-s0 | 8 | 12 | 12 | 15 | 18 | 20 | 27 | 35 | 53 | 52 |
| xor4-a1-s2 | 7 | 11 | 12 | 15 | 17 | 19 | 27 | 29 | 47 | 49 |
| xor4-a2-s1 | 10 | 14 | 15 | 18 | 21 | 23 | 40 | 55 | 74 | 78 |

ε ≤ 1/256: identical verdicts (vs-l1 med 12, vs-l2 med 15, vc-l1 27 vs
rz med 7.5; 0 hits/wins). Worst: vc-mlp2, 7.71× rz.

## Frozen-bar verdicts (§8; gate ε ≤ 1/16; thr = 11 of 22; 4·pred ≤ 3·rz)

- **BAR-1: DOES NOT REGISTER on ALL 8 columns — 0/22 each.** BAR-2
  (any strict win): **0 on all 8**. Medians (× rz): vc-lin1 3.571,
  vc-lin2 4.683, vc-mlp1 7.343, vc-mlp2 7.714, vs-lin1 1.571, vs-lin2
  2.000, vs-mlp1 2.429, vs-mlp2 2.714; VL-0 1.571.
- **BAR-S (field alone ≥ rz): REGISTERS on all four VC columns (22/22
  each), vs-mlp1 (20/22), vs-mlp2 (22/22), vs-lin2 (15/22); vs-lin1
  and VL-0 (0/22) are killed by residual+latent, not the field — the
  honest split: the d=1 corpus share (~3 B) is small, and it still
  loses by +57%.**
- **K\* ledger (H032 L3):** finite-K* counts — vc-lin1 1/22 (min
  222.4), vc-lin2 6/22 (min 20.9), vc-mlp1 15/22 (min 23.6), vc-mlp2
  9/22 (min 23.3), vs-mlp1 1/22 (K* = 233 684!), vs-lin1/lin2/mlp2
  **0/22 — K\* = ∞ everywhere** (per-net gain ≤ latent side). Against
  K = 3 and K = 22: refuted by ≥ 3×, mostly ∞. VL-0: K* med 171.7.
- **Collision ledger (b=8):** VS columns create 0 / destroy 4 each
  (WP-P1's entry-wise pattern); VC-mlp creates up to 19 (memorized
  templates concentrate symbols) but pays 5–8× the floor for them.
- **Context:** constants × vs-lin2: 13–14.5 B vs rz 5–7 B (nothing
  "free" once self-costed); randoms × vs-lin2: pred min 13 vs rz min 3;
  raw-residual variants in `results-wpp4.json` (never registered).

## Controls (all fired/pass; smoke 2272/0, production 3126/0)

R-null reproduced row zero EXACTLY (45 nets × 11 budgets, ent_bytes AND
ε strings bitwise); instrument re-passed HC1/2/3; hand cases HC-V1
(C_dec 145, C_z 14, ε ≡ 0, 8 B — the smuggled copy pays), HC-V2
(215/256, ent 6.754888, 18/18 B), HC-V3 (280 bits, 37 B), HC-V4 exact;
R-corrupt + R-corrupt′ fired; R-float raised (3 paths); R-rat exact;
R-train-det bitwise; C-const 14/22 (bump 5, pwl3 4, fold 2, xor4 3;
specimens bump-a0-s2/fold-a1-s0 verified); loader P1–P4 bitwise; M-eq
0; R-E0′ on ALL 212 swept pairs; P7 byte-identical.

## Surprises (recorded, never silent)

1. **Skeleton pencil slip caught pre-run** (b630b12; the WP-P1 667c1b7
   precedent): HC-V2 ent_bits 6.754888 not 8.754888 (layer-1 counts
   {1:1, −1:2}); byte totals unchanged. R-rat wording corrected
   ("multiple of 1/256") in the same commit.
2. **Grid-cancellation invariance (the lane's mechanism finding):** a
   template shift that is a whole multiple of the 2^-b grid step
   commutes with q_b (q_b(r−m/2^b) = q_b(r)−m/2^b), so the candidate
   net is BIT-IDENTICAL — predict+exact-residual is provably invariant
   to grid-aligned template perturbations. My first R-corrupt′
   (+16/256, grid-aligned for all b ≥ 4) was therefore functionally
   invisible; the first complete production pass self-FAILED on it
   (exit 1, no results blessed); redesigned +127/256 (sub-grid at
   b ≤ 7). Corollary: b = 8 absorbs ANY template corruption exactly —
   RED targets must be sub-grid-step at the checked budgets.
3. **Executor defects, all pre-results, dated commits:** two mlp layout
   transposes caught by the production crash guard (2c969a1, 8c86e72;
   offline-verified rationalized exact eval == float decode at
   rational z), a name slip (3dd78e9), the P7-breaking e0 accumulator
   (c0c3e7c). Smoke unaffected (hand-built mlp; lin-only R-train-det).
4. **vs-lin1's field is genuinely cheap** (share ≈ 3 B < floor, BAR-S
   0/22) — the one column killed purely by residual+latent (§9's
   honest split anticipated this; recorded so "structural kill" is
   never overstated).
5. Nothing else moved: every §9 prediction confirmed (BAR-1/BAR-2
   all-zero, BAR-S on all VC + both VS-mlp, VL-0 kill 22/22, K* ≫ K).

## Cost and artifacts

≤ 10 CPU-min budget: used 19.4 CPU-s, wall 20.0 s, ONE process, nice 19
(plus 7.1 s smoke + sub-minute offline checks). No heavy-slot contention
(exp-045 untouched). Lane dir only; targeted git add only;
`research-lean`/other lanes untouched. Artifacts:
`results-wpp4.json` (1.27 MB: 9 columns × per-net curves, exact ε
strings, fields, radii, ledgers, 52 train_meta blocks, 14/22 class.,
bars, contexts), `run-output-wpp4.txt`, `smoke-output-wpp4.txt`,
`LIVENESS.md`, `skeleton.md`, `executor.py`. Chain: 624550d → d0cfe47 →
b630b12 → 28909e7 → 2c969a1 → 8c86e72 → 3dd78e9 → c0c3e7c → ede4c0a →
this report.

**Status: COMPLETE (kill record; PROVISIONAL until adjudicated).** The
directive's honest kill condition instantiated for the VAE-latent
family: trained toy weights are entropy-compressible but carry no
latent-code signal that pays for its decoder at this scale — H032's
L2/L3 law the yardstick, both kill mechanisms measured. §29: no
novelty claim (SANE/D2NWG classics); contribution = the certified-
error-scored kill record with fully-priced fields.
