#!/usr/bin/env python3
"""E-028-a layer (pre-registered BEFORE this run): K=3 characterization
of the rand02 P-FC-1 refutation, via exact constraint generation.

Pre-registered procedure (this docstring precedes execution):
  R1  Atom set: full K<=2 library (all 11 net forms, singles + pairs,
      4 sign variants, distinct lines) PLUS wall-line triple
      products (C(7,3) triples x 8 sign variants = 280).
  R2  Constraint generation: start from the registered 289-point
      grid; exact RREF solve; if consistent, evaluate the solution
      on the held-out (−4,4,1/4) grid (1089 pts); ADD every failing
      point to the constraint set and re-solve; iterate until no
      held-out failures or a cap of 12 iterations.
  R3  Adjudication:
      (a) iterations converge and final held-out = 0 fails:
          K=3(wall) RESCUES rand02 — expansion recorded, verified
          additionally on (−4,4,1/8) (65^2 grid) for robustness.
      (b) an iterate is INCONSISTENT: K=3(wall)+K<=2(full) is
          insufficient — recorded; K=3 full-library triples and
          K=4 left OPEN (honest).
      (c) cap reached with failures remaining: UNRESOLVED at the
      cap — recorded honestly.
  R4  Predictions (registered before the run): the max-side
      classical theorem (arity n+1) suggests the additive analogue
      K = d+1 = 3 suffices; calibration: RESCUE expected (weak
      prior; this is exactly what the probe measures).
  R5  All arithmetic exact; transcripts preserved verbatim.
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
rep = reps.build(net)
walls = [tuple(w) for w in rep["region"]["walls"]]
forms_all = fc1.dedup_forms(fc1.library_forms(net))
wall_set = set(walls)
kept = [d for d in forms_all if d["cl"] in wall_set]

# R1: atom set
atoms = list(fc1.build_atoms(forms_all))
wforms = sorted(kept, key=lambda d: d["cl"])
for i, j, k in combinations(range(len(wforms)), 3):
    di, dj, dk = wforms[i], wforms[j], wforms[k]
    for s1, s2, s3 in product((1, -1), repeat=3):
        atoms.append({"kind": "t", "form1": di["form"], "s1": s1,
                      "form2": dj["form"], "s2": s2,
                      "form3": dk["form"], "s3": s3})
print("R1 atoms: %d" % len(atoms))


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


def expand(x, p):
    tot = F(0)
    for c, a in zip(x, atoms):
        if c != 0:
            tot += c * atom_value3(a, p)
    return tot


# R2: constraint generation
cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
held = fc1.grid_points(F(-4), F(4), F(1, 4))
t0 = time.time()
verdict = "UNRESOLVED-CAP"
x_final = None
for it in range(1, 13):
    ys = [reps.net_eval(net, p) for p in cons_pts]
    M = [[atom_value3(a, p) for a in atoms] for p in cons_pts]
    x, piv = fc1.rref_solve(M, ys)
    if x is None:
        print("R2 iter %d: INCONSISTENT over %d pts (rank %d) — R3(b)"
              % (it, len(cons_pts), len(piv)))
        verdict = "INCONSISTENT-K3WALL"
        break
    fails = [p for p in held if expand(x, p) != reps.net_eval(net, p)]
    print("R2 iter %d: consistent over %d pts (rank %d), held-out "
          "fails %d/%d, support %d (%.1fs)"
          % (it, len(cons_pts), len(piv), len(fails), len(held),
             sum(1 for c in x if c != 0), time.time() - t0))
    if not fails:
        verdict = "RESCUED"
        x_final = x
        break
    cons_pts = cons_pts + fails

print("R3 verdict:", verdict)
if verdict == "RESCUED":
    dense = fc1.grid_points(F(-4), F(4), F(1, 8))
    bad = [p for p in dense if expand(x_final, p) != reps.net_eval(net, p)]
    sup = [(fc1.atom_sig(a) if a["kind"] != "t"
            else "T:%d:%s|%d:%s|%d:%s" % (a["s1"], a["form1"], a["s2"],
                                          a["form2"], a["s3"], a["form3"]),
            str(c)) for c, a in zip(x_final, atoms) if c != 0]
    print("R3a dense (1/8) verification: %d fails / %d pts" % (len(bad),
                                                              len(dense)))
    print("R3a support %d:" % len(sup))
    for sig, c in sorted(sup):
        print("   ", c, "x", sig)
print("total %.1fs" % (time.time() - t0))
