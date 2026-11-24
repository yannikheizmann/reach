#!/usr/bin/env python3
"""Exp-016 B16v step 2: INDEPENDENT spot-check of the flagged D1 instance.

Loads exp-015's structure()/transports() (and exp-016's registered
stage mirror + net constructor) exactly as run_exp016.py does; then
verifies, from first principles, the one refuting instance
b1=(1,1), rows ((1,-1),0),((1,1),0), outw=(0,1):
  (i)  transports(net, net, "full") == [((0,0),(0,0),(0,1),(0,1))]
       only; the flagged tuple ((0,0),(1,0),(1,0),(0,1)) is NOT a
       full transport -- it passes T1+T2 and dies at T3.
  (ii) row 0's masked form at parent (0,0) is identically zero (a
       bloom); at (1,1) it is the cut x1-x2 (nonzero, changes sign
       inside the parent); hence NOT form-vanishing at every parent
       and NOT a duplicate (row 1 is not proportional).
Exact Fractions; no randomness.
"""

import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(
    ROOT, "experiments", "exp-007-deep-frontier", "run_exp007.py"))
e15 = _load("run_exp015", os.path.join(
    ROOT, "experiments", "exp-015-admissible-sign-census",
    "run_exp015.py"))
e16 = _load("run_exp016", os.path.join(
    ROOT, "experiments", "exp-016-fourth-mechanism-probe",
    "run_exp016.py"))
rp = e7.e4.rp
structure = e15.structure
transports = e15.transports
all_bits, xorb, perm = e15.all_bits, e15.xorb, e15.perm

# ---- rebuild the flagged net exactly as run_exp016.py builds D1 ----
net = e16.net_D((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1))
W1, b1 = net.layers[0]
W2, b2 = net.layers[1]
print("W1 =", W1, " b1 =", b1)
print("W2 =", W2, " b2 =", b2, " outw =", net.layers[2][0])
assert W1 == [[F(1), F(0)], [F(0), F(1)]] and b1 == [F(1), F(1)]

st = structure(net)
print("dims1 =", st["dims1"])
assert all(st["dims1"][s] == 2 for s in all_bits(2)), "not in-class"

# ---- (i) full-level self-transports ----
adm = transports(st, st, "full")
print("transports(st, st, 'full') =", adm)
assert adm == [((0, 0), (0, 0), (0, 1), (0, 1))], adm

FLAG = ((0, 0), (1, 0), (1, 0), (0, 1))
print("flagged tuple:", FLAG,
      "(e1=(0,0), e2=(1,0), p1=swap, p2=id)")
assert FLAG not in adm, "flagged tuple unexpectedly IS a full transport"

# independent from-scratch T1+T2 check of the flagged tuple
# (T1: dims1 invariance under parent map; T2: all-joint path-dim
#  equality incl. absent=None, exp-015 full-level semantics)
e1, e2, p1, p2 = FLAG
t1 = all(st["dims1"][s] == st["dims1"][perm(p1, xorb(e1, s))]
         for s in all_bits(2))
t2 = all(st["paths"].get((s, t)) ==
         st["paths"].get((perm(p1, xorb(e1, s)),
                          perm(p2, xorb(e2, t))))
         for s in all_bits(2) for t in all_bits(2))
print("from-scratch T1 pass:", t1, " T2 pass:", t2)
assert t1 and t2

# registered stage mirror (cross-validated in the exp-016 run)
print("stage_check(flagged, full) =", e16.stage_check(st, st, "full",
                                                      *FLAG))
assert e16.stage_check(st, st, "full", *FLAG) == "T3"

# ---- (ii) row-0 classification, from first principles ----


def masked_form(j, s):
    """Affine form (c1, c2, c) of z2_j = W2[j].u + b2[j] on parent s,
    where u_i = x_i + b1_i if s_i = 1 else 0 (u_i = relu branch)."""
    cs = [F(W2[j][i]) if s[i] == 1 else F(0) for i in (0, 1)]
    c = F(b2[j]) + sum((F(W2[j][i]) * F(b1[i]) for i in (0, 1)
                        if s[i] == 1), F(0))
    return (cs[0], cs[1], c)


forms0 = {s: masked_form(0, s) for s in all_bits(2)}
print("row-0 masked forms:", forms0)
assert forms0[(0, 0)] == (F(0), F(0), F(0)), "expected bloom at (0,0)"
assert forms0[(1, 1)] == (F(1), F(-1), F(0)), forms0[(1, 1)]

fv_everywhere = all(v == (F(0), F(0), F(0)) for v in forms0.values())
print("row-0 form-vanishing at EVERY parent:", fv_everywhere)
assert not fv_everywhere


def z2_0(x):
    """Actual pre-activation of row 0 at input x (ground truth)."""
    u = [x[i] + F(b1[i]) for i in (0, 1)]
    u = [v if v > 0 else F(0) for v in u]      # relu
    return F(W2[0][0]) * u[0] + F(W2[0][1]) * u[1] + F(b2[0])


# parent (0,0) strict interior (x1 < -1 and x2 < -1, inside box):
for x in ((F(-3, 2), F(-3, 2)), (F(-2), F(-3, 2)),
          (F(-3, 2), F(-2)), (F(-7, 4), F(-5, 4))):
    u = [x[i] + F(b1[i]) for i in (0, 1)]
    assert u[0] < 0 and u[1] < 0, x
    assert z2_0(x) == F(0), x
print("row-0 z == 0 on parent (0,0) samples: OK (bloom confirmed)")

# parent (1,1) interior: x1-x2 changes sign inside the parent
xa, xb = (F(0), F(1)), (F(1), F(0))
for x in (xa, xb):
    u = [x[i] + F(b1[i]) for i in (0, 1)]
    assert u[0] > 0 and u[1] > 0, x
    assert F(-2) <= x[0] <= F(2) and F(-2) <= x[1] <= F(2), x
va, vb = z2_0(xa), z2_0(xb)
print("z2_0%s = %s , z2_0%s = %s" % (xa, va, xb, vb))
assert va < 0 < vb, "expected sign change of x1-x2 inside parent (1,1)"

# duplicate check: row 1 = ((1,1),0) vs row 0 = ((1,-1),0)
# proportional iff (1,1) = lam*(1,-1) for a single lam incl. bias 0=lam*0
r0, c0 = (F(1), F(-1)), F(0)
r1, c1 = (F(1), F(1)), F(0)
prop = r1[0] * r0[1] == r1[1] * r0[0]     # 2d cross-product == 0
print("row1 proportional to row0 (cross-product 0):", prop)
assert not prop, "rows unexpectedly proportional"
# and no lam exists: lam = 1 from comp0, lam = -1 from comp1

# compound-pattern corroboration (E-3 escape (b)): row 0 at mixed
# parents (1,0) / (0,1) is forced-with-segment, cutting only at (1,1)
print("row-0 form at (1,0):", forms0[(1, 0)], "= x1+1 > 0 there "
      "(forced+, zero set ON the parent boundary)")
print("row-0 form at (0,1):", forms0[(0, 1)], "= -x2-1 < 0 there "
      "(forced-, zero set ON the parent boundary)")
assert forms0[(1, 0)] == (F(1), F(0), F(1))
assert forms0[(0, 1)] == (F(0), F(-1), F(-1))

print("SPOT-CHECK: ALL ASSERTIONS PASS")
