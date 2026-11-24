#!/usr/bin/env python3
"""H034 executor — the distributional query axis over the compiled
locator. PREREGISTRATION: skeleton.md in this directory, frozen at
commits c3c44e1 + e83eddb (dated pre-run correction: training counts
by direct partition membership) BEFORE this implementation existed.

MACHINERY PROVENANCE (read-only, frozen; INSTR-SRC byte-identity to
HEAD verified in-process, P0):
  - experiments/exp-024-trained-net-scale-probe/census.py  (corpus,
    task data, training conventions)
  - audits/wp-harness-protocol/executor.py  (rebuild_corpus,
    loader_controls, build_ipnet, certified_error, canon_line)
  - audits/lambda115-point-location/run_pointloc.py  (NOTE-7's cell
    partition `rederive_cells`, compiled locator `build_structure` +
    `eval_S`, forward pass `eval_D`, the frozen op counters)
  - transitively: exp-028/run_fc1.py, exp-018/reps.py.
reps.build is deliberately NOT run (up to 67 min/net here); the
partition is certified directly on B (P-area/P-disj/P-term/P-cover).
Cell terms carry the census dated correction (tb + b3).

EXACTNESS: exact Fractions everywhere in values; floats only in
entropy log2 costs and display rounding. Determinism: the FULL
registered computation runs twice in-process; byte-identical
serialization required (R-det).
"""
import importlib.util
import json
import math
import os
import statistics
import subprocess
import sys
import time
from fractions import Fraction as F
from math import gcd, log2

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    ok = bool(cond)
    if not ok:
        FAILS.append(msg)
        print(f"  FAIL  {msg}", flush=True)
    return ok


def kill(msg):
    print(f"  KILL: {msg}", flush=True)
    raise SystemExit(3)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---- P0: INSTR-SRC byte-identity to HEAD --------------------------------

INSTR_FILES = [
    "experiments/exp-024-trained-net-scale-probe/census.py",
    "audits/wp-harness-protocol/executor.py",
    "audits/lambda115-point-location/run_pointloc.py",
    "experiments/exp-028-hinge-expansions/run_fc1.py",
    "experiments/exp-018-exact-rep-efficiency/reps.py",
]


def instr_src_checks():
    for rel in INSTR_FILES:
        disk = open(os.path.join(ROOT, rel), "rb").read()
        head = subprocess.run(["git", "-C", ROOT, "show", "HEAD:" + rel],
                              capture_output=True).stdout
        if not check(disk == head, f"P0 INSTR-SRC: {rel} differs from HEAD"):
            kill(f"P0 INSTR-SRC: {rel} differs from HEAD")


# ---- the frozen harness, imported (never re-transcribed) -----------------

WPH = _load("wph_h034", os.path.join(ROOT, "audits",
                                     "wp-harness-protocol", "executor.py"))
CEN = WPH.CEN
rp = CEN.rp
PL = _load("pl115_h034", os.path.join(
    ROOT, "audits", "lambda115-point-location", "run_pointloc.py"))
reps = PL.reps

# WP-P6's frozen NONCONST list, imported as frozen DATA (cited source:
# audits/wp-p6-flow-density/executor.py, module constant NONCONST).
NONCONST_FROZEN = ["pwl3-a0-s0", "pwl3-a0-s1", "pwl3-a0-s2", "pwl3-a2-s0",
                   "pwl3-a2-s2", "xor4-a0-s0", "xor4-a0-s1", "xor4-a0-s2",
                   "xor4-a1-s0", "xor4-a1-s2", "xor4-a2-s1", "fold-a0-s0",
                   "fold-a0-s1", "fold-a0-s2", "fold-a1-s0", "fold-a1-s2",
                   "fold-a2-s0", "fold-a2-s2", "bump-a0-s1", "bump-a1-s0",
                   "bump-a1-s1", "bump-a2-s1"]

B_HALFPLANES = [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(2)),
               ((F(0), F(1)), F(2)), ((F(0), F(-1)), F(2))]
B_RECT = [(F(-2), F(-2)), (F(2), F(-2)), (F(2), F(2)), (F(-2), F(2))]


# ---- exact polygon machinery (probe mechanics; declared in skeleton §3) --

def clip_poly(poly, a, bb):
    """Sutherland-Hodgman clip of convex polygon to a.x <= bb (exact)."""
    if not poly:
        return []
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        dp = a[0] * p[0] + a[1] * p[1] - bb
        dq = a[0] * q[0] + a[1] * q[1] - bb
        if dp <= 0:
            out.append(p)
            if dq > 0:
                t = dp / (dp - dq)
                out.append((p[0] + t * (q[0] - p[0]),
                            p[1] + t * (q[1] - p[1])))
        elif dq <= 0:
            t = dp / (dp - dq)
            out.append((p[0] + t * (q[0] - p[0]),
                        p[1] + t * (q[1] - p[1])))
    return out


def clip_to_B(poly):
    for (a, bb) in B_HALFPLANES:
        poly = clip_poly(poly, a, bb)
        if not poly:
            break
    return poly


def poly_area(poly):
    if len(poly) < 3:
        return F(0)
    s = F(0)
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        s += p[0] * q[1] - q[0] * p[1]
    return abs(s) / 2


def interior_point(poly):
    n = len(poly)
    sx = poly[0][0]
    for p in poly[1:]:
        sx = sx + p[0]
    sy = poly[0][1]
    for p in poly[1:]:
        sy = sy + p[1]
    return (sx / n, sy / n)


def canon_from_cons(a, bb):
    """Constraint line a.x = bb -> canonical integer triple (A1,A2,C)
    with line A1.x + A2.y + C = 0 (the imported canon_line idiom)."""
    L = 1
    for v in (a[0], a[1], bb):
        d = v.denominator
        L = L * d // gcd(L, d)
    A1 = a[0] * L
    A2 = a[1] * L
    C = -bb * L
    assert A1.denominator == 1 and A2.denominator == 1 and C.denominator == 1
    return WPH.canon_line(int(A1), int(A2), int(C))


# ---- the greedy probability-weighted comparison locator (skeleton §5) ----

def build_tree(brel, masses, lines, sides):
    """Greedy entropy-style comparison tree. sides[i][li] = (min,max)
    of line li over cell i's FULL polygon vertices. Returns
    (tree, depths {brel idx -> depth}, leaves [(brel idx, path)])."""
    depths = {}
    leaves = []

    def rec(idxs, depth, path):
        if len(idxs) == 1:
            depths[idxs[0]] = depth
            leaves.append((idxs[0], path))
            return ("L", idxs[0])
        best = None
        for li in range(len(lines)):
            minus, plus = [], []
            ok = True
            for i in idxs:
                mn, mx = sides[i][li]
                if mn < 0 < mx:                    # crosses int(cell)
                    ok = False
                    break
                (plus if mn >= 0 else minus).append(i)
            if not ok or not minus or not plus:
                continue
            imb = abs(sum(masses[i] for i in minus)
                      - sum(masses[i] for i in plus))
            key = (imb, lines[li])
            if best is None or key < best[0]:
                best = (key, li, minus, plus)
        if best is None:
            raise AssertionError("STUCK: no usable splitting line")
        (_, li, minus, plus) = best
        left = rec(minus, depth + 1, path + [(lines[li], -1)])
        right = rec(plus, depth + 1, path + [(lines[li], 1)])
        return ("N", lines[li], left, right)

    tree = rec(list(range(len(brel))), 0, [])
    return tree, depths, leaves


def walk(tree, x1, x2):
    """Actual walk; ops = 4 + 5*tests (the imported λ115 primitives)."""
    node = tree
    tests = 0
    while node[0] == "N":
        (A1, A2, C) = node[1]
        tests += 1
        v = A1 * x1 + A2 * x2 + C
        node = node[2] if v < 0 else node[3]
    return node[1], tests


def walk_cf(tree, x1, x2, term):
    """Dual-counter walk (λ115's CF arithmetic-level counter)."""
    for k in PL.CNT:
        PL.CNT[k] = 0
    cx1, cx2 = PL.CF(x1), PL.CF(x2)
    node = tree
    tests = 0
    while node[0] == "N":
        (A1, A2, C) = node[1]
        tests += 1
        v = A1 * cx1 + A2 * cx2 + C
        node = node[2] if not (v >= PL.CF(0)) else node[3]
    ((t0, t1), tb) = term
    val = t0 * cx1 + t1 * cx2 + tb
    arith = PL.CNT["mul"] + PL.CNT["add"] + PL.CNT["cmp"]
    return PL.uncf(val), tests, arith


def certify_tree(brel, leaves):
    """Airtight certificate: each leaf's walk region (B clipped by its
    path half-planes) is inside the leaf cell's closure. Exact."""
    total = F(0)
    for (ci, path) in leaves:
        poly = list(B_RECT)
        for ((A1, A2, C), sgn) in path:
            if sgn > 0:
                poly = clip_poly(poly, (F(-A1), F(-A2)), F(C))
            else:
                poly = clip_poly(poly, (F(A1), F(A2)), F(-C))
            if not poly:
                return False, ci, "empty walk region"
        for (a, bb) in brel[ci]["cell"]["cons"]:
            for v in poly:
                if a[0] * v[0] + a[1] * v[1] > bb:
                    return False, ci, "walk region escapes leaf cell"
        total += poly_area(poly)
    if total != 16:
        return False, None, f"leaf-area sum {total} != 16"
    return True, None, ""


def tree_first_tests(tree, k=3):
    out = []
    node = tree
    while node[0] == "N" and len(out) < k:
        out.append(list(node[1]))
        node = node[2]               # report the minus-branch spine
    return out


def n_nodes(tree):
    if tree[0] == "L":
        return 1
    return 1 + n_nodes(tree[2]) + n_nodes(tree[3])


# ---- constancy (the governing WP-P1 definition, imported instrument) ----

def is_constant(net):
    ip = WPH.build_ipnet(net.sizes, net.layers)
    c = F(WPH.eval_int(ip, 2, 2, 1), ip["den_factor"])
    h1, h2 = net.sizes[1], net.sizes[2]
    Z = rp.Net(list(net.sizes), [
        ([[F(0)] * 2 for _ in range(h1)], [F(0)] * h1),
        ([[F(0)] * h1 for _ in range(h2)], [F(0)] * h2),
        ([[F(0)] * h2], [c]),
    ])
    e, _ = WPH.certified_error(ip, WPH.build_ipnet(Z.sizes, Z.layers))
    return e == 0


# ---- per-net partition + probe ------------------------------------------

def partition_on_B(net, tag):
    """rederive_cells (NOTE-7 machinery, verbatim) + B restriction +
    the P-bar certificates. Returns (cells_all, M, brel) or raises."""
    cells_all, M = PL.rederive_cells(net)
    if not check(M >= 2, f"P-cover: {tag} certified M={M} < 2"):
        kill(f"P-cover: {tag}")
    b3 = net.layers[2][1][0]
    for c in cells_all:
        c["term"] = ((c["term"][0][0], c["term"][0][1]),
                    c["term"][1] + b3)      # census dated correction
    brel = []
    for ci, c in enumerate(cells_all):
        full = PL.cell_vertices(c)
        pB = clip_to_B(full)
        area = poly_area(pB)
        if area > 0:
            ipx = interior_point(pB)
            brel.append({"ci": ci, "cell": c, "full": full, "poly": pB,
                         "area": area, "ip": ipx})
    if not check(sum(b["area"] for b in brel) == 16,
                 f"P-area: {tag} areas sum != 16"):
        kill(f"P-area: {tag}")
    # P-disj: interior points pairwise strictly separated
    for i in range(len(brel)):
        for j in range(len(brel)):
            if i == j:
                continue
            px, py = brel[i]["ip"]
            ok = any(a[0] * px + a[1] * py > bb
                     for (a, bb) in brel[j]["cell"]["cons"])
            if not check(ok, f"P-disj: {tag} cell {i} inside {j}"):
                kill(f"P-disj: {tag}")
    # P-term: corrected term == f at the interior point
    for b in brel:
        ((t0, t1), tb) = b["cell"]["term"]
        v = t0 * b["ip"][0] + t1 * b["ip"][1] + tb
        if not check(v == reps.net_eval(net, b["ip"]),
                     f"P-term: {tag} cell {b['ci']}"):
            kill(f"P-term: {tag}")
    return cells_all, M, brel


def cell_of_point(brel, x1, x2):
    """Direct partition membership (registered definition): all
    constraints of the cell hold at the point; tie = smallest index."""
    hits = []
    for i, b in enumerate(brel):
        if all(a[0] * x1 + a[1] * x2 <= bb
               for (a, bb) in b["cell"]["cons"]):
            hits.append(i)
    return (hits[0] if hits else None), len(hits)


def entropy(masses):
    h = 0.0
    tot = sum(masses)
    for m in masses:
        if m > 0:
            p = float(m / tot)
            h -= p * log2(p)
    return h


def probe_net(tag, net, pts, do_cf=False):
    rec = {"tag": tag, "sizes": list(net.sizes), "status": "ok"}
    cells_all, M, brel = partition_on_B(net, tag)
    nB = len(brel)
    rec["n_cells_certified"] = len(cells_all)
    rec["n_B"] = nB
    rec["M"] = str(M)
    rec["areas"] = [str(b["area"]) for b in brel]
    rec["terms_equal_all"] = (len({str(b["cell"]["term"])
                                   for b in brel}) == 1)
    masses_u = [b["area"] / 16 for b in brel]

    # candidate lines + full-polygon line-side table
    lines = set()
    for b in brel:
        for (a, bb) in b["cell"]["cons"]:
            cl = canon_from_cons(a, bb)
            if cl:
                lines.add(cl)
    lines = sorted(lines)
    sides = []
    for b in brel:
        row = []
        for (A1, A2, C) in lines:
            vs = [A1 * p[0] + A2 * p[1] + C for p in b["full"]]
            row.append((min(vs), max(vs)))
        sides.append(row)

    # --- trees
    treeU, depthsU, leavesU = build_tree(brel, masses_u, lines, sides)
    okU, cui, msgu = certify_tree(brel, leavesU)
    if not check(okU, f"HC/CERT U: {tag} leaf {cui}: {msgu}"):
        rec["status"] = "CERT-FAIL-U"
        return rec
    counts = [0] * nB
    boundary = 0
    for (x1f, x2f) in pts:
        x1, x2 = F(float(x1f)), F(float(x2f))
        ci, nhits = cell_of_point(brel, x1, x2)
        assert ci is not None, f"{tag}: point in no cell"
        if nhits > 1:
            boundary += 1
        counts[ci] += 1
    masses_t = [F(c, 300) for c in counts]
    treeT, depthsT, leavesT = build_tree(brel, masses_t, lines, sides)
    okT, cti, msgt = certify_tree(brel, leavesT)
    if not check(okT, f"CERT T: {tag} leaf {cti}: {msgt}"):
        rec["status"] = "CERT-FAIL-T"
        return rec
    rec["counts"] = counts
    rec["boundary_hits"] = boundary
    rec["zero_mass_cells"] = sum(1 for c in counts if c == 0)
    rec["depths_U"] = [depthsU[i] for i in range(nB)]
    rec["depths_T"] = [depthsT[i] for i in range(nB)]
    rec["treeU_first"] = tree_first_tests(treeU)
    rec["treeT_first"] = tree_first_tests(treeT)
    rec["treeU_nodes"] = n_nodes(treeU)
    rec["treeT_nodes"] = n_nodes(treeT)

    # --- expectations (exact)
    E_gu = sum(masses_u[i] * (4 + 5 * depthsU[i]) for i in range(nB))
    sum_t_ops = F(0)
    sum_u_ops = F(0)
    walk_mismatch = 0
    mismatch_pts = []
    for (x1f, x2f) in pts:
        x1, x2 = F(float(x1f)), F(float(x2f))
        li, tests = walk(treeT, x1, x2)
        sum_t_ops += 4 + 5 * tests
        liU, testsU = walk(treeU, x1, x2)
        sum_u_ops += 4 + 5 * testsU
        if li != cell_of_point(brel, x1, x2)[0]:
            walk_mismatch += 1
            mismatch_pts.append([str(x1), str(x2)])
        # closure assert (KILL condition)
        bad = any(a[0] * x1 + a[1] * x2 > bb
                  for (a, bb) in brel[li]["cell"]["cons"])
        if bad:
            kill(f"{tag}: training point outside located cell closure")
    rec["walk_mismatch_T"] = walk_mismatch
    rec["walk_mismatch_pts"] = mismatch_pts
    E_gt = sum_t_ops / 300
    E_gt_on_U = sum_u_ops / 300
    E_tests_T_formula = F(sum(counts[i] * depthsT[i] for i in range(nB)),
                          300)
    if boundary == 0:
        assert E_gt == 4 + 5 * E_tests_T_formula, \
            f"{tag}: E_gt vs depth formula"
    # NOTE-7 structure A over the FULL certified cell list
    try:
        structA = PL.build_structure(cells_all, M)
    except AssertionError as e:
        rec["status"] = "BUILD-FAIL-structA: %s" % e
        rec["E_gt"] = str(E_gt)
        rec["E_gu"] = str(E_gu)
        return rec
    opsA = []
    for b in brel:
        PL.ops_reset()
        v, j, cell = PL.eval_S(structA, b["ip"][0], b["ip"][1], F(0))
        ops = sum(PL.ops_snap())
        assert cell == b["ci"], f"{tag}: eval_S located {cell} != {b['ci']}"
        assert v == reps.net_eval(net, b["ip"]), f"{tag}: eval_S value"
        opsA.append(ops)
    E_Au = sum(masses_u[i] * opsA[i] for i in range(nB))
    sumA = F(0)
    meq = 0
    for (x1f, x2f) in pts:
        x1, x2 = F(float(x1f)), F(float(x2f))
        PL.ops_reset()
        v, j, cell = PL.eval_S(structA, x1, x2, F(0))
        sumA += sum(PL.ops_snap())
        if v != reps.net_eval(net, (x1, x2)):
            meq += 1
    if not check(meq == 0, f"M-eq(eval_S): {tag} {meq} mismatches"):
        kill(f"M-eq: {tag}")
    E_At = sumA / 300
    PL.ops_reset()
    PL.eval_D(net.layers, F(1, 3), F(-1, 7), F(0))
    opsD = sum(PL.ops_snap())
    PL.ops_reset()
    PL.eval_D(net.layers, F(-5, 4), F(9, 8), F(0))
    assert sum(PL.ops_snap()) == opsD, f"{tag}: ops_D point-dependent"
    dmeq = 0
    for (x1f, x2f) in pts[:50]:
        if PL.eval_D(net.layers, F(float(x1f)), F(float(x2f)), F(0)) != \
                reps.net_eval(net, (F(float(x1f)), F(float(x2f)))):
            dmeq += 1
    if not check(dmeq == 0, f"M-eq(eval_D): {tag} {dmeq} mismatches"):
        kill(f"M-eq D: {tag}")
    if do_cf:                          # dual-counter control (first net)
        cfbad = 0
        for (x1f, x2f) in pts[:20]:
            x1, x2 = F(float(x1f)), F(float(x2f))
            li, tests = walk(treeT, x1, x2)
            val, t2, arith = walk_cf(treeT, x1, x2,
                                     brel[li]["cell"]["term"])
            if arith != 4 + 5 * t2 or t2 != tests or \
                    val != reps.net_eval(net, (x1, x2)):
                cfbad += 1
        if not check(cfbad == 0, f"CF dual-counter: {cfbad} mismatches"):
            kill("CF dual-counter")
    H_u = entropy(masses_u)
    H_t = entropy(masses_t)
    ratio_t = (H_t / log2(nB)) if nB > 1 else None
    rec.update({
        "E_gu": str(E_gu), "E_gt": str(E_gt), "E_gt_on_U": str(E_gt_on_U),
        "E_Au": str(E_Au), "E_At": str(E_At), "ops_D": opsD,
        "ops_A_cells": opsA,
        "E_tests_U": str(sum(masses_u[i] * depthsU[i] for i in range(nB))),
        "E_tests_T": str(E_tests_T_formula),
        "H_unif": round(H_u, 6), "H_train": round(H_t, 6),
        "ratio_train": None if ratio_t is None else round(ratio_t, 6),
        "n_slabs": len(structA["bs"]) - 1,
        "sum_seps": sum(len(s) for s in structA["slabs"]),
    })
    # P-H: decision-tree floor law
    if not check(F(rec["E_tests_U"]) >= H_u - F(1, 10**9),
                 f"P-H uniform: {tag}"):
        kill(f"P-H uniform: {tag}")
    if not check(F(rec["E_tests_T"]) >= H_t - F(1, 10**9),
                 f"P-H train: {tag}"):
        kill(f"P-H train: {tag}")
    # bars + attribution
    e_gt, e_au = F(rec["E_gt"]), F(rec["E_Au"])
    hit = 4 * e_gt <= 3 * e_au
    rec["hit_wdist"] = hit
    rec["trivial_1cell"] = (nB == 1)
    rec["hit_rewire"] = 4 * e_gt <= 3 * F(rec["E_gu"])
    rec["hit_dist_structA"] = 4 * F(rec["E_At"]) <= 3 * e_au
    rec["gt_lt_D"] = e_gt < opsD
    rec["wdist_margin"] = str(F(1) - e_gt / e_au if e_au > 0 else None)
    rec["ratio_gt_au"] = str(e_gt / e_au)
    rec["ratio_gt_gu"] = str(e_gt / F(rec["E_gu"]))
    rec["ratio_At_Au"] = str(F(rec["E_At"]) / e_au)
    return rec


# ---- hand cases (skeleton §8) --------------------------------------------

def strip_cell(lo, hi):
    return {"s": None, "term": ((F(0), F(0)), F(0)),
            "cons": [((F(1), F(0)), hi), ((F(-1), F(0)), -lo),
                     ((F(0), F(1)), F(2)), ((F(0), F(-1)), F(2))]}


def hc_battery():
    cells = [strip_cell(F(-2), F(-1)), strip_cell(F(-1), F(0)),
             strip_cell(F(0), F(1)), strip_cell(F(1), F(2))]
    brel = []
    for ci, c in enumerate(cells):
        full = PL.cell_vertices(c)
        pB = clip_to_B(full)
        area = poly_area(pB)
        assert area == 4, f"HC area {area}"
        brel.append({"ci": ci, "cell": c, "full": full, "poly": pB,
                     "area": area, "ip": interior_point(pB)})
    lines = set()
    for b in brel:
        for (a, bb) in b["cell"]["cons"]:
            cl = canon_from_cons(a, bb)
            if cl:
                lines.add(cl)
    lines = sorted(lines)
    sides = []
    for b in brel:
        row = []
        for (A1, A2, C) in lines:
            vs = [A1 * p[0] + A2 * p[1] + C for p in b["full"]]
            row.append((min(vs), max(vs)))
        sides.append(row)
    # HC-G1 uniform
    mu = [F(1, 4)] * 4
    treeU, dU, lU = build_tree(brel, mu, lines, sides)
    check(treeU[1] == (1, 0, 0), "HC-G1 first test != (1,0,0)")
    check(sorted(dU.values()) == [2, 2, 2, 2], "HC-G1 depths")
    check(4 + 5 * sum(mu[i] * dU[i] for i in range(4)) == 14,
          "HC-G1 E_ops != 14")
    ok, ci, msg = certify_tree(brel, lU)
    check(ok, f"HC-cert U: {ci} {msg}")
    # HC-G2 training counts 30/30/30/210
    mt = [F(30, 300), F(30, 300), F(30, 300), F(210, 300)]
    treeT, dT, lT = build_tree(brel, mt, lines, sides)
    check(treeT[1] == (1, 0, -1), "HC-G2 first test != (1,0,-1)")
    check([dT[i] for i in range(4)] == [3, 3, 2, 1], "HC-G2 depths")
    eops = 4 + 5 * sum(mt[i] * dT[i] for i in range(4))
    check(eops == F(23, 2), "HC-G2 E_ops != 23/2")
    ok, ci, msg = certify_tree(brel, lT)
    check(ok, f"HC-cert T: {ci} {msg}")
    # per-point ops at declared witnesses
    for (pt, cell, ops) in [((-F(3, 2), F(0)), 0, 19),
                           ((-F(1, 2), F(0)), 1, 19),
                           ((F(1, 2), F(0)), 2, 14),
                           ((F(3, 2), F(0)), 3, 9)]:
        li, tests = walk(treeT, pt[0], pt[1])
        check(li == cell and 4 + 5 * tests == ops,
              f"HC-G2 witness {pt} -> {li},{4 + 5 * tests} != {cell},{ops}")
    # HC-G3: U priced under training masses
    eUonT = 4 + 5 * sum(mt[i] * dU[i] for i in range(4))
    check(eUonT == 14, "HC-G3 E != 14")
    # entropy floor controls
    h_u = entropy(mu)
    check(h_u == 2.0, "HC-G1 H != 2")
    h_t = entropy(mt)
    check(abs(h_t - 1.356779) < 1e-4, f"HC-G2 H {h_t}")
    check(F(2) >= h_u - F(1, 10**9), "HC P-H uniform")
    check(F(3, 2) >= h_t - F(1, 10**9), "HC P-H train")
    # RED-tree: masses swapped -> different first test
    mR = [F(210, 300), F(30, 300), F(30, 300), F(30, 300)]
    treeR, _, _ = build_tree(brel, mR, lines, sides)
    if not check(treeR[1] == (1, 0, 1) != treeT[1], "RED-tree must fire"):
        kill("RED-tree did not fire")
    return True


# ---- smoke: RED-ops on a real net ----------------------------------------

def red_ops(trained, pts_by_task):
    tag = "pwl3-a0-s0"
    net = trained[tag]["net"]
    pts = pts_by_task["pwl3"]
    cells_all, M, brel = partition_on_B(net, tag)
    structA = PL.build_structure(cells_all, M)
    x1, x2 = F(pts[0][0]), F(pts[0][1])
    PL.ops_reset()
    _, j0, c0 = PL.eval_S(structA, x1, x2, F(0))
    # locate the slab of this point
    i0 = None
    bs = structA["bs"]
    for i in range(len(bs) - 1):
        if bs[i] <= x1 < bs[i + 1]:
            i0 = i
            break
    diff = next((ci for ci in range(len(cells_all))
                if ci != c0 and
                cells_all[ci]["term"] != cells_all[c0]["term"]), None)
    structA["trap"][i0][j0] = diff if diff is not None else \
        (c0 + 1) % len(cells_all)
    mism = 0
    for (x1f, x2f) in pts:
        PL.ops_reset()
        v, _, _ = PL.eval_S(structA, F(float(x1f)), F(float(x2f)), F(0))
        if v != reps.net_eval(net, (F(float(x1f)), F(float(x2f)))):
            mism += 1
    if not check(mism >= 1, "RED-ops must fire"):
        kill("RED-ops did not fire")


# ---- the full registered run (determinism: runs twice) -------------------

def full_run():
    t0 = time.time()
    instr_src_checks()
    frozen, trained, random = WPH.rebuild_corpus()
    n0 = len(WPH.FAILS)
    WPH.loader_controls(frozen, trained, random)
    check(len(WPH.FAILS) == n0, "P1-P4 loader controls (imported)")
    pts_by_task = {task: CEN.make_task(task, 300, CEN.TASK_SEED[task])[0]
                   for task in CEN.TASKS}
    # WP-H instrument re-verification (HC1/HC2/HC3)
    A1n, B1n, A2n, B2n, B3n = WPH.hc_nets()
    iA1 = WPH.build_ipnet(A1n.sizes, A1n.layers)
    iB1 = WPH.build_ipnet(B1n.sizes, B1n.layers)
    iA2 = WPH.build_ipnet(A2n.sizes, A2n.layers)
    iB2 = WPH.build_ipnet(B2n.sizes, B2n.layers)
    iB3 = WPH.build_ipnet(B3n.sizes, B3n.layers)
    e, _ = WPH.certified_error(iA1, iB1)
    check(e == 1, f"HC1 = {e} != 1")
    e, _ = WPH.certified_error(iA2, iB2)
    check(e == F(1, 4), f"HC2 = {e} != 1/4")
    e, _ = WPH.certified_error(iA2, iB3)
    check(e == 0, f"HC3 = {e} != 0")
    # R-float (imported type guard)
    try:
        WPH._F(0.5)
        check(False, "R-float: no raise")
    except TypeError:
        check(True, "R-float raises")
    try:
        WPH.canon_line(0.5, 0, 0)
        check(False, "R-float canon_line: no raise")
    except TypeError:
        check(True, "R-float canon_line raises")
    # hand cases + RED-ops
    hc_battery()
    red_ops(trained, pts_by_task)
    # classification (governing) + cross-checks
    consts = {}
    for tag in trained:
        consts[tag] = is_constant(trained[tag]["net"])
    nonconst = [t for t in trained if not consts[t]]
    check(len(nonconst) == 22, f"C-const: {len(nonconst)} != 22")
    check(sorted(nonconst) == sorted(NONCONST_FROZEN),
          "C-const: nonconstant set != WP-P6 frozen NONCONST")
    # cell-term cross-check on ALL 36 trained nets
    cterm_bad = []
    for tag in trained:
        cells_all, M, brel = partition_on_B(trained[tag]["net"], tag)
        terms = {b["cell"]["term"] for b in brel}
        flat = all(t[0][0] == 0 and t[0][1] == 0 for t in terms)
        cterm_const = (len(terms) == 1 and flat)
        if cterm_const != consts[tag]:
            cterm_bad.append(tag)
    check(not cterm_bad,
          f"C-const cell-term cross-check disagrees on {cterm_bad}")
    # the registered probe
    per_net = {}
    for k, tag in enumerate(nonconst):
        task = tag.split("-")[0]
        print(f"NET {tag} ({k + 1}/22)", flush=True)
        try:
            per_net[tag] = probe_net(tag, trained[tag]["net"],
                                     pts_by_task[task],
                                     do_cf=(k == 0))
        except AssertionError as e:
            per_net[tag] = {"tag": tag,
                            "status": "BUILD-FAIL: %s" % e}
            print(f"  BUILD-FAIL: {e}", flush=True)
            continue
        r = per_net[tag]
        if r["status"] != "ok":
            continue
        print(f"  n_B {r['n_B']} counts {r['counts']} "
              f"E_gt {float(F(r['E_gt'])):.3f} "
              f"E_Au {float(F(r['E_Au'])):.3f} "
              f"H_t {r['H_train']} "
              f"hit {r['hit_wdist']}", flush=True)
    ok_nets = [r for r in per_net.values() if r.get("status") == "ok"]
    n_ok = len(ok_nets)
    # bars
    hits = sum(1 for r in ok_nets
               if r["hit_wdist"] and not r["trivial_1cell"])
    hits_all = sum(1 for r in ok_nets if r["hit_wdist"])
    wnull = sum(1 for r in ok_nets
                if (r["ratio_train"] is not None
                    and r["ratio_train"] >= 0.9) or not r["hit_wdist"])
    rewire = sum(1 for r in ok_nets if r["hit_rewire"])
    dist_sa = sum(1 for r in ok_nets if r["hit_dist_structA"])
    gt_lt_D = sum(1 for r in ok_nets if r["gt_lt_D"])
    med = lambda key: (statistics.median(
        [float(F(r[key])) for r in ok_nets]) if ok_nets else None)
    bars = {
        "n_nonconst": len(nonconst), "n_ok": n_ok,
        "n_build_fail": len(nonconst) - n_ok,
        "wdist_hits_nontrivial": hits, "wdist_hits_all": hits_all,
        "W_DIST_registers": hits_all >= 11,
        "wnull_count": wnull, "W_NULL_registers": wnull >= 18,
        "verdict": ("W-DIST" if hits_all >= 11 else
                    ("W-NULL" if wnull >= 18 else "MIXED")),
        "rewiring_hits": rewire, "dist_on_structA_hits": dist_sa,
        "gt_lt_D_count": gt_lt_D,
        "median_ratio_gt_au": med("ratio_gt_au"),
        "median_ratio_gt_gu": med("ratio_gt_gu"),
        "median_ratio_At_Au": med("ratio_At_Au"),
        "median_E_gt": med("E_gt"), "median_E_Au": med("E_Au"),
        "median_E_gu": med("E_gu"), "median_E_At": med("E_At"),
        "median_H_train": (statistics.median(
            [r["H_train"] for r in ok_nets]) if ok_nets else None),
        "median_ratio_train_entropy": (
            statistics.median([r["ratio_train"] for r in ok_nets
                               if r["ratio_train"] is not None])
            if any(r["ratio_train"] is not None for r in ok_nets)
            else None),
        "median_n_B": (statistics.median(
            [r["n_B"] for r in ok_nets]) if ok_nets else None),
    }
    results = {
        "per_net": per_net, "bars": bars,
        "n_checks": N_CHECKS[0], "n_fails": len(FAILS),
        "fails": list(FAILS),
    }
    js = json.dumps(results, indent=1, sort_keys=True)
    return js, results


def main():
    print("H034 — the distributional query axis over the compiled locator",
          flush=True)
    print("registered run (prereg skeleton.md @ c3c44e1 + e83eddb)\n",
          flush=True)
    t0 = time.time()
    js1, res1 = full_run()
    w1 = time.time() - t0
    print(f"\npass 1 done ({w1:.0f}s); determinism pass 2 ...", flush=True)
    global N_CHECKS, FAILS
    N_CHECKS, FAILS = [0], []            # counters per pass; fails compared
    t1 = time.time()
    js2, res2 = full_run()
    print(f"pass 2 done ({time.time() - t1:.0f}s)", flush=True)
    if js1 != js2:
        print("R-det: serialization differs between passes — KILL",
              flush=True)
        with open(os.path.join(HERE, "run1.json"), "w") as fh:
            fh.write(js1)
        with open(os.path.join(HERE, "run2.json"), "w") as fh:
            fh.write(js2)
        raise SystemExit(4)
    print("R-det: byte-identical serialization on the two passes ✓",
          flush=True)
    with open(os.path.join(HERE, "results-h034.json"), "w") as fh:
        fh.write(js1)
    b = res1["bars"]
    print(json.dumps(b, indent=1), flush=True)
    print(f"\nchecks {res1['n_checks']}, fails {res1['n_fails']}", flush=True)
    if res1["n_fails"]:
        for m in res1["fails"]:
            print(f"  FAIL: {m}", flush=True)
        raise SystemExit(5)
    print("ALL PASS", flush=True)


if __name__ == "__main__":
    main()
