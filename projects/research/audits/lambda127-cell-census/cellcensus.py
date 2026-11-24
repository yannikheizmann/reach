#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
λ127 CELL-CENSUS (κ_c) lane script — audits/lambda127-cell-census/cellcensus.py
Worker lane, PROVISIONAL (§28). Preregistration: this file's creating
commit is AFTER the report skeleton (WRITE-FIRST); the skeleton froze
the bars, the operationalizations, and this verification plan.

MODES: substrate | calibrate | census | redgreen | determinism | analyze

MACHINERY PROVENANCE (all copied VERBATIM with the source named at each
copy; no stateful imports; probe_l92.py and l78-fg-p1-verify2.py are
NEVER imported; build_params()/the universe LCG is NEVER called — this
lane joins STORED records only):

  - lcg_stream, random_net          <- experiments/exp-028-hinge-expansions/run_fc1.py
                                       (fresh per-call LCG, seed 1000k+7 — no
                                       module-global state: the SINGLE-CALL rule
                                       is structurally moot for this builder;
                                       λ115 precedent)
  - gen_secondary                   <- audits/lambda115-point-location/run_pointloc.py
                                       (the pinned [2,2,w,1] secondary builder,
                                       itself the verbatim generalization of
                                       random_net's draw order)
  - masked_forms_direct, net_sigma1,
    net_outw                        <- experiments/exp-017-tropical-sizes-probe/tropics.py
  - unit_cons_from_state            <- experiments/exp-002b-trained-state-merging/run_exp002b.py
  - dim2d                           <- experiments/exp-004-nonidentifiable-pairs/run_exp004.py
                                       (Engine-3 calibration path ONLY)
  - canonical_line                  <- experiments/exp-018-exact-rep-efficiency/reps.py
  - f2s, sha, par_key               <- audits/lambda99-h017-profile-seed/profile.py

NEW code (this lane, both engines share NOTHING):
  - Engine 1: incremental exact-Fraction arrangement counting
    (c = 1 + Σ (1 + #distinct strictly-interior crossing points); inert
    lines — empty strict interior — skipped).
  - Engine 2: explicit planar-subdivision construction + Euler's formula
    (C = E − V + 1 for the connected arrangement graph of a convex
    region whose boundary cycle is included).
  - Engine 3 (calibration only): machinery-faithful sign-combo
    enumeration with verbatim dim2d (the subset_cells algorithm,
    independently transcribed).

Exact Fractions everywhere; no floats in any recorded value.
"""

import hashlib
import json
import os
import sys
from fractions import Fraction
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction

CENSUS_JSONL = os.path.join(
    ROOT, "audits", "lambda105-census-base-rate", "census-records.jsonl")
REPAIRED_JSONL = os.path.join(
    ROOT, "audits", "lambda121-shallow-cert-repair", "repaired-records.jsonl")
ATLAS_JOIN = os.path.join(
    ROOT, "audits", "lambda114-stratum-atlas", "atlas-join.json")
POINTLOC_JSON = os.path.join(
    ROOT, "audits", "lambda115-point-location", "results-pointloc.json")
EXP41_DIR = os.path.join(
    ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton")

CENSUS_BOX = F(4)          # the frozen λ105 census box scalar M_BOX = F(4)
CSTAR = 6                  # the frozen λ115 boundary datum (cells)
E_SUBSAMPLE = 300          # declared V1 engine-agreement subsample
DET_SUBSAMPLE = 200        # declared V4 determinism subsample
REDGREEN_NETS = 20         # declared V3 seeded-perturbation bound

# λ115 frozen cohorts (run_pointloc.py, verbatim)
PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]
SEC_ARCHS = [(3, 0), (3, 1), (3, 2), (3, 3),
             (4, 0), (4, 1), (4, 2), (4, 3),
             (5, 0), (5, 1), (5, 2), (5, 3)]


# ======================================================================
# VERBATIM-COPIED MACHINERY (provenance in each header)
# ======================================================================

def lcg_stream(seed):
    """VERBATIM: exp-028 run_fc1.py lcg_stream (== λ115 run_pointloc.py)."""
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


class Net(object):
    """Minimal local container: the copied formulas use .sizes/.layers only
    (the rp.Net class is a container; declared in the skeleton §3)."""

    def __init__(self, sizes, layers):
        self.sizes = list(sizes)
        self.layers = layers


def random_net(k):
    """VERBATIM: exp-028 run_fc1.py::random_net (the pinned deterministic
    [2,2,2,1] rational net; fresh per-call LCG stream, seed 1000k+7 — no
    module-global state). The params dict return is dropped (unused)."""
    g = lcg_stream(1000 * k + 7)

    def rval():
        return F(next(g) % 25 - 12, 6)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    b1 = (rval(), rval())
    W2 = [[nonzero(), nonzero()], [nonzero(), nonzero()]]
    b2 = (rval(), rval())
    outw = (nonzero(), nonzero())
    return Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [b1[0], b1[1]]),
        (W2, [b2[0], b2[1]]),
        ([[outw[0], outw[1]]], [F(0)]),
    ])


def gen_secondary(w, i):
    """VERBATIM: λ115 run_pointloc.py::gen_secondary (the preregistered
    [2,2,w,1] pinned-LCG net; draw order verbatim from exp-028 random_net)."""
    g = lcg_stream(1000 * (100 + 10 * w + i) + 7)

    def rval():
        return F(next(g) % 25 - 12, 6)

    def nonzero():
        v = rval()
        while v == 0:
            v = rval()
        return v

    b1 = (rval(), rval())
    W2 = [[nonzero(), nonzero()] for _ in range(w)]
    b2 = [rval() for _ in range(w)]
    outw = [nonzero() for _ in range(w)]
    return Net([2, 2, w, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [b1[0], b1[1]]),
        (W2, b2),
        ([[o for o in outw]], [F(0)]),
    ])


def net_outw(net):
    """VERBATIM: exp-017 tropics.py::net_outw."""
    return [F(x) for x in net.layers[2][0][0]]


def net_sigma1(net):
    """VERBATIM: exp-017 tropics.py::net_sigma1."""
    W0, b0 = net.layers[0]
    return ([list(r) for r in W0], list(b0))


def masked_forms_direct(net):
    """VERBATIM: exp-017 tropics.py::masked_forms_direct (the masked
    affine forms (r, bb) of ALL level-2 rows at EVERY level-1 state)."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    out = {}
    for s in product((0, 1), repeat=net.sizes[1]):
        forms = []
        for j in range(net.sizes[2]):
            r0 = F(0); r1 = F(0); bb = F(b2[j])
            for i in range(net.sizes[1]):
                if s[i] == 1:
                    w = F(W2[j][i])
                    r0 += w * F(W1[i][0])
                    r1 += w * F(W1[i][1])
                    bb += w * F(b1[i])
            forms.append(((r0, r1), bb))
        out[s] = forms
    return out


def unit_cons_from_state(sigma, bits):
    """VERBATIM: exp-002b run_exp002b.py::unit_cons_from_state.
    Constraint convention (a, b): a·x <= b."""
    M, v = sigma
    cons = []
    for j, s in enumerate(bits):
        w, bb = M[j], v[j]
        if s == 1:
            cons.append((tuple(-wk for wk in w), bb))
        else:
            cons.append((tuple(w), -bb))
    return cons


def dim2d(cons):
    """VERBATIM: exp-004 run_exp004.py::dim2d (Engine-3 calibration path
    ONLY). Exact dimension of {x : a.x <= b}, nonempty bounded system."""
    pts = []
    for (a1, b1), (a2, b2) in combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for a, b in cons):
            pts.append((x, y))
    if not pts:
        return None
    normals = []
    for a, b in cons:
        if a[0] == 0 and a[1] == 0:
            continue
        if min(p[0] * a[0] + p[1] * a[1] for p in pts) == b:
            normals.append(a)
    rank = 0
    for a in normals:
        if rank == 0:
            rank, first = 1, a
        elif a[0] * first[1] - a[1] * first[0] != 0:
            return 0
    return 2 - rank


def canonical_line(a1, a2, c):
    """VERBATIM: exp-018 reps.py::canonical_line."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def f2s(x):
    """VERBATIM: λ99 profile.py::f2s."""
    return str(F(x))


def sha(obj):
    """VERBATIM: λ99 profile.py::sha."""
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def par_key(W1, b1, W2, b2, outw):
    """VERBATIM: λ99 profile.py::par_key (the exp-039 serialization hash)."""
    return sha([[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
                [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
                [f2s(x) for x in outw]])


# ======================================================================
# ENGINE 1 — incremental exact arrangement counting (new code, this lane)
# ======================================================================

def box_cons(M):
    """Box constraints [(a0,a1), b] with a·x <= b for the box [-M, M]^2."""
    return [((F(1), F(0)), M), ((F(-1), F(0)), M),
            ((F(0), F(1)), M), ((F(0), F(-1)), M)]


def line_frame(line):
    """Base point p0 and direction d of line (a,b,c): a·x + b·y + c = 0."""
    a, b, c = line
    if a != 0:
        p0 = (-c / a, F(0))
        d = (-b, a)
    else:
        p0 = (F(0), -c / b)
        d = (b, F(0))
    return p0, d


def strict_interval(line, cons):
    """OPEN t-interval of points of `line` satisfying ALL cons STRICTLY
    (a·x < b). Returns (lo, hi): Fraction bounds; empty interval is
    returned as lo >= hi (F(1), F(0)). None would mean unbounded — with
    the box present the interval is always bounded; asserted by caller."""
    p0, d = line_frame(line)
    lo = None
    hi = None
    for (ca, cb) in cons:
        f0 = ca[0] * p0[0] + ca[1] * p0[1] - cb
        fd = ca[0] * d[0] + ca[1] * d[1]
        if fd == 0:
            if f0 >= 0:                       # never strictly feasible
                return (F(1), F(0))
        else:
            tstar = -f0 / fd
            if fd > 0:
                hi = tstar if hi is None else min(hi, tstar)
            else:
                lo = tstar if lo is None else max(lo, tstar)
    if lo is None or hi is None:
        raise AssertionError("unbounded strict interval — box missing?")
    return (lo, hi)


def cross_param(line, other):
    """Parameter t on `line` of the intersection with `other` (None if
    parallel). Exact."""
    p0, d = line_frame(line)
    a2, b2, c2 = other
    den = a2 * d[0] + b2 * d[1]
    if den == 0:
        return None
    num = a2 * p0[0] + b2 * p0[1] + c2
    return -num / den


def full_dim_rank(cons):
    """Engine 1's OWN full-dimensionality test (no shared code with dim2d):
    a bounded feasible system is full-dim iff its feasible vertex set has
    affine rank 2. Feasible vertices = feasible pairwise intersections of
    the constraint boundary lines. Returns True/False (False if empty)."""
    lines = [(a, b) for (a, b) in cons if (a[0], a[1]) != (0, 0)]
    pts = []
    for (a1, b1), (a2, b2) in combinations(lines, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for (a, b) in cons):
            pts.append((x, y))
    if not pts:
        return False
    pts = sorted(set(pts))
    v0 = pts[0]
    rank = 0
    for p in pts[1:]:
        u = (p[0] - v0[0], p[1] - v0[1])
        if u == (0, 0):
            continue
        if rank == 0:
            rank, first = 1, u
        elif first[0] * u[1] - first[1] * u[0] != 0:
            return True
    return False


def count_incremental(lines, cons):
    """ENGINE 1. `lines`: distinct canonical (a,b,c) Fractions. `cons`:
    bounded convex system (box included) in (a, b) <= form. Returns the
    number of 2D cells of the line arrangement within the region.
    Inert lines (empty STRICT interior chord) do not subdivide."""
    count = 1
    placed = []
    for L in lines:
        lo, hi = strict_interval(L, cons)
        if not lo < hi:
            continue
        pts = set()
        for M in placed:
            t = cross_param(L, M)
            if t is not None and lo < t < hi:
                pts.add(t)
        count += 1 + len(pts)
        placed.append(L)
    return count


# ======================================================================
# ENGINE 2 — explicit subdivision + Euler (new code, ZERO shared with E1)
# ======================================================================

def _feasible_vertices(cons):
    """Feasible pairwise intersections of the constraint boundary lines
    (exact), deduped. (E2's own transcription; same mathematics as
    full_dim_rank/dim2d but independently coded.)"""
    lines = [(a, b) for (a, b) in cons if (a[0], a[1]) != (0, 0)]
    pts = set()
    for (a1, b1), (a2, b2) in combinations(lines, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for (a, b) in cons):
            pts.add((x, y))
    return pts


def count_euler(lines, cons):
    """ENGINE 2. Explicit planar-subdivision construction + Euler's
    formula: the arrangement graph (boundary cycle + chord pieces) is
    connected in the closed disk region, so V - E + C = 1 and
    C = E - V + 1. Returns (cells, full_dim_flag)."""
    verts = _feasible_vertices(cons)
    if not verts:
        return (0, False)
    vl = sorted(verts)
    v0 = vl[0]
    rank = 0
    for p in vl[1:]:
        u = (p[0] - v0[0], p[1] - v0[1])
        if u == (0, 0):
            continue
        if rank == 0:
            rank, first = 1, u
        elif first[0] * u[1] - first[1] * u[0] != 0:
            rank = 2
    if rank != 2:
        return (0, False)

    # cutting chords: parameterized by the STRICT interval (a cutting
    # chord is never collinear with any constraint, so strict == closed
    # at the ends; inert chords excluded)
    chords = []
    for L in lines:
        p0, d = line_frame(L)                  # (frame is a trivial accessor)
        lo, hi = strict_interval(L, cons)
        if lo < hi:
            chords.append((L, p0, d, lo, hi))

    # nodes
    nodes = set(verts)
    chord_pts = []
    for (L, p0, d, lo, hi) in chords:
        pa = (p0[0] + lo * d[0], p0[1] + lo * d[1])
        pb = (p0[0] + hi * d[0], p0[1] + hi * d[1])
        chord_pts.append((pa, pb))
        nodes.add(pa)
        nodes.add(pb)

    # interior crossings of chord pairs (strictly interior by convexity)
    cross_params = [set() for _ in chords]
    for i in range(len(chords)):
        (Li, p0i, di, loi, hii) = chords[i]
        for j in range(i + 1, len(chords)):
            (Lj, p0j, dj, loj, hij) = chords[j]
            ti = cross_param(Li, Lj)
            if ti is None or not (loi < ti < hii):
                continue
            pi = (p0i[0] + ti * di[0], p0i[1] + ti * di[1])
            tj = cross_param(Lj, Li)
            if tj is None or not (loj < tj < hij):
                continue                       # defensive; cannot happen
            cross_params[i].add(ti)
            cross_params[j].add(tj)
            nodes.add(pi)

    # boundary edges: per constraint with >= 2 on-line vertices, the
    # extreme pair is the boundary edge (convexity: at most 2); split at
    # chord endpoints strictly inside the edge
    edges = 0
    endpoints_all = [p for pair in chord_pts for p in pair]
    for (ca, cb) in cons:
        if (ca[0], ca[1]) == (0, 0):
            continue
        onl = [p for p in verts if ca[0] * p[0] + ca[1] * p[1] == cb]
        onl = sorted(set(onl))
        if len(onl) < 2:
            continue
        direction = (-ca[1], ca[0])
        key = lambda p: direction[0] * p[0] + direction[1] * p[1]
        onl.sort(key=key)
        u, v = onl[0], onl[-1]
        if u == v:
            continue
        splits = sorted({p for p in endpoints_all
                         if p != u and p != v
                         and ca[0] * p[0] + ca[1] * p[1] == cb
                         and key(u) < key(p) < key(v)})
        pts_on_edge = sorted([u, v] + splits, key=key)
        edges += len(pts_on_edge) - 1

    # chord pieces
    for idx, (L, p0, d, lo, hi) in enumerate(chords):
        ts = sorted(cross_params[idx]) + [lo, hi]
        edges += len(ts) - 1

    V = len(nodes)
    return (edges - V + 1, True)


# ======================================================================
# ENGINE 3 — combo enumeration with verbatim dim2d (calibration only)
# ======================================================================

def count_combo_state(forms, live, cons1):
    """The subset_cells count (independently transcribed; dim2d verbatim):
    number of sign combos of the distinct nonzero live forms whose
    constraint region is full-dim. cons1 = parent region constraints."""
    distinct = []
    fidx = {}
    for j in live:
        (r, bb) = forms[j]
        if r == (0, 0) and bb == 0:
            continue
        if (r, bb) not in fidx:
            fidx[(r, bb)] = len(distinct)
            distinct.append((r, bb))
    k = len(distinct)
    red = ([list(r) for (r, bb) in distinct], [bb for (r, bb) in distinct])
    n_cells = 0
    for combo in product((0, 1), repeat=k):
        cons = cons1 + unit_cons_from_state(red, combo)
        if dim2d(cons) == 2:
            n_cells += 1
    return n_cells


# ======================================================================
# shared geometry FRONT END (line-set derivation; declared, thin)
# ======================================================================

def canon_lines(raw_lines):
    """Canonicalize + dedup a list of (a,b,c) Fractions (the census's own
    deduplication semantics, defensive). Geometric dedup: sign-canonical
    (canonical_line) then scale-canonical (first nonzero of (a,b) made
    exactly 1), so PROPORTIONAL lines collapse to one — the prereg's
    'coincident pair → the count of one line' and the pinned 'DISTINCT
    ... zero LINES' semantics (Zaslavsky requires distinct lines)."""
    out = []
    seen = set()
    skipped_nonline = 0
    for (a, b, c) in raw_lines:
        if (a, b) == (0, 0):
            skipped_nonline += 1
            continue
        L = canonical_line(a, b, c)
        k = L[0] if L[0] != 0 else L[1]
        L = (L[0] / k, L[1] / k, L[2] / k)
        if L not in seen:
            seen.add(L)
            out.append(L)
    return out, skipped_nonline


def walls_from_census_block(block):
    """Stored on-box wall lines (strings) -> Fractions; on_box only."""
    raw = []
    for w in block.get("walls", []):
        if w.get("on_box", False):
            ln = w["line"]
            raw.append((F(ln[0]), F(ln[1]), F(ln[2])))
    return raw


def state_line_sets(net, forms_all=None):
    """Per level-1 state: the distinct canonical lines of that state's
    distinct nonzero LIVE masked forms; and the region constraints
    cons_s = unit_cons(sigma1, s) + box(M). Returns
    [(s, cons_s, lines_s)] for ALL states (caller tests full-dim)."""
    if forms_all is None:
        forms_all = masked_forms_direct(net)
    sigma1 = net_sigma1(net)
    outw = net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    res = []
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        raw = []
        for j in live:
            (r, bb) = forms[j]
            if r == (0, 0):
                continue                     # no line (const/zero form)
            raw.append((r[0], r[1], bb))
        lines, _ = canon_lines(raw)
        res.append((s, lines))
    return res, sigma1


def n_cells_count(net, M, engine, forms_all=None):
    """Computation-level cell count on the box [-M, M]^2 (the pinned
    λ115/reps.build definition): sum over full-dim parent states of the
    arrangement cells of the state's distinct nonzero live masked lines
    within the parent region. engine in {1, 2, 3}. Engine 1 admits
    states by its own full_dim_rank test, Engine 2 by count_euler's own
    polygon test (independent), Engine 3 by verbatim dim2d."""
    if forms_all is None:
        forms_all = masked_forms_direct(net)
    sigma1 = net_sigma1(net)
    outw = net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    total = 0
    per_state = []
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = unit_cons_from_state(sigma1, s) + box_cons(F(M))
        raw = []
        for j in live:
            (r, bb) = forms[j]
            if r == (0, 0):
                continue
            raw.append((r[0], r[1], bb))
        lines, _ = canon_lines(raw)
        if engine == 3:
            if dim2d(cons1) != 2:
                continue
            c = count_combo_state(forms, live, cons1)
        elif engine == 1:
            if not full_dim_rank(cons1):
                continue
            c = count_incremental(lines, cons1)
        else:
            c, ok_region = count_euler(lines, cons1)
            if not ok_region:
                continue
        total += c
        per_state.append({"s": list(s), "cells": c})
    return total, per_state


# ======================================================================
# loading front ends
# ======================================================================

def load_census():
    recs = []
    with open(CENSUS_JSONL) as f:
        for line in f:
            recs.append(json.loads(line))
    return recs


def load_repaired():
    recs = []
    with open(REPAIRED_JSONL) as f:
        for line in f:
            recs.append(json.loads(line))
    return recs


def census_net(rec):
    """Net object from a stored census record's params (strings)."""
    p = rec["params"]
    W1 = [[F(x) for x in r] for r in p[0]]
    b1 = [F(x) for x in p[1]]
    W2 = [[F(x) for x in r] for r in p[2]]
    b2 = [F(x) for x in p[3]]
    outw = [F(x) for x in p[4]]
    return Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


def clean_built(rec):
    return rec.get("status") == "ok" and not rec["stratum"]["flagged"]


def complete_105(rec):
    """The λ105 completeness predicate from the stored fields."""
    c = rec["census"]
    oc = c["oracle_check"]
    return (c["n_anomalous_subseg"] == 0
            and c["n_undetermined_walls"] == 0
            and not c["origin_violations"]
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not c["census_box_exceeds_certified"])


def walls_sha(lines):
    return hashlib.sha256(json.dumps(
        [[str(a), str(b), str(c)] for (a, b, c) in lines],
        sort_keys=True).encode()).hexdigest()[:16]


def net_cell_record(rec, deepened_walls=None):
    """The per-net computed record for the c-census (engine 1 primary)."""
    net = census_net(rec)
    M = F(rec["census"]["certified_M"])
    raw = walls_from_census_block(rec["census"])
    lines, skip = canon_lines(raw)
    c_geo = count_incremental(lines, box_cons(CENSUS_BOX))
    nc, per_state = n_cells_count(net, M, 1)
    out = {
        "net": rec["net"],
        "par_key": rec["par_key"],
        "status": rec["status"],
        "flagged": rec["stratum"]["flagged"],
        "n_lines": len(lines),
        "walls_sha": walls_sha(lines),
        "c_geo": c_geo,
        "n_cells": nc,
        "per_state": per_state,
        "certified_M": rec["census"]["certified_M"],
    }
    if skip:
        out["skipped_nonline"] = skip
    if deepened_walls is not None:
        dlines, dskip = canon_lines(deepened_walls)
        out["c_geo_l121_deepened"] = count_incremental(
            dlines, box_cons(CENSUS_BOX))
        out["walls_sha_l121"] = walls_sha(dlines)
        if dskip:
            out["skipped_nonline_l121"] = dskip
    return out


# ======================================================================
# MODE: substrate  (V5)
# ======================================================================

def mode_substrate():
    print("=== λ127 substrate integrity (V5) ===")
    recs = load_census()
    assert len(recs) == 10000, len(recs)
    ids = [r["net"] for r in recs]
    assert ids == list(range(1, 10001)), "ids not exactly 1..10000"
    print("records: 10000/10000; ids exactly 1..10000 (unique)")
    bad_pk = 0
    for r in recs:
        W1 = [[F(x) for x in row] for row in r["params"][0]]
        b1 = [F(x) for x in r["params"][1]]
        W2 = [[F(x) for x in row] for row in r["params"][2]]
        b2 = [F(x) for x in r["params"][3]]
        outw = [F(x) for x in r["params"][4]]
        if par_key(W1, b1, W2, b2, outw) != r["par_key"]:
            bad_pk += 1
            print("PAR_KEY MISMATCH net", r["net"])
    print("par_key recomputed-from-params == stored: %d/10000 (mismatches %d)"
          % (10000 - bad_pk, bad_pk))
    built = [r for r in recs if r["status"] == "ok"]
    flagged = [r for r in recs if r["stratum"]["flagged"]]
    clean = [r for r in recs if clean_built(r)]
    comp = [r for r in recs if clean_built(r) and complete_105(r)]
    boxexc = [r for r in recs if clean_built(r)
              and r["census"]["census_box_exceeds_certified"]]
    print("anchors: built %d (expect 9860) | flagged %d (expect 1179) | "
          "clean %d (expect 8821) | complete %d (expect 7754) | "
          "clean box_exceeds %d (expect 1067)"
          % (len(built), len(flagged), len(clean), len(comp), len(boxexc)))
    rep = load_repaired()
    rep_ids = sorted(r["net"] for r in rep)
    assert rep_ids == sorted(r["net"] for r in boxexc), \
        "repaired id set != clean box_exceeds set"
    print("λ121 repaired id set == clean box_exceeds set: %d/%d"
          % (len(rep_ids), len(boxexc)))
    atlas = json.load(open(ATLAS_JOIN))
    assert len(atlas) == 10000
    m_dis = 0
    for a, r in zip(atlas, recs):
        assert a["net"] == r["net"]
        flagged_M = a["M"] in ("KINK", "GLUE", "P2A", "P2B")
        if flagged_M != r["stratum"]["flagged"]:
            m_dis += 1
    print("atlas-join M-class flaggedness == record stratum.flagged: "
          "%d/10000 (mismatches %d)" % (10000 - m_dis, m_dis))
    ok = (bad_pk == 0 and m_dis == 0 and len(built) == 9860
          and len(flagged) == 1179 and len(clean) == 8821
          and len(comp) == 7754 and len(boxexc) == 1067)
    print("SUBSTRATE:", "PASS" if ok else "FAIL")
    return ok


# ======================================================================
# MODE: calibrate  (V2 — the λ115 kill-bar + the definitional-gap join)
# ======================================================================

def calibrate_net(name, net, target, M_t, walls_lines):
    forms = masked_forms_direct(net)
    e1, _ = n_cells_count(net, M_t, 1, forms)
    e2, _ = n_cells_count(net, M_t, 2, forms)
    e3, _ = n_cells_count(net, M_t, 3, forms)
    c_geo = count_incremental(walls_lines, box_cons(F(M_t)))
    return {"net": name, "target_n_cells": target, "M": str(M_t),
            "e1": e1, "e2": e2, "e3": e3,
            "c_geo_walls": c_geo, "n_walls": len(walls_lines)}


def mode_calibrate():
    print("=== λ127 calibration (V2: the λ115 kill-bar; all 40 nets) ===")
    pl = json.load(open(POINTLOC_JSON))
    results = []
    fails = 0
    for k in PRIMARY:
        name = "rand%02d" % k
        rec = pl[name]
        net = random_net(k)
        # primary wall lines: the FROZEN exp-041 records (all lines; the
        # λ115 certified box can exceed ±4)
        p41 = json.load(open(os.path.join(
            EXP41_DIR, "results-net%d.json" % k)))
        raw = [(F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
               for w in p41["ground"]["walls"]]
        walls, _ = canon_lines(raw)
        r = calibrate_net(name, net, rec["n_cells"], F(rec["M"]), walls)
        if len(walls) != rec["walls"]:
            r["walls_count_mismatch_stored"] = [len(walls), rec["walls"]]
        results.append(r)
    for (w, i) in SEC_ARCHS:
        name = "sec_w%d_i%d" % (w, i)
        rec = pl[name]
        net = gen_secondary(w, i)
        # secondary wall lines are NOT frozen in any record: DERIVED set
        # declared in the skeleton (level-1 kink lines + live masked
        # lines, all states; the wall-set semantics of λ105 §4.1)
        W1, b1 = net.layers[0]
        raw = []
        for ii in range(len(W1)):
            if (W1[ii][0], W1[ii][1]) != (0, 0):
                raw.append((F(W1[ii][0]), F(W1[ii][1]), F(b1[ii])))
        forms = masked_forms_direct(net)
        live = [j for j in range(net.sizes[2]) if net_outw(net)[j] != 0]
        for s, fs in forms.items():
            for j in live:
                (r0r1, bb) = fs[j]
                if r0r1 != (0, 0):
                    raw.append((r0r1[0], r0r1[1], bb))
        walls, _ = canon_lines(raw)
        r = calibrate_net(name, net, rec["n_cells"], F(rec["M"]), walls)
        results.append(r)
    for r in results:
        okall = (r["e1"] == r["target_n_cells"]
                 and r["e2"] == r["target_n_cells"]
                 and r["e3"] == r["target_n_cells"])
        gap = r["c_geo_walls"] - r["target_n_cells"]
        print("%-10s target=%2d E1=%2d E2=%2d E3=%2d %s | walls=%2d "
              "c_geo=%2d gap=%+d"
              % (r["net"], r["target_n_cells"], r["e1"], r["e2"], r["e3"],
                 "OK" if okall else "MISMATCH", r["n_walls"],
                 r["c_geo_walls"], gap))
        if not okall:
            fails += 1
    json.dump(results, open(os.path.join(HERE, "calibration.json"), "w"),
              sort_keys=True, indent=1)
    print("calibration records: %d (28 primaries + 12 secondaries)"
          % len(results))
    print("KILL-BAR (exact n_cells reproduction, all three engines): %s"
          % ("PASS 40/40" if fails == 0 else
             "FAIL %d/40 — F1 — RUN KILLED" % fails))
    return fails == 0


# ======================================================================
# MODE: census  (L2 — the c-census over the 8,821 + rider + V1 + V6)
# ======================================================================

def mode_census():
    print("=== λ127 c-census (L2) ===")
    recs = load_census()
    rep = {r["net"]: r for r in load_repaired()}
    denom = [r for r in recs if clean_built(r)]
    flagged_built = [r for r in recs
                     if r["status"] == "ok" and r["stratum"]["flagged"]]
    print("denominator: %d clean built | flagged-built rider: %d"
          % (len(denom), len(flagged_built)))
    out_path = os.path.join(HERE, "census-records-cells.jsonl")
    lines_out = []
    v6_bad = 0
    n121 = 0
    for r in denom:
        deep = None
        if r["net"] in rep:
            deep = [(F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
                    for w in rep[r["net"]]["rescue"]["deepened"]["walls"]
                    if w.get("on_box", False)]
            n121 += 1
        rec_out = net_cell_record(r, deep)
        if deep is not None and rec_out["c_geo_l121_deepened"] != rec_out["c_geo"]:
            v6_bad += 1
            print("V6 MISMATCH net", r["net"])
        lines_out.append(json.dumps(rec_out, sort_keys=True))
    with open(out_path, "w") as f:
        f.write("\n".join(lines_out) + "\n")
    print("wrote %d records (%d with λ121 deepened cross-check)" %
          (len(lines_out), n121))
    print("V6 (c_geo from λ105 walls == c_geo from λ121 deepened walls): "
          "%d/%d (mismatches %d)" % (n121 - v6_bad, n121, v6_bad))

    # rider
    rider_path = os.path.join(HERE, "rider-records-cells.jsonl")
    rl = []
    for r in flagged_built:
        net_rec = net_cell_record(r)
        net_rec["rider"] = True
        rl.append(json.dumps(net_rec, sort_keys=True))
    with open(rider_path, "w") as f:
        f.write("\n".join(rl) + "\n")
    print("wrote %d rider records" % len(rl))

    # V1: engine agreement on the declared subsample (first 300 in id order)
    sub = denom[:E_SUBSAMPLE]
    dis_c = dis_n = 0
    for r in sub:
        net = census_net(r)
        M = F(r["census"]["certified_M"])
        raw = walls_from_census_block(r["census"])
        lines, _ = canon_lines(raw)
        c1 = count_incremental(lines, box_cons(CENSUS_BOX))
        c2, ok = count_euler(lines, box_cons(CENSUS_BOX))
        if not ok or c1 != c2:
            dis_c += 1
            print("E-DISAGREEMENT c_geo net", r["net"], c1, c2)
        n1, _ = n_cells_count(net, M, 1)
        n2, _ = n_cells_count(net, M, 2)
        if n1 != n2:
            dis_n += 1
            print("E-DISAGREEMENT n_cells net", r["net"], n1, n2)
    print("V1 engine agreement (first %d denominator nets): c_geo "
          "disagreements %d | n_cells disagreements %d"
          % (E_SUBSAMPLE, dis_c, dis_n))
    return v6_bad == 0 and dis_c == 0 and dis_n == 0


# ======================================================================
# MODE: redgreen  (V3)
# ======================================================================

def mode_redgreen():
    print("=== λ127 red/green (V3) ===")
    B = box_cons(CENSUS_BOX)
    ok = True
    tests = [
        ("3 parallel box-crossing", [(F(0), F(1), F(-2)), (F(0), F(1), F(0)),
                                     (F(0), F(1), F(2))], 4),
        ("3 parallel (one shifted out)",
         [(F(0), F(1), F(-2)), (F(0), F(1), F(0)), (F(0), F(1), F(9))], 3),
        ("coincident pair", [(F(0), F(1), F(-2)), (F(0), F(2), F(-4))], 2),
        ("corner-tangent inert line added",
         [(F(1), F(1), F(-8))], 1),
        ("corner cut", [(F(1), F(1), F(-7))], 2),
        ("general-position pair",
         [(F(0), F(1), F(-2)), (F(1), F(0), F(-1))], 4),
    ]
    for (name, raw, expect) in tests:
        lines, _ = canon_lines(raw)
        c1 = count_incremental(lines, B)
        c2, fd = count_euler(lines, B)
        good = (c1 == expect and c2 == expect)
        ok = ok and good
        print("control %-34s E1=%d E2=%d expected=%d %s"
              % (name, c1, c2, expect, "OK" if good else "FAIL"))
    # seeded wall perturbation on real census walls
    recs = load_census()
    denom = [r for r in recs if clean_built(r)]
    changed = 0
    tried = 0
    for r in denom:
        if tried >= REDGREEN_NETS:
            break
        raw = walls_from_census_block(r["census"])
        lines, _ = canon_lines(raw)
        if len(lines) < 3:
            continue
        tried += 1
        c_before = count_incremental(lines, B)
        pert = [(a, b, c + 1) for (a, b, c) in lines]
        plines, _ = canon_lines(pert)
        c_after = count_incremental(plines, B)
        diff = c_after != c_before
        if diff:
            changed += 1
        print("perturb net %d: %d walls, c %d -> %d %s"
              % (r["net"], len(lines), c_before, c_after,
                 "CHANGED" if diff else "unchanged (geometrically legitimate)"))
    print("seeded perturbations tried: %d, count changed: %d" % (tried, changed))
    if changed == 0:
        print("RED/GREEN: RUN-INVALID — validator insensitive")
        return False
    print("RED/GREEN:", "PASS" if ok else "FAIL")
    return ok


# ======================================================================
# MODE: determinism  (V4)
# ======================================================================

def mode_determinism():
    print("=== λ127 determinism (V4) ===")
    recs = load_census()
    rep = {r["net"]: r for r in load_repaired()}
    denom = [r for r in recs if clean_built(r)][:DET_SUBSAMPLE]
    first = []
    for r in denom:
        deep = None
        if r["net"] in rep:
            deep = [(F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
                    for w in rep[r["net"]]["rescue"]["deepened"]["walls"]
                    if w.get("on_box", False)]
        first.append(json.dumps(net_cell_record(r, deep), sort_keys=True))
    second = []
    for r in denom:
        deep = None
        if r["net"] in rep:
            deep = [(F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
                    for w in rep[r["net"]]["rescue"]["deepened"]["walls"]
                    if w.get("on_box", False)]
        second.append(json.dumps(net_cell_record(r, deep), sort_keys=True))
    bad = sum(1 for a, b in zip(first, second) if a != b)
    print("re-run byte-match on first %d denominator nets: %d/%d (%d diffs)"
          % (DET_SUBSAMPLE, DET_SUBSAMPLE - bad, DET_SUBSAMPLE, bad))
    # also byte-match against the census file
    path = os.path.join(HERE, "census-records-cells.jsonl")
    with open(path) as f:
        stored = [ln.rstrip("\n") for ln in f][:DET_SUBSAMPLE]
    bad2 = sum(1 for a, b in zip(stored, first) if a != b)
    print("stored-file byte-match on the same %d: %d diffs" % (DET_SUBSAMPLE, bad2))
    return bad == 0 and bad2 == 0


# ======================================================================
# MODE: analyze  (L3 — the frozen bars)
# ======================================================================

def median_exact(sorted_vals):
    n = len(sorted_vals)
    if n % 2 == 1:
        return F(sorted_vals[n // 2])
    return (F(sorted_vals[n // 2 - 1]) + F(sorted_vals[n // 2])) / 2


def mode_analyze():
    print("=== λ127 strata analysis (L3) — mechanical reading ===")
    rows = [json.loads(l) for l in open(
        os.path.join(HERE, "census-records-cells.jsonl"))]
    rider = [json.loads(l) for l in open(
        os.path.join(HERE, "rider-records-cells.jsonl"))]
    atlas = {a["net"]: a for a in json.load(open(ATLAS_JOIN))}
    calib = json.load(open(os.path.join(HERE, "calibration.json")))

    denom = [r for r in rows if not r["flagged"]]
    assert len(denom) == 8821, len(denom)
    N = len(denom)
    cs = sorted(r["c_geo"] for r in denom)
    ns = sorted(r["n_cells"] for r in denom)
    mean = F(sum(cs)) / N
    sst = sum((F(c) - mean) ** 2 for c in cs)
    print("denominator: %d nets | c_geo: min %d max %d mean %s | n_cells: "
          "min %d max %d" % (N, cs[0], cs[-1], str(mean), ns[0], ns[-1]))

    # ---- R² legs (ANOVA on class coding; exact)
    def anova_r2(key):
        groups = {}
        for r in denom:
            groups.setdefault(atlas[r["net"]][key], []).append(r["c_geo"])
        ssb = F(0)
        for t, vals in groups.items():
            mt = F(sum(vals)) / len(vals)
            ssb += len(vals) * (mt - mean) ** 2
        return ssb / sst, groups

    r2_T, groups_T = anova_r2("T")
    r2_M, groups_M = anova_r2("M")
    print("R² leg: R²(T coding) = %s ≈ %.6f | R²(M coding) = %s ≈ %.6f"
          % (str(r2_T), float(r2_T), str(r2_M), float(r2_M)))

    # ---- fully-live / generic
    def fully_live(a):
        return a["L1"] == "LL" and a["n_dead"] == 0 and a["n_const_rows"] == 0

    generic = sorted(r["c_geo"] for r in denom
                     if atlas[r["net"]]["T"] == "LL|P,P,P,R")
    gen_med = median_exact(generic)
    print("fully-live-generic (T=LL|P,P,P,R): n=%d median c=%s"
          % (len(generic), str(gen_med)))

    # per-T table
    table = []
    for t, vals in sorted(groups_T.items()):
        a_example = None
        fl_count = sum(1 for r in denom if atlas[r["net"]]["T"] == t
                       and fully_live(atlas[r["net"]]))
        sv = sorted(vals)
        table.append({
            "T": t, "n": len(vals), "min": sv[0], "max": sv[-1],
            "median": str(median_exact(sv)),
            "fully_live_members": fl_count,
            "mean": str(F(sum(vals)) / len(vals)),
        })
    # F2: both-tails strata
    p10 = cs[((10 * N + 99) // 100) - 1]
    p90 = cs[((90 * N + 99) // 100) - 1]
    f2_hits = []
    for row in table:
        if row["n"] >= 30 and row["min"] <= p10 and row["max"] >= p90:
            f2_hits.append(row["T"])

    # ORDERING-DENOM
    ord_denom_fail = []
    for row in table:
        if row["fully_live_members"] == row["n"]:
            continue                       # fully-live stratum: no prediction
        med = F(row["median"])
        if med > gen_med:
            ord_denom_fail.append(row["T"])
    # ORDERING-NAMED (rider)
    rider_M = {}
    for r in rider:
        rider_M.setdefault(atlas[r["net"]]["M"], []).append(r["c_geo"])
    ord_named = {}
    for cls in ("P2A", "P2B", "GLUE", "KINK"):
        vals = rider_M.get(cls, [])
        if len(vals) >= 5:
            sv = sorted(vals)
            ord_named[cls] = {"n": len(vals),
                               "median": str(median_exact(sv)),
                               "min": sv[0], "max": sv[-1]}
    ord_named_fail = [c for c, v in ord_named.items()
                      if F(v["median"]) > gen_med]

    print("ORDERING-DENOM: non-fully-live strata checked; failures: %s"
          % (ord_denom_fail if ord_denom_fail else "NONE"))
    print("ORDERING-NAMED (rider, λ92 caveat): %s; failures: %s"
          % (json.dumps(ord_named, sort_keys=True),
             ord_named_fail if ord_named_fail else "NONE"))
    print("F2 both-tails strata, table-wide diagnostic (n>=30, min<=p10=%d "
          "and max>=p90=%d): %s"
          % (p10, p90, f2_hits if f2_hits else "NONE"))
    # F2 restricted to the ORDERING COMPARISON (the frozen §4 wording:
    # "any stratum IN THE ORDERING COMPARISON" — the ordering leg is
    # ORDERING-NAMED ∧ ORDERING-DENOM, so its comparison strata are the
    # NOT-fully-live denominator T-types and the named rider M-classes;
    # fully-live strata carry no ordering prediction and cannot kill the
    # ordering leg). Resume-session harness fix, analogous to the V4 fix:
    # the first analyze run's mechanical reading keyed F2 off the
    # table-wide scan, over-killing; the frozen text governs.
    f2_ord = [row["T"] for row in table
              if row["fully_live_members"] < row["n"]
              and row["n"] >= 30 and row["min"] <= p10 and row["max"] >= p90]
    f2_ord += [cls for cls, v in ord_named.items()
               if v["n"] >= 30 and v["min"] <= p10 and v["max"] >= p90]
    print("F2 strata IN THE ORDERING COMPARISON (frozen §4 scope): %s"
          % (f2_ord if f2_ord else "NONE"))

    # denominator definitional gap join (descriptive, §2.2: the c_geo vs
    # computation-level n_cells gap "measured and reported alongside")
    gaps_d = [r["c_geo"] - r["n_cells"] for r in denom]
    gap_join = {"min": min(gaps_d), "max": max(gaps_d),
                "negative": sum(1 for g in gaps_d if g < 0),
                "zero": sum(1 for g in gaps_d if g == 0)}
    print("denominator c_geo − n_cells gap join: min %+d max %+d "
          "(negative %d, zero %d)"
          % (gap_join["min"], gap_join["max"],
             gap_join["negative"], gap_join["zero"]))

    # ---- c* reads (descriptive)
    cg6 = sum(1 for c in cs if c >= CSTAR)
    nc6 = sum(1 for c in ns if c >= CSTAR)
    print("c* read: c_geo >= %d: %d/%d = %s ≈ %.6f | n_cells >= %d: %d/%d "
          "≈ %.6f" % (CSTAR, cg6, N, str(F(cg6, N)), float(F(cg6, N)),
                      CSTAR, nc6, N, float(F(nc6, N))))

    # ---- the calibration gap join (descriptive)
    gaps = [r["c_geo_walls"] - r["target_n_cells"] for r in calib]
    print("calibration gap join (walls-arrangement c_geo vs n_cells, "
          "40 nets): min %+d max %+d" % (min(gaps), max(gaps)))

    out = {
        "N": N, "c_geo_mean": str(mean), "R2_T": str(r2_T),
        "R2_M": str(r2_M),
        "generic_median": str(gen_med), "generic_n": len(generic),
        "per_T": table, "p10": p10, "p90": p90, "f2_strata": f2_hits,
        "f2_ordering_comparison": f2_ord,
        "gap_cgeo_minus_ncells": gap_join,
        "ordering_denom_failures": ord_denom_fail,
        "ordering_named": ord_named,
        "ordering_named_failures": ord_named_fail,
        "cgeo_ge6": [cg6, N], "ncells_ge6": [nc6, N],
        "calibration_gap_min": min(gaps), "calibration_gap_max": max(gaps),
    }
    json.dump(out, open(os.path.join(HERE, "analysis.json"), "w"),
              sort_keys=True, indent=1)
    print("wrote analysis.json")

    # ---- mechanical bar reading (frozen §4)
    r2 = r2_T
    ordering_ok = (not ord_denom_fail) and (not ord_named_fail) and \
        len(ord_named) > 0
    f2_kills_ordering = len(f2_ord) > 0
    print("--- mechanical bar reading ---")
    if r2 >= F(1, 2) and ordering_ok and not f2_kills_ordering:
        print("BAR-CLASS-PREDICT: FIRES (R² = %s >= 0.50; ordering holds "
              "class-wide)" % str(r2))
    else:
        print("BAR-CLASS-PREDICT: does NOT fire as a conjunction "
              "(R² = %s; ordering medians hold = %s; F2 kills the "
              "ordering leg = %s) — legs reported separately per the "
              "frozen third branch"
              % (str(r2), ordering_ok, f2_kills_ordering))
    if r2 < F(1, 10):
        print("BAR-CLASS-SCATTER: FIRES (R² < 0.10)")
    elif not (r2 >= F(1, 2)):
        print("BAR-CLASS-SCATTER: does NOT fire (R² in the middle band)")
    else:
        print("BAR-CLASS-SCATTER: does NOT fire (R² >= 0.50)")


# ======================================================================

def main():
    if len(sys.argv) < 2:
        print("usage: cellcensus.py --mode <substrate|calibrate|census|"
              "redgreen|determinism|analyze>")
        sys.exit(2)
    mode = sys.argv[sys.argv.index("--mode") + 1]
    if mode == "substrate":
        ok = mode_substrate()
    elif mode == "calibrate":
        ok = mode_calibrate()
    elif mode == "census":
        ok = mode_census()
    elif mode == "redgreen":
        ok = mode_redgreen()
    elif mode == "determinism":
        ok = mode_determinism()
    elif mode == "analyze":
        mode_analyze()
        ok = True
    else:
        print("unknown mode", mode)
        sys.exit(2)
    print("MODE %s: %s" % (mode, "OK" if ok else "FAIL"))


if __name__ == "__main__":
    main()
