#!/usr/bin/env python3
"""executor.py — P-Q position-blind sorted-bag quantile compression
(frozen prereg: audits/pq-sorted-bag-quantile/skeleton.md incl. the
dated pre-run amendment; H039 USER ADDENDUM-3 binding; the
MOTHER-FORMULATION position-blind special case: 1x1 slicing with
sorted free order). Per net: bag = ALL b=8 quantized entries sorted
(lattice ints, units of 1/256); baseline = single-stream
gap-entropy (offset-from-grid-min + gaps, one empirical-surprisal
stream — the declared generic coder of the sorted bag); scheme
floor = min over the 12 few-parameter variants (spline-CDF k in
{2,3,4,5,8}; mixture-of-Gaussians m in {1,2,3}; step-pieces p in
{1,2,4,8}) of count+grid(3)+header(8)+choice(4)+param_bits+
residual surprisal; the full-lookup control is recorded but
EXCLUDED from the floor (no win by construction). L = ceil(bits/8)
exact via integer power comparisons; win = L_scheme < L_gap
(bytes). Both sides priced by the IDENTICAL surprisal machinery
(declared generous, symmetric); a strict symmetric table-cost
accounting is computed and reported alongside. Floats live ONLY on
the declared mixture fit/forward path; the value path raises on
floats. Exit 0 clean / 1 control failure / 2 crash."""

import hashlib
import json
import math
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
net_eval = PN1.net_eval
quantize_layers = PN1.quantize_layers
CONST_TAGS = PN1.CONST_TAGS
WPH_JSON = PN1.WPH_JSON

CHOICE_BITS = 4      # 12 scheme variants + 1 control = 13 -> 4 bits
GRID_BITS = 3       # six declared grids
HEADER_BITS = 8
GRID_VALS = [1, 2, 4, 8, 16, 32]          # value units (+-gv)
SIGMAS = [F(1, 8), F(1, 4), F(1, 2), F(1), F(2), F(4), F(8)]  # 7 -> 3 bits


def min_bits(gv):
    return (2 * gv * 256).bit_length()


def count_bits(n):
    return n.bit_length()          # 2^bl >= n+1 always


def lat(v):
    """Lattice int of an exact Fraction value on the 1/256 lattice."""
    if not isinstance(v, F) and not isinstance(v, int):
        raise TypeError(f"float on the value path: {v!r}")
    x = v * 256
    if x.denominator != 1:
        raise TypeError(f"off-lattice value {v}")
    return int(x)


def _rint(x):
    """floor(x + 1/2) on a Fraction or int x (lattice units)."""
    return math.floor(x + F(1, 2))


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


def fits(tbits, NR, DR, j):
    """Exact: tbits + log2(NR/DR) <= 8*j ?"""
    e = 8 * j - tbits
    return e >= 0 and NR <= (DR << e)


def L_of(tbits, NR, DR):
    j = 0
    while not fits(tbits, NR, DR, j):
        j += 1
    return j


def strict_table_bits(counts, mb, cb):
    D = len(counts)
    return D * mb + D * cb


# ---- the bag ----------------------------------------------------------

def bag_of(layers8):
    """All b=8 quantized entries as sorted lattice ints (value path)."""
    bag = []
    for (W, b) in layers8:
        for row in W:
            for x in row:
                bag.append(lat(x))
        for x in b:
            bag.append(lat(x))
    bag.sort()
    return bag


def bag_of_rev(layers8):
    """Second, differently-ordered traversal (P-BAG control)."""
    bag = []
    for (W, b) in reversed(list(layers8)):
        for x in reversed(list(b)):
            bag.append(lat(x))
        for row in reversed(list(W)):
            for x in reversed(list(row)):
                bag.append(lat(x))
    bag.sort()
    return bag


def grid_for(bag):
    for gv in GRID_VALS:
        if -gv * 256 <= bag[0] and bag[-1] <= gv * 256:
            return gv
    raise RuntimeError(
        f"bag outside declared grids: [{bag[0]}, {bag[-1]}]")


def gap_stream(bag, gv):
    lo = -gv * 256
    st = [bag[0] - lo]
    for i in range(len(bag) - 1):
        st.append(bag[i + 1] - bag[i])
    return st


# ---- variant fits (deterministic; floats only in the mixture) --------

def fit_spline(bag, k, mb):
    N = len(bag)
    if k + 2 > N:
        return None
    knots = [bag[0]]
    for j in range(1, k + 1):
        idx = -((-j * N) // (k + 1)) - 1      # ceil(jN/(k+1)) - 1
        knots.append(bag[idx])
    knots.append(bag[-1])
    levels = ([F(0)] + [F(j, k + 1) for j in range(1, k + 1)]
              + [F(1)])

    def Qhat(u):
        for a in range(len(levels) - 1):
            if levels[a] <= u <= levels[a + 1]:
                pa, pb = levels[a], levels[a + 1]
                va, vb = knots[a], knots[a + 1]
                if pb == pa:
                    return va
                q = F(va) + (u - pa) * F(vb - va, pb - pa)
                return _rint(q)
        raise AssertionError("u outside [0,1]")

    preds = [Qhat(F(i, N + 1)) for i in range(1, N + 1)]
    res = [bag[i] - preds[i] for i in range(N)]
    return {"family": "spline", "k": k, "params": knots,
            "res": res, "pbits": (k + 2) * mb, "preds": preds,
            "gv_params": knots}


def fit_step(bag, p, mb):
    N = len(bag)
    bins = [[] for _ in range(p)]
    for i in range(N):
        u = F(i + 1, N + 1)
        bi = min(p - 1, math.floor(u * p))
        bins[bi].append(bag[i])
    vals = []
    for seg in bins:
        if not seg:
            vals.append(0)
        else:
            vals.append(_rint(F(sum(seg), len(seg))))
    preds = []
    for i in range(N):
        u = F(i + 1, N + 1)
        bi = min(p - 1, math.floor(u * p))
        preds.append(vals[bi])
    res = [bag[i] - preds[i] for i in range(N)]
    return {"family": "step", "p": p, "params": vals,
            "res": res, "pbits": p * mb, "preds": preds,
            "gv_params": vals}


def _mix_cdf(x, wfull, mus, sigs):
    t = 0.0
    for k in range(len(wfull)):
        z = (x - mus[k]) / (math.sqrt(2.0) * sigs[k])
        t += wfull[k] * 0.5 * (1.0 + math.erf(z))
    return t


def _mix_quantile(u, wfull, mus, sigs, lo_x, hi_x):
    for _ in range(100):
        mid = (lo_x + hi_x) / 2.0
        if _mix_cdf(mid, wfull, mus, sigs) < u:
            lo_x = mid
        else:
            hi_x = mid
    return (lo_x + hi_x) / 2.0


def fit_mix(bag, m, mb, gv):
    N = len(bag)
    xs = [s / 256.0 for s in bag]      # DECLARED float path (values)
    if m == 1:
        mu = sum(xs) / N
        var = sum((x - mu) ** 2 for x in xs) / N
        mus = [mu]
        sigs = [max(var, 1e-12) ** 0.5]
        ws = [1.0]
    else:
        mus, sigs, ws = [], [], []
        for k in range(m):
            lo = k * N // m
            hi = (k + 1) * N // m
            seg = xs[lo:hi] if hi > lo else xs[lo:lo + 1]
            mu_k = sum(seg) / len(seg)
            var_k = sum((x - mu_k) ** 2 for x in seg) / len(seg)
            mus.append(mu_k)
            sigs.append(max(var_k, 1e-12) ** 0.5)
            ws.append(len(seg) / N)
        for _ in range(20):
            asg = []
            for x in xs:
                def score(k):
                    return (ws[k] / sigs[k]) * math.exp(
                        -((x - mus[k]) ** 2) / (2 * sigs[k] ** 2))
                asg.append(max(range(m), key=score))
            nm, ns, nw = [], [], []
            for k in range(m):
                seg = [x for x, a in zip(xs, asg) if a == k]
                if not seg:
                    nm.append(mus[k])
                    ns.append(sigs[k])
                    nw.append(0.0)
                    continue
                mu_k = sum(seg) / len(seg)
                var_k = sum((y - mu_k) ** 2 for y in seg) / len(seg)
                nm.append(mu_k)
                ns.append(max(var_k, 1e-12) ** 0.5)
                nw.append(len(seg) / N)
            mus, sigs, ws = nm, ns, nw
    # quantize params (declared grids): means -> lattice ints in-grid;
    lo, hi = -gv * 256, gv * 256
    qmus, clips = [], 0
    for mu in mus:
        v = math.floor(mu * 256 + 0.5)
        vc = max(lo, min(hi, v))
        if vc != v:
            clips += 1
        qmus.append(vc)
    qsigs = [min(SIGMAS, key=lambda g: abs(float(g) - s))
             for s in sigs]
    qw = []
    for k in range(m - 1):
        q16 = max(1, min(14, round(ws[k] * 16)))
        # keep the final (implicit) weight >= 1/16 by construction
        cap = 15 - sum(qw) - (m - 1 - (len(qw) + 1))
        q16 = min(q16, max(1, cap))
        qw.append(q16)
    qw_f = [q / 16.0 for q in qw]
    wfull = list(qw_f) + [1.0 - sum(qw_f)]
    mus_val = [v / 256.0 for v in qmus]
    sig_val = [float(s) for s in qsigs]
    lo_x, hi_x = float(-gv) - 1.0, float(gv) + 1.0
    preds = []
    for i in range(N):
        u = (i + 1) / (N + 1)
        qx = _mix_quantile(u, wfull, mus_val, sig_val, lo_x, hi_x)
        preds.append(math.floor(qx * 256 + 0.5))
    res = [bag[i] - preds[i] for i in range(N)]
    pbits = m * mb + m * 3 + (m - 1) * 4
    return {"family": "mix", "m": m,
            "params": {"mus": qmus, "sigs": [str(s) for s in qsigs],
                       "w": qw},
            "res": res, "pbits": pbits, "preds": preds,
            "clips": clips,
            "gv_params": (qmus, [str(s) for s in qsigs], qw)}


def fit_lookup(bag):
    return {"family": "lookup", "params": [], "res": list(bag),
            "pbits": 0, "preds": [0] * len(bag), "gv_params": []}


VARIANTS = ([("spline", k) for k in (2, 3, 4, 5, 8)]
            + [("mix", m) for m in (1, 2, 3)]
            + [("step", p) for p in (1, 2, 4, 8)])


# ---- rebuild (P-RECON: params -> preds -> +res) ----------------------

def rebuild(r, bag, gv):
    """Decoder path: recompute preds from the transmitted params
    alone, add residuals, compare against the sorted bag."""
    N = len(bag)
    if r["family"] == "spline":
        k = r["k"]
        knots = r["gv_params"]
        levels = ([F(0)] + [F(j, k + 1) for j in range(1, k + 1)]
                  + [F(1)])

        def Qhat(u):
            for a in range(len(levels) - 1):
                if levels[a] <= u <= levels[a + 1]:
                    pa, pb = levels[a], levels[a + 1]
                    va, vb = knots[a], knots[a + 1]
                    if pb == pa:
                        return va
                    q = F(va) + (u - pa) * F(vb - va, pb - pa)
                    return _rint(q)
            raise AssertionError("u outside [0,1]")
        preds = [Qhat(F(i, N + 1)) for i in range(1, N + 1)]
    elif r["family"] == "step":
        p = r["p"]
        vals = r["gv_params"]
        preds = []
        for i in range(N):
            u = F(i + 1, N + 1)
            preds.append(vals[min(p - 1, math.floor(u * p))])
    elif r["family"] == "mix":
        qmus, sig_strs, qw = r["gv_params"]
        m = len(qmus)
        qw_f = [q / 16.0 for q in qw]
        wfull = list(qw_f) + [1.0 - sum(qw_f)]
        mus_val = [v / 256.0 for v in qmus]
        sig_val = [float(F(s)) for s in sig_strs]
        lo_x, hi_x = float(-gv) - 1.0, float(gv) + 1.0
        preds = []
        for i in range(N):
            u = (i + 1) / (N + 1)
            qx = _mix_quantile(u, wfull, mus_val, sig_val, lo_x, hi_x)
            preds.append(math.floor(qx * 256 + 0.5))
    elif r["family"] == "lookup":
        preds = [0] * N
    else:
        raise AssertionError(r["family"])
    return [preds[i] + r["res"][i] for i in range(N)]


# ---- per-net evaluation ----------------------------------------------

def bag_floor(bag):
    N = len(bag)
    gv = grid_for(bag)
    mb = min_bits(gv)
    cb = count_bits(N)
    base_c = cb + GRID_BITS + HEADER_BITS

    gst = gap_stream(bag, gv)
    gc = Counter(gst)
    gNR, gDR = surprisal_ints(gc)
    L_gap = L_of(base_c, gNR, gDR)
    L_gap_strict = L_of(base_c + strict_table_bits(gc, mb, cb),
                       gNR, gDR)

    best = None
    skipped = 0
    for (fam, a) in VARIANTS:
        if fam == "spline":
            r = fit_spline(bag, a, mb)
        elif fam == "mix":
            r = fit_mix(bag, a, mb, gv)
        else:
            r = fit_step(bag, a, mb)
        if r is None:
            skipped += 1
            continue
        rc = Counter(r["res"])
        NR, DR = surprisal_ints(rc)
        tb = base_c + CHOICE_BITS + r["pbits"]
        L = L_of(tb, NR, DR)
        Ls = L_of(tb + strict_table_bits(rc, mb, cb), NR, DR)
        if best is None or (L, tb) < (best[0], best[1]):
            best = (L, tb, r, Ls)
    L_scheme, _tb, best_r, L_scheme_strict = best

    lu = fit_lookup(bag)
    luc = Counter(lu["res"])
    NRl, DRl = surprisal_ints(luc)
    L_lookup = L_of(base_c + CHOICE_BITS, NRl, DRl)

    vc = Counter(bag)
    NRv, DRv = surprisal_ints(vc)
    feats = {
        "N": N, "distinct": len(vc),
        "value_bits": [NRv, DRv], "gap_bits": [gNR, gDR],
        "grid": gv,
    }
    return {"L_scheme": L_scheme, "L_gap": L_gap,
            "L_lookup": L_lookup,
            "L_scheme_strict": L_scheme_strict,
            "L_gap_strict": L_gap_strict,
            "family": best_r["family"],
            "order": (best_r.get("k") or best_r.get("m")
                      or best_r.get("p")),
            "clips": best_r.get("clips", 0),
            "skipped_variants": skipped,
            "res_sha": hashlib.sha256(
                json.dumps(best_r["res"]).encode()).hexdigest()[:16],
            "features": feats,
            "_best": best_r, "win": L_scheme < L_gap}


# ---- smoke (frozen hand pins, per the dated amendment) ----------------

def smoke():
    print("== smoke: P-Q frozen hand pins ==")
    bag = [-256, 0, 0, 256]            # values -1, 0, 0, 1; N=4
    r = bag_floor(bag)

    # HC-Q1 baseline: B = 18 bits -> 3 bytes; NR/DR product form
    NRg, DRg = r["features"]["gap_bits"]
    check(NRg == 4 ** 4 and DRg == 2 ** 2 * 2 ** 2,
          f"HC-Q1 gap product form: {(NRg, DRg)}")
    check(r["L_gap"] == 3, f"HC-Q1 L_gap: {r['L_gap']}")

    # HC-Q2 spline k=2 pin (via the family fit directly)
    sp = fit_spline(bag, 2, 10)
    check(sp["params"] == [-256, 0, 0, 256],
          f"HC-Q2 knots: {sp['params']}")
    check(sp["res"] == [-154, 0, 0, 154],
          f"HC-Q2 residuals: {sp['res']}")
    NRs, DRs = surprisal_ints(Counter(sp["res"]))
    check(NRs == 4 ** 4 and DRs == 2 ** 2,
          f"HC-Q2 residual product form: {(NRs, DRs)}")
    check(L_of(14 + 4 + 40, NRs, DRs) == 8, "HC-Q2 spline L == 8")

    # HC-Q3 step p=1
    st = fit_step(bag, 1, 10)
    check(st["params"] == [0], f"HC-Q3 piece: {st['params']}")
    check(st["res"] == [-256, 0, 0, 256], f"HC-Q3 res: {st['res']}")
    check(L_of(14 + 4 + 10, 4 ** 4, 2 ** 2) == 5, "HC-Q3 L == 5")

    # HC-Q4 floor: 5 bytes, best = step-p1; spline k>=3 skipped
    check(r["L_scheme"] == 5, f"HC-Q4 L_scheme: {r['L_scheme']}")
    check(r["family"] == "step" and r["order"] == 1,
          f"HC-Q4 best: {r['family']} {r['order']}")
    check(r["skipped_variants"] == 4,
          f"HC-Q4 skips: {r['skipped_variants']}")

    # HC-Q5 lookup: 3 bytes, no win; strictly more bits than base
    check(r["L_lookup"] == 3, f"HC-Q5 L_lookup: {r['L_lookup']}")
    check(r["L_lookup"] >= r["L_gap"], "HC-Q5 no lookup win")
    check(not fits(18, 4 ** 4, 2 ** 2, 2),
          "HC-Q5 lookup beats baseline at 2 bytes? (must not)")
    check(fits(14, 4 ** 4, 2 ** 4, 3) and not fits(14, 4 ** 4, 2 ** 4, 2),
          "HC-Q5 baseline bit-level strictness")

    # HC-Q8 mixture m=1 structural + pin
    mx = fit_mix(bag, 1, 10, 1)
    check(mx["res"] == [-148, 32, -32, 148],
          f"HC-Q8 mix residuals: {mx['res']}")
    check(mx["pbits"] == 13, f"HC-Q8 pbits: {mx['pbits']}")
    check(L_of(14 + 4 + 13, 4 ** 4, 1) == 5, "HC-Q8 mix L == 5")

    # HC-Q1s strict accounting pin
    check(r["L_gap_strict"] == 6, f"HC-Q1s strict: {r['L_gap_strict']}")

    # HC-Q7 determinism: double-eval identical
    sp2 = fit_spline(bag, 2, 10)
    mx2 = fit_mix(bag, 1, 10, 1)
    check(sp2["res"] == sp["res"], "HC-Q7 spline determinism")
    check(mx2["res"] == mx["res"], "HC-Q7 mixture determinism")

    # HC-Q6 RED-residual + P-RECON on the pin bag
    rec = rebuild(r["_best"], bag, 1)
    check(rec == bag, "P-RECON pin: byte-equal rebuild")
    bad = dict(r["_best"])
    bad["res"] = list(r["_best"]["res"])
    bad["res"][0] += 1
    rec_bad = rebuild(bad, bag, 1)
    check(rec_bad != bag, "RED-residual: corrupted residual detected")

    # RED-float on the value path
    try:
        lat(0.5)
        check(False, "RED-float: float accepted")
    except TypeError:
        check(True, "RED-float raised")

    print(f"smoke: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    return len(FAILS) == 0


# ---- production -------------------------------------------------------

def production():
    t0 = time.time()
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(not WPH.FAILS, "P1-P4 loader controls (WP-H imported)")

    nets = {}
    lookup_wins = []
    for tag in sorted(trained):
        net = trained[tag]["net"]
        layers8 = quantize_layers(net.layers, PN1.B)
        bag = bag_of(layers8)
        bag2 = bag_of_rev(layers8)
        check(bag == bag2, f"P-BAG {tag}: double traversal")

        r = bag_floor(bag)

        # P-RECON: decoder-path rebuild byte-equal
        gv = r["features"]["grid"]
        rec = rebuild(r["_best"], bag, gv)
        check(rec == bag, f"P-RECON {tag}: byte-equal bag rebuild")
        r_out = {k: v for k, v in r.items() if k != "_best"}
        r_out["win"] = r_out["L_scheme"] < r_out["L_gap"]
        r_out["strict_win"] = (r_out["L_scheme_strict"]
                               < r_out["L_gap_strict"])
        r_out["const"] = tag in CONST_TAGS
        r_out["ent_bytes_b8"] = WPH_JSON["trained"][tag]["ent_bytes_b8"]
        if r_out["L_lookup"] < r_out["L_gap"]:
            lookup_wins.append(tag)
        nets[tag] = r_out

    # P-GAPNEST: the lookup control never wins (recorded finding
    # if it ever does — expected never, per the addendum)
    check(not lookup_wins,
          f"P-GAPNEST: lookup beat the gap baseline on "
          f"{lookup_wins}")

    # P-CONST: the 14 trained const tags reproduce (imported)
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
          f"P-CONST: {len(my_const)} vs {len(CONST_TAGS)}")

    fight = [t for t in sorted(nets) if t not in CONST_TAGS]
    wins = [t for t in fight if nets[t]["win"]]
    unbeaten = [t for t in fight if not nets[t]["win"]]
    W_bar = len(wins) >= 8
    K_bar = len(unbeaten) >= 15
    verdict = ("W-Q" if W_bar and not K_bar else
               "K-Q" if K_bar and not W_bar else "MIXED")
    return {
        "nets": nets, "n_fight": len(fight), "wins": len(wins),
        "unbeaten": len(unbeaten), "W_bar": W_bar, "K_bar": K_bar,
        "verdict": verdict,
        "wins_list": wins,
        "strict_wins_list": [t for t in wins
                             if nets[t]["strict_win"]],
        "pconst_ok": my_const == CONST_TAGS,
        "random_const_context": sorted(rand_const),
        "lookup_wins": lookup_wins,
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
    with open(os.path.join(HERE, "results-pq.json"), "w") as fh:
        fh.write(s1 + "\n")
    rep = [f"# P-Q report (executor-run {time.strftime('%Y-%m-%d %H:%')}"
           f"; pass1 {t1:.1f}s)",
           "",
           f"- verdict: {r1['verdict']} (W bar >= 8/22: {r1['wins']}"
           f" wins; K bar >= 15/22: {r1['unbeaten']} unbeaten)",
           f"- strict-accounting wins: {r1['strict_wins_list']}",
           f"- lookup control wins: {r1['lookup_wins']}",
           f"- controls: {N_CHECKS[0]} checks, 0 fails; P-DET"
           " byte-identical double-run",
           "",
           "| net | L_scheme | L_gap | Lsch_s | Lgap_s | fam |"
           " ord | N | dist | win |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for tag in sorted(r1["nets"]):
        v = r1["nets"][tag]
        rep.append(
            f"| {tag} | {v['L_scheme']} | {v['L_gap']} | "
            f"{v['L_scheme_strict']} | {v['L_gap_strict']} | "
            f"{v['family']} | {v['order']} | {v['features']['N']}"
            f" | {v['features']['distinct']} | "
            f"{'Y' if v['win'] else 'n'} |")
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    print(f"P-Q COMPLETE: {r1['verdict']}; {N_CHECKS[0]} checks 0 fails")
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
