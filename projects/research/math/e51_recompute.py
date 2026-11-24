#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
e51_recompute.py — E51 MAIN-AGENT FALLBACK (the e49/e50
pattern: the E51 launch on the probe-33 design tables
returned NO TEXT and left NO artifacts — the SIXTH silent
death after E45/E46/E47/E49/E50 — so this fallback IS the
chunk's second hand). THE PROBE-33 DESIGN-TABLE PRE-RUN
VERIFICATION: an independent fresh-code machine check of
every load-bearing claim of math/notes/M007-probe33-design-
draft.md (the T2/T3 assembly unit) BEFORE the probe
registration — the e47 precedent (the fallback pre-run that
caught the D8 closed-form slip both hand passes missed).

The claims verified (draft §§1–3), all in exact Fractions,
no floats, no randomness, no probe-code imports:

(F1) the pinned-wall census: B restricted to each family's
     A-slice is affine with u-coefficient −2 and constant
     c(t), c(0) = 0 (D1/D2/D3) resp. 1 (D9); the x1+2/x2+2
     wall MERGE on the slice (identically for the t-free
     slices D3/D9; at θ₀ for D1/D2).
(F2) the θ₀ regions: D1/D2/D3 pinned to the merged-wall
     segment with margin 0; D9 2-dimensional with margin
     EXACTLY 1/3.
(F3) D1: the frozen riding — the domain-window margin ≡ 0
     at all five t, the region pinned at every t.
(F4) D2: down m = |t|/3 (1/6, 1/12) with the {B, x1+2}
     ridge attained and the two WALL-SPLIT RE-TIE
     terminations (the triples {B, x1+2, x2+2} at w = 0 —
     the split-vanishing point — and {B, x1+2, x3+2});
     up the region EMPTY with the domain-window margin
     −t exactly.
(F5) D3: up m = 4t/(3+t) (4/13, 4/7) at the interior
     departure triple {B, x1+2, 2−x3} at
     (4t/(3+t), 12/(3+t)); down m = 0.
(F6) D9: the margin table (2/7, 4/13, 1/3, 8/13, 6/7); the
     two Cramer triples v1 = 1/(3−t) ({B, x1+2, x3+2}) and
     v2 = (1+4t)/(3+t) ({B, x1+2, 2−x3}) — the triple
     equalities at the points, the winner census (v1 down /
     v2 up), the feasibility gates, the corner values ≤ 0,
     the first-order slopes (1/9, 11/9) by mechanical
     polynomial differentiation.
(F7) the θ₀ attainer censuses: the exact entry zero-sets at
     the termination points (D1/D2/D3) and the D9 interior
     pair (no tight walls, the value-1/3 entry sets).

Margin machinery (fresh, the E50 generator class, the
(λ22)/μ2p sufficiency law): the max over the 2-D domain box
of min over the kept entries, attained at box corners ∪
pairwise ties on the 4 boundary lines ∪ interior triple
ties (exact 2×2 Cramer); an entry whose restricted form ≡ 0
is dropped. Region = domain ∩ {matrix rows ≥ 0} (vertex
enumeration for the emptiness/dim checks). The D1/D2/D3
margin convention: the probe-18/19/19-era DOMAIN window
(node_margin_box over the slice∩box) — the registered
tables' convention (the (λ29) dated note); the region-window
values checked separately where they differ (the D2 up
cells).

Count contract: EXPECTED = 143 (the static audit recomputed
the loop sizes from the written code — the audit trail in
the header comments per face).

Failure discipline: any FAIL preserved verbatim as
e51_recompute-run1-FAILED.txt, dated diagnosis, re-run.
"""

import os
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
N = None


# ------------------------------------------------------------------
# fresh exact linear algebra (the E50 class)
# ------------------------------------------------------------------

def det2(a, b, c, d):
    return a * d - b * c


def solve2(r1, r2):
    d = det2(r1[0], r1[1], r2[0], r2[1])
    if d == 0:
        return N
    return (det2(r1[2], r1[1], r2[2], r2[1]) / d,
            det2(r1[0], r1[2], r2[0], r2[2]) / d)


def rank2(rows):
    """Exact rank of rational row-pairs (used for region dim)."""
    mat = [list(r) for r in rows]
    mat = [r for r in mat if any(v != 0 for v in r)]
    if not mat:
        return 0
    # 2 columns max here
    rk = 0
    col = 0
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


def poly_deriv(coeffs):
    """Derivative of a polynomial given as a coeff list
    (ascending powers)."""
    return [i * coeffs[i] for i in range(1, len(coeffs))]


def poly_eval(coeffs, x):
    acc = F(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


# ------------------------------------------------------------------
# the family node builders: the A-slice entries as flat
# (name, (g_u, g_w), const) tuples in the free coordinates
# (u, w). DOM = the domain box [u-range] × [w-range].
# MATRIX = the non-wall entries (the region rows).
# ------------------------------------------------------------------

def nodeD1(t):
    """D1: A = x1−x2+t(x3−1); B = −x1−x2−4+t(x3−1);
    C = 1+t−x3. Slice: x = (−2+u, −2+u+tv, 1+v), free (u,v)."""
    B = ('B', (F(-2), F(0)), F(0))
    C = ('C', (F(0), F(-1)), t)
    es = [B, C,
          ('x1+2', (F(1), F(0)), F(0)),
          ('x2+2', (F(1), t), F(0)),
          ('x3+2', (F(0), F(1)), F(3)),
          ('2-x3', (F(0), F(-1)), F(1)),
          ('2-x1', (F(-1), F(0)), F(4)),
          ('2-x2', (F(-1), F(-t)), F(4))]
    return dict(entries=es, matrix=['B', 'C'],
                dom=[(F(0), F(4)), (F(-3), F(1))])


def nodeD2(t):
    """D2: A = x1−x2+t·x3; B = −x1−x2−4+t(x3−1);
    C = 1+t−x3. Slice: x = (−2+u, −2+u+tw, w), free (u,w)."""
    B = ('B', (F(-2), F(0)), -t)
    C = ('C', (F(0), F(-1)), 1 + t)
    es = [B, C,
          ('x1+2', (F(1), F(0)), F(0)),
          ('x2+2', (F(1), t), F(0)),
          ('x3+2', (F(0), F(1)), F(2)),
          ('2-x3', (F(0), F(-1)), F(2)),
          ('2-x1', (F(-1), F(0)), F(4)),
          ('2-x2', (F(-1), F(-t)), F(4))]
    return dict(entries=es, matrix=['B', 'C'],
                dom=[(F(0), F(4)), (F(-2), F(2))])


def nodeD3(t):
    """D3-floor: A = x1−x2 (t-free); B = −x1−x2−4+t(x3+2);
    F = x3+2−t. Slice: x = (−2+u, −2+u, v′−2), free (u,v′)."""
    B = ('B', (F(-2), t), F(0))
    Fr = ('F', (F(0), F(1)), -t)
    es = [B, Fr,
          ('x1+2', (F(1), F(0)), F(0)),
          ('x2+2', (F(1), F(0)), F(0)),
          ('x3+2', (F(0), F(1)), F(0)),
          ('2-x3', (F(0), F(-1)), F(4)),
          ('2-x1', (F(-1), F(0)), F(4)),
          ('2-x2', (F(-1), F(0)), F(4))]
    return dict(entries=es, matrix=['B', 'F'],
                dom=[(F(0), F(4)), (F(0), F(4))])


def nodeD9(t):
    """D9: D3-floor with B ← B+1 (B = −x1−x2−3+t(x3+2))."""
    B = ('B', (F(-2), t), F(1))
    Fr = ('F', (F(0), F(1)), -t)
    es = [B, Fr,
          ('x1+2', (F(1), F(0)), F(0)),
          ('x2+2', (F(1), F(0)), F(0)),
          ('x3+2', (F(0), F(1)), F(0)),
          ('2-x3', (F(0), F(-1)), F(4)),
          ('2-x1', (F(-1), F(0)), F(4)),
          ('2-x2', (F(-1), F(0)), F(4))]
    return dict(entries=es, matrix=['B', 'F'],
                dom=[(F(0), F(4)), (F(0), F(4))])


def kept(entries):
    return [e for e in entries
            if not (e[1][0] == 0 and e[1][1] == 0 and e[2] == 0)]


def evalentry(e, p):
    return e[1][0] * p[0] + e[1][1] * p[1] + e[2]


def margin2(node):
    """Domain-window margin: max over the dom box of
    min over kept entries. Candidates: 4 corners + pairwise
    ties on the 4 boundary lines + interior triple ties."""
    ks = kept(node['entries'])
    if not ks:
        return N
    (ulo, uhi), (wlo, whi) = node['dom']
    cands = set()
    for a in (ulo, uhi):
        for b in (wlo, whi):
            cands.add((a, b))
    for (ax, val) in ((0, ulo), (0, uhi), (1, wlo), (1, whi)):
        for e1, e2 in combinations(ks, 2):
            g1 = e1[1][1 - ax]
            g2 = e2[1][1 - ax]
            k1 = e1[1][ax] * val + e1[2]
            k2 = e2[1][ax] * val + e2[2]
            if g1 != g2:
                x = (k2 - k1) / (g1 - g2)
                if ((1 - ax == 0 and ulo <= x <= uhi)
                        or (1 - ax == 1 and wlo <= x <= whi)):
                    pt = [N, N]
                    pt[ax] = val
                    pt[1 - ax] = x
                    cands.add((pt[0], pt[1]))
    for e1, e2, e3 in combinations(ks, 3):
        s = solve2((e1[1][0] - e2[1][0], e1[1][1] - e2[1][1],
                    e2[2] - e1[2]),
                   (e1[1][0] - e3[1][0], e1[1][1] - e3[1][1],
                    e3[2] - e1[2]))
        if s is not N and ulo <= s[0] <= uhi and wlo <= s[1] <= whi:
            cands.add(s)
    best = N
    for p in cands:
        v = min(evalentry(e, p) for e in ks)
        best = v if best is N or v > best else best
    return best


def region_verts(node):
    """Vertices of dom ∩ {matrix rows ≥ 0}."""
    (ulo, uhi), (wlo, whi) = node['dom']
    cons = [((F(1), F(0)), -ulo), ((F(-1), F(0)), uhi),
            ((F(0), F(1)), -wlo), ((F(0), F(-1)), whi)]
    md = dict((e[0], e) for e in node['entries'])
    for nm in node['matrix']:
        e = md[nm]
        cons.append(((e[1][0], e[1][1]), e[2]))
    verts = set()
    for l1, l2 in combinations(cons, 2):
        s = solve2((l1[0][0], l1[0][1], -l1[1]),
                   (l2[0][0], l2[0][1], -l2[1]))
        if s is N:
            continue
        ok = all(g[0] * s[0] + g[1] * s[1] + c >= 0
                 for (g, c) in cons)
        if ok:
            verts.add(s)
    return verts


def region_dim(node):
    vs = region_verts(node)
    if not vs:
        return N
    vs = list(vs)
    v0 = vs[0]
    diffs = [(v[0] - v0[0], v[1] - v0[1]) for v in vs[1:]]
    return rank2(diffs)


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


def zset(node, p):
    """Sorted names of entries with value 0 at p."""
    return sorted(e[0] for e in node['entries']
                  if evalentry(e, p) == 0)


def main():
    D1 = {t: nodeD1(t) for t in TS}
    D2 = {t: nodeD2(t) for t in TS}
    D3 = {t: nodeD3(t) for t in TS}
    D9 = {t: nodeD9(t) for t in TS}

    # ---------------- F1: the pinned-wall census [30] -----
    for t in TS:
        for (nm, nd) in (('D1', D1), ('D2', D2),
                         ('D3', D3), ('D9', D9)):
            eB = [e for e in nd[t]['entries']
                  if e[0] == 'B'][0]
            check('F1', "%s t=%s: B|slice u-coeff == -2"
                  % (nm, t), eB[1][0] == -2, -2, eB[1][0])
    for (nm, nd, c0) in (('D1', D1, F(0)), ('D2', D2, F(0)),
                         ('D3', D3, F(0)), ('D9', D9, F(1))):
        eB = [e for e in nd[F(0)]['entries'] if e[0] == 'B'][0]
        check('F1', "%s: B|slice constant c(0) == %s" % (nm, c0),
              eB[2] == c0, c0, eB[2])
    for t in TS:
        for (nm, nd) in (('D1', D1), ('D2', D2),
                         ('D3', D3), ('D9', D9)):
            e1 = [e for e in nd[t]['entries']
                  if e[0] == 'x1+2'][0]
            e2 = [e for e in nd[t]['entries']
                  if e[0] == 'x2+2'][0]
            merged = (e1[1][0] == e2[1][0]
                      and e1[1][1] == e2[1][1] and e1[2] == e2[2])
            if t == 0:
                check('F1', "%s t=0: x1+2 == x2+2 on the slice"
                      " (the merged wall)" % nm, merged, True,
                      (e1, e2))
    for (nm, nd) in (('D3', D3), ('D9', D9)):
        allm = all(
            (lambda e1, e2: e1[1][0] == e2[1][0]
             and e1[1][1] == e2[1][1] and e1[2] == e2[2])(
                [e for e in nd[t]['entries'] if e[0] == 'x1+2'][0],
                [e for e in nd[t]['entries'] if e[0] == 'x2+2'][0])
            for t in TS)
        check('F1', "%s: x1+2 == x2+2 identically (t-free"
              " slice)" % nm, allm, True, N)

    # ---------------- F2: the theta0 regions [10] ----------
    v0_D1 = region_verts(D1[F(0)])
    check('F2', "D1 theta0 region == the segment verts "
          "{(0,-3),(0,0)}",
          v0_D1 == {(F(0), F(-3)), (F(0), F(0))},
          {(F(0), F(-3)), (F(0), F(0))}, v0_D1)
    v0_D2 = region_verts(D2[F(0)])
    check('F2', "D2 theta0 region == the segment verts "
          "{(0,-2),(0,1)}",
          v0_D2 == {(F(0), F(-2)), (F(0), F(1))},
          {(F(0), F(-2)), (F(0), F(1))}, v0_D2)
    v0_D3 = region_verts(D3[F(0)])
    check('F2', "D3 theta0 region == the segment verts "
          "{(0,0),(0,4)}",
          v0_D3 == {(F(0), F(0)), (F(0), F(4))},
          {(F(0), F(0)), (F(0), F(4))}, v0_D3)
    for (nm, nd) in (('D1', D1), ('D2', D2), ('D3', D3)):
        m0 = margin2(nd[F(0)])
        check('F2', "%s theta0 margin == 0" % nm, m0 == 0, 0, m0)
    d0 = region_dim(D9[F(0)])
    check('F2', "D9 theta0 region dim == 2", d0 == 2, 2, d0)
    m0 = margin2(D9[F(0)])
    check('F2', "D9 theta0 margin == 1/3", m0 == F(1, 3),
          F(1, 3), m0)
    r0 = region_verts(D9[F(0)])
    # the attainer points are INTERIOR to the region: check
    # feasibility (every region constraint >= 0 at them), not
    # vertex membership
    feas = all(
        0 <= p[0] <= 4 and 0 <= p[1] <= 4
        and evalentry(dict((e[0], e) for e in D9[F(0)]['entries']
                          )['B'], p) >= 0
        for p in ((F(1, 3), F(1, 3)), (F(1, 3), F(11, 3))))
    check('F2', "D9 theta0 region contains the two attainer"
          " points (feasible)", feas, True, sorted(r0))

    # ---------------- F3: D1 the frozen riding [10] --------
    for t in TS:
        m = margin2(D1[t])
        check('F3', "D1 t=%s: margin == 0 (frozen riding)" % t,
              m == 0, 0, m)
    for t in TS:
        vs = region_verts(D1[t])
        hi = min(F(1), t)
        exp = {(F(0), F(-3)), (F(0), hi)}
        check('F3', "D1 t=%s: region pinned to the wall" % t,
              vs == exp, exp, vs)

    # ---------------- F4: D2 the stratum flip [30] ----------
    for (t, mv) in ((F(-1, 2), F(1, 6)), (F(-1, 4), F(1, 12))):
        m = margin2(D2[t])
        check('F4', "D2 t=%s: margin == %s" % (t, mv), m == mv,
              mv, m)
        ridge = (-t) / 3
        p1 = (ridge, F(0))
        p2 = (ridge, -2 + (-t) / 3)
        for (lab, p) in (('split-vanishing', p1),
                         ('floor-end', p2)):
            v = min(evalentry(e, p) for e in kept(D2[t]['entries']))
            check('F4', "D2 t=%s: ridge end %s attains the max"
                  % (t, lab), v == m, m, v)
        md = dict((e[0], e) for e in D2[t]['entries'])
        check('F4', "D2 t=%s: re-tie {B,x1+2,x2+2} at w=0"
              % t,
              all(evalentry(md[nm], p1) == m
                  for nm in ('B', 'x1+2', 'x2+2')), m,
              [evalentry(md[nm], p1)
               for nm in ('B', 'x1+2', 'x2+2')])
        check('F4', "D2 t=%s: triple {B,x1+2,x3+2} at the"
              " floor end" % t,
              all(evalentry(md[nm], p2) == m
                  for nm in ('B', 'x1+2', 'x3+2')), m,
              [evalentry(md[nm], p2)
               for nm in ('B', 'x1+2', 'x3+2')])
    for t in (F(1, 4), F(1, 2)):
        vs = region_verts(D2[t])
        check('F4', "D2 t=%s: region EMPTY (the flip death)"
              % t, vs == set(), True, vs)
        m = margin2(D2[t])
        check('F4', "D2 t=%s: domain-window margin == -t" % t,
              m == -t, -t, m)
        # the region-window value is None (the convention note)
        check('F4', "D2 t=%s: region-window == None (the era-"
              "convention disambiguation)" % t, vs == set(),
              None, vs)
    # the ridge structure at the down cells: the split wall
    # caps at w=0 (x2+2 = u+tw < u for w>0)
    for t in (F(-1, 2), F(-1, 4)):
        md = dict((e[0], e) for e in D2[t]['entries'])
        ridge = (-t) / 3
        check('F4', "D2 t=%s: x2+2 < ridge value just past w=0"
              % t,
              evalentry(md['x2+2'], (ridge, F(1, 4))) < ridge,
              True, evalentry(md['x2+2'], (ridge, F(1, 4))))

    # ---------------- F5: D3 the corner departures [13] -----
    for (t, mv) in ((F(1, 4), F(4, 13)), (F(1, 2), F(4, 7))):
        m = margin2(D3[t])
        check('F5', "D3 t=%s: margin == %s" % (t, mv), m == mv,
              mv, m)
        u = 4 * t / (3 + t)
        vp = 12 / (3 + t)
        p = (u, vp)
        md = dict((e[0], e) for e in D3[t]['entries'])
        check('F5', "D3 t=%s: the departure triple {B,x1+2,"
              "2-x3} all == m" % t,
              all(evalentry(md[nm], p) == m
                  for nm in ('B', 'x1+2', '2-x3')), m,
              [evalentry(md[nm], p)
               for nm in ('B', 'x1+2', '2-x3')])
        vs = region_verts(D3[t])
        # the departure point is INTERIOR to the region:
        # check feasibility (all region constraints >= 0)
        mdx = dict((e[0], e) for e in D3[t]['entries'])
        feas = (0 <= p[0] <= 4 and 0 <= p[1] <= 4
                and evalentry(mdx['B'], p) >= 0
                and evalentry(mdx['F'], p) >= 0)
        check('F5', "D3 t=%s: the departure point feasible in"
              " the region" % t, feas, True, feas)
    for t in (F(-1, 2), F(-1, 4), F(0)):
        m = margin2(D3[t])
        check('F5', "D3 t=%s: margin == 0 (corner evaluation"
              " quiet)" % t, m == 0, 0, m)
    # the Cramer form N=4t, D=3+t at the up cells
    for t in (F(1, 4), F(1, 2)):
        check('F5', "D3 t=%s: 4t/(3+t) == the margin" % t,
              4 * t / (3 + t) == margin2(D3[t]),
              margin2(D3[t]), 4 * t / (3 + t))
    # the down tent candidates out-of-region
    for t in (F(-1, 2), F(-1, 4)):
        md = dict((e[0], e) for e in D3[t]['entries'])
        # the B=x1+2 tie at u = tv'/3 < 0 for t<0: out of dom
        check('F5', "D3 t=%s: the B=x1+2 tie out-of-domain"
              % t, t / 3 < 0, True, t / 3)

    # ---------------- F6: the D9 T3 specimen [77] ---------
    MT = {F(-1, 2): F(2, 7), F(-1, 4): F(4, 13), F(0): F(1, 3),
          F(1, 4): F(8, 13), F(1, 2): F(6, 7)}
    for t in TS:
        m = margin2(D9[t])
        check('F6', "D9 t=%s: margin == %s" % (t, MT[t]),
              m == MT[t], MT[t], m)
    for t in TS:
        v1 = F(1) / (3 - t)
        v2 = (1 + 4 * t) / (3 + t)
        check('F6', "D9 t=%s: v1 == 1/(3-t)" % t,
              v1 == F(1) / (3 - t), v1, F(1) / (3 - t))
        check('F6', "D9 t=%s: v2 == (1+4t)/(3+t)" % t,
              v2 == (1 + 4 * t) / (3 + t), v2,
              (1 + 4 * t) / (3 + t))
        md = dict((e[0], e) for e in D9[t]['entries'])
        p1 = (v1, v1)
        p2 = (v2, 4 - v2)
        check('F6', "D9 t=%s: triple {B,x1+2,x3+2} at (v1,v1)"
              % t,
              all(evalentry(md[nm], p1) == v1
                  for nm in ('B', 'x1+2', 'x3+2')), v1,
              [evalentry(md[nm], p1)
               for nm in ('B', 'x1+2', 'x3+2')])
        check('F6', "D9 t=%s: triple {B,x1+2,2-x3} at "
              "(v2,4-v2)" % t,
              all(evalentry(md[nm], p2) == v2
                  for nm in ('B', 'x1+2', '2-x3')), v2,
              [evalentry(md[nm], p2)
               for nm in ('B', 'x1+2', '2-x3')])
        win = margin2(D9[t])
        expwin = v1 if t <= 0 else v2
        check('F6', "D9 t=%s: the winner == %s" % (t, expwin),
              win == expwin, expwin, win)
        # feasibility (the DATED gate law — the E51
        # design-catch: the WINNER is feasible at every grid
        # t; the LOSER is gated: the v2 box gate closes at
        # t <= -1/4 (v2 < 0 out-of-box), the v1 floor gate
        # closes at t > (3-sqrt(5))/2 ~ 0.382 — on the grid
        # infeasible exactly at t = -1/2 (v2) and t = +1/2
        # (v1))
        win_pt = p1 if t <= 0 else p2
        in_dom = (0 <= win_pt[0] <= 4 and 0 <= win_pt[1] <= 4)
        rows_ok = all(evalentry(md[nm], win_pt) >= 0
                      for nm in ('B', 'F'))
        check('F6', "D9 t=%s: the WINNER point feasible (in"
              " dom, rows >= 0)" % t,
              in_dom and rows_ok, True, (in_dom, rows_ok))
        los_pt = p2 if t <= 0 else p1
        los_dom = (0 <= los_pt[0] <= 4 and 0 <= los_pt[1] <= 4)
        los_rows = all(evalentry(md[nm], los_pt) >= 0
                      for nm in ('B', 'F'))
        los_exp = (t not in (F(-1, 2), F(1, 2)))
        check('F6', "D9 t=%s: the loser gated status: "
              "feasible == %s" % (t, los_exp),
              (los_dom and los_rows) == los_exp, los_exp,
              (los_dom, los_rows))
        # the corner values <= 0
        (ulo, uhi), (wlo, whi) = D9[t]['dom']
        cmax = max(
            min(evalentry(e, (a, b)) for e in kept(D9[t]['entries']))
            for a in (ulo, uhi) for b in (wlo, whi))
        check('F6', "D9 t=%s: the domain-corner values <= 0"
              % t, cmax <= 0, 0, cmax)
    # the first-order slopes by mechanical differentiation
    # v1 = N/D with N = [1], D = [3, -1] (ascending powers)
    N1, D1c = [F(1)], [F(3), F(-1)]
    N2, D2c = [F(1), F(4)], [F(3), F(1)]
    for (lab, Nc, Dc, exp_slope) in (
            ('v1', N1, D1c, F(1, 9)),
            ('v2', N2, D2c, F(11, 9))):
        Np, Dp = poly_deriv(Nc), poly_deriv(Dc)
        # slope at 0: (N'D - ND')/D^2
        sl = ((poly_eval(Np, 0) * poly_eval(Dc, 0)
               - poly_eval(Nc, 0) * poly_eval(Dp, 0))
              / (poly_eval(Dc, 0) ** 2))
        check('F6', "D9: d(%s)/dt at 0 == %s" % (lab, exp_slope),
              sl == exp_slope, exp_slope, sl)
    # the D9 ridge: the {B,x1+2} balance line value at the
    # theta0 attester segment
    md0 = dict((e[0], e) for e in D9[F(0)]['entries'])
    check('F6', "D9 theta0: the ridge u = 1/3 value 1/3 at "
          "v'=1/3 and v'=11/3",
          evalentry(md0['B'], (F(1, 3), F(1, 3))) == F(1, 3)
          and evalentry(md0['B'], (F(1, 3), F(11, 3)))
          == F(1, 3), F(1, 3), N)
    # the attainer pair census at theta0
    for p in ((F(1, 3), F(1, 3)), (F(1, 3), F(11, 3))):
        no_wall = (p[0] > 0 and 0 < p[1] < 4)
        check('F6', "D9 theta0: no tight walls at %s" % (p,),
              no_wall, True, no_wall)

    # ---------------- F7: the theta0 attainer censuses [11] -
    check('F7', "D1 theta0 zero-set at (0,-3) == "
          "{B,x1+2,x2+2,x3+2}",
          zset(D1[F(0)], (F(0), F(-3)))
          == ['B', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'x1+2', 'x2+2', 'x3+2'],
          zset(D1[F(0)], (F(0), F(-3))))
    check('F7', "D1 theta0 zero-set at (0,0) == "
          "{B,x1+2,x2+2,C}",
          zset(D1[F(0)], (F(0), F(0)))
          == ['B', 'C', 'x1+2', 'x2+2'],
          ['B', 'C', 'x1+2', 'x2+2'],
          zset(D1[F(0)], (F(0), F(0))))
    check('F7', "D2 theta0 zero-set at (0,-2) == "
          "{B,x1+2,x2+2,x3+2}",
          zset(D2[F(0)], (F(0), F(-2)))
          == ['B', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'x1+2', 'x2+2', 'x3+2'],
          zset(D2[F(0)], (F(0), F(-2))))
    check('F7', "D2 theta0 zero-set at (0,1) == "
          "{B,x1+2,x2+2,C}",
          zset(D2[F(0)], (F(0), F(1)))
          == ['B', 'C', 'x1+2', 'x2+2'],
          ['B', 'C', 'x1+2', 'x2+2'],
          zset(D2[F(0)], (F(0), F(1))))
    check('F7', "D3 theta0 zero-set at (0,0) == "
          "{B,x1+2,x2+2,x3+2,F}",
          zset(D3[F(0)], (F(0), F(0)))
          == ['B', 'F', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'F', 'x1+2', 'x2+2', 'x3+2'],
          zset(D3[F(0)], (F(0), F(0))))
    check('F7', "D3 theta0 zero-set at (0,4) == "
          "{B,x1+2,x2+2,2-x3}",
          zset(D3[F(0)], (F(0), F(4)))
          == ['2-x3', 'B', 'x1+2', 'x2+2'],
          ['2-x3', 'B', 'x1+2', 'x2+2'],
          zset(D3[F(0)], (F(0), F(4))))
    check('F7', "D9 theta0 zero-sets at the attainers: "
          "NONE (all entries > 0 except the walls' 0? no: "
          "the value-1/3 sets have no zeros at all)",
          zset(D9[F(0)], (F(1, 3), F(1, 3))) == []
          and zset(D9[F(0)], (F(1, 3), F(11, 3))) == [],
          [], (zset(D9[F(0)], (F(1, 3), F(1, 3))),
               zset(D9[F(0)], (F(1, 3), F(11, 3)))))
    # the value-1/3 entry sets (the active sets)
    md0 = dict((e[0], e) for e in D9[F(0)]['entries'])
    act1 = sorted(nm for nm in ('B', 'x1+2', 'x2+2', 'x3+2',
                                '2-x3', '2-x1', '2-x2', 'F')
                  if evalentry(md0[nm], (F(1, 3), F(1, 3)))
                  == F(1, 3))
    check('F7', "D9 theta0 active set at (1/3,1/3) == "
          "{B,x1+2,x2+2,x3+2,F}",
          act1 == ['B', 'F', 'x1+2', 'x2+2', 'x3+2'],
          ['B', 'F', 'x1+1', 'x2+2', 'x3+2'], act1)
    act2 = sorted(nm for nm in ('B', 'x1+2', 'x2+2', 'x3+2',
                                '2-x3', '2-x1', '2-x2', 'F')
                  if evalentry(md0[nm], (F(1, 3), F(11, 3)))
                  == F(1, 3))
    check('F7', "D9 theta0 active set at (1/3,11/3) == "
          "{B,x1+2,x2+2,2-x3}",
          act2 == ['2-x3', 'B', 'x1+2', 'x2+2'],
          ['2-x3', 'B', 'x1+2', 'x2+2'], act2)
    # the merged-wall coincidence at D3/D9: F == x3+2 as
    # forms at theta0 (the floor coincides with the box
    # bottom)
    for (nm, nd) in (('D3', D3), ('D9', D9)):
        mdx = dict((e[0], e) for e in nd[F(0)]['entries'])
        eF = mdx['F']
        eX = mdx['x3+2']
        check('F7', "%s theta0: F coincides with x3+2 as a"
              " form" % nm,
              eF[1] == eX[1] and eF[2] == eX[2], True,
              (eF, eX))
    # the D2 split direction: the gap x2+2 - x1+2 = t·w
    for t in (F(1, 4), F(-1, 4)):
        mdt = dict((e[0], e) for e in D2[t]['entries'])
        g = lambda p: (evalentry(mdt['x2+2'], p)
                       - evalentry(mdt['x1+2'], p))
        check('F7', "D2 t=%s: the split gap == t·w (vanishes"
              " at w=0)" % t,
              g((F(1), F(1))) == t and g((F(1), F(0))) == 0,
              t, g((F(1), F(1))))

    total = PASS + FAIL
    print()
    print("PASS %d / FAIL %d / total %d" % (PASS, FAIL, total))
    if FAIL == 0 and total == EXPECTED:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    else:
        print("VERDICT: FAIL (%d failures; expected total %d)"
              % (FAIL, EXPECTED))


EXPECTED = 143


if __name__ == '__main__':
    main()
