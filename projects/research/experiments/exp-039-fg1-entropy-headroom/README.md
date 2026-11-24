# exp-039 — FG-P1: the arrangement/function-vs-parameter entropy headroom
# (H005-P2)

Preregistration: `knowledge/frontiers/FG/PREREGISTRATION-FG-P1.md`
(frozen, commit de80737, written BEFORE the run). Executor:
`fg_p1_entropy.py` (first-hand; probe-grade per the prereg).
Ensemble: the frozen E-FD-027-d 10,000-net small-integer ensemble
(seed 20261120, [2,2,2,1], values F(next(g) % 5 − 2)). Run landed
2026-11-20 (results-fg-p1.json + run-output.txt, verbatim).

## RESULTS (2026-11-20, first-hand execution; PROVISIONAL pending
## the second hand per the probe-grade rule)

- **P-A — REFUTED at this scope (the honest obituary branch).**
  H(func)/H(par) = **0.8677** ≥ 0.5 (bars: ≤0.35 strong,
  0.35–0.5 weak, ≥0.5 REFUTED). H(func) = 11.529 bits over 9,860
  survivors (7,930 distinct function classes); H(par) = 13.288
  bits (10,000 distinct parameter tuples, zero parameter
  collisions — the ensemble is parameter-injective in practice).
  The information-theoretic floor (below) for ANY function-side
  exact representation on this ensemble is ≈ 11.53 bits/net vs
  13.29 bits of raw parameters: **at most a ~13.2% saving is
  even in principle available** on this ensemble. H005-P2's
  storage-headroom hypothesis is dead AT THIS SCOPE; the
  arrangement-entropy storage floor is NOT a cheap-sketch
  mechanism at [2,2,2,1] small-integer scale.
- **P-C — CONFIRMED.** The single most common function class
  covers **15.24%** of survivors (≥ 5% bar) — the degenerate
  atom is real (consistent with the E-FD-027-c/d degeneracy
  picture: dead-value/collapsed nets concentrate on few simple
  functions). 7,930 distinct functions over 9,860 survivors also
  quantifies the OTHER side: the ensemble is functionally
  diverse despite its degenerate mass.
- **P-B — MEASUREMENT FAILED (not a miss).** The preregistered
  type machinery (run_fb1b.type_key) is built for the fb-family
  architecture and throws TypeError on 1,968 of the 2,000-net
  prefix attempts (0 usable keys; distinct_type = 0). The bar
  H(type) < H(func) is therefore UNTESTED, not evaluated.
  Diagnosis (first-hand reproduced): the fb machinery's
  combinatorial-type computation assumes the ν-family
  [2,2,3,1] structure; it does not transfer to these generic
  [2,2,2,1] nets. FOLLOW-UP OPTION (not yet preregistered):
  FG-P1b measuring H(struct_key) — the exp-022 dims1/FD/term-
  partition combinatorial type, which DOES apply to [2,2,2,1] —
  as the type side of the ordering bar; requires its own frozen
  prereg before running.

## The floor lemma (recorded with the results per the prereg; P1,
## elementary — PROVEN)

Fix the ensemble. Any exactly-correct representation that
distinguishes all ensemble functions from one another must assign
distinct codewords to distinct function classes; by Shannon's
source-coding theorem its average length is ≥ H(func) bits per
net. Since H(func) ≤ H(par) always (the function is a
deterministic image of the parameters), the ratio H(func)/H(par)
upper-bounds the relative headroom of ANY function-side exact
representation vs storing parameters, on this ensemble. ∎

## Honest cost accounting

2,878 s single-core (~48 min; the prereg estimated 25–35 min —
~38% over, from the 1,968 exceptional type-key attempts each
paying a cache-clear + exception cost). CPU only; no randomness
beyond the frozen LCG. Skips: 140 AssertionError from reps.build
(degenerate inputs; recorded, consistent with the dead-0 run's
skip class), 1,968 TYPEKEY:TypeError (diagnosed above).

## Consequences for the F-G frontier (§28-C quota)

F-G stays ACTIVE (the quota is about the frontier, not any one
hypothesis): H003 (skeleton identification) and H004
(distill-to-structure) are untouched by this result. H005's
STORAGE branch carries a scoped obituary (this ensemble, this
scale); H005's remaining content is the type-ordering question,
which now needs FG-P1b (struct_key) rather than the fb type.
Decision recorded in knowledge/FRONTIERS.md.

## FG-P1b RESULTS LAYER (dated 2026-11-21; λ83 second hand ACCEPT + orchestrator re-adjudication)

**Run:** fg_p1b_struct_entropy.py, 1250 s single-core nice 20, landed
11:37 CET 2026-11-21 (commit 822bd8d). Artifacts: run-output-fg-p1b.txt,
results-fg-p1b.json, keys-fg-p1b.json (10,000 key triples).

**Registered outcomes (adjudicated; the initially-registered P-B2
REFUTED is VOID as unqualified — see the correction below):**

- **P-B2 — CONFIRMED-WEAK (conservative primary reading).** The
  prereg did not pin the estimator population. On the COMMON SUPPORT
  (the 9,860 nets carrying both keys): H_struct = 11.49731,
  H_func = 11.52910, **ratio = 0.99724 → the 0.5–<1 weak-confirm
  bar**. The executor's reading (H_struct over all 10,000 — the 140
  assert-stratum skips carry struct keys, near-uniform: 115 distinct
  among 140) gave 1.00051 (refuted). The convention shift (0.00327)
  is 6.4× the all-population margin above the bar (0.00051) — the
  outcome is convention-dependent, so the CONSERVATIVE reading
  registers. SUBSTANCE (both conventions agree): the exp-022
  struct_key sits within 0.3% of function-entropy parity —
  effectively no coarsening headroom via this type machinery; the
  ordering leg is dead for practical purposes. Consistency anchor:
  H_func/H_par on common support = 0.86898 vs the stored full-ensemble
  0.86765 (no bar effect there).
- **P-B1 — machinery finding REGISTERED:** 242/7,930 function classes
  split across struct keys (exhibit nets 4972/7749 — canonical region
  JSONs byte-identical at content level; struct keys differ in every
  component; no hash collision; no permutation artifact; λ83 verified
  at content level); 1,341 struct classes carry multiple function
  classes (cross-cutting is two-directional). Scope: e22.struct_key is
  NOT invariant under function-preserving unit permutations; func_key
  equality = certified-box equality.
- **P-B3:** distinct struct 5,030 (top share 1.32%); distinct func
  7,930; distinct par 10,000; survivors 9,860; skips 140 (the
  M011-flagged regime-B gluing assert, reps.py:268-269).
- **Correction provenance:** λ83 (the second hand) flagged the
  population asymmetry (its CATCH 4) but wrongly dismissed it ("no
  bar effect"); the orchestrator's first-hand re-verification
  falsified that dismissal and flipped the branch. λ83's own
  transparent self-correction (an LCG double-consume in its first
  exhibit probe, redone monotone; stored artifacts proven intact by
  the 10,000 par_key reproduction) is recorded in its report.

## DATED CORRECTION LAYER (orchestrator, 2026-11-21 — λ78 second
## hand ACCEPT-with-corrections; every catch verified first-hand;
## frozen artifacts NOT retro-edited — this layer is the pinned
## interpretation of the affected claims)

**λ78** (audits/critique-l78-fg-p1-entropy.md; ~31 min auditor
compute; two independent bit-for-bit reproductions of the subsample
measurement) confirmed P-A's refutation as ROBUST, with TWO MAJOR
catches, both re-verified first-hand by the orchestrator at
adjudication (machine probes, seconds each):

**C1 — the P-B diagnosis above is FALSE.** `fb.type_key` SUCCEEDS
on all 1,968/1,968 prefix survivors. The recorded TypeError was
thrown by THIS EXECUTOR's own hash step — `json.dumps(...,
sort_keys=True, default=str)` on the raw type key, a dict keyed by
state TUPLES — and the identical TypeError fires on a genuine
ν-family [2,2,3,1] net on which type_key succeeds: the failure is
ARCHITECTURE-INDEPENDENT serialization, not a "[2,2,2,1] machinery
mismatch". The executor also deviated from the prereg (the
registered key was run_fb1b's CANONICAL pruned type, which
serializes fine on 1,968/1,968). **P-B was measurable all along.**
λ78's corrected prefix measurement (same 1,968 survivors):
**H(type_canonical) = 9.9752 bits (1,386 distinct) > H(func) =
9.6159 bits on the same cohort** — the type key is FINER than the
function key by 0.36 bits; the P-B ordering H(type) < H(func)
FAILS on the prefix (within the 1-bit investigation bar, so no
new bar outcome is claimed from it). The "FOLLOW-UP OPTION /
FG-P1b requires its own prereg" sentence's RATIONALE is
misattributed (FG-P1b landed and stands on its own λ83-adjudicated
results; it did not need the false mismatch premise).

**C2 — the func_key is NOT function-canonical; H(func) is
INFLATED (in the dangerous direction).** Equal functions can carry
DIFFERENT func_keys: the region JSON is a construction-dependent
decomposition (net-specific certified big box; construction-order
dependence in the cells/pieces enumeration), not a canonical form
of the on-box function. λ78's three-level proof: (i) 239/600
guaranteed-function-preserving reparametrizations (unit
permutations, positive gauge) produced different keys — the
orchestrator's first-hand reproduction found 20/80; (ii) 93
exact-fingerprint groups split across func_keys in a 4,434-net
pool (incl. frozen nets #1/#389; a 779-net group carrying 103
keys); (iii) 91/91 sampled split pairs PROVEN exactly equal
on-box by an arrangement-vertex exact decision (zero false
positives). CONSEQUENCES, binding as the pinned reading of the
frozen numbers:
- "7,930 distinct functions" is an overcount: they are 7,930
  distinct func_KEY classes (an upper bound on the true function
  classes; same-fk ⟹ same function holds by region soundness, so
  the fk partition refines the true function partition).
- H(func) = 11.529 bits is the entropy of the fk partition — an
  UPPER bound on the true on-box function entropy. Rigorous
  sub-ensemble bounds (fingerprint floor, fk ceiling):
  H_true ∈ [9.323, 9.616] bits on the 1,968-net prefix; the
  subsample-scale correction (≈ −0.29 bits) puts the true
  full-ensemble floor at ≈ 11.2 bits and the true saving bound
  at ≈ 15% (not "≈ 11.53" / "~13.2%").
- **P-A's verdict is UNAFFECTED: the true ratio ∈ [0.850, 0.877]
  (sub), and even the lower bound is far above the 0.5 REFUTED
  bar (and the 0.35 strong bar). The refutation is ROBUST.**
- P-C is STRENGTHENED: the measured 15.24% top share is a LOWER
  bound on the true top-function-class share (subsample
  fingerprint top class 17.89%).
- The cost-overtime attribution ("cache-clear + exception cost")
  is mis-stated under C1: the type stage spent its time on 1,968
  SUCCESSFUL type_key computations; the TypeError came from the
  hash step after each.

**FG-P1b spill-over annotation (same func_key machinery; the
λ83-adjudicated FG-P1b results share this directory):** FG-P1b's
H_func-side quantities (ratio_struct_func, the P-B1 class counts)
are func_key-relative. The P-B1 finding (242/7,930 classes split
across struct keys) remains true at the fk-class level and gains
depth under C2 (fk classes are themselves finer than true
function classes — the exhibit pair 4972/7749 remains genuinely
function-equal, byte-identical regions). The "effectively no
coarsening headroom" substance holds against the fk partition
(both keys sit at fk granularity); against the TRUE function
partition BOTH sides carry the same ≈ 0.3-bit canonicity gap, so
up to ≈ 0.3 bits of headroom exists for any key that could
canonicalize functions exactly. Direction of every FG-P1b bar
outcome: unaffected.

**PROMOTION: the P-A obituary is REGISTERED-NEGATIVE** (no
storage headroom at this scope), per the frozen bars, with the
corrected numbers above. See the FRONTIERS.md dated note.

## INTEGRITY FLAG + frozen sweep procedure (dated layer, 2026-11-21)

The λ92 gluing-stratum characterization (adjudicated, STATE 2026-11-21
late, commit 5d5af51; report audits/
lambda92-gluing-stratum-characterization.md) found that reps.build's
restricted adjacency misses same-term edges on coincidence strata,
and the A≠B faces build SILENTLY with missing walls — functionally
corrupt region JSONs invisible to the f_B assert. Consequence for
THIS census: an estimated 250–350 of the 9,860 "survivors" carry
corrupt `func_key`s (sampled: W-face 3/10, P2a 6/6 misroute; the
140 skips are the benign self-protecting face). The frozen exact
sweep (S1–S5: stream byte-match, 140-skip cross-check, per-survivor
exact certified-box grid check, clean-subset H recomputation) is
audits/scratch-l92/integrity_sweep_exp039.py — QUEUED as the next
heavy serial job after exp-042's run, ahead of exp-043 (integrity of
an adjudicated record outranks new collection). Until it lands:
treat the func_key column's per-key fidelity as PROVISIONAL at the
coincidence strata. The D018 adjudication (FG-P1 obituary,
REGISTERED-NEGATIVE) is expected to STAND a-fortiori — corrupt keys
only inflate H(func); the adjudicated bounds [0.850, 0.877] ≫ the
0.5 bar — exact corrected numbers recorded when the sweep lands.

---

## DATED ANNOTATION (2026-11-21 late night; orchestrator, at the integrity sweep's landing — the D018 a-fortiori update, pre-registered rule (i) only)

The frozen exact sweep LANDED. First run: crashed at the final
json.dump on a raw Fraction (log preserved at
audits/scratch-l92/sweep-run-output-crash1.txt; per-record data lost;
its log's counts 140/247). Serializer fixed (dated targeted
default-handler + atomic write) and re-run to completion: **1492.2 s**,
valid atomic results file
audits/scratch-l92/integrity-sweep-results.json (73,405 bytes).

**The exact corrected numbers (replacing the 250–350 estimate)**:
- stream determinism: par_match = **10,000/10,000** byte-exact; skips
  = **140** (mechanism combos: ('D1-lam<0',) 51, ('D2a',) 84,
  ('D1-lam>0',) 5 — 84 with a D2 edge, 56 with a D1 edge); survivors
  9,860, of which **corrupt = 247** (the estimate's lower edge was
  slightly high: 247 < 250 — recorded honestly); clean = 9,613;
  func_match = 9,860 = every survivor's key grid-checked (with 247
  failing the certified-box grid check, as characterized).
- **clean-subset H recomputation**: H_func_clean = 11.448044216985602,
  H_par_clean = 13.230771018439848, ratio_clean = 0.865259039025795
  (with-corrupt: 11.52910086205841 / 13.287712379549449 /
  0.8676512956287613 — the census originals reproduce byte-exact).

**D018 a-fortiori: VERIFIED QUANTITATIVELY at rule (i).** Corrupt keys
inflate H(func) exactly as expected (clean 11.4480 < with-corrupt
11.5291) and the ratio (clean 0.86526 < 0.86765); the adjudicated
bounds [0.850, 0.877] still contain the clean ratio; the 0.5 bar is
untouched. **The FG-P1 obituary (REGISTERED-NEGATIVE) STANDS
a-fortiori.** Rule (ii) — the post-repair recomputation of the 247
affected keys — remains pending in λ97's G-CORRUPT/G-140 emissions;
until then the func_key column stays PROVISIONAL at the coincidence
strata, now with the EXACT affected list committed (the results file's
corrupt array).

**Independent verification (orchestrator, first-hand)**:
audits/scratch-l92/sweep-check.py — ALL PASS (S1 bars: par_match
10,000 / func_match 9,860; count arithmetic: 140/247/9,613; corrupt
well-formedness; census-constant reproduction 0.8676512956287613
byte-exact; 8 corrupt spot re-derivations re-fail with EXACT n_fails
reproduction — n=9537:22, 5729:12, 2147:5, 3092:257, 3891:157,
8378:33, 6476:120, 874:58; 6 sampled clean survivors pass;
par_keys re-derived from the LCG stream byte-match the stored rows).
Full checker output: audits/scratch-l92/sweep-check-output.txt.

---

## DATED CORRECTION (2026-11-21 late night; at the λ97 repair's landing — the D018 rule-(ii) recomputation + the affected-set correction + one mechanism-sentence self-catch)

The λ97 R1+R3 repair (audits/lambda97-r1r3-repair-executor.md,
adjudicated ACCEPT) corrects the sweep's interpretation:

1. **The affected set is 279, not 247**: 247 sweep-corrupt + 32
   §4.4-adjudicated grid-blind sliver nets (ns 205, 656, 854, 1661,
   1837, 1841, 2650, 2668, 3082, 3489, 3505, 3979, 4038, 4974,
   5117, 5320, 5554, 5568, 5604, 6021, 6112, 6318, 6500, 6932,
   7138, 7645, 7682, 8020, 8981, 9285, 9308, 9989). The sweep's
   step-1/2 grid was blind to slivers thinner than its step
   (named witness n=205: the y = 1/2 class wall; misroute witness
   (−6, 11/20) routed 1/5 vs true −2/5, orchestrator-verified
   exactly).
2. **The post-repair recomputation (rule (ii))**: H_func POST-REPAIR
   = **11.529303701814351** over the 9,860 survivors (279 keys
   replaced, all distinct, zero collisions); ratio POST-REPAIR =
   **0.8676665608414741**; distinct func keys 7,930 → 7,931.
   H_par unchanged (13.28771237954945; params untouched).
3. **Rule-(i) mechanism sentence CORRECTED (orchestrator
   self-catch)**: "corrupt keys only inflate H(func)" is REFUTED in
   its strong form — at fixed count the repaired keys carry a hair
   MORE entropy than the corrupt ones (ΔH_func = +0.000203); the
   clean-vs-with-corrupt gap was the COUNT effect (9,613 vs 9,860).
   The VERDICT is unaffected and strengthened: the datum is robust
   to the repair (|Δratio| = 1.53e-5); the adjudicated bounds
   [0.850, 0.877] contain the post-repair ratio; the 0.5 bar is
   untouched. **The FG-P1 obituary (REGISTERED-NEGATIVE) STANDS at
   both pre-registered rules.**
4. The func_key column's PROVISIONAL status at the coincidence
   strata is LIFTED: the post-repair column (9,581 byte-stored +
   279 repaired) is authoritative; the 140-skip stratum is CLOSED
   (all build, pieces == f_B, 0 own-box grid fails — G-140).

---

## DATED ERRATUM (2026-11-21 late night; λ140 second-hand catches A + B, CONFIRMED first-hand by the orchestrator) — the rule-(ii) recomputation's registered numbers were computed under a KEY-LENGTH-MIXED convention; the census-convention truth is below; the verdict is robust under both readings

The orchestrator's rule-(ii) registration above (and the bfefeda
adjudication) truncated the 279 emitted keys to 20-hex against the
stored keys — but the stored keys are FULL 64-Hex (verified: 9,860
func + 10,000 par, all length 64; the "20-hex" premise was an
orchestrator display-truncation artifact). The corrected numbers
under the census's own full-64 convention (recomputed by the
orchestrator AND λ140 independently, agreement to 6.5e-13 —
summation order):

- **H_func POST-REPAIR = 11.527527862565071** (was: 11.529304 mixed);
- **ratio POST-REPAIR = 0.8675329156210965** (was: 0.867667);
- **distinct func keys = 7,923** (was: 7,931).

The mixed reading hid **8 GENUINE KEY MERGERS**: the repaired
emissions of 8 nets are byte-identical to the STORED emissions of
other nets — 357↔1410, 458↔224, 2228↔6017, 2307↔{3420, 8425},
3092↔4981, 6616↔{3048, 5791}, 8128↔7646, 8981↔8244 (two pairs
rebuilt first-hand by λ140: byte-identical regions from distinct
nets). This cross-net region-identity datum is itself registered
here: the corpus contains at least these 8 net-pairs with
byte-identical region emissions (distinct parameters, identical
compiled regions — consistent with the known orbit/gauge
degeneracies; recorded as a descriptive datum for C-5's
class-structure join).

**The D018 verdict is robust under both readings**: the corrected
ratio 0.86753 sits inside the adjudicated bounds [0.850, 0.877],
|Δ| vs the stored with-corrupt ratio = 1.2e-4, the 0.5 bar is
untouched, and the FG-P1 obituary (REGISTERED-NEGATIVE) STANDS.
The rule-(i) mechanism self-catch (count-effect, not inflation) is
unaffected — the fixed-count delta is now −0.0016 (repaired keys
carry slightly LESS entropy than the corrupt ones at the full-64
convention), which CONFIRMS the count-effect reading a second way.
