#!/usr/bin/env python3
# smoke_e029.py — pipeline check on a tiny subset BEFORE the registered
# run: one off-wall family member, one on-wall (delta) member, one
# nu-wall member, one six (D1).  No records kept; gates must pass.
import sys
sys.path.insert(0, "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1")
import run_exp029 as R
from fractions import Fraction as F

log = R.log

log("SMOKE: complex + sheaf + perturbation on 4 probes")

probes = [
    ("fam off-wall", R.net_wnu(F(1), F(-3, 2), F(1))),
    ("fam delta-on-wall", R.net_wnu(F(1), F(2), F(1))),
    ("fam nu-wall", R.net_wnu(F(1), F(-3, 2), F(0))),
    ("D1", R.NETS["D1"]),
    ("D5", R.NETS["D5"]),
]
for name, net in probes:
    log(f"\n== {name} ==")
    rep, cx, sheaf = R.census_member(net, name)
    log(f"  complex: {cx['n_cells']} 2-cells / {cx['n_edges']} 1-cells / "
        f"{cx['n_verts']} 0-cells; splits={cx['split_events']} "
        f"degen={cx['degenerate_facets']}")
    log(f"  G-FE-1 passed; pieces={rep['region']['pieces']} "
        f"walls={len(rep['region']['walls'])} M={rep['M']}")
    log(f"  Gamma_T={sheaf['Gamma_TTheta']} Gamma_Aff="
        f"{sheaf['Gamma_TAff']}")
    log(f"  S_Theta: {sheaf['S_Theta']}")
    log(f"  S_Aff:   {sheaf['S_Aff']}")
    log(f"  stalks: {sheaf['stalk_census']}")
    # perturbation smoke
    if name.startswith("fam"):
        w, d, nu = F(1), F(-3, 2), F(1)
        if "delta-on-wall" in name:
            w, d, nu = F(1), F(2), F(1)
        if "nu-wall" in name:
            w, d, nu = F(1), F(-3, 2), F(0)
        eps = F(1, 12)
        net_e = R.net_wnu(w, d + eps, nu)
        cmp = R.compare_nets(net, net_e, repA=rep)
        log(f"  pert d+1/12: i_empty={cmp['i_empty']} "
            f"changed_paths={len(cmp['combinatorial']['changed_paths'])} "
            f"changed_dims1={len(cmp['combinatorial']['changed_dims1'])} "
            f"changed_forms={cmp['iii']['changed_forms']}/"
            f"{cmp['iii']['all_forms']}")
    else:
        eps = F(1, 12)
        b1 = net.layers[0][1]
        net_p = R.rp.Net(list(net.sizes), [
            (list(net.layers[0][0]), [b1[0] + eps, b1[1]]),
            net.layers[1], net.layers[2]])
        cmp = R.compare_nets(net, net_p, repA=rep)
        log(f"  pert +1/12: i_empty={cmp['i_empty']} "
            f"changed_paths={len(cmp['combinatorial']['changed_paths'])} "
            f"changed_dims1={len(cmp['combinatorial']['changed_dims1'])}")

log("\nSMOKE DONE — no gate failures")
