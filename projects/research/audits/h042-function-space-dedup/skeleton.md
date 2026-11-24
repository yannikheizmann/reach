# P-D42 prereg — the function-space dedup census (H042 toy leg)

Frozen BEFORE the run (this file committed first). Executor:
`audits/h042-function-space-dedup/executor.py`. Record:
`hypotheses/H042-function-space-dedup-rates.md` (scan-cleared
2026-11-23, SCOPED-NOVEL with the binding Phuong–Lampert prior).

## Plain-language question (§30 rule 22)

**"Do two networks trained from different random seeds on the
same small task ever end up computing EXACTLY the same function
on the input box — and if not, how close does the population
get (do at least the constant/dead nets collide)?"** Goal
property: STORAGE (model-zoo dedup) + INTERPRETABILITY (what
seeds converge to, in function space). Scale: toy (the frozen
exp-024 corpus + the WP-P7-R fresh cohort; real-net leg stays
corpus-gated).

## Universe (no new training design decisions — all frozen assets)

- **ORIG**: 36 trained + 9 random nets, `WPH.rebuild_corpus()`
  (the WP-H loader + `loader_controls`, as in P7R).
- **FRESH**: the P7R recipe VERBATIM by calling the frozen
  `P7R.build_fresh_corpus()` (train seeds 2000-block, drift
  gate 1/16, attrition preserved and reported).
- Gauge-clone control nets are BUILT, not sampled, and are
  never part of the census universe.

## The two-stage equality instrument (both stages exact)

- **Stage 0 — canonical census.** `P7.canonicalize_A(sizes,
  layers)` per net → (sizesC, layersC, fired, certs, is_const);
  canonical key = deterministic JSON serialization of (sizesC,
  layersC) (str-Fractions, fixed nesting). Distinct-key census
  with per-cohort decomposition (ORIG-trained / ORIG-random /
  FRESH; task × arch; seed-trio cohorts).
- **Const class.** `is_const` nets: exact constant value via
  `eval_int` at (0,0); multiplicity table of const VALUES = the
  TRIVIAL dedup datum. Control: ORIG-trained is_const count
  must equal the frozen 14/36 (the P-J38/P7R const class).
- **Stage 1 — canonical collisions.** Pairs of distinct tags
  with byte-identical canonical keys, both non-const = candidate
  nontrivial finds; const-class key collisions = trivial-class
  datum.
- **Stage 2 — direct box-function census.** `WPH.certified_error
  (ipA, ipB) == 0` pairwise: sup_{box} |f_A − f_B| exactly
  (the overlay-vertex theorem: zero at all overlay vertices ⟺
  identical functions on the box). Full-universe pairs if the
  smoke-phase time projection is ≤ 30 min; ELSE the declared
  fallback universe: same-task pairs (ORIG+FRESH), all
  ORIG-random pairs, all const-class pairs, all control pairs.
  The fallback, if it fires, is recorded in the results header.
- **Cross-control (the instrument falsifier):** every
  stage-1 canonical-key collision MUST show certified_error ==
  0. A violation = X-D42 (a machine falsification of the P7
  canonicality claim — registered FAIL, exit 1).
- **Under-completeness datum:** stage-2 box-equal pairs with
  DIFFERENT canonical keys are counted and reported (honest
  scope: the canonical form is a netlist canonicalization;
  box-function equality is coarser — the counts say by how
  much, at toy scale).

## Controls

- **INSTR-POS (gauge half):** 3 selected non-const ORIG nets,
  each gauge-cloned (hidden-layer-1 permutation + positive
  Fraction rescaling with matching downstream column inverse-
  scaling — function-preserving by ReLU positive homogeneity):
  canonical keys byte-identical AND certified_error == 0, for
  each clone.
- **INSTR-NEG:** cross-task ORIG pairs: certified_error > 0.
- **P-DET:** production run ×2, results serialization
  byte-identical.
- **Const-count pin:** ORIG-trained is_const == 14 (frozen).
- **Serialization determinism:** double-serialization of every
  canonical key byte-identical.
- **Smoke battery BEFORE the registered run** (hand-built
  pins): (a) a hand-built all-zero-weights net → is_const True,
  const value exactly its output bias; (b) a hand-built tiny
  [2,2,1,1] net gauge-cloned → canonical keys byte-identical,
  certified_error == 0; (c) two hand-built different nets →
  certified_error > 0; (d) certified_error(net, itself) == 0.
  The registered run proceeds only if the battery is clean.

## Bars (frozen)

- **W-D42 (THE FIND):** ≥1 pair of distinct-tag, both-non-const
  nets with certified_error == 0 — a genuine cross-seed
  function-space collision, regardless of canonical-key
  equality. Downstream: the quotient-storage/zoo-dedup
  direction opens; F-G's anchor candidate.
- **K-D42 (the predicted null):** 0 such pairs. Registered
  deliverables: the decomposition tables (trivial const-class
  multiplicity; canonical-collision counts; under-completeness
  count; per-arch tables). This is the empirical confirmation of
  Phuong–Lampert's predicted null AT TOY SCALE with the exact
  bounded-box instrument — reported as such, never as a
  surprise.
- **X-D42 (instrument falsifier):** any canonical-key collision
  with certified_error > 0, or any control failure → registered
  FAIL (exit 1).

## Honesty rails (binding, from the scan)

1. The K-D42 null for non-increasing-width nets is the
   LITERATURE'S OWN PREDICTION (Phuong–Lampert ICLR 2020);
   reporting it is confirmation with a new instrument, never a
   discovery claim.
2. The width-convention ambiguity is recorded, not resolved:
   archs [2,3,2,1]/[2,4,2,1] have non-increasing HIDDEN widths,
   [2,2,3,1] has increasing hidden widths (2→3); per-arch tables
   are reported under both readings; no reading is claimed.
3. Trivial ≠ nontrivial: const-class collisions are the trivial
   class (dead/constant-on-box nets); they are the expected
   nonzero dedup source and are never counted toward W-D42.
4. Toy scale only; no zoo-storage extrapolation is claimed
   beyond this corpus.

## Costs + machine stewardship

Minutes-class (canonicalize ~75 nets + ≤3240 exact pairwise
sup-error evaluations, ms-class each; + ~36 fresh trainings,
the P7R-cost class). Runs nice 19, direct file redirect
`run-output-pd42.txt`, COEXISTING with the H035 heavy run per
the P-N/P-J38 precedent (minutes-class CPU-light). Gate:
results-pd42.json + report.md + run-output-pd42.txt ≤ 150 lines
total. Exit 0 clean / 1 registered FAIL / 2 crash
(executor-CRASH.txt, no results written).

## Imported-machinery pins (sha16, computed at authoring)

- wp-harness-protocol/executor.py: `4c94b6a9390c8a7a`
- wp-p7-canonical-form/executor.py: `b24933cac0f8358d`
- wp-p7r-canonical-replication/executor.py: `bba452975f1c0074`

The executor asserts these at import time; any drift = crash
before any measurement.

## AMENDMENT-1 — 2026-11-23, PRE-FIRST-FIRE (from the executor's
## own smoke battery, before any registered run)

The smoke pin "gauge pair must canonicalize to byte-identical
keys" FIRED on the first smoke pass, while the certified equality
pin (sup == 0 on the pair) PASSED. Finding: `canonicalize_A`
(arm A) is DEGENERACY-CANONICAL (dead-unit removal, duplicate
handling) but NOT gauge-canonical on generic nets — consistent
with the registered record, since the function-identity-invariant
byte-canonical form is the M003/M004/F-A line's machinery, not
P7's arm A. Consequences (this amendment, binding):

1. Stage 2 (certified sup-error == 0) is THE identity
   instrument; stage 1 is renamed the DEGENERACY-VISIBLE
   collision signal only — a cheap pre-filter whose recall is
   reported (`gauge_canon_hits` + the zero-pair `same_key`
   column), never treated as the identity test.
2. The INSTR-POS control is the certified equality of the
   gauge pair (plus direct grid evals); canonical-key equality
   for gauge pairs is a REPORTED datum, not a check.
3. "Under-completeness" is renamed the CANONICAL-RECALL datum:
   of the certified zero pairs, the fraction whose canonical
   keys also collide — reported, never an anomaly.
4. The trivial/nontrivial split and all bars (W-D42/K-D42/
   X-D42) are UNCHANGED — they key on the certified instrument
   and functional constness, not on canonical-key equality.
   X-D42 remains: a stage-1 key collision with nonzero
   certified sup (the degeneracy-normalized netlist claiming
   identity where the function differs) — the falsifier for
   what stage 1 DOES claim.

