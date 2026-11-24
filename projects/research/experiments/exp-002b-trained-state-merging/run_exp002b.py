#!/usr/bin/env python3
"""Exp-002b: carried-state merging on TRAINED tiny ReLU nets (H001 PR2a/b/c).

Trains small float64 MLPs on 2-D synthetic tasks (numpy), converts weights
to exact Fractions, then builds the level-wise DADD (reachable carried states
with prefix feasibility grouped by state) and measures:
  F_h        = #feasible (state, pattern) joints at level h
  S_h^exact  = #distinct carried states (exact Fraction equality)
  S_h^approx = #distinct states after 6-significant-digit rounding
               (diagnostic of approximate redundancy; NOT an exact claim)
Terminal level: distinct output affine maps.
Cross-check (PR2c): brute-force full-pattern enumeration (pilot-001 code
path) must agree with the level-wise construction's totals on every net.

Predictions PR2a/PR2b/PR2c are pre-registered in this directory's README.md."""

import importlib.util
import json
import os
import time
from fractions import Fraction
from itertools import product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.normpath(os.path.join(
    HERE, "..", "pilot-001-exact-region-representation"))
spec = importlib.util.spec_from_file_location(
    "run_pilot", os.path.join(PILOT, "run_pilot.py"))
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

BOX = rp.BOX  # (Fraction(-2), Fraction(2))


# ------------------------------------------------------------------ tasks --

def make_task(name, n=300, seed=0):
    rng = np.random.default_rng(seed)
    if name == "xor4":
        X = rng.uniform(-2, 2, size=(n, 2))
        y = ((X[:, 0] * X[:, 1]) > 0).astype(np.float64)
    elif name == "circle":
        X = rng.uniform(-2, 2, size=(n, 2))
        y = ((X[:, 0] ** 2 + X[:, 1] ** 2) < 1.0).astype(np.float64)
    else:
        raise ValueError(name)
    return X, y


# --------------------------------------------------------------- training --

def train_mlp(sizes, X, y, seed, epochs=400, lr=0.1, mu=0.9):
    rng = np.random.default_rng(seed)
    L = len(sizes) - 1
    Ws = [rng.normal(0.0, 0.8, size=(sizes[i + 1], sizes[i]))
          for i in range(L)]
    bs = [rng.normal(0.0, 0.5, size=sizes[i + 1]) for i in range(L)]
    vWs = [np.zeros_like(W) for W in Ws]
    vbs = [np.zeros_like(b) for b in bs]
    for _ in range(epochs):
        # forward
        acts = [X]
        for i in range(L):
            z = acts[-1] @ Ws[i].T + bs[i]
            acts.append(z if i == L - 1 else np.maximum(z, 0.0))
        p = 1.0 / (1.0 + np.exp(-acts[-1][:, 0]))
        # backward (BCE + sigmoid => (p - y))
        delta = ((p - y) / len(y))[:, None]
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
    # final accuracy
    a = X
    for i in range(L):
        z = a @ Ws[i].T + bs[i]
        a = z if i == L - 1 else np.maximum(z, 0.0)
    pred = (a[:, 0] > 0.0).astype(np.float64)
    acc = float((pred == y).mean())
    return Ws, bs, acc


def to_fraction_net(sizes, Ws, bs):
    layers = []
    for W, b in zip(Ws, bs):
        layers.append(([tuple(Fraction(float(x)) for x in row) for row in W],
                       [Fraction(float(x)) for x in b]))
    return rp.Net(list(sizes), layers)


# ------------------------------------------------- level-wise DADD build --

def state_key(sigma):
    M, v = sigma
    return (tuple(tuple(row) for row in M), tuple(v))


def approx_key(sigma):
    def r(x):
        return f"{float(x):.6g}"
    M, v = sigma
    return (tuple(tuple(r(x) for x in row) for row in M), tuple(r(x) for x in v))


def unit_cons_from_state(sigma, bits):
    M, v = sigma
    cons = []
    for j, s in enumerate(bits):
        w, bb = M[j], v[j]
        if s == 1:
            cons.append((tuple(-wk for wk in w), bb))
        else:
            cons.append((w, -bb))
    return cons


def transition(net, h, sigma, bits):
    """sigma at hidden level h (1-based); net.layers[h] maps level h -> h+1."""
    W, b = net.layers[h]
    M, v = sigma
    d = len(M[0]) if M else 0
    wn = len(W)
    M2 = [[Fraction(0)] * d for _ in range(wn)]
    v2 = list(b)
    for i in range(wn):
        for j, s in enumerate(bits):
            if s:
                coef = W[i][j]
                if coef:
                    for k in range(d):
                        M2[i][k] += coef * M[j][k]
                    v2[i] += coef * v[j]
    return (M2, v2)


def levelwise_dadd(net):
    d = net.sizes[0]
    H = len(net.layers) - 1  # number of hidden layers
    bcons = rp.box_constraints(d)
    W0, b0 = net.layers[0]
    sigma1 = ([list(row) for row in W0], list(b0))
    frontier = {state_key(sigma1): (sigma1, [[]])}  # state -> (sigma, cons sets)
    levels = []
    for h in range(1, H + 1):
        w_h = net.sizes[h]
        next_frontier = {}
        F_h = 0
        for key, (sigma, cons_list) in frontier.items():
            for bits in product((0, 1), repeat=w_h):
                new_cons = unit_cons_from_state(sigma, bits)
                joint_feasible = False
                for base in cons_list:
                    if rp.feasible2d(base + new_cons + bcons):
                        joint_feasible = True
                        sig2 = transition(net, h, sigma, bits)
                        k2 = state_key(sig2)
                        if k2 not in next_frontier:
                            next_frontier[k2] = (sig2, [])
                        # keep ALL feasible bases: different prefixes with the
                        # same state can enable different downstream joints
                        next_frontier[k2][1].append(base + new_cons)
                if joint_feasible:
                    F_h += 1
        S_exact = len(next_frontier)
        S_approx = len({approx_key(v[0]) for v in next_frontier.values()})
        levels.append({
            "level": h + 1,
            "feasible_joints_F": F_h,
            "states_exact_S": S_exact,
            "merge_ratio_exact": (S_exact / F_h) if F_h else None,
            "states_approx_S6": S_approx,
            "approx_over_exact": (S_approx / S_exact) if S_exact else None,
        })
        frontier = next_frontier
    return levels, frontier


def brute_counts(net):
    regions, _ = rp.build_representation(net)
    return len(regions), rp.distinct_maps(regions)


def saturation_numpy(Ws, bs, n_grid=25):
    xs = np.linspace(-2, 2, n_grid)
    Xg = np.stack(np.meshgrid(xs, xs), axis=-1).reshape(-1, 2)
    a = Xg
    L = len(Ws)
    fracs = {}
    for i in range(L - 1):
        z = a @ Ws[i].T + bs[i]
        fracs[f"layer{i}"] = [float(f) for f in ((z > 0).mean(axis=0))]
        a = np.maximum(z, 0.0)
    return fracs


# ------------------------------------------------------------------- run --

def analyze_net(name, sizes, Ws, bs, acc):
    net = to_fraction_net(sizes, Ws, bs)
    levels, _ = levelwise_dadd(net)
    fb, mb = brute_counts(net)
    return {
        "config": name, "sizes": list(sizes), "train_acc": acc,
        "levels": levels,
        "brute_full_patterns": fb, "brute_distinct_maps": mb,
        "levelwise_full_joints": levels[-1]["feasible_joints_F"] if levels else None,
        "levelwise_terminal_states": levels[-1]["states_exact_S"] if levels else None,
        "PR2c_check_terminal_states_equal_brute_maps": bool(
            levels and levels[-1]["states_exact_S"] == mb),
        "conflation_note": ("F_H equals brute full-pattern count only when "
                            "no two feasible full patterns pass through the "
                            "same last-level joint (i.e., no merging); "
                            "terminal states must always equal brute maps."),
        "saturation": saturation_numpy(Ws, bs),
    }


def main():
    archs = [[2, 5, 5, 1], [2, 6, 6, 1], [2, 8, 4, 1], [2, 6, 3, 3, 1]]
    seeds = [0, 1]
    runs = []
    for arch in archs:
        for seed in seeds:
            # random control (untrained)
            net = rp.Net.random(arch, seed)
            WsF = [np.array([[float(x) for x in row] for row in W])
                   for W, _ in net.layers]
            bsF = [np.array([float(x) for x in b]) for _, b in net.layers]
            runs.append(analyze_net(f"random-{arch}-seed{seed}", arch, WsF, bsF, None))
            print(f"[done] random-{arch}-seed{seed}", flush=True)
            # trained nets
            for task in ("xor4", "circle"):
                X, y = make_task(task, seed=seed)
                Ws, bs, acc = train_mlp(arch, X, y, seed=seed)
                runs.append(analyze_net(f"{task}-{arch}-seed{seed}", arch, Ws, bs, acc))
                print(f"[done] {task}-{arch}-seed{seed} acc={acc:.3f}", flush=True)
    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"runs": runs}, f, indent=1, default=str)
    print("[saved] results/results.json")


if __name__ == "__main__":
    main()
