#!/usr/bin/env python3
import os, sys
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_exp049 as ex

rp = ex.rp
n2 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(0), F(1)], [F(1), F(1)]], [F(0), F(0)]),
    ([[F(1), F(1)]], [F(0)]),
])
ev = ex.net_eval
print("f(1,-1) =", ev(n2, (F(1), F(-1))))
print("f(1,0)  =", ev(n2, (F(1), F(0))))
print("f(0,-1) =", ev(n2, (F(0), F(-1))))
print("f(0,0)  =", ev(n2, (F(0), F(0))))
print("H(1,-1) =", ev(n2,(F(1),F(-1))) - ev(n2,(F(1),F(0)))
      - ev(n2,(F(0),F(-1))) + ev(n2,(F(0),F(0))))
rep = ex.reps.build(n2)
print("M =", rep["M"], "n_cells =", rep["n_cells"])
cells, M = ex.net_cells(n2)
print("cells:", len(cells))
for c in cells:
    print("  ", c)
print("region walls:", rep["region"]["walls"])
print("outw:", ex.tropics.net_outw(n2))
r2 = ex.analyze_net("P2", n2, lambda s: None)
print("separable:", r2["separable"])
if r2["separable"]:
    print("u factor:", r2["factors"]["u"])
    print("v factor:", r2["factors"]["v"])
    # check the encoding against direct evaluation at (1,-1)
    fu = r2["factors"]["u"]; fv = r2["factors"]["v"]
    bpu=[F(x) for x in fu["breakpoints"]]; slu=[F(x) for x in fu["slopes"]]; icu=[F(x) for x in fu["intercepts"]]
    bpv=[F(x) for x in fv["breakpoints"]]; slv=[F(x) for x in fv["slopes"]]; icv=[F(x) for x in fv["intercepts"]]
    x, y = F(1), F(-1)
    k1 = max(j for j in range(len(bpu)-1) if bpu[j] <= x <= bpu[j+1])
    k2 = max(j for j in range(len(bpv)-1) if bpv[j] <= y <= bpv[j+1])
    uu = slu[k1]*x + icu[k1]; vv = slv[k2]*y + icv[k2]
    print("factors at (1,-1):", uu + vv, "direct:", ev(n2,(F(1),F(-1))))
