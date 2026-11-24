# CHUNK B4 — independent hand re-derivation: the origin counts (12 and 12)

You are an independent mathematical verifier with no prior context.
Everything you need is in this file. Exact rational arithmetic; do
NOT look up answers in the repository.

SETUP. B = [-2,2]^2, sigma(t)=max(t,0). Family N(w,delta;nu) = [2,2,3,1]:
u1 = w*x1+delta, u2 = x2; level-2 rows (1,-nu),(1,-nu),(0,1); out (1,-1,1).
Pattern s=(s1,s2), CLOSED convention: P(s) = {x in B: u1>=0 iff s1=1}
intersect {x in B: u2>=0 iff s2=1}. Masked forms: m1(s)=m2(s)=s1*u1 -
nu*s2*u2, m3(s)=s2*u2. Joint (s,t): P(s) intersect the t_i-sides; dims.
An "origin" net has w=0, delta=0: u1 = 0 identically.

TASK. Let Op = N(0,0,1) and Om = N(0,0,-1) (u1 is identically 0 in both).
1. Compute the parent regions: since u1 = 0 everywhere, BOTH s1=0 and
   s1=1 select the whole box (0>=0 and 0<=0 both hold). Confirm all
   four parents are feasible and full-dimensional, with the s1-bit
   invisible in the regions (the "double cover"), and compute the
   masked forms: verify m_i((0,s2)) = m_i((1,s2)) identically (u1=0).
2. FD joints: at the (·,0) parents all masked forms vanish (bloom);
   at the (·,1) parents compute the joint tables. Determine the FD
   joint sets for Op and Om. (Expected shape: for Op the (·,1) FD
   joints should involve t1=t2=0 with the -nu*u2 = -x2 form's sides;
   for Om the +x2 form's sides; check which t-slots are full-dim and
   record the FD t-set per parent for each net.)
3. SELF-TRANSPORTS of Op: with eps1 choices {(0,0),(1,0)} (both
   viable: the s1-flip is invisible), pi1 = identity, and pi2 ranging
   over all 6 permutations with a FORCED eps2 per pi2 (derive the
   forcing from your FD tables: the image of the (·,1) FD joint set
   must equal the target FD joint set), count the total. The
   published claim: total = 12 = 2 (eps1) x 6 (pi2) x 1 (forced eps2
   each). Verify or refute, showing the forcing computation for at
   least two pi2 values.
4. COMPLEMENT TRANSPORTS Op -> Om: again eps1 in {(0,0),(1,0)}, and
   the FD joint sets now differ (the x2-form signs flip); derive the
   forced eps2 per pi2 and the total. Published claim: 12 as well,
   with eps2 = (1,1,0)-type flips (complementing the dupe bits).
   Verify or refute.
5. Write your complete derivation and verdict to
   /Users/yannikheizmann/github/research/audits/scratch-critic/out-B4.md

Do not modify any repository file except out-B4.md. Do not run git.
Reply with "B4-DONE" and your one-line verdict.
