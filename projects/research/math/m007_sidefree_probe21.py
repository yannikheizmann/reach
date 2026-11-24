#!/usr/bin/env python3
"""M007 §6.7 probe 21 (2026-11-19, session 25, seventh unit):
family D4 = D3-floor + the MOVING CAP — the doubly-moving-slab
family, GAP A's first per-type closed-form family. Pre-registered
BEFORE run-1; the first-pass tables were re-derived
INDEPENDENTLY before this run (the re-derivation caught two
errors — see the honest record below).

MOTIVATION (GAP A, the (λ15) Part B′ port). Every D1/D2/D3
branch tent balanced FIXED box walls; the untested content was
the MOVING-walls absorption (the polygon's own edge lines
moving at first order). Design-stage findings (cycles design
notes): the bare moving-wall interior candidate t²/(3−t) is a
SADDLE (the hull test fails — the candidate generator's
selection step); adding a moving cap G makes the winning
branch tent the (B, G, u+2) tie — a genuinely moving
decreasing side. Family D4 realizes this with BOTH region
walls moving (the floor up, the cap down): a MOVING SLAB.

FAMILY D4 (box [−2,2]³; s = x₃+2; TS = (−1/2,−1/4,0,1/4,1/2)):
  A = x₁ − x₂                        (σ+1, t-free)
  B = −x₁ − x₂ − 4 + t(x₃ + 2)       (σ+1)
  F = x₃ + 2 − t   (the FLOOR)       (σ+1)
  G = 2 − t − (x₃ + 2) = −x₃ − t     (σ+1, the CAP; c₀=2, k=1)
  Region M′ = box ∩ {t ≤ s ≤ 2−t} — the doubly-moving slab;
  M′(0) = the clean slab s ∈ [0,2], dim 3 ∀t (c₀ < 4 strictly).

PRE-REGISTERED LAWS (all hand-derived twice — first pass +
independent re-derivation; the two passes disagree exactly
where the honest record below says so):

D4-1 root s: UP s⁺ = t − t²/2 = t(2−t)/2 EXACTLY (first-order,
slope 1 at 0+; witness (v−2, −2, −t) with v = t−t²/2 — x₂ = −2,
the argmax ON THE CAP s = 2−t; bound 2x₂+4+2v ≤ t·s ≤ t(2−t)).
DOWN s⁻ ≡ 0 (t·s ≤ 0 on the down slab since s ≥ 0, t < 0;
attained at the vertex (−2,−2,−2), which is in M′ ∀t).
Table (0, 0, 0, 7/32, 3/8).

D4-2 root dims (0, 0, 1, 3, 3): at t=0 the nonneg locus is the
cap-clamped box-edge segment {(−2,−2)}×x₃∈[−2,0] (dim 1); UP a
3-dim corner sliver; DOWN the single vertex (ts ≤ 0 forces
x₁=x₂=−2 and s=0). Entries [A,B,F,G]+box.

D4-3 M′ dims 3 ∀t (entries [F,G]+box); ∇A×∇B = (−t,−t,−2) ≠ 0.

D4-4 branch_A (pin A; slice (u,s), x₀=(0,0,0),
Z=((1,1,0),(0,0,1)); entries B,F,G,box): dims (0,0,1,2,2) — the
D3 staircase. Margins (0, 0, 0, 7/52, 3/14) [CORRECTED — see
(e1-D4)]: quiet down (persistent 0 at the vertex via the live
zeros u+2 = s = 0); UP = the CAP-TENT t(2−t)/(3+t) — the
FIRST-ORDER MOVING-WALL closed form: the (B, G, u+2) three-way
tie at s* = 3(2−t)/(3+t), u* = ts*/3−2 (hull-verified; the
saddle candidate (B,F,u+2) = t²/(3−t) and the u-clipped
candidate (B,F,G) = (c₀−(k+1)t)/2 refuted at design stage).

D4-5 branch_B (pin A,B; the line x = (−2,−2,−2)+w(t/2,t/2,1);
entries F,G,box): dims (0,0,1,1,1) (down-side slice∩box
collapses to the vertex w=0). Margins (0, 0, 1, 7/36, 3/10):
at t=0 the ride entries (x₁+2, x₂+2) are VACUOUS (dropped) and
the interior (F,G) tent gives 1; at t>0 they re-enter VARYING
and the tent becomes (ride, G): the DOUBLE-WALL closed form
t(2−t)/(2+t) at w* = 2(2−t)/(2+t) — the inverted vacuity jump
1 → t(2−t)/(2+t), BOTH wall motions in one jet product. Quiet
down (0 via the live zeros at the vertex).

D4-6 branch_B census: x₁+2 = x₂+2 vacuous on the line at t=0
only; varying (grad t/2) at t≠0; x₃+2 = w kept always; G
(grad −1) kept always.

D4-7 N_F (pin A,F; the floor chord x₃ = t−2; x₀=(−2,−2,−2+t),
Z=((1,1,0)); entries B,G,box): IDENTICAL to D3's N — the cap
enters only as the live constant G = 2−2t, never binding on
the grid. Dims (None,None,0,1,1) (down-side the pinned floor
plane exits the box); margins (None,None,0,1/48,1/12) = t²/3
up (the (B,w) tent at w* = t²/3; caps G = 2−2t and x₃+2 = t
above). Census: x₃+2 vacuous at t=0, live constant t at t≠0;
G live constant 2−2t kept at all five t.

D4-8 N_G (pin A,G; the CAP chord x₃ = −t; x₀=(−2,−2,−t),
Z=((1,1,0)); entries B,F,box) — the NEW node: dims
(None,None,0,1,1) — DOWN the REGION dies (B ≥ 0 forces w ≤
t−t²/2 < 0) while slice∩box is NONEMPTY: the dim-None vs
defined-negative-margin distinction (the D2 lesson) in the
two-wall setting. Margins (−5/4, −9/16, 0, 7/48, 1/4): DOWN =
the evaluation 2t−t² at w=0 (FIRES down, slope 2); UP = the
(B,w) tent t(2−t)/3 at w* = t(2−t)/3 (FIRES up, slope 2/3) —
the W′-type both-sides firing with asymmetric slopes. Census:
F = 2−2t live constant kept at all five t; x₃+2 = 2−t live
constant kept.

D4-9 LEAF_F (pin A,F,B; r_F = (t²/2−2, t²/2−2, t−2); entries
G,box): dims (None,None,0,0,0) (down-side x₃ out of box);
margins (−1/2, −1/4, 2, 1/32, 1/8) — the D3 vertex dichotomy
HALVED BY THE CAP: at t=0 the triple vacuity stands (x₁+2,
x₂+2, x₃+2 all dropped) but the live constant G = 2 caps the
margin at 2 (the far walls 4 never bind); UP the order-split
re-entry (t²/2, t²/2, t) with the min t²/2; DOWN the
one-sided first-order sign-flip x₃+2 = t. Slack laws:
x₁+2 = x₂+2 = t²/2; x₃+2 = t; G = 2−2t.

D4-10 LEAF_G (pin A,G,B; r_G = (t−t²/2−2, t−t²/2−2, −t);
entries F,box): dims (None,None,0,0,0) (down-side x₁ < −2);
margins (−5/8, −9/32, 2, 7/32, 3/8) = t−t²/2 BOTH SIDES (up:
the W-type jump 2 → t−t²/2, first-order; down: the symmetric
first-order sign-flip). THE VALUE-LEVEL ECHO (corrected — see
(e2-D4)): s⁺ = the LEAF_G margin = t(2−t)/2 because BOTH
solve the SAME balance equation X = t(2−t) − X (the root: A=B
at x₂=−2; the leaf: B=0 at s=2−t) — a structural echo, NOT a
point identity (the root argmax has x₂ = −2, A = v > 0; r_G
has A pinned to 0). Slack laws: x₁+2 = x₂+2 = t−t²/2;
x₃+2 = 2−t; F = 2−2t.

D4-11 leaf censuses: LEAF_F t=0: the triple vacuity + G kept
(2); LEAF_G t=0: x₁+2, x₂+2 vacuous, x₃+2 = 2 and F = 2 kept;
t=−1/4: LEAF_F x₃+2 kept −1/4 (negative), x₁+2 kept 1/32;
LEAF_G x₁+2 kept −9/32 (negative); t=1/4: LEAF_F x₃+2 kept
1/4; LEAF_G x₁+2 kept 7/32.

D4-12 closed forms (exact, both sides): s⁺ = t(2−t)/2;
m_A = t(2−t)/(3+t) up, 0 down; m_B = t(2−t)/(2+t) up, 0 down;
m_NF = t²/3 up (silent); m_NG = t(2−t)/3 up, 2t−t² down;
m_LF = t²/2 up, t down; m_LG = t−t²/2 both sides. THE
CLOSED-FORM FAMILY: ONE jet product t(2−t) across the whole
walk over the per-type denominators (2, 3+t, 2+t, 3) — the
(λ15) Part B′ (jet product)/(denominator ≠ 0) architecture;
the moving-walls absorption machine-pending in one family.

D4-13 the down-side firing profile: the upper chain QUIET
(s ≡ 0, m_A ≡ 0, m_B ≡ 0), N_F EMPTY (None), N_G FIRES
(2t−t² < 0, the cap chord), both leaves fire — the walk's
down-side departure is carried by the G-chain (N_G + LEAF_G),
NOT the F-chain (N_F empty, LEAF_F = t fires at depth 2):
node-dependent profiles in BOTH t-directions. Slope
identities: s/t = 1−t/2 (7/8, 3/4); m_A slope 7/13 at 1/4;
m_B jump slope 29/9 at 1/4; m_NF ratio 1/12 (silent); m_NG up
7/12 at 1/4, down 9/4 at −1/4, 5/2 at −1/2; m_LF jump 63/8,
down slopes 9 (−1/4), 5 (−1/2); m_LG jump 57/8, down 73/8
(−1/4), 21/4 (−1/2).

HONEST RECORD (the re-derivation's catches, BEFORE run-1; the
first-pass derivation is in logs/cycles.md dated 2026-11-19):
(e1-D4) the first-pass branch_A margin table had 3/7 at
t = 1/2 — an arithmetic simplification slip; the correct
value is t(2−t)/(3+t) = 3/14 (the t=1/4 entry 7/52 and the
closed form were always right; the tie at t=1/2 re-verified:
s* = 9/7, u* = −25/14, u*+2 = B = G = 3/14). (e2-D4) the
first-pass LEAF_G "coherence law" prose claimed the leaf point
IS the root's up-side argmax — FALSE at the point level (the
root argmax has x₂ = −2 and A = v > 0; r_G pins A to 0); the
true statement is the value-level echo via the shared balance
equation, and the probe checks exactly that (plus an explicit
different-points check). No other table or law changed
between the passes.

[(p21-1) CORRECTION, dated 2026-11-19, after run-1 (2 FAILs,
preserved at m007_sidefree_probe21-run1-FAILED.txt): a single
SIGN ERROR in the root LP's CAP row — the row was typed
((0,0,−1,0), −t), which reads −x₃ ≥ −t ⟺ x₃ ≤ +t, a
TOO-LARGE region (s ≤ 4+t clipped only by the box); the
correct row is ((0,0,−1,0), +t) ⟺ x₃ ≤ −t ⟺ s ≤ 2−t. The
two failing checks were exactly the up-side root s values
(computed 9/32 = t+t²/2 and 5/8 = the optimum over the
wrong region, vs the predicted 7/32, 3/8 = t−t²/2). All
other checks passed on run-1 because they use the correct Gf
form directly; the down-side and t=0 root values coincided
(the wrong cap agrees with the true one there: at t ≤ 0 the
wrong row gives x₃ ≤ −t ≥ −2·... x₃ ≤ −t, and combined with
the floor and box the vertex-centered optimum is unchanged).
No PREDICTED LAW changed — the (e1-D4)/(e2-D4) corrections
above predate run-1; this is a probe-code fix only.]

Output preserved in m007_sidefree_probe21-output.txt.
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

S_TAB = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
         F(1, 4): F(7, 32), F(1, 2): F(3, 8)}
RDIM_TAB = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 3,
            F(1, 2): 3}
ADIM_TAB = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 2,
            F(1, 2): 2}
AM_TAB = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
          F(1, 4): F(7, 52), F(1, 2): F(3, 14)}   # (e1-D4) corrected
BDIM_TAB = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 1,
            F(1, 2): 1}
BM_TAB = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(1),
          F(1, 4): F(7, 36), F(1, 2): F(3, 10)}
NFDIM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 1, F(1, 2): 1}
NFM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): F(0),
           F(1, 4): F(1, 48), F(1, 2): F(1, 12)}
NGDIM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 1, F(1, 2): 1}
NGM_TAB = {F(-1, 2): F(-5, 4), F(-1, 4): F(-9, 16), F(0): F(0),
           F(1, 4): F(7, 48), F(1, 2): F(1, 4)}
LFDIM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 0, F(1, 2): 0}
LFM_TAB = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(2),
           F(1, 4): F(1, 32), F(1, 2): F(1, 8)}
LGDIM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 0, F(1, 2): 0}
LGM_TAB = {F(-1, 2): F(-5, 8), F(-1, 4): F(-9, 32), F(0): F(2),
           F(1, 4): F(7, 32), F(1, 2): F(3, 8)}

X1P = (F(1), F(0), F(0), F(2))   # x1 + 2
X2P = (F(0), F(1), F(0), F(2))   # x2 + 2
X3P = (F(0), F(0), F(1), F(2))   # x3 + 2

VERTEX = (F(-2), F(-2), F(-2))


def main():
    print("M007 §6.7 probe 21: family D4 (D3-floor + the moving")
    print("cap) — the doubly-moving slab, GAP A's first")
    print("per-type closed-form family (pre-registered)")
    fails = []
    for t in TS:
        Af = (F(1), F(-1), F(0), F(0))
        Bf = (F(-1), F(-1), t, 2 * t - F(4))
        Ff = (F(0), F(0), F(1), 2 - t)
        Gf = (F(0), F(0), F(-1), -t)
        # ---- root
        rowA = ((F(1), F(-1), F(0), F(-1)), F(0))
        rowB = ((F(-1), F(-1), t, F(-1)), F(4) - 2 * t)
        walls = [((F(0), F(0), F(1), F(0)), t - F(2)),
                 ((F(0), F(0), F(-1), F(0)), t)]
        s = root_s3(rowA, rowB, walls)
        fails = check(f"D4-1 t={t}: s = {s} (want {S_TAB[t]})",
                      s == S_TAB[t], fails)
        # D4-1b attainment witnesses
        if t <= 0:
            fails = check(f"D4-1b t={t}: vertex attains 0 "
                          f"(A=B=0, F={eval_form(Ff, VERTEX)}, "
                          f"G={eval_form(Gf, VERTEX)} >= 0)",
                          eval_form(Af, VERTEX) == 0
                          and eval_form(Bf, VERTEX) == 0
                          and eval_form(Ff, VERTEX) >= 0
                          and eval_form(Gf, VERTEX) >= 0, fails)
        else:
            v = t - t * t / 2
            wp = (v - F(2), F(-2), -t)
            fails = check(f"D4-1b t={t}: witness A=B=v={v} "
                          f"(F={eval_form(Ff, wp)}, G={eval_form(Gf, wp)} "
                          "on the cap)",
                          eval_form(Af, wp) == v
                          and eval_form(Bf, wp) == v
                          and eval_form(Ff, wp) >= 0
                          and eval_form(Gf, wp) == 0, fails)
        ent_root = ([("A", Af, F(1)), ("B", Bf, F(1)),
                     ("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3)
        fails = check(f"D4-2 t={t}: root dim (want {RDIM_TAB[t]})",
                      dim_of(ent_root, 3) == RDIM_TAB[t], fails)
        ent_mp = [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3
        fails = check(f"D4-3 t={t}: M' dim (want 3)",
                      dim_of(ent_mp, 3) == 3, fails)
        cp = cross3(Af[:3], Bf[:3])
        fails = check(f"D4-3 t={t}: cross {cp} = (-t,-t,-2) ≠ 0",
                      cp == (-t, -t, F(-2)), fails)
        # ---- branch_A: pin A
        x0A = (F(0), F(0), F(0))
        ZA = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
        fails = check(f"D4-4 t={t}: branch_A frame",
                      frame_ok([Af], x0A, ZA), fails)
        entA = ([("B", Bf, F(1)), ("F", Ff, F(1)),
                 ("G", Gf, F(1))] + BOX3)
        dA = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1))] + entA, 3)
        fails = check(f"D4-4 t={t}: branch_A dim (want {ADIM_TAB[t]})",
                      dA == ADIM_TAB[t], fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"D4-4 t={t}: branch_A margin {mA} "
                      f"(want {AM_TAB[t]})",
                      mA == AM_TAB[t], fails)
        if t > 0:
            vA = t * (2 - t) / (3 + t)
            s_star = 3 * (2 - t) / (3 + t)
            u_star = t * s_star / 3 - F(2)
            pA = (u_star, u_star, s_star - F(2))
            fails = check(f"D4-4b t={t}: cap-tent tie x1+2 = B = G "
                          f"= {vA}, F above",
                          eval_form(X1P, pA) == vA
                          and eval_form(Bf, pA) == vA
                          and eval_form(Gf, pA) == vA
                          and eval_form(Ff, pA) >= vA, fails)
        else:
            fails = check(f"D4-4b t={t}: vertex attains 0 "
                          "(B=0, x1+2=0, s=0, F,G >= 0)",
                          eval_form(Bf, VERTEX) == 0
                          and eval_form(X1P, VERTEX) == 0
                          and eval_form(X3P, VERTEX) == 0
                          and eval_form(Ff, VERTEX) >= 0
                          and eval_form(Gf, VERTEX) >= 0, fails)
        # ---- branch_B: pin A, B
        x0B = (F(-2), F(-2), F(-2))
        ZB = ((t / 2, t / 2, F(1)),)
        fails = check(f"D4-5 t={t}: branch_B frame",
                      frame_ok([Af, Bf], x0B, ZB), fails)
        entB = [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3
        dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entB, 3)
        fails = check(f"D4-5 t={t}: branch_B dim (want {BDIM_TAB[t]})",
                      dB == BDIM_TAB[t], fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"D4-5 t={t}: branch_B margin {mB} "
                      f"(want {BM_TAB[t]})",
                      mB == BM_TAB[t], fails)
        if t > 0:
            vB = t * (2 - t) / (2 + t)
            w_star = 2 * (2 - t) / (2 + t)
            pB = (F(-2) + (t / 2) * w_star, F(-2) + (t / 2) * w_star,
                  F(-2) + w_star)
            fails = check(f"D4-5b t={t}: double-wall tent tie "
                          f"x1+2 = G = {vB}, F above",
                          eval_form(X1P, pB) == vB
                          and eval_form(Gf, pB) == vB
                          and eval_form(Ff, pB) >= vB, fails)
        elif t == 0:
            p0 = (F(-2), F(-2), F(-1))
            fails = check("D4-5b t=0: the (F,G) interior tent: "
                          "F = G = 1 at w=1",
                          eval_form(Ff, p0) == 1
                          and eval_form(Gf, p0) == 1
                          and BM_TAB[F(0)] == 1, fails)
        else:
            fails = check(f"D4-5b t={t}: vertex w=0 live zeros "
                          "(x1+2 = x3+2 = 0, F = {-t} >= 0)",
                          eval_form(X1P, VERTEX) == 0
                          and eval_form(X3P, VERTEX) == 0
                          and eval_form(Ff, VERTEX) >= 0, fails)
        # D4-6 branch_B census
        if t == 0:
            fails = check("D4-6 t=0: x1+2, x2+2 vacuous on the line",
                          vac(X1P, x0B, ZB) and vac(X2P, x0B, ZB),
                          fails)
        else:
            g1, c1 = restrict(X1P, x0B, ZB)
            fails = check(f"D4-6 t={t}: x1+2 KEPT and VARYING "
                          f"(grad {g1}, const 0)",
                          (not vac(X1P, x0B, ZB)) and any(g1)
                          and c1 == 0, fails)
        fails = check(f"D4-6 t={t}: x3+2 kept on the line",
                      not vac(X3P, x0B, ZB), fails)
        fails = check(f"D4-6 t={t}: G kept on the line",
                      not vac(Gf, x0B, ZB), fails)
        # ---- N_F: pin A, F (the floor chord)
        x0NF = (F(-2), F(-2), F(-2) + t)
        ZNF = ((F(1), F(1), F(0)),)
        fails = check(f"D4-7 t={t}: N_F frame",
                      frame_ok([Af, Ff], x0NF, ZNF), fails)
        entNF = [("B", Bf, F(1)), ("G", Gf, F(1))] + BOX3
        dNF = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gF", Ff, F(1)), ("gF", Ff, F(-1))] + entNF, 3)
        fails = check(f"D4-7 t={t}: N_F dim (want {NFDIM_TAB[t]})",
                      dNF == NFDIM_TAB[t], fails)
        mNF = node_margin_box(entNF, x0NF, ZNF)
        fails = check(f"D4-7 t={t}: N_F margin {mNF} "
                      f"(want {NFM_TAB[t]})",
                      mNF == NFM_TAB[t], fails)
        if t == 0:
            fails = check("D4-7b t=0: B = 0 at the vertex — the "
                          "single-point region",
                          eval_form(Bf, VERTEX) == 0, fails)
        if t > 0:
            wN = t * t / 3
            pNF = (F(-2) + wN, F(-2) + wN, F(-2) + t)
            fails = check(f"D4-7b t={t}: (B,w) tent tie B = w = "
                          f"{t * t / 3}, caps above",
                          eval_form(Bf, pNF) == t * t / 3
                          and eval_form(X1P, pNF) == t * t / 3
                          and eval_form(Gf, pNF) == 2 - 2 * t
                          and (2 - 2 * t) >= t * t / 3
                          and eval_form(X3P, pNF) == t
                          and t >= t * t / 3, fails)
        if t == 0:
            fails = check("D4-7 t=0 census: x3+2 vacuous on the "
                          "floor chord",
                          vac(X3P, x0NF, ZNF), fails)
        else:
            g3, c3 = restrict(X3P, x0NF, ZNF)
            fails = check(f"D4-7 t={t}: N_F x3+2 live constant "
                          f"{c3}",
                          (not vac(X3P, x0NF, ZNF)) and c3 == t,
                          fails)
        gG, cG = restrict(Gf, x0NF, ZNF)
        fails = check(f"D4-7 t={t}: N_F G live constant {cG} kept",
                      (not vac(Gf, x0NF, ZNF)) and cG == 2 - 2 * t,
                      fails)
        # ---- N_G: pin A, G (the cap chord) — the NEW node
        x0NG = (F(-2), F(-2), -t)
        ZNG = ((F(1), F(1), F(0)),)
        fails = check(f"D4-8 t={t}: N_G frame",
                      frame_ok([Af, Gf], x0NG, ZNG), fails)
        entNG = [("B", Bf, F(1)), ("F", Ff, F(1))] + BOX3
        dNG = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gG", Gf, F(1)), ("gG", Gf, F(-1))] + entNG, 3)
        fails = check(f"D4-8 t={t}: N_G dim (want {NGDIM_TAB[t]})",
                      dNG == NGDIM_TAB[t], fails)
        mNG = node_margin_box(entNG, x0NG, ZNG)
        fails = check(f"D4-8 t={t}: N_G margin {mNG} "
                      f"(want {NGM_TAB[t]})",
                      mNG == NGM_TAB[t], fails)
        if t < 0:
            fails = check(f"D4-8b t={t}: DOWN = evaluation B(w=0) "
                          f"= {2 * t - t * t} (region dead, margin "
                          "defined — the D2-lesson distinction)",
                          NGM_TAB[t] == 2 * t - t * t
                          and eval_form(Bf, x0NG) == 2 * t - t * t
                          and NGDIM_TAB[t] is None, fails)
        elif t == 0:
            fails = check("D4-8b t=0: B = 0 at the vertex",
                          eval_form(Bf, VERTEX) == 0, fails)
        else:
            wG = t * (2 - t) / 3
            pNG = (F(-2) + wG, F(-2) + wG, -t)
            fails = check(f"D4-8b t={t}: (B,w) tent tie B = w = "
                          f"{t * (2 - t) / 3}, F = 2-2t above",
                          eval_form(Bf, pNG) == wG
                          and eval_form(X1P, pNG) == wG
                          and eval_form(Ff, pNG) == 2 - 2 * t
                          and (2 - 2 * t) >= wG, fails)
        gNF2, cNF2 = restrict(Ff, x0NG, ZNG)
        fails = check(f"D4-8c t={t}: N_G F live constant {cNF2} "
                      "kept (never 0 on the grid)",
                      (not vac(Ff, x0NG, ZNG))
                      and cNF2 == 2 - 2 * t, fails)
        gX3, cX3 = restrict(X3P, x0NG, ZNG)
        fails = check(f"D4-8c t={t}: N_G x3+2 live constant "
                      f"{cX3} kept",
                      (not vac(X3P, x0NG, ZNG)) and cX3 == 2 - t,
                      fails)
        # ---- LEAF_F: pin A, F, B
        r_F = (t * t / 2 - F(2), t * t / 2 - F(2), t - F(2))
        fails = check(f"D4-9 t={t}: LEAF_F frame",
                      frame_ok([Af, Ff, Bf], r_F, ()), fails)
        entLF = [("G", Gf, F(1))] + BOX3
        dLF = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gF", Ff, F(1)), ("gF", Ff, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entLF,
                     3)
        fails = check(f"D4-9 t={t}: LEAF_F dim (want {LFDIM_TAB[t]})",
                      dLF == LFDIM_TAB[t], fails)
        mLF = node_margin_box(entLF, r_F, ())
        fails = check(f"D4-9 t={t}: LEAF_F margin {mLF} "
                      f"(want {LFM_TAB[t]})",
                      mLF == LFM_TAB[t], fails)
        fails = check(f"D4-9 t={t}: slacks x1+2 = x2+2 = t^2/2, "
                      f"x3+2 = t, G = 2-2t",
                      eval_form(X1P, r_F) == t * t / 2
                      and eval_form(X2P, r_F) == t * t / 2
                      and eval_form(X3P, r_F) == t
                      and eval_form(Gf, r_F) == 2 - 2 * t, fails)
        # ---- LEAF_G: pin A, G, B
        r_G = (t - t * t / 2 - F(2), t - t * t / 2 - F(2), -t)
        fails = check(f"D4-10 t={t}: LEAF_G frame",
                      frame_ok([Af, Gf, Bf], r_G, ()), fails)
        entLG = [("F", Ff, F(1))] + BOX3
        dLG = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gG", Gf, F(1)), ("gG", Gf, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entLG,
                     3)
        fails = check(f"D4-10 t={t}: LEAF_G dim (want {LGDIM_TAB[t]})",
                      dLG == LGDIM_TAB[t], fails)
        mLG = node_margin_box(entLG, r_G, ())
        fails = check(f"D4-10 t={t}: LEAF_G margin {mLG} "
                      f"(want {LGM_TAB[t]})",
                      mLG == LGM_TAB[t], fails)
        fails = check(f"D4-10 t={t}: slacks x1+2 = x2+2 = t-t^2/2, "
                      f"x3+2 = 2-t, F = 2-2t",
                      eval_form(X1P, r_G) == t - t * t / 2
                      and eval_form(X2P, r_G) == t - t * t / 2
                      and eval_form(X3P, r_G) == 2 - t
                      and eval_form(Ff, r_G) == 2 - 2 * t, fails)
    # D4-11 leaf censuses
    r_F0 = (F(-2), F(-2), F(-2))
    fails = check("D4-11 t=0: LEAF_F TRIPLE vacuity + G kept (2)",
                  vac(X1P, r_F0, ()) and vac(X2P, r_F0, ())
                  and vac(X3P, r_F0, ())
                  and not vac((F(0), F(0), F(-1), F(0)), r_F0, ()),
                  fails)
    r_G0 = (F(-2), F(-2), F(0))
    fails = check("D4-11 t=0: LEAF_G x1+2, x2+2 vacuous; x3+2 = 2, "
                  "F = 2 kept",
                  vac(X1P, r_G0, ()) and vac(X2P, r_G0, ())
                  and not vac(X3P, r_G0, ())
                  and not vac((F(0), F(0), F(1), F(2)), r_G0, ()),
                  fails)
    for t, x3v in ((F(-1, 4), F(-1, 4)), (F(1, 4), F(1, 4))):
        r_F = (t * t / 2 - F(2), t * t / 2 - F(2), t - F(2))
        g3, c3 = restrict(X3P, r_F, ())
        fails = check(f"D4-11 t={t}: LEAF_F x3+2 KEPT = {x3v} "
                      "(negative kept down)",
                      (not vac(X3P, r_F, ())) and c3 == x3v, fails)
        g1, c1 = restrict(X1P, r_F, ())
        fails = check(f"D4-11 t={t}: LEAF_F x1+2 KEPT = {t * t / 2}",
                      (not vac(X1P, r_F, ())) and c1 == t * t / 2,
                      fails)
    for t, x1v in ((F(-1, 4), F(-9, 32)), (F(1, 4), F(7, 32)),
                   (F(1, 2), F(3, 8))):
        r_G = (t - t * t / 2 - F(2), t - t * t / 2 - F(2), -t)
        g1, c1 = restrict(X1P, r_G, ())
        fails = check(f"D4-11 t={t}: LEAF_G x1+2 KEPT = {x1v}",
                      (not vac(X1P, r_G, ())) and c1 == x1v, fails)
    # D4-12 closed forms
    for t in (F(1, 4), F(1, 2)):
        fails = check(f"D4-12 t={t}: s+ = t(2-t)/2 closed form",
                      S_TAB[t] == t * (2 - t) / 2, fails)
        fails = check(f"D4-12 t={t}: m_A = t(2-t)/(3+t)",
                      AM_TAB[t] == t * (2 - t) / (3 + t), fails)
        fails = check(f"D4-12 t={t}: m_B = t(2-t)/(2+t)",
                      BM_TAB[t] == t * (2 - t) / (2 + t), fails)
        fails = check(f"D4-12 t={t}: m_NF = t^2/3 (SILENT up)",
                      NFM_TAB[t] == t * t / 3, fails)
        fails = check(f"D4-12 t={t}: m_NG = t(2-t)/3 up",
                      NGM_TAB[t] == t * (2 - t) / 3, fails)
        fails = check(f"D4-12 t={t}: m_LF = t^2/2 up",
                      LFM_TAB[t] == t * t / 2, fails)
        fails = check(f"D4-12 t={t}: m_LG = t-t^2/2 up",
                      LGM_TAB[t] == t - t * t / 2, fails)
        # the value-level echo + the different-points check
        v = t - t * t / 2
        wp = (v - F(2), F(-2), -t)
        r_G = (v - F(2), v - F(2), -t)
        fails = check(f"D4-12 t={t}: the VALUE-LEVEL ECHO s+ = "
                      "m_LG = {v} (NOT a point identity: root "
                      "witness A = v > 0; leaf A = 0)",
                      S_TAB[t] == LGM_TAB[t]
                      and eval_form((F(1), F(-1), F(0), F(0)), wp) == v
                      and eval_form((F(1), F(-1), F(0), F(0)),
                                    r_G) == 0, fails)
    for t in (F(-1, 2), F(-1, 4)):
        fails = check(f"D4-12 t={t}: down chain: s = m_A = m_B = 0, "
                      "N_F None, m_NG = 2t-t^2 fires",
                      S_TAB[t] == 0 and AM_TAB[t] == 0
                      and BM_TAB[t] == 0
                      and NFM_TAB[t] is None
                      and NGM_TAB[t] == 2 * t - t * t, fails)
        fails = check(f"D4-12 t={t}: m_LF = t, m_LG = t-t^2/2 down",
                      LFM_TAB[t] == t
                      and LGM_TAB[t] == t - t * t / 2, fails)
    # D4-13 slope identities
    fails = check("D4-13: root up s/t = 1-t/2 (7/8, 3/4)",
                  S_TAB[F(1, 4)] / F(1, 4) == F(7, 8)
                  and S_TAB[F(1, 2)] / F(1, 2) == F(3, 4), fails)
    fails = check("D4-13: m_A up slope 7/13 at 1/4",
                  AM_TAB[F(1, 4)] / F(1, 4) == F(7, 13), fails)
    fails = check("D4-13: m_B jump slope 29/9 at 1/4",
                  (BM_TAB[F(0)] - BM_TAB[F(1, 4)]) / F(1, 4)
                  == F(29, 9), fails)
    fails = check("D4-13: m_NF ratio 1/12 at 1/4 (silent)",
                  NFM_TAB[F(1, 4)] / F(1, 4) == F(1, 12), fails)
    fails = check("D4-13: m_NG up slope 7/12 at 1/4",
                  NGM_TAB[F(1, 4)] / F(1, 4) == F(7, 12), fails)
    fails = check("D4-13: m_NG down slopes 9/4 (-1/4), 5/2 (-1/2)",
                  (NGM_TAB[F(0)] - NGM_TAB[F(-1, 4)]) / F(1, 4)
                  == F(9, 4)
                  and (NGM_TAB[F(0)] - NGM_TAB[F(-1, 2)]) / F(1, 2)
                  == F(5, 2), fails)
    fails = check("D4-13: m_LF jump 63/8 at 1/4",
                  (LFM_TAB[F(0)] - LFM_TAB[F(1, 4)]) / F(1, 4)
                  == F(63, 8), fails)
    fails = check("D4-13: m_LF down slopes 9 (-1/4), 5 (-1/2)",
                  (LFM_TAB[F(0)] - LFM_TAB[F(-1, 4)]) / F(1, 4) == 9
                  and (LFM_TAB[F(0)] - LFM_TAB[F(-1, 2)]) / F(1, 2)
                  == 5, fails)
    fails = check("D4-13: m_LG jump 57/8 at 1/4",
                  (LGM_TAB[F(0)] - LGM_TAB[F(1, 4)]) / F(1, 4)
                  == F(57, 8), fails)
    fails = check("D4-13: m_LG down slopes 73/8 (-1/4), 21/4 (-1/2)",
                  (LGM_TAB[F(0)] - LGM_TAB[F(-1, 4)]) / F(1, 4)
                  == F(73, 8)
                  and (LGM_TAB[F(0)] - LGM_TAB[F(-1, 2)]) / F(1, 2)
                  == F(21, 4), fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
