#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ144 duty 3 + duty 5 — SPOT RE-DERIVATIONS from the LCG stream.

My own code throughout. Construction pinned from the frozen prereg +
the committed executor (run_exp043.py at 3deeabf), never from memory:
  - LCG: x = (1664525*x + 1013904223) % 2**32, seed 20261120
  - v() = F(next(g) % 5 - 2), 14 draws/net in order
    W1(2x2), b1(2), W2(2x2), b2(2), outw(2)
  - rp.Net([2,2,2,1], [(W1,b1),(W2,b2),([outw],[F(0)])])
  - func_key = sha256(json.dumps(region, sort_keys=True, default=str))
    [FG-P1 convention verbatim: full canonical region]
  - arr_key  = sha256(json.dumps(sorted [[str,str,str]] walls tuple,
    sort_keys=True, default=str))
Machinery loaded via run_fd27 exactly as the prereg pins (rp, reps).
NEVER imports probe_l92.py / l78-fg-p1-verify2.py.
Exact strings in every decision path. Skips: any exception is recorded
and FAILS the spot (F2) — no float anywhere in a decision.
"""
import importlib.util
import json
import hashlib
import os
import sys
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
EXP = R + "/experiments/exp-043-h007-decoration-gap"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp, reps = fd27.rp, fd27.reps


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def net_at(g, v):
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


col = {r["n"]: r for r in json.load(
    open(EXP + "/results/postrepair-func-column-exp043.json"))}
results = json.load(open(EXP + "/results/exp043-results.json"))
exhibits = results["exhibits"]

# fixed spot nets + the duplicated-func pair 7/14 (chosen from the
# column: func key 2417dec8… carried by nets 7 and 14) + degenerate
# nf=0 net located by scan (first n with an empty wall list).
SPOT = {1, 7, 14, 17, 70, 113, 125, 205, 306, 986}
DUP_KEY = "2417dec8a644122f44a678d8d807fcac74b6d315c35611d5c2525a8d81038ada"
SCAN_MAX = 1000  # degenerate scan horizon (first 0-wall net within it)

g = lcg(20261120)


def v():
    return F(next(g) % 5 - 2)


failures = []
def check(cond, msg):
    print(("  OK  " if cond else "  FAIL ") + msg)
    if not cond:
        failures.append(msg)


built = {}
deg_found = None
k = 0
while k < SCAN_MAX:
    net = net_at(g, v)
    k += 1
    if k in SPOT or deg_found is None:
        try:
            region = reps.build(net)["region"]
        except Exception as e:
            built[k] = {"skip": type(e).__name__}
            continue
        walls = sorted([[str(a), str(b), str(c)]
                        for (a, b, c) in region["walls"]])
        terms = [[[str(ta), str(tb)], str(tbb)]
                 for ((ta, tb), tbb) in region["terms"]]
        built[k] = {"fk": sha(region), "ak": sha(walls),
                    "walls": walls, "terms": terms,
                    "pieces": region["pieces"]}
        if deg_found is None and len(walls) == 0:
            deg_found = k
    if k >= SCAN_MAX:
        break

print("scan done to n=%d; degenerate nf=0 net first found at n=%s"
      % (k, deg_found))
if deg_found is None:
    check(False, "no degenerate net in scan horizon (widening needed)")

targets = sorted(SPOT | {deg_found})
print("\n=== per-net spot verification (func_key vs the committed column) ===")
for n in targets:
    b = built.get(n)
    if b is None or "skip" in b:
        check(False, "net %d: SKIP under repaired machinery (%s) — F2"
              % (n, b.get("skip") if b else "not built"))
        continue
    check(b["fk"] == col[n]["func"],
          "net %d [%s]: my func_key == column (%s…%s) [walls=%d pieces=%d]"
          % (n, col[n]["stratum"], b["fk"][:12], b["fk"][-8:],
             len(b["walls"]), b["pieces"]))

print("\n=== duty 3 exhibit pair checks ===")
for idx, (n1, n2) in enumerate([(70, 125), (306, 986)]):
    ex = exhibits[idx]
    print("exhibit %d (arr %s…, n_funcs=%d):" % (idx + 1, ex["arr_key"][:12], ex["n_funcs"]))
    b1, b2 = built[n1], built[n2]
    check(b1["ak"] == b2["ak"], "nets %d/%d: MY arr keys EQUAL" % (n1, n2))
    check(b1["fk"] != b2["fk"], "nets %d/%d: MY func keys DIFFER" % (n1, n2))
    check(b1["ak"] == ex["arr_key"],
          "my arr_key == recorded exhibit arr_key (%s…)" % ex["arr_key"][:12])
    check(b1["walls"] == ex["net_regions"][str(n1)]["walls"],
          "net %d: my walls == recorded walls" % n1)
    check(b2["walls"] == ex["net_regions"][str(n2)]["walls"],
          "net %d: my walls == recorded walls" % n2)
    check(b1["terms"] == ex["net_regions"][str(n1)]["terms"],
          "net %d: my terms == recorded terms" % n1)
    check(b2["terms"] == ex["net_regions"][str(n2)]["terms"],
          "net %d: my terms == recorded terms" % n2)

print("\n=== duty 3 refinement invariant spot checks ===")
b7, b14 = built[7], built[14]
check(b7["fk"] == DUP_KEY and b14["fk"] == DUP_KEY,
      "nets 7/14: my func keys both == the column's shared key 2417dec8…")
check(b7["ak"] == b14["ak"], "nets 7/14: SAME shared func key ⟹ SAME arr key")
if deg_found is not None:
    bd = built[deg_found]
    check(bd["walls"] == [], "degenerate net %d: walls EMPTY (nf=0)" % deg_found)
    check(bd["ak"] == sha([]), "degenerate net %d: arr key == sha of empty tuple" % deg_found)
# pairwise same-func ⟹ same-arr over the whole rebuilt spot set
by_fk = {}
for n in targets:
    b = built.get(n)
    if b and "fk" in b:
        by_fk.setdefault(b["fk"], []).append(n)
pair_ok = True
for fk, ns in by_fk.items():
    aks = {built[n]["ak"] for n in ns}
    if len(aks) > 1:
        pair_ok = False
        print("  VIOLATION: fk %s… spans arr keys over nets %s" % (fk[:12], ns))
check(pair_ok, "pairwise same-func ⟹ same-arr over all %d rebuilt spot nets" % len(by_fk))

print("\n=== duty 5 exhibit-1 extra: the pair relation end-to-end ===")
b70, b125 = built[70], built[125]
check(b70["walls"] == b125["walls"], "nets 70/125: wall tuples byte-identical")
check(b70["terms"] != b125["terms"], "nets 70/125: term decoration DIFFERS")
print("  net 70 terms: %s" % b70["terms"])
print("  net 125 terms: %s" % b125["terms"])

print("\nFAILURES: %d" % len(failures))
for f in failures:
    print("  - %s" % f)
