# exp-042 — the H008 pocket-tilt census (REGISTERED, NOT LAUNCHED)

Binding spec (frozen before any run, 2026-11-20):
`knowledge/frontiers/FH/PREREGISTRATION-H008-EXP042.md`.

Hypothesis record: `hypotheses/H008-representation-bias-pocket-tilt.md`
(seeded, anchor-developed, preregged 2026-11-20; Mingard et al.
2006.15191 read first-hand; Kahlert–Chua consistent variation =
the instrument's mathematical basis, verified first-hand via the
H006 dated verdict).

Executor: `run_exp042.py` (written + syntax-checked at
registration; implements the prereg's frozen conventions
verbatim — box (−2,2)², sliver rule 1/64, side offset
1/(512·(|a|+|b|)), one exact midpoint sample per open subsegment,
wall classes DEAD/CK-const/SHEAF, run merging, prereg strata,
BAR-1/2/3 + falsifiers A/B/C evaluation). Populations replayed
deterministically per exp-024's census.py (trained: 36 nets,
seed rule 1000+100·ti+10·ai+si; control: 9 nets, 7000+10·ai+si;
drift gate ≤ 1/16). Precondition smoke verified bit-exact
reproduction of results-run3.json (see the prereg's Preconditions).

Launch condition (user CPU policy): serial-queue TAIL only, after
the frozen post-queue order (λ77 → FG-P1b → λ78 → λ79 → FG-P2)
drains. Results land in `results/exp042-results.json` + a dated
README layer; any FINDING-level claim requires the second hand.

## LAUNCH REVIEW (orchestrator, 2026-11-21) — GO

First-hand precondition smoke reproduced: fold-a0-s0 = mse
0.020391856687752383, W 2, P 4, drift_f 0.014243287861711362,
stratum structural-in-pocket — BIT-EXACT vs results-run3.json;
bump-a0-s0 = mse 0.03043430593998695, W 0, P 1, drift_f
0.0019444654303041875, stratum collapsed — BIT-EXACT vs
results-run3.json (the authoritative JSON value).

**Erratum (dated 2026-11-21, per §27 rule 8 — the frozen prereg
text is NOT retro-edited):** PREREGISTRATION-H008-EXP042.md's
Preconditions line transcribes bump-a0-s0's final_mse as
0.030434305939986954 (a spurious trailing digit); the machine
artifact results-run3.json — the cited authority — holds
0.03043430593998695, which the smoke reproduces bit-exactly.
No other value in the Preconditions table deviates.

Cost projection from the prereg: 0.9 s training (36 nets × 0.03 s) +
census minutes (O(W²) corner passes on W=15/17 nets). Launch
condition satisfied: the serial slot is free (exp-041's run
drained; λ90's second-hand census is minutes-scale auditor
compute, ≤2-concurrent policy respected).

LAUNCH DECISION: GO — the full run (36 trained + 9 random) launches
at nice 19, stdout to run-output.txt, results to results/
exp042-results.json. Second hand fires on landing per §28.

## COST-ACCOUNTING CORRECTION + λ92 RIDER DISCHARGED (dated layer,
## 2026-11-21, while the run is in flight)

**Cost defect (honest record):** the prereg's cost section
estimated "total run: minutes". That estimate is wrong by ~50×:
exp-024's OWN records (results-run3.json, the prereg's precondition
source) show `sec_convert` (the reps.build cost) totaling
**27,298 s ≈ 7.6 h** on this cohort — rnd-a2-s2 (W=17) alone
14,659 s, rnd-a2-s0 (W=16) 6,902 s, bump-a2-s1 (W=15) 4,046 s.
The census pass (sec_census ≈ 38 s total) is negligible against
the builds. The registered run will therefore take ~8 h, not
minutes. The prereg's own clause "exact wall-clock recorded at run
time" keeps the record honest; the estimate error is recorded here,
not retro-edited. (Same finding independently registered by λ95's
exp-054 cost correction.)

**λ92 rider — DISCHARGED for this cohort, in advance of landing:**
exp-042's census rides the λ92-adjudicated defective reps.build. The
naive fidelity check (rebuild all 45 + certified-box grids) would
cost another ~7.6 h; replaced by the detector-first screen
(audits/scratch-exp042-landing/detector-screen-45.py, the
generalized λ92 coincidence detectors, seconds-scale): 44/45 nets
have NO coincidence configuration (certified correct by the λ92
§2.5 sufficient-simple condition); fold-a0-s1 was flagged (two A!=B
regime-B classes, λ = 1/70 and −272/223) and verified EXACTLY
clean first-hand — both class lines are coincident-rescued (their
line_norms match existing walls exactly) and the step-1/2 grid on
its certified box (M = 219.852) returned 0 fails. **All 45 nets'
region machinery is correct; the strata in the landing will be
trustworthy.** Corollary: exp-054's full-box sweep delegation (per
its draft prereg) inherits this certificate for the same cohort.

## COST-FIGURE ERRATUM (dated layer, 2026-11-21 late — orchestrator's own)

The cost layer above says "sec_convert records total 27,298 s". That
figure is sec_convert (27,259.9 s) + sec_census (~38 s). The correct
attribution: **reps.build (sec_convert) ≈ 27,260 s ≈ 7.6 h**; the
~50× estimate error and the ~8 h run ETA stand unchanged. (Caught by
λ96's first-hand sum during the exp-054 executor review; verified
first-hand.)
