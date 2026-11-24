#!/usr/bin/env python3
"""exp-028 diagnostic layer (post-smoke, pre-full-run): characterize
the rand02 P-FC-1 candidate refutation.  NOT a new probe — an
artifact-hunt on the smoke failure, preserved verbatim.

Checks:
  D1  machinery sanity: route_eval == net_eval for rand02 on BOTH
      grids (1/2 and 1/4) — rules out a reps.build artifact.
  D2  reproduction: full-library K<=2 solve inconsistent on the
      registered 1/2 grid (as in the smoke run).
  D3  independent point set: same solve on (−3,3,1/3) — rules out a
      grid-specific fluke.
  D4  K=3 rescue test: add wall-line TRIPLE products (8 sign
      variants each) to the full K<=2 library; solve on the 1/2
      grid; if consistent, verify on the held-out 1/4 grid.
  D5  same-line pair harmlessness spot check (span with and without
      same-line pairs — predicted identical span on this net's
      library: every canonical line has exactly one representative,
      so vacuous; recorded for completeness).
"""

import importlib.util
import os
import time
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(HERE, "run_fc1.py"))
reps = fc1.reps

net, pars = fc1.random_net(2)
print("rand02 params:", pars)

t0 = time.time()
rep = reps.build(net)
walls = [tuple(w) for w in rep["region"]["walls"]]
print("walls (%d):" % len(walls))
for w in walls:
    print("   ", w)
print("M_cert =", rep["M"], " pieces =", rep["region"]["pieces"])

# D1: machinery sanity
for (lo, hi, st) in ((F(-4), F(4), F(1, 2)), (F(-4), F(4), F(1, 4))):
    fails = reps.grid_check(net, rep, lo, hi, st)
    print("D1 route==net on (%s,%s,%s): %d fails over %d pts"
          % (lo, hi, st, len(fails), len(fc1.grid_points(lo, hi, st))))

forms_all = fc1.dedup_forms(fc1.library_forms(net))
print("full library lines:", len(forms_all))
for d in forms_all:
    print("   ", d["tag"], d["form"])

wall_set = set(walls)
kept = [d for d in forms_all if d["cl"] in wall_set]


def solve_with(atoms, pts):
    ys = [reps.net_eval(net, p) for p in pts]
    M = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    x, piv = fc1.rref_solve(M, ys)
    return x, piv, ys


# D2/D3: full-library K<=2 on two point sets
for label, pts in (("1/2-grid", fc1.grid_points(F(-4), F(4), F(1, 2))),
                   ("1/3-grid(−3,3)", fc1.grid_points(F(-3), F(3), F(1, 3)))):
    t = time.time()
    atoms = fc1.build_atoms(forms_all)
    x, piv, _ = solve_with(atoms, pts)
    print("D2/D3 full K<=2 on %s: consistent=%s rank=%d (%.1fs)"
          % (label, x is not None, len(piv), time.time() - t))

# pruned wall-aligned on the independent grid too
t = time.time()
atoms_p = fc1.build_atoms(kept)
x, piv, _ = solve_with(atoms_p, fc1.grid_points(F(-3), F(3), F(1, 3)))
print("D3-pruned wall K<=2 on 1/3-grid: consistent=%s rank=%d (%.1fs)"
      % (x is not None, len(piv), time.time() - t))

# D4: K=3 wall triples + full K<=2
t = time.time()
atoms3 = list(fc1.build_atoms(forms_all))
wforms = sorted(kept, key=lambda d: d["cl"])
nt = 0
for i, j, k in combinations(range(len(wforms)), 3):
    di, dj, dk = wforms[i], wforms[j], wforms[k]
    for s1, s2, s3 in product((1, -1), repeat=3):
        atoms3.append({"kind": "t", "form1": di["form"], "s1": s1,
                       "form2": dj["form"], "s2": s2,
                       "form3": dk["form"], "s3": s3})
        nt += 1
print("D4 atoms: %d (K<=2 full) + %d wall triples = %d"
      % (len(fc1.build_atoms(forms_all)), nt, len(atoms3)))


def atom_value3(a, x):
    if a["kind"] != "t":
        return fc1.atom_value(a, x)
    v = F(1)
    for (frm, s) in ((a["form1"], a["s1"]), (a["form2"], a["s2"]),
                     (a["form3"], a["s3"])):
        (a1, a2, c) = frm
        t1 = s * (a1 * x[0] + a2 * x[1] + c)
        v *= t1 if t1 > 0 else F(0)
    return v


pts12 = fc1.grid_points(F(-4), F(4), F(1, 2))
ys = [reps.net_eval(net, p) for p in pts12]
M = [[atom_value3(a, p) for a in atoms3] for p in pts12]
x, piv = fc1.rref_solve(M, ys)
print("D4 K=3(wall)+K<=2(full) on 1/2-grid: consistent=%s rank=%d (%.1fs)"
      % (x is not None, len(piv), time.time() - t))
if x is not None:
    held = fc1.grid_points(F(-4), F(4), F(1, 4))
    bad = [p for p in held
           if sum(c * atom_value3(a, p) for c, a in zip(x, atoms3) if c != 0)
           != reps.net_eval(net, p)]
    sup = sum(1 for c in x if c != 0)
    print("D4 held-out (1/4): %d fails / %d pts; support=%d"
          % (len(bad), len(held), sup))
    if not bad:
        print("D4 K=3 RESCUES rand02.")
print("total %.1fs" % (time.time() - t0))
