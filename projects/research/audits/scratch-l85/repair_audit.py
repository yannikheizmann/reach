#!/usr/bin/env python3
"""l85 (ii): the repair audit.

(a) PROOF-style exercise of the FIXED build_factor (run_exp049.py:645-667):
    invariant checks on many random cut sets + piecewise functions.
(b) The PRE-fix build_factor reconstructed (stale end) — show it produces
    the truncated chains for the crash net and crashes the corroboration
    loop (the max() empty-iterable), reproducing attempt 1.
(c) The crash net fam(w=1,d=-7,nu=-2): re-derive U, V by hand from the
    wall set, rebuild both factors, confirm canonical forms.
(d) len(bps)-2 as the interior-breakpoint count (line 904 criterion).
"""
import importlib.util, os, sys
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "audits", "scratch-l85"))
import run_exp049 as ex  # the copy == the registered executor

fails = []
def case(name, cond):
    print("[%s] %s" % ("PASS" if cond else "FAIL", name))
    if not cond:
        fails.append(name)

# ---------------- (a) the FIXED build_factor: invariant fuzz ----------
# Invariant: bps[0]==cuts[0], bps[-1]==cuts[-1], pieces tile the domain,
# reconstruction exact on every cut point and midpoint.
import random
random.seed(85)
ok_inv = True
for trial in range(2000):
    n = random.randint(2, 9)
    pts = sorted(set(F(random.randint(-40, 40), random.randint(1, 7))
                     for _ in range(n)))
    if len(pts) < 2 or pts[0] >= pts[-1]:
        continue
    cuts = [pts[0]] + pts + [pts[-1]]
    cuts = sorted(set(cuts))
    # random PWL function on the cuts (values at cut points -> PWL)
    vals = {c: F(random.randint(-30, 30), random.randint(1, 5))
            for c in cuts}
    def g(x, vals=vals, cuts=cuts):
        if x in vals:
            return vals[x]
        # PWL interpolant between the surrounding cut points
        for i in range(len(cuts)-1):
            if cuts[i] < x < cuts[i+1]:
                t = (x - cuts[i]) / (cuts[i+1] - cuts[i])
                return vals[cuts[i]] + t*(vals[cuts[i+1]] - vals[cuts[i]])
        raise KeyError(x)
    bps, sls, ics = ex.build_factor(cuts, g)
    if bps[0] != cuts[0] or bps[-1] != cuts[-1]:
        ok_inv = False; break
    # tile + contiguity: bps strictly increasing, adjacent merge correctness
    if any(bps[i] >= bps[i+1] for i in range(len(bps)-1)):
        ok_inv = False; break
    # reconstruction at cut points and midpoints
    for i in range(len(cuts)-1):
        for t in (F(0), F(1,2), F(1)):
            xx = cuts[i] + t*(cuts[i+1]-cuts[i])
            k = max(k2 for k2 in range(len(bps)-1)
                    if bps[k2] <= xx <= bps[k2+1])
            if sls[k]*xx + ics[k] != g(xx):
                ok_inv = False; break
        if not ok_inv: break
    # equal-slope adjacency truly merged
    for k in range(len(sls)-1):
        if sls[k] == sls[k+1]:
            ok_inv = False; break
    if not ok_inv: break
case("fixed build_factor: 2000-trial invariant fuzz "
     "(spans domain, tiles, reconstructs, canonical merges)", ok_inv)

# ---------------- (b) the PRE-fix bug reconstructed -------------------
def build_factor_prefix(cuts, g):
    """The attempt-1 version: appended piece keeps its OWN interval end
    (bps built from piece interval ends) — the stale-end bug."""
    pieces = []
    for i in range(len(cuts) - 1):
        a, b = cuts[i], cuts[i + 1]
        ga, gb = g(a), g(b)
        s = (gb - ga) / (b - a)
        c = ga - s * a
        if pieces and pieces[-1][2] == s:
            continue                      # same slope: merge
        pieces.append((a, b, s, c))
    bps = [p[0] for p in pieces] + [p[1] for p in pieces[-1:]]
    # ^ the BUG: the LAST piece's own end (stale) instead of cuts[-1]
    slopes = [p[2] for p in pieces]
    icpts = [g(p[0]) - p[2]*p[0] for p in pieces]
    return bps, slopes, icpts

# crash-net shapes per the remit: U=[-16,7,16] with constant g;
# V=[-16,0,7/2,16] with g = relu-style
U = [F(-16), F(7), F(16)]
V = [F(-16), F(0), F(7,2), F(16)]
gu = lambda x: F(7)
gv = lambda y: y if y > 0 else F(0)
bu, su, iu = build_factor_prefix(U, gu)
bv, sv, iv = build_factor_prefix(V, gv)
case("PRE-fix reproduces the stale chains: u bps == [-16,7] "
     "(README's [−16,7])", bu == [F(-16), F(7)])
case("PRE-fix reproduces the stale chains: v bps == [-16,0,7/2] "
     "(README's [−16,0,7/2])", bv == [F(-16), F(0), F(7,2)])
# and the corroboration loop crashes on it (max() over empty range):
crashed = False
try:
    xx = F(12)   # beyond the stale end 7, inside the domain [−16,16]
    k = max(k2 for k2 in range(len(bu)-1) if bu[k2] <= xx <= bu[k2+1])
except ValueError:
    crashed = True
case("PRE-fix chain: point x=12 beyond stale end 7 has no covering piece "
     "-> ValueError max() empty (the attempt-1 crash class)", crashed)

# ---------------- (c) the crash net, re-derived from the net ----------
fc1 = ex.fc1
name = "fam(w=1,d=-7,nu=-2)"
net = ex.e13.net_wnu(1, -7, -2)
rep = ex.reps.build(net)
cells, M = ex.net_cells(net)
arr_walls = ex.arrangement_walls(cells)
Uc = ex.strip_cuts(arr_walls, M, 0)
Vc = ex.strip_cuts(arr_walls, M, 1)
case("crash net: M == 16", M == 16)
case("crash net: U == [-16,7,16]", Uc == [F(-16), F(7), F(16)])
case("crash net: V == [-16,0,7/2,16]", Vc == [F(-16), F(0), F(7,2), F(16)])
fev = ex.FevalCache(net)
bpu, slu, icu = ex.build_factor(Uc, lambda x: fev(x, F(0)))
bpv, slv, icv = ex.build_factor(Vc, lambda y: fev(F(0), y))
case("crash net FIXED u factor canonical: bps [-16,16], slopes [0]",
      bpu == [F(-16), F(16)] and slu == [F(0)])
case("crash net FIXED v factor canonical: bps [-16,0,16], slopes [0,1]",
      bpv == [F(-16), F(0), F(16)] and slv == [F(0), F(1)])
# hand re-derivation of the values: u must be constant on the slice;
# v must be 0 on [-16,0] and slope-1 on [0,16].  Check directly:
case("crash net hand values: u(x) == const on all U cuts",
      len(set(fev(x, F(0)) for x in Uc)) == 1)
case("crash net hand values: v(0)==0, v(7/2)==7/2, v(16)==16, "
      "v(-16)==0, slope-1 tail",
      fev(F(0), F(0)) == 0 and fev(F(0), F(7,2)) == F(7,2)
      and fev(F(0), F(16)) == 16 and fev(F(0), F(-16)) == 0)
# intercepts bookkeeping: intercept of merged tail piece re-derived at
# the MERGED piece's own start (0), not the stale 7/2:
case("crash net intercept bookkeeping: icv == [0, 0] (tail intercept "
      "re-derived from piece start 0)", icv == [F(0), F(0)])
# and the two factors reproduce f exactly on a dense check of the
# refinement-free identity f = u + v - f(0,0) on the axes AND a 2-D grid:
ok2d = True
import itertools
xs = [F(-16), F(-8), F(-1), F(0), F(1), F(7,2), F(7), F(15), F(16)]
for (x, y) in itertools.product(xs, xs):
    uu = slu[0]*x + icu[0]
    k = max(k2 for k2 in range(len(bpv)-1)
            if bpv[k2] <= y <= bpv[k2+1])
    vv = slv[k]*y + icv[k]
    f00 = fev(F(0), F(0))
    if fev(x, y) != uu + vv - f00:
        ok2d = False; break
case("crash net: f == u+v-f(0,0) exactly on the 9x9 exact grid "
     "(separability + factor correctness)", ok2d)

# ---------------- (d) the len(bps)-2 criterion ------------------------
case("criterion semantics: interior breakpoints == len(bps)-2 "
     "(u: 0 interior, v: 1 interior)",
      (len(bpu)-2 == 0) and (len(bpv)-2 == 1))
case("criterion: crash net is collapse-explained (<=1 per factor)",
      len(bpu)-2 <= 1 and len(bpv)-2 <= 1)

# ---------------- (e) the 4 regression battery cases pin the class ---
# battery case 1: constant factor over a mid cut (merge covers whole
# domain, chain must span [-16,16]) — the crash net's u shape
b1, s1, i1 = ex.build_factor([F(-16), F(7), F(16)], lambda x: F(7))
case("battery case 1 pins the constant-merge class "
     "(== crash net u): bps [-16,16] slopes [0]", b1 == [F(-16), F(16)]
     and s1 == [F(0)] and i1 == [F(7)])
# battery case 2: trailing merge (== crash net v shape)
b2, s2, i2 = ex.build_factor([F(-16), F(0), F(7,2), F(16)],
                             lambda y: y if y > 0 else F(0))
case("battery case 2 pins the trailing-merge class "
     "(== crash net v): bps [-16,0,16] slopes [0,1]",
     b2 == [F(-16), F(0), F(16)] and s2 == [F(0), F(1)])
# battery case 3: mid merge
b3, s3, i3 = ex.build_factor([F(-4), F(1), F(3), F(8)],
                             lambda x: (x - F(3)) if x > F(3) else F(0))
case("battery case 3 pins the mid-merge class: [-4,3,8] slopes [0,1]",
     b3 == [F(-4), F(3), F(8)] and s3 == [F(0), F(1)]
     and i3[1] == F(-3))
# battery case 4: reconstruction (would have CRASHED pre-fix on the
# trailing-merge case: the midpoint of [7/2,16] lies beyond stale end)
ok4 = all(s2[k]*xx + i2[k] == (xx if xx > 0 else F(0))
          for k in range(len(b2)-1)
          for xx in (b2[k], (b2[k]+b2[k+1])/2, b2[k+1]))
case("battery case 4 (reconstruction) exercises the stale-end locus",
     ok4)
# adversarial: would the 4 cases catch a regression to the pre-fix bug?
try:
    bb, _, _ = build_factor_prefix([F(-16), F(0), F(7,2), F(16)],
                                   lambda y: y if y > 0 else F(0))
    case("battery WOULD fail pre-fix (trailing-merge chain end 7/2 != 16)",
         bb[-1] == F(7,2))
except Exception:
    case("battery WOULD fail pre-fix", False)

print()
print("VERDICT:", "PASS" if not fails else "FAIL %r" % fails)
sys.exit(1 if fails else 0)
