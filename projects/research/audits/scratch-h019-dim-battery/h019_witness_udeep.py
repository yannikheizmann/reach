#!/usr/bin/env python3
"""H019 part-(b) witness #2 (orchestrator, first-hand, seconds):
the H008 udeep-sheaf witness net EXPANDS over its concurrent-triple
arrangement with the flat component accounting for the ENTIRE
measured jump difference (0,-1) vs (0,+1) across x2=0.

The witness net (audits/scratch-udeep-sheaf/unbiased_deep_sheaf_probe.py,
H008 dated note 2): [2,3,3,1], W1 = [[1,0],[0,1],[1,2]],
b = 0 throughout, W2 = [[1,1,0],[0,1,1],[1,0,-1]], outw = [1,-2,1].
Wall arrangement (H008: reps.build returns ONLY the 3 first-layer
lines): A = {x1=0, x2=0, x1+2x2=0}, concurrent at the origin
(central arrangement, delta = 1).

FIRST-HAND DERIVATION (done BEFORE the run; bars pre-committed):
Declared flat-star generator (ties of all pairs of {0, x1, x1+2x2}
are exactly A): phi = max(0, x1, x1+2x2). phi's jump across x2=0 is
(0,2) on the x1>0 ray and (0,0) on the x1<0 ray. Near (±1, 0) only
|x2| (hinge d2) and phi kink across x2=0, so the expansion
  f = a + b.x1 + c.x2 + d1|x1| + d2|x2| + d3|x1+2x2| + beta.phi
forces, from H008's measured jumps (0,-1) at x1=-1 and (0,+1) at
x1=+1 (jump := grad(above) - grad(below)):
  x1=-1 ray: 2*d2          = -1   => d2 = -1/2
  x1=+1 ray: 2*d2 + 2*beta = +1   => beta = 1   (EXACTLY).

PRE-COMMITTED BARS (all must pass; any failure is recorded, not
retro-fitted):
B1  rep walls == exactly {(1,0,0), (0,1,0), (1,2,0)}.
B2  measured jumps across x2=0 re-derived first-hand from the net:
    (0,-1) at x1=-1, (0,+1) at x1=+1 (H008 l.386-399).
B3  basis-free check: f OUTSIDE span{1, x1, x2, |l_i|} (sheaf =>
    non-hinge; inconsistent overdetermined system).
B4  full 7-unknown expansion CONSISTENT with beta == 1 and
    d2 == -1/2 EXACTLY (the flat term = the entire measured jump
    difference, unit coefficient under the declared phi).
B5  independent verification: the solved expansion reproduces f at
    20 fresh exact rational points in the box (not constraint pts).
"""
import importlib.util
import os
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


fd27 = _load("fd27w", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps

W1 = [[F(1), F(0)], [F(0), F(1)], [F(1), F(2)]]
b1 = [F(0)] * 3
W2 = [[F(1), F(1), F(0)], [F(0), F(1), F(1)], [F(1), F(0), F(-1)]]
b2 = [F(0)] * 3
outw = [F(1), F(-2), F(1)]
net = rp.Net([2, 3, 3, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])

M = F(2)          # census box [-2,2]^2 (the probe's LO/HI)


def relu(z):
    return z if z > 0 else F(0)


def f(x1, x2):
    h1 = [relu(W1[i][0] * x1 + W1[i][1] * x2 + b1[i])
          for i in range(3)]
    h2 = [relu(sum(W2[i][j] * h1[j] for j in range(3)) + b2[i])
          for i in range(3)]
    return sum(outw[i] * h2[i] for i in range(3))


def phi(x1, x2):
    return max(F(0), x1, x1 + 2 * x2)


LINES = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1), F(2), F(0))]
BOX = [(F(1), F(0), M), (F(-1), F(0), M), (F(0), F(1), M),
       (F(0), F(-1), M)]

fails = []


def bar(tag, ok, detail=""):
    print(f"B{tag}  {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


# ---- B1: rep walls ----
rep = reps.build(net)["region"]
walls = sorted(tuple(w) for w in rep["walls"])
expect = sorted(LINES)
bar("1", walls == expect, f"rep walls {walls} == {expect}")

# ---- B2: measured jumps across x2=0, first-hand ----
def local_grad(x1c, x2c, off):
    """Exact affine piece through (x1c, x2c) via 3-point interp."""
    pts = [(x1c, x2c), (x1c + off, x2c), (x1c, x2c + off)]
    vals = [f(*p) for p in pts]
    b = (vals[1] - vals[0]) / off
    c = (vals[2] - vals[0]) / off
    return (b, c)


off = F(1, 8)
g_below_m1 = local_grad(F(-1), -off, off)
g_above_m1 = local_grad(F(-1), +off, off)
j_m1 = (g_above_m1[0] - g_below_m1[0], g_above_m1[1] - g_below_m1[1])
g_below_p1 = local_grad(F(1), -off, off)
g_above_p1 = local_grad(F(1), +off, off)
j_p1 = (g_above_p1[0] - g_below_p1[0], g_above_p1[1] - g_below_p1[1])
bar("2", j_m1 == (F(0), F(-1)) and j_p1 == (F(0), F(1)),
    f"jump(x1=-1) = {j_m1}, jump(x1=+1) = {j_p1} "
    f"(H008 measured (0,-1) / (0,+1))")

# ---- cell machinery (exact; Fractions throughout) ----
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


def full_cells(lines):
    out = []
    import itertools
    for combo in itertools.product((0, 1), repeat=len(lines)):
        pts = cell_vertices(lines, combo)
        full = False
        for a, b, c in itertools.combinations(pts, 3):
            if (b[0] - a[0]) * (c[1] - a[1]) - \
               (b[1] - a[1]) * (c[0] - a[0]) != 0:
                full = True
                break
        if full:
            cen = (sum(p[0] for p in pts) / len(pts),
                   sum(p[1] for p in pts) / len(pts))
            out.append(pts + [cen])
    return out


def rows_of(cells, with_phi):
    rows = []
    for pts in cells:
        for (qx, qy) in pts:
            basis = [F(1), qx, qy,
                     abs(qx), abs(qy), abs(qx + 2 * qy)]
            if with_phi:
                basis.append(phi(qx, qy))
            rows.append((basis, f(qx, qy)))
    return rows


def rref(rows, ncols):
    mat = [list(b) + [rhs] for b, rhs in rows]
    nr = len(mat)
    rk, col = 0, 0
    while rk < nr and col < ncols:
        piv = None
        for r in range(rk, nr):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for r in range(nr):
            if r != rk and mat[r][col] != 0:
                fc = mat[r][col] / pv
                for cc in range(col, ncols + 1):
                    mat[r][cc] -= fc * mat[rk][cc]
        rk += 1
        col += 1
    incons = any(all(v == 0 for v in row[:ncols])
                 and row[ncols] != 0 for row in mat)
    return mat, rk, incons


cells = full_cells(LINES)

# ---- B3: basis-free (outside hinge span) ----
rows6 = rows_of(cells, with_phi=False)
_, rk6, incons6 = rref(rows6, 6)
bar("3", (not incons6) is False,
    f"f OUTSIDE hinge span (consistent={not incons6}, rank {rk6})")

# ---- B4: full expansion, beta == 1, d2 == -1/2 ----
rows7 = rows_of(cells, with_phi=True)
mat, rk7, incons7 = rref(rows7, 7)
# unique solution: extract via back-substitution from RREF rows
sol = [None] * 7
for row in mat:
    nz = [i for i, v in enumerate(row[:7]) if v != 0]
    if len(nz) == 1 and sol[nz[0]] is None:
        sol[nz[0]] = row[7] / row[nz[0]]
beta, d2 = sol[6], sol[4]
bar("4", (not incons7) and rk7 == 7 and beta == 1 and d2 == F(-1, 2)
    and all(s is not None for s in sol),
    f"consistent={not incons7} rank={rk7} beta={beta} (bar 1) "
    f"d2={d2} (bar -1/2)")

# ---- B5: independent points ----
ok5 = True
bad5 = None
test_pts = [(F(i, 7) - 1, F(j, 9) - 1) for i in range(6)
            for j in range(6)][:20]
for (px, py) in test_pts:
    lhs = f(px, py)
    rhs = (sol[0] + sol[1] * px + sol[2] * py + sol[3] * abs(px)
           + sol[4] * abs(py) + sol[5] * abs(px + 2 * py)
           + sol[6] * phi(px, py))
    if lhs != rhs:
        ok5 = False
        bad5 = ((px, py), str(lhs), str(rhs))
        break
bar("5", ok5, "expansion reproduces f at 20 fresh exact points"
    + ("" if ok5 else f" — MISMATCH {bad5}"))

print()
if fails:
    print(f"WITNESS #2: FAILED BARS {fails} — recorded; the flat "
          f"expansion does NOT account for the measured sheaf "
          f"as claimed")
    raise SystemExit(1)
print("WITNESS #2: ALL BARS PASS — the udeep sheaf witness expands "
      "exactly over its concurrent triple with beta = 1 (declared "
      "phi = max(0, x1, x1+2x2)): the flat term IS the entire "
      "measured jump difference (0,-1) vs (0,+1), with the |x2| "
      "hinge carrying the constant part (d2 = -1/2).")
