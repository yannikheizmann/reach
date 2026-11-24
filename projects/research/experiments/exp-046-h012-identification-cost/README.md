# EXP-046 — H012 identification-cost census (registered, NOT yet launched)

Frozen prereg: `knowledge/frontiers/FH/PREREGISTRATION-H012-EXP046.md`
(commit 87c19e7 — design, cohorts, bars B1/B2, falsifiers, cost
accounting §8, honest-completion clause §9). Registered executor:
`run_exp046.py` (sha256
b0751d4ba9cff8884fd91d99e1cdc04498921be9428b695d975ee2785ed08ddc,
verified byte-identical to registration before launch; NO amendment
to the computation — this layer registers the LAUNCH PROTOCOL only,
per the mandatory observable-restart rule adopted after exp-045).

## DATED LAUNCH PROTOCOL 2026-11-22 (registered BEFORE any launch)

1. **File-redirect launch (mandatory):**
   `cd experiments/exp-046-h012-identification-cost && nice -n 19
   python3 run_exp046.py > run-output-exp046.txt 2>&1`.
   The executor's per-net flush=True progress prints (its lines
   559–583) are the partial-data recovery mechanism — the exp-045
   precedent: the harness file redirect is what survives a kill.
   NEVER launch this lane piped to a tail/tee consumer.
2. **Hard wall-clock ceiling: 4 h from launch.** The prereg §8
   estimate (30–60 min) predates the exp-045 reality check — the
   trained-arm census costs measured ~60.8 s/census MEAN there vs
   the 6.2 s planning mean (10×), and exp-045's own ~15 h all-tail
   contingency was exceeded 14×. At the 4 h ceiling: kill, then
   (a) adjudicate on partial data ONLY where a frozen bar is
   completion-independent (envelope argument recorded first-hand);
   (b) otherwise PARK honestly — no verdict, no silent patch, the
   re-registration owes the pathology diagnosis first (per-net
   timings identify the slow stage).
3. **Collision check before launch:** no other heavy-slot process
   alive (`ps` + the queue log); the H035 audit run (minutes-class,
   nice 19) must have LANDED first — one heavy at a time.
4. **On landing:** the frozen §6/§9 protocol (bars both ways,
   EXACT-rate table, rule-13 provisional → adjudication), lean.
