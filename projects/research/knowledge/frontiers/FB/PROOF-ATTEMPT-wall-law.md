# PROOF ATTEMPT (dated 2026-11-19 window 5): the Wall Law for the ν-family, via a closed form for the canonical pruned tropical type

**Status: DERIVATION COMPLETE at note-level rigor + MACHINE AUDIT
552/552 exact (probe, pre-prereg; the registered out-of-sample
confirmation is FB-P3).  Every claim below is first-hand and
CANDIDATE pending a second hand (λ69).  The lemmas are written to
be checkable line by line; the audit script
(experiments/exp-032-wall-law-closed-form/fb2_closed_form.py)
implements the right-hand sides verbatim and compares the FULL
canonical key at 552 points (all 408 census + all 144 exp-031
points, walls included).**

## 0. Object and scope

The ν-family net (exp-013): N(w, δ, ν) = architecture [2,2,3,1],
u₁ = ReLU(w x₁ + δ), u₂ = ReLU(x₂); z₁ = z₂ = ReLU(u₁ − ν u₂),
z₃ = ReLU(u₂); y = z₁ − z₂ + z₃.  Note y ≡ ReLU(x₂) for ALL
parameters: **the forward function is constant in (w, δ, ν); every
statement below is about the REPRESENTATION (the tropical type of
the expansion), not the function.**

The type object: the canonical pruned tropical type KEY 2
(exp-026): per parent s ∈ {0,1}² (full-dim on the certified box),
the pair (survP(s), survQ(s)) of canonical surviving subset-sum
label classes of the P-side (rows z₁, z₃; weights +1, +1) and the
Q-side (row z₂; weight +1) monomial hulls, the small-box cell
counts (cells_P(s), cells_Q(s)) — with the marker (−1, −1) when
the parent is not full-dim on the small box [−2,2]² — and the
glued piece counts (P_B, Q_B, ref_B, f_B) on the small and on the
certified box.  Cells are sign-combination cells of the DISTINCT
nonzero masked forms; glue joins equal-key cells whose regions
meet in dim ≥ 1.  Scope of every claim: w ≠ 0, all δ, all ν, the
standard boxes.

Masked forms (direct from the layers): at s = (s₁, s₂),
z₁|s = z₂|s = s₁(w, 0)·x + s₁δ − ν s₂(0, 1)·x, z₃|s = s₂(0, 1)·x.
So: z₁|(1,1) = (w, −ν, δ)  [the L_A form], z₁|(1,0) = (w, 0, δ),
z₁|(0,1) = (0, −ν, 0), z₁|(0,0) = 0; z₃|(1,1) = z₃|(0,1) = x₂,
z₃|(1,0) = z₃|(0,0) = 0.

Notation: W = |w|; [P] = 1 if P holds else 0.

## 1. The Closed-Form Theorem (statement)

**Theorem (candidate).**  For all (w, δ, ν) with w ≠ 0:

**(a) Presence (small box).**  parent (0,·) is small-box-full-dim
iff δ < 2W;  parent (1,·) iff δ > −2W (both strict; at |δ| = 2W
the region is a box edge, dim 1).

**(b) L_A cut.**  The wedge {0 ≤ u₁ < ν x₂} has small-box interior
points iff  ν > 0 ∧ −2W < δ < 2W + 2ν.  On the certified box it
does iff ν > 0.

**(c) Cells.**  cells(0,0) = cells(0,1) = (1,1)·[δ<2W] + (−1,−1)·[δ≥2W];
cells(1,0) = (1,1)·[δ>−2W] + (−1,−1)·[δ≤−2W];
cells(1,1) = (1+cut, 1+cut)·[δ>−2W] + (−1,−1)·[δ≤−2W],  cut as in (b).
(At (0,·) and (1,0) the z-kink lines coincide with parent
boundaries and never cut the interior; at (1,1) the only interior
kink is L_A.)

**(d) Surviving classes** (bits over P-rows (z₁, z₃), Q-row (z₂)):
- (0,0): P {{00,01,10,11}}, Q {{0,1}} — always.
- (1,0): P {{10,11}}, Q {{1}} — always.
- (0,1): P: {{01}} if ν>0; {{01,11}} if ν=0; {{11}} if ν<0.
  Q: {{0}} if ν>0; {{01}} if ν=0; {{1}} if ν<0.
- (1,1): P: {{01},{11}} if ν>0; {{11}} if ν≤0.
  Q: {{0},{1}} if ν>0; {{1}} if ν≤0.

**(e) Glue counts.**  Let p₀ = [δ<2W], p₁ = [δ>−2W], c = [cut].
Small box:
- P_B = 2p₀ + (2+c)p₁ − [p₀∧c] − [ν=1 ∧ p₁]
- Q_B = 2p₀ + (2+c)p₁ − [ν≥0 ∧ p₀] − [p₀∧c] − [ν=0 ∧ p₁]
- ref_B = 2p₀ + (2+c)p₁ − [ν>0 ∧ p₀ ∧ c]
- f_B = 2 (identically).
Certified box (all parents present, c = [ν>0]):
- P_B = 4 − [ν=1];  Q_B = 4 − [ν≥0] − [ν=0];  ref_B = 4;  f_B = 2.

The canonical type is exactly the tuple of these values.

## 2. The lemmas (derivations)

**L1 (presence).**  {u₁ ≤ 0} ∩ box is full-dim iff min_box u₁ < 0
(strictly): min u₁ = δ − 2W.  Similarly {u₁ ≥ 0} iff δ + 2W > 0.
At equality the region is the box edge {u₁ = 0} (dim 1).  ∎

**L2 (cut).**  The wedge is {x : u₁ ≥ 0, u₁ < νx₂, x₂ ≥ 0} ∩ box
(the last from the parent).  If ν ≤ 0: νx₂ ≤ 0 on x₂ ≥ 0 forces
u₁ < 0 ∧ u₁ ≥ 0: empty.  If ν > 0: the wedge meets the box
interior iff some box point has 0 ≤ u₁ < νx₂.  u₁ ranges over
[δ−2W, δ+2W] on the box (attained along the u₁-line direction).
If δ ≤ −2W: u₁ ≥ 0 only on the degenerate edge (or never) — no
interior.  If −2W < δ: u₁ = 0 is attained in the box interior
(when δ < 2W) or the u₁-minimum δ−2W ∈ (0, 2ν) is attained (when
2W ≤ δ < 2W+2ν): in both cases choose x₂ = (u₁+η)/ν ∈ (0, 2] for
suitable small u₁ ≥ 0, η > 0 — the constraint x₂ ≤ 2 is exactly
u₁ < 2ν, i.e. δ − 2W < 2ν ⟺ δ < 2W + 2ν (when the u₁-minimum is
positive; when u₁ = 0 is attainable take u₁ small so x₂ < 2 needs
only ν > 0).  At δ = 2W+2ν the wedge's box contact degenerates to
the corner (−2, 2) (the registered tilted-wall exit) — no
interior.  Certified box: M₂ ≥ |δ/w| (the level-1 kink lines are
collected by certified_box), so the u₁-line crosses the big box
interior and u₁ = 0 is attainable with x₂ up to M ≫ 2ν⁻¹-scale:
the wedge has interior iff ν > 0.  ∎

**L3 (cells).**  subset_cells counts full-dim sign-combo cells of
the distinct nonzero masked forms within parent ∩ box.  At (0,·),
(1,0) the z-kink lines are parent boundaries (x₂ = 0 at the
(·,1) parents' edge; u₁ = 0 at the (1,0) parent's edge; zero
forms excluded) — one cell per side, count (1,1) when present.
At (1,1): z₃'s kink x₂ = 0 is the parent edge; the only interior
kink is L_A: cells = 1 + [cut] on each side (the {z₁ ≥ 0} region
is always full-dim; {z₁ < 0} is the wedge, full-dim iff cut).
The (−1,−1) marker is the machinery's convention for
small-box-absent parents.  ∎

**L4 (survival).**  Monomials per parent (P: subset sums of
{z₁, z₃}; Q: {z₂}; weights +1; Q-weight +1 after sign flip):
- (0,1): monomials 0, −νx₂, x₂, (1−ν)x₂ on {x₂ ≥ 0} ∩ {u₁ ≤ 0}.
  m survives iff {m ≥ m'} ∀m′ has interior there.  x₂ ≥ (1−ν)x₂
  on x₂ > 0 iff ν ≥ 0;  (1−ν)x₂ ≥ x₂ iff ν ≤ 0 and dominates
  −νx₂ iff 1 ≥ 0;  −νx₂ never dominates (1−ν)x₂ (0 ≥ 1);  0 is
  dominated on x₂ > 0 by any positive multiple.  Hence: ν>0: only
  x₂ survives ({{01}}); ν<0: only (1−ν)x₂ ({{11}}); ν=0: the
  classes merge pairwise ({00,10} at 0, {01,11} at x₂) and x₂
  survives ({{01,11}}).  Q-side: {0, −νx₂}: ν>0: 0 dominates on
  x₂ > 0 ({{0}}); ν<0: −νx₂ dominates ({{1}}); ν=0: merged
  ({{01}}).
- (1,1): monomials 0, (w,−ν,δ), x₂, (w,1−ν,δ) on {u₁ ≥ 0, x₂ ≥ 0}.
  z₃ = x₂ survives iff {x₂ ≥ (w,1−ν,δ)-form} = {u₁ ≤ νx₂} has
  interior in the parent: the wedge — iff ν > 0 (L2, big box);
  at ν ≤ 0 it is dim ≤ 1.  z₁ = (w,−ν,δ) needs {x₂ ≤ 0}: empty in
  the parent.  z₁+z₃ needs {x₂ ≥ 0} ∧ {u₁ ≥ νx₂} ∧ {u₁ + x₂ ≥ 0}:
  always interior.  0 never.  Q-side {0, (w,−ν,δ)}: the z₂ ≥ 0
  region {u₁ ≥ νx₂} ∩ parent always has interior (u₁ large); the
  z₂ ≤ 0 region is the wedge (interior iff ν > 0).
- (1,0), (0,0): z₃ is a zero form; classes merge across it; the
  z₁-form survives iff {z₁ ≥ 0} = the parent: always; the 0-class
  needs {z₁ ≤ 0}: empty.  ∎

**L5 (glue adjacency).**  Glue joins equal-key cells with
dim ≥ 1 region intersection.  Enumerating all equal-key cell
pairs in the family (terms per cell from L3/L4 and the live-term
computation z₁ − z₂ + z₃, in which z₁, z₂ cancel):
- P-cells: (0,1)-cell and the (1,1)-wedge cell both have term x₂
  and share the u₁-line segment {u₁ = 0, x₂ > 0} ∩ box (dim 1 iff
  both parents present, i.e. p₀∧p₁, which p₀∧c implies).
  (1,0)-cell (term wx₁+δ) and (1,1){z₁≥0}-cell (term
  wx₁+δ+(1−ν)x₂) coincide iff ν = 1 and share {x₂ = 0, u₁ ≥ 0}
  (dim 1 iff p₁).
- Q-cells: (0,0) (term 0) and (0,1) (term 0 iff ν ≥ 0; at ν = 0
  z₂|(0,1) is a zero form, still term 0) share {x₂ = 0, u₁ ≤ 0}
  (iff p₀).  (0,1) and the (1,1)-wedge Q-cell (term 0) share the
  u₁-line segment iff p₀∧c.  (1,0) (term wx₁+δ) and
  (1,1){z₂≥0} (term wx₁+δ−νx₂) coincide iff ν = 0 and share
  {x₂ = 0, u₁ ≥ 0} (iff p₁).
- ref-keys ((termP, termQ)) and f-keys (live term): the only
  equalities are (0,1) with the (1,1)-wedge cell ((x₂, 0) both,
  iff ν > 0 — at ν < 0 the (0,1) keys are ((1−ν)x₂, −νx₂)) for
  ref, and the 0-cells (0,0)–(1,0) plus all x₂-cells for f (the
  x₂-cells share boundaries pairwise; connectivity gives one
  component whenever any is present — f_B = 2 identically, one
  0-component and one x₂-component).
No other equal-key pairs exist (all other terms differ by an
affine form that is not identically zero).  Counting components
= cells − merges per side gives (e).  ∎

## 3. Corollaries (the laws, now read off the formulas)

**C1 (the wall locus).**  The canonical type is constant on the
complement of {δ = 2W} ∪ {δ = −2W} ∪ {δ = 2ν+2W, ν > 0} ∪ {ν = 0}
∪ {ν = 1}: every indicator in (a)–(e) is constant off these
loci, and the ν-conditionals in (d)/(e) flip only at ν ∈ {0, 1}.
ON each locus the type jumps (each wall flips at least one
indicator: the edge walls flip presence terms; the tilted wall
flips c iff ν > 0; ν = 0 and ν = 1 flip the survival and Q/P
merge terms).  **The registered F-A wall set is exactly the jump
locus of the canonical pruned type** — the refined F-B-1 equality
law (exp-026, finding 112) at this scope, now derived rather than
censused.  The shadowed loci δ = ±(2ν+2W) off the walls carry no
indicator: CALM (F-26.3, derived).

**C2 (the Union Law).**  At each wall, the components that jump
are exactly the formula terms that flip there: edge+ flips the p₀
terms in cells(0,0), cells(0,1) and all small glue counts (P_B,
Q_B, ref_B — f_B constant); edge− the p₁ terms; the tilted wall
flips c in cells(1,1) and the glue terms; ν = 0 flips the (0,1)/
(1,1) survival tables, the Q-merge terms and Q_B(big);
ν = 1 flips the P-merge term and P_B(big).  Superposition = union
of flipped terms, with the conditionals evaluated at the point —
the exp-031 Union Law, term by term.  In particular the sliver
conditional (cells(1,1) flips at the ν = 0 crossing iff
−2W ≤ δ < 2W+2ν side gains the cut) and the u₁-live conditional
(the ν = 1 P-merge term is multiplied by p₁ = [δ > −2W]) are
read directly off (c)/(e).

**C3 (the carrier semantics).**  The two halves of the general
statement are the two lemmas: walls = carrier box-events is L1/L2
(the u₁-line, L_A, and the reader/kink degeneracies of the masked
forms are the carriers, and their box-events are exactly the
indicator boundaries); jumps = carrier-attached components is
L3/L4/L5 (each component's formula contains only the indicators
of its own carrier's events).

## 4. What remains for full proof-grade status

- The derivations above are note-level: each lemma is an
  elementary region-algebra verification, but they have not been
  human-audited (λ69 remit: re-derive L1–L5 independently and
  adversarially; check the "no other equal-key pairs" enumeration
  in L5; check the certified-box containment argument in L2).
- The audit is a census (552 points), not a proof; FB-P3
  (preregistered, follows) tests the closed form on fresh random
  parameters.
- Scope: the ν-family only (2 inputs, 2+3 hidden, the dupe-row
  form).  Generality beyond the family (A-wall carrier on generic
  nets; other architectures) is NOT claimed.

## 5. Provenance

Derived by hand from the machinery semantics (tropics.py:
masked_forms_direct, subset_cells, glue_count, pruned_hull,
certified_box; run_fb1b.py: type_key/canonical/diff_parts) in
window 5, BEFORE the audit ran; two formula bugs were found and
fixed against the machinery during the first audit pass (the
big-box Q_B ν<0 merge term — recorded honestly; the derivation
transcript is the session record).  The 552-point audit is a
PRE-PREREG PROBE (all 552 points were previously-adjudicated
parameters: the 408 census + the 144 exp-031 registered points).
The registered out-of-sample confirmation is FB-P3.

---

## DATED ERRATUM (2026-11-20, second-hand λ69, verified first-hand before
## this erratum; the closed form itself is UNAFFECTED — no counterexample
## at ~1700 exact comparisons; body above preserved verbatim)

**E-PAL-1 — the C2 sliver-conditional endpoint.** C2's prose states the
sliver conditional as "cells(1,1) flips at the ν=0 crossing iff
**−2W ≤ δ** < 2W+2ν". The correct condition is **−2W < δ** (strict):
at the endpoint δ = −2W the parent (1,1) is small-box-absent
(p₁ = 0; cells = (−1,−1) on BOTH sides) and NO cells(1,1) flip
occurs. Machine demonstration (first-hand re-run, exact machinery,
ε = 1/256, w = 1): d = −2 → cells(1,1) (−1,−1)→(−1,−1), flip False;
d = −3/2 → (1,1)→(2,2), flip True; d = +2 → (1,1)→(2,2), flip True.
No audited quantity is affected (the census/out-of-sample points at
δ = −2W were adjudicated per-point, and the strict reading agrees
with every recorded datum).

**E-PAL-2 — exp-033's freshness claim.** The preregistration/README
claim "400 fresh, never-adjudicated triples" is FALSE as stated:
the 400 comparison occurrences contain only **382 distinct triples**
(16 in-universe duplicates), and **18 occurrences (13 distinct
triples) were previously adjudicated** in exp-032's 552-point census
(first-hand recomputation from the frozen constructions: 400 → 382
distinct; overlap with the 552 = 18 occurrences / 13 distinct; 369
distinct fresh). The honest restatement: "out-of-sample confirmation
at 369 distinct fresh triples (382 comparison occurrences), plus 18
re-confirmations of previously-adjudicated points; 400/400 exact."
Also: run_exp033.py line 75's comment says freshness "is asserted
post-hoc from the record" — no such assertion was ever implemented
or reported. F-33.1's mathematical standing is unaffected (all 400
comparisons hold; 369 genuinely fresh).
