# exp-043 — the H007 decoration-gap census (REGISTERED, NOT LAUNCHED)

Binding spec (frozen before any run, 2026-11-20):
`knowledge/frontiers/FG/PREREGISTRATION-H007-EXP043.md`.

Hypothesis record: `hypotheses/H007-decoration-gap.md` (seeded,
anchor-checked, anchors verified first-hand; the §9 lit-sweep debt
discharged with recorded arXiv API queries — see the prereg's
Preconditions).

Executor: `run_exp043.py` (written + syntax-checked at
registration; implements the prereg verbatim): regenerates the
frozen E-FD-027-d 10k ensemble (LCG seed 20261120, FG-P1
convention), computes func_key (FG-P1 verbatim) + arr_key
(walls-only canonical tuple) per net with skip recording; JOINS
against FG-P1b's `keys-fg-p1b.json` with per-n func_key equality
verification (fail-loud on mismatch); enforces the refinement
invariance same-func ⟹ same-arr (falsifier B: fail-loud);
measures H(func), H(arr), the decoration gap, the binding-bar
regime verdict (<0.1·H(func) arrangement-dominant; >0.5·H(func)
decoration-dominant; between = measured middle), arrangement
support (falsifier A guard: <50 classes ⟹ ensemble-limited), the
splits census with LCG-replay minimal-pair exhibits, and the
file-side P-B1 cross-check (recorded, not gated).

Precondition smoke (first-hand, 39 s): pipeline verified on a
300-net slice — refinement PASS, slice gap 2.3% of H(func)
(pipeline datum, not a prediction), 6/238 split arrangements.
Cost projection: ~22 min for 10k (single core, measured rate).

Launch condition (user CPU policy): serial queue AFTER exp-042
AND after FG-P1b has produced `keys-fg-p1b.json` (FG-P1b runs 2nd
in the frozen post-queue order, so ordering is free). Results →
`results/exp043-results.json` + a dated README layer; any
FINDING-level claim requires the second hand.

---

## DATED AMENDMENT LAYER (2026-11-21, pre-launch; append-only — the
## frozen prereg above is NEVER retro-edited)

The λ97 R1+R3 repair landed AFTER this prereg was frozen (repair
adjudicated ACCEPT at bfefeda; second hand λ140 CATCHES-FOUND
adjudicated ACCEPT at f8babd1) and proved the `keys-fg-p1b.json`
stored `func` column KNOWN-DEFECTIVE: 279 stored keys wrong
(247 sweep-corrupt + 32 grid-blind slivers) and 140 skip rows carry
null func keys. Running the executor as registered would abort the
binding JOIN spuriously on every one of those rows. This amendment
layer (binding on this run) corrects the JOIN TARGET ONLY:

1. **Join target corrected.** The binding JOIN of the frozen prereg
   ("verify per-n func_key equality — ANY mismatch = convention-
   drift anomaly: record, FAIL LOUD, abort") now targets the
   POST-REPAIR AUTHORITATIVE func_key column
   `results/postrepair-func-column-exp043.json` (10,000 rows;
   assembled by `assemble_postrepair_column.py`, deterministic,
   committed BEFORE the run): 9,581 byte-matched nets keep the
   stored column's keys (the battery's ignoreg_matched stratum —
   emitted == stored under the repaired machinery); the 279
   affected nets carry the λ97-emitted keys from
   `experiments/exp-018-exact-rep-efficiency/
   battery-r1r3-cohort-results.json` (gcorrupt 247 + sliver_corrupt
   32); the 140 sweep-skip nets carry the G-140 emitted keys (same
   JSON). Provenance: bfefeda (λ97 adjudication) + f8babd1 (λ140
   second hand, incl. the full-64-convention erratum). Assembly
   verified: 9,581 + 279 + 140 = 10,000; all keys 64-hex; the 279
   and 140 emitted keys equal the JSON entries byte-exactly; the
   279 JSON `stored` fields byte-match the file's stored keys; the
   file's null-func rows are exactly the G-140 net set; and the
   column reproduces the λ140-adjudicated D018 rule-(ii) census
   numbers byte-exactly on the 9,860-survivor stratum
   (H_func = 11.527527862565071, distinct = 7,923).
2. **The JOIN MISMATCH BAR is now a live repair-consistency
   cross-check (falsifier F2 of this lane).** The executor
   independently recomputes every net's func_key from the LCG
   stream with the repaired machinery; ANY mismatch vs the
   post-repair column on ANY net is a REPAIR-CONSISTENCY CATCH:
   STOP, record the per-net evidence (first 10), report — never
   adjudicate, never patch around it.
3. **H-scope reading re-read and pinned from the frozen prereg's
   own definitions, BEFORE the run.** H(func) and H(arr) are
   computed from the EXECUTOR'S OWN computed keys over the
   non-skip 10k distribution (the prereg's Outputs clause
   verbatim) — NOT from the file's keys, and NOT the D018
   9,860-survivor stratum (a different denominator; recorded
   descriptively, never silently mixed). Skips are recorded by
   type per the prereg's skip-recording clause, never dropped.
   Under the repaired machinery the sweep's 140 skip nets may
   build (the G-140 battery emitted keys for all 140); any
   executor-skip-set delta vs the sweep's 140 will be recorded
   honestly, descriptive (targeted LCG replay of the 140 nets
   post-run; the delta record is a secondary, no bars attached).
4. **Executor diff scope (minimal, dated in-file):** a dated
   header comment + the join-target lines ONLY — measurement
   logic, the refinement-invariance check, the splits census, and
   the entropy computation are untouched; the file-side P-B1
   cross-check still reads `keys-fg-p1b.json`'s own (n, func,
   struct) rows verbatim, unchanged. The diff is audited in the
   lane report (git diff printed, line-by-line).

---

## DATED RESULTS LAYER (2026-11-21; the run landed — first-hand
## execution, PROVISIONAL pending the orchestrator's adjudication
## and the §28 second hand; measured results only, no promotion
## prose)

Run: `run_exp043.py` at 3deeabf (the amended executor), launched
21:52 CET after a ps-audit (no other heavy job running; the one
heavy serial lane), nice 19 (ps reports NI 20), single core, PID
48814, 100% CPU. Wall clock 1,448 s = 23.2 CPU-min (cost ceiling
~35 CPU-min: NOT exceeded, no PARTIAL marker needed; cost
projection ~22 min: accurate). Transcript verbatim:
`run-output-exp043.txt`. Results: `results/exp043-results.json`.

**The frozen bars, transcribed verbatim from the prereg:**
- "gap < 0.1·H(func) ⟹ ARRANGEMENT-DOMINANT regime: the wall
  arrangement carries ≥ 90% of the function's ensemble information;
  walls-first storage formats get a measured information ceiling at
  this scope (CONFIRMED for the F-G storage thread)."
- "gap > 0.5·H(func) ⟹ DECORATION-DOMINANT: walls-first formats are
  information-starved by construction; the 'store the walls,
  decorate cheaply' family is killed at this scope (the H002-P4
  lesson applied prospectively)."
- "Between ⟹ the measured middle, reported as-is, no rounding to
  either story."

**Measured (the 10k pass, both bar sides read):**
- **H(func) = 11.518881 bits; H(arr) = 10.771049 bits; gap =
  H(func) − H(arr) = 0.747832 bits = 6.4923% of H(func)**
  (H(func|arr class) = the conditional decoration entropy, per the
  prereg's chain-rule clause).
- **Against the frozen bars, both ways: 6.49% < 10% ⟹ the
  ARRANGEMENT-DOMINANT bar fires (measured regime verdict:
  ARRANGEMENT-DOMINANT at this scope); the DECORATION-DOMINANT
  bar (> 50%) is far from firing; the middle reading does not
  apply.** The verdict is a MEASURED result at probe grade —
  provisional until the second hand.
- **Falsifier A (ensemble artifact, "< 50 distinct classes"):
  did NOT fire** — arrangement support = 6,399 distinct arr classes
  over 10,000 nets (vs 8,008 distinct func classes; distinct par
  10,000, distinct struct 5,030 from the file). H(arr) is not
  support-limited by the prereg's own guard; the verdict is not
  scoped-down.
- **Falsifier B (refinement-chain violation, "any refinement-chain
  violation → the probe fails loudly"): did NOT fire** —
  same-func ⟹ same-arr holds exactly over all 10,000 nets (PASS,
  0 violations).
- **The join / F2 repair-consistency cross-check: did NOT fire** —
  the executor's independently recomputed func_keys match the
  post-repair column on 10,000/10,000 nets (the repaired machinery
  reproduces the λ97/λ140 repair emissions byte-exactly from the
  LCG stream; recorded as repair-consistency evidence, not a
  FINDING claim).

**Registered secondaries (reported, no bars):**
- **Skip census by type: ZERO skips** — 10,000/10,000 nets built.
  **Executor-skip-set delta vs the sweep's 140 (recorded honestly,
  per the amendment layer): −140, ALL of the sweep's 140 skip nets
  build under the repaired machinery.** Targeted LCG replay of
  all 140 (`skip_delta_replay.py` → `results/skip-delta-exp043.json`,
  12 s): 140/140 built, 0 still skipping, and all 140 computed
  func_keys byte-match the G-140 emitted keys (the main run's join
  had already verified this over the full 10k). The prereg's
  expected-failure case (5/300 slice skips pre-repair) is
  repair-consistent with zero: the skip class was a pre-repair
  machinery artifact, not an ensemble property.
- **Splits census (P3): 535 of 6,399 arr classes carry ≥ 2 func
  classes** (8.4%); size distribution recorded in the results
  JSON (largest carries 24 func classes; 320 classes carry 2);
  5 minimal-pair exhibits with LCG-replay walls + differing terms
  in the results JSON (top exhibit: nets 70 & 125 — identical
  single-wall arrangement, differing term decoration, 2 terms
  each). The decoration is real but carries 6.49% of the
  information — both facts are the measured picture.
- **Singleton fractions:** 91.37% of arr classes and 96.73% of
  func classes are singletons.
- **Per-stratum decomposition: NOT performed** — per the prereg's
  own conditional ("conditional on cheap derivability"), the
  arr-side per-stratum split is not cheaply derivable from the run
  artifacts (per-net arr keys are not stored by the frozen
  executor); no post-hoc strata invented.
- **File-side P-B1 cross-check (recorded, not gated):** 242 file
  func classes split by ≥ 2 struct keys (over the file's own
  non-null rows).
- **Descriptive cross-read (never silently mixed):** the
  full-10,000 H(func) = 11.518881 is a DIFFERENT denominator than
  the D018 rule-(ii) 9,860-survivor census value 11.527528
  (λ140-adjudicated; reproduced byte-exactly by the assembly);
  the difference is the 140 formerly-skipped nets now included
  per the prereg's own H-scope (non-skip distribution), not a
  discrepancy.

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (late night): ACCEPT at probe grade — the measured verdict verified first-hand (H_func two-route, the exhibit rebuilt, the skip-delta confirmed); the FINDING's promotion to H007 awaits the pre-registered SECOND HAND

1. **The amendment discipline verified**: the post-repair column was
   assembled + committed BEFORE the run; it reproduces the
   λ140-adjudicated D018 census numbers byte-exactly (the
   9,860-survivor stratum H_func 11.527527862565071, distinct
   7,923); the diff audit's scope (join target + the splits-census
   pair reads only; measurement logic untouched) is sound — serving
   the known-defective stored column to the splits census would
   have FABRICATED false minimal pairs via the 279 stale keys;
   the repaired-column choice there is correct and disclosed.
2. **The join as a live repair-consistency cross-check: the
   strongest yet** — the executor independently recomputed every
   net's func_key from the LCG stream with the repaired machinery
   and matched the post-repair column on **10,000/10,000** nets:
   a SECOND independent full-corpus recomputation agreeing with
   λ97's emissions (after the sweep grid-route and λ141's join).
3. **H_func verified two-route**: the orchestrator recomputed
   11.518881088757254 from the committed column (Δ 6e-13,
   summation order; distinct 8,008 exact). The gap arithmetic is
   exact: 11.51888108875786 − 10.77104863276721 = 0.74783245599065
   = 6.4922% of H(func) < 10%.
4. **H_arr is single-route (noted honestly)** with strong
   structural cross-checks: the refinement invariant PASS over all
   10,000 (the arr partition is coarser than func — 10.771 <
   11.519; 6,399 < 8,008; the 535 split classes, largest 24) and
   the orchestrator's own arr_key implementation (pinned from the
   prereg's sha256-of-sorted-walls-tuple definition) reproduces
   the 70/125 minimal-pair exhibit first-hand: identical
   arrangement key, different function key — the decoration
   residue made concrete.
5. **The skip-delta confirmed**: 140/140 sweep-skip nets build
   under the repaired machinery, 0 still skipping, 0 func-key
   mismatches vs G-140's emissions — repair-consistent (the udeep
   4→0 pattern at corpus scale).
6. **Falsifier ledger verified**: A not fired (6,399 ≫ 50); B not
   fired (refinement PASS); F1 not fired (exact arithmetic).

**REGISTERED READING (probe grade; promotion awaits the second
hand per this experiment's own prereg)**: the ARRANGEMENT-DOMINANT
bar fires at this scope — the functional-wall arrangement carries
≈93.5% of the function's ensemble information (gap 0.747832 bits
= 6.4923% of H(func)); walls-first storage formats get a measured
information ceiling here; the decoration-dominant branch (>0.5) is
nowhere near firing; the decoration residue is concrete (535/6,399
arr classes split; the 70/125 exhibit type: identical single-wall
arrangement, differing affine terms). Full-10k H(func) 11.518881
vs the D018 9,860-survivor stratum 11.527528 — recorded, never
mixed. The H007 hypothesis record gets its dated result layer at
the second hand's clean landing.
