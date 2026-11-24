# λ228 (unit 244) — W18-B: THE CARRIER-COUNT SIGNIFICANCE (the exact heterogeneous Poisson-binomial) — SKELETON (WRITE-FIRST)

**[Lane identity: W18-B (λ228 / unit 244) of the wave-18 register, audits/lambda226-wave18-register/report.md
§B (l.27–35) — CLEAN per the register's pre-firing critic; DATED AMENDMENT 1's declarations govern
provenance (Amendment 1 l.66–99: the §B text carried above is CLEAN; NOTE-2 — the look-elsewhere
rider is a pure declaration BY DESIGN, the value-universe denominator unpinned and computing it an
A4 trap, NEVER computed). Unit arithmetic: 228+16 = 244 ✓. Minutes-class; all compute nice 19;
ceiling ≤ 1 CPU-min (60 CPU-s). ALL registered output PROVISIONAL §28 (the orchestrator adjudicates
at this lane's machine records). Clock-read at this skeleton's compose: "Sun Nov 22 09:58:11 CET
2026" (`date` output copied verbatim; the timestamp-erratum binding rule).]**

## §0. THE FROZEN SURFACE TEXT (transcribed VERBATIM from the register §B — this is what this
## lane executes; nothing else)

- **Object**: the wave-17 close §5's named-but-unfired question — the significance of the 123/256
  co-carrier count (observed x = 2 of 24) under the per-net-uniform lattice null, computed EXACTLY.
- **Pre-check (A6)**: λ220's frozen per-net P_i Fractions (results-l220.json
  `lattice_baseline.per_net.*.P_net` — 24 exact Fractions; the orchestrator's independent exact sum
  already verified the E ≈ 0.2656540344072479 at W17-B's adjudication) — you reproduce all 24
  byte-exact; any divergence a KILL.
- **The operative statistic (pinned)**: X = the number of nets (of 24) whose per-net-uniform draw
  contains 123/256; **P(X ≥ 2) computed EXACTLY by the heterogeneous Poisson-binomial over the 24
  frozen P_i** (exact Fractions throughout; NO approximation in the registered statistic — the
  Poisson approximation report-only context, never registered).
- **Graded bars (pre-declared, exclusive and exhaustive)**: **(A) SURPRISING** — P(X ≥ 2) < 1/100 →
  register "the 123/256 co-carrier datum is significant beyond per-net-uniform lattice chance."
  **(B) MARGINAL** — 1/100 ≤ P(X ≥ 2) < 1/20 → register the exact value with "marginal — never a
  verdict beyond the value." **(C) PLAUSIBLE** — P(X ≥ 2) ≥ 1/20 → register "the co-carrier count is
  per-net-uniform-plausible; the shared-ingredient datum stands as registered (the value rare), its
  count chance-level." NO OTHER VERDICT.
- **THE LOOK-ELSEWHERE RIDER (report-only, binding)**: 123/256 was SELECTED as the co-carried value
  of the two hit mechanisms (the λ220 target-value pin) — the selection is not accounted in
  P(X ≥ 2); any fully-selected-value significance reading (accounting the denominator of candidate
  values) is a DIFFERENT surface, declared, never implied by this one's verdict. (Per the register's
  Amendment 1 NOTE-2: the rider is a pure declaration BY DESIGN — the value-universe denominator is
  unpinned and computing it would be an A4 trap; never compute it.)
- Riders: λ187 AT THIS SAMPLE; report-only context never promoted; the exact value registered
  whatever the grade.
- Falsifiers: the P_i reproduction diverging (KILL); any approximation substituted for the exact
  computation in the registered statistic; the selection rider dropped.

## §1. THE A6 PRE-CHECK, DISCHARGED FIRST-HAND AT THE SUBSTRATE BEFORE THIS FREEZE — RESULT

The A6 pre-check is the P_i REPRODUCTION itself. Discharged first-hand before this skeleton was
composed (an independent re-derivation from the RAW λ204 grids under the pinned construction —
never a copy of the l220 JSON):

- **The reproduction method (pinned, the λ220 skeleton §3 construction VERBATIM as pinned to the
  λ216 frozen_null)**: per net i, per grid g ∈ {grid_W2, grid_w3} (raw values from
  results-l204.json `/fm/per_net/*`, sha-asserted de8ef314…): M_{i,g} = the grid's own observed max
  magnitude (max |value| over Fraction-normalized values); mult_{i,g} = the grid's observed
  multiplicity of reduced denominator 256; pool D_{i,g} = 2·#{k odd : 1 ≤ k ≤ floor(M_{i,g}·256)};
  the magnitude gate: gated iff 123 ≤ floor(M_{i,g}·256) (⟺ |123/256| ≤ M_{i,g});
  p_{i,g} = mult/D if gated, else 0; P_i = p_{i,W2} + p_{i,w3} − p_{i,W2}·p_{i,w3}.
- **First-hand result (pre-freeze)**: all 24 recomputed P_i strings BYTE-EQUAL to
  results-l220.json `lattice_baseline.per_net.*.P_net` (0 mismatches, exact Fractions); the exact
  24-net sum Σ P_i = 16556871042753162416872454794939523891542953443/62324937318179266466445885819316019843226931200
  ≈ 0.2656540344072479, BYTE-EQUAL to l220's `expected_nets_containing_123/256` — the
  orchestrator-verified E.

**NO KILL.** The registered run re-verifies the reproduction at load (any divergence ⇒ KILL,
declared never silent).

## §2. THE PLAN (the registered run — deterministic, nice 19, ≤ 1 CPU-min ceiling; the
λ183/λ211/λ213/λ220 no-machinery-import idiom: stdlib json + fractions + hashlib + math + os +
sys + time ONLY, no repo imports)

1. Load results-l204.json (sha-assert de8ef314…) and results-l220.json (sha-assert fa6ffb6a…).
2. THE A6 REPRODUCTION: re-derive all 24 P_i from the raw l204 grids under the pinned construction
   (§1 method); byte-compare each recomputed P_i AND the exact sum E against the frozen l220
   record (`P_net` per net + `expected_nets_containing_123/256`). ANY divergence ⇒ KILL (declared,
   never silent; the lane then STOPS and reports).
3. THE OPERATIVE STATISTIC, EXACT: P(X ≥ 2) by the heterogeneous Poisson-binomial over the 24
   frozen P_i — exact Fractions throughout. **The method (stated in the record)**: PRIMARY — the
   exact dynamic-programming convolution over Fractions (the full pmf over k = 0..24; P(X ≥ 2) =
   1 − pmf[0] − pmf[1]); SECONDARY (the two-hands idiom inside the run) — the independent closed
   form P(X ≥ 2) = 1 − Π(1−P_i) − Σ_i P_i·Π_{j≠i}(1−P_j), exact Fractions; the two methods
   byte-compared EQUAL (a divergence ⇒ KILL). The full exact pmf is registered (every number from
   this run).
4. THE GRADED VERDICT per the frozen bars (§0, exclusive and exhaustive): P(X ≥ 2) < 1/100 → (A);
   1/100 ≤ P(X ≥ 2) < 1/20 → (B), register the exact value with "marginal — never a verdict beyond
   the value."; P(X ≥ 2) ≥ 1/20 → (C). NO OTHER VERDICT.
5. THE LOOK-ELSEWHERE DECLARATION, carried VERBATIM (§0 fourth bullet) — a pure declaration, never
   a computation (Amendment 1 NOTE-2: the value-universe denominator NEVER computed).
6. THE REPORT-ONLY POISSON CONTEXT (labeled NEVER-REGISTERED, never a substitute for the exact
   statistic, never promoted): λ = Σ P_i; the Poisson-approximation tail 1 − e^{−λ}(1+λ) as a
   float, reported solely to show the approximation's distance from the exact value.
7. Riders block (λ187 AT THIS SAMPLE; report-only never promoted; the exact value registered
   whatever the grade).
8. Write results-l228.json (DETERMINISTIC, TIMING-FREE by design — all timing/invocation leaves in
   the separate l228-cost.json, the λ219/λ223 idiom; every number from this run).

## §3. PRE-DECLARED OUTCOMES (the graded bars frozen; exclusive and exhaustive; NO OTHER VERDICT)

- **(A) SURPRISING** — P(X ≥ 2) < 1/100 → register "the 123/256 co-carrier datum is significant
  beyond per-net-uniform lattice chance."
- **(B) MARGINAL** — 1/100 ≤ P(X ≥ 2) < 1/20 → register the exact value with "marginal — never a
  verdict beyond the value."
- **(C) PLAUSIBLE** — P(X ≥ 2) ≥ 1/20 → register "the co-carrier count is per-net-uniform-plausible;
  the shared-ingredient datum stands as registered (the value rare), its count chance-level."

(The verdict is decided by the frozen thresholds against THIS run's exact value, never by any
prior or critic estimate — the register's critic figure ≈ 0.02832 is context only, never an
input.)

## §4. RIDERS, FALSIFIERS, KILL CLAUSES (frozen)

- Riders: **λ187 AT THIS SAMPLE** (the frozen 24-net λ204 cohort; never a corpus-general claim);
  **report-only context never promoted** (the Poisson figure, the E sum, the DP internals — none
  ever the verdict); **the exact value registered whatever the grade**; the LOOK-ELSEWHERE RIDER
  carried VERBATIM on every restatement (a pure declaration; the denominator never computed);
  ARITHMETIC-vs-ACTIVITY (arithmetic-layer null probabilities only, never an activity-layer
  claim); the POOLING BAN idiom honored (per-net P_i only, never a pooled grid — the statistic
  consumes the per-net P_i, no net's grids are merged with another's).
- Falsifiers: the P_i reproduction diverging (KILL — byte-exact required per net AND the E sum);
  the two exact methods disagreeing (KILL); any approximation substituted for the exact computation
  in the registered statistic (never — the Poisson figure is report-only and labeled); the selection
  rider dropped (never — carried verbatim).

## §5. COST CEILING + HYGIENE + WRAPPER PROTOCOL

- Minutes-class; ceiling ≤ 1 CPU-min (60 CPU-s); all compute nice 19; ONE process; expected
  seconds-class (artifact reads + exact Fraction arithmetic over 24 nets; the DP is 24×24
  Fraction convolutions — trivial). Smoke/battery charged separately and declared.
- The PRODUCTION-PATH BATTERY LAW binds: the self-test battery exercises the production call and
  write paths END-TO-END (the P_i reproduction path on the real substrate, the DP and the
  closed form, the graded-verdict thresholds, the production write path) plus negative controls
  (a case that stays green when a production call site regresses is VACUOUS).
- Wrapper protocol (binding): sha snapshot (executor + results + cost) → UNMODIFIED executor re-run
  ISOLATED (untracked sandbox under the system temp dir, never a lane-local subdir) → byte-compare
  results-l228.json (TIMING-FREE schema: byte-identity required — any content diff a FAIL) →
  structural compare of l228-cost.json (divergences EXACTLY the declared timing keys
  {process_cpu_s, wall_time_s, utc, maxrss_kb, niceness}) → registered records re-hashed
  BYTE-UNCHANGED → verdict DECLARED never silent at l228-wrapper.json; a first-invocation FAIL
  preserved as evidence; wrapper re-run artifacts UNTRACKED; cost ledger isolated on re-runs.
  **THE STANDING PROCESS RULE BINDS: the wrapper rerun subprocess is SINGLE-niced (the child
  INHERITS niceness from the wrapper process — NO explicit nice prefix on the rerun subprocess;
  never double-niced — the macOS EPERM class, λ223 invocation-1 / W17-C's wrapper). The cost-ledger
  niceness leaf via the proven λ223 read route (os.nice(0) with the libc.getpriority fallback).**
- Hygiene: NEVER touch experiments/exp-045* or PID 55101; NEVER open audits/lambda227-*/ (the
  concurrent W18-A lane — status via the ledger tail + git log + git status ONLY); the λ204/λ220
  substrates READ-ONLY (sha-asserted at load, never written, never staged); the untracked
  verify-output.txt + prior lanes' wrapper-rerun artifacts NEVER staged; targeted git adds only;
  push after every commit.

## §6. THE LABEL PLAN (pre-assigned: λ228 / unit 244; the held-label idiom; BOTH branches frozen)

THIS lane's own pre-assigned label is **λ228 / unit 244** (unit = λ+16: 228+16 = 244 ✓), consumed
IN PLACE at this lane's close. The concurrent W18-A lane (λ227/243) advances the marker at ITS own
close. BOTH close branches frozen at compose:

- **Branch (a) — the W18-A close lands FIRST** (the marker then stands NEXT FREE: λ228/244): this
  lane's close amendment consumes λ228/244 singly WITH the advance → NEXT FREE: λ229/245
  (229+16=245 ✓ — W18-C THREE-PARAMETER SWITCHER CENSUS's pre-assigned held label).
- **Branch (b) — the marker still stands NEXT FREE: λ227/243 at this close** (W18-A in flight):
  this lane's close amendment consumes ONLY its own pre-assigned **λ228/244 IN PLACE** and does
  NOT move the marker (advancing would double-advance past the in-flight W18-A lane's held label
  — forbidden); the interleave recorded as a dated note; the W18-A close amendment then advances
  the marker past its own consumed λ227/243 AND the already-consumed-in-place λ228/244 to NEXT
  FREE: λ229/245 (reconciling per the λ182/λ183 skip precedent).

Either way: appends only, never a retro-edit, never a double-consume, never landing the marker on
a consumed label; a push race resolves as a clean fast-forward retry; any discrepancy a NEW dated
note.

## §7. THE CLOSE CHAIN (the wave-17 standard)

Write-first skeleton (THIS file) committed + PUSHED before any implementation → the registered run
(results-l228.json + l228-cost.json) → dated results layer appended to report.md (clock-read
stamp, `date` output copied verbatim) → wrapper (l228-wrapper.json) → STATE tail window → THE ONE
DATED LEDGER AMENDMENT (knowledge/CRITIC-PROTOCOL.md, §6's branch decided from the actual tail
read) → push → report back. The ledger tail re-read IN FULL immediately before EVERY commit of
this lane.

*Appends only, never a retro-edit. ALL PROVISIONAL §28.*
