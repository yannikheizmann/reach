#!/usr/bin/env python3
"""H057 diag4: lambda structure + multi_pairs count for a1's
16-copy wall (29,-88,-205) at k=4 s=+1, and one timed refine."""

import sys
import time
sys.argv = ["diag4"]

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

for w in [(29, -88, -205), (353, 147, -109), (354, 314, -7)]:
    occs = wall_table[w]
    lams = sorted({lam for (_, _, lam, _) in occs})
    print("wall %s: %d copies, lambdas: %s"
          % (str(w), len(occs), [str(l)[:20] for l in lams]),
          flush=True)
    kps = sorted({(f[3], lam == lams[0])
                  for (_, _, lam, f) in occs})
    print("  (keep_pos, lam==lam0) combos: %s" % kps, flush=True)

# k=4 s=+1 on wall (29,-88,-205): count multi_pairs
w = (29, -88, -205)
occs = wall_table[w]
delta = PR.LADDER[4]
new_forms_map = {}
for (ci, fi, lam, (a, b, c, kp)) in occs:
    if ci not in new_forms_map:
        new_forms_map[ci] = list(cells[ci]["forms"])
    new_forms_map[ci][fi] = (a, b, c + lam * delta, kp)
M = sorted(new_forms_map)
new_polys = {}
for m in M:
    p = PR.poly_of(new_forms_map[m])
    new_polys[m] = p if p is not None else []
print("k=4 s=+1: new poly areas: %s"
      % {m: str(PR.area2(new_polys[m])) for m in M}, flush=True)
t = time.time()
pairs = []
for ai in range(len(M)):
    for bi in range(ai + 1, len(M)):
        mi, mj = M[ai], M[bi]
        Qi, Qj = new_polys[mi], new_polys[mj]
        if not Qi or not Qj:
            continue
        if not PR.bbox_overlap(PR.bbox_of(Qi), PR.bbox_of(Qj)):
            continue
        O = PR.clip_all(Qi, new_forms_map[mj])
        if O and PR.area2(O) > 0:
            pairs.append((mi, mj, PR.area2(O)))
print("multi_pairs: %d in %.2fs; areas: %s"
      % (len(pairs), time.time() - t,
         [str(a)[:10] for (_, _, a) in pairs[:10]]), flush=True)
print("DIAG4 DONE", flush=True)
