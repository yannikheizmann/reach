# Critic audit — exp-021 (REGION-at-d3), 2026-11-18

Per knowledge/CRITIC-PROTOCOL.md: chunked short-prompt envelope; every
chunk finding verified FIRST-HAND by the main agent before acceptance;
re-run/review types only. Whole-task critic launches remain dead in
this environment; the A21 re-run chunk was shell-permission-blocked
(same as A20's .sh wrapper) and was executed main-agent-side step by
step (the proven A20 procedure).

## A21 — re-run byte-identity: PASS (VERIFIED first-hand)

Re-executed `probe_smoke.py` (21 witnesses) and `run_exp021.py` from
the committed frozen code; compared against the committed artifacts
modulo wall-clock only; committed artifacts restored git-clean after.

- probe re-run vs the committed 21-witness reference
  (probe-output-run2.txt): **byte-identical** (ALL_PASS 339/339).
- registered run re-run vs committed run-output.txt: **byte-identical**
  modulo wall-clock (ALL_PASS 18,227/0; 952 nets; 3 canonical objects).
- results.json re-generated vs committed: **identical** modulo
  wall_seconds / per-part seconds.
- Honest note (preserved): A21's first comparison script reported two
  FAILs that were comparison-script defects, NOT reproducibility
  failures: (i) it compared the probe against probe-output.txt — the
  PRESERVED historical 18-witness pre-E-021-1 artifact (291 checks) —
  instead of the current-code reference probe-output-run2.txt; (ii) its
  wall-clock filter missed the ", Ns" tails of the "Part done" lines.
  Corrected comparison: PASS on all three items. The re-run wall times
  differ (Part A 38s→46s) due to CPU contention with the concurrent
  B21 sweep — expected noise, not a datum.
- Honest note 2 (found post-closure by the main agent via the stray
  untracked results/ directory at the repo root): run_exp021.py
  writes its output to the RELATIVE path results/results.json, and
  the A21 re-run was launched from the repo root — so the fresh
  re-run results.json landed at the REPO ROOT, and the A21
  "results.json byte-identity" sub-check as executed compared the
  committed file against itself (VACUOUS). Re-established honestly:
  the stray root copy (wall 153.9 s, matching the re-run stdout) was
  compared directly against the committed
  experiments/exp-021-region-at-d3/results/results.json —
  **identical modulo wall-clock** (verified; preserved as
  audits/scratch-critic/e21_a21_res_rerun.json). The A21 conclusion
  stands, now on a genuinely independent comparison. Operational
  lesson recorded: registered scripts with relative output paths must
  be executed from their experiment directory.

## B21 — independent recompute: PASS (462,882 checks, 0 fails)

Fresh stdlib-only implementation (audits/scratch-critic/
e21_b21_recompute.py), importing NOTHING from the repo: net builders
restated from the frozen spec; walls/pieces/terms via generic-point
sampling (8 values/axis at odd multiples of M/9, on-plane points
skipped exactly) with per-sample masked-form term extraction
cross-checked against a fresh forward evaluation (term(x) == f(x) at
487k sample points); walls via exact-one-bit-differing candidate
patterns; CELLS per-parent k_s (distinct nonzero live forms) and C_s
(sample-witnessed feasible combos + exact vertex-rank feasibility
fallback); registered op/byte models restated. Compared against the
committed rows for ALL 952 nets + the three canonical objects (walls
compared geometrically up to positive scaling via plane_key).

- **Every committed value reproduced**: M, pieces, W, ops/bytes for
  REGION/CELLS/NET, sum_k/sum_c/bytesC — 462,882 checks, 0 fails.
- The ν=−1 dupe class independently reproduced (Σk 4/10, 661/1381) —
  the run-1 mechanism confirmed by a second, mechanism-different
  implementation.
- ν-class byte distributions match exactly: A/B {791: 204, 727: 102,
  661: 102}; C {1771: 68, 1579: 34, 1381: 34}.
- Honest note (preserved): the fresh code's own smoke run caught two
  B21-side bugs BEFORE any verdict — a parent-constraint RHS sign
  error (u ≥ 0 is −r·x ≤ +bb, not −bb) and candidate planes not
  deduped up to positive scaling (breaking single-bit wall detection).
  Both fixed before the verdict run; smoke transcript preserved in the
  session record. The verdict run itself was clean from the start.

## C21 — chronology / no-bias: VERIFIED (0 outstanding FLAW)

Read-only git audit (chunk landed; findings verified first-hand by
the main agent):
- Commit chain linear and as registered: 4f49f82 (registration
  FROZEN) → 73aee09 (run script ONLY, committed before execution,
  219 insertions, no output artifacts) → 69584eb (E-021-1 correction;
  run-1 FAIL artifacts preserved) → d5245e8 (run-2 ALL_PASS).
- README diff 4f49f82→69584eb: 75+/26−, all hunks confined to §0
  (E-021-1 appended), the §3.2 three→four ν-class tables, the three
  §4 witness additions, §5 P-D wording, STATUS. No silent edits of
  any other prediction. run_exp021.py diff is CELLS_BY_NU/nu_class
  only.
- run-1 preservation corroborated first-hand: run-output-run1.txt
  has exactly 238 FAIL lines — 119 nets × {P-D sum_k, P-D bytesC},
  0 lines of any other kind, all at ν=−1 (102/102/34 across
  A/B/C = 51+51+17 nets); results-run1.json: verdict FAIL, 18,227
  checks, 238 fails, and its 119 ν=−1 rows carry the TRUE machinery
  values (A/B (4,4,661)×51 each, C (10,8,1381)×17) — i.e. the
  machinery was right and the registered expectation wrong, exactly
  as E-021-1 records.
- Working tree clean for the experiment directory.

## D21 — prose-vs-rows review: VERIFIED (8/8 claims, 0 FLAW)

Chunk landed; findings verified first-hand (the C-table bit-order
decode independently reproduced by the main agent: sorted walls
[x₃-plane, x₂-plane], idx = 2·b_{x₃}+b_{x₂}, decoding to exactly the
prose mapping 00→0, 10→x₂, 01→x₃, 11→x₂+x₃; 1,088 = 816+272 wall
checks; 1,300,432 routings). Every prose number in analysis.md and
STATE finding 25 matches the committed rows: headline (18,227/0/952/
143.0 s; dim3d 36/115 — D21 also re-derived the check-count
decomposition 408·19+408·19+136·20+3 = 18,227 from the run script),
ops/bytes values and ratios, the ordering flip, the ν-class
distributions (cross-checked against B21's independent output), and
the canonicalization objects. Nuances only, none a flaw: the
"(b₂,b₃)" prose labeling vs the stored key's bit order; exp-018's
"3.1×" vs analysis.md's "3.10×" (same value); the stored median
being the upper-middle element (both middle elements are 36).
Report: audits/scratch-critic/e21_d21_report.md.

## E21 — paper-math review: VERIFIED (8/8 items), 1 real prose flaw
→ E-021-2 (repaired same day)

Chunk landed; every finding verified first-hand. All registered
derivations independently re-derived BY HAND from the frozen builders:
ops_NET 35/48, ops_REGION 14/21, bytes_REGION 202/396, ops_CELLS
36/43, all eight bytes_CELLS values with per-parent table-sum
recounts (11/11/9 and 27/21), the M witnesses (incl. the 1+ν=0 skip),
and the ν=−1 dupe mechanism read directly off the W2 rows. F-5′
labeling honest — necessity stated-not-proved + machine-checked,
sufficiency conjecture-grade + machine-checked at family scale,
edge-touch conjecture-grade; no overclaim.

**Finding (accepted, repaired):** §3.2's non-prism per-parent k
sentence claimed k=2 for "every parent with (s₂,s₃) ≠ (0,0) or
s₁=1" — wrong for parent (1,0,0), where z₃ ≡ 0 is dropped so
k=1 for every ν. Verified first-hand (masked-form recount; B21's
per-parent output concurs). No registered total, table value, or
prediction affected (Σk = 6×2+1+0 = 13 always correct, validated
by run + B21 + E21 recounts). Repaired via append-only §0 entry
**E-021-2** with the corrected sentence; same class as exp-020's
E-020-5 prose erratum. Non-blocking notes: the "1 table index" op
convention is the inherited d=2 registered model (symmetric across
reps, not an error); exp-018's "3.1×" vs analysis.md's "3.10×"
notation. Report: audits/scratch-critic/e21_e21_report.md.

## B21v — independence/soundness review of the recompute: VERIFIED
(5/5 items, 0 FLAW)

Chunk landed; findings verified first-hand (main-agent re-run of the
import grep; the 462,882 = 446,698 + 16,184 = 17×952 decomposition;
and a 12-net stratified re-instrumentation reproducing the fallback
firing rate ≈7.4/net full-run, a caught grid-missed feasible combo,
and min straddle-pairs/wall 28–256, confirming the ≥27 structural
claim). Verdict details:
- INDEPENDENCE confirmed: stdlib-only imports; sampling/witness/
  vertex-rank mechanisms genuinely different from reps3's
  dim3d/gluing/cell machinery.
- Soundness: vertex-affine-rank==3 is an exact full-interior test for
  bounded polytopes; the fallback fired 7,090× over the run and
  recovered 18 grid-missed feasible combos with 0 mismatches vs
  dim3d on ~10k systems; every wall had ≥27 straddling witness
  pairs; plane_key is exact geometric identity (scaling-invariant,
  catches wrong coefficient/constant).
- Numbers reproduce exactly (462,882 checks / 0 fails; ν-class
  distributions).
- Minor QUESTIONs, none blocking: the op/byte cost models are
  restatements (transcription-level — but their FIRST-PRINCIPLES
  derivation was independently hand-verified by E21, so the two
  chunks complement); the fallback shares the triple-intersection
  vertex-enumeration design idea with dim3d (partial-independence
  caveat on those 18 combos only, cross-checked 0-mismatch);
  pieces-as-distinct-terms could not catch a same-term
  disconnected-piece merge (immaterial for these families).
Report: audits/scratch-critic/e21_b21v_report.md.

## Verdict: **AUDIT CLOSED — 0 outstanding FLAW.**

All six chunks VERIFIED/PASS, every finding checked first-hand:
- A21 re-run byte-identity: PASS (probe 339/339; run 18,227/0;
  results.json identical modulo wall-clock; two comparison-script
  defects diagnosed + corrected + preserved; A21 chunk itself was
  shell-blocked → executed main-agent-side, the A20 procedure).
- B21 independent recompute: PASS 462,882/0 — every committed value
  for all 952 nets reproduced by a mechanism-different stdlib-only
  implementation, including the ν=−1 dupe class.
- B21v independence/soundness: VERIFIED (fallback + coverage
  guarantees empirically confirmed).
- C21 chronology/no-bias: VERIFIED (freeze → script → run-1 FAIL
  preserved → E-021-1 → run-2; no silent prediction edits; run-1
  rows carry the true machinery values).
- D21 prose-vs-rows: VERIFIED 8/8 (incl. the C-table bit-order decode
  independently reproduced).
- E21 paper-math: VERIFIED 8/8; ONE real prose flaw found and
  repaired same day via append-only §0 entry E-021-2 (the (1,0,0)
  parent k sentence; no datum/prediction/table value affected) —
  the same class as exp-020's E-020-5, and the second consecutive
  experiment where the paper-math chunk caught a prose-only flaw
  the machine gates cannot see.

The exp-021 registered results and finding 25 stand as recorded.
