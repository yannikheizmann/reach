# MICRO-CHUNK B4m — check the origin counts by re-derivation

You are an independent verifier with no prior context. Verify each
statement below by your own re-derivation. Keep your written output
SHORT: at most 45 lines. Exact rational arithmetic.

SETUP. B = [-2,2]^2, sigma(t)=max(t,0); N(w,delta;nu) = [2,2,3,1]:
u1 = w*x1+delta, u2 = x2; level-2 rows (1,-nu),(1,-nu),(0,1); out
(1,-1,1). Patterns s=(s1,s2), CLOSED convention: P(s) = {x in B:
u1>=0 iff s1=1} intersect {x in B: u2>=0 iff s2=1}. Masked forms
m1(s)=m2(s)=s1*u1 - nu*s2*u2, m3(s)=s2*u2. Joint (s,t): region =
P(s) intersect the t_i-sides; dim(s,t); FD means dim 2 with the
parent also dim 2. Zero forms make BOTH t-sides the full parent.
A transport maps s -> pi1(eps1 XOR s), t -> pi2(eps2 XOR t), with
eps1 in {0,1}^2, pi1 in S2, eps2 in {0,1}^3, pi2 in S3.

STATEMENTS TO CHECK (verify or refute each, briefly showing work):

S1. For Op = N(0,0,1): u1 = 0 identically, so all four parents are
    feasible and 2-dimensional (the double cover: s1 is invisible in
    the regions), and the masked forms satisfy m_i((0,s2)) =
    m_i((1,s2)) identically. The FD joints: at the (·,0) parents
    all masked forms vanish (so all 8 t-slots are FD); at the (·,1)
    parents m1 = m2 = -x2, m3 = x2, and the FD t-slots are
    {t1=0, t2=0} x {t3=1}... verify: with m1 = -x2 on {x2>=0},
    t1=1 requires {-x2 >= 0} intersect {x2>=0} = the line {x2=0}
    (dim 1), t1=0 requires no cut; t3=1 requires {x2>=0} = parent;
    so the FD slots at (·,1) are t in {000, 001}? Check carefully:
    with the constraint sets as written, list the FD t-slots at
    parent (0,1).

S2. Self-transport counting for Op: eps1 in {(0,0),(1,0)} are both
    viable (the s1-flip is invisible: same parent regions, same
    masked forms), pi1 must be id or not? — check whether pi1 can
    swap positions. Then, for each pi2 in S3 (6 options), the FD
    slot sets at the (·,1) parents pin eps2 (the image of the FD
    set must equal the FD set). Conclude the total count is 12 =
    2 x 6 x 1.

S3. For the complement pair Op -> Om with Om = N(0,0,-1) (m1 = m2 =
    +x2 at the (·,1) parents): the FD slot sets at (·,1) differ,
    and for each pi2 the eps2 is forced to complement the dupe bits
    (an eps2 of the (1,1,0)-type per pi2). Conclude the total is
    also 12 = 2 x 6 x 1 with eps2 forced rather than free.

OUTPUT: write your answers to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-B4m.md
(<= 45 lines). Do not touch other files. No git.
Reply with "B4m-DONE" plus one line per statement: S1..S3 VERIFIED or REFUTED.
