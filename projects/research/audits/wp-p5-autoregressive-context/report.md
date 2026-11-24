# WP-P5 — autoregressive/context coding of the weight symbols — report

- Lane: `audits/wp-p5-autoregressive-context/`. PROVISIONAL §18/§28; the
  orchestrator adjudicates. Prereg: `skeleton.md` (commit 8919b35 + the
  dated pre-run correction in 4d8322e, both pushed BEFORE the run).
  Executor: `executor.py` (4d8322e + the dated writer fix, see
  surprises). Raw data: `results-wpp5.json`, `run-output-wpp5.txt`
  (verbatim), `smoke-output-wpp5.txt`, `executor-CRASH.txt` (run-1,
  preserved verbatim).
- Clock stamps (verbatim from `date`): start `Sun Nov 22 13:59:51 CET
  2026`, end `Sun Nov 22 14:00:34 CET 2026`. Wall 13.2 s, ONE process,
  nice 19, python 3.12.0. Total 595 checks, 0 FAILS (incl. the imported
  WP-H battery + P1–P4 loader controls). Judge: H032 Corollary 1 / L3
  per net; instrument = the imported WP-H overlay-vertex scan
  (adjudicated); row zero = the frozen `results-wph.json`, recomputed
  and cross-checked BITWISE (P-E: 45 nets × 11 budgets, full curves).
  Constancy: exact vertex scan = the frozen 22-list (P-C, 14/22).

## Verdicts per frozen bars (gate ε ≤ 1/16 primary; "registers" = ≥ 25%
## under row zero, i.e. 4·T ≤ 3·rz, on ≥ 11 of 22; BAR-2 = any strict win)

- **BAR-1: DOES NOT REGISTER for ALL FIVE models** — hits25 = 0/22 each
  (M-SEQ, M-SEQ1, M1A-plug, M1A-KT, MSG-KT). Median ratios vs row zero
  at 1/16: M-SEQ 3.14, M-SEQ1 3.15, M1A-plug 1.00, M1A-KT 2.71,
  MSG-KT 3.00. At ε ≤ 1/256: 3.88, 3.88, 1.00, 3.46, 3.71.
- **BAR-2 (strict wins): REGISTERS for M1A-plug ONLY** — **4/22 at
  ε ≤ 1/16** (bump-a2-s1 10 vs 11 @b6; fold-a1-s0 7 vs 8 @b5; pwl3-a2-s0
  10 vs 11 @b6; xor4-a1-s0 7 vs 8 @b6) and **9/22 at ε ≤ 1/256** (all
  1-byte, all at b=8: bump-a1-s0/s1, bump-a2-s1, fold-a1-s0, fold-a2-s0,
  pwl3-a2-s0, xor4-a1-s0/s2, xor4-a2-s1). All other models: 0 wins at
  both gates. Every win is exactly 1 byte; never 25%.
- **BAR-C (corpus Way-S share vs row-zero share, b=8): no arch under**
  — a0 163/6 ≈ 27.2 B vs 7.0; a1 179/6 ≈ 29.8 vs 7.75; a2 40 vs 10.75
  (3.7–3.9×). Random corpora (K=3): 17 B at b=8 vs 19.5–29.9 row zero —
  negative gains there too (ḡ ≈ −15 bits/net).
- **BAR-K (the H032-L3 datum): K\* = ∞ on all 3 archs at ALL 11
  budgets** — the LOO per-net gain ḡ is NEGATIVE everywhere: −26.4
  (a0,b0) to −260.5 (a2,b8) bits/net. No break-even corpus size exists
  for the per-position table: the gain itself is negative, not merely
  un-amortized. C(G) = 339–966 bits/arch is dead weight at every b.
- **Way-F theorem instantiated (skeleton §2):** field-priced totals =
  3031/3342/4574 bits vs row-zero 620/679/966 at b=8 (4.7–4.9×) ≥
  row zero strictly, as proved.

## Per-net table (22 nonconstant trained; bytes at ε ≤ 1/16;
## corpus models show the per-net share = corpus bytes/12)

| net | rz | M-SEQ | M-SEQ1 | M1A-plug (b) | M1A-KT | MSG-KT |
|---|---|---|---|---|---|---|
| pwl3-a0-s0 | 7 | 25 | 25 | 7 (7) | 22 | 25 |
| pwl3-a0-s1 | 7 | 91/4 | 137/6 | 7 (6) | 21 | 24 |
| pwl3-a0-s2 | 7 | 41/2 | 62/3 | 7 (5) | 20 | 22 |
| pwl3-a2-s0 | 11 | 137/4 | 103/3 | **10** (6) | 28 | 31 |
| pwl3-a2-s2 | 10 | 125/4 | 377/12 | 10 (5) | 25 | 28 |
| xor4-a0-s0 | 6 | 41/2 | 62/3 | 7 (5) | 16 | 18 |
| xor4-a0-s1 | 7 | 91/4 | 137/6 | 7 (6) | 21 | 23 |
| xor4-a0-s2 | 6 | 95/6 | 49/3 | 6 (3) | 12 | 14 |
| xor4-a1-s0 | 8 | 151/6 | 101/4 | **7** (6) | 22 | 24 |
| xor4-a1-s2 | 7 | 137/6 | 23 | 7 (5) | 18 | 19 |
| xor4-a2-s1 | 10 | 137/4 | 103/3 | 10 (6) | 27 | 30 |
| fold-a0-s0 | 7 | 109/6 | 37/2 | 7 (4) | 19 | 21 |
| fold-a0-s1 | 7 | 91/4 | 137/6 | 7 (6) | 19 | 21 |
| fold-a0-s2 | 7 | 41/2 | 62/3 | 7 (5) | 17 | 19 |
| fold-a1-s0 | 8 | 137/6 | 23 | **7** (5) | 25 | 28 |
| fold-a1-s2 | 7 | 151/6 | 101/4 | 7 (6) | 23 | 25 |
| fold-a2-s0 | 10 | 137/4 | 103/3 | 10 (6) | 28 | 31 |
| fold-a2-s2 | 10 | 137/4 | 103/3 | 10 (6) | 30 | 32 |
| bump-a0-s1 | 7 | 95/6 | 49/3 | 7 (3) | 11 | 14 |
| bump-a1-s0 | 7 | 61/3 | 83/4 | 7 (4) | 16 | 18 |
| bump-a1-s1 | 7 | 61/3 | 83/4 | 7 (4) | 16 | 19 |
| bump-a2-s1 | 11 | 137/4 | 103/3 | **10** (6) | 26 | 29 |

## Mechanisms (all matching the frozen predictions, one exceeding them)

1. **Corpus tables are dead by arithmetic, both ways.** Way F ≥ row zero
   strictly (theorem, instantiated 4.7–4.9×). Way S dies on the KT
   escape: at b=8 the conveyed alphabet is A = 4587–12625 (W̄ = 2293 to
   6312), so an unseen position symbol costs ≈ 12.2 bits against row
   zero's 46–70-bit plateau — cross-seed weight chaos (WP-P1's finding)
   confirmed at the coding level: positions hold ≈ no shared signal.
2. **K\* = ∞ by negative gain, not small K.** H032's L3 anticipated a
   break-even the corpus was too small for; the measured statement is
   stronger: the per-position table's out-of-sample gain is negative at
   EVERY (arch, b) — the table is anti-information at this scale.
3. **M1A-plug's 9 wins at 1/256 are the plateau bootstrap asymmetry**:
   order-1 codes s_1 under the symbol histogram + (n−1) pairs under the
   pair histogram ≈ 1.4 bits under order-0 at all-distinct b=8 —
   enough to flip ceil on 9/22 nets, never more than 1 byte. The 4
   wins at 1/16 come from genuine pair concentration at coarse b
   (3–7). Both are enabled by the DECLARED convention extension (free
   pair table); the self-costed sibling M1A-KT (priced alphabet field,
   sequential adaptive counts) gets **0 wins at 2.7×** — the win
   evaporates under self-costing. The asymmetry also cuts the other
   way: M1A-plug LOSES on 9 of the 14 constant nets (pair diversity
   exceeds symbol diversity on collapsed streams).
4. **MSG-KT:** the chain-rule identity (MSG-plug == row zero) verified
   as a live control; the self-costed sign|magnitude coder pays 3.0×.

## Surprises (recorded, never silent)

1. **M1A-plug's 1/256 win count (9/22) EXCEEDS the skeleton's predicted
   1–4 range** — the b=8 bootstrap-asymmetry mechanism was predicted as
   "< 1 byte after ceil" but flips ceil on 9 of 22 nets. The family's
   broadest life; still nowhere near BAR-1 (needs ≥ 2 bytes).
2. The 4 wins at 1/16 landed at the top of the predicted range.
3. K\* = ∞ via negative ḡ everywhere — stronger than the L3
   small-corpus reading.
4. Executor defects caught by discipline: the smoke battery caught a
   hand-stream error pre-run (HC-C omitted biases) and the HC-D
   skeleton slip (dated correction, 4d8322e); run-1 crashed in the
   WRITER ONLY (corpus shares reduce: 18/12 = 3/2 vs my (1,12)
   denominator whitelist) — preserved verbatim as
   `executor-CRASH.txt`, dated fix in the code, no science affected.

## Headline

**The autoregressive/context family is killed by measurement at this
scale, with one convention-flavored exception recorded:** NO model comes
within 25% of the mandatory entropy baseline on any of the 22
nonconstant nets (corpus per-position tables 3.1× median, Way-F ≥ row
zero by proof, K\* = ∞ on every (arch, b) with out-of-sample gains of
−26 to −261 bits/net, self-costed within-net context coders 2.7–3.7×) —
the ONLY life is the free-pair-table order-1 plug-in: 1-byte strict wins
on 4/22 nets at ε ≤ 1/16 and 9/22 at ε ≤ 1/256, which vanish under
self-costing. Trained toy weights are entropy-compressible but carry no
context signal a decoder can amortize: per-position cross-net tables are
anti-information, and within-net pair structure buys at most one byte.
This is the directive's honest kill record for family #5, parked with
the corpus preserved.

## Cost and artifacts

- ≤ 10 CPU-min budget: 13.2 s wall, ONE process, nice 19. No heavy-slot
  contention (exp-045 untouched). Lane touched only
  `audits/wp-p5-autoregressive-context/`; targeted git add only;
  `research-lean` and other lanes' dirs untouched.
- Commit chain: LIVENESS (c0f414f) → skeleton (8919b35) → executor +
  smoke 65/0 + dated pre-run correction (4d8322e) → writer fix + results
  + run output + this report. Artifacts: LIVENESS.md, skeleton.md,
  executor.py, smoke-output-wpp5.txt, executor-CRASH.txt (run-1),
  results-wpp5.json, run-output-wpp5.txt, report.md. Random-control
  corpora (K=3) and constant-net curves are in results-wpp5.json.
- Honest status: PROVISIONAL — the orchestrator adjudicates. Adjudication
  items: (a) whether the declared row-zero-convention extension (free
  pair table) legitimizes M1A-plug's BAR-2 registration, given the
  adjudicated P1-TJ precedent treated its 1-byte sibling win as
  "recorded, narrow"; (b) the negative-ḡ form of K\* = ∞ as the L3
  record for the theory thread; (c) no novelty claim (context coding is
  textbook; the contribution is the certified-error-scored, fully
  self-costed kill record with the K\* datum).
