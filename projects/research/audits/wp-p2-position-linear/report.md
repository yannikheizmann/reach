# WP-P2 report — position-indexed linear/bilinear predictors, self-costed (K=1)

Frozen prereg `skeleton.md` (efb57be + 8fafa99 + dated pre-run corrections
24184b1, df62313, 92bafff — all BEFORE any run). Instrument = WP-H and row
zero (`wp-harness-protocol/results-wph.json`), imported, never recomputed.
PROVISIONAL §18/§28 until the orchestrator adjudicates.

**Verbatim stamps (this lane's registered run — one process, `nice -n 19`):**
`WP-P2 executor — start Sun Nov 22 13:41:53 CET 2026` → `end Sun Nov 22
13:42:52 CET 2026  wall 59.0s`; in-process smoke gate 741/0, then 1397
checks, 0 fails, exit 0, P7 determinism byte-identical. Standalone smoke re-run: `Sun Nov 22 13:41:35` → `13:41:42 CET 2026`.

**Concurrent-lane note (never silent):** a SECOND provisional WP-P2 lane ran
the same registered battery 90 s earlier (`13:40:25`→`13:41:18`, wall 53.5 s)
and committed `report.md` (faf2541, preserved in history; superseded here).
The two runs agree on EVERY number (same table, medians, 0-hit bars, 1397/0
each) — an unplanned cross-process P7 confirmation. Artifacts here are THIS
lane's run; the sibling's extra datum is verified below, with credit.
Adjudication item: two provisional lanes completed; both identical.

## Headline

**ALL FAMILIES LOSE — the §7 K=1 self-prediction holds on every bar.**
The parameter field ALONE (5 + d·w bits) exceeds row zero's bytes* on
**22/22 nonconstant nets** for both g-lin and g-bil — the structural
kill (WP-T clause L2) is total, before any residual is coded: trained
toy weights are predictable-entropy but not position-predictable.

## Per-net table — exact-nonconstant trained set (22), bytes*(ε≤1/16)

| net | row zero | g-lin | g-bil | g-shared share | lin param B |
|---|---|---|---|---|---|
| bump-a0-s1 | 7 | 21 | 24 | 15 | 16 |
| bump-a1-s0 | 7 | 23 | 28 | 16 | 16 |
| bump-a1-s1 | 7 | 23 | 30 | 16 | 17 |
| bump-a2-s1 | 11 | 25 | 35 | 19 | 16 |
| fold-a0-s0 | 7 | 25 | 33 | 15 | 19 |
| fold-a0-s1 | 7 | 23 | 29 | 15 | 17 |
| fold-a0-s2 | 7 | 23 | 28 | 15 | 17 |
| fold-a1-s0 | 8 | 29 | 36 | 17 | 22 |
| fold-a1-s2 | 7 | 26 | 31 | 17 | 19 |
| fold-a2-s0 | 10 | 29 | 39 | 20 | 19 |
| fold-a2-s2 | 10 | 29 | 42 | 20 | 19 |
| pwl3-a0-s0 | 7 | 25 | 29 | 15 | 19 |
| pwl3-a0-s1 | 7 | 25 | 31 | 15 | 19 |
| pwl3-a0-s2 | 7 | 27 | 31 | 14 | 21 |
| pwl3-a2-s0 | 11 | 28 | 38 | 20 | 19 |
| pwl3-a2-s2 | 10 | 29 | 38 | 20 | 19 |
| xor4-a0-s0 | 6 | 23 | 28 | 14 | 17 |
| xor4-a0-s1 | 7 | 23 | 30 | 15 | 17 |
| xor4-a0-s2 | 6 | 23 | 29 | 15 | 17 |
| xor4-a1-s0 | 8 | 26 | 32 | 15 | 19 |
| xor4-a1-s2 | 7 | 22 | 27 | 15 | 17 |
| xor4-a2-s1 | 10 | 27 | 38 | 22 | 17 |

Row zero bytes* at 1/16: min 6 / median 7 / max 11; g-lin 21/25/29;
g-bil 24/31/42; g-shared share 14/15/22. ε=1/256: rz 7/7.5/11, lin ≥ 22,
bil ≥ 29, 0 hits — same verdict, colder.

## Frozen-bar verdicts (skeleton §5; exact integer tests, never shopped)

- **BAR-1 g-lin / g-bil: DOES NOT REGISTER** — hits25 = 0 of 22 each
  (needs ≥ 11). **BAR-2 both: DOES NOT REGISTER** — 0 strict wins.
- **BAR-S g-shared (K=3): DOES NOT REGISTER** — 0 of 22, 0 wins, median
  share 2.14× row zero.
- **Cell totals (context): 0/12 cells** ≥ 25% under the row-zero sums
  (best 45 B vs 21 B; C(G) = 185–278 bits ≈ 23–35 B per cell alone).
- Median ratios at 1/16: lin 3.29×, bil 4.14×, shared 2.14× row zero.

## Registered decomposition (context, §5)

- **Structural kill (L2): 22/22** — param_bytes ≥ row-zero bytes* for BOTH
  lin (d=13, w=9–12 → 16–21 B) and bil (d=18/18/21 → 24–30 B); at K=3,
  C(G)/3 ≈ 8–12 B still ≥ the whole ~5–11 B floor. Dead at zero residual.
- **Fit real but unpayable:** median residual radius ρ∞ = 1.22 (lin) /
  0.77 (bil); distinct symbols at identity fall −3 / −6 vs row zero — a
  collapse worth ~1 byte against a field costing ~3× the whole floor.
- **Context populations:** constants (14): lin 20–30 B vs rz 5–10 B;
  random (9): lin 16–24 B vs 3–9 B — nothing "free" once self-costed.
  Random exactness (dated correction confirmed): no identity budget on
  random nets — ε(W, W′_10) = 55/131072 on rnd-a0-s1; reported as data.

## Surprises (never silent)

1. **C-const MISMATCH:** exact vertex-scan constancy = **14 constant /
   22 nonconstant** (fold 2, not 3) vs WP-H's post-hoc 15/21; the exact
   classification governs (§4); threshold ceil(22/2) = 11; no verdict
   changes under either count. Cross-checks: WP-P1's independent
   pre-freeze scan found the same 14/22; the sibling lane (faf2541)
   verified box- and 64×64-grid constancy agree on the same 14, and
   that WP-H's frozen curves hold only 13 bias-rounding-only nets —
   their "15, fold 3" matches neither (tally slip; WP-H's registered
   all-36 bars unaffected).
2. **Quantization wakes dead gates (sibling lane's datum, VERIFIED here
   against the frozen curves):** bump-a0-s2 is EXACTLY constant (≡ 83/256,
   same value as its twin bump-a0-s0), yet its row-zero b=1 candidate
   errs **173/256** — far above the 45/256 bias-rounding scale shared by
   the other 13 constants. Coarse quantization can wake a dead ReLU
   gate and un-constant a constant net: curve-signature constancy tests
   undercount; exact vertex classification is the right instrument.
3. No family registered anything — §7 held in full. The smoke battery
   caught three executor defects pre-run (24184b1, df62313, 92bafff);
   the instructive one: the frozen R-corrupt target was functionally
   invisible on a constant net — falsifier targets must be live params.

## Cost, artifacts, status

This run: 57.32 user + 0.46 sys CPU-sec (≈ 0.96 CPU-min ≤ 10 budget),
wall 59.0 s, one process, `nice -n 19`, 49.6 MB peak RSS. Artifacts:
`results-wpp2.json`, `run-output-wpp2.txt` (verbatim),
`smoke-output-wpp2.txt`, `LIVENESS.md` (found-state audit). Chain:
5239cfb → 6ae2665 (smoke) → 1ef308e (run) → 0feec74 → 15d628f → this
trim (supersedes sibling faf2541, preserved in history). Lane dir only;
nothing heavy (exp-045 untouched). Adjudication items: (a) 14/22
population correction propagates to WP-H's note and the "honest fight";
(b) curve-signature constancy undercounts (bump-a0-s2); (c) no further
per-net parameterized-family budget at this scale without beating the
~7 B floor with ≤ ~10 parameters.

**Status: COMPLETE (kill record; PROVISIONAL until adjudicated).**
