#!/usr/bin/env python3
"""λ108 — machine verification of the minimax affine coarsening on
H020's frozen obstruction witness (net 2 wall 4) + the τ-curve over
net 2's walls + the quasi-uniqueness sharpness instance.

PROVENANCE (dated; copied, never imported across frozen boundaries):
- Net/rep load idiom, BOX, witness geometry, pattern_at,
  cell_vertices: copied 2026-11-21 from audits/scratch-h020-
  zeroseg-join/h020_definitional_probe.py (the frozen orchestrator
  probe of H020's dated 2026-11-21-night layer) with dated notes.
- Zero-subsegment join checks (J2/J3/J4 loop, wall parameterization
  seg_of_line convention): copied 2026-11-21 from
  audits/scratch-h020-zeroseg-join/h020_zero_jump_join.py (frozen).
- NEVER imports probe_l92.py (module-level execution would
  overwrite frozen probe data). Read-only on the repo except this
  directory; experiments/exp-042-h008-pocket-tilt and
  audits/lambda105-census-base-rate untouched.
- tropics.certified_box(net) returns (constraints, M) — the scalar
  M is SECOND (verified against exp-017 tropics.py l.277–330);
  recorded for provenance only: the witness geometry uses the
  frozen probe's box [−4,4]² (the exp-041 data box).

ARITHMETIC: exact Fractions ONLY; every stored int/line coefficient
is coerced with F() AT LOAD (int coefficients divided in Python
produce silent floats). No floats anywhere.

PRE-REGISTERED machine bars (report.md, frozen commits f0b115d +
c1814b0; hand predictions registered BEFORE this run):
  M1  machinery reproduction controls (frozen probe P1/P2/P3/P5
      facts: stored structure, A_L/A_R, pentagon, D-ii rank
      certificate, naive spread 385/348 vs 187/18).
  M2  refined-vertex set V(C) = 6 predicted points; f-values agree
      across BOTH engines (net_eval vs route_eval where routable);
      f(v5) = 0, f(v6) = −407/198.
  M3  LP optimum = predicted d = 6545/13092; argmin = predicted
      g* = (385/2182)x − (55/18)y + 122705/13092; argmin polytope
      P_d enumerates to a SINGLETON (unique argmin).
  M4  dual certificate: predicted nonneg weights on the extremal
      set, signed basis vectors summing to 0, exact.
  M5  extremal error pattern (+d, +d, −d, −d, +d, |e(v6)| < d).
  M6  fresh-point reproduction: sup over a fresh in-cell grid
      ≤ d, two engines agree on every fresh point; exact ratios
      vs the frozen naive endpoints (1091/493, 2182/105).
  M7  sharpness instance (triangle f = 1 − y/2 − |x|): d = 1/2,
      argmin polytope = the predicted SEGMENT {1/2 + βy,
      |β| ≤ 1/2} (non-uniqueness control behaves).
  M8  positive control: synthetic affine f → LP returns d = 0 and
      recovers f exactly (solver behaves on the trivial case).
  M9  τ-curve: per-wall classes (DEAD/CK-const/SHEAF, frozen
      exp-042 conventions) from stored exp-041 data; per-wall exact
      d_τ via per-merged-cell LPs; wall 4 d_τ = 6545/13092; DEAD
      walls (if any) d_τ = 0 with J2–J4 no-op verification; sampled
      jumps within a subsegment all equal (constant gradient jump).
  M10 zero-jump stratum: net 2's zero subsegments all J2–J4 clean
      → the τ = 0 endpoint d = 0 exactly.
All bars print PASS/FAIL; every FAIL is recorded, never retro-
fitted. Seconds-scale compute only.
"""
import importlib.util
import itertools
import json
import os
from fractions import Fraction as F
from itertools import combinations

R = "/Users/yannikheizmann/github/research"


def _load(name, path):
    # copied from the frozen definitional probe (2026-11-21), verbatim
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fg2 = _load("fg2", os.path.join(
    R, "experiments", "exp-041-fg2-jumpvector-skeleton", "run_fg2.py"))
fc1, reps = fg2.fc1, fg2.reps
M = F(4)
BOXLO, BOXHI = F(-4), F(4)
BOX = [(F(1), F(0), M), (F(-1), F(0), M), (F(0), F(1), M),
       (F(0), F(-1), M)]          # copied from the frozen probe

fails = []


def bar(tag, ok, detail=""):
    print(f"{tag}  {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


def allF(*xs):
    return all(isinstance(x, F) for x in xs)


# ---------------------------------------------------------------- nets --
net, _ = fc1.random_net(2)
rep = reps.build(net)
region = rep["region"]
walls = [tuple(F(v) for v in w) for w in region["walls"]]  # coerced AT LOAD
net_eval = fc1.reps.net_eval
route_eval = fc1.reps.route_eval
big_cons, M_cert = reps.tropics.certified_box(net)   # (constraints, M) — scalar SECOND
print(f"net 2: {len(walls)} walls; certified box M_cert = {M_cert} "
      f"(scalar SECOND; witness uses the frozen probe box [−4,4]^2)")

# stored exp-041 data (as in the frozen probes)
rr = json.load(open(os.path.join(
    R, "experiments", "exp-041-fg2-jumpvector-skeleton",
    "results-net2.json")))
stored = rr["ground"]["walls"]

# ============================================================ M1 controls
print("\n---- M1: machinery reproduction controls (frozen probe facts)")

W4 = walls[4]
w4s = stored[4]
segs = [(F(s["u"]), F(s["v"]), s["any_nonzero"])
        for s in w4s["subsegments"]]
nz = [s for s in segs if s[2]]
bar("M1a", W4 == (F(1), F(0), F(-5, 3)) and len(segs) == 3
    and len(nz) == 1 and nz[0][0] == F(3) and nz[0][1] == F(4)
    and [tuple(F(v) for v in x["jumps"][0])
         for x in w4s["subsegments"] if x["any_nonzero"]]
    == [(F(11, 6), F(0))],
    f"wall4 {W4}; subsegs {[(str(a), str(b), c) for a, b, c in segs]}")

strip_mid = (F(5, 3), F(7, 2))
tbl, terms = region["table"], region["terms"]


def patterns_at(p, wall_list, wi):
    """Both-side sign patterns at p across wall wi (copied probe idiom)."""
    bits = []
    for wj, (a, b, c) in enumerate(wall_list):
        if wj == wi:
            bits.append(None)
            continue
        v = a * p[0] + b * p[1] + c
        bits.append(1 if v >= 0 else 0)
    piL = piR = 0
    for wj in range(len(wall_list)):
        b = 0 if wj == wi else bits[wj]
        piL = (piL << 1) | b
        piR = (piR << 1) | (1 if wj == wi else b)
    return piL, piR


piL, piR = patterns_at(strip_mid, walls, 4)
AL = terms[tbl[piL]]
AR = terms[tbl[piR]]
alpha = AR[0][0] - AL[0][0]
bar("M1b", piL == 0b0110000 and piR == 0b0110100
    and AL == ((F(0), F(-55, 18)), F(55, 6))
    and AR == ((F(11, 6), F(-55, 18)), F(55, 9))
    and alpha == F(11, 6)
    and (AR[1] - AL[1]) + alpha * F(5, 3) == F(0)
    and (AR[0][1] - AL[0][1]) == F(0),
    f"piL={piL:07b} piR={piR:07b} A_L={AL} A_R={AR}")


def cell_vertices(lines, combo):
    """Vertices of the cell (signed lines + BOX). Copied verbatim from
    the frozen definitional probe (2026-11-21), exact Fractions."""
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


reduced = [w for wj, w in enumerate(walls) if wj != 4]
combo_C = tuple(
    1 if (a * strip_mid[0] + b * strip_mid[1] + c) >= 0
    else 0 for (a, b, c) in reduced)
Cverts = sorted(cell_vertices(reduced, combo_C))
expect_C = sorted([(F(-4), F(3)), (F(5, 3), F(3)),
                   (F(395, 174), F(195, 58)),
                   (F(73, 33), F(4)), (F(-4), F(4))])
bar("M1c", Cverts == expect_C,
    f"C vertices {[(str(x), str(y)) for x, y in Cverts]}")

vals5 = [(v, net_eval(net, v)) for v in Cverts]
mat = [[F(1), x, y, val] for ((x, y), val) in vals5]


def rank_inconsistent(mat):
    """Exact RREF; True iff the 5x4 system [1,x,y|val] is inconsistent
    (the D-ii rank certificate). Copied probe idiom."""
    nr, nc = len(mat), len(mat[0])
    rk, col = 0, 0
    A = [row[:] for row in mat]
    while rk < nr and col < nc - 1:
        piv = next((r for r in range(rk, nr) if A[r][col] != 0), None)
        if piv is None:
            col += 1
            continue
        A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][col]
        for r2 in range(nr):
            if r2 != rk and A[r2][col] != 0:
                fc_ = A[r2][col] / pv
                for cc in range(col, nc):
                    A[r2][cc] -= fc_ * A[rk][cc]
        rk += 1
        col += 1
    return any(all(v == 0 for v in row[:nc - 1]) and row[nc - 1] != 0
               for row in A[rk:])


bar("M1d", rank_inconsistent(mat),
    "D-ii NOT well-defined reproduced: no affine function "
    "interpolates f at C's 5 vertices (exact rank certificate)")

max_x_right = max(x for (x, y) in Cverts if x > F(5, 3))
min_x_C = min(x for (x, y) in Cverts)
d_left = alpha * (max_x_right - F(5, 3))
d_right = alpha * (F(5, 3) - min_x_C)
bar("M1e", d_left == F(385, 348) and d_right == F(187, 18)
    and d_right / d_left == F(986, 105),
    f"naive spread reproduced: [{d_left}, {d_right}], ratio {d_right / d_left}")

# ======================================================= exact LP machinery


def solve_ns(Amat, bvec):
    """Exact solve of an n x n system; None if singular."""
    n = len(Amat)
    A = [list(Amat[i]) + [bvec[i]] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return None
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [v / pv for v in A[c]]
        for r2 in range(n):
            if r2 != c and A[r2][c] != 0:
                f_ = A[r2][c]
                A[r2] = [aa - f_ * bb for aa, bb in zip(A[r2], A[c])]
    return [A[i][n] for i in range(n)]


def lp_rows(V, vals):
    """Rows (coeffs over (a,b,c,t), rhs) with coeffs·vars >= rhs:
    e_i <= t  and  -e_i <= t, with e_i = f_i - (a x_i + b y_i + c)."""
    rows = []
    for (x, y), fv in zip(V, vals):
        rows.append(((x, y, F(1), F(1)), fv))
        rows.append(((-x, -y, F(-1), F(1)), -fv))
    return rows


def minimax_affine(V, vals):
    """Exact minimax affine LP by exhaustive vertex enumeration of the
    feasible region in (a,b,c,t). Returns (d, (a,b,c)) or None."""
    rows = lp_rows(V, vals)
    best = None
    for quad in combinations(range(len(rows)), 4):
        sol = solve_ns([rows[i][0] for i in quad],
                       [rows[i][1] for i in quad])
        if sol is None:
            continue
        ok = all(sum(cf * sv for cf, sv in zip(r[0], sol)) >= r[1]
                 for r in rows)
        if ok and (best is None or sol[3] < best[3]):
            best = sol
    return None if best is None else (best[3], (best[0], best[1], best[2]))


def argmin_polytope(V, vals, d):
    """P_d = {(a,b,c): |a x+b y+c - f(v)| <= d for all v}: exact vertex
    enumeration in (a,b,c)-space. Returns sorted list of vertices."""
    hs = []
    for (x, y), fv in zip(V, vals):
        hs.append(((x, y, F(1)), fv - d))     # a x+b y+c >= f - d
        hs.append(((-x, -y, F(-1)), -fv - d))  # -(a x+b y+c) >= -f - d
    verts = []
    for tri in combinations(range(len(hs)), 3):
        sol = solve_ns([hs[i][0] for i in tri], [hs[i][1] for i in tri])
        if sol is None:
            continue
        if all(sum(cf * sv for cf, sv in zip(h[0], sol)) >= h[1]
               for h in hs):
            verts.append(tuple(sol))
    return sorted(set(verts))


def poly_dim(verts):
    """Affine dimension of a polytope given its vertex list."""
    if not verts:
        return -1
    v0 = verts[0]
    basis = []
    for v in verts[1:]:
        d_ = tuple(a - b for a, b in zip(v, v0))
        for b_ in basis:
            f_ = sum(x * y for x, y in zip(d_, b_)) \
                / sum(x * x for x in b_)
            d_ = tuple(x - f_ * y for x, y in zip(d_, b_))
        d_ = tuple(x for x in d_)
        if any(c != 0 for c in d_):
            nrm = F(1)
            for c_ in d_:
                if c_ != 0:
                    nrm = c_
                    break
            basis.append(tuple(c_ / nrm for c_ in d_))
    return len(basis)


# ==================================================== M2: refined vertices
print("\n---- M2: refined-vertex set V(C) and f-values (two engines)")


def refined_vertices(reduced_walls, combo, wall_line):
    """Vertices of the coarsened cell + the deleted wall's crossings of
    its boundary (the refined complex of the merged cell)."""
    cvs = cell_vertices(reduced_walls, combo)
    cons = []
    for (a, b, c), s in zip(reduced_walls, combo):
        cons.append((a, b, c) if s else (-a, -b, -c))
    cons = cons + BOX
    (a1, a2, a3) = wall_line
    extra = []
    for (b1, b2, b3) in cons:
        det = a1 * b2 - b1 * a2
        if det == 0:
            continue
        x = (-a3 * b2 - a2 * (-b3)) / det
        y = (a1 * (-b3) - (-a3) * b1) / det
        if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
            extra.append((x, y))
    return sorted(set(cvs) | set(extra)), cvs


VC, cvs_check = refined_vertices(reduced, combo_C, walls[4])
VC_pred = sorted(set(expect_C) | {(F(5, 3), F(4))})
bar("M2a", VC == VC_pred and len(VC) == 6,
    f"V(C) = {[(str(x), str(y)) for x, y in VC]}")

fV = [net_eval(net, v) for v in VC]
fV_route = []
skipped = 0
for v in VC:
    rv = route_eval(net, rep, v)
    if rv is None:
        skipped += 1
    else:
        fV_route.append(rv)
agree_r = all(a == b for a, b in zip(fV, fV_route))
bar("M2b", (skipped == 0 and agree_r
            and fV[VC.index((F(395, 174), F(195, 58)))] == F(0)
            and fV[VC.index((F(73, 33), F(4)))] == F(-407, 198)
            and fV[VC.index((F(-4), F(3)))] == F(0)
            and fV[VC.index((F(-4), F(4)))] == F(-55, 18)
            and fV[VC.index((F(5, 3), F(3)))] == F(0)
            and fV[VC.index((F(5, 3), F(4)))] == F(-55, 18))
    and allF(*fV),
    f"f-values {[str(v) for v in fV]}; route_eval agrees "
    f"({len(fV_route)}/{len(VC)} routable, {skipped} skipped)")

# ==================================================== M3/M5: witness LP
print("\n---- M3/M5: exact minimax LP on the witness cell C")

d_pred = F(6545, 13092)
g_pred = (F(385, 2182), F(-55, 18), F(122705, 13092))

d_lp, g_lp = minimax_affine(VC, fV)
bar("M3a", d_lp == d_pred,
    f"LP optimum d = {d_lp} (predicted {d_pred})")
bar("M3b", tuple(g_lp) == g_pred,
    f"LP argmin g* = {tuple(str(c) for c in g_lp)} "
    f"(predicted {tuple(str(c) for c in g_pred)})")

Pd = argmin_polytope(VC, fV, d_lp)
bar("M3c", len(Pd) == 1 and Pd[0] == g_pred and poly_dim(Pd) == 0,
    f"argmin polytope P_d = SINGLETON {tuple(str(c) for c in Pd[0])} "
    f"— the argmin is UNIQUE on the witness")


def err_at(g, v, fv):
    return fv - (g[0] * v[0] + g[1] * v[1] + g[2])


errs = [err_at(g_lp, v, fv) for v, fv in zip(VC, fV)]
ext = [(v, e) for v, e in zip(VC, errs) if abs(e) == d_lp]
signs = {v: (1 if e > 0 else -1) for v, e in ext}
bar("M5a", (errs[VC.index((F(-4), F(3)))] == d_lp
            and errs[VC.index((F(-4), F(4)))] == d_lp
            and errs[VC.index((F(5, 3), F(3)))] == -d_lp
            and errs[VC.index((F(5, 3), F(4)))] == -d_lp
            and errs[VC.index((F(395, 174), F(195, 58)))] == d_lp
            and abs(errs[VC.index((F(73, 33), F(4)))]) < d_lp),
    f"extremal pattern +d,+d,−d,−d,+d with v6 interior "
    f"(e(v6) = {errs[VC.index((F(73, 33), F(4)))]}); extremals "
    f"{[(str(v[0]), str(v[1]), '+' if e > 0 else '−') for v, e in ext]}")

# three non-collinear extremal vertices (uniqueness certificate structure)
def collinear3(p1, p2, p3):
    return (p2[0] - p1[0]) * (p3[1] - p1[1]) \
        == (p2[1] - p1[1]) * (p3[0] - p1[0])


extv = [v for v, e in ext]
noncol3 = any(not collinear3(a, b, c)
              for a, b, c in itertools.combinations(extv, 3))
bar("M5b", noncol3 and len(ext) == 5,
    f"{len(ext)} extremal vertices, containing 3 non-collinear "
    "-> any pair-difference affine h vanishes on them -> h = 0")

# ==================================================== M4: dual certificate
print("\n---- M4: dual certificate (optimality), exact — machine-solved")

# The hand layer's predicted weights (c5 = 406/685, c4 = 4233/19855)
# were REFUSED by the first machine run (M4 FAIL, recorded): the hand
# derivation had a sign slip in the x-equation (the v3/v4 terms carry
# sigma = -1) plus an arithmetic slip in c4. Per the pre-commitment,
# the machine value stands: the weights below are MACHINE-SOLVED from
# the 3x3 system (c1 = 1, c2 = 0 normalization; signs from the
# extremal error pattern), not hand-fed.
A_ = F(1)
c1 = A_
c2 = F(0)
# unknowns (c3, c4, c5); equations  sum_i c_i sigma_i (x_i, y_i, 1) = 0:
#   x: -(5/3)(c3 + c4) + (395/174) c5 = 4        (moving -4*c1 over)
#   y: -3 c3 - 4 c4 + (195/58) c5 = -3
#   1: -c3 - c4 + c5 = -1
sys = [[F(-5, 3), F(-5, 3), F(395, 174)],
       [F(-3), F(-4), F(195, 58)],
       [F(-1), F(-1), F(1)]]
rhs = [F(4), F(-3), F(-1)]
solc = solve_ns(sys, rhs)
c3, c4, c5 = solc
cw = {VC.index((F(-4), F(3))): (c1, 1), VC.index((F(-4), F(4))): (c2, 1),
      VC.index((F(5, 3), F(3))): (c3, -1),
      VC.index((F(5, 3), F(4))): (c4, -1),
      VC.index((F(395, 174), F(195, 58))): (c5, 1)}
sx = sum(w * s * VC[i][0] for i, (w, s) in cw.items())
sy = sum(w * s * VC[i][1] for i, (w, s) in cw.items())
s1 = sum(w * s for i, (w, s) in cw.items())
bar("M4", (c3 > 0 and c4 > 0 and c5 > 0 and sx == 0 and sy == 0
           and s1 == 0 and all(w >= 0 for w, s in cw.values())),
    f"nonneg machine-solved weights on the 5 extremals "
    f"(c1..c5 = {c1}, {c2}, {c3}, {c4}, {c5}), signed basis sum = "
    f"(0,0,0) exactly — optimality certified; hand-layer weights "
    f"REFUSED by the machine and corrected (recorded)")

# ==================================================== M6: fresh points
print("\n---- M6: fresh-point reproduction + naive comparisons")


def in_cell(p, reduced_walls, combo):
    for (a, b, c), s in zip(reduced_walls, combo):
        if s == 0:
            a, b, c = -a, -b, -c
        if a * p[0] + b * p[1] + c < 0:
            return False
    for (a, b, c) in BOX:
        if a * p[0] + b * p[1] + c < 0:
            return False
    return True


def grid_in_cell(lo, hi, step, reduced_walls, combo):
    n = int((hi - lo) / step)
    pts = []
    for i in range(n + 1):
        for j in range(n + 1):
            p = (lo + i * step, lo + j * step)
            if in_cell(p, reduced_walls, combo):
                pts.append(p)
    return pts


fresh = grid_in_cell(F(-4), F(4), F(1, 8), reduced, combo_C)
# denser fresh grid over the witness pentagon's bbox
fresh += grid_in_cell(F(-4), F(4), F(1, 16), reduced, combo_C)
fresh = [p for p in set(fresh) if p not in set(VC)]
worst = F(0)
worst_p = None
n_route_ok = 0
route_bad = 0
for p in fresh:
    fv = net_eval(net, p)
    rv = route_eval(net, rep, p)
    if rv is not None:
        if rv == fv:
            n_route_ok += 1
        else:
            route_bad += 1
    e = abs(err_at(g_lp, p, fv))
    if e > worst:
        worst, worst_p = e, p
bar("M6a", worst <= d_lp and route_bad == 0 and len(fresh) > 200,
    f"{len(fresh)} fresh in-cell points; sup|f−g*| over fresh grid = "
    f"{worst} <= d = {d_lp} (worst at {worst_p}); route_eval agrees "
    f"with net_eval on {n_route_ok} routable points, 0 disagreements")

bar("M6b", (F(385, 348) / d_lp == F(1091, 493)
            and (F(187, 18) / d_lp) == F(2182, 105)
            and d_lp < F(385, 348) < F(187, 18)),
    f"minimax beats naive left-extension by 1091/493 = "
    f"{F(385, 348) / d_lp} ≈ {float(F(385, 348) / d_lp):.4f}x and "
    f"right-extension by 2182/105 ≈ "
    f"{float(F(187, 18) / d_lp):.2f}x; d = {d_lp} ≈ "
    f"{float(d_lp):.6f} vs 385/348 ≈ {float(F(385, 348)):.6f}")

# ============================================ M7: sharpness instance
print("\n---- M7: quasi-uniqueness sharpness instance (triangle)")

T = [(F(-1), F(0)), (F(1), F(0)), (F(0), F(1)), (F(0), F(0))]


def fT(p):
    return F(1) - p[1] / 2 - abs(p[0])


Tvals = [fT(p) for p in T]
dT, gT = minimax_affine(T, Tvals)
PT = argmin_polytope(T, Tvals, dT)
exp_PT = sorted(set([(F(0), F(-1, 2), F(1, 2)),
                     (F(0), F(1, 2), F(1, 2))]))
bar("M7a", dT == F(1, 2) and PT == exp_PT and poly_dim(PT) == 1,
    f"d = {dT}; argmin polytope = SEGMENT {[(str(a), str(b), str(c)) for a, b, c in PT]} "
    f"— NON-UNIQUE exactly as predicted (all g = 1/2 + βy, |β| <= 1/2)")


def in_T(p):
    return p[1] >= 0 and p[1] <= 1 - abs(p[0])


Tfresh = [(F(-1) + F(i, 16), F(j, 16))
          for i in range(33) for j in range(17) if in_T(
              (F(-1) + F(i, 16), F(j, 16)))]
Tfresh = [p for p in Tfresh if p not in set(T)]
okT = all(abs(err_at(g, p, fT(p))) <= dT
          for g in [(F(0), F(1, 2), F(1, 2)), (F(0), F(-1, 2), F(1, 2)),
                    (F(0), F(0), F(1, 2))]
          for p in Tfresh)
bar("M7b", okT and len(Tfresh) > 50,
    f"{len(Tfresh)} fresh triangle points: |f−g_β| <= 1/2 for "
    f"β ∈ {{−1/2, 0, 1/2}} (segment endpoints + midpoint)")

# ============================================ M8: positive control
print("\n---- M8: LP positive control (synthetic affine f)")

P3 = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1)), (F(1, 2), F(1, 3)),
      (F(3, 4), F(1, 5))]
gt = (F(2, 3), F(-7, 5), F(11, 4))


def fSY(p):
    return gt[0] * p[0] + gt[1] * p[1] + gt[2]


dSY, gSY = minimax_affine(P3, [fSY(p) for p in P3])
bar("M8", dSY == F(0) and tuple(gSY) == gt,
    f"affine input -> LP returns d = 0 and recovers the function "
    f"exactly {tuple(str(c) for c in gSY)}")

# ============================================ M9/M10: the τ-curve
print("\n---- M9: τ-curve over net 2's walls (classes; per-cell LPs)")


def seg_mid(wall, u, v):
    """Midpoint of a wall subsegment (seg_of_line convention, copied
    from the frozen zero-jump join probe)."""
    t = (u + v) / 2
    a1, a2, c = wall
    if a2 != 0 and abs(a2) >= abs(a1):
        alpha, beta = -a1 / a2, -c / a2
        return (t, alpha * t + beta)
    alpha, beta = -a2 / a1, -c / a1
    return (alpha * t + beta, t)


# stored wall list must reproduce the rebuilt rep wall list in order
# (J1, copied from the frozen zero-jump join probe)
stored_lines = [tuple(F(v) for v in w["line"]) for w in stored]
bar("M9a", stored_lines == walls, "J1 order join: stored wall list == "
    "rebuilt rep wall list, in order")


def wall_class_and_tau(w):
    nz_jumps = []
    const_ok = True
    for s in w["subsegments"]:
        js = [tuple(F(v) for v in j) for j in s["jumps"]]
        if any(any(c != 0 for c in j) for j in js):
            if len(set(js)) > 1:
                const_ok = False   # sampled gradient jump NOT constant
            nz_jumps.extend(js)
    nz_jumps = [j for j in nz_jumps if any(c != 0 for c in j)]
    if not nz_jumps:
        return "DEAD", F(0), const_ok
    tau = max(max(abs(c) for c in j) for j in nz_jumps)
    cls = "CK-const" if len(set(nz_jumps)) == 1 else "SHEAF"
    return cls, tau, const_ok


def j234_clean(wi, seg):
    """J2–J4 checks for one zero subsegment (copied from the frozen
    zero-jump join probe, net-2 scope)."""
    p = seg_mid(walls[wi], F(seg["u"]), F(seg["v"]))
    piL_, piR_ = patterns_at(p, walls, wi)
    if piL_ not in tbl or piR_ not in tbl:
        return False
    tL, tR = terms[tbl[piL_]], terms[tbl[piR_]]
    return (tR[0][0] - tL[0][0] == F(0) and tR[0][1] - tL[0][1] == F(0)
            and tL == tR)


tau_rows = []
zero_total = 0
zero_bad = 0
offbox_ok = True
for wi, w in enumerate(stored):
    if not w.get("on_box") or w.get("n_subseg", 0) == 0:
        # off-box wall (no in-box functional extent): its kink
        # structure lives outside the frozen data box; deleting it
        # is a certified no-op ON [−4,4]^2. Verified: either the
        # line misses the box entirely, or every in-box crossing
        # sample shows J2–J4-identical terms.
        a1, a2, c = walls[wi]
        if a2 != 0 and abs(a2) >= abs(a1):
            # parameter t = x: p(t) = (t, alpha t + beta)
            alpha, beta = -a1 / a2, -c / a2
            tlo, thi = BOXLO, BOXHI
            if alpha == 0:
                tlo, thi = (F(0), F(-1)) if not (BOXLO <= beta <= BOXHI) \
                    else (BOXLO, BOXHI)
            else:
                t1, t2 = (BOXLO - beta) / alpha, (BOXHI - beta) / alpha
                tlo, thi = max(BOXLO, min(t1, t2)), min(BOXHI, max(t1, t2))
            axis = 0
        else:
            # parameter t = y: p(t) = (alpha t + beta, t)
            alpha, beta = -a2 / a1, -c / a1
            tlo, thi = BOXLO, BOXHI
            if alpha == 0:
                tlo, thi = (F(0), F(-1)) if not (BOXLO <= beta <= BOXHI) \
                    else (BOXLO, BOXHI)
            else:
                t1, t2 = (BOXLO - beta) / alpha, (BOXHI - beta) / alpha
                tlo, thi = max(BOXLO, min(t1, t2)), min(BOXHI, max(t1, t2))
            axis = 1
        if tlo <= thi:
            # sample 5 interior points of the in-box line portion
            for k in (1, 2, 3, 4, 5):
                t = tlo + (thi - tlo) * F(k, 6)
                if axis == 0:
                    p = (t, alpha * t + beta)
                else:
                    p = (alpha * t + beta, t)
                piL_, piR_ = patterns_at(p, walls, wi)
                if piL_ not in tbl or piR_ not in tbl \
                        or terms[tbl[piL_]] != terms[tbl[piR_]]:
                    offbox_ok = False
        tau_rows.append((wi, "off-box", None, None, F(0), []))
        continue
    cls, tau, const_ok = wall_class_and_tau(w)
    n_zero = sum(1 for s in w["subsegments"] if not s["any_nonzero"])
    n_nz = sum(1 for s in w["subsegments"] if s["any_nonzero"])
    # zero-jump stratum join for THIS wall's zero subsegments
    for s in w["subsegments"]:
        if not s["any_nonzero"]:
            zero_total += 1
            if not j234_clean(wi, s):
                zero_bad += 1
    # per-functional-subsegment merged-cell minimax
    ds = []
    details = []
    seen_cells = set()
    for s in w["subsegments"]:
        if not s["any_nonzero"]:
            continue
        p = seg_mid(walls[wi], F(s["u"]), F(s["v"]))
        red = [wll for wj, wll in enumerate(walls) if wj != wi]
        combo = tuple(1 if (a * p[0] + b * p[1] + c) >= 0 else 0
                      for (a, b, c) in red)
        Vcell, cvs = refined_vertices(red, combo, walls[wi])
        key = tuple(Vcell)
        if key in seen_cells:
            continue
        seen_cells.add(key)
        fcell = [net_eval(net, v) for v in Vcell]
        dcell, gcell = minimax_affine(Vcell, fcell)
        ds.append(dcell)
        details.append((len(Vcell), dcell, gcell, red, combo, Vcell))
    d_w = max(ds) if ds else F(0)
    tau_rows.append((wi, cls, tau, (n_zero, n_nz), d_w, details))

print(f"{'wall':>4s} {'line':>22s} {'class':>9s} {'tau_w':>8s} "
      f"{'z/n':>6s} {'d_tau':>12s} {'cells(V,d)':>28s}")
for (wi, cls, tau, zn, d_w, details) in tau_rows:
    if cls == "off-box":
        print(f"{wi:4d} {'(off-box)':>22s} {'off-box':>9s} "
              f"{'-':>8s} {'-':>6s} {str(d_w):>12s} "
              f"{'no in-box kink (verified)':>28s}")
        continue
    lin = " ".join(str(c) for c in walls[wi])
    zn_s = f"{zn[0]}/{zn[1]}" if zn else "-"
    det = "; ".join(f"V={n} d={str(dd)}" for n, dd, _g, *_r in details) or "-"
    print(f"{wi:4d} {lin:>22s} {cls:>9s} {str(tau):>8s} {zn_s:>6s} "
          f"{str(d_w):>12s} {det:>28s}")

w4row = tau_rows[4]
bar("M9b", w4row[1] == "CK-const" and w4row[4] == d_pred,
    f"wall 4: class {w4row[1]}, d_tau = {w4row[4]} == witness LP value "
    f"{d_pred}")

dead_ok = True
for (wi, cls, tau, zn, d_w, details) in tau_rows:
    if cls == "DEAD":
        # every subsegment must be J2–J4 clean (glue no-op) -> d = 0
        allz = all(j234_clean(wi, s) for s in stored[wi]["subsegments"]
                   if not s["any_nonzero"])
        dead_ok = dead_ok and (d_w == 0) and allz \
            and all(not s["any_nonzero"] for s in stored[wi]["subsegments"])
n_dead = sum(1 for r in tau_rows if r[1] == "DEAD")
bar("M9c", dead_ok and offbox_ok,
    f"{n_dead} DEAD wall(s): d_tau = 0 exactly with J2–J4 no-op glue; "
    f"off-box wall(s): d_tau = 0 on the data box verified by in-box "
    f"line sampling (J2–J4-identical terms)")

const_all = all(wall_class_and_tau(w)[2] for w in stored
                if w.get("on_box") and w.get("n_subseg", 0) > 0)
bar("M9d", const_all,
    "sampled gradient jump constant within every subsegment "
    "(theorem cross-check: the jump of two affine pieces is a "
    "constant vector)")

# fresh-point reproduction on EVERY merged cell of the τ-curve
print("\n---- M9e: fresh-point reproduction on every merged cell")
cells_fresh_ok = True
cells_fresh_n = 0
for (wi, cls, tau, zn, d_w, details) in tau_rows:
    for (nv, dcell, gcell, red, combo, Vcell) in details:
        xs = [v[0] for v in Vcell]
        ys = [v[1] for v in Vcell]
        lo, hi = max(BOXLO, min(xs)), min(BOXHI, max(ys))
        pts = grid_in_cell(lo, hi, F(1, 8), red, combo)
        pts = [p for p in set(pts) if p not in set(Vcell)]
        for p in pts:
            fv = net_eval(net, p)
            rv = route_eval(net, rep, p)
            if rv is not None and rv != fv:
                cells_fresh_ok = False
            if abs(fv - (gcell[0] * p[0] + gcell[1] * p[1]
                         + gcell[2])) > dcell:
                cells_fresh_ok = False
        cells_fresh_n += len(pts)
bar("M9e", cells_fresh_ok and cells_fresh_n > 300,
    f"{cells_fresh_n} fresh points across all merged cells: "
    f"|f − g_cell| <= d_cell everywhere, route_eval agrees")

# ============================================ M10: zero-jump stratum
print("\n---- M10: zero-jump stratum (the τ = 0 endpoint)")

bar("M10", zero_bad == 0 and zero_total > 0,
    f"net 2 zero-jump subsegments: {zero_total} verified J2–J4 clean "
    f"({zero_bad} failures) — glue is a certified no-op, d = 0 "
    f"exactly at tau = 0; the tau-curve starts at (0, 0)")

# ---------------------------------------------------------------- verdict
print()
if fails:
    print(f"L108 MACHINE VERDICT: BAR FAILURES {fails} — recorded, "
          f"not retro-fitted")
    raise SystemExit(1)
print("L108 MACHINE VERDICT: ALL BARS PASS (M1–M10). The minimax "
      "affine coarsening is well-posed on the frozen witness with a "
      f"UNIQUE argmin; d_tau(C) = {d_lp}; the argmin polytope "
      "machinery certifies uniqueness on the witness and reproduces "
      "the predicted non-uniqueness segment on the sharpness "
      "instance.")
