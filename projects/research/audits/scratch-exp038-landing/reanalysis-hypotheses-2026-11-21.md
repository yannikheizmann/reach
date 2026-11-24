# RE-ANALYSIS: candidate hypotheses on the expanded cohort — 2026-11-21
**[DATED CORRECTION 2026-11-21 (orchestrator first-hand;
proof note h1-paddition-IS-DEFINITIONAL.md, same audit pass as the
H8 correction): verdict-table rows H1 and H8 are reclassified.
H1's P-addition law (109/109 pure pairs) is an IMPLEMENTATION
IDENTITY of the pinned executor (consistency excludes
re-injection; ladder grids injective; plain list concatenation) —
the tally verifies transcript coherence, not a net property. H8's
mass=0 ⟺ d2_min > 1/16 biconditional is an identity of the
recording definitions (h8-biconditional-IS-DEFINITIONAL.md).
Remaining genuinely empirical content: H1 domain = when cell-wise
injections occur + fail-count sequences + iteration counts; H8
domain = the d2_min=0 grid-coincidence mechanism + the
non-localization rungs as descriptive instances. All other
verdicts in the table stand as empirical claims.]**

**Filed 2026-11-21 (worker ses_e04bd155affeMlGZC6rFQ25LyI, background
general subagent; first-hand orchestrator conversion). Worker-produced;
PROVISIONAL per the two-hands regime until landing adjudication.
Input: frozen transcript-snapshot-288lines.txt (37 resolved rungs; 18
nets fully resolved; rand18-r2 mid-flight, excluded). Scripts:
reanalysis-parse.py, reanalysis-exp038-hypotheses.py; full output:
reanalysis-exp038-output.txt; parsed data: reanalysis-parsed.json
(all in this directory). Hypothesis-FEED, not results: effective n =
18 for cross-rung laws; rung-level correlations treat one net's
rungs as independent when they are not; W/T near-collinear (r =
0.965), forms/atoms nearly so (r = 0.987); several nets share
identical (walls, forms, atoms) classes.**

## Verdict table (before → after)

| # | Hypothesis | Before (23 rungs) | After (37 rungs) | Verdict |
|---|---|---|---|---|
| H1 | P-addition law | 96/98 | **109/109** pure pairs exact; 2 cell-wise-injection pairs (both rand06) | **STRENGTHENED** |
| H2 | d2_min(r2) ≤ d2_min(r1) | 11/11 | **17/18**; 1 violation (rand17) | **FALSIFIED** (confirmed) |
| H3 | cert sparsity ↓ with complexity | r ≈ −0.70 | weights/atoms vs walls **−0.660**, triples **−0.697**, forms **−0.699**, atoms **−0.652** (n=37) | **UNCHANGED** |
| H4 | iter-1 rank ~ atoms | r = 0.812 | **r = +0.821**; upper-bound clause: final ≤ iter-1 in only **5/37** | **SPLIT**: linearity STRENGTHENED; upper-bound FALSIFIED (32/37) |
| H5 | collapse-spike-break (strict) | 6/23 = 26% | **7/37 = 18.9%** | **STRENGTHENED** (minority claim) |
| H6 | time ~ atoms² | median 1.94 | **median 2.20**, range **1.41–4.32**; only **9/18** in [1.5, 2.5] | **WEAKENED** |
| H7 | iters unpredictable from W/T | r < 0.05 | r(iters, walls) **+0.316**, triples **+0.303**, atoms **+0.534**, forms **+0.514** | **FALSIFIED** (as an "r<0.05" claim) |
| H8 | degeneracy flags | — | d2_min=0: **2/37**, no new; mass=0: **4/37**, all with d2_min > 1/16; biconditional holds **37/37** | **STRENGTHENED** |

## Notes per hypothesis

**H1** — All 109 pure consecutive consistent→next pairs satisfy
P(k+1) = P(k) + fails(k) exactly, including transitions into the
resolving INCONSISTENT iteration (e.g. rand02-r1: 289+49=338 line
5→6, 338+5=343 line 6→7). The only non-law point sources remain
the two cell-wise-False injections, both in rand06: r1 gap 10 = 0
fails + 10 injected (lines 56→58, cell-wise line 57, 206 cells/93
bad) and r2 gap 18 = 0 + 18 injected (lines 78→80, cell-wise line
79, 507 cells/435 bad).

**H2** — Mechanical confirmation: rand17 d2_min r1 = 0 (line 269) <
r2 = 1/36 (line 276), so the law fails. Final full-cohort tally
**17/18 hold, 1 violation**. Do not resurrect. (Weakest supporting
case: rand02 has equality 49/4356 = 49/4356, lines 9/18.)

**H3** — The claim holds for the **sparsity ratio** weights/atoms
(r = −0.65…−0.70 vs all four covariates, n=37), matching the prior
≈ −0.70. Raw weight count is *not* anticorrelated (r = +0.030…
+0.245). Covariate collinearity persists: r(walls, triples) =
+0.965, r(forms, atoms) = +0.987 — but walls/triples are **not**
perfectly collinear (T = ⌊(W−1)/2⌋: 4w→1t and 6w→2t).

**H4** — iter-1 rank vs atoms r = +0.821 (37 rungs), essentially
unchanged from 0.812; forms is a marginally better single predictor
(r = +0.857). The "upper-bound" clause fails: final rank exceeds
iter-1 rank in **32/37** rungs (e.g. rand06-r2: 162→569, lines
65→80). The 5 "holding" rungs are all *equality* cases: rand10
r1/r2 (lines 214/218), rand11 r1/r2 (lines 223/227) — resolved at
iter 1 — and rand14 r1 (77 = 77, lines 243→244).

**H5** — Strict version (fails ≤ 5 within the last 2 consistent
iterations **and** an earlier consistent iteration with fails > 5)
reproduces the prior 6/23 exactly under this definition; expanded
tally **7/37 = 18.9%**: rand03-r1 (line 23), rand06-r2 (line 78),
rand15-r2 (line 95), rand30-r1 (line 157), rand30-r2 (line 166),
rand08-r2 (line 191), rand17-r2 (line 273). Only one new rung
joined (rand17-r2); the looser "any of last-2 ≤ 5" variant gives
9/37 = 24.3%. Minority claim intact.

**H6** — Median exponent drifted 1.94 → **2.20**; the spread is now
wide (rand14 **+1.41** to rand08 **+4.32**), and only 9/18 nets fall
in [1.5, 2.5]. The 7-wall nets systematically overshoot (rand08
4.32, rand09 4.25, rand02 3.72); small nets undershoot. "≈ atoms²"
is no longer a good center; the exponent looks wall-count-dependent.

**H7** — The unpredictability claim breaks on the expanded data:
iteration count now correlates moderately with walls (+0.316),
triples (+0.303), and atoms (+0.534), because the new small nets
(rand10/11/14/16) resolve in 1–3 iterations while 7-wall nets take
up to 15 (rand06-r2, lines 65–80). Still far from deterministic:
identical-size counterexamples abound — (7w, 22f, 971a): rand02 3
iters, rand22 4, rand17 2 (lines 4/101/265); (7w, 27f, 1461a):
rand06 9, rand07 2, rand09 2 (lines 51/172/197).

**H8** — d2_min = 0: exactly **2 instances**, both pre-existing,
none among the 12 new rungs — rand06-r2 (line 82, mass nonzero) and
rand17-r1 (line 269, mass = 6846525/1126712182 > 0). The
grid-triple-coincidence mechanism itself is not transcript-testable,
but both instances are consistent with it (and both were verified
first-hand by the orchestrator's degeneracy-flag-audit probe).
mass = 0: **4 rungs**, each with d2_min > 1/16 — rand23-r1 5/72
(line 128), rand10-r1 5/18 (line 216), rand10-r2 1/9 (line 220),
rand11-r1 5/36 (line 225) — and zero converse violations; the
biconditional mass=0 ⟺ d2_min > 1/16 holds on **all 37 rungs**.

## New patterns

**P-a (localization rigidity)** — **3/18** nets have identical d2_min
*and* d2_median across both rungs: rand02 (7w; lines 9/18: 49/4356,
133369/4356 both), rand14 (3w; lines 246/251: 25/576, 9769/576
both), rand16 (4w; lines 257/263: 5/144, 533/144 both). **Not
wall-count-dependent** (3, 4, and 7 walls all represented; 4-wall
rand05/rand30 are *not* rigid). A further 7/18 nets match on d2_min
only (rand05, 07, 08, 09, 12, 27, 30). Caveat: the earlier filed
"2 instances" (rand14+rand16) used a looser reading; under the
strict both-fields metric the total is 3 (rand02 was previously
missed). Support sets differ across rungs in all 3 rigid nets
(e.g. 40→54 weights, lines 8/17), so rigidity is a property of the
distance spectrum, not the support.

**P-b (iter-1 resolutions)** — **4/37** rungs (prior 0/23): rand10
r1 (line 214), rand10 r2 (line 218), rand11 r1 (line 223), rand11
r2 (line 227). Size-associated: mean atoms 594 vs 1331 for the
rest; all are 3–4 wall nets. But **not size-determined**: rand11
and rand14 have identical rung geometries (3w, 14f/395a and 3w,
17f/581a; lines 222/242, 226/247) yet rand11 resolves at iter 1 and
rand14 needs 2 iterations (lines 223 vs 243–244); likewise (4w,
16f, 515a): rand10 1 iter (line 214) vs rand30 7 iters (lines
153–159).

**P-c (non-localization)** — **4/37** rungs with mass_within_quarter
= 0: rand23-r1 (line 128, the only old-cohort instance), rand10 r1
+ r2 (lines 216, 220), rand11-r1 (line 225). All 4 pass the H8
check. **rand10 is the first and only net with both rungs
non-localizing** (rand11-r2 escapes with mass = 5/1452, line 229,
d2_min = 1/18 < 1/16).

**P-d (d2_min = 0)** — Both filed instances verified verbatim, **no
new ones**: rand06-r2 (line 82) and rand17-r1 (line 269). Both
carry positive mass, so the flag does not imply an empty/degenerate
support.
