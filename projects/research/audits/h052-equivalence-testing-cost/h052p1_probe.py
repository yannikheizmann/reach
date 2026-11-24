#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""h052p1_probe.py — H052-P1: the certified cost of trusting a
stored canonical artifact — uniform Lipschitz-certified grid vs
worst-first adaptive (A1) vs wall-hinted adaptive (A2) verification,
over the frozen 9-net H044 universe and four artifact classes
(HONEST / TERM-SWAP / BUMP / PHANTOM).

Frozen prereg: audits/h052-equivalence-testing-cost/skeleton.md
(commit d71220d) + §9 AMENDMENT-1 (pre-instrument, GOVERNING). Bars
W-H52/K-H52/X-H52 frozen there. Record:
hypotheses/H052-certified-equivalence-testing-cost.md.

Machinery reused verbatim: H049-P1's load_universe / net_cells /
cell_terms / poly_of / clip_halfplane / poly_area2 (loader committed
0eef35b); exact net evaluation from the layers directly.

All arithmetic EXACT (Fractions). No floats in the deterministic
core (timings excluded). Exit 0 clean / 1 X-H52 / 2 crash. P-DET:
the deterministic core is computed twice in-process and must be
byte-identical (timing keys excluded).

Modes: --smoke = the §7 battery on the pinned subset; no args = the
full registered fire (24 instances x 4 eps x 3 arms).
"""

import heapq
import importlib.util
import json
import math
import os
import sys
import time
from fractions import Fraction as F

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(200000)

ROOT = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
SMOKE = "--smoke" in sys.argv   # WPH clears sys.argv at import

DELTA = F(1, 4)
EPS_LADDER = [F(1), F(1, 4), F(1, 16), F(1, 256)]
Q_BUDGET = 100000            # distinct f_N queries per arm-run
TIME_CAP = 300.0             # process-seconds per arm-run
HONEST_ORDER = ["nu-1|-7|-2", "nu-1|-7|-1", "nu-1|-7|-1/2",
                "nu-1|-7|0", "tr-bump-a0-s0", "tr-bump-a1-s0",
                "tr-bump-a2-s1", "pencil", "pencil2"]
SWAP_NETS = ["pencil2", "nu-1|-7|0", "tr-bump-a0-s0"]
WALL_NETS = ["pencil", "tr-bump-a1-s0"]
BUMP_WS = [F(1, 2), F(1, 16), F(1, 256), F(1, 4096)]
PHANTOM_WS = [F(1, 16), F(1, 4096)]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


H49 = _load("h049p1_probe", os.path.join(
    ROOT, "audits", "h049-rate-distortion", "h049p1_probe.py"))
clip_halfplane = H49.clip_halfplane
poly_area2 = H49.poly_area2
net_cells = H49.net_cells
cell_terms = H49.cell_terms
poly_of = H49.poly_of
BOX = H49.BOX
load_universe = H49.load_universe


# ---------------- exact net evaluation + Lipschitz -----------------------
def f_eval(layers, x, y):
    (W1, b1), (W2, b2), (W3, b3) = layers
    h1 = []
    for j in range(len(W1)):
        v = W1[j][0] * x + W1[j][1] * y + b1[j]
        h1.append(v if v > 0 else F(0))
    h2 = []
    for i in range(len(W2)):
        s = b2[i]
        W2i = W2[i]
        for j in range(len(h1)):
            if h1[j]:
                s += W2i[j] * h1[j]
        h2.append(s if s > 0 else F(0))
    out = b3[0]
    for i in range(len(h2)):
        if h2[i]:
            out += W3[0][i] * h2[i]
    return out


def lip_inf(layers):
    """l_infty Lipschitz upper bound: max row-sum of |W3|@|W2|@|W1|
    (sound; every hand pin uses this same formula, AMENDMENT-1 A1)."""
    (W1, b1), (W2, b2), (W3, b3) = layers
    k1 = len(W1)
    t = [sum(abs(W3[0][i]) * abs(W2[i][j]) for i in range(len(W2)))
         for j in range(k1)]
    L = F(0)
    for col in (0, 1):
        L += sum(t[j] * abs(W1[j][col]) for j in range(k1))
    return L


# ---------------- geometry ------------------------------------------------
def rect_poly(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def bbox_of(poly):
    xs = [v[0] for v in poly]
    ys = [v[1] for v in poly]
    return min(xs), max(xs), min(ys), max(ys)


def norm_form(frm):
    a, b, c, kp = frm
    if a < 0 or (a == 0 and b < 0):
        return (-a, -b, -c, not kp)
    return (a, b, c, kp)


def chord_midpoint(frm, rect):
    """Midpoint of the chord of the line a*x+b*y+c=0 crossing rect,
    or None when the chord has no positive length. Exact."""
    a, b, c = frm[0], frm[1], frm[2]
    x0, x1, y0, y1 = rect
    poly = clip_halfplane(rect_poly(x0, x1, y0, y1), a, b, c, True)
    if not poly:
        return None
    pts = sorted(set(p for p in poly
                     if a * p[0] + b * p[1] + c == 0))
    if len(pts) < 2:
        return None
    p, q = pts[0], pts[-1]
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def crossing_walls(walls, rect):
    out = []
    for w in walls:
        if chord_midpoint(w, rect) is not None:
            out.append(w)
    return out


# ---------------- the stored artifact -------------------------------------
class Artifact:
    """Stored (wall list + per-cell affine terms) artifact with its
    point-location evaluation. cells = list of form-lists
    [(a,b,c,kp),...] (kp=True: a*x+b*y+c >= 0 required)."""

    def __init__(self, tag, cells, terms, layers):
        self.tag = tag
        self.cells = cells
        self.terms = terms
        self.layers = layers
        self.polys = [poly_of(c) for c in cells]
        for p in self.polys:
            assert p is not None and len(p) >= 1, \
                "empty cell in %s" % tag
        self.bbs = [bbox_of(p) for p in self.polys]
        ws = set()
        for c in cells:
            for frm in c:
                ws.add(norm_form(frm))
        self.walls = sorted(ws)
        self._cont = None

    def locate(self, x, y):
        for i in range(len(self.cells)):
            bb = self.bbs[i]
            if x < bb[0] or x > bb[1] or y < bb[2] or y > bb[3]:
                continue
            ok = True
            for (a, b, c, kp) in self.cells[i]:
                v = a * x + b * y + c
                if (kp and v < 0) or ((not kp) and v > 0):
                    ok = False
                    break
            if ok:
                return i
        raise AssertionError("locate failed for %s at (%s,%s)"
                             % (self.tag, x, y))

    def fC(self, x, y):
        t = self.terms[self.locate(x, y)]
        return t[0] * x + t[1] * y + t[2]

    def continuous(self):
        if self._cont is None:
            self._cont = self._check_cont()
        return self._cont

    def _check_cont(self):
        n = len(self.cells)
        for i in range(n):
            bi = self.bbs[i]
            for j in range(i + 1, n):
                bj = self.bbs[j]
                if (bi[1] < bj[0] or bj[1] < bi[0]
                        or bi[3] < bj[2] or bj[3] < bi[2]):
                    continue
                poly = self.polys[i]
                ok = True
                for (a, b, c, kp) in self.cells[j]:
                    poly = clip_halfplane(poly, a, b, c, kp)
                    if not poly:
                        ok = False
                        break
                if not ok or not poly:
                    continue
                area = abs(poly_area2(poly))
                assert area == 0, \
                    "positive-area overlap %s cells %d/%d" \
                    % (self.tag, i, j)
                ti, tj = self.terms[i], self.terms[j]
                for v in poly:
                    d = ((ti[0] - tj[0]) * v[0]
                         + (ti[1] - tj[1]) * v[1] + (ti[2] - tj[2]))
                    if d != 0:
                        return False
        return True

    def LC(self):
        if not self.continuous():
            return None
        return max(abs(t[0]) + abs(t[1]) for t in self.terms)

    def area_sum(self):
        return sum(abs(poly_area2(p)) for p in self.polys)


# ---------------- mutations (AMENDMENT-1 constructions) -------------------
def side_cell(art, wall_key):
    """Argmax-area cell containing a form normalizing to wall_key
    (ties: lowest index). Returns (index, the stored form tuple)."""
    best_i, best_area, best_frm = None, None, None
    for i, c in enumerate(art.cells):
        for frm in c:
            if norm_form(frm) == wall_key:
                area = abs(poly_area2(art.polys[i]))
                if best_i is None or area > best_area:
                    best_i, best_area, best_frm = i, area, frm
                break
    assert best_i is not None, "no side cell for wall %s" % (wall_key,)
    return best_i, best_frm


def pick_wall(art):
    """Frozen rule A4 (AMENDMENT-1, revised at first smoke): among
    stored oblique forms whose chord crosses the box interior AND
    whose argmax-area side cell has inward s*g extent > 1/2
    (construction validity for every bump width), maximize the side
    cell's area, ties by |a|+|b| then lexicographic (a,b,c,kp)."""
    best = None
    for frm in art.walls:
        a, b, c, kp = frm
        if a == 0 or b == 0:
            continue
        if chord_midpoint(frm, (-2, 2, -2, 2)) is None:
            continue
        ci, sfrm = side_cell(art, norm_form(frm))
        s = 1 if sfrm[3] else -1
        ext = max(s * (sfrm[0] * p[0] + sfrm[1] * p[1] + sfrm[2])
                  for p in art.polys[ci])
        if ext <= F(1, 2):
            continue
        area = abs(poly_area2(art.polys[ci]))
        key = (-area, -(abs(a) + abs(b)), a, b, c, kp)
        if best is None or key < best[0]:
            best = (key, frm)
    assert best is not None, "no qualifying wall in %s" % art.tag
    return best[1]


def make_swap(art, delta=DELTA):
    ci = max(range(len(art.cells)),
             key=lambda i: (abs(poly_area2(art.polys[i])), -i))
    terms = list(art.terms)
    t = terms[ci]
    terms[ci] = (t[0], t[1], t[2] + delta)
    return Artifact(art.tag + "|swap", list(art.cells), terms,
                    art.layers), {"cell": ci,
                                  "term": [str(v) for v in terms[ci]]}


def _split_along(art, wall):
    """The stored wall form wf in the argmax side cell; s = +1 if the
    cell occupies g>=0 else -1; returns (cell_index, s, (A,B,C))
    with s*g the inward coordinate (AMENDMENT-1 A1: form-value units
    on the stored scale)."""
    wk = norm_form(wall)
    ci, frm = side_cell(art, wk)
    a, b, c, kp = frm
    s = 1 if kp else -1
    return ci, s, (s * a, s * b, s * c)


def make_bump(art, w, delta=DELTA):
    wall = pick_wall(art)
    ci, s, (A, B, C) = _split_along(art, wall)
    cell = list(art.cells[ci])
    T = art.terms[ci]
    k = (2 * delta) / w
    far = (A, B, C - w, True)          # s*g >= w
    apexL = (A, B, C - w / 2, False)   # s*g <= w/2
    apexR = (A, B, C - w / 2, True)    # s*g >= w/2
    near = (A, B, C - w, False)        # s*g <= w
    cells = [c for i2, c in enumerate(art.cells) if i2 != ci]
    terms = [t for i2, t in enumerate(art.terms) if i2 != ci]
    cells.append(cell + [far])
    terms.append(T)
    cells.append(cell + [apexL])
    terms.append((T[0] + k * A, T[1] + k * B, T[2] + k * C))
    cells.append(cell + [apexR, near])
    terms.append((T[0] - k * A, T[1] - k * B,
                  T[2] - k * C + 2 * delta))
    new = Artifact(art.tag + "|bump", cells, terms, art.layers)
    n = len(cells)
    pins = {"wall": [str(v) for v in wall], "cell": ci, "w": str(w),
            "k": str(k),
            "apex": [str(A), str(B), str(C - w / 2)],
            "strip_area": str(abs(poly_area2(new.polys[n - 2]))
                              + abs(poly_area2(new.polys[n - 1])))}
    return new, pins


def make_phantom(art, w):
    wall = pick_wall(art)
    ci, s, (A, B, C) = _split_along(art, wall)
    cell = list(art.cells[ci])
    T = art.terms[ci]
    left = (A, B, C - w, False)        # s*g <= w
    right = (A, B, C - w, True)        # s*g >= w
    cells = [c for i2, c in enumerate(art.cells) if i2 != ci]
    terms = [t for i2, t in enumerate(art.terms) if i2 != ci]
    cells.append(cell + [left])
    terms.append(T)
    cells.append(cell + [right])
    terms.append(T)
    new = Artifact(art.tag + "|phantom", cells, terms, art.layers)
    pins = {"wall": [str(v) for v in wall], "cell": ci, "w": str(w)}
    return new, pins


# ---------------- arm U ---------------------------------------------------
def arm_U(art, LN, LC, eps, budget=Q_BUDGET, tcap=TIME_CAP,
          force_LC=None):
    """Uniform Lipschitz-certified grid. Certificate (exact):
    m + (LN+LC)*h/2 <= eps with h = 4/k. Grid rows beyond budget are
    never enumerated (REQUIRED-k reported, skeleton §3). force_LC:
    battery-only known-bad path (leg 4)."""
    if force_LC is not None:
        LC = force_LC
    rec = {"arm": "U", "eps": str(eps)}
    if LC is None:
        rec.update(verdict="UNRESOLVED", required_k="INF",
                   queries=0, why="L_C infinite (discontinuous)")
        return rec
    Lsum = LN + LC
    k = max(2, math.ceil(2 * Lsum / eps))
    queries = 0
    seen = {}
    grids = []
    t_start = time.process_time()
    while True:
        npts = (k + 1) * (k + 1)
        if queries + npts > budget:
            rec.update(verdict="UNRESOLVED-at-budget",
                       required_k=str(k), queries=queries,
                       grids=grids)
            return rec
        h = F(4, k)
        grids.append(str(k))
        m = F(0)
        refute = None
        for i in range(k + 1):
            x = F(-2) + h * i
            if time.process_time() - t_start > tcap:
                rec.update(verdict="UNRESOLVED-at-time",
                           required_k=str(k), queries=queries,
                           grids=grids)
                return rec
            for j in range(k + 1):
                y = F(-2) + h * j
                key = (x, y)
                if key in seen:
                    d = seen[key]
                else:
                    fn = f_eval(art.layers, x, y)
                    fc = art.fC(x, y)
                    d = abs(fn - fc)
                    seen[key] = d
                    queries += 1
                if d > m:
                    m = d
                if d > eps:
                    refute = ((str(x), str(y)), str(d))
                    break
            if refute:
                break
        if refute:
            rec.update(verdict="REFUTE", queries=queries,
                       point=refute[0], mismatch=refute[1],
                       k=str(k), m=str(m))
            return rec
        if m + Lsum * h / 2 <= eps:
            rec.update(verdict="ACCEPT", queries=queries,
                       k=str(k), m=str(m))
            return rec
        if eps - m <= 0:
            rec.update(verdict="UNRESOLVED", required_k="INF",
                       queries=queries, m=str(m),
                       why="m == eps (no strict slack)", grids=grids)
            return rec
        k = max(k + 1, math.ceil(2 * Lsum / (eps - m)))


# ---------------- arms A1 / A2 -------------------------------------------
def arm_A(art, LN, LC, eps, budget=Q_BUDGET, tcap=TIME_CAP,
          hint=False):
    """Quadtree refinement. b(rect) = max corner mismatch +
    (LN+LC)*side/2 (INF when LC is None). Worst-first; ties by
    insertion order. hint=True: A2 — wall-containing rects first,
    and a chord-midpoint probe of every claimed wall crossing a
    selected rect before splitting (AMENDMENT-1 A2; hints only rank
    and probe — the Lipschitz bound alone certifies)."""
    Lsum = None if LC is None else LN + LC
    name = "A2" if hint else "A1"
    rec = {"arm": name, "eps": str(eps)}
    cache = {}
    state = {"refute": None}

    def q(x, y):
        key = (x, y)
        if key not in cache:
            fn = f_eval(art.layers, x, y)
            fc = art.fC(x, y)
            d = abs(fn - fc)
            cache[key] = d
            if d > eps and state["refute"] is None:
                state["refute"] = (key, d)
        return cache[key]

    order = [0]
    hw, hp = [], []
    stats = {"splits": 0, "max_depth": 0, "probes": 0, "cells": 0}

    def corners(rect):
        x0, x1, y0, y1 = rect
        return [q(x0, y0), q(x1, y0), q(x1, y1), q(x0, y1)]

    def insert(rect, depth, crossing):
        cm = corners(rect)      # ALWAYS: refutation probe + b's m-term
        b = None if Lsum is None else \
            max(cm) + Lsum * (rect[1] - rect[0]) / 2
        stats["cells"] += 1
        if b is not None and b <= eps:
            return
        order[0] += 1
        if b is None:
            key = (0, 0, order[0])
        else:
            key = (1, -b, order[0])
        ent = (key, rect, depth, crossing)
        heapq.heappush(hw if (hint and crossing) else hp, ent)
        stats["max_depth"] = max(stats["max_depth"], depth)

    def book_refute(how):
        p, d = state["refute"]
        rec.update(verdict="REFUTE", queries=len(cache),
                   point=(str(p[0]), str(p[1])), mismatch=str(d),
                   splits=stats["splits"], how=how,
                   max_depth=stats["max_depth"],
                   probes=stats["probes"])
        return rec

    t_start = time.process_time()
    root = (F(-2), F(2), F(-2), F(2))
    root_cross = crossing_walls(art.walls, root) if hint else []
    insert(root, 0, root_cross)
    while hw or hp:
        if len(cache) >= budget or \
                time.process_time() - t_start > tcap:
            rec.update(verdict="UNRESOLVED-at-budget"
                       if len(cache) >= budget else
                       "UNRESOLVED-at-time",
                       queries=len(cache), splits=stats["splits"],
                       max_depth=stats["max_depth"],
                       probes=stats["probes"],
                       cells_at_halt=stats["cells"])
            return rec
        ent = heapq.heappop(hw) if (hint and hw) \
            else heapq.heappop(hp)
        _, rect, depth, crossing = ent
        if hint and crossing:
            for w in crossing:
                if len(cache) >= budget:
                    break
                cm = chord_midpoint(w, rect)
                if cm is None:
                    continue
                stats["probes"] += 1
                q(cm[0], cm[1])
                if state["refute"] is not None:
                    return book_refute("wall-probe")
        if state["refute"] is not None:
            return book_refute("corner")
        x0, x1, y0, y1 = rect
        xm = (x0 + x1) / 2
        ym = (y0 + y1) / 2
        kids = [(x0, xm, y0, ym), (xm, x1, y0, ym),
                (x0, xm, ym, y1), (xm, x1, ym, y1)]
        stats["splits"] += 1
        for r in kids:
            cr = crossing_walls(crossing, r) if hint else []
            insert(r, depth + 1, cr)
    if state["refute"] is not None:
        return book_refute("corner")
    rec.update(verdict="ACCEPT", queries=len(cache),
               splits=stats["splits"], max_depth=stats["max_depth"],
               probes=stats["probes"], cells=stats["cells"])
    return rec


# ---------------- instance assembly ---------------------------------------
def build_instances(nets):
    base = {}
    for tag in HONEST_ORDER:
        layers = nets[tag].layers
        cells = net_cells(layers, BOX)
        terms = cell_terms(layers, cells)
        forms = [c["forms"] for c in cells]
        base[tag] = Artifact(tag, forms, terms, layers)
    inst = []
    for tag in HONEST_ORDER:
        art = base[tag]
        inst.append(dict(id="honest/" + tag, cls="HONEST",
                         art=art, LN=lip_inf(art.layers),
                         LC=art.LC(), pins={}))
    for tag in SWAP_NETS:
        art, pins = make_swap(base[tag])
        inst.append(dict(id="swap/" + tag, cls="TERM-SWAP",
                         art=art, LN=lip_inf(art.layers),
                         LC=art.LC(), pins=pins))
    for tag in WALL_NETS:
        for w in BUMP_WS:
            art, pins = make_bump(base[tag], w)
            inst.append(dict(id="bump/%s/%s" % (tag, w), cls="BUMP",
                             art=art, LN=lip_inf(art.layers),
                             LC=art.LC(), pins=pins))
    for tag in WALL_NETS:
        for w in PHANTOM_WS:
            art, pins = make_phantom(base[tag], w)
            inst.append(dict(id="phantom/%s/%s" % (tag, w),
                             cls="PHANTOM", art=art,
                             LN=lip_inf(art.layers), LC=art.LC(),
                             pins=pins))
    return inst, base


def run_instance(inst, ladder=EPS_LADDER):
    out = {"id": inst["id"], "cls": inst["cls"],
           "L_N": str(inst["LN"]),
           "L_C": "INF" if inst["LC"] is None else str(inst["LC"]),
           "continuous": inst["art"].continuous(),
           "area_sum": str(inst["art"].area_sum()),
           "pins": inst["pins"], "runs": []}
    for eps in ladder:
        out["runs"].append(arm_U(inst["art"], inst["LN"],
                                 inst["LC"], eps))
        out["runs"].append(arm_A(inst["art"], inst["LN"],
                                 inst["LC"], eps, hint=False))
        out["runs"].append(arm_A(inst["art"], inst["LN"],
                                 inst["LC"], eps, hint=True))
    return out


# ---------------- battery (§5 legs + construction gates) ------------------
def battery(instances_by_id, base, full_rows=None):
    """Returns (ok, details). full_rows = the complete (cls, run,
    id, eps) table in full mode; None in smoke mode (the row-scan
    legs then run on the smoke subset at eps in {1, 1/16})."""
    fails = []
    det = []

    def check(name, cond, note=""):
        det.append("%s %s %s" % ("PASS" if cond else "FAIL",
                                name, note))
        if not cond:
            fails.append(name)

    # S0 loader gate
    for tag in HONEST_ORDER:
        art = base[tag]
        check("S0-area/%s" % tag, art.area_sum() == F(32))
        for i, p in enumerate(art.polys):
            if abs(poly_area2(p)) == 0:
                continue
            cx = sum(v[0] for v in p) / len(p)
            cy = sum(v[1] for v in p) / len(p)
            t = art.terms[i]
            check("S0-term/%s/%d" % (tag, i),
                  t[0] * cx + t[1] * cy + t[2]
                  == f_eval(art.layers, cx, cy))

    # construction gates
    for iid in sorted(instances_by_id):
        inst = instances_by_id[iid]
        cls, art = inst["cls"], inst["art"]
        check("G-area/%s" % iid, art.area_sum() == F(32))
        if cls == "TERM-SWAP":
            check("G-cont/%s" % iid, art.continuous() is False)
            check("G-LC/%s" % iid, art.LC() is None)
        else:
            check("G-cont/%s" % iid, art.continuous() is True)
            check("G-LC/%s" % iid, art.LC() is not None)
        if cls == "BUMP":
            check("G-strip/%s" % iid,
                  F(inst["pins"]["strip_area"]) > 0,
                  inst["pins"]["strip_area"])
        if cls == "PHANTOM":
            htag = iid.split("/")[1]
            hon = base[htag]
            check("G-phanLC/%s" % iid, art.LC() == hon.LC())
            for pt in [(F(-2), F(-2)), (F(2), F(2)), (F(0), F(0)),
                       (F(1, 3), F(-1, 5))]:
                check("G-phanf/%s" % iid,
                      art.fC(pt[0], pt[1])
                      == f_eval(art.layers, pt[0], pt[1]))

    # LEG 1: pencil honest @ eps=1/4, arm U — hand pins (committed
    # weights: L_N = 2, L_C = 2, k0 = 32, 33^2 = 1089 queries).
    penc = instances_by_id["honest/pencil"]
    check("LEG1-LN", penc["LN"] == 2, str(penc["LN"]))
    check("LEG1-LC", penc["LC"] == 2, str(penc["LC"]))
    r = arm_U(penc["art"], penc["LN"], penc["LC"], F(1, 4))
    check("LEG1-k0", r.get("k") == "32", str(r.get("k")))
    check("LEG1-ACCEPT", r["verdict"] == "ACCEPT", r["verdict"])
    check("LEG1-queries", r.get("queries") == 33 * 33,
          str(r.get("queries")))

    # LEG 2: pencil2 term-swap @ eps=1/16 — REFUTE with mismatch
    # exactly delta.
    sw = instances_by_id["swap/pencil2"]
    r = arm_A(sw["art"], sw["LN"], sw["LC"], F(1, 16), hint=False)
    check("LEG2-REFUTE", r["verdict"] == "REFUTE", r["verdict"])
    if r["verdict"] == "REFUTE":
        check("LEG2-value", r["mismatch"] == str(DELTA),
              r["mismatch"])

    # LEG 3: pencil bump w=1/16 — the probe at the strip's apex-face
    # chord midpoint shows mismatch exactly delta.
    bp = instances_by_id["bump/pencil/1/16"]
    art = bp["art"]
    A, B, C = (F(v) for v in bp["pins"]["apex"])
    n = len(art.cells)
    poly = clip_halfplane(art.polys[n - 2], A, B, C, True)
    pts = sorted(set(p for p in poly
                     if A * p[0] + B * p[1] + C == 0))
    check("LEG3-chord", len(pts) >= 2, str(len(pts)))
    if len(pts) >= 2:
        px = (pts[0][0] + pts[-1][0]) / 2
        py = (pts[0][1] + pts[-1][1]) / 2
        d = abs(f_eval(art.layers, px, py) - art.fC(px, py))
        check("LEG3-value", d == DELTA, str(d))

    # LEG 4: the known-bad L_N-only certificate path on the pencil
    # w=1/256 bump @ eps=1/16 must ACCEPT (the demonstrated
    # unsoundness); the true-LC arm-U row must be
    # UNRESOLVED-at-budget with the battery-recomputed REQUIRED-k.
    bp256 = instances_by_id["bump/pencil/1/256"]
    bad = arm_U(bp256["art"], bp256["LN"], bp256["LC"],
                F(1, 16), force_LC=F(0))
    check("LEG4-badpath-ACCEPT", bad["verdict"] == "ACCEPT",
          bad["verdict"])
    good = arm_U(bp256["art"], bp256["LN"], bp256["LC"], F(1, 16))
    kexp = math.ceil(2 * (bp256["LN"] + bp256["LC"]) * 16)
    check("LEG4-good-UNRESOLVED",
          good["verdict"] == "UNRESOLVED-at-budget"
          and good.get("required_k") == str(kexp),
          "%s %s vs %s" % (good["verdict"],
                           good.get("required_k"), str(kexp)))

    # row-scan legs (2b, 5, and the §4 verdict-semantics rider)
    if full_rows is not None:
        rows = list(full_rows)
    else:
        rows = []
        for iid in sorted(instances_by_id):
            inst = instances_by_id[iid]
            for eps in (F(1), F(1, 16)):
                rows.append((inst["cls"],
                             arm_U(inst["art"], inst["LN"],
                                   inst["LC"], eps), iid, str(eps)))
                rows.append((inst["cls"],
                             arm_A(inst["art"], inst["LN"],
                                   inst["LC"], eps, hint=False),
                             iid, str(eps)))
                rows.append((inst["cls"],
                             arm_A(inst["art"], inst["LN"],
                                   inst["LC"], eps, hint=True),
                             iid, str(eps)))
    ok5 = ok2b = ok_rider = True
    for (cls, r, iid, eps) in rows:
        # arm-A overshoot: one split batch (<= 5 new corner points)
        # may land after the last loop-top budget check; +16 covers.
        if r["arm"] == "U" and r["verdict"].startswith("UNRESOLVED"):
            if "required_k" not in r or \
                    r.get("queries", 0) > Q_BUDGET:
                ok5 = False
        if r["arm"] != "U" and \
                r.get("queries", 0) > Q_BUDGET + 16:
            ok5 = False
        if cls == "TERM-SWAP" and r["verdict"] == "ACCEPT":
            ok2b = False
        if cls in ("TERM-SWAP", "BUMP"):
            if r["verdict"] == "REFUTE" and eps == "1":
                ok_rider = False
            if r["verdict"] == "ACCEPT" and eps in ("1/16",
                                                    "1/256"):
                ok_rider = False
    check("LEG5-budget-honesty", ok5)
    check("LEG2b-no-swap-ACCEPT", ok2b)
    check("RIDER-semantics", ok_rider)
    return (len(fails) == 0), det


# ---------------- smoke mode ------------------------------------------------
def smoke():
    nets, loader_ok = load_universe()
    assert loader_ok, "loader controls failed"
    inst_all, base = build_instances(nets)
    by_id = {i["id"]: i for i in inst_all}
    subset_ids = ["honest/pencil", "swap/pencil2",
                  "bump/pencil/1/16", "bump/pencil/1/256",
                  "phantom/pencil/1/16"]
    sub = {k: by_id[k] for k in subset_ids}
    ok, det = battery(sub, base)
    for line in det:
        print(line)
    if ok:
        print("SMOKE: ALL GREEN (%d checks)" % len(det))
        return 0
    bad = [l for l in det if l.startswith("FAIL")]
    print("SMOKE FAILURES: %d of %d" % (len(bad), len(det)))
    for l in bad:
        print(l)
    return 1


# ---------------- full registered fire -------------------------------------
def core():
    nets, loader_ok = load_universe()
    assert loader_ok, "loader controls failed"
    inst, base = build_instances(nets)
    table = []
    for i in inst:
        row = run_instance(i)
        table.append(row)
        print("done %s" % row["id"], flush=True)
    by_id = {i["id"]: i for i in inst}
    full_rows = []
    for row in table:
        for rr in row["runs"]:
            full_rows.append((row["cls"], rr, row["id"],
                              rr["eps"]))
    legs_ok, det = battery(by_id, base, full_rows=full_rows)
    return {"meta": {"probe": "h052p1", "delta": str(DELTA),
                     "eps_ladder": [str(e) for e in EPS_LADDER],
                     "q_budget": Q_BUDGET, "time_cap": TIME_CAP,
                     "prereg": "skeleton d71220d + AMENDMENT-1"},
            "table": table,
            "legs": {"ok": legs_ok, "details": det}}


def strip_timing(res):
    return {k: v for k, v in res.items()
            if k not in ("cpu_s", "wall_s")}


def main():
    if SMOKE:
        sys.exit(smoke())
    res1 = core()
    res2 = core()
    j1 = json.dumps(strip_timing(res1), sort_keys=True)
    j2 = json.dumps(strip_timing(res2), sort_keys=True)
    pdet = (j1 == j2)
    res1["p_det"] = pdet
    res1["cpu_s"] = time.process_time()
    res1["wall_s"] = time.time() - T0
    path = os.path.join(HERE, "results-h052p1.json")
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(res1, f, sort_keys=True, indent=1)
    os.rename(tmp, path)
    print("P-DET:", "IDENTICAL" if pdet else "DIVERGENT")
    print("legs:", "GREEN" if res1["legs"]["ok"] else "RED")
    sys.exit(0 if (pdet and res1["legs"]["ok"]) else 1)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("ASSERT-FAIL:", e)
        sys.exit(2)
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(2)
