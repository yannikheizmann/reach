#!/usr/bin/env python3
"""H057 diag3: phase-by-phase timing of ONE r5_instance call on
tr-bump-a1-s0's first 16-copy wall."""

import sys
import time
sys.argv = ["diag3"]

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
universe, _ = PR.load_universe()
net = universe["tr-bump-a1-s0"]
layers = net.layers
cells = PR.net_cells(layers, PR.BOX)
terms = PR.cell_terms(layers, cells)
polys = []
for c in cells:
    p = PR.poly_of(c["forms"])
    polys.append(p if p is not None else [])

wall_table = {}
for ci, c in enumerate(cells):
    for fi, f in enumerate(c["forms"]):
        w = PR.canon_wall(f[0], f[1], f[2])
        if w is not None:
            lam = (f[0] / w[0]) if w[0] != 0 else (f[1] / w[1])
            wall_table.setdefault(w, []).append((ci, fi, lam, f))
w = (29, -88, -205)
occs = wall_table[w]
print("wall %s: %d copies" % (str(w), len(occs)), flush=True)

for (k, sgn) in [(-8, 1), (4, 1)]:
    delta = sgn * PR.LADDER[k]
    t = time.time()
    new_forms_map = {}
    for (ci, fi, lam, (a, b, c, kp)) in occs:
        if ci not in new_forms_map:
            new_forms_map[ci] = list(cells[ci]["forms"])
        new_forms_map[ci][fi] = (a, b, c + lam * delta, kp)
    M = sorted(new_forms_map)
    print("k=%d s=%d: forms built %.2fs, M=%s"
          % (k, sgn, time.time() - t, M), flush=True)
    t = time.time()
    new_polys = {}
    for m in M:
        p = PR.poly_of(new_forms_map[m])
        new_polys[m] = p if p is not None else []
    print("  poly_of x%d: %.2fs; empty: %d"
          % (len(M), time.time() - t,
             sum(1 for m in M if not new_polys[m])), flush=True)
    t = time.time()
    tot = PR.F(0)
    for ci in range(len(polys)):
        tot += PR.area2(new_polys[ci] if ci in M else polys[ci])
    consistent = (tot == PR.BOX_AREA2)
    print("  area sum check: %.2fs consistent=%s"
          % (time.time() - t, consistent), flush=True)
    if consistent:
        t = time.time()
        n_checked = 0
        for m in M:
            for l in range(len(polys)):
                if l == m:
                    continue
                pl = new_polys[l] if l in M else polys[l]
                pm = new_polys[m]
                if not pm or not pl:
                    continue
                if not PR.bbox_overlap(PR.bbox_of(pm),
                                       PR.bbox_of(pl)):
                    continue
                O = PR.clip_all(pm, new_forms_map[l] if l in M
                                else cells[l]["forms"])
                n_checked += 1
                if O and PR.area2(O) > 0:
                    print("    overlap at m=%d l=%d" % (m, l),
                          flush=True)
                    consistent = False
                    break
            if not consistent:
                break
        print("  pairwise consistency: %.2fs (%d chains)"
              % (time.time() - t, n_checked), flush=True)
    if consistent:
        t = time.time()
        val = PR.F(0)
        for m in M:
            if not new_polys[m]:
                continue
            oldcopies = [f for (ci, fi, lam, f) in occs if ci == m]
            pieces, _rem = PR.minus_forms(new_polys[m], oldcopies)
            for piece in pieces:
                covered = PR.F(0)
                for o in range(len(polys)):
                    if o == m or not piece:
                        continue
                    if not PR.bbox_overlap(PR.bbox_of(piece),
                                           PR.bbox_of(polys[o])):
                        continue
                    part = PR.clip_all(piece, cells[o]["forms"])
                    if part:
                        covered += PR.area2(part)
                assert covered == PR.area2(piece)
        print("  consistent spill refinement: %.2fs"
              % (time.time() - t), flush=True)
    else:
        t = time.time()
        g = PR.general_columns(cells, terms, polys, M, new_polys,
                               new_forms_map)
        print("  general_columns: %.2fs -> hole=%s val=%s"
              % (time.time() - t, str(g["hole"])[:12],
                 str(g["val"])[:12]), flush=True)
print("DIAG3 DONE", flush=True)
