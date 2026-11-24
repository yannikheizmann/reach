# A17 audit — exp-017 re-run + independent D4 recount

Date: 2026-11-18. Auditor: independent critic subagent (chunk A17 only).
Repo: `/Users/yannikheizmann/github/research`; experiment dir:
`experiments/exp-017-tropical-sizes-probe/`. No git operations performed.

---

## 1. probe_smoke.py re-run

Command (exactly as specified):

```
cd .../experiments/exp-017-tropical-sizes-probe && python3 probe_smoke.py > /tmp/a17-probe.txt 2>&1; echo EXIT=$?
```

Observed: `EXIT=0`.

Checks on `/tmp/a17-probe.txt`:

- Last line (`tail -n 1`) is exactly:
  `VERDICT: ALL_PASS -- corrected tables confirmed; freeze and proceed to the registered run` ✓
  (matches the required ending line verbatim, including the `--`).
- `grep -c "PASS"` → **854** (expected 854 ✓).
  Breakdown for transparency: 853 lines beginning with `PASS` (the individual
  check lines) + 1 line containing the substring `PASS` in `ALL_PASS` (the
  verdict line itself) = 854. A plain substring count therefore reproduces the
  expected 854 exactly.
- `grep -c "FAIL"` → **0**. No FAIL lines anywhere.
- Probe semantics verified in source (`probe_smoke.py` lines 269–275): the
  script prints `VERDICT: ALL_PASS ...` only when the `FAILS` list is empty,
  and exits 1 with a FAIL verdict otherwise. So EXIT=0 + ALL_PASS ⇒ every
  internal check passed.

## 2. run_exp017.py re-run and comparison with committed run-output.txt

Command (exactly as specified):

```
cd .../experiments/exp-017-tropical-sizes-probe && python3 run_exp017.py > /tmp/a17-run.txt 2>&1; echo EXIT=$?
```

Observed: `EXIT=0`.

Checks on `/tmp/a17-run.txt`:

- `grep -c "FAIL"` → **0 FAIL lines** ✓.
- VERDICT line present (line 23 of 24), byte-identical to the committed file's:
  `VERDICT: ALL_TABLE_CHECKS_PASS (P-A/P-B/P-C exact; P-E chain holds; P-F holds; P-D' adjudicated -- see census report)`
  **Note (QUESTION-level, spec phrasing, not a repo flaw):** the file does not
  *literally* end with the VERDICT line; the literal final line is the
  informational `results written: results/results.json`. This is inherent to
  `run_exp017.py` (verdict printed at lines 397, then results.json written and
  the final print at the end of `main()`), and the committed `run-output.txt`
  has the identical structure (VERDICT at line 23, `results written` at line
  24). The expected verdict line is present verbatim; nothing is wrong with
  the repo, and the committed reference behaves the same way.
- Six-net tuple lines (`D1:`, `D1p:`, `D2:`, `D3:`, `D4:`, `D5:`), extracted
  from both files with identical regexes and `diff`ed: **IDENTICAL** (empty
  diff). The six lines, common to both files:

  ```
    D1: ('4', '1', '4', '4', '8', '2', '4') f_R2=4 Q_R2=1 ref_R2=4 M=5
    D1p: ('4', '1', '4', '4', '8', '2', '4') f_R2=4 Q_R2=1 ref_R2=4 M=2
    D2: ('4', '1', '4', '4', '7', '2', '4') f_R2=4 Q_R2=1 ref_R2=4 M=5
    D3: ('4', '1', '4', '4', '13', '2', '4') f_R2=4 Q_R2=1 ref_R2=4 M=5
    D4: ('2', '1', '2', '2', '4', '2', '4') f_R2=4 Q_R2=1 ref_R2=4 M=9
    D5: ('1', '1', '1', '1', '6', '2', '1') f_R2=1 Q_R2=1 ref_R2=1 M=4
  ```

- Stronger check (beyond the required six lines): full-file `diff` of
  `/tmp/a17-run.txt` vs committed `run-output.txt` shows the ONLY differences
  are three timing lines (`grid done (...)`, `six done (...)`,
  `total elapsed: ...` — 24.5 vs 23.9 s, 24.8 vs 24.1 s, 29.0 vs 28.3 s). All
  substantive content (every table-check line, the P-D' census lines, P-E/P-F
  OK lines, strictness dict, verdict) is byte-identical.
- Run semantics verified in source (`run_exp017.py` lines 391–397): FAILS
  nonempty ⇒ exit 1 with FAIL verdict; `ALL_TABLE_CHECKS_PASS` ⇒ exit 0.

## 3. Independent recount of net D4 (hand derivation, no repo counting code)

**Actual D4 definition (verified by reading `exp-016-fourth-mechanism-probe/run_exp016.py`):**

```python
"D4": net_D((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1))
```

with `net_D` building `rp.Net([2, 2, 2, 1], ...)` where `rp.Net` is documented
"ReLU on all but last layer", W1 = I, output bias 0. Hence:

- u1 = x1 + 3, **u2 = x2 + 1** — NOTE: the task premise stated `u2 = x2`; the
  actual second unit has bias **+1** (b1 = (3, 1)). This premise discrepancy
  shifts the kink line from x2 = 0 to x2 = −1 but does NOT change either piece
  count (shown below; the derivation is done in (u1, u2) coordinates where the
  bias is invisible).
- Row z1 = σ(u1) − σ(u2) − 3 is dead (output weight 0); row
  z2 = σ(u1) + σ(u2) + 0 has output weight +1. So, as the task states,
  P = σ(z2) = σ(σ(u1) + σ(u2)) ✓ (premise confirmed except the u2 bias).

**Derivation in (u1, u2) coordinates (σ = ReLU, σ(0) = 0):**

P(u1, u2) = σ( σ(u1) + σ(u2) ). On each closed quadrant of the (u1, u2)-sign
arrangement, σ(u1) + σ(u2) is a sum of nonnegative terms, hence ≥ 0, so the
outer σ acts as the identity there (and σ(0) = 0 in Q4). Therefore:

| Region (condition on (u1, u2)) | P's affine formula |
|---|---|
| Q1 = {u1 ≥ 0, u2 ≥ 0} | P = u1 + u2 |
| Q2 = {u1 ≥ 0, u2 ≤ 0} | P = u1 |
| Q3 = {u1 ≤ 0, u2 ≥ 0} | P = u2 |
| Q4 = {u1 ≤ 0, u2 ≤ 0} | P = 0 |

**Maximality on R² (agreement sets, hand-checked):**

- P − (u1+u2) = 0 exactly on Q1: on Q2's interior it is −u2 > 0, on Q3's
  interior −u1 > 0, on Q4's interior −(u1+u2) > 0. So Q1 is the exact
  agreement set of u1+u2 ⇒ maximal piece.
- P − u1 = 0 exactly on Q2: on Q1's interior it is u2 > 0, on Q3's interior
  u2 − u1 > 0, on Q4's interior −u1 > 0 ⇒ Q2 maximal.
- P − u2 = 0 exactly on Q3 (symmetric to Q2) ⇒ Q3 maximal.
- P = 0 ⟺ σ(u1)+σ(u2) ≤ 0 ⟺ both summands vanish (sum of nonnegatives)
  ⟺ u1 ≤ 0 ∧ u2 ≤ 0 = Q4 exactly ⇒ maximal.

The four affine formulas u1+u2, u1, u2, 0 are pairwise distinct, so no two
adjacent quadrant pieces can merge. **Piece list on R² (4 distinct maximal
affine pieces):**

1. {u1 ≥ 0, u2 ≥ 0}: P = u1 + u2
2. {u1 ≥ 0, u2 ≤ 0}: P = u1
3. {u1 ≤ 0, u2 ≥ 0}: P = u2
4. {u1 ≤ 0, u2 ≤ 0}: P = 0

**P_R2 = 4** ✓ (as expected).

**Restriction to the box B = [−2, 2]²** (box value verified:
`rp.box_constraints(2)` uses `BOX = (−2, 2)` in pilot-001's run_pilot.py).
On B: u1 = x1 + 3 ∈ [1, 5] ≥ 1 > 0 always ⇒ σ(u1) = u1 on B (as the task
premise states: x1 ≥ −2 ⇒ u1 ≥ 1). Then the outer argument
z2 = u1 + σ(u2) ≥ 1 > 0 on B ⇒ outer σ is the identity on B ⇒
P|_B = u1 + σ(u2). Only the u2-sign split survives inside B (the image of B
in (u1,u2)-space is the rectangle [1,5] × [−1,3], which crosses u2 = 0 but
not u1 = 0). Piece list on B (2 distinct maximal affine pieces):

1. {u2 ≤ 0} ∩ B (equivalently {x2 ≤ −1} ∩ B): P = u1  (in x-coords: P = x1 + 3)
2. {u2 ≥ 0} ∩ B (equivalently {x2 ≥ −1} ∩ B): P = u1 + u2  (in x-coords: P = x1 + x2 + 4)

Maximality: P − u1 = σ(u2) vanishes exactly on {u2 ≤ 0}; P − (u1+u2) = σ(u2) − u2
vanishes exactly on {u2 ≥ 0}. The two formulas (u1 vs u1+u2) differ ⇒ no merge.
**P_B = 2** ✓ (as expected).

Under the task's stated premise u2 = x2 (kink at x2 = 0), the same derivation
gives on B the pieces {x2 ≤ 0}: P = x1+3 and {x2 ≥ 0}: P = x1+x2+3, and on R²
the four quadrant formulas x1+x2+3, x1+3, x2, 0 — identical counts 2 and 4.
So the expected numbers are robust to the premise's bias detail.

**Independent numeric spot-check (my own plain-Python code, zero repo
imports):** evaluated σ(σ(x1+3)+σ(x2+1)) against my hand piece formulas at
5012 points (12 hand-picked incl. the triple point (−3,−1), box corners
(±2,±2), far-field points, plus 5000 uniform random in [−10,10]²): **0
mismatches** for both the B-restriction decomposition and the full R²
decomposition.

**Cross-check against repo outputs (confirmation only; the counts above were
derived by hand first):** the frozen `TABLE_SIX["D4"] = (2, 1, 2, 2, 4, 2, 4)`
with tuple semantics (P_B, Q_B, ref_B, f_B, FD_total, 2^|J+|, P_R2) gives
P_B = 2 and P_R2 = 4; the fresh run line
`D4: ('2','1','2','2','4','2','4') f_R2=4 ... M=9` gives P_B = 2, P_R2 = 4,
f_R2 = 4. All agree with my hand count (P_B = 2, P_R2 = 4; also f_B = 2 =
f_R2-on-B-consistent, since for D4 the J+ sub-function IS the whole output).
The certified big box M = 9 contains both kink lines of the composite
(x1 = −3 and x2 = −1) with wide margin, so big-box counts equal R² counts.

## Summary

- probe: EXIT=0, last line = required ALL_PASS verdict line (exact), 854 PASS
  matches (853 check lines + the ALL_PASS verdict line), 0 FAIL.
- run: EXIT=0, 0 FAIL lines, VERDICT: ALL_TABLE_CHECKS_PASS present verbatim
  (line 23/24; literal final line is `results written: results/results.json`,
  identical structure to the committed file — phrasing note only).
- Six-net tuple lines: byte-identical to committed `run-output.txt`; full-file
  diff differs only in 3 timing lines.
- Independent hand recount of D4: P_B = 2, P_R2 = 4, piece lists as above;
  matches the repo's frozen and freshly re-computed values.
- One premise note (QUESTION, not a repo flaw): the task description said
  u2 = x2, but the actual net has u2 = x2 + 1; counts unaffected.
- No issues found with the repo's exp-017 artifacts examined in this chunk.

VERDICT: A17 clean — probe re-run EXIT=0 ends with the exact ALL_PASS line and 854 PASS / 0 FAIL; run re-run EXIT=0 has 0 FAIL, ALL_TABLE_CHECKS_PASS verbatim, six-net tuples byte-identical to committed run-output.txt (only timing lines differ file-wide); independent hand recount of D4 gives P_B=2 and P_R2=4 with piece lists matching the repo (one premise note: D4's u2 = x2+1, not x2 — counts unaffected).
