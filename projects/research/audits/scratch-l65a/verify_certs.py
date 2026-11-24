#!/usr/bin/env python3
"""λ65 chunk A — independent direct-evaluation verification of ALL 25
stored K<=2 non-representability certificates (remit items (a) and (c)).

Method (from first principles, per remit):
  For each stored certificate (explicit rational sample points p_i and
  rational weights lambda_i):
    1. REGENERATE the net from the frozen LCG (fc1.random_net(k)) — stored
       net parameters are not trusted.
    2. Rebuild the FULL K<=2 atom family from the frozen machinery
       (library_forms -> dedup_forms -> build_atoms).
    3. Check (1) every atom A:  sum_i lambda_i * A(p_i) == 0  (exact).
    4. Check (2) sum_i lambda_i * f(p_i) == 1, f = net forward pass.
  Both checks use ONLY the stored (p_i, lambda_i) and the regenerated
  net/atoms. If they hold, the restriction argument makes non-representability
  a global theorem on any domain containing the p_i.

Also verifies the rand02 K3wall+K<=2 certificate (T-28.5) by rebuilding the
wall-form triple atoms deterministically from the regenerated net.

Output: per-net PASS/FAIL + metadata cross-checks (n_atoms vs stored).
"""

import importlib.util
import json
import os
import sys
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP28 = os.path.join(os.path.dirname(os.path.dirname(HERE)),
                     "experiments", "exp-028-hinge-expansions")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps

certs = {}   # name -> (k, cert_dict)
d = json.load(open(os.path.join(EXP28, "certificates.json")))
certs["rand02"] = (2, d["k2_full"])
K3 = d["k3_wall"]
d = json.load(open(os.path.join(EXP28, "certificates-census.json")))
for name, c in d.items():
    certs[name] = (int(name.replace("rand", "")), c)
d = json.load(open(os.path.join(EXP28, "e028c-classification.json")))
for name, r in d["targets"].items():
    if r.get("verdict") == "PROVEN" and r.get("certificate", {}).get("weights"):
        certs[name] = (int(name.replace("rand", "")), r["certificate"])

print("loaded %d K<=2 certificates: %s" % (len(certs), sorted(certs)))


def verify(k, cert, name):
    net, pars = fc1.random_net(k)                     # regenerate, LCG
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    atoms = fc1.build_atoms(forms_all)
    pts_lam = [(F(w[0]), F(w[1]), F(w[2])) for w in cert["weights"]]
    if len(pts_lam) == 0:
        return "FAIL", "empty certificate"
    bad_atoms = 0
    worst = None
    for a in atoms:
        s = F(0)
        for x1, x2, lam in pts_lam:
            if lam != 0:
                s += lam * fc1.atom_value(a, (x1, x2))
        if s != 0:
            bad_atoms += 1
            if worst is None:
                worst = (fc1.atom_sig(a), str(s))
    ydot = F(0)
    for x1, x2, lam in pts_lam:
        if lam != 0:
            ydot += lam * reps.net_eval(net, (x1, x2))
    natom_mismatch = len(atoms) != cert.get("n_atoms", len(atoms))
    ok = (bad_atoms == 0) and (ydot == 1)
    tag = "PASS" if ok else "FAIL"
    print("%-8s k=%2d atoms=%3d(stored %s%s) wts=%2d annih_fail=%d "
          "f-integral=%s%s%s"
          % (name, k, len(atoms), cert.get("n_atoms"),
             " MISMATCH" if natom_mismatch else "", len(pts_lam),
             bad_atoms, ydot, " worst=%s" % worst if worst else "",
             " | params=%s" % pars if ok else ""))
    return tag, (bad_atoms, ydot, natom_mismatch)


nfail = 0
for name in sorted(certs):
    k, c = certs[name]
    tag, info = verify(k, c, name)
    if tag == "FAIL":
        nfail += 1

# ---- bonus: rand02 K3wall+K<=2 (T-28.5) --------------------------------
print("\n-- rand02 K3wall+K<=2 certificate (T-28.5) --")
net, _ = fc1.random_net(2)
rep = reps.build(net)
walls = [tuple(w) for w in rep["region"]["walls"]]
forms_all = fc1.dedup_forms(fc1.library_forms(net))
kept = [dd for dd in forms_all if dd["cl"] in set(walls)]
atoms3 = fc1.build_atoms(forms_all)
wforms = sorted(kept, key=lambda dd: dd["cl"])
for i, j, kk in combinations(range(len(wforms)), 3):
    di, dj, dk = wforms[i], wforms[j], wforms[kk]
    for s1, s2, s3 in product((1, -1), repeat=3):
        atoms3.append({"kind": "t", "form1": di["form"], "s1": s1,
                       "form2": dj["form"], "s2": s2,
                       "form3": dk["form"], "s3": s3})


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


pts_lam = [(F(w[0]), F(w[1]), F(w[2])) for w in K3["weights"]]
bad = 0
for a in atoms3:
    s = sum(lam * atom_value3(a, (x1, x2)) for x1, x2, lam in pts_lam
            if lam != 0)
    if s != 0:
        bad += 1
ydot = sum(lam * reps.net_eval(net, (x1, x2)) for x1, x2, lam in pts_lam
           if lam != 0)
print("k3_wall: atoms=%d (stored %s) wts=%d annih_fail=%d f-integral=%s -> %s"
      % (len(atoms3), K3["n_atoms"], len(pts_lam), bad, ydot,
         "PASS" if (bad == 0 and ydot == 1) else "FAIL"))
if bad or ydot != 1:
    nfail += 1

print("\nTOTAL K<=2 certificate failures: %d / %d" % (nfail, len(certs)))
sys.exit(1 if nfail else 0)
