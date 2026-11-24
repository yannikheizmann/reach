#!/usr/bin/env python3
"""Exp-018 PROBE (README §7): adjudicate the registered tables §4.1-§4.4
on the six + family representatives (one per class/nu-stratum + a
deterministic slice), BEFORE any registered run. Checks:

  P-E(i)   pieces == expected count (f_B cross-assert inside build())
  P-E(ii)  wall set == registered, canonical, sorted
  P-E(iii) grid equality: [−4,4]^2 step 1/2 (all) + [−M,M]^2 step 1 (six)
  P-E(iv)  ops/bytes == §4.4 for NET / REGION / CELLS
  P-E(v)   pattern table: every registered pattern maps to the
           registered term (key = bits over sorted walls); every
           pattern realized on the grid is assigned
  P-C      family objects identical across probe strata; D1≡D2≡D3

Exact Fractions; no randomness. Output: probe-output.txt (tee).
"""

import os
import sys
from fractions import Fraction

import reps as R

F = Fraction
rp = R.rp

import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e13 = _load("run_exp013",
            os.path.join(ROOT, "experiments",
                         "exp-013-nu-family-phase-diagram",
                         "run_exp013.py"))
e16 = _load("run_exp016",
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


# ---------------------------------------------------- registered tables

TERM = lambda a, b: ((F(a[0]), F(a[1])), F(b))

FAMILY_TERMS = {TERM((0, 0), 0), TERM((0, 1), 0)}
FAMILY_WALLS = [(F(0), F(1), F(0))]
FAMILY_TABLE = {(0,): TERM((0, 0), 0), (1,): TERM((0, 1), 0)}

SIX = {
    "D1": {"terms": {TERM((0, 0), 0), TERM((1, 0), 1), TERM((0, 1), 1),
                     TERM((1, 1), 2)},
           "walls": [(F(0), F(1), F(1)), (F(1), F(0), F(1))],
           "table": {(0, 0): TERM((0, 0), 0), (0, 1): TERM((1, 0), 1),
                     (1, 0): TERM((0, 1), 1), (1, 1): TERM((1, 1), 2)},
           "pieces": 4, "ops_r": 15, "bytes_r": 300,
           "ops_n": 24, "bytes_n": 256, "ops_c": 21, "bytes_c": 451},
    "D2": None,   # identical object to D1 (P-C)
    "D3": None,   # identical object to D1 (P-C); NET is the n2=3 shape
    "D1p": {"terms": {TERM((0, 0), 0), TERM((1, 0), 0), TERM((0, 1), 0),
                     TERM((1, 1), 0)},
            "walls": [(F(0), F(1), F(0)), (F(1), F(0), F(0))],
            "table": {(0, 0): TERM((0, 0), 0), (0, 1): TERM((1, 0), 0),
                      (1, 0): TERM((0, 1), 0), (1, 1): TERM((1, 1), 0)},
            "pieces": 4, "ops_r": 15, "bytes_r": 300,
            "ops_n": 24, "bytes_n": 256, "ops_c": 21, "bytes_c": 451},
    "D4": {"terms": {TERM((0, 0), 0), TERM((1, 0), 3), TERM((0, 1), 1),
                     TERM((1, 1), 4)},
           "walls": [(F(0), F(1), F(1)), (F(1), F(0), F(3))],
           "table": {(0, 0): TERM((0, 0), 0), (0, 1): TERM((1, 0), 3),
                     (1, 0): TERM((0, 1), 1), (1, 1): TERM((1, 1), 4)},
           "pieces": 4, "ops_r": 15, "bytes_r": 300,
           "ops_n": 24, "bytes_n": 256, "ops_c": 21, "bytes_c": 451},
    "D5": {"terms": {TERM((0, 0), 1)},
           "walls": [],
           "table": {(): TERM((0, 0), 1)},
           "pieces": 1, "ops_r": 5, "bytes_r": 57,
           "ops_n": 24, "bytes_n": 256, "ops_c": 21, "bytes_c": 500},
}
SIX["D2"] = dict(SIX["D1"])
SIX["D3"] = dict(SIX["D1"])
SIX["D3"]["ops_n"] = 31      # n2 = 3
SIX["D3"]["bytes_n"] = 320


def obj_key(rep):
    """Canonical object identity for P-C comparisons."""
    r = rep["region"]
    return (tuple(sorted(tuple((t[0][0], t[0][1], t[1])) for t in r["terms"])),
            tuple(tuple(w) for w in r["walls"]),
            tuple(sorted((k, r["table"][k]) for k in r["table"])))


def check_region(tag, net, rep, exp, extra_grid_big=False):
    r = rep["region"]
    check(len(r["terms"]) == exp["pieces"], f"{tag}: pieces {len(r['terms'])}")
    check(set(r["terms"]) == exp["terms"], f"{tag}: term set")
    check(r["walls"] == exp["walls"], f"{tag}: walls {r['walls']}")
    check(len(r["table"]) == 2 ** len(r["walls"]),
          f"{tag}: table size {len(r['table'])}")
    # P-E(v): registered pattern→term map (bits over SORTED walls)
    W = len(r["walls"])
    for key, pidx in r["table"].items():
        bits = tuple((key >> (W - 1 - d)) & 1 for d in range(W))
        check(r["terms"][pidx] == exp["table"][bits],
              f"{tag}: pattern {bits} -> {r['terms'][pidx]}")
    check(r["ops"] == exp["ops_r"], f"{tag}: ops_region {r['ops']}")
    check(r["bytes"] == exp["bytes_r"], f"{tag}: bytes_region {r['bytes']}")
    check(rep["ops_net"] == exp["ops_n"], f"{tag}: ops_net {rep['ops_net']}")
    check(rep["bytes_net"] == exp["bytes_n"],
          f"{tag}: bytes_net {rep['bytes_net']}")
    check(rep["cells_rep"]["ops"] == exp["ops_c"],
          f"{tag}: ops_cells {rep['cells_rep']['ops']}")
    check(rep["cells_rep"]["bytes"] == exp["bytes_c"],
          f"{tag}: bytes_cells {rep['cells_rep']['bytes']}")
    # P-E(iii): grid equality
    fails = R.grid_check(net, rep, F(-4), F(4), F(1, 2))
    check(not fails, f"{tag}: grid [−4,4]^2 step 1/2 fails={fails[:3]}")
    if extra_grid_big:
        fails2 = R.grid_check(net, rep, F(-rep["M"]), rep["M"], F(1))
        check(not fails2, f"{tag}: grid [−M,M]^2 step 1 fails={fails2[:3]}")


def main():
    print("exp-018 probe (registered tables, pre-run)")
    print("=" * 60)

    # ---- the six -------------------------------------------------
    keys = {}
    for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        net = e16.NETS[name]
        rep = R.build(net)
        print(f"[{name}] pieces={len(rep['region']['terms'])} "
              f"walls={len(rep['region']['walls'])} "
              f"M={rep['M']} d2d={rep['dim2d_calls']}")
        check_region(name, net, rep, SIX[name], extra_grid_big=True)
        keys[name] = obj_key(rep)
    # P-C: D1 ≡ D2 ≡ D3 identical objects
    check(keys["D1"] == keys["D2"] == keys["D3"],
          "P-C: D1/D2/D3 REGION objects identical")
    check(keys["D1"] != keys["D1p"], "sanity: D1 vs D1p differ")

    # ---- family representatives ----------------------------------
    grid = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    seen = set()
    fam_keys = set()
    probe_pts = []
    for p in grid:
        c = e13.cell_of(*p)
        st = ("0" if p[2] == 0 else "1" if p[2] == 1
              else "-1" if p[2] == -1 else "m")
        k = (c, st)
        if k not in seen:
            seen.add(k)
            probe_pts.append(p)
    for i, p in enumerate(grid):
        if i % 37 == 0:
            probe_pts.append(p)
    probe_pts = list(dict.fromkeys(probe_pts))
    print(f"family probe nets: {len(probe_pts)} "
          f"(classes/strata: {sorted(seen)})")
    for p in probe_pts:
        w, d, nu = p
        tag = f"fam(w={w},d={d},nu={nu})"
        net = e13.net_wnu(*p)
        rep = R.build(net)
        exp = {"terms": FAMILY_TERMS, "walls": FAMILY_WALLS,
               "table": FAMILY_TABLE, "pieces": 2, "ops_r": 10,
               "bytes_r": 154, "ops_n": 31, "bytes_n": 320,
               "ops_c": 26,
               "bytes_c": 501 if nu in (0, -1)
               else (599 if nu > 0 else 551)}  # E-018-a
        check_region(tag, net, rep, exp)
        fam_keys.add(obj_key(rep))
    check(len(fam_keys) == 1,
          f"P-C: family objects identical ({len(fam_keys)} distinct)")

    print("=" * 60)
    print(f"checks: {N_CHECKS[0]}  fails: {len(FAILS)}")
    if FAILS:
        print("PROBE FAIL")
        for f in FAILS:
            print(f"  - {f}")
        sys.exit(1)
    print("PROBE ALL_PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
