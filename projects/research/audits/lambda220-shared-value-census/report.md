# λ220 (unit 236) — W17-B: THE SHARED-VALUE CROSS-NET CENSUS — REPORT

**[Fired per the wave-17 register §B (audits/lambda218-wave17-register/report.md l.26–34) GOVERNED BY
DATED AMENDMENT 1 §S3 + N3 (l.117–121) — the Amendment 1 S3/N3 tightening GOVERNS; the superseded §B
draft never fires. Unit arithmetic 220+16 = 236 ✓. Minutes-class; ceiling ≤ 2 CPU-min; all compute
nice 19. Skeleton b11d471 committed + PUSHED before any implementation. ALL PROVISIONAL §28 — the
orchestrator adjudicates at this lane's machine records.]**

## §1. THE REGISTERED RUN (results-l220.json, sha256 fa6ffb6a2ebbad28dd71238debd805071e5265f00416beaf4ef9f9a8ecb73810)

Executor `l220_shared_value_census.py` (committed b38b846): deterministic, stdlib-only, exact
Fractions, NO machinery import (the λ183/λ211/λ213 idiom — the λ216 machinery sha
cf54003a84e36cb13c145b52b5e98f7454d4b8c53ba5c5295e7afb8a05bb46db pinned per the register's S2 line,
never imported, never re-run). Both substrates sha-asserted at load (l204:
de8ef3144d77ca6da89b5b55212f877ee9b178dbb729bb04d3bffe5760cea02d ✓; l216 results:
430238b7423d22aa8d72d04887269dbbc10a767eaeddfb18aa27691981efafe6 ✓).

### §1.1 The A6 pre-check (discharged FIRST) — PASSED, no KILL

Re-verified at the substrate with exact Fractions: 123/256 ∈ fold-a0-s0's grid_W2 **and**
123/256 ∈ xor4-a0-s1's grid_w3. Both presences hold; the script re-verifies at load and would KILL
(declared, never silent) on failure.

### §1.2 The census — CARRIERS: 2 of 24

Over all 24 nets (Fraction-normalized, grid_W2 ∪ grid_w3 per net, per-net membership only — the
POOLING BAN held: no union grid was ever constructed):

- **fold-a0-s0** — carrier via grid_W2 (grid sizes W2 6 / w3 3);
- **xor4-a0-s1** — carrier via grid_w3 (grid sizes W2 6 / w3 3).

The other 22 nets (all per-net rows in the machine record) do not contain 123/256 in either stored
grid. The carrier list is EXACTLY the two hit nets — no third net.

### §1.3 THE VERDICT per the frozen bars — **(A) SHARED-INGREDIENT RARE**

Carriers 2 ≤ 3 (the outcome rule is the ≤3/≥4 split ALONE; the struck 'no hit association' clause
NEVER fired — Amendment 1 S3). Registered verbatim per the frozen bar:

> **"the two hit mechanisms share a rare ingredient; the 'two independent mechanisms' framing is
> downgraded."**

### §1.4 The lattice baseline (REPORT-ONLY, never the outcome rule) — the λ216 frozen_null
construction cited VERBATIM

frozen_null.definition (results-l216.json, sha-anchored, cited verbatim):

> "per-net grid-uniform null over the observed dyadic denominator/magnitude structure (skeleton
> §5.1): per observed reduced denominator d, nonzero reduced dyadics k/d, gcd(|k|,d)=1, |k/d| <=
> observed max magnitude, drawn without replacement at the observed per-denominator multiplicity;
> sizes exact; no zeros (zero_in_grid_W2 FALSE x24 + CO-2 0/60 carried)"

The analytic expectation under THIS construction (declared at the skeleton §3 BEFORE any count was
read; derived from the grids' own occupancy structure; every observed class feasible and every
observed value inside its own pool — the λ216 sanity replicated per grid):

**E[#nets of 24 containing the fixed value 123/256]
= 16556871042753162416872454794939523891542953443/62324937318179266466445885819316019843226931200
≈ 0.2656540344072479.**

Per-net decomposition (machine record `lattice_baseline.per_net`, all 24 rows; representative rows):
fold-a0-s0 P = 1/244 ≈ 0.00410 (W2: M 731/256, mult_d256 3, pool 732, gated in; w3: M 57/128 < 123/256
→ gated OUT, p = 0); xor4-a0-s1 P = 1577/58088 ≈ 0.02715 (W2: 5/212; w3: 1/274). Observed carriers 2
vs null expectation ≈ 0.27 — the observed co-carriage sits ~7.5× above the per-net-uniform null
expectation, CONTEXT ONLY: the baseline is report-only and the verdict is the ≤3/≥4 split alone, as
frozen. λ187 AT THIS SAMPLE (the 24-net λ204 cohort).

### §1.5 The secondary panel (report-only) — EMPTY, a CONFIRMATION

All values repeated within any single net's grid, computed independently on all three readings
(within grid_W2; within grid_w3; joint across the two grids of one net), censused cross-net:
**EMPTY on all three readings across all 24 nets — CONFIRMS the multiplicity-free census (W17-A
deliverable (i)); reported as confirmation, never as a new datum.**

### §1.6 Riders + hygiene

Riders all carried: per-net counts only; the POOLING BAN (no union grid ever built); λ187
AT-THIS-SAMPLE; ARITHMETIC-vs-ACTIVITY (arithmetic-layer membership only, never an activity-layer
claim). Hygiene: never touched experiments/exp-045* or PID 55101; never opened audits/lambda219-*/
(the concurrent W17-A lane — status via git log only, its files never opened by this lane).

### §1.7 The battery (the binding PRODUCTION-PATH BATTERY LAW)

21/21 PASS incl. negative controls (B1n/B2n/B3n/B4b/B5b/B6b: wrong pool sizes, wrong probabilities,
naive-addition union, string-vs-Fraction normalization, zero-exclusion KILL, corrupted-file
detection) and the production write path exercised end-to-end (write_results → read-back
byte-identity); smoke charged separately (~0.02 CPU-s, untracked temp artifact).

### §1.8 Cost

Registered run 0.0058 CPU-s = **0.0048% of the ≤ 2 CPU-min ceiling**, one process, nice 19
(recorded os.nice(0) = 19). Wrapper compute isolated (untracked wrapper-rerun/), never in the
registered cost block.

## §2. THE WRAPPER — WRAPPED-OK FIRST INVOCATION

l220_wrapper.py: sha snapshot (executor + registered results) → UNMODIFIED executor re-run ISOLATED
(nice 19, untracked wrapper-rerun/) → **results byte-identical modulo exactly the declared
timing-class keys {cost, utc} — 0 diverging content keys** → registered substrate records re-hashed
BYTE-UNCHANGED → verdict WRAPPED-OK DECLARED, never silent (l220-wrapper.json, committed). No
first-invocation FAIL occurred (none to preserve). Wrapper re-run artifacts UNTRACKED
(wrapper-rerun/); cost ledger isolated on the re-run.

## §3. DATED RESULTS LAYER (clock-read stamp, `date` output copied verbatim at compose)

Sun Nov 22 09:34:40 CET 2026

## §4. THE CLOSE CHAIN + THE MARKER PLAN

Skeleton b11d471 (pushed before any implementation) → registered run b38b846 → THIS dated results
layer + wrapper → STATE tail window → THE ONE DATED LEDGER AMENDMENT (knowledge/CRITIC-PROTOCOL.md):
**λ220/236 consumed IN PLACE** (the held-label idiom — the concurrent W17-A lane advances the marker
λ219/235→λ220/236 at its own close; the interleave recorded as a dated note per the wave-15
race-guard idiom — never a record defect; a push race resolves as a clean fast-forward retry) →
push → report back. The ledger tail re-read IN FULL immediately before every commit of this lane.

*Appends only, never a retro-edit. ALL PROVISIONAL §28.*

---

## ORCHESTRATOR ADJUDICATION LAYER (clock-read 2026-11-22, "Sun Nov 22 09:35:56 CET 2026" read verbatim at compose; first-hand verification independent of the lane)

**ADJUDICATED ACCEPT — THE SHARED-INGREDIENT-RARE REGISTRATION STANDS: 123/256 carried by exactly the two hit nets of 24 (fold-a0-s0 via grid_W2; xor4-a0-s1 via grid_w3); the ≤3/≥4 frozen rule alone decided (Amendment 1 S3 — the struck clause never fired); the lattice baseline report-only as frozen.**

### First-hand verification (the orchestrator's own pass at the machine records)

- **The carrier census REPRODUCED**: my own independent enumeration over results-l204.json `/fm/per_net` — carriers exactly [fold-a0-s0 (W2), xor4-a0-s1 (w3)], 2 of 24; no third carrier.
- **The lattice baseline verified at THREE levels**: (1) the per-net spot-check exact — bump-a0-s0's pools (eligible odd k/256, |k| ≤ 1914 → pool 1914; ≤ 1763 → 1764), p = mult/pool (3/1914 = 1/638; 3/1764 = 1/588), P_net = 1−(637/638)(587/588) = **25/7656 exact** (the orchestrator's own Fraction arithmetic; the first pass's slip caught and corrected in-pass — the record exact); (2) the construction matches λ216's frozen_null definition verbatim (sha-anchored results-l216.json 430238b7… — RECOMPUTED by me: matches; the machinery sha cf54003a… pinned, never imported ✓); (3) **the 24-net sum: my independent exact-Fraction sum of the lane's per_net P_net values EQUALS the claimed E** (16556871042753162416872454794939523891542953443/62324937318179266466445885819316019843226931200 ≈ 0.2656540344072479) — EXACT MATCH.
- **The substrate shas**: l204 de8ef314… ✓ (known-pinned), l216 430238b7… ✓ recomputed by me.
- **The wrapper**: WRAPPED-OK first invocation — byte-identical modulo exactly the declared timing keys {cost, utc}, 0 diverging content keys, substrates byte-unchanged; re-run artifacts untracked ✓ (the discipline held).
- **The ledger**: λ220/236 consumed IN PLACE (the held-label idiom), the marker correctly LEFT at NEXT FREE λ219/235 (the in-flight W17-A's held label) with the pre-instructed reconciliation note for W17-A's close — the interleave recorded, no push race. The close chain verified in git: b38b846 (registered run) → 2127b22 (dated results layer + wrapper) → 6b89785 (the ONE ledger amendment), on top of the write-first skeleton.
- **The cost**: 0.0058 CPU-s = 0.0048% of ceiling, honest; smoke battery charged separately ✓.

### The scope rulings (binding on every future quotation)

1. **The registration's honest reading (λ187 throughout)**: the two hit MECHANISMS remain arithmetically distinct exactly as λ214 registered (ratio-pair forcing for fold; the shared-factor web for xor4) — what downgrades is the INDEPENDENCE FRAMING: both mechanisms draw on the same RARE arithmetic ingredient (123/256, present in ≤ 3 of 24 nets; measured: exactly 2). The downgrade never conflates the mechanisms.
2. **The baseline is REPORT-ONLY and stays report-only**: the ~7.5× observed-over-expected gloss is context; any significance reading of the carrier count (e.g. under a Poisson approximation to the per-net-uniform expectation) is NOT registered here, is NOT promotable post-hoc, and would require its own frozen surface under §27 — the frozen rule alone decided.
3. **The secondary panel**: EMPTY on all three readings ×24 — independently computed by the lane, confirming W17-A deliverable (i) (the multiplicity-free census) as the Amendment-1 corrected referent intended; a confirmation, never a new datum.
4. Scoped per λ187 AT THIS SAMPLE (the 24-net λ204 cohort); ARITHMETIC-vs-ACTIVITY held; the POOLING BAN held (no union grid ever built).

*Appends only. This layer adjudicates the lane's registered output; the lane's committed layers stand unedited. ALL PROVISIONAL §28 discharged for this lane by this first-hand verification.*
