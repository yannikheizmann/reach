#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-H shared scoring harness (frozen prereg:
audits/wp-harness-protocol/skeleton.md, commit 2c0be62, BEFORE this
run). Implements: smoke battery (hand cases, RED controls,
machinery equality, determinism) then the registered run (corpus
rebuild per the frozen census.py, loader-divergence controls P1–P4,
quantization sweep b ∈ {0..10}, certified error by the overlay-
vertex scan, entropy byte accounting both ways, P-bars, frozen bars
E0/Q1/F0/P-F). ONE process; the registered run proceeds only if the
smoke battery passes. All certified-error value paths are exact
integer/Fraction; a float in a value path raises (declared guard).
Floats appear ONLY in: the P3 drift recompute (mirrors census
verbatim), the entropy log2 costs (cost-model reals), display
rounding. Exit 0 pass, 1 registered FAIL, 2 crash (preserved)."""

import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction
from itertools import product
from math import gcd, log2

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction
SWEEP = list(range(0, 11))            # b = 0..10 (frozen)
GATES = [F(1, 16), F(1, 256)]         # Q1 bar gate + context gate
BOX = 2                               # B = [-2,2]^2 (frozen, binding)
EDGES = [(1, 0, 2), (1, 0, -2), (0, 1, 2), (0, 1, -2)]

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


# ---- value-path guards -------------------------------------------------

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


# ---- integer-projected nets + line sets --------------------------------
#
# DATED CODE FIX (2026-11-22, caught by the smoke battery BEFORE the
# registered run): the first implementation scaled ALL weights by one
# global D = lcm of denominators; that rescales each layer's VALUE by
# D again (D² per layer) — correct only for all-integer nets (HC1) and
# self-cancelling on A-vs-A scans. Fix: PER-LAYER denominators D_ℓ =
# lcm of layer ℓ's weight denominators, with the running value
# denominator den_ℓ = q·Π_{k≤ℓ} D_k tracked exactly:
#   z_ℓ_num = W_ℓ_int·h_{ℓ−1}_num + b_ℓ_int·den_{ℓ−1},  den_ℓ = den_{ℓ−1}·D_ℓ
# (value = z_ℓ_num/den_ℓ; ReLU acts on numerators since den > 0).
# Verified against HC2/HC3 and the frozen machinery evaluator (P6).

def build_ipnet(sizes, frac_layers):
    """Integer-projected net: per-layer scaling D_l (positive scaling
    moves no line and f is tracked exactly via the running
    denominator); crease-line set = layer-1 lines + ALL masked-form
    lines over ALL 2^h1 states (the tropics.masked_forms_direct
    idiom), zero-direction forms skipped. Lines are canonicalized
    (gcd + first-nonzero-positive, the reps.line_norm idiom)."""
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
    """Exact integer forward pass at (nx/q, ny/q), q > 0, with the
    per-layer running denominator (see the dated fix above). Returns
    the output NUMERATOR; f = num / (q * den_factor)."""
    layers, Ds = ip["layers"], ip["Ds"]
    den = q                       # den_{l-1} (input denominator)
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


# ---- the certified-error instrument (overlay-vertex scan) --------------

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


# ---- quantization + entropy accounting ---------------------------------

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


# ---- smoke battery (frozen skeleton §2–§3) ------------------------------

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


def smoke_battery():
    results = {}
    A1, B1, A2, B2, B3 = hc_nets()
    iA1 = build_ipnet(A1.sizes, A1.layers)
    iB1 = build_ipnet(B1.sizes, B1.layers)
    iA2 = build_ipnet(A2.sizes, A2.layers)
    iB2 = build_ipnet(B2.sizes, B2.layers)
    iB3 = build_ipnet(B3.sizes, B3.layers)

    # 1. hand cases (exact known answers)
    e1, v1 = certified_error(iA1, iB1)
    check(e1 == F(1), f"HC1: got {e1} != 1")
    e2, v2 = certified_error(iA2, iB2)
    check(e2 == F(1, 4), f"HC2: got {e2} != 1/4")
    e3, v3 = certified_error(iA2, iB3)
    check(e3 == F(0), f"HC3: got {e3} != 0")
    results["HC"] = [str(e1), str(e2), str(e3)]
    check(q_b(F(1, 256), 0) == 0, "HC4a")
    check(q_b(F(1, 2), 0) == 1, "HC4b (tie -> +inf)")
    check(q_b(F(-1, 2), 0) == 0, "HC4c (tie -> +inf)")
    check(q_b(F(3, 4), 1) == 1, "HC4d")
    check(q_b(F(1, 3), 1) == F(1, 2), "HC4e")
    results["HC4"] = [str(q_b(F(1, 256), 0)), str(q_b(F(1, 2), 0)),
                      str(q_b(F(-1, 2), 0)), str(q_b(F(3, 4), 1)),
                      str(q_b(F(1, 3), 1))]

    # 2. RED-overlay: corrupted overlay MUST change the certified error
    e_red1, _ = certified_error(iA1, iB1, lines_override=list(EDGES))
    check(e_red1 == F(0) and e_red1 != e1,
          f"RED-overlay: dropped A's lines, got {e_red1} (want 0 != 1)")
    results["RED_overlay"] = str(e_red1)

    # 3. RED-instrument: corrupted evaluation MUST change the error
    e_red3, _ = certified_error(iA2, iB2, corrupt_B_b3=True)
    check(e_red3 == F(0) and e_red3 != e2,
          f"RED-instrument: corrupt B b3, got {e_red3} (want 0 != 1/4)")
    results["RED_instrument"] = str(e_red3)

    # 4. RED-float: a float in a value path MUST raise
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
    results["RED_float"] = "raised"

    # 5. machinery equality: integer path == reps.net_eval on the
    #    HC nets over the full 64x64 exp-024 probe grid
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
    check(mism == 0, f"machinery equality: {mism} mismatches")
    results["machinery_eq_mismatches"] = mism
    return results


# ---- corpus rebuild + loader-divergence controls ------------------------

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


# ---- the registered sweep ----------------------------------------------

def sweep_net(net):
    A = build_ipnet(net.sizes, net.layers)
    curve = []
    for b in SWEEP:
        ql = quantize_layers(net.layers, b)
        ent_bits, per_layer, raw_bits = entropy_accounting(ql, b)
        B = build_ipnet(net.sizes, ql)
        err, arg = certified_error(A, B)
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
    # self-error control P5
    e_self, _ = certified_error(A, A)
    return A, curve, e_self


def bytes_star(curve, gate):
    """min ent_bytes over feasible b (err <= gate); None if empty."""
    best = None
    for c in curve:
        if F(c["err"]) <= gate:
            if best is None or c["ent_bytes"] < best:
                best = c["ent_bytes"]
    return best


# ---- P6/P8 cross-checks -------------------------------------------------

def p6_machinery_equality(nets, tags):
    mism = 0
    for tag in tags:
        net = nets[tag]["net"]
        ip = build_ipnet(net.sizes, net.layers)
        for a in CEN.GRID:
            for b_ in CEN.GRID:
                got = F(eval_int(ip, grid_point_num(a),
                                 grid_point_num(b_), 63),
                        63 * ip["den_factor"])
                if got != R.net_eval(net, (a, b_)):
                    mism += 1
    return mism


def grid_point_num(a):
    """GRID entries are F(-2) + F(4i, 63): exact numerator over 63."""
    t = a * 63
    assert t.denominator == 1
    return int(t)


def p8_grid_domination(net, curve):
    """certified error must dominate the 64x64 grid max of |df|."""
    A = build_ipnet(net.sizes, net.layers)
    bad = []
    for c in curve:
        ql = quantize_layers(net.layers, c["b"])
        B = build_ipnet(net.sizes, ql)
        gmax = F(0)
        for a in CEN.GRID:
            for b_ in CEN.GRID:
                nx, ny = grid_point_num(a), grid_point_num(b_)
                denA, denB = 63 * A["den_factor"], 63 * B["den_factor"]
                nA = eval_int(A, nx, ny, 63)
                nB = eval_int(B, nx, ny, 63)
                d = F(abs(nA * denB - nB * denA), denA * denB)
                if d > gmax:
                    gmax = d
        if F(c["err"]) < gmax:
            bad.append((c["b"], str(gmax)))
    return bad


# ---- production ---------------------------------------------------------

def compute_production():
    frozen, trained, random = rebuild_corpus()
    loader_controls(frozen, trained, random)
    rec = {"trained": {}, "random": {}}
    for tag, r in trained.items():
        A, curve, e_self = sweep_net(r["net"])
        check(e_self == 0, f"P5: {tag} self-error {e_self} != 0")
        for b in (8, 9, 10):
            c = curve[b]
            check(F(c["err"]) == 0,
                  f"E0: {tag} b={b} identity error {c['err']} != 0")
        rec["trained"][tag] = {
            "sizes": r["sizes"], "params": net_params(r["sizes"]),
            "n_lines": len(A["lines"]), "curve": curve,
            "drift": r["drift"], "final_mse": r["mse"],
        }
    for tag, r in random.items():
        A, curve, e_self = sweep_net(r["net"])
        check(e_self == 0, f"P5: {tag} self-error {e_self} != 0")
        rec["random"][tag] = {
            "sizes": r["sizes"], "params": net_params(r["sizes"]),
            "n_lines": len(A["lines"]), "curve": curve,
            "drift": r["drift"], "final_mse": None,
        }
    # P6: machinery equality on 4 declared nets
    nets_all = {}
    nets_all.update(trained)
    nets_all.update(random)
    m6 = p6_machinery_equality(nets_all, ["pwl3-a0-s0", "fold-a1-s1",
                                          "bump-a2-s2", "rnd-a2-s0"])
    check(m6 == 0, f"P6: {m6} machinery-eval mismatches")
    rec["p6_mismatches"] = m6
    # P8: grid domination on the declared net
    bad8 = p8_grid_domination(nets_all["xor4-a2-s0"]["net"],
                              rec["trained"]["xor4-a2-s0"]["curve"])
    check(not bad8, f"P8: grid domination violated at {bad8}")
    rec["p8_violations"] = bad8

    # gate readouts + bars
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            curve = r["curve"]
            r["ent_bytes_b8"] = curve[8]["ent_bytes"]
            for g in GATES:
                key = f"bytes_star_{g.numerator}_{g.denominator}"
                r[key] = bytes_star(curve, g)
    ratios = []
    for tag, r in rec["trained"].items():
        bs = r["bytes_star_1_16"]
        if bs is None:
            continue
        r["ratio_1_16"] = bs / r["ent_bytes_b8"]
        ratios.append(r["ratio_1_16"])
    med = statistics.median(ratios) if ratios else None
    # Q1 verdict
    if med is not None and med <= 0.5:
        q1 = "HEADROOM"
    elif med is not None:
        q1 = "RESISTANT"
    else:
        q1 = "UNDEFINED"
    # F0 / P-F floor orders
    f0_viol = [(t, c["b"]) for pop in ("trained", "random")
               for t, r in rec[pop].items() for c in r["curve"]
               if c["b"] >= 1 and c["ent_bytes"] > c["raw_bytes"]]
    pf_viol = [(t, c["b"]) for pop in ("trained", "random")
               for t, r in rec[pop].items() for c in r["curve"]
               if c["b"] >= 4 and c["ent_bytes"] > c["raw_bytes"]]
    rec["bars"] = {
        "E0": "REGISTERS" if not any(
            F(c["err"]) != 0 for r in rec["trained"].values()
            for b in (8, 9, 10) for c in [r["curve"][b]]) else "KILL",
        "Q1": {"median_ratio_1_16": med, "n": len(ratios),
               "verdict": q1},
        "F0": {"violations": len(f0_viol), "sample": f0_viol[:8],
               "verdict": "REGISTERS" if not f0_viol
               else "DOES NOT REGISTER"},
        "P_F": {"violations": len(pf_viol),
                "verdict": "PASS" if not pf_viol else "FAIL"},
    }
    return rec


def writer(rec, meta):
    """Serialize with type asserts: every curve err must be an exact
    Fraction string (K3-style writer assert)."""
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            for c in r["curve"]:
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
    print(f"WP-H executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")

    print("SMOKE BATTERY")
    s1 = smoke_battery()
    s2 = smoke_battery()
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
        "skeleton_commit": "2c0be62",
        "smoke": s1,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-wph.json")
    with open(path, "w") as fh:
        fh.write(final)
    # production write end-to-end: re-parse and compare
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    print(f"E0 (exactness): {b['E0']}")
    print(f"Q1 (headroom @1/16): median ratio "
          f"{b['Q1']['median_ratio_1_16']} over {b['Q1']['n']} "
          f"-> {b['Q1']['verdict']}")
    print(f"F0 (floor order all b>=1): {b['F0']['verdict']} "
          f"({b['F0']['violations']} violations)")
    print(f"P-F (floor order b>=4): {b['P_F']['verdict']} "
          f"({b['P_F']['violations']} violations)")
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
