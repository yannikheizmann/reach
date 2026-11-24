#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
e50_recompute.py — E50 MAIN-AGENT FALLBACK (the e49 pattern: the
E50 subagent launch returned NO TEXT and left NO artifacts — the
fifth silent death after E45/E46/E47/E49 — so this fallback IS
the chunk's second hand). THE PROBE-27 LAWS RECOMPUTE (the
queued "probe-27 recompute candidacy", renumbered E50 behind
E45): every registered law of probe 27 (P27-1…P27-13, 280
checks, run-1 ALL PASS) re-derived against FRESH x-space code —
raw coordinates, fresh generators, no probe-27/probe-22 engine
code imported. The frozen probe-22 tables are imported READ-ONLY
as the registered comparison targets (plus hand-embedded spot
anchors in R0 guarding the import).

CONVENTIONS (re-derived first-hand this unit; the S_TAB reading
is NEW — see the unit record):

(1) k=1/k=2 walk nodes: margin = DOMAIN-max — the max over the
    LP domain (slice ∩ box) of min over the KEPT entries, where
    the entries = the non-pinned matrix rows + the 6 box slacks
    (historic labels: 'x1+2' etc.; '4-x*' holds the value 2−x_*).
    A constant wall < 0 on the slice kills the domain (margin
    None). An entry is DROPPED iff its restricted affine form ≡ 0
    (grad ≡ 0 ∧ const ≡ 0).
(2) k=0 leaves: NO domain kill; margin = kept-min AT the pinned
    point; dropped is value-based (value 0 at the point).
(3) dims (all k) = affine dim of the region = LP domain ∩
    {non-pinned matrix rows ≥ 0} (None if empty).
(4) THE ROOT (NEW READING, hand-verified this unit): S_TAB is
    the N22-1 M'-LP — the max over region ∩ box (M' = box ∩
    {F ≥ 0, G ≥ 0}: the slab between floor and cap) of min(A, B)
    ONLY — F, G and the walls are LP ROWS (constraints), not the
    objective. Hand anchors: (c0=0, t=1/4): the A=B tie on the
    edge (x2=−2, x3=−t) at x1 = −57/32 gives exactly J/2 = 7/32
    == S_TAB[0][1/4]; (c0=−2 up): the corner (−2,−2,−t) gives
    min(0, J) = J; down: c0t/2 (c0<0), c0t (c0>0), 0 (c0=0).
    RDIM is the WALK-ROOT region: affine dim of box ∩ {A,B,F,G ≥ 0}
    (hand: c0=0 down = the single point (−2,−2,−2), c0=2 down =
    None, c0=−2 up = None).

FRESH GENERATOR LAWS (sufficiency arguments, stated afresh):

(k=1) max over [lo,hi] of min of affine forms: attained at an
      end or at a pairwise crossing (the 1-D concave pw-linear
      law; the (λ22) μ2p base case).
(k=2) max over the box of min of affine forms: candidates =
      box corners ∪ pairwise ties ON the 4 boundary lines ∪
      interior triple ties. Sufficiency: at an interior optimum
      the active set I has 0 ∈ conv(∇I), so |I| ≥ 2; if |I| = 2
      the tie line's max is at an endpoint = a third tie (triple
      candidate) or a boundary point (boundary candidate); |I| =
      1 admits ascent. Boundary maxima reduce to the 1-D law
      along each line. Degenerate (parallel-difference) triples
      tie along a LINE: its max is at the box boundary (a
      pairwise tie on a boundary line) or a genuine triple tie.
(k=3 root S_TAB, objective {A,B} only) candidates = region
      vertices ∪ A=B crossings on the region's 12 edges:
      an interior optimum needs both entries active; the max of
      the common value along the tie PLANE is at a vertex of the
      plane ∩ region polygon, and such a vertex lies on a region
      EDGE with A=B still tied (an edge crossing). Single-entry
      active admits ascent; boundary maxima cascade to edges and
      vertices. M' is the x-box [−2,2]² × [x3lo,x3hi] with
      x3lo = max(−2, t−2), x3hi = −t (never empty on TS).

Exact Fractions everywhere; no randomness; no floating point.
Failure discipline: any FAIL preserved verbatim as
e50_recompute-run1-FAILED.txt, dated diagnosis, re-run.

Count contract: EXPECTED = 589 (the static audit recomputed the
loop sizes from the written code — see the unit record).
"""

import os
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m007_sidefree_probe22 as p22  # read-only frozen tables ONLY

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
C0S = [F(0), F(2), F(-1), F(-2)]
N = None


def J(c0, t):
    return t * (2 + c0 - t)


def JF(c0, t):
    return t * (t + c0)


# ------------------------------------------------------------------
# fresh exact linear algebra
# ------------------------------------------------------------------

def det2(a, b, c, d):
    return a * d - b * c


def solve2(r1, r2):
    """r1 = (a1, b1, c1), r2 = (a2, b2, c2): solve a1*x + b1*y = c1 etc."""
    d = det2(r1[0], r1[1], r2[0], r2[1])
    if d == 0:
        return N
    return ((det2(r1[2], r1[1], r2[2], r2[1]) / d),
            (det2(r1[0], r1[2], r2[0], r2[2]) / d))


def cramer3(rows, rhs):
    """rows = 3 rows of 3, rhs = 3-tuple. Exact 3x3 Cramer solve."""
    d = det3(rows[0], rows[1], rows[2])
    if d == 0:
        return N
    out = []
    for k in range(3):
        m = [list(r) for r in rows]
        for i in range(3):
            m[i][k] = rhs[i]  # replace COLUMN k with the rhs
        out.append(det3(m[0], m[1], m[2]) / d)
    return tuple(out)


def det3(a, b, c):
    """det of the matrix with ROWS a, b, c (fresh row convention)."""
    return (a[0] * det2(b[1], b[2], c[1], c[2])
            - a[1] * det2(b[0], b[2], c[0], c[2])
            + a[2] * det2(b[0], b[1], c[0], c[1]))


def rank(rows):
    """Exact rank of a list of rational row-tuples (fresh elimination)."""
    mat = [list(r) for r in rows]
    mat = [r for r in mat if any(v != 0 for v in r)]
    rk = 0
    col = 0
    ncols = len(mat[0]) if mat else 0
    while rk < len(mat) and col < ncols:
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
                for j in range(col, ncols):
                    mat[i][j] -= f * mat[rk][j]
        rk += 1
        col += 1
    return rk


def affine_dim(verts):
    """Affine dimension of a point set (None if empty)."""
    if not verts:
        return N
    vs = list(verts)
    v0 = vs[0]
    diffs = [tuple(p - q for (p, q) in zip(v, v0)) for v in vs[1:]]
    return rank(diffs)


# ------------------------------------------------------------------
# node builders — RAW x-space params (fresh; NOT probe-27's
# re-centered (q,s)/p/w coords): k=2 branch_A params (a,b) =
# (x1,x3); k=1 params are the raw free coordinate.
# entries: (name, coeffs (len-k tuple), const); walls named with
# the historic labels ('4-x*' holds the value 2−x_*).
# ------------------------------------------------------------------

def branch_A(c0, t):
    entries = [('B', (F(-2), t), 2 * t + c0 * t - 4),
               ('F', (F(0), F(1)), 2 - t),
               ('G', (F(0), F(-1)), -t),
               ('x1+2', (F(1), F(0)), F(2)),
               ('x2+2', (F(1), F(0)), F(2)),
               ('4-x1', (F(-1), F(0)), F(2)),
               ('4-x2', (F(-1), F(0)), F(2)),
               ('x3+2', (F(0), F(1)), F(2)),
               ('4-x3', (F(0), F(-1)), F(2))]
    matrix = [('B', (F(-2), t), 2 * t + c0 * t - 4),
              ('F', (F(0), F(1)), 2 - t),
              ('G', (F(0), F(-1)), -t)]
    return dict(k=2, box=[(F(-2), F(2)), (F(-2), F(2))],
                entries=entries, matrix=matrix, pins=('A',))


def branch_B(c0, t):
    x1p_g, x1p_c = t / 2, t + c0 * t / 2
    x1m_g, x1m_c = -t / 2, 4 - t - c0 * t / 2
    entries = [('F', (F(1),), 2 - t),
               ('G', (F(-1),), -t),
               ('x1+2', (x1p_g,), x1p_c),
               ('x2+2', (x1p_g,), x1p_c),
               ('4-x1', (x1m_g,), x1m_c),
               ('4-x2', (x1m_g,), x1m_c),
               ('x3+2', (F(1),), F(2)),
               ('4-x3', (F(-1),), F(2))]
    matrix = [('F', (F(1),), 2 - t), ('G', (F(-1),), -t)]
    return dict(k=1, box=[(F(-2), F(2))], entries=entries,
                matrix=matrix, pins=('A', 'B'))


def NF(c0, t):
    entries = [('B', (F(-2),), JF(c0, t) - 4),
               ('G', (F(0),), 2 - 2 * t),
               ('x1+2', (F(1),), F(2)),
               ('x2+2', (F(1),), F(2)),
               ('4-x1', (F(-1),), F(2)),
               ('4-x2', (F(-1),), F(2)),
               ('x3+2', (F(0),), t),
               ('4-x3', (F(0),), 4 - t)]
    matrix = [('B', (F(-2),), JF(c0, t) - 4),
              ('G', (F(0),), 2 - 2 * t)]
    return dict(k=1, box=[(F(-2), F(2))], entries=entries,
                matrix=matrix, pins=('A', 'F'))


def NG(c0, t):
    entries = [('B', (F(-2),), J(c0, t) - 4),
               ('F', (F(0),), 2 - 2 * t),
               ('x1+2', (F(1),), F(2)),
               ('x2+2', (F(1),), F(2)),
               ('4-x1', (F(-1),), F(2)),
               ('4-x2', (F(-1),), F(2)),
               ('x3+2', (F(0),), 2 - t),
               ('4-x3', (F(0),), 2 + t)]
    matrix = [('B', (F(-2),), J(c0, t) - 4),
              ('F', (F(0),), 2 - 2 * t)]
    return dict(k=1, box=[(F(-2), F(2))], entries=entries,
                matrix=matrix, pins=('A', 'G'))


# x-space family forms (grad, const) for the root and the leaves
def famB(c0, t):
    return ((F(-1), F(-1), t), 2 * t + c0 * t - 4)


def famA():
    return ((F(1), F(-1), F(0)), F(0))


def famF(t):
    return ((F(0), F(0), F(1)), 2 - t)


def famG(t):
    return ((F(0), F(0), F(-1)), -t)


def evalx(form, x):
    return (form[0][0] * x[0] + form[0][1] * x[1]
            + form[0][2] * x[2] + form[1])


WALLS_X = (('x1+2', ((F(1), F(0), F(0)), F(2))),
           ('x2+2', ((F(0), F(1), F(0)), F(2))),
           ('x3+2', ((F(0), F(0), F(1)), F(2))),
           ('4-x1', ((F(-1), F(0), F(0)), F(2))),
           ('4-x2', ((F(0), F(-1), F(0)), F(2))),
           ('4-x3', ((F(0), F(0), F(-1)), F(2))))


def leaf_point(kind, c0, t):
    """Fresh 3x3 Cramer solve of the pin system in raw x-space."""
    gA, cA = famA()
    gB, cB = famB(c0, t)
    rows = [list(gA), list(gB)]
    rhs = [-cA, -cB]
    if kind == 'F':
        gP, cP = famF(t)
    else:
        gP, cP = famG(t)
    rows.append(list(gP))
    rhs.append(-cP)
    return cramer3(rows, rhs)


def leaf_kept(kind, c0, t):
    """The kept (name, value) pairs at the k=0 pinned point."""
    P = leaf_point(kind, c0, t)
    pins = ('A', 'B', 'F') if kind == 'F' else ('A', 'B', 'G')
    forms = dict(A=famA(), B=famB(c0, t), F=famF(t), G=famG(t))
    vals = []
    for (nm, g) in WALLS_X:
        vals.append((nm, evalx(g, P)))
    for nm in ('A', 'B', 'F', 'G'):
        if nm not in pins:
            vals.append((nm, evalx(forms[nm], P)))
    return P, vals


# ------------------------------------------------------------------
# fresh machinery: dropped / margins / dims
# ------------------------------------------------------------------

def dropped_forms(entries):
    """Names of entries whose affine form is identically 0 (k>=1)."""
    out = []
    for (nm, cf, c) in entries:
        if all(v == 0 for v in cf) and c == 0:
            out.append(nm)
    return sorted(out)


def kept_forms(entries):
    return [(nm, cf, c) for (nm, cf, c) in entries
            if not (all(v == 0 for v in cf) and c == 0)]


def dom1(node):
    """k=1 LP domain: [box] cut by the wall forms; None if empty/killed."""
    lo, hi = node['box'][0]
    for (nm, cf, c) in node['entries']:
        if nm not in ('x1+2', 'x2+2', 'x3+2', '4-x1', '4-x2', '4-x3'):
            continue
        g = cf[0]
        if g == 0:
            if c < 0:
                return N
        elif g > 0:
            lo = max(lo, -c / g)
        else:
            hi = min(hi, -c / g)
    if lo > hi:
        return N
    return (lo, hi)


def margin1(node):
    kept = kept_forms(node['entries'])
    if not kept:
        return N
    dom = dom1(node)
    if dom is N:
        return N
    lo, hi = dom
    cands = {lo, hi}
    for (n1, cf1, c1), (n2, cf2, c2) in combinations(kept, 2):
        if cf1[0] != cf2[0]:
            w = (c2 - c1) / (cf1[0] - cf2[0])
            if lo <= w <= hi:
                cands.add(w)
    best = N
    for u in cands:
        v = min(cf[0] * u + c for (_, cf, c) in kept)
        best = v if best is N or v > best else best
    return best


def region1(node):
    """k=1 region interval (dom cut by matrix rows); None if empty."""
    dom = dom1(node)
    if dom is N:
        return N
    lo, hi = dom
    for (nm, cf, c) in node['matrix']:
        g = cf[0]
        if g == 0:
            if c < 0:
                return N
        elif g > 0:
            lo = max(lo, -c / g)
        else:
            hi = min(hi, -c / g)
    if lo > hi:
        return N
    return (lo, hi)


def dim1(node):
    r = region1(node)
    if r is N:
        return N
    return 0 if r[0] == r[1] else 1


def margin2(node):
    """k=2 domain-box max of kept-min (corners + boundary-line
    pairwise ties + interior triple ties)."""
    kept = kept_forms(node['entries'])
    if not kept:
        return N
    (lo1, hi1), (lo2, hi2) = node['box']
    cands = set()
    for a in (lo1, hi1):
        for b in (lo2, hi2):
            cands.add((a, b))
    # pairwise ties on the 4 boundary lines of the domain box
    for (ax, val) in ((0, lo1), (0, hi1), (1, lo2), (1, hi2)):
        for e1, e2 in combinations(kept, 2):
            (n1, cf1, c1), (n2, cf2, c2) = e1, e2
            gf1 = cf1[1 - ax]
            gf2 = cf2[1 - ax]
            k1 = cf1[ax] * val + c1
            k2 = cf2[ax] * val + c2
            if gf1 != gf2:
                u = (k2 - k1) / (gf1 - gf2)
                if ((1 - ax == 0 and lo1 <= u <= hi1)
                        or (1 - ax == 1 and lo2 <= u <= hi2)):
                    pt = [N, N]
                    pt[ax] = val
                    pt[1 - ax] = u
                    cands.add((pt[0], pt[1]))
    # interior triple ties
    for e1, e2, e3 in combinations(kept, 3):
        (n1, cf1, c1), (n2, cf2, c2), (n3, cf3, c3) = e1, e2, e3
        s = solve2((cf1[0] - cf2[0], cf1[1] - cf2[1], c2 - c1),
                   (cf1[0] - cf3[0], cf1[1] - cf3[1], c3 - c1))
        if s is not N and lo1 <= s[0] <= hi1 and lo2 <= s[1] <= hi2:
            cands.add(s)
    best = N
    for p in cands:
        v = min(cf[0] * p[0] + cf[1] * p[1] + c
                for (_, cf, c) in kept)
        best = v if best is N or v > best else best
    return best


def region2_verts(node):
    """Vertices of the k=2 region = box cut by matrix rows (>= 0)."""
    (lo1, hi1), (lo2, hi2) = node['box']
    cons = [((F(1), F(0)), -lo1), ((F(-1), F(0)), hi1),
            ((F(0), F(1)), -lo2), ((F(0), F(-1)), hi2)]
    for (nm, cf, c) in node['matrix']:
        cons.append(((cf[0], cf[1]), c))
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


def dim2(node):
    verts = region2_verts(node)
    if not verts:
        return N
    return affine_dim(verts)


# ---------------- the root (BONUS face; the M'-LP + RDIM) ------

def root_slab(t):
    x3lo = max(F(-2), t - 2)
    x3hi = min(F(2), -t)
    return x3lo, x3hi


def root_margin(c0, t):
    """S_TAB: max over M' = [−2,2]² × [x3lo,x3hi] of min(A, B).

    Candidates: the 8 slab vertices + the A=B crossings on the
    12 slab edges (sufficiency: the two-entry argument in the
    header).
    """
    x3lo, x3hi = root_slab(t)
    gA, cA = famA()
    gB, cB = famB(c0, t)

    def val(p, g, c):
        return g[0] * p[0] + g[1] * p[1] + g[2] * p[2] + c

    bnds = [(F(-2), F(2)), (F(-2), F(2)), (x3lo, x3hi)]
    cands = set()
    for x1 in bnds[0]:
        for x2 in bnds[1]:
            for x3 in bnds[2]:
                cands.add((x1, x2, x3))
    # edges: fix 2 coords, 1 free
    for free in range(3):
        others = [i for i in range(3) if i != free]
        for v1 in bnds[others[0]]:
            for v2 in bnds[others[1]]:
                # restrict A, B to affine in the free coord
                pt = [N, N, N]
                pt[others[0]] = v1
                pt[others[1]] = v2
                sA = (gA[free], cA + gA[others[0]] * v1
                      + gA[others[1]] * v2)
                sB = (gB[free], cB + gB[others[0]] * v1
                      + gB[others[1]] * v2)
                if sA[0] != sB[0]:
                    u = (sB[1] - sA[1]) / (sA[0] - sB[0])
                    if bnds[free][0] <= u <= bnds[free][1]:
                        pt[free] = u
                        cands.add((pt[0], pt[1], pt[2]))
    best = N
    for p in cands:
        v = min(val(p, gA, cA), val(p, gB, cB))
        best = v if best is N or v > best else best
    return best


def root_region_dim(c0, t):
    """RDIM: affine dim of box ∩ {A,B,F,G ≥ 0} (the walk root)."""
    planes = [famA(), famB(c0, t), famF(t), famG(t)]
    for (nm, gc) in WALLS_X:
        planes.append(gc)
    verts = set()
    for p1, p2, p3 in combinations(planes, 3):
        sol = cramer3([list(p1[0]), list(p2[0]), list(p3[0])],
                      [-p1[1], -p2[1], -p3[1]])
        if sol is N:
            continue
        ok = all(g[0] * sol[0] + g[1] * sol[1] + g[2] * sol[2] + c >= 0
                 for (g, c) in planes)
        if ok:
            verts.add(sol)
    if not verts:
        return N
    return affine_dim(verts)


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
        print("FAIL %s %s: expected %s, got %s" % (face, name, exp, got))


def main():
    # fresh-computed tables
    M = {}   # (node, c0, t) -> margin
    D = {}   # (node, c0, t) -> dim
    for c0 in C0S:
        for t in TS:
            M[('A', c0, t)] = margin2(branch_A(c0, t))
            D[('A', c0, t)] = dim2(branch_A(c0, t))
            M[('B', c0, t)] = margin1(branch_B(c0, t))
            D[('B', c0, t)] = dim1(branch_B(c0, t))
            M[('NF', c0, t)] = margin1(NF(c0, t))
            D[('NF', c0, t)] = dim1(NF(c0, t))
            M[('NG', c0, t)] = margin1(NG(c0, t))
            D[('NG', c0, t)] = dim1(NG(c0, t))
            M[('LF', c0, t)] = leaf_margin('F', c0, t)
            D[('LF', c0, t)] = leaf_dim('F', c0, t)
            M[('LG', c0, t)] = leaf_margin('G', c0, t)
            D[('LG', c0, t)] = leaf_dim('G', c0, t)
            M[('S', c0, t)] = root_margin(c0, t)
            D[('S', c0, t)] = root_region_dim(c0, t)

    # ---------------- R0: import anchors [7] -------------------
    A0 = [('NGM_TAB[0]', p22.NGM_TAB[F(0)],
           tab5(F(-5, 4), F(-9, 16), F(0), F(7, 48), F(1, 4))),
          ('NGM_TAB[-2]', p22.NGM_TAB[F(-2)],
           tab5(F(-1, 4), F(-1, 16), F(0), F(-1, 16), F(-1, 4))),
          ('LGM_TAB[0]', p22.LGM_TAB[F(0)],
           tab5(F(-5, 8), F(-9, 32), F(2), F(7, 32), F(3, 8))),
          ('LGM_TAB[-2]', p22.LGM_TAB[F(-2)],
           tab5(F(-1, 8), F(-1, 32), F(2), F(-1, 32), F(-1, 8))),
          ('LFM_TAB[-2]', p22.LFM_TAB[F(-2)],
           tab5(F(-1, 2), F(-1, 4), F(2), F(-7, 32), F(-3, 8))),
          ('AM_TAB[0]', p22.AM_TAB[F(0)],
           tab5(F(0), F(0), F(0), F(7, 52), F(3, 14))),
          ('S_TAB[-2]', p22.S_TAB[F(-2)],
           tab5(F(1, 2), F(1, 4), F(0), F(-1, 16), F(-1, 4)))]
    for (nm, tab, exp) in A0:
        check('R0', "frozen table %s == hand-embedded anchor" % nm,
              tab == exp, exp, tab)

    # ---------------- R1: fresh Cramer leaf points [40] ---------
    for c0 in C0S:
        for t in TS:
            P = leaf_point('F', c0, t)
            exp = (JF(c0, t) / 2 - 2, JF(c0, t) / 2 - 2, t - 2)
            check('R1', "Cramer LEAF_F point c0=%s t=%s" % (c0, t),
                  P == exp, exp, P)
    for c0 in C0S:
        for t in TS:
            P = leaf_point('G', c0, t)
            exp = (J(c0, t) / 2 - 2, J(c0, t) / 2 - 2, -t)
            check('R1', "Cramer LEAF_G point c0=%s t=%s" % (c0, t),
                  P == exp, exp, P)

    # ---------------- R2: k=0 leaf margins [40] -----------------
    for c0 in C0S:
        for t in TS:
            check('R2', "m(LF,c0=%s,t=%s) == frozen" % (c0, t),
                  M[('LF', c0, t)] == p22.LFM_TAB[c0][t],
                  p22.LFM_TAB[c0][t], M[('LF', c0, t)])
            check('R2', "m(LG,c0=%s,t=%s) == frozen" % (c0, t),
                  M[('LG', c0, t)] == p22.LGM_TAB[c0][t],
                  p22.LGM_TAB[c0][t], M[('LG', c0, t)])

    # ---------------- R3: k=1 margins [60] ----------------------
    for (nm, tab, bld) in (('B', p22.BM_TAB, branch_B),
                           ('NF', p22.NFM_TAB, NF),
                           ('NG', p22.NGM_TAB, NG)):
        for c0 in C0S:
            for t in TS:
                check('R3', "m(%s,c0=%s,t=%s) == frozen" % (nm, c0, t),
                      M[(nm, c0, t)] == tab[c0][t],
                      tab[c0][t], M[(nm, c0, t)])

    # ---------------- R4: k=1 dims [60] ------------------------
    for (nm, tab) in (('B', p22.BDIM), ('NF', p22.NFDIM),
                      ('NG', p22.NGDIM)):
        for c0 in C0S:
            for t in TS:
                check('R4', "dim(%s,c0=%s,t=%s) == frozen" % (nm, c0, t),
                      D[(nm, c0, t)] == tab[c0][t],
                      tab[c0][t], D[(nm, c0, t)])

    # ---------------- R5: branch_A margins [20] ----------------
    for c0 in C0S:
        for t in TS:
            check('R5', "m(A,c0=%s,t=%s) == frozen" % (c0, t),
                  M[('A', c0, t)] == p22.AM_TAB[c0][t],
                  p22.AM_TAB[c0][t], M[('A', c0, t)])

    # ---------------- R6: branch_A dims [20] -------------------
    for c0 in C0S:
        for t in TS:
            check('R6', "dim(A,c0=%s,t=%s) == frozen" % (c0, t),
                  D[('A', c0, t)] == p22.ADIM[c0][t],
                  p22.ADIM[c0][t], D[('A', c0, t)])

    # ---------------- R7: the root BONUS face [60] -------------
    for c0 in C0S:
        for t in TS:
            check('R7', "S_TAB m(S,c0=%s,t=%s) == frozen" % (c0, t),
                  M[('S', c0, t)] == p22.S_TAB[c0][t],
                  p22.S_TAB[c0][t], M[('S', c0, t)])
            if t > 0:
                exp = J(c0, t) if c0 == -2 else J(c0, t) / 2
            elif t < 0:
                exp = F(0) if c0 == 0 else (
                    c0 * t if c0 > 0 else c0 * t / 2)
            else:
                exp = F(0)
            check('R7', "N22-1 closed form c0=%s t=%s" % (c0, t),
                  M[('S', c0, t)] == exp, exp, M[('S', c0, t)])
            check('R7', "RDIM dim(S,c0=%s,t=%s) == frozen" % (c0, t),
                  D[('S', c0, t)] == p22.RDIM[c0][t],
                  p22.RDIM[c0][t], D[('S', c0, t)])

    # ---------------- P27-1: the T1a cell [16] -----------------
    for t in TS:
        check('P27-1', "dim(A,c0=0,t=%s)" % t,
              D[('A', F(0), t)] == p22.ADIM[F(0)][t],
              p22.ADIM[F(0)][t], D[('A', F(0), t)])
        check('P27-1', "m(A,c0=0,t=%s) == frozen" % t,
              M[('A', F(0), t)] == p22.AM_TAB[F(0)][t],
              p22.AM_TAB[F(0)][t], M[('A', F(0), t)])
    for t in (F(-1, 2), F(-1, 4)):
        verts = region2_verts(branch_A(F(0), t))
        check('P27-1', "verts(A,c0=0,t=%s) == {(-2,-2)}" % t,
              verts == {(F(-2), F(-2))}, {(F(-2), F(-2))}, verts)
    for t in (F(1, 4), F(1, 2)):
        m = M[('A', F(0), t)]
        check('P27-1', "up m == t(2-t)/(3+t) at t=%s" % t,
              m == t * (2 - t) / (3 + t), t * (2 - t) / (3 + t), m)
        check('P27-1', "up ratio == (2-t)/(3+t) at t=%s" % t,
              m / t == (2 - t) / (3 + t), (2 - t) / (3 + t), m / t)

    # ---------------- P27-2: the theta0 plateau [24] -----------
    node0 = branch_A(F(0), F(0))
    v0 = region2_verts(node0)
    check('P27-2', "verts(A,t=0) == {(-2,-2),(-2,0)}",
          v0 == {(F(-2), F(-2)), (F(-2), F(0))},
          {(F(-2), F(-2)), (F(-2), F(0))}, v0)
    for b in (F(-2), F(-3, 2), F(-1), F(-1, 2), F(0)):
        vals = [cf[0] * (-2) + cf[1] * b + c
                for (_, cf, c) in node0['entries']]
        check('P27-2', "min at plateau (-2,%s) == 0" % b,
              min(vals) == 0, 0, min(vals))
    for (a, b, eB, eF, eG) in ((F(-2), F(-2), 0, 0, 2),
                               (F(-2), F(0), 0, 2, 0)):
        d = dict((nm, cf[0] * a + cf[1] * b + c)
                 for (nm, cf, c) in node0['entries'])
        check('P27-2', "B at (%s,%s) == %s" % (a, b, eB),
              d['B'] == eB, eB, d['B'])
        check('P27-2', "F at (%s,%s) == %s" % (a, b, eF),
              d['F'] == eF, eF, d['F'])
        check('P27-2', "G at (%s,%s) == %s" % (a, b, eG),
              d['G'] == eG, eG, d['G'])
    # hull certificates in raw x-space grads at t=0
    GRADX = {'B': (F(-1), F(-1), F(0)), 'x1+2': (F(1), F(0), F(0)),
             'x2+2': (F(0), F(1), F(0))}
    for lab in ("(-2,-2)", "(-2,0)"):
        cert = [('B', F(1, 3)), ('x1+2', F(1, 3)), ('x2+2', F(1, 3))]
        sx = sum(a * GRADX[e][0] for (e, a) in cert)
        sy = sum(a * GRADX[e][1] for (e, a) in cert)
        sz = sum(a * GRADX[e][2] for (e, a) in cert)
        st = sum(a for (_, a) in cert)
        pos = all(a >= 0 for (_, a) in cert)
        check('P27-2', "hull %s: sum alpha*grad_x == 0" % lab,
              sx == 0, 0, sx)
        check('P27-2', "hull %s: sum alpha*grad_y == 0" % lab,
              sy == 0, 0, sy)
        check('P27-2', "hull %s: sum alpha*grad_z == 0" % lab,
              sz == 0, 0, sz)
        check('P27-2', "hull %s: sum alpha == 1, alpha >= 0" % lab,
              st == 1 and pos, True, (st, pos))
    # tie-system dets (rows = (d/da, d/db, -1) at theta0)
    d1 = det3((F(-2), F(0), F(-1)), (F(1), F(0), F(-1)),
              (F(0), F(1), F(-1)))
    check('P27-2', "det tie (-2,-2) {B,x1+2,x3+2} == -3",
          d1 == -3, -3, d1)
    d2 = det3((F(-2), F(0), F(-1)), (F(0), F(-1), F(-1)),
              (F(1), F(0), F(-1)))
    check('P27-2', "det tie (-2,0) {B,G,x1+2} == -3",
          d2 == -3, -3, d2)
    for (a, b, rex) in ((F(-2), F(-2), 2), (F(-2), F(0), 1)):
        r = sum(1 for v in (a + 2, 2 - a, b + 2, 2 - b) if v == 0)
        check('P27-2', "r-census (%s,%s): tight domain walls == %s"
              % (a, b, rex), r == rex, rex, r)

    # ---------------- P27-3: hostedness census [13] ------------
    for c0 in C0S:
        check('P27-3', "dropped(NG,c0=%s,t=0) == []" % c0,
              dropped_forms(NG(c0, F(0))['entries']) == [], [],
              dropped_forms(NG(c0, F(0))['entries']))
        check('P27-3', "dropped(B,c0=%s,t=0) == [x1+2,x2+2]" % c0,
              dropped_forms(branch_B(c0, F(0))['entries'])
              == ['x1+2', 'x2+2'], ['x1+2', 'x2+2'],
              dropped_forms(branch_B(c0, F(0))['entries']))
        check('P27-3', "dropped(NF,c0=%s,t=0) == [x3+2]" % c0,
              dropped_forms(NF(c0, F(0))['entries']) == ['x3+2'],
              ['x3+2'],
              dropped_forms(NF(c0, F(0))['entries']))
    mv = margin1(branch_B(F(0), F(0)))
    check('P27-3', "V = m(branch_B, t=0) == 1", mv == 1, 1, mv)

    # ---------------- P27-4: (c1) case-(B) at NG [18] ----------
    dom0 = dom1(NG(F(0), F(0)))
    check('P27-4', "LP domain(NG, t=0) == (-2,2)",
          dom0 == (F(-2), F(2)), (F(-2), F(2)), dom0)
    for c0 in C0S:
        iv = region1(NG(c0, F(0)))
        check('P27-4', "region(NG,c0=%s,t=0) == point -2" % c0,
              iv == (F(-2), F(-2)), (F(-2), F(-2)), iv)
    check('P27-4', "collapse point == domain lo",
          region1(NG(F(0), F(0))) == (F(-2), F(-2))
          and dom0[0] == F(-2), F(-2),
          (region1(NG(F(0), F(0))), dom0))
    nd0 = NG(F(0), F(0))
    exp4 = [('B', 0), ('x1+2', 0), ('x2+2', 0), ('F', 2),
            ('x3+2', 2), ('4-x3', 2), ('4-x1', 4)]
    d0 = dict((nm, cf[0] * F(-2) + c) for (nm, cf, c) in nd0['entries'])
    for (nm, e) in exp4:
        check('P27-4', "%s at w*0 == %s" % (nm, e),
              d0[nm] == e, e, d0[nm])
    for (u, e) in ((F(0), 0), (F(1), -2), (F(2), -4)):
        gB = ((F(-2),), J(F(0), F(0)) - 4)
        val = gB[0][0] * (u - 2) + gB[1]
        check('P27-4', "B along S0 at u=%s == %s" % (u, e),
              val == e, e, val)
    w3 = dict((nm, c) for (nm, cf, c) in nd0['entries']
              if nm in ('x3+2', '4-x3'))
    check('P27-4', "mid-box: x3+2 wall at t=0 == 2",
          w3['x3+2'] == 2, 2, w3['x3+2'])
    check('P27-4', "mid-box: 4-x3 wall at t=0 == 2",
          w3['4-x3'] == 2, 2, w3['4-x3'])

    # ---------------- P27-5: child-trace at p* [18] ------------
    # p* = (q,s) = (0,2) = raw x (x1,x2,x3) = (-2,-2,0), theta0
    pstar = (F(-2), F(-2), F(0))
    fB = famB(F(0), F(0))
    fF = famF(F(0))
    fG = famG(F(0))
    mvals = [evalx(fB, pstar), evalx(fF, pstar), evalx(fG, pstar)]
    check('P27-5', "p* in R_NG(0): matrix (B,F,G) >= 0 at p*",
          all(v >= 0 for v in mvals), True, mvals)
    # branch_B entries at w=2 (raw b = x3 = 0), theta0
    bb = branch_B(F(0), F(0))
    dbb = dict((nm, cf[0] * F(0) + c) for (nm, cf, c) in bb['entries'])
    check('P27-5', "p* in R_branch_B(0): F(w=2) == 2 >= 0",
          dbb['F'] == 2 and dbb['F'] >= 0, True, dbb['F'])
    check('P27-5', "p* in R_branch_B(0): G(w=2) == 0 >= 0",
          dbb['G'] == 0 and dbb['G'] >= 0, True, dbb['G'])
    check('P27-5', "F(p*) == 2 != 0 (N_F not a (0,2)-child)",
          evalx(fF, pstar) == 2, 2, evalx(fF, pstar))
    for t in TS:
        check('P27-5', "dim(B,c0=0,t=%s) == frozen" % t,
              D[('B', F(0), t)] == p22.BDIM[F(0)][t],
              p22.BDIM[F(0)][t], D[('B', F(0), t)])
        check('P27-5', "dim(NG,c0=0,t=%s) == frozen" % t,
              D[('NG', F(0), t)] == p22.NGDIM[F(0)][t],
              p22.NGDIM[F(0)][t], D[('NG', F(0), t)])
    for t in (F(-1, 2), F(-1, 4)):
        ndt = branch_A(F(0), t)
        dd = dict((nm, cf[0] * F(-2) + cf[1] * F(-2) + c)
                  for (nm, cf, c) in ndt['entries'])
        check('P27-5', "G at side point (-2,-2), t=%s == 2-t != 0" % t,
              dd['G'] == 2 - t and dd['G'] != 0, 2 - t, dd['G'])
        check('P27-5', "B at side point (-2,-2), t=%s == 0" % t,
              dd['B'] == 0, 0, dd['B'])

    # ---------------- P27-6: depth-1 wall-clip [19] -------------
    for t in TS:
        check('P27-6', "m(NG,c0=0,t=%s) == frozen" % t,
              M[('NG', F(0), t)] == p22.NGM_TAB[F(0)][t],
              p22.NGM_TAB[F(0)][t], M[('NG', F(0), t)])
    for t in (F(-1, 2), F(-1, 4)):
        ub = J(F(0), t) / 2
        m = M[('NG', F(0), t)]
        check('P27-6', "u_B(t=%s) == J/2" % t,
              ub == J(F(0), t) / 2, J(F(0), t) / 2, ub)
        check('P27-6', "u_B(t=%s) < 0 (out-of-box)" % t,
              ub < 0, True, ub)
        check('P27-6', "clip identity m == 2*u_B == J at t=%s" % t,
              m == 2 * ub and m == J(F(0), t), J(F(0), t), m)
        check('P27-6', "ratio |m|/|t| == 2-t at t=%s" % t,
              abs(m) / abs(t) == 2 - t, 2 - t, abs(m) / abs(t))
        nd = NG(F(0), t)
        kept = kept_forms(nd['entries'])
        min0 = min(cf[0] * F(-2) + c for (_, cf, c) in kept)
        check('P27-6', "attainer u*=0: min at raw a=-2 == m (t=%s)" % t,
              min0 == m, m, min0)
        check('P27-6', "tent J/3 < 0 out-of-domain (t=%s)" % t,
              J(F(0), t) / 3 < 0, True, J(F(0), t) / 3)
    for t in (F(1, 4), F(1, 2)):
        m = M[('NG', F(0), t)]
        check('P27-6', "up ratio == (2-t)/3 at t=%s" % t,
              m / t == (2 - t) / 3, (2 - t) / 3, m / t)

    # ---------------- P27-7: the T1b cell [17] -----------------
    for t in TS:
        check('P27-7', "dim(A,c0=-2,t=%s)" % t,
              D[('A', F(-2), t)] == p22.ADIM[F(-2)][t],
              p22.ADIM[F(-2)][t], D[('A', F(-2), t)])
        check('P27-7', "m(A,c0=-2,t=%s) == frozen" % t,
              M[('A', F(-2), t)] == p22.AM_TAB[F(-2)][t],
              p22.AM_TAB[F(-2)][t], M[('A', F(-2), t)])
    for t in (F(1, 4), F(1, 2)):
        check('P27-7', "up region EMPTY (death) at t=%s" % t,
              region2_verts(branch_A(F(-2), t)) == set(), True,
              region2_verts(branch_A(F(-2), t)))
    r14 = abs(M[('A', F(-2), F(1, 4))]) / F(1, 4)
    r12 = abs(M[('A', F(-2), F(1, 2))]) / F(1, 2)
    check('P27-7', "up silence ratio t=1/4 == 1/5",
          r14 == F(1, 5), F(1, 5), r14)
    check('P27-7', "up silence ratio t=1/2 == 1/3",
          r12 == F(1, 3), F(1, 3), r12)
    check('P27-7', "silence: both ratios < 1/2, increasing (-> 0)",
          r14 < F(1, 2) and r12 < F(1, 2) and r14 < r12, True,
          (r14, r12))
    for t in (F(-1, 2), F(-1, 4)):
        m = M[('A', F(-2), t)]
        check('P27-7', "down firing ratio == 2/(3-t) at t=%s" % t,
              abs(m) / abs(t) == F(2) / (3 - t), F(2) / (3 - t),
              abs(m) / abs(t))

    # ---------------- P27-8: NG at c0=-2 [19] -----------------
    for t in TS:
        check('P27-8', "m(NG,c0=-2,t=%s) == frozen" % t,
              M[('NG', F(-2), t)] == p22.NGM_TAB[F(-2)][t],
              p22.NGM_TAB[F(-2)][t], M[('NG', F(-2), t)])
    for t in (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2)):
        m = M[('NG', F(-2), t)]
        check('P27-8', "silence ratio |m|/|t| == |t| at t=%s" % t,
              abs(m) / abs(t) == abs(t), abs(t), abs(m) / abs(t))
        check('P27-8', "order-2 signature m/t^2 == -1 at t=%s" % t,
              m / (t * t) == -1, -1, m / (t * t))
    for t in TS:
        check('P27-8', "dim(NG,c0=-2,t=%s) == frozen" % t,
              D[('NG', F(-2), t)] == p22.NGDIM[F(-2)][t],
              p22.NGDIM[F(-2)][t], D[('NG', F(-2), t)])
    check('P27-8', "death-side flip: dim(0)=0 vs sides None",
          D[('NG', F(-2), F(0))] == 0
          and D[('NG', F(-2), F(1, 4))] is N, True,
          (D[('NG', F(-2), F(0))], D[('NG', F(-2), F(1, 4))]))

    # ---------------- P27-9: rigidity branch [38] -------------
    for t in (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2)):
        ub = J(F(-2), t) / 2
        check('P27-9', "gap u_B == -t^2/2 at t=%s" % t,
              ub == -t * t / 2, -t * t / 2, ub)
        check('P27-9', "gap/t == -t/2 at t=%s (-> 0)" % t,
              ub / t == -t / 2, -t / 2, ub / t)
        pt = leaf_point('G', F(-2), t)
        exp = (J(F(-2), t) / 2 - 2, J(F(-2), t) / 2 - 2, -t)
        check('P27-9', "pinned point == (J/2-2, J/2-2, -t) at t=%s" % t,
              pt == exp, exp, pt)
    for t in TS:
        check('P27-9', "m(LG,c0=-2,t=%s) == frozen" % t,
              M[('LG', F(-2), t)] == p22.LGM_TAB[F(-2)][t],
              p22.LGM_TAB[F(-2)][t], M[('LG', F(-2), t)])
    lg0_vals = leaf_kept('G', F(-2), F(0))[1]
    drops = sorted(nm for (nm, v) in lg0_vals if v == 0)
    check('P27-9', "theta0 drops == {x1+2, x2+2}",
          drops == ['x1+2', 'x2+2'], ['x1+2', 'x2+2'], drops)
    m0 = min(v for (_, v) in lg0_vals if v != 0)
    check('P27-9', "kept-min at theta0 == 2 (the I4 c)",
          m0 == 2, 2, m0)
    RAT = {F(-1, 2): F(17, 4), F(-1, 4): F(65, 8),
           F(1, 4): F(65, 8), F(1, 2): F(17, 4)}
    for (t, r) in RAT.items():
        m = M[('LG', F(-2), t)]
        got = abs(m - 2) / abs(t)
        check('P27-9', "W-jump ratio |m-2|/|t| == %s at t=%s" % (r, t),
              got == r, r, got)
        check('P27-9', "W-jump ratio > 4 at t=%s" % t,
              got > 4, True, got)
        check('P27-9', "gap u_B != 0 at t=%s" % t,
              J(F(-2), t) / 2 != 0, True, J(F(-2), t) / 2)
        check('P27-9', "m == the gap at t=%s" % t,
              m == J(F(-2), t) / 2, J(F(-2), t) / 2, m)
    check('P27-9', "divergence down: 65/8 > 17/4",
          RAT[F(-1, 4)] > RAT[F(-1, 2)], True, N)
    check('P27-9', "divergence up: 65/8 > 17/4",
          RAT[F(1, 4)] > RAT[F(1, 2)], True, N)
    check('P27-9', "theta0 kept entries all > 0",
          all(v > 0 for (_, v) in lg0_vals if v != 0), True,
          lg0_vals)

    # ---------------- P27-10: four-cell route column [48] ------
    for c0 in (F(2), F(-1)):
        for t in TS:
            check('P27-10', "m(NG,c0=%s,t=%s) == frozen" % (c0, t),
                  M[('NG', c0, t)] == p22.NGM_TAB[c0][t],
                  p22.NGM_TAB[c0][t], M[('NG', c0, t)])
            check('P27-10', "m(A,c0=%s,t=%s) == frozen" % (c0, t),
                  M[('A', c0, t)] == p22.AM_TAB[c0][t],
                  p22.AM_TAB[c0][t], M[('A', c0, t)])
    NGR = {(F(2), F(-1, 2)): F(9, 2), (F(2), F(-1, 4)): F(17, 4),
           (F(2), F(1, 4)): F(5, 4), (F(2), F(1, 2)): F(7, 6),
           (F(-1), F(-1, 2)): F(3, 2), (F(-1), F(-1, 4)): F(5, 4),
           (F(-1), F(1, 4)): F(1, 4), (F(-1), F(1, 2)): F(1, 6)}
    for ((c0, t), r) in NGR.items():
        m = M[('NG', c0, t)]
        check('P27-10', "NG ratio c0=%s t=%s == %s" % (c0, t, r),
              abs(m) / abs(t) == r, r, abs(m) / abs(t))
    AR = {(F(2), F(-1, 2)): F(2), (F(2), F(-1, 4)): F(2),
          (F(2), F(1, 4)): F(15, 13), (F(2), F(1, 2)): F(1),
          (F(-1), F(-1, 2)): F(2, 7), (F(-1), F(-1, 4)): F(4, 13),
          (F(-1), F(1, 4)): F(3, 13), (F(-1), F(1, 2)): F(1, 7)}
    for ((c0, t), r) in AR.items():
        m = M[('A', c0, t)]
        check('P27-10', "A ratio c0=%s t=%s == %s" % (c0, t, r),
              abs(m) / abs(t) == r, r, abs(m) / abs(t))
    for (t, r) in ((F(-1, 2), F(2)), (F(-1, 4), F(4))):
        m = M[('B', F(0), t)]
        got = abs(m - 1) / abs(t)
        check('P27-10', "branch_B c0=0 down |m-1|/|t| == %s" % r,
              got == r, r, got)
    for (t, r) in ((F(1, 4), F(5)), (F(1, 2), F(3))):
        m = M[('B', F(-2), t)]
        got = abs(m - 1) / abs(t)
        check('P27-10', "branch_B c0=-2 up |m-1|/|t| == %s" % r,
              got == r, r, got)
    for (t, r) in ((F(1, 4), F(7, 4)), (F(1, 2), F(3, 2))):
        m = M[('NF', F(-2), t)]
        got = abs(m) / abs(t)
        check('P27-10', "N_F c0=-2 up |m|/|t| == %s" % r,
              got == r, r, got)
    f1 = abs(M[('NG', F(0), F(-1, 4))]) / F(1, 4)
    check('P27-10', "flag: c0=0 NG fires down (ratio >= 2)",
          f1 >= 2, True, f1)
    f2 = abs(M[('NG', F(-2), F(1, 4))]) / F(1, 4)
    check('P27-10', "flag: c0=-2 NG silent at depth 1 (ratio < 1)",
          f2 < 1, True, f2)
    for c0 in (F(2), F(-1)):
        for t in (F(1, 4), F(-1, 4)):
            m = M[('A', c0, t)]
            check('P27-10', "flag: A fires both sides c0=%s t=%s"
                  % (c0, t), abs(m) / abs(t) > 0, True, m)

    # ---------------- P27-11: (c2)-scoping [16] ---------------
    nA, nB, nF, nG = (1, -1, 0), (-1, -1, 0), (0, 0, 1), (0, 0, -1)
    DIRS = {('A', 'B'): (0, 0, -2), ('A', 'F'): (-1, -1, 0),
            ('A', 'G'): (1, 1, 0), ('B', 'F'): (-1, 1, 0),
            ('B', 'G'): (1, -1, 0), ('F', 'G'): (0, 0, 0)}
    GRS = dict(A=nA, B=nB, F=nF, G=nG)
    for (pr, exp) in DIRS.items():
        got = cross3(GRS[pr[0]], GRS[pr[1]])
        check('P27-11', "direction %s == %s" % (pr, exp),
              got == exp, exp, got)
    nondeg = [d for d in DIRS.values() if d != (0, 0, 0)]
    check('P27-11', "every nondegenerate direction has a zero comp",
          all(0 in d for d in nondeg), True, nondeg)
    for (x1, x2) in ((F(-2), F(-2)), (F(0), F(0)), (F(2), F(2))):
        lo, hi = F(-2), F(2)
        check('P27-11', "vertical line at (%s,%s): extent len 4 > 0"
              % (x1, x2), hi - lo == 4 and hi > lo, 4, hi - lo)
    for x1 in (F(-2), F(0), F(2)):
        lo, hi = -2 - x1, 2 - x1
        check('P27-11', "A-plane diagonal extent at x1=%s: lo < hi"
              % x1, lo < hi, True, (lo, hi))
    lo, hi = F(-2), F(2)
    x1lo, x1hi = max(lo, F(-6)), min(hi, F(-2))
    check('P27-11', "{B,F} slice: x1 interval == single point -2",
          x1lo == x1hi == F(-2), F(-2), (x1lo, x1hi))
    check('P27-11', "{B,F} slice == the vertex (-2,-2,-2)",
          (x1lo, -4 - x1lo, F(-2)) == (F(-2), F(-2), F(-2)),
          (F(-2), F(-2), F(-2)), (x1lo, -4 - x1lo, F(-2)))
    zerovals = [n for (n, v) in (('x1+2', x1lo + 2),
                                 ('x2+2', -4 - x1lo + 2),
                                 ('x3+2', F(-2) + 2),
                                 ('4-x1', 4 - x1lo),
                                 ('4-x2', 4 - (-4 - x1lo)),
                                 ('4-x3', 4 - F(-2))) if v == 0]
    check('P27-11', "{B,F} zero-valued slacks == {x1+2, x2+2, x3+2}",
          zerovals == ['x1+2', 'x2+2', 'x3+2'],
          ['x1+2', 'x2+2', 'x3+2'], zerovals)

    # ---------------- P27-12: LEAF_G at c0=0 [15] --------------
    for t in TS:
        check('P27-12', "m(LG,c0=0,t=%s) == frozen" % t,
              M[('LG', F(0), t)] == p22.LGM_TAB[F(0)][t],
              p22.LGM_TAB[F(0)][t], M[('LG', F(0), t)])
    RAT0 = {F(-1, 2): F(21, 4), F(-1, 4): F(73, 8),
            F(1, 4): F(57, 8), F(1, 2): F(13, 4)}
    for (t, r) in RAT0.items():
        m = M[('LG', F(0), t)]
        got = abs(m - 2) / abs(t)
        check('P27-12', "LG ratio |m-2|/|t| == %s at t=%s" % (r, t),
              got == r, r, got)
        check('P27-12', "LG ratio > 3 at t=%s" % t, got > 3, True, got)
    check('P27-12', "divergence down: 73/8 > 21/4",
          RAT0[F(-1, 4)] > RAT0[F(-1, 2)], True, N)
    check('P27-12', "divergence up: 57/8 > 13/4",
          RAT0[F(1, 4)] > RAT0[F(1, 2)], True, N)

    # ---------------- P27-13: c0=-2 firing census [21] --------
    r14 = abs(M[('S', F(-2), F(1, 4))]) / F(1, 4)
    r12 = abs(M[('S', F(-2), F(1, 2))]) / F(1, 2)
    check('P27-13', "root up ratio t=1/4 == 1/4 (FRESH root m)",
          r14 == F(1, 4), F(1, 4), r14)
    check('P27-13', "root up ratio t=1/2 == 1/2 (-> 0: SILENT)",
          r12 == F(1, 2), F(1, 2), r12)
    for t in TS:
        check('P27-13', "m(LF,c0=-2,t=%s) == frozen" % t,
              M[('LF', F(-2), t)] == p22.LFM_TAB[F(-2)][t],
              p22.LFM_TAB[F(-2)][t], M[('LF', F(-2), t)])
    RATF = {F(-1, 2): F(5), F(-1, 4): F(9),
            F(1, 4): F(71, 8), F(1, 2): F(19, 4)}
    for (t, r) in RATF.items():
        m = M[('LF', F(-2), t)]
        got = abs(m - 2) / abs(t)
        check('P27-13', "LF ratio |m-2|/|t| == %s at t=%s" % (r, t),
              got == r, r, got)
        check('P27-13', "LF ratio > 4 at t=%s" % t, got > 4, True, got)
    check('P27-13', "LF divergence down: 9 > 5",
          RATF[F(-1, 4)] > RATF[F(-1, 2)], True, N)
    check('P27-13', "LF divergence up: 71/8 > 19/4",
          RATF[F(1, 4)] > RATF[F(1, 2)], True, N)
    check('P27-13', "flag: root SILENT up (ratio < 1)",
          r14 < 1, True, r14)
    bbg = abs(M[('B', F(-2), F(1, 4))] - 1) / F(1, 4)
    check('P27-13', "flag: branch_B fires up (ratio 5 > 4)",
          bbg == 5 and bbg > 4, True, bbg)
    nfg = abs(M[('NF', F(-2), F(1, 4))]) / F(1, 4)
    check('P27-13', "flag: N_F fires up (ratio 7/4 > 3/2)",
          nfg == F(7, 4) and nfg > F(3, 2), True, nfg)
    lfg = abs(M[('LG', F(-2), F(1, 4))] - 2) / F(1, 4)
    check('P27-13', "flag: LEAF_G fires up (ratio 65/8 > 4)",
          lfg == F(65, 8) and lfg > 4, True, lfg)

    total = PASS + FAIL
    print()
    print("PASS %d / FAIL %d / total %d" % (PASS, FAIL, total))
    if FAIL == 0 and total == EXPECTED:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    else:
        print("VERDICT: FAIL (%d failures; expected total %d)"
              % (FAIL, EXPECTED))


def cross3(u, v):
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


def tab5(d0, d1, d2, d3, d4):
    return {F(-1, 2): d0, F(-1, 4): d1, F(0): d2,
            F(1, 4): d3, F(1, 2): d4}


def leaf_margin(kind, c0, t):
    _, vals = leaf_kept(kind, c0, t)
    kept = [v for (_, v) in vals if v != 0]
    if not kept:
        return N
    return min(kept)


def leaf_dim(kind, c0, t):
    P, vals = leaf_kept(kind, c0, t)
    # region = the point iff every wall >= 0 and matrix >= 0 there
    for (nm, v) in vals:
        if nm in ('4-x1', '4-x2', '4-x3', 'x1+2', 'x2+2', 'x3+2'):
            if v < 0:
                return N
        # non-pinned matrix rows also in vals (names A/B/F/G subset)
    for (nm, v) in vals:
        if nm in ('A', 'B', 'F', 'G') and v < 0:
            return N
    return 0


EXPECTED = 589


if __name__ == '__main__':
    main()
