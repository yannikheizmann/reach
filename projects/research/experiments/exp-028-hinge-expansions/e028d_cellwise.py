#!/usr/bin/env python3
"""E-028-d layer (pre-registered BEFORE this run): COMPLETE cell-wise
verification of every verified expansion — closing the grid-sampling
gap that E-028-c exposed (rand01/04/25: exact on 1089 grid points,
false at 4225).

Method (a proof, not a test): for a net whose expansion uses ONLY
single hinges of wall-matched forms (asserted), both f and the
expansion are affine on every cell of the wall arrangement; two
affine functions agreeing at 3 non-collinear points of a cell agree
on the cell; every box point lies in some closed pattern cell
(exp-018's two-closed-halfplane convention); hence per-cell witness
checks = a COMPLETE proof of equality on the box.

Witnesses: all pairwise intersections of {wall lines + box edges}
inside the closed box, plus box corners, plus their pairwise
midpoints (all rational); filtered by the cell's pattern
constraints; a greedy 3-subset is checked for non-collinearity
(exact determinant).

Universe: the 408 family + six + rand13 + rand28 (the E-028-c
survivors).  Any failure halts the freeze.
"""

import importlib.util
import json
import os
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(HERE, "run_fc1.py"))
reps = fc1.reps

BOX = F(4)


def line_isect(l1, l2):
    """l = (a1,a2,c): solve a1x+a2y+c=0 twice; None if parallel."""
    (a1, b1, c1), (a2, b2, c2) = l1, l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    x = (b1 * c2 - b2 * c1) / det
    y = (a2 * c1 - a1 * c2) / det
    return (x, y)


def in_box(p):
    return abs(p[0]) <= BOX and abs(p[1]) <= BOX


def sat(p, walls, bits):
    """exp-018 convention on CLOSED cells (a point with a·p+c=0
    belongs to both adjacent closed cells — valid witness for both):
    bit d = 1 iff a·p + c >= 0 (so bit 0 allows = 0 too)."""
    for d, (a1, a2, c) in enumerate(walls):
        v = a1 * p[0] + a2 * p[1] + c
        if bits[d] == 1 and v < 0:
            return False
        if bits[d] == 0 and v > 0:
            return False
    return True


def witnesses(walls, bits):
    """Rational witness points in the closed pattern cell."""
    lines = list(walls) + [(F(1), F(0), BOX), (F(1), F(0), -BOX),
                            (F(0), F(1), BOX), (F(0), F(1), -BOX)]
    corners = [(F(x), F(y)) for x in (BOX, -BOX) for y in (BOX, -BOX)]
    pts = set(corners)
    for l1, l2 in combinations(lines, 2):
        p = line_isect(l1, l2)
        if p is not None and in_box(p):
            pts.add(p)
    pts = [p for p in pts if sat(p, walls, bits)]
    mids = []
    for p, q in combinations(pts, 2):
        mids.append(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2))
    allp = pts + [m for m in mids if sat(m, walls, bits)]
    # greedy 3 non-collinear
    for trio in combinations(range(min(len(allp), 40)), 3):
        (p, q, r) = (allp[trio[0]], allp[trio[1]], allp[trio[2]])
        det = ((q[0] - p[0]) * (r[1] - p[1])
               - (q[1] - p[1]) * (r[0] - p[0]))
        if det != 0:
            return [p, q, r]
    return None


def cellwise_verify(net, name):
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    W = len(walls)
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    kept = [d for d in forms_all if d["cl"] in set(walls)]
    atoms = fc1.build_atoms(kept)
    pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ys = [reps.net_eval(net, p) for p in pts]
    M = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    x, piv = fc1.rref_solve(M, ys)
    assert x is not None, (name, "solve")
    sup = [i for i in range(len(x)) if x[i] != 0]
    # asserted precondition: single hinges of wall-matched forms only
    for i in sup:
        assert atoms[i]["kind"] in ("s", "c", "x1", "x2"), \
            (name, "non-single/non-affine atom", atoms[i]["kind"])
        if atoms[i]["kind"] == "s":
            assert reps.canonical_line(*atoms[i]["form"]) in set(walls), \
                (name, "atom line not a wall")

    def g(p):
        return sum(c * fc1.atom_value(a, p) for c, a in zip(x, atoms)
                   if c != 0)

    n_cells = 0
    for pi in range(2 ** W):
        bits = tuple(1 if (pi >> (W - 1 - d)) & 1 else 0
                     for d in range(W))
        w3 = witnesses(walls, bits)
        if w3 is None:
            continue          # empty/degenerate pattern cell
        n_cells += 1
        for p in w3:
            assert g(p) == reps.net_eval(net, p), \
                (name, "CELL-WISE FAILURE", bits, p)
    assert n_cells == len(rep["region"]["table"]), \
        (name, "cell count", n_cells, len(rep["region"]["table"]))
    return {"name": name, "walls": W, "cells": n_cells,
            "support": len(sup)}


def main():
    results = []
    fam = [(w, d, nu) for w in fc1.e13.WS for d in fc1.e13.DS
           for nu in fc1.e13.NUS]
    for (w, d, nu) in fam:
        results.append(cellwise_verify(fc1.e13.net_wnu(w, d, nu),
                                       "fam_w%s_d%s_nu%s" % (w, d, nu)))
    print("family: %d/%d cell-wise PROVEN" % (len(results), len(results)))
    six = 0
    for nm in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        cellwise_verify(fc1.e16.NETS[nm], nm)
        six += 1
    print("six: %d/6 cell-wise PROVEN" % six)
    for k in (13, 28):
        net, _ = fc1.random_net(k)
        results.append(cellwise_verify(net, "rand%02d" % k))
    print("rand13, rand28: cell-wise PROVEN (walls/cells/support: "
          "%s)" % [(r["walls"], r["cells"], r["support"])
                   for r in results[-2:]])
    print("ALL VERIFIED EXPANSIONS ARE NOW COMPLETELY PROVEN "
          "(cell-wise, no sampling).")


if __name__ == "__main__":
    main()
