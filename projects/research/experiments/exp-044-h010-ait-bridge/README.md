# exp-044 — H010 / the AIT byte-frequency bridge

Registered executor: `run_exp044.py` (written + syntax-checked
2026-11-20 evening; **NOT LAUNCHED** — serial queue, after
exp-043 lands; the frozen queue tail order is recorded in
STATE.md).

Prereg (frozen BEFORE any run):
`knowledge/frontiers/FG/PREREGISTRATION-H010-EXP044.md`.

Question: over the frozen E-FD-027-d 10k ensemble, does the
measure favor what the canonical representation stores cheaply?
log2 P(func class) vs bytes_region on the non-trivial (wall-
carrying) freq>=3 classes; Zipf shape (P1, descriptive) + the
Spearman/permutation bridge (P2, headline: support rho<=-0.3,
perm-p<0.01; refuted |rho|<0.1 or p>=0.01) + wall-count strata
(P3). Trivial (0-wall affine) stratum excluded per the frozen
design (the slice smoke showed the ensemble head is exactly that
stratum — a dead-net triviality artifact the prereg removes
BEFORE the run).

JOIN design (no duplicated census): reads FG-P1b's
keys-fg-p1b.json for per-net func_keys (fail-loud integrity);
representatives are rebuilt from the frozen LCG stream and
checked bit-exact against their class keys; net 7 cross-checked
against the slice-smoke artifacts (sha 2417dec8a6..., walls 0,
bytes 57) before anything else runs. Cost ~2–4 min (vs ~22 min
for a redundant census).

Falsifiers: A = join absent/short (ordering violation — abort,
re-queue); B = |R| < 30 (population collapse — report and close
exploratory); C = any bit-exactness mismatch (machinery anomaly
— abort, no results written).

Deliberately out of scope (prereg): bytes_dag/bytes_dag8
secondaries (fd27 API + per-net cost unmeasured at freeze —
deferred to a follow-up layer if the bridge confirms); any
universal-measure claim (ensemble-scoped interpretation).

---

## DATED AMENDMENT LAYER (2026-11-21, pre-launch; append-only — the
## frozen prereg above is NEVER retro-edited)

The λ97 R1+R3 repair (adjudicated ACCEPT at bfefeda; second hand
λ140 CATCHES-FOUND ACCEPT at f8babd1) proved the `keys-fg-p1b.json`
stored `func` column KNOWN-DEFECTIVE: 279 stored keys wrong (247
sweep-corrupt + 32 grid-blind slivers) and 140 skip rows carry null
func keys. The registered executor's fail-loud join reads exactly
that column — running as-is would abort spuriously (or, worse,
build the freq≥3 class table on 279 stale keys). This amendment
layer (binding on this run) corrects the JOIN TARGET ONLY — the
same defect, resolved the same way, as exp-043's own pre-launch
amendment:

1. **Join target corrected.** The frozen prereg's key source
   ("read experiments/exp-039-fg1-entropy-headroom/
   keys-fg-p1b.json (per-net rows …) — the file FG-P1b's run
   writes and exp-043's binding join verifies") now serves the
   POST-REPAIR AUTHORITATIVE func_key column
   `experiments/exp-043-h007-decoration-gap/results/
   postrepair-func-column-exp043.json` (10,000 rows: 9,581
   byte-matched stored + 279 λ97-emitted + 140 G-140-emitted).
   Provenance: bfefeda (λ97 adjudication) + f8babd1 (λ140 second
   hand) + bd98b15 (the exp-043 orchestrator adjudication whose
   executor join verified the column 10,000/10,000 against its
   own independent full-corpus LCG recomputation). The column's
   own three-route verification: exp-043's assembly (committed
   before that run), exp-043's executor join (10,000/10,000), and
   the orchestrator's H recomputation (bd98b15).
2. **This lane's own re-verification (F2), BEFORE the run —
   PASSED.** `verify_postrepair_column.py` (this lane's own code,
   committed with this layer) rebuilt the column independently
   from its two sources (keys-fg-p1b.json + exp-018's
   battery-r1r3-cohort-results.json per the assembly recipe) and
   byte-compared: **byte-identical, 1,279,110 bytes**; strata
   9,581 stored-matched / 247 gcorrupt-emitted / 32 sliver-emitted
   / 140 g140-emitted; the 9,860-survivor stratum reproduces the
   λ140-adjudicated D018 rule-(ii) census numbers byte-exactly
   (H_func = 11.527527862565071, distinct = 7,923); full-10,000
   H(func) = 11.518881088758, distinct 8,008 (matches exp-043's
   measured H(func)).
3. **Frozen clauses re-read and pinned BEFORE the run.** The
   fail-loud integrity clause (10,000 rows, ≥ 9,800 non-None
   func_keys) is unchanged and now trivially satisfied (the
   post-repair column has ZERO nulls by construction — the 140
   formerly-null rows carry G-140-emitted keys). The
   TRIVIAL-STRATUM EXCLUSION clause is untouched: walls == 0
   (1-piece affine nets) are excluded from the headline
   regression, their class count / net count / mass fraction
   reported separately. Every frozen bar is untouched: P1 Zipf
   (descriptive, b ∈ [−2, −0.5] = Zipf-like), P2 the bridge
   (headline: SUPPORT ρ ≤ −0.3 AND perm-p < 0.01 AND |R| ≥ 30;
   REFUTED |ρ| < 0.1 OR perm-p ≥ 0.01; else measured middle),
   P3 wall-count strata (secondary, no bar). Falsifiers A/B/C
   untouched. Cost clause untouched (~2–4 min; JOIN design, no
   redundant census; if the run projects beyond ~10 CPU-min,
   STOP and record).
4. **Executor diff scope (minimal, dated in-file):** a dated
   header comment + the join-target lines ONLY (the KEYS path
   constant + the falsifier-A load block, which now also adapts
   the dict-shaped post-repair rows to the join's (n, ·, func)
   shape so every downstream line — frequency table, candidate
   selection, first_n, net-7 cross-check, representative pass,
   P1/P2/P3 statistics — is untouched). Nothing touching the
   freq≥3 class construction, the Zipf/Spearman/permutation
   statistics, the strata, or the falsifiers. The diff is
   audited in the lane report (git diff printed, line by line).

---

## DATED RESULTS LAYER (2026-11-21, 22:20 CET; the run landed —
## first-hand execution, PROVISIONAL pending the orchestrator's
## §28 adjudication and second hand; measured results only, no
## promotion prose)

Run: `run_exp044.py` at 20aa07f (the amended executor), launched
22:20:51 CET after a ps-audit (no other compute-heavy job
running; the one heavy serial lane — λ144 is a minutes lane),
nice 19, single core. Wall clock **1.9 s** (cost projection
~2–4 min: far UNDER — only 53 candidate classes existed to build
vs the prereg's ≤ ~600 bound; the ~10 CPU-min stop line never
approached, no PARTIAL marker). Transcript verbatim:
`run-output-exp044.txt`. Results:
`results/exp044-results.json`.

**The frozen bars, transcribed verbatim from the prereg:**
- P1: "log2(freq) ~ a + b·log2(rank) over R; slope b reported
  with R². Zipf-like: b ∈ [−2, −0.5]. Outside: 'non-Zipf',
  reported as-is (P1 carries no pass/fail — the ensemble is one
  parametrization, not the universal measure; the fit is a
  shape datum)."
- P2 (headline): "Spearman ρ(log2 freq, bytes_region) over R with
  a permutation test (1,000 shuffles of bytes across R).
  SUPPORT: ρ ≤ −0.3 AND perm-p < 0.01 AND |R| ≥ 30. REFUTED:
  |ρ| < 0.1 OR perm-p ≥ 0.01. Else: measured middle."
- P3: "sign consistency of ρ within 1-wall vs multi-wall
  substrata; reported, no bar (secondary)."
- Trivial stratum: "TRIVIAL STRATUM (frozen definition):
  walls == 0 (equivalently 1 piece — affine nets). Excluded from
  the headline regression; its class count, net count, and mass
  fraction reported separately (the ensemble's
  affine-degeneracy datum)."
- Scope guard: "all conclusions are about THIS ensemble's
  LCG-grid measure; no claim about 'the' parameter-function map
  in general."

**Join + cross-check (both BEFORE any class construction):**
- JOIN OK: 10,000 rows, 10,000 func_keys (post-repair column,
  zero nulls by construction). Falsifier A did NOT fire.
- Net-7 cross-check OK: sha(region) = 2417dec8a6…, walls 0,
  bytes 57 — the slice-smoke top class reproduced bit-exactly.
  Falsifier C did NOT fire at the cross-check; the
  representative pass then byte-verified all 53 candidate
  classes (sha(region) == class key, 53/53), so C did not fire
  anywhere.
- Descriptive consistency datum: distinct classes 8,008 ==
  exp-043's measured distinct func classes over the same
  post-repair column (the join served exactly the adjudicated
  population).

**Measured (the frozen bars read BOTH ways):**
- Frequency head: 8,008 distinct classes; **53 candidates with
  freq ≥ 3 (mass 0.1836)**. Trivial (0-wall affine) stratum
  EXCLUDED per the frozen design: **10 classes, 1,699 nets,
  0.1699 mass** — the prereg's expected ≈ 15–20% affine-
  degeneracy fraction CONFIRMED (16.99%).
- **|R| = 43** non-trivial classes, mass coverage 0.0137
  (137 nets). Falsifier B did NOT fire (43 ≥ 30; no population
  collapse).
- **P1 (Zipf, descriptive): slope b = −0.1193, R² = 0.7203 →
  NON-ZIPF** (b ∉ [−2, −0.5]; the rank-frequency relation over R
  is far flatter than Zipf — a shape datum, no pass/fail
  attached).
- **P2 (the bridge, headline): Spearman ρ(log2 freq,
  bytes_region) = −0.1205; permutation test 1,000 shuffles,
  more_extreme = 569 (exact integer count of shuffles with
  s ≤ ρ), perm-p = 570/1001 = 0.5694 → REFUTED.** Both bar
  sides: the REFUTED bar fires on its perm-p clause
  (0.5694 ≥ 0.01) — the |ρ| < 0.1 clause does NOT fire
  (|ρ| = 0.1205 ≥ 0.1); the SUPPORT conjunction fails on every
  leg (ρ = −0.1205 is not ≤ −0.3; 0.5694 is not < 0.01; only
  |R| = 43 ≥ 30 holds). The measured-middle branch is
  inapplicable (the frozen REFUTED disjunction is satisfied).
  OLS secondary: log2(freq) ~ 1.7924 − 0.0008·bytes, R² 0.0136
  — essentially no relation on the byte axis (which spans
  154–252 B over R).
- **P3 (strata, secondary): the 1-wall substratum (n = 40) has
  ρ UNDEFINED (NaN)** — bytes_region is CONSTANT (154 B) across
  every 1-wall freq≥3 class (forced by the Spearman
  denominator: freq varies within the substratum, bytes does
  not; visible in the top-10 table: nine 1-wall classes, all
  154 B); the multi-wall substratum has n = 3 < the reporting
  floor of 5. No sign-consistency reading exists — the region
  byte model does not vary within the 1-wall stratum at all.
  Reported as-is, no bar (secondary).
- Top-10 non-trivial classes listed individually in the
  results JSON (freq 5,4,4,4,4,4,4,3,3 at 154 B; the 10th is a
  2-wall class at 252 B).

**Falsifier ledger:** A not fired; B not fired (43 ≥ 30); C not
fired (net-7 cross-check + 53/53 bit-exact representative
builds); F1 not fired (no floats in any decision path — the
permutation counting is exact-integer, 569/1,000, and the
p-comparison 570/1001 vs 0.01 is nowhere near borderline); F2
not fired (the column re-verification PASSED pre-launch, byte-
identical); F3 not fired (1.9 s ≪ the ~10 CPU-min stop line).

**Honest measured verdict (PROVISIONAL, ensemble-scoped):** the
P2 bridge is REFUTED at this scope — over THIS frozen E-FD-027-d
LCG-grid measure, the freq≥3 non-trivial class measure shows NO
coding-theorem-style cheap-storage bias on the bytes_region
axis (shallow flat relation, R² 0.0136, permutation-p 0.5694);
the Zipf head of the exact-continuous distribution is the
trivial affine stratum (16.99% of the ensemble's mass in 10
classes, excluded per the frozen design), and what non-trivial
mass survives at freq ≥ 3 is byte-homogeneous within the
dominant 1-wall stratum (all 154 B) — the region byte model has
no variance to bridge. Deferred secondaries (bytes_dag /
bytes_dag8) stay deferred: the prereg's own condition ("IF the
bridge confirms") did NOT fire.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-22 (early hours): ACCEPT — every recorded number reproduced EXACTLY on the orchestrator's full independent reconstruction; the REFUTED verdict confirmed; the R table committed as an annex (one reproducibility gap closed)

1. **Full independent reconstruction (the orchestrator's own
   harness, not the executor's code — same pinned conventions:
   LCG 20261120/14 draws, reps.build, sha-of-region
   bit-exactness, average-rank Spearman, SEED-20261120
   permutation, one-sided s <= rho)**: distinct 8,008 /
   candidates 53 / mass 0.1836; trivial 10 classes / 1,699
   nets / 0.1699; R = 43 / coverage 0.0137; **P2 rho = −0.1205,
   more_extreme = 569, perm-p = 0.5694 — all three EXACT,
   including the 1000-shuffle permutation count**; P1 slope
   −0.1193, R² 0.7203, non-Zipf; P3 1-wall n=40 rho NaN /
   multi-wall n=3. All 53 representative builds passed my
   bit-exactness asserts (falsifier C double-confirmed).
2. **The verdict logic confirmed with the lane's own precision**:
   perm-p 0.5694 ≥ 0.01 fires the REFUTED clause; |rho| =
   0.1205 ≥ 0.1 so that clause does NOT fire (the lane said so —
   correct); the SUPPORT conjunction fails on every leg but
   |R| ≥ 30; the >0.5/middle branches correctly inapplicable to
   P2's own three-way bar.
3. **The structural datum behind P3's NaN made transparent by the
   reconstruction**: the bytes axis carries EXACTLY TWO distinct
   values over R — 154 B on all 40 one-wall classes and 252 B
   on the 3 two-wall classes (nets 1242/3408/2307, all freq 3;
   2307 is a member of the λ140 cross-net collision datum —
   coherent). The region byte model has no variance to bridge
   within the dominant stratum; the NaN is mathematically
   forced, not an artifact.
4. **ONE catch (LOW, closed at adjudication)**: the executor
   committed only the top-10 rows of the P2 measurement's raw
   data — the full 43-row R table was absent from the
   artifacts (a reproducibility gap). CLOSED: the orchestrator's
   reconstructed table is committed as
   results/R-table-reconstructed.json (adjudication annex, 43
   rows, byte-verified against the run's own aggregates).

**REGISTERED READING (the H010 finding — a registrable
NEGATIVE, ensemble-scoped)**: over THIS frozen E-FD-027-d
measure, the AIT byte-frequency bridge is REFUTED — no
coding-theorem-style cheap-storage bias on the bytes_region
axis over the freq≥3 non-trivial classes (rho = −0.1205,
perm-p = 0.5694, OLS R² 0.0136); the exact-continuous Zipf
head IS the trivial affine stratum (16.99% of mass in 10
classes, excluded per the frozen design — the prereg's
expected 15–20% affine-degeneracy fraction CONFIRMED at
16.99%); the surviving non-trivial mass is byte-homogeneous
within the dominant 1-wall stratum. The deferred
bytes_dag/bytes_dag8 secondaries stay deferred (the prereg's
own "IF the bridge confirms" condition did not fire). Scope
guard verbatim from the prereg: all conclusions are about THIS
ensemble's measure.
