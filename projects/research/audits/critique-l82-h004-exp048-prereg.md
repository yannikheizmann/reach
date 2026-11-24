# λ82 — H004/exp-048 preregistration audit (the dist_K decay census)

**Date: 2026-11-21.** Unit record: knowledge/CRITIC-PROTOCOL.md
[UNIT ONE HUNDRED-TWO]. Object under review:
knowledge/frontiers/FH/PREREGISTRATION-H004-EXP048.md (FROZEN at the
2026-11-21 exp-038b landing) + hypotheses/H004-distill-verify-surrogate.md.
The exp-048 executor does NOT exist yet — this audit ran BEFORE any
executor was written, exactly as the remit demanded, so every catch below
is receivable as a DATED CORRECTION LAYER at zero run cost.

All probes: seconds-scale exact-arithmetic only, on the frozen machinery
(exp-047's own imports; no census net touched beyond read-only
construction). Scratch + outputs: audits/scratch-l82/
(l82_vertex_cert_vacuity_probe.py, l82_probe_output.txt).

---

## ⛔ THE DATED CORRECTION — REQUIRED BEFORE ANY EXECUTOR IS DESIGNED

**The registered certification protocol (prereg §2) is UNSOUND and, as
a secondary consequence, VACUOUS. The prereg cannot stand as frozen;
exp-048's P2 leg must receive a dated correction layer before any
executor is written against it. Two independent terminal flaws, both
machine-demonstrated on the frozen machinery on an actual cohort net
(rand02):**

### FLAW 1 (soundness): "f − ĝ is PWL; its per-cell sup is attained at
vertices" is FALSE for every K ≥ 2.

- The prereg's own atom family (prereg §2, lines 38–42; built by
  exp-047's `build_atoms4`, experiments/exp-047-fcp4-k4-census/
  run_exp047.py:450–464) is hinge PRODUCTS of up to K signed affine
  forms. On a cell of the common refinement every active factor is
  affine and nonnegative, so each active atom is a **degree-≤K
  polynomial** (this is exactly what the validated restriction layer
  computes: `_restrict_atom4` over MONOS4, run_exp047.py:183–234).
  ĝ is a sum of such, so **f − ĝ is per-cell a degree-≤K polynomial,
  not affine**, for K ≥ 2. The vertex-attainment claim holds only for
  affine functions. It is TRUE for K = 1 (single hinges are affine on
  cells of the arrangement, which contains f's own kink lines — the
  exp-037/038 cell machinery's exact read-off depends on exactly this,
  run_exp038b.py:193–230).
- **Runnable counterexample (exact arithmetic, frozen machinery):**
  rand02, K = 3, the prereg §2 fit design verbatim → the registered
  vertex certificate reports residual 0 while the true |f − ĝ| at the
  cell-interior point (−2, 3/2) is exactly
  8801096868172925629265581585004490211415236304057403145403420203771 /
  2842934763890826953678472465202331844600814738378905825008813795040
  ≈ **3.0958** (audits/scratch-l82/l82_probe_output.txt). The vertex
  certificate under-reports the certified residual by the FULL amount
  — in the dangerous direction (a falsely small "certified" sup).

### FLAW 2 (vacuity): the registered fit design makes the registered
certificate identically zero.

- Prereg §2 (lines 43–47) puts **every cell's vertices** in the fit
  sample set, and the certification (§2 line 49–50) evaluates the sup
  **at those same cell vertices**. At K ≥ 3 the exact solve over the
  per-cell samples is CONSISTENT (underdetermined: 1565 atoms vs 59
  distinct samples on rand02 — probe; 6845 atoms vs 130–175 samples
  cohort-wide, table below), so ĝ **interpolates every sample,
  including every cell vertex** → the vertex-based "certified
  residual" is **exactly 0 for every net at every feasible K ≥ 3**,
  regardless of ĝ's true quality. The registered DECAY branch
  (§3: median dist_4 ≤ dist_1/4, with dist_4 = 0) would
  **auto-confirm on every run** — the instrument measures nothing.
  This is the same object class as the recorded standing trap
  "grid-verification is refinement-unreliable for CPWL identities"
  (CRITIC-PROTOCOL unit 85 record), now at the design level: a
  certificate evaluated only on the fit's own sample points is
  vacuous by construction.
- Additionally, at K = 2 the machinery's only solver
  (`fc1.rref_solve`) returns INCONSISTENT on rand02's 59 samples —
  the registered "least squares" fit **does not exist on the frozen
  machinery** for such nets (the prereg §2's stated computation,
  "rref on the normal equations", is not implemented anywhere in the
  frozen code, and at K = 4 its cost — forming a 6845×6845
  Gram matrix and rref'ing it in exact rationals — is orders of
  magnitude beyond the §5 60-min cap; see check 5).

### THE CHEAPEST SOUND ALTERNATIVE (recommended correction content)

Keep the genuinely validated FC-P4 layer (the SIGNED per-cell
restriction polynomial, MONOS4 — run_exp047.py:186–234, cross-validated
gates A/B + self-test S) and change the certificate from
"vertex-exact sup" to a **per-cell certified INTERVAL [L, U]** in exact
rational arithmetic, no sampling, no algebraic numbers:

1. **Per cell, form p = f − ĝ exactly** as a MONOS4 polynomial: f's
   affine restriction by the existing directional read-off
   (run_exp038b.py:193–230), minus the signed restricted atom sum
   (the exp-047 layer, verbatim).
2. **Certified lower bound L** = max of |p| over the cell's exact
   vertex set ∪ edge midpoints ∪ centroid (any exact evaluation is a
   rigorous lower bound of the sup).
3. **Certified upper bound U** = max multivariate **Bernstein
   coefficient** of p over a fan triangulation of the cell (degree-4
   Bernstein on a triangle: 15 coefficients, exact rationals;
   one adaptive subdivision level if the gap must tighten). The max
   Bernstein coefficient rigorously bounds the sup from above on the
   simplex — a coefficient method, not a sampling shortcut.
4. **Adjudicate the pre-committed bars conservatively**: DECAY uses U
   (U_4 small ⇒ true dist_4 ≤ U_4 small — the FAT-pocket direction is
   exactly what an upper bound supports); STALL uses L (L_4 large ⇒
   true dist_4 ≥ L_4 large). The §3 bars are then falsifiable both
   ways with zero post-hoc freedom; mixed otherwise, as registered.
   Cost: ~15 Bernstein coefficients per (cell, triangle) — negligible
   against the fit cost; the K2 gate wording changes from
   "vertex-exact" to "cell-wise certified interval (exact
   arithmetic)".
5. **The fit design must be repaired alongside** (this is required,
   not optional): (a) the fit sample set must NOT consist solely of
   the certification points — but more fundamentally (b) with
   1565–6845 atoms against 59–175 per-cell samples the "best
   surrogate" is an arbitrary underdetermined interpolant, so the
   measured quantity is not a meaningful distance (my probe's
   3.0958 interior residual IS that arbitrariness showing through).
   The honest cheap options, in increasing cost: (i) preregister a
   SMALL per-net atom subset (e.g., the rung-2 single/pair atoms +
   greedily chosen triples/quads with a pre-committed selection rule)
   so the fit is overdetermined on the per-cell design; or (ii) fit
   on the exp-037 grid ladder points instead (289→16641), accepting
   that at K = 4 even 4225 points < 6845 atoms leaves the fit
   underdetermined — i.e. (ii) alone does not fix K = 4. A dated
   correction should pick (i) with the selection rule pre-committed,
   or explicitly re-scope the K sweep to K ≤ 3 where the design can
   be made sound at feasible cost.
6. **The STALL interpretation clause must be weakened or backed by a
   lower-bound certificate**: the registered instrument (LS-fit
   residual) is an upper-bound-style reading; a stall of the
   measured value does not by itself license "cohort functions are
   FAR from low-grade spans" (§1 lines 32–34). The genuinely cheap
   lower-bound instrument ALREADY EXISTS and is being replayed by
   exp-047's secondary arm (`k3_replay_cert`, run_exp047.py:108–151):
   an exp-037 dual certificate μ with ∫f dμ = 1 annihilating all
   K ≤ 3 atoms gives the certified lower bound
   dist_K ≥ 1/‖μ‖_TV on the box (‖μ‖_TV = Σ|weights|, all exact,
   already banked per net). Folding this in makes the STALL branch
   genuinely approximation-theoretic at near-zero cost.

---

## Verdict table

| # | Check | Verdict |
|---|---|---|
| 1 | Rule-8 falsifiability of DECAY/STALL bars | **FLAW (formally pre-committed, VACUOUS as attached to the registered instrument — dist_4 ≡ 0 auto-confirms DECAY)**; mixed branch itself clean |
| 2 | §2 certification-protocol soundness (the key question) | **FLAW (unsound for K ≥ 2; vacuous by fit-design interaction; runnable exact counterexample)** — see the correction above |
| 3 | P1-gate dependency (FC-P4 rand13) | **PARTIAL** — blocking stated everywhere it should be, but the gate CANNOT validate what P2 imports (see below) |
| 4 | Fit protocol soundness (sample design, solver registration) | **FLAW (underdetermined interpolant; "least squares" not defined on the frozen machinery; sample design = certificate points)** |
| 5 | Cost honesty (60-min/K=4 cap, 112 serial solves) | **FLAW as stated (the registered normal-equations computation is cost-infeasible at K = 4 by orders of magnitude); the K1 gate measures only K = 2, where infeasibility can never occur** |
| 6 | Scope/novelty boundary (Klusowski–Barron vs. hinge products) | **VERIFIED** |

---

## Check 1 — rule-8 tests (GOAL.md §27 rule 8)

The bars (prereg §3, lines 58–64) are pre-committed, numeric, and
mutually exclusive (≥19/28 at dist_4 ≤ dist_1/2 vs ≥15/28 at
dist_4 > dist_1/2 cannot both hold since 19 + 15 > 28). The mixed
branch is honestly registered with an explicit no-post-hoc-refinement
clause. dist_1 > 0 is guaranteed for the cohort (every member carries
an exp-037 non-representability certificate at K ≤ 3, so dist_1 > 0
and the ratios are well-defined). **But rule-8 compliance is formal
only**: because of FLAW 2 the registered dist_4 reads 0 whenever the
K = 4 fit is feasible, so the DECAY branch confirms automatically and
the STALL branch can never fire except via K1-infeasibility — a
pre-registered test that cannot fail is not a falsifiable test.
Secondary (QUESTION-level): the K1 gate fires only at ≥ 5 nets
infeasible at **K = 2** (prereg §4 lines 70–73); if 1–4 nets are
FIT-INFEASIBLE-AT-K4 they drop out of the curve while the §3 bars
keep the /28 denominators — the prereg does not say whether dropped
nets count against the bars or force the mixed branch. The correction
layer should state this (cheapest: any net without a certified K=4
interval forces MIXED).

## Check 2 — the key soundness question, answered exactly

**(a) What exp-047's validated cell-wise layer actually certifies.**
`cellwise_verify_k4` (run_exp047.py:279–321) certifies **per-cell
EXACT COEFFICIENT IDENTITY**: on each realized cell of the form-set
arrangement (witness-scan enumeration, m38b `cell_witness_map`,
run_exp038b.py:74ff), f is read off as an affine function by exact
directional probes, the candidate expansion is restricted by the
SIGNED MONOS4 polynomial map, and the check requires the restricted
polynomial to (i) match f's three affine coefficients AND (ii) have
ALL degree-≥2 monomials exactly zero. This is an
exact-representability verifier (a binary verdict), not a residual
sup certifier. It is sound for its FC-P4 purpose (and its rand13
cross-validation, gates A/B + self-test S at run_exp047.py:360–446, is
genuine validation of the restriction layer — including the honest
sign-drop finding, audits/FINDING-2026-11-20-restriction-sign-drop.md).

**(b) Is the prereg's vertex-sup claim sound for K = 1, 2, 3, 4?**
K = 1: **YES** (f − ĝ affine per cell of the arrangement, whose line
set contains both f's kink lines and the atoms' hinge lines; sup of an
affine function over a polygon is attained at a vertex). K = 2, 3, 4:
**NO** — per-cell f − ĝ is a degree-≤K polynomial; the sup is not
generally attained at vertices. Machine-demonstrated at K = 3 on
rand02: vertex max 0, interior value ≈ 3.0958 at (−2, 3/2)
(audits/scratch-l82/l82_probe_output.txt). The general argument needs
no machine: two library forms bounding a cell from opposite sides
make the product atom an upside-down-in-the-interior term (the
x·(4−x) shape); the frozen machinery's own restriction layer computes
exactly these degree-≥2 monomials (MONOS4 line 183), which the FC-P4
verifier requires to VANISH — the exp-048 setting is precisely the
case where they do not vanish.

**(c) The correct exact certification and its cost.** See the
correction block at the top. Summary of the option space, cheapest
first: (i) certified interval [L, U] via exact evaluation points +
multivariate Bernstein coefficients over a cell triangulation — exact
rationals only, ~15 coefficients per triangle at degree 4, cost
negligible per cell, but yields an interval, not the exact sup (the
pre-committed bars remain fully adjudicable: DECAY on U, STALL on L);
(ii) exact sup via vertex + edge + interior critical-point
enumeration — the interior critical points of a degree-4 bivariate
polynomial are roots of a degree-3 polynomial system and are generally
IRRATIONAL, so exactness requires algebraic-number arithmetic
(resultants/Sturm) — exact but heavy, and a large cost step for a
census instrument; (iii) subdivision to exhaustion — never certifies
exactness in finite steps. Recommendation: (i), with the exp-037 dual
certificates (already replayed by exp-047's secondary arm) folded in
as the certified LOWER-bound instrument for the STALL interpretation.

## Check 3 — the P1-gate dependency

Stated as blocking everywhere it should be: prereg §2 line 52–54
("P1 gate (binding, before any P2 run)"), §4 line 76–77 ("The P1 gate
failing blocks everything"), and the H004 hypothesis file (lines 3–8,
157–164). The sequencing decision (executor written only after FC-P4
lands) is honored. **But the capability claim fails**: prereg §2 line
53–54 says the P1 gate means "zero new infrastructure for the
certifier" — false. What FC-P4's rand13 cross-validation validates is
(i) the signed restriction layer and (ii) the identity-verifier, on an
exactly-representable K ≤ 2 expansion where f − ĝ ≡ 0. It structurally
cannot exercise a residual sup: there is no residual. The residual
certifier exp-048 needs (per-cell sup/interval of a NON-identical
polynomial), the LS-fit pipeline, and the sample-design interaction
are all NEW, unvalidated machinery. The correction layer should
re-state the P1 dependency as: "FC-P4 validates the restriction
layer ONLY; exp-048's certifier is new machinery and needs its own
rand13-style known-good/bad cross-validation with a NON-zero residual
instance (e.g., a deliberately perturbed expansion whose per-cell
polynomial has a known interior sup, checked against the interval
certificate)."

## Check 4 — fit protocol soundness

- **Sample design sufficiency for the FIT: FLAW.** Measured on the
  frozen machinery (probe, audits/scratch-l82/): cohort nets have 11
  deduped forms, 26–35 arrangement cells, and atom counts
  K2 = 245, K3 = 1565, K4 = 6845 (identical across the four probed
  nets; exp-047's own docstring says 4523–6845 for the cohort,
  run_exp047.py:454). The per-cell design yields only ~59–175
  DISTINCT samples (vertices shared between cells; the prereg's
  "4 vertices" per cell is also descriptively wrong — realized cells
  have 3–6+ vertices). At K ≥ 3 the fit is underdetermined by more
  than an order of magnitude and, when consistent (demonstrated on
  rand02 at K = 3), is an arbitrary interpolant whose off-sample
  behavior is uncontrolled (interior residual 3.0958 with all vertex
  residuals 0). The design is therefore NOT sufficient for a
  meaningful fit, and its overlap with the certificate point set
  destroys the certificate (FLAW 2).
- **The registered solve: FLAW.** Prereg §2 lines 45–47 register "the
  solve is exact (rref on the normal equations)" with float-first +
  exact-refine properly subordinated (that part is honestly worded).
  But the frozen machinery has no normal-equations least-squares
  solver: its only engine is `fc1.rref_solve` on the sample×atom
  matrix, which is a CONSISTENCY solver (returns None on
  inconsistency — demonstrated: rand02 K = 2 INCONSISTENT, so the
  registered procedure yields NO fit and NO dist_2 for such nets), and
  on a consistent underdetermined system it returns one arbitrary
  particular solution. "Least squares" as registered is not the
  machinery's computation, and the normal-equations route as written
  is cost-infeasible at K = 4 (see check 5). The correction must
  either register the machinery's actual solve (consistency-based
  spanning fit — which changes the meaning of dist_K and makes the
  K = 2 INCONSISTENT case a registered outcome) or implement a real
  exact LS with its cost honestly registered.

## Check 5 — cost honesty

- The prereg §5 (lines 81–86) quotes "395–3875 form-set atoms" and
  says degree-4 products "grow this further — the FC-P4 atom counts
  are the reference". The actual K = 4 reference numbers are
  4523–6845 (exp-047 docstring, run_exp047.py:454; my probe: 6845 on
  all four probed nets). The understatement is acknowledged in
  direction but not in magnitude; the correction layer should quote
  the actual counts.
- The registered computation "rref on the normal equations" at K = 4
  means exact-rational rref of a 6845×6845 matrix, preceded by
  forming it (~175 × 6845² Fraction multiply-adds ≈ 8×10⁹). This is
  orders of magnitude beyond the 60-min/K = 4 cap, so the cap as
  registered is not honest for the registered computation. (The
  machinery's actual direct rref on samples×6845 is comparable to
  exp-037's capped ladders, but that is NOT what §2 registers.)
- The K1 gate (§4 lines 70–73) fires only if ≥ 5 nets are infeasible
  at **K = 2** — where the solve is 59–175 samples × 245 atoms,
  trivially feasible. The gate as designed cannot fire on the real
  cost boundary (K = 3/4); per-net FIT-INFEASIBLE-AT-K4 recording
  (same clause) does handle the blowup, but the "K1 fires only if ≥ 5
  nets are infeasible at K = 2" trigger measures nothing.
- The 112 serial (fit, certify) pairs, single CPU, nice 20: consistent
  with the user CPU policy as stated; serial-plan honesty is fine
  given a sound per-pair cost — which the above breaks.

## Check 6 — scope/novelty boundary

VERIFIED. Prereg §6 (lines 88–98) maintains the instrument-not-theorem
framing: Klusowski–Barron own the SINGLE-ridge-function m-term L∞
rates; F-C's dictionary is hinge PRODUCTS (a different dictionary); the
experiment measures the actual cohort-certified dist_K curve as an
instrument. This matches the first-hand-verified prior-art update in
hypotheses/H004-distill-verify-surrogate.md lines 120–155 (K-B full
text, PWA-abstraction and Siegel–Xu anchors, the 2026-11-20 dated
update). One precision note (non-blocking): with the correction's
interval-certificate, the "no-relaxation-gap" phrasing (§6 line 95,
"the exact-arithmetic no-relaxation-gap cell-wise certifier") should
be re-worded — an interval certificate has a certified (rigorous,
exact-arithmetic) gap; what survives is "no floating-point gap".

---

## Non-blocking observations (scope discipline)

1. The prereg's §1 definition of dist_K ("the certified L∞ residual of
   the BEST K-term surrogate") vs. the §2 procedure (residual of ONE
   LS fit) diverge; the H004 hypothesis file's P2 definition
   (line 41) carries the same conflation in parentheses. The correction
   layer should pick one (the instrument reading: "the certified
   residual of the registered fit protocol") and weaken the
   FAT/stall interpretive claims accordingly — or add the dual-
   certificate lower bound (top of report, item 6) which repairs the
   stall direction cheaply and rigorously.
2. exp-047's secondary arm (`k3_replay_cert` + `quad_surviving_fraction`,
   run_exp047.py:108–175) is a ready-made, near-zero-cost lower-bound
   instrument for exp-048's STALL branch (1/‖μ‖_TV with ‖μ‖_TV =
   Σ|λ_i|, all banked exact) — recommended for adoption in the
   correction, as above.
3. My pair-critical-point probe (1,430 active form-pairs × 26 cells on
   rand02) found NO single pair-atom with an interior product maximum
   on a realized cell — the interior maxima arise at the SUM level
   (the demonstrated 3.0958 instance), not the single-atom level. This
   is reported for completeness: it does not soften FLAW 1, since the
   certificate must be sound for the fitted sum, and the sum's
   interior excess is machine-demonstrated.

## Process record

- Remit appended to knowledge/CRITIC-PROTOCOL.md per instruction
  ([UNIT ONE HUNDRED-TWO], dated 2026-11-21), before any audit work.
- All evidence first-hand: file reads of the frozen sources cited by
  line; two exact-arithmetic probes on the frozen machinery (atom/cell
  census over 4 cohort nets; the fit-and-certify counterexample on
  rand02), both seconds-scale, no census net touched, no frozen file
  modified, no minutes-scale compute (per the CPU policy).
- Every FLAW above carries either a runnable counterexample with
  preserved output (FLAWS 1–2, check 4) or a source-inspected
  cost/definition derivation (check 5, the §2 solver registration);
  mere skepticism is confined to the QUESTION-level items.

VERDICT: **the frozen exp-048 prereg REQUIRES a dated correction layer
before any executor is written.** The K = 1 leg and the FC-P4
restriction layer it imports are sound; the §2 certificate, the §2
fit design, and the §5 cost registration are not, and the §3 bars are
vacuous as attached to the registered instrument.
