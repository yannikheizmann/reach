# CHUNK C — proof audit of the (erratum-patched) M005 §6.5 theory

You are an independent mathematical critic with no prior context.
Read the theory section yourself and judge it. Strong validation
only: a FLAW requires a demonstrated error (a counterexample, a failed
check, or a broken proof step); speculative doubts are QUESTION, never
FLAW; a no-issue verdict is a fine outcome. Do not invent problems.

FILE: /Users/yannikheizmann/github/research/math/notes/M005-qdadd-phase-diagram.md
Read §1 (setup), §6 (Thm 1', Prop 2'), and the whole of §6.5 (starts
at the header "## 6.5"). §6.5 contains: Theorem eps-A with erratum
E-1, Theorem eps-B with erratum E-2, Theorem 1'' (strata), the census
paragraph, Prop 2''-FD + the certificate-vs-criterion corollary, the
raw-state remark, Conjecture eps1, and the honest-scope paragraph.

AUDIT CHECKLIST (verdict per item: VERIFIED / FLAW / QUESTION / PARTIAL,
with your evidence):
C1. Theorem eps-A as now labeled: "census-certified over the
    universe; hand mechanism for the T1-survivor classification + T2
    kill; full case analysis for the general family OPEN". Is the
    label consistent with the proof text that follows it? Is the
    T1-survivor classification (internal-cone; mirror L0xL1; same-side
    s2-flips) sound? Is the T2 slot-table-mismatch mechanism
    plausible and correctly argued for the concrete instances given
    (C_I pairs: dim-1 slots at t1=0 or t2=0 vs all-dim-2; mirror
    pairs: 8 x dim-2 vs 2 nonempty + 6 None/1)?
C2. Erratum E-1's honesty: does the note correctly describe what was
    wrong and what changed?
C3. Theorem eps-B with the REPAIRED F0 definition (dim-symmetric on
    relevant parents AND terminal-invariant): is the closure argument
    sound? Is "eps2, eps2' in S implies eps2 XOR eps2' in F0" now
    justified (including the structural-backward step: a bit whose
    flip changes no joint dim on a parent forces the row's masked
    form to vanish on that parent; a bit whose flip changes no FD
    terminal key with a live nonzero-weight row forces the zero
    form)? Is the note about output-dead interior-cut rows being a
    possible fourth mechanism (absent from the universe) labeled as
    a QUESTION/prediction rather than a claimed fact?
C4. Theorem 1'' (15 strata, counts, the C_IIb-edge0 catch, the axis
    folds, tilted-axis own class): does the text anywhere claim more
    than the census universe supports?
C5. Prop 2''-FD: soundness ("the transport proof moves only FD data")
    and the completeness-within-universe claim, and the separation
    corollary (Prop 2' literal hypothesis sufficient-not-necessary,
    28 mixed pairs): are the claims scoped correctly ("within the
    censused universe")?
C6. Conjecture eps1: is it labeled CONJECTURE with mechanisms proved
    and general necessity open? Is the U/C-merge moral stated as an
    observation, not a theorem?
C7. The honest-scope paragraph: does it match what the section
    actually claims? Are the two errata recorded transparently?

Write your report to
/Users/yannikheizmann/github/research/audits/scratch-critic/out-C.md:
per-item verdicts with evidence, then a final line
"OVERALL: <N> FLAW / <N> QUESTION / <N> VERIFIED" (describe any FLAW
in one line each).

Do not modify any repository file except out-C.md. Do not run git.
Reply with "C-DONE" and the OVERALL line.
