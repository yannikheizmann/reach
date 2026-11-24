#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m007_sidefree_probe28.py — PROBE 28 (REGISTERED 2026-11-19, pre-run).

THE OFF-WALK CENSUS — the {B,G}/{B,F} single-point nodes + the
six-pair θ₀ table: machine-registering the DERIVED-HAND items of
addendum 18 ((λ26)) Part C on the FROZEN family D4 (probe 22):

    A  = x1 − x2
    B  = −x1 − x2 − 4 + t(x3+2) + c0·t
    F  = x3 + 2 − t
    G  = −x3 − t

box [−2,2]^3; grid c0 ∈ {0, 2, −1, −2} × t ∈ {−1/2,−1/4,0,1/4,
1/2}; exact Fractions; no randomness; the frozen probe-22
tables imported read-only as cross-check anchors (the
probe-26/27 architecture; NO new family). Hand provenance:
math/notes/M007-probe28-design-draft.md — passes 1–3; the
frozen-anchor verification of ALL 40 LEAF cells; the pass-2
scratch min-slip (9/32 vs 1/4 at c0=2, t=1/4) caught BY THE
ANCHOR — a dated note, NOT a design-catch (tally stays 22). The
independent second hand: E44 (the background subagent) RETURNED
LIVE, 15/15 PASS on the design tables (the builders, domains,
all margin/dims rows, the tent identities + caps, the child
solves + all 40 child-margin cells, the firing ratios, the
six-pair census) — the second consecutive live return after the
eight consecutive silent deaths E34–E42.

THE TWO NODES (class-level k=1 nodes, OFF the registered walk —
no registered walk parent; the addendum-18 (C)-flavor specimens):

  {B,G}: slice x3 = −t, x1+x2 = −4+J (J = t(2+c0−t)); param
         p = x1+2: A = 2p−J, F = 2−2t, x2+2 = J−p; domain
         [0, J]: DOWN DEAD at every c0 (J<0), DEAD-DEAD at
         c0=−2 (J=−t²). NOT-hosted (dropped-set ∅ at every
         grid cell). θ₀ region = the single EDGE point
         (−2,−2,0); closing walls x1+2/x2+2 with OPPOSITE
         slopes; the two rays exit through the two DIFFERENT
         walls (the (λ15)-erratum geometry, in-class).
  {B,F}: slice x3 = t−2, x1+x2 = −4+JF (JF = t(t+c0)); the
         CONSTANT wall x3+2 = t kills DOWN at every c0; up
         dies iff JF<0 (c0 ∈ {−1,−2}). HOSTED ({x3+2}, drops
         at t=0 only). θ₀ region = the single VERTEX point
         (−2,−2,−2); the third vanishing slack hosted.

THE TWO DESIGN-TIME LAWS (both registered here):

  (L1) THE MIRROR LAW: {B,G} == the one-sided N_G (the NGDIM
       dims rows at all four c0 + the NGM up-column J/3 at the
       six up-alive cells); {B,F} == the one-sided N_F (the
       NFDIM rows at all four c0 + the NFM up-column at the
       four up-alive cells) — the same μ3 tie shape 3v = J
       (resp. JF), the same κ = 2/3 and gap J/2 (resp. JF/2)
       on both the {x1=x2} and {x1+x2=−4+J} slices.
  (L2) THE FLAVOR-SPLIT LAW (the (λ7) order note, BOTH flavors
       in-class): at c0=0, {B,G} fires depth-1 FIRST-ORDER
       (gap J/2 = t(2−t)/2; m = κ·gap = J/3, slope 2/3);
       {B,F} is QUIET depth-1 (the RIGID gap JF/2 = t²/2; m =
       t²/3, m/t² = 1/3) and its child LEAF_F fires depth-2
       BOTH sides — the firing ORDER is entirely the GAP order.

CONVENTIONS (E39/E41-pinned, verbatim): drop iff grad ≡ 0 ∧
const ≡ 0 on the per-t slice (value-based at k=0); walk-node LP
domain = slice ∩ box; a constant wall < 0 ⟹ None; k=0: NO
domain kill (margin = kept-min at the pinned point); region
(dims) = LP domain ∩ {matrix rows ≥ 0}; firing = first-order
one-sided departure from m(0) OR unbounded relative slope.
DATED CONVENTION NOTE: the {B,F} c0=2 up cell has an INCREASING
ratio table with a NONZERO limit (2/3) — the ratio-monotonicity
signature is NOT order-equivalent in general; ALL firing
verdicts here are drawn from the exact closed forms, with the
ratio tables as corroboration.

PRE-REGISTERED LAWS (P28-1 … P28-8; J = t(2+c0−t), JF = t(t+c0);
tables TS-ordered (−1/2,−1/4,0,1/4,1/2)):

P28-1 THE SIX-PAIR θ₀ TABLE [32]: cross3 == (0,0,−2), (−1,−1,0),
       (1,1,0), (−1,1,0), (1,−1,0), (0,0,0) over {A,B}/{A,F}/
       {A,G}/{B,F}/{B,G}/{F,G}; box intersections: segments at
       the three A-pairs, the POINT (−2,−2,−2) at {B,F}, the
       POINT (−2,−2,0) at {B,G}, degenerate/EMPTY at {F,G}; the
       LINE-LEVEL dropped-sets: {x1+2,x2+2} / {x3+2} / ∅ /
       {x3+2} / ∅ / n-a (the addendum-18 hostedness census);
       the point-level zero-sets at the two touches (P27-11);
       the exit censuses (two DIFFERENT walls, opposite slopes,
       the hosted x3+2 never an exit wall); the active censuses
       ((A,B,G,F) == (0,0,0,2) etc. + the wall tuples).
P28-2 THE {B,G} TABLE [82]: dims == (None,None,0,1,1) at
       c0 ∈ {2,−1,0}, (None,None,0,None,None) at c0=−2 [20] ∧
       == the frozen NGDIM rows [4]; margins == (None,None,0,
       5/16,7/12), (None,None,0,1/16,1/12), (None,None,0,
       7/48,1/4), (None,None,0,None,None) [20]; domain == (0,J)
       at the six alive cells + (0,0) at θ₀ [7]; the tent:
       p* == 2J/3 ∈ dom [6] ∧ min-at-p* == J/3 == m [6] at the
       six alive cells; the up-column == NGM_TAB (L1) [6];
       ratios |m|/|t| == (2+c0−t)/3 [6], decreasing per c0
       (first-order flags) [3]; down all-None per c0 [4].
P28-3 THE {B,F} TABLE [80]: dims == (None,None,0,1,1) at
       c0 ∈ {2,0}, (None,None,0,None,None) at c0 ∈ {−1,−2} [20]
       ∧ == NFDIM [4]; margins == (None,None,0,3/16,5/12),
       (None,None,0,1/48,1/12), (None,None,0,None,None) ×2 [20];
       dom == (0,JF) [4] ∧ p* == 2JF/3 ∈ dom [4] ∧ min-at-p* ==
       JF/3 == m [4] at the four alive cells; up == NFM_TAB
       (L1) [4]; c0=0 ORDER census: m == t²/3 [2], m/t² == 1/3
       [2], ratios == t/3 == (1/12,1/6) [2], increasing [1],
       QUIET flag [1]; c0=2: m == (t²+2t)/3 [2], ratios ==
       (t+2)/3 == (3/4,5/6) [2], increasing [1], FIRST-ORDER
       flag [1]; dead-dead: JF<0 at the four c0 ∈ {−1,−2} up
       cells [4] + row flags [2].
P28-4 THE (H0)/(H1) CENSUS [19]: the dims rows non-constant at
       every (node, c0) [8]; the defined-margin census (up-only
       where alive; none at the dead-dead cells) [8]; the
       double-annihilation realizations: {B,G}@c0=−2,
       {B,F}@{−1,−2} [3].
P28-5 THE PIN-SET COINCIDENCES [124]: the fresh 3×3 solves ==
       the LEAF builder points at all 20 cells each [40]; the
       child margins == LGM_TAB/LFM_TAB at all 20 each [40];
       the θ₀ drop censuses + kept-min c == 2 both children [4];
       the child dims == LGDIM/LFDIM at all 20 each [40].
P28-6 THE DEPTH-2 FIRING COLUMNS [52]: |m1−2|/|t| == the
       registered tables: LEAF_G: c0=2 (25/4, 81/8, 49/8, 9/4),
       c0=−1 (19/4, 69/8, 61/8, 15/4), c0=0 (21/4, 73/8, 57/8,
       13/4) [== P27-12], c0=−2 (17/4, 65/8, 65/8, 17/4) [==
       P27-9]; LEAF_F: c0=2 (5,9,7,3), c0=−1 (5,9,67/8,17/4),
       c0=0 (5,9,63/8,15/4) [NEW: the quiet {B,F} node's child
       fires BOTH sides], c0=−2 (5,9,71/8,19/4) [== P27-13]
       [32]; the per-side divergence flags ratio(1/4) >
       ratio(1/2) [16]; the LOAD-BEARING flags: {B,F} c0=0 up
       (quiet node), {B,G} c0=−2, {B,F} c0 ∈ {−1,−2} (dead
       nodes) [4].
P28-7 THE FLAVOR-SPLIT LAW (L2) [18]: κ == −b_λ·b_e*/(b_λ−b_e*)
       == 2/3 both nodes [2]; m == κ·gap at all ten alive cells
       [10]; the gap orders: {B,G} c0=0 gap/|t| == (2−t)/2 ≠ 0
       [2]; {B,F} gap/t² == 1/2 [2]; the verdict pair at c0=0:
       {B,G} FIRES depth-1 [1]; {B,F} QUIET depth-1 + child
       fires depth-2 [1].
P28-8 THE CONVENTION NOTES [5]: the {B,F} c0=2 caveat cell
       (increasing ratios ∧ ratio(1/4) == 3/4 ≥ 1/2: the
       monotonicity signature inapplicable, the closed-form
       verdict first-order) [1]; the {B,F} hosted drop at t=0
       only (dropped == {x3+2} at θ₀, ∅ at t=1/4) [2]; the k=0
       no-domain-kill (the LEAF_G down cell: the point
       OUT-OF-BOX ∧ the margin defined == the frozen negative
       value) [2].

Total pre-registered checks: 412.

HONEST SCOPE (the design draft §5): this probe machine-registers
the addendum-18 Part C(c)/(d) DERIVED-HAND items and the two
design-time laws; it does NOT prove new mathematics (the lemma
is PROVED in addendum 18), makes NO walk-tree coverage claim
(the two nodes are off-walk class-level nodes), introduces NO
new family (D4 frozen); the class-extension census item and the
(r1)/(r2) residues stay QUEUED.
"""

import os
import sys
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(0), F(2), F(-1), F(-2))


def J(c0, t):
    return t * (2 + c0 - t)


def JF(c0, t):
    return t * (t + c0)


# ------------------------------------------------------------------
# node builders (D4; the probe-26/27 dict conventions)
#   k        : slice dimension
#   box      : per-param (lo, hi)
#   walls    : [(name, coeffs, const)]  coeffs·p + const >= 0
#   matrix   : the restricted matrix rows (region constraints)
#   entries  : matrix + the restricted box slacks (margin)
#   point    : (k=0) the pinned point, 3-var coordinates
# ------------------------------------------------------------------

def BG(c0, t):
    """Pins {B,G}: slice x3 = −t, x1+x2 = −4+J; param p = x1+2."""
    j = J(c0, t)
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


def BF(c0, t):
    """Pins {B,F}: slice x3 = t−2, x1+x2 = −4+JF; param p = x1+2."""
    jf = JF(c0, t)
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), jf), ('4-x2', (F(1),), 4 - jf),
               ('x3+2', (F(0),), t), ('4-x3', (F(0),), 4 - t)],
        matrix=[('A', (F(2),), -jf),
                ('G', (F(0),), 2 - 2 * t)],
        entries=[('A', (F(2),), -jf),
                 ('G', (F(0),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), jf),
                 ('4-x2', (F(1),), 4 - jf),
                 ('x3+2', (F(0),), t),
                 ('4-x3', (F(0),), 4 - t)])


def LEAFF(c0, t):
    a = JF(c0, t) / 2
    pt = (a - 2, a - 2, t - 2)
    return dict(
        k=0, box=[], walls=[], point=pt,
        matrix=[('G', (), 2 - 2 * t)],
        entries=[('G', (), 2 - 2 * t),
                 ('x1+2', (), a), ('x2+2', (), a),
                 ('x3+2', (), t),
                 ('4-x1', (), 4 - a), ('4-x2', (), 4 - a),
                 ('4-x3', (), 4 - t)])


def LEAFG(c0, t):
    a = J(c0, t) / 2
    pt = (a - 2, a - 2, -t)
    return dict(
        k=0, box=[], walls=[], point=pt,
        matrix=[('F', (), 2 - 2 * t)],
        entries=[('F', (), 2 - 2 * t),
                 ('x1+2', (), a), ('x2+2', (), a),
                 ('x3+2', (), 2 - t),
                 ('4-x1', (), 4 - a), ('4-x2', (), 4 - a),
                 ('4-x3', (), 2 + t)])


# ------------------------------------------------------------------
# engines (the probe-26/27 architecture, verbatim conventions)
# ------------------------------------------------------------------

def ev(coeffs, const, p):
    s = const
    for a, x in zip(coeffs, p):
        s = s + a * x
    return s


def dropped(entry):
    _, coeffs, const = entry
    return all(a == 0 for a in coeffs) and const == 0


def solve2(l1, r1, l2, r2):
    a1, b1 = l1
    a2, b2 = l2
    det = a1 * b2 - b1 * a2
    if det == 0:
        return None
    return ((r1 * b2 - b1 * r2) / det, (a1 * r2 - r1 * a2) / det)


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
# the θ₀ six-pair census machinery (t=0 forms)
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
    """(p0, d) for the θ₀ slice {n1 == 0} ∩ {n2 == 0}; None if degenerate."""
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
    """The θ₀-slice line ∩ box: (lo, hi) in the line parameter, or 'EMPTY'."""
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
    """(alpha, beta): the wall value along the line = alpha*s + beta."""
    alpha = sum(a * b for a, b in zip(WALLG[w], d))
    beta = sum(a * b for a, b in zip(WALLG[w], p0)) + WALLC[w]
    return alpha, beta


def line_dropped(p0, d):
    """The walls ≡ 0 on the WHOLE θ₀-slice line (the line-level census)."""
    return frozenset(w for w in WALLNAMES
                     if wall_along(w, p0, d) == (F(0), F(0)))


def walls_zero_at(pt):
    return frozenset(w for w in WALLNAMES
                     if sum(a * b for a, b in zip(WALLG[w], pt))
                     + WALLC[w] == 0)


def exit_census(p0, d, s_star):
    """The rays from the touch point: (forward, backward, hosted, vanish)."""
    fwd, bwd, hosted, vanish = [], [], [], {}
    for w in WALLNAMES:
        alpha, beta = wall_along(w, p0, d)
        if alpha == 0 and beta == 0:
            hosted.append(w)
        elif alpha * s_star + beta == 0:
            vanish[w] = alpha
            if alpha < 0:
                fwd.append(w)
            else:
                bwd.append(w)
    return fwd, bwd, hosted, vanish


def entry0_values(pt):
    return {n: sum(a * b for a, b in zip(GRAD0[n], pt)) + CONST0[n]
            for n in GRAD0}


def wall_values(pt):
    return tuple(sum(a * b for a, b in zip(WALLG[w], pt)) + WALLC[w]
                for w in WALLNAMES)


# ------------------------------------------------------------------
# the pre-registered tables
# ------------------------------------------------------------------

BGM_EXP = {F(2): (None, None, 0, F(5, 16), F(7, 12)),
           F(-1): (None, None, 0, F(1, 16), F(1, 12)),
           F(0): (None, None, 0, F(7, 48), F(1, 4)),
           F(-2): (None, None, 0, None, None)}
BGD_EXP = {F(2): (None, None, 0, 1, 1), F(-1): (None, None, 0, 1, 1),
           F(0): (None, None, 0, 1, 1), F(-2): (None, None, 0, None, None)}
BFM_EXP = {F(2): (None, None, 0, F(3, 16), F(5, 12)),
           F(0): (None, None, 0, F(1, 48), F(1, 12)),
           F(-1): (None, None, 0, None, None),
           F(-2): (None, None, 0, None, None)}
BFD_EXP = {F(2): (None, None, 0, 1, 1), F(0): (None, None, 0, 1, 1),
           F(-1): (None, None, 0, None, None),
           F(-2): (None, None, 0, None, None)}

# depth-2 firing ratios |m1 − 2|/|t|, TSNZ order (−1/2,−1/4,1/4,1/2)
LGR_EXP = {F(2): (F(25, 4), F(81, 8), F(49, 8), F(9, 4)),
           F(-1): (F(19, 4), F(69, 8), F(61, 8), F(15, 4)),
           F(0): (F(21, 4), F(73, 8), F(57, 8), F(13, 4)),
           F(-2): (F(17, 4), F(65, 8), F(65, 8), F(17, 4))}
LFR_EXP = {F(2): (5, 9, 7, 3),
           F(-1): (5, 9, F(67, 8), F(17, 4)),
           F(0): (5, 9, F(63, 8), F(15, 4)),
           F(-2): (5, 9, F(71, 8), F(19, 4))}

ALIVE_BG = [(c0, t) for c0 in (F(2), F(-1), F(0))
            for t in (F(1, 4), F(1, 2))]
ALIVE_BF = [(c0, t) for c0 in (F(2), F(0))
            for t in (F(1, 4), F(1, 2))]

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
    print("m007_sidefree_probe28 — the off-walk census ({B,G}/{B,F} + "
          "the six-pair θ₀ table) — run 1 (registered 2026-11-19, "
          "pre-run laws)")
    import m007_sidefree_probe22 as p22

    # machine tables
    mach_BG = {(c0, t): margin(BG(c0, t)) for c0 in C0S for t in TS}
    dim_BG = {(c0, t): region_dim(BG(c0, t)) for c0 in C0S for t in TS}
    mach_BF = {(c0, t): margin(BF(c0, t)) for c0 in C0S for t in TS}
    dim_BF = {(c0, t): region_dim(BF(c0, t)) for c0 in C0S for t in TS}
    mach_LG = {(c0, t): margin(LEAFG(c0, t)) for c0 in C0S for t in TS}
    dim_LG = {(c0, t): region_dim(LEAFG(c0, t)) for c0 in C0S for t in TS}
    mach_LF = {(c0, t): margin(LEAFF(c0, t)) for c0 in C0S for t in TS}
    dim_LF = {(c0, t): region_dim(LEAFF(c0, t)) for c0 in C0S for t in TS}

    # ============ P28-1: the six-pair θ₀ table [32] =============
    PAIRS = [('A', 'B'), ('A', 'F'), ('A', 'G'),
             ('B', 'F'), ('B', 'G'), ('F', 'G')]
    X3_EXP = {('A', 'B'): (0, 0, -2), ('A', 'F'): (-1, -1, 0),
              ('A', 'G'): (1, 1, 0), ('B', 'F'): (-1, 1, 0),
              ('B', 'G'): (1, -1, 0), ('F', 'G'): (0, 0, 0)}
    lines = {}
    for pr in PAIRS:
        got = cross3(GRAD0[pr[0]], GRAD0[pr[1]])
        check('P28-1', 'cross3{%s,%s} == %s' % (pr[0], pr[1],
                                                X3_EXP[pr]),
              got == X3_EXP[pr], X3_EXP[pr], got)
        lines[pr] = slice_line(*pr)
    # box intersections: segments [3] + points [4] + degenerate [1]
    for pr in (('A', 'B'), ('A', 'F'), ('A', 'G')):
        iv = box_interval(*lines[pr])
        check('P28-1', 'box{%s,%s} segment' % pr,
              isinstance(iv, tuple) and iv[0] < iv[1], 'segment', iv)
    TOUCH = {('B', 'F'): (F(-2), F(-2), F(-2)),
             ('B', 'G'): (F(-2), F(-2), F(0))}
    touch_s = {}
    for pr, pt in TOUCH.items():
        p0, d = lines[pr]
        iv = box_interval(p0, d)
        ok = isinstance(iv, tuple) and iv[0] == iv[1]
        check('P28-1', 'box{%s,%s} point-collapse' % pr, ok,
              'collapse', iv)
        touch_s[pr] = iv[0]
        p = tuple(p0[i] + iv[0] * d[i] for i in range(3))
        check('P28-1', 'box{%s,%s} == %s' % (pr[0], pr[1], pt),
              p == pt, pt, p)
    check('P28-1', 'slice{F,G} degenerate (∇F0 = −∇G0; empty)',
          lines[('F', 'G')] is None, None, lines[('F', 'G')])
    # the line-level dropped-sets [5]
    DROP_EXP = {('A', 'B'): frozenset(('x1+2', 'x2+2')),
                ('A', 'F'): frozenset(('x3+2',)),
                ('A', 'G'): frozenset(),
                ('B', 'F'): frozenset(('x3+2',)),
                ('B', 'G'): frozenset()}
    for pr, exp in DROP_EXP.items():
        got = line_dropped(*lines[pr])
        check('P28-1', 'dropped{%s,%s} == %s' % (pr[0], pr[1],
                                                  sorted(exp)),
              got == exp, sorted(exp), sorted(got))
    # the point-level zero-sets at the touches [2]
    check('P28-1', 'zero-vals at {B,G} touch == [x1+2, x2+2]',
          walls_zero_at(TOUCH[('B', 'G')]) ==
          frozenset(('x1+2', 'x2+2')), ['x1+2', 'x2+2'],
          sorted(walls_zero_at(TOUCH[('B', 'G')])))
    check('P28-1', 'zero-vals at {B,F} touch == [x1+2, x2+2, x3+2]',
          walls_zero_at(TOUCH[('B', 'F')]) ==
          frozenset(('x1+2', 'x2+2', 'x3+2')),
          ['x1+2', 'x2+2', 'x3+2'],
          sorted(walls_zero_at(TOUCH[('B', 'F')])))
    # the exit censuses [7]
    p0, d = lines[('B', 'G')]
    fwd, bwd, hosted, vanish = exit_census(p0, d, touch_s[('B', 'G')])
    check('P28-1', '{B,G} forward exit wall == x2+2', fwd == ['x2+2'],
          ['x2+2'], fwd)
    check('P28-1', '{B,G} backward exit wall == x1+2', bwd == ['x1+2'],
          ['x1+2'], bwd)
    vs = list(vanish.values())
    check('P28-1', '{B,G} closing walls opposite slopes',
          len(vs) == 2 and vs[0] * vs[1] < 0, 'product < 0', vs)
    p0, d = lines[('B', 'F')]
    fwd, bwd, hosted, vanish = exit_census(p0, d, touch_s[('B', 'F')])
    check('P28-1', '{B,F} forward exit wall == x1+2', fwd == ['x1+2'],
          ['x1+2'], fwd)
    check('P28-1', '{B,F} backward exit wall == x2+2', bwd == ['x2+2'],
          ['x2+2'], bwd)
    vs = list(vanish.values())
    check('P28-1', '{B,F} closing walls opposite slopes',
          len(vs) == 2 and vs[0] * vs[1] < 0, 'product < 0', vs)
    check('P28-1', '{B,F} hosted x3+2 never an exit wall',
          hosted == ['x3+2'], ['x3+2'], hosted)
    # the active censuses [4]
    v = entry0_values(TOUCH[('B', 'G')])
    check('P28-1', '(A,B,G,F) at {B,G} touch == (0,0,0,2)',
          (v['A'], v['B'], v['G'], v['F']) == (0, 0, 0, 2),
          (0, 0, 0, 2), (v['A'], v['B'], v['G'], v['F']))
    check('P28-1', '{B,G} touch walls == (0,0,2,4,4,2)',
          wall_values(TOUCH[('B', 'G')]) == (0, 0, 2, 4, 4, 2),
          (0, 0, 2, 4, 4, 2), wall_values(TOUCH[('B', 'G')]))
    v = entry0_values(TOUCH[('B', 'F')])
    check('P28-1', '(A,B,F,G) at {B,F} touch == (0,0,0,2)',
          (v['A'], v['B'], v['F'], v['G']) == (0, 0, 0, 2),
          (0, 0, 0, 2), (v['A'], v['B'], v['F'], v['G']))
    check('P28-1', '{B,F} touch walls == (0,0,0,4,4,4)',
          wall_values(TOUCH[('B', 'F')]) == (0, 0, 0, 4, 4, 4),
          (0, 0, 0, 4, 4, 4), wall_values(TOUCH[('B', 'F')]))

    # ============ P28-2: the {B,G} table [82] =============
    for c0 in C0S:
        for t in TS:
            check('P28-2', 'dim{B,G}(c0=%s,t=%s) == table' % (c0, t),
                  dim_BG[(c0, t)] == BGD_EXP[c0][TS.index(t)],
                  BGD_EXP[c0][TS.index(t)], dim_BG[(c0, t)])
    for c0 in C0S:
        row = tuple(dim_BG[(c0, t)] for t in TS)
        exp = tuple(p22.NGDIM[c0][t] for t in TS)
        check('P28-2', 'dim{B,G} row c0=%s == frozen NGDIM (L1)' % c0,
              row == exp, exp, row)
    for c0 in C0S:
        for t in TS:
            check('P28-2', 'm{B,G}(c0=%s,t=%s) == table' % (c0, t),
                  mach_BG[(c0, t)] == BGM_EXP[c0][TS.index(t)],
                  BGM_EXP[c0][TS.index(t)], mach_BG[(c0, t)])
    for (c0, t) in ALIVE_BG:
        dom = domain(BG(c0, t))
        check('P28-2', 'dom{B,G}(c0=%s,t=%s) == (0,J)' % (c0, t),
              dom == (F(0), J(c0, t)), (F(0), J(c0, t)), dom)
    check('P28-2', 'dom{B,G}(θ₀) == (0,0)',
          domain(BG(F(0), F(0))) == (F(0), F(0)), (F(0), F(0)),
          domain(BG(F(0), F(0))))
    for (c0, t) in ALIVE_BG:
        node = BG(c0, t)
        pstar = F(2) * J(c0, t) / F(3)
        dom = domain(node)
        check('P28-2', 'p* == 2J/3 ∈ dom (c0=%s,t=%s)' % (c0, t),
              dom[0] <= pstar <= dom[1], True,
              (pstar, dom))
        kept = [e for e in node['entries'] if not dropped(e)]
        mv = min(ev(cf, c, (pstar,)) for (_, cf, c) in kept)
        check('P28-2', 'min at p* == J/3 == m (c0=%s,t=%s)' % (c0, t),
              mv == J(c0, t) / 3 == margin(node),
              J(c0, t) / 3, mv)
    for (c0, t) in ALIVE_BG:
        check('P28-2', 'm{B,G} up == frozen NGM_TAB (L1) '
              '(c0=%s,t=%s)' % (c0, t),
              mach_BG[(c0, t)] == p22.NGM_TAB[c0][t],
              p22.NGM_TAB[c0][t], mach_BG[(c0, t)])
    for (c0, t) in ALIVE_BG:
        m = mach_BG[(c0, t)]
        check('P28-2', 'ratio |m|/|t| == (2+c0−t)/3 (c0=%s,t=%s)'
              % (c0, t), m / abs(t) == (2 + c0 - t) / 3,
              (2 + c0 - t) / 3, m / abs(t))
    for c0 in (F(2), F(-1), F(0)):
        r14 = mach_BG[(c0, F(1, 4))] / F(1, 4)
        r12 = mach_BG[(c0, F(1, 2))] / F(1, 2)
        check('P28-2', 'ratio decreasing c0=%s (first-order)' % c0,
              r14 > r12, True, (r14, r12))
    for c0 in C0S:
        ok = all(mach_BG[(c0, t)] is None
                 for t in (F(-1, 2), F(-1, 4)))
        check('P28-2', 'down all-None (annihilation) c0=%s' % c0,
              ok, True,
              [mach_BG[(c0, t)] for t in (F(-1, 2), F(-1, 4))])

    # ============ P28-3: the {B,F} table [80] =============
    for c0 in C0S:
        for t in TS:
            check('P28-3', 'dim{B,F}(c0=%s,t=%s) == table' % (c0, t),
                  dim_BF[(c0, t)] == BFD_EXP[c0][TS.index(t)],
                  BFD_EXP[c0][TS.index(t)], dim_BF[(c0, t)])
    for c0 in C0S:
        row = tuple(dim_BF[(c0, t)] for t in TS)
        exp = tuple(p22.NFDIM[c0][t] for t in TS)
        check('P28-3', 'dim{B,F} row c0=%s == frozen NFDIM (L1)' % c0,
              row == exp, exp, row)
    for c0 in C0S:
        for t in TS:
            check('P28-3', 'm{B,F}(c0=%s,t=%s) == table' % (c0, t),
                  mach_BF[(c0, t)] == BFM_EXP[c0][TS.index(t)],
                  BFM_EXP[c0][TS.index(t)], mach_BF[(c0, t)])
    for (c0, t) in ALIVE_BF:
        dom = domain(BF(c0, t))
        check('P28-3', 'dom{B,F}(c0=%s,t=%s) == (0,JF)' % (c0, t),
              dom == (F(0), JF(c0, t)), (F(0), JF(c0, t)), dom)
        node = BF(c0, t)
        pstar = F(2) * JF(c0, t) / F(3)
        check('P28-3', 'p* == 2JF/3 ∈ dom (c0=%s,t=%s)' % (c0, t),
              dom[0] <= pstar <= dom[1], True, (pstar, dom))
        kept = [e for e in node['entries'] if not dropped(e)]
        mv = min(ev(cf, c, (pstar,)) for (_, cf, c) in kept)
        check('P28-3', 'min at p* == JF/3 == m (c0=%s,t=%s)' % (c0, t),
              mv == JF(c0, t) / 3 == margin(node),
              JF(c0, t) / 3, mv)
    for (c0, t) in ALIVE_BF:
        check('P28-3', 'm{B,F} up == frozen NFM_TAB (L1) '
              '(c0=%s,t=%s)' % (c0, t),
              mach_BF[(c0, t)] == p22.NFM_TAB[c0][t],
              p22.NFM_TAB[c0][t], mach_BF[(c0, t)])
    # c0=0 ORDER census [8]
    for t in (F(1, 4), F(1, 2)):
        m = mach_BF[(F(0), t)]
        check('P28-3', 'm == t²/3 (c0=0, t=%s)' % t,
              m == t * t / 3, t * t / 3, m)
        check('P28-3', 'm/t² == 1/3 (c0=0, t=%s)' % t,
              m / (t * t) == F(1, 3), F(1, 3), m / (t * t))
        check('P28-3', 'ratio |m|/|t| == t/3 (c0=0, t=%s)' % t,
              m / abs(t) == t / 3, t / 3, m / abs(t))
    r14 = mach_BF[(F(0), F(1, 4))] / F(1, 4)
    r12 = mach_BF[(F(0), F(1, 2))] / F(1, 2)
    check('P28-3', 'ratios increasing c0=0 (the → 0 signature)',
          r12 > r14, True, (r14, r12))
    m14 = mach_BF[(F(0), F(1, 4))]
    check('P28-3', 'QUIET verdict c0=0 (m = t²/3, m/t² == 1/3)',
          m14 == F(1, 48) and m14 / (F(1, 4) * F(1, 4)) == F(1, 3)
          and r12 > r14, True, (m14, r14, r12))
    # c0=2 [6]
    for t in (F(1, 4), F(1, 2)):
        m = mach_BF[(F(2), t)]
        check('P28-3', 'm == (t²+2t)/3 (c0=2, t=%s)' % t,
              m == (t * t + 2 * t) / 3, (t * t + 2 * t) / 3, m)
        check('P28-3', 'ratio |m|/|t| == (t+2)/3 (c0=2, t=%s)' % t,
              m / abs(t) == (t + 2) / 3, (t + 2) / 3, m / abs(t))
    r14 = mach_BF[(F(2), F(1, 4))] / F(1, 4)
    r12 = mach_BF[(F(2), F(1, 2))] / F(1, 2)
    check('P28-3', 'ratios increasing c0=2 (+t/3 correction)',
          r12 > r14, True, (r14, r12))
    m14 = mach_BF[(F(2), F(1, 4))]
    check('P28-3', 'FIRST-ORDER verdict c0=2 (closed-form slope '
          '2/3 ≠ 0)', m14 == (F(1, 16) + F(1, 2)) / 3, F(3, 16), m14)
    # dead-dead [6]
    for c0 in (F(-1), F(-2)):
        for t in (F(1, 4), F(1, 2)):
            check('P28-3', 'JF < 0 kills up (c0=%s, t=%s)' % (c0, t),
                  JF(c0, t) < 0, True, JF(c0, t))
        ok = all(mach_BF[(c0, t)] is None for t in TSNZ)
        check('P28-3', 'dead-dead row c0=%s' % c0, ok, True,
              [mach_BF[(c0, t)] for t in TSNZ])

    # ============ P28-4: the (H0)/(H1) census [19] =============
    for nm, dim_tab in (('B,G', dim_BG), ('B,F', dim_BF)):
        for c0 in C0S:
            row = tuple(dim_tab[(c0, t)] for t in TS)
            check('P28-4', '(H0) dims row non-constant {%s} c0=%s'
                  % (nm, c0), len(set(row)) > 1, True, row)
    for c0 in (F(2), F(-1), F(0)):
        ok = all(mach_BG[(c0, t)] is not None
                 for t in (F(1, 4), F(1, 2)))
        check('P28-4', '{B,G} up-defined c0=%s' % c0, ok, True,
              [mach_BG[(c0, t)] for t in (F(1, 4), F(1, 2))])
    ok = all(mach_BG[(F(-2), t)] is None
             for t in (F(1, 4), F(1, 2)))
    check('P28-4', '{B,G} up-dead at c0=−2', ok, True,
          [mach_BG[(F(-2), t)] for t in (F(1, 4), F(1, 2))])
    for c0 in (F(2), F(0)):
        ok = all(mach_BF[(c0, t)] is not None
                 for t in (F(1, 4), F(1, 2)))
        check('P28-4', '{B,F} up-defined c0=%s' % c0, ok, True,
              [mach_BF[(c0, t)] for t in (F(1, 4), F(1, 2))])
    for c0 in (F(-1), F(-2)):
        ok = all(mach_BF[(c0, t)] is None
                 for t in (F(1, 4), F(1, 2)))
        check('P28-4', '{B,F} up-dead at c0=%s' % c0, ok, True,
              [mach_BF[(c0, t)] for t in (F(1, 4), F(1, 2))])
    ok = all(mach_BG[(F(-2), t)] is None for t in TSNZ)
    check('P28-4', 'double annihilation {B,G}@c0=−2 '
          '(J = −t²)', ok, True,
          [mach_BG[(F(-2), t)] for t in TSNZ])
    for c0 in (F(-1), F(-2)):
        ok = all(mach_BF[(c0, t)] is None for t in TSNZ)
        check('P28-4', 'double annihilation {B,F}@c0=%s' % c0, ok,
              True, [mach_BF[(c0, t)] for t in TSNZ])

    # ============ P28-5: the pin-set coincidences [124] =============
    for c0 in C0S:
        for t in TS:
            rows = [[1, -1, 0], [-1, -1, t], [0, 0, -1]]
            rhs = [0, 4 - 2 * t - c0 * t, t]
            got = solve3(rows, rhs)
            exp = LEAFG(c0, t)['point']
            check('P28-5', '{A,B,G} solve == LEAF_G point '
                  '(c0=%s,t=%s)' % (c0, t), got == exp, exp, got)
    for c0 in C0S:
        for t in TS:
            rows = [[1, -1, 0], [-1, -1, t], [0, 0, 1]]
            rhs = [0, 4 - 2 * t - c0 * t, t - 2]
            got = solve3(rows, rhs)
            exp = LEAFF(c0, t)['point']
            check('P28-5', '{A,B,F} solve == LEAF_F point '
                  '(c0=%s,t=%s)' % (c0, t), got == exp, exp, got)
    for c0 in C0S:
        for t in TS:
            check('P28-5', 'm{A,B,G} == frozen LGM_TAB '
                  '(c0=%s,t=%s)' % (c0, t),
                  mach_LG[(c0, t)] == p22.LGM_TAB[c0][t],
                  p22.LGM_TAB[c0][t], mach_LG[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P28-5', 'm{A,B,F} == frozen LFM_TAB '
                  '(c0=%s,t=%s)' % (c0, t),
                  mach_LF[(c0, t)] == p22.LFM_TAB[c0][t],
                  p22.LFM_TAB[c0][t], mach_LF[(c0, t)])
    # the θ₀ drop censuses + kept-min c == 2 [4]
    node = LEAFG(F(0), F(0))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P28-5', 'LEAF_G θ₀ drops == {x1+2, x2+2}',
          drp == frozenset(('x1+2', 'x2+2')), ['x1+2', 'x2+2'],
          sorted(drp))
    km = min(ev(cf, c, ()) for (n, cf, c) in node['entries']
             if not dropped((n, cf, c)))
    check('P28-5', 'LEAF_G θ₀ kept-min c == 2', km == 2, 2, km)
    node = LEAFF(F(0), F(0))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P28-5', 'LEAF_F θ₀ drops == {x1+2, x2+2, x3+2}',
          drp == frozenset(('x1+2', 'x2+2', 'x3+2')),
          ['x1+2', 'x2+2', 'x3+2'], sorted(drp))
    km = min(ev(cf, c, ()) for (n, cf, c) in node['entries']
             if not dropped((n, cf, c)))
    check('P28-5', 'LEAF_F θ₀ kept-min c == 2', km == 2, 2, km)
    # the child dims == frozen [40]
    for c0 in C0S:
        for t in TS:
            check('P28-5', 'dim LEAF_G == frozen LGDIM '
                  '(c0=%s,t=%s)' % (c0, t),
                  dim_LG[(c0, t)] == p22.LGDIM[c0][t],
                  p22.LGDIM[c0][t], dim_LG[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P28-5', 'dim LEAF_F == frozen LFDIM '
                  '(c0=%s,t=%s)' % (c0, t),
                  dim_LF[(c0, t)] == p22.LFDIM[c0][t],
                  p22.LFDIM[c0][t], dim_LF[(c0, t)])

    # ============ P28-6: the depth-2 firing columns [52] =============
    for c0 in C0S:
        for i, t in enumerate(TSNZ):
            m = mach_LG[(c0, t)]
            r = abs(m - 2) / abs(t)
            check('P28-6', 'LEAF_G ratio c0=%s,t=%s == %s'
                  % (c0, t, LGR_EXP[c0][i]), r == LGR_EXP[c0][i],
                  LGR_EXP[c0][i], r)
    for c0 in C0S:
        for i, t in enumerate(TSNZ):
            m = mach_LF[(c0, t)]
            r = abs(m - 2) / abs(t)
            check('P28-6', 'LEAF_F ratio c0=%s,t=%s == %s'
                  % (c0, t, LFR_EXP[c0][i]), r == LFR_EXP[c0][i],
                  LFR_EXP[c0][i], r)
    for nm, EXP in (('LEAF_G', LGR_EXP), ('LEAF_F', LFR_EXP)):
        for c0 in C0S:
            check('P28-6', '%s down-side divergence c0=%s' % (nm, c0),
                  EXP[c0][1] > EXP[c0][0], True, EXP[c0][:2])
            check('P28-6', '%s up-side divergence c0=%s' % (nm, c0),
                  EXP[c0][2] > EXP[c0][3], True, EXP[c0][2:])
    m14 = mach_BF[(F(0), F(1, 4))]
    check('P28-6', 'LOAD-BEARING {B,F} c0=0: node quiet ∧ child '
          'up ratio 63/8 > 4',
          m14 == F(1, 48) and m14 / (F(1, 16)) == F(1, 3)
          and LFR_EXP[F(0)][2] == F(63, 8) and F(63, 8) > 4,
          True, (m14, LFR_EXP[F(0)][2]))
    ok = all(mach_BG[(F(-2), t)] is None for t in TSNZ)
    check('P28-6', 'LOAD-BEARING {B,G} c0=−2: dead-dead ∧ child '
          'up ratio 65/8 > 4',
          ok and LGR_EXP[F(-2)][2] == F(65, 8) and F(65, 8) > 4,
          True, [mach_BG[(F(-2), t)] for t in TSNZ])
    ok = all(mach_BF[(F(-1), t)] is None for t in TSNZ)
    check('P28-6', 'LOAD-BEARING {B,F} c0=−1: dead-dead ∧ child '
          'up ratio 67/8 > 4',
          ok and LFR_EXP[F(-1)][2] == F(67, 8) and F(67, 8) > 4,
          True, [mach_BF[(F(-1), t)] for t in TSNZ])
    ok = all(mach_BF[(F(-2), t)] is None for t in TSNZ)
    check('P28-6', 'LOAD-BEARING {B,F} c0=−2: dead-dead ∧ child '
          'up ratio 71/8 > 4',
          ok and LFR_EXP[F(-2)][2] == F(71, 8) and F(71, 8) > 4,
          True, [mach_BF[(F(-2), t)] for t in TSNZ])

    # ============ P28-7: the flavor-split law (L2) [18] =============
    for nm, builder in (('B,G', BG), ('B,F', BF)):
        node = builder(F(0), F(1, 4))
        b_lam = dict((n, cf) for (n, cf, c) in
                     node['entries'])['A'][0]
        b_est = dict((n, cf) for (n, cf, c) in
                     node['entries'])['x2+2'][0]
        kappa = -b_lam * b_est / (b_lam - b_est)
        check('P28-7', 'κ{%s} == −b_λ·b_e*/(b_λ−b_e*) == 2/3' % nm,
              kappa == F(2, 3), F(2, 3), kappa)
    for (c0, t) in ALIVE_BG:
        check('P28-7', 'm{B,G} == κ·gap (c0=%s,t=%s)' % (c0, t),
              mach_BG[(c0, t)] == F(2, 3) * (J(c0, t) / 2),
              F(2, 3) * (J(c0, t) / 2), mach_BG[(c0, t)])
    for (c0, t) in ALIVE_BF:
        check('P28-7', 'm{B,F} == κ·gap (c0=%s,t=%s)' % (c0, t),
              mach_BF[(c0, t)] == F(2, 3) * (JF(c0, t) / 2),
              F(2, 3) * (JF(c0, t) / 2), mach_BF[(c0, t)])
    for t in (F(1, 4), F(1, 2)):
        gap = J(F(0), t) / 2
        check('P28-7', '{B,G} gap first-order: gap/|t| == (2−t)/2 '
              '(t=%s)' % t, gap / abs(t) == (2 - t) / 2,
              (2 - t) / 2, gap / abs(t))
    for t in (F(1, 4), F(1, 2)):
        gap = JF(F(0), t) / 2
        check('P28-7', '{B,F} gap rigid: gap/t² == 1/2 (t=%s)' % t,
              gap / (t * t) == F(1, 2), F(1, 2), gap / (t * t))
    m14 = mach_BG[(F(0), F(1, 4))]
    check('P28-7', 'VERDICT {B,G} c0=0 FIRES depth-1 '
          '(slope 2/3, ratio 7/12)',
          m14 == F(7, 48) and m14 / F(1, 4) == F(7, 12)
          and F(7, 12) >= F(1, 2), True, (m14, m14 / F(1, 4)))
    m14 = mach_BF[(F(0), F(1, 4))]
    check('P28-7', 'VERDICT {B,F} c0=0 QUIET depth-1 (m/t² == 1/3) '
          '∧ child fires depth-2 (ratio 63/8)',
          m14 == F(1, 48) and m14 / (F(1, 16)) == F(1, 3)
          and LFR_EXP[F(0)][2] == F(63, 8), True, (m14,))

    # ============ P28-8: the convention notes [5] =============
    r14 = mach_BF[(F(2), F(1, 4))] / F(1, 4)
    r12 = mach_BF[(F(2), F(1, 2))] / F(1, 2)
    check('P28-8', 'the caveat cell: increasing ratios ∧ ratio(1/4) '
          '== 3/4 ≥ 1/2 (signature inapplicable; closed-form verdict '
          'first-order)',
          r12 > r14 and r14 == F(3, 4) and r14 >= F(1, 2), True,
          (r14, r12))
    node = BF(F(0), F(0))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P28-8', '{B,F} hosted drop at θ₀: dropped == {x3+2}',
          drp == frozenset(('x3+2',)), ['x3+2'], sorted(drp))
    node = BF(F(0), F(1, 4))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P28-8', '{B,F} no hosted drop at t=1/4 (dropped == ∅)',
          drp == frozenset(), [], sorted(drp))
    pt = LEAFG(F(0), F(-1, 2))['point']
    m = margin(LEAFG(F(0), F(-1, 2)))
    check('P28-8', 'k=0 no-domain-kill: LEAF_G down point '
          'OUT-OF-BOX (x1 = −21/8 < −2)', pt[0] < F(-2), True, pt[0])
    check('P28-8', 'k=0 no-domain-kill: margin defined == −5/8 '
          '(== frozen)', m == F(-5, 8) and m is not None,
          F(-5, 8), m)

    # ------------------ verdict ------------------
    total = PASS + FAIL
    print("")
    if FAIL == 0 and total == 412:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    elif FAIL == 0:
        print("VERDICT: FAIL (0 failures; expected total 412, "
              "got %d)" % total)
    else:
        print("VERDICT: FAIL (%d failures; expected total 412)"
              % FAIL)
    return 0 if (FAIL == 0 and total == 412) else 1


if __name__ == '__main__':
    sys.exit(main())
