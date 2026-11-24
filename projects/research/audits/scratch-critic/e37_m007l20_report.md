# E37 / M007 λ20 audit report — VERDICT: PASS (325/325 MATCH)

Fresh independent recomputation of the (λ20) (ν)-test family
D4(ν; c₀) claims (math/notes/M007-wall-taxonomy.md §6.7, addendum
12; probe math/m007_sidefree_probe22.py).

## Verdict

**PASS.** Run-2 of the recompute script: **325 MATCH, 0
MISMATCH** (`e37-run2.txt`), exit 0. Every registered table — all
four c₀ columns × five t values: 140 walk-node margins, 140
dims, 20 branch_B second-method cross-checks — plus the branch_A
Cramer identities at all 8 (c₀, t>0), the two cancellation
determinants with B₁ = −(2+c₀) at all four c₀ (both nonzero at
c₀=−2: +2 and −2), the c₀=−2 Cramer-candidate box-infeasibility
with the ridge and corner witnesses, the (p22-1) branch_B
min-law min(J/(2+t), 1−t) with the regime boundary
t* = 2/(3+c₀) = 2/5 (verified to lie strictly between the grid
points 1/4 and 1/2, with both tents equal to 3/5 there), the
order-signature ratios (J-nodes order 2, J_F/branch_B order 1 at
c₀=−2), and the c₀=0 regression against (λ19)/D4 — reproduced
exactly from the family definition with a from-scratch
exact-Fraction implementation.

## PROVENANCE (honest — a recorded deviation)

This chunk was launched ONCE as a fresh-context subagent per the
E36 standing protocol (ONE launch, then immediate fallback, no
relaunch loops); the attempt (ses_e0e865e21ffeaLK3Qt9Azbs1ts)
completed with no text response and wrote NO file at all — the
E34/E36 silent-death mode again. The main agent then executed
the chunk IMMEDIATELY with a fresh implementation:
`e37_recompute.py` — stdlib only (fractions, itertools), NO
imports from any math/m007_sidefree_probe*.py; the LP, dim,
vacuity, and determinant routines written from scratch. The
main-agent provenance deviation stands recorded (E34/E36
precedent); a fresh-context re-audit of (λ20) joins the
low-priority queue beside (λ17)/(λ19).

Independence caveat (same as E36's, stated plainly): the main
agent registered the (λ20) tables this same session, so the law
tables were known to the implementer. The chunk's evidentiary
value is the INDEPENDENT CODE PATH: a different LP architecture
(the probe works slice-restricted via helper modules; this
recompute runs a 4-variable (x, v) vertex-enumeration LP in
x-space with pins as two-sided domain rows and the walls as pure
entries), a different dim method (affine hull of the enumerated
vertex set, vs the probe's helper), and an independent second
method for branch_B (a 2-variable (w, v) enumeration on the
line) agreeing with the 4-var engine at all 20 grid points.

## Method

- **Margins**: exact 4-variable (x₁, x₂, x₃, v) vertex-
  enumeration LP. Rows: entry (g_i(x) − v ≥ 0), pin (±p ≥ 0),
  domain (h ≥ 0). All C(rows, 4) subsets solved exactly
  (nonsingular ones), feasibility-checked, max v taken.
  Completeness: the domain is bounded (box rows always present),
  so the max face of Q = {x ∈ P, v ≤ g_i(x)} is a polytope; its
  vertices are vertices of Q with active rank 4, hence each is
  found by some nonsingular 4-subset; no feasible vertex ⟺ P
  empty ⟹ None. The ROOT uses the region walls F, G as DOMAIN
  rows (the registered convention); every walk node uses the
  walls as pure ENTRIES with the box as domain.
- **Vacuity**: entries identically zero on the pinned slice are
  DROPPED (all k). Implemented as an exact span test: g is
  vacuous ⟺ g lies in the linear span of the pin forms (exact
  for this family: independent pins, nonempty slice). At k=0
  this coincides with the evaluation-drop (a form vanishing at
  the pinned point is in the 3-pin span).
- **Dims**: the locus {pins = 0, entries ≥ 0} is bounded; dim =
  affine rank of the enumerated vertex set (affine hull of a
  bounded polytope = span of its vertices); empty ⟹ None.
- **Leaf (k=0) margins**: pin-solve, drop 0-valued entries,
  keep negatives, min of the kept.
- **Second branch_B method**: 2-variable (w, v) enumeration on
  the line x(w) = (−2+tc₀/2+tw/2, ·, −2+w), same conventions.

## Run history (all preserved, none deleted)

- **run-1 (BUGGED, preserved `e37-run1-BUGGED.txt`)**: 317
  MATCH, 8 MISMATCH — all eight at branch_B t=0 (all four c₀,
  both methods): computed 0, registered 1. Single root cause:
  the recompute had NOT implemented the registered vacuity
  drop for k ≥ 1 (the ride entries x₁+2 = x₂+2 ≡ 0 on the line
  at t=0 were kept in the min, forcing 0; the registered
  convention drops them, and the (F,G) interior tent at w=1
  gives 1 — the (λ19) D4-5/D4-6 census, machine-verified twice
  before). NOTE: this is the E36 lesson recurring from the
  auditor's side — the registered CONVENTIONS (walls as
  entries; vacuous entries dropped at every k) are load-
  bearing and must be carried exactly; the E36 chunk's own
  run-2 failed on a row-sign, this chunk's run-1 on a
  vacuity. Both were auditor-side convention bugs, caught by
  the comparison and fixed before any law judgment. The
  registered (λ20) values needed NO correction.
- **run-2 (FINAL, `e37-run2.txt`)**: 325 MATCH, 0 MISMATCH,
  exit 0. ~5 s CPU, pure stdlib, deterministic.

## Per-section results

- **(a) Tables**: 140 margins + 140 dims + 20 second-method —
  ALL MATCH, including every None (empty-domain) entry: root
  down at c₀=2, root up at c₀=−2, branch_A down at c₀=2 /
  up at c₀=−2, branch_B down at c₀=2 / up at c₀=−2, N_F down
  all c₀, N_F up at c₀ ∈ {−1,−2}, N_G down at c₀=−2, N_G up
  at c₀=−2, the leaf dims per column — the dim-None vs
  margin-defined distinction (D2 lesson) reproduced at every
  instance.
- **(b) Cramer identity**: D = −(3+t), N = t²−(2+c₀)t = −J at
  all 8 (c₀, t>0) — MATCH (the jet IS the Cramer numerator).
- **(c) Cancellation dets**: det[u⁰,s⁰,rhs¹] = −c₀ and
  det[u⁰,s¹,rhs⁰] = −2 at all four c₀; sum = −(2+c₀); at
  c₀=−2 both nonzero (+2, −2) — MATCH (the registered
  CANCELLATION is real algebraically).
- **(d) c₀=−2 witnesses**: the Cramer candidate v = J/(3+t) <
  0 with its tie point outside the box (x₁+2 = v < 0); the
  ridge x = (−2,−2,s*−2), s* = (2+t)/(1+t), with B = G =
  J/(1+t) and all other entries above; the branch_B corner
  x = (−2,−2,0) with G = −t; the tent w* = 4/(2+t) < 2 — all
  MATCH at both t.
- **(e) The (p22-1) min-law**: BM = min(J/(2+t), 1−t) for
  c₀ ∈ {0,2,−1} at both t>0; the boundary t* = 2/5 ∈ (1/4,
  1/2) with both tents equal (3/5) there — MATCH, and the
  regime switch independently confirmed by BOTH methods (the
  4-var engine and the line enumeration).
- **(f) Order signature at c₀=−2**: root/t² = −1,
  branch_A/t² = −1/(1+t), N_G/t² = −1, LEAF_G/t² = −1/2 (the
  J-nodes order 2); N_F/t = t−2, LEAF_F/t = (t−2)/2,
  branch_B/t = −1 (order 1) — MATCH at both t.
- **(g) c₀=0 regression**: the recomputed c₀=0 column equals
  (λ19)/D4 — MATCH (the 7 registered spot values plus the
  full column via the tables).

## Tally

- Table comparisons: 300 MATCH, 0 MISMATCH.
- Algebra + witnesses + laws: 25 MATCH, 0 MISMATCH.
- **TOTAL: 325 MATCH, 0 MISMATCH — VERDICT: ALL MATCH.**

Recompute chunks this session: E29–E37 ALL PASS. Main-agent
provenance entries: E34, E36, E37 (all with recorded
deviations + fresh-context re-audits queued low-priority).
