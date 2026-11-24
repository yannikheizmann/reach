# M007 §6.7 — probe 26 design draft (FIRST PASS, pre-registration)

**Status: FIRST PASS ONLY.** Nothing on this page is registered,
twice-derived, or machine-run. Per the standing discipline:
a SECOND independent hand derivation of every claim below is
required BEFORE any probe is written or registered; the frozen
tables have not been consulted beyond what is cited. Dated
2026-11-19, session 25, after E39–E41 (the chunk queue empty).

## Target

The T1-assembly residues needing machine specimens (addendum 16,
Part D residues): (r2) the V = 0 hosted wall-peel child (the
window argument gives no firing; the route passes to the leaf
trichotomy); the not-hosted dim(θ₀) = 0 T1 child (the
(λ15)(c1)/(c2) vertex route); (r1) the stay-hosted side (no
window; realizability open).

## The (r2) specimen — family D5 (FIRST PASS hand derivation)

**Family D5(ν; c₀)** := D4(ν; c₀) with G replaced by
  G′ = −x₃ − 2 − t        (σ+1; one-parameter; box [−2,2]³),
keeping A = x₁−x₂, B = −x₁−x₂−4+t(x₃+2)+c₀t, F = x₃+2−t, and
the D4 walk frames (branch_A k=2 pins {A}, entries {B, F, G′};
branch_B k=1 pins {A, B}, entries {F, G′} + box; leaves pin
{A, B, F} / {A, B, G′}).

**Claim 1 (the child is hosted with V = 0).** At t = 0 the
branch_B θ₀-slice is the D4 edge line x = (−2,−2,−2+w)
(edge-hosted: x₁+2 ≡ x₂+2 ≡ 0, both dropped). The kept tent:
F = w, G′ = −w, 2−x₁ ≡ 4, x₃+2 = w, 2−x₃ = 4−w over w ∈ [0,4]:
max min(w, −w, 4, 4−w) = 0 at w = 0. So **V = t_C(0) = 0**
(vs V = 1 on D4 — the G′ flip moves the tent top from +1 to 0).

**Claim 2 (the child is QUIET on both sides — the (r2)
signature).** At c₀ = 0, t < 0: the box domain collapses to
w = 0 (x₁+2 = (t/2)w ≥ 0 ∧ x₃+2 = w ≥ 0), the pointwise-0
slacks cap: m = 0 = V. At t > 0: G′ = −w−t ≤ −t < 0 on the
whole domain [0,4], so m = −t (attained at w = 0). Relative
slopes: |m−V|/|t| = 0 (down) and 1 (up) — BOUNDED: **the child
does not fire at θ₀ on either side.** (The window lemma's V > 0
hypothesis is exactly what fails.)

**Claim 3 (both leaves fire — the leaf-trichotomy route).**
- LEAF_F′ (pins A, B, F; pinned point (t²/2−2, ·, t−2) at c₀=0):
  at t = 0 the point is p* = (−2,−2,−2), the co-vanishing
  entries G′ = x₁+2 = x₂+2 = x₃+2 = 0 all DROPPED (value-based
  k=0 drops), the kept min = 4 (the three 2−x_j). At t < 0 the
  re-bound slack x₃+2 = t < 0 is KEPT and caps: **m = t** — the
  W-jump 4 → t, |m−4|/|t| = (4−t)/|t| → ∞: FIRES.
- LEAF_G′ (pins A, B, G′; pinned point (−t²/2−2, ·, −2−t)):
  at t = 0: p* again, kept min = 4. At t < 0: the re-bound
  slack x₁+2 = −t²/2 < 0 caps: **m = −t²/2** — the W-jump
  4 → −t²/2, |m−4|/|t| ≈ 4/|t| → ∞: FIRES.
So the (r2) route is realized END-TO-END: the hosted child quiet
(V = 0), the firing passes to the leaf generation via the
re-bound-slack W-jumps — the leaf trichotomy's "fires" arm on
both leaves (no pinned-inert arm here).

**Honest caveats (to settle at twice-derivation).**
1. G′ = −x₃−2−t has the σ+1 region condition x₃ ≤ −2−t: the
   walk's REGIONS are mostly dead for t > 0. Per the D2-lesson
   the MARGINS remain defined (the LP domain is slice∩box); but
   the parent-side T1 hypotheses (m_N(0) = 0 at p*, dim R_N not
   locally constant, point/death sides) must be re-verified on
   D5-branch_A by hand before registration — the branch_A entry
   list changes to {B, F, G′} and its hand table must be
   re-derived (do NOT assume the (λ23) table transfers).
2. The corner identity: B = c₀t + t(x₃+2) − 2(u+2) is
   G-independent, so the (λ23) machinery re-applies verbatim to
   the B/F interactions; the G′ rows are the only new data.
3. Whether D5-branch_A itself fires at θ₀ (and at which cells)
   is a separate hand-table question — the specimen's load-
   bearing content is the CHILD quietness + the leaf routes.

## The not-hosted dim(θ₀)=0 child ((λ15)(c1)/(c2) route) — OPEN

Needed: a k=1 child whose θ₀-region is a POINT achieved by
transversal ENTRY constraints (a two-sided entry pin in the box
interior — no box slack identically 0 on the slice), so the
box-strict persisting witness EXISTS and the I4-style route
applies. Sketch (unverified): a child with entries e₁ = w,
e₂ = −w (σ-signed) + a third live entry, slice a box-interior
line: the θ₀-region {0} from e₁ ∧ e₂, no slack ≡ 0. Whether
this is realizable inside the clean one-parameter matrix class
with a genuine k=2 parent above it is the design question.

## The stay-hosted side (r1) — OPEN (realizability)

s_{σt} ≡ 0 on a side slice needs the w-coefficient b(σt) = 0:
on the D4/D5 rides b(t) = t/2 ≠ 0 for t ≠ 0 — the machine rides
always peel. A stay-hosted side seems to require a slack that
is slice-constant on BOTH θ₀ and the side (the slice lying in a
box face for all small t) — i.e., a hosting that is not a
one-parameter peel at all. If unrealizable in the clean class,
(r1) should be discharged by a structural argument instead of a
specimen (candidate: b(t) ≡ 0 forces the slack out of the entry
list on every slice, making the "hosting" vacuous — to be
examined at the design pass).

## Next

1. SECOND independent hand pass on D5 (Claims 1–3 + the
   branch_A hand table + the parent hypotheses), then the probe
   26 registration (pre-registered laws, exact grid, the child
   quietness + the two leaf W-jumps as the headline laws).
2. The (c1)/(c2)-route specimen design pass.
3. The (r1) realizability question (specimen vs structural
   discharge).

---

# SECOND PASS (2026-11-19, same session, later; still pre-registration)

**Status: pass 2 of the twice-hand-derivation discipline.** All
pass-1 claims re-derived independently and CONFIRMED; the
derivation then EXTENDED to the full c₀ grid and all six walk
nodes. The new material below is ONCE-derived (pass 2 only) and
still needs the method-distinct pass 3 before registration.

## Pass-1 confirmations

Claims 1–3 all reproduce: V = t_C(0) = 0 (the kept tent
min(w, −w, 4, 4−w) tops at 0 at w = 0); the child quiet at c₀=0
(down: the domain collapses to w = 0, m = 0 = V; up: G′ = −w−t ≤
−t caps, m = −t); LEAF_F′ = (t, 4, −2t) and LEAF_G′ = (−t²/2, 4,
−2t) at c₀=0 — both leaves FIRE (W-jumps 4 → t and 4 → −t²/2).

## The structural key for pass 3

**G′ = G − 2**: D4's G = 2−t−s vs D5's G′ = −t−s. So D5 = D4
with the G-row shifted by the constant −2. Pass 3 (the second
independent derivation of everything below) can therefore run by
the SHIFT METHOD: re-derive every D5 balance from the D4 closed
forms by tracking how the −2 shift changes which entry pairs bind
— a genuinely different route from pass 2's direct slice algebra.

## Pass-2 derivations (once-derived; all in the auditor (q, s)
## frame, q = x₁+2, s = x₃+2 ∈ [0,4]²)

**branch_A** (pins {A}; entries B = c₀t+ts−2q, F = s−t,
G′ = −s−t, q, 4−q, s, 4−s):
- θ₀: m = 0 at ALL c₀ (the c₀t term dies; the point p* =
  (q,s) = (0,0) = (−2,−2,−2) attains: B = 0, F = 0, G′ = 0 —
  ALL THREE matrix entries active at p*, vs D4's {B, F}).
- UP (t>0): G′ = −s−t ≤ −t caps. Attainable iff B = c₀t−2q ≥ −t
  has a solution (s = 0 forced): c₀ ∈ {−1, 0, 2}: **m = −t**;
  c₀ = −2: the B/G′ balance at (q,s) = (0, t/(1+t)):
  **m = −t(2+t)/(1+t)** (e.g. −9/20 at t = 1/4).
- DOWN (t<0): B ≤ c₀t+ts ≤ c₀t (ts ≤ 0). c₀ ∈ {0, 2}: **m = c₀t**
  (B caps; attained at the corner (0,0); c₀=0 gives 0). c₀ = −1:
  the TRIPLE balance B = q = s = c₀t/(3−t) (e.g. 1/7 at t=−1/2)
  — the D4 release law reappears. c₀ = −2: the triple point is
  blocked by G′ (3/14 < 2/7), the s/G′ balance binds:
  **m = −t/2**. Crossover at c₀ = −(3−t)/2 (≈ −1.75 on the
  grid): the triple for c₀ above it, the s/G′ balance below.
- QUIET at every c₀ (all side limits → m(0) = 0 with bounded
  relative slopes: 1, 1, 1, (2+t)/(1+t); and 0, |c₀|·... c₀=2:
  slope 2, c₀=0: 0, c₀=−1: |c₀|/(3−t) → 1/3, c₀=−2: 1/2).
- Region dims at c₀=0: **(0, 0, 0, None, None)** — down: the
  point (B = ts−2q ≥ 0 with t < 0 forces q = 0, s = 0); θ₀: the
  point (B = −2q ≥ 0 ∧ q ≥ 0 ⟹ q = 0; G′ = −s ≥ 0 ⟹ s = 0);
  up: death (G′ = −s−t ≥ 0 needs s ≤ −t < 0). So the
  child-trace hypotheses HOLD at D5-branch_A: m(0) = 0 at p*,
  a POINT side (down), a DEATH side (up), dim non-constant —
  and (by the lemma, since N has a death side) every active-e
  child flips: C_B, C_F, C_G′ (all three matrix entries are
  active at p*).

**branch_B** (pins {A, B}; entries F = w−t, G′ = −w−t, the
slacks; x₁+2 = (t/2)(c₀+w)):
- V = 0 at ALL c₀ (c₀-independent at t = 0).
- UP: **m = −t at ALL c₀** (G′ = −w−t ≤ −t caps; attained at
  w = 0; the x₁+2 = c₀t/2 ≥ −t and 2−x₁ checks all pass on the
  grid).
- DOWN: c₀ = 0: **0** (the domain collapses to w = 0);
  c₀ = 2: **None** (w ≤ −c₀ = −2 < 0 vs w ≥ 0: empty);
  c₀ = −1: **c₀t/(2−t)** (the x₁+2-ride vs x₃+2 balance — the
  D4 down law verbatim; e.g. 1/5 at t = −1/2); c₀ = −2:
  **−t/2** (the x₃+2 vs G′ balance at w = −t/2; e.g. 1/4 at
  t = −1/2 — the ride no longer binds first).
- QUIET at every c₀ (slopes 0/1, —, 1/2, 1/2): **the V = 0 ⟹
  no-firing law holds machine-wide.** This is the (r2) core.

**N_F** (pins {A, F}; slice x₃ = t−2; entries B = −2q+4+t²+c₀t,
G′ = −2t (CONST), q, 4−q, x₃+2 = t (CONST), 4−t):

> **[CORRECTED 2026-11-19, pass 3 — DESIGN-CATCH No. 20.** The
> B-row above is WRONG (a u→q transformation slip: −2u−4 in slack
> coords q = u+2 is **−2q**, not −2q+4). Correct:
> **B = −2q+t²+c₀t**; the θ₀ tent is max min(−2q, q, 4−q, 4) =
> **0**, not 4/3; the table is **(None, 0, −2t)**; the "FIRES
> up" claim below is RETRACTED (|−2t−0|/t = 2: bounded: QUIET);
> the dim row is **(None, None, 0, None, None)**. See the PASS 3
> section for the governing derivation.**]
- **(None, 4/3, −2t) at ALL c₀.** Down: the const wall
  x₃+2 = t < 0 kills the domain. θ₀: G′ ≡ 0 and x₃+2 ≡ 0 both
  DROPPED (per-t-slice), the tent max min(4−2q, q, 4−q, 4) =
  4/3 at q = 4/3 (c₀-free). Up: G′ = −2t caps and is attained
  (B never binds on the grid: q ≤ (4+t²+t(c₀+2))/2 ≥ 0 ✓).
- **FIRES up**: |−2t − 4/3|/t → ∞ — the μ4p VACUITY-JUMP stratum
  (the const entry dropped at θ₀ re-binding on the side), the
  same firing class registered at all k by μ4p.
- Region dims at c₀=0: **(None, None, 1, None, None)** — the
  region is alive ONLY at θ₀ (G′ ≥ 0 ⟺ t ≤ 0 ∧ x₃+2 ≥ 0 ⟺
  t ≥ 0).

**N_G′** (pins {A, G′}; slice x₃ = −2−t; entries B =
−2q+4−t²+c₀t, F = −2t (CONST), x₃+2 = −t (CONST), q, 4−q, 4+t):

> **[CORRECTED 2026-11-19, pass 3 — DESIGN-CATCH No. 20 (same
> slip).** Correct B-row: **B = −2q−t²+c₀t**; θ₀ tent = **0**;
> table: up None (const wall), θ₀ 0, down **t(c₀−t)/3 at
> c₀ ∈ {−1, −2}** (the B-vs-q balance q = t(c₀−t)/3 ≥ 0) and
> **c₀t−t² at c₀ ∈ {0, 2}** (the corner, q = 0, B = c₀t−t² ≤ 0
> caps); all → 0: QUIET — the "FIRES down" claim below is
> RETRACTED; dim rows c₀-DEPENDENT (see the PASS 3 addendum):
> **(1, 1, 0, None, None) at c₀ ∈ {−1,−2};
> (None, None, 0, None, None) at c₀ ∈ {0,2}**. See PASS 3.]**
- **(−t, 4/3, None) at ALL c₀.** Up: the const wall x₃+2 = −t < 0
  kills the domain. θ₀: F ≡ 0 and x₃+2 ≡ 0 dropped, tent 4/3.
  Down: the x₃+2 = −t const caps at −t and is attained (the
  feasibility interval q ∈ [−t, (4−t²+t(c₀+1))/2] is nonempty on
  the grid: 4−t²+t(c₀+3) ≥ 0, worst c₀ = −2 ⟺ t²−t−4 ≤ 0 ✓).
- **FIRES down**: |−t − 4/3|/|t| → ∞ — the same stratum.
- Region dims at c₀=0: **(1, 1, None, None, None)**.

**LEAF_F′** (pins {A, B, F}; point (t(t+c₀)/2−2, ·, t−2)):
- **(t, 4, −2t) at ALL c₀.** Down: the re-bound slack x₃+2 = t
  caps (x₁+2 = t(t+c₀)/2 ≥ t on the grid since t+c₀ ≤ 2); θ₀:
  all co-vanishing entries dropped, kept min = 4; up: G′ = −2t
  caps (x₁+2 ≥ −2t since t+c₀ ≥ −4). FIRES both sides:
  4 → t and 4 → −2t.

**LEAF_G′** (pins {A, B, G′}; point (c₀t/2−t²/2−2, ·, −2−t)):
- **(t(c₀−t)/2, 4, −2t) at ALL c₀.** Down: the re-bound slack
  x₁+2 = t(c₀−t)/2 < 0 caps (at c₀=0: −t²/2 ✓ pass 1); θ₀: 4;
  up: F = −2t caps (below x₃+2 = −t). FIRES both sides.
  Region: alive ONLY at θ₀ (F ≥ 0 ∧ x₃+2 ≥ 0 need t ≤ 0, but
  then x₁+2 = t(c₀−t)/2 < 0 kills it; at t = 0 all three ≡ 0
  and the point is alive) — caught while writing the pass-2
  record; to re-verify at pass 3.

> **[CORRECTED 2026-11-19, at registration — DESIGN-CATCH No.
> 21.** The kill above holds only at c₀ > t: at c₀ ∈ {−1,−2}
> (c₀ ≤ t on the grid) x₁+2 = t(c₀−t)/2 > 0 and the down
> region is ALIVE (dim 0). Correct rows: c₀ ∈ {−1,−2}:
> (0,0,0,None,None); c₀ ∈ {0,2}: (None,None,0,None,None).]**

## The D5 firing picture at c₀=0 (the (r2) story, complete)

> **[REVISED 2026-11-19, pass 3:** the middle bullet below (the
> vacuity-jump sibling firings) is RETRACTED — an artifact of the
> +4 slip. The corrected picture is CLEANER: the ENTIRE k ≥ 1
> walk is quiet; only the leaves fire. See PASS 3.]**

- The T1 chain branch_A → branch_B is QUIET end-to-end (the
  parent: slopes 0/1; the hosted V=0 child: slopes 0/1) — the
  window lemma's V > 0 hypothesis fails exactly as designed.
- The sibling children N_F and N_G′ FIRE via the const-entry
  vacuity-jump stratum (the μ4p class — a k=1 firing that does
  NOT go through the wall-peel route at all).
- The leaf children of the quiet hosted child FIRE via the
  re-bound-slack W-jumps (the leaf-trichotomy route).
So D5 exhibits, on ONE family: the (r2) quiet-child route AND a
vacuity-jump firing at a sibling — both residues of the T1
assembly in one machine specimen.

## Discipline accounting and the pass-3 plan

- TWICE-derived (pass 1 + pass 2): the c₀=0 column of branch_B
  (V = 0; quiet; both margins) and both leaves.
- ONCE-derived (pass 2 only): the c₀ ≠ 0 extensions, branch_A
  (all cells), N_F/N_G′ (all c₀), the region-dim rows.
- PASS 3 (next unit, by the SHIFT METHOD G′ = G−2 against the
  frozen D4 closed forms — a different method from pass 2's
  direct algebra): re-derive every table above; then the probe
  26 registration (6 nodes × 20 cells; the pre-registered laws
  = these closed forms; margins via the E39-style exact LP +
  the μ2p-B generator; the firing/quietness classification per
  the E39-pinned conventions; dims via the E41 interval
  engine). No machine run before pass 3 lands.

---

# PASS 3 (2026-11-19, same session, later; still pre-registration)

**Status: the method-distinct second derivation.** Method: the
SHIFT G′ = G−2 read against the frozen D4 closed forms, plus an
LP-constraint view (list the candidate balances, check
attainability), plus direct 3-variable-form evaluations.
Different in flavor from pass 2's direct slice algebra.

## DESIGN-CATCH No. 20 (pass 3 against pass 2)

Pass 2's N_F and N_G′ rows carried a u→q transformation slip:
B = −2u−4+t²+c₀t on the u-line was written as −2q+4+t²+c₀t in
slack coords q = u+2; the correct transform is −2q+t²+c₀t (the
−2u−4 → −2q, the +4 cancels). Same slip at N_G′ (−2q−t²+c₀t,
not −2q+4−t²+c₀t). Consequences, corrected:

- **N_F = (None, 0, −2t) at ALL c₀** — QUIET. Down: the const
  wall x₃+2 = t < 0 kills the domain. θ₀: G′ ≡ 0 and x₃+2 ≡ 0
  dropped; the kept tent max min(−2q, q, 4−q, 4) has B = −2q ≤ 0
  capping: m = 0 at q = 0 (verified twice: direct u-form
  evaluation of B = −2u−4 on u ∈ [−2,2] — B ≤ 0 on the whole
  slice∩box, best at u = −2 where B = 0 = the u+2 slack; and the
  q-form tent). Up: G′ = −2t caps; attained at q = 0 since
  B(0) = t²+c₀t ≥ −2t ⟺ t(t+c₀+2) ≥ 0 ⟺ c₀ ≥ −2−t ✓ the whole
  grid (worst c₀=−2, t=1/2: t²−t = −1/4 ≥ −1 ✓).
- **N_G′ = (t(c₀−t)/3 [c₀ ∈ {−1,−2}] / c₀t−t² [c₀ ∈ {0,2}],
  0, None)** — QUIET (all side limits → 0, bounded slopes:
  (c₀−t)/3, −c₀+t). Up: the const wall x₃+2 = −t < 0 kills the
  domain. θ₀: F ≡ 0, x₃+2 ≡ 0 dropped, B = −2q caps: m = 0 at
  q = 0. Down: the B-vs-q balance −2q−t²+c₀t = q ⟹
  q = t(c₀−t)/3 (valid iff q ≥ 0 ⟺ c₀ ≤ t, and v = t(c₀−t)/3
  ≤ −t ⟺ c₀ ≥ t−3 ✓ grid); else (c₀ ∈ {0,2}) the corner q = 0
  with B = c₀t−t² ≤ 0 capping (B dec in q).
- **The pass-2 "const-entry vacuity-jump sibling firings" are
  RETRACTED** — artifacts of the +4 slip (a spurious θ₀ value
  4/3 instead of 0). Both siblings are quiet.
- Corrected dim rows at c₀=0: N_F **(None, None, 0, None,
  None)** (at θ₀ the region is B = −2q ≥ 0 ∧ q ≥ 0 ⟹ q = 0:
  the point; not dim 1); N_G′ **(1, 1, 0, None, None)** (down:
  q ∈ [0, −t²/2] at c₀=0 — hmm, B = −2q−t²+c₀t ≥ 0 ⟹ q ≤
  (c₀t−t²)/2: at c₀=0: q ≤ −t²/2·... sign: c₀t−t² = −t² < 0:
  q ≤ negative: EMPTY at c₀=0!! — see the re-derivation below;
  at c₀ ∈ {−1,−2}: q ≤ t(c₀−t)/2 > 0: dim 1).

## Pass-3 re-derivation of the N_G′ down region (correction 2)

Writing the correction above caught a SECOND slip (my own
region note): the down region at N_G′ is B ≥ 0 ∧ F ≥ 0 ∧
x₃+2 ≥ 0 ∧ q ≥ 0 ∧ 4−q ≥ 0 ∧ 2−x₃ ≥ 0, with F = −2t > 0 ✓,
x₃+2 = −t > 0 ✓ (t < 0), and B = −2q−t²+c₀t ≥ 0 ⟺
q ≤ (c₀t−t²)/2 = t(c₀−t)/2. At c₀ = 0: t(c₀−t)/2 = −t²/2 < 0
⟹ EMPTY — the region is DEAD down at c₀ ∈ {0, 2} (t(c₀−t)/2 =
t(2−t)/2 < 0 for t < 0·... t<0, 2−t>0: negative ✓ dead) and
ALIVE dim 1 at c₀ ∈ {−1, −2} (t(c₀−t)/2 = (−1/2)(−3/2)/2 = 3/8
> 0 at (−2,−1/2) ✓). So the corrected N_G′ dim row is
c₀-DEPENDENT: **(1, 1, 0, None, None) at c₀ ∈ {−1, −2};
(None, None, 0, None, None) at c₀ ∈ {0, 2}** (margin defined
per the D2-lesson regardless — the margin table above is
unchanged: the region-dead cells still carry the cap value
c₀t−t²).

## Pass-3 confirmations (pass-2 rows that STAND)

- **branch_A, all cells** ✓ (two methods agree): up c₀ ∈
  {−1,0,2}: m = −t (the G′-cap −t, attained at s = 0, q = 0
  since B = c₀t ≥ −t there); up c₀ = −2: m = −t(2+t)/(1+t)
  (the B/G′ crossing at q = 0, s = −t(1+c₀)/(1+t) = t/(1+t),
  with F = −t(2+c₀+t)/(1+t) = −t²/(1+t) safely above; e.g.
  −9/20 at t=1/4, −5/6 at t=1/2). Down c₀ ∈ {0,2}: m = c₀t
  (B ≤ c₀t caps, corner attains). Down c₀ = −1: m = c₀t/(3−t)
  (the triple B = q = s; G′ = |t|−s above it on the grid: the
  crossover c₀ = −(3+|t|)/2 ≈ −1.75). Down c₀ = −2: m = −t/2
  (the (s,G′) balance s = |t|/2; the triple blocked by G′;
  B-feasibility q ∈ [|t|/2·... 1/4, 5/16] ✓ at t=−1/2).
  θ₀: m = 0 at all c₀; dims at c₀=0 (0,0,0,None,None) ✓.
- **branch_B, all cells** ✓: up m = −t at ALL c₀ (G′-cap,
  attained at w = 0; x₁+2 = c₀t/2 ≥ −t ⟺ c₀ ≥ −2 ✓ grid —
  at c₀=−2 all three of F, G′, x₁+2 tie at −t). Down: c₀=0:
  0 (collapsed); c₀=2: None (w ≤ −c₀ < 0); c₀=−1: c₀t/(2−t)
  (the ride-vs-x₃+2 balance w = c₀t/(2−t), G′ = |t|−w above
  it: the crossover c₀ = −(2−t)/2 = −1.25); c₀=−2: −t/2 (the
  (w,G′) balance w = |t|/2, ride above it: 7/16 ≥ 1/4 ✓).
  V = 0 at all c₀ ✓; quiet machine-wide ✓ — the (r2) core.
- **Both leaves** ✓ (pass-2/1 rows carried no slip — they were
  solved directly in u): LEAF_F′ = (t, 4, −2t) at all c₀;
  LEAF_G′ = (t(c₀−t)/2, 4, −2t) at all c₀. Both FIRE via the
  re-bound-slack W-jumps 4 → O(t) / 4 → O(t²) — at every c₀.

## The corrected D5 firing picture at c₀=0

The ENTIRE k ≥ 1 walk is quiet — branch_A (0,0,−t),
branch_B (0,0,−t), N_F (None,0,−2t), N_G′ (−t²,0,None) —
and ONLY the leaf generation fires: LEAF_F′ (t,4,−2t) and
LEAF_G′ (−t²/2,4,−2t), both via W-jumps off the θ₀ value 4.
**This is a CLEANER (r2) specimen than pass 2 suggested**: the
hosted V = 0 child is quiet, its quietness propagates to the
whole sibling structure, and the firing passes entirely to the
leaf trichotomy.

## New law candidate: the vacuity re-bind NON-firing

At N_F the const entry G′ ≡ 0 at θ₀ re-binds to −2t on the up
side (a textbook μ4p vacuity jump at the ENTRY level), yet the
child does NOT fire: the margin is continuous (0 → −2t) because
the θ₀ tent is independently capped at 0 by B = −2q ≤ 0. So a
const re-bind alone is NOT sufficient for firing — the firing
needs the θ₀ cap to be strictly positive (the V > 0 structure
at entry level; the window-lemma hypothesis in miniature).
Candidate law for the probe: **const-entry re-bind + θ₀ cap 0
⟹ quiet** (the D5 N_F up cell as the specimen).

## Provenance note (honest)

The corrected N_F/N_G′ rows were hand-derived twice WITHIN
pass 3 (direct u-form evaluation and q-form balance solve)
before any machine touched them; a small machine spot-check
(grid evaluation + the four corrected cells, stdlib Fractions)
was then run as a slip guard BEFORE this record: all four
agree (0; −2t at (c₀=−2, t=1/4); −t² at (c₀=0, t=−1/2);
t(c₀−t)/3 = 1/4 at (c₀=−2, t=−1/2)). The full registered
probe run remains gated on this record. Pass 2's erroneous
rows are preserved above with dated correction markers.

## Pass-3 catch while registering (DESIGN-CATCH No. 21, pre-run)

Writing the probe-26 registration re-verified every dim row
against the D4 leaf-region convention (N22-8/N22-10: the leaf
region = the point ∧ ALL entries ≥ 0, the slacks being the box)
and caught a c₀-slip in the LEAF_G′ row recorded above ("alive
ONLY at θ₀"): x₁+2 = t(c₀−t)/2 is NEGATIVE at t < 0 only for
c₀ > t; at c₀ ∈ {−1, −2} (c₀ ≤ t on the grid) it is POSITIVE
(e.g. 1/8 at (c₀,t) = (−1,−1/2), point x₁ = −15/8 ∈ box, all
entries ≥ 0). Corrected registration:

- **LEAF_G′ dims: c₀ ∈ {−1,−2}: (0, 0, 0, None, None)
  [down ALIVE]; c₀ ∈ {0, 2}: (None, None, 0, None, None).**
- LEAF_F′ dims unchanged: (None, None, 0, None, None) at ALL c₀
  (down: x₃ = t−2 outside the box AND x₃+2 = t < 0; up: G′ =
  −2t < 0).
- The MARGIN tables are unaffected (the k=0 evaluation ignores
  the region/box by the registered D4 N22-8 convention).

## Pass-3 addendum: the c₀ ≠ 0 dim rows (constraint-listing
## method, mechanical; checked twice in-pass)

The pass-2 record only carried the c₀=0 dim rows. The full
rows, from the region conditions (all entries ≥ 0 on the
slice; for branch_A: s ≤ −t [G′], s ≥ t [F], q ≤ t(c₀+s)/2
[B], box; for branch_B: w ∈ [0, min(|t|, −c₀, 4)] at t < 0
from F/G′/x₁+2, dead up at ALL c₀ via G′ ≤ −t):

- **branch_A dims:** c₀=0: (0, 0, 0, None, None); c₀=2:
  (None, None, 0, None, None) (down dead: B ≤ c₀t < 0);
  c₀=−1 and c₀=−2: **(2, 2, 0, None, None)** — the down
  region is 2-DIMENSIONAL (s ∈ [0, |t|], q ∈
  [0, |t||c₀+s|/2], both intervals of positive length since
  |t| < |c₀| on the grid).
- **branch_B dims:** c₀=0: (0, 0, 0, None, None); c₀=2:
  (None, None, 0, None, None); c₀=−1 and c₀=−2:
  **(1, 1, 0, None, None)** — the down region is a segment
  w ∈ [0, |t|].
- **N_F dims (all c₀):** (None, None, 0, None, None) — the
  θ₀ region is the point q = 0 (B = −2q ≥ 0 ∧ q ≥ 0), both
  sides dead (down: x₃+2 = t < 0; up: G′ = −2t < 0).
- **N_G′ dims:** c₀ ∈ {−1, −2}: (1, 1, 0, None, None)
  (down: q ∈ [0, t(c₀−t)/2], positive length); c₀ ∈ {0, 2}:
  (None, None, 0, None, None) (down dead: q ≤ −t²/2 < 0 at
  c₀=0, q ≤ t(2−t)/2 < 0 at c₀=2).
- **Consequence for the child-trace hypotheses:** the
  point/death-side structure at branch_A holds at c₀ = 0
  (point down, death up) and c₀ = 2 (death both sides), and
  FAILS at c₀ ∈ {−1, −2} (the down side is a LINE/PLANE
  side). The (r2) specimen's load-bearing parent cell is
  c₀ = 0 — where the D4 GAP A instance lived. The probe
  registers the dim rows as facts; the lemma's hypotheses
  are cell-dependent, exactly as the theory predicts.

## Twice-derivation accounting (final) and the registration plan

- branch_A, branch_B, both leaves, all c₀: pass 2 (direct
  algebra) + pass 3 (shift/LP view) — TWICE-derived ✓.
- N_F/N_G′ corrected rows: twice hand-derived within pass 3
  (u-form + q-form), machine spot-checked; pass 2's attempt
  recorded as the caught error. TWICE-derived ✓.
- Dim rows: branch_A/branch_B at c₀=0 twice ✓; the N_F/N_G′
  dim rows corrected in pass 3 (the c₀-dependence at N_G′
  caught while writing the correction — slip class: dropped
  constraint, caught pre-record).
- **The probe 26 registration may proceed.** Scope: 6 nodes ×
  c₀ ∈ {0, 2, −1, −2} × t ∈ {−1/2, −1/4, 0, 1/4, 1/2};
  pre-registered laws: the closed forms above (AM5/BM5/NFM5/
  NGM5/LFM5/LGM5 tables), the dim rows, the quiet
  classification (everything k ≥ 1: bounded relative slopes),
  the leaf firing (W-jumps), V = 0, the vacuity re-bind
  non-firing law, the region-dead-margin-defined convention at
  N_G′ c₀ ∈ {0,2} down. Engines: exact Fractions, the
  E39-pinned conventions (per-t-slice drops, value-based at
  k=0; frame-origin: w/q/s measured from the node base point;
  slice∩box LP domain; const wall < 0 ⟹ None), fresh
  self-contained code.

---

# RUN 1 OUTCOME (2026-11-19): FAIL 13/500 — DESIGN-CATCH No. 22

Preserved verbatim: math/m007_sidefree_probe26-run1-FAILED.txt
(504 lines; 13 FAILs). Two distinct causes, both caught by the
machine against the pre-registered laws:

## (a) THE DESIGN ERROR — the branch_B up wall (c₀ ∈ {−1,−2})

Both hand passes (2 and 3) registered "up: m = −t at ALL c₀",
checking the ENTRY values at w = 0 (F = G′ = −t; x₁+2 = c₀t/2 ≥
−t ⟺ c₀ ≥ −2) — but NEITHER pass checked the WALL: at t > 0
the re-bound ride wall x₁+2 = (t/2)(c₀+w) ≥ 0 forces
**w ≥ −c₀**, so at c₀ ∈ {−1, −2} the θ₀ attainer w = 0 is
CUT OUT of the LP domain (w ∈ [1,4] resp. [2,4]) and the
margin is evaluated at the new floor:

- **Corrected BM5 UP: m = −t at c₀ ∈ {0, 2}; m = c₀ − t at
  c₀ ∈ {−1, −2}.** Twice re-derived post-catch (the
  domain-floor argument: the min ≤ G′ = −w−t ≤ G′(−c₀) =
  c₀ − t, attained at w = −c₀ where x₁+2 = 0 ≥ c₀−t and
  F = −c₀−t > c₀−t; and the direct evaluation at w = 1 resp.
  2 confirming min = c₀ − t with all other entries above).
  Machine ratios already match: 5, 3 (c₀=−1) and 9, 5
  (c₀=−2) = |c₀−t|/t.
- **THE HOSTED CHILD FIRES UP at c₀ ∈ {−1,−2}**: m(0) = 0 →
  c₀ − t: the ratio |c₀−t|/t → ∞. A WALL-RE-BIND firing with
  **V = 0** — the ride wall coefficient t/2 vanishes at θ₀
  (the wall is vacuous there) and re-binds for t ≠ 0 as a
  hard wall excluding the θ₀ attainer.

## (b) The (r2) refinement — a substantive strengthening

The (r2) claim "V = 0 ⟹ quiet machine-wide" is FALSE as
stated. The corrected law:

- **V = 0 kills the WINDOW-LEMMA route (that is exactly what
  the (r2) residue asserts) but does NOT imply global
  quietness: the WALL-RE-BIND route is independent and can
  fire at V = 0.**
- The quiet/firing census at the hosted child is governed by
  the θ₀ attainer's feasibility: **quiet on exactly the sides
  where w = 0 remains in the per-t domain** (c₀ ∈ {0,2} both
  sides — note c₀=2 down is None; c₀ ∈ {−1,−2} down); fires
  on the sides where the re-bound wall cuts it off (c₀ ∈
  {−1,−2} up, m = c₀−t).
- **The c₀ = 0 specimen (the GAP A load-bearing cells) is
  UNAFFECTED**: the whole c₀=0 column passed run 1 — the
  pure (r2) quiet-child + leaf-firing story stands exactly
  where it matters.
- **No contradiction with (λ24)**: the (c1′) wall-peel
  wrinkle was proved for point/death-side parents; at
  c₀ ∈ {−1,−2} the D5 parent branch_A has a 2-DIMENSIONAL down
  region (the child-trace hypotheses FAIL there), so the
  λ24 theorem does not cover these cells — the D5 c₀<0 up
  firing maps the boundary of the proved territory, exactly
  what the probe exists to chart.

## (c) The registration-constant slip

P26-10's divergence threshold "> 8" was estimated from the
c₀=0 column; the true weakest leaf cell is LEAF_G′ at
(c₀=−2, t=−1/2): ratio 29/4. Corrected threshold: **> 7**.
(The growth-signature checks all passed even on run 1.)

## Run-2 registration

- BM5 corrected as in (a); P26-8 restated: V = 0 at all c₀;
  the up ratios == 1 (c₀ ∈ {0,2}) / |c₀−t|/t (c₀ ∈ {−1,−2})
  with the strict growth signature on the firing sides;
  the down ratios unchanged. [20]
- P26-9: the k≥1 quiet census now EXCLUDES the branch_B up
  firing cells: branch_A (16) + branch_B quiet cells (10) +
  N_F (8) + N_G′ (8) = 42 census checks; the exact slope
  forms for branch_A/N_F/N_G′ unchanged. [74]
- P26-10: threshold > 7. [48]
- All other laws unchanged (they passed run 1: 487/500 with
  the 13 fails all in the two corrected classes).
- **Run-2 total: 498 checks.**



