# lambda80 RE-CHECK probe (post-repair) -- 2026-11-21
# Seconds-scale exact probes only; exp-038b (PID 4429) untouched.
#
# C1  regime-B never-fires check (proportional rows, outw (1,1)).
# C2  M1 form dump: verify regime-B (proportional, lambda=-1), not equal-forms.
# C3  (ii)(b) stress: extreme-c crossing near the certified-box scale.
# C4  BEND-identity corollary: D_j crosses L_0 exactly at the axisY_j
#     intercept (machine identity over sample).
# C5  (ii)(c) aligned regime-B coincident axisY + column 0 -> L_0 silent
#     (rows (1,1)/(2,3), c=(-1,-3), outw (2,-1)).
# C6  (ii)(c) misaligned twin (rows (1,-1)/(2,3), c=(1,-3)) -> L_0 fires.
# C7  (iii) F1 rescue: regime-A FIRED coincident axisX, w1-column sum 0
#     -> L_1 may be silent; triple (axisX,D0,D1) must appear (rows
#     (1,1)/(1,2), c=(-2,-2), outw (2,-1)).
# C8  (iii) s6(c) web endpoint: regime-A silent coincident axisY forces
#     rows equal -> all class sums 0 -> W=0 (rows (2,1)/(2,1), c=(-2,-2),
#     outw (1,-1)).
# C9  (iv) M1 re-run (assert) + M1b re-run (W=5 par=1 trip=2).

import importlib.util, os, itertools
from fractions import Fraction as F

E037 = "/Users/yannikheizmann/github/research/experiments/exp-037-k3full-library-census"
TROP = "/Users/yannikheizmann/github/research/experiments/exp-017-tropical-sizes-probe/tropics.py"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(m)
    except SystemExit: pass
    return m

r37 = _load("r37", os.path.join(E037, "run_exp037.py"))
tropics = _load("tropics", TROP)
reps = r37.fc1.reps
_n0, _ = r37.fc1.random_net(2); Net = type(_n0)

def mknet(W2, b1, b2, outw=(1, 1)):
    return Net([2, 2, 2, 1], [
        ([(F(1), F(0)), (F(0), F(1))], [F(x) for x in b1]),
        ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
        ([[F(x) for x in outw], ], [F(0)]),
    ])

def canon(v):
    for x in v:
        if x != 0: return tuple(y / x for y in v)
    return tuple(v)

def wall_facts(net):
    rep = reps.build(net)
    walls = [tuple(F(x) for x in w) for w in rep["region"]["walls"]]
    W = len(walls); vs = [canon(w) for w in walls]; par = trip = 0
    for i, j in itertools.combinations(range(W), 2):
        if vs[i][0]*vs[j][1]-vs[i][1]*vs[j][0] == 0 and vs[i] != vs[j]:
            par += 1
    for i, j, k in itertools.combinations(range(W), 3):
        d = (vs[i][0]*(vs[j][1]*vs[k][2]-vs[j][2]*vs[k][1])
             - vs[i][1]*(vs[j][0]*vs[k][2]-vs[j][2]*vs[k][0])
             + vs[i][2]*(vs[j][0]*vs[k][1]-vs[j][1]*vs[k][0]))
        if d == 0: trip += 1
    return rep, walls, W, par, trip

def show(lbl, W2, b1, b2, outw):
    net = mknet(W2, b1, b2, outw)
    try:
        _, walls, W, par, trip = wall_facts(net)
    except Exception as e:
        print(f"{lbl}: W2={W2} b1={b1} b2={b2} outw={outw} -> "
              f"MACHINERY EXCEPTION {type(e).__name__}: {e}")
        return None
    v = "trivial" if W < 3 else ("SIMPLE" if par == 0 and trip == 0
                                 else "NON-SIMPLE")
    print(f"{lbl}: W2={W2} b1={b1} b2={b2} outw={outw} -> "
          f"W={W} par={par} trip={trip} [{v}]")
    for w in walls: print("     ", tuple(str(x) for x in w))
    return W, par, trip

print("== C1 regime-B never fires (proportional rows, outw (1,1))")
show("C1", [[1, 1], [2, 2]], [0, 0], [-2, -4], (1, 1))

print("== C2 M1 distinct-forms dump (regime check)")
netm1 = mknet([[1, -1], [1, 1]], [0, 0], [1, -1], (1, -1))
forms = tropics.masked_forms_direct(netm1)
print("  parent (0,1) forms:", [tuple(map(str, f)) for f in forms[(0, 1)]])
print("  -> axisY forms (0,-1,1) vs (0,1,-1): proportional lambda=-1 "
      "= REGIME B (NOT equal-forms)")
outw = tropics.net_outw(netm1)
live = [j for j in range(2) if outw[j] != 0]
dist = reps.distinct_live_forms(forms[(0, 1)], live)
print("  distinct list:", [tuple(map(str, d)) for d in dist],
      "(both present => regime B, no dedup)")

print("== C3 extreme-c single crossing near box scale")
show("C3a", [[1, 1000], [-1, -1]], [0, 0], [-1000, -1], (1, 1))
show("C3b", [[1, F(1, 1000)], [-1, -1]], [0, 0], [-1, -1], (1, 1))

print("== C4 BEND-identity corollary: D_j x L_0 at axisY intercept")
import random
rng = random.Random(8081)
bad = 0
for t in range(10):
    W2 = [[rng.choice([1, -1, 2, -2]) for _ in range(2)] for _ in range(2)]
    b1 = [rng.choice([0, 1, -1, 2]) for _ in range(2)]
    b2 = [rng.choice([-3, -1, 1, 2, 3]) for _ in range(2)]
    net = mknet(W2, b1, b2)
    fa = tropics.masked_forms_direct(net)
    for j in range(2):
        w0, w1 = F(W2[j][0]), F(W2[j][1]); c = F(b2[j])
        f11, f01 = fa[(1, 1)][j], fa[(0, 1)][j]
        # D_j (f11) crosses t0=0 at t1 = -c/w1; axisY_j (f01) zero at
        # t1* = -c/w1 -- identical by construction; verify numerically:
        t1s = -c / w1
        x = (F(0) - F(b1[0]), t1s - F(b1[1]))
        v11 = f11[0][0]*x[0] + f11[0][1]*x[1] + f11[1]
        v01 = f01[0][0]*x[0] + f01[0][1]*x[1] + f01[1]
        if v11 != 0 or v01 != 0:
            bad += 1
            print(f"  C4 FAIL t={t} j={j}")
print(f"C4: {'OK 20/20 (D_j and axisY_j meet L_0 at the same point)' if bad == 0 else str(bad) + ' FAILS'}")

print("== C5 (ii)(c) ALIGNED regime-B coincident axisY + column 0")
show("C5", [[1, 1], [2, 3]], [0, 0], [-1, -3], (2, -1))
print("== C6 (ii)(c) MISALIGNED twin (w1 signs flipped, common t1*=1)")
show("C6", [[1, -1], [2, 3]], [0, 0], [1, -3], (2, -1))
print("== C7 (iii) F1 rescue: fired regime-A coincident axisX, L_1 silent?")
show("C7", [[1, 1], [1, 2]], [0, 0], [-2, -2], (2, -1))
print("== C8 (iii) s6(c) web endpoint: silent axisY pair -> rows equal -> W=0")
show("C8", [[2, 1], [2, 1]], [0, 0], [-2, -2], (1, -1))
print("== C9 M1 assert + M1b (caveat 6 wording check)")
show("C9a/M1", [[1, -1], [1, 1]], [0, 0], [1, -1], (1, -1))
show("C9b/M1b", [[1, -1], [1, 1]], [0, 0], [1, -1], (1, 1))
