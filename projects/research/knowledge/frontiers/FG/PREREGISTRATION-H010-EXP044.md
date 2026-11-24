# PREREGISTRATION H010 / EXP-044 — the AIT byte-frequency bridge
# (frozen BEFORE any run; 2026-11-20, evening)

## Scope

The coding-theorem question on the exact axis: over the frozen
E-FD-027-d 10,000-net LCG ensemble (seed 20261120, net order
fixed — the FG-P1 convention verbatim), does the ensemble's
measure favor the classes our canonical representation stores
CHEAPLY? Population = non-trivial function classes (trivial
stratum EXCLUDED, see below) with frequency ≥ 3. Byte model =
bytes_region (the region representation's registered byte cost,
reps.build). This prereg freezes design, bars, falsifiers, and
cost BEFORE any 10k data is touched. The 300-net slice smoke
(audits/scratch-h010-zipf-smoke/, 2026-11-20) is the
precondition evidence: instrument validated bit-exact (H(func)
slice 7.3365 = the H007 smoke's value), trivial head identified
(the dominant 46/295 class = 0-wall/1-piece constant-0
dead-ReLU stratum), byte variance confirmed (57–504).

## Prior-art frame (first-hand levels recorded in
## hypotheses/H010-ait-byte-frequency-bridge.md)

- 1805.08522 (Dingle–Louis; READ FIRST-HAND): P(f) ≲ 2^−(aK̃+b)
  on Boolean nets, LZ as K̃, Zipf rank fits — the coding-theorem
  template H010 transplants to the exact-continuous axis.
- 2403.02241 Neural Redshift (MAIN BODY READ FIRST-HAND):
  random ReLU nets concentrate on low-complexity functions under
  grid-sampling proxies with "essentially zero" variance — the
  coarse measures cannot even ask H010's question; the exact byte
  axis is untested.
- 2605.15551 (ABSTRACT READ FIRST-HAND): CTM on quantized
  weights — parameter-side, orthogonal.
- §9 recorded queries: `simplicity bias AND piecewise linear`
  → 0 hits; `coding theorem AND neural networks` → 1 hit
  (differentiated above). The frequency-vs-exact-canonical-bytes
  regression is unclaimed.

## Frozen pipeline

1. **Key source (JOIN path, primary):** read
   experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json
   (per-net rows (n, par_key, func_key, struct_key) — the file
   FG-P1b's run writes and exp-043's binding join verifies).
   Fail-loud: require 10,000 rows and ≥ 9,800 non-None func_keys
   (the FG-P1 skip precedent is 140/10,000; a higher count =
   machinery anomaly, ABORT, no silent drop).
2. **Frequency table:** Counter over func_keys → per-class
   frequencies.
3. **Candidate population:** classes with freq ≥ 3.
4. **Representatives:** the LOWEST net index n realizing each
   candidate class; the net's exact LCG parameters are
   reconstructed by replaying the frozen stream to index n
   (deterministic; the stream is identical to fg_p1_entropy.py's
   generator verbatim).
5. **Byte + triviality pass:** reps.build per representative →
   walls count, pieces, bytes_region. TRIVIAL STRATUM (frozen
   definition): walls == 0 (equivalently 1 piece — affine nets).
   Excluded from the headline regression; its class count, net
   count, and mass fraction reported separately (the ensemble's
   affine-degeneracy datum).
6. **Regression population R:** candidate classes, trivial
   excluded. Report |R| and R's mass coverage.
7. **Bit-exactness cross-check (falsifier C, fail-loud):**
   replay net 7 from the stream (a known top-class
   representative, identified in the slice probe): sha(region)
   must start 2417dec8a6, walls must be 0, bytes_region must be
   57. Any mismatch = machinery anomaly, ABORT.

## Frozen bars

- **P1 (Zipf, descriptive):** log2(freq) ~ a + b·log2(rank) over
  R; slope b reported with R². Zipf-like: b ∈ [−2, −0.5].
  Outside: "non-Zipf", reported as-is (P1 carries no pass/fail —
  the ensemble is one parametrization, not the universal
  measure; the fit is a shape datum).
- **P2 (the bridge, headline):** Spearman ρ(log2 freq,
  bytes_region) over R with a permutation test (1,000 shuffles of
  bytes across R). SUPPORT: ρ ≤ −0.3 AND perm-p < 0.01 AND |R| ≥
  30. REFUTED: |ρ| < 0.1 OR perm-p ≥ 0.01. Else: measured middle.
- **P3 (strata, secondary):** sign consistency of ρ within
  1-wall vs multi-wall substrata; reported, no bar (secondary).
- **Scope guard:** all conclusions are about THIS ensemble's
  LCG-grid measure; no claim about "the" parameter-function map
  in general (the standing scope convention).

## Falsifiers (fail-loud)

- **A (join impossible):** keys-fg-p1b.json absent or short →
  do NOT proceed this launch window; re-queue after FG-P1b
  (the file's absence means FG-P1b has not landed — ordering
  violation, not a result).
- **B (population collapse):** |R| < 30 (the head so dominant
  that non-trivial frequent classes effectively do not exist) →
  report and close EXPLORATORY with the collapse datum recorded
  (itself informative: the exact-continuous Zipf head is the
  trivial stratum, a finding about where the ensemble's mass
  lives).
- **C (machinery anomaly):** the net-7 cross-check fails →
  ABORT, no output written as results.

## Secondaries (reported, no bars)

Trivial-stratum fraction (expected ≈ 15–20% by the top-class
share 0.1524 + smaller affine classes); wall-count distribution
of R; the OLS slope + R² of the bridge regression; bytes of the
top-10 non-trivial classes listed individually.

## Deliberately out of scope (recorded, not spent)

bytes_dag / bytes_dag8 secondary byte models (fd27 API + per-net
cost unmeasured at freeze time — deferred to a follow-up layer
IF the bridge confirms; the region model is the headline);
trained-side questions (H008/exp-042 owns those); the Zipf
universal-measure claim.

## Cost accounting + launch condition (CPU policy, binding)

JOIN path: the frequency table is free; the representative pass
is |candidates| × ~0.13 s (measured rate; ≤ ~600 candidates by
the non-singleton mass bound 1,930/9,860) ≈ ≤ ~80 s; offline
shuffles negligible. TOTAL ≈ 2–4 min. There is NO fallback
census pass: if the join file is absent, falsifier A fires
(missing FG-P1b ordering), we never re-spend ~22 min
duplicating a census the queue already produces. LAUNCH
CONDITION: serial queue, AFTER exp-043 lands (the frozen tail
appends exp-044; never jumps the queue).
