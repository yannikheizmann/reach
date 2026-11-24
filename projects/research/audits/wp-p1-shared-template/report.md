# WP-P1 — shared-template / mean predictors — report

- Lane: `audits/wp-p1-shared-template/`. PROVISIONAL §18/§28; the
  orchestrator adjudicates. Prereg: `skeleton.md` (commit c4f2840 + the
  dated PRE-RUN correction 667c1b7: HC-T3's charge is 3 bytes, not 9 —
  the /8 was applied twice to a bit count), both pushed BEFORE the run.
  Executor: `executor.py` (commit 5252991, before the run). Raw data:
  `results-wpp1.json`, `run-output-wpp1.txt` (verbatim).
- Clock stamps (verbatim from `date`): start `Sun Nov 22 13:42:18 CET
  2026`, end `Sun Nov 22 13:42:48 CET 2026`. Wall 30.1 s, ONE process,
  nice 19, python 3.12.0. Total 90 checks, 0 FAILS. Judge: H032
  Corollary 1 per net; instrument = the imported WP-H overlay-vertex
  scan (adjudicated ACCEPT); row zero = the frozen `results-wph.json`.

## Verdicts per frozen bars (gate ε ≤ 1/16; "under" = ≥ 25%, i.e. 4·pred ≤ 3·rowzero)

- **BAR-1 (TB / TM / TP): DOES NOT REGISTER — 0/22 each** (threshold 11).
  Median ratio vs row zero: TB 3.88, TM 4.72, TP 2.14. BAR-2 (any
  strict win): 0 for all three. At ε ≤ 1/256: identical (0/22, 0).
- **BAR-J (TJ, the free-template joint-cell route): DOES NOT REGISTER**
  (0/7 at 25%, threshold 4) — **but TJ-strict REGISTERS on exactly ONE
  net: xor4-a1-s2, charge 6 bytes vs row zero 7** (b = 3, ε =
  31869/1048576 ≈ 0.0304 ≤ 1/16; residual collisions concentrate the
  symbol stream). The win is 14% on 1 of 22, requires the sibling
  anchors s0, s1 to be conveyed for their own sake (they pay full row
  zero — no free field), and VANISHES at ε ≤ 1/256 (TJ strict 0, median
  ratio exactly 1.0). Recorded, never smoothed: the only life in the
  family.
- **T0 null: floor identity 72/72** (36 nets × 2 gates); R-null
  reproduced row zero EXACTLY on 45 nets × 11 budgets (ent_bytes AND ε
  strings bitwise) — the lane's pipeline IS the harness baseline.
- All smoke controls fired/pass: hand cases HC-T1 (215/256 at (2,2),
  identity 0), HC-T2 (1/8; C(G) = 61 bits; 9 bytes), HC-T3 (1/4, 0,
  1/4; s1 charge 3 bytes), HC-T4 (1 byte, 1/8), HC-T5 (per-layer
  shift-invariance); R-corrupt fired; R-float raised; R-E0′ 120/120
  identity ε = 0; R-rt round-trip clean; P-TB 36/36; P-TJ 12/12; M-eq
  0 mismatches; loader P1–P4 pass; both determinism passes byte-identical.

## Per-net table (nonconstant trained; bytes at ε ≤ 1/16; rz = row zero)

| net | rz | TB | TM | TP | TJ |
|---|---|---|---|---|---|
| pwl3-a0-s0 | 7 | 27 | 34 | 15 | – |
| pwl3-a0-s1 | 7 | 25 | 32 | 15 | – |
| pwl3-a0-s2 | 7 | 29 | 29 | 15 | 7 |
| pwl3-a2-s0 | 11 | 40 | 42 | 22 | – |
| pwl3-a2-s2 | 10 | 39 | 43 | 22 | 11 |
| xor4-a0-s0 | 6 | 29 | 29 | 14 | – |
| xor4-a0-s1 | 7 | 27 | 32 | 14 | – |
| xor4-a0-s2 | 6 | 25 | 32 | 14 | 7 |
| xor4-a1-s0 | 8 | 32 | 32 | 16 | – |
| xor4-a1-s2 | 7 | 26 | 32 | 15 | **6** |
| xor4-a2-s1 | 10 | 36 | 53 | 24 | – |
| fold-a0-s0 | 7 | 29 | 29 | 15 | – |
| fold-a0-s1 | 7 | 27 | 34 | 15 | – |
| fold-a0-s2 | 7 | 25 | 34 | 15 | 7 |
| fold-a1-s0 | 8 | 37 | 39 | 18 | – |
| fold-a1-s2 | 7 | 28 | 42 | 18 | 8 |
| fold-a2-s0 | 10 | 39 | 45 | 21 | – |
| fold-a2-s2 | 10 | 39 | 46 | 21 | 11 |
| bump-a0-s1 | 7 | 26 | 37 | 16 | – |
| bump-a1-s0 | 7 | 28 | 38 | 17 | – |
| bump-a1-s1 | 7 | 26 | 39 | 17 | – |
| bump-a2-s1 | 11 | 36 | 43 | 20 | – |

(– = TJ not applicable: the frozen rule predicts seed s2 only. The
worst TB entry is 27 bytes ≈ 3.9× row zero; TM worst 53 = 5.3×.)

## Mechanisms (all registered, all matching the frozen predictions)

1. **Structural kill (H032 clause L2, instantiated):** the template
   field ALONE ≥ the row-zero floor on 22/22 (TB), 22/22 (TM), 21/22
   (TP) nonconstant nets. TB pays 5+3w ≈ 19–21 bytes (w = 8–11), TM
   5+#p·w ≈ 26–45 bytes (w = 11–14), TP's amortized share C_cell/3 ≈
   7–14 bytes — all dead at zero residual against a ~7-byte floor.
2. **L3 refuted at K = 3, as anticipated:** per-cell measured per-net
   gain at the gate is ≤ 0 on 11 of 12 cells (K* = ∞); the single
   positive cell (xor4-a1, +4 bits mean gain) needs **K* = 51.2 seeds**
   to amortize C_cell = 205 bits — 17× the corpus's K = 3.
3. **No collision win at the identity budget:** b = 8 residual streams
   created 0 and DESTROYED 16 row-zero duplicate-weight collisions
   (entry-wise templates split equal weights; +1 byte each on 8
   nets × TM/TP). TB is provably collision-neutral (P-TB: shift
   invariance, 36/36) — it ties row zero's residual exactly and loses
   by its template field alone.
4. **Cross-seed weight chaos (the lane's finding):** LOO residual ℓ∞
   radii EXCEED the raw weight scale on most cells (e.g. TM radius
   927/256 vs weights ≤ 333/256-scale layers on pwl3-a0-s0); seeds
   agree in FUNCTION space (WP-H's constant nets), not in weight space.
5. **The one win dissected:** xor4-a1's anchor s1 is functionally
   constant (125/256), so the LOO template = mean(nonconstant s0,
   constant s1) concentrates s2's residual; at b = 3 the symbol stream
   codes in 6 bytes and the candidate passes the gate. Genuine, narrow,
   anchor-dependent, and gone at ε ≤ 1/256 — a sibling-anchor effect
   (Mentzer pattern), not evidence of shared template structure.

## Surprises (recorded, never silent)

1. **The exact certified constancy decomposition is 14 constant / 22
   nonconstant, NOT the WP-H report's 15/21.** WP-H's own frozen JSON
   matches neither its prose (curve-signature count = 13, pre-freeze
   verification) nor the certified truth: **fold-a1-s0 is nonconstant**
   (b3 = 63/64 but certified error vs the constant 0.4065 — the prose
   counted 3 fold constants; the frozen fold curves show 2), and
   **bump-a0-s2 is constant BY CANCELLATION** (certified f ≡ 83/256 =
   b3 with ACTIVE hidden structure; quantization breaks the
   cancellation, so the bias-signature method misses it). The exact
   classification governs the bars; the bar threshold (11) is
   insensitive either way. Flagged for the orchestrator: WP-H's report
   prose surprise #2 should read 14/22 with bump-a0-s2 the interesting
   cancellation specimen.
2. The single TJ strict win (above) — the only registered number that
   moved against the frozen prediction (BAR-2 for TJ was predicted 0).
3. Nothing else moved: all four kill predictions (BAR-1 × 3, BAR-J,
   TB/TM/TP BAR-2) confirmed exactly as stated in skeleton §8.

## Headline

**The cheapest baseline family is killed by measurement:** trained toy
weights are entropy-compressible but carry NO shared-template signal —
per-layer means, leave-one-out seed means, and pooled cell means ALL
lose to plain per-layer entropy coding of the raw quantized weights at
every matched certified error (0/22 at 25%; template field alone kills
22/22, 22/22, 21/22; L3 refuted at K = 3 with K* = 51 on the only
positive cell) — with ONE narrow exception recorded: a sibling-anchored
LOO residual saves 1 byte on 1 of 22 nets at ε ≤ 1/16 (gone at 1/256).
This is the directive's honest kill record for the shared-template
family: "predict the mean" is dominated by "code the symbols" at this
scale.

## Cost and artifacts

- ≤ 10 CPU-min budget: used 30.1 s wall, ONE process, nice 19. No
  heavy-slot contention (exp-045 untouched). Lane touched only
  `audits/wp-p1-shared-template/`; targeted git add only;
  `research-lean` and other lanes' dirs untouched.
- Commit chain: LIVENESS (772184a, updated with the pre-freeze
  verification) → skeleton (c4f2840) → dated pre-run correction
  (667c1b7) → executor (5252991) → results + run output + this report.
  Artifacts: LIVENESS.md, skeleton.md, executor.py, results-wpp1.json,
  run-output-wpp1.txt, report.md. Random-control curves (context,
  9 nets × 4 families × 11 budgets) are in results-wpp1.json.
- Honest status: PROVISIONAL — the orchestrator adjudicates; no
  novelty claim (mean/LOO templates are textbook; the contribution is
  the certified-error-scored kill record with fully-priced self-costs).
