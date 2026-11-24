# B17 — neutral re-derivation of the E-017-f numbers (main-agent-side)

Chunk provenance: B17 (neutral hand re-derivation) was launched
twice (original + retry) and died silently both times (no report
file, no reply) — the same do-the-derivation chunk-type failure
recorded in the exp-016 audit (B16 3/3 silent; re-run/review
chunks 3/3 landed). Per the exp-015/016 precedent, the derivation
is executed MAIN-AGENT-side here, and then independently
verified by a short review chunk (B17v) of the type that lands.

## Setup (neutral, as registered in the chunk spec)

u₁ = x₁+δ (w=1), u₂ = x₂; z₁ = σ(u₁) − νσ(u₂), z₂ = z₁ (dupe),
z₃ = σ(u₂); outw = (1,−1,1); P = σ(z₁)+σ(z₃); B = [−2,2]².
"Maximal affine region count": distinct affine formulas on
maximal connected open regions, adjacent equal formulas merged.

## (a) (δ, ν) = (0, 1): P_B and P_R²

z₁ = σ(x₁) − σ(x₂). On B, by region:

| region | z₁ | σ(z₁) | z₃ | σ(z₃) | P |
|--------|----|-------|----|-------|---|
| x₂≤0, x₁≤0 | 0 | 0 | 0 | 0 | **0** |
| x₂≤0, x₁>0 | x₁ | x₁ | 0 | 0 | **x₁** |
| x₂>0, x₁≤0 | −x₂<0 | 0 | x₂ | x₂ | **x₂** |
| x₂>0, x₁>x₂ | x₁−x₂≥0 | x₁−x₂ | x₂ | x₂ | **x₁** |
| x₂>0, x₁<x₂ | x₁−x₂<0 | 0 | x₂ | x₂ | **x₂** |

Merges (adjacent, equal formulas): the two x₁-pieces share
{x₂=0, x₁>0} (interior boundary segment of B) → merge; the two
x₂-pieces share {x₁=0, x₂>0} → merge. The 0-piece stands alone.
**P_B = 3** (formulas: 0; x₁ on {x₁>0, x₂<x₁}; x₂ on {x₂>0, x₁<x₂}).

On R² (the four (u₁, x₂) sign quadrants):

| region | σ(z₁) | σ(z₃) | P |
|--------|-------|-------|---|
| u₁≤0, x₂≤0 | 0 | 0 | **0** |
| u₁>0, x₂≤0 | u₁ | 0 | **x₁** |
| u₁≤0, x₂>0 | 0 (z₁=−x₂<0) | x₂ | **x₂** |
| u₁>0, x₂>0, z₁≥0 | z₁ = x₁−x₂ | x₂ | **x₁** |
| u₁>0, x₂>0, z₁<0 | 0 | x₂ | **x₂** |

Merges: the {u₁>0, x₂≤0}-piece (x₁) and the {z₁≥0}-piece (x₁)
share {x₂=0, u₁>0} → merge (this is exactly the E-017-f global
mechanism: at ν=1 the D⁺-piece's P-form u₁+(1−ν)x₂ = u₁ equals
the B⁺-piece's form); the two x₂-pieces share {u₁=0, x₂>0} →
merge. **P_R² = 3** (formulas: 0; x₁; x₂).

## (b) (δ, ν) = (4, 1): P_B and P_R²

On B: u₁ = x₁+4 ≥ 2 > 0 always, so σ(u₁) = u₁. z₁ = (x₁+4) −
σ(x₂); its minimum on B∩{x₂≥0} is at (−2,2): z₁ = 0 (weakly
nonnegative — the tilted tangency); on {x₂<0}: z₁ = x₁+4 > 0.
So σ(z₁) = z₁ on B.

| region | σ(z₁) | σ(z₃) | P |
|--------|-------|-------|---|
| x₂≤0 | x₁+4 | 0 | **x₁+4** |
| x₂>0 | (x₁+4)−x₂ | x₂ | **x₁+4** |

Same formula across {x₂=0} — the ν=1 x₂-kink cancellation makes
P affine on all of B. **P_B = 1.**

On R²:

| region | σ(z₁) | σ(z₃) | P |
|--------|-------|-------|---|
| u₁≤0, x₂≤0 | 0 | 0 | **0** |
| u₁>0, x₂≤0 | u₁ | 0 | **x₁+4** |
| u₁≤0, x₂>0 | 0 | x₂ | **x₂** |
| u₁>0, x₂>0, z₁≥0 | u₁−x₂ | x₂ | **x₁+4** |
| u₁>0, x₂>0, z₁<0 | 0 | x₂ | **x₂** |

Merges: the u₁-pieces share {x₂=0, u₁>0} → merge; the x₂-pieces
share {u₁=0, x₂>0} → merge. **P_R² = 3** (formulas: 0; x₁+4; x₂).

Concrete point checks (b): P(−2,2) = σ(0)+2 = 2 = x₁+4 ✓;
P(2,2) = σ(4)+2 = 6 = x₁+4 ✓; P(−8,0) = σ(u₁=−4)+0 = 0 ✓ (the
0-piece); P(−8,4) = σ(−4−4... z₁ = σ(−4)−4 = −4 < 0 → 0) + 4 =
4 = x₂ ✓ (the x₂-piece).

## Summary

(a) P_B = 3, P_R² = 3; (b) P_B = 1, P_R² = 3 — matching the
machinery values for CI ν=1 and CIIb ν=1 (README §4.2 split rows
"E-017-c/d/f"; probe witnesses (1,0,1) and (1,4,1)).

VERDICT: (a) P_B=3, P_R2=3; (b) P_B=1, P_R2=3 — the E-017-f mechanism (the u1/u1+(1-nu)x2 piece merge) independently re-derived; main-agent-side per the silent-death precedent, B17v verification chunk launched.
