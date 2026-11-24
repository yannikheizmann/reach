#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-P2 position-indexed linear/bilinear predictor lane
(frozen prereg: audits/wp-p2-position-linear/skeleton.md incl. the two
dated pre-run corrections, commits efb57be + 8fafa99, BEFORE this run).

Implements, cheapest-first, ALL SELF-COSTED per the WP-T ledger discipline:
  null    : g == 0 (C(G) = 0) — the mandatory T-null control, must
            reproduce row zero (results-wph.json) exactly, per net per b;
  g-lin   : per-tensor position-linear fit, exact rational LS, d = 13;
  g-bil   : rank-1 ALS (exact rationals, gauge max|u| -> 1, 30-iter cap),
            1-D tensors free (declared memorization), d = 3(h1+h2)+3;
  g-shared: g-bil parameters shared per (task,arch) cell across the 3 seeds
            (joint ALS; K = 3, the only amortizable variant).

Description scheme (skeleton §3): params quantized to the 1/256 grid
(census tie rule), conveyed as a 5-bit width header + d two's-complement
fields of w bits (C(G) = 5 + d*w bits); the prediction g is the EXACT
function of the quantized params (rank-1 products rounded ONCE to the
1/256 grid); residual r = w - g is coded by per-layer empirical entropy
at budgets b (candidate W'_b = g + q_b(r)); byte total =
ceil(C(G)/8) + ent_bytes(b). Certified error = the WP-H overlay-vertex
scan on B = [-2,2]^2, EXACT rationals, imported from the WP-H executor
(never re-transcribed).

Value paths are exact integer/Fraction; a float in a value path raises
(RED-verified). Floats appear ONLY in entropy log2 costs (cost-model
reals, WP-H convention) and display rounding. ONE process, nice 19,
<= 10 CPU-min budget. Exit 0 pass, 1 registered FAIL, 2 crash
(preserved)."""

import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction
from math import ceil

import numpy as np  # census pulls numpy at import; mirror WP-H

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction
GATE16, GATE256 = F(1, 16), F(1, 256)
SWEEP_NULL = list(range(0, 11))     # null family == row zero (all nets)
SWEEP_T = list(range(0, 9))          # family residual budgets, trained
SWEEP_R = list(range(0, 11))         # family budgets, random controls
EXPECTED_CONST = {"bump": 5, "pwl3": 4, "fold": 3, "xor4": 3}  # WP-H
CORRUPT_NET = "xor4-a2-s0"           # declared corruption-control net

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


# ---- the WP-H instrument, IMPORTED (never re-transcribed) ----------------
WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
CEN = WPH.CEN
R = WPH.R
build_ipnet = WPH.build_ipnet
certified_error = WPH.certified_error
eval_int = WPH.eval_int
q_b = WPH.q_b
quantize_layers = WPH.quantize_layers
entropy_accounting = WPH.entropy_accounting
rebuild_corpus = WPH.rebuild_corpus
EDGES = WPH.EDGES
_F = WPH._F                        # float-in-value-path guard (RED-verified)


def q8(x):
    """1/256-grid quantization, census tie rule (floor(256x+1/2)/256)."""
    return q_b(_F(x), 8)


# ---- exact rational fitting ----------------------------------------------

def solve_exact(A, rhs):
    """Gauss-Jordan in Fractions; asserts non-singular. Every entry is
    coerced to Fraction UP FRONT and the result type-checked — int/int
    true division would silently produce floats (caught by the toy
    smoke before any run; value paths must stay exact)."""
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] + [F(rhs[i])] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        assert piv is not None, "singular normal equations"
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col] / pv
                for c in range(col, n + 1):
                    M[r][c] -= fac * M[col][c]
    out = [M[i][n] / M[i][i] for i in range(n)]
    for x in out:
        if not isinstance(x, Fraction):
            raise TypeError(f"float in fit value path: {x!r}")
    return out


def fit_lin_2d(T):
    """LS for T[i][j] ~ a*i + b*j + c over all (i,j). Exact rationals."""
    T = [[_F(x) for x in row] for row in T]
    rows, cols = len(T), len(T[0])
    s_i2 = s_j2 = s_ij = s_i = s_j = 0
    ti = tj = tt = F(0)
    for i in range(rows):
        for j in range(cols):
            v = T[i][j]
            s_i2 += i * i; s_j2 += j * j; s_ij += i * j
            s_i += i; s_j += j
            ti += i * v; tj += j * v; tt += v
    A = [[s_i2, s_ij, s_i], [s_ij, s_j2, s_j], [s_i, s_j, rows * cols]]
    return solve_exact(A, [ti, tj, tt])          # [a, b, c]


def fit_lin_1d(v):
    """LS for v[i] ~ a*i + c. Exact rationals."""
    v = [_F(x) for x in v]
    n = len(v)
    s_i = sum(range(n))
    s_i2 = sum(i * i for i in range(n))
    tv = sum(v, F(0))
    tiv = sum((i * x for i, x in enumerate(v)), F(0))
    return solve_exact([[s_i2, s_i], [s_i, n]], [tiv, tv])  # [a, c]


def als_rank1(Ts, max_iter=30):
    """Joint exact ALS: min sum_k sum_ij (T_k[i][j] - u_i v_j)^2.
    Init v = ones; deterministic; stop at the exact fixpoint (v stops
    changing) or the frozen 30-iteration cap. Zero-fit guards declared."""
    Ts = [[[_F(x) for x in row] for row in T] for T in Ts]
    rows, cols = len(Ts[0]), len(Ts[0][0])
    K = len(Ts)
    v = [F(1)] * cols
    u = None
    for _ in range(max_iter):
        den = K * sum(x * x for x in v)
        if den == 0:
            u = [F(0)] * rows
            break
        u = []
        for i in range(rows):
            s = F(0)
            for T in Ts:
                row = T[i]
                for j in range(cols):
                    s += row[j] * v[j]
            u.append(s / den)
        den2 = K * sum(x * x for x in u)
        if den2 == 0:
            break
        newv = []
        for j in range(cols):
            s = F(0)
            for T in Ts:
                for i in range(rows):
                    s += T[i][j] * u[i]
            newv.append(s / den2)
        if newv == v:
            v = newv
            break
        v = newv
    return u, v


def gauge_rank1(u, v):
    """s = max|u_i|; u' = u/s (max |u'| = 1), v' = v*s. Zero u kept."""
    s = max((abs(x) for x in u), default=F(0))
    if s == 0:
        return list(u), list(v)
    return [x / s for x in u], [x * s for x in v]


# ---- family fits -> parameter groups --------------------------------------
# group = (kind, role, shape, raw_params); role "W" (matrix) or "b" (vector)
# kinds: lin2d (a,b,c), lin1d (a,c), const (c), rank1 (u...,v...), free

def fit_lin_groups(net):
    L = net.layers
    g = []
    g.append(("lin2d", "W", (len(L[0][0]), len(L[0][0][0])),
              fit_lin_2d(L[0][0])))
    g.append(("lin1d", "b", (len(L[0][1]),), fit_lin_1d(L[0][1])))
    g.append(("lin2d", "W", (len(L[1][0]), len(L[1][0][0])),
              fit_lin_2d(L[1][0])))
    g.append(("lin1d", "b", (len(L[1][1]),), fit_lin_1d(L[1][1])))
    g.append(("lin1d", "W", (1, len(L[2][0][0])), fit_lin_1d(L[2][0][0])))
    g.append(("const", "b", (1,), [_F(L[2][1][0])]))
    return g


def fit_bil_groups(net):
    L = net.layers
    g = []
    u, v = als_rank1([L[0][0]])
    u, v = gauge_rank1(u, v)
    g.append(("rank1", "W", (len(L[0][0]), len(L[0][0][0])),
              list(u) + list(v)))
    g.append(("free", "b", (len(L[0][1]),), [_F(x) for x in L[0][1]]))
    u, v = als_rank1([L[1][0]])
    u, v = gauge_rank1(u, v)
    g.append(("rank1", "W", (len(L[1][0]), len(L[1][0][0])),
              list(u) + list(v)))
    g.append(("free", "b", (len(L[1][1]),), [_F(x) for x in L[1][1]]))
    g.append(("free", "W", (1, len(L[2][0][0])),
              [_F(x) for x in L[2][0][0]]))
    g.append(("const", "b", (1,), [_F(L[2][1][0])]))
    return g


def fit_shared_groups(cell_nets):
    """Joint g-bil fit over the K=3 nets of a (task,arch) cell.
    2-D: joint ALS; 1-D: cell-mean vector (the joint-LS shared free
    vector); b3: cell mean. Same group structure as g-bil."""
    L0 = cell_nets[0].layers
    K = len(cell_nets)
    g = []
    u, v = als_rank1([n.layers[0][0] for n in cell_nets])
    u, v = gauge_rank1(u, v)
    g.append(("rank1", "W", (len(L0[0][0]), len(L0[0][0][0])),
              list(u) + list(v)))
    g.append(("free", "b", (len(L0[0][1]),),
              [sum((_F(n.layers[0][1][i]) for n in cell_nets), F(0)) / K
               for i in range(len(L0[0][1]))]))
    u, v = als_rank1([n.layers[1][0] for n in cell_nets])
    u, v = gauge_rank1(u, v)
    g.append(("rank1", "W", (len(L0[1][0]), len(L0[1][0][0])),
              list(u) + list(v)))
    g.append(("free", "b", (len(L0[1][1]),),
              [sum((_F(n.layers[1][1][i]) for n in cell_nets), F(0)) / K
               for i in range(len(L0[1][1]))]))
    g.append(("free", "W", (1, len(L0[2][0][0])),
              [sum((_F(n.layers[2][0][0][j]) for n in cell_nets), F(0)) / K
               for j in range(len(L0[2][0][0]))]))
    g.append(("const", "b", (1,),
              [sum((_F(n.layers[2][1][0]) for n in cell_nets), F(0)) / K]))
    return g


def build_g(groups):
    """Quantize raw params to the 1/256 grid (census tie rule) and build
    the predicted tensors as the EXACT function of the quantized params
    (rank-1 products rounded ONCE to the grid — declared). Returns
    (params_q flat list, tensors in group order)."""
    params_q = []
    tensors = []
    for kind, role, shape, raw in groups:
        pq = [q8(p) for p in raw]
        params_q.extend(pq)
        if kind == "lin2d":
            if role != "W":
                raise AssertionError("lin2d declared only for matrices")
            a, bta, c = pq
            r, cc = shape
            tensors.append([[a * i + bta * j + c for j in range(cc)]
                            for i in range(r)])
        elif kind == "lin1d":
            a, c = pq
            # role "b": shape (n,) is the vector length; role "W":
            # shape (1, n) — a single-row matrix (W3), length shape[1]
            n = shape[0] if role == "b" else shape[1]
            vec = [a * i + c for i in range(n)]
            tensors.append([vec] if role == "W" else vec)
        elif kind == "const":
            tensors.append([pq[0]])
        elif kind == "rank1":
            if role != "W":
                raise AssertionError("rank1 declared only for matrices")
            r, cc = shape
            u = pq[:r]
            v = pq[r:]
            tensors.append([[q8(u[i] * v[j]) for j in range(cc)]
                            for i in range(r)])
        elif kind == "free":
            tensors.append([list(pq)] if role == "W" else list(pq))
        else:
            raise AssertionError(f"unknown group kind {kind}")
    return params_q, tensors


def assemble(tensors):
    """Pack the 6 group tensors (W1,b1,W2,b2,W3,b3) into glayers."""
    if len(tensors) != 6:
        raise AssertionError(f"expected 6 tensors, got {len(tensors)}")
    return [(tensors[0], tensors[1]), (tensors[2], tensors[3]),
            (tensors[4], tensors[5])]


def fit_build(net, fitter):
    """Full fit path: fitter(net) -> groups -> quantize+build+assemble."""
    pq, tensors = build_g(fitter(net))
    return pq, assemble(tensors)


# ---- parameter field coding (self-cost; WP-T T3 idiom) --------------------

def pack_params(params_q):
    """5-bit width header + d two's-complement w-bit fields.
    Returns (packed_int, n_bits, w). Asserts w <= 32 (blocker otherwise)."""
    ks = []
    for p in params_q:
        t = p * 256
        assert t.denominator == 1, f"param off the 1/256 grid: {p}"
        ks.append(int(t))
    m = max((abs(k) for k in ks), default=0)
    w = m.bit_length() + 1
    if w > 32:
        raise AssertionError(f"parameter width {w} > 32 (format blown)")
    val = w
    for k in ks:
        val = (val << w) | (k & ((1 << w) - 1))
    return val, 5 + w * len(ks), w


def unpack_params(val, n_bits, d_expected):
    """Inverse of pack_params -> (w, signed ks)."""
    w = val >> (n_bits - 5)
    rem = val & ((1 << (n_bits - 5)) - 1)
    nb = n_bits - 5
    ks = []
    for _ in range(d_expected):
        nb -= w
        k = (rem >> nb) & ((1 << w) - 1)
        if k >= (1 << (w - 1)):
            k -= (1 << w)
        ks.append(k)
    assert nb == 0, "field length mismatch"
    return w, ks


def cg_bits_of(params_q):
    _, nbits, w = pack_params(params_q)
    return nbits, w


# ---- curves ---------------------------------------------------------------

def zero_layers(net):
    L = net.layers
    return [([[F(0) for _ in row] for row in W], [F(0) for _ in b])
            for (W, b) in L]


def residual_layers(net, glayers):
    res = []
    for (W, b), (gW, gb) in zip(net.layers, glayers):
        rW = [[_F(W[i][j]) - _F(gW[i][j])
               for j in range(len(W[i]))] for i in range(len(W))]
        rb = [_F(b[i]) - _F(gb[i]) for i in range(len(b))]
        res.append((rW, rb))
    return res


def add_layers(glayers, ql):
    out = []
    for (gW, gb), (qW, qb) in zip(glayers, ql):
        out.append(([[gW[i][j] + qW[i][j] for j in range(len(gW[i]))]
                     for i in range(len(gW))],
                    [gb[i] + qb[i] for i in range(len(gb))]))
    return out


def family_curve(net, glayers, params_q, sweep):
    """Per-b: residual entropy bytes, certified error (exact rational),
    byte totals. glayers == None means the null family (g == 0, C(G)=0)."""
    A = build_ipnet(net.sizes, net.layers)
    if glayers is None:
        glayers = zero_layers(net)
        params_q = []
    res = residual_layers(net, glayers)
    allres = [x for (W, b) in res for row in W for x in row] + \
             [x for (W, b) in res for x in b]
    rho = max((abs(x) for x in allres), default=F(0))
    cg, w = (0, 0) if not params_q else cg_bits_of(params_q)
    pbytes = ceil(cg / 8) if cg else 0
    curve = []
    for b in sweep:
        qres = quantize_layers(res, b)
        ent_bits, per_layer, raw_bits = entropy_accounting(qres, b)
        cand = add_layers(glayers, qres)
        B = build_ipnet(net.sizes, cand)
        err, arg = certified_error(A, B)
        assert isinstance(err, Fraction)
        ent_bytes = ceil(ent_bits / 8)
        curve.append({
            "b": b, "ent_bits": ent_bits,
            "ent_bytes": ent_bytes, "raw_bytes": ceil(raw_bits / 8),
            "param_bytes": pbytes, "total_bytes": pbytes + ent_bytes,
            "total_raw_bytes": pbytes + ceil(raw_bits / 8),
            "err": str(err), "err_f": float(err), "argmax": arg,
            "per_layer": [{"n": p["n"], "distinct": p["distinct"],
                           "bits": round(p["bits"], 6)}
                          for p in per_layer],
        })
    meta = {"d": len(params_q), "w": w, "cg_bits": cg,
            "param_bytes": pbytes, "rho": str(rho), "rho_f": float(rho)}
    return curve, meta


def bytes_star(curve, gate, key="total_bytes"):
    best = None
    for c in curve:
        if F(c["err"]) <= gate:
            if best is None or c[key] < best:
                best = c[key]
    return best


def share_bytes_star(curve, gate, cg_bits, K=3):
    """g-shared per-net amortized share (skeleton BAR-S):
    ceil((C(G)/K + ent_bits)/8), min over feasible b. C(G)/K is an exact
    rational; ent_bits a cost-model real (declared)."""
    best = None
    for c in curve:
        if F(c["err"]) <= gate:
            val = ceil((cg_bits / K + c["ent_bits"]) / 8)
            if best is None or val < best:
                best = val
    return best


# ---- exact functional constancy (vertex max-min over own arrangement) ----

def net_constancy(net):
    """f_W constant on the box iff max f - min f = 0 over the vertices of
    W's own arrangement cut by B (vertex sufficiency applied to f alone)."""
    ip = build_ipnet(net.sizes, net.layers)
    lines = sorted(set(ip["lines"]) | set(EDGES))
    vmax = vmin = None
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
            if abs(nx) > 2 * det or abs(ny) > 2 * det:
                continue
            f = F(eval_int(ip, nx, ny, det), det * ip["den_factor"])
            if vmax is None:
                vmax = vmin = f
            else:
                if f > vmax:
                    vmax = f
                if f < vmin:
                    vmin = f
    return (vmax == vmin), (None if vmax is None else str(vmax))


# ---- row zero (imported, frozen) ------------------------------------------

def load_row_zero():
    return json.load(open(os.path.join(
        ROOT, "audits", "wp-harness-protocol", "results-wph.json")))


# ---- smoke battery (skeleton §6; any FAIL -> no registered run) -----------

def smoke_battery():
    out = {}

    # R-fit-lin: frozen toy (exact fit, dyadic, residual 0)
    T = [[F(1, 2), F(1)], [F(3, 2), F(2)]]
    a, bta, c = fit_lin_2d(T)
    check((a, bta, c) == (F(1), F(1, 2), F(1, 2)),
          f"R-fit-lin: got {(a, bta, c)} != (1, 1/2, 1/2)")
    out["R_fit_lin"] = [str(x) for x in (a, bta, c)]
    pq, tensors = build_g([("lin2d", "W", (2, 2), [a, bta, c])])
    check(tensors[0] == [[F(1, 2), F(1)], [F(3, 2), F(2)]],
          "R-fit-lin: quantized build != toy")

    # R-fit-bil: frozen toy -> ALS exact fixpoint, gauge u'=(1/2,1),
    # v'=(1,2), all dyadic -> residual 0
    T = [[F(1, 2), F(1)], [F(1), F(2)]]
    u, v = als_rank1([T])
    u, v = gauge_rank1(u, v)
    check(u == [F(1, 2), F(1)] and v == [F(1), F(2)],
          f"R-fit-bil: got u={u} v={v}")
    pq, tensors = build_g([("rank1", "W", (2, 2), list(u) + list(v))])
    check(tensors[0] == [[F(1, 2), F(1)], [F(1), F(2)]],
          f"R-fit-bil: quantized build != toy (got {tensors[0]})")
    out["R_fit_bil"] = {"u": [str(x) for x in u], "v": [str(x) for x in v]}

    # R-fit-shared: two toy nets, identical 2-D tensors -> shared fit
    # residual 0 on both; 1-D cell mean frozen answers
    class _Toy:
        pass
    t1, t2 = _Toy(), _Toy()
    t1.layers = [([[F(1, 2), F(1)], [F(1), F(2)]], [F(1, 4), F(1, 2)]),
                 ([[F(0)]], [F(0)]),
                 ([[F(0)]], [F(0)])]
    t2.layers = [([[F(1, 2), F(1)], [F(1), F(2)]], [F(3, 4), F(1, 2)]),
                 ([[F(0)]], [F(0)]),
                 ([[F(0)]], [F(0)])]
    g = fit_shared_groups([t1, t2])
    check(g[1][3] == [F(1, 2), F(1, 2)],
          f"R-fit-shared: mean b1 {g[1][3]} != (1/2, 1/2)")
    params_q, tensors = build_g(g)
    glayers = assemble(tensors)
    r1 = residual_layers(t1, glayers)[0]
    r2 = residual_layers(t2, glayers)[0]
    check(r1[0] == [[F(0), F(0)], [F(0), F(0)]]
          and r2[0] == [[F(0), F(0)], [F(0), F(0)]],
          f"R-fit-shared: 2-D residuals {r1[0]} {r2[0]} != 0")
    check(r1[1] == [F(-1, 4), F(0)] and r2[1] == [F(1, 4), F(0)],
          f"R-fit-shared: bias residuals {r1[1]} {r2[1]}")
    out["R_fit_shared"] = "ok"

    # corpus (rebuilt per the frozen census.py; P1-P4 inside)
    frozen, trained, random = rebuild_corpus()
    before = WPH.N_CHECKS[0]
    WPH.loader_controls(frozen, trained, random)
    N_CHECKS[0] += WPH.N_CHECKS[0] - before
    check(not WPH.FAILS,
          f"loader controls P1-P4 failed: {WPH.FAILS[:3]}")
    out["loader_checks"] = WPH.N_CHECKS[0] - before

    # R-float: float into the fit path, float into a value path
    try:
        fit_lin_2d([[0.5, 1], [1.5, 2]])
        check(False, "R-float: float tensor into fit did not raise")
    except TypeError:
        check(True, "")
    try:
        build_ipnet([2, 1, 1, 1], [([[0.5, F(0)]], [F(0)]),
                                    ([[F(1)]], [F(0)]),
                                    ([[F(1)]], [F(0)])])
        check(False, "R-float: float weight into ipnet did not raise")
    except TypeError:
        check(True, "")
    out["R_float"] = "raised"

    # R-Tnull: null family must reproduce row zero EXACTLY (all 45 nets,
    # every swept b: ent_bytes, err string, raw_bytes)
    wph = load_row_zero()
    nchecked = 0
    for pop, nets in (("trained", trained), ("random", random)):
        for tag, rec in nets.items():
            curve, meta = family_curve(rec["net"], None, [], SWEEP_NULL)
            row = wph[pop][tag]["curve"]
            for c in curve:
                rc = row[c["b"]]
                ok = (c["ent_bytes"] == rc["ent_bytes"]
                      and c["err"] == rc["err"]
                      and c["raw_bytes"] == rc["raw_bytes"])
                check(ok, f"R-Tnull {tag} b={c['b']}: "
                          f"{c['ent_bytes']}/{c['err']}/{c['raw_bytes']}"
                          f" != row zero "
                          f"{rc['ent_bytes']}/{rc['err']}/{rc['raw_bytes']}")
                nchecked += 1
            check(meta["d"] == 0 and meta["cg_bits"] == 0,
                  f"R-Tnull {tag}: null family has params")
    out["R_tnull_points"] = nchecked

    # R-E0': identity-budget epsilon EXACTLY 0 (real scans) on declared
    # nets for null/lin/bil (full 36-net check in the registered run);
    # declared: xor4-a2-s0, bump-a1-s2 (both verified functionally
    # constant — the check is trivial but free), and xor4-a2-s1
    # (verified NONconstant — the check is meaningful there); plus
    # instrument self-error on a declared net (dated skeleton correction)
    for tag in ("xor4-a2-s0", "bump-a1-s2", "xor4-a2-s1"):
        net = trained[tag]["net"]
        for fam, fitter in (("lin", fit_lin_groups),
                            ("bil", fit_bil_groups)):
            pq, gl = fit_build(net, fitter)
            curve, _ = family_curve(net, gl, pq, [8])
            check(F(curve[0]["err"]) == 0,
                  f"R-E0' {tag} {fam}: identity err {curve[0]['err']}")
        curve, _ = family_curve(net, None, [], [8])
        check(F(curve[0]["err"]) == 0, f"R-E0' {tag} null identity")
    A = build_ipnet(trained[CORRUPT_NET]["net"].sizes,
                    trained[CORRUPT_NET]["net"].layers)
    e, _ = certified_error(A, A)
    check(e == 0, f"R-E0' self-error {e} != 0")
    out["R_e0"] = "ok"

    # R-corrupt-fit: perturb the quantized gamma of the b3 output-bias
    # group by +1/256 POST-fit (the conveyed parameter and its prediction,
    # after quantization) on the declared net (functionally live on every
    # net — dated skeleton correction; the original W1-alpha target was
    # proven functionally invisible there: xor4-a2-s0 is constant).
    # Residual stream AND certified-error curve must move. MUST fire.
    net = trained[CORRUPT_NET]["net"]
    pq_h, gl_h = fit_build(net, fit_lin_groups)
    pq_c = list(pq_h)
    pq_c[-1] = pq_c[-1] + F(1, 256)      # const group is last in flat order
    gl_c = [(list(W), list(b)) for (W, b) in gl_h]
    gl_c[2] = (gl_c[2][0], [gl_c[2][1][0] + F(1, 256)])
    r_h = residual_layers(net, gl_h)
    r_c = residual_layers(net, gl_c)
    symdiff = any(x != y
                  for (Wh, bh), (Wc, bc) in zip(r_h, r_c)
                  for rh, rc in zip(Wh, Wc) for x, y in zip(rh, rc)) or \
        any(x != y for (Wh, bh), (Wc, bc) in zip(r_h, r_c)
            for x, y in zip(bh, bc))
    check(symdiff, "R-corrupt: residual stream unchanged")
    ch, _ = family_curve(net, gl_h, pq_h, SWEEP_T)
    cc, _ = family_curve(net, gl_c, pq_c, SWEEP_T)
    nerrdiff = sum(1 for x, y in zip(ch, cc) if x["err"] != y["err"])
    check(nerrdiff >= 1, "R-corrupt: certified-error curve unchanged")
    out["R_corrupt"] = {"stream_changed": bool(symdiff),
                        "err_curve_diff_points": nerrdiff}

    # R-rt: bit-level parameter round-trip + exact weight reconstruction
    net = trained[CORRUPT_NET]["net"]
    for fam, fitter in (("lin", fit_lin_groups), ("bil", fit_bil_groups)):
        pq, gl = fit_build(net, fitter)
        val, nbits, w = pack_params(pq)
        w2, ks = unpack_params(val, nbits, len(pq))
        check(w == w2 and all(F(k, 256) == p for k, p in zip(ks, pq)),
              f"R-rt {fam}: param field round-trip failed")
        check(nbits == 5 + len(pq) * w, f"R-rt {fam}: C(G) bits mismatch")
        rec_layers = add_layers(gl, residual_layers(net, gl))
        ok = all(rec_layers[l][0][i][j] == net.layers[l][0][i][j]
                 for l in range(3)
                 for i in range(len(net.layers[l][0]))
                 for j in range(len(net.layers[l][0][i]))) and \
             all(rec_layers[l][1][i] == net.layers[l][1][i]
                 for l in range(3)
                 for i in range(len(net.layers[l][1])))
        check(ok, f"R-rt {fam}: weight reconstruction != original")
    out["R_rt"] = "ok"
    return out


# ---- registered run --------------------------------------------------------

def compute_production():
    surprises = []

    def sur(msg):
        surprises.append(msg)
        print(f"  SURPRISE  {msg}")

    frozen, trained, random = rebuild_corpus()
    before = WPH.N_CHECKS[0]
    WPH.loader_controls(frozen, trained, random)
    N_CHECKS[0] += WPH.N_CHECKS[0] - before
    check(not WPH.FAILS,
          f"P1-P4 loader controls failed: {WPH.FAILS[:3]}")

    wph = load_row_zero()
    rec = {"trained": {}, "random": {}, "shared_cells": {}, "bars": {},
           "surprises": []}

    # exact constancy classification (C-const)
    const_info = {}
    for tag, r in trained.items():
        const, cval = net_constancy(r["net"])
        const_info[tag] = (const, cval)
    nconst = sum(1 for c, _ in const_info.values() if c)
    per_task = {}
    for tag, (c, _) in const_info.items():
        task = tag.split("-")[0]
        per_task[task] = per_task.get(task, 0) + (1 if c else 0)
    c_match = (nconst == 15 and per_task == EXPECTED_CONST)
    if not c_match:
        sur(f"C-const MISMATCH: exact constant count {nconst} per-task "
            f"{per_task} vs WP-H 15 {EXPECTED_CONST}; the EXACT "
            f"classification governs the bars (skeleton §4)")
    rec["constancy"] = {"n_constant": nconst, "per_task": per_task,
                        "wp_h_expected": EXPECTED_CONST,
                        "match": c_match,
                        "constants": {t: v for t, (c, v) in
                                      const_info.items() if c}}

    def rowzero(tag, pop="trained"):
        r = wph[pop][tag]
        return {"star_1_16": r["bytes_star_1_16"],
                "star_1_256": r["bytes_star_1_256"],
                "ent_bytes_b8": r["ent_bytes_b8"]}

    # ---- families per trained net
    for tag, r in trained.items():
        net = r["net"]
        entry = {"sizes": r["sizes"], "constant": const_info[tag][0],
                 "cval": const_info[tag][1], "rowzero": rowzero(tag)}
        curve, meta = family_curve(net, None, [], SWEEP_NULL)
        rz = rowzero(tag)
        check(bytes_star(curve, GATE16) == rz["star_1_16"] and
              bytes_star(curve, GATE256) == rz["star_1_256"],
              f"T-null {tag}: bytes* != row zero")
        entry["null"] = {"curve": curve, **meta,
                         "star_1_16": bytes_star(curve, GATE16),
                         "star_1_256": bytes_star(curve, GATE256)}
        for fam, fitter in (("lin", fit_lin_groups),
                            ("bil", fit_bil_groups)):
            pq, gl = fit_build(net, fitter)
            curve, meta = family_curve(net, gl, pq, SWEEP_T)
            check(F(curve[8]["err"]) == 0,
                  f"E0' {tag} {fam}: identity err {curve[8]['err']}")
            entry[fam] = {"curve": curve, **meta,
                          "star_1_16": bytes_star(curve, GATE16),
                          "star_1_256": bytes_star(curve, GATE256)}
        rec["trained"][tag] = entry

    # ---- g-shared per (task,arch) cell
    cells = {}
    for tag in trained:
        task, arch, seed = tag.split("-")
        cells.setdefault((task, arch), {})[seed] = tag
    for (task, arch), seeds in sorted(cells.items()):
        nets = [trained[seeds[s]]["net"] for s in ("s0", "s1", "s2")]
        groups = fit_shared_groups(nets)
        pq, tensors = build_g(groups)
        gl = assemble(tensors)
        cg, w = cg_bits_of(pq)
        cellrec = {"d": len(pq), "w": w, "cg_bits": cg,
                   "members": [seeds["s0"], seeds["s1"], seeds["s2"]],
                   "per_net": {}}
        curves = {}
        for s in ("s0", "s1", "s2"):
            tags = seeds[s]
            curve, meta = family_curve(nets[["s0", "s1", "s2"].index(s)],
                                      gl, pq, SWEEP_T)
            check(F(curve[8]["err"]) == 0,
                  f"E0' {tags} shared: identity err {curve[8]['err']}")
            curves[tags] = curve
            share16 = share_bytes_star(curve, GATE16, cg)
            share256 = share_bytes_star(curve, GATE256, cg)
            cellrec["per_net"][tags] = {
                "star_1_16_share": share16,
                "star_1_256_share": share256,
                "rho_f": meta["rho_f"]}
            rec["trained"][tags]["shared"] = {
                "star_1_16_share": share16,
                "star_1_256_share": share256}
        # cell-level totals (context): feasible iff all 3 eps <= gate
        for gate, key in ((GATE16, "cell_total_1_16"),
                          (GATE256, "cell_total_1_256")):
            best = None
            for b in SWEEP_T:
                if all(F(curves[t][b]["err"]) <= gate for t in curves):
                    tot = ceil(cg / 8) + sum(curves[t][b]["ent_bytes"]
                                             for t in curves)
                    if best is None or tot < best:
                        best = tot
            rzkey = "star_1_16" if gate == GATE16 else "star_1_256"
            rz_tot = sum(rec["trained"][t]["rowzero"][rzkey]
                         for t in curves)
            cellrec[key] = {"pred": best, "rowzero_sum": rz_tot}
        rec["shared_cells"][f"{task}-{arch}"] = cellrec

    # ---- random controls (context): null + lin + bil
    for tag, r in random.items():
        net = r["net"]
        entry = {"sizes": r["sizes"], "rowzero": rowzero(tag, "random")}
        curve, meta = family_curve(net, None, [], SWEEP_NULL)
        check(bytes_star(curve, GATE16) ==
              wph["random"][tag]["bytes_star_1_16"] and
              bytes_star(curve, GATE256) ==
              wph["random"][tag]["bytes_star_1_256"],
              f"T-null random {tag}: bytes* != row zero")
        entry["null"] = {"curve": curve, **meta,
                         "star_1_16": bytes_star(curve, GATE16),
                         "star_1_256": bytes_star(curve, GATE256)}
        for fam, fitter in (("lin", fit_lin_groups), ("bil", fit_bil_groups)):
            pq, gl = fit_build(net, fitter)
            curve, meta = family_curve(net, gl, pq, SWEEP_R)
            entry[fam] = {"curve": curve, **meta,
                          "star_1_16": bytes_star(curve, GATE16)}
        rec["random"][tag] = entry

    # ---- bars (frozen skeleton §5)
    NC = [t for t, e in rec["trained"].items() if not e["constant"]]
    thr = -(-len(NC) // 2)          # ceil(n/2): 11 for n=21
    bars = {"n_nonconstant": len(NC), "threshold": thr, "per_family": {}}
    for fam in ("lin", "bil"):
        hits, wins, ratios, structural, hits256 = 0, 0, [], 0, 0
        for t in NC:
            e = rec["trained"][t]
            p16, rz16 = e[fam]["star_1_16"], e["rowzero"]["star_1_16"]
            if p16 is None or rz16 is None:
                continue
            if p16 * 4 <= 3 * rz16:
                hits += 1
            if p16 < rz16:
                wins += 1
            ratios.append(p16 / rz16)
            if e[fam]["param_bytes"] >= rz16:
                structural += 1
            p256, rz256 = e[fam]["star_1_256"], e["rowzero"]["star_1_256"]
            if p256 is not None and rz256 is not None \
                    and p256 * 4 <= 3 * rz256:
                hits256 += 1
        bars["per_family"][fam] = {
            "hits25_1_16": hits, "wins_strict_1_16": wins,
            "median_ratio_1_16": (statistics.median(ratios)
                                  if ratios else None),
            "structural_dead_param_bytes_ge_rowzero": structural,
            "hits25_1_256": hits256,
            "BAR1": "REGISTERS" if hits >= thr else "DOES NOT REGISTER",
            "BAR2": "REGISTERS" if wins >= 1 else "DOES NOT REGISTER"}
        if bars["per_family"][fam]["BAR1"] == "REGISTERS":
            sur(f"BAR-1 registers for {fam} — contradicts the "
                f"self-prediction (skeleton §7); report, never smooth")
    # BAR-S on per-net amortized shares (K = 3)
    hits, wins, ratios = 0, 0, []
    for t in NC:
        e = rec["trained"][t]
        s16, rz16 = e["shared"]["star_1_16_share"], e["rowzero"]["star_1_16"]
        if s16 is None or rz16 is None:
            continue
        if s16 * 4 <= 3 * rz16:
            hits += 1
        if s16 < rz16:
            wins += 1
        ratios.append(s16 / rz16)
    bars["per_family"]["shared"] = {
        "hits25_1_16": hits, "wins_strict_1_16": wins,
        "median_ratio_1_16": (statistics.median(ratios)
                              if ratios else None),
        "BAR_S": "REGISTERS" if hits >= thr else "DOES NOT REGISTER"}
    if bars["per_family"]["shared"]["BAR_S"] == "REGISTERS":
        sur("BAR-S registers for g-shared — contradicts the "
            "self-prediction (skeleton §7); report, never smooth")
    # any strict win anywhere (incl. constant nets) is recorded as data
    for t, e in rec["trained"].items():
        for fam in ("lin", "bil"):
            p, rz = e[fam]["star_1_16"], e["rowzero"]["star_1_16"]
            if p is not None and rz is not None and p < rz:
                sur(f"net {t}: {fam} strictly beats row zero at 1/16 "
                    f"({p} < {rz} bytes) — constant={e['constant']}")
        s = e.get("shared", {}).get("star_1_16_share")
        if s is not None and e["rowzero"]["star_1_16"] is not None \
                and s < e["rowzero"]["star_1_16"]:
            sur(f"net {t}: shared share beats row zero at 1/16 "
                f"({s} < {e['rowzero']['star_1_16']} bytes) — "
                f"constant={e['constant']}")
    # residual-symbol collapse vs row zero at identity (context)
    collapse = {}
    for fam in ("lin", "bil"):
        dd = []
        for t in NC:
            e = rec["trained"][t]
            pf = sum(p["distinct"]
                     for p in e[fam]["curve"][8]["per_layer"])
            pz = sum(p["distinct"]
                     for p in e["null"]["curve"][8]["per_layer"])
            dd.append(pf - pz)
        collapse[fam] = {"median_distinct_delta_vs_rowzero":
                         statistics.median(dd)}
    bars["residual_symbol_collapse"] = collapse
    # cell-total context
    cell_hits = sum(1 for c in rec["shared_cells"].values()
                    if c["cell_total_1_16"]["pred"] is not None
                    and c["cell_total_1_16"]["pred"] * 4
                    <= 3 * c["cell_total_1_16"]["rowzero_sum"])
    bars["cell_totals_1_16_hits25"] = cell_hits
    bars["n_cells"] = len(rec["shared_cells"])
    rec["bars"] = bars
    rec["surprises"] = surprises
    return rec


def writer(rec, meta):
    """Serialize with type asserts (K3-style): every err string parses as
    an exact Fraction and round-trips; ent_bits stay full-precision floats
    (byte math must never use the display rounding)."""
    for pop in ("trained", "random"):
        for tag, e in rec[pop].items():
            for fam in ("null", "lin", "bil"):
                for c in e[fam]["curve"]:
                    x = F(c["err"])
                    assert isinstance(x, Fraction)
                    assert c["err"] == str(x)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-P2 executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")

    print("SMOKE BATTERY")
    s = smoke_battery()
    print(json.dumps(s, sort_keys=True))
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
    check(ser1 == ser2, "P7: registered run not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {"start_date": date0, "end_date": date1,
            "wall_sec": round(time.time() - t0, 1),
            "checks": N_CHECKS[0], "fails": len(FAILS),
            "skeleton_commits": ["efb57be", "8fafa99"],
            "box": "[-2,2]^2", "gates": ["1/16", "1/256"],
            "sweep_trained": SWEEP_T, "sweep_random": SWEEP_R,
            "sweep_null": SWEEP_NULL}
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-wpp2.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    print(f"population: {b['n_nonconstant']} nonconstant "
          f"(threshold {b['threshold']})")
    for fam in ("lin", "bil", "shared"):
        fb = b["per_family"][fam]
        key = "BAR_S" if fam == "shared" else "BAR1"
        extra = "" if fam == "shared" else f" {fb['BAR2']}"
        print(f"{fam}: hits25={fb['hits25_1_16']} "
              f"wins={fb['wins_strict_1_16']} "
              f"median_ratio={fb['median_ratio_1_16']} "
              f"structural={fb.get('structural_dead_param_bytes_ge_rowzero')} "
              f"-> {fb[key]}{extra}")
    print(f"cell totals: {b['cell_totals_1_16_hits25']}/{b['n_cells']} "
          f"cells >=25% under row-zero sums")
    print(f"surprises: {len(rec1['surprises'])}")
    for smsg in rec1["surprises"][:10]:
        print(f"  {smsg}")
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
