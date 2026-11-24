"""Shared helpers for the l76b chunk-B audit. Frozen machinery via
importlib (run_fd27.py -> rp/reps), exact Fractions throughout."""
import importlib.util, os
from fractions import Fraction as F

REPO = "/Users/yannikheizmann/github/research"
EXPDIR = REPO + "/experiments/exp-027-reduced-wall-dags"

def load_machinery():
    spec = importlib.util.spec_from_file_location("fd27", EXPDIR + "/run_fd27.py")
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def small_net(rp, g):
    """The E-FD-027-d ensemble generator (regenerated independently
    from the recorded recipe: seed 20261120, F(next(g)%5-2), zeros
    allowed)."""
    def v():
        return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]
    b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])

def forward(net, x):
    """Independent forward pass (Fractions). Returns (z, u, f) with
    z, u the hidden PRE-activations, f the output."""
    h = list(x)
    pre = []
    for (W, b) in net.layers[:-1]:
        a = [sum(F(W[i][j]) * h[j] for j in range(len(h))) + F(b[i])
             for i in range(len(W))]
        pre.append(a)
        h = [max(F(0), v) for v in a]
    (W, b) = net.layers[-1]
    f = sum(F(W[0][j]) * h[j] for j in range(len(h))) + F(b[0])
    return pre, f

def pattern_of(walls, x):
    W = len(walls)
    pi = 0
    for d, (a1, a2, c) in enumerate(walls):
        bit = 1 if F(a1) * x[0] + F(a2) * x[1] + F(c) >= 0 else 0
        pi |= bit << (W - 1 - d)
    return pi

def term_str(t):
    (g, c) = t
    return "(%s)*x1 + (%s)*x2 + (%s)" % (g[0], g[1], c)

def term_eval(t, x):
    (g, c) = t
    return F(g[0]) * x[0] + F(g[1]) * x[1] + F(c)

def comp_witness(region, ci, reps_net, max_half=16, steps_per_unit=2):
    """Find an exact rational point inside comp ci. PRIMARY: vertex
    enumeration of one of the comp's pattern cells (the frozen
    convention from e_fd027d_maxpiece.py), growing the box. FALLBACK:
    grid scan with pattern lookup, verify f against the comp term."""
    from itertools import combinations
    walls = region["walls"]; table = region["table"]
    term = region["terms"][ci]
    # --- primary: pattern-cell vertex enumeration
    for pattern in region["piece_patterns"][ci]:
        for B in (4, 8, 16, 48, 128, 512):
            cons = [((F(1), F(0)), F(B)), ((F(-1), F(0)), F(B)),
                    ((F(0), F(1)), F(B)), ((F(0), F(-1)), F(B))]
            for d, (a, b, c) in enumerate(walls):
                bit = (pattern >> (len(walls) - 1 - d)) & 1
                if bit:
                    cons.append(((F(-1) * a, F(-1) * b), c))
                else:
                    cons.append(((a, b), F(-1) * c))
            pts = []
            for (c1, c2) in combinations(cons, 2):
                (a1, b1), (a2, b2) = c1, c2
                det = a1[0] * a2[1] - a1[1] * a2[0]
                if det == 0:
                    continue
                px = (b1 * a2[1] - a1[1] * b2) / det
                py = (a1[0] * b2 - b1 * a2[0]) / det
                if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
                    pts.append((px, py))
            for p in sorted(set(pts)):
                if table.get(pattern_of(walls, p)) == ci:
                    if forward(reps_net, p)[1] == term_eval(term, p):
                        return p
    # --- fallback: grid scan
    for mh in (max_half, 3 * max_half):
        n = 2 * mh * steps_per_unit + 1
        for i in range(n):
            x1 = F(-mh + i, steps_per_unit)
            for j in range(n):
                x2 = F(-mh + j, steps_per_unit)
                pi = pattern_of(walls, (x1, x2))
                if table.get(pi) != ci:
                    continue
                ok = True
                for (p, q) in [(x1, x2), (x1 + F(1, 4), x2),
                               (x1, x2 + F(1, 4))]:
                    if table.get(pattern_of(walls, (p, q))) != ci:
                        continue
                    if forward(reps_net, (p, q))[1] != term_eval(term, (p, q)):
                        ok = False
                if ok:
                    return (x1, x2)
    return None

def shared_terms(region):
    from collections import defaultdict
    bt = defaultdict(list)
    for i, t in enumerate(region["terms"]):
        bt[tuple(t)].append(i)
    return {t: c for t, c in bt.items() if len(c) > 1}
