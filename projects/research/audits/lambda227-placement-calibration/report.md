# λ227 (unit 243) — W18-A THE ONE-SEED PLACEMENT CALIBRATION — report

**[Composed by the lane executor, clock-read 2026-11-22, "Sun Nov 22 09:59:02 CET 2026" read verbatim at compose (the timestamp-erratum binding rule). The lane fired per the wave-18 register §A GOVERNED BY DATED AMENDMENT 1 (audits/lambda226-wave18-register/report.md — the KILL-1 restructured §A: a FULL REGISTRATION, BOTH LEGS DECIDED BY THE FROZEN RECORD, the λ212/λ219 idiom extended to the whole surface, STATED ON THE SURFACE never hidden; the superseded §A draft's "live compute" robustness leg NEVER fired, carried provenance-only at the skeleton §0a). ALL REGISTERED OUTPUT PROVISIONAL §28 — the orchestrator adjudicates at the machine records.]**

## §1. The close chain (complete, no silent exit)

Skeleton 12beaed (write-first, committed + PUSHED before any implementation; the frozen surface text VERBATIM + the plan + both pre-declared decided outcomes + the machinery sha + the ceiling) → the pre-freeze probe + the pre-registration smoke (bring-up compute, system temp only, never registered, never committed — see §4) → the registered run 06b5a6a (results-l227.json + l227-cost.json + the executor) → the machine wrapper (FIRST invocation PASS) → THIS dated results layer → the STATE tail → the ONE dated CRITIC-PROTOCOL amendment. Push after every commit.

## §2. THE REGISTERED OUTCOMES (both legs, decided by the frozen record, re-derived/recomputed from THIS lane's own run — never from prose)

**THE A6 PRE-CHECK — THE ORBIT-MULTISET REPRODUCTION: BYTE-EXACT BOTH WAYS.** The fresh orbit-census implementation (exact Fractions from the λ204 stored grids, never imported) reproduces results-l223.json `part1.orbit_census.hit_nets` for BOTH hit nets — fold-a0-s0: orbit_size_multiset [3,3,3], three orbits, weighted_total 9; xor4-a0-s1: [6], ONE orbit, weighted_total 6 — byte-equal BOTH by canonical-JSON serialization sha AND deep parsed equality, plus the cohort-wide orbit-size tally {3-orbits: 3, 6-orbits: 1} over all 24 nets (each net's weighted_total cross-checked against its observed T3). NO KILL.

**THE PRIMARY LEG — (B) PLACEMENT-CHANCE (decided; re-derived from the reproduction):**
- fold-a0 (3 orbits over the family's full 3-seed set): **p_fold = 3·(1/3)³ = 3/27 = 1/9** (exact; ≈ 0.1111) — ≥ 1/20 by 2.22×.
- xor4-a0 (1 orbit): **p_xor4 = 3·(1/3)¹ = 1** — single-orbit vacuity: a 1-orbit family NECESSARILY concentrates — zero concentration evidence.
- Every p_F ≥ 1/20 (the vacuous case included) → **the bar (B) fires: "the one-seed concentration is NOT placement-surprising at orbit granularity: the xor4-side pattern is single-orbit vacuity (a 1-orbit family necessarily concentrates — zero concentration evidence); the fold-side placement is chance-level at this sample; LEG-1's surviving surprise deflates to placement chance."** Registered VERBATIM in the machine record. The orbit as the exchangeable unit, defended VERBATIM: "the registered S3 lemma makes the orbit the closed arithmetic unit — the orderings within an orbit are mechanically co-determined; an ordered-triple granularity would overstate independence by construction." The counterfactual branch (A) CALIBRATED-SURPRISING unattainable under the frozen record, kept per the both-way formality; it did not fire.

**THE ORDERED-TRIPLE READING — REPORT-ONLY context (never the rule, the λ220 lattice-baseline idiom):** at ordered-tuple granularity (fold 9 tuples, xor4 6 tuples as independent exchangeable units) the readings would be 3·(1/3)⁹ = 1/6561 and 3·(1/3)⁶ = 1/243, both < 1/20 — exactly the overstates-independence artifact the orbit-unit defense excludes by construction; registered as context only.

**THE ROBUSTNESS LEG — ROBUST-AGREE (decided; recomputed EXACTLY from the λ223 registered rates, Fractions):**
- fold-a0 (rates 569/10000, 558/10000, 722/10000; the terms shown in-record): **q_fold = 40740947333/250000000000** (exact; ≈ 0.162964) — ≥ 1/20 by 3.26×.
- xor4-a0 (rates 995/10000, 623/10000, 1468/10000): **q_xor4 = 12571389677/50000000000** (exact; ≈ 0.251428) — ≥ 1/20 by 5.03×.
- Both q_F ≥ 1/20 → **"the exchangeability reading is robust: the grid-null concentration rate agrees the pattern is not seed-rare."** Registered VERBATIM. The counterfactual branch ROBUST-DIVERGE unattainable under the frozen record, kept per the both-way formality; it did not fire. The primary verdict never overridden by the leg.

**THE REPRODUCTION CHECK — the FULL 24-net canonical protocol (never a sub-run):** the pinned λ216 machinery (sha cf54003a… asserted at freeze AND at load), ONE shared LCG (seed 20261122), the λ204 record's own canonical order, W2-then-w3 per net, denominators ascending, draws 1..10,000 sequential — my per-net summaries byte-equal against results-l223.json `part2.per_net_conditional` on ALL fourteen fields × 24 nets (0 divergences) AND against results-l216.json `leg2.per_net` on the λ223 gate fields (0 divergences); the q_F recomputed from the re-run's OWN rates identical to the q_F from the stored rates (asserted, never assumed). **RATES BYTE-EQUAL both records — NO KILL.**

**THE CLOSURE NOTE (binding, registered VERBATIM):** "on this surface's landing, the one-seed-law agenda's PLACEMENT layer closes; the remaining layer (the precondition-seed-residual question — why only one seed per family carries the arithmetic preconditions) stays gated on training-dynamics surfaces (exp-045-adjacent), never a census."

## §3. THE MACHINE WRAPPER — VERDICT: PASS, FIRST invocation (declared never silent)

l227-wrapper.json: snapshot shas (results-l227.json b4d273b9290d2b1e3f2152412345180ba5e393318460bdca4540bd2bb034f2db, l227-cost.json b568d319d3ca0a231c585d00af7adb5d08161de26771b8f6708ea7da2b289420) → the UNMODIFIED executor re-run in the ISOLATED system-temp sandbox (mkdtemp under the pre-approved /private/var/folders/…/T/opencode) with the rerun subprocess SINGLE-niced (the wrapper parent itself NOT niced — never double-niced, the macOS EPERM class, the λ223 lesson applied at design time) → results-l227.json BYTE-IDENTICAL both invocations (0 diverging keys — the timing-free schema's byte-exact clause held as designed) → l227-cost.json structurally identical, divergences EXACTLY the declared complete measurement-class timing keys {process_cpu_s, wall_time_s, utc, maxrss_kb, niceness} (0 non-timing diffs) → the registered records re-hashed BYTE-UNCHANGED → the rerun's 5.1-CPU-s-class cost ISOLATED in the sandbox's own ledger, never merged; the sandbox removed after the comparison — nothing untracked added to the repo. The λ194 first-invocation branch never fired.

## §4. COST HONEST + RUN HISTORY

The registered run: **5.122691 CPU-s = 4.27% of the ≤ 2 CPU-min (120 CPU-s) ceiling**, ONE process, nice 19 (niceness 19 read in the ledger), full 24/24 scope, no breach, no descope, no scope label. Bring-up charged honestly, never registered, never deleted: the pre-freeze probe (~5.8 CPU-s, system temp — the λ215 freeze-probe idiom; it verified the reproduction route byte-matches BEFORE the skeleton froze) + the pre-registration smoke227 battery (0.0012 CPU-s, ALL GREEN 8/8: the two negative controls RED, the two known answers, the bar comparator red/green, the production census loop END-TO-END at D=400, the production write path END-TO-END read-back, the decided-values reproduction) + one py_compile-class check. Run history clean: the registered run was the FIRST invocation of the frozen executor against the registered record (the probe and the smoke ran the same production paths before it, per the battery law).

## §5. SURPRISES RECORDED NEVER SILENT

1. **The null-surprise**: no KILL, no wrapper FAIL, no push race — the machinery worked as designed (recorded, never assumed).
2. **The concurrent W18-B interleave**: W18-B CARRIER-COUNT SIGNIFICANCE (λ228/244) FIRED mid-window — its write-first skeleton d7ea3de landed on the wall immediately after this lane's own skeleton 12beaed; its files were NEVER OPENED by this lane at any point (status via git log + the ledger tail only, its outcome never depended on, never screened against as if free). Its close amendment, if it lands before this lane's, is handled by the skeleton §7 frozen branches and recorded as a dated interleave note.
3. **The vacuity asymmetry registered as headline context**: the two families' p_F live on OPPOSITE sides of the concentration question's meaningfulness — xor4's p = 1 is a structural vacuity (one orbit cannot fail to concentrate), fold's p = 1/9 is a genuine but chance-level placement probability; LEG-1's deflation rests on BOTH, never on the vacuous case alone (the bar's own wording carries this).

## §6. RIDERS (carried on every restatement)

Per-family statistics only (the POOLING BAN — never across families); λ187 AT THIS SAMPLE (the frozen 24-net cohort and its sibling-seed structure — never a corpus-general claim); ARITHMETIC-vs-ACTIVITY (the exchangeability null is arithmetic-layer; never an activity-layer claim); the closed λ204/λ216/λ223 substrates READ-ONLY (sha-asserted at load, never written, never staged); the C1-limit rider DISCHARGED by this surface (λ219's named successor), never re-asserted as open.

## §7. HYGIENE

exp-045 (H009, PID 55101) NEVER touched, never relaunched, never screened against as if free; audits/lambda228-*/ NEVER OPENED by this lane at any point (the concurrent W18-B lane — status via the ledger tail + git log + git status only); the closed λ204/λ216/λ223 substrates READ-ONLY; the untracked verify-output.txt + prior lanes' wrapper-rerun artifacts NEVER staged; wrapper re-run artifacts untracked (sandbox removed); targeted git adds only; push after every commit.

*Appends only. This report is corrected by DATED LAYERS only — never silent edits. ALL PROVISIONAL §28 — the outcomes, every number, the wrapper verdict and the cost figures await the orchestrator's first-hand two-hands adjudication against the machine records (results-l227.json, l227-cost.json, l227-wrapper.json).*

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, "Sun Nov 22 10:00:14 CET 2026" read verbatim at compose; first-hand verification independent of the lane)

**ADJUDICATED ACCEPT — THE ONE-SEED PLACEMENT CALIBRATION STANDS AS REGISTERED (both legs decided by the frozen record, re-derived from the lane's own run): PRIMARY (B) PLACEMENT-CHANCE — p_fold = 1/9, p_xor4 = 1 (single-orbit vacuity), every p_F ≥ 1/20 → LEG-1's surviving surprise DEFLATES TO PLACEMENT CHANCE at orbit granularity. ROBUSTNESS ROBUST-AGREE — q_fold = 40740947333/250000000000 ≈ 0.16296, q_xor4 = 12571389677/50000000000 ≈ 0.25143, both ≥ 1/20 → the grid-null concentration rates agree the pattern is not seed-rare. THE ONE-SEED-LAW AGENDA'S PLACEMENT LAYER CLOSES.**

### First-hand verification (the orchestrator's own pass at the machine records)

- **The p_F arithmetic INDEPENDENTLY CONFIRMED**: fold's [3,3,3] over the family's full 3-seed set → 3·(1/3)³ = 1/9; xor4's [6] → 3·(1/3)¹ = 1 (the vacuous case); both ≥ 1/20 by 2.22×/∞ — matching the lane's registered values exactly, and matching the pre-firing critic's own computation (the third independent derivation of the same pair).
- **The q_F fractions EXACTLY MATCH the orchestrator's own KILL-1 recomputation** (performed at the register-critic adjudication, from the λ223 rates directly): 40740947333/250000000000 and 12571389677/50000000000 — byte-identical Fractions; the ordered-triple report-only values (fold 1/6561 = 3·(1/3)⁹, xor4 1/243 = 3·(1/3)⁶) also confirmed by the orchestrator's own arithmetic — the overstates-independence artifact the orbit-unit defense excludes, correctly report-only.
- **The reproduction check verified at the record**: the FULL 24-net canonical protocol (ONE shared LCG seed 20261122, the λ204 record's own canonical order — never a sub-run, exactly as Amendment 1 pinned), byte-equal vs results-l223.json `part2.per_net_conditional` (all 14 fields × 24 nets) AND vs results-l216.json `leg2.per_net`, 0 divergences; q_F from the re-run's own rates identical.
- **The A6 pre-check verified**: the orbit-multiset reproduction BYTE-EXACT both ways (canonical-JSON sha + deep parsed) from a FRESH exact-Fraction implementation (never imported); the cohort tally {3-orbits: 3, 6-orbits: 1} byte-equal; the per-net weighted orbit totals equal the observed T3 ×24.
- **The KILL clauses all cold** (`kill` [] — the reproduction diverging, the rates diverging, the model shopping, the pooled statement: none fired); the counterfactual branches correctly kept per the registration idiom's both-way formality.
- **The wrapper**: PASS — FIRST invocation, the single-niced rerun design (the λ223 EPERM lesson applied at design time, per the standing rule), byte-identical results, 0 non-timing diffs; the bring-up probe honestly never registered.
- **The ledger walk verified**: λ227/243 consumed singly with the marker advance → NEXT FREE λ228/244 (the in-flight W18-B's held label); the interleave (W18-B's skeleton d7ea3de + registered run fe4bff7 landing mid-window) recorded as a dated note; W18-B's files never opened by the lane. Close chain verified in git: 12beaed → 06b5a6a → e3311c1 → ab0b885 → ea114bd.

### The lane's self-caught defects, adjudicated

Both caught BEFORE any record write, both honestly declared: the §3 sha placeholder (caught by the never-fabricate check — the actual shas computed pre-commit; no wrong value ever landed) and the executor path-detection branch (caught pre-smoke by inspection; the registered run the first invocation of the corrected executor). The kill-machinery worked; neither touches a registered record.

### The registered reading (scoped per λ187, binding on every future quotation)

**AT THIS SAMPLE (the frozen 24-net cohort and its sibling-seed structure):** LEG-1 — the wave-16 headline's surviving leg, "the trained-cohort surprise that SURVIVES the deflation" — DEFLATES TO PLACEMENT CHANCE at orbit granularity. The concentration FACTS stand byte-exact (fold-a0 9/0/0 on seed 1200; xor4-a0 0/6/0 on seed 1101 — seed-specific, never task-forced): what deflates is the SURPRISE reading. **The layering, binding:** (1) the xor4-side one-seed pattern carries ZERO concentration evidence (single-orbit vacuity — a 1-orbit family necessarily concentrates); (2) the fold-side placement is chance-level (1/9 ≥ 1/20); (3) the grid-null rates agree (both q_F ≥ 1/20); (4) what remains open is the PRECONDITION-SEED-RESIDUAL question — why only one seed per family carries the arithmetic preconditions (the ratio pair in fold-s0's grids) — which stays GATED on training-dynamics surfaces (exp-045-adjacent), never a census. **The wave-18 close MUST carry the LEG-1 gloss correction into the λ216 FRONTIERS row** (the λ213 precedent: the row's "the trained-cohort surprise that SURVIVES the deflation" needs the λ227 rider — the concentration fact stands, its placement-surprise deflated).

*Appends only. This layer adjudicates the lane's registered output; the lane's committed layers stand unedited. ALL PROVISIONAL §28 discharged for this lane by this first-hand verification.*
