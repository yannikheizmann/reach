#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-P7 canonical-form lane (frozen prereg:
audits/wp-p7-canonical-form/skeleton.md, commits f26511e + the dated
pre-run correction 07e60ce, BEFORE this run). The loader, the
overlay-vertex certified-error instrument, the quantization rule,
and the entropy accounting are COPIED VERBATIM from the frozen WP-H
executor (commit 176bef9). New machinery: the exact canonicalization
rules C1-C8 (arm A structural, arm B + primitive-integer scaling),
the M004 shallow-key census + compile (arm S), the T0 row-zero
reproduction control, per-step certified certificates, and the
frozen bars. ONE process; the registered run proceeds only if the
smoke battery passes. All certified-error value paths are exact
integer/Fraction; a float in a value path raises. Exit 0 pass,
1 registered FAIL, 2 crash (preserved)."""

import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction
from itertools import combinations, product
from math import gcd, log2

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction
SWEEP = list(range(0, 11))            # b = 0..10 (frozen)
GATES = [F(1, 16), F(1, 256)]         # bar gate + context gate
BOX = 2                               # B = [-2,2]^2 (frozen, binding)
EDGES = [(1, 0, 2), (1, 0, -2), (0, 1, 2), (0, 1, -2)]
S_CAP = 8                             # arm-S compile capacity cap (declared)
FLIP_CAP = 14                         # flip-span subset-search cap (declared)

N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---- the frozen registration artifact, imported (never re-transcribed)
sys.argv = [sys.argv[0]]              # census reads argv at module level
CEN = _load("census", os.path.join(
    ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "census.py"))
R = CEN.R                              # the frozen exp-018 reps machinery
rp = CEN.rp


# ====== COPIED VERBATIM from audits/wp-harness-protocol/executor.py
# ====== (commit 176bef9) — the shared instrument ========================

def _F(x):
    """Exact coercion; a float in a value path raises (RED-verified)."""
    if isinstance(x, float):
        raise TypeError(f"float in value path: {x!r}")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return F(x)
    raise TypeError(f"non-exact value: {x!r}")


def canon_line(a1, a2, c):
    """Integer line canonicalization (gcd + first-nonzero-positive,
    the reps.line_norm idiom). Floats raise; (0,0)-direction -> None."""
    for v in (a1, a2, c):
        if isinstance(v, float) or not isinstance(v, int):
            raise TypeError(f"non-integer line coefficient: {v!r}")
    if a1 == 0 and a2 == 0:
        return None
    g = gcd(gcd(abs(a1), abs(a2)), abs(c))
    a1, a2, c = a1 // g, a2 // g, c // g
    if a1 < 0 or (a1 == 0 and a2 < 0):
        a1, a2, c = -a1, -a2, -c
    return (a1, a2, c)


def build_ipnet(sizes, frac_layers):
    """Integer-projected net: per-layer scaling D_l; crease-line set =
    layer-1 lines + ALL masked-form lines over ALL 2^h1 states
    (zero-direction forms skipped), canonicalized + deduped."""
    assert len(sizes) == 4 and sizes[0] == 2 and sizes[3] == 1
    layers = []
    Ds = []
    for (W, b) in frac_layers:
        nW = [[_F(x) for x in row] for row in W]
        nb = [_F(x) for x in b]
        D = 1
        for row in nW:
            for fv in row:
                D = D * fv.denominator // gcd(D, fv.denominator)
        for fv in nb:
            D = D * fv.denominator // gcd(D, fv.denominator)
        iW = []
        for row in nW:
            irow = []
            for fv in row:
                t = fv * D
                assert t.denominator == 1
                irow.append(int(t))
            iW.append(irow)
        ib = []
        for fv in nb:
            t = fv * D
            assert t.denominator == 1
            ib.append(int(t))
        layers.append((iW, ib))
        Ds.append(D)
    W1, b1 = layers[0]
    W2, b2 = layers[1]
    D1, D2 = Ds[0], Ds[1]
    lines = set()
    for i in range(sizes[1]):
        cl = canon_line(W1[i][0], W1[i][1], b1[i])
        if cl:
            lines.add(cl)
    for s in product((0, 1), repeat=sizes[1]):
        for j in range(sizes[2]):
            r0 = r1 = bb = 0
            for i in range(sizes[1]):
                if s[i]:
                    w = W2[j][i]
                    r0 += w * W1[i][0]
                    r1 += w * W1[i][1]
                    bb += w * b1[i]
            bb += D1 * b2[j]
            cl = canon_line(r0, r1, bb)
            if cl:
                lines.add(cl)
    df = 1
    for D in Ds:
        df *= D
    return {"sizes": list(sizes), "layers": layers, "Ds": Ds,
            "den_factor": df, "lines": sorted(lines)}


def eval_int(ip, nx, ny, q, zero_out_bias=False):
    """Exact integer forward pass at (nx/q, ny/q), q > 0. Returns the
    output NUMERATOR; f = num / (q * den_factor)."""
    layers, Ds = ip["layers"], ip["Ds"]
    den = q
    h = [nx, ny]
    last = len(layers) - 1
    for l, (W, b) in enumerate(layers):
        out = []
        for j in range(len(W)):
            z = 0
            row = W[j]
            for i in range(len(h)):
                z += row[i] * h[i]
            bias = b[j]
            if l == last and zero_out_bias:
                bias = 0
            z += bias * den
            out.append(z)
        h = out if l == last else [z if z > 0 else 0 for z in out]
        den = den * Ds[l]
    return h[0]


def certified_error(A, B, lines_override=None, corrupt_B_b3=False):
    """sup_{x in [-2,2]^2} |f_A - f_B| exactly, by the frozen
    skeleton §1.2 theorem: max over pairwise intersections of the
    overlay lines (both nets' line sets + box edges), filtered to
    the closed box. Returns (exact Fraction, argmax vertex string)."""
    if lines_override is None:
        lines = sorted(set(A["lines"]) | set(B["lines"]) | set(EDGES))
    else:
        lines = sorted(set(lines_override))
    fA, fB = A["den_factor"], B["den_factor"]
    best_num, best_den, best_v = 0, 1, None
    n = len(lines)
    for i in range(n):
        a1, a2, c1 = lines[i]
        for j in range(i + 1, n):
            e1, e2, c2 = lines[j]
            det = a1 * e2 - a2 * e1
            if det == 0:
                continue
            nx = a2 * c2 - c1 * e2
            ny = c1 * e1 - a1 * c2
            if det < 0:
                det, nx, ny = -det, -nx, -ny
            if abs(nx) > BOX * det or abs(ny) > BOX * det:
                continue
            denA, denB = det * fA, det * fB
            nA = eval_int(A, nx, ny, det)
            nB = eval_int(B, nx, ny, det,
                          zero_out_bias=corrupt_B_b3)
            num = abs(nA * denB - nB * denA)
            den = denA * denB
            if num * best_den > best_num * den:
                best_num, best_den, best_v = num, den, (nx, ny, det)
    err = F(best_num, best_den)
    arg = None if best_v is None else (
        f"x={best_v[0]}/{best_v[2]}, y={best_v[1]}/{best_v[2]}")
    assert isinstance(err, Fraction)
    return err, arg


def q_b(v, b):
    """floor(2^b * v + 1/2)/2^b, ties toward +inf (census rat idiom)."""
    x = _F(v) * (1 << b) + F(1, 2)
    k = x // 1
    assert k.denominator == 1
    return F(int(k), 1 << b)


def quantize_layers(frac_layers, b):
    return [([[q_b(x, b) for x in row] for row in W],
             [q_b(x, b) for x in bias]) for (W, bias) in frac_layers]


def entropy_accounting(quant_layers, b):
    """Per-layer empirical entropy of the quantized integer symbols
    (ideal arithmetic coding; float64 log2, declared). Returns
    (ent_bits, per-layer stats, raw_bits)."""
    ent_bits = 0.0
    per_layer = []
    n_params = 0
    for (W, bias) in quant_layers:
        syms = []
        for row in W:
            for x in row:
                t = x * (1 << b)
                assert t.denominator == 1
                syms.append(int(t))
        for x in bias:
            t = x * (1 << b)
            assert t.denominator == 1
            syms.append(int(t))
        n = len(syms)
        n_params += n
        cnt = {}
        for s in syms:
            cnt[s] = cnt.get(s, 0) + 1
        bits = 0.0
        for c in cnt.values():
            bits += c * log2(n / c)
        ent_bits += bits
        per_layer.append({"n": n, "distinct": len(cnt),
                          "bits": round(bits, 6)})
    raw_bits = b * n_params
    return ent_bits, per_layer, raw_bits


def net_params(sizes):
    h1, h2 = sizes[1], sizes[2]
    return 3 * h1 + h1 * h2 + 2 * h2 + 1


def grid_point_num(a):
    """GRID entries are F(-2) + F(4i, 63): exact numerator over 63."""
    t = a * 63
    assert t.denominator == 1
    return int(t)


def rebuild_corpus():
    frozen = json.load(open(os.path.join(
        ROOT, "experiments", "exp-024-trained-net-scale-probe",
        "results", "results-run3.json")))
    trained = {}
    for ti, task in enumerate(CEN.TASKS):
        X, y = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        for ai, sizes in enumerate(CEN.ARCHS):
            for si in range(3):
                tag = f"{task}-a{ai}-s{si}"
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = CEN.train_mlp(sizes, X, y, seed)
                net = CEN.rationalized_net(sizes, Ws, bs)
                drift = CEN.max_drift(net, Ws, bs)
                mse = float(((CEN.f_float(Ws, bs, X).ravel() - y) ** 2)
                            .mean())
                trained[tag] = {"sizes": list(sizes), "net": net,
                                "drift": drift, "mse": mse}
    random = {}
    for ai, sizes in enumerate(CEN.ARCHS):
        for si in range(3):
            tag = f"rnd-a{ai}-s{si}"
            seed = 7000 + 10 * ai + si
            net = CEN.random_net(sizes, seed)
            drift = CEN.max_drift(net, [np.array(
                [[float(x) for x in row] for row in W])
                for (W, b) in net.layers], [np.array(
                [float(x) for x in b]) for (W, b) in net.layers])
            random[tag] = {"sizes": list(sizes), "net": net,
                           "drift": drift, "mse": None}
    return frozen, trained, random


def loader_controls(frozen, trained, random):
    ft, fr = frozen["trained"], frozen["random"]
    check(set(trained.keys()) == set(ft.keys()),
          f"P1a: trained key set != frozen ({len(trained)} vs {len(ft)})")
    check(set(random.keys()) == set(fr.keys()),
          f"P1b: random key set != frozen ({len(random)} vs {len(fr)})")
    for tag, rec in trained.items():
        check(rec["sizes"] == ft[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == ft[tag]["drift_f"],
              f"P3: {tag} drift {rec['drift']!r} != frozen "
              f"{ft[tag]['drift_f']!r}")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")
        check(rec["mse"] == ft[tag]["final_mse"],
              f"P4: {tag} mse {rec['mse']!r} != frozen "
              f"{ft[tag]['final_mse']!r}")
    for tag, rec in random.items():
        check(rec["sizes"] == fr[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == fr[tag]["drift_f"],
              f"P3: {tag} drift {rec['drift']!r} != frozen "
              f"{fr[tag]['drift_f']!r}")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")


def hc_nets():
    A1 = rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
         [F(0), F(-1), F(-2)]),
        ([[F(1), F(-2), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC1-A: tent on x1
    B1 = rp.Net([2, 1, 1, 1], [
        ([[F(0), F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
    ])                                   # HC1-B: zero net
    A2 = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC2-A / HC3-A: relu(x1)
    B2 = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(1, 4)]),
    ])                                   # HC2-B: relu(x1) + 1/4
    B3 = rp.Net([2, 1, 1, 1], [
        ([[F(2), F(0)]], [F(0)]),
        ([[F(1, 2)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC3-B: relu(relu(2x1)/2)
    return A1, B1, A2, B2, B3

# ====== end verbatim copy ==============================================


# ---- canonicalization helpers (all exact rational) ----------------------

def copy_layers(layers):
    return [([[F(x) for x in row] for row in W], [F(x) for x in b])
            for (W, b) in layers]


def same_net(sizes1, layers1, sizes2, layers2):
    if list(sizes1) != list(sizes2):
        return False
    for (W1, b1), (W2, b2) in zip(layers1, layers2):
        if len(W1) != len(W2) or len(b1) != len(b2):
            return False
        for r1, r2 in zip(W1, W2):
            if len(r1) != len(r2):
                return False
            for x, y in zip(r1, r2):
                if x != y:
                    return False
        for x, y in zip(b1, b2):
            if x != y:
                return False
    return True


def certify_step(sizes_b, layers_b, sizes_a, layers_a, label, cert_list):
    """Per-step exactness certificate: eps(before, after) == 0."""
    ipB = build_ipnet(list(sizes_b), layers_b)
    ipA = build_ipnet(list(sizes_a), layers_a)
    e, _ = certified_error(ipB, ipA)
    cert_list.append(label)
    return check(e == 0, f"step certificate {label}: eps {e} != 0")


def remove_l1(sizes, layers, i):
    W1, b1 = layers[0]
    nW1 = [row for k, row in enumerate(W1) if k != i]
    nb1 = [x for k, x in enumerate(b1) if k != i]
    W2, b2 = layers[1]
    nW2 = [[x for k, x in enumerate(row) if k != i] for row in W2]
    nsizes = [sizes[0], sizes[1] - 1, sizes[2], sizes[3]]
    nlay = [(nW1, nb1), (nW2, b2), layers[2]]
    return nsizes, nlay


def remove_l2(sizes, layers, j):
    W2, b2 = layers[1]
    nW2 = [row for k, row in enumerate(W2) if k != j]
    nb2 = [x for k, x in enumerate(b2) if k != j]
    W3, b3 = layers[2]
    nW3 = [[x for k, x in enumerate(W3[0]) if k != j]]
    nsizes = [sizes[0], sizes[1], sizes[2] - 1, sizes[3]]
    nlay = [layers[0], (nW2, nb2), (nW3, b3)]
    return nsizes, nlay


def arrangement_vertices(sizes, layers):
    """Pairwise intersections of (layer-1 lines + box edges) in the
    closed box, deduped: the vertex set for the C3 gate test."""
    ip = build_ipnet(list(sizes), layers)
    iW1, ib1 = ip["layers"][0]
    l1lines = set()
    for i in range(sizes[1]):
        cl = canon_line(iW1[i][0], iW1[i][1], ib1[i])
        if cl:
            l1lines.add(cl)
    lines = sorted(l1lines | set(EDGES))
    verts = set()
    n = len(lines)
    for i in range(n):
        a1, a2, c1 = lines[i]
        for j in range(i + 1, n):
            e1, e2, c2 = lines[j]
            det = a1 * e2 - a2 * e1
            if det == 0:
                continue
            nx = a2 * c2 - c1 * e2
            ny = c1 * e1 - a1 * c2
            if det < 0:
                det, nx, ny = -det, -nx, -ny
            if abs(nx) <= BOX * det and abs(ny) <= BOX * det:
                verts.add((nx, ny, det))
    return ip, sorted(verts)


def rule_C1(sizes, layers, certs):
    """Constant-folding: candidate c = f(0,0); if eps == 0 the form is
    [2,0,0,1] with b3 = c. Returns (sizes, layers) either way."""
    ipW = build_ipnet(list(sizes), layers)
    f0 = F(eval_int(ipW, 0, 0, 1), ipW["den_factor"])
    cl = [([], []), ([], []), ([[]], [f0])]
    ipC = build_ipnet([2, 0, 0, 1], cl)
    e, _ = certified_error(ipW, ipC)
    if e == 0:
        certs.append("C1")
        return [2, 0, 0, 1], cl, True
    return list(sizes), layers, False


def rule_C2(sizes, layers, certs, fired, amap1):
    """Box-dead layer-1 removal (corner test)."""
    out = []
    corners = [(F(-2), F(-2)), (F(-2), F(2)),
               (F(2), F(-2)), (F(2), F(2))]
    for i in range(sizes[1] - 1, -1, -1):
        W1, b1 = layers[0]
        umax = max(W1[i][0] * cx + W1[i][1] * cy + b1[i]
                   for cx, cy in corners)
        if umax <= 0:
            ns, nl = remove_l1(sizes, layers, i)
            certify_step(sizes, layers, ns, nl, f"C2:l1:{amap1[i]}", certs)
            fired["C2"].append(("l1", amap1[i]))
            del amap1[i]
            sizes, layers = ns, nl
            out.append(i)
    return sizes, layers, out


def rule_C3(sizes, layers, certs, fired, amap2):
    """Box-dead layer-2 removal (layer-1-arrangement vertex test)."""
    out = []
    for j in range(sizes[2] - 1, -1, -1):
        ip, verts = arrangement_vertices(sizes, layers)
        iW1, ib1 = ip["layers"][0]
        iW2, ib2 = ip["layers"][1]
        D1 = ip["Ds"][0]
        dead = True
        for (nx, ny, det) in verts:
            h1n = [max(0, iW1[i][0] * nx + iW1[i][1] * ny
                       + ib1[i] * det) for i in range(sizes[1])]
            N = sum(iW2[j][i] * h1n[i] for i in range(sizes[1]))
            N += ib2[j] * det * D1
            if N > 0:
                dead = False
                break
        if dead:
            ns, nl = remove_l2(sizes, layers, j)
            certify_step(sizes, layers, ns, nl,
                          f"C3:l2:{amap2[j]}", certs)
            fired["C3"].append(("l2", amap2[j]))
            del amap2[j]
            sizes, layers = ns, nl
            out.append(j)
    return sizes, layers, out


def rule_C4(sizes, layers, certs, fired, amap1, amap2):
    """Zero-consumption removal."""
    # zero W2 column -> layer-1 unit unconsumed
    for i in range(sizes[1] - 1, -1, -1):
        W2, _ = layers[1]
        if all(row[i] == 0 for row in W2):
            ns, nl = remove_l1(sizes, layers, i)
            certify_step(sizes, layers, ns, nl,
                         f"C4:l1:{amap1[i]}", certs)
            fired["C4"].append(("l1", amap1[i]))
            del amap1[i]
            sizes, layers = ns, nl
    # zero W3 entry -> layer-2 unit unconsumed
    for j in range(sizes[2] - 1, -1, -1):
        W3, _ = layers[2]
        if W3[0][j] == 0:
            ns, nl = remove_l2(sizes, layers, j)
            certify_step(sizes, layers, ns, nl,
                         f"C4:l2:{amap2[j]}", certs)
            fired["C4"].append(("l2", amap2[j]))
            del amap2[j]
            sizes, layers = ns, nl
    return sizes, layers


def rule_C5(sizes, layers, certs, fired, amap1, amap2):
    """Constant-signal folding."""
    for i in range(sizes[1] - 1, -1, -1):
        W1, b1 = layers[0]
        if W1[i][0] == 0 and W1[i][1] == 0:
            v = b1[i]
            assert v > 0, "C5: nonpositive constant reached C5"
            before = copy_layers(layers)
            W2, b2 = layers[1]
            for j in range(len(W2)):
                b2[j] += W2[j][i] * v
            ns, nl = remove_l1(sizes, layers, i)
            certify_step(sizes, before, ns, nl,
                         f"C5:l1:{amap1[i]}", certs)
            fired["C5"].append(("l1", amap1[i]))
            del amap1[i]
            sizes, layers = ns, nl
    for j in range(sizes[2] - 1, -1, -1):
        W2, b2 = layers[1]
        if all(x == 0 for x in W2[j]):
            v = b2[j]
            assert v > 0, "C5: nonpositive constant reached C5"
            before = copy_layers(layers)
            W3, b3 = layers[2]
            b3[0] += W3[0][j] * v
            ns, nl = remove_l2(sizes, layers, j)
            certify_step(sizes, before, ns, nl,
                         f"C5:l2:{amap2[j]}", certs)
            fired["C5"].append(("l2", amap2[j]))
            del amap2[j]
            sizes, layers = ns, nl
    return sizes, layers


def prop_c(v, w):
    """c > 0 with v = c*w, else None (w nonzero tuple of Fractions)."""
    t = next(k for k in range(len(w)) if w[k] != 0)
    c = v[t] / w[t]
    if c <= 0:
        return None
    for k in range(len(w)):
        if v[k] != c * w[k]:
            return None
    return c


def rule_C6(sizes, layers, certs, fired, amap1, amap2):
    """Proportional-row merging (keep lexicographically smaller)."""
    merged = True
    while merged:
        merged = False
        # layer-1
        W1, b1 = layers[0]
        rows1 = {i: tuple(W1[i]) + (b1[i],) for i in range(sizes[1])}
        for i in range(sizes[1]):
            for k in range(sizes[1]):
                if i == k or i not in rows1 or k not in rows1:
                    continue
                if all(x == 0 for x in rows1[i]):
                    continue
                c = prop_c(rows1[i], rows1[k])
                if c is None:
                    continue
                keep, drop = (k, i) if rows1[k] < rows1[i] else (i, k)
                f = c if keep == k else F(1) / c
                before = copy_layers(layers)
                W2, b2 = layers[1]
                for r in range(len(W2)):
                    W2[r][keep] += f * W2[r][drop]
                ns, nl = remove_l1(sizes, layers, drop)
                certify_step(sizes, before, ns, nl,
                             f"C6:l1:{amap1[drop]}", certs)
                fired["C6"].append(("l1", amap1[drop]))
                del amap1[drop]
                sizes, layers = ns, nl
                merged = True
                break
            if merged:
                break
        if merged:
            continue
        # layer-2
        W2, b2 = layers[1]
        rows2 = {j: tuple(W2[j]) + (b2[j],) for j in range(sizes[2])}
        for j in range(sizes[2]):
            for l in range(sizes[2]):
                if j == l or j not in rows2 or l not in rows2:
                    continue
                if all(x == 0 for x in rows2[j]):
                    continue
                c = prop_c(rows2[j], rows2[l])
                if c is None:
                    continue
                keep, drop = (l, j) if rows2[l] < rows2[j] else (j, l)
                f = c if keep == l else F(1) / c
                before = copy_layers(layers)
                W3, b3 = layers[2]
                W3[0][keep] += f * W3[0][drop]
                ns, nl = remove_l2(sizes, layers, drop)
                certify_step(sizes, before, ns, nl,
                             f"C6:l2:{amap2[drop]}", certs)
                fired["C6"].append(("l2", amap2[drop]))
                del amap2[drop]
                sizes, layers = ns, nl
                merged = True
                break
            if merged:
                break
    return sizes, layers


def rule_C7(sizes, layers, certs):
    """Permutation canonicalization (byte-neutral CONTROL)."""
    before = copy_layers(layers)
    W1, b1 = layers[0]
    order = sorted(range(sizes[1]), key=lambda i: (tuple(W1[i]), b1[i]))
    nW1 = [W1[i] for i in order]
    nb1 = [b1[i] for i in order]
    W2, b2 = layers[1]
    nW2 = [[row[i] for i in order] for row in W2]
    layers[0] = (nW1, nb1)
    layers[1] = (nW2, b2)
    W2, b2 = layers[1]
    order2 = sorted(range(sizes[2]),
                     key=lambda j: (tuple(W2[j]), b2[j]))
    nW2 = [W2[j] for j in order2]
    nb2 = [b2[j] for j in order2]
    W3, b3 = layers[2]
    nW3 = [[W3[0][j] for j in order2]]
    layers[1] = (nW2, nb2)
    layers[2] = (nW3, b3)
    certify_step(sizes, before, sizes, layers, "C7", certs)
    return sizes, layers


def canonicalize_A(sizes0, layers0):
    """Arm A: C1 -> fixpoint{C2,C3,C5,C4,C6} -> C7. Returns
    (sizes, layers, fired, certs, is_const)."""
    certs = []
    fired = {"C1": False, "C2": [], "C3": [], "C4": [], "C5": [],
             "C6": [], "C7": False}
    sizes = list(sizes0)
    layers = copy_layers(layers0)
    sizes, layers, is_const = rule_C1(sizes, layers, certs)
    if is_const:
        fired["C1"] = True
        return sizes, layers, fired, certs, True
    amap1 = list(range(sizes[1]))
    amap2 = list(range(sizes[2]))
    while True:
        n0 = len(certs)
        sizes, layers, _ = rule_C2(sizes, layers, certs, fired, amap1)
        sizes, layers, _ = rule_C3(sizes, layers, certs, fired, amap2)
        sizes, layers = rule_C5(sizes, layers, certs, fired,
                                amap1, amap2)
        sizes, layers = rule_C4(sizes, layers, certs, fired,
                                amap1, amap2)
        sizes, layers = rule_C6(sizes, layers, certs, fired,
                                amap1, amap2)
        if len(certs) == n0:
            break
    # C7 last
    sizes, layers = rule_C7(sizes, layers, certs)
    fired["C7"] = True
    return sizes, layers, fired, certs, False


def canonicalize_B(sizesA, layersA):
    """Arm B: arm A + C8 primitive-integer scaling (dated correction
    07e60ce: c = D/g). Returns (sizes, layers, fired_bool, certs)."""
    certs = []
    sizes = list(sizesA)
    layers = copy_layers(layersA)
    fired = False
    if sizes[1] > 0 or sizes[2] > 0:
        for i in range(sizes[1]):
            W1, b1 = layers[0]
            v = tuple(W1[i]) + (b1[i],)
            if all(x == 0 for x in v):
                continue
            D = 1
            for x in v:
                D = D * x.denominator // gcd(D, x.denominator)
            n = [int(x * D) for x in v]
            g = 0
            for t in n:
                g = gcd(g, abs(t))
            if g == 0:
                continue
            c = F(D, g)
            if c != 1:
                before = copy_layers(layers)
                W2, _ = layers[1]
                for r in range(len(W2)):
                    W2[r][i] = W2[r][i] / c
                nW1 = [[x * c for x in W1[i]]]
                layers[0] = ([row if k != i else nW1[0]
                              for k, row in enumerate(W1)],
                             [x * c if k == i else x
                              for k, x in enumerate(b1)])
                certify_step(sizes, before, sizes, layers,
                             f"C8:l1:{i}", certs)
                fired = True
        for j in range(sizes[2]):
            W2, b2 = layers[1]
            v = tuple(W2[j]) + (b2[j],)
            if all(x == 0 for x in v):
                continue
            D = 1
            for x in v:
                D = D * x.denominator // gcd(D, x.denominator)
            n = [int(x * D) for x in v]
            g = 0
            for t in n:
                g = gcd(g, abs(t))
            if g == 0:
                continue
            c = F(D, g)
            if c != 1:
                before = copy_layers(layers)
                W3, _ = layers[2]
                W3[0][j] = W3[0][j] / c
                W2[j] = [x * c for x in W2[j]]
                b2[j] = b2[j] * c
                certify_step(sizes, before, sizes, layers,
                             f"C8:l2:{j}", certs)
                fired = True
    return sizes, layers, fired, certs


# ---- arm S: kink census + M004 shallow-key compile ----------------------

def frac_eval_out(layers, p):
    x, y = p
    h = [x, y]
    L = len(layers)
    for l, (W, b) in enumerate(layers):
        out = []
        for j in range(len(W)):
            z = F(0)
            for i in range(len(h)):
                z += F(W[j][i]) * h[i]
            out.append(z + F(b[j]))
        h = out if l == L - 1 else [z if z > 0 else 0 for z in out]
    return h[0]


def frac_gradient(layers, p):
    """Exact gradient of the net's function at an off-arrangement
    point p (all activation states strict)."""
    x, y = p
    W1, b1 = layers[0]
    pre1 = [F(W1[i][0]) * x + F(W1[i][1]) * y + F(b1[i])
            for i in range(len(W1))]
    s = [pr > 0 for pr in pre1]
    h = [pr if pr > 0 else 0 for pr in pre1]
    W2, b2 = layers[1]
    pre2 = [sum(F(W2[j][i]) * h[i] for i in range(len(h)))
            + F(b2[j]) for j in range(len(W2))]
    W3, _ = layers[2]
    gx = F(0)
    gy = F(0)
    for j in range(len(W2)):
        if pre2[j] > 0:
            for i in range(len(W1)):
                if s[i]:
                    gx += F(W3[0][j]) * F(W2[j][i]) * F(W1[i][0])
                    gy += F(W3[0][j]) * F(W2[j][i]) * F(W1[i][1])
    return gx, gy


def probe_e(m1, m2, line, partners):
    """Exact rational probe offset keeping m +- e*a off every other
    line and inside the open box."""
    a1, a2, _ = line
    e = None
    for (e1, e2, c2) in partners:
        if (e1, e2, c2) == line:
            continue
        num = e1 * m1 + e2 * m2 + c2
        assert num != 0
        cand = abs(num) / (1 + abs(e1 * a1 + e2 * a2))
        e = cand if e is None else min(e, cand)
    for mv, av in ((m1, a1), (m2, a2)):
        cand = (F(BOX) - abs(mv)) / (1 + abs(av))
        e = min(e, cand)
    return e / 2


def kink_census(sizes, layers):
    """Per-line in-box segment jumps J (exact). Returns dict
    line-tuple -> list of J Fractions along the sorted segments."""
    ip = build_ipnet(list(sizes), layers)
    lines = set(ip["lines"])
    cand = sorted(lines - set(EDGES))
    partners = sorted(lines | set(EDGES))
    out = {}
    for line in cand:
        a1, a2, c = line
        pts = []
        for (e1, e2, c2) in partners:
            if (e1, e2, c2) == line:
                continue
            det = a1 * e2 - a2 * e1
            if det == 0:
                continue
            nx = a2 * c2 - c * e2
            ny = c * e1 - a1 * c2
            if det < 0:
                det, nx, ny = -det, -nx, -ny
            if abs(nx) <= BOX * det and abs(ny) <= BOX * det:
                pts.append((F(nx, det), F(ny, det)))
        pts = sorted(set(pts), key=lambda p: p[0] * a2 - p[1] * a1)
        Js = []
        for k in range(len(pts) - 1):
            m1 = (pts[k][0] + pts[k + 1][0]) / 2
            m2 = (pts[k][1] + pts[k + 1][1]) / 2
            e = probe_e(m1, m2, line, partners)
            gp = frac_gradient(layers, (m1 + e * a1, m2 + e * a2))
            gm = frac_gradient(layers, (m1 - e * a1, m2 - e * a2))
            J = ((gp[0] - gm[0]) * a1 + (gp[1] - gm[1]) * a2) \
                / (a1 * a1 + a2 * a2)
            Js.append(J)
        out[line] = Js
    return out


def generic_point(lines):
    """Deterministic strictly-interior point off all lines."""
    for i in range(1, 62):
        for j in range(1, 62):
            x = F(4 * i, 63) - 2
            y = F(4 * j, 63) - 2
            ok = True
            for (a1, a2, c) in lines:
                if a1 * x + a2 * y + c == 0:
                    ok = False
                    break
            if ok:
                return (x, y)
    raise AssertionError("no generic point found")


def flip_search(kinks, gvec):
    """First subset S (size, lexicographic) with sum J_i a_i = -g."""
    target = (-gvec[0], -gvec[1])
    K = len(kinks)
    if K > FLIP_CAP:
        return None
    for r in range(0, K + 1):
        for S in combinations(range(K), r):
            sx = F(0)
            sy = F(0)
            for i in S:
                (_, J, a1, a2) = kinks[i]
                sx += J * a1
                sy += J * a2
            if (sx, sy) == target:
                return S
    return None


def compile_S(sizes, layers, cens, force_first_segment=False):
    """M004 shallow-key compile. Returns dict with status in
    {keyed-compiled, keyed-cap, beyond} + (sizes, layers) if
    compiled. force_first_segment: the RED-key control path."""
    if not force_first_segment:
        functional = {l: Js for l, Js in cens.items()
                      if any(J != 0 for J in Js)}
        keyed = all(len(set(Js)) == 1 for Js in functional.values())
        if not keyed:
            return {"status": "beyond"}
    else:
        functional = {l: [Js[0]] for l, Js in cens.items()
                      if Js and Js[0] != 0}
        keyed = True
    kinks = sorted((l, Js[0], l[0], l[1]) for l, Js in
                   functional.items())          # (line, J, a1, a2)
    K = len(kinks)
    lines_all = set(cens.keys())
    p0 = generic_point(lines_all)
    gp0 = frac_gradient(layers, p0)
    gx = gp0[0]
    gy = gp0[1]
    for (l, J, a1, a2) in kinks:
        if a1 * p0[0] + a2 * p0[1] + l[2] > 0:
            gx -= J * a1
            gy -= J * a2
    gvec = (gx, gy)
    f0 = frac_eval_out(layers, p0)
    A_p0 = f0
    for (l, J, a1, a2) in kinks:
        t = a1 * p0[0] + a2 * p0[1] + l[2]
        A_p0 -= J * (t if t > 0 else 0)
    c_res = A_p0 - (gvec[0] * p0[0] + gvec[1] * p0[1])
    S = flip_search(kinks, gvec)
    units = []                       # (a1, a2, bias, w2weight)
    if S is not None:
        for (l, J, a1, a2) in kinks:
            i = kinks.index((l, J, a1, a2))
            if i in S:
                units.append((-a1, -a2, -l[2], J))
            else:
                units.append((a1, a2, l[2], J))
        C = c_res
        for i in S:
            l, J, a1, a2 = kinks[i]
            C += J * l[2]
        carrier = False
    else:
        for (l, J, a1, a2) in kinks:
            units.append((a1, a2, l[2], J))
        carrier = (gvec != (0, 0))
        if carrier:
            n1 = abs(gvec[0]) + abs(gvec[1])
            units.append((gvec[0], gvec[1], 2 * n1 + 1, F(1)))
            C = c_res - (2 * n1 + 1)
        else:
            C = c_res
    if not units:
        # constant function: canonical form [2,0,0,1]
        cl = [([], []), ([], []), ([[]], [c_res])]
        return {"status": "keyed-compiled", "sizes": [2, 0, 0, 1],
                "layers": cl, "kinks": K, "carrier": False,
                "flipped": S is not None, "gvec": gvec,
                "c_res": c_res}
    if len(units) > S_CAP:
        return {"status": "keyed-cap", "kinks": K, "gvec": gvec,
                "c_res": c_res, "carrier": carrier,
                "flipped": S is not None}
    M = F(1)
    corners = [(F(-2), F(-2)), (F(-2), F(2)),
               (F(2), F(-2)), (F(2), F(2))]
    for (a1, a2, bias, w) in units:
        mx = max(a1 * cx + a2 * cy + bias for cx, cy in corners)
        if mx > 0:
            M += abs(w) * mx
    W1 = [[u[0], u[1]] for u in units]
    b1 = [u[2] for u in units]
    W2 = [[u[3] for u in units]]
    b2 = [M]
    W3 = [[F(1)]]
    b3 = [C - M]
    return {"status": "keyed-compiled",
            "sizes": [2, len(units), 1, 1],
            "layers": [(W1, b1), (W2, b2), (W3, b3)],
            "kinks": K, "carrier": carrier, "flipped": S is not None,
            "gvec": gvec, "c_res": c_res, "M": M}


# ---- arm sweeps ---------------------------------------------------------

def sweep_candidate(ipW, sizes_c, layers_c):
    """(b -> raw/ent bytes, exact eps vs ORIGINAL W) for a canonical
    candidate net."""
    curve = []
    for b in SWEEP:
        ql = quantize_layers(layers_c, b)
        ent_bits, per_layer, raw_bits = entropy_accounting(ql, b)
        ipC = build_ipnet(list(sizes_c), ql)
        err, arg = certified_error(ipW, ipC)
        assert isinstance(err, Fraction)
        curve.append({
            "b": b,
            "raw_bits": raw_bits,
            "raw_bytes": -(-raw_bits // 8),
            "ent_bits": round(ent_bits, 6),
            "ent_bytes": math.ceil(ent_bits / 8),
            "per_layer": per_layer,
            "err": str(err),
            "err_f": float(err),
            "argmax": arg,
        })
    return curve


def bytes_star(curve, gate):
    """min ent_bytes over feasible b (err <= gate); None if empty."""
    best = None
    for c in curve:
        if F(c["err"]) <= gate:
            if best is None or c["ent_bytes"] < best:
                best = c["ent_bytes"]
    return best


def sweep_row_zero(ipW, sizes, layers):
    """The T0 recomputation of the WP-H baseline curve."""
    return sweep_candidate(ipW, sizes, layers)


# ---- smoke battery ------------------------------------------------------

def battery():
    res = {}
    A1, B1, A2, B2, B3 = hc_nets()
    iA1 = build_ipnet(A1.sizes, A1.layers)
    iB1 = build_ipnet(B1.sizes, B1.layers)
    iA2 = build_ipnet(A2.sizes, A2.layers)
    iB2 = build_ipnet(B2.sizes, B2.layers)
    iB3 = build_ipnet(B3.sizes, B3.layers)

    # HC-W: the WP-H hand cases (copied instrument must reproduce)
    e1, _ = certified_error(iA1, iB1)
    check(e1 == F(1), f"HC1: got {e1} != 1")
    e2, _ = certified_error(iA2, iB2)
    check(e2 == F(1, 4), f"HC2: got {e2} != 1/4")
    e3, _ = certified_error(iA2, iB3)
    check(e3 == F(0), f"HC3: got {e3} != 0")
    res["HC_W"] = [str(e1), str(e2), str(e3)]
    check(q_b(F(1, 256), 0) == 0, "HC4a")
    check(q_b(F(1, 2), 0) == 1, "HC4b (tie -> +inf)")
    check(q_b(F(-1, 2), 0) == 0, "HC4c (tie -> +inf)")
    check(q_b(F(3, 4), 1) == 1, "HC4d")
    check(q_b(F(1, 3), 1) == F(1, 2), "HC4e")

    # RED-overlay / RED-instrument / RED-float (copied controls)
    e_r1, _ = certified_error(iA1, iB1, lines_override=list(EDGES))
    check(e_r1 == F(0) and e_r1 != e1,
          "RED-overlay: dropped A's lines")
    res["RED_overlay"] = str(e_r1)
    e_r3, _ = certified_error(iA2, iB2, corrupt_B_b3=True)
    check(e_r3 == F(0) and e_r3 != e2,
          "RED-instrument: corrupt B b3")
    res["RED_instrument"] = str(e_r3)
    try:
        build_ipnet([2, 1, 1, 1], [([[0.5, F(0)]], [F(0)]),
                                   ([[F(1)]], [F(0)]),
                                   ([[F(1)]], [F(0)])])
        check(False, "RED-float: float weight did not raise")
    except TypeError:
        check(True, "")
    try:
        canon_line(0.5, 1, 2)
        check(False, "RED-float: float line coefficient did not raise")
    except TypeError:
        check(True, "")
    res["RED_float"] = "raised"

    # machinery equality on HC nets over the 64x64 grid
    mism = 0
    for net, ip in ((A1, iA1), (B1, iB1), (A2, iA2), (B2, iB2),
                    (B3, iB3)):
        for a in CEN.GRID:
            for b_ in CEN.GRID:
                got = F(eval_int(ip, grid_point_num(a),
                                 grid_point_num(b_), 63),
                        63 * ip["den_factor"])
                want = R.net_eval(net, (a, b_))
                if got != want:
                    mism += 1
    check(mism == 0, f"HC machinery equality: {mism} mismatches")
    res["machinery_eq_mismatches"] = mism

    # ---- new hand cases ------------------------------------------------
    # HC-C2a: dead l1 unit removed; eps == 0
    n = rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)]], [F(-3), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs = []
    fired = {"C1": False, "C2": [], "C3": [], "C4": [], "C5": [],
             "C6": [], "C7": False}
    amap1, amap2 = [0, 1], [0]
    s, l, r = rule_C2(list(n.sizes), copy_layers(n.layers), certs,
                      fired, amap1)
    check(r == [0] and s == [2, 1, 1, 1],
          f"HC-C2a: removal {r} sizes {s}")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C2a eps")
    res["HC_C2a"] = "ok"

    # HC-C2b: boundary u = x1 - 2 is dead (max = 0 at corner)
    n = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(-2)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs, fired = [], {"C1": False, "C2": [], "C3": [], "C4": [],
                        "C5": [], "C6": [], "C7": False}
    s, l, r = rule_C2(list(n.sizes), copy_layers(n.layers), certs,
                      fired, [0])
    check(r == [0], f"HC-C2b: boundary dead not removed ({r})")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C2b eps")
    res["HC_C2b"] = "ok"

    # HC-C2c: affine-live u = x1 + 2 must NOT be removed
    n = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(2)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs, fired = [], {"C1": False, "C2": [], "C3": [], "C4": [],
                        "C5": [], "C6": [], "C7": False}
    _, _, r = rule_C2(list(n.sizes), copy_layers(n.layers), certs,
                      fired, [0])
    check(r == [], f"HC-C2c: affine-live unit removed ({r})")
    res["HC_C2c"] = "ok"

    # HC-C3a: dead l2 gate removed; eps == 0
    n = rp.Net([2, 1, 2, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)], [F(1)]], [F(0), F(-3)]),
        ([[F(1), F(1)]], [F(0)])])
    certs, fired = [], {"C1": False, "C2": [], "C3": [], "C4": [],
                        "C5": [], "C6": [], "C7": False}
    s, l, r = rule_C3(list(n.sizes), copy_layers(n.layers), certs,
                      fired, [0, 1])
    check(r == [1] and s == [2, 1, 1, 1],
          f"HC-C3a: removal {r} sizes {s}")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C3a eps")
    res["HC_C3a"] = "ok"

    # HC-C3b: live l2 gate (max = 1/2 > 0) must NOT be removed
    n = rp.Net([2, 1, 2, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)], [F(1)]], [F(0), F(-3, 2)]),
        ([[F(1), F(1)]], [F(0)])])
    certs, fired = [], {"C1": False, "C2": [], "C3": [], "C4": [],
                        "C5": [], "C6": [], "C7": False}
    _, _, r = rule_C3(list(n.sizes), copy_layers(n.layers), certs,
                      fired, [0, 1])
    check(r == [], f"HC-C3b: live gate removed ({r})")
    res["HC_C3b"] = "ok"

    # HC-C4: alive unit with zero W2 column removed
    n = rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs, fired = [], {"C1": False, "C2": [], "C3": [], "C4": [],
                        "C5": [], "C6": [], "C7": False}
    s, l = rule_C4(list(n.sizes), copy_layers(n.layers), certs,
                   fired, [0, 1], [0])
    check(s == [2, 1, 1, 1], f"HC-C4: sizes {s}")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C4 eps")
    res["HC_C4"] = "ok"

    # HC-C5: constant-live unit folded into b2
    n = rp.Net([2, 2, 1, 1], [
        ([[F(0), F(0)], [F(1), F(0)]], [F(2), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs, fired = [], {"C1": False, "C2": [], "C3": [], "C4": [],
                        "C5": [], "C6": [], "C7": False}
    s, l = rule_C5(list(n.sizes), copy_layers(n.layers), certs,
                   fired, [0, 1], [0])
    check(s == [2, 1, 1, 1] and l[1][1][0] == 2,
          f"HC-C5: sizes {s} b2 {l[1][1]}")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C5 eps")
    res["HC_C5"] = "ok"

    # HC-C6: proportional rows merged
    n = rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(2), F(0)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs, fired = [], {"C1": False, "C2": [], "C3": [], "C4": [],
                        "C5": [], "C6": [], "C7": False}
    s, l = rule_C6(list(n.sizes), copy_layers(n.layers), certs,
                   fired, [0, 1], [0])
    check(s == [2, 1, 1, 1] and l[1][0][0][0] == 3,
          f"HC-C6: sizes {s} W2 {l[1][0]}")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C6 eps")
    res["HC_C6"] = "ok"

    # HC-C1: sigma(x1)-sigma(x1) net -> [2,0,0,1], b3 = 0
    n = rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)]], [F(0), F(0)]),
        ([[F(1), F(-1)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs = []
    s, l, cst = rule_C1(list(n.sizes), copy_layers(n.layers), certs)
    check(cst and s == [2, 0, 0, 1] and l[2][1][0] == 0,
          f"HC-C1: const {cst} sizes {s} b3 {l[2][1]}")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C1 eps")
    res["HC_C1"] = "ok"

    # HC-C7: permutation byte-neutrality (hand net, all 11 budgets)
    n = rp.Net([2, 2, 2, 1], [
        ([[F(1), F(2)], [F(3), F(-1)]], [F(0), F(1, 2)]),
        ([[F(1), F(-1)], [F(2), F(1)]], [F(0), F(-1)]),
        ([[F(1), F(2)]], [F(1, 4)])])
    ipN = build_ipnet(n.sizes, n.layers)
    cN = sweep_candidate(ipN, list(n.sizes), n.layers)
    pl = copy_layers(n.layers)
    W1, b1 = pl[0]
    pl[0] = ([W1[1], W1[0]], [b1[1], b1[0]])
    W2, b2 = pl[1]
    pl[1] = ([[W2[r][1], W2[r][0]] for r in range(2)], b2)
    W2, b2 = pl[1]
    pl[1] = ([W2[1], W2[0]], [b2[1], b2[0]])
    W3, b3 = pl[2]
    pl[2] = ([[W3[0][1], W3[0][0]]], b3)
    cP = sweep_candidate(ipN, list(n.sizes), pl)
    check(certified_error(ipN, build_ipnet(list(n.sizes), pl))[0] == 0,
          "HC-C7: permutation not function-preserving")
    for a, b_ in zip(cN, cP):
        check(a["ent_bytes"] == b_["ent_bytes"] and
              a["raw_bytes"] == b_["raw_bytes"] and
              a["err"] == b_["err"],
              f"HC-C7: b={a['b']} byte drift "
              f"{a['ent_bytes']} vs {b_['ent_bytes']}")
    res["HC_C7"] = "ok"

    # HC-C8 (dated correction 07e60ce): row (37,-12,5)/256 ->
    # primitive-integer row, c = 256, eps == 0
    n = rp.Net([2, 1, 1, 1], [
        ([[F(37, 256), F(-12, 256)]], [F(5, 256)]),
        ([[F(1, 128)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    certs = []
    s, l, firedB, _ = canonicalize_B(list(n.sizes), n.layers)
    check(firedB, "HC-C8: C8 did not fire")
    check(l[0][0][0] == [F(37), F(-12)] and l[0][1][0] == F(5),
          f"HC-C8: row {l[0]}")
    check(l[1][0][0][0] == 1 and l[2][0][0][0] == F(1, 32768),
          f"HC-C8: pass-through {l[1][0]} W3 {l[2][0]} "
          f"(l1 c=256 then l2 c=32768)")
    check(certified_error(build_ipnet(n.sizes, n.layers),
                          build_ipnet(s, l))[0] == 0, "HC-C8 eps")
    res["HC_C8"] = "ok"

    # HC-S1: the NOTE-1 E-pair, embedded depth-2; known key
    n = rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(5)]),
        ([[F(1)]], [F(-5)])])
    cens = kink_census(list(n.sizes), n.layers)
    comp = compile_S(list(n.sizes), n.layers, cens)
    check(comp["status"] == "keyed-compiled",
          f"HC-S1: status {comp['status']}")
    check(comp["kinks"] == 1 and comp["gvec"] == (F(1), F(0)) and
          comp["c_res"] == 0 and comp["carrier"] and
          not comp["flipped"],
          f"HC-S1: key {comp.get('kinks')} g {comp.get('gvec')} "
          f"c {comp.get('c_res')}")
    check(comp["M"] == 8 and comp["layers"][2][1][0] == F(-11),
          f"HC-S1: M {comp.get('M')} b3 {comp['layers'][2][1]}")
    e = certified_error(build_ipnet(n.sizes, n.layers),
                        build_ipnet(comp["sizes"],
                                    comp["layers"]))[0]
    check(e == 0, f"HC-S1: certified eps {e} != 0")
    res["HC_S1"] = "ok"

    # HC-S2: the beyond-shallow witness; known per-segment J's
    n = rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(-2), F(1)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)])])
    cens = kink_census(list(n.sizes), n.layers)
    got = {l: sorted(set(Js)) for l, Js in cens.items() if Js}
    # NOTE (battery-internal correction, pre-registered-run): the
    # first frozen expectation for line (2,-1,0) was [-1, 0] — a
    # sign slip in the hand derivation (delta-g computed g- - g+
    # instead of g+ - g-; the E-M004-1 erratum class). The correct
    # jump, per M004's jump formula (J = (g+ - g-) . a / |a|^2, the
    # code's convention, verified by hand at the midpoint probe):
    # +1 on the (0,0)-(1,2) segment. Recorded in the report.
    want = {(0, 1, 0): [F(1), F(2)], (1, 0, 0): [F(-2), F(0)],
            (2, -1, 0): [F(0), F(1)]}
    check(got == want, f"HC-S2: census {got} != {want}")
    comp = compile_S(list(n.sizes), n.layers, cens)
    check(comp["status"] == "beyond",
          f"HC-S2: status {comp['status']} != beyond")
    # RED-key: force first-segment compile MUST be caught (eps != 0)
    fc = compile_S(list(n.sizes), n.layers, cens,
                   force_first_segment=True)
    e = certified_error(build_ipnet(n.sizes, n.layers),
                        build_ipnet(fc["sizes"],
                                    fc["layers"]))[0]
    check(e != 0, f"RED-key: wrong key certified eps {e} == 0")
    res["HC_S2"] = "beyond"
    res["RED_key_eps"] = str(e)

    # RED-wrong: naive +/- flip caught (eps = 2, attained at x1=+-2)
    wrong = rp.Net([2, 1, 1, 1], [
        ([[F(-1), F(0)]], [F(0)]),
        ([[F(-1)]], [F(0)]),
        ([[F(1)]], [F(0)])])
    e = certified_error(iA2, build_ipnet(wrong.sizes,
                                        wrong.layers))[0]
    check(e == 2, f"RED-wrong: eps {e} != 2")
    # the per-step certificate machinery would REJECT it: the
    # certificate IS the eps == 0 test, demonstrated directly
    check(e != 0, "RED-wrong: a step certificate would ACCEPT")
    res["RED_wrong_eps"] = str(e)

    # RED-float in the canonicalization value paths: a DEAD float
    # unit reaches the certificate (build_ipnet/_F) and must raise
    try:
        rule_C2([2, 1, 1, 1],
                [([[0.0, 0.0]], [-1.0]),
                 ([[F(1)]], [F(0)]),
                 ([[F(1)]], [F(0)])], [], {"C2": []}, [0])
        check(False, "RED-float2: float row did not raise")
    except TypeError:
        check(True, "")
    res["RED_float2"] = "raised"

    return res


# ---- production ---------------------------------------------------------

FROZEN_WPH = json.load(open(os.path.join(
    ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
FROZEN_RUN3 = json.load(open(os.path.join(
    ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "results", "results-run3.json")))
FROZEN_WPP1 = json.load(open(os.path.join(
    ROOT, "audits", "wp-p1-shared-template",
    "results-wpp1.json")))


def t0_controls(tag, curve0, fz):
    """Bitwise row-zero reproduction vs frozen results-wph.json."""
    ok = True
    for b in SWEEP:
        mine, fr = curve0[b], fz["curve"][b]
        ok &= check(mine["ent_bytes"] == fr["ent_bytes"] and
                    mine["raw_bytes"] == fr["raw_bytes"] and
                    mine["err"] == fr["err"],
                    f"T0: {tag} b={b} mismatch")
    ok &= check(curve0[8]["ent_bytes"] == fz["ent_bytes_b8"],
                f"T0: {tag} b8 ent_bytes")
    for g, key in ((F(1, 16), "bytes_star_1_16"),
                   (F(1, 256), "bytes_star_1_256")):
        ok &= check(bytes_star(curve0, g) == fz[key],
                    f"T0: {tag} {key}")
    return ok


def pm_pairs(sizes, layers):
    """Exact +/- row-pair census (predicted 0 on trained nets)."""
    cnt = 0
    W1, b1 = layers[0]
    for i in range(len(W1)):
        for k in range(i + 1, len(W1)):
            vi = tuple(W1[i]) + (b1[i],)
            vk = tuple(W1[k]) + (b1[k],)
            if vi == tuple(-x for x in vk):
                cnt += 1
    W2, b2 = layers[1]
    for j in range(len(W2)):
        for l in range(j + 1, len(W2)):
            vj = tuple(W2[j]) + (b2[j],)
            vl = tuple(W2[l]) + (b2[l],)
            if vj == tuple(-x for x in vl):
                cnt += 1
    return cnt


def process_net(tag, sizes0, layers0, run3rec, is_trained):
    ipW = build_ipnet(list(sizes0), layers0)
    rec = {"sizes": list(sizes0), "params": net_params(sizes0),
           "n_lines": len(ipW["lines"]),
           "exp024_W": run3rec["W"], "exp024_P": run3rec["P"]}
    # P5 self-error
    e_self, _ = certified_error(ipW, ipW)
    check(e_self == 0, f"P5: {tag} self-error {e_self} != 0")
    # T0: row-zero curve recomputed + bitwise controls
    curve0 = sweep_row_zero(ipW, list(sizes0), layers0)
    rec["row_zero_ok"] = t0_controls(tag, curve0,
                                     FROZEN_WPH["trained"][tag]
                                     if tag in FROZEN_WPH["trained"]
                                     else FROZEN_WPH["random"][tag])
    rec["row_zero"] = curve0
    rec["pm_pairs"] = pm_pairs(sizes0, layers0)
    rec["census_dead"] = run3rec["dead_units"]

    # ---- arm A
    certs = []
    sizesA, layersA, fired, _, is_const = canonicalize_A(
        list(sizes0), layers0)
    rec["const"] = is_const
    rec["armA"] = {"sizes": list(sizesA), "fired": fired,
                   "n_certs": len(certs),
                   "changed": not same_net(sizes0, layers0,
                                           sizesA, layersA),
                   "lattice_only": (not is_const and
                                    not fired["C5"] and
                                    not fired["C6"])}
    curveA = sweep_candidate(ipW, sizesA, layersA)
    # B-EXACT: the whole-pipeline certificate
    e = certified_error(ipW, build_ipnet(sizesA, layersA))[0]
    check(e == 0, f"B-EXACT: {tag} armA eps {e} != 0")
    rec["armA"]["eps_exact"] = str(e)
    rec["armA"]["curve"] = curveA
    # E0': lattice-only trained nets must be identity-quantized at
    # b>=8 (removals/permutations preserve the 1/256 lattice; random
    # nets are k/(64*fan-in) — NOT dyadic — excluded by declaration)
    if is_trained and rec["armA"]["lattice_only"]:
        for b in (8, 9, 10):
            check(F(curveA[b]["err"]) == 0,
                  f"E0p: {tag} b={b} identity error "
                  f"{curveA[b]['err']}")
    # ---- arm B
    sizesB, layersB, firedB, _ = canonicalize_B(sizesA, layersA)
    if firedB:
        e = certified_error(ipW, build_ipnet(sizesB, layersB))[0]
        check(e == 0, f"B-EXACT: {tag} armB eps {e} != 0")
        rec["armB"] = {"sizes": list(sizesB), "changed": True,
                       "eps_exact": str(e),
                       "curve": sweep_candidate(ipW, sizesB, layersB)}
    else:
        rec["armB"] = None
    # ---- arm S
    if is_const:
        rec["armS"] = {"status": "keyed-trivial",
                       "note": "C1-constant: key empty; armS == armA"}
    else:
        cens = kink_census(list(sizes0), layers0)
        censJ = {f"{l[0]},{l[1]},{l[2]}": [str(J) for J in Js]
                 for l, Js in sorted(cens.items())}
        comp = compile_S(list(sizes0), layers0, cens)
        entry = {"census": censJ, "status": comp["status"]}
        if comp["status"] == "keyed-compiled":
            ipS = build_ipnet(comp["sizes"], comp["layers"])
            e = certified_error(ipW, ipS)[0]
            check(e == 0, f"P-can-S: {tag} armS eps {e} != 0")
            entry["eps_exact"] = str(e)
            entry["sizes"] = comp["sizes"]
            entry["kinks"] = comp["kinks"]
            entry["carrier"] = comp["carrier"]
            entry["flipped"] = comp["flipped"]
            entry["gvec"] = [str(x) for x in comp["gvec"]]
            entry["c_res"] = str(comp["c_res"])
            entry["curve"] = sweep_candidate(ipW, comp["sizes"],
                                             comp["layers"])
            side = 0 if same_net(sizes0, layers0,
                                 comp["sizes"], comp["layers"]) else 1
            bs16 = bytes_star(entry["curve"], F(1, 16))
            bs256 = bytes_star(entry["curve"], F(1, 256))
            entry["floors"] = {
                "side": side,
                "1_16": bs16 + side if bs16 is not None else None,
                "1_256": bs256 + side if bs256 is not None else None}
        elif comp["status"] == "keyed-cap":
            entry["kinks"] = comp["kinks"]
            entry["gvec"] = [str(x) for x in comp["gvec"]]
            entry["c_res"] = str(comp["c_res"])
        rec["armS"] = entry

    # ---- floors (frozen: ent_bytes + side tag)
    def arm_floors(sizes_c, layers_c, curve):
        side = 0 if same_net(sizes0, layers0, sizes_c, layers_c) else 1
        return {"side": side,
                "1_16": (bytes_star(curve, F(1, 16)) + side
                         if bytes_star(curve, F(1, 16)) is not None
                         else None),
                "1_256": (bytes_star(curve, F(1, 256)) + side
                          if bytes_star(curve, F(1, 256)) is not None
                          else None)}

    rec["armA"]["floors"] = arm_floors(sizesA, layersA, curveA)
    if rec["armB"]:
        rec["armB"]["floors"] = arm_floors(
            sizesB, layersB, rec["armB"]["curve"])
    return rec


def compute_production():
    frozen, trained, random = rebuild_corpus()
    loader_controls(frozen, trained, random)
    rec = {"trained": {}, "random": {}}
    for tag, r in trained.items():
        rec["trained"][tag] = process_net(
            tag, r["sizes"], r["net"].layers,
            frozen["trained"][tag], True)
        print(f"  done {tag}")
    for tag, r in random.items():
        rec["random"][tag] = process_net(
            tag, r["sizes"], r["net"].layers,
            frozen["random"][tag], False)
        print(f"  done {tag}")

    # machinery equality: 4 declared nets, original + canonical form
    nets_all = {}
    nets_all.update(trained)
    nets_all.update(random)
    for tag in ("pwl3-a0-s0", "fold-a1-s1", "bump-a2-s2", "rnd-a2-s0"):
        r = rec["trained"].get(tag) or rec["random"][tag]
        net = nets_all[tag]["net"]
        ip = build_ipnet(net.sizes, net.layers)
        mism = 0
        for a in CEN.GRID:
            for b_ in CEN.GRID:
                got = F(eval_int(ip, grid_point_num(a),
                                 grid_point_num(b_), 63),
                        63 * ip["den_factor"])
                if got != R.net_eval(net, (a, b_)):
                    mism += 1
        check(mism == 0, f"P6: {tag} {mism} machinery-eval mismatches")
        # canonical form
        sA = r["armA"]["sizes"]
        _, layersA, _, _, _ = canonicalize_A(
            list(net.sizes), net.layers)
        if sA[1] >= 1 and sA[2] >= 1:
            cnet = rp.Net(sA, layersA)
            ipC = build_ipnet(sA, layersA)
            mism = 0
            for a in CEN.GRID:
                for b_ in CEN.GRID:
                    got = F(eval_int(ipC, grid_point_num(a),
                                     grid_point_num(b_), 63),
                            63 * ipC["den_factor"])
                    if got != R.net_eval(cnet, (a, b_)):
                        mism += 1
            check(mism == 0,
                  f"P6c: {tag} canonical {mism} mismatches")
        else:
            ipC = build_ipnet(sA, layersA)
            f0 = F(eval_int(ipC, 0, 0, 1), ipC["den_factor"])
            okc = all(
                F(eval_int(ipC, grid_point_num(a),
                           grid_point_num(b_), 63),
                  63 * ipC["den_factor"]) == f0
                for a in CEN.GRID for b_ in CEN.GRID)
            check(okc, f"P6c: {tag} degenerate canonical not const")

    # ---- classification + bars
    const_tags = sorted(t for t, r in rec["trained"].items()
                        if r["const"])
    nonconst = sorted(t for t, r in rec["trained"].items()
                      if not r["const"])
    rec["classification"] = {
        "const_tags": const_tags, "n_const": len(const_tags),
        "n_nonconst": len(nonconst)}
    wpp1 = sorted(FROZEN_WPP1["classification"]["const_tags"])
    check(const_tags == wpp1,
          f"B-CONST: {const_tags} != WP-P1 frozen {wpp1}")

    def canon_floor(r, gate_key):
        best = None
        for arm in ("armA", "armB", "armS"):
            a = r.get(arm)
            if a and a.get("floors") and a["floors"][gate_key] \
                    is not None:
                v = a["floors"][gate_key]
                best = v if best is None else min(best, v)
        return best

    stats = {"win": 0, "ge25": 0, "eq": 0, "worse": 0, "infeas": 0}
    ratios_ent = []
    per_net = {}
    for tag in nonconst:
        r = rec["trained"][tag]
        rz16 = FROZEN_WPH["trained"][tag]["bytes_star_1_16"]
        c16 = canon_floor(r, "1_16")
        cls = None
        if c16 is None:
            cls = "infeas"
        elif c16 < rz16:
            cls = "win"
        elif c16 == rz16:
            cls = "eq"
        else:
            cls = "worse"
        stats[{"win": "win", "eq": "eq", "worse": "worse",
               "infeas": "infeas"}[cls]] += 1
        if c16 is not None and 4 * c16 <= 3 * rz16:
            stats["ge25"] += 1
        per_net[tag] = {"rz16": rz16, "c16": c16, "class": cls,
                        "rz256": FROZEN_WPH["trained"][tag]
                        ["bytes_star_1_256"],
                        "c256": canon_floor(r, "1_256"),
                        "armA_b8_ent_bits":
                            r["armA"]["curve"][8]["ent_bits"],
                        "rz_b8_ent_bits":
                            r["row_zero"][8]["ent_bits"],
                        "fired": {k: v for k, v in
                                  r["armA"]["fired"].items()
                                  if v}}
        ratios_ent.append(r["armA"]["curve"][8]["ent_bits"] /
                          r["row_zero"][8]["ent_bits"])
    med = statistics.median(ratios_ent) if ratios_ent else None
    n_keyed = sum(1 for t, r in rec["trained"].items()
                  if r["armS"].get("status", "").startswith("keyed"))
    n_beyond = sum(1 for t, r in rec["trained"].items()
                   if r["armS"].get("status") == "beyond")
    n_cap = sum(1 for t, r in rec["trained"].items()
                if r["armS"].get("status") == "keyed-cap")
    rec["bars"] = {
        "B_WIN": {"n_nonconst": len(nonconst), **stats,
                  "verdict": "REGISTERS" if stats["ge25"] >= 11
                  else "DOES NOT REGISTER"},
        "B_ENT": {"median_ratio_b8": med,
                  "verdict": "REGISTERS (floor shrinks)"
                  if med is not None and med <= 0.85
                  else "DOES NOT REGISTER"},
        "B_S": {"n_keyed": n_keyed, "n_beyond": n_beyond,
                "n_cap": n_cap},
        "B_PM": {"pairs": sum(r["pm_pairs"] for r in
                              rec["trained"].values())},
        "nonconst_table": per_net,
    }
    return rec


def writer(rec, meta):
    """Serialize with type asserts: every curve err must be an exact
    Fraction string."""
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            for c in r["row_zero"] + r["armA"]["curve"]:
                e = F(c["err"])
                assert isinstance(e, Fraction)
                assert c["err"] == str(e)
            if r.get("armB"):
                for c in r["armB"]["curve"]:
                    e = F(c["err"])
                    assert isinstance(e, Fraction)
                    assert c["err"] == str(e)
            if r["armS"].get("curve"):
                for c in r["armS"]["curve"]:
                    e = F(c["err"])
                    assert isinstance(e, Fraction)
                    assert c["err"] == str(e)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-P7 executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")

    print("SMOKE BATTERY")
    s1 = battery()
    s2 = battery()
    d1 = json.dumps(s1, sort_keys=True)
    d2 = json.dumps(s2, sort_keys=True)
    check(d1 == d2, "smoke determinism: battery not byte-identical")
    print(f"smoke done: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    if FAILS:
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)

    print("REGISTERED RUN")
    rec1 = compute_production()
    ser1 = writer(rec1, {})
    print("determinism pass 2 ...")
    rec2 = compute_production()
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "P7: production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "sweep": SWEEP, "box": "[-2,2]^2",
        "gates": ["1/16", "1/256"],
        "skeleton_commit": "f26511e",
        "correction_commit": "07e60ce",
        "instrument_copy": "wp-harness-protocol/executor.py@176bef9",
        "smoke": s1,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-wpp7.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    print(f"B-WIN: {b['B_WIN']['verdict']} — "
          f"win {b['B_WIN']['win']}/22, ge25 {b['B_WIN']['ge25']}/22, "
          f"eq {b['B_WIN']['eq']}, worse {b['B_WIN']['worse']}, "
          f"infeas {b['B_WIN']['infeas']}")
    print(f"B-ENT: {b['B_ENT']['verdict']} — median b8 ratio "
          f"{b['B_ENT']['median_ratio_b8']}")
    print(f"B-S: keyed {b['B_S']['n_keyed']}, beyond "
          f"{b['B_S']['n_beyond']}, cap {b['B_S']['n_cap']}")
    print(f"B-PM: +/- pairs {b['B_PM']['pairs']}")
    print(f"const: {rec1['classification']['n_const']} (WP-P1 "
          f"cross-check in checks)")
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"end {date1}  wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        crash = traceback.format_exc()
        print(crash)
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(crash)
        sys.exit(2)
