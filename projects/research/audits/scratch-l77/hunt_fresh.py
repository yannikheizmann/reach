#!/usr/bin/env python3
# λ77 item (vii): FRESH-UNIVERSE FALSIFIER HUNT.
# New seed family 1000k+91037 (disjoint from 1000k+7, 1000k+70007,
# 1000k+80009); 60 (w,nu) pairs; pairs asserted disjoint from exp-040's
# 40 recorded pairs, exp-029's fam pairs, exp-030's 16 combos.
# A falsifier (changed entry whose old and new regions avoid every
# closed-form moving line) = SUCCESS (F-40.1 refuted).
import importlib.util, json, os, time
from collections import Counter, defaultdict
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
EXP029 = os.path.join(ROOT, "experiments/exp-029-terminal-sheaf-census")
E040 = os.path.join(ROOT, "experiments/exp-040-arrangement-confinement-closedform")
OUT = open(os.path.join(HERE, "hunt-output.txt"), "w", buffering=1)
def log(s): OUT.write(s + "\n")

spec = importlib.util.spec_from_file_location("run_exp029", EXP029 + "/run_exp029.py")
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

def lcg(seed):
    x = seed
    while True:
        x = (1664525*x + 1013904223) % (2**32); yield x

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
e040 = json.load(open(E040 + "/results-e040.json"))
pairs040 = {(F(r["w"]), F(r["nu"])) for r in e040["clean_records"]}
log(f"recorded universes: fam {len(fam)}, combos30 {len(combos30)}, exp-040 pairs {len(pairs040)}")

members = []
for k in range(1, 61):
    g = lcg(1000*k + 91037)
    def v(): return F(next(g)%25 - 12, 6)
    def nz():
        x = v()
        while x == 0: x = v()
        return x
    w, nu = nz(), nz()
    while (w,nu) in fam or (w,nu) in combos30 or (w,nu) in pairs040:
        log(f"k={k}: redraw collision ({w},{nu})")
        w, nu = nz(), nz()
    walls = predicted_walls(w, nu)
    bounds = [walls[0]-6] + walls + [walls[-1]+6]
    for i in range(len(bounds)-1):
        members.append((k, w, nu, (bounds[i]+bounds[i+1])/2, walls))
allpairs = set((m[1], m[2]) for m in members)
assert not (allpairs & (fam | combos30 | pairs040)), "DISJOINTNESS FAIL"
log(f"fresh hunt universe: {len(members)} members over {len(allpairs)} NEW pairs (seeds 1000k+91037)")

def adjacent(olds, news, mov):
    for c in (olds, news):
        if c and any(R.touches(c, l) for l in mov):
            return True
    return False

t0 = time.time()
clean = boundary = 0
tot = passed = 0
falsifiers = []
for (k, w, nu, d, walls) in members:
    dmin = min(abs(d-x) for x in walls)
    xstar = max(x for x in walls if abs(d-x) == dmin)
    dcross = d + (1 if xstar > d else -1)*2*dmin
    in_int = [x for x in walls if min(d,dcross) < x < max(d,dcross)]
    if len(in_int) != 1 or dcross in walls:
        boundary += 1
        continue
    clean += 1
    net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dcross, nu)
    pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)
    stA = {"dims1": pd["dims1"], "paths": {kk: v["dim"] for kk, v in pd["paths"].items()}}
    stA["fd"] = {kk for kk, dim in stA["paths"].items() if stA["dims1"][kk[0]] == 2 and dim == 2}
    stB = {"dims1": pd_x["dims1"], "paths": {kk: v["dim"] for kk, v in pd_x["paths"].items()}}
    stB["fd"] = {kk for kk, dim in stB["paths"].items() if stB["dims1"][kk[0]] == 2 and dim == 2}
    entries = [("dims1", s, None) for s in stA["dims1"]
               if stA["dims1"][s] != stB["dims1"].get(s)]
    entries += [("path", s, t) for (s, t) in stA["paths"]
                if stA["paths"][(s,t)] != stB["paths"].get((s,t))]
    entries += [("bonly", s, t) for (s, t) in stB["paths"] if (s,t) not in stA["paths"]]
    entries += [("fd", s, t) for (s, t) in set(stA["fd"]) ^ set(stB["fd"])]
    for (kind, s, t) in entries:
        tot += 1
        if kind == "dims1":
            olds = R.e2b.unit_cons_from_state(R.tropics.net_sigma1(net), s) + R.BBOX
            news = R.e2b.unit_cons_from_state(R.tropics.net_sigma1(net_x), s) + R.BBOX
        else:
            if kind == "bonly":
                olds, news = None, R.joint_cons(net_x, s, t, pd_x)
            else:
                olds, news = R.joint_cons(net, s, t, pd), R.joint_cons(net_x, s, t, pd_x)
                if kind == "path" and (s, t) not in stB["paths"]:
                    news = None
        mov = closed_moving(net, net_x, s)
        ok = adjacent(olds, news, mov)
        passed += ok
        if not ok:
            falsifiers.append({"k": k, "w": str(w), "nu": str(nu), "d": str(d),
                               "dcross": str(dcross), "kind": kind, "s": list(s),
                               "t": list(t) if t else None,
                               "moving": [str(l) for l in mov]})
    if clean % 25 == 0:
        log(f"  ... {clean} clean ({time.time()-t0:.0f}s, falsifiers {len(falsifiers)})")

log("")
log(f"HUNT RESULT: clean {clean}, boundary {boundary}")
log(f"changed entries {tot}, pass {passed}, FALSIFIERS {len(falsifiers)}")
if falsifiers:
    log("*** F-40.1 REFUTED — falsifier exhibits: ***")
    for f in falsifiers[:10]:
        log(json.dumps(f))
else:
    log("no falsifier found — the law SURVIVES this fresh universe (F-40.1 not refuted here)")
log(f"elapsed {time.time()-t0:.0f}s")
