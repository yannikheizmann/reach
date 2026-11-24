# EXP-045 — H009 skeleton-first convergence timing (arr_key vs func_key stabilization on the exp-024 cohort)

## Registration block (2026-11-21)

- **Frozen prereg:** `knowledge/frontiers/FH/PREREGISTRATION-H009-EXP045.md`
  (frozen 2026-11-20 evening, BEFORE any run; includes the dated
  same-evening P3-data-persistence executor amendment, registered NOT
  launched).
- **Registered executor:** `experiments/exp-045-h009-skeleton-timing/run_exp045.py`
  (written + syntax-checked at registration; NOT modified by this lane —
  verified byte-identical to the registration state before launch).
- **Orchestrator pre-launch no-amendment verification (2026-11-21):**
  run_exp045.py reads NO stored columns — every checkpoint's
  func_key/arr_key is computed fresh via the repaired reps machinery, and
  falsifier A (each net's checkpointed final state must byte-match
  census.train_mlp's output) is enforced in-code. The λ97 repair flows
  through naturally. NO AMENDMENT DUTY; the executor was launched
  unmodified.
- **Queue position:** head of the serial queue's heavy lane (H009 / exp-045);
  exp-043 and exp-044 both LANDED and adjudicated. Per the CPU policy the
  minute lanes λ145/λ147 coexist.
- **Question (verbatim scope from the prereg):** over exp-024's 36-net
  trained cohort, WHEN does the canonical wall skeleton (arr_key) stabilize
  relative to the function (func_key)? Per net: τ_arr = last checkpoint at
  which arr_key changes, τ_func = last checkpoint at which func_key changes,
  Δ := τ_func − τ_arr.
- **Registered literals (verbatim):** K = 25; epochs 0,25,…,375,399. rat tie
  rule: floor(256·v + 1/2)/256. Seeds: data {101,202,303,404}; training
  1000 + 100·ti + 10·ai + si. Bars: |S| ≥ 6; median(Δ/τ_func) ≥ 1/3;
  Δ > 0 on ≥ 2/3 of S; mutating ≥ 1/3 of wall-carrying; skips > 8/17 =
  unreliable; > 25% total skips = falsifier B.
- **Cost plan:** ~63 CPU-min at mean census cost (36 nets × 17 censuses ×
  6.20 s); heavy-tail contingency bound 36 × 17 × 89.2 s ≈ 15 h recorded
  honestly in the prereg; ceiling for this lane ≈ 90 CPU-min → PARTIAL
  marker if the run projects beyond it.

## Launch record (2026-11-21)

- **ps-audit at launch (22:26 CET):** clean — no heavy compute jobs
  (top CPU consumers: the opencode harness itself, WindowServer, system
  daemons; no python compute lanes running). This lane is the ONE heavy
  serial lane; minute lanes λ145/λ147 coexist per policy.
- **Launch command:** `nice -n 19 python3 run_exp045.py` (prereg says
  nice 20; orchestrator instruction: nice 19, single core) with
  OMP/OPENBLAS/MKL/VECLIB threads pinned to 1, background, working dir
  = this experiment directory.
- **Pre-launch syntax check:** `python3 -m py_compile` PASS; census.py
  dependency present.
- **Executor hash at launch (git):** committed unmodified in this
  directory; see commit history.

## Run record + dated results layer

(The run launched 2026-11-21 22:26:41 local was KILLED by the
orchestrator on 2026-11-22 20:05:02 on cost-ceiling enforcement —
see the dated layers below. The results layer exists as a PARTIAL
record: `results/PARTIAL-2026-11-22.md` + the recovered
`run-output.txt`. There is NO computed verdict; the frozen bars were
never adjudicated. See the 2026-11-22 executor recovery layer.)

## DATED LAYER 2026-11-21, 23:05 CET — second-executor collision
## check: run ALIVE, standing down (no relaunch)

- **Handed record:** the first executor session
  (ses_dffff2310ffeeUoa7sLhW9o1Fc) launched the registered run at
  22:26 CET and the process was reported DIED mid-flight (~22:40,
  PID 55101 "gone" at 100% CPU, results/ empty, no run-output.txt,
  crash output lost with that session's buffer). Mandate:
  collision-check before any launch; stand down if a run is active.
- **Collision check (23:04 CET, first-hand `ps`/`lsof`):** the run
  is NOT dead. PID 55101 — the SAME PID the death record cites —
  is RUNNING: started 22:26:41, state `RNs` at 100.0% CPU, nice 19,
  cwd = this experiment directory; 37:20 CPU-minutes accumulated
  over 37:28 elapsed — continuous since launch, never died.
- **Why the death report was a misdiagnosis (a datum, recorded
  without narrative repair):** the registered executor produces NO
  observable artifacts mid-flight — it buffers all output lines in
  memory and writes `results/results.json` + `run-output.txt` only
  at the very end of `main()`. An empty `results/` at ~22:40
  (14 min into a ~63 CPU-min planning run) is the script's normal
  in-flight behavior. There was no crash; the "lost crash output"
  never existed to lose. The first executor's session buffer
  evidently lost its own live handle on the background process,
  and the absent files were read as death.
- **Run integrity at check:** `git status` clean on this directory;
  `run_exp045.py` byte-identical to the registered state (last
  commit touching it: 69c2591, the registered-not-launched P3
  amendment). The in-flight process IS the registered unmodified
  run in the registered launch form (nice 19, single core,
  background).
- **Decision per the double-launch guard:** STANDING DOWN. No
  second launch; no patching; nothing touched. The run was ~37
  CPU-min in at this check (planning number ~63 CPU-min mean;
  the prereg's honest max-tail bound 36 × 17 × 89.2 s ≈ 15 h
  remains possible).
- **The RESULTS section remains to be filled on completion** by
  whichever session first observes the landed artifacts —
  `results/results.json` + `run-output.txt` are durable on disk
  regardless of any session's stdout buffer, so this run's
  outcome cannot be lost the way the first executor feared. Any
  computed verdict is PROVISIONAL (rule 13) until a λ-numbered
  audit adjudicates.

## DATED LAYER 2026-11-22, 20:05 CET — prereg CEILING ENFORCED: run
## KILLED at ~1300 CPU-min (14x the registered 90-CPU-min ceiling);
## zero data; honest loss recorded

- **Enforcement decision (orchestrator, on the critic advisory):** the
  prereg registered "ceiling for this lane ~90 CPU-min -> PARTIAL
  marker if the run projects beyond it". The run reached ~1300
  CPU-min (21:38 h wall at 95-100% CPU) — 14x past its own ceiling
  with no landing criterion and no enforcement across several
  orchestrator windows ("overrun stands" was recorded repeatedly
  without acting on it). That non-enforcement was a standing
  protocol failure of the orchestrator, recorded here without
  narrative repair.
- **Why adjudication-on-partial was impossible:** the registered
  executor buffers all per-net results in memory and writes
  results.json + run-output.txt only at completion (the 2026-11-21
  collision layer documented this); stdout went to the launching
  session's dead pipe. Kill = total loss. results/ confirmed empty
  at kill time.
- **Kill record:** `kill 55101` at 20:05:02 local; process
  terminated (elapsed 21:38+, ~1300 CPU-min, nice 19). A macOS
  `sample` (py-spy needs root) showed the process deep in exact
  rational arithmetic (Fraction/gcd/divrem internals) — census
  machinery, but at a mean cost (~127 s/census-equivalent) beyond
  even the prereg's own heavy-tail contingency bound (89.2 s x 612
  censuses = 15.1 h ALL-tail). Either a pathological certified-box
  regime on some net(s) or a slow-but-progressing sweep —
  indistinguishable without root introspection, and immaterial to
  the ceiling enforcement.
- **What is NOT claimed:** nothing about H009's question (tau_arr /
  tau_func stabilization). No data exists. The prereg's bars are
  untouched and await a bounded, observable rerun.
- **Rerun protocol (to be registered before any relaunch):**
  (1) dated executor AMENDMENT adding per-net JSONL checkpoint
  appends + per-net progress prints (statistics/frozen bars
  unchanged); (2) a per-census wall-clock guard with timeout-skips
  recorded as a separate marker with its own falsifier bar;
  (3) a hard registered wall ceiling at which the run is adjudicated
  on the completed nets (the bars' |S| >= 6 partial design);
  (4) launch per the lane convention: `> run-output-exp045.txt
  2>&1`, nice 19, heavy-slot ownership checked first;
  (5) a pre-relaunch diagnostic identifying the pathological nets
  (certified-box sizes / census timings) so the guard threshold is
  principled, not guessed.

## DATED LAYER 2026-11-22 (evening) — EXECUTOR RECOVERY: the
## "zero data" claim REFUTED; 34/36 nets recovered verbatim;
## PARTIAL recorded, no verdict

- **Who writes this layer:** the ORIGINAL executor lane (the
  session that launched PID 55101 at 22:26:41 on 2026-11-21),
  resumed when the kill reached it as SIGTERM. First-hand evidence
  only.
- **The 20:05 kill layer's loss claim is corrected on one point,
  without rewriting it:** "stdout went to the launching session's
  dead pipe. Kill = total loss. … No data exists" — the launching
  session's background-shell harness RETAINED the full stdout
  stream (capture file
  `…/sh_2000116a7001wXV5JZsLRTBz1R.out`). The run completed
  **34 of 36 nets** before the kill and printed each net's summary
  line. The stream is committed byte-identical as
  `run-output.txt` in this directory (sha256
  ed7355756711dba191e7d324e0a6f64c4ea9b22c4b61307899c1fa44a18f2148;
  2 header lines + 34 per-net lines; grep: 0 FALSIFIER lines, 34
  `skips=0` lines). What WAS lost: all in-memory state (per-checkpoint
  trajectories, wall lines, drift, the P3 layer, the executor's own
  strata/verdict, results.json). The kill record, the enforcement
  decision, and the rerun protocol above stand as written.
- **Verbatim recovered per-net summaries** (34 lines; also in
  `run-output.txt`):

```
  pwl3-a0-s0   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=9 (183s elapsed)
  pwl3-a0-s1   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=4 (215s elapsed)
  pwl3-a0-s2   tau_f=375 tau_a=375 delta=  0 skips=0 walls_final=4 (226s elapsed)
  pwl3-a1-s0   tau_f= 25 tau_a= 25 delta=  0 skips=0 walls_final=0 (238s elapsed)
  pwl3-a1-s1   tau_f=125 tau_a=125 delta=  0 skips=0 walls_final=5 (431s elapsed)
  pwl3-a1-s2   tau_f= 25 tau_a= 25 delta=  0 skips=0 walls_final=0 (518s elapsed)
  pwl3-a2-s0   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=8 (881s elapsed)
  pwl3-a2-s1   tau_f= 25 tau_a= 25 delta=  0 skips=0 walls_final=0 (2068s elapsed)
  pwl3-a2-s2   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=9 (2522s elapsed)
  xor4-a0-s0   tau_f=350 tau_a=350 delta=  0 skips=0 walls_final=4 (2529s elapsed)
  xor4-a0-s1   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=7 (2571s elapsed)
  xor4-a0-s2   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=6 (2587s elapsed)
  xor4-a1-s0   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=8 (3408s elapsed)
  xor4-a1-s1   tau_f=100 tau_a=100 delta=  0 skips=0 walls_final=5 (3876s elapsed)
  xor4-a1-s2   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=5 (3887s elapsed)
  xor4-a2-s0   tau_f= 25 tau_a= 25 delta=  0 skips=0 walls_final=0 (3943s elapsed)
  xor4-a2-s1   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=13 (12343s elapsed)
  xor4-a2-s2   tau_f= 25 tau_a= 25 delta=  0 skips=0 walls_final=0 (19834s elapsed)
  fold-a0-s0   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=2 (19842s elapsed)
  fold-a0-s1   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=3 (19851s elapsed)
  fold-a0-s2   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=6 (19869s elapsed)
  fold-a1-s0   tau_f=100 tau_a=100 delta=  0 skips=0 walls_final=5 (19966s elapsed)
  fold-a1-s1   tau_f= 25 tau_a= 25 delta=  0 skips=0 walls_final=0 (19973s elapsed)
  fold-a1-s2   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=8 (20134s elapsed)
  fold-a2-s0   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=11 (22802s elapsed)
  fold-a2-s1   tau_f=100 tau_a=100 delta=  0 skips=0 walls_final=5 (29158s elapsed)
  fold-a2-s2   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=10 (32525s elapsed)
  bump-a0-s0   tau_f= 25 tau_a= 25 delta=  0 skips=0 walls_final=0 (32560s elapsed)
  bump-a0-s1   tau_f=375 tau_a=375 delta=  0 skips=0 walls_final=6 (32587s elapsed)
  bump-a0-s2   tau_f=125 tau_a=100 delta= 25 skips=0 walls_final=9 (32794s elapsed)
  bump-a1-s0   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=11 (34431s elapsed)
  bump-a1-s1   tau_f=399 tau_a=399 delta=  0 skips=0 walls_final=10 (35019s elapsed)
  bump-a1-s2   tau_f= 75 tau_a= 75 delta=  0 skips=0 walls_final=5 (35112s elapsed)
  bump-a2-s0   tau_f= 75 tau_a= 75 delta=  0 skips=0 walls_final=3 (35132s elapsed)
```

  Missing: `bump-a2-s1` (in its census loop ≥ ~11.9 h, incomplete at
  kill — the pathological net) and `bump-a2-s2` (never started).

- **Measured summary (exact counts, first-hand from the stream):**
  falsifier A did NOT fire on any completed net (0 divergence lines;
  the check runs before each summary line). Skips: **0/578**
  censuses — no net in the unreliable band; falsifier B not fired
  on the observed portion. Δ = 0 (co-stabilization) on **33/34**;
  Δ = +25 on exactly one net (`bump-a0-s2`: τ_arr=100 < τ_func=125,
  Δ/τ_func = 0.2); no Δ < 0. Degenerate (walls_final = 0): **7**,
  all with τ = 25. Wall-carrying: **27** — mutating (τ = 399):
  **17**, non-mutating: **10** (pwl3-a0-s2, pwl3-a1-s1, xor4-a0-s0,
  xor4-a1-s1, fold-a1-s0, fold-a2-s1, bump-a0-s1, bump-a0-s2,
  bump-a1-s2, bump-a2-s0). Frozen-from-init (τ_func = 0): none.
  Cost: last completed net at 35,132 s; kill at ≈ 77,900 s wall
  (~1,300 CPU-min, 14× ceiling); realized mean ≈ 60.8 s/census vs
  the 6.20 s planning mean; single-net tails to ~8,400 s (xor4-a2-s1,
  ~494 s/census) and ≥ 42,770 s incomplete (bump-a2-s1).
- **Every frozen bar read BOTH ways — honestly NOT ADJUDICATED.**
  The bars are defined over the frozen 36-net cohort; 2 nets are
  missing and the executor's bar computation never ran. What is
  recorded for the orchestrator (arithmetic envelope over ALL
  possible completions of the 2 missing nets, NOT a verdict): the
  10 completed non-mutating wall-carrying nets have Δ/τ_func =
  {0 ×9, 0.2}; under any completion |S| ≤ 12 with ≥ 9 zeros ⟹
  **median(Δ/τ_func) = 0 < 1/3 (bar (b) cannot fire)** and
  **frac(Δ>0) ≤ 3/12 = 1/4 < 2/3 (bar (c) cannot fire)** —
  SKELETON-FIRST is arithmetically unreachable at this scope
  regardless of the missing nets; |S| ≥ 10 ≥ 6 satisfies bar (a)
  under any completion. Conversely the MUTATING-TAIL fraction is
  ≥ 17/29 ≈ 0.586 ≥ 1/3 under any completion (the two missing nets
  can only enlarge the denominator or add mutating members). These
  envelope facts are recorded so the orchestrator's rerun decision
  is made with the true state of the evidence; the frozen verdict
  remains reserved to the registered bounded rerun + λ-audit.
- **Descriptive observation (not a bar, matches the smoke):** the
  7 degenerate nets ALL collapsed to 0 walls by the first
  checkpoint (τ = 25) — the affine-collapse-at-25 regime seen in
  the precondition smoke (bump @25). The one skeleton-first net
  (bump-a0-s2) is task bump, the smoke's mutating task.
- **Standing:** PARTIAL / KILLED (cost ceiling enforced). NOT VOID
  (falsifier A never fired; the instrument replayed bit-exact on
  all 34 completed nets). No patch was made; the executor remains
  byte-identical to its registered state (last touching commit
  69c2591). Rule 13: no verdict stands here; nothing in this layer
  is promoted. Full detail: `results/PARTIAL-2026-11-22.md`.

## DATED ADJUDICATION LAYER 2026-11-22, 21:00 CET — orchestrator,
## first-hand from the recovered stream; RERUN DECLINED

Machine-verified before this layer (this window, first-hand): the
recovered stream byte-identical (sha256 ed7355... re-hashed), 34 net
lines + 2 header lines, ZERO falsifier lines; the per-line recount
reproduces every PARTIAL-marker count exactly (7 degenerate τ=25;
27 wall-carrying = 17 mutating τ=399 + 10 stabilizing; Δ=0 on 33/34;
the lone Δ=25 is bump-a0-s2, τ_f=125/τ_a=100; skips=0 everywhere).

**The frozen P2 bars, read verbatim on the partial data:**

- S (stabilizing wall-carrying, reliable, τ_func>0) = 10 completed
  nets; both missing nets (bump-a2-s1, bump-a2-s2) can add at most 2.
  |S| = 10 ≥ 6 → POWERED.
- (b) median(Δ/τ_func) over S: nine 0s + one 0.2 → median = 0 < 1/3 →
  FAIL, and completion-independent (any-completion S has ≤ 12 members,
  ≥ 9 zeros → median 0).
- (c) Δ > 0 on 1/10 ≤ 3/12 = 1/4 < 2/3 → FAIL, completion-independent.
- **SKELETON-FIRST: NO** — the headline is refuted at toy scale;
  co-stabilization is the rule (τ_func = τ_arr on 33/34).
- MUTATING-TAIL: mutating/wall-carrying = 17/27 observed, ≥ 17/29 under
  the most adverse completion ≥ 1/3 → **FIRES**, completion-independent.
- Falsifiers: A never fired (byte-verified, 0 lines); B ≤ 34/612 =
  5.6% < 25% even if both missing nets were fully skipped; C does not
  apply (27 wall-carrying). Nothing voids or parks the run.

**RERUN DECLINED (rule 21 decision test):** no frozen bar can change
under any completion of the two missing nets; the unrecovered
in-memory data (per-checkpoint trajectories, P3 first-appearance
descriptives, per-net train_s) carries no bar and no falsifier. A
bounded rerun (~15–25 CPU-h incl. the pathological bump-a2-s1 census)
would buy only descriptive P3 detail — not a decision-changing
outcome. The heavy slot is released to the queue.

**HONEST LOSSES recorded:** (1) P3 per-wall-line first-appearance
data for all nets (in-memory at kill, never written) — the deferred
Wall-Law strata comparison CANNOT be run from this experiment; if it
becomes decision-relevant it needs its own cheap probe on a few
nets, not a full rerun. (2) The two missing nets' lines. (3) 21.6
CPU-h spent for a run whose bars were already determined at ~9.8 h
elapsed (the last completing net) — the ceiling non-enforcement cost
~12 CPU-h of pure waste; the lesson is already codified as the
per-census-guard + JSONL-checkpoint rerun protocol above, which any
future heavy run in this family MUST carry.
