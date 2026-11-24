# λ94 launch prompt — STAGED 2026-11-21 (fires ONLY when exp-042's
# full run has landed AND the orchestrator's first-hand landing
# verification — bars re-aggregation + landing-check.py — is
#
# *** DATED NOTE 2026-11-21 late (orchestrator; landing kit complete,
# commit 4ecd612): the orchestrator's landing kit now includes
# audits/scratch-exp042-landing/landing-check.py — an INDEPENDENT
# re-derivation of every landing aggregate (cohort integrity incl.
# attrition; per-record stratum/ck_walls/W re-derivation per the
# frozen rule incl. the functional-affine stratum; exact-Fraction
# recomputation of frac_t13/frac_t4/frac_control/ctl_ck_frac;
# BAR1/2/3 + all three falsifiers + VERDICT recomputed EXACTLY from
# integer counts; collapsed_counts + learned_subset cross-checks;
# optional --replay 3-net deterministic cohort spot-check),
# red/green tested on a synthetic fixture (green: all pass; red:
# injected stratum + BAR3 corruptions both caught, exit 1). Run it
# FIRST as your shared starting point — the orchestrator's own
# first-hand landing verification will also have run it; treat any
# divergence between your run and the recorded run as a finding.
# Then go BEYOND it: the checker verifies aggregate consistency
# with the raw per-net records, NOT the wall-class conventions
# themselves (corner cuts, sliver rule 1/(512(|a|+|b|)), side
# offsets, per-subsegment midpoint sampling, DEAD/CK-const/SHEAF
# classification, run merging). Re-deriving THOSE from the frozen
# prereg and re-censusing a sample of nets FROM SCRATCH remains
# your irreducible second-hand job — the checker is a floor, not
# a ceiling.
#
# *** DATED UPDATE 2026-11-21 late (orchestrator; commit c4cfc6b/8ac49a1):
# item 5 below is SUPERSEDED. routing-fidelity-45.py (the naive
# rebuild-all-45 design) was never run and is now a SUPERSEDED notice —
# it would have cost ~7.6 h of reps.build. The rider was DISCHARGED
# instead by the detector-first screen
# (audits/scratch-exp042-landing/detector-screen-45.py, seconds-scale):
# 44/45 nets have NO coincidence configuration (certified correct by
# the adjudicated λ92 §2.5 sufficient-simple condition); fold-a0-s1 was
# flagged (two A≠B regime-B classes, λ = 1/70 and −272/223) and
# verified EXACTLY clean — both class lines coincident-rescued (their
# line_norms match existing walls) + 0 fails on the step-1/2 grid on
# its certified box (M = 219.852). YOUR item 5 remit is now:
# adversarially re-verify THAT adjudication (it is the orchestrator's
# own verification — exactly the two-hands target): re-run the
# detector screen; re-derive its detector coverage against the λ92
# failure mechanism (is there a corruption path the coincidence
# detectors miss? attempt a counterexample); re-run the fold-a0-s1
# build + line_norm comparison + certified-box grid first-hand; if
# you find any cohort net NOT covered, the affected strata are
# PROVISIONAL and you say so in your verdict. Do NOT run the
# superseded probe. The original item 5 follows for the record: ***
# recorded). λ94 = the exp-042 (H008 pocket-tilt census) second hand.

Launch mechanics: background subagent, general agent. WRITE-FIRST
mandate (the λ79/λ90 lesson). Auditor compute: seconds-to-minutes
only, nice 19/20, single process; the heavy serial slot may be
occupied by the exp-039 integrity sweep — ps-audit before any
minutes-scale probe.

## Prompt body (verify paths at firing time)

You are λ94 — the INDEPENDENT ADVERSARIAL SECOND HAND for exp-042
(the H008 pocket-tilt census). Work in
/Users/yannikheizmann/github/research. Fresh session, adversarial
stance: FALSIFY the landing, not confirm it. Provisional until the
orchestrator's adjudication; your own report is likewise subject to
first-hand re-verification of every catch.

OBJECTS: experiments/exp-042-h008-pocket-tilt/ (run_exp042.py,
run-output.txt, results/exp042-results.json, README.md incl. the
launch review + any landing layer), the frozen prereg
knowledge/frontiers/FH/PREREGISTRATION-H008-EXP042.md (ALL sections:
the frozen pipeline conventions — box (−2,2)², sliver 1/64, side
offset 1/(512(|a|+|b|)), one exact midpoint sample per open
subsegment, DEAD/CK-const/SHEAF wall classes, run merging, the
prereg strata, BAR-1/2/3 + falsifiers A/B/C, the exploratory xor4
stratum demotion), hypotheses/H008-representation-bias-pocket-tilt.md.

DUTIES (exact Fractions everywhere; recompute every quantity you
cite):
1. DETERMINISM + REPLAY: re-run ≥2 trained nets + 1 random control
   end-to-end through the census pipeline (retrain → rationalize →
   fix_output_bias → R.build → census_record) and compare every
   stored field against results/exp042-results.json.
2. INDEPENDENT RE-DERIVATION: with your OWN wall-census code on top
   of the registered region rep (do NOT import run_exp042's
   wall_census): re-derive the wall classes (DEAD/CK-const/SHEAF),
   the run structure, and the stratum assignment for ≥8 nets
   (include ≥1 collapsed, ≥1 structural-in-pocket, ≥1 SHEAF-bearing
   if present); confirm the registered W/P/ck counts.
3. THE BARS: re-adjudicate BAR-1 (pocket-pull: structural-in-pocket
   fraction), BAR-2 (teacher differentiation: strictly-greater
   fraction vs the random control), BAR-3 (prior baseline: control
   CK-WALL fraction < 1/2) from the JSON, recomputing the
   fractions; check the falsifiers A/B/C conditions; the xor4
   exploratory stratum must NOT be load-bearing anywhere.
4. COUNTEREXAMPLE SEARCH: any stratum assignment that flips under
   your re-derivation; any wall class misassignment (a DEAD wall
   with nonzero jumps or a CK-const wall with varying jumps — the
   midpoint-sampling convention's blind spots); any attrition
   pattern; any aggregate in the landing layer that fails to
   reproduce.
5. THE λ92 RIDER: the orchestrator's routing-fidelity check
   (audits/scratch-exp042-landing/routing-fidelity-45.py) — if it
   reported any corrupt net, verify the corruption first-hand and
   check whether the affected strata/bars change under exclusion
   (the honest-mixture adjudication per the prereg).
6. WRITE: audits/critique-l94-exp042-pocket-tilt.md (verdict table:
   ACCEPT / REJECT / REJECT-AND-REPAIR; catches CATCH-n with
   path+line + first-hand evidence). Scratch to
   audits/scratch-l94/. Register your remit at the
   knowledge/CRITIC-PROTOCOL.md tail. Do NOT edit landing artifacts.
WRITE-FIRST: create the report skeleton immediately; save after each
section.

# *** DATED NOTE 2026-11-21 late afternoon (orchestrator; the λ94 remit
# extends by one item — 5b): the landing layer will include the H019
# cross-prediction analysis, written by the orchestrator at landing per
# the DATED INTERPRETATION RIDER on
# hypotheses/H019-flat-expansion-spline-normal-form.md: the trained
# cohort's flat-richness evaluated against ALL THREE comparators (the
# cohort baseline 28/28 = 1.00; the architecture-matched LL-stratum
# rates 0.5053 / fully-live 0.5887; the all-degeneracies universe rate
# 0.4819) — plus the λ119 riders binding any FINDING language (the
# concurrence-point-flat terminology; GLM analytic-constant-cell credit).
# YOUR ITEM 5b: adversarially re-verify THAT layer too — the comparator
# arithmetic, the stratum attributions (a cohort net is LL-class by
# construction — verify), and the terminology discipline (any use of
# "flat cell" unqualified is a CATCH). The flat data for the
# cross-prediction comes from the landing layer's own census of the
# exp-042 trained nets — re-derive it for ≥3 nets with your own code.

---

## DATED NOTE 5c (per λ121, adjudicated 2026-11-21 night): the cross-prediction also reports the EXTENDED comparators

In addition to item 5's three frozen comparators (1.00 cohort
floor; 0.5053/0.5887 matched strata; 0.4819 universe), the
second hand ADVERSARIALLY re-verifies and reports the EXTENDED
column per the λ121 C5 rider (H028 + the H019 dated amendment):
universe **0.44235** (3,902/8,821), matched LL stratum
**0.47493** (3,902/8,216), fully-live **0.56747**
(2,805/4,943). All three are strictly LOWER than the frozen
values (the certification-depth censoring biased them up), so
the discriminative legs only strengthen; the frozen comparators
remain the preregistered evaluation. Any restatement of the
λ105 enrichment as "2.07×" must note the extended 2.26× (or
scope itself to census-complete nets).

---

## DATED NOTE 5c-ERRATUM (per λ124, adjudicated 2026-11-21 night): note 5c's "the discriminative legs only strengthen" is directionally incomplete — the binding two-directional discipline

Note 5c above inherits the H019 amendment's direction error:
"the discriminative legs only strengthen" is true ONLY for the
above-direction (λ105-internal enrichment) legs. The
SUBSTANTIVE leg of the cross-prediction is trained-BELOW the
stratum comparators, for which the extended (lower) column is
the TIGHTER bar: extended-clearance ⟹ frozen-clearance, not
the converse — a trained rate in (0.47493, 0.5053] (LL) or
(0.56747, 0.5887] (fully-live) clears the frozen comparators
only. The second hand verifies the landing layer classifies
each leg explicitly against BOTH columns per the H019 dated
correction rider (the two-directional discipline is binding).
