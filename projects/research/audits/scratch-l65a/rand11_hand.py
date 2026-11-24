#!/usr/bin/env python3
"""λ65 chunk A item (b): dump rand11 hand-derivation data — LCG replay,
walls, full library forms, and SMALL hand-checkable certificate slices."""
import importlib.util, json, os
from fractions import Fraction as F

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

# --- LCG replay by hand (first few draws for k=11, seed 1000*11+7=11007)
x = 11007
draws = []
for _ in range(14):
    x = (1664525 * x + 1013904223) % 2**32
    draws.append(F(x % 25 - 12, 6))
print("LCG seed 11007, first 14 rval() draws:")
print("  ", [str(v) for v in draws])

net, pars = fc1.random_net(11)
print("random_net(11) params:", pars)
rep = reps.build(net)
walls = [tuple(w) for w in rep["region"]["walls"]]
print("walls (%d): %s" % (len(walls), [str(w) for w in walls]))
forms_all = fc1.dedup_forms(fc1.library_forms(net))
print("full library: %d forms" % len(forms_all))
for d in forms_all:
    print("  tag=%-16s form=(%s)" % (d["tag"], ", ".join(str(c) for c in d["form"])))
atoms = fc1.build_atoms(forms_all)
print("atoms: %d" % len(atoms))

# wall-matched (pruned) library size
kept = [d for d in forms_all if d["cl"] in set(walls)]
print("wall-matched forms: %d -> tags %s" % (len(kept), [d["tag"] for d in kept]))

# certificate
d = json.load(open(os.path.join(EXP28, "certificates-census.json")))
cert = d["rand11"]
pts_lam = [(F(w[0]), F(w[1]), F(w[2])) for w in cert["weights"]]
print("\ncertificate: %d nonzero weights" % len(pts_lam))
for x1, x2, lam in pts_lam:
    f = reps.net_eval(net, (x1, x2))
    print("  p=(%s, %s)  lambda=%s  f(p)=%s" % (x1, x2, lam, f))
print("ydot =", sum(lam * reps.net_eval(net, (p0, p1))
                    for p0, p1, lam in pts_lam))

# hand-checkable slices: the 3 affine atoms + first few hinge atoms,
# with the per-point terms printed for the report
print("\n--- explicit arithmetic slices ---")
for idx in list(range(3)) + [3, 4, 5, 6]:
    a = atoms[idx]
    terms = []
    s = F(0)
    for p0, p1, lam in pts_lam:
        v = fc1.atom_value(a, (p0, p1))
        s += lam * v
        if v != 0:
            terms.append("(%s)*(%s)" % (lam, v))
    print("atom %d [%s]: nonzero terms: %s" % (idx, fc1.atom_sig(a), terms))
    print("   sum = %s" % s)

# forward pass by hand at a few points (hand-checkable net eval trace)
print("\n--- net forward-pass traces (hand-checkable) ---")
for p in [(F(-4), F(-4)), (F(0), F(0)), (F(1, 2), F(5, 2)), (F(4), F(4))]:
    (W1, b1) = net.layers[0]; (W2, b2) = net.layers[1]; (W3, b3) = net.layers[2]
    u = [max(F(0), W1[i][0]*p[0] + W1[i][1]*p[1] + b1[i]) for i in range(2)]
    v = [max(F(0), sum(F(W2[j][i])*u[i] for i in range(2)) + F(b2[j]))
         for j in range(2)]
    y = sum(F(W3[0][j])*v[j] for j in range(2)) + F(b3[0])
    print("p=%s: u=%s v=%s f=%s (net_eval: %s)"
          % (p, [str(t) for t in u], [str(t) for t in v], y,
             reps.net_eval(net, p)))
