# C1c — Thm eps-A micro-chunk verification

Re-derived facts (nu=1 both nets), B=[-2,2]^2:
A=N(1,-3,1): u1=x1-3 ∈ [-5,-1], always <0 on B; u2=x2.
B=N(-1,3,1): u1=3-x1 ∈ [1,5], always >0 on B; u2=x2.

S1 — VERIFIED.
A: s1=1 patterns dead (u1>=0 impossible); live parents s=(0,0),(0,1),
each a half of B, dims 2,2. B: s1=0 patterns dead; live s=(1,0),(1,1),
dims 2,2. T1 with eps1=(1,0), pi1=id over all four s:
(0,0)<->(1,0): 2=2; (0,1)<->(1,1): 2=2; (1,0)<->(0,0): None=None;
(1,1)<->(0,1): None=None. T1 passes; live sides swap.

S2 — VERIFIED.
A(0,0)-block: m1=m2=0*u1-1*0*u2 = 0 and m3=0*u2 = 0 identically, so every
t-side is the full parent [-2,2]x[-2,0]: all 8 joints dim 2.
B(1,0)-block: m1=m2=1*u1-1*0*u2 = 3-x1 ∈ [1,5] forced >0, so any t1=0 or
t2=0 side is empty; m3 = 0 identically, so both t3-sides are full parent.
Nonempty iff t1=t2=1 -> exactly slots (1,1,0),(1,1,1) are dim 2; the
other 6 are None.
Block multisets: A(0,0) = {2 x8}; B(1,0) = {2,2,None x6}. T2 would need
dim_A((0,0),t) = dim_B((1,0),pi2(eps2 XOR t)) for all t; since
t -> pi2(eps2 XOR t) is a bijection of the 3-cube, the RHS runs through
B's whole block multiset, which differs from A's. So no (eps2,pi2)
works: the pair passes T1 but fails T2 at eps1=(1,0).

S3 — VERIFIED (Yes, "open" is the honest label).
S1-S2 shows T1-surviving eps1!=0 mirror pairs exist and are killed only by
the T2 multiset argument, while the census covers just a finite parameter
grid and the hand mechanism covers only the enumerated T1-survivor
classes; a complete general-parameter proof has not been delivered, so
claiming one would overstate the result.

S4 — VERIFIED (Yes, S1-S2 is a counterexample to that sentence).
The mirror pair passes T1 with eps1=(1,0)!=0 — a non-internal-cone
(live-side-swap) stratum combination that T1 does not kill; it is
eliminated only later, by T2, so "T1 kills all stratum combinations
except the internal cone" is false as stated.
