#!/usr/bin/env python3
"""executor.py — P-N4 learned single-net compressor control (frozen
prereg: audits/pn4-learned-single-net/skeleton.md incl. the dated
§2-amendments 1-2 (2026-11-22, pre-run); lane
hypotheses/H037-pernet-joint-optimization.md, USER ADDENDUM-2 rung 4,
the FINAL ladder rung — the honest control separating "structure
exists" from "a learned g finds it cheaply").

Per net: tiny g variants trained on the net's OWN b=8 weight
sequence (address -> value) with a seeded deterministic Adam
protocol — floats live ONLY in the training loop; every accounting
number is exact (RED-float). Frozen variant sweep:
  h=0 constant — PRE-RUN NOTE (mathematically exact): the residual
  count profile of a constant shift is c-INVARIANT (d_i = d_j <=> 
  v_i = v_j), so the h0 price is independent of the constant; the
  constant is fixed to the smallest observed value. The h0 arm is
  therefore structurally baseline + >= 2 bytes overhead (it prices
  the value distribution itself, shifted).
  scalar-address ReLU MLP, h in {1,2,4} (3h+1 parameters)
  one-hot address ReLU MLP, h in {1,2} (h*n+2h+1 parameters — the
  declared memorizer ceiling)
g's parameters are quantized onto fixed declared grids
([-1,1], [-2,2], [-4,4]; 256 levels; the grid is a scheme-constant
like the b=8 value lattice — 0 bits; parameters outside the grid
are clipped and the cost is borne by the scheme, recorded per
net). Predictions are RECOMPUTED from the quantized g in EXACT
rational arithmetic and rounded to the b=8 value lattice via the
IMPORTED q_b rule; residuals are exact signed lattice deltas
priced at empirical surprisal (the lane's declared
generous-to-the-scheme convention, consistent with P-N2/P-N3).
Choice charged: 3 arch bits + 2 grid bits (uniform over variants,
the frozen HC-N4-A pencil convention) + 8 header bits.
L = min over variants of the exact integer-power byte bound
(the P-N3 convention). Baseline = ent_bytes_b8 (matched exact
boundary).

Expected by the addendum: at toy scale the learned arms win only
if address-conditioned predictions concentrate residuals below
the value entropy itself; otherwise K — and a K here COMPLETES the
ladder: a null across all four probes = the honest close of the
per-net scheme.

Exit 0 clean / 1 control failure (registered FAIL) / 2 crash
(executor-CRASH.txt written)."""

import hashlib
import json
import os
import sys
import time
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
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


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def _assert_load(name, path, pin):
    got = _sha16(path)
    if got != pin:
        raise RuntimeError(f"substrate sha mismatch {path}: {got} != {pin}")
    return _load(name, path)


PN1 = _assert_load("pn1", os.path.join(
    ROOT, "audits", "pn1-exact-motif-census", "executor.py"),
    "bc3a5d6ff927f5db")

WPH = PN1.WPH
build_ipnet = PN1.build_ipnet
certified_error = PN1.certified_error
quantize_layers = PN1.quantize_layers
net_eval = PN1.net_eval
tensors_byte_equal = PN1.tensors_byte_equal
q_b = WPH.q_b                    # the imported lattice rule (pinned)
WPH_JSON = PN1.WPH_JSON
CONST_TAGS = PN1.CONST_TAGS
B = PN1.B

HEADER_BITS = 8
ARCH_BITS = 3                    # 6 g variants
GRID_BITS = 2                    # 3 declared grids
SEED_BASE = 20261122
STEPS = 400
LR = 0.05
GRIDS = [(-1, 1), (-2, 2), (-4, 4)]
VARIANTS = [("scalar", 1), ("scalar", 2), ("scalar", 4),
            ("onehot", 1), ("onehot", 2)]


def _fx(v):
    if isinstance(v, F) or isinstance(v, int):
        return F(v)
    raise TypeError(f"float on the accounting path: {v!r}")


def _key(q):
    """Exact symbol key for a rational (the P-N3 convention)."""
    q = F(q)
    return (q.numerator, q.denominator)


def surprisal_ints(counts):
    """(NR, DR) with surprisal bits = log2(NR/DR); M = 0 -> (1, 1)."""
    M = sum(counts.values())
    if M == 0:
        return 1, 1
    NR = M ** M
    DR = 1
    for c in counts.values():
        DR *= c ** c
    return NR, DR


def L_pow(raw_bits, NR, DR):
    """Min bytes j with NR <= DR * 2^(8j - raw_bits) — the exact
    integer-power bound (P-N3 convention)."""
    j = 0
    while True:
        e = 8 * j - raw_bits
        if e >= 0 and NR <= (DR << e):
            return j
        j += 1


# ---- address map --------------------------------------------------------

def targets_of(layers8):
    """The net's b=8 values in ADDRESS ORDER (weights row-major,
    then biases, per layer). Exact Fractions."""
    out = []
    for (W, b) in layers8:
        for row in W:
            out.extend(_fx(x) for x in row)
        out.extend(_fx(x) for x in b)
    return out


def unpack_layers(layers8, values):
    """Inverse of targets_of (exact)."""
    out = []
    idx = 0
    for (W, b) in layers8:
        W2 = []
        for row in W:
            W2.append([_fx(v) for v in values[idx:idx + len(row)]])
            idx += len(row)
        b2 = [_fx(v) for v in values[idx:idx + len(b)]]
        idx += len(b)
        out.append((W2, b2))
    assert idx == len(values)
    return out


# ---- grids + quantization ----------------------------------------------

def quantize_params(params, grid):
    """params: floats (training output). Returns exact Fractions on
    the fixed declared grid; out-of-range parameters clip (recorded)."""
    lo, hi = grid
    out = []
    clipped = 0
    for p in params:
        t = (p - lo) / (hi - lo)
        if t < 0.0:
            t = 0.0
            clipped += 1
        elif t > 1.0:
            t = 1.0
            clipped += 1
        lvl = int(t * 255 + 0.5)
        out.append(F(lo) + F(lvl * (hi - lo), 255))
    return out, clipped


# ---- seeded float trainer (training loop ONLY — floats never reach
# ---- the accounting path) ----------------------------------------------

class LCG:
    """Park-Miller — deterministic pure-Python float source."""

    def __init__(self, seed):
        self.s = (seed or 1) & 0xFFFFFFFF

    def uniform(self, a, b):
        self.s = (16807 * self.s) % 2147483647
        return a + (b - a) * (self.s / 2147483647.0)


def _adam(P, grad, m, v, step):
    b1, b2, eps = 0.9, 0.999, 1e-8
    for j in range(len(P)):
        m[j] = b1 * m[j] + (1 - b1) * grad[j]
        v[j] = b2 * v[j] + (1 - b2) * grad[j] * grad[j]
        mh = m[j] / (1 - b1 ** step)
        vh = v[j] / (1 - b2 ** step)
        P[j] -= LR * mh / ((vh ** 0.5) + eps)


def train_scalar(tf, h, seed):
    """Scalar-address ReLU MLP: x_i = i/(n-1) -> hidden(h, ReLU) ->
    scalar. Flat P = [W1(h), b1(h), W2(h), b2(1)] — 3h+1 params.
    Weights are read LIVE from P each step (no stale copies)."""
    n = len(tf)
    rng = LCG(seed)
    P = [rng.uniform(-0.5, 0.5) for _ in range(3 * h + 1)]
    m = [0.0] * len(P)
    v = [0.0] * len(P)
    xs = [i / max(1, n - 1) for i in range(n)]
    for step in range(1, STEPS + 1):
        grad = [0.0] * len(P)
        for i in range(n):
            x = xs[i]
            pre = [P[k] * x + P[h + k] for k in range(h)]
            act = [z if z > 0.0 else 0.0 for z in pre]
            pred = sum(P[2 * h + k] * act[k] for k in range(h)) \
                + P[3 * h]
            g = 2.0 * (pred - tf[i]) / n
            for k in range(h):
                if pre[k] > 0.0:
                    grad[2 * h + k] += g * act[k]
                    grad[k] += g * P[2 * h + k] * x
                    grad[h + k] += g * P[2 * h + k]
            grad[3 * h] += g
        _adam(P, grad, m, v, step)
    return P


def train_onehot(tf, h, seed):
    """One-hot address ReLU MLP. Flat P = [W1(h*n), b1(h), W2(h),
    b2(1)] — h*n+2h+1 params. Weights read LIVE from P each step."""
    n = len(tf)
    rng = LCG(seed)
    P = [rng.uniform(-0.5, 0.5) for _ in range(h * n + 2 * h + 1)]
    m = [0.0] * len(P)
    v = [0.0] * len(P)
    for step in range(1, STEPS + 1):
        grad = [0.0] * len(P)
        for i in range(n):
            pre = [P[k * n + i] + P[h * n + k] for k in range(h)]
            act = [z if z > 0.0 else 0.0 for z in pre]
            pred = sum(P[h * n + h + k] * act[k] for k in range(h)) \
                + P[h * n + 2 * h]
            g = 2.0 * (pred - tf[i]) / n
            for k in range(h):
                if pre[k] > 0.0:
                    grad[h * n + h + k] += g * act[k]
                    grad[k * n + i] += g * P[h * n + h + k]
                    grad[h * n + k] += g * P[h * n + h + k]
            grad[h * n + 2 * h] += g
        _adam(P, grad, m, v, step)
    return P


# ---- exact forward pass (quantized g) -----------------------------------

def predict_exact(qP, kind, h, i, n):
    """Exact rational forward pass of the quantized g (ReLU is
    piecewise-linear: rational in -> rational out)."""
    tot = F(0)
    if kind == "scalar":
        x = F(i, max(1, n - 1)) if n > 1 else F(0)
        for k in range(h):
            z = qP[k] * x + qP[h + k]
            if z > 0:
                tot += qP[2 * h + k] * z
        return tot + qP[3 * h]
    for k in range(h):
        z = qP[k * n + i] + qP[h * n + k]
        if z > 0:
            tot += qP[h * n + h + k] * z
    return tot + qP[h * n + 2 * h]


# ---- variant records ----------------------------------------------------

def h0_record(targets):
    """h=0 constant arm. PRE-RUN NOTE: the price is c-invariant
    (residual equality <=> value equality), so the constant is the
    smallest observed value; pricing identical for ANY constant."""
    c = min(set(targets))
    cnt = Counter()
    deltas = []
    for v in targets:
        d = v - c
        deltas.append(d)
        cnt[_key(d)] += 1
    NR, DR = surprisal_ints(cnt)
    raw = 8 + ARCH_BITS + GRID_BITS + HEADER_BITS
    return {"kind": "h0", "h": 0, "grid": None, "c": c,
            "n_params": 1, "clipped": 0, "NR": NR, "DR": DR,
            "raw": raw, "L": L_pow(raw, NR, DR),
            "preds_lat": [c for _ in targets], "deltas": deltas}


def mlp_record(P, targets, kind, h, grid):
    """Quantize the trained g, recompute predictions EXACTLY from
    the quantized parameters, round to the b=8 lattice, price the
    exact residual multiset."""
    n = len(targets)
    qP, clipped = quantize_params(P, grid)
    preds = [predict_exact(qP, kind, h, i, n) for i in range(n)]
    preds_lat = [q_b(p, B) for p in preds]
    cnt = Counter()
    deltas = []
    for (v, p) in zip(targets, preds_lat):
        d = v - p
        deltas.append(d)
        cnt[_key(d)] += 1
    NR, DR = surprisal_ints(cnt)
    raw = 8 * len(qP) + ARCH_BITS + GRID_BITS + HEADER_BITS
    return {"kind": kind, "h": h, "grid": grid, "c": None,
            "n_params": len(qP), "clipped": clipped, "NR": NR,
            "DR": DR, "raw": raw, "L": L_pow(raw, NR, DR),
            "preds_lat": preds_lat, "deltas": deltas}


def net_floor(targets, net_idx):
    """The floor: min L over h0 + 5 learned variants x 3 grids.
    Trained ONCE per (kind, h); grids evaluated on the same P."""
    best = h0_record(targets)
    tf = [float(v) for v in targets]      # floats: training only
    seed = SEED_BASE + net_idx
    for (kind, h) in VARIANTS:
        P = train_scalar(tf, h, seed) if kind == "scalar" \
            else train_onehot(tf, h, seed)
        for grid in GRIDS:
            r = mlp_record(P, targets, kind, h, grid)
            if r["L"] < best["L"]:
                best = r
    return best


# ---- smoke (frozen hand pins) ------------------------------------------

def smoke():
    print("== smoke: P-N4 frozen hand pins ==")

    # HC-N4-A (h0 pin, on P-N1's hand net A): targets in address
    # order = [1/2 x4, 0, 0, 1, 1, 0, 1, 0] -> n = 11, counts
    # {1/2:4, 0:4, 1:3}; NR = 11^11 = 285311670611, DR =
    # 4^4*4^4*3^3 = 1769472; raw = 8+3+2+8 = 21; pencil: 11^11 <=
    # 1769472 * 2^(8j-21) first at j=5 -> L = 5.
    # c-invariance: the constant is the smallest observed (0) and
    # c=1/2 prices IDENTICALLY (pinned).
    layersA = PN1.hc_pn1_a_layers()
    tgA = targets_of(layersA)
    check(len(tgA) == 11, f"HC-A n: {len(tgA)}")
    r0 = h0_record(tgA)
    check(r0["c"] == F(0), f"HC-A constant: {r0['c']}")
    check(r0["NR"] == 11 ** 11, f"HC-A NR: {r0['NR']}")
    check(r0["DR"] == 1769472, f"HC-A DR: {r0['DR']}")
    check(r0["L"] == 5, f"HC-A h0 L: {r0['L']}")
    # c-invariance pin: c = 1/2 gives the same (NR, DR, L)
    cnt = Counter()
    for v in tgA:
        cnt[_key(v - F(1, 2))] += 1
    NR2, DR2 = surprisal_ints(cnt)
    check((NR2, DR2) == (r0["NR"], r0["DR"]),
          "HC-A c-invariance: same (NR, DR) at c=1/2")

    # HC-N4-B (quantization + pipeline pins):
    # (i) level pin: p = 0.3 on grid (-2, 2): t = 0.575 ->
    #     lvl = round(146.625) = 147 -> q = -2 + 588/255 = 26/85.
    # (ii) clip pin: p = 5.0 -> level 255 -> q = 2, clipped = 1.
    # (iii) pipeline pin: hand g (scalar h=1) with qP = [1, 0, 1, 0]
    #     on targets [0, 1/2, 1] (n=3, x = i/2): preds = [0, 1/2, 1]
    #     (z=0 at i=0 skips the ReLU branch), q_b identity on
    #     lattice values, deltas all 0, counts {0:3} -> (27, 27) = 0
    #     surprisal bits.
    q, clipped = quantize_params([0.3], (-2, 2))
    check(q[0] == F(26, 85), f"HC-B level pin: {q[0]}")
    check(clipped == 0, "HC-B no clipping")
    q2, cl2 = quantize_params([5.0], (-2, 2))
    check(cl2 == 1 and q2[0] == F(2), "HC-B clip pin")
    qP = [F(1), F(0), F(1), F(0)]
    tgB = [F(0), F(1, 2), F(1)]
    preds = [predict_exact(qP, "scalar", 1, i, 3) for i in range(3)]
    check(preds == [F(0), F(1, 2), F(1)],
          f"HC-B exact predictions: {preds}")
    preds_lat = [q_b(p, B) for p in preds]
    deltas = [v - p for (v, p) in zip(tgB, preds_lat)]
    check(all(d == 0 for d in deltas), "HC-B residual multiset {0:3}")
    NR, DR = surprisal_ints(Counter({_key(d) for d in deltas}))
    # every delta is 0 -> one symbol with count 3 -> (27, 27)
    check(surprisal_ints(Counter({0: 3})) == (27, 27),
          "HC-B zero-residual pricing (27, 27)")

    # HC-N4-C (surprisal pin): {0:2, 1:1} -> NR = 3^3 = 27, DR = 4
    check(surprisal_ints(Counter({0: 2, 1: 1})) == (27, 4),
          "HC-C surprisal product form")

    # P-GUARD: g's parameter count includes BOTH bias vectors —
    # scalar h=2 -> 3h+1 = 7; one-hot h=1, n=4 -> h*n+2h+1 = 7.
    Ps = train_scalar([0.5, 0.5, 0.0, 1.0], 2, 123)
    check(len(Ps) == 7, f"P-GUARD scalar h=2 count: {len(Ps)}")
    Po = train_onehot([0.5, 0.5, 0.0, 1.0], 1, 123)
    check(len(Po) == 7, f"P-GUARD onehot h=1 count: {len(Po)}")

    # P-DET (training determinism): same seed -> identical floats
    Pa = train_scalar([0.25, 0.5, 0.75], 1, 999)
    Pb = train_scalar([0.25, 0.5, 0.75], 1, 999)
    check(Pa == Pb, "P-DET seeded training deterministic")

    # RED-residual: a corrupted residual must break the rebuild
    layersR = [([[F(1, 2), F(1, 2)]], [F(0), F(1)])]
    tgR = targets_of(layersR)
    rr = h0_record(tgR)
    vals = [p + d for (p, d) in zip(rr["preds_lat"], rr["deltas"])]
    rec = unpack_layers(layersR, vals)
    check(tensors_byte_equal(rec, layersR), "RED-residual wiring: "
          "clean rebuild byte-equal first")
    bad = list(rr["deltas"])
    bad[0] = bad[0] + F(1)
    vals_bad = [p + d for (p, d) in zip(rr["preds_lat"], bad)]
    rec_bad = unpack_layers(layersR, vals_bad)
    check(not tensors_byte_equal(rec_bad, layersR),
          "RED-residual: corrupted residual detected")

    # RED-float: a float on the accounting path raises
    try:
        targets_of([([[F(1, 2), 0.5]], [F(0)])])
        check(False, "RED-float: float accepted")
    except TypeError:
        check(True, "RED-float raised")

    print(f"smoke: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    return len(FAILS) == 0


# ---- production ---------------------------------------------------------

def production():
    t0 = time.time()
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(not WPH.FAILS, "P1-P4 loader controls (WP-H imported)")

    nets = {}
    for net_idx, tag in enumerate(sorted(trained)):
        net = trained[tag]["net"]
        layers8 = quantize_layers(net.layers, B)
        targets = targets_of(layers8)
        rec = net_floor(targets, net_idx)

        # P-RECON: the floor's (predictions, residuals) rebuild the
        # tensor byte-equal (exact arithmetic on the accounting path)
        vals = [p + d for (p, d) in zip(rec["preds_lat"],
                                        rec["deltas"])]
        recl = unpack_layers(layers8, vals)
        check(tensors_byte_equal(recl, layers8), f"P-RECON {tag}")

        # P-B8EXACT: the matched boundary, first-hand
        A = build_ipnet(net.sizes, net.layers)
        B8 = build_ipnet(net.sizes, layers8)
        e, _ = certified_error(A, B8)
        check(e == 0, f"P-B8EXACT {tag}: b=8 err {e} != 0")

        # P-RAWCONV: the imported raw convention
        row8 = [r for r in WPH_JSON["trained"][tag]["curve"]
                if r["b"] == B][0]
        check(row8["raw_bytes"] == WPH_JSON["trained"][tag]["params"],
              f"P-RAWCONV {tag}")

        base = WPH_JSON["trained"][tag]["ent_bytes_b8"]
        nets[tag] = {
            "L_floor": rec["L"], "kind": rec["kind"],
            "h": rec["h"],
            "grid": (f"({rec['grid'][0]},{rec['grid'][1]})"
                     if rec["grid"] else None),
            "n_params": rec["n_params"], "clipped": rec["clipped"],
            "all_zero_deltas": all(d == 0 for d in rec["deltas"]),
            "ent_bytes_b8": base,
            "raw_b8": row8["raw_bytes"],
            "bytes_star_1_16": WPH_JSON["trained"][tag]["bytes_star_1_16"],
            "win": rec["L"] < base, "const": tag in CONST_TAGS,
        }

    # P-CONST (trained-only comparison set; random consts context)
    my_const = set()
    rand_const = set()
    for tag in sorted(trained) + sorted(random):
        net = trained[tag]["net"] if tag in trained \
            else random[tag]["net"]
        A = build_ipnet(net.sizes, net.layers)
        f0 = net_eval(net, (F(0), F(0)))
        C = build_ipnet([2, 0, 0, 1],
                        [([], []), ([], []), ([[]], [f0])])
        e, _ = certified_error(A, C)
        if e == 0:
            (my_const if tag in trained else rand_const).add(tag)
    check(my_const == CONST_TAGS,
          f"P-CONST the 14 trained tags reproduce "
          f"(mine: {len(my_const)})")

    fight = [t for t in sorted(nets) if t not in CONST_TAGS]
    wins = [t for t in fight if nets[t]["win"]]
    unbeaten = [t for t in fight if not nets[t]["win"]]
    h0_floors = [t for t in fight if nets[t]["kind"] == "h0"]
    zero_res = [t for t in fight if nets[t]["all_zero_deltas"]]
    W_bar = len(wins) >= 8
    K_bar = len(unbeaten) >= 15
    verdict = ("W-N4" if W_bar and not K_bar else
               "K-N4" if K_bar and not W_bar else "MIXED")

    return {
        "nets": nets, "n_fight": len(fight), "wins": len(wins),
        "unbeaten": len(unbeaten), "h0_floors": len(h0_floors),
        "zero_residual_floors": len(zero_res),
        "W_bar": W_bar, "K_bar": K_bar, "verdict": verdict,
        "pconst_ok": my_const == CONST_TAGS,
        "random_const_context": sorted(rand_const),
    }, time.time() - t0


def serialize(result):
    return json.dumps(result, sort_keys=True, separators=(",", ":"))


def main():
    if not smoke():
        print("SMOKE FAILED — registered FAIL, no production.")
        sys.exit(1)
    r1, t1 = production()
    if FAILS:
        print(f"CONTROL FAILURES: {FAILS}")
        sys.exit(1)
    s1 = serialize(r1)
    r2, _ = production()
    s2 = serialize(r2)
    if s1 != s2:
        print("P-DET FAILED: double-run serialization differs.")
        sys.exit(1)
    with open(os.path.join(HERE, "results-pn4.json"), "w") as fh:
        fh.write(s1 + "\n")
    rep = [f"# P-N4 report (executor-run {time.strftime('%Y-%m-%d %H:%M')};"
           f" pass1 {t1:.1f}s)",
           "",
           f"- verdict: {r1['verdict']} (W bar >= 8/22: {r1['wins']}"
           f" wins; K bar >= 15/22: {r1['unbeaten']} unbeaten)",
           f"- attribution: {r1['h0_floors']} h0 floors,"
           f" {r1['zero_residual_floors']} all-zero-residual floors"
           " among fight nets",
           f"- controls: {N_CHECKS[0]} checks, 0 fails; P-DET"
           " byte-identical double-run",
           "",
           "| net | L | variant | npar | clip | ent_b8 | win |",
           "|---|---|---|---|---|---|---|"]
    for tag in sorted(r1["nets"]):
        v = r1["nets"][tag]
        var = (f"{v['kind']}/h{v['h']}"
               + (f"/{v['grid']}" if v["grid"] else ""))
        rep.append(f"| {tag} | {v['L_floor']} | {var} | "
                   f"{v['n_params']} | {v['clipped']} | "
                   f"{v['ent_bytes_b8']} | "
                   f"{'Y' if v['win'] else 'n'} |")
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    print(f"P-N4 COMPLETE: {r1['verdict']}; {N_CHECKS[0]} checks 0 fails")
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(repr(exc) + "\n")
        raise
