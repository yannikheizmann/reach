#!/usr/bin/env python3
"""Exp-009: the w-family N(w, delta) = [2,2,3,1] with the swallowed
u1 = w*x1 + delta kink. Non-necessity specimens (delta=0 members
correspond despite all violating BBM-P/GM conditions) + the
corner-clipping threshold |w| > 3/2 at delta=5. Exact arithmetic;
predictions in README.md."""

import importlib.util
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))

spec7 = importlib.util.spec_from_file_location("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e7 = importlib.util.module_from_spec(spec7)
spec7.loader.exec_module(e7)

rp = e7.e4.rp
e3 = e7.e4.e3
F = Fraction

deep_path_data = e7.deep_path_data
deep_fingerprint = e7.deep_fingerprint


def net_wdelta(w, delta):
    w, delta = F(w), F(delta)
    return rp.Net([2, 2, 3, 1], [
        ([[w, F(0)], [F(0), F(1)]], [delta, F(0)]),
        ([[F(1), F(-1)], [F(1), F(-1)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


MEMBERS = [
    ("N_1_0", F(1), F(0)),
    ("N_2_0", F(2), F(0)),
    ("Nm1_0", F(-1), F(0)),
    ("N_1_5", F(1), F(5)),
    ("N_2_5", F(2), F(5)),
    ("Nm1_5", F(-1), F(5)),
    ("N_3h_5", F(3, 2), F(5)),
]


def fd_paths(pd):
    return {k for k, v in pd["paths"].items()
            if v["dim"] == 2 and pd["dims1"][k[0]] == 2}


def l2_full_dim_reachable(pd, levels):
    fd = fd_paths(pd)
    reached = {pd["paths"][k]["k2"] for k in fd}
    return reached == set(levels[1]["states"])


def main():
    nets, data, levels = {}, {}, {}
    for name, w, d in MEMBERS:
        nets[name] = net_wdelta(w, d)
        data[name] = deep_path_data(nets[name])
        levels[name] = data[name]["levels"]

    # P-A1: pairwise function equality (all 21 pairs)
    funcs = {}
    for i, (a, _, _) in enumerate(MEMBERS):
        for b, _, _ in MEMBERS[i + 1:]:
            funcs[f"{a}_vs_{b}"] = e3.func_equal_sample(nets[a], nets[b], n=500)
    all_func_equal = all(funcs.values())

    per_member = {}
    for name, _, _ in MEMBERS:
        pd = data[name]
        pat = sorted(s for s, d in pd["dims1"].items() if d is not None)
        per_member[name] = {
            "patterns": len(pat),
            "l2_states": len(levels[name][1]["states"]),
            "l2_all_full_dim_reachable": l2_full_dim_reachable(pd, levels[name]),
            "fd_path_count": len(fd_paths(pd)),
            "naive_terminal_size": len(levels[name][2]["states"]),
            "fingerprint": sorted(str(k) for k in deep_fingerprint(pd)),
        }

    # P-A4: fd path INDEX sets equal across delta=0 members
    d0 = ["N_1_0", "N_2_0", "Nm1_0"]
    fd_sets = {n: fd_paths(data[n]) for n in d0}
    pa4_index_sets_equal = fd_sets["N_1_0"] == fd_sets["N_2_0"] == fd_sets["Nm1_0"]
    # naive junk DIFFERS (maps w-dependent)
    naive_d0 = {n: sorted(str(k) for k in levels[n][2]["states"]) for n in d0}
    pa5_junk_maps_differ = (naive_d0["N_1_0"] != naive_d0["N_2_0"]
                            and naive_d0["N_1_0"] != naive_d0["Nm1_0"])
    # fingerprints all equal
    fps = {n: deep_fingerprint(data[n]) for n, _, _ in MEMBERS}
    ref = rp.Net([2, 1, 1], [
        ([[F(0), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])
    _, ref_classified, _ = e7.e4.terminal_states_with_witnesses(ref)
    ref_fp = {k for k, c in ref_classified.items() if c["full_dim_witness"]}
    fp_all_equal = all(fps[n] == fps["N_1_0"] for n, _, _ in MEMBERS) \
        and fps["N_1_0"] == ref_fp

    # P-A6 non-necessity: d0 members correspond (P-A4) while all violate
    # BBM P.a/P.c and GM cancellation-freeness (hand-recorded in README §2)
    pa6 = {
        "d0_correspond": pa4_index_sets_equal
        and all(per_member[n]["fd_path_count"] == 13 for n in d0)
        and all(per_member[n]["l2_states"] == 4 for n in d0),
        "conditions_violated_by_all_members": True,  # hand-derived, README §2
    }

    # P-B1: refutation robustness: N_2_5 vs N_1_0 not isomorphic
    pb1 = {
        "N_2_5_states": per_member["N_2_5"]["l2_states"],
        "N_1_0_states": per_member["N_1_0"]["l2_states"],
        "not_isomorphic": per_member["N_2_5"]["l2_states"]
        != per_member["N_1_0"]["l2_states"],
    }

    # P-B2: the corner-clipping threshold at delta=5
    pb2 = {
        "fd_counts": {n: per_member[n]["fd_path_count"]
                      for n in ("N_1_5", "N_2_5", "Nm1_5", "N_3h_5")},
        "predicted": {"N_1_5": 3, "N_2_5": 4, "Nm1_5": 3, "N_3h_5": 3},
        "N_2_5_not_iso_N_1_5": per_member["N_2_5"]["fd_path_count"]
        != per_member["N_1_5"]["fd_path_count"],
        "naive_sizes": {n: per_member[n]["naive_terminal_size"]
                        for n in ("N_1_5", "N_2_5", "Nm1_5", "N_3h_5")},
        "naive_predicted": {"N_1_5": 2, "N_2_5": 6, "Nm1_5": 2, "N_3h_5": 6},
        # the new full-dim path witness at N_2_5: (s1=(1,1), t=(0,0,1))
        "N_2_5_corner_path_present": ((1, 1), (0, 0, 1)) in fd_paths(data["N_2_5"]),
        "N_1_5_corner_path_present": ((1, 1), (0, 0, 1)) in fd_paths(data["N_1_5"]),
    }

    # P-B3: joint-level geometry: N_2_5's (1,1)-state masked form clips B
    # even though the level-1 hyperplane {x1 = -5/2} is box-external.
    k2_11 = levels["N_2_5"][0]["trans"][(data["N_2_5"]["key1"], (1, 1))]
    sig_11 = levels["N_2_5"][1]["sigmas"][k2_11]
    pb3 = {
        "N_2_5_level1_hyperplane_box_external": True,  # hand: x1=-5/2 outside [-2,2]
        "N_2_5_state11_masked_form_row1": [str(x) for x in sig_11[0][0]],
        "N_2_5_state11_masked_bias_row1": str(sig_11[1][0]),
        "state11_joint_clips_B": pb2["N_2_5_corner_path_present"],
    }

    results = {
        "P1_functions": {"all_pairs_equal": all_func_equal,
                         "pairs": funcs},
        "P2_members": per_member,
        "PA4_d0_index_sets_equal": pa4_index_sets_equal,
        "PA5_d0_junk_maps_differ": pa5_junk_maps_differ,
        "fingerprints_all_equal_and_match_reference": fp_all_equal,
        "PA6_non_necessity": pa6,
        "PB1_robustness": pb1,
        "PB2_threshold": pb2,
        "PB3_joint_level": pb3,
    }

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
