#!/usr/bin/env python3
"""Exp-008: gauge-at-depth. Mechanical check of the interface
computation (M003 Lemma 4.6-to-be): a level-h BBM-Def-3 gauge element
(permutation + positive rescalings) leaves all levels > h state keys
LITERALLY equal, renames level-h keys, preserves all accumulated
regions, and leaves terminal keys/maps literally equal.

N  = [2,3,2,1] base net
N' = level-1 gauge of N   (lambda=(2,3,1/2), phi=swap(1,2))
N'' = N' + level-2 gauge (lambda=(3,1/4), phi=id)
Exact arithmetic; predictions in README.md."""

import importlib.util
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))
EXP4 = os.path.normpath(os.path.join(HERE, "..", "exp-004-nonidentifiable-pairs"))

spec7 = importlib.util.spec_from_file_location("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e7 = importlib.util.module_from_spec(spec7)
spec7.loader.exec_module(e7)

e4 = e7.e4
rp = e4.rp
e3 = e4.e3
e2b = e4.e2b
F = Fraction

deep_path_data = e7.deep_path_data
deep_fingerprint = e7.deep_fingerprint


# ------------------------------------------------------------- nets --

def R(*rows):
    return [[F(x) for x in row] for row in rows]


N = rp.Net([2, 3, 2, 1], [
    (R((1, 0), (0, 1), (1, 1)), [F(0), F(1, 2), F(-1)]),
    (R((1, -1, 2), (0, 1, -1)), [F(1), F(-1, 2)]),
    ([[F(1), F(2)]], [F(3, 4)]),
])

# level-1 gauge: lambda=(2,3,1/2), phi=swap(1,2)
NP = rp.Net([2, 3, 2, 1], [
    ([[F(0), F(2)], [F(3), F(0)], [F(1, 2), F(1, 2)]],
     [F(1), F(0), F(-1, 2)]),
    ([[F(-1, 2), F(1, 3), F(4)], [F(1, 2), F(0), F(-2)]],
     [F(1), F(-1, 2)]),
    ([[F(1), F(2)]], [F(3, 4)]),
])

# level-2 gauge on top: lambda2=(3,1/4), phi2=id
NPP = rp.Net([2, 3, 2, 1], [
    ([[F(0), F(2)], [F(3), F(0)], [F(1, 2), F(1, 2)]],
     [F(1), F(0), F(-1, 2)]),
    ([[F(-3, 2), F(1), F(12)], [F(1, 8), F(0), F(-1, 2)]],
     [F(3), F(-1, 8)]),
    ([[F(1, 3), F(8)]], [F(3, 4)]),
])

PHI1 = (1, 0, 2)   # phi1(j) in 0-indexed: unit j of N' is N's unit PHI1[j]
LAM1 = (F(2), F(3), F(1, 2))
LAM2 = (F(3), F(1, 4))


def phi_apply(phi, s):
    return tuple(s[phi[j]] for j in range(len(phi)))


def scale_sigma(sigma, lam, phi=None):
    """Row-rescale (and optionally row-permute) a masked-form tuple."""
    M, v = sigma
    n = len(M)
    rows = []
    biases = []
    for j in range(n):
        src = j if phi is None else phi[j]
        rows.append([lam[j] * x for x in M[src]])
        biases.append(lam[j] * v[src])
    return (rows, biases)


def main():
    pd = {name: deep_path_data(net) for name, net in
          (("N", N), ("NP", NP), ("NPP", NPP))}

    # P-1: function equality
    func_eq = {
        "N_vs_NP": e3.func_equal_sample(N, NP, n=500),
        "N_vs_NPP": e3.func_equal_sample(N, NPP, n=500),
    }

    # P-2: level-1 state renaming (no bit flips, same joint sets/regions)
    sig1_N = list(pd["N"]["levels"][0]["sigmas"].values())[0]
    expected_key_NP = e2b.state_key(scale_sigma(sig1_N, LAM1, PHI1))
    l1_key_np = list(pd["NP"]["levels"][0]["states"])[0]
    l1_renamed = expected_key_NP == l1_key_np
    dims_match = all(
        pd["NP"]["dims1"][phi_apply(PHI1, s)] == d
        for s, d in pd["N"]["dims1"].items()
    )
    # joint bit-sets: N's feasible patterns == phi-preimages of NP's
    feas_N = {s for s, d in pd["N"]["dims1"].items() if d is not None}
    feas_NP = {s for s, d in pd["NP"]["dims1"].items() if d is not None}
    bits_relabel = feas_NP == {phi_apply(PHI1, s) for s in feas_N}

    # P-3: level-2 keys
    l2_N = set(pd["N"]["levels"][1]["states"])
    l2_NP = set(pd["NP"]["levels"][1]["states"])
    l2_literal = l2_N == l2_NP  # N vs N': literally equal
    l2_NPP = set(pd["NPP"]["levels"][1]["states"])
    expected_l2_NPP = {
        e2b.state_key(scale_sigma(pd["N"]["levels"][1]["sigmas"][k], LAM2))
        for k in l2_N
    }
    l2_renamed = expected_l2_NPP == l2_NPP  # N vs N'': renamed by lam2

    # P-4: full-pattern structure N vs N' (same dims, same k2, same term)
    paths_ok = True
    paths_detail = {"n_paths_N": len(pd["N"]["paths"]),
                    "n_paths_NP": len(pd["NP"]["paths"])}
    for (s1, t), info in pd["N"]["paths"].items():
        key = (phi_apply(PHI1, s1), t)
        if key not in pd["NP"]["paths"]:
            paths_ok = False
            break
        info2 = pd["NP"]["paths"][key]
        if (info2["dim"] != info["dim"] or info2["k2"] != info["k2"]
                or info2["term"] != info["term"]):
            paths_ok = False
            break
    paths_count_ok = len(pd["N"]["paths"]) == len(pd["NP"]["paths"])

    # N vs N'': dims and terms equal; k2 renamed
    k2_map = {
        k: e2b.state_key(scale_sigma(pd["N"]["levels"][1]["sigmas"][k], LAM2))
        for k in l2_N
    }
    paths_ok_pp = True
    for (s1, t), info in pd["N"]["paths"].items():
        key = (phi_apply(PHI1, s1), t)
        if key not in pd["NPP"]["paths"]:
            paths_ok_pp = False
            break
        info2 = pd["NPP"]["paths"][key]
        if (info2["dim"] != info["dim"] or info2["term"] != info["term"]
                or info2["k2"] != k2_map[info["k2"]]):
            paths_ok_pp = False
            break
    paths_count_ok_pp = len(pd["N"]["paths"]) == len(pd["NPP"]["paths"])

    # P-5: terminal keys literally equal; fingerprints equal
    terms_literal = (set(pd["N"]["levels"][2]["states"])
                     == set(pd["NP"]["levels"][2]["states"])
                     == set(pd["NPP"]["levels"][2]["states"]))
    fp_equal = (deep_fingerprint(pd["N"]) == deep_fingerprint(pd["NP"])
                == deep_fingerprint(pd["NPP"]))

    results = {
        "P1_func_equal": func_eq,
        "P2_level1": {
            "state_key_renamed_as_expected": l1_renamed,
            "joint_bit_sets_relabel": bits_relabel,
            "per_pattern_dims_identical": dims_match,
        },
        "P3_level2_keys": {
            "N_vs_NP_literal_equality": l2_literal,
            "N_vs_NPP_renamed_as_expected": l2_renamed,
            "sizes": [len(l2_N), len(l2_NP), len(l2_NPP)],
        },
        "P4_full_patterns": {
            "N_vs_NP": {"structure_ok": paths_ok and paths_count_ok,
                        **paths_detail},
            "N_vs_NPP": {"structure_ok": paths_ok_pp and paths_count_ok_pp},
        },
        "P5_terminals": {
            "keys_literally_equal": terms_literal,
            "naive_sizes": [len(pd[n]["levels"][2]["states"])
                            for n in ("N", "NP", "NPP")],
            "fingerprints_equal": fp_equal,
        },
    }

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
