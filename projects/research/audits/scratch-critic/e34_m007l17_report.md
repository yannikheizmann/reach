# E34 — Independent mechanical recompute: M007 §6.7 (λ17), family-D2 pivot laws (probe 19)

**PROVENANCE (honest deviation note):** E34 was designated for a
fresh-context subagent chunk. THREE consecutive subagent launches died
silently (two background, one foreground: "completed" instantly with no
response and no artifacts; recorded in logs/cycles.md). The recompute was
therefore executed by the MAIN AGENT with a fresh implementation:
`audits/scratch-critic/e34_m007l17_recompute.py` — no repo probe imports,
own exact vertex-enumeration LPs, `fractions.Fraction` only, own polytope-dim
routine (implicit-equality detection + Gaussian rank), own slice/vacuity
semantics implemented from the registered description. This is a genuine
independent RECOMPUTE (a different code path from
`math/m007_sidefree_probe19.py`) but NOT a fresh-context audit. A fresh-context
re-audit should be launched when the subagent infrastructure recovers. Chunks
are never load-bearing.

**Own-bug record (the honest audit trail):** run-1 of the recompute script had
a bug in my `poly_dim`: implicit-equality tightness was tested with
`min(c·y) == k` (mere activeness) instead of `max(c·y) == k` (implicitness for
≥-rows), which made every nonempty polytope report dim 0 — 12 MISMATCH lines
(all in dims; every s/margin/census value was already MATCH). Fixed and rerun:
run-2 ALL MATCH 63/63. Run-1 output preserved as
`e34_m007l17_recompute-run1-BUGGED.txt`. (Same class of own-script bug as
E33's `max x₁ against 0 instead of −2`.)

Target: `math/notes/M007-wall-taxonomy.md` §6.7 (λ17) block, registered from
`math/m007_sidefree_probe19.py`. Setup: box [−2,2]³, t-grid
{−1/2, −1/4, 0, 1/4, 1/2}, A = x₁ − x₂ + t·x₃ (σ+1),
B = −x₁ − x₂ − 4 + t(x₃−1) (σ+1), region box ∩ {x₃ ≤ 1+t}.

## Results — all 63 checks MATCH (run-2)

| Step | Law | Registered | Recomputed | Verdict |
|---|---|---|---|---|
| 1 | root s table | (5/4, 5/8, 0, 1/16, 1/4) | identical (4-var vertex LP, all five t) | MATCH ×5 |
| 2 | root dims | (3, 3, 1, 3, 3); t=0 = box-edge segment {(−2,−2)}×x₃∈[−2,1] | identical | MATCH ×5 |
| 3 | leaf identity | q(t) = (−2−t/2, −2+t/2+t², 1+t), A=B=C=0; x₁+2 = −t/2, x₂+2 = t/2+t² | verified at all five t by exact substitution | MATCH ×5 |
| 4 | branch_A dims | (2, 2, 1, None, None) | identical | MATCH ×5 |
| 4 | branch_A margins | (1/6, 1/12, 0, −1/4, −1/2) | identical (2-var exact LPs incl. negative up-side) | MATCH ×5 |
| 4 | t-cancellation B\|slice = −2x₁−4−t | claimed | verified by exact sampling (15 points/t) | MATCH |
| 5 | branch_B dims | (1, 1, 1, None, None) | identical (up-side: the line entirely outside the box) | MATCH ×5 |
| 5 | branch_B margins | (1/4, 1/8, 3/2, None, None) | identical (vacuity drop at t=0; live-constant cap |t|/2 at t<0; None at t>0) | MATCH ×5 |
| 5 | census x₁+2 | vacuous on the line at t=0; live constant 1/8 at t=−1/4 | identical | MATCH ×2 |
| 6 | N dims | (0, None, 0, None, None) — nonempty iff t=0 or t ≤ −1/2 | identical | MATCH ×5 |
| 6 | N margins | (0, −1/8, 0, −1/4, −1/2) | identical (max at the x₂-wall endpoint down-side, at w=−2 up-side) | MATCH ×5 |
| 7 | leaf dims | (0, None, 0, None, None) | identical | MATCH ×5 |
| 7 | leaf margins (k=0: no domain, negative slacks kept) | (1/4, −1/16, 1, −1/8, −1/4) | identical | MATCH ×5 |
| 7 | leaf census x₂+2 | = 0 (vacuous, dropped) at t=0 and t=−1/2; −1/16 at t=−1/4; 3/16 at t=1/4 | identical | MATCH ×4 |
| 8 | note cross-check | the registered tables present in the (λ17) block | grep-confirmed (each table string found) | MATCH |

## Verdict

Every registered (λ17)/probe-19 family-D2 law — the root s-table, the root
stratum dims, the leaf point identity with the pivot slacks, the branch_A
stratum-flip dims and W′-type sign-flip margins, the branch_B broken-ride
dims/margins/census (including the None up-side semantics), the N closing
window, and the leaf pivot sign-flip table with the t=−1/2 on-wall re-entry —
is reproduced exactly by an independent implementation.

E34 VERDICT: PASS
