#!/usr/bin/env python3
"""λ86 INDEPENDENT second-hand engine for exp-050.

Genuinely different route from run_exp050.py's integrator:
  - polygon vertices: my OWN brute-force constraint-intersection
    enumeration (the clipped-to-W polygons come from the FULL
    constraint list = cell constraints + box constraints — NO
    Sutherland-Hodgman clipping anywhere);
  - monomial integrals: my OWN triangle-FAN decomposition + affine
    pullback to the reference triangle {(0,0),(1,0),(0,1)} with a
    multinomial expansion and the exact Beta-type integral
    int_0^1 int_0^{1-u} u^p v^q dv du = p!q!/(p+q+2)!  — NO Green's
    theorem anywhere;
  - cells/terms: from the FROZEN machinery (tropics/reps, imported
    unmodified), cross-checked per cell by exact net_eval spot
    evaluation at the cell's vertex centroid (verifies the affine
    term format ((t0,t1),tb) => f = tb + t0*x1 + t1*x2 first-hand).

All arithmetic in Fractions.  run_exp050.py is NOT imported.
"""
import importlib.util
import os
import sys
from fractions import Fraction as F
from math import factorial

ROOT = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", ".."))
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps
rp = fc1.rp
tropics = reps.tropics
e2b = reps.e2b
e4 = reps.e4
net_eval = reps.net_eval


# ---------- my own vertex enumeration (no clipping anywhere) -------

def enum_vertices(cons):
    """Distinct feasible intersections of pairs of the constraint
    boundary lines of cons = [((a1,a2), b), ...] (a.x <= b)."""
    from itertools import combinations
    pts = []
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for (a, b) in cons):
            pts.append((x, y))
    out = []
    for p in pts:
        if p not in out:
            out.append(p)
    return out


def signed_area(pts):
    n = len(pts)
    s = F(0)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return s / 2


def order_ccw(pts):
    """My own angular sort around the exact vertex centroid (no
    functools comparator reuse: plain key on (half, cross) via
    insertion sort to stay totally independent in spirit)."""
    n = len(pts)
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n

    def key(p):
        dy, dx = p[1] - cy, p[0] - cx
        half = 0 if (dy > 0 or (dy == 0 and dx > 0)) else 1
        # proxy for angle within the half: slope dy/dx when dx!=0;
        # use (dy, dx) lexicographic-ish exact key: dy/dx works only
        # for dx>0; instead sort by exact slope in the half-plane.
        if dx == 0:
            slope = None            # vertical: angle smallest in half 0
        else:
            slope = dy / dx
        return (half, slope is None, slope if slope is not None else 0)

    # insertion sort by explicit pairwise angular comparison (exact):
    def aless(p, q):                # is angle(p) < angle(q) CCW from +x ray?
        hp = 0 if (p[1] - cy > 0 or (p[1] - cy == 0 and p[0] - cx > 0)) else 1
        hq = 0 if (q[1] - cy > 0 or (q[1] - cy == 0 and q[0] - cx > 0)) else 1
        if hp != hq:
            return hp < hq
        cr = ((p[0] - cx) * (q[1] - cy) - (p[1] - cy) * (q[0] - cx))
        return cr > 0              # q is CCW-after p
    r = list(pts)
    for i in range(1, len(r)):
        j = i
        while j > 0 and aless(r[j], r[j - 1]):
            r[j], r[j - 1] = r[j - 1], r[j]
            j -= 1
    if signed_area(r) < 0:
        r.reverse()
    assert signed_area(r) > 0, "non-positive ring after my ordering"
    return r


def full_dim(pts):
    return len(pts) >= 3 and signed_area(pts) > 0


# ---------- my own monomial integral (triangle fan + pullback) -----

_BETA = {}


def _beta(p, q):
    """int_0^1 int_0^{1-u} u^p v^q dv du = p! q! / (p+q+2)!."""
    if (p, q) not in _BETA:
        _BETA[(p, q)] = F(factorial(p) * factorial(q),
                          factorial(p + q + 2))
    return _BETA[(p, q)]


def tri_monomial(P0, P1, P2, a, b):
    """int_T x1^a x2^b dA over the triangle P0,P1,P2 (exact)."""
    d1 = (P1[0] - P0[0], P1[1] - P0[1])
    d2 = (P2[0] - P0[0], P2[1] - P0[1])
    det = d1[0] * d2[1] - d1[1] * d2[0]
    assert det > 0, "fan triangle not CCW (det=%s)" % det
    total = F(0)
    # (P0x + u d1x + v d2x)^a via multinomial over i(P0),j(d1),k(d2)
    for i in range(a + 1):
        for j in range(a - i + 1):
            k = a - i - j
            cx = (factorial(a) // (factorial(i) * factorial(j)
                                   * factorial(k))
                   * P0[0] ** i * d1[0] ** j * d2[0] ** k)
            if cx == 0:
                continue
            for ii in range(b + 1):
                for jj in range(b - ii + 1):
                    kk = b - ii - jj
                    cy = (factorial(b) // (factorial(ii) * factorial(jj)
                                           * factorial(kk))
                          * P0[1] ** ii * d1[1] ** jj * d2[1] ** kk)
                    if cy == 0:
                        continue
                    total += cx * cy * _beta(j + jj, k + kk)
    return det * total


def poly_monomial(pts, a, b):
    """int_P x1^a x2^b dA over the convex polygon pts (CCW):
    fan from vertex 0."""
    s = F(0)
    for i in range(1, len(pts) - 1):
        s += tri_monomial(pts[0], pts[i], pts[i + 1], a, b)
    return s


def cell_moment(pts, term, a, b):
    (t0, t1), tb = term
    return (tb * poly_monomial(pts, a, b)
            + t0 * poly_monomial(pts, a + 1, b)
            + t1 * poly_monomial(pts, a, b + 1))


# ---------- cells/terms from the FROZEN machinery ------------------

def net_cells(net):
    """Same frozen calls the census uses (the machinery IS the ground
    truth per prereg §2.1); independence lives in the integration."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    for s in sorted(forms_all.keys()):
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms_all[s], live, wF, cons1)
        cells.extend((c["cons"], c["term"]) for c in cL)
    return cells, M


def box_cons(L):
    return [((F(1), F(0)), L), ((F(-1), F(0)), L),
            ((F(0), F(1)), L), ((F(0), F(-1)), L)]


def analyze(k, name, alphas):
    net, _ = fc1.random_net(k)
    rep = reps.build(net)
    cells, M = net_cells(net)
    assert len(cells) == rep["n_cells"], (name, "cell count mismatch")
    assert M == rep["M"]
    assert M >= 4
    polys_B = []
    for cons, term in cells:
        v = enum_vertices(cons)
        assert len(v) >= 3, (name, "degenerate B cell from machinery")
        ring = order_ccw(v)
        assert signed_area(ring) > 0
        # independent integrand check: exact net_eval at the vertex
        # centroid (interior for a full-dim convex polygon)
        cx = sum(p[0] for p in ring) / len(ring)
        cy = sum(p[1] for p in ring) / len(ring)
        (t0, t1), tb = term
        want = tb + t0 * cx + t1 * cy
        got = net_eval(net, (cx, cy))
        assert got == want, (name, "term/centroid mismatch",
                             (cx, cy), want, got)
        polys_B.append((ring, term))
    # W-domain polygons: FULL constraint list, my own enumeration
    polys_W = []
    for cons, term in cells:
        v = enum_vertices(cons + box_cons(F(4)))
        if len(v) >= 3:
            ring = order_ccw(v)
            if signed_area(ring) > 0:
                polys_W.append((ring, term))
    area_B = sum(poly_monomial(p, 0, 0) for p, _ in polys_B)
    area_W = sum(poly_monomial(p, 0, 0) for p, _ in polys_W)
    assert area_B == (2 * M) ** 2, (name, "B coverage", area_B)
    assert area_W == 64, (name, "W coverage", area_W)
    moms_B = {(a, b): sum(cell_moment(p, t, a, b) for p, t in polys_B)
              for (a, b) in alphas}
    moms_W = {(a, b): sum(cell_moment(p, t, a, b) for p, t in polys_W)
              for (a, b) in alphas}
    return {"name": name, "M": M, "moms_B": moms_B, "moms_W": moms_W,
            "n_cells": len(polys_B), "n_cells_W": len(polys_W),
            "bytes_region": reps.bytes_region(
                rep["region"]["terms"], list(rep["region"]["walls"])),
            "rep_bytes": rep["region"]["bytes"]}


if __name__ == "__main__":
    import json
    # the 4 transcript-named nets + 2 of my choosing (rand07 has the
    # fewest W-clipped cells per the census log = 6, rand17 clipW=7)
    SAMPLE = [(2, "rand02"), (1, "rand01"), (4, "rand04"),
              (25, "rand25"), (7, "rand07"), (17, "rand17")]
    ALPHAS_ALL = sorted(((a, b) for a in range(9) for b in range(9 - a)),
                        key=lambda t: (t[0] + t[1], -t[0]))
    assert len(ALPHAS_ALL) == 45
    reg = json.load(open(os.path.join(
        ROOT, "experiments", "exp-050-h014-moment-fingerprint",
        "results-e050.json")))
    out = {}
    for k, name in SAMPLE:
        r = analyze(k, name, ALPHAS_ALL)
        rec = reg["cohort"][name]
        # compare ALL 45 B-moments and ALL 45 W-moments
        badB = [(ab, str(r["moms_B"][ab]), rec["moments_B"]["%d,%d" % ab])
                for ab in ALPHAS_ALL
                if r["moms_B"][ab] != F(rec["moments_B"]["%d,%d" % ab])]
        badW = [(ab, str(r["moms_W"][ab]), rec["moments_W"]["%d,%d" % ab])
                for ab in ALPHAS_ALL
                if r["moms_W"][ab] != F(rec["moments_W"]["%d,%d" % ab])]
        print("[%s] M=%s cells=%d cellsW=%d bytes_region=%s "
              "(frozen col %s)  B-moment mismatches: %d / 45; "
              "W mismatches: %d / 45"
              % (name, r["M"], r["n_cells"], r["n_cells_W"],
                 r["bytes_region"], r["rep_bytes"], len(badB), len(badW)))
        for x in badB + badW:
            print("   MISMATCH", x)
        out[name] = {"moms_B": {"%d,%d" % ab: str(v)
                                for ab, v in r["moms_B"].items()},
                     "moms_W": {"%d,%d" % ab: str(v)
                                for ab, v in r["moms_W"].items()},
                     "bytes_region": r["bytes_region"],
                     "n_cells": r["n_cells"], "n_cells_W": r["n_cells_W"],
                     "M": str(r["M"])}
    # pairwise-distinctness of zeroth B moments among the 6
    z = [out[n]["moms_B"]["0,0"] for _, n in SAMPLE]
    print("zeroth B moments (6-net sample):", z)
    print("pairwise distinct:", len(set(z)) == len(z))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "l86-indep-results.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("WROTE l86-indep-results.json")
