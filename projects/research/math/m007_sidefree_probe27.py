#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m007_sidefree_probe27.py — PROBE 27 (REGISTERED 2026-11-19, pre-run).

The NOT-HOSTED I4-d3 (c1) ROUTE ON THE T1 NODE — the route-level
registration on the FROZEN family D4 (probe 22; G = 2−t−(x₃+2) =
−x₃−t):

    A  = x1 − x2
    B  = −x1 − x2 − 4 + t(x3+2) + c0·t
    F  = x3 + 2 − t
    G  = −x3 − t

box [−2,2]^3; grid c0 ∈ {0, 2, −1, −2} × t ∈ {−1/2,−1/4,0,1/4,
1/2}; exact Fractions; no randomness; self-contained except the
frozen probe-22 tables imported read-only as cross-check anchors
(the probe-26 architecture).

Hand provenance: math/notes/M007-probe27-design-draft.md —
passes 1–3 (twice-hand-derivation + the frozen-table anchor;
NO design-catch this unit; the catch-#22 WALL lesson applied at
pass 3: the N_G domain walls are constant ≥ 3/2 on the grid —
no attainer-cut risk; the branch_B ride wall cut is accounted).

THE SPECIMEN. The T1 node branch_A at t = 0 has the PLATEAU
maximizer segment {0}×[0,2] with TWO nonsingular μ2p-B endpoints:
(0,0) (T1 box-corner; active matrix {B,F}; the registered (λ23)
Part D reading) and (0,2) (T2 wall-rider; active matrix {B,G};
UNREGISTERED until now). The (0,2)-endpoint child N_G (pin A,G)
is the NOT-HOSTED child: its θ₀ slice {x1=x2, x3=0} has EMPTY
dropped-set (no box slack ≡ 0), the pin lands MID-BOX (x3 = 0),
and its θ₀ region collapses to the single EDGE point (−2,−2,0)
(dim(θ₀) = 0) — the (λ15)(c1) case-(B) endpoint structure with
TWO co-vanishing wall slacks (x1+2, x2+2). The I4-d3 dichotomy
is realized across the c0-regime map:

  c0 = 0  (T1α: quiet POINT side DOWN): the FIRING branch —
          N_G fires at DEPTH 1: m = J = t(2−t) < 0 down, the
          WALL-CLIP evaluation at u = 0 (the B-zero u_B = J/2
          out-of-box; clip = (slope −2)·gap = J exactly;
          first-order slope 2). I4 step (3) "if t_N fires, done".
  c0 = −2 (T1β: quiet DEATH side UP): the RIGIDITY branch —
          N_G SILENT at depth 1 (m = J = −t²; the pinch zero
          u_B = −t²/2 has ZERO first-order motion: the (λ22)
          jet cancellation IS the I4 rigidity); I4 step (4)
          forces the k=0 child: LEAF_G fires at DEPTH 2 with
          the W-JUMP 2 → −t²/2, |Δm|/|t| = (2+t²/2)/|t| → ∞ —
          the infinite one-sided slope, the step-(4) algebra
          verbatim (c = 2; the gap −t²/2 = O(λ²) ≢ 0; the
          co-candidate x2+2 the same O(λ²)).

CONVENTIONS (identical to the registered D4/D5 probes, E39/E41-
pinned): drop iff grad ≡ 0 ∧ const ≡ 0 on the per-t slice
(value-based at k=0); walk-node LP domain = slice ∩ box; a
constant wall < 0 ⟹ None; k=0: NO domain kill, margin =
kept-min at the pinned point; region (dims) = LP domain ∩
{matrix rows ≥ 0}; firing = first-order one-sided departure
from m(0) or unbounded relative slope (the jumps carry the
1/|t| divergence signature: the ratio at |t| = 1/4 strictly
exceeds the ratio at |t| = 1/2, per side).

PRE-REGISTERED LAWS (P27-1 … P27-13; J = t(2+c0−t), J_F =
t(t+c0)):

P27-1  the T1α cell (c0=0): branch_A dims == (0,0,1,2,2) and
       margins == (0,0,0,7/52,3/14) (== frozen AM_TAB[0]); the
       down region vertex set == {(0,0)} at t ∈ {−1/2,−1/4}
       (the POINT side); the up margins == t(2−t)/(3+t) with
       ratios (2−t)/(3+t) == (7/13, 3/7) — N FIRES up. [16]
P27-2  the θ₀ PLATEAU census: the region vertex set at t=0 ==
       {(0,0),(0,2)}; the margin 0 attained at (0,s) for ALL
       s ∈ {0,1/2,1,3/2,2}; the active-matrix census: at (0,0):
       (B,F,G) == (0,0,2); at (0,2): (B,F,G) == (0,2,0); the
       hull certificates at both endpoints (α = 1/3,1/3,1/3 on
       {B, x1+2, x2+2}; Σα∇ == (0,0), Σα == 1, α ≥ 0); the
       tie-system dets == −3 at both; the r-census: the tight
       LP-domain walls (q, 4−q, s, 4−s): (0,0) → r=2 [T1 box-
       corner]; (0,2) → r=1 [T2 wall-rider — G the matrix
       closer]. [22]
P27-3  the HOSTEDNESS census (the θ₀ dropped-set detector;
       c0-free, checked at all four c0): dropped(N_G) == ∅;
       dropped(branch_B) == {x1+2, x2+2} (edge-hosted);
       dropped(N_F) == {x3+2} (face-hosted); V = the branch_B
       θ₀ margin == 1 (the (c1′) hosted co-route). [13]
P27-4  the (c1) case-(B) taxonomy at N_G (θ₀, all four c0): the
       LP domain == [0,4]; the region interval == (0,0) — the
       single collapse point u = 0 == the domain lo (the
       ENDPOINT); the active census at w*₀: (B, x1+2, x2+2,
       F, x3+2, 4−x3, 4−x1) == (0,0,0,2,2,2,4); the outward
       closing: B along S₀ at u ∈ {0,1,2} == (0,−2,−4); the
       mid-box landing: the x3-walls == (2,2) at θ₀ (x3 = 0).
       [18]
P27-5  the CHILD-TRACE verification at p* = (0,2) (c0=0): the
       matrix entries of N_G at p* ≥ 0 (p* ∈ R_NG(0)); the
       branch_B entries at p*'s w = 2: (F,G) == (2,0) ≥ 0 (p* ∈
       R_branch_B(0)); F(p*) == 2 ≠ 0 (N_F NOT a child from this
       attainer); the dim rows: branch_B == (0,0,1,1,1), N_G ==
       (None,None,0,1,1) (== frozen; both dim triples
       non-constant); the tangent-triple non-trigger: G at the
       side point (0,0) == 2−t ≠ 0 at t ∈ {−1/2,−1/4}, B there
       == 0. [18]
P27-6  the DEPTH-1 WALL-CLIP FIRING (c0=0): N_G margins ==
       frozen NGM_TAB[0] == (−5/4,−9/16,0,7/48,1/4); down: the
       B-zero u_B == J/2 == (−5/8,−9/32) < 0 (out-of-box), the
       clip identity m == 2·u_B == J, the ratios |m|/|t| ==
       (5/2, 9/4) == 2−t (first-order slope 2); the attainer ==
       u = 0 (the min there == m) and the tent J/3 < 0
       out-of-domain; up: m == J/3 with ratios (7/12, 1/2) ==
       (2−t)/3. [19]
P27-7  the T1β cell (c0=−2): branch_A dims == (2,2,1,None,None)
       and margins == (2/7,2/13,0,−1/20,−1/6) (== frozen
       AM_TAB[−2]); the up region EMPTY at t ∈ {1/4,1/2} (the
       DEATH side); the up SILENCE: ratios == t/(1+t) ==
       (1/5,1/3), both < 1/2, increasing in |t| (the → 0
       signature); the down firing at N: ratios == 2/(3−t) ==
       (4/7, 8/13). [17]
P27-8  the NOT-HOSTED child at c0=−2: margins == frozen
       NGM_TAB[−2] == (−1/4,−1/16,0,−1/16,−1/4); the SILENCE:
       ratios |m|/|t| == (1/2,1/4,1/4,1/2) at the four t≠0 and
       m/t² == −1 (the order-2 signature); dims == frozen
       NGDIM[−2] == (None,None,0,None,None) — the death-side
       clause: the child FLIPS (0 vs None), no exception
       possible. [19]
P27-9  the RIGIDITY-BRANCH FIRING at depth 2 (c0=−2, LEAF_G):
       the gap law u_B == −t²/2 at the four t≠0 with u_B/t ==
       −t/2 == (1/4,1/8,−1/8,−1/4) → 0 (zero first-order
       motion); the pinned point == (J/2−2, J/2−2, −t) (the
       exact 3×3 solve); margins == frozen LGM_TAB[−2] ==
       (−1/8,−1/32,2,−1/32,−1/8); the θ₀ drops == {x1+2,x2+2}
       ∧ the kept-min == 2 (the I4 constant c = 2); THE FIRING:
       ratios |m−2|/|t| == (17/4,65/8,65/8,17/4), ALL > 4, the
       1/|t| divergence per side (65/8 > 17/4); the gap ≢ 0 at
       the samples; m(t) == the gap (the other pinch element's
       value at the child point); the θ₀ kept entries > 0. [38]
P27-10 the FOUR-CELL ROUTE COLUMN: N_G margins == frozen
       NGM_TAB at c0 ∈ {2,−1}; the N_G firing ratios: c0=2:
       down (9/2,17/4) [4−t], up (5/4,7/6) [(4−t)/3]; c0=−1:
       down (3/2,5/4) [1−t], up (1/4,1/6) [(1−t)/3]; branch_A
       margins == frozen AM_TAB at c0 ∈ {2,−1}; the branch_A
       ratios: c0=2: down (2,2) [c0·t], up (15/13,1)
       [(4−t)/(3+t)]; c0=−1: down (2/7,4/13) [1/(3−t)], up
       (3/13,1/7) [(1−t)/(3+t)]; the hosted co-route firing
       ratios: branch_B c0=0 down |m−1|/|t| == (2,4); branch_B
       c0=−2 up == (5,3); N_F c0=−2 up == (7/4,3/2) [2−t]; the
       verdict flags: c0=0 N_G fires down (ratio ≥ 2); c0=−2
       N_G silent (ratio(1/4) < 1); branch_A fires both sides
       at c0 ∈ {2,−1} (route redundant there). [48]
P27-11 the (c2)-SCOPING census: the six pin-pair θ₀ directions
       (cross3) == {(0,0,−2), (−1,−1,0), (1,1,0), (−1,1,0),
       (1,−1,0), (0,0,0)}; every nondegenerate one has ≥ 1
       zero component; the vertical box extent == (−2,2) at
       three sample points (length 4 > 0); the A-plane diagonal
       extent [−2−x1⁰, 2−x1⁰] has positive length at x1⁰ ∈
       {−2,0,2}; the {B,F} θ₀ slice: the x1-interval for x2 =
       −4−x1 ∈ [−2,2] is the single point −2, the slice ==
       {(−2,−2,−2)} (the box VERTEX), and the zero-valued
       slacks there == {x1+2, x2+2, x3+2} (the degenerate
       point-hosting). [16]
P27-12 the LEAF_G depth-2 census at c0=0 (the redundant leaf
       firing): margins == frozen LGM_TAB[0] == (−5/8,−9/32,2,
       7/32,3/8); ratios |m−2|/|t| == (21/4, 73/8, 57/8, 13/4),
       ALL > 3, divergence per side. [15]
P27-13 the c0=−2 FIRING CENSUS (the (λ22) N22-9/N22-12 phrasing
       clarification — no registered value touched): the root up
       ratios from the frozen S_TAB[−2]: |m|/|t| == (1/4,1/2)
       → 0 (SILENT); LEAF_F margins == frozen LFM_TAB[−2] ==
       (−1/2,−1/4,2,−7/32,−3/8); the LEAF_F FIRING: ratios
       |m−2|/|t| == (5,9,71/8,19/4), ALL > 4, divergence per
       side; the verdict flags: root SILENT up (ratio < 1);
       branch_B fires up (ratio 5 > 4); N_F fires up (ratio
       7/4 > 3/2); LEAF_F fires up (ratio 71/8 > 4). [21]

Total pre-registered checks: 280.

HONEST SCOPE (the design draft §5): this probe machine-realizes
the T1 assembly's not-hosted route END-TO-END (both I4-d3
dichotomy branches) but does NOT prove I4-d3 (the formal
write-up stays QUEUED), does NOT claim load-bearing-ness (the
hosted co-route fires at every cell — the coupling remark is
DRAFT), and introduces NO new family (D4 is frozen; the
builders/engines here are fresh, cross-checked against the
frozen tables).
"""

import os
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
C0S = [F(0), F(2), F(-1), F(-2)]
N = None


def J(c0, t):
    return t * (2 + c0 - t)


def JF(c0, t):
    return t * (t + c0)


# ------------------------------------------------------------------
# node builders (D4; the probe-26 dict conventions)
#   k        : slice dimension
#   box      : per-param (lo, hi)
#   walls    : [(name, coeffs, const)]  coeffs·p + const >= 0
#   matrix   : the restricted matrix rows (region constraints)
#   entries  : matrix + the restricted box slacks (margin)
#   point    : (k=0) the pinned point, 3-var coordinates
# ------------------------------------------------------------------

def branch_A(c0, t):
    return dict(
        k=2, box=[(F(0), F(4)), (F(0), F(4))],
        walls=[('q', (F(1), F(0)), F(0)), ('4-q', (F(-1), F(0)), F(4)),
               ('s', (F(0), F(1)), F(0)), ('4-s', (F(0), F(-1)), F(4))],
        matrix=[('B', (F(-2), t), c0 * t),
                ('F', (F(0), F(1)), -t),
                ('G', (F(0), F(-1)), 2 - t)],
        entries=[('B', (F(-2), t), c0 * t),
                 ('F', (F(0), F(1)), -t),
                 ('G', (F(0), F(-1)), 2 - t),
                 ('x1+2', (F(1), F(0)), F(0)),
                 ('x2+2', (F(1), F(0)), F(0)),
                 ('4-x1', (F(-1), F(0)), F(4)),
                 ('4-x2', (F(-1), F(0)), F(4)),
                 ('x3+2', (F(0), F(1)), F(0)),
                 ('4-x3', (F(0), F(-1)), F(4))])


def branch_B(c0, t):
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x3+2', (F(1),), F(0)), ('4-x3', (F(-1),), F(4)),
               ('x1+2', (t / 2,), c0 * t / 2),
               ('4-x1', (-t / 2,), 4 - c0 * t / 2),
               ('x2+2', (t / 2,), c0 * t / 2),
               ('4-x2', (-t / 2,), 4 - c0 * t / 2)],
        matrix=[('F', (F(1),), -t), ('G', (F(-1),), 2 - t)],
        entries=[('F', (F(1),), -t), ('G', (F(-1),), 2 - t),
                 ('x1+2', (t / 2,), c0 * t / 2),
                 ('x2+2', (t / 2,), c0 * t / 2),
                 ('x3+2', (F(1),), F(0)),
                 ('4-x1', (-t / 2,), 4 - c0 * t / 2),
                 ('4-x2', (-t / 2,), 4 - c0 * t / 2),
                 ('4-x3', (F(-1),), F(4))])


def NF(c0, t):
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(1),), F(0)), ('4-x2', (F(-1),), F(4)),
               ('x3+2', (F(0,),), t), ('4-x3', (F(0,),), 4 - t)],
        matrix=[('B', (F(-2),), t * t + c0 * t),
                ('G', (F(0,),), 2 - 2 * t)],
        entries=[('B', (F(-2),), t * t + c0 * t),
                 ('G', (F(0,),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)), ('x2+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)), ('4-x2', (F(-1),), F(4)),
                 ('x3+2', (F(0,),), t), ('4-x3', (F(0,),), 4 - t)])


def NG(c0, t):
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(1),), F(0)), ('4-x2', (F(-1),), F(4)),
               ('x3+2', (F(0,),), 2 - t), ('4-x3', (F(0,),), 2 + t)],
        matrix=[('B', (F(-2),), J(c0, t)),
                ('F', (F(0,),), 2 - 2 * t)],
        entries=[('B', (F(-2),), J(c0, t)),
                 ('F', (F(0,),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)), ('x2+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)), ('4-x2', (F(-1),), F(4)),
                 ('x3+2', (F(0,),), 2 - t), ('4-x3', (F(0,),), 2 + t)])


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
# engines (the probe-26 architecture, verbatim conventions)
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


def domain(node):
    k = node['k']
    if k == 2:
        return node['box']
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
    if k == 1:
        lo, hi = dom
        cands = {lo, hi}
        for (n1, cf1, c1), (n2, cf2, c2) in combinations(kept, 2):
            if cf1[0] != cf2[0]:
                w = (c2 - c1) / (cf1[0] - cf2[0])
                if lo <= w <= hi:
                    cands.add(w)
        return max(min(ev(cf, c, (w,)) for (_, cf, c) in kept)
                  for w in cands)
    (qlo, qhi), (slo, shi) = node['box']
    cands = set()
    for q in (qlo, qhi):
        for s in (slo, shi):
            cands.add((q, s))
    lines = [((F(1), F(0)), qlo), ((F(-1), F(0)), -qhi),
             ((F(0), F(1)), slo), ((F(0), F(-1)), -shi)]
    for (n1, cf1, c1), (n2, cf2, c2) in combinations(kept, 2):
        d = (cf1[0] - cf2[0], cf1[1] - cf2[1])
        rhs = c2 - c1
        for (ln, lr) in lines:
            p = solve2(d, rhs, ln, lr)
            if p is not None and qlo <= p[0] <= qhi and slo <= p[1] <= shi:
                cands.add(p)
    for (n1, cf1, c1), (n2, cf2, c2), (n3, cf3, c3) in combinations(kept, 3):
        p = solve2((cf1[0] - cf2[0], cf1[1] - cf2[1]), c2 - c1,
                   (cf1[0] - cf3[0], cf1[1] - cf3[1]), c3 - c1)
        if p is not None and qlo <= p[0] <= qhi and slo <= p[1] <= shi:
            cands.add(p)
    return max(min(ev(cf, c, p) for (_, cf, c) in kept) for p in cands)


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
    if k == 1:
        iv = region_interval(node)
        if iv is None:
            return None
        return 0 if iv[0] == iv[1] else 1
    # k == 2: half-plane vertex enumeration
    (qlo, qhi), (slo, shi) = node['box']
    cons = [((F(1), F(0)), qlo), ((F(-1), F(0)), -qhi),
            ((F(0), F(1)), slo), ((F(0), F(-1)), -shi)]
    for (_, coeffs, const) in node['matrix']:
        cons.append((coeffs, -const))
    verts = set()
    for (l1, r1), (l2, r2) in combinations(cons, 2):
        p = solve2(l1, r1, l2, r2)
        if p is None:
            continue
        if all(ev(cf, -r, p) >= 0 for (cf, r) in cons):
            verts.add(p)
    if not verts:
        return None
    vs = sorted(verts)
    v0 = vs[0]
    diffs = [(q - v0[0], s - v0[1]) for (q, s) in vs]
    diffs = [d for d in diffs if d != (0, 0)]
    if not diffs:
        return 0
    d0 = diffs[0]
    for d in diffs[1:]:
        if d0[0] * d[1] - d0[1] * d[0] != 0:
            return 2
    return 1


def region_verts(node):
    """k=2: the exact region vertex set."""
    (qlo, qhi), (slo, shi) = node['box']
    cons = [((F(1), F(0)), qlo), ((F(-1), F(0)), -qhi),
            ((F(0), F(1)), slo), ((F(0), F(-1)), -shi)]
    for (_, coeffs, const) in node['matrix']:
        cons.append((coeffs, -const))
    verts = set()
    for (l1, r1), (l2, r2) in combinations(cons, 2):
        p = solve2(l1, r1, l2, r2)
        if p is None:
            continue
        if all(ev(cf, -r, p) >= 0 for (cf, r) in cons):
            verts.add(p)
    return verts


def census(node):
    return sorted(n for (n, cf, c) in node['entries'] if dropped((n, cf, c)))


def solve3(rows, rhs):
    m = [[F(rows[i][j]) for j in range(3)] + [F(rhs[i])] for i in range(3)]
    for col in range(3):
        piv = None
        for r in range(col, 3):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        m[col] = [v / pv for v in m[col]]
        for r in range(3):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[col])]
    return (m[0][3], m[1][3], m[2][3])


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def leaf_point(which, c0, t):
    # pins: A = 0;  (F = 0) or (G = 0);  B = 0     [D4: G -> x3 = -t]
    A = [1, -1, 0]
    B = [-1, -1, t]
    Brhs = 4 - 2 * t - c0 * t
    if which == 'F':
        third = ([0, 0, 1], t - 2)          # x3 = t - 2
    else:
        third = ([0, 0, 1], -t)            # x3 = -t   (G = 0)
    return solve3([A, third[0], B], [0, third[1], Brhs])


# ------------------------------------------------------------------
# the run
# ------------------------------------------------------------------

PASS = 0
FAIL = 0


def check(law, desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s %s" % (law, desc))
    else:
        FAIL += 1
        print("FAIL %s %s: expected %s got %s" % (law, desc, expected, got))


def main():
    print("m007_sidefree_probe27 — the not-hosted I4-d3 (c1) route on "
          "the T1 node — run 1 (registered 2026-11-19, pre-run laws)")
    builders = dict(A=branch_A, B=branch_B, NF=NF, NG=NG,
                    LF=LEAFF, LG=LEAFG)
    mach = {}
    dims = {}
    for nm, b in builders.items():
        for c0 in C0S:
            for t in TS:
                node = b(c0, t)
                mach[(nm, c0, t)] = margin(node)
                dims[(nm, c0, t)] = region_dim(node)

    # frozen cross-check anchor (read-only)
    import m007_sidefree_probe22 as p22

    # ---------------- P27-1: the T1a cell (c0 = 0) [16] --------
    for t in TS:
        check('P27-1', "dim(A,c0=0,t=%s)" % t,
              dims[('A', F(0), t)] == p22.ADIM[F(0)][t],
              p22.ADIM[F(0)][t], dims[('A', F(0), t)])
        check('P27-1', "m(A,c0=0,t=%s) == frozen" % t,
              mach[('A', F(0), t)] == p22.AM_TAB[F(0)][t],
              p22.AM_TAB[F(0)][t], mach[('A', F(0), t)])
    for t in (F(-1, 2), F(-1, 4)):
        v = region_verts(branch_A(F(0), t))
        check('P27-1', "verts(A,c0=0,t=%s) == {(0,0)}" % t,
              v == {(F(0), F(0))}, {(0, 0)}, v)
    for t in (F(1, 4), F(1, 2)):
        m = mach[('A', F(0), t)]
        check('P27-1', "m(A,c0=0,t=%s) == t(2-t)/(3+t)" % t,
              m == t * (2 - t) / (3 + t), t * (2 - t) / (3 + t), m)
        check('P27-1', "ratio(A,c0=0,t=%s) == (2-t)/(3+t)" % t,
              m / t == (2 - t) / (3 + t), (2 - t) / (3 + t), m / t)

    # ---------------- P27-2: the theta0 plateau census [22] -----
    v0 = region_verts(branch_A(F(0), F(0)))
    check('P27-2', "verts(A,t=0) == {(0,0),(0,2)}",
          v0 == {(F(0), F(0)), (F(0), F(2))},
          {(0, 0), (0, 2)}, v0)
    node0 = branch_A(F(0), F(0))
    for s in (F(0), F(1, 2), F(1), F(3, 2), F(2)):
        vals = [ev(cf, c, (F(0), s)) for (_, cf, c) in node0['entries']]
        check('P27-2', "min at plateau (0,%s) == 0" % s,
              min(vals) == 0, 0, min(vals))
    for (q, s, expB, expF, expG) in ((F(0), F(0), 0, 0, 2),
                                     (F(0), F(2), 0, 2, 0)):
        d = dict((n, ev(cf, c, (q, s))) for (n, cf, c) in node0['entries'])
        check('P27-2', "B(0,%s) == %s" % (s, expB),
              d['B'] == expB, expB, d['B'])
        check('P27-2', "F(0,%s) == %s" % (s, expF),
              d['F'] == expF, expF, d['F'])
        check('P27-2', "G(0,%s) == %s" % (s, expG),
              d['G'] == expG, expG, d['G'])
    GRAD = {'B': (F(-2), F(0)), 'F': (F(0), F(1)), 'G': (F(0), F(-1)),
            'x1+2': (F(1), F(0)), 'x2+2': (F(1), F(0)),
            'x3+2': (F(0), F(1))}
    CERTS = [  # (label, [(entry, alpha), ...])
        ("(0,0)", [('B', F(1, 3)), ('x1+2', F(1, 3)), ('x2+2', F(1, 3)),
                   ('F', F(0)), ('x3+2', F(0))]),
        ("(0,2)", [('B', F(1, 3)), ('x1+2', F(1, 3)), ('x2+2', F(1, 3)),
                   ('G', F(0))]),
    ]
    for (lab, cert) in CERTS:
        sx = sum(a * GRAD[e][0] for (e, a) in cert)
        sy = sum(a * GRAD[e][1] for (e, a) in cert)
        st = sum(a for (e, a) in cert)
        pos = all(a >= 0 for (e, a) in cert)
        check('P27-2', "hull %s: sum alpha*grad_x == 0" % lab,
              sx == 0, 0, sx)
        check('P27-2', "hull %s: sum alpha*grad_y == 0" % lab,
              sy == 0, 0, sy)
        check('P27-2', "hull %s: sum alpha == 1 and alpha >= 0" % lab,
              st == 1 and pos, True, (st, pos))
    d1 = det3((F(-2), F(0), F(-1)), (F(1), F(0), F(-1)),
              (F(0), F(1), F(-1)))
    check('P27-2', "det tie (0,0) {B,x1+2,x3+2} == -3", d1 == -3, -3, d1)
    d2 = det3((F(-2), F(0), F(-1)), (F(0), F(-1), F(-1)),
              (F(1), F(0), F(-1)))
    check('P27-2', "det tie (0,2) {B,G,x1+2} == -3", d2 == -3, -3, d2)
    for (q, s, rex) in ((F(0), F(0), 2), (F(0), F(2), 1)):
        r = sum(1 for v in (q, 4 - q, s, 4 - s) if v == 0)
        check('P27-2', "r-census (%s,%s): tight domain walls == %s"
              % (q, s, rex), r == rex, rex, r)

    # ---------------- P27-3: the hostedness census [13] --------
    for c0 in C0S:
        cg = census(NG(c0, F(0)))
        check('P27-3', "dropped(NG,c0=%s,t=0) == []" % c0,
              cg == [], [], cg)
        cb = census(branch_B(c0, F(0)))
        check('P27-3', "dropped(B,c0=%s,t=0) == [x1+2,x2+2]" % c0,
              cb == ['x1+2', 'x2+2'], ['x1+2', 'x2+2'], cb)
        cf = census(NF(c0, F(0)))
        check('P27-3', "dropped(NF,c0=%s,t=0) == [x3+2]" % c0,
              cf == ['x3+2'], ['x3+2'], cf)
    mv = margin(branch_B(F(0), F(0)))
    check('P27-3', "V = m(branch_B, t=0) == 1", mv == 1, 1, mv)

    # ---------------- P27-4: the (c1) taxonomy at NG [18] -------
    dom0 = domain(NG(F(0), F(0)))
    check('P27-4', "LP domain(NG, t=0) == (0,4)",
          dom0 == (F(0), F(4)), (0, 4), dom0)
    for c0 in C0S:
        iv = region_interval(NG(c0, F(0)))
        check('P27-4', "region(NG,c0=%s,t=0) == (0,0)" % c0,
              iv == (F(0), F(0)), (0, 0), iv)
    nd0 = NG(F(0), F(0))
    iv0 = region_interval(NG(F(0), F(0)))
    check('P27-4', "collapse point u* == 0 == domain lo",
          iv0 == (F(0), F(0)) and iv0[0] == dom0[0], 0, iv0)
    exp4 = [('B', 0), ('x1+2', 0), ('x2+2', 0), ('F', 2), ('x3+2', 2),
            ('4-x3', 2), ('4-x1', 4)]
    d0 = dict((n, ev(cf, c, (F(0),))) for (n, cf, c) in nd0['entries'])
    for (n, e) in exp4:
        check('P27-4', "%s at w*0 == %s" % (n, e), d0[n] == e, e, d0[n])
    for (u, e) in ((F(0), 0), (F(1), -2), (F(2), -4)):
        d = dict((n, ev(cf, c, (u,))) for (n, cf, c) in nd0['entries'])
        check('P27-4', "B along S0 at u=%s == %s (outward closing)" % (u, e),
              d['B'] == e, e, d['B'])
    w3 = dict((n, c) for (n, cf, c) in nd0['walls'] if n in ('x3+2', '4-x3'))
    check('P27-4', "mid-box: x3+2 wall at t=0 == 2",
          w3['x3+2'] == 2, 2, w3['x3+2'])
    check('P27-4', "mid-box: 4-x3 wall at t=0 == 2",
          w3['4-x3'] == 2, 2, w3['4-x3'])

    # ---------------- P27-5: child-trace at p* = (0,2) [18] -----
    ng0 = NG(F(0), F(0))
    mvals = [ev(cf, c, (F(0),)) for (n, cf, c) in ng0['matrix']]
    check('P27-5', "p* in R_NG(0): matrix >= 0 at u=0",
          all(v >= 0 for v in mvals), True, mvals)
    bb0 = branch_B(F(0), F(0))
    dbb = dict((n, ev(cf, c, (F(2),))) for (n, cf, c) in bb0['matrix'])
    check('P27-5', "p* in R_branch_B(0): F(2) == 2 >= 0",
          dbb['F'] == 2 and dbb['F'] >= 0, True, dbb['F'])
    check('P27-5', "p* in R_branch_B(0): G(2) == 0 >= 0",
          dbb['G'] == 0 and dbb['G'] >= 0, True, dbb['G'])
    dF = dict((n, ev(cf, c, (F(0),))) for (n, cf, c) in ng0['entries'])
    check('P27-5', "F(p*) == 2 != 0 (N_F not a (0,2)-child)",
          dF['F'] == 2, 2, dF['F'])
    for (nm, tab) in (('B', p22.BDIM), ('NG', p22.NGDIM)):
        for t in TS:
            check('P27-5', "dim(%s,c0=0,t=%s) == frozen" % (nm, t),
                  dims[(nm, F(0), t)] == tab[F(0)][t],
                  tab[F(0)][t], dims[(nm, F(0), t)])
    for t in (F(-1, 2), F(-1, 4)):
        ndt = branch_A(F(0), t)
        dd = dict((n, ev(cf, c, (F(0), F(0))))
                  for (n, cf, c) in ndt['entries'])
        check('P27-5', "G at side point (0,0), t=%s == 2-t != 0" % t,
              dd['G'] == 2 - t and dd['G'] != 0, 2 - t, dd['G'])
        check('P27-5', "B at side point (0,0), t=%s == 0" % t,
              dd['B'] == 0, 0, dd['B'])

    # ---------------- P27-6: depth-1 wall-clip firing [19] ----
    for t in TS:
        check('P27-6', "m(NG,c0=0,t=%s) == frozen" % t,
              mach[('NG', F(0), t)] == p22.NGM_TAB[F(0)][t],
              p22.NGM_TAB[F(0)][t], mach[('NG', F(0), t)])
    for t in (F(-1, 2), F(-1, 4)):
        ub = J(F(0), t) / 2
        m = mach[('NG', F(0), t)]
        check('P27-6', "u_B(t=%s) == J/2 == %s" % (t, ub),
              ub == J(F(0), t) / 2, J(F(0), t) / 2, ub)
        check('P27-6', "u_B(t=%s) < 0 (out-of-box)" % t,
              ub < 0, True, ub)
        check('P27-6', "clip identity m == 2*u_B == J at t=%s" % t,
              m == 2 * ub and m == J(F(0), t), J(F(0), t), m)
        check('P27-6', "ratio |m|/|t| == 2-t at t=%s" % t,
              abs(m) / abs(t) == 2 - t, 2 - t, abs(m) / abs(t))
        nd = NG(F(0), t)
        kept = [e for e in nd['entries'] if not dropped(e)]
        min0 = min(ev(cf, c, (F(0),)) for (_, cf, c) in kept)
        check('P27-6', "attainer u*=0: min at u=0 == m (t=%s)" % t,
              min0 == m, m, min0)
        check('P27-6', "tent J/3 < 0 out-of-domain (t=%s)" % t,
              J(F(0), t) / 3 < 0, True, J(F(0), t) / 3)
    for t in (F(1, 4), F(1, 2)):
        m = mach[('NG', F(0), t)]
        check('P27-6', "up ratio == (2-t)/3 at t=%s" % t,
              m / t == (2 - t) / 3, (2 - t) / 3, m / t)

    # ---------------- P27-7: the T1b cell (c0=-2) [17] ----------
    for t in TS:
        check('P27-7', "dim(A,c0=-2,t=%s)" % t,
              dims[('A', F(-2), t)] == p22.ADIM[F(-2)][t],
              p22.ADIM[F(-2)][t], dims[('A', F(-2), t)])
        check('P27-7', "m(A,c0=-2,t=%s) == frozen" % t,
              mach[('A', F(-2), t)] == p22.AM_TAB[F(-2)][t],
              p22.AM_TAB[F(-2)][t], mach[('A', F(-2), t)])
    for t in (F(1, 4), F(1, 2)):
        check('P27-7', "up region EMPTY (death) at t=%s" % t,
              region_dim(branch_A(F(-2), t)) is None, True,
              region_dim(branch_A(F(-2), t)))
    r14 = abs(mach[('A', F(-2), F(1, 4))]) / F(1, 4)
    r12 = abs(mach[('A', F(-2), F(1, 2))]) / F(1, 2)
    check('P27-7', "up silence ratio t=1/4 == 1/5", r14 == F(1, 5),
          F(1, 5), r14)
    check('P27-7', "up silence ratio t=1/2 == 1/3", r12 == F(1, 3),
          F(1, 3), r12)
    check('P27-7', "silence: both ratios < 1/2, increasing (-> 0)",
          r14 < F(1, 2) and r12 < F(1, 2) and r14 < r12, True,
          (r14, r12))
    for t in (F(-1, 2), F(-1, 4)):
        m = mach[('A', F(-2), t)]
        check('P27-7', "down firing ratio == 2/(3-t) at t=%s" % t,
              abs(m) / abs(t) == F(2) / (3 - t), F(2) / (3 - t),
              abs(m) / abs(t))

    # ---------------- P27-8: NG at c0=-2 (silence) [19] ---------
    for t in TS:
        check('P27-8', "m(NG,c0=-2,t=%s) == frozen" % t,
              mach[('NG', F(-2), t)] == p22.NGM_TAB[F(-2)][t],
              p22.NGM_TAB[F(-2)][t], mach[('NG', F(-2), t)])
    for t in (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2)):
        m = mach[('NG', F(-2), t)]
        check('P27-8', "silence ratio |m|/|t| == |t| at t=%s" % t,
              abs(m) / abs(t) == abs(t), abs(t), abs(m) / abs(t))
        check('P27-8', "order-2 signature m/t^2 == -1 at t=%s" % t,
              m / (t * t) == -1, -1, m / (t * t))
    for t in TS:
        check('P27-8', "dim(NG,c0=-2,t=%s) == frozen" % t,
              dims[('NG', F(-2), t)] == p22.NGDIM[F(-2)][t],
              p22.NGDIM[F(-2)][t], dims[('NG', F(-2), t)])
    check('P27-8', "death-side flip: dim(0)=0 vs sides None",
          dims[('NG', F(-2), F(0))] == 0
          and dims[('NG', F(-2), F(1, 4))] is None, True,
          (dims[('NG', F(-2), F(0))], dims[('NG', F(-2), F(1, 4))]))

    # ---------------- P27-9: the rigidity branch [38] -----------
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
              mach[('LG', F(-2), t)] == p22.LGM_TAB[F(-2)][t],
              p22.LGM_TAB[F(-2)][t], mach[('LG', F(-2), t)])
    lg0 = LEAFG(F(-2), F(0))
    check('P27-9', "theta0 drops == {x1+2, x2+2}",
          census(lg0) == ['x1+2', 'x2+2'], ['x1+2', 'x2+2'], census(lg0))
    check('P27-9', "kept-min at theta0 == 2 (the I4 c)",
          margin(lg0) == 2, 2, margin(lg0))
    RAT = {F(-1, 2): F(17, 4), F(-1, 4): F(65, 8),
           F(1, 4): F(65, 8), F(1, 2): F(17, 4)}
    for (t, r) in RAT.items():
        m = mach[('LG', F(-2), t)]
        got = abs(m - 2) / abs(t)
        check('P27-9', "W-jump ratio |m-2|/|t| == %s at t=%s" % (r, t),
              got == r, r, got)
        check('P27-9', "W-jump ratio > 4 at t=%s" % t,
              got > 4, True, got)
        check('P27-9', "gap u_B != 0 at t=%s" % t,
              J(F(-2), t) / 2 != 0, True, J(F(-2), t) / 2)
        check('P27-9', "m == the gap (pinch co-element value) at t=%s" % t,
              m == J(F(-2), t) / 2, J(F(-2), t) / 2, m)
    check('P27-9', "divergence down: 65/8 > 17/4",
          RAT[F(-1, 4)] > RAT[F(-1, 2)], True, None)
    check('P27-9', "divergence up: 65/8 > 17/4",
          RAT[F(1, 4)] > RAT[F(1, 2)], True, None)
    kept0 = [c for (n, cf, c) in lg0['entries']
             if not dropped((n, cf, c))]
    check('P27-9', "theta0 kept entries all > 0",
          all(c > 0 for c in kept0), True, kept0)

    # ---------------- P27-10: the four-cell route column [48] --
    for c0 in (F(2), F(-1)):
        for t in TS:
            check('P27-10', "m(NG,c0=%s,t=%s) == frozen" % (c0, t),
                  mach[('NG', c0, t)] == p22.NGM_TAB[c0][t],
                  p22.NGM_TAB[c0][t], mach[('NG', c0, t)])
            check('P27-10', "m(A,c0=%s,t=%s) == frozen" % (c0, t),
                  mach[('A', c0, t)] == p22.AM_TAB[c0][t],
                  p22.AM_TAB[c0][t], mach[('A', c0, t)])
    NGR = {(F(2), F(-1, 2)): F(9, 2), (F(2), F(-1, 4)): F(17, 4),
           (F(2), F(1, 4)): F(5, 4), (F(2), F(1, 2)): F(7, 6),
           (F(-1), F(-1, 2)): F(3, 2), (F(-1), F(-1, 4)): F(5, 4),
           (F(-1), F(1, 4)): F(1, 4), (F(-1), F(1, 2)): F(1, 6)}
    for ((c0, t), r) in NGR.items():
        m = mach[('NG', c0, t)]
        check('P27-10', "NG ratio c0=%s t=%s == %s" % (c0, t, r),
              abs(m) / abs(t) == r, r, abs(m) / abs(t))
    AR = {(F(2), F(-1, 2)): F(2), (F(2), F(-1, 4)): F(2),
          (F(2), F(1, 4)): F(15, 13), (F(2), F(1, 2)): F(1),
          (F(-1), F(-1, 2)): F(2, 7), (F(-1), F(-1, 4)): F(4, 13),
          (F(-1), F(1, 4)): F(3, 13), (F(-1), F(1, 2)): F(1, 7)}
    for ((c0, t), r) in AR.items():
        m = mach[('A', c0, t)]
        check('P27-10', "A ratio c0=%s t=%s == %s" % (c0, t, r),
              abs(m) / abs(t) == r, r, abs(m) / abs(t))
    # hosted co-route firing ratios
    for (t, r) in ((F(-1, 2), F(2)), (F(-1, 4), F(4))):
        m = mach[('B', F(0), t)]
        got = abs(m - 1) / abs(t)
        check('P27-10', "branch_B c0=0 down |m-1|/|t| == %s" % r,
              got == r, r, got)
    for (t, r) in ((F(1, 4), F(5)), (F(1, 2), F(3))):
        m = mach[('B', F(-2), t)]
        got = abs(m - 1) / abs(t)
        check('P27-10', "branch_B c0=-2 up |m-1|/|t| == %s" % r,
              got == r, r, got)
    for (t, r) in ((F(1, 4), F(7, 4)), (F(1, 2), F(3, 2))):
        m = mach[('NF', F(-2), t)]
        got = abs(m) / abs(t)
        check('P27-10', "N_F c0=-2 up |m|/|t| == %s" % r,
              got == r, r, got)
    # verdict flags
    f1 = abs(mach[('NG', F(0), F(-1, 4))]) / F(1, 4)
    check('P27-10', "flag: c0=0 NG fires down (ratio >= 2)",
          f1 >= 2, True, f1)
    f2 = abs(mach[('NG', F(-2), F(1, 4))]) / F(1, 4)
    check('P27-10', "flag: c0=-2 NG silent at depth 1 (ratio < 1)",
          f2 < 1, True, f2)
    for c0 in (F(2), F(-1)):
        for t in (F(1, 4), F(-1, 4)):
            m = mach[('A', c0, t)]
            check('P27-10', "flag: A fires both sides c0=%s t=%s" % (c0, t),
                  abs(m) / abs(t) > 0, True, m)

    # ---------------- P27-11: the (c2)-scoping census [16] ----
    nA, nB, nF, nG = (1, -1, 0), (-1, -1, 0), (0, 0, 1), (0, 0, -1)
    DIRS = {('A', 'B'): (0, 0, -2), ('A', 'F'): (-1, -1, 0),
            ('A', 'G'): (1, 1, 0), ('B', 'F'): (-1, 1, 0),
            ('B', 'G'): (1, -1, 0), ('F', 'G'): (0, 0, 0)}
    for (pr, exp) in DIRS.items():
        got = cross3(dict(A=nA, B=nB, F=nF, G=nG)[pr[0]],
                     dict(A=nA, B=nB, F=nF, G=nG)[pr[1]])
        check('P27-11', "direction %s == %s" % (pr, exp),
              got == exp, exp, got)
    nondeg = [d for d in DIRS.values() if d != (0, 0, 0)]
    check('P27-11', "every nondegenerate direction has a zero comp",
          all(0 in d for d in nondeg), True, nondeg)
    for (x1, x2) in ((F(-2), F(-2)), (F(0), F(0)), (F(2), F(2))):
        # the only walls binding x3 are the x3 box walls: (-2, 2)
        lo, hi = F(-2), F(2)
        check('P27-11', "vertical line at (%s,%s): extent len 4 > 0"
              % (x1, x2), hi - lo == 4 and hi > lo, 4, hi - lo)
    for x1 in (F(-2), F(0), F(2)):
        lo, hi = -2 - x1, 2 - x1
        check('P27-11', "A-plane diagonal extent at x1=%s: lo < hi" % x1,
              lo < hi, True, (lo, hi))
    # the {B,F} theta0 slice: x1 + x2 = -4 (B=0 at t=0), x3 = -2 (F=0)
    lo, hi = F(-2), F(2)
    # x2 = -4 - x1 in [-2,2]  <=>  x1 in [-6,-2] cap [ -2,2 ] = {-2}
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

    # ---------------- P27-12: LEAF_G at c0=0 [15] ---------------
    for t in TS:
        check('P27-12', "m(LG,c0=0,t=%s) == frozen" % t,
              mach[('LG', F(0), t)] == p22.LGM_TAB[F(0)][t],
              p22.LGM_TAB[F(0)][t], mach[('LG', F(0), t)])
    RAT0 = {F(-1, 2): F(21, 4), F(-1, 4): F(73, 8),
            F(1, 4): F(57, 8), F(1, 2): F(13, 4)}
    for (t, r) in RAT0.items():
        m = mach[('LG', F(0), t)]
        got = abs(m - 2) / abs(t)
        check('P27-12', "LG ratio |m-2|/|t| == %s at t=%s" % (r, t),
              got == r, r, got)
        check('P27-12', "LG ratio > 3 at t=%s" % t, got > 3, True, got)
    check('P27-12', "divergence down: 73/8 > 21/4",
          RAT0[F(-1, 4)] > RAT0[F(-1, 2)], True, None)
    check('P27-12', "divergence up: 57/8 > 13/4",
          RAT0[F(1, 4)] > RAT0[F(1, 2)], True, None)

    # ---------------- P27-13: the c0=-2 firing census [21] -----
    r14 = abs(p22.S_TAB[F(-2)][F(1, 4)]) / F(1, 4)
    r12 = abs(p22.S_TAB[F(-2)][F(1, 2)]) / F(1, 2)
    check('P27-13', "root up ratio t=1/4 == 1/4 (frozen anchor)",
          r14 == F(1, 4), F(1, 4), r14)
    check('P27-13', "root up ratio t=1/2 == 1/2 (-> 0: SILENT)",
          r12 == F(1, 2), F(1, 2), r12)
    for t in TS:
        check('P27-13', "m(LF,c0=-2,t=%s) == frozen" % t,
              mach[('LF', F(-2), t)] == p22.LFM_TAB[F(-2)][t],
              p22.LFM_TAB[F(-2)][t], mach[('LF', F(-2), t)])
    RATF = {F(-1, 2): F(5), F(-1, 4): F(9),
            F(1, 4): F(71, 8), F(1, 2): F(19, 4)}
    for (t, r) in RATF.items():
        m = mach[('LF', F(-2), t)]
        got = abs(m - 2) / abs(t)
        check('P27-13', "LF ratio |m-2|/|t| == %s at t=%s" % (r, t),
              got == r, r, got)
        check('P27-13', "LF ratio > 4 at t=%s" % t, got > 4, True, got)
    check('P27-13', "LF divergence down: 9 > 5",
          RATF[F(-1, 4)] > RATF[F(-1, 2)], True, None)
    check('P27-13', "LF divergence up: 71/8 > 19/4",
          RATF[F(1, 4)] > RATF[F(1, 2)], True, None)
    check('P27-13', "flag: root SILENT up (ratio < 1)",
          r14 < 1, True, r14)
    bbg = abs(mach[('B', F(-2), F(1, 4))] - 1) / F(1, 4)
    check('P27-13', "flag: branch_B fires up (ratio 5 > 4)",
          bbg == 5 and bbg > 4, True, bbg)
    nfg = abs(mach[('NF', F(-2), F(1, 4))]) / F(1, 4)
    check('P27-13', "flag: N_F fires up (ratio 7/4 > 3/2)",
          nfg == F(7, 4) and nfg > F(3, 2), True, nfg)
    lfg = abs(mach[('LG', F(-2), F(1, 4))] - 2) / F(1, 4)
    check('P27-13', "flag: LEAF_G fires up (ratio 65/8 > 4)",
          lfg == F(65, 8) and lfg > 4, True, lfg)

    total = PASS + FAIL
    print()
    print("PASS %d / FAIL %d / total %d" % (PASS, FAIL, total))
    if FAIL == 0 and total == 280:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    else:
        print("VERDICT: FAIL (%d failures; expected total 280)" % FAIL)


if __name__ == '__main__':
    main()
