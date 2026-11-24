#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-PW1 weight-curve lane (frozen prereg:
audits/wp-pw1-weight-curve/skeleton.md + the three dated pre-run
amendments in its §5, BEFORE this run). The loader, the
overlay-vertex certified-error instrument, the q_b quantization
rule, and the per-layer entropy accounting are COPIED VERBATIM
from the frozen WP-H executor (commit 176bef9). New machinery:
slicing (arm S scalars / arm C per-layer columns), orderers
(all-starts greedy NN; exact brute force n<=6; exact Held-Karp
n<=14 (smoke-checked vs brute); EXACT sorted route for scalars
with the range bound asserted; 2-opt fallback), exact-rational
LSQ g-families (G0-G3 polynomials, K2/K3 fixed-knot piecewise
linear, T3 rationalized-tanh basis), curve-arm quantization and
reconstruction (transmitted = permutation + quantized
coefficients + quantized residuals; decoder-side recomputation
only), byte accounting (perm log2(n!) + coefficient entropy +
residual entropy + bias entropy for arm C), bars B1-B4, controls
T0/RED/determinism. ONE process; the registered run proceeds only
if the smoke battery passes. All reconstruction/certification
value paths are exact integer/Fraction; a float in a value path
raises (declared guard; the ONLY float-bearing declared exception
is the T3 basis construction, rationalized before any value path,
per skeleton amendment 1). Exit 0 pass, 1 registered FAIL,
2 crash (preserved)."""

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
from math import gcd, lgamma, log2

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction
SWEEP = list(range(0, 11))            # b = 0..10 (frozen)
GATES = [F(1, 16), F(1, 256)]         # 1/16 bar gate + context gate
BOX = 2                               # B = [-2,2]^2 (frozen, binding)
EDGES = [(1, 0, 2), (1, 0, -2), (0, 1, 2), (0, 1, -2)]
TANH_GRID = 1 << 16                   # skeleton amendment 1
TWO_OPT_CAP = 10000                   # declared iteration cap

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


# ---- integer-projected nets + line sets (COPIED VERBATIM from WP-H) -----

def build_ipnet(sizes, frac_layers):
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


# ---- certified-error instrument (COPIED VERBATIM from WP-H) -------------

def certified_error(A, B, lines_override=None, corrupt_B_b3=False):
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


# ---- quantization + entropy accounting (COPIED VERBATIM from WP-H) ------

def q_b(v, b):
    """floor(2^b * v + 1/2)/2^b, ties toward +inf (census rat idiom)."""
    x = _F(v) * (1 << b) + F(1, 2)
    k = x // 1
    assert k.denominator == 1
    return F(int(k), 1 << b)


def quantize_layers(frac_layers, b):
    return [([[q_b(x, b) for x in row] for row in W],
             [q_b(x, b) for x in bias]) for (W, bias) in frac_layers]


def entropy_bits_of(symbols):
    """Empirical entropy (ideal arithmetic coding) of a symbol list;
    float64 log2, cost-model real, declared."""
    n = len(symbols)
    cnt = {}
    for s in symbols:
        cnt[s] = cnt.get(s, 0) + 1
    bits = 0.0
    for c in cnt.values():
        bits += c * log2(n / c)
    return bits, len(cnt)


def entropy_accounting(quant_layers, b):
    """Per-layer empirical entropy (WP-H verbatim)."""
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
        bits, _ = entropy_bits_of(syms)
        ent_bits += bits
        per_layer.append({"n": n, "bits": round(bits, 6)})
    raw_bits = b * n_params
    return ent_bits, per_layer, raw_bits


def net_params(sizes):
    h1, h2 = sizes[1], sizes[2]
    return 3 * h1 + h1 * h2 + 2 * h2 + 1


def grid_point_num(a):
    t = a * 63
    assert t.denominator == 1
    return int(t)


# ---- NEW: slicing (skeleton §1) ------------------------------------------

def scalar_slices(net):
    """Arm S: every weight and bias as an exact-rational scalar, in
    canonical address order (deterministic)."""
    out = []
    for l, (W, b) in enumerate(net.layers):
        for i, row in enumerate(W):
            for j, x in enumerate(row):
                out.append(_F(x))
        for j, x in enumerate(b):
            out.append(_F(x))
    return out


def column_slices(net):
    """Arm C: per layer, the columns of W_l as points (tuples of exact
    rationals); biases are NOT slices (they ride the baseline
    accounting, charged separately)."""
    per_layer = []
    for l, (W, b) in enumerate(net.layers):
        h_out = len(W)
        h_in = len(W[0]) if h_out else 0
        cols = [tuple(_F(W[i][j]) for i in range(h_out))
                for j in range(h_in)]
        per_layer.append(cols)
    return per_layer


# ---- NEW: orderers (skeleton §1.2 + amendments 2/3) -----------------------

def d1(p, q):
    """Declared slice distance: L1 (amendment 3); exact rational."""
    if isinstance(p, tuple):
        s = F(0)
        for a, b in zip(p, q):
            s += abs(a - b)
        return s
    return abs(p - q)


def path_length(points, perm):
    tot = F(0)
    for i in range(len(perm) - 1):
        tot += d1(points[perm[i]], points[perm[i + 1]])
    return tot


def greedy_path(points):
    """All-starts greedy NN; deterministic tie rule: strictly-better
    path length only, starts scanned in index order."""
    n = len(points)
    best_perm, best_L = None, None
    for s in range(n):
        perm = [s]
        seen = {s}
        cur = s
        while len(perm) < n:
            best_j, best_d = None, None
            for j in range(n):
                if j in seen:
                    continue
                dd = d1(points[cur], points[j])
                if best_d is None or dd < best_d:
                    best_d, best_j = dd, j
            perm.append(best_j)
            seen.add(best_j)
            cur = best_j
        L = path_length(points, perm)
        if best_L is None or L < best_L:
            best_perm, best_L = perm, L
    return best_perm, best_L


def brute_path(points):
    """Exact by full enumeration (n <= 6); deterministic lexicographic
    tie (first optimal permutation in enumeration order)."""
    from itertools import permutations as _perms
    n = len(points)
    best_perm, best_L = None, None
    for perm in _perms(range(n)):
        L = path_length(points, perm)
        if best_L is None or L < best_L:
            best_perm, best_L = list(perm), L
    return best_perm, best_L


def held_karp_path(points):
    """Exact shortest Hamiltonian PATH (open, both endpoints free) by
    subset DP, n <= 14. Deterministic: iterate j ascending, keep
    strictly better; reconstruction walks the argmin table."""
    n = len(points)
    if n == 1:
        return [0], F(0)
    # dp[(mask, j)] = min cost of a path visiting mask, ending at j
    INF = None
    dp = {}
    parent = {}
    for j in range(n):
        dp[(1 << j, j)] = F(0)
    for mask in range(1 << n):
        for j in range(n):
            if not (mask >> j) & 1:
                continue
            cur = dp.get((mask, j))
            if cur is None:
                continue
            for k in range(n):
                if (mask >> k) & 1:
                    continue
                nm = mask | (1 << k)
                cand = cur + d1(points[j], points[k])
                prev = dp.get((nm, k))
                if prev is None or cand < prev:
                    dp[(nm, k)] = cand
                    parent[(nm, k)] = j
    full = (1 << n) - 1
    best_cost, best_end = None, None
    for j in range(n):
        c = dp.get((full, j))
        if c is None:
            continue
        if best_cost is None or c < best_cost:
            best_cost, best_end = c, j
    # reconstruct
    perm = [best_end]
    mask, j = full, best_end
    while mask != (1 << j):
        pj = parent[(mask, j)]
        nm = mask & ~(1 << j)
        perm.append(pj)
        mask, j = nm, pj
    perm.reverse()
    return perm, best_cost


def two_opt_path(points, seed_perm):
    """First-improvement 2-opt from seed_perm; deterministic ascending
    (i, j) scan; capped iterations (declared)."""
    perm = list(seed_perm)
    n = len(points)
    for _ in range(TWO_OPT_CAP):
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                cand = perm[:i] + perm[i:j + 1][::-1] + perm[j + 1:]
                if path_length(points, cand) < path_length(points, perm):
                    perm = cand
                    improved = True
                    break
            if improved:
                break
        if not improved:
            break
    return perm, path_length(points, perm)


def sorted_scalar_path(points):
    """EXACT optimized orderer for scalar slices under L1 (amendment 2):
    the sorted order; optimality by the range bound (any path visits
    both extremes so L >= max - min; monotone achieves it)."""
    order = sorted(range(len(points)), key=lambda i: (points[i], i))
    perm = list(order)
    L = path_length(points, perm)
    hi = max(points)
    lo = min(points)
    assert L == hi - lo, "sorted-path range bound violated"
    return perm, L


def optimized_path(points):
    """The optimized orderer, exact where provable (amendment 2)."""
    n = len(points)
    if n <= 1:
        return list(range(n)), F(0)
    if n <= 6:
        return brute_path(points)
    if all(not isinstance(p, tuple) for p in points):
        return sorted_scalar_path(points)
    if n <= 14:
        return held_karp_path(points)
    gp, _ = greedy_path(points)
    return two_opt_path(points, gp)


def perm_bytes(n):
    """Transmitted order cost: ceil(log2(n!)/8) bytes (lgamma +
    ln(2), cost-model real, declared). DATED FIX (amendment 4,
    post-run-1): the first implementation divided lgamma(n+1) by
    log2(2) = 1.0 instead of ln 2 — natural-log bits, ~30% under.
    Smoke hand-cases: perm_bytes(2)=1, perm_bytes(19)=8,
    perm_bytes(25)=11."""
    if n <= 1:
        return 0.0
    return math.ceil(lgamma(n + 1) / math.log(2) / 8.0)


# ---- NEW: exact LSQ g-families (skeleton §1.3 + amendment 1) -------------

def solve_exact(M, v):
    """Pivoted Gaussian elimination over Fractions; returns x with
    Mx = v, or None if singular (family degenerates; declared skip)."""
    k = len(M)
    A = [row[:] + [v[i]] for i, row in enumerate(M)]
    for col in range(k):
        piv = None
        for r in range(col, k):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        for c in range(col, k + 1):
            A[col][c] = A[col][c] / pv
        for r in range(k):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                for c in range(col, k + 1):
                    A[r][c] = A[r][c] - fac * A[col][c]
    return [A[i][k] for i in range(k)]


def basis_matrix(family, ts):
    """Exact-rational design matrix rows for the family at times ts."""
    rows = []
    if family == "G0":
        rows = [[F(1)] for t in ts]
    elif family == "G1":
        rows = [[F(1), t] for t in ts]
    elif family == "G2":
        rows = [[F(1), t, t * t] for t in ts]
    elif family == "G3":
        rows = [[F(1), t, t * t, t * t * t] for t in ts]
    elif family == "K2":
        # piecewise-linear, interior knots t = 1/3, 1/2
        rows = [[F(1), t,
                 t - F(1, 3) if t > F(1, 3) else F(0),
                 t - F(1, 2) if t > F(1, 2) else F(0)] for t in ts]
    elif family == "K3":
        rows = [[F(1), t,
                 t - F(1, 4) if t > F(1, 4) else F(0),
                 t - F(1, 2) if t > F(1, 2) else F(0),
                 t - F(3, 4) if t > F(3, 4) else F(0)] for t in ts]
    elif family == "T3":
        # code-resident rationalized tanh features (amendment 1)
        out = []
        for t in ts:
            tf = float(t)
            f1 = F(round(math.tanh(9.0 * tf - 4.5) * TANH_GRID),
                   TANH_GRID)
            f2 = F(round(math.tanh(4.0 * tf - 2.0) * TANH_GRID),
                   TANH_GRID)
            f3 = F(round(math.tanh(2.0 * tf - 1.0) * TANH_GRID),
                   TANH_GRID)
            out.append([F(1), f1, f2, f3])
        rows = out
    else:
        raise ValueError(f"unknown family {family}")
    return rows


FAMILIES = ["G0", "G1", "G2", "G3", "K2", "K3", "T3"]


def fit_family(points_in_order, family):
    """LSQ-fit the family to the ordered sequence. points are scalars
    (arm S) or tuples (arm C: fitted per dimension). Returns the list
    of coefficient VECTORS (one per slice-dimension) or None."""
    n = len(points_in_order)
    ts = [F(i, n - 1) if n > 1 else F(0) for i in range(n)]
    Bm = basis_matrix(family, ts)
    k = len(Bm[0])
    if n < k:
        return None                      # rank-deficient by row count
    is_tuple = isinstance(points_in_order[0], tuple)
    dims = len(points_in_order[0]) if is_tuple else 1
    # normal equations
    AtA = [[sum(Bm[r][i] * Bm[r][j] for r in range(n))
            for j in range(k)] for i in range(k)]
    coefs = []
    for d in range(dims):
        ys = [p[d] for p in points_in_order] if is_tuple \
            else list(points_in_order)
        Aty = [sum(Bm[r][i] * ys[r] for r in range(n))
               for i in range(k)]
        sol = solve_exact(AtA, Aty)
        if sol is None:
            return None
        coefs.append(sol)
    if not is_tuple:
        return coefs[0]               # single coefficient vector
    return coefs


def eval_fit(coefs, family, t):
    row = basis_matrix(family, [t])[0]
    if isinstance(coefs[0], list):
        return tuple(sum(c * b for c, b in zip(cv, row))
                     for cv in coefs)
    return sum(c * b for c, b in zip(coefs, row))


# ---- NEW: the curve-arm pipeline (skeleton §1.4 + §1.5) ------------------

def arm_S_candidate(net, slices, perm, family, b):
    """Reconstruct + account one arm-S candidate. Returns
    (bytes dict, err-certifying candidate layers) or None if the
    family degenerates. bytes = perm + coef entropy + resid entropy."""
    n = len(slices)
    ordered = [slices[p] for p in perm]
    coefs = fit_family(ordered, family)
    if coefs is None:
        return None
    k = len(coefs)
    # transmitted coefficients, quantized on the b-grid
    coef_q = [q_b(c, b) for c in coefs]
    ts = [F(i, n - 1) for i in range(n)]
    fitted_q = [eval_fit(coef_q, family, t) for t in ts]
    # residuals per ORIGINAL address (decoder knows addresses)
    inv = [0] * n
    for pos, p in enumerate(perm):
        inv[p] = pos
    resid = [slices[j] - fitted_q[inv[j]] for j in range(n)]
    resid_q = [q_b(r, b) for r in resid]
    # reconstruction
    rec = [fitted_q[inv[j]] + resid_q[j] for j in range(n)]
    # candidate net layers from rec in canonical address order
    layers = []
    idx = 0
    for (W, bias) in net.layers:
        nW = [[rec[idx + i * len(row) + j] for j in range(len(row))]
              for i, row in enumerate(W)]
        idx += sum(len(row) for row in W)
        nb = [rec[idx + j] for j in range(len(bias))]
        idx += len(bias)
        layers.append((nW, nb))
    assert idx == n
    # bytes
    coef_syms = [int(c * (1 << b)) for c in coef_q]
    cb, _ = entropy_bits_of(coef_syms)
    rb, _ = entropy_bits_of([int(r * (1 << b)) for r in resid_q])
    pb = perm_bytes(n)
    return {
        "layers": layers,
        "perm_bytes": pb,
        "coef_bits": cb,
        "resid_bits": rb,
        "resid_syms": [int(r * (1 << b)) for r in resid_q],
        "bytes": math.ceil((pb * 8 + cb + rb) / 8.0),
        "bytes_noperm": math.ceil((cb + rb) / 8.0),
    }


def arm_C_candidate(net, per_layer_cols, perms, family, b):
    """Reconstruct + account one arm-C candidate (one family for all
    layers; per-layer curves; biases ride the baseline accounting)."""
    fits = []
    coef_syms_all = []
    resid_syms_all = []
    pb = 0.0
    for l, (W, bias) in enumerate(net.layers):
        cols = per_layer_cols[l]
        perm = perms[l]
        n_l = len(cols)
        ordered = [cols[p] for p in perm]
        coefs = fit_family(ordered, family)
        if coefs is None:
            return None
        dims = len(ordered[0]) if isinstance(ordered[0], tuple) else 1
        coef_q = []
        for cv in coefs:
            coef_q.append([q_b(c, b) for c in cv])
        ts = [F(i, n_l - 1) if n_l > 1 else F(0) for i in range(n_l)]
        fitted_q = [eval_fit(coef_q, family, t) for t in ts]
        inv = [0] * n_l
        for pos, p in enumerate(perm):
            inv[p] = pos
        resid = [tuple(cols[j][d] - fitted_q[inv[j]][d]
                       for d in range(dims)) for j in range(n_l)]
        resid_q = [tuple(q_b(rv, b) for rv in r) for r in resid]
        rec_cols = [tuple(fitted_q[inv[j]][d] + resid_q[j][d]
                          for d in range(dims)) for j in range(n_l)]
        fits.append({"rec_cols": rec_cols, "n_l": n_l,
                     "coef_q": coef_q})
        for cv in coef_q:
            coef_syms_all.extend(int(c * (1 << b)) for c in cv)
        for r in resid_q:
            resid_syms_all.extend(int(rv * (1 << b)) for rv in r)
        pb += perm_bytes(n_l)
    # rebuild layers: rec_cols[j] = column j of W_l
    layers = []
    for l, (W, bias) in enumerate(net.layers):
        rec_cols = fits[l]["rec_cols"]
        h_out = len(W)
        nW = [[rec_cols[j][i] for j in range(len(rec_cols))]
              for i in range(h_out)]
        nb = [q_b(x, b) for x in bias]
        layers.append((nW, nb))
    bias_syms = []
    for l, (W, bias) in enumerate(net.layers):
        bias_syms.extend(int(x * (1 << b)) for x in
                         [q_b(v, b) for v in bias])
    cb, _ = entropy_bits_of(coef_syms_all)
    rb, _ = entropy_bits_of(resid_syms_all)
    bb, _ = entropy_bits_of(bias_syms)
    return {
        "layers": layers,
        "perm_bytes": pb,
        "coef_bits": cb,
        "resid_bits": rb,
        "bias_bits": bb,
        "bytes": math.ceil((pb * 8 + cb + rb + bb) / 8.0),
        "bytes_noperm": math.ceil((cb + rb + bb) / 8.0),
    }


# ---- smoke battery (WP-H hand-cases + REDs + NEW orderer/fit checks) -----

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

    # 1. hand cases (exact known answers) — WP-H verbatim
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

    # 2. RED-overlay (WP-H verbatim): corrupted overlay MUST change
    #    the certified error
    e_red1, _ = certified_error(iA1, iB1, lines_override=list(EDGES))
    check(e_red1 == F(0) and e_red1 != e1,
          f"RED-overlay: dropped A's lines, got {e_red1} (want 0 != 1)")
    results["RED_overlay"] = str(e_red1)

    # 3. RED-instrument (WP-H verbatim): corrupted evaluation MUST
    #    change the error
    e_red3, _ = certified_error(iA2, iB2, corrupt_B_b3=True)
    check(e_red3 == F(0) and e_red3 != e2,
          f"RED-instrument: corrupt B b3, got {e_red3} (want 0 != 1/4)")
    results["RED_instrument"] = str(e_red3)

    # 4. RED-float (WP-H verbatim): a float in a value path MUST raise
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

    # 5. machinery equality (WP-H verbatim): integer path ==
    #    reps.net_eval on the HC nets over the full 64x64 grid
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

    # 6. NEW — orderer checks (skeleton §1.2 + amendments 2/3)
    pts5 = [F(3), F(-1), F(2), F(0), F(-2)]
    sp, sL = sorted_scalar_path(pts5)
    check(sL == F(5), f"sorted range bound: {sL} != 5")
    bp, bL = brute_path(pts5)
    check(bL == sL, f"brute != sorted on scalars: {bL} vs {sL}")
    hv = [(F(0), F(0)), (F(3), F(1)), (F(1), F(4)),
          (F(2), F(2)), (F(5), F(0))]
    hp, hL = held_karp_path(hv)
    xb, xL = brute_path(hv)
    check(hL == xL, f"held-karp != brute: {hL} vs {xL}")
    gp, gL = greedy_path(hv)
    check(gL >= xL, "greedy beats optimum (impossible)")
    results["orderer"] = [str(sL), str(hL), str(gL)]

    # 6b. NEW — perm-byte hand-cases (amendment 4; the missing
    #     cases that would have caught the run-1 ln-vs-log2 bug)
    check(perm_bytes(0) == 0 and perm_bytes(1) == 0, "pb01")
    check(perm_bytes(2) == 1, f"perm_bytes(2)={perm_bytes(2)} != 1")
    check(perm_bytes(3) == 1, f"perm_bytes(3)={perm_bytes(3)} != 1")
    check(perm_bytes(19) == 8,
          f"perm_bytes(19)={perm_bytes(19)} != 8 (log2(19!)=56.6)")
    check(perm_bytes(20) == 8,
          f"perm_bytes(20)={perm_bytes(20)} != 8 (log2(20!)=61.1)")
    check(perm_bytes(25) == 11,
          f"perm_bytes(25)={perm_bytes(25)} != 11 (log2(25!)=83.7)")
    results["perm_bytes"] = [perm_bytes(2), perm_bytes(19),
                             perm_bytes(25)]

    # 7. NEW — exact LSQ checks: residual orthogonality + mean
    ys = [F(1), F(2), F(2), F(1)]
    coefs = fit_family(ys, "G1")
    rows = basis_matrix("G1", [F(0), F(1, 3), F(2, 3), F(1)])
    fitted = [sum(c * r for c, r in zip(coefs, row)) for row in rows]
    check(sum((ys[i] - fitted[i]) for i in range(4)) == 0,
          "LSQ residuals do not sum to zero")
    c0 = fit_family(ys, "G0")
    check(c0[0] == F(3, 2), f"G0 != mean: {c0[0]}")
    results["lsq"] = [str(coefs[0]), str(coefs[1])]

    # 8. NEW — arm-S pipeline smoke (A2, identity order, G0)
    sl = scalar_slices(A2)
    check(len(sl) == net_params(A2.sizes), "scalar slice count")
    cand = arm_S_candidate(A2, sl, list(range(len(sl))), "G0", 4)
    check(cand is not None, "arm_S G0 candidate is None")
    results["armS_smoke"] = "ok"
    return results


# ---- corpus rebuild + controls (COPIED VERBATIM from WP-H) ---------------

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


def sweep_baseline(net):
    """WP-H baseline sweep verbatim (row-zero accounting)."""
    A = build_ipnet(net.sizes, net.layers)
    curve = []
    for b in SWEEP:
        ql = quantize_layers(net.layers, b)
        ent_bits, _, raw_bits = entropy_accounting(ql, b)
        B = build_ipnet(net.sizes, ql)
        err, arg = certified_error(A, B)
        curve.append({
            "b": b, "raw_bytes": -(-raw_bits // 8),
            "ent_bytes": math.ceil(ent_bits / 8),
            "err": str(err), "err_f": float(err), "argmax": arg,
        })
    return A, curve


def bytes_star(curve, gate):
    best = None
    for c in curve:
        if F(c["err"]) <= gate:
            if best is None or c["ent_bytes"] < best:
                best = c["ent_bytes"]
    return best


# ---- the registered run ---------------------------------------------------

def arm_sweep(net, A):
    """All arm candidates for one net. Returns per-orderer per-family
    sweep + path lengths."""
    sl = scalar_slices(net)
    n = len(sl)
    out = {"n": n, "orderers": {}}
    for oname in ("greedy", "optimized"):
        if oname == "greedy":
            perm, L = greedy_path(sl)
        else:
            perm, L = optimized_path(sl)
        fam_out = {}
        for fam in FAMILIES:
            sweep = []
            for b in SWEEP:
                cand = arm_S_candidate(net, sl, perm, fam, b)
                if cand is None:
                    sweep = None
                    break
                B = build_ipnet(net.sizes, cand["layers"])
                err, arg = certified_error(A, B)
                sweep.append({
                    "b": b,
                    "bytes": cand["bytes"],
                    "bytes_noperm": cand["bytes_noperm"],
                    "perm_bytes": cand["perm_bytes"],
                    "coef_bits": round(cand["coef_bits"], 6),
                    "resid_bits": round(cand["resid_bits"], 6),
                    "err": str(err), "err_f": float(err),
                })
            fam_out[fam] = sweep
        out["orderers"][oname] = {"perm": perm, "L": str(L),
                                  "L_f": float(L), "families": fam_out}
    return out


def arm_c_sweep(net, A):
    per_layer = column_slices(net)
    out = {"orderers": {}}
    perms = {}
    for oname in ("greedy", "optimized"):
        p_list = []
        Ls = []
        for cols in per_layer:
            if oname == "greedy":
                p, L = greedy_path(cols)
            else:
                p, L = optimized_path(cols)
            p_list.append(p)
            Ls.append(str(L))
        perms[oname] = p_list
        fam_out = {}
        for fam in FAMILIES:
            sweep = []
            for b in SWEEP:
                cand = arm_C_candidate(net, per_layer, p_list, fam, b)
                if cand is None:
                    sweep = None
                    break
                B = build_ipnet(net.sizes, cand["layers"])
                err, arg = certified_error(A, B)
                sweep.append({
                    "b": b,
                    "bytes": cand["bytes"],
                    "bytes_noperm": cand["bytes_noperm"],
                    "perm_bytes": cand["perm_bytes"],
                    "coef_bits": round(cand["coef_bits"], 6),
                    "resid_bits": round(cand["resid_bits"], 6),
                    "bias_bits": round(cand["bias_bits"], 6),
                    "err": str(err), "err_f": float(err),
                })
            fam_out[fam] = sweep
        out["orderers"][oname] = {"Ls": Ls, "families": fam_out}
    return out


def bytes_star_arm(sweep, gate, key="bytes"):
    if sweep is None:
        return None
    best = None
    for c in sweep:
        if F(c["err"]) <= gate:
            if best is None or c[key] < best:
                best = c[key]
    return best


def t0_row_zero(trained, random):
    """T0: recompute 3 declared nets' baseline sweeps and match
    results-wph.json byte-for-byte on err and ent_bytes at every b."""
    wph = json.load(open(os.path.join(
        ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
    ok = True
    for tag in ("pwl3-a0-s0", "fold-a1-s1", "rnd-a2-s0"):
        pop = "random" if tag.startswith("rnd") else "trained"
        net = (random if pop == "random" else trained)[tag]["net"]
        _, curve = sweep_baseline(net)
        ref = wph[pop][tag]["curve"]
        for b in SWEEP:
            if (curve[b]["err"] != ref[b]["err"]
                    or curve[b]["ent_bytes"] != ref[b]["ent_bytes"]):
                ok = False
                check(False, f"T0 {tag} b={b}: "
                      f"{curve[b]['ent_bytes']}/{ref[b]['ent_bytes']}")
    if ok:
        check(True, "")
    return ok


def red_permutation(net):
    """RED-permutation: a fixed wrong (reversed) order must change
    the arm-S residual symbol sequence (address-indexed).
    IMPLEMENTATION NOTE (declared): the skeleton said 'multiset',
    but for mirror-symmetric bases (every family here) a REVERSED
    order provably preserves the residual multiset — the mirrored
    fit gives residual values at mirrored positions, so the
    address-indexed SEQUENCE is the honest witness that the order
    feeds the pipeline."""
    sl = scalar_slices(net)
    perm, _ = optimized_path(sl)
    c1 = arm_S_candidate(net, sl, perm, "G2", 6)
    c2 = arm_S_candidate(net, sl, list(reversed(perm)), "G2", 6)
    if c1 is None or c2 is None:
        return False
    return c1["resid_syms"] != c2["resid_syms"]


def b4_table(net):
    """B4: the degenerate table arm's residual stream must equal the
    baseline symbol multiset exactly (family = table: fitted 0,
    residual = raw; checked at b = 8 on the weight+bias stream)."""
    sl = scalar_slices(net)
    n = len(sl)
    resid_q = [q_b(x, 8) for x in sl]
    syms_arm = [int(r * (1 << 8)) for r in resid_q]
    ql = quantize_layers(net.layers, 8)
    syms_base = []
    for (W, bias) in ql:
        for row in W:
            for x in row:
                syms_base.append(int(x * (1 << 8)))
        for x in bias:
            syms_base.append(int(x * (1 << 8)))
    return sorted(syms_arm) == sorted(syms_base)


def compute_production():
    frozen, trained, random = rebuild_corpus()
    loader_controls(frozen, trained, random)
    t0_row_zero(trained, random)
    # RED-permutation + B4 on declared nets
    check(red_permutation(trained["xor4-a2-s0"]["net"]),
          "RED-permutation: reversed order did not change residuals")
    for tag in ("xor4-a2-s0", "pwl3-a0-s0", "rnd-a2-s0"):
        net = (random if tag.startswith("rnd") else trained)[tag]["net"]
        check(b4_table(net),
              f"B4: table arm != baseline symbol multiset ({tag})")

    rec = {"trained": {}, "random": {}}
    for pop, nets in (("trained", trained), ("random", random)):
        for tag, r in nets.items():
            net = r["net"]
            A, base_curve = sweep_baseline(net)
            arms = {"S": arm_sweep(net, A), "C": arm_c_sweep(net, A)}
            bs16 = bytes_star(base_curve, GATES[0])
            rec[pop][tag] = {
                "sizes": r["sizes"], "params": net_params(r["sizes"]),
                "n_lines": len(A["lines"]),
                "baseline_bytes_star_1_16": bs16,
                "baseline_bytes_star_1_256": bytes_star(base_curve,
                                                       GATES[1]),
                "baseline_curve": base_curve,
                "arms": arms,
            }
            print(f"  {pop}/{tag} done", flush=True)

    # ---- bars ----
    def best_over_families(fams, key):
        best = None
        for fam, sw in fams.items():
            if sw is None:
                continue
            bs = bytes_star_arm(sw, GATES[0], key)
            if bs is not None and (best is None or bs < best):
                best = bs
        return best

    b1_hits = []
    b2_hits = []
    b3_data = []
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            base = r["baseline_bytes_star_1_16"]
            best_arm = None
            best_np = None
            per_orderer_best = {}
            for arm in ("S", "C"):
                for oname in ("greedy", "optimized"):
                    fams = r["arms"][arm]["orderers"][oname]["families"]
                    bs = best_over_families(fams, "bytes")
                    bsn = best_over_families(fams, "bytes_noperm")
                    per_orderer_best[(arm, oname)] = bs
                    if bs is not None and (best_arm is None
                                           or bs < best_arm):
                        best_arm = bs
                    if bsn is not None and (best_np is None
                                            or bsn < best_np):
                        best_np = bsn
            r["best_arm_bytes_1_16"] = best_arm
            r["best_arm_bytes_noperm_1_16"] = best_np
            if base is not None and best_arm is not None \
                    and best_arm < base:
                b1_hits.append((pop, tag, best_arm, base))
            if base is not None and best_np is not None \
                    and best_np < base:
                b2_hits.append((pop, tag, best_np, base))
            # B3: greedy vs optimized, per granularity — path
            # lengths AND best arm bytes at the gate
            oS = r["arms"]["S"]["orderers"]
            oC = r["arms"]["C"]["orderers"]
            b3_data.append({
                "tag": tag,
                "L_greedy_S": oS["greedy"]["L_f"],
                "L_opt_S": oS["optimized"]["L_f"],
                "gap_frac_S": (oS["optimized"]["L_f"] /
                               oS["greedy"]["L_f"]
                               if oS["greedy"]["L_f"] > 0 else None),
                "L_greedy_C": float(sum(F(x) for x in
                                        oC["greedy"]["Ls"])),
                "L_opt_C": float(sum(F(x) for x in
                                     oC["optimized"]["Ls"])),
                "bytes_greedy_S": per_orderer_best[("S", "greedy")],
                "bytes_opt_S": per_orderer_best[("S", "optimized")],
                "bytes_greedy_C": per_orderer_best[("C", "greedy")],
                "bytes_opt_C": per_orderer_best[("C", "optimized")],
            })
    gaps = [b["gap_frac_S"] for b in b3_data
            if b["gap_frac_S"] is not None]
    rec["bars"] = {
        "B1": {"hits": b1_hits,
               "verdict": "BIMODAL" if b1_hits else "DEAD-AT-TOY"},
        "B2": {"hits_noperm": b2_hits,
               "verdict": "CHEAP-CURVE-SIGNAL" if b2_hits else "NONE"},
        "B3": {"median_gap_frac_S": (statistics.median(gaps)
                                     if gaps else None),
               "n": len(gaps), "data": b3_data},
    }
    return rec


def writer(rec, meta):
    """Serialize with type asserts (K3-style): every baseline-curve
    err must be an exact Fraction string."""
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            for c in r["baseline_curve"]:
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
    print(f"WP-PW1 executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")

    print("SMOKE BATTERY")
    s1 = smoke_battery()
    s2 = smoke_battery()
    check(json.dumps(s1, sort_keys=True) == json.dumps(s2, sort_keys=True),
          "smoke determinism")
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
    check(ser1 == ser2, "production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "sweep": SWEEP, "box": "[-2,2]^2",
        "gates": ["1/16", "1/256"],
        "skeleton": "audits/wp-pw1-weight-curve/skeleton.md + §5 amendments",
        "smoke": s1,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-pw1.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    print(f"B1 (headline): {b['B1']['verdict']} "
          f"({len(b['B1']['hits'])} hits)")
    print(f"B2 (cheap-curve signal): {b['B2']['verdict']} "
          f"({len(b['B2']['hits_noperm'])} hits)")
    print(f"B3 (greedy gap, arm S): median "
          f"{b['B3']['median_gap_frac_S']} over {b['B3']['n']}")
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
