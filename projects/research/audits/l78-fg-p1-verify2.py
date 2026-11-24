#!/usr/bin/env python3
"""λ78 verification pass 2: EXACT equality decision (arrangement
vertex test) for the largest equal-fingerprint/different-func_key
split groups + the structural exhibit for frozen nets 1 vs 389."""
import importlib.util, os, json, hashlib, time
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

R = "/Users/yannikheizmann/github/research"
OUT = R + "/audits/l78-fg-p1-verify-results.json"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(mod)
    except SystemExit: pass
    return mod

t0 = time.time()
fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps
print(f"[{time.time()-t0:.1f}s] machinery loaded", flush=True)

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

def net_n(seed, n):
    g = lcg(seed)
    net = None
    for i in range(1, n + 1):
        net = make_net(g)
    return net

BOXLINES = [(F(1), F(0), F(2)), (F(-1), F(0), F(2)),
            (F(0), F(1), F(2)), (F(0), F(-1), F(2))]

def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    return ((b1 * c2 - b2 * c1) / det, (a2 * c1 - a1 * c2) / det)

def exactly_equal(n1, n2, w1=None, w2=None):
    if w1 is None: w1 = [tuple(x) for x in reps.build(n1)["region"]["walls"]]
    if w2 is None: w2 = [tuple(x) for x in reps.build(n2)["region"]["walls"]]
    lines = set(w1) | set(w2) | set(BOXLINES)
    seen = set()
    for p, q in combinations(lines, 2):
        pt = line_point(p, q)
        if pt is None or pt in seen: continue
        if any(abs(v) > 2 for v in pt): continue
        seen.add(pt)
        if rp.forward(n1, pt)[0][0] != rp.forward(n2, pt)[0][0]:
            return False, str(pt)
    return True, len(seen)

hunt = json.load(open(R + "/audits/l78-fg-p1-audit-results.json"))["hunt"]
splits = hunt["split_groups_equal_fp_diff_fk"]
splits.sort(key=lambda g: -g["size"])

RES = {"groups": [], "exhibit": {}}
eq_total = diff_total = 0
for grp in splits[:12]:
    members = grp["members"]
    seed0 = 20261120 if members[0][0] == "frozen-sub" else 20261122
    rep = net_n(seed0, members[0][1])
    w_rep = [tuple(x) for x in reps.build(rep)["region"]["walls"]]
    pairs = []
    for (src, n) in members[1:12]:
        m = net_n(20261120 if src == "frozen-sub" else 20261122, n)
        eq, info = exactly_equal(rep, m, w_rep)
        eq_total += eq; diff_total += (not eq)
        pairs.append({"vs": [src, n], "exactly_equal_on_box": eq,
                      "vertices_tested_or_witness": info})
    RES["groups"].append({"fp": grp["fp"], "size": grp["size"],
                          "distinct_fk": grp["distinct_fk"],
                          "pairs": pairs})
    json.dump(RES, open(OUT, "w"), indent=1, default=str)
    print(f"group {grp['fp'][:8]} size {grp['size']}: "
          f"{sum(1 for p in pairs if p['exactly_equal_on_box'])}"
          f"/{len(pairs)} exact-equal", flush=True)

RES["summary"] = {"pairs_exact_equal": eq_total,
                  "pairs_found_different": diff_total}

# structural exhibit: frozen nets 1 vs 389
n1 = net_n(20261120, 1); n389 = net_n(20261120, 389)
r1 = reps.build(n1)["region"]; r389 = reps.build(n389)["region"]
eq, info = exactly_equal(n1, n389)
RES["exhibit"] = {
    "nets": "frozen #1 vs #389",
    "exactly_equal_on_box": eq, "vertices_tested": info,
    "same_fk": json.dumps(r1, sort_keys=True, default=str) ==
               json.dumps(r389, sort_keys=True, default=str),
    "same_sorted_terms": sorted(map(str, r1["terms"])) ==
                         sorted(map(str, r389["terms"])),
    "same_sorted_walls": sorted(map(str, r1["walls"])) ==
                         sorted(map(str, r389["walls"])),
    "same_table_pairs": sorted((k, r1["terms"][v]) for k, v in r1["table"].items()) ==
                        sorted((k, r389["terms"][v]) for k, v in r389["table"].items()),
    "region_1": {"pieces": r1["pieces"],
                 "walls": [[str(c) for c in w] for w in r1["walls"]],
                 "terms": [str(t) for t in r1["terms"]],
                 "table": {str(k): v for k, v in sorted(r1["table"].items())}},
    "region_389": {"pieces": r389["pieces"],
                   "walls": [[str(c) for c in w] for w in r389["walls"]],
                   "terms": [str(t) for t in r389["terms"]],
                   "table": {str(k): v for k, v in sorted(r389["table"].items())}},
}
json.dump(RES, open(OUT, "w"), indent=1, default=str)
print("EXHIBIT:", json.dumps({k: v for k, v in RES["exhibit"].items()
      if k in ("exactly_equal_on_box", "same_fk", "same_sorted_terms",
               "same_sorted_walls", "same_table_pairs")}), flush=True)
print(f"summary: {eq_total} exact-equal, {diff_total} different", flush=True)
print(f"DONE {time.time()-t0:.0f}s", flush=True)
