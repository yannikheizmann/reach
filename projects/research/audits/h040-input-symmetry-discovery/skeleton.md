# P-S40 prereg — exact affine input-symmetry discovery via
# function-side fold-set automorphisms (H040 toy leg)

Frozen BEFORE the run (this file committed first). Executor:
`audits/h040-input-symmetry-discovery/executor.py`. Record:
`hypotheses/H040-exact-input-symmetry-discovery.md` (scan-cleared
2026-11-23, SCOPED-NOVEL; the Grigsby-caveat design rule binding).

## Plain-language question (§30 rule 22)

**"Does a trained network's function have exact input
symmetries — sign flips and input swaps that leave the output
EXACTLY unchanged — and can we find ALL of them (within the
signed-permutation group) by checking which maps preserve the
function's own fold structure, with an exact certificate?"**
Goal property: INTERPRETABILITY (the function's symmetry group
as a crisp global summary) + COMPUTE (evaluate once per orbit)
+ STORAGE (store the quotient). Scale: toy probe; real-net leg
the aspiration.

## Universe (frozen assets only; no new training)

- **CONTROLS (hand-built, pencil-pinned groups):**
  - C-SWAP: f = 2·relu(relu(x1+x2−1)) + 1/4 — depends only on
    x1+x2 ⇒ expected group EXACTLY {id, swap}.
  - C-ABS1: f = 2·relu(|x1|−1) + 1/4 (independent of x2, even
    in x1) ⇒ expected group EXACTLY the 4 diagonal sign flips
    {id, neg1, neg2, neg12}.
  - C-ABS2: f = 2·relu(|x1|+|x2|−1) + 1/4 ⇒ expected group
    ALL 8 signed permutations.
  - C-NEG (negative control): the P-D42 smoke net B (asymmetric
    by construction) ⇒ group reported, pin = stage-1/stage-2
    agreement only (no pencil group claim).
- **ORIG:** exp-024 cohort, 36 trained + 9 random
  (`WPH.rebuild_corpus()`, loader controls as in P7R/P-D42).
- **NU:** the frozen 408-net ν-family (`net_wnu(w, δ, ν)` over
  the frozen WS×DS×NUS grids, imported from the frozen exp-013
  module — DESIGNED nets; their symmetries are by-design
  data, never trained-scale finds).

## Candidate group (declared scope)

B₂ = the 8 signed coordinate permutations of the 2 inputs
(ε1·x_{π(1)}, ε2·x_{π(2)}) — ALL map the box to itself. LARGER
affine groups (translations, non-orthogonal maps, non-90°
rotations) are OUT OF SCOPE for this probe: "no symmetry" below
means "no symmetry within B₂".

## The two-stage instrument (both stages exact ℚ)

- **Stage 1 — fold-set preservation (the discovery filter).**
  S = the net's FUNCTION-SIDE fold set: `R.build(net)
  ["region"]["walls"]` from the frozen exp-018 machinery —
  walls enter ONLY from adjacent-cell pairs whose affine TERMS
  DIFFER (the Grigsby caveat satisfied by construction: never
  the parameter-level arrangement). For orthogonal A the image
  of fold line (a, c) is (Aa, c); preservation test: the
  mapped set {canonical_line(Aa, c)} equals S exactly.
- **Stage 2 — the exact certificate.** f∘A vs f: compose the
  input layer (W1 ← W1·A, exact Fractions) and run the WP-H
  certified overlay-vertex sup-error: sup_{box} |f(Ax) − f(x)|
  == 0 ⟺ EXACT invariance on the box. Stage 2 runs for ALL
  (net, candidate) pairs (the certified group = ground truth).
- **Confusion datum:** stage-1-pass + stage-2-fail = FALSE
  CANDIDATE (expected: fold-line sets are coarser than fold
  loci; the certified sup IS the distance-to-symmetry,
  reported). Stage-2-pass + stage-1-fail = RECALL FAILURE —
  mathematically impossible (a true symmetry transports the
  fold locus); its firing = X-S40.
- **Const class:** box-const nets (the P-D42 certified
  func-const test, imported) are invariant under ALL of B₂
  trivially — reported as the trivial class, never as finds.

## Bars (frozen)

- **W-S40 (THE FIND):** ≥1 nonconst exp-024 TRAINED net with a
  certified nontrivial group — a new trained-scale law
  connecting training to exact function structure (the F-G
  anchor candidate; feeds H042's self-dedup case).
- **K-S40 (the genericity null):** all nonconst trained nets
  have trivial groups; the controls discover EXACTLY their
  pencil groups (instrument validated). Registered
  deliverables: the measured B₂-genericity of trained toy nets;
  the stage-1 filter's confusion table (precision + the
  distance-to-symmetry of false candidates); the by-design
  ν-family symmetry table; the trivial const-class table.
- **X-S40 (instrument falsifier):** any control's certified
  group ≠ its pencil-expected group; any recall failure; any
  P-DET divergence or control failure ⇒ exit 1.

## Honesty rails (binding, from the scan)

1. The search space is B₂ ONLY (declared above); absence
   within B₂ is not absence within Aff(2).
2. ν-family symmetries are DESIGNED, never trained-scale
   claims; random-net symmetries are parameter-coincidence
   data, reported separately.
3. The fold-set filter's verdicts are DATA (measured precision
   vs the certified truth), never the certificate.
4. Toy scale only; no orbit-compute/quotient-storage claim
   beyond this corpus.

## Costs + machine stewardship

Minutes-class (453 R.builds ≈ 50 s at measured 0.03–0.8 s/net;
~3.6k certified checks ≈ 10 s; ×2 for P-DET). nice 19, direct
redirect `run-output-ps40.txt`, coexisting with the H035 heavy
run per the P-N/P-D42 precedent. Declared time-cap: if the
smoke projects > 30 min for the full universe, the fallback
universe = controls + exp-024 cohort (the 408 sweep defers to a
batch item). Gate: results-ps40.json + report.md +
run-output-ps40.txt ≤ 150 lines total. Exit 0 clean / 1
registered FAIL / 2 crash (executor-CRASH.txt, no results).

## Imported-machinery pins (sha16, computed at authoring)

- audits/wp-harness-protocol/executor.py: `4c94b6a9390c8a7a`
- experiments/exp-018-exact-rep-efficiency/reps.py:
  `25b56075435dc402`
- experiments/exp-013-nu-family-phase-diagram/run_exp013.py:
  `1ca299738abdd867`
- audits/h042-function-space-dedup/executor.py:
  `b4ae3890ce45548e` (the certified func-const test, reused)

The executor asserts all four at import; drift = exit before
any measurement.

## DATED ENVELOPE AMENDMENT #1 (2026-11-24 ~03:30 CET, orchestrator
## first-hand, while the run of record is in flight; before any
## landing/adjudication; cost declaration only — bars unchanged)

The §Costs declaration ("minutes-class: 453 R.builds ≈ 50 s; ~3.6k
certified checks ≈ 10 s") is falsified by the run of record's own
event stream: at the last stdout flush (2026-11-23 21:36, ~666
CPU-min in) the executor was in its SECOND production pass at
O:xor4-a1-s1 (verified first-hand: r1 = production(); r2 =
production(); stdout lines 5–60 = pass-1 RECALL events through
R:rnd-a0-s2, lines 61–96 = pass-2 events repeating the identical
sequence). The dominant cost is the 8× certified_error per net on
the exp-024 cohort, which the declared projection did not time —
the same error class as H035's three consecutive envelope misses
(shared lesson recorded in H035 skeleton §15: certificate phases
cost 10–100× build/partition phases on this corpus). Whether the
registered 30-min fallback (drop the ~288-net NU cohort) fired is
determined by the projection at run start and is READ AT LANDING
from the results' `fallback` field — it cannot be observed from
outside, so remaining-work projections are honestly unpinnable
until then.

DIAGNOSIS: NO pathology (continuous ~97% CPU, stable RSS, event
stream exactly where the sparse-event battery structure predicts,
no crash/traceback). DECISION: the run of record CONTINUES to
landing; kill only on observed pathology. The RECALL (X-S40) event
stream visible in stdout is NOT adjudicated — adjudication is
first-hand from results-ps40.json at landing per the frozen W/K/X
bars. The ≤150-line output gate is adjudicated at landing as
registered (a breach is recorded, not silent).

## DATED LANDING ADJUDICATION NOTE (2026-11-24, at landing —
## the X-diagnosis + successor requirement; the frozen bars
## above stand AS FROZEN and are recorded as fired)

The run of record landed 2026-11-24 06:03 CET (fallback=false;
119 output lines ≤ the 150 gate ✓). **X-S40 FIRES BY THE
LETTER:** recall_failures = 56 against the frozen "0 recall
failures" bar. First-hand diagnosis
(diagnose-recall-ps40.py + the full 45-net roster in
diagnose-recall-output.txt): all 8 recall nets are
function-const with NONEMPTY stored wall-line sets; R.build
walls are unclipped, so stage-1's line-preservation test
fails on out-of-box lines while stage-2 correctly certifies
full B₂ (16 const nets, all_full_B2=true; S=∅ const nets read
"both" vacuously). The defect is in the BAR'S PHRASING, not
the certificate: "a recall failure is mathematically
impossible" presupposes a nonempty in-box fold locus, which
the const class violates vacuously. The B₂ certificate
itself is unfalsified (controls byte-exact). **Successor
requirement (NOT authored — instrument work halted by the
user's 2026-11-24 finalization order):** any successor re-run
must (a) exempt the function-const class from the recall bar
or (b) clip stored wall sets to the box at build — either
change only via a dated amendment before any re-fire. The
scientific reading (K-S40: all 22 nonconst trained nets
trivial B₂; ν-family 408/408 designed {id,neg1}; 816
false candidates at min-dist 2, the predicted coarse-fold
class; random 0) is booked in the record and LEDGER.
