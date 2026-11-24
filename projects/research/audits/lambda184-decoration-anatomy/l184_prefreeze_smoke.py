#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l184_prefreeze_smoke.py — C-5 DECORATION-ANATOMY pre-freeze grounding
smoke (the H007 prereg's own precedent: preconditions computed first-hand
BEFORE freezing; recorded in the skeleton as the cost-projection basis).

Grounding only — NO measurement of the lane's object, no entropies, no
descriptor keys beyond the func/arr spot checks. Builds the first SMOKE_N
nets of the frozen E-FD-027-d ensemble via the REGISTERED route only
(machinery loaded through run_fd27 exactly as the executor/λ144 pin),
verifies sha(region) per net against the frozen postrepair column, and
measures per-net build cost + a stage breakdown (certified_box /
masked_forms_direct / full reps.build) for the skeleton's cost plan.

Never imports probe_pair87.py / l78-fg-p1-verify*.py. Read-only on every
frozen substrate. Outputs l184-smoke.json in THIS directory.
"""
import importlib.util
import json
import os
import time
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
COLUMN = os.path.join(
    R, "experiments/exp-043-h007-decoration-gap/results/"
    "postrepair-func-column-exp043.json")
SMOKE_N = 60


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps
tropics = reps.tropics


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def sha(obj):
    import hashlib
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def net_at(g, v):
    """One net from the LCG stream (FG-P1 construction verbatim)."""
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


def main():
    t_import = time.perf_counter()
    with open(COLUMN) as fh:
        rows = json.load(fh)
    col = {r["n"]: r["func"] for r in rows}
    assert len(col) == 10000 and len(set(col.values())) == 8008

    g = lcg(20261120)

    def v():
        return F(next(g) % 5 - 2)

    builds = []
    t_box = t_forms = t_build = 0.0
    t0 = time.perf_counter()
    n = 0
    mismatches = 0
    while n < SMOKE_N:
        net = net_at(g, v)
        n += 1
        ta = time.perf_counter()
        big, M = tropics.certified_box(net)
        tb = time.perf_counter()
        t_box += tb - ta
        forms = tropics.masked_forms_direct(net)
        tc = time.perf_counter()
        t_forms += tc - tb
        rep = reps.build(net)
        td = time.perf_counter()
        t_build += td - tc
        fk = sha(rep["region"])
        ok = (fk == col[n])
        if not ok:
            mismatches += 1
        builds.append({
            "n": n, "func_ok": ok, "W": len(rep["region"]["walls"]),
            "P": rep["region"]["pieces"],
            "build_s": round(td - tc, 6),
        })
    t_total = time.perf_counter() - t0

    per_net = t_build / SMOKE_N
    res = {
        "smoke_n": SMOKE_N,
        "func_key_matches": SMOKE_N - mismatches,
        "mismatches": mismatches,
        "t_import_and_column_s": round(t_import and 0.0, 3),
        "t_total_s": round(t_total, 3),
        "t_full_build_s": round(t_build, 3),
        "t_certified_box_s": round(t_box, 3),
        "t_masked_forms_s": round(t_forms, 3),
        "per_net_build_s": round(per_net, 6),
        "projected_8008_class_builds_s": round(per_net * 8008, 1),
        "projected_10000_builds_s": round(per_net * 10000, 1),
        "W_hist": {},
        "P_hist": {},
        "per_net_min_max": [round(min(b["build_s"] for b in builds), 6),
                            round(max(b["build_s"] for b in builds), 6)],
    }
    for b in builds:
        res["W_hist"][str(b["W"])] = res["W_hist"].get(str(b["W"]), 0) + 1
        res["P_hist"][str(b["P"])] = res["P_hist"].get(str(b["P"]), 0) + 1
    with open(os.path.join(HERE, "l184-smoke.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
