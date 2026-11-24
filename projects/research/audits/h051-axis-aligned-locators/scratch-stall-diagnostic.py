#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scratch-stall-diagnostic.py — H051-P1 crash triage
(adjudication-support scratch; the frozen probe is NOT modified).

The crashed smoke run: pencil eps=1/16 exhausted the 2^14-leaf
budget, and the frontier errors carry >4300-digit numerators
(Python 3.12 int->str guard fired at str(min(frontier_errs))).

Questions this scratch settles FIRST-HAND:
 (Q1) Where do the budget leaves go? (depth histogram of the
      frontier; leaf-count by depth)
 (Q2) Is there a STALL: a descent branch whose certified error
      stays CONSTANT (or stops shrinking geometrically) across
      successive splits — i.e. the frozen ties-to-x greedy
      genuinely fails to reduce the error on 45-degree walls at
      eps=1/16 — or does the error shrink and the exhaustion is
      an instrument artifact?
 (Q3) The stall signature if present: same-err parent->child
      chains along corner-carrying children.

Method: replicate the probe's descent loop VERBATIM (same
imports, same NetData, same leaf_error_at_center, same split
rule), with instrumentation only. Budget reduced (2000) — a
constant-err stall is visible at any budget; a healthy descent
would finish eps=1/16 in a few hundred leaves.

Output: per-depth (leaves_finished, leaves_frontier,
min/max frontier err, max err shrink ratio vs parent), the
longest same-err chain, and the deepest frontier rects.
"""

import importlib.util
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


H51 = _load("h051p1_probe", os.path.join(
    ROOT, "audits", "h051-axis-aligned-locators",
    "h051p1_probe.py"))
H49 = H51.H49
NetData = H51.NetData

BUDGET = 2000
EPS = F(1, 16)


def main():
    nets, ok = H49.load_universe()
    assert ok, "loader controls failed"
    nd = NetData(nets["pencil"])

    finished = []            # (depth, err)
    frontier = []            # (depth, err, rect)
    by_depth = defaultdict(lambda: {"fin": 0, "fr": [],
                                    "max_fin": F(0)})
    err_chain = defaultdict(list)   # err -> [depths] (stall
                                    # signature: same err at
                                    # increasing depths)
    parent_err = {}          # child rect -> parent err
    stack = [(F(-2), F(2), F(-2), F(2), 0)]
    while stack:
        x0, x1, y0, y1, depth = stack.pop()
        rect = (x0, x1, y0, y1)
        err = nd.leaf_error_at_center(rect)
        pe = parent_err.get(rect)
        if pe is not None and pe == err and err > EPS:
            err_chain[err].append((depth, rect))
        if err <= EPS:
            finished.append((depth, err))
            by_depth[depth]["fin"] += 1
            by_depth[depth]["max_fin"] = max(
                by_depth[depth]["max_fin"], err)
            continue
        if len(finished) + len(frontier) + len(stack) + 2 \
                > BUDGET:
            frontier.append((depth, err, rect))
            by_depth[depth]["fr"].append(err)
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
            parent_err[k] = err
            stack.append((k[0], k[1], k[2], k[3], depth + 1))

    print("[D] pencil eps=1/16 budget=%d" % BUDGET)
    print("[D] finished=%d frontier=%d max_depth=%d"
          % (len(finished), len(frontier),
             max(d for d, _, _ in frontier) if frontier else 0))
    print("[D] depth | fin | frontier | fr_err_min | fr_err_max")
    for d in sorted(by_depth):
        b = by_depth[d]
        frs = b["fr"]
        if frs:
            print("[D] %5d | %3d | %8d | %10s | %s"
                  % (d, b["fin"], len(frs),
                     min(frs), max(frs)))
        else:
            print("[D] %5d | %3d | %8d | - | -"
                  % (d, b["fin"], 0))
    # (Q2/Q3) stall signature: frontier errors that EQUAL an
    # ancestor's error (same-err chain) at increasing depth
    stalls = {e: v for e, v in err_chain.items() if len(v) >= 2}
    print("[D] same-err parent->child chains (err -> depths):")
    for e in sorted(stalls, key=lambda z: -len(stalls[z]))[:10]:
        print("[D]   err=%s chain_depths=%s"
              % (e, [d for d, _ in stalls[e]]))
    if not stalls:
        print("[D]   none (no constant-error descent)")
    # deepest frontier leaves: rects + errors (small strings OK
    # at budget 2000 depth <= ~2000 digits ~ 600)
    deepest = sorted(frontier, key=lambda t: -t[0])[:5]
    print("[D] deepest frontier leaves:")
    for d, e, r in deepest:
        print("[D]   depth=%d err=%s rect=(%s, %s, %s, %s)"
              % (d, e, r[0], r[1], r[2], r[3]))
    # error-vs-depth shrink law on the frontier: is the error
    # shrinking like O(2^-depth/2) (healthy) or not?
    print("[D] frontier err vs depth (sample):")
    byd = defaultdict(list)
    for d, e, _ in frontier:
        byd[d].append(e)
    for d in sorted(byd)[:12]:
        print("[D]   depth=%-4d n=%-4d max_err=%s"
              % (d, len(byd[d]), max(byd[d])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
