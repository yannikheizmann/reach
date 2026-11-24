# exp-021 analysis — REGION-at-d3: the finding-22 win survives the dimension lift, and narrows for measured reasons

Run-2 verdict: **ALL_PASS — 18,227 checks, 0 fails, 952 nets,
143.0 s wall** (results/results.json; run-1's FAIL preserved in
run-output-run1.txt + results/results-run1.json, see §3).

## §1 Question and answer

**Q (STATE next-action 1):** does the exp-018 finding-22 win
(function-level REGION rep strictly dominating NET and CELLS on
registered ops/bytes, with massive canonicalization collapse)
survive the lift from d=2 to d=3?

**A: YES on every headline, with quantified narrowing.**

| family (n) | ops REGION/NET | bytes REGION/NET | d=2 reference |
|---|---|---|---|
| embedded (408) | 14/35 = **2.50×** | 202/352 = **1.74×** | 10/31 = 3.10×, 154/320 = 2.08× |
| tilted (408) | 14/35 = **2.50×** | 202/352 = **1.74×** | same |
| non-prism (136) | 21/48 = **2.29×** | 396/464 = **1.17×** | same |

**Canonicalization:** all 952 nets collapse to exactly **3
byte-identical canonical REGION objects** (one per family; the
stored objects are in results.json):

- A: pieces {0, x₂}, wall {x₂ = 0}, table {0→0, 1→1};
- B: pieces {0, x₂+x₃}, wall {x₂+x₃ = 0}, table {0→0, 1→1};
- C: pieces {0, x₃, x₂, x₂+x₃}, walls {x₃=0, x₂=0}, table
  {(b₂,b₃): 00→0, 01→x₃, 10→x₂, 11→x₂+x₃}.

The entire three-family universe — 952 parameter-quantized
circuits — IS three tiny geometric objects. This is the
interpretability headline, unchanged in kind from d=2.

## §2 Predictions vs outcomes (P-A..P-H)

| prediction | outcome |
|---|---|
| P-A extraction correctness | PASS 952/952: wall sets == analytic sets exactly; pieces == 2/2/4 == machinery f_R³; grid gates A/B/C zero failures (1,366 exact-Fraction routings per net: 125 tie-inclusive + 512 strict-side + 729 big-box); table sizes 2/2/4 |
| P-B canonicalization | PASS: 408→1, 408→1, 136→1; byte-identical |
| P-C ops win | PASS 952/952 (14<35, 14<35, 21<48) |
| P-D bytes win + ordering | PASS 952/952 after E-021-1 (see §3): REGION < NET < CELLS on bytes; CELLS == the four-ν-class table exactly (A/B: 791×204, 727×102, 661×102; C: 1771×68, 1579×34, 1381×34) |
| P-E ops-ordering flip | PASS 952/952: embedded+tilted REGION(14) < NET(35) ≤ CELLS(36) — the d=2 ordering REGION<CELLS<NET FLIPS at d=3; non-prism keeps REGION(21) < CELLS(43) < NET(48) |
| P-F margins | PASS 952/952: exact registered ratios (2.50/2.50/2.29 ops; 1.74/1.74/1.17 bytes) |
| P-G wall minimality | PASS: every wall of every net load-bearing (removal → feasible reduced pattern meeting two pieces, exact dim3d check; 1,088 wall checks); F-5' labeling per README §3.4 (necessity argument dimension-generic, stated; sufficiency machine-checked; edge-touch case exercised) |
| P-H conversion cost | PASS (honest): median 36, max 115 dim3d calls/net; 0.15 s/net including all gates; one-time |

## §3 The run-1 failure (preserved; the discipline working)

Run-1 (147.9 s) returned **238 FAILs / 18,227 checks**: exactly
the 119 ν=−1 nets (51 A + 51 B + 17 C) failing the two CELLS
checks (`sum_k`, `bytesC`) — and nothing else. Diagnosis
(diag_run1.py, machine-verified): at ν=−1 the masked first-row
form duplicates the third row at every s₁=0 parent (z₁ = −νu₂ =
u₂ = z₃), dropping k_s by 1 per affected parent. The d=2
registration had this class documented and merged (exp-018:
Σk = 5 for ν ∉ {0,−1}, else 4); the d=3 port omitted it. The
probe missed it because no ν=−1 witness was frozen.

What this episode shows, honestly recorded:
- The registered-run gate did its job: a wrong registered
  expectation cannot pass silently; the failure pattern (only
  ν=−1, only the two CELLS checks, uniform across families)
  pinpointed the mechanism immediately.
- The witness-strata lesson: probe witnesses must cover every
  STRUCTURAL parameter class of the grid, not just sign strata.
  The grid has four ν-classes, not three; the corrected
  registration and the re-probe (21 witnesses) encode this.
- At d=3, exactly as at d=2, the ν=0 (zero-form drop) and ν=−1
  (dupe-merge) classes coincide in totals — the correction was a
  porting fix, not a new phenomenon; no REGION-side value was
  affected (walls, pieces, terms, tables, all gates passed in
  run-1 too).

## §4 Findings

1. **The win survives, and narrows for measured reasons.** Ops
   ratio 3.10× → 2.50× (embedded/tilted), 2.29× (non-prism);
   bytes ratio 2.08× → 1.74×, 1.17×. Drivers: (a) byte cost per
   affine form grows with dimension ((d+1) = 4 vs 3 rationals
   per term/plane); (b) the non-prism function has genuinely
   more pieces (P=4: the intrinsic kink structure grows with the
   coordinate count) while its NET gains only parameters;
   (c) W stays ≤ 2, so the ops win (7W+7 vs 13n1+9) degrades
   gracefully.
2. **The first measured d=2↔d=3 representation-ordering flip
   (P-E).** At d=3, for the prism families, the computation-level
   CELLS form is no longer strictly between REGION and NET on
   ops: a z-query costs 7 (not 5) while the NET's dense layers
   grow proportionally less, so CELLS (36) ≥ NET (35). The
   non-prism family (n1=3: more parents amortized per query)
   keeps CELLS (43) < NET (48). CELLS remains worst on bytes
   everywhere, by huge margins (661–1771 vs 202–396).
3. **Canonicalization is dimension-robust.** 952 nets → 3
   objects; the collapse is driven by the f-collapse (the z₁=z₂
   design dupe) and is independent of (w, δ, ν), M, and the
   ν-class — the ν=−1 nets (whose CELL-level structure differs!)
   still produce the byte-identical family REGION object.
4. **F-5′ (wall minimality) holds at d=3 at family scale.**
   Extracted walls == the analytic wall sets exactly; every wall
   load-bearing (necessity direction machine-checked per net);
   the d=3-specific EDGE-TOUCH case (non-prism pieces 0 and
   x₂+x₃ sharing only the line {x₂=0 ∧ x₃=0}) is routed
   correctly by the ≥0 tie convention, with the tie points
   included in grid A. The general-position analytic argument is
   stated dimension-generic (README §3.4); full d=3 generality
   beyond these families remains conjecture-grade, as
   registered.

## §5 Honest scope

- Universe: the three exp-020 families (952 nets), d=3, n1 ∈ {2,3},
  n2 = 3, the frozen exp-013 weight pattern. NOT shown: general
  architectures, deeper nets, d ≥ 4, other weight patterns,
  asymptotics, wall-clock claims.
- The margins are REGISTERED-model margins (worst-case dense op
  counts, 16-bytes-per-rational storage); they are model-derived
  and family-constant by construction — the run validates the
  models, it does not simulate hardware.
- The analytic F-5′ claims carry exactly the registered labeling;
  nothing in this run upgrades the conjecture-grade parts.

## §6 Costs

- Run-2: 143.0 s wall for 952 nets INCLUDING all grid gates
  (~1.3M exact-Fraction routings + net evaluations); 0.15 s/net.
- Conversion (one-time): median 36 dim3d calls/net (max 115);
  vs the exp-020 readout baseline 260.6 s for the same universe —
  the REGION build is cheaper than the readout sweep it builds
  on.
- Artifacts: results.json ~213 KB (per-net scalar rows + the 3
  canonical objects); run-1 artifacts preserved (~213 KB).

## §7 Next directions (updated STATE order)

1. OQ6 sharpening: #walls as a lower bound on distinct query
   lines (does the wall inventory lower-bound any routing
   representation? — links finding 24's inventory to F-5').
2. General-architecture wall inventory / third family /
   ε₁-necessity (E2/E3/E4 directions kept alive).
3. Claim-A formal proof mini-project (the d=2 statement, now
   with the d=3 evidence base).
4. Critic audit cycle for exp-021 per knowledge/CRITIC-PROTOCOL.md
   (chunked envelope; independent recompute against the committed
   rows; chronology check run-1 preserved → E-021-1 → run-2).
