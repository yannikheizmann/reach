#!/usr/bin/env python3
"""lambda76 chunk A, follow-up: concretely exhibit X2's disconnected
equal-term comps (the addendum-hand-analysis counterexample), with
direct witnesses."""
import importlib.util
import os
from fractions import Fraction as F

REPO = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", REPO + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps

for nm in ("X2", "X4"):
    net = dict(fd27.all_nets())[nm]
    rep = reps.build(net)
    reg = rep["region"]
    terms = reg["terms"]
    print("%s: sizes=%s  W=%d  P=%d  |S|=%d  distinct terms=%d"
          % (nm, net.sizes, len(reg["walls"]), reg["pieces"],
             len(reg["table"]), len(set(terms))))
    # which comps share a term?
    from collections import defaultdict
    byterm = defaultdict(list)
    for i, t in enumerate(terms):
        byterm[t].append(i)
    for t, comps in byterm.items():
        if len(comps) > 1:
            print("  SHARED term %s on comps %s" % (t, comps))
            for c in comps:
                print("    comp %d patterns %s" %
                      (c, reg["piece_patterns"][str(c)]
                       if str(c) in reg["piece_patterns"]
                       else reg["piece_patterns"].get(c)))
    # direct witnesses for the two 0-comps of X2 / shared comps
    if nm == "X2":
        w1 = (F(1), F(1))     # quadrant I
        w2 = (F(-1), F(-1))   # quadrant III
        for w in (w1, w2):
            pi = 0
            for (a1, a2, c) in reg["walls"]:
                pi = (pi << 1) | (1 if a1 * w[0] + a2 * w[1] + c >= 0 else 0)
            print("  witness %s: f=%s piece(table)=%s" %
                  (w, rp.forward(net, w)[0][0], reg["table"].get(pi)))
        # separation: f is NOT affine on the segment between them
        mid = (F(1, 1), F(-1, 2))  # passes through quadrant IV
        pts = [(F(1), F(1)), (F(0), F(0)), (F(-1), F(-1))]
        # check affine-ness along the line between the witnesses
        seg = [(F(1) - F(i, 4), F(1) - F(i, 4)) for i in range(9)]
        vals = [rp.forward(net, p)[0][0] for p in seg]
        affine = all(
            vals[k + 1] - vals[k] == vals[1] - vals[0]
            for k in range(len(vals) - 1))
        print("  f along the diagonal x1=x2 from (1,1) to (-1,-1): %s"
              % [str(v) for v in vals])
        print("  affine along the whole segment: %s (False = genuine "
              "kink between the comps)" % affine)
