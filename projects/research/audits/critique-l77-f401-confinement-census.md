# λ77 (UNIT NINETY-SIX) — exp-040 / FE-P3 second-hand audit:
# F-40.1-CANDIDATE (closed-form arrangement-confinement, fresh universe)

**Date: 2026-11-21. Auditor: λ77, independent adversarial second hand.**
**Binding remit: knowledge/CRITIC-PROTOCOL.md:4811–4841 (line numbers
re-verified against the current tree — the [UNIT NINETY-SIX] block is
intact there); staged launch prompt
audits/lambda77-launch-prompt-STAGED.md (read in full, including the
FLAGGED sign-finding addendum).**

## HEADLINE

**NO CATCH against exp-040. All eight remit points (i)–(viii) executed
first-hand; every expected census number CONFIRMED BY RERUN (not from
the stored record); the fresh-universe falsifier hunt (item vii) fired
0 falsifiers. The flagged cell-wise SIGN FINDING is CONFIRMED first-hand
(exact arithmetic), and its impact assessment is re-verified and STANDS
— no exp-040 result touches the defective machinery.**

**Verdict: ACCEPT. F-40.1-CANDIDATE promotes to REGISTERED (merging
with F-29.6's registered scope), per the remit's landing rule.**

---

## (i) Closed-form derivation + verbatim check — VERIFIED

Re-derived from the registered statement
(experiments/exp-040-arrangement-confinement-closedform/PREREGISTRATION-FE-P3.md:30–48
and README.md:8–14): the u₁ kink line is where u₁'s argument crosses 0,
i.e. w·x₁ + δ = 0; the z-row kink line of zᵢ at first-layer pattern s is
where W₁[i]·diag(s)·(W₀x + b₀) = 0, i.e. (W₁·diag(s)·W₀)x +
W₁·diag(s)·b₀ = 0; both nets contribute their own lines; moving = a line
whose normal (l₁,l₂) is shared by another line at a different offset l₃.

- Code check: `closed_lines`
  (experiments/exp-040-arrangement-confinement-closedform/run_exp040.py:63–81)
  is VERBATIM `audits/scratch-l66b/audit67_census.py:35–53` — the only
  diff is the docstring (provenance note); the executable code is
  character-identical (unified diff executed, machine-checked).
- The u₁-line hardcode `(W0_[0][0], F(0), b0_[0])` sets the x₂
  coefficient to 0 by assumption — adversarially checked against the
  net family: `net_wnu`
  (experiments/exp-013-nu-family-phase-diagram/run_exp013.py:37–44)
  always builds W₀ = [[w, 0], [0, 1]], b₀ = [δ, 0], so the assumption is
  guaranteed for every net in the universe. The z-row formula is the
  general one and needs no assumption.
- My OWN independent implementation of the statement (group-by-normal,
  written from the README text, not copied —
  audits/scratch-l77/rerun_census.py `closed_moving`) produced moving
  sets IDENTICAL to the stored `clean_records` entry strings for all
  2,405 changed entries (see (ii)).

## (ii) The census rerun — ALL FOUR EXPECTED NUMBERS CONFIRMED

Full independent rerun (audits/scratch-l77/rerun_census.py →
audits/scratch-l77/rerun-output.txt; frozen exp-029 machinery imported
verbatim; my own universe construction, PIN-3a filter, moving-set
function, census and control loops; serial, single-threaded, exact
Fractions; 54 s):

- **101 clean crossings** ✓ (expected 101)
- **40 boundary artifacts** ✓ (expected 40)
- **2,405 changed entry-occurrences, 2,405 pass, 0 falsifiers** ✓
  (expected 2405 / 0) — per class: dims1 146/146, paths(A-side)
  845/845 — all 845 A-only —, B-only 893/893, fd 521/521
  (146+845+893+521 = 2405 ✓)
- My per-record, per-entry comparison against the stored
  `results-e040.json` `clean_records` (keys, kinds, s, t, pass flags,
  and the moving-line lists as strings): **0 differences over all 101
  records / 2,405 entries.**

Verdict line matches run-output.txt:12–24. No deviation to report.

## (iii) PIN-2a redraw logic + freshness assertions — VERIFIED

Replicated the §2 LCG stream (prereg:50–69; run_exp040.py:127–179):

- **k=8: exactly 1 redraw; the first draw is (w,ν) = (−1/2, 1/3)** —
  an exp-030 combo, matching the PIN-2a note in run_exp040.py:11–13
  verbatim.
- **k=34: exactly 1 redraw; the first draw is (2, 3/2)** — an exp-029
  fam pair.
- No other collisions; 141 member crossings over 40 distinct pairs;
  final 40 pairs asserted disjoint from the 24 exp-029 fam (w,ν) pairs
  (parsed from results-e029.json fam names) and the 16 exp-030 combos
  (WS × NUS grid verified against
  experiments/exp-030-wall-carrier-outofsample/run_exp030.py:69–70).
- Freeze order verified by git: prereg commit c84e863 and PIN-3a layer
  5d40bc0 both precede the run-artifacts commit 6adcc67.

## (iv) Clean-crossing filter (PIN-3a) — the 40 exclusions are genuine

Recomputed all 141 crossings and the PIN-3a filter
(run_exp040.py:230–243, prereg dated layer 142–166). My 40 excluded
records are **byte-identical to the stored `boundary_artifacts`**
(lists, walls_in_interval, endpoint_on_wall). Classification:

- **2 tie-overshoot cases** (dcross lands ON a wall), e.g. k=3:
  w=−11/6, ν=11/6, δ=0 ties at ±11/3, target 11/3, dcross = 22/3 — on
  the third wall (exactly the prereg's hand-checked example pattern);
  walls-in-interval [11/3], endpoint_on_wall True.
- **38 clustered multi-wall cases** (open interval contains ≥2 walls:
  36 with 2 walls, 2 with 3 walls), e.g. k=4: δ=0 → dcross 22/3,
  interval contains both 11/3 and 17/3.
- No unclassifiable exclusion; no record silently dropped.

## (v) Robustness layers — re-derived and re-run, both CONFIRMED

- **Superset direction:** my rerun recomputes the deep_path-derived
  moving set per entry (independent reimplementation of the monitor
  logic, run_exp040.py:84–98): **316/2,405 closed≠deep mismatches**
  ✓, and **0 non-superset failures** — closed ⊇ deep everywhere, none
  incomparable ✓.
- **Nature of the 316 (exhibited):** they sit on exactly 30 distinct
  (record, parent) pairs, all at the parents where the A-side net's
  deep-path trans map omits the parent (per-net check: net's trans
  lacks s in all 30; net_x's has it) — the closed form emits that
  net's z-row line anyway, so deep misses the normal-pair (2 extra
  z-row lines per pair, 60 in total; all extra lines are z-row, none
  u₁). This matches README.md:30–35's mechanism claim exactly
  (audits/scratch-l77/superset_nature.py).
- **The harder test:** re-running the adjacency test with the SMALLER
  deep-path moving sets: **2,405/2,405 pass, 0 fails** ✓ — the
  confirmation is not an artifact of the superset prediction.
- Attribution reproduced identically: u₁ 1,749 / both 544 / zrow-only
  112 ✓ (README.md:39–43); the zrow-only core is the same 112 under
  both predictions.

## (vi) Base-rate controls — recomputed exactly

- Unchanged path entries: **710/794 = 0.8942** ✓
- Unchanged dims1 entries: **174/202 = 0.8614** ✓

Both LOWER than the in-cohort 0.9837/0.9713 (prereg §6 context,
lines 122–125) — the honesty constraint (README.md:44–47) is satisfied
and the separation claim is accurate.

## (vii) Fresh-universe falsifier hunt — 0 FALSIFIERS (law survives)

Built a genuinely new universe (audits/scratch-l77/hunt_fresh.py →
hunt-output.txt): **seeds 1000k+91037, k=1..60** — a seed family
disjoint from every recorded convention (1000k+7, 1000k+70007,
1000k+80009); same nonzero draw rule; drawn pairs asserted disjoint
from exp-040's 40 recorded pairs (3 collisions found and redrawn:
k=22 (2,−1/2), k=43 (−1,−2), k=52 (1,1)), exp-029's fam pairs, and
exp-030's combos.

**Result: 211 members / 60 new pairs → 144 clean crossings, 67
boundary; 3,543 changed entry-occurrences, 3,543 pass, 0 FALSIFIERS.**
No refutation found; F-40.1 survives an out-of-cohort universe that
the executor never touched. (A falsifier would have been a SUCCESS
for the audit — none fired; exhibits would have been in
hunt-output.txt.)

## (viii) Executor erratum — data identity VERIFIED

- run-output-1.txt vs run-output.txt differ ONLY in: timings, the
  printed total line (1512 vs 2405 — 1512 = 146+845+521, i.e. the
  B-only 893 omitted from the PRINTED total only), and the monitor
  denominator on the same 316 (machine diff executed).
- results-e040-1.json vs results-e040.json: all data fields
  (universe, census, falsifier_count, falsifiers, controls,
  attribution, histograms, parent_kind, circularity_mismatches,
  boundary_artifacts) **identical**; only changed_total/pass_total
  differ (1512→2405) exactly as the erratum states
  (README.md:49–60). The §6 verdict was computed over all 2,405 in
  both runs (falsifier logic per run_exp040.py:213–227 never excluded
  B-only).

---

## FLAGGED ITEM 1 — the cell-wise restriction SIGN FINDING: CONFIRMED

**The sign-drop claim is TRUE, confirmed first-hand by source
inspection AND exact-arithmetic reproduction**
(audits/scratch-l77/signcheck.py → signcheck-output.txt):

- `r37._restrict_atom`
  (experiments/exp-037-k3full-library-census/run_exp037.py:99–134) uses
  the factor sign `s` ONLY in the activity test (line 121:
  `if s * sigma[lidx[frm]] <= 0: return None`) and builds the cell
  polynomial from the RAW (a1, a2, c) (lines 123–133) — never
  multiplying by `s`.
- The true cell value of an active factor is `s*l`:
  experiments/exp-028-hinge-expansions/run_fc1.py:220–223 (`kind "s"`:
  `v = a["s"] * (a1*x1 + a2*x2 + c); return v if v > 0 else 0`) and
  run_exp037.py:85–86 (`t1 = s * (a1*x1 + a2*x2 + c)`).
- **Minimal counterexample (exact):** atom kind "s", form
  (0, 1, 5/6), s = −1, on the cell {x₂ < −5/6}: at probe (0, −2) the
  registered restriction evaluates to −7/6 while the direct atom value
  is +7/6 — the restriction is the NEGATIVE of the truth.
- **On rand13's own arrangement:** the same atom, at the centroid
  probe of a realizable active cell of rand13's library arrangement:
  polynomial −63/32 vs direct +63/32. Reproduced.

## FLAGGED ITEM 2 — impact assessment re-audit: STANDS

- **Inheritance confirmed:** exp-038b's `cellwise_verify_fast`
  (experiments/exp-038-dualpair-forms-census/run_exp038b.py:193–229)
  calls `r37._restrict_atom` verbatim at line 219 (and
  run_exp038b.py:299 monkey-patches it into r37.cellwise_verify).
- **exp-037 rescue supports (deterministic replay of the exact
  ladder→clean_x→cellwise path, run_exp037.py:210–235, 273–274):**
  - rand13: support = constant + two s=+1 singles (coefficients
    −4/9, −22/9, −2/3) — ALL-POSITIVE-SIGN ✓; cellwise 35 cells,
    **0 bad under BOTH conventions** (unsigned r37-frozen and my
    signed variant) ✓.
  - rand28: support = constant + two s=+1 singles (−10/9, −10/3,
    −5/9) — ALL-POSITIVE-SIGN ✓; cellwise 33 cells, **0 bad under
    BOTH conventions** ✓.
  On all-positive-sign supports the unsigned restriction coincides
  with the true one — the recorded PASS verdicts are correct facts,
  exactly as claimed in
  audits/FINDING-2026-11-20-restriction-sign-drop.md:32–41.
- **exp-038b certificates:** per the staged prompt I did NOT re-verify
  the 28 certificates (λ74's concurrent remit — no duplication); I
  verified the operational-risk claim instead: run_exp038.py:178–191 —
  on a cell-wise False the witness-point DIRECT-evaluation falsifier
  extraction runs, and an empty extraction breaks with
  UNRESOLVED-NORATIONALFALSIFIER (no hang, no false RESCUED claim) —
  read first-hand, matches the finding's addendum
  (FINDING-2026-11-20-restriction-sign-drop.md:80–95).
- **The general hazard stands** (finding §"Why the recorded verdicts
  stand", item 3): for supports with negative-sign atoms the
  registered machinery is convention-defective (false negatives AND
  false positives possible). This is already recorded; exp-047's
  signed machinery is the registered fix.

## FLAGGED ITEM 3 — exp-047's signed fix + cross-validation gates: PASS

- `_restrict_atom4`
  (experiments/exp-047-fcp4-k4-census/run_exp047.py:186–234) applies
  the sign at line 223 (`a1, a2, c = s * a1, s * a2, s * c`), with the
  sign-fix provenance documented in-line (lines 215–222); the unsigned
  variant (`_restrict_atom4_unsigned`, lines 237–240) is kept ONLY for
  the comparison record, never for adjudication ✓.
- **`run_exp047.py --crossvalidate` executed first-hand — ALL GATES
  PASS** (gates at run_exp047.py:360–446):
  - GATE A: rand13 K≤2 expansion passes the SIGNED degree-4 check —
    35 cells, 0 bad, same cell count as the degree-3 machinery ✓
    (and matches my own independent replay above).
  - GATE B: the deliberately-perturbed candidate FAILS — 35 bad in
    both machineries ✓.
  - SELF-TEST S: signed MONOS4 restriction polynomials agree with
    direct evaluation for all four kinds s/p/t/q (5 cells each) ✓.
  - COMPARISON C: the verbatim-unsigned variant ALSO passes on
    rand13 (support {('c',(1,)): 1, ('s',(1,)): 2} — the
    all-positive-sign accident demonstrated, not machinery
    correctness) ✓.

---

## Residual notes (non-gating, recorded for honesty)

1. The stored `parent_kind` statistic ({s0active: 1244, s0inactive:
   1161}, results-e040.json) is the one reported number I did not
   independently recompute; the moving-set position/normal histograms
   ({2:1749, 4:656} / {1:1749, 2:656}) follow mechanically from the
   per-entry moving sets, which I verified identical entry-by-entry.
   parent_kind is a reported attribution split, not a §6 gate.
2. `touches` (exp-029 run_exp029.py:222–228) returns False for a
   zero-normal (degenerate) "line"; this can only deflate pass rates,
   never inflate them — soundness of the 2,405/2,405 is unaffected.
3. My item-(vii) hunt used the same net family / wall law / census
   conventions as the prereg (the remit pins "same nonzero rule"); it
   is a fresh-instance test, not a new convention.

## Adjudication request

All eight remit points verified first-hand; the flagged sign finding
confirmed with its impact assessment intact and exp-047's fix
cross-validated. **Recommendation: ACCEPT — register F-40.1 (merging
with F-29.6's registered scope).** No catch to re-verify beyond the
already-recorded sign finding (which exp-040 does not touch: exp-040
uses no cell-wise restriction machinery — its prediction is the
closed-form line set and its test objects are the frozen exp-029
region machinery).

**Audit compute: rerun 54 s + superset-nature pass + fresh hunt 5 s +
sign-checks + exp-047 crossvalidate; all serial, single-threaded, exact
Fractions. All auditor scripts and outputs preserved under
audits/scratch-l77/ (rerun_census.py, rerun-output.txt,
superset_nature.py, hunt_fresh.py, hunt-output.txt, signcheck.py,
signcheck-output.txt).**
