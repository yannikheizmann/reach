#!/usr/bin/env python3
"""(ii) INDEPENDENT re-implementation of the E-028-d cell-wise witness
method on stored cases (one family net, D4, rand13, rand28), exact
Fractions, no reuse of e028d_cellwise.py logic:
  - own Gauss elimination (leftmost pivots, free vars 0);
  - own cell enumeration: clip the closed box [-4,4]^2 by the closed
    halfplanes of every wall sign pattern (Sutherland-Hodgman, exact);
  - verify f == expansion at every polygon vertex, the centroid, and
    a barycentric mix (more than the 3 witnesses e028d uses);
  - compare my full-dim cell count with |region table|;
  - coverage check: every point of a step-1 grid lies in some verified
    closed cell (completeness of the closed-cell convention);
  - record the certified box M per net (needs >= 4 for the witnesses
    to live inside the certified region).
"""
import importlib.util, os
from fractions import Fraction as F

HERE = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

fc1 = _load("run_fc1", os.path.join(HERE, "run_fc1.py"))
reps = fc1.reps
BOX = F(4)


def my_solve(M, y):
    """Own exact Gauss-Jordan, leftmost pivots, free vars 0.
    Returns x or None if inconsistent."""
    nr, nc = len(M), len(M[0])
    A = [list(M[i]) + [y[i]] for i in range(nr)]
    piv = []
    r = 0
    for c in range(nc):
        pr = next((i for i in range(r, nr) if A[i][c] != 0), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        pv = A[r][c]
        A[r] = [v / pv for v in A[r]]
        for i in range(nr):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
        if r == nr:
            break
    for i in range(r, nr):
        if A[i][nc] != 0:
            return None
    x = [F(0)] * nc
    for ri, c in enumerate(piv):
        x[c] = A[ri][nc]
    return x


def clip(poly, a1, a2, c, bit):
    """Sutherland-Hodgman clip of polygon (list of points) by the
    CLOSED halfplane: bit=1 -> a.p+c >= 0 ; bit=0 -> a.p+c <= 0."""
    def inside(p):
        v = a1 * p[0] + a2 * p[1] + c
        return v >= 0 if bit == 1 else v <= 0
    out = []
    n = len(poly)
    for i in range(n):
        A, B = poly[i], poly[(i + 1) % n]
        ia, ib = inside(A), inside(B)
        if ia:
            out.append(A)
        if ia != ib:
            # intersection of edge AB with the line
            dv = (a1 * (B[0] - A[0]) + a2 * (B[1] - A[1]))
            va = a1 * A[0] + a2 * A[1] + c
            t = -va / dv          # exact
            out.append((A[0] + t * (B[0] - A[0]),
                         A[1] + t * (B[1] - A[1])))
    # drop consecutive duplicates
    res = []
    for p in out:
        if not res or p != res[-1]:
            res.append(p)
    if res and res[0] == res[-1] and len(res) > 1:
        res.pop()
    return res


def area2(poly):
    s = F(0)
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        s += a[0] * b[1] - a[1] * b[0]
    return s


def verify(name, net):
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    W = len(walls)
    table_len = len(rep["region"]["table"])
    M = rep["M"]
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    kept = [d for d in forms_all if d["cl"] in set(walls)]
    atoms = fc1.build_atoms(kept)
    pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ys = [reps.net_eval(net, p) for p in pts]
    Am = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    x = my_solve(Am, ys)
    assert x is not None, (name, "grid solve inconsistent")
    sup = [i for i in range(len(x)) if x[i] != 0]
    for i in sup:
        assert atoms[i]["kind"] in ("s", "c", "x1", "x2"), (name, atoms[i])
        if atoms[i]["kind"] == "s":
            assert reps.canonical_line(*atoms[i]["form"]) in set(walls)

    def g(p):
        return sum(c * fc1.atom_value(a, p)
                   for c, a in zip(x, atoms) if c != 0)

    n_full = 0
    n_degen = 0
    verified_patterns = []
    for pi in range(2 ** W):
        bits = tuple(1 if (pi >> (W - 1 - d)) & 1 else 0 for d in range(W))
        poly = [(F(-BOX), F(-BOX)), (F(BOX), F(-BOX)),
                (F(BOX), F(BOX)), (F(-BOX), F(BOX))]
        for d, (a1, a2, c) in enumerate(walls):
            poly = clip(poly, a1, a2, c, bits[d])
            if not poly:
                break
        if len(poly) < 3:
            if poly:
                n_degen += 1
            continue
        if area2(poly) == 0:
            n_degen += 1
            continue
        n_full += 1
        verified_patterns.append(pi)
        # witnesses: every vertex + centroid + barycentric mix
        wit = list(poly)
        cen = (sum(p[0] for p in poly) / len(poly),
               sum(p[1] for p in poly) / len(poly))
        wit.append(cen)
        if len(poly) >= 3:
            wit.append(((poly[0][0] + 2 * poly[1][0] + 3 * poly[2][0]) / 6,
                        (poly[0][1] + 2 * poly[1][1] + 3 * poly[2][1]) / 6))
        for p in wit:
            gv = g(p)
            fv = reps.net_eval(net, p)
            assert gv == fv, (name, "CELL-WISE FAILURE", bits, p, gv, fv)
    # coverage: step-1 grid points all lie in some verified closed cell
    def sat(p, pi):
        bits = tuple(1 if (pi >> (W - 1 - d)) & 1 else 0 for d in range(W))
        for d, (a1, a2, c) in enumerate(walls):
            v = a1 * p[0] + a2 * p[1] + c
            if bits[d] == 1 and v < 0:
                return False
            if bits[d] == 0 and v > 0:
                return False
        return True
    vset = set(verified_patterns)
    uncovered = []
    n = 8
    for i in range(n + 1):
        for j in range(n + 1):
            p = (F(-4) + i, F(-4) + j)
            if not any(sat(p, pi) for pi in vset):
                uncovered.append(p)
    print("%s: walls=%d | my full-dim cells=%d (degenerate skipped=%d)"
          " | table=%d | support=%d | M(cert box)=%s | %s"
          % (name, W, n_full, n_degen, table_len, len(sup), M,
             "PASS" if (n_full == table_len and not uncovered) else "CHECK"))
    if uncovered:
        print("   uncovered grid points:", uncovered[:5])
    kinds = {}
    for i in sup:
        kinds[atoms[i]["kind"]] = kinds.get(atoms[i]["kind"], 0) + 1
    print("   support kinds:", kinds)
    return {"name": name, "walls": W, "cells": n_full, "table": table_len,
            "support": len(sup), "M": M}


print("### (ii) independent cell-wise verification")
res = []
fam = [(w, d, nu) for w in fc1.e13.WS for d in fc1.e13.DS for nu in fc1.e13.NUS]
for (w, d, nu) in (fam[0], fam[100], fam[407]):
    res.append(verify("fam_w%s_d%s_nu%s" % (w, d, nu),
                       fc1.e13.net_wnu(w, d, nu)))
for nm in ("D1", "D4", "D5"):
    res.append(verify(nm, fc1.e16.NETS[nm]))
for k in (13, 28):
    net, _ = fc1.random_net(k)
    res.append(verify("rand%02d" % k, net))
print("ALL CASES ABOVE: assertions passed (no CELL-WISE FAILURE raised).")
