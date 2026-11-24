#!/usr/bin/env python3
"""λ122 (unit 138) adversarial recount — INDEPENDENT re-verification of the
orchestrator's own verification computations (the two most-wanted targets):

  (1) The pair-74 exact grid verification (λ117 adjudication item 3):
      R(unit 1, β = −1) applied to frozen-sub net #532 (b1[1]: 1 → 0; the
      FORCED compensation b2[j] −= W2[j][1]·β: (−2,2) → (0,3)) must be
      f-equal to #380 on the ENTIRE [−4,4]² grid at step 1/8 (0 mismatches),
      while the row-only edit gives 136 mismatches and the bias-only edit 204.

  (2) The (D) designed-family hand check (λ117 adjudication item 2):
      W2 rows (1,0),(1,0), b2 = (1,1), outw = (1,−1) — identical live readers
      with cancelling outw — gives f ≡ 0, and the R-moved net stays f-equal
      on [−2,2]², yet BOTH live readers violate C-R* clause (1) (s_j = 1 > 0
      on {z ≤ 0}).

All arithmetic EXACT (fractions.Fraction). NO repo module imported (the net
builder + evaluator are re-implemented here from the frozen λ117/λ109
provenance description: LCG x ← 1664525·x + 1013904223 mod 2³²; per net 14
draws W1(4) b1(2) W2(4) b2(2) outw(2), each F(next % 5 − 2); frozen-sub
seed 20261120; σ(u) = max(0,u); output bias 0). Seconds-scale only.
"""
from fractions import Fraction as F

def lcg_stream(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def net_n(seed, n):
    """The pinned stream net #n (1-indexed), re-implemented from provenance."""
    g = lcg_stream(seed)
    def v(): return F(next(g) % 5 - 2)
    net = None
    for i in range(1, n + 1):
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        net = (W1, b1, W2, b2, outw)
    return net

def sigma(u):
    return u if u > 0 else F(0)

def forward(net, x1, x2):
    W1, b1, W2, b2, outw = net
    h = [sigma(W1[k][0] * x1 + W1[k][1] * x2 + b1[k]) for k in (0, 1)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in (0, 1)]
    return outw[0] * g[0] + outw[1] * g[1]   # output bias fixed 0

def show(net):
    W1, b1, W2, b2, outw = net
    return f"W1={W1} b1={b1} W2={W2} b2={b2} outw={outw}"

def grid_mismatches(net_a, net_b, M, step):
    """Exact count of grid points x ∈ [-M,M]² (step `step`, inclusive edges)
    where the two nets' f-values differ. Grid step 1/8 on [-4,4] → 65×65."""
    n_side = int(round(2 * M / step)) + 1
    mism = 0
    total = 0
    for i in range(n_side):
        x1 = F(-M) + F(i) * step
        for j in range(n_side):
            x2 = F(-M) + F(j) * step
            total += 1
            if forward(net_a, x1, x2) != forward(net_b, x1, x2):
                mism += 1
    return mism, total

def r_move(net, i, beta):
    """R(i, β): b1[i] += β; b2[j] -= W2[j][i]·β for both j. (λ117 §3)"""
    W1, b1, W2, b2, outw = net
    b1n = [b1[0], b1[1]]
    b2n = [b2[0], b2[1]]
    b1n[i] = b1[i] + beta
    for j in (0, 1):
        b2n[j] = b2[j] - W2[j][i] * beta
    return (W1, b1n, W2, b2n, outw)

print("=== (1) pair-74: frozen-sub #380 vs #532 (seed 20261120) ===")
n380 = net_n(20261120, 380)
n532 = net_n(20261120, 532)
print("#380:", show(n380))
print("#532:", show(n532))

# The adjudication's embedded parametric claims:
W1, b1, W2, b2, outw = n532
print("\n#532 b1[1] =", b1[1], "(adjudication claims 1)")
print("#532 b2    =", b2, "(adjudication claims (-2, 2))")
print("#532 W2[0] =", W2[0], "W2[1] =", W2[1])
moved = r_move(n532, 1, F(-1))
W1m, b1m, W2m, b2m, _ = moved
print("moved #532: b1[1] =", b1m[1], "b2 =", b2m, "(adjudication claims 0 / (0,3))")

# Grid checks on [-4,4]^2 step 1/8:
moved532 = r_move(n532, 1, F(-1))
m_full, tot = grid_mismatches(moved532, n380, 4, F(1, 8))
print(f"\ncoordinated edit (R(unit1, -1)) vs #380: {m_full} mismatches / {tot} grid points")

# row-only edit: b1[1]: 1 -> 0, b2 unchanged
rowonly = (n532[0], [n532[1][0], F(0)], n532[2], [n532[3][0], n532[3][1]], n532[4])
m_row, _ = grid_mismatches(rowonly, n380, 4, F(1, 8))
print(f"row-only edit (b1[1] 1->0)     vs #380: {m_row} mismatches (adjudication claims 136)")

# bias-only edit: b2 (−2,2) -> (0,3), b1 unchanged
biasonly = (n532[0], n532[1], n532[2], [F(0), F(3)], n532[4])
m_bias, _ = grid_mismatches(biasonly, n380, 4, F(1, 8))
print(f"bias-only edit (b2 -> (0,3))  vs #380: {m_bias} mismatches (adjudication claims 204)")

# also cross-check the forward direction the lane's T4 used: #380 · R(1, +1):
moved380 = r_move(n380, 1, F(1))
m_fwd, _ = grid_mismatches(moved380, n532, 4, F(1, 8))
print(f"#380 · R(unit1, +1) vs #532: {m_fwd} mismatches (T4: f-equality both = max(0,2y))")

# HYPOTHESIS TEST (λ122): are the adjudication's 136/204 the STEP-1/2 counts?
m_row_half, t_half = grid_mismatches(rowonly, n380, 4, F(1, 2))
m_bias_half, _ = grid_mismatches(biasonly, n380, 4, F(1, 2))
print(f"row-only  vs #380 on [-4,4]^2 step 1/2 ({t_half} pts): {m_row_half} mismatches (claimed 136)")
print(f"bias-only vs #380 on [-4,4]^2 step 1/2: {m_bias_half} mismatches (claimed 204)")
# and step 1/4 for completeness (should be 528 / 792 by the region structure):
m_row_q, _ = grid_mismatches(rowonly, n380, 4, F(1, 4))
m_bias_q, _ = grid_mismatches(biasonly, n380, 4, F(1, 4))
print(f"row-only/bias-only vs #380 on [-4,4]^2 step 1/4: {m_row_q} / {m_bias_q}")

# sanity: do #380 and #532 both compute max(0, 2y) globally on a coarse grid?
def max02y(net, x1, x2):
    return 2 * x2 if x2 > 0 else F(0)
bad = 0
for i in range(-16, 17):
    for j in range(-16, 17):
        x1, x2 = F(i), F(j)
        if forward(n380, x1, x2) != max02y(n380, x1, x2): bad += 1
        if forward(n532, x1, x2) != max02y(n532, x1, x2): bad += 1
print(f"#380/#532 vs max(0,2y) on [-16,16]^2 int grid: {bad} mismatches")

print("\n=== (2) the (D) designed family: identical live readers, cancelling outw ===")
# The designed family per the λ117 lane + the adjudication's hand check:
# readers W2 = [[1,0],[1,0]], b2 = (1,1), outw = (1,-1); moving unit 0
# (row (1,0), b1[0] = 0); unit 1 a dead padding unit (row (0,0), b1[1]=0).
W1d = [[F(1), F(0)], [F(0), F(0)]]; b1d = [F(0), F(0)]
W2d = [[F(1), F(0)], [F(1), F(0)]]; b2d = [F(1), F(1)]
outwd = [F(1), F(-1)]
dnet = (W1d, b1d, W2d, b2d, outwd)
# f_old on a grid: should be σ(σ(x)+1) − σ(σ(x)+1) ≡ 0
vals = set()
for i in range(-8, 9):
    for j in range(-8, 9):
        vals.add(forward(dnet, F(i), F(j)))
print("f_old value set over [-8,8]^2 int grid:", vals)

# R-moved net (unit 0, β = 1): b1[0] -> 1, b2[j] -= 1·1 -> (0, 0)
dmoved = r_move(dnet, 0, F(1))
vals2 = set()
mism_d = 0
for i in range(-8, 9):
    for j in range(-8, 9):
        v2 = forward(dmoved, F(i), F(j))
        vals2.add(v2)
        if v2 != forward(dnet, F(i), F(j)):
            mism_d += 1
print("f_new value set over same grid:", vals2, "| f_old vs f_new mismatches:", mism_d)

# grid f-equality on [-2,2]^2 step 1/8 (the adjudication's stated check):
m_d, t_d = grid_mismatches(dmoved, dnet, 2, F(1, 8))
print(f"designed family moved-vs-old on [-2,2]^2 step 1/8: {m_d} mismatches / {t_d}")

# C-R* clause (1) check, by hand: live readers j have c_j = W2[j][0] = 1 ≠ 0,
# outw[j] ≠ 0 → live. s_j(x) = W2[j][1]·h_1(x) + b2[j] = 0·h_1 + 1 = 1 > 0
# everywhere, in particular on {z ≤ 0} = {x1 ≤ 0}. BOTH live readers violate
# clause (1); yet f is preserved (the cancellation).
# exhibit the per-reader g_j mismatch that the decoupled test would flag:
z = F(-1)  # an interior point of {z < 0}, β = 1 > 0
t_z = sigma(z + 1) - 1  # = σ(z+β) − β = 0 − 1 = −1 ≠ 0  (perturbation nonzero)
print("at x1 = -1: perturbation t =", t_z,
      "| old reader pre-act s_j =", F(1), "> 0 → clause (1) violated by BOTH live readers;",
      "yet g_0 ≡ g_1 identically (identical readers) so f = g_0 − g_1 ≡ 0.")
