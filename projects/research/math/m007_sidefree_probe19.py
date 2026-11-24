#!/usr/bin/env python3
"""M007 §6.7 probe 19 (2026-11-22, session 25, fifth unit):
family D2 — the PIVOT variant of the d = 3 box-edge
leaf (the (λ15)(c1) sign-flip question RESOLVED for
the D1 stratum class: the d = 2 W′ one-sided exit
does NOT port; the d = 3 analog is the PIVOT).
Pre-registered BEFORE run-1; all laws hand-derived and
second-pass re-verified this window.

MOTIVATION. D1 (probe 18, (λ16)) realized the (c1)
edge dichotomy's STATIONARY variant (the leaf point
slides along the edge, opens at t² through one wall:
the W-type jump 1 → t²). The open question: the
sign-flip variant — can the leaf point exit the box
at FIRST order through ONE adjacent wall (the W′
port)? The design notes (cycles, last unit) found
the tension: a first-order exit needs a t-linear
term non-vanishing on the crossing wall; but any
t-linear x₁/x₂-term in B perturbs the root corner
budget at first order (kills the up-side region if
negative, fires s⁺ if positive). THE RESOLUTION
(derived this window, stratum class = the D1
edge-segment loci): let the perturbations be
+ t·α(x) on A and + t·β(x) on B, α/β affine,
evaluated at the t = 0 leaf point q₀ = (−2,−2,1).
Up-side root silence REQUIRES β(q₀) = 0 EXACTLY
(β₀ < 0: the up-side region dies at first order;
β₀ > 0: a first-order sliver, s⁺ = Θ(t) fires).
Then the leaf velocity is FORCED:
  v₁ = (β₀ − α₀)/2 = −α₀/2,  v₂ = (α₀ + β₀)/2 = +α₀/2,
  v₃ = 1:
the two adjacent wall slacks move EQUAL AND OPPOSITE
at first order. So the (c1) dichotomy at a d = 3 box
edge is: STATIONARY (α₀ = 0: the D1 leaf, second-
order positive opening, W-type) vs PIVOT (α₀ ≠ 0:
first-order exits through BOTH adjacent walls on
OPPOSITE sides of t = 0). A one-sided exit is
IMPOSSIBLE in this stratum class — the W′ sign-flip
does not port to the d = 3 edge.

FAMILY D2 (the pivot specimen; α ≡ 1 constant, β ≡ 0):
  A = x₁ − x₂ + t·x₃                (σ+1)
  B = −x₁ − x₂ − 4 + t(x₃ − 1)      (σ+1, D1's B)
  Region: box ∩ {x₃ ≤ 1 + t}         (D1's cap)
  box [−2,2]³; TS = (−1/2, −1/4, 0, 1/4, 1/2).
At t = 0 identical to D1 (A₀ = x₁−x₂): the same
edge-segment stratum. The leaf point solves EXACTLY:
  q(t) = (−2 − t/2, −2 + t/2 + t², 1+t)
  (A(q) = B(q) = C(q) = 0 identically in t).
The two adjacent wall slacks at the leaf:
  x₁+2 = −t/2        (exits for t > 0)
  x₂+2 = t/2 + t²     (exits for −1/2 < t < 0;
                       ZERO at t = −1/2: the point
                       re-enters exactly ON the wall)
— the pivot, machine-checkable verbatim.

PRE-REGISTERED LAWS:

D2-1 root s: UP s⁺ = t² (the corner product, as D1:
witness (−2,−2,1+t), min(A,B) = t²; bound B ≤ t(x₃−1)
≤ t²); DOWN s⁻ = −(5/2)t — the crossing-reach with
the pivot trade: the crossing {A=B} is now the plane
2x₁ + 4 + t = 0 (x₁ = −2 − t/2, INSIDE for t < 0),
and the max over it of A = B lands at (x₂,x₃) =
(−2,−2): value −(5/2)t. Table (5/4, 5/8, 0, 1/16,
1/4). FIRES at the root first-order DOWN (not a β).

D2-2 root dims (3, 3, 1, 3, 3): the same edge-segment
stratum as D1 at t = 0 (R_M(0) = the box EDGE segment
{(−2,−2)} × x₃ ∈ [−2,1]); 3-dim slivers both sides.

D2-3 M′ dims 3 throughout; ∇A × ∇B = (0, −2t, −2) ≠ 0
at all five t (A's t-row is (1,−1,t) as in D1).

D2-4 branch_A (pin A; x₀ = (−2,−2,0), Z = [(1,1,0),
(0,t,1)]): on the slice B = −2x₁ − 4 − t (the
t-CANCELLATION persists, but now with a −t remainder).
Region: x₁ ≤ −2 − t/2 ∩ box: dims (2, 2, 1, None,
None) — DOWN-side the B-wall crossing x₁ = −2−t/2
moves INSIDE the box: the region re-opens as a 2-dim
STRIP (a NEW dim-jump type: the stratum passes
THROUGH the box wall at t = 0: 1 → 2); UP-side the
strip is outside: EMPTY. Margins (1/6, 1/12, 0,
−1/4, −1/2): down = the (B, x₁+2) crossing value
−t/3 (B = −t−2u vs u: u = −t/3); up = −t (B ≤ −t
on the box, attained at x₁ = −2 with all other
entries ≥ −t): THE W′-TYPE SIGN-FLIP MARGIN LAW AT
d = 3 — first-order BOTH sides with ASYMMETRIC
slopes (1/3 down, 1 up): FIRES. (Note: dim None but
margin −t up-side: the margin is over slice∩box,
which is nonempty; the REGION is empty. The
distinction is machine-witnessed.)

D2-5 branch_B (pin A, B; the crossing line {x₁ =
−2−t/2, x₂ = −2−t/2+tx₃}; x₀ = (−2−t/2, −2−t/2, 0),
Z = [(0,t,1)]): dims (1, 1, 1, None, None) — the
D1 WALL RIDE is BROKEN: the line now sits at constant
x₁-gap −t/2 from the wall (inside for t < 0, ENTIRELY
OUTSIDE the box for t > 0: None). Margins (1/4, 1/8,
3/2, None, None): at t = 0 the D1 tent 3/2; for
t < 0 the box slack x₁+2 = −t/2 is a LIVE CONSTANT
(the broken ride's gap, opening LINEARLY) and CAPS
the margin at |t|/2 — the (p17-2) lesson in a new
guise: the INVERTED vacuity jump 3/2 → |t|/2 (the
entry re-enters the min from vacuous to live
constant): FIRES (slope 11/2 at −1/4 → ∞).

D2-6 branch_B census: x₁+2 vacuous on the line at
t = 0 ONLY (the ride); at t = −1/4 a LIVE CONSTANT
with value 1/8 = |t|/2 (kept); x₂+2 vacuous at t = 0,
live (varying) at t = −1/4.

D2-7 N (pin A, C; the chord {(w, w+t+t², 1+t)}; x₀ =
(−2, −2+t+t², 1+t), Z = [(1,1,0)]): on the chord
B = −2w − 4 − t; the box x₂-wall forces w ≥ −2 − t −
t²; B ≥ 0 forces w ≤ −2 − t/2. The window is NONEMPTY
iff t = 0 or t ≤ −1/2 (|t|/2 ≥ t²): on the grid the
region exists ONLY at t = 0 and t = −1/2 (the single
point (−7/4, −2, 1/2)): dims (0, None, 0, None,
None). Margins (0, −1/8, 0, −1/4, −1/2): the max of
B at the x₂-wall endpoint w = −2−t−t², value
−(|t| − 2t²) down-side (NEGATIVE on (−1/2, 0): at
−1/4 exactly −1/8; back to 0 at −1/2) and −t up-side:
FIRES both sides (non-monotone down: the margin
returns to 0 as the window re-opens at |t| = 1/2).

D2-8 LEAF (pin A, C, B; the point q(t); Z = []): dims
(0, None, 0, None, None) (the point is outside the
box except at t = 0 and t = −1/2, where it sits ON
the x₂-wall). Margins — the PIVOT SIGN-FLIP TABLE
(1/4, −1/16, 1, −1/8, −1/4): at k = 0 the box
slacks are pure entries (out-of-box NEGATIVE slacks
stay in the min — probe 7 part-D convention): the
margin = min over kept slacks at q(t). At t = 0 both
x₁+2 and x₂+2 are VACUOUS (dropped): the D1 value 1
(capped by the live constant 2−x₃ = 1). For t ≠ 0
(within the grid): the margin is the NEGATIVE pivot
slack: up-side x₁+2 = −t/2 (−1/8 at 1/4, −1/4 at
1/2); down-side at −1/4 x₂+2 = −1/16. AT t = −1/2:
x₂+2 = 0 is VACUOUS (dropped!) so the margin is NOT
0 but 1/4 = x₁+2 (the next entries 2−x₃ = 3/2 etc.
are larger) — the vacuity semantics machine-witnessed
in the pivot context: the re-entering point sits ON
the wall and the would-be capping slack is dropped.
FIRING: the leaf fires BOTH sides (slopes 9/2 up,
17/4 down at ±1/4). [(p19-1) CORRECTION, dated
2026-11-22, after run-1: the pre-registered docstring
first said 17/2 down — an arithmetic slip in the
derived slope constant only ((1+1/16)·4 = 17/4); every
substantive law (all s-values, dims, margins,
censuses, pivot slacks: 109 checks) PASSED on run-1;
run-1 preserved as -run1-FAILED.txt with exactly this
one failure.]

D2-9 LEAF census — the PIVOT SLACK LAWS: x₁+2 = −t/2
and x₂+2 = t/2 + t² at ALL five t (exact evaluation
at q(t)); x₁+2 vacuous at t = 0 only; x₂+2 vacuous
at t = 0 AND t = −1/2 (the re-entry), kept at
t = −1/4 (−1/16) and t = 1/4 (3/16).

D2-10 firing slopes (exact): root down 5/2;
branch_A up 1, down 1/3; branch_B down jump 11/2;
N up 1; leaf up 9/2, down 17/4 [(p19-1) corrected
from 17/2 after run-1 — arithmetic slip in the
derived constant; the margins themselves unchanged].

CONSEQUENCE (if the run confirms): the (c1) edge
dichotomy at d = 3 is STATIONARY vs PIVOT (D1 vs
D2); the d = 2 W′ one-sided sign-flip has NO d = 3
edge analog under up-side root silence (derived for
the D1 stratum class: the edge-segment loci with the
corner budget structure — draft-level generality,
specimen-verified). Secondary laws: the broken ride
(the wall-riding line at linear gap |t|/2, capping
the branch margin — the inverted vacuity jump); the
branch_A stratum flip (dim 1 → 2 down / None up,
with the sign-flip margin (1/3, 1) slopes); the
all-firing chain (the α-perturbation converts D1's
quiet branch_A and N into first-order firing nodes:
every level of the D2 chain fires).

DERIVATION ERRORS CAUGHT AND CORRECTED BEFORE
RUN-1 (the honest record): (i) the cycles design
notes' first candidates (+t·x₂, +t·x₁ on B) were
found to kill the up-side ROOT region at first
order (max B over box∩cap < 0) — the tension that
led to the pivot-dichotomy derivation; the working
design puts the perturbation on A (+t·1, i.e. A =
x₁−x₂+t·x₃), where A is SLACK at the up-side corner
(non-binding), leaving s⁺ = t² intact; (ii) a sign
error in the general velocity solve (v₂ was first
written −(α₀+β₀)/2; the exact solve of the leaf
system gives +(α₀+β₀)/2 — caught by checking the
closed form q(t) against the linearization);
(iii) a semantics error on the leaf at out-of-box
points (the margins were first taken as None; the
k = 0 convention keeps NEGATIVE box slacks in the
min — caught by re-reading node_margin_box's
docstring before writing the predictions).

Output preserved in m007_sidefree_probe19-output.txt.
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

S_TAB = {F(-1, 2): F(5, 4), F(-1, 4): F(5, 8), F(0): F(0),
         F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
RDIM_TAB = {F(-1, 2): 3, F(-1, 4): 3, F(0): 1, F(1, 4): 3,
            F(1, 2): 3}
ADIM_TAB = {F(-1, 2): 2, F(-1, 4): 2, F(0): 1,
            F(1, 4): None, F(1, 2): None}
AM_TAB = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 12), F(0): F(0),
          F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}
BDIM_TAB = {F(-1, 2): 1, F(-1, 4): 1, F(0): 1,
            F(1, 4): None, F(1, 2): None}
BM_TAB = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 8), F(0): F(3, 2),
          F(1, 4): None, F(1, 2): None}
NDIM_TAB = {F(-1, 2): 0, F(-1, 4): None, F(0): 0,
            F(1, 4): None, F(1, 2): None}
NM_TAB = {F(-1, 2): F(0), F(-1, 4): F(-1, 8), F(0): F(0),
          F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}
LDIM_TAB = {F(-1, 2): 0, F(-1, 4): None, F(0): 0,
            F(1, 4): None, F(1, 2): None}
LM_TAB = {F(-1, 2): F(1, 4), F(-1, 4): F(-1, 16), F(0): F(1),
          F(1, 4): F(-1, 8), F(1, 2): F(-1, 4)}

X1P = (F(1), F(0), F(0), F(2))   # x1 + 2
X2P = (F(0), F(1), F(0), F(2))   # x2 + 2


def main():
    print("M007 §6.7 probe 19: family D2 — the PIVOT variant")
    print("(pre-registered predictions in the docstring)")
    fails = []
    for t in TS:
        Af = (F(1), F(-1), t, F(0))
        Bf = (F(-1), F(-1), t, -t - F(4))
        Cf = (F(0), F(0), F(-1), F(1) + t)
        # ---- root
        rowA = ((F(1), F(-1), t, F(-1)), F(0))
        rowB = ((F(-1), F(-1), t, F(-1)), t + F(4))
        walls = [((F(0), F(0), F(-1), F(0)), -(F(1) + t))]
        s = root_s3(rowA, rowB, walls)
        fails = check(f"D2-1 t={t}: s = {s} (want {S_TAB[t]})",
                     s == S_TAB[t], fails)
        ent_root = ([("A", Af, F(1)), ("B", Bf, F(1)),
                     ("C", Cf, F(1))] + BOX3)
        fails = check(f"D2-2 t={t}: root dim (want {RDIM_TAB[t]})",
                     dim_of(ent_root, 3) == RDIM_TAB[t], fails)
        ent_mp = [("C", Cf, F(1))] + BOX3
        fails = check(f"D2-3 t={t}: M' dim (want 3)",
                     dim_of(ent_mp, 3) == 3, fails)
        cp = cross3(Af[:3], Bf[:3])
        fails = check(f"D2-3 t={t}: cross {cp} ≠ 0",
                     any(c != 0 for c in cp), fails)
        # ---- branch_A: pin A
        x0A = (F(-2), F(-2), F(0))
        ZA = ((F(1), F(1), F(0)), (F(0), t, F(1)))
        fails = check(f"D2-4 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        entA = [("B", Bf, F(1)), ("C", Cf, F(1))] + BOX3
        dA = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1))] + entA, 3)
        fails = check(f"D2-4 t={t}: branch_A dim (want {ADIM_TAB[t]})",
                     dA == ADIM_TAB[t], fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"D2-4 t={t}: branch_A margin {mA} "
                     f"(want {AM_TAB[t]})",
                     mA == AM_TAB[t], fails)
        # ---- branch_B: pin A, B
        x0B = (F(-2) - t / 2, F(-2) - t / 2, F(0))
        ZB = ((F(0), t, F(1)),)
        fails = check(f"D2-5 t={t}: branch_B frame",
                     frame_ok([Af, Bf], x0B, ZB), fails)
        entB = [("C", Cf, F(1))] + BOX3
        dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entB, 3)
        fails = check(f"D2-5 t={t}: branch_B dim (want {BDIM_TAB[t]})",
                     dB == BDIM_TAB[t], fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"D2-5 t={t}: branch_B margin {mB} "
                     f"(want {BM_TAB[t]})",
                     mB == BM_TAB[t], fails)
        # D2-6 census on the line
        if t == 0:
            fails = check("D2-6 t=0: x1+2 vacuous on the line "
                          "(the ride)",
                          vac(X1P, x0B, ZB), fails)
            fails = check("D2-6 t=0: x2+2 vacuous on the line",
                          vac(X2P, x0B, ZB), fails)
        if t == F(-1, 4):
            fails = check("D2-6 t=-1/4: x1+2 KEPT (broken ride)",
                         not vac(X1P, x0B, ZB), fails)
            g, c = restrict(X1P, x0B, ZB)
            fails = check("D2-6 t=-1/4: x1+2 live constant = 1/8",
                          (not any(g)) and c == F(1, 8), fails)
            fails = check("D2-6 t=-1/4: x2+2 KEPT (varying)",
                         not vac(X2P, x0B, ZB), fails)
        # ---- N: pin A, C
        x0N = (F(-2), F(-2) + t + t * t, F(1) + t)
        ZN = ((F(1), F(1), F(0)),)
        fails = check(f"D2-7 t={t}: N frame",
                     frame_ok([Af, Cf], x0N, ZN), fails)
        entN = [("B", Bf, F(1))] + BOX3
        dN = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gC", Cf, F(1)), ("gC", Cf, F(-1))] + entN, 3)
        fails = check(f"D2-7 t={t}: N dim (want {NDIM_TAB[t]})",
                     dN == NDIM_TAB[t], fails)
        mN = node_margin_box(entN, x0N, ZN)
        fails = check(f"D2-7 t={t}: N margin {mN} (want {NM_TAB[t]})",
                     mN == NM_TAB[t], fails)
        # ---- LEAF: pin A, C, B
        x0L = (F(-2) - t / 2, F(-2) + t / 2 + t * t, F(1) + t)
        ZL = ()
        fails = check(f"D2-8 t={t}: leaf frame",
                     frame_ok([Af, Cf, Bf], x0L, ZL), fails)
        entL = list(BOX3)
        dL = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gC", Cf, F(1)), ("gC", Cf, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))] + entL,
                    3)
        fails = check(f"D2-8 t={t}: leaf dim (want {LDIM_TAB[t]})",
                     dL == LDIM_TAB[t], fails)
        mL = node_margin_box(entL, x0L, ZL)
        fails = check(f"D2-8 t={t}: leaf margin {mL} "
                     f"(want {LM_TAB[t]})",
                     mL == LM_TAB[t], fails)
        # D2-9 pivot slack laws + census
        v1 = eval_form(X1P, x0L)
        v2 = eval_form(X2P, x0L)
        fails = check(f"D2-9 t={t}: x1+2 = -t/2 (got {v1})",
                     v1 == -t / 2, fails)
        fails = check(f"D2-9 t={t}: x2+2 = t/2+t^2 (got {v2})",
                     v2 == t / 2 + t * t, fails)
        if t == 0:
            fails = check("D2-9 t=0: x1+2 vacuous at the leaf",
                         vac(X1P, x0L, ZL), fails)
            fails = check("D2-9 t=0: x2+2 vacuous at the leaf",
                         vac(X2P, x0L, ZL), fails)
        if t == F(-1, 2):
            fails = check("D2-9 t=-1/2: x2+2 VACUOUS at the leaf "
                         "(re-entry ON the wall)",
                         vac(X2P, x0L, ZL), fails)
            fails = check("D2-9 t=-1/2: x1+2 kept (1/4)",
                         not vac(X1P, x0L, ZL), fails)
        if t == F(-1, 4):
            fails = check("D2-9 t=-1/4: x2+2 kept (-1/16)",
                         not vac(X2P, x0L, ZL), fails)
            g, c = restrict(X2P, x0L, ZL)
            fails = check("D2-9 t=-1/4: x2+2 value = -1/16",
                         c == F(-1, 16), fails)
        if t == F(1, 4):
            fails = check("D2-9 t=1/4: x2+2 kept (3/16)",
                         not vac(X2P, x0L, ZL), fails)
            g, c = restrict(X2P, x0L, ZL)
            fails = check("D2-9 t=1/4: x2+2 value = 3/16",
                         c == F(3, 16), fails)
    # D2-10 firing slopes (exact identities)
    fails = check("D2-10: root down slope 5/2",
                 (S_TAB[F(-1, 4)] - S_TAB[F(0)]) / F(1, 4)
                 == F(5, 2), fails)
    fails = check("D2-10: branch_A up slope 1",
                 (AM_TAB[F(0)] - AM_TAB[F(1, 4)]) / F(1, 4)
                 == F(1), fails)
    fails = check("D2-10: branch_A down slope 1/3",
                 (AM_TAB[F(-1, 4)] - AM_TAB[F(0)]) / F(1, 4)
                 == F(1, 3), fails)
    fails = check("D2-10: branch_B down jump slope 11/2",
                 (BM_TAB[F(0)] - BM_TAB[F(-1, 4)]) / F(1, 4)
                 == F(11, 2), fails)
    fails = check("D2-10: N up slope 1",
                 (NM_TAB[F(0)] - NM_TAB[F(1, 4)]) / F(1, 4)
                 == F(1), fails)
    fails = check("D2-10: leaf up slope 9/2",
                 (LM_TAB[F(0)] - LM_TAB[F(1, 4)]) / F(1, 4)
                 == F(9, 2), fails)
    fails = check("D2-10: leaf down slope 17/4",
                 (LM_TAB[F(0)] - LM_TAB[F(-1, 4)]) / F(1, 4)
                 == F(17, 4), fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
