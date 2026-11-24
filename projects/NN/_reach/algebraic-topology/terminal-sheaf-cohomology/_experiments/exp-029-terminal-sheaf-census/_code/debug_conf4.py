#!/usr/bin/env python3
# Direct inspection: what geometric change does the path (1,1),(0,0,1)
# undergo when delta crosses the tilted wall 2*nu+2*|w| = 4?
# w=1, nu=1, delta: 3 -> 5.
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

w, nu = F(1), F(1)
for d in (F(3), F(5)):
    net = R.net_wnu(w, d, nu)
    pd = R.deep_path_data(net)
    print(f"--- delta={d} ---")
    print("net layers:")
    for li, L in enumerate(net.layers):
        print("  ", li, L)
    k2 = pd["levels"][0]["trans"][(pd["key1"], (1, 1))]
    M, v = pd["levels"][1]["sigmas"][k2]
    print("k2:", k2, " level-2 sigma rows (over u-space):")
    for i, row in enumerate(M):
        print("   z%d = %s . u + %s" % (i + 1, row, v[i]))
    W0, b0 = net.layers[0]
    for i, row in enumerate(M):
        l1 = row[0] * W0[0][0] + row[1] * W0[1][0]
        l2 = row[0] * W0[0][1] + row[1] * W0[1][1]
        l3 = row[0] * b0[0] + row[1] * b0[1] + v[i]
        print(f"   z{i+1} x-space kink line: ({l1}) x1 + ({l2}) x2 + ({l3}) = 0")
    for t in ((0, 0, 1), (0, 1, 1), (1, 0, 1)):
        j = R.joint_cons(net, (1, 1), t, pd)
        print(f"  path (1,1),{t}: dim = {R.DIM2D(j) if j else None}")
        if j:
            print("     cons:", [(str(a), str(b)) for (a, b) in j])
    print("  dims1:", {str(k): val for k, val in pd["dims1"].items()})
