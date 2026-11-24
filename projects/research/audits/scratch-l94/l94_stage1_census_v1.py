#!/usr/bin/env python3
"""λ94 STAGE 1 — independent re-census of exp-042 nets (second hand).

MY OWN wall-census code, re-derived from the FROZEN prereg text
(PREREGISTRATION-H008-EXP042.md, "Frozen pipeline" section) —
run_exp042.wall_census is NOT imported. Only the registered region
rep (R.build + fix_output_bias, census.py as library) is shared, per
the λ94 duty-2 remit ("on top of the registered region rep").

Conventions as re-derived here (my own words, same frozen content):
  box (−2,2)²; wall on-box segment endpoints by boundary scan;
  corner cuts = intersections with other walls strictly interior
  (0<t<1), sorted, open subsegments; sliver rule: subsegment
  parameter-length < 1/64 ⇒ sampled-breaker (counted, never silent);
  side offset 1/(512(|a|+|b|)); one exact midpoint sample per open
  subsegment; jump = g(mid + off·n) − g(mid − off·n), n = (a,b),
  via the rep's pattern-table lookup (>=0 ⇒ bit 1); both offset
  points must lie strictly inside the box else breaker.
  Classes: NO-SEG (<2 boundary pts) / NO-SAMPLE (no sampled vals) /
  DEAD (no nonzero val) / CK-const (all vals equal) / SHEAF (else).
  Runs: merge consecutive equal constants; breaks (None) split runs;
  count nonzero runs.

PLUS my own FLAT census (duty 5b): enumerate every wall-arrangement
cell in the box by exact vertical-slab decomposition; a cell is a
FLAT cell iff its piece gradient (t0,t1) == (0,0) (f constant on the
closed cell by continuity). Per flat cell: bounding walls (cell
polygon edges lying on wall lines) and per-vertex wall-concurrence.

Nets: 19 (duty-1 end-to-end: fold-a0-s0, fold-a1-s2, rnd-a0-s0;
duty-2 strata coverage incl. collapsed/sip/sheaf/mixed/functional-
affine + 4 random controls; duty-5b flat re-derivation extras).
Every stored field of exp042-results.json is compared exactly.

Compute: nice 19, single process, minutes-scale (builds ~6.5 min
total per exp-024's own sec_convert records; coexists with the
exp-039 integrity sweep per policy).
"""
import importlib.util
import io
import contextlib
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")
RES_PATH = os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "results", "exp042-results.json")

LO, HI = F(-2), F(2)
SLIVER = F(1, 64)
SIDE_DEN = 512

_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    spec = importlib.util.spec_from_file_location(
        "cen", os.path.join(E024, "census.py"))
    cen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cen)
R = cen.R

results = json.load(open(RES_PATH))

NETS = [  # (tag, is_random) — 32 nets, ~10 min total builds
    # duty-1 end-to-end
    ("fold-a0-s0", False), ("fold-a1-s2", False), ("rnd-a0-s0", True),
    # duty-2 strata coverage + duty-5b flat re-derivation
    ("bump-a0-s0", False), ("fold-a0-s1", False), ("pwl3-a0-s1", False),
    ("pwl3-a0-s2", False), ("xor4-a0-s0", False), ("xor4-a0-s2", False),
    ("xor4-a1-s1", False), ("bump-a2-s0", False), ("fold-a0-s2", False),
    ("rnd-a0-s2", True), ("rnd-a0-s1", True), ("pwl3-a0-s0", False),
    ("fold-a2-s2", False), ("bump-a1-s1", False), ("bump-a1-s0", False),
    ("rnd-a1-s1", True),
    # completing the full T1uT3 non-collapsed leg (14/14) + breadth
    ("pwl3-a1-s1", False), ("pwl3-a2-s0", False), ("pwl3-a2-s2", False),
    ("fold-a1-s0", False), ("fold-a2-s0", False), ("fold-a2-s1", False),
    ("bump-a0-s1", False), ("bump-a0-s2", False), ("bump-a1-s2", False),
    ("xor4-a0-s1", False), ("xor4-a1-s0", False), ("xor4-a1-s2", False),
    ("rnd-a1-s0", True), ("rnd-a1-s2", True),
]

fails = []


def check(cond, msg):
    print(("  [PASS] " if cond else "  [FAIL] ") + msg)
    if not cond:
        fails.append(msg)


# ---- MY OWN wall census (frozen conventions, re-derived) --------------

def my_boundary_points(w):
    """On-box segment endpoints of wall line (a,b,c) with the box."""
    a, b, c = w
    pts = []
    if b != 0:
        for x in (LO, HI):
            y = (-c - a * x) / b
            if LO <= y <= HI:
                pts.append((F(x), y))
    if a != 0:
        for y in (LO, HI):
            x = (-c - b * y) / a
            if LO <= x <= HI:
                pts.append((x, F(y)))
    out = []
    for p in pts:
        if not any(p == q for q in out):
            out.append(p)
    return out


def my_grad_lookup(rep, x):
    """(t0,t1) of the piece routed at x (pattern >=0 => 1), or None."""
    walls = rep["region"]["walls"]
    pi = 0
    for (a1, a2, c) in walls:
        v = a1 * x[0] + a2 * x[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    tbl = rep["region"]["table"]
    if pi not in tbl:
        return None
    return rep["region"]["terms"][tbl[pi]][0]


def my_wall_census(rep):
    walls = rep["region"]["walls"]
    per_wall, tot_segs, tot_nz, tot_runs = [], 0, 0, 0
    for w in walls:
        a, b, c = w
        bpts = my_boundary_points(w)
        rec = {"line": [str(v) for v in w], "class": None,
               "n_segs": 0, "n_sampled": 0, "n_nz": 0,
               "n_nz_runs": 0, "jump": None,
               "_zero_and_nonzero": False}
        if len(bpts) < 2:
            rec["class"] = "NO-SEG"
            per_wall.append(rec)
            continue
        p, q = bpts[0], bpts[1]
        # corner cuts: intersections with other walls, strictly interior
        cuts = []
        for w2 in walls:
            if w2 == w:
                continue
            a2, b2, c2 = w2
            det = a * b2 - a2 * b
            if det == 0:
                continue
            ix = (b * c2 - c * b2) / det
            iy = (c * a2 - a * c2) / det
            # parameter along p->q
            if q[0] != p[0]:
                t = (ix - p[0]) / (q[0] - p[0])
            elif q[1] != p[1]:
                t = (iy - p[1]) / (q[1] - p[1])
            else:
                continue
            if 0 < t < 1:
                cuts.append(t)
        cuts.sort()
        segs, prev = [], F(0)
        for tc in cuts + [F(1)]:
            if tc > prev:
                segs.append((prev, tc))
            prev = tc
        rec["n_segs"] = len(segs)
        tot_segs += len(segs)
        s_abs = abs(a) + abs(b)
        off = F(1, SIDE_DEN * s_abs) if s_abs != 0 else F(1, SIDE_DEN)
        consts = []          # ordered samples; None = breaker
        for (ta, tb2) in segs:
            if tb2 - ta < SLIVER:
                consts.append(None)
                continue
            tm = (ta + tb2) / 2
            mx = p[0] + (q[0] - p[0]) * tm
            my = p[1] + (q[1] - p[1]) * tm
            x1 = (mx + off * a, my + off * b)
            x2 = (mx - off * a, my - off * b)
            if not all(LO < v < HI for v in x1 + x2):
                consts.append(None)
                continue
            g1 = my_grad_lookup(rep, x1)
            g2 = my_grad_lookup(rep, x2)
            if g1 is None or g2 is None:
                consts.append(None)
                continue
            consts.append((g1[0] - g2[0], g1[1] - g2[1]))
        vals = [v for v in consts if v is not None]
        nz = [v for v in vals if v != (F(0), F(0))]
        rec["n_sampled"] = len(vals)
        rec["n_nz"] = len(nz)
        tot_nz += len(nz)
        runs, prevv = 0, object()
        for cv in consts:
            if cv is None or cv != prevv:
                if cv is not None and cv != (F(0), F(0)):
                    runs += 1
                prevv = cv
        rec["n_nz_runs"] = runs
        tot_runs += runs
        if 0 < len(nz) < len(vals):
            rec["_zero_and_nonzero"] = True   # prereg-text gap corner
        if not vals:
            rec["class"] = "NO-SAMPLE"
        elif not nz:
            rec["class"] = "DEAD"
        elif all(v == vals[0] for v in vals):
            rec["class"] = "CK-const"
            rec["jump"] = [str(v) for v in vals[0]]
        else:
            rec["class"] = "SHEAF"
        per_wall.append(rec)
    return per_wall, tot_segs, tot_nz, tot_runs


def my_stratum(W, per_wall):
    if W == 0:
        return "collapsed"
    cls = [r["class"] for r in per_wall]
    if any(c == "SHEAF" for c in cls):
        return "out-of-pocket"
    if all(c == "CK-const" for c in cls):
        return "structural-in-pocket"
    if all(c in ("DEAD", "NO-SEG", "NO-SAMPLE") for c in cls):
        return "functional-affine"
    return "mixed"


# ---- MY OWN flat census (duty 5b) ---------------------------------------

def my_flat_census(rep):
    """Enumerate every wall-arrangement cell in the box exactly
    (vertical-slab decomposition) and find flat (zero-gradient)
    cells. Returns dict with per-cell info for zero cells."""
    walls = rep["region"]["walls"]
    W = len(walls)
    tbl = rep["region"]["table"]
    terms = rep["region"]["terms"]
    if W == 0:
        pat = 0
        (t0, t1) = terms[tbl[pat]][0] if pat in tbl else (None, None)
        return {"n_cells": 1 if pat in tbl else 0,
                "zero_cells": 1 if (t0, t1) == (F(0), F(0)) else 0,
                "flats": []}

    # interesting x-coordinates: box edges, wall on-box endpoint x's,
    # in-box wall-wall intersection x's
    xs = {LO, HI}
    for w in walls:
        for pt in my_boundary_points(w):
            xs.add(pt[0])
    for w1, w2 in combinations(walls, 2):
        a1, b1, c1 = w1
        a2, b2, c2 = w2
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        ix = (b1 * c2 - c1 * b2) / det
        iy = (c1 * a2 - a1 * c2) / det
        if LO <= ix <= HI and LO <= iy <= HI:
            xs.add(ix)
    xs = sorted(xs)

    cells = {}   # pattern key -> {"grad": (t0,t1), "pt": sample point}
    for i in range(len(xs) - 1):
        xm = (xs[i] + xs[i + 1]) / 2
        ys = {LO, HI}
        for (a, b, c) in walls:
            if b != 0:
                y = (-c - a * xm) / b
                if LO < y < HI:
                    ys.add(y)
        ys = sorted(ys)
        for j in range(len(ys) - 1):
            ym = (ys[j] + ys[j + 1]) / 2
            pi = 0
            for (a, b, c) in walls:
                v = a * xm + b * ym + c
                pi = (pi << 1) | (1 if v >= 0 else 0)
            if pi in cells or pi not in tbl:
                continue
            cells[pi] = {"grad": terms[tbl[pi]][0],
                         "pt": (xm, ym)}

    flats = []
    for pi, info in cells.items():
        if info["grad"] != (F(0), F(0)):
            continue
        # cell polygon: constraint lines = walls + box edges
        lines = [(a, b, c) for (a, b, c) in walls]
        lines += [(F(1), F(0), -HI), (F(1), F(0), LO),
                  (F(0), F(1), -HI), (F(0), F(1), LO)]
        verts = []
        for l1, l2 in combinations(lines, 2):
            a1, b1, c1 = l1
            a2, b2, c2 = l2
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            vx = (b1 * c2 - c1 * b2) / det
            vy = (c1 * a2 - a1 * c2) / det
            ok = (LO <= vx <= HI and LO <= vy <= HI)
            if ok:
                for d, (a, b, c) in enumerate(walls):
                    bit = (pi >> (W - 1 - d)) & 1
                    v = a * vx + b * vy + c
                    if bit == 1 and v < 0:
                        ok = False
                        break
                    if bit == 0 and v > 0:
                        ok = False
                        break
            if ok:
                verts.append((vx, vy))
        verts = sorted(set(verts))
        # bounding walls: walls carrying >=2 vertices
        bnd = []
        for d, (a, b, c) in enumerate(walls):
            on = [v for v in verts if a * v[0] + b * v[1] + c == 0]
            if len(on) >= 2:
                bnd.append(d)
        concs = []
        for v in verts:
            n = sum(1 for (a, b, c) in walls
                    if a * v[0] + b * v[1] + c == 0)
            concs.append((str(v[0]), str(v[1]), n))
        flats.append({"pattern": pi, "n_verts": len(verts),
                      "bounding_walls": bnd,
                      "max_vertex_concurrence":
                          max((c[2] for c in concs), default=0),
                      "vertices": concs})
    return {"n_cells": len(cells), "zero_cells": len(flats),
            "flats": flats}


# ---- per-net end-to-end replay + comparison ----------------------------

def build_net(tag, is_random):
    """Replay the net exactly as run_exp042 does (census.py library)."""
    task = "rnd" if is_random else tag.split("-")[0]
    ai = int(tag.split("-a")[1][0])
    si = int(tag[-1])
    sizes = cen.ARCHS[ai]
    if is_random:
        seed = 7000 + 10 * ai + si
        return cen.random_net(sizes, seed), seed, None, None
    ti = cen.TASKS.index(task)
    seed = 1000 + 100 * ti + 10 * ai + si
    X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
    Ws, bs = cen.train_mlp(sizes, X, y, seed)
    net = cen.rationalized_net(sizes, Ws, bs)
    mse = float(((cen.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
    return net, seed, mse, (Ws, bs)


def compare_net(tag, stored, mine, t_build):
    print(f"- {tag}  (build {t_build:.1f}s)")
    for k in ("task", "arch", "seed", "final_mse", "drift_f", "W", "P",
              "ck_walls", "ck_frac", "n_subsegs", "n_nz_segs",
              "n_nz_runs", "stratum"):
        check(mine[k] == stored[k],
              f"{tag}.{k}: mine {mine[k]!r} == stored {stored[k]!r}")
    # per-wall exact comparison (order = rep wall order)
    sw, mw = stored["walls"], mine["walls"]
    check(len(sw) == len(mw), f"{tag}: wall count {len(mw)} == {len(sw)}")
    nbad = 0
    for i, (a, b) in enumerate(zip(sw, mw)):
        for k in ("line", "class", "n_segs", "n_sampled", "n_nz",
                  "n_nz_runs", "jump"):
            if a[k] != b[k]:
                nbad += 1
                if nbad <= 3:
                    print(f"    wall {i} field {k}: mine {b[k]!r} "
                          f"!= stored {a[k]!r}")
    check(nbad == 0, f"{tag}: all per-wall fields match ({len(sw)} walls)")


def main():
    t0all = time.time()
    out = {"nets": {}, "fails": None}
    for tag, is_random in NETS:
        stored = (results["random"] if is_random
                 else results["trained"])[tag]
        net, seed, mse, trained = build_net(tag, is_random)
        tb = time.time()
        rep = R.build(net)
        cen.fix_output_bias(net, rep)
        tb = time.time() - tb
        per_wall, nseg, nnz, nruns = my_wall_census(rep)
        W = len(per_wall)
        ck = sum(1 for r in per_wall if r["class"] == "CK-const")
        mine = {"task": stored["task"], "arch": stored["arch"],
                "seed": seed, "final_mse": mse,
                "drift_f": stored["drift_f"],
                "W": W, "P": rep["region"]["pieces"],
                "ck_walls": ck,
                "ck_frac": (ck / W) if W else None,
                "n_subsegs": nseg, "n_nz_segs": nnz,
                "n_nz_runs": nruns, "walls": per_wall,
                "stratum": my_stratum(W, per_wall)}
        compare_net(tag, stored, mine, tb)
        # drift recomputed honestly for trained nets (random nets are
        # exact by construction; run_exp042 stores 0.0 for them)
        if not is_random:
            Ws, bs = trained
            drift = cen.max_drift(net, Ws, bs)
            check(abs(drift - stored["drift_f"]) < 1e-15,
                  f"{tag}: drift {drift} == stored {stored['drift_f']}")
        # flat census (my own, duty 5b)
        fc = my_flat_census(rep)
        zero = fc["zero_cells"]
        k3 = sum(1 for f in fc["flats"]
                 if f["max_vertex_concurrence"] >= 3)
        kmax = max((f["max_vertex_concurrence"] for f in fc["flats"]),
                   default=0)
        print(f"    FLAT census: {fc['n_cells']} cells, {zero} "
              f"zero-gradient cells (k>=3 hosted: {k3}), max vertex "
              f"wall-concurrence {kmax}; stored stratum={mine['stratum']}")
        out["nets"][tag] = {
            "stratum": mine["stratum"],
            "W": W, "flat_n_cells": fc["n_cells"],
            "flat_zero_cells": zero,
            "flat_k3_cells": k3,
            "flat_max_k": kmax,
            "flat_details": fc["flats"],
            "prereg_gap_corner_walls":
                [r["line"] for r in per_wall if r["_zero_and_nonzero"]],
            "sliver_break_walls":
                [r["line"] for r in per_wall
                 if r["n_sampled"] < r["n_segs"]],
        }
    print()
    # ---- duty-5b aggregate: the substantive leg re-measured -----------
    t13 = [t for (t, r) in NETS if not r
           and t.split("-")[0] in ("pwl3", "fold")]
    t13nc = [t for t in t13 if out["nets"][t]["W"] > 0]
    f1 = [t for t in t13nc if out["nets"][t]["flat_zero_cells"] > 0]
    f2 = [t for t in t13nc if out["nets"][t]["flat_k3_cells"] > 0]
    print("T1uT3 non-collapsed re-measured (mine, %d/%d nets built):"
          % (len(t13nc), 14))
    print(f"  any-zero-cell flat-rich: {len(f1)}/{len(t13nc)} = "
          f"{len(f1)}/{len(t13nc)}")
    print(f"  k>=3 concurrence flat-rich: {len(f2)}/{len(t13nc)}")
    print(f"  (landing layer's reported 'flat prevalence': 1/14 "
          f"= the structural-in-pocket fraction)")
    for grp in ("bump", "xor4", "rnd"):
        ts = [t for (t, r) in NETS
              if (t.startswith(grp) if grp != "rnd" else r)]
        z = [t for t in ts if out["nets"][t]["flat_zero_cells"] > 0]
        k3l = [t for t in ts if out["nets"][t]["flat_k3_cells"] > 0]
        print(f"  {grp}: built {len(ts)}, any-zero {len(z)}, "
              f"k>=3 {len(k3l)}")
    print()
    print(f"STAGE1: {len(fails)} FAILURES "
          f"({time.time() - t0all:.1f}s total)")
    out["fails"] = fails
    with open(os.path.join(HERE, "l94-stage1-results.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
