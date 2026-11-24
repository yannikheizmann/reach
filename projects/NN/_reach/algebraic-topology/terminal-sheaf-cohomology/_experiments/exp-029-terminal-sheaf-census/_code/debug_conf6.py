#!/usr/bin/env python3
# POST-HOC confirmatory check (2026-11-19, after run 3 and the 17
# findings; clearly labeled post-hoc — the refinement was suggested by
# the failures, so this is NOT a pre-registered test):
#   ARRANGEMENT-CONFINEMENT: for every clean crossing run, every
#   changed entry (dims1 / paths / fd) has its old-or-new region
#   touching the old-or-new position of some delta-coupled MOVING
#   kink line: the u1-line, or any z-row kink line at the entry's
#   parent (rows whose line does not move with delta are skipped).
# Also: H0(S_Theta) != 0 member identification (D5 expected).
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F
import json

res = json.load(open("results-e029.json"))
recs = res["records"]
for r in recs:
    if r["S_Theta"]["H0"] != 0:
        print("H0 != 0 member:", r["member"], "H0 =", r["S_Theta"]["H0"])


def parse_member(m):
    body = m.strip("fam()")
    parts = [p.strip() for p in body.split(",")]
    return F(parts[0].split("=")[1]), \
        F(parts[1].split("=")[1]), F(parts[2].split("=")[1])


def moving_lines(net, net_x, s):
    """kink lines (x-space) that MOVE with delta, at parent s:
    the u1-line + z-row lines at parent s whose offset changes."""
    w = net.layers[0][0][0][0]
    d, dx = net.layers[0][1][0], net_x.layers[0][1][0]
    lines = [(w, F(0), d), (w, F(0), dx)]
    for n in (net, net_x):
        p = R.deep_path_data(n)
        if (p["key1"], s) in p["levels"][0]["trans"]:
            k2 = p["levels"][0]["trans"][(p["key1"], s)]
            M, v = p["levels"][1]["sigmas"][k2]
            for row, b in zip(M, v):
                lines.append((row[0], row[1], b))
    uniq = sorted(set(lines))
    return [l for l in uniq
            if any(l[:2] == m[:2] and l[2] != m[2] for m in uniq)]


n_runs = n_entries = n_pass = 0
fails = []
for r in recs:
    pc = r.get("pert_cross")
    if not pc or len(pc["walls_in_interval"]) != 1 \
            or pc["endpoint_on_wall"]:
        continue
    if not r["member"].startswith("fam"):
        continue
    w, d, nu = parse_member(r["member"])
    n_runs += 1
    wall_set = {2 * abs(w), -2 * abs(w)} | \
        ({2 * nu + 2 * abs(w)} if nu > 0 else set())
    dmin = min(abs(d - x) for x in wall_set)
    xstar = max(x for x in wall_set if abs(d - x) == dmin)
    dcross = d + (1 if xstar > d else -1) * 2 * dmin
    net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dcross, nu)
    cmp2 = R.compare_nets(net, net_x)
    stA = R.structure(net)
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    changed = ([("dims1", R.parse_bits(sd), None)
                for (sd, a, b)
                in cmp2["combinatorial"]["changed_dims1"]]
               + [("path", R.parse_bits(sd), R.parse_bits(td))
                  for (sd, td, a, b)
                  in cmp2["combinatorial"]["changed_paths"]]
               + [("fd", s, t)
                  for (s, t) in (set(stA["fd"])
                                 ^ set(cmp2["stB"]["fd"]))])
    for (kind, s, t) in changed:
        n_entries += 1
        mov = moving_lines(net, net_x, s)
        if kind == "dims1":
            olds = R.e2b.unit_cons_from_state(
                R.tropics.net_sigma1(net), s) + R.BBOX
            news = R.e2b.unit_cons_from_state(
                R.tropics.net_sigma1(net_x), s) + R.BBOX
        else:
            olds = R.joint_cons(net, s, t, pd)
            news = R.joint_cons(net_x, s, t, pd_x)
        ok = any(R.touches(c, l) for c in (olds, news) if c
                 for l in mov)
        n_pass += ok
        if not ok:
            fails.append((r["member"], kind, str(s), str(t)))

print(f"POST-HOC arrangement-confinement: {n_runs} clean crossings, "
      f"{n_entries} changed entries, pass {n_pass}/{n_entries}")
for f in fails[:10]:
    print("  FAIL:", f)
