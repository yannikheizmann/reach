#!/usr/bin/env python3
"""Exp-018 shared machinery (README §2 registered models).

Builds, per net, on the certified big box (tropics, E17-fixed):

  REGION  the function-level canonical form: pieces (glued live
          cells by equal f-term), wall lines (canonicalized, deduped),
          dense pattern routing table; registered op/byte models.
  CELLS   the computation-level form: per-parent distinct nonzero
          live forms + live cells with terms; registered op/byte
          models.

Exact Fractions; no randomness; CPU-only. dim2d calls are counted
throughout (conversion accounting, §2.4) via a module patch.
"""

import os
import importlib.util
from collections import defaultdict
from fractions import Fraction
from itertools import product

HERE = ("/Users/yannikheizmann/github/research/experiments/exp-018-exact-rep-efficiency")
EXP17 = os.path.normpath(os.path.join(HERE, "..",
                                      "exp-017-tropical-sizes-probe"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


tropics = _load("tropics", os.path.join(EXP17, "tropics.py"))
rp = tropics.rp
e2b = tropics.e2b
e4 = tropics.e4
F = Fraction

# ---- dim2d call counter (patch; fresh process per run) --------------

DIM2D_CALLS = [0]
_dim2d_real = e4.dim2d


def _dim2d_counted(cons):
    DIM2D_CALLS[0] += 1
    return _dim2d_real(cons)


e4.dim2d = _dim2d_counted


# ---- registered cost models (§2) -------------------------------------

def net_params(net):
    n1, n2 = net.sizes[1], net.sizes[2]
    d = net.sizes[0]
    return n1 * d + n1 + n2 * n1 + n2 + n2 + 1


def ops_net(net):
    n1, n2 = net.sizes[1], net.sizes[2]
    d = net.sizes[0]
    return n1 * (2 * d + 1) + n2 * (2 * n1 + 1) + 2 * n2  # = 5n1 + 7n2 here


def bytes_net(net):
    return 16 * net_params(net) + 16


def ops_region(walls):
    return 5 * len(walls) + 5


def bytes_region(pieces, walls):
    return 16 * 3 * (len(pieces) + len(walls)) + 2 ** len(walls) + 8


def ops_cells(net, k_max):
    return 5 * net.sizes[1] + 5 * k_max + 6


def bytes_cells(net, per_parent):
    """per_parent: {s: (k_s, C_s)} over full-dim parents."""
    n1 = net.sizes[1]
    sum_k = sum(v[0] for v in per_parent.values())
    sum_c = sum(v[1] for v in per_parent.values())
    tables = sum(2 ** v[0] for v in per_parent.values())
    return 16 * 3 * (n1 + sum_k + sum_c) + 2 ** n1 + tables + 8


# ---- helpers ----------------------------------------------------------

def canonical_line(a1, a2, c):
    """(a1,a2,c) and (-a1,-a2,-c) are the same geometric line:
    canonicalize to first-nonzero-positive leading coefficient."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def distinct_live_forms(forms, live):
    """subset_cells' distinct list, rebuilt identically (zero forms
    excluded; first-occurrence order)."""
    out = []
    seen = {}
    for j in live:
        (r, bb) = forms[j]
        if r == (0, 0) and bb == 0:
            continue
        if (r, bb) not in seen:
            seen[(r, bb)] = len(out)
            out.append((r, bb))
    return out


def _hamming1_pairs(states):
    for i in range(len(states)):
        for j in range(i + 1, len(states)):
            a, b = states[i], states[j]
            if sum(1 for x, y in zip(a, b) if x != y) == 1:
                yield states[i], states[j]


class _UF:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[ra] = rb


# ---- core ------------------------------------------------------------

def build(net):
    """The full per-net analysis. Returns a dict; raises nothing on
    model mismatch (the caller asserts against registered tables)."""
    DIM2D_CALLS[0] = 0
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}

    cells = []            # flat live-cell list
    per_parent = {}       # s -> {"k": .., "C": .., "distinct": [...]}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue      # parent not full-dim on the big box
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        dist = distinct_live_forms(forms, live)
        per_parent[s] = {"k": len(dist), "C": len(cL), "distinct": dist}
        for c in cL:
            cells.append({"s": s, "cons": c["cons"], "term": c["term"],
                          "combo": c["combo"], "idx": len(cells)})
    n_cells = len(cells)

    # ---- adjacency: same-parent one-form-bit + cross-parent one-u-bit
    by_parent = defaultdict(list)
    for c in cells:
        by_parent[c["s"]].append(c)
    uf = _UF(n_cells)
    walls = set()
    adj_checks = 0
    # (a) same parent, one differing combo bit
    for s, cs in by_parent.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        (r, bb) = per_parent[s]["distinct"][diff[0]]
                        walls.add(canonical_line(r[0], r[1], bb))
    # (b) cross parent, one differing u-bit
    states = sorted(by_parent.keys())
    for sa, sb in _hamming1_pairs(states):
        ibit = [i for i in range(n1) if sa[i] != sb[i]][0]
        uline = canonical_line(F(W1[ibit][0]), F(W1[ibit][1]), F(b1[ibit]))
        for ca in by_parent[sa]:
            for cb in by_parent[sb]:
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        walls.add(uline)
    walls = sorted(walls)

    # ---- pieces
    comp_of = [uf.find(i) for i in range(n_cells)]
    comps = sorted(set(comp_of))
    comp_id = {c: i for i, c in enumerate(comps)}
    terms = []
    for ci, croot in enumerate(comps):
        member = [c for c in cells if comp_id[comp_of[c["idx"]]] == ci]
        ts = {c["term"] for c in member}
        assert len(ts) == 1, f"piece {ci} has {len(ts)} terms"
        terms.append(member[0]["term"])
    W = len(walls)

    # ---- dense pattern table (tie convention: >= 0 => 1)
    wall_cons = []
    for (a1, a2, c) in walls:
        # bit 0: a.x + c <= 0  <=>  a.x <= -c   (index == bit value)
        # bit 1: a.x + c >= 0  <=>  (-a).x <= c
        cons0 = ((a1, a2), F(-1) * c)
        cons1 = ((F(-1) * a1, F(-1) * a2), c)
        wall_cons.append((cons0, cons1))
    table = {}
    piece_patterns = defaultdict(set)
    for pi in range(2 ** W):
        bits = tuple(1 if (pi >> (W - 1 - d)) & 1 else 0 for d in range(W))
        cons_pi = [wall_cons[d][bits[d]] for d in range(W)]
        hit = None
        for c in cells:
            if e4.dim2d(c["cons"] + cons_pi) == 2:
                hit = comp_id[comp_of[c["idx"]]]
                break
        if hit is not None:
            key = int(sum(b << (W - 1 - d) for d, b in enumerate(bits)))
            assert key not in table or table[key] == hit, \
                f"pattern {bits} hits two pieces"
            table[key] = hit
            piece_patterns[hit].add(key)

    region = {
        "pieces": len(comps), "terms": terms, "walls": walls,
        "table": table, "piece_patterns": {k: sorted(v) for k, v
                                           in piece_patterns.items()},
        "ops": ops_region(walls), "bytes": bytes_region(terms, walls),
    }

    # ---- CELLS rep
    k_max = max((v["k"] for v in per_parent.values()), default=0)
    cells_rep = {
        "per_parent": {s: (v["k"], v["C"]) for s, v in per_parent.items()},
        "k_max": k_max, "sum_k": sum(v["k"] for v in per_parent.values()),
        "sum_c": sum(v["C"] for v in per_parent.values()),
        "ops": ops_cells(net, k_max),
        "bytes": bytes_cells(net, {s: (v["k"], v["C"])
                                  for s, v in per_parent.items()}),
    }

    # ---- cross-check vs machinery f_B on the same box
    tb = tropics.tropical_box(net, big, with_paths=False)
    assert tb["f_B"] == len(comps), \
        f"f_B {tb['f_B']} != pieces {len(comps)}"

    return {
        "M": M, "region": region, "cells_rep": cells_rep,
        "ops_net": ops_net(net), "bytes_net": bytes_net(net),
        "params": net_params(net), "n_cells": n_cells,
        "adj_checks": adj_checks, "dim2d_calls": DIM2D_CALLS[0],
        "big": big,
    }


def route_eval(net, rep, x):
    """Evaluate f(x) via the REGION rep (tie: >= 0 => bit 1).
    Returns None if the pattern is unassigned (routing failure)."""
    walls = rep["region"]["walls"]
    W = len(walls)
    pi = 0
    for d, (a1, a2, c) in enumerate(walls):
        v = a1 * x[0] + a2 * x[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    if pi not in rep["region"]["table"]:
        return None
    ((t0, t1), tb) = rep["region"]["terms"][rep["region"]["table"][pi]]
    return t0 * x[0] + t1 * x[1] + tb


def net_eval(net, x):
    return rp.forward(net, x)[0][0]


def grid_check(net, rep, lo, hi, step):
    """Exact equality of routed REGION evaluation vs the net on the
    rational grid. Returns list of failures (empty = pass)."""
    fails = []
    n = int((hi - lo) / step)
    for i in range(n + 1):
        for j in range(n + 1):
            x = (lo + i * step, lo + j * step)
            got = route_eval(net, rep, x)
            want = net_eval(net, x)
            if got is None or got != want:
                fails.append((x, got, want))
    return fails
