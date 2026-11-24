#!/usr/bin/env python3
"""Exp-010: the shallow canonical form on B = f's canonical PWL
decomposition. Key theorem (Claim K in README) + minimal-width
realization, mechanically verified against the exp-007 Part D grid
(3280 width-2 nets) + hand instances (the E-pair, the x1-family).
Exact rational arithmetic throughout."""

import importlib.util
import json
import os
import random
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))

spec7 = importlib.util.spec_from_file_location("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e7 = importlib.util.module_from_spec(spec7)
spec7.loader.exec_module(e7)

rp = e7.e4.rp
e3 = e7.e4.e3


def gcd_int(x, y):
    x, y = abs(int(x)), abs(int(y))
    while y:
        x, y = y, x % y
    return x


def primitive_t(a1, a2, beta):
    """Canonical primitive form t = (a', beta') with a' integral
    primitive, first-nonzero positive, and signed scale lam with
    u = lam * (a'.x + beta')."""
    a1, a2, beta = F(a1), F(a2), F(beta)
    L = (a1.denominator * a2.denominator) // gcd_int(a1.denominator, a2.denominator)
    A1, A2 = int(a1 * L), int(a2 * L)
    G = gcd_int(A1, A2)
    if G == 0:
        return None, None  # constant unit
    A1, A2 = A1 // G, A2 // G
    s = 1 if (A1, A2) != (0, 0) and (A1 if A1 != 0 else A2) > 0 else -1
    ap = (s * A1, s * A2)
    lam = F(G, L) * s
    bp = beta / lam
    return (ap, bp), lam


def sigma(v):
    return v if v > 0 else F(0)


def box_minmax(a1, a2, beta):
    """Exact min/max of a.x+beta over B=[-2,2]^2 (linear: corners)."""
    r = 2 * (abs(F(a1)) + abs(F(a2)))
    return F(beta) - r, F(beta) + r


def net_units(net):
    """(forms (a1,a2,beta), weights) of a shallow net [2,W,1]."""
    (A, b), (W, C) = net.layers[0], net.layers[1]
    units = []
    for j in range(len(A)):
        units.append(((A[j][0], A[j][1], b[j]), W[0][j]))
    return units, C[0]


def net_key(net):
    """Claim K: KEY = (functional kinks with jumps, residual affine)."""
    units, C = net_units(net)
    groups = {}
    for (a1, a2, beta), w in units:
        if w == 0:
            continue  # KM
        lo, hi = box_minmax(a1, a2, beta)
        if not (lo < 0 < hi):
            continue  # not crossing: affine-live / dead / constant -> residual
        (ap, bp), lam = primitive_t(a1, a2, beta)
        J = F(w) * abs(lam)
        groups[(ap, bp)] = groups.get((ap, bp), F(0)) + J
    functional = sorted((t, J) for t, J in groups.items() if J != 0)
    # residual A = f - sum J*sigma(t_H), affine on B: fit at 3 points
    pts = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]

    def resid(p):
        val = rp.forward(net, p)[0][0]
        for (ap, bp), J in functional:
            val -= J * sigma(ap[0] * p[0] + ap[1] * p[1] + bp)
        return val

    r00, r10, r01 = resid(pts[0]), resid(pts[1]), resid(pts[2])
    g = (r10 - r00, r01 - r00)
    return (tuple(functional), g[0], g[1], r00)


def canonical_form(key):
    """Minimal-width realization of the key as (units, C)."""
    functional, g1, g2, c = key
    units = [((t[0][0], t[0][1]), t[1], J) for (t, J) in functional]
    C = c
    if g1 != 0 or g2 != 0:
        bias = 2 * (abs(g1) + abs(g2)) + 1
        units.append(((g1, g2), bias, F(1)))
        C = c - bias
    units.sort(key=lambda u: (u[0], u[1], u[2]))
    return (tuple(units), C)


def canon_net(cf):
    """rp.Net for a canonical form with width >= 1."""
    units, C = cf
    if not units:
        return None
    A = [[u[0][0], u[0][1]] for u in units]
    b = [u[1] for u in units]
    Wv = [u[2] for u in units]
    return rp.Net([2, len(units), 1], [(A, b), ([Wv], [C])])


def minimized_form(key):
    """Orientation-absorbed minimal form: flip a canonical subset S of
    kink units (form t -> -t, weight J unchanged) so their affine
    remainders cover g; valid iff sum_{i in S} J_i a_i = -g.
    Deterministic: first matching subset in (size, lex) order."""
    functional, g1, g2, c = key
    k = len(functional)
    target = (-g1, -g2)
    chosen = None
    for r in range(k + 1):
        for S in _combinations(range(k), r):
            s1 = sum(functional[i][1] * functional[i][0][0][0] for i in S)
            s2 = sum(functional[i][1] * functional[i][0][0][1] for i in S)
            if (s1, s2) == target:
                chosen = set(S)
                break
        if chosen is not None:
            break
    if chosen is None:
        return canonical_form(key)  # g not coverable: affine unit needed
    units, C = [], c
    for i, ((ap, bp), J) in enumerate(functional):
        if i in chosen:
            units.append(((-ap[0], -ap[1]), -bp, J))
            C = C + J * bp
        else:
            units.append(((ap[0], ap[1]), bp, J))
    units.sort(key=lambda u: (u[0], u[1], u[2]))
    return (tuple(units), C)


def _combinations(items, r):
    items = list(items)
    if r == 0:
        yield ()
    elif r <= len(items):
        for i in range(len(items)):
            for rest in _combinations(items[i + 1:], r - 1):
                yield (items[i],) + rest


# ---------------------------------------------------------------- grid --
def grid_nets():
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    bs = [F(-3), F(-1), F(0), F(1), F(3)]
    forms = [(tuple(d), b) for d in dirs for b in bs]
    pts = [(F(-2) + F(4) * F(i) / F(7), F(-2) + F(4) * F(j) / F(7))
           for i in range(7) for j in range(7)]
    nets, sigs = [], []
    for i, gi in enumerate(forms):
        for j, gj in enumerate(forms):
            if i > j:
                continue
            for v1 in (F(1), F(-1)):
                for v2 in (F(1), F(-1)):
                    net = rp.Net([2, 2, 1], [
                        ([[F(gi[0][0]), F(gi[0][1])], [F(gj[0][0]), F(gj[0][1])]],
                         [gi[1], gj[1]]),
                        ([[v1, v2]], [F(0)]),
                    ])
                    nets.append(net)
                    sigs.append(tuple(str(rp.forward(net, p)[0]) for p in pts))
    return nets, sigs


def main():
    rng = random.Random(123)
    nets, sigs = grid_nets()
    keys = [net_key(n) for n in nets]
    cfs = [canonical_form(k) for k in keys]

    # P-1: canonical ~ original on a 300-pt exact sample
    p1_bad = []
    for idx, (net, cf) in enumerate(zip(nets, cfs)):
        cn = canon_net(cf)
        if cn is None:
            ok = all(rp.forward(net, p)[0][0] == cf[1] for p in
                     [(F(-2) + F(4) * F(i) / F(9), F(-2) + F(4) * F(j) / F(9))
                      for i in range(10) for j in range(10)])
        else:
            ok = e3.func_equal_sample(net, cn, n=300, seed=999)
        if not ok:
            p1_bad.append(idx)
    p1_pass = not p1_bad

    # P-1b: minimized forms ~ original too (orientation absorption)
    mfs = [minimized_form(k) for k in keys]
    p1b_bad = []
    for idx, (net, mf) in enumerate(zip(nets, mfs)):
        mn = canon_net(mf)
        if mn is None:
            ok = all(rp.forward(net, p)[0][0] == mf[1] for p in
                     [(F(-2) + F(4) * F(i) / F(9), F(-2) + F(4) * F(j) / F(9))
                      for i in range(10) for j in range(10)])
        else:
            ok = e3.func_equal_sample(net, mn, n=300, seed=999)
        if not ok:
            p1b_bad.append(idx)
    p1b_pass = not p1b_bad

    # classes by key
    by_key = {}
    for idx, k in enumerate(keys):
        by_key.setdefault(k, []).append(idx)
    by_cf = {}
    for idx, cf in enumerate(cfs):
        by_cf.setdefault(cf, []).append(idx)

    # P-2a: within-key pairs dense-equal (capped sample)
    n_checked, n_bad_2a = 0, 0
    for k, members in by_key.items():
        if len(members) <= 12:
            pairs = [(members[a], members[b])
                     for a in range(len(members)) for b in range(a + 1, len(members))]
        else:
            pairs = []
            seen = set()
            while len(pairs) < 30:
                a, b = rng.sample(members, 2)
                key = (min(a, b), max(a, b))
                if key not in seen:
                    seen.add(key)
                    pairs.append(key)
        for a, b in pairs:
            n_checked += 1
            if not e3.func_equal_sample(nets[a], nets[b], n=300, seed=999):
                n_bad_2a += 1

    # P-2b/P-2c: one pass over signature-bucket pairs; classify by
    # sampled equality, then check key consistency both ways
    by_sig = {}
    for idx, s in enumerate(sigs):
        by_sig.setdefault(s, []).append(idx)
    collisions, n_bad_2b = 0, 0
    verified_total, key_mismatch = 0, []
    for s, members in by_sig.items():
        if len(members) <= 12:
            pairs = [(members[a], members[b])
                     for a in range(len(members)) for b in range(a + 1, len(members))]
        else:
            pairs = []
            seen = set()
            while len(pairs) < 30:
                a, b = rng.sample(members, 2)
                key = (min(a, b), max(a, b))
                if key not in seen:
                    seen.add(key)
                    pairs.append(key)
        for a, b in pairs:
            if e3.func_equal_sample(nets[a], nets[b], n=300, seed=999):
                verified_total += 1
                if keys[a] != keys[b]:
                    key_mismatch.append((a, b))
            else:
                collisions += 1
                if keys[a] == keys[b]:
                    n_bad_2b += 1

    # P-3: partition equality
    p3 = {
        "n_nets": len(nets),
        "n_keys": len(by_key),
        "n_canonical_forms": len(by_cf),
        "n_sig_buckets": len(by_sig),
        "keys_eq_canonical_forms": len(by_key) == len(by_cf),
    }
    # bucket-union check: no key class spans two signature buckets
    spans = 0
    for k, members in by_key.items():
        if len({sigs[i] for i in members}) > 1:
            spans += 1
    p3["key_classes_spanning_buckets"] = spans

    # P-4: hand instances
    def shallow(unit_list, C):
        A = [[u[0][0], u[0][1]] for u in unit_list]
        b = [u[1] for u in unit_list]
        Wv = [u[2] for u in unit_list]
        return rp.Net([2, len(unit_list), 1], [(A, b), ([Wv], [C])])

    theta1 = shallow([((1, 0), F(0), F(1)), ((-1, 0), F(0), F(-1)), ((0, 1), F(0), F(1))], F(0))
    theta2 = shallow([((0, -1), F(0), F(1)), ((1, 1), F(0), F(1)), ((-1, -1), F(0), F(-1))], F(0))
    x1_inbox = shallow([((1, 0), F(0), F(1)), ((-1, 0), F(0), F(-1))], F(0))
    x1_left = shallow([((1, 0), F(3), F(1))], F(-3))
    x1_right = shallow([((-1, 0), F(3), F(-1))], F(3))
    two_kink = shallow([((1, 0), F(0), F(1)), ((0, 1), F(0), F(1))], F(0))
    zero_dead = shallow([((1, 0), F(-3), F(1)), ((0, -1), F(-3), F(1))], F(0))

    e_pair_cf = canonical_form(net_key(theta1))
    exp_e_pair = ((((0, 1), F(0), F(1)), ((F(1), F(0)), F(3), F(1))), F(-3))
    exp_two_kink = ((((0, 1), F(0), F(1)), ((1, 0), F(0), F(1))), F(0))
    exp_x1 = ((((F(1), F(0)), F(3), F(1)),), F(-3))
    # minimization hand-instances (derived in analysis of the width-3 surprise):
    kink_plus_antiparallel_affine = shallow(
        [((1, 0), F(0), F(1)), ((-1, 0), F(3), F(1))], F(0))  # sigma(x1)+3-x1
    flip_absorb = shallow([((1, 0), F(0), F(1)), ((0, -1), F(0), F(1))], F(0))  # sigma(x1)+sigma(-x2)
    p4 = {
        "theta1_eq_theta2_canonical": canonical_form(net_key(theta2)) == e_pair_cf,
        "x1_family_unified": all(canonical_form(net_key(n)) == exp_x1
                                 for n in (x1_inbox, x1_left, x1_right)),
        "expected_E_pair_form": str(e_pair_cf),
        "E_pair_matches_hand": e_pair_cf == exp_e_pair,
        "two_kink": str(canonical_form(net_key(two_kink))),
        "two_kink_matches": canonical_form(net_key(two_kink)) == exp_two_kink,
        "zero_dead": str(canonical_form(net_key(zero_dead))),
        "zero_dead_matches": canonical_form(net_key(zero_dead)) == ((), F(0)),
        # sigma(x1)+3-x1 = sigma(-x1)+3: minimized width 1
        "antiparallel_absorbed": minimized_form(net_key(kink_plus_antiparallel_affine)) ==
                                  ((((-1, 0), F(0), F(1)),), F(3)),
        # sigma(x1)+sigma(-x2): minimized == itself (flip re-covering g)
        "flip_recovered": minimized_form(net_key(flip_absorb)) ==
                          ((((0, -1), F(0), F(1)), ((1, 0), F(0), F(1))), F(0)),
    }

    # P-5: stats
    sizes = sorted((len(v) for v in by_key.values()), reverse=True)
    zero_key = ((), F(0), F(0), F(0))  # key of the zero function on B
    width_dist = {}
    min_width_dist = {}
    absorbed = 0
    for k, members in by_key.items():
        w = len(canonical_form(k)[0])
        width_dist[w] = width_dist.get(w, 0) + 1
        mw = len(minimized_form(k)[0])
        min_width_dist[mw] = min_width_dist.get(mw, 0) + 1
        if mw < w:
            absorbed += 1
    p5 = {
        "largest_classes": sizes[:10],
        "zero_class_size": len(by_key.get(zero_key, [])),
        "zero_class_is_largest": len(by_key.get(zero_key, [])) == sizes[0],
        "canonical_width_distribution": width_dist,
        "minimized_width_distribution": min_width_dist,
        "classes_shrunk_by_minimization": absorbed,
    }

    results = {
        "P1_construction_soundness": {"pass": p1_pass, "bad": p1_bad[:10]},
        "P1b_minimized_soundness": {"pass": p1b_pass, "bad": p1b_bad[:10]},
        "P2a_within_key": {"pairs_checked": n_checked, "mismatches": n_bad_2a},
        "P2b_sig_collisions": {"collisions": collisions, "key_equal_violations": n_bad_2b},
        "P2c_verified_pairs": {"n_verified": verified_total,
                               "key_mismatches_sampling_artifacts": len(key_mismatch),
                               "examples": [tuple(map(str, mm)) for mm in key_mismatch[:5]]},
        "P3_partition": p3,
        "P4_hand_instances": p4,
        "P5_stats": p5,
    }
    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
