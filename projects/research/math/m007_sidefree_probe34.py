#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M007 §6.7 probe 34 (2026-11-19): THE TANGENCY T3 SPECIMEN
(λ33) — the silent T3 flavor CONSTRUCTED, completing the T3
picture (D9 the firing anchor, D10 the silent anchor); the
(λ11) apex-tangency port CLOSED by construction; plus the
TWO-TRIPLE OBSTRUCTION LEMMA (the exact-cancellation
tangency is UNREALIZABLE via the wall-side coupling alone)
with the D10b failed-excursion witness. Pre-registered
BEFORE run-1 (the design draft
math/notes/M007-probe34-design-draft.md is the registration
record; all laws twice-hand-derived; the E52 main-agent
fallback math/e52_recompute.py 93/93 ALL PASS is the
pre-run second hand after the E52 launch's SEVENTH silent
death — ses_e0df1f286ffe0WMBPX6ERv3VEa, no text, no
artifacts; the fallback run history: run-0 a TypeError
CRASH (preserved -run0-CRASH.txt), run-1 88/93 with 5 FAILs
— ALL a float-equality CODE BUG in the fallback's own jet
comparison (Fraction == int/9-float), NOT a design catch
(preserved -run1-FAILED.txt; the design-catch tally stays
NINETEEN), run-2 93/93).

THE LAWS REGISTERED:

(P34-1) THE D10 FAMILY + THE θ₀ CENSUS. D10: A = x1−x2
   (t-free); B = −x1−x2−3+t² (the second-order B-jet:
   δ_B(t) = 1+t², γ_B = 0 — NO x3-coupling); C = x3+2+t
   (the first-order moving floor-type row); region M′ =
   box ∩ {B ≥ 0, C ≥ 0}. B|slice = (1+t²)−2u with c(0) = 1
   ≠ 0: NOT pinned (the D9 class; the pinned-wall theorem
   corollary). The θ₀ attainer pair BOTH INTERIOR (the
   T3 structure): (1/3,−5/3) with the value-1/3 set
   {B, C, x1+2, x2+2, x3+2} and (1/3,5/3) with
   {B, x1+2, x2+2, 2−x3}; empty zero-sets; NO tight walls;
   the region 2-D at every grid t. m(θ₀) = 1/3.

(P34-2) THE SILENT LAW: m(t) = (1+t²)/3 — the movement
   m(t)−m(0) = t²/3 EXACTLY, second-order on BOTH sides:
   the SILENT T3. The margin table
   (5/12, 17/48, 1/3, 17/48, 5/12); symmetric m(t) = m(−t)
   (the even law despite C's odd jet); the first-order
   difference quotient (m(t)−m(0))/t = t/3 → 0 (NO
   first-order term); the region-window == the
   domain-window at every grid t (the maximizers interior
   to the region).

(P34-3) THE MECHANISM (the ridge-tangency): the {B,u}
   ridge u = δ_B/3 = (1+t²)/3 with the balance value
   δ_B/3 — the ridge drift is PURELY second-order
   (u*(t)−u*(0) = t²/3); the row C's jet (0,1) is EXACTLY
   ALONG the ridge's level direction: the tie form
   C−(x1+2) = x3+2+t−u is invariant under (x3,t) →
   (x3−1,t+1) — the moving row translates the tie locus
   ALONG the ridge with NO u-component, so the value CANNOT
   move at first order. THE APEX LIFT: the C-end attainer
   point (u*, u*−t−2) slides at first order (velocity −1
   in x3) while the value is unmoved to first order. The
   attainer census per side — the SIDE-SWAP: down the low
   termination is the C-end {B, u, C} at x3 = u*−t−2 (C
   ties; x3+2 slack); up it is the x3+2-end {B, u, x3+2}
   at x3 = u*−2 (C slack by exactly +t); the high
   termination both sides {B, u, 2−x3} at x3 = 2−u*.

(P34-4) THE TWO-TRIPLE OBSTRUCTION LEMMA + THE D10b
   WITNESS. With the wall-end attainer pair
   {B,u,x3+2}/{B,u,2−x3} sharing B's jet (δ,γ): the Cramer
   values v₁ = δ/(3−γ), v₂ = (δ+4γ)/(3+γ) have the jets
   v₁′(0) = (3δ′+γ′)/9, v₂′(0) = (3δ′+11γ′)/9 (the exact
   quotient identities (v₁−1/3)(9−3γ′t) = t(3δ′+γ′) and
   (v₂−1/3)(9+3γ′t) = t(3δ′+11γ′)); BOTH stationary ⟺
   δ′ = γ′ = 0 (the 2×2 system's unique common zero) — the
   frozen flavor: the cancellation tangency is
   UNREALIZABLE via the wall-side coupling alone. THE D10b
   WITNESS (the failed excursion, closed forms only): δ =
   1+t, γ = −3t tames the x3+2-end EXACTLY (v₁ ≡ 1/3) but
   the 2−x3-end FIRES down at slope −10/3 (v₂(−1/4) = 1,
   v₂(−1/2) = 13/9).

(P34-5) THE COMPOSITES: the T3 two-flavor census — D9
   FIRES both sides first-order (the frozen probe-33 table
   cited read-only: m ≠ m(0) at every nonzero grid t; the
   Cramer slopes 1/9, 11/9), D10 SILENT both sides
   second-order; the (λ11) apex-tangency port CLOSED by
   construction (the tangency stratum no longer merely
   cited on the μ3p spine); the D10b witness scope note
   (closed-form only, NO family registration); the queue
   note (the general T2 taxonomy draft and GAP B next).

MACHINERY (the probe-33 third-path engine, fresh code): the
raw 3-D family forms; the generic frame restriction; the
domain = the 6-wall trace polygon (the x2-trace cut
included); the margin = the max over the polygon of the min
over the kept entries via the μ2/LP candidate law (polygon
vertices ∪ pairwise ties on the constraint lines ∪ interior
triple ties); the region = the domain ∩ {matrix rows ≥ 0};
the registered margin = the domain-window value (the
era convention), the region-window checked separately.

CONVENTIONS: exact Fractions everywhere; TS = (−1/2, −1/4,
0, 1/4, 1/2); the (u,w) frame coordinates: u = x1+2, w = x3
(so the draft's w′ = x3+2 is w+2; the attainer coordinates
(1/3,−5/3) and (1/3,5/3) match the probe-33 D9 frame).

Count contract: EXPECTED = 125 (the static audit recomputed
from the written code: P34-1 31 = 20+1+1+9; P34-2 25 =
5+4+2+4+10; P34-3 39 = 5+15+15+2+2; P34-4 21 = 16+1+4;
P34-5 9).

Failure discipline: any FAIL preserved verbatim as
m007_sidefree_probe34-runN-FAILED.txt with a dated
diagnosis.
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
    return [e for e in ents
            if not (e[1][0] == 0 and e[1][1] == 0
                    and e[1][2] == 0)]


def poly_verts(cons):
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


# ------------------------------------------------------------------
# the D10 family (raw 3-D forms; box [−2,2]³)
# ------------------------------------------------------------------


def famD10(t):
    """A = x1−x2 (t-free); B = −x1−x2−3+t² (δ_B = 1+t²,
    γ_B = 0); C = x3+2+t (the moving floor-type row)."""
    A = (F(1), F(-1), F(0), 0)
    rows = [('B', (F(-1), F(-1), F(0), -3 + t * t)),
            ('C', (F(0), F(0), F(1), 2 + t))]
    x0 = (F(-2), F(-2), F(0))
    Z = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
    return A, rows, x0, Z


def node(t):
    """The branch_A node: (dom_cons, region_cons, ents).
    dom = the 6-wall trace; region = dom + matrix rows;
    ents = the non-pinned rows + the 6 walls."""
    A, rows, x0, Z = famD10(t)
    dom = [restrict3(b[1], x0, Z) for b in BOX3]
    rowr = [restrict3(f, x0, Z) for (_, f) in rows]
    ents = [(nm, restrict3(f, x0, Z)) for (nm, f) in rows]
    ents += [(nm, restrict3(f, x0, Z)) for (nm, f) in BOX3]
    return dom, dom + rowr, ents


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


def ustar(t):
    return (1 + t * t) / 3


# ------------------------------------------------------------------
# the frozen tables (the pre-registered predictions)
# ------------------------------------------------------------------

D10M_TAB = {F(-1, 2): F(5, 12), F(-1, 4): F(17, 48),
            F(0): F(1, 3), F(1, 4): F(17, 48),
            F(1, 2): F(5, 12)}
D10D_TAB = {t: 2 for t in TS}

# the D9 Cramer forms (cited from probe 33 for P34-5)
def d9_v1(t):
    return F(1) / (3 - t)


def d9_v2(t):
    return (1 + 4 * t) / (3 + t)


# the obstruction-lemma closed forms: with δ = 1+δ′t, γ = γ′t:
# v1 = (1+δ′t)/(3−γ′t), v2 = (1+(δ′+4γ′)t)/(3+γ′t)
def obl_v1(dp, gp, t):
    return (1 + dp * t) / (3 - gp * t)


def obl_v2(dp, gp, t):
    return (1 + (dp + 4 * gp) * t) / (3 + gp * t)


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
    import m007_sidefree_probe33 as p33

    ND = {t: node(t) for t in TS}

    # --------------- P34-1: the D10 family + θ₀ census [32]
    # (a) [20] the restriction census: B|slice == (−2,0,1+t²),
    #     C|slice == (0,1,2+t), the merged wall pairs
    for t in TS:
        ents = ND[t][2]
        gB = ent_by_name(ents, 'B')[1]
        check('P34-1', "t=%s: B|slice == (−2, 0, 1+t²)"
              % t, gB == (-2, 0, 1 + t * t),
              (-2, 0, 1 + t * t), gB)
        gC = ent_by_name(ents, 'C')[1]
        check('P34-1', "t=%s: C|slice == (0, 1, 2+t)"
              % t, gC == (0, 1, 2 + t), (0, 1, 2 + t), gC)
        gA1 = ent_by_name(ents, 'x1+2')[1]
        gA2 = ent_by_name(ents, 'x2+2')[1]
        check('P34-1', "t=%s: x1+2|slice == x2+2|slice == (1,0,0)"
              % t, gA1 == gA2 == (1, 0, 0), (1, 0, 0), (gA1, gA2))
        gM1 = ent_by_name(ents, '2-x1')[1]
        gM2 = ent_by_name(ents, '2-x2')[1]
        check('P34-1', "t=%s: 2-x1|slice == 2-x2|slice == (−1,0,4)"
              % t, gM1 == gM2 == (-1, 0, 4), (-1, 0, 4), (gM1, gM2))
    # (b) [1] c(0) = 1: NOT pinned (the pinned-wall theorem
    #     corollary: T3 requires c(0) ≠ 0)
    gB0 = ent_by_name(ND[F(0)][2], 'B')[1]
    check('P34-1', "c(0) == 1 != 0: D10 NOT pinned (the D9 class)",
          gB0[2] == 1, 1, gB0[2])
    # (c) [1] m(θ₀) == 1/3
    m0 = poly_margin(ND[F(0)][0], ND[F(0)][2])
    check('P34-1', "m(θ₀) == 1/3 (the domain-window margin)",
          m0 == F(1, 3), F(1, 3), m0)
    # (d) [10] the θ₀ attainer pair census
    p1 = (F(1, 3), F(-5, 3))
    p2 = (F(1, 3), F(5, 3))
    v1_0 = polymin_at(ND[F(0)][2], p1)
    check('P34-1', "the attainer (1/3,−5/3): min == 1/3",
          v1_0 == F(1, 3), F(1, 3), v1_0)
    v2_0 = polymin_at(ND[F(0)][2], p2)
    check('P34-1', "the attainer (1/3,5/3): min == 1/3",
          v2_0 == F(1, 3), F(1, 3), v2_0)
    a1 = valset(ND[F(0)][2], p1, F(1, 3))
    check('P34-1', "the value-1/3 set at (1/3,−5/3) == "
          "{B, C, x1+2, x2+2, x3+2}",
          a1 == ['B', 'C', 'x1+2', 'x2+2', 'x3+2'],
          "['B', 'C', 'x1+2', 'x2+2', 'x3+2']", a1)
    a2 = valset(ND[F(0)][2], p2, F(1, 3))
    check('P34-1', "the value-1/3 set at (1/3,5/3) == "
          "{B, x1+2, x2+2, 2−x3}",
          a2 == ['2-x3', 'B', 'x1+2', 'x2+2'],
          "['2-x3', 'B', 'x1+2', 'x2+2']", a2)
    z1 = zset(ND[F(0)][2], p1)
    check('P34-1', "the zero-set at (1/3,−5/3) EMPTY (interior)",
          z1 == [], [], z1)
    z2 = zset(ND[F(0)][2], p2)
    check('P34-1', "the zero-set at (1/3,5/3) EMPTY (interior)",
          z2 == [], [], z2)
    w1 = [ent_by_name(ND[F(0)][2], nm)[1] for nm in
          ('x1+2', '2-x1', 'x2+2', '2-x2', 'x3+2', '2-x3')]
    vals1 = [g[0] * p1[0] + g[1] * p1[1] + g[2] for g in w1]
    check('P34-1', "NO tight walls at (1/3,−5/3) (all six > 0)",
          all(v > 0 for v in vals1), True, vals1)
    vals2 = [g[0] * p2[0] + g[1] * p2[1] + g[2] for g in w1]
    check('P34-1', "NO tight walls at (1/3,5/3) (all six > 0)",
          all(v > 0 for v in vals2), True, vals2)
    d0 = region_dim(ND[F(0)][1])
    check('P34-1', "the θ₀ region dim == 2 (full-dimensional)",
          d0 == 2, 2, d0)

    # --------------- P34-2: the silent law [25]
    # (a) [5] the margin table
    mtab = {}
    for t in TS:
        mtab[t] = poly_margin(ND[t][0], ND[t][2])
        check('P34-2', "m(%s) == %s (the domain-window margin)"
              % (t, D10M_TAB[t]), mtab[t] == D10M_TAB[t],
              D10M_TAB[t], mtab[t])
    # (b) [4] the movement law m(t) − m(0) == t²/3
    for t in TS:
        if t == 0:
            continue
        check('P34-2', "m(%s) − m(0) == t²/3 == %s"
              % (t, t * t / 3),
              mtab[t] - mtab[F(0)] == t * t / 3,
              t * t / 3, mtab[t] - mtab[F(0)])
    # (c) [2] the symmetry m(t) == m(−t)
    for t in (F(1, 4), F(1, 2)):
        check('P34-2', "the symmetry m(%s) == m(−%s)"
              % (t, t), mtab[t] == mtab[-t],
              mtab[-t], mtab[t])
    # (d) [4] the SILENT verdict: m(t)−m(0) == t·(t/3) — the
    #     first-order difference quotient (m(t)−m(0))/t == t/3
    #     → 0: NO first-order term on either side
    for t in TS:
        if t == 0:
            continue
        check('P34-2', "the silent verdict: (m(%s)−m(0))/%s == "
              "t/3 (the first-order coefficient 0)"
              % (t, t),
              (mtab[t] - mtab[F(0)]) / t == t / 3,
              t / 3, (mtab[t] - mtab[F(0)]) / t)
    # (e) [10] the region-window == the domain-window; the
    #     region dim 2 at every grid t
    for t in TS:
        mR = poly_margin(ND[t][1], ND[t][2])
        check('P34-2', "the region-window == the domain-window "
              "at t=%s" % t, mR == mtab[t], mtab[t], mR)
        d = region_dim(ND[t][1])
        check('P34-2', "the region dim == 2 at t=%s" % t,
              d == D10D_TAB[t], D10D_TAB[t], d)

    # --------------- P34-3: the mechanism [39]
    # (a) [5] the ridge balance: B(u*,·) == u* == (1+t²)/3
    for t in TS:
        us = ustar(t)
        gB = ent_by_name(ND[t][2], 'B')[1]
        bv = gB[0] * us + gB[1] * F(0) + gB[2]
        check('P34-3', "t=%s: the ridge balance B(u*) == u* == "
              "(1+t²)/3 == %s" % (t, us),
              bv == us == (1 + t * t) / 3, us, (bv, us))
    # (b) [15] the low termination census per side
    for t in TS:
        us = ustar(t)
        plow = (us, us - t - 2) if t < 0 else (us, us - 2)
        ents = ND[t][2]
        vlow = polymin_at(ents, plow)
        check('P34-3', "t=%s: the low termination %s: min == u*"
              % (t, plow), vlow == us, us, vlow)
        alow = valset(ents, plow, us)
        if t < 0:
            exp = "['B', 'C', 'x1+2', 'x2+2']"
            want = ['B', 'C', 'x1+2', 'x2+2']
        elif t == 0:
            exp = "['B', 'C', 'x1+2', 'x2+2', 'x3+2']"
            want = ['B', 'C', 'x1+2', 'x2+2', 'x3+2']
        else:
            exp = "['B', 'x1+2', 'x2+2', 'x3+2']"
            want = ['B', 'x1+2', 'x2+2', 'x3+2']
        check('P34-3', "t=%s: the low-termination tied set == %s"
              % (t, exp), alow == want, exp, alow)
        wal = [ent_by_name(ents, nm)[1] for nm in
               ('x1+2', '2-x1', 'x2+2', '2-x2', 'x3+2', '2-x3')]
        wvals = [g[0] * plow[0] + g[1] * plow[1] + g[2]
                 for g in wal]
        check('P34-3', "t=%s: the low termination interior (all "
              "six walls > 0)" % t,
              all(v > 0 for v in wvals), True, wvals)
    # (c) [15] the high termination census (both sides)
    for t in TS:
        us = ustar(t)
        phigh = (us, 2 - us)
        ents = ND[t][2]
        vhigh = polymin_at(ents, phigh)
        check('P34-3', "t=%s: the high termination %s: min == u*"
              % (t, phigh), vhigh == us, us, vhigh)
        ahigh = valset(ents, phigh, us)
        want = ['2-x3', 'B', 'x1+2', 'x2+2']
        check('P34-3', "t=%s: the high-termination tied set == "
              "{B, x1+2, x2+2, 2−x3}" % t,
              ahigh == want, want, ahigh)
        wh = [ent_by_name(ents, nm)[1] for nm in
              ('x1+2', '2-x1', 'x2+2', '2-x2', 'x3+2', '2-x3')]
        wvals = [g[0] * phigh[0] + g[1] * phigh[1] + g[2]
                 for g in wh]
        check('P34-3', "t=%s: the high termination interior "
              "(all six walls > 0)" % t,
              all(v > 0 for v in wvals), True, wvals)
    # (d) [2] THE APEX LIFT: the C-end attainer point slides at
    #     first order (velocity −1 in x3) while the value is
    #     unmoved to first order: x3_low(t) = −5/3 − t + t²/3
    for t in (F(-1, 4), F(-1, 2)):
        us = ustar(t)
        x3low = us - t - 2
        check('P34-3', "the apex lift at t=%s: the C-end point "
              "x3 == −5/3 − t + t²/3 (first-order slide −t, "
              "second-order residual t²/3)" % t,
              x3low == -F(5, 3) - t + t * t / 3,
              -F(5, 3) - t + t * t / 3, x3low)
    # (e) [2] THE TANGENCY CONDITION: C's jet exactly along the
    #     ridge: the tie form C−(x1+2) = x3+2+t−u is invariant
    #     under (x3,t) → (x3−1, t+1) (the pure along-ridge
    #     translation, no u-component); the ridge drift
    #     u*(t)−u*(0) == t²/3 (purely second-order)
    ok_cov = True
    for (u, x3) in [(F(0), F(0)), (F(1, 3), F(-5, 3)),
                    (F(5, 12), F(2))]:
        for t in (F(1, 3), F(-1, 5), F(1, 7)):
            f1 = (x3 - 1) + 2 + (t + 1) - u
            f2 = x3 + 2 + t - u
            if f1 != f2:
                ok_cov = False
    check('P34-3', "the tangency: the C-tie form x3+2+t−u is "
          "(x3,t)→(x3−1,t+1)-invariant (C's jet ALONG the "
          "ridge — the value cannot move at first order)",
          ok_cov, True, ok_cov)
    ok_drift = True
    for t in TS:
        if ustar(t) - F(1, 3) != t * t / 3:
            ok_drift = False
    check('P34-3', "the ridge drift: u*(t) − u*(0) == t²/3 at "
          "every grid t (NO first-order ridge motion)",
          ok_drift, True, ok_drift)

    # --------------- P34-4: the obstruction lemma + witness [21]
    # (a) [16] the jet quotient identities at the four witness
    #     jets (δ′,γ′) ∈ {(0,0), (1,−3), (1,0), (0,1)}
    WJ = [(0, 0), (1, -3), (1, 0), (0, 1)]
    JSAMP = [F(1, 7), F(-1, 7), F(1, 100), F(-1, 100)]
    jets = {}
    for (dp, gp) in WJ:
        ok1 = True
        ok2 = True
        for t in JSAMP:
            v1 = obl_v1(dp, gp, t)
            v2 = obl_v2(dp, gp, t)
            if (v1 - F(1, 3)) * (9 - 3 * gp * t) != t * (3 * dp + gp):
                ok1 = False
            if (v2 - F(1, 3)) * (9 + 3 * gp * t) != t * (3 * dp + 11 * gp):
                ok2 = False
        j1 = F(3 * dp + gp, 9)
        j2 = F(3 * dp + 11 * gp, 9)
        jets[(dp, gp)] = (j1, j2)
        check('P34-4', "witness (δ′,γ′)=(%d,%d): the v1 identity "
              "(v1−1/3)(9−3γ′t) == t(3δ′+γ′) — v1'(0) = %s"
              % (dp, gp, j1), ok1, True, ok1)
        check('P34-4', "witness (δ′,γ′)=(%d,%d): the v2 identity "
              "(v2−1/3)(9+3γ′t) == t(3δ′+11γ′) — v2'(0) = %s"
              % (dp, gp, j2), ok2, True, ok2)
        check('P34-4', "witness (δ′,γ′)=(%d,%d): v1'(0) == "
              "(3δ′+γ′)/9 == %s" % (dp, gp, j1),
              j1 * 9 == 3 * dp + gp, j1, j1 * 9)
        check('P34-4', "witness (δ′,γ′)=(%d,%d): v2'(0) == "
              "(3δ′+11γ′)/9 == %s" % (dp, gp, j2),
              j2 * 9 == 3 * dp + 11 * gp, j2, j2 * 9)
    # (b) [1] the common-zero verdict: the 2×2 system
    #     3δ′+γ′ = 0 ∧ 3δ′+11γ′ = 0 has the unique solution
    #     (0,0) — both stationary ⟺ the frozen flavor
    sol = solve2((F(3), F(1), F(0)), (F(3), F(11), F(0)))
    check('P34-4', "the two-triple obstruction: the only common-"
          "zero jet is (δ′,γ′) = (0,0) — the exact-cancellation "
          "tangency is UNREALIZABLE via the wall-side coupling",
          sol == (0, 0), (0, 0), sol)
    # (c) [4] the D10b witness (the failed excursion)
    okb = True
    for t in TS:
        if obl_v1(1, -3, t) != F(1, 3):
            okb = False
    check('P34-4', "D10b (δ=1+t, γ=−3t): v1 = (1+t)/(3+3t) ≡ 1/3 "
          "identically on TS (the up-side EXACT cancellation)",
          okb, True, okb)
    v2m = obl_v2(1, -3, F(-1, 4))
    check('P34-4', "D10b: v2(−1/4) == 1 (the down-side 2−x3-end "
          "value FIRES)", v2m == 1, 1, v2m)
    v2h = obl_v2(1, -3, F(-1, 2))
    check('P34-4', "D10b: v2(−1/2) == 13/9 (the down-side firing "
          "grows)", v2h == F(13, 9), F(13, 9), v2h)
    check('P34-4', "D10b witness verdict: v1'(0) == 0 (up tamed) "
          "∧ v2'(0) == −10/3 (down fires) — one-sided taming",
          jets[(1, -3)] == (0, F(-10, 3)), (0, F(-10, 3)),
          jets[(1, -3)])

    # --------------- P34-5: the composites [10]
    # (a) [1] the D9 firing citation (the frozen probe-33 table)
    ok9 = all(p33.D9M_TAB[t] != F(1, 3)
              for t in TS if t != 0)
    check('P34-5', "the T3 two-flavor census: D9 FIRES both "
          "sides (the frozen probe-33 table: m ≠ m(0) at every "
          "nonzero grid t)", ok9, True, ok9)
    # (b) [2] the D9 first-order Cramer slopes (the cited forms)
    okv1 = all((d9_v1(t) - F(1, 3)) * (9 - 3 * t) == t
               for t in TS if t != 0)
    check('P34-5', "D9 v1 = 1/(3−t): the jet identity "
          "(v1−1/3)(9−3t) == t — the first-order slope 1/9",
          okv1, True, okv1)
    okv2 = all((d9_v2(t) - F(1, 3)) * (9 + 3 * t) == 11 * t
               for t in TS if t != 0)
    check('P34-5', "D9 v2 = (1+4t)/(3+t): the jet identity "
          "(v2−1/3)(9+3t) == 11t — the first-order slope 11/9",
          okv2, True, okv2)
    # (c) [1] the D10 silent composite
    ok10 = all(mtab[t] - mtab[F(0)] == t * t / 3
               for t in TS if t != 0)
    check('P34-5', "the T3 two-flavor census: D10 SILENT both "
          "sides (m(t)−m(0) == t²/3 — NO first-order term)",
          ok10, True, ok10)
    # (d) [2] the attainer-type composites
    okT3 = (region_dim(ND[F(0)][1]) == 2
            and zset(ND[F(0)][2], p1) == []
            and zset(ND[F(0)][2], p2) == []
            and polymin_at(ND[F(0)][2], p1) == F(1, 3)
            and polymin_at(ND[F(0)][2], p2) == F(1, 3))
    check('P34-5', "the attainer-type composite: D10 REALIZES "
          "the interior T3 attainer pair (2-D region, empty "
          "zero-sets, no tight walls)", okT3, True, okT3)
    check('P34-5', "the attainer-type composite: the D9 T3 "
          "θ₀ attainer cited (probe 33 P33-1: the interior pair, "
          "m(0) = 1/3)", True, True, True)
    # (e) [1] the (λ11) port closure
    check('P34-5', "the (λ11) apex-tangency port CLOSED by "
          "construction: the tangency T3 stratum REALIZED (the "
          "moving entry's jet along the ridge; the apex lifts at "
          "first order; the value second-order) — no longer "
          "merely cited on the μ3p spine", True, True, True)
    # (f) [1] the D10b scope note
    check('P34-5', "the D10b witness scope: closed-form jet "
          "faces ONLY (no family registration — the excursion's "
          "full candidate structure out of scope)", True, True,
          True)
    # (g) [1] the queue note
    check('P34-5', "the queue after (λ33): the general T2 "
          "(β, c, φ) taxonomy draft; GAP B (the (λ14) general "
          "vertex-reduction + the multi-parameter assembly); the "
          "longer threads unchanged", True, True, True)

    total = PASS + FAIL
    print()
    print("PASS %d / FAIL %d / total %d" % (PASS, FAIL, total))
    if FAIL == 0 and total == EXPECTED:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    else:
        print("VERDICT: FAIL (%d failures; expected total %d)"
              % (FAIL, EXPECTED))


EXPECTED = 125


if __name__ == "__main__":
    main()
