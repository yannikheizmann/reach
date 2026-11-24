#!/usr/bin/env python3
# Mechanism check for the seven fd-loop confinement findings
# (2026-11-19, post-run-3): each records the entry ['fd','(1,1)',
# '(0,0,1)']. Verified here: that path's old joint is EMPTY, its new
# joint is 2-dimensional (the crossing re-enters the tilted wall, L_A
# sweeps back INTO the box), touches no u1-line position (both outside
# the box), and touches the co-moving L_A line (old or new position).
# Run from the experiment directory.
import sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1"
sys.path.insert(0, SCRATCH)
import run_exp029 as R
from fractions import Fraction as F

FD_ONLY = [(1, 5, 1), (1, 7, F(3, 2)), (1, 7, 2),
           (-1, 5, 1), (-1, 7, F(3, 2)), (-1, 7, 2), (2, 7, 1)]

for (wi, di, nui) in FD_ONLY:
    w, d, nu = F(wi), F(di), F(nui)
    wall_set = {2 * abs(w), -2 * abs(w)} | \
        ({2 * nu + 2 * abs(w)} if nu > 0 else set())
    dmin = min(abs(d - x) for x in wall_set)
    xstar = max(x for x in wall_set if abs(d - x) == dmin)
    dcross = d + (1 if xstar > d else -1) * 2 * dmin
    net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dcross, nu)
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    old_u1, new_u1 = (w, F(0), d), (w, F(0), dcross)
    las = []
    for n in (net, net_x):
        p = R.deep_path_data(n)
        M, v = p["levels"][1]["sigmas"][
            p["levels"][0]["trans"][(p["key1"], (1, 1))]]
        las.append((M[0][0], M[0][1], v[0]))
    s, t = (1, 1), (0, 0, 1)
    jold = R.joint_cons(net, s, t, pd)
    jnew = R.joint_cons(net_x, s, t, pd_x)
    tu1 = any(R.touches(c, l) for c in (jold, jnew) if c
              for l in (old_u1, new_u1))
    tla = any(R.touches(c, l) for c in (jold, jnew) if c
              for l in las)
    print(f"w={w} d={d} nu={nu}: fd (1,1),(0,0,1) "
          f"dim_old={R.DIM2D(jold) if jold else None} "
          f"dim_new={R.DIM2D(jnew) if jnew else None} "
          f"touches_u1={tu1} touches_LA={tla} dcross={dcross}")
