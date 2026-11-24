#!/usr/bin/env python3
"""H057-P1 cost diagnostic 2 (a1/a2 R5 + dense timing)."""

import sys
import time
sys.argv = ["diag2"]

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

universe, ok = PR.load_universe()

for tag in ("tr-bump-a1-s0", "tr-bump-a2-s1"):
    net = universe[tag]
    layers = net.layers
    t = time.time()
    cells = PR.net_cells(layers, PR.BOX)
    terms = PR.cell_terms(layers, cells)
    polys = []
    for c in cells:
        p = PR.poly_of(c["forms"])
        polys.append(p if p is not None else [])
    print("%s: %d cells (%.2fs)" % (tag, len(cells), time.time() - t),
          flush=True)
    wall_table = {}
    for ci, c in enumerate(cells):
        for fi, f in enumerate(c["forms"]):
            w = PR.canon_wall(f[0], f[1], f[2])
            if w is not None:
                lam = (f[0] / w[0]) if w[0] != 0 else (f[1] / w[1])
                wall_table.setdefault(w, []).append((ci, fi, lam, f))
    print("  walls: %d; copy counts: %s"
          % (len(wall_table),
             sorted((len(v), str(k)) for k, v in wall_table.items()),
             ), flush=True)
    for w in sorted(wall_table, key=lambda x: -len(wall_table[x])):
        occs = wall_table[w]
        a0, b0, c0 = occs[0][3][0], occs[0][3][1], occs[0][3][2]
        kink, _ = PR.wall_is_kink(a0, b0, c0, polys, terms)
        wall_t = time.time()
        times = []
        for k in PR.KS:
            for sgn in PR.SIGNS:
                t = time.time()
                r = PR.r5_instance(cells, terms, polys, occs, w,
                                   k, sgn, kink, PR.F(0),
                                   len({lam for (_, _, lam, _)
                                        in occs}) == 1)
                dt = time.time() - t
                times.append((k, sgn, round(dt, 2),
                              r["consistent"]))
        print("  wall %s copies=%d kink=%s total %.2fs; per-inst %s"
              % (str(w), len(occs), kink, time.time() - wall_t,
                 times), flush=True)
    # dense timing
    t_all = time.time()
    n_done = 0
    worst = (0.0, None)
    for (kind, li, i, j) in PR.dense_constants(layers):
        for k in PR.KS:
            for sgn in PR.SIGNS:
                t = time.time()
                layers2 = PR.corrupt_layers(layers, kind, li, i, j,
                                            k, sgn)
                area, sup, db = PR.dense_damage(
                    layers, layers2, cells, polys, terms)
                dt = time.time() - t
                if dt > worst[0]:
                    worst = (dt, (kind, li, i, str(j), k, sgn))
                n_done += 1
    print("  dense: %d instances in %.2fs (worst %.2fs at %s)"
          % (n_done, time.time() - t_all, worst[0], worst[1]),
          flush=True)
print("DIAG2 DONE", flush=True)
