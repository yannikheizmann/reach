#!/usr/bin/env python3
"""Exp-003: gauge-canonicity of the box-DADD (H001 C1). See README.md for
pre-registered predictions. Exact arithmetic throughout.

Two same-function parameterization families are tested for DADD isomorphism:
(G) gauge transforms (rescaling + within-layer permutation; covariance
    proved), (D) box-dead layer-1 unit perturbations (non-gauge; invariance
    proved). Any exact mismatch falsifies the corresponding lemma.
"""

import importlib.util
import json
import os
import random
import time
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.normpath(os.path.join(HERE, "..", "pilot-001-exact-region-representation"))
EXPB = os.path.normpath(os.path.join(HERE, "..", "exp-002b-trained-state-merging"))

spec = importlib.util.spec_from_file_location("run_pilot", os.path.join(PILOT, "run_pilot.py"))
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

spec2 = importlib.util.spec_from_file_location("run_exp002b", os.path.join(EXPB, "run_exp002b.py"))
e2b = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(e2b)


# ------------------------------------------------------------- transforms --

def gauge_transform(net, seed):
    """Sample gauge (lambda>0, permutation) per hidden layer; build N'.
    Returns (net2, lams, perms) with perms[h][j] = new position of old unit j
    in hidden layer h+1 (0-based h indexing hidden layer h+1)."""
    rng = random.Random(seed)
    H = len(net.layers) - 1
    lams, perms = [], []
    for h in range(H):
        w = net.sizes[h + 1]
        lams.append([Fraction(rng.uniform(0.2, 5.0)) for _ in range(w)])
        p = list(range(w))
        rng.shuffle(p)
        perms.append(p)
    layers2 = []
    for idx, (W, b) in enumerate(net.layers):
        n_in, n_out = len(W[0]), len(W)
        # column map (undo previous hidden layer's gauge): idx > 0
        newW = [[Fraction(0)] * n_in for _ in range(n_out)]
        for i in range(n_out):
            if idx > 0:
                lp, pp = lams[idx - 1], perms[idx - 1]
                for j in range(n_in):
                    newW[i][pp[j]] = W[i][j] / lp[j]
            else:
                newW[i] = list(W[i])
        newb = list(b)
        # row map (apply this hidden layer's gauge): idx < H
        if idx < H:
            lc, pc = lams[idx], perms[idx]
            tmpW = [None] * n_out
            tmpb = [Fraction(0)] * n_out
            for j in range(n_out):
                tmpW[pc[j]] = [lc[j] * x for x in newW[j]]
                tmpb[pc[j]] = lc[j] * newb[j]
            newW, newb = tmpW, tmpb
        layers2.append((newW, newb))
    return rp.Net(list(net.sizes), layers2), lams, perms


def box_dead_candidates(net):
    """Layer-1 units (0, j) whose form is < 0 on the whole box (corner test)."""
    W, b = net.layers[0]
    out = []
    for j in range(len(W)):
        vals = [sum(W[j][k] * cx[k] for k in range(2)) + b[j]
                for cx in product((rp.BOX[0], rp.BOX[1]), repeat=2)]
        if max(vals) < 0:
            out.append(j)
    return out


def boxdead_perturb(net, j, seed):
    """Replace box-dead unit (0, j)'s (w, b) with another box-dead (w', b')."""
    rng = random.Random(seed)
    d = net.sizes[0]
    wp = [Fraction(rng.uniform(-0.5, 0.5)) for _ in range(d)]
    bp = -sum(abs(x) for x in wp) * rp.BOX[1] - Fraction(1)
    layers2 = []
    for idx, (W, b) in enumerate(net.layers):
        if idx == 0:
            W2 = [list(r) for r in W]
            b2 = list(b)
            W2[j] = list(wp)
            b2[j] = bp
            layers2.append((W2, b2))
        else:
            layers2.append(([list(r) for r in W], list(b)))
    return rp.Net(list(net.sizes), layers2)


# --------------------------------------------------------- DADD structure --

def build_dadd_full(net):
    """Full box-DADD: per level l (1..H+1): state keys, sigma objects,
    feasible joints (key, bits), transitions (key, bits) -> next key."""
    d = net.sizes[0]
    H = len(net.layers) - 1
    bcons = rp.box_constraints(d)
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    frontier = {e2b.state_key(sigma1): (sigma1, [[]])}
    levels = []
    for h in range(1, H + 1):
        w_h = net.sizes[h]
        nxt = {}
        joints = set()
        trans = {}
        for key, (sigma, cons_list) in frontier.items():
            for bits in product((0, 1), repeat=w_h):
                new_cons = e2b.unit_cons_from_state(sigma, bits)
                feas = [base for base in cons_list
                        if rp.feasible2d(base + new_cons + bcons)]
                if feas:
                    joints.add((key, bits))
                    sig2 = e2b.transition(net, h, sigma, bits)
                    k2 = e2b.state_key(sig2)
                    trans[(key, bits)] = k2
                    if k2 not in nxt:
                        nxt[k2] = (sig2, [])
                    for base in feas:
                        nxt[k2][1].append(base + new_cons)
        levels.append({
            "level": h,
            "states": set(frontier.keys()),
            "sigmas": {k: v[0] for k, v in frontier.items()},
            "joints": joints,
            "trans": trans,
        })
        frontier = nxt
    levels.append({
        "level": H + 1,
        "states": set(frontier.keys()),
        "sigmas": {k: v[0] for k, v in frontier.items()},
        "joints": set(),
        "trans": {},
    })
    return levels


def apply_gauge(sigma, lam, perm_inv):
    """phi_h(sigma): new row i = lam[perm_inv[i]] * old row perm_inv[i]."""
    M, v = sigma
    n = len(M)
    newM = [[lam[perm_inv[i]] * M[perm_inv[i]][k] for k in range(len(M[0]))]
            for i in range(n)]
    newv = [lam[perm_inv[i]] * v[perm_inv[i]] for i in range(n)]
    return (newM, newv)


def permute_bits(bits, perm):
    out = [0] * len(bits)
    for j, bj in enumerate(bits):
        out[perm[j]] = bj
    return tuple(out)


# ------------------------------------------------------------------ checks --

def func_equal_sample(net, net2, n=200, seed=777):
    rng = random.Random(seed)
    lo, hi = float(rp.BOX[0]), float(rp.BOX[1])
    for _ in range(n):
        x = (Fraction(rng.uniform(lo, hi)), Fraction(rng.uniform(lo, hi)))
        f1, _ = rp.forward(net, x)
        f2, _ = rp.forward(net2, x)
        if f1[0] != f2[0]:
            return False
    return True


def check_gauge(net, net2, lams, perms):
    """Return (ok, detail) comparing DADD(net) to DADD(net2) via G1."""
    A = build_dadd_full(net)
    B = build_dadd_full(net2)
    if len(A) != len(B):
        return False, "level count mismatch"
    for l_idx in range(len(A) - 1):  # levels 1..H (0-based l_idx = level-1)
        h = l_idx + 1
        lam, perm = lams[l_idx], perms[l_idx]
        perm_inv = [0] * len(perm)
        for j, pj in enumerate(perm):
            perm_inv[pj] = j
        # states
        mapped = {e2b.state_key(apply_gauge(sig, lam, perm_inv))
                  for sig in A[l_idx]["sigmas"].values()}
        if mapped != B[l_idx]["states"]:
            return False, f"states mismatch at level {h}"
        # joints
        mapped_j = set()
        for (key, bits) in A[l_idx]["joints"]:
            sig = A[l_idx]["sigmas"][key]
            mk = e2b.state_key(apply_gauge(sig, lam, perm_inv))
            mapped_j.add((mk, permute_bits(bits, perm)))
        if mapped_j != B[l_idx]["joints"]:
            return False, f"joints mismatch at level {h}"
        # transitions commute
        for (key, bits), k2 in A[l_idx]["trans"].items():
            sig = A[l_idx]["sigmas"][key]
            mk = e2b.state_key(apply_gauge(sig, lam, perm_inv))
            mbits = permute_bits(bits, perm)
            k2p = B[l_idx]["trans"].get((mk, mbits))
            if k2p is None:
                return False, f"missing transition at level {h}"
            sig_next = A[l_idx + 1]["sigmas"][k2]
            if l_idx + 1 < len(lams):
                lam2, perm2 = lams[l_idx + 1], perms[l_idx + 1]
                pinv2 = [0] * len(perm2)
                for j, pj in enumerate(perm2):
                    pinv2[pj] = j
                want = e2b.state_key(apply_gauge(sig_next, lam2, pinv2))
            else:
                want = e2b.state_key(sig_next)  # terminal: identity
            if k2p != want:
                return False, f"transition non-commutativity at level {h}"
    # terminal states exactly equal
    if A[-1]["states"] != B[-1]["states"]:
        return False, "terminal state sets differ"
    return True, "all levels correspond; terminals exactly equal"


def check_boxdead(net, net2, dead_j):
    """Return (ok, detail) comparing DADD(net) to DADD(net2) via D1.
    Expected: levels >= 2 exactly equal; level-1 joints identical bit-sets
    with bit dead_j == 0; transitions at level 1 lead to equal states."""
    A = build_dadd_full(net)
    B = build_dadd_full(net2)
    for l_idx in range(1, len(A)):  # levels 2..H+1 exactly equal
        if A[l_idx]["states"] != B[l_idx]["states"]:
            return False, f"level {l_idx+1} state sets differ"
        if A[l_idx]["joints"] != B[l_idx]["joints"]:
            return False, f"level {l_idx+1} joints differ"
        if A[l_idx]["trans"] != B[l_idx]["trans"]:
            return False, f"level {l_idx+1} transitions differ"
    # level 1: same single state slot; joints must have identical bit tuples
    bits_A = {bits for (_, bits) in A[0]["joints"]}
    bits_B = {bits for (_, bits) in B[0]["joints"]}
    if bits_A != bits_B:
        return False, "level-1 joint bit-sets differ"
    if any(bits[dead_j] != 0 for bits in bits_A):
        return False, f"level-1 joint with dead bit 1 found"
    for (key, bits), k2 in A[0]["trans"].items():
        k2p = B[0]["trans"].get((list(B[0]["states"])[0], bits))
        if k2p is None or k2p != k2:
            return False, "level-1 transition correspondence differs"
    return True, "levels>=2 exactly equal; level-1 joints consistent"


# --------------------------------------------------------------------- run --

def custom_boxdead_net():
    W1 = [[Fraction(1), Fraction(0)], [Fraction(-1), Fraction(0)],
          [Fraction(1, 2), Fraction(1, 2)]]
    b1 = [Fraction(0), Fraction(0), Fraction(-5)]
    W2 = [[Fraction(1), Fraction(1), Fraction(1)], [Fraction(0), Fraction(-1), Fraction(1)]]
    b2 = [Fraction(0), Fraction(1)]
    W3 = [[Fraction(1), Fraction(-1)]]
    b3 = [Fraction(0)]
    return rp.Net([2, 3, 2, 1], [(W1, b1), (W2, b2), (W3, b3)])


def main():
    bases = []
    bases.append(("random-[2,6,6,1]-s0", rp.Net.random([2, 6, 6, 1], 0)))
    bases.append(("random-[2,6,3,3,1]-s1", rp.Net.random([2, 6, 3, 3, 1], 1)))
    for task, arch, seed in [("xor4", [2, 6, 6, 1], 0), ("circle", [2, 6, 6, 1], 0),
                             ("xor4", [2, 6, 3, 3, 1], 0), ("circle", [2, 6, 3, 3, 1], 1)]:
        X, y = e2b.make_task(task, seed=seed)
        Ws, bs, acc = e2b.train_mlp(arch, X, y, seed=seed)
        bases.append((f"{task}-{arch}-s{seed}(acc={acc:.2f})",
                      e2b.to_fraction_net(arch, Ws, bs)))
    bases.append(("custom-boxdead", custom_boxdead_net()))
    bases.append(("degenerate", rp.degenerate_net()))

    results = []
    for name, net in bases:
        # (G) gauge draws
        for draw in range(3):
            net2, lams, perms = gauge_transform(net, seed=1000 + draw)
            fe = func_equal_sample(net, net2)
            ok, detail = check_gauge(net, net2, lams, perms)
            results.append({"net": name, "kind": "gauge", "draw": draw,
                            "func_equal_sample": fe,
                            "isomorphic": ok, "detail": detail})
            print(f"[done] {name} gauge#{draw}: iso={ok} fe={fe} ({detail})", flush=True)
        # (D) box-dead perturbations
        cands = box_dead_candidates(net)
        if not cands:
            results.append({"net": name, "kind": "boxdead", "draw": None,
                            "func_equal_sample": None, "isomorphic": None,
                            "detail": "no box-dead layer-1 unit"})
            print(f"[skip] {name}: no box-dead layer-1 unit", flush=True)
        for draw, j in enumerate(cands[:2]):
            net2 = boxdead_perturb(net, j, seed=2000 + draw)
            fe = func_equal_sample(net, net2)
            ok, detail = check_boxdead(net, net2, j)
            results.append({"net": name, "kind": "boxdead", "draw": draw,
                            "dead_unit": j, "func_equal_sample": fe,
                            "isomorphic": ok, "detail": detail})
            print(f"[done] {name} boxdead#{draw}(unit {j}): iso={ok} fe={fe} ({detail})", flush=True)

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "runs": results}, f, indent=1, default=str)
    n_g = [r for r in results if r["kind"] == "gauge"]
    n_d = [r for r in results if r["kind"] == "boxdead" and r["isomorphic"] is not None]
    print(f"[saved] results/results.json "
          f"(gauge: {sum(r['isomorphic'] and r['func_equal_sample'] for r in n_g)}/{len(n_g)} ok; "
          f"boxdead: {sum(r['isomorphic'] and r['func_equal_sample'] for r in n_d)}/{len(n_d)} ok)")


if __name__ == "__main__":
    main()
