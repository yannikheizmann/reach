#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-P4 VAE-latent predictor lane (frozen prereg:
audits/wp-p4-vae-latent/skeleton.md, commit d0cfe47 + the dated
pre-run correction b630b12, BEFORE this run). Implements the smoke
battery (R-null reproduction of row zero 45x11, instrument HC
re-verification, hand cases HC-V1..V4, R-corrupt, R-float, C-const
classification, R-train-det, M-eq, loader P1-P4, R-det) then the
registered run (corpus rebuild via the frozen imported census.py,
52 seeded VAE trainings: 12 cells x 4 variants K=3 + 4 corpus
variants K=22 padded, rationalization census.rat/q_8, 8 registered
columns vc/vs x lin/mlp x d{1,2} + VL-0 zero-latent control,
residual sweep b=0..8 with certified error via the imported WP-H
overlay-vertex instrument, byte accounting C_dec/K + C_z +
per-layer residual entropy, frozen bars BAR-1/BAR-2/BAR-S at
eps <= 1/16 with 1/256 context, collision + K* ledgers). ONE
process; the registered run proceeds only if the battery passes.
Floats appear ONLY in VAE training (deployed objects rationalized
before any value path), entropy log2 costs (cost-model reals),
display rounding; a float in a certified-value path raises
(declared guard). Exit 0 pass, 1 registered FAIL, 2 crash."""

import copy
import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction
from math import gcd

import numpy as np

SMOKE_ONLY = "--smoke-only" in sys.argv

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WPH_DIR = os.path.join(ROOT, "audits", "wp-harness-protocol")
F = Fraction

N_CHECKS = [0]
FAILS = []
E0_PAIRS = [0]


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


# ---- the frozen WP-H harness, imported (never re-transcribed) ----------
WPH = _load("wph_executor_module", os.path.join(WPH_DIR, "executor.py"))
CEN = WPH.CEN
rp = CEN.rp
R = CEN.R
build_ipnet = WPH.build_ipnet
certified_error = WPH.certified_error
q_b = WPH.q_b
quantize_layers = WPH.quantize_layers
entropy_accounting = WPH.entropy_accounting
eval_int = WPH.eval_int
net_params = WPH.net_params
grid_point_num = WPH.grid_point_num

ROW_ZERO = json.load(open(os.path.join(WPH_DIR, "results-wph.json")))

SWEEP_TR = list(range(0, 9))       # trained b = 0..8 (b=8 identity)
SWEEP_RND = list(range(0, 11))     # random controls (context only)
GATE16, GATE256 = F(1, 16), F(1, 256)
TASKS4 = ("pwl3", "xor4", "fold", "bump")
TAG_ORDER = [f"{t}-a{a}-s{s}" for t in TASKS4
             for a in range(3) for s in range(3)]
CELLS = [(t, a) for t in TASKS4 for a in range(3)]
VARIANTS = [("lin", 1), ("lin", 2), ("mlp", 1), ("mlp", 2)]
COLNAMES = ["vc-lin1", "vc-lin2", "vc-mlp1", "vc-mlp2",
            "vs-lin1", "vs-lin2", "vs-mlp1", "vs-mlp2"]
EXPECT_CONST_TASK = {"bump": 5, "pwl3": 4, "fold": 2, "xor4": 3}
SIGMA = 0.25          # declared VAE reparameterization noise (training)
BETA = 1e-4           # declared KL weight
STEPS = 500           # declared Adam steps
LR = 0.05             # declared Adam lr
HID = 4               # declared mlp decoder hidden width
DPMAX = 25            # corpus-scope padded weight-vector dim
SUBSET4 = ["pwl3-a0-s0", "xor4-a1-s2", "fold-a2-s0", "bump-a1-s1"]


# ---- value-path guards --------------------------------------------------

def _Fx(x):
    """Exact coercion; a float in a value path raises (RED-verified)."""
    if isinstance(x, float):
        raise TypeError(f"float in value path: {x!r}")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return F(x)
    raise TypeError(f"non-exact value: {x!r}")


# ---- weight-vector layout (WP-H stream order) ---------------------------

def flat_layers(layers):
    vec = []
    for (W, b) in layers:
        for row in W:
            vec.extend(_Fx(x) for x in row)
        vec.extend(_Fx(x) for x in b)
    return vec


def unflat_layers(vec, sizes):
    layers = []
    idx = 0
    for l in range(len(sizes) - 1):
        n_in, n_out = sizes[l], sizes[l + 1]
        W = []
        for _ in range(n_out):
            W.append(list(vec[idx:idx + n_in]))
            idx += n_in
        b = list(vec[idx:idx + n_out])
        idx += n_out
        layers.append((W, b))
    assert idx == len(vec)
    return layers


def layers_equal(la, lb):
    for (Wa, ba), (Wb, bb) in zip(la, lb):
        if len(Wa) != len(Wb) or len(ba) != len(bb):
            return False
        for ra, rb_ in zip(Wa, Wb):
            if len(ra) != len(rb_):
                return False
            for x, y in zip(ra, rb_):
                if _Fx(x) != _Fx(y):
                    return False
        for x, y in zip(ba, bb):
            if _Fx(x) != _Fx(y):
                return False
    return True


def net_vec25(net):
    v = [float(x) for x in flat_layers(net.layers)]
    return v + [0.0] * (DPMAX - len(v))


def zero_const_net(sizes, c):
    layers = []
    for l in range(len(sizes) - 1):
        n_in, n_out = sizes[l], sizes[l + 1]
        W = [[F(0)] * n_in for _ in range(n_out)]
        b = [F(0)] * n_out
        if l == len(sizes) - 2:
            b = [F(c)] * n_out
        layers.append((W, b))
    return rp.Net(list(sizes), layers)


# ---- ipnet cache ---------------------------------------------------------

IPNET_CACHE = {}


def ipnet_of(tag, net):
    if tag not in IPNET_CACHE:
        IPNET_CACHE[tag] = build_ipnet(net.sizes, net.layers)
    return IPNET_CACHE[tag]


# ---- VAE training (floats allowed HERE ONLY; seeded, declared) ----------

def scope_seed(tag, vi):
    return (sum(ord(ch) for ch in tag) * 1000 + vi * 7 + 13) % (2**31 - 1)


def float_decode(trd, Z):
    if trd["form"] == "lin":
        A, c = trd["theta"]
        return Z @ A.T + c
    D1, b1, D2, c = trd["theta"]
    h = np.maximum(Z @ D1 + b1, 0.0)
    return h @ D2 + c


def train_decoder(X, d, form, seed):
    """The declared farce: linear encoder mu = We(x - xbar); sample z =
    mu + SIGMA*eps (seeded); decoder lin/mlp; loss = recon + BETA*KL;
    Adam(LR, STEPS). Returns float arrays; deployed objects are
    rationalized separately (never these floats)."""
    n, D = X.shape
    rng = np.random.RandomState(seed)
    xbar = X.mean(axis=0)
    We = rng.normal(0.0, 0.1 / math.sqrt(D), size=(d, D))
    if form == "lin":
        A = rng.normal(0.0, 0.05, size=(D, d))
        theta = [A, xbar.copy()]
    else:
        D1 = rng.normal(0.0, 0.05, size=(d, HID))
        b1 = np.zeros(HID)
        D2 = rng.normal(0.0, 0.05, size=(HID, D))
        theta = [D1, b1, D2, xbar.copy()]
    mth = [np.zeros_like(t) for t in theta]
    vth = [np.zeros_like(t) for t in theta]
    mW, vW = np.zeros_like(We), np.zeros_like(We)
    Xc = X - xbar
    b1a, b1b = 0.9, 0.999
    for step in range(1, STEPS + 1):
        mu = Xc @ We.T
        eps = rng.standard_normal((n, d))
        z = mu + SIGMA * eps
        if form == "lin":
            A, c = theta
            y = z @ A.T + c
            gy = 2.0 * (y - X) / n
            grads = [gy.T @ z, gy.sum(axis=0)]
            gz = gy @ A
        else:
            D1, b1, D2, c = theta
            hpre = z @ D1 + b1
            h = np.maximum(hpre, 0.0)
            y = h @ D2 + c
            gy = 2.0 * (y - X) / n
            gD2 = h.T @ gy
            gc = gy.sum(axis=0)
            gh = (gy @ D2.T) * (hpre > 0.0)
            gb1 = gh.sum(axis=0)
            gD1 = z.T @ gh
            grads = [gD1, gb1, gD2, gc]
            gz = gh @ D1.T
        gmu = gz + (BETA / n) * mu
        gWe = gmu.T @ Xc
        for i, g in enumerate(grads):
            mth[i] = b1a * mth[i] + (1 - b1a) * g
            vth[i] = b1b * vth[i] + (1 - b1b) * (g * g)
            mh = mth[i] / (1 - b1a ** step)
            vh = vth[i] / (1 - b1b ** step)
            theta[i] = theta[i] - LR * mh / (np.sqrt(vh) + 1e-8)
        mW = b1a * mW + (1 - b1a) * gWe
        vW = b1b * vW + (1 - b1b) * (gWe * gWe)
        We = We - LR * (mW / (1 - b1a ** step)) / (
            np.sqrt(vW / (1 - b1b ** step)) + 1e-8)
    for t in [We] + theta:
        if not np.isfinite(t).all():
            raise RuntimeError("VAE training diverged (declared BLOCKER)")
    mu = Xc @ We.T
    y = float_decode({"form": form, "theta": theta}, mu)
    recon = float(((X - y) ** 2).sum() / n)
    if not np.isfinite(recon):
        raise RuntimeError("VAE recon not finite (declared BLOCKER)")
    return {"form": form, "d": d, "D": D, "We": We, "xbar": xbar,
            "theta": theta, "mus": mu, "recon_mse": recon, "seed": seed}


# ---- rationalization (census tie rule; exactness asserts) ---------------

def finalize_field(dec):
    if dec["form"] == "lin":
        tensors = [dec["A"], dec["c"]]
    else:
        tensors = [dec["D1"], dec["b1"], dec["D2"], dec["c"]]
    ks = []

    def walk(T):
        if isinstance(T, list):
            for x in T:
                walk(x)
        else:
            ks.append(int(T * 256))
    for T in tensors:
        walk(T)
    w = max(abs(k) for k in ks).bit_length() + 1
    assert all(abs(k) < (1 << (w - 1)) for k in ks)
    assert 1 <= w <= 32
    dec["ks"] = ks
    dec["n_params"] = len(ks)
    dec["w_dec"] = w
    dec["C_dec"] = 5 + len(ks) * w
    return dec


def rationalize(trd):
    form, d, D = trd["form"], trd["d"], trd["D"]

    def r_(v):
        p = CEN.rat(float(v))          # the registered tie rule
        assert (p * 256).denominator == 1
        return p
    dec = {"form": form, "d": d, "D": D}
    if form == "lin":
        A, c = trd["theta"]
        dec["A"] = [[r_(A[j][t]) for t in range(d)] for j in range(D)]
        dec["c"] = [r_(c[j]) for j in range(D)]
    else:
        D1, b1, D2, c = trd["theta"]
        H = len(b1)
        # DATED CODE FIX (2026-11-22, second slip of the same class):
        # dec_eval reads D1 as (H, d) and D2 as (D, H) — matching the
        # hand_mlp layout that passed the smoke battery — while float
        # theta holds D1 (d, H) and D2 (H, D); both reads are
        # transposed here. First two registered-run attempts crashed
        # at production start (crashes recorded in history); smoke was
        # unaffected (hand mlp decoders + lin-only R-train-det).
        dec["D1"] = [[r_(D1[u][t]) for u in range(d)] for t in range(H)]
        dec["b1"] = [r_(x) for x in b1]
        dec["D2"] = [[r_(D2[t][j]) for t in range(H)] for j in range(D)]
        dec["c"] = [r_(x) for x in c]
    return finalize_field(dec)


def latent_field(z_rats):
    ks = []
    for z in z_rats:
        k = int(z * 256)
        assert F(k, 256) == z
        ks.append(k)
    w = max(abs(k) for k in ks).bit_length() + 1
    assert all(abs(k) < (1 << (w - 1)) for k in ks)
    assert 1 <= w <= 32
    return 5 + len(ks) * w, w, ks


# ---- exact rationalized decoder evaluation ------------------------------

def dec_eval(dec, zs):
    d = dec["d"]
    for z in zs:
        _Fx(z)
    if dec["form"] == "lin":
        out = []
        for j in range(dec["D"]):
            s = _Fx(dec["c"][j])
            for t in range(d):
                s += _Fx(dec["A"][j][t]) * _Fx(zs[t])
            out.append(s)
        return out
    H = len(dec["b1"])
    hs = []
    for t in range(H):
        v = _Fx(dec["b1"][t])
        for u in range(d):
            v += _Fx(dec["D1"][t][u]) * _Fx(zs[u])
        hs.append(v if v > 0 else F(0))
    out = []
    for j in range(dec["D"]):
        s = _Fx(dec["c"][j])
        for t in range(H):
            s += _Fx(dec["D2"][j][t]) * hs[t]
        out.append(s)
    return out


def make_template(dec, zs, sizes):
    out = dec_eval(dec, zs)
    P = net_params(sizes)
    vec = []
    for v in out[:P]:
        t = q_b(v, 8)                  # q_8 the census tie rule
        assert (t * 256).denominator == 1
        vec.append(t)
    return unflat_layers(vec, sizes)


# ---- sweep (residual quantization + entropy + certified error) ----------

def sweep_net_column(tag, net, template_layers, share, C_z, sweep_bs, e0):
    A_ip = ipnet_of(tag, net)
    resid = []
    for (W, b), (TW, Tb) in zip(net.layers, template_layers):
        resid.append(([[ _Fx(x) - _Fx(y) for x, y in zip(row, trow)]
                      for row, trow in zip(W, TW)],
                      [_Fx(x) - _Fx(y) for x, y in zip(b, Tb)]))
    if e0:                              # trained-grid exactness (R-rat)
        for (W, b) in template_layers:
            for row in W:
                for v in row:
                    assert (v * 256).denominator == 1
            for v in b:
                assert (v * 256).denominator == 1
        for (W, b) in resid:
            for row in W:
                for v in row:
                    assert (v * 256).denominator == 1
            for v in b:
                assert (v * 256).denominator == 1
    vals = [abs(v) for (W, b) in resid for row in W for v in row]
    vals += [abs(v) for (W, b) in resid for v in b]
    radius = max(vals) if vals else F(0)
    sf = float(share)
    curve = []
    for b_ in sweep_bs:
        qres = quantize_layers(resid, b_)
        ent_bits, per_layer, raw_bits = entropy_accounting(qres, b_)
        cand = []
        for (TW, Tb), (QW, Qb) in zip(template_layers, qres):
            cand.append(([[ _Fx(a) + _Fx(x) for a, x in zip(r1, r2)]
                          for r1, r2 in zip(TW, QW)],
                         [_Fx(a) + _Fx(x) for a, x in zip(Tb, Qb)]))
        if e0 and b_ == 8:
            check(layers_equal(cand, net.layers),
                  f"R-E0' entrywise {tag} b=8")
            E0_PAIRS[0] += 1
        B_ip = build_ipnet(net.sizes, cand)
        err, arg = certified_error(A_ip, B_ip)
        if e0 and b_ == 8:
            check(err == 0, f"R-E0' scan {tag} b=8 err={err}")
        tb = sf + C_z + ent_bits
        curve.append({"b": b_, "raw_bits": raw_bits,
                      "raw_bytes": -(-raw_bits // 8),
                      "ent_bits": round(ent_bits, 6),
                      "ent_bytes": math.ceil(ent_bits / 8),
                      "per_layer": per_layer, "err": str(err),
                      "err_f": float(err), "argmax": arg,
                      "total_bits": round(tb, 4),
                      "total_bytes": int(math.ceil(tb / 8.0))})
    return curve, resid, radius


def resid_syms(resid_layers, b_):
    ql = quantize_layers(resid_layers, b_)
    syms = []
    for (W, b) in ql:
        for row in W:
            for x in row:
                t = x * (1 << b_)
                assert t.denominator == 1
                syms.append(int(t))
        for x in b:
            t = x * (1 << b_)
            assert t.denominator == 1
            syms.append(int(t))
    return syms


def extract_gates(rec):
    for key, gate in (("1_16", GATE16), ("1_256", GATE256)):
        best = bestb = bestent = None
        for c in rec["curve"]:
            if F(c["err"]) <= gate:
                if best is None or c["total_bytes"] < best:
                    best, bestb, bestent = (c["total_bytes"], c["b"],
                                            c["ent_bits"])
        rec[f"bytes_star_{key}"] = best
        rec[f"argmin_b_{key}"] = bestb
        rec[f"ent_bits_argmin_{key}"] = bestent


# ---- hand-case decoder constructors -------------------------------------

def hand_lin(D, d, A_ks, c_ks):
    dec = {"form": "lin", "d": d, "D": D,
           "A": [[F(A_ks[j][t], 256) for t in range(d)]
                 for j in range(D)],
           "c": [F(k, 256) for k in c_ks]}
    return finalize_field(dec)


def hand_mlp(D, d, D1_ks, b1_ks, D2_ks, c_ks):
    H = len(b1_ks)
    dec = {"form": "mlp", "d": d, "D": D,
           "D1": [[F(D1_ks[t][u], 256) for u in range(d)]
                  for t in range(H)],
           "b1": [F(k, 256) for k in b1_ks],
           "D2": [[F(D2_ks[j][t], 256) for t in range(H)]
                  for j in range(D)],
           "c": [F(k, 256) for k in c_ks]}
    return finalize_field(dec)


# ---- classification (C-const) -------------------------------------------

def classify(trained):
    const_tags, nc_tags = [], []
    for tag in TAG_ORDER:
        net = trained[tag]["net"]
        c = R.net_eval(net, (F(2), F(2)))
        Zc = zero_const_net(net.sizes, c)
        err, _ = certified_error(ipnet_of("cls-" + tag, net),
                                 build_ipnet(Zc.sizes, Zc.layers))
        (const_tags if err == 0 else nc_tags).append(tag)
    return {"const_tags": sorted(const_tags), "nc_tags": sorted(nc_tags)}


# ---- loader controls (copied from WP-H's discipline) --------------------

def loader_controls(frozen, trained, random):
    ft, fr = frozen["trained"], frozen["random"]
    check(set(trained.keys()) == set(ft.keys()), "P1a trained key set")
    check(set(random.keys()) == set(fr.keys()), "P1b random key set")
    for tag, rec in trained.items():
        check(rec["sizes"] == ft[tag]["sizes"], f"P2 {tag} sizes")
        check(rec["drift"] == ft[tag]["drift_f"], f"P3 {tag} drift")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b {tag} drift > 1/16")
        check(rec["mse"] == ft[tag]["final_mse"], f"P4 {tag} mse")
    for tag, rec in random.items():
        check(rec["sizes"] == fr[tag]["sizes"], f"P2r {tag} sizes")
        check(rec["drift"] == fr[tag]["drift_f"], f"P3r {tag} drift")
        check(rec["drift"] <= 1.0 / 16.0, f"P3br {tag} drift > 1/16")


# ---- smoke battery --------------------------------------------------------

def battery(corpus):
    frozen, trained, random = corpus
    res = {}

    # 1. R-null: T0 (template = 0) must reproduce row zero exactly
    n_rn = 0
    for pop, nets in (("trained", trained), ("random", random)):
        for tag in sorted(nets):
            net = nets[tag]["net"]
            tpl0 = zero_const_net(net.sizes, F(0)).layers
            curve, _, _ = sweep_net_column(
                "t0-" + pop + "-" + tag, net, tpl0, F(0), 0,
                SWEEP_RND, e0=False)
            rz = ROW_ZERO[pop][tag]["curve"]
            for b_ in range(11):
                check(curve[b_]["ent_bytes"] == rz[b_]["ent_bytes"],
                      f"R-null ent {pop}/{tag} b={b_}")
                check(curve[b_]["err"] == rz[b_]["err"],
                      f"R-null err {pop}/{tag} b={b_}")
            n_rn += 1
    res["r_null_nets"] = n_rn

    # 2. instrument re-verification (WP-H hand cases)
    A1, B1, A2, B2, B3 = WPH.hc_nets()
    e, _ = certified_error(ipnet_of("hc-A1", A1),
                           ipnet_of("hc-B1", B1))
    check(e == F(1), f"HC1 {e} != 1")
    e, _ = certified_error(ipnet_of("hc-A2", A2),
                           ipnet_of("hc-B2", B2))
    check(e == F(1, 4), f"HC2 {e} != 1/4")
    e, _ = certified_error(ipnet_of("hc-A2", A2),
                           ipnet_of("hc-B3", B3))
    check(e == F(0), f"HC3 {e} != 0")

    # 3. hand cases (skeleton par.6 pencil numbers, corrected)
    # HC-V1: memorization priced (lin d1, cell scope, K=3)
    dec1 = hand_lin(7, 1, [[0], [0], [0], [0], [0], [0], [256]], [0] * 7)
    check(dec1["C_dec"] == 145 and dec1["n_params"] == 14
          and dec1["w_dec"] == 10, f"HC-V1 field {dec1['C_dec']}")
    tgt1 = zero_const_net([2, 1, 1, 1], F(3, 4))
    C_z1, w_z1, ks1 = latent_field([F(3, 4)])
    check(C_z1 == 14 and w_z1 == 9 and ks1 == [192], "HC-V1 latent")
    tpl1 = make_template(dec1, [F(3, 4)], [2, 1, 1, 1])
    check(layers_equal(tpl1, tgt1.layers), "HC-V1 template != target")
    curve1, _, rad1 = sweep_net_column("hcv1", tgt1, tpl1, F(145, 3),
                                      C_z1, SWEEP_TR, e0=True)
    for c in curve1:
        check(c["err"] == "0" and c["ent_bits"] == 0.0
              and c["total_bytes"] == 8, f"HC-V1 b={c['b']}")
    check(rad1 == 0, "HC-V1 radius")

    # HC-V2: zero-latent mean template (K=1 declared)
    dec2 = hand_lin(7, 1, [[0]] * 7, [85, 85, 85, 128, 128, 128, 128])
    check(dec2["C_dec"] == 131 and dec2["n_params"] == 14
          and dec2["w_dec"] == 9, f"HC-V2 field {dec2['C_dec']}")
    tpl2 = make_template(dec2, [F(0)], [2, 1, 1, 1])
    curve2, resid2, _ = sweep_net_column("hcv2", A2, tpl2, F(131), 0,
                                         SWEEP_TR, e0=True)
    c1, c8 = curve2[1], curve2[8]
    check(F(c1["err"]) == F(215, 256), f"HC-V2 eps(1) {c1['err']}")
    check(round(c1["ent_bits"], 6) == 6.754888,
          f"HC-V2 ent(1) {c1['ent_bits']}")
    check(c1["total_bytes"] == 18, "HC-V2 total(1)")
    check(c8["err"] == "0"
          and round(c8["ent_bits"], 6) == 6.754888
          and c8["total_bytes"] == 18, "HC-V2 b=8")

    # HC-V3: mlp decoder, exact ReLU evaluation (H=2 hand net)
    dec3 = hand_mlp(7, 1, [[512], [-256]], [-128, 0],
                    [[0, 0]] * 6 + [[256, 256]], [0] * 7)
    check(dec3["C_dec"] == 280 and dec3["n_params"] == 25
          and dec3["w_dec"] == 11, f"HC-V3 field {dec3['C_dec']}")
    C_z3, _, _ = latent_field([F(1, 2)])
    check(C_z3 == 14, "HC-V3 latent")
    tgt3 = zero_const_net([2, 1, 1, 1], F(1, 2))
    tpl3 = make_template(dec3, [F(1, 2)], [2, 1, 1, 1])
    check(layers_equal(tpl3, tgt3.layers), "HC-V3 template != target")
    curve3, _, _ = sweep_net_column("hcv3", tgt3, tpl3, F(280), C_z3,
                                    SWEEP_TR, e0=True)
    for c in curve3:
        check(c["err"] == "0" and c["total_bytes"] == 37,
              f"HC-V3 b={c['b']}")

    # HC-V4: rationalization tie rules
    check(CEN.rat(1 / 512) == F(1, 256), "HC-V4a rat(1/512)")
    check(CEN.rat(-1 / 512) == 0, "HC-V4b rat(-1/512)")
    check(CEN.rat(3 / 1024) == F(1, 256), "HC-V4c rat(3/1024)")
    check(q_b(F(1, 2), 0) == 1 and q_b(F(-1, 2), 0) == 0
          and q_b(F(1, 3), 1) == F(1, 2), "HC-V4d q_b ties")

    # 4. R-corrupt (hand decoder): corrupted template MUST change results
    dec2c = hand_lin(7, 1, [[0]] * 7,
                     [101, 85, 85, 128, 128, 128, 128])
    tpl2c = make_template(dec2c, [F(0)], [2, 1, 1, 1])
    curve2c, resid2c, _ = sweep_net_column("hcv2c", A2, tpl2c, F(131),
                                           0, SWEEP_TR, e0=False)
    check(resid_syms(resid2, 8) != resid_syms(resid2c, 8),
          "R-corrupt: residual streams identical")
    check(curve2c[1]["err"] != curve2[1]["err"],
          "R-corrupt: eps(1) unchanged")

    # 5. R-float: floats MUST raise in value paths
    try:
        baddec = {"form": "lin", "d": 1, "D": 2,
                  "A": [[0.5], [0.0]], "c": [F(0), F(0)]}
        dec_eval(baddec, [F(1)])
        check(False, "R-float: float decoder param did not raise")
    except TypeError:
        check(True, "")
    try:
        dec_eval(dec2, [0.5])
        check(False, "R-float: float latent did not raise")
    except TypeError:
        check(True, "")
    try:
        WPH.canon_line(0.5, 1, 2)
        check(False, "R-float: canon_line float did not raise")
    except TypeError:
        check(True, "")

    # 6. C-const: certified classification (expected 14 / 22)
    cls = classify(trained)
    nc, cst = cls["nc_tags"], cls["const_tags"]
    check(len(nc) == 22, f"C-const: {len(nc)} nonconstant != 22")
    check(len(cst) == 14, f"C-const: {len(cst)} constant != 14")
    per_task = {}
    for t in cst:
        per_task[t.split("-")[0]] = per_task.get(t.split("-")[0], 0) + 1
    for k, v in EXPECT_CONST_TASK.items():
        check(per_task.get(k, 0) == v,
              f"C-const: task {k} {per_task.get(k, 0)} != {v}")
    check("bump-a0-s2" in cst, "C-const: cancellation specimen missing")
    check("fold-a1-s0" in nc, "C-const: fold-a1-s0 should be nonconstant")
    res["cls"] = cls

    # 7. R-train-det: seeded training deterministic
    X = np.array([net_vec25(trained[t]["net"]) for t in nc])
    ta = train_decoder(X, 2, "lin", scope_seed("corpus", 1))
    tb = train_decoder(X, 2, "lin", scope_seed("corpus", 1))
    same = all(np.array_equal(u, v) for u, v in
               zip([ta["We"]] + ta["theta"], [tb["We"]] + tb["theta"]))
    check(same, "R-train-det: training not deterministic")
    ra, rb = rationalize(ta), rationalize(tb)
    check(ra["ks"] == rb["ks"], "R-train-det: rationalized k differ")

    # 8. M-eq: integer path == reps.net_eval (pwl3-a0-s0, 64x64 grid)
    net = trained["pwl3-a0-s0"]["net"]
    ip = ipnet_of("pwl3-a0-s0", net)
    mism = 0
    for a in CEN.GRID:
        for b_ in CEN.GRID:
            got = F(eval_int(ip, grid_point_num(a), grid_point_num(b_), 63),
                    63 * ip["den_factor"])
            if got != R.net_eval(net, (a, b_)):
                mism += 1
    check(mism == 0, f"M-eq: {mism} mismatches")
    res["m_eq_mismatches"] = mism
    return res


# ---- the registered run ---------------------------------------------------

def compute_production(corpus, cls):
    frozen, trained, random = corpus
    nc_tags = cls["nc_tags"]
    nc_set = set(nc_tags)
    const_tags = cls["const_tags"]
    N_NC = len(nc_tags)
    K_corpus = N_NC
    columns = {c: {} for c in COLNAMES}
    columns["vl-0"] = {}
    ctx = {"const_vs-lin2": {}, "rnd_vs-lin2": {}}
    side = {}
    train_meta = {}

    # --- trainings (the declared farce: 52 seeded VAE fits) ---
    Xc = np.array([net_vec25(trained[t]["net"]) for t in nc_tags])
    corpus_models = {}
    for vi, (form, d) in enumerate(VARIANTS):
        seed = scope_seed("corpus", vi)
        trd = train_decoder(Xc, d, form, seed)
        dec = rationalize(trd)
        y = float_decode(trd, trd["mus"])
        recons = [float(((Xc[i] - y[i]) ** 2).sum())
                  for i in range(len(nc_tags))]
        corpus_models[vi] = {"trd": trd, "dec": dec, "recons": recons}
        train_meta[f"corpus:{form}{d}"] = {
            "K": K_corpus, "form": form, "d": d, "seed": seed,
            "C_dec": dec["C_dec"], "w_dec": dec["w_dec"],
            "n_params": dec["n_params"], "ks": dec["ks"],
            "recon_mse": trd["recon_mse"]}
    cell_models = {}
    for (task, ai) in CELLS:
        ctag = f"{task}-a{ai}"
        nets = [trained[f"{ctag}-s{s}"]["net"] for s in range(3)]
        X = np.array([[float(x) for x in flat_layers(n.layers)]
                      for n in nets])
        for vi, (form, d) in enumerate(VARIANTS):
            seed = scope_seed(ctag, vi)
            trd = train_decoder(X, d, form, seed)
            dec = rationalize(trd)
            y = float_decode(trd, trd["mus"])
            recons = [float(((X[s] - y[s]) ** 2).sum()) for s in range(3)]
            cell_models[(ctag, vi)] = {"trd": trd, "dec": dec,
                                       "recons": recons}
            train_meta[f"cell:{ctag}:{form}{d}"] = {
                "K": 3, "form": form, "d": d, "seed": seed,
                "C_dec": dec["C_dec"], "w_dec": dec["w_dec"],
                "n_params": dec["n_params"], "ks": dec["ks"],
                "recon_mse": trd["recon_mse"]}

    def sweep_record(col, tag, net, dec, z_rat, share, K, C_z, w_z, ks,
                     recon, sweep_bs, e0):
        tpl = make_template(dec, z_rat, net.sizes)
        curve, resid, radius = sweep_net_column(
            "col-" + col + "-" + tag, net, tpl, share, C_z, sweep_bs, e0)
        rec = {"K": K,
               "C_dec": dec["C_dec"], "w_dec": dec["w_dec"],
               "n_params": dec["n_params"], "share_f": float(share),
               "C_z": C_z, "w_z": w_z, "kz": ks,
               "radius_inf": str(radius), "curve": curve,
               "recon_mse_f": recon}
        extract_gates(rec)
        rec["field_bytes"] = int(math.ceil(
            (float(share) + C_z) / 8.0))
        columns[col][tag] = rec
        side.setdefault(col, {})[tag] = {"dec": dec, "z": z_rat,
                                         "tpl": tpl, "resid": resid}
        return rec

    # --- VS columns (per-corpus decoders, K = 22, zero-padded) ---
    for vi, (form, d) in enumerate(VARIANTS):
        col = f"vs-{form}{d}"
        mdl = corpus_models[vi]
        dec = mdl["dec"]
        share = F(dec["C_dec"], K_corpus)
        for i, tag in enumerate(nc_tags):
            net = trained[tag]["net"]
            z_rat = [CEN.rat(float(mdl["trd"]["mus"][i][t]))
                     for t in range(d)]
            C_z, w_z, ks = latent_field(z_rat)
            sweep_record(col, tag, net, dec, z_rat, share, K_corpus,
                         C_z, w_z, ks, mdl["recons"][i], SWEEP_TR,
                         e0=True)

    # --- R-corrupt' (trained decoder corruption MUST change results) ---
    # DATED CONTROL-DESIGN FIX (2026-11-22): the first declared
    # corruption (+16/256) was provably functionally invisible — a
    # template shift that is a whole multiple of the 2^-b grid step
    # commutes with q_b (q_b(r - m/2^b) = q_b(r) - m/2^b), so the
    # candidate net is BIT-IDENTICAL at every b >= 4 and the control
    # could not fire (recorded; the WP-P2 live-target lesson, one
    # level deeper: the target must be SUB-grid-step at the budget
    # being checked). Declared corruption now +127/256 on A[0][0];
    # verified offline to fire (eps differs, stream differs).
    tag0 = "pwl3-a0-s0"
    honest = side["vs-lin2"][tag0]
    hrec = columns["vs-lin2"][tag0]
    decc = copy.deepcopy(honest["dec"])
    decc["A"][0][0] = _Fx(decc["A"][0][0]) + F(127, 256)
    finalize_field(decc)
    tplc = make_template(decc, honest["z"], trained[tag0]["net"].sizes)
    curvc, residc, _ = sweep_net_column(
        "rcorrupt-" + tag0, trained[tag0]["net"], tplc,
        F(decc["C_dec"], K_corpus), hrec["C_z"], SWEEP_TR, e0=False)
    check(resid_syms(honest["resid"], 8) != resid_syms(residc, 8),
          "R-corrupt': residual streams identical")
    check(any(curvc[b_]["err"] != hrec["curve"][b_]["err"]
              for b_ in range(9)),
          "R-corrupt': certified-error curve unchanged")

    # --- VC columns (per-cell decoders, K = 3, in-sample) ---
    for vi, (form, d) in enumerate(VARIANTS):
        col = f"vc-{form}{d}"
        for (task, ai) in CELLS:
            ctag = f"{task}-a{ai}"
            mdl = cell_models[(ctag, vi)]
            dec = mdl["dec"]
            share = F(dec["C_dec"], 3)
            for s in range(3):
                tag = f"{ctag}-s{s}"
                if tag not in nc_set:
                    continue
                net = trained[tag]["net"]
                z_rat = [CEN.rat(float(mdl["trd"]["mus"][s][t]))
                         for t in range(d)]
                C_z, w_z, ks = latent_field(z_rat)
                sweep_record(col, tag, net, dec, z_rat, share, 3, C_z,
                             w_z, ks, mdl["recons"][s], SWEEP_TR,
                             e0=True)

    # --- VL-0 (zero-latent control: template = q8(g(0))) ---
    mdl = corpus_models[1]                # ("lin", 2)
    dec = mdl["dec"]
    share = F(dec["C_dec"], K_corpus)
    for tag in nc_tags:
        net = trained[tag]["net"]
        tpl = make_template(dec, [F(0), F(0)], net.sizes)
        curve, resid, radius = sweep_net_column(
            "col-vl0-" + tag, net, tpl, share, 0, SWEEP_TR, e0=True)
        rec = {"K": K_corpus, "C_dec": dec["C_dec"],
               "w_dec": dec["w_dec"], "n_params": dec["n_params"],
               "share_f": float(share), "C_z": 0, "w_z": 0,
               "kz": [0, 0], "radius_inf": str(radius), "curve": curve,
               "recon_mse_f": None}
        extract_gates(rec)
        rec["field_bytes"] = int(math.ceil(float(share) / 8.0))
        columns["vl-0"][tag] = rec

    # --- contexts: constants and randoms x vs-lin2 only ---
    for tag in const_tags:
        net = trained[tag]["net"]
        x = np.array(net_vec25(net))
        z_fl = (x - mdl["trd"]["xbar"]) @ mdl["trd"]["We"].T
        z_rat = [CEN.rat(float(z_fl[t])) for t in range(2)]
        C_z, w_z, ks = latent_field(z_rat)
        tpl = make_template(dec, z_rat, net.sizes)
        curve, resid, radius = sweep_net_column(
            "ctx-const-" + tag, net, tpl, share, C_z, SWEEP_TR,
            e0=True)
        rec = {"C_z": C_z, "w_z": w_z, "kz": ks,
               "radius_inf": str(radius), "curve": curve}
        extract_gates(rec)
        rec["field_bytes"] = int(math.ceil(
            (float(share) + C_z) / 8.0))
        ctx["const_vs-lin2"][tag] = rec
    for tag in sorted(random):
        net = random[tag]["net"]
        x = np.array(net_vec25(net))
        z_fl = (x - mdl["trd"]["xbar"]) @ mdl["trd"]["We"].T
        z_rat = [CEN.rat(float(z_fl[t])) for t in range(2)]
        C_z, w_z, ks = latent_field(z_rat)
        tpl = make_template(dec, z_rat, net.sizes)
        curve, resid, radius = sweep_net_column(
            "ctx-rnd-" + tag, net, tpl, share, C_z, SWEEP_RND,
            e0=False)
        rec = {"C_z": C_z, "w_z": w_z, "kz": ks,
               "radius_inf": str(radius), "curve": curve}
        extract_gates(rec)
        rec["field_bytes"] = int(math.ceil(
            (float(share) + C_z) / 8.0))
        ctx["rnd_vs-lin2"][tag] = rec

    # --- bars + ledgers ---
    bars = {}
    thr = math.ceil(N_NC / 2)
    for col in COLNAMES + ["vl-0"]:
        hits, wins, struct, ratios = [], [], [], []
        kstars, excl = [], 0
        for tag in nc_tags:
            r = columns[col][tag]
            rz16 = ROW_ZERO["trained"][tag]["bytes_star_1_16"]
            if rz16 is None:
                excl += 1
                continue
            p16 = r["bytes_star_1_16"]
            if 4 * p16 <= 3 * rz16:
                hits.append(tag)
            if p16 < rz16:
                wins.append(tag)
            if r["field_bytes"] >= rz16:
                struct.append(tag)
            ratios.append(p16 / rz16)
            g = 8 * rz16 - r["ent_bits_argmin_1_16"]
            denom = g - r["C_z"]
            kstars.append(round(r["C_dec"] / denom, 2)
                          if denom > 0 else None)
        fin = [k for k in kstars if k is not None]
        bars[col] = {
            "threshold": thr, "hits25": len(hits), "hits25_tags": hits,
            "wins": len(wins), "wins_tags": wins,
            "struct_killed": len(struct), "struct_tags": struct,
            "median_ratio": (statistics.median(ratios)
                             if ratios else None),
            "min_ratio": min(ratios) if ratios else None,
            "excluded_rz_none": excl,
            "kstar_min": min(fin) if fin else None,
            "kstar_median": (statistics.median(fin) if fin else None),
            "n_kstar_finite": len(fin),
            "BAR1": ("REGISTERS" if len(hits) >= thr
                     else "DOES NOT REGISTER"),
            "BAR2": ("REGISTERS" if wins else "DOES NOT REGISTER"),
            "BAR_S": ("STRUCTURALLY KILLED" if len(struct) >= thr
                      else "not structural")}
    collision = {}
    for col in COLNAMES:
        created = destroyed = 0
        for tag in nc_tags:
            rzd = sum(pl["distinct"] for pl in
                      ROW_ZERO["trained"][tag]["curve"][8]["per_layer"])
            prd = sum(pl["distinct"] for pl in
                      columns[col][tag]["curve"][8]["per_layer"])
            if prd < rzd:
                created += 1
            elif prd > rzd:
                destroyed += 1
        collision[col] = {"created": created, "destroyed": destroyed}
    vl0_ge = sum(1 for tag in nc_tags
                 if columns["vl-0"][tag]["bytes_star_1_16"]
                 >= ROW_ZERO["trained"][tag]["bytes_star_1_16"])
    self_pred = {
        "pred_bar1_all_zero": all(bars[c]["hits25"] == 0
                                  for c in COLNAMES),
        "pred_bar2_all_zero": all(bars[c]["wins"] == 0
                                  for c in COLNAMES),
        "pred_bars_struct_vc": [bars[c]["BAR_S"] for c in
                                ["vc-lin1", "vc-lin2", "vc-mlp1",
                                 "vc-mlp2"]],
        "pred_bars_struct_vsmlp": [bars[c]["BAR_S"] for c in
                                   ["vs-mlp1", "vs-mlp2"]],
        "pred_vl0_no_hits": bars["vl-0"]["hits25"] == 0,
        "pred_vl0_ge_rz_count": vl0_ge}
    # P7 fix: e0 pair count is STRUCTURAL (the global accumulator
    # grew across the two production passes and broke byte-identity)
    n_e0 = (sum(len(columns[c]) for c in COLNAMES)
            + len(columns["vl-0"]) + len(ctx["const_vs-lin2"]))
    rec = {"cls": cls, "columns": columns, "ctx": ctx, "bars": bars,
           "collision_ledger": collision, "train_meta": train_meta,
           "self_prediction": self_pred,
           "controls": {"e0_prime_pairs": n_e0}}
    return rec


def writer(rec, meta):
    for block in ([rec["columns"]] + [rec["ctx"]]):
        for col, nets in block.items():
            for tag, r in nets.items():
                for c in r["curve"]:
                    e = F(c["err"])
                    assert isinstance(e, Fraction)
                    assert c["err"] == str(e)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def print_tables(rec):
    cls = rec["cls"]
    nc = cls["nc_tags"]
    print()
    print("PER-NET TABLE — 22 nonconstant trained, bytes*(eps<=1/16)"
          " (rz = row zero, vl0 = zero-latent control)")
    print(f"{'net':14s} {'rz':>3s} {'vl0':>4s} {'vs-l1':>6s} "
          f"{'vs-l2':>6s} {'vs-m1':>6s} {'vs-m2':>6s} {'fld-l2':>6s}")
    for tag in nc:
        rz = ROW_ZERO["trained"][tag]["bytes_star_1_16"]
        v = [rec["columns"][f"vs-{s}"][tag]["bytes_star_1_16"]
             for s in ("lin1", "lin2", "mlp1", "mlp2")]
        vl0 = rec["columns"]["vl-0"][tag]["bytes_star_1_16"]
        fld = rec["columns"]["vs-lin2"][tag]["field_bytes"]
        print(f"{tag:14s} {rz:3d} {vl0:4d} {v[0]:6d} {v[1]:6d} "
              f"{v[2]:6d} {v[3]:6d} {fld:6d}")
    print()
    print(f"{'net':14s} {'rz':>3s} {'vc-l1':>6s} {'vc-l2':>6s} "
          f"{'vc-m1':>6s} {'vc-m2':>6s} {'fld-l2':>6s}")
    for tag in nc:
        rz = ROW_ZERO["trained"][tag]["bytes_star_1_16"]
        v = [rec["columns"][f"vc-{s}"][tag]["bytes_star_1_16"]
             for s in ("lin1", "lin2", "mlp1", "mlp2")]
        fld = rec["columns"]["vc-lin2"][tag]["field_bytes"]
        print(f"{tag:14s} {rz:3d} {v[0]:6d} {v[1]:6d} {v[2]:6d} "
              f"{v[3]:6d} {fld:6d}")
    print()
    print("FROZEN BARS (gate eps<=1/16; 'under' = 4*pred <= 3*rz;"
          " threshold hits25 >= 11/22)")
    print(f"{'col':8s} {'hits25':>6s} {'wins':>4s} {'struct':>6s} "
          f"{'medratio':>9s} {'minratio':>9s} {'K*min':>7s} "
          f"{'BAR1':>18s} {'BAR2':>17s} {'BAR_S':>19s}")
    for col in COLNAMES + ["vl-0"]:
        b = rec["bars"][col]
        ks = f"{b['kstar_min']:.1f}" if b["kstar_min"] else "inf"
        print(f"{col:8s} {b['hits25']:6d} {b['wins']:4d} "
              f"{b['struct_killed']:6d} {b['median_ratio']:9.3f} "
              f"{b['min_ratio']:9.3f} {ks:>7s} {b['BAR1']:>18s} "
              f"{b['BAR2']:>17s} {b['BAR_S']:>19s}")
    print()
    print("COLLISION LEDGER (residual distinct vs row zero at b=8):")
    print("  " + ", ".join(
        f"{c}: +{rec['collision_ledger'][c]['created']}/"
        f"-{rec['collision_ledger'][c]['destroyed']}"
        for c in COLNAMES))
    sp = rec["self_prediction"]
    print()
    print("SELF-PREDICTION CHECK (skeleton par.9):")
    print(f"  BAR-1 all-zero predicted: {sp['pred_bar1_all_zero']};"
          f" BAR-2 all-zero predicted: {sp['pred_bar2_all_zero']}")
    print(f"  BAR-S vc columns: {sp['pred_bars_struct_vc']}")
    print(f"  BAR-S vs-mlp columns: {sp['pred_bars_struct_vsmlp']}")
    print(f"  VL-0: hits25=0 predicted {sp['pred_vl0_no_hits']},"
          f" charge>=rz on {sp['pred_vl0_ge_rz_count']}/22"
          f" (predicted >= 20)")
    ctx = rec["ctx"]
    cs = [ctx["const_vs-lin2"][t]["bytes_star_1_16"]
          for t in ctx["const_vs-lin2"]]
    rzcs = [ROW_ZERO["trained"][t]["bytes_star_1_16"]
            for t in ctx["const_vs-lin2"]]
    print()
    print(f"CONTEXT constants x vs-lin2 (14): pred bytes* min "
          f"{min(cs)}/med {statistics.median(cs)}, rz min "
          f"{min(rzcs)}/med {statistics.median(rzcs)}")
    rs = [(ctx["rnd_vs-lin2"][t]["bytes_star_1_16"],
           ROW_ZERO["random"][t]["bytes_star_1_16"])
          for t in ctx["rnd_vs-lin2"]]
    print(f"CONTEXT randoms x vs-lin2 (9): pred min "
          f"{min(p for p, r in rs if p)}, rz min "
          f"{min(r for p, r in rs if r is not None)}")
    print(f"CONTROLS: R-E0' pairs verified = {rec['controls']['e0_prime_pairs']}"
          f" (structural: 8 cols x 22 + vl0 22 + consts 14 = 212)")


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-P4 executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")
    print(f"declared constants: sigma={SIGMA} beta={BETA} "
          f"steps={STEPS} lr={LR} H={HID}")

    print("CORPUS REBUILD (frozen census.py, imported)")
    corpus = WPH.rebuild_corpus()
    frozen, trained, random = corpus
    loader_controls(frozen, trained, random)
    print(f"  loader controls done: {N_CHECKS[0]} checks, "
          f"{len(FAILS)} fails")

    print("SMOKE BATTERY (x2, determinism compared)")
    bat1 = battery(corpus)
    bat2 = battery(corpus)
    check(json.dumps(bat1, sort_keys=True)
          == json.dumps(bat2, sort_keys=True),
          "R-det: battery not byte-identical")
    print(f"  battery done: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    if FAILS:
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)
    if SMOKE_ONLY:
        date1 = subprocess.run(["date"], capture_output=True,
                               text=True).stdout.strip()
        print(f"smoke-only mode: end {date1}  "
              f"wall {time.time() - t0:.1f}s")
        print("ALL SMOKE PASS")
        return

    print("REGISTERED RUN (production, x2 for P7)")
    cls = bat1["cls"]
    rec1 = compute_production(corpus, cls)
    ser1 = writer(rec1, {})
    print(f"  pass 1 done: {N_CHECKS[0]} checks, {len(FAILS)} fails;"
          f"  wall {time.time() - t0:.1f}s")
    print("  P7 pass 2 ...")
    rec2 = compute_production(corpus, cls)
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "P7: production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    tt = os.times()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "cpu_user_sys": round(tt[0] + tt[1], 2),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "skeleton_commit": "d0cfe47", "correction_commit": "b630b12",
        "row_zero": "audits/wp-harness-protocol/results-wph.json",
        "gates": ["1/16", "1/256"], "sweep_trained": SWEEP_TR,
        "sigma": SIGMA, "beta": BETA, "steps": STEPS, "lr": LR,
        "hidden": HID, "smoke": {k: v for k, v in bat1.items()
                                 if k != "cls"}}
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-wpp4.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print_tables(rec1)
    print()
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"end {date1}  wall {time.time() - t0:.1f}s  "
          f"cpu {tt[0] + tt[1]:.1f}s")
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
