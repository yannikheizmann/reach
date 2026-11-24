# PREREGISTRATION FB-P6 — the Wall–Carrier Law, THIRD direction (outw[0] output weight, 30-net cohort)

**Registered 2026-11-20 (window 8), BEFORE any registered run.**
Probe status (pre-prereg, first-hand, this window + window 7):
nets k=1..3, full event enumeration + augmented-grid scan over
[−6, 6] — **16/16 jumps explained; every wall at a predicted
event; every wall-only mech fits the conditional attachment map
below (machine-checked, including the k=2/−11/4 big-only vs
k=1/11/12 both-globs contrast)**.  No post-hoc rescue.

## The claim under test (one-sided, same form as FB-P4/P5)

For the 30 frozen cohort nets (exp-028 random_net(k); here we
SWEEP o = outw[0], the output weight of z₀; u = outw[1], W1, b₁,
W2, b₂ all fixed per net): **every jump of the canonical pruned
tropical type sits at a predicted carrier event, and every
jumping mech part attaches to a carrier event at that wall.**
Predicted events may be calm — not claimed otherwise.

In this direction ALL geometry is fixed (the z-arrangement, the
u-lines, the certified box's fixed-line contributions); only the
WEIGHTS move.  Observed wall structure (probe): every non-zero
wall is WALL-ONLY; o = 0 is a TRIPLE POINT (three distinct keys).

## The predicted event set E(net) (exact rationals)

Notation: o = outw[0] swept, u = outw[1] fixed; masked forms
z_j|s = (r_j|s, b_j|s); class weights: P = +outw over Jp(o),
Q = −outw over Jm(o), f = +outw over live(o); Jp/Jm membership
of row 0 flips with the sign of o (row 1: sign of u).

**ED0 (liveness / P-Q flip).** o = 0.  The only side-type wall:
row 0 leaves both sides; every P/Q/f structure re-sides.  A
TRIPLE POINT (left ≠ dead ≠ right ≠ left).  Attaches: ALL parts.

**ED2 (full difference-row degenerations).**  For each parent
s, class C ∈ {P,Q,f}, each distinct combo pair: the difference
row (both components linear in o) vanishes: 2 linear equations,
1 unknown; consistent → o*.  At o* the difference line VANISHES
({m ≥ m′} becomes constant-true/false: dominance flip) and the
certified box drops it (exclusion) while M has a pole around o*
(machine-verified at k=2/−11/4: M(±ε) ≈ 9.3·10⁷ vs M(o*) =
176/3).  Wall-only.  Attachments (conditional, machine-checked):
big_glob always; small_glob iff the degenerate form at o*
coincides with a same-class realized cell term at o* — the
registered DERIVATION: when the degenerating combo is
full-row-balanced at a (0,1)/(1,0)-type parent, the degenerate
constant c* = the (0,0)-cell term of the same class and matching
bits, by the identity  c* − Σβ_j w_j b₂[j] = b₁[i]·(Σ_j w_j
W2[j][i]) = b₁[i]·0 = 0  (i = the masked direction; holds when
the (0,0)-sign pattern of b₂ matches the combo bits — k=1: yes
→ both globs; k=2: b₂ < 0 → big only); survP/survQ of parent s
iff the per-parent surviving canon differs across ±ε.

**ED1 (single-component difference-row zeros).**  a₁(o)=0 xor
a₂(o)=0 (each linear): for P/Q lines these are M2-pole values
(|c/a_i| → ∞ around, skipped at): the certified box stretches
around the value and is finite at it, so at-infinity-winner
cells flip: wall-only candidates; f-class single-zeros are
calm (not in the certified collection; no half-plane flips).
NOTE: ED1-comp0 values coincide structurally with parallelism
against the vertical level-1 kink line (see ED3).  Attachments:
big_glob; surv of the affected parent iff per-parent surv
differs across ±ε.

**ED3 (parallelism of collected certified-box lines).**  det =
0 for pairs among: level-1 kink lines (fixed), live z-form
lines (fixed), P/Q difference lines (moving).  At det = 0 the
far-quadrant cell of the pair vanishes exactly AT the value
(wall-only).  Fixed-vs-moving: LINEAR.  Moving-vs-moving:
QUADRATIC — rational roots only (exact integer-sqrt test);
IRRATIONAL roots are provably scan-invisible (a wall-only point
at an irrational o cannot lie on any rational grid point, and
its flanking grid keys are equal, so no jump interval arises:
K1 is unaffected — registered argument).  Attachments: as ED1.

**ED4 (cross-parent realized cell-term coincidences).**  The
glue pools realized cells ACROSS parents; a term equality
between cells of different parents (same class) is a glue event
at its own value: 3 linear conditions (row_x, row_y, bias), 1
unknown; consistent → o*.  Same-parent pairs are the ED2
biasdiff = 0 sub-case (subsumed).  Realized combos are
o-independent within each sign region (the z-arrangement is
fixed) — enumerated per region.  Attachments: the class's glue
components (small_glob + big_glob); conditional surv as above.

## Wall types and the adjudication criteria (pre-committed)

- **Side-type** w: canon(w−ε) ≠ canon(w+ε), ε = 2⁻²⁰.
- **Wall-only** w: canon(w) ≠ canon(w−ε) AND canon(w) ≠
  canon(w+ε) (sides may be equal or not).
- **Scan grid (MANDATORY augmentation)**: uniform 1/16 over
  [−6, 6] UNION all predicted in-range event values.  Reason
  (registered): wall-only points between grid points are
  scan-INVISIBLE (equal flanking keys); every predicted event
  must be a grid point.  Window 7's 1/16-only scan missed
  k=1's 11/12 and k=3's −14/15, −1/12 exactly this way.
- **K1 (no unexplained walls).**  A jump interval (a, b) is
  RESOLVED iff for its confirmed walls w₁ < … < w_m (candidates
  = predicted events in [a, b]): canon(a) = canon(w₁−ε) unless
  a is itself a confirmed wall; canon(wᵢ+ε) = canon(wᵢ₊₁−ε) for
  consecutive interior walls; canon(w_m+ε) = canon(b) unless b
  is itself a confirmed wall.  Any unresolved interval → K1
  FIRES.
- **K2 (mech attachment).**  For each jump interval: the mech
  (at-wall vs side diffs for wall-only walls; side-vs-side for
  side-type) must be ⊆ the union of attachments of its
  confirmed walls, with the conditional attachments
  machine-checked as specified above.  Else K2 FIRES.
- Verdict: 30/30 nets, all intervals resolved (K1), all mechs
  attached (K2) → the third-direction law holds at the
  registered scope.  Any firing → REFUTED/SCOPED by exactly the
  failing net/interval, recorded verbatim, no rescue.

## Cost (honest)

30 nets × (≈207 scan keys + ≈42 flip keys) ≈ 7,500 canonical-key
computations; near-pole keys carry M ~ 10⁷–10⁸ (slower); probe
throughput suggests 25–45 min CPU-only, exact Fractions.

## Two-hands / provenance

Designer: this prereg + the two-window probe chain (window 7:
coarse+fine scans, the −11/4 discovery; window 8: the full
enumerator, the M-pole mechanism, the (0,0)-cell structural
identity, ED4, all machine-verified on k=1..3).  Executor:
first-hand script importing frozen exp-026/028 machinery
unmodified + the class-10 cache guardrail.  Second hand: (λ72)
— re-derive the ED taxonomy (especially the certificate/pole
arguments and the scan-invisibility proof for irrational
wall-only points), re-run, and adversarially examine the
CONDITIONAL attachment map (is the small_glob condition
principled?  could it silently absorb unexplained small-box
jumps?  test: the condition is an exact form-equality check at
o*, not a catch-all).
