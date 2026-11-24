# λ90 launch prompt — STAGED 2026-11-21 (fires ONLY when the exp-041
# full run has landed and the orchestrator's first-hand landing
# verification is recorded; exp-041 = FG-P2, the H003 jump-vector
# skeleton census)

Launch mechanics: background subagent, agent: general, model
trustedtokens/tng-internal/zai-org/GLM-5.3-long-context#low.
WRITE-FIRST mandate (the λ79 lesson — two silent deaths before the
write-first mandate worked). Auditor compute: minutes-scale, nice 20,
single-CPU, exact Fractions; no new heavy jobs.

## Prompt body (verify paths/line numbers against the tree at firing
## time before sending)

You are λ90 — the INDEPENDENT ADVERSARIAL SECOND HAND for exp-041
(FG-P2: passive jump-vector identification of the wall skeleton),
unit ONE HUNDRED-TEN. Work in /Users/yannikheizmann/github/research.
Fresh session, adversarial stance: your job is to FALSIFY the
landing, not to confirm it. Worker results are PROVISIONAL until
your landing is adjudicated; your own report is likewise subject to
the orchestrator's first-hand re-verification of every catch.

OBJECTS: experiments/exp-041-fg2-jumpvector-skeleton/ (run_fg2.py,
the 28 results-net*.json files, run-output.txt, smoke-output.txt,
README.md incl. the launch review), the frozen prereg
knowledge/frontiers/FG/PREREGISTRATION-FG-P2.md (ALL sections — the
P1/P2-recall/P2-precision/P3 bars and the FLAW path), the probe-grade
expectations F6/F7/F8 in the README (the parallel-distance census;
the functional-extent census; the expected-miss model).

YOUR DUTIES (exact Fractions in every check that feeds a verdict;
seconds-to-minutes compute only, nice 20):

1. DETERMINISM + REPLAY: the pinned LCG makes every (net, ε) stream
   deterministic — re-run ONE net end-to-end (e.g. net 2) at each ε
   and byte-compare against its results-net2.json (modulo timing);
   re-run the smoke and compare to smoke-output.txt (modulo timing).
2. INDEPENDENT RE-DERIVATION (the heart): with YOUR OWN code (the
   frozen exp-028 loader import is fine; no import of run_fg2's
   engines): (a) rebuild the ground-truth wall skeleton for ≥ 5 nets
   (your own wall enumeration from the net's exact region
   machinery), confirm the registered wall counts and the
   functional/dead/off-box classification; (b) for ≥ 3 nets verify
   the jump oracle: pick sampled points on functional walls and
   verify the two-sided gradient difference is nonzero and
   perpendicular (rank one) by YOUR OWN exact evaluation — and on
   dead walls, zero; (c) verify the P1 landing: the piece-merge
   phenomenon (zero-jump subsegments ON functional walls) — confirm
   the per-wall zero-jump-subsegment counts and per-subsegment jump
   values on ≥ 3 nets, and attack the corrected lemma statement
   ("nonzero perpendicular jump on the FUNCTIONAL EXTENT; dead walls
   zero everywhere") — try to find a counterexample-instance within
   the stored data (a functional subsegment with zero jump, or a
   dead subsegment with nonzero jump); (d) the net-24 partial
   recall (recall_ge_half = 4/5 at ε = 1/16): identify the missed
   wall, its on-box length, its jump values, and its functional
   extent — adjudicate 0.7%-model-event vs systematic class per the
   prereg's REFUTED branch and the F8 baseline; (e) verify the
   P2-precision stress-rung predictions (the parallel-distance
   precision-loss sets at ε = 1/4 and 1/8 vs the F6 census: {1, 4,
   20, 29, 30, 23, 27} at 1/4; {1, 4} at 1/8 — the F6 erratum: both
   nets-1/4 pairs at exactly 1/6, NO 1/8 pair exists).
3. THE BARS: re-adjudicate P1 (false-as-stated expected — the
   corrected statement's evidence), P2-recall (the ℓ ≥ 1/2
   denominator honesty — walls below 1/2 REPORTED not dropped), and
   P2-precision (spurious exhibits attributed or precision = 1) from
   the per-net JSONs, recomputing every quantity you cite.
4. ATTACK THE COUPON FIT: the C6 functional-extent vs full-length
   model distinction — verify the executor's vote counts are
   consistent with the FUNCTIONAL-EXTENT coupon model on ≥ 2 nets
   (the stored per-subsegment data makes both fits computable).
5. COUNTEREXAMPLE SEARCH: any wall detected by the probe that the
   ground truth lacks (spurious-family exhibit); any functional wall
   invisible at ALL THREE rungs (a systematic invisibility class —
   a RESULT per the falsifier-fires-success doctrine); any parallel
   pair closer than 1/6 contradicting F6; any discard or oracle-fail
   pattern the run-output hides.
6. WRITE: report to audits/critique-l90-exp041-jumpvector-census.md
   (verdict table up top: ACCEPT / REJECT / REJECT-AND-REPAIR;
   catches labeled CATCH-n with path+line citations and first-hand
   evidence). Scratch to audits/scratch-l90/. Register your remit at
   the knowledge/CRITIC-PROTOCOL.md tail. Do NOT edit any landing
   artifact. WRITE-FIRST: create the report file early with a
   skeleton, append incrementally, save after each section.

## ADDENDUM at firing (2026-11-21, post-landing): the landing's
## corrected miss model is IN SCOPE for attack

The orchestrator's landing layer (README, FULL-RUN RESULTS section)
registers: the F8 census REFUTED (two probe-grade errors — the
48-point direction lattice's E|(p,q)·n̂| ≈ 0.41–0.53·ε instead of ε;
P(Poisson ≤ 1) from the ≥2-vote cluster minimum instead of P(0));
the corrected model λ_wall = N·ℓ_func·ē_wall/A with expected misses
2.32 vs 3 observed (P(≥3|Poisson(2.32)) = 0.41); the two
highest-risk walls (net 2 wall 4 at 26.7%, net 27 wall 2 at 16.8%)
exactly the observed misses; the structural corollary λ ∝ ε (the
finest rung is hardest for small-ℓ_func walls — all three misses at
ε=1/16 only); corrected sizing N ≳ 15,500/ℓ_func at ε=1/16; the
stored coupon_fit's c biased down on merged walls (uses full ℓ).
ATTACK ALL OF IT: re-derive the 48-point lattice enumeration
(m²+n² ≤ 16 in 1/64 units), recompute ē_wall per orientation
exactly, re-derive P(≤1) from the cluster code (len(cl) < 2 →
skip), recompute the cohort-wide expected-miss sum independently
(audits/scratch-l90/orchestrator-miss-census.py is the
orchestrator's version — do NOT import it; write your own), and
check the Poisson consistency claim. Also check the landing layer's
aggregate claims against the JSONs (144/2/8 wall split; max votes
390/193/102; the 17 spurious lines / 14 nets at 1/4; 3 at 1/8;
zero at 1/16; nets 1/4 clean at all rungs).
