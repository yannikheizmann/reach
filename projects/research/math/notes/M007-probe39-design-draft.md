# M007 probe 39 — DESIGN DRAFT (D15's θ₀-anchored walk:
# the depth-≤2 firing of the row-riding (β), (λ38) — THE
# DEPTH-1 CARRIER-BRANCH W-JUMP)

Status: DESIGN (passes 1–2 complete on every load-bearing
table at draft-write, honestly dated; the walk conventions
re-loaded from the probe-16 SOURCE + re-derived by hand
against ALL FOUR frozen probe-16 margin tables before any
D15 prediction was trusted; registration after the second
hand; NO machine run before registration). Date: 2026-11-19.
Queue authority: addendum 28 (G) — the queue head: "D15's
depth-2 children (the depth-≤2 firing question for the
row-riding (β), cited to GAP A's machinery + the C3-5/P3-5
patterns)". The edge-quiet/Puiseux general law stays queued
next (λ39).

## 0. The question and the answer

Addendum 28 queued D15's depth-2 children: the (β)-REAL
census at d = 3 is {P3, C3, D15} and P3/C3 are registered
HARMLESS at depth 2 ((λ13c): the silent branch dim-flip +
the apex-child double-vacuity jump). Is the row-riding (β)
— the stratum's only dim-2-Z₀ member — ALSO harmless, and
at what depth, by what mechanism? THE ANSWER, twice-handed:
**D15's walk FIRES AT DEPTH 1** — one level EARLIER than
every registered (β) specimen — at the CARRIER branch
(pin σB, the row-coincident entry): the per-t value-based
drop convention deletes the coincident row R from the
entries at θ₀ (R ≡ 0 on the slice), and the row-riding
configuration has NO second wall to cross σA there, so the
θ₀ branch margin is the σA-vs-box-floor tent = 1, while at
every t ≠ 0 R is live with value t²/(1−t) → 0: THE W-JUMP
1 → t²/(1−t). The apex child still fires at depth 2
(Z′-R9/P3-5 verbatim: 2 → t²/(1−t)) — a REDUNDANT BACKSTOP
(the (λ24) precedent). CENSUS: all three (β)-REAL families
are harmless at depth ≤ 2; D15's firing depth 1 is UNIQUE
to the single-coincident-wall structure (P3/C3/Z′ keep a
second wall live at θ₀ on every branch: their carrier-
branch θ₀ margins are 0, re-derived below).

## 1. The walk conventions (re-loaded, source-exact)

The θ₀-anchored walk, probe-16 wiring VERBATIM (read from
m007_sidefree_probe16.py + probe-7/8 core BEFORE any D15
derivation; corrected one pass-1 misreading — see §4):

- NODE SLICE: the fixed affine slice {x = x0 + Σ w_j Z_j}
  through a hand anchor x0 (on the pinned zero planes) with
  a hand frame Z (frame_ok: x0 on the planes, Z in the
  kernels, #Z = d − #stack). Pinning σX means the stack
  {σX_t = 0} — the MOVING zero plane of the t-form.
- ENTRIES at a node: the OTHER matrix entry (σ-signed) +
  EVERY region wall (σ = +1) + BOX3 (the six box slacks,
  σ = +1). The pinned entry is NOT an entry (it is ≡ 0 on
  its own slice: value-based vacuity drops it).
- VACUITY (the REGISTERED per-t value-based convention):
  an entry is dropped at t iff its restricted form has
  grad = 0 AND const = 0 ON THE SLICE AT THAT t.
- NODE MARGIN (node_margin_box): max over slice ∩ box of
  the min over the non-vacuous σ-signed entries. The box is
  ALSO the domain (k ≥ 1 rows). Walls can go NEGATIVE in
  the min (infeasibility manifests through the entry, not
  the domain).
- NODE DIM (dim_of): the dimension of the FEASIBLE SET
  {stack = 0} ∩ {kept entries ≥ 0} ∩ box — the pinned pair
  enters as σ± (forcing equality); NOT the argmax dim
  (pass-1 error, §4). The DIM FLIP at θ₀ is I4's trigger.
- FIRING: a node fires iff its margin has a W-jump at θ₀
  (m(0) = c > 0, m(t) → 0 — infinite one-sided slopes).
- ROOT: the original problem (s(t), the walls NOT entries);
  root dim = dim of {σ-entries ≥ 0} ∩ walls ∩ box.

CONVENTION VALIDATION (hand, before D15): re-derived from
these conventions, EXACTLY matching the frozen probe-16
output on all four tables: P3-4 branch_A margins t²/(2−t)
= (1/10, 1/36, 0, 1/28, 1/6) and dims (2,2,1,2,2); C3-4
branch_A margins (1/6, 1/20, 0, 1/32, 1/8) (UP the three-
way tent t²/2, DOWN the two-way tent capped by F = t²/(1−t))
and dims (2,2,1,2,2); C3-5 child margins (1/6, 1/20, 1,
1/16, 1/4) (the F-const + the G₁ = t(t−x₂)/(1−t) balance
x₂ = 2t²/(1+2t) giving 1/16 at t = 1/4, 1/4 at t = 1/2,
and the F-capped 1/20, 1/6 down) and dims (1,1,1,1,1); P3-5
child margins (1/6, 1/20, 2, 1/12, 1/2), the double-vacuity
jump 2 → t²/(1−t), slopes (11/3, 39/5, 23/3, 3). All four
PASS by hand under the loaded conventions (the record's
(b1)/(b2) tables and the frozen output agree with the hand
derivations cell by cell).

## 2. D15 and its walk (the twice-hand derivations)

D15 (frozen, (λ36)/(λ37)): A = (1−t)x₃ − t, B = (1−t)x₁ − t,
σ = (−1,−1); region = box ∩ {x₁ ≥ t} (ONE translation row
R = x₁ − t; the carrier σB⁰ = −x₁ = −R⁰ is COINCIDENT with
it, k = 1); s = t² exactly both sides — the (β) REAL, the
retreat-cancellation instance. The walk (all anchors on the
pinned planes; frames in the kernels):

ROOT: entries −A, −B, R, box: s = (1/4, 1/16, 0, 1/16,
1/4) (frozen). Root dim: {x₃ ≤ t/(1−t)} ∩ {x₁ ≤ t/(1−t)} ∩
{x₁ ≥ t} ∩ box: 3-dim at t ≠ 0 (x₁ ∈ [t, t/(1−t)] ≠ ∅, x₂,
x₃ free-ish), at t = 0: x₁ = 0 ∧ x₃ ≤ 0: 2-dim — THE PIECE.
**Root dims (3, 3, 2, 3, 3)** — the θ₀ dip to 2, one above
P3/C3's dip to 1 (their apex lines): the Z₀-shape dichotomy
visible in the walk's root dims.

BRANCH_A (pin σA — the BOX-CARRIER branch): slice {x₃ =
t/(1−t)}, anchor (t, 0, t/(1−t)), frame ((1,0,0),(0,1,0)).
Entries: −B (restricted: t² − (1−t)·u in the x₁-offset u),
R (u), box. Margin = max over the slice of min(t² − (1−t)u,
u, box): the tent −B ∧ R crosses at u = t²/(2−t) (x₁ =
2t/(2−t)), value t²/(2−t); feasible (u ∈ [−2−t, 2−t]) at
every grid t; box never binds there. **Margins t²/(2−t) =
(1/10, 1/36, 0, 1/28, 1/6) — P3-4 verbatim** (same B, same
single relevant wall; P3's extra wall F never binds on this
branch). At t = 0: −B = −x₁ ∧ R = x₁ cross at 0: margin 0.
Dim: {x₃ = t/(1−t)} ∩ {x₁ ≤ t/(1−t)} ∩ {x₁ ≥ t} ∩ box:
2-dim at t ≠ 0; at t = 0 x₁ = 0: 1-dim. **Dims (2, 2, 1,
2, 2) — the SILENT 2→1 DIM FLIP** (I4's pattern, one level
up, silent because the deeper nodes fire — the (λ13)
phrase). SILENT: no jump (m(0) = 0).

BRANCH_B (pin σB — the ROW-CARRIER branch): slice {x₁ =
t/(1−t)}, anchor (t/(1−t), 0, t), frame ((0,1,0),(0,0,1))
(x₂ = v, x₃ = t + w free). Entries: −A (restricted: t² −
(1−t)w), R (CONST t²/(1−t), grad 0), box.
- t ≠ 0: R live: margin = min(max_w(t² − (1−t)w), t²/(1−t))
  = t²/(1−t) (R caps: t² + (1−t)(2+t) ≥ t²/(1−t) at every
  grid t; box compatible: w ≤ −t³/(1−t)² suffices).
- t = 0: R VACUOUS (grad 0 ∧ const 0 on the slice) —
  DROPPED. Kept: −A = −w, the box slacks. Margin = max over
  v, w ∈ [−2, 2] of min(−w, 2+w, 2−w, 2+v, 2−v, 2, 2):
  the −A ∧ box-floor tent −w = 2+w at w = −1 (x₃ = −1),
  value 1, attained on the segment v ∈ [−1, 1], w = −1.
**Margins (1/6, 1/20, 1, 1/12, 1/2)** — **THE W-JUMP 1 →
t²/(1−t): FIRES AT DEPTH 1.** One-sided slopes (1 −
t²/(1−t))/|t| = (5/3, 19/5, ·, 11/3, 1) → ∞. Dim: {x₁ =
t/(1−t)} ∩ {x₃ ≤ t/(1−t)} ∩ {x₁ ≥ t} ∩ box: 2-dim at t ≠ 0
AND at t = 0 ({x₁ = 0, x₃ ≤ 0}: the piece again). **Dims
(2, 2, 2, 2, 2) — NO dim flip: the firing node flips
nothing** (the W-jump alone fires it).

THE MECHANISM (the unit's structural finding): the (β)'s
depth-1 protection on the carrier branch lives ENTIRELY in
the coincident row; pinning the carrier strips it (vacuity
at θ₀) and the single-wall structure has NO second wall to
cross the slack entry — the θ₀ tent runs to the box floor.
P3/C3/Z′ have a second live wall at θ₀ on every branch:
re-derived by hand, their carrier-branch (pin-B) θ₀
margins are 0 — P3: slice {x₁ = 0}, kept −A = −x₃, F = x₃
(R = x₁ vacuous): the −A ∧ F tent at 0; C3: kept −A, F,
G₂ = x₂: the −A ∧ F tent at 0; Z′: kept −A = −x₂, F = x₂:
tent at 0. **The depth-1 carrier-branch firing is UNIQUE to
the row-riding single-wall structure.**

CHILD (pin both, under branch_A: stack [A, B]): slice {x₁ =
x₃ = t/(1−t)}, anchor (t/(1−t), 0, t/(1−t)), frame
((0,1,0),). Entries: R (const t²/(1−t)), box; σA, σB
vacuous on the slice at every t.
- t ≠ 0: margin = min(t²/(1−t), max_v box) = t²/(1−t) (the
  line's box slacks ≥ 1 ≥ cap at every grid t).
- t = 0: R vacuous: kept = BOX3 only: margin = max min(2,
  2+v, 2−v) = 2 (the box-only margin, Z′-R9's case).
**Margins (1/6, 1/20, 2, 1/12, 1/2) — P3-5/Z′-R9 VERBATIM;
the DOUBLE-VACUITY JUMP 2 → t²/(1−t), slopes (11/3, 39/5,
23/3, 3): fires at depth 2 — the REDUNDANT BACKSTOP** (the
depth-1 carrier-branch firing already catches the walk; the
(λ24) D4 precedent: both GAP A instances fired at depth 1
with the leaf W-jumps as redundant backstops). Dims: the
line x₂ free at every t: **(1, 1, 1, 1, 1) constant — no
dim flip at the backstop node** (the P3-5 phrase).

CONSEQUENCE (the census): **the (β)-REAL census {P3, C3,
D15} is COMPLETE-HARMLESS at depth ≤ 2 — every clean matrix
(β) at d = 3 fires in its own walk by depth 2 — AND the
firing depths SPLIT: P3/C3 at depth 2 (the child
double-vacuity jump; their branches silent), D15 at depth 1
(the carrier-branch W-jump; its child a backstop).** The
firing depth tracks the WALL MULTIPLICITY: two walls → the
θ₀ crossing keeps the branch margins at 0 (depth 2); one
coincident wall → the carrier branch exposes the θ₀ tent
(depth 1). The row-riding (β) — the stratum the (λ35)
exclusion left as the only dim-2 escape — is caught
EARLIEST of all.

## 3. Passes (honest log)

PASS 1 (2026-11-19, pre-code-read): all four margins derived
(two-hand on branch_B: the θ₀ tent 1 and the R-cap
t²/(1−t) both by direct LP reasoning on the slice); the
child and branch_A margins matched the P3-4/P3-5 frozen
tables by inspection. Pass-1 ERRORS, caught in pass 2: (a)
dims computed as ARGMAX dims (gave branch_A (1,1,1,1,1))
— the registered dim is the FEASIBLE-SET dim (probe-16
source: dim_of over the σ±-pinned entries); corrected to
(2,2,1,2,2) and root (3,3,2,3,3); (b) a mid-pass misreading
of node_margin_box (box-as-domain-only) briefly gave
branch_B m(0) = 2; the source shows BOX3 IN the entries
list — the box floor x₃ + 2 IS an entry — restoring m(0) =
1 (the pass-1 value; the tent −A ∧ (x₃+2) at x₃ = −1).
PASS 2 (2026-11-19, source-exact): every table re-derived
under the loaded conventions; the conventions themselves
validated against all four frozen probe-16 tables (§1);
branch_B m(0) = 1 re-derived twice (the segment of
attainers v ∈ [−1,1], w = −1 checked: min(−(−1), 2−1, 2−1,
2, 2) = 1 ✓, and the bound: −w ∧ (2+w) ≤ 1 everywhere on
the slice ✓). The two passes AGREE on every margin; pass 2
corrects the dims; no unsettled items remain at draft.

## 4. Probe 39 (registration plan; static count pre-run)

File math/m007_sidefree_probe39.py; output …-output.txt;
TS = (−1/2, −1/4, 0, 1/4, 1/2); exact Fractions; the
probe-16 core reused (lp_max, frame_ok, dim_of,
node_margin_box, root_s3) — no new machinery. Parts and
CHECK COUNT (recounted from the plan below, the probe-37/38
lesson):

- D15-1 root: s per t (5) + root dim per t (5) = 10
- D15-2 branch_A: frame per t (5) + dim per t (5) + margin
  per t (5) = 15
- D15-3 branch_B: frame per t (5) + dim per t (5) + margin
  per t (5) = 15
- D15-4 child: frame per t (5) + dim per t (5) + margin per
  t (5) = 15
- D15-5 vacuity census: branch_B R-vacuity per t (5) +
  child R-vacuity per t (5) = 10
- D15-6 mechanism/jump/census (t-fixed):
  the θ₀ tent attainer min(−A, box-slacks) at (0, 0, −1)
  = 1 (1); the jump strict per t ≠ 0: m_B(0) > m_B(t) (4);
  branch_B slopes at ±1/4: 11/3, 19/5 (2); child slopes at
  ±1/4: 23/3, 39/5 (2); the census: P3 branch_B frame (1)
  + P3 branch_B m(0) = 0 (1); C3 branch_B frame (1) + C3
  branch_B m(0) = 0 (1) = 13
TOTAL: 78 checks. LP cost (static): root 9-constraint
4-var (C(9,4) = 126) × 5; branch margins 12-constraint
3-var (C(12,3) = 220) × 12 (10 D15 + P3/C3 census); child
9-constraint 2-var (C(9,2) = 36) × 5; dims via dim_pts —
all CPU-trivial.

PREDICTIONS (pre-registered, the tables of §2): root s
(1/4, 1/16, 0, 1/16, 1/4), dims (3,3,2,3,3); branch_A dims
(2,2,1,2,2), margins (1/10, 1/36, 0, 1/28, 1/6); branch_B
dims (2,2,2,2,2), margins (1/6, 1/20, 1, 1/12, 1/2); child
dims (1,1,1,1,1), margins (1/6, 1/20, 2, 1/12, 1/2);
branch_B R-vacuous iff t = 0; child R-vacuous iff t = 0;
the tent attainer value 1; the jump strict at all four
t ≠ 0; slopes 11/3 (branch_B, 1/4), 19/5 (branch_B, −1/4),
23/3 (child, 1/4), 39/5 (child, −1/4); P3/C3 branch_B
m(0) = 0 each.

FAILURE HANDLING: any FAIL → preserve verbatim (-runN-FAILED
/ -runN-CRASH), diagnose, correct with a dated (p39-k) note,
re-run; never edit a prediction silently.

Post-run note (added after the run): the registered
probe 39 ran 78/78 FIRST-RUN CLEAN (the static count 78
recomputed at code-write matched the draft: 65 per-t + 9
fixed + 4 census; no crash files). The predictions all
stood: root dims (3,3,2,3,3); branch_A dims (2,2,1,2,2)
margins (1/10, 1/36, 0, 1/28, 1/6); branch_B dims
(2,2,2,2,2) margins (1/6, 1/20, 1, 1/12, 1/2) — the
W-JUMP; the child dims (1,1,1,1,1) margins (1/6, 1/20, 2,
1/12, 1/2); the vacuity calls (R vacuous ⟺ t = 0 on
branch_B and the child); the tent attainer 1; the jump
strict; the slopes 11/3, 19/5, 23/3, 39/5; P3/C3
carrier-branch θ₀ margins 0. The second hand
(ses_e0db697b1ffeqeNpRk16bwvyLI) was ALIVE — the first
alive launch in twelve — and had independently confirmed
every table BEFORE the run (its root-dim ambiguity
resolved by the probe-16 source). Records: M007 addendum
29; STATE finding 88; CRITIC-PROTOCOL unit 36; the cycles
bracket. The pass-1 dim error stands recorded as design
catch 21 (tally TWENTY-ONE).
