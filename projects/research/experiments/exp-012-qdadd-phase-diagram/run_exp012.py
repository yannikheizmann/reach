#!/usr/bin/env python3
"""Exp-012: the (w, delta) QDADD PHASE DIAGRAM. The deep QDADD class
of N(w, delta) as a constructible function of parameters over the
whole plane: hand-derived class map (README) vs exact machinery, 187
grid points across all cells/walls/axis/origin. Correspondence within
classes (index-wise FD path sets + dims + terminals), separation
across classes, function + fingerprint uniformity. Exact Fractions."""

import importlib.util
import json
import os
import random
import time
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))

spec7 = importlib.util.spec_from_file_location("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e7 = importlib.util.module_from_spec(spec7)
spec7.loader.exec_module(e7)

rp = e7.e4.rp
e3 = e7.e4.e3
F = Fraction

deep_path_data = e7.deep_path_data
deep_fingerprint = e7.deep_fingerprint


def net_wdelta(w, delta):
    w, delta = F(w), F(delta)
    return rp.Net([2, 2, 3, 1], [
        ([[w, F(0)], [F(0), F(1)]], [delta, F(0)]),
        ([[F(1), F(-1)], [F(1), F(-1)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def fd_paths(pd):
    return {k for k, v in pd["paths"].items()
            if v["dim"] == 2 and pd["dims1"][k[0]] == 2}


def cell_of(w, d):
    """The hand-derived class map (README)."""
    W = abs(w)
    if w == 0 and d == 0:
        return "C0"
    if w == 0:
        if d > 0:
            return "CIIa" if d < 2 else "CIIb"
        return "CIII"
    if d > 2 * W:
        return "CIIa" if d < 2 + 2 * W else "CIIb"
    if d == 2 * W:
        return "CIIa"
    if d <= -2 * W:
        return "CIII"
    return "CI"


def kind_of(w, d):
    W = abs(w)
    if w == 0 and d == 0:
        return "origin"
    if w == 0:
        return "axis"
    if d == 2 * W:
        return "wall_2W"
    if d == -2 * W:
        return "wall_m2W"
    if d == 2 + 2 * W:
        return "wall_corner"
    return "interior"


EXPECTED = {
    "CI":   {"patterns": {(1, 1), (1, 0), (0, 1), (0, 0)},
             "grading": {(1, 1): 2, (1, 0): 2, (0, 1): 1, (0, 0): 8},
             "total": 13},
    "CIIa": {"patterns": {(1, 1), (1, 0)},
             "grading": {(1, 1): 2, (1, 0): 2}, "total": 4},
    "CIIb": {"patterns": {(1, 1), (1, 0)},
             "grading": {(1, 1): 1, (1, 0): 2}, "total": 3},
    "CIII": {"patterns": {(0, 1), (0, 0)},
             "grading": {(0, 1): 1, (0, 0): 8}, "total": 9},
    "C0":   {"patterns": {(1, 1), (1, 0), (0, 1), (0, 0)},
             "grading": {(1, 1): 1, (1, 0): 8, (0, 1): 1, (0, 0): 8},
             "total": 18},
}

WS = [F(-4), F(-2), F(-3, 2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2), F(4)]
DS = [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1), F(-1, 2), F(0),
      F(1, 2), F(1), F(3, 2), F(2), F(3), F(4), F(5), F(7)]


def main():
    t0 = time.time()
    rng = random.Random(2026)

    points = [(w, d) for w in WS for d in DS]
    nets, pds = {}, {}
    for (w, d) in points:
        nets[(w, d)] = net_wdelta(w, d)
        pds[(w, d)] = deep_path_data(nets[(w, d)])

    # ---- P-1: map correctness --------------------------------------
    p1_bad, table = [], []
    observed_sig = {}
    for (w, d) in points:
        pd = pds[(w, d)]
        cell = cell_of(w, d)
        fdpat = {s for s, dd in pd["dims1"].items() if dd == 2}
        fd = fd_paths(pd)
        grading = dict(Counter(s for (s, t) in fd))
        exp = EXPECTED[cell]
        ok = (fdpat == set(exp["patterns"]) and grading == exp["grading"]
              and len(fd) == exp["total"])
        if not ok:
            p1_bad.append({"w": str(w), "d": str(d), "cell": cell,
                           "fdpat": sorted(str(s) for s in fdpat),
                           "grading": {str(k): v for k, v in grading.items()},
                           "total": len(fd)})
        sig = (len(fdpat), len(fd), tuple(sorted(grading.values())))
        observed_sig.setdefault(sig, set()).add(cell)
        table.append({"w": str(w), "d": str(d), "kind": kind_of(w, d),
                      "cell": cell, "states": len(fdpat),
                      "fd_paths": len(fd),
                      "grading": {str(k): v for k, v in sorted(grading.items())},
                      "naive_terminal_size": len(pd["levels"][2]["states"]),
                      "map_ok": ok})
    p1_pass = not p1_bad

    # ---- P-2: within-class index-wise correspondence ---------------
    by_class = {}
    for (w, d) in points:
        by_class.setdefault(cell_of(w, d), []).append((w, d))
    p2 = {}
    for cell, members in sorted(by_class.items()):
        if len(members) < 2:
            p2[cell] = {"n_members": len(members), "pairs_checked": 0,
                        "n_bad": 0, "note": "singleton"}
            continue
        if len(members) <= 12:
            pairs = [(members[a], members[b])
                     for a in range(len(members)) for b in range(a + 1, len(members))]
        else:
            pairs, seen = [], set()
            while len(pairs) < 30:
                ia, ib = rng.sample(range(len(members)), 2)
                pk = (min(ia, ib), max(ia, ib))
                if pk not in seen:
                    seen.add(pk)
                    pairs.append((members[pk[0]], members[pk[1]]))
        bad = []
        for (pa, pb) in pairs:
            fa, fb = fd_paths(pds[pa]), fd_paths(pds[pb])
            if fa != fb:
                bad.append({"pair": [str(pa), str(pb)], "stage": "fd_sets"})
                continue
            for k in fa:
                ta = pds[pa]["paths"][k]["term"]
                tb = pds[pb]["paths"][k]["term"]
                da = pds[pa]["paths"][k]["dim"]
                db = pds[pb]["paths"][k]["dim"]
                if ta != tb or da != db:
                    bad.append({"pair": [str(pa), str(pb)], "stage": "dim_or_term",
                                "path": [str(x) for x in k]})
                    break
        p2[cell] = {"n_members": len(members), "pairs_checked": len(pairs),
                    "n_bad": len(bad), "bad": bad[:5]}

    # ---- P-3: cross-class separation --------------------------------
    p3 = {"signature_to_cells": {str(k): sorted(v) for k, v in observed_sig.items()},
          "signature_determines_class": all(len(v) == 1 for v in observed_sig.values())}

    # ---- P-4: function identity on the whole plane -------------------
    ref = rp.Net([2, 1, 1], [
        ([[F(0), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])
    func_bad = [str(p) for p in points
                if not e3.func_equal_sample(nets[p], ref, n=500)]

    # ---- P-5: fingerprint uniformity (T-FP) --------------------------
    _, ref_classified, _ = e7.e4.terminal_states_with_witnesses(ref)
    ref_fp = {k for k, c in ref_classified.items() if c["full_dim_witness"]}
    fp_bad = [str(p) for p in points if deep_fingerprint(pds[p]) != ref_fp]

    # ---- P-7: named headline specimens (from the README) -------------
    specimens = {
        "N(1,-5)": (F(1), F(-5), "CIII"),
        "N(-3,-1)~N(-2,-3)": (F(-2), F(-3), "CI"),
        "N(0,1)": (F(0), F(1), "CIIa"),
        "N(0,3)": (F(0), F(3), "CIIb"),
        "N(0,-1)": (F(0), F(-1), "CIII"),
        "N(0,0)": (F(0), F(0), "C0"),
        "N(1,2)": (F(1), F(2), "CIIa"),
        "N(1,4)": (F(1), F(4), "CIIb"),
        "N(1,-2)": (F(1), F(-2), "CIII"),
        "N(1/2,3)": (F(1, 2), F(3), "CIIb"),
        "N(4,7)": (F(4), F(7), "CI"),
    }
    p7 = {}
    for name, (w, d, cell) in specimens.items():
        pd = pds[(w, d)]
        p7[name] = {"cell": cell_of(w, d), "predicted": cell,
                    "fd_paths": len(fd_paths(pd)),
                    "predicted_total": EXPECTED[cell]["total"],
                    "ok": cell_of(w, d) == cell
                    and len(fd_paths(pd)) == EXPECTED[cell]["total"]}

    results = {
        "P1_map": {"n_points": len(points), "n_bad": len(p1_bad),
                   "pass": p1_pass, "bad": p1_bad[:10]},
        "P2_within_class": p2,
        "P3_separation": p3,
        "P4_function": {"n": len(points), "n_bad": len(func_bad),
                        "pass": not func_bad, "bad": func_bad[:5]},
        "P5_fingerprint": {"n": len(points), "n_bad": len(fp_bad),
                           "pass": not fp_bad, "bad": fp_bad[:5],
                           "ref_fp": sorted(str(k) for k in ref_fp)},
        "P7_specimens": p7,
        "class_member_counts": {c: len(m) for c, m in sorted(by_class.items())},
        "table": table,
        "cost": {"wall_seconds": round(time.time() - t0, 1),
                 "arithmetic": "fractions.Fraction (exact)"},
    }

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(results, f, indent=1, default=str)
    slim = {k: v for k, v in results.items() if k != "table"}
    print(json.dumps(slim, indent=1, default=str))


if __name__ == "__main__":
    main()
