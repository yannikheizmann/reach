#!/usr/bin/env python3
"""exp-021 REGISTERED RUN (README §5 predictions P-A..P-H).

Universe: the 952 exp-020 nets, verbatim grids:
  Part A embedded  (net_wnu3): 408 = WS x DS x NUS
  Part B tilted    (net_n3):    408 = WS x DS x NUS
  Part C non-prism (net_n3c):   136 = {1} x DS x NUS

Per net: build3 (reps3, the frozen §2 protocol) then
  P-A  pieces == 2/2/4; walls == the family analytic sets;
       grid gates A/B/C zero failures; build asserts live.
  P-B  REGION byte-identity within family (region_json sets).
  P-C  ops_REGION < ops_NET (14<35, 14<35, 21<48).
  P-D  bytes_REGION < bytes_NET < bytes_CELLS with the piecewise
       CELLS table (Σk,ΣC by ν-class).
  P-E  ops_CELLS vs ops_NET ordering (36>=35; 43<48).
  P-F  margin ratios (ops 2.50/2.50/2.29; bytes 1.74/1.74/1.17).
  P-G  every wall load-bearing (exact removal-collision check).
  P-H  conversion cost per net (dim3d calls, seconds), honest.

Exact Fractions; no randomness; CPU-only. Artifacts compact:
per-net scalar rows only (no member lists); the distinct REGION
objects stored once per family.
"""

import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import reps3 as R  # noqa: E402

# grid constants copied verbatim from run_exp020.py (frozen)
WS = [F(1), F(-1), F(2)]
DS = [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1), F(-1, 2),
      F(0), F(1, 2), F(1), F(3, 2), F(2), F(3), F(4), F(5), F(7)]
NUS = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2)]


def M_formula(w, delta, nu):
    """The E-020-pre-1 corrected hand formula (verbatim)."""
    w, delta, nu = F(w), F(delta), F(nu)
    M2 = abs(delta / w)
    for a in (nu, 1 - nu, 1 + nu):
        if a != 0:
            M2 = max(M2, abs(delta / a))
    return F(2) + abs(delta / w) + M2


# registered expected values (README §3, frozen)
WALLS = {
    "A": [(0, 1, 0, 0)],
    "B": [(0, 1, 1, 0)],
    "C": [(0, 0, 1, 0), (0, 1, 0, 0)],
}
PIECES = {"A": 2, "B": 2, "C": 4}
OPS_BYTES_NET = {"A": (35, 352), "B": (35, 352), "C": (48, 464)}
OPS_REGION = {"A": 14, "B": 14, "C": 21}
BYTES_REGION = {"A": 202, "B": 202, "C": 396}
OPS_CELLS = {"A": 36, "B": 36, "C": 43}
TABLE_SIZE = {"A": 2, "B": 2, "C": 4}
# (Σk, ΣC, bytes_CELLS) by ν-class, per family — FOUR classes per
# E-021-1 (run-1 wrongly used three; ν=−1 is the z₁=z₃ dupe class)
CELLS_BY_NU = {
    "A": {"pos": (5, 5, 791), "zero": (4, 4, 661),
          "neg1": (4, 4, 661), "neg": (5, 4, 727)},
    "B": {"pos": (5, 5, 791), "zero": (4, 4, 661),
          "neg1": (4, 4, 661), "neg": (5, 4, 727)},
    "C": {"pos": (13, 11, 1771), "zero": (10, 8, 1381),
          "neg1": (10, 8, 1381), "neg": (13, 8, 1579)},
}
RATIOS = {"A": (F(35, 14), F(352, 202)),
          "B": (F(35, 14), F(352, 202)),
          "C": (F(48, 21), F(464, 396))}

GRID_B = [F(1, 4), F(3, 4), F(5, 4), F(7, 4),
          F(-1, 4), F(-3, 4), F(-5, 4), F(-7, 4)]

N_CHECKS = [0]
N_FAILS = [0]


def check(name, cond):
    N_CHECKS[0] += 1
    if not cond:
        N_FAILS[0] += 1
        print(f"FAIL {name}")


def nu_class(nu):
    if nu > 0:
        return "pos"
    if nu == 0:
        return "zero"
    if nu == -1:
        return "neg1"  # E-021-1: the z1=z3 dupe class
    return "neg"


def region_json(rep):
    reg = rep["region"]
    return json.dumps({
        "pieces": reg["pieces"],
        "terms": [[str(c) for c in t[0]] + [str(t[1])]
                 for t in reg["terms"]],
        "walls": [[str(c) for c in w] for w in reg["walls"]],
        "table": {str(k): v for k, v in reg["table"].items()},
        "ops": reg["ops"], "bytes": reg["bytes"]}, sort_keys=True)


def sweep(fam, builder, grid):
    rows = []
    objs = set()
    t0 = time.time()
    for n, (w, d, nu) in enumerate(grid):
        net = builder(w, d, nu)
        rep = R.build3(net)
        reg, cel = rep["region"], rep["cells_rep"]
        tag = f"{fam} ({w},{d},{nu})"
        check(f"{tag} M", rep["M"] == M_formula(w, d, nu))
        check(f"{tag} P-A pieces", reg["pieces"] == PIECES[fam])
        check(f"{tag} P-A walls", reg["walls"] == WALLS[fam])
        check(f"{tag} P-A table size", len(reg["table"]) == TABLE_SIZE[fam])
        fails_g = 0
        for vals in (R.grid_vals(F(-2), F(2), 4), GRID_B,
                     R.grid_vals(F(-rep["M"]), rep["M"], 8)):
            fails_g += len(R.grid_check(net, rep, vals))
        check(f"{tag} P-A grids (125+512+729 pts)", fails_g == 0)
        check(f"{tag} P-B opsR", reg["ops"] == OPS_REGION[fam])
        check(f"{tag} P-B bytesR", reg["bytes"] == BYTES_REGION[fam])
        check(f"{tag} P-C ops win", reg["ops"] < rep["ops_net"])
        oN, bN = OPS_BYTES_NET[fam]
        check(f"{tag} P-D opsN", rep["ops_net"] == oN)
        check(f"{tag} P-D bytesN", rep["bytes_net"] == bN)
        sk, sc, bC = CELLS_BY_NU[fam][nu_class(nu)]
        check(f"{tag} P-D sum_k", cel["sum_k"] == sk)
        check(f"{tag} P-D sum_c", cel["sum_c"] == sc)
        check(f"{tag} P-D bytesC", cel["bytes"] == bC)
        check(f"{tag} P-D bytes order",
              reg["bytes"] < rep["bytes_net"] < cel["bytes"])
        check(f"{tag} P-E opsC", cel["ops"] == OPS_CELLS[fam])
        check(f"{tag} P-E ordering",
              reg["ops"] < cel["ops"] and
              (cel["ops"] >= rep["ops_net"] if fam in "AB"
               else cel["ops"] < rep["ops_net"]))
        ro, rb = RATIOS[fam]
        check(f"{tag} P-F ops ratio",
              F(rep["ops_net"], reg["ops"]) == ro)
        check(f"{tag} P-F bytes ratio",
              F(rep["bytes_net"], reg["bytes"]) == rb)
        rem = R.wall_removal_collision(rep, rep["cells_pc"])
        for wall, loaded in rem.items():
            check(f"{tag} P-G wall load-bearing", loaded)
        objs.add(region_json(rep))
        rows.append({
            "w": str(w), "d": str(d), "nu": str(nu),
            "M": str(rep["M"]), "pieces": reg["pieces"],
            "W": len(reg["walls"]),
            "opsR": reg["ops"], "bytesR": reg["bytes"],
            "opsC": cel["ops"], "bytesC": cel["bytes"],
            "opsN": rep["ops_net"], "bytesN": rep["bytes_net"],
            "sum_k": cel["sum_k"], "sum_c": cel["sum_c"],
            "dim3d": rep["dim3d_calls"], "grid_fails": fails_g,
        })
        if (n + 1) % 50 == 0:
            print(f"   ... {fam} {n + 1}/{len(grid)}  "
                  f"({time.time() - t0:.0f}s)", flush=True)
    check(f"{fam} P-B canonicalization (distinct objects == 1)",
          len(objs) == 1)
    return rows, objs, time.time() - t0


def main():
    t0 = time.time()
    grid_ab = [(w, d, nu) for w in WS for d in DS for nu in NUS]
    grid_c = [(F(1), d, nu) for d in DS for nu in NUS]
    print(f"universe: A {len(grid_ab)}  B {len(grid_ab)}  "
          f"C {len(grid_c)}  total {2 * len(grid_ab) + len(grid_c)}")

    results = {}
    for fam, builder, grid in (("A", R.net_wnu3, grid_ab),
                               ("B", R.net_n3, grid_ab),
                               ("C", R.net_n3c, grid_c)):
        print(f"--- Part {fam}: {len(grid)}-net sweep ---",
              flush=True)
        rows, objs, dt = sweep(fam, builder, grid)
        results[f"part{fam}"] = {
            "n": len(grid), "seconds": round(dt, 1),
            "distinct_region_objects": sorted(objs),
            "rows": rows,
        }
        print(f"Part {fam} done: {len(rows)} nets, "
              f"{len(objs)} distinct REGION object(s), {dt:.0f}s",
              flush=True)

    n = (2 * len(grid_ab) + len(grid_c))
    wall_s = time.time() - t0
    print()
    print(f"checks: {N_CHECKS[0]}   fails: {N_FAILS[0]}")
    print(f"nets: {n}   wall: {wall_s:.1f}s "
          f"({wall_s / n:.2f}s/net incl. gates)")
    med = sorted(r["dim3d"] for f in results.values()
                 for r in f["rows"])[n // 2]
    mx = max(r["dim3d"] for f in results.values() for r in f["rows"])
    print(f"dim3d calls per net: median {med}, max {mx}")
    for fam in "ABC":
        print(f"Part {fam}: {results[f'part{fam}']['n']} nets -> "
              f"{len(results[f'part{fam}']['distinct_region_objects'])}"
              f" canonical REGION object(s)")
    verdict = "ALL_PASS" if N_FAILS[0] == 0 else "FAIL"
    print(f"RUN: {verdict}")

    out = {"n_nets": n, "n_checks": N_CHECKS[0],
           "n_fails": N_FAILS[0], "wall_seconds": round(wall_s, 1),
           "dim3d_median": med, "dim3d_max": mx,
           "verdict": verdict, "parts": results}
    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", "results.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote results/results.json")


if __name__ == "__main__":
    main()
