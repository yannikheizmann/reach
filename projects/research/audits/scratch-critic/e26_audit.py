# E26 independent audit: M007 §6.7(λ7)/(λ3) peak identity + family Z' laws.
# Exact arithmetic only (fractions.Fraction). No repo probe modules imported.

from fractions import Fraction as F

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
NONZERO_TS = [t for t in TS if t != 0]
LO, HI = F(-2), F(2)


def tent_peak(a1, b1, a2, b2, lo=LO, hi=HI):
    """Exact max over w in [lo,hi] of min(a1*w+b1, a2*w+b2).

    min of two affine functions is concave PL; its max over the interval
    is attained at the crossing (if inside) or at an endpoint. Exact
    enumeration over those candidates.
    """
    cands = [lo, hi]
    if a1 != a2:
        wc = F(-(b1 - b2), 1) / (a1 - a2)  # crossing: a1*w+b1 = a2*w+b2
        if lo < wc < hi:
            cands.append(wc)
    best = None
    argbest = None
    for w in cands:
        v = min(a1 * w + b1, a2 * w + b2)
        if best is None or v > best:
            best, argbest = v, w
    return best, argbest


def child_point_and_margin(a1, b1, a2, b2, lo=LO, hi=HI):
    """Child point z1 = w1 (zero of entry 1). Kept entries at z1:
    drop any entry whose value at z1 is exactly 0; add box slacks."""
    z1 = -b1 / a1
    vals = [a1 * z1 + b1, a2 * z1 + b2]
    kept = [v for v in vals if v != 0]
    kept += [z1 - lo, hi - z1]  # box slacks
    m1 = min(kept)
    return z1, m1, kept


print("=" * 78)
print("FAMILY Q: e1 = (1+t)w + t,  e2 = -w - t,  box w in [-2,2]")
print("=" * 78)
Q_rows = []
for t in TS:
    a1, b1 = 1 + t, t
    a2, b2 = -1, -t
    tN, arg = tent_peak(a1, b1, a2, b2)
    w1 = -b1 / a1
    w2 = -b2 / a2
    g = w2 - w1
    kappa = -(a1 * a2) / (a1 - a2)
    ident = kappa * g
    z1, m1, kept = child_point_and_margin(a1, b1, a2, b2)
    reg_tN = -t * t / (2 + t)
    reg_g = -t * t / (1 + t)
    reg_kappa = (1 + t) / (2 + t)
    reg_z1 = -t / (1 + t)
    ok_tN = (tN == reg_tN) and (tN == ident)
    ok_rest = (g == reg_g) and (kappa == reg_kappa) and (z1 == reg_z1)
    # registered child margin: 2 at t=0, else -t^2/(1+t)
    reg_m1 = F(2) if t == 0 else -t * t / (1 + t)
    ok_m1 = (m1 == reg_m1)
    Q_rows.append((t, tN, ident, kappa, g, z1, m1, kept))
    print(f"t = {t}")
    print(f"  tent-peak t_N      = {tN}   (attained at w = {arg})")
    print(f"  kappa*g           = {ident}")
    print(f"  zeros w1,w2       = {w1}, {w2}   gap g = {g}")
    print(f"  kappa             = {kappa}")
    print(f"  z1, m1            = {z1}, {m1}   kept entries: {kept}")
    print(f"  checks: t_N == -t^2/(2+t) & == kappa*g: {ok_tN}; "
          f"g/kappa/z1 match: {ok_rest}; m1 match: {ok_m1}")

print()
print("Q child-margin slopes (2 - m1)/|t| at nonzero t:")
for t in NONZERO_TS:
    row = next(r for r in Q_rows if r[0] == t)
    slope = (2 - row[6]) / abs(t)
    print(f"  t = {t}: (2 - m1)/|t| = {slope} = {float(slope):.6f}")
print(f"  m1(0) = {next(r for r in Q_rows if r[0] == 0)[6]}")

print()
print("=" * 78)
print("FAMILY Q2: e1 = (1+t)w + t^2,  e2 = -(1-t)w + t^2,  box w in [-2,2]")
print("=" * 78)
Q2_rows = []
for t in TS:
    a1, b1 = 1 + t, t * t
    a2, b2 = -(1 - t), t * t
    tN, arg = tent_peak(a1, b1, a2, b2)
    w1 = -b1 / a1
    w2 = -b2 / a2
    g = w2 - w1
    kappa = -(a1 * a2) / (a1 - a2)
    ident = kappa * g
    z1, m1, kept = child_point_and_margin(a1, b1, a2, b2)
    reg_tN = t * t
    reg_g = 2 * t * t / (1 - t * t)
    reg_kappa = (1 - t * t) / 2
    reg_m1 = F(2) if t == 0 else 2 * t * t / (1 + t)
    ok_tN = (tN == reg_tN) and (tN == ident)
    ok_rest = (g == reg_g) and (kappa == reg_kappa)
    ok_m1 = (m1 == reg_m1)
    Q2_rows.append((t, tN, ident, kappa, g, z1, m1, kept))
    print(f"t = {t}")
    print(f"  tent-peak t_N      = {tN}   (attained at w = {arg})")
    print(f"  kappa*g           = {ident}")
    print(f"  zeros w1,w2       = {w1}, {w2}   gap g = {g}")
    print(f"  kappa             = {kappa}")
    print(f"  z1, m1            = {z1}, {m1}   kept entries: {kept}")
    print(f"  checks: t_N == t^2 & == kappa*g: {ok_tN}; "
          f"g/kappa match: {ok_rest}; m1 match: {ok_m1}")

print()
print("Q2 child-margin slopes (2 - m1)/|t| at nonzero t:")
for t in NONZERO_TS:
    row = next(r for r in Q2_rows if r[0] == t)
    slope = (2 - row[6]) / abs(t)
    print(f"  t = {t}: (2 - m1)/|t| = {slope} = {float(slope):.6f}")
print(f"  m1(0) = {next(r for r in Q2_rows if r[0] == 0)[6]}")

print()
print("=" * 78)
print("FAMILY Z': walls x2 >= t, x1 >= t; A = (1-t)x2 - t, B = (1-t)x1 - t;")
print("sigma = (-1,-1); box |x| <= 2.  sigma_aA = t - (1-t)*x2.")
print("=" * 78)
for t in [F(1, 4), F(-1, 2)]:
    # region: x >= t (walls) and |x| <= 2 (box) -> x2 in [max(t,-2), 2] = [t, 2]
    lo = max(t, F(-2))
    coef = 1 - t  # coefficient of x2 in t - (1-t)x2, negated: -(1-t)
    assert coef > 0, "coefficient must be positive so max is at x2 = lo"
    smax = t - coef * lo  # maximize over [lo, 2]: decreasing in x2
    assert smax == t * t
    # also verify at the other endpoint it's smaller (sanity of the max)
    send = t - coef * 2
    assert send < smax
    reg_s = t * t
    apex = (t / (1 - t), t / (1 - t))
    wallF = apex[1] - t  # wall F: x2 >= t
    wallG = apex[0] - t  # wall G: x1 >= t
    reg_wall = t * t / (1 - t)
    print(f"t = {t}")
    print(f"  max over x2 in [{lo}, 2] of t - (1-t)x2 = {smax}  == t^2: "
          f"{smax == reg_s}   (s(t) = {smax})")
    print(f"  apex = {apex}")
    print(f"  wall values: F={wallF}, G={wallG};  == t^2/(1-t): "
          f"{wallF == reg_wall and wallG == reg_wall};  > 0: "
          f"{wallF > 0 and wallG > 0}")
