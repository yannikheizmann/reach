"""MF-4 p=2, d=1 feasibility census (scratch, exact arithmetic).
Question: for random multisets of N rationals, how often does a
quadratic g(t)=a t^2 + b t + c fit ALL values exactly at strictly
increasing integer positions within T? Brute force over orders x
t-maps; feasibility per (order, t-map) = quadratic through the
first 3 fitted points must pass through the rest."""
from fractions import Fraction as F
from itertools import permutations, combinations
import random

def feasible_at(blocks_vals, t):
    """Values in POSITION order; positions t (strictly incr ints).
    Return True iff a quadratic passes through all (t_i, v_i)."""
    # solve a,b,c from first 3 points
    (t0,t1,t2), (v0,v1,v2) = t[:3], blocks_vals[:3]
    d01 = F(t1-t0); d02 = F(t2-t0); d12 = F(t2-t1)
    # Lagrange-style: a = (v2 - v1)/d12 - (v1 - v0)/d01) / (t2 - t0)
    a = ((v2-v1)/d12 - (v1-v0)/d01) / (t2-t0)
    b = (v1-v0)/d01 - a*(t0+t1)
    c = v0 - a*t0*t0 - b*t0
    return all(v == a*ti*ti + b*ti + c for ti, v in zip(t, blocks_vals))

def feasible(multiset, T):
    N = len(multiset)
    if max(multiset.count(v) for v in set(multiset)) > 2:
        return False  # quadratic hits each value <= 2 times
    for perm in set(permutations(multiset)):
        for ts in combinations(range(1, T+1), N):
            if feasible_at(list(perm), list(ts)):
                return True
    return False

random.seed(2026)
results = {}
for N in (3, 4, 5):
    for T in (N, N+2, N+4, N+6):
        feas = 0; total = 0
        for _ in range(40):
            vals = [F(random.randint(0, 12)) for _ in range(N)]
            total += 1
            if feasible(vals, T): feas += 1
        results[(N, T)] = (feas, total)
        print(f"N={N} T={T}: {feas}/{total} feasible", flush=True)
# also a generic-distinct check: all-distinct random rationals, N=5
for T in (5, 9, 11):
    feas = 0
    for _ in range(20):
        vals = [F(random.randint(0,30), random.choice([1,3,7])) for _ in range(5)]
        if all(vals.count(v) == 1 for v in vals) and feasible(vals, T): feas += 1
    print(f"N=5 all-distinct rationals T={T}: {feas}/20 feasible", flush=True)
