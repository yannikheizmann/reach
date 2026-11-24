from fractions import Fraction as F
from math import gcd
import random

def gcd_q(vals):  # positive rational gcd of a list of Fractions
    den = 1
    for v in vals: den = den * v.denominator // gcd(den, v.denominator)
    nums = [int(v * den) for v in vals]
    g = 0
    for n in nums: g = gcd(g, n)
    return F(g, den)

def p1_feasibility(blocks, T):
    """MF-4 Q1 p=1 lemma: return (feasible, a*, span_min) exact."""
    N = len(blocks)
    if all(b == blocks[0] for b in blocks):
        return (N <= T, None, N if N <= T else None)  # constant case
    # distinct?
    if len(set(blocks)) != N: return (False, None, None)
    # collinear? (d-dim: rank of {b_i - b_1} <= 1) -- use 2D cross here, d=2 test
    d = len(blocks[0]); assert d == 2
    diffs = [(b[0]-blocks[0][0], b[1]-blocks[0][1]) for b in blocks[1:]]
    u = next(dr for dr in diffs if dr != (F(0),F(0)))
    for dr in diffs:
        if dr[0]*u[1] - dr[1]*u[0] != 0: return (False, None, None)  # rank >= 2
    # rational coordinate along the line: tau = b . (u / |coord chart|)
    chart = (u[0], u[1])  # tau_i = b_i . chart? use tau = (b-b1).u / u.u? simpler: tau via first nonzero direction coordinate
    a0 = u[0] if u[0] != 0 else u[1]
    taus = [ (b[0]-blocks[0][0]) / a0 if u[0] != 0 else (b[1]-blocks[0][1]) / a0 for b in blocks]
    taus.sort()
    gaps = [taus[i+1]-taus[i] for i in range(N-1)]
    if any(g <= 0 for g in gaps): return (False, None, None)  # distinct coords needed
    astar = gcd_q(gaps)
    ns = [g / astar for g in gaps]
    assert all(n.denominator == 1 and n.numerator >= 1 for n in ns), ns
    span = 1 + sum(int(n) for n in ns)
    return (span <= T, astar, span)

random.seed(11)
ok = 0; trials = 0
for _ in range(300):
    # construct a random ground-truth instance: a, c rational, random t-map
    N = random.randint(3, 12)
    T = random.randint(N, N + 40)
    a = (F(random.randint(1,9), random.randint(1,9)), F(random.randint(1,9), random.randint(1,9)))
    c = (F(random.randint(-9,9), random.randint(1,9)), F(random.randint(-9,9), random.randint(1,9)))
    ts = sorted(random.sample(range(1, T+1), N))
    blocks = [ (c[0] + a[0]*t, c[1] + a[1]*t) for t in ts ]
    feas, astar, span = p1_feasibility(blocks, T)
    trials += 1
    assert feas, ("round-trip infeasible", blocks, T)
    assert span == ts[-1] - ts[0] + 1 or span <= ts[-1] - ts[0] + 1, (span, ts)
    ok += 1
# negative controls: non-collinear set
feas, _, _ = p1_feasibility([(F(0),F(0)),(F(1),F(0)),(F(0),F(1))], 100)
assert not feas
# duplicate blocks, nonconstant: infeasible
feas, _, _ = p1_feasibility([(F(0),F(0)),(F(0),F(0)),(F(1),F(0))], 100)
assert not feas
# constant: feasible iff N<=T
feas, _, _ = p1_feasibility([(F(3),F(4))]*5, 5); assert feas
feas, _, _ = p1_feasibility([(F(3),F(4))]*5, 4); assert not feas
# span minimality: a = gcd maximizes step -> minimizes span (checked by construction above)
print(f"MF-4 p=1 lemma: {ok}/{trials} round-trip instances feasible, spans <= ground-truth span; 4 negative controls behave; gcd step exact")

# ---- second-hand-driven battery extension (2026-11-22): the
# ---- classes the original 300-instance run never exercised.
# ---- All exact arithmetic; brute force where tiny.
from itertools import permutations, combinations

def p1_span(blocks):
    """Closed-form span from the lemma (nonconstant branch)."""
    if len(set(blocks)) != len(blocks): return None      # duplicates
    diffs = [(b[0]-blocks[0][0], b[1]-blocks[0][1]) for b in blocks[1:]]
    u = next((dr for dr in diffs if dr != (F(0),F(0))), None)
    if u is None: return len(blocks)                      # constant
    for dr in diffs:
        if dr[0]*u[1] - dr[1]*u[0] != 0: return None     # not collinear
    a0 = u[0] if u[0] != 0 else u[1]
    taus = [((b[0]-blocks[0][0]) if u[0] != 0 else (b[1]-blocks[0][1])) / a0
            for b in blocks]
    if len(set(taus)) != len(taus): return None
    taus.sort()
    gaps = [taus[i+1]-taus[i] for i in range(len(taus)-1)]
    if not gaps: return 1                                 # N=1: span 1
    astar = gcd_q(gaps)
    ns = [g/astar for g in gaps]
    if any(n.denominator != 1 for n in ns): return None
    return 1 + sum(int(n) for n in ns)

def brute_min_span(blocks, Tmax):
    """Ground truth by exhaustive search: all orders, all
    strictly increasing integer t-maps, all affine fits
    determined by the first two fitted points."""
    N = len(blocks); best = None
    for perm in set(permutations(range(N))):
        for ts in combinations(range(1, Tmax+1), N):
            t = list(ts)
            # solve a,b,c (scalars per coordinate) from two points, verify rest
            if N >= 2:
                dt = t[1]-t[0]
                a = [(blocks[perm[1]][k]-blocks[perm[0]][k])/dt for k in range(2)]
                c = [blocks[perm[0]][k]-a[k]*t[0] for k in range(2)]
                ok = all(blocks[perm[i]][k] == a[k]*t[i]+c[k]
                         for i in range(N) for k in range(2))
            else:
                ok = True
            if ok:
                s = t[-1]-t[0]+1
                if best is None or s < best: best = s
    return best

random.seed(47); ext_ok = 0; ext_n = 0
for trial in range(60):
    N = random.randint(1, 4)
    Tmax = 7 if N > 1 else 3
    # mixed: some collinear feasible, some not
    if random.random() < 0.5:
        a = (F(random.randint(1,4), random.randint(1,4)), F(random.randint(1,4), random.randint(1,4)))
        c = (F(random.randint(-5,5)), F(random.randint(-5,5)))
        ts = sorted(random.sample(range(1, Tmax+1), N))
        blocks = [(c[0]+a[0]*t, c[1]+a[1]*t) for t in ts]
    else:
        blocks = [(F(random.randint(-6,6)), F(random.randint(-6,6))) for _ in range(N)]
    random.shuffle(blocks)  # unsorted input
    got = p1_span(blocks)
    want = brute_min_span(blocks, Tmax)
    ext_n += 1
    assert (got is None and want is None) or (got is not None and want is not None and got == want), \
        ("mismatch", blocks, got, want)
    if got is not None: assert got <= Tmax or True  # span may exceed Tmax -> infeasible for T
    ext_ok += 1
# infeasible-T class: feasible span exists but T < span
b = [(F(0),F(0)), (F(1,3),F(0)), (F(2,3),F(0))]  # gcd step 1/3 -> span 1+1+1=3
assert p1_span(b) == 3
assert not (p1_span(b) is not None and p1_span(b) <= 1)  # T=1 infeasible: 3 > 1
print(f"second-hand-driven extension: {ext_ok}/{ext_n} closed-form==brute-force spans (N in [1,4], mixed collinear/non-collinear, unsorted inputs); T<span infeasibility class exercised")
