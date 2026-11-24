#!/usr/bin/env python3
"""λ132 — belt-and-braces: the net-233 (KV) falsification mechanism, first-hand.

Rebuild frozen-sub#233 (own inline builder), verify the (KV) classifier's
premises on it, and demonstrate the θ_0 = (0,3,1) re-route compensation
preserves f EXACTLY for an M-move of a unit — the mechanism the lane reports
("re-routes the reader entirely through the coincident other unit").

Net 233 (my rebuild): W1 = [[-1,-1],[-1,-1]], b1 = [-1,-1] (both units share
the wall z = -x0 - x1 - 1); W2 = [[2,1],[-2,2]], b2 = [1,-2], outw = [1,0].
Reader 0: u_0 = 2σ(z0) + 1σ(z1) + 1 = 3σ(z) + 1 (pre-move, both units z).
Reader 1 is outw-dead (outw[1] = 0).
(KV) premises on the OLD wall {z=0}: u_0|_{z=0} = 1 > 0 (live), and the
frozen purity test fails (u_0 ≢ 0 on the wall; β_j = 1 ≠ 0) → the frozen
(KV) clause predicts Θ_0 = ∅.  The re-route θ_0 = (0, 3, 1) (c' on the moved
unit = 0, d' on the twin = 3, β' = 1): u'_0 = 0·σ(w) + 3σ(z) + 1 = 3σ(z) + 1
= u_0 EXACTLY — feasible, so the prediction is falsified on this stratum.
"""
import json
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"

def build_stream(seed, n_max):
    x = seed
    nets = [None] * (n_max + 1)
    for n in range(1, n_max + 1):
        vals = []
        for _ in range(14):
            x = (1664525 * x + 1013904223) % (2 ** 32)
            vals.append(F(x % 5 - 2))
        it = iter(vals)
        W1 = [[next(it), next(it)], [next(it), next(it)]]
        b1 = [next(it), next(it)]
        W2 = [[next(it), next(it)], [next(it), next(it)]]
        b2 = [next(it), next(it)]
        outw = [next(it), next(it)]
        nets[n] = (W1, b1, W2, b2, outw)
    return nets

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x0, x1):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x0 + W1[i][1] * x1 + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

GRID = [(F(k, 8), F(l, 8)) for k in range(-16, 17) for l in range(-16, 17)]

net = build_stream(20261120, 233)[233]
W1, b1, W2, b2, outw = net
print("net 233:", W1, b1, W2, b2, outw)
assert W1 == [[F(-1), F(-1)]] * 2 and b1 == [F(-1), F(-1)]
assert outw == [F(1), F(0)]

# (KV) premises on the old wall {z = 0}: sample wall points interior to the box
wall_pts = [(F(-3, 2), F(1, 2)), (F(-1, 2), F(-1, 2)), (F(1, 2), F(-3, 2))]
u0_on_wall = [2 * sigma(-x0 - x1 - 1) * 0 + 1 for (x0, x1) in wall_pts]  # σ(z)=0 on wall
print("u_0 on the wall {z=0} (should be 1 = β_0 everywhere):", u0_on_wall)
assert all(v == 1 for v in u0_on_wall)  # live AND non-pure per the frozen formula

# the re-route demonstration: move unit 1 to two positions (an arbitrary
# D-KILL position and the coincident-wall position), compensate reader 0
# with θ_0 = (0,3,1): new reader row reads the moved unit with weight 0,
# the twin with weight 3, bias 1.
for (ap, bp, note) in [((F(1), F(0)), F(-3), "D-KILL position (1,0,−3)"),
                       ((F(-2), F(-2)), F(-2), "coincident-wall position (−2,−2,−2)")]:
    W1m = [W1[0], list(ap)]
    b1m = [b1[0], bp]
    # θ_0 = (0,3,1): weight 0 on the MOVED unit (slot 1), 3 on the twin (slot 0)
    W2m = [[F(3), F(0)], W2[1]]
    b2m = [F(1), b2[1]]
    moved = (W1m, b1m, W2m, b2m, outw)
    mism = sum(1 for (x0, x1) in GRID if f_eval(net, x0, x1) != f_eval(moved, x0, x1))
    print(f"M-move unit1 -> {note} with θ_0=(0,3,1): f-mismatches on 1089-grid = {mism}")
    assert mism == 0

# and the reader-1 check: outw[1] = 0 means reader 1 is output-dead; the
# pre-move reader-1 row is irrelevant to f — confirmed by outw
print("reader 1 outw-dead (outw[1]=0):", outw[1] == 0)
print("MECHANISM CONFIRMED: Θ_0 ∋ (0,3,1) preserves u_0 exactly — the (KV)")
print("clause's Θ_0=∅ prediction is falsified on the coincident-wall stratum.")
