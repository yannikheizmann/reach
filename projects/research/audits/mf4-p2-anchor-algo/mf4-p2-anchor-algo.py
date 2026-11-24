"""MF-4 Q1 (p>=2): the determining-anchor algorithm vs brute force.

THEOREM UNDER TEST: for fixed p, bounded-T exact multiset
feasibility is decidable in polynomial time (in N and T, unary).
Any feasible solution's degree-<=p polynomial g is uniquely
determined by any p+1 of its (position, value) points
(nonsingular Vandermonde, positions distinct). So enumerate every
(p+1)-copy x (p+1)-position anchor: C(N,3)*C(T,3)*6 candidate
parabolas for p=2. For each fitted g, every copy of value v has
at most 2 integer candidate positions in [1,T] (closed form over
Q; constant g -> all positions); placement = bipartite matching.
Complete: a feasible solution is witnessed by any 3 of its
points, which the enumeration hits; sound: matching is exact.

Cross-checked instance-by-instance against the census brute force
(orders x t-maps) on the same distributions + degenerate edges.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
import random


def fit_quad(pairs):
    """Unique quadratic through 3 (t, v) pairs, t distinct."""
    (t1, v1), (t2, v2), (t3, v3) = pairs
    a = F(1, 1)
    # solve via divided differences (exact)
    dd1 = (v2 - v1) / F(t2 - t1)
    dd2 = (v3 - v2) / F(t3 - t2)
    a = (dd2 - dd1) / F(t3 - t1)
    b = dd1 - a * (t1 + t2)
    c = v1 - a * t1 * t1 - b * t1
    assert v2 == a * t2 * t2 + b * t2 + c
    assert v3 == a * t3 * t3 + b * t3 + c
    return a, b, c


def candidates(a, b, c, v, T):
    """All integer t in [1,T] with g(t) = v (<=2, or all if const)."""
    if a == 0 and b == 0:
        return list(range(1, T + 1)) if v == c else []
    if a == 0:
        t = (v - c) / b
        return [t] if t.denominator == 1 and 1 <= t <= T else []
    disc = b * b - 4 * a * (c - v)
    if disc < 0:
        return []
    num, den = disc.numerator, disc.denominator
    rn, rd = num // 1, den
    import math
    rn = math.isqrt(num)
    rd = math.isqrt(den)
    if rn * rn != num or rd * rd != den:
        return []
    s = F(rn, rd)
    out = []
    for sign in (1, -1):
        t = (-b + sign * s) / (2 * a)
        if t.denominator == 1 and 1 <= t <= T:
            out.append(t)
    return out


def bipartite_match(cands):
    """cands: list of candidate lists; True iff SDR exists."""
    n = len(cands)
    match = {}  # position -> copy index

    def aug(i, seen):
        for p in cands[i]:
            if p in seen:
                continue
            seen.add(p)
            if p not in match or aug(match[p], seen):
                match[p] = i
                return True
        return False

    for i in range(n):
        if not aug(i, set()):
            return False
    return True


def feasible_anchor(multiset, T):
    """Exact bounded-T feasibility via anchor enumeration (p=2)."""
    N = len(multiset)
    if T < N:
        return False
    if N <= 3:
        return True  # any 3 points fit a quadratic; T>=N checked
    idx3 = list(combinations(range(N), 3))
    pos3 = list(combinations(range(1, T + 1), 3))
    for ci in idx3:
        for tp in pos3:
            for perm in permutations(range(3)):
                pairs = [(tp[k], multiset[ci[perm[k]]]) for k in range(3)]
                a, b, c = fit_quad(pairs)
                cands = [candidates(a, b, c, v, T) for v in multiset]
                if any(len(x) == 0 for x in cands):
                    continue
                if bipartite_match(cands):
                    return True
    return False


# ---- brute-force oracle (independent: orders x t-maps) ----
def feasible_brute(multiset, T):
    N = len(multiset)
    if T < N:
        return False
    for perm in set(permutations(multiset)):
        for ts in combinations(range(1, T + 1), N):
            (t0, t1, t2), (v0, v1, v2) = ts[:3], perm[:3]
            dd1 = F(v1 - v0, t1 - t0)
            dd2 = F(v2 - v1, t2 - t1)
            a = (dd2 - dd1) / F(t2 - t0)
            b = dd1 - a * (t0 + t1)
            c = v0 - a * t0 * t0 - b * t0
            if all(v == a * t * t + b * t + c for t, v in zip(ts, perm)):
                return True
    return False


def main():
    random.seed(4242)
    agree = disagree = 0
    # grid: same shape as the census
    for N in (3, 4, 5):
        for T in (N, N + 2, N + 4, N + 6):
            for _ in range(25):
                vals = [F(random.randint(0, 12)) for _ in range(N)]
                fa, fb = feasible_anchor(vals, T), feasible_brute(vals, T)
                if fa == fb:
                    agree += 1
                else:
                    disagree += 1
                    print(f"DISAGREE N={N} T={T} {vals} anchor={fa} brute={fb}")
    # distinct rationals
    for T in (5, 9, 11):
        for _ in range(15):
            vals = [F(random.randint(0, 30), random.choice([1, 3, 7]))
                    for _ in range(5)]
            fa, fb = feasible_anchor(vals, T), feasible_brute(vals, T)
            if fa == fb:
                agree += 1
            else:
                disagree += 1
                print(f"DISAGREE rational T={T} {vals} anchor={fa} brute={fb}")
    # degenerate edges
    edges = [
        ([F(5)] * 4, 4, True),          # constant quad
        ([F(4), F(4), F(4), F(7)], 8, False),   # multiplicity 3
        ([F(3), F(3), F(7), F(7)], 5, True),    # mult 2 x 2 if placeable
        ([F(1), F(2), F(3)], 3, True),          # N=3 always
        ([F(1), F(2), F(3), F(4), F(5)], 5, True),   # consecutive
        ([F(0), F(2), F(6), F(12), F(20)], 5, True),  # t^2+t values at 0..4
        ([F(1), F(2), F(3), F(5)], 3, False),   # T < N
        ([F(-4), F(-1), F(0), F(5)], 6, None),  # unknown, check agreement
    ]
    for vals, T, expect in edges:
        fa, fb = feasible_anchor(vals, T), feasible_brute(vals, T)
        ok = fa == fb and (expect is None or fa == expect)
        if ok:
            agree += 1
        else:
            disagree += 1
            print(f"EDGE FAIL {vals} T={T} anchor={fa} brute={fb} expect={expect}")
    print(f"[mf4-p2-anchor] agree={agree} disagree={disagree}")


if __name__ == "__main__":
    main()
