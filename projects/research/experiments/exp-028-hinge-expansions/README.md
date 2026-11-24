# exp-028 — Exact hinge-product expansions of ReLU nets (probe FC-P1)

Date: 2026-11-19 (night).  Executor: FIRST-HAND (subagent path down —
9/9 documented session deaths; probes may be executed first-hand per
GOAL.md; two-hands at REGISTRATION remains binding — see §8).
Pre-registration-first: PREREGISTRATION.md precedes the run and
carries the mandatory Dahmen–Micchelli gating check, executed LIVE
before registration.

## §0 What was pre-registered

Scout design FC-P1 (knowledge/frontiers/FC/scout-FC-report-2026-11-19.md
§4): atom library of hinge products (K ≤ 2) over the net's induced
pattern-line forms; exact interpolation solve; universe = 408 ν-family
+ 6 designed + 30 pinned-LCG random rational nets; predictions
P-FC-1..P-FC-5.  The gating check's verdict (verified live, sources
in PREREGISTRATION §0): the spanning lemma is STANDING-ON-ADJACENT,
NOT settled-classical — degree-1 hinge sums cannot escape hyperplane
arrangements (MO q249691, Richman 2017); every CPWL is a linear
combination of max of ≤ n+1 affine forms (Koutschan et al.
2305.16933/2406.02421; Goujon–Campos–Unser 2203.05261 — the max-side
line); products of one-sided powers are the classical spanning
toolkit with CONFIGURATION-DEPENDENCE (Dahmen–Micchelli truncated
powers / Holtz–Ron power ideals / De Concini–Procesi–Vergne D(X)/
DM(X), arXiv:1408.4041).  P-FC-1 was therefore registered as a
genuine empirical question whose failure is a finding.

Corrections made BEFORE the run (recorded in PREREGISTRATION.md):
W1-general L1 forms (the family's W1 = diag(w,1), not I); pairs
restricted to distinct canonical lines (same-line rescalings are
piecewise-quadratic and add nothing to the PWL span — §4 T-28.3);
one representative form per matched wall line; E-FC-b minimization
trigger bound (support > 15).

## §1 Registered method (recap)

Per net: exp-018 reps.build (walls/terms/cells ground truth) → match
wall lines to library forms (L1 unit forms, L2 masked subset-sum
forms |S| ≤ 2, L3 output-fold subset forms; canonical-line matching,
first occurrence L1→L2→L3) → pruned atom list (affine + single hinges
±, pairs ±, distinct lines) → exact Gauss–Jordan RREF on the 289-pt
grid (−4,4,1/2), leftmost pivots, free vars 0 → held-out
zero-tolerance equality vs forward pass AND vs route_eval on
(−4,4,1/4) (1089 pts) → escalation E-FC-a (full-library re-solve) on
inconsistency → E-FC-b support minimization (greedy exact re-solve)
when RREF support > 15.  Cost models in PREREGISTRATION §2 (the
implementation's affine-op term was conditional where the prereg
pinned it unconditional — a deviation caught in analysis; the prereg
model is reported and both are in analyze_fc1.py output).

## §2 Census results (run 1, 444 nets, 157 s, EXIT 0)

FINAL classification (census + E-028-c correction + E-028-d proofs):

| cohort | n | PROVEN representable | PROVEN non-representable (K ≤ 2) | unresolved |
|---|---|---|---|---|
| family (ν-family) | 408 | 408 (cell-wise) | 0 | 0 |
| six (designed) | 6 | 6 (cell-wise) | 0 | 0 |
| randoms (LCG) | 30 | 2 (rand13, rand28; cell-wise) | 25 (all with verified certificates) | 3 (rand01, 04, 25) |
| TOTAL | 444 | 416 | 25 | 3 |

Census-stage detail (before the E-028-c correction): 423 recorded
"consistent" / 21 recorded failures; the analysis layer found 132
held-out failing points INSIDE the consistent cohort (the escalation
guard `if fails_eval and stage == "pruned"` never fires for
stage=full nets) — 6 stage=full randoms were recorded consistent
with unverified (held-out-failing) solutions.  E-028-c classified
all 10 unverified/failure targets terminally; E-028-d turned every
surviving verification into a complete proof.  run1-output.txt and
results.json are preserved VERBATIM (the census statements were
never edited).

Support sizes (representable nets): family 408/408 → support 1
(f = (x₂)₊, one single hinge, coefficient 1); six: D1/D1p/D2/D3/D4 →
support 2 (two singles — D1 ≡ (u₁)₊+(u₂)₊, hand-pinned in the prereg
§3 before the run and confirmed); D5 → support 1 (the constant
atom); rand13/rand28 → support 3 (affine + 2 singles).

Distinct canonical expansions (P-FC-5): family → 1; six → 4
(D1≡D2≡D3 share one; D1p, D4, D5 distinct); core-414 → 5 total
(pin was ≤ 8: PASS).

## §3 Adjudication of P-FC-1 .. P-FC-5

- **P-FC-1 (existence): REFUTED.**  "Exact expansion exists for 100%
  of the universe with K ≤ 2" is FALSE: 25/30 randoms are PROVEN
  non-representable over their full pattern-line library (17 by
  solve inconsistency on the registered grid, 8 by constraint
  generation; every proof certificate-backed and directly
  verified).  The scout's escape clause applies verbatim: "Any
  exact-solve failure refutes the atom definition and is the
  finding."  The refutation is a clean PHASE RESULT: all 414
  collapsed/degenerate nets are representable (support ≤ 2), the
  generic cohort is ≥ 83% non-representable — the additive
  hinge-product representation lives exactly in the degeneracy
  pocket (cross-links F-D's E-FD026-b finding).
- **P-FC-2 (size): SPLIT.**  Family 408/408 support 1 ✓; D-nets
  support 2 with dead rows contributing zero atoms (dead-row check
  0 violations on all 423 census-consistent records) ✓; randoms
  5/9 ≤ 15 at census stage — superseded by the final
  classification (rand13/28 support 3; the rest have no expansion).
  "Generic support ≤ ~15" is only testable on the 2/30 generic
  survivors — no law claimed.
- **P-FC-3 (compute, honest negative): CONFIRMED-NEGATIVE, stronger
  than pinned.**  ops_atom(prereg) vs ops_REGION: 0 wins ANYWHERE
  measured (family 12 vs 10; D-class 20 vs 15; D5 4 vs 5 — one
  1-op loss; rand13/28 20 vs 15).  The registered expectation
  (LOSS on generic nets) holds; the value legs are storage and
  interpretability, as pre-registered.
- **P-FC-4 (interpretability): PASS with an honesty note.**  Exact
  per-point contribution decomposition verified on all nets with
  recorded expansions; wall recovery is VACUOUS BY CONSTRUCTION for
  pruned-stage nets (the library is wall-aligned) — recorded, not
  claimed as a discovery.  rand03's rescue used L3 output-fold
  forms (hand-verified: (43/36,7/9,−235/108) and (5/12,2/3,−17/36)
  are its L3 subset forms) — before E-028-c reclassified rand03 as
  PROVEN non-representable at the constraint-set level.
- **P-FC-5 (dedup): PASS.**  414 → 5 canonical closed forms, no
  routing tables (family: one expansion object for 408 nets).

## §4 Theory layer (first-hand derivations; proof vs conjecture
marked)

**T-28.1 (PROVEN, simple).**  For f CPWL with kink lines ⊆ wall set:
along each wall ℓ, the gradient-jump function J_ℓ is piecewise
AFFINE in the along-line parameter, with kinks exactly at crossings
with other walls (between crossings the adjacent cell pair is
fixed).

**T-28.2 (PROVEN, calculus).**  Atom contributions to J_ℓ: singles
give constants; pairs (ℓ,ℓ') give (ℓ'|_ℓ)₊-type univariate hinge
densities (kink at the crossing; affine if the crossing lies outside
the box); K-products give (K−1)-fold hinge-product densities.  The
four sign variants of a pair are SHARED between its two lines with
one scalar linking constraint (u₁+u₂ = v₁+v₂ = Σc) — the coupled
system's solvability is configuration-dependent, the exact phenomenon
the power-ideal literature predicts.

**T-28.3 (PROVEN).**  Same-line pair products add nothing to the PWL
span (along their line they are multiples of (ℓ₊)²·1_{ℓ>0}; the
quadratic content cannot cancel against PWL atoms unless the total
coefficient vanishes).

**T-28.4 (THEOREM, machine-certified, human-checkable).**  For each
of the 25 listed randoms, f admits NO representation
f = c₀ + a·x + Σ c_α Π_{k≤2} ReLU(s·ℓ(x)) over the net's FULL
pattern-line library (L1∪L2∪L3 forms) on the box or ANY domain
containing the certificate's sample points.  Proof: the restriction
argument (a global expansion would restrict to the samples) plus
the recorded separating measure μ (24–66 nonzero rational weights)
with ∫A dμ = 0 for every atom and ∫f dμ = 1, each verified by
DIRECT evaluation independent of the solver.  Certificates:
certificates.json (rand02, incl. the K=3-wall variant),
e028c-classification.json (8), certificates-census.json (16).

**T-28.5 (THEOREM, same argument).**  K = 3 WALL-form products (plus
full K ≤ 2) do not rescue rand02: the 66-weight measure annihilates
all 525 atoms on the 382-point constraint set.  The candidate
additive-depth law "K = d+1" is REFUTED for wall forms on rand02.
Full-library K = 3: OPEN (untested — compute-bounded honestly).

**T-28.6 (OPEN, sharpened).**  Which atom families DO span?  (a)
full-library K = 3; (b) dual-pair/crossing-point forms in the
Dahmen–Micchelli truncated-power style (lines through wall crossings
with normals dual to wall-normal pairs — NOT net forms; the
classical toolkit suggests these complete the affine-density
vocabulary that T-28.2 shows is short); (c) whether ANY K suffices
with net forms only.  All open; the random cohort (30 pinned-LCG
nets, parameters in results.json) is a ready-made benchmark.

**T-28.7 (THEOREM, E-028-d).**  All 416 representable nets' recorded
expansions equal f on the whole box — proven CELL-WISE (both sides
affine on each wall-arrangement cell; agreement at 3 non-collinear
rational witnesses per closed cell; every support atom asserted to
be a single hinge of a wall-matched form or affine).  No sampling.

## §5 Post-hoc dated layers (each pre-registered in its script
docstring BEFORE its run; outputs verbatim in this directory)

**E-028-a (rand02 characterization — diag_rand02.py,
diag_k3_rand02.py):** D1 machinery sanity PASS (route==net, both
grids, 0 fails); D2 full K≤2 inconsistent on the registered grid
(rank 45); D3 independent (−3,3,1/3) grid inconsistent (rank 31);
D4 K=3 wall triples interpolate 289 pts but fail held-out 41/1089;
constraint generation: iter-3 INCONSISTENT over 382 pts (rank 87).
Reproduced deterministically twice.

**E-028-b (certificates — extract_certificates.py):** rand02
K≤2-full: 29-weight measure, 245 atoms annihilated, ∫f dμ = 1;
rand02 K3wall+K≤2: 66 weights, 525 atoms.  Both directly verified.
E-028-b-c (correction, same session): the pre-registered scope note
C5 had the duality direction backwards and UNDERCLAIMED — sampled
non-membership is conclusive for global non-membership
(restriction argument); T-28.4/T-28.5 are theorems, not conjectures.

**E-028-c (terminal classification — e028c_classify.py):**
constraint generation on the 10 census-unresolved targets: 8 PROVEN
(03, 05, 06, 15, 22, 23, 27, 30 — certificates verified, 34–55
weights), 2 grid-verified at 1/4 (rand01 iter-3/322 pts, rand25
iter-1/289 pts); dense 1/8 re-verification: rand13/28 0 fails;
rand04 20 fails, rand01 35 fails, rand25 13 fails → reclassified
UNRESOLVED (grid-ladder artifacts); core spot checks (every 37th
family net + six): 0 dense fails.

**E-028-d (complete proofs — e028d_cellwise.py):** 408/408 family +
6/6 six + rand13 + rand28 cell-wise PROVEN.  Two implementation
fixes during the layer (strict-inequality witness filter; affine
atom kinds in the precondition assert), both recorded here.

**E-028-b2 (certificate completion — extract_certs_census.py):** 16
further certificates (24–57 weights), all verified.

## §6 Costs and read-outs (representable nets; prereg op model)

| cohort | ops_atom | ops_REGION | ops_NET | bytes_atom | bytes_REGION | bytes_NET |
|---|---|---|---|---|---|---|
| family (408) | 12 | 10 | 31 | 120 | 154 | 320 |
| D1/D1p/D2/D3/D4 | 20 | 15 | 24 | 184 | 300 | 256 |
| D5 | 4 | 5 | 24 | 56 | 57 | 256 |
| rand13, rand28 | 20 | 15 | 24 | 184 | 300 | 256 |

Storage: the expansion beats REGION bytes on 416/416 representable
nets AND beats NET bytes on 416/416 (family 120 < 154 < 320 is the
headline; D5 56 < 57 by 1 B).  Compute: ops lose to REGION on
415/416 (D5 alone wins by 1 op).  Total probe compute (all layers,
single CPU): ≈ 7 minutes (census 157 s + layers); honest accounting,
no parallelism.

## §7 Gates

- G-1 frozen-table regression: PASS (all 414 registered-class asserts
  held; 0 ERROR records in 444).
- G-2 held-out zero-tolerance: PASS for the 416 final-verified nets
  (and superseded by cell-wise proofs); the 132 census-cohort
  failing points were the analysis layer's catch — corrected via
  E-028-c, never silently.
- G-3 transcripts: run1-output.txt, results.json, smoke-output.txt
  + smoke-results.json, all layer outputs, verbatim.

## §8 Honest ledger and finding candidates (ALL CANDIDATE — second
hand λ65 BLOCKED, 9/9 subagent deaths; recovery conditions in
STATE.md)

- F-28.1 (REFUTATION, core): the K ≤ 2 net-form hinge-product atom
  definition is NOT a universal exact representation: 25/30 generic
  nets PROVEN non-representable (certificates), 414/414
  degenerate/collapsed nets PROVEN representable.
- F-28.2 (PHASE LAW candidate): representability ↔ the degeneracy
  pocket (family collapse / dead rows) — mirrors and cross-links
  F-D's E-FD026-b.
- F-28.3 (METHODOLOGY): separating-measure certificates +
  restriction argument turn sampled linear-algebra failures into
  human-checkable global theorems (25 instances recorded).
- F-28.4 (DEPTH): K=3 wall-forms do not rescue (T-28.5); the
  max-side "arity n+1" analogy FAILS on the additive side (with wall
  forms); full-library K=3 and dual-pair forms open (T-28.6).
- F-28.5 (METHODOLOGY, live trap): grid verification of PWL
  identities is refinement-unreliable (rand01/04/25: exact on 1089
  rational points, false at 4225) — thin-cell slivers; complete
  verification requires cell-wise witness checks (E-028-d method).
  This trap generalizes to every grid-checked identity claim in the
  programme (added to the recurring hand-error classes).
- F-28.6 (STORAGE, scoped win): where the expansion exists it beats
  REGION and NET storage on every net measured; compute always loses
  to REGION (P-FC-3 honest negative confirmed).
- F-28.7 (INTERPRETABILITY, scoped): exact per-point decompositions
  verified; reading rules only meaningful in the representable
  regime.
- F-28.8 (DEDUP): 414 nets → 5 canonical expansion objects (no
  routing tables), P-FC-5 PASS.

Next-frontier consequences recorded in FRONTIERS.md (F-C row): the
hinge-product frontier closes as a UNIVERSAL representation and
re-aims at (i) the degeneracy-pocket characterization, (ii) the
spanning-family question T-28.6 (dual-pair forms — the classical
DM toolkit's entry point into net representation), with the
30-net random cohort as the standing benchmark.

---

## ERRATUM E-028-audit (dated 2026-11-20, second-hand λ65 chunk B,
## all catches verified first-hand before this erratum; body above
## preserved verbatim)

1. **T-28.1 is FALSE AS STATED (proof + runnable counterexample on
   rand03/rand02).** The stated affine-density behavior is wrong:
   J is piecewise CONSTANT on every wall, constant across all 15
   simple crossings, and STEPS at all 9 triple points (plus the
   analytic max(0,x,y) step). The pair-atom jump closed form
   |∇ℓ_w|²·(s_o·ℓ_o(p))₊ itself VERIFIED (exact two-sided affine
   fits at all probe points), and the four-variant amplitude
   structure + the linking constraint u₁+u₂ = v₁+v₂ = Σc
   (rank-3 solvability) CONFIRMED. The corrected statement
   replaces T-28.1.
2. **The shortage claim is STRENGTHENED, not weakened:** since no
   hinge-product vocabulary of ANY arity (any forms, incl.
   dual-pair) can match a step profile, the affine-density shortage
   extends from degree-bounded to ARITY-unbounded within the
   vocabulary; all 416 recorded expansions are singles-only,
   consistent with the corrected calculus. (Cross-link: steps
   concentrate at TRIPLE POINTS — the same obstruction geometry
   exp-038 is certifying for dual-pair forms.)
3. **Two claim-text FLAWs (internal contradictions, both against
   §6's own record):** (a) §3 P-FC-3's "0 wins ANYWHERE" is refuted
   by D5 (ops_atom 4 < ops_region 5 — §6 itself records "D5 alone
   wins by 1 op"); (b) §8 F-28.6's "compute always loses to
   REGION" is refuted by the same D5 datum. Corrected wording:
   the compute comparison loses at every scale point except D5,
   where the atom family wins by 1 op.
4. **Witness method VERIFIED** (independent reimplementation, own
   RREF + halfplane clipping, no candidate cap: all 8 stored
   cases PASS, cell counts == |table| exactly). Two scope notes:
   the greedy 40-candidate cap (guarded by the assert) and the
   83/416 nets with certified box M < 4 whose outer-annulus proof
   rests on the hand-pinned |x| = 3.5 constructions (verified
   directly there).
