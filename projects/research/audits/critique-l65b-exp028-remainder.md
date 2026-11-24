# Critique λ65 chunk B — exp-028 remainder (UNIT 85, second hand)

Date: 2026-11-20.  Auditor: independent second hand (λ65b), compute-first,
exact Fractions.  Binding rules: CRITIC-PROTOCOL.md 1–33 (rule 2: FLAW
requires runnable counterexample or precise proof; rule 3: clean
verification is a valued outcome; rule 7: files only, no git).

Remit (CRITIC-PROTOCOL.md 3915–3930, chunk-B items): (i) independent
re-derivation of the coupling calculus T-28.1/T-28.2 (linking constraint
u₁+u₂ = v₁+v₂; affine-density shortage claim); (ii) the E-028-d witness
method (closed-cell convention; non-collinearity greedy; cell-count ==
|table| assert); (iii) the unresolved trio's honestly-recorded status;
(iv) claim-text defect search in README/prereg (incl. the pre-run
corrections and the E-028-b-c duality-direction correction).  Chunk A
(certificates, rand11 hand re-derivation, adversarial representable
sweep) is LANDED and not repeated.

Scratch: audits/scratch-l65b/ (coupling.py + coupling-output.txt,
cellwise.py + cellwise-output.txt, claimtext.py, claimtext2.py +
outputs).  All arithmetic exact (fractions.Fraction); all nets and
records loaded from the frozen exp-028 directory via importlib, no
edits to any frozen file.

--------------------------------------------------------------------
## (i) Coupling calculus: T-28.1 / T-28.2

### Hand re-derivation (from the machinery definitions)

Setup: f CPWL (a 2-2-2(3) ReLU net), wall arrangement from reps.build
(kink lines; G-1-asserted against exp-018 frozen tables).  For a wall
ℓ and p ∈ ℓ off all other walls, let J_ℓ(p) = (∇f⁺ − ∇f⁻)·n̂, the jump
of the normal derivative across ℓ at p.

**Lemma A (my re-derivation).**  J_ℓ is piecewise CONSTANT along ℓ, and
at a crossing of ℓ with exactly ONE other wall ℓ′ it CANNOT change at
all.  Proof: between crossings the adjacent cell pair is fixed ⇒ J
constant per segment (this is exactly the parenthetical inside README
T-28.1 — which already contradicts the lemma's "piecewise AFFINE"
statement).  At a simple crossing c of ℓ,ℓ′ with four one-sided
gradients g₊₊,g₊₋,g₋₊,g₋₋: continuity of f gives (g₊₊−g₋₊) ∥ ℓ's
normal and (g₊₋−g₋₋) ∥ ℓ's normal (each difference vanishes on a full
line through c), and likewise across ℓ′.  Writing
A = g₊₊−g₋₊−g₊₋+g₋₋ and grouping both ways gives A ∥ n̂_ℓ AND A ∥ n̂_{ℓ′}
⇒ A = 0 ⇒ J₊ = J₋.  ∎  Hence J_ℓ changes only at points where ≥ 3 walls
are concurrent, and there it changes by a discontinuity (a STEP).

**Lemma B (jump catalog of atoms — confirms T-28.2's catalog).**  For
the pair atom (s₁ℓ₁)₊(s₂ℓ₂)₊, the jump across ℓ₁ at p ∈ ℓ₁ (p off ℓ₂)
equals, in closed form, |∇ℓ₁|²·(s₂ℓ₂(p))₊ — i.e. a univariate hinge
density in the along-line parameter, with kink at the ℓ₁∩ℓ₂ crossing,
and INDEPENDENT of s₁.  Singles give constants; K-products give
(K−1)-fold hinge-product densities (product of continuous functions of
the line parameter).  All of these profiles are CONTINUOUS in t.

**Linking constraint — VERIFIED.**  Along ℓ₁ the pair's four variants
produce the profile u₁(ℓ₂|)₊ + u₂(−ℓ₂|)₊ with u₁ = c₊₊+c₋₊,
u₂ = c₊₋+c₋₋; along ℓ₂: v₁(ℓ₁|)₊ + v₂(−ℓ₁|)₊ with v₁ = c₊₊+c₊₋,
v₂ = c₋₊+c₋₋.  Then u₁+u₂ = v₁+v₂ = Σc identically, and the 4×4
variant→amplitude map has rank 3: required amplitude pairs (u₁,u₂) on
ℓ₁ and (v₁,v₂) on ℓ₂ are simultaneously realizable IFF
u₁+u₂ = v₁+v₂ — precisely the README's "one scalar linking constraint
(u₁+u₂ = v₁+v₂ = Σc)".  Compute check (coupling.py part B, rand13's
two wall forms, all c = 1): the closed form |∇ℓ_w|²·(s_o ℓ_o(p))₊
matched the directly-measured two-sided affine-fit jump EXACTLY at
all 8 (variant, probe) combinations on both walls; the u-structure
(variants with equal s₂ give equal jumps along ℓ₁) and v-structure
both confirmed; 2+2 = 2+2 = 4 = Σc.

**T-28.1 as stated — FLAW (runnable counterexample + proof).**  README
§4 T-28.1: "along each wall ℓ, the gradient-jump function J_ℓ is
piecewise AFFINE in the along-line parameter, with kinks exactly at
crossings with other walls (between crossings the adjacent cell pair
is fixed)."  Both nontrivial clauses are false:

- "piecewise AFFINE": J_ℓ is piecewise CONSTANT (the lemma's own
  parenthetical proves constancy; a constant function has no kinks).
- "kinks exactly at crossings": at SIMPLE crossings J does not change
  at all (Lemma A); changes occur only at ≥3-wall points and are
  discontinuities (steps), never kinks.

Runnable counterexample (coupling.py part A, exact Fractions, stored
nets rand03 and rand02, one-sided gradients by exact 3-point affine
fits of reps.net_eval):

- rand03 (5 walls): 4 simple crossings observed — J constant across
  ALL 4; 4 multi-wall (triple) crossings — J CHANGED at ALL 4 (e.g.
  wall 0 steps −1/648 → 0 at the {0,2,4} concurrency; wall 1 steps
  7/18 → 1/3 at {1,3,4}).  Wall 4: constant along its whole line.
- rand02 (7 walls): 11 simple crossings — constant across ALL 11;
  5 triple-point crossings — CHANGED at ALL 5.
- Combined: 15/15 simple crossings with NO change, 9/9 multi-wall
  crossings with a step, and NOT ONE affine/kinked profile piece
  anywhere.
- Minimal analytic counterexample: f = max(0,x,y) (the prereg's own
  gating example): J along x=0 is 1 for t<0 and 0 for t>0 — a step at
  the triple point, not a kink.

Identifiable derivation error: prereg §3 says "between consecutive
crossings ... the two adjacent TERMS are fixed, so the jump is an
UNIVARIATE AFFINE function of the line parameter" — the value
difference of two fixed affine terms along the shared wall is
identically ZERO (continuity), while the gradient-jump difference is
CONSTANT; the sentence conflates the two and lands on "affine".
T-28.1 inherits the error and is labeled "(PROVEN, simple)".  It is
not correct as stated.

Severity: LOW for the registered empirical results — nothing
registered depends on T-28.1 (P-FC-1's adjudication is the
certificate-backed refutation, verified in chunk A; the prereg
heuristic was registered as falsifiable and its failure IS the
finding).  Material for the theory layer (see next).

**Affine-density shortage claim — VERIFIED, and strengthened.**  T-28.6(b)
says the classical toolkit suggests dual-pair forms "complete the
affine-density vocabulary that T-28.2 shows is short".  My
re-derivation confirms the shortage is real and locates it precisely:

1. For CPWL f, J_ℓ is piecewise constant; if the wall arrangement has
   NO ≥3-fold points, J is constant along each whole line (Lemma A),
   and f = affine + Σ cᵢ(ℓᵢ)₊ over the wall forms — singles COMPLETE
   the vocabulary; pairs are never needed.  Consistent with the data:
   every one of the 416 recorded expansions is affine + singles only
   (results.json: support_pairs = 0 on all 416; my cellwise run
   confirms the supports).
2. At ≥3-fold points J steps.  Every hinge-product atom — any K, any
   affine forms, wall-matched or "dual-pair" or anything else — has a
   CONTINUOUS jump profile along every line (Lemma B; a product of
   continuous one-sided hinges).  A finite sum has continuous
   profiles; a step profile cannot be matched.  Therefore NO finite
   hinge-product vocabulary with affine arguments can represent a
   step-jump f — this refutes the T-28.6(b) suggestion (dual-pair
   forms cannot complete the vocabulary) and answers T-28.6(c)
   negatively for step-jump nets (no K suffices, net forms or any
   forms).  The 2-2-2 nets have STRUCTURAL triple points (the bent
   kink of a depth-2 unit: the two masked-form lines meet on the
   level-1 unit line — the prereg's own "bent-kink subtlety"), which
   explains the 25/30 refutation and why the representable pocket is
   exactly the nets with ≤ 2 walls (family W=1, D-class/D1p W=2, D5
   W=0, rand13/28 W=2 — all 416).
3. A rigorous pair-inertness lemma for W ≤ 2 pruned libraries: on the
   open cell {ℓ₁>0, ℓ₂>0} exactly the (+,+) variant is live, and its
   quadratic content c·ℓ₁ℓ₂ cannot be cancelled by any other live
   atom (unique factorization of the quadratic form; the deduped
   library has no second pair with the same canonical lines), so
   c₊₊ = 0; likewise all four variants.  Empirically corroborated:
   0 pair atoms in all 416 supports.

Note on T-28.2's framing: the catalog itself (singles → constants;
pairs → (ℓ′|ℓ)₊ hinge densities; K-products → (K−1)-fold densities;
linking constraint) is correct and was verified above.  But the
implied matching story — f's affine-with-kinks profiles are spanned
by hinge densities "except the coupling" — mis-locates the
obstruction: by Lemma A the coupled pair system never arises for an
exact representation of a CPWL f (J is never non-constant continuous);
the actual failure mode of the 25 nets is the triple-point step,
which the linking constraint does not address.  Since T-28.2's text
does not explicitly claim the 25 failures are caused by the linking
constraint, I file this as an audit finding (with the corrected
calculus above), not as a separate FLAW.

VERDICT (i): **PARTIAL** — linking constraint u₁+u₂ = v₁+v₂ = Σc
VERIFIED (hand + exact numeric); T-28.2's atom catalog VERIFIED;
affine-density shortage VERIFIED and strengthened (steps are
unproducible by ANY product arity; the shortage is exactly the
triple-point content); T-28.1 as stated is a FLAW (proof of
piecewise-constancy + 15/15 and 9/9 runnable evidence on stored nets
+ the max(0,x,y) step counterexample); derivation error traced to
prereg §3's value-jump/gradient-jump conflation.

--------------------------------------------------------------------
## (ii) E-028-d witness method

Method as frozen (e028d_cellwise.py): per net, wall-matched pruned
atoms; re-solve on the 289-pt grid (exact RREF); assert support atoms
are affine kinds or single hinges of wall-matched forms; enumerate all
2^W sign patterns with the CLOSED-cell convention (bit 1 ⇔ a·p+c ≥ 0,
bit 0 ⇔ ≤ 0 — matches reps.build's table/tie convention, verified
against the code); witnesses = wall/box-edge line intersections +
box corners + midpoints, filtered by the pattern's closed constraints;
greedy 3-subset with exact determinant ≠ 0; assert g(p) = f(p) at all
3; assert n_cells == len(region.table).

Soundness audit from first principles:

- Closed-cell convention: correct.  Every box point lies in at least
  one full-dimensional closed pattern cell (perturb into an open
  sector at any wall-boundary point); degenerate (zero-area) patterns
  are contained in closures of full-dimensional ones and may be
  skipped.
- Affine-on-closed-cell premise: f is affine on each closed table
  pattern (reps.build's internal "pattern hits two pieces" assert
  never fired — 0 ERROR records in 444); each support atom is affine
  on each closed cell (single hinge of a wall-matched form: the cell
  fixes the sign; atom = sℓ or 0 there; wall-matched means positive
  multiple of the canonical wall, so cell bits fix the atom's sign).
- 3 non-collinear points determine a plane affine function ⇒
  agreement at the witnesses gives agreement on the whole closed cell.
- cell-count == |table| assert: present (line 136) and load-bearing:
  with certified box M ≥ 4, found-cells = table patterns exactly
  (a full-dim pattern inside the box hits a live cell; conversely),
  so a silently skipped full-dim cell would trip the assert.

Independent re-implementation (cellwise.py — my own Gauss-Jordan, my
own Sutherland-Hodgman closed-halfplane clipping, NO witness-count
cap; witnesses = every polygon vertex + centroid + a barycentric mix;
plus a step-1-grid coverage check), on 8 stored cases:
fam_w1_d-7_nu-2, fam_w1_d2_nu1/2, fam_w2_d7_nu2 (3 family nets),
D1, D4, D5, rand13, rand28.  Results (cellwise-output.txt): ALL PASS —
my full-dim cell count == |table| exactly in all 8 cases (family nets
2 vs 2; D1 4 vs 4; D4 4 vs 4; D5 1 vs 1; rand13 4 vs 4; rand28 4 vs
4), zero cell-wise failures at any vertex/centroid/mix, coverage
complete, supports match the recorded
expansions (family 1 single; D1/D4 support 2; D5 the constant atom;
rand13/28 affine + 2 singles), certified boxes M ≥ 4 for all 8.
This confirms the E-028-d outcomes on these cases without reusing any
e028d logic.

Two QUESTION-level method notes (no counterexample produced; results
not in doubt):

1. Greedy 40-candidate cap (e028d witnesses() searches only the
   first 40 candidate points, in hash-set order).  In principle a
   full-dim cell whose first 40 candidates are collinear would be
   silently skipped; for table-listed cells the |table| assert would
   then fire (so the recorded runs are guarded), but a skip could in
   principle be masked by a non-table pattern being counted instead.
   With M ≥ 4 non-table full-dim patterns cannot exist, so the assert
   closes the gap for M ≥ 4 nets; for M < 4 nets see next note.  My
   uncapped verifier found no such cell in 8 cases.
2. Certified-box scope: 83 of the 416 nets have certified box
   M < 4 (82 family nets with M ∈ {2, 3, 7/2, 11/4, 13/4} — all
   all-lines-through-origin configurations — plus D1p, M = 2).  For
   these, the machinery guarantees f's affinity per pattern cell only
   within [-M,M]², while the witnesses (and the "whole box" claim)
   extend to [-4,4]².  The E-028-d proof for these 83 nets therefore
   leans on the pre-registered hand-pins (family f = (x₂)₊ — which I
   verified directly: net_eval == (x₂)₊ at exact probes including
   |x| = 3.5, outside the certified box; D1p = (x₁)₊+(x₂)₊ — likewise
   verified at 8 probes out to |x| = 3.5) plus the census held-out
   checks.  The results stand, but T-28.7's blanket "proven CELL-WISE
   ... complete proof on the box" is machinery-complete only for the
   333 nets with M ≥ 4; for the 83 the construction argument fills
   the gap and should be cited.  (The |table| assert passing on these
   nets is consistent but does not itself certify the outer annulus.)

Also recorded honestly by the first hand (README §5): the two
mid-layer implementation fixes (strict det ≠ 0 witness filter; affine
atom kinds in the precondition assert) are disclosed and visible in
the frozen code — good practice.

VERDICT (ii): **VERIFIED** (method sound; independently re-implemented
and confirmed on 8 stored cases incl. both representable randoms;
counts match |table| exactly) — with two QUESTION-level scope notes
(40-candidate greedy cap, guarded by the assert; certified-box
M < 4 for 83/416 nets, closed by hand-pinned constructions rather
than by the machinery).

--------------------------------------------------------------------
## (iii) Unresolved trio (rand01, rand04, rand25) honestly recorded

Checked every recorded statement against the stored data:

- README §2 table: randoms "2 (rand13, rand28; cell-wise) | 25 (all
  with verified certificates) | 3 (rand01, 04, 25)" — arithmetic
  2+25+3 = 30 ✓; the trio appears in NO certificate store:
  certificates-census.json = {07,08,09,10,11,12,14,16,17,18,19,20,
  21,24,26,29} (16), e028c-classification.json PROVEN = {03,05,06,15,
  22,23,27,30} (8), certificates.json = rand02 only ⇒ 16+8+1 = 25
  PROVEN names, disjoint from the trio ✓.
- README §5 E-028-c: "8 PROVEN (03, 05, 06, 15, 22, 23, 27, 30 —
  certificates verified, 34–55 weights), 2 grid-verified at 1/4
  (rand01 iter-3/322 pts, rand25 iter-1/289 pts); dense 1/8
  re-verification: rand13/28 0 fails; rand04 20 fails, rand01 35
  fails, rand25 13 fails → reclassified UNRESOLVED (grid-ladder
  artifacts)".  Verified against e028c-classification.json EXACTLY:
  rand01 {VERIFIED, iterations 3, constraint_pts 322}, rand25
  {VERIFIED, iterations 1, constraint_pts 289}; dense: rand04
  fails_1_8 = 20, rand01 = 35, rand25 = 13, rand13 = 0, rand28 = 0,
  family_spot_bad = 0, six_bad = 0, all at 4225 points ✓.  The 8
  PROVEN nonzero-weight counts are {34,37,40,43,49,49,53,55} —
  range 34–55 ✓.
- README census detail: 423 consistent / 21 failures ✓ (results.json);
  17 stage=full grid-inconsistent + 4 full-escalated-heldout ✓;
  132 held-out failing points inside the consistent cohort ✓
  (34+13+39+21+25 = 132, from rand03/06/15/22/30 exactly).
- F-28.5 records the refinement-unreliability trap (rand01/04/25:
  exact on 1089 points, false at 4225) as a standing recurring-error
  class ✓ — honest and consistent with the stored dense records.
- No file promotes the trio: README §2/§5/§8 all say unresolved;
  PREREGISTRATION does not post-classify them.  One nit (see (iv)):
  §2's parenthetical "(held-out-failing)" strictly describes 5 of the
  6 stage=full census-consistent randoms (rand25's census solution
  passed the 1/4 held-out; its 13 fails surfaced only at 1/8).

VERDICT (iii): **VERIFIED** — the trio's unresolved status is honestly
and consistently recorded; every quoted number reproduces exactly from
the frozen layer artifacts.

--------------------------------------------------------------------
## (iv) Claim-text defect search (README.md / PREREGISTRATION.md)

### Verified claim-text (all reproduced exactly from stored data)

- §2 supports/expansions: family 408/408 support 1, expansion
  S:1:(0,1,0) coefficient 1, i.e. f = (x₂)₊ — confirmed (results.json
  expansion; direct net_eval == (x₂)₊ probes; b1 = (δ,0) so u₂ = x₂);
  six: D1/D1p/D2/D3/D4 support 2 two singles, D1 ≡ (x₂+1)₊+(x₁+1)₊
  with coefficients (1,1) exactly as hand-pinned in prereg §3; D5
  support 1 (the constant atom A:1 = 1); rand13/28 support 3
  (affine + 2 singles) ✓.
- §2/P-FC-5 distinct expansions: family 1, six 4 (D1≡D2≡D3 share
  one), core-414 5 ✓ (hash counts reproduce).
- §6 cost table: family 12/10/31 ops, 120/154/320 bytes (12 = prereg
  model 4+8·1; REGION 10 = 5W+5; NET 31 = 5·2+7·3 with the family
  [2,2,3,1] architecture — params 19 ⇒ bytes 16·19+16 = 320 ✓);
  D-class 20/15/24, 184/300/256 ✓; D5 4/5/24, 56/57/256 ✓
  (bytes_REGION = 16·3·(1+0)+2⁰+8 = 57 ✓ "D5 56 < 57 by 1 B");
  rand13/28 20/15/24, 184/300/256 ✓.  The §1 disclosure that the
  implementation's affine-op term was conditional while the prereg
  pinned it unconditional, and that the README reports the PRE-REG
  model, is accurate (code line 474; results.json stores the
  conditional value 8 for family, README reports 12) ✓.
- §6 storage: expansion < REGION bytes on 416/416 AND < NET bytes on
  416/416 ✓; "family 120 < 154 < 320" ✓.
- §2/P-FC-2: "randoms 5/9 ≤ 15 at census stage" ✓ (supports
  {10,3,12,3,10} ≤ 15 of {23,10,31,3,47,22,12,3,10}); dead-row atoms
  used = 0 on all census-consistent records ✓.
- §2 census detail: 423/21, 132, escalation-guard description
  (`if fails_eval and stage == "pruned"` — code line 431 verbatim) ✓.
- §5 E-028-b: rand02 K≤2-full 29 weights / 245 atoms; K3wall+K≤2 66
  weights / 525 atoms ✓ (certificates.json).  T-28.4's "24–66
  nonzero rational weights" over the 25: census-16 range 24–57,
  e028c-8 range 34–55, rand02 29 and 66 ⇒ overall 24–66 ✓.
- §5 E-028-c: all numbers exact (see (iii)) ✓.  E-028-a/b2 layer
  numbers quoted consistently with the layer outputs (diag outputs
  present; K3 numbers covered by chunk A).
- §7 gates: G-1 (0 ERROR records in 444, asserts in code), G-3
  (run1-output.txt ends "total wall-clock: 157.1 s ... EXIT=0", 0
  ERROR lines; README's "157 s") ✓.
- P-FC-4 note: rand03's L3 rescue forms (43/36, 7/9, −235/108) and
  (5/12, 2/3, −17/36) ARE rand03's L3 subset forms (verified from
  library_forms(rand03)) ✓; the vacuous-by-construction wall-recovery
  honesty note matches the prereg's own calibration note ✓.

### Pre-run corrections — VERIFIED recorded before the run

PREREGISTRATION §1 (which precedes the run per §8) contains:
(a) the W1-general correction inline ("CORRECTION before the run: the
family's W1 = diag(w,1), not the identity — u₁ = w·x₁ + δ; the library
uses the ACTUAL unit forms"), implemented (library_forms uses W1 rows;
family b1 = (δ,0)); (b) the distinct-canonical-line pair exclusion
("self-products and same-line rescalings EXCLUDED — they are
piecewise-quadratic", implemented in build_atoms' distinct-line rule
and dedup_forms).  README §0 additionally lists the one-representative-
per-wall-line rule and the E-FC-b trigger bound (support > 15), both
also present in the prereg (§1, §5) and in the code.  T-28.3 (same-line
products add nothing) is consistent with my unique-factorization
analysis in (i).  All corrections are pre-run, implemented, and
disclosed ✓.

### E-028-b-c duality-direction correction — VERIFIED sound and honestly recorded

The frozen extract_certificates.py docstring preserves the erroneous
C5 verbatim: "C5 Honest scope: the certificates prove
non-representability ON THE SAMPLED POINT SETS only; ... The global
statement ... is CONJECTURE with machine support."  README §5
E-028-b-c records the correction: C5 "had the duality direction
backwards and UNDERCLAIMED — sampled non-membership is conclusive for
global non-membership (restriction argument); T-28.4/T-28.5 are
theorems, not conjectures."  Adjudication from first principles: the
correction is mathematically right.  If f were a global combination of
library atoms on any domain containing the sampled points, the
identity would restrict to the samples; a measure annihilating every
atom on those points but with ∫f dμ = 1 contradicts the restriction.
Hence sampled non-membership IS global non-membership — C5's
"sampling ⇒ only evidence" had the implication direction backwards,
and T-28.4/T-28.5 are correctly stated as theorems.  Preserving the
wrong C5 text verbatim in the frozen script while recording the
correction in the README is exactly the right practice ✓.

### Defect 1 — README §3 P-FC-3: "0 wins ANYWHERE measured" (FLAW, claim-text)

Quote: "P-FC-3 (compute, honest negative): CONFIRMED-NEGATIVE, stronger
than pinned. ops_atom(prereg) vs ops_REGION: 0 wins ANYWHERE measured
(family 12 vs 10; D-class 20 vs 15; D5 4 vs 5 — one 1-op loss;
rand13/28 20 vs 15)."

Contradicted by the stored data, by the README's own §6, and by the
sentence's own parenthesis: D5's ops_atom = 4 < ops_region = 5 (both
models agree; results.json D5: 4 vs 5) — the atom form WINS on D5 by
one op.  §6 states it correctly: "Compute: ops lose to REGION on
415/416 (D5 alone wins by 1 op)."  The true source of §3's headline
is the analysis file's randoms-only line ("P-FC-3 randoms
ops_atom(prereg) vs ops_REGION wins: 0/9"), over-generalized to
"ANYWHERE".  The parenthetical "D5 4 vs 5 — one 1-op loss" is
self-contradictory as written (4 < 5 is a win for the atom form; if
"loss" is meant from REGION's perspective the headline "0 wins" is
false).  Runnable evidence: results.json D5 record (ops_atom 4,
ops_region 5).  This is a claim-text FLAW (one incoherent sentence);
the honest statement appears in §6, so no downstream conclusion is
corrupted.

### Defect 2 — README §8 F-28.6: "compute always loses to REGION" (FLAW, claim-text)

Quote: "F-28.6 (STORAGE, scoped win): where the expansion exists it
beats REGION and NET storage on every net measured; compute always
loses to REGION (P-FC-3 honest negative confirmed)."

Same counterexample: D5 (4 < 5).  "Always loses" is false; §6's own
"415/416" is the correct statement.  (The storage half of F-28.6 is
correct — 416/416 ✓.)

### Nit — README §2 "(held-out-failing)" parenthetical (minor imprecision, not a FLAW)

Quote: "6 stage=full randoms were recorded consistent with unverified
(held-out-failing) solutions."  The six stage=full census-consistent
randoms are {03, 06, 15, 22, 25, 30} ✓, but only 5 of them had
held-out failures at census (the 132 points come from exactly
rand03/06/15/22/30); rand25's solution passed the 1/4 held-out and
its 13 failures surfaced only at the 1/8 dense check.  No number in
the sentence is wrong (6, 132, the guard bug all check out); only the
parenthetical over-generalizes.  Recorded here for completeness.

No other defects found in an adversarial read of README §0–§8 and
PREREGISTRATION §0–§8: architecture numbers, cohort arithmetic
(408+6+30 = 444; 416 = 408+6+2; 25 = 17+8; 17 = 21−4 grid vs
escalated), gate claims, cost-model recitations, the honest-negative
P-FC-3 core, the dedup claims, the prereg's live gating-check record,
and the §8 recovery-condition statements all reproduce.

VERDICT (iv): **PARTIAL** — the overwhelming majority of claim-text
reproduces exactly (list above); two claim-text FLAWs (§3 P-FC-3
"0 wins ANYWHERE"; §8 F-28.6 "compute always loses"), both
data-contradicted by D5 4-vs-5 and both already corrected by the
README's own §6; one nit (the "(held-out-failing)" parenthetical);
pre-run corrections and the E-028-b-c duality correction VERIFIED as
sound and honestly recorded.

--------------------------------------------------------------------
## Summary for adjudication

- The registered empirical core of exp-028 is sound: every quoted
  number I re-derived reproduces from the frozen artifacts; chunk A
  plus this chunk independently confirm the certificate refutations
  and the 416 representable expansions.
- The theory layer needs one repair: T-28.1 is false as stated
  (J_ℓ is piecewise constant; constant across simple crossings;
  steps only at ≥3-wall points).  The corrected calculus (Lemmas A/B
  above) is stronger than the recorded one: it explains the 25/30
  refutation structurally (bent-kink triple points ⇒ step jumps ⇒
  no hinge-product vocabulary of ANY arity can represent them),
  shows pairs are inert in every exact representation (0 pair atoms
  in all 416 supports), and answers part of T-28.6 (dual-pair forms
  cannot complete the vocabulary; for step-jump nets no K suffices
  with any affine forms).
- Two claim-text sentences (P-FC-3 headline; F-28.6 "always loses")
  contradict the stored data via the D5 4-vs-5 case and should be
  edited to match §6's correct "415/416, D5 alone wins".
- E-028-d method: sound and independently confirmed; two scope notes
  (greedy cap guarded by the assert; 83/416 nets rely on the
  hand-pinned constructions for the outer annulus beyond the
  certified box).

Scratch files (audits/scratch-l65b/): coupling.py, coupling-output.txt,
cellwise.py, cellwise-output.txt, claimtext.py, claimtext-output.txt,
claimtext2.py, claimtext2-output.txt.
