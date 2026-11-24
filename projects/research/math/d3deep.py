#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
d3deep.py -- THE M009 UNIT-A WRAPPER LAYER (the d = 3 port of the
deep FD/structure machinery; a DATED LAYER over the frozen modules:
NO frozen file is edited or monkey-patched; the frozen modules are
imported READ-ONLY for the parity gate only).

What this module adds (fresh code, built from the M009 unit-A
design draft, math/notes/M009-unitA-design-draft.md):

(1) GENERIC EXACT GEOMETRY (d = 2 and d = 3): feasible_d / dim_d
    via d-subset vertex enumeration. Soundness (bounded systems,
    box constraints always included -- the standing convention):
    a nonempty bounded polyhedron in R^d has a vertex; every
    vertex is a feasible d-subset intersection with independent
    normals; a linear function is tight everywhere iff tight at
    all vertices; dim = d - rank(implicit-equality normals).

(2) THE THREE REIMPLEMENTED DEEP FUNCTIONS with the two geometric
    hooks replaced and the ambient-dim criteria parameterized:
      build_dadd_full_d(net)  -- verbatim e3.build_dadd_full logic,
                                 rp.feasible2d -> feasible_d
      deep_path_data_d(net)   -- verbatim e7.deep_path_data logic,
                                 e4.dim2d -> dim_d
      structure_d(net)        -- verbatim e15.structure logic with
                                 the FD criterion  dims1 == d and
                                 path dim == d  (d = net.sizes[0]),
                                 and deep_full_dim_level2_states
                                 with  == d.
    The sigma algebra (e2b.state_key / unit_cons_from_state /
    transition), rp.Net and rp.box_constraints are the frozen
    dimension-generic pieces, imported read-only verbatim.

Dated design note 2026-11-19: the M009 scope note sketched the
port as "exp-019's audit-closed dim3d"; this module instead uses
a FRESH generic enumeration so that the d = 2 PARITY GATE is
genuinely independent in method (fresh d-subset enumeration vs
the frozen pairwise-intersection lemma). The scope note's intent
(vertex-enumeration geometry, bounded systems, box included) is
unchanged; the deviation is recorded here and in the design draft
§0. dim3d remains the exp-019 cross-check reference at d = 3.

Conventions (verbatim from the frozen machinery): forms (r, bb)
meaning r.x + bb; constraints (a, b) meaning a.x <= b; bit 1 =
form >= 0; bit 0 = form <= 0 (unit_cons_from_state convention);
the box B = [-2, 2]^d via rp.box_constraints(d). Exact Fractions
everywhere; no floats; no randomness.
"""

import importlib.util
import os
from fractions import Fraction
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
PILOT = os.path.join(ROOT, "experiments", "pilot-001-exact-region-representation")
E2B = os.path.join(ROOT, "experiments", "exp-002b-trained-state-merging")

F = Fraction


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rp = _load("run_pilot", os.path.join(PILOT, "run_pilot.py"))
e2b = _load("run_exp002b", os.path.join(E2B, "run_exp002b.py"))


# ------------------------------------------------------------------
# (1) generic exact geometry
# ------------------------------------------------------------------

def _solve(rows, rhs):
    """Exact solution of rows . x = rhs (n x n); None if singular."""
    n = len(rhs)
    m = [list(r) + [rhs[i]] for i, r in enumerate(rows)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        for r in range(n):
            if r != col and m[r][col] != 0:
                fac = m[r][col] / pv
                for c in range(col, n + 1):
                    m[r][c] -= fac * m[col][c]
    return tuple(m[i][n] / m[i][i] for i in range(n))


def _rank(vs, d):
    """Exact rank of the nonzero vectors vs (d columns) — incremental
    Gaussian reduction at pivot (lead) positions."""
    basis = []
    for v in vs:
        w = list(v)
        for b in basis:
            lead = next((j for j in range(d) if b[j] != 0), None)
            if lead is not None and w[lead] != 0:
                fac = w[lead] / b[lead]
                w = [w[j] - fac * b[j] for j in range(d)]
        if any(x != 0 for x in w):
            basis.append(w)
    return len(basis)


def feasible_d(cons, d):
    """Exact nonemptiness of {x in R^d : a.x <= b for all (a,b) in cons},
    for a BOUNDED system (box constraints included). Vertices of a
    nonempty bounded polyhedron exist and are feasible d-subset
    intersections with independent normals; constants (a = 0) with
    b < 0 kill feasibility directly."""
    kill = False
    for a, b in cons:
        if all(x == 0 for x in a):
            if b < 0:
                kill = True
                break
    if kill:
        return False
    cons = sorted(set((tuple(a), F(b)) for (a, b) in cons))
    for sub in combinations(cons, d):
        rows = [list(a) for (a, b) in sub]
        rhs = [b for (a, b) in sub]
        p = _solve(rows, rhs)
        if p is None:
            continue
        ok = True
        for a, b in cons:
            s = sum(a[j] * p[j] for j in range(d))
            if s > b:
                ok = False
                break
        if ok:
            return True
    return False


def dim_d(cons, d):
    """Exact dimension of {x in R^d : a.x <= b} for a NONEMPTY BOUNDED
    system (box constraints included); None if empty. Vertices =
    feasible d-subset intersections with independent normals;
    implicit equalities = constraints tight at ALL vertices; dim =
    d - rank(their normals). Zero-normal constraints carry no
    dimension and are skipped in the rank."""
    cons = sorted(set((tuple(a), F(b)) for (a, b) in cons))
    pts = []
    for sub in combinations(cons, d):
        rows = [list(a) for (a, b) in sub]
        rhs = [b for (a, b) in sub]
        p = _solve(rows, rhs)
        if p is None:
            continue
        ok = True
        for a, b in cons:
            s = sum(a[j] * p[j] for j in range(d))
            if s > b:
                ok = False
                break
        if ok:
            pts.append(p)
    if not pts:
        return None
    tight = []
    for a, b in cons:
        if all(x == 0 for x in a):
            continue
        lo = min(sum(a[j] * p[j] for j in range(d)) for p in pts)
        if lo == b:
            tight.append(a)
    return d - _rank(tight, d)


# ------------------------------------------------------------------
# (2) the reimplemented deep functions (hooks swapped, criteria == d)
# ------------------------------------------------------------------

def build_dadd_full_d(net):
    """Verbatim e3.build_dadd_full logic with feasible_d (d-generic)
    replacing rp.feasible2d. Feasibility per accumulated base."""
    d = net.sizes[0]
    H = len(net.layers) - 1
    bcons = rp.box_constraints(d)
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    frontier = {e2b.state_key(sigma1): (sigma1, [[]])}
    levels = []
    for h in range(1, H + 1):
        w_h = net.sizes[h]
        nxt = {}
        joints = set()
        trans = {}
        for key, (sigma, cons_list) in frontier.items():
            for bits in product((0, 1), repeat=w_h):
                new_cons = e2b.unit_cons_from_state(sigma, bits)
                feas = [base for base in cons_list
                        if feasible_d(base + new_cons + bcons, d)]
                if feas:
                    joints.add((key, bits))
                    sig2 = e2b.transition(net, h, sigma, bits)
                    k2 = e2b.state_key(sig2)
                    trans[(key, bits)] = k2
                    if k2 not in nxt:
                        nxt[k2] = (sig2, [])
                    for base in feas:
                        nxt[k2][1].append(base + new_cons)
        levels.append({
            "level": h,
            "states": set(frontier.keys()),
            "sigmas": {k: v[0] for k, v in frontier.items()},
            "joints": joints,
            "trans": trans,
        })
        frontier = nxt
    levels.append({
        "level": H + 1,
        "states": set(frontier.keys()),
        "sigmas": {k: v[0] for k, v in frontier.items()},
        "joints": set(),
        "trans": {},
    })
    return levels


def deep_path_data_d(net):
    """Verbatim e7.deep_path_data logic with dim_d replacing e4.dim2d."""
    d = net.sizes[0]
    bcons = rp.box_constraints(d)
    levels = build_dadd_full_d(net)
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    key1 = e2b.state_key(sigma1)
    n1 = net.sizes[1]
    n2 = net.sizes[2]
    dims1 = {}
    for s1 in product((0, 1), repeat=n1):
        cons1 = e2b.unit_cons_from_state(sigma1, s1) + bcons
        dims1[s1] = dim_d(cons1, d)
    paths = {}
    for s1 in product((0, 1), repeat=n1):
        if (key1, s1) not in levels[0]["trans"]:
            continue  # infeasible level-1 pattern
        k2 = levels[0]["trans"][(key1, s1)]
        sig2 = levels[1]["sigmas"][k2]
        cons1 = e2b.unit_cons_from_state(sigma1, s1) + bcons
        for t in product((0, 1), repeat=n2):
            if (k2, t) not in levels[1]["trans"]:
                continue  # infeasible level-2 bits at this state
            cons = cons1 + e2b.unit_cons_from_state(sig2, t)
            term = levels[1]["trans"][(k2, t)]
            paths[(s1, t)] = {"dim": dim_d(cons, d), "k2": k2,
                              "term": term}
    return {"levels": levels, "dims1": dims1, "paths": paths,
            "key1": key1}


def _full_dim_level2_states_d(pd, d):
    """e7.deep_full_dim_level2_states with the == d criterion."""
    key1 = pd["key1"]
    out = set()
    for (key, s1), k2 in pd["levels"][0]["trans"].items():
        if key == key1 and pd["dims1"][s1] == d:
            out.add(k2)
    return out


def structure_d(net):
    """Verbatim e15.structure logic with the FD criteria == d."""
    pd = deep_path_data_d(net)
    d = net.sizes[0]
    n1, n2 = net.sizes[1], net.sizes[2]
    dims1 = {s: pd["dims1"][s] for s in product((0, 1), repeat=n1)}
    paths = {}
    for (s, t), v in pd["paths"].items():
        paths[(s, t)] = v["dim"]
    fd = {(s, t) for (s, t) in paths
          if dims1[s] == d and paths[(s, t)] == d}
    terms = {(s, t): pd["paths"][(s, t)]["term"] for (s, t) in fd}
    return {"n1": n1, "n2": n2, "dims1": dims1, "paths": paths,
            "fd": fd, "terms": terms,
            "raw": len(set(pd["levels"][0]["trans"].values())),
            "fdk2": len(_full_dim_level2_states_d(pd, d)),
            "trans0": dict(pd["levels"][0]["trans"]),
            "key1": pd["key1"]}


def struct_key_d(st):
    """P.struct_key logic (exp-022 probe.py) verbatim, dimension-free
    (it reads only the structure dict)."""
    fd = sorted(st["fd"])
    idx = {p: i for i, p in enumerate(fd)}
    groups = {}
    for p in fd:
        tk = st["terms"][p]
        groups.setdefault(tk, set()).add(idx[p])
    part = tuple(sorted(tuple(sorted(g)) for g in groups.values()))
    return (
        tuple(sorted((str(s), str(st["dims1"][s])) for s in st["dims1"])),
        tuple(sorted((str(s), str(t), str(st["paths"][(s, t)]))
                     for (s, t) in st["paths"])),
        tuple(str(p) for p in fd),
        part,
    )
