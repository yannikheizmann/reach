#!/usr/bin/env python3
"""Exp-005: fingerprint boundary cases + KM (output-dead kink-move)
verification. M003 lemmas under mechanical test; exact arithmetic."""

import importlib.util
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP4 = os.path.normpath(os.path.join(HERE, "..", "exp-004-nonidentifiable-pairs"))

spec4 = importlib.util.spec_from_file_location("run_exp004", os.path.join(EXP4, "run_exp004.py"))
e4 = importlib.util.module_from_spec(spec4)
spec4.loader.exec_module(e4)

rp = e4.rp
e2b = e4.e2b
e3 = e4.e3
F = Fraction


def net_fingerprint(net):
    """{state_key: classified} restricted to full-dim-witnessed states."""
    _, classified, _ = e4.terminal_states_with_witnesses(net)
    return {k for k, c in classified.items() if c["full_dim_witness"]}


def net_structure(net):
    """Naive terminal set, feasible/full-dim joint bits, full-dim edge
    targets, fingerprint."""
    levels = e3.build_dadd_full(net)
    regions, _ = e4.full_pattern_regions(net)
    feasible_bits = sorted(bits for bits, dim in regions.items() if dim is not None)
    full_dim_bits = sorted(bits for bits, dim in regions.items() if dim == 2)
    naive_terminal = levels[-1]["states"]
    edge_targets = set()
    for (key, bits), k2 in levels[0]["trans"].items():
        if regions[bits] == 2:
            edge_targets.add(k2)
    return {
        "feasible_bits": sorted(str(b) for b in feasible_bits),
        "n_feasible": len(feasible_bits),
        "n_full_dim": len(full_dim_bits),
        "naive_terminal": sorted(str(t) for t in naive_terminal),
        "full_dim_edge_targets": sorted(str(t) for t in edge_targets),
        "fingerprint": sorted(str(t) for t in net_fingerprint(net)),
    }


def main():
    results = {}

    # ---------- (F) thin-face pair ----------
    netS = rp.Net([2, 1, 1], [
        ([[F(1), F(0)]], [F(-2)]),
        ([[F(1)]], [F(0)]),
    ])
    netZ = rp.Net([2, 1, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
    ])
    stS = net_structure(netS)
    stZ = net_structure(netZ)
    results["thinface"] = {
        "func_equal": e3.func_equal_sample(netS, netZ, n=500),
        "naive_terminal_S": stS["naive_terminal"],
        "naive_terminal_Z": stZ["naive_terminal"],
        "naive_terminal_equal": stS["naive_terminal"] == stZ["naive_terminal"],
        "fp_S": stS["fingerprint"],
        "fp_Z": stZ["fingerprint"],
        "fp_equal": stS["fingerprint"] == stZ["fingerprint"],
    }

    # ---------- (K) KM trio ----------
    def km_net(b1):
        return rp.Net([2, 3, 1], [
            ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)]], [b1, F(0), F(0)]),
            ([[F(0), F(1), F(0)]], [F(0)]),
        ])

    K0, K1, K3 = km_net(F(0)), km_net(F(-1)), km_net(F(-3))
    stK0, stK1, stK3 = net_structure(K0), net_structure(K1), net_structure(K3)
    results["km"] = {
        "func_equal_01": e3.func_equal_sample(K0, K1, n=500),
        "func_equal_03": e3.func_equal_sample(K0, K3, n=500),
        "n_feasible_combos": [stK0["n_feasible"], stK1["n_feasible"], stK3["n_feasible"]],
        "joint_sets_pairwise_different": (
            stK0["feasible_bits"] != stK1["feasible_bits"]
            and stK0["feasible_bits"] != stK3["feasible_bits"]
            and stK1["feasible_bits"] != stK3["feasible_bits"]),
        "terminal_sets": [stK0["naive_terminal"], stK1["naive_terminal"], stK3["naive_terminal"]],
        "terminal_sets_equal": (
            stK0["naive_terminal"] == stK1["naive_terminal"] == stK3["naive_terminal"]),
        "full_dim_edge_targets": [stK0["full_dim_edge_targets"],
                                  stK1["full_dim_edge_targets"],
                                  stK3["full_dim_edge_targets"]],
        "full_dim_edges_equal": (
            stK0["full_dim_edge_targets"] == stK1["full_dim_edge_targets"]
            == stK3["full_dim_edge_targets"]),
        "structure_detail": {"K0": stK0, "K1": stK1, "K3": stK3},
    }

    # ---------- (A) fingerprint-bound pair ----------
    netP = rp.Net([2, 2, 1], [
        ([[F(1), F(0)], [F(-1), F(0)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ])
    netM = rp.Net([2, 2, 1], [
        ([[F(1), F(0)], [F(-1), F(0)]], [F(0), F(0)]),
        ([[F(-1), F(-1)]], [F(0)]),
    ])
    stP, stM = net_structure(netP), net_structure(netM)
    levP = e3.build_dadd_full(netP)
    levM = e3.build_dadd_full(netM)
    keyP = list(levP[0]["states"])[0]
    keyM = list(levM[0]["states"])[0]
    assignP = {bits: k2 for (k, bits), k2 in levP[0]["trans"].items() if k == keyP}
    assignM = {bits: k2 for (k, bits), k2 in levM[0]["trans"].items() if k == keyM}
    joint_assign_differs = any(assignP[b] != assignM[b] for b in assignP if b in assignM)
    results["absbound"] = {
        "func_equal": e3.func_equal_sample(netP, netM, n=500),
        "naive_terminal_P": stP["naive_terminal"],
        "naive_terminal_M": stM["naive_terminal"],
        "naive_terminal_equal": stP["naive_terminal"] == stM["naive_terminal"],
        "fp_P": stP["fingerprint"],
        "fp_M": stM["fingerprint"],
        "fp_equal": stP["fingerprint"] == stM["fingerprint"],
        "joint_assignment_differs": joint_assign_differs,
    }

    # ---------- (R) fingerprint equality replay on documented pairs ----------
    T1 = rp.Net([2, 3, 1], [
        ([[F(1), F(1)], [F(-1), F(0)], [F(0), F(-1)]], [F(-2), F(-1), F(-1)]),
        ([[F(1), F(1), F(1)]], [F(-6)]),
    ])
    T2 = rp.Net([2, 3, 1], [
        ([[F(-1), F(-1)], [F(1), F(0)], [F(0), F(1)]], [F(2), F(1), F(1)]),
        ([[F(1), F(1), F(1)]], [F(-10)]),
    ])
    NA = rp.Net([2, 3, 1], [
        ([[F(1), F(0)], [F(1), F(0)], [F(0), F(1)]], [F(0), F(0), F(1)]),
        ([[F(1), F(2), F(1)]], [F(0)]),
    ])
    NB = rp.Net([2, 3, 1], [
        ([[F(1), F(0)], [F(1), F(0)], [F(0), F(1)]], [F(0), F(0), F(1)]),
        ([[F(3), F(0), F(1)]], [F(0)]),
    ])
    results["replay"] = {
        "twins_fp_equal": net_fingerprint(T1) == net_fingerprint(T2),
        "twins_fp_size": len(net_fingerprint(T1)),
        "dupes_fp_equal": net_fingerprint(NA) == net_fingerprint(NB),
        "dupes_fp_size": len(net_fingerprint(NA)),
    }

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
