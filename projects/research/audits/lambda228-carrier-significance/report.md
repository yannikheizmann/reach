# λ228 (unit 244) — W18-B: THE CARRIER-COUNT SIGNIFICANCE (the exact heterogeneous Poisson-binomial) — REPORT

**[Fired per the wave-18 register §B (audits/lambda226-wave18-register/report.md l.27–35) — CLEAN per
the register's pre-firing critic; DATED AMENDMENT 1's declarations govern provenance (NOTE-2: the
look-elsewhere rider a pure declaration BY DESIGN, the denominator never computed). Unit arithmetic
228+16 = 244 ✓. Minutes-class; ceiling ≤ 1 CPU-min; all compute nice 19. Skeleton d7ea3de committed +
PUSHED before any implementation. ALL PROVISIONAL §28 — the orchestrator adjudicates at this lane's
machine records.]**

## §1. THE REGISTERED RUN (results-l228.json, sha256 48c6bf868878a70e30f80de546ea34003d2588b7eea328000a99f243ac961911; l228-cost.json 5c01b3b1…)

Executor `l228_executor.py` (committed fe4bff7, then the DATED WRAPPER ADDITION of §2): deterministic,
stdlib-only, exact Fractions, NO machinery import (the λ183/λ211/λ213/λ220 idiom — the λ216 machinery
never imported; the λ220 construction pinned VERBATIM per that lane's §3 declaration). Both substrates
sha-asserted at load (l204: de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d ✓; l220
results: fa6ffb6a2ebbad28dd71238debd805071e5265f00416beaf4ef9f9a8ecb73810 ✓). Results TIMING-FREE by
design (all timing/invocation leaves in the separate cost ledger — the λ219/λ223 idiom).

### §1.1 The A6 pre-check — the P_i REPRODUCTION — PASSED, NO KILL

All 24 P_i re-derived INDEPENDENTLY from the RAW λ204 grids under the pinned λ216 frozen_null
construction (per grid: M = own observed max magnitude; mult = own denominator-256 multiplicity;
pool D = 2·#{k odd : 1 ≤ k ≤ floor(M·256)}; the magnitude gate 123 ≤ floor(M·256); p = mult/D gated;
P_i = p_W2 + p_w3 − p_W2·p_w3) and byte-compared against results-l220.json
`lattice_baseline.per_net.*`: **24/24 P_net BYTE-EXACT, and every occupancy field byte-exact**
(M_W2, M_w3, mult, pool D, gate, p_W2, p_w3, decimal) — 0 mismatches. The exact cohort sum
**E = Σ P_i = 16556871042753162416872454794939523891542953443/62324937318179266466445885819316019843226931200
≈ 0.2656540344072479**, byte-equal to l220's `expected_nets_containing_123/256` (the
orchestrator-verified E — reproduced, never trusted). The observed carrier count re-derived from the
raw grids (per-net membership only, the POOLING BAN): **x = 2 of 24** (fold-a0-s0 via grid_W2,
xor4-a0-s1 via grid_w3) — matches the λ220 census.

### §1.2 The operative statistic — EXACT, two methods byte-equal

**P(X ≥ 2) by the heterogeneous Poisson-binomial over the 24 frozen P_i, exact Fractions throughout:**

- PRIMARY: the exact DP convolution (the full pmf over k = 0..24; the pmf sums to EXACTLY 1);
- SECONDARY (the two-hands idiom inside the run): the independent closed form
  P(X ≥ 2) = 1 − Π(1−P_i) − Σ_i P_i·Π_{j≠i}(1−P_j);
- the two methods **byte-equal** (a divergence would have been a KILL — the falsifier never fired).

**P(X ≥ 2) = 65231895830403128348308915247841381518442925620716476192540523958214167601/2303755466204261080946355558322967406384182145857756320040449591581081600000
≈ 0.02831546003356043** (P(X=0) ≈ 0.7649615093, P(X=1) ≈ 0.2067230306; the full 25-entry exact pmf in
the machine record). NO approximation anywhere in the registered statistic.

### §1.3 THE GRADED VERDICT per the frozen bars — **(B) MARGINAL**

1/100 ≤ P(X ≥ 2) < 1/20 (0.01 ≤ 0.0283154… < 0.05; both comparisons exact Fractions at the record).
Registered per the frozen bar — the exact value with:

> **"marginal — never a verdict beyond the value."**

The full registered registration string (machine record `graded_verdict.registration`):
"P(X >= 2) = 65231895…/2303755… ≈ 0.02831546003356043 — marginal — never a verdict beyond the value."
NO OTHER VERDICT.

### §1.4 THE LOOK-ELSEWHERE RIDER — carried VERBATIM, a pure declaration

"123/256 was SELECTED as the co-carried value of the two hit mechanisms (the λ220 target-value pin) —
the selection is not accounted in P(X ≥ 2); any fully-selected-value significance reading (accounting
the denominator of candidate values) is a DIFFERENT surface, declared, never implied by this one's
verdict." Per the register's Amendment 1 NOTE-2: the rider is a pure declaration BY DESIGN — the
value-universe denominator is unpinned and computing it would be an A4 trap; **never computed by this
lane** (the machine record carries `denominator_computed: false`).

### §1.5 The report-only Poisson context — NEVER REGISTERED

λ = Σ P_i ≈ 0.2656540344072479; the Poisson-approximation figure 1 − e^{−λ}(1+λ) ≈ **0.0296175653** —
labeled NEVER-REGISTERED at the machine record, never a substitute for the exact statistic, never
promoted (it happens to sit 0.0013 above the exact value; the exact Fraction governs, always).

### §1.6 Riders, all carried

λ187 AT THIS SAMPLE (the frozen 24-net λ204 cohort only, never a corpus-general claim); report-only
context never promoted; the exact value registered whatever the grade (it is); ARITHMETIC-vs-ACTIVITY
(arithmetic-layer null probabilities only); the POOLING BAN (per-net P_i only, no union grid ever
built); the selection rider carried on every restatement.

### §1.7 Cost honest

Registered 0.004356 CPU-s = 0.0073% of the ≤ 1 CPU-min (60 CPU-s) ceiling, ONE process, nice 19
(os.nice(0) = 19 recorded at the cost ledger). Smoke/battery 28/28 PASS charged separately
pre-registration (the PRODUCTION-PATH BATTERY LAW discharged: DP vs the exhaustive 2^6 expansion, the
exact graded-bar boundaries incl. 1/100 and 1/20 exactly, the real-substrate production path
in-memory, negative controls, the production write path end-to-end with a corruption control), system
temp, never committed, seconds-class.

## §2. THE WRAPPER — PASS — WRAPPED-OK AT INVOCATION 2; the invocation-1 FAIL preserved

l228-wrapper.json (sha at the record; snapshot: executor 4df0c4d5…, results 48c6bf86…, cost
5c01b3b1…): snapshot → **the UNMODIFIED executor re-run ISOLATED in the system-temp sandbox
(untracked; the rerun subprocess SINGLE-niced — the child INHERITS the wrapper's nice 19, no explicit
nice prefix, the standing process rule; the λ223 invocation-1 EPERM class never approached)** →
**results-l228.json BYTE-IDENTICAL both invocations (the timing-free schema held as designed)** →
l228-cost.json structurally identical, divergences EXACTLY the declared timing keys {process_cpu_s,
wall_time_s, utc, maxrss_kb, niceness, ceiling_fraction} → the registered records re-hashed
BYTE-UNCHANGED → verdict DECLARED never silent.

**The invocation-1 FAIL, preserved as evidence (the λ221 run-2 / λ223 invocation-2 precedent class,
honestly disclosed):** the first wrapper invocation FAILED on `'/ceiling_fraction'` — a cost-ledger
leaf DERIVED from the declared timing key process_cpu_s (cpu/60) that the original timing-key set did
not name. An auditor-side harness defect, never a content divergence: results-l228.json was
byte-identical throughout, the registered records were never touched. Corrected by a DATED WRAPPER
ADDITION ONLY (the declared timing-key set extended to the complete measurement-class leaf set — every
invocation-varying leaf of this schema is now either a key or a function of one); the FAIL record
preserved untracked at $TMPDIR/l228-wrapper-invocation1-FAIL.json and embedded verbatim in the
committed wrapper record's first-invocation history. Invocation 2: PASS.

## §3. DATED RESULTS LAYER (clock-read stamp, `date` output copied verbatim at compose)

Sun Nov 22 10:00:00 CET 2026

## §4. THE CLOSE CHAIN + THE MARKER PLAN

Skeleton d7ea3de (pushed before any implementation; the A6 pre-check discharged FIRST-HAND at the
substrate before the freeze: all 24 P_i byte-exact + the E sum byte-equal, pre-verified by independent
re-derivation) → registered run fe4bff7 → THIS dated results layer + the wrapper (l228-wrapper.json,
invocation-1 FAIL preserved) → STATE tail window → THE ONE DATED LEDGER AMENDMENT
(knowledge/CRITIC-PROTOCOL.md): **λ228/244 consumed IN PLACE** (the held-label idiom — the concurrent
W18-A lane advances the marker λ227/243 → λ228/244 at its own close; this lane may close before or
after that advance; the interleave recorded as a dated note per the wave-15 race-guard idiom — never a
record defect; a push race resolves as a clean fast-forward retry; the branch decided from the actual
tail read at the close, both frozen at the skeleton §6) → push → report back. The ledger tail re-read
IN FULL immediately before every commit of this lane.

*Appends only, never a retro-edit. ALL PROVISIONAL §28.*

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, "Sun Nov 22 10:01:19 CET 2026" read verbatim at compose; first-hand verification independent of the lane)

**ADJUDICATED ACCEPT — (B) MARGINAL REGISTERS: P(X ≥ 2) = 65231895830403128348308915247841381518442925620716476192540523958214167601/2303755466204261080946355558322967406384182145857756320040449591581081600000 ≈ 0.02831546003356043, exactly in the frozen marginal band [1/100, 1/20) — the exact value registered, never a verdict beyond it. NO OTHER VERDICT; the graded boundaries byte-verified.**

### First-hand verification (the orchestrator's own pass at the machine records)

- **The exact Poisson-binomial INDEPENDENTLY RECOMPUTED**: the orchestrator ran its own exact dynamic-programming convolution over Fractions from the record's 24 P_i — **byte-identical to the lane's claimed Fraction** (EXACT MATCH as Fractions; decimal 0.02831546003356043), the pmf summing to exactly 1, and the graded-band comparisons confirming (≥ 1/100 TRUE, < 1/20 TRUE → MARGINAL). This is the THIRD independent exact derivation (the lane's DP + closed form; the pre-firing critic's ≈ 0.028315; the orchestrator's DP now).
- **The A6 pre-check verified**: all 24 P_i independently re-derived from the RAW λ204 grids under the pinned λ216 frozen_null construction, byte-compared vs results-l220.json (24/24 byte-exact + every occupancy field; the E sum byte-equal to the orchestrator-verified ≈ 0.2656540344072479); the spot-check anchor matches the orchestrator's own W17-B verification (bump-a0-s0's P_net = 25/7656 — the exact per-net spot-check from the λ220 adjudication).
- **The observed x = 2 re-confirmed** from the raw grids (the two hit nets — matching the orchestrator's own carrier enumeration at W17-B).
- **The dual-method agreement verified**: the DP convolution and the independent closed form (1 − Π(1−P_i) − Σ P_i·Π_{j≠i}(1−P_j)) byte-equal; no approximation anywhere in the registered statistic (the Poisson ≈ 0.02962 correctly report-only).
- **The look-elsewhere rider carried VERBATIM as a pure declaration** (the denominator never computed — Amendment 1 NOTE-2's ruling held).
- **The KILL clauses all cold** (kill false: the P_i reproduction, the approximation substitution, the rider drop — none fired).
- **The wrapper**: PASS at invocation 2 with **invocation-1's FAIL preserved** (the cost classifier's `/ceiling_fraction` leaf — a timing-derived measurement-class leaf the original timing-key set didn't name: the λ223 invocation-2 precedent class, auditor-side, results byte-identical throughout; corrected by a dated wrapper addition only; the FAIL record embedded verbatim in the committed wrapper record) — the first-invocation-class episode handled per the λ194/λ211 precedent.
- **The ledger walk verified**: λ228/244 consumed SINGLY with the marker advance → NEXT FREE λ229/245 (the in-flight W18-C's held label) — the walk executed exactly as documented (skeleton §6 branch (a): W18-A's amendment advanced the marker to B's own label mid-lane); the interleave recorded as dated notes; W18-A's files never opened. Close chain verified in git: d7ea3de → fe4bff7 → 43f74cd → dd06925 → 0376cc3.

### The registered reading (scoped per λ187, binding on every future quotation)

**AT THIS SAMPLE:** the 123/256 co-carrier count (x = 2 of 24, the two hit nets) is **MARGINAL** under the per-net-uniform lattice null — P(X ≥ 2) ≈ 0.0283, above the 1/100 surprise bar, below the 1/20 plausibility bar. The registration is the exact value with "never a verdict beyond the value": the λ220 SHARED-INGREDIENT-RARE datum stands exactly as registered (the VALUE rare — 2 of 24 carriers); what this surface adds is that the COUNT sits in the marginal band — neither strong evidence against the per-net-uniform null, nor clean plausibility. **The look-elsewhere selection (123/256 chosen as the co-carried value) is DECLARED and unaccounted** — any fully-selected-value significance reading is a different surface, never implied. The report-only Poisson figure (≈ 0.02962) never registers.

*Appends only. This layer adjudicates the lane's registered output; the lane's committed layers stand unedited. ALL PROVISIONAL §28 discharged for this lane by this first-hand verification.*
