# LADDER-DYNAMICS ANALYSIS — exp-038 census transcript (frozen snapshot, 208 lines)
**Filed 2026-11-20 (worker ses_e04efb992ffexDkHazYWl0da2A, background
general subagent; first-hand orchestrator conversion). Worker-produced;
PROVISIONAL per the two-hands regime until landing adjudication.
Input: audits/scratch-exp038-landing/transcript-snapshot-208lines.txt
(frozen copy of run-output-b2.txt at 208 lines). Hypothesis-FEED, not
results: n = 23 complete rungs / 12 nets / 11 cross-rung pairs; W and
T collinear; one extreme time outlier (rand06 r2, 13,226 s); one rung
unresolved (rand09 r2).**

**Census status:** 12 nets × 2 rungs = 24 rungs parsed; **23 complete**
(resolved + certified) + **1 incomplete** (rand09 rung 2: starts line
202, last event line 208, still "consistent" at iter 6, 4408.7 s — no
INCONSISTENT/certificate/localization). Header (line 1) claims "28 nets
× 2 rungs"; snapshot holds only 12 nets — run frozen mid-census. All
resolution-based stats below use the 23 complete rungs unless stated.

---

## 1. LADDER-FAILURE DYNAMICS

### 1a. Collapse-spike-break signature: **6/23 rungs fit; not a law.**

Definition used: some iteration with fails ≤ 5 ("collapse"), a spike
≥ 3× that within 2 iterations, then INCONSISTENT within 2 iterations
of the spike.

| rung | collapse | spike | break | lines |
|---|---|---|---|---|
| rand06 r1 | 0 @iter5 | 50 @iter7 | iter9 | 56, 59, 61 |
| rand15 r1 | 3 @iter2 | 18 @iter4 | iter5 | 86, 88, 89 |
| rand15 r2 | 1 @iter3 | 35 @iter4 | iter5 | 95, 96, 97 |
| rand30 r1 | 3 @iter4 | 202 @iter6 | iter7 | 156, 158, 159 |
| rand30 r2 | 3 @iter4 | 204 @iter5 | iter6 | 166, 167, 168 |
| rand08 r2 | 2 @iter2 | 34 @iter4 | iter5 | 190, 192, 193 |

Softer variant (collapse-to-break, no spike required: any fails ≤ 5
within 2 iterations of resolution): **7/23** — the 6 above minus
rand06 r1, plus rand02 r1 (fails 5 @iter2 → break iter3, lines 6–7),
rand03 r1 (5 @iter3 → break iter4, lines 23–24), rand06 r2 (0 @iter14
→ break iter15, lines 78–80), and re-shuffles: net list is rand02r1,
rand03r1, rand06r2, rand15r2, rand30r1, rand30r2, rand08r2.

**Exceptions (16/23 never collapse below 6):** e.g. rand02 r2 (min
18, lines 11–16), rand03 r2 (min 22, lines 28–31), rand05 r1/r2 (min
12/10, lines 36–39, 43–47), rand22 r2 (min 7, lines 109–117), rand27
r1/r2 (min 33/33, lines 138–141, 145–148), rand07 both (min 52/100,
lines 173–174, 178–179), rand08 r1 (66, line 184), rand09 r1 (97,
line 198). Confidence: **low as a universal law; moderate as a
recurring motif** (6/23 = 26%).

### 1b. Min-fails vs remaining iterations: **no reliable predictor.**

| min fails | rungs (count) | remaining iters after first min |
|---|---|---|
| 0 | rand06r1, rand06r2 (2) | 4, 1 |
| 1–5 | rand02r1(5), rand03r1(5), rand15r1(3), rand15r2(1), rand30r1(3), rand30r2(3), rand08r2(2) (7) | 1, 1, 3, 2, 3, 2, 3 |
| 6–25 | rand05r1(12), rand05r2(10), rand22r1(25), rand22r2(7), rand23r1(6) (5) | 1, 2, 3, 5, 2 |
| 33–42 | rand23r2(42), rand27r1(33), rand27r2(33) (3) | 1, 3, 3 |
| 52–100 | rand07r1(52), rand07r2(100), rand08r1(66), rand09r1(97) (4) | 1, 1, 1, 1 |

A tiny min-fail does **not** herald imminent break: rand06 r1 hits
fails=0 at iter 5 (line 56) but runs 4 more iterations (break at
iter 9, line 61); rand22 r2 hits min 7 at iter 4 (line 112) and runs
5 more (line 117). A large min-fail is weakly suggestive of nearness
(all 8 rungs with min ≥ 25 resolve within ≤ 3 iterations), but 4 of
those are single-consistent-iteration rungs (rand07 r1/r2, rand08
r1, rand09 r1) where "remaining=1" is trivial. Confidence: **min-fails
is not predictive; negative result.**

## 2. POINT/RANK GROWTH

### Discovery first: **P obeys an exact addition law.** `P(k+1) = P(k)
+ fails(k)` holds for **96/98 consecutive pairs** across all 24
rungs. The only 2 violations (lines 56→58: 428+0≠438; lines 78→80:
858+0≠876) are exactly the two iterations of rand06 where a
`cell-wise: False` check intervened (lines 57, 79) and points were
added despite zero ladder failures. So "P growth" is literally the
failure count being re-injected as new points. Example: rand30 r1
line 158→159: 380 + 202 fails = 582 pts. This makes per-rung slopeP =
mean fails-per-iteration, and "linear growth" ⟺ steady failure rate.

### P(iter) slopes (least squares, all 24 rungs incl. resolving iter):
- Distribution: min 13.1 (rand15 r1), median 43.6 (rand30 r2), max
  102.1 (rand09 r2). Full per-rung list computed; e.g. rand02 r1 =
  27.0, rand22 r1 = 62.6, rand07 r2 = 100.0.
- **Not proportional to atoms.** Pearson r(atoms, slopeP) = 0.479
  over 23 complete rungs (0.574 incl. incomplete) — positive but far
  from proportional; slopeP/atoms spans **0.0097 (rand06 r2, 3875
  atoms) to 0.1136 (rand08 r1, 581 atoms)**, a 12× spread. Within
  nets, slopeP/atoms *falls* from rung 1 to rung 2 in 10/12 pairs
  (exceptions: rand23 r2 rises 0.0391→0.0519, rand02 roughly flat
  0.0278→0.0281). Bigger nets grow **sub-linearly** in points per
  atom.

### Rank R:
- slopeR tracks slopeP loosely: slopeR/slopeP per rung ranges **0.14
  (rand30 r1) to 0.83 (rand07 r1)**, no constant ratio; per-iteration
  ΔR/fails scatters over 0.06–1.0 (full table computed).
- Strong: r(atoms, R at iter 1) = **0.812** (all 24 rungs; R1 spans 76
  @515 atoms to 215 @3531) and r(atoms, final R) = **0.906**.
  Final-R/final-P rises monotonically-ish with net size: 0.19
  (rand30 r1) → 0.69 (rand07 r2).
- Constant: **iter-1 P = 289 in 24/24 rungs** (= 17², presumably a
  fixed 17×17 initial grid) while iter-1 rank already varies 76–215 —
  initial conditioning is set by the net, not the grid.

Confidence: P-addition law **high** (96/98, both exceptions
mechanically explained); atoms∝slope **rejected**; atoms→initial/final
rank **moderate-strong** (small n).

## 3. WALLS/TRIPLES vs COST — suggestive only, and mostly null

- r(W, iterations-to-resolution) = **0.026**; r(T, iterations) =
  0.033. **No relation.**
- r(W, cumulative time) = 0.239; r(T, time) = 0.245. Per-W mean solve
  time: W=4 → 84 s (6 rungs), W=5 → 104 s (2), W=6 → 348 s (4), W=7
  → 1562 s (11). The W=7 figure is dominated by one outlier, rand06
  r2 = **13,226 s** (line 80); excluding it, W=7 mean drops to ~395
  s. Walls vs time is therefore **suggestive but outlier-driven**.
- Better correlate than walls: atoms (r(atoms, time) = 0.654,
  r(atoms, iters) = 0.418). Within-net rung2/rung1: atoms grow
  ×1.72–2.65 while time grows ×2.4–19.4; fitted exponent
  log(time-ratio)/log(atoms-ratio): **median 1.94, range 1.63–4.32**
  (11 net-pairs) — time scales roughly quadratically-to-worse in
  atoms.
- Confound: W and T are collinear in this sample — the net-level (W,T)
  pairs are exactly {(4,1),(5,2),(6,2),(7,3)} (12 nets), so walls and
  triples cannot be separated with n=12.

Confidence: **low** (n=23 rungs / 12 nets, one huge time outlier, W–T
collinear). The honest statement: walls/triples predict *nothing*
about iteration count in this snapshot; atom count weakly predicts
time with superlinear exponent.

## 4. CERTIFICATE SPARSITY vs STRUCTURE — the cleanest correlation in the file

weights/atoms (w/a), 23 complete rungs: spans **0.0085 (rand07 r2: 30
weights / 3531 atoms, line 180) to 0.2117 (rand30 r1: 109/515, line
160)**.

- r(W, w/a) = **−0.694**; r(T, w/a) = −0.704; r(forms, w/a) = −0.698;
  r(atoms, w/a) = −0.642. All four structure measures agree: **more
  complex nets → sparser certificates**.
- Within nets, w/a drops rung1→rung2 in **9/11** pairs (exceptions:
  rand22 r2 0.0917→0.1243, rand23 r2 0.0723→0.0908).
- Raw weights usually grow with atoms but not always: rand07 is the
  counterexample — weights **shrink** 52→30 (lines 175, 180) while
  atoms grow ×2.42.
- Invariant: localization `support` == certificate weights in
  **23/23** rungs (e.g. lines 8/9, 17/18, 40/41); all certificates:
  `integral f = 1, verified=True, A/A atoms` in 23/23.

Confidence: **moderate** — the negative correlation is consistent
across four related covariates and holds within-nets 9/11, but n=23
and the covariates are mutually collinear.

## 5. CROSS-RUNG d2_min — revised count: **6/11 equal, 5/11 differ, but a one-sided law survives**

| net | rung1 d2_min (line) | rung2 d2_min (line) | equal? |
|---|---|---|---|
| rand02 | 49/4356 (9) | 49/4356 (18) | YES |
| rand03 | 1/72 (26) | 5/576 (33) | no |
| rand05 | 1/36 (41) | 1/36 (49) | YES |
| rand06 | 1/263538 (63) | **0** (82) | no |
| rand15 | 25/1296 (91) | 5/2592 (99) | no |
| rand22 | 137/7200 (107) | 1/225 (119) | no |
| rand23 | 5/72 (128) | 13/576 (135) | no |
| rand27 | 5/288 (143) | 5/288 (150) | YES |
| rand30 | 97/7200 (161) | 97/7200 (170) | YES |
| rand07 | 1/196 (176) | 1/196 (181) | YES |
| rand08 | 1/72 (187) | 1/72 (195) | YES |
| rand09 | 1/72 (201) | (rung2 localization missing) | — |

Exact invariance count: **6/11** (rand02, rand05, rand27, rand30,
rand07, rand08). But in **all 5 mismatches the rung-2 value is
strictly smaller** (e.g. rand03: 1/72 = 8/576 > 5/576; rand15:
25/1296 = 50/2592 > 5/2592, a factor of exactly 10). So the supported
statement is **d2_min(rung2) ≤ d2_min(rung1) in 11/11 measurable
pairs** — equality is common but not universal. rand09 r2
unmeasurable (incomplete).

**[Orchestrator note: this SHARPENS the earlier observation-only
"6/11 invariant, 5 different, honest 50/50" log — the correct reading
is a one-sided inequality in 11/11. Candidate discriminator upgraded
to candidate monotone law. Still observation-only, NOT a claim;
adjudicate at landing.]**

## 6. MECHANICALLY NOTABLE (unrequested)

1. **P-addition law + cell-wise exceptions** (§2) — the transcript's
   growth dynamics are deterministic bookkeeping of failures, plus 2
   cell-wise-triggered injections (lines 57, 79 — the only cell-wise
   lines in the file, both in rand06, both "False" with 93/206 and
   435/507 bad cells).
2. **Two degenerate localization values:** rand06 r2 has **d2_min =
   '0'** (line 82) — a sampled point at zero d² distance
   (wall/crossing hit?) — and rand23 r1 has **mass_within_quarter =
   '0'** (line 128) despite d2_min = 5/72 > 0; all other 22 rungs
   have positive mass. **These deserve audit attention before
   trusting localization stats.**
3. **Same combinatorial size ≠ same behavior.** Three distinct nets
   share rung-1 (forms 27, atoms 1461): rand06 (9 iters, 711 s,
   d2_min 1/263538), rand07 (2 iters, 77.9 s, 1/196), rand09 (2
   iters, 136.9 s, 1/72) — lines 51–63, 172–176, 197–201. Stronger:
   rand07 and rand09 share **both** rungs (forms 27→42, atoms
   1461→3531, lines 172–181 vs 197–208), yet rand07 r2 resolved in 2
   iterations (328 s) while rand09 r2 is **still unresolved at 6
   iterations / 4408.7 s**. Difficulty is geometric, not size-driven.
4. **Near-duplicate census rows:** rand05 and rand15 are structurally
   identical at both rungs (4 walls, 1 triple, forms 15→20, atoms
   453→803; lines 34–49 vs 83–99) yet differ in certificates (88 vs
   83 weights) and d2_medians — same counts, different geometry.
5. **Constant initial grid:** iter-1 P = 289 (17²) in 24/24 rungs;
   iter-1 rank varies 76–215 with r=0.812 vs atoms (line-level
   detail in §2).
6. **Time scaling exponent** ≈ 2 (median 1.94, range 1.63–4.32)
   across rung1→rung2 within nets (§3) — the cost driver is atom
   count, superlinear.
7. **Snapshot hygiene:** file header promises 28 nets; only 12
   present; last rung truncated mid-stream — all "N/23" denominators
   inherit that caveat.

## CANDIDATE HYPOTHESES (each falsifiable, next-census testable)

1. **P-addition law:** every consistent iteration's ladder failures
   are added verbatim to the next point set (P[k+1] = P[k] + fails[k]);
   cell-wise-False injections are the only other point source. (96/98
   now; test on new nets.)
2. **Monotone cross-rung localization:** d2_min never increases from
   rung 1 to rung 2 of the same net (11/11; equality in 6/11).
3. **Sparser certificates for complex nets:** weights/atoms decreases
   with walls/triples/forms (r ≈ −0.70, n=23) — test whether a 8-wall
   net yields w/a < 0.01.
4. **Initial-rank predictor:** iter-1 rank (fixed 289-pt grid) is
   near-linear in atom count (r=0.812) and may upper-bound resolution
   rank; test on new nets.
5. **Collapse-spike-break is a motif, not a law** (6/23): predicts at
   most a minority of rungs; falsified as universal by 16 rungs with
   min fails ≥ 6.
6. **Time ~ atoms^2** within nets (median exponent 1.94, n=11 pairs):
   budget predictor, not a structural law.
7. **Iteration count is unpredictable from (W, T, atoms):** r < 0.05
   for W, T; identical-size nets rand07 vs rand09 diverge wildly —
   geometry, not census size, controls ladder length.
8. **Degeneracy flags:** d2_min = 0 (rand06 r2) and mass = 0 (rand23
   r1) should reoccur only when a sampled point lands exactly on the
   d²=0 locus / all mass escapes the quarter-ball — audit whether
   these mark true crossings or sampling artifacts.

**Standing caveats:** n = 23 complete rungs / 12 nets / 11 cross-rung
pairs; W and T collinear; one extreme time outlier (rand06 r2, 13,226
s); one rung unresolved. Every correlation above should be treated as
hypothesis-feed, not result.
