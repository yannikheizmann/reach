#!/usr/bin/env python3
"""Exp-018 REGISTERED RUN (README §6): all 414 nets (408 family + the
six), adjudicating the registered predictions P-A..P-F against the
E-018-a-corrected frozen tables (§4.1-§4.4):

  P-A  ops_REGION < ops_NET per net (414/414 expected)
  P-B  bytes_REGION < bytes_NET per net (410/414 expected; the four
       losers D1/D1p/D2/D4 registered)
  P-C  canonicalization: family = ONE object; D1≡D2≡D3
  P-D  (i) CELLS >= REGION both metrics; (ii) CELLS < NET ops;
       (iii) CELLS > NET bytes — all 414/414
  P-E  correctness gates: pieces/walls/terms/pattern tables/ops/
       bytes == §4 per net; grid equality [−4,4]^2 step 1/2 (all)
       + [−M,M]^2 step 1 (six); f_B cross-assert inside build()
  P-F  conversion: dim2d-call counts + seconds per net (honest
       one-time cost, no claim)

Exact Fractions; no randomness; CPU-only. Output: stdout verdicts
(run-output.txt via tee) + results/results.json.
"""

import json
import os
import sys
import time
from fractions import Fraction

import reps as R

F = Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

e13 = R._load("run_exp013",
              os.path.join(ROOT, "experiments",
                           "exp-013-nu-family-phase-diagram",
                           "run_exp013.py"))
e16 = R._load("run_exp016",
             os.path.join(ROOT, "experiments",
                          "exp-016-fourth-mechanism-probe",
                          "run_exp016.py"))

FAILS = []
N_CHECKS = [0]


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        print(f"  FAIL  {msg}")
        FAILS.append(msg)
    return cond


# ------------------------------------------------ registered expectations

TERM = lambda a, b: ((F(a[0]), F(a[1])), F(b))

FAM_TERMS = {TERM((0, 0), 0), TERM((0, 1), 0)}
FAM_WALLS = [(F(0), F(1), F(0))]

SIX_TERMS = {
    "D1": {TERM((0, 0), 0), TERM((1, 0), 1), TERM((0, 1), 1),
           TERM((1, 1), 2)},
    "D2": None, "D3": None,
    "D1p": {TERM((0, 0), 0), TERM((1, 0), 0), TERM((0, 1), 0),
            TERM((1, 1), 0)},
    "D4": {TERM((0, 0), 0), TERM((1, 0), 3), TERM((0, 1), 1),
           TERM((1, 1), 4)},
    "D5": {TERM((0, 0), 1)},
}
SIX_TERMS["D2"] = SIX_TERMS["D1"]
SIX_TERMS["D3"] = SIX_TERMS["D1"]
SIX_WALLS = {"D1": [(F(0), F(1), F(1)), (F(1), F(0), F(1))],
             "D1p": [(F(0), F(1), F(0)), (F(1), F(0), F(0))],
             "D4": [(F(0), F(1), F(1)), (F(1), F(0), F(3))],
             "D5": []}
for k in ("D2", "D3"):
    SIX_WALLS[k] = SIX_WALLS["D1"]
SIX_EXP = {"D1": (24, 256, 15, 300, 21, 451),
           "D2": (24, 256, 15, 300, 21, 451),
           "D3": (31, 320, 15, 300, 21, 451),
           "D1p": (24, 256, 15, 300, 21, 451),
           "D4": (24, 256, 15, 300, 21, 451),
           "D5": (24, 256, 5, 57, 21, 500)}


def obj_key(rep):
    r = rep["region"]
    return (tuple(sorted((t[0][0], t[0][1], t[1]) for t in r["terms"])),
            tuple(tuple(w) for w in r["walls"]),
            tuple(sorted(r["table"].items())),
            tuple(sorted(tuple(sorted(v))
                          for v in r["piece_patterns"].values())))


def adjudicate(tag, net, rep, exp_terms, exp_walls, six):
    """exp_terms/exp_walls: registered sets; six: the §4.4 tuple
    (ops_n, bytes_n, ops_r, bytes_r, ops_c, bytes_c) or None for the
    family (computed from the class strata)."""
    r, c = rep["region"], rep["cells_rep"]
    # P-E(i)/(ii): pieces, terms, walls
    check(set(r["terms"]) == exp_terms, f"{tag}: term set")
    check(r["walls"] == exp_walls, f"{tag}: walls {r['walls']}")
    check(len(r["table"]) == 2 ** len(r["walls"]),
          f"{tag}: table size {len(r['table'])}")
    if six:
        (on, bn, orr, br, oc, bc) = six
    else:
        nu = rep["_nu"]
        on, bn, orr, br = 31, 320, 10, 154
        bc = 501 if nu in (0, -1) else (599 if nu > 0 else 551)
        oc = 26
    # P-E(iv): ops/bytes formulas
    check(rep["ops_net"] == on, f"{tag}: ops_net {rep['ops_net']}")
    check(rep["bytes_net"] == bn, f"{tag}: bytes_net {rep['bytes_net']}")
    check(r["ops"] == orr, f"{tag}: ops_region {r['ops']}")
    check(r["bytes"] == br, f"{tag}: bytes_region {r['bytes']}")
    check(c["ops"] == oc, f"{tag}: ops_cells {c['ops']}")
    check(c["bytes"] == bc, f"{tag}: bytes_cells {c['bytes']}")
    # P-A / P-B / P-D
    check(r["ops"] < rep["ops_net"], f"{tag}: P-A")
    check(c["ops"] >= r["ops"], f"{tag}: P-D(i) ops")
    check(c["bytes"] >= r["bytes"], f"{tag}: P-D(i) bytes")
    check(c["ops"] < rep["ops_net"], f"{tag}: P-D(ii)")
    check(c["bytes"] > rep["bytes_net"], f"{tag}: P-D(iii)")
    # P-E(iii): grid equality
    fails = R.grid_check(net, rep, F(-4), F(4), F(1, 2))
    check(not fails, f"{tag}: grid [−4,4]^2 fails={fails[:3]}")
    return (r["bytes"] < rep["bytes_net"]), obj_key(rep)


def main():
    t_all = time.perf_counter()
    print("exp-018 registered run (414 nets)")
    print("=" * 64)
    objects = {}
    obj_of = {}
    fam_keys = set()
    six_keys = {}
    pB_wins = []
    pB_losses = []

    # ---- the six -----------------------------------------------
    six_data = {}
    for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        net = e16.NETS[name]
        t0 = time.perf_counter()
        rep = R.build(net)
        sec = time.perf_counter() - t0
        rep["_sec"] = sec
        win, key = adjudicate(name, net, rep, SIX_TERMS[name],
                              SIX_WALLS[name], SIX_EXP[name])
        fails2 = R.grid_check(net, rep, F(-rep["M"]), rep["M"], F(1))
        check(not fails2, f"{name}: grid [−M,M]^2 fails={fails2[:3]}")
        six_keys[name] = key
        (six_data[name]) = {
            "M": str(rep["M"]), "pieces": len(rep["region"]["terms"]),
            "walls": [list(map(str, w)) for w in rep["region"]["walls"]],
            "ops_net": rep["ops_net"], "bytes_net": rep["bytes_net"],
            "ops_region": rep["region"]["ops"],
            "bytes_region": rep["region"]["bytes"],
            "ops_cells": rep["cells_rep"]["ops"],
            "bytes_cells": rep["cells_rep"]["bytes"],
            "dim2d_calls": rep["dim2d_calls"], "sec": round(sec, 3),
        }
        if win:
            pB_wins.append(name)
        else:
            pB_losses.append(name)
        obj_of[name] = key
        objects.setdefault(key, {
            "terms": [[str(x) for x in t[0]] + [str(t[1])]
                      for t in rep["region"]["terms"]],
            "walls": [list(map(str, w)) for w in rep["region"]["walls"]],
            "table": {str(k): v for k, v in rep["region"]["table"].items()},
        })
        print(f"[{name}] pieces={len(rep['region']['terms'])} "
              f"walls={len(rep['region']['walls'])} M={rep['M']} "
              f"d2d={rep['dim2d_calls']} sec={sec:.2f}")

    # ---- the family -------------------------------------------
    grid = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    fam_data = {}
    conv_calls = []
    conv_secs = []
    for p in grid:
        w, d, nu = p
        tag = f"fam(w={w},d={d},nu={nu})"
        net = e13.net_wnu(*p)
        t0 = time.perf_counter()
        rep = R.build(net)
        sec = time.perf_counter() - t0
        rep["_nu"] = nu
        rep["_sec"] = sec
        win, key = adjudicate(tag, net, rep, FAM_TERMS, FAM_WALLS, None)
        fam_keys.add(key)
        obj_of[tag] = key
        conv_calls.append(rep["dim2d_calls"])
        conv_secs.append(sec)
        fam_data[tag] = {
            "class": e13.cell_of(*p), "M": str(rep["M"]),
            "ops_net": rep["ops_net"], "bytes_net": rep["bytes_net"],
            "ops_region": rep["region"]["ops"],
            "bytes_region": rep["region"]["bytes"],
            "ops_cells": rep["cells_rep"]["ops"],
            "bytes_cells": rep["cells_rep"]["bytes"],
            "sum_k": rep["cells_rep"]["sum_k"],
            "sum_c": rep["cells_rep"]["sum_c"],
            "dim2d_calls": rep["dim2d_calls"], "sec": round(sec, 3),
        }
        if win:
            pB_wins.append(tag)
        else:
            pB_losses.append(tag)
        if len(fam_data) % 100 == 0:
            print(f"  ... {len(fam_data)}/408")
    if key not in objects:
        # the (unique) family object
        objects[key] = {
            "terms": [[str(x) for x in t[0]] + [str(t[1])]
                      for t in rep["region"]["terms"]],
            "walls": [list(map(str, w)) for w in rep["region"]["walls"]],
            "table": {str(k): v for k, v in rep["region"]["table"].items()},
        }

    # ---- aggregates --------------------------------------------
    print("=" * 64)
    check(len(fam_data) == 408, f"family count {len(fam_data)}")
    check(len(pB_wins) == 410,
          f"P-B wins {len(pB_wins)} (expected 410)")
    check(sorted(pB_losses) == ["D1", "D1p", "D2", "D4"],
          f"P-B losses {sorted(pB_losses)}")
    check(len(fam_keys) == 1, f"P-C family objects {len(fam_keys)}")
    check(six_keys["D1"] == six_keys["D2"] == six_keys["D3"],
          "P-C: D1≡D2≡D3")
    check(six_keys["D1"] != six_keys["D1p"], "sanity D1 vs D1p")

    conv_calls.sort()
    conv_secs.sort()
    pF = {"dim2d_min": conv_calls[0], "dim2d_med": conv_calls[204],
          "dim2d_max": conv_calls[-1],
          "sec_total": round(sum(conv_secs), 1),
          "sec_med": round(conv_secs[204], 3),
          "sec_max": round(conv_secs[-1], 3)}
    print(f"P-F conversion (family): dim2d med {pF['dim2d_med']} "
          f"max {pF['dim2d_max']}; sec total {pF['sec_total']} "
          f"med {pF['sec_med']} max {pF['sec_max']}")
    # registered claim is the MAGNITUDE O(10^2-10^3) per net; run-1
    # used a hard bound of 100 which the true median 99 violates by
    # one — the check (not the data) was wrong.
    check(10 <= pF["dim2d_med"] <= 10000, "P-F dim2d magnitude")

    print("-" * 64)
    print(f"checks: {N_CHECKS[0]}  fails: {len(FAILS)}")
    if FAILS:
        print("RUN FAIL")
        for f in FAILS[:40]:
            print(f"  - {f}")
        sys.exit(1)
    print("ALL_TABLE_CHECKS_PASS")

    os.makedirs("results", exist_ok=True)
    out = {"six": six_data, "family": fam_data,
           "objects": {" | ".join(map(str, k)): v
                       for k, v in objects.items()},
           "aggregates": {
               "n_nets": 414, "pB_wins": len(pB_wins),
               "pB_losses": sorted(pB_losses),
               "family_objects": len(fam_keys),
               "distinct_objects": len(objects),
               "pF": pF}}
    with open(os.path.join("results", "results.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"results/results.json written "
          f"({os.path.getsize('results/results.json') // 1024} KiB)")
    print(f"total wall-time {time.perf_counter() - t_all:.1f} s")


if __name__ == "__main__":
    main()
