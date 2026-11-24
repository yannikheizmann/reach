#!/usr/bin/env python3
import os, sys
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_exp049 as ex
rp = ex.rp

# what does rp.Net do with sizes?
n = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(0), F(1)], [F(1), F(0)], [F(1), F(0)]], [F(0), F(0), F(0)]),
    ([[F(1), F(1), F(1)]], [F(0)]),
])
print("P3-style net.sizes:", n.sizes)

# the adversarial coincident-wall NON-separable probe:
# f = relu(relu(x1) - 2 relu(x2)) + relu(relu(x1) + relu(x2))
#   = relu(relu x1 - 2 relu x2) + relu(x1) + relu(x2)
# wall x2=0 is a GENUINE kink wall on {x1>0}; it CONTAINS the u-slice;
# u(x1) = 2 relu(x1) has its real breakpoint at the transversal
# crossing x1=0 ON the coincident wall; f is NON-separable (H(2,1)=-2).
n2b = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(1), F(-2)], [F(1), F(1)]], [F(0), F(0)]),
    ([[F(1), F(1)]], [F(0)]),
])
ev = ex.net_eval
print("f(2,1) =", ev(n2b, (F(2), F(1))))
print("H(2,1) =", ev(n2b,(F(2),F(1))) - ev(n2b,(F(2),F(0)))
      - ev(n2b,(F(0),F(1))) + ev(n2b,(F(0),F(0))))
rep = ex.reps.build(n2b)
print("M =", rep["M"], "n_cells =", rep["n_cells"])
print("region walls:", rep["region"]["walls"])
cells, M = ex.net_cells(n2b)
walls = ex.arrangement_walls(cells)
print("arrangement walls:", walls)
U = ex.strip_cuts(walls, M, 0); V = ex.strip_cuts(walls, M, 1)
print("U =", U, " V =", V)
r = ex.analyze_net("P2b", n2b, lambda s: None)
print("separable:", r["separable"])
if not r["separable"]:
    print("witness:", r["witness"])
    wp = tuple(F(x) for x in r["witness"]["point"])
    hd = (ev(n2b, wp) - ev(n2b, (wp[0], F(0)))
          - ev(n2b, (F(0), wp[1])) + ev(n2b, (F(0), F(0))))
    print("direct H at witness:", hd, "stored:", r["witness"]["H_value"])
else:
    print("u:", r["factors"]["u"]); print("v:", r["factors"]["v"])
# is x2=0 among the arrangement walls? (the coincident-wall condition)
print("coincident wall x2=0 present:",
      any((a1, a2) == (F(0), F(1)) and c == 0 for (a1, a2, c) in walls))
