#!/usr/bin/env python3
"""executor.py — H038 arms 3-4 (probe P-J38): joint (slicing x
index) selection under the total-description objective, at toy
scale (frozen prereg: audits/h038-joint-slicing-index/skeleton.md;
hypotheses/H038; the MOTHER-FORMULATION's unprobed half). Per
net: enumerate the 18 restricted slicings (rows/cols/whole per
W-tensor, 1x1 excluded = banked P-Q/P-W1), form same-shape groups
(shared-space clause; biases always the scalar group), fit the
P-W1 curve families G0/G1/G2/G3/K2/K3 by EXACT rational LSQ in
the normalized index coordinate, quantize coefficients to the
DATA lattice, price everything (slicing instructions + grid +
family + coefficients + residual surprisal + sparse-index
combinatorial factor) with the EXACT integer-power machinery
IMPORTED from the committed P-Q executor (sha-pinned — the same
adjudication the P-Q run used), and compare against the banked
ent_bytes_b8 row-zero baseline. Exact lattice residuals =>
restoration byte-exact => certified error 0. Arm 3 = consecutive
indices; arm 4 = full sparse-index enumeration (T=10) within the
top-4 slicings by arm-3 bytes (declared pruning). Exit 0 clean /
1 control failure / 2 crash."""

import hashlib
import itertools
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


# The P-Q executor: committed (bd34fa3), smoke-pinned, and the
# adjudication machinery of record for the K-Q landing.
PQ = _assert_load("pq", os.path.join(
    ROOT, "audits", "pq-sorted-bag-quantile", "executor.py"),
    "d4b890e4ea4d0368")

fits = PQ.fits
L_of = PQ.L_of
surprisal_ints = PQ.surprisal_ints
lat = PQ.lat
_rint = PQ._rint
min_bits = PQ.min_bits
PN1 = PQ.PN1
WPH = PQ.WPH
quantize_layers = PQ.quantize_layers
build_ipnet = PQ.build_ipnet
certified_error = PQ.certified_error
net_eval = PQ.net_eval
CONST_TAGS = PQ.CONST_TAGS
WPH_JSON = PQ.WPH_JSON

HEADER_BITS = 8
GRID_BITS = 3
GRID_VALS = [1, 2, 4, 8, 16, 32, 64]     # value units; 7 -> 3 bits
FAM_BITS = 3                              # 6 families
T_SPARSE = 10
TOP_K = 4
FAMILIES = ["G0", "G1", "G2", "G3", "K2", "K3"]
N_COEFS = {"G0": 1, "G1": 2, "G2": 3, "G3": 4, "K2": 4, "K3": 5}


def basis(fam, s):
    def hinge(x):
        return x if x > 0 else F(0)
    if fam == "G0":
        return [F(1)]
    if fam == "G1":
        return [F(1), s]
    if fam == "G2":
        return [F(1), s, s * s]
    if fam == "G3":
        return [F(1), s, s * s, s * s * s]
    if fam == "K2":
        return [F(1), s, hinge(s - F(1, 3)), hinge(s - F(1, 2))]
    if fam == "K3":
        return [F(1), s, hinge(s - F(1, 4)), hinge(s - F(1, 2)),
                hinge(s - F(3, 4))]
    raise AssertionError(fam)


def bits_leq(i1, n1, d1, i2, n2, d2):
    """i1 + log2(n1/d1) <= i2 + log2(n2/d2), exactly."""
    return (n1 * d2 << i1) <= (n2 * d1 << i2)


def lsq_solve(A, b):
    """Exact LSQ via normal equations + pivoted Gauss (Fractions).
    Returns the solution list or None if singular."""
    n = len(A)
    m = len(A[0])
    AtA = [[sum(A[i][k] * A[i][j] for i in range(n)) for j in range(m)]
           for k in range(m)]
    Atb = [sum(A[i][k] * b[i] for i in range(n)) for k in range(m)]
    M = [AtA[k][:] + [Atb[k]] for k in range(m)]
    for col in range(m):
        piv = max(range(col, m), key=lambda r: abs(M[r][col]))
        if M[piv][col] == 0:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = M[col][col]
        M[col] = [v / inv for v in M[col]]
        for r in range(m):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][j] - f * M[col][j] for j in range(m + 1)]
    return [M[k][m] for k in range(m)]


def fit_group(blocks, fam, t_seq):
    """blocks: list of lattice-int lists (each length d); t_seq:
    strictly increasing ints. Returns an entry dict or None."""
    n = len(blocks)
    d = len(blocks[0])
    if n < N_COEFS[fam]:
        return None
    if n == 1:
        s_list = [F(0)]
    else:
        span = t_seq[-1] - t_seq[0]
        if span <= 0:
            return None
        s_list = [F(t - t_seq[0], span) for t in t_seq]
    A = [basis(fam, s) for s in s_list]
    sols = []
    for j in range(d):
        b = [blk[j] for blk in blocks]
        sol = lsq_solve(A, b)
        if sol is None:
            return None
        sols.append(sol)
    c_ints = [[_rint(c) for c in sol] for sol in sols]
    flat = [c for row in c_ints for c in row]
    gv = None
    for g in GRID_VALS:
        if all(abs(c) <= g * 256 for c in flat):
            gv = g
            break
    if gv is None:
        return None                      # off the coefficient ladder
    preds = []
    for i in range(n):
        row = []
        for j in range(d):
            val = F(0)
            for k in range(len(A[i])):
                val += c_ints[j][k] * A[i][k]
            row.append(_rint(val))
        preds.append(row)
    res = [[blocks[i][j] - preds[i][j] for j in range(d)]
           for i in range(n)]
    res_flat = [x for row in res for x in row]
    return {"fam": fam, "t": tuple(t_seq), "n": n, "d": d,
            "c_ints": c_ints, "preds": preds, "res": res,
            "res_flat": res_flat, "gv": gv, "sparse": False}


def entry_parts(ent, gv, sparse_charge):
    """(int_bits, NR, DR) for a group entry priced at grid gv."""
    NRr, DRr = surprisal_ints(Counter(ent["res_flat"])) \
        if ent["res_flat"] else (1, 1)
    ib = FAM_BITS + N_COEFS[ent["fam"]] * ent["d"] * min_bits(gv)
    if ent["sparse"]:
        NRr = NRr * sparse_charge
    return ib, NRr, DRr


def w_options(r, c):
    opts = []
    for name in ("rows", "cols", "whole"):
        if name == "rows" and r == 1:
            continue                     # rows of 1 row == whole
        if name == "cols" and c == 1:
            continue                     # cols of 1 col == whole
        opts.append(name)
    return opts


def slice_W(W, mode):
    r = len(W)
    c = len(W[0])
    if mode == "rows":
        return [row[:] for row in W]
    if mode == "cols":
        return [[W[i][j] for i in range(r)] for j in range(c)]
    return [[W[i][j] for i in range(r) for j in range(c)]]


def groups_for(modes, Ws, bs):
    """Same-shape groups (shared space); canonical structural
    order: W tensors in layer order, blocks in order, then the
    bias scalars in layer order. Returns (groups, prov) where
    groups[d] = block list and prov[d] = placement list."""
    groups = {}
    prov = {}
    for li, mode in enumerate(modes):
        blocks = slice_W(Ws[li], mode)
        for bi, blk in enumerate(blocks):
            d = len(blk)
            groups.setdefault(d, []).append(blk)
            prov.setdefault(d, []).append(("W", li, mode, bi))
    for li, b in enumerate(bs):
        for bi, x in enumerate(b):
            groups.setdefault(1, []).append([x])
            prov.setdefault(1, []).append(("b", li, None, bi))
    return groups, prov


def group_entries(blocks, fam, with_sparse):
    """All index-map entries for one group + family."""
    n = len(blocks)
    ents = []
    e = fit_group(blocks, fam, list(range(1, n + 1)))
    if e is not None:
        ents.append(e)
    if with_sparse and 3 <= n <= 6:
        for t in itertools.combinations(range(1, T_SPARSE + 1), n):
            if t == tuple(range(1, n + 1)):
                continue                 # the free canonical map
            e = fit_group(blocks, fam, list(t))
            if e is not None:
                e["sparse"] = True
                ents.append(e)
    return ents


def eval_candidate(modes, Ws, bs, with_sparse):
    """Best (gv*, per-group choices, L) for one slicing.
    Returns dict or None."""
    groups, prov = groups_for(modes, Ws, bs)
    if not groups:
        return None
    pool = {}
    for d in sorted(groups):
        pool[d] = []
        for fam in FAMILIES:
            pool[d].extend(
                group_entries(groups[d], fam, with_sparse))
        if not pool[d]:
            return None                  # no valid family at all
    slice_bits = 0
    for li in range(len(Ws)):
        k = len(w_options(len(Ws[li]), len(Ws[li][0])))
        slice_bits += (k - 1).bit_length()
    base = HEADER_BITS + slice_bits + GRID_BITS
    best = None
    for gv in GRID_VALS:
        tot_int = base
        NRp, DRp = 1, 1
        choices = {}
        ok = True
        for d in sorted(groups):
            n = len(groups[d])
            sparse_charge = math.comb(T_SPARSE, n)
            gb = None
            for ent in pool[d]:
                if ent["gv"] > gv:
                    continue
                ib, NR, DR = entry_parts(ent, gv, sparse_charge)
                if gb is None or bits_leq(
                        ib, NR, DR, gb[0], gb[1], gb[2]):
                    if gb is None or not bits_leq(
                            gb[0], gb[1], gb[2], ib, NR, DR):
                        gb = (ib, NR, DR, ent)
            if gb is None:
                ok = False
                break
            tot_int += gb[0]
            NRp *= gb[1]
            DRp *= gb[2]
            choices[d] = gb[3]
        if not ok:
            continue
        L = L_of(tot_int, NRp, DRp)
        if best is None or (L, gv) < (best["L"], best["gv"]):
            best = {"L": L, "tot_int": tot_int, "NR": NRp,
                    "DR": DRp, "gv": gv, "choices": choices,
                    "groups": groups, "prov": prov,
                    "slice_bits": slice_bits}
    return best


def rebuild(best, Ws, bs):
    """Decoder-path rebuild from the chosen candidate."""
    shapes = [(len(W), len(W[0])) for W in Ws]
    Wrec = [[[None] * c for _ in range(r)] for (r, c) in shapes]
    brec = [[None] * len(b) for b in bs]
    for d, ent in best["choices"].items():
        for i in range(ent["n"]):
            blk = [ent["preds"][i][j] + ent["res"][i][j]
                   for j in range(ent["d"])]
            kind, li, m, bi = best["prov"][d][i]
            if kind == "W":
                if m == "rows":
                    Wrec[li][bi] = blk[:]
                elif m == "cols":
                    for x in range(len(blk)):
                        Wrec[li][x][bi] = blk[x]
                else:                     # whole
                    r, c = shapes[li]
                    for x in range(r):
                        for y in range(c):
                            Wrec[li][x][y] = blk[x * c + y]
            else:
                brec[li][bi] = blk[0]
    return Wrec, brec


# ---- smoke (frozen hand pins, per the skeleton) ----------------

def smoke():
    print("== smoke: P-J38 frozen hand pins ==")
    # HC-A: G1 exact line
    e = fit_group([[0], [256], [512]], "G1", [1, 2, 3])
    check(e is not None and e["c_ints"] == [[0, 512]],
          f"HC-A coefs: {e['c_ints'] if e else None}")
    check(e["res_flat"] == [0, 0, 0], f"HC-A residuals: {e['res_flat']}")
    # HC-B: G1 + gap, quantization path
    e = fit_group([[0], [256], [512]], "G1", [1, 2, 4])
    check(e["c_ints"] == [[37, 494]], f"HC-B coefs: {e['c_ints']}")
    check(e["res_flat"] == [-37, 54, -19],
          f"HC-B residuals: {e['res_flat']}")
    NR, DR = surprisal_ints(Counter(e["res_flat"]))
    check(NR == 27 and DR == 1, f"HC-B product form: {(NR, DR)}")
    # HC-C: G2 exact quadratic
    e = fit_group([[0], [256], [768]], "G2", [1, 2, 3])
    check(e["c_ints"] == [[0, 256, 512]], f"HC-C coefs: {e['c_ints']}")
    check(e["res_flat"] == [0, 0, 0], f"HC-C residuals: {e['res_flat']}")
    # HC-D: K2 exact spline
    e = fit_group([[0], [0], [256], [256]], "K2", [1, 2, 3, 4])
    check(e["c_ints"] == [[0, 0, 1536, -1536]],
          f"HC-D coefs: {e['c_ints']}")
    check(e["res_flat"] == [0, 0, 0, 0], f"HC-D residuals: {e['res_flat']}")
    # HC-E: combinatorial charge
    seqs = [t for t in itertools.combinations(range(1, 11), 3)
            if t != (1, 2, 3)]
    check(len(seqs) == 119 and math.comb(10, 3) == 120,
          "HC-E sparse enumeration count")
    # HC-F: net-level byte pin (min_bits(2) = 11 -> 41 bits -> 6 bytes)
    check(L_of(41, 1, 1) == 6, "HC-F L == 6 (41 bits)")
    check(min_bits(2) == 11, "HC-F min_bits(2) == 11")
    # HC-G: degenerate single-block group
    e = fit_group([[256]], "G0", [1])
    check(e is not None and e["c_ints"] == [[256]]
          and e["res_flat"] == [0], "HC-G single-block G0")
    check(fit_group([[256], [0]], "G1", [1, 2]) is not None
          and fit_group([[256]], "G1", [1]) is None,
          "HC-G validity: n_g < n_coefs skipped")
    # HC-H: family validity skips
    check(fit_group([[1], [2]], "G2", [1, 2]) is None,
          "HC-H G2 at n=2 skipped")
    check(fit_group([[1], [2], [3]], "K2", [1, 2, 3]) is None,
          "HC-H K2 at n=3 skipped")
    # bits_leq helper pins
    check(bits_leq(39, 1, 1, 39, 2, 1) and
          not bits_leq(40, 2, 1, 39, 1, 1), "bits_leq hand cases")
    # hand-net P-RECON + determinism
    Ws = [[[256, -256], [0, 512]]]
    bs = [[128, -128]]
    best = eval_candidate(("rows",), Ws, bs, with_sparse=False)
    check(best is not None, "hand-net eval")
    Wrec, brec = rebuild(best, Ws, bs)
    check(Wrec == Ws and brec == bs, "hand-net P-RECON byte-equal")
    best2 = eval_candidate(("rows",), Ws, bs, with_sparse=False)
    check(best2["L"] == best["L"] and best2["tot_int"] == best["tot_int"]
          and best2["NR"] == best["NR"] and best2["DR"] == best["DR"],
          "hand-net determinism")
    # HC-I: placement-path pins for ALL three modes (the
    # whole-mode placement defect was caught by the first corpus
    # fire — a smoke coverage gap, now closed)
    for m in ("cols", "whole"):
        bm = eval_candidate((m,), Ws, bs, with_sparse=False)
        check(bm is not None, f"HC-I hand-net eval ({m})")
        if bm is not None:
            Wm, bm2 = rebuild(bm, Ws, bs)
            check(Wm == Ws and bm2 == bs,
                  f"HC-I hand-net P-RECON ({m}) byte-equal")
    # RED-residual + RED-float
    ent = list(best["choices"].values())[0]
    if ent["n"] >= 1 and ent["d"] >= 1:
        ent["res"][0][0] += 1
        Wr, br = rebuild(best, Ws, bs)
        check(Wr != Ws or br != bs, "RED-residual detected")
        ent["res"][0][0] -= 1
    try:
        lat(0.5)
        check(False, "RED-float: float accepted")
    except TypeError:
        check(True, "RED-float raised")
    print(f"smoke: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    return len(FAILS) == 0


# ---- production -------------------------------------------------------

def net_record(tag, net):
    layers8 = quantize_layers(net.layers, PN1.B)
    Ws = [[[lat(x) for x in row] for row in W] for (W, b) in layers8]
    bs = [[lat(x) for x in b] for (W, b) in layers8]
    # P-BAG: reversed traversal
    bag_f = [x for W in Ws for row in W for x in row] + \
        [x for b in bs for x in b]
    bag_r = [x for b in reversed(bs) for x in reversed(b)] + \
        [x for W in reversed(Ws) for row in reversed(W)
         for x in reversed(row)]
    check(Counter(bag_f) == Counter(bag_r), f"P-BAG {tag}")

    opts = [w_options(len(W), len(W[0])) for W in Ws]
    cands = []
    for modes in itertools.product(*opts):
        r = eval_candidate(modes, Ws, bs, with_sparse=False)
        if r is not None:
            r["modes"] = modes
            cands.append(r)
    check(cands, f"candidates {tag}: at least one valid slicing")
    cands.sort(key=lambda r: (r["L"], r["tot_int"]))
    top = cands[:TOP_K]
    arm4 = []
    for r in top:
        r4 = eval_candidate(r["modes"], Ws, bs, with_sparse=True)
        if r4 is not None:
            r4["modes"] = r["modes"]
            r4["arm4"] = True
            arm4.append(r4)
    best = min(cands + arm4, key=lambda r: (r["L"], r["tot_int"]))
    arm = "4" if best.get("arm4") else "3"

    # P-RECON: decoder-path rebuild byte-equal + certified 0
    Wrec, brec = rebuild(best, Ws, bs)
    check(Wrec == Ws and brec == bs, f"P-RECON {tag}: byte-equal")
    layers_rec = [([
        [F(Wrec[li][i][j], 256) for j in range(len(Wrec[li][i]))]
        for i in range(len(Wrec[li]))],
        [F(x, 256) for x in brec[li]]) for li in range(len(Ws))]
    A1 = build_ipnet(net.sizes, layers_rec)
    A2 = build_ipnet(net.sizes, layers8)   # the quantized net
    err, _ = certified_error(A1, A2)
    check(err == 0, f"P-RECON {tag}: certified error 0")

    ent_bytes = WPH_JSON["trained"][tag]["ent_bytes_b8"]
    L = best["L"]
    fams = "/".join(sorted({c["fam"] for c in
                            best["choices"].values()}))
    ns_sparse = sorted([len(v) for d, v in best["groups"].items()
                        if len(v) > 6])
    return {
        "L_best": L, "L_arm3": cands[0]["L"], "ent": ent_bytes,
        "win": L < ent_bytes, "arm": arm, "modes": list(best["modes"]),
        "gv": best["gv"], "fams": fams, "n_params": len(bag_f),
        "arm3_only_groups": ns_sparse,
        "margin": ent_bytes - L,
    }


def production():
    t0 = time.time()
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(not WPH.FAILS, "P1-P4 loader controls (WP-H imported)")
    nets = {}
    sens = []
    for tag in sorted(trained):
        rec = net_record(tag, trained[tag]["net"])
        rec["const"] = tag in CONST_TAGS
        nets[tag] = rec
        if rec["win"] and rec["margin"] <= 1:
            sens.append(tag)
    # P-CONST: the 14 trained const tags reproduce (imported)
    my_const = set()
    for tag in sorted(trained):
        net = trained[tag]["net"]
        A = build_ipnet(net.sizes, net.layers)
        f0 = net_eval(net, (F(0), F(0)))
        C = build_ipnet([2, 0, 0, 1],
                        [([], []), ([], []), ([[]], [f0])])
        e, _ = certified_error(A, C)
        if e == 0:
            my_const.add(tag)
    check(my_const == CONST_TAGS,
          f"P-CONST: {len(my_const)} vs {len(CONST_TAGS)}")
    fight = [t for t in sorted(nets) if not nets[t]["const"]]
    wins = [t for t in fight if nets[t]["win"]]
    unbeaten = [t for t in fight if not nets[t]["win"]]
    W_bar = len(wins) >= 8
    K_bar = len(unbeaten) >= 15
    verdict = ("W-J38" if W_bar and not K_bar else
               "K-J38" if K_bar and not W_bar else "MIXED")
    return {
        "nets": nets, "n_fight": len(fight), "wins": len(wins),
        "unbeaten": len(unbeaten), "W_bar": W_bar, "K_bar": K_bar,
        "verdict": verdict, "wins_list": wins,
        "sensitivity_flagged": sens,
        "pconst_ok": my_const == CONST_TAGS,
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
    with open(os.path.join(HERE, "results-pj38.json"), "w") as fh:
        fh.write(s1 + "\n")
    rep = [f"# P-J38 report (executor-run {time.strftime('%Y-%m-%d %H:%M')}"
           f"; pass1 {t1:.1f}s)",
           "",
           f"- verdict: {r1['verdict']} (W bar >= 8/22: {r1['wins']}"
           f" wins; K bar >= 15/22: {r1['unbeaten']} unbeaten)",
           f"- sensitivity-flagged wins (margin <= 1 B): "
           f"{r1['sensitivity_flagged']}",
           f"- controls: {N_CHECKS[0]} checks, 0 fails; P-DET "
           "byte-identical double-run",
           "",
           "| net | L_best | L_arm3 | ent | arm | modes | fams |"
           " gv | win |",
           "|---|---|---|---|---|---|---|---|---|"]
    for tag in sorted(r1["nets"]):
        v = r1["nets"][tag]
        rep.append(
            f"| {tag}{' *c*' if v['const'] else ''} "
            f"| {v['L_best']} | {v['L_arm3']} | {v['ent']} | "
            f"{v['arm']} | {'/'.join(v['modes'])} | {v['fams']} "
            f"| {v['gv']} | {'Y' if v['win'] else 'n'} |")
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    print(f"P-J38 COMPLETE: {r1['verdict']}; "
          f"{N_CHECKS[0]} checks 0 fails")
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
