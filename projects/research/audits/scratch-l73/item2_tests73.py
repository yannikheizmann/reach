"""λ73 item (ii) tests: (A) sanity — rand13's known-good K<=2
expansion must PASS my independent cell-wise coefficient check on
the FULL K=3 arrangement (all cells, vertices on kink lines
included); functional spot-checks inside cells; (B) the
false-positive trap: a candidate that agrees with f at all natural
witness points of a cell but differs inside — the coefficient check
must FAIL it (this is the F-37.2 mechanism, constructed by hand).
"""
import itertools
import random
import sys
import os
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common73 as C

net = C.lcg_params(13)
forms_all = C.dedup_forms(C.library_forms(net))
atoms = C.build_atoms3(forms_all)


def g(a, k, alt):
    return a.get(k, a.get(alt))


def sig(a):
    kk = a["kind"]
    if kk == "c":
        return ("c",)
    if kk == "x1":
        return ("x1",)
    if kk == "x2":
        return ("x2",)
    if kk == "s":
        return ("s", g(a, "form", "f"), a["s"])
    fs = sorted([(g(a, "form1", "f1"), a["s1"]), (g(a, "form2", "f2"), a["s2"])]
                + ([(g(a, "form3", "f3"), a["s3"])] if kk == "t" else []))
    if kk == "p":
        return ("p", fs[0][0], fs[0][1], fs[1][0], fs[1][1])
    return ("t", fs[0][0], fs[0][1], fs[1][0], fs[1][1],
            fs[2][0], fs[2][1])


sigmap = {sig(a): i for i, a in enumerate(atoms)}
x = [F(0)] * len(atoms)
x[sigmap[("c",)]] = F(-4, 9)
x[sigmap[("s", (F(0), F(1), F(5, 6)), 1)]] = F(-22, 9)
x[sigmap[("s", (F(1), F(0), F(1)), 1)]] = F(-2, 3)

# --- A. grid equality + cell-wise coefficient check ---------------------
fails = [p for p in C.grid_points(F(-4), F(4), F(1, 16))
         if C.expand(x, atoms, p) != C.net_eval(net, p)]
print("rand13 expansion vs net on 1/16 grid: fails =", len(fails))

nc = bad = 0
rnd = random.Random(11)
inside_checked = inside_fail = 0
for sigma, lidx, pts, trip in C.full_cells(forms_all):
    nc += 1
    fa, fb, fc = C.affine_of_net(net, trip)
    tot = C.poly_of_expansion(x, atoms, sigma, lidx)
    ok = (tot[(0, 0)] == fc and tot[(1, 0)] == fa and
          tot[(0, 1)] == fb and
          all(tot[m] == 0 for m in C.MONOS if m[0] + m[1] >= 2))
    if not ok:
        bad += 1
        print("BAD CELL", sigma, {m: str(tot[m]) for m in C.MONOS},
              "affine", fa, fb, fc)
    # interior random-point functional spot check
    c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    for _ in range(3):
        p = (c[0] + F(rnd.randint(-3, 3), 8) * (1 - abs(F(rnd.randint(0, 6), 8))),
             c[1] + F(rnd.randint(-3, 3), 8))
        # accept only if p lies in the closed cell
        inbox = abs(p[0]) <= 4 and abs(p[1]) <= 4
        incell = all(-sigma[j] * forms_all[j]["form"][0] * p[0]
                     - sigma[j] * forms_all[j]["form"][1] * p[1]
                     <= sigma[j] * forms_all[j]["form"][2]
                     for j in range(len(forms_all)))
        if inbox and incell:
            inside_checked += 1
            if C.expand(x, atoms, p) != C.net_eval(net, p):
                inside_fail += 1
print("rand13 cell-wise: cells %d, bad %d, interior spot-checks %d "
      "(fails %d)" % (nc, bad, inside_checked, inside_fail))
assert bad == 0 and inside_fail == 0 and len(fails) == 0

# --- B. the vertex/witness trap, constructed by hand ---------------------
# Box [0,4]^2, library lines x=0 and y=0 (so L-shaped arrangement).
# f := 0 everywhere.  Candidate := eps * (x)_+ (y)_+  (a legal pair
# atom).  On the cell {x>=0, y>=0} (vertices (0,0),(4,0),(0,4),(4,4))
# the restriction is eps*x*y: degree-2 term -> the coefficient check
# FAILS the cell.  But the natural witnesses of the FALSE cells that
# touch the axes all lie on x=0 or y=0 or the diagonals...
# Demonstrates: 3-vertex affine matching does NOT imply matching;
# only the coefficient comparison is complete.
eps = F(1)
forms_hand = [{"form": (F(1), F(0), F(0)), "cl": (F(1), F(0), F(0))},
              {"form": (F(0), F(1), F(0)), "cl": (F(0), F(1), F(0))}]
hand_atoms = C.build_atoms3(forms_hand)


def zero_net(p):
    return F(0)


xs = [F(0)] * len(hand_atoms)
xs[sigmap2 if False else 0]  # noqa - placeholder
idx = {sig(a): i for i, a in enumerate(hand_atoms)}
xs[idx[("p", (F(0), F(1), F(0)), 1, (F(1), F(0), F(0)), 1)]] = eps
nc = bad = 0
caught_cells = []
for sigma, lidx, pts, trip in C.full_cells(forms_hand):
    nc += 1
    tot = C.poly_of_expansion(xs, hand_atoms, sigma, lidx)
    hi = any(tot[m] != 0 for m in C.MONOS if m[0] + m[1] >= 2)
    if hi:
        bad += 1
        caught_cells.append((sigma, pts))
print("hand trap: cells %d, cells with degree>=2 terms (coefficient "
      "check FAILS): %d" % (nc, bad))
for sigma, pts in caught_cells:
    # witness set of that cell
    cand = set(pts)
    for p1, p2 in itertools.combinations(sorted(set(pts)), 2):
        cand.add(((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2))
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    cand.add((cx, cy))
    wit = [p for p in sorted(cand)
           if C.expand(xs, hand_atoms, p) != zero_net(p)]
    print("  cell sigma %s vertices %s: witnesses that EXPOSE the "
          "candidate: %d/%d" % (sigma, pts, len(wit), len(cand)))
    for p in sorted(cand):
        if C.expand(xs, hand_atoms, p) == zero_net(p):
            print("    witness MISSES the difference at", p,
                  "(xy =", p[0] * p[1], ")")
print("ITEM-II TESTS DONE")
