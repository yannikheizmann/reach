# MICRO-CHUNK C1b — one-verdict audit: Theorem eps-B + erratum E-2

You are an independent mathematical critic with no prior context.
Judge ONE theorem and its erratum. A FLAW requires a demonstrated
error (counterexample, failed check, or broken proof step);
speculative doubts are QUESTION, never FLAW; a no-issue verdict is a
fine outcome. Do not invent problems.

READ: /Users/yannikheizmann/github/research/audits/scratch-critic/m005-thmB-excerpt.md
(a verbatim excerpt: a section header, Theorem eps-B with its
repaired F0 definition and coset proof, and erratum E-2). Setup
context if needed: transports map source patterns/joints to target
ones via bit-flips eps and permutations pi; the admissible eps2-set S
is the set of target bit-flips making all transport checks pass;
"FD" = full-dimensional joints; the census observed |F0| in {1,4}.

TASK. Answer in at most 6 short paragraphs, written to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-C1b.md:

1. Is the REPAIRED F0 definition (dim-symmetric: the flipped row's
   masked form vanishes identically ON each relevant parent region,
   so both t-sides are the full parent; AND terminal-invariant: the
   masked form is the zero FORM on FD-relevant parents, or the row's
   output weight is 0) sufficient for the claimed preservation
   steps? Which clause fails if dropped?
2. Is the closure argument (F0 closed under XOR; eps2 in S, f in F0
   implies eps2 XOR f in S; eps2, eps2' in S implies eps2 XOR eps2' in
   F0, including the structural-backward step) sound as written?
   Name any gap you see.
3. Does erratum E-2 correctly describe what was wrong (the "output
   weight 0" disjunct alone was insufficient: an output-dead row with
   a live masked form has bit-dependent joint dims) and what changed?
4. Is the output-dead interior-cut-row possibility correctly labeled
   a QUESTION/prediction rather than a fact?

End the file with the line:
"VERDICT: <VERIFIED or FLAW or QUESTION> — <one sentence>"
Do not modify any other repository file. Do not run git.
Reply with "C1b-DONE" plus the VERDICT line.
