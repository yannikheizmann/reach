#!/usr/bin/env python3
"""Exp-013: the NU-FAMILY phase diagram (second probe; stresses M005
beyond the w-family). N(w, delta; nu) with level-2 dupe rows
(1,-nu),(1,-nu),(0,1), out (1,-1,1): f = sigma(x2) for ALL
parameters. Hand-derived class map over the (delta, nu) plane at
w in {1,-1,2} (README): 8 index-wise classes, NEW wall types (the
reader-sign wall nu=0 with the zero-form bloom; the tilted corner
wall delta = 2*nu + 2|w|), and the SIGNED-MATCHING GAP: the
C_III <-> C_III' correspondence is induced by a bit-complement of
the dupe rows, which NO unit matching can transport. Exact
Fractions."""

import importlib.util
import itertools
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


def net_wnu(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([2, 2, 3, 1], [
        ([[w, F(0)], [F(0), F(1)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def fd_paths(pd):
    return {k for k, v in pd["paths"].items()
            if v["dim"] == 2 and pd["dims1"][k[0]] == 2}


def cell_of(w, d, nu):
    W = abs(w)
    if d > 2 * W:
        return "CIIa" if nu > (d - 2 * W) / 2 else "CIIb"
    if d == 2 * W:
        return "CIIa" if nu > 0 else "CIIb"
    if d <= -2 * W:
        if nu > 0:
            return "CIII"
        if nu == 0:
            return "CIIIo"
        return "CIIIp"
    if nu > 0:
        return "CI"
    if nu == 0:
        return "CIo"
    return "CIm"


ALL8 = set(itertools.product((0, 1), repeat=3))
BLOOM4 = {(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1)}

EXPECTED_FD = {
    "CI":    {((1, 1), (1, 1, 1)), ((1, 1), (0, 0, 1)),
              ((1, 0), (1, 1, 0)), ((1, 0), (1, 1, 1)),
              ((0, 1), (0, 0, 1))}
             | {((0, 0), t) for t in ALL8},
    "CIo":   {((1, 1), (1, 1, 1)),
              ((1, 0), (1, 1, 0)), ((1, 0), (1, 1, 1))}
             | {((0, 1), t) for t in BLOOM4}
             | {((0, 0), t) for t in ALL8},
    "CIm":   {((1, 1), (1, 1, 1)),
              ((1, 0), (1, 1, 0)), ((1, 0), (1, 1, 1)),
              ((0, 1), (1, 1, 1))}
             | {((0, 0), t) for t in ALL8},
    "CIIa":  {((1, 1), (1, 1, 1)), ((1, 1), (0, 0, 1)),
              ((1, 0), (1, 1, 0)), ((1, 0), (1, 1, 1))},
    "CIIb":  {((1, 1), (1, 1, 1)),
              ((1, 0), (1, 1, 0)), ((1, 0), (1, 1, 1))},
    "CIII":  {((0, 1), (0, 0, 1))} | {((0, 0), t) for t in ALL8},
    "CIIIo": {((0, 1), t) for t in BLOOM4} | {((0, 0), t) for t in ALL8},
    "CIIIp": {((0, 1), (1, 1, 1))} | {((0, 0), t) for t in ALL8},
}

WS = [F(1), F(-1), F(2)]
DS = [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1), F(-1, 2), F(0),
      F(1, 2), F(1), F(3, 2), F(2), F(3), F(4), F(5), F(7)]
NUS = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2)]

CENSUS_TOTAL = {"CI": 100, "CIo": 25, "CIm": 75, "CIIa": 28, "CIIb": 76,
                "CIII": 52, "CIIIo": 13, "CIIIp": 39}
CENSUS_SLICE = {"CI": {1: 28, -1: 28, 2: 44}, "CIo": {1: 7, -1: 7, 2: 11},
                "CIm": {1: 21, -1: 21, 2: 33}, "CIIa": {1: 10, -1: 10, 2: 8},
                "CIIb": {1: 30, -1: 30, 2: 16}, "CIII": {1: 20, -1: 20, 2: 12},
                "CIIIo": {1: 5, -1: 5, 2: 3}, "CIIIp": {1: 15, -1: 15, 2: 9}}


def complement_path(k):
    s, t = k
    if s == (0, 1):
        return (s, (1 - t[0], 1 - t[1], t[2]))
    return k


def main():
    t0 = time.time()
    rng = random.Random(2027)

    points = [(w, d, nu) for w in WS for d in DS for nu in NUS]
    nets, pds = {}, {}
    for p in points:
        nets[p] = net_wnu(*p)
        pds[p] = deep_path_data(nets[p])

    # ---- P-1: map correctness (exact FD set matching) ---------------
    p1_bad, observed = [], {}
    for p in points:
        w, d, nu = p
        cell = cell_of(w, d, nu)
        fd = fd_paths(pds[p])
        ok = fd == EXPECTED_FD[cell]
        observed[p] = (cell, fd)
        if not ok:
            p1_bad.append({"p": [str(x) for x in p], "cell": cell,
                           "extra": sorted(str(k) for k in fd - EXPECTED_FD[cell]),
                           "missing": sorted(str(k) for k in EXPECTED_FD[cell] - fd)})

    # ---- P-2: census -------------------------------------------------
    census = Counter(cell_of(*p) for p in points)
    census_slice = {}
    for p in points:
        census_slice.setdefault((cell_of(*p), int(p[0])), 0)
        census_slice[(cell_of(*p), int(p[0]))] += 1
    p2_ok = (dict(census) == CENSUS_TOTAL and
             all(census_slice.get((c, wv), 0) == n
                 for c, per in CENSUS_SLICE.items() for wv, n in per.items()))

    # ---- P-3: within-class correspondence ---------------------------
    by_class = {}
    for p in points:
        by_class.setdefault(cell_of(*p), []).append(p)
    p3 = {}
    for cell, members in sorted(by_class.items()):
        if len(members) < 2:
            p3[cell] = {"n_members": len(members), "pairs": 0, "n_bad": 0}
            continue
        pairs, seen = [], set()
        while len(pairs) < 30:
            ia, ib = rng.sample(range(len(members)), 2)
            pk = (min(ia, ib), max(ia, ib))
            if pk not in seen:
                seen.add(pk)
                pairs.append((members[pk[0]], members[pk[1]]))
        bad = []
        for (pa, pb) in pairs:
            fa, fb = observed[pa][1], observed[pb][1]
            if fa != fb:
                bad.append({"pair": [str(pa), str(pb)], "stage": "fd_sets"})
                continue
            for k in fa:
                if (pds[pa]["paths"][k]["term"] != pds[pb]["paths"][k]["term"]
                        or pds[pa]["paths"][k]["dim"] != pds[pb]["paths"][k]["dim"]):
                    bad.append({"pair": [str(pa), str(pb)], "stage": "term_dim"})
                    break
        p3[cell] = {"n_members": len(members), "pairs": len(pairs),
                    "n_bad": len(bad), "bad": bad[:3]}

    # ---- P-4: the complement correspondence + matching-gap ----------
    cIII = by_class.get("CIII", [])
    cIIIp = by_class.get("CIIIp", [])
    comp_pairs = []
    if cIII and cIIIp:
        for _ in range(10):
            comp_pairs.append((rng.choice(cIII), rng.choice(cIIIp)))
    comp_bad, unit_match_hits = [], []
    S2 = list(itertools.permutations((0, 1)))
    S3 = list(itertools.permutations((0, 1, 2)))
    for (pa, pb) in comp_pairs:
        fa, fb = observed[pa][1], observed[pb][1]
        mapped = {complement_path(k) for k in fa}
        ok = mapped == fb
        term_ok = ok and all(
            pds[pa]["paths"][k]["dim"] == pds[pb]["paths"][complement_path(k)]["dim"]
            and pds[pa]["paths"][k]["term"] == pds[pb]["paths"][complement_path(k)]["term"]
            for k in fa)
        if not (ok and term_ok):
            comp_bad.append([str(pa), str(pb)])
        # exhaustive unit-matching transport: none should work
        for pi1 in S2:
            for pi2 in S3:
                for inv in (True, False):
                    if inv:
                        s_map = lambda s: tuple(s[pi1.index(j)] for j in (0, 1))
                        t_map = lambda t: tuple(t[pi2.index(j)] for j in (0, 1, 2))
                    else:
                        s_map = lambda s: tuple(s[pi1[j]] for j in (0, 1))
                        t_map = lambda t: tuple(t[pi2[j]] for j in (0, 1, 2))
                    transported = {(s_map(s), t_map(t)) for (s, t) in fa}
                    if transported == fb:
                        unit_match_hits.append([str(pa), str(pb), pi1, pi2, inv])
    p4 = {"pairs_checked": len(comp_pairs), "n_bad": len(comp_bad),
          "bad": comp_bad[:3],
          "unit_matching_transports_found": len(unit_match_hits),
          "note": "Hamming-weight obstruction: wt((0,0,1))=1 != 3=wt((1,1,1))"}

    # ---- P-5: separation ---------------------------------------------
    sig = lambda cell: (len({s for (s, t) in EXPECTED_FD[cell]}),
                        len(EXPECTED_FD[cell]))
    sigs = {}
    for cell in EXPECTED_FD:
        # signature = (FD pattern set, total, grading multiset) from expected
        grading = tuple(sorted(Counter(s for (s, t) in EXPECTED_FD[cell]).values()))
        sigs.setdefault((frozenset({s for (s, t) in EXPECTED_FD[cell]}),
                         len(EXPECTED_FD[cell]), grading), []).append(cell)
    p5 = {"signature_to_classes": {str(k): v for k, v in sigs.items()},
          "only_collision_is_CIII_CIIIp": (
              [v for v in sigs.values() if len(v) > 1] == [["CIII", "CIIIp"]])}

    # ---- P-6: function ------------------------------------------------
    ref = rp.Net([2, 1, 1], [
        ([[F(0), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])
    func_bad = [str(p) for p in points
                if not e3.func_equal_sample(nets[p], ref, n=500)]

    # ---- P-7: fingerprint ---------------------------------------------
    _, ref_classified, _ = e7.e4.terminal_states_with_witnesses(ref)
    ref_fp = {k for k, c in ref_classified.items() if c["full_dim_witness"]}
    fp_bad = [str(p) for p in points if deep_fingerprint(pds[p]) != ref_fp]

    # ---- P-8: w-mirror ------------------------------------------------
    mirror_bad = []
    for d in DS:
        for nu in NUS:
            if observed[(F(1), d, nu)][0] != observed[(F(-1), d, nu)][0]:
                mirror_bad.append([str(d), str(nu)])

    # ---- P-9: naive report -------------------------------------------
    naive_sizes = sorted({len(pds[p]["levels"][2]["states"]) for p in points})

    results = {
        "P1_map": {"n_points": len(points), "n_bad": len(p1_bad),
                   "pass": not p1_bad, "bad": p1_bad[:8]},
        "P2_census": {"predicted_total": CENSUS_TOTAL,
                      "observed_total": dict(census), "pass": p2_ok},
        "P3_within_class": p3,
        "P4_complement": p4,
        "P5_separation": p5,
        "P6_function": {"n": len(points), "n_bad": len(func_bad),
                        "pass": not func_bad, "bad": func_bad[:3]},
        "P7_fingerprint": {"n": len(points), "n_bad": len(fp_bad),
                           "pass": not fp_bad, "bad": fp_bad[:3]},
        "P8_wmirror": {"n_pairs": len(DS) * len(NUS), "n_bad": len(mirror_bad),
                       "pass": not mirror_bad, "bad": mirror_bad[:5]},
        "P9_naive_sizes": naive_sizes,
        "class_member_counts": dict(census),
        "cost": {"wall_seconds": round(time.time() - t0, 1),
                 "arithmetic": "fractions.Fraction (exact)"},
    }

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump(results, f, indent=1, default=str)
    print(json.dumps(results, indent=1, default=str))


if __name__ == "__main__":
    main()
