#!/usr/bin/env python3
# H046-P6: the box-geometry question — do k1 = 2 pockets
# vanish when the box contains every wall crossing and bend?
#
# Preregistered (hypotheses/H046-*.md, dated block):
#  1. Reproducibility gate: rebuild all 1340 P4 nets, assert
#     the BOX=2 pocketed-tag set equals the committed
#     h046p4-results.json's 55 (else X).
#  2. W/K population: the 25 k1=2 pocketed nets at BOX=100.
#  3. Fresh battery: 300 random [2,2,{3,4,8},1] at BOX=100
#     (seeds 70000+1000*ci+si).
#  4. Exploratory (no bar): the 30 k1>=3 pocketed P4 nets
#     at BOX=100.
# W: gate + all 25 pocket-free at 100 + 300 fresh pocket-free
#    + 0 eval mismatches -> box-geometry law booked.
# K: any k1=2 pocket survives/appears at 100 -> in-plane
#    rigidity FALSE, book the counterexample.
# X: eval mismatch or gate failure -> instrument protocol.

import os, sys, json, time

HERE = os.path.dirname(os.path.abspath(__file__))

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P4 = _load("h046_p4", os.path.join(HERE, "h046p4_probe.py"))
P1 = P4.P1          # the same module instance P4 enumerates with
CEN = P4.CEN

def profile_at_box(net_t, box, rpnet=None):
    old = P1.BOX
    P1.BOX = box
    try:
        prof, cells = P4.pockets_and_profile(net_t)
        mism = checked = None
        if rpnet is not None:
            mism, checked = P4.eval_agreement(rpnet, net_t, cells)
    finally:
        P1.BOX = old
    return prof, mism, checked

def main():
    t0 = time.time()
    # ---- 1. reproducibility gate (pinned box) ----
    print("building the 1340 P4 arms (verbatim)...")
    arms = P4.build_arms()
    assert len(arms) == 1340, len(arms)
    jrows = json.load(open(os.path.join(HERE,
              "h046p4-results.json")))["rows"]
    j_pocketed = {r["tag"] for r in jrows
                  if r["n_pocketed_classes"] > 0}
    assert len(j_pocketed) == 55, len(j_pocketed)
    got_pocketed = set()
    for (arm, tag, task, k1, rpnet) in arms:
        net_t = P4.to_p1_net(rpnet)
        prof, _, _ = profile_at_box(net_t, 2)
        if prof["n_pocketed_classes"] > 0:
            got_pocketed.add(tag)
    if got_pocketed != j_pocketed:
        print("X-PROTOCOL: gate mismatch; only-in-rerun=%s "
              "only-in-json=%s"
              % (sorted(got_pocketed - j_pocketed),
                 sorted(j_pocketed - got_pocketed)))
        sys.exit(2)
    print("GATE PASSED: same 55 pocketed tags at the pinned box")
    # ---- 2. W/K population: the 25 k1=2 pocketed at BOX=100 ----
    k12_pocketed = [(a, t, ta, k, n) for (a, t, ta, k, n) in arms
                    if k == 2 and t in j_pocketed]
    assert len(k12_pocketed) == 25, len(k12_pocketed)
    survived = []
    for (arm, tag, task, k1, rpnet) in k12_pocketed:
        net_t = P4.to_p1_net(rpnet)
        prof, mism, checked = profile_at_box(net_t, 100, rpnet)
        ok = prof["n_pocketed_classes"] == 0 and mism == 0
        print("BOX100 %-22s cells=%3d fp=%3d pocketed_cls=%d "
              "eval=%d/%d %s"
              % (tag, prof["n_cells"], prof["n_fp"],
                 prof["n_pocketed_classes"],
                 (checked - mism) if checked is not None else -1,
                 checked if checked is not None else -1,
                 "POCKET-FREE" if ok else "*** POCKETED ***"))
        if not ok:
            survived.append((tag, prof, mism, checked))
    # ---- 3. fresh battery at BOX=100 ----
    fresh_bad = []
    for ci, k2 in enumerate((3, 4, 8)):
        for si in range(100):
            seed = 70000 + 1000 * ci + si
            rpnet = CEN.random_net([2, 2, k2, 1], seed)
            net_t = P4.to_p1_net(rpnet)
            prof, mism, checked = profile_at_box(net_t, 100,
                                                 rpnet)
            if prof["n_pocketed_classes"] > 0 or mism != 0:
                fresh_bad.append(("rnd-[2,2,%d,1]-s%d"
                                  % (k2, si), prof, mism))
                print("FRESH FAILURE k2=%d s%d" % (k2, si))
    print("FRESH BATTERY: %d/300 clean at BOX=100"
          % (300 - len(fresh_bad)))
    # ---- 4. exploratory: the 30 k1>=3 pocketed at BOX=100 ----
    k13_pocketed = [(a, t, ta, k, n) for (a, t, ta, k, n) in arms
                    if k >= 3 and t in j_pocketed]
    assert len(k13_pocketed) == 30, len(k13_pocketed)
    expl = []
    for (arm, tag, task, k1, rpnet) in k13_pocketed:
        net_t = P4.to_p1_net(rpnet)
        prof, mism, checked = profile_at_box(net_t, 100, rpnet)
        expl.append({"tag": tag, "k1": k1,
                     "n_cells": prof["n_cells"],
                     "pocketed_cls":
                         prof["n_pocketed_classes"],
                     "eval_mism": mism})
    n_expl_pocketed = sum(1 for e in expl if e["pocketed_cls"] > 0)
    print("EXPLORATORY k1>=3 at BOX=100: %d/30 still pocketed "
          "(recorded, no bar)" % n_expl_pocketed)
    for e in expl:
        if e["pocketed_cls"] > 0:
            print("  still-pocketed: %s (k1=%d, cells=%d)"
                  % (e["tag"], e["k1"], e["n_cells"]))
    # ---- adjudication data ----
    w = (not survived) and (not fresh_bad)
    print("ADJUDICATION: %s"
          % ("W (box-geometry law stands)" if w else
             "K (a k1=2 pocket survives at BOX=100)"))
    out = {"fired": "2026-11-23", "probe": "H046-P6",
           "gate_passed": True,
           "k12_at_box100_pocket_free": w,
           "survived": [t for (t, p, m, c) in survived],
           "fresh_bad": [t for (t, p, m) in fresh_bad],
           "exploratory_k13": expl}
    with open(os.path.join(HERE, "h046p6-results.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote results json; total %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
