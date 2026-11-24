#!/usr/bin/env python3
"""Exp-006: fixed-width rigidity counterexample — the Factoring Lemma
refuted. A same-function same-width shallow pair that is NOT connected by
any composition of {G1, DUPE, KM, CA, N1'} at fixed width (rigidity), yet
has identical fingerprints and isomorphic QDADDs (C1''-shallow instance).
Exact arithmetic throughout. Predictions P-E1..P-E7 in README.md."""

import importlib.util
import json
import os
from fractions import Fraction
from itertools import combinations, product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
EXP4 = os.path.normpath(os.path.join(HERE, "..", "exp-004-nonidentifiable-pairs"))

spec4 = importlib.util.spec_from_file_location("run_exp004", os.path.join(EXP4, "run_exp004.py"))
e4 = importlib.util.module_from_spec(spec4)
spec4.loader.exec_module(e4)

rp = e4.rp
e3 = e4.e3
F = Fraction


def net_fingerprint(net):
    _, classified, _ = e4.terminal_states_with_witnesses(net)
    return {k for k, c in classified.items() if c["full_dim_witness"]}


def net_structure(net):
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
        "n_level1_states": len(levels[0]["states"]),
        "n_feasible": len(feasible_bits),
        "n_full_dim": len(full_dim_bits),
        "naive_terminal": sorted(str(t) for t in naive_terminal),
        "full_dim_edge_targets": sorted(str(t) for t in edge_targets),
        "fingerprint": sorted(str(t) for t in net_fingerprint(net)),
    }


def canon_dir(row):
    """Sign-normalized primitive direction of a rational row (up to
    positive scaling and overall sign)."""
    den = 1
    for x in row:
        d = x.denominator
        den = den * d // gcd(den, d)
    ints = [int(x * den) for x in row]
    g = 0
    for x in ints:
        g = gcd(g, abs(x))
    if g:
        ints = [x // g for x in ints]
    for x in ints:
        if x < 0:
            ints = [-y for y in ints]
            break
        if x > 0:
            break
    return tuple(ints)


def rigidity_preconditions(net):
    """The applicability facts of the rigidity argument, per net."""
    A, b = net.layers[0]
    v = net.layers[1][0][0]
    n = len(A)
    # (b) N1'-applicable subsets: nonempty S with sum_{i in S} v_i a_i = 0
    prods = [tuple(v[j] * A[j][k] for k in range(len(A[j]))) for j in range(n)]
    zero_subsets = []
    for r in range(1, n + 1):
        for S in combinations(range(n), r):
            s = [sum(prods[j][k] for j in S) for k in range(len(prods[0]))]
            if all(x == 0 for x in s):
                zero_subsets.append(list(S))
    # (c) positive-proportional form pairs (DUPE-merge applicable):
    # A[i] = lam * A[j] componentwise AND b[i] = lam * b[j], lam > 0
    dupe_pairs = []
    for i, j in combinations(range(n), 2):
        ri = list(A[i]) + [b[i]]
        rj = list(A[j]) + [b[j]]
        lam = None
        for k in range(len(ri)):
            if rj[k] != 0:
                cand = ri[k] / rj[k]
                if lam is None:
                    lam = cand
                elif lam != cand:
                    lam = None
                    break
        if lam is None and all(x == 0 for x in rj):
            # j is the zero form: proportional iff i is too (lam arbitrary)
            lam = F(1) if all(x == 0 for x in ri) else None
        if lam is not None and lam > 0 and all(
            ri[k] == lam * rj[k] for k in range(len(ri))
        ):
            dupe_pairs.append((i, j, str(lam)))
    # (d) dead rows and constant forms
    dead_rows = [j for j in range(n) if v[j] == 0]
    const_forms = [j for j in range(n) if all(x == 0 for x in A[j])]
    return {
        "direction_multiset": sorted(str(canon_dir(tuple(row))) for row in A),
        "n1prime_zero_subsets": zero_subsets,
        "dupe_pairs": dupe_pairs,
        "dead_rows": dead_rows,
        "constant_forms": const_forms,
        "v_products": sorted(str(p) for p in prods),
    }


def main():
    results = {}

    # ---------- the E-pair ----------
    th1 = rp.Net([2, 3, 1], [
        ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])
    th2 = rp.Net([2, 3, 1], [
        ([[F(0), F(-1)], [F(-1), F(-1)], [F(1), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])
    # reference: f = x1 + sigma(x2) via the same sigma(x)-sigma(-x)=x trick
    ref = rp.Net([2, 3, 1], [
        ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])

    # P-E1: same function (theta1 == theta2 == ref)
    results["PE1_same_function"] = {
        "theta1_eq_theta2": e3.func_equal_sample(th1, th2, n=500),
        "theta1_eq_ref": e3.func_equal_sample(th1, ref, n=500),
        "theta2_eq_ref": e3.func_equal_sample(th2, ref, n=500),
    }

    # P-E2: non-gauge (both directions)
    g12 = e4.gauge_related(th1, th2)
    g21 = e4.gauge_related(th2, th1)
    results["PE2_non_gauge"] = {
        "gauge_th1_to_th2": bool(g12[0]),
        "gauge_th2_to_th1": bool(g21[0]),
    }

    st1 = net_structure(th1)
    st2 = net_structure(th2)

    # P-E3: fingerprint equality
    results["PE3_fingerprint"] = {
        "fp_th1": st1["fingerprint"],
        "fp_th2": st2["fingerprint"],
        "fp_equal": st1["fingerprint"] == st2["fingerprint"],
        "fp_sizes": [len(st1["fingerprint"]), len(st2["fingerprint"])],
    }

    # P-E4: naive terminal sets differ (junk is parameterization-dependent)
    set1, set2 = set(st1["naive_terminal"]), set(st2["naive_terminal"])
    results["PE4_naive_junk"] = {
        "naive_th1": st1["naive_terminal"],
        "naive_th2": st2["naive_terminal"],
        "sizes": [len(set1), len(set2)],
        "naive_equal": set1 == set2,
        "th1_only": sorted(set1 - set2),
        "th2_only": sorted(set2 - set1),
        "shared": sorted(set1 & set2),
    }

    # P-E5: QDADD abstract-graph isomorphism (C1''-shallow instance)
    results["PE5_qdadd_iso"] = {
        "n_level1_states": [st1["n_level1_states"], st2["n_level1_states"]],
        "edge_targets": [st1["full_dim_edge_targets"], st2["full_dim_edge_targets"]],
        "edge_targets_equal": st1["full_dim_edge_targets"] == st2["full_dim_edge_targets"],
        "edges_are_fingerprint": [
            st1["full_dim_edge_targets"] == st1["fingerprint"],
            st2["full_dim_edge_targets"] == st2["fingerprint"],
        ],
        "terminal_values_equal": st1["fingerprint"] == st2["fingerprint"],
        "structure_detail": {"th1": st1, "th2": st2},
    }

    # P-E6: rigidity preconditions
    r1 = rigidity_preconditions(th1)
    r2 = rigidity_preconditions(th2)
    results["PE6_rigidity"] = {
        "th1": r1,
        "th2": r2,
        "direction_multisets_differ": r1["direction_multiset"] != r2["direction_multiset"],
    }

    # P-E7: difference net computes zero
    th_diff = rp.Net([2, 6, 1], [
        ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)],
          [F(0), F(-1)], [F(-1), F(-1)], [F(1), F(1)]],
         [F(0)] * 6),
        ([[F(1), F(-1), F(1), F(-1), F(1), F(-1)]], [F(0)]),
    ])
    zero_net = rp.Net([2, 6, 1], [
        ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)],
          [F(0), F(-1)], [F(-1), F(-1)], [F(1), F(1)]],
         [F(0)] * 6),
        ([[F(0)] * 6], [F(0)]),
    ])
    results["PE7_difference_net"] = {
        "theta_diff_eq_zero_on_B": e3.func_equal_sample(th_diff, zero_net, n=500),
    }

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
