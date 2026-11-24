# CHUNK B3 — mechanical check: two nets' wall joint tables

You are an independent verification agent with no prior context.
Everything you need is in this file. Exact rational arithmetic.

SETUP. B = [-2,2]^2, sigma(t)=max(t,0). The family net N(w,delta;nu)
is [2,2,3,1]: level-1 forms u1 = w*x1+delta, u2 = x2; level-2 rows
(1,-nu),(1,-nu),(0,1), biases 0; output (1,-1,1), bias 0. Pattern
s=(s1,s2), CLOSED convention: P(s) = {x in B: u1>=0 iff s1=1}
intersect {x in B: u2>=0 iff s2=1}. Masked forms m1(s)=m2(s)=
s1*u1 - nu*s2*u2, m3(s)=s2*u2. Joint (s,t): region = P(s) intersect
the t_i-sides of the m_i(s); dim(s,t) in {None,0,1,2}.

DO EXACTLY THESE STEPS, one write per step or a single final write:

STEP 1. For P = N(1,2;0) (u1 = x1+2): compute all four parent regions
P(s) and their dimensions. Confirm: the s1=1 parents are
2-dimensional; the s1=0 parents are the line {x1=-2} (split by the
sign of x2, each 1-dimensional).

STEP 2. For Q = N(1,2;-1) (u1 = x1+2, nu=-1): same computation.
Confirm the same parent dimensions.

STEP 3. For P, at the parent s=(0,1) (region {x1=-2, x2>=0} within
B): the masked forms are m1 = m2 = s1*u1 - nu*s2*u2 with s1=0, so
m1 = m2 = 0 - 0*x2... compute them explicitly for nu=0. Then for
each t in {0,1}^3 compute dim((0,1),t) for P. Write the 8 values.

STEP 4. For Q (nu=-1), at the same parent s=(0,1): compute the masked
forms (m1 = m2 = 0*u1 - (-1)*1*u2 = x2) and then the 8 values
dim((0,1),t). Write them.

STEP 5. Compare the two tables of 8 values. State which t-slots
differ. (Note: a form can evaluate to 0 everywhere ON the parent
region while being a nonzero form.)

STEP 6. VERDICT: the published erratum claims these two nets have
DIFFERENT wall joint tables at the (0,1)-parent (so they belong to
different table-classes, split 9 members / 3 members by the sign of
nu across the family grid), with the difference caused exactly by
the vanishing/nonvanishing of the nu*s2*u2 term in the masked dupe
forms. Confirm or refute with your tables.

OUTPUT: write everything to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-B3.md
Do not modify any other repository file. Do not run git.
Reply with "B3-DONE" plus your one-line verdict.
