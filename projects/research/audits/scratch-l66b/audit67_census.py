#!/usr/bin/env python3
# L66-B items (6)/(7): arrangement-confinement circularity + falsifiability.
# For all 296 clean crossings (run-3 filter, reproduced from results-e029.json):
#  A. reproduce debug_conf6's 6147/6147 with an independently written but
#     definitionally identical moving-lines test;
#  B. CIRCULARITY: compare deep_path_data-derived lines against a CLOSED-FORM
#     line set computed straight from the net parameters (u1-line; z-row lines
#     = rows of (W1 diag(s) W0, W1 diag(s) b0)) — set equality per entry;
#  C. VACUITY/CONTROLS:
#     - |moving lines| per changed entry (positions + distinct normals);
#     - pass rate of UNCHANGED path/dims1 entries under the same test (base
#       rate; if ~1, the law cannot discriminate change from no-change);
#     - B-only paths (present only in net_x) — a coverage gap of the 6147
#       count if nonzero: they are changes too but are never tested;
#     - attribution: passes carried by u1-line vs only by z-row (L_A) lines;
#     - changed entries at parents with s[0]=0 (moving set = u1-line only).
import importlib.util, json
from collections import Counter
from fractions import Fraction as F

spec = importlib.util.spec_from_file_location("run_exp029",
  "/Users/yannikheizmann/github/research/experiments/"
  "exp-029-terminal-sheaf-census/run_exp029.py")
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
e2b, tropics = R.e2b, R.tropics

res = json.load(open("/Users/yannikheizmann/github/research/experiments/"
                     "exp-029-terminal-sheaf-census/results-e029.json"))

def parse_member(m):
    body = m.strip("fam()")
    p = [q.strip() for q in body.split(",")]
    return F(p[0].split("=")[1]), F(p[1].split("=")[1]), F(p[2].split("=")[1])

def closed_lines(net, net_x, s):
    """Moving-line candidate set from NET PARAMETERS ONLY (no
    deep_path_data): u1 kink lines + z-row kink lines at parent s,
    each net in its own parameters."""
    W0, b0 = net.layers[0]
    W0x, b0x = net_x.layers[0]
    W1, _ = net.layers[1]
    lines = []
    for (W0_, b0_) in ((W0, b0), (W0x, b0x)):
        lines.append((W0_[0][0], F(0), b0_[0]))           # u1-line
        M = [[sum(W1[i][j] * s[j] * W0_[j][k] for j in range(2))
              for k in range(2)] for i in range(len(W1))]
        v = [sum(W1[i][j] * s[j] * b0_[j] for j in range(2))
             for i in range(len(W1))]
        for row, b in zip(M, v):
            lines.append((row[0], row[1], b))
    uniq = sorted(set(lines))
    return [l for l in uniq
            if any(l[:2] == m[:2] and l[2] != m[2] for m in uniq)]

def moving_lines(net, net_x, s):
    """debug_conf6's function, copied verbatim in logic."""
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

def regions(net, net_x, pd, pd_x, kind, s, t):
    if kind == "dims1":
        olds = e2b.unit_cons_from_state(tropics.net_sigma1(net), s) + R.BBOX
        news = e2b.unit_cons_from_state(tropics.net_sigma1(net_x), s) + R.BBOX
    else:
        olds, news = R.joint_cons(net, s, t, pd), R.joint_cons(net_x, s, t, pd_x)
    return olds, news

def adjacent(olds, news, mov):
    return any(R.touches(c, l) for c in (olds, news) if c for l in mov)

n_runs = 0
n_changed = n_changed_pass = 0
n_bonly = n_bonly_pass = 0
n_unch_paths = n_unch_paths_pass = 0
n_unch_dims = n_unch_dims_pass = 0
n_circ_mismatch = 0
pos_hist, geo_hist = Counter(), Counter()
carried = Counter()     # u1-only / zrow-only / both / (fail)
parent_kind = Counter()  # changed entries at s[0]=0 vs s[0]=1
fails = []
for r in res["records"]:
    pc = r.get("pert_cross")
    if not pc or len(pc["walls_in_interval"]) != 1 or pc["endpoint_on_wall"]:
        continue
    if not r["member"].startswith("fam"):
        continue
    w, d, nu = parse_member(r["member"])
    n_runs += 1
    wall_set = {2 * abs(w), -2 * abs(w)} | ({2 * nu + 2 * abs(w)} if nu > 0 else set())
    dmin = min(abs(d - x) for x in wall_set)
    xstar = max(x for x in wall_set if abs(d - x) == dmin)
    dcross = d + (1 if xstar > d else -1) * 2 * dmin
    assert str(dcross) == pc["delta_to"], (r["member"], dcross, pc["delta_to"])
    net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dcross, nu)
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    stA = {"dims1": pd["dims1"],
           "paths": {k: v["dim"] for k, v in pd["paths"].items()}}
    stA["fd"] = {k for k, dim in stA["paths"].items()
                 if stA["dims1"][k[0]] == 2 and dim == 2}
    stB = {"dims1": pd_x["dims1"],
           "paths": {k: v["dim"] for k, v in pd_x["paths"].items()}}
    stB["fd"] = {k for k, dim in stB["paths"].items()
                 if stB["dims1"][k[0]] == 2 and dim == 2}
    ch_dims = [s for s in stA["dims1"] if stA["dims1"][s] != stB["dims1"][s]]
    ch_paths = [(s, t) for (s, t) in stA["paths"]
                if stA["paths"][(s, t)] != stB["paths"].get((s, t))]
    b_only = [(s, t) for (s, t) in stB["paths"] if (s, t) not in stA["paths"]]
    ch_fd = set(stA["fd"]) ^ set(stB["fd"])
    changed = ([("dims1", s, None) for s in ch_dims]
               + [("path", s, t) for (s, t) in ch_paths]
               + [("fd", s, t) for (s, t) in ch_fd])
    # ---- changed entries: adjacency + circularity + attribution
    for (kind, s, t) in changed:
        n_changed += 1
        mov = moving_lines(net, net_x, s)
        if set(mov) != set(closed_lines(net, net_x, s)):
            n_circ_mismatch += 1
        olds, news = regions(net, net_x, pd, pd_x, kind, s, t)
        ok = adjacent(olds, news, mov)
        n_changed_pass += ok
        if not ok:
            fails.append((r["member"], kind, s, t))
        pos_hist[len(mov)] += 1
        geo_hist[len({(l[0], l[1]) for l in mov})] += 1
        parent_kind[("s0active" if s[0] == 1 else "s0inactive")] += 1
        u1 = adjacent(olds, news, [l for l in mov if l[1] == 0])
        zr = adjacent(olds, news, [l for l in mov if l[1] != 0])
        carried["u1" if u1 and not zr else
                "zrow" if zr and not u1 else
                "both" if u1 and zr else "NEITHER"] += 1
    # ---- B-only paths: changes too, but excluded from the 6147 census
    for (s, t) in b_only:
        n_bonly += 1
        mov = moving_lines(net, net_x, s)
        olds, news = None, R.joint_cons(net_x, s, t, pd_x)
        n_bonly_pass += adjacent(olds, news, mov)
    # ---- controls: UNCHANGED entries under the same test
    for (s, t), dim in stA["paths"].items():
        if (s, t) in stB["paths"] and stB["paths"][(s, t)] == dim \
                and (s, t) not in ch_fd:
            n_unch_paths += 1
            mov = moving_lines(net, net_x, s)
            olds, news = R.joint_cons(net, s, t, pd), None
            n_unch_paths_pass += adjacent(olds, news, mov)
    for s, dim in stA["dims1"].items():
        if stB["dims1"][s] == dim and dim is not None:
            n_unch_dims += 1
            mov = moving_lines(net, net_x, s)
            olds, news = regions(net, net_x, pd, pd_x, "dims1", s, None)
            n_unch_dims_pass += adjacent(olds, news, mov)

print(f"clean crossings: {n_runs}")
print(f"changed entries: {n_changed}, pass {n_changed_pass}/{n_changed}")
print(f"  (README/debug_conf6 claim: 6147/6147)")
print(f"moving-line POSITIONS per changed entry: {dict(pos_hist)}")
print(f"moving-line distinct NORMALS per changed entry: {dict(geo_hist)}")
print(f"changed entries by parent kind: {dict(parent_kind)}")
print(f"pass carried by: {dict(carried)}")
print(f"CIRCULARITY: deep_path-derived != closed-form moving sets: "
      f"{n_circ_mismatch}/{n_changed}")
print(f"B-ONLY paths (changes missed by the 6147 census): {n_bonly}, "
      f"of which adjacent {n_bonly_pass}")
print(f"CONTROL unchanged path entries: pass {n_unch_paths_pass}"
      f"/{n_unch_paths} = {n_unch_paths_pass/max(1,n_unch_paths):.4f}")
print(f"CONTROL unchanged dims1 entries:  pass {n_unch_dims_pass}"
      f"/{n_unch_dims} = {n_unch_dims_pass/max(1,n_unch_dims):.4f}")
print("changed-entry FAILS:", fails[:10])
