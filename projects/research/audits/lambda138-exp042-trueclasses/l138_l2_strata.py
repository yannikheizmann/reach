#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""l138_l2_strata.py — λ138 L2: stratum re-derivation from TRUE classes.

Applies the registered implementation's stratum rule VERBATIM
(run_exp042.py net_stratum: any SHEAF -> out-of-pocket; all CK-const
-> structural-in-pocket; all in {DEAD, NO-SEG, NO-SAMPLE} ->
functional-affine (W>0, nothing fires on-box); else mixed; W=0 ->
collapsed) to the TRUE wall classes (F0-passed battery).

OFFBOX walls have no +-4 census-box segment — their on-box
contribution is inert.  Primary reading (A, on-box — the faithful
mirror of 'nothing fires on-box'): OFFBOX counts as inert, i.e. in
the not-live bucket.  Reading B (strict battery labels): OFFBOX is
live.  Both are reported wherever they differ.

Also: the pocket-flat analysis, EXACT.  A FLAT CELL = a
wall-arrangement cell (vertical-slab decomposition on the box,
deduped by sign pattern — λ94 stage-1's convention) whose affine
piece has ZERO GRADIENT, decided by exact evaluation of f (never
the rep pattern table): delta = min over walls of |v|/(2(|a|+|b|))
(strictly inside the cell's inscribed ball), g_i = (f(m+delta
e_i)-f(m))/delta exactly.

Cross-check: z1 (flat-cell counts) on +-2 and +-4 against λ94
stage-1's z1_box2/z1_box4 (pattern-table route) — a mismatch would
taint λ94's z1 too (recorded honestly if so).

Writes l138-strata.json; read-only outside this lane directory.
"""
import json
import os
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L94_PATH = os.path.join(ROOT, "audits", "scratch-l94",
                        "l94-stage1-results.json")
OUT_PATH = os.path.join(HERE, "l138-strata.json")

TRUE = json.load(open(os.path.join(HERE, "l138-trueclasses.json")))
L94 = json.load(open(L94_PATH))["nets"]

NOT_LIVE_REC = ("DEAD", "NO-SEG", "NO-SAMPLE")


def net_stratum(classes, offbox_inert=True):
    """run_exp042.py net_stratum, verbatim, applied to TRUE classes.
    OFFBOX -> inert (reading A) or live (reading B)."""
    cls = list(classes)
    if not cls:
        return "collapsed"          # W=0 handled by caller anyway
    eff = [c if (c != "OFFBOX" or not offbox_inert) else "NO-SEG"
           for c in cls]
    if any(c == "SHEAF" for c in eff):
        return "out-of-pocket"
    if all(c == "CK-const" for c in eff):
        return "structural-in-pocket"
    if all(c in ("DEAD", "NO-SEG", "NO-SAMPLE") for c in eff):
        return "functional-affine"
    return "mixed"


# ---------- exact flat-cell analysis -------------------------------------

def boundary_xs(walls, lo, hi):
    xs = {lo, hi}
    for (a, b, c) in walls:
        if b != 0:
            for x in (lo, hi):
                y = (-c - a * x) / b
                if lo < y < hi:
                    xs.add(x)
        if a != 0:
            for y in (lo, hi):
                x = (-c - b * y) / a
                if lo < x < hi:
                    xs.add(x)
    for w1, w2 in combinations(walls, 2):
        a1, b1, c1 = w1
        a2, b2, c2 = w2
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        ix = (b1 * c2 - c1 * b2) / det
        iy = (c1 * a2 - a1 * c2) / det
        if lo <= ix <= hi and lo <= iy <= hi:
            xs.add(ix)
    return sorted(xs)


def grad_exact(f, m, walls):
    """Exact gradient of f's affine piece at the cell-interior point m
    (never the pattern table).  delta strictly below the inscribed
    ball: |v|/(2(|a|+|b|)) <= |v|/(2*sqrt(a^2+b^2)) < dist/2."""
    delta = None
    for (a, b, c) in walls:
        v = a * m[0] + b * m[1] + c
        if v == 0:
            return None              # on a wall: not a cell point
        cand = abs(v) / (2 * (abs(a) + abs(b)))
        if delta is None or cand < delta:
            delta = cand
    if delta is None:
        delta = F(1)                  # no walls: whole box one cell
    g1 = (f((m[0] + delta, m[1])) - f(m)) / delta
    g2 = (f((m[0], m[1] + delta)) - f(m)) / delta
    return (g1, g2)


def flat_cells(f, walls, lo, hi):
    """Vertical-slab cells, deduped by sign pattern (λ94 convention);
    returns (n_cells, flat_patterns, per-pattern gradients)."""
    if not walls:
        g = grad_exact(f, ((lo + hi) / 2, (lo + hi) / 2), [])
        return (1, [0] if g == (F(0), F(0)) else [],
                {0: [str(g[0]), str(g[1])]})
    xs = boundary_xs(walls, lo, hi)
    cells = {}
    for i in range(len(xs) - 1):
        xm = (xs[i] + xs[i + 1]) / 2
        ys = {lo, hi}
        for (a, b, c) in walls:
            if b != 0:
                y = (-c - a * xm) / b
                if lo < y < hi:
                    ys.add(y)
        ys = sorted(ys)
        for j in range(len(ys) - 1):
            ym = (ys[j] + ys[j + 1]) / 2
            pi = 0
            for (a, b, c) in walls:
                v = a * xm + b * ym + c
                pi = (pi << 1) | (1 if v >= 0 else 0)
            if pi in cells:
                continue
            g = grad_exact(f, (xm, ym), walls)
            cells[pi] = g
    flats = [pi for pi, g in cells.items() if g == (F(0), F(0))]
    grads = {str(pi): [str(g[0]), str(g[1])]
             for pi, g in cells.items() if g is not None}
    return (len(cells), flats, grads)


def main():
    import importlib.util
    import contextlib
    import io
    E024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")
    _buf = io.StringIO()
    with contextlib.redirect_stdout(_buf):
        spec = importlib.util.spec_from_file_location(
            "cen", os.path.join(E024, "census.py"))
        cen = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cen)
    R = cen.R
    RES = json.load(open(os.path.join(
        ROOT, "experiments", "exp-042-h008-pocket-tilt", "results",
        "exp042-results.json")))
    BAT = json.load(open(os.path.join(HERE, "l138-battery-results.json")))

    out = {"lane": "lambda138-exp042-trueclasses",
           "layer": "L2 stratum re-derivation",
           "nets": {}, "z1_crosscheck": {}}
    z1_mismatch = []
    order = [(t, False) for t in RES["trained"]] + \
             [(t, True) for t in RES["random"]]
    for tag, is_random in order:
        b = BAT["nets"][tag]
        tclasses = b["true_classes"]
        W = b["W"]
        if W == 0:
            sA = sB = "collapsed"
        else:
            sA = net_stratum(tclasses, offbox_inert=True)
            sB = net_stratum(tclasses, offbox_inert=False)
        stored = (RES["random"] if is_random else RES["trained"])[tag]
        rec_s = stored["stratum"]

        # exact flat cells on the +-2 (exp-024 prereg) and +-4 boxes
        net, _, _ = None, None, None
        walls = [tuple(F(v) for v in w["line"])
                 for w in stored["walls"]]
        if is_random:
            ai = int(tag.split("-a")[1][0])
            si = int(tag[-1])
            net = cen.random_net(cen.ARCHS[ai], 7000 + 10 * ai + si)
        else:
            task = tag.split("-")[0]
            ti = cen.TASKS.index(task)
            ai = int(tag.split("-a")[1][0])
            si = int(tag[-1])
            X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
            Ws, bs = cen.train_mlp(cen.ARCHS[ai], X, y,
                                   1000 + 100 * ti + 10 * ai + si)
            net = cen.rationalized_net(cen.ARCHS[ai], Ws, bs)
        f = lambda x: R.net_eval(net, (x[0], x[1]))
        n2, flats2, grads2 = flat_cells(f, walls, F(-2), F(2))
        n4, flats4, grads4 = flat_cells(f, walls, F(-4), F(4))

        z1_2, z1_4 = len(flats2), len(flats4)
        zc = {}
        if tag in L94:
            lz2, lz4 = L94[tag]["z1_box2"], L94[tag]["z1_box4"]
            zc = {"mine_z1_box2": z1_2, "l94_z1_box2": lz2,
                  "mine_z1_box4": z1_4, "l94_z1_box4": lz4,
                  "match": (z1_2 == lz2 and z1_4 == lz4)}
            if not zc["match"]:
                z1_mismatch.append(tag)
        out["nets"][tag] = {
            "is_random": is_random, "task": stored["task"], "W": W,
            "rec_stratum": rec_s,
            "true_stratum_A_onbox": sA,
            "true_stratum_B_strict": sB,
            "stratum_changed": (sA != rec_s),
            "sip_A": sA == "structural-in-pocket",
            "sip_recorded": rec_s == "structural-in-pocket",
            "cells_box2": n2, "flat_cells_box2": z1_2,
            "flat_patterns_box2": flats2,
            "cells_box4": n4, "flat_cells_box4": z1_4,
            "flat_patterns_box4": flats4,
            "grads_box2": grads2,
        }
        print(f"{tag:12s} W={W:2d} rec={rec_s:20s} trueA={sA:20s} "
              f"{'CHANGED' if sA != rec_s else '':8s} "
              f"z1_2={z1_2} z1_4={z1_4} "
              f"l94match={zc.get('match', '-')}")
    out["z1_crosscheck"] = {
        "mismatched_nets": z1_mismatch,
        "checked": len([t for t in L94]),
    }
    with open(OUT_PATH, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(f"\nz1 cross-check mismatches vs λ94: {z1_mismatch or 'NONE'}")
    print("wrote", OUT_PATH)


if __name__ == "__main__":
    main()
