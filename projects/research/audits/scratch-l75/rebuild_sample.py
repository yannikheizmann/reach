#!/usr/bin/env python3
# lambda75 item (iv): independent recomputation of H-D (i) W <= |Q_H|,
# (ii) cells_s <= 1 + k_s + C(k_s,2), (iii) P <= sum_s cells_s on a SAMPLE
# of survivors. Nets are REGENERATED deterministically (registered seeds),
# reps rebuilt with the frozen machinery, but |Q_H| and k_s are derived by
# MY OWN masked-form loop (not census.py's q_h_count / pattern_census).
# Also cross-checks rebuilt W,P,R,sum_c against the stored run-3 JSON.
import json, os, sys, time
from fractions import Fraction as F
from math import comb

HERE = os.path.dirname(os.path.abspath("audits/scratch-l75"))
ROOT = "/Users/yannikheizmann/github/research"
E18 = os.path.join(ROOT, "experiments", "exp-018-exact-rep-efficiency")

def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

R = _load("reps", os.path.join(E18, "reps.py"))
rp = R.rp
tropics = R.tropics
e2b = R.e2b
e4 = R.e4
Frac = F

ARCHS = [[2, 2, 3, 1], [2, 3, 2, 1], [2, 4, 2, 1]]
TASKS = ["pwl3", "xor4", "fold", "bump"]

def train_mlp(sizes, X, y, seed, epochs=400, lr=0.1, mu=0.9):
    import numpy as np
    rng = np.random.default_rng(seed)
    L = len(sizes) - 1
    Ws = [rng.normal(0.0, 0.8, size=(sizes[i + 1], sizes[i])) for i in range(L)]
    bs = [rng.normal(0.0, 0.5, size=sizes[i + 1]) for i in range(L)]
    vWs = [np.zeros_like(W) for W in Ws]; vbs = [np.zeros_like(b) for b in bs]
    n = X.shape[0]
    for _ in range(epochs):
        acts = [X]
        for i in range(L):
            z = acts[-1] @ Ws[i].T + bs[i]
            acts.append(z if i == L - 1 else np.maximum(z, 0.0))
        out = acts[-1]
        delta = 2.0 * (out - y.reshape(-1, 1)) / n
        gW = [None] * L; gb = [None] * L
        for i in range(L - 1, -1, -1):
            gW[i] = delta.T @ acts[i]; gb[i] = delta.sum(axis=0)
            if i > 0:
                delta = (delta @ Ws[i]) * (acts[i] > 0.0)
        for i in range(L):
            vWs[i] = mu * vWs[i] - lr * gW[i]
            vbs[i] = mu * vbs[i] - lr * gb[i]
            Ws[i] += vWs[i]; bs[i] += vbs[i]
    return Ws, bs

def teacher(name, X):
    import numpy as np
    x1, x2 = X[:, 0], X[:, 1]
    if name == "pwl3":
        return np.maximum(x1 + 1.0, 0.0) - np.maximum(x1 - 1.0, 0.0) + x2 / 2.0
    if name == "xor4":
        return ((X[:, 0] * X[:, 1]) > 0).astype(np.float64)
    if name == "fold":
        return np.abs(X[:, 0]) - X[:, 1] / 2.0
    return 1.0 / (1.0 + X[:, 0] ** 2 + X[:, 1] ** 2)

def rat(v):
    x = F(float(v)) * 256 + F(1, 2)
    return F(int(x // 1), 1) / 256

def rationalized(sizes, Ws, bs):
    return rp.Net(list(sizes),
                  [([[rat(x) for x in row] for row in W],
                    [rat(x) for x in b]) for W, b in zip(Ws, bs)])

def random_net(sizes, seed):
    import numpy as np
    rng = np.random.default_rng(seed)
    layers = []
    for i in range(len(sizes) - 1):
        fin = sizes[i]; W, b = [], []
        for _ in range(sizes[i + 1]):
            row = []
            for _ in range(fin):
                k = int(rng.integers(1, 65)); sgn = 2 * int(rng.integers(0, 2)) - 1
                row.append(F(sgn * k, 64 * fin))
            W.append(row)
            k = int(rng.integers(1, 65)); sgn = 2 * int(rng.integers(0, 2)) - 1
            b.append(F(sgn * k, 64))
        layers.append((W, b))
    return rp.Net(list(sizes), layers)

# ---- MY OWN |Q_H| (independent of census.q_h_count) --------------------
def my_q_h(net):
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    h1, h2 = net.sizes[1], net.sizes[2]
    lines = set()
    for i in range(h1):
        lines.add(R.canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    for bits in range(2 ** h1):                     # ALL parent states
        s = [(bits >> i) & 1 for i in range(h1)]    # s[i] = gate i active?
        for j in range(h2):                         # masked form of unit j
            r = [F(0), F(0)]; bb = F(b2[j])
            for i in range(h1):
                if s[i]:
                    r[0] += F(W2[j][i]) * F(W1[i][0])
                    r[1] += F(W2[j][i]) * F(W1[i][1])
                    bb += F(W2[j][i]) * F(b1[i])
            if r[0] == 0 and r[1] == 0:
                continue
            lines.add(R.canonical_line(r[0], r[1], bb))
    return len(lines)

# ---- per-parent k_s (distinct nonzero live masked forms) and cells_s ---
def per_parent_kc(net):
    W2, b2 = net.layers[1]
    outw = tropics.net_outw(net)
    live = [j for j in range(net.sizes[2]) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    forms_all = tropics.masked_forms_direct(net)
    sigma1 = tropics.net_sigma1(net)
    big, M = tropics.certified_box(net)
    out = {}
    for s in sorted(forms_all.keys()):
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue                                # not full-dim parent
        forms = forms_all[s]
        # MY k_s: distinct nonzero masked forms among live units at s
        ks = set()
        for j in live:
            (r, bb) = forms[j]
            if r[0] == 0 and r[1] == 0:
                continue
            ks.add((F(r[0]), F(r[1]), F(bb)))
        cells, _ = tropics.subset_cells(forms, live, wF, cons1)
        out[s] = (len(ks), len(cells))
    return out

J = json.load(open(os.path.join(
    ROOT, "experiments/exp-024-trained-net-scale-probe",
    "results", "results-run3.json")))

SAMPLE_TRAINED = ["pwl3-a0-s1", "pwl3-a0-s2", "fold-a0-s0",
                  "bump-a0-s0", "xor4-a0-s0", "pwl3-a1-s0", "bump-a2-s0"]
SAMPLE_RANDOM = ["rnd-a0-s0", "rnd-a0-s1", "rnd-a1-s2"]

print("sample: %d trained + %d random survivors" %
      (len(SAMPLE_TRAINED), len(SAMPLE_RANDOM)))
ok = True
for tag in SAMPLE_TRAINED + SAMPLE_RANDOM:
    stored = (J["trained"] if tag in J["trained"] else J["random"])[tag]
    sizes = ARCHS[int(tag.split("-a")[1][0])]
    if tag.startswith("rnd"):
        ai, si = int(tag[5]), int(tag[-1])
        net = random_net(sizes, 7000 + 10 * ai + si)
    else:
        task = tag.split("-")[0]
        ai, si = int(tag.split("-a")[1][0]), int(tag[-1])
        ti = TASKS.index(task)
        import numpy as np
        X = np.random.default_rng({"pwl3": 101, "xor4": 202,
                                   "fold": 303, "bump": 404}[task]
                                  ).uniform(-2.0, 2.0, (300, 2))
        y = teacher(task, X)
        Ws, bs = train_mlp(sizes, X, y, 1000 + 100 * ti + 10 * ai + si)
        net = rationalized(sizes, Ws, bs)
    rep = R.build(net)
    # dated correction (finding 100), replicated here for eval equivalence
    b3 = net.layers[2][1][0]
    if b3 != 0:
        rep["region"]["terms"] = [((t0, t1), tb + b3)
                                  for ((t0, t1), tb) in rep["region"]["terms"]]
    W = len(rep["region"]["walls"])
    P = rep["region"]["pieces"]
    qh = my_q_h(net)
    kc = per_parent_kc(net)
    hd1 = W <= qh
    hd2 = all(c <= 1 + k + comb(k, 2) for (k, c) in kc.values())
    hd3 = P <= sum(c for (k, c) in kc.values())
    match = (W == stored["W"] and P == stored["P"]
             and sum(c for (k, c) in kc.values()) == stored["sum_c"])
    fails = R.grid_check(net, rep, F(-2), F(2), F(4, 63))
    ok &= hd1 and hd2 and hd3 and match and not fails
    print(f"{tag}: W={W} |Q_H|={qh} (H-D-i {W<=qh}); "
          f"parents={len(kc)} H-D-ii ok={hd2} "
          f"(k,c per parent: {sorted(kc.values())}); "
          f"P={P} sum_cells={sum(c for k,c in kc.values())} "
          f"(H-D-iii {hd3}); repro-match={match}; grid_check "
          f"fails={len(fails)}")

print("\nALL SAMPLE CHECKS PASS:", ok)
