#!/usr/bin/env python3
"""Exp-007: the deep frontier. (A) deep twin — N1 negation-complement
transplanted to level 2 of [2,2,3,1]: does the correspondence close at
every level? (B) swallowed-kink family: same function via an
output-cancelling duplicate level-2 pair, with the swallowed level-1
hyperplane inside B (delta=0, delta=1/2) vs outside B (delta=5) —
tests whether unconditional C1''-deep is FALSE (state counts 4 vs 2)
while the control (both inside B) corresponds. (D) shallow cluster
self-check: T-FP + junk characterization at scale on width-2 nets.
Exact arithmetic throughout. Predictions in README.md."""

import importlib.util
import json
import os
import random
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP4 = os.path.normpath(os.path.join(HERE, "..", "exp-004-nonidentifiable-pairs"))

spec4 = importlib.util.spec_from_file_location("run_exp004", os.path.join(EXP4, "run_exp004.py"))
e4 = importlib.util.module_from_spec(spec4)
spec4.loader.exec_module(e4)

rp = e4.rp
e3 = e4.e3
e2b = e4.e2b
F = Fraction


# ------------------------------------------------------ deep machinery --

def negate_sigma(sigma):
    M, v = sigma
    return ([[-x for x in row] for row in M], [-x for x in v])


def deep_path_data(net):
    """For a [2, n1, n2, 1] net: exact per-full-pattern accumulated dims.
    Returns dict with:
      dims1: {(s1): dim or None}          level-1 joint dims (region + box)
      paths: {(s1, t): {dim, k2, term}}   accumulated dims + targets
      levels: build_dadd_full output."""
    d = net.sizes[0]
    bcons = rp.box_constraints(d)
    levels = e3.build_dadd_full(net)
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    key1 = e2b.state_key(sigma1)
    n1 = net.sizes[1]
    n2 = net.sizes[2]
    dims1 = {}
    for s1 in product((0, 1), repeat=n1):
        cons1 = e2b.unit_cons_from_state(sigma1, s1) + bcons
        dims1[s1] = e4.dim2d(cons1)
    paths = {}
    for s1 in product((0, 1), repeat=n1):
        if (key1, s1) not in levels[0]["trans"]:
            continue  # infeasible level-1 pattern
        k2 = levels[0]["trans"][(key1, s1)]
        sig2 = levels[1]["sigmas"][k2]
        cons1 = e2b.unit_cons_from_state(sigma1, s1) + bcons
        for t in product((0, 1), repeat=n2):
            if (k2, t) not in levels[1]["trans"]:
                continue  # infeasible level-2 bits at this state
            cons = cons1 + e2b.unit_cons_from_state(sig2, t)
            term = levels[1]["trans"][(k2, t)]
            paths[(s1, t)] = {"dim": e4.dim2d(cons), "k2": k2, "term": term}
    return {"levels": levels, "dims1": dims1, "paths": paths, "key1": key1}


def deep_fingerprint(pd_):
    """Full-dim-witnessed terminal states of a deep net (path-level)."""
    fp = {}
    for (s1, t), info in pd_["paths"].items():
        if pd_["dims1"][s1] == 2 and info["dim"] == 2:
            fp[info["term"]] = True
    return set(fp.keys())


def deep_full_dim_level2_states(pd_):
    """Level-2 states reached by a full-dim level-1 joint."""
    key1 = pd_["key1"]
    out = set()
    for (key, s1), k2 in pd_["levels"][0]["trans"].items():
        if key == key1 and pd_["dims1"][s1] == 2:
            out.add(k2)
    return out


# ------------------------------------------------------------- Part A --

def part_a():
    NA = rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)], [F(-1), F(0)], [F(0), F(-1)]], [F(-2), F(-1), F(-1)]),
        ([[F(1), F(1), F(1)]], [F(-6)]),
    ])
    NAp = rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(-1), F(-1)], [F(1), F(0)], [F(0), F(1)]], [F(2), F(1), F(1)]),
        ([[F(1), F(1), F(1)]], [F(-10)]),
    ])
    pda, pdb = deep_path_data(NA), deep_path_data(NAp)
    la, lb = pda["levels"], pdb["levels"]

    # P-A2: level-1 states identical
    l1_equal = la[0]["states"] == lb[0]["states"]

    # P-A3: level-2 state sets correspond under sigma -> -sigma
    mapped = set()
    for k2 in la[1]["states"]:
        sig = la[1]["sigmas"][k2]
        mapped.add(e2b.state_key(negate_sigma(sig)))
    l2_map_ok = mapped == lb[1]["states"]
    l2_sizes = [len(la[1]["states"]), len(lb[1]["states"])]

    # P-A4: joint sets correspond under (k2, t) -> (neg(k2), 1-t)
    mapped_j = set()
    for (k2, t) in la[1]["joints"]:
        sig = la[1]["sigmas"][k2]
        mapped_j.add((e2b.state_key(negate_sigma(sig)), tuple(1 - b for b in t)))
    joints_ok = mapped_j == lb[1]["joints"]

    # P-A5: terminal sets exactly equal
    terms_equal = la[2]["states"] == lb[2]["states"]

    # P-A6: per-path dims correspond under (s1, t) -> (s1, 1-t)
    dims_ok = all(
        (s1, tuple(1 - b for b in t)) in pdb["paths"]
        and pdb["paths"][(s1, tuple(1 - b for b in t))]["dim"] == info["dim"]
        for (s1, t), info in pda["paths"].items()
    ) and len(pda["paths"]) == len(pdb["paths"])

    # extra: fingerprints equal (QDADD terminal level)
    fp_equal = deep_fingerprint(pda) == deep_fingerprint(pdb)

    return {
        "PA1_func_equal": e3.func_equal_sample(NA, NAp, n=500),
        "PA2_level1_states_identical": l1_equal,
        "PA3_level2_negation_map": {"ok": l2_map_ok, "sizes": l2_sizes},
        "PA4_joint_complement_map": joints_ok,
        "PA5_terminal_sets_equal": terms_equal,
        "PA6_path_dims_correspond": dims_ok,
        "PA7_fingerprints_equal": fp_equal,
    }


# ------------------------------------------------------------- Part B --

def nb_net(delta):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [delta, F(0)]),
        ([[F(1), F(-1)], [F(1), F(-1)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def part_b():
    NB, NBh, NB5 = nb_net(F(0)), nb_net(F(1, 2)), nb_net(F(5))
    ref = rp.Net([2, 1, 1], [
        ([[F(0), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])
    nets = {"NB": NB, "NBhalf": NBh, "NB5": NB5}
    data = {name: deep_path_data(net) for name, net in nets.items()}

    # P-B1: all compute sigma(x2)
    funcs = {}
    for name, net in nets.items():
        funcs[name] = {
            "eq_ref": e3.func_equal_sample(net, ref, n=500),
        }
    pair_eq = {
        "NB_vs_NBhalf": e3.func_equal_sample(NB, NBh, n=500),
        "NB_vs_NB5": e3.func_equal_sample(NB, NB5, n=500),
    }

    # P-B2: feasible level-1 patterns
    l1_patterns = {
        name: sorted(
            s1 for s1, dd in data[name]["dims1"].items() if dd is not None
        ) for name in nets
    }

    # P-B3: level-2 state counts + full-dim reachability
    l2_counts = {
        name: len(data[name]["levels"][1]["states"]) for name in nets
    }
    l2_fulldim = {
        name: sorted(str(k) for k in deep_full_dim_level2_states(data[name]))
        for name in nets
    }
    l2_all_fulldim = {
        name: len(deep_full_dim_level2_states(data[name])) == l2_counts[name]
        for name in nets
    }

    # P-B4 control: NB vs NBhalf correspond (s1 -> s1); NB vs NB5 do not
    pnb, pnbh, pnb5 = data["NB"], data["NBhalf"], data["NB5"]
    # state bijection via s1-indexing
    s1map = {}
    for s1 in pnb["dims1"]:
        if (pnb["key1"], s1) in pnb["levels"][0]["trans"]:
            s1map[s1] = pnb["levels"][0]["trans"][(pnb["key1"], s1)]
    s1maph = {}
    for s1 in pnbh["dims1"]:
        if (pnbh["key1"], s1) in pnbh["levels"][0]["trans"]:
            s1maph[s1] = pnbh["levels"][0]["trans"][(pnbh["key1"], s1)]
    biject = (
        set(s1map.keys()) == set(s1maph.keys())
        and len(set(s1map.values())) == len(s1map)
        and len(set(s1maph.values())) == len(s1maph)
    )
    # full-dim path sets equal under identity
    fdpaths_nb = {k for k, v in pnb["paths"].items() if v["dim"] == 2 and pnb["dims1"][k[0]] == 2}
    fdpaths_nbh = {k for k, v in pnbh["paths"].items() if v["dim"] == 2 and pnbh["dims1"][k[0]] == 2}
    fdpaths_nb5 = {k for k, v in pnb5["paths"].items() if v["dim"] == 2 and pnb5["dims1"][k[0]] == 2}
    control_fulldim_paths_equal = fdpaths_nb == fdpaths_nbh

    # P-B5: terminal sets + fingerprints all equal (= reference FP)
    terms = {
        name: sorted(str(k) for k in data[name]["levels"][2]["states"])
        for name in nets
    }
    fps = {name: deep_fingerprint(data[name]) for name in nets}
    _, ref_classified, _ = e4.terminal_states_with_witnesses(ref)
    ref_fp = {k for k, c in ref_classified.items() if c["full_dim_witness"]}
    fp_all_equal = fps["NB"] == fps["NBhalf"] == fps["NB5"] == ref_fp

    return {
        "PB1_functions": {**funcs, **{"pairs": pair_eq}},
        "PB2_level1_patterns": {
            "counts": {k: len(v) for k, v in l1_patterns.items()},
            "patterns": {k: [str(s) for s in v] for k, v in l1_patterns.items()},
        },
        "PB3_level2_states": {
            "counts": l2_counts,
            "all_full_dim_reachable": l2_all_fulldim,
            "keys": l2_fulldim,
        },
        "PB4_control_vs_headline": {
            "NB_vs_NBhalf_state_bijection": biject,
            "NB_vs_NBhalf_fulldim_paths_equal": control_fulldim_paths_equal,
            "NB_vs_NB5_state_counts": [l2_counts["NB"], l2_counts["NB5"]],
            "NB_vs_NB5_fulldim_path_counts": [len(fdpaths_nb), len(fdpaths_nb5)],
        },
        "PB5_terminals": {
            "naive_sets": terms,
            "naive_sets_all_equal": terms["NB"] == terms["NBhalf"] == terms["NB5"],
            "fingerprints_all_equal_and_match_reference": fp_all_equal,
            "reference_fp": sorted(str(k) for k in ref_fp),
            "deep_fps": {n: sorted(str(k) for k in fps[n]) for n in fps},
        },
    }


# ------------------------------------------------------------- Part D --

def part_d():
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    bs = [F(-3), F(-1), F(0), F(1), F(3)]
    forms = [(tuple(d), b) for d in dirs for b in bs]  # 40 forms
    pts = [
        (F(-2) + F(4) * F(i) / F(7), F(-2) + F(4) * F(j) / F(7))
        for i in range(7) for j in range(7)
    ]
    nets = []
    sigs = []
    for i, gi in enumerate(forms):
        for j, gj in enumerate(forms):
            if i > j:
                continue
            for v1 in (F(1), F(-1)):
                for v2 in (F(1), F(-1)):
                    net = rp.Net([2, 2, 1], [
                        ([[F(gi[0][0]), F(gi[0][1])], [F(gj[0][0]), F(gj[0][1])]],
                         [gi[1], gj[1]]),
                        ([[v1, v2]], [F(0)]),
                    ])
                    nets.append(net)
                    # rp.forward returns (output, pre-activations):
                    # signature uses ONLY the output (the function).
                    sigs.append(tuple(str(rp.forward(net, p)[0]) for p in pts))
    buckets = {}
    for idx, s in enumerate(sigs):
        buckets.setdefault(s, []).append(idx)

    # fingerprints for all nets (for P-D3 cross-function FP collisions)
    fps = []
    for net in nets:
        _, classified, _ = e4.terminal_states_with_witnesses(net)
        fps.append(frozenset(k for k, c in classified.items() if c["full_dim_witness"]))

    # P-D3: FP-equal pairs across DIFFERENT signatures (different functions)
    by_fp = {}
    for idx, fp in enumerate(fps):
        by_fp.setdefault(fp, []).append(idx)
    cross = 0
    cross_example = None
    for fp, members in by_fp.items():
        sig_counts = {}
        for idx in members:
            sig_counts.setdefault(sigs[idx], []).append(idx)
        if len(sig_counts) > 1:
            groups = list(sig_counts.values())
            for a in range(len(groups)):
                for b in range(a + 1, len(groups)):
                    cross += len(groups[a]) * len(groups[b])
                    if cross_example is None:
                        cross_example = (groups[a][0], groups[b][0])

    # P-D1/P-D2: verified same-function pairs: FP equal + junk degenerate-only
    rng = random.Random(123)
    n_verified = 0
    n_sig_collisions = 0  # same 49-pt signature, dense check FAILS
    fp_violations = []
    junk_violations = []
    degenerate_only_diffs = 0
    naive_diff_pairs = 0
    for sig, members in buckets.items():
        if len(members) <= 12:
            pairs = [(members[a], members[b])
                     for a in range(len(members)) for b in range(a + 1, len(members))]
        else:
            pairs = []
            seen = set()
            while len(pairs) < 30:
                a, b = rng.sample(members, 2)
                key = (min(a, b), max(a, b))
                if key not in seen:
                    seen.add(key)
                    pairs.append(key)
        for a, b in pairs:
            if not e3.func_equal_sample(nets[a], nets[b], n=300, seed=999):
                # 49-point collision between different functions: record
                # (expected to be rare/absent with 7-denominator grid)
                n_sig_collisions += 1
                continue
            n_verified += 1
            if fps[a] != fps[b]:
                fp_violations.append((a, b))
            _, ca, _ = e4.terminal_states_with_witnesses(nets[a])
            _, cb, _ = e4.terminal_states_with_witnesses(nets[b])
            sa = set(ca.keys())
            sb = set(cb.keys())
            if sa != sb:
                naive_diff_pairs += 1
                ok = all(
                    (k in ca and not ca[k]["full_dim_witness"]) or (k in cb and not cb[k]["full_dim_witness"])
                    for k in sa.symmetric_difference(sb)
                )
                if ok:
                    degenerate_only_diffs += 1
                else:
                    junk_violations.append((a, b))

    # bucket-size report
    sizes = sorted((len(v) for v in buckets.values()), reverse=True)[:10]

    return {
        "n_nets": len(nets),
        "n_buckets": len(buckets),
        "largest_buckets": sizes,
        "n_verified_pairs": n_verified,
        "n_signature_collisions": n_sig_collisions,
        "PD1_fp_violations": len(fp_violations),
        "PD2_junk": {
            "naive_diff_pairs": naive_diff_pairs,
            "degenerate_only": degenerate_only_diffs,
            "full_dim_violations": len(junk_violations),
        },
        "PD3_fp_equal_cross_function_pairs": cross,
        "PD3_example": None if cross_example is None else {
            "a": str(nets[cross_example[0]].layers),
            "b": str(nets[cross_example[1]].layers),
        },
    }


def main():
    results = {}
    print("Part A (deep twin)...", flush=True)
    results["partA_deep_twin"] = part_a()
    print("Part B (swallowed kink)...", flush=True)
    results["partB_swallowed_kink"] = part_b()
    print("Part D (shallow clusters)...", flush=True)
    results["partD_cluster_selfcheck"] = part_d()

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
