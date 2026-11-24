#!/usr/bin/env python3
"""λ94 STAGE 1 (v2) — independent re-census of exp-042 nets (second hand).

MY OWN wall-census code, re-derived from the FROZEN prereg text —
run_exp042.wall_census is NOT imported; only the registered region rep
(R.build + fix_output_bias, census.py as library) is shared.

Wall-census conventions (frozen, re-derived here; box parameterized):
  wall on-box segment endpoints by boundary scan; corner cuts =
  intersections with other walls strictly interior (0<t<1), sorted,
  open subsegments; sliver rule: subsegment length < 1/64 ⇒ breaker
  (counted, never silent); side offset 1/(512(|a|+|b|)); one exact
  midpoint sample per open subsegment; jump = g(mid+off·n) −
  g(mid−off·n), n=(a,b), via the rep's pattern table (>=0 ⇒ bit 1);
  both offset points strictly inside the box else breaker.
  Classes: NO-SEG / NO-SAMPLE / DEAD / CK-const / SHEAF; runs: merge
  consecutive equal constants, breaks split, count nonzero runs.

FLAT measures per net (duty 5b), all exact, all my own code:
  Z1[box]: any zero-gradient arrangement cell (f constant on its
           closed cell — the H019 §29-rider "concurrence-point flat"
           reading at the cell level);
  Z3[box]: zero cell hosted at a >=3-wall concurrence vertex;
  G[box]:  λ105's OPERATIVE criterion verbatim (flats_of(func)):
           an in-box point where >=3 FUNCTIONAL on-box wall lines
           concur (functional ⟺ some sampled nonzero jump on that
           box; on-box ⟺ nonempty clipped segment) — the criterion
           the 28/28 baseline and the 0.4819/0.5053/0.5887 (frozen)
           and 0.44235/0.47493/0.56747 (extended) comparators were
           measured with. Boxes: (−2,2)² (exp-042's) and (−4,4)²
           (λ105's census box).

Every stored field of exp042-results.json is compared exactly
(wall records on the (−2,2)² box).

Compute: nice 19, single process, ~10 min builds (exp-024's own
sec_convert records) + census overhead; coexists with the exp-039
integrity sweep per policy.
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

NETS = [  # (tag, is_random) — 32 nets
    ("fold-a0-s0", False), ("fold-a1-s2", False), ("rnd-a0-s0", True),
    ("bump-a0-s0", False), ("fold-a0-s1", False), ("pwl3-a0-s1", False),
    ("pwl3-a0-s2", False), ("xor4-a0-s0", False), ("xor4-a0-s2", False),
    ("xor4-a1-s1", False), ("bump-a2-s0", False), ("fold-a0-s2", False),
    ("rnd-a0-s2", True), ("rnd-a0-s1", True), ("pwl3-a0-s0", False),
    ("fold-a2-s2", False), ("bump-a1-s1", False), ("bump-a1-s0", False),
    ("rnd-a1-s1", True),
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


# ---- MY OWN wall census (frozen conventions, parameterized box) -------

def my_boundary_points(w, lo, hi):
    a, b, c = w
    pts = []
    if b != 0:
        for x in (lo, hi):
            y = (-c - a * x) / b
            if lo <= y <= hi:
                pts.append((F(x), y))
    if a != 0:
        for y in (lo, hi):
            x = (-c - b * y) / a
            if lo <= x <= hi:
                pts.append((x, F(y)))
    out = []
    for p in pts:
        if not any(p == q for q in out):
            out.append(p)
    return out


def my_grad_lookup(rep, x):
    walls = rep["region"]["walls"]
    pi = 0
    for (a1, a2, c) in walls:
        v = a1 * x[0] + a2 * x[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    tbl = rep["region"]["table"]
    if pi not in tbl:
        return None
    return rep["region"]["terms"][tbl[pi]][0]


def my_wall_census(rep, lo, hi):
    walls = rep["region"]["walls"]
    per_wall, tot_segs, tot_nz, tot_runs = [], 0, 0, 0
    for w in walls:
        a, b, c = w
        bpts = my_boundary_points(w, lo, hi)
        rec = {"line": [str(v) for v in w], "class": None,
               "n_segs": 0, "n_sampled": 0, "n_nz": 0,
               "n_nz_runs": 0, "jump": None,
               "_zero_and_nonzero": False}
        if len(bpts) < 2:
            rec["class"] = "NO-SEG"
            per_wall.append(rec)
            continue
        p, q = bpts[0], bpts[1]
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
        consts = []
        for (ta, tb2) in segs:
            if tb2 - ta < SLIVER:
                consts.append(None)
                continue
            tm = (ta + tb2) / 2
            mx = p[0] + (q[0] - p[0]) * tm
            my = p[1] + (q[1] - p[1]) * tm
            x1 = (mx + off * a, my + off * b)
            x2 = (mx - off * a, my - off * b)
            if not all(lo < v < hi for v in x1 + x2):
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
            rec["_zero_and_nonzero"] = True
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


# ---- MY OWN flat measures ----------------------------------------------

def zero_cells(rep, lo, hi):
    """Every wall-arrangement cell in the box via exact vertical-slab
    decomposition; return the zero-gradient (flat) cells."""
    walls = rep["region"]["walls"]
    W = len(walls)
    tbl = rep["region"]["table"]
    terms = rep["region"]["terms"]
    if W == 0:
        g = terms[tbl[0]][0] if 0 in tbl else (None, None)
        return 1 if g == (F(0), F(0)) else 0, []
    xs = {lo, hi}
    for w in walls:
        for pt in my_boundary_points(w, lo, hi):
            xs.add(pt[0])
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
    xs = sorted(xs)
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
            if pi not in cells and pi in tbl:
                cells[pi] = terms[tbl[pi]][0]
    flats = []
    for pi, grad in cells.items():
        if grad == (F(0), F(0)):
            flats.append(pi)
    return len(flats), flats


def zero_cell_geometry(rep, lo, hi, pi):
    """Bounding walls + per-vertex wall-concurrence of the cell with
    pattern pi. Returns (bounding_wall_idx, vertex_records)."""
    walls = rep["region"]["walls"]
    W = len(walls)
    lines = list(walls) + [(F(1), F(0), -hi), (F(1), F(0), lo),
                           (F(0), F(1), -hi), (F(0), F(1), lo)]
    verts = []
    for l1, l2 in combinations(lines, 2):
        a1, b1, c1 = l1
        a2, b2, c2 = l2
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        vx = (b1 * c2 - c1 * b2) / det
        vy = (c1 * a2 - a1 * c2) / det
        if not (lo <= vx <= hi and lo <= vy <= hi):
            continue
        ok = True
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
    bnd = []
    for d, (a, b, c) in enumerate(walls):
        on = [v for v in verts if a * v[0] + b * v[1] + c == 0]
        if len(on) >= 2:
            bnd.append(d)
    vrecs = []
    for v in verts:
        through = [d for d, (a, b, c) in enumerate(walls)
                   if a * v[0] + b * v[1] + c == 0]
        vrecs.append({"xy": [str(v[0]), str(v[1])],
                      "walls_through": through})
    return bnd, vrecs


def geometric_flats(rep, per_wall, lo, hi):
    """λ105 flats_of(func) verbatim semantics: in-box points where
    >=3 FUNCTIONAL on-box wall lines concur. Functional ⟺ n_nz>0;
    on-box ⟺ class != NO-SEG (per this box's census)."""
    walls = rep["region"]["walls"]
    considered = [d for d, r in enumerate(per_wall)
                  if r["class"] != "NO-SEG" and r["n_nz"] > 0]
    pts = {}
    for i, j in combinations(considered, 2):
        a1, b1, c1 = walls[i]
        a2, b2, c2 = walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        ix = (b1 * c2 - c1 * b2) / det
        iy = (c1 * a2 - a1 * c2) / det
        if lo <= ix <= hi and lo <= iy <= hi:
            key = (ix, iy)
            if key not in pts:
                through = [d for d in considered
                           if walls[d][0] * ix + walls[d][1] * iy
                           + walls[d][2] == 0]
                pts[key] = len(through)
    flats = [{"xy": [str(k[0]), str(k[1])], "k": v}
             for k, v in pts.items() if v >= 3]
    return flats


# ---- per-net end-to-end replay + comparison ----------------------------

def build_net(tag, is_random):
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


def compare_net(tag, stored, mine):
    for k in ("task", "arch", "seed", "final_mse", "drift_f", "W", "P",
              "ck_walls", "ck_frac", "n_subsegs", "n_nz_segs",
              "n_nz_runs", "stratum"):
        check(mine[k] == stored[k],
              f"{tag}.{k}: mine {mine[k]!r} == stored {stored[k]!r}")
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
        # wall census on the frozen exp-042 box (±2) — the comparison
        per_wall, nseg, nnz, nruns = my_wall_census(rep, F(-2), F(2))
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
        print(f"- {tag} (build {tb:.1f}s)")
        compare_net(tag, stored, mine)
        if not is_random:
            Ws, bs = trained
            drift = cen.max_drift(net, Ws, bs)
            check(abs(drift - stored["drift_f"]) < 1e-15,
                  f"{tag}: drift {drift} == stored {stored['drift_f']}")
        # ---- flat measures (my own, duty 5b) ----
        nz2, pis2 = zero_cells(rep, F(-2), F(2))
        nz4, _ = zero_cells(rep, F(-4), F(4))
        flat_details = []
        zk3 = 0
        for pi in pis2:
            bnd, vrecs = zero_cell_geometry(rep, F(-2), F(2), pi)
            kmax = max((len(v["walls_through"]) for v in vrecs),
                       default=0)
            if kmax >= 3:
                zk3 += 1
            flat_details.append({"pattern": pi, "bounding_walls": bnd,
                                 "kmax": kmax, "vertices": vrecs})
        pw4, _, _, _ = my_wall_census(rep, F(-4), F(4))
        g2 = geometric_flats(rep, per_wall, F(-2), F(2))
        g4 = geometric_flats(rep, pw4, F(-4), F(4))
        rec = {
            "stratum": mine["stratum"], "W": W,
            "M_certified_box": str(rep["M"]),
            "z1_box2": nz2, "z1_box4": nz4, "z3_box2": zk3,
            "g_box2": len(g2), "g_box4": len(g4),
            "g_flats_box2": g2, "g_flats_box4": g4,
            "flat_details_box2": flat_details,
            "prereg_gap_corner_walls":
                [r["line"] for r in per_wall if r["_zero_and_nonzero"]],
            "sliver_break_walls":
                [r["line"] for r in per_wall
                 if r["n_sampled"] < r["n_segs"]],
        }
        print(f"    FLATS: Z1±2 {nz2} | Z1±4 {nz4} | Z3±2 {zk3} | "
              f"G±2 {len(g2)} | G±4 {len(g4)}   "
              f"(stratum={mine['stratum']})")
        out["nets"][tag] = rec
    print()
    # ---- duty-5b aggregate: the substantive leg re-measured ----------
    def grp(pred, label):
        tags = [t for (t, r) in NETS if pred(t, r)]
        nc = [t for t in tags if out["nets"][t]["W"] > 0]
        for key in ("z1_box2", "z3_box2", "g_box2", "g_box4"):
            n = sum(1 for t in nc if out["nets"][t][key] > 0)
            print(f"  {label} non-collapsed ({len(nc)} built): "
                  f"{key}-rich {n}/{len(nc)}")
    grp(lambda t, r: (not r) and t.split("-")[0] in ("pwl3", "fold"),
        "T1uT3")
    grp(lambda t, r: (not r) and t.startswith("bump"), "T4/bump")
    grp(lambda t, r: (not r) and t.startswith("xor4"), "T2/xor4")
    grp(lambda t, r: r, "rnd")
    print()
    print(f"STAGE1: {len(fails)} FAILURES "
          f"({time.time() - t0all:.1f}s total)")
    out["fails"] = fails
    with open(os.path.join(HERE, "l94-stage1-results.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
