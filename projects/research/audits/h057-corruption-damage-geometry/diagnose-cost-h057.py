#!/usr/bin/env python3
"""H057-P1 cost diagnostic (post first full-fire stall, 2026-11-24).
Times net_data / region phases per net to localize the bottleneck.
Not part of the frozen battery; evidence for the §15 cost clause."""

import sys
import time
sys.argv = ["diag"]

import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


PR = _load("h057p1", os.path.join(HERE, "h057p1_probe.py"))

T0 = time.time()
universe, ok = PR.load_universe()
print("universe loaded ok=%s in %.1fs" % (ok, time.time() - T0),
      flush=True)
tags = sorted(universe)
print("nets: %s" % tags, flush=True)

for tag in tags:
    t = time.time()
    cells, terms, polys = PR.net_data(universe[tag].layers)
    t_cells = time.time() - t
    print("%s: %d cells, %d forms total, net_data %.2fs"
          % (tag, len(cells),
             sum(len(c["forms"]) for c in cells), t_cells),
          flush=True)

# per-phase drilldown on the first net and pencil2
for tag in (tags[0], "pencil2"):
    net = universe[tag]
    layers = net.layers
    t = time.time()
    cells = PR.net_cells(layers, PR.BOX)
    terms = PR.cell_terms(layers, cells)
    polys = []
    for c in cells:
        p = PR.poly_of(c["forms"])
        polys.append(p if p is not None else [])
    print("%s drilldown: cells %d in %.2fs"
          % (tag, len(cells), time.time() - t), flush=True)
    # wall table construction
    t = time.time()
    wall_table = {}
    for ci, c in enumerate(cells):
        for fi, f in enumerate(c["forms"]):
            w = PR.canon_wall(f[0], f[1], f[2])
            if w is not None:
                lam = (f[0] / w[0]) if w[0] != 0 else (f[1] / w[1])
                wall_table.setdefault(w, []).append((ci, fi, lam, f))
    print("  wall table: %d walls in %.2fs; sizes %s"
          % (len(wall_table), time.time() - t,
             {str(w): len(v) for w, v in wall_table.items()}),
          flush=True)
    # time the first few R5 walls only
    for wi, w in enumerate(sorted(wall_table)):
        if wi >= 4:
            break
        occs = wall_table[w]
        a0, b0, c0 = occs[0][3][0], occs[0][3][1], occs[0][3][2]
        kink, _ = PR.wall_is_kink(a0, b0, c0, polys, terms)
        for k in PR.KS:
            for sgn in PR.SIGNS:
                t = time.time()
                r = PR.r5_instance(cells, terms, polys, occs, w,
                                   k, sgn, kink, PR.F(0))
                print("    R5 %s k=%d s=%d: %.2fs consistent=%s "
                      "hole=%s amb=%s val=%s"
                      % (str(w), k, sgn, time.time() - t,
                         r["consistent"], str(r["hole"])[:12],
                         str(r["amb"])[:12], str(r["val"])[:12]),
                      flush=True)
    # time a few dense instances
    dcls, _, _ = PR.dense_classify(layers, cells)
    t_all = time.time()
    n_done = 0
    for (kind, li, i, j) in PR.dense_constants(layers):
        for k in PR.KS:
            for sgn in PR.SIGNS:
                t = time.time()
                layers2 = PR.corrupt_layers(layers, kind, li, i, j,
                                            k, sgn)
                area, sup, db = PR.dense_damage(
                    layers, layers2, cells, polys, terms)
                n_done += 1
                if n_done <= 6 or (time.time() - t) > 2.0:
                    print("    dense %s%d%d%s k=%d s=%d: %.2fs "
                          "area=%s" % (kind, li, i, str(j), k, sgn,
                                       time.time() - t,
                                       str(area)[:12]), flush=True)
        if n_done > 40:
            break
    print("  dense drilldown: %d instances in %.2fs"
          % (n_done, time.time() - t_all), flush=True)
print("DIAG DONE %.1fs" % (time.time() - T0), flush=True)
