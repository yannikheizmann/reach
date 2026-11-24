# B17v2 — independent re-run + logic review of `b17v-check.py` (verifier chunk)

Reviewer: independent verifier subagent (re-run/review chunk; no file
modifications except this output file; no git operations).

## 1. Re-run result

Command (run exactly as specified):
`cd /Users/yannikheizmann/github/research/audits/scratch-critic && python3 b17v-check.py`

- **Exit code: 0**
- **Final line (verbatim):** `VERDICT: B17v ALL_PASS — (a) P_B=3, P_R2=3; (b) P_B=1, P_R2=3 confirmed; piece formulas, merges (continuity + straddle sampling), coverage, and no-further-merge witnesses all exact-verified`
- Matches the expectation (exit 0, line begins `VERDICT: B17v ALL_PASS`).
- Printed counts are internally consistent: 1726 total checks = 461 (a) + 1265 (b); per-grid totals close (150+19=169=13²; 264+25=289=17²; 1048+41=1089=33²).

## 2. Logic review of the script vs. the neutral definition

Neutral definition: σ(t)=max(t,0); u1=x1+δ, u2=x2, z1=σ(u1)−νσ(x2),
z3=σ(x2), P=σ(z1)+σ(z3).

### (i) `P(delta,nu,x1,x2)` implements the composition exactly — CONFIRMED

Lines 34–42: `sigma(t) = t if t>0 else Fr(0)` is exactly max(t,0)
(including σ(0)=0); `u1 = x1+delta`; `z1 = sigma(u1) − nu*sigma(x2)`
(σ(u2)=σ(x2) since u2=x2); `z3 = sigma(x2)`; `P = sigma(z1)+sigma(z3)`.
All arithmetic is exact `Fraction` (grid values built from `Fr("1/3")`
etc.; δ,ν passed as ints, exact under Fraction arithmetic). No
floating point anywhere. ✔

### (ii) Claimed pieces for (a) (δ,ν)=(0,1) — CONFIRMED correct

Script lines 127–131 implement exactly: 0 on {x1<0 ∧ x2<0}; x1 on
{x1>0 ∧ x2<x1}; x2 on {x2>0 ∧ x1<x2}. Independent hand analysis of
all σ sign cases: {x2≤0,x1≤0}→0; {x2≤0,x1>0}→x1; {x2>0,x1≤0}→x2;
{x2>0,x1>x2}→(x1−x2)+x2=x1; {x2>0,x1<x2}→x2. The two x1-sub-pieces
merge across x2=0 and the two x2-sub-pieces across x1=0 (both merge
boundaries are interior to B), giving exactly the three claimed
maximal convex pieces. The complement of the three open regions is
measure zero: {x1=0,x2≤0} ∪ {x2=0,x1≤0} ∪ {x1=x2>0}. Each piece has
nonempty interior in B ⇒ **P_B=3**; on R² the same three pieces ⇒
**P_R2=3**. No additional merging is possible (0, x1, x2 pairwise
distinct affine functions). ✔

### (iii) Claimed pieces for (b) (δ,ν)=(4,1) — CONFIRMED correct

- On B: u1=x1+4 ∈ [2,6]>0 always; for x2≤0, P=(x1+4)+0; for x2>0,
  z1=x1+4−x2 ≥ 2−2 = 0 on B (tangency at (−2,2) gives z1=0, where
  σ(0)=0 equals the affine value), so P=(x1+4−x2)+x2=x1+4. Hence P is
  the single affine x1+4 on ALL of B ⇒ **P_B=1**. Script lines
  150–158 test P==x1+4 at all 169 grid points of B (including x2=0
  and the tangency point (−2,2)). ✔
- On R²: sign analysis gives 0 on {u1≤0, x2≤0}; x1+4 on
  {u1>0,x2≤0} and on {u1>0,x2>0,z1≥0}; x2 on {u1≤0,x2>0} and on
  {u1>0,x2>0,z1<0}. Merges across x2=0 (x1+4-pieces) and across
  u1=0 (x2-pieces) yield exactly the script's lines 160–163: 0 on
  {x1<−4 ∧ x2<0}; x1+4 on {x1>−4 ∧ x2<x1+4}; x2 on {x2>0 ∧
  x2>x1+4} — all convex, maximal (formulas pairwise distinct ⇒ no
  further merging) ⇒ **P_R2=3**. The complement is measure zero:
  {x2=x1+4, x1>−4} ∪ {x1=−4, x2≤0} ∪ {x1<−4, x2=0}. ✔
- The four explicit point checks match my independent recomputation:
  P(−2,2)=σ(0)+2=2; P(2,2)=σ(4)+2=6; P(−8,0)=σ(−4)+0=0;
  P(−8,4)=σ(−4−4<0→0)+4=4. ✔

### (iv) Do the checks test what they claim? — YES, with minor robustness notes

- **Region-interior sampling** (`check_region`, lines 53–67): iterates
  the full grid and tests P == claimed formula at every point where
  the OPEN piece condition holds. Grid steps (1/3 on B, 1 and 1/2 on
  R²) align exactly with all kink lines (x1=0, x2=0, x1=−4,
  x2=x1+4), so each open region is sampled densely AND the merged
  pieces are sampled at points lying ON their internal merge
  boundaries (e.g. (1/3,0) is inside the open merged x1-piece
  {x1>0,x2<x1} and sits on x2=0) — the "straddle sampling" genuinely
  verifies the merges. I recounted all printed counts by hand and
  they match exactly: 36=6×6, 57=7+8+…+12, 64=8×8, 100=Σ(k+8),
  128=8×16, 656=392+264 (cap at 33 for x1≥4.5), 264=Σ(9…24). ✔
- **Coverage + continuity** (`covered`, lines 70–105): every grid
  point is in ≥1 open piece (150+19=169, 264+25=289, 1048+41=1089 —
  all grid points accounted for); points in no open piece are
  checked against EVERY adjacent piece's formula, adjacency decided
  by `cond_closed` (a ±1/6 probe box). I hand-verified the boundary
  counts equal exactly the expected boundary strata: (a) B: 7+7−1+6=19;
  (a) R²: 9+9−1+8=25; (b) R²: 16+17+8=41 — this corroborates there
  are NO coverage-hole grid points. I also hand-checked the worst
  adjacency cases (triple junctions (0,0) and (−4,0), diagonal points
  like (1,1) and (−3.5,0.5), axial points like (−6,0), (0,−2)):
  the ±1/6 probes detect exactly the truly adjacent pieces (no false
  positives/negatives for these ≥45° wedges), and P agrees with every
  adjacent formula at each (e.g. P(−4,−1)=0={0, x1+4 formulas};
  P(1,1)=1={x1, x2 formulas}; P(−3.5,0.5)=0.5={x1+4, x2 formulas}).
  ✔
- **Distinctness witnesses** (`distinct_witness`, lines 108–117):
  three pairwise witnesses per case at explicit points; I recomputed
  all: (a) (1,−1): 0≠1; (−1,1): 0≠1; (2,1): 2≠1. (b) (−6,−1): 0≠−2;
  (−6,1): 0≠1; (0,5): 4≠5. So 0/x1/x2 and 0/x1+4/x2 are pairwise
  distinct affine functions ⇒ no further merging; combined with
  coverage + continuity this establishes exactly 3 maximal pieces
  (any affine extension across a boundary would have to equal two
  distinct affine functions on open sets — impossible). ✔

**Minor robustness notes (do not affect the verdict; none is
triggered by the actual, correct piece sets):**
1. `covered` classifies any grid point in no open piece as
   "on-boundary" without requiring ≥1 adjacent piece: a hypothetical
   coverage hole wider than the 1/6-probe box would be counted but
   never formula-checked (silent pass). Not triggered here: the
   complements are exactly the measure-zero strata and the boundary
   counts match the strata cardinalities exactly (19/25/41), so no
   grid point falls in a hole.
2. `check_region` prints "formula OK" even with 0 sample points (no
   failure on an empty region). Harmless here: all counts are large
   and printed for audit.
3. All checks are grid-sampling, not exhaustive proofs; mitigated
   because P is piecewise affine with kinks only on the grid-aligned
   lines above and every open stratum is sampled densely, and I
   independently re-derived all pieces by hand.
4. Documentation nit in the verified derivation (b17-out.md, not the
   script): its setup line "outw = (1,−1,1)" with "z₂ = z₁ (dupe)"
   is not literally consistent with P=σ(z1)+σ(z3) under any linear
   output-weight reading (a −1 weight on a z1-dupe would cancel the
   σ(z1) term). All substantive content in b17-out.md (tables, point
   checks, merge mechanism) and the script consistently use the
   neutral P=σ(z1)+σ(z3) from the task spec, so this is a notation
   slip in the .md, not a defect of the script.

## 3. Independent sanity check (by hand)

P(4, 1, x1=3, x2=5): u1 = 3+4 = 7, σ(7)=7; z1 = 7−σ(5) = 2 ≥ 0 ⇒
σ(z1)=2; z3 = σ(5) = 5; **P = 2+5 = 7**.

Which claimed piece contains (3,5)? (b) R² pieces: 0-piece {x1<−4, x2<0}
— 3<−4 false, excluded. x2-piece {x2>0 ∧ x2>x1+4} — 5>7 FALSE,
excluded. x1+4-piece {x1>−4 ∧ x2<x1+4} — 3>−4 true, 5<7 true ⇒ (3,5)
is in the x1+4-piece; its formula gives x1+4 = 7. **Consistent** with
the hand computation (7 = 7). Moreover (3,5) lies on the script's
(b) R² grid (step 1/2) inside the open x1+4-piece, so it was among
the 656 exact interior checks performed at runtime. ✔

## 4. Conclusion

Re-run: exit 0, VERDICT line as expected. Script review: `P` matches
the neutral definition exactly in exact rational arithmetic; the
claimed piece conditions for (a) and (b) are correct and maximal on B
and on R² (P_B=3, P_R²=3; P_B=1, P_R²=3); the interior-sampling,
coverage/continuity, and distinctness checks genuinely test what
they claim (grid-aligned with all kink lines; all counts recomputed
by hand and matching). Independent point check P(4,1,3,5)=7 is
consistent with the claimed x1+4-piece. Only minor robustness notes
and one .md notation nit, none affecting the verified conclusions.

VERDICT: B17v ALL_PASS — re-run exit 0 with the expected VERDICT line; script exactly implements the neutral definition, all claimed pieces/checks are sound (counts hand-recomputed, boundaries exactly the expected strata), independent P(4,1,3,5)=7 consistent with the x1+4-piece; only minor robustness notes, no logic gap affecting the result.
