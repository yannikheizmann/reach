# W2 PROBE-SMOKE — 2026-11-21
# EXPLORATORY ONLY (GOAL.md §18): no claims, no statuses.
# First-hand feasibility smoke of H013/H014/H015/H016 probe batteries on
# the 3-net subsample rand02, rand11, rand25 of the 28-net cohort.
# All arithmetic exact Fractions. Subsample only; single computations
# capped at ~30 s (ABORT -> "needs a registered design").
#
# Frozen machinery, imported unmodified:
#   exp-018 reps.py (canonical_line, net_eval, e2b/e4 via its namespace)
#   exp-017 tropics.py (masked_forms_direct, subset_cells, certified_box)
#   exp-028 run_fc1.py (random_net cohort loader, LCG nets)
# The dense 2^W pattern table and the tropical_box cross-check of
# reps.build are deliberately NOT run (light-work discipline); the cell
# and wall extraction below replicates reps.build's cell/adjacency loop
# verbatim up to (but excluding) the pattern table.

import importlib.util
import json
import os
import time
from fractions import Fraction
from functools import cmp_to_key
from itertools import combinations

T0 = time.time()
BUDGET_S = 620          # ~10 min total smoke budget
CAP_S = 30.0            # per-computation abort cap
F = Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"
E018 = os.path.join(ROOT, "experiments/exp-018-exact-rep-efficiency/reps.py")
E028 = os.path.join(ROOT, "experiments/exp-028-hinge-expansions/run_fc1.py")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


reps = _load("reps", E018)
fc1 = _load("fc1", E028)
tropics = reps.tropics
e2b, e4 = reps.e2b, reps.e4
net_eval = reps.net_eval


class CapExceeded(Exception):
    pass


def tick(label, t_start):
    dt = time.time() - t_start
    print("  [%6.2fs] %s" % (dt, label), flush=True)
    if dt > CAP_S:
        raise CapExceeded(label)
    return dt


def check_budget(stage):
    el = time.time() - T0
    print("== budget check after %s: %.1fs elapsed" % (stage, el), flush=True)
    if el > BUDGET_S:
        raise CapExceeded("TOTAL BUDGET " + stage)


# ---------------------------------------------------------------- geometry --

def poly_vertices(cons):
    """Exact vertex set of {x : a.x <= b} (bounded): pairwise line
    intersections satisfying all constraints (dim2d's enumeration)."""
    pts = set()
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= bb for a, bb in cons):
            pts.add((x, y))
    return pts


def order_ccw(pts):
    """CCW order around the centroid (convex polygon)."""
    pts = sorted(pts)
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)

    def cmp(a, b):
        da = (a[0] - cx, a[1] - cy)
        db = (b[0] - cx, b[1] - cy)
        ha = 0 if da[1] >= 0 else 1
        hb = 0 if db[1] >= 0 else 1
        if ha != hb:
            return -1 if ha < hb else 1
        cr = da[0] * db[1] - da[1] * db[0]
        return -1 if cr > 0 else (1 if cr < 0 else 0)

    poly = sorted(pts, key=cmp_to_key(cmp))
    area2 = sum(poly[i][0] * poly[(i + 1) % len(poly)][1]
                - poly[i][1] * poly[(i + 1) % len(poly)][0]
                for i in range(len(poly)))
    if area2 < 0:
        poly.reverse()
    return poly


def clip_halfplane(poly, a, b):
    """Sutherland-Hodgman clip of CCW polygon by a.x <= b (exact)."""
    if not poly:
        return poly
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        vp = a[0] * p[0] + a[1] * p[1] - b
        vq = a[0] * q[0] + a[1] * q[1] - b
        if vp <= 0:
            out.append(p)
            if vp < 0 and vq > 0:
                t = vp / (vp - vq)
                out.append((p[0] + t * (q[0] - p[0]),
                            p[1] + t * (q[1] - p[1])))
        elif vq < 0:
            t = vp / (vp - vq)
            out.append((p[0] + t * (q[0] - p[0]),
                        p[1] + t * (q[1] - p[1])))
    return out


def poly_monomial_integral(poly, p, q, cache):
    """Exact integral of x^p y^q over CCW convex polygon (Green:
    int g dA = oint M dy with dM/dx = g, M = x^{p+1} y^q / (p+1))."""
    key = (tuple(poly), p, q)
    if key in cache:
        return cache[key]
    tot = F(0)
    n = len(poly)
    for i in range(n):
        (xi, yi), (xj, yj) = poly[i], poly[(i + 1) % n]
        dx, dy = xj - xi, yj - yi
        if dy == 0:
            continue
        # 1/(p+1) * dy * int_0^1 (xi+t dx)^{p+1} (yi+t dy)^q dt
        s = F(0)
        for m in range(p + 2):
            cm = F_comb(p + 1, m)
            xm = xi ** (p + 1 - m) * dx ** m
            for nn in range(q + 1):
                s += (cm * F_comb(q, nn) * xm
                      * yi ** (q - nn) * dy ** nn
                      / (m + nn + 1))
        tot += s * dy / (p + 1)
    cache[key] = tot
    return tot


_COMB = {}


def F_comb(n, k):
    if (n, k) not in _COMB:
        from math import comb
        _COMB[(n, k)] = F(comb(n, k))
    return _COMB[(n, k)]


# ------------------------------------------------------------ net analysis --

def analyze(net):
    """replicates reps.build's cell + wall extraction (verbatim logic,
    no dense pattern table, no tropical_box cross-check)."""
    t_start = time.time()
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}

    cells = []
    per_parent = {}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        dist = reps.distinct_live_forms(forms, live)
        per_parent[s] = {"k": len(dist), "C": len(cL)}
        for c in cL:
            cells.append({"s": s, "cons": c["cons"], "term": c["term"],
                         "combo": c["combo"], "idx": len(cells)})

    # adjacency / walls (verbatim reps.build)
    from collections import defaultdict

    class _UF:
        def __init__(self, n):
            self.p = list(range(n))

        def find(self, a):
            while self.p[a] != a:
                self.p[a] = self.p[self.p[self.p[a]]]
                a = self.p[a]
            return a

        def union(self, a, b):
            ra, rb = self.find(a), self.find(b)
            if ra != rb:
                self.p[ra] = rb

    by_parent = defaultdict(list)
    for c in cells:
        by_parent[c["s"]].append(c)
    uf = _UF(len(cells))
    # NOTE: the wall line needs the distinct form; replicate exactly:
    walls = set()
    for s, cs in by_parent.items():
        forms = forms_all[s]
        dist = reps.distinct_live_forms(forms, live)
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        (r, bb) = dist[diff[0]]
                        walls.add(reps.canonical_line(r[0], r[1], bb))
    states = sorted(by_parent.keys())

    def hamming1(sa, sb):
        return sum(1 for x, y in zip(sa, sb) if x != y) == 1

    for ii in range(len(states)):
        for jj in range(ii + 1, len(states)):
            sa, sb = states[ii], states[jj]
            if not hamming1(sa, sb):
                continue
            ibit = [i for i in range(n1) if sa[i] != sb[i]][0]
            uline = reps.canonical_line(F(W1[ibit][0]), F(W1[ibit][1]),
                                        F(b1[ibit]))
            for ca in by_parent[sa]:
                for cb in by_parent[sb]:
                    if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                        if ca["term"] == cb["term"]:
                            uf.union(ca["idx"], cb["idx"])
                        else:
                            walls.add(uline)
    walls = sorted(walls)
    comp_of = [uf.find(i) for i in range(len(cells))]
    pieces = len(set(comp_of))
    dt = tick("analyze: cells=%d pieces=%d walls=%d M=%s"
              % (len(cells), pieces, len(walls), M), t_start)
    return {"cells": cells, "walls": walls, "M": M, "pieces": pieces,
            "n_cells": len(cells), "analyze_s": dt}


# ------------------------------------------------- H016 separability smoke --

def h016(net, an, name, out):
    t_start = time.time()
    M = an["M"]
    lo, hi = -M, M
    cells = an["cells"]

    def fev(x1, x2):
        return net_eval(net, (x1, x2))

    c0 = fev(F(0), F(0))
    # slice breakpoints (wall crossings with the axes-anchored slices)
    U, V = set(), set()
    for (a1, a2, c) in an["walls"]:
        if a1 != 0:
            x1s = -c / a1
            if lo <= x1s <= hi:
                U.add(x1s)
        if a2 != 0:
            x2s = -c / a2
            if lo <= x2s <= hi:
                V.add(x2s)
    Ub = sorted(U | {lo, hi})
    Vb = sorted(V | {lo, hi})
    # sanity: u affine between breakpoints (spot-check midpoints against
    # a two-point affine interpolation at 1/4,3/4 of each interval)
    def slice_is_affine(fixed_axis, bps):
        for i in range(len(bps) - 1):
            m0 = bps[i] + (bps[i + 1] - bps[i]) * F(1, 4)
            m1 = bps[i] + (bps[i + 1] - bps[i]) * F(1, 2)
            m2 = bps[i] + (bps[i + 1] - bps[i]) * F(3, 4)
            if fixed_axis == 0:
                v0, v1, v2 = fev(m0, F(0)), fev(m1, F(0)), fev(m2, F(0))
            else:
                v0, v1, v2 = fev(F(0), m0), fev(F(0), m1), fev(F(0), m2)
            if v0 + v2 != 2 * v1:
                return False
        return True

    aff_u = slice_is_affine(0, Ub)
    aff_v = slice_is_affine(1, Vb)

    # H(x) = f(x) - f(x1,0) - f(0,x2) + f(0,0); affine on
    # cell x strip x strip; zero at all subregion vertices <=> H == 0.
    def H(x1, x2):
        return fev(x1, x2) - fev(x1, F(0)) - fev(F(0), x2) + c0

    zero = True
    witness = None
    max_abs_H = F(0)
    n_regions = 0
    for c in cells:
        verts = order_ccw(poly_vertices(c["cons"]))
        if len(verts) < 3:
            continue
        cx0 = min(v[0] for v in verts)
        cx1 = max(v[0] for v in verts)
        cy0 = min(v[1] for v in verts)
        cy1 = max(v[1] for v in verts)
        for i in range(len(Ub) - 1):
            ua, ub = Ub[i], Ub[i + 1]
            if ub <= cx0 or ua >= cx1:
                continue
            for j in range(len(Vb) - 1):
                va, vb = Vb[j], Vb[j + 1]
                if vb <= cy0 or va >= cy1:
                    continue
                poly = verts
                poly = clip_halfplane(poly, (F(-1), F(0)), -ua)
                poly = clip_halfplane(poly, (F(1), F(0)), ub)
                poly = clip_halfplane(poly, (F(0), F(-1)), -va)
                poly = clip_halfplane(poly, (F(0), F(1)), vb)
                if len(poly) < 3:
                    continue
                n_regions += 1
                for p in poly:
                    h = H(p[0], p[1])
                    if h != 0:
                        zero = False
                        if witness is None:
                            witness = (p, h)
                        if abs(h) > max_abs_H:
                            max_abs_H = abs(h)
                if time.time() - t_start > CAP_S:
                    raise CapExceeded("H016 " + name)

    # rigorous L-inf lower bound on distance to the additive family:
    # for any separable s: ||f - s||_inf >= |mixed rectangle difference|/4
    Xs = sorted(set(Ub) | {ub + (Ub[i + 1] - ub) * F(1, 2)
                           for i, ub in enumerate(Ub[:-1])})
    Ys = sorted(set(Vb) | {vb + (Vb[j + 1] - vb) * F(1, 2)
                           for j, vb in enumerate(Vb[:-1])})
    x_pairs = [(Xs[i], Xs[j]) for i in range(len(Xs))
               for j in range(i + 1, min(i + 4, len(Xs)))]
    y_pairs = [(Ys[i], Ys[j]) for i in range(len(Ys))
               for j in range(i + 1, min(i + 4, len(Ys)))]
    LB = F(0)
    LB_rect = None
    for (xa, xb) in x_pairs:
        for (ya, yb) in y_pairs:
            d = (fev(xa, ya) + fev(xb, yb) - fev(xa, yb) - fev(xb, ya))
            if abs(d) / 4 > LB:
                LB = abs(d) / 4
                LB_rect = ((xa, ya), (xb, yb))
            if time.time() - t_start > CAP_S:
                raise CapExceeded("H016-LB " + name)

    dt = tick("H016 %s done" % name, t_start)
    out["H016"] = {
        "separable_certified": zero,
        "slice_u_affine_check": aff_u,
        "slice_v_affine_check": aff_v,
        "n_breakpoints_U": len(U), "n_breakpoints_V": len(V),
        "n_subregions_checked": n_regions,
        "witness": None if zero else
                   {"point": [str(witness[0][0]), str(witness[0][1])],
                    "H_value": str(witness[1])},
        "max_abs_H_at_subregion_vertices": str(max_abs_H),
        "LB_dist_additive_family_Linf": str(LB),
        "LB_witness_rect": None if LB_rect is None else
                           [[str(x) for x in LB_rect[0]],
                            [str(x) for x in LB_rect[1]]],
        "seconds": round(dt, 2),
    }


# ----------------------------------------------------- H013 battery smoke --

def is_ratsq(x):
    """Exact rational square test for x >= 0."""
    from math import isqrt
    if x < 0:
        return False
    return isqrt(x.numerator) ** 2 == x.numerator and \
        isqrt(x.denominator) ** 2 == x.denominator


def sqrt2x2(M22):
    """Exact test: does the 2x2 rational matrix M admit B in Q^2x2 with
    B^2 = M?  Canonical-form argument:
    - M == 0: yes (B = 0).  M scalar (lambda I, lambda != 0): always yes
      (B = [[0, lambda], [1, 0]] — derogatory case, square roots need not
      be polynomials in M).
    - otherwise M is non-derogatory => every square root commutes with M
      => B = xM + yI; with t = tr, d = det and Cayley-Hamilton:
      B^2 = (x^2 t + 2xy) M + (y^2 - x^2 d) I = M  <=>
      y = x s with s^2 = d (d must be a rational square, s != ... ),
      x^2 (t + 2s) = 1 or x^2 (t - 2s) = 1.
    Returns (bool, note)."""
    ((a, b), (c, d)) = M22
    t, dt = a + d, a * d - b * c
    if a == 0 and b == 0 and c == 0 and d == 0:
        return True, "zero matrix: B=0"
    if b == 0 and c == 0 and a == d:
        if a == 0:
            return True, "nilpotent-scalar 0"
        return True, ("scalar %s*I: derogatory, B=[[0,%s],[1,0]]"
                      % (a, a))
    # non-scalar => non-derogatory
    if not is_ratsq(dt) and dt != 0:
        return False, "det %s is not a rational square" % dt
    if dt == 0:
        # y = x*0 = 0; x^2 * t = 1
        if t == 0:
            return False, ("nilpotent non-scalar: no square root "
                           "(B^2 nilpotent => B nilpotent => B^2=0)")
        if is_ratsq(1 / t):
            return True, "det=0, x^2=1/t=%s is a rational square" % (1 / t)
        return False, "det=0, 1/trace=%s not a rational square" % (1 / t)
    from math import isqrt
    sn, sd = isqrt(dt.numerator), isqrt(dt.denominator)
    if sn * sn != dt.numerator or sd * sd != dt.denominator:
        return False, "det not a square (defensive)"
    for sg in (1, -1):
        s2 = F(sn, sd) * sg
        denom = t + 2 * s2
        if denom != 0 and is_ratsq(1 / denom):
            return True, ("non-derogatory: det=%s=(%s)^2, x^2=1/(t%+d s)"
                          % (dt, s2, 2 * sg))
    return False, ("non-derogatory: det square but 1/(t +- 2 sqrt(det)) "
                   "not rational squares (t=%s det=%s)" % (t, dt))


def h013(net, an, name, out):
    t_start = time.time()
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    W3, b3 = net.layers[2]
    o0, o1 = F(W3[0][0]), F(W3[0][1])
    # (a) wall-class census per M010 vocabulary
    walls = an["walls"]
    census = {"X": [], "Y": [], "D0": [], "D1": [], "OTHER": []}
    for w in walls:
        (a1, a2, c) = w
        if a1 == 0:
            census["X"].append(w)
        elif a2 == 0:
            census["Y"].append(w)
        else:
            r0 = (F(W2[0][0]), F(W2[0][1]))
            r1 = (F(W2[1][0]), F(W2[1][1]))
            if a1 * r0[1] - a2 * r0[0] == 0:
                census["D0"].append(w)
            elif a1 * r1[1] - a2 * r1[0] == 0:
                census["D1"].append(w)
            else:
                census["OTHER"].append(w)
    Wn = len(walls)
    # half-generation proxy: class-union subsets of size W/2
    classes = [c for c in ("X", "Y", "D0", "D1", "OTHER") if census[c]]
    half_subsets = []
    for r in range(1, len(classes)):
        for comb in combinations(classes, r):
            sz = sum(len(census[c]) for c in comb)
            if 2 * sz == Wn:
                half_subsets.append(comb)
    # (b) far-field affine slope
    A = (o0 * F(W2[0][0]) + o1 * F(W2[1][0]),
         o0 * F(W2[0][1]) + o1 * F(W2[1][1]))
    # nearest meaningful 2x2 object: the hidden map's far-field Jacobian W2
    M22 = ((F(W2[0][0]), F(W2[0][1])), (F(W2[1][0]), F(W2[1][1])))
    ok_W2, note_W2 = sqrt2x2(M22)
    # 2x2 object whose rows are (A, 0): the far-field slope "padded" —
    # recorded only to document the type obstruction; not a real test.
    dt = tick("H013 %s done" % name, t_start)
    out["H013"] = {
        "walls_total": Wn,
        "wall_census": {k: len(v) for k, v in census.items()},
        "walls_by_class": {k: [[str(x) for x in w] for w in v]
                           for k, v in census.items() if v},
        "W_parity": "odd" if Wn % 2 else "even",
        "half_size_class_union_subsets": [list(c) for c in half_subsets],
        "far_field_slope_A_1x2": [str(A[0]), str(A[1])],
        "W2_rational_sqrt2x2": ok_W2,
        "W2_sqrt_note": note_W2,
        "type_obstruction_note": ("f: R^2 -> R (scalar output, sizes "
                                  "[2,2,2,1]); g o g = f requires g: "
                                  "R^2 -> R^2, so the proposal's literal "
                                  "2x2 far-field-slope square-root test "
                                  "is ill-typed for this architecture — "
                                  "A is 1x2, not 2x2. Recorded as a "
                                  "definitional gap, not a pass/fail."),
        "seconds": round(dt, 2),
    }


# ----------------------------------------------------- H014 moments smoke --

def h014(net, an, name, out):
    t_start = time.time()
    cache = {}
    M = an["M"]
    alphas = [(i, j) for i in range(5) for j in range(5)
              if i + j <= 4]
    moms = {a: F(0) for a in alphas}
    for c in an["cells"]:
        verts = order_ccw(poly_vertices(c["cons"]))
        if len(verts) < 3:
            continue
        (t0, t1), tb = c["term"]
        for (p, q) in alphas:
            moms[(p, q)] += (t0 * poly_monomial_integral(verts, p + 1, q, cache)
                             + t1 * poly_monomial_integral(verts, p, q + 1, cache)
                             + tb * poly_monomial_integral(verts, p, q, cache))
        if time.time() - t_start > CAP_S:
            raise CapExceeded("H014 " + name)
    # sanity: total area moment (p,q)=(0,0) with f=1 would be box area;
    # cross-check the zeroth moment against sum of cell areas.
    area = sum(poly_monomial_integral(order_ccw(poly_vertices(c["cons"])),
                                       0, 0, cache)
               for c in an["cells"]
               if len(order_ccw(poly_vertices(c["cons"]))) >= 3)
    dt = tick("H014 %s done (area check %s vs (2M)^2=%s)"
             % (name, area, (2 * M) ** 2), t_start)
    out["H014"] = {
        "bidegree": 4,
        "n_moments": len(alphas),
        "moments": {"x%d_y%d" % a: str(moms[a]) for a in alphas},
        "area_check": {"sum_cell_areas": str(area),
                       "box_area": str((2 * M) ** 2),
                       "match": area == (2 * M) ** 2},
        "seconds": round(dt, 2),
        "_moms": moms,
    }
    return moms


def h014_pairs(all_moms, out):
    t_start = time.time()
    names = sorted(all_moms)
    pairs = {}
    for (n1, n2) in combinations(names, 2):
        m1, m2 = all_moms[n1], all_moms[n2]
        diffs = [a for a in sorted(m1, key=lambda a: (a[0] + a[1], a))
                 if m1[a] != m2[a]]
        pairs["%s|%s" % (n1, n2)] = {
            "separates": len(diffs) > 0,
            "n_differing_moments": len(diffs),
            "first_differing_alpha": None if not diffs
                                     else list(diffs[0]),
            "differing_alphas": [list(a) for a in diffs],
        }
    out["H014_pairs"] = {"pairs": pairs,
                         "seconds": round(time.time() - t_start, 2)}


# ------------------------------------------------------ H015 order keys --

def h015(net, an, name, out):
    t_start = time.time()
    M = an["M"]
    lo, hi = -M, M
    xs = [lo + (hi - lo) * F(k, 8) for k in range(9)]
    vals = []
    for x1 in xs:
        for x2 in xs:
            vals.append(net_eval(net, (x1, x2)))
    n = len(vals)
    # strict rank per anchor (canonical row-major order)
    ranks = [sum(1 for w in vals if w < v) for v in vals]
    # tie structure: sorted distinct values with multiplicity
    from collections import Counter
    cnt = Counter(vals)
    ties = [[str(v), c] for v, c in sorted(cnt.items())]
    enc = ("R:" + ",".join(str(r) for r in ranks)
           + "|T:" + ",".join("%s*%d" % (v, c) for v, c in ties))
    nbytes = len(enc.encode("utf-8"))
    key = (tuple(ranks), tuple(c for _, c in ties))
    dt = tick("H015 %s done" % name, t_start)
    out["H015"] = {
        "grid": "9x9, x_k = -M + k*(2M)/8, M=%s" % M,
        "n_anchors": n,
        "n_distinct_values": len(cnt),
        "max_tie_multiplicity": max(c for _, c in cnt.items()),
        "order_key": {"ranks_head": ranks[:12],
                      "tie_groups": len(cnt)},
        "canonical_encoding_bytes": nbytes,
        "encoding_head": enc[:80],
        "seconds": round(dt, 2),
        "_key": key,
    }
    return key


# ------------------------------------------------------------------ main --

def main():
    print("== W2 probe-smoke: rand02 rand11 rand25 ==", flush=True)
    report = {}
    all_moms = {}
    all_keys = {}
    for k in (2, 11, 25):
        name = "rand%02d" % k
        print("\n== %s ==" % name, flush=True)
        net, pars = fc1.random_net(k)
        out = {"params": pars}
        t_net = time.time()
        an = analyze(net)
        out["analyze"] = {kk: an[kk] for kk in
                          ("M", "pieces", "n_cells", "analyze_s")}
        out["analyze"]["M"] = str(an["M"])
        out["analyze"]["walls"] = [[str(x) for x in w] for w in an["walls"]]
        check_budget(name + " analyze")
        # sanity: cell terms vs net_eval at a cell interior point
        sane = 0
        for c in an["cells"][:3]:
            verts = order_ccw(poly_vertices(c["cons"]))
            if len(verts) < 3:
                continue
            cx = sum(v[0] for v in verts) / len(verts)
            cy = sum(v[1] for v in verts) / len(verts)
            (t0, t1), tb = c["term"]
            want = net_eval(net, (cx, cy))
            got = t0 * cx + t1 * cy + tb
            sane += (want == got)
        out["cell_term_sanity"] = "%d/3 cells agree with net_eval at centroid" % sane

        h016(net, an, name, out)
        check_budget(name + " H016")
        h013(net, an, name, out)
        check_budget(name + " H013")
        all_moms[name] = h014(net, an, name, out)
        out["H014"].pop("_moms", None)
        check_budget(name + " H014")
        all_keys[name] = h015(net, an, name, out)
        out["H015"].pop("_key", None)
        check_budget(name + " H015")
        report[name] = out

    h014_pairs(all_moms, report)
    keys_differ = {}
    for (n1, n2) in combinations(sorted(all_keys), 2):
        keys_differ["%s|%s" % (n1, n2)] = all_keys[n1] != all_keys[n2]
    report["H015_order_keys_differ"] = keys_differ
    report["total_seconds"] = round(time.time() - T0, 2)

    with open(os.path.join(HERE, "w2_smoke_output.json"), "w") as fh:
        json.dump(report, fh, indent=1)
    print("\nwrote w2_smoke_output.json; total %.1fs"
          % (time.time() - T0), flush=True)


if __name__ == "__main__":
    # ---------------- self-tests (exactness of the two custom engines) ---
    # polygon integral: unit square
    sq = order_ccw({(F(0), F(0)), (F(1), F(0)), (F(1), F(1)),
                    (F(0), F(1))})
    cache = {}
    assert poly_monomial_integral(sq, 0, 0, cache) == 1
    assert poly_monomial_integral(sq, 1, 0, cache) == F(1, 2)
    assert poly_monomial_integral(sq, 2, 1, cache) == F(1, 6)
    # triangle (0,0),(1,0),(0,1): int xy = 1/24, int x = 1/6
    tr = order_ccw({(F(0), F(0)), (F(1), F(0)), (F(0), F(1))})
    assert poly_monomial_integral(tr, 1, 1, cache) == F(1, 24)
    assert poly_monomial_integral(tr, 1, 0, cache) == F(1, 6)
    # sqrt2x2 known cases
    ok, _ = sqrt2x2(((F(2), F(0)), (F(0), F(2))))
    assert ok, "scalar 2I must have a rational sqrt"
    ok, _ = sqrt2x2(((F(2), F(1)), (F(0), F(2))))
    assert not ok, "Jordan block eig 2 has no rational sqrt"
    ok, _ = sqrt2x2(((F(1), F(0)), (F(0), F(4))))
    assert ok, "diag(1,4) has sqrt diag(1,2)"
    ok, _ = sqrt2x2(((F(0), F(1)), (F(0), F(0))))
    assert not ok, "nilpotent nonzero has no sqrt"
    ok, _ = sqrt2x2(((F(3), F(0)), (F(0), F(3))))
    assert ok, "scalar 3I: B=[[0,3],[1,0]]"
    # verify the constructed B really squares (spot-check one)
    B = ((F(0), F(3)), (F(1), F(0)))
    got = (B[0][0] * B[0][0] + B[0][1] * B[1][0],
           B[0][0] * B[0][1] + B[0][1] * B[1][1])
    assert got == (F(3), F(0))
    # H016 procedure self-test on a KNOWN SEPARABLE net:
    # f = relu(x1) + relu(x2): W1=I, W2=I, b=0, outw=(1,1)
    rp = reps.rp
    netsep = rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ])
    ansep = analyze(netsep)
    outsep = {}
    h016(netsep, ansep, "selftest-separable", outsep)
    print("self-test separable net -> certified:",
          outsep["H016"]["separable_certified"], flush=True)
    assert outsep["H016"]["separable_certified"], \
        "H016 engine must certify the known-separable net"
    # known NON-separable: f = relu(x1 + x2) - relu(x1 - x2) style mix
    netns = rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)], [F(1), F(-1)]], [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ])
    anns = analyze(netns)
    outns = {}
    h016(netns, anns, "selftest-nonsep", outns)
    print("self-test non-separable net -> certified:",
          outns["H016"]["separable_certified"],
          "LB:", outns["H016"]["LB_dist_additive_family_Linf"], flush=True)
    assert not outns["H016"]["separable_certified"], \
        "H016 engine must reject the known non-separable net"
    assert F(outns["H016"]["LB_dist_additive_family_Linf"]) > 0
    print("self-tests OK (%.1fs)" % (time.time() - T0), flush=True)
    main()
