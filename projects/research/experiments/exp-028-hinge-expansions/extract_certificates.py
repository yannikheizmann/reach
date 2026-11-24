#!/usr/bin/env python3
"""E-028-b layer (pre-registered BEFORE this run): explicit OBSTRUCTION
CERTIFICATES for the rand02 P-FC-1 refutation.

Mathematical object: a certificate of f ∉ span(atoms) over ℚ is a
signed rational measure μ = Σ_i λ_i δ_{p_i} (finitely many rational
points p_i, rational weights λ_i) with
    ∫ A dμ = 0  for every atom A in the family,   and
    ∫ f dμ = 1.
Existence of μ ⟺ y ∉ column-span(M) (linear algebra duality), so the
recorded RREF inconsistency implies one exists; this layer EXTRACTS
it and verifies it by DIRECT independent evaluation.

Pre-registered procedure (before execution):
  C1  Rebuild rand02's full K<=2 atom system on the registered
      289-point grid (M: 289×245, y).  Solve the dual system
      [Mᵀ; yᵀ] λ = [0; 1] exactly.  Inconsistent ⟹ contradiction
      with the recorded forward inconsistency (halt; do not fudge).
  C2  Independent verification: compute λᵀM column-by-column and
      λᵀy by DIRECT evaluation; assert λᵀM ≡ 0 and λᵀy = 1.
  C3  Record μ compactly: nonzero (p_i, λ_i) only, plus the atom
      count annihilated and the grid size.
  C4  Repeat C1–C3 for the E-028-a K=3(wall)+K<=2(full) system at
      the 382-point constraint set (the iter-3 inconsistency), with
      the same direct verification.
  C5  Honest scope: the certificates prove non-representability ON
      THE SAMPLED POINT SETS only; together with the two independent
      grids of D2/D3 this is evidence, not a global theorem.  The
      global statement (f ∉ span over the whole box) is CONJECTURE
      with machine support, recorded as such.
"""

import importlib.util
import json
import os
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

net, _ = fc1.random_net(2)
rep = reps.build(net)
walls = [tuple(w) for w in rep["region"]["walls"]]
forms_all = fc1.dedup_forms(fc1.library_forms(net))
wall_set = set(walls)
kept = [d for d in forms_all if d["cl"] in wall_set]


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


def extract_certificate(pts, atoms, ys, label):
    """Solve [Mᵀ; yᵀ] λ = [0; 1]; verify by direct evaluation."""
    M = [[atom_value3(a, p) for a in atoms] for p in pts]
    # rows of the dual system: for each atom column c: Σ_i λ_i M[i][c] = 0
    # plus: Σ_i λ_i y[i] = 1
    D = []
    rhs = []
    for c in range(len(atoms)):
        D.append([M[i][c] for i in range(len(pts))])
        rhs.append(F(0))
    D.append(list(ys))
    rhs.append(F(1))
    lam, piv = fc1.rref_solve(D, rhs)
    if lam is None:
        print("C1/C4 %s: dual system INCONSISTENT — CONTRADICTION, halt"
              % label)
        return None
    # C2/C4 independent direct verification
    col_sums = []
    for c in range(len(atoms)):
        s = F(0)
        for i, li in enumerate(lam):
            if li != 0:
                s += li * M[i][c]
        col_sums.append(s)
    ydot = sum(li * yy for li, yy in zip(lam, ys))
    ok0 = all(s == 0 for s in col_sums)
    ok1 = (ydot == 1)
    nz = [(str(pts[i][0]), str(pts[i][1]), str(lam[i]))
          for i in range(len(lam)) if lam[i] != 0]
    print("C2 %s: all-atom annihilation %s, f-integral %s, "
          "%d nonzero weights over %d pts, %d atoms annihilated"
          % (label, ok0, ydot, len(nz), len(pts), len(atoms)))
    assert ok0 and ok1, "certificate verification FAILED"
    return {"label": label, "n_pts": len(pts), "n_atoms": len(atoms),
            "weights": nz, "ydot": str(ydot)}


out = {}

# C1–C3: K<=2 full library on the registered grid
pts12 = fc1.grid_points(F(-4), F(4), F(1, 2))
ys = [reps.net_eval(net, p) for p in pts12]
atoms2 = fc1.build_atoms(forms_all)
out["k2_full"] = extract_certificate(pts12, atoms2, ys, "K<=2-full-289pts")

# C4: K=3 wall + K<=2 full at the 382-point E-028-a constraint set
atoms3 = list(atoms2)
wforms = sorted(kept, key=lambda d: d["cl"])
for i, j, k in combinations(range(len(wforms)), 3):
    di, dj, dk = wforms[i], wforms[j], wforms[k]
    for s1, s2, s3 in product((1, -1), repeat=3):
        atoms3.append({"kind": "t", "form1": di["form"], "s1": s1,
                       "form2": dj["form"], "s2": s2,
                       "form3": dk["form"], "s3": s3})
# rebuild the constraint set (deterministic replay of E-028-a R2)
cons = list(pts12)
held = fc1.grid_points(F(-4), F(4), F(1, 4))


def expand3(x, p):
    return sum(c * atom_value3(a, p) for c, a in zip(x, atoms3) if c != 0)


for it in range(12):
    ys_c = [reps.net_eval(net, p) for p in cons]
    Mc = [[atom_value3(a, p) for a in atoms3] for p in cons]
    x, piv = fc1.rref_solve(Mc, ys_c)
    if x is None:
        break
    fails = [p for p in held if expand3(x, p) != reps.net_eval(net, p)]
    if not fails:
        break
    cons = cons + fails
print("C4 replay: constraint set size %d" % len(cons))
ys_c = [reps.net_eval(net, p) for p in cons]
out["k3_wall"] = extract_certificate(cons, atoms3, ys_c,
                                     "K3wall+K<=2full-%dpts" % len(cons))

with open(os.path.join(HERE, "certificates.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print("wrote certificates.json")
