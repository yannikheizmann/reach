# M007 probe 49 — DESIGN DRAFT (the (λ48) unit — THE
# DIRECTIONAL BINDING-SWITCH: the multi-parameter assembly
# piece 2 — the binding fan, the MD1/MD2 unification, and
# MP3 the binding-switch specimen)

Unit (λ48), 2026-11-19. Standing context: addendum 38
((λ47): the projection lemma P1, the jet-cone lemma P2, the
assembled per-direction census P3 — MP1 the corner lift,
MP2 the tied-pair split); addendum 37 ((λ46): the
wall-multiplicity/firing-depth law, the entry-tracking law,
the row-carrier depth-1 firing, the deferral); probe 47
(the frozen MD1–MD6 registry tables); the (λ14) GAP B
program (the multi-parameter assembly).

## 0. The question and the answer

**QUESTION (assembly piece 2).** The (λ47) specimens had a
DIRECTION-INDEPENDENT binding structure: each walk entry's
behavior was governed by the same tight row in every
direction (MP2's R₁; MP1's own-row caps). The MD2-type
stratum is different: TWO same-side rows whose walls move
DIFFERENTLY, so WHICH ROW BINDS depends on the direction.
Does the per-direction law ((λ46) via P1) survive when the
binding row itself SWITCHES with direction — and what
replaces P2's single-hyperplane tie structure?

**ANSWER — THE BINDING FAN, WITH MD1 AND MD2 AS TWO RAYS OF
ONE FAMILY.** The parameter space splits into finitely many
CONES on each of which one binding row governs every
walk quantity (P2's homogeneity holds PER CONE); the cones
meet along SWITCH RAYS where the row walls COINCIDE
(proportional rows) and the family degenerates to a
registry-verbatim 1-parameter family. The first-order jets
become PIECEWISE-linear in d (min of the wall-jets), not
linear — the firing criterion per ray is untouched (P1),
but the cone picture refines from a hyperplane arrangement
to a FAN. MP3 realizes this over the MD1/MD2 stratum:
cone1 {2t₁ ≥ 3t₂} = the QUIET MD1-behavior cone (s = t₁²,
second-order; the R₁ caps govern); cone2 {2t₁ < 3t₂} = the
DYING MD2-up-behavior cone (s = t₁ − 3t₂/2 + 3t₁t₂/2,
first-order; the R₂ caps govern); the switch ray
{2t₁ = 3t₂} = MD1 VERBATIM (R₂ = 2·R₁ there; the family at
(3s/2, s) is MD1 at t = 3s/2); the DIAGONAL (t, t) = MD2
VERBATIM. **MD1 and MD2 — two of the six frozen census
walks — are two rays of ONE 2-parameter family.** The
census: depth-1 firing in EVERY direction via the carrier
branch bB (the (λ46) row-carrier law), with the mechanism
CONE-RESOLVED (the R₁ cap t₁²/(1−t₁) second-order on
cone1; the R₂ cap 2t₁/(1−t₁) − 3t₂ first-order on cone2;
both on the switch ray) — the μ = 1 no-tie law, per
direction, with the binding fan its new organizing layer.

**DATED QUEUE-TEXT CORRECTION (hygiene, the MD2 −1/44
precedent).** Addendum 38 (G) queued "the MD2-type
directional binding-switch: rows (x₁−t₁, 2x₁−3t₂), switch
direction d₁ = 2d₂" — the switch-direction phrase is a
SLIP: the walls x₁ = t₁ and x₁ = 3t₂/₂ coincide at
2t₁ = 3t₂, i.e. the switch ray is (3, 2) (d₁ = (3/2)d₂),
and there R₂ = 2·R₁ (MD1-verbatim), NOT at d₁ = 2d₂. No
claim, table, or proof affected (a forward-pointer note);
corrected here and carried into the records.

## 1. The specimen and the θ₀ configuration

MP3: A = (1−t₁)x₃ − t₁, B = (1−t₁)x₁ − t₁ (sa = sb = −1);
rows R₁: x₁ − t₁ ≥ 0, R₂: 2x₁ − 3t₂ ≥ 0; box [−2,2]³;
θ₀ = (0,0); grid TS×TS. At θ₀: σA = −x₃, σB = −x₁, both
rows the same-side pair x₁ ≥ 0 — the carrier plane x₁ = 0
carries σB, R₁, R₂ (μ = 1, dim Z₀ = 2, the MD1/MD2
stratum); σA's plane x₃ = 0 touches only the boundary.
The x₁-side σ and BOTH row consts are t₁-driven (B's
zero-locus x₁ = t₁/(1−t₁) tracks R₁'s wall to second
order — the MD1/MD2 tie structure); R₂'s const is 3t₂ —
the SECOND steering parameter that moves R₂'s wall
independently. The binding wall of the x₁-optimization is
max(t₁, 3t₂/2): THE SWITCH at 2t₁ = 3t₂.

## 2. The closed forms (pass-1 canon; the assist-verified
faces in §5)

Let r₁ = t₁²/(1−t₁) (R₁'s restricted const on the bB/child
slices — vacuous iff t₁ = 0), r₂ = 2t₁/(1−t₁) − 3t₂ (R₂'s
— vacuous iff 2t₁/(1−t₁) = 3t₂, on the grid only at θ₀).

**Root.** s = max over {x₁ ≥ max(t₁, 3t₂/2)} ∩ box of
min(σA, σB); σB is x₁-decreasing, maximized AT the binding
wall; σA caps at 2 − t₁ ≥ 3/2 (never binding: cone2's
value ≤ 1/8, cone1's ≤ 1/4). **Cone1 (2t₁ ≥ 3t₂): s = t₁²**
(σB at x₁ = t₁; R₂ slack there: 2t₁ − 3t₂ ≥ 0). **Cone2
(2t₁ < 3t₂): s = t₁ − 3t₂/2 + 3t₁t₂/2** (σB at x₁ =
3t₂/2; R₁ slack there: (6t₂−4t₁+t₁²−3t₁t₂)/(3−t₁) ≥ 0 —
unconditional on the grid, §5). s < 0 exactly where the
FILM empties (below). **Film** = {x₁ ∈ [max(t₁, 3t₂/2),
t₁/(1−t₁)], x₃ ∈ [−2, t₁/(1−t₁)], x₂ free} ∩ box: EMPTY at
the 10 cells where max(t₁, 3t₂/2) > t₁/(1−t₁) — the four
(t₁ ∈ {−1/2..1/4}, t₂ = 1/2), the four (t₁ ∈ {−1/2..1/4},
t₂ = 1/4), and (−1/2, 0), (−1/4, 0); degenerate (dim 2) at
θ₀, (0,−1/4), (0,−1/2); dim 3 at the other 12. The REGION
(rows ∧ box) is nonempty EVERYWHERE on the grid (the walls
never reach the box boundary: max ≤ 3/4 < 2) — so root_s
is defined at all 25 cells while root_d is None at the 10
(s < 0 there; the film = {min(σA,σB) ≥ 0} ∩ region empties
exactly when s < 0): the s-defined/None-dim face, now with
the MD2 t = 1/4 frozen cell as its 1-parameter ancestor.

**Branch_A** (pin σA: x₃ = t₁/(1−t₁); Z = (e₁,e₂)).
Entries σB, R₁, R₂, box. The tent over w₁: two increasing
caps (R₁, R₂) against the decreasing σB — the max-min at
the σB-crossing OF THE BINDING ROW: **cone1: ba_m =
t₁²/(2−t₁)** (the σB∧R₁ balance at w₁* = 2t₁/(2−t₁); R₂
slack there, unconditional: R₂(w₁*) ≥ 2t₁²/(2−t₁) ≥ ba_m);
**cone2: ba_m = (2t₁−3t₂+3t₁t₂)/(3−t₁)** (the σB∧R₂
balance at w₁** = (t₁+3t₂)/(3−t₁) ∈ box; R₁ slack there,
§5). ba_d: None on the 10 empty cells (the slice's x₁
interval = the film's); else 1 at the three t₁ = 0 ∧ t₂ ≤ 0
cells, 2 otherwise.

**Branch_B** (pin σB: x₁ = t₁/(1−t₁); Z = (e₂,e₃)).
Entries σA (the t-INDEPENDENT box-floor cap 1 at the
x₃* = −1 crossing — the (λ47) face), R₁ (const r₁), R₂
(const r₂), box. **bb_m = min(1, kept{r₁, r₂})** — 1 at θ₀;
off θ₀ the kept row caps do the firing. bb_d: None on the
10; else 2.

**Child** (pins both: x₁ = x₃ = t₁/(1−t₁); Z = (e₂,)).
Entries r₁, r₂, box (slacks ≥ 1; the x₂-tent 2). **ch_m =
2 at θ₀; else min(kept{r₁, r₂})** (whenever t₁ ≠ 0, r₁ ≤
1/2 < every box slack; at t₁ = 0 the only kept cap is r₂ =
−3t₂ ≤ 3/2 < 2). ch_d: None on the 10; else 1.

**THE BINDING-CAP LAW.** r₂ ≥ r₁ on ALL cone1 cells
(unconditional: 3t₂(1−t₁) ≤ 2t₁(1−t₁) ≤ 2t₁ − t₁² since
t₁² ≥ 0) and r₂ ≤ r₁ on ALL cone2 grid cells — the
binding row's cap governs bb_m and ch_m on each cone: cone1
ch_m = r₁ (the MD1-type second-order drift), cone2 ch_m =
r₂ (the first-order drift); on the switch ray r₂ = 2r₁
(MD1's row2 = 2·row1 caps — the MD1 ch/bb values r₁).

## 3. The two registry-verbatim recovery anchors

**The diagonal = MD2 VERBATIM.** At (t, t) every form
equals MD2's form at t (A ✓ B ✓ rows (x₁−t, 2x₁−3t) ✓):
all 8 faces match the frozen TABS["MD2"] at all five t —
hand-verified cell-by-cell in pass 1 (root_s (1/4, 1/16,
0, −1/32, 1/8); ba_m (1/10, 1/36, 0, −1/44, 1/10); bb_m
(1/6, 1/20, 1, −1/12, 1/2); ch_m (1/6, 1/20, 2, −1/12,
1/2); the None at t = 1/4 in root_d/ba_d/bb_d/ch_d —
MP3's (1/4, 1/4) is one of the 10 empty cells ✓).

**The switch ray = MD1 VERBATIM.** Along (3/2, 1)·s
(t₁ = 3s/2, t₂ = s): R₂ = 2x₁ − 3s = 2(x₁ − 3s/2) = 2·R₁
— the proportional pair; A and B are MD1's at t = 3s/2.
At s ∈ {±1/6, ±1/3} (t = ±1/4, ±1/2 ∈ TS) all 8 faces
match the frozen TABS["MD1"] — hand-verified at s = ±1/6,
±1/3 in pass 1 (e.g. s = 1/6: (t₁,t₂) = (1/4, 1/6):
root_s = 1/16, ba_m = 1/28, bb_m = 1/12, ch_m = 1/12 =
MD1 at t = 1/4 ✓✓; s = −1/3: (−1/2, −1/3): root_s = 1/4,
ba_m = 1/10, bb_m = 1/6, ch_m = 1/6 = MD1 at t = −1/2 ✓).

**THE UNIFICATION.** MD1 and MD2 are not merely "same
stratum": they are the switch ray and the diagonal of ONE
θ-affine family. The (λ46) six-walk census organizes, at
the multi-parameter level, into DIRECTION FANS: the
registry's distinct 1-parameter families reappear as
distinguished rays (coincident-wall loci; tied-const
loci) of multi-parameter families — the assembly's
interpretability payoff.

## 4. The census and the honest scope

**The census (P1/P3 applied).** Every direction fires at
depth 1 via the carrier branch bB: m(θ₀) = 1 > bb_m(θ)
— on cone1 rays through the second-order R₁ cap
(t₁²/(1−t₁) < 1 for t₁ ≠ 0; at t₁ = 0 the r₂ cap), on
cone2 rays through the first-order R₂ cap (jet 2d₁ − 3d₂
< 0), on the switch ray through the MD1 caps. The
mechanism is CONE-RESOLVED: which row's cap fires depends
only on which cone the ray enters — the binding fan made
visible in the walk. The child corroborates depth 2 (ch_m
< 2 at all 24 nonzero cells) but is never the earliest
firing — the μ = 1 no-tie law, per direction, verbatim.

**Honest scope.** (i) **The far-amplitude artifact
RECURRENCE:** at the grid cell (0, −1/2), bb_m = min(1,
3/2) = 1 = m(θ₀) — no strict drop at that CELL, while the
ray (0, −1) fires for all s ∈ (0, 1/3) (bb_m = min(1, 3s)
< 1): the second registered instance (after MP2's far
corner) confirming the criterion is read PER-RAY and
LOCALLY (small amplitude); the finite grid is an amplitude
window, and the registered composite names the artifact
cell explicitly. (ii) **P2 refines to PER-CONE homogeneity:
the first-order jets are piecewise-linear in d** — the
s-jet is min(0, d₁ − 3d₂/2) across the fan; the bb-cap
jet is min(0, 2d₁ − 3d₂); homogeneous PER CONE, PWL across
— the fan is the m ≥ 2 form of the tie structure at the
binding-switch stratum. (iii) **The (β)-clean set is
semialgebraic, NOT conic:** the REAL set (region nonempty)
is the whole plane here, but the clean set {s ≥ 0} =
cone1 ∪ {cone2 ∧ t₁ − 3t₂/2 + 3t₁t₂/2 ≥ 0} — bounded by
the switch ray and a strict-inequality curve; (λ47) P3's
"REAL cone" statement concerned region-nonemptiness only —
recorded as the sharpened honest-scope face. (iv) The 10
empty-film cells are the MD2 t = 1/4 phenomenon in two
dimensions: s defined-negative, dims None, margins defined
(the None-dim/None-margin disambiguation, the frozen
convention). (v) Corroboration: ONE specimen at m = 2,
d = 3, with TWO registry-verbatim anchors (MD2 diagonal,
MD1 switch ray) + the (λ47)/frozen-d=2 records; the
binding-switch law is stated for THIS stratum (same-side
two-row, one σ-carrier); multi-row ≥ 3 and mixed-slope
fans queue.

## 5. The passes log

- **Pass 1 (2026-11-19, in-window, twice-derived):** the
  §2 closed forms derived and re-derived in-window (the
  two-crossing tent analysis incl. the R-slack
  requirements at BOTH crossings; the 10-cell enumeration;
  the binding-cap inequality; the diagonal and switch-ray
  recoveries verified cell-by-cell against the frozen
  tables BEFORE any machine run).
- **Pass 2 (2026-11-19, the assist, 420/420 ALL PASS):**
  the INDEPENDENT engine (own LP/dim/restrict — no probe-8
  machinery). A1 the table (275); A2 the diagonal vs the
  frozen MD2 canon — pred AND engine (80); A3 the switch
  ray vs the frozen MD1 canon, engine at (3s/2, s),
  s ∈ {±1/6, ±1/3} (32); A4 the composites (the 10-cell
  census; s < 0 ⟺ empty; the per-cone s laws; the
  binding-cap law both cones; margins defined at all 25;
  bb fires 23/24 + the per-ray face; ch fires 24/24; the
  cone-wise drift laws); A5 the ray faces (7 rays × {two
  exact root_s amplitudes + the small-amplitude bb
  firing}). ONE assist-side want-bug found and fixed
  pre-draft (my A5 switch-ray face used the (3/2, 1)
  amplitude where the ray was written (3, 2) — a
  parametrization slip in the CHECK, the engine and the
  A3 anchor checks already right; the queue-text "d₁ = 2d₂"
  slip caught at design time — §0's dated correction,
  hygiene-class, the design-catch tally UNCHANGED at
  TWENTY-FIVE).
- **Pass 3 (the launch):** recorded below after the fact
  (silent-failure discipline: no retry; the assist is the
  standing second hand).

## 6. The registration plan and the static count

Probe 49 = `math/m007_sidefree_probe49.py`, on the probe-48
pattern: `_load` of probe 8 (the frozen engine) and of
probe 47 (the frozen TABS["MD1"]/TABS["MD2"], read at
RUNTIME — no transcription); the MP3 2-parameter FAM
registry (A0,A1,A2 / B0,B1,B2 / rows (r0, r1, r2)); the
frames of §2; the PRE-REGISTERED literal table TABS49 (8
faces × 25 cells, mechanically transcribed from §2).
Parts:
- **P49-0:** s(0,0) == 0 — 1 check.
- **P49-A:** the table, 11 faces per cell × 25 — 275
  checks.
- **P49-B:** the composites and ray faces (the §5 A4/A5
  faces): 12 composites + 21 ray faces — 33 checks.
- **P49-C:** the diagonal recovery — the ENGINE's MP3
  values at (t,t) vs the frozen P47.TABS["MD2"], 8 faces ×
  5 t — 40 checks.
- **P49-D:** the switch-ray recovery — the ENGINE's MP3
  values at (3s/2, s), s ∈ {±1/6, ±1/3}, vs the frozen
  P47.TABS["MD1"], 8 faces × 4 — 32 checks.
- **COUNT CONTRACT: 381**, recounted from the written code
  before the run; the failure-preservation rule applies.

## 7. Post-run note

**(p49-1, 2026-11-19).** Registered as commit 0c23355
(after this draft, 0f577ca; the launch the
TWENTY-FIRST silent death — no retry, the assist the
standing second hand). RUN-1: **381/381 ALL PASS**
(count contract 381 == 381 held — the static audit
1 + 275 + 33 + 40 + 32; 2.56 s; exit 0; predictions
UNCORRECTED; no crash/FAILED files). The frozen record:
`math/m007_sidefree_probe49-output.txt`. Both
registry-verbatim recoveries passed at runtime against
the loaded frozen probe-47 tables (the diagonal =
TABS["MD2"] 40/40; the switch ray = TABS["MD1"] 32/32).
Two pre-registration hygiene items only (the §0 dated
queue-text correction; the assist-side A5
parametrization slip — the engine right both times);
the design-catch tally UNCHANGED at TWENTY-FIVE.
Records landed: M007 addendum 39, STATE finding 98,
CRITIC-PROTOCOL unit 46, the cycles (λ48) bracket. The
unit is CLOSED CLEAN.

**(p49-2, 2026-11-19).** The launch #21 silent death was
ROOT-CAUSED (finish: length — the subagent burned its 32k
output budget reasoning and emitted nothing) and the session
RECOVERED by continuation (the repaired verification
mechanism): a genuine third-hand audit landed — its own
engine, 403 checks, 0 failures, 9/9 claims VERIFIED, with the
two technical remarks recorded at M007 addendum 39's dated
note. (λ48) verification status: agent-independently
audited (the first λ-unit so).
