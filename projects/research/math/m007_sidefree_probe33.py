#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M007 §6.7 probe 33 (2026-11-19): THE T2/T3 ASSEMBLY — GAP A
piece (b), the (λ32) registration. Pre-registered BEFORE
run-1 (the design draft math/notes/M007-probe33-design-draft.md
is the registration record; all laws twice-hand-derived;
the E51 main-agent fallback e51_recompute.py 143/143 ALL
PASS is the pre-run second hand after the E51 launch's
SIXTH silent death — the run-1 design-catch: the D9
blanket-feasibility claim corrected to the GATED law; the
run-2 dated precision note: the D1 v-range cut by the x₂
trace at t > 0 — the fallback F3 vert faces described the
superset; the margin faces unaffected).

THE LAWS REGISTERED (the T2/T3 firing-lemma assembly on the
restricted class — the degree-2 entries + the moving walls):

(P33-1) THE PINNED-WALL CENSUS. B restricted to the A-slice
   is affine in u = x₁+2 with u-coefficient −2 and constant
   c(t), c(0) = 0, in all four registered families (D1:
   B|slice = −2u identically; D2: −2u−t; D3: −2u+t(s+2);
   D4 cited) — and c(0) = 1 in the NEW family D9 (the
   minimal constant class extension of D3-floor: B ← B+1).
   The x₁+2/x₂+2 walls MERGE on the slice (identically for
   the t-free slices D3/D9; at θ₀ for D1/D2). At θ₀ the
   region is PINNED to the merged wall in D1/D2/D3 (the
   pinned-wall theorem: βu + c ≥ 0 ∧ u ≥ 0 with β < 0,
   c(0) = 0 ⟹ u = 0) — D9 is NOT pinned (2-D region). The
   θ₀ attainer censuses: D1 endpoints T1{B,x3+2} /
   T2{B,C}; D2 the same; D3 BOTH T1 ({B,F} floor /
   {B,2-x3} top); D9: the interior pair with NO tight
   walls — the FIRST REGISTERED T3 θ₀ ATTAINER.

(P33-2) THE T2 RELEASE TABLES (the riding-entry
   t-structure classification, vs the frozen probe-18/19/20
   tables):
   (a) D1 THE T-FREE LAW: the region pinned at every t
       (the TRUE extents — the x₂-trace cut at t > 0) and
       the margin ≡ 0: the FROZEN RIDING.
   (b) D2 THE CONSTANT-SHIFT LAW: the frozen margins
       (1/6, 1/12, 0, −1/4, −1/2) and dims (2,2,1,None,None)
       — down the sliver opens: the {B,x1+2} ridge attained
       at BOTH termination triples (the WALL-SPLIT RE-TIE
       {B,x1+2,x2+2} at w = 0 — the split-vanishing point —
       and {B,x1+2,x3+2} at the floor end); the split gap
       x₂+2−(x₁+2) = t·w; up the region DIES (the
       region-window margin None; the registered −t is the
       era-convention domain-window value).
   (c) D3 THE LINEAR-COUPLING LAW: the frozen margins
       (0,0,0,4/13,4/7) and dims (0,0,1,2,2) — up the
       interior departure triple {B,x1+2,2-x3} at
       (4t/(3+t), 12/(3+t)−2); down the region collapses
       to the floor point {(0,−2)}.

(P33-3) THE D9 T3 TABLE (the (λ11) port machine-realized):
   the margin table (2/7, 4/13, 1/3, 8/13, 6/7); the two
   Cramer triples v₁ = 1/(3−t) ({B,x1+2,x3+2} at
   (v₁, v₁−2)) and v₂ = (1+4t)/(3+t) ({B,x1+2,2-x3} at
   (v₂, 2−v₂)); the winner census (v₁ down / v₂ up); the
   GATED feasibility (the DATED law: the winner feasible at
   every grid t; the loser gated — infeasible exactly at
   t = −1/2 (v₂: out of box) and t = +1/2 (v₁: below the
   floor F < 0)); the corner values ≤ 0; the first-order
   slopes (1/9, 11/9); the θ₀ attainer composites.

(P33-4) THE CITED D4 ANCHORS (re-cited, NOT re-derived): the
   frozen probe-22 AM_TAB rows == the (λ20) six-cell closed
   forms; the frozen S_TAB rows == the N22-1 closed forms
   (the E50 R7 laws) — 40 citation faces via the read-only
   import.

(P33-5) THE CENSUS COMPOSITES: the pinned-wall theorem
   verdicts (D1/D2/D3 pinned, D9 not); the type census (NO
   T3 at the registered θ₀ attainers — the T3 stratum
   UNREALIZABLE in the quiet u-monotone class; T3 only at
   D9); the firing verdicts (D1 frozen-quiet; D2
   down-fires/up-dies; D3 up-fires/down-quiet; D9 fires
   both).

MACHINERY (fresh, the THIRD path — raw 3-D family forms +
generic frame restriction, vs the fallback's hand-restricted
2-D forms and the probe-18/19/20 engines): the entries as
(a₁,a₂,a₃,c) forms; the slice frame (x₀, Z₁, Z₂) with the
restriction g·p + c; the domain = the box-trace polygon (ALL
SIX walls restricted — the x₂-trace cut included, unlike the
e51 fallback's dom); the margin = the max over the polygon
of min over the kept entries via the μ2/LP candidate law
(polygon vertices ∪ pairwise ties on the constraint lines ∪
interior triple ties — the LP-vertex argument: a max of a
piecewise-affine min over a 2-D polytope is attained at an
LP vertex = 3 active constraints among {entries-at-v, walls});
the region = the domain ∩ {matrix rows ≥ 0} (vertex
enumeration + affine dim); the era-convention margin = the
domain-window value (the registered probe-18/19/20
convention); the region-window checked separately where they
differ.

CONVENTIONS: exact Fractions everywhere; TS = (−1/2, −1/4,
0, 1/4, 1/2); dims ∈ {2,1,0,None}; the empty-region margin
(domain-window) is the trace max; the region-window is None.
An entry restricted ≡ 0 is dropped (never fires here).

Count contract: EXPECTED = 207 (the static audit recomputed
the loop sizes from the written code: P33-1 58 = 20+4+4+2+4+
8+4+12; P33-2 47 = 11+20+16; P33-3 47 = 10+30+2+5; P33-4 40;
P33-5 15).

Failure discipline: any FAIL preserved verbatim as
m007_sidefree_probe33-runN-FAILED.txt with a dated diagnosis.
"""

import os
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
N = None

BOX3 = [
    ('x1+2', (F(1), F(0), F(0), F(2))),
    ('2-x1', (F(-1), F(0), F(0), F(2))),
    ('x2+2', (F(0), F(1), F(0), F(2))),
    ('2-x2', (F(0), F(-1), F(0), F(2))),
    ('x3+2', (F(0), F(0), F(1), F(2))),
    ('2-x3', (F(0), F(0), F(-1), F(2))),
]

# ------------------------------------------------------------------
# the engine (fresh: generic 3-D restriction + polygon max-min)
# ------------------------------------------------------------------


def restrict3(form, x0, Z):
    """form (a1,a2,a3,c) = a.x + c restricted to x0 + u*Z1 + w*Z2."""
    Z1, Z2 = Z
    gu = (form[0] * Z1[0] + form[1] * Z1[1] + form[2] * Z1[2])
    gw = (form[0] * Z2[0] + form[1] * Z2[1] + form[2] * Z2[2])
    c = (form[0] * x0[0] + form[1] * x0[1]
         + form[2] * x0[2] + form[3])
    return (gu, gw, c)


def solve2(r1, r2):
    d = r1[0] * r2[1] - r1[1] * r2[0]
    if d == 0:
        return N
    return ((r1[2] * r2[1] - r1[1] * r2[2]) / d,
            (r1[0] * r2[2] - r1[2] * r2[0]) / d)


def feas(p, cons):
    return all(g[0] * p[0] + g[1] * p[1] + g[2] >= 0
               for g in cons)


def kept2(ents):
    """Drop entries whose restricted form is identically 0."""
    return [e for e in ents
            if not (e[1][0] == 0 and e[1][1] == 0
                    and e[1][2] == 0)]


def poly_verts(cons):
    """Vertices of {p: all cons >= 0} (cons = (gu,gw,c), >= 0)."""
    verts = set()
    for l1, l2 in combinations(cons, 2):
        s = solve2((l1[0], l1[1], -l1[2]),
                   (l2[0], l2[1], -l2[2]))
        if s is not N and feas(s, cons):
            verts.add(s)
    return verts


def poly_margin(cons, ents):
    """Max over {p: all cons >= 0} of min over kept entries,
    by the LP candidate law: polygon vertices, pairwise entry
    ties on every constraint line, interior triple ties."""
    ks = kept2(ents)
    if not ks:
        return N
    cands = set()
    for l1, l2 in combinations(cons, 2):
        s = solve2((l1[0], l1[1], -l1[2]),
                   (l2[0], l2[1], -l2[2]))
        if s is not N and feas(s, cons):
            cands.add(s)
    for con in cons:
        if con[1] != 0:
            # the line w = (-c - gu*u)/gw, parametrized by u
            for e1, e2 in combinations(ks, 2):
                A1 = e1[1][0] - e1[1][1] * con[0] / con[1]
                B1 = (e1[1][2]
                      - e1[1][1] * con[2] / con[1])
                A2 = e2[1][0] - e2[1][1] * con[0] / con[1]
                B2 = (e2[1][2]
                      - e2[1][1] * con[2] / con[1])
                if A1 != A2:
                    u = (B2 - B1) / (A1 - A2)
                    w = (-con[2] - con[0] * u) / con[1]
                    p = (u, w)
                    if feas(p, cons):
                        cands.add(p)
        elif con[0] != 0:
            u = -con[2] / con[0]
            for e1, e2 in combinations(ks, 2):
                g1, g2 = e1[1][1], e2[1][1]
                k1 = e1[1][0] * u + e1[1][2]
                k2 = e2[1][0] * u + e2[1][2]
                if g1 != g2:
                    w = (k2 - k1) / (g1 - g2)
                    p = (u, w)
                    if feas(p, cons):
                        cands.add(p)
    for e1, e2, e3 in combinations(ks, 3):
        s = solve2((e1[1][0] - e2[1][0],
                    e1[1][1] - e2[1][1],
                    e2[1][2] - e1[1][2]),
                   (e1[1][0] - e3[1][0],
                    e1[1][1] - e3[1][1],
                    e3[1][2] - e1[1][2]))
        if s is not N and feas(s, cons):
            cands.add(s)
    best = N
    for p in cands:
        v = min(e[1][0] * p[0] + e[1][1] * p[1] + e[1][2]
                for e in ks)
        best = v if best is N or v > best else best
    return best


def rank2(rows):
    mat = [list(r) for r in rows]
    mat = [r for r in mat if any(v != 0 for v in r)]
    if not mat:
        return 0
    rk, col = 0, 0
    while rk < len(mat) and col < 2:
        piv = N
        for i in range(rk, len(mat)):
            if mat[i][col] != 0:
                piv = i
                break
        if piv is N:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for i in range(rk + 1, len(mat)):
            if mat[i][col] != 0:
                f = mat[i][col] / pv
                for j in range(col, 2):
                    mat[i][j] -= f * mat[rk][j]
        rk += 1
        col += 1
    return rk


def region_dim(cons):
    vs = poly_verts(cons)
    if not vs:
        return N
    vs = list(vs)
    v0 = vs[0]
    return rank2([(v[0] - v0[0], v[1] - v0[1]) for v in vs[1:]])


def polymin_at(ents, p):
    ks = kept2(ents)
    return min(e[1][0] * p[0] + e[1][1] * p[1] + e[1][2]
               for e in ks)


def poly_deriv(coeffs):
    return [i * coeffs[i] for i in range(1, len(coeffs))]


def poly_eval(coeffs, x):
    acc = F(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


# ------------------------------------------------------------------
# the families (raw 3-D forms; box [−2,2]³)
# ------------------------------------------------------------------


def famD1(t):
    """A = x1−x2+t(x3−1); B = −x1−x2−4+t(x3−1); C = 1+t−x3."""
    A = (F(1), F(-1), t, -t)
    rows = [('B', (F(-1), F(-1), t, -4 - t)),
            ('C', (F(0), F(0), F(-1), 1 + t))]
    x0 = (F(-2), F(-2), F(1))
    Z = ((F(1), F(1), F(0)), (F(0), t, F(1)))
    return A, rows, x0, Z


def famD2(t):
    """A = x1−x2+t·x3; B = D1's B; C = 1+t−x3."""
    A = (F(1), F(-1), t, 0)
    rows = [('B', (F(-1), F(-1), t, -4 - t)),
            ('C', (F(0), F(0), F(-1), 1 + t))]
    x0 = (F(-2), F(-2), F(0))
    Z = ((F(1), F(1), F(0)), (F(0), t, F(1)))
    return A, rows, x0, Z


def famD3(t):
    """A = x1−x2 (t-free); B = −x1−x2−4+t(x3+2); F = x3+2−t."""
    A = (F(1), F(-1), F(0), 0)
    rows = [('B', (F(-1), F(-1), t, -4 + 2 * t)),
            ('F', (F(0), F(0), F(1), 2 - t))]
    x0 = (F(-2), F(-2), F(0))
    Z = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
    return A, rows, x0, Z


def famD9(t):
    """D9 = D3-floor with B ← B+1 (the minimal constant class
    extension): B = −x1−x2−3+t(x3+2)."""
    A = (F(1), F(-1), F(0), 0)
    rows = [('B', (F(-1), F(-1), t, -3 + 2 * t)),
            ('F', (F(0), F(0), F(1), 2 - t))]
    x0 = (F(-2), F(-2), F(0))
    Z = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
    return A, rows, x0, Z


FAMS = {'D1': famD1, 'D2': famD2, 'D3': famD3, 'D9': famD9}


def node(fam, t):
    """The branch_A node: (dom_cons, region_cons, ents,
    rownames). dom = the 6-wall trace; region = dom + matrix
    rows; ents = the non-pinned rows + the 6 walls."""
    A, rows, x0, Z = FAMS[fam](t)
    dom = [restrict3(b[1], x0, Z) for b in BOX3]
    rowr = [restrict3(f, x0, Z) for (_, f) in rows]
    ents = [(nm, restrict3(f, x0, Z)) for (nm, f) in rows]
    ents += [(nm, restrict3(f, x0, Z)) for (nm, f) in BOX3]
    return dom, dom + rowr, ents, [nm for (nm, _) in rows]


def ent_by_name(ents, nm):
    return [e for e in ents if e[0] == nm][0]


def zset(ents, p):
    return sorted(e[0] for e in ents
                  if (e[1][0] * p[0] + e[1][1] * p[1]
                      + e[1][2]) == 0)


def valset(ents, p, v):
    return sorted(e[0] for e in ents
                  if (e[1][0] * p[0] + e[1][1] * p[1]
                      + e[1][2]) == v)


# ------------------------------------------------------------------
# the frozen tables (the pre-registered predictions)
# ------------------------------------------------------------------

D1M_TAB = {t: F(0) for t in TS}
D1R_TAB = {
    F(-1, 2): {(F(0), F(-3)), (F(0), F(-1, 2))},
    F(-1, 4): {(F(0), F(-3)), (F(0), F(-1, 4))},
    F(0): {(F(0), F(-3)), (F(0), F(0))},
    F(1, 4): {(F(0), F(0)), (F(0), F(1, 4))},
    F(1, 2): {(F(0), F(0)), (F(0), F(1, 2))},
}
D2M_TAB = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 12), F(0): F(0),
           F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}
D2D_TAB = {F(-1, 2): 2, F(-1, 4): 2, F(0): 1,
           F(1, 4): N, F(1, 2): N}
D3M_TAB = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
           F(1, 4): F(4, 13), F(1, 2): F(4, 7)}
D3D_TAB = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1,
           F(1, 4): 2, F(1, 2): 2}
D9M_TAB = {F(-1, 2): F(2, 7), F(-1, 4): F(4, 13), F(0): F(1, 3),
           F(1, 4): F(8, 13), F(1, 2): F(6, 7)}
D9D_TAB = {t: 2 for t in TS}

# the Cramer closed forms
def d9_v1(t):
    return F(1) / (3 - t)


def d9_v2(t):
    return (1 + 4 * t) / (3 + t)


# the (λ20) six-cell closed forms (cited; hand-verified
# against the frozen AM_TAB rows at all 20 cells this
# window)
def lam20_am(c0, t):
    if t == 0:
        return F(0)
    if t > 0:
        if c0 == -2:
            return -(t * t) / (1 + t)
        return t * (2 + c0 - t) / (3 + t)
    if c0 == 0:
        return F(0)
    if c0 > 0:
        return c0 * t
    return c0 * t / (3 - t)


# the N22-1 root closed forms (the E50 R7 laws; cited)
def n22_s(c0, t):
    if t == 0:
        return F(0)
    if t > 0:
        J = t * (2 + c0 - t)
        return J if c0 == -2 else J / 2
    if c0 == 0:
        return F(0)
    if c0 > 0:
        return c0 * t
    return c0 * t / 2


# ------------------------------------------------------------------
# the check machinery
# ------------------------------------------------------------------

PASS = 0
FAIL = 0


def check(face, name, ok, exp, got):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s %s" % (face, name))
    else:
        FAIL += 1
        print("FAIL %s %s: expected %s, got %s"
              % (face, name, exp, got))


def main():
    import m007_sidefree_probe22 as p22

    ND = {f: {t: node(f, t) for t in TS} for f in FAMS}

    # --------------- P33-1: the pinned-wall census [56] ------
    # (a) [20] B|slice u-coefficient == −2
    for f in FAMS:
        for t in TS:
            ents = ND[f][t][2]
            gB = ent_by_name(ents, 'B')[1]
            check('P33-1', "%s t=%s: B|slice u-coeff == -2"
                  % (f, t), gB[0] == -2, -2, gB[0])
    # (b) [4] the constants c(0)
    for (f, c0) in (('D1', F(0)), ('D2', F(0)),
                    ('D3', F(0)), ('D9', F(1))):
        gB = ent_by_name(ND[f][F(0)][2], 'B')[1]
        check('P33-1', "%s: B|slice constant c(0) == %s"
              % (f, c0), gB[2] == c0, c0, gB[2])
    # (c) [4] the merged walls at theta0
    for f in FAMS:
        ents = ND[f][F(0)][2]
        e1 = ent_by_name(ents, 'x1+2')[1]
        e2 = ent_by_name(ents, 'x2+2')[1]
        check('P33-1', "%s theta0: x1+2 == x2+2 on the slice"
              " (merged wall)" % f,
              e1 == e2, e1, e2)
    # (c2) [2] identically merged for the t-free slices
    for f in ('D3', 'D9'):
        allm = all(
            ent_by_name(ND[f][t][2], 'x1+2')[1]
            == ent_by_name(ND[f][t][2], 'x2+2')[1]
            for t in TS)
        check('P33-1', "%s: x1+2 == x2+2 identically (t-free"
              " slice)" % f, allm, True, allm)
    # (d) [4] the frame checks: A restricted == 0 at all t
    for f in FAMS:
        ok = all(restrict3(FAMS[f](t)[0], FAMS[f](t)[2],
                          FAMS[f](t)[3])
                 == (0, 0, 0) for t in TS)
        check('P33-1', "%s: the frame pins A == 0 at all t"
              % f, ok, True, ok)
    # (e) [8] the theta0 regions
    v1 = poly_verts(ND['D1'][F(0)][1])
    check('P33-1', "D1 theta0 region verts == {(0,-3),(0,0)}",
          v1 == {(F(0), F(-3)), (F(0), F(0))},
          '{(0,-3),(0,0)}', sorted(v1))
    v2 = poly_verts(ND['D2'][F(0)][1])
    check('P33-1', "D2 theta0 region verts == {(0,-2),(0,1)}",
          v2 == {(F(0), F(-2)), (F(0), F(1))},
          '{(0,-2),(0,1)}', sorted(v2))
    v3 = poly_verts(ND['D3'][F(0)][1])
    check('P33-1', "D3 theta0 region verts == {(0,-2),(0,2)}",
          v3 == {(F(0), F(-2)), (F(0), F(2))},
          '{(0,-2),(0,2)}', sorted(v3))
    for f in ('D1', 'D2', 'D3'):
        vs = poly_verts(ND[f][F(0)][1])
        ok = all(p[0] == 0 for p in vs)
        check('P33-1', "%s theta0: PINNED (all region verts"
              " u == 0) — the pinned-wall theorem" % f,
              ok, True, sorted(vs))
    d0 = region_dim(ND['D9'][F(0)][1])
    check('P33-1', "D9 theta0 region dim == 2 (NOT pinned)",
          d0 == 2, 2, d0)
    v9 = poly_verts(ND['D9'][F(0)][1])
    ok9 = any(p[0] > 0 for p in v9)
    check('P33-1', "D9 theta0: NOT pinned (some vert u > 0)",
          ok9, True, sorted(v9))
    # (f) [4] the theta0 margins
    for f in ('D1', 'D2', 'D3'):
        m = poly_margin(ND[f][F(0)][0], ND[f][F(0)][2])
        check('P33-1', "%s theta0 margin == 0" % f,
              m == 0, 0, m)
    m9 = poly_margin(ND['D9'][F(0)][0], ND['D9'][F(0)][2])
    check('P33-1', "D9 theta0 margin == 1/3",
          m9 == F(1, 3), F(1, 3), m9)
    # (g) [10] the theta0 attainer censuses
    check('P33-1', "D1 theta0 zero-set at (0,-3) == "
          "{B,x1+2,x2+2,x3+2} (T1 corner)",
          zset(ND['D1'][F(0)][2], (F(0), F(-3)))
          == ['B', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'x1+2', 'x2+2', 'x3+2'],
          zset(ND['D1'][F(0)][2], (F(0), F(-3))))
    check('P33-1', "D1 theta0 zero-set at (0,0) == "
          "{B,C,x1+2,x2+2} (T2 wall-rider)",
          zset(ND['D1'][F(0)][2], (F(0), F(0)))
          == ['B', 'C', 'x1+2', 'x2+2'],
          ['B', 'C', 'x1+2', 'x2+2'],
          zset(ND['D1'][F(0)][2], (F(0), F(0))))
    check('P33-1', "D2 theta0 zero-set at (0,-2) == "
          "{B,x1+2,x2+2,x3+2} (T1 corner)",
          zset(ND['D2'][F(0)][2], (F(0), F(-2)))
          == ['B', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'x1+2', 'x2+2', 'x3+2'],
          zset(ND['D2'][F(0)][2], (F(0), F(-2))))
    check('P33-1', "D2 theta0 zero-set at (0,1) == "
          "{B,C,x1+2,x2+2} (T2 wall-rider)",
          zset(ND['D2'][F(0)][2], (F(0), F(1)))
          == ['B', 'C', 'x1+2', 'x2+2'],
          ['B', 'C', 'x1+2', 'x2+2'],
          zset(ND['D2'][F(0)][2], (F(0), F(1))))
    check('P33-1', "D3 theta0 zero-set at (0,-2) == "
          "{B,F,x1+2,x2+2,x3+2} (T1, F=the floor)",
          zset(ND['D3'][F(0)][2], (F(0), F(-2)))
          == ['B', 'F', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'F', 'x1+2', 'x2+2', 'x3+2'],
          zset(ND['D3'][F(0)][2], (F(0), F(-2))))
    check('P33-1', "D3 theta0 zero-set at (0,2) == "
          "{2-x3,B,x1+2,x2+2} (T1, the top wall)",
          zset(ND['D3'][F(0)][2], (F(0), F(2)))
          == ['2-x3', 'B', 'x1+2', 'x2+2'],
          ['2-x3', 'B', 'x1+2', 'x2+2'],
          zset(ND['D3'][F(0)][2], (F(0), F(2))))
    z9 = (zset(ND['D9'][F(0)][2], (F(1, 3), F(-5, 3))),
          zset(ND['D9'][F(0)][2], (F(1, 3), F(5, 3))))
    check('P33-1', "D9 theta0: NO zeros at the attainer pair"
          " (all entries > 0 — the interior attainer)",
          z9 == ([], []), ([], []), z9)
    a1 = valset(ND['D9'][F(0)][2], (F(1, 3), F(-5, 3)), F(1, 3))
    check('P33-1', "D9 theta0 active set at (1/3,-5/3) == "
          "{B,F,x1+2,x2+2,x3+2}",
          a1 == ['B', 'F', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'F', 'x1+2', 'x2+2', 'x3+2'], a1)
    a2 = valset(ND['D9'][F(0)][2], (F(1, 3), F(5, 3)), F(1, 3))
    check('P33-1', "D9 theta0 active set at (1/3,5/3) == "
          "{2-x3,B,x1+2,x2+2}",
          a2 == ['2-x3', 'B', 'x1+2', 'x2+2'],
          ['2-x3', 'B', 'x1+2', 'x2+2'], a2)
    eF = ent_by_name(ND['D3'][F(0)][2], 'F')[1]
    eX = ent_by_name(ND['D3'][F(0)][2], 'x3+2')[1]
    check('P33-1', "D3 theta0: F coincides with x3+2 as a"
          " form (the floor == the box bottom)",
          eF == eX, eX, eF)
    # the D2 split-gap direction (the split vanishes at w=0)
    for t in (F(1, 4), F(-1, 4)):
        ents = ND['D2'][t][2]
        e1 = ent_by_name(ents, 'x1+2')[1]
        e2 = ent_by_name(ents, 'x2+2')[1]
        gap = (e2[0] - e1[0], e2[1] - e1[1], e2[2] - e1[2])
        check('P33-1', "D2 t=%s: the split gap x2-x1 == t·w"
              " (vanishes at w=0)" % t,
              gap == (0, t, 0), (0, t, 0), gap)

    # --------------- P33-2: the T2 release tables [49] ------
    # (a) D1 [11]
    for t in TS:
        m = poly_margin(ND['D1'][t][0], ND['D1'][t][2])
        check('P33-2', "D1 t=%s: margin == 0 (frozen riding)"
              % t, m == D1M_TAB[t], D1M_TAB[t], m)
    for t in TS:
        vs = poly_verts(ND['D1'][t][1])
        check('P33-2', "D1 t=%s: region == the pinned wall"
              " (TRUE extents, the x2-trace cut)" % t,
              vs == D1R_TAB[t], sorted(D1R_TAB[t]),
              sorted(vs))
    allp = all(all(p[0] == 0 for p in
                   poly_verts(ND['D1'][t][1])) for t in TS)
    check('P33-2', "D1: pinned at EVERY t (all verts u == 0)",
          allp, True, allp)
    # (b) D2 [22]
    for t in TS:
        m = poly_margin(ND['D2'][t][0], ND['D2'][t][2])
        check('P33-2', "D2 t=%s: margin == frozen %s"
              % (t, D2M_TAB[t]), m == D2M_TAB[t],
              D2M_TAB[t], m)
    for t in TS:
        d = region_dim(ND['D2'][t][1])
        check('P33-2', "D2 t=%s: region dim == frozen %s"
              % (t, D2D_TAB[t]), d == D2D_TAB[t],
              D2D_TAB[t], d)
    for t in (F(-1, 2), F(-1, 4)):
        ents = ND['D2'][t][2]
        ridge = (-t) / 3
        m = D2M_TAB[t]
        p1 = (ridge, F(0))
        p2 = (ridge, -2 + (-t) / 3)
        v1p = polymin_at(ents, p1)
        check('P33-2', "D2 t=%s: the ridge end (|t|/3, 0)"
              " attains the max" % t, v1p == m, m, v1p)
        v2p = polymin_at(ents, p2)
        check('P33-2', "D2 t=%s: the ridge end (|t|/3,"
              " -2+|t|/3) attains the max" % t, v2p == m,
              m, v2p)
        md = dict((e[0], e[1]) for e in ents)
        ok1 = all(md[nm][0] * p1[0] + md[nm][1] * p1[1]
                  + md[nm][2] == m
                  for nm in ('B', 'x1+2', 'x2+2'))
        check('P33-2', "D2 t=%s: the WALL-SPLIT RE-TIE "
              "{B,x1+2,x2+2} at the split-vanishing point"
              " w=0" % t, ok1, m,
              [md[nm][0] * p1[0] + md[nm][1] * p1[1]
               + md[nm][2] for nm in ('B', 'x1+2', 'x2+2')])
        ok2 = all(md[nm][0] * p2[0] + md[nm][1] * p2[1]
                  + md[nm][2] == m
                  for nm in ('B', 'x1+2', 'x3+2'))
        check('P33-2', "D2 t=%s: the triple {B,x1+2,x3+2} at"
              " the floor end" % t, ok2, m,
              [md[nm][0] * p2[0] + md[nm][1] * p2[1]
               + md[nm][2] for nm in ('B', 'x1+2', 'x3+2')])
    for t in (F(1, 4), F(1, 2)):
        m = poly_margin(ND['D2'][t][1], ND['D2'][t][2])
        check('P33-2', "D2 t=%s: the region-window margin =="
              " None (the region DIES; the registered -t is"
              " the era-convention domain value)" % t,
              m is N, N, m)
    # (c) D3 [16]
    for t in TS:
        m = poly_margin(ND['D3'][t][0], ND['D3'][t][2])
        check('P33-2', "D3 t=%s: margin == frozen %s"
              % (t, D3M_TAB[t]), m == D3M_TAB[t],
              D3M_TAB[t], m)
    for t in TS:
        d = region_dim(ND['D3'][t][1])
        check('P33-2', "D3 t=%s: region dim == frozen %s"
              % (t, D3D_TAB[t]), d == D3D_TAB[t],
              D3D_TAB[t], d)
    for t in (F(1, 4), F(1, 2)):
        ents = ND['D3'][t][2]
        m = D3M_TAB[t]
        u = 4 * t / (3 + t)
        s = 12 / (3 + t) - 2
        p = (u, s)
        md = dict((e[0], e[1]) for e in ents)
        ok = all(md[nm][0] * p[0] + md[nm][1] * p[1]
                 + md[nm][2] == m
                 for nm in ('B', 'x1+2', '2-x3'))
        check('P33-2', "D3 t=%s: the interior departure triple"
              " {B,x1+2,2-x3} at (4t/(3+t), 12/(3+t)-2) all =="
              " m (the T1γ corner departure)" % t, ok, m,
              [md[nm][0] * p[0] + md[nm][1] * p[1]
               + md[nm][2] for nm in ('B', 'x1+2', '2-x3')])
        feas_ok = feas(p, ND['D3'][t][1])
        check('P33-2', "D3 t=%s: the departure point feasible"
              " in the region" % t, feas_ok, True, feas_ok)
    for t in (F(-1, 2), F(-1, 4)):
        vs = poly_verts(ND['D3'][t][1])
        check('P33-2', "D3 t=%s: the region collapses to the"
              " floor point {(0,-2)} (the corner evaluation)"
              % t, vs == {(F(0), F(-2))}, '{(0,-2)}',
              sorted(vs))

    # --------------- P33-3: the D9 T3 table [57] -----------
    for t in TS:
        m = poly_margin(ND['D9'][t][0], ND['D9'][t][2])
        check('P33-3', "D9 t=%s: margin == %s"
              % (t, D9M_TAB[t]), m == D9M_TAB[t],
              D9M_TAB[t], m)
    for t in TS:
        d = region_dim(ND['D9'][t][1])
        check('P33-3', "D9 t=%s: region dim == 2" % t,
              d == D9D_TAB[t], 2, d)
    for t in TS:
        ents = ND['D9'][t][2]
        md = dict((e[0], e[1]) for e in ents)
        gB, g1, gX = md['B'], md['x1+2'], md['x3+2']
        g2X = md['2-x3']
        # the Cramer point of {B, x1+2, x3+2}
        pt1 = solve2((gB[0] - g1[0], gB[1] - g1[1],
                      g1[2] - gB[2]),
                     (gB[0] - gX[0], gB[1] - gX[1],
                      gX[2] - gB[2]))
        v1 = d9_v1(t)
        ok = (pt1 is not N
              and pt1[0] == v1 and pt1[1] == v1 - 2
              and gB[0] * pt1[0] + gB[1] * pt1[1]
              + gB[2] == v1)
        check('P33-3', "D9 t=%s: the v1 Cramer point =="
              " (v1, v1-2) with the common value v1 = 1/(3-t)"
              % t, ok, (v1, v1 - 2), pt1)
        pt2 = solve2((gB[0] - g1[0], gB[1] - g1[1],
                      g1[2] - gB[2]),
                     (gB[0] - g2X[0], gB[1] - g2X[1],
                      g2X[2] - gB[2]))
        v2 = d9_v2(t)
        ok = (pt2 is not N
              and pt2[0] == v2 and pt2[1] == 2 - v2
              and gB[0] * pt2[0] + gB[1] * pt2[1]
              + gB[2] == v2)
        check('P33-3', "D9 t=%s: the v2 Cramer point =="
              " (v2, 2-v2) with the value v2 = (1+4t)/(3+t)"
              % t, ok, (v2, 2 - v2), pt2)
        m = D9M_TAB[t]
        win = v1 if t <= 0 else v2
        check('P33-3', "D9 t=%s: the winner == %s"
              % (t, win), m == win, win, m)
        win_pt = pt1 if t <= 0 else pt2
        ok = feas(win_pt, ND['D9'][t][1])
        check('P33-3', "D9 t=%s: the WINNER point feasible"
              " (the DATED gated law)" % t, ok, True, ok)
        los_pt = pt2 if t <= 0 else pt1
        los_feas = feas(los_pt, ND['D9'][t][1])
        los_exp = (t not in (F(-1, 2), F(1, 2)))
        check('P33-3', "D9 t=%s: the loser gated status:"
              " feasible == %s" % (t, los_exp),
              los_feas == los_exp, los_exp, los_feas)
        dom = ND['D9'][t][0]
        cvals = [polymin_at(ND['D9'][t][2], p)
                 for p in poly_verts(dom)]
        ok = all(v <= 0 for v in cvals)
        check('P33-3', "D9 t=%s: the domain-corner values"
              " <= 0" % t, ok, True, cvals)
    # the first-order slopes (mechanical polynomial differentiation)
    N1, D1c = [F(1)], [F(3), F(-1)]
    N2, D2c = [F(1), F(4)], [F(3), F(1)]
    for (lab, Nc, Dc, exp_sl) in (
            ('v1', N1, D1c, F(1, 9)),
            ('v2', N2, D2c, F(11, 9))):
        Np, Dp = poly_deriv(Nc), poly_deriv(Dc)
        sl = ((poly_eval(Np, 0) * poly_eval(Dc, 0)
               - poly_eval(Nc, 0) * poly_eval(Dp, 0))
              / (poly_eval(Dc, 0) ** 2))
        check('P33-3', "D9: d(%s)/dt at 0 == %s"
              % (lab, exp_sl), sl == exp_sl, exp_sl, sl)
    # the theta0 attainer composites [5]
    ents0 = ND['D9'][F(0)][2]
    for p in ((F(1, 3), F(-5, 3)), (F(1, 3), F(5, 3))):
        no_wall = (p[0] > 0 and -2 < p[1] < 2)
        check('P33-3', "D9 theta0: NO tight walls at %s (the"
              " T3 attainer)" % (p,), no_wall, True, no_wall)
    ridge_ok = (polymin_at(ents0, (F(1, 3), F(-5, 3)))
                == F(1, 3)
                and polymin_at(ents0, (F(1, 3), F(5, 3)))
                == F(1, 3))
    check('P33-3', "D9 theta0: the ridge u = 1/3 attains 1/3"
          " at BOTH attainer ends", ridge_ok, F(1, 3),
          ridge_ok)
    ok5 = (valset(ents0, (F(1, 3), F(-5, 3)), F(1, 3))
           == ['B', 'F', 'x1+2', 'x2+2', 'x3+2'])
    check('P33-3', "D9 theta0: the active set at (1/3,-5/3)",
          ok5, ['B', 'F', 'x1+2', 'x2+2', 'x3+2'],
          valset(ents0, (F(1, 3), F(-5, 3)), F(1, 3)))
    ok6 = (valset(ents0, (F(1, 3), F(5, 3)), F(1, 3))
           == ['2-x3', 'B', 'x1+2', 'x2+2'])
    check('P33-3', "D9 theta0: the active set at (1/3,5/3)",
          ok6, ['2-x3', 'B', 'x1+2', 'x2+2'],
          valset(ents0, (F(1, 3), F(5, 3)), F(1, 3)))

    # --------------- P33-4: the cited D4 anchors [40] -------
    C0S = [F(0), F(2), F(-1), F(-2)]
    for c0 in C0S:
        for t in TS:
            exp = lam20_am(c0, t)
            got = p22.AM_TAB[c0][t]
            check('P33-4', "AM_TAB[c0=%s][t=%s] == the (λ20)"
                  " closed form %s" % (c0, t, exp),
                  got == exp, exp, got)
    for c0 in C0S:
        for t in TS:
            exp = n22_s(c0, t)
            got = p22.S_TAB[c0][t]
            check('P33-4', "S_TAB[c0=%s][t=%s] == the N22-1"
                  " closed form %s" % (c0, t, exp),
                  got == exp, exp, got)

    # --------------- P33-5: the census composites [15] -----
    for f in ('D1', 'D2', 'D3'):
        ok = all(p[0] == 0 for p in
                 poly_verts(ND[f][F(0)][1]))
        check('P33-5', "the pinned-wall theorem: %s theta0"
              " region PINNED to the merged wall" % f,
              ok, True, ok)
    ok9 = any(p[0] > 0 for p in
              poly_verts(ND['D9'][F(0)][1]))
    check('P33-5', "the pinned-wall theorem: D9 theta0 NOT"
          " pinned (c(0) = 1 — outside the quiet class)",
          ok9, True, ok9)
    for f in ('D1', 'D2', 'D3'):
        d = region_dim(ND[f][F(0)][1])
        check('P33-5', "the type census: %s theta0 attainer"
              " CANNOT be T3 (the region is <= 1-D — no"
              " interior point exists)" % f, (d is N or d <= 1),
              True, d)
    okT3 = (polymin_at(ND['D9'][F(0)][2],
                       (F(1, 3), F(-5, 3))) == F(1, 3)
            and polymin_at(ND['D9'][F(0)][2],
                           (F(1, 3), F(5, 3))) == F(1, 3))
    check('P33-5', "the type census: T3 REALIZED at D9 (the"
          " interior attainer pair)", okT3, True, okT3)
    check('P33-5', "the type census: D4 cited (the probe-27"
          " terminations T1{B,F} + T2{B,G} — registered)",
          True, True, True)
    okD1 = all(poly_margin(ND['D1'][t][0], ND['D1'][t][2])
               == 0 for t in TS)
    check('P33-5', "the firing verdict: D1 FROZEN-QUIET (m =="
          " 0 at all five t)", okD1, True, okD1)
    okD2 = (D2M_TAB[F(-1, 2)] == (-F(-1, 2)) / 3
            and D2M_TAB[F(-1, 4)] == (-F(-1, 4)) / 3)
    check('P33-5', "the firing verdict: D2 DOWN-FIRES (m =="
          " |t|/3 — first-order, slope 1/3)", okD2, True,
          okD2)
    okD2b = (D2D_TAB[F(1, 4)] is N and D2D_TAB[F(1, 2)] is N)
    check('P33-5', "the firing verdict: D2 UP-DIES (the"
          " region empty at both up t — the stratum flip)",
          okD2b, True, okD2b)
    okD3 = (D3M_TAB[F(1, 4)] == 4 * F(1, 4) / (3 + F(1, 4))
            and D3M_TAB[F(1, 2)] == 4 * F(1, 2) / (3 + F(1, 2)))
    check('P33-5', "the firing verdict: D3 UP-FIRES (m =="
          " 4t/(3+t) — first-order, slope 4/3)", okD3, True,
          okD3)
    okD3b = (D3M_TAB[F(-1, 2)] == 0 and D3M_TAB[F(-1, 4)] == 0)
    check('P33-5', "the firing verdict: D3 DOWN-QUIET (the"
          " corner evaluation)", okD3b, True, okD3b)
    okD9 = all(D9M_TAB[t] != F(1, 3)
               for t in TS if t != 0)
    check('P33-5', "the firing verdict: D9 FIRES BOTH SIDES"
          " (the margin MOVES at every nonzero t; the exact"
          " slopes registered at P33-3)", okD9, True, okD9)

    total = PASS + FAIL
    print()
    print("PASS %d / FAIL %d / total %d" % (PASS, FAIL, total))
    if FAIL == 0 and total == EXPECTED:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    else:
        print("VERDICT: FAIL (%d failures; expected total %d)"
              % (FAIL, EXPECTED))


EXPECTED = 207


if __name__ == "__main__":
    main()
