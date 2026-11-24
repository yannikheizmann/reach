#!/usr/bin/env python3
"""λ126 (unit 142) — CANON-EVAL, Phase A: the trained-net pipeline.

MACHINERY PROVENANCE (dated 2026-11-21, λ126 continuation #3; copied,
NOT re-derived, per the frozen skeleton §2):

  - Source: experiments/exp-024-trained-net-scale-probe/census.py
    (REGISTERED 2026-11-19, pre-run; run-3 adjudicated via λ75).
    census.py is COPIED, never imported (module-level machinery
    loads; the λ112 copy-not-import discipline).
  - VERBATIM-COPIED (bodies and registered literals copied exactly,
    docstrings/comments included): teacher (T1 pwl3 / T2 xor4 /
    T3 fold / T4 bump), TASKS, TASK_SEED (T1→101, T2→202, T3→303,
    T4→404), ARCHS ([2,2,3,1]/[2,3,2,1]/[2,4,2,1]), make_task
    (np.random.default_rng(seed), 300 uniform points in [−2,2]²),
    train_mlp (float64, full-batch SGD + momentum, 400 epochs,
    lr 0.1, mu 0.9, N(0,0.8) weights, N(0,0.5) biases, linear
    output, MSE), random_net (the registered exact random rule,
    seeds 7000 + 10·arch_idx + seed_idx), rat (the registered tie
    rule floor(256·v+1/2)/256), rationalized_net, f_float, GRID
    (the registered 64×64 probe grid (−2 + 4i/63)), max_drift
    (the G-2 drift gate measure).
  - The TRAIN-SEED rule (registered in census.py main()):
    seed = 1000 + 100·task_idx + 10·arch_idx + seed_idx — carried
    VERBATIM as the module constant function train_seed() below
    (quote of the source line in the comment).
  - NOT COPIED (not inputs to this probe; the frozen columns are
    read instead): pattern_census, dead_units (the exp-024 frozen
    dead_units column is reported alongside as mechanism context,
    per the frozen skeleton §0 note 2 — never recomputed here),
    census_net, fix_output_bias (the SC1 builder never evaluates
    rep terms; walls/pieces are shift-invariant — exp-024 finding
    100, adjudicated), the §2 cost-model recitals, g1_regression,
    main().
  - Import-path adjustments (noted, none silent): the reps module
    (there: `R = _load("reps", .../exp-018-exact-rep-efficiency/
    reps.py)`) is taken from the single frozen machinery instance
    loaded in sc1_machinery (run_fc1 -> reps; same exp-018 file);
    rp = R.rp verbatim. probe_l92.py is NEVER imported and no
    import path reaches it; l78-fg-p1-verify2.py is never imported
    or read as code.
"""

from fractions import Fraction

import numpy as np

from sc1_machinery import reps as R

F = Fraction
rp = R.rp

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


def train_seed(ti, ai, si):
    """The REGISTERED TRAIN-SEED rule, verbatim from census.py main():
    `seed = 1000 + 100 * ti + 10 * ai + si`
    (task_idx ∈ {0..3}, arch_idx ∈ {0..2}, seed_idx ∈ {0,1,2})."""
    return 1000 + 100 * ti + 10 * ai + si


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


def max_drift(net, Ws, bs):
    Xg = np.array([[float(a), float(b)] for a in GRID for b in GRID])
    fl = f_float(Ws, bs, Xg).reshape(64, 64)
    ex = np.array([[float(R.net_eval(net, (a, b)))
                    for b in GRID] for a in GRID])
    d = np.abs(fl - ex)
    return float(d.max())
