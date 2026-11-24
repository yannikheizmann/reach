# MICRO-CHUNK B2m2 — clarified: the dupe-flip coset (zero-form feasibility)

You are an independent verifier with no prior context. Everything
you need is here. Exact rational arithmetic. Keep your written
output SHORT: at most 40 lines total.

SETUP. B = [-2,2]^2, sigma(t)=max(t,0). Net N0 = [2,2,3,1]:
level-1 forms u1 = x1-3, u2 = x2; level-2 rows (1,0),(1,0),(0,1),
biases 0; output weights (1,-1,1), bias 0. Pattern s=(s1,s2), CLOSED
convention: P(s) = {x in B: u1>=0 iff s1=1} intersect {x in B:
u2>=0 iff s2=1}. Masked forms: m1(s)=m2(s)=s1*u1, m3(s)=s2*u2.
Joint (s,t): region = P(s) intersect for each i the set
  {x: m_i(s)(x) >= 0} if t_i=1, or {x: m_i(s)(x) <= 0} if t_i=0.
IMPORTANT — zero forms: if m_i(s) is identically 0 on the box, then
BOTH sets {m_i >= 0} and {m_i <= 0} are the WHOLE region (0 >= 0
and 0 <= 0 both hold everywhere). So a zero form makes BOTH choices
of t_i feasible with the same region — it does NOT force t_i = 1.
dim(s,t) is the dimension of the joint region; the joint is FD iff
dim(s,t) = 2.

STEPS (do them, but write only the answers):
1. Which parents P(s) are nonempty and 2-dimensional? What are the
   masked forms there?
2. At each such parent: list ALL t in {0,1}^3 with dim(s,t) = 2.
   (At (0,0): m1=m2=m3=0, so every t-slot is the full parent. At
   (0,1): m1=m2=0 and m3=x2, so the t3=1 slots are full-dim and the
   t3=0 slots are the line {x2=0}. Verify these statements.)
3. For g in {100, 010, 110}: does t -> t XOR g map the FD joint set
   to itself at each parent? Does the output form
   (t1-t2)*sigma(m1) + t3*sigma(m3) change? (Yes/No each, with
   sigma(m1) = 0 since m1 = 0.)
4. Claim: "the four-element group {000,100,010,110} acts inertly on
   the FD data, so the self-transport count 8 = 2 (viable pi2) x 4
   (flips) is consistent." Consistent with your answers? (Yes/No +
   one sentence.)

OUTPUT: write the answers to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-B2m2.md
(<= 40 lines). Do not touch other files. No git.
Reply with "B2m2-DONE" plus one line: CONSISTENT or NOT-CONSISTENT.
