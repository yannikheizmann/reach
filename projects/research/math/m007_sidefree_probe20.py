#!/usr/bin/env python3
"""M007 §6.7 probe 20 (2026-11-19, session 25, sixth unit):
family D3-floor — the (c2) VERTEX specimen + the FIRST
all-quiet-collapse specimen. Pre-registered BEFORE run-1;
all laws hand-derived and independently re-derived a second
time this window (the re-derivation caught three draft
errors BEFORE any machine run — see the error trail).

MOTIVATION. The (c2) wrinkle (cycles design notes): the
D1/D2 chains' leaves always sit on the CAP (x₃ = 1+t), so
no leaf of those families can sit at a box VERTEX; a (c2)
specimen needs a leaf at a box vertex with THREE
co-vanishing slacks. D3-floor pins the FLOOR F = x₃+2−t
(the region's own moving wall) instead of a cap; B carries
the t-motion t(x₃+2) so the exact leaf solve r(t) =
(−2+t²/2, −2+t²/2, −2+t) lands ON the box vertex
(−2,−2,−2) at t = 0.

FAMILY D3-floor:
  A = x₁ − x₂                       (σ+1, t-free)
  B = −x₁ − x₂ − 4 + t(x₃ + 2)      (σ+1)
  F = x₃ + 2 − t  (the FLOOR)       (σ+1)
  Region M′ = box[−2,2]³ ∩ {x₃ ≥ −2+t}; M′(0) = the box
  (the floor coincides with the box bottom wall at t = 0:
  M′ clean dim 3 ∀t; the earlier one-sided bottom-cap
  variant (x₃ ≤ −2+t) was rejected as boundary-degenerate).
  TS = (−1/2, −1/4, 0, 1/4, 1/2).

PRE-REGISTERED LAWS (all tables this window's corrected
derivation; the derivation record + error trail are in
logs/cycles.md, dated 2026-11-19):

D3-1 root s: UP s⁺ = 2t EXACTLY (FIRES, slope 2; witness
(−2+2t, −2, 2) with A = B = 2t; bound: 2x₂+4+2v ≤
t(x₃+2) ≤ 4t forces v ≤ 2t). DOWN s⁻ ≡ 0 EXACTLY
(CONSTANT-0, the quietest possible: t(x₃+2) ≤ 0 on the
box down-side forces B ≤ −x₁−x₂−4 ≤ 0; attained at the
vertex (−2,−2,−2), which satisfies the floor). Table
(0, 0, 0, 1/2, 1).

D3-2 root dims (0, 0, 1, 3, 3): at t=0 the nonneg locus is
the box EDGE segment {(−2,−2)}×x₃∈[−2,2] (dim 1); UP a
3-dim corner sliver (x₁+x₂ ≤ −4+t(x₃+2) breathes with x₃);
DOWN the locus collapses to the single VERTEX (−2,−2,−2)
(dim 0: B ≥ 0 forces x₃ = −2 then x₁ = x₂ = −2) — the
ASYMMETRIC root dim law, new vs D1/D2's (3,3,1,3,3).

D3-3 M′ dims 3 throughout; ∇A×∇B = (−t, −t, −2) ≠ 0 at
all five t (exact value checked).

D3-4 branch_A (pin A; the slice {x₁ = x₂}: x₀ = (0,0,0),
Z = [(1,1,0),(0,0,1)]; on the slice B = −2u−4+t(x₃+2)):
dims (0, 0, 1, 2, 2) — the dim STAIRCASE (down the region
{B ≥ 0} collapses to the vertex u = x₃ = −2; up it is a
2-dim sliver). Margins (0, 0, 0, 4/13, 4/7): quiet down
(persistent 0 — the up-side balance point u = v−2 < −2
exits the domain; the corner (−2,−2) attains 0 via the
live zero-valued entries u+2 = x₃+2 = 0) + FIRST-ORDER
UP 4t/(3+t), the three-way tie (x₁+2, B, 2−x₃) at
u = v−2, x₃ = 2−v: a ONE-SIDED first-order margin (slope
4/3 up, 0 down) — contrast D2 branch_A's sign-flip (1/3,1).

D3-5 branch_B (pin A, B; the line {(−2+t(x₃+2)/2,
−2+t(x₃+2)/2, x₃)}; x₀ = (−2,−2,−2) ∀t, Z = [(t/2,t/2,1)];
on the line x₁+2 = x₂+2 = (t/2)w, x₃+2 = w, F = w−t):
dims (0, 0, 1, 1, 1) — down-side slice∩box collapses to
the single VERTEX w = 0 (the x₁-box row forces w ≤ 0, the
x₃-box row w ≥ 0) — the mirror of D2's up-side death.
Margins (0, 0, 2, 4/9, 4/5): at t = 0 both adjacent-wall
slacks are VACUOUS (dropped) and the interior tent
min(w, 4−w) gives 2; for t > 0 they re-enter as VARYING
entries and the tent becomes the OPPOSITE-WALL pair
(x₁+2, 2−x₃) with F slack above: margin = 4t/(2+t) — the
INVERTED VACUITY JUMP 2 → 4t/(2+t) (first-order DROP from
the plateau; firing slope (2−m)/t → ∞: at 1/4 exactly
56/9). Down: the margin is 0 (evaluation at the vertex
w = 0 via the live zero-valued kept slacks x₁+2 = x₃+2 =
0) — quiet.

D3-6 branch_B census: x₁+2 = x₂+2 vacuous on the line at
t = 0 ONLY (the ride); at t ≠ 0 kept and VARYING (grad
t/2 ≠ 0, value 0 at the vertex w = 0); x₃+2 = w kept at
all five t.

D3-7 N (pin A, F; the chord {(w, w, −2+t)} of the pinned
floor plane; x₀ = (−2,−2,−2+t), Z = [(1,1,0)]; on the
chord B = −2w + t²): dims (None, None, 0, 1, 1) — DOWN the
pinned plane x₃ = −2+t exits the box (EMPTY ⟹ None); at
t = 0 the (c2) single-VERTEX region {A=0,F=0,B≥0,box} =
{(−2,−2,−2)} (B = −2w ≥ 0 with w ∈ [0,4] forces w = 0);
UP the B-tent w ∈ [0, t²/2]. Margins (None, None, 0,
1/48, 1/12): SILENT up t²/3 (the (B, x₁+2) crossing at
w* = t²/3; the live constant x₃+2 = t stays above) — the
root FIRES up while N is SILENT up: the walk's silence
profile is node-dependent under the same t-direction.

D3-8 LEAF (pin A, F, B; r(t) = (−2+t²/2, −2+t²/2, −2+t),
the exact solve of A=B=F=0; Z = []): dims (None, None, 0,
0, 0) (down-side r(t) is outside the box via x₃ only; up
in-box). Margins (−1/2, −1/4, 4, 1/32, 1/8) — THE (c2)
VERTEX DICHOTOMY: at t = 0 ALL THREE co-vanishing slacks
(x₁+2, x₂+2, x₃+2) are VACUOUS (dropped) and the margin is
the far-wall cap 4 (a NEW capping value — the box width;
D1/D2/P3 caps were 1, 2, 3/2); UP the three re-enter at
ORDERS SPLIT (t²/2, t²/2, t) and the min binds at t²/2
(the W-type STATIONARY jump 4 → t²/2); DOWN the ONE-SIDED
first-order sign-flip through the SINGLE first-order slack
x₃+2 = t < 0 (the pinned-floor component; the two
adjacent-wall slacks stay positive t²/2) — the vertex exit
DECOMPOSES into one sign-following first-order component
+ two stationary second-order components. The (c1)-style
impossibility (one-sided exit impossible at the EDGE under
root silence) does NOT extend to the vertex stratum.

D3-9 leaf slack laws (exact, all five t): x₁+2 = x₂+2 =
t²/2 and x₃+2 = t at r(t).

D3-10 leaf census: the three adjacent slacks vacuous at
t = 0; kept at t = −1/4 (x₃+2 = −1/4 NEGATIVE kept — the
k=0 out-of-box convention; x₁+2 = 1/32), at t = 1/4
(x₃+2 = 1/4, x₁+2 = 1/32), at t = 1/2 (x₃+2 = 1/2).

D3-11 closed forms + firing slopes (exact): s⁺ = 2t; m_A =
4t/(3+t) up (0 down); m_B = 4t/(2+t) up (0 down); m_N =
t²/3 up (silent, ratio 1/12 at 1/4); m_L = t²/2 up (jump
slope 127/8 at 1/4), m_L = t down (slope 1: one-sided
first-order). THE DOWN-SIDE ALL-QUIET-COLLAPSE CHAIN: s ≡
0 → m_A ≡ 0 → m_B ≡ 0 → N EMPTY — every walk margin quiet,
the nodes die, the departure is carried SOLELY by the
leaf's k=0 out-of-box evaluation (margin = t). The FIRST
machine specimen of the GAP B "all-quiet ⟹ collapse"
named gap.

HONEST ERROR TRAIL (caught in this window's independent
re-derivation BEFORE run-1; the previous window's draft
tables were never registered or machine-seen — full record
in logs/cycles.md): (e1) the draft's down-side root law
s⁻ = t²/2 had an infeasible witness (x₃ = −2+t < −2,
outside the box for t < 0; the floor is redundant
down-side); corrected to s⁻ ≡ 0 with the vertex locus
(root dims (0,0,1,3,3), not (3,3,1,3,3)). (e2) the
draft's branch_B up margin t²/(2−t) balanced F against
x₁+2 — two INCREASING entries whose crossing is not a
tent peak; corrected to the opposite-wall tent 4t/(2+t).
(e3) the draft's branch_A dims (2,2,1,2,2) missed the
down-side collapse to the vertex; corrected (0,0,1,2,2).

HONEST SCOPE NOTE: D3's up-side root is LOUD (s⁺ = 2t), so
the (c2)-design question (iii) (what UP-SIDE SILENCE
forces at a vertex) is NOT tested by this family and
remains open; D3 realizes the (c2) wrinkle's structural
core (the vertex leaf, triple vacuity, order-split
dichotomy) + the down-side all-quiet collapse.

[(p20-1) CORRECTION, dated 2026-11-19, after run-1 (32
FAILs, preserved at m007_sidefree_probe20-run1-FAILED.txt):
a single TRANSCRIPTION bug in the probe code — the F form
was typed (0,0,1,−t) (i.e. x₃−t), copied from the previous
window's draft whose form tuple was internally
inconsistent with its own label "(x₃+2−t)"; the derivation
and the root's floor row (rhs t−2) correctly used
F = x₃+2−t throughout. All 32 failures share this one root
cause: the vertex/witness checks failed via F(vertex) =
−2−t < 0; the N/leaf FRAME checks via F(x₀) = −2 ≠ 0; the
branch_B t=1/2 tent via F binding. Every check whose law
does not involve F passed on run-1 (all root s, the up-side
branch_A margins + ties, all N margins — F is pinned, not
an entry there — all leaf margins/slack/census laws, all
D3-11 identities). Honest caution recorded: run-1's N and
leaf DIM passes were partly COINCIDENTAL (the wrong pinned
plane x₃ = t also gives dim None down / 0 at t = 0 / 1 up
on the grid) — exactly why the frame checks are load-bearing
and why run-2 must re-witness everything with the correct
form. Also fixed: 6 check messages split across string
literals missing the f-prefix (cosmetic). No PREDICTED LAW
changed.]

Output preserved in m007_sidefree_probe20-output.txt.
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
         F(1, 4): F(1, 2), F(1, 2): F(1)}
RDIM_TAB = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 3,
            F(1, 2): 3}
ADIM_TAB = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 2,
            F(1, 2): 2}
AM_TAB = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
          F(1, 4): F(4, 13), F(1, 2): F(4, 7)}
BDIM_TAB = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 1,
            F(1, 2): 1}
BM_TAB = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(2),
          F(1, 4): F(4, 9), F(1, 2): F(4, 5)}
NDIM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
            F(1, 4): 1, F(1, 2): 1}
NM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): F(0),
          F(1, 4): F(1, 48), F(1, 2): F(1, 12)}
LDIM_TAB = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
            F(1, 4): 0, F(1, 2): 0}
LM_TAB = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(4),
          F(1, 4): F(1, 32), F(1, 2): F(1, 8)}

X1P = (F(1), F(0), F(0), F(2))   # x1 + 2
X2P = (F(0), F(1), F(0), F(2))   # x2 + 2
X3P = (F(0), F(0), F(1), F(2))   # x3 + 2

VERTEX = (F(-2), F(-2), F(-2))


def main():
    print("M007 §6.7 probe 20: family D3-floor — the (c2) vertex")
    print("specimen + the first all-quiet-collapse specimen")
    print("(pre-registered predictions in the docstring)")
    fails = []
    for t in TS:
        Af = (F(1), F(-1), F(0), F(0))
        Bf = (F(-1), F(-1), t, 2 * t - F(4))
        Ff = (F(0), F(0), F(1), 2 - t)
        # ---- root
        rowA = ((F(1), F(-1), F(0), F(-1)), F(0))
        rowB = ((F(-1), F(-1), t, F(-1)), F(4) - 2 * t)
        walls = [((F(0), F(0), F(1), F(0)), t - F(2))]
        s = root_s3(rowA, rowB, walls)
        fails = check(f"D3-1 t={t}: s = {s} (want {S_TAB[t]})",
                      s == S_TAB[t], fails)
        # D3-1b attainment witnesses (in-region, min = s)
        if t <= 0:
            a_v = eval_form(Af, VERTEX)
            b_v = eval_form(Bf, VERTEX)
            f_v = eval_form(Ff, VERTEX)
            fails = check(f"D3-1b t={t}: vertex attains 0 "
                          f"(A=B=0, F={f_v} >= 0)",
                          a_v == 0 and b_v == 0 and f_v >= 0, fails)
        else:
            wp = (F(-2) + 2 * t, F(-2), F(2))
            a_v = eval_form(Af, wp)
            b_v = eval_form(Bf, wp)
            f_v = eval_form(Ff, wp)
            fails = check(f"D3-1b t={t}: witness A=B=2t={2 * t}, "
                          f"F={f_v} >= 0",
                          a_v == 2 * t and b_v == 2 * t
                          and f_v >= 0, fails)
        ent_root = ([("A", Af, F(1)), ("B", Bf, F(1)),
                     ("F", Ff, F(1))] + BOX3)
        fails = check(f"D3-2 t={t}: root dim (want {RDIM_TAB[t]})",
                      dim_of(ent_root, 3) == RDIM_TAB[t], fails)
        ent_mp = [("F", Ff, F(1))] + BOX3
        fails = check(f"D3-3 t={t}: M' dim (want 3)",
                      dim_of(ent_mp, 3) == 3, fails)
        cp = cross3(Af[:3], Bf[:3])
        fails = check(f"D3-3 t={t}: cross {cp} = (-t,-t,-2) ≠ 0",
                      cp == (-t, -t, F(-2)), fails)
        # ---- branch_A: pin A
        x0A = (F(0), F(0), F(0))
        ZA = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
        fails = check(f"D3-4 t={t}: branch_A frame",
                      frame_ok([Af], x0A, ZA), fails)
        entA = [("B", Bf, F(1)), ("F", Ff, F(1))] + BOX3
        dA = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1))] + entA, 3)
        fails = check(f"D3-4 t={t}: branch_A dim (want {ADIM_TAB[t]})",
                      dA == ADIM_TAB[t], fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"D3-4 t={t}: branch_A margin {mA} "
                      f"(want {AM_TAB[t]})",
                      mA == AM_TAB[t], fails)
        # D3-4b: the tent/corner structure
        if t > 0:
            v = 4 * t / (3 + t)
            pA = (v - F(2), v - F(2), F(2) - v)
            fails = check(f"D3-4b t={t}: three-way tie "
                          f"x1+2 = B = 2-x3 = {v}",
                          eval_form(X1P, pA) == v
                          and eval_form(Bf, pA) == v
                          and 2 - pA[2] == v, fails)
            fails = check(f"D3-4b t={t}: F slack above the tie",
                          eval_form(Ff, pA) >= v, fails)
        else:
            fails = check(f"D3-4b t={t}: corner (u,x3)=(-2,-2) "
                          f"attains 0 (B=0, x1+2=0, F={eval_form(Ff, VERTEX)} >= 0)",
                          eval_form(Bf, VERTEX) == 0
                          and eval_form(X1P, VERTEX) == 0
                          and eval_form(Ff, VERTEX) >= 0, fails)
        # ---- branch_B: pin A, B
        x0B = (F(-2), F(-2), F(-2))
        ZB = ((t / 2, t / 2, F(1)),)
        fails = check(f"D3-5 t={t}: branch_B frame",
                      frame_ok([Af, Bf], x0B, ZB), fails)
        entB = [("F", Ff, F(1))] + BOX3
        dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entB, 3)
        fails = check(f"D3-5 t={t}: branch_B dim (want {BDIM_TAB[t]})",
                      dB == BDIM_TAB[t], fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"D3-5 t={t}: branch_B margin {mB} "
                      f"(want {BM_TAB[t]})",
                      mB == BM_TAB[t], fails)
        # D3-5b: the opposite-wall tent tie (up) / vertex (down)
        if t > 0:
            wq = 8 / (2 + t)
            pB = (F(-2) + (t / 2) * wq, F(-2) + (t / 2) * wq,
                  F(-2) + wq)
            fails = check(f"D3-5b t={t}: tent tie x1+2 = 2-x3 = "
                          f"{4 * t / (2 + t)}, F above",
                          eval_form(X1P, pB) == 4 * t / (2 + t)
                          and 2 - pB[2] == 4 * t / (2 + t)
                          and eval_form(Ff, pB) >= 4 * t / (2 + t),
                          fails)
        else:
            fails = check(f"D3-5b t={t}: vertex w=0: x1+2 = x3+2 = 0 "
                          f"(kept live zeros), F = {-t} >= 0",
                          eval_form(X1P, VERTEX) == 0
                          and eval_form(X3P, VERTEX) == 0
                          and eval_form(Ff, VERTEX) >= 0, fails)
        # D3-6 branch_B census
        if t == 0:
            fails = check("D3-6 t=0: x1+2, x2+2 vacuous on the line "
                          "(the ride)",
                          vac(X1P, x0B, ZB) and vac(X2P, x0B, ZB),
                          fails)
        else:
            g1, c1 = restrict(X1P, x0B, ZB)
            fails = check(f"D3-6 t={t}: x1+2 KEPT and VARYING "
                          f"(grad {g1}, const 0)",
                          (not vac(X1P, x0B, ZB)) and any(g1)
                          and c1 == 0, fails)
        fails = check(f"D3-6 t={t}: x3+2 kept on the line",
                      not vac(X3P, x0B, ZB), fails)
        # ---- N: pin A, F
        x0N = (F(-2), F(-2), F(-2) + t)
        ZN = ((F(1), F(1), F(0)),)
        fails = check(f"D3-7 t={t}: N frame",
                      frame_ok([Af, Ff], x0N, ZN), fails)
        entN = [("B", Bf, F(1))] + BOX3
        dN = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gF", Ff, F(1)), ("gF", Ff, F(-1))] + entN, 3)
        fails = check(f"D3-7 t={t}: N dim (want {NDIM_TAB[t]})",
                      dN == NDIM_TAB[t], fails)
        mN = node_margin_box(entN, x0N, ZN)
        fails = check(f"D3-7 t={t}: N margin {mN} (want {NM_TAB[t]})",
                      mN == NM_TAB[t], fails)
        if t == 0:
            fails = check("D3-7b t=0: B = 0 at the vertex — the "
                          "(c2) single-VERTEX region "
                          "{A=0,F=0,B>=0,box} = {(-2,-2,-2)}",
                          eval_form(Bf, VERTEX) == 0, fails)
        if t > 0:
            wN = t * t / 3
            pN = (F(-2) + wN, F(-2) + wN, F(-2) + t)
            fails = check(f"D3-7b t={t}: B-tent tie B = x1+2 = "
                          f"{t * t / 3}, x3+2 = {t} above",
                          eval_form(Bf, pN) == t * t / 3
                          and eval_form(X1P, pN) == t * t / 3
                          and eval_form(X3P, pN) == t
                          and t >= t * t / 3, fails)
        # ---- LEAF: pin A, F, B
        x0L = (F(-2) + t * t / 2, F(-2) + t * t / 2, F(-2) + t)
        ZL = ()
        fails = check(f"D3-8 t={t}: leaf frame",
                      frame_ok([Af, Ff, Bf], x0L, ZL), fails)
        entL = list(BOX3)
        dL = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gF", Ff, F(1)), ("gF", Ff, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entL,
                     3)
        fails = check(f"D3-8 t={t}: leaf dim (want {LDIM_TAB[t]})",
                      dL == LDIM_TAB[t], fails)
        mL = node_margin_box(entL, x0L, ZL)
        fails = check(f"D3-8 t={t}: leaf margin {mL} "
                      f"(want {LM_TAB[t]})",
                      mL == LM_TAB[t], fails)
        # D3-9 leaf slack laws
        fails = check(f"D3-9 t={t}: x1+2 = x2+2 = t^2/2 "
                      f"(got {eval_form(X1P, x0L)})",
                      eval_form(X1P, x0L) == t * t / 2
                      and eval_form(X2P, x0L) == t * t / 2, fails)
        fails = check(f"D3-9 t={t}: x3+2 = t (got "
                      f"{eval_form(X3P, x0L)})",
                      eval_form(X3P, x0L) == t, fails)
    # D3-10 leaf census
    fails = check("D3-10 t=0: all THREE adjacent slacks VACUOUS "
                  "at the vertex leaf",
                  vac(X1P, VERTEX, ()) and vac(X2P, VERTEX, ())
                  and vac(X3P, VERTEX, ()), fails)
    for t, x3v in ((F(-1, 4), F(-1, 4)), (F(1, 4), F(1, 4)),
                   (F(1, 2), F(1, 2))):
        x0L = (F(-2) + t * t / 2, F(-2) + t * t / 2, F(-2) + t)
        g3, c3 = restrict(X3P, x0L, ())
        fails = check(f"D3-10 t={t}: x3+2 KEPT = {x3v}",
                      not vac(X3P, x0L, ()) and c3 == x3v, fails)
        g1, c1 = restrict(X1P, x0L, ())
        fails = check(f"D3-10 t={t}: x1+2 KEPT = {t * t / 2}",
                      not vac(X1P, x0L, ()) and c1 == t * t / 2,
                      fails)
    # D3-11 closed forms + firing slopes
    for t in (F(1, 4), F(1, 2)):
        fails = check(f"D3-11 t={t}: s^+ = 2t closed form",
                     S_TAB[t] == 2 * t, fails)
        fails = check(f"D3-11 t={t}: m_A = 4t/(3+t) closed form",
                     AM_TAB[t] == 4 * t / (3 + t), fails)
        fails = check(f"D3-11 t={t}: m_B = 4t/(2+t) closed form",
                     BM_TAB[t] == 4 * t / (2 + t), fails)
        fails = check(f"D3-11 t={t}: m_N = t^2/3 closed form "
                      "(SILENT up)",
                     NM_TAB[t] == t * t / 3, fails)
        fails = check(f"D3-11 t={t}: m_L = t^2/2 closed form "
                      "(W-type jump up)",
                     LM_TAB[t] == t * t / 2, fails)
    for t in (F(-1, 2), F(-1, 4)):
        fails = check(f"D3-11 t={t}: m_L = t closed form "
                      "(one-sided first-order sign-flip down)",
                     LM_TAB[t] == t, fails)
        fails = check(f"D3-11 t={t}: all-quiet chain s = m_A = "
                      "m_B = 0 (N empty)",
                     S_TAB[t] == 0 and AM_TAB[t] == 0
                     and BM_TAB[t] == 0 and NM_TAB[t] is None
                     and NDIM_TAB[t] is None, fails)
    fails = check("D3-11: root up slope 2 (both t)",
                 (S_TAB[F(1, 4)] - S_TAB[F(0)]) / F(1, 4) == 2
                 and (S_TAB[F(1, 2)] - S_TAB[F(0)]) / F(1, 2) == 2,
                 fails)
    fails = check("D3-11: branch_A up slope 16/13 at 1/4",
                 (AM_TAB[F(1, 4)] - AM_TAB[F(0)]) / F(1, 4)
                 == F(16, 13), fails)
    fails = check("D3-11: branch_B jump slope 56/9 at 1/4",
                 (BM_TAB[F(0)] - BM_TAB[F(1, 4)]) / F(1, 4)
                 == F(56, 9), fails)
    fails = check("D3-11: N up ratio 1/12 at 1/4 (silent)",
                 NM_TAB[F(1, 4)] / F(1, 4) == F(1, 12), fails)
    fails = check("D3-11: leaf jump slope 127/8 at 1/4",
                 (LM_TAB[F(0)] - LM_TAB[F(1, 4)]) / F(1, 4)
                 == F(127, 8), fails)
    fails = check("D3-11: leaf down slope 17 at -1/4",
                 (LM_TAB[F(0)] - LM_TAB[F(-1, 4)]) / F(1, 4)
                 == 17, fails)
    fails = check("D3-11: leaf down slope 9 at -1/2",
                 (LM_TAB[F(0)] - LM_TAB[F(-1, 2)]) / F(1, 2) == 9,
                 fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
