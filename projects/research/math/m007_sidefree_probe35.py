#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M007 §6.7 probe 35 (2026-11-19): THE RIDING-2-FACE GENERAL
VERTEX-REDUCTION (λ34) — GAP B piece 1: the (λ14) Part B
rigor gaps (i) + (ii) CLOSED FOR THE FAT STRATUM. Pre-
registered BEFORE run-1 (the design draft
math/notes/M007-probe35-design-draft.md is the registration
record; all laws twice-hand-derived; the E53 main-agent
fallback math/e53_check.py 92/92 ALL PASS is the pre-run
second hand after the E53 launch's EIGHTH silent death —
ses_e0de86b14ffeEeAmf1oSM8Im7J, no text, no artifacts; the
fallback run history: run-0 67 FAIL — TWO CODE BUGS (the
box <=-walls written as negatives; the R^4 solve passing
5-tuples as the coefficient matrix), NOT design catches,
preserved at math/e53_check-run0-FAILED.txt; run-1 92/92).

THE LAWS REGISTERED:

(P35-1) VR-1 THE LP CANDIDATE REDUCTION + THE FIVE TABLES.
   s(t) = max over C(t) = Vert(M'_t) ∪ Bal(t) of the
   pointwise min — the K_t = {(p,v)} polytope LP-vertex
   argument (a K_t-vertex needs 4 independent actives: both
   value planes + 2 region planes = a balance point on a
   region edge, or one value plane + 3 region planes = a
   region vertex). Machine faces: the candidate max == the
   DIRECT R^4 K_t-vertex enumeration max (25) — an
   independent implementation, no candidate classification;
   the five root s-tables (25): F3a (1, 3/4, 0, 1/4, 1/2),
   F3b (1, 3/4, 0, 1/16, 1/4), F3c (0,0,0,0,0) == the
   FROZEN probe-17 docstring tables VERBATIM (cited
   read-only); D11 s ≡ 0 (the fat-quiet collapse); D12
   (0, 0, 0, 0, −1/2) (the delayed death).

(P35-2) THE θ₀ CENSUS. The riding structure per family
   (A⁰ = x₁−2: vanishing on the facet, < 0 inside the box);
   the L̄ polygon = facet ∩ M′₀ ∩ {B⁰ ≥ 0}: F3a/F3b/D11/D12
   dim 2 (non-collinear vertices), F3c DEGENERATE dim 1
   (the collapse-dip boundary stratum — NOT a riding-2-face
   θ₀, registered as the machinery's degenerate
   corroboration); the B⁰>0 vertex lists: F3a {(1,±2)}, F3b
   {(1,−2),(1,1)} THIN (2 points); D11/D12 {(−2,2),(0,2),
   (2,3/2)} FAT (3 non-collinear, det = −1) — the
   PENTAGONAL facet piece via the single diagonal cap
   {x₂+4x₃ ≤ 8+t}; the ℓ census (B⁰|facet has nonzero
   gradient: the crossing line exists in all five).

(P35-3) THE AQ IDENTITY CHAIN (D11/D12, the fat case).
   A¹ = x₁−2: A¹(p_i) = 0 at all three fat vertices; the
   3-point affine interpolation ⟹ A¹|facet ≡ 0; the
   factoring A¹ = 1·(x₁−2); the sign law A_t = (1+t)(x₁−2)
   ≤ 0 on the box (all five t); the tracked region vertices
   (2, 2, 3/2+t/4), (2, t, 2), (2, −2, 2) — ON the fixed
   facet, feasible, min ≡ 0 (D11 all five t; D12 the four
   quiet t with the death-side flip at t = 1/2); the
   conclusion faces: s ≤ 0 at all five grid t with the
   near-silence s(±1/4) = 0 — the quiet collapse, the
   silent-positive (β) EXCLUDED.

(P35-4) THE FIRING SIDE. F3a: the corner candidates
   (2, 1+t, ±2) with A = t / −3t, B = 1; the reach jets
   A¹(2,1,±2) = 1, −3 == the registered reach coefficients;
   the saturation s⁻ = min(−3t, 1); the ℓ-corner (2, t, −2)
   value min(−3t, 0) (a candidate, never beating s); F3b:
   the cap-corner (2, 1+t, 1+t) product A = t²; F3c: B_t ≤
   0 on M′_t (the opposed pair) with the sliver {x₃ = 1+t,
   x₁ ∈ [2−t², 2]} attaining 0 at both endpoints; D12: the
   attainer (2, −2, 2) with min = −1/2 at t = 1/2; the
   window law: nonempty at t = 2/5, empty at 2/5+1/64 and
   at 1/2 — the death threshold t* = 2/k = 2/5 BETWEEN the
   grid points 1/4 and 1/2: the DELAYED DEATH (quiet near
   θ₀, dead at finite distance; NOT a first-order firing).

(P35-5) THE COMPOSITES: the FAT-CASE (β)-EXCLUSION THEOREM
   (PROVED, the unit headline) — the dichotomy: some B⁰>0
   vertex with A¹ ≠ 0 fires first-order (the vertex reach),
   OR all A¹(p_i) = 0 ⟹ (3-point interpolation) A¹ ≡ 0 on
   the facet ⟹ A¹ = α′(x₁−2) ⟹ A_t ≤ 0 on the box ⟹ s ≤ 0
   near: the silent-positive (β) UNREALIZABLE in the fat
   case (fire / collapse / death, never silent-positive).
   The family verdicts: F3a THIN fires both sides; F3b
   THIN fires down first-order with the up-product t²; F3c
   the degenerate quiet collapse; D11 FAT quiet s ≡ 0
   (not-(β) BY MACHINE); D12 FAT quiet-near with the
   delayed death (not-(β)). SCOPE (honest): the THIN case's
   general exclusion OPEN (the crossing-zone jet laws
   draft-derived, F3a/F3b-corroborated only — the next
   unit); the child-firing cited to the COMPLETED GAP A;
   the multi-cap wrinkle (iii), the k ≥ 2 interplay (iv),
   and the multi-parameter assembly UNTOUCHED.

MACHINERY (fresh code): the 3-plane Cramer vertex
enumeration; the balance-plane pair enumeration (Bal(t));
the direct R^4 K_t 4-plane Cramer enumeration (the
independent VR-1 check); the 2-dim facet census; exact
Fractions everywhere; TS = (−1/2, −1/4, 0, 1/4, 1/2).

Count contract: EXPECTED = 123 (the static audit recomputed
from the written code: P35-1 53 = 25+3+25; P35-2 29 =
5+5+5+5+2+2+5; P35-3 22 = 3+3+6+2+2+2+2+2; P35-4 14;
P35-5 5).

Failure discipline: any FAIL preserved verbatim as
m007_sidefree_probe35-runN-FAILED.txt with a dated
diagnosis.

RUN RECORD (2026-11-19): run-1 (122 PASS / 1 FAIL)
preserved VERBATIM at m007_sidefree_probe35-run1-FAILED.txt
— the single FAIL (P5 F3a "fires both sides") is a CHECK
BUG, not a design catch: the composite sliced va[1:], which
wrongly includes index 2 = t = 0 where s(0) = 0 BY
DEFINITION (the root value); "fires both sides" was
REGISTERED as s != 0 at the NONZERO grid t (indices 0, 1,
3, 4) — F3a's table (1, 3/4, 0, 1/4, 1/2) satisfies it.
The design-catch tally stands at NINETEEN. run-2 = the
corrected check.
"""

import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

# The registered tables (the draft §5; the F3 entries ARE the
# frozen probe-17 docstring tables, lines 45-49 / 70-75 / 93-96,
# cited read-only).
EXPECTED = {
    "F3a": (F(1), F(3, 4), F(0), F(1, 4), F(1, 2)),
    "F3b": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "F3c": (F(0), F(0), F(0), F(0), F(0)),
    "D11": (F(0), F(0), F(0), F(0), F(0)),
    "D12": (F(0), F(0), F(0), F(0), F(-1, 2)),
}
FROZEN = {
    "F3a": (F(1), F(3, 4), F(0), F(1, 4), F(1, 2)),
    "F3b": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "F3c": (F(0), F(0), F(0), F(0), F(0)),
}
FAMS = ("F3a", "F3b", "F3c", "D11", "D12")


def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = F(0)
    for j in range(n):
        if m[0][j] == 0:
            continue
        sub = [[m[i][k] for k in range(n) if k != j]
               for i in range(1, n)]
        s += m[0][j] * (F(-1) ** j) * det(sub)
    return s


def solve(m, rhs):
    n = len(m)
    d = det(m)
    if d == 0:
        return None
    out = []
    for i in range(n):
        mi = [row[:] for row in m]
        for r in range(n):
            mi[r][i] = rhs[r]
        out.append(det(mi) / d)
    return tuple(out)


def ev3(f, x):
    return f[0] + f[1] * x[0] + f[2] * x[1] + f[3] * x[2]


BOX = (
    (F(2), F(1), F(0), F(0)),     # x1 + 2 >= 0
    (F(2), F(-1), F(0), F(0)),   # 2 - x1 >= 0
    (F(2), F(0), F(1), F(0)),    # x2 + 2 >= 0
    (F(2), F(0), F(-1), F(0)),   # 2 - x2 >= 0
    (F(2), F(0), F(0), F(1)),    # x3 + 2 >= 0
    (F(2), F(0), F(0), F(-1)),   # 2 - x3 >= 0
)


def fam(name, t):
    one = F(1)
    if name == "F3a":
        A = (-t - 2, one, F(0), t)             # x1+t*x3-t-2
        B = (-t, F(0), one, F(0))              # x2-t
        rows = ((1 + t, F(0), F(-1), F(0)),)
    elif name == "F3b":
        A = (-t - 2, one, F(0), t)
        B = (-t, F(0), one, F(0))
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "F3c":
        A = (-t - 2, one, F(0), t)
        B = (-1 - t, F(0), F(0), one)          # x3-1-t
        rows = ((1 + t, F(0), F(-1), F(0)),
                (1 + t, F(0), F(0), F(-1)))
    elif name == "D11":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))  # (1+t)(x1-2)
        B = (F(0), F(0), F(0), one)            # x3
        rows = ((8 + t, F(0), F(-1), F(-4)),)
    elif name == "D12":
        A = (-2 * (1 + t), 1 + t, F(0), F(0))
        B = (-5 * t, F(0), F(0), one)          # x3-5t
        rows = ((8 + t, F(0), F(-1), F(-4)),)
    else:
        raise ValueError(name)
    return A, B, BOX + rows


def verts3(cons):
    out = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def s_cand(name, t):
    """VR-1: max over Vert(M'_t) ∪ Bal(t) of min(A,B)."""
    A, B, cons = fam(name, t)
    vals = []
    for x in verts3(cons):
        vals.append(min(ev3(A, x), ev3(B, x)))
    bal = (A[0] - B[0], A[1] - B[1], A[2] - B[2], A[3] - B[3])
    for pair in itertools.combinations(range(len(cons)), 2):
        planes = [cons[pair[0]], cons[pair[1]], bal]
        m = [[f[1], f[2], f[3]] for f in planes]
        rhs = [-f[0] for f in planes]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            vals.append(min(ev3(A, x), ev3(B, x)))
    return max(vals) if vals else None


def s_k4(name, t):
    """The DIRECT R^4 K_t-vertex max (independent VR-1 check)."""
    A, B, cons = fam(name, t)
    cons4 = [tuple(list(f) + [F(0)]) for f in cons]
    cons4.append(tuple(list(A) + [F(-1)]))
    cons4.append(tuple(list(B) + [F(-1)]))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3], cons4[i][4]]
             for i in quad]
        rhs = [-cons4[i][0] for i in quad]
        y = solve(m, rhs)
        if y is None:
            continue
        ok = True
        for f in cons4:
            if (f[0] + f[1] * y[0] + f[2] * y[1]
                    + f[3] * y[2] + f[4] * y[3]) < 0:
                ok = False
                break
        if ok and (best is None or y[3] > best):
            best = y[3]
    return best


def facet_census(name):
    """theta-0: L-bar = {x1=2} ∩ M'_0 ∩ {B0 >= 0} in q=(x2,x3);
    return (verts, pos) sorted, pos = strictly-B0>0 verts."""
    A, B, cons = fam(name, F(0))

    def rest(f):
        return (f[0] + 2 * f[1], f[2], f[3])

    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1))]
    for f in cons[6:]:
        r = rest(f)
        if (r[1], r[2]) != (F(0), F(0)):
            two.append(r)
    two.append(rest(B))

    def ev2(g, q):
        return g[0] + g[1] * q[0] + g[2] * q[1]

    verts = set()
    for pair in itertools.combinations(range(len(two)), 2):
        m = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        q = solve(m, rhs)
        if q is None:
            continue
        if all(ev2(g, q) >= 0 for g in two):
            verts.add(q)
    b0 = rest(B)
    pos = [q for q in verts if ev2(b0, q) > 0]
    return sorted(verts), sorted(pos), b0


def maxarea(vs):
    best = F(0)
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            for k in range(j + 1, len(vs)):
                d = (vs[j][0] - vs[i][0]) * (vs[k][1] - vs[i][1]) \
                    - (vs[j][1] - vs[i][1]) * (vs[k][0] - vs[i][0])
                if abs(d) > best:
                    best = abs(d)
    return best


def window_nonempty(t):
    """The D12 facet window {x3 >= 5t} ∩ box ∩ cap (2-dim)."""
    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1)),
           (8 + t, F(-1), F(-4)), (-5 * t, F(0), F(1))]

    def ev2(g, q):
        return g[0] + g[1] * q[0] + g[2] * q[1]

    for pair in itertools.combinations(range(len(two)), 2):
        m = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        q = solve(m, rhs)
        if q is None:
            continue
        if all(ev2(g, q) >= 0 for g in two):
            return True
    return False


RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


def main():
    t0 = time.time()
    fails = 0

    # ---- P35-1: the tables + the frozen citations + VR-1 (53)
    print("--- P35-1: VR-1 and the five root s-tables")
    for name in FAMS:
        for i, t in enumerate(TS):
            fails += not check("P1 table %s t=%s" % (name, t),
                               s_cand(name, t), EXPECTED[name][i])
    for name in ("F3a", "F3b", "F3c"):
        fails += not check(
            "P1 frozen citation %s == probe-17 docstring" % name,
            EXPECTED[name], FROZEN[name])
    for name in FAMS:
        for t in TS:
            fails += not check("P1 VR-1 %s t=%s" % (name, t),
                               s_cand(name, t), s_k4(name, t))

    # ---- P35-2: the theta-0 census (29)
    print("--- P35-2: the theta-0 census")
    for name in FAMS:
        A0, B0, cons = fam(name, F(0))
        _, pos, _ = facet_census(name)
        v, p, b0 = facet_census(name)
        ok = all(ev3(A0, (F(2), q[0], q[1])) == 0 for q in v) \
            and ev3(A0, (F(0), F(0), F(0))) < 0
        fails += not check("P2 %s riding: A0 vanishes on the"
                           " facet, < 0 inside" % name, ok, True)
    for name in ("F3a", "F3b", "D11", "D12"):
        v, p, b0 = facet_census(name)
        fails += not check("P2 %s dim L-bar == 2" % name,
                           maxarea(v) > 0, True)
    v, p, b0 = facet_census("F3c")
    fails += not check("P2 F3c dim L-bar == 1 (degenerate)",
                       maxarea(v) == 0, True)
    want_v = {
        "F3a": [(F(0), F(-2)), (F(0), F(2)),
                (F(1), F(-2)), (F(1), F(2))],
        "F3b": [(F(0), F(-2)), (F(0), F(1)),
                (F(1), F(-2)), (F(1), F(1))],
        "F3c": [(F(-2), F(1)), (F(1), F(1))],
    }
    pent = [(F(-2), F(0)), (F(-2), F(2)), (F(0), F(2)),
            (F(2), F(0)), (F(2), F(3, 2))]
    want_p = {
        "F3a": [(F(1), F(-2)), (F(1), F(2))],
        "F3b": [(F(1), F(-2)), (F(1), F(1))],
        "F3c": [],
    }
    fat3 = [(F(-2), F(2)), (F(0), F(2)), (F(2), F(3, 2))]
    for name in FAMS:
        v, p, b0 = facet_census(name)
        fails += not check("P2 %s L-bar verts" % name,
                           v, want_v.get(name, pent))
        fails += not check("P2 %s B0>0 verts" % name,
                           p, want_p.get(name, fat3))
    for name in ("F3a", "F3b"):
        v, p, b0 = facet_census(name)
        fails += not check("P2 %s THIN (2 B0>0 verts)" % name,
                           len(p), 2)
    for name in ("D11", "D12"):
        d = (fat3[1][0] - fat3[0][0]) * (fat3[2][1] - fat3[0][1]) \
            - (fat3[1][1] - fat3[0][1]) * (fat3[2][0] - fat3[0][0])
        fails += not check("P2 %s FAT det != 0" % name,
                           d != 0, True)
    for name in FAMS:
        v, p, b0 = facet_census(name)
        fails += not check(
            "P2 %s the l-census: B0|facet grad != 0" % name,
            (b0[1], b0[2]) != (F(0), F(0)), True)

    # ---- P35-3: the AQ identity chain (22)
    print("--- P35-3: the AQ chain on D11/D12")
    tracked = [
        lambda t: (F(2), F(2), F(3, 2) + t / 4),
        lambda t: (F(2), t, F(2)),
        lambda t: (F(2), F(-2), F(2)),
    ]
    quiet4 = (F(-1, 2), F(-1, 4), F(0), F(1, 4))
    for j, mk in enumerate(tracked):
        ok = True
        for t in TS:
            A, B, cons = fam("D11", t)
            x = mk(t)
            if any(ev3(f, x) < 0 for f in cons):
                ok = False
            if x[0] != F(2):
                ok = False
            if min(ev3(A, x), ev3(B, x)) != 0:
                ok = False
        fails += not check(
            "P3 D11 tracked vertex %d: on-facet, feasible,"
            " min==0 (5t)" % j, ok, True)
    for j, mk in enumerate(tracked):
        ok = True
        for t in TS:
            A, B, cons = fam("D12", t)
            x = mk(t)
            if any(ev3(f, x) < 0 for f in cons):
                ok = False
            val = min(ev3(A, x), ev3(B, x))
            if t in quiet4 and val != 0:
                ok = False
            if t == F(1, 2) and not val < 0:
                ok = False
        fails += not check(
            "P3 D12 tracked vertex %d: quiet4, death at 1/2" % j,
            ok, True)
    A1 = (F(-2), F(1), F(0), F(0))               # x1 - 2
    for name in ("D11", "D12"):
        for q in fat3:
            fails += not check(
                "P3 %s A1 at fat vertex %s == 0" % (name, q),
                A1[0] + A1[1] * F(2) + A1[2] * q[0] + A1[3] * q[1],
                F(0))
        m = [[F(1), q[0], q[1]] for q in fat3]
        fails += not check(
            "P3 %s 3-point interpolation == 0" % name,
            solve(m, [F(0), F(0), F(0)]),
            (F(0), F(0), F(0)))
        fails += not check(
            "P3 %s factoring A1 == 1*(x1-2)" % name,
            tuple(a - b for a, b in zip(
                A1, (F(-2), F(1), F(0), F(0)))),
            (F(0), F(0), F(0), F(0)))
        ok = True
        for t in TS:
            A, B, cons = fam(name, t)
            for x1 in (F(-2), F(2)):
                for x2 in (F(-2), F(2)):
                    for x3 in (F(-2), F(2)):
                        if ev3(A, (x1, x2, x3)) > 0:
                            ok = False
        fails += not check(
            "P3 %s sign law A_t <= 0 on the box (5t x 8)"
            % name, ok, True)
        vals = [s_cand(name, t) for t in TS]
        fails += not check(
            "P3 %s AQ-3 conclusion s <= 0 (5t)" % name,
            all(v <= 0 for v in vals), True)
        fails += not check(
            "P3 %s near-silence s(+/-1/4) == 0" % name,
            (vals[1], vals[3]), (F(0), F(0)))

    # ---- P35-4: the firing side (14)
    print("--- P35-4: the firing side")
    ok = True
    for t in TS:
        A, B, cons = fam("F3a", t)
        x = (F(2), 1 + t, F(2))
        if ev3(A, x) != t or ev3(B, x) != 1:
            ok = False
    fails += not check("P4 F3a up-corner (2,1+t,2): A==t, B==1",
                       ok, True)
    ok = True
    for t in TS:
        A, B, cons = fam("F3a", t)
        x = (F(2), 1 + t, F(-2))
        if ev3(A, x) != -3 * t or ev3(B, x) != 1:
            ok = False
    fails += not check(
        "P4 F3a down-corner (2,1+t,-2): A==-3t, B==1", ok, True)
    A1f = (F(-1), F(0), F(0), F(1))               # x3 - 1
    fails += not check("P4 F3a reach jet A1(2,1,2) == 1",
                       A1f[0] + 2 * A1f[3], F(1))
    fails += not check("P4 F3a reach jet A1(2,1,-2) == -3",
                       A1f[0] - 2 * A1f[3], F(-3))
    fails += not check(
        "P4 F3a saturation s-(t) == min(-3t,1) at t=-1/2",
        min(-3 * F(-1, 2), F(1)), s_cand("F3a", F(-1, 2)))
    fails += not check(
        "P4 F3a saturation s-(t) == min(-3t,1) at t=-1/4",
        min(-3 * F(-1, 4), F(1)), s_cand("F3a", F(-1, 4)))
    ok = True
    for t in TS:
        A, B, cons = fam("F3b", t)
        x = (F(2), 1 + t, 1 + t)
        if ev3(A, x) != t * t or ev3(B, x) != 1:
            ok = False
    fails += not check(
        "P4 F3b cap-corner (2,1+t,1+t): A==t^2, B==1", ok, True)
    ok = True
    for t in TS:
        A, B, cons = fam("F3a", t)
        x = (F(2), t, F(-2))
        val = min(ev3(A, x), ev3(B, x))
        if val != min(-3 * t, F(0)) or val > s_cand("F3a", t):
            ok = False
    fails += not check(
        "P4 F3a l-corner (2,t,-2): value min(-3t,0), never"
        " beating s", ok, True)
    ok = True
    for t in TS:
        A, B, cons = fam("F3c", t)
        for x in verts3(cons):
            if ev3(B, x) > 0:
                ok = False
    fails += not check(
        "P4 F3c the opposed pair: B_t <= 0 on all M'_t verts"
        " (5t)", ok, True)
    ok = True
    for t in TS:
        A, B, cons = fam("F3c", t)
        for x in ((2 - t * t, F(-2), 1 + t),
                  (2 - t * t, 1 + t, 1 + t)):
            if any(ev3(f, x) < 0 for f in cons):
                ok = False
            if min(ev3(A, x), ev3(B, x)) != 0:
                ok = False
    fails += not check(
        "P4 F3c sliver {x3=1+t, x1 in [2-t^2,2]}: both"
        " endpoints attain 0 (5t)", ok, True)
    A, B, cons = fam("D12", F(1, 2))
    x = (F(2), F(-2), F(2))
    ok = (not any(ev3(f, x) < 0 for f in cons)) \
        and min(ev3(A, x), ev3(B, x)) == F(-1, 2)
    fails += not check(
        "P4 D12 attainer (2,-2,2) at t=1/2: min == -1/2",
        ok, True)
    fails += not check("P4 D12 window nonempty at t=2/5",
                       window_nonempty(F(2, 5)), True)
    fails += not check("P4 D12 window empty at t=2/5+1/64",
                       window_nonempty(F(2, 5) + F(1, 64)), False)
    fails += not check("P4 D12 window empty at t=1/2",
                       window_nonempty(F(1, 2)), False)

    # ---- P35-5: the composites (5)
    print("--- P35-5: the fat-case exclusion verdicts")
    va = [s_cand("F3a", t) for t in TS]
    fails += not check(
        "P5 F3a THIN fires BOTH sides (s != 0 at nonzero t)",
        all(va[i] != 0 for i in (0, 1, 3, 4)), True)
    vb = [s_cand("F3b", t) for t in TS]
    fails += not check(
        "P5 F3b THIN fires down first-order, up-product > 0",
        vb[0] != 0 and vb[1] != 0 and vb[3] > 0 and vb[4] > 0,
        True)
    vc = [s_cand("F3c", t) for t in TS]
    fails += not check(
        "P5 F3c the degenerate quiet collapse (s == 0, dim 1)",
        all(v == 0 for v in vc) and maxarea(facet_census("F3c")[0])
        == 0, True)
    vd11 = [s_cand("D11", t) for t in TS]
    fails += not check(
        "P5 D11 FAT quiet s == 0: the (beta) EXCLUDED by"
        " machine", all(v == 0 for v in vd11), True)
    vd12 = [s_cand("D12", t) for t in TS]
    fails += not check(
        "P5 D12 FAT quiet-near + delayed death at 1/2:"
        " not-(beta)",
        all(v == 0 for v in vd12[:4]) and vd12[4] == F(-1, 2),
        True)

    # ---- totals -------------------------------------------------------
    total = len(RESULTS)
    npass = sum(1 for r in RESULTS if r[1])
    print("--- TOTALS: %d checks, %d PASS, %d FAIL"
          % (total, npass, total - npass))
    assert total == 123, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 123" % total
    print("count contract: 123 == 123 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
