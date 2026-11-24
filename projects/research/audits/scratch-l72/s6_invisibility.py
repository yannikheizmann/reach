"""S6: scan-invisibility (remit item iv).

(a) Window-7 miss reconstruction: on the 1/16-ONLY grid, k=1's 11/12
    and k=3's -14/15, -1/12 lie strictly between grid points; verify
    the flanking 1/16 keys are EQUAL (no jump interval) while the
    event value itself has a different canon (wall-only).
(b) Constructed irrational-parallelism net: search small-integer
    [2,2,2,1] nets for a moving-vs-moving ED3 quadratic with positive
    NON-SQUARE discriminant and an in-range root; then bracket the
    irrational root tightly with rationals and verify canon is constant
    across the bracket (no side-type jump -> invisible to ANY
    rational grid, no jump interval can arise).
"""
import importlib.util, math
from fractions import Fraction as F
from itertools import product

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
fc1 = _load("fc1", E028 + "/run_fc1.py")
EPS = F(1, 2 ** 20)


def net_at_o(net, o):
    W3 = net.layers[2]
    return fc1.rp.Net(net.sizes, list(net.layers[:2]) +
                      [([[o, W3[0][0][1]]], list(W3[1]))])


def canon_at(net, o):
    n2 = net_at_o(net, o)
    fb._dp_cache.clear()
    key = fb.type_key(n2)
    fb._dp_cache.clear()
    return fb.canonical(key)


print("=== (a) window-7 miss reconstruction (1/16-only grid) ===")
cases = [(1, F(11, 12)), (3, F(-14, 15)), (3, F(-1, 12))]
for k, v in cases:
    net, _ = fc1.random_net(k)
    lo = F(math.floor(v * 16), 16)
    hi = F(math.floor(v * 16) + 1, 16)
    assert lo < v < hi
    c_lo = canon_at(net, lo)
    c_hi = canon_at(net, hi)
    c_v = canon_at(net, v)
    print(f"k={k} v={v}: 1/16-flanks ({lo},{hi}) canon equal="
          f"{c_lo == c_hi}  canon(v) differs from flanks="
          f"{c_v != c_lo}  -> scan-invisible={c_lo == c_hi and c_v != c_lo}")

print("\n=== (b) constructed irrational-parallelism net ===")


def moving_lines_class(a, b, c, d, u, cls):
    """moving difference-line directions for a [2,2,2,1] identity-W1
    net with W2=[[a,b],[c,d]], outw=(swept,u). Returns list of
    (A0,A1,B0,B1) with direction (A0 o + B0, A1 o + B1)."""
    forms = {(0, 0): ((0, 0), (0, 0)), (0, 1): ((0, b), (0, d)),
             (1, 0): ((a, 0), (c, 0)), (1, 1): ((a, b), (c, d))}
    out = []
    for s in [(0, 1), (1, 0), (1, 1)]:
        (r0x, r0y) = forms[s][0]
        (r1x, r1y) = forms[s][1]
        if cls == "f":
            w1 = u
        elif cls == "P":
            w1 = u if u > 0 else None
        else:
            w1 = -u if u < 0 else None
        if w1 is None:
            continue
        for d0, d1 in ((1, -1), (1, 1)):
            if d0 == 0 and d1 == 0:
                continue
            A = (d0 * r0x, d0 * r0y)
            B = (d1 * w1 * r1x, d1 * w1 * r1y)
            if A == (0, 0):
                continue
            out.append((A[0], A[1], B[0], B[1]))
    return out


def find_irr_net():
    rng = range(-3, 4)
    for a, b, c, d, u in product(rng, rng, rng, rng, rng):
        if 0 in (a, b, c, d, u):
            continue
        for cls in ("f", "P", "Q"):
            ms = moving_lines_class(a, b, c, d, u, cls)
            for i in range(len(ms)):
                for j in range(i + 1, len(ms)):
                    A1, B1 = ms[i][:2], ms[i][2:]
                    A2, B2 = ms[j][:2], ms[j][2:]
                    qa = A1[0] * A2[1] - A1[1] * A2[0]
                    qb = A1[0] * B2[1] + B1[0] * A2[1] - \
                        A1[1] * B2[0] - B1[1] * A2[0]
                    qc = B1[0] * B2[1] - B1[1] * B2[0]
                    if qa == 0:
                        continue
                    disc = qb * qb - 4 * qa * qc
                    if disc <= 0:
                        continue
                    nd = math.isqrt(disc.numerator)
                    dd = math.isqrt(disc.denominator)
                    if nd * nd == disc.numerator and \
                            dd * dd == disc.denominator:
                        continue        # rational root: not our case
                    for sgn in (1, -1):
                        ostar = (-qb + sgn * math.sqrt(float(disc))) \
                            / (2 * qa)
                        if -6 < ostar < 6:
                            return (a, b, c, d, u, cls, qa, qb, qc,
                                    disc, sgn)
    return None


hit = find_irr_net()
if hit is None:
    print("no irrational-parallelism net found in search box")
else:
    a, b, c, d, u, cls, qa, qb, qc, disc, sgn = hit
    print(f"net: W2=[[{a},{b}],[{c},{d}]] u={u} class={cls}")
    print(f"det quadratic: {qa} o^2 + {qb} o + {qc}; disc={disc} "
          f"(non-square, positive)")
    # exact irrational root via quadratic bracketing to 2^-48
    lo, hi = F(-6), F(6)
    # binary search on the sign of q(o) = qa o^2 + qb o + qc using
    # exact evaluation with Fraction, comparing against the irrational
    # root via  q(mid) sign and vertex side; use float to pick side.
    import struct
    r_float = (-qb + sgn * math.sqrt(float(disc))) / (2 * qa)
    for _ in range(60):
        mid = (lo + hi) / 2
        if float(mid) < r_float:
            lo = mid
        else:
            hi = mid
    print(f"irrational root o* ~ {r_float:.9f}, bracket width "
          f"{float(hi - lo):.2e}")
    # build the net (b1, b2 arbitrary nonzero small)
    net = fc1.rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(1), F(-2)]),
        ([[F(a), F(b)], [F(c), F(d)]], [F(3), F(-1)]),
        ([[F(7, 2), F(u)]], [F(0)]),
    ])
    vals = [lo, (lo + hi) / 2, hi]
    cs = [canon_at(net, x) for x in vals]
    print("canon at bracket lo / mid / hi:",
          "all equal" if len(set(map(str, cs))) == 1 else "DIFFER")
    print("-> no side-type jump across the irrational root: "
          f"{len(set(map(str, cs))) == 1}")
