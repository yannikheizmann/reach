#!/usr/bin/env python3
# λ77: nature of the 316 closed⊇deep superset lines (remit item v).
import importlib.util, json, os
from collections import Counter, defaultdict
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
EXP029 = os.path.join(ROOT, "experiments/exp-029-terminal-sheaf-census")
spec = importlib.util.spec_from_file_location(
    "run_exp029", EXP029 + "/run_exp029.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

def closed_moving(net, net_x, s):
    cand = []
    for n in (net, net_x):
        (W0, b0) = n.layers[0]
        W1 = n.layers[1][0]
        cand.append((W0[0][0], F(0), b0[0]))
        for i in range(len(W1)):
            cand.append((sum(W1[i][j]*s[j]*W0[j][0] for j in range(2)),
                         sum(W1[i][j]*s[j]*W0[j][1] for j in range(2)),
                         sum(W1[i][j]*s[j]*b0[j] for j in range(2))))
    by_norm = defaultdict(set)
    for l in cand: by_norm[l[:2]].add(l[2])
    return sorted(set(l for l in cand if any(o != l[2] for o in by_norm[l[:2]])))

def deep_moving(net, net_x, s):
    cand = []
    for n in (net, net_x):
        cand.append((n.layers[0][0][0][0], F(0), n.layers[0][1][0]))
        p = R.deep_path_data(n)
        if (p["key1"], s) in p["levels"][0]["trans"]:
            k2 = p["levels"][0]["trans"][(p["key1"], s)]
            M, v = p["levels"][1]["sigmas"][k2]
            for row, b in zip(M, v):
                cand.append((row[0], row[1], b))
    by_norm = defaultdict(set)
    for l in cand: by_norm[l[:2]].add(l[2])
    return sorted(set(l for l in cand if any(o != l[2] for o in by_norm[l[:2]])))

def lcg(seed):
    x = seed
    while True:
        x = (1664525*x+1013904223) % (2**32); yield x
def predicted_walls(w, nu):
    ws = {2*abs(w), -2*abs(w)}
    if nu > 0: ws.add(2*nu + 2*abs(w))
    return sorted(ws)
res29 = json.load(open(EXP029 + "/results-e029.json"))
fam = set()
for r in res29["records"]:
    m = r["member"]
    if m.startswith("fam"):
        p = [q.strip() for q in m.strip("fam()").split(",")]
        fam.add((F(p[0].split("=")[1]), F(p[2].split("=")[1])))
combos30 = {(w,nu) for w in [F(3),F(1,2),F(-1,2),F(-3)] for nu in [F(1,3),F(3),F(4),F(-1,3)]}
members = []
for k in range(1, 41):
    g = lcg(1000*k+80009)
    def v(): return F(next(g)%25-12, 6)
    def nz():
        x = v()
        while x == 0: x = v()
        return x
    w, nu = nz(), nz()
    while (w,nu) in fam or (w,nu) in combos30:
        w, nu = nz(), nz()
    walls = predicted_walls(w, nu)
    bounds = [walls[0]-6] + walls + [walls[-1]+6]
    for i in range(len(bounds)-1):
        members.append((k, w, nu, (bounds[i]+bounds[i+1])/2, walls))

extra_kind = Counter()
extra_parent_trans = Counter()
n_mismatch = 0
for (k, w, nu, d, walls) in members:
    dmin = min(abs(d-x) for x in walls)
    xstar = max(x for x in walls if abs(d-x) == dmin)
    dcross = d + (1 if xstar > d else -1)*2*dmin
    in_int = [x for x in walls if min(d,dcross) < x < max(d,dcross)]
    if len(in_int) != 1 or dcross in walls:
        continue
    net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dcross, nu)
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    stA = {"dims1": pd["dims1"], "paths": {kk: v["dim"] for kk, v in pd["paths"].items()}}
    stA["fd"] = {kk for kk, dim in stA["paths"].items() if stA["dims1"][kk[0]] == 2 and dim == 2}
    stB = {"dims1": pd_x["dims1"], "paths": {kk: v["dim"] for kk, v in pd_x["paths"].items()}}
    stB["fd"] = {kk for kk, dim in stB["paths"].items() if stB["dims1"][kk[0]] == 2 and dim == 2}
    parents = set()
    for s in stA["dims1"]:
        if stA["dims1"][s] != stB["dims1"].get(s): parents.add(s)
    for (s, t) in stA["paths"]:
        if stA["paths"][(s,t)] != stB["paths"].get((s,t)): parents.add(s)
    for (s, t) in stB["paths"]:
        if (s,t) not in stA["paths"]: parents.add(s)
    for s in parents:
        cm, dm = set(closed_moving(net, net_x, s)), set(deep_moving(net, net_x, s))
        if cm != dm:
            n_mismatch += 1
            extra = cm - dm
            for l in extra:
                extra_kind["u1" if l[1] == 0 else "zrow"] += 1
            # was the parent absent from the deep trans map?
            tin = ((pd["key1"], s) in pd["levels"][0]["trans"]) or \
                  ((pd_x["key1"], s) in pd_x["levels"][0]["trans"])
            extra_parent_trans["parent_in_trans" if tin else "parent_NOT_in_trans"] += 1
print("mismatched (record,parent) pairs:", n_mismatch)
print("extra-line kinds:", dict(extra_kind))
print("parent in deep trans map:", dict(extra_parent_trans))
