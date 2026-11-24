#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
e46_recompute.py — the E46 MAIN-AGENT FALLBACK (2026-11-19).

The D6 design tables (the (λ28) class-extension census
unit, probe 29) independently recomputed against FRESH code,
per the one-launch-then-fallback discipline: the background
subagent E46 (the D6 second hand) returned SILENT (no text
response, no files) — the SECOND consecutive silent return
after the two live returns E43/E44 — so the main-agent
fallback governs. This file shares NO code with probe 29:
the slices are parametrized by x1 (interval
[−2, min(2, J6−2)]), not by p; the children's points come
from Cramer; the margins from a fresh max-of-min over ends +
pairwise crossings. The expected values below are hardcoded
from the registered design draft (M007-probe29-design-draft
§1) and are NOT imported.

D6 family: A = x1−x2; B″ = −x1−x2−4+(1+c0)t²;
F = x3+2−t; G = −x3−t. J6 := (1+c0)t².
Grid: c0 ∈ {2,−1,0,−2}; t ∈ {−1/2,−1/4,0,1/4,1/2}.
"""

import sys
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(2), F(-1), F(0), F(-2))


def J6(c0, t):
    return (1 + c0) * t * t


def J4(c0, t):
    return t * (2 + c0 - t)


# ---------------- the fresh engines (x1-parametrized) ----------

def k1_margin(entries, dom, const_walls):
    for (_, v) in const_walls:
        if v < 0:
            return None
    if dom is None:
        return None
    lo, hi = dom
    kept = [(n, s, i) for (n, s, i) in entries
            if not (s == 0 and i == 0)]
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


def dom6(c0, t):
    """The D6 sum-slice domain in x1: [−2, min(2, J6−2)]."""
    hi = J6(c0, t) - 2
    if hi < -2:
        return None
    return (F(-2), min(F(2), hi))


def BG6_entries(c0, t):
    j = J6(c0, t)
    return [('A', F(2), 4 - j), ('F', F(0), 2 - 2 * t),
            ('x1+2', F(1), 2), ('2-x1', F(-1), 2),
            ('x2+2', F(-1), j - 2), ('2-x2', F(1), 6 - j)]


def BG6_cwalls(t):
    return [('x3+2', 2 - t), ('2-x3', 2 + t)]


def BF6_entries(c0, t):
    j = J6(c0, t)
    return [('A', F(2), 4 - j), ('G', F(0), 2 - 2 * t),
            ('x1+2', F(1), 2), ('2-x1', F(-1), 2),
            ('x2+2', F(-1), j - 2), ('2-x2', F(1), 6 - j)]


def BF6_cwalls(t):
    return [('x3+2', t), ('2-x3', 4 - t)]


def child_ABG6(c0, t):
    x1 = (J6(c0, t) - 4) / 2
    pt = (x1, x1, -t)
    vals = [('F', 2 - 2 * t), ('x1+2', x1 + 2), ('x2+2', x1 + 2),
            ('x3+2', 2 - t), ('2-x1', 2 - x1), ('2-x2', 2 - x1),
            ('2-x3', 2 + t)]
    return pt, vals


def child_ABF6(c0, t):
    x1 = (J6(c0, t) - 4) / 2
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


# ---------------- the registered design values ----------------

REG_BGM = {F(2): (F(1, 4), F(1, 16), 0, F(1, 16), F(1, 4)),
           F(0): (F(1, 12), F(1, 48), 0, F(1, 48), F(1, 12)),
           F(-1): (0, 0, 0, 0, 0),
           F(-2): (None, None, 0, None, None)}
REG_BGD = {F(2): (1, 1, 0, 1, 1), F(0): (1, 1, 0, 1, 1),
           F(-1): (0, 0, 0, 0, 0),
           F(-2): (None, None, 0, None, None)}
REG_BFM = {F(2): (None, None, 0, F(1, 16), F(1, 4)),
           F(0): (None, None, 0, F(1, 48), F(1, 12)),
           F(-1): (None, None, 0, 0, 0),
           F(-2): (None, None, 0, None, None)}
REG_BFD = {F(2): (None, None, 0, 1, 1), F(0): (None, None, 0, 1, 1),
           F(-1): (None, None, 0, 0, 0),
           F(-2): (None, None, 0, None, None)}
REG_LGM = {F(2): (F(3, 8), F(3, 32), 2, F(3, 32), F(3, 8)),
           F(0): (F(1, 8), F(1, 32), 2, F(1, 32), F(1, 8)),
           F(-1): (F(3, 2), F(7, 4), 2, F(3, 2), 1),
           F(-2): (F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8))}
REG_LGD = {F(2): (0, 0, 0, 0, 0), F(0): (0, 0, 0, 0, 0),
           F(-1): (0, 0, 0, 0, 0), F(-2): (None, None, 0, None, None)}
REG_LFM = {F(2): (F(-1, 2), F(-1, 4), 2, F(3, 32), F(3, 8)),
           F(0): (F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8)),
           F(-1): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
           F(-2): (F(-1, 2), F(-1, 4), 2, F(-1, 32), F(-1, 8))}
REG_LFD = {F(2): (None, None, 0, 0, 0), F(0): (None, None, 0, 0, 0),
           F(-1): (None, None, 0, 0, 0),
           F(-2): (None, None, 0, None, None)}
REG_LGR = {F(2): (F(13, 4), F(61, 8), F(61, 8), F(13, 4)),
           F(0): (F(15, 4), F(63, 8), F(63, 8), F(15, 4)),
           F(-1): (1, 1, 2, 2),
           F(-2): (F(17, 4), F(65, 8), F(65, 8), F(17, 4))}
REG_LFR = {F(2): (5, 9, F(61, 8), F(13, 4)),
           F(0): (5, 9, F(63, 8), F(15, 4)),
           F(-1): (5, 9, 7, 3),
           F(-2): (5, 9, F(65, 8), F(17, 4))}
# the frozen D4 anchors at the coincidence cells:
REG_ANCHOR_LGM_M2 = (F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8))
REG_ANCHOR_LFM_0 = (F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8))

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
    print("e46_recompute — the D6 design tables against fresh code "
          "(the E46 main-agent fallback after the silent return)")
    # (1) the {B,G} restricted forms (spot-audit, one cell per c0)
    for c0 in C0S:
        t = F(1, 2)
        j = J6(c0, t)
        ent = dict((n, (s, i)) for (n, s, i) in BG6_entries(c0, t))
        ok = (ent['A'] == (F(2), 4 - j) and ent['F'] == (F(0), 1)
              and ent['x1+2'] == (F(1), 2)
              and ent['2-x1'] == (F(-1), 2)
              and ent['x2+2'] == (F(-1), j - 2)
              and ent['2-x2'] == (F(1), 6 - j))
        chk("(1) BG6 restricted forms c0=%s" % c0, ok, True, ent)
    # (2) the chord-law domain shape at all 20 cells
    for c0 in C0S:
        for t in TS:
            j = J6(c0, t)
            exp = (F(-2), min(F(2), j - 2)) if j >= 0 else None
            chk("(2) BG6 dom == [−2, min(2,J6−2)] iff J6 ≥ 0 "
                "(c0=%s t=%s)" % (c0, t), dom6(c0, t) == exp, exp,
                dom6(c0, t))
    # (3)/(4) the {B,G} tables
    for c0 in C0S:
        for i, t in enumerate(TS):
            m = k1_margin(BG6_entries(c0, t), dom6(c0, t),
                           BG6_cwalls(t))
            chk("(3) BG6 margin c0=%s t=%s" % (c0, t),
                m == REG_BGM[c0][i], REG_BGM[c0][i], m)
            d = k1_dim(BG6_entries(c0, t), dom6(c0, t),
                       BG6_cwalls(t), ('A', 'F'))
            chk("(4) BG6 dim c0=%s t=%s" % (c0, t),
                d == REG_BGD[c0][i], REG_BGD[c0][i], d)
    # (5)/(6) the tent + the quiet signature at the 16 alive cells
    for c0 in (F(2), F(0)):
        for t in TSNZ:
            j = J6(c0, t)
            xstar = 2 * j / 3 - 2
            ent = [(n, s, i) for (n, s, i) in BG6_entries(c0, t)
                   if not (s == 0 and i == 0)]
            vals = {n: s * xstar + i for (n, s, i) in ent}
            others = [v for (n, v) in vals.items()
                      if n != 'A' and n != 'x2+2']
            chk("(5) BG6 tent c0=%s t=%s: A == x2+2 == J6/3 at x* "
                "∧ caps strictly above" % (c0, t),
                vals['A'] == j / 3 and vals['x2+2'] == j / 3
                and all(v > j / 3 for v in others), True, vals)
            m = k1_margin(BG6_entries(c0, t), dom6(c0, t),
                          BG6_cwalls(t))
            chk("(6) BG6 QUIET m/t² == (1+c0)/3 c0=%s t=%s"
                % (c0, t), m / (t * t) == (1 + c0) / 3,
                (1 + c0) / 3, m / (t * t))
    # (7) the frozen row at c0=−1
    for t in TSNZ:
        chk("(7) FROZEN dom == (−2,−2) (c0=−1, t=%s)" % t,
            dom6(F(-1), t) == (F(-2), F(-2)), (F(-2), F(-2)),
            dom6(F(-1), t))
        m = k1_margin(BG6_entries(F(-1), t), dom6(F(-1), t),
                      BG6_cwalls(t))
        chk("(7) FROZEN m ≡ 0 == m(0) (c0=−1, t=%s)" % t,
            m == 0, 0, m)
    # (8) the child points
    for c0 in C0S:
        t = F(1, 2)
        pt, _ = child_ABG6(c0, t)
        chk("(8) ABG6 point c0=%s == (J6/2−2, J6/2−2, −t)" % c0,
            pt == (J6(c0, t) / 2 - 2, J6(c0, t) / 2 - 2, -t),
            (J6(c0, t) / 2 - 2, J6(c0, t) / 2 - 2, -t), pt)
    # (9)–(11) the child tables
    for c0 in C0S:
        for i, t in enumerate(TS):
            _, vals = child_ABG6(c0, t)
            chk("(9) ABG6 margin c0=%s t=%s" % (c0, t),
                k0_margin(vals) == REG_LGM[c0][i],
                REG_LGM[c0][i], k0_margin(vals))
            chk("(10) ABG6 dim c0=%s t=%s" % (c0, t),
                k0_dim(vals) == REG_LGD[c0][i],
                REG_LGD[c0][i], k0_dim(vals))
    for c0 in C0S:
        for i, t in enumerate(TSNZ):
            _, vals = child_ABG6(c0, t)
            r = abs(k0_margin(vals) - 2) / abs(t)
            chk("(11) ABG6 ratio c0=%s t=%s" % (c0, t),
                r == REG_LGR[c0][i], REG_LGR[c0][i], r)
    # (12) the frozen child closed forms at c0=−1
    for t in (F(1, 4), F(1, 2)):
        _, vals = child_ABG6(F(-1), t)
        chk("(12) FROZEN child m1 == 2−2t up (t=%s)" % t,
            k0_margin(vals) == 2 - 2 * t, 2 - 2 * t, k0_margin(vals))
    for t in (F(-1, 2), F(-1, 4)):
        _, vals = child_ABG6(F(-1), t)
        chk("(12) FROZEN child m1 == 2+t down (t=%s)" % t,
            k0_margin(vals) == 2 + t, 2 + t, k0_margin(vals))
    # (13) the c0=−2 coincidence anchor (J6 = −t² == D4's J)
    for i, t in enumerate(TS):
        _, vals = child_ABG6(F(-2), t)
        chk("(13) ABG6 c0=−2 == frozen D4 LGM_TAB[−2] (t=%s)" % t,
            k0_margin(vals) == REG_ANCHOR_LGM_M2[i],
            REG_ANCHOR_LGM_M2[i], k0_margin(vals))
    # (14)/(15) the {B,F} node tables
    for c0 in C0S:
        for i, t in enumerate(TS):
            m = k1_margin(BF6_entries(c0, t), dom6(c0, t),
                           BF6_cwalls(t))
            chk("(14) BF6 margin c0=%s t=%s" % (c0, t),
                m == REG_BFM[c0][i], REG_BFM[c0][i], m)
            d = k1_dim(BF6_entries(c0, t), dom6(c0, t),
                       BF6_cwalls(t), ('A', 'G'))
            chk("(15) BF6 dim c0=%s t=%s" % (c0, t),
                d == REG_BFD[c0][i], REG_BFD[c0][i], d)
    # (16) the {B,F} tent at the 8 up-alive cells
    for c0 in (F(2), F(0)):
        for t in (F(1, 4), F(1, 2)):
            j = J6(c0, t)
            xstar = 2 * j / 3 - 2
            ent = [(n, s, i) for (n, s, i) in BF6_entries(c0, t)
                   if not (s == 0 and i == 0)]
            vals = {n: s * xstar + i for (n, s, i) in ent}
            cw = dict(BF6_cwalls(t))
            others = [v for (n, v) in vals.items()
                      if n != 'A' and n != 'x2+2']
            others += [cw['x3+2'], cw['2-x3']]
            chk("(16) BF6 tent c0=%s t=%s" % (c0, t),
                vals['A'] == j / 3 and vals['x2+2'] == j / 3
                and all(v > j / 3 for v in others), True, vals)
    # (17) the {A,B″,F} child
    for c0 in C0S:
        t = F(1, 2)
        pt, _ = child_ABF6(c0, t)
        chk("(17) ABF6 point c0=%s == (J6/2−2, J6/2−2, t−2)" % c0,
            pt == (J6(c0, t) / 2 - 2, J6(c0, t) / 2 - 2, t - 2),
            (J6(c0, t) / 2 - 2, J6(c0, t) / 2 - 2, t - 2), pt)
    for c0 in C0S:
        for i, t in enumerate(TS):
            _, vals = child_ABF6(c0, t)
            chk("(17) ABF6 margin c0=%s t=%s" % (c0, t),
                k0_margin(vals) == REG_LFM[c0][i],
                REG_LFM[c0][i], k0_margin(vals))
            chk("(17) ABF6 dim c0=%s t=%s" % (c0, t),
                k0_dim(vals) == REG_LFD[c0][i],
                REG_LFD[c0][i], k0_dim(vals))
    for c0 in C0S:
        for i, t in enumerate(TSNZ):
            _, vals = child_ABF6(c0, t)
            r = abs(k0_margin(vals) - 2) / abs(t)
            chk("(17) ABF6 ratio c0=%s t=%s" % (c0, t),
                r == REG_LFR[c0][i], REG_LFR[c0][i], r)
    # (18) the c0=0 coincidence anchor (J6 = t² == D4's JF up)
    for i, t in enumerate(TS):
        _, vals = child_ABF6(F(0), t)
        chk("(18) ABF6 c0=0 == frozen D4 LFM_TAB[0] (t=%s)" % t,
            k0_margin(vals) == REG_ANCHOR_LFM_0[i],
            REG_ANCHOR_LFM_0[i], k0_margin(vals))
    # (19) the evenness + the D4 contrast (the parity faces)
    for c0 in C0S:
        ok = all(J6(c0, t) == J6(c0, -t) for t in (F(1, 4), F(1, 2)))
        chk("(19) D6 evenness J6(−t) == J6(t) (c0=%s)" % c0, ok,
            True, [J6(c0, t) for t in (F(1, 4), F(1, 2))])
    for c0 in (F(2), F(-1), F(0)):
        chk("(19) D4 contrast J4(−t) ≠ J4(t) (c0=%s)" % c0,
            J4(c0, F(1, 4)) != J4(c0, F(-1, 4)), True,
            (J4(c0, F(1, 4)), J4(c0, F(-1, 4))))

    total = PASS + FAIL
    print("")
    print("VERDICT: %d/%d" % (PASS, total))
    return 0 if FAIL == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
