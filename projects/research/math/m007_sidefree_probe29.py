#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m007_sidefree_probe29.py — PROBE 29 (REGISTERED 2026-11-19, pre-run).

THE CLASS-EXTENSION CENSUS UNIT ((λ28), addendum 19): the D6
family — the minimal even-driver extension of the frozen D4 —

    A  = x1 − x2
    B″ = −x1 − x2 − 4 + (1+c0)·t²      (D4's t(x3+2)+c0·t
                                       replaced by the EVEN
                                       degree-2 constant
                                       driver; μ1p bound 2)
    F  = x3 + 2 − t
    G  = −x3 − t

box [−2,2]³; grid c0 ∈ {0, 2, −1, −2} × t ∈ {−1/2,−1/4,0,
1/4,1/2}; exact Fractions; no randomness. J6 := (1+c0)t²
(no x3-coupling in B″ ⟹ the SAME relaxation governs both
single-point slices). θ₀: B″(0) = B₀ — the six-pair θ₀
census of probe 28 carries over verbatim.

THE CENSUS QUESTION (the (λ26) Part E item (b), reframed):
realize + classify the single-point θ₀-slice (C)-node with
NO annihilation side (alive for BOTH signs of t). D6
REALIZES it: c0 ∈ {2, 0}: J6 > 0 both sides — the
BOTH-SIDED rows (the first (C)-rows (1,1,0,1,1)); c0 = −1:
J6 ≡ 0 — the FROZEN flavor (dom [0,0] every t, m ≡ 0, no
(H0) flip at all); c0 = −2: dead-dead (and the D6 J6 = −t²
coincides with D4's J at c0=−2, so the {B,G} child rows
there == the frozen probe-22 anchors).

THE TWO LAWS (addendum 19, hand-PROVED, elementary, scope =
the sum-slice corner geometry of the six-pair census,
degree-≤2 families):

  (P29-5) THE CHORD-VISIBILITY LAW: the per-t slice
      {x3 = φ(t)} ∩ {x1+x2 = −4+J(t)} ∩ box is NONEMPTY iff
      J(t) ≥ 0 (then the segment p ∈ [0, min(4,J)]).
  THE PARITY FORCING + THE NO-FIRST-ORDER-BOTH-SIDED
  COROLLARY: both-sided aliveness forces J = βt+αt² to have
      β = 0, α ≥ 0 (the even relaxation); α > 0 forces m =
      J/3 = αt²/3 (the uncapped (A,x2+2)-tent at p* = 2J/3)
      — SILENT at first order on both sides; α = 0 is the
      frozen flavor. HENCE: no two-wall-corner single-point
      (C)-node in a degree-≤2 sum-slice family fires
      first-order on BOTH sides. The five-flavor census is
      COMPLETE, every flavor machine-realized:
      (i) first-order one-sided (β ≠ 0 — the D4 rows),
      (ii) rigid one-sided (the co-kill — {B,F} down),
      (iii) rigid both-sided (D6 c0 ∈ {2,0} — NEW),
      (iv) frozen (D6 c0 = −1 — NEW),
      (v) dead-dead (c0 = −2).

CONVENTIONS (E39/E41-pinned, verbatim from probes 26–28):
drop iff grad ≡ 0 ∧ const ≡ 0 on the per-t slice (value-based
at k=0); walk-node LP domain = slice ∩ box; constant wall < 0
⟹ None; lo > hi ⟹ None; k=0: NO domain kill; region (dims) =
LP domain ∩ {matrix ≥ 0}; k=0 dim: any entry const < 0 ⟹
None; k=1 margin = max over domain of kept-min (candidates =
ends + all in-domain pairwise crossings); firing verdicts
from the exact closed forms (the (λ27) dated convention
note: ratio tables are corroboration, not the verdict).

PRE-REGISTERED LAWS (P29-1 … P29-6; tables TS-ordered
(−1/2,−1/4,0,1/4,1/2); J6 = (1+c0)t²; J4 = t(2+c0−t)):

P29-1 THE θ₀ CARRY-OVER [20]: the driver identity at θ₀
      (J6(c0,0) == 0 == J4(c0,0), all four c0) [4]; the
      six-pair cross3 vectors == the frozen census [6]; the
      {B,G}/{B,F} slice-line box-intersections == the D4
      touch points (−2,−2,0)/(−2,−2,−2) with collapse [4];
      the line-level dropped-sets ({B,G} ∅; {B,F} {x3+2})
      [2]; the child θ₀ drop censuses + kept-min c == 2
      (LEAF_G: {x1+2,x2+2}; LEAF_F: {x1+2,x2+2,x3+2}) [4].
P29-2 THE {B,G} BOTH-SIDED TABLE [97]: dims == (1,1,0,1,1)
      at c0 ∈ {2,0}, (0,0,0,0,0) at c0=−1, (None,None,0,
      None,None) at c0=−2 [20]; margins == (1/4,1/16,0,
      1/16,1/4) at c0=2 [m = t²], (1/12,1/48,0,1/48,1/12)
      at c0=0 [m = t²/3], (0,0,0,0,0) at c0=−1, (None,None,
      0,None,None) at c0=−2 [20]; the tent p* == 2J6/3 ∈
      dom [8] ∧ min-at-p* == J6/3 == m [8] at the 8
      alive cells; κ == 2/3 [1] ∧ m == κ·gap (gap = J6/2)
      [8]; the QUIET signature m/t² == (1+c0)/3 [8]; the
      ratio tables |m|/|t| == (1+c0)|t|/3 [8] with the → 0
      signature both sides [4]; the frozen row (dom ==
      (0,0) at the 4 t≠0 [4]; m ≡ 0 == m(θ₀) [4]); the
      dead-dead row (dom None at the 4 t≠0) [4].
P29-3 THE {B,G} CHILD {A,B,G} [106]: the 3×3 solves == the
      points (J6/2−2, J6/2−2, −t) [20]; margins == the table
      (c0=2: 3t²/2; c0=0: t²/2; c0=−1: 2−2t up / 2+t down;
      c0=−2: −t²/2) [20]; dims == (0,0,0,0,0) at c0 ∈
      {2,0,−1}, (None,None,0,None,None) at c0=−2 [20]; the
      firing ratios |m1−2|/|t| == (13/4,61/8,61/8,13/4),
      (15/4,63/8,63/8,15/4), (1,1,2,2), (17/4,65/8,65/8,
      17/4) [16]; m1 == J6/2 at the 8 alive cells (the
      W-jump 2 → J6/2 both sides) [8]; the jump divergence
      ratio(1/4) > ratio(1/2) per side [4]; the FROZEN
      child: m1 == 2−2t up [2] ∧ m1 == 2+t down [2] ∧ the
      SMOOTH flags 1 ≤ ratio ≤ 2 [4] (bounded nonzero —
      first-order both sides, NO jump); the c0=−2 anchors ==
      the frozen p22.LGM_TAB[−2] [5] ∧ p22.LGDIM[−2] [5].
P29-4 THE {B,F} VERTEX ROWS [138]: node dims [20] ∧ margins
      [20] (down dead at every c0 — the co-kill unrescued;
      up: c0 ∈ {2,0} alive, c0=−1 the frozen vertex [0,0],
      c0=−2 dead-dead); the tent at the 4 up-alive cells
      [8]; the child solves [20] ∧ margins [20] ∧ dims
      [20] ∧ ratios [16] (rows: (5,9,61/8,13/4), (5,9,63/8,
      15/4), (5,9,7,3), (5,9,65/8,17/4)); the frozen-vertex
      flags at c0=−1 (dom (0,0) ∧ m == 0 up) [4]; the c0=0
      rows == the frozen D4 anchors p22.LFM_TAB[0] [5] ∧
      p22.LFDIM[0] [5] (the JF = t² = J6 coincidence).
P29-5 THE CHORD LAW (machine face) [27]: domain(BG6) ==
      [0, J6] iff J6 ≥ 0, at all 20 cells [20]; the
      evenness J6(−t) == J6(t) at all four c0 [4]; the D4
      contrast J4(−t) ≠ J4(t) at c0 ∈ {2,−1,0} [3] — the
      two machine faces of the parity forcing.
P29-6 THE CENSUS VERDICTS [7]: (iii) both-sided rigid at
      c0 ∈ {2,0} [2]; (iv) frozen at c0=−1 [1]; (v)
      dead-dead at c0=−2 [1]; (i) the D4 odd driver (J4(t)·
      J4(−t) < 0 at c0 ∈ {2,−1,0}) [1]; (ii) the co-kill
      (all {B,F} down cells None at every c0) [1]; the
      census-complete composite (all five flavor row-shapes
      present in the registered tables) [1].

Total pre-registered checks: 395.

[DATED CORRECTION (2026-11-19, post-run-1): the original
registration header said 451 — an ARITHMETIC SLIP in the
alive-cell count (the "16 alive cells" are 8: 2 c₀ × 4 TSNZ;
the static pre-run audit repeated the same slip). Run 1
exposed it: 395 PASS lines, 0 content failures, the verdict
FAIL only on the count contract — preserved verbatim as
m007_sidefree_probe29-run1-FAILED.txt. NO predicted value
was wrong; the corrected count is 395 (P29-1 [20], P29-2
[97], P29-3 [106], P29-4 [138], P29-5 [27], P29-6 [7]). A
count slip is a code fix per the probe-27/28 precedent, NOT
a design-catch — tally stays TWENTY-TWO — but recorded
honestly as POST-RUN this time (the pre-run audit failed
to catch it).]

HONEST SCOPE (the design draft §5 + addendum 19 Part D):
this probe machine-registers the D6 specimen tables and the
machine faces of the two laws; the laws themselves are
hand-PROVED in addendum 19 (elementary, the sum-slice corner
geometry only); NO claim about D6's walk tree (root,
branch_A, N_F, N_G unregistered), other corner geometries,
other d, or non-sum slices; the frozen D4 tables are used
read-only as anchors at the coincidence cells (c0=−2 {B,G}
child; c0=0 {B,F} child); the (r1)/(r3) census items stay
QUEUED.
"""

import sys
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(0), F(2), F(-1), F(-2))


def J6(c0, t):
    return (1 + c0) * t * t


def J4(c0, t):
    return t * (2 + c0 - t)


# ------------------------------------------------------------------
# node builders (D6; the probe-26/27/28 dict conventions)
# ------------------------------------------------------------------

def BG6(c0, t):
    """Pins {B″,G}: slice x3 = −t, x1+x2 = −4+J6; param p = x1+2."""
    j = J6(c0, t)
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), j), ('4-x2', (F(1),), 4 - j),
               ('x3+2', (F(0),), 2 - t), ('4-x3', (F(0),), 2 + t)],
        matrix=[('A', (F(2),), -j),
                ('F', (F(0),), 2 - 2 * t)],
        entries=[('A', (F(2),), -j),
                 ('F', (F(0),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), j),
                 ('4-x2', (F(1),), 4 - j),
                 ('x3+2', (F(0),), 2 - t),
                 ('4-x3', (F(0),), 2 + t)])


def BF6(c0, t):
    """Pins {B″,F}: slice x3 = t−2, x1+x2 = −4+J6; param p = x1+2."""
    j = J6(c0, t)
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), j), ('4-x2', (F(1),), 4 - j),
               ('x3+2', (F(0),), t), ('4-x3', (F(0),), 4 - t)],
        matrix=[('A', (F(2),), -j),
                ('G', (F(0),), 2 - 2 * t)],
        entries=[('A', (F(2),), -j),
                 ('G', (F(0),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), j),
                 ('4-x2', (F(1),), 4 - j),
                 ('x3+2', (F(0),), t),
                 ('4-x3', (F(0),), 4 - t)])


def LEAFG6(c0, t):
    a = J6(c0, t) / 2
    pt = (a - 2, a - 2, -t)
    return dict(
        k=0, box=[], walls=[], point=pt,
        matrix=[('F', (), 2 - 2 * t)],
        entries=[('F', (), 2 - 2 * t),
                 ('x1+2', (), a), ('x2+2', (), a),
                 ('x3+2', (), 2 - t),
                 ('4-x1', (), 4 - a), ('4-x2', (), 4 - a),
                 ('4-x3', (), 2 + t)])


def LEAFF6(c0, t):
    a = J6(c0, t) / 2
    pt = (a - 2, a - 2, t - 2)
    return dict(
        k=0, box=[], walls=[], point=pt,
        matrix=[('G', (), 2 - 2 * t)],
        entries=[('G', (), 2 - 2 * t),
                 ('x1+2', (), a), ('x2+2', (), a),
                 ('x3+2', (), t),
                 ('4-x1', (), 4 - a), ('4-x2', (), 4 - a),
                 ('4-x3', (), 4 - t)])


# ------------------------------------------------------------------
# engines (the probe-26/27/28 architecture, verbatim conventions)
# ------------------------------------------------------------------

def ev(coeffs, const, p):
    s = const
    for a, x in zip(coeffs, p):
        s = s + a * x
    return s


def dropped(entry):
    _, coeffs, const = entry
    return all(a == 0 for a in coeffs) and const == 0


def solve3(rows, rhs):
    """Exact Gaussian elimination; unique solution or None."""
    M = [list(r) + [v] for r, v in zip(rows, rhs)]
    for col in range(3):
        piv = next((i for i in range(col, 3) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for i in range(3):
            if i != col and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[col])]
    return (M[0][3], M[1][3], M[2][3])


def domain(node):
    k = node['k']
    if k == 0:
        return None
    lo, hi = node['box'][0]
    for (_, coeffs, const) in node['walls']:
        if all(a == 0 for a in coeffs):
            if const < 0:
                return None
        else:
            a = coeffs[0]
            if a > 0:
                lo = max(lo, -const / a)
            else:
                hi = min(hi, -const / a)
    if lo > hi:
        return None
    return (lo, hi)


def margin(node):
    k = node['k']
    kept = [e for e in node['entries'] if not dropped(e)]
    if not kept:
        return None
    if k == 0:
        return min(ev(cf, c, ()) for (_, cf, c) in kept)
    dom = domain(node)
    if dom is None:
        return None
    lo, hi = dom
    cands = {lo, hi}
    for (n1, cf1, c1), (n2, cf2, c2) in combinations(kept, 2):
        if cf1[0] != cf2[0]:
            w = (c2 - c1) / (cf1[0] - cf2[0])
            if lo <= w <= hi:
                cands.add(w)
    return max(min(ev(cf, c, (w,)) for (_, cf, c) in kept)
               for w in cands)


def region_interval(node):
    """k=1: the region as an exact interval (lo, hi) or None."""
    dom = domain(node)
    if dom is None:
        return None
    lo, hi = dom
    for (_, coeffs, const) in node['matrix']:
        a = coeffs[0] if coeffs else F(0)
        if a == 0:
            if const < 0:
                return None
        elif a > 0:
            lo = max(lo, -const / a)
        else:
            hi = min(hi, -const / a)
    if lo > hi:
        return None
    return (lo, hi)


def region_dim(node):
    k = node['k']
    if k == 0:
        for (_, coeffs, const) in node['entries']:
            if const < 0:
                return None
        return 0
    iv = region_interval(node)
    if iv is None:
        return None
    return 0 if iv[0] == iv[1] else 1


# ------------------------------------------------------------------
# the θ₀ machinery (t=0 forms; B″(0) = B₀ — identical to D4)
# ------------------------------------------------------------------

GRAD0 = {'A': (F(1), F(-1), F(0)), 'B': (F(-1), F(-1), F(0)),
         'F': (F(0), F(0), F(1)), 'G': (F(0), F(0), F(-1))}
CONST0 = {'A': F(0), 'B': F(-4), 'F': F(2), 'G': F(0)}
WALLG = {'x1+2': (F(1), F(0), F(0)), 'x2+2': (F(0), F(1), F(0)),
         'x3+2': (F(0), F(0), F(1)),
         '4-x1': (F(-1), F(0), F(0)), '4-x2': (F(0), F(-1), F(0)),
         '4-x3': (F(0), F(0), F(-1))}
WALLC = {k: F(2) for k in WALLG}
WALLNAMES = ('x1+2', 'x2+2', 'x3+2', '4-x1', '4-x2', '4-x3')


def cross3(u, v):
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


def slice_line(n1, n2):
    """(p0, d) for the θ₀ slice; None if degenerate."""
    d = cross3(GRAD0[n1], GRAD0[n2])
    if d == (F(0), F(0), F(0)):
        return None
    for j in range(3):
        o = [i for i in range(3) if i != j]
        a1, b1 = GRAD0[n1][o[0]], GRAD0[n1][o[1]]
        a2, b2 = GRAD0[n2][o[0]], GRAD0[n2][o[1]]
        det = a1 * b2 - b1 * a2
        if det != 0:
            r1, r2 = -CONST0[n1], -CONST0[n2]
            p0 = [F(0), F(0), F(0)]
            p0[o[0]] = (r1 * b2 - b1 * r2) / det
            p0[o[1]] = (a1 * r2 - r1 * a2) / det
            return (tuple(p0), d)
    return None


def box_interval(p0, d):
    lo, hi = None, None
    for i in range(3):
        if d[i] == 0:
            if not (F(-2) <= p0[i] <= F(2)):
                return 'EMPTY'
        else:
            a = (F(-2) - p0[i]) / d[i]
            b = (F(2) - p0[i]) / d[i]
            l, h = (a, b) if a <= b else (b, a)
            lo = l if lo is None else max(lo, l)
            hi = h if hi is None else min(hi, h)
    if lo is None:
        return 'LINE'
    if lo > hi:
        return 'EMPTY'
    return (lo, hi)


def wall_along(w, p0, d):
    alpha = sum(a * b for a, b in zip(WALLG[w], d))
    beta = sum(a * b for a, b in zip(WALLG[w], p0)) + WALLC[w]
    return alpha, beta


def line_dropped(p0, d):
    return frozenset(w for w in WALLNAMES
                     if wall_along(w, p0, d) == (F(0), F(0)))


# ------------------------------------------------------------------
# the pre-registered tables
# ------------------------------------------------------------------

BGM6 = {F(2): (F(1, 4), F(1, 16), 0, F(1, 16), F(1, 4)),
        F(0): (F(1, 12), F(1, 48), 0, F(1, 48), F(1, 12)),
        F(-1): (0, 0, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
BGD6 = {F(2): (1, 1, 0, 1, 1), F(0): (1, 1, 0, 1, 1),
        F(-1): (0, 0, 0, 0, 0), F(-2): (None, None, 0, None, None)}
BFM6 = {F(2): (None, None, 0, F(1, 16), F(1, 4)),
        F(0): (None, None, 0, F(1, 48), F(1, 12)),
        F(-1): (None, None, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
BFD6 = {F(2): (None, None, 0, 1, 1), F(0): (None, None, 0, 1, 1),
        F(-1): (None, None, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
LGM6 = {F(2): (F(3, 8), F(3, 32), 2, F(3, 32), F(3, 8)),
        F(0): (F(1, 8), F(1, 32), 2, F(1, 32), F(1, 8)),
        F(-1): (F(3, 2), F(7, 4), 2, F(3, 2), 1),
        F(-2): (F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8))}
LGD6 = {F(2): (0, 0, 0, 0, 0), F(0): (0, 0, 0, 0, 0),
        F(-1): (0, 0, 0, 0, 0), F(-2): (None, None, 0, None, None)}
LFM6 = {F(2): (F(-1, 2), F(-1, 4), 2, F(3, 32), F(3, 8)),
        F(0): (F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8)),
        F(-1): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
        F(-2): (F(-1, 2), F(-1, 4), 2, F(-1, 32), F(-1, 8))}
LFD6 = {F(2): (None, None, 0, 0, 0), F(0): (None, None, 0, 0, 0),
        F(-1): (None, None, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}

# firing ratios |m1−2|/|t|, TSNZ order (−1/2,−1/4,1/4,1/2)
LGR6 = {F(2): (F(13, 4), F(61, 8), F(61, 8), F(13, 4)),
        F(0): (F(15, 4), F(63, 8), F(63, 8), F(15, 4)),
        F(-1): (1, 1, 2, 2),
        F(-2): (F(17, 4), F(65, 8), F(65, 8), F(17, 4))}
LFR6 = {F(2): (5, 9, F(61, 8), F(13, 4)),
        F(0): (5, 9, F(63, 8), F(15, 4)),
        F(-1): (5, 9, 7, 3),
        F(-2): (5, 9, F(65, 8), F(17, 4))}

ALIVE6 = [(c0, t) for c0 in (F(2), F(0)) for t in TSNZ]      # 8
ALIVE6_UP = [(c0, t) for c0 in (F(2), F(0))
             for t in (F(1, 4), F(1, 2))]                    # 4

PASS = 0
FAIL = 0


def check(law, desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s %s" % (law, desc))
    else:
        FAIL += 1
        print("FAIL %s %s: expected %s got %s"
              % (law, desc, expected, got))


def main():
    print("m007_sidefree_probe29 — the class-extension census (D6, "
          "the no-annihilation single-point node) — run 2 "
          "(registered 2026-11-19, pre-run laws; the count "
          "correction dated in the header, run 1 preserved)")
    import m007_sidefree_probe22 as p22

    mach_BG = {(c0, t): margin(BG6(c0, t)) for c0 in C0S for t in TS}
    dim_BG = {(c0, t): region_dim(BG6(c0, t)) for c0 in C0S for t in TS}
    dom_BG = {(c0, t): domain(BG6(c0, t)) for c0 in C0S for t in TS}
    mach_BF = {(c0, t): margin(BF6(c0, t)) for c0 in C0S for t in TS}
    dim_BF = {(c0, t): region_dim(BF6(c0, t)) for c0 in C0S for t in TS}
    mach_LG = {(c0, t): margin(LEAFG6(c0, t)) for c0 in C0S for t in TS}
    dim_LG = {(c0, t): region_dim(LEAFG6(c0, t)) for c0 in C0S for t in TS}
    mach_LF = {(c0, t): margin(LEAFF6(c0, t)) for c0 in C0S for t in TS}
    dim_LF = {(c0, t): region_dim(LEAFF6(c0, t)) for c0 in C0S for t in TS}

    # ======== P29-1: the θ₀ carry-over [20] ========
    for c0 in C0S:
        check('P29-1', 'driver identity at θ₀ (c0=%s): J6 == 0 == J4'
              % c0, J6(c0, F(0)) == 0 and J4(c0, F(0)) == 0,
              (0, 0), (J6(c0, F(0)), J4(c0, F(0))))
    PAIRS = [('A', 'B'), ('A', 'F'), ('A', 'G'),
             ('B', 'F'), ('B', 'G'), ('F', 'G')]
    X3_EXP = {('A', 'B'): (0, 0, -2), ('A', 'F'): (-1, -1, 0),
              ('A', 'G'): (1, 1, 0), ('B', 'F'): (-1, 1, 0),
              ('B', 'G'): (1, -1, 0), ('F', 'G'): (0, 0, 0)}
    lines = {}
    for pr in PAIRS:
        got = cross3(GRAD0[pr[0]], GRAD0[pr[1]])
        check('P29-1', 'cross3{%s,%s} == %s' % (pr[0], pr[1],
                                                X3_EXP[pr]),
              got == X3_EXP[pr], X3_EXP[pr], got)
        lines[pr] = slice_line(*pr)
    TOUCH = {('B', 'F'): (F(-2), F(-2), F(-2)),
             ('B', 'G'): (F(-2), F(-2), F(0))}
    for pr, pt in TOUCH.items():
        p0, d = lines[pr]
        iv = box_interval(p0, d)
        check('P29-1', 'box{%s,%s} point-collapse' % pr,
              isinstance(iv, tuple) and iv[0] == iv[1], 'collapse', iv)
        p = tuple(p0[i] + iv[0] * d[i] for i in range(3))
        check('P29-1', 'box{%s,%s} == %s' % (pr[0], pr[1], pt),
              p == pt, pt, p)
    check('P29-1', 'line-dropped{B,G} == ∅',
          line_dropped(*lines[('B', 'G')]) == frozenset(), [],
          sorted(line_dropped(*lines[('B', 'G')])))
    check('P29-1', 'line-dropped{B,F} == {x3+2}',
          line_dropped(*lines[('B', 'F')]) == frozenset(('x3+2',)),
          ['x3+2'], sorted(line_dropped(*lines[('B', 'F')])))
    node = LEAFG6(F(0), F(0))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P29-1', 'LEAF_G6 θ₀ drops == {x1+2, x2+2}',
          drp == frozenset(('x1+2', 'x2+2')), ['x1+2', 'x2+2'],
          sorted(drp))
    km = min(ev(cf, c, ()) for (n, cf, c) in node['entries']
             if not dropped((n, cf, c)))
    check('P29-1', 'LEAF_G6 θ₀ kept-min c == 2', km == 2, 2, km)
    node = LEAFF6(F(0), F(0))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P29-1', 'LEAF_F6 θ₀ drops == {x1+2, x2+2, x3+2}',
          drp == frozenset(('x1+2', 'x2+2', 'x3+2')),
          ['x1+2', 'x2+2', 'x3+2'], sorted(drp))
    km = min(ev(cf, c, ()) for (n, cf, c) in node['entries']
             if not dropped((n, cf, c)))
    check('P29-1', 'LEAF_F6 θ₀ kept-min c == 2', km == 2, 2, km)

    # ======== P29-2: the {B,G} both-sided table [137] ========
    for c0 in C0S:
        for t in TS:
            check('P29-2', 'dim{B,G}(c0=%s,t=%s) == table' % (c0, t),
                  dim_BG[(c0, t)] == BGD6[c0][TS.index(t)],
                  BGD6[c0][TS.index(t)], dim_BG[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P29-2', 'm{B,G}(c0=%s,t=%s) == table' % (c0, t),
                  mach_BG[(c0, t)] == BGM6[c0][TS.index(t)],
                  BGM6[c0][TS.index(t)], mach_BG[(c0, t)])
    for (c0, t) in ALIVE6:
        node = BG6(c0, t)
        pstar = F(2) * J6(c0, t) / F(3)
        dom = domain(node)
        check('P29-2', 'p* == 2J/3 ∈ dom (c0=%s,t=%s)' % (c0, t),
              dom[0] <= pstar <= dom[1], True, (pstar, dom))
        kept = [e for e in node['entries'] if not dropped(e)]
        mv = min(ev(cf, c, (pstar,)) for (_, cf, c) in kept)
        check('P29-2', 'min at p* == J/3 == m (c0=%s,t=%s)' % (c0, t),
              mv == J6(c0, t) / 3 == margin(node),
              J6(c0, t) / 3, mv)
    node = BG6(F(0), F(1, 4))
    b_lam = dict((n, cf) for (n, cf, c) in node['entries'])['A'][0]
    b_est = dict((n, cf) for (n, cf, c) in
                  node['entries'])['x2+2'][0]
    kappa = -b_lam * b_est / (b_lam - b_est)
    check('P29-2', 'κ == −b_λ·b_e*/(b_λ−b_e*) == 2/3',
          kappa == F(2, 3), F(2, 3), kappa)
    for (c0, t) in ALIVE6:
        check('P29-2', 'm == κ·gap (gap = J/2) (c0=%s,t=%s)'
              % (c0, t), mach_BG[(c0, t)] == F(2, 3) * (J6(c0, t) / 2),
              F(2, 3) * (J6(c0, t) / 2), mach_BG[(c0, t)])
    for (c0, t) in ALIVE6:
        check('P29-2', 'QUIET: m/t² == (1+c0)/3 (c0=%s,t=%s)'
              % (c0, t), mach_BG[(c0, t)] / (t * t) == (1 + c0) / 3,
              (1 + c0) / 3, mach_BG[(c0, t)] / (t * t))
    for (c0, t) in ALIVE6:
        check('P29-2', 'ratio |m|/|t| == (1+c0)|t|/3 (c0=%s,t=%s)'
              % (c0, t),
              mach_BG[(c0, t)] / abs(t) == (1 + c0) * abs(t) / 3,
              (1 + c0) * abs(t) / 3, mach_BG[(c0, t)] / abs(t))
    for c0 in (F(2), F(0)):
        for tt in ((F(1, 4), F(1, 2)), (F(-1, 4), F(-1, 2))):
            r1 = mach_BG[(c0, tt[0])] / abs(tt[0])
            r2 = mach_BG[(c0, tt[1])] / abs(tt[1])
            check('P29-2', 'the → 0 signature (c0=%s, t=%s..%s)'
                  % (c0, tt[0], tt[1]), r1 < r2, True, (r1, r2))
    for t in TSNZ:
        check('P29-2', 'FROZEN dom == (0,0) (c0=−1, t=%s)' % t,
              dom_BG[(F(-1), t)] == (F(0), F(0)), (F(0), F(0)),
              dom_BG[(F(-1), t)])
        check('P29-2', 'FROZEN m ≡ 0 == m(θ₀) (c0=−1, t=%s)' % t,
              mach_BG[(F(-1), t)] == 0 == mach_BG[(F(-1), F(0))],
              0, mach_BG[(F(-1), t)])
    for t in TSNZ:
        check('P29-2', 'DEAD-DEAD dom None (c0=−2, t=%s)' % t,
              dom_BG[(F(-2), t)] is None, None, dom_BG[(F(-2), t)])

    # ======== P29-3: the {B,G} child {A,B,G} [114] ========
    for c0 in C0S:
        for t in TS:
            rows = [[1, -1, 0], [-1, -1, 0], [0, 0, -1]]
            rhs = [0, 4 - (1 + c0) * t * t, t]
            got = solve3(rows, rhs)
            exp = LEAFG6(c0, t)['point']
            check('P29-3', '{A,B″,G} solve == point (c0=%s,t=%s)'
                  % (c0, t), got == exp, exp, got)
    for c0 in C0S:
        for t in TS:
            check('P29-3', 'm1{A,B″,G} == table (c0=%s,t=%s)'
                  % (c0, t), mach_LG[(c0, t)] == LGM6[c0][TS.index(t)],
                  LGM6[c0][TS.index(t)], mach_LG[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P29-3', 'dim LEAF_G6 == table (c0=%s,t=%s)'
                  % (c0, t), dim_LG[(c0, t)] == LGD6[c0][TS.index(t)],
                  LGD6[c0][TS.index(t)], dim_LG[(c0, t)])
    for c0 in C0S:
        for i, t in enumerate(TSNZ):
            m = mach_LG[(c0, t)]
            r = abs(m - 2) / abs(t)
            check('P29-3', 'LEAF_G6 ratio c0=%s,t=%s == %s'
                  % (c0, t, LGR6[c0][i]), r == LGR6[c0][i],
                  LGR6[c0][i], r)
    for (c0, t) in ALIVE6:
        check('P29-3', 'm1 == J/2 (the W-jump 2 → J/2 both sides) '
              '(c0=%s,t=%s)' % (c0, t),
              mach_LG[(c0, t)] == J6(c0, t) / 2,
              J6(c0, t) / 2, mach_LG[(c0, t)])
    for c0 in (F(2), F(0)):
        for tt in ((F(1, 4), F(1, 2)), (F(-1, 4), F(-1, 2))):
            r1 = abs(mach_LG[(c0, tt[0])] - 2) / abs(tt[0])
            r2 = abs(mach_LG[(c0, tt[1])] - 2) / abs(tt[1])
            check('P29-3', 'W-jump divergence (c0=%s, t=%s..%s)'
                  % (c0, tt[0], tt[1]), r1 > r2, True, (r1, r2))
    for t in (F(1, 4), F(1, 2)):
        check('P29-3', 'FROZEN child m1 == 2−2t up (t=%s)' % t,
              mach_LG[(F(-1), t)] == 2 - 2 * t, 2 - 2 * t,
              mach_LG[(F(-1), t)])
    for t in (F(-1, 2), F(-1, 4)):
        check('P29-3', 'FROZEN child m1 == 2+t down (t=%s)' % t,
              mach_LG[(F(-1), t)] == 2 + t, 2 + t,
              mach_LG[(F(-1), t)])
    for i, t in enumerate(TSNZ):
        r = abs(mach_LG[(F(-1), t)] - 2) / abs(t)
        check('P29-3', 'SMOOTH flags: 1 ≤ ratio ≤ 2 (t=%s)' % t,
              F(1) <= r <= F(2), '1..2', r)
    for t in TS:
        check('P29-3', 'anchor c0=−2 margin == frozen LGM_TAB '
              '(t=%s)' % t,
              mach_LG[(F(-2), t)] == p22.LGM_TAB[F(-2)][t],
              p22.LGM_TAB[F(-2)][t], mach_LG[(F(-2), t)])
    for t in TS:
        check('P29-3', 'anchor c0=−2 dim == frozen LGDIM (t=%s)'
              % t, dim_LG[(F(-2), t)] == p22.LGDIM[F(-2)][t],
              p22.LGDIM[F(-2)][t], dim_LG[(F(-2), t)])

    # ======== P29-4: the {B,F} vertex rows [146] ========
    for c0 in C0S:
        for t in TS:
            check('P29-4', 'dim{B,F}(c0=%s,t=%s) == table' % (c0, t),
                  dim_BF[(c0, t)] == BFD6[c0][TS.index(t)],
                  BFD6[c0][TS.index(t)], dim_BF[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P29-4', 'm{B,F}(c0=%s,t=%s) == table' % (c0, t),
                  mach_BF[(c0, t)] == BFM6[c0][TS.index(t)],
                  BFM6[c0][TS.index(t)], mach_BF[(c0, t)])
    for (c0, t) in ALIVE6_UP:
        node = BF6(c0, t)
        pstar = F(2) * J6(c0, t) / F(3)
        dom = domain(node)
        check('P29-4', 'p* == 2J/3 ∈ dom (c0=%s,t=%s)' % (c0, t),
              dom[0] <= pstar <= dom[1], True, (pstar, dom))
        kept = [e for e in node['entries'] if not dropped(e)]
        mv = min(ev(cf, c, (pstar,)) for (_, cf, c) in kept)
        check('P29-4', 'min at p* == J/3 == m (c0=%s,t=%s)' % (c0, t),
              mv == J6(c0, t) / 3 == margin(node),
              J6(c0, t) / 3, mv)
    for c0 in C0S:
        for t in TS:
            rows = [[1, -1, 0], [-1, -1, 0], [0, 0, 1]]
            rhs = [0, 4 - (1 + c0) * t * t, t - 2]
            got = solve3(rows, rhs)
            exp = LEAFF6(c0, t)['point']
            check('P29-4', '{A,B″,F} solve == point (c0=%s,t=%s)'
                  % (c0, t), got == exp, exp, got)
    for c0 in C0S:
        for t in TS:
            check('P29-4', 'm1{A,B″,F} == table (c0=%s,t=%s)'
                  % (c0, t), mach_LF[(c0, t)] == LFM6[c0][TS.index(t)],
                  LFM6[c0][TS.index(t)], mach_LF[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P29-4', 'dim LEAF_F6 == table (c0=%s,t=%s)'
                  % (c0, t), dim_LF[(c0, t)] == LFD6[c0][TS.index(t)],
                  LFD6[c0][TS.index(t)], dim_LF[(c0, t)])
    for c0 in C0S:
        for i, t in enumerate(TSNZ):
            m = mach_LF[(c0, t)]
            r = abs(m - 2) / abs(t)
            check('P29-4', 'LEAF_F6 ratio c0=%s,t=%s == %s'
                  % (c0, t, LFR6[c0][i]), r == LFR6[c0][i],
                  LFR6[c0][i], r)
    for t in (F(1, 4), F(1, 2)):
        check('P29-4', 'FROZEN VERTEX dom == (0,0) (c0=−1, t=%s)'
              % t, domain(BF6(F(-1), t)) == (F(0), F(0)),
              (F(0), F(0)), domain(BF6(F(-1), t)))
        check('P29-4', 'FROZEN VERTEX m == 0 (c0=−1, t=%s)' % t,
              mach_BF[(F(-1), t)] == 0, 0, mach_BF[(F(-1), t)])
    for t in TS:
        check('P29-4', 'anchor c0=0 margin == frozen LFM_TAB '
              '(t=%s)' % t,
              mach_LF[(F(0), t)] == p22.LFM_TAB[F(0)][t],
              p22.LFM_TAB[F(0)][t], mach_LF[(F(0), t)])
    for t in TS:
        check('P29-4', 'anchor c0=0 dim == frozen LFDIM (t=%s)'
              % t, dim_LF[(F(0), t)] == p22.LFDIM[F(0)][t],
              p22.LFDIM[F(0)][t], dim_LF[(F(0), t)])

    # ======== P29-5: the chord law (machine face) [27] ========
    for c0 in C0S:
        for t in TS:
            j = J6(c0, t)
            exp = (F(0), j) if j >= 0 else None
            check('P29-5', 'chord law: dom == [0,J] iff J ≥ 0 '
                  '(c0=%s,t=%s)' % (c0, t), dom_BG[(c0, t)] == exp,
                  exp, dom_BG[(c0, t)])
    for c0 in C0S:
        ok = all(J6(c0, t) == J6(c0, -t)
                 for t in (F(1, 4), F(1, 2)))
        check('P29-5', 'D6 evenness J6(−t) == J6(t) (c0=%s)' % c0,
              ok, True, [J6(c0, t) for t in (F(1, 4), F(1, 2))])
    for c0 in (F(2), F(-1), F(0)):
        check('P29-5', 'D4 contrast J4(−t) ≠ J4(t) (c0=%s)' % c0,
              J4(c0, F(1, 4)) != J4(c0, F(-1, 4)), True,
              (J4(c0, F(1, 4)), J4(c0, F(-1, 4))))

    # ======== P29-6: the census verdicts [7] ========
    for c0 in (F(2), F(0)):
        ok = all(dom_BG[(c0, t)] is not None for t in TSNZ) and \
            all(mach_BG[(c0, t)] / (t * t) == (1 + c0) / 3
                for t in TSNZ)
        check('P29-6', '(iii) BOTH-SIDED RIGID (c0=%s): alive '
              'both sides ∧ m/t² == (1+c0)/3' % c0, ok, True,
              [mach_BG[(c0, t)] for t in TSNZ])
    ok = all(dom_BG[(F(-1), t)] == (F(0), F(0)) for t in TS) and \
        all(mach_BG[(F(-1), t)] == 0 for t in TS)
    check('P29-6', '(iv) FROZEN (c0=−1): dom (0,0) ∧ m ≡ 0', ok,
          True, [mach_BG[(F(-1), t)] for t in TS])
    ok = all(dom_BG[(F(-2), t)] is None for t in TSNZ)
    check('P29-6', '(v) DEAD-DEAD (c0=−2)', ok, True,
          [dom_BG[(F(-2), t)] for t in TSNZ])
    ok = all(J4(c0, F(1, 4)) * J4(c0, F(-1, 4)) < 0
             for c0 in (F(2), F(-1), F(0)))
    check('P29-6', '(i) the D4 odd driver: J4(t)·J4(−t) < 0 '
          '(one side dead) at c0 ∈ {2,−1,0}', ok, True, None)
    ok = all(mach_BF[(c0, t)] is None
             for c0 in C0S for t in (F(-1, 2), F(-1, 4)))
    check('P29-6', '(ii) the co-kill: {B,F} down None at every '
          'c0 (unrescued by the even driver)', ok, True, None)
    ok = ((1, 1, 0, 1, 1) in [BGD6[c0] for c0 in C0S]) and \
        ((0, 0, 0, 0, 0) in [BGD6[c0] for c0 in C0S]) and \
        ((None, None, 0, None, None) in [BGD6[c0] for c0 in C0S])
    check('P29-6', 'census-complete composite: the (iii)/(iv)/(v) '
          'row-shapes all present in the registered tables', ok,
          True, [BGD6[c0] for c0 in C0S])

    # ------------------ verdict ------------------
    total = PASS + FAIL
    print("")
    if FAIL == 0 and total == 395:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    elif FAIL == 0:
        print("VERDICT: FAIL (0 failures; expected total 395, "
              "got %d)" % total)
    else:
        print("VERDICT: FAIL (%d failures; expected total 395)"
              % FAIL)
    return 0 if (FAIL == 0 and total == 395) else 1


if __name__ == '__main__':
    sys.exit(main())
