#!/usr/bin/env python3
"""H020 part-(b) DEFINITIONAL PROBE (orchestrator, first-hand,
seconds): net 2 wall 4 (the cohort's rank-1 coupon wall,
l_func = 1.0 of full 8.0) — compute the exact d under D-i and
D-ii for its deletion; if they diverge, the non-canonicity risk
is CONFIRMED and recorded at seed (a registered, legitimate
outcome; the pre-registered principled tie-break is the
zero-jump-stratum scope restriction).

Wall 4 = x = 5/3 (axis 1, t = y in [-4,4]), subsegments
[-4,2] (zero), [2,3] (zero), [3,4] (NONZERO, stored jump
(11/6, 0)) — a PARTIAL-EXTENT functional wall.

PRE-COMMITTED BARS (derived first-hand before this run; the
machine must confirm or refute each):
P1  stored subsegment structure reproduces (lines, extents,
    the single nonzero jump (11/6,0) on [3,4]).
P2  adjacent cells across [3,4]: patterns 0110000 / 0110100,
    pieces A_L = ((0,-55/18), 55/6), A_R = ((11/6,-55/18), 55/9);
    the jump affine A_R - A_L = (11/6)(x - 5/3), vanishing on
    the line (continuity), gradient jump (11/6, 0).
P3  the coarsened cell C (arrangement minus wall 4, cell
    containing (5/3, 7/2)) has its 5 vertices; f's vertex values
    (independent net_eval) are NOT affinely interpolable —
    D-ii ("affine re-interpolation at the coarsened complex's
    vertices") is NOT WELL-DEFINED: exact certificate = the
    candidate through the 3 left-part vertices fails the others.
P4  D-i (hinge-subtraction), global form f - (11/6)max(0, x-5/3),
    is continuous but NOT affine on C: it retains a PHANTOM KINK
    of magnitude exactly 11/6 across x = 5/3 on the ZERO-jump
    extent (e.g. y = 5/2), where f itself has none — so D-i
    does not define a function on the coarsened complex either.
    (The local/truncated form is discontinuous at the strip's
    side boundaries — recorded by argument, not run.)
P5  the coarsening CHOICE spread, exact: left-extension
    (g = A_L) gives d = (11/6)(max_x(C-right) - 5/3);
    right-extension (g = A_R) gives d = (11/6)(5/3 - min_x(C))
    = 187/18. The spread quantifies the non-canonicity.
VERDICT: divergence confirmed ⟹ record at seed with the
pre-registered tie-break (restrict to the zero-jump stratum,
where part (a) certified d = 0 exactly).
"""
import importlib.util
import itertools
import os
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fg2 = _load("fg2", os.path.join(
    R, "experiments", "exp-041-fg2-jumpvector-skeleton", "run_fg2.py"))
fc1, reps = fg2.fc1, fg2.reps
M = F(4)
BOX = [(F(1), F(0), M), (F(-1), F(0), M), (F(0), F(1), M),
       (F(0), F(-1), M)]

fails = []


def bar(tag, ok, detail=""):
    print(f"P{tag}  {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


net, _ = fc1.random_net(2)
region = reps.build(net)["region"]
walls = [tuple(F(v) for v in w) for w in region["walls"]]
net_eval = fg2.reps.net_eval if hasattr(fg2.reps, "net_eval") \
    else None
if net_eval is None:
    # reps module net_eval location (exp-018 stack)
    net_eval = fg2.fc1.reps.net_eval

W4 = walls[4]
strip_mid = (F(5, 3), F(7, 2))

# ---- P1: stored structure ----
import json
rr = json.load(open(os.path.join(
    R, "experiments", "exp-041-fg2-jumpvector-skeleton",
    "results-net2.json")))
w4s = rr["ground"]["walls"][4]
segs = [(F(s["u"]), F(s["v"]), s["any_nonzero"])
        for s in w4s["subsegments"]]
nz = [s for s in segs if s[2]]
bar("1", W4 == (F(1), F(0), F(-5, 3)) and len(segs) == 3
    and len(nz) == 1 and nz[0][0] == F(3) and nz[0][1] == F(4)
    and [tuple(F(v) for v in x["jumps"][0])
         for x in w4s["subsegments"] if x["any_nonzero"]]
    == [(F(11, 6), F(0))],
    f"wall4 {W4}; subsegs {[(str(a), str(b), c) for a, b, c in segs]}; "
    f"nonzero jump {[x['jumps'][0] for x in w4s['subsegments'] if x['any_nonzero']]}")

# ---- P2: adjacent cells across [3,4] ----
tbl, terms = region["table"], region["terms"]


def pattern_at(p, wall_list, skip=None):
    pi = 0
    for wj, (a, b, c) in enumerate(wall_list):
        if skip is not None and wj == skip:
            pi = (pi << 1)
            continue
        v = a * p[0] + b * p[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    return pi


pL = pattern_at(strip_mid, walls, skip=None) & ~(1 << (len(walls) - 1 - 4))
# explicit: build patterns by hand
bits = []
for wj, (a, b, c) in enumerate(walls):
    if wj == 4:
        bits.append(None)
        continue
    v = a * strip_mid[0] + b * strip_mid[1] + c
    bits.append(1 if v >= 0 else 0)
piL = piR = 0
for wj in range(len(walls)):
    b = 0 if wj == 4 else bits[wj]
    piL = (piL << 1) | b
    piR = (piR << 1) | (1 if wj == 4 else b)
AL = terms[tbl[piL]]
AR = terms[tbl[piR]]
alpha = AR[0][0] - AL[0][0]
bar("2", piL == 0b0110000 and piR == 0b0110100
    and AL == ((F(0), F(-55, 18)), F(55, 6))
    and AR == ((F(11, 6), F(-55, 18)), F(55, 9))
    and alpha == F(11, 6)
    and (AR[1] - AL[1]) + alpha * F(5, 3) == F(0)
    and (AR[0][1] - AL[0][1]) == F(0),
    f"piL={piL:07b} piR={piR:07b} A_L={AL} A_R={AR} alpha={alpha}; "
    f"jump affine (11/6)(x-5/3) vanishes on the line: "
    f"{(AR[1] - AL[1]) + alpha * F(5, 3) == F(0)}")

# ---- P3: coarsened cell C + vertex interpolability ----
reduced = [w for wj, w in enumerate(walls) if wj != 4]


def cell_vertices(lines, combo):
    cons = []
    for (a, b, c), s in zip(lines, combo):
        cons.append((a, b, c) if s else (-a, -b, -c))
    cons = cons + BOX
    pts = []
    for i in range(len(cons)):
        for j in range(i + 1, len(cons)):
            (A1, B1_, C1), (A2, B2_, C2) = cons[i], cons[j]
            det = A1 * B2_ - A2 * B1_
            if det == 0:
                continue
            x = ((-C1) * B2_ - B1_ * (-C2)) / det
            y = (A1 * (-C2) - (-C1) * A2) / det
            if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
                pts.append((x, y))
    return list(dict.fromkeys(pts))


# C = the reduced-arrangement cell containing strip_mid: find its
# combo from the reduced walls' signs at strip_mid
combo_C = tuple(
    1 if (a * strip_mid[0] + b * strip_mid[1] + c) >= 0
    else 0 for (a, b, c) in reduced)
Cverts = cell_vertices(reduced, combo_C)
Cverts.sort()
expect_C = sorted([(F(-4), F(3)), (F(5, 3), F(3)),
                   (F(395, 174), F(195, 58)),
                   (F(73, 33), F(4)), (F(-4), F(4))])
bar("3a", Cverts == expect_C,
    f"C vertices {[(str(x), str(y)) for x, y in Cverts]}")

vals = [(v, net_eval(net, v)) for v in Cverts]
# affine interpolability of the 5 vertex values: exact consistency
rows5 = [([F(1), x, y], val) for ((x, y), val) in vals]
mat = [r[0] + [r[1]] for r in rows5]
nr = len(mat)
rk, col = 0, 0
while rk < nr and col < 3:
    piv = next((r for r in range(rk, nr) if mat[r][col] != 0), None)
    if piv is None:
        col += 1
        continue
    mat[rk], mat[piv] = mat[piv], mat[rk]
    pv = mat[rk][col]
    for r2 in range(nr):
        if r2 != rk and mat[r2][col] != 0:
            fc = mat[r2][col] / pv
            for cc in range(col, 4):
                mat[r2][cc] -= fc * mat[rk][cc]
    rk += 1
    col += 1
incompat = any(all(v == 0 for v in row[:3]) and row[3] != 0
               for row in mat)
bar("3b", incompat,
    "D-ii NOT well-defined: no affine function interpolates f at "
    "C's 5 vertices (exact rank certificate); vertex values "
    + str([(str(x), str(y), str(val)) for (x, y), val in vals]))

# ---- P4: phantom kink of the global hinge subtraction ----
def fD(x1, x2):
    return net_eval(net, (x1, x2)) - alpha * max(F(0), x1 - F(5, 3))


def local_grad(fn, x1c, x2c, off):
    pts = [(x1c, x2c), (x1c + off, x2c), (x1c, x2c + off)]
    vals3 = [fn(*p) for p in pts]
    return ((vals3[1] - vals3[0]) / off, (vals3[2] - vals3[0]) / off)


off = F(1, 64)
gy = F(5, 2)   # middle of the ZERO-jump extent [2,3]
gL_below = local_grad(fD, F(5, 3) - off, gy, off)
gL_above = local_grad(fD, F(5, 3) + off, gy, off)
jumpD = (gL_above[0] - gL_below[0], gL_above[1] - gL_below[1])
# f itself has zero jump there:
g0_below = local_grad(lambda a, b: net_eval(net, (a, b)),
                      F(5, 3) - off, gy, off)
g0_above = local_grad(lambda a, b: net_eval(net, (a, b)),
                      F(5, 3) + off, gy, off)
jump0 = (g0_above[0] - g0_below[0], g0_above[1] - g0_below[1])
bar("4", jump0 == (F(0), F(0)) and jumpD == (F(-11, 6), F(0)),
    f"f jump at y=5/2: {jump0} (zero, per the stored census); "
    f"f - (11/6)max(0,x-5/3) jump there: {jumpD} — phantom kink "
    f"magnitude 11/6: D-i not a function on the coarsened complex")

# ---- P5: extension-choice spread ----
max_x_right = max(x for (x, y) in Cverts if x > F(5, 3))
min_x_C = min(x for (x, y) in Cverts)
d_left = alpha * (max_x_right - F(5, 3))
d_right = alpha * (F(5, 3) - min_x_C)
bar("5", d_left == F(385, 348) and d_right == F(187, 18),
    f"left-extension d = (11/6)({max_x_right} - 5/3) = {d_left}; "
    f"right-extension d = (11/6)(5/3 - {min_x_C}) = {d_right}; "
    f"spread ratio = {d_right / d_left} "
    f"(>= 7.7x: the coarsening choice is not canonical)")

print()
if fails:
    print(f"DEFINITIONAL PROBE: BAR FAILURES {fails} — the "
          f"derivation needs re-examination before any record")
    raise SystemExit(1)
print("DEFINITIONAL PROBE VERDICT: NON-CANONICITY CONFIRMED AND "
      "QUANTIFIED — D-ii is not well-defined (no vertex-"
      "interpolating affine function on the coarsened pentagon), "
      "D-i (hinge subtraction) creates a phantom kink on the "
      "zero-jump extent, and the coarsening choice spans "
      f"d in [385/348, 187/18] (spread {d_right / d_left}). "
      "Recorded at seed with the pre-registered principled "
      "tie-break: restrict H020's filtration to the zero-jump "
      "stratum (part (a) certified d = 0 exactly there).")
