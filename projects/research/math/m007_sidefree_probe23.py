#!/usr/bin/env python3
"""M007 §6.7 probe 23 (2026-11-19, session 25, fifteenth unit):
the μ1p CORROBORATION — machine checks of the frame/degree
laws of Lemma μ1p (the moving-polygon reduction proof) on
CONSTRUCTED instances of every configuration case. Pure
exact algebra (Fractions); no LP, no randomness, no probe
imports. Pre-registered BEFORE run-1; failures preserved.

MOTIVATION: μ1p (PROVED, §6.7(μ1p)) proves, for one-parameter
d = 3 matrix entries and a single nondegenerate pin A_t:
(P1) a CONSTANT frame exists ⟺ (a¹,c¹) = λ(a⁰,c⁰) ⟺
  A_t = (1+λt)A₀ (the plane t-invariant); in particular the
  fully t-free pin (λ = 0) and NO OTHER configuration — a
  fixed x₀ cannot ride a translating plane (λ = 0 forces
  c¹ = 0);
(P2) LINEAR frames (x₀, Z affine in t) exist in the
  TRANSLATION case (a¹ = 0, c¹ ≠ 0) and the ROTATION case
  (a⁰, a¹ independent; the v₁ ∈ ker a⁰ ∩ ker a¹ + the
  surjectivity of a⁰·|_{ker a¹} construction), with the
  degree-2 composition formulas
  grad_f = Z⁰ᵀa_f⁰ + t(Z¹ᵀa_f⁰+Z⁰ᵀa_f¹) + t²(Z¹ᵀa_f¹),
  const_f = (a_f⁰·x₀⁰+c_f⁰) + t(a_f¹·x₀⁰+a_f⁰·x₀¹+c_f¹)
            + t²(a_f¹·x₀¹);
(P3) the RESCALE-TRANSLATE refinement (a¹ = λa⁰ ≠ 0,
  c¹ ≠ λc⁰): NO affine frame; the restricted constants are
  P_f(t)/(1+λt) with P_f polynomial of degree ≤ 2
  (P_f = −(c⁰+tc¹)(a_f(t)·a⁰)/|a⁰|² + (1+λt)c_f(t)); the
  tie-system rows scaled by (1+λt) (nonzero near 0) become
  polynomial of degree ≤ 2 with UNCHANGED solutions;
(P4) in case (P1) the restricted problem is affine in
  (w, t) (degree ≤ 1) — the (λ5)/(λ11c) standing
  hypothesis.

THE INSTANCES (box-free, pure algebra; the entries are the
D4-flavored forms plus synthetic moving-gradient entries):
  I1 (case i, λ = 0 — the machine pin): A = x₁−x₂;
     frame x₀ = (0,0,0), Z = ((1,1,0),(0,0,1)).
  I2 (case i, λ = 2): A_t = (1+2t)(x₁−x₂); same frame.
  I3 (ii-α₁ pure translation): A_t = x₁−x₂+t;
     x₀(t) = (−t/2, t/2, 0); Z constant as above.
  I4 (ii-β rotation): A_t = (x₁−x₂) + t(x₃+1);
     a⁰ = (1,−1,0), c⁰ = 1, a¹ = (0,0,1), c¹ = 1;
     v₁ = (1,1,0); v₂(t) = (0,0,1)+t(−1/2,1/2,0);
     x₀(t) = (−1/2,−1/2,0)+t(−1/2,1/2,0).
  I5 (ii-α₂ rescale-translate — THE refinement): A_t =
     (1+2t)(x₁−x₂)+t; λ = 2; x₀(t) = −(t/(2(1+2t)))·(1,−1,0);
     Z constant as above.

PRE-REGISTERED LAWS (J-notation none; exact values
hand-derived twice):

P23-1 (I1, the t-cancellation): B = −x₁−x₂−4+t(x₃+2)
  restricted: grad = (−2, t), const = −4 EXACTLY (the
  registered D1/D4 branch_A t-cancellation).
P23-2 (I2): A_t(x₀) = 0 for x₀ ∈ {(0,0,0), (1,1,5),
  (2,2,−3)} at every grid t; the restricted B is IDENTICAL
  to P23-1 (constant frame ⟹ entry data unchanged);
  a(t) × a⁰ = 0 (parallel motion).
P23-3 (I3): (a) every point with A₀(x₀) = 0 has
  A_t(x₀) = t ≠ 0 for t ≠ 0 (no constant point); (b) the
  linear frame: A_t(x₀(t)) = 0 ∀t; (c) B restricted: grad
  (−2, t), const 2t−4 (degree 1); (d) E := t·x₁: grad
  (t, 0), const −t²/2 — the DEGREE-2 composition, equal
  to t²·(a_E¹·x₀¹) with a_E¹·x₀¹ = (1,0,0)·(−1/2,1/2,0) =
  −1/2 (the μ1p t² formula VERIFIED EXACTLY).
P23-4 (I4): (a) a(t)·v₁ = 0, a(t)·v₂(t) = 0, v₁ × v₂(t)
  ≠ 0 at every t; (b) A_t(x₀(t)) = 0 ∀t; (c) E := t·x₁
  under the MOVING frame: grad = (t, −t²/2) — the t²
  coefficient −1/2 = Z¹ᵀa_E¹ with Z¹ = [0|(−1/2,1/2,0)]
  (the μ1p grad formula VERIFIED); const = −t/2 − t²/2 =
  t·(a_E¹·x₀⁰ + c_E¹) + t²·(a_E¹·x₀¹) with
  a_E¹·x₀⁰ = −1/2, a_E¹·x₀¹ = −1/2 (the μ1p const formula
  VERIFIED EXACTLY).
P23-5 (I5, the refinement): (a) NO affine x₀ exists: the
  identically-zero conditions on (α, β) = (a⁰·x₀⁰,
  a⁰·x₀¹) are {α = 0; 2α+β+1 = 0; 2β = 0} — inconsistent
  (α = β = 0 forced, then 1 = 0); machine-checked over
  the (α, β) grid AND by the sweep (every grid pair has
  some grid t with α+t(2α+β+1)+2βt² ≠ 0);
  (b) the rational particular solution
  x₀(t) = −(t/(2(1+2t)))·(1,−1,0) satisfies A_t(x₀(t)) = 0
  at every grid t (1+2t ≠ 0 on the grid);
  (c) E := t·x₁: const_E = −t²/(2(1+2t)) RATIONAL, and
  P_E := (1+2t)·const_E = −t²/2 POLYNOMIAL degree 2, equal
  to the μ1p formula −(c⁰+tc¹)(a_E(t)·a⁰)/|a⁰|² +
  (1+2t)c_E(t) = −t²/2;
  (d) THE ROW-CLEARING PRESERVES SOLUTIONS: the three-way
  tie {E = v, G₂ = v, X1P = v} on the slice (G₂ = x₃+2−t;
  X1P = x₁+2), solved exactly at every grid t from the
  RATIONAL system and from the (1+2t)-CLEARED system —
  identical (u, s, v) — and every cleared coefficient
  polynomial of degree ≤ 2 (the cleared X1P row: 2+7t/2
  rhs, degree 1; the cleared E row: t+2t², degree 2; the
  cleared G₂ rhs: 2+3t−2t², degree 2).
P23-6 (the (λ5) standing hypothesis, case (i)): D4's
  branch_A entries under the constant frame: B (−2, t |
  −4), F (0, 1 | 2−t), G (0, −1 | −t): all AFFINE in
  (w, t) — the (λ11c) standing hypothesis holds verbatim.

Grid TS23 = (−1/4, −1/8, 0, 1/8, 1/4) (the λ = 2 pole at
t = −1/2 excluded). Honest record: the instance values
(v₂¹ = (−1/2,1/2,0), x₀⁴ = (−1/2,−1/2,0), the −t²/2
compositions, the P_E formula match, the cleared-row
constants 2+7t/2, 2+3t−2t²) hand-derived in the first
pass and re-verified entry-by-entry at write-up (second
pass). Run-1 failures, if any, preserved per discipline.

Output preserved in m007_sidefree_probe23-output.txt.

[(p23-1) CORRECTION, dated 2026-11-19, after run-1 (9 FAILs
+ a crash; preserved verbatim at
m007_sidefree_probe23-run1-FAILED.txt). Two causes. (i) A
FRAME-ORIGIN CARRYOVER — the (p20-1) coordinate-carryover
class, now caught BY THE MACHINE: the pre-registered
P23-1/2/6 constants (const_B = −4, the t-cancellation;
F: 2−t; G: 2−t) are the REGISTERED tie-system values,
derived in the s = x₃+2 slice frame (origin x₀ = (0,0,−2));
the code carried the origin at (0,0,0), where const_B =
2t−4 — the constant term of an entry is frame-origin
data and must be re-derived per frame. Fixed: P23-1/2/6
use the registered origin (0,0,−2) (whose w₂ IS the s
coordinate); P23-3/4/5 keep their designed origins (their
values were derived there). (ii) Two dead-code crash lines
(tuple × Fraction) — removed. No LAW changed; the μ1p
claims are frame-covariant, the instance values are not.]

[(p23-2) CORRECTION, dated 2026-11-19, after run-2 (12
FAILs, preserved verbatim at
m007_sidefree_probe23-run2-FAILED.txt). Three distinct
first-pass design slips, ALL caught by the machine, NONE
touching the μ1p laws (which are frame-covariant and
value-independent): (i) the P23-4 ORIGIN dropped −c⁰: the
designed x₀⁴ = (−1/2,−1/2,0) has a⁰·x₀⁴ = 0 ≠ −c⁰ = −1 —
the origin must SATISFY THE PIN; corrected to
x₀⁰ = (0,1,0) (a⁰·x₀⁰ = −1 ✓), x₀¹ = (−1/2,1/2,0)
unchanged, x₀(t) = (−t/2, 1+t/2, 0); consequently the
P23-4d pre-registered const_E = −t/2 − t²/2 is CORRECTED
to const_E = −t²/2 (t¹ coefficient a_E¹·x₀⁰ + c_E¹ = 0; t²
coefficient a_E¹·x₀¹ = −1/2 — the μ1p const formula now
verified with BOTH coefficients, one of them exactly 0).
(ii) a sign slip in the run-2 cleared_E expression (the
code negated (1+2t)·const_E; P_E = (1+2t)·const_E =
−t²/2 as pre-registered — the LAW was right, the code line
wrong). (iii) the P23-6 pre-registration itself had F and
G's constants SWAPPED (written "F (0,1 | 2−t), G (0,−1 |
−t)"; the correct restricted values — recomputed from the
forms, and matching the registered D4 branch_A tie rows —
are F = x₃+2−t: grad (0,1), const −t; G = −x₃−t: grad
(0,−1), const 2−t; the registered tie (B, G, u+2) row for
G is (0,−1,−1 | t−2) ⟹ G = 2−t−s ✓). Corrected in the
code; the docstring law text above stands with this
bracket. Derivation catch tally through probe 23 run-2:
the (p20-1) frame/coordinate-carryover class now has THREE
machine-confirmed instances ((p20-1), (μ3c attribution),
(p23-1)) plus this origin-slip class.]
"""
import sys
from fractions import Fraction as F

TS23 = (F(-1, 4), F(-1, 8), F(0), F(1, 8), F(1, 4))
ABG = (F(-2), F(-1), F(-1, 2), F(-1, 4), F(0),
       F(1, 4), F(1, 2), F(1), F(2))

fails = []


def check(label, ok):
    if ok:
        print(f"PASS  {label}")
    else:
        fails.append(label)
        print(f"FAIL  {label}")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def ev(form, x):
    """form = (a1, a2, a3, c); value a.x + c."""
    return dot(form[:3], x) + form[3]


def restrict(form, x0, Z):
    """Restricted (grad, const) at the frame (x0, Z)."""
    grad = tuple(dot(Z[r], form[:3]) for r in range(len(Z)))
    const = dot(form[:3], x0) + form[3]
    return grad, const


def solve3(rows, rhs):
    """Exact 3x3 solve; None if singular. rows = 3x3."""
    M = [list(rows[i]) + [rhs[i]] for i in range(3)]
    for col in range(3):
        piv = None
        for r in range(col, 3):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for r in range(3):
            if r != col and M[r][col] != 0:
                f = M[r][col] / pv
                for c2 in range(col, 4):
                    M[r][c2] -= f * M[col][c2]
    return tuple(M[i][3] / M[i][i] for i in range(3))


def poly_coeffs(vals, ts):
    """Exact interpolation: the polynomial through (t, val)
    for 5 grid points, returned low-to-high; None if degree
    > 4 (ill-conditioned by construction here: 5 points)."""
    # Newton's divided differences, exact
    n = len(ts)
    dd = list(vals)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) / (ts[i] - ts[i - j])
    # expand Newton form to monomials
    coeffs = [F(0)] * n
    for i in range(n - 1, -1, -1):
        # multiply accumulated by (t - ts[i-1])... standard:
        pass
    # simpler: build by Horner from the top
    coeffs = [dd[n - 1]]
    for i in range(n - 2, -1, -1):
        # coeffs = coeffs*(t - ts[i]) + dd[i]
        new = [F(0)] * (len(coeffs) + 1)
        for j, c in enumerate(coeffs):
            new[j + 1] += c
            new[j] += -ts[i] * c
        new[0] += dd[i]
        coeffs = new
    # trim
    while len(coeffs) > 1 and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs


def deg_of(coeffs):
    """Degree of a coefficient list (0 for the zero poly)."""
    d = -1
    for i, c in enumerate(coeffs):
        if c != 0:
            d = i
    return d


def main():
    print("M007 probe 23: the mu1p frame/degree laws "
          "(constructed instances; pre-registered)")
    Z0 = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
    x00 = (F(0), F(0), F(-2))   # (p23-1) the registered frame

    def Bform(t):
        # B = -x1 - x2 - 4 + t(x3 + 2)
        return (F(-1), F(-1), t, 2 * t - 4)

    def Eform(t):
        # E = t * x1 (moving gradient; c = 0)
        return (t, F(0), F(0), F(0))

    # ==== P23-1 (I1: the t-cancellation) ====
    for t in TS23:
        g, c = restrict(Bform(t), x00, Z0)
        check(f"P23-1 t={t}: B|slice grad {g} = (−2, t), "
              f"const {c} = −4 (the t-cancellation)",
              g == (F(-2), t) and c == F(-4))
    # ==== P23-2 (I2: case i, lambda = 2) ====
    p2_ok = True
    for t in TS23:
        At = (F(1) + 2 * t, -(F(1) + 2 * t), F(0), F(0))
        for p in ((0, 0, 0), (1, 1, 5), (2, 2, -3)):
            if ev(At, p) != 0:
                p2_ok = False
        check(f"P23-2 t={t}: a(t) × a⁰ = 0 (parallel)",
              cross(At[:3], (F(1), F(-1), F(0)))
              == (F(0), F(0), F(0)))
        g, c = restrict(Bform(t), x00, Z0)
        check(f"P23-2 t={t}: B restricted IDENTICAL to "
              f"P23-1 ({g}, {c})",
              g == (F(-2), t) and c == F(-4))
    check("P23-2: all fixed points on every plane", p2_ok)
    # ==== P23-3 (I3: pure translation) ====
    for t in TS23:
        At = (F(1), F(-1), F(0), t)
        # (a) no constant point: any x with A_0(x) = 0
        bad = False
        for u in (F(-1), F(0), F(1), F(2)):
            for s in (F(0), F(1), F(3)):
                p = (u, u, s - 2)
                if ev(At, p) != t:
                    bad = True
        check(f"P23-3a t={t}: A_t(u,u,x3) = t ≠ 0 on the "
              f"A₀ = 0 grid (no constant point)", not bad)
        # (b) the linear frame
        x0t = (-t / 2, t / 2, F(0))
        check(f"P23-3b t={t}: A_t(x₀(t)) = 0",
              ev(At, x0t) == 0)
        # (c) B restricted: degree 1
        g, c = restrict(Bform(t), x0t, Z0)
        check(f"P23-3c t={t}: B grad {g} = (−2, t), const "
              f"{c} = 2t−4 (degree 1)",
              g == (F(-2), t) and c == 2 * t - 4)
        # (d) E := t x1: the degree-2 composition
        gE, cE = restrict(Eform(t), x0t, Z0)
        check(f"P23-3d t={t}: E grad {gE} = (t, 0), const "
              f"{cE} = −t²/2 = t²·(a_E¹·x₀¹)",
              gE == (t, F(0)) and cE == -t * t / 2
              and dot((F(1), F(0), F(0)),
                      (F(-1, 2), F(1, 2), F(0))) == F(-1, 2))
    # ==== P23-4 (I4: rotation) ====
    v1 = (F(1), F(1), F(0))
    for t in TS23:
        at = (F(1), F(-1), t)
        ct = 1 + t
        v2t = (-t / 2, t / 2, F(1))
        x0t = (-t / 2, 1 + t / 2, F(0))
        check(f"P23-4a t={t}: a(t)·v₁ = 0, a(t)·v₂(t) = 0, "
              f"v₁ × v₂(t) ≠ 0",
              dot(at, v1) == 0 and dot(at, v2t) == 0
              and any(cc != 0 for cc in cross(v1, v2t)))
        check(f"P23-4b t={t}: A_t(x₀(t)) = 0",
              dot(at, x0t) + ct == 0)
        Zt = (v1, v2t)
        gE, cE = restrict(Eform(t), x0t, Zt)
        # the mu1p formulas: Z¹ = [0 | (-1/2, 1/2, 0)]
        Z1col = (F(-1, 2), F(1, 2), F(0))
        t2_grad = dot(Z1col, (F(1), F(0), F(0)))  # Z¹ᵀ a_E¹
        check(f"P23-4c t={t}: E grad {gE} = (t, −t²/2), the "
              f"t² coeff = Z¹ᵀa_E¹ = {t2_grad}",
              gE == (t, -t * t / 2) and t2_grad == F(-1, 2))
        x00_ = (F(0), F(1), F(0))
        x01_ = (-F(1, 2), F(1, 2), F(0))
        t1_const = (dot((F(1), F(0), F(0)), x00_)
                    + dot((F(0), F(0), F(0)), x01_) + 0)
        t2_const = dot((F(1), F(0), F(0)), x01_)
        check(f"P23-4d t={t}: E const {cE} = "
              f"t·({t1_const}) + t²·({t2_const}) "
              "(the mu1p const formula)",
              cE == t * t1_const + t * t * t2_const
              and t1_const == F(0)
              and t2_const == F(-1, 2)
              and cE == -t * t / 2
              and dot((F(1), F(-1), F(0)), x00_) + 1 == 0)
    # ==== P23-5 (I5: rescale-translate — the refinement) ====
    # (a) the no-affine-frame argument
    consistent = None
    for al in ABG:
        for be in ABG:
            if (al == 0 and 2 * al + be + 1 == 0 and 2 * be == 0):
                consistent = (al, be)
    check("P23-5a: the (α, β) system {α=0; 2α+β+1=0; 2β=0} "
          "has NO grid solution (no affine x₀)",
          consistent is None)
    sweep_ok = True
    for al in ABG:
        for be in ABG:
            if all(al + t * (2 * al + be + 1) + 2 * be * t * t == 0
                   for t in TS23):
                sweep_ok = False
    check("P23-5a: the sweep — every grid (α, β) fails to "
          "vanish identically", sweep_ok)
    for t in TS23:
        at = (1 + 2 * t, -(1 + 2 * t), F(0))
        ct = t
        # (b) the rational particular solution
        x0t = (-t / (2 * (1 + 2 * t)), t / (2 * (1 + 2 * t)),
               F(0))
        check(f"P23-5b t={t}: 1+2t = {1 + 2 * t} ≠ 0 and "
              f"A_t(x₀(t)) = 0",
              (1 + 2 * t) != 0 and dot(at, x0t) + ct == 0)
        # (c) E := t x1: rational const, polynomial P_E
        gE, cE = restrict(Eform(t), x0t, Z0)
        PE = (1 + 2 * t) * cE
        # the mu1p formula:
        c0, c1 = F(0), F(1)
        a0 = (F(1), F(-1), F(0))
        aEt = (t, F(0), F(0))
        cEt = F(0)
        PE_formula = (-(c0 + t * c1) * dot(aEt, a0)
                      / dot(a0, a0) + (1 + 2 * t) * cEt)
        check(f"P23-5c t={t}: const_E = {cE} = "
              f"−t²/(2(1+2t)) RATIONAL; P_E = {PE} = −t²/2 "
              f"= the mu1p formula {PE_formula}",
              cE == -t * t / (2 * (1 + 2 * t))
              and PE == -t * t / 2 and PE == PE_formula)
        # (d) the tie system + row-clearing
        # entries: E = t x1, G2 = x3 + 2 - t, X1P = x1 + 2
        # restricted (u, s): grad/const
        gE2, cE2 = gE, cE  # E: grad (t, 0)
        G2 = (F(0), F(0), F(1), 2 - t)
        gG2, cG2 = restrict(G2, x0t, Z0)
        X1P = (F(1), F(0), F(0), F(2))
        gX, cX = restrict(X1P, x0t, Z0)
        check(f"P23-5d t={t}: restricted grads E {gE2} = (t,0),"
              f" G₂ {gG2} = (0,1), X1P {gX} = (1,0)",
              gE2 == (t, F(0)) and gG2 == (0, F(1))
              and gX == (F(1), F(0)))
        # the RATIONAL tie system {g·w + c = v} for the three:
        # rows in (u, s, v): g_u, g_s, -1 | rhs = -c
        rows = [(gE2[0], gE2[1], F(-1), -cE2),
                (gG2[0], gG2[1], F(-1), -cG2),
                (gX[0], gX[1], F(-1), -cX)]
        sol = solve3([r[:3] for r in rows], [r[3] for r in rows])
        # the CLEARED system: each row scaled by (1+2t)
        k = 1 + 2 * t
        rows_cl = [(gE2[0] * k, gE2[1] * k, -k, -cE2 * k),
                   (gG2[0] * k, gG2[1] * k, -k, -cG2 * k),
                   (gX[0] * k, gX[1] * k, -k, -cX * k)]
        sol_cl = solve3([r[:3] for r in rows_cl],
                        [r[3] for r in rows_cl])
        check(f"P23-5d t={t}: the tie solutions IDENTICAL: "
              f"{sol} = {sol_cl} (row-clearing preserves "
              "solutions)",
              sol is not None and sol == sol_cl)
        # the cleared coefficients POLYNOMIAL degree <= 2:
        # collect across t and interpolate
    # interpolate the cleared rhs/constants across the grid
    cleared_E = [(1 + 2 * t) * (-t * t / (2 * (1 + 2 * t)))
                 for t in TS23]
    cleared_G2 = [(1 + 2 * t) * (2 - t) for t in TS23]
    cleared_X = [(1 + 2 * t) * (2 - t / (2 * (1 + 2 * t)))
                 for t in TS23]
    for name, vals, want_deg in (("E", cleared_E, 2),
                                 ("G₂", cleared_G2, 2),
                                 ("X1P", cleared_X, 1)):
        co = poly_coeffs(vals, TS23)
        check(f"P23-5d: the cleared {name} rhs interpolates "
              f"to degree {deg_of(co)} ≤ {want_deg}: {co}",
              deg_of(co) <= want_deg)
    # the exact cleared constants: -t²/2, 2+3t-2t², 2+7t/2
    check("P23-5d: cleared E rhs = −t²/2 exactly",
          all(cleared_E[i] == -TS23[i] * TS23[i] / 2
              for i in range(5)))
    check("P23-5d: cleared G₂ rhs = 2+3t−2t² exactly",
          all(cleared_G2[i] == 2 + 3 * TS23[i]
              - 2 * TS23[i] * TS23[i] for i in range(5)))
    check("P23-5d: cleared X1P rhs = 2+7t/2 exactly",
          all(cleared_X[i] == 2 + F(7, 2) * TS23[i]
              for i in range(5)))
    # ==== P23-6 (the (lambda 5) standing hypothesis) ====
    for t in TS23:
        Bg, Bc = restrict(Bform(t), x00, Z0)
        Fg, Fc = restrict((F(0), F(0), F(1), 2 - t), x00, Z0)
        Gg, Gc = restrict((F(0), F(0), F(-1), -t), x00, Z0)
        check(f"P23-6 t={t}: D4 branch_A entries affine in "
              f"(w,t): B {Bg}|{Bc}, F {Fg}|{Fc}, G {Gg}|{Gc}",
              Bg == (F(-2), t) and Bc == F(-4)
              and Fg == (F(0), F(1)) and Fc == -t
              and Gg == (F(0), F(-1)) and Gc == 2 - t)

    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
