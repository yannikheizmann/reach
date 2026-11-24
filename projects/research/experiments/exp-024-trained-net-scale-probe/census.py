#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
census.py — exp-024 the trained-net scale probe (REGISTERED
2026-11-19, pre-run; the README §1–§8 draft + the dated §0
second-hand fixes are the binding spec; this script registers the
literals the draft deferred to registration).

REGISTERED LITERALS (frozen at this commit, before any run):

  Teachers (exact-rational; T2/T3 per the draft §3.1):
    T1 pwl3:  f*(x) = relu(x1+1) − relu(x1−1) + x2/2
              (3 pieces; breakpoints x1 = −1, 1; piece terms
              (0, 1/2 | 0), (1, 1/2 | 1), (0, 1/2 | 2))
    T2 xor4:  f*(x) = 1 if x1·x2 > 0 else 0
    T3 fold:  f*(x) = |x1| − x2/2
    T4 bump:  f*(x) = 1/(1 + x1² + x2²)  (smooth, exact on rationals)

  Sampling: make_task per the exp-002b convention verbatim —
    X = np.random.default_rng(seed).uniform(−2, 2, (300, 2)),
    y = teacher(X) in float64; PER-TASK SEEDS (registered):
    T1→101, T2→202, T3→303, T4→404.

  Training (float64 numpy, the e2b conventions, registered):
    full-batch SGD + momentum, epochs 400, lr 0.1, mu 0.9,
    init W ~ N(0, 0.8), b ~ N(0, 0.5) (the e2b scales), LINEAR
    output, MSE on teacher values (per the draft §3.3 registered
    words — NOT e2b's BCE, which fits 0/1 classifiers only).
    TRAIN SEEDS (registered rule):
    seed = 1000 + 100·task_idx + 10·arch_idx + seed_idx,
    task_idx ∈ {0..3}, arch_idx ∈ {0..2}, seed_idx ∈ {0,1,2}.

  RANDOM control (exact by construction, registered rule):
    per weight matrix with fan-in f: k = rng.integers(1, 65),
    sgn = 2·rng.integers(0,2) − 1, w = sgn·k/64/f;
    biases: b = sgn·k/64 (no fan-in scaling).
    SEEDS: 7000 + 10·arch_idx + seed_idx.

  Rationalization (registered tie rule, dated second-hand fix):
    v_rat = floor(256·v_exact_float + 1/2)/256 (ties toward +∞),
    v_exact_float = the exact dyadic value of the float64 v.

  G-2 drift gate: max |f_rat − f_float| over the registered
    64×64 probe grid (−2 + 4i/63, i ∈ {0..63}, both axes,
    endpoints included) ≤ 1/16; failures EXCLUDED + logged.

  The pattern census (registered reading): a realized pattern =
    (parent state s ∈ {0,1}^h1 full-dim on the certified box;
    the live layer-2 units' bits at a live cell of s). R = the
    number of distinct realized patterns (R ≤ n_cells, equality
    iff no within-parent duplicate-mask subpattern — duplicate
    gate columns MERGE patterns; cross-asserted as a law). m = h1 + h2 (ALL gates, live or not — honest
    theoretical space). Always-on/off gate: bit non-None and
    constant (1/0) across all realized cells (layer-1: across
    realized parents; layer-2 live: across all cells).
    Duplicate-mask subpattern: two layer-1 gates with identical
    parent-columns across realized parents, OR two live layer-2
    gates with identical cell-columns (None included).
    Functionally dead unit (the e2b convention, zero
    contribution to f on the box): layer-1 unit j dead iff
    zeroing (W1 row j, b1[j]) leaves f unchanged on the probe
    grid; layer-2 unit k dead iff zeroing w3[k] leaves f
    unchanged on the probe grid (exact Fraction evals).

  G-1 regression (§6): the generalized path on 3 frozen exp-018
    family nets — (w,d,nu) = (1, −7, −2), (−1, −2, 1/2),
    (2, −3/2, 0) — must reproduce the frozen results.json values
    EXACTLY: ops_net, bytes_net, ops_region, bytes_region,
    ops_cells, bytes_cells, W (= (ops_region−5)/5),
    P (= (bytes_region − 2^W − 8)/48 − W). PLUS two shape
    smokes ([2,3,2,1], [2,4,2,1] hand rational nets): build
    completes + grid_check clean (genericity in (h1, h2)).

  G-3 static count contract (recomputed from this code BEFORE
    the run): G-1 block = 28 (3×8 + 2×2); per surviving net = 9
    (drift, equivalence, W ≤ |Q_H|, HD-ii, HD-iii, the three §2
    cost-model cross-asserts, and R ≤ n_cells — a valid law:
    patterns merge exactly when duplicate-mask subpatterns
    exist, so R can be < n_cells but never >); final = 2
    (attrition integrity, count contract).
    TOTAL = 28 + 9·(survivors) + 2.
    Failed runs preserved verbatim (-runN-CRASH/-runN-FAILED);
    no randomness in the analysis (rngs only in data generation).
"""

import json
import os
import sys
import time
import traceback
from fractions import Fraction

import numpy as np

F = Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
# The run number (run-1 crashed on the dead_units row bug, preserved
# verbatim; the dated fix above; this re-run is run-2):
RUN = sys.argv[1] if len(sys.argv) > 1 else "1"

# ---- module loading (the exp-018 stack, verbatim) --------------------
E18 = os.path.join(ROOT, "experiments", "exp-018-exact-rep-efficiency")


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R = _load("reps", os.path.join(E18, "reps.py"))
rp = R.rp
e13 = _load("run_exp013", os.path.join(ROOT, "experiments",
                                       "exp-013-nu-family-phase-diagram",
                                       "run_exp013.py"))
tropics = R.tropics
e2b = R.e2b
e4 = R.e4

FAILS = []
N_CHECKS = [0]
ATTRITED = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


# ---- teachers (registered) -------------------------------------------

def teacher(name, X):
    if name == "pwl3":
        x1, x2 = X[:, 0], X[:, 1]
        return (np.maximum(x1 + 1.0, 0.0) - np.maximum(x1 - 1.0, 0.0)
                + x2 / 2.0)
    if name == "xor4":
        return ((X[:, 0] * X[:, 1]) > 0).astype(np.float64)
    if name == "fold":
        return np.abs(X[:, 0]) - X[:, 1] / 2.0
    if name == "bump":
        return 1.0 / (1.0 + X[:, 0] ** 2 + X[:, 1] ** 2)
    raise ValueError(name)


TASKS = ["pwl3", "xor4", "fold", "bump"]
TASK_SEED = {"pwl3": 101, "xor4": 202, "fold": 303, "bump": 404}
ARCHS = [[2, 2, 3, 1], [2, 3, 2, 1], [2, 4, 2, 1]]


def make_task(name, n=300, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.uniform(-2.0, 2.0, size=(n, 2))
    return X, teacher(name, X)


# ---- training (registered conventions) -------------------------------

def train_mlp(sizes, X, y, seed, epochs=400, lr=0.1, mu=0.9):
    rng = np.random.default_rng(seed)
    L = len(sizes) - 1
    Ws = [rng.normal(0.0, 0.8, size=(sizes[i + 1], sizes[i]))
          for i in range(L)]
    bs = [rng.normal(0.0, 0.5, size=sizes[i + 1]) for i in range(L)]
    vWs = [np.zeros_like(W) for W in Ws]
    vbs = [np.zeros_like(b) for b in bs]
    n = X.shape[0]
    for _ in range(epochs):
        # forward (linear output)
        acts = [X]
        for i in range(L):
            z = acts[-1] @ Ws[i].T + bs[i]
            acts.append(z if i == L - 1 else np.maximum(z, 0.0))
        out = acts[-1]
        # backward (MSE, full batch)
        delta = 2.0 * (out - y.reshape(-1, 1)) / n
        grads_W = [None] * L
        grads_b = [None] * L
        for i in range(L - 1, -1, -1):
            grads_W[i] = delta.T @ acts[i]
            grads_b[i] = delta.sum(axis=0)
            if i > 0:
                delta = (delta @ Ws[i]) * (acts[i] > 0.0)
        for i in range(L):
            vWs[i] = mu * vWs[i] - lr * grads_W[i]
            vbs[i] = mu * vbs[i] - lr * grads_b[i]
            Ws[i] += vWs[i]
            bs[i] += vbs[i]
    return Ws, bs


def random_net(sizes, seed):
    """The registered exact random rule (Fractions by construction)."""
    rng = np.random.default_rng(seed)
    layers = []
    for i in range(len(sizes) - 1):
        fin = sizes[i]
        W, b = [], []
        for _ in range(sizes[i + 1]):
            row = []
            for _ in range(sizes[i]):
                k = int(rng.integers(1, 65))
                sgn = 2 * int(rng.integers(0, 2)) - 1
                row.append(F(sgn * k, 64 * fin))
            W.append(row)
            k = int(rng.integers(1, 65))
            sgn = 2 * int(rng.integers(0, 2)) - 1
            b.append(F(sgn * k, 64))
        layers.append((W, b))
    return rp.Net(list(sizes), layers)


def rat(v):
    """The registered tie rule: floor(256·v + 1/2)/256, v the exact
    dyadic value of the float."""
    x = F(v) * 256 + F(1, 2)
    return F(int(x // 1), 1) / 256


def net_from_float(sizes, Ws, bs):
    layers = []
    for W, b in zip(Ws, bs):
        layers.append(([[F(float(x)) for x in row] for row in W],
                       [F(float(x)) for x in b]))
    return rp.Net(list(sizes), layers)


def rationalized_net(sizes, Ws, bs):
    layers = []
    for W, b in zip(Ws, bs):
        layers.append(([[rat(x) for x in row] for row in W],
                       [rat(x) for x in b]))
    return rp.Net(list(sizes), layers)


def f_float(Ws, bs, X):
    a = X
    L = len(Ws)
    for i in range(L):
        z = a @ Ws[i].T + bs[i]
        a = z if i == L - 1 else np.maximum(z, 0.0)
    return a


# ---- probe grid + exact eval -----------------------------------------

GRID = [F(-2) + F(4 * i, 63) for i in range(64)]


def f_rat_grid(net):
    vals = {}
    for x1 in GRID:
        for x2 in GRID:
            vals[(x1, x2)] = R.net_eval(net, (x1, x2))
    return vals


def max_drift(net, Ws, bs):
    Xg = np.array([[float(a), float(b)] for a in GRID for b in GRID])
    fl = f_float(Ws, bs, Xg).reshape(64, 64)
    ex = np.array([[float(R.net_eval(net, (a, b)))
                    for b in GRID] for a in GRID])
    d = np.abs(fl - ex)
    return float(d.max())


# ---- §2 cost models (recited; cross-asserted vs reps) ----------------

def my_ops_net(sizes):
    h1, h2 = sizes[1], sizes[2]
    return 5 * h1 + h2 * (2 * h1 + 1) + 2 * h2


def my_bytes_net(sizes):
    h1, h2 = sizes[1], sizes[2]
    np_ = 3 * h1 + h1 * h2 + 2 * h2 + 1
    return 16 * np_ + 16


def my_ops_region(W):
    return 5 * W + 5


def my_bytes_region(P, W):
    return 16 * 3 * (P + W) + 2 ** W + 8


def my_ops_cells(sizes, k_max):
    return 5 * sizes[1] + 5 * k_max + 6


def my_bytes_cells(sizes, per_parent):
    from math import comb
    h1 = sizes[1]
    sum_k = sum(k for (k, c) in per_parent.values())
    sum_c = sum(c for (k, c) in per_parent.values())
    b = 16 * 3 * (h1 + sum_k + sum_c) + 2 ** h1 + 8
    for (k, c) in per_parent.values():
        b += 2 ** k
    return b


def my_params(sizes):
    h1, h2 = sizes[1], sizes[2]
    return 3 * h1 + h1 * h2 + 2 * h2 + 1


# ---- |Q_H| (M006 §3 Thm 1 / Cor 3) -----------------------------------

def q_h_count(net):
    """Distinct canonicalized hyperplanes among: the h1 layer-1
    lines + ALL masked forms over ALL 2^h1 states (zero forms have
    no hyperplane)."""
    lines = set()
    W1, b1 = net.layers[0]
    for i in range(net.sizes[1]):
        lines.add(R.canonical_line(F(W1[i][0]), F(W1[i][1]),
                                   F(b1[i])))
    forms_all = tropics.masked_forms_direct(net)
    for s, forms in forms_all.items():
        for (r, bb) in forms:
            if r == (F(0), F(0)):
                continue
            lines.add(R.canonical_line(r[0], r[1], bb))
    return len(lines)


# ---- the pattern census (registered reading) -------------------------

def pattern_census(net, rep):
    """Realized patterns + gate censuses via the machinery's live
    cells (mirrors build's parent loop; frozen machinery only)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    live = [j for j in range(net.sizes[2]) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    h1 = net.sizes[1]
    patterns = set()
    parent_bits = {}   # s -> tuple
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        parent_bits[s] = s
        cells, _ = tropics.subset_cells(forms, live, wF, cons1)
        for c in cells:
            pat = (tuple(s),
                   tuple(c["bits"][j] for j in live))
            patterns.add(pat)
    # layer-1 columns: bit of unit i per realized parent
    l1_cols = {i: tuple(1 if s[i] else 0
                        for s in sorted(parent_bits))
               for i in range(h1)}
    # live layer-2 columns: bit per realized cell — recompute the
    # ordered cell walk (same loop, deterministic order)
    l2_cols = {}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cells, _ = tropics.subset_cells(forms, live, wF, cons1)
        for c in cells:
            for j in live:
                l2_cols.setdefault(j, []).append(c["bits"][j])
    l2_cols = {j: tuple(v) for j, v in l2_cols.items()}

    always_on, always_off = [], []
    for i in range(h1):
        col = l1_cols[i]
        if col and all(b == 1 for b in col):
            always_on.append(("l1", i))
        elif col and all(b == 0 for b in col):
            always_off.append(("l1", i))
    for j in live:
        col = l2_cols[j]
        if col and all(b == 1 for b in col):
            always_on.append(("l2", j))
        elif col and all(b == 0 for b in col):
            always_off.append(("l2", j))

    # duplicate-mask subpatterns (within-layer identical columns)
    dup = False
    cols1 = list(l1_cols.items())
    for a in range(len(cols1)):
        for b in range(a + 1, len(cols1)):
            if cols1[a][1] == cols1[b][1]:
                dup = True
    cols2 = list(l2_cols.items())
    for a in range(len(cols2)):
        for b in range(a + 1, len(cols2)):
            if cols2[a][1] == cols2[b][1]:
                dup = True
    return {
        "R": len(patterns), "M_box": M, "always_on": always_on,
        "always_off": always_off, "duplicate_mask": dup,
        "parent_count": len(parent_bits),
    }


def dead_units(net):
    """The registered zero-contribution tests on the probe grid."""
    h1, h2 = net.sizes[1], net.sizes[2]
    dead = []
    base = {(a, b): R.net_eval(net, (a, b))
            for a in GRID for b in GRID}
    # DATED CODE FIX 2026-11-19 (run-1 crash, preserved verbatim as
    # census-run1-CRASH.txt + run-output-run1.txt): the row-zeroing
    # loop wrote range(h1) entries into W1 rows, which have length
    # sizes[0] = 2 — correct only at h1 = 2 (arch 0, by coincidence);
    # crashed at [2,3,2,1]. Fixed: zero the row by its actual length.
    for j in range(h1):
        W1, b1 = net.layers[0]
        nW1 = [[F(x) for x in r] for r in W1]
        nb1 = list(b1)
        nW1[j] = [F(0)] * len(nW1[j])
        nb1[j] = F(0)
        net_j = rp.Net(list(net.sizes),
                       [(nW1, nb1), net.layers[1], net.layers[2]])
        if all(R.net_eval(net_j, x) == v
               for x, v in base.items()):
            dead.append(("l1", j))
    w3, b3 = net.layers[2]
    for k in range(h2):
        nw3 = [[F(x) for x in w3[0]]]
        nw3[0][k] = F(0)
        net_k = rp.Net(list(net.sizes),
                       [net.layers[0], net.layers[1],
                        (nw3, list(b3))])
        if all(R.net_eval(net_k, x) == v
               for x, v in base.items()):
            dead.append(("l2", k))
    return dead


# ---- the dated output-bias correction (G-1 catch, 2026-11-19) --------
# G-1's [2,4,2,1] shape smoke exposed a LATENT BUG in the frozen
# exp-018 machinery: reps.build's piece terms are the cells' masked-
# form sums WITHOUT the output bias b3 (reps.py line ~220:
# terms.append(member[0]["term"])), and reps.route_eval returns that
# term directly — so the REGION rep evaluates f − b3. Invisible in
# exp-018: ALL its nets have b3 = 0 (the six verified directly;
# the 240 family nets by net_wnu construction). The shift is
# constant across cells, so gluing (term EQUALITY), walls, W, P,
# pieces, the table, and every ops/bytes count are UNAFFECTED —
# only the evaluation constant was wrong. The frozen exp-018
# files are NOT touched; this census applies the correction as a
# dated layer:
def fix_output_bias(net, rep):
    b3 = net.layers[2][1][0]
    if b3 == 0:
        return
    rep["region"]["terms"] = [
        ((t0, t1), tb + b3)
        for ((t0, t1), tb) in rep["region"]["terms"]]


# ---- per-net census ---------------------------------------------------

def census_net(tag, net, record):
    sizes = list(net.sizes)
    h1, h2 = sizes[1], sizes[2]
    t0 = time.perf_counter()
    rep = R.build(net)
    fix_output_bias(net, rep)   # dated correction, see above
    t1 = time.perf_counter()
    W = len(rep["region"]["walls"])
    P = rep["region"]["pieces"]
    per_parent = rep["cells_rep"]["per_parent"]
    pc = pattern_census(net, rep)
    t2 = time.perf_counter()
    du = dead_units(net)
    t3 = time.perf_counter()

    # G-3 cross-asserts (6) + law checks (3) + equivalence (1) + drift (1)
    check(rep["ops_net"] == my_ops_net(sizes) and
          rep["bytes_net"] == my_bytes_net(sizes),
          f"{tag}: §2 NET model mismatch")
    check(rep["region"]["ops"] == my_ops_region(W) and
          rep["region"]["bytes"] == my_bytes_region(P, W),
          f"{tag}: §2 REGION model mismatch")
    check(rep["cells_rep"]["ops"] ==
          my_ops_cells(sizes, rep["cells_rep"]["k_max"]) and
          rep["cells_rep"]["bytes"] ==
          my_bytes_cells(sizes, per_parent),
          f"{tag}: §2 CELLS model mismatch")
    check(W <= q_h_count(net), f"{tag}: H-D(i) W ≤ |Q_H| violated")
    ok_ii = all(c <= 1 + k + (k * (k - 1)) // 2
                for (k, c) in per_parent.values())
    check(ok_ii, f"{tag}: H-D(ii) per-parent cell bound violated")
    check(P <= rep["cells_rep"]["sum_c"],
          f"{tag}: H-D(iii) P ≤ Σcells violated")
    fails = R.grid_check(net, rep, F(-2), F(2), F(4, 63))
    check(not fails, f"{tag}: equivalence face: {len(fails)} mismatches")
    check(record["drift"] <= F(1, 16),
          f"{tag}: G-2 drift {record['drift']} > 1/16")
    check(pc["R"] <= rep["n_cells"],
          f"{tag}: pattern count {pc['R']} > n_cells "
          f"{rep['n_cells']} (impossible)")

    record.update({
        "sizes": sizes, "W": W, "P": P,
        "params": my_params(sizes),
        "ops_net": rep["ops_net"], "bytes_net": rep["bytes_net"],
        "ops_region": rep["region"]["ops"],
        "bytes_region": rep["region"]["bytes"],
        "ops_cells": rep["cells_rep"]["ops"],
        "bytes_cells": rep["cells_rep"]["bytes"],
        "k_max": rep["cells_rep"]["k_max"],
        "sum_k": rep["cells_rep"]["sum_k"],
        "sum_c": rep["cells_rep"]["sum_c"],
        "n_cells": rep["n_cells"], "M_box": pc["M_box"],
        "R": pc["R"], "m": h1 + h2,
        "R_over_2m": float(F(pc["R"], 2 ** (h1 + h2))),
        "always_on": pc["always_on"], "always_off": pc["always_off"],
        "duplicate_mask": pc["duplicate_mask"],
        "dead_units": du,
        "region_wins_bytes": my_bytes_region(P, W) < my_bytes_net(sizes),
        "ops_region_lt_ops_net":
            rep["region"]["ops"] < rep["ops_net"],
        "dim2d_calls": rep["dim2d_calls"],
        "sec_convert": round(t1 - t0, 4),
        "sec_census": round(t2 - t1 + t3 - t2, 4),
    })
    return record


# ---- G-1: the regression + shape smokes -------------------------------

def g1_regression(frozen):
    fam = frozen["family"]
    picks = [(F(1), F(-7), F(-2)), (F(-1), F(-2), F(1, 2)),
             (F(2), F(-3, 2), F(0))]
    for (w, d, nu) in picks:
        key = f"fam(w={w},d={d},nu={nu})"
        assert key in fam, f"G-1: {key} missing from frozen results"
        fr = fam[key]
        net = e13.net_wnu(w, d, nu)
        rep = R.build(net)
        W = len(rep["region"]["walls"])
        P = rep["region"]["pieces"]
        tag = f"G-1[{key}]"
        check(rep["ops_net"] == fr["ops_net"],
              f"{tag} ops_net {rep['ops_net']} != {fr['ops_net']}")
        check(rep["bytes_net"] == fr["bytes_net"],
              f"{tag} bytes_net mismatch")
        check(rep["region"]["ops"] == fr["ops_region"],
              f"{tag} ops_region mismatch")
        check(rep["region"]["bytes"] == fr["bytes_region"],
              f"{tag} bytes_region mismatch")
        check(rep["cells_rep"]["ops"] == fr["ops_cells"],
              f"{tag} ops_cells mismatch")
        check(rep["cells_rep"]["bytes"] == fr["bytes_cells"],
              f"{tag} bytes_cells mismatch")
        check(W == (fr["ops_region"] - 5) // 5,
              f"{tag} W {W} != frozen {(fr['ops_region']-5)//5}")
        check(P == (fr["bytes_region"] - 2 ** W - 8) // 48 - W,
              f"{tag} P {P} != frozen recovered")
    # shape smokes
    net32 = rp.Net([2, 3, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)], [F(1), F(1)]],
         [F(0), F(0), F(-1)]),
        ([[F(1), F(-1), F(0)], [F(0), F(1), F(-1)]],
         [F(0), F(1)]),
        ([[F(1), F(-1)]], [F(1, 2)]),
    ])
    rep32 = R.build(net32)
    fix_output_bias(net32, rep32)
    f32 = R.grid_check(net32, rep32, F(-2), F(2), F(4, 63))
    check(rep32["n_cells"] >= 1, "G-1 smoke [2,3,2,1]: no cells")
    check(not f32, "G-1 smoke [2,3,2,1]: grid_check failed")
    net42 = rp.Net([2, 4, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)], [F(1), F(-1)], [F(-1), F(1)]],
         [F(0), F(1), F(-1), F(0)]),
        ([[F(1), F(1), F(-1), F(0)], [F(0), F(-1), F(1), F(1)]],
         [F(0), F(1)]),
        ([[F(1), F(2)]], [F(-1)]),
    ])
    rep42 = R.build(net42)
    fix_output_bias(net42, rep42)
    f42 = R.grid_check(net42, rep42, F(-2), F(2), F(4, 63))
    check(rep42["n_cells"] >= 1, "G-1 smoke [2,4,2,1]: no cells")
    check(not f42, "G-1 smoke [2,4,2,1]: grid_check failed")


# ---- main -------------------------------------------------------------

def main():
    t_all = time.perf_counter()
    frozen_path = os.path.join(E18, "results", "results.json")
    frozen = json.load(open(frozen_path))

    print("exp-024 census — G-1 first")
    print("=" * 64)
    g1_regression(frozen)
    print(f"G-1 done: {N_CHECKS[0]} checks so far, "
          f"{len(FAILS)} fails")

    results = {"trained": {}, "random": {}, "attrition": [],
               "training": {}}

    # ---- trained population ----
    for ti, task in enumerate(TASKS):
        X, y = make_task(task, 300, TASK_SEED[task])
        for ai, sizes in enumerate(ARCHS):
            for si in range(3):
                tag = f"{task}-a{ai}-s{si}"
                seed = 1000 + 100 * ti + 10 * ai + si
                t0 = time.perf_counter()
                Ws, bs = train_mlp(sizes, X, y, seed)
                t1 = time.perf_counter()
                net = rationalized_net(sizes, Ws, bs)
                drift = max_drift(net, Ws, bs)
                rec = {"drift": F(drift),
                       "drift_f": drift,
                       "train_sec": round(t1 - t0, 3),
                       "final_mse": float(
                           ((f_float(Ws, bs, X).ravel() - y) ** 2)
                           .mean())}
                if drift > 1.0 / 16.0:
                    ATTRITED.append((tag, drift))
                    results["attrition"].append(
                        {"tag": tag, "drift": drift})
                    print(f"  ATTRIT  {tag}  drift={drift:.6f}")
                    continue
                census_net(tag, net, rec)
                results["trained"][tag] = rec
                print(f"  ok  {tag}  W={rec['W']} P={rec['P']} "
                      f"R={rec['R']} drift={drift:.6f}")

    # ---- random control ----
    for ai, sizes in enumerate(ARCHS):
        for si in range(3):
            tag = f"rnd-a{ai}-s{si}"
            seed = 7000 + 10 * ai + si
            net = random_net(sizes, seed)
            drift = max_drift(net, [np.array(
                [[float(x) for x in row] for row in W])
                for (W, b) in net.layers], [np.array(
                [float(x) for x in b]) for (W, b) in net.layers])
            rec = {"drift": F(drift),
                  "drift_f": drift, "train_sec": 0.0,
                  "final_mse": None}
            if drift > 1.0 / 16.0:
                ATTRITED.append((tag, drift))
                results["attrition"].append(
                    {"tag": tag, "drift": drift})
                print(f"  ATTRIT  {tag}  drift={drift:.6f}")
                continue
            census_net(tag, net, rec)
            results["random"][tag] = rec
            print(f"  ok  {tag}  W={rec['W']} P={rec['P']} "
                  f"R={rec['R']} drift={drift:.6f}")

    # ---- hypothesis verdicts (aggregate, printed) ----
    tr = list(results["trained"].values())
    rn = list(results["random"].values())
    n_tr, n_rn = len(tr), len(rn)
    print()
    print(f"survivors: trained {n_tr}/36, random {n_rn}/9; "
          f"attrition {len(results['attrition'])}")

    ha_falsified = {"a0": 0, "a1": 0, "a2": 0}
    ha_wins = 0
    for rec in tr:
        ai = ARCHS.index(rec["sizes"])
        if rec["ops_region_lt_ops_net"]:
            ha_wins += 1
        else:
            ha_falsified[f"a{ai}"] = \
                ha_falsified.get(f"a{ai}", 0) + 1
    print(f"H-A (empirical ops win): {ha_wins}/{n_tr} trained nets "
          f"with ops_REGION < ops_NET; per-arch falsifier counts "
          f"(W≥6/6/8): {ha_falsified}")

    hb_answerable = n_tr >= 24
    win_frac = (sum(1 for r in tr if r["region_wins_bytes"])
                / n_tr if tr else 0.0)
    print(f"H-B: trained win-fraction {win_frac:.3f} over {n_tr} "
          f"survivors (answered iff ≥ 24: {hb_answerable}); "
          f"random win-fraction "
          f"{sum(1 for r in rn if r['region_wins_bytes'])}/{n_rn}")

    import statistics
    med_tr = statistics.median(
        [r["R_over_2m"] for r in tr]) if tr else None
    med_rn = statistics.median(
        [r["R_over_2m"] for r in rn]) if rn else None
    hc_answerable = (n_tr >= 24 and n_rn >= 6)
    print(f"H-C: median R/2^m trained {med_tr} vs random {med_rn} "
          f"(answered iff ≥24 and ≥6: {hc_answerable})")
    for label, pred, cnt in [
        ("always-on/off ≥ 1", 0.30,
         sum(1 for r in tr
             if r["always_on"] or r["always_off"]) / max(n_tr, 1)),
        ("duplicate-mask", 0.50,
         sum(1 for r in tr if r["duplicate_mask"]) / max(n_tr, 1)),
        ("dead unit ≥ 1", 0.30,
         sum(1 for r in tr if r["dead_units"]) / max(n_tr, 1)),
    ]:
        print(f"  sub-census {label}: {cnt:.3f} "
              f"(prediction ≥ {pred})")
    print(f"  random sub-censuses: always-on/off "
          f"{sum(1 for r in rn if r['always_on'] or r['always_off'])}"
          f"/{n_rn}, duplicate "
          f"{sum(1 for r in rn if r['duplicate_mask'])}/{n_rn}, "
          f"dead {sum(1 for r in rn if r['dead_units'])}/{n_rn}")

    # ---- final integrity checks ----
    check(len(results["attrition"]) == len(ATTRITED),
          "attrition integrity: log mismatch")
    expected_total = 28 + 9 * (n_tr + n_rn) + 2
    check(N_CHECKS[0] + 1 == expected_total,
          f"count contract: ran {N_CHECKS[0] + 1}, expected "
          f"{expected_total}")

    results["hypotheses"] = {
        "H-A": {"ops_wins": ha_wins, "n_trained": n_tr,
                "falsifiers_per_arch": ha_falsified},
        "H-B": {"win_fraction": win_frac, "n_trained": n_tr,
                "answerable": hb_answerable},
        "H-C": {"median_trained": med_tr,
                "median_random": med_rn,
                "answerable": hc_answerable},
    }
    results["counts"] = {"checks": N_CHECKS[0] + 1,
                         "expected": expected_total,
                         "fails": len(FAILS)}

    out = os.path.join(HERE, "results")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(
            out, f"results-run{RUN}.json"), "w") as fh:
        json.dump(results, fh, indent=1, default=str)

    print()
    print("=" * 64)
    print(f"TOTAL checks {N_CHECKS[0] + 1} (expected "
          f"{expected_total}), FAILS {len(FAILS)}")
    if FAILS:
        for m in FAILS:
            print(f"  FAIL: {m}")
        sys.exit(1)
    print(f"ALL PASS ({time.perf_counter() - t_all:.1f}s)")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        crash = traceback.format_exc()
        print(crash)
        with open(os.path.join(
                HERE, "results",
                f"census-run{RUN}-CRASH.txt"), "w") as fh:
            fh.write(crash)
        sys.exit(2)
