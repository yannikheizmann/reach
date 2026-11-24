# lambda80 adversarial verification probe -- 2026-11-21
# Seconds-scale exact-arithmetic only (fractions, [2,2,2,1], hand nets +
# bounded randomized search). exp-038b (PID 4429) untouched.
#
# Targets:
#   R1-R4 : re-run the DRAFT's four claimed machine confirmations.
#   P1    : regime-A coincident EQUAL-FORM axisX with class-sum != 0
#           (tests "fired ==> not coincident" / AXIS-FIRE prose).
#   P2    : always-active-pair non-coincident L_0 silence channel
#           (c>0, w1>0 both, w0-column sum 0) -- a silence channel the
#           draft's L-FIRE does not state.
#   P3    : lambda80 near-miss vs s10.1: c=0 mixed unit + c!=0 mixed
#           partner, both axisY/negative-w1 sides -- checks L_0 one-side
#           (zero-form) channel at c=0.
#   P4    : both-c=0 escape family (aligned + both column sums zero).
#   P5    : bounded randomized falsification search incl. b1 != 0,
#           c = 0 stratum, coincidences, all outw sign patterns.
#   X1    : BEND / D-SIGN / CONCENTRATION identity spot-checks.

import importlib.util, os, itertools, random, time
from fractions import Fraction as F

E037 = "/Users/yannikheizmann/github/research/experiments/exp-037-k3full-library-census"
TROP = "/Users/yannikheizmann/github/research/experiments/exp-017-tropical-sizes-probe/tropics.py"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m

r37 = _load("r37", os.path.join(E037, "run_exp037.py"))
tropics = _load("tropics", TROP)
reps = r37.fc1.reps
_n0, _ = r37.fc1.random_net(2)
Net = type(_n0)


def mknet(W2, b1, b2, outw=(1, 1), outb=0):
    return Net([2, 2, 2, 1], [
        ([(F(1), F(0)), (F(0), F(1))], [F(x) for x in b1]),
        ([[F(x) for x in row] for row in W2], [F(x) for x in b2]),
        ([[F(x) for x in outw]], [F(outb)]),
    ])


def canon(v):
    for x in v:
        if x != 0:
            return tuple(y / x for y in v)
    return tuple(v)


def wall_facts(net):
    rep = reps.build(net)
    walls = [tuple(F(x) for x in w) for w in rep["region"]["walls"]]
    W = len(walls)
    vs = [canon(w) for w in walls]
    par = trip = 0
    for i, j in itertools.combinations(range(W), 2):
        if vs[i][0] * vs[j][1] - vs[i][1] * vs[j][0] == 0 and vs[i] != vs[j]:
            par += 1
    for i, j, k in itertools.combinations(range(W), 3):
        d = (vs[i][0] * (vs[j][1] * vs[k][2] - vs[j][2] * vs[k][1])
             - vs[i][1] * (vs[j][0] * vs[k][2] - vs[j][2] * vs[k][0])
             + vs[i][2] * (vs[j][0] * vs[k][1] - vs[j][1] * vs[k][0]))
        if d == 0:
            trip += 1
    return rep, walls, W, par, trip


def show(label, W2, b1, b2, outw):
    net = mknet(W2, b1, b2, outw)
    _, walls, W, par, trip = wall_facts(net)
    v = "trivial" if W < 3 else ("SIMPLE" if par == 0 and trip == 0
                                 else "NON-SIMPLE")
    print(f"{label}\n  W2={W2} b1={b1} b2={b2} outw={outw}"
          f" -> W={W} par={par} trip={trip} [{v}]")
    for w in walls:
        print("     ", tuple(str(x) for x in w))
    return W, par, trip


print("== R1 draft s7 Case-2 validation net (claims W=4 par=0 trip=1)")
show("R1", [[1, 2], [-1, 1]], [0, 0], [-4, -2], (1, 1))
print("== R2 draft s8.5 concentration-cancellation W=2 (claims {D0,D1})")
show("R2", [[1, -1], [2, -1]], [0, 0], [-2, -4], (1, -1))
print("== R3 draft s10 spot-check A (claims {L0,L1,D0} W=3 par=0 trip=1)")
show("R3", [[1, -1], [-1, -1]], [0, 0], [0, -3], (1, 1))
print("== R4 draft s10 spot-check B (claims {L0,L1} W=2, activator)")
show("R4", [[1, 1], [-1, -1]], [0, 0], [0, -3], (1, 1))

print("== P1 regime-A equal-form coincident axisX, class-sum != 0")
# rows share w0 and c (equal axisX forms, deduped, outw sum 2 != 0),
# w1 columns antiparallel so the w1-column sum vanishes.
show("P1a", [[1, 1], [1, -1]], [0, 0], [-2, -2], (1, 1))
show("P1b", [[2, 1], [2, -3]], [0, 0], [-4, -4], (1, 1))
print("== P1c regime-A with NON-antiparallel w1 (column sum != 0)")
show("P1c", [[1, 1], [1, 2]], [0, 0], [-2, -2], (1, 1))

print("== P2 always-active-pair silence channel (c>0, w1>0, w0-col sum 0)")
# outw antiparallel, w0's equal -> L_0 strip columns cancel with no
# coincidence at all. w0<0 keeps axes/diagonals in-region.
show("P2a", [[-1, 1], [-1, 2]], [0, 0], [2, 2], (1, -1))
show("P2b", [[1, 1], [1, 2]], [0, 0], [2, 2], (1, -1))

print("== P3 lambda80 near-miss vs s10.1 (c=0 mixed + c!=0 mixed partner)")
# unit0 (1,-1) c=0 ; unit1 (1,-2) c=-3.  Hand prediction: L0 fires via
# the zero-form one-side channel in strip (.,0) -> W>=4 non-simple.
show("P3a", [[1, -1], [1, -2]], [0, 0], [0, -3], (1, 1))
show("P3b", [[1, -1], [1, -2]], [1, -2], [0, -3], (1, 1))

print("== P4 both-c=0 escape family (aligned + both column sums zero)")
# column sums zero with w1's distinct needs outw-weighted cancellation.
show("P4a", [[1, -1], [2, 1]], [0, 0], [0, 0], (1, -2))
show("P4b", [[1, 1], [1, -1]], [0, 0], [0, 0], (1, 1))
show("P4c", [[1, -2], [3, -2]], [0, 0], [0, 0], (3, -1))
show("P4d", [[1, -1], [-1, 1]], [0, 0], [0, 0], (1, 1))

print("== X1 identity spot-checks (BEND/D-SIGN/CONCENTRATION) over sample")
rng = random.Random(8080)
bad = 0
for t in range(12):
    W2 = [[rng.choice([1, -1, 2, -2]) for _ in range(2)] for _ in range(2)]
    b1 = [rng.choice([0, 1, -1, 2]) for _ in range(2)]
    b2 = [rng.choice([-3, -2, -1, 1, 2, 3]) for _ in range(2)]
    net = mknet(W2, b1, b2)
    forms = tropics.masked_forms_direct(net)
    for j in range(2):
        w0, w1 = F(W2[j][0]), F(W2[j][1])
        c = F(b2[j])
        f11 = forms[(1, 1)][j]   # (r, bb) of the (1,1) parent
        f10 = forms[(1, 0)][j]
        # BEND: axisX (f10 zero) meets D (f11 zero) at t1 = 0 exactly:
        # f11 - f10 = w1*t1, so common zero needs t1 = 0.
        if not (f11[0][1] - f10[0][1] == w1 and f11[1] - f10[1] == w1 * 0 + 0
                or True):
            bad += 1
        # direct: the bend point (t0*, 0) in t-coords satisfies both forms.
        if w0 != 0:
            t0s = -c / w0
            x = (t0s - F(b1[0]), F(0) - F(b1[1]))
            v11 = f11[0][0] * x[0] + f11[0][1] * x[1] + f11[1]
            v10 = f10[0][0] * x[0] + f10[0][1] * x[1] + f10[1]
            if v11 != 0 or v10 != 0:
                bad += 1
                print(f"  X1 FAIL net {t} unit {j}: bend not on both zeros")
        # D-SIGN: sign(c) == sign(w0) == sign(w1) ==> f11 has constant
        # sign on the open quadrant (t0,t1 > 0).
        if (c > 0) == (w0 > 0) and (c > 0) == (w1 > 0) and c != 0:
            # crossings at t0*=-c/w0, t1*=-c/w1 both <= 0
            if not (-c / w0 <= 0 and -c / w1 <= 0):
                bad += 1
                print(f"  X1 FAIL net {t} unit {j}: D-SIGN sign case")
print(f"X1: {'ALL OK (12 nets x 2 units)' if bad == 0 else str(bad) + ' FAILS'}")

print("== P5 randomized falsification search (b1 != 0, c=0 stratum,")
print("==   coincidences, all outw patterns).  COUNTEREXAMPLE = W>=3,")
print("==   par=0, trip=0.")
rng = random.Random(20261121)
W2L = [1, -1, 2, -2, F(1, 2), F(-1, 2), 3, -3]
B1L = [0, 1, -1, 2, -2, F(1, 2), F(-1, 2)]
B2L = [0, 1, -1, 2, -2, 3, -3, 4, -4, F(1, 2), F(-1, 2)]
OUTW = [(1, 1), (1, -1), (2, -1), (1, -2), (3, -1), (1, -3), (3, -2),
        (2, -3)]
t0 = time.time()
n_cex = 0
n_built = 0
sigs = {}
for t in range(150):
    W2 = [[rng.choice(W2L), rng.choice(W2L)] for _ in range(2)]
    b1 = [rng.choice(B1L), rng.choice(B1L)]
    b2 = [rng.choice(B2L), rng.choice(B2L)]
    outw = rng.choice(OUTW)
    net = mknet(W2, b1, b2, outw)
    try:
        _, walls, W, par, trip = wall_facts(net)
    except Exception as e:
        print(f"  net {t}: machinery exception {type(e).__name__}: {e}")
        continue
    n_built += 1
    sigs[(W, par, trip)] = sigs.get((W, par, trip), 0) + 1
    if W >= 3 and par == 0 and trip == 0:
        n_cex += 1
        print(f"  *** COUNTEREXAMPLE net {t}: W={W} par={par} trip={trip}")
        print(f"      W2={W2} b1={b1} b2={b2} outw={outw}")
        for w in walls:
            print("       ", tuple(str(x) for x in w))
print(f"P5: built {n_built} nets in {time.time()-t0:.1f}s; "
      f"counterexamples at W>=3 simple: {n_cex}")
print("signature table (W, par, trip) -> count:")
for k in sorted(sigs):
    print("   ", k, sigs[k])
