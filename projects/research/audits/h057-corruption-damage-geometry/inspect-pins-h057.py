#!/usr/bin/env python3
"""Ground-truth inspection for the two AMENDMENT-2 sweep pins."""

import sys
sys.argv = ["inspect"]

import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


PR = _load("h057p1", os.path.join(HERE, "h057p1_probe.py"))
universe, _ = PR.load_universe()


def hand_truth(tag, w, k, sgn):
    net = universe[tag]
    layers = net.layers
    cells, terms, polys = PR.net_data(layers)
    print("== %s wall %s k=%d s=%d" % (tag, str(w), k, sgn))
    delta = sgn * PR.LADDER[k]
    M = set()
    occs = []
    for ci, c in enumerate(cells):
        for fi, f in enumerate(c["forms"]):
            if PR.canon_wall(f[0], f[1], f[2]) == w:
                lam = (f[0] / w[0]) if w[0] != 0 else (f[1] / w[1])
                assert f[2] == lam * w[2], "scale inconsistency"
                occs.append((ci, fi, lam, f))
                M.add(ci)
    for (ci, fi, lam, f) in occs:
        print("  copy in cell %d form %d: %s lam=%s"
              % (ci, fi, str(f), str(lam)))
    print("  M (changed cells) = %s ; cells=%d areas=%s"
          % (sorted(M), len(cells),
             [str(PR.area2(p)) for p in polys]))
    # coherent corruption: rebuild each changed cell's forms
    new_forms = {}
    for (ci, fi, lam, f) in occs:
        new_forms.setdefault(ci, list(cells[ci]["forms"]))
        new_forms[ci][fi] = (f[0], f[1], f[2] + lam * delta, f[3])
    new_polys = {}
    for m in sorted(M):
        p = PR.poly_of(new_forms[m])
        new_polys[m] = p if p is not None else []
        print("  cell %d new poly area2 = %s"
              % (m, str(PR.area2(new_polys[m]))))
    # hole by definition: union of orig territories of M minus
    # the union of ALL new polys (unchanged polys cannot reach R0)
    pieces_by_m = {m: [polys[m]] for m in sorted(M)}
    for m in sorted(M):
        for m2 in sorted(M):
            if not new_polys[m2]:
                continue
            pieces_by_m[m] = PR.subtract_all(
                pieces_by_m[m], new_forms[m2],
                PR.bbox_of(new_polys[m2]))
    hole = sum(PR.area2(p) for m in sorted(M)
               for p in pieces_by_m[m])
    print("  HAND hole = %s" % str(hole))
    # value: for each surviving new poly of a changed cell,
    # spill pieces vs orig territories
    val = PR.F(0)
    for m in sorted(M):
        if not new_polys[m]:
            continue
        oldcopies = [f for (ci, fi, lam, f) in occs if ci == m]
        pieces, _rem = PR.minus_forms(new_polys[m], oldcopies)
        for piece in pieces:
            for o in range(len(cells)):
                if o == m or not piece:
                    continue
                if not PR.bbox_overlap(PR.bbox_of(piece),
                                      PR.bbox_of(polys[o])):
                    continue
                part = PR.clip_all(piece, cells[o]["forms"])
                if part:
                    if terms[m] != terms[o]:
                        val += PR.area2(part)
    print("  HAND value-damage (spill into disagreeing neighbors, "
          "assuming consistency) = %s" % str(val))


hand_truth("nu-1|-7|-1", (1, 0, -7), 4, 1)
hand_truth("pencil2", (1, 0, -1), 4, 1)
