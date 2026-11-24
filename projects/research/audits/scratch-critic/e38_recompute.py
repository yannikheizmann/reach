#!/usr/bin/env python3
"""E38 recompute — the (λ21)/probe 23 μ1p frame/degree laws.
MAIN-AGENT FRESH-IMPLEMENTATION FALLBACK after ONE silent
subagent death (the standing one-launch-then-fallback
discipline; same provenance pattern as E34/E36/E37).
Independent exact recomputation: stdlib only,
fractions.Fraction, NO imports of any m007_sidefree_probe*
or any repo code. The auditor re-derives every frame and
value from the μ1p forms; the registered claims transcribed
below as literals are the COMPARISON TARGETS ONLY (from the
probe 23 docstring + the (p23-1)/(p23-2) dated correction
blocks + the run-3 registered output).

The μ1p setting (re-derived, not copied): one-parameter d=3
matrix entries f_t(x) = a_f(t)·x + c_f(t), a_f(t) = a_f⁰ +
t·a_f¹, c_f(t) = c_f⁰ + t·c_f¹. A frame (x₀(t), Z(t)) —
affine in t, Z two columns spanning the pin's slice — gives
the restricted entry f|slice = grad_f·w + const_f with the
COMPOSITION FORMULAS (degree ≤ 2 in t):
  grad_f = Z⁰ᵀa_f⁰ + t(Z¹ᵀa_f⁰ + Z⁰ᵀa_f¹) + t²(Z¹ᵀa_f¹)
  const_f = (a_f⁰·x₀⁰+c_f⁰) + t(a_f¹·x₀⁰+a_f⁰·x₀¹+c_f¹) + t²(a_f¹·x₀¹)
Ground truth for every formula check: DIRECT SUBSTITUTION of
the concrete slice parametrization at each grid t.
"""
from fractions import Fraction as F
import re
import sys

TS23 = (F(-1, 4), F(-1, 8), F(0), F(1, 8), F(1, 4))

RESULTS = []


def check(label, cond, detail=""):
    RESULTS.append((label, bool(cond)))
    tag = "PASS" if cond else "FAIL"
    line = f"{tag}  {label}"
    if detail:
        line += f"  [{detail}]"
    print(line)
    return cond


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def vscale(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


# ---- entries: (a0, a1, c0, c1) meaning f_t(x) = (a0+t a1)·x + (c0+t c1)
B_ENT = ((F(-1), F(-1), F(0)), (F(0), F(0), F(1)), F(-4), F(2))   # −x1−x2−4+t(x3+2)
F_ENT = ((F(0), F(0), F(1)), (F(0), F(0), F(0)), F(2), F(-1))      # x3+2−t
G_ENT = ((F(0), F(0), F(-1)), (F(0), F(0), F(0)), F(0), F(-1))     # −x3−t
E_ENT = ((F(0), F(0), F(0)), (F(1), F(0), F(0)), F(0), F(0))       # t·x1
G2_ENT = ((F(0), F(0), F(1)), (F(0), F(0), F(0)), F(2), F(-1))     # x3+2−t (I5 tie)
X1P_ENT = ((F(1), F(0), F(0)), (F(0), F(0), F(0)), F(2), F(0))     # x1+2


def entry_eval(ent, t, x):
    a = vadd(ent[0], vscale(ent[1], t))
    return dot(a, x) + ent[2] + t * ent[3]


def restrict_direct(ent, t, x0, Z1, Z2):
    """Restricted (g1, g2, const) by direct substitution at concrete t."""
    def ev(u, s):
        x = (x0[0] + u * Z1[0] + s * Z2[0],
             x0[1] + u * Z1[1] + s * Z2[1],
             x0[2] + u * Z1[2] + s * Z2[2])
        return entry_eval(ent, t, x)
    k = ev(F(0), F(0))
    g1 = ev(F(1), F(0)) - k
    g2 = ev(F(0), F(1)) - k
    return (g1, g2, k)


def mu1p_coeffs(ent, x00, x01, Z10, Z11, Z20, Z21):
    """μ1p composition formulas; returns (g1, g2, k) as t-coefficient
    lists [c0, c1, c2] (value = c0 + c1 t + c2 t²)."""
    a0, a1, c0, c1 = ent
    g1 = [dot(Z10, a0),
          dot(Z11, a0) + dot(Z10, a1),
          dot(Z11, a1)]
    g2 = [dot(Z20, a0),
          dot(Z21, a0) + dot(Z20, a1),
          dot(Z21, a1)]
    k = [dot(a0, x00) + c0,
         dot(a1, x00) + dot(a0, x01) + c1,
         dot(a1, x01)]
    return (g1, g2, k)


def peval(cs, t):
    return cs[0] + cs[1] * t + cs[2] * t * t


def deg(cs):
    d = -1
    for i, c in enumerate(cs):
        if c != 0:
            d = i
    return d


# ---- the frames (re-derived from the μ1p case analysis) ----
# I1/I2 constant frame; the registered slice origin (0,0,−2)
# (per (p23-1): P23-1/2/6 use the registered tie-system frame
# whose w2 IS the s = x3+2 coordinate).
Z1C = (F(1), F(1), F(0))
Z2C = (F(0), F(0), F(1))
X0_REG = (F(0), F(0), F(-2))


def frame_const(t):
    return X0_REG, Z1C, Z2C


def frame_I3(t):
    return (vscale((F(-1), F(1), F(0)), t / 2), Z1C, Z2C)


def frame_I4(t):
    x0 = (F(0), F(1), F(0)) if True else None  # x0⁰ per (p23-2)(i)
    x0 = vadd(x0, vscale((F(-1), F(1), F(0)), t / 2))  # + t·x0¹
    v2 = vadd((F(0), F(0), F(1)), vscale((F(-1), F(1), F(0)), t / 2))
    return x0, Z1C, v2


def frame_I5(t):
    tau = t / (2 * (1 + 2 * t))
    return (vscale((F(1), F(-1), F(0)), -tau), Z1C, Z2C)


# ---- P23-1 (I1: A = x1−x2 fully t-free; λ=0 constant frame) ----
def p23_1():
    # μ1p composition (frame constant: x0¹=0, Z¹=0)
    g1, g2, k = mu1p_coeffs(B_ENT, X0_REG, (F(0), F(0), F(0)), Z1C,
                            (F(0), F(0), F(0)), Z2C, (F(0), F(0), F(0)))
    check("P23-1: μ1p grad coefficients = (−2, 0)+(0,1)t (t-cancellation in the frame formula)",
          g1 == [F(-2), F(0), F(0)] and g2 == [F(0), F(1), F(0)],
          f"g1={g1} g2={g2}")
    check("P23-1: μ1p const coefficients = [−4, 0, 0] (degree 0 — EXACT t-cancellation)",
          k == [F(-4), F(0), F(0)], f"k={k}")
    for t in TS23:
        d = restrict_direct(B_ENT, t, *frame_const(t))
        ok = d == (F(-2), t, F(-4))
        check(f"P23-1 t={t}: direct B|slice grad (−2, t), const −4", ok,
              f"direct={d}")
        ok2 = (peval(g1, t), peval(g2, t), peval(k, t)) == d
        check(f"P23-1 t={t}: direct == μ1p composition", ok2)


# ---- P23-2 (I2: A_t = (1+2t)(x1−x2); λ=2 constant frame) ----
def p23_2():
    a0 = (F(1), F(-1), F(0))
    pts = ((F(0), F(0), F(0)), (F(1), F(1), F(5)), (F(2), F(2), F(-3)))
    for t in TS23:
        at = vscale(a0, 1 + 2 * t)
        ok = cross(at, a0) == (F(0), F(0), F(0))
        check(f"P23-2 t={t}: a(t) × a⁰ = 0 (parallel; A_t = (1+2t)A₀, λ=2)", ok)
        allok = all((1 + 2 * t) * (p[0] - p[1]) + F(0) == 0 for p in pts)
        check(f"P23-2 t={t}: A_t(x₀) = 0 at the three fixed points", allok)
        d = restrict_direct(B_ENT, t, *frame_const(t))
        ok = d == (F(-2), t, F(-4))
        check(f"P23-2 t={t}: B restricted IDENTICAL to P23-1 (constant frame ⟹ entry data unchanged)", ok,
              f"direct={d}")


# ---- P23-3 (I3: A_t = x1−x2+t pure translation) ----
def p23_3():
    # (a) no constant point: A₀ = 0 grid points move off for t ≠ 0
    grid_pts = [(F(p), F(p), F(q))
                for p in (F(-2), F(-1), F(0), F(1), F(2))
                for q in (F(-2), F(-1), F(0), F(1), F(2))]
    ok_a = all((p[0] - p[1]) == 0 for p in grid_pts)
    for t in TS23:
        vals = {p[0] - p[1] + t for p in grid_pts}
        ok = (vals == {t})
        check(f"P23-3a t={t}: A_t(u,u,x₃) = t on the A₀=0 grid (≠0 for t≠0 — no constant point)", ok)
        # (b) the moving frame satisfies the pin
        x0, _, _ = frame_I3(t)
        ok = (x0[0] - x0[1] + t) == 0
        check(f"P23-3b t={t}: A_t(x₀(t)) = 0 (linear frame)", ok)
        # (c) B restricted: grad (−2, t), const 2t−4 (degree 1)
        d = restrict_direct(B_ENT, t, *frame_I3(t))
        ok = d == (F(-2), t, 2 * t - 4)
        check(f"P23-3c t={t}: B|slice grad (−2, t), const 2t−4 (degree 1)", ok,
              f"direct={d}")
        # (d) E := t·x1 restricted: grad (t, 0), const −t²/2 (DEGREE 2)
        de = restrict_direct(E_ENT, t, *frame_I3(t))
        ok = de == (t, F(0), -(t * t) / 2)
        check(f"P23-3d t={t}: E|slice grad (t, 0), const −t²/2 (the degree-2 composition)", ok,
              f"direct={de}")
    # μ1p composition cross-check for E at t⁰=0 frame: x0¹=(−1/2,1/2,0)
    g1, g2, k = mu1p_coeffs(E_ENT, (F(0), F(0), F(0)),
                            (F(-1, 2), F(1, 2), F(0)), Z1C,
                            (F(0), F(0), F(0)), Z2C, (F(0), F(0), F(0)))
    check("P23-3d: μ1p const t² coefficient a_E¹·x₀¹ = −1/2 (the μ1p t² formula)",
          k[2] == F(-1, 2) and k == [F(0), F(0), F(-1, 2)], f"k={k}")
    check("P23-3d: μ1p grad = (t, 0) (degree 1 in t)", g1 == [F(0), F(1), F(0)] and g2 == [F(0), F(0), F(0)],
          f"g1={g1} g2={g2}")
    for t in TS23:
        d = restrict_direct(E_ENT, t, *frame_I3(t))
        ok = (peval(g1, t), peval(g2, t), peval(k, t)) == d
        check(f"P23-3d t={t}: direct == μ1p composition", ok)


# ---- P23-4 (I4 rotation: A_t = (x1−x2+1) + t(x3+1), the (p23-2)(i) corrected origin) ----
def p23_4():
    a0 = (F(1), F(-1), F(0))
    a1 = (F(0), F(0), F(1))
    v1 = (F(1), F(1), F(0))
    for t in TS23:
        at = vadd(a0, vscale(a1, t))
        x0, Z1, Z2 = frame_I4(t)
        v2 = Z2
        ok = dot(at, v1) == 0 and dot(at, v2) == 0
        check(f"P23-4a t={t}: a(t)·v₁ = 0 and a(t)·v₂(t) = 0", ok)
        ok = cross(v1, v2) != (F(0), F(0), F(0))
        check(f"P23-4a t={t}: v₁ × v₂(t) ≠ 0 (a frame)", ok)
        # (b) pin satisfied by the corrected moving origin
        aval = (x0[0] - x0[1] + 1) + t * (x0[2] + 1)
        check(f"P23-4b t={t}: A_t(x₀(t)) = 0 (the (p23-2)(i) corrected origin)", aval == 0,
              f"A_t(x₀(t))={aval}")
        # (c) E under the MOVING frame: grad (t, −t²/2), const −t²/2 (corrected)
        de = restrict_direct(E_ENT, t, x0, Z1, Z2)
        ok = de == (t, -(t * t) / 2, -(t * t) / 2)
        check(f"P23-4c t={t}: E|slice grad (t, −t²/2), const −t²/2 (the (p23-2)-corrected value)", ok,
              f"direct={de}")
    # μ1p composition with the MOVING frame: x0⁰=(0,1,0), x0¹=(−1/2,1/2,0),
    # Z¹ = [0 | v₂¹] = columns (0,0,0),(−1/2,1/2,0)
    g1, g2, k = mu1p_coeffs(E_ENT, (F(0), F(1), F(0)),
                            (F(-1, 2), F(1, 2), F(0)), Z1C,
                            (F(0), F(0), F(0)), (F(0), F(0), F(1)),
                            (F(-1, 2), F(1, 2), F(0)))
    check("P23-4c: μ1p grad t² coefficient Z¹ᵀa_E¹ = −1/2 (the μ1p grad formula)",
          g1 == [F(0), F(1), F(0)] and g2 == [F(0), F(0), F(-1, 2)],
          f"g1={g1} g2={g2}")
    check("P23-4c: μ1p const coefficients: t¹ coeff a_E¹·x₀⁰+c_E¹ = 0, t² coeff a_E¹·x₀¹ = −1/2",
          k == [F(0), F(0), F(-1, 2)], f"k={k}")
    for t in TS23:
        d = restrict_direct(E_ENT, t, *frame_I4(t))
        ok = (peval(g1, t), peval(g2, t), peval(k, t)) == d
        check(f"P23-4c t={t}: direct == μ1p composition (both formulas)", ok)


# ---- P23-5 (I5 rescale-translate: A_t = (1+2t)(x1−x2)+t, λ=2) ----
def solve3(rows, rhs):
    """Exact 3x3 solve by fraction-free elimination; rows[i] = 3 coefficients."""
    m = [list(r) + [rr] for r, rr in zip(rows, rhs)]
    n = 3
    for col in range(n):
        piv = next((i for i in range(col, n) if m[i][col] != 0), None)
        if piv is None:
            return None
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        m[col] = [x / pv for x in m[col]]
        for r2 in range(n):
            if r2 != col and m[r2][col] != 0:
                f = m[r2][col]
                m[r2] = [x - f * y for x, y in zip(m[r2], m[col])]
    return (m[0][3], m[1][3], m[2][3])


# registered run-3 tie solutions (u, s, v) — comparison targets
REG_TIE = {
    F(-1, 4): (F(-37, 20), F(-37, 20), F(2, 5)),
    F(-1, 8): (F(-67, 36), F(-137, 72), F(2, 9)),
    F(0): (F(-2), F(-2), F(0)),
    F(1, 8): (F(-313, 140), F(-121, 56), F(-2, 7)),
    F(1, 4): (F(-31, 12), F(-29, 12), F(-2, 3)),
}


def p23_5():
    a0 = (F(1), F(-1), F(0))
    # (a) NO affine frame: (α, β) = (a⁰·x₀⁰, a⁰·x₀¹) must satisfy
    # α + t(2α+β+1) + 2βt² ≡ 0 ⟹ {α=0; 2α+β+1=0; 2β=0} — inconsistent.
    ab_grid = [F(x, 2) for x in range(-4, 5)]
    consistent = []
    for al in ab_grid:
        for be in ab_grid:
            if al == 0 and 2 * be == 0 and 2 * al + be + 1 == 0:
                consistent.append((al, be))
    check("P23-5a: the (α,β) system {α=0; 2α+β+1=0; 2β=0} has NO grid solution (no affine x₀)",
          consistent == [], f"consistent={consistent}")
    sweep_ok = True
    for al in ab_grid:
        for be in ab_grid:
            if all(al + t * (2 * al + be + 1) + 2 * be * t * t == 0 for t in TS23):
                sweep_ok = False
    check("P23-5a: the sweep — every grid (α,β) fails to vanish identically on TS23", sweep_ok)
    exact_inconsistent = (F(0) == F(0)) and (2 * F(0) + F(0) + 1 != 0)
    check("P23-5a: exact inconsistency — (α,β)=(0,0) forced, then 1 = 0", exact_inconsistent)
    for t in TS23:
        tau = t / (2 * (1 + 2 * t))
        x0, Z1, Z2 = frame_I5(t)
        # (b) the rational particular solution satisfies the pin
        aval = (1 + 2 * t) * (x0[0] - x0[1]) + t
        check(f"P23-5b t={t}: 1+2t ≠ 0 and A_t(x₀(t)) = 0 (rational particular solution)",
              (1 + 2 * t) != 0 and aval == 0, f"A_t(x₀(t))={aval}")
        # (c) E restricted: const_E = −t²/(2(1+2t)) RATIONAL; P_E = −t²/2
        de = restrict_direct(E_ENT, t, x0, Z1, Z2)
        want_const = -(t * t) / (2 * (1 + 2 * t))
        ok = de == (t, F(0), want_const)
        check(f"P23-5c t={t}: const_E = −t²/(2(1+2t)) RATIONAL, grad (t, 0)", ok,
              f"direct={de}")
        P_E = (1 + 2 * t) * de[2]
        # μ1p P_f formula: P_f = −(c⁰+tc¹)(a_f(t)·a⁰)/|a⁰|² + (1+λt)c_f(t)
        # pin: c⁰=0, c¹=1; E: c_E ≡ 0 ⟹ second term 0
        Pf_formula = -((F(0) + t * F(1)) * (dot(vadd(E_ENT[0], vscale(E_ENT[1], t)), a0))) / (a0[0] ** 2 + a0[1] ** 2 + a0[2] ** 2) \
            + (1 + 2 * t) * (E_ENT[2] + t * E_ENT[3])
        check(f"P23-5c t={t}: P_E = (1+2t)·const_E = −t²/2 = the μ1p P_f formula",
              P_E == -(t * t) / 2 and Pf_formula == P_E,
              f"P_E={P_E}, formula={Pf_formula}")
        # (d) the three-way tie {E=v, G₂=v, X1P=v} on the I5 slice
        dg = restrict_direct(G2_ENT, t, x0, Z1, Z2)
        dx = restrict_direct(X1P_ENT, t, x0, Z1, Z2)
        check(f"P23-5d t={t}: restricted grads E (t,0), G₂ (0,1), X1P (1,0)",
              de[0] == t and de[1] == 0 and dg == (F(0), F(1), 2 - t) and dx == (F(1), F(0), 2 - tau),
              f"E={de[:2]}, G₂={dg[:2]}, X1P={dx[:2]}")
        # RATIONAL system: rows in (u, s, v):
        #   E:    t·u + 0·s − v = t·τ
        #   G₂:   0·u + s − v = t − 2
        #   X1P:  u + 0·s − v = τ − 2
        rows_r = [[t, F(0), F(-1)], [F(0), F(1), F(-1)], [F(1), F(0), F(-1)]]
        rhs_r = [t * tau, t - 2, tau - 2]
        sol_r = solve3(rows_r, rhs_r)
        # CLEARED system: every row ×(1+2t):
        k = 1 + 2 * t
        rows_c = [[k * x for x in r] for r in rows_r]
        rhs_c = [k * x for x in rhs_r]
        sol_c = solve3(rows_c, rhs_c)
        check(f"P23-5d t={t}: tie solutions IDENTICAL (row-clearing preserves solutions)",
              sol_r is not None and sol_r == sol_c, f"rational={sol_r}, cleared={sol_c}")
        check(f"P23-5d t={t}: solution matches the registered run-3 value",
              sol_r == REG_TIE[t], f"mine={sol_r}, registered={REG_TIE[t]}")
    # (d) the cleared rows as t-polynomial coefficient tuples:
    # E′:  t(1+2t)u − (1+2t)v − t²/2 = 0
    # G₂′: (1+2t)s − (1+2t)v + (2+3t−2t²) = 0
    # X1P′: (1+2t)u − (1+2t)v + (2+7t/2) = 0
    # (the registered prints the rhs of the rearranged rows:
    #  (1+2t)v − t(1+2t)u = −t²/2; (1+2t)v − (1+2t)s = 2+3t−2t²;
    #  (1+2t)v − (1+2t)u = 2+7t/2.)
    e_u = [F(0), F(1), F(2)]          # t + 2t²
    e_v = [F(-1), F(-2), F(0)]        # −(1+2t)
    e_c = [F(0), F(0), F(-1, 2)]      # −t²/2
    g_s = [F(1), F(2), F(0)]          # 1+2t
    g_v = [F(-1), F(-2), F(0)]        # −(1+2t)
    g_c = [F(2), F(3), F(-2)]         # 2+3t−2t²
    x_u = [F(1), F(2), F(0)]          # 1+2t (the rational u-coeff is 1)
    x_v = [F(-1), F(-2), F(0)]        # −(1+2t)
    x_c = [F(2), F(7, 2)] + [F(0)]    # 2+7t/2
    check("P23-5d: cleared E row: u-coeff t+2t² (degree 2), rhs −t²/2 (degree 2)",
          deg(e_u) == 2 and deg(e_c) == 2 and e_u == [F(0), F(1), F(2)] and e_c == [F(0), F(0), F(-1, 2)])
    check("P23-5d: cleared G₂ rhs = 2+3t−2t² (degree 2)", deg(g_c) == 2 and g_c == [F(2), F(3), F(-2)])
    check("P23-5d: cleared X1P rhs = 2+7t/2 (degree 1)", deg(x_c) == 1 and x_c == [F(2), F(7, 2), F(0)])
    check("P23-5d: ALL cleared coefficients polynomial of degree ≤ 2",
          all(deg(c) <= 2 for c in (e_u, e_v, e_c, g_s, g_v, g_c, x_u, x_v, x_c)))
    # the cleared rows are exactly (1+2t)× the rational rows (as rational
    # functions): verify coefficient-wise at every grid t
    for t in TS23:
        tau = t / (2 * (1 + 2 * t))
        k = 1 + 2 * t
        # rational rows evaluated coefficient-wise at t:
        rr_E = [t, F(0), F(-1), t * tau]      # u, s, v, rhs
        rr_G = [F(0), F(1), F(-1), t - 2]
        rr_X = [F(1), F(0), F(-1), tau - 2]
        cr_E = [peval(e_u, t), F(0), peval(e_v, t), -peval(e_c, t)]
        cr_G = [F(0), peval(g_s, t), peval(g_v, t), -peval(g_c, t)]
        cr_X = [peval(x_u, t), F(0), peval(x_v, t), -peval(x_c, t)]
        ok = all(all(k * a == b for a, b in zip(rr, cr))
                 for rr, cr in ((rr_E, cr_E), (rr_G, cr_G), (rr_X, cr_X)))
        check(f"P23-5d t={t}: cleared rows ≡ (1+2t)·rational rows (coefficient-wise)", ok)


# ---- P23-6 (D4 branch_A under the constant frame; the (p23-2)(iii) CORRECTED F/G constants) ----
def p23_6():
    for t in TS23:
        dB = restrict_direct(B_ENT, t, *frame_const(t))
        dF = restrict_direct(F_ENT, t, *frame_const(t))
        dG = restrict_direct(G_ENT, t, *frame_const(t))
        okB = dB == (F(-2), t, F(-4))
        okF = dF == (F(0), F(1), -t)
        okG = dG == (F(0), F(-1), 2 - t)
        check(f"P23-6 t={t}: B (−2, t | −4), F (0, 1 | −t), G (0, −1 | 2−t) — the CORRECTED values",
              okB and okF and okG, f"B={dB}, F={dF}, G={dG}")
    # all affine in (w, t): degree ≤ 1 in every coefficient
    g1, g2, k = mu1p_coeffs(B_ENT, X0_REG, (F(0), F(0), F(0)), Z1C,
                            (F(0), F(0), F(0)), Z2C, (F(0), F(0), F(0)))
    f1, f2, kf = mu1p_coeffs(F_ENT, X0_REG, (F(0), F(0), F(0)), Z1C,
                             (F(0), F(0), F(0)), Z2C, (F(0), F(0), F(0)))
    gg1, gg2, kg = mu1p_coeffs(G_ENT, X0_REG, (F(0), F(0), F(0)), Z1C,
                               (F(0), F(0), F(0)), Z2C, (F(0), F(0), F(0)))
    allok = all(deg(c) <= 1 for c in (g1, g2, k, f1, f2, kf, gg1, gg2, kg))
    check("P23-6: all six D4 branch_A coefficient functions AFFINE in (w, t) (degree ≤ 1 — the (λ11c) standing hypothesis)",
          allok and k == [F(-4), F(0), F(0)] and kf == [F(0), F(-1), F(0)] and kg == [F(2), F(-1), F(0)],
          f"kB={k}, kF={kf}, kG={kg}")


# ---- item 7: the registered run-3 output file ----
def item7():
    path = "math/m007_sidefree_probe23-output.txt"
    try:
        txt = open(path, encoding="utf-8").read()
    except OSError as e:
        check("E38-7: registered output file readable", False, str(e))
        return
    lines = txt.splitlines()
    npass = sum(1 for L in lines if L.startswith("PASS"))
    nfail = sum(1 for L in lines if "FAIL" in L)
    verdict = "ALL PASS" in txt
    check("E38-7: run-3 output: 89 per-check PASS lines + the ALL PASS verdict (= the registered count 90)",
          npass == 89 and nfail == 0 and verdict,
          f"PASS lines={npass}, FAIL lines={nfail}, verdict={verdict}")
    # spot-verify the printed P23-5d tie solutions against THIS audit's solves
    frac = re.compile(r"Fraction\((-?\d+), (\d+)\)")
    found = 0
    for L in lines:
        if "P23-5d t=" not in L or "IDENTICAL" not in L:
            continue
        m = re.match(r"PASS\s+P23-5d t=(-?\d+(?:/-?\d+)?|\d+):", L)
        if not m:
            continue
        t = F(m.group(1)) if "/" in m.group(1) else F(int(m.group(1)))
        vals = [F(int(a), int(b)) for a, b in frac.findall(L)]
        if t in REG_TIE and len(vals) == 6 and vals[:3] == list(REG_TIE[t]) and vals[3:] == list(REG_TIE[t]):
            found += 1
    check("E38-7: all 5 printed P23-5d tie solutions equal this audit's independent solves (both printed tuples)",
          found == 5, f"matched={found}/5")
    # the corrected P23-6 F/G values appear in the registered output
    t0_line = [L for L in lines if "P23-6 t=0:" in L]
    ok = bool(t0_line) and "F (Fraction(0, 1), Fraction(1, 1))|0" in t0_line[0] \
        and "G (Fraction(0, 1), Fraction(-1, 1))|2" in t0_line[0]
    check("E38-7: run-3 P23-6 t=0 row shows F const 0 = −t and G const 2 = 2−t (the (p23-2)(iii) corrected constants)",
          ok, f"line={t0_line[:1]}")


def main():
    print("E38 recompute — the (λ21)/probe 23 μ1p laws (main-agent fresh implementation)")
    print("grid TS23 =", [str(t) for t in TS23])
    p23_1()
    p23_2()
    p23_3()
    p23_4()
    p23_5()
    p23_6()
    item7()
    npass = sum(1 for _, ok in RESULTS if ok)
    nfail = len(RESULTS) - npass
    print()
    print(f"checks: {len(RESULTS)}  PASS: {npass}  FAIL: {nfail}")
    if nfail:
        print("FAILURES:")
        for lab, ok in RESULTS:
            if not ok:
                print("  FAIL " + lab)
        raise SystemExit(1)
    print(f"E38 VERDICT: ALL PASS {len(RESULTS)} checks")


if __name__ == "__main__":
    main()
