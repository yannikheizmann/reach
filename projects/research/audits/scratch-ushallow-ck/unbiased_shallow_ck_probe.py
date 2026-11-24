"""H008 theoretical note verification v3 — the frozen census convention
APPLIED CORRECTLY (corner cuts first; midpoints of OPEN subsegments,
which provably never lie on another wall for line arrangements).
Prediction: 3 walls, all CK-const, jumps = c_i*w_i:
  H1 (1,0,0) -> ( 1, 0);  H2 (0,1,0) -> ( 0,-1);  H3 (1,2,0) -> ( 2, 4)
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

W1 = [[F(1), F(0)], [F(0), F(1)], [F(1), F(2)]]
b1 = [F(0), F(0), F(0)]
W2 = [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]]
b2 = [F(0), F(0), F(0)]
outw = [F(1), F(-1), F(2)]
net = rp.Net([2, 3, 3, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])

LO, HI = F(-2), F(2)
rep = reps.build(net)["region"]
walls = rep["walls"]

def grad_at(x):
    pi = 0
    for (a1, a2, c) in walls:
        v = a1*x[0] + a2*x[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    tbl = rep["table"]
    if pi not in tbl: return None
    ((t0, t1), tb) = rep["terms"][tbl[pi]]
    return (t0, t1)

predicted = {(F(1), F(0), F(0)): (F(1), F(0)),
             (F(0), F(1), F(0)): (F(0), F(-1)),
             (F(1), F(2), F(0)): (F(2), F(4))}
all_ok = True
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
    p, q = pts[0], pts[1]
    # corner cuts (the frozen convention)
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
    jumps = []
    for (ta, tb2) in segs:
        tm = (ta+tb2)/2
        mx = p[0]+(q[0]-p[0])*tm; my = p[1]+(q[1]-p[1])*tm
        g1 = grad_at((mx+off*a, my+off*b))
        g2 = grad_at((mx-off*a, my-off*b))
        jumps.append(None if (g1 is None or g2 is None)
                     else (g1[0]-g2[0], g1[1]-g2[1]))
    vals = [j for j in jumps if j is not None]
    pred = predicted[(a, b, c)]
    ok = (len(vals) == len(segs) and all(j == pred for j in vals))
    if not ok: all_ok = False
    print("wall %s segs=%d jumps=%s predicted=%s -> %s"
          % (w, len(segs),
             [(str(x), str(y)) for (x, y) in vals],
             (str(pred[0]), str(pred[1])),
             "MATCH" if ok else "MISMATCH"))
print("UNBIASED-SHALLOW UNIVERSAL-CK CONFIRMED:", all_ok)
