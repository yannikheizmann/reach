# C20 — exp-020 bias / overfitting / circularity audit

Question: could the exp-020 results be biased, overfitted, or circular?
Checked first-hand in `experiments/exp-020-d3-wall-inventory` on 2026-11-18.

## Verdict

**C20: VERIFIED — no issues found.** The registration was frozen and
committed before the run; probe FAILs were preserved, not silently
fixed; the run's fail accounting is internally consistent and hides
nothing; and the P-C2 regime keys are analytic (derived from the frozen
§4.1 criteria), not fitted to sweep data. One honest observation (not a
flaw) about the E-020-3 pre-run formalization is noted in item 4.

## Evidence per item

### 1. Prediction-before-run — VERIFIED

Commit chronology (all 2026-11-18, `git log --format="%h %cI %s"`):

| commit | time | content |
|---|---|---|
| `27ce43e` | 19:02:20 +01:00 | Registration FROZEN: README.md (474 lines: §0 correction log, witnesses W1–W6, stratum rows S1–S3, predictions P-A0..P-C4), probe outputs runs 1–4, probe_smoke.py. Commit message ends "**NOTHING OF THE REGISTERED SWEEP HAS RUN.**" |
| `371f8ab` | 19:19:30 +01:00 | E-020-3 §4.3 annotation + E-020-4 erratum, pre-run calibrations (calibrate_pred.py ALL_PASS), registered run script run_exp020.py |
| `e14f483` | 19:26:37 +01:00 | Registered run ALL_PASS (6,071 checks / 0 fails), results.json + run-output.txt + analysis.md |

- `git show --stat 27ce43e` confirms the frozen README.md, all four probe
  outputs, and probe_smoke.py were committed together at freeze time
  (6 files, 1010 insertions); the frozen README (verified via
  `git show 27ce43e:...README.md`) already contains W1–W6, the §4.1
  analytic thresholds `ν > (δ−2|w|)/4` and `ν > (δ−2|w|)/2`, and the
  §4.3 predicted wall inventory.
- Witnesses therefore predate the run by ~24 minutes of commit time.
- The run script and its calibration were registered (`371f8ab`)
  BEFORE the run commit (`e14f483`); the run results
  (results.json, run-output.txt) appear only in `e14f483`.

### 2. FAIL preservation — VERIFIED

- `probe-output-run2.txt` exists (committed in `27ce43e`, i.e. preserved
  at freeze, before the run) and contains **6 FAIL lines**:
  `FAIL C f spots` (→ E-020-2), and `FAIL C W4 glued`, `FAIL C W5 glued`,
  `FAIL C S1 glued`, `FAIL C S2 glued`, `FAIL C S3 glued` (→ E-020-1),
  ending with `PROBE: FAIL — diagnose, correct via E-020-N, re-probe
  before any registered run.` Final tally: `checks passed: 257
  failed: 6`.
- `probe-output-run1.txt` also preserved (a ModuleNotFoundError
  traceback — an honest environment failure kept on record).
- Both E-020-1 and E-020-2 are logged in README §0 as append-only
  correction-log entries with mechanism, corrected rows, and explicit
  scope ("P_B, ref_B, f_B, all per-parent tuples, all M values and all
  global tuples were correct as frozen"); nothing was silently edited
  — the failed probe outputs remain in the tree.

### 3. No hiding — VERIFIED

- `results/results.json`: `"fails": []` (empty list).
- The `tally` object contains 17 check families; every one has
  `"fail": 0`. Summing the pass counts: 9+408+9+408+408+816+408+408+
  409+816+408+816+1+3+36+680+28 = **6071**, matching
  `results/run-output.txt` line 21: `checks: pass=6071 fail=0`, ending
  `RUN: ALL_PASS`.
- P-C2's measurability outcome is reported transparently in the same
  output: `keys=27 const-violations=0 changes=91 coincidences=10
  unclassified=0` — the 10 between-key signature coincidences are
  reported as data (README §4.3 explicitly allows and requires this),
  not hidden or reclassified.
- Corroboration: an independent fresh rerun by a previous critic
  (`audits/scratch-critic/e20-a20-fresh-run-output.txt`) reproduced
  6071/0 with identical measurability numbers (266/257/91 changes,
  0/0/0 violations-unclassified), so the ALL_PASS is reproducible
  from the committed scripts.

### 4. Circularity of the P-C2 regime keys — VERIFIED (analytic, not fitted)

- README §0 E-020-3 defines the Part C key class as **"(regime,
  ν-flags)"**, with the regime boundaries and thresholds coming from the
  frozen §4.1 criteria: parent-presence edges δ = ±2|w| (regimes
  neg / int / edge+ / ext), and the external corner-wall thresholds
  ν_d = (δ−2|w|)/4, ν_s = (δ−2|w|)/2 (frozen README lines: "external
  δ>2|w|: c(1,1,1) = 1+[ν>(δ−2|w|)/4]; c(1,1,0) = c(1,0,1) =
  1+[ν>(δ−2|w|)/2]" and "intermediate regime (δ−2|w|)/4 < ν ≤
  (δ−2|w|)/2").
- `run_exp020.py` `keyC(d, nu)` (lines 196–208) matches this exactly:
  `regime = "neg" if d <= -2 else ("int" if d < 2 else ("edge+" if
  d == 2 else "ext"))`; flags `cmp3(nu, 0)`, `cmp3(nu, 1)`,
  `cmp3(nu, (d−2)/4)`, `cmp3(nu, (d−2)/2)`. **The key is a pure
  function of the parameters (δ, ν) — it never reads observed sweep
  signatures**, so it cannot have been fitted to the data.
- The ν=1 flag in every regime (the one extension beyond the obvious
  regime×corner-flags) is analytic: it follows from the frozen §4.1
  global-layer law ("the global layer sees ONLY ν=0 and ν=1 … P_R³ =
  8 / 5 (ν=1)" for ALL δ), and was confirmed pre-run against the
  registered d=2 CIII rows by calibration C5
  (calibration-output.txt: "C5 silent glued stable + global P_R^2
  drop at nu=1: CONFIRMED", committed in `371f8ab` before the run).
- Witness spot-checks against the frozen README: `pc_gl(5,1) =
  (2,5,5,4)` = W4; `pc_gl(5,2) = (7,5,7,4)` = W5; `pc_gl(4,1/2) =
  (4,4,4,4)` = W6 — all match the §4.2 frozen witnesses.
- The P-C2 check itself remains falsifiable: within-key constancy
  (0 violations over 27 keys), and every observed signature change must
  cross a key boundary with a recognized wall label (91 changes, 0
  unclassified). Coincidences are counted, not absorbed.
- **Honest observation (not a flaw):** E-020-3 (committed `371f8ab`)
  re-formalized P-A5/P-B4/P-C2 from "observed locus == predicted set"
  into the "measurability" form *after the freeze but strictly before
  the run*, and it is disclosed in §0 rather than silently applied.
  This is a (disclosed, pre-run) sharpening of the check's
  bite-domains — the wall SET and positions were unchanged, and the
  C-bite checks still verify the specific bite directions
  (edge+ left/right, silent uniform, neg ν=1 B-layer no-op) as hard
  pass/fail data checks (9/9 pass). No circularity: keys and checks
  were fixed in commits that precede any sweep output.

## Verified list

1. Registration (W1–W6, S1–S3, P-A..P-C) frozen and committed
   (`27ce43e`, 19:02) before the run-script registration (`371f8ab`,
   19:19) and the run results (`e14f483`, 19:26).
2. Probe FAILs E-020-1/E-020-2 preserved verbatim in
   probe-output-run2.txt (6 FAILs, committed at freeze); correction
   log is append-only with mechanisms stated.
3. `fails: []` and all-zero fail tally in results.json, consistent
   with `checks: pass=6071 fail=0` in run-output.txt; coincidences
   reported as data; independently reproduced by a fresh rerun.
4. P-C2 regime keys analytic (parameter-only function matching the
   frozen §4.1 criteria ν_d=(δ−2)/4, ν_s=(δ−2)/2 and regimes
   neg/int/edge+/ext); witnesses W4/W5/W6 spot-checked identical
   between `pc_gl` and the frozen README §4.2.

C20: VERIFIED
