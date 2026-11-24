#!/usr/bin/env python3
"""exp-021 probe: machinery-side validation against the frozen §4
witness tables, BEFORE the registered sweep and BEFORE the
registration freeze. Any FAIL is preserved verbatim and corrected
only via README §0 entries (E-021-pre-N), then re-probed.

Checks per witness (18 = 6 per family):
  1. build3 asserts pass (single-term pieces; unique-pattern pieces;
     pieces == machinery f_B).
  2. M, REGION (P, W, wall set, ops, bytes, table size),
     CELLS (sum_k, sum_c, ops, bytes), NET (ops, bytes) == the
     frozen tables.
  3. Grid gates A ([−2,2]³ step 1), B (odd-quarter offsets),
     C ([−M,M]³ step M/4): routed REGION f == net f, 0 failures.
  4. F-5'(i) machine-check: every wall is load-bearing (removing it
     yields a feasible reduced pattern meeting two pieces).
Plus per family: the six REGION reps are byte-identical
(canonicalization), and conversion costs (dim3d calls, seconds) are
measured for the run budget (P-H).
"""

import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import reps3 as R  # noqa: E402

FAILS = []
N_OK = 0


def check(name, cond):
    global N_OK
    if cond:
        N_OK += 1
    else:
        FAILS.append(name)
        print(f"FAIL {name}")


WALLS_A = [(0, 1, 0, 0)]
WALLS_B = [(0, 1, 1, 0)]
WALLS_C = [(0, 0, 1, 0), (0, 1, 0, 0)]

# (builder, (w,d,nu), M, walls, P, W, opsR, bytesR, table_size,
#  sum_k, sum_c, opsC, bytesC, opsN, bytesN)
WIT = {
    "A": [
        ("net_wnu3", (1, 1, F(1, 2)), 5, WALLS_A, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_wnu3", (1, 1, F(0)), 4, WALLS_A, 2, 1, 14, 202, 2,
         4, 4, 36, 661, 35, 352),
        ("net_wnu3", (1, 1, F(-1, 2)), 5, WALLS_A, 2, 1, 14, 202, 2,
         5, 4, 36, 727, 35, 352),
        ("net_wnu3", (2, 3, 1), F(13, 2), WALLS_A, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_wnu3", (-1, 4, F(1, 2)), 14, WALLS_A, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_wnu3", (1, 7, F(1, 2)), 23, WALLS_A, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_wnu3", (1, 3, F(-1)), 8, WALLS_A, 2, 1, 14, 202, 2,
         4, 4, 36, 661, 35, 352),  # E-021-1 dupe-class witness
    ],
    "B": [
        ("net_n3", (1, 1, F(1, 2)), 5, WALLS_B, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_n3", (1, 1, F(0)), 4, WALLS_B, 2, 1, 14, 202, 2,
         4, 4, 36, 661, 35, 352),
        ("net_n3", (1, 1, F(-1, 2)), 5, WALLS_B, 2, 1, 14, 202, 2,
         5, 4, 36, 727, 35, 352),
        ("net_n3", (2, 3, 1), F(13, 2), WALLS_B, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_n3", (-1, 4, F(1, 2)), 14, WALLS_B, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_n3", (1, 7, F(1, 2)), 23, WALLS_B, 2, 1, 14, 202, 2,
         5, 5, 36, 791, 35, 352),
        ("net_n3", (1, 3, F(-1)), 8, WALLS_B, 2, 1, 14, 202, 2,
         4, 4, 36, 661, 35, 352),  # E-021-1 dupe-class witness
    ],
    "C": [
        ("net_n3c", (1, 1, F(1, 2)), 5, WALLS_C, 4, 2, 21, 396, 4,
         13, 11, 43, 1771, 48, 464),
        ("net_n3c", (1, 1, F(0)), 4, WALLS_C, 4, 2, 21, 396, 4,
         10, 8, 43, 1381, 48, 464),
        ("net_n3c", (1, 1, F(-1, 2)), 5, WALLS_C, 4, 2, 21, 396, 4,
         13, 8, 43, 1579, 48, 464),
        ("net_n3c", (1, 3, F(1, 2)), 11, WALLS_C, 4, 2, 21, 396, 4,
         13, 11, 43, 1771, 48, 464),
        ("net_n3c", (1, 5, 1), 12, WALLS_C, 4, 2, 21, 396, 4,
         13, 11, 43, 1771, 48, 464),
        ("net_n3c", (1, 1, 1), 4, WALLS_C, 4, 2, 21, 396, 4,
         13, 11, 43, 1771, 48, 464),
        ("net_n3c", (1, 3, F(-1)), 8, WALLS_C, 4, 2, 21, 396, 4,
         10, 8, 43, 1381, 48, 464),  # E-021-1 dupe-class witness
    ],
}

GRID_B = [F(1, 4), F(3, 4), F(5, 4), F(7, 4),
          F(-1, 4), F(-3, 4), F(-5, 4), F(-7, 4)]


def region_json(rep):
    reg = rep["region"]
    return json.dumps({
        "pieces": reg["pieces"],
        "terms": [[str(c) for c in t[0]] + [str(t[1])]
                 for t in reg["terms"]],
        "walls": [[str(c) for c in w] for w in reg["walls"]],
        "table": {str(k): v for k, v in reg["table"].items()},
        "ops": reg["ops"], "bytes": reg["bytes"]}, sort_keys=True)


def main():
    t0 = time.time()
    fam_json = {}
    costs = []
    for fam, rows in WIT.items():
        for (bname, p, M, walls, P, W, oR, bR, tsz,
             sum_k, sum_c, oC, bC, oN, bN) in rows:
            tag = f"{fam} {p}"
            net = getattr(R, bname)(*p)
            t1 = time.time()
            rep = R.build3(net)
            dt = time.time() - t1
            costs.append((tag, rep["dim3d_calls"], dt))
            reg, cel = rep["region"], rep["cells_rep"]
            check(f"{tag} M", rep["M"] == M)
            check(f"{tag} pieces", reg["pieces"] == P)
            check(f"{tag} walls", reg["walls"] == walls)
            check(f"{tag} opsR", reg["ops"] == oR)
            check(f"{tag} bytesR", reg["bytes"] == bR)
            check(f"{tag} table size", len(reg["table"]) == tsz)
            check(f"{tag} sum_k", cel["sum_k"] == sum_k)
            check(f"{tag} sum_c", cel["sum_c"] == sum_c)
            check(f"{tag} opsC", cel["ops"] == oC)
            check(f"{tag} bytesC", cel["bytes"] == bC)
            check(f"{tag} opsN", rep["ops_net"] == oN)
            check(f"{tag} bytesN", rep["bytes_net"] == bN)
            # grid gates
            for gname, vals in (
                    ("A", R.grid_vals(F(-2), F(2), 4)),
                    ("B", GRID_B),
                    ("C", R.grid_vals(F(-rep["M"]), F(rep["M"]), 8))):
                fails = R.grid_check(net, rep, vals)
                check(f"{tag} grid {gname} ({len(vals)**3} pts)",
                      fails == [])
                if fails:
                    print(f"   first fail: {fails[0]}")
            # F-5'(i) exact machine-check: removing any single wall
            # leaves a feasible reduced pattern meeting two pieces.
            rem = R.wall_removal_collision(rep, rep["cells_pc"])
            check(f"{tag} walls load-bearing ({len(rem)} walls)",
                  len(rem) == len(reg["walls"]) and all(rem.values()))
            fam_json.setdefault(fam, []).append(region_json(rep))
        check(f"{fam} canonicalization (7 byte-identical reps)",
              len(set(fam_json[fam])) == 1)

    print(f"checks passed: {N_OK - len(FAILS)}  failed: {len(FAILS)}")
    if costs:
        mx = max(c[1] for c in costs)
        med = sorted(c[1] for c in costs)[len(costs) // 2]
        tot = sum(c[2] for c in costs)
        print(f"dim3d calls: median {med}, max {mx}; "
              f"build time total {tot:.1f}s "
              f"({tot / len(costs):.2f}s/net)")
    if FAILS:
        print("PROBE: FAIL — diagnose, correct via E-021-N, "
              "re-probe before any registered run.")
        sys.exit(1)
    print("PROBE: ALL_PASS")
    print(f"wall: {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
