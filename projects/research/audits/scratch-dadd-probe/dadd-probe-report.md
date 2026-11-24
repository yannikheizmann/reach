# DADD coincidence-stratum probe — does the struct_key engine match tropics?

- **Remit**: minutes-scale probe deciding whether the e3/e4 DADD machinery
  (`build_dadd_full` + path enumeration = `deep_path_data`, the engine behind
  `e22.struct_key(e15.structure(net))`, FG-P1b / exp-039) has its own
  coincidence-stratum bug, or whether it matches tropics (the registered
  correct gluing machinery) on coincidence-stratum [2,2,2,1] nets.
- **Status**: FINAL-CANDIDATE (probe complete; PROVISIONAL until orchestrator
  adjudication). No state changes, no CRITIC-PROTOCOL registration, no git
  commits.
- **Blast radius if DADD is buggy**: FG-P1b's struct_key column; the
  adjudicated H005 obituary's surviving struct-ordering leg; exp-043's
  recorded P-B1 cross-check.
- **VERDICT: DADD-MATCHES-TROPICS** — 1,229 nets checked (every λ92
  coincidence-stratum candidate + all 140 assert-skips + 50 controls),
  **0 mismatches, 0 errors**, with a mutant positive control proving the
  checks fire on exactly the bug classes in scope. Total runtime 20.4s
  (+ ~35s self-test; single process, nice 19).

## Sections

1. Machinery chain and what "DADD" denotes here
2. Comparison criterion (stated BEFORE running)
3. Candidate lists and control sample
4. Results
5. Verdict
6. Implications for H005 struct-ordering leg and FG-P1b struct_key column
7. Runtime and compute policy
8. Appendix: commands, outputs, files

## 1. Machinery chain (first-hand)

- `e22.struct_key(e15.structure(net))` (exp-039
  `experiments/exp-039-fg1-entropy-headroom/fg_p1b_struct_entropy.py:98`)
  hashes: dims1 for all level-1 states, path dims for all (s,t), the FD set,
  and the FD terminal merge partition (`exp-022-general-unit-walls/probe.py:67-83`).
- `e15.structure` (`exp-015-admissible-sign-census/run_exp015.py:87-99`) =
  `deep_path_data` output reshuffle: `dims1`, `paths[(s,t)]["dim"]`, `fd`,
  `terms` (FD terminal state keys), `trans0`, `raw`, `fdk2`.
- `deep_path_data` (`exp-007-deep-frontier/run_exp007.py:39-70`) =
  `e3.build_dadd_full(net)` (`exp-003-gauge-canonicity/run_exp003.py:106-146`,
  per-level feasibility via `rp.feasible2d`, pilot-001
  `run_pilot.py:135-149`) + per-path `e4.dim2d` (`exp-004-…/run_exp004.py:36-63`),
  box = `rp.box_constraints` = [−2,2]² (pilot-001 `run_pilot.py:18,125`).
- Tropics reference (`exp-017-tropical-sizes-probe/tropics.py:64-138`):
  `masked_forms_direct` (parameter-direct level-2 forms) + `subset_cells`
  (dim-2 sign-combo cells over distinct live forms, term = Σ w_j·form_j) +
  `net_outw`. λ92 verified tropics GLUES stratum cells correctly;
  reps.build misses walls there (λ92, `audits/scratch-l92/`).
- DADD "term" for a path (s1,t) = terminal state key
  `levels[1]["trans"][(k2,t)]`; its affine output function is
  `levels[2]["sigmas"][term]` = the output-layer sigma after masking by t.
  For census nets (output bias b3 = 0, verified per net) this must equal
  the tropics cell term exactly.

## 2. Comparison criterion (STATED BEFORE RUNNING — unchanged)

Box = [−2,2]² on BOTH sides (tropics cells computed on the DADD box; the
λ92 certified box is a tropics-side convenience, not needed for a common-box
equality). DADD side = verbatim `e15.structure(net)` + `deep_path_data(net)`.

Checks (any mismatch = a DADD bug witness):

- **C1 path→cell term equality**: every DADD FD path (s1,t) maps (via its
  t-bits on the distinct live forms) to a tropics FD cell, and the DADD
  term's affine function equals the tropics cell term exactly (Fractions).
  Kinds: `path-without-cell`, `dup-bit-conflict`, `term-inequality`.
- **C2 coverage (missing-region detector, the λ92-analog)**: every tropics
  FD cell is hit by ≥1 DADD FD path. Kind: `cell-uncovered`.
- **C3 interior net_eval (independent of tropics AND of dim2d)**: for each
  DADD FD path, the exact vertex-average point of the path region
  (pairwise-intersection vertices; for a bounded dim-2 polygon the
  vertex average is strictly interior — proven in probe docstring) must
  show the strict (s1,t) sign pattern directly from parameters, and
  DADD-term(x) must equal `reps.net_eval(net, x)` exactly.
  Kinds: `no-vertices`, `not-interior`, `pattern-violation-*`,
  `net-eval-mismatch`.
- **C4/C8**: FD parent ⇒ ≥1 FD path (`fd-parent-without-paths`); FD parent
  with live rows ⇒ ≥1 tropics FD cell (tropics-side anomaly, reported
  separately).
- **C7' grid sweep** (15×15 interior quarter-points; sound-by-construction,
  zero false positives, incomplete): a strict-sign witness at a parent with
  dims1 ≠ 2 → `grid-parent-dim-wrong`; a strict-sign witness of a pattern
  DADD does not claim FD → `grid-path-dim-wrong`.
- **C9 exact demoted/missing-path check**: for every pattern at an FD
  parent that DADD does NOT claim FD: region nonempty but absent from
  `trans` → `trans-missing-nonempty-path` (feasible2d false-negative);
  region with a strict-interior witness → `path-dim-wrong` (dim2d
  false-negative).
- **C9b monotonicity**: path dim > parent dim → `path-dim-exceeds-parent`.
- **C10 trans-vs-dims1**: `(key1,s) ∈ trans` ⟺ `dims1[s] ≠ None`
  (feasible2d vs dim2d nonemptiness cross-validation) →
  `feasible2d-dim2d-conflict`.
- **C11**: `e15.structure(net)` must be exactly the `deep_path_data`
  reshuffle → `structure-pd-divergence`.
- **C12**: machinery sig2 (carried state) equals parameter-direct
  `masked_forms_direct` on every trans parent (tropics' own
  cross-validation, `tropics.py:176-188`) → `sig2-mismatch`.

Pattern-neutral rows (identically-zero level-1 rows — the P2b signature —
and zero masked forms) are handled as None-bits in all sign checks; a
first implementation demanding strict signs there produced 172 false
`pattern-violation-level1` flags, exactly one per P2b net, all traced to
the CHECKER (P2b rows have preactivation ≡ 0; relu(0)=0 is bit-neutral).
The checker was fixed and the run restarted from scratch; the false flags
are not evidence about DADD.

## 3. Candidate lists and control sample

- Lists recomputed VERBATIM from probe_l92.py Phase-D logic (λ92's JSON
  stores counts only): scan counts match λ92 exactly —
  rb2 = 828 (A==B 161, A!=B 683), lvl1 = 375 (P2a 203, P2b 172), skips 140
  (probe output line `[D] … MATCH`).
- Candidate union = rb2 ∪ lvl1 ∪ skips = **1,179 nets** (rb2∩lvl1 = 24;
  every skip is in rb2∪lvl1: 85 lvl1, 60 rb2, 0 in neither).
- ALL list members checked — no sampling needed (20.4s total).
- Control: 50 random non-flagged nets, `random.Random(20261121).sample`.
- Ordering: skips first, then P2a, rb2-AneB, P2b, rb2-AeqB.

## 4. Results

**1,229 nets checked (1,179 candidates + 50 controls): 0 mismatches, 0
errors.** (`dadd-probe-results.json`):

| class | n | mismatches |
|---|---|---|
| skip (reps.build assert-fails) | 140 | 0 |
| P2a (level-1 coincident rows) | 203 | 0 |
| P2b (level-1 zero row, zero bias) | 172 | 0 |
| rb2 A==B (regime-B skip-candidates) | 161 | 0 |
| rb2 A!=B (regime-B W-candidates) | 683 | 0 |
| control (non-flagged) | 50 | 0 |

Execution counters (positive control that the checks actually ran):
6,452 FD paths, each with C1 exact term comparison AND C3 exact
net_eval comparison at a strict-interior rational point; 5,510 tropics FD
cells all covered (C2); 9,324 exact demoted-path checks (2,357 nonempty
regions, 0 wrongly demoted); 9,827 monotonicity checks; 4,596 sig2
cross-validations; 4,916 trans-vs-dims1 nonemptiness comparisons;
256,327 grid strict-sign witnesses, all consistent; 1,229
structure-vs-pd comparisons.

Worked example (net 17, P2a: proportional W1 rows, kappa = −1/2; the same
net on which reps.build has 14 grid failures per λ92):
- FD path s1=(0,1), t=(0,0)/(0,1)/(1,1): DADD term = tropics cell term,
  e.g. ((1,1),1) at x=(1/8,1/8): DADD term(x) = 5/4 = net_eval(x).
- FD path s1=(1,0), t=(1,0): DADD term ((−4,−4),4) = tropics cell term;
  at x=(4/3,4/3): −20/3 = net_eval(x).
- Note two distinct FD paths at one parent sharing one term (t=(0,1) and
  t=(1,1) at s1=(0,1)) — the FD terminal merge partition component that
  struct_key hashes — is exactly the glued-region semantics tropics
  certifies and reps.build misroutes on this very net.

All ten λ92 grid-fail nets (968, 3906, 7843, 8831; 17, 1966, 3786, 5287,
6334, 8590) are in the checked set and clean on the DADD side — the
expected dissociation if the λ92 bug lives in reps.build's gluing, not in
DADD.

**Mutant positive control** (`selftest_mutant.py`, PASS): injecting
DADD-stratum-bug mutants into `build_dadd_full`'s output on four stratum
nets (17, 968, 5287 P2a/rb2-AneB; 44 P2b):
- M1 drop a load-bearing level-2 trans joint → `cell-uncovered` +
  `fd-parent-without-paths` + `grid-path-dim-wrong` +
  `trans-missing-nonempty-path` on all 4 nets;
- M2 shift terminal-sigma bias → `term-inequality` + `net-eval-mismatch`
  on all 4;
- M3 drop level-1 trans → `feasible2d-dim2d-conflict` +
  `grid-path-dim-wrong` on all 4;
- M0 identity → clean on all 4.
(A variant of M1 dropping the last-sorted trans entry was silent on 2 of
4 nets: that joint was feasible-but-nowhere-full-dim, i.e. semantically
void for FD semantics — non-FD path dims are fingerprint material only,
on which tropics has no opinion. The load-bearing variant fires.)

## 5. Verdict

**DADD-MATCHES-TROPICS (certified clean on the coincidence stratum).**
Every λ92 candidate (regime-B proportional-distinct level-2 masked forms;
P2a/P2b level-1 coincidences; all assert-skip nets), all 6,452 FD paths:
path sets, dims, FD sets, terminal partitions and every FD term agree
with the registered tropics semantics, and every FD term is independently
confirmed against raw net evaluation at exact interior points. Scope
caveats (honest): (i) checks ran on the common [−2,2]² box (DADD's own
box; tropics' certified box is a superset convenience); (ii) C7'/C9 are
exact for what they witness but the stratum-nets universe is the 10k
census stream, not all [2,2,2,1] parameter space; (iii) non-FD path dims
are validated only for monotonicity and grid-witnessed consistency, not
against tropics (tropics has no non-FD-path semantics); (iv) dim2d is
shared by both sides — the independent guards against a dim2d bug are
C3 (interior + net_eval), C7' (grid), C9 (strict-interior witness) and
C10 (feasible2d-vs-dim2d cross-validation), all of which passed.

## 6. Implications

- **H005 struct-ordering leg: survives.** The DADD engine behind struct_key
  is clean on the coincidence stratum; the λ92 defect remains confined to
  reps.build's wall/adjacency extraction (the func-side machinery).
- **FG-P1b struct_key column: fit for use on the census stream.** No
  stratum-induced corruption of dims1/paths/fd/terms was found; the
  recorded struct_keys over the 10k stream remain semantically valid.
- **exp-043's recorded P-B1 cross-check: unaffected** for the same reason.

## 7. Runtime and compute policy

- Main run: 20.4s wall, single process, `nice -n 19` (one concurrent
  minutes-scale job at launch, exp-042 — same policy as λ92's launch).
- Self-test: ~35s (machinery load dominates). Everything minutes-scale;
  no sweeps beyond the registered 10k stream, no reps.build batch, no
  certified-box grids.

## 8. Appendix: commands, outputs, files

- Probe: `audits/scratch-dadd-probe/dadd_probe.py` →
  `dadd-probe-records.jsonl` (per-net), `dadd-probe-results.json`
  (summary + execution counters). Run:
  `cd audits/scratch-dadd-probe && nice -n 19 python3 dadd_probe.py`
  → `DONE: 1229 checked, 0 with mismatch, kinds={}, errors=0`.
- Self-test: `audits/scratch-dadd-probe/selftest_mutant.py` →
  `selftest-mutant-results.json`; final line `SELFTEST-PASS`
  (failures: []).
- λ92 inputs read: `audits/scratch-l92/probe_l92.py` (stream + scan
  logic, lines 116-168, 486-522), `probe-l92-results.json`,
  `probe-l92-output.txt` (line 21-23 counts), and
  `experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json` (skip list).
- Frozen machinery files read (unmodified): exp-003 `run_exp003.py`
  (build_dadd_full), exp-004 `run_exp004.py` (dim2d), pilot-001
  `run_pilot.py` (BOX/feasible2d/box_constraints), exp-002b
  `run_exp002b.py` (state_key/unit_cons_from_state/transition), exp-007
  `run_exp007.py` (deep_path_data), exp-015 `run_exp015.py` (structure),
  exp-017 `tropics.py` (reference semantics), exp-018 `reps.py`
  (net_eval), exp-022 `probe.py` (struct_key), exp-029
  `run_exp029.py` (loading idiom, lines 99-127), exp-039
  `fg_p1b_struct_entropy.py` (struct_key census line 98).

---

# ORCHESTRATOR ADJUDICATION — ACCEPT (2026-11-21 late; first-hand)

Verified first-hand by the orchestrator before acceptance:
1. Mutant positive control re-run: SELFTEST-PASS with the injected
   bug classes firing the expected check kinds (missing-trans /
   wrong-terminal-sigma / missing-l1-trans → the exact failure
   categories; identity mutant clean). The checks demonstrably fire —
   this is NOT a vacuous negative.
2. Records re-read: 1,229 = 1,179 candidates + 50 controls; scan
   counts byte-equal to λ92's (rb2 828 = 161 A==B + 683 A!=B;
   lvl1 375 = P2a 203 + P2b 172; skips 140, all inside the union);
   all 10 λ92 grid-fail nets (17, 968, 1966, 3786, 3906, 5287, 6334,
   7843, 8590, 8831) present and unflagged — including net 17, where
   DADD's glued-region semantics are exact where reps.build misroutes.
3. Execution counters confirm the checks ran (6,452 exact term
   compares + 6,452 exact net_eval compares + 9,324 demoted-path
   checks + 256,327 grid witnesses).
4. The P2b false-flag episode (checker bug, bit-neutral zero row)
   was correctly diagnosed and the run restarted clean — the honest
   handling.

VERDICT CONFIRMED: **DADD-MATCHES-TROPICS on the coincidence stratum**
(0 mismatches; scope caveats as stated in §2: common box, census-stream
universe, dim2d shared with independent C3/C7'/C9/C10 guards — all
passed).

REGISTERED CONSEQUENCES:
- The λ92 defect is now CONFIRMED CONFINED to reps.build's gluing —
  both independent builders (tropics by λ92's own analysis; DADD by
  this probe) handle the stratum correctly. The R1+R3 repair's target
  semantics are doubly cross-referenced.
- H005's struct-ordering leg: CERTIFIED CLEAN end-to-end (DADD clean
  here + the orchestrator's exact func-side pencil bound ±0.071/±0.30
  bits). The obituary is airtight pending the sweep's registered
  recompute.
- FG-P1b's struct_key column: FIT FOR USE on the census stream.
- exp-043's P-B1 cross-check: unaffected.
- The skip-class containment (all 140 skips ⊂ rb2∪lvl1) strengthens
  λ92's stratum characterization.
