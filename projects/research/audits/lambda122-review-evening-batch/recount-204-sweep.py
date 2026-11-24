#!/usr/bin/env python3
"""λ122: brute-force sweep — which (edit, reference, grid) combination around
pair 74 yields exactly (row-only 136, bias-only 204) as the λ117 adjudication
claims?  All exact Fractions; independent re-implementation (no repo imports)."""
from fractions import Fraction as F
from itertools import product

def lcg_stream(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def net_n(seed, n):
    g = lcg_stream(seed)
    def v(): return F(next(g) % 5 - 2)
    net = None
    for i in range(1, n + 1):
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        net = (W1, b1, W2, b2, outw)
    return net

def sigma(u): return u if u > 0 else F(0)

def forward(net, x1, x2):
    W1, b1, W2, b2, outw = net
    h = [sigma(W1[k][0]*x1 + W1[k][1]*x2 + b1[k]) for k in (0,1)]
    g = [sigma(W2[j][0]*h[0] + W2[j][1]*h[1] + b2[j]) for j in (0,1)]
    return outw[0]*g[0] + outw[1]*g[1]

def grid_pts(step):
    n = int(round(8 / step)) + 1
    for i in range(n):
        for j in range(n):
            yield F(-4) + F(i)*step, F(-4) + F(j)*step

def count_mism(a, b, step):
    return sum(1 for x, y in grid_pts(step) if forward(a, x, y) != forward(b, x, y))

n380 = net_n(20261120, 380)
n532 = net_n(20261120, 532)
# coordinated move M = #532 · R(1, -1):
W1, b1, W2, b2, outw = n532
M = (W1, [b1[0], b1[1] - 1], W2, [b2[0] - W2[0][1]*F(-1), b2[1] - W2[1][1]*F(-1)], outw)

def edit(net, where, val):
    W1, b1, W2, b2, outw = net
    W1 = [r[:] for r in W1]; b1 = b1[:]; W2 = [r[:] for r in W2]; b2 = b2[:]; outw = outw[:]
    if where == 'b1[1]': b1[1] = val
    elif where == 'b2[0]': b2[0] = val
    elif where == 'b2[1]': b2[1] = val
    elif where == 'b2': b2 = val[:]
    return (W1, b1, W2, b2, outw)

refs = {'#380': n380, '#532': n532, 'moved M': M}
# natural single edits from each source:
edits = {
    'from#532 b1[1]->0 (row-only)':   (n532, edit(n532, 'b1[1]', F(0))),
    'from#532 b2->(0,3) (bias-only)':(n532, edit(n532, 'b2', [F(0), F(3)])),
    'from#532 b2[0]->0 only':         (n532, edit(n532, 'b2[0]', F(0))),
    'from#380 b1[1]->1 (row-only)':   (n380, edit(n380, 'b1[1]', F(1))),
    'from#380 b2[0]->-2 (bias-only)': (n380, edit(n380, 'b2[0]', F(-2))),
    'from#380 b2->(-2,0)':           (n380, edit(n380, 'b2', [F(-2), F(0)])),
    'from M b1[1]->1':                (M, edit(M, 'b1[1]', F(1))),
    'from M b2->(-2,2)':              (M, edit(M, 'b2', [F(-2), F(2)])),
}
print(f"{'edit':38s} {'ref':9s} {'step1/2':>8s} {'step1/8':>8s}")
for (ename, (src, enet)), (rname, rnet) in product(edits.items(), refs.items()):
    c_half = count_mism(enet, rnet, F(1, 2))
    c_eighth = count_mism(enet, rnet, F(1, 8))
    marker = '  <== 136@1/2' if c_half == 136 else ('  <== 204?' if c_half == 204 else '')
    marker += '  <==136@1/8' if c_eighth == 136 else ('  <==204@1/8?' if c_eighth == 204 else '')
    print(f"{ename:38s} {rname:9s} {c_half:8d} {c_eighth:8d}{marker}")
