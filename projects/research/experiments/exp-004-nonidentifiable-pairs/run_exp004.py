#!/usr/bin/env python3
"""Exp-004: DADDs of documented non-identifiable same-function pairs.

Tests (README pre-registration): (T) Ramakrishnan twins — extended
correspondence (sigma, s) -> (-sigma, 1-s) with equal terminal sets;
(D) duplicated-unit pair — naive terminal inequality via degenerate-only
states, repaired by the degenerate quotient. Exact arithmetic throughout.
"""

import importlib.util
import json
import os
from fractions import Fraction
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.normpath(os.path.join(HERE, "..", "pilot-001-exact-region-representation"))
EXPB = os.path.normpath(os.path.join(HERE, "..", "exp-002b-trained-state-merging"))
EXP3 = os.path.normpath(os.path.join(HERE, "..", "exp-003-gauge-canonicity"))

spec = importlib.util.spec_from_file_location("run_pilot", os.path.join(PILOT, "run_pilot.py"))
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

spec2 = importlib.util.spec_from_file_location("run_exp002b", os.path.join(EXPB, "run_exp002b.py"))
e2b = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(e2b)

spec3 = importlib.util.spec_from_file_location("run_exp003", os.path.join(EXP3, "run_exp003.py"))
e3 = importlib.util.module_from_spec(spec3)
spec3.loader.exec_module(e3)

F = Fraction


def dim2d(cons):
    """Exact dimension of {x : a.x <= b for all (a,b) in cons}, for a
    NONEMPTY BOUNDED system (box constraints included). Returns None if
    empty. Implicit-equality rank test over enumerated vertices."""
    pts = []
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for a, b in cons):
            pts.append((x, y))
    if not pts:
        return None
    normals = []
    for a, b in cons:
        if a[0] == 0 and a[1] == 0:
            continue
        if min(p[0] * a[0] + p[1] * a[1] for p in pts) == b:
            normals.append(a)
    rank = 0
    for a in normals:
        if rank == 0:
            rank, first = 1, a
        elif a[0] * first[1] - a[1] * first[0] != 0:
            return 0
    return 2 - rank


def negate_state(sigma):
    M, v = sigma
    return ([[-x for x in row] for row in M], [-x for x in v])


def gauge_related(netA, netB):
    """Exhaustive check whether netB = gauge(netA) (single hidden layer)."""
    A1, b1 = netA.layers[0]
    A2, b2 = netB.layers[0]
    v1 = netA.layers[1][0][0]
    v2 = netB.layers[1][0][0]
    C1, C2 = netA.layers[1][1][0], netB.layers[1][1][0]
    n = len(A1)
    from itertools import permutations
    for perm in permutations(range(n)):
        lams = []
        ok = True
        for j in range(n):
            i = perm[j]
            lam = None
            for k in range(len(A1[j])):
                if A1[j][k] != 0:
                    if A2[i][k] == 0 or A2[i][k] / A1[j][k] <= 0:
                        ok = False
                    lam = A2[i][k] / A1[j][k] if A1[j][k] != 0 else None
                    break
            if not ok or lam is None:
                ok = False
                break
            if any(A2[i][k] != lam * A1[j][k] for k in range(len(A1[j]))):
                ok = False
                break
            if b2[i] != lam * b1[j] or v2[i] != v1[j] / lam:
                ok = False
                break
            lams.append(lam)
        if ok and C2 == C1:
            return True, list(perm), lams
    return False, None, None


def full_pattern_regions(net):
    """For a shallow [d,3,1] net: per full pattern: feasible?, dim of
    (region intersect box)."""
    d = net.sizes[0]
    bcons = rp.box_constraints(d)
    sigma1 = ([list(r) for r in net.layers[0][0]], list(net.layers[0][1]))
    out = {}
    for bits in product((0, 1), repeat=net.sizes[1]):
        cons = e2b.unit_cons_from_state(sigma1, bits) + bcons
        if rp.feasible2d(cons):
            out[bits] = dim2d(cons)
        else:
            out[bits] = None
    return out, sigma1


def terminal_states_with_witnesses(net):
    """Terminal state -> {realizing patterns}; classify degenerate-only."""
    regions, sigma1 = full_pattern_regions(net)
    levels = e3.build_dadd_full(net)
    trans = levels[0]["trans"]
    terminal = {}
    for (key, bits), k2 in trans.items():
        terminal.setdefault(k2, set()).add(bits)
    classified = {}
    for k2, patterns in terminal.items():
        dims = [regions[p] for p in patterns]
        classified[k2] = {
            "patterns": sorted(patterns),
            "dims": sorted(set(dims)),
            "full_dim_witness": any(dd == 2 for dd in dims),
        }
    return terminal, classified, regions


def main():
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

    results = {}

    # --- function equality (P-T1 / P-D1) ---
    results["func_equal_twins"] = e3.func_equal_sample(T1, T2, n=500)
    results["func_equal_dupes"] = e3.func_equal_sample(NA, NB, n=500)

    # --- non-gauge checks (P-T2) ---
    gr_t = gauge_related(T1, T2)
    gr_d = gauge_related(NA, NB)
    results["gauge_related_twins"] = gr_t[0]
    results["gauge_related_dupes"] = gr_d[0]

    # --- twins: extended correspondence (P-T3, P-T4) ---
    lev1 = e3.build_dadd_full(T1)
    lev2 = e3.build_dadd_full(T2)
    s1 = lev1[0]["sigmas"][list(lev1[0]["states"])[0]]
    s2key = list(lev2[0]["states"])[0]
    neg_key = e2b.state_key(negate_state(s1))
    results["twins_level1_negation"] = (neg_key == s2key)
    bits1 = {bits for (_, bits) in lev1[0]["joints"]}
    bits2 = {bits for (_, bits) in lev2[0]["joints"]}
    comp1 = {tuple(1 - b for b in bits) for bits in bits1}
    results["twins_bits_complement"] = (comp1 == bits2)
    results["twins_terminal_sets_equal"] = (lev1[-1]["states"] == lev2[-1]["states"])
    # per-joint terminal identity: trans_T1(s) == trans_T2(1-s)
    per_joint = []
    for (key, bits), k2 in lev1[0]["trans"].items():
        k2p = lev2[0]["trans"].get((s2key, tuple(1 - b for b in bits)))
        per_joint.append(k2p is not None and k2p == k2)
    results["twins_per_joint_terminal_equal"] = all(per_joint)
    results["twins_terminals"] = sorted(str(t) for t in lev1[-1]["states"])

    # --- twins GP check (P-T3) ---
    regions_t1, _ = full_pattern_regions(T1)
    results["twins_feasible_dims"] = {str(k): v for k, v in regions_t1.items() if v is not None}
    results["twins_all_full_dim"] = all(v == 2 for v in regions_t1.values() if v is not None)

    # --- dupes: degenerate analysis (P-D1, P-D2, P-D3) ---
    report = {}
    for name, net in (("netA", NA), ("netB", NB)):
        terminal, classified, regions = terminal_states_with_witnesses(net)
        full_dim_states = {k for k, c in classified.items() if c["full_dim_witness"]}
        degen_only = {k for k, c in classified.items() if not c["full_dim_witness"]}
        report[name] = {
            "n_terminal_states": len(terminal),
            "n_full_dim_states": len(full_dim_states),
            "n_degenerate_only_states": len(degen_only),
            "feasible_patterns": sum(1 for v in regions.values() if v is not None),
            "full_dim_patterns": sum(1 for v in regions.values() if v == 2),
            "degenerate_patterns": sum(1 for v in regions.values() if v is not None and v < 2),
            "classified": {str(k): {"patterns": [str(p) for p in c["patterns"]],
                                    "dims": c["dims"],
                                    "full_dim_witness": c["full_dim_witness"]}
                           for k, c in sorted(classified.items(), key=lambda kv: str(kv[1]["patterns"]))},
        }
    results["dupes"] = report
    fullA = {k for k, c in terminal_states_with_witnesses(NA)[1].items() if c["full_dim_witness"]}
    fullB = {k for k, c in terminal_states_with_witnesses(NB)[1].items() if c["full_dim_witness"]}
    results["dupes_naive_terminal_equality"] = (
        e3.build_dadd_full(NA)[-1]["states"] == e3.build_dadd_full(NB)[-1]["states"])
    results["dupes_degenerate_quotient_equality"] = (fullA == fullB)

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "results": results}, f, indent=1, default=str)

    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
