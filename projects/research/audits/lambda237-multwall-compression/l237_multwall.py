#!/usr/bin/env python3
"""λ237 (unit 253) — the multi-wall certified compression curve.

Preregistration FROZEN at skeleton.md (commit 3f85287, pushed) BEFORE
this executor was written or run. Bars (A)/(B) at the 1/16 gate, kill
falsifiers K1-K6, smoke battery S1-S5: see skeleton.md §3-§7.

MACHINERY PROVENANCE (dated 2026-11-22; copied, never imported across
frozen boundaries):
  - λ108 machinery COPIED VERBATIM from audits/lambda108-minimax-
    coarsening/l108_minimax.py (which itself carries dated provenance
    to the frozen H020 probes): patterns_at, cell_vertices, solve_ns,
    lp_rows/minimax_rows (the exhaustive 4-basis enumeration),
    rank_inconsistent, seg_mid, wall_class_and_tau, the J2-J4 clean
    check, the off-box in-box sampling block, refined_vertices (the
    single-wall version). These are the K1 witness-reproduction path.
  - cells_of / cons_for / cmp_angle + shoelace-area idiom COPIED from
    audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py (the
    frozen λ103 copy) — the loader-divergence control path.
  - Frozen loader: experiments/exp-028-hinge-expansions/run_fc1.py
    imported UNMODIFIED (guarded by __main__, λ112-verified); nets
    loaded EXACTLY as l112_bytes_sc1_census.py loads them
    (fc1.random_net(k); reps.build(net); walls from
    rep["region"]["walls"] coerced with F() AT LOAD).
  - probe_l92.py is NEVER imported (import path run_fc1 -> reps ->
    tropics -> e2b/e4 only, λ112-verified).
  - Stored exp-041 per-wall subsegment jump data read per net
    (results-net{k}.json), read-only.

ARITHMETIC: exact Fractions ONLY; every stored int/line coefficient
coerced with F() AT LOAD; guard_exact raises on any non-Fraction in a
value path (K3). Box = [-4,4]^2 (the frozen exp-041 data box; same
as λ108's witness scope and λ112's W).

NEW MACHINICS (the only new mechanics beyond λ108, per skeleton §5):
  - refined_vertices_set(cons, deleted_lines): the JOINT refined-
    vertex set V(C) of Lemma 2' (feasible pairwise intersections of
    cons ∪ deleted lines).
  - minimax_affine_xchg: the exact EXCHANGE algorithm (restricted
    exhaustive LP over an active row set + worst-violation scan;
    provably equal to λ108's full enumeration; skeleton §5 proof).
  - joint_level: d(S) per deletion level via Lemma 2'/3' + the
    rank-consistency d=0 shortcut.

Compute: ≤10 CPU-min, ONE process per invocation, run under nice 19.
"""
import importlib.util
import itertools
import json
import os
import statistics
import subprocess
import sys
import time
from fractions import Fraction as F
from itertools import combinations

ROOT = "/Users/yannikheizmann/github/research"
HERE = os.path.join(ROOT, "audits", "lambda237-multwall-compression")
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")
EXP41 = os.path.join(ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton")
EXP51 = os.path.join(ROOT, "experiments", "exp-051-h015-comparison-key-census")

# the frozen 28-net exp-038 cohort, VERBATIM from l112_bytes_sc1_census.py
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

GATE = F(1, 16)                # the frozen certified-error gate
OP_CAP_PER_NET = 3_000_000     # deterministic per-net descope cap

BOX = [(F(1), F(0), F(4)), (F(-1), F(0), F(4)),
       (F(0), F(1), F(4)), (F(0), F(-1), F(4))]   # λ108's frozen BOX

fails = []
OPS = 0
T0 = time.time()


def bar(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}: {detail}")
    if not ok:
        fails.append(tag)
    return ok


def guard_exact(*xs):
    for x in xs:
        if not isinstance(x, F):
            raise TypeError(f"non-exact value {x!r} ({type(x).__name__}) "
                            "in a certified-value path (K3)")


def allF(*xs):
    return all(isinstance(x, F) for x in xs)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps
net_eval_of = reps.net_eval
route_eval_of = reps.route_eval

with open(os.path.join(EXP51, "results-e051.json")) as fh:
    R51 = json.load(fh)["cohort"]


def netid(k):
    return "rand%02d" % k


# =====================================================================
# COPIED λ108 MACHINERY (verbatim unless a ctx parameter is added)
# =====================================================================

def patterns_at(p, wall_list, wi):
    """Both-side sign patterns at p across wall wi (λ108 copy)."""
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


def cell_vertices(lines, combo):
    """Vertices of the cell (signed lines + frozen BOX). λ108 copy."""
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


def solve_ns(Amat, bvec):
    """Exact solve of an n x n system; None if singular. λ108 copy."""
    global OPS
    OPS += 25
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
    """Rows (coeffs over (a,b,c,t), rhs) with coeffs·vars >= rhs.
    λ108 copy."""
    rows = []
    for (x, y), fv in zip(V, vals):
        rows.append(((x, y, F(1), F(1)), fv))
        rows.append(((-x, -y, F(-1), F(1)), -fv))
    return rows


def minimax_rows(rows):
    """Exact minimax affine LP by exhaustive 4-basis vertex enumeration
    over the GIVEN row set. λ108's minimax_affine, refactored to rows
    (the same algorithm, byte-identical values)."""
    global OPS
    best = None
    for quad in combinations(range(len(rows)), 4):
        sol = solve_ns([rows[i][0] for i in quad],
                       [rows[i][1] for i in quad])
        if sol is None:
            continue
        OPS += len(rows)
        ok = all(sum(cf * sv for cf, sv in zip(r[0], sol)) >= r[1]
                 for r in rows)
        if ok and (best is None or sol[3] < best[3]):
            best = sol
    return None if best is None else (best[3], (best[0], best[1], best[2]))


def minimax_affine(V, vals):
    """λ108 copy (via minimax_rows): the exhaustive enumeration."""
    return minimax_rows(lp_rows(V, vals))


def rank_inconsistent(mat):
    """Exact RREF; True iff the [1,x,y|val] system is inconsistent
    (no affine interpolant). λ108 copy."""
    global OPS
    OPS += 8 * len(mat)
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


def seg_mid(wall, u, v):
    """Midpoint of a wall subsegment (seg_of_line convention). λ108 copy."""
    t = (u + v) / 2
    a1, a2, c = wall
    if a2 != 0 and abs(a2) >= abs(a1):
        alpha, beta = -a1 / a2, -c / a2
        return (t, alpha * t + beta)
    alpha, beta = -a2 / a1, -c / a1
    return (alpha * t + beta, t)


def wall_class_and_tau(w):
    """DEAD / CK-const / SHEAF + tau from stored exp-041 subsegment
    jump data (frozen exp-042 census conventions). λ108 copy."""
    nz_jumps = []
    const_ok = True
    for s in w["subsegments"]:
        js = [tuple(F(v) for v in j) for j in s["jumps"]]
        if any(any(c != 0 for c in j) for j in js):
            if len(set(js)) > 1:
                const_ok = False
            nz_jumps.extend(js)
    nz_jumps = [j for j in nz_jumps if any(c != 0 for c in j)]
    if not nz_jumps:
        return "DEAD", F(0), const_ok
    tau = max(max(abs(c) for c in j) for j in nz_jumps)
    cls = "CK-const" if len(set(nz_jumps)) == 1 else "SHEAF"
    return cls, tau, const_ok


def j234_clean(ctx, wi, seg):
    """J2-J4 no-op glue check for one zero subsegment. λ108 copy,
    generalized per net (walls/tbl/terms from ctx)."""
    p = seg_mid(ctx["walls"][wi], F(seg["u"]), F(seg["v"]))
    piL_, piR_ = patterns_at(p, ctx["walls"], wi)
    tbl, terms = ctx["tbl"], ctx["terms"]
    if piL_ not in tbl or piR_ not in tbl:
        return False
    tL, tR = terms[tbl[piL_]], terms[tbl[piR_]]
    return (tR[0][0] - tL[0][0] == F(0) and tR[0][1] - tL[0][1] == F(0)
            and tL == tR)


def offbox_verify(ctx, wi):
    """Off-box wall: sample 5 interior points of the in-box line
    portion; every crossing sample must show J2-J4-identical terms.
    λ108's M9 off-box block, generalized per net."""
    walls = ctx["walls"]
    a1, a2, c = walls[wi]
    BOXLO, BOXHI = F(-4), F(4)
    if a2 != 0 and abs(a2) >= abs(a1):
        alpha, beta = -a1 / a2, -c / a2
        tlo, thi = BOXLO, BOXHI
        if alpha == 0:
            if not (BOXLO <= beta <= BOXHI):
                return True     # line misses the box entirely
        else:
            t1, t2 = (BOXLO - beta) / alpha, (BOXHI - beta) / alpha
            tlo, thi = max(BOXLO, min(t1, t2)), min(BOXHI, max(t1, t2))
        axis = 0
    else:
        alpha, beta = -a2 / a1, -c / a1
        tlo, thi = BOXLO, BOXHI
        if alpha == 0:
            if not (BOXLO <= beta <= BOXHI):
                return True
        else:
            t1, t2 = (BOXLO - beta) / alpha, (BOXHI - beta) / alpha
            tlo, thi = max(BOXLO, min(t1, t2)), min(BOXHI, max(t1, t2))
        axis = 1
    if tlo > thi:
        return True
    tbl, terms = ctx["tbl"], ctx["terms"]
    for k in (1, 2, 3, 4, 5):
        t = tlo + (thi - tlo) * F(k, 6)
        if axis == 0:
            p = (t, alpha * t + beta)
        else:
            p = (alpha * t + beta, t)
        piL_, piR_ = patterns_at(p, walls, wi)
        if piL_ not in tbl or piR_ not in tbl \
                or terms[tbl[piL_]] != terms[tbl[piR_]]:
            return False
    return True


def refined_vertices_single(reduced_walls, combo, wall_line):
    """Vertices of the coarsened cell + the deleted wall's crossings of
    its boundary. λ108 copy (the single-wall refined-vertex set)."""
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


# =====================================================================
# COPIED λ112 MACHINERY (cells_of / cons_for / cmp_angle / shoelace)
# =====================================================================

def cons_for(lines, combo):
    cs = []
    for (a, b, c), s in zip(lines, combo):
        cs.append((a, b, c) if s else (-a, -b, -c))
    return cs + list(BOX)


def cells_of(lines):
    """Full-dimensional cells of the line arrangement on the frozen
    box. λ112/λ103 copy (box = the frozen BOX)."""
    global OPS
    out = []
    for combo in itertools.product((0, 1), repeat=len(lines)):
        cons = cons_for(lines, combo)
        pts = []
        n = len(cons)
        for i in range(n):
            for j in range(i + 1, n):
                (A1, B1, C1), (A2, B2, C2) = cons[i], cons[j]
                det = A1 * B2 - A2 * B1
                if det == 0:
                    continue
                x = ((-C1) * B2 - B1 * (-C2)) / det
                y = (A1 * (-C2) - (-C1) * A2) / det
                if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
                    pts.append((x, y))
        pts = list(dict.fromkeys(pts))
        full = False
        for a, b, c in itertools.combinations(pts, 3):
            if (b[0] - a[0]) * (c[1] - a[1]) - \
               (b[1] - a[1]) * (c[0] - a[0]) != 0:
                full = True
                break
        if full:
            OPS += 4 * n
            out.append(combo)
    return out


def cmp_angle(v, w):
    def half(u):
        x, y = u
        if y > 0 or (y == 0 and x > 0):
            return 0
        return 1
    hv, hw = half(v), half(w)
    if hv != hw:
        return -1 if hv < hw else 1
    cross = v[0] * w[1] - v[1] * w[0]
    if cross > 0:
        return -1
    if cross < 0:
        return 1
    return 0


def poly_area(verts):
    """Exact area of a convex cell given its feasible point list
    (angle-sorted shoelace; boundary points harmless). λ112's
    integral_over_W idiom, area-only adaptation."""
    assert len(verts) >= 3, "full-dim cell with <3 points"
    import functools
    c0 = (sum(p[0] for p in verts) / len(verts),
          sum(p[1] for p in verts) / len(verts))
    vs = sorted(verts, key=functools.cmp_to_key(
        lambda p, q: cmp_angle((p[0] - c0[0], p[1] - c0[1]),
                               (q[0] - c0[0], q[1] - c0[1]))))
    A2 = sum(vs[i][0] * vs[(i + 1) % len(vs)][1]
             - vs[(i + 1) % len(vs)][0] * vs[i][1]
             for i in range(len(vs)))
    assert A2 != 0, "degenerate cell ring"
    return abs(A2) / 2


# =====================================================================
# NEW MACHINERY (skeleton §1/§5): the joint refined-vertex set, the
# exact exchange LP, per-wall singles, joint levels, the ladder
# =====================================================================

def refined_vertices_set(cons, dels):
    """V(C) of Lemma 2': all feasible pairwise intersections of the
    cell's constraints cons with each other and with the deleted-wall
    lines dels. (Deleted lines impose NO feasibility constraint —
    points need only lie in C.)"""
    global OPS
    lines = list(cons) + list(dels)
    pts = []
    n = len(lines)
    for i in range(n):
        for j in range(i + 1, n):
            (A1, B1, C1), (A2, B2, C2) = lines[i], lines[j]
            det = A1 * B2 - A2 * B1
            if det == 0:
                continue
            x = ((-C1) * B2 - B1 * (-C2)) / det
            y = (A1 * (-C2) - (-C1) * A2) / det
            if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
                pts.append((x, y))
    OPS += 4 * n * n
    return sorted(set(pts))


def line_meets_closure(line, cell_pts):
    """Does the line meet the convex cell? (affine eval over a convex
    polytope attains min/max at vertices)"""
    a, b, c = line
    ev = [a * x + b * y + c for (x, y) in cell_pts]
    return min(ev) <= 0 <= max(ev)


def _seed3(V):
    """3 non-collinear refined vertices, deterministic pick: v0 =
    first; v1 = farthest from v0; v2 = farthest from line(v0, v1)."""
    v0 = V[0]
    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    v1 = max(V, key=lambda p: (d2(p, v0),))
    best = None
    for p in V:
        cr = (v1[0] - v0[0]) * (p[1] - v0[1]) \
            - (v1[1] - v0[1]) * (p[0] - v0[0])
        if best is None or abs(cr) > best[0]:
            best = (abs(cr), p)
    assert best is not None and best[0] != 0, \
        f"no 3 non-collinear vertices in {V} (full-dim cell required)"
    return [V.index(v0), V.index(v1), V.index(best[1])]


def minimax_affine_xchg(V, vals):
    """The exact EXCHANGE algorithm (skeleton §5). Provably equal to
    λ108's exhaustive enumeration; returns (d, (a,b,c), n_active_rows).
    """
    global OPS
    guard_exact(*vals)
    for (x, y) in V:
        guard_exact(x, y)
    m = len(V)
    allrows = lp_rows(V, vals)
    idx = _seed3(V)
    active = []
    for i in idx:
        active += [2 * i, 2 * i + 1]
    while True:
        res = minimax_rows([allrows[i] for i in active])
        assert res is not None, \
            "restricted LP returned no basis vertex (lineality bug)"
        d, g = res
        guard_exact(d, *g)
        worst_v = F(0)
        worst_ri = -1
        gv = (g[0], g[1], g[2], d)
        for ri, (coef, rhs) in enumerate(allrows):
            lhs = sum(cf * sv for cf, sv in zip(coef, gv))
            viol = rhs - lhs
            if viol > worst_v:
                worst_v, worst_ri = viol, ri
        OPS += 2 * m
        if worst_v <= 0:
            return d, g, len(active)
        assert worst_ri not in active, "active row re-violated (bug)"
        active.append(worst_ri)
        assert len(active) <= 2 * m + 2, "exchange failed to terminate"


def cell_minimax(V, fV):
    """Per-cell exact minimax (skeleton §5): rank-consistency d=0
    shortcut; |V|<=8 -> λ108 exhaustive; else exchange. Returns
    (d, argmin-or-None, affine_bool)."""
    guard_exact(*fV)
    mat = [[F(1), x, y, val] for (x, y), val in zip(V, fV)]
    if not rank_inconsistent(mat):
        return F(0), None, True
    if len(V) <= 8:
        d, g = minimax_affine(V, fV)
    else:
        d, g, _na = minimax_affine_xchg(V, fV)
    guard_exact(d, *g)
    return d, g, False


def build_ctx(k):
    net, _ = fc1.random_net(k)
    rep = reps.build(net)
    region = rep["region"]
    walls = [tuple(F(v) for v in w) for w in region["walls"]]
    with open(os.path.join(EXP41, "results-net%d.json" % k)) as fh:
        stored = json.load(fh)["ground"]["walls"]
    return {"k": k, "nid": netid(k), "net": net, "rep": rep,
            "walls": walls, "stored": stored,
            "tbl": region["table"], "terms": region["terms"],
            "pieces": region["pieces"]}


def single_wall_error(ctx, wi):
    """Per-wall single-wall certified error d({w}) — the λ108 M9
    idiom, generalized per net. Returns (d_w, cls, tau, details,
    zero_ok)."""
    walls, stored, net = ctx["walls"], ctx["stored"], ctx["net"]
    w = stored[wi]
    if not w.get("on_box") or w.get("n_subseg", 0) == 0:
        ok = offbox_verify(ctx, wi)
        return F(0), "off-box", None, [], ok
    cls, tau, const_ok = wall_class_and_tau(w)
    subs = w["subsegments"]
    zero_ok = all(j234_clean(ctx, wi, s) for s in subs
                  if not s["any_nonzero"])
    if not any(s["any_nonzero"] for s in subs):
        return F(0), cls, tau, [], zero_ok     # DEAD wall
    ds = []
    details = []
    seen = set()
    for s in subs:
        if not s["any_nonzero"]:
            continue
        p = seg_mid(walls[wi], F(s["u"]), F(s["v"]))
        red = [wll for wj, wll in enumerate(walls) if wj != wi]
        combo = tuple(1 if (a * p[0] + b * p[1] + c) >= 0 else 0
                      for (a, b, c) in red)
        Vcell, _cvs = refined_vertices_single(red, combo, walls[wi])
        key = tuple(Vcell)
        if key in seen:
            continue
        seen.add(key)
        fcell = [net_eval_of(net, v) for v in Vcell]
        dcell, gcell, aff = cell_minimax(Vcell, fcell)
        guard_exact(dcell)
        ds.append(dcell)
        details.append({"V": [(str(x), str(y)) for x, y in Vcell],
                        "d": str(dcell),
                        "argmin": None if aff else
                        [str(c) for c in gcell]})
    d_w = max(ds)
    return d_w, cls, tau, details, zero_ok


def joint_level(ctx, S):
    """d(S_k) via Lemma 2'/3' + structure counts. Returns
    (d_S, n_cells, cell_records, area)."""
    global OPS
    walls, net = ctx["walls"], ctx["net"]
    remaining = [walls[i] for i in range(len(walls)) if i not in S]
    combos = cells_of(remaining)
    d_S = F(0)
    records = []
    area = F(0)
    for combo in combos:
        verts = cell_vertices(remaining, combo)
        area += poly_area(verts)
        cons = cons_for(remaining, combo)
        D = [walls[i] for i in S
             if line_meets_closure(walls[i], verts)]
        if not D:
            records.append({"zero": True})
            continue
        V = refined_vertices_set(cons, D)
        assert len(V) >= 3, "crossed cell with <3 refined vertices"
        fV = [net_eval_of(net, v) for v in V]
        d_C, g, aff = cell_minimax(V, fV)
        guard_exact(d_C)
        d_S = max(d_S, d_C)
        records.append({"zero": False, "nV": len(V),
                        "V": [(str(x), str(y)) for x, y in V],
                        "f": [str(v) for v in fV],
                        "d": str(d_C), "affine": aff,
                        "argmin": None if aff else [str(c) for c in g]})
    return d_S, len(combos), records, area


def ladder_for_net(ctx):
    """The frozen per-net compression curve (skeleton §2)."""
    walls, stored = ctx["walls"], ctx["stored"]
    n = len(walls)
    singles = []
    d_w = []
    for wi in range(n):
        d_, cls, tau, details, zero_ok = single_wall_error(ctx, wi)
        guard_exact(d_)
        singles.append({"idx": wi,
                        "line": [str(c) for c in walls[wi]],
                        "class": cls,
                        "tau": None if tau is None else str(tau),
                        "d": str(d_), "zero_ok": zero_ok,
                        "cells": details})
        d_w.append(d_)
    order = sorted(range(n), key=lambda i: (d_w[i], i))
    levels = []
    monotone_ok = True
    joint_ge_single_ok = True
    descoped = False
    gate_exit = None
    k_star = None
    prev_d = F(0)
    S = []
    ops_at_net_start = OPS
    for k in range(0, n + 1):
        if k == 0:
            combos = cells_of(walls)
            area = sum(poly_area(cell_vertices(walls, c)) for c in combos)
            levels.append({"k": 0, "S": [], "walls_left": n,
                           "n_cells": len(combos), "n_zero_cells": None,
                           "d": "0", "area": str(area),
                           "cells": [], "computed": True})
            k_star = 0
            prev_d = F(0)
            continue
        S.append(order[k - 1])
        d_S, n_cells, records, area = joint_level(ctx, tuple(S))
        guard_exact(d_S)
        n_zero = sum(1 for r in records if r.get("zero")
                     or r.get("affine"))
        levels.append({"k": k, "S": list(S), "walls_left": n - k,
                       "n_cells": n_cells, "n_zero_cells": n_zero,
                       "d": str(d_S), "area": str(area),
                       "cells": records, "computed": True})
        if d_S < prev_d:
            monotone_ok = False     # K6: recorded, run reports FAIL
        if d_S < max(d_w[i] for i in S):
            joint_ge_single_ok = False   # K6
        prev_d = d_S
        if d_S <= GATE:
            k_star = k
        elif gate_exit is None:
            gate_exit = k
            break                       # frozen stopping rule
        if OPS - ops_at_net_start > OP_CAP_PER_NET:
            descoped = True
            break
    bytes_after = None
    if k_star is not None:
        lv = levels[k_star]
        bytes_after = 16 * 3 * (lv["n_cells"] + lv["walls_left"]) \
            + 2 ** lv["walls_left"] + 8
    reached_3 = (n >= 3 and any(l["k"] == 3 for l in levels)
                 and F(levels[3]["d"]) <= GATE)
    return {"net": ctx["nid"], "n_walls": n,
            "pieces": ctx["pieces"],
            "walls": [[str(c) for c in w] for w in walls],
            "singles": singles, "order": order, "levels": levels,
            "gate_exit": gate_exit, "k_star": k_star,
            "shed_fraction": None if k_star is None
            else str(F(k_star, n)),
            "reached_3wall": reached_3,
            "bytes_after_kstar": bytes_after,
            "n_walls_frozen_e051": R51[ctx["nid"]]["n_walls"],
            "descoped": descoped,
            "monotone_ok": monotone_ok,
            "joint_ge_single_ok": joint_ge_single_ok}


# =====================================================================
# THE WRITER (K3/K4 guards; RED-controlled in the smoke battery)
# =====================================================================

TOP_KEYS = {"mode", "prereg_commit", "cohort_nets", "nets", "bars",
            "headline", "clock", "notes"}
BAR_KEYS = {"median_shed", "min_shed", "max_shed", "n_reach_3wall",
            "bar_A_median_ge_25pct", "bar_B_median_lt_25pct",
            "bar_B_lt_half_reach_3wall", "verdict",
            "shed_fractions_by_net", "census_zero_total", "census_bad"}


def check_payload(payload):
    """K4 structural guard (per-net keyed only; no pooled curves; the
    only cohort numbers are the frozen bar statistics) + K3 (every
    reported error a Fraction string with its vertex set recorded)."""
    assert set(payload.keys()) <= TOP_KEYS, \
        f"unexpected top-level keys: {set(payload) - TOP_KEYS}"
    assert "cohort_curve" not in payload, "pooled curve (K4)"
    assert isinstance(payload.get("nets", {}), dict)
    for nid, rec in payload["nets"].items():
        assert isinstance(nid, str) and nid.startswith("rand"), nid
        for sgl in rec["singles"]:
            F(sgl["d"])                       # K3: parses, round-trips
            for c in sgl["cells"]:
                assert isinstance(c["V"], list) and len(c["V"]) >= 1
                F(c["d"])
        for lvl in rec["levels"]:
            F(lvl["d"])
            if lvl["k"] == 0:
                continue
            for c in lvl["cells"]:
                if c.get("zero"):
                    continue
                assert isinstance(c["V"], list) and len(c["V"]) >= 3, \
                    "K3: certified error without recorded vertex set"
                F(c["d"])
    if "bars" in payload:
        assert set(payload["bars"].keys()) <= BAR_KEYS, \
            f"unexpected bar keys: {set(payload['bars']) - BAR_KEYS}"


def write_results(payload, path):
    check_payload(payload)
    with open(path, "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(path) as fh:
        back = json.load(fh)
    assert back["mode"] == payload["mode"]


# =====================================================================
# THE SMOKE BATTERY (skeleton §6; ALL must pass before production)
# =====================================================================

# frozen predictions from the λ108 report (M9 table) — the K1 anchor
EXPECT_NET2 = [("off-box", None, "0"),
               ("CK-const", "1/4", "3/28"),
               ("CK-const", "55/18", "55/72"),
               ("CK-const", "55/18", "2387/3888"),
               ("CK-const", "11/6", "6545/13092"),
               ("CK-const", "11/4", "3/7"),
               ("CK-const", "11/4", "7/36")]


def j1_ok(ctx):
    stored_lines = [tuple(F(v) for v in w["line"]) for w in ctx["stored"]]
    return stored_lines == ctx["walls"]


def smoke():
    print("== λ237 SMOKE BATTERY ==")
    ctx2 = build_ctx(2)
    net, rep, walls = ctx2["net"], ctx2["rep"], ctx2["walls"]

    # ---- S1: witness + net-2 table + exchange==exhaustive -----------
    singles = [single_wall_error(ctx2, wi) for wi in range(len(walls))]
    ok = all((cls == EXPECT_NET2[wi][0]
              and (EXPECT_NET2[wi][1] is None
                   or str(tau) == EXPECT_NET2[wi][1])
              and str(d) == EXPECT_NET2[wi][2])
             for wi, (d, cls, tau, det, zok) in enumerate(singles))
    bar("S1a-witness-table", ok,
        "net-2 per-wall (class,tau,d) == λ108 report values "
        f"{[(str(d), cls) for d, cls, *_ in singles]}")

    w4 = F(singles[4][0])
    bar("S1b-witness-byteexact", w4 == F(6545, 13092),
        f"net 2 wall 4 d = {w4} == 6545/13092 byte-exact")

    d_S4, n_cells, recs, area = joint_level(ctx2, (4,))
    bar("S1c-joint-singleton", d_S4 == F(6545, 13092) and area == 64,
        f"joint path S={{4}}: d = {d_S4}, area {area}, "
        f"{n_cells} coarsened cells")

    # witness V via the two engines (λ108 M2b idiom)
    det4 = singles[4][3][0]
    V4 = [(F(x), F(y)) for x, y in det4["V"]]
    fV4 = [net_eval_of(net, v) for v in V4]
    rout_ok = all(route_eval_of(net, rep, v) == fv
                  for v, fv in zip(V4, fV4))
    bar("S1d-two-engines", rout_ok and len(V4) == 6,
        f"route_eval == net_eval on all {len(V4)} witness vertices")

    xchg_ok = True
    n_x = 0
    for wi, (d, cls, tau, det, zok) in enumerate(singles):
        for cellrec in det:
            Vc = [(F(x), F(y)) for x, y in cellrec["V"]]
            fc = [net_eval_of(net, v) for v in Vc]
            d_ex, _g = minimax_affine(Vc, fc)
            d_xx, _g2, _na = minimax_affine_xchg(Vc, fc)
            n_x += 1
            if d_ex != d_xx:
                xchg_ok = False
    bar("S1e-exchange==exhaustive", xchg_ok and n_x >= 6,
        f"exchange LP == λ108 exhaustive enumeration on {n_x} "
        "net-2 merged cells (values byte-identical)")

    # ---- S2: census scope + J1 --------------------------------------
    z2 = [s for w in ctx2["stored"] if not (not w.get("on_box")
          or w.get("n_subseg", 0) == 0) for s in w["subsegments"]
          if not s["any_nonzero"]]
    clean2 = all(j234_clean(ctx2, wi, s)
                 for wi, w in enumerate(ctx2["stored"])
                 if not (not w.get("on_box") or w.get("n_subseg", 0) == 0)
                 for s in w["subsegments"] if not s["any_nonzero"])
    bar("S2a-zero-stratum-net2", len(z2) == 14 and clean2,
        f"net 2 zero subsegments: {len(z2)}/14 J2-J4 clean")
    j1s = {k: j1_ok(build_ctx(k)) for k in (2, 11, 27)}
    bar("S2b-J1-order-join", all(j1s.values()),
        f"J1 stored==rebuilt wall lists in order on {j1s}")

    # ---- S3: RED controls, one per falsifier class ------------------
    fV_bad = list(fV4)
    fV_bad[0] = fV_bad[0] + 1
    d_bad, _g, _a = cell_minimax(V4, fV_bad)
    bar("S3a-K1-RED", d_bad != F(6545, 13092),
        f"corrupted witness f-value -> LP value CHANGES ({d_bad}) — "
        "machinery is input-sensitive (does not return constants)")

    try:
        cell_minimax(V4, [0.5] + fV4[1:])
        float_caught = False
    except (TypeError, AssertionError):
        float_caught = True
    bar("S3b-K3-RED-float", float_caught,
        "float in a value path REJECTED by the exactness guard")

    bad_payload = {"mode": "smoke", "nets": {}, "bars": {},
                   "cohort_curve": [1, 2, 3]}
    try:
        write_results(bad_payload, os.path.join(HERE, "tmp-RED.json"))
        pooled_caught = False
    except AssertionError:
        pooled_caught = True
    bar("S3c-K4-RED-pooled", pooled_caught,
        "pooled cohort curve payload REJECTED by the K4 structural "
        "guard")

    rec2 = ladder_for_net(ctx2)
    bad_k3 = json.loads(json.dumps(rec2))
    bad_k3["levels"][1]["cells"] = [{"zero": False, "nV": 3,
                                     "V": [], "f": [], "d": "1/2",
                                     "affine": False, "argmin": None}]
    try:
        write_results({"mode": "smoke", "nets": {"rand02": bad_k3}},
                      os.path.join(HERE, "tmp-RED.json"))
        novtx_caught = False
    except AssertionError:
        novtx_caught = True
    bar("S3d-K3-RED-novtx", novtx_caught,
        "certified error without a recorded vertex set REJECTED")

    bar("S3e-K5-RED-cohort", "rand13" not in R51 and len(R51) == 28,
        "rand13 absent from the frozen e051 columns (a divergent "
        "cohort id WOULD fire the control)")
    ctx3 = build_ctx(3)
    crossed = [tuple(F(v) for v in w["line"]) for w in ctx2["stored"]] \
        == ctx3["walls"]
    bar("S3f-K5-RED-j1", not crossed,
        "crossed J1 (net 2 rep vs net 3 stored lines) correctly FAILS")

    # ---- S4: determinism ---------------------------------------------
    rec_a = ladder_for_net(build_ctx(2))
    rec_b = ladder_for_net(build_ctx(2))
    bar("S4-determinism", json.dumps(rec_a) == json.dumps(rec_b),
        "net-2 pipeline run twice: serialized records byte-identical")

    # ---- S5: production write end-to-end ----------------------------
    payload = {"mode": "smoke", "prereg_commit": "3f85287",
               "cohort_nets": [2], "nets": {"rand02": rec_a},
               "bars": {}, "notes": "smoke battery artifact",
               "clock": {"date_start": stamp(), "date_end": stamp(),
                         "wall_s": time.time() - T0}}
    write_results(payload, os.path.join(HERE, "results-l237-SMOKE.json"))
    with open(os.path.join(HERE, "results-l237-SMOKE.json")) as fh:
        back = json.load(fh)
    bar("S5-write-e2e", back["mode"] == "smoke"
        and "rand02" in back["nets"]
        and len(back["nets"]["rand02"]["levels"]) >= 2,
        "results-l237-SMOKE.json written through the production "
        "writer, parsed back, keys verified")

    print(f"\nsmoke wall {time.time() - T0:.1f}s")
    if fails:
        print(f"SMOKE VERDICT: FAILURES {fails} — production FORBIDDEN")
        raise SystemExit(1)
    print("SMOKE VERDICT: ALL PASS — production may proceed")


def stamp():
    return subprocess.run(["date"], capture_output=True,
                          text=True).stdout.strip()


# =====================================================================
# THE REGISTERED PRODUCTION RUN
# =====================================================================

def production():
    print("== λ237 REGISTERED RUN (prereg 3f85287; frozen bars) ==")
    print(f"clock start: {stamp()}")
    nets_out = {}
    j1_all = True
    wc_all = True
    area_all = True
    census_total = 0
    census_bad = 0
    per_net_zero = {}
    for k in NETS:
        ctx = build_ctx(k)
        if not j1_ok(ctx):
            j1_all = False
        if len(ctx["walls"]) != R51[ctx["nid"]]["n_walls"]:
            wc_all = False
        for wi, w in enumerate(ctx["stored"]):
            if not w.get("on_box") or w.get("n_subseg", 0) == 0:
                continue
            for s in w["subsegments"]:
                if not s["any_nonzero"]:
                    census_total += 1
                    if not j234_clean(ctx, wi, s):
                        census_bad += 1
        per_net_zero[k] = sum(
            len([s for s in w["subsegments"] if not s["any_nonzero"]])
            for w in ctx["stored"]
            if not (not w.get("on_box") or w.get("n_subseg", 0) == 0))
        rec = ladder_for_net(ctx)
        for lvl in rec["levels"]:
            if F(lvl["area"]) != 64:
                area_all = False
        nets_out[ctx["nid"]] = rec
        print(f"  {ctx['nid']}: n={rec['n_walls']} "
              f"k*={rec['k_star']} "
              f"shed={rec['shed_fraction']} "
              f"levels={len(rec['levels'])} "
              f"gate_exit={rec['gate_exit']} "
              f"reach3={rec['reached_3wall']} "
              f"({time.time() - T0:.0f}s)")

    # ---- P-bars ------------------------------------------------------
    n2 = nets_out["rand02"]
    w4 = F(n2["singles"][4]["d"])
    bar("P1-witness", w4 == F(6545, 13092),
        f"K1: net 2 wall 4 single-wall error {w4} == 6545/13092")
    tbl_ok = all(
        (n2["singles"][wi]["class"] == EXPECT_NET2[wi][0]
         and str(n2["singles"][wi]["d"]) == EXPECT_NET2[wi][2])
        for wi in range(len(EXPECT_NET2)))
    bar("P2-net2-table", tbl_ok,
        "K1: full net-2 per-wall table == λ108 report values")
    bar("P3-J1-28", j1_all, "J1 order join 28/28")
    bar("P4-wallcounts-28", wc_all,
        "rep wall counts == exp-051 frozen column 28/28")
    bar("P5-census-231", census_total == 231 and census_bad == 0,
        f"K2: zero-jump stratum {census_total}/231 verified J2-J4 "
        f"clean ({census_bad} failures)")
    mono = all(r["monotone_ok"] for r in nets_out.values())
    jge = all(r["joint_ge_single_ok"] for r in nets_out.values())
    bar("P6-monotone", mono, "K6: every ladder nondecreasing")
    bar("P7-joint>=single", jge,
        "K6: d(S_k) >= max single-wall error in S_k at every level")
    bar("P8-area-64", area_all,
        "cell-area coverage == 64 exactly at every computed level")
    reach3_known = all(
        r["n_walls"] < 3 or any(l["k"] == 3 for l in r["levels"])
        or r["gate_exit"] is not None or r["descoped"]
        for r in nets_out.values())
    bar("P9-3wall-known", reach3_known,
        "d(S_3) computed (or non-reach inferred by proved monotonicity "
        "from a gate exit at k < 3) for every net with n_walls >= 3; "
        "a pre-level-3 descope without gate exit would be recorded")

    # ---- frozen bars (skeleton §3) ------------------------------------
    sheds = {nid: F(r["shed_fraction"]) if r["shed_fraction"] is not None
             else None for nid, r in nets_out.items()}
    missing = [nid for nid, s in sheds.items() if s is None]
    assert not missing, f"nets without a shed fraction: {missing}"
    vals = sorted(sheds.values())
    med = statistics.median(list(sheds.values()))
    n_reach3 = sum(1 for r in nets_out.values() if r["reached_3wall"])
    barA = med >= F(1, 4)
    barB1 = med < F(1, 4)
    barB2 = n_reach3 < 14
    if barA and not barB2:
        verdict = "SUBSTANTIAL (A)"
    elif barB1 and barB2:
        verdict = "CONFINED (B)"
    elif barA and barB2:
        verdict = "MIXED (honest middle: median >= 25% but fewer " \
                  "than half the nets reach 3-wall deletion)"
    else:
        verdict = "MIXED (honest middle: median < 25% but at least " \
                  "half the nets reach 3-wall deletion)"
    bars_out = {"median_shed": str(med),
                "min_shed": str(vals[0]), "max_shed": str(vals[-1]),
                "n_reach_3wall": n_reach3,
                "bar_A_median_ge_25pct": barA,
                "bar_B_median_lt_25pct": barB1,
                "bar_B_lt_half_reach_3wall": barB2,
                "verdict": verdict,
                "shed_fractions_by_net": {nid: str(s)
                                          for nid, s in sheds.items()},
                "census_zero_total": census_total,
                "census_bad": census_bad}

    print("\n== FROZEN BARS (gate = 1/16) ==")
    print(f"median shed fraction = {med} = {float(med):.4f} "
          f"({' >= ' if barA else ' < '} 25%)")
    print(f"range = [{vals[0]}, {vals[-1]}] "
          f"= [{float(vals[0]):.4f}, {float(vals[-1]):.4f}]")
    print(f"nets reaching 3-wall deletion under the gate: "
          f"{n_reach3}/28 ({' >= ' if not barB2 else ' < '} 14)")
    print(f"VERDICT: {verdict}")
    print(f"per-net zero-subsegment census: {per_net_zero} "
          f"(sum {sum(per_net_zero.values())})")

    payload = {"mode": "production", "prereg_commit": "3f85287",
               "cohort_nets": NETS, "nets": nets_out,
               "bars": bars_out,
               "headline": {
                   "gate": "1/16",
                   "median_shed_at_gate": str(med),
                   "range": [str(vals[0]), str(vals[-1])],
                   "n_reach_3wall": n_reach3},
               "clock": {"date_start": None, "date_end": None,
                         "wall_s": time.time() - T0}}
    # P10: the writer's K4/K3 guards run inside write_results
    payload["clock"]["date_end"] = stamp()
    write_results(payload, os.path.join(HERE, "results-l237.json"))
    print(f"clock end: {stamp()}")
    print(f"wall {time.time() - T0:.1f}s; op-counter {OPS}")
    if fails:
        print(f"\nRUN VERDICT: P-BAR FAILURES {fails} — recorded, "
              "not retro-fitted")
        raise SystemExit(1)
    print("\nRUN COMPLETE — all P-bars PASS; results-l237.json written")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "--smoke"
    if mode == "--smoke":
        smoke()
    elif mode == "--production":
        production()
    else:
        raise SystemExit(f"unknown mode {mode}")
