#!/usr/bin/env python3
# H046-P5: the k1 = 1 boundary theorem — proof-branch
# verification. Preregistered (hypotheses/H046-*.md, dated
# block): (a) six hand-branch nets, one per proof branch;
# (b) 300 fresh random k1 = 1 nets (k2 in {2,4,8}, 100 each,
# seeds 60000+1000*ci+si). W: all law-PASS, pocket-free, 0
# eval mismatches -> theorem booked with P4 as the matching
# upper bound (threshold k1 = 2 exactly). K: a hole -> weaken/
# fence. X: eval mismatch -> instrument protocol.

import os, sys, json, time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P4 = _load("h046_p4", os.path.join(HERE, "h046p4_probe.py"))
CEN = P4.CEN

def hand_net(sizes, layers):
    return CEN.rp.Net(list(sizes), layers)

def check(tag, rpnet, expect_fp=None):
    net_t = P4.to_p1_net(rpnet)
    prof, cells = P4.pockets_and_profile(net_t)
    mism, checked = P4.eval_agreement(rpnet, net_t, cells)
    ok = prof["law_pass"] and prof["n_pocketed_classes"] == 0 \
        and mism == 0
    print("%-28s cells=%2d fp=%d law=%s pocketed_cls=%d eval=%d/%d %s"
          % (tag, prof["n_cells"], prof["n_fp"],
             "PASS" if prof["law_pass"] else "FAIL",
             prof["n_pocketed_classes"], checked - mism, checked,
             "OK" if ok else "*** FAIL ***"))
    if not ok:
        sys.exit(2)
    return prof

def main():
    t0 = time.time()
    rows = []
    # ---- (a) hand-branch nets (one per proof branch) ----
    # (i) generic strip: b2 != 0; class (0,1) = P- + strip
    rows.append(("i-generic-strip",
        check("i-generic-strip", hand_net(
            [2, 1, 2, 1],
            [([[F(1), F(0)]], [F(0)]),
             ([[F(1)], [F(-1)]], [F(-1), F(1)]),
             ([[F(1), F(1)]], [F(0)])]))))
    # (ii) b2_j = 0, W2[j,0] > 0: C+ = empty branch
    rows.append(("ii-b0-wpos", check("ii-b0-wpos", hand_net(
        [2, 1, 2, 1],
        [([[F(1), F(0)]], [F(0)]),
         ([[F(1)], [F(-1)]], [F(0), F(1)]),
         ([[F(1), F(1)]], [F(0)])]))))
    # (iii) b2_j = 0, W2[j,0] < 0: no-constraint branch
    rows.append(("iii-b0-wneg", check("iii-b0-wneg", hand_net(
        [2, 1, 2, 1],
        [([[F(1), F(0)]], [F(0)]),
         ([[F(-1)], [F(1)]], [F(0), F(-1)]),
         ([[F(1), F(1)]], [F(0)])]))))
    # (iv) dead unit: b2_j = 0 and W2[j,0] = 0
    rows.append(("iv-dead-unit", check("iv-dead-unit", hand_net(
        [2, 1, 2, 1],
        [([[F(1), F(0)]], [F(0)]),
         ([[F(0)], [F(1)]], [F(0), F(-1)]),
         ([[F(1), F(1)]], [F(0)])]))))
    # (v) wall tangent at the box edge: a1 = x - 2 <= 0 on box
    rows.append(("v-wall-tangent", check("v-wall-tangent", hand_net(
        [2, 1, 2, 1],
        [([[F(1), F(0)]], [F(-2)]),
         ([[F(1)], [F(-1)]], [F(-1), F(1)]),
         ([[F(1), F(1)]], [F(0)])]))))
    # (vi) wall left of the box: P- empty, all cells in P+
    rows.append(("vi-wall-missing", check("vi-wall-missing", hand_net(
        [2, 1, 2, 1],
        [([[F(1), F(0)]], [F(5)]),
         ([[F(1)], [F(-1)]], [F(-1), F(1)]),
         ([[F(1), F(1)]], [F(0)])]))))
    print("HAND BRANCHES ALL VERIFIED; firing the 300-net battery")
    # ---- (b) 300 fresh random k1 = 1 nets ----
    n_ok = 0
    for ci, k2 in enumerate((2, 4, 8)):
        for si in range(100):
            seed = 60000 + 1000 * ci + si
            rpnet = CEN.random_net([2, 1, k2, 1], seed)
            net_t = P4.to_p1_net(rpnet)
            prof, cells = P4.pockets_and_profile(net_t)
            mism, checked = P4.eval_agreement(rpnet, net_t, cells)
            if not (prof["law_pass"]
                    and prof["n_pocketed_classes"] == 0
                    and mism == 0):
                print("FAILURE at k2=%d seed=%d: law=%s pocketed=%d "
                      "eval_mism=%d" % (k2, seed, prof["law_pass"],
                                        prof["n_pocketed_classes"],
                                        mism))
                sys.exit(2)
            n_ok += 1
            if si % 25 == 0:
                print("  k2=%d s%d: ok (cells=%d fp=%d)"
                      % (k2, si, prof["n_cells"], prof["n_fp"]))
    print("RANDOM BATTERY: %d/300 clean (law PASS, pocket-free, "
          "eval 0 mismatches)" % n_ok)
    out = {"fired": "2026-11-23", "probe": "H046-P5",
           "hand_branches": [dict(tag=t, **p) for (t, p) in rows],
           "random_battery": {"n_ok": n_ok, "n_total": 300}}
    with open(os.path.join(HERE, "h046p5-results.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True, default=str)
    print("wrote results json; total %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
