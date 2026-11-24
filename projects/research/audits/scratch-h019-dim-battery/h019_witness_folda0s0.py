#!/usr/bin/env python3
"""H019 part-(b) witness #3 (orchestrator, first-hand, ~seconds):
the in-pocket trained net fold-a0-s0 is the POCKET CORRESPONDENCE'S
POSITIVE CONTROL — all flat coefficients beta = 0: its function is
exactly a hinge combination of its own wall arrangement.

Production path (per the battery law): the net is reconstructed
through the exp-024 registered machinery itself (census.py:
teacher fold / make_task(300, 303) / train_mlp([2,2,3,1], seed
1200) / rationalized_net), NOT a re-implementation.

PRE-COMMITTED BARS (any failure is recorded, not retro-fitted):
K1  reconstruction byte-joins the frozen exp-024 run3 artifacts:
    final_mse == 0.020391856687752383, drift_f ==
    0.014243287861711362 (both vs results-run3.json and the H008
    record), rep walls == 2 (W=2), table patterns == 4 (P=4).
K2  both walls CK-CONST: the gradient jumps across each wall line,
    computed from the rep's own per-cell affine terms for BOTH cell
    pairs sharing the wall, are EXACTLY equal per wall (H008:
    "structurally in-pocket (2 CK walls)").
K3  the arrangement is flat-free: 2 distinct wall lines carry no
    k >= 3 concurrence (trivial with n=2, but asserted; if the two
    walls coincide or the count differs, FAIL).
K4  basis-free control (THE bar): f (exact net_eval) lies IN the
    hinge span of its 2 wall lines on the box [-2,2]^2 — the exact
    overdetermined system
      f(q) = a + b qx + c qy + d1|l1(q)| + d2|l2(q)|
    over all cell vertices + centroids is CONSISTENT. beta = 0.
K5  the solved expansion (unique, rank 5) reproduces f at 20 fresh
    exact rational points.
"""
import importlib.util
import itertools
import json
import os
from fractions import Fraction as F

R_ROOT = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


census = _load("census024", os.path.join(
    R_ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "census.py"))

FROZEN_MSE = 0.020391856687752383
FROZEN_DRIFT = 0.014243287861711362
M = F(2)
BOX = [(F(1), F(0), M), (F(-1), F(0), M), (F(0), F(1), M),
       (F(0), F(-1), M)]

fails = []


def bar(tag, ok, detail=""):
    print(f"K{tag}  {'PASS' if ok else 'FAIL'}  {detail}")
    if not ok:
        fails.append(tag)


# ---- reconstruction through the production path ----
X, y = census.make_task("fold", 300, census.TASK_SEED["fold"])
Ws, bs = census.train_mlp([2, 2, 3, 1], X, y, 1200)
net = census.rationalized_net([2, 2, 3, 1], Ws, bs)
drift_f = census.max_drift(net, Ws, bs)
final_mse = float(((census.f_float(Ws, bs, X).ravel() - y) ** 2)
                  .mean())

run3 = json.load(open(os.path.join(
    R_ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "results", "results-run3.json")))
fr = run3["trained"]["fold-a0-s0"]

rep = census.R.build(net)["region"]
walls = [tuple(F(v) for v in w) for w in rep["walls"]]
n_pat = len(set(rep["table"].values()))

bar("1", final_mse == FROZEN_MSE and drift_f == FROZEN_DRIFT
    and len(walls) == 2 and n_pat == 4
    and fr["final_mse"] == FROZEN_MSE
    and fr["drift_f"] == FROZEN_DRIFT,
    f"final_mse {final_mse!r} == frozen, drift_f {drift_f!r} == "
    f"frozen, W={len(walls)}, P={n_pat} (run3 join: "
    f"{fr['final_mse'] == FROZEN_MSE and fr['drift_f'] == FROZEN_DRIFT})")

# ---- K2: CK-const per wall, from the rep's own affine terms ----
def cell_term(combo):
    """Affine term ((t0,t1), tb) of the cell with wall-sign combo,
    or None if absent."""
    pi = 0
    for (a, b, c), s in zip(walls, combo):
        v = a * F(0)  # placeholder; real signs computed per-point
        pi = (pi << 1) | s
    tbl = rep["table"]
    if pi not in tbl:
        return None
    return rep["terms"][tbl[pi]]


# NOTE: rep["table"] is keyed by the wall-sign pattern exactly as
# the probe computes it (bit per wall, 1 = a x + b y + c >= 0).
combos = list(itertools.product((0, 1), repeat=len(walls)))
terms = {}
for cb in combos:
    pi = 0
    for s in cb:
        pi = (pi << 1) | s
    terms[cb] = (rep["terms"][rep["table"][pi]]
                 if pi in rep["table"] else None)

# sanity: all 4 combos present (P=4 crossing arrangement)
present = [cb for cb in combos if terms[cb] is not None]
bar("3a", len(present) == 4 and len(set(walls)) == 2,
    f"4 cell patterns present: {len(present)}; walls distinct: "
    f"{len(set(walls)) == 2} (no k>=3 concurrence possible with "
    f"n=2 distinct lines)")

ok2 = True
det2 = []
for i in range(len(walls)):
    # pairs of combos differing only in wall i's bit
    j = 1 - i
    cb_lo = tuple(sorted([cb for cb in combos
                          if cb[i] == 0 and terms[cb]]))
    js = []
    for cb in combos:
        if cb[i] != 0 or terms[cb] is None:
            continue
        cb_hi = cb[:i] + (1,) + cb[i + 1:]
        if terms.get(cb_hi) is None:
            continue
        (t0l, t1l), _ = terms[cb]
        (t0h, t1h), _ = terms[cb_hi]
        js.append((t0h - t0l, t1h - t1l))
    ck = len(js) >= 2 and all(j == js[0] for j in js)
    det2.append(f"wall{i} jumps {js} const={ck}")
    ok2 = ok2 and ck
bar("2", ok2, "; ".join(det2)
    + "  (both walls CK-const: structurally in-pocket, H008)")

# ---- K4: basis-free hinge membership (the beta = 0 control) ----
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


cells = []
for combo in itertools.product((0, 1), repeat=len(walls)):
    pts = cell_vertices(walls, combo)
    full = False
    for a, b, c in itertools.combinations(pts, 3):
        if (b[0] - a[0]) * (c[1] - a[1]) - \
           (b[1] - a[1]) * (c[0] - a[0]) != 0:
            full = True
            break
    if full:
        cen = (sum(p[0] for p in pts) / len(pts),
               sum(p[1] for p in pts) / len(pts))
        cells.append(pts + [cen])

rows = []
for pts in cells:
    for (qx, qy) in pts:
        basis = [F(1), qx, qy] + [abs(a * qx + b * qy + c)
                                  for (a, b, c) in walls]
        rows.append((basis, census.R.net_eval(net, (qx, qy))))

ncols = 3 + len(walls)
mat = [list(b) + [rhs] for b, rhs in rows]
nr, rk, col = len(mat), 0, 0
while rk < nr and col < ncols:
    piv = next((r for r in range(rk, nr) if mat[r][col] != 0), None)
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
incons = any(all(v == 0 for v in row[:ncols]) and row[ncols] != 0
             for row in mat)
bar("4", (not incons) and rk == ncols,
    f"f IN hinge span of its 2 walls: consistent={not incons} "
    f"rank={rk}/{ncols} — beta = 0 (the pocket positive control)")

# ---- K5: unique solution reproduces f at fresh points ----
sol = [None] * ncols
for row in mat:
    nz = [i for i, v in enumerate(row[:ncols]) if v != 0]
    if len(nz) == 1 and sol[nz[0]] is None:
        sol[nz[0]] = row[ncols] / row[nz[0]]
ok5 = all(s is not None for s in sol)
bad5 = None
if ok5:
    for i in range(6):
        for j in range(6):
            px, py = F(i, 7) - 1, F(j, 9) - 1
            lhs = census.R.net_eval(net, (px, py))
            rhs = (sol[0] + sol[1] * px + sol[2] * py
                   + sum(sol[3 + k] * abs(a * px + b * py + c)
                         for k, (a, b, c) in enumerate(walls)))
            if lhs != rhs:
                ok5, bad5 = False, ((px, py), str(lhs), str(rhs))
                break
        if not ok5:
            break
bar("5", ok5, "unique expansion reproduces f at fresh exact points"
    + ("" if ok5 else f" — MISMATCH {bad5}"))

print()
if fails:
    print(f"WITNESS #3: FAILED BARS {fails} — recorded; the "
          f"in-pocket control does NOT expand as claimed")
    raise SystemExit(1)
print("WITNESS #3: ALL BARS PASS — fold-a0-s0 (production-path "
      "reconstruction, byte-joined to the frozen run3) is "
      "structurally in-pocket: 2 CK-const walls, flat-free "
      "arrangement, and its function is EXACTLY a hinge "
      "combination (beta = 0) — the pocket correspondence's "
      "positive control, first-hand.")
