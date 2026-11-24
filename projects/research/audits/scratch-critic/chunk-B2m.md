# MICRO-CHUNK B2m — SHORT-output check: the dupe-flip coset

You are an independent verifier with no prior context. Everything
you need is here. Exact rational arithmetic. Keep your written
output SHORT: at most 40 lines total.

SETUP. B = [-2,2]^2, sigma(t)=max(t,0). Net N0 = [2,2,3,1]:
level-1 forms u1 = x1-3, u2 = x2; level-2 rows (1,0),(1,0),(0,1),
biases 0; output weights (1,-1,1), bias 0. Pattern s=(s1,s2), CLOSED
convention: P(s) = {x in B: u1>=0 iff s1=1} intersect {x in B:
u2>=0 iff s2=1}. Masked forms: m1(s)=m2(s)=s1*u1, m3(s)=s2*u2.
Joint (s,t): P(s) intersect the t_i-sides of the m_i(s).

STEPS (do them, but write only the answers):
1. Which parents P(s) are nonempty and 2-dimensional? What are the
   masked forms there?
2. At each such parent: which t in {0,1}^3 give full-dimensional
   joints? (List them.)
3. For g in {100, 010, 110}: does the t -> t XOR g map preserve the
   full-dimensional joint set, and does the output form
   (t1-t2)*sigma(m1) + t3*sigma(m3) stay the same? (Yes/No each.)
4. Claim to check: "the four-element group {000, 100, 010, 110} acts
   as inert flips at the FD parents, so the self-transport count
   8 = 2 (viable pi2) x 4 (flips) is consistent." Is this consistent
   with your answers? (Yes/No + one sentence.)

OUTPUT: write the answers to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-B2m.md
(<= 40 lines). Do not touch other files. No git.
Reply with "B2m-DONE" plus one line: CONSISTENT or NOT-CONSISTENT.
