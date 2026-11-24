#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""diagnose-x-h45.py — SCRATCH first-hand diagnosis of the
X-H45 TWINS divergence (5/91 pairs, groups 7/8/10). Never
staged. Questions answered per diverging pair:
  (1) which payload component diverges (walls/table/terms/pieces);
  (2) is the wall divergence a DERIVATION-SCALE artifact (the
      primitive forms match, raw scales differ) — and does
      primitive-canonicalization make the pair byte-identical;
  (3) are the two nets actually f-equal on the pinned box
      (independent exact grid evaluation)?"""

import importlib.util
import json
import os
import sys
from fractions import Fraction as F

sys.argv = [sys.argv[0]]
ROOT = "/Users/yannikheizmann/github/research"
spec = importlib.util.spec_from_file_location(
    "pm45", os.path.join(
        ROOT, "audits", "h045-function-description-floors",
        "executor.py"))
ex = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(ex)
except SystemExit:
    pass
rp = ex.rp
R = ex.R

DIVERGING = [
    (7, ["frozen-sub", 380], ["frozen-sub", 532]),
    (7, ["frozen-sub", 380], ["frozen-sub", 859]),
    (8, ["frozen-sub", 1223], ["fresh", 6]),
    (8, ["frozen-sub", 1223], ["fresh", 1096]),
    (10, ["frozen-sub", 223], ["frozen-sub", 1705]),
]


def canon_line(a1, a2, c):
    a1, a2, c = F(a1), F(a2), F(c)
    g = a1 if a1 != 0 else (a2 if a2 != 0 else None)
    if g is None:
        return None
    return (a1 / g, a2 / g, c / g)


def f_eval(net, w):
    x, y = w
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    w3row, b3 = net.layers[2]
    h1 = [max(F(0), F(W1[k][0]) * x + F(W1[k][1]) * y + F(b1[k]))
          for k in range(net.sizes[1])]
    h2 = [max(F(0), sum(F(W2[j][k]) * h1[k]
                       for k in range(net.sizes[1])) + F(b2[j]))
          for j in range(net.sizes[2])]
    return sum(F(w3row[0][j]) * h2[j]
               for j in range(net.sizes[2])) + F(b3[0])


def payload_parts(net):
    rep = R.build(net)
    region = rep["region"]
    payload, n_real, n_tt = ex.classify_and_floor(region)
    # payload = [real_walls, table_payload, term_table, [n_pieces]]
    walls = [tuple(F(x) for x in w) for w in payload[0]]
    table = payload[1]
    terms = [ex.norm_exact(t) for t in payload[2]]
    pieces = payload[3]
    prim = [canon_line(*w) for w in walls]
    return {"walls": walls, "prim": prim, "table": table,
            "terms": terms, "pieces": pieces,
            "n_real": n_real, "n_tt": n_tt}


def lstr(w):
    return tuple(str(v) for v in w)


for gi, a, b in DIVERGING:
    na = ex.NET_N(ex.witness_seed(a[0]), a[1])
    nb = ex.NET_N(ex.witness_seed(b[0]), b[1])
    pa, pb = payload_parts(na), payload_parts(nb)
    print(f"=== group {gi}: {a} vs {b} ===")
    print(" sizes:", list(na.sizes), list(nb.sizes))
    print(" walls equal (raw):", pa["walls"] == pb["walls"])
    print(" walls equal (prim):", pa["prim"] == pb["prim"])
    if pa["walls"] != pb["walls"]:
        sa, sb = set(pa["walls"]), set(pb["walls"])
        print("  only-A walls:", [lstr(w) for w in sorted(sa - sb)])
        print("  only-B walls:", [lstr(w) for w in sorted(sb - sa)])
        for w in sorted(sa - sb):
            print("   A wall", lstr(w), "prim:", lstr(canon_line(*w)))
        for w in sorted(sb - sa):
            print("   B wall", lstr(w), "prim:", lstr(canon_line(*w)))
    print(" table equal:", pa["table"] == pb["table"],
          " terms equal:", pa["terms"] == pb["terms"],
          " pieces equal:", pa["pieces"] == pb["pieces"])
    if pa["terms"] != pb["terms"]:
        print("  A terms:", pa["terms"])
        print("  B terms:", pb["terms"])
    if pa["prim"] == pb["prim"] and pa["terms"] == pb["terms"]:
        print(" -> PRIMITIVE-CANONICAL MATCH: scale-only artifact")
    # independent f-equality on a 9x9 exact grid
    grid = [F(i, 2) for i in range(-4, 5)]
    n_diff = 0
    for x in grid:
        for y in grid:
            if f_eval(na, (x, y)) != f_eval(nb, (x, y)):
                n_diff += 1
    print(" f-equality grid: differing points:", n_diff, "/ 81")
print("DONE")
