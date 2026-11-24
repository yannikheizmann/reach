# CHUNK B1 — independent hand re-derivation: the mirror-pair T1/T2 mechanics

You are an independent mathematical verifier with no prior context.
Everything you need is in this file. Do the derivation yourself with
exact rational arithmetic; do NOT look up the answer in the repository.

SETUP. B = [-2,2]^2 (the box). Nets are depth-2 ReLU with sigma(t)=max(t,0).
The family N(w, delta; nu) is [2,2,3,1]:
  level-1 affine forms: u1 = w*x1 + delta, u2 = x2
  level-2 rows (affine forms in the sigma-outputs): (1,-nu), (1,-nu), (0,1); biases 0
  output weights (1,-1,1), bias 0.
A level-1 pattern s = (s1,s2) in {0,1}^2 uses the CLOSED convention:
  parent region P(s) = {x in B : (u1(x) >= 0 if s1=1 else u1(x) <= 0)
                                 and (u2(x) >= 0 if s2=1 else u2(x) <= 0)}
  dims1(s) = dimension of P(s) (2, 1, 0), or None if P(s) is empty.
Masked level-2 forms at pattern s (inactive level-1 outputs are zeroed):
  m1(s) = m2(s) = s1*u1 - nu*s2*u2,   m3(s) = s2*u2.
A joint (s,t), t = (t1,t2,t3) in {0,1}^3, has region
  P(s) intersect {x: (m_i(s)(x) >= 0 if t_i=1 else m_i(s)(x) <= 0), i=1,2,3}
and dimension dim(s,t) in {None,0,1,2}.
A transport maps s -> pi1(eps1 XOR s) and t -> pi2(eps2 XOR t), where
eps1 in {0,1}^2, eps2 in {0,1}^3, and pi1, pi2 are position permutations.
CHECK T1 (full level): for every s: dims1_A(s) == dims1_B(pi1(eps1 XOR s)).
CHECK T2 (full level): for every (s,t): dim_A(s,t) == dim_B(pi1(eps1 XOR s), pi2(eps2 XOR t)),
treating infeasible joints as None.

TASK. Let A = N(1,-3,1) and B = N(-1,3,1).
1. Compute dims1 for all four patterns of A and of B (show the regions).
2. Determine ALL (eps1, pi1) with eps1 != (0,0) that pass T1 for the
   ordered pair (A,B). State the pattern of which pass and which fail.
3. Take one passing (eps1,pi1) with eps1=(1,0), pi1 the identity. Compute
   the full joint-dim tables of A at parent (0,0) (all 8 values of t)
   and of B at parent (1,0) (all 8 values of t). Explain whether ANY
   choice of (eps2,pi2) can make T2 hold at these mapped blocks, and why.
4. VERDICT: is the following published claim correct for this pair?
   "Mirror pairs like this one pass T1 with eps1=(1,0) (the live parent
   sides are swapped) and are killed only at T2, because the u1-free
   block tables (all-zero masked forms -> every t-slot full-dim) cannot
   match the u1-carrying block tables (forced-positive live forms ->
   most t-slots empty or degenerate) under any cube isometry."
5. Write your complete derivation and verdict to
   /Users/yannikheizmann/github/research/audits/scratch-critic/out-B1.md

Do not modify any repository file except out-B1.md. Do not run git.
Reply with "B1-DONE" and your one-line verdict.
