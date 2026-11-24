# exp-038 first-epoch PREDICTION TABLE — extracted 2026-11-20

**STATUS: PREDICTION, not verified results.** Source: the preserved
first-epoch transcript run-output-b.txt (the registered run killed by
the 2026-11-20 server restart). Under the established
deterministic-prefix argument (pinned LCG; the b2 rerun's rand06
rung-2 iters 9–13 already confirmed BIT-IDENTICAL: 622/394/9 →
631/403/87 → 718/487/13 → 731/491/26 → 757/494/101), the b2 epoch
must reproduce every value below exactly. The b2 landing remains the
verification; a single mismatch BLOCKS adjudication (determinism
breach — investigate before proceeding).

## Expected certificates on b2 landing (rung-1 / rung-2 per net)

| net | rung | weights | atoms | integral | verified |
|-----|------|---------|-------|----------|----------|
| rand02 | 1 | 40 | 971/971 | f = 1 | True |
| rand02 | 2 | 54 | 2051/2051 | f = 1 | True |
| rand03 | 1 | 52 | 725/725 | f = 1 | True |
| rand03 | 2 | 58 | 1461/1461 | f = 1 | True |
| rand05 | 1 | 88 | 453/453 | f = 1 | True |
| rand05 | 2 | 140 | 803/803 | f = 1 | True |
| rand06 | 1 | 110 | 1461/1461 | f = 1 | True |
| rand06 | 2 | 139 | 3875/3875 | f = 1 | True |
| rand15 | 1 | 83 | 453/453 | f = 1 | True |
| rand15 | 2 | 138 | 803/803 | f = 1 | True |
| rand22 | 1 | 89 | 971/971 | f = 1 | True |
| rand22 | 2 | 271 | 2181/2181 | f = 1 | True |
| rand23 | 1 | 64 | 885/885 | f = 1 | True |

- rand23 rung-2: unresolved at the kill (mid-ladder; atoms-1685
  preamble observed) — NO prediction beyond "the b2 rung-2 starts
  from the deterministic ladder prefix".
- Nets after rand23 (21 remaining): NO first-epoch data — genuinely
  unknown; minutes each if rand02/03/05-class, rand06-class tail
  risk stands.

## Expected trajectory events (rand06 rung-2, the current live block)

- iter 14: clean ladder — 858 pts (rank 555), fails 0
- cell-wise: False over 507 cells (435 bad)
- iter 15: INCONSISTENT over 876 pts (rank 569)
- certificate: 139 weights, 3875/3875 atoms, integral f = 1,
  verified=True

### b2-calibrated due times (added 2026-11-20, for landing monitoring)

b2's own deltas run ~3–8% slower than b's (nice 20 + concurrent
light work): iter 12 = 1103.4 s, iter 13 = 1210.1 s vs b's 1169.2 s.
Projected iter-14 delta ≈ 1250–1460 s → iter 14 lands at cumulative
≈ 11375–11590 s (process ≈ 3h48m–3h51m); iter-15 delta ≈ 1830 s →
certificate event ≈ process 4h05m–4h15m. The cell-wise check is
cheap (~2 s in b). Any WIDE divergence from the iter-14 values
(858 pts / rank 555 / fails 0) refutes the bit-identical prefix
claim and BLOCKS the prediction table's use.


## Localization records (exact, for the diff)

| net.rung | support | d2_min | d2_median | mass_within_quarter |
|-----|-----|-----|-----|-----|
| 02.1 | 40 | 49/4356 | 133369/4356 | 11480066/129901600969 |
| 02.2 | 54 | 49/4356 | 133369/4356 | 893447741436250/371158811458326903201 |
| 03.1 | 52 | 1/72 | 173/36 | 18302796320/40537246740044391 |
| 03.2 | 58 | 5/576 | 41/9 | 3244983291876608/26580795478640926089351 |
| 05.1 | 88 | 1/36 | 277/36 | 866012462900/23470838342213321997 |
| 05.2 | 140 | 1/36 | 49/9 | 52556998483489500000/240238780478173424617804965319 |
| 06.1 | 110 | 1/263538 | 4589/2178 | 17230591655546556375/6219455587416866298337811 |
| 06.2 | 139 | 0 | 97/144 | 943780186089638216253705/4645160363134733941839002797 |
| 15.1 | 83 | 25/1296 | 605/162 | 24103881795066257696925/376793900430170338364993129 |
| 15.2 | 138 | 5/2592 | 569/162 | 958595605524737783605827542551349880000/131798742065246551046445004433844008914397435753 |
| 22.1 | 89 | 137/7200 | 325/36 | 703127187939676500000/4321438762813918096324684771 |
| 22.2 | 271 | 1/225 | 3049/900 | 189490986504748990956433175241363002130076372582400000/580212802361068745488532035882361124551473988216502198537667 |
| 23.1 | 64 | 5/72 | 85/36 | 0 |

Notable datum for the F-38.1 finding layer: rand06 rung-2's
localization has d2_min = 0 (a support point AT a triple point? —
examine at adjudication; rand23.1 has mass_within_quarter = 0).

## Interpretation pinned 2026-11-20 (from localization_record,
## run_exp038.py:97–117 — ready for the adjudication note)

- d2_min = squared distance from the certificate's support to the
  NEAREST WALL TRIPLE POINT (min over support × triples). So
  rand06.2's d2_min = 0 means at least one support point of its
  139-weight separating measure lies EXACTLY ON a triple point —
  the arrangement's most singular location (3 walls concurrent).
  Extreme opposite: rand23.1's mass_within_quarter = 0 — zero
  |mu|-mass within distance 1/4 of any triple point (its 64-weight
  certificate lives entirely far from the singular set). The census
  thus exhibits BOTH localization extremes; worth a dated line in
  the F-38.1 finding layer at adjudication (does certificate
  localization at triple points correlate with anything structural
  — e.g., rand06.2 is the largest-atom rung in the cohort at 3875).
- mass_within_quarter = |mu|-mass fraction within dist 1/4 of any
  triple point (d2 ≤ 1/16 accumulation in the frozen code).


## Confirmation log (dated, append-only)

- **2026-11-20, NETS order pinned** (run_exp038.py:52–54): [2, 3, 5,
  6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19,
  20, 21, 24, 26, 29, 1, 4, 25] — NOT numeric. After rand23 (last
  first-epoch-covered net): rand27 and rand30 next (both UNKNOWN —
  no b-epoch data), then 7..29, then 1/4/25 (the three
  exp-037 stragglers added to the census targets). Monitoring
  attributes per-net headers by this order; 28 entries total.

- **2026-11-20, CONFIRMED**: b2 iter 14 landed EXACTLY as predicted
  — 858 pts (rank 555), ladder fails 0, cumulative 11630.7 s; then
  cell-wise: False over 507 cells (435 bad) at 11632.0 s — every
  value bit-identical to the first epoch's (b.txt). The prediction
  table's BLOCK condition did not fire; the deterministic-prefix
  claim is confirmed through the clean-ladder + cell-wise event.
  Falsifier continuation in progress; next predicted event: iter 15
  INCONSISTENT (876 pts, rank 569) → certificate 139 weights,
  3875/3875 atoms, integral f = 1, verified=True.

- **2026-11-20, CONFIRMED (iter 15)**: b2 iter 15 landed EXACTLY as
  predicted — `iter 15: INCONSISTENT over 876 pts (rank 569)
  (13226.3s)` (cumulative). Both values (876 pts, rank 569)
  bit-identical to the prediction. The deterministic-prefix
  argument is now confirmed through the decisive INCONSISTENT
  event of the rand06 rung-2 falsifier continuation (the
  known-hard net's resolution). Certificate line pending —
  predicted: 139 weights, 3875/3875 atoms, integral f = 1,
  verified=True (8th banked certificate would complete the
  known-hard net).

- **2026-11-20, CONFIRMED (certificate)**: the b2 rand06 rung-2
  certificate landed EXACTLY as predicted — `certificate: 139
  weights, 3875/3875 atoms, integral f = 1, verified=True`, and the
  localization line is BIT-IDENTICAL to b.txt's (support 139,
  d2_min '0', d2_median '97/144', mass_within_quarter
  '943780186089638216253705/4645160363134733941839002797'). The
  8th banked certificate COMPLETES the known-hard net rand06: full
  INCONSISTENT resolution with a directly-verified certificate,
  strictly better than the halted run's UNRESOLVED-CAP. The
  deterministic-prefix argument is confirmed END-TO-END on the
  hardest net: iter-14 clean ladder, cell-wise:False, iter-15
  INCONSISTENT, certificate + localization — every line
  bit-identical to the b.txt-derived predictions. Run proceeds to
  rand15 (its ladder in flight, matching the table's order).

- **2026-11-20, pace calibration (while the b2 certificate
  extracts)**: b.txt's rand06 certificate/localization lines carry
  NO timestamps (per-net timers reset at the next NET header), so
  no first-epoch gap bound exists for the extraction step. But:
  (a) the b epoch DID complete the identical deterministic path,
  so b2 will too; (b) b2/b pace factor 13226.3/12294.2 = 1.076,
  inside the established 1.05-1.08 window; (c) the dual solve is
  an exact RREF over a 3876x876 Fraction system — tens of
  minutes is the expected order, and the process is at 100% CPU.
  No hang indicators; no action warranted before the line lands.

## Use at landing

Instantiation cross-check #5 (add to the template's four): every
re-run net's b2 certificate + localization line must equal this table
exactly; then adjudicate the REGISTERED b2 results (b.txt is
provenance, not the record of claim).

- **2026-11-20, CONFIRMED (rand15 rung-1 + rung-2 prefix)**: b2
  rand15 rung-1 landed EXACTLY as predicted — iter 5 INCONSISTENT
  over 349 pts (rank 94), certificate 83 weights, 453/453 atoms,
  verified=True; localization bit-identical (d2_min '25/1296',
  d2_median '605/162', same mass fraction). The rung-2 falsifier
  continuation (forms 20, atoms 803) is bit-identical to b.txt's
  through iter 4 (289/99/46, 335/130/11, 346/135/1, 347/136/35;
  b2 wall-times ~0.35x b's this stretch — values unaffected).
  Next predicted: iter 5 INCONSISTENT over 382 pts (rank 154) ->
  certificate 138 weights, 803/803 atoms, verified=True,
  localization d2_min '5/2592', d2_median '569/162'.

- **2026-11-20, CONFIRMED (rand15 rung-2 COMPLETE)**: iter 5
  INCONSISTENT over 382 pts (rank 154) landed EXACTLY as predicted;
  certificate 138 weights, 803/803 atoms, integral f = 1,
  verified=True; localization bit-identical (d2_min '5/2592',
  d2_median '569/162', same 48-digit mass fraction). rand15 is
  fully resolved both rungs, matching b.txt end-to-end. Run moved
  to rand22 (forms 22 (walls 7), atoms 971 — header matches b.txt;
  predicted trajectory: iter 1: 289 pts, rank 114, fails 25).

- **2026-11-20, CONFIRMED (rand22 rung-1 COMPLETE)**: bit-identical
  to b.txt end-to-end — iter 4 INCONSISTENT over 469 pts (rank
  175); certificate 89 weights, 971/971 atoms, integral f = 1,
  verified=True; localization exact (d2_min '137/7200', d2_median
  '325/36', same mass fraction). Run moved to rand22 rung-2 (forms
  33, atoms 2181 — header matches). Predicted rung-2 trajectory
  (b.txt): 9 iters consistent to INCONSISTENT over 583 pts (rank
  313) -> certificate 271 weights, 2181/2181 atoms, verified=True,
  localization d2_min '1/225', d2_median '3049/900'.

- **2026-11-20, LANDING-ETA PROJECTION (planning note, structural
  reads only — random_net + reps.build + wall_triple_points, no
  ladder runs)**: the b epoch HALTED at rand23's unresolved rung-2,
  so the 22 nets after it are genuinely unknown. Structural
  classification of the 22: 6 HEAVY-class (7 walls, 3 triples —
  the rand06/rand22 class: rand07/08/09/17/19/20), 16 fast/medium
  (3-6 walls). b-time anchors: fast class 2-5 min/net (rand03/05/
  15), rand22-class heavy 46 min, rand06-class heavy 205 min; b2
  pace has been ~0.36x on fast nets and ~1.08-1.3x on the rand06
  heavy net. Projection: fast/medium 16 nets ~1-2.5 h; heavy 6
  nets between ~3-4 h (all rand22-like) and ~26 h (all
  rand06-like), likely ~10-15 h mixed; rand23's rung-2 rerun is
  open (b: unresolved at ~3.7 min; could cap-resolve either way).
  LANDING ETA: most likely ~10-20 h from now (i.e., 2026-11-21),
  possibly sooner if the heavies are rand22-like, up to ~1 day if
  rand06-like. The landing procedure (results layer, F-38.1,
  λ74) should be scheduled accordingly; the watcher + serial-resume
  queue handle the unattended stretch.

- **2026-11-20, CONFIRMED (rand22 rung-2 prefix, iters 1-3)**:
  bit-identical to b.txt so far — iter 1: 289/162/35; iter 2:
  324/193/111; iter 3: 435/229/70 (b2 wall-times 47.0/117.4/
  235.8s vs b's 113.6/276.3/532.5s — ~0.42x pace, values
  unaffected). Remaining predicted: iter 4: 505/275/7; iter 5:
  512/282/8; iter 6: 520/283/41; iter 7: 561/301/14; iter 8:
  575/311/8; iter 9: INCONSISTENT over 583 pts (rank 313) ->
  certificate 271 weights, 2181/2181 atoms, verified=True,
  localization d2_min '1/225', d2_median '3049/900'.

- **2026-11-20, CONFIRMED (rand22 rung-2 COMPLETE)**: all nine
  iterations bit-identical to b.txt (289/162/35, 324/193/111,
  435/229/70, 505/275/7, 512/282/8, 520/283/41, 561/301/14,
  575/311/8, INCONSISTENT 583/313 at 1429.0s); certificate 271
  weights, 2181/2181 atoms, integral f = 1, verified=True;
  localization bit-identical (d2_min '1/225', d2_median '3049/900',
  same 54-digit mass fraction). rand22 fully resolved both rungs —
  the largest certificate of the re-run cohort. Run moved to
  rand23 (6 walls, 2 triple points) — the LAST re-run net; its
  rung-2 is the first genuinely open outcome of the census.

- **2026-11-20, CONFIRMED (rand23 rung-1 COMPLETE)**: all five
  iterations bit-identical to b.txt (289/136/50 at 19.9s, 339/159/30,
  369/170/6, 375/171/69, INCONSISTENT 444/182 at 147.9s); certificate
  64 weights, 885/885 atoms, integral f = 1, verified=True;
  localization bit-identical (support 64, d2_min '5/72', d2_median
  '85/36', mass_within_quarter '0'). **b.txt ENDS at rand23's rung-2
  header (line 129: "forms 29 (walls 6), atoms 1685")** — the rung-2
  now in flight has NO deterministic prefix: first fully open outcome
  of the census. Deterministic-prefix coverage is now exhausted;
  everything from rand23 rung-2 onward is new information
  (rand23 rung-2, then 21 unknown nets; HEAVY-class: rand07/08/09/
  17/19/20). If the rung-2 ladder cannot find an inconsistency, the
  run breaks with the pre-anticipated UNRESOLVED-NORATIONALFALSIFIER
  path (run_exp038.py:186-190).

- **2026-11-20, OPEN OUTCOME TRACKING begins (rand23 rung-2)**: first
  unpredicted line of the census landed — iter 1: consistent over
  289 pts (rank 186), ladder fails 76 (58.1s). Ladder still failing →
  rung-2 continues iterating. Outcome is open: either INCONSISTENT
  (new certificate, unpredicated) or consistent-through-cap
  (pre-anticipated UNRESOLVED-NORATIONALFALSIFIER break,
  run_exp038.py:186-190). Open-stretch lines logged here as they
  land.

- **2026-11-20, OPEN OUTCOME RESOLVED (rand23 rung-2 — first fully
  open outcome of the census)**: iters 1-3 consistent (289/186/76 at
  58.1s, 365/243/130 at 156.2s, 495/299/42 at 318.2s — non-monotone
  ladder failures 76→130→42), then iter 4 INCONSISTENT over 537 pts
  (rank 331) at 502.6s. **Certificate: 153 weights, 1685/1685 atoms,
  integral f = 1, verified=True** — a new, unpredicated, directly
  verified certificate; the UNRESOLVED-NORATIONALFALSIFIER break was
  NOT needed. Localization (all new): support 153, d2_min '13/576',
  d2_median '1585/324', mass_within_quarter
  '36790915392000/1047020120521705621'. rand23 fully resolved both
  rungs. **Run crossed into fully unknown territory: NET rand27
  started** (rung-1 forms 23, walls 6, atoms 1061) — first of 21
  genuinely unknown nets; deterministic-prefix coverage is behind us.

- **2026-11-20, UNKNOWN-NET CERTIFICATE #1 (rand27 rung-1)**: iters
  1-3 consistent (289/138/33 at 25.4s, 322/153/79 at 56.4s,
  401/191/37 at 104.1s), iter 4 INCONSISTENT over 438 pts (rank 201)
  at 157.6s. **Certificate: 95 weights, 1061/1061 atoms, integral
  f = 1, verified=True.** Localization (new): support 95, d2_min
  '5/288', d2_median '12241/4356', mass_within_quarter
  '477803667432459303936000/15727098269628682039970157647'. First
  certificate of the fully-unknown stretch (nets b never reached).
  rand27 rung-2 started: forms 34, walls 6, atoms 2315 — a large
  system (bigger than rand22's rung-2 at 2181).

- **2026-11-20, UNKNOWN-NET COMPLETE #1 (rand27 both rungs)**:
  rung-2 iters 1-3 consistent (289/175/33 at 68.5s, 322/195/123 at
  155.9s, 445/270/87 at 322.2s — non-monotone failures 33→123→87),
  iter 4 INCONSISTENT over 532 pts (rank 335) at 585.6s.
  **Certificate: 159 weights, 2315/2315 atoms, integral f = 1,
  verified=True** — largest system of the census so far. Localization
  (new): support 159, d2_min '5/288', d2_median '25/9',
  mass_within_quarter
  '116312039014519450009908657572700925126350000/214305721249430738258172840186947747104365384133'.
  rand27 fully resolved both rungs (rung-1 95w/1061 + rung-2
  159w/2315, both verified). **NET rand30 started** (4 walls, 1
  triple point; rung-1 forms 16, atoms 515) — a smaller net class.

- **2026-11-20, UNKNOWN-NET CERTIFICATE (rand30 rung-1)**: 7-iteration
  ladder — consistent (289/76/25 at 5.7s, 314/84/17, 331/88/42,
  373/96/3, 376/99/4, 380/100/202) then iter 7 INCONSISTENT over 582
  pts (rank 110) at 68.3s. Striking trajectory: failures collapsed
  to 3-4 then spiked to 202 immediately before the break.
  **Certificate: 109 weights, 515/515 atoms, integral f = 1,
  verified=True.** Localization (new): support 109, d2_min '97/7200',
  d2_median '13721/3600'. rand30 rung-2 started (forms 21, atoms 885).

- **2026-11-20, UNKNOWN-NET COMPLETE #2 (rand30 both rungs)**: rung-2
  iters 1-5 consistent (289/103/42 at 15.5s, 331/121/15, 346/125/17,
  363/129/3, 366/132/204 — same collapse-then-spike pattern as its
  rung-1: failures bottom at 3, spike to 204, break), iter 6
  INCONSISTENT over 570 pts (rank 175) at 166.0s. **Certificate: 161
  weights, 885/885 atoms, integral f = 1, verified=True.**
  Localization: support 161, d2_min '97/7200' (identical to rung-1 —
  cross-rung invariant for this net), d2_median '2129/900'. rand30
  fully resolved both rungs (rung-1 109w/515 + rung-2 161w/885, both
  verified). 2 of 21 unknown nets complete; 19 remain.

- **2026-11-20, HEAVY-CLASS ENTERED (NET rand07 started)**: first of
  the 6 HEAVY-class nets (rand07/08/09/17/19/20 — 7 walls, 3 triple
  points each in projection) begins. Rung-1: forms 27 (walls 7),
  atoms 1461. This class motivated the landing-ETA projection
  (HEAVY nets expected to dominate the overnight compute); expect
  slower iterations and longer ladders. Open-stretch tally entering
  rand07: 2/21 unknown nets complete (rand27, rand30), 4 verified
  certificates, 0 UNRESOLVED breaks.

- **2026-11-20, UNKNOWN-NET CERTIFICATE (rand07 rung-1 — HEAVY class)**:
  rung-1 was fast despite the class label: iter 1 consistent
  (289/139/52 at 26.9s), iter 2 INCONSISTENT over 341 pts (rank 182)
  at 77.9s. **Certificate: 52 weights, 1461/1461 atoms, integral
  f = 1, verified=True.** Localization (new): support 52, d2_min
  '1/196', d2_median '5/4'. **rung-2: forms 42 (walls 7), atoms
  3531 — the largest system of the census by far** (previous max:
  rand27 rung-2 at 2315). HEAVY-class weight confirmed to sit in the
  rung-2: expect slow iterations (minutes each) and a long ladder.

- **2026-11-20, UNKNOWN-NET COMPLETE #3 (rand07 both rungs)**:
  rung-2 iter 1 consistent (289/191/100 at 94.4s), iter 2 INCONSISTENT
  over 389 pts (rank 270) at 328.2s. **Certificate: 30 weights,
  3531/3531 atoms, integral f = 1, verified=True** — largest census
  system resolved with ~118:1 sparsity. Localization: support 30,
  d2_min '1/196' (matches rung-1), d2_median '233/392'. rand07 fully
  resolved both rungs. **NET rand08 started** (7 walls, 3 triples;
  rung-1 forms 17, atoms 581).
- **2026-11-20, OBSERVATION (cross-rung d2_min pairing, all 20
  certificates to date)**: d2_min is IDENTICAL across the two rungs
  of a net in 5 of 10 two-rung nets (rand02 49/4356, rand05 1/36,
  rand27 5/288, rand30 97/7200, rand07 1/196) and DIFFERENT in the
  other 5 (rand03 1/72 vs 5/576, rand06 1/263538 vs 0, rand15
  25/1296 vs 5/2592, rand22 137/7200 vs 1/225, rand23 5/72 vs
  13/576). A 50/50 pattern — not a law; candidate discriminator for
  the landing analysis (possible correlation with rung-2 sharing the
  rung-1 wall geometry). Logged as observation, NOT a claim.

- **2026-11-20, UNKNOWN-NET CERTIFICATE (rand08 rung-1)**: iter 1
  consistent (289/96/66 at 6.4s), iter 2 INCONSISTENT over 355 pts
  (rank 112) at 16.8s. **Certificate: 92 weights, 581/581 atoms,
  integral f = 1, verified=True.** Localization (new): support 92,
  d2_min '1/72', d2_median '85/18'. rung-2 started: forms 24,
  atoms 1155 — far smaller than rand07's rung-2 (3531): HEAVY-class
  rung-2 sizes vary widely.

- **2026-11-20, UNKNOWN-NET COMPLETE #4 (rand08 both rungs)**: rung-2
  iters 1-4 consistent (289/130/123 at 32.3s, 412/190/2, 414/192/3,
  417/193/34 — collapse to 2-3 then rise), iter 5 INCONSISTENT over
  451 pts (rank 200) at 326.3s. **Certificate: 178 weights, 1155/1155
  atoms, integral f = 1, verified=True.** Localization: support 178,
  d2_min '1/72' (SAME as rung-1 — cross-rung invariant), d2_median
  '169/72'. rand08 fully resolved both rungs. Cross-rung d2_min
  tally now **6 of 11 invariant** (rand02/05/27/30/07/08) vs 5
  different (rand03/06/15/22/23). **NET rand09 started** (7 walls,
  3 triples; rung-1 forms 27, atoms 1461 — same shape as rand07).

- **2026-11-20, UNKNOWN-NET CERTIFICATE (rand09 rung-1)**: iter 1
  consistent (289/163/97 at 46.2s), iter 2 INCONSISTENT over 386 pts
  (rank 232) at 136.9s. **Certificate: 48 weights, 1461/1461 atoms,
  integral f = 1, verified=True.** Localization (new): support 48,
  d2_min '1/72', d2_median '125/9'. rung-2: forms 42, atoms 3531 —
  IDENTICAL system size to rand07's rung-2; rung-2 sizes are
  structural for the 7-wall/3-triple class.

- **2026-11-20, COST NOTE (rand09 rung-2 iter 3)**: iteration 3 has
  been solving >10 minutes as of this note — the longest single
  ladder iteration of the census to date (for context: rand06's
  hardest iterations ran ~20-25 min each on the 3875-atom system;
  rand09's 3531-atom system with a 398-pt ladder set at rank 307 and
  139 failing points is the second-hardest configuration seen).
  Process healthy throughout (99-100% CPU, no stalls). Logged for
  the cost ledger; no action — the rung continues per registered
  procedure.

- **2026-11-20, COST LEDGER ADDENDUM (rand09 rung-2 iter 5)**:
  iter 5 has been solving >20 min as of this note, SURPASSING iter 3
  (~11.3 min) as the census's hardest non-rand06 iteration; the
  571-pt set at rank 383 with 189 failing points is the rung's
  largest configuration. In rand06's tail-regime (its hardest
  iterations ran ~20-25 min). Process RSS checked and normal for the
  system size; no memory-growth anomaly. The ledger's earlier note
  stands corrected by this one: iter 5, not iter 3, is the
  second-hardest single computation of the census.

- **2026-11-20, COST LEDGER FINAL NOTE (rand09 rung-2 iter 5)**:
  iter 5 has now exceeded ~35 min of solve time — beyond rand06's
  hardest single iterations (~20-25 min): it is the census's longest
  single computation to date. Process metrics all healthy across the
  whole grind (CPU 95-100%, RSS stable ~356-395 MB, no leak, no
  stall). Cost observation, not an anomaly verdict: exact-arithmetic
  witness search on the 571-pt/rank-383/189-fail configuration can
  legitimately hit hard intermediate coefficient blowups. The
  registered procedure (24-iteration cap; ladder continues) is
  unchanged. This note closes the iter-5 ledger entries unless the
  outcome itself is surprising.

- **2026-11-21, OVERNIGHT-BATCH TRACKING UPDATE (rand09 completion +
  six more nets; all values from run-output-b2.txt lines 209–279;
  scoreboard regenerated to 37 certificates):**
  - **UNKNOWN-NET COMPLETE #5 (rand09 both rungs)**: rung-2 iters
    1–6 consistent (incl. the census's longest non-rand06 grind:
    iter 5 at ~22 min, iter 6 ~20 min), iter 7 INCONSISTENT over
    861 pts (rank 551) at 5812.1s cumulative. **Certificate: 100
    weights, 3531/3531 atoms, integral f = 1, verified=True.**
    Localization: support 100, d2_min '1/72' (EQUAL to rung-1),
    d2_median '445/72'. rand09 fully resolved (48w/1461 + 100w/3531).
    The iter-5 cost-ledger notes above are closed by this outcome.
  - **UNKNOWN-NET COMPLETE #6 (rand10 both rungs — first DOUBLE
    iter-1 resolution)**: rung-1 iter 1 INCONSISTENT over the bare
    289-pt grid (rank 101, 4.4s) → 96w/515 verified; rung-2 iter 1
    INCONSISTENT (16.5s) → 111w/885 verified. Both rungs
    mass_within_quarter = 0 (d2_min 5/18 and 1/9, both > 1/16 —
    correct arithmetic): the census's FIRST both-rungs
    non-localizer.
  - **UNKNOWN-NET COMPLETE #7 (rand11 both rungs — second double
    iter-1 resolution)**: rung-1 55w/395 (rank 74, 4.8s); rung-2
    40w/581 (rank 99, 8.9s); both verified. Rung-1 mass = 0
    (d2_min 5/36 > 1/16): 4th non-localization instance.
  - **UNKNOWN-NET COMPLETE #8 (rand12 both rungs)**: rung-1 65w/803
    (iter 2, 38.1s); rung-2 94w/1685 (iter 2, 161.6s); both
    verified. d2_min '1/36' at BOTH rungs (equal).
  - **UNKNOWN-NET COMPLETE #9 (rand14 both rungs)**: rung-1 67w/395
    (iter 2, 10.0s); rung-2 82w/581 (iter 2, 17.2s); both verified.
    **Identical full localization records across rungs: d2_min
    25/576 AND d2_median 9769/576 at both rungs** — candidate
    "localization rigidity" instance #1.
  - **UNKNOWN-NET COMPLETE #10 (rand16 both rungs)**: rung-1 59w/453
    (iter 2, 8.5s); rung-2 82w/725 (iter 3, 37.2s); both verified.
    **Identical full localization records across rungs: d2_min
    5/144 AND d2_median 533/144** — "localization rigidity"
    instance #2.
  - **UNKNOWN-NET COMPLETE #11 (rand17 both rungs — TWO CANDIDATE
    PATTERNS FALSIFIED)**: rung-1 48w/971 (iter 2, 49.0s; d2_min
    '0' — grid-coincidence: triple point (−1,−1/2) exactly on the
    constraint grid, verified first-hand); rung-2 106w/2051 (iter
    4, 497.2s; d2_min '1/36'); both verified. **d2_min(r2) = 1/36 >
    0 = d2_min(r1): the cross-rung monotone candidate law is
    FALSIFIED as a universal (17/18 pairs hold; 1 violation).**
    Rung-2 also DENSER than rung-1 (106/2051 = 5.17% vs 48/971 =
    4.94%): third sparsity exception (with rand22, rand23).
  - **rand18 rung-1 CERTIFIED (90w/971, iter 2, 47.6s, d2_min
    109/3528)**; rung-2 in flight at iter 5 consistent (590 pts,
    rank 314, 841.2s; failure bounce 65→188 — the pre-resolution
    spike motif). 0 UNRESOLVED, 0 verification failures census-wide
    through 37 certificates.
  - **rand18 rung-2 CERTIFIED (276w/2051, iter 6, 1226.0s, d2_min
    305/28224, positive mass)** — rand18 COMPLETE both rungs
    (UNKNOWN-STRETCH COMPLETE #12). Certificate is the census's
    heaviest so far (276 weights); sparsity ratio 276/2051 =
    13.46% (high side; the 2051-atom class's second member after
    rand02-r2's 54/2051 = 2.63% — spread within one atom class).
  - **UNKNOWN-NET COMPLETE #13 (rand19 both rungs — FIRST
    DOUBLE-ITER-1 SEVEN-WALL NET)**: rung-1 38w/515 (iter 1,
    3.3s); rung-2 58w/885 (iter 1, 10.6s); both verified. **Third
    double-iter-1 resolution (after rand10, rand11) — breaks the
    "iter-1 ⟹ 3-4 walls" size association (7 walls, but small
    atom counts 515/885: wall count alone does not predict iter-1
    resolvability; atom count remains the operative size).**
    Rung-2 is a FIFTH non-localization rung: mass_within_quarter
    = 0 with d2_min = 349/900 > 1/16 (NOTE 2026-11-21: the
    mass=0 ⟺ d2_min > 1/16 biconditional is DEFINITIONAL per
    h8-biconditional-IS-DEFINITIONAL.md — descriptive instance,
    not a law confirmation). Rung-2 d2_median 25609/900 ≈ 28.45 =
    census's largest median distance.
  - **rand20 rung-1 CERTIFIED (46w/1571, iter 4, 290.1s, d2_min
    5/576)**; rung-2 in flight at iter 1 (42 forms, 3531 atoms —
    the census's largest rung by atom count; rank 165, fails 115,
    79.9s). 0 UNRESOLVED, 0 verification failures census-wide
    through 41 certificates (20 nets fully resolved both rungs).
  - **rand20 rung-2 in flight — failure collapse 129→8 at iter 3**
    (533 pts, rank 352, 1048.0s; iter 4 grinding). If the rung
    resolves INCONSISTENT at iter 4-5, rand20-r2 joins the H5
    strict collapse-spike-break motif set (all of iters 1-3 had
    fails > 5; the 8-fail collapse is the pre-resolution signal
    pattern). Live datum, observation-only; H5 currently 7/41
    rungs = 17.1% as a minority claim.
  - **rand20 rung-2 iter 4 UPDATE — the collapse was a FALSE
    pre-resolution signal**: consistent over 541 pts (rank 354,
    only +2 rank — 6 of the 8 injected witnesses dependent),
    ladder fails EXPLODED 8→551 (1685.0s). The failure-spike
    pattern (129→8→551) is the rand06-class motif, not the H5
    resolution motif; iter 5 runs at 1092 pts (under the 3000-pt
    cap). rand20-r2 now plausibly a multi-iteration grind; the
    conditional H5 join did NOT fire at iter 4 (conditional
    prediction stands unconfirmed, not falsified — a later
    ≤5-collapse followed by resolution would still qualify).
    Live datum, observation-only.
