# WP-P6 report — FLOW/DENSITY predictor lane (PROVISIONAL worker)

**Registered run 2 (attempt 2) — ALL PASS, exit 0.**
Verbatim stamps: start `Sun Nov 22 14:22:56 CET 2026`,
end `Sun Nov 22 14:27:11 CET 2026`, wall 254.8 s (single process, nice 19,
≤10 CPU-min bar met). Executor: `executor.py`, skeleton commits
`f69a89c`, `1df216a` (corrections #1–2), `0dffadd` (correction #3),
`7a7bbea` (correction #4, dated pre-run, instrumentation only).

## Headline

**KILL — structural, both kill bars register 22/22, matching the frozen
self-prediction exactly.** The learned-density lane (per-cell diagonal
Gaussian → exact arithmetic coding, priced model cost) loses to row zero
(entropy coding) on every non-constant net at the exp-024 corpus scale:

- **BAR-KILL (L2):** the amortized model share ALONE (20/21/27 B,
  frozen 25 bits/coordinate, K=3) ≥ row-zero bytes* on **22/22**.
  The family is dead at zero residual before any code bit is spent —
  the same WP-P1/WP-P2 parameter-field mechanism, from the density
  side (cross-seed exact-constant coordinates: 1/256 ≈ 0.4%, so the
  pooling mechanism that could have made the density cheap is absent).
- **BAR-KILL-STRONG (steelman):** code-length bytes ALONE (model cost
  excluded) ≥ row-zero bytes* on **22/22** — even a FREE density model
  loses: the fitted Gaussian's own code (near-free straddling bins at
  small b) is still 10–28 B vs row zero's 6–11 B at their respective
  feasible b under the same certified-error gate.
- No favorable bar registers (BAR-1, BAR-1c, BAR-2 all 0); **L3
  refuted at K=3** (no positive-gain net anywhere, K* undefined on all
  11 evaluated cells); **D2 skipped by rule** (BAR-1 did not register).
  No conditional flow was spent — the scoped slot (exact-residual
  composition on the integer grid with priced side fields) is closed by
  the unconditional family alone.

## Bar verdicts (frozen bars, frozen predictions)

| Bar | Result | Predicted |
|---|---|---|
| BAR-1 (D1: 4·D1 ≤ 3·rz, ≥11/22) | 0/22 — DOES NOT REGISTER | 0/22 ✓ |
| BAR-2 (D1 strict wins, ≥1) | 0 — DOES NOT REGISTER | 0 ✓ |
| BAR-1c (D1c, K=12) | 0/22 — DOES NOT REGISTER | 0/22 ✓ |
| BAR-KILL (share alone ≥ rz, ≥11/22) | 22/22 — REGISTERS | 22/22 ✓ |
| BAR-KILL-STRONG (free model loses, ≥11/22) | 22/22 — REGISTERS | 22/22 ✓ |
| BAR-L3 (amortization K*) | refuted at K=3, no positive-gain cell | refuted ✓ |
| BAR-E (exactness) | P-E 288/288 bitwise; loader P1–P4 173/173; b=8 identity 36/36; battery 473/0; production ×2 byte-identical | pass ✓ |
| D2 (1-step flow) | skipped by rule | skipped ✓ |

Median D1/rz ratio at gate 1/16: **5.0** (min 4.364, max 6.143) — the
pre-freeze float heuristic predicted median 5.00 (min 4.36, max 6.14).

## Per-net table vs row zero (gate 1/16, bytes; 22 non-constant trained)

rz = frozen row-zero bytes*; d1 = D1 total (code + share);
d1c = corpus-level pooled (K=12); free = code-only steelman (share
excluded, conservative); share = D1 amortized share.

| net | rz | d1 | d1c | free | share | d1/rz |
|---|---|---|---|---|---|---|
| bump-a0-s1 | 7 | 32 | 17 | 12 | 20 | 4.57 |
| bump-a1-s0 | 7 | 34 | 22 | 13 | 21 | 4.86 |
| bump-a1-s1 | 7 | 35 | 23 | 14 | 21 | 5.00 |
| bump-a2-s1 | 11 | 48 | 33 | 22 | 27 | 4.36 |
| fold-a0-s0 | 7 | 33 | 21 | 14 | 20 | 4.71 |
| fold-a0-s1 | 7 | 38 | 25 | 18 | 20 | 5.43 |
| fold-a0-s2 | 7 | 35 | 22 | 15 | 20 | 5.00 |
| fold-a1-s0 | 8 | 40 | 28 | 19 | 21 | 5.00 |
| fold-a1-s2 | 7 | 43 | 28 | 23 | 21 | 6.14 |
| fold-a2-s0 | 10 | 50 | 33 | 23 | 27 | 5.00 |
| fold-a2-s2 | 10 | 50 | 34 | 24 | 27 | 5.00 |
| pwl3-a0-s0 | 7 | 41 | 27 | 21 | 20 | 5.86 |
| pwl3-a0-s1 | 7 | 39 | 25 | 19 | 20 | 5.57 |
| pwl3-a0-s2 | 7 | 36 | 23 | 16 | 20 | 5.14 |
| pwl3-a2-s0 | 11 | 49 | 33 | 23 | 27 | 4.45 |
| pwl3-a2-s2 | 10 | 46 | 30 | 20 | 27 | 4.60 |
| xor4-a0-s0 | 6 | 34 | 22 | 14 | 20 | 5.67 |
| xor4-a0-s1 | 7 | 37 | 24 | 17 | 20 | 5.29 |
| xor4-a0-s2 | 6 | 30 | 17 | 10 | 20 | 5.00 |
| xor4-a1-s0 | 8 | 38 | 27 | 17 | 21 | 4.75 |
| xor4-a1-s2 | 7 | 36 | 25 | 15 | 21 | 5.14 |
| xor4-a2-s1 | 10 | 54 | 33 | 28 | 27 | 5.40 |

D1c beats D1 on every net (pooled K=12 amortizes the share to 5/6/7 B)
but still loses to row zero everywhere. Random-net curves recorded in
`results-wpp6.json` (9 nets, same machinery). 1/256-gate numbers also
recorded there. Byte pinning: 647/648 sweep points pinned exactly
(the one unpinned point uses the conservative upper bracket, recorded);
**0 escapes** in production (the 12σ same-side clip never fires on
nets the model was fit to; R-escape control fired correctly in the
battery).

## Run record (loud, not silent)

1. **Run 1 (14:11:29–14:17:50 CET, 1039/0, ALL PASS) is VOID**: the
   executor priced the model share from `len(model[0]) == 2` (the
   (μ̂,σ̂) pair) instead of the coordinate count (19/20/25), recording
   share 3 B instead of the frozen 20/21/27 B. Every share-dependent
   number was wrong (BAR-KILL recorded 0 hits — a bug artifact; median
   ratio recorded 2.51). Share-independent machinery (fits, exact code
   lengths, P-E bitwise, R-calib, escapes, determinism, and
   BAR-KILL-STRONG, which excludes the share) was correct.
   Artifacts: `results-wpp6.run1-VOID.json` (bound strings >400 chars
   elided for repo size, documented; all counts/bars verbatim),
   `registered-run-log.run1-VOID.txt`.
2. **Run 2 attempt 1 (14:20:28 CET) crashed (exit 2)** after battery
   (473/0) and production pass 1: the writer's K3-style assert
   re-parsed the new ELIDED serialization markers as Fractions. Fixed
   (marker-format assert); log kept as
   `registered-run-log.run2-attempt1-CRASH.txt`.
3. **Run 2 attempt 2 (registered, above): ALL PASS.** Guards now pin
   the frozen constants (coords 19/20/25 per arch; share bytes
   20/21/27 D1, 5/6/7 D1c) and kill the run on mismatch.

## Surprises (declared, none silent)

- **Executor model-share bug** (run 1 void) — found by cross-checking
  the run-1 BAR-KILL 0-hits against the frozen pencil (share 20/21/27
  B vs rz 6–11 B could not miss); the recorded 3 B share betrayed
  `len(model[0])`.
- **107 MB results file**: exact code-bit bounds at small b
  legitimately carry ~10^4-digit dyadic rationals (certified tail
  bound E ≈ 11800 bits at t ≈ 128). Serialization now elides bounds
  over 400 chars to an exact size marker (`fmt_frac`); scored byte
  counts are computed from the full exact bounds before serialization,
  and Python's 4300-digit int→str limit was lifted in-process
  (correction #4).
- **Prediction fidelity**: the float heuristic's (median 5.00, min
  4.36, max 6.14) matched the exact run to the printed digit — and the
  honest self-prediction (structural death) was right on every bar.
- **The free-model steelman is the harder kill**: the Gaussian's own
  code loses to the empirical-histogram coder of row zero on all 22
  nets before the model cost is even discussed — density shape misfit,
  not just pricing, kills the lane.

## Cost and status

Registered run 254.8 s wall (single process, nice 19); two standalone
battery passes (472 checks, byte-identical) before it; total lane
cost dominated by run 1 + crashed attempt, all logged. Exactness
discipline held end to end: no float in any value path (R-float
raises, verified), all code lengths exact rationals with certified
bounds, model parameters priced as data (25 bits/coordinate), row zero
imported and never recomputed.

**Verdict: KILL, structural (L2 parameter field + steelman code
shape), 22/22 on both kill bars; D2 not spent; lane closed.**
