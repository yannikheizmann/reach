# CHUNK B2 — mechanical check: which joint-bit flips preserve the FD tables

You are an independent verification agent with no prior context.
Everything you need is in this file. Exact rational arithmetic.

SETUP. B = [-2,2]^2, sigma(t)=max(t,0). The net N(1,-3;0) is [2,2,3,1]:
u1 = x1-3, u2 = x2 (level-1 forms); level-2 rows (1,0),(1,0),(0,1),
biases 0; output weights (1,-1,1), bias 0. Pattern s=(s1,s2), CLOSED
convention: parent region P(s) = {x in B: u1>=0 iff s1=1} intersect
{x in B: u2>=0 iff s2=1}. Masked level-2 forms m_i(s) = row_i applied
to the masked outputs: m1(s)=m2(s)=s1*u1 + 0, m3(s)=s2*u2.
Joint (s,t): region = P(s) intersect the t_i-side of m_i(s) (t_i=1:
{m_i>=0}, t_i=0: {m_i<=0}); dim(s,t) in {None,0,1,2}. A joint is FD
iff dim(s,t)=2 and P(s) is 2-dimensional. The output form at a joint
is (t1-t2)*sigma(m1(s)) + t3*sigma(m3(s)) restricted to the region.

DO EXACTLY THESE STEPS, writing your results to the output file as
you go (one write per step is fine, or one final write):

STEP 1. For each of the four patterns s, compute P(s) and its
dimension. (u1 = x1-3 is negative on all of B; u2 = x2 is free.)
Expected shape of the answer: the s1=1 parents are empty; the s1=0
parents are 2-dimensional. State which parents are FD-relevant.

STEP 2. At each 2-dimensional parent, write the masked forms m1, m2,
m3 explicitly (substitute s). State for which parents all three
masked forms are identically the zero form.

STEP 3. At a 2-dimensional parent where m1 = m2 = 0 identically and
m3 = s2*x2: for every t in {0,1}^3, compute dim(s,t). List the FD
joints. Then state, for each single or double flip of the bits
t1, t2 (i.e. g in {100,010,110} acting as t -> t XOR g): does it
map FD joints to FD joints (set-wise) and does the output form
(t1-t2)*0 + t3*sigma(m3) change? (sigma(m1)=sigma(0)=0 on both
branches, so the output form is t3*sigma(m3) regardless of t1,t2.)

STEP 4. VERDICT: does every g in {100,010,110} preserve (a) the FD
joint set and (b) the output forms at this parent? (Yes/No with the
computation as evidence.)

STEP 5. The published claim to check: "for this net's self-transport
census, the four-element group {000,100,010,110} acts as inert
flips (F0), and the observed self-count 8 factors as 2 viable pi2
x 4 flips." Given your Step 3-4 results and that the FD joint set
has t3 pinned (the (·,1)-parent FD joints have t3=1), state whether
the factorization is consistent with your computation.

OUTPUT: write everything to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-B2.md
Do not modify any other repository file. Do not run git.
Reply with "B2-DONE" plus your one-line verdict.
