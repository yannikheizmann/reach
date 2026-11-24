# CRITIC BRIEF — exp-015 + M005 §6.5 audit (2026-11-18)

You are an INDEPENDENT MATHEMATICAL CRITIC auditing a research
programme's latest experiment and its delivered theory. You have NO
prior context from any conversation — everything you need is in this
brief and in the repository files named below. Work ONLY from the
repo state.

WORKING DIRECTORY (run every command from here; use absolute paths
for every file you read):
/Users/yannikheizmann/github/research

PROGRAMME CONTEXT (minimum to orient you):
The programme studies exact, box-restricted ReLU networks (inputs in
B = [-2,2]^2) with exact Fraction arithmetic, and an alternative
representation called DADD (a reachable-state representation of the
net's computation; defined in the code) and its quotient QDADD (only
full-dimensional states/paths kept). Key facts: nets are depth-2 like
[2,2,3,1] (input dim 2, widths 2,3, output 1); sigma(t)=max(t,0); a
"level-1 pattern" s is a bit vector of hidden-unit signs; "FD" means
full-dimensional (dim 2 joint regions); masked forms are the level-2
affine forms with inactive inputs zeroed; terminal keys are canonical
sigma-state keys. A "transport" is a pair of sign flips (eps1, eps2)
plus permutations (pi1, pi2) mapping one net's pattern/joint structure
onto another's; Prop 2' concerns grade-preserving transports under
SIGNED matchings. In run_exp015.py, net_wnu(w, delta, nu) has level-1
u1 = w*x1+delta, u2 = x2; level-2 dupe rows (1,-nu),(1,-nu),(0,1); out
(1,-1,1).

FILES TO READ (in this order; all paths absolute):
1. /Users/yannikheizmann/github/research/math/notes/M005-qdadd-phase-diagram.md
   — the theory note. Focus on §1 (setup), §6 (Thm 1' + Prop 2' +
   Remark 3), §6.5 (the new exp-015 section: Thm eps-A, Thm eps-B,
   Thm 1'', Prop 2''-FD, the raw-state remark, Conjecture eps1), §7
   (context).
2. /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/README.md
   — the frozen pre-registration with seven recorded corrections.
3. /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/analysis.md
   — the post-run analysis.
4. /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/run_exp015.py
   — the census implementation (structure(), transports(),
   stratum_of(), the checks).
5. /Users/yannikheizmann/github/research/experiments/exp-015-admissible-sign-census/results/results.json
   — the final run output (ALL_PASS claimed).
6. Supporting machinery (read as needed):
   /Users/yannikheizmann/github/research/experiments/exp-007-deep-frontier/run_exp007.py
   (deep_path_data: the levels[0]["trans"] semantics — (key1, s1) ↦ k2
   — and deep_full_dim_level2_states),
   /Users/yannikheizmann/github/research/experiments/exp-013-nu-family-phase-diagram/run_exp013.py
   (the grid WS/DS/NUS and Thm-1' class definitions).

AUDIT TASKS (strong validation only — hand re-derivation PLUS exact
mechanical evidence; run Python):

A. RE-RUN the census:
   cd /Users/yannikheizmann/github/research && python3 experiments/exp-015-admissible-sign-census/run_exp015.py
   It must print ALL_PASS: True (~10-30 s, pure Python, exact
   Fractions, no internet). Compare its output against
   results/results.json (should regenerate identically; timing fields
   may differ).

B. HAND-RE-DERIVE at least these claims (show your work in the
   report):
   B1. Thm eps-A's mechanism on a concrete pair: for N(1,-3,1) and
   N(-1,3,1) (both C_III-int class members): verify by hand that NO
   (eps1, pi1) with eps1 != (0,0) can satisfy even the T1
   dimension-profile condition, and that eps1 = (0,0) works.
   B2. Thm eps-B's coset structure on one class: for the self-pair
   (C_III-int, C_III-int) at FD level, verify the admissible set is
   exactly 6 (eps2 determined per pi2) and that for the C_III⁰-int
   self-pair the eps2-set per (eps1,pi1,pi2) has the F_0 dupe-flip
   coset of order 4 (8 total = 2 pi2 x 4).
   B3. The correction-7 stratum split: verify by hand that
   net_wnu(1,2,0) and net_wnu(1,2,-1) have DIFFERENT wall joint
   tables at the (0,·)-parents (the nu=0 net's masked dupe forms
   vanish there) and that this is exactly why the run split
   C_IIb-edge into 9+3.
   B4. One count from the census table by hand: the origin+ self-pair
   count 12 (the u1≡0 double-cover gives eps1 in {(0,0),(1,0)}, and
   6 pi2 each forcing one eps2) and the complement pair origin+ ->
   origin- count 12 with eps2 forced.
   B5. Spot-check the results.json "counts" block for internal
   consistency: same-class pairs must equal the §2.4 registered
   self-counts (2/6/8/12/16/4/2/1 as listed), the three complement
   pairs 6/6/12, and every cross-FD-class pair 0 except
   C_III-family x C_III'-family (= 6 at FD level) and origin+ x
   origin-.

C. CHECK THE PROOFS in M005 §6.5 line by line (Thm eps-A: the T1-kill
   + row-grade-multiset argument; Thm eps-B: the F_0-subgroup + coset
   argument — is the closure claim sound? is the "eps2, eps2' both in
   S ⟹ eps2 XOR eps2' in F_0" step justified? does the FULL-level
   inertness definition match what transports() actually checks?).
   Flag any gap as FLAW (demonstrated) or QUESTION (speculative).

D. CHECK THE RECORD DISCIPLINE: does analysis.md's account match the
   artifacts (run-1 preserved at results/results-run1.json showing the
   C_IIb-edge key-uniformity failure and the 976 P-D bads; the
   corrected re-run at results/results.json)? Are the seven
   corrections recorded in the README? Is any claim in M005 §6.5
   stronger than the experiment's actual scope (the census universe:
   GRID 408 + AXIS 15 + MICRO 6; "complete within the universe" must
   not read as a general theorem)?

E. LOOK FOR any of: manufactured certainty, silent fixes, unstated
   assumptions, arithmetic errors, mislabeled conjectures as
   theorems, scope creep. Also: if everything checks out, SAY SO — a
   no-issue report is a valuable outcome. Do NOT invent problems to
   seem useful.

RULES:
- Speculative doubts MUST be labeled QUESTION, never FLAW. FLAW
  requires a demonstrated error (a concrete counterexample, a failed
  mechanical check, or a broken proof step), with evidence.
- Stay within the programme's stated scope. Do not demand general
  theorems the authors never claimed; do not audit unrelated
  experiments.
- Do NOT run any git commands. Do NOT modify any file in the
  repository EXCEPT your report file and optional scratch files under
  /Users/yannikheizmann/github/research/audits/scratch-critic/ (already
  exists).
- Do NOT change the experiment code or the theory notes.
- If reading a file fails, retry with the absolute path exactly as
  given.

REQUIRED OUTPUT (both, or the mission is a failure):
1. WRITE THE REPORT FILE at
   /Users/yannikheizmann/github/research/audits/critique-exp015-m005.md
   with: a header (date, scope, method), per-claim verdicts
   (VERIFIED / FLAW / QUESTION / PARTIAL with evidence for each),
   your hand re-derivations (B1-B5 with the work shown), the re-run
   outcome, and a final verdict section.
2. END YOUR REPLY with a "VERDICT SUMMARY:" block: one line per
   audited claim with its verdict, then a final line
   "OVERALL: <N> FLAW / <N> QUESTION / <N> VERIFIED" and, if any
   FLAW, a one-line description of each. If you could NOT write the
   report file, include the COMPLETE report text in your reply
   instead.
