#!/usr/bin/env python3
# H046-P6 adjudication part 2: the transient-window verification.
# Mechanism (hand-derived, first-hand, from the s92 dissection):
# the box-image parallelogram's chord along the shared layer-1
# wall is too short to carry the pocketed class's V-side trace
# interval; the chord end grows linearly in B, so the pocket
# must HEAL at a finite box.
#  Razor (s92, weights dissected in h046p6_adjudicate.py):
#   u along the wall {a_2 = 0} is (469x - 16611)/21248, and the
#   class (0,1,0) needs u >= 64/35 on that wall.  Healing box
#   B* = 1941257/16415 ~ 118.26: POCKETED at B=118, POCKET-FREE
#   at B=119.
#  Escalation: all 14 BOX=100 k1=2 survivors at B in
#   {200, 10^4, 10^6} (prediction: all healed).
#  Exploratory (no bar): the 10 k1>=3 nets still pocketed at
#   BOX=100, at B=10^6.

import os, sys, json, time

HERE = os.path.dirname(os.path.abspath(__file__))

import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

P4 = _load("h046_p4", os.path.join(HERE, "h046p4_probe.py"))
P1 = P4.P1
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
    out = {"fired": "2026-11-23", "probe": "H046-P6-verify",
           "razor_B_star": "1941257/16415"}
    # ---- 1. razor on s92 ----
    print("rebuilding the P4 arms (verbatim)...")
    arms = P4.build_arms()
    s92 = next(n for (a, t, ta, k, n) in arms if t == "bump-k1z2-s92")
    s18 = next(n for (a, t, ta, k, n) in arms
               if t == "rnd-[2, 2, 12, 1]-s18")
    print("RAZOR prediction: B* = 1941257/16415 ~ 118.26 "
          "(pocketed at 118, pocket-free at 119)")
    razor = []
    for B in (100, 117, 118, 119, 120, 150):
        net_t = P4.to_p1_net(s92)
        prof, mism, checked = profile_at_box(net_t, B, s92)
        pc = prof["pockets_per_class"]
        print("RAZOR B=%-6d pocketed_cls=%d class010_pockets=%s "
              "eval=%d/%d"
              % (B, prof["n_pocketed_classes"],
                 pc.get("0|1|0", 1), checked - mism, checked))
        razor.append({"B": B, "pocketed_cls":
                      prof["n_pocketed_classes"],
                      "class_0_1_0": pc.get("0|1|0", 1),
                      "eval_mism": mism})
        assert mism == 0, "X: eval mismatch at B=%d" % B
    out["razor_s92"] = razor
    # ---- 2. escalation of all 14 k1=2 survivors ----
    fresh_k2si = [(3, [0, 1, 15]), (4, [42, 75, 78, 83]),
                  (8, [4, 6, 15, 34, 78])]
    survivors = [("bump-k1z2-s92", s92),
                 ("rnd-[2, 2, 12, 1]-s18", s18)]
    for ci, (k2, sis) in enumerate(fresh_k2si):
        for si in sis:
            seed = 70000 + 1000 * ci + si
            survivors.append(("rnd-[2,2,%d,1]-s%d" % (k2, si),
                             CEN.random_net([2, 2, k2, 1], seed)))
    assert len(survivors) == 14, len(survivors)
    esc = []
    for B in (200, 10 ** 4, 10 ** 6):
        n_pocket = 0
        for (tag, rpnet) in survivors:
            net_t = P4.to_p1_net(rpnet)
            prof, mism, checked = profile_at_box(net_t, B, rpnet)
            assert mism == 0, "X: eval mismatch %s B=%d" % (tag, B)
            if prof["n_pocketed_classes"] > 0:
                n_pocket += 1
                print("  STILL POCKETED at B=%d: %s" % (B, tag))
        print("ESCALATION B=%-8d: %d/14 survivors still pocketed"
              % (B, n_pocket))
        esc.append({"B": B, "still_pocketed": n_pocket})
    out["escalation_k12"] = esc
    # ---- 3. exploratory: the 10 k1>=3 still-pocketed at 10^6 ----
    tags13 = ["bump-k13-s4", "bump-k13-s45", "fold-k14-s11",
              "fold-k14-s32", "rnd-[2, 3, 8, 1]-s24",
              "rnd-[2, 3, 8, 1]-s78", "rnd-[2, 4, 8, 1]-s14",
              "rnd-[2, 4, 8, 1]-s19", "rnd-[2, 4, 8, 1]-s51",
              "rnd-[2, 4, 8, 1]-s92"]
    by_tag = {t: n for (a, t, ta, k, n) in arms}
    expl = []
    n_still = 0
    for tag in tags13:
        rpnet = by_tag[tag]
        net_t = P4.to_p1_net(rpnet)
        prof, mism, checked = profile_at_box(net_t, 10 ** 6, rpnet)
        assert mism == 0, "X: eval mismatch %s" % tag
        expl.append({"tag": tag, "B": 10 ** 6,
                     "pocketed_cls": prof["n_pocketed_classes"]})
        if prof["n_pocketed_classes"] > 0:
            n_still += 1
            print("  k1>=3 STILL POCKETED at B=10^6: %s"
                  % tag)
    print("EXPLORATORY k1>=3 at B=10^6: %d/10 still pocketed "
          "(no bar)" % n_still)
    out["exploratory_k13_B1e6"] = expl
    with open(os.path.join(HERE, "h046p6-verify-results.json"),
              "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote verify json; total %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
