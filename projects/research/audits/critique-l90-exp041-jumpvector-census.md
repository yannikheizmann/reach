# λ90 critique — exp-041 (FG-P2: passive jump-vector identification of the wall skeleton) — adversarial census of the FULL-RUN landing

Auditor: λ90 (independent adversarial second hand). Fired: 2026-11-21, post-landing (commit 7a56d7b).
Stance: FALSIFY the landing, not confirm it. All worker/orchestrator results below are PROVISIONAL
pending the orchestrator's first-hand re-verification of every catch recorded here.

## VERDICT TABLE (final)

| Duty | Area | Status | Catches |
|------|------|--------|---------|
| 1 | Determinism + replay (net 2 at 3 rungs; smoke) | PASSES — exact reproduction modulo timing | — |
| 2 | Independent re-derivation (walls, oracle, P1, misses, precision) | PASSES — 0 mismatches on all 28 nets; both evaluation paths agree; all 3 missed walls verified | — |
| 3 | Corrected miss model (lattice, ē, P(≤1), census, Poisson) | Arithmetic REPRODUCES (2.3237; P(≥3)=0.410; net2w4 26.66%) — but the landing MISRANKS its own model output and misstates two constants | CATCH-1, CATCH-2, CATCH-3 |
| 4 | The bars (P1, P2-recall, P2-precision, P3/coupon-fit bias) | All four bar adjudications CORRECT; aggregates reproduce; coupon-fit bias flag confirmed and refined | — (CATCH-1 touches the recall narrative) |
| 5 | Counterexample search | NEGATIVE on all searches (no spurious beyond 17+3, no all-rung-invisible wall, no pair < 1/6, no hidden discards/oracle fails); F6 prose erratum found | CATCH-4 |

Final verdict: **REJECT-AND-REPAIR** — the landing's substantive results
(all four bar adjudications, the ground truth, the miss-event model,
the F8 refutation) are independently CONFIRMED, but the results layer
contains four specific false statements (CATCH-1..4) that must be
repaired before the landing is registered; no rerun and no bar change
is needed.

## DUTIES CHECKLIST (remit as fired)

- [x] 1. Determinism + replay: net 2 end-to-end at ε ∈ {1/4, 1/8, 1/16} MATCHES results-net2.json modulo wallclock_s; smoke MATCHES smoke-output.txt modulo timing. (Section 1)
- [x] 2. Independent re-derivation with OWN code (Section 2):
  - [x] (a) ground-truth skeleton rebuilt for ALL 28 nets (beyond the required ≥5): 154/144/2/8 exact, 0 mismatches on every stored field
  - [x] (b) jump oracle verified at 485 sampled points on 5 nets by my own exact value-level (net_eval) evaluation: nonzero+perpendicular on functional extents, zero on dead walls, both paths agree exactly
  - [x] (c) per-wall n_zero_jump_subseg counts confirmed on all 28 nets; corrected-lemma counterexample search NEGATIVE (no functional zero-jump subsegment, no dead nonzero-jump subsegment, jump constant per subsegment everywhere, no duplicate lines)
  - [x] (d) three missed walls verified (identities, ℓ_full/ℓ_func 8.000/1.000, 6.456/2.561, 8.246/1.203, all detected at 1/4 and 1/8)
  - [x] (e) precision aggregates reproduced (28/28 precision=1 and 0 spurious at 1/16; 3 at 1/8 on nets 3/19/27; 17 lines/14 nets at 1/4; nets 1/4 clean at all rungs); 4 spurious exhibits' attributions spot-checked by my own stream reimplementation — all honest
- [x] 3. Corrected miss model (Section 3): 48-point lattice ✓; ē exact per orientation ✓ (range 0.4167–0.4295·ε — see CATCH-3); P(≤1) from `len(cl) < 2 → skip` ✓; my own cohort census: 2.3237 expected, P(≥3) = 0.4102 (exact Bernoulli 0.4162) ✓; risk ranking: net2w4 rank 1 at 26.66% ✓, net27w2 16.76% but rank 6 (CATCH-1), net24w3 rank 28 at 0.81% ✓; sizing threshold λ₀ = 6.638, N ≳ 15,827–16,314/ℓ_func, certifies ℓ_func ≳ 2.47–2.55 (CATCH-2); F8's two registered errors confirmed by reading expected_miss_census.py:47 and reproducing its 0.007 under its model
- [x] 4. Bars re-adjudicated, all cited quantities recomputed (Section 4): P1 false-as-stated → corrected ✓ right; P2-recall FAILED 3/144 ✓, REFUTED-branch correctly NOT fired ✓; P2-precision HOLDS at 1/16 ✓; P3 max votes 390/193/102 ✓, vote rate ∝ ε ✓ (closure 0.999/1.003/0.999), coupon_fit c bias flag CONFIRMED (+ second source: interval-censoring)
- [x] 5. Counterexample search (Section 5): NEGATIVE on all four searches (no spurious beyond 17+3; no all-rung-invisible wall; no parallel pair < 1/6; no hidden discards/oracle fails — max 4 discards, 0 oracle fails); F6 prose erratum found (CATCH-4: net 7 = 4/11 not 6/11, net 3 = 4/7 not 7/11, stress set at 1/4 missing net 7)
- [x] 6. This report written section-by-section (write-first honored); scratch in audits/scratch-l90/ (11 files); remit registered at knowledge/CRITIC-PROTOCOL.md tail. No landing artifact edited.

---

(work log appended below, section by section)

## Section 0 — environment and method

- Scratch: `audits/scratch-l90/` (all scripts + logs cited below). All
  compute single-process, nice 19, seconds-to-minutes. No landing
  artifact was edited; no file under `experiments/exp-041-*` was
  modified.
- My re-derivation (`scratch-l90/l90_common.py`, `l90_gt.py`) shares
  NOTHING with run_fg2 except the registered machinery it is allowed
  to share: `fc1`/`reps` from frozen exp-028 (imported directly), the
  exp-038 NETS list (verified verbatim against
  `experiments/exp-038-dualpair-forms-census/run_exp038.py:52`), and
  the fc1 pattern convention read first-hand from
  `experiments/exp-018-exact-rep-efficiency/reps.py` (wall d 0-indexed
  ↔ bit `W−1−d`, tie `>=0 → 1`, `table → piece → terms`). My geometry
  (boundary-stabbing box segments, projection-parametrized
  subsegments, all-pairs cut completion) is my own; my jump
  evaluation runs in TWO independent paths: (T) my own table/bit
  logic, (V) a value-level path via `reps.net_eval` (= `rp.forward`)
  with one-sided exact difference quotients, which uses no table at
  all. run_fg2's probe engines were never imported by any analysis
  script (only by the duty-1 replay driver, which is the registered
  machinery by definition of replay).
- Fixed during the audit (my bug, not the executor's): my first
  value-level jump formula used the symmetric difference f(p+δn) −
  f(p−δn), which measures σ + δ·(g⁺+g⁻)·n (gradient SUM), not the
  jump; caught it because it disagreed with the table on net 2 wall 4
  (apparent tangential component 55/9), rewrote it as one-sided
  quotient differences; after the fix the two paths agree exactly
  everywhere tested. Recorded as an auditor-erratum for transparency.

## Section 1 — DUTY 1: determinism + replay — PASSES

- **Smoke replay** (`scratch-l90/l90_replay_smoke.py`,
  `smoke-replay-stdout.txt`, log in scratch): re-ran
  `python3 run_fg2.py --smoke`; output matches `smoke-output.txt`
  EXACTLY modulo timing (normalized diff empty; exit 0). Registered
  smoke numbers reproduced: net 2 walls=7 onbox=6 functional=6
  dead=0 off_box=1 corners=8, probe(1/16, N=200) votes=1 detected=0
  discards=0 oracle_fails=0; nets 3/5 identical; same line order.
- **Net-2 full replay** (`scratch-l90/l90_replay_net2.py`,
  `replay-net2.log`): re-ran `run_net(2, 1)` — the full registered
  path: ground truth + all three ε streams × 8-rung ladder × 6400
  accepted pairs. The entire result structure (ground truth, oracle
  crosscheck, all rung bookkeeping, all detected lines with per-vote
  data, per_wall_first_rung/vote, spurious, coupon_fit, discards,
  oracle_fails, direction_resamples, seeds) matches
  `results-net2.json` EXACTLY modulo the `wallclock_s` fields.
  Seeds: 20261120001 / 20261127920 / 20261135839 (ε = 1/4, 1/8, 1/16)
  identical stored vs replay. Vote counts 186/85/40 match
  run-output.txt lines 2–4. The pinned LCG determinism claim
  REPRODUCES first-hand on one net end-to-end at every rung.

## Section 2 — DUTY 2: independent re-derivation — the stored ground
## truth reproduces EXACTLY; the jump oracle verifies on BOTH paths

### 2a. Wall skeleton, all 28 nets (`scratch-l90/l90_gt.py`, output
### `l90-gt-census.json`)

- My cohort totals: **154 walls, 146 on-box, 144 functional, 2 dead
  on-box, 8 off-box** — the registered 144/2/8 split reproduces
  exactly. Per-net: every one of the 28 nets matches the stored
  JSON on n_walls, n_onbox, n_functional, n_dead_on_box, n_off_box.
- Per-wall, per-subsegment: **ZERO mismatches** on: on-box flag, exact
  len2 (Fraction equality), n_subseg, n_zero_jump_subseg, functional
  flag, and the full geometric subsegment multiset (len2, nz flag,
  and all 5 jump vectors per subsegment) — i.e. I reproduced every
  stored per-subsegment jump value exactly, wall by wall, on all 28
  nets, with my own geometry and my own table logic.
- Dead walls: net 17 (line [1/6, −3/2, −83/36]) and net 19 (line
  [5/6, −5/6, −151/36]) classify dead in my re-derivation; every
  sampled subsegment point of both has zero jump in my data (no
  `dead_but_nonzero` mismatch anywhere).
- No duplicate wall lines cohort-wide (0 coincident (normal, offset)
  keys across 154 walls) — the cut-completeness argument (every wall
  line crossing an in-box point of another wall's segment is a cut)
  is structurally sound, so the per-subsegment pattern-constancy —
  the load-bearing fact for "jump constant per subsegment" — holds.
- Extra structural facts my census adds: all on-box walls are genuine
  2-boundary-point segments except **2 walls that lie exactly ALONG
  box edges** ('EDGE' kind; see Section 5 for their probe
  treatment — they are a boundary case worth the orchestrator's
  attention, though no bar depends on them); no tangent (corner-only)
  walls; no zero-length on-box walls.

### 2b. Jump oracle by my own exact evaluation (value level) —
### CONFIRMED

`scratch-l90/l90_common.py::value_jump` + the deep pass of
`l90_gt.py`: on nets **2, 17, 19, 24, 27** (chosen to cover
functional walls, both dead walls, and all three missed walls) at
**every one of the registered 5 sample points per open subsegment —
485 points total** — my value-level path (net_eval one-sided
difference quotients at two scales plus a tangential probe; exact
Fractions; probe scales chosen per-point from exact margins) shows:

- **σ = 0** at all 485 points: no value discontinuity anywhere
  sampled (the network is continuous across every wall — the
  two-scale check isolates σ exactly and finds 0 each time);
- **tangential jump component = 0** at all 485 points: the
  two-sided gradient difference is exactly perpendicular (rank one)
  wherever nonzero — and exactly zero on the dead walls' full
  extent;
- **normal jump component == table jump component** at all 485
  points: the value-level jump equals the region-table jump exactly
  (Fraction equality), so the registered ground truth is the
  network's actual jump behavior, not a table artifact;
- **functionality classification agrees everywhere** (nz from the
  value path == stored nz).

### 2c. P1: the piece-merge phenomenon and the corrected lemma

- Per-wall n_zero_jump_subseg counts: my re-derivation matches the
  stored counts on ALL 28 nets, all 146 on-box walls (not just the
  required 3 nets) — zero mismatches.
- p1_strict = 0/28 and p1_all_samples_ok = 28/28 reproduce from my
  own data (constancy + perpendicularity checked per subsegment).
- **Counterexample search against the corrected lemma** ("nonzero
  perpendicular jump exactly on the functional extent; dead walls
  zero everywhere"): NEGATIVE. In my re-derivation: no functional
  subsegment with zero jump, no dead subsegment with nonzero jump, no
  non-perpendicular sampled jump, no non-constant within-subsegment
  jump (the proof-sketch's constancy claim verified empirically at 5
  points × every subsegment × 28 nets), no duplicate lines that
  could break cut completeness, no unroutable adjacent pattern
  anywhere sampled. The corrected statement is CONFIRMED at the
  sampled-data level on the whole cohort, and the strict prereg
  statement is indeed false-as-stated (every net has zero-jump
  subsegments on functional walls — the piece-merge phenomenon is
  real and universal across the cohort).

### 2d. The three missed walls — identities, extents, coarser-rung
### detection

All three reproduce exactly from my independent census (and from
the stored JSONs):

| wall | line | ℓ_full (mine) | ℓ_func (mine) | landing's claim |
|------|------|---------------|---------------|-----------------|
| net 2 wall 4 | x₁ = 5/3 | 8.000 | 1.000 (12.5%) | 8.000 / 1.000 (12.5%) ✓ |
| net 24 wall 3 | (2/3)x₁+(5/6)x₂ = 95/36 | 6.456 | 2.561 (39.7%) | 6.456 / 2.561 (39.7%) ✓ |
| net 27 wall 2 | (1/3)x₁−(4/3)x₂ = 41/18 | 8.246 | 1.203 (14.6%) | 8.246 / 1.203 (14.6%) ✓ |

Coarser-rung detection (λ ∝ ε corollary): net 2 wall 4 is matched at
ε=1/8 (first rung 6400) and ε=1/4 (first rung 1600) — verified in
the stored per_wall_first_rung and reproduced identically in my
net-2 replay; net 24 wall 3 and net 27 wall 2 likewise matched at
both coarser rungs (verified in results-net24.json / results-net27.json
per_wall_first_rung; see Section 4 for the full bars re-adjudication).
At ε=1/16 all three are absent from matched_functional_walls at every
rung — missed walls, not late detections.

(continued — duty 3 onward appended below)

## Section 3 — DUTY 3: the corrected miss model under attack

Scratch: `l90_miss.py` + `l90-miss-census.json` (my census, written
BEFORE reading the orchestrator's script); the orchestrator's
`orchestrator-miss-census.py` was read and re-run only afterwards, for
a numeric diff.

### What reproduces exactly

- **48-point direction lattice at ε=1/16** (m,n ∈ {−4..4}², m²+n² ≤ 16
  in 1/64 units, excluding (0,0)): count = 48, confirmed by my own
  enumeration (and by the orchestrator's own assert).
- **P(Poisson(λ) ≤ 1) = e^{-λ}(1+λ) as the miss event**: confirmed
  from the cluster code (`run_fg2.py:501-503`, `len(cl) < 2 →
  skip`): a wall with 0 or 1 votes never forms a detected line. My
  re-derivation of the vote mechanics (a vote is cast for direction
  n = prim(jump) with projection n·mid; two votes on one wall always
  cluster and always match, since both lie within ε/2 of the wall's
  offset) confirms ≥2 votes ⟺ detected.
- **ē_wall per orientation**: my exact per-wall ē (Fractions over the
  48 lattice points, unit normal) reproduces the orchestrator's
  per-wall values and the cohort totals: **expected misses (bar set)
  = 2.3237** (orchestrator: 2.324; landing: 2.32) ✓; **P(≥3 |
  Poisson(2.3237)) = 0.4102** (landing: 0.41) ✓; the exact Bernoulli
  complement over the 144 per-wall probabilities gives P(≥3) = 0.4162
  — the Poisson approximation is conservative by ~0.006, immaterial.
- **Bar set = all 144 functional walls**: no functional on-box wall
  has ℓ_full < 1/2 (short_walls_reported empty cohort-wide at every
  rung), so "3/144" is the exact bar denominator; my census sum over
  all 144 equals the bar-set sum.
- **net 2 wall 4: p_miss = 26.66% (rank 1/144)** ✓ the landing's
  26.7%; **net 27 wall 2: 16.76%** ✓ the landing's 16.8% — but see
  CATCH-1 on its rank; **net 24 wall 3: 0.81%** (landing: "~0.9%";
  rank 28/144 — "mid-tail" ✓, the value is a slight overquote of both
  my census and the orchestrator's own arithmetic).
- **F8's two registered errors confirmed by reading**
  (`audits/scratch-exp041-verify/expected_miss_census.py:47`):
  `p_miss = exp(−6400·(1/16)·ℓ_func/64)` is P(0) (no ≥2-vote
  threshold) with ē = ε (coupon constant c = 1). Reproducing F8's
  model on my census: expected misses 0.00705 vs the registered F8
  output "0.007" ✓ — the refuted census's own numbers are honest
  under its (wrong) model.
- **λ ∝ ε corollary**: the three misses occur only at ε=1/16 and all
  three walls are detected at both coarser rungs (per_wall_first_rung:
  net2w4 1600/6400, net24w3 1600/400, net27w2 1600/6400 at
  ε=1/4/1/8) ✓. Refinement: the direction lattices are NOT
  self-similar (48/196/796 accepted points; the 1/8 set is not the
  2× dilation of the 1/16 set), so ē/ε drifts by up to ~1.5% across
  rungs (axis: 0.4167 → 0.4209 → 0.4231) — the corollary is
  approximate at lattice level, and empirically excellent: my
  model-predicted cohort vote totals match the observed
  7307/3666/1827 to ratios 0.999/1.003/0.999 at ε=1/4/1/8/1/16 (an
  independent closure test of every λ in the census at all three
  rungs).

### CATCH-1 (moderate — load-bearing paragraph misranks the model's
### own output)

`experiments/exp-041-fg2-jumpvector-skeleton/README.md:243-246`:
"The corrected model's two highest-risk walls in the entire cohort are
net 2 wall 4 (26.7% miss) and net 27 wall 2 (16.8%) — exactly the two
observed misses". **FALSE.** By the corrected model's own census —
mine AND the orchestrator's own script output (re-run first-hand;
`scratch-l90/`, table below) — net 27 wall 2 is the **6th**-highest
risk (16.76%), behind four DETECTED walls: net 18 wall 4 (22.23%),
net 7 wall 6 (22.22%), net 12 wall 5 (18.12%), net 10 wall 1
(17.83%). The sentence claims a postdictive sharpness the model does
not have. The companion phrase at README:255-256 ("the misses
concentrate exactly at the smallest ℓ_func") is likewise overstated:
by ℓ_func the misses sit at cohort ranks 1 (1.000), 6 (1.203), and
~28 (2.561) — the two smallest ℓ_func walls after net 2 wall 4
(net 7 wall 6 at 1.064, net 18 wall 4 at 1.095) were NOT missed.
Model-consistency itself SURVIVES (P(≥3) = 0.41; top-6 contains two
of the three misses; the third is a mid-tail event) — but the repair
must restate it honestly: "the top-6 risk set contains the two
small-extent misses (ranks 1 and 6); four higher-risk walls
(net 18 w4, net 7 w6, net 12 w5, net 10 w1) were detected; net 24
wall 3 is rank 28 at 0.8%".

### CATCH-2 (minor — the 1% sizing threshold is 6.64, not 6.4)

`README.md:251-253`: "a functional wall needs λ ≳ 6.4 for P(≤1) <
1%". At λ = 6.4, P(≤1) = e^{-6.4}·7.4 = **1.23% > 1%**; the
threshold solving (1+λ)e^{-λ} = 0.01 is λ₀ = **6.6384**. The
downstream sizing numbers inherit the slip: N ≳ λ₀·A/(ℓ_func·ē) =
**15,827–16,314/ℓ_func** over the cohort's orientations (landing:
"≈ 15,500/ℓ_func", ~4% low), and the 6400 rung certifies ℓ_func ≳
**2.47–2.55** (landing: "≳ 2.4"). Direction of the error: the landing
is OPTIMISTIC on all three constants; no bar depends on them (they
are post-hoc sizing guidance), but they must be corrected.

### CATCH-3 (minor — the ē orientation range is wrong)

`README.md:234`: "ē_wall = E|(p,q)·n̂| ≈ 0.41–0.53·ε depending on
wall orientation". Over the 48-point lattice the true range is
**0.4167·ε (axis normals) to 0.4295·ε**, both over the cohort's
orientations and over a sweep of ALL primitive normals up to slope 8
(global max 0.4295 at (1,4)); 0.53·ε is unattainable (for reference,
the continuous-uniform-disc value is 4/(3π) = 0.4244·ε,
orientation-independent). The per-wall ē VALUES actually used in the
census are correct (my totals match to 3 decimals), so this is a
prose error in the landing paragraph only.

### Refinement notes (no repair required, recorded for the model)

- **Boundary-coincident functional walls (2 of 144)**: net 6 wall 0
  (y = 4, exactly the top box edge) and net 9 wall 2 (x = 4, the
  right box edge) lie ON the box boundary, so only the outward half
  of each direction lattice can produce a straddling pair (x is
  always drawn inside the box): their true λ is HALF the census
  value (net 6 w0: λ 13.0 → 6.5, p_miss 0 → 1.1%; net 9 w2: λ 9.1 →
  4.6, p_miss 0.1% → 5.8%). Correcting the cohort sum: 2.32 →
  ≈ 2.39 — the expected-miss total is slightly UNDERSTATED, i.e. the
  observed 3 misses are even more model-consistent. Both walls were
  detected at every rung (first rungs 1600/1600/3200 and 200/200/3200
  — consistent with the halved λ). The landing's census (and mine
  before this correction) treats them as interior walls.
- **Vote-loss near corners**: a pair crossing a functional extent
  within ε of an intersection with ANOTHER functional wall produces a
  composite jump in a different direction class — such crossings do
  not vote for the wall. This deflates true λ below the census value
  (miss probabilities are UNDER-estimated), again favoring the
  model-consistency conclusion; for the three missed walls the effect
  is O(ε²·κ/ℓ_func) — small but nonzero. Not quantified cohort-wide
  (minutes-scale; not needed for the verdict).

## Section 4 — DUTIES 2e + 4: precision aggregates, spurious
## attributions, and the four bars

Scratch: `l90_bars.py` (output `l90-bars-report.json`),
`l90_attr.py`.

### 2e. Precision aggregates — all reproduce

- ε=1/16: precision = 1 on **28/28** nets, **zero** spurious lines,
  zero nets with precision None. ✓
- ε=1/8: **3 spurious lines on nets 3, 19, 27** (precision 5/6, 4/5,
  6/7); all other 25 nets clean. ✓
- ε=1/4: **17 spurious lines across 14 nets** — exactly the listed
  set {2,3,6,7,9,12,16,17,19,20,24,26,27,29} (3 nets have 2 lines:
  27, 9, 26; 11 have 1). ✓
- **Nets 1 and 4 clean at ALL rungs** ✓ (never in any spurious list;
  precision 1 at every rung).
- Max votes per net: **390 (net 20, 1/4), 193 (net 20, 1/8), 102
  (net 6, 1/16)** ✓.

### Spurious attribution spot-checks (my own stream reimplementation)

I reimplemented the registered probe stream from the frozen spec
(pinned LCG, 2^12 x-grid, denominator-64 direction resampling,
straddle→vote; `l90_common` machinery only) and verified it against
the stored artifacts for **(net 3, 1/8), (net 19, 1/8), (net 27, 1/8),
(net 2, 1/4)**: vote counts 160/129/179/186 match stored
160/129/179/186; discards and oracle_fails match (0/0 everywhere);
every stored spurious vote (index, projection) reproduces exactly.
(My first run diverged on net 19 — auditor bug: I fed the 1/16 seed
with 1/8 acceptance; fixed and re-verified. Recorded for
transparency.) My own attribution test on all 20 exhibits' votes:

- **net 19 (1/8 and 1/4)**: all votes carry the identical composite
  jump (−5/12, 0); no candidate on-box wall of direction (1,0) lies
  in the strip; my off-box window test names the line:
  **wall 5, x = 121/30 ≈ 4.033** — an off-box wall just outside the
  right box edge. Stored label "off_box_line_suspected" ✓ HONEST, and
  my check identifies the specific line.
- **nets 3, 27 (1/8), 2, 3, 6, 27×2, 7, 9×2, 12, 16, 17, 20, 24, 26×2,
  29 (1/4)**: stored labels "other" with all votes unexplained; my
  test agrees — each exhibit's votes carry a composite jump (e.g.
  net 3 1/8: jump (−43/36, −1/9); net 2 1/4: jump (±55/12, ∓101/36))
  matching no single wall jump and no two-wall jump sum of
  same-direction walls within the strip.
- **Label census**: all 20 spurious exhibits are "other" (19) or
  "off_box_line_suspected" (1); **no exhibit is labeled
  double_crossing or parallel_merge**. The landing's phrase "the
  parallel-double-crossing mechanism contributes" (README:266-267)
  is therefore an interpretation without exhibit-level support in
  the stored attribution data — the stored data attributes ALL
  coarse-rung spurious lines to unexplained composite jumps (the
  "additional mechanisms" the landing names) and to the one off-box
  line. Not a bar issue (attribution is registered best-effort and
  the exhibits themselves are the finding), but the sentence should
  not imply the F6 mechanism was observed in the attributions.

### The bars, re-adjudicated (every quantity recomputed)

- **P1**: FALSE-AS-STATED → corrected statement — adjudication
  CORRECT. p1_strict 0/28, p1_all 28/28 reproduce from my own data;
  per-subsegment evidence complete (Section 2c); the stored-data
  internal scan finds zero anomalies (no perp_ok=false, no anomaly
  fields, nz flags self-consistent) on all 28 nets. One prose slip:
  README:211 says the corrected statement "holds on all 154 walls ×
  5 samples/subsegment" — the sampled object is the 146 ON-BOX walls
  (the 8 off-box walls have no subsegments); the number 154 there
  should read 146.
- **P2-recall**: bar FAILED on 3/144 — CORRECT and honest. The
  REFUTED-branch (systematic class) NOT firing is adjudicated RIGHT:
  no functional wall is invisible at all three rungs (empty set —
  every wall detected at some rung); the misses sit at model ranks
  1/6/28, not as a class; 141/144 detected at 1/16 including all
  ℓ_func < 2 walls except two; all three misses vanish at the
  coarser rungs; P(≥3|model) = 0.41. (With CATCH-1's repair, this
  adjudication stands unchanged.)
- **P2-precision**: HOLDS at the registered rung (1/16: 28/28,
  zero spurious) — CORRECT; coarse-rung exhibits recorded and (per
  above) honestly attributed. The F6-prediction framing survives
  with CATCH-4's correction (the F6 set was wrong for net 7 but the
  landing already treats it as a subset of the observed 14 nets).
- **P3**: max votes 390/193/102 ✓; vote rate ∝ ε CONFIRMED at
  cohort level (totals 7307/3666/1827, successive ratios 1.99 and
  2.01 — and matching my model prediction at every rung within
  0.3%); 362.3 s ✓ (run-output.txt:114; the log is complete and
  clean through [28/28] net 25 — consistent with "exit 0", though
  no process record exists to verify the exit code itself). The
  coupon_fit bias flag is CORRECT and I refine it: the stored c
  (uses full ℓ) has median 0.198 at 1/16 across the 141 uncensored
  rows; correcting per-wall to c·ℓ_full/ℓ_func gives median 0.296
  ≈ 0.70·(ē/ε) — i.e. besides the full-ℓ deflation there is a
  second downward source, the doubling-ladder interval-censored MLE
  itself (ln(N_i/N_p)/(N_i−N_p) shrinks ~ln2 when detection
  concentrates one rung past the expected-vote scale, on top of the
  ≥2-vote threshold's rate conversion). Both bias sources point
  down; the landing's "descriptive only; superseded" status is right
  and no bar touches it. Exactly 3 walls are censored at 1/16 —
  precisely the three missed walls. ✓

## Section 5 — DUTY 5: counterexample search — NEGATIVE, with one
## registered-expectation erratum

- **Probe-detected walls absent from ground truth beyond the
  registered 17+3**: NONE — the recount is exactly 17 (1/4), 3 (1/8),
  0 (1/16), on exactly the registered nets.
- **Functional wall invisible at ALL THREE rungs** (the
  falsifier-fires-success RESULT class): NONE — all 144 are matched
  somewhere; the 3 misses are 1/16-only and detected at 1/8 and 1/4.
- **Parallel pair closer than 1/6 contradicting F6**: NONE. My own
  census over all 51 parallel on-box functional pairs: minimum d² =
  1/36 on nets 1 and 4 (walls 0,1 in both) — F6's load-bearing
  claim (ε = 1/16 < 1/12 parallel-safe on all 28 nets) is CONFIRMED
  exactly.
- **Discard/oracle-fail patterns**: cohort max discards = 4 (of ≥6400
  accepted draws per net-ε), oracle_fails = 0 everywhere — nowhere
  near the prereg's 1% anomaly threshold; nothing hidden.
- **Oracle crosscheck**: actually 25/25 checked/matched on every net
  (landing says "≥15/≥15" — true but understated).
- **Landing aggregates that do NOT reproduce**: exactly the four
  CATCH items below; everything else (wall split 154/144/2/8,
  recall table 5/6·4/5·5/6, vote maxima, spurious census, wallclock,
  seeds, per-wall first-rung data, all 28 nets' per-subsegment jump
  data) reproduces exactly.

### CATCH-4 (minor — registered F6 census prose contradicts its own
### archived output; propagated into the landing)

`README.md:76-79` (F6 erratum 2) lists the "true next-smallest
separations" as "… 5/11 (net 27), **6/11 (net 7)**, **7/11 (net 3)**, … all below 3/5". The archived F6 output
(`audits/scratch-exp041-verify/parallel-dist-output.txt`) and my
census both give: **net 7: d = 4/11 ≈ 0.3636** (walls 2,5) and
**net 3: d = 4/7 ≈ 0.5714** (walls 2,3). 6/11 ≈ 0.545 and 7/11 ≈
0.636 are wrong values; additionally "all below 3/5" is false for
the list's own 7/11 = 0.636 > 0.6 (it is true for the corrected
list). Consequence in the landing layer: the ε=1/4 predicted
precision-loss set "{nets 1, 4, 20, 29, 30, 23, 27}" (README:85-86,
repeated at README:265) **omits net 7**, whose true 4/11 < 1/2
belongs in it per F6's own criterion (d < 2ε). The prereg's
stress-rung clause ("any other net whose true parallel distance the
exact pass reveals below the sampler's estimate") therefore did fire
for net 7 and was missed in the registered expectation. No bar
impact: the registered precision bar is at 1/16 (parallel-safe,
confirmed), coarse-rung spurious lines are exhibits-not-failures,
and net 7's 1/4 exhibit is recorded in the data — but the F6 section
and the landing's repeated set must be repaired (corrected set:
{1, 4, 7, 20, 23, 27, 29, 30} at 1/4; {1, 4} at 1/8 — the latter
unchanged).

## CATCH REGISTER (summary)

| # | Severity | Location | False statement | Repair |
|---|----------|----------|-----------------|--------|
| 1 | moderate | README:243-246 (and 255-256) | "the two highest-risk walls … are net 2 wall 4 and net 27 wall 2 — exactly the two observed misses"; "misses concentrate exactly at the smallest ℓ_func" | net 27 wall 2 is model-rank 6/144 (16.76%); ranks 2–5 (net 18 w4 22.2%, net 7 w6 22.2%, net 12 w5 18.1%, net 10 w1 17.8%) were all detected; by ℓ_func the misses are ranks 1, 6, ~28 |
| 2 | minor | README:251-253 | "λ ≳ 6.4 for P(≤1) < 1%"; "N ≳ 15,500/ℓ_func"; "certifies ℓ_func ≳ 2.4" | λ₀ = 6.638 (P(≤1)|λ=6.4 is 1.23%); N ≳ 15,827–16,314/ℓ_func; ℓ_func ≳ 2.47–2.55 |
| 3 | minor | README:234 | "ē_wall ≈ 0.41–0.53·ε depending on orientation" | true range 0.4167–0.4295·ε (global orientation max 0.4295; continuous-disc ref 0.4244) |
| 4 | minor | README:77-79, 85-86, 265 | F6 list values "6/11 (net 7)", "7/11 (net 3)", "all below 3/5"; 1/4 stress set without net 7 | net 7: 4/11 (walls 2,5); net 3: 4/7 (walls 2,3); stress set at 1/4 gains net 7 → {1,4,7,20,23,27,29,30} |

Non-catch notes for the record (no repair mandated): the P1
"154 walls" prose slip (146 sampled; README:211); net 24 wall 3's
"~0.9%" (exact 0.81%); "parallel-double-crossing mechanism
contributes" (no exhibit carries that label; all 20 are
composite/"other" or the identified off-box line x = 121/30);
λ ∝ ε is lattice-approximate (48/196/796 accepted directions; ē/ε
drift ≤ ~1.5%; empirically confirmed by my vote-count closure);
EDGE-walls half-strip correction (expected misses 2.32 → ≈ 2.39;
both boundary walls detected); coupon_fit's second bias source
(interval-censoring, ≈ ln2 on top of full-ℓ); exit-0 not directly
verifiable from artifacts (clean complete log; consistent).

## FINAL VERDICT

**REJECT-AND-REPAIR.** The exp-041 landing is substantively
confirmed end-to-end by an independent re-derivation that shares no
analysis code with the executor: determinism replays exactly; the
entire stored ground truth reproduces with zero mismatches on all 28
nets; the jump oracle verifies on a second, table-free evaluation
path (net_eval value-level, 485 sample points, σ=0 and exact
perpendicularity everywhere); the piece-merge P1 adjudication is
right; the three misses are real, correctly identified, with extents
as registered, and are 1/16-only; the precision bars and all
headline aggregates reproduce; the corrected miss model's arithmetic
reproduces to 3 decimals and its vote-rate closure holds at all
three rungs; F8's refutation is justified and its two errors are
exactly as registered. The four catches are false STATEMENTS in the
results layer and the F6 prose — most importantly CATCH-1, which
overstates the corrected model's postdictive sharpness (the "two
highest-risk walls" sentence is contradicted by the orchestrator's
own census output) — and none of them changes any bar adjudication.
Repair the four named passages (plus the optional prose notes),
re-verify first-hand, and the landing may then be registered.

Subject to the standing regime: this report and every catch above
remain PROVISIONAL until the orchestrator's first-hand
re-verification.
