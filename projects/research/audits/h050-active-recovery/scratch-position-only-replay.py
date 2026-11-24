#!/usr/bin/env python3
"""H050-P1 adjudication scratch (2026-11-23): positions-only replay
of arm R's draw stream, testing the §8 answer-independence claim
first-hand. The pinning certificate is abstract: a gap PINS when it
has >= 2 distinct constraints among {its distinct query points, its
known-valued boundary candidates}; pinning marks both boundary
candidates known. NO oracle, NO values — if the halt indices match
the fired probe's R totals for both D=48 nets (and D=1), the halt
moment is provably a function of (seed, grid, lattice) alone, and
the identical bump-1/2 / bump-1/8 totals are the direct empirical
confirmation. Also yields the falsifiable prediction R(nu) = 5 (D=1
lattice, same seed) BEFORE the fire's nu net lands."""
import random
import sys
from bisect import bisect_right
from fractions import Fraction as F
from math import gcd

sys.set_int_max_str_digits(200000)

BOX_LO, BOX_HI = F(-2), F(2)
R_SEED, R_GRID = 20261123, 1 << 20


def candidates(D):
    s = set()
    for q in range(1, D + 1):
        for p in range(-2 * q + 1, 2 * q):
            if gcd(p, q) == 1:
                s.add(F(p, q))
    return sorted(s)


def position_only_R(D, cap=1 << 18):
    """Replay the seeded draw stream; return the query index at which
    the abstract (positions-only) pin fixpoint reaches all-pinned."""
    cands = candidates(D)
    C, G = len(cands), len(cands) + 1
    n_pts = [0] * G            # distinct points per gap
    cand_known = [False] * C
    pinned = [False] * G
    n_pinned, seen = 0, set()
    rng = random.Random(R_SEED)
    K = R_GRID
    queries = 0
    while n_pinned < G and queries < cap:
        k = rng.randint(-2 * K, 2 * K)
        x = F(k, K)
        queries += 1
        if x in seen:
            continue
        seen.add(x)
        wl = []
        if x == BOX_LO:
            n_pts[0] += 1
            wl.append(0)
        elif x == BOX_HI:
            n_pts[C] += 1
            wl.append(C)
        else:
            i = bisect_right(cands, x)
            if i > 0 and cands[i - 1] == x:
                if not cand_known[i - 1]:
                    cand_known[i - 1] = True
                    wl.extend([i - 1, i])
            else:
                n_pts[i] += 1
                wl.append(i)
        while wl:
            i = wl.pop()
            if not (0 <= i < G) or pinned[i]:
                continue
            cons = n_pts[i]
            if i > 0 and cand_known[i - 1]:
                cons += 1
            if i < C and cand_known[i]:
                cons += 1
            if cons >= 2:
                pinned[i] = True
                n_pinned += 1
                if i > 0 and not cand_known[i - 1]:
                    cand_known[i - 1] = True
                    wl.extend([i - 2, i - 1])
                if i < C and not cand_known[i]:
                    cand_known[i] = True
                    wl.extend([i, i + 1])
    return queries, n_pinned, G


for D in (1, 48, 96, 384):
    q, np_, G = position_only_R(D)
    print(f"D={D:>3}: positions-only R halt at query {q} "
          f"(pinned {np_}/{G}, {'ALL' if np_ == G else 'cap-exhausted'})",
          flush=True)
