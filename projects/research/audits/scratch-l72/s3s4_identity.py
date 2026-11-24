"""S3/S4: wall-mechanism decomposition, the b1-weighted cross-parent
identity, and the b2-sign correlation (remit item iii).

For every non-zero confirmed wall (from the frozen results JSON):
  - recompute canon at v-eps, v, +eps: confirm wall-only with EQUAL
    flanking keys (remit item iv, per-wall);
  - mech from diff_parts(at-wall vs side) -> which globs flipped;
  - enumerate the degenerate (class, parent, combo-pair) monomials at
    o*=v (equal gradient rows), compute the degenerate constant c*;
  - verify the identity  c* == sum_beta w_j b2[j]  (b1-weighted
    cross-parent identity; exact);
  - verify: small_glob flipped  <=>  some degenerate pair has c*==0;
  - record sign(b2) per net vs both-globs/big-only pattern.
"""
import importlib.util, json, os
from fractions import Fraction as F
from itertools import combinations, product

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
T = fb.T
EPS = F(1, 2 ** 20)
PARENTS = [(0, 0), (0, 1), (1, 0), (1, 1)]

R = json.load(open(
    "/Users/yannikheizmann/github/research/experiments/"
    "exp-036-outw-wall-carrier/results-e036.json"))


def net_at_o(net, o):
    W3 = net.layers[2]
    return fc1.rp.Net(net.sizes, list(net.layers[:2]) +
                      [([[o, W3[0][0][1]]], list(W3[1]))])


def rawkey(net, o):
    n2 = net_at_o(net, o)
    fb._dp_cache.clear()
    k = fb.type_key(n2)
    fb._dp_cache.clear()
    return k


def masked(net, j, s):
    W2, b2, b1 = net.layers[1][0], net.layers[1][1], net.layers[0][1]
    r = [F(0), F(0)]
    bb = F(b2[j])
    for i in range(2):
        if s[i] == 1:
            r[0] += F(W2[j][i]) * F(net.layers[0][0][i][0])
            r[1] += F(W2[j][i]) * F(net.layers[0][0][i][1])
            bb += F(W2[j][i]) * F(b1[i])
    return ((r[0], r[1]), bb)


def class_rows_wts(cls, u):
    if cls == "P":
        return [0] + ([1] if u > 0 else []), (F(1), u if u > 0 else None)
    if cls == "Q":
        return [0] + ([1] if u < 0 else []), (F(-1), -u if u < 0 else None)
    return [0, 1], (F(1), u)


def degenerate_records(net, v):
    """All (cls, s, comboA, comboB, cstar) whose two monomial terms have
    EQUAL gradient rows at o=v (difference row vanishes), per correct
    class pools."""
    u = F(net.layers[2][0][0][1])
    b2 = [F(x) for x in net.layers[1][1]]
    out = []
    for s in PARENTS:
        for cls in ("P", "Q", "f"):
            rows, wts = class_rows_wts(cls, u)
            if not valid(cls, v):
                continue
            combos = list(product((0, 1), repeat=len(rows)))
            terms = {}
            for c in combos:
                g = [F(0), F(0)]
                bb = F(0)
                wsum_b2 = F(0)
                for idx, j in enumerate(rows):
                    if not c[idx]:
                        continue
                    (r, bbs) = masked(net, j, s)
                    w = (wts[0] * v) if j == 0 else wts[1]
                    g[0] += w * r[0]
                    g[1] += w * r[1]
                    bb += w * bbs
                    wsum_b2 += w * b2[j]
                terms[c] = ((g[0], g[1]), bb, wsum_b2)
            for c, cp in combinations(combos, 2):
                if terms[c][0] == terms[cp][0] and \
                        (terms[c][0] != (F(0), F(0)) or
                         terms[c][1] != terms[cp][1]):
                    # degenerate pair (equal rows); c* per combo
                    for cc in (c, cp):
                        out.append((cls, s, c, cp, terms[cc][1],
                                    terms[cc][2]))
    return out


def valid(cls, o):
    if cls == "P":
        return o > 0
    if cls == "Q":
        return o < 0
    return o != 0


rows_out = []
b2sign = {}
for k in range(1, 31):
    net, meta = fc1.random_net(k)
    b2 = [F(x) for x in net.layers[1][1]]
    b2sign[k] = (b2[0] > 0, b2[1] > 0)
    # nonzero wall values for this net
    walls = sorted({F(w[0]) for j in R["nets"][str(k)]["jumps"]
                    for w in j["walls"] if w[0] != "0"})
    for v in walls:
        kn = rawkey(net, v - EPS)
        km = rawkey(net, v)
        kp = rawkey(net, v + EPS)
        cn, cm, cp = fb.canonical(kn), fb.canonical(km), fb.canonical(kp)
        flanks_equal = (cn == cp)
        at_differs = (cm != cn)
        mech_n, _ = fb.diff_parts(km, kn)
        small = any(m.startswith("small_glob") for m in mech_n)
        big = any(m.startswith("big_glob") for m in mech_n)
        recs = degenerate_records(net, v)
        cstars = {r[4] for r in recs}
        ident_ok = all(r[4] == r[5] for r in recs)  # c* == sum w b2
        zero_c = any(c == 0 for c in cstars)
        # which of the 4 big-tuple counts flipped:
        bt = [a != b for a, b in zip(km["big_glob"], kn["big_glob"])]
        st = [a != b for a, b in zip(km["small_glob"], kn["small_glob"])]
        rows_out.append((k, str(v), flanks_equal, at_differs, small,
                         big, sorted(cstars), ident_ok, zero_c,
                         sum(bt), sum(st)))
        print(f"k={k} v={v}: flanks_equal={flanks_equal} "
              f"atwall_differs={at_differs} small={small} big={big} "
              f"c*={sorted(cstars)} ident_ok={ident_ok} "
              f"big_tuple_flips={sum(bt)} small_tuple_flips={sum(st)}")

print("\n=== small-flip <=> zero c*  /  b2-sign correlation ===")
bad = 0
for (k, v, fe, ad, small, big, cs, ident, zc, bfl, sfl) in rows_out:
    if small != zc:
        print(f"  MISMATCH k={k} v={v}: small={small} zero_c*={zc}")
        bad += 1
    if not ident:
        print(f"  IDENTITY FAIL k={k} v={v}")
        bad += 1
    if not fe or not ad:
        print(f"  WALL-TYPE ANOMALY k={k} v={v}")
        bad += 1
    if not big:
        print(f"  BIG NOT FLIPPED k={k} v={v}")
        bad += 1
print("mismatches:", bad)
print("\nper-net pattern vs b2 sign:")
for k in range(1, 31):
    both = any(r[4] for r in rows_out if r[0] == k)
    bigonly = any((not r[4]) and r[5] for r in rows_out if r[0] == k)
    has_walls = any(r[0] == k for r in rows_out)
    print(f"k={k}: b2 signs={b2sign[k]} nonzerowalls={has_walls} "
          f"both-globs={both} big-only={bigonly}")
