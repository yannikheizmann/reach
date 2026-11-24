# CE-B sharp-bound construction-search probe -- 2026-11-21
# Grind-window seconds-scale probe (sanctioned concurrent light work; exp-038b
# keeps running -- one background compute job policy respected).
#
# QUESTION (preregistered in-session BEFORE running, pinned in
# ceb-sharp-bound-probe-2026-11-21.md): does the census architecture
# ([2,2,2,1], W1=I, outw nonzero, outb=0) realize a SIMPLE wall
# arrangement at W >= 3?  Predictions pinned per-net before each
# measurement (T1..T6); the 40-net search pins only aggregate laws:
#   (L-aggregate) W >= 3  ==>  non-simple (par > 0 or trip > 0)
#   (L-w1) W == 1 never occurs (b1=0 analysis; falsified at b1 != 0)
#   (L-bundle) per-unit wall counts in {0, 2, 3} for b2j != 0
#   (L-w2) W == 2  ==>  walls are exactly the two level-1 lines
#
# Machinery: verbatim reps.build (exp-018) via exp-037's frozen import
# chain; chirotope simplicity = (par == 0 and trip == 0) over the wall
# lines, same exact arithmetic as ceb-probe-chirotope-count.py.
#
# === DATED OUTCOME (2026-11-21) =========================================
# T1 always-active pair      : W=2 par=0 trip=0  SIMPLE  -- first
#     exhibited simple arrangement realized by the architecture ({x,y}).
# T2 mixed+dead (b1=0)       : W=3 par=0 trip=1  NON-SIMPLE, walls exactly
#     {y, axisX, D}, bend triple at (3,0) as predicted.
# T3 mixed+dead b1=(1,-2)    : W=3 par=0 trip=1  NON-SIMPLE, bundles
#     persist at b1 != 0, bend triple at (2,2) on the shifted y-wall.
# T4 mixed+always-active     : W=4 par=1 trip=1  NON-SIMPLE {x,y,axisX,D}.
# T5 mixed+mixed-cross       : W=6 par=2 trip=2  NON-SIMPLE -- exact census
#     W=6 signature.
# T6 same-sign+same-sign     : W=8 par=6 trip=6  NON-SIMPLE -- exact census
#     W=8-type signature (walls: 2 level-1 + 2x{axisX,axisY,D}).
# 40-net search (seed 20261121): ZERO simple nets at W >= 3 (law
#     L-aggregate: 40/40).  Signature table:
#     (1,0,0)x1 (2,0,0)x3 (3,0,1)x5 (4,1,1)x12 (5,1,2)x2 (5,2,2)x4
#     (6,2,2)x5 (6,2,3)x1 (6,3,2)x2 (6,3,3)x1 (6,4,3)x2 (7,4,4)x2
# FALSIFIED sub-laws (recorded as prominently as the tallies):
#   L-w1  FALSIFIED: net 21 realizes W=1 (single y-wall) via outw-column
#     cancellation: outw=(1,-1), W2 x0-columns both 2 => weighted column
#     sum 0 => x-wall gradient change cancels; y-column sum (0,1) != 0.
#   L-bundle FALSIFIED at b1 != 0: net 0 unit 0 contributes exactly 1
#     wall (its diagonal) via TWO channels: (i) region-gap hiding -- its
#     axisX zero x0=-3 lies left of the shifted region boundary x0=1;
#     (ii) coincident-line drop-out -- its axisY zero x1=2 coincides
#     with unit 1's axisY zero (b2 proportional to the y-column), the
#     combo flips two bits at once, the Hamming-1 (a)-event never fires,
#     and the coincident line never enters the wall set (pieces still
#     split; the pattern-table assert holds, so the region rep remains
#     self-consistent).  b2=0 degenerate nets (12, 35) also show count-1
#     (the known lambda76-B stratum; flagged, excluded from generic law).
# HEADLINE: non-simplicity at W >= 3 held in 46/46 probe nets plus all 28
#     census nets (banked earlier) -- across all four degeneracy channels.
#     The W >= 5 parallelism-class theorem is UNAFFECTED (set-deduped
#     walls make same-class walls automatically parallel-distinct).
# ========================================================================

import importlib.util, os, itertools, random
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


def unit_lines(net, j):
    forms_all = tropics.masked_forms_direct(net)
    out = set()
    for s, forms in forms_all.items():
        (r, bb) = forms[j]
        if r != (0, 0):
            out.add(canon((r[0], r[1], bb)))
    return out


level1_canon = lambda net: {
    canon((net.layers[0][0][i][0], net.layers[0][0][i][1], net.layers[0][1][i]))
    for i in range(2)}


if __name__ == "__main__":
    tests = [
        ("T1 always-active pair: predict W=2 {x,y} SIMPLE",
         mknet([[1, 1], [1, 1]], [0, 0], [5, 5])),
        ("T2 mixed+dead: predict W=3 {y,axisX,D} NON-SIMPLE bend triple (3,0)",
         mknet([[1, -1], [-1, -1]], [0, 0], [-3, -3])),
        ("T3 mixed+dead b1=(1,-2): predict W=3 NON-SIMPLE bundles persist",
         mknet([[1, -1], [-1, -1]], [1, -2], [-3, -3])),
        ("T4 mixed+always-active: predict W=4 {x,y,axisX,D} par>=1",
         mknet([[1, -1], [1, 1]], [0, 0], [-3, 5])),
        ("T5 mixed+mixed-cross: predict W=6 census W=6 signature par=2 trip=2",
         mknet([[1, -1], [1, -2]], [0, 0], [-3, 4])),
        ("T6 same-sign+same-sign: predict W=8 par=6 trip>=4",
         mknet([[1, 1], [1, 2]], [0, 0], [-5, -9])),
    ]
    for label, net in tests:
        _, walls, W, par, trip = wall_facts(net)
        v = "trivial" if W < 3 else ("SIMPLE" if par == 0 and trip == 0 else "NON-SIMPLE")
        print(f"{label}\n   -> W={W} par={par} trip={trip} [{v}]")
        for w in walls:
            print("     ", tuple(str(x) for x in w))

    print("\n==== construction search (40 nets, seed 20261121) ====")
    rng = random.Random(20261121)
    law_fail, sigs, degenerate = [], {}, []
    for t in range(40):
        W2 = [[rng.choice([1, -1, 2, -2]) for _ in range(2)] for _ in range(2)]
        b1 = [rng.choice([0, 1, -1, 2, -2]) for _ in range(2)]
        b2 = [rng.choice([-4, -3, -2, -1, 0, 1, 2, 3, 4]) for _ in range(2)]
        outw = (1, 1) if t % 3 else (1, -1)
        net = mknet(W2, b1, b2, outw)
        try:
            _, walls, W, par, trip = wall_facts(net)
        except Exception as e:
            print(f"net {t}: machinery exception {type(e).__name__}: {e}")
            continue
        wc = [canon(w) for w in walls]
        L1 = level1_canon(net)
        ucount = [sum(1 for w in wc if w in unit_lines(net, j) and w not in L1)
                  for j in range(2)]
        sig = (W, par, trip)
        sigs[sig] = sigs.get(sig, 0) + 1
        flags = []
        if W == 1:
            flags.append("W=1!!")
        if W >= 3 and par == 0 and trip == 0:
            flags.append("SIMPLE at W>=3!!")
        if W == 2 and set(wc) != L1:
            flags.append(f"W=2 not level-1 pair: {wc}")
        for j in range(2):
            if ucount[j] == 1:
                flags.append(f"unit {j} has 1 wall (b2={b2[j]})")
            if ucount[j] not in (0, 2, 3) and b2[j] != 0:
                flags.append(f"unit {j} count {ucount[j]} with b2={b2[j]}")
        if any(b == 0 for b in b2):
            degenerate.append((t, W, par, trip, ucount, b2))
        if flags:
            law_fail.append((t, flags, W, par, trip, ucount, b2, W2, b1))
            print(f"net {t}: FLAGS {flags}  W={W} par={par} trip={trip} "
                  f"unitwalls={ucount} b2={b2}")
    print("signature table (W, par, trip) -> count:")
    for k in sorted(sigs):
        print("   ", k, sigs[k])
    print(f"law failures: {len(law_fail)}; b2-zero degenerate nets recorded: {len(degenerate)}")
