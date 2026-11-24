#!/usr/bin/env python3
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

# reproduce one flagged crossing: fam(w=1, d=0, nu=1/2)
w, d, nu = F(1), F(0), F(1, 2)
net = R.net_wnu(w, d, nu)
W2v = 2 * abs(w)
wall_set = {W2v, -W2v}
if nu > 0:
    wall_set.add(2 * nu + W2v)
dmin = min(abs(d - x) for x in wall_set)
xs = [x for x in wall_set if abs(d - x) == dmin]
xstar = max(xs)
sgn = 1 if xstar > d else -1
dcross = d + sgn * 2 * dmin
print("walls", wall_set, "dmin", dmin, "dcross", dcross)

net_x = R.net_wnu(w, dcross, nu)
cmp2 = R.compare_nets(net, net_x)
print("changed_dims1:", cmp2["combinatorial"]["changed_dims1"])
print("changed_paths:", cmp2["combinatorial"]["changed_paths"])
print("fd_changed:", cmp2["combinatorial"]["fd_changed"])

old_line = (w, F(0), d)
new_line = (w, F(0), dcross)
print("old_line", old_line, "new_line", new_line)

sigma1 = R.tropics.net_sigma1(net)
for (sd, da, db) in cmp2["combinatorial"]["changed_dims1"]:
    s = R.parse_bits(sd)
    cons = R.e2b.unit_cons_from_state(sigma1, s) + R.BBOX
    t_old = R.touches(cons, old_line)
    t_new = R.touches(cons, new_line)
    print(f"parent {s}: old-region touches old={t_old} new={t_new}")
    print("   cons:", [(str(a), str(b)) for (a, b) in cons])
    # also the NEW region
    sigma1x = R.tropics.net_sigma1(net_x)
    consx = R.e2b.unit_cons_from_state(sigma1x, s) + R.BBOX
    print(f"   new-region touches old={R.touches(consx, old_line)} "
          f"new={R.touches(consx, new_line)}")

pd = R.deep_path_data(net)
for (sd, td, da, db) in cmp2["combinatorial"]["changed_paths"]:
    s, t = R.parse_bits(sd), R.parse_bits(td)
    j = R.joint_cons(net, s, t, pd)
    jx = R.joint_cons(net_x, s, t, pd)
    print(f"path {s},{t}: old-joint touches old="
          f"{R.touches(j, old_line) if j else None} "
          f"new={R.touches(j, new_line) if j else None}; "
          f"new-joint touches old="
          f"{R.touches(jx, old_line) if jx else None} "
          f"new={R.touches(jx, new_line) if jx else None}")
