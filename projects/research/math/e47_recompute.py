#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
e47_recompute.py — THE E47 MAIN-AGENT FALLBACK (2026-11-19).

E47 = the (λ29)/(r1) chunk's ONE second-hand launch (background
subagent on the D7/D8 design tables, from the raw family
definitions). It returned SILENT — the third consecutive silent
death (E45, E46, E47) after the live returns E43/E44. Per the
one-launch-per-chunk discipline: NO relaunch; the main-agent
fallback governs (the E39 pattern). This file IS that fallback:
a FRESH, structurally distinct code path — raw x-space entry
functions, CRAMER solves for the pin systems, raw-coordinate
parametrizations (s = x1 for D7-{B,F}; s = x3 for D8-{A,E1}),
an independently built 1-D interval/margin engine — verifying
every DESIGN table of the probe-30 unit (the tables twice-hand
derived in math/notes/M007-probe30-design-draft.md + addendum
20 Part C) BEFORE the registered probe run.

The D7/D8 families (box [-2,2]^3; c0 ∈ {0,2,-1,-2} × t ∈
{−1/2,−1/4,0,1/4,1/2}; exact Fractions):

  D7: A = x1−x2; B = −x1−x2−4+t(x3+2)+c0t; F = x3+2;
      G = −x3−t
  D8: A = x1−x2; B = −x1−x2−4+t(x3+2)+c0t; F = x3+2−t;
      G = −x3−t; E1 = x1+2

Conventions as frozen (probes 26–29). Checks (no
pre-registration needed for a fallback chunk; every check
compares FRESH machine output against the DESIGN tables):

  (1) D7-{B,F}: hosting identity x3+2 ≡ 0 on the slice [20];
      domains [20]; dims [20]; margins [20]; the tent at the
      6 alive cells (the maximizer + the value J/3) [12];
      first-order m == c0t/3 [6]; V == 0 [4].
  (2) D7-{A,B,F} leaf: Cramer solves == the points [20];
      margins [20]; dims [20]; closed forms [16]; the θ₀
      drops + kept-min [2].
  (3) D8-{A,E1}: hosting identities x1+2 ≡ 0 ∧ x2+2 ≡ 0
      [20]; the FIXED-SLICE domain [20]; dims [20];
      margins [20]; closed forms [12]; V == 1 [4]; the
      B-vacuity (B ≡ 0 iff t == 0) [20]; the θ₀ drop
      census [1]; the μ3 triple tie at (2, 1/4) [1].
  (4) The PEEL contrast: the D4-{B,F} slice carries
      x3+2 == t ≠ 0 at the 16 TSNZ cells [16].
  (5) Verdict composites: D7 realized+flip [3]; D8
      realized+V>0+flip [3]; both fire at every alive cell
      [2]; the (r1) census [1].
"""

import sys
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(0), F(2), F(-1), F(-2))

# ---- raw x-space families: name -> (grad3, const) ----


def fam7(c0, t):
    return {'A': ((F(1), F(-1), F(0)), F(0)),
            'B': ((F(-1), F(-1), t), (2 + c0) * t - F(4)),
            'F': ((F(0), F(0), F(1)), F(2)),
            'G': ((F(0), F(0), F(-1)), -t)}


def fam8(c0, t):
    return {'A': ((F(1), F(-1), F(0)), F(0)),
            'B': ((F(-1), F(-1), t), (2 + c0) * t - F(4)),
            'F': ((F(0), F(0), F(1)), 2 - t),
            'G': ((F(0), F(0), F(-1)), -t),
            'E1': ((F(1), F(0), F(0)), F(2))}


def fam4(c0, t):
    return {'A': ((F(1), F(-1), F(0)), F(0)),
            'B': ((F(-1), F(-1), t), (2 + c0) * t - F(4)),
            'F': ((F(0), F(0), F(1)), 2 - t),
            'G': ((F(0), F(0), F(-1)), -t)}


WALLS = {'x1+2': ((F(1), F(0), F(0)), F(2)),
         '4-x1': ((F(-1), F(0), F(0)), F(2)),
         'x2+2': ((F(0), F(1), F(0)), F(2)),
         '4-x2': ((F(0), F(-1), F(0)), F(2)),
         'x3+2': ((F(0), F(0), F(1)), F(2)),
         '4-x3': ((F(0), F(0), F(-1)), F(2))}
WNAMES = ('x1+2', '4-x1', 'x2+2', '4-x2', 'x3+2', '4-x3')


def dot(g, x):
    return sum(a * b for a, b in zip(g, x))


def cross3(u, v):
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


def cramer2(rows, rhs):
    (a1, b1), (a2, b2) = rows
    det = a1 * b2 - b1 * a2
    if det == 0:
        return None
    r1, r2 = rhs
    return ((r1 * b2 - b1 * r2) / det,
            (a1 * r2 - r1 * a2) / det)


def cramer3(rows, rhs):
    def det3(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    D = det3(rows)
    if D == 0:
        return None
    out = []
    for col in range(3):
        m = [list(r) for r in rows]
        for i in range(3):
            m[i][col] = rhs[i]
        out.append(det3(m) / D)
    return tuple(out)


def slice_model(fam, pin1, pin2, matnames):
    """The 1-D model: parametrize the pin line by the raw free
    coordinate s (base has s-coordinate 0). Returns (forms,
    j) with forms = dict name -> (a, b) meaning value = a*s+b,
    or None if the pins are rank < 2."""
    g1, c1 = fam[pin1]
    g2, c2 = fam[pin2]
    d = cross3(g1, g2)
    if d == (F(0), F(0), F(0)):
        return None
    j = next(i for i in range(3) if d[i] != 0)
    o = [i for i in range(3) if i != j]
    rows = [(g1[o[0]], g1[o[1]]), (g2[o[0]], g2[o[1]])]
    rhs = (-c1, -c2)
    sol = cramer2(rows, rhs)
    if sol is None:
        return None
    base = [F(0), F(0), F(0)]
    base[o[0]], base[o[1]] = sol
    # x(s): base + (s * d / d[j])  ->  coordinate j is exactly s
    scale = [d[i] / d[j] for i in range(3)]
    forms = {}
    for nm in list(matnames) + list(WNAMES):
        g, c = (fam[nm] if nm in fam else WALLS[nm])
        a = dot(g, scale)
        b = dot(g, base) + c
        forms[nm] = (a, b)
    return (forms, j)


def dom_interval(forms):
    lo, hi = None, None
    for nm in WNAMES:
        a, b = forms[nm]
        if a == 0:
            if b < 0:
                return None
        elif a > 0:
            l = -b / a
            lo = l if lo is None else max(lo, l)
        else:
            h = -b / a
            hi = h if hi is None else min(hi, h)
    if lo is None:
        lo = hi  # cannot happen (six walls always bound)
    if lo > hi:
        return None
    return (lo, hi)


def region_interval(forms, matnames, dom):
    if dom is None:
        return None
    lo, hi = dom
    for nm in matnames:
        a, b = forms[nm]
        if a == 0:
            if b < 0:
                return None
        elif a > 0:
            lo = max(lo, -b / a)
        else:
            hi = min(hi, -b / a)
    if lo > hi:
        return None
    return (lo, hi)


def keptforms(forms):
    return {nm: (a, b) for nm, (a, b) in forms.items()
            if not (a == 0 and b == 0)}


def margin1d(forms, matnames):
    """The k=1 margin = max over the REGION (dom ∩ matrix ≥ 0)
    of the kept-min; empty region ⟹ None. [DATED CONVENTION
    CLARIFICATION 2026-11-19: the probe-29 header's 'max over
    domain' was shorthand — on every previously registered
    cell the two windows coincide (the all-PASS runs against
    hand region-maxima prove it); the D8 dead-side cells (live
    fixed domain, empty region) are the first where only the
    region-window gives the registered None.]"""
    reg = region_interval(forms, matnames, dom_interval(forms))
    if reg is None:
        return None
    kept = keptforms(forms)
    if not kept:
        return None
    lo, hi = reg
    cands = {lo, hi}
    for (n1, (a1, b1)), (n2, (a2, b2)) in combinations(kept.items(), 2):
        if a1 != a2:
            w = (b2 - b1) / (a1 - a2)
            if lo <= w <= hi:
                cands.add(w)
    best = None
    for w in cands:
        v = min(a * w + b for (a, b) in kept.values())
        best = v if best is None else max(best, v)
    return best


def dim1d(forms, matnames):
    reg = region_interval(forms, matnames, dom_interval(forms))
    if reg is None:
        return None
    return 0 if reg[0] == reg[1] else 1


def argmax_min(forms, matnames):
    """(w*, m) for the 1-D margin (over the region); None if dead."""
    reg = region_interval(forms, matnames, dom_interval(forms))
    if reg is None:
        return None
    kept = keptforms(forms)
    lo, hi = reg
    cands = {lo, hi}
    for (n1, (a1, b1)), (n2, (a2, b2)) in combinations(kept.items(), 2):
        if a1 != a2:
            w = (b2 - b1) / (a1 - a2)
            if lo <= w <= hi:
                cands.add(w)
    best_w, best_v = None, None
    for w in cands:
        v = min(a * w + b for (a, b) in kept.values())
        if best_v is None or v > best_v:
            best_w, best_v = w, v
    return (best_w, best_v)


# ---- the DESIGN tables (twice-hand derived; under review) ----

DIM7 = {F(2): (None, None, 0, 1, 1), F(0): (0, 0, 0, 0, 0),
        F(-1): (1, 1, 0, None, None), F(-2): (1, 1, 0, None, None)}
MAR7 = {F(2): (None, None, 0, F(1, 6), F(1, 3)),
        F(0): (0, 0, 0, 0, 0),
        F(-1): (F(1, 6), F(1, 12), 0, None, None),
        F(-2): (F(1, 3), F(1, 6), 0, None, None)}
L7M = {F(2): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
       F(0): (F(5, 2), F(9, 4), 2, F(7, 4), F(3, 2)),
       F(-1): (F(1, 4), F(1, 8), 2, F(-1, 8), F(-1, 4)),
       F(-2): (F(1, 2), F(1, 4), 2, F(-1, 4), F(-1, 2))}
L7D = {F(2): (None, None, 0, 0, 0), F(0): (0, 0, 0, 0, 0),
       F(-1): (0, 0, 0, None, None), F(-2): (0, 0, 0, None, None)}
DIM8 = {F(2): (None, None, 1, 1, 1), F(0): (0, 0, 1, 1, 1),
        F(-1): (1, 1, 1, 1, 1), F(-2): (1, 1, 1, None, None)}
MAR8 = {F(2): (None, None, 1, F(3, 4), F(1, 2)),
        F(0): (0, 0, 1, F(7, 20), F(1, 2)),
        F(-1): (F(1, 3), F(1, 5), 1, F(3, 20), F(1, 6)),
        F(-2): (F(2, 3), F(2, 5), 1, None, None)}


def closed8(c0, t):
    """[DATED CORRECTION 2026-11-19 — THE E47-FALLBACK
    DESIGN-CATCH: the twice-hand passes had t^2/(1-t) (pass 1,
    dropped G from the min) then t (pass 2, mis-evaluated G at
    the B×G candidate: 3/20 vs the true 7/20 and wrongly
    discarded it). The TRUE c0=0 up closed form is the B×G
    tie value t(2-t)/(1+t) — dominating t and t^2/(1-t) for
    t <= 1/2, coinciding with the w=1 triple tie at t=1/2.]"""
    if c0 == 2:
        return min(3 * t, 1 - t)
    if c0 == 0:
        if t > 0:
            return t * (2 - t) / (1 + t)   # the B×G tie
        return F(0)                        # down: the collapse
    if c0 == -1:
        if t > 0:
            return t * (1 - t) / (1 + t)  # the B×G tie
        return abs(t) / (1 + abs(t))       # the B×x3+2 tie
    return 2 * abs(t) / (1 + abs(t))      # c0 = −2, t < 0


def closed7leaf(c0, t):
    if c0 == 2:
        return t
    if c0 == 0:
        return 2 - t
    if c0 == -1:
        return -t / 2
    return -t


PASS = 0
FAIL = 0


def check(desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s" % desc)
    else:
        FAIL += 1
        print("FAIL %s: expected %s got %s" % (desc, expected, got))


def main():
    print("e47_recompute — the E47 fallback (fresh x-space Cramer "
          "path) — the D7/D8 design tables, pre-probe-30-run")

    # ---- (1) D7-{B,F} ----
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam7(c0, t), 'B', 'F', ('A', 'G'))
            a, b = m[0]['x3+2']
            check('(1) D7-{B,F} hosting: x3+2 == 0 on the slice '
                  '(c0=%s,t=%s)' % (c0, t), (a, b) == (0, 0),
                  (0, 0), (a, b))
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam7(c0, t), 'B', 'F', ('A', 'G'))
            dom = dom_interval(m[0])
            check('(1) D7-{B,F} dom (c0=%s,t=%s)' % (c0, t),
                  (dom is None) == (c0 * t < 0) and
                  (dom is None or dom[0] <= dom[1]), True,
                  (c0 * t, dom))
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam7(c0, t), 'B', 'F', ('A', 'G'))
            got = dim1d(m[0], ('A', 'G'))
            check('(1) D7-{B,F} dim == table (c0=%s,t=%s)'
                  % (c0, t), got == DIM7[c0][TS.index(t)],
                  DIM7[c0][TS.index(t)], got)
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam7(c0, t), 'B', 'F', ('A', 'G'))
            got = margin1d(m[0], ('A', 'G'))
            check('(1) D7-{B,F} margin == table (c0=%s,t=%s)'
                  % (c0, t), got == MAR7[c0][TS.index(t)],
                  MAR7[c0][TS.index(t)], got)
    for c0 in C0S:
        for t in TSNZ:
            if c0 * t <= 0:
                continue
            m = slice_model(fam7(c0, t), 'B', 'F', ('A', 'G'))
            w, v = argmax_min(m[0], ('A', 'G'))
            # probe p* = 2J/3 with p = x1+2; here s = x1
            # so the raw maximizer is s* = p* − 2.
            exp_s = 2 * c0 * t / 3 - 2
            check('(1) D7-{B,F} maximizer s* == 2J/3−2 '
                  '(c0=%s,t=%s)' % (c0, t), w == exp_s,
                  exp_s, w)
            check('(1) D7-{B,F} tent value == J/3 (c0=%s,t=%s)'
                  % (c0, t), v == c0 * t / 3, c0 * t / 3, v)
    for c0 in C0S:
        for t in TSNZ:
            if c0 * t <= 0:
                continue
            m = slice_model(fam7(c0, t), 'B', 'F', ('A', 'G'))
            got = margin1d(m[0], ('A', 'G'))
            check('(1) D7-{B,F} first-order m == c0t/3 '
                  '(c0=%s,t=%s)' % (c0, t), got == c0 * t / 3,
                  c0 * t / 3, got)
    for c0 in C0S:
        m = slice_model(fam7(c0, F(0)), 'B', 'F', ('A', 'G'))
        got = margin1d(m[0], ('A', 'G'))
        check('(1) D7-{B,F} V == 0 at θ₀ (c0=%s)' % c0, got == 0,
              0, got)

    # ---- (2) the D7-{A,B,F} leaf ----
    for c0 in C0S:
        for t in TS:
            fm = fam7(c0, t)
            rows = [fm['A'][0], fm['B'][0], fm['F'][0]]
            rhs = [-fm['A'][1], -fm['B'][1], -fm['F'][1]]
            pt = cramer3(rows, rhs)
            exp = (c0 * t / 2 - 2, c0 * t / 2 - 2, F(-2))
            check('(2) leaf Cramer solve == point (c0=%s,t=%s)'
                  % (c0, t), pt == exp, exp, pt)
    for c0 in C0S:
        for t in TS:
            fm = fam7(c0, t)
            rows = [fm['A'][0], fm['B'][0], fm['F'][0]]
            rhs = [-fm['A'][1], -fm['B'][1], -fm['F'][1]]
            pt = cramer3(rows, rhs)
            vals = {}
            for nm in ('G',) + WNAMES:
                g, c = (fm[nm] if nm in fm else WALLS[nm])
                vals[nm] = dot(g, pt) + c
            kept = {k: v for k, v in vals.items() if v != 0}
            m = min(kept.values()) if kept else None
            check('(2) leaf margin == table (c0=%s,t=%s)'
                  % (c0, t), m == L7M[c0][TS.index(t)],
                  L7M[c0][TS.index(t)], m)
            dd = None if any(v < 0 for v in kept.values()) else 0
            check('(2) leaf dim == table (c0=%s,t=%s)' % (c0, t),
                  dd == L7D[c0][TS.index(t)],
                  L7D[c0][TS.index(t)], dd)
    for c0 in C0S:
        for t in TSNZ:
            fm = fam7(c0, t)
            rows = [fm['A'][0], fm['B'][0], fm['F'][0]]
            rhs = [-fm['A'][1], -fm['B'][1], -fm['F'][1]]
            pt = cramer3(rows, rhs)
            vals = {}
            for nm in ('G',) + WNAMES:
                g, c = (fm[nm] if nm in fm else WALLS[nm])
                vals[nm] = dot(g, pt) + c
            kept = {k: v for k, v in vals.items() if v != 0}
            m = min(kept.values()) if kept else None
            check('(2) leaf closed form (c0=%s,t=%s)' % (c0, t),
                  m == closed7leaf(c0, t), closed7leaf(c0, t), m)
    fm = fam7(F(0), F(0))
    pt = cramer3([fm['A'][0], fm['B'][0], fm['F'][0]],
                 [-fm['A'][1], -fm['B'][1], -fm['F'][1]])
    vals = {}
    for nm in ('G',) + WNAMES:
        g, c = (fm[nm] if nm in fm else WALLS[nm])
        vals[nm] = dot(g, pt) + c
    drp = sorted(k for k, v in vals.items() if v == 0)
    check('(2) leaf θ₀ drops == {4-x1? no: x1+2, x2+2, x3+2}',
          drp == ['x1+2', 'x2+2', 'x3+2'],
          ['x1+2', 'x2+2', 'x3+2'], drp)
    km = min(v for k, v in vals.items() if v != 0)
    check('(2) leaf θ₀ kept-min == 2', km == 2, 2, km)

    # ---- (3) D8-{A,E1} ----
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam8(c0, t), 'A', 'E1',
                            ('B', 'F', 'G'))
            a1, b1 = m[0]['x1+2']
            a2, b2 = m[0]['x2+2']
            check('(3) D8-{A,E1} hosting: x1+2 ∧ x2+2 == 0 on '
                  'the slice (c0=%s,t=%s)' % (c0, t),
                  (a1, b1) == (0, 0) and (a2, b2) == (0, 0),
                  (0, 0), ((a1, b1), (a2, b2)))
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam8(c0, t), 'A', 'E1',
                            ('B', 'F', 'G'))
            dom = dom_interval(m[0])
            check('(3) D8-{A,E1} FIXED dom (s = x3 ∈ [−2,2]) '
                  '(c0=%s,t=%s)' % (c0, t),
                  dom == (F(-2), F(2)), (F(-2), F(2)), dom)
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam8(c0, t), 'A', 'E1',
                            ('B', 'F', 'G'))
            got = dim1d(m[0], ('B', 'F', 'G'))
            check('(3) D8-{A,E1} dim == table (c0=%s,t=%s)'
                  % (c0, t), got == DIM8[c0][TS.index(t)],
                  DIM8[c0][TS.index(t)], got)
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam8(c0, t), 'A', 'E1',
                            ('B', 'F', 'G'))
            got = margin1d(m[0], ('B', 'F', 'G'))
            check('(3) D8-{A,E1} margin == table (c0=%s,t=%s)'
                  % (c0, t), got == MAR8[c0][TS.index(t)],
                  MAR8[c0][TS.index(t)], got)
    for c0 in C0S:
        for t in TSNZ:
            m = slice_model(fam8(c0, t), 'A', 'E1',
                            ('B', 'F', 'G'))
            got = dim1d(m[0], ('B', 'F', 'G'))
            if got is None:
                continue
            mg = margin1d(m[0], ('B', 'F', 'G'))
            check('(3) D8-{A,E1} closed form (c0=%s,t=%s)'
                  % (c0, t), mg == closed8(c0, t),
                  closed8(c0, t), mg)
    for c0 in C0S:
        m = slice_model(fam8(c0, F(0)), 'A', 'E1',
                        ('B', 'F', 'G'))
        got = margin1d(m[0], ('B', 'F', 'G'))
        check('(3) D8-{A,E1} V == 1 at θ₀ (c0=%s)' % c0,
              got == 1, 1, got)
    for c0 in C0S:
        for t in TS:
            m = slice_model(fam8(c0, t), 'A', 'E1',
                            ('B', 'F', 'G'))
            a, b = m[0]['B']
            check('(3) D8 B-vacuity: B == 0 on the slice iff '
                  't == 0 (c0=%s,t=%s)' % (c0, t),
                  (a == 0 and b == 0) == (t == 0),
                  (t == 0), (a, b))
    m = slice_model(fam8(F(0), F(0)), 'A', 'E1', ('B', 'F', 'G'))
    drp = sorted(nm for nm, (a, b) in m[0].items()
                 if a == 0 and b == 0)
    check('(3) D8 θ₀ drop census == {B, x1+2, x2+2}',
          drp == ['B', 'x1+2', 'x2+2'], ['B', 'x1+2', 'x2+2'],
          drp)
    m = slice_model(fam8(F(2), F(1, 4)), 'A', 'E1',
                    ('B', 'F', 'G'))
    f = m[0]
    # w = s+2: the tie at w = 1 is s = −1
    s_tie = F(-1)
    bv = f['B'][0] * s_tie + f['B'][1]
    fv = f['F'][0] * s_tie + f['F'][1]
    gv = f['G'][0] * s_tie + f['G'][1]
    mg = margin1d(f, ('B', 'F', 'G'))
    check('(3) the μ3 TRIPLE TIE at (2, 1/4): B == F == G == '
          '3/4 == m (at w = 1)',
          bv == fv == gv == F(3, 4) == mg, F(3, 4),
          (bv, fv, gv, mg))

    # ---- (4) the PEEL contrast (the D4-{B,F} machine face) ----
    for c0 in C0S:
        for t in TSNZ:
            m = slice_model(fam4(c0, t), 'B', 'F', ('A', 'G'))
            a, b = m[0]['x3+2']
            check('(4) D4-{B,F} contrast: x3+2 == t ≠ 0 on the '
                  'slice (c0=%s,t=%s)' % (c0, t),
                  a == 0 and b == t and t != 0, (0, t), (a, b))

    # ---- (5) verdict composites ----
    for c0 in (F(2), F(-1), F(-2)):
        row = DIM7[c0]
        hosted = all(slice_model(fam7(c0, t), 'B', 'F',
                                 ('A', 'G'))[0]['x3+2']
                     == (F(0), F(0)) for t in TS)
        check('(5) D7 realized (hosted all t) + flip (c0=%s)'
              % c0, len(set(row)) > 1 and hosted, True,
              (row, hosted))
    for c0 in (F(0), F(2), F(-2)):
        row = DIM8[c0]
        hosted = all(slice_model(fam8(c0, t), 'A', 'E1',
                                 ('B', 'F', 'G'))[0]['x1+2']
                     == (F(0), F(0)) for t in TS)
        v1 = margin1d(slice_model(fam8(c0, F(0)), 'A', 'E1',
                                   ('B', 'F', 'G'))[0],
                      ('B', 'F', 'G'))
        check('(5) D8 realized + V == 1 + flip (c0=%s)' % c0,
              len(set(row)) > 1 and hosted and v1 == 1, True,
              (row, hosted, v1))
    d7 = all(margin1d(slice_model(fam7(c0, t), 'B', 'F',
                                  ('A', 'G'))[0], ('A', 'G'))
             == c0 * t / 3
             for c0 in C0S for t in TSNZ if c0 * t > 0)
    check('(5) D7 fires first-order at all 6 alive cells', d7,
          True, False)
    d8 = all(margin1d(slice_model(fam8(c0, t), 'A', 'E1',
                                  ('B', 'F', 'G'))[0],
                      ('B', 'F', 'G')) == closed8(c0, t)
             for c0 in C0S for t in TSNZ
             if dim1d(slice_model(fam8(c0, t), 'A', 'E1',
                                  ('B', 'F', 'G'))[0],
                      ('B', 'F', 'G')) is not None)
    check('(5) D8 fires the W-jump (closed forms) at all 12 '
          'alive cells', d8, True, False)
    check('(5) THE (r1) CENSUS: REALIZED (D7 face + D8 edge) + '
          'REDUCED', d7 and d8, True, False)

    print("VERDICT: %s PASS, %s FAIL" % (PASS, FAIL))
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
