# PREREGISTRATION FC-P3 — the DM dual-pair crossing-point forms census (T-28.6(b) at K≤2-grade; 28-net)

**Registered 2026-11-20 (window 8, second half), BEFORE any
registered run.** Probe status (pre-prereg, first-hand, this
window): the obstruction geometry is CONCURRENCY — ALL 28
exp-037-certified nets' wall arrangements have ≥ 1 triple point
(≥ 3 concurrent walls; 18/28 have no parallel classes; census
{(0,3):6, (0,2):7, (0,1):8, (1,3):3, (1,2):3, (1,1):1}) —
matching the classical power-ideal story: the K≤2 hinge basis
spans general-position arrangements (restriction argument) and
fails exactly at concurrencies. The dual-pair probe then measured
the T-28.6(b) prescription on 3 nets, BOTH normal readings:
**6/6 rungs INCONSISTENT with directly-verified certificates**
(rand02: 40w @343 / 54w @562; rand03: 52w @391 / 58w @437;
rand15: 83w @349 / 138w @382). No post-hoc rescue.

## The question (T-28.6(b), at K≤2-grade)

Do the classical crossing-point completion forms — new lines
through in-box wall-pair crossings with normals "dual to the
wall-normal pairs" — rescue K≤2 representability? The two
readings tested: rung 1 = nᵢ+nⱼ (the cone generator); rung 2 =
also nᵢ−nⱼ. Probe says no on 3/3. This census measures it on all
28.

## Registered procedure (per net)

- **Forms**: the net's deduped library forms ∪ dual lines: for
  each pair of wall lines (from the frozen reps' region walls)
  with a rational crossing point p in the closed box [−4,4]², a
  line through p with normal nᵢ+nⱼ (rung 1); if rung 1 is
  INCONSISTENT, add also nᵢ−nⱼ (rung 2). Zero normals and
  duplicates (canonical-line) dropped. Probe sizes: 15–32 forms,
  453–2051 atoms.
- **Atoms**: full K≤2 over the union form set (the frozen
  build_atoms: c/x1/x2 + singles + pairs, all sign variants).
- **Adjudication (identical to FC-P2/exp-037)**: grid-LADDER
  constraint generation (1/2 base; 1/4, 1/8, 1/16 held-out;
  caps 24 iterations / 3000 points); INCONSISTENT → extract the
  dual certificate and VERIFY DIRECTLY (every atom annihilated,
  ∫f dμ = 1) → THEOREM (restriction argument; non-membership
  over any domain containing the sample points). LADDER-CLEAN →
  the COMPLETE cell-wise coefficient check over the FULL
  arrangement (union forms); PASS → PROVEN representable (a
  genuine rescue — recorded); FAIL → continue with cell-wise
  falsifiers (the exp-037 continuation protocol).
- **Structural record (per net)**: the certificate's support
  points and weights; each support point's distance to the
  nearest wall-arrangement triple point; the |μ|-mass fraction
  within 1/4 of a triple point. (The obstruction-localization
  datum — is the witness concentrated at concurrencies?)
- **Census targets**: the 28 exp-037-certified nets (25 primary +
  rand01/04/25). rand13/28 excluded (K≤2-representable
  already; span only grows).

## Registered predictions (before the run)

- **Primary (calibrated 6/6)**: all 28 nets INCONSISTENT at rung
  1 with verified certificates, and at rung 2 likewise → the
  dual-pair crossing-point forms do NOT complete the K≤2
  vocabulary for these configurations: the classical completion
  story fails at this grade. The additive-spanning question
  (T-28.6(c)) moves to: dual forms at K≥3-over-union — which is
  **beyond exact-fraction feasibility at census scale (compute
  boundary recorded honestly**: the union form set reaches 32
  forms; K=3 triples ≈ 1.2×10⁵ atoms).
- **Alternative outcomes recorded honestly**: any net RESCUED
  (cell-wise proven) at either rung is a genuine split finding —
  the census measures it; no point prediction on the ratio.

## Gates (pre-committed)

- **K1 (resolution)**: every net × rung ends RESOLVED
  (certificate theorem or cell-wise proof). UNRESOLVED-at-cap →
  K1 FIRES (verbatim, no rescue).
- **K2 (verification)**: every certificate passes direct
  independent verification; every rescue passes cell-wise before
  any claim. Any failure → K2 FIRES.

## Cost (honest)

Probe throughputs: rung 1 ≈ 40–60 s/net; rung 2 ≈ 2–13 min/net
(heaviest: 7-wall nets). 28 nets × both rungs ≈ 1.5–4 h single
CPU, exact Fractions.

## Two-hands / provenance

Designer: this prereg + the window-8 probe chain (the concurrency
diagnosis on all 28 nets; the 3-net two-rung probe with verified
certificates). Executor: first-hand script importing the FROZEN
exp-028 machinery and the exp-037 ladder/cell-wise/certificate
layer. Second hand (λ74): re-derive the general-position
restriction argument and the concurrency diagnosis; re-verify
all certificates; adversarially examine the dual-normal readings
(is nᵢ±nⱼ the right "dual"? name the classical prescription if
it differs and test it); examine the compute-boundary honesty
(K≥3-over-union); verify the obstruction-localization record
(certificate mass vs triple points).

---

**[DATED ERRATUM 2026-11-21 (λ74 second-hand audit; adjudicator
re-verification — appended per the dated-layer rule; the frozen text
above is NOT edited):]**

1. The probe-status compute-boundary figures ("union form set
   reaches 32 forms") reflect the 3-NET PROBE maximum. The landed
   census maximum is **44 forms** (rand06-r2; run-output-b2.txt:64).
   Under the frozen build_atoms convention (atoms(K≤2) = 2n²+3),
   K=3-over-union = 8·C(44,3) + 2·44² + 3 = 109,827 ≈ 1.1×10⁵ atoms
   (at the stated n=32: 41,731). The registered "≈1.2×10⁵" matched a
   4·n(n−1)(n−2) ordered-triples miscount. The infeasibility
   conclusion stands under every convention.
2. The probe-status parallel-class census ("18/28 have no parallel
   classes; census {(0,3):6,(0,2):7,(0,1):8,(1,3):3,(1,2):3,(1,1):1}")
   is IRREPRODUCIBLE under every reading tested and internally
   inconsistent (its (0,·) rows sum to 21 ≠ 18). The true wall
   census (λ74, exact; l74-census-hunt.py): only **2/28** nets
   (rand11, rand14) have no parallel wall class; the (walls−3,
   parallel-class) census is {(0,1):2, (1,1):7, (2,2):10, (2,3):9}.
   The "18/28" figure is impossible a fortiori given the now-PROVEN
   M010 pigeonhole (19 cohort nets have W ≥ 5 walls, every one
   forcing a parallel pair). The load-bearing concurrency datum
   (ALL 28 nets ≥ 1 triple point) STANDS — re-verified exactly
   (56/56 triple locations/multiplicities against
   results-e038.json). Echoes of the stale sentence
   (knowledge/CRITIC-PROTOCOL.md:4973-4974; logs/cycles.md:7304-7305;
   RESULTS-LAYER-TEMPLATE.md:49-50) are superseded by this erratum.
   Damage: NONE to the registered predictions/gates (which do not
   use the parallel-class census); none to the FRONTIERS
   registration (which does not repeat it).
