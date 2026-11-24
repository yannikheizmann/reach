#!/usr/bin/env python3
"""E-028-b2 layer: complete the certificate record — extract + directly
verify separating measures for the 16 census stage=full solve-
inconsistent randoms that lack stored certificates (rand02's is in
certificates.json from E-028-b; the 8 X2 proofs are in
e028c-classification.json).  Identical pre-registered procedure as
E-028-b C1–C3 (dual system [Mᵀ; yᵀ] λ = [0; 1], direct-evaluation
verification).  Output: certificates-census.json.
"""

import importlib.util
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(HERE, "run_fc1.py"))
reps = fc1.reps

KS = [7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29]
out = {}
for k in KS:
    net, _ = fc1.random_net(k)
    name = "rand%02d" % k
    rep = reps.build(net)
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    atoms = fc1.build_atoms(forms_all)
    pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ys = [reps.net_eval(net, p) for p in pts]
    M = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    D, rhs = [], []
    for c in range(len(atoms)):
        D.append([M[i][c] for i in range(len(pts))])
        rhs.append(F(0))
    D.append(list(ys))
    rhs.append(F(1))
    lam, piv = fc1.rref_solve(D, rhs)
    if lam is None:
        print("%s: dual INCONSISTENT — CONTRADICTION (forward solve "
              "was inconsistent!); halted" % name)
        out[name] = {"error": "dual-inconsistent"}
        break
    ydot = sum(li * yy for li, yy in zip(lam, ys))
    ok0 = all(sum(li * M[i][c] for i, li in enumerate(lam) if li != 0) == 0
              for c in range(len(atoms)))
    assert ok0 and ydot == 1, (name, "verification FAILED")
    nz = [(str(pts[i][0]), str(pts[i][1]), str(lam[i]))
          for i in range(len(lam)) if lam[i] != 0]
    out[name] = {"n_pts": len(pts), "n_atoms": len(atoms),
                 "weights": nz, "ydot": str(ydot)}
    print("%s: PROVEN, certificate verified (%d weights, %d atoms)"
          % (name, len(nz), len(atoms)))

with open(os.path.join(HERE, "certificates-census.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print("wrote certificates-census.json (%d certificates)" % len(out))
