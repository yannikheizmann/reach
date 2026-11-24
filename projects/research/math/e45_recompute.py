#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
e45_recompute.py — the E45 MAIN-AGENT FALLBACK (2026-11-19).

The probe-28 laws recomputed against FRESH code, per the
one-launch-then-fallback discipline: the background subagent
E45 (the probe-28 laws recompute chunk) returned SILENT (no
text response, no files), so the main-agent recompute
governs — the E39/E41/E42 precedent. This file shares NO code
with the probe suite: it parametrizes the slices by x1
directly (interval [−2, min(2, J−2)]), not by p; the 3-pin
points come from Cramer's rule, not Gaussian elimination;
the margins come from a fresh max-of-min over interval ends +
pairwise crossings. The registered values below are hardcoded
from the probe-28 registration (the design draft +
m007_sidefree_probe28.py tables) and are NOT imported.

D4 family (frozen): A = x1−x2; B = −x1−x2−4+t(x3+2)+c0t;
F = x3+2−t; G = −x3−t. J = t(2+c0−t); JF = t(t+c0).
Grid: c0 ∈ {2,−1,0,−2}; t ∈ {−1/2,−1/4,0,1/4,1/2}.
"""

import sys
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(2), F(-1), F(0), F(-2))


def J(c0, t):
    return t * (2 + c0 - t)


def JF(c0, t):
    return t * (t + c0)


# ---------------- the fresh k=1 engine (x1-parametrized) ------

def k1_margin(entries, dom, const_walls):
    """entries: [(name, slope, intercept)] in x1; dom: (lo,hi) or
    None; const_walls: [(name, value)] — a value < 0 kills."""
    for (_, v) in const_walls:
        if v < 0:
            return None
    if dom is None:
        return None
    lo, hi = dom
    kept = [(n, s, i) for (n, s, i) in entries if not (s == 0 and i == 0)]
    cands = {lo, hi}
    for (n1, s1, i1), (n2, s2, i2) in combinations(kept, 2):
        if s1 != s2:
            w = (i2 - i1) / (s1 - s2)
            if lo <= w <= hi:
                cands.add(w)
    best = None
    for x in cands:
        mv = min(s * x + i for (_, s, i) in kept)
        if best is None or mv > best:
            best = mv
    return best


def k1_dim(entries, dom, const_walls, matrix_names):
    for (_, v) in const_walls:
        if v < 0:
            return None
    if dom is None:
        return None
    lo, hi = dom
    for n in matrix_names:
        s, i = next((s, i) for (nm, s, i) in entries if nm == n)
        if s == 0:
            if i < 0:
                return None
        elif s > 0:
            lo = max(lo, -i / s)
        else:
            hi = min(hi, -i / s)
    if lo > hi:
        return None
    return 0 if lo == hi else 1


def BG_domain(c0, t):
    j = J(c0, t)
    hi = j - 2
    if hi < -2:
        return None
    return (F(-2), min(F(2), hi))


def BG_entries(c0, t):
    j = J(c0, t)
    return [('A', F(2), 4 - j), ('F', F(0), 2 - 2 * t),
            ('x1+2', F(1), 2), ('2-x1', F(-1), 2),
            ('x2+2', F(-1), j - 2), ('2-x2', F(1), 6 - j)]


def BG_cwalls(t):
    return [('x3+2', 2 - t), ('2-x3', 2 + t)]


def BF_domain(c0, t):
    jf = JF(c0, t)
    hi = jf - 2
    if hi < -2:
        return None
    return (F(-2), min(F(2), hi))


def BF_entries(c0, t):
    jf = JF(c0, t)
    return [('A', F(2), 4 - jf), ('G', F(0), 2 - 2 * t),
            ('x1+2', F(1), 2), ('2-x1', F(-1), 2),
            ('x2+2', F(-1), jf - 2), ('2-x2', F(1), 6 - jf)]


def BF_cwalls(t):
    return [('x3+2', t), ('2-x3', 4 - t)]


# ---------------- the fresh k=0 engine (Cramer) ----------------

def child_ABG(c0, t):
    """{A,B,G}: x1 = x2; x3 = −t; B: −2x1−4+t(2−t)+c0t = 0."""
    x1 = (J(c0, t) - 4) / 2
    pt = (x1, x1, -t)
    vals = [('F', 2 - 2 * t), ('x1+2', x1 + 2), ('x2+2', x1 + 2),
            ('x3+2', 2 - t), ('2-x1', 2 - x1), ('2-x2', 2 - x1),
            ('2-x3', 2 + t)]
    return pt, vals


def child_ABF(c0, t):
    """{A,B,F}: x1 = x2; x3 = t−2; B: −2x1−4+t²+c0t = 0."""
    x1 = (JF(c0, t) - 4) / 2
    pt = (x1, x1, t - 2)
    vals = [('G', 2 - 2 * t), ('x1+2', x1 + 2), ('x2+2', x1 + 2),
            ('x3+2', t), ('2-x1', 2 - x1), ('2-x2', 2 - x1),
            ('2-x3', 4 - t)]
    return pt, vals


def k0_margin(vals):
    kept = [v for (_, v) in vals if v != 0]
    return min(kept) if kept else None


def k0_dim(vals):
    if any(v < 0 for (_, v) in vals):
        return None
    return 0


# ---------------- the registered values ----------------

REG_BGM = {F(2): (None, None, 0, F(5, 16), F(7, 12)),
           F(-1): (None, None, 0, F(1, 16), F(1, 12)),
           F(0): (None, None, 0, F(7, 48), F(1, 4)),
           F(-2): (None, None, 0, None, None)}
REG_BGD = {F(2): (None, None, 0, 1, 1), F(-1): (None, None, 0, 1, 1),
           F(0): (None, None, 0, 1, 1),
           F(-2): (None, None, 0, None, None)}
REG_BFM = {F(2): (None, None, 0, F(3, 16), F(5, 12)),
           F(0): (None, None, 0, F(1, 48), F(1, 12)),
           F(-1): (None, None, 0, None, None),
           F(-2): (None, None, 0, None, None)}
REG_BFD = {F(2): (None, None, 0, 1, 1), F(0): (None, None, 0, 1, 1),
           F(-1): (None, None, 0, None, None),
           F(-2): (None, None, 0, None, None)}
REG_LGM = {F(0): (F(-5, 8), F(-9, 32), 2, F(7, 32), F(3, 8)),
           F(2): (F(-9, 8), F(-17, 32), 2, F(15, 32), F(7, 8)),
           F(-1): (F(-3, 8), F(-5, 32), 2, F(3, 32), F(1, 8)),
           F(-2): (F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8))}
REG_LFM = {F(2): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
           F(0): (F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8)),
           F(-1): (F(-1, 2), F(-1, 4), 2, F(-3, 32), F(-1, 8)),
           F(-2): (F(-1, 2), F(-1, 4), 2, F(-7, 32), F(-3, 8))}
REG_LGD = {F(0): (None, None, 0, 0, 0), F(2): (None, None, 0, 0, 0),
           F(-1): (None, None, 0, 0, 0),
           F(-2): (None, None, 0, None, None)}
REG_LFD = {F(0): (None, None, 0, 0, 0), F(2): (None, None, 0, 0, 0),
           F(-1): (None, None, 0, None, None),
           F(-2): (None, None, 0, None, None)}
REG_LGR = {F(2): (F(25, 4), F(81, 8), F(49, 8), F(9, 4)),
           F(-1): (F(19, 4), F(69, 8), F(61, 8), F(15, 4)),
           F(0): (F(21, 4), F(73, 8), F(57, 8), F(13, 4)),
           F(-2): (F(17, 4), F(65, 8), F(65, 8), F(17, 4))}
REG_LFR = {F(2): (5, 9, 7, 3), F(-1): (5, 9, F(67, 8), F(17, 4)),
           F(0): (5, 9, F(63, 8), F(15, 4)),
           F(-2): (5, 9, F(71, 8), F(19, 4))}
REG_XDROP = {('A', 'B'): ('x1+2', 'x2+2'), ('A', 'F'): ('x3+2',),
             ('A', 'G'): (), ('B', 'F'): ('x3+2',),
             ('B', 'G'): ()}

PASS = 0
FAIL = 0


def chk(desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s" % desc)
    else:
        FAIL += 1
        print("FAIL %s: expected %s got %s" % (desc, expected, got))


def main():
    print("e45_recompute — the probe-28 laws against fresh code "
          "(the E45 main-agent fallback after the silent return)")
    # items 1–5: the {B,G} node
    for c0 in C0S:
        for i, t in enumerate(TS):
            m = k1_margin(BG_entries(c0, t), BG_domain(c0, t),
                           BG_cwalls(t))
            chk("(3) BG margin c0=%s t=%s" % (c0, t),
                m == REG_BGM[c0][i], REG_BGM[c0][i], m)
            d = k1_dim(BG_entries(c0, t), BG_domain(c0, t),
                       BG_cwalls(t), ('A', 'F'))
            chk("(5) BG dim c0=%s t=%s" % (c0, t),
                d == REG_BGD[c0][i], REG_BGD[c0][i], d)
            if J(c0, t) >= 0:
                dom = BG_domain(c0, t)
                chk("(2) BG dom == [−2, min(2,J−2)] c0=%s t=%s"
                    % (c0, t), dom == (F(-2), min(F(2), J(c0, t) - 2)),
                    (F(-2), min(F(2), J(c0, t) - 2)), dom)
    # (1) restricted forms spot-audit at one cell per c0
    for c0 in C0S:
        t = F(1, 2)
        j = J(c0, t)
        ent = dict((n, (s, i)) for (n, s, i) in BG_entries(c0, t))
        ok = (ent['A'] == (F(2), 4 - j) and ent['F'] == (F(0), 1)
              and ent['x1+2'] == (F(1), 2)
              and ent['2-x1'] == (F(-1), 2)
              and ent['x2+2'] == (F(-1), j - 2)
              and ent['2-x2'] == (F(1), 6 - j))
        chk("(1) BG restricted forms c0=%s" % c0, ok, True, ent)
    # (4) the tent at the six alive cells
    for c0 in (F(2), F(-1), F(0)):
        for t in (F(1, 4), F(1, 2)):
            j = J(c0, t)
            xstar = 2 * j / 3 - 2
            ent = [(n, s, i) for (n, s, i) in BG_entries(c0, t)
                   if not (s == 0 and i == 0)]
            vals = {n: s * xstar + i for (n, s, i) in ent}
            others = [v for (n, v) in vals.items() if n != 'A'
                      and n != 'x2+2']
            chk("(4) BG tent c0=%s t=%s: A == x2+2 == J/3 at x* "
                "∧ caps strictly above" % (c0, t),
                vals['A'] == j / 3 and vals['x2+2'] == j / 3
                and all(v > j / 3 for v in others), True, vals)
    # items 6–10: the {B,F} node
    for c0 in C0S:
        for i, t in enumerate(TS):
            m = k1_margin(BF_entries(c0, t), BF_domain(c0, t),
                           BF_cwalls(t))
            chk("(8) BF margin c0=%s t=%s" % (c0, t),
                m == REG_BFM[c0][i], REG_BFM[c0][i], m)
            d = k1_dim(BF_entries(c0, t), BF_domain(c0, t),
                       BF_cwalls(t), ('A', 'G'))
            chk("(10) BF dim c0=%s t=%s" % (c0, t),
                d == REG_BFD[c0][i], REG_BFD[c0][i], d)
    for c0 in C0S:
        t = F(1, 2)
        jf = JF(c0, t)
        ent = dict((n, (s, i)) for (n, s, i) in BF_entries(c0, t))
        ok = (ent['A'] == (F(2), 4 - jf) and ent['G'] == (F(0), 1)
              and ent['x2+2'] == (F(-1), jf - 2)
              and ent['2-x2'] == (F(1), 6 - jf))
        chk("(6) BF restricted forms c0=%s (x3+2 = t const, "
            "2−x3 = 4−t const)" % c0,
            ok and BF_cwalls(t) == [('x3+2', t), ('2-x3', 4 - t)],
            True, ent)
    for c0 in (F(2), F(0)):
        for t in (F(1, 4), F(1, 2)):
            jf = JF(c0, t)
            xstar = 2 * jf / 3 - 2
            ent = [(n, s, i) for (n, s, i) in BF_entries(c0, t)
                   if not (s == 0 and i == 0)]
            vals = {n: s * xstar + i for (n, s, i) in ent}
            cw = dict(BF_cwalls(t))
            others = [v for (n, v) in vals.items() if n != 'A'
                      and n != 'x2+2'] + [cw['x3+2'], cw['2-x3']]
            chk("(9) BF tent c0=%s t=%s" % (c0, t),
                vals['A'] == jf / 3 and vals['x2+2'] == jf / 3
                and all(v > jf / 3 for v in others), True, vals)
    # (7) the {B,F} domain/alive census
    for c0 in C0S:
        downs = [k1_margin(BF_entries(c0, t), BF_domain(c0, t),
                           BF_cwalls(t))
                 for t in (F(-1, 2), F(-1, 4))]
        chk("(7) BF down dead at c0=%s" % c0,
            all(m is None for m in downs), True, downs)
    for c0 in (F(-1), F(-2)):
        ups = [k1_margin(BF_entries(c0, t), BF_domain(c0, t),
                         BF_cwalls(t)) for t in (F(1, 4), F(1, 2))]
        chk("(7) BF up dead at c0=%s (JF < 0)" % c0,
            all(m is None for m in ups), True, ups)
    # items 11–13: the children
    for c0 in C0S:
        for i, t in enumerate(TS):
            pt, vals = child_ABG(c0, t)
            m = k0_margin(vals)
            chk("(11) ABG margin c0=%s t=%s" % (c0, t),
                m == REG_LGM[c0][i], REG_LGM[c0][i], m)
            d = k0_dim(vals)
            chk("(11) ABG dim c0=%s t=%s" % (c0, t),
                d == REG_LGD[c0][i], REG_LGD[c0][i], d)
    for c0 in C0S:
        t = F(1, 2)
        pt, _ = child_ABG(c0, t)
        chk("(11) ABG point c0=%s: == (J/2−2, J/2−2, −t)" % c0,
            pt == (J(c0, t) / 2 - 2, J(c0, t) / 2 - 2, -t),
            (J(c0, t) / 2 - 2, J(c0, t) / 2 - 2, -t), pt)
    _, vals = child_ABG(F(0), F(0))
    drp = sorted(n for (n, v) in vals if v == 0)
    chk("(11) ABG t=0 drops == [x1+2, x2+2]",
        drp == ['x1+2', 'x2+2'], ['x1+2', 'x2+2'], drp)
    chk("(11) ABG t=0 kept-min == 2", k0_margin(vals) == 2, 2,
        k0_margin(vals))
    for c0 in C0S:
        for i, t in enumerate(TS):
            pt, vals = child_ABF(c0, t)
            m = k0_margin(vals)
            chk("(12) ABF margin c0=%s t=%s" % (c0, t),
                m == REG_LFM[c0][i], REG_LFM[c0][i], m)
            d = k0_dim(vals)
            chk("(12) ABF dim c0=%s t=%s" % (c0, t),
                d == REG_LFD[c0][i], REG_LFD[c0][i], d)
    for c0 in C0S:
        t = F(1, 2)
        pt, _ = child_ABF(c0, t)
        chk("(12) ABF point c0=%s: == (JF/2−2, JF/2−2, t−2)" % c0,
            pt == (JF(c0, t) / 2 - 2, JF(c0, t) / 2 - 2, t - 2),
            (JF(c0, t) / 2 - 2, JF(c0, t) / 2 - 2, t - 2), pt)
    _, vals = child_ABF(F(0), F(0))
    drp = sorted(n for (n, v) in vals if v == 0)
    chk("(12) ABF t=0 drops == [x1+2, x2+2, x3+2]",
        drp == ['x1+2', 'x2+2', 'x3+2'],
        ['x1+2', 'x2+2', 'x3+2'], drp)
    chk("(12) ABF t=0 kept-min == 2", k0_margin(vals) == 2, 2,
        k0_margin(vals))
    for c0 in C0S:
        for i, t in enumerate(TSNZ):
            _, vals = child_ABG(c0, t)
            r = abs(k0_margin(vals) - 2) / abs(t)
            chk("(13) ABG ratio c0=%s t=%s" % (c0, t),
                r == REG_LGR[c0][i], REG_LGR[c0][i], r)
            _, vals = child_ABF(c0, t)
            r = abs(k0_margin(vals) - 2) / abs(t)
            chk("(13) ABF ratio c0=%s t=%s" % (c0, t),
                r == REG_LFR[c0][i], REG_LFR[c0][i], r)
    # items 14–15: the six-pair θ₀ census (fresh)
    G0 = {'A': (F(1), F(-1), F(0)), 'B': (F(-1), F(-1), F(0)),
          'F': (F(0), F(0), F(1)), 'G': (F(0), F(0), F(-1))}
    C0 = {'A': F(0), 'B': F(-4), 'F': F(2), 'G': F(0)}

    def cross(u, v):
        return (u[1] * v[2] - u[2] * v[1],
                u[2] * v[0] - u[0] * v[2],
                u[0] * v[1] - u[1] * v[0])

    def line(n1, n2):
        d = cross(G0[n1], G0[n2])
        if d == (F(0), F(0), F(0)):
            return None
        # base point: the affine solution closest to origin
        for k in range(3):
            o = [i for i in range(3) if i != k]
            a1, b1 = G0[n1][o[0]], G0[n1][o[1]]
            a2, b2 = G0[n2][o[0]], G0[n2][o[1]]
            det = a1 * b2 - b1 * a2
            if det != 0:
                r1, r2 = -C0[n1], -C0[n2]
                p = [F(0), F(0), F(0)]
                p[o[0]] = (r1 * b2 - b1 * r2) / det
                p[o[1]] = (a1 * r2 - r1 * a2) / det
                return (tuple(p), d)
        return None

    def clip(p0, d):
        lo, hi = None, None
        for i in range(3):
            if d[i] == 0:
                if not (F(-2) <= p0[i] <= F(2)):
                    return None
            else:
                a = (F(-2) - p0[i]) / d[i]
                b = (F(2) - p0[i]) / d[i]
                l, h = (a, b) if a <= b else (b, a)
                lo = l if lo is None else max(lo, l)
                hi = h if hi is None else min(hi, h)
        if lo is None or lo > hi:
            return None
        return (lo, hi)

    WG = {'x1+2': (F(1), F(0), F(0)), 'x2+2': (F(0), F(1), F(0)),
          'x3+2': (F(0), F(0), F(1)),
          '2-x1': (F(-1), F(0), F(0)), '2-x2': (F(0), F(-1), F(0)),
          '2-x3': (F(0), F(0), F(-1))}
    for pr, exp in REG_XDROP.items():
        ln = line(*pr)
        got = frozenset(w for w in WG
                       if sum(a * b for a, b in zip(WG[w], ln[1]))
                       == 0
                       and sum(a * b for a, b in zip(WG[w], ln[0]))
                       + 2 == 0)
        chk("(14) dropped{%s,%s} == %s" % (pr[0], pr[1],
                                           sorted(exp)),
            got == frozenset(exp), sorted(exp), sorted(got))
    ln = line('F', 'G')
    chk("(14) {F,G} degenerate (no slice line)", ln is None,
        None, ln)
    for pr in (('A', 'B'), ('A', 'F'), ('A', 'G')):
        iv = clip(*line(*pr))
        chk("(15) box{%s,%s} segment" % pr,
            iv is not None and iv[0] < iv[1], 'segment', iv)
    for pr, pt in ((('B', 'F'), (F(-2), F(-2), F(-2))),
                   (('B', 'G'), (F(-2), F(-2), F(0)))):
        p0, d = line(*pr)
        iv = clip(p0, d)
        ok = iv is not None and iv[0] == iv[1] and \
            tuple(p0[i] + iv[0] * d[i] for i in range(3)) == pt
        chk("(15) box{%s,%s} == point %s" % (pr[0], pr[1], pt), ok,
            pt, iv)

    total = PASS + FAIL
    print("")
    print("VERDICT: %d/%d" % (PASS, total))
    return 0 if FAIL == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
