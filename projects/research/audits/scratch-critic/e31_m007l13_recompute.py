#!/usr/bin/env python3
"""E31 — independent recompute of the M007 (lambda13) probe-16 d=3 specimen laws.

Target: math/notes/M007-wall-taxonomy.md (lambda13) block, registered from
math/m007_sidefree_probe16.py.  Box [-2,2]^3, t-grid {-1/2,-1/4,0,1/4,1/2}.

Method: exact vertex-enumeration LPs, python3 + fractions.Fraction ONLY, no repo
probe modules imported.  Each quantity = max v s.t. c.y >= k over y = (x1,x2,x3,v):
enumerate all 4-subsets of the active constraint set, exact Gaussian solve, full
feasibility check.  Branch/child problems are additionally cross-checked by
independent LPs in the natural slice/line coordinates ((x1,x2,v), (x2,v), (w,v)).
Value-based vacuity: entries identically zero on the slice/line are DROPPED.
"""
from fractions import Fraction as F
from itertools import combinations

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
TSTR = ['-1/2', '-1/4', '0', '1/4', '1/2']
Z = F(0)
ONE = F(1)


# ---------------- exact linear algebra / LP ----------------

def gauss_solve(A, b):
    """Exact solve of n x n system; None if singular."""
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col] / pv
                for cc in range(col, n + 1):
                    M[r][cc] -= f * M[col][cc]
    return [M[i][n] / M[i][i] for i in range(n)]


def dot(c, y):
    s = Z
    for i in range(len(c)):
        if c[i]:
            s += c[i] * y[i]
    return s


def lp_max_v(cons, n):
    """cons: list of (coeffs, rhs) with coeffs.y >= rhs; maximize y[n-1] = v.
    Returns (best v, witnessing vertex y) or (None, None)."""
    best = None
    best_y = None
    for sub in combinations(range(len(cons)), n):
        y = gauss_solve([cons[i][0] for i in sub], [cons[i][1] for i in sub])
        if y is None:
            continue
        ok = True
        for (c, r) in cons:
            if dot(c, y) < r:
                ok = False
                break
        if ok:
            v = y[-1]
            if best is None or v > best:
                best, best_y = v, y
    return best, best_y


# ---------------- 4-var constraint builders: y = (x1, x2, x3, v) ----------------

def ge3(a1, a2, a3, r):
    """a.x >= r (no v coefficient)."""
    return ((a1, a2, a3, Z), r)


def ev(form):
    """Entry form (a1,a2,a3,c0), value a.x + c0; entry >= v."""
    return ((form[0], form[1], form[2], -ONE), -form[3])


BOXC = [  # x_i >= -2 and -x_i >= -2 (i.e. x_i <= 2), i = 1,2,3
    ge3(ONE, Z, Z, F(-2)), ge3(-ONE, Z, Z, F(-2)),
    ge3(Z, ONE, Z, F(-2)), ge3(Z, -ONE, Z, F(-2)),
    ge3(Z, Z, ONE, F(-2)), ge3(Z, Z, -ONE, F(-2)),
]
# box slacks as entry forms (a1,a2,a3,c0)
BOXF = [
    (ONE, Z, Z, F(2)), (-ONE, Z, Z, F(2)),
    (Z, ONE, Z, F(2)), (Z, -ONE, Z, F(2)),
    (Z, Z, ONE, F(2)), (Z, Z, -ONE, F(2)),
]


# ---------------- Steps 1 & 4: root s(t) ----------------

def p3_root(t):
    """P3: region {x1>=t, x3>=t} cap box; A=(1-t)x3-t, B=(1-t)x1-t; s = max min(-A,-B)."""
    cons = list(BOXC)
    cons += [ge3(ONE, Z, Z, t), ge3(Z, Z, ONE, t)]
    cons += [ev((Z, Z, -(1 - t), t)), ev((-(1 - t), Z, Z, t))]
    return lp_max_v(cons, 4)


def c3_root(t):
    """C3: region {x1>=t, x3>=t, x2>=0} cap box; A=(1-t)x3-t, B=(1-t)x1+t.x2-t."""
    cons = list(BOXC)
    cons += [ge3(ONE, Z, Z, t), ge3(Z, Z, ONE, t), ge3(Z, ONE, Z, Z)]
    cons += [ev((Z, Z, -(1 - t), t)), ev((-(1 - t), -t, Z, t))]
    return lp_max_v(cons, 4)


# ---------------- Steps 2 & 5: branch_A margins (slice x3 = t/(1-t)) ----------------

def branch_lp(t, c3):
    """Slice A=0 => x3 = c = t/(1-t); free vars (x1,x2); maximize min of the
    sigma-signed entries; entries identically zero on the slice are dropped."""
    c = t / (1 - t)
    cons = list(BOXC)
    cons += [ge3(ONE, Z, Z, t), ge3(Z, Z, ONE, t)]          # region walls x1>=t, x3>=t
    if c3:
        cons += [ge3(Z, ONE, Z, Z)]                          # region wall x2>=0
    cons += [ge3(Z, Z, ONE, c), ge3(Z, Z, -ONE, -c)]         # slice x3 = c
    names = {}
    if c3:
        names['-B'] = (-(1 - t), -t, Z, t)                   # t-(1-t)x1-t.x2
        names['G1'] = (ONE, Z, Z, -t)                        # x1-t
        names['G2'] = (Z, ONE, Z, Z)                         # x2
    else:
        names['-B'] = (-(1 - t), Z, Z, t)                    # t-(1-t)x1
        names['G'] = (ONE, Z, Z, -t)                         # x1-t
    names['F'] = (Z, Z, ONE, -t)                             # x3-t (const t^2/(1-t) on slice)
    for i, f in enumerate(BOXF):
        names['box%d' % i] = f
    kept, dropped = [], []
    for name, (a1, a2, a3, c0) in names.items():
        # restricted to slice: form in (x1,x2) = a1*x1 + a2*x2 + (a3*c + c0)
        if a1 == 0 and a2 == 0 and a3 * c + c0 == 0:
            dropped.append(name)
        else:
            kept.append(name)
            cons.append(ev((a1, a2, a3, c0)))
    v, y = lp_max_v(cons, 4)
    return v, y, kept, dropped


def branch_xspace(t, c3):
    """Independent cross-check: same problem in (x1,x2,v) with x3 := c substituted.
    Entries are uniform 3-tuples (a1, a2, c0) in (x1,x2); constants have a1=a2=0."""
    c = t / (1 - t)
    assert F(-2) <= c <= F(2) and c >= t
    cons = []                                            # vars (x1, x2, v)
    for (a1, a2, r) in [(ONE, Z, F(-2)), (-ONE, Z, F(-2)),
                        (Z, ONE, F(-2)), (Z, -ONE, F(-2))]:
        cons.append(((a1, a2, Z), r))                     # box on x1, x2
    cons.append(((ONE, Z, Z), t))                        # region x1 >= t
    if c3:
        cons.append(((Z, ONE, Z), Z))                     # region x2 >= 0
    if c3:
        names = {'-B': (-(1 - t), -t, t), 'G1': (ONE, Z, -t), 'G2': (Z, ONE, Z)}
    else:
        names = {'-B': (-(1 - t), Z, t), 'G': (ONE, Z, -t)}
    names['F'] = (Z, Z, c - t)                            # constant t^2/(1-t)
    names['bx1p'] = (ONE, Z, F(2))
    names['bx1m'] = (-ONE, Z, F(2))
    names['bx2p'] = (Z, ONE, F(2))
    names['bx2m'] = (Z, -ONE, F(2))
    names['bx3p'] = (Z, Z, c + F(2))                      # constants (x3 fixed)
    names['bx3m'] = (Z, Z, F(2) - c)
    kept, dropped = [], []
    for name, (a1, a2, c0) in names.items():
        if a1 == 0 and a2 == 0 and c0 == 0:
            dropped.append(name)
            continue
        kept.append(name)
        cons.append(((a1, a2, -ONE), -c0))                # a.x + c0 >= v
    v, y = lp_max_v(cons, 3)
    return v, kept, dropped


# ---------------- Steps 3 & 6: child margins ----------------

def p3_child(t):
    """Line {x1 = t/(1-t), x3 = t/(1-t)}, x2 free; maximize min of
    (F = G = t^2/(1-t) constants, box slacks); drop identically-zero entries."""
    c = t / (1 - t)
    cons = list(BOXC)
    cons += [ge3(ONE, Z, Z, t), ge3(Z, Z, ONE, t)]            # region (implied, harmless)
    cons += [ge3(ONE, Z, Z, c), ge3(-ONE, Z, Z, -c)]          # x1 = c
    cons += [ge3(Z, Z, ONE, c), ge3(Z, Z, -ONE, -c)]          # x3 = c
    names = {'F': (Z, Z, ONE, -t), 'G': (ONE, Z, Z, -t)}
    for i, f in enumerate(BOXF):
        names['box%d' % i] = f
    kept, dropped = [], []
    for name, (a1, a2, a3, c0) in names.items():
        # restricted to line: form in x2 = a2*x2 + (a1*c + a3*c + c0)
        if a2 == 0 and a1 * c + a3 * c + c0 == 0:
            dropped.append(name)
        else:
            kept.append(name)
            cons.append(ev((a1, a2, a3, c0)))
    v, y = lp_max_v(cons, 4)
    return v, y, kept, dropped


def p3_child_xspace(t):
    """Cross-check in (x2, v): x1 = x3 = c constants. Entries uniform (a, g)."""
    c = t / (1 - t)
    assert F(-2) <= c <= F(2) and c >= t
    cons = [((ONE, Z), F(-2)), ((-ONE, Z), F(-2))]          # x2 in [−2,2]
    names = {'F': (Z, c - t), 'G': (Z, c - t),               # constants t^2/(1-t)
             'bx2p': (ONE, F(2)), 'bx2m': (-ONE, F(2)),
             'bx1p': (Z, c + F(2)), 'bx1m': (Z, F(2) - c),
             'bx3p': (Z, c + F(2)), 'bx3m': (Z, F(2) - c)}
    kept, dropped = [], []
    for name, (a, g) in names.items():
        if a == 0 and g == 0:
            dropped.append(name)
            continue
        kept.append(name)
        cons.append(((a, -ONE), -g))                        # a*x2 + g >= v
    v, y = lp_max_v(cons, 2)
    return v, kept, dropped


def c3_child_line_coords(t):
    """Parametrization of the line {x3 = t/(1-t), (1-t)x1 + t.x2 = t}:
    x2 = t^2 + w*(t-1), x1 = t + t^2 + w*t, x3 = c."""
    c = t / (1 - t)
    for w in (Z, ONE, F(-5), F(1, 3)):
        x1 = t + t * t + w * t
        x2 = t * t + w * (t - 1)
        assert (1 - t) * x1 + t * x2 == t, (t, w)
    return c


def c3_child(t):
    """4-var LP on the line; entries F, G1, G2, box; drop identically-zero."""
    c = c3_child_line_coords(t)
    cons = list(BOXC)
    cons += [ge3(ONE, Z, Z, t), ge3(Z, Z, ONE, t), ge3(Z, ONE, Z, Z)]   # region
    cons += [ge3(Z, Z, ONE, c), ge3(Z, Z, -ONE, -c)]                    # x3 = c
    cons += [ge3(1 - t, t, Z, t), ge3(-(1 - t), -t, Z, -t)]             # (1-t)x1+t.x2 = t
    names = {'F': (Z, Z, ONE, -t), 'G1': (ONE, Z, Z, -t), 'G2': (Z, ONE, Z, Z)}
    for i, f in enumerate(BOXF):
        names['box%d' % i] = f
    kept, dropped = [], []
    for name, (a1, a2, a3, c0) in names.items():
        # restricted to the line (param by w): coef_w = a1*t + a2*(t-1),
        # const = a1*(t+t^2) + a2*t^2 + a3*c + c0
        coef_w = a1 * t + a2 * (t - 1)
        const = a1 * (t + t * t) + a2 * t * t + a3 * c + c0
        if coef_w == 0 and const == 0:
            dropped.append(name)
        else:
            kept.append(name)
            cons.append(ev((a1, a2, a3, c0)))
    v, y = lp_max_v(cons, 4)
    return v, y, kept, dropped


def c3_child_wspace(t):
    """Cross-check in (w, v) using the exact line parametrization."""
    c = c3_child_line_coords(t)
    x2c = t * t          # x2 = t^2 + w*(t-1)
    x2w = t - 1
    x1c = t + t * t      # x1 = t + t^2 + w*t
    x1w = t
    cons = []
    cons.append(((x2w, Z), -F(2) - x2c))    # x2 >= -2
    cons.append(((-x2w, Z), x2c - F(2)))     # x2 <= 2
    cons.append(((x1w, Z), -F(2) - x1c))     # x1 >= -2
    cons.append(((-x1w, Z), x1c - F(2)))     # x1 <= 2
    cons.append(((x2w, Z), -x2c))            # region x2 >= 0
    cons.append(((x1w, Z), -x1c + t))        # region x1 >= t  (x1 - t = t^2 + w*t)
    assert F(-2) <= c <= F(2) and c >= t     # x3 constants feasible
    names = {
        'F': (Z, c - t),
        'G1': (x1w, x1c - t),
        'G2': (x2w, x2c),
        'bx1p': (x1w, x1c + F(2)), 'bx1m': (-x1w, F(2) - x1c),
        'bx2p': (x2w, x2c + F(2)), 'bx2m': (-x2w, F(2) - x2c),
        'bx3p': (Z, c + F(2)), 'bx3m': (Z, F(2) - c),
    }
    kept, dropped = [], []
    for name, (a, g) in names.items():
        if a == 0 and g == 0:
            dropped.append(name)
            continue
        kept.append(name)
        cons.append(((a, -ONE), -g))        # a*w + g >= v
    v, y = lp_max_v(cons, 2)
    return v, kept, dropped


# ---------------- registered laws (from the (lambda13) block) ----------------

def reg_p3_root(t):
    return t * t

def reg_p3_branch(t):
    return min(t * t / (2 - t), t * t / (1 - t))   # = t^2/(2-t); F never binds

def reg_p3_child(t):
    return F(2) if t == 0 else t * t / (1 - t)

def reg_c3_root(t):
    return t * t

def reg_c3_branch(t):
    if t > 0:
        return t * t / 2
    if t < 0:
        return t * t / (1 - t)
    return Z

def reg_c3_child(t):
    if t == 0:
        return F(1)
    if t > 0:
        return t * t
    return t * t / (1 - t)

REG_TABLE = {   # registered per-t tables as printed in the note / task
    'p3_root':   [F(1, 4), F(1, 16), Z, F(1, 16), F(1, 4)],
    'p3_branch': [F(1, 10), F(1, 36), Z, F(1, 28), F(1, 6)],
    'p3_child':  [F(1, 6), F(1, 20), F(2), F(1, 12), F(1, 2)],
    'c3_root':   [F(1, 4), F(1, 16), Z, F(1, 16), F(1, 4)],
    'c3_branch': [F(1, 6), F(1, 20), Z, F(1, 32), F(1, 8)],
    'c3_child':  [F(1, 6), F(1, 20), F(1), F(1, 16), F(1, 4)],
}


def main():
    results = {}

    def show(computed, registered, label):
        m = computed == registered
        results.setdefault(label, []).append(m)
        return 'MATCH' if m else 'MISMATCH (computed %s vs registered %s)' % (computed, registered)

    print('=== Step 1: P3 root s(t) — registered s = t^2 ===')
    for t, ts in zip(TS, TSTR):
        v, y = p3_root(t)
        # witness (t,0,t): -A = t-(1-t)t = t^2, -B = t-(1-t)t = t^2
        wA = t - (1 - t) * t
        wB = t - (1 - t) * t
        wit = 'witness (t,0,t): -A=%s -B=%s (both = t^2: %s)' % (wA, wB, wA == t * t and wB == t * t)
        print('  t=%-5s computed s=%-8s registered=%-8s %-10s %s' %
              (ts, v, reg_p3_root(t), show(v, reg_p3_root(t), 'p3_root'), wit))

    print('=== Step 2: P3 branch_A margin — registered t^2/(2-t), table (1/10,1/36,0,1/28,1/6) ===')
    for i, (t, ts) in enumerate(zip(TS, TSTR)):
        v, y, kept, dropped = branch_lp(t, c3=False)
        vx, keptx, dropx = branch_xspace(t, c3=False)
        print('  t=%-5s computed=%-8s xcheck=%-8s registered=%-8s table=%-8s %-10s dropped=%s' %
              (ts, v, vx, reg_p3_branch(t), REG_TABLE['p3_branch'][i],
               show(v, reg_p3_branch(t), 'p3_branch'), dropped))
        assert vx == v

    print('=== Step 3: P3 child margin — registered (1/6,1/20,2,1/12,1/2); 2 at t=0 box-only ===')
    for i, (t, ts) in enumerate(zip(TS, TSTR)):
        v, y, kept, dropped = p3_child(t)
        vx, keptx, dropx = p3_child_xspace(t)
        print('  t=%-5s computed=%-8s xcheck=%-8s registered=%-8s table=%-8s %-10s dropped=%s' %
              (ts, v, vx, reg_p3_child(t), REG_TABLE['p3_child'][i],
               show(v, reg_p3_child(t), 'p3_child'), dropped))
        assert vx == v
    # explicit witness at t = 0: (0,0,0) is box-only optimal, all slacks = 2
    sl = [F(2)] * 6  # all six box slacks at (0,0,0)
    print('  t=0 witness (0,0,0): min box slack = %s (registered 2 at x2=0): %s' %
          (min(sl), 'MATCH' if min(sl) == F(2) else 'MISMATCH'))

    print('=== Step 4: C3 root s(t) — registered s = t^2, attained at (t,0,t) ===')
    for t, ts in zip(TS, TSTR):
        v, y = c3_root(t)
        wA = t - (1 - t) * t
        wB = t - (1 - t) * t - t * 0
        wit = 'witness (t,0,t): -A=%s -B=%s (both = t^2: %s)' % (wA, wB, wA == t * t and wB == t * t)
        print('  t=%-5s computed s=%-8s registered=%-8s %-10s %s' %
              (ts, v, reg_c3_root(t), show(v, reg_c3_root(t), 'c3_root'), wit))

    print('=== Step 5: C3 branch_A margin — registered per-side: UP t^2/2, DOWN t^2/(1−t); table (1/6,1/20,0,1/32,1/8) ===')
    for i, (t, ts) in enumerate(zip(TS, TSTR)):
        v, y, kept, dropped = branch_lp(t, c3=True)
        vx, keptx, dropx = branch_xspace(t, c3=True)
        print('  t=%-5s computed=%-8s xcheck=%-8s registered=%-8s table=%-8s %-10s dropped=%s' %
              (ts, v, vx, reg_c3_branch(t), REG_TABLE['c3_branch'][i],
               show(v, reg_c3_branch(t), 'c3_branch'), dropped))
        assert vx == v
    # UP tent certificate: triple crossing -B = x1-t = x2 has value t^2/2 (t>0)
    for t in (F(1, 4), F(1, 2)):
        x2 = t * t / 2
        x1 = t + x2
        nB = t - (1 - t) * x1 - t * x2
        ok = nB == x2 == x1 - t and x2 > 0 and x1 < 2
        print('  t=%s triple crossing: x2=%s x1=%s -B=%s (= t^2/2: %s; interior: %s)' %
              (t, x2, x1, nB, nB == t * t / 2, ok))

    print('=== Step 6: C3 child margin — registered (1/6,1/20,1,1/16,1/4); 1 at t=0 at x2=1 ===')
    for i, (t, ts) in enumerate(zip(TS, TSTR)):
        v, y, kept, dropped = c3_child(t)
        vx, keptx, dropx = c3_child_wspace(t)
        print('  t=%-5s computed=%-8s wcheck=%-8s registered=%-8s table=%-8s %-10s dropped=%s' %
              (ts, v, vx, reg_c3_child(t), REG_TABLE['c3_child'][i],
               show(v, reg_c3_child(t), 'c3_child'), dropped))
        assert vx == v
    # explicit witness at t = 0: point (0,1,0) on the line, G2 and 2-x2 = 1
    g2 = F(1)
    bcap = F(2) - 1
    print('  t=0 witness (0,1,0): G2=x2=%s, 2-x2=%s, min=1 (registered 1 at x2=1): %s' %
          (g2, bcap, 'MATCH' if min(g2, bcap) == F(1) else 'MISMATCH'))

    print()
    print('=== closed-form vs table self-consistency ===')
    for key, fn in [('p3_root', reg_p3_root), ('p3_branch', reg_p3_branch),
                    ('p3_child', reg_p3_child), ('c3_root', reg_c3_root),
                    ('c3_branch', reg_c3_branch), ('c3_child', reg_c3_child)]:
        for i, t in enumerate(TS):
            assert fn(t) == REG_TABLE[key][i], (key, t, fn(t), REG_TABLE[key][i])
        print('  %s: closed form == registered table at all five t  OK' % key)

    print()
    allok = all(all(v) for v in results.values())
    print('SUMMARY:', {k: '%d/%d MATCH' % (sum(v), len(v)) for k, v in results.items()})
    print('E31 RECOMPUTE ' + ('ALL MATCH' if allok else 'MISMATCH PRESENT'))


if __name__ == '__main__':
    main()
