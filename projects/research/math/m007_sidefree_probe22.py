#!/usr/bin/env python3
"""M007 §6.7 probe 22 (2026-11-19, session 25, eleventh unit):
the (ν)-TEST — family D4(ν; c₀) = D4 with B's constant-term rate
shifted by c₀: B = −x₁−x₂−4+t(x₃+2)+c₀t, c₀ ∈ {0, 2, −1, −2}.
Pre-registered BEFORE run-1; the margin tables were hand-derived
TWICE (pass 1 + the convention-corrected pass 2) and then
re-verified entry-by-entry in a third pass against the box
constraints (see the honest record). Run-1 failures, if any,
will be preserved verbatim per the negative-results discipline.

MOTIVATION (Question μ3e — the (ν) CANCELLATION question,
§6.7(μ3p)): the μ3c order bracket for the D4 branch_A tie is
B₁ = −(2+c₀) (t-coefficient of the Cramer numerator N in the
moving-frame expansion). Can the first-order margin vanish by
GENUINE CANCELLATION (both column-motion determinants nonzero)
rather than by the frozen-chord freezing — and if so, what does
the node actually do? The c₀-shift tunes B₁ through 0 at c₀=−2.

PRE-REGISTERED ANSWER (to be machine-tested here): the
cancellation is ALGEBRAICALLY REAL — det[cols⁰|rhs¹] = −c₀ = +2
and det[cols⁰ with s¹|rhs⁰] = −2, both nonzero, summing to
B₁ = 0 at c₀=−2 — and N(t) = t²−(2+c₀)t = −J, i.e. THE JET IS
THE CRAMER NUMERATOR. But at c₀=−2 the Cramer candidate's value
J/(3+t) = −t²/(3+t) < 0 is BOX-INFEASIBLE (the tie contains the
box slack u+2 = v, forcing v ≥ 0 at any feasible tie point), so
the node fires via the (B,G) RIDGE AT THE BOX CORNER z = u+2 = 0
with closed form J/(1+t) = −t²/(1+t) — the SAME numerator J over
a NEW, regime-dependent denominator. The silence at c₀=−2 is
therefore the JET-LEVEL order drop (dJ/dt|₀ = 2+c₀ = 0),
realized UNIFORMLY across all J-nodes (root, branch_A, N_G,
LEAF_G all order-2 at c₀=−2) while the J_F-nodes (N_F, LEAF_F:
J_F = t(t+c₀), first-order coefficient c₀ = −2 ≠ 0) and the
branch_B corner (value −t) stay FIRST-ORDER. THE ORDER LAW
(μ3's per-type denominator table) SURVIVES the candidate
switch; μ3e is resolved on the "possible" side, with the
geometric caveat: a tie containing a box slack or wall entry
cannot go negative — the candidate HANDOFF clips before it
cancels.

FAMILY D4(ν; c₀) (box [−2,2]³; s = x₃+2; TS = (−1/2,−1/4,0,
1/4,1/2); C0S = (0, 2, −1, −2)):
  A = x₁ − x₂                        (σ+1, t- and c₀-free)
  B = −x₁ − x₂ − 4 + t(x₃ + 2) + c₀t (σ+1)
  F = x₃ + 2 − t   (the FLOOR)       (σ+1)
  G = 2 − t − (x₃ + 2) = −x₃ − t     (σ+1, the CAP)
  Region M′ = box ∩ {t ≤ s ≤ 2−t} — UNCHANGED from D4;
  M′(0) = the clean slab, dim 3 ∀t. Only B's constant rate
  moves with c₀; the region, walls, box, A, F, G are D4's.

PRE-REGISTERED LAWS (J = t(2+c₀−t), J_F = t(t+c₀)):

N22-1 root s (LP over region∩box, walls as LP rows): UP = J/2
  for c₀ ∈ {0,2,−1} (the A=B balance at the cap, witness
  (v−2, −2, −t); bound 2v ≤ −x₂−2+ts/2+c₀t/2 forces v ≤ J/2),
  J ITSELF at c₀=−2 (the x₁-corner (−2,−2,−t); the balance is
  box-infeasible when J < 0); DOWN = c₀t/2 (c₀ < 0 — the
  balance at (c₀t/2−2, −2, −2)), c₀t (c₀ > 0 — the VERTEX: the
  balance point x₁ = ts/2+t−2 < −2 is outside the box, and
  v ≤ B ≤ c₀t via −x₁−x₂−4 ≤ 0, ts ≤ 0), 0 (c₀ = 0).
  The down law is PIECEWISE in c₀ with a slope jump at 0.

N22-2 root dims: (0,0,1,3,3)/(None,None,1,3,3)/(3,3,1,3,3)/
  (3,3,1,None,None) for c₀ = 0/2/−1/−2. Down at c₀ ≤ −1 the
  B-slack c₀t > 0 OPENS the locus to a 3-dim sliver near s=0
  (the box floor s ≥ 0 binds, not the region floor); at c₀ = 2
  down the locus is empty (x₁+x₂ ≤ c₀t−4 < −4); at c₀ = −2 up
  empty (B ≤ t(s−2) ≤ −t² < 0). t=0 row c₀-FREE: (…,1,…) the
  cap-clamped segment.

N22-3 branch_A (pin A; slice (u,s), x₀=(0,0,0); entries
  B,F,G,box): UP = J/(3+t) (c₀ ∈ {0,2,−1}: the (B,G,u+2) tie,
  hull coefficients α,β,γ = 1,t,2 over 3+t; exact bound
  v(3+t) ≤ J from v ≤ B, v ≤ G, v ≤ u+2, v ≤ F), J/(1+t)
  (c₀=−2: the (B,G) RIDGE at the box corner u=−2; exact bound
  v(1+t) ≤ −t² from u ≥ −2, v ≤ G, v ≤ B); DOWN = c₀t/(3−t)
  (c₀ < 0: the (B,u+2,x₃+2) three-way tent on the diagonal
  x = (w−2,w−2,w−2), w = c₀t/(3−t)), c₀t (c₀ > 0: the vertex;
  B ≤ c₀t on the whole box slice), 0 (c₀ = 0). The DENOMINATOR
  TABLE grows a regime-dependent entry (3+t) → (1+t).

N22-4 the (ν)-ALGEBRA (the branch_A tie system (B,G,u+2) in
  (u,s,v), rows [(−2,t,−1)|(4−c₀t)], [(0,−1,−1)|(t−2)],
  [(1,0,−1)|(−2)]): (a) D = −(3+t), N = t²−(2+c₀)t = −J —
  THE JET IS THE CRAMER NUMERATOR, at every (c₀, t>0);
  (b) the column-motion split rhs(t) = rhs⁰+t·rhs¹,
  s(t) = s⁰+t·s¹ gives N = t·(det[u⁰,s⁰,rhs¹] + det[u⁰,s¹,rhs⁰])
  + O(t²) with det[u⁰,s⁰,rhs¹] = −c₀ and det[u⁰,s¹,rhs⁰] = −2
  c₀-FREE: B₁ = −(2+c₀); at c₀=−2 BOTH dets are nonzero (+2,
  −2) — THE CANCELLATION IS REAL; (c) at c₀=−2 the candidate
  v = J/(3+t) < 0 has tie point x₁ = v−2 < 2−box: INFEASIBLE
  (the tie forces u+2 = v ≥ 0); (d) the hull test at the tie
  passes for ALL c₀ (α,β,γ ≥ 0 ∀t ≥ 0) — the exclusion at
  c₀=−2 is GEOMETRIC, not the hull.

N22-5 branch_B (pin A,B; the line x = (−2+tc₀/2, −2+tc₀/2, −2)
  + w(t/2,t/2,1), w = x₃+2; entries F,G,box — the ride x₁+2 =
  t(c₀+w)/2 arrives via BOX3): UP = J/(2+t) (c₀ ∈ {0,2,−1}: the
  (ride,G) tent at w* = (4−2t−tc₀)/(2+t), feasible iff
  2−t+c₀ ≥ 0; exact bound v(2+t) ≤ J), −t (c₀=−2: the tent
  w* = 4/(2+t) < 2 = −c₀ = the box floor is infeasible; the
  node fires at the BOX CORNER w = −c₀ where the G-entry
  carries the value; dim None via the dead region, margin
  DEFINED — the D2-lesson structure); DOWN = tc₀/(2−t) (c₀ < 0:
  the (ride,w) tent — box domain w ∈ [0, −c₀]), DEAD/None
  (c₀ > 0: the ride t(c₀+w)/2 < 0 on the whole box domain), 0
  (c₀ = 0). Census: the ride is VACUOUS at t=0 (identically 0),
  kept with grad t/2 and const c₀t/2 at t≠0.

N22-6 N_F (pin A,F; the floor chord x₃ = t−2; entries B,G,box):
  UP = J_F/3 (c₀ ∈ {0,2}: the (B,w) tent at w* = J_F/3), J_F
  (c₀ ∈ {−1,−2}: J_F < 0, the w=0 corner; bound v ≤ B = J_F−2w
  ≤ J_F); DOWN = None ∀c₀ (the chord exits the box); t=0: 0.

N22-7 N_G (pin A,G; the cap chord x₃ = −t; entries B,F,box):
  UP = J/3 (c₀ ∈ {0,2,−1}: the (B,w) tent at w* = J/3), J
  (c₀=−2: the w=0 corner); DOWN = J ∀c₀ (the w=0 evaluation;
  bound v ≤ B = J−2w ≤ J; J < 0 at t<0 for all four c₀) —
  FULLY SILENT at c₀=−2 (J = −t² both sides, order 2).
  t=0: 0. The (λ19) down-firing node now has a c₀-tuned jet.

N22-8 LEAF_F (pin A,F,B; r_F = (t(t+c₀)/2−2, same, t−2);
  k=0 evaluation over [G]+box, 0-valued entries dropped):
  min(2−2t, J_F/2, t) — c₀=2: t both sides; c₀=0: t²/2 up, t
  down; c₀ ∈ {−1,−2}: J_F/2 up (NEGATIVE — the point outside
  the box, the k=0 evaluation defined), t down; t=0: the
  triple vacuity + G = 2 kept ⟹ 2 ∀c₀. Slack laws:
  x₁+2 = x₂+2 = t(t+c₀)/2; x₃+2 = t; G = 2−2t.

N22-9 LEAF_G (pin A,G,B; r_G = (J/2−2, J/2−2, −t); k=0):
  J/2 on the whole grid ∀c₀ (at c₀=−2: −t²/2 BOTH sides — the
  leaf goes silent with the jet); t=0: x₁+2 = x₂+2 vacuous,
  x₃+2 = 2 and F = 2 kept ⟹ 2. Slack laws: x₁+2 = x₂+2 = J/2;
  x₃+2 = 2−t; F = 2−2t.

N22-10 dims (derived in the corrected pass + the third
  box-audit): branch_A (0,0,1,2,2)/(None,None,1,2,2)/(2,2,1,
  2,2)/(2,2,1,None,None); branch_B (0,0,1,1,1)/(None,None,1,
  1,1)/(1,1,1,1,1)/(1,1,1,None,None); N_F (None,None,0,1,1)/
  (same)/(None,None,0,None,None)/(same); N_G (None,None,0,1,1)/
  (same)/(same)/(None,None,0,None,None); LEAF_F (None,None,0,
  0,0)/(same)/(None,None,0,None,None)/(same); LEAF_G (None,
  None,0,0,0)/(same)/(same)/(None,None,0,None,None). The t=0
  dim row is c₀-FREE (B is c₀-free at t=0).

N22-11 closed forms + regimes: the up-side jets over per-type
  denominators: root /2, branch_A /(3+t) or /(1+t), branch_B
  /(2+t) or the corner −t, N_G /3 or the corner, LEAF_G /2,
  N_F on J_F/3 or J_F, LEAF_F the three-way min. The down-side
  jets: the c₀t family over per-type denominators (root /2,
  branch_A /(3−t), branch_B /(2−t)) with the c₀-sign piecewise
  structure. Regime identities: J < 0 at t>0 ⟺ c₀=−2; J_F < 0
  at t>0 ⟺ c₀<0; J < 0 ∀c₀ at t<0.

N22-12 the ORDER SIGNATURE: at c₀=−2 the J-nodes fire at
  ORDER 2 (margin/t² finite nonzero: root −1, branch_A
  −1/(1+t), N_G −1, LEAF_G −1/2) while N_F, LEAF_F fire at
  ORDER 1 (margin/t: t+c₀ and (t+c₀)/2, nonzero at c₀=−2) and
  branch_B at order 1 (−t, slope −1) — THE SILENCE IS THE
  JET-LEVEL ORDER DROP, uniform across the J-nodes. At c₀=2
  every node is LOUD order 1 with jet coefficient 2+c₀ = 4.

N22-13 REGRESSION: the c₀=0 column REPRODUCES (λ19)/probe 21
  EXACTLY (all margins, dims, censuses; the machine loop
  re-verifies D4 against the shifted family at c₀=0).

HONEST RECORD (pre-run; the derivation catches, all BEFORE
run-1):
(ν1) THE CONVENTION CATCH: pass 1 wrongly treated the region
  walls (F, G) as DOMAIN rows for the walk-node margins; the
  registered D4 evidence overthrew it — N_G down in (λ19) has
  dim None (the region dead) with the margin DEFINED (−5/4 =
  the w=0 evaluation over slice∩box), and the D4 branch_A-down
  prose pins the live zeros at u+2 = s = 0 (the BOX floor
  s = 0, not the region floor s = t < 0). All walk-node margins
  re-derived over slice∩box with the walls as pure ENTRIES;
  only the root LP keeps the region as domain. This overthrew
  pass-1's branch_A up (c₀=−2) and branch_B up (c₀=−2) values.
(ν2) branch_A up at c₀=−2: pass 1 said −t² (a "cap clip" —
  wrong domain); the corrected law is the (B,G) RIDGE AT THE
  BOX CORNER z=0 with value J/(1+t) = −t²/(1+t) — a NEW
  denominator (1+t), the family's first regime-dependent
  per-type denominator.
(ν3) branch_B up at c₀=−2: pass 1 said DEAD (region-domain);
  the box-only domain is w ∈ [2,4] (the ride ≥ 0 is a BOX
  row) — ALIVE, firing at the box corner w = −c₀ = 2 with the
  G-entry value −t; the dead region shows up ONLY in the dim
  (None) — the D2-lesson distinction.
(ν4) an arithmetic scare in pass 2 (J at c₀=2, t=1/2
  miscomputed as 7/2 instead of 7/4, briefly suggesting an
  F-cap violation in N_G) — caught by direct re-evaluation;
  the cap F = 2−2t = 1 > 7/12 = J/3 stands.
(ν5) the third-pass box-audit catches: (i) the root-down
  c₀>0 A=B balance point x₁ = ts/2+t−2 is OUTSIDE the box
  (t<0 ⟹ x₁ < −2), so the VERTEX wins with c₀t — the
  (A+B)/2 bound c₀t/2 is NOT attained; (ii) the root-down
  sliver at s ∈ [t, 0) I initially computed is killed by the
  BOX floor s ≥ 0 (x₃+2 ≥ 0), which is what makes D4's
  root-down dim 0 rather than 3; (iii) the branch_B ride
  t(c₀+w)/2 comes from the SHIFTED frame x₀B — at c₀=0 it
  reduces to D4's tw/2 exactly.

[(p22-1) CORRECTION, dated 2026-11-19, after run-1 (4 FAILs
out of 824 checks; the run preserved verbatim at
m007_sidefree_probe22-run1-FAILED.txt). Two distinct causes.
(i) A PROBE-CODE bug: the branch_B witness branch-chain let the
c0=0, t<0 case fall into the DEAD (c0>0) branch — the
margin/dim table checks were RIGHT (0/0, D4's vertex live
zeros); only the witness label was wrong. (ii) A GENUINE
PREDICTION ERROR at c0=2, t=1/2: the pre-registered (ride,G)
tent value J/(2+t) = 7/10 is NOT attained — at the tent w* = 4/5
the floor entry F = w*−t = 3/10 dominates. The machine LP gives
1/2, revealing a branch_B UP REGIME SWITCH at t = 2/(3+c0)
(equivalently w* = 1, the three-way (F,ride,G) tie at the
t-free point w=1): for t ≤ 2/(3+c0) the (ride,G) tent J/(2+t);
for t > 2/(3+c0) the STATIC (F,G) INTERIOR TENT at w = 1 with
value 1−t — the two moving walls' OWN tent, J-INDEPENDENT,
continuously extending the t=0 value 1 (where the ride is
vacuous and this same (F,G) tent fires). The min-law
BM = min(J/(2+t), 1−t) covers both regimes for c0 ∈ {0,2,−1}
(at c0 ∈ {0,−1} the boundary 2/(3+c0) ≥ 1 lies above the grid,
so the (ride,G) tent always wins — D4 untouched); c0=−2 keeps
its corner law −t (the tent is box-INFEASIBLE there — a
different mechanism). Corrected: BM(c0=2, t=1/2) = 1/2. The
near-0 order law is INTACT: the (ride,G) regime governs t → 0+
with first-order slope (2+c0)/2 = 2 at c0=2 (the N22-12 loud
check for branch_B now uses t=1/4, inside that regime). The
N22-5 law text above stands with this bracketed regime
correction. No other table entry changed.]

Output preserved in m007_sidefree_probe22-output.txt.
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HERE = os.path.dirname(os.path.abspath(__file__))
P8 = _load("m007p8", os.path.join(HERE, "m007_sidefree_probe8.py"))
P16 = _load("m007p16", os.path.join(HERE, "m007_sidefree_probe16.py"))

check = P8.check
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX3 = P16.BOX3
root_s3 = P16.root_s3
cross3 = P16.cross3
vac = P16.vac
restrict = P8.P7.restrict
eval_form = P8.P7.eval_form

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
C0S = (F(0), F(2), F(-1), F(-2))


def tab(d0, d1, d2, d3, d4):
    return {F(-1, 2): d0, F(-1, 4): d1, F(0): d2,
            F(1, 4): d3, F(1, 2): d4}


# ---- root margins: S_TAB[c0][t] -----------------------------------
S_TAB = {
    F(0):  tab(0, 0, 0, F(7, 32), F(3, 8)),
    F(2):  tab(-1, F(-1, 2), 0, F(15, 32), F(7, 8)),
    F(-1): tab(F(1, 4), F(1, 8), 0, F(3, 32), F(1, 8)),
    F(-2): tab(F(1, 2), F(1, 4), 0, F(-1, 16), F(-1, 4)),
}
RDIM = {
    F(0):  tab(0, 0, 1, 3, 3),
    F(2):  tab(None, None, 1, 3, 3),
    F(-1): tab(3, 3, 1, 3, 3),
    F(-2): tab(3, 3, 1, None, None),
}
# ---- branch_A ------------------------------------------------------
AM_TAB = {
    F(0):  tab(0, 0, 0, F(7, 52), F(3, 14)),
    F(2):  tab(-1, F(-1, 2), 0, F(15, 52), F(1, 2)),
    F(-1): tab(F(1, 7), F(1, 13), 0, F(3, 52), F(1, 14)),
    F(-2): tab(F(2, 7), F(2, 13), 0, F(-1, 20), F(-1, 6)),
}
ADIM = {
    F(0):  tab(0, 0, 1, 2, 2),
    F(2):  tab(None, None, 1, 2, 2),
    F(-1): tab(2, 2, 1, 2, 2),
    F(-2): tab(2, 2, 1, None, None),
}
# ---- branch_B ------------------------------------------------------
BM_TAB = {
    F(0):  tab(0, 0, 1, F(7, 36), F(3, 10)),
    F(2):  tab(None, None, 1, F(5, 12), F(1, 2)),  # (p22-1) corrected
    F(-1): tab(F(1, 5), F(1, 9), 1, F(1, 12), F(1, 10)),
    F(-2): tab(F(2, 5), F(2, 9), 1, F(-1, 4), F(-1, 2)),
}
BDIM = {
    F(0):  tab(0, 0, 1, 1, 1),
    F(2):  tab(None, None, 1, 1, 1),
    F(-1): tab(1, 1, 1, 1, 1),
    F(-2): tab(1, 1, 1, None, None),
}
# ---- N_F -------------------------------------------------------------
NFM_TAB = {
    F(0):  tab(None, None, 0, F(1, 48), F(1, 12)),
    F(2):  tab(None, None, 0, F(3, 16), F(5, 12)),
    F(-1): tab(None, None, 0, F(-3, 16), F(-1, 4)),
    F(-2): tab(None, None, 0, F(-7, 16), F(-3, 4)),
}
NFDIM = {
    F(0):  tab(None, None, 0, 1, 1),
    F(2):  tab(None, None, 0, 1, 1),
    F(-1): tab(None, None, 0, None, None),
    F(-2): tab(None, None, 0, None, None),
}
# ---- N_G -------------------------------------------------------------
NGM_TAB = {
    F(0):  tab(F(-5, 4), F(-9, 16), 0, F(7, 48), F(1, 4)),
    F(2):  tab(F(-9, 4), F(-17, 16), 0, F(5, 16), F(7, 12)),
    F(-1): tab(F(-3, 4), F(-5, 16), 0, F(1, 16), F(1, 12)),
    F(-2): tab(F(-1, 4), F(-1, 16), 0, F(-1, 16), F(-1, 4)),
}
NGDIM = {
    F(0):  tab(None, None, 0, 1, 1),
    F(2):  tab(None, None, 0, 1, 1),
    F(-1): tab(None, None, 0, 1, 1),
    F(-2): tab(None, None, 0, None, None),
}
# ---- LEAF_F ----------------------------------------------------------
LFM_TAB = {
    F(0):  tab(F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8)),
    F(2):  tab(F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
    F(-1): tab(F(-1, 2), F(-1, 4), 2, F(-3, 32), F(-1, 8)),
    F(-2): tab(F(-1, 2), F(-1, 4), 2, F(-7, 32), F(-3, 8)),
}
LFDIM = {
    F(0):  tab(None, None, 0, 0, 0),
    F(2):  tab(None, None, 0, 0, 0),
    F(-1): tab(None, None, 0, None, None),
    F(-2): tab(None, None, 0, None, None),
}
# ---- LEAF_G ----------------------------------------------------------
LGM_TAB = {
    F(0):  tab(F(-5, 8), F(-9, 32), 2, F(7, 32), F(3, 8)),
    F(2):  tab(F(-9, 8), F(-17, 32), 2, F(15, 32), F(7, 8)),
    F(-1): tab(F(-3, 8), F(-5, 32), 2, F(3, 32), F(1, 8)),
    F(-2): tab(F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8)),
}
LGDIM = {
    F(0):  tab(None, None, 0, 0, 0),
    F(2):  tab(None, None, 0, 0, 0),
    F(-1): tab(None, None, 0, 0, 0),
    F(-2): tab(None, None, 0, None, None),
}

X1P = (F(1), F(0), F(0), F(2))   # x1 + 2
X2P = (F(0), F(1), F(0), F(2))   # x2 + 2
X3P = (F(0), F(0), F(1), F(2))   # x3 + 2

VERTEX = (F(-2), F(-2), F(-2))


def det3(a, b, c):
    """Exact det of the 3x3 matrix with COLUMNS a, b, c (= a.(b x c))."""
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            + a[1] * (b[2] * c[0] - b[0] * c[2])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def main():
    print("M007 §6.7 probe 22: family D4(nu; c0) — the (nu)-test")
    print("(the B-rate c0-shift; the B1 = -(2+c0) cancellation at")
    print(" c0 = -2; pre-registered)")
    fails = []
    # ---- N22-10 t=0 leaf censuses (c0-free points and forms)
    r_F0 = (F(-2), F(-2), F(-2))
    fails = check("N22-10 t=0: LEAF_F TRIPLE vacuity + G kept (2)",
                  vac(X1P, r_F0, ()) and vac(X2P, r_F0, ())
                  and vac(X3P, r_F0, ())
                  and not vac((F(0), F(0), F(-1), F(0)), r_F0, ()),
                  fails)
    r_G0 = (F(-2), F(-2), F(0))
    fails = check("N22-10 t=0: LEAF_G x1+2, x2+2 vacuous; x3+2 = 2, "
                  "F = 2 kept",
                  vac(X1P, r_G0, ()) and vac(X2P, r_G0, ())
                  and not vac(X3P, r_G0, ())
                  and not vac((F(0), F(0), F(1), F(2)), r_G0, ()),
                  fails)
    for c0 in C0S:
        print(f"--- c0 = {c0} ---")
        for t in TS:
            Af = (F(1), F(-1), F(0), F(0))
            Bf = (F(-1), F(-1), t, (2 + c0) * t - F(4))
            Ff = (F(0), F(0), F(1), 2 - t)
            Gf = (F(0), F(0), F(-1), -t)
            J = t * (2 + c0 - t)
            JF = t * (t + c0)
            # ==== N22-1 root
            rowA = ((F(1), F(-1), F(0), F(-1)), F(0))
            rowB = ((F(-1), F(-1), t, F(-1)), F(4) - (2 + c0) * t)
            walls = [((F(0), F(0), F(1), F(0)), t - F(2)),
                     ((F(0), F(0), F(-1), F(0)), t)]
            s = root_s3(rowA, rowB, walls)
            fails = check(f"N22-1 c0={c0} t={t}: s = {s} "
                          f"(want {S_TAB[c0][t]})",
                          s == S_TAB[c0][t], fails)
            if t > 0 and c0 > F(-2):
                v = J / 2
                wp = (v - F(2), F(-2), -t)
                fails = check(f"N22-1b c0={c0} t={t}: balance witness "
                              f"A=B=v={v} ON the cap (F={eval_form(Ff, wp)} "
                              ">= 0)",
                              eval_form(Af, wp) == v
                              and eval_form(Bf, wp) == v
                              and eval_form(Ff, wp) >= 0
                              and eval_form(Gf, wp) == 0, fails)
            elif t > 0:
                v = J
                wp = (F(-2), F(-2), -t)
                fails = check(f"N22-1b c0={c0} t={t}: corner witness "
                              f"A=0 >= B={v} (the balance is "
                              "box-infeasible when J < 0)",
                              eval_form(Af, wp) == 0
                              and eval_form(Bf, wp) == v
                              and eval_form(Ff, wp) >= 0
                              and eval_form(Gf, wp) == 0, fails)
            elif t < 0 and c0 < 0:
                v = c0 * t / 2
                wp = (v - F(2), F(-2), F(-2))
                fails = check(f"N22-1b c0={c0} t={t}: balance witness "
                              f"A=B=v={v} at the box floor s=0",
                              eval_form(Af, wp) == v
                              and eval_form(Bf, wp) == v
                              and eval_form(Ff, wp) == -t
                              and eval_form(Gf, wp) == 2 - t, fails)
            elif t < 0 and c0 > 0:
                v = c0 * t
                fails = check(f"N22-1b c0={c0} t={t}: VERTEX witness "
                              f"A=0 >= B=c0t={v} (the balance point is "
                              "outside the box)",
                              eval_form(Af, VERTEX) == 0
                              and eval_form(Bf, VERTEX) == v
                              and eval_form(Ff, VERTEX) == -t
                              and eval_form(Gf, VERTEX) == 2 - t, fails)
            else:
                fails = check(f"N22-1b c0={c0} t={t}: vertex attains 0 "
                              "(A=B=0, F, G >= 0)",
                              eval_form(Af, VERTEX) == 0
                              and eval_form(Bf, VERTEX) == 0
                              and eval_form(Ff, VERTEX) >= 0
                              and eval_form(Gf, VERTEX) >= 0, fails)
            # ==== N22-2 root dim + M' dim + cross
            ent_root = ([("A", Af, F(1)), ("B", Bf, F(1)),
                         ("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3)
            fails = check(f"N22-2 c0={c0} t={t}: root dim "
                          f"(want {RDIM[c0][t]})",
                          dim_of(ent_root, 3) == RDIM[c0][t], fails)
            ent_mp = [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3
            fails = check(f"N22-2 c0={c0} t={t}: M' dim (want 3)",
                          dim_of(ent_mp, 3) == 3, fails)
            cp = cross3(Af[:3], Bf[:3])
            fails = check(f"N22-2 c0={c0} t={t}: cross {cp} = "
                          "(-t,-t,-2) != 0 (c0-free)",
                          cp == (-t, -t, F(-2)), fails)
            # ==== N22-3 branch_A
            x0A = (F(0), F(0), F(0))
            ZA = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
            fails = check(f"N22-3 c0={c0} t={t}: branch_A frame",
                          frame_ok([Af], x0A, ZA), fails)
            entA = [("B", Bf, F(1)), ("F", Ff, F(1)),
                    ("G", Gf, F(1))] + BOX3
            dA = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1))] + entA, 3)
            fails = check(f"N22-3 c0={c0} t={t}: branch_A dim "
                          f"(want {ADIM[c0][t]})",
                          dA == ADIM[c0][t], fails)
            mA = node_margin_box(entA, x0A, ZA)
            fails = check(f"N22-3 c0={c0} t={t}: branch_A margin {mA} "
                          f"(want {AM_TAB[c0][t]})",
                          mA == AM_TAB[c0][t], fails)
            if t > 0 and c0 > F(-2):
                vA = J / (3 + t)
                pA = (vA - F(2), vA - F(2), -t - vA)
                fails = check(f"N22-3b c0={c0} t={t}: cap-tent tie "
                              f"x1+2 = B = G = {vA}, F above",
                              eval_form(X1P, pA) == vA
                              and eval_form(Bf, pA) == vA
                              and eval_form(Gf, pA) == vA
                              and eval_form(Ff, pA) >= vA, fails)
            elif t > 0:
                vA = J / (1 + t)
                s_star = (2 + t) / (1 + t)
                pA2 = (F(-2), F(-2), s_star - F(2))
                fails = check(f"N22-3b c0={c0} t={t}: the (B,G) RIDGE "
                              f"AT THE BOX CORNER z=0: B = G = {vA}, "
                              "z = 0 >= v, F, x3+2 above",
                              eval_form(Bf, pA2) == vA
                              and eval_form(Gf, pA2) == vA
                              and eval_form(X1P, pA2) == 0
                              and eval_form(Ff, pA2) >= vA
                              and eval_form(X3P, pA2) >= vA, fails)
            elif t < 0 and c0 < 0:
                w = c0 * t / (3 - t)
                pA3 = (w - F(2), w - F(2), w - F(2))
                fails = check(f"N22-3b c0={c0} t={t}: DIAGONAL tent "
                              f"three-way tie B = x1+2 = x3+2 = {w}, "
                              "F, G above",
                              eval_form(Bf, pA3) == w
                              and eval_form(X1P, pA3) == w
                              and eval_form(X3P, pA3) == w
                              and eval_form(Ff, pA3) >= w
                              and eval_form(Gf, pA3) >= w, fails)
            elif t < 0:
                v = c0 * t
                fails = check(f"N22-3b c0={c0} t={t}: VERTEX witness "
                              f"B=c0t={v} <= x1+2 = x3+2 = 0, "
                              "F, G above",
                              eval_form(Bf, VERTEX) == v
                              and eval_form(X1P, VERTEX) == 0
                              and eval_form(X3P, VERTEX) == 0
                              and eval_form(Ff, VERTEX) >= v
                              and eval_form(Gf, VERTEX) >= v, fails)
            else:
                fails = check(f"N22-3b c0={c0} t={t}: vertex live zeros "
                              "(B=0, x1+2=0, s=0, F, G >= 0)",
                              eval_form(Bf, VERTEX) == 0
                              and eval_form(X1P, VERTEX) == 0
                              and eval_form(X3P, VERTEX) == 0
                              and eval_form(Ff, VERTEX) >= 0
                              and eval_form(Gf, VERTEX) >= 0, fails)
            # ==== N22-5 branch_B
            x0B = (c0 * t / 2 - F(2), c0 * t / 2 - F(2), F(-2))
            ZB = ((t / 2, t / 2, F(1)),)
            fails = check(f"N22-5 c0={c0} t={t}: branch_B frame "
                          "(x0B shifted by tc0/2)",
                          frame_ok([Af, Bf], x0B, ZB), fails)
            entB = [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3
            dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                         ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entB, 3)
            fails = check(f"N22-5 c0={c0} t={t}: branch_B dim "
                          f"(want {BDIM[c0][t]})",
                          dB == BDIM[c0][t], fails)
            mB = node_margin_box(entB, x0B, ZB)
            fails = check(f"N22-5 c0={c0} t={t}: branch_B margin {mB} "
                          f"(want {BM_TAB[c0][t]})",
                          mB == BM_TAB[c0][t], fails)
            if t > 0 and c0 > F(-2) and t * (3 + c0) <= 2:
                vB = J / (2 + t)
                w_star = (4 - 2 * t - t * c0) / (2 + t)
                pB = (c0 * t / 2 + t * w_star / 2 - F(2),
                      c0 * t / 2 + t * w_star / 2 - F(2),
                      w_star - F(2))
                fails = check(f"N22-5b c0={c0} t={t}: (ride,G) tent tie "
                              f"ride = G = {vB}, F, x3+2 above",
                              eval_form(X1P, pB) == vB
                              and eval_form(Gf, pB) == vB
                              and eval_form(Ff, pB) >= vB
                              and eval_form(X3P, pB) >= vB, fails)
            elif t > 0 and c0 > F(-2):
                # (p22-1) the STATIC (F,G) interior tent at w=1
                vB = 1 - t
                pB4 = (c0 * t / 2 + t / 2 - F(2),
                       c0 * t / 2 + t / 2 - F(2), F(-1))
                fails = check(f"N22-5b c0={c0} t={t}: the STATIC (F,G) "
                              f"tent at w=1 (past the regime boundary "
                              f"t = 2/(3+c0)): F = G = 1-t = {vB}, "
                              "ride, x3+2 above",
                              eval_form(Ff, pB4) == vB
                              and eval_form(Gf, pB4) == vB
                              and eval_form(X1P, pB4) >= vB
                              and eval_form(X3P, pB4) >= vB, fails)
            elif t > 0:
                pB2 = (F(-2), F(-2), F(0))
                w_tent = 4 / (2 + t)
                fails = check(f"N22-5b c0={c0} t={t}: BOX CORNER "
                              f"w=-c0=2: G = -t = {BM_TAB[c0][t]}, "
                              f"ride = 0 >= v, F, x3+2 above; the tent "
                              f"w* = {w_tent} < 2 = the box floor "
                              "(infeasible)",
                              eval_form(Gf, pB2) == -t
                              and eval_form(Gf, pB2) == BM_TAB[c0][t]
                              and eval_form(X1P, pB2) == 0
                              and eval_form(Ff, pB2) >= -t
                              and eval_form(X3P, pB2) >= -t
                              and w_tent < 2, fails)
            elif t < 0 and c0 < 0:
                vB = c0 * t / (2 - t)
                w_star = c0 * t / (2 - t)
                pB3 = (c0 * t / 2 + t * w_star / 2 - F(2),
                       c0 * t / 2 + t * w_star / 2 - F(2),
                       w_star - F(2))
                fails = check(f"N22-5b c0={c0} t={t}: (ride,w) tent tie "
                              f"ride = x3+2 = {vB}, F, G above",
                              eval_form(X1P, pB3) == vB
                              and eval_form(X3P, pB3) == vB
                              and eval_form(Ff, pB3) >= vB
                              and eval_form(Gf, pB3) >= vB, fails)
            elif t < 0 and c0 == 0:
                fails = check(f"N22-5b c0={c0} t={t}: vertex w=0 live "
                              "zeros (x1+2 = x3+2 = 0, "
                              f"F = {-t} >= 0) — D4's down case",
                              eval_form(X1P, VERTEX) == 0
                              and eval_form(X3P, VERTEX) == 0
                              and eval_form(Ff, VERTEX) >= 0
                              and BM_TAB[c0][t] == 0, fails)
            elif t == 0:
                p0 = (F(-2), F(-2), F(-1))
                fails = check(f"N22-5b c0={c0} t=0: the (F,G) interior "
                              "tent: F = G = 1 at w=1 (c0-free)",
                              eval_form(Ff, p0) == 1
                              and eval_form(Gf, p0) == 1
                              and BM_TAB[c0][F(0)] == 1, fails)
            else:
                fails = check(f"N22-5b c0={c0} t={t}: DEAD (c0 > 0, "
                              "t < 0): margin None, dim None — the "
                              "ride t(c0+w)/2 < 0 on the whole box "
                              "domain",
                              BM_TAB[c0][t] is None
                              and BDIM[c0][t] is None, fails)
            # N22-5c branch_B census
            if t == 0:
                fails = check(f"N22-5c c0={c0} t=0: ride x1+2, x2+2 "
                              "VACUOUS on the line",
                              vac(X1P, x0B, ZB) and vac(X2P, x0B, ZB),
                              fails)
            else:
                g1, c1 = restrict(X1P, x0B, ZB)
                fails = check(f"N22-5c c0={c0} t={t}: ride KEPT, "
                              f"VARYING (grad {g1}, const {c1} = "
                              "tc0/2)",
                              (not vac(X1P, x0B, ZB)) and any(g1)
                              and c1 == c0 * t / 2, fails)
            fails = check(f"N22-5c c0={c0} t={t}: x3+2 kept on the "
                          "line",
                          not vac(X3P, x0B, ZB), fails)
            fails = check(f"N22-5c c0={c0} t={t}: G kept on the line",
                          not vac(Gf, x0B, ZB), fails)
            # ==== N22-6 N_F
            x0NF = (F(-2), F(-2), F(-2) + t)
            ZNF = ((F(1), F(1), F(0)),)
            fails = check(f"N22-6 c0={c0} t={t}: N_F frame",
                          frame_ok([Af, Ff], x0NF, ZNF), fails)
            entNF = [("B", Bf, F(1)), ("G", Gf, F(1))] + BOX3
            dNF = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                          ("gF", Ff, F(1)), ("gF", Ff, F(-1))] + entNF,
                          3)
            fails = check(f"N22-6 c0={c0} t={t}: N_F dim "
                          f"(want {NFDIM[c0][t]})",
                          dNF == NFDIM[c0][t], fails)
            mNF = node_margin_box(entNF, x0NF, ZNF)
            fails = check(f"N22-6 c0={c0} t={t}: N_F margin {mNF} "
                          f"(want {NFM_TAB[c0][t]})",
                          mNF == NFM_TAB[c0][t], fails)
            if t > 0 and c0 >= 0:
                wN = JF / 3
                pNF = (wN - F(2), wN - F(2), t - F(2))
                fails = check(f"N22-6b c0={c0} t={t}: (B,w) tent tie "
                              f"B = w = {wN}, caps above",
                              eval_form(Bf, pNF) == wN
                              and eval_form(X1P, pNF) == wN
                              and eval_form(Gf, pNF) == 2 - 2 * t
                              and (2 - 2 * t) >= wN
                              and eval_form(X3P, pNF) == t
                              and t >= wN, fails)
            elif t > 0:
                pNF2 = (F(-2), F(-2), t - F(2))
                fails = check(f"N22-6b c0={c0} t={t}: w=0 CORNER: "
                              f"B = J_F = {JF} < 0, x1+2 = 0 >= v, "
                              "caps above",
                              eval_form(Bf, pNF2) == JF
                              and JF == NFM_TAB[c0][t] and JF < 0
                              and eval_form(X1P, pNF2) == 0
                              and eval_form(X3P, pNF2) == t
                              and eval_form(Gf, pNF2) == 2 - 2 * t,
                              fails)
            elif t == 0:
                fails = check(f"N22-6b c0={c0} t=0: B = 0 at the vertex "
                              "(the single-point region)",
                              eval_form(Bf, VERTEX) == 0, fails)
            else:
                fails = check(f"N22-6b c0={c0} t={t}: N_F EMPTY down "
                              "(x3 = t-2 < -2 exits the box)",
                              NFM_TAB[c0][t] is None
                              and NFDIM[c0][t] is None, fails)
            g3, c3 = restrict(X3P, x0NF, ZNF)
            if t == 0:
                fails = check(f"N22-6c c0={c0} t=0: x3+2 vacuous on "
                              "the floor chord",
                              vac(X3P, x0NF, ZNF), fails)
            else:
                fails = check(f"N22-6c c0={c0} t={t}: x3+2 live "
                              f"constant {c3}",
                              (not vac(X3P, x0NF, ZNF)) and c3 == t,
                              fails)
            gG, cG = restrict(Gf, x0NF, ZNF)
            fails = check(f"N22-6c c0={c0} t={t}: G live constant "
                          f"{cG} kept (c0-free)",
                          (not vac(Gf, x0NF, ZNF)) and cG == 2 - 2 * t,
                          fails)
            # ==== N22-7 N_G
            x0NG = (F(-2), F(-2), -t)
            ZNG = ((F(1), F(1), F(0)),)
            fails = check(f"N22-7 c0={c0} t={t}: N_G frame",
                          frame_ok([Af, Gf], x0NG, ZNG), fails)
            entNG = [("B", Bf, F(1)), ("F", Ff, F(1))] + BOX3
            dNG = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                          ("gG", Gf, F(1)), ("gG", Gf, F(-1))] + entNG,
                          3)
            fails = check(f"N22-7 c0={c0} t={t}: N_G dim "
                          f"(want {NGDIM[c0][t]})",
                          dNG == NGDIM[c0][t], fails)
            mNG = node_margin_box(entNG, x0NG, ZNG)
            fails = check(f"N22-7 c0={c0} t={t}: N_G margin {mNG} "
                          f"(want {NGM_TAB[c0][t]})",
                          mNG == NGM_TAB[c0][t], fails)
            if t > 0 and c0 > F(-2):
                wG = J / 3
                pNG = (wG - F(2), wG - F(2), -t)
                fails = check(f"N22-7b c0={c0} t={t}: (B,w) tent tie "
                              f"B = w = {wG}, F, x3+2 above",
                              eval_form(Bf, pNG) == wG
                              and eval_form(X1P, pNG) == wG
                              and eval_form(Ff, pNG) == 2 - 2 * t
                              and (2 - 2 * t) >= wG
                              and eval_form(X3P, pNG) == 2 - t
                              and (2 - t) >= wG, fails)
            elif t > 0:
                pNG2 = (F(-2), F(-2), -t)
                fails = check(f"N22-7b c0={c0} t={t}: w=0 CORNER: "
                              f"B = J = {J} < 0, x1+2 = 0 >= v, "
                              "F, x3+2 above",
                              eval_form(Bf, pNG2) == J
                              and J == NGM_TAB[c0][t] and J < 0
                              and eval_form(X1P, pNG2) == 0
                              and eval_form(Ff, pNG2) == 2 - 2 * t
                              and eval_form(X3P, pNG2) == 2 - t,
                              fails)
            elif t == 0:
                fails = check(f"N22-7b c0={c0} t=0: B = 0 at the vertex",
                              eval_form(Bf, VERTEX) == 0, fails)
            else:
                fails = check(f"N22-7b c0={c0} t={t}: DOWN = the w=0 "
                              f"EVALUATION B = J = {J} (region dead, "
                              "margin DEFINED — the D2-lesson "
                              "distinction)",
                              NGM_TAB[c0][t] == J
                              and eval_form(Bf, x0NG) == J
                              and NGDIM[c0][t] is None, fails)
            gF2, cF2 = restrict(Ff, x0NG, ZNG)
            fails = check(f"N22-7c c0={c0} t={t}: F live constant "
                          f"{cF2} kept (c0-free)",
                          (not vac(Ff, x0NG, ZNG))
                          and cF2 == 2 - 2 * t, fails)
            gX3, cX3 = restrict(X3P, x0NG, ZNG)
            fails = check(f"N22-7c c0={c0} t={t}: x3+2 live constant "
                          f"{cX3} kept",
                          (not vac(X3P, x0NG, ZNG)) and cX3 == 2 - t,
                          fails)
            # ==== N22-8 LEAF_F
            r_F = (t * (t + c0) / 2 - F(2), t * (t + c0) / 2 - F(2),
                   t - F(2))
            fails = check(f"N22-8 c0={c0} t={t}: LEAF_F frame",
                          frame_ok([Af, Ff, Bf], r_F, ()), fails)
            entLF = [("G", Gf, F(1))] + BOX3
            dLF = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                          ("gF", Ff, F(1)), ("gF", Ff, F(-1)),
                          ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entLF,
                         3)
            fails = check(f"N22-8 c0={c0} t={t}: LEAF_F dim "
                          f"(want {LFDIM[c0][t]})",
                          dLF == LFDIM[c0][t], fails)
            mLF = node_margin_box(entLF, r_F, ())
            fails = check(f"N22-8 c0={c0} t={t}: LEAF_F margin {mLF} "
                          f"(want {LFM_TAB[c0][t]})",
                          mLF == LFM_TAB[c0][t], fails)
            fails = check(f"N22-8 c0={c0} t={t}: slacks x1+2 = x2+2 = "
                          f"t(t+c0)/2 = {JF / 2}, x3+2 = t, "
                          "G = 2-2t",
                          eval_form(X1P, r_F) == JF / 2
                          and eval_form(X2P, r_F) == JF / 2
                          and eval_form(X3P, r_F) == t
                          and eval_form(Gf, r_F) == 2 - 2 * t, fails)
            # ==== N22-9 LEAF_G
            r_G = (J / 2 - F(2), J / 2 - F(2), -t)
            fails = check(f"N22-9 c0={c0} t={t}: LEAF_G frame",
                          frame_ok([Af, Gf, Bf], r_G, ()), fails)
            entLG = [("F", Ff, F(1))] + BOX3
            dLG = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                          ("gG", Gf, F(1)), ("gG", Gf, F(-1)),
                          ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entLG,
                         3)
            fails = check(f"N22-9 c0={c0} t={t}: LEAF_G dim "
                          f"(want {LGDIM[c0][t]})",
                          dLG == LGDIM[c0][t], fails)
            mLG = node_margin_box(entLG, r_G, ())
            fails = check(f"N22-9 c0={c0} t={t}: LEAF_G margin {mLG} "
                          f"(want {LGM_TAB[c0][t]})",
                          mLG == LGM_TAB[c0][t], fails)
            fails = check(f"N22-9 c0={c0} t={t}: slacks x1+2 = x2+2 = "
                          f"J/2 = {J / 2}, x3+2 = 2-t, F = 2-2t",
                          eval_form(X1P, r_G) == J / 2
                          and eval_form(X2P, r_G) == J / 2
                          and eval_form(X3P, r_G) == 2 - t
                          and eval_form(Ff, r_G) == 2 - 2 * t, fails)
        # ---- N22-4 the (nu)-algebra (per c0; t > 0 grid)
        for tt in (F(1, 4), F(1, 2)):
            u_col = (F(-2), F(0), F(1))
            s_col = (tt, F(-1), F(0))
            v_col = (F(-1), F(-1), F(-1))
            rhs = (F(4) - c0 * tt, tt - F(2), F(-2))
            D = det3(u_col, s_col, v_col)
            N = det3(u_col, s_col, rhs)
            fails = check(f"N22-4a c0={c0} t={tt}: D = {D} = -(3+t), "
                          f"N = {N} = t^2-(2+c0)t = -J — THE JET IS "
                          "THE CRAMER NUMERATOR",
                          D == -(3 + tt)
                          and N == tt * tt - (2 + c0) * tt
                          and N == -tt * (2 + c0 - tt), fails)
            alpha = F(1) / (3 + tt)
            beta = tt / (3 + tt)
            gamma = F(2) / (3 + tt)
            fails = check(f"N22-4d c0={c0} t={tt}: hull test at the "
                          "tie PASSES (alpha,beta,gamma = 1,t,2 over "
                          "3+t) — the candidate is a local max "
                          "whenever feasible",
                          alpha * F(-2) + gamma * F(1) == 0
                          and alpha * tt + beta * F(-1) == 0
                          and alpha + beta + gamma == 1
                          and alpha > 0 and beta > 0 and gamma > 0,
                          fails)
        u0 = (F(-2), F(0), F(1))
        s0 = (F(0), F(-1), F(0))
        s1 = (F(1), F(0), F(0))
        r0 = (F(4), F(-2), F(-2))
        r1 = (-c0, F(1), F(0))
        d_rhs1 = det3(u0, s0, r1)
        d_s1 = det3(u0, s1, r0)
        fails = check(f"N22-4b c0={c0}: the column-motion dets: "
                      f"det[u0,s0,rhs1] = {d_rhs1} (= -c0), "
                      f"det[u0,s1,r0] = {d_s1} (= -2, c0-free); "
                      f"B1 = their sum = {d_rhs1 + d_s1} = -(2+c0)",
                      d_rhs1 == -c0 and d_s1 == F(-2)
                      and d_rhs1 + d_s1 == -(2 + c0), fails)
        if c0 == -2:
            fails = check("N22-4b c0=-2: THE CANCELLATION IS REAL — "
                          "BOTH dets NONZERO (+2 and -2), B1 = 0",
                          d_rhs1 == 2 and d_s1 == -2, fails)
            for tt in (F(1, 4), F(1, 2)):
                v_tie = tt * (2 + c0 - tt) / (3 + tt)
                p_tie = (v_tie - F(2), v_tie - F(2), -tt - v_tie)
                fails = check(f"N22-4c c0=-2 t={tt}: the Cramer "
                              f"candidate v = J/(3+t) = {v_tie} < 0 "
                              "is BOX-INFEASIBLE (the tie contains "
                              "the box slack u+2 = v < 0)",
                              v_tie < 0
                              and eval_form(X1P, p_tie) == v_tie,
                              fails)
        # ---- N22-10 negative-kept leaf censuses (per c0)
        for tt in (F(-1, 4), F(1, 4)):
            r_F = (tt * (tt + c0) / 2 - F(2), tt * (tt + c0) / 2 - F(2),
                   tt - F(2))
            g1, c1 = restrict(X1P, r_F, ())
            g3, c3 = restrict(X3P, r_F, ())
            fails = check(f"N22-10 c0={c0} t={tt}: LEAF_F x1+2 KEPT = "
                          f"t(t+c0)/2 = {tt * (tt + c0) / 2}, x3+2 "
                          f"KEPT = t = {tt}",
                          (not vac(X1P, r_F, ()))
                          and c1 == tt * (tt + c0) / 2
                          and (not vac(X3P, r_F, ())) and c3 == tt,
                          fails)
            r_G = (tt * (2 + c0 - tt) / 2 - F(2),
                   tt * (2 + c0 - tt) / 2 - F(2), -tt)
            g1, c1 = restrict(X1P, r_G, ())
            fails = check(f"N22-10 c0={c0} t={tt}: LEAF_G x1+2 KEPT = "
                          f"J/2 = {tt * (2 + c0 - tt) / 2}",
                          (not vac(X1P, r_G, ()))
                          and c1 == tt * (2 + c0 - tt) / 2, fails)
        # ---- N22-11 closed forms + regimes (per c0)
        for tt in (F(1, 4), F(1, 2)):
            Jc = tt * (2 + c0 - tt)
            JFc = tt * (tt + c0)
            if c0 == -2:
                fails = check(f"N22-11 c0={c0} t={tt}: root = J "
                              "(order 2); branch_A = J/(1+t); "
                              "branch_B = -t; N_G = J",
                              S_TAB[c0][tt] == Jc
                              and AM_TAB[c0][tt] == Jc / (1 + tt)
                              and BM_TAB[c0][tt] == -tt
                              and NGM_TAB[c0][tt] == Jc, fails)
            else:
                fails = check(f"N22-11 c0={c0} t={tt}: the up-side "
                              "jet law: root = J/2; branch_A = "
                              "J/(3+t); branch_B = "
                              "min(J/(2+t), 1-t) (the (p22-1) "
                              "regime min-law); N_G = J/3",
                              S_TAB[c0][tt] == Jc / 2
                              and AM_TAB[c0][tt] == Jc / (3 + tt)
                              and BM_TAB[c0][tt] == min(Jc / (2 + tt),
                                                        1 - tt)
                              and NGM_TAB[c0][tt] == Jc / 3, fails)
            if c0 >= 0:
                fails = check(f"N22-11 c0={c0} t={tt}: N_F = J_F/3 "
                              "(tent regime)",
                              NFM_TAB[c0][tt] == JFc / 3, fails)
            else:
                fails = check(f"N22-11 c0={c0} t={tt}: N_F = J_F "
                              "(corner regime, t+c0 < 0)",
                              NFM_TAB[c0][tt] == JFc, fails)
            fails = check(f"N22-11 c0={c0} t={tt}: LEAF_F = "
                          "min(2-2t, J_F/2, t); LEAF_G = J/2",
                          LFM_TAB[c0][tt] == min(2 - 2 * tt, JFc / 2,
                                                 tt)
                          and LGM_TAB[c0][tt] == Jc / 2, fails)
            fails = check(f"N22-11 c0={c0} t={tt}: regimes: J < 0 "
                          "<=> c0 = -2; J_F < 0 <=> c0 < 0",
                          (Jc < 0) == (c0 == -2)
                          and (JFc < 0) == (c0 < 0), fails)
        for tt in (F(-1, 2), F(-1, 4)):
            Jc = tt * (2 + c0 - tt)
            want_s = (c0 * tt / 2 if c0 < 0
                      else (c0 * tt if c0 > 0 else 0))
            want_a = (c0 * tt / (3 - tt) if c0 < 0
                      else (c0 * tt if c0 > 0 else 0))
            fails = check(f"N22-11 c0={c0} t={tt}: down-side root = "
                          f"{want_s}, branch_A = {want_a} (the "
                          "piecewise c0-jets)",
                          S_TAB[c0][tt] == want_s
                          and AM_TAB[c0][tt] == want_a, fails)
            if c0 < 0:
                fails = check(f"N22-11 c0={c0} t={tt}: branch_B = "
                              "c0t/(2-t) (the (ride,w) tent)",
                              BM_TAB[c0][tt] == c0 * tt / (2 - tt),
                              fails)
            elif c0 == 0:
                fails = check(f"N22-11 c0={c0} t={tt}: branch_B = 0 "
                              "down (D4)",
                              BM_TAB[c0][tt] == 0, fails)
            else:
                fails = check(f"N22-11 c0={c0} t={tt}: branch_B DEAD "
                              "(None) down",
                              BM_TAB[c0][tt] is None, fails)
            fails = check(f"N22-11 c0={c0} t={tt}: N_G = J down "
                          "(J < 0 at t < 0 for ALL c0); LEAF_F = t; "
                          "LEAF_G = J/2",
                          Jc < 0
                          and NGM_TAB[c0][tt] == Jc
                          and LFM_TAB[c0][tt] == tt
                          and LGM_TAB[c0][tt] == Jc / 2, fails)
        # ---- N22-12 the order signature
        if c0 == -2:
            for tt in (F(1, 4), F(1, 2)):
                fails = check(f"N22-12 c0=-2 t={tt}: the J-nodes are "
                              "ORDER 2: root/t^2 = -1, "
                              "branch_A/t^2 = -1/(1+t), "
                              "N_G/t^2 = -1, LEAF_G/t^2 = -1/2",
                              S_TAB[c0][tt] / (tt * tt) == -1
                              and AM_TAB[c0][tt] / (tt * tt)
                              == -1 / (1 + tt)
                              and NGM_TAB[c0][tt] / (tt * tt) == -1
                              and LGM_TAB[c0][tt] / (tt * tt)
                              == F(-1, 2), fails)
                fails = check(f"N22-12 c0=-2 t={tt}: the J_F/branch_B "
                              "nodes stay ORDER 1: N_F/t = t+c0 = "
                              f"{tt + c0}, LEAF_F/t = (t+c0)/2, "
                              "branch_B/t = -1",
                              NFM_TAB[c0][tt] / tt == tt + c0
                              and LFM_TAB[c0][tt] / tt == (tt + c0) / 2
                              and BM_TAB[c0][tt] / tt == -1, fails)
        if c0 == 2:
            for tt in (F(1, 4), F(1, 2)):
                fails = check(f"N22-12 c0=2 t={tt}: root, branch_A, "
                              "N_G, LEAF_G, N_F LOUD order 1 with "
                              "jet coefficient 2+c0 = 4 (branch_B "
                              "checked at t=1/4, its near-0 regime)",
                              S_TAB[c0][tt] / tt == (4 - tt) / 2
                              and AM_TAB[c0][tt] / tt
                              == (4 - tt) / (3 + tt)
                              and NGM_TAB[c0][tt] / tt == (4 - tt) / 3
                              and LGM_TAB[c0][tt] / tt == (4 - tt) / 2
                              and NFM_TAB[c0][tt] / tt == (tt + 2) / 3,
                              fails)
            fails = check("N22-12 c0=2 t=1/4: branch_B LOUD order 1 "
                          "in the (ride,G) regime: BM/t = 5/3 "
                          "(near-0 slope (2+c0)/2 = 2)",
                          BM_TAB[F(2)][F(1, 4)] / F(1, 4) == F(5, 3),
                          fails)
    # ---- N22-13 the c0=0 regression against (lambda 19)/D4
    fails = check("N22-13 REGRESSION: the c0=0 column IS "
                  "(lambda 19)/D4 (spot: S(1/4)=7/32, AM(1/2)=3/14, "
                  "BM(1/4)=7/36, NGM(-1/2)=-5/4, LFM(0)=2, "
                  "LGM(1/2)=3/8, ADIM(0)=1, NGDIM(-1/4)=None)",
                  S_TAB[F(0)][F(1, 4)] == F(7, 32)
                  and AM_TAB[F(0)][F(1, 2)] == F(3, 14)
                  and BM_TAB[F(0)][F(1, 4)] == F(7, 36)
                  and NGM_TAB[F(0)][F(-1, 2)] == F(-5, 4)
                  and LFM_TAB[F(0)][F(0)] == 2
                  and LGM_TAB[F(0)][F(1, 2)] == F(3, 8)
                  and ADIM[F(0)][F(0)] == 1
                  and NGDIM[F(0)][F(-1, 4)] is None, fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
