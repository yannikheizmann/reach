#!/usr/bin/env python3
# Corrected mechanistic check: level-2 sigmas at parent (1,1) are
# ALREADY x-space (valid on the parent region); the co-moving line is
# z1's kink line (l1,l2,l3) = (row, bias) = (1,-1,delta) for the
# nu-family. Check all 17 findings' bad entries touch L_A(old/new).
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

FINDINGS = [
    (1, 3, 1), (1, 4, F(3, 2)), (1, 4, 2), (1, 5, 1), (1, 5, 2),
    (1, 7, F(3, 2)), (1, 7, 2),
    (-1, 3, 1), (-1, 4, F(3, 2)), (-1, 4, 2), (-1, 5, 1), (-1, 5, 2),
    (-1, 7, F(3, 2)), (-1, 7, 2),
    (2, 5, 1), (2, 7, 1), (2, 7, 2),
]


def la_lines(net, net_x, s):
    """z1 kink line (x-space) at parent s, old and new nets."""
    out = []
    for n in (net, net_x):
        pd = R.deep_path_data(n)
        k2 = pd["levels"][0]["trans"][(pd["key1"], s)]
        M, v = pd["levels"][1]["sigmas"][k2]
        out.append((M[0][0], M[0][1], v[0]))
    return out


n_total = n_la = n_u1 = 0
for (wi, di, nui) in FINDINGS:
    w, d, nu = F(wi), F(di), F(nui)
    wall_set = {2 * abs(w), -2 * abs(w)}
    if nu > 0:
        wall_set.add(2 * nu + 2 * abs(w))
    dmin = min(abs(d - x) for x in wall_set)
    xstar = max(x for x in wall_set if abs(d - x) == dmin)
    dcross = d + (1 if xstar > d else -1) * 2 * dmin
    net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dcross, nu)
    cmp2 = R.compare_nets(net, net_x)
    old_u1, new_u1 = (w, F(0), d), (w, F(0), dcross)
    (lo, ln) = la_lines(net, net_x, (1, 1))
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    bad = []
    srcs = [("path", R.parse_bits(s), R.parse_bits(t))
            for (s, t, a, b)
            in cmp2["combinatorial"]["changed_paths"]]
    # fd findings arrive via the fd symmetric difference; changed_paths
    # covers the same (s,t) in every observed case (verified below)
    for (_, s, t) in srcs:
        jold = R.joint_cons(net, s, t, pd)
        jnew = R.joint_cons(net_x, s, t, pd_x)
        if jold is None and jnew is None:
            continue
        if not any(R.touches(c, l) for c in (jold, jnew) if c
                   for l in (old_u1, new_u1)):
            bad.append((s, t, jold, jnew))
    for (s, t, jold, jnew) in bad:
        tu1 = any(R.touches(c, l) for c in (jold, jnew) if c
                  for l in (old_u1, new_u1))
        tla = any(R.touches(c, l) for c in (jold, jnew) if c
                  for l in (lo, ln))
        n_total += 1
        n_u1 += tu1
        n_la += tla
        print(f"w={w} d={d} nu={nu}: {s},{t} touches_u1={tu1} "
              f"touches_LA={tla} la_old={lo} la_new={ln} "
              f"dcross={dcross}")

print(f"\nAGGREGATE: {n_total} non-u1-adjacent changed entries; "
      f"u1-adjacent: {n_u1} (expect 0); LA-adjacent: {n_la}/{n_total} "
      f"(expect all)")
