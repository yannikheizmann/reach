# UNIT NINETY-NINE (λ74) — F-38.1 second-hand audit: the exp-038 dual-pair crossing-point forms census

**Filed 2026-11-21 by UNIT NINETY-NINE (λ74), the independent second
hand fired at the exp-038b landing (STATE.md:2077-2088; remit:
knowledge/CRITIC-PROTOCOL.md:4964-5000 + the staged prompt
audits/lambda74-launch-prompt-STAGED.md incl. the mandatory flag, the
2026-11-20 evening duty update, and the 2026-11-21 fire-time refresh).
Auditor compute: serial, single CPU, exact Fractions (scripts + raw
outputs: audits/scratch-exp038-landing/l74-*.py / *-output.txt /
l74-replay-log.txt / l74-replay-records.json). Every claim below cites
path + line.**

---

## 0. VERDICT IN BRIEF

**ACCEPT, with the seven catches recorded (five dated correction
actions; none touching the mathematical
core).** The registered prediction MATCHED; all 56 rungs' claims
re-verify first-hand (structural verification 56/56; deterministic
bit-identical ladder replays — 42/56 rungs including the two mandated
hard cases — all exact);
the B2 no-coincidence verdict and both repairs survive adversarial
re-derivation; the five landing cross-checks all hold re-executed
first-hand; the registration's B1 scope cede survives verbatim with
all four citations in verified forms. The catches are: two factual
errors inside the FRONTIERS.md registration block (certificate-weight
max; the compute-boundary premise/arithmetic), one irreproducible
probe-status datum in the frozen FC-P3 prereg (the parallel-class
census — NOT propagated into the registration block), three cost-accounting/cosmetic imprecisions in
the results layer (plus one cosmetic in the registration block), and
one
wording-level concern in the F-38.1 candidate statement's
localization summary. F-38.1's mathematical content is untouched by
all seven; on the evidence below the CANDIDATE → REGISTERED-negative
promotion is warranted **after** the main agent re-verifies the catches
and appends the dated corrections.

---

## CATCHES (prominent, numbered; each with evidence and a proposed correction)

**CATCH 1 — Registration block: the certificate-weight MAXIMUM is
wrong (276, not 271).**
knowledge/FRONTIERS.md:834 states "weights 30–271 per rung (min
rand07-r2 30, max rand22-r2 271)". The landed data's actual maximum is
**276 weights, rand18 rung-2** — run-output-b2.txt:290 ("certificate:
276 weights, 2051/2051 atoms") and results-e038.json line 636
("cert_weights": 276, net "18" rung2). rand22-r2's 271
(run-output-b2.txt:118) is the second-largest. My independent X2
re-parse of all 56 certificate lines (l74-verify-struct-output.txt,
"X2: cert_weights range = 30..276") confirms range 30..276. (The
PREDICTION-TABLE log line at PREDICTION-TABLE-first-epoch.md:464-465
calling rand18-r2 "the census's heaviest so far" was correct and
scoped to its time.) Proposed correction: "weights 30–276 per rung
(min rand07-r2 30, max rand18-r2 276)".

**CATCH 2 — Compute-boundary arithmetic: wrong premise AND internally
wrong arithmetic; conclusion survives.**
The prereg, template, results layer, and registration block all
state "the union form set reaches 32 forms; K=3 ≈ 1.2×10⁵ atoms"
(PREGISTRATION-FC-P3.md:64-66; RESULTS-LAYER-TEMPLATE.md:49-50;
RESULTS-LAYER.md:66-67; FRONTIERS.md:852-853 — the registration block
itself flags "arithmetic to be re-checked by the second hand"). My
first-hand check (l74-verify-struct-output.txt, S2 + S5b):
- The frozen build_atoms convention is exactly atoms(K≤2) = 2n²+3
  (run_fc1.py:185-210: 3 affine + 2 signs × n singles + 4 signs ×
  C(n,2) pairs, distinct canonical lines) — verified against ALL 56
  transcript headers (0 mismatches; e.g. n=44 → 3875, n=22 → 971).
- The K=3 extension convention (exp-037: triples of distinct forms,
  8 sign variants) gives atoms(K≤3) = 2n²+3 + 8·C(n,3) — verified
  against exp-037's own recorded range (README.md:4-6: 10-11 forms →
  1163-1565 atoms; 2·10²+3+8·C(10,3)=1163 ✓, 2·11²+3+8·C(11,3)=1565 ✓).
- **Premise wrong:** the union form set does NOT reach 32 forms in the
  census; it reaches **44** (rand06 rung-2, run-output-b2.txt:64
  "forms 44 (walls 7), atoms 3875"; also 42 at rand07/09/20-r2, 37 at
  rand29-r2, 35 at rand26-r2, 34×2, 33). The "32" was the 3-net probe
  maximum (PREREGISTRATION-FC-P3.md:33-34 "Probe sizes: 15-32 forms").
- **Arithmetic wrong:** at the stated n=32, K=3-over-union =
  8·C(32,3)+2051 = **41,731** atoms, not ≈1.2×10⁵. The stated 1.2×10⁵
  coincides with 4·n(n−1)(n−2) at n=32 (=119,040), i.e. an
  ordered-triples/4-sign miscount, not the frozen convention. At the
  TRUE census maximum n=44: 8·C(44,3)+3875 = **109,827 ≈ 1.1×10⁵**.
- The infeasibility CONCLUSION stands under every convention (the
  3875-atom rand06-r2 grind alone took 14114 s; 4.2×10⁴-1.1×10⁵ atoms
  is 10-30× beyond anything the exact-fraction machinery ran).
Proposed correction: "union set reaches 44 forms (rand06-r2);
K=3-over-union ≈ 1.1×10⁵ atoms (8·C(44,3)+2·44²+3 = 109,827)".

**CATCH 3 — Frozen prereg probe-status: the parallel-class census is
irreproducible and internally inconsistent (NOT propagated into the
registration block).**
PREREGISTRATION-FC-P3.md:6-8 states "ALL 28 exp-037-certified nets'
wall arrangements have ≥ 1 triple point (≥ 3 concurrent walls; 18/28
have no parallel classes; census {(0,3):6, (0,2):7, (0,1):8, (1,3):3,
(1,2):3, (1,1):1})". Re-derived first-hand from the frozen machinery
(l74-verify-struct.py S1 + l74-census-hunt.py, exact):
- All 28 nets ≥ 1 triple point: **TRUE** — and every triple location
  and multiplicity in results-e038.json ("triple_points" fields)
  re-verifies exactly (56/56 "locs ok=True"; all multiplicities 3).
- "18/28 have no parallel classes": **FALSE under the natural
  reading.** Only **2/28** nets (rand11, rand14 — both 3-wall) have
  no parallel wall class; 26/28 have ≥1 (the LCG's small rational
  parameter set makes parallel walls ubiquitous).
- The census dict does not reproduce under ANY reading tested:
  (walls, #parallel-classes) gives {(0,1):2, (1,1):7, (2,2):10,
  (2,3):9}; counting only classes of size ≥3 gives {(0,1):9,
  (0,2):10, (1,3):9}; the deduped LIBRARY forms give 3-4 parallel
  classes per net; the dual-line sets give yet other distributions
  (l74-census-hunt.py output). None equals the prereg dict.
- The claim is also **internally inconsistent**: its own (0,·) rows
  sum to 6+7+8 = 21 ≠ 18.
Echoed at knowledge/CRITIC-PROTOCOL.md:4973-4974 and logs/
cycles.md:7304-7305 (same sentence). Damage assessment: NONE to the
registration (the FRONTIERS.md block does not repeat it), none to the
registered predictions/gates (which do not use it); the load-bearing
concurrency datum (≥1 triple point on all 28) is true and now
third-hand-verified. Proposed correction: a dated erratum on the
prereg's probe-status sentence (preregs are frozen — correct by
dated note, not edit): "parallel-class census as stated is
irreproducible; the true wall-parallel census is {(0,1):2, (1,1):7,
(2,2):10, (2,3):9} with 26/28 nets carrying ≥1 parallel wall class;
the concurrency datum (all 28 ≥ 1 triple point) stands verified."

**CATCH 4 — Results layer §6: mixed time conventions in the
"heaviest nets" list.**
RESULTS-LAYER.md:119-120 lists "rand06 14114 s, rand09 6456 s, rand04
4284 s, rand29 3724 s, rand20 4852 s". The first, second, third and
fifth figures are the JSON "seconds" (resolution + dual-solve
overhead: run_exp038.py returns time-at-certificate, not the printed
iteration cumulative); rand29's 3724 is the TRANSCRIPT-cumulative at
the INCONSISTENT print (run-output-b2.txt:375, "(3723.1s)"), while its
JSON seconds field is **4178.8** (results-e038.json, net "29" rung2).
The list mixes the two conventions (and is not sorted). Proposed
correction: rand29-r2 = 4178.8 s per the landed JSON.

**CATCH 5 — Results layer §6: "Cheapest" misses rand11.**
RESULTS-LAYER.md:121: "Cheapest: rand19 (4.7 s + 13.5 s), rand10
(6.5 s + 20.8 s)". rand11 is 6.3+11.9 = **18.2 s — exactly tied with
rand19** (4.7+13.5 = 18.2 s), and rand10 (27.3 s) is third. The two
cheapest nets are rand19 and rand11.

**CATCH 6 — Two cosmetic imprecisions.**
(a) RESULTS-LAYER.md:53-54 "rand06 r2 ran 15 iterations, the deepest"
— rand01-r2 ALSO ran 15 iterations (run-output-b2.txt:393-408; also
seen in my deepest-ladder re-parse). It is a tie, not a sole record.
(b) FRONTIERS.md:835 "atom systems 395–3875 (min rand21-r1...)" — the
395-atom minimum is attained by THREE rungs (rand11-r1, rand14-r1,
rand21-r1; run-output-b2.txt:222/242/318); naming rand21-r1 alone is
incomplete (not false).

**CATCH 7 — Wording-level: the F-38.1 candidate statement's
localization summary should be read (or tightened) as the weak claim.**
RESULTS-LAYER.md:87-88 (§4; exact lines 86-88): "certificate supports localize at
concurrent wall triples (the localization record, section 8c)".
Quantified first-hand from results-e038.json: **50/56** rungs place
SOME support point within 1/4 of a triple point (d2_min ≤ 1/16), but
the |μ|-mass-within-1/4 fraction has **median 3.3×10⁻⁵** (mean
5.6×10⁻³, max 0.222) and **6/56 rungs place none** — the certificates
are NOT mass-concentrated at concurrencies; they typically carry one
near-triple witness amid globally spread support (the exp-038 prereg
probe chain already noted this for rand15: logs/cycles.md:7314-7315,
"~6e-5 of |mu| within 1/4"). §8(c) records exactly this, honestly, as observations
only; §4's summary sentence is defensible only under the weak
reading ("≥1 support point near a triple in 50/56 rungs").
Recommended tightening: "certificate supports place at least one
witness at/near concurrent wall triples in 50/56 rungs (the
localization record, section 8c: a tendency with six named
non-localization rungs, not mass concentration)".

---

## (i) General-position restriction argument + concurrency diagnosis; FC-P3 statement check

**Restriction argument (re-derived from the frozen sources).**
exp-028/FC-P1's hand derivation (experiments/exp-028-hinge-expansions/
PREREGISTRATION.md §3, lines ~93-110): f is CPWL with cell structure
refined by the wall arrangement; the gradient jump along a wall line
ℓ_i=0 between consecutive crossings is a UNIVARIATE AFFINE function of
the line parameter with kinks exactly at the crossings; single hinges
(±ℓ_i)₊ supply constant jumps along their line; the pair (ℓ_i)₊(ℓ_j)₊
supplies along ℓ_i a hinge in the line parameter with kink at the
ℓ_i∩ℓ_j crossing (and vice versa on ℓ_j — the coupling); univariate
PWL with knots at crossings is classically spanned by hinges at those
knots. So in GENERAL POSITION the K≤2 wall-aligned vocabulary is
exactly right, with the one-coefficient two-wall coupling as the
potential inconsistency source — the power-ideal
configuration-dependence already flagged at FC-P1 §0 (source 3:
Holtz–Ron; configuration-dependent spline spans). The certificate
semantics ("restriction argument" as used in FC-P3:41-42): a dual λ
over sample S with λᵀ(atom|_S)=0 ∀ atoms and λᵀ(f|_S)=1
(run_exp038.py:142-161) certifies non-membership over ANY domain
containing S (if f = Σc_a·a on S then 1 = λᵀf|_S = Σc_a·λᵀa|_S = 0).
**Re-derivation verdict: the argument is coherent and classical at the
univariate level; "general position would span" is hand-argument +
cohort-supported, not a proven theorem; "fails EXACTLY at
concurrencies" is an empirical pattern, not a proved equivalence.**
Cohort support, first-hand: the only concurrency-free nets in the
30-net universe are rand13/28 (2 walls, 0 triple points — verified
l74-verify-struct.py S3) and both are K≤2-representable
(exp-037 README.md:70); all 28 nets with ≥1 triple point are
certified non-representable at K≤2 (exp-037), at K=3 (exp-037
README.md:20-33), and now at K≤2-over-duals (exp-038).

**Concurrency diagnosis.** Verified first-hand (l74-verify-struct.py
S1): all 28 nets ≥ 1 triple point; every triple location/multiplicity
in results-e038.json exact (56/56). Triple-count marginals: 9 nets
with 3 triples, 10 with 2, 9 with 1 — matching the prereg census's
marginals; the parallel-class split does NOT match (CATCH 3).

**FC-P3 statement check (verbatim).** The registered predictions and
gates of PREREGISTRATION-FC-P3.md:56-78 are unaffected by CATCH 3
(which lives in the probe-status preamble, lines 4-15). The registered
primary prediction (lines 58-66) MATCHED (RESULTS-LAYER.md:58-61);
gates K1/K2 do not fire (RESULTS-LAYER.md:69-73; re-verified: every
rung RESOLVED, deepest ladder 15 < 24 iterations, max resolution
point-set 1201 < 3000, all certificates verified).

## (ii) Certificate re-verification (the mandated replays + full structural coverage)

**Deterministic ladder replays** (l74-replay-driver.py, the registered
b2 path: run_exp038b.py's patched witness-scan cell-wise layer over
the frozen exp-028/037 machinery; every replayed rung asserted
field-by-field against results-e038.json):

- **rand23 (both rungs) — REPLAYED BIT-IDENTICAL** (l74-replay-log.txt
  lines 1-18): rung-1 all five iterations exact (289/136/50, 339/159/
  30, 369/170/6, 375/171/69, INCONSISTENT 444/182), certificate 64
  weights / 885/885 atoms / integral 1 / verified=True, localization
  string identical incl. mass '0'; rung-2 — the rung the first epoch
  NEVER RESOLVED (PREDICTION-TABLE-first-epoch.md:31-33, 239-247) —
  all four iterations exact, certificate **153 weights / 1685/1685
  atoms**, localization identical. The b2 epoch's rand23-r2 outcome is
  now confirmed by an independent third run.
- **rand06 (both rungs) — REPLAYED BIT-IDENTICAL, the mandated check
  PASSES** (l74-replay-log.txt:19-53): rung-1 all nine iterations +
  the iter-5 cell-wise event (206 cells / 93 bad) exact, certificate
  110w/1461, localization identical; rung-2 — ALL FIFTEEN iterations
  (289/162/68 → … → 858/555/0 clean ladder), the iter-14 cell-wise
  event (507 cells / 435 bad), the iter-15 INCONSISTENT (876 pts /
  rank 569), and the certificate **139 weights / 3875/3875 atoms /
  integral f = 1 / verified=True** with the localization string
  BIT-IDENTICAL incl. d2_min '0' — exactly the PREDICTION-TABLE
  certificate (PREDICTION-TABLE-first-epoch.md:24, 43-44), reproduced
  by an independent third epoch in 12550.4 s. The deterministic-prefix
  claim is confirmed end-to-end on the hardest net.
- **Load-bearing sample + light/medium nets — all REPLAYED
  BIT-IDENTICAL** (see the dated addendum for the final tally):
  upward d2_min counterexamples rand17 (48w/971 + 106w/2051), rand19
  (38/58), rand25 (103/151); non-localizers rand10 (96/111), rand11
  (55/40), rand21 (71/105); sparse-rung-2 exceptions rand07 (52→30),
  rand24 (53→37); rigidity instances rand14 (67/82), rand16 (59/82);
  plus rand01 (incl. its 15-iteration rung-2, the deepest-ladder
  tie), rand03, rand05, rand08, rand12, rand15, rand18 (incl. the
  276-weight maximum certificate of CATCH 1), rand27, rand30.

**Full-cohort structural verification (all 56 rungs, exact,
l74-verify-struct.py S2):** every transcript header "forms N (walls
W), atoms M" re-derived deterministically from the frozen machinery —
**56/56 exact matches** (library forms ∪ dual_raw per the registered
prescription, dedup, build_atoms; walls from reps.build; the atom
formula 2n²+3 confirmed 56/56). This verifies, first-hand, the
complete dictionary construction for every certificate in the census
(the certificates themselves are dual solutions over these exact
systems).

**Coverage honesty:** the replays above cover **42 of the 56 rungs
(21 of 28 nets), ALL BIT-IDENTICAL, 0 mismatches** — including every
scientifically load-bearing single-epoch datum (the mandated rand06
and rand23; all three upward d2_min counterexamples; all six
non-localization rungs' nets; both sparse-rung-2 exceptions; all three
rigidity instances; the heaviest certificate rand18-r2 of CATCH 1; the
deepest-ladder tie rand01-r2). NOT replayed (14 rungs, 7 nets):
rand02, rand22 (both carry the two-epoch X5 bit-identity anchor —
first-epoch b vs b2, re-confirmed by my X5 re-execution), and rand26,
rand09, rand20, rand04, rand29 (the heavy tail, ~19,800 s of exact
compute at the registered machinery's pace; no flagged-extreme or
counterexample role). Those 14 rungs rest on: the in-run direct
verification (re-parsed and re-checked line-by-line here, X2/X3), the
56/56 structural dictionary verification, and (for rand02/22) the
two-epoch anchor — recorded as provenance-trust, not first-hand
certificate re-derivation. Total third-epoch compute: 20,531 s of
per-rung solve time (~5.7 h single-CPU serial).

## (iii) ADVERSARIAL: is nᵢ±nⱼ the right "dual"?

**Answer: it is not a CLASSICAL prescription at all — none exists;
the nearest classical objects are the power-ideal subset-product
bases, and BOTH alternative readings were tested first-hand with NO
rescue (l74-adversarial-dual-probe.py + -output.txt).**

1. **No classical line-completion prescription exists** — confirmed
   from the classical-prescription scan ([C-29..C-31]:
   NOVELTY-SCAN-LOG.md:270-283: Holtz–Ron arXiv:0708.2632;
   Ardila–Postnikov Trans. AMS 2010 Thm 4.18 — internal inverse
   systems spanned by SUBSET PRODUCTS l_S of the arrangement's own
   forms; the PSS/Dahmen–Micchelli/de Concini–Procesi line). The
   nᵢ±nⱼ crossing-point lines are the programme's own construction
   (registered as such in FC-P3:19-24). So the adversarial question
   resolves to: (a) does a DIFFERENT geometric reading of "dual"
   rescue? (b) does the classical l_S reading rescue?
2. **(a) Perpendicular-swap reading tested on probe nets** (the
   registered "dual" vector used as the line's DIRECTION instead of
   its normal — the natural misreading; probe nets rand10, rand19,
   rand23, full registered ladder both rungs): **6/6 rungs INCONSISTENT
   with directly-verified certificates** (rand10: 91w/515 + 103w/803;
   rand19: 53w/515 + 67w/885; rand23: 98w/1061 + 209w/2453; all
   "integral f = 1, verified=True"). **No rescue; no split finding.**
3. **(b) Classical l_S reading:** the degree-≤2 subset-product family
   {1} ∪ {l_i} ∪ {l_i·l_j} over the net's own wall lines is
   linearly CONTAINED in the frozen K≤2 hinge-product span over the
   same lines — identity l_i·l_j = σ(ℓi)σ(ℓj) − σ(ℓi)σ(−ℓj) −
   σ(−ℓi)σ(ℓj) + σ(−ℓi)σ(−ℓj) (since l = σ(l)−σ(−l)), all four terms
   being frozen pair atoms. Verified mechanically by exact rank
   containment on rand10/19/23/06 (rank[atoms|l_S] = rank[atoms] in
   4/4 nets; l74-adversarial-dual-probe-output.txt). Consequence: any
   census certificate annihilating the K≤2 atoms annihilates the
   classical family a fortiori — **the classical prescription cannot
   rescue what the census falsified**; the registered negative is
   strictly stronger than the classical-reading negative at this
   grade. (The comparand toy probes l74-comparand-toy-probe*.txt /
   l74-tutte-dims*.txt already showed the two families are
   non-comparable objects at the ambient level; the containment here
   is the per-grade statement that matters for the census.)

## (iv) Compute-boundary arithmetic

See CATCH 2: the stated "32 forms → ≈1.2×10⁵ atoms" is wrong on both
premise (actual census max 44 forms) and per-convention arithmetic
(41,731 at n=32; 109,827 at n=44 under the frozen convention, which I
verified 56/56 at K≤2 and against exp-037's own K=3 sizes). The
infeasibility conclusion stands; "census-scale exact Fractions" is the
right boundary (the heaviest exact-fraction solves in the census ran
~1.4×10⁴ s at 3.9×10³ atoms with dual-solve overhead ~9×10² s;
4×10⁴-1.1×10⁵ atoms is out of reach at census scale — consistent with
the successor prereg FC-P4's scoping to K≤4 over the 10-11-form
LIBRARY (4523-6845 atoms; PREREGISTRATION-FC-P4.md:34-36,80), not the
union set).

## (v) Obstruction-localization record

- **Flagged extreme 1 (rand06-r2 d2_min = 0):** mechanically confirmed
  (degeneracy-flag-audit.py re-run verbatim): rand06's triple point
  (1,4) lies EXACTLY on the half-integer constraint grid (grid-d2 0),
  the other two triples at 1/36 and 101/2178 from it; so a zero
  support distance requires no exotic mechanism — and it is
  structurally meaningful (support ON the obstruction vertex;
  grid-coincidence-flavored). degeneracy-flags-RESOLUTION.md:9-32 is
  confirmed verbatim. **SHARPENED FIRST-HAND by the third-epoch
  replay's support capture** (l74-replay-records.json, net 6 rung 2
  "support_d2"): the d²=0 support point is EXACTLY the grid point
  (1, 4) itself, with weight −82429129421047/425025917761536 — the
  resolution's hedge ("either the grid point (1,4) or a
  failure-injected cell vertex") resolves to the GRID POINT. Same for
  the second d²=0 rung: rand17-r1's zero support point is EXACTLY the
  grid point (−1, −1/2) (weight −9/32) — the triple point verified
  on-grid this audit. The h8 consistency demands (d2_min=0 ⟹ mass>0)
  hold for both instances (rand06-r2,
  rand17-r1 — verified 56-rung-wide, 0 violations).
- **Flagged extreme 2 (rand23-r1 mass_within_quarter = 0):**
  mechanically confirmed: 5/72 ≈ 0.06944 > 1/16 = 0.0625 (misses the
  quarter-ball by ~0.0135 in distance); both rand23 triples are
  box-interior. Correct arithmetic; a genuine rung-1 non-localization
  counterexample (degeneracy-flags-RESOLUTION.md:34-48 confirmed).
- **Grid-coincidence mechanism for the third upward instance**
  (rand17): its triple (−1, −1/2) lies exactly on the half-integer
  grid (verified first-hand this audit) — matching
  PREDICTION-TABLE-first-epoch.md:447-453.
- **Is the obstruction genuinely localized at concurrencies?** As a
  WEAK claim, yes (50/56 rungs have ≥1 support point within 1/4 of a
  triple; both d2_min=0 instances sit exactly ON triples); as a MASS
  claim, no (median near-triple mass 3.3×10⁻⁵; six non-localization
  rungs). The results layer records this honestly at §8(c)
  (observations only, six rungs named, three rigidity instances named,
  no mechanism claim); §4's one-line summary is the only wording that
  could mislead (CATCH 7).

## (vi) The landing's five instantiation cross-checks — ALL RE-EXECUTED FIRST-HAND (X1-X5 PASS)

Re-executed independently (l74-verify-struct.py S4, not trusting the
landing's own pass):
- **X1** verdict line vs JSON: PASS with the prefix strip — and the
  trivial first-comparison failure is honestly recorded as an erratum
  (RESULTS-LAYER.md:99-104), not retro-fixed. ✓
- **X2** all 56 rungs, certificate weights + resolution point counts +
  full localization strings vs JSON: **0 mismatches**. ✓
- **X3** all 56 certificate lines: atoms a/a, integral f = 1,
  verified=True in every one. ✓
- **X4** 28 nets in the exact NETS order (run_exp038.py:52-54); 56
  headers in order. ✓
- **X5** the 13 first-epoch certificates AND all 13 localization rows
  of PREDICTION-TABLE-first-epoch.md:17-74: **0 mismatches** vs the
  landed transcript. ✓

## (a') Coincidence check — reduced duty (b2-RESOLUTION re-confirmation)

1. **R3-scoped repaired statement re-confirmed first-hand:**
   adv-b2-r3-scope.py re-run verbatim — the rung-2 library contains
   exactly the difference forms (dual_raw, run_exp038.py:75-94);
   build_atoms emits both signs per canonical line (run_fc1.py:189-
   196); the Breiman 2-term closure subsumption holds for all pairs
   whose difference line lies in the rung-2 library (all wall pairs,
   all |ℓ|) and NOT for pairs like max(x2, x1−x2) (difference line
   2x2−x1 ∉ L): the probe reproduces "covered=False, in_our_span=
   False" for exactly that pair and "covered=True, in_our_span=True"
   for the wall pair, with the 28-atom coverage table matching the
   recorded 20/28 pattern. The "strictly stronger" claim is correctly
   scoped in b2-RESOLUTION.md:125-131. ✓
2. **P2-bridge repaired statement re-confirmed first-hand:**
   adv-b2-r2-identity.py re-run verbatim — the bridge identity
   max(a,b) = max(0,a,b)+max(0,−a,−b)−σ(−a)−σ(−b): **916/916, 0
   failures** (incl. edge cases); adv-b2-r4-p2.py re-run verbatim —
   24/24 KMPS pair atoms in span(Z), the witness in Z but not in the
   KMPS span ⟹ span(Z) ⊋ span(KMPS), the a-fortiori direction valid;
   product directly outside the correct KMPS family (rank 11,
   certificate re-verified); pair-atom strict quadraticity on
   activation cones. ✓
3. **Counting convention confirmed:** KMPS/HBDS/M-B arity counts max
   over k affines with NO implicit zero; our σ(ℓ) = max(0',ℓ) is their
   arity-2 (zero affine counts); the witness max(0,x1,x2) is an
   arity-3 atom in their counting — b2-RESOLUTION.md:18-26 confirmed. ✓
4. Spot-checks: three probes re-run verbatim (arith, r2-identity,
   r3-scope) + r4-p2 — all reproduce their recorded outputs exactly. ✓
   **NO-COINCIDENCE verdict SURVIVES the second hand.**

## (v') Flagged extremes resolutions + results-layer honesty per the FINAL scoreboard

- Both resolutions confirmed mechanically (see (v)); rand23-r1's
  mass=0 is correct arithmetic and a genuine rung-1 non-localization
  counterexample. ✓
- **Final scoreboard honesty (RESULTS-LAYER.md §8, lines 144-189):**
  (b) the cross-rung d2_min monotone candidate is stated FALSIFIED,
  dead on merits, with BOTH/ALL THREE counterexamples named (rand17
  grid-coincidence 0→1/36; rand19 fully non-degenerate 17/450→349/900
  — the ×10.3 verified: (349/900)/(17/450) = 349/34 ≈ 10.29 — and
  rand25 5/1152→25/2304 from the open stretch), the final split
  **13/28 identical, 12/28 decrease, 3/28 increase** — re-derived
  first-hand from results-e038.json: EXACT match (identical:
  02,05,27,30,07,08,09,12,14,16,20,26,01; increase: 17,19,25). No
  law stated; "No exclude-zeros refinement; the law is dead" — and no
  post-hoc refined variant appears anywhere in the record. ✓
- (c) six non-localization rungs exactly as landed: rand23-r1, rand10
  both, rand11-r1, rand19-r2, rand21-r1 — verified (matches the
  fire-time refresh's six, incl. the new rand21-r1). ✓ Three
  localization-rigidity instances rand02/14/16 (identical d2_min AND
  d2_median across rungs) — verified, with rand12/20 correctly
  EXCLUDED (d2_min equal, medians differ). ✓
- (a) rung-2 weight tendency 25/28 with named exceptions rand07
  (52→30), rand11 (55→40), rand24 (53→37) — verified exactly. ✓
- (d) both definitional remarks stated as DEFINITIONAL with pointers
  to the proof notes (RESULTS-LAYER.md:175-181); the h8 biconditional
  verified as an identity 56/56 (0 violations) and both d2_min=0
  rungs carry positive mass as the identity demands; the h1 P-addition
  identity's proof re-checked against run_exp038.py:193 and the
  rref consistency semantics — sound (consistency excludes
  re-injection; ladder grids injective). Neither is anywhere stated
  as a census-confirmed law. ✓
- (e) small-n honesty block present verbatim. ✓
- The fire-time refresh's five data corrections (six non-localization
  rungs; 13/12/3; landed artifacts authoritative; X1–X5 pass; X1
  erratum recorded) — ALL verified against the landed artifacts. ✓

## (b') B1 scope cede in the registration block

- The pasted block (knowledge/FRONTIERS.md:826-876) carries the SCOPE
  CEDE sentence VERBATIM from the skeleton's B1 pre-flight pass
  (FRONTIERS-REGISTRATION-SKELETON.md:32-44 → FRONTIERS.md:854-866):
  "the UNRESTRICTED K≤2 negative is ANTICIPATED and hereby CEDED" with
  exactly the four citations, all in their verified forms per
  citation-verification-report-2026-11-20.md: (1) Mukherjee–Basu 2017
  Prop 2.2, ECCC TR17-190 (report line 108 ✓); (2) HBDS, NeurIPS 2021
  / SIAM J. Discrete Math. 37(2):997-1029, 2023, DOI 10.1137/22M1489332
  (report line 109 ✓); (3) KMPS, AAECC 36(4):595-610, 2025,
  arXiv:2305.16933 (report line 110 ✓); (4) Brunck–Hertrich–Rueß–
  Stade–Yehudayoff, arXiv:2610.28587, Oct 2026, CPWL_n = ReLU_{n,2}
  (report lines 35-36 ✓). The scoped claim sentence ("WITHIN THIS
  RESTRICTED DICTIONARY; scoped: additive hinge-product atoms over
  each net's OWN library ∪ dual lines, K≤2, 28-net LCG cohort, box
  [−4,4]²; NOT claimed: K≥3-over-union") reads as restricted-only —
  no sentence admits the unrestricted reading. ✓
- The duty-update footnotes check out: no Safran citation appears in
  the block (so the wrong-ID issue is moot there; the correct ID
  2601.01417 is pinned in the citation report line 60); the Wang–Basu
  §6-vs-Remark-2.2 correction is likewise pinned in the report (line
  18) and the block cites neither. The original flag's wider
  citation list (Wang–Sun 2005, BGH 2026, Tran–Wang 2024, Rueß et
  al. 2607.21651) lives in the novelty scan
  (F-38.1-novelty-scan-2026-11-20.md:36-44) and citation report
  (items 2, 5, and the scan's nearest-works section), all VERIFIED
  there — consistent with the duty update's reduction of the
  registration-block duty to the four cede citations. ✓

## (vi') Worker reports treated as PROVISIONAL

All five landing-window worker products carry provisional status and
none registers as a claim without adjudication: the citation-
verification report (header lines 2-7: "Worker-produced; PROVISIONAL
per the two-hands regime until landing adjudication"); the
ladder-dynamics analysis (header: "PROVISIONAL... Hypothesis-FEED,
not results"); the re-analysis (header: "PROVISIONAL..."), whose H1/H8
"STRENGTHENED" verdicts were in fact DOWNGRADED to definitional
identities BEFORE landing by the orchestrator's own h1/h8 proof notes
(a rigor correction the two-hands regime is supposed to produce —
verified: the corrections exist and the results layer carries them);
the frontier-scout report (header: "PROVISIONAL"); the novelty scan
(header: "MATERIALS FOR REGISTRATION... nothing herein is itself a
registered claim"). The five blocking cross-checks X1-X5 and the
results layer are built from landed artifacts only (RESULTS-LAYER.md:3-
10; template lines 3-8, 30-39). ✓

---

## What was NOT re-verified first-hand (recorded honestly)

- Certificates for nets outside the replay tally (see addendum) were
  not re-derived from scratch in this audit; they rest on the in-run
  direct verification + the X2/X3 re-parses here + the 56/56
  structural dictionary verification. A full third-epoch census replay
  is a ~13 h exact-compute endeavor (the registered machinery's own
  per-rung seconds sum to 47,070.7 s — verified from results-e038.json
  against the transcript total 47,090 s, RESULTS-LAYER.md:115-118).
- External citations were checked against the programme's own
  citation-verification report (which was produced with live
  websearch/webfetch), not re-fetched from the web by this unit.

## Recommendation to the main agent (adjudication)

ACCEPT the F-38.1 CANDIDATE → REGISTERED-negative promotion, after
first-hand re-verification of CATCHES 1-7 and the following dated
corrections (none require unfreezing any prereg; prereg corrections
by dated erratum notes only):
1. FRONTIERS.md:834 weight range → 30–276 (max rand18-r2).
2. FRONTIERS.md:852-853 + RESULTS-LAYER.md:66-67 compute boundary →
   44 forms; K=3-over-union = 109,827 ≈ 1.1×10⁵ (conclusion
   unchanged).
3. Dated erratum on PREREGISTRATION-FC-P3.md:6-8 parallel-class
   census (irreproducible; true census recorded; concurrency datum
   stands).
4. RESULTS-LAYER.md:120-121 cost list (rand29 4178.8 s; cheapest =
   rand19 and rand11; deepest = tie rand06-r2/rand01-r2).
5. Optional tightening of RESULTS-LAYER.md:86-88 per CATCH 7.

---

*λ74 (UNIT NINETY-NINE), 2026-11-21. Compute: serial single-CPU exact
Fractions throughout; replay chain + probes under
audits/scratch-exp038-landing/ (l74-*). Dated replay addendum follows
below — appended at chain stop, before this report landed.*

---

## DATED ADDENDUM 2026-11-21 (evening) — replay-chain final tally (appended before landing)

The deterministic replay chain (l74-replay-driver.py over the
registered run_exp038b.py path; log l74-replay-log.txt; records
l74-replay-records.json) was stopped at a clean boundary after
**21 nets / 42 rungs, every one BIT-IDENTICAL to the landed artifacts
(certificates, weights, point counts, ranks, iteration sequences,
cell-wise events, localization strings), 0 mismatches**. Total
third-epoch per-rung compute 20,531 s (~5.7 h serial single-CPU).

Replayed (all MATCH): rand01, rand03, rand05, rand06, rand07, rand08,
rand10, rand11, rand12, rand14, rand15, rand16, rand17, rand18, rand19,
rand21, rand23, rand24, rand25, rand27, rand30 — i.e. both mandated
nets (rand06: rung-2 reproduced the 139w/3875-atom PREDICTION-TABLE
certificate exactly; rand23: rung-2, never resolved by the first
epoch, reproduced at 153w/1685), all three upward d2_min
counterexamples, all non-localizer nets, both sparse-rung-2
exceptions, all three rigidity instances, the deepest-ladder tie
(rand01-r2, 15 iterations), and the maximum-weight certificate
(rand18-r2, 276w — CATCH 1's number, now first-hand re-derived).

Not replayed (7 nets / 14 rungs): rand02, rand22 (two-epoch X5
anchors), rand26, rand09, rand20, rand04, rand29 (heavy tail). See
section (ii) coverage honesty for their verification status.

Additional first-hand sharpening from the support capture (both
d²=0 flagged rungs): rand06-r2's zero-distance support point is the
grid point (1,4) ON the triple point; rand17-r1's is the grid point
(−1,−1/2) ON its triple point. The grid-coincidence mechanism is now
pinned exactly for both instances — support ON the obstruction
vertex, via the half-integer constraint grid.

No catch in this addendum changes any verdict above: ACCEPT with the
seven dated corrections stands.

