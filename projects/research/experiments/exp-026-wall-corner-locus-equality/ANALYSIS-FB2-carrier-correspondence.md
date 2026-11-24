# ANALYSIS LAYER (dated 2026-11-19, post-registration): the component–carrier correspondence — descriptive, on the landed fb1b census

**Provenance.**  This note analyzes ONLY data already recorded in
`fb1b-results.json` (the frozen run-2 census of exp-026).  No new
computation on nets; every number below is a re-tabulation of the
landed per-point jump data (first-hand script, deterministic, exact
Fractions from the JSON).  It is the TYPE-SIDE companion to
exp-030's geometric side (wall-carrier classification,
out-of-sample).  Status: DESCRIPTIVE census analysis — a candidate
law (F-26.6), NOT a preregistered test; the out-of-sample
type-side confirmation is the candidate F-B-2 probe (see Next).

## The correspondence table (all 144 jump points of fb1b)

Wall stratum → geometric carrier (exp-029/030) → the KEY-2
components that jump:

| stratum (n) | carrier event | jumped components (machine) |
|---|---|---|
| edge+ (24) | u₁-line EXITS the box → parents (0,·) die | **exactly** {parent(0,0).cells, parent(0,1).cells, small_glob} — 24/24, zero deviations (incl. the 8 superposed points) |
| edge− (24) | u₁-line ENTERS the box → parents (1,·) born | **exactly** {parent(1,0).cells, parent(1,1).cells, small_glob} — 24/24, zero deviations |
| tilted, unshadowed (8 = 6 pure + 2 with kink-cancel) | L_A wedge dies at corner (−2,2)/(2,2) | **exactly** {parent(1,1).cells, small_glob} — 8/8; NO (0,·)/(1,0) components anywhere |
| reader-sign, ν=0 (51) | u₂ reader flip (+ wedge-sliver birth/death when the u₁-line is inside the box) | parent(0,1).survP/survQ + parent(1,1).survP/survQ always (45/45 pure); parent(1,1).cells ⟺ sliver (below); small_glob coarsely (two co-carriers) |
| kink-cancel, ν=1 (43 pure + superposed) | hull-form merge z₁|(0,1) = −νx₂ ↔ z₃|(0,1) = x₂ at parent (0,1) | big_glob always (41/41 pure); small_glob ⟺ u₁ live (below) |
| shadowed loci (20 + 9) | (no box event — corner outside the (1,1) parent / shadowed) | CALM (F-26.3 unchanged) |

## The two sharp sub-laws (machine-verified on the landed data)

1. **Sliver law (reader-sign).**  parent(1,1).cells jumps at a ν=0
   point **iff** the wedge sliver is present, i.e. iff the u₁-line
   is inside the box: |δ| ≤ 2|w|.  Agreement 48/51; the 3
   "mismatches" are exactly the edge−-superposed points
   (1,−2,0), (−1,−2,0), (2,−4,0) where parent(1,1).cells jumps via
   the parent BIRTH carrier (δ = −2|w| exactly), not the sliver.
   On non-edge-tagged reader-sign points: 48/48 with the strict
   form |δ| < 2|w|.  Mechanism hand-derivation: for ν → 0⁺ the
   wedge {x₁ ≥ −δ/w, x₂ ≥ 0, w x₁ + δ ≤ ν x₂} degenerates to a
   sliver hugging the u₁-line, present iff that line cuts the box;
   for ν < 0 it is empty — so crossing ν = 0 flips sliver presence
   exactly there.
2. **u₁-live law (kink-cancel).**  At pure kink-cancel points the
   box glued counts (small_glob) jump **iff** u₁ is live
   (δ > −2|w|): the 8 points WITHOUT small_glob are exactly
   {(±1, −3), (±1, −5), (±1, −7), (2, −5), (2, −7)} — all with
   δ < −2|w| (u₁ dead); 8/8 exact.  The certified-box glued counts
   (big_glob) jump always (the merge is visible on the certified
   box regardless; on the box it needs the u₁-live forms).

## The candidate law (F-26.6, CANDIDATE — descriptive, in-sample)

**Component–carrier correspondence:** at every registered wall,
the set of KEY-2 components that jump is exactly the set of
components attached to the wall's geometric carrier — the line
whose box-event the wall is.  Edge walls flip exactly the
feasibility-dying/born parents' components; the tilted wall kills
exactly the parent-(1,1) wedge components; reader-sign rewrites
exactly the reader-form components at the parents that read u₂
(plus the sliver's (1,1) cells when present); kink-cancel merges
exactly the (0,1)-parent hull forms.  Together with exp-030
(geometric side, out-of-sample) this is the wall law in both its
halves: **walls = carrier box-events; jumps = carrier-attached
components.**

Honest scope: descriptive re-tabulation of the 144 in-sample
census points; no out-of-sample type-side test yet; no proof.
The ν=1 glue merge interacting with the tilted wall
(kink-cancel+tilted points lose the big_glob mech to the wedge
death — 2 points) shows superposed carriers do not simply union;
that interaction is unexplained and recorded as such.

## Next (candidate F-B-2, preregistered before any run)

1. Out-of-sample type-side confirmation: KEY 2 on fresh combos
   (w ∈ {3, 1/2, −1/2, −3} as exp-030; ν fresh), with
   pre-committed falsifiers: any edge point whose mech deviates
   from the flip pattern; any tilted point with a non-(1,1)
   component; sliver/u₁-live sub-laws at the fresh grid.
   Requires a machinery probe (does the KEY-2 pipeline build for
   fresh w?) BEFORE the prereg.
2. The general-statement proof attempt (exp-026 README item 2)
   now has both halves characterized; the proof skeleton is:
   (a) walls ⟺ carrier box-events (family-scoped, census +
   hand derivation); (b) a component jumps ⟺ its carrier's box
   combinatorics jump.  Attach the present note as the census
   evidence for (b).
3. λ63 remit addition (see CRITIC-PROTOCOL.md): independently
   re-tabulate this correspondence from fb1b-results.json.

## PRECISION CORRECTION (dated 2026-11-19 window 4, same day,
## added BEFORE any F-B-2 run)

`run_fb1b.py`'s main loop records `mech` as `diff_parts(k0, kq)`
along the FIRST jumping axis direction only (`if not mech:` in
the six-direction loop) — NOT the union over all jumping
directions.  Every "jumped components" claim above is therefore a
claim about the first-jumping-direction diff (typically w+).  The
union over directions — the scientifically right quantity for
"the set of components that jump at the wall" — was never
computed by fb1b.  A union calibration over the 144 jump points
runs as a pre-registration probe; F-B-2 preregisters UNION-based
predictions (informed by that in-grid calibration, tested on
fresh w) and records per-direction diffs as well.  No claim in
this note is retracted: the first-direction tabulations stand as
stated; their interpretation is narrowed to first-direction
semantics.

## UNION CALIBRATION RESULT (dated 2026-11-19 window 4, added
## BEFORE the F-B-2 prereg; supersedes the dominance reading above)

A pre-registration calibration (calib_fb2_union.py; per-direction
component diffs at all six perturbations for each of the 144 jump
points; exact Fractions; output fb2-calibration.json, frozen with
exp-031) shows the table above was shaped by fb1b's
first-direction semantics.  Under UNION semantics the law is
CLEANER and exact:

**THE UNION LAW (in-grid, 144/144 machine-verified, 0
deviations).**  For every wall point,

  mech_union = ⋃ over the strata present of the stratum's
  canonical pattern, conditionals evaluated at the point:

  - edge+ (δ = 2W):      {p(0,0).cells, p(0,1).cells, small_glob}
  - edge− (δ = −2W):    {p(1,0).cells, p(1,1).cells, small_glob}
  - tilted (δ = 2ν+2W, ν>0): {p(1,1).cells, small_glob}
  - reader-sign (ν=0):  {big_glob, p(0,1).survP, p(0,1).survQ,
                         p(1,1).survP, p(1,1).survQ, small_glob}
                         ∪ ({p(1,1).cells} iff |δ| ≤ 2W)
  - kink-cancel (ν=1):  {big_glob} ∪ ({small_glob} iff δ > −2W)
  - shadowed loci:      contribute nothing (calm)

Superposition = simple component-set union (with conditionals) —
the "δ-wall dominance" rule and the kink∧tilted "residue" were
first-direction artifacts: the ν-wall components jump in the
n± directions, which fb1b's first-direction recording hid.
Corollaries: small_glob jumps at EVERY pure reader-sign point
(45/45 — the 35/45 was an artifact); the sliver conditional is
the exact p(1,1).cells separator (25 with, 20 without, 0 wrong);
the kink u₁-live conditional is exact both ways (33 live with
small_glob, 8 dead without).  Component vocabulary ever seen:
exactly the 10 names above (no others in any direction at any
wall point).

The out-of-sample test of this law (fresh w) is F-B-2,
preregistered in knowledge/frontiers/FB/PREREGISTRATION-FB-P2.md.

---

## ERRATUM E-26.1 (dated 2026-11-20, second-hand λ63 FLAW, verified
## first-hand; corrects the Sliver Law paragraph above — body above
## preserved verbatim per the frozen-file discipline)

The Sliver Law paragraph above states the **≤-form** law
(parent(1,1).cells jumps at a ν=0 reader-sign point **iff**
|δ| ≤ 2|w|) but names the 3 mismatches as the **edge−-superposed**
points (1,−2,0), (−1,−2,0), (2,−4,0). That identification is
WRONG for the stated law; the conventions are mixed:

- For the **≤-form** (the paragraph as stated): the 3 mismatches are
  the **edge+-superposed** points (1, 2, 0), (−1, 2, 0), (2, 4, 0)
  — sliver present (|δ| = 2|w| ≤ 2|w|) but parent(1,1).cells does
  NOT jump (first-direction mech = parent(0,0).cells,
  parent(0,1).cells, small_glob only). Verified first-hand against
  fb1b-results.json raw records. At the edge− points the ≤-law
  AGREES (sliver true, parent(1,1).cells jumps via the birth
  carrier, together with parent(1,0).cells).
- For the **<-form (strict)**: the mismatch set is exactly the
  edge−-superposed points (sliver absent under the strict reading,
  but parent(1,1).cells jumps via birth) — i.e. the note's named
  exception set belongs to the STRICT law, not the one stated.

Correct statement: on the 51 reader-sign jump points, the ≤-law
agrees 48/51 with mismatches exactly the edge+-superposed triple;
the strict <-law agrees 48/51 with mismatches exactly the
edge−-superposed triple; the two readings agree everywhere except
the six boundary points δ = ±2|w|. The union law, F-26.1/26.2/26.3,
and all other rows are UNAFFECTED (independently re-verified by
λ63's full re-execution: 144=144 reproduced, union law 0 violations
at the finest key granularity).

Provenance: FLAW found by second hand λ63 (audit report
audits/critique-l63-finding112.md, Item 3, with runnable evidence);
verified first-hand by the main agent from the raw fb1b-results.json
mech records before this erratum was written.

## Dated note 2026-11-20 (second-hand λ68): kink dead-side count

The u₁-live sub-law paragraph above states "33 live with, 8 dead
without". Under the in-grid pure-kink count the dead-without set
has **10** members (all small_glob-absent, 0 wrong — the
substantive claim, exactness both ways, is CONFIRMED by the
second hand's frozen-calibration recount and unaffected); the "8"
apparently excluded the two kink∧shadowed-corner points. First
run-output reproduction: λ68's re-execution (scratch
audits/scratch-l68/) shows live-with 33 ✓, dead-without 10.
