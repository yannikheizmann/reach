# exp-038b RESULTS LAYER — instantiated 2026-11-21 at landing

**STATUS: INSTANTIATED RESULTS.** Every number below is extracted from
the landed transcript (run-output-b2.txt, 465 lines) and the landed
JSON (results-e038.json), per RESULTS-LAYER-TEMPLATE.md (frozen
2026-11-20). The five blocking cross-checks PASSED (STATE.md, landing
entry): X1 verdict-line == JSON; X2 per-net transcript records ==
JSON (0 mismatches, 56 rungs); X3 56/56 certificate lines verified;
X4 28 nets in exact NETS order; X5 the 13 first-epoch certificates
and localizations BIT-IDENTICAL.

## 1. Census table (28 nets; classification: all INC-BOTH)

| net | walls | triple pts | rung-1 verdict (weights, verified) | rung-2 verdict (weights, verified) | class |
|-----|-------|-----------|------------------------------------|-------------------------------------|-------|
| rand02 | 7 | 9 | INCONSISTENT (40w, Y) | INCONSISTENT (54w, Y) | INC-BOTH |
| rand03 | 5 | 6 | INCONSISTENT (52w, Y) | INCONSISTENT (58w, Y) | INC-BOTH |
| rand05 | 4 | 3 | INCONSISTENT (88w, Y) | INCONSISTENT (140w, Y) | INC-BOTH |
| rand06 | 7 | 9 | INCONSISTENT (110w, Y) | INCONSISTENT (139w, Y) | INC-BOTH |
| rand15 | 4 | 3 | INCONSISTENT (83w, Y) | INCONSISTENT (138w, Y) | INC-BOTH |
| rand22 | 7 | 9 | INCONSISTENT (89w, Y) | INCONSISTENT (271w, Y) | INC-BOTH |
| rand23 | 6 | 6 | INCONSISTENT (64w, Y) | INCONSISTENT (153w, Y) | INC-BOTH |
| rand27 | 6 | 6 | INCONSISTENT (95w, Y) | INCONSISTENT (159w, Y) | INC-BOTH |
| rand30 | 4 | 3 | INCONSISTENT (109w, Y) | INCONSISTENT (161w, Y) | INC-BOTH |
| rand07 | 7 | 9 | INCONSISTENT (52w, Y) | INCONSISTENT (30w, Y) | INC-BOTH |
| rand08 | 7 | 9 | INCONSISTENT (92w, Y) | INCONSISTENT (178w, Y) | INC-BOTH |
| rand09 | 7 | 9 | INCONSISTENT (48w, Y) | INCONSISTENT (100w, Y) | INC-BOTH |
| rand10 | 4 | 3 | INCONSISTENT (96w, Y) | INCONSISTENT (111w, Y) | INC-BOTH |
| rand11 | 3 | 3 | INCONSISTENT (55w, Y) | INCONSISTENT (40w, Y) | INC-BOTH |
| rand12 | 6 | 6 | INCONSISTENT (65w, Y) | INCONSISTENT (94w, Y) | INC-BOTH |
| rand14 | 3 | 3 | INCONSISTENT (67w, Y) | INCONSISTENT (82w, Y) | INC-BOTH |
| rand16 | 4 | 3 | INCONSISTENT (59w, Y) | INCONSISTENT (82w, Y) | INC-BOTH |
| rand17 | 7 | 9 | INCONSISTENT (48w, Y) | INCONSISTENT (106w, Y) | INC-BOTH |
| rand18 | 6 | 6 | INCONSISTENT (90w, Y) | INCONSISTENT (276w, Y) | INC-BOTH |
| rand19 | 7 | 9 | INCONSISTENT (38w, Y) | INCONSISTENT (58w, Y) | INC-BOTH |
| rand20 | 7 | 9 | INCONSISTENT (46w, Y) | INCONSISTENT (161w, Y) | INC-BOTH |
| rand21 | 5 | 6 | INCONSISTENT (71w, Y) | INCONSISTENT (105w, Y) | INC-BOTH |
| rand24 | 5 | 6 | INCONSISTENT (53w, Y) | INCONSISTENT (37w, Y) | INC-BOTH |
| rand26 | 6 | 6 | INCONSISTENT (52w, Y) | INCONSISTENT (74w, Y) | INC-BOTH |
| rand29 | 6 | 6 | INCONSISTENT (120w, Y) | INCONSISTENT (187w, Y) | INC-BOTH |
| rand01 | 4 | 3 | INCONSISTENT (73w, Y) | INCONSISTENT (136w, Y) | INC-BOTH |
| rand04 | 6 | 6 | INCONSISTENT (171w, Y) | INCONSISTENT (174w, Y) | INC-BOTH |
| rand25 | 4 | 3 | INCONSISTENT (103w, Y) | INCONSISTENT (151w, Y) | INC-BOTH |

## 2. Census totals

Verbatim final line:
`VERDICT: 28 nets INCONSISTENT-both-rungs-with-verified-certificates, 0 RESCUED, 0 other; total 47090s`

All 56 rungs (28 nets × 2) resolved by DIRECTLY-VERIFIED dual
certificates (every atom annihilated, integral f = 1). No RESCUED
(cell-wise-proven representable) net; no UNRESOLVED rung; the
24-iteration and 3000-point caps were never hit at resolution
(rand06 r2 ran 15 iterations, the deepest).

## 3. Gate adjudication vs PREREGISTRATION-FC-P3.md (frozen b357419)

- **Primary registered prediction**: "all 28 nets INCONSISTENT at
  rung 1 with verified certificates, and at rung 2 likewise → the
  dual-pair crossing-point forms do NOT complete the K≤2
  vocabulary." **OUTCOME: MATCH.** All 28 nets INCONSISTENT at both
  rungs, all certificates verified. The classical crossing-point
  completion (both readings n_i+n_j; n_i±n_j) FAILS at K≤2-grade for
  the entire certified cohort. The additive-spanning question
  (T-28.6(c)) moves to K≥3-over-union, with the compute boundary
  standing as recorded (union set reaches 32 forms; K=3 ≈ 1.2×10⁵
  atoms — beyond exact-fraction feasibility at census scale; the
  successor prereg FC-P4 governs).
- **Gate K1 (resolution)**: DOES NOT FIRE — every net × rung ends
  RESOLVED with a certificate theorem.
- **Gate K2 (verification)**: DOES NOT FIRE — all 56 certificates
  pass direct independent verification (in-run + the landing
  cross-checks); no rescue claims to cell-wise-verify.
- **Alternative outcomes**: none occurred (0 rescues).

## 4. F-38.1-CANDIDATE statement

**F-38.1 (CANDIDATE, pending its second hand — a NEW λ-number, NOT
λ77):** The DM dual-pair crossing-point form census at K≤2-grade:
for all 28 exp-037-certified non-representable [2,2,2,1] nets, the
classical crossing-point completion forms (new lines through
in-box wall-pair crossings with normals n_i+n_j, enriched by
n_i−n_j at rung 2) do NOT complete the K≤2 vocabulary — every net
admits a directly-verified rational dual certificate (Farkas-type)
annihilating every completion atom, with integral f = 1 over the
sample support. The obstruction is structural (concurrency), not
vocabulary-fixable at this grade: certificate supports localize at
concurrent wall triples (the localization record, section 8c). This
is a negative result of the measured kind: it certifies that the
K≤2-grade classical completion story fails on a complete certified
cohort, sharpening the T-28.6(b) question to K≥3-over-union.

## 5. Errata / notes (dated, never retro-edited)

- **2026-11-20 sign-drop finding** (exp-037 restriction-sign
  omission): fixed FORWARD in exp-047 (FC-P4 executor, SIGNED
  degree-≤4 restriction); exp-038's own library forms carry signs
  throughout; no impact on this census.
- **2026-11-21 landing cross-check X1**: the first mechanical
  comparison of the VERDICT line against the JSON verdict string
  FAILED for a trivial reason — the transcript line carries the
  "VERDICT: " prefix, the JSON string does not. The comparison was
  corrected (prefix stripped) and PASSES; recorded here because a
  failed check, however trivial, is a result.
- **In-run cell-wise-False branches**: rand01, rand04, rand25 hit
  ladder-clean-but-cell-wise-False states (68/302/119 bad cells)
  which then resolved to INCONSISTENT at higher rungs (rand25 at
  iter 9). These are the exp-037 continuation protocol working as
  registered, not exceptions.

## 6. Cost accounting

- **Registered completion run (b2)**: relaunched 16:10:06 CET
  2026-11-20 after the server restart killed the first epoch; ended
  05:14 CET 2026-11-21 → **13.07 h wall-clock**, transcript-internal
  total **47090 s** (~13.08 h); per-rung solve time sums to 47070.7 s
  (the ~20 s difference is forms-building overhead outside the
  solve timers). Single CPU, exact Fractions throughout.
- **Heaviest nets** (rung-2): rand06 14114 s (3875 atoms, 15 iters),
  rand09 6456 s, rand04 4284 s, rand29 3724 s, rand20 4852 s.
- **Cheapest**: rand19 (4.7 s + 13.5 s), rand10 (6.5 s + 20.8 s).
- **First epoch (run-output-b.txt, halted)**: preserved as the
  deterministic-prefix anchor; its wall time is sunk cost of the
  server restart, not of the experiment.
- The prereg's honest estimate (1.5–4 h) was EXCEEDED ~3.3× — the
  rand06/rand09/rand20-class rung-2 grinds (fail-explosion
  iterations) dominate; recorded against the estimate without
  adjustment.

## 7. Cross-refs

- PREREGISTRATION-FC-P3.md (frozen, commit b357419)
- PREREGISTRATION-FC-P4.md (successor: K=4 + grade-uniformity)
- Transcripts: run-output-b.txt (first epoch, halted), run-output-b2.txt
  (registered completion), results-e038.json
- PREDICTION-TABLE-first-epoch.md (the X5 diff anchor)
- CENSUS-SCOREBOARD.md (final regeneration, this landing)
- Decision-log entry: D010 (logs/decisions.md, this landing)
- STATE.md queue pin + landing entry (2026-11-21)
- frozen machinery: experiments/exp-018-exact-rep-efficiency/reps.py,
  experiments/exp-017-tropical-sizes-probe/tropics.py,
  experiments/exp-037-k3full-library-census/ (ladder/cell-wise/certificate layers)

## 8. Candidate-pattern observations (statuses per the dated corrections)

**(a) Rung-2 certificate-weight tendency, with NAMED exceptions.**
Rung-2 (enriched library) certificates carry more weights than
rung-1 on 25/28 nets (e.g. rand22 89→271, rand18 90→276, rand20
46→161) — consistent with a larger atom set needing a larger witness
combination. NAMED exceptions (rung-2 weights BELOW rung-1):
**rand07 (52→30), rand11 (55→40), rand24 (53→37)** — the enriched
library admits a SPARSER witness for these configurations.
Observation only; no law claimed.

**(b) Cross-rung d2_min monotone candidate — FALSIFIED (dead on
merits).** The candidate law (any reading of cross-rung d2_min
monotonicity) is falsified by counterexamples in BOTH directions:
**rand17** (0 → 1/36, the grid-coincidence instance) and **rand19**
(17/450 → 349/900, a fully non-degenerate ×10.3 JUMP) violate
downward monotonicity; rand03/rand15/rand22/rand24/rand29/rand04
(among others) violate equality-only. The FINAL data adds a third
upward instance: **rand25 (5/1152 → 25/2304)**, landing in the open
stretch — the falsification stands a fortiori. The observed split:
13/28 nets have IDENTICAL cross-rung d2_min, 12/28 decrease, 3/28
increase. No exclude-zeros refinement; the law is dead.

**(c) Descriptive localization observations (observations only).**
Six non-localization rungs (mass_within_quarter = 0, i.e. no
certificate |μ|-mass within 1/4 of a triple point): rand23 r1,
rand10 both rungs, rand11 r1, rand19 r2, rand21 r1. Three
"localization rigidity" instances (IDENTICAL d2_min AND d2_median
across rungs): **rand02, rand14, rand16**. These are recorded as
observations for the successor design; no mechanism claim.

**(d) DEFINITIONAL REMARKS (never census-confirmed laws).** The H1
P-addition identity P(k+1) = P(k) + fails(k) is an implementation
identity of the pinned ladder protocol, not a net-level law — see
audits/scratch-exp038-landing/h1-paddition-IS-DEFINITIONAL.md. The
H8 mass=0 ⟺ d2_min > 1/16 biconditional is definitional
(localization_record semantics), not an empirical regularity — see
audits/scratch-exp038-landing/h8-biconditional-IS-DEFINITIONAL.md.

**(e) Small-n honesty block.** The two rungs of one net are NOT
independent measurements (shared library prefix; rung 2 ⊇ rung 1);
wall counts, triple counts, and localization covariates are
collinear through the shared arrangement; per-net iteration counts
are ladder-protocol artifacts as much as net properties. No
aggregate statistic in this section carries a p-value, and none
should.

## 9. Second-hand errata + promotion (λ74, UNIT NINETY-NINE — dated 2026-11-21)

λ74's adversarial audit landed (audits/critique-l74-f381-dualpair-
census.md): ACCEPT with seven catches, every one re-verified
first-hand by the adjudicator before acceptance. The corrections
below SUPERSEDE the affected sentences above (dated layers; the
original text stands, never retro-edited):

1. **(supersedes §6 "Heaviest nets")** rand29-r2 is **4178.8 s**
   (the landed JSON's rung-total convention), not the 3724 s
   transcript-cumulative printed at its INCONSISTENT line; the
   heaviest list is rand06 14114 s, rand09 6456 s, rand20 4852 s,
   rand04 4284 s, rand29 4178.8 s.
2. **(supersedes §6 "Cheapest")** the two cheapest nets are rand19
   (4.7 + 13.5 s) AND **rand11 (6.3 + 11.9 s)** — exactly tied at
   18.2 s; rand10 (27.3 s) third.
3. **(supersedes §2's "deepest ladder" clause)** the deepest ladders
   are a TIE: rand06-r2 AND rand01-r2, both 15 iterations.
4. **(supersedes the §3 compute-boundary echo)** the union form set
   reaches **44 forms** (rand06-r2, transcript line 64) — the
   registered "32" was the 3-net probe maximum; K=3-over-union =
   8·C(44,3) + 2·44² + 3 = **109,827 ≈ 1.1×10⁵** atoms under the
   frozen build_atoms convention (the registered "≈1.2×10⁵" matched
   a 4·n(n−1)(n−2) ordered-triples miscount; at the stated n=32 the
   frozen convention gives 41,731). The infeasibility conclusion
   stands under every convention tested.
5. **(supersedes §4's localization sentence)** tightened to the WEAK
   claim: certificate supports place at least one witness at/near
   concurrent wall triples in **50/56** rungs (d2_min ≤ 1/16), but
   the |μ|-mass-within-1/4 median is **3.3×10⁻⁵** (max 0.222) with
   six named non-localization rungs — a weak tendency with named
   witnesses, NOT mass concentration (§8(c) remains the honest
   record).
6. **Promotion note:** on λ74's ACCEPT (catches re-verified), F-38.1
   is promoted **CANDIDATE → REGISTERED-negative** — dated
   adjudication block appended at the FRONTIERS registration
   (knowledge/FRONTIERS.md, F-C row). λ74's replay chain: 21 nets /
   42 rungs bit-identical (incl. the mandated rand06-r2 and
   rand23-r2); perpendicular-swap adversarial reading 6/6
   INCONSISTENT; X1–X5 independently re-executed, 0 mismatches.
