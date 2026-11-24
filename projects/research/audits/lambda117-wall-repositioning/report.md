# λ117 (unit 133) — H021 FOLLOW-ON #1: derive and admit the wall-repositioning-with-kink-cancellation family (R); re-run the 91-pair orbit-completeness census

**Fired**: 2026-11-21, per `audits/lambda117-wall-repositioning-PROMPT.md`
(orchestrator, afternoon). **Lane**: H021 follow-on worker #1 under the §28
two-hands regime — results PROVISIONAL until the orchestrator adjudicates
with first-hand re-verification. This is a RESTART of a prior session that
exited silently before committing anything (recorded honestly per the
mandate); the skeleton below is the first artifact of this lane.

All arithmetic EXACT (`fractions.Fraction`); no floats in any verdict path.
Read-only on the repo EXCEPT this directory. Frozen artifacts read-only.
`probe_l92.py` and `l78-fg-p1-verify2.py` are NEVER imported (stateful
module-level execution); required functions are COPIED VERBATIM with dated
provenance notes. SINGLE-CALL rule for pinned stream builders honored
(`build_params()` consumes a module-global LCG — called ONCE per process,
the result indexed). UNTOUCHABLE, honored: `experiments/exp-042-h008-pocket-tilt`
(in flight), the λ115 lane, the λ116 lane. Minutes-scale compute MAX.

---

## 1. POSITIONING (binding, per the λ113 repositioning layer — read in full before this skeleton)

The MECHANISM is ANTICIPATED: **BBM — Bona-Pellissier–Bachoc–Malgouyres,
"Parameter identifiability of a deep feedforward ReLU neural network"
(arXiv:2112.12982v2 §4.3.2 Example 11; Mach Learn 112:4431–4493, 2023,
doi:10.1007/s10994-023-06355-4)** exhibit the width-1 upstream-wall-slides /
downstream-bias-compensates family (their Eq. (12): f = σ(x−1) for every
a > 0 with the wall at x = −a sliding and b¹ = −1−a compensating; their
gloss: "we do not 'observe' the non differentiability induced by the first
hidden neuron"). The function-side geometry is Kahlert–Chua's (ERL M89/32:
Jacobian jumps "cancelled or enhanced"; "invisible" pre-boundaries). The
λ113 §29 re-audit landed BAR-ANTICIPATED and the orchestrator ACCEPTED with
the binding retitle: this lane's claim is the **FIRST CONSTRUCTIVE,
COMPUTABLE ATLAS TREATMENT** — the exact admission conditions as an atlas
move (when does a wall-repositioning edit preserve f on the box — necessary
AND sufficient at [2,2,2,1] within the declared family), the box-scoped
variants, and the upgraded census. **BBM Ex 11 is CREDITED at every mention;
no mechanism-level novelty claim is made anywhere in this lane.** If the
derivation produces a NEW claim (e.g. an atlas-completeness statement at
[2,2,2,1] on this cohort), it is recorded with a FRESH §29 debt flag (not
claimed as novel).

## 2. Prompt anchor / garble check (the λ100/λ101 lesson)

Every name, path, and claim in the prompt was checked against the repo
first-hand in this lane's context BEFORE this skeleton was written:

- `audits/lambda109-gauge-orbit-atlas/report.md` — read IN FULL (748 lines,
  incl. the ORCHESTRATOR ADJUDICATION): the census machinery (§5), the
  declared inventory (§4 + L-A: A1–A12, B1, B2), the verification protocol
  (E1/E2/E3/E4 + the L-B per-tier grid correction), the frozen bars and the
  BAR-PARTIAL verdict, the 14 witnesses / 7 degenerate / 39 scope-artifacts
  split, the strict-54 CATCH-λ78, and the SINGLE-CALL process lesson
  (adjudication item 4) all match the prompt verbatim.
- `audits/lambda109-gauge-orbit-atlas/atlas_census.py` — read in full (the
  machinery to be copied with dated provenance); `results.json` holds the
  per-pair records incl. the witness-class verdicts (loaded read-only by
  the re-run, never recomputed differently).
- `audits/lambda113-witness-class-reaudit/report.md` — read IN FULL: the
  BAR-ANTICIPATED verdict, the BBM Ex-11 locator (§4.3.2, Eqs. (11)–(12),
  text l.956–1055), the pair-74 family pin ({(0,1,β), b2[0] = −2β : β ≥ 0}
  all computing max(0,2y) globally; the β < 0 break), and the ACCEPT
  adjudication with the binding retitle — the positioning layer of this
  lane.
- `audits/lambda117-wall-repositioning-PROMPT.md` — the task spec, read in
  full; the object definition (R(β) at [2,2,2,1], the BBM pattern
  "b₁′ = b₁ + β·(scale), the downstream bias b₂ absorbing the shift"), the
  three derivation targets, the census re-run bars, and all constraints
  verified consistent with the λ109/λ113 records.
- GOAL.md — read (binding; §28 PROVISIONAL regime, §29 novelty mandate,
  orchestrator discipline).
- Dating: env date 2026-11-21; the prompt is dated 2026-11-21 afternoon —
  consistent. All layers below dated 2026-11-21.

No garbled names found.

## 3. The object (frozen definition; λ109 conventions)

Net at [2,2,2,1]: parameters (W1, b1, W2, b2, outw), all Fractions;
σ(u) = max(0, u); h_k(x) = σ(W1[k]·x + b1[k]) (L1, k ∈ {0,1});
g_j(x) = σ(W2[j]·h(x) + b2[j]) (L2, j ∈ {0,1});
f(x) = outw[0]·g_0(x) + outw[1]·g_1(x); output bias fixed 0 (the λ109 §3
convention, machine-confirmed there against `rp.forward`).

**The move family R(i, β)** (the BBM Ex-11 pattern at [2,2,2,1]): for an
L1 unit i with row a := W1[i] ≠ (0,0) and a rational β:

- b1[i] → b1[i] + β  (the kink wall L_i = {x : z(x) = 0}, z(x) := a·x +
  b1[i], slides by β along its own normal; the row DIRECTION is fixed),
- b2[j] → b2[j] − W2[j][i]·β for BOTH j ∈ {0,1}  (the downstream biases
  absorb the shift with exactly the reader coefficients — the BBM
  compensation form).

Nothing else changes. The compensation amount is FORCED (not a choice)
whenever the declared box meets {z ≥ 0} and a live unit reads i: on
{z ≥ 0} the repositioned net's L2 pre-activations equal the old ones iff
b2[j] shifts by exactly −W2[j][i]·β (§5, identity (I)). Within this family
the derivation question is: for which downstream configurations (W2, b2,
outw) does R(i, β) preserve f on the declared box?

Reader notation (pre-move net N): **c_j := W2[j][i]** (unit j's reader
coefficient on unit i); **s_j(x) := W2[j][1−i]·h_{1−i}(x) + b2[j]** (unit
j's pre-activation with unit i's contribution removed); **live reader** :=
outw[j] ≠ 0 AND c_j ≠ 0. **Sliver** S_β := {x : −β < z(x) < 0}; **far
side** F_β := {x : z(x) ≤ −β} (for β ≥ 0; S_β ∪ F_β = {z < 0}).

## 4. The derivation plan (three-region decomposition; recorded before any machine search)

Fix the box B = [−M, M]² (M = 2, 4, or the certified-box scalar per the
λ109 tier conventions) and β ≥ 0. Decompose B by z:

- **R+ = {z ≥ 0} ∩ B** (old active side): h_i = z, h_i^{new} = z + β ≥ β ≥ 0.
  New pre-activation of unit j: c_j(z + β) + s_j − c_jβ = c_j·z + s_j =
  the old one. **(I): pointwise equality on R+, unconditionally** — no
  constraint originates from the old active side; this identity is what
  forces the compensation amount.
- **Sliver S_β ∩ B** (between the walls, nonempty in B iff β > 0 and the
  old wall cuts B's interior in the shrinking direction): h_i = 0,
  h_i^{new} = z + β, so σ(z+β) − β = z there; old pre-act = s_j, new
  pre-act = s_j + c_j·z with z ∈ (−β, 0).
- **Far side F_β ∩ B**: h_i = h_i^{new} = 0; old pre-act = s_j, new
  pre-act = s_j − c_j·β (constant shift).

So the only possible f-divergence lives in {z ≤ 0} ∩ B, where the new-minus-
old pre-activation of unit j is c_j·(σ(z(x)+β) − β) ∈ [−c_jβ, 0]·sgn(c_j).
On the sliver this equals c_j·z(x); on the far side −c_j·β.

**Sufficiency (unconditional):** if for every live reader j BOTH
s_j(x) ≤ 0 AND s_j(x) + c_j·(σ(z(x)+β) − β) ≤ 0 hold on {z ≤ 0} ∩ B, then
old and new pre-acts are both ≤ 0 there, so g_j^{old} = g_j^{new} = 0 for
every live reader, and f is preserved on B (non-live and zero-coefficient
readers are unaffected — c_j = 0 readers do not read unit i and their b2
does not move; outw[j] = 0 readers do not enter f).

**Necessity (the trichotomy; conditional on no cross-reader cancellation —
see (D)):** at any x ∈ B with z(x) < 0 and β > 0 and c_j ≠ 0, the
perturbation t(x) := σ(z(x)+β) − β is nonzero (= z(x) on the sliver, −β on
the far side), and σ(s_j) = σ(s_j + c_j t) forces BOTH arguments ≤ 0:
(i) both ≤ 0 → equal (both σ = 0); (ii) s_j > 0 → σ(s_j + c_j t) = s_j
forces c_j t = 0, impossible since c_j ≠ 0, t ≠ 0 (if s_j + c_j t < 0 the
mismatch is immediate); (iii) s_j ≤ 0 < s_j + c_j t → 0 < σ(s_j + c_j t):
mismatch. So a per-reader violation at an interior point x produces a
CONSTRUCTIVE f-mismatch point via reader j — unless another live reader's
delta cancels it at x (caveat (D)). Boundary (z = 0) violations propagate
to nearby interior points by continuity; measure-zero exceptions are
f-irrelevant (f PWL).

## 5. THE ADMISSION-CONDITION CONJECTURE (frozen; stated IN FULL before any machine search)

**CONJECTURE C-R (the R-family admission condition at [2,2,2,1], box
B = [−M, M]²).** *Let N = (W1, b1, W2, b2, outw), let i ∈ {0,1} with
W1[i] ≠ (0,0), z(x) := W1[i]·x + b1[i], and let β ≥ 0 be rational. The
move R(i, β) (§3) preserves f on the closed box B — i.e. f(N′)(x) = f(N)(x)
for ALL x ∈ B — **if and only if** for every LIVE reader j (outw[j] ≠ 0,
c_j = W2[j][i] ≠ 0) and every x ∈ B with z(x) ≤ 0:*

**(1) s_j(x) = W2[j][1−i]·h_{1−i}(x) + b2[j] ≤ 0, and**
**(2) s_j(x) + c_j·(σ(z(x) + β) − β) ≤ 0.**

*On {z ≤ 0}, σ(z(x)+β) − β equals z(x) on the sliver S_β and −β on the far
side F_β, so (2) reads: s_j + c_j·z ≤ 0 on S_β ∩ B and s_j − c_j·β ≤ 0 on
F_β ∩ B. Conditions (1)–(2) are decidable EXACTLY by finite vertex
enumeration: s_j is PWL with kinks only on the (1−i)-unit's wall; the
function in (2) is PWL with kinks on that wall and the z = −β line; their
maxima over the polyhedral region {z ≤ 0} ∩ B are attained at vertices of
the arrangement {z = 0, z = −β, (1−i)-wall} ∩ box (box corners, wall∩wall,
wall∩box-edge points, filtered to z ≤ 0) — fresh-point exact evaluation,
no floats.*

**Structural parts of the conjecture (each machine-verified in §6):**

- **(S0) Unconditional R+ identity (I):** on {z ≥ 0} the two nets agree
  pointwise for every (W2, b2, outw) — the compensation algebra. In
  particular, if {z ≤ 0} ∩ B = ∅ (const-box-active unit, or box strictly
  inside the positive side), R(i, β) is admitted on B with NO conditions
  (vacuous), for every β ≥ 0.
- **(S1) Sign structure / β-monotonicity:** for a live reader with
  c_j > 0, the perturbation c_j(σ(z+β) − β) ∈ [−c_jβ, 0] is ≤ 0, so (2)
  is IMPLIED by (1): for such readers the admission condition is
  β-INDEPENDENT — if it holds, it holds for the ENTIRE ray β ∈ [0, ∞)
  simultaneously (the BBM family structure; the continuous-β handling per
  the λ104 M1–M4 lesson: the atlas move is the FAMILY membership test C-R,
  never a finite β enumeration). For c_j < 0 readers the binding constraint
  is (2) at the sliver/far boundary (s_j − c_jβ ≤ 0 and s_j + c_j·z ≤ 0),
  which can bound the admissible β-interval from above.
- **(S2) One-sidedness / involution:** R(i, β) ∘ R(i, −β) = id on
  parameter space, and R(i, −δ) is admitted at a net N **iff** R(i, +δ) is
  admitted at N·R(i, −δ). Hence the atlas declares ONE direction's
  condition (C-R for β ≥ 0) and decides the other direction by evaluating
  C-R at the moved net. The BBM one-sidedness phenomenon (their a > 0) is
  the anchor case: at a net whose repositioned wall sits exactly at the
  downstream composed kink (the sliver-empty position, e.g. s_j ≡ 0 with
  c_j > 0 readers), exactly ONE ray of β is admitted; the C-R conditions
  are how the atlas handles the continuous family without enumerating it.
- **(S3) Box-scope:** C-R with B = ℝ² is strictly stronger than C-R with
  B = [−2,2]². Repositionings that preserve f ONLY on the box (not
  globally) are exactly the C-R instances admitted at a small M and
  rejected at a larger M — e.g. const-box-active slides with {z ≤ 0} ∩ B
  empty but {z ≤ 0} ∩ [−4,4]² ≠ ∅ and s_j > 0 there (the synthetic case
  T3 of §6 exhibits one). These are the λ109 on-box-only witnesses'
  instrument: the box-scoped admission condition is the new atlas-level
  object (BBM's instance is global; the box-scoped-only variant with
  CROSSING walls is the constructive addition, credited to BBM for the
  mechanism).
- **(D) The decoupling caveat (recorded honestly at freeze):** C-R demands
  EACH live reader's g_j match. The weakest true necessary-and-sufficient
  condition is the SUM form: Σ_j outw[j]·[σ(s_j + c_j(σ(z+β) − β)) −
  σ(s_j)] = 0 on B ∩ {z ≤ 0} (trivially equivalent to f-preservation).
  C-R ⇒ sum form; the converse (NO cross-reader cancellation) is
  CONJECTURED for this architecture/cohort and checked by a preregistered
  bounded machine scan (§6): any counterexample (sum-equality on B with a
  C-R violation at an interior point) is recorded honestly, never
  silenced. **The census runs under C-R (decoupled) as frozen here**; a
  residue verdict therefore carries the explicit caveat that
  sum-cancelling R-moves (if any exist) are outside the declared admission
  — the exact wording is preregistered in §9's verdict logic.

If the machine verification falsifies any part of C-R, the conjecture is
corrected in a DATED LAYER with the falsifying instance recorded verbatim
(the bars of §9 are re-read exactly as frozen regardless).

## 6. Machine-verification plan for the derivation (frozen; positive control included)

1. **Sufficiency battery:** every (net, unit, β) instance with C-R
   admitted must show f-equality on the declared box — verified by E1
   (this lane's own exact evaluator, grids over the box) and, on the
   synthetic battery + a declared sample of the stream battery, E2 (the
   machinery `rp.forward` grids) and E3 (the exact arrangement-vertex
   decision on [−2,2]²): 0 disagreements allowed, any disagreement = loud
   FAIL.
2. **Necessity battery:** every instance with a C-R violation at an
   interior point (z < 0) must exhibit a constructive f-mismatch point
   (the violating vertex, or a small exact perturbation of a boundary
   violator, bounded rational steps 1/2^k, k ≤ 10; fallback: box grid
   scan). Instances where the per-reader mismatch does NOT propagate to f
   (cross-reader cancellation) are the (D) check: decided exactly by the
   E3 arrangement decision on the (before, after) pair — if f-equality
   on the box HOLDS despite the C-R violation, a decoupling
   counterexample is recorded (never silenced).
3. **Stream battery (bounded scope, declared):** frozen-sub nets n ∈
   [1, 2000] (from the SINGLE `build_params()` call), each unit i, β ∈
   {±1, ±2, ±1/2} (6 values; β < 0 decided via the involution (S2)), boxes
   M ∈ {2, 4}. Corroboration grid 9×9 per admitted instance (the exact
   vertex decisions carry the decision-theoretic weight; the full
   two-engine protocol applies to census chains). **Declared fallback
   (never silent truncation):** if the pilot projects > 4 minutes for the
   stream battery, the scope drops to n ∈ [1, 500] and is recorded as
   such in the dated layer.
4. **Synthetic battery (declared cases):**
   - **T1 (pair 74 / the λ113 [E0] family):** the BBM-mechanism family in
     [2,2,2,1]: N_β := W1 = [[0,1],[1,0]], b1 = [β, −5], W2 = [[0,2],[0,0]],
     b2 = [−2β, 0], outw = [1,0] — computes max(0, 2y) for every β ≥ 0
     (λ113's [E0] computation, re-verified here). C-R must admit R(unit 0,
     β) from N_0 for β ∈ {1, 2, 10, 1/2} at M ∈ {2, 4, 16}, and REJECT
     β = −1 from N_0 with the exhibited mismatch (expect the violating
     point (0, 0): f_old = 0, f_new = 2). The real frozen pair-74 nets
     (#380 → #532) are bridged as part of the census (§8).
   - **T2 (BBM Ex-11 VERBATIM positive control):** BBM's own
     architecture is a width-1 chain (1→1→1→1, THREE σ layers including a
     σ output) and is NOT exactly encodable in the [2,2,2,1]-linear-output
     convention — this encoding gap is recorded honestly. The control is
     therefore TWO-LEGGED: (a) a verbatim reproduction with an independent
     exact width-1-chain evaluator: for a ∈ {1/10, 1/2, 1, 2, 10}:
     f_a(x) := σ(σ(σ(x + 0)·1 + (−1−a))·1 + a) must equal σ(x−1) on an
     exact grid over [−8, 8] (step 1/4) — BBM Eq. (12) — and for
     a ∈ {−1/2, −1} a concrete mismatch point must be exhibited (their
     one-sidedness a > 0 reproduced); (b) the [2,2,2,1] analog family T1
     (the λ113-verified same-mechanism instance) run through THIS lane's
     R-machinery (`r_move` + C-R admission) — the machinery-side positive
     control.
   - **T3 (box-scope, (S3)):** N := W1 = [[0,1],[1,0]], b1 = [3, −5],
     W2 = [[0,2],[0,0]], b2 = [1, 0], outw = [1, 0]. R(unit 0, β = 10)
     must be ADMITTED at M = 2 ({z ≤ 0} ∩ box = ∅: vacuous; f-equality on
     [−2,2]² verified: both 2y+7 on the box) and REJECTED at M = 4 and
     globally, with the off-box mismatch exhibited (expect (0, −4):
     f_old = 1, f_new = 0). This is the box-scoped-only instrument case.
   - **T4 (s_j ≡ 0 boundary):** the pair-74 bridge itself (frozen #380:
     R(unit 1, β = 1) with s_0 ≡ 0): boundary-of-condition instances (the
     ≤ 0 equalities tight) must still verify f-equality exactly.

## 7. The atlas admission declaration (frozen)

The **extended atlas** := the λ109 declared inventory (global A1–A12;
box-scoped B1/B2 at the tier box; the λ109 tier conventions Atlas-C /
Atlas-4 / Atlas-2 unchanged) **PLUS the R-family**: the move R(i, β)
(β ∈ ℚ) is an admitted atlas move at tier t on net N iff C-R (§5) holds
for β ≥ 0 (evaluated at the tier box: M = certified_M(N) at Atlas-C, the
λ109 "admission box of the pre-move net" convention; M = 4 / 2 at the
fixed tiers), and for β < 0 iff C-R holds for −β at N·R(i, β) (involution
(S2)). Consequences recorded at freeze:

- The λ109 §5 invariance lemma (active-row multiset obstruction) is
  INTENTIONALLY broken by R (R can reposition a box-CROSSING wall of a
  live unit) — that is the family's purpose; canon_tier remains the
  canonical form of the OLD inventory (R-moves are not canon-absorbing),
  and the census connectivity test becomes: canon-equal OR R-bridge
  found (within the frozen bridge scope below). Non-connectivity
  verdicts are therefore stated as "not connected within the declared
  extended inventory + bridge scope" — never as absolute non-membership
  (the λ104 continuous-family caution, unchanged).
- **Bridge scope (frozen):** per pair and tier, R-bridge search over
  source states {raw net, canon_tier(net)} of each side; candidate β's =
  WALL-MATCHING only: slide source unit i's wall LINE onto the wall line
  of a unit of the other side's states {raw, canon} (any nonzero
  proportionality μ of the row 3-vectors' direction parts; β =
  b_target/μ − b_source, exact; β = 0 skipped), plus at depth 2 the other
  side's depth-1 bridged canonical states' walls; depth ≤ 2 R-moves per
  side; meet = equality of canonical forms (or raw params) across the
  two sides' reached states. Caps (loud, never silent): ≤ 200 admission
  checks, ≤ 60 canon calls, ≤ 12 explored states per level per
  (pair, tier, side); early exit on first verified meet.
- **Chain verification (the λ109 standard, binding):** every step of
  every claimed chain verified by ≥ 2 independent exact engines — E1
  (own evaluator, grids over the step's admission box), E2 (machinery
  `rp.forward` grids), E3 (exact arrangement-vertex f-equality decision
  on [−2,2]², every step, every tier) — 0 disagreements allowed.
  R-steps ADDITIONALLY carry their C-R admission certificate (unit, β,
  the per-live-reader max-values), machine-RE-CHECKED from the serialized
  before-params (fresh-point exact evaluation within the declared box);
  inverse-R steps are certified via the involution. Any failed step =
  loud FAIL, the pair is not counted as connected.
- The 91-pair ground truth is loaded from the frozen hunt JSON exactly as
  λ109's `load_pairs()` (copied verbatim; never recomputed differently);
  the strict-54 / witness-14 / degenerate-7 cohort memberships are taken
  from λ109's frozen `results.json` (read-only) and cross-checked against
  this run's recomputed flags (fk recompute identical to λ109's
  convention); any mismatch = loud FAIL.

## 8. The census re-run design (frozen)

Copy the λ109 `atlas_census.py` machinery into this directory with dated
provenance notes (stream builders verbatim from l78-fg-p1-verify2.py via
λ109's copies; engines E1–E4; canon; BFS; load_pairs; the integrity
gates: 10,000-par_key stream fidelity, engine cross-check, canon battery,
frozen-endpoint build_params cross-check — all re-run). Then, per pair and
tier: the λ109 decision (canon equality → chain verify; else bounded BFS);
if unconnected, the §7 R-bridge search; classification per the λ109 frozen
logic with the extended connection relation; per-pair records incl. the
bridge structure (unit, β, meet type, certificates), the old-vs-new status
change, and the full machine-checkable chain in `results.json`. Summary:
the strict-54 count at Atlas-C, the witness kill count, the residue list
with exact structure (parameter-block diff + active-row geometry + which
C-R clause blocks each surviving gap), the move-type census, chain
lengths, hardest chain.

## 9. PRE-REGISTERED BOTH-WAY BARS (FROZEN AT THIS COMMIT — declared before ANY run; both falsifiable; read exactly as frozen, never re-worded)

- **BAR-CONNECT-54 (fires iff):** ≥ 12 of the 54 strict (fk-differs)
  pairs are CONNECTED at the certified-box tier (Atlas-C) under the
  extended atlas, every claimed chain step two-engine-verified (0
  disagreements) → the constructive program substantially closes the
  strict cohort's completeness gap at the strict tier. **Falsified iff
  the count is < 12.** [Threshold rationale, recorded at freeze: the
  λ109 baseline is 4/54; the 9 strict witnesses carry exactly the
  wall-repositioning obstruction this family targets; 12 = 4 + 8 demands
  the R-family kill ≥ 8 of those 9 at the strict tier — "substantially
  closes" quantified before the run.]
- **BAR-WITNESS-KILL (fires iff):** ≥ 12 of the 14 λ109 witnesses are
  connected under the extended atlas at ≥ 1 declared tier, each
  connection's verified chain containing ≥ 1 machine-certified R-move
  (C-R certificate re-checked) → the witness class is DISCHARGED into
  the atlas (the honest completion of the λ109 story). **Falsified iff
  the count is < 12.** [Rationale: 12/14 ≈ 86% = "the class" rather than
  incidental cases; the residue witnesses, if any, are themselves the
  finding.]
- **BAR-RESIDUE (fires iff):** ≥ 1 of the 21 λ109-unconnected pairs
  (14 witnesses + 7 degenerate) remains unconnected at ALL THREE declared
  tiers under the extended atlas within the frozen bridge scope → the
  residue NAMES the next missing family; its structure is recorded
  exactly (per-pair: which parameter blocks differ post-canon, the
  active-row geometry, which C-R clause blocks the natural bridge, and —
  for every residue verdict — the explicit (D) caveat that sum-cancelling
  R-moves are outside the declared decoupled admission). **Falsified iff
  the residue is 0** — recorded as the stronger outcome (the extended
  atlas exhausts the cohort within scope); the bar as declared then fails
  and the failure is reported as such.
- **Verdict logic (pre-committed):** all three bars are read
  independently at the frozen thresholds; the report states each
  fired/falsified with the exact counts; the headline is the conjunction
  read in the order WITNESS-KILL (the mechanism discharge), CONNECT-54
  (the strict-tier completeness), RESIDUE (the program continuation).
  No retro-fitting: any post-freeze correction enters as a DATED LAYER;
  the bars are re-read exactly as frozen, never re-worded.

## 10. VERDICT: **PENDING** (to be read against the frozen bars after the run; no result is assumed)

## 11. Deliverables layout

- `report.md` — this file; dated layers appended per stage.
- `rewall_census.py` — the implementation (copied-verbatim λ109 machinery
  with dated provenance notes + the R-family block + the bridge search +
  the batteries + the BBM positive control). `probe_l92.py` and
  `l78-fg-p1-verify2.py` NEVER imported; `build_params()` called ONCE.
- `run-output.txt` — full stdout of the run.
- `results.json` — machine-readable records (per-pair extended verdicts,
  bridges with certificates, chains, battery records, bar readings).

Status: SKELETON PHASE — conjecture and bars frozen at this commit; the
derivation verification, admission, census re-run, and verdict follow as
dated layers.

**PROVISIONAL per §28 — the orchestrator adjudicates.**

---

## DATED LAYER 2026-11-21 (pre-run) — L-A: the BBM Ex-11 instance is EXACTLY ENCODABLE in [2,2,2,1]; the skeleton's preregistered "encoding gap" retracted (first-hand source verification)

Recorded BEFORE any machine search, per the skeleton's own correction
mechanism (§5: post-freeze corrections enter as dated layers; the §9 bars
are re-read exactly as frozen — none of them references the encoding).

The skeleton's §6-T2 preregistered an encoding gap: it read BBM's
1→1→1→1 chain as having a σ OUTPUT ("not exactly encodable in the
[2,2,2,1]-linear-output convention"). This lane's first-hand fetch of the
primary source (arXiv:2112.12982v2 full HTML, fetched this session) shows
that reading was a LAYERING-CONVENTION misreading:

- BBM index the layers in REVERSE (their §1, footnote 1, and §3.1 verbatim:
  "we index the layers from K (input) to 0 (output). The input layer is not
  counted"; their Eq. (1): h_k(x) = σ(M^k x + b^k) **if k ≠ 0**, and
  M^k x + b^k **if k = 0** — the OUTPUT layer (k=0) is LINEAR).
- Example 11 verbatim (l.883–982): architecture K=3, n₃=n₂=n₁=n₀=1 — TWO
  hidden layers, one neuron per layer. Parameters: **M²=1, b²_a = a**
  (the FIRST hidden layer — closest to the input — h_{2,a}(x) = σ(x+a),
  wall at x = −a, SLIDES with a); **M¹=1, b¹_a = −1−a** (the SECOND hidden
  layer — the downstream bias that COMPENSATES); **M⁰=1, b⁰_a = 0** (the
  LINEAR output). Their Eq. (12): f_{M,b_a}(x) = σ(x−1) for all a > 0,
  with the two-case derivation (x < −a: f = σ(b¹_a) = 0; x ≥ −a: f =
  σ(x+a−1−a) = σ(x−1)); their gloss verbatim: "The lack of identifiability
  comes here from the fact that we do not 'observe' the non differentiability
  induced by the first hidden neuron, because V²(D)=0 for D containing 0."

**Consequence:** the BBM Ex-11 chain (σ → σ → linear output) is EXACTLY
ENCODABLE as a [2,2,2,1] net under the λ109 conventions: L1 unit 0 = the
sliding unit (row (1,0), b1[0] = a); L2 unit 0 = the compensating reader
(W2[0] = (1,0), b2[0] = −1−a); outw = (1,0); output bias 0; padding units
dead. The positive control T2 is therefore STRONGER than preregistered:
leg (b) runs BBM's own parameterization through the actual machinery
(r_move + C-R admission + two-engine f-equality), not merely through a
same-mechanism analog; leg (a) (the verbatim 1-dim reproduction with an
independent exact evaluator) is unchanged. The one-sidedness datum is
sharpened correspondingly: the machinery must admit the whole ray a > 0
(indeed the boundary is a > −1: at a = −1 the sliver collapses; for
a < −1 the moved net's reader bias −1−a > 0 violates the far-side
condition), and reject a < −1 with an exhibited mismatch point — BBM's
"a > 0" is their exhibited ray inside the true boundary.

## DATED LAYER 2026-11-21 (pre-run) — L-B: C-R* — the closure-domain exactness refinement (tangent-wall strata); recorded with the falsifying instance verbatim

Recorded BEFORE any machine search, per the skeleton's own correction
mechanism. **The frozen §5 C-R statement is correct in its sufficiency
direction and incorrect in its necessity direction on a degenerate stratum;
this layer states and freezes the corrected exact form C-R*, which the
census uses as the admission condition. The §9 bars are re-read exactly as
frozen — none of them references the necessity domain.**

**The gap.** The frozen C-R states conditions (1)–(2) on the CLOSED region
{z ≤ 0} ∩ B. But at any x with z(x) = 0 the two nets agree UNCONDITIONALLY:
t(x) = σ(z+β) − β = σ(β) − β = 0 for β ≥ 0, so the new pre-activation of
every reader equals the old one there. A z = 0 check point can therefore
matter only by CONTINUITY — a violation at it propagates to nearby
{z < 0} points iff the point lies in closure({z < 0} ∩ B). On TANGENT-wall
strata — the wall touches the box without crossing, i.e. {z < 0} ∩ B = ∅
while {z ≤ 0} ∩ B ≠ ∅ (e.g. row (1,0), b1 = 2 on [−2,2]²: the wall IS the
box edge x = −2) — the closed-domain C-R OVER-REJECTS: the move preserves
f on B unconditionally (the case-1 algebra covers all of B) yet C-R
rejects when s_j > 0 on the tangent edge.

**The falsifying instance (constructed by hand, exact Fractions, to be
machine-verified in the run):** N := W1 = [[1,0],[0,0]], b1 = [2,0], W2 =
[[1,0],[0,0]], b2 = [1,0], outw = [1,0]; box B = [−2,2]²; move R(unit 0,
β = 1) (b1[0] → 3, b2[0] → 0). Then {z < 0} ∩ B = {x < −2} ∩ B = ∅ (the
wall x = −2 is tangent to the box), yet the closed-domain C-R check set
contains the tangent edge's arrangement vertices (z = 0 there) where
s_0 = b2[0] = 1 > 0 → C-R REJECTS. But f is preserved on B: f_old =
σ(σ(x+2)+1) = x+3 on the box; f_new = σ(σ(x+3)+0) = x+3 on the box (both
reduce to x+3 for x ≥ −2; they differ only at x < −3, off-box). **Necessity
of the frozen C-R statement therefore FAILS on tangent strata.**

**The corrected exact form (frozen; the census's admission condition):**
**C-R*** — R(i, β), β ≥ 0, preserves f on B iff for every LIVE reader j
(outw[j] ≠ 0, c_j ≠ 0) and every x ∈ **closure({z < 0} ∩ B)**:

**(1) s_j(x) ≤ 0 and (2) s_j(x) + c_j·(σ(z(x)+β) − β) ≤ 0.**

Equivalently (by continuity of s_j and of the function in (2)): (1)–(2)
hold at every x ∈ B with z(x) < 0. EXACT decidability, unchanged in cost:
the check set = the arrangement vertices {z=0, z=−β, (1−i)-wall} ∩ box lying
in B with z < 0, PLUS the z = 0 vertices at which the negative side ENTERS
the box (exact tangent-cone test: min of a·u over the box's tangent cone at
the vertex is −∞ — a five-line exact case analysis over the 9 cone types);
that set is precisely the vertex set of closure({z < 0} ∩ B) (every z < 0
vertex lies in the closure; a z = 0 vertex lies in it iff the tangent-cone
test passes; the maxima of the PWL functions (1)–(2) over the closure are
attained there).

- **Sufficiency of C-R*: unconditional** (both-zero on {z<0} by the pointwise
  trichotomy; equality on {z ≥ 0} by the algebra (I)) — hence every
  connection claimed under it remains fully f-preserving on the declared
  box.
- **Necessity of C-R*: modulo the unchanged (D) cross-reader caveat** — at
  every x ∈ B with z(x) < 0 and β > 0, the perturbation t(x) ≠ 0 and the
  trichotomy forces both-zero (violation ⇒ a per-reader g_j mismatch at x,
  constructively).
- C-R (closed domain) = C-R* whenever every z = 0 boundary point of
  {z ≤ 0} ∩ B lies in closure({z < 0} ∩ B) — the generic cases (wall
  properly crossing the box, or missing it entirely); the divergence is
  exactly the tangent strata. The census admits under **C-R*** (the exact
  form; a strictly larger VALID admission set — it can only find more
  true f-preserving moves, never fewer). All battery expectations of §6
  are unchanged on the declared synthetic cases (their walls cross the
  box or miss it; T3's M = 4 rejection is a crossing-wall rejection and
  stands verbatim).

## DATED LAYER 2026-11-21 (pre-run) — L-C: two battery TRANSCRIPTION corrections found by first-hand cross-checking BEFORE the run (T1/T3 reader columns; T2 leg-(a) formula); bars untouched

Recorded before any machine search, per the correction mechanism (the
batteries of §6 are frozen DECLARATIONS; the §9 bars reference only the
census counts and are re-read exactly as frozen).

**1. T1/T3 — the reader columns were transposed.** The skeleton's §6-T1
and §6-T3 wrote W2 = [[0,2],[0,0]] against W1 = [[0,1],[1,0]] — the
reader reading unit 1, the x-wall unit (dead on every declared box).
Under that reading the written families are internally inconsistent
with their own frozen expectations: T1's written N_β computes
σ(2σ(x−5)−2β) — β-dependent, a function of x — NOT max(0,2y), and is
not the R-orbit of N_0 (c_0 = W2[0][0] = 0: R(unit 0, β) would move no
b2 at all); T3's written net computes σ(2σ(x−5)+1) = 1 on the boxes,
not 2y+7. First-hand cross-check against the λ113 [E0] pin (read at
its locator this session, l.162–181): in net380 the f-live reader reads
the y-wall unit h₂ with coefficient 2 (its W2 row (0,2) stands against
W1 rows (1,−2),(0,1) — the y-wall unit is unit 1 THERE); re-indexing
the moving unit to unit 0 (row (0,1), as the skeleton's b1 = [β,−5]
does) requires the reader row **(2,0)**. The skeleton's own frozen
expected values pin the corrected reading: max(0,2y); 2y+7 on the box;
the (0,−4) mismatch f_old = 1, f_new = 0 — exact under the corrected
reading (f_old(0,−4) = σ(2σ(−1)+1) = σ(1) = 1; f_new(0,−4) =
σ(2σ(9)−19) = σ(−1) = 0). **Correction:** T1 family := W1 = [[0,1],
[1,0]], b1 = [β,−5], W2 = **[[2,0],[0,0]]**, b2 = [−2β,0], outw =
[1,0] — computes max(0,2y) globally for every β ≥ 0 (the λ113 pin,
re-verified) and N_0·R(unit 0, β) = N_β exactly (c_0 = 2; the
compensation −2β is the λ113/BBM form); T3 net := W1 = [[0,1],[1,0]],
b1 = [3,−5], W2 = **[[2,0],[0,0]]**, b2 = [1,0], outw = [1,0]. The
skeleton's literal written families are ADDITIONALLY run as declared
degenerate controls (in them the moved unit is read by no live reader →
C-R* admits vacuously; f-equality trivial) — recorded, never silently
dropped.

**2. T2 leg (a) — the formula was an artifact of the same retracted
layering misreading as L-A.** The skeleton's leg-(a) formula
σ(σ(σ(x+0)·1+(−1−a))·1+a) has three σ's and a σ output — the retracted
convention. BBM's Eq. (1) chain under the L-A-verified convention is
h₂ = σ(x+a), h₁ = σ(h₂ + b¹_a) = σ(σ(x+a)−1−a), f = h₁·1 + b⁰_a =
σ(σ(x+a)−1−a) + 0. **Correction:** leg (a) runs the BBM-verbatim chain
f_a(x) = σ(σ(x+a)+(−1−a)) + 0 on an exact grid over [−8,8] (step 1/4).
Corrected expectations (sharpening L-A's boundary note): f_a = σ(x−1)
for every **a ≥ −1** — in particular for a ∈ {1/10, 1/2, 1, 2, 10} AND
for a ∈ {−1/2, −1}, which the skeleton (writing under the misreading)
expected to mismatch: −1/2 > −1 passes the two-case check, and at
a = −1 the sliver collapses with σ idempotent on the image
(σ(σ(x−1)) = σ(x−1)). The mismatch is exhibited for a < −1, run at
a ∈ {−3/2, −2} (e.g. a = −2, x = −1: f = σ(σ(−3)+1) = 1 ≠ 0 =
σ(x−1)). The skeleton's literal three-sigma formula is ALSO run and
its failure recorded verbatim (it is an artifact of the retracted
misreading; retained on the record per the no-silencing rule). Leg (b)
— the L-A [2,2,2,1] encoding — is unchanged: N_a := W1 = [[1,0],[0,0]],
b1 = [a,0], W2 = [[1,0],[0,0]], b2 = [−1−a,0], outw = [1,0];
R(unit 0, β) maps N_a → N_{a+β}; the machinery's admission must equal
the f-equality boundary min(a, a+β) ≥ −1 (cross-checked at
a ∈ {−2, −3/2, −1, −1/2, 0, 1/10, 1} × β ∈ {±1/2, ±1, ±2, 10}).

## DATED LAYER 2026-11-21 — L-D: the run record (full census under C-R* + the frozen bridge scope; all batteries; the (D) falsification; the inv:R correction) and the VERDICT

Artifacts: `rewall_census.py` (implementation, commits d1958d2 +
fe6aa08), `run-output.txt` (full run), `results.json` (machine
records), `smoke-output.txt` (pre-run correctness pass). Runtime 162 s,
CPU only, all arithmetic exact (`fractions.Fraction`; no floats in
any verdict path). Zero hard failures; zero loud-cap hits (no
admission/canon/state/BFS cap was reached anywhere); no L109 flag or
index mismatch (all 91 pairs' frozen per-pair flags byte-reproduced:
fk-differs/E3/l78/box-constant).

### [R1] Integrity gates (all re-run, all clean)

Stream fidelity 10000/10000 par_keys byte-match `keys-fg-p1b.json`;
canon stability battery 12 samples × 3 tiers — 0 fails; E1-vs-machinery
engine cross-check 0 disagreements (17² grid on [−4,4]²);
`build_params()[n−1]` cross-check 65 frozen endpoints byte-equal.

### [R2] The derivation batteries — all PASS

- **T1** (λ113 pin, L-C-corrected): the family
  {(0,1,β), W2=(2,0), b2[0]=−2β} computes max(0,2y) exactly on
  [−16,16]² for β ∈ {0,1/2,1,2,10}; N_0·R(unit 0, β) = N_β exactly;
  C-R* admits R(0,β) from N_0 for β ∈ {1/2,1,2,10} at M ∈ {2,4,16} —
  corroboration 0 mismatches, E3 exact on both boxes; β = −1 REJECTED
  with the frozen exhibited mismatch (0,0): f_old = 0, f_new = 2. The
  skeleton's literal (transposed) family runs as a degenerate control:
  vacuous admission, f-equal — recorded.
- **T2** — **the BBM Ex-11 positive control (CREDITED: Bona–Pellissier,
  Bachoc, Malgouyres, arXiv:2112.12982v2 §4.3.2 Example 11), now
  exactly encodable per L-A.** Leg (a): the BBM-verbatim chain
  f_a(x) = σ(σ(x+a)+(−1−a))+0 reproduces Eq. (12) σ(x−1) on [−8,8]
  step 1/4 for a ∈ {1/10, 1/2, 1, 2, 10, −1/2, −1} (all a ≥ −1,
  sharpening the skeleton's expectations); one-sidedness machine-shown:
  a ∈ {−3/2, −2} mismatch (e.g. a = −2: f(−1) = 1 ≠ 0). The skeleton's
  literal three-σ formula fails as predicted by L-C (mismatches
  recorded, e.g. at x=0, a=1: f=1 ≠ 0). Leg (b): the [2,2,2,1] encoding
  through this lane's machinery — 49 (a,β) cases, **0 disagreements**
  among machinery admission (M=2 and M=16), exact f-equality
  ([−16,16]²), and the analytic boundary min(a, a+β) ≥ −1. The
  machinery reproduces BBM's Example-11 mechanism and its exact
  f-equality boundary first-hand. No mechanism-level novelty is
  claimed (BBM anticipated the mechanism; this lane's contribution is
  the constructive, computable atlas treatment).
- **T3** (box scope, (S3)): R(0, 10) ADMITTED at M=2 (vacuous —
  {z≤0}∩box=∅; f = 2y+7 on the box, f(0,±2) = 11/3 exact), REJECTED at
  M=4 (clause (1); exhibited mismatch (0,−4): f_old = 1, f_new = 0),
  globally rejected. Literal-written T3 degenerate control recorded.
- **T4** (pair 74 boundary, #380 → #380·R(1,1)): admitted at M=2, M=4
  and the certified box with **max s_0 = 0 exactly** (the ≤ 0
  equalities tight at the boundary); f-equality E1 0/561, E2 0/289,
  E3 exact on [−2,2]² and [−16,16]² (both = max(0,2y) globally);
  neither single edit alone preserves f (row alone / bias alone
  mismatch — the BBM coordinated-edit structure); the moved reader-0
  geometry byte-matches #532's (wall y=−1, W2 row (0,2), b2[0]=−2);
  the residue is unit 0's row (1,−2) vs (1,0) — the direction
  obstruction, recorded.
- **T5** — **the L-B falsifying instance machine-verified**: frozen
  closed-domain C-R REJECTS the tangent-stratum instance (tangent edge
  x=−2, s_0 = 1 > 0); C-R* ADMITS (closure({z<0}∩B) = ∅); f-equality
  exact on [−2,2]² (both x+3); off-box divergence at (−4,0) recorded
  (a genuine box-scope case). The L-B refinement stands first-hand.
- **T6** — **the (D) decoupling conjecture is FALSIFIED** (see [R3]).

### [R3] The stream battery (full declared scope; no fallback fired)

Pilot 1.06 s / 1200 instances → projection 42.4 s ≤ 240 s → **full
scope n ∈ [1,2000]**, 48,000 instances (2 units × 6 β ∈ {±1,±2,±1/2} ×
2 boxes M ∈ {2,4}), 176 zero-row instances run for completeness
(outside the declared family, tagged). Results:

- **Sufficiency of C-R*: 15511/15511 admitted instances corroborated
  with 0 f-equality failures** (9×9 exact grids per instance at the
  instance box; E2 spot-sample 25110 machinery comparisons, 0
  disagreements). No C-R* falsification was found.
- **Necessity: every one of the 32489 − 265 = 32224 non-(D) rejected
  instances exhibited a constructive f-mismatch point** — at the
  violating arrangement vertex 13714×, by exact 1/2^k perturbation of
  a boundary violator 13623×, by grid fallback 4751×.
- **(D) FALSIFIED — 265 stream decoupling counterexamples + the
  designed T6 family**: C-R* violated (per-reader) yet f exactly equal
  on the box, e.g. stream n=43 unit 1 β=1 M=2, and the designed family
  (W2 rows (1,0),(1,0), b2=(1,1), outw=(1,−1): identical live readers
  with cancelling outw). 401 candidates, 401 exact E3-box escalations,
  cap never hit. **Consequence (as preregistered in the skeleton's
  caveat): C-R* necessity is per-reader only; sum-cancelling R-moves
  are outside the declared decoupled admission, and every non-
  connection verdict below carries this (D) caveat.** Sufficiency is
  unconditional and unharmed.
- (S1) β-independence for all-live-readers c_j > 0 instances: 0
  violations. (S2) roundtrip: 0 failures.

### [R4] Implementation correction (recorded honestly)

The first full run's stored witness-kill count (2) was an undercount:
B-side R-moves appear INVERTED (`inv:R`) in assembled chains, and the
r_steps counter + certificate re-check only recognized forward `R`
records. Found by first-hand inspection of the pair-74 chain (its
B-side R(unit 1, β=−1) — the frozen §7 inverse-R step certified via
the involution — was invisible to the counter). FIXED (commit
fe6aa08): inverse-R records keep the forward (unit, β, C-R* cert) and
are re-checked at the forward before-state; the census was RE-RUN from
scratch (162 s). In the corrected run: 22 R/inv:R steps across all
verified bridge chains, **22/22 certificate re-checks pass**.

### [R5] The extended 91-pair census (frozen bridge scope: wall-matching β's, depth ≤ 2 per side, caps never hit)

| | λ109 baseline | λ117 extended (C-R* + R) |
|---|---|---|
| connected@C | 31 | **37** (+6) |
| scope-(b)@C | 39 | **40** (+1) |
| unconnected@C | 21 | **14** |
| strict-54 connected@C | 4 | **5** |

All 37 connected@C chains two-engine-verified (E1+E2+E3 per step); the
+6 new C-connections are former witnesses **74, 76, 80, 83, 84, 89**,
each via a wall-matching R-bridge with machine-certified R-moves; the
+1 scope-artifact is former witness **77** (connected at tier 2 via a
certified inv:R bridge — the only witness resolved at a wider tier
only). The single new strict-54 connection at C is **pair 74** — the
λ113 pin itself: canon(#532)·R(unit 1, β=−1) canon-meets canon(#380)
(the y-wall slid from y=−1 back to y=0 with the exact −2β reader
compensation; chain length 14, verified, 1 certified inverse-R step).
Witness **84** needed two coordinated R-moves. Hardest chain overall:
length 16 (pair 18, tier 2). 7 of the 21 λ109-unconnected pairs are
resolved; **all 7 are witnesses; no degenerate pair connected** (their
f|_box is constant — everything is f-preserving on the box, but the
wall-matching scope found no canon meet).

### [R6] The residue (14/21 unconnected at ALL three tiers within the frozen scope)

Residue witnesses (7): **79, 82, 85, 86, 87, 88, 90** — all
fk-differs (strict), all with DIFFERENT box-active L1 row-shape
multisets (re-verified). Residue degenerates (7): 17, 20, 21, 32, 48,
63, 70. Structure, per the recorded bridge data:

- **Hard direction obstruction (86, 88): zero wall-matching
  candidates** — an active row direction of one side's canon has no
  parallel wall anywhere in the other side's raw/canon states. R
  preserves row directions by construction (it moves only biases), so
  within the declared scope these pairs are provably unbridgable; the
  natural unblocking move (e.g. sliding #380-family unit-0 walls off
  the box with a non-matching β to make them B1-killable) is outside
  the frozen candidate set.
- **Admission is not the blocker (87, 90: all 10 candidates admitted;
  85: 4 of 12)** — the reached states' canons still do not meet: the
  row-shape mismatch persists beyond the slide (a differing non-moving
  unit or an outw/b2 mismatch that the declared single/dual slide
  cannot align).
- **Mixed clause rejections (79: 6 clause-(1) + 3 clause-(2); 82: 30 +
  26)** — the sliding wall's readers violate s_j ≤ 0 (or the far-side
  condition) on the certified box, exactly the T3/T4 boundary
  structure; at tier C these f-differences are real (the pairs' f's
  differ off the ground-truth box).

**Every residue verdict carries the (D) caveat**: sum-cancelling
R-moves (machine-shown to exist, [R3]) are outside the declared
decoupled admission, so "unconnected" means "not connected within the
declared extended inventory + frozen wall-matching bridge scope,
modulo the (D) admission gap".

### [R7] THE VERDICT — the three frozen bars, read exactly as frozen at commit b9825db

1. **BAR-WITNESS-KILL (the mechanism-discharge bar): FALSIFIED —
   7/14** (fires iff ≥ 12 of the 14 λ109 witnesses are connected at
   ≥ 1 declared tier with a machine-certified R-move in the verified
   chain; count = 7 < 12). Killed: 74, 76, 77, 80, 83, 84, 89 (each
   verified chain contains ≥ 1 re-checked R/inv:R certificate). The
   BBM Ex-11 wall-repositioning-with-kink-cancellation mechanism,
   admitted under the exact C-R* conditions, discharges HALF the
   witness class (7/14) but not the supermajority the bar demanded.
2. **BAR-CONNECT-54 (the strict-tier completeness bar): FALSIFIED —
   5/54** (fires iff ≥ 12 of the 54 strict pairs connected at Atlas-C;
   count = 5 < 12; baseline 4). The single new strict C-connection is
   pair 74, the λ113 pin.
3. **BAR-RESIDUE (the programme-continuation bar): FIRES — 14/21**
   (fires iff ≥ 1 of the 21 λ109-unconnected pairs remains
   unconnected at all three tiers within the frozen scope; count =
   14 ≥ 1): 7 witnesses (79, 82, 85, 86, 87, 88, 90 — all strict) +
   all 7 degenerates, each with the recorded blocking structure ([R6])
   and the (D) caveat.

**Headline (both-way bars, honestly landed):** the R-family under the
exact C-R* admission conditions is REAL and CONSTRUCTIVE — it resolves
7 of 14 witnesses including the pin pair, adds 6 certified
Atlas-C connections, and reproduces BBM Ex-11 first-hand — but it does
NOT clear the pre-registered supermajority thresholds, and a 14-pair
residue survives, naming the next missing move family: row-direction
changes (or non-wall-matching slides onto off-box kill positions) for
the direction-obstructed pairs, and deeper/wider coordination for the
admitted-but-unmeeting pairs — all modulo the machine-established (D)
decoupling gap. PROVISIONAL per §28 (orchestrator adjudication with
first-hand re-verification pending).

---

## ORCHESTRATOR ADJUDICATION — 2026-11-21 (evening): ACCEPT — the honest three-bar reading stands (WITNESS-KILL 7/14 FALSIFIED; CONNECT-54 5/54 FALSIFIED; RESIDUE 14/21 FIRES); the C-R* instrument, the (D) falsification, and the residue structure are the registrable results; every load-bearing item verified by the orchestrator first-hand

First-hand re-verification performed before acceptance:

1. **FULL CENSUS RE-RUN (the orchestrator's own execution, 161 s):**
   reproduces the extended census exactly — connected@C 37,
   scope@C 40, unconnected@C 14; strict-54 = 5; witness kills =
   7/14; residue = 14/21; all three bar verdicts identical; zero
   hard failures. The regenerated results.json is IDENTICAL to
   the frozen artifact modulo timing fields (deterministic;
   the frozen artifact restored; the tree clean). The 22/22
   R/inv:R certificate re-checks, the stream fidelity
   (10,000/10,000 byte-match), and all batteries reproduce in
   the same run.
2. **The (D) falsification verified by the orchestrator's OWN
   hand computation** (independent of all lane code): the
   designed family — W2 rows (1,0),(1,0), b2 = (1,1),
   outw = (1,−1) — gives f = σ(x+1) − σ(x+1) ≡ 0, and the
   R-moved net is grid-verified f-equal on [−2,2]², yet BOTH
   live readers violate C-R* clause (1) (s_j = 1 > 0 on
   {z ≤ 0}). Cross-reader cancellation is REAL at [2,2,2,1];
   the per-reader admission is genuinely weaker than the true
   (sum-form) condition, and the (D) caveat on every
   non-connection verdict is warranted — exactly as
   preregistered in the skeleton.
3. **The pair-74 strict connection verified by the
   orchestrator's OWN exact computation:** applying R(unit 1,
   β = −1) to #532 (b1[1]: 1 → 0; the FORCED compensation
   b2[j] −= W2[j][1]·β: (−2,2) → (0,3)) yields a net f-equal
   to #380 on the ENTIRE [−4,4]² grid at step 1/8 (0
   mismatches), while the row-only edit gives 136 mismatches
   and the bias-only edit 204 — the BBM coordinated-edit
   structure confirmed first-hand. The single new strict-54
   Atlas-C connection is real.
4. **The lane's inv:R self-catch verified as correct process:**
   the undercount (2 vs 7) was a genuine implementation defect
   (inverse-R records invisible to the certificate counter),
   found by the lane's own first-hand chain inspection, FIXED
   with a dated commit, and the census re-run from scratch —
   the §28 discipline applied worker-side, unprompted.
5. **The honest bar reading confirmed:** no bar-shopping; the
   thresholds were frozen at b9825db with recorded rationale;
   two of three bars FALSIFIED and are reported as such.

**Adjudicated results:**

- **The C-R* admission condition is a real, machine-verified
  instrument:** SUFFICIETY proven at stream scale (15,511/
  15,511 admitted instances, 0 corroboration failures; the BBM
  Ex-11 positive control 49/49 with the exact f-equality
  boundary min(a, a+β) ≥ −1 machine-shown); NECESSITY
  established per-reader (every non-(D) rejected instance
  exhibited a constructive f-mismatch point — 13,714 at
  violating vertices, 13,623 by exact perturbation, 4,751 by
  grid fallback) — with the (D) gap machine-established, not
  conjectured (265 stream counterexamples + the designed
  family). Honest statement: C-R* is SUFFICIENT for
  f-preservation on the box, and necessary up to the decoupling
  gap.
- **The BBM wall-repositioning mechanism discharges exactly
  HALF the λ109 witness class (7/14: 74, 76, 77, 80, 83, 84,
  89)** — including the λ113 pin pair 74 — with certified
  R/inv:R chains; witness 84 needed two coordinated R-moves;
  +6 Atlas-C connections and +1 tier-2 scope connection; NO
  degenerate pair connected (their f|_box is constant —
  everything is f-preserving, but no canon meet exists within
  the frozen scope).
- **The residue (14/21) NAMES the next missing move family
  with per-pair blocking structure:** hard direction
  obstructions (86, 88 — R preserves row directions by
  construction: provably unbridgable within the frozen scope);
  admission-not-the-blocker (85, 87, 90 — admitted slides that
  still do not canon-meet); mixed clause rejections (79, 82);
  + all 7 degenerates. Every residue verdict carries the (D)
  caveat.

**VERDICT: ACCEPT — the constructive program's first move
family lands an honest mixture: the mechanism is real, exactly
admitted, and resolves half the witness class including the
pin; the preregistered supermajority bars are honestly
FALSIFIED; the residue's structure is itself the finding (the
row-direction obstruction type is the registered next family).
A FRESH §29 debt flag is recorded on the H021 follow-on layer
for any future elevation of the C-R* characterization or the
residue taxonomy (nearest works: BBM Ex 11 + the
identifiability line + Kahlert–Chua, per the λ113 precedent).**

---

## DATED CORRECTION RIDER (per the λ122 adversarial review, adjudicated 2026-11-21 night): the orchestrator's pair-74 single-edit counts — the numbers are real but the adjudication layer above MIS-SPECIFIED the grid and omitted the convention

The adjudication layer above (item 3) reports "the row-only edit
gives 136 mismatches and the bias-only edit 204" in prose that
follows a "step 1/8" grid — but those counts were computed on a
DIFFERENT grid under an UNSTATED convention. Corrected record
(the orchestrator's re-recomputation, all exact):

- **The counts' actual grid and convention:** single edits
  applied to #532, compared against #380, on [−2,2]² at step 1/4
  (17×17 = 289 points) — row-only (b1[1] move alone): **136**;
  bias-only (the b2 compensation alone): **204**. Both reproduce
  exactly (re-verified at adjudication of this rider).
- **The convention matters:** under the inverse convention
  (undo-edits applied to #380, compared against #532), the
  counts SWAP (row-undo 204, bias-undo 136 at the same grid);
  at [−4,4]² step 1/2 (289 points) the #532-convention counts
  are 36/54; the λ122 reviewer's recomputation (136/170) used
  yet another combination. None of these is wrong — they are
  different experiments; the ADJUDICATION LAYER'S DEFECT was
  presenting 136/204 without grid or convention, making them
  unreproducible AS WRITTEN.
- **The registrable result is unaffected and multiply
  verified:** the COORDINATED edit (both the b1 move and the
  forced b2 compensation together) preserves f EXACTLY —
  0/289 mismatches at [−2,2]² step 1/4 (orchestrator), 0
  mismatches at [−4,4]² step 1/8 = 0/4225 (orchestrator +
  λ122 reviewer independently), and the lane's own T4
  battery. The BBM coordinated-edit structure stands.
