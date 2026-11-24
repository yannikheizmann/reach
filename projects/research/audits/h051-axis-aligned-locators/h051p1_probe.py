#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""h051p1_probe.py — H051-P1: the certified price of
axis-aligned interpretability — the dyadic-greedy axis-aligned
locator vs the exact oblique complex.

Frozen prereg: audits/h051-axis-aligned-locators/skeleton.md
(committed 3583eed BEFORE this instrument existed; bars W/K/X
frozen there). Record:
hypotheses/H051-certified-axis-aligned-locators.md.

Universe: the frozen 9-net H044 universe via H049-P1's loader
(committed, byte-reused). Machinery: H048-P2's exact polygon
clipping; H049-P1's cell_terms; the rectangle-vs-cell
certified-error pattern from H049-P1.

Protocol (skeleton §3, FROZEN): center-anchor affine leaf
predictor; two candidate midpoint splits per leaf; choose the
split minimizing the max child error, ties to x; halt leaf
when certified error <= eps (eps = 0: error exactly 0);
budget 2^14 leaves per (net, eps) leg, exhaustion reported
as EXACTNESS-NOT-REACHED, never trimmed.

All arithmetic EXACT (Fractions). No floats in the
deterministic core (timings excluded). Exit 0 clean / 1 X /
2 crash. P-DET: the deterministic core is computed twice
in-process and must be byte-identical.
"""

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

# Exact-rational serialization repair (dated 2026-11-23, after
# the second smoke crash): stalling legs dive to depth ~2^14,
# where frontier-leaf errors are Fractions with ~5000-digit
# numerators/denominators; Python 3.12's int->str guard (4300
# digits, a DoS limit, not a correctness signal) crashed the
# run at str(min(frontier_errs)). The arithmetic is exact and
# intended; raise the conversion limit for output only.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(200000)

ROOT = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
ARGV = list(sys.argv)          # WPH clears sys.argv at import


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

LADDER = [F(8), F(4), F(2), F(1), F(1, 2), F(1, 4), F(1, 8),
          F(1, 16), F(1, 64), F(1, 256), F(0)]
BUDGET_LEAVES = 1 << 14


# ---------------- leaf machinery ---------------------------------------
def rect_poly(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def bbox_of(poly):
    xs = [v[0] for v in poly]
    ys = [v[1] for v in poly]
    return min(xs), max(xs), min(ys), max(ys)


class NetData:
    """Per-net frozen complex + the certified leaf-error
    evaluator (H049-P1's rectangle-vs-cell pattern)."""

    def __init__(self, net):
        layers = net.layers
        self.cells = net_cells(layers, BOX)
        self.terms = cell_terms(layers, self.cells)
        polys = [poly_of(c["forms"]) for c in self.cells]
        self.bbs = [bbox_of(p) for p in polys]
        area = sum(abs(poly_area2(p)) for p in polys)
        assert area == F(32), "true complex area sum != 32"
        self.n_cells = len(self.cells)

    def locate_anchor(self, px, py):
        """Index of the first cell (canonical order) whose
        closed region contains the point — the center-anchor
        rule."""
        for i, c in enumerate(self.cells):
            ok = True
            for (a, b, cc, kp) in c["forms"]:
                v = a * px + b * py + cc
                if (kp and v < 0) or ((not kp) and v > 0):
                    ok = False
                    break
            if ok:
                return i
        raise AssertionError("anchor location failed: "
                             "point on no closed cell")

    def leaf_error(self, rect, ac):
        """Certified sup over the closed rectangle of
        |f - t_anchor|: max over true cells (bbox-prefiltered)
        of the affine-difference vertex maxima on the clipped
        pieces. Degenerate (zero-area) pieces are skipped —
        for a PLNN their contact values agree with the anchor
        term (f is single-valued on every closed piece), so
        they contribute exactly 0."""
        x0, x1, y0, y1 = rect
        anchor = self.terms[ac]
        err = F(0)
        for i, (cT, bb, tT) in enumerate(
                zip(self.cells, self.bbs, self.terms)):
            if bb[1] < x0 or bb[0] > x1 or bb[3] < y0 \
               or bb[2] > y1:
                continue
            poly = rect_poly(x0, x1, y0, y1)
            ok = True
            for (a, b, c, kp) in cT["forms"]:
                poly = clip_halfplane(poly, a, b, c, kp)
                if not poly:
                    ok = False
                    break
            if not ok or not poly or abs(poly_area2(poly)) == 0:
                continue
            da = tT[0] - anchor[0]
            db = tT[1] - anchor[1]
            dc = tT[2] - anchor[2]
            for v in poly:
                val = abs(da * v[0] + db * v[1] + dc)
                if val > err:
                    err = val
        return err

    def leaf_error_at_center(self, rect):
        x0, x1, y0, y1 = rect
        ac = self.locate_anchor((x0 + x1) / 2,
                                (y0 + y1) / 2)
        return self.leaf_error(rect, ac)


# ---------------- the dyadic-greedy tree -------------------------------
def build_tree(nd, eps, budget=BUDGET_LEAVES):
    """Returns the per-leg record. Leaves: (rect, depth, err)
    on a stack; anchor = the leaf's own center; split =
    midpoint x or y, whichever minimizes the max child error
    (tie -> x); a leaf finishes when err <= eps (eps = 0:
    err == 0). Budget = total leaf count (finished +
    frontier); an over-budget straddling leaf is recorded as
    frontier, never split, never trimmed."""
    finished = []          # (depth, err)
    frontier_errs = []     # errs of budget-stranded leaves
    max_depth = 0
    total_leaves = 0
    area_sum = F(0)
    exhausted = False
    stack = [(F(-2), F(2), F(-2), F(2), 0)]
    while stack:
        x0, x1, y0, y1, depth = stack.pop()
        rect = (x0, x1, y0, y1)
        err = nd.leaf_error_at_center(rect)
        max_depth = max(max_depth, depth)
        if err <= eps:
            total_leaves += 1
            area_sum += (x1 - x0) * (y1 - y0)
            finished.append((depth, err))
            continue
        if total_leaves + len(stack) + 2 > budget:
            # this straddling leaf cannot be split within
            # budget -> frontier
            total_leaves += 1
            area_sum += (x1 - x0) * (y1 - y0)
            exhausted = True
            frontier_errs.append(err)
            continue
        xm = (x0 + x1) / 2
        ym = (y0 + y1) / 2
        ex = [nd.leaf_error_at_center((x0, xm, y0, y1)),
              nd.leaf_error_at_center((xm, x1, y0, y1))]
        ey = [nd.leaf_error_at_center((x0, x1, y0, ym)),
              nd.leaf_error_at_center((x0, x1, ym, y1))]
        if max(ex) <= max(ey):
            kids = [(x0, xm, y0, y1), (xm, x1, y0, y1)]
        else:
            kids = [(x0, x1, y0, ym), (x0, x1, ym, y1)]
        for k in kids:
            stack.append((k[0], k[1], k[2], k[3], depth + 1))
    rec = {"eps": str(eps),
           "depth": max_depth,
           "leaves_finished": len(finished),
           "leaves_frontier": len(frontier_errs),
           "total_leaves": total_leaves}
    if finished:
        rec["achieved_max_err"] = str(max(e for _, e
                                          in finished))
        depths = [d for d, _ in finished]
        rec["finished_max_depth"] = max(depths)
    if exhausted:
        rec["EXACTNESS_NOT_REACHED"] = True
        rec["frontier_min_err"] = str(min(frontier_errs))
        rec["frontier_max_err"] = str(max(frontier_errs))
    # coverage (skeleton §5.3): finished + frontier tile the
    # box exactly (the dyadic partition is a tiling by
    # construction; asserted, never assumed). Plain-area
    # convention here: the box is 4x4 = 16 (the poly_area2
    # "32" is the twice-area convention).
    assert area_sum == F(16), \
        "leaf tiling area sum != 16 (eps=%s)" % eps
    assert total_leaves == len(finished) + len(frontier_errs)
    rec["area_check"] = True
    return rec


# ---------------- wall-geometry spectrum --------------------------------
def is_dyadic(q):
    d = q.denominator
    return d & (d - 1) == 0


def wall_spectrum(net):
    """Per wall: obliqueness = min(|a|,|b|)/max(|a|,|b|)
    (0 = axis-aligned, 1 = 45 degrees); grid_dyadic = the
    wall is axis-aligned AND its intercept is a grid-dyadic
    offset of the box [-2,2] (i.e. (i+2)/4 dyadic)."""
    layers = net.layers
    (W1, b1), (W2, b2) = layers[0], layers[1]
    walls = set()
    for c in net_cells(layers, BOX):
        for (a, b, cc, kp) in c["forms"]:
            walls.add((a, b, cc))
    spec = []
    for (a, b, cc) in sorted(walls,
                             key=lambda t: (t[0], t[1], t[2])):
        ma, mb = abs(a), abs(b)
        ob = (min(ma, mb) / max(ma, mb)) if (ma or mb) else F(0)
        grid = False
        if a != 0 and b == 0:
            xi = -cc / a
            grid = is_dyadic((xi + 2) / 4)
        elif a == 0 and b != 0:
            yi = -cc / b
            grid = is_dyadic((yi + 2) / 4)
        spec.append({"wall": [str(a), str(b), str(cc)],
                     "obliqueness": str(ob),
                     "grid_dyadic": grid})
    return spec


# ---------------- measurement core -------------------------------------
def measure(nets):
    out = {}
    h49res = json.load(open(os.path.join(
        ROOT, "audits", "h049-rate-distortion",
        "results-h049p1.json")))
    for tag in sorted(nets.keys()):
        nd = NetData(nets[tag])
        peg = (nd.n_cells - 1).bit_length() \
            if nd.n_cells > 1 else 0
        # skeleton §5.2: peg consistency vs H049-P1
        assert nd.n_cells == h49res["measurement"][tag][
            "n_cells"], "peg mismatch vs H049-P1: %s" % tag
        spec = wall_spectrum(nets[tag])
        legs = [build_tree(nd, eps) for eps in LADDER]
        out[tag] = {"n_cells": nd.n_cells,
                    "peg_ceil_log2_cells": peg,
                    "n_walls": len(spec),
                    "walls": spec, "legs": legs}
    return out


def pinned_controls(nets):
    """Skeleton §5.1: on pencil, an in-cell leaf has error
    EXACTLY 0; a wall-straddling leaf has error EXACTLY > 0."""
    nd = NetData(nets["pencil"])
    in_cell = nd.leaf_error_at_center((F(1, 2), F(1),
                                       F(-1), F(-1, 2)))
    straddle = nd.leaf_error_at_center((F(-1), F(1),
                                        F(-1), F(1)))
    return {"in_cell_zero": in_cell == 0,
            "straddle_positive": straddle > 0,
            "straddle_val": str(straddle)}


# ---------------- smoke --------------------------------------------------
def smoke(nets):
    print("[SMOKE] H051-P1: pinned controls + "
          "{pencil, pencil2, nu-1|-7|0} at eps in "
          "{1, 1/16, 0}", flush=True)
    pc = pinned_controls(nets)
    print("[SMOKE] pinned controls:", json.dumps(pc,
                                                sort_keys=True),
          flush=True)
    ok = pc["in_cell_zero"] and pc["straddle_positive"]
    sub = {t: nets[t] for t in
           ("pencil", "pencil2", "nu-1|-7|0") if t in nets}
    for tag, net in sub.items():
        nd = NetData(net)
        for eps in (F(1), F(1, 16), F(0)):
            rec = build_tree(nd, eps)
            print("[SMOKE] %-14s eps=%-6s depth=%-3s leaves=%-5s "
                  "exhausted=%s ach=%s fmin=%s"
                  % (tag, eps, rec["depth"],
                     rec["total_leaves"],
                     rec.get("EXACTNESS_NOT_REACHED", False),
                     rec.get("achieved_max_err", "-"),
                     rec.get("frontier_min_err", "-")),
                  flush=True)
            if "achieved_max_err" in rec:
                ach = F(rec["achieved_max_err"])
                if not (ach <= eps):
                    ok = False
    print("[SMOKE]", "PASS" if ok else "FAIL", flush=True)
    return ok


# ---------------- main ---------------------------------------------------
def core(nets):
    meas = measure(nets)
    pc = pinned_controls(nets)
    legs = {"pinned_controls": pc,
            "pinned_ok": pc["in_cell_zero"]
            and pc["straddle_positive"]}
    return {"probe": "H051-P1",
            "universe": sorted(nets.keys()),
            "measurement": meas, "legs": legs,
            "legs_pass": legs["pinned_ok"]}


def main():
    nets, loader_ok = H49.load_universe()
    print("[H051-P1] universe loaded, loader_ok=%s, nets=%d"
          % (loader_ok, len(nets)), flush=True)
    if not loader_ok:
        print("[X] loader controls failed", flush=True)
        return 1
    if not smoke(nets):
        return 1
    print("[H051-P1] full ladder over %d nets; core pass 1"
          % len(nets), flush=True)
    t0 = time.process_time()
    c1 = core(nets)
    print("[H051-P1] pass 1 done, cpu %.1fs"
          % (time.process_time() - t0), flush=True)
    c2 = core(nets)
    s1 = json.dumps(c1, indent=1, sort_keys=True, default=str)
    s2 = json.dumps(c2, indent=1, sort_keys=True, default=str)
    pdet = s1 == s2
    print("[H051-P1] P-DET byte-identical: %s" % pdet,
          flush=True)
    out = c1
    out["pdet"] = pdet
    out["timings"] = {"cpu_s": round(time.process_time(), 1)}
    with open(os.path.join(HERE, "results-h051p1.json"),
              "w") as f:
        json.dump(out, f, indent=1, sort_keys=True,
                  default=str)
    for tag, m in sorted(out["measurement"].items()):
        ex0 = [l for l in m["legs"]
               if l.get("EXACTNESS_NOT_REACHED")]
        line = ("[V] %-14s cells=%-3d peg=%-2d walls=%-3d "
                "eps0_exhausted=%s"
                % (tag, m["n_cells"], m["peg_ceil_log2_cells"],
                   m["n_walls"], bool(ex0)))
        if ex0:
            line += (" fmin=%s depth=%s"
                     % (ex0[0]["frontier_min_err"],
                        ex0[0]["depth"]))
        print(line, flush=True)
    ok = out["legs_pass"] and pdet
    print("[H051-P1] DONE ok=%s, cpu %.1fs"
          % (ok, time.process_time()), flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except BaseException:
        import traceback
        traceback.print_exc()
        sys.exit(2)
