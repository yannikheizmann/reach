#!/usr/bin/env python3
"""λ126 (unit 142) — CANON-EVAL, Phase A: the λ115 ops model.

MACHINERY PROVENANCE (dated 2026-11-21, λ126 continuation #3; copied,
NOT re-derived, per the frozen skeleton §2):

  - Source: audits/lambda115-point-location/run_pointloc.py
    (adjudicated λ115/ACCEPT; frozen at commit 11dda74 BEFORE that
    implementation existed).
  - VERBATIM-COPIED (bodies copied exactly, comments included):
    the module-level frozen loader (_load of exp-028 run_fc1 with
    sys.dont_write_bytecode), lcg_stream, LCG_SEED_Q, rederive_cells
    ("reps.build's cell loop, verbatim (reps.py l.148-171)"),
    cell_vertices, make_queries (the frozen query set Q(net) = V ∪ G ∪
    P: all refined cell vertices; the frozen 1/4-step 33×33 grid on
    [−4,4]² filtered to the certified box; 200 pinned LCG points,
    seed 20261121, multiples of 1/80 in [−4,4], first 200 in-box;
    exclusions counted), the site-counter OPS registry
    (OPS/ops_reset/ops_snap) and eval_D (the direct exact forward
    pass: per hidden unit k mul + k add + 1 ReLU cmp; output k mul +
    k add; unpacks exactly 3 weight matrices — all probe nets are
    [2,·,·,1]; the λ115 D = 7w+10 census).
  - THE OP UNIT CONVENTION (frozen, verbatim from the λ115 header):
    1 unit per exact rational binary multiplication,
    addition/subtraction, or comparison/sign-test; integer/index
    control flow not counted; split (mul, add, cmp). The site
    counters in eval_D implement it exactly as frozen.
  - NOT COPIED (this probe's object is ops_SC1 vs ops_D, not the
    point-location structures): the slab/trapezoid structure A, the
    Sarnak–Tarjan persistent structure B, eval_S/eval_SB/eval_L/eval_R,
    the λ115 CF CountingFraction wrapper + cfify/uncf (the λ126
    engine-2 wrapper is a FRESH, separately-written Fraction subclass
    with zero shared code — the frozen skeleton §4 "two engines, zero
    shared code"), storage_bytes, process_net, gen_secondary,
    SEC_ARCHS, mean/median helpers, main(). None of these are inputs
    to this probe.
  - DECLARED ADAPTATIONS (import paths only, per the firing prompt;
    each noted here, none silent):
    (A1) HERE is NOT recomputed and results are NOT written by this
      module (the λ115 source wrote results-pointloc.json at main()
      time; that driver is not copied). The repository root is reached
      via the already-loaded sc1_machinery module (single frozen
      machinery instance: run_fc1/reps loaded ONCE there, per the
      λ112/λ115 single-loader discipline; the λ115 source performed
      its own _load of run_fc1 — the loaded MODULE TEXT is identical).
    (A2) probe_l92.py is NEVER imported and no import path in this
      module reaches it (run_fc1 -> reps -> tropics -> e2b/e4 only —
      verified first-hand in λ112 and λ115);
      l78-fg-p1-verify2.py is never imported or read as code.

EXACTNESS (verbatim from the λ115 header): exact Fractions everywhere
in values and structure; zero floating arithmetic. The λ115 query set
is reconstructible (the machinery is frozen and cheap) — the frozen
skeleton §1 G1 resolution.
"""

import functools
from fractions import Fraction as F
from itertools import combinations

from sc1_machinery import fc1   # Adjustment A1: the single loader

reps = fc1.reps
tropics = reps.tropics
e4 = reps.e4
e2b = reps.e2b

LCG_SEED_Q = 20261121


def lcg_stream(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


# ------------------------------------------------- frozen region rep (cells) ----

def rederive_cells(net):
    """reps.build's cell loop, verbatim (reps.py l.148-171)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        for c in cL:
            cells.append({"s": s, "cons": c["cons"], "term": c["term"],
                          "combo": c["combo"]})
    return cells, M


# ------------------------------------------------- exact cell polygons -----

def cell_vertices(cell):
    """Feasible pairwise crossings of the cell's constraint lines =
    the polygon's vertex set (any feasible crossing of two
    non-parallel constraint lines of a full-dim H-polytope is a
    vertex).  Exact; no floats."""
    cons = cell["cons"]
    pts = set()
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        ok = True
        for (a, bb) in cons:
            if a[0] * x + a[1] * y > bb:
                ok = False
                break
        if ok:
            pts.add((x, y))
    vs = list(pts)
    assert len(vs) >= 3, "cell not full-dim?!"
    # exact angular sort around the centroid (cross-product comparator)
    accx = vs[0][0]
    for p in vs[1:]:
        accx = accx + p[0]
    accy = vs[0][1]
    for p in vs[1:]:
        accy = accy + p[1]
    cx = accx / len(vs)
    cy = accy / len(vs)

    def half(p):
        dx, dy = p[0] - cx, p[1] - cy
        return 0 if (dy > 0 or (dy == 0 and dx > 0)) else 1

    def cmp(p, q):
        hp, hq = half(p), half(q)
        if hp != hq:
            return -1 if hp < hq else 1
        dxp, dyp = p[0] - cx, p[1] - cy
        dxq, dyq = q[0] - cx, q[1] - cy
        cross = dxp * dyq - dyp * dxq
        if cross > 0:
            return -1
        if cross < 0:
            return 1
        return 0

    vs.sort(key=functools.cmp_to_key(cmp))
    return vs


# --------------------------------------------------------- query set ------

def make_queries(cells, M):
    q = set()
    for cell in cells:
        for p in cell_vertices(cell):
            q.add(p)
    n_vert = len(q)
    grid = [(F(-4) + F(i, 4), F(-4) + F(j, 4))
            for i in range(33) for j in range(33)]
    n_grid = 0
    for p in grid:
        if abs(p[0]) <= M and abs(p[1]) <= M:
            q.add(p)
            n_grid += 1
    g = lcg_stream(LCG_SEED_Q)
    n_lcg = 0
    while n_lcg < 200:
        x1 = F(next(g) % 641 - 320, 80)
        x2 = F(next(g) % 641 - 320, 80)
        if abs(x1) <= M and abs(x2) <= M:
            q.add((x1, x2))
            n_lcg += 1
    return sorted(q), {"vertices": n_vert, "grid": n_grid, "lcg": n_lcg}


# ------------------------------------------------------ op accounting -----

OPS = {"mul": 0, "add": 0, "cmp": 0}


def ops_reset():
    OPS["mul"] = OPS["add"] = OPS["cmp"] = 0


def ops_snap():
    return (OPS["mul"], OPS["add"], OPS["cmp"])


# --------------------------------------------------------- evaluators -----
# eval_D is duck-typed (Fraction or counting operands), uses only
# +, *, <, >, >= on rationals, and increments the site counters.

def eval_D(layers, x1, x2, zero):
    """Direct exact forward evaluation (alternative (a)).
    `layers` = net.layers (list of (W, b))."""
    (W1, b1), (W2, b2), (W3, b3) = layers[0], layers[1], layers[2]
    h1 = []
    for j in range(len(W1)):
        OPS["mul"] += 2
        OPS["add"] += 2
        OPS["cmp"] += 1
        z = W1[j][0] * x1
        z = z + W1[j][1] * x2
        z = z + b1[j]
        h1.append(z if z > 0 else zero)
    h2 = []
    for j in range(len(W2)):
        row = W2[j]
        OPS["mul"] += len(h1)
        OPS["add"] += len(h1)
        OPS["cmp"] += 1
        z = row[0] * h1[0]
        for i in range(1, len(h1)):
            z = z + row[i] * h1[i]
        z = z + b2[j]
        h2.append(z if z > 0 else zero)
    out = W3[0][0] * h2[0]
    OPS["mul"] += len(h2)
    OPS["add"] += len(h2)
    for i in range(1, len(h2)):
        out = out + W3[0][i] * h2[i]
    out = out + b3[0]
    return out
