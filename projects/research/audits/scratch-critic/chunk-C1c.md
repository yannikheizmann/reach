# MICRO-CHUNK C1c — check four statements by re-derivation (Thm eps-A)

You are an independent verifier with no prior context. Verify each
statement below by your own re-derivation. Keep your written output
SHORT: at most 40 lines. Exact rational arithmetic.

SETUP. B = [-2,2]^2. Nets N(w,delta;nu) = [2,2,3,1]: level-1 forms
u1 = w*x1+delta, u2 = x2; level-2 rows (1,-nu),(1,-nu),(0,1); out
(1,-1,1). Pattern s=(s1,s2), CLOSED convention:
P(s) = {x in B: u1>=0 iff s1=1} intersect {x in B: u2>=0 iff s2=1};
dims1(s) = dim of P(s), None if empty. Masked forms m1(s)=m2(s)=
s1*u1 - nu*s2*u2, m3(s)=s2*u2. Joint (s,t), t in {0,1}^3: region =
P(s) intersect each t_i-side of m_i(s) (t_i=1: {m_i>=0}, t_i=0:
{m_i<=0}); dim(s,t) in {None,0,1,2}. Zero forms make BOTH t-sides
the full parent. T1 for (A,B) with (eps1,pi1): for all s,
dims1_A(s) == dims1_B(pi1(eps1 XOR s)). T2 additionally requires the
full joint-dim tables to match under (eps1,pi1,eps2,pi2) for some
choice of (eps2,pi2); t -> pi2(eps2 XOR t) is a bijection of the
3-cube, so it can never change the MULTISET of the 8 dim-values of a
parent's block.

STATEMENTS TO CHECK (verify or refute each, showing your work
briefly):

S1. For A = N(1,-3,1) and B = N(-1,3,1): A's live parents are the
    s1=0 patterns (dims 2,2) and B's are the s1=1 patterns; with
    eps1=(1,0), pi1=id, T1 passes (live sides swap).

S2. For the same pair: A's (0,0)-block has all 8 joints dim 2
    (masked forms all identically 0 at s=(0,0)), while B's (1,0)-
    block has m1=m2=3-x1 in [1,5] forced positive and m3=0, so
    exactly 2 of 8 slots are dim 2. Since a cube bijection preserves
    the multiset of a block's dim-values, no (eps2,pi2) makes T2
    pass: the pair passes T1 but fails T2 at eps1=(1,0).

S3. The published theorem's status label is: "census-certified over
    the universe (complete enumeration over a finite grid: zero
    eps1 != 0 transports found); the hand mechanism covers the
    T1-survivor classes; the full general-parameter case analysis
    is open." Given your S1-S2 work, is labeling the general family
    case "open" (rather than claiming a complete general proof) the
    honest choice? (Yes/No + one sentence.)

S4. The published erratum says the first version of the proof
    wrongly claimed "T1 kills all stratum combinations except the
    internal cone", and that mirror pairs like S1/S2's counterex-
    ample the claim. Is S1-S2 indeed a counterexample to that
    sentence? (Yes/No + one sentence.)

OUTPUT: write your answers to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-C1c.md
(<= 40 lines). Do not touch other files. No git.
Reply with "C1c-DONE" plus one line per statement: S1..S4 VERIFIED or REFUTED.
