# Critique of exp-016 (fourth-mechanism probe) + M005 §6.5 addendum

Date: 2026-11-18 (same day as the registered run). Mechanism:
CHUNKED per knowledge/CRITIC-PROTOCOL.md (whole-task launches
deprecated in this environment). Chunks: A16 (independent
recount), B16 (adversarial Claim-A counterexample search), C16
(record discipline). All chunk files + outputs preserved under
audits/scratch-critic/.

## Chunk outcomes

### A16 — independent recount: VERIFIED / PASS
Fresh-context critic wrote its OWN T1/T2/T3 enumeration (no
transports() import; audits/scratch-critic/exp016-A16.py) and
compared against results.json for the four load-bearing pairs:
D4×D4 = 2 (identity + pure eps2 flip), D5×D5 = 4 (the exact
4-tuple set incl. the ((1,1),swap,00,id) map), D1×D1p = 0,
D3×D3 = 1 of 384. Main-agent verification: report read, script
grep-checked (no transports() call), script RE-RUN by main agent —
reproducible PASS. Third agreeing implementation (transports(),
the registered stage-mirror, A16). VERDICT: PASS.

### C16 — record discipline: VERIFIED / PASS 7/7
Fresh-context critic checked: (1) P1–P6 verdicts match results.json
exactly; (2) correction log covers the round-1 falsification + the
three adjudication-code fixes; (3) Claim A labeled conjecture-grade
everywhere, never proved/theorem; (4) D5's degeneracy flagged at
every use; (5) §9's embedded run-output block matches the file;
(6) §7's probe-output copy matches; (7) cross-validation PASS +
cost numbers quoted. Main-agent verification: my own mechanical
check reproduced BOTH reported cosmetic discrepancies exactly
(§9: 25/25 lines match, 6 elided lines restated in prose; §7: 44/44
lines match modulo 5 Fraction-repr renderings). FIX APPLIED: both
"verbatim" captions corrected to be literally accurate. VERDICT:
PASS 7/7 (with two cosmetic findings, fixed).

### B16 — adversarial Claim-A search: 3 silent failures, then
### main-agent execution → ERRATUM E-3 (a real finding)
The do-the-search chunk type died silently three times (B16
original; B16a/B16b relaunches — no report files, no replies),
while A16/C16 landed; consistent with the exp-015 envelope finding
(longer multi-step chunk tasks fail more). Per the exp-015 coverage-
gap precedent, the search was executed MAIN-AGENT-SIDE
(audits/scratch-critic/exp016-B16-main.{py,md}) with these
parameters: 630 unique designed candidates, classes C1–C5 (c=0
single-u readers; c≠0 rows; duplicate-ish pairs; symmetric
readings; D1-pattern variants), all verified in-class (dims1 ≡ 2),
exact Fractions, T1+T2 enumeration over all (eps1, pi1, eps2, pi2),
mechanical exemption classification (masked forms computed exactly;
duplicate = exactly proportional (reading, bias); forced = strictly
one-signed on every parent's open interior by exact rational
sampling).

FINDING (E-3, genuine): the registered Claim A headline sentence is
FALSE — 15 candidates (all the same D1-pattern net structure) have
the T1+T2-passing flip ((0,0),(1,0),π₁=swap,π₂=id) whose flipped
rows are exempt under NEITHER registered clause. Main-agent
first-hand verification: stage_check(D1,D1,full, ...) = "T3" (i.e.
passes T1+T2) and the tuple is NOT in transports(D1,D1,"full") —
the passage is exactly what Claim A's own step 2 describes; the
headline contradicted the sketch. CORRECTED claim (pure mechanism
impossible; escapes = census mechanisms + D1-pattern compound +
terminal-constancy) is SUPPORTED by the search: 615 no-flip,
15 all-compound, 0 pure. Corrections applied same day under
erratum discipline (exp-016 README §5; analysis.md; M005 §6.5
addendum; STATE finding 20(c); cycles session 9 addendum).
Registered P1–P6 verdicts unaffected.

## Independent verification of the main-agent search

Chunk B16v (re-run + adversarial review) LANDED and was VERIFIED
first-hand by the main agent: (1) re-run reproduces the committed
log byte-identically (main agent re-ran it too: no git diff);
(2) independent machinery spot-check of the D1 instance agrees
with the main agent's own check (transports = identity only; the
flagged tuple passes T1+T2, dies at T3; row 0 = bloom@(0,0),
cut x1-x2@(1,1), forced-with-segment@mixed — the compound, not
pure); (3) adversarial review: the T1+T2 mirror is faithful and
looser than the full certificate (cannot reject a genuinely
admissible tuple); the refute/exempt gate cannot HIDE a pure
counterexample (form-vanishing cannot fire on an interior cutter;
duplicate fires only on exactly-proportional (reading, bias);
exempt-flip = 0 empirically); enumeration exhaustive; "non-exempt"
over-reports relative to the corrected claim — the SAFE direction.
No holes found. VERDICT: PASS.

## Overall audit verdict

- 0 outstanding FLAW in the registered census (A16 three-way
  agreement; C16 7/7).
- 1 FLAW in a registered CLAIM'S WORDING (Claim A headline) —
  falsified by the adversarial search, corrected same day (E-3);
  the corrected boundary is sharper and search-supported.
- 2 cosmetic record findings (captions) — fixed.
- Chunk-envelope data point: do-the-search chunks failed 3/3;
  recount/review chunks landed 2/2 (consistent with exp-015).
