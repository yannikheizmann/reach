#!/usr/bin/env python3
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

net = R.net_wnu(F(1), F(-7), F(-2))
cells2, per_parent, M = R.enumerate_cells(net)
print("M =", M, " n_cells =", len(cells2))
for c in cells2:
    print(f"cell {c['idx']}: parent {c['s']} combo {c['combo']} "
          f"corners {c.get('corners', None) if False else ''}")
    print("   cons:", [(str(a), str(b)) for (a, b) in c["cons"]])
    print("   term:", c["term"])

cx = R.build_complex(net)
print("\nverts:")
for p, i in cx["vert_id"].items():
    print(f"  v{i}: {p}")
print("\nedges:")
for eid, (lo, hi) in cx["edge_ends"].items():
    print(f"  e{eid}: v{lo} -> v{hi}  pts {cx['edge_pts'][eid]}  "
          f"cells {cx['edge_cells'][eid]}")
print("\ncell_edges:")
for cid, emap in cx["cell_edges"].items():
    print(f"  cell {cid}: {emap}")
print("\nincidence sums per (cell, vertex):")
for c in cx["cells2"]:
    cid = c["idx"]
    eids = set(cx["cell_edges"][cid])
    for v in c["closure_verts"]:
        s = F(0)
        parts = []
        for eid in eids:
            lo, hi = cx["edge_ends"][eid]
            ve = -1 if v == lo else (1 if v == hi else 0)
            if ve and eid in emap and cid in cx["edge_cells"][eid]:
                ec = 1 if emap[eid][0] < emap[eid][1] else -1
                s += ve * ec
                parts.append((eid, ve, ec))
        print(f"  cell {cid} v{v} @{cx['vert_list'][v]}: sum={s} {parts}")
