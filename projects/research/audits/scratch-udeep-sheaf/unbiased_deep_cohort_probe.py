"""H008 domain-characterization cohort probe (2026-11-20, ~1 min):
unbiased [2,3,3,1] LCG cohort (N=24), census per frozen convention.
Measures: do crease lines appear in wall lists (generic case), and
the CK/SHEAF/DEAD label distribution at depth-2 bias-free.
"""
import importlib.util, os
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

g = lcg(20261121)

def v():
    return F(next(g) % 5 - 2)

LO, HI = F(-2), F(2)

def census(net):
    rep = reps.build(net)["region"]
    walls = rep["walls"]
    def grad_at(x):
        pi = 0
        for (a1, a2, c) in walls:
            val = a1*x[0] + a2*x[1] + c
            pi = (pi << 1) | (1 if val >= 0 else 0)
        tbl = rep["table"]
        if pi not in tbl: return None
        ((t0, t1), tb) = rep["terms"][tbl[pi]]
        return (t0, t1)
    res = {"W": len(walls), "CK": 0, "SHEAF": 0, "DEAD": 0,
           "NOSEG": 0}
    for w in walls:
        (a, b, c) = w
        pts = []
        if b != 0:
            for x in (LO, HI):
                y = (-c - a*x)/b
                if LO <= y <= HI: pts.append((F(x), y))
        if a != 0:
            for y in (LO, HI):
                x = (-c - b*y)/a
                if LO <= x <= HI: pts.append((x, F(y)))
        if len(pts) < 2:
            res["NOSEG"] += 1
            continue
        p, q = pts[0], pts[1]
        cuts = []
        for w2 in walls:
            if w2 == w: continue
            (a2, b2_, c2) = w2
            det = a*b2_ - a2*b
            if det == 0: continue
            ix = (b*c2 - c*b2_)/det; iy = (c*a2 - a*c2)/det
            dx = q[0]-p[0]; dy = q[1]-p[1]
            if dx != 0: t = (ix - p[0])/dx
            elif dy != 0: t = (iy - p[1])/dy
            else: continue
            if 0 < t < 1: cuts.append(t)
        cuts.sort()
        segs = []
        prev = F(0)
        for tc in cuts + [F(1)]:
            if tc > prev: segs.append((prev, tc))
            prev = tc
        s_abs = abs(a)+abs(b); off = F(1, 512*s_abs)
        vals = []
        for (ta, tb2) in segs:
            if tb2 - ta < F(1, 64): continue
            tm = (ta+tb2)/2
            mx = p[0]+(q[0]-p[0])*tm; my = p[1]+(q[1]-p[1])*tm
            g1 = grad_at((mx+off*a, my+off*b))
            g2 = grad_at((mx-off*a, my-off*b))
            if g1 is None or g2 is None: continue
            vals.append((g1[0]-g2[0], g1[1]-g2[1]))
        if not vals: continue
        nz = [j for j in vals if j != (F(0), F(0))]
        if not nz: res["DEAD"] += 1
        elif all(j == vals[0] for j in vals): res["CK"] += 1
        else: res["SHEAF"] += 1
    return res

tot_w = tot_ck = tot_sh = tot_dead = 0
all_ck_nets = 0
skips = 0
N = 24
for n in range(N):
    W1 = [[v(), v()], [v(), v()], [v(), v()]]
    b1 = [F(0)] * 3
    W2 = [[v(), v(), v()], [v(), v(), v()], [v(), v(), v()]]
    b2 = [F(0)] * 3
    outw = [v(), v(), v()]
    net = rp.Net([2, 3, 3, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    try:
        r = census(net)
    except Exception as e:
        skips += 1
        print("net %d: SKIP %s" % (n, type(e).__name__))
        continue
    tot_w += r["W"]; tot_ck += r["CK"]
    tot_sh += r["SHEAF"]; tot_dead += r["DEAD"]
    if r["W"] > 0 and r["CK"] == r["W"]:
        all_ck_nets += 1
    print("net %2d: W=%2d CK=%2d SHEAF=%2d DEAD=%2d NOSEG=%d"
          % (n, r["W"], r["CK"], r["SHEAF"], r["DEAD"], r["NOSEG"]))
print()
print("cohort: %d nets, %d skips" % (N, skips))
print("walls total %d: CK %d (%.1f%%), SHEAF %d (%.1f%%), DEAD %d"
      % (tot_w, tot_ck, 100*tot_ck/max(tot_w,1), tot_sh,
         100*tot_sh/max(tot_w,1), tot_dead))
print("all-CK nets: %d / %d" % (all_ck_nets, N - skips))
print("DEPTH-2 BIAS-FREE: sheaf GENERIC" if tot_sh > tot_ck
      else "DEPTH-2 BIAS-FREE: CK dominant")
