#!/usr/bin/env python3
"""λ96 probe 2: transfer-lemma arithmetic (hand case + cohort d* vs delta)
+ the lambda-92 detector screen on the full 45-net cohort + b3 != 0 census."""
import io, contextlib, importlib.util, time, json
from fractions import Fraction as F
from itertools import combinations, product
import numpy as np

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

cen = load("cen", "experiments/exp-024-trained-net-scale-probe/census.py")
e49 = load("e49", "experiments/exp-049-h016-separability-census/run_exp049.py")
R = cen.R
F_ = F

# ---- the transfer-lemma implementation exactly per prereg §2.3 ----
def eps_and_A(Ws, bs, lo, hi):
    """Per-net exact constants; Ws/bs = float64 arrays (exact dyadics)."""
    h1, h2 = len(Ws[0]), len(Ws[1])
    rho = F_(2 * hi) + F_(2 * hi)          # sup |x1|+|x2| = 2*hi*2? no:
    rho = F_(hi - lo) * 2                  # |x1| sup + |x2| sup = hi + hi
    eps1 = (rho + 1) / 512
    W1 = [[F_(float(x)) for x in r] for r in Ws[0]]
    b1 = [F_(float(x)) for x in bs[0]]
    A1 = []
    for j in range(h1):
        best = F_(0)
        for cx in (lo, hi):
            for cy in (lo, hi):
                v = W1[j][0] * cx + W1[j][1] * cy + b1[j]
                if v < 0: v = -v
                if v > best: best = v
        A1.append(best)
    W2 = [[F_(float(x)) for x in r] for r in Ws[1]]
    b2 = [F_(float(x)) for x in bs[1]]
    eps2_k, A2 = [], []
    for k in range(h2):
        s = F_(0)
        for j in range(h1):
            s += A1[j] + eps1
        e = s / 512 + eps1 * sum(abs(W2[k][j]) for j in range(h1)) + F_(1, 512)
        eps2_k.append(e)
        A2.append(sum(abs(W2[k][j]) * A1[j] for j in range(h1)) + abs(b2[k]))
    eps2 = max(eps2_k)
    W3 = [F_(float(x)) for x in Ws[2][0]]
    delta = sum(A2[k] + eps2 for k in range(h2)) / 512 \
        + eps2 * sum(abs(w) for w in W3) + F_(1, 512)
    return rho, eps1, A1, eps2_k, A2, eps2, delta

# ---- hand case: sizes [2,1,1,1], all weights dyadic off-grid ----
Ws = [np.array([[3/512, 5/512]]), np.array([[7/512]]), np.array([[11/512]])]
bs = [np.array([1/512]), np.array([0]), np.array([13/512])]
assert all(F_(float(x)) * 256 != F_(float(x)) * 256 // 1 for x in
           [3/512, 5/512, 1/512, 7/512, 11/512, 13/512])  # off-grid check
rho, e1, A1, e2k, A2, e2, dD = eps_and_A(Ws, bs, F_(-2), F_(2))
_, _, _, _, _, _, dW = eps_and_A(Ws, bs, F_(-4), F_(4))
# independent hand arithmetic (literal, no function reuse):
h_e1 = (4 + 1) / 512
h_A1 = F_(17, 512)
h_e2k = F_(22, 262144) + F_(35, 262144) + F_(1, 512)
h_A2 = F_(7 * 17, 262144)
h_e2 = h_e2k
h_dD = (h_A2 + h_e2) / 512 + h_e2 * F_(11, 512) + F_(1, 512)
h_e1w = (8 + 1) / 512
h_A1w = F_(33, 512)
h_e2kw = F_(42, 262144) + F_(63, 262144) + F_(1, 512)
h_A2w = F_(7 * 33, 262144)
h_dW = (h_A2w + h_e2kw) / 512 + h_e2kw * F_(11, 512) + F_(1, 512)
print("hand case: rho", rho, "eps1", e1, "A1", A1)
print("  e2k", e2k, "A2", A2, "e2", e2)
print("  dD impl", dD, "== hand", h_dD, ":", dD == h_dD)
print("  dW impl", dW, "== hand", h_dW, ":", dW == h_dW)
# my pre-computed literal expectations from the report:
print("  dD == 269091/134217728:", dD == F_(269091, 134217728))
print("  dW == 269779/134217728:", dW == F_(269779, 134217728))
# brute-force corroboration on a fine grid inside D:
sizes = [2, 1, 1, 1]
nf = cen.net_from_float(sizes, Ws, bs)
nr = cen.rationalized_net(sizes, Ws, bs)
G = [F_(-2) + F_(4 * i, 63) for i in range(64)]
t0 = time.time()
dsup = max(abs(R.net_eval(nr, (a, b)) - R.net_eval(nf, (a, b)))
           for a in G for b in G)
print("  brute |f_rat - f_float| on 64x64 grid:", dsup, "<= dD:", dsup <= dD)

# ---- cohort d* probe (2 trained + 1 random) ----
d24 = json.load(open("experiments/exp-024-trained-net-scale-probe/results/results-run3.json"))
def cohort_net(tag):
    task = tag.split("-")[0]; ai = int(tag.split("-a")[1][0]); si = int(tag.split("-s")[1])
    ti = cen.TASKS.index(task); sizes = cen.ARCHS[ai]
    X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
    Ws, bs = cen.train_mlp(sizes, X, y, 1000 + 100 * ti + 10 * ai + si)
    return sizes, Ws, bs, cen.rationalized_net(sizes, Ws, bs)

for tag in ["bump-a0-s0", "pwl3-a0-s0"]:
    sizes, Ws, bs, net = cohort_net(tag)
    t0 = time.time()
    nf = cen.net_from_float(sizes, Ws, bs)
    dst = max(abs(R.net_eval(net, (a, b)) - R.net_eval(nf, (a, b)))
              for a in cen.GRID for b in cen.GRID)
    _, _, _, _, _, _, dD = eps_and_A(Ws, bs, F_(-2), F_(2))
    _, _, _, _, _, _, dW = eps_and_A(Ws, bs, F_(-4), F_(4))
    fr = d24["trained"][tag]
    print(f"{tag}: d* = {dst} (float {float(dst):.6f}) <= dD {float(dD):.6f} : {dst <= dD}"
          f" ; <= 1/16 : {dst <= F_(1,16)} ; frozen drift_f {fr['drift_f']:.6f}"
          f" ; dW float {float(dW):.6f} ; time {time.time()-t0:.2f}s")

# ---- b3 != 0 census over all 36 trained ----
nz = 0
b3s = []
for ti, task in enumerate(cen.TASKS):
    X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
    for ai, sizes in enumerate(cen.ARCHS):
        for si in range(3):
            Ws, bs = cen.train_mlp(sizes, X, y, 1000 + 100*ti + 10*ai + si)
            net = cen.rationalized_net(sizes, Ws, bs)
            b3 = net.layers[2][1][0]
            if b3 != 0: nz += 1
            b3s.append(f"{task}-a{ai}-s{si}:{b3}")
print("trained nets with b3 != 0:", nz, "/ 36")

# ---- lambda-92 detector screen (per detector-screen-45.py logic) ----
def prop_ratio(t1, t2):
    lams = set()
    for a, b in zip(t1, t2):
        if a == 0:
            if b != 0: return None
            continue
        if b == 0: return None
        lams.add(b / a)
    return lams.pop() if len(lams) == 1 else None

def net_params(net):
    (W1, b1), (W2, b2), ([outw], _) = net.layers
    return ([[F_(x) for x in r] for r in W1], [F_(x) for x in b1],
            [[F_(x) for x in r] for r in W2], [F_(x) for x in b2],
            [F_(x) for x in outw])

def masked_forms(W1, b1, W2, b2, s):
    forms = []
    for j in range(len(W2)):
        r0 = r1 = bb = F_(0)
        for i in range(len(W1)):
            if s[i] == 1:
                w = W2[j][i]
                r0 += w * W1[i][0]; r1 += w * W1[i][1]; bb += w * b1[i]
        forms.append((r0, r1, bb + b2[j]))
    return forms

def detect(net):
    W1, b1, W2, b2, outw = net_params(net)
    n1, n2 = len(W1), len(W2)
    rec = {"rb2": [], "lvl1": []}
    for s in product((0, 1), repeat=n1):
        fs = masked_forms(W1, b1, W2, b2, s)
        for j, k in combinations(range(n2), 2):
            fj, fk = fs[j], fs[k]
            if (fj[0], fj[1]) == (0, 0) or (fk[0], fk[1]) == (0, 0): continue
            if outw[j] == 0 or outw[k] == 0: continue
            lam = prop_ratio(fj, fk)
            if lam is not None and lam != 1:
                cs = [(outw[j], F_(1)), (outw[k], lam)]
                A = sum(w * c for (w, c) in cs if c > 0)
                B = sum(w * c for (w, c) in cs if c < 0)
                rec["rb2"].append({"s": s, "pair": (j, k), "lam": str(lam), "AeqB": A == B})
    rows = [(F_(W1[i][0]), F_(W1[i][1]), F_(b1[i])) for i in range(n1)]
    for i, k in combinations(range(n1), 2):
        ri, rk = rows[i], rows[k]
        if all(x == 0 for x in ri) or all(x == 0 for x in rk):
            rec["lvl1"].append({"pair": (i, k), "type": "P2b-zero-row"}); continue
        if (ri[0], ri[1]) == (0, 0) or (rk[0], rk[1]) == (0, 0): continue
        kap = prop_ratio(ri, rk)
        if kap is not None:
            rec["lvl1"].append({"pair": (i, k), "type": f"P2a kappa={kap}"})
    return rec

flagged = {}
t0 = time.time()
n = 0
for ti, task in enumerate(cen.TASKS):
    X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
    for ai, sizes in enumerate(cen.ARCHS):
        for si in range(3):
            Ws, bs = cen.train_mlp(sizes, X, y, 1000 + 100*ti + 10*ai + si)
            net = cen.rationalized_net(sizes, Ws, bs)
            n += 1
            r = detect(net)
            if r["rb2"] or r["lvl1"]: flagged[f"{task}-a{ai}-s{si}"] = r
for ai, sizes in enumerate(cen.ARCHS):
    for si in range(3):
        net = cen.random_net(sizes, 7000 + 10*ai + si)
        n += 1
        r = detect(net)
        if r["rb2"] or r["lvl1"]: flagged[f"rnd-a{ai}-s{si}"] = r
print(f"detector screen: {n} nets, flagged {len(flagged)} -> {sorted(flagged)} ({time.time()-t0:.1f}s)")
for k, v in sorted(flagged.items()):
    print("  ", k, json.dumps(v, default=str)[:300])
