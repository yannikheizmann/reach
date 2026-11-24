#!/usr/bin/env python3
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

# region-entry case: w=1, d=-5, nu=1/2. Walls {2,-2,3}; nearest -2 at
# distance 3; dcross = -5 + 6 = 1 (crosses ONLY wall -2, endpoint 1 is
# off-wall -> a CLEAN crossing). Parent (1,*) region: empty at d=-5
# (line x1=7 outside box), enters box when the line passes x1=2.
w, d, nu = F(1), F(-5), F(1, 2)
wall_set = {2 * abs(w), -2 * abs(w)}
if nu > 0:
    wall_set.add(2 * nu + 2 * abs(w))
dmin = min(abs(d - x) for x in wall_set)
xstar = max(x for x in wall_set if abs(d - x) == dmin)
sgn = 1 if xstar > d else -1
dcross = d + sgn * 2 * dmin
in_int = sorted(x for x in wall_set if (d < x < dcross or dcross < x < d))
print("dcross", dcross, "in_int", in_int, "endpoint_on_wall",
      dcross in wall_set)

net = R.net_wnu(w, d, nu)
net_x = R.net_wnu(w, dcross, nu)
cmp2 = R.compare_nets(net, net_x)
old_line = (w, F(0), d)
new_line = (w, F(0), dcross)
pd = R.deep_path_data(net)
pd_x = R.deep_path_data(net_x)

bad, bad_strict = [], []
for (sd, da, db) in cmp2["combinatorial"]["changed_dims1"]:
    s = R.parse_bits(sd)
    old_c = R.e2b.unit_cons_from_state(
        R.tropics.net_sigma1(net), s) + R.BBOX
    new_c = R.e2b.unit_cons_from_state(
        R.tropics.net_sigma1(net_x), s) + R.BBOX
    adj = any(R.touches(c, l) for c in (old_c, new_c)
              for l in (old_line, new_line)) if (old_c or new_c) else False
    strict = R.touches(old_c, old_line) or R.touches(old_c, new_line)
    print(f"parent {s}: union_adj={adj} strict={strict} "
          f"(old_dim={R.DIM2D(old_c)} new_dim={R.DIM2D(new_c)})")
    if not adj:
        bad.append(sd)
    if not strict:
        bad_strict.append(sd)
print("union conf_bad:", bad)
print("strict conf_bad:", bad_strict)
