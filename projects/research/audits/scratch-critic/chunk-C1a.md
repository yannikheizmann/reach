# MICRO-CHUNK C1a — one-verdict audit: Theorem eps-A + erratum E-1

You are an independent mathematical critic with no prior context.
Judge ONE theorem and its erratum. A FLAW requires a demonstrated
error (counterexample, failed check, or broken proof step);
speculative doubts are QUESTION, never FLAW; a no-issue verdict is a
fine outcome. Do not invent problems.

READ: /Users/yannikheizmann/github/research/audits/scratch-critic/m005-thmA-excerpt.md
(a verbatim excerpt: a section header, Theorem eps-A with its proof
mechanism, and erratum E-1). Setup context if needed: B = [-2,2]^2;
level-1 forms u1 = w*x1+delta, u2 = x2; masked level-2 dupe forms
m1(s)=m2(s)=s1*u1 - nu*s2*u2, m3(s)=s2*u2; T1 compares parent-region
dimension profiles under s -> pi1(eps1 XOR s); T2 compares full
joint-dimension tables (s,t) under the induced map. C_III-type nets
have only the s1=0 parents full-dimensional ("L0"); C_II-type only
the s1=1 parents ("L1"); C_I-type have all four ("ALL4" / internal
cone).

TASK. Answer in at most 6 short paragraphs, written to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-C1a.md:

1. Is the theorem's STATUS LABEL ("CENSUS-CERTIFIED over the
   universe ... full case analysis for the general family OPEN")
   honest given the proof text that follows it?
2. Is the T1-survivor classification sound (three classes:
   internal-cone; mirror L0xL1; same-side s2-flips)? Spot-check one:
   for a mirror pair (A with s1=0-parents live, B with s1=1-parents
   live, both full-dimensional on their live sides), does eps1=(1,0)
   with pi1=id really pass T1?
3. Is the T2 slot-table-mismatch mechanism correctly argued for the
   two concrete instances (C_I pairs: A's (1,0)-block has dim-1 slots
   at t1=0 or t2=0 while B's (0,0)-block is all-dim-2; mirror pairs:
   A's (0,0)-block 8 x dim-2 vs B's (1,0)-block 2 nonempty + 6
   None/1)?
4. Does erratum E-1 correctly describe what was wrong and what
   changed?

End the file with the line:
"VERDICT: <VERIFIED or FLAW or QUESTION> — <one sentence>"
Do not modify any other repository file. Do not run git.
Reply with "C1a-DONE" plus the VERDICT line.
