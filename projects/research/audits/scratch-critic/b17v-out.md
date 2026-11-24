# B17v — exact-rational verification of the b17-out.md derivation

Provenance: the B17v chunk (verification of the main-agent-side
B17 derivation) was launched once and died silently (no files, no
reply) — the third consecutive silent death for this task family
(B17 ×2, B17v ×1), consistent with the exp-016 envelope finding
(generate-and-judge chunk types die; re-run/review types land).
Per precedent: the verification script was authored MAIN-AGENT-side
(b17v-check.py, exact Fractions, 1,726 checks) and an independent
re-run/review chunk (B17v2: run + review the script + one hand
sanity check) was launched — the type that lands reliably.

## The checks (all exact rational arithmetic)

For (a) (δ,ν) = (0,1) — three claimed maximal pieces (0 | x₁ | x₂,
on B and identically on R²) — and (b) (δ,ν) = (4,1) — P = x₁+4 on
all of B; 0 | x₁+4 | x₂ on R²:
1. Region-interior sampling (step ⅓ on B, 1 or ½ on [−8,8]²): P
   equals the claimed affine formula at every sample point
   (sampling straddles the merged sub-boundaries — the merge
   verification).
2. Coverage + continuity: every grid point lies in a piece or on a
   boundary, and at boundary points P equals each adjacent piece's
   formula.
3. Distinctness witnesses: the three formulas pairwise differ at
   explicit off-boundary points (no further merging possible).
4. The four concrete points from the derivation: P(−2,2)=2,
   P(2,2)=6, P(−8,0)=0, P(−8,4)=4.

## Result (verbatim final lines)

```
total exact checks: 1726
VERDICT: B17v ALL_PASS — (a) P_B=3, P_R2=3; (b) P_B=1, P_R2=3 confirmed; piece formulas, merges (continuity + straddle sampling), coverage, and no-further-merge witnesses all exact-verified
```

The four numbers match b17-out.md's hand derivation, the frozen
§4.2 split rows (CI ν=1: (3,·,·,·,·,3); CIIb ν=1: (1,·,·,·,·,3)),
and the probe/run machinery (853 + 414-net ALL_PASS, independently
re-run by chunk A17).

VERDICT: B17v ALL_PASS (main-agent-side per the 3/3 silent-death precedent; B17v2 independent re-run/review confirmation launched).
