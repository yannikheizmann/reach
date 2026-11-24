# λ237 (unit 253) — the multi-wall certified compression curve — REPORT

Status: COMPLETE — verdict **CONFINED (B)** at the frozen 1/16 gate;
all P-bars PASS. PROVISIONAL (§28) until the orchestrator adjudicates.

## Question, provenance, discipline

Plain question: how much structure does a certified error ε shed from
a network's skeleton — JOINTLY across the whole arrangement, not just
one wall? Goal: STORAGE. Scale: the frozen 28-net exp-038 cohort,
loaded exactly as λ112 loads it (run_fc1 → random_net(k) → reps.build;
wall counts == exp-051 frozen column 28/28; J1 order joins 28/28).
Box [−4,4]² (the frozen exp-041 data box; λ108's witness scope).
Prereg frozen at commit 3f85287 (skeleton.md) BEFORE any run; executor
+ smoke battery (ALL PASS) at 87f48d0; registered run below. λ108
machinery copied with provenance (never imported); probe_l92.py never
imported; exact Fractions throughout; one process, nice 19.

## The Lemma-2 extension (skeleton §1, PROVED there before the run)

After deleting wall-set S, f−g is PWL on the refined complex of each
coarsened cell (C cut by the S-walls meeting it); the sup is attained
on V(C) = feasible pairwise intersections of cons(C) ∪ deleted lines
(Lemma 2′); per-cell joint minimax = the same exact rational LP as
λ108 (Lemma 3′); d(S) = max over coarsened cells (λ108's frozen
per-cell convention); monotone in S (proved). No obstruction found.
Only new mechanics: the joint refined-vertex set + an exact exchange
LP (smoke-verified byte-identical to λ108's exhaustive enumeration on
10 net-2 cells) + a rank-consistency d=0 shortcut.

## Machine verification (all PASS; log: run-log.txt)

- Witness reproduction (K1): net 2 wall 4 = **6545/13092 byte-exact**
  through BOTH the λ108-copy singles path AND the joint S={4} path;
  full net-2 per-wall table == the λ108 report values.
- Zero-jump stratum (K2): **231/231** subsegments J2–J4 clean, 28/28.
- P3 J1 28/28; P4 wall counts 28/28; P6 monotone ladders; P7
  d(S_k) ≥ max single in S_k; P8 cell-area coverage == 64 at every
  computed level; P9 d(S_3) known for every net (computed or inferred
  by proved monotonicity from a gate exit at k<3); P9b every reported
  d an exact Fraction with its refined-vertex set recorded in
  results-l237.json (writer-guarded; RED-controlled in the smoke).
- Clock (verbatim `date`): start Sun Nov 22 12:53:17 CET 2026; end
  Sun Nov 22 12:53:47 CET 2026. Wall 30.8 s; op-counter 5,740,243;
  zero descopes (the deterministic op-cap never fired).

## FROZEN BARS (gate ε = 1/16; skeleton §3; never shopped)

- Median wall-shed fraction over 28 nets = **1/14 ≈ 7.1% < 25%**
  → bar (B), clause 1, fires.
- Nets reaching 3-wall deletion under the gate: **2/28 < 14**
  → bar (B), clause 2, fires.
- **VERDICT: CONFINED (B) — both clauses.** At certified error 1/16
  the certified ε-tier is single-wall-deep: the joint ladder sheds
  little beyond the zero-error (off-box/DEAD) walls on this cohort.
- **HEADLINE: median shed at the 1/16 gate = 1/14 ≈ 7.1% of walls
  (range 0 … 1/2).**

## Per-net compression curves (d(S_k) shown as exact-value floats;
structure: walls_left / coarsened cells; full exact data + all V(C)
in results-l237.json)

| net | n | k* | shed | ladder d(S_k) per level |
|---|---|---|---|---|
| rand01 | 4 | 1 | 1/4 | 0; 0.0134; **1.900 (exit)** |
| rand02 | 7 | 1 | 1/7 | 0; 0; **0.1071 (exit)** |
| rand03 | 5 | 1 | 1/5 | 0; 0.0171; **0.1063 (exit)** |
| rand04 | 6 | 1 | 1/6 | 0; 0.0192; **0.0644 (exit)** |
| rand05 | 4 | 0 | 0 | 0; **0.3788 (exit)** |
| rand06 | 7 | 3 | 3/7 | 0; 0; 0.0249; 0.0405; **0.0820 (exit)** |
| rand07 | 7 | 0 | 0 | 0; **0.1944 (exit)** |
| rand08 | 7 | 2 | 2/7 | 0; 0; 0; **0.1326 (exit)** |
| rand09 | 7 | 1 | 1/7 | 0; 0; **0.0909 (exit)** |
| rand10 | 4 | 2 | 1/2 | 0; 0.0490; 0.0603; **0.3310 (exit)** |
| rand11 | 3 | 0 | 0 | 0; **0.2748 (exit)** |
| rand12 | 6 | 0 | 0 | 0; **0.5500 (exit)** |
| rand14 | 3 | 0 | 0 | 0; **2.1550 (exit)** |
| rand15 | 4 | 0 | 0 | 0; **0.1190 (exit)** |
| rand16 | 4 | 0 | 0 | 0; **0.2558 (exit)** |
| rand17 | 7 | 2 | 2/7 | 0; 0; 0; **0.6667 (exit)** |
| rand18 | 6 | 0 | 0 | 0; **0.0890 (exit)** |
| rand19 | 7 | 3 | 3/7 | 0; 0; 0; 0; **0.2778 (exit)** |
| rand20 | 7 | 0 | 0 | 0; **0.2225 (exit)** |
| rand21 | 5 | 2 | 2/5 | 0; 0; 0.0478; **0.5142 (exit)** |
| rand22 | 7 | 1 | 1/7 | 0; 0; **0.1530 (exit)** |
| rand23 | 6 | 2 | 1/3 | 0; 0.0320; 0.0475; **0.0709 (exit)** |
| rand24 | 5 | 0 | 0 | 0; **0.4762 (exit)** |
| rand25 | 4 | 0 | 0 | 0; **0.5749 (exit)** |
| rand26 | 6 | 1 | 1/6 | 0; 0.0301; **0.1377 (exit)** |
| rand27 | 6 | 0 | 0 | 0; **0.2369 (exit)** |
| rand29 | 6 | 0 | 0 | 0; **0.2690 (exit)** |
| rand30 | 4 | 0 | 0 | 0; **0.1732 (exit)** |

## STORAGE context (descriptive only, NOT a bar; declared convention:
16·3·(n_cells+walls_left)+2^walls_left+8 on the coarsened complex —
analogous in form to the e018 bytes_region convention, which uses the
rep's pieces count, so these are NOT directly comparable columns)

At k*, same-formula bytes vs the k=0 reference: median-class savings
0% on the 14 no-shed nets [orchestrator correction 2026-11-22: 14, not
   12 — see surprise 1]; up to 53.7% (rand10: 648→300), 49.7%
(rand06: 1288→648), 44.9% (rand23), 37.0% (rand19), 32.5% (rand21),
31.0% (rand17). The certified-shed nets compress hard; the majority
do not shed at this gate.

## Surprises (recorded, never silent)

1. **14/28 nets shed NOTHING at the gate** [orchestrator correction,
   adjudication 2026-11-22: the lane's prose said 12; the results
   JSON's zero-shed list has 14 nets and the 1/14 median requires
   the 14th order statistic to be 0 — with 12 zeros the median would
   be 1/7, not 1/14; the table and headline were always correct] (k*=0): their cheapest
   single-wall deletion already exceeds 1/16 — ALL have no free
   (off-box/DEAD) wall at all [orchestrator, adjudication
   2026-11-22: a free wall sorts FIRST under the frozen ascending
   (d({w}), index) ladder order and forces d(S_1)=0 ≤ gate, hence
   k* ≥ 1; so k*=0 ⟹ no free wall — "most" understates].
2. **The shed lives mostly in the zero-error stratum**: of the 16
   shedding nets, most shed only off-box/DEAD walls (d=0 levels);
   rand19 has THREE consecutive free deletions (d=0 through k=3).
3. **Joint interaction cost is REAL and can be violent**: at 7 levels
   (6 nets) d(S_k) STRICTLY exceeds the max single-wall error in S_k
   — e.g. rand01 k=2: singles 0.0134 and 0.146, JOINT 19/10 = 1.9 (a
   13× blowup over the worse single); rand10 k=3: 143/432 vs 77/258.
   Joint deletion is NOT max-additive: the best affine fit across a
   cell carrying several deleted kinks costs more than any one kink
   alone. (P7's ≥ is tight-but-strict; never equality-forced.)
4. **Two genuinely graded curves** (the law-candidate shape, at n=3
   prevalence): rand06 (0, 0, 0.0249, 0.0405, exit 0.0820) and rand10
   (0, 0.0490, 0.0603, exit 0.3310) — the only nets whose functional
   (nonzero-kink) walls price under the gate.
5. **No net's k* exceeded 3**, and only rand06/rand19 reach 3-wall
   deletion under the gate — the 25% bar would need k* ≥ 2 on 7-wall
   nets at near-majority frequency; the cohort is far from it.

## Honest scope notes

The certified compression object is λ108's frozen per-cell minimax
convention (per-coarsened-cell affine terms; a possibly discontinuous
PWL reconstruction with exact per-cell certificates) — a CONTINUOUS
coarsening would need a bigger joint LP and was NOT run (declared in
the prereg). Ladder order frozen (ascending single-wall error, rep
order tie-break); no shopping. Levels stop at the first gate
crossing (proved-monotone stopping; one point beyond the gate
recorded); deeper levels exist in exact machine form for any net on
request but were not part of the registered deliverable.
