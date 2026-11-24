# MICRO-CHUNK C1d — check four statements by re-derivation (Thm eps-B / F0)

You are an independent verifier with no prior context. Verify each
statement below by your own re-derivation. Keep your written output
SHORT: at most 40 lines. Exact rational arithmetic.

SETUP. Same family as follows: B = [-2,2]^2, sigma(t)=max(t,0);
N(w,delta;nu) = [2,2,3,1]: u1 = w*x1+delta, u2 = x2; level-2 rows
(1,-nu),(1,-nu),(0,1); out (1,-1,1). Patterns s=(s1,s2) with the
CLOSED convention: P(s) = {x in B: u1>=0 iff s1=1} intersect
{x in B: u2>=0 iff s2=1}. Masked forms m1(s)=m2(s)=s1*u1 - nu*s2*u2,
m3(s)=s2*u2. Joint (s,t): region = P(s) intersect the t_i-sides;
dim(s,t). Zero forms make BOTH t-sides the full parent. The output
form at a joint is (t1-t2)*sigma(m1(s)) + t3*sigma(m3(s)). A
transport maps s -> pi1(eps1 XOR s), t -> pi2(eps2 XOR t).

STATEMENTS TO CHECK (verify or refute each, briefly showing work):

S1. For N0 = N(1,-3,0) at the FD parents (0,0) and (0,1): the dupe
    masked forms m1 = m2 are identically the zero form, so flipping
    t1 and/or t2 (g in {100,010,110}) preserves every joint
    dimension and leaves the output form unchanged (sigma(m1) = 0
    regardless of the branch). Hence each such g is an "inert flip".

S2. For a hypothetical net row i with output weight w_i = 0 whose
    masked form m_i is LIVE and cuts the interior of an FD parent
    region (both sides nonempty and 2-dimensional): flipping its
    bit changes the JOINT DIMS on one side... or does it? Check the
    two sub-cases: (a) the cut is interior (both t-sides dim 2) —
    do the FD joint sets stay invariant under the flip? does the
    output form stay invariant (w_i = 0)? So would the flip be
    admissible by dim+terminal criteria? (b) the form is forced
    positive on the parent ({m_i <= 0} empty) — then the flip moves
    a slot to an infeasible one. Conclusion: "output weight 0" ALONE
    does not certify invariance; the form's dim-behavior matters.

S3. The published repair (erratum E-2) therefore defines F0 as
    flips whose rows are BOTH dim-symmetric (masked form vanishes ON
    each relevant parent region) AND terminal-invariant (zero form
    there, or output weight 0). Given S1-S2, is this definition
    sound for the claim "F0-flips preserve all transport checks, and
    compose into a subgroup whose cosets are the admissible
    eps2-sets"? (Yes/No + one sentence.)

S4. The published note labels the output-dead interior-cut row of
    S2(a) a QUESTION/prediction (a possible mechanism ABSENT from
    the censused universe) rather than an observed fact. Is that
    the honest label? (Yes/No + one sentence.)

OUTPUT: write your answers to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-C1d.md
(<= 40 lines). Do not touch other files. No git.
Reply with "C1d-DONE" plus one line per statement: S1..S4 VERIFIED or REFUTED.
