#!/usr/bin/env python3
"""Exp-002: carried-state merging counts on toy ReLU nets (H001, PR1/PR3).

For 2-hidden-layer nets (sizes [d, w1, w2, 1]):
  S_1 = 1 (initial carried state (W_1, b_1))
  S_2 = number of distinct carried states (M_2, v_2) over FEASIBLE
        layer-1 prefixes  (a prefix is feasible iff its partial pattern
        region meets the box; states are deduped by exact Fraction equality)
  S_3 = number of distinct output affine maps over feasible full patterns
        (= DADD terminal states).
Baselines: F_1 = #feasible layer-1 prefixes; F_2 = #feasible full patterns
(= pilot-001 patterns_feasible, cross-checked). Predictions PR1/PR3 are
pre-registered in hypotheses/H001-delta-affine-state-diagrams.md."""

import importlib.util
import json
import os
import time
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.normpath(os.path.join(
    HERE, "..", "pilot-001-exact-region-representation"))
spec = importlib.util.spec_from_file_location(
    "run_pilot", os.path.join(PILOT, "run_pilot.py"))
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)


def unit_cons(forms, units, s):
    """Same fixed encoding as rp.pattern_constraints, restricted to `units`."""
    cons = []
    for u in units:
        w, bb = forms[u]
        if s[u] == 1:
            cons.append((tuple(-wk for wk in w), bb))
        else:
            cons.append((w, -bb))
    return cons


def analyze(net, name):
    d = net.sizes[0]
    units = net.units()
    l1 = [u for u in units if u[0] == 0]
    l2 = [u for u in units if u[0] == 1]
    bcons = rp.box_constraints(d)

    # -- layer-1 prefixes: feasibility, dedupe carried states into layer 2 --
    dummy = {u: 1 for u in units}  # later-layer bits do not affect layer-1 forms
    F1 = 0
    states2 = set()
    for bits in product((0, 1), repeat=len(l1)):
        s = dict(zip(l1, bits))
        forms, _ = rp.masked_forms(net, {**dummy, **s})
        if rp.feasible2d(unit_cons(forms, l1, s) + bcons):
            F1 += 1
            state2 = tuple(forms[u] for u in l2)
            states2.add(state2)
    S2 = len(states2)

    # -- full patterns: feasible count + distinct output maps (terminal states)
    regions, _ = rp.build_representation(net)
    F2 = len(regions)
    S3 = rp.distinct_maps(regions)

    return {
        "config": name, "sizes": net.sizes, "seed": None if "hand" in name else name.split("seed")[1],
        "F1_feasible_layer1_prefixes": F1,
        "S2_distinct_carried_states": S2,
        "merge_ratio_S2_over_F1": S2 / F1 if F1 else None,
        "F2_feasible_full_patterns": F2,
        "S3_distinct_output_maps": S3,
        "merge_ratio_S3_over_F2": S3 / F2 if F2 else None,
    }


def main():
    results = []
    for sizes, seeds in [([2, 3, 3, 1], [0, 1, 2]),
                         ([2, 4, 4, 1], [0, 1, 2]),
                         ([2, 5, 5, 1], [0]),
                         ([2, 6, 6, 1], [0])]:
        for seed in seeds:
            net = rp.Net.random(sizes, seed)
            name = f"{sizes}-seed{seed}"
            t0 = time.perf_counter()
            r = analyze(net, name)
            r["seconds"] = time.perf_counter() - t0
            results.append(r)
            print(f"[done] {name}: F1={r['F1_feasible_layer1_prefixes']} "
                  f"S2={r['S2_distinct_carried_states']} "
                  f"(merge {r['merge_ratio_S2_over_F1']:.3f}) "
                  f"F2={r['F2_feasible_full_patterns']} S3={r['S3_distinct_output_maps']}",
                  flush=True)
    deg = rp.degenerate_net()
    r = analyze(deg, "degenerate-hand-built")
    results.append(r)
    print(f"[done] degenerate: F1={r['F1_feasible_layer1_prefixes']} "
          f"S2={r['S2_distinct_carried_states']} F2={r['F2_feasible_full_patterns']} "
          f"S3={r['S3_distinct_output_maps']}", flush=True)

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)"},
                   "runs": results}, f, indent=1, default=str)
    print("[saved] results/results.json")


if __name__ == "__main__":
    main()
