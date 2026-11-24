# λ96 — exp-054 executor-writer lane

## Remit

Write the executor `experiments/exp-054-h016-trained-differential/run_exp054.py` for the
JUST-FROZEN prereg `knowledge/frontiers/FH/PREREGISTRATION-H016B-EXP054.md` (741 lines,
§1–§8, binding spec). The executor ships REGISTERED NOT LAUNCHED (`LAUNCHED = False`);
the script must refuse to run the census unless the orchestrator flips that flag. The
self-test battery DOES run at write time and must exercise the PRODUCTION paths
end-to-end (imports, certificate pipeline on real small witness nets, frozen-record
joins, JSON output writer), with red/green verifiability per case.

Compute policy: writing + seconds-scale probes only. No census run. No big-W cohort
reps.build (D-A frozen design). No edits to any frozen artifact.

## Status: FINAL (registration commit pending; all battery + red/green +
## probe evidence recorded below)

## File inventory (created by this lane)

- [x] `experiments/exp-054-h016-trained-differential/run_exp054.py` — the
      executor (1699 lines; LAUNCHED = False)
- [x] `experiments/exp-054-h016-trained-differential/README.md` — status
      REGISTERED NOT LAUNCHED, battery results, flip instructions
- [x] `experiments/exp-054-h016-trained-differential/results/
      results-e054-battery-slice.json` — battery-slice artifact, written by
      the PRODUCTION writer, clearly marked "BATTERY SLICE — NOT CENSUS
      OUTPUT" (launched: false, raw-Fraction sentinel present)
- [x] `audits/lambda96-exp054-executor-writer.md` — this report
- [x] `audits/scratch-l96/probe-production-path.py` — certificate/cost
      probe on 4 witness nets
- [x] `audits/scratch-l96/probe-transfer-and-screen.py` — transfer
      arithmetic + b₃ census + λ92 detector screen probe
- [x] `audits/scratch-l96/probe-census-step.py` — census-step slice probe
      (census_net + adjudicate + secondaries + contract; NOT a census run)
- [x] `audits/scratch-l96/red-green-demos.py` — the red/green demonstrations

## Reading log (first-hand, in order)

- [x] `knowledge/CRITIC-PROTOCOL.md` — standing rules (incl. the dated 2026-11-21
      PRODUCTION-PATH BATTERY LAW, binding) + tail units λ93 (line 5223) / λ95 (5272)
- [x] `knowledge/frontiers/FH/PREREGISTRATION-H016B-EXP054.md` — IN FULL (762 lines
      on disk; the "741" in the remit matches the prereg's own §8 self-count, file has
      a freeze header; all sections §1–§8 read)
- [x] `experiments/exp-049-h016-separability-census/run_exp049.py` — in full (1258
      lines; engine functions to import verbatim per prereg §3.1: `net_cells`,
      `arrangement_walls`, `strip_cuts`, `refine_certificate`, `corroboration_slices`,
      `build_factor`, `wall_hits_open_W`, `FevalCache`, `battery`; note its own
      `LAUNCHED = True` — that is exp-049's flag, irrelevant to exp-054's)
- [x] `experiments/exp-024-trained-net-scale-probe/census.py` — in full (766 lines;
      NOTE line 100: `RUN = sys.argv[1] if len(sys.argv)>1 else "1"` at MODULE level —
      import-safe but argv-sensitive; harmless, recorded)
- [x] `experiments/exp-024-trained-net-scale-probe/results/results-run3.json` — joins
      probed first-hand (see §4 below)
- [x] `audits/scratch-exp042-landing/detector-screen-45.py` — in full (160 lines)
- [ ] `experiments/exp-049-h016-separability-census/results-e049.json` — structure probe below

### First-hand JSON joins already run (probe output quoted in §4)

- results-run3.json: 36 trained + 9 random, attrition 0; W=0 trained list CONFIRMED
  byte-exactly = {bump-a0-s0, bump-a2-s2, fold-a1-s1, pwl3-a1-s0, pwl3-a1-s2,
  pwl3-a2-s1, xor4-a2-s0, xor4-a2-s2} (matches prereg §1 verbatim); sec_convert
  total 27,259.9 s; the 8 W=0 nets' sec_convert total 3.66 s; trained n_cells 4–22;
  trained M ∈ [~332, ~1196], random M ∈ [~1146, ~2417] (all contain W).

## Sections

### 1. Prereg read notes and first-hand catches

(to fill)

### 2. Implementation notes (D-A / D-B / D-C, b₃ ≠ 0 controls, transfer lemma, strata, bars)

(to be finalized; working notes below)

- Engine import: run_exp049.py imports module-safe first-hand (0.1 s; module-level
  count-asserts + `__main__` guard only); its `battery()` passes 33/33 here.
- census.py imports module-safe (module-level `RUN = sys.argv[1]` noted; harmless).
  Both chains load reps.py separately (double module instance) — cross-chain
  consistency demonstrated first-hand: e49.net_cells(net) on a cen-built net joins
  the frozen M/n_cells exactly (probe: 4/4 nets).
- Production-path cost measured first-hand (probe-production-path.py): certificate
  stages 0.10–0.49 s/net on the witness nets incl. fold-a1-s1 (M≈312) — the census
  is comfortably LIGHT-MINUTES as registered.
- Transfer lemma: my first probe implementation had a ρ bug (ρ = 2·(hi−lo) instead
  of 2·hi) — CAUGHT BY THE HAND-δ CASE (this is exactly why §3.4 item 3(i) exists);
  hand values verified by independent literal arithmetic:
  hand pair δ_D = 269091/134217728, δ_W = 269779/134217728.
- d* measured: bump-a0-s0 d* = 35028375149411/18014398509481984 ≈ 0.001944 (==
  frozen drift_f to 6 dp); pwl3-a0-s0 d* ≈ 0.013884 (== frozen drift_f);
  both ≤ δ_D and ≤ 1/16; d* costs ≈ 0.2 s/net.
- Determinism joins byte-equal first-hand: pwl3-a0-s0, bump-a0-s0, xor4-a2-s0,
  fold-a0-s1 (final_mse, drift_f), rnd-a0-s0 (drift_f) — all True.
- λ92 detector screen re-implemented (template detector-screen-45.py): 45 nets
  screened in 0.6 s → flagged exactly {fold-a0-s1} (rb2: s=(0,1) pair (0,2) λ=1/70
  A≠B; s=(1,0) pair (0,2) λ=−272/223 A≠B; lvl1 none) — CONFIRMS the orchestrator's
  committed screen (c4cfc6b). fold-a0-s1 build+fix_output_bias+probe-grid
  grid_check: W=3 == frozen W, n_cells 5 == frozen, M join True, **0 grid fails** —
  confirms "verified exactly clean".
- bump-a0-s0 (battery item 5 known answer): production analyze certifies separable,
  both factors affine (0 interior bps each), W-join (0==0), grid_check 0 fails,
  LB_rect|W = 0. NOTE first-hand: its u AND v factors are CONSTANT (slopes [0]) —
  the rationalized net is a constant function on B (final_mse 0.0304 ≈ teacher
  variance; consistent with full affine collapse).
- fold-a1-s1: same C0 outcome (separable, both affine, LB_rect|W=0, grid 0 fails).
- pwl3-a0-s0: certified NON-separable, exact witness H = −22802741/35651584 at
  (−214/51, 5599/1207), ν_H = 2036137/67108864 > 0.
- rnd-a0-s0: NON-separable with ν_H = 0 (witness at (−1316/67, −502/7) inside B,
  outside W; hsup_W = 0) — a live exp-049-D6-case instance on the random side
  (boundary-theory material; does not gate the trained spectrum).

### 4. Seconds-scale probe findings (exact numbers)

**Final battery: 30/30 cases PASS** (`python3 experiments/exp-054-h016-
trained-differential/run_exp054.py --selftest`; exit 0). The battery
exercises the production paths end-to-end: the imported engine, the
transfer functions the census calls (`delta_box`, `exact_grid_drift`),
the production analyze with a real frozen record (B5), the frozen-record
join path (B4), and the production writer (`write_results_file`, the
same function and call convention the census uses, on the battery slice).

Cases (abbreviated names):
B1 exp-049 §7.3 battery verbatim (33 internal cases) — PASS
B2 pre/(i)/(ii) b₃ ≠ 0 controls — PASS (control (i) separable with
  u [−M,0,M]/[0,1], v-intercepts = exp-049 control (i)'s + 7/13;
  control (ii) rejected with witness H-value and point byte-equal to
  exp-049 control (ii)'s)
B3(i) hand pair — per-weight |rat(v)−v| == 1/512 on all 6 nonzero
  weights; δ_D == 269091/134217728; δ_W == 269779/134217728 (executor
  == independent literal hand arithmetic); brute exact-grid
  |f_rat − f_float| = 262947/134217728 ≤ δ_D — PASS
B3(ii)/B4 cohort joins — bump-a0-s0 d* = 35028375149411/18014398509481984
  (≈0.001944), pwl3-a0-s0 d* ≈ 0.013884;
  both ≤ δ_D and ≤ 1/16; (final_mse, drift_f, M_box, n_cells) byte-equal
  to results-run3.json on both nets — PASS
B5 bump-a0-s0 C0 end-to-end known answer through the production analyze
  (separable, both factors affine, W-join 0==0, probe-grid grid_check
  0 fails, ν_H = 0) — PASS
B6 universe 36+9=45, attrition 0; W=0 prior recomputed from the frozen
  record == the prereg §1 list; count-contract machinery on the slice
  (3 + 7 + 6 + 1 = 17 recomputed) — PASS
B8 λ92 fidelity CONFIRMATION — the detector over the 45-net cohort flags
  EXACTLY {fold-a0-s1} (44/45 no-coincidence; rb2: λ=1/70 and λ=−272/223,
  both A≠B, no lvl1) — CONFIRMS the orchestrator's committed screen
  (c4cfc6b); fold-a0-s1 build+fix_output_bias: probe-grid grid_check
  0 fails, W=3/n_cells=5/M byte-equal to the frozen record — PASS
B9 ground truth — net_eval == an independent hand forward on the b₃≠0
  mixed control at (3/2, −7/3); the UNFIXED routed rep differs from
  net_eval by EXACTLY b₃ = 7/13 (pinning the route_eval ban); agrees
  after fix_output_bias — PASS
h_sup_over_box glue — reproduces the imported engine's hsup_W on the W
  box; h_D == 0 on the separable control — PASS
B7 production writer — slice written via write_results_file, reloaded,
  launched=false + raw sentinel "269091/134217728" + exact strings
  intact — PASS

**Red/green demonstrations (the production-path battery law; scratch
script audits/scratch-l96/red-green-demos.py, 5/5 + 1 in-place):**

1. R1 writer (in-place break of the production file): removing
   `default=str` from write_results_file — FIRST ATTEMPT STAYED GREEN:
   a genuine battery VACUITY (all production records pre-serialize
   Fractions, so the net was invisible) — found by the red test itself
   and FIXED by routing a raw-Fraction sentinel through the production
   writer; the break then failed with exactly the exp-051 failure mode
   (`TypeError: Object of type Fraction is not JSON serializable`);
   restored → green.
2. R2 join: perturbed frozen final_mse (in-memory copy) →
   "B4: pwl3-a0-s0 ... byte-equal" FAILS.
3. R3 δ arithmetic: a ρ-bug delta_box variant (the same bug my first
   probe implementation had) → "B3(i): executor delta_D == hand value"
   FAILS.
4. R4 ground truth: a b₃-dropping net_eval wrapper (the route_eval
   defect mode) → "B2(i): the b3 shift rides only in the constant"
   FAILS.
5. R5 certificate engine: refine_certificate dropping one cell →
   COVERAGE GATE AssertionError (production certificate path).
6. R6 launch gate: `--launch` with LAUNCHED=False → exit 1 with the
   refusal message (green demonstration of the refusal).

**Production-path census-step probe (NOT a census run; 3-net slice
bump-a0-s0 / fold-a0-s1 / rnd-a0-s0):** caught one further production
bug first-hand (analyze_net_054 assumed the caller's rec pre-existed
with certificate/transfer/routing keys — KeyError on the census_net
path; fixed with setdefault) and verified the full census step:
C0/G classification, exact witnesses, transfer corollary fields, the
NOT-ANSWERABLE attrition gate firing on the short slice (machine key
NOT_ANSWERABLE_ATTRITION), secondaries assembled, and the G-3 count
contract matching EXACTLY (22 == 22) under the full run_census check
sequence. fold-a0-s1 production numbers: G, ν_H = 9922459/268435456,
witness H = −16053936397/6417285120 at (−72493/29070, 27969483796/127219463),
d* ≈ 0.00744 ≤ δ_D ≈ 0.1064.

### 5. Deviations / catches on the frozen prereg found first-hand (report-only)

1. **"Every trained net has b₃ ≠ 0" (§3.4 item 2 rationale) is FALSE as stated for
   the rationalized cohort objects: 34/36.** xor4-a0-s0 and xor4-a0-s2 have
   rat(b₃) = 0 (float b₃ = 6.229690660050111e-05 and 1.2461847748591352e-05
   respectively — nonzero floats below the 1/512 rat grid). The MANDATORY b₃ ≠ 0
   controls are unaffected (they are controls, not cohort claims); the
   fix_output_bias no-op branch covers exactly these two nets. Dated-layer note
   only; prereg NOT edited.
2. **§6 item 2's per-net "R.build → grid_check" cannot be read literally for all
   45 nets** (that is the superseded naive ~7.6 h design the freeze header itself
   flags; §5's own "≤ ~2 min all 45" cost line contradicts it). Registered
   executor reading (documented in the executor): fidelity face = λ92
   sufficient-simple detector per net (seconds) + probe-grid grid_check on every
   net whose lazy build runs (separable nets) + build+grid_check on every
   detector-flagged net (fold-a0-s1: 0 fails, first-hand) + full-box verdict
   delegated to the exp-042 landing per §6 item 2's own delegation clause.
3. **Cost-figure inconsistency inside the prereg (harmless):** the freeze header
   says "sec_convert totals 27,298 s" while §3.1 D-A and §5 say 27,260 s. First-hand
   sum: 27,259.9 s (27,298 appears to be the exp-042 README's variant of the same
   sum). Dated-layer note only.
4. **§4.3 item 1's "battery failure → MIXED" cannot co-occur with census output**
   under the exp-049 G3 house pattern (battery must pass BEFORE any census output;
   a failed battery aborts with no output to adjudicate). Executor implements the
   G3 abort; the MIXED (gate breach) branch covers VOID / CERT-INFEASIBLE / the
   §4.2 adjudication-time gates. Reading documented in the executor.
5. **§3.2/§3.4 wording "d* ≤ min(δ_D, 1/16)" as a join**: implemented as the two
   registered asserts (d* ≤ δ_D VOID-class; d* ≤ 1/16 attrition-class), which is
   what §2.3's own battery-face paragraph specifies.



### 6. Final report to orchestrator

(a) **Files created** (this lane only): `experiments/exp-054-h016-
trained-differential/run_exp054.py` (executor), `.../README.md`,
`.../results/results-e054-battery-slice.json` (battery artifact, marked),
`audits/lambda96-exp054-executor-writer.md` (this report),
`audits/scratch-l96/{probe-production-path,probe-transfer-and-screen,
probe-census-step,red-green-demos}.py`. NO frozen artifact touched
(prereg, exp-049, exp-024, all results JSONs read-only).

(b) **Battery results**: 30/30 PASS (incl. exp-049's 33-case §7.3
battery verbatim). Red/green: 6 demonstrations — the writer
default=str break initially exposed a genuine battery VACUITY (fixed
with the raw-Fraction sentinel; break then reproduces the exp-051
TypeError); join/δ/net_eval/certificate breaks all fail their targeted
cases; the launch refusal verified. One additional production bug
(census_net rec-key KeyError) caught by the census-step probe and
fixed before registration.

(c) **Seconds-scale probe findings** (exact numbers in §2/§4 above):
reproducibility joins byte-equal (4 trained + 1 random nets probed);
certificate 0.10–0.49 s/net incl. fold-a1-s1 (M≈312); d* ≈ 0.2 s/net;
detector screen 45 nets in 0.6 s → exactly {fold-a0-s1} (CONFIRMS
c4cfc6b; build+grid_check 0 fails); δ_D hand values matched exactly;
D-B datum re-verified on results-e049.json (0/28 strict rect wins,
3 ties; spectrum 484/5); sec_convert sum 27,259.9 s; 8 W=0 lazy-build
actuals 3.66 s; cohort n_cells 4–26; byte-accounting observation:
C0 net bump-a0-s0 bytes_sep 177 vs bytes_region 57 (ratio 59/19) —
NOT "trivially favorable" (huge-M endpoints inflate the add2d
encoding); recorded as a descriptive datum.

(d) **First-hand catches on the prereg** (dated-layer notes, §5 above;
prereg NOT edited): (1) b₃ ≠ 0 claim is 34/36 on the rationalized
cohort (xor4-a0-s0/xor4-a0-s2 → 0); (2) §6 item 2's per-net R.build
reading is the superseded 7.6 h design — registered detector-gated
reading implemented + documented; (3) 27,298 s vs 27,260 s cost-figure
inconsistency in the freeze header; (4) "battery failure → MIXED"
superseded by the G3 abort; (5) the C0 byte-accounting expectation.

(e) **LAUNCHED = False confirmed**: `--launch` refuses with exit 1 and
the registered message; the flag flip is the orchestrator's one-line
act, then `--launch`.

NOTE for the orchestrator: commit a3c5169 (the premise-recheck lane)
swept this lane's mid-flight files into its own commit — including a
transient red-test state of the writer (`default=str` removed). The
λ96 registration commit below supersedes with the final state.
Second hand: the STAGED λ97 launch prompt (audits/lambda97-launch-
prompt-STAGED.md) is the orchestrator's to fire at launch.

