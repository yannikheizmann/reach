#!/usr/bin/env python3
"""E48 main-agent fallback recompute (the probe-31 design tables).

The (λ30) unit's second hand: E48 (the background subagent launch on
the design draft) may return silent; this fresh x-space recompute is
the main-agent fallback (the e47_recompute pattern): pin systems solved
by an independent 3x3 Cramer routine, entry evaluation by explicit
affine dot products, value-based drops, and the parent {A,E1} k=1
node recomputed by an independent 1-D region-window maximizer. NOTHING
is imported from the probe builders. Run BEFORE the registered probe-31
run; every discrepancy vs the hand tables is a design-catch to be dated.

Conventions (the draft §1/§4): k=0 value-based drop (value 0 ⟹
dropped); dim 0 iff all kept ≥ 0 else None; margin = min over kept
(point evaluation, negatives allowed); the DEGENERATE-PIN FALLBACK at
L_B's θ₀ cell (rank 2 ⟹ the leaf's θ₀ node = the parent's θ₀ node:
dim 1, margin V = 1); the parent's k=1 margin = the max over the
REGION (dom ∩ matrix ≥ 0), empty ⟹ None.
"""
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
C0S = (F(2), F(0), F(-1), F(-2))


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def cramer3(rows, rhs):
    """Solve rows·p = rhs by Cramer; None if singular."""
    D = det3(rows)
    if D == 0:
        return None
    p = []
    for col in range(3):
        m = [list(r) for r in rows]
        for i in range(3):
            m[i][col] = rhs[i]
        p.append(det3(m) / D)
    return tuple(p)


def matrix_entries(c0, t):
    """(name, coeffs, const) — the D8 family, affine in x."""
    return [
        ('A',  (F(1), F(-1), F(0)), F(0)),
        ('B',  (F(-1), F(-1), F(t)), F(-4 + 2 * t + c0 * t)),
        ('E1', (F(1), F(0), F(0)), F(2)),
        ('F',  (F(0), F(0), F(1)), F(2 - t)),
        ('G',  (F(0), F(0), F(-1)), F(-t)),
    ]


def wall_entries():
    return [
        ('x1+2', (F(1), F(0), F(0)), F(2)),
        ('x2+2', (F(0), F(1), F(0)), F(2)),
        ('x3+2', (F(0), F(0), F(1)), F(2)),
        ('2-x1', (F(-1), F(0), F(0)), F(2)),
        ('2-x2', (F(0), F(-1), F(0)), F(2)),
        ('2-x3', (F(0), F(0), F(-1)), F(2)),
    ]


def dot(cf, p):
    return cf[0] * p[0] + cf[1] * p[1] + cf[2] * p[2]


def leaf_row(pins, c0, par_theta_margin):
    """The k=0 leaf: per-t (point, dim, margin); the θ₀ fallback when
    the pin system is singular AND the third pin is slice-vacuous at
    t=0 (the L_B case). Returns lists over TS plus the θ₀ fallback
    flag."""
    pts, dims, margs = [], [], []
    for t in TS:
        ents = matrix_entries(c0, t)
        emap = {e[0]: e for e in ents}
        rows = [emap[n][1] for n in pins]
        rhs = [-emap[n][2] for n in pins]
        p = cramer3(rows, rhs)
        if p is None:
            # degenerate pin: at t=0 only (the draft's fallback case)
            assert t == 0, "degenerate pin away from t=0?!"
            pts.append(None)
            dims.append('FB1')     # the fallback dim 1
            margs.append(par_theta_margin)  # the fallback margin = V
            continue
        pts.append(p)
        kept = []
        for (n, cf, c) in ents + wall_entries():
            if n in pins:
                continue
            v = c + dot(cf, p)
            if v != 0:
                kept.append((n, v))
        if any(v < 0 for (_, v) in kept):
            dims.append('None')
            margs.append(min(v for (_, v) in kept))
        else:
            dims.append(0)
            margs.append(min(v for (_, v) in kept))
    return pts, dims, margs


def parent_row(c0):
    """The {A,E1} k=1 node recomputed: the FIXED edge, w-parametrized.
    Region-window margin (the dated (λ29) clarification). Independent
    1-D implementation."""
    dims, margs = [], []
    for t in TS:
        # kept entries as (slope_in_w, value): B = t*w + c0*t (dropped
        # at t=0, line-level), F = w - t, G = -w + 2 - t, x3+2 = w,
        # 2-x3 = 4 - w, 2-x1 = 2-x2 = 4 (const); x1+2, x2+2 dropped.
        kept = []
        if t != 0:
            kept.append(('B', F(t), c0 * t))
        kept += [('F', F(1), -t), ('G', F(-1), 2 - t),
                 ('x3+2', F(1), 0), ('2-x3', F(-1), 4),
                 ('2-x1', F(0), 4), ('2-x2', F(0), 4)]
        lo, hi = F(0), F(4)
        for (_, a, b) in kept:
            if a == 0:
                continue
            bound = -b / a
            if a > 0:
                lo = max(lo, bound)
            else:
                hi = min(hi, bound)
        if lo > hi:
            dims.append('None')
            margs.append('None')
            continue
        cands = {lo, hi}
        for (n1, a1, b1), (n2, a2, b2) in combinations(kept, 2):
            if a1 != a2 and a1 - a2 != 0:
                w = (b2 - b1) / (a1 - a2)
                if lo <= w <= hi:
                    cands.add(w)
        m = max(min(b + a * w for (_, a, b) in kept) for w in cands)
        dims.append(0 if lo == hi else 1)
        margs.append(m)
    return dims, margs


# ------------------------------------------------------------------
# the hand tables (the design draft §2.2–§2.4)
# ------------------------------------------------------------------
HAND = {
    ('L_B', 'dims', F(2)): ['None'] * 2 + ['FB1'] + ['None'] * 2,
    ('L_B', 'dims', F(0)): [0, 0, 'FB1', 'None', 'None'],
    ('L_B', 'dims', F(-1)): [0, 0, 'FB1', 0, 0],
    ('L_B', 'dims', F(-2)): [0, 0, 'FB1', 'None', 'None'],
    ('L_B', 'margs', F(2)): [F(-2), F(-2), 'V', F(-9, 4), F(-5, 2)],
    ('L_B', 'margs', F(0)): [F(1, 2), F(1, 4), 'V', F(-1, 4), F(-1, 2)],
    ('L_B', 'margs', F(-1)): [1, 1, 'V', F(3, 4), F(1, 2)],
    ('L_B', 'margs', F(-2)): [F(1, 2), F(1, 4), 'V', F(-1, 4), F(-1, 2)],
    ('L_F', 'dims', F(2)): ['None', 'None', 0, 0, 0],
    ('L_F', 'dims', F(0)): ['None', 'None', 0, 0, 0],
    ('L_F', 'dims', F(-1)): ['None', 'None', 0, 'None', 'None'],
    ('L_F', 'dims', F(-2)): ['None', 'None', 0, 'None', 'None'],
    ('L_F', 'margs', F(2)): [F(-3, 4), F(-7, 16), 2, F(1, 4), F(1, 2)],
    ('L_F', 'margs', F(0)): [F(-1, 2), F(-1, 4), 2, F(1, 16), F(1, 4)],
    ('L_F', 'margs', F(-1)): [F(-1, 2), F(-1, 4), 2, F(-3, 16), F(-1, 4)],
    ('L_F', 'margs', F(-2)): [F(-1, 2), F(-1, 4), 2, F(-7, 16), F(-3, 4)],
    ('L_G', 'dims', F(2)): ['None', 'None', 0, 0, 0],
    ('L_G', 'dims', F(0)): ['None', 'None', 0, 0, 0],
    ('L_G', 'dims', F(-1)): ['None', 'None', 0, 0, 0],
    ('L_G', 'dims', F(-2)): ['None', 'None', 0, 'None', 'None'],
    ('L_G', 'margs', F(2)): [F(-9, 4), F(-17, 16), 2, F(15, 16), 1],
    ('L_G', 'margs', F(0)): [F(-5, 4), F(-9, 16), 2, F(7, 16), F(3, 4)],
    ('L_G', 'margs', F(-1)): [F(-3, 4), F(-5, 16), 2, F(3, 16), F(1, 4)],
    ('L_G', 'margs', F(-2)): [F(-1, 4), F(-1, 16), 2, F(-1, 16), F(-1, 4)],
    # the parent {A,E1} registered anchors (probe 30 P30-4)
    ('PAR', 'dims', F(2)): ['None', 'None', 1, 1, 1],
    ('PAR', 'dims', F(0)): [0, 0, 1, 1, 1],
    ('PAR', 'dims', F(-1)): [1, 1, 1, 1, 1],
    ('PAR', 'dims', F(-2)): [1, 1, 1, 'None', 'None'],
    ('PAR', 'margs', F(2)): ['None', 'None', 1, F(3, 4), F(1, 2)],
    ('PAR', 'margs', F(0)): [0, 0, 1, F(7, 20), F(1, 2)],
    ('PAR', 'margs', F(-1)): [F(1, 3), F(1, 5), 1, F(3, 20), F(1, 6)],
    ('PAR', 'margs', F(-2)): [F(2, 3), F(2, 5), 1, 'None', 'None'],
}


def main():
    total = 0
    fails = 0
    for c0 in C0S:
        pd, pm = parent_row(c0)
        rows = {'PAR': (None, pd, pm)}
        for tag, pins in (('L_B', ('A', 'E1', 'B')),
                          ('L_F', ('A', 'E1', 'F')),
                          ('L_G', ('A', 'E1', 'G'))):
            pts, dims, margs = leaf_row(pins, c0, pm[TS.index(F(0))])
            rows[tag] = (pts, dims, margs)
        for tag in ('PAR', 'L_B', 'L_F', 'L_G'):
            for kind in ('dims', 'margs'):
                got = rows[tag][2] if kind == 'margs' else rows[tag][1]
                want = HAND[(tag, kind, c0)]
                for i, t in enumerate(TS):
                    g, w = got[i], want[i]
                    if w == 'V':
                        # the fallback margin: must equal the PARENT's
                        # computed θ₀ margin (the fallback convention),
                        # asserted == 1 by the PAR anchors
                        w = pm[TS.index(F(0))]
                    if w == 'FB1':
                        w = 1  # the fallback dim: 1
                    if g == 'FB1':
                        g = 1
                    total += 1
                    if g != w:
                        fails += 1
                        print(f"FAIL {tag} {kind} c0={c0} t={t}: "
                              f"hand {w} vs computed {g}")
        # the point-census checks (fresh geometric facts)
        for tag, pins in (('L_B', ('A', 'E1', 'B')),
                         ('L_F', ('A', 'E1', 'F')),
                         ('L_G', ('A', 'E1', 'G'))):
            pts, _, _ = rows[tag]
            for i, t in enumerate(TS):
                if pts[i] is None:
                    continue
                total += 1
                # the pinned-entry values at the point must be 0
                ents = matrix_entries(c0, t)
                emap = {e[0]: e for e in ents}
                ok = all(emap[n][2] + dot(emap[n][1], pts[i]) == 0
                         for n in pins)
                if not ok:
                    fails += 1
                    print(f"FAIL {tag} pin-value c0={c0} t={t}: {pts[i]}")
        # the L_B point constancy + the attainer coincidence
        for i, t in enumerate(TS):
            if t != 0:
                total += 1
                if rows['L_B'][0][i] != (F(-2), F(-2), F(-2) - c0):
                    fails += 1
                    print(f"FAIL L_B point c0={c0} t={t}: "
                          f"{rows['L_B'][0][i]}")
        total += 1
        if c0 == -1 and rows['L_B'][0][3] != (F(-2), F(-2), F(-1)):
            fails += 1
            print("FAIL L_B attainer coincidence at c0=-1")
        # the pinned-inert census at L_B: x1+2 == x2+2 == 0 at the
        # point, and the pinned B == 0, at every t != 0
        for i, t in enumerate(TS):
            if t == 0:
                continue
            p = rows['L_B'][0][i]
            total += 2
            if p[0] != -2:
                fails += 1
                print(f"FAIL L_B x1+2 pin c0={c0} t={t}")
            if p[1] != -2:
                fails += 1
                print(f"FAIL L_B x2+2 pin c0={c0} t={t}")
    print(f"\nE48 fallback recompute: {total - fails}/{total} "
          f"({'ALL PASS' if fails == 0 else str(fails) + ' FAILs'})")


if __name__ == '__main__':
    main()
