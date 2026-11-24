#!/usr/bin/env python3
# Mechanistic check for the 17 run-3 confinement findings: are the
# changed entries adjacent to the co-moving L_A line (the z3-unit kink
# line) at its old/new positions, while NOT adjacent to the u1-line?
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

FINDINGS = [
    (1, 3, 1), (1, 4, F(1, 2) * 3), (1, 4, 2), (1, 5, 1), (1, 5, 2),
    (1, 7, F(3, 2)), (1, 7, 2),
    (-1, 3, 1), (-1, 4, F(3, 2)), (-1, 4, 2), (-1, 5, 1), (-1, 5, 2),
    (-1, 7, F(3, 2)), (-1, 7, 2),
    (2, 5, 1), (2, 7, 1), (2, 7, 2),
]


def la_line(net, s):
    """x-space kink line of the z3 unit at parent s (old or new net)."""
    pd = R.deep_path_data(net)
    k2 = pd["levels"][0]["trans"][(pd["key1"], s)]
    M, v = pd["levels"][1]["sigmas"][k2]
    m1, m2 = M[2]
    W0, b0 = net.layers[0]
    # u = W0 x + b0;  z3 = m.u + v2 -> line (m.W0, m.b0 + v2)
    l1 = m1 * W0[0][0] + m2 * W0[1][0]
    l2 = m1 * W0[0][1] + m2 * W0[1][1]
    l3 = m1 * b0[0] + m2 * b0[1] + v[2]
    return (l1, l2, l3)


n_u1_fail = n_la_pass = n_total = 0
for (wi, di, nui) in FINDINGS:
    w, d, nu = F(wi), F(di), F(nui)
    wall_set = {2 * abs(w), -2 * abs(w)}
    if nu > 0:
        wall_set.add(2 * nu + 2 * abs(w))
    dmin = min(abs(d - x) for x in wall_set)
    xstar = max(x for x in wall_set if abs(d - x) == dmin)
    sgn = 1 if xstar > d else -1
    dcross = d + sgn * 2 * dmin
    in_int = [x for x in wall_set if (d < x < dcross or dcross < x < d)]
    tilted = in_int and in_int[0] == 2 * nu + 2 * abs(w)

    net = R.net_wnu(w, d, nu)
    net_x = R.net_wnu(w, dcross, nu)
    cmp2 = R.compare_nets(net, net_x)
    old_u1 = (w, F(0), d)
    new_u1 = (w, F(0), dcross)
    la_old = la_line(net, (1, 1))
    la_new = la_line(net_x, (1, 1))
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)

    bad = cmp2["pert_cross"]["confinement_bad"] if "pert_cross" in cmp2 else None
    # recompute the bad list exactly as the run does
    bad = []
    for (sd, td, da, db) in cmp2["combinatorial"]["changed_paths"]:
        s, t = R.parse_bits(sd), R.parse_bits(td)
        jold = R.joint_cons(net, s, t, pd)
        jnew = R.joint_cons(net_x, s, t, pd_x)
        if jold is None and jnew is None:
            continue
        if not any(R.touches(c, l) for c in (jold, jnew) if c
                   for l in (old_u1, new_u1)):
            bad.append(["path", sd, td])
    print(f"w={w} d={d} nu={nu}: dcross={dcross} in_int={in_int} "
          f"tilted_wall={bool(tilted)} n_bad={len(bad)}")
    for entry in bad:
        s, t = R.parse_bits(entry[1]), R.parse_bits(entry[2])
        jold = R.joint_cons(net, s, t, pd)
        jnew = R.joint_cons(net_x, s, t, pd_x)
        touches_u1 = any(R.touches(c, l) for c in (jold, jnew) if c
                         for l in (old_u1, new_u1))
        touches_la = any(R.touches(c, l) for c in (jold, jnew) if c
                         for l in (la_old, la_new))
        n_total += 1
        n_u1_fail += (not touches_u1)
        n_la_pass += touches_la
        print(f"    {entry[1]},{entry[2]}: touches_u1={touches_u1} "
              f"touches_LA(old/new)={touches_la} "
              f"la_old={la_old} la_new={la_new}")

print(f"\nAGGREGATE: {n_total} bad entries; "
      f"u1-adjacent: {n_u1_fail} expected 0 (all fail u1); "
      f"LA-adjacent: {n_la_pass}/{n_total}")
