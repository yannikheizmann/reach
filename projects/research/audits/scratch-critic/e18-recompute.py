#!/usr/bin/env python3
"""INDEPENDENT recompute for the exp-018 audit (chunk B18 re-run).

Shares NOTHING with reps.py/tropics.py except rp.forward and the net
constructors: pieces and walls are recovered from a GRID of exact net
evaluations only.

Method per net:
  - grid G = [−4,4]^2 step 1/2 (17x17 points).
  - for each grid CELL (16x16 squares): interpolate the affine form
    g through f at 3 corners; check the 4th corner matches exactly
    (else the cell straddles a kink: report — none expected).
  - pieces = 4-connected components of grid cells with EQUAL form;
    walls = {g_A − g_B = 0} (canonicalized) over adjacent cell pairs
    with different forms.
  - P, W -> registered ops/bytes formulas -> compare vs the
    registered §4.4 tables AND vs results/results.json.

Exit 0 + INDEPENDENT_RECOMPUTE_PASS iff every comparison holds.
"""

import os
import sys
from fractions import Fraction
from itertools import product

F = Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "experiments",
                                "pilot-001-exact-region-representation"))
import run_pilot as rp

import importlib.util


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e13 = _load("run_exp013", os.path.join(ROOT, "experiments",
             "exp-013-nu-family-phase-diagram", "run_exp013.py"))
e16 = _load("run_exp016", os.path.join(ROOT, "experiments",
             "exp-016-fourth-mechanism-probe", "run_exp016.py"))

import json
res = json.load(open(os.path.join(ROOT, "experiments",
                                  "exp-018-exact-rep-efficiency",
                                  "results", "results.json")))

LO, HI, ST = F(-4), F(4), F(1, 2)
N = int((HI - LO) / ST)          # 16 cells per axis
fails = []
checks = [0]


def check(cond, msg):
    checks[0] += 1
    if not cond:
        fails.append(msg)
        print(f"  FAIL  {msg}")


def canon(a1, a2, c):
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def analyze(net):
    """(pieces_forms, walls, P, W) from grid evaluations only."""
    pts = {}
    for i, j in product(range(N + 1), repeat=2):
        pts[(i, j)] = rp.forward(net, (LO + i * ST, LO + j * ST))[0][0]
    cellform = {}
    for i, j in product(range(N), repeat=2):
        x0 = pts[(i, j)]
        x1 = pts[(i + 1, j)]
        x2 = pts[(i, j + 1)]
        # affine through (i,j),(i+1,j),(i,j+1): f = a*x + b*y + c
        a = (x1 - x0) / ST
        b = (x2 - x0) / ST
        c = x0 - a * (LO + i * ST) - b * (LO + j * ST)
        # 4th corner must agree exactly
        x3 = pts[(i + 1, j + 1)]
        want = a * (LO + (i + 1) * ST) + b * (LO + (j + 1) * ST) + c
        if x3 != want:
            return None          # straddles a kink: unexpected here
        cellform[(i, j)] = (a, b, c)
    # 4-connected components by equal form
    seen = set()
    comps = []
    for start in cellform:
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        comp = []
        while stack:
            (i, j) = stack.pop()
            comp.append((i, j))
            for nb in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if nb in cellform and nb not in seen \
                        and cellform[nb] == cellform[(i, j)]:
                    seen.add(nb)
                    stack.append(nb)
        comps.append(set(comp))
    forms = sorted({cellform[next(iter(c))] for c in comps})
    walls = set()
    for (i, j) in cellform:
        for nb in ((i + 1, j), (i, j + 1)):
            if nb not in cellform:
                continue
            fa, fb = cellform[(i, j)], cellform[nb]
            if fa != fb:
                walls.add(canon(fa[0] - fb[0], fa[1] - fb[1],
                                fa[2] - fb[2]))
    return forms, sorted(walls), len(forms), len(walls)


def expect(tag, P, W, is_six, exp):
    ops_r = 5 * W + 5
    bytes_r = 16 * 3 * (P + W) + 2 ** W + 8
    rec = res["six"][tag] if is_six else res["family"][tag]
    check(P == exp["P"], f"{tag}: indep pieces {P} vs reg {exp['P']}")
    check(W == exp["W"], f"{tag}: indep walls {W} vs reg {exp['W']}")
    check(rec["bytes_region"] == bytes_r,
          f"{tag}: bytes_region {rec['bytes_region']} vs indep {bytes_r}")
    check(rec["ops_region"] == ops_r,
          f"{tag}: ops_region {rec['ops_region']} vs indep {ops_r}")
    return bytes_r < rec["bytes_net"]


def main():
    print("B18 independent recompute (grid-only pieces/walls)")
    pB_wins = 0
    # the six
    for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        out = analyze(e16.NETS[name])
        check(out is not None, f"{name}: grid straddle (unexpected)")
        forms, walls, P, W = out
        expP = 1 if name == "D5" else 4
        check(P == expP, f"{name}: indep pieces {P} vs {expP}")
        win = expect(name, P, W, True,
                     {"P": expP, "W": 0 if name == "D5" else 2})
        pB_wins += win
        print(f"[{name}] indep P={P} W={W} forms={forms}")
    # the family
    fam_wins = 0
    for p in [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]:
        tag = f"fam(w={p[0]},d={p[1]},nu={p[2]})"
        out = analyze(e13.net_wnu(*p))
        check(out is not None, f"{tag}: grid straddle (unexpected)")
        forms, walls, P, W = out
        check(P == 2, f"{tag}: indep pieces {P} vs 2")
        check(W == 1, f"{tag}: indep walls {W} vs 1")
        check(forms == sorted([(F(0), F(0), F(0)), (F(0), F(1), F(0))]),
              f"{tag}: indep forms {forms}")
        fam_wins += expect(tag, P, W, False, {"P": 2, "W": 1})
    pB_wins += fam_wins
    print(f"family: {fam_wins}/408 storage wins (indep formulas)")
    check(pB_wins == 410, f"P-B wins {pB_wins} vs 410")
    print("-" * 50)
    print(f"checks: {checks[0]}  fails: {len(fails)}")
    if fails:
        print("INDEPENDENT_RECOMPUTE_FAIL")
        sys.exit(1)
    print("INDEPENDENT_RECOMPUTE_PASS")


if __name__ == "__main__":
    main()
