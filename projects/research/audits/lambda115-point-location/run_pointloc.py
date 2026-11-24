#!/usr/bin/env python3
"""λ115 (unit 131) — W4-4 seed test: point-location exact evaluation.

PREREGISTRATION: report.md in this directory, frozen at commit 11dda74
BEFORE this implementation existed.  Bars, cohorts, query set, op-unit
convention, tie conventions, and the structure choice (vertical-slab
trapezoid decomposition; impl A = per-slab arrays + binary search,
impl B = Sarnak–Tarjan persistent path-copied tree sweep) are all
frozen there.  This file implements exactly that prereg.

MACHINERY PROVENANCE (read-only, frozen):
  - experiments/exp-018-exact-rep-efficiency/reps.py  (region/cells
    build, net_eval, route_eval, registered cost models), reached via
    experiments/exp-028-hinge-expansions/run_fc1.py (main-guard
    verified l.595; sys.dont_write_bytecode set; probe_l92.py NEVER
    imported; fc1.random_net uses a fresh per-call LCG stream).
  - The cell re-derivation below copies reps.build's cell loop
    VERBATIM (lines 148-171 of reps.py) so the frozen region
    representation (cells + per-cell affine terms) is reproduced
    exactly; asserted against reps.build's own n_cells (BG1).
  - Secondary cohort generator: the preregistered generalization of
    exp-028's random_net (draw order verbatim; seeds 1000(100+10w+i)+7).

EXACTNESS: exact Fractions everywhere in values and structure; zero
floating arithmetic (the angular sort uses exact cross products, never
atan2).  Op accounting: site-level counters AND an independent
arithmetic-level counter (CountingFraction wrapper) must agree per
query per method (G1.3).  Build op counts include a separate 'div'
tally (build-only; no query evaluator ever divides — declared).
"""
import copy
import functools
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations, product

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
E028 = os.path.join(R, "experiments", "exp-028-hinge-expansions")

SMOKE = ("smoke" in sys.argv)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
reps = fc1.reps
tropics = reps.tropics
e4 = reps.e4
e2b = reps.e2b

# ------------------------------------------------------------- cohorts ----

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038
SEC_ARCHS = [(3, 0), (3, 1), (3, 2), (3, 3),
             (4, 0), (4, 1), (4, 2), (4, 3),
             (5, 0), (5, 1), (5, 2), (5, 3)]

LCG_SEED_Q = 20261121


def lcg_stream(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def gen_secondary(w, i):
    """Preregistered [2,2,w,1] pinned-LCG net (draw order verbatim
    from exp-028 random_net)."""
    g = lcg_stream(1000 * (100 + 10 * w + i) + 7)

    def rval():
        return F(next(g) % 25 - 12, 6)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    b1 = (rval(), rval())
    W2 = [[nonzero(), nonzero()] for _ in range(w)]
    b2 = [rval() for _ in range(w)]
    outw = [nonzero() for _ in range(w)]
    return reps.rp.Net([2, 2, w, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [b1[0], b1[1]]),
        (W2, b2),
        ([[o for o in outw]], [F(0)]),
    ])


# -------------------------------------------- frozen region rep (cells) ----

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


def cell_edge_pieces(cell, M):
    """Upward-normalized (alpha1, alpha2, c) lines + x-intervals of
    the polygon's edges.  Vertical edges (alpha2 == 0) and the two
    horizontal box-edge lines (y = ±M) are skipped (they carry no
    in-box separator role).  Returns [(key, a1, a2, c, xlo, xhi)]."""
    vs = cell_vertices(cell)
    cons = cell["cons"]
    out = []
    n = len(vs)
    for t in range(n):
        p, q = vs[t], vs[(t + 1) % n]
        line = None
        for (a, bb) in cons:
            if (a[0] * p[0] + a[1] * p[1] == bb
                    and a[0] * q[0] + a[1] * q[1] == bb):
                line = (a, bb)
                break
        assert line is not None, "edge not on a constraint line"
        (a, bb) = line
        if a[1] == 0:
            continue                          # vertical: slab boundary
        a1, a2, c = a[0], a[1], -bb
        if a2 < 0:
            a1, a2, c = -a1, -a2, -c          # upward orientation
        key = (a1 / a2, c / a2)
        if key[0] == 0 and (key[1] == -M or key[1] == M):
            continue                          # horizontal box edge
        xlo, xhi = (p[0], q[0]) if p[0] < q[0] else (q[0], p[0])
        assert xlo < xhi
        out.append((key, a1, a2, c, xlo, xhi))
    return out


def merge_intervals(ivs):
    """Merge overlapping/touching x-intervals per line; maximal."""
    ivs = sorted(ivs, key=lambda t: (t[4], t[5]))
    out = []
    for t in ivs:
        if out and t[4] <= out[-1][5]:
            if t[5] > out[-1][5]:
                out[-1] = out[-1][0:5] + (t[5],)
        else:
            out.append(t)
    return out


# --------------------------------------------------------- structure A ----

def build_structure(cells, M):
    """Slab (trapezoid) point-location structure, implementation A
    (per-slab separator arrays) — the primary cost datum."""
    # per-line merged edge-interval coverage
    by_line = {}
    allverts = []
    for cell in cells:
        allverts.extend(cell_vertices(cell))
    for cell in cells:
        for (key, a1, a2, c, xlo, xhi) in cell_edge_pieces(cell, M):
            by_line.setdefault(key, {"abc": (a1, a2, c), "ivs": []})
            by_line[key]["ivs"].append((xlo, xhi))
    lines = []
    for key, d in by_line.items():
        ivs = merge_intervals([("k", 0, 0, 0, lo, hi)
                               for (lo, hi) in d["ivs"]])
        a1, a2, c = d["abc"]
        # split at every cell-vertex x ON the line (strictly inside a
        # covered interval): crossings of two edge-carrying lines are
        # tiling vertices, and pieces must END there so the slab sweep
        # rebuilds the y-order (the classical vertex-to-vertex piece
        # granularity; caught by the sec_w3_i0 smoke failure).
        split_xs = sorted({p[0] for p in allverts
                           if a1 * p[0] + a2 * p[1] + c == 0})
        pieces = []
        for t in ivs:
            lo, hi = t[4], t[5]
            prev = lo
            for x in split_xs:
                if lo < x < hi:
                    pieces.append((prev, x))
                    prev = x
            pieces.append((prev, hi))
        for (lo, hi) in pieces:
            lines.append((key, a1, a2, c, lo, hi))
    # slab boundaries
    xs = {-M, M}
    for cell in cells:
        for p in cell_vertices(cell):
            xs.add(p[0])
    bs = sorted(xs)
    nslabs = len(bs) - 1
    slabs = []
    trap = []
    for i in range(nslabs):
        b0, b1_ = bs[i], bs[i + 1]
        xm = (b0 + b1_) / 2
        seps = []
        for (key, a1, a2, c, lo, hi) in lines:
            if lo < b1_ and hi > b0:
                y = -((a1 * xm + c) / a2)
                seps.append((y, key, a1, a2, c))
        seps.sort(key=lambda t: t[0])
        for t in range(1, len(seps)):
            assert seps[t][0] > seps[t - 1][0], "in-slab crossing (BG3)"
        slab = [(a1, a2, c) for (_, _, a1, a2, c) in seps]
        # trapezoid -> cell via exact interior sample points
        tcells = []
        for j in range(len(seps) + 1):
            ylo = -((seps[j - 1][2] * xm + seps[j - 1][4])
                    / seps[j - 1][3]) if j > 0 else -M
            yhi = -((seps[j][2] * xm + seps[j][4])
                    / seps[j][3]) if j < len(seps) else M
            sy = (ylo + yhi) / 2
            hits = []
            for ci, cell in enumerate(cells):
                ok = True
                for (a, bb) in cell["cons"]:
                    if a[0] * xm + a[1] * sy > bb:
                        ok = False
                        break
                if ok:
                    hits.append(ci)
            assert len(hits) == 1, "trapezoid sample not unique (BG2)"
            tcells.append(hits[0])
        slabs.append(slab)
        trap.append(tcells)
    return {"bs": bs, "slabs": slabs, "trap": trap, "cells": cells,
            "lines": lines, "M": M}


# --------------------------------------------------------- structure B ----
# Sarnak–Tarjan persistent sweep: immutable AVL over edge intervals,
# path-copying insert/delete at slab boundaries; one root per slab.

_B_NODES = [0]


def _h(t):
    return t[3] if t is not None else 0


def _sz(t):
    return t[4] if t is not None else 0


def _mk(key, l, r):
    _B_NODES[0] += 1
    return (key, l, r, 1 + max(_h(l), _h(r)), 1 + _sz(l) + _sz(r))


def _rot_r(t):
    x = t[1]
    return _mk(x[0], x[1], _mk(t[0], x[2], t[2]))


def _rot_l(t):
    y = t[2]
    return _mk(y[0], _mk(t[0], t[1], y[1]), y[2])


def _rebal(t):
    b = _h(t[1]) - _h(t[2])
    if b > 1:
        l = t[1]
        if _h(l[2]) > _h(l[1]):
            l = _rot_l(l)
        return _rot_r(_mk(t[0], l, t[2]))
    if b < -1:
        r = t[2]
        if _h(r[1]) > _h(r[2]):
            r = _rot_r(r)
        return _rot_l(_mk(t[0], t[1], r))
    return t


def _insert(t, key, cmpf):
    if t is None:
        return _mk(key, None, None)
    c = cmpf(key, t[0])
    assert c != 0, "duplicate piece in slab"
    if c < 0:
        return _rebal(_mk(t[0], _insert(t[1], key, cmpf), t[2]))
    return _rebal(_mk(t[0], t[1], _insert(t[2], key, cmpf)))


def _popmin(t):
    if t[1] is None:
        return t[0], t[2]
    k, rest = _popmin(t[1])
    return k, _rebal(_mk(t[0], rest, t[2]))


def _delete(t, key, cmpf):
    if t is None:
        raise AssertionError("piece not live at deletion")
    c = cmpf(key, t[0])
    if c < 0:
        return _rebal(_mk(t[0], _delete(t[1], key, cmpf), t[2]))
    if c > 0:
        return _rebal(_mk(t[0], t[1], _delete(t[2], key, cmpf)))
    if t[1] is None:
        return t[2]
    if t[2] is None:
        return t[1]
    sk, rest = _popmin(t[2])
    return _rebal(_mk(sk, t[1], rest))


def build_structure_B(structA):
    """Persistent sweep over the merged intervals of structA['lines'].
    Returns roots per slab; asserts live line-set == A's separators
    per slab (BG4)."""
    lines = structA["lines"]
    bs = structA["bs"]
    nslabs = len(bs) - 1
    xms = [(bs[i] + bs[i + 1]) / 2 for i in range(nslabs)]

    def mkcmp(xm):
        def cmpf(p, q):
            ya = -((p[1] * xm + p[3]) / p[2])   # p=(key,a1,a2,c,lo,hi)
            yb = -((q[1] * xm + q[3]) / q[2])
            if ya < yb:
                return -1
            if ya > yb:
                return 1
            return 0
        return cmpf

    starts = [t for t in lines if t[4] == bs[0]]
    live = set()
    root = None
    cmpf = mkcmp(xms[0])
    for t in starts:
        root = _insert(root, t, cmpf)
        assert t[0] not in live
        live.add(t[0])
    roots = [root]
    for i in range(1, len(bs)):
        dying = [t for t in lines if t[5] == bs[i]]
        cmpf_old = mkcmp(xms[i - 1])
        for t in dying:
            root = _delete(root, t, cmpf_old)
            live.discard(t[0])
        fresh = [t for t in lines if t[4] == bs[i]]
        if fresh:
            cmpf_new = mkcmp(xms[i])
            for t in fresh:
                root = _insert(root, t, cmpf_new)
                assert t[0] not in live
                live.add(t[0])
        if i < len(bs) - 1:
            roots.append(root)
    # BG4: live line set per slab == A's separator keys per slab
    for i in range(nslabs):
        akeys = set()
        b0, b1_ = bs[i], bs[i + 1]
        for (key, a1, a2, c, lo, hi) in lines:
            if lo < b1_ and hi > b0:
                akeys.add(key)
        livei = set()
        _collect_keys(roots[i], livei)
        assert livei == akeys, "B live set != A separators (BG4)"
    return roots


def _collect_keys(t, out):
    if t is None:
        return
    out.add(t[0][0])
    _collect_keys(t[1], out)
    _collect_keys(t[2], out)


# ------------------------------------------------------ op accounting -----

OPS = {"mul": 0, "add": 0, "cmp": 0}
CNT = {"mul": 0, "add": 0, "cmp": 0, "div": 0}


class CF:
    """CountingFraction: the independent arithmetic-level op counter."""
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v.v if isinstance(v, CF) else F(v)

    @staticmethod
    def _w(o):
        return o.v if isinstance(o, CF) else F(o)

    def __add__(self, o):
        CNT["add"] += 1
        return CF(self.v + CF._w(o))

    def __radd__(self, o):
        CNT["add"] += 1
        return CF(CF._w(o) + self.v)

    def __sub__(self, o):
        CNT["add"] += 1
        return CF(self.v - CF._w(o))

    def __rsub__(self, o):
        CNT["add"] += 1
        return CF(CF._w(o) - self.v)

    def __mul__(self, o):
        CNT["mul"] += 1
        return CF(self.v * CF._w(o))

    def __rmul__(self, o):
        CNT["mul"] += 1
        return CF(CF._w(o) * self.v)

    def __truediv__(self, o):
        CNT["div"] += 1
        return CF(self.v / CF._w(o))

    def __neg__(self):
        CNT["add"] += 1
        return CF(-self.v)

    def __lt__(self, o):
        CNT["cmp"] += 1
        return self.v < CF._w(o)

    def __le__(self, o):
        CNT["cmp"] += 1
        return self.v <= CF._w(o)

    def __gt__(self, o):
        CNT["cmp"] += 1
        return self.v > CF._w(o)

    def __ge__(self, o):
        CNT["cmp"] += 1
        return self.v >= CF._w(o)

    def __eq__(self, o):
        return self.v == CF._w(o)          # uncounted (asserts/keys)

    def __hash__(self):
        return hash(self.v)


def cfify(o):
    if isinstance(o, F):
        return CF(o)
    if isinstance(o, tuple):
        return tuple(cfify(x) for x in o)
    if isinstance(o, list):
        return [cfify(x) for x in o]
    return o


def uncf(o):
    if isinstance(o, CF):
        return o.v
    if isinstance(o, tuple):
        return tuple(uncf(x) for x in o)
    if isinstance(o, list):
        return [uncf(x) for x in o]
    return o


def ops_reset():
    OPS["mul"] = OPS["add"] = OPS["cmp"] = 0


def ops_snap():
    return (OPS["mul"], OPS["add"], OPS["cmp"])


# --------------------------------------------------------- evaluators -----
# All five evaluators are duck-typed (Fraction or CF operands), use
# only +, *, <, >, >= on rationals, and increment the site counters.

def eval_S(struct, x1, x2, zero):
    """Impl A query: slab binary search + separator binary search +
    affine term.  Returns (value, j, cell)."""
    bs = struct["bs"]
    slabs = struct["slabs"]
    lo, hi = 0, len(bs)
    while lo < hi:
        mid = (lo + hi) // 2
        OPS["cmp"] += 1
        if x1 < bs[mid]:
            hi = mid
        else:
            lo = mid + 1
    i = lo - 1
    if i >= len(slabs):
        i = len(slabs) - 1
    seps = slabs[i]
    lo, hi = 0, len(seps)
    while lo < hi:
        mid = (lo + hi) // 2
        (a1, a2, c) = seps[mid]
        OPS["mul"] += 2
        OPS["add"] += 2
        OPS["cmp"] += 1
        t = a1 * x1
        t = t + a2 * x2
        t = t + c
        if t >= 0:
            lo = mid + 1
        else:
            hi = mid
    j = lo
    cell = struct["trap"][i][j]
    ((t0, t1), tb) = struct["cells"][cell]["term"]
    OPS["mul"] += 2
    OPS["add"] += 2
    v = t0 * x1
    v = v + t1 * x2
    v = v + tb
    return v, j, cell


def eval_SB(struct, x1, x2, zero):
    """Impl B query: same slab search + persistent-tree walk.
    Returns (value, j, cell)."""
    bs = struct["bs"]
    lo, hi = 0, len(bs)
    while lo < hi:
        mid = (lo + hi) // 2
        OPS["cmp"] += 1
        if x1 < bs[mid]:
            hi = mid
        else:
            lo = mid + 1
    i = lo - 1
    if i >= len(struct["roots"]):
        i = len(struct["roots"]) - 1
    n = struct["roots"][i]
    j = 0
    while n is not None:
        (_, a1, a2, c, _, _) = n[0]
        OPS["mul"] += 2
        OPS["add"] += 2
        OPS["cmp"] += 1
        t = a1 * x1
        t = t + a2 * x2
        t = t + c
        if t >= 0:
            j += _sz(n[1]) + 1
            n = n[2]
        else:
            n = n[1]
    cell = struct["trap"][i][j]
    ((t0, t1), tb) = struct["cells"][cell]["term"]
    OPS["mul"] += 2
    OPS["add"] += 2
    v = t0 * x1
    v = v + t1 * x2
    v = v + tb
    return v, j, cell


def eval_L(struct, x1, x2, zero):
    """Linear scan over the per-cell affine table (alternative (b),
    primary reading).  Returns (value, cell) or (None, None)."""
    for ci, cell in enumerate(struct["cells"]):
        ok = True
        for (a, bb) in cell["cons"]:
            OPS["mul"] += 2
            OPS["add"] += 1
            OPS["cmp"] += 1
            s = a[0] * x1
            s = s + a[1] * x2
            if s > bb:
                ok = False
                break
        if ok:
            ((t0, t1), tb) = cell["term"]
            OPS["mul"] += 2
            OPS["add"] += 2
            v = t0 * x1
            v = v + t1 * x2
            v = v + tb
            return v, ci
    return None, None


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


def eval_R(rep, x1, x2, zero):
    """Supplementary: the exp-018 REGION dense-pattern evaluation
    (reps.route_eval arithmetic, mirrored with counters).
    Returns value or None."""
    walls = rep["region"]["walls"]
    pi = 0
    for (a1, a2, c) in walls:
        OPS["mul"] += 2
        OPS["add"] += 2
        OPS["cmp"] += 1
        t = a1 * x1
        t = t + a2 * x2
        t = t + c
        pi = (pi << 1) | (1 if t >= 0 else 0)
    idx = rep["region"]["table"].get(pi)
    if idx is None:
        return None
    ((t0, t1), tb) = rep["region"]["terms"][idx]
    OPS["mul"] += 2
    OPS["add"] += 2
    v = t0 * x1
    v = v + t1 * x2
    v = v + tb
    return v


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


# ------------------------------------------------------------ per net -----

def mean(xs):
    return sum(xs) / len(xs)


def median(xs):
    s = sorted(xs)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def storage_bytes(structA, structB_roots, nodes, M):
    cells = structA["cells"]
    n_cells = len(cells)
    nb = len(structA["bs"])
    sum_k = sum(len(s) for s in structA["slabs"])
    sum_kp = sum(len(s) + 1 for s in structA["slabs"])
    n_lines = len({t[0] for t in structA["lines"]})
    bytesA = (16 * 3 * n_cells + 16 * nb + 8 * sum_k + 8 * sum_kp
              + 16 * 3 * n_lines)
    bytesB = (16 * 3 * n_cells + 16 * 3 * n_lines + 16 * nb
              + 8 * len(structB_roots) + 24 * nodes)
    return bytesA, bytesB


def process_net(net_id, net, rec):
    t0 = time.time()
    rep = reps.build(net)
    t_rep = time.time() - t0
    cells, M = rederive_cells(net)
    assert len(cells) == rep["n_cells"], "BG1: cell count mismatch"
    rec.update({"n_cells": len(cells),
                "pieces": rep["region"]["pieces"],
                "walls": len(rep["region"]["walls"]),
                "M": str(M),
                "bytes_region": rep["region"]["bytes"],
                "bytes_cellsrep": rep["cells_rep"]["bytes"],
                "ops_region_model": rep["region"]["ops"],
                "ops_net_model": rep["ops_net"],
                "t_repbuild_s": round(t_rep, 3)})
    # ---- structure build (Fractions; the real structure)
    t1 = time.time()
    structA = build_structure(cells, M)
    _B_NODES[0] = 0
    rootsB = build_structure_B(structA)
    nodes = _B_NODES[0]
    structA["roots"] = rootsB
    structA["nodes"] = nodes
    t_build = time.time() - t1
    # ---- query set
    Q, qmeta = make_queries(cells, M)
    rec["q_counts"] = qmeta
    rec["n_query"] = len(Q)
    # ---- pass 1: site counters, values, G1 checks
    zero = F(0)
    g1 = {"S": 0, "L": 0, "D": 0, "R": 0, "B": 0, "j": 0, "Lrf": 0,
          "Rrf": 0}
    perq = {"S": [], "L": [], "D": [], "R": [], "B": []}
    vals = {k: [] for k in ("S", "B", "L", "D", "R")}
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, sj, sc = eval_S(structA, x1, x2, zero)
        s_ops = ops_snap()
        ops_reset()
        bv, bj, bc = eval_SB(structA, x1, x2, zero)
        b_ops = ops_snap()
        ops_reset()
        lv, lc = eval_L(structA, x1, x2, zero)
        l_ops = ops_snap()
        if lv is None:
            g1["Lrf"] += 1
        ops_reset()
        dv = eval_D(net.layers, x1, x2, zero)
        d_ops = ops_snap()
        ops_reset()
        rv = eval_R(rep, x1, x2, zero)
        r_ops = ops_snap()
        if rv is None:
            g1["Rrf"] += 1
        if sv != f_net:
            g1["S"] += 1
        if bv != f_net:
            g1["B"] += 1
        if lv != f_net:
            g1["L"] += 1
        if dv != f_net:
            g1["D"] += 1
        if rv != f_net:
            g1["R"] += 1
        if sj != bj or sc != bc:
            g1["j"] += 1
        perq["S"].append(s_ops)
        perq["B"].append(b_ops)
        perq["L"].append(l_ops)
        perq["D"].append(d_ops)
        perq["R"].append(r_ops)
        vals["S"].append((sv, sj, sc))
        vals["B"].append((bv, bj, bc))
        vals["L"].append((lv, lc))
        vals["D"].append(dv)
        vals["R"].append(rv)
    rec["g1_pass1"] = g1
    rec["fvals_sample"] = [str(reps.net_eval(net, q)) for q in Q[:3]]
    # ---- pass 2: CF build + independent counter + value equality
    for k in CNT:
        CNT[k] = 0
    cf_cells = cfify(cells)
    cf_M = CF(M)
    cf_structA = build_structure(cf_cells, cf_M)
    _B_NODES[0] = 0
    cf_rootsB = build_structure_B(cf_structA)
    cf_structA["roots"] = cf_rootsB
    build_ops = dict(CNT)
    assert cf_structA["trap"] == structA["trap"], "CF trap table differs"
    assert len(cf_structA["slabs"]) == len(structA["slabs"])
    cf_net_layers = cfify(net.layers)
    cf_rep = {"region": {"walls": cfify(rep["region"]["walls"]),
                         "table": rep["region"]["table"],
                         "terms": cfify(rep["region"]["terms"])}}
    cf_zero = CF(0)
    g1["CNT"] = 0
    for qi, (x1, x2) in enumerate(Q):
        cx1, cx2 = cfify(x1), cfify(x2)
        for name, fn, args in (
                ("S", eval_S, (cf_structA, cx1, cx2, cf_zero)),
                ("B", eval_SB, (cf_structA, cx1, cx2, cf_zero)),
                ("L", eval_L, (cf_structA, cx1, cx2, cf_zero)),
                ("D", eval_D, (cf_net_layers, cx1, cx2, cf_zero)),
                ("R", eval_R, (cf_rep, cx1, cx2, cf_zero))):
            for k in CNT:
                CNT[k] = 0
            ops_reset()
            val = fn(*args)
            site = (OPS["mul"], OPS["add"], OPS["cmp"])
            arith = (CNT["mul"], CNT["add"], CNT["cmp"])
            if site != arith:
                g1["CNT"] += 1
            if uncf(val) != vals[name][qi]:
                g1["CNT"] += 1
    rec["g1_pass2_cnt"] = g1["CNT"]
    rec["build_ops"] = {k: build_ops[k] for k in
                        ("mul", "add", "cmp", "div")}
    rec["t_structbuild_s"] = round(t_build, 3)
    rec["t_cfbuild_s"] = round(time.time() - t1 - t_build, 3)
    # ---- red/green validator sensitivity (prereg §6)
    q0 = None
    for p in Q:
        if p in {(F(-4) + F(i, 4), F(-4) + F(j, 4))
                 for i in range(33) for j in range(33)}:
            q0 = p
            break
    if q0 is None:
        q0 = Q[0]
    red = copy.deepcopy(structA)
    bs = red["bs"]
    si = len(bs) - 2
    for idx in range(len(bs) - 1):
        if bs[idx] <= q0[0] < bs[idx + 1]:
            si = idx
            break
    ops_reset()
    _, j0, c0 = eval_S(red, q0[0], q0[1], zero)
    t_orig = red["cells"][red["trap"][si][j0]]["term"]
    diff_cell = None
    for ci, cell in enumerate(red["cells"]):
        if cell["term"] != t_orig:
            diff_cell = ci
            break
    if diff_cell is not None:
        red["trap"][si][j0] = diff_cell
    else:
        ((t0r, t1r), tbr) = red["cells"][red["trap"][si][j0]]["term"]
        red["cells"][red["trap"][si][j0]]["term"] = \
            ((t0r + 1, t1r), tbr)
    n_red = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, _, _ = eval_S(red, x1, x2, zero)
        if sv != f_net:
            n_red += 1
    if n_red == 0 and diff_cell is not None:
        # fallback: every in-trapezoid query sat on the two terms'
        # agreement line — perturb the term itself instead
        red = copy.deepcopy(structA)
        ((t0r, t1r), tbr) = red["cells"][red["trap"][si][j0]]["term"]
        red["cells"][red["trap"][si][j0]]["term"] = ((t0r + 1, t1r), tbr)
        n_red = 0
        for (x1, x2) in Q:
            f_net = reps.net_eval(net, (x1, x2))
            ops_reset()
            sv, _, _ = eval_S(red, x1, x2, zero)
            if sv != f_net:
                n_red += 1
    rec["redgreen_mismatches"] = n_red
    assert n_red >= 1, "red/green failed to fire"
    # ---- aggregates
    for name in ("S", "L", "D", "R", "B"):
        tot = [sum(t) for t in zip(*perq[name])]
        totals = [a + b + c for (a, b, c) in perq[name]]
        rec["mean_" + name] = str(mean(totals))
        rec["median_" + name] = str(median(totals))
        rec["max_" + name] = max(totals)
        rec["split_mean_" + name] = [
            str(mean([t[0] for t in perq[name]])),
            str(mean([t[1] for t in perq[name]])),
            str(mean([t[2] for t in perq[name]]))]
    rec["perq_ops"] = {name: perq[name] for name in perq}
    # ---- storage + preprocessing + amortization
    bytesA, bytesB = storage_bytes(structA, rootsB, nodes, M)
    rec["bytes_structA"] = bytesA
    rec["bytes_structB"] = bytesB
    rec["bytesA_x_region"] = str(F(bytesA, rep["region"]["bytes"]))
    rec["bytesB_x_region"] = str(F(bytesB, rep["region"]["bytes"]))
    rec["bytesA_x_cellsrep"] = str(F(bytesA, rep["cells_rep"]["bytes"]))
    rec["nodes_B"] = nodes
    bo = (rec["build_ops"]["mul"] + rec["build_ops"]["add"]
          + rec["build_ops"]["cmp"] + rec["build_ops"]["div"])
    rec["build_ops_total"] = bo
    dm = F(rec["mean_D"])
    sm = F(rec["mean_S"])
    if dm > sm:
        rec["Qstar"] = str(F(bo) / (dm - sm))
    else:
        rec["Qstar"] = None
    rec["n_slabs"] = len(structA["slabs"])
    rec["sum_seps"] = sum(len(s) for s in structA["slabs"])
    rec["n_lines"] = len({t[0] for t in structA["lines"]})
    return rec


# ---------------------------------------------------------------- main ----

def main():
    t0 = time.time()
    print("λ115 point-location exact evaluation — registered run\n",
          flush=True)
    jobs = [("rand%02d" % k, fc1.random_net(k)[0]) for k in PRIMARY]
    jobs += [("sec_w%d_i%d" % (w, i), gen_secondary(w, i))
             for (w, i) in SEC_ARCHS]
    if SMOKE:
        jobs = jobs[:1] + [("sec_w3_i0", gen_secondary(3, 0))]
    results = {}
    for (nid, net) in jobs:
        print("NET %s (sizes %s)" % (nid, net.sizes), flush=True)
        rec = {"net": nid, "sizes": list(net.sizes)}
        try:
            process_net(nid, net, rec)
        except AssertionError as e:
            rec["status"] = "BUILD/GATE FAIL: %s" % e
            print("  FAIL: %s" % e, flush=True)
            results[nid] = rec
            continue
        rec["status"] = "ok"
        print("  cells %d pieces %d walls %d |Q| %d "
              "mean S %s L %s D %s R %s"
              % (rec["n_cells"], rec["pieces"], rec["walls"],
                 rec["n_query"], rec["mean_S"][:8], rec["mean_L"][:8],
                 rec["mean_D"][:8], rec["mean_R"][:8]), flush=True)
        results[nid] = rec
    json.dump(results, open(os.path.join(
        HERE, "results-pointloc.json"), "w"), indent=1)
    print("results -> results-pointloc.json (%.0fs total)"
          % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
