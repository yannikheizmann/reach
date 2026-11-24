# CHUNK C1 — proof audit (part 1): Theorem eps-A + erratum E-1, Theorem eps-B + erratum E-2

You are an independent mathematical critic with no prior context. Strong
validation only: a FLAW requires a demonstrated error (a counterexample,
a failed check, or a broken proof step); speculative doubts are
QUESTION, never FLAW; a no-issue verdict is a fine outcome. Do not
invent problems.

FILE: /Users/yannikheizmann/github/research/audits/scratch-critic/m005-s65-excerpt.md
Read this file (it is a VERBATIM excerpt of §6.5 of the theory note
M005, extracted for convenience; judge the text as written). You may
skim §1 of the full note
(/Users/yannikheizmann/github/research/math/notes/M005-qdadd-phase-diagram.md)
for definitions if needed. Audit exactly these items:

ITEM 1 (Theorem eps-A): the theorem is labeled "CENSUS-CERTIFIED over
the universe ... hand mechanism for the T1-survivor classification +
T2 kill derived; the full case analysis for the general family OPEN
(erratum E-1)". Check: (a) is the label honest given the proof text
that follows? (b) is the T1-survivor classification sound — the three
classes (internal-cone pairs; mirror L0xL1 pairs with eps1 in
{(1,0),(1,1)}; same-side s2-flips with eps1 in {(0,1),(1,1)})? (c) is
the T2 slot-table-mismatch mechanism correctly argued for the two
concrete instances given (C_I pairs: dim-1 slots at t1=0 or t2=0 vs
all-dim-2; mirror pairs: 8 x dim-2 vs 2 nonempty + 6 None/1)?

ITEM 2 (Erratum E-1): does the erratum note correctly describe what
was wrong (the claim "T1 kills all stratum combinations except the
internal cone" was false) and what changed (survivor classification +
slot-table language replacing the "row-grade multiset" language)?

ITEM 3 (Theorem eps-B): the F0 definition is "flips f (conjugated by
pi2) whose flipped target rows are BOTH (a) dim-symmetric on the
relevant parents — every flipped row's masked form vanishes
identically ON each relevant parent region — AND (b)
terminal-invariant — on FD-relevant parents the masked form is the
zero FORM (killing its output coefficient) or the row's output weight
is 0". Check: (a) is F0 closed under XOR (the claimed reasons)? (b) is
the step "eps2 in S, f in F0 implies eps2 XOR f in S" sound (T2 via
the f-stabilized image set; T3 via unchanged terminals)? (c) is the
step "eps2, eps2' in S implies eps2 XOR eps2' in F0" sound, including
the structural-backward argument (a bit whose flip changes no joint
dim on a parent forces the row's masked form to vanish on that
parent; a bit whose flip changes no FD terminal key with a live
nonzero-weight row forces the zero form)? (d) is the
output-dead-interior-cut-row possibility correctly labeled a QUESTION/
prediction, not a fact?

VERDICTS: for each item, VERIFIED / FLAW / QUESTION / PARTIAL with
your evidence (quote the exact lines you judge).

OUTPUT: write your report to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-C1.md
End it with the line "OVERALL: <N> FLAW / <N> QUESTION / <N>
VERIFIED" (describe any FLAW in one line each).
Do not modify any other repository file. Do not run git.
Reply with "C1-DONE" plus the OVERALL line.
