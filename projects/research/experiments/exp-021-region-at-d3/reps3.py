#!/usr/bin/env python3
"""Exp-021 shared machinery (README §2 registered models; the
dimension-lift port of exp-018 reps.py — fresh code, sharing none).

Builds, per net, on the certified big box (d3mach, exp-019/020,
audit-closed):

  REGION  the function-level canonical form: pieces (glued live
          cells by equal f-term), wall planes (canonicalized,
          deduped), dense pattern routing table; registered
          op/byte models.
  CELLS   the computation-level form: per-parent distinct nonzero
          live forms (k_s) + live cells (C_s); registered models.

Exact Fractions; no randomness; CPU-only. dim3d calls are counted
throughout (conversion accounting, §2.4) via a module patch.

Frozen family builders (exp-013 spec; verbatim restatement of the
exp-020 probe builders so this module is self-contained).
"""

import importlib.util
import os
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E19 = os.path.join(ROOT, "experiments", "exp-019-d3-extension")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


D3 = _load("d3mach", os.path.join(E19, "d3mach.py"))
rp = D3.rp

# ---- dim3d call counter (patch; fresh process per run) ---------------

DIM3D_CALLS = [0]
_dim3d_real = D3.dim3d


def _dim3d_counted(cons):
    DIM3D_CALLS[0] += 1
    return _dim3d_real(cons)


D3.dim3d = _dim3d_counted


# ---- frozen family builders (verbatim from the exp-020 probe) --------


def net_wnu3(w, delta, nu):
    """Part A: the nu-family embedded at d=3."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([3, 2, 3, 1], [
        ([[w, F(0), F(0)], [F(0), F(1), F(0)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_n3(w, delta, nu):
    """Part B: the tilted-3D family N3 = [3,2,3,1], u2 = x2+x3."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([3, 2, 3, 1], [
        ([[w, F(0), F(0)], [F(0), F(1), F(1)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_n3c(w, delta, nu):
    """Part C: the non-prism family N3c = [3,3,3,1]."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([3, 3, 3, 1], [
        ([[w, F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]],
          [delta, F(0), F(0)]),
        ([[F(1), F(-nu), F(-nu)], [F(1), F(-nu), F(-nu)],
          [F(0), F(1), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


# ---- registered cost models (README §2) --------------------------------


def net_params(net):
    n1, n2 = net.sizes[1], net.sizes[2]
    d = net.sizes[0]
    return n1 * d + n1 + n2 * n1 + n2 + n2 + 1


def ops_net(net):
    n1, n2 = net.sizes[1], net.sizes[2]
    d = net.sizes[0]
    return n1 * (2 * d + 1) + n2 * (2 * n1 + 1) + 2 * n2


def bytes_net(net):
    return 16 * net_params(net) + 16


def ops_region(walls):
    return 7 * len(walls) + 7


def bytes_region(terms, walls):
    return 16 * 4 * (len(terms) + len(walls)) + 2 ** len(walls) + 8


def ops_cells(net, k_max):
    return 7 * net.sizes[1] + 7 * k_max + 8


def bytes_cells(net, per_parent):
    """per_parent: {s: (k_s, C_s)} over full-dim parents."""
    n1 = net.sizes[1]
    sum_k = sum(v[0] for v in per_parent.values())
    sum_c = sum(v[1] for v in per_parent.values())
    tables = sum(2 ** v[0] for v in per_parent.values())
    return 16 * 4 * (n1 + sum_k + sum_c) + 2 ** n1 + tables + 8


# ---- helpers ----------------------------------------------------------


def canonical_plane(a1, a2, a3, c):
    """(a1,a2,a3,c) ~ (−a1,−a2,−a3,−c): canonicalize to
    first-nonzero-positive leading coefficient (the d=2
    canonical_line rule, lifted)."""
    if a1 < 0 or (a1 == 0 and a2 < 0) or \
            (a1 == 0 and a2 == 0 and a3 < 0):
        return (-a1, -a2, -a3, -c)
    return (a1, a2, a3, c)


def distinct_live_forms(forms, live):
    """subset_cells3's distinct list, rebuilt identically (zero forms
    excluded; first-occurrence order over `live`)."""
    out = []
    seen = {}
    for j in live:
        (r, bb) = forms[j]
        if all(x == 0 for x in r) and bb == 0:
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


# ---- core -------------------------------------------------------------


def build3(net):
    """The full per-net analysis on the certified big box (README
    §2.2 protocol). Returns a dict; asserts on model violations."""
    DIM3D_CALLS[0] = 0
    sigma1 = D3.net_sigma1(net)
    forms_all = D3.masked_forms_direct3(net)
    big, M, M0, M2 = D3.certified_box3(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    outw = [F(x) for x in net.layers[2][0][0]]
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    wF = {j: outw[j] for j in live}

    cells = []
    per_parent = {}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = D3.unit_cons3(sigma1, s) + big
        if D3.dim3d(cons1) != 3:
            continue  # parent not full-dim on the big box
        cL, _ = D3.subset_cells3(forms, live, wF, cons1)
        dist = distinct_live_forms(forms, live)
        per_parent[s] = {"k": len(dist), "C": len(cL),
                         "distinct": dist}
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
    for s, cs in by_parent.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                adj_checks += 1
                if D3.dim3d(ca["cons"] + cb["cons"]) in (2, 3):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        (r, bb) = per_parent[s]["distinct"][diff[0]]
                        walls.add(canonical_plane(r[0], r[1], r[2], bb))
    states = sorted(by_parent.keys())
    for sa, sb in _hamming1_pairs(states):
        ibit = [i for i in range(n1) if sa[i] != sb[i]][0]
        uplane = canonical_plane(F(W1[ibit][0]), F(W1[ibit][1]),
                                 F(W1[ibit][2]), F(b1[ibit]))
        for ca in by_parent[sa]:
            for cb in by_parent[sb]:
                adj_checks += 1
                if D3.dim3d(ca["cons"] + cb["cons"]) in (2, 3):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        walls.add(uplane)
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

    # ---- machinery cross-check: pieces == f_B (exp-019 gluing criterion)
    f_B = D3.glue_count3([(c["s"], c) for c in cells],
                         lambda sc: sc[1]["term"])
    assert f_B == len(comps), f"f_B {f_B} != pieces {len(comps)}"

    # ---- dense pattern table (tie convention: >= 0 => bit 1)
    wall_cons = []
    for (a1, a2, a3, c) in walls:
        cons0 = ((a1, a2, a3), -c)          # a.x + c <= 0
        cons1 = ((-a1, -a2, -a3), c)        # a.x + c >= 0
        wall_cons.append((cons0, cons1))
    table = {}
    for pi in range(2 ** W):
        bits = tuple(1 if (pi >> (W - 1 - d)) & 1 else 0
                    for d in range(W))
        cons_pi = [wall_cons[d][bits[d]] for d in range(W)]
        hit = None
        for c in cells:
            if D3.dim3d(c["cons"] + cons_pi) == 3:
                assert hit is None or \
                    hit == comp_id[comp_of[c["idx"]]], \
                    f"pattern {bits} hits two pieces"
                hit = comp_id[comp_of[c["idx"]]]
        if hit is not None:
            table[pi] = hit

    region = {
        "pieces": len(comps), "terms": terms, "walls": walls,
        "table": table,
        "ops": ops_region(walls), "bytes": bytes_region(terms, walls),
    }

    # ---- CELLS rep
    k_max = max((v["k"] for v in per_parent.values()), default=0)
    cells_rep = {
        "per_parent": {s: (v["k"], v["C"]) for s, v
                       in per_parent.items()},
        "k_max": k_max,
        "sum_k": sum(v["k"] for v in per_parent.values()),
        "sum_c": sum(v["C"] for v in per_parent.values()),
        "ops": ops_cells(net, k_max),
        "bytes": bytes_cells(net, {s: (v["k"], v["C"]) for s, v
                                   in per_parent.items()}),
    }

    return {
        "M": M, "region": region, "cells_rep": cells_rep,
        "ops_net": ops_net(net), "bytes_net": bytes_net(net),
        "params": net_params(net), "n_cells": n_cells,
        "adj_checks": adj_checks, "dim3d_calls": DIM3D_CALLS[0],
        "big": big,
        # per-cell piece ids (for the exact F-5'(i) removal check)
        "cells_pc": [(comp_id[comp_of[c["idx"]]], c["cons"])
                     for c in cells],
    }


def wall_removal_collision(rep, cells_by_piece_cons):
    """F-5'(i) machine-check: for every wall, removing it leaves some
    feasible reduced pattern meeting two different pieces.
    cells_by_piece_cons: list of (piece_id, cons) for all cells
    (piece ids from rep). Returns {wall: bool} — all must be True."""
    walls = rep["region"]["walls"]
    W = len(walls)
    out = {}
    for wi in range(W):
        rest = [walls[d] for d in range(W) if d != wi]
        Wr = len(rest)
        rcons = []
        for (a1, a2, a3, c) in rest:
            rcons.append((((a1, a2, a3), -c),
                          ((-a1, -a2, -a3), c)))
        collision = False
        for pi in range(2 ** Wr):
            bits = tuple(1 if (pi >> (Wr - 1 - d)) & 1 else 0
                        for d in range(Wr))
            cons_pi = [rcons[d][bits[d]] for d in range(Wr)]
            pieces_hit = set()
            for (pc, cons) in cells_by_piece_cons:
                if D3.dim3d(cons + cons_pi) == 3:
                    pieces_hit.add(pc)
                    if len(pieces_hit) > 1:
                        collision = True
                        break
            if collision:
                break
        out[walls[wi]] = collision
    return out


def route_eval(rep, x):
    """f(x) via the REGION rep (tie: >= 0 => bit 1). None on an
    unassigned pattern (routing failure)."""
    region = rep["region"]
    walls, W = region["walls"], len(region["walls"])
    pi = 0
    for (a1, a2, a3, c) in walls:
        v = a1 * x[0] + a2 * x[1] + a3 * x[2] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    if pi not in region["table"]:
        return None
    (t, tb) = region["terms"][region["table"][pi]]
    return t[0] * x[0] + t[1] * x[1] + t[2] * x[2] + tb


def net_eval(net, x):
    return rp.forward(net, x)[0][0]


def grid_check(net, rep, vals):
    """Exact equality of routed REGION f vs the net on the full
    product grid vals^3. Returns the failure list (empty = pass)."""
    fails = []
    for x0 in vals:
        for x1 in vals:
            for x2 in vals:
                x = (x0, x1, x2)
                got = route_eval(rep, x)
                want = net_eval(net, x)
                if got is None or got != want:
                    fails.append((x, got, want))
    return fails


def grid_vals(lo, hi, steps):
    """steps+1 rational values lo..hi inclusive."""
    return [lo + (hi - lo) * F(i, steps) for i in range(steps + 1)]
