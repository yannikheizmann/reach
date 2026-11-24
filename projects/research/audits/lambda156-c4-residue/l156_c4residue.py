#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ156 — C-6 C4-RESIDUE: the 64-net exception anatomy (the geometry of
λ149's load-bearing cell; the ±2/±4 asymmetry mechanism + the
verdict-protecting instrument check).

PREREGISTRATION: report.md in this directory (frozen at commit
041448d, BEFORE any implementation or run).  Bars VERBATIM (register
l.148); the criterion frozen BOTH WAYS at L0 (READING-A open-box = the
erratum-coherent bar reading; READING-B closed-box strict, co-reported;
the T1/T2/C structural pre-analysis; the divergence protocol; the
10-net stride-7 F1 audit subsample; the 10-net positive control) live
there and are binding on this code.

MACHINERY PROVENANCE (copied 2026-11-22, this lane; every copy
byte-verified against its emission source AND against λ149's own
copies — chain closure — at pins time via ast source-segment
comparison; a mismatch aborts the lane):

  COPIED VERBATIM from audits/lambda105-census-base-rate/
  base_rate_census.py (the frozen census):
    - state_masked_forms     ~ l.121-133
    - f2s                    ~ l.176-177
    - canonical_line         ~ l.192-196
    - clip_interval          ~ l.199-209
    - seg_of_line            ~ l.212-234
    - flats_of               ~ l.258-282 (the frozen concurrence
                              census; M_BOX = 4)
    - universe_net           ~ l.308-317 (record-params -> Net)
    - origin_lines           ~ l.336-351
    - the _load loader idiom ~ l.287-298 (fc1 -> reps; main-guard
                              verified)

  COPIED VERBATIM from audits/lambda138-exp042-trueclasses/
  l138_l2_strata.py (the exact flat-cell analysis):
    - boundary_xs            ~ l.67-90
    - grad_exact             ~ l.93-109
    - flat_cells             ~ l.112-143

  COPIED VERBATIM from audits/lambda137-sheaf-prev/l137_sheaf.py
  (the λ134 kv_probe lineage):
    - _gcd3                  ~ l.175-181
    - norm_line              ~ l.184-195
    - state_masked_forms_gen ~ l.200-215
    - origin_lines_gen       ~ l.218-235
    - parse_params           ~ l.464-468

NEVER IMPORTED: probe_l92.py, l78-fg-p1-verify2.py (stateful
module-level execution).  Frozen JSONs are read-only.

THIS LANE'S OWN CODE (clearly separated below, documented as such):
the geometric slab-cell enumerator (mirrors the verbatim decomposition
loop-for-loop but tracks explicit bound-lines/vertices instead of
deduping by pattern), the exact interval-arithmetic position tests vs
the ±2 box, the exact segment-segment/point-box squared-distance
machinery, and the anatomy assembler.  The flat DECISION is always
the machinery's (pattern in the verbatim flat_cells output); the
independence this lane contributes is the geometric LOCATION — the
question the cc(±2) column never asked.

EXACTNESS (F2): fractions.Fraction in EVERY decision path — patterns,
categories, interval endpoints, squared distances, coordinates, counts,
bar comparisons.  Floats appear ONLY in timing records and declared
display descriptives.  Distances are recorded as exact SQUARED
distances (the distance itself may be irrational; its square is always
rational and is the recorded exact object).

UNIVERSE INDEXING: census records carry params, so build_params() is
NEVER called (the SINGLE-CALL rule vacuously satisfied, the λ134
declared precedent).
"""

import ast
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations
from itertools import product as _product

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate")
L134 = os.path.join(ROOT, "audits", "lambda134-wallkey-kv")
L137 = os.path.join(ROOT, "audits", "lambda137-sheaf-prev")
L138 = os.path.join(ROOT, "audits", "lambda138-exp042-trueclasses")
L149 = os.path.join(ROOT, "audits", "lambda149-tri-notion")
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

CENSUS = os.path.join(L105, "census-records.jsonl")
L137_CENSUS = os.path.join(L137, "l137-built-census.jsonl")
L149_L1 = os.path.join(L149, "l149-l1-join.jsonl")
L149_L2 = os.path.join(L149, "l149-l2-cells.jsonl")
L149_L3 = os.path.join(L149, "l149-l3-table.json")
L149_L3V = os.path.join(L149, "l149-l3-verify.json")

M_BOX = F(4)          # the census box [-4,4]^2 (base_rate_census l.87)
BOX2 = F(2)           # the ±2 box (the frozen trained-side notion box)

# ============ COPIED VERBATIM (provenance in the module docstring) ====

def state_masked_forms(W1, b1, W2, b2, s):
    """profile.py l.154-169, verbatim (probe_l92 l.494-502)."""
    fs = []
    for j in range(2):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for ii in range(2):
            if s[ii] == 1:
                w = F(W2[j][ii])
                r0 += w * F(W1[ii][0])
                r1 += w * F(W1[ii][1])
                bb += w * F(b1[ii])
        fs.append((r0, r1, bb))
    return fs


def f2s(x):
    return str(F(x))


def canonical_line(a1, a2, c):
    """reps.py l.96-101, verbatim."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def clip_interval(alpha, beta, lo, hi):
    """run_fg2.py l.124-134, verbatim."""
    if alpha == 0:
        if lo <= beta <= hi:
            return (None, None)
        return ("empty",)
    l1 = (lo - beta) / alpha
    h1 = (hi - beta) / alpha
    if alpha < 0:
        l1, h1 = h1, l1
    return (l1, h1)


def seg_of_line(line, lo=-M_BOX, hi=M_BOX):
    """run_fg2.py l.137-160, verbatim."""
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
        scale = (a1 * a1 + a2 * a2) / (a2 * a2)
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
        scale = (a1 * a1 + a2 * a2) / (a1 * a1)
    else:
        return None
    iv = clip_interval(alpha, beta, lo, hi)
    if iv == ("empty",):
        return None
    l1, h1 = iv
    if l1 is None:
        l1, h1 = lo, hi
    tlo, thi = max(l1, lo), min(h1, hi)
    if tlo > thi:
        return None
    return {"axis": axis, "alpha": alpha, "beta": beta,
            "tlo": tlo, "thi": thi,
            "len2": (thi - tlo) * (thi - tlo) * scale}


def flats_of(lines):
    """h019_triple_point_census.py l.46-70, VERBATIM (the frozen flat
    census): exact concurrence classes with k >= 3 lines, in-box
    (|x| <= 4)."""
    n = len(lines)
    pts = {}
    for i in range(n):
        for j in range(i + 1, n):
            (a1, b1, c1), (a2, b2, c2) = lines[i], lines[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            x = ((-c1) * b2 - b1 * (-c2)) / det
            y = (a1 * (-c2) - (-c1) * a2) / det
            if abs(x) > M_BOX or abs(y) > M_BOX:
                continue
            ks = [k for k in range(n)
                  if lines[k][0] * x + lines[k][1] * y
                  + lines[k][2] == 0]
            if len(ks) >= 3:
                pts.setdefault((x, y), set()).update(ks)
    out = {}
    for (x, y), ks in pts.items():
        out[(x, y)] = max(out.get((x, y), 0), len(ks))
    return out


def universe_net(params_n):
    """rp.Net construction matching fc1.random_net's layer layout."""
    W1, b1, W2, b2, outw = params_n
    return reps.rp.Net([2, 2, 2, 1], [
        ([[F(W1[0][0]), F(W1[0][1])], [F(W1[1][0]), F(W1[1][1])]],
         [F(b1[0]), F(b1[1])]),
        ([[F(W2[0][0]), F(W2[0][1])], [F(W2[1][0]), F(W2[1][1])]],
         [F(b2[0]), F(b2[1])]),
        ([[F(outw[0]), F(outw[1])]], [F(0)]),
    ])


def origin_lines(params_n):
    """Wall-origin line sets (report §4.4)."""
    W1, b1, W2, b2, outw = params_n
    L1 = set()
    for i in range(2):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(2) if F(outw[j]) != 0]
    for s in _product((0, 1), repeat=2):
        fs = state_masked_forms(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
reps = fc1.reps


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


def _gcd3(a, b, c):
    a, b, c = abs(a), abs(b), abs(c)
    while b:
        a, b = b, a % b
    while c:
        a, c = c, a % c
    return a


def norm_line(a1, a2, c):
    """kv_probe l.179-194, verbatim: primitive normalization (scale to
    coprime integers + canonical sign).  Unique key per GEOMETRIC line."""
    if (a1, a2) == (F(0), F(0)):
        return None
    dl = (a1.denominator * a2.denominator
          // _gcd3(a1.denominator, a2.denominator, 0))
    dl = dl * c.denominator // _gcd3(dl, c.denominator, 0)
    A1, A2, C = int(a1 * dl), int(a2 * dl), int(c * dl)
    g = _gcd3(A1, A2, C)
    assert g > 0
    return canonical_line(F(A1 // g), F(A2 // g), F(C // g))


def state_masked_forms_gen(W1, b1, W2, b2, s):
    """kv_probe l.132-144 generalized to (n1, n2): the masked affine
    form (r0, r1, bb) of every reader j under L1 state s.
    For n1 = 2 this is kv_probe's state_masked_forms verbatim."""
    n1 = len(W1)
    fs = []
    for j in range(len(W2)):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for i in range(n1):
            if s[i] == 1:
                w = F(W2[j][i])
                r0 += w * F(W1[i][0])
                r1 += w * F(W1[i][1])
                bb += w * F(b1[i])
        fs.append((r0, r1, bb))
    return fs


def origin_lines_gen(W1, b1, W2, b2, outw):
    """kv_probe l.147-163 generalized: the candidate inventory (L1 unit
    walls of all nonzero-row units + per-L1-state mask lines of LIVE
    readers), canonicalized.  Complete by construction on any box."""
    n1 = len(W1)
    L1 = set()
    for i in range(n1):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(len(outw)) if F(outw[j]) != 0]
    for s in _product((0, 1), repeat=n1):
        fs = state_masked_forms_gen(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2


def parse_params(pj):
    """kv_probe l.496-498, verbatim: census-record params → Fractions."""
    return ([[F(x) for x in row] for row in pj[0]], [F(x) for x in pj[1]],
            [[F(x) for x in row] for row in pj[2]], [F(x) for x in pj[3]],
            [F(x) for x in pj[4]])


# ============ shared loaders (this lane's own; documented) =============

def load_census_records(only_nets=None):
    """Stream census-records.jsonl; slim per-net dicts (params kept as
    strings; coerced F() only where used — the witness-#1 lesson)."""
    recs = {}
    with open(CENSUS) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            if only_nets is not None and r["net"] not in only_nets:
                continue
            c = r.get("census")
            recs[r["net"]] = {
                "net": r["net"],
                "status": r["status"],
                "flagged": r["stratum"]["flagged"],
                "params": r["params"],
                "n_functional": c["n_functional"] if c else None,
                "flat_rich": c["flat_rich"] if c else None,
                "flats_func": c["flats_func"] if c else None,
                "walls": c["walls"] if c else None,
            }
    return recs


def load_l137(only_nets=None):
    out = {}
    with open(L137_CENSUS) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if only_nets is None or d["net"] in only_nets:
                out[d["net"]] = d
    return out


def load_l149_l1():
    out = {}
    with open(L149_L1) as fh:
        for line in fh:
            line = line.strip()
            if line:
                d = json.loads(line)
                out[d["net"]] = d
    return out


def load_l149_l2():
    out = {}
    with open(L149_L2) as fh:
        for line in fh:
            line = line.strip()
            if line:
                d = json.loads(line)
                out[d["net"]] = d
    return out


def inventory_lines(params_n):
    """The κ_v candidate inventory of a [2,2,2,1] net: normalized,
    deduped, sorted list of primitive (a,b,c) Fraction tuples
    (origin_lines_gen + norm_line — the λ134/λ137 route, λ149 §4.1)."""
    W1, b1, W2, b2, outw = params_n
    L1s, L2s = origin_lines_gen(W1, b1, W2, b2, outw)
    inv = set()
    for ln in (L1s | L2s):
        nl = norm_line(*ln)
        if nl is not None:
            inv.add(nl)
    return sorted(inv)


# ============ the byte-verify battery (L0, report §3 item 2) ===========

VERBATIM_EXPECT = {
    "base_rate_census.py": (os.path.join(L105, "base_rate_census.py"),
        ["state_masked_forms", "f2s", "canonical_line", "clip_interval",
         "seg_of_line", "flats_of", "universe_net", "origin_lines"]),
    "l138_l2_strata.py": (os.path.join(
        L138, "l138_l2_strata.py"),
        ["boundary_xs", "grad_exact", "flat_cells"]),
    "l137_sheaf.py": (os.path.join(L137, "l137_sheaf.py"),
        ["_gcd3", "norm_line", "state_masked_forms_gen",
         "origin_lines_gen", "parse_params"]),
}


def _src_segment(path, name):
    """The exact source text of function `name` in file `path`
    (ast source-segment extraction; None if absent)."""
    txt = open(path).read()
    tree = ast.parse(txt)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.get_source_segment(txt, node)
    return None


def byteverify_copies():
    """Every copied function TEXT-IDENTICAL to its emission source AND
    to λ149's own copy (chain closure).  Any mismatch: abort (F0-class
    — never run on a divergent instrument)."""
    results = {}
    l149_probe = os.path.join(L149, "l149_tri_notion.py")
    for fname, (path, funcs) in VERBATIM_EXPECT.items():
        for fn in funcs:
            orig = _src_segment(path, fn)
            mine = _src_segment(__file__, fn)
            l149s = _src_segment(l149_probe, fn)
            results[fn] = {
                "src": os.path.relpath(path, ROOT),
                "mine_eq_src": mine == orig,
                "l149_eq_src": l149s == orig,
            }
            if mine != orig:
                raise AssertionError(
                    f"VERBATIM MISMATCH vs emission source: {fn}")
            if l149s != orig:
                raise AssertionError(
                    f"VERBATIM MISMATCH vs the λ149 chain: {fn} "
                    f"(l149's copy is not byte-identical to the source)")
    return results


# ============ THIS LANE'S OWN GEOMETRY CODE (report §4) ================
# Everything below in this section is new, exact, and this lane's own.
# The flat DECISION is always the verbatim machinery's (a cell is flat
# iff its pattern is in flat_cells' flat-pattern output); what is new
# is the geometric LOCATION: explicit bound-lines, vertices, position
# tests vs the ±2 box, exact squared distances.

# --- bound-lines: a y-bound of a slab-cell is either a box edge
# --- (constant) or an inventory wall's graph (b != 0).  Represented as
# --- ('edge', c) or ('wall', (a, b, c)); y(x) = (-c - a*x)/b.

def bound_y(bound, x):
    if bound[0] == "edge":
        return bound[1]
    a, b, c = bound[1]
    return (-c - a * x) / b


def bound_xset_below(bound, target):
    """{x : y_bound(x) < target} as (lo, hi), None = infinite side;
    the empty set is the marker (F(0), F(0)) (lo == hi ⟹ empty for
    open intervals, so the marker composes correctly under isect)."""
    if bound[0] == "edge":
        return ((None, None) if bound[1] < target else (F(0), F(0)))
    a, b, c = bound[1]
    # y(x) = (-c - a x)/b < target; multiply by b^2 > 0 (sign-free):
    #   b*(-c - a*x) < target*b*b   <=>   -(a*b)*x < K,  K = t*b^2 + b*c
    #   <=>   s*x > -K   with s = a*b
    s = a * b
    K = target * b * b + b * c
    if s == 0:
        return ((None, None) if K > 0 else (F(0), F(0)))
    t = (-K) / s
    if s > 0:
        return (t, None)          # x > t
    return (None, t)              # x < t


def bound_xset_above(bound, target):
    """{x : y_bound(x) > target} as an open interval (same sign-free
    algebra; s*x < -K)."""
    if bound[0] == "edge":
        return ((None, None) if bound[1] > target else (F(0), F(0)))
    a, b, c = bound[1]
    s = a * b
    K = target * b * b + b * c
    if s == 0:
        return ((None, None) if K < 0 else (F(0), F(0)))
    t = (-K) / s
    if s > 0:
        return (None, t)          # x < t
    return (t, None)              # x > t


def isect(ivs):
    """Intersect open intervals (lo, hi); None = infinite side.  For
    open intervals max(lo) == min(hi) or max(lo) > min(hi) both mean
    EMPTY (a pinched point is excluded from both sides), so no special
    empty marker handling is needed — (0,0) composes naturally."""
    lo = None
    hi = None
    for l, h in ivs:
        if l is not None and (lo is None or l > lo):
            lo = l
        if h is not None and (hi is None or h < hi):
            hi = h
    return (lo, hi)


def iv_nonempty(iv):
    lo, hi = iv
    if lo is None or hi is None:
        return True               # an interval open on an infinite
                                 # side is nonempty (bounded by finite
                                 # lo/hi on the other side, if any)
    return lo < hi

def geom_cells(walls, lo, hi, flat_patterns):
    """Geometric slab-cell enumeration at the box [lo,hi]^2, mirroring
    the verbatim flat_cells decomposition loop-for-loop but WITHOUT
    pattern dedup: every slab-cell is enumerated with its explicit
    bounds, midpoint, pattern, and closure vertices.  Only cells whose
    pattern is in flat_patterns are returned (located flat cells)."""
    if not walls:
        return []
    xs = boundary_xs(walls, lo, hi)
    out = []
    for i in range(len(xs) - 1):
        xl, xr = xs[i], xs[i + 1]
        xm = (xl + xr) / 2
        bounds = [("edge", lo), ("edge", hi)]
        for (a, b, c) in walls:
            if b != 0:
                y = (-c - a * xm) / b
                if lo < y < hi:
                    bounds.append(("wall", (a, b, c)))
        # sort by the bound's y value at the slab midpoint (unique:
        # no wall-wall crossings inside an open slab, no wall on a
        # box edge at an interior crossing)
        bounds.sort(key=lambda t: bound_y(t, xm))
        for j in range(len(bounds) - 1):
            ylo_b = bounds[j]
            yhi_b = bounds[j + 1]
            ym = (bound_y(ylo_b, xm) + bound_y(yhi_b, xm)) / 2
            pi = 0
            for (a, b, c) in walls:
                v = a * xm + b * ym + c
                pi = (pi << 1) | (1 if v >= 0 else 0)
            if pi not in flat_patterns:
                continue
            verts = [(xl, bound_y(ylo_b, xl)),
                     (xr, bound_y(ylo_b, xr)),
                     (xr, bound_y(yhi_b, xr)),
                     (xl, bound_y(yhi_b, xl))]
            out.append({
                "slab": (xl, xr),
                "ylo": ylo_b,
                "yhi": yhi_b,
                "mid": (xm, ym),
                "pattern": pi,
                "verts": verts,
            })
    return out


def cell_interior_witness(cell, box=BOX2):
    """READING-A witness: an exact rational point of the open cell
    strictly inside the open ±box, or None.  S = {x in (xl, xr) ∩
    (-box, box) : ylo(x) < box ∧ yhi(x) > -box} is an open interval
    (linear conditions); pick its midpoint x*, then the midpoint of
    (ylo(x*), yhi(x*)) ∩ (-box, box)."""
    xl, xr = cell["slab"]
    S = isect([
        (xl, xr),
        (-box, box),
        bound_xset_below(cell["ylo"], box),
        bound_xset_above(cell["yhi"], -box),
    ])
    if not iv_nonempty(S):
        return None
    slo, shi = S
    if slo is None:
        slo = max(xl, -box)
    if shi is None:
        shi = min(xr, box)
    x = (slo + shi) / 2
    ylo = bound_y(cell["ylo"], x)
    yhi = bound_y(cell["yhi"], x)
    a = max(ylo, -box)
    b = min(yhi, box)
    if not (a < b):
        return None
    y = (a + b) / 2
    return (x, y)


def cell_interior_meets(cell, box=BOX2):
    """READING-A witness test: does the open slab-cell contain a point
    with |x| < box and |y| < box?  Exact interval arithmetic (see
    cell_interior_witness); nonempty open intersection ⟺ meeting."""
    return cell_interior_witness(cell, box) is not None


def cell_boundary_contact(cell, box=BOX2):
    """READING-B witness test (given no interior meeting): does the
    open slab-cell contain a point with |x| <= box and |y| <= box?
    Four exact edge tests; corners covered by the x-edge tests."""
    xl, xr = cell["slab"]
    ylo, yhi = cell["ylo"], cell["yhi"]
    # x = +box edge
    if xl < box < xr:
        if bound_y(ylo, box) < box and bound_y(yhi, box) > -box:
            return True
    # x = -box edge
    if xl < -box < xr:
        if bound_y(ylo, -box) < box and bound_y(yhi, -box) > -box:
            return True
    # y = +box edge: exists x in (xl,xr) ∩ [-box,box] with
    # ylo(x) < box < yhi(x)
    T = isect([
        (xl, xr),
        (-box, box),
        bound_xset_below(ylo, box),
        bound_xset_above(yhi, box),
    ])
    if iv_nonempty(T):
        return True
    # y = -box edge
    T2 = isect([
        (xl, xr),
        (-box, box),
        bound_xset_below(ylo, -box),
        bound_xset_above(yhi, -box),
    ])
    if iv_nonempty(T2):
        return True
    return False


def cell_entirely_inside(cell, box=BOX2):
    """Open region ⊆ open box (descriptive category; implies interior
    meeting).  Linear bounds attain extrema at slab endpoints; the
    open region excludes the slab endpoints, so non-strict endpoint
    comparison is the exact condition (xl ≥ -box: region's x > xl)."""
    xl, xr = cell["slab"]
    if not (xl >= -box and xr <= box):
        return False
    for bound in (cell["ylo"], cell["yhi"]):
        for x in (xl, xr):
            y = bound_y(bound, x)
            if not (-box <= y <= box):
                return False
    return True


# --- exact squared distances (disjoint convex rational polygons) ---

def pt_seg_d2(p, a, b):
    """Exact squared distance from point p to segment [a, b]."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy
    if L2 == 0:
        return (p[0] - a[0]) ** 2 + (p[1] - a[1]) ** 2
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2
    if t < 0:
        t = F(0)
    elif t > 1:
        t = F(1)
    qx, qy = a[0] + t * dx, a[1] + t * dy
    return (p[0] - qx) ** 2 + (p[1] - qy) ** 2


def seg_seg_d2(p1, q1, p2, q2):
    """Exact squared distance between segments.  Complete in 2D: for
    non-parallel segments the interior-interior minimum can only be a
    crossing (distance 0, caught by endpoint projections); for
    parallel segments the along-axis difference is linear, so an
    endpoint is always involved.  Endpoint-to-opposite-segment
    enumeration is therefore complete."""
    best = None
    for p, a, b in ((p1, p2, q2), (q1, p2, q2),
                    (p2, p1, q1), (q2, p1, q1)):
        d = pt_seg_d2(p, a, b)
        if best is None or d < best:
            best = d
    return best


BOX_VERTS = [(-BOX2, -BOX2), (BOX2, -BOX2), (BOX2, BOX2), (-BOX2, BOX2)]
BOX_EDGES = [(BOX_VERTS[i], BOX_VERTS[(i + 1) % 4]) for i in range(4)]


def poly_box_d2(verts, box_edges=BOX_EDGES):
    """Exact min squared distance between the closed polygon (vertex
    list, in order) and the closed ±2 box.  Enumerates the polygon's
    edges against the box's edges; endpoint-to-segment enumeration is
    complete for disjoint compact convex planar sets (the closest pair
    of two disjoint convex polygons is realized on an edge-vertex or
    vertex-vertex pair, or on parallel edge interiors — the latter
    reducible to an endpoint pair)."""
    n = len(verts)
    best = None
    for i in range(n):
        p, q = verts[i], verts[(i + 1) % n]
        for (bp, bq) in box_edges:
            d = seg_seg_d2(p, q, bp, bq)
            if best is None or d < best:
                best = d
    return best


def pt_box_d2(p, box=BOX2):
    """Exact squared distance from a point to the closed box."""
    x, y = p
    dx = F(0)
    if x > box:
        dx = x - box
    elif x < -box:
        dx = -box - x
    dy = F(0)
    if y > box:
        dy = y - box
    elif y < -box:
        dy = -box - y
    return dx * dx + dy * dy


def classify_cell(cell, box=BOX2):
    """Position category per the register's three + the §2.1bis
    closure split, with exact squared distance to the closed box;
    carries the exact interior witness whenever READING-A fails on
    the cell.  The open-contact test runs on non-meeting cells as the
    per-cell consistency assertion of the openness theorem (§2.1bis),
    contrapositive form: no interior meeting ⟹ NO point in the
    closed box."""
    wit = cell_interior_witness(cell, box)
    if wit is None:
        # the openness theorem's contrapositive (§2.1bis): a cell
        # avoiding the open box has NO point in the closed box, so
        # the independently-implemented edge-contact test MUST come
        # back empty — a hit is an instrument bug (F1-class)
        assert not cell_boundary_contact(cell, box), (
            "openness-theorem violation: open-contact on a cell with "
            f"no interior meeting (pattern {cell['pattern']}, slab "
            f"{cell['slab']}) — this lane's interval arithmetic is "
            "inconsistent (F1-class)")
        d2 = poly_box_d2(cell["verts"])
        if d2 == 0:
            return {"category": "closure-touch", "meets_open": False,
                    "d2": F(0), "witness": None}
        return {"category": "strictly-away", "meets_open": False,
                "d2": d2, "witness": None}
    if cell_entirely_inside(cell, box):
        cat = "entirely-inside"
    else:
        cat = "crossing"
    return {"category": cat, "meets_open": True,
            "d2": F(0),
            "witness": (str(wit[0]), str(wit[1]))}


def serialize_bound(b):
    if b[0] == "edge":
        return {"kind": "edge", "c": str(b[1])}
    return {"kind": "wall", "line": [str(x) for x in b[1]]}


# ============ the per-net pass (report §4) =============================

def load_targets():
    """The frozen 64-net list + the graded-verdict pins, byte-identity
    gated (report §3 item 1)."""
    l3 = json.load(open(L149_L3))
    c4 = l3["containments"]["C4"]
    targets = c4["exceptions"]
    l3v = json.load(open(L149_L3V))
    checks = {
        "n_exceptions": len(targets),
        "c4_fraction": c4["fraction"]["str"],
        "c4_abs": [c4["|A|"], c4["|A_and_B|"]],
        "pairwise_i_not_ii": l3["pairwise_cells"]["i_not_ii"],
        "box4_conc_not_cc4_zero": (
            l3["box4_sensitivity"]["table"]["100"] == 0),
        "l3v_targets_equal": l3v["targets"] == targets,
        "targets_sorted": targets == sorted(targets),
    }
    assert checks["n_exceptions"] == 64, "byte-identity gate: n != 64"
    assert checks["l3v_targets_equal"], (
        "byte-identity gate: l149-l3-table C4 exceptions != "
        "l149-l3-verify targets")
    return targets, checks, l3


def per_net_pass(nid, rec, l137row, l2row, l1row, census_rec):
    """The full L1 per-net pass: inventory + join check + machinery
    re-run (counts asserted vs frozen) + geometric location of every
    ±4 flat cell + concurrence witnesses + classification."""
    pn = parse_params(rec["params"])
    inv = inventory_lines(pn)
    my_keys = {",".join(str(x) for x in ln) for ln in inv
              if seg_of_line(ln) is not None}
    if my_keys != set(l137row["walls"].keys()):
        raise AssertionError(
            f"inventory key mismatch net {nid}: mine-only "
            f"{sorted(my_keys - set(l137row['walls'].keys()))}, "
            f"l137-only "
            f"{sorted(set(l137row['walls'].keys()) - my_keys)}")
    net = universe_net(pn)
    f = lambda x: reps.net_eval(net, (x[0], x[1]))
    n2, flats2, _ = flat_cells(f, inv, F(-2), F(2))
    n4, flats4, _ = flat_cells(f, inv, F(-4), F(4))
    mine = {"cells_box2": n2, "flat_cells_box2": len(flats2),
            "cells_box4": n4, "flat_cells_box4": len(flats4)}
    if mine != {k: l2row[k] for k in mine}:
        raise AssertionError(
            f"machinery count mismatch net {nid}: mine {mine} vs "
            f"frozen {dict((k, l2row[k]) for k in mine)}")
    # geometric location of every ±4 flat cell
    flatset = set(flats4)
    cells = geom_cells(inv, F(-4), F(4), flatset)
    cell_records = []
    for cell in cells:
        cl = classify_cell(cell)
        cell_records.append({
            "pattern": cell["pattern"],
            "slab": [str(cell["slab"][0]), str(cell["slab"][1])],
            "ylo": serialize_bound(cell["ylo"]),
            "yhi": serialize_bound(cell["yhi"]),
            "mid": [str(cell["mid"][0]), str(cell["mid"][1])],
            "verts": [[str(x), str(y)] for (x, y) in cell["verts"]],
            "category": cl["category"],
            "meets_open": cl["meets_open"],
            "d2": str(cl["d2"]),
            "witness": (list(cl["witness"]) if cl["witness"] else None),
        })
    # geometric pattern-set consistency (the machinery dedups by
    # pattern; the geometric enumeration must realize exactly the
    # same flat pattern set)
    geom_patterns = {c["pattern"] for c in cells}
    if geom_patterns != flatset:
        raise AssertionError(
            f"flat pattern set mismatch net {nid}: geom-only "
            f"{sorted(geom_patterns - flatset)}, mach-only "
            f"{sorted(flatset - geom_patterns)}")
    # concurrence witnesses: frozen record + verbatim recompute
    func_lines = []
    for w in census_rec["walls"]:
        if w["on_box"] and w.get("functional"):
            func_lines.append(tuple(F(x) for x in w["line"]))
    recomp = flats_of(func_lines)
    stored = {}
    for fl in (census_rec["flats_func"] or []):
        stored[(F(fl["xy"][0]), F(fl["xy"][1]))] = fl["k"]
    if recomp != stored:
        raise AssertionError(
            f"concurrence witness mismatch net {nid}: "
            f"recomputed {sorted((str(p), k) for p, k in recomp.items())} "
            f"vs stored {sorted((str(p), k) for p, k in stored.items())}")
    conc_records = []
    for fl in (census_rec["flats_func"] or []):
        p = (F(fl["xy"][0]), F(fl["xy"][1]))
        inside = abs(p[0]) < BOX2 and abs(p[1]) < BOX2
        onbnd = (abs(p[0]) <= BOX2 and abs(p[1]) <= BOX2) and not inside
        conc_records.append({
            "xy": [str(p[0]), str(p[1])],
            "k": fl["k"],
            "pos": ("inside-open-2" if inside else
                    ("on-boundary-2" if onbnd else "outside-2")),
            "d2": str(pt_box_d2(p)) if not (inside or onbnd) else "0",
        })
    # net-level classification (READING-B per the §2.1bis amendment:
    # every flat cell's CLOSURE disjoint from the closed box ⟺
    # net min d2 > 0)
    meets = any(c["meets_open"] for c in cell_records)
    d2s = [F(c["d2"]) for c in cell_records]
    net_d2 = min(d2s) if d2s else None
    if meets:
        net_cat = "interior-meeting"
    elif net_d2 == 0:
        net_cat = "closure-touch"
    else:
        net_cat = "strictly-away"
    nf = l1row["n_functional_census"]
    band = ("0" if nf == 0 else "1-2" if nf <= 2
            else "3-4" if nf <= 4 else "5+")
    return {
        "net": nid,
        "n_functional": nf,
        "band": band,
        "flat_rich": census_rec["flat_rich"],
        "frozen": {k: l2row[k] for k in
                   ("cells_box2", "flat_cells_box2",
                    "cells_box4", "flat_cells_box4")},
        "flat_patterns": sorted(flatset),
        "n_flat_slabcells": len(cell_records),
        "cells": cell_records,
        "net_category": net_cat,
        "readingA_sat": (not meets),
        "readingB_sat": (not meets) and (net_d2 is not None
                                        and net_d2 > 0),
        "min_d2": (str(net_d2) if net_d2 is not None else None),
        "conc_points": conc_records,
    }


# ============ modes ====================================================

def mode_l0():
    print("=== λ156 L0: pins + byte-identity gate ===", flush=True)
    t0 = time.time()
    ver = byteverify_copies()
    n_ver = sum(len(funcs) for _, funcs in VERBATIM_EXPECT.values())
    print(f"verbatim battery: {n_ver} copies "
          f"(vs emission sources AND vs the λ149 chain) all clean",
          flush=True)
    targets, checks, l3 = load_targets()
    l1 = load_l149_l1()
    l2 = load_l149_l2()
    cens = load_census_records(set(targets))
    l137 = load_l137(set(targets))
    # gate (b)-(d): membership, flat_rich, frozen flags
    missing_l1 = [t for t in targets if t not in l1]
    missing_l2 = [t for t in targets if t not in l2]
    bad_rich = [t for t in targets if not cens[t]["flat_rich"]]
    bad_flags = [t for t in targets
                 if l2[t]["flat_cells_box2"] != 0
                 or l2[t]["flat_cells_box4"] < 1]
    assert not missing_l1, f"L1 join missing: {missing_l1}"
    assert not missing_l2, f"L2 cells missing: {missing_l2}"
    assert not bad_rich, f"flat_rich false among the 64: {bad_rich}"
    assert not bad_flags, f"frozen exception flags wrong: {bad_flags}"
    # substrate facts
    facts = {
        "denominator": l3["denominator"],
        "marginals": l3["marginals"],
        "n_functional_bands": l3.get("n_functional_bands"),
    }
    # the declared audit + control sets (frozen §2.2)
    audit10 = [targets[i * 7] for i in range(10)]   # stride-7, positions
    # positive control: first 10 net-ids (sorted) among clean conc ∧
    # cc2 > 0
    control = []
    for nid in sorted(l1):
        r = l1[nid]
        if r["flat_rich"] and l2[nid]["flat_cells_box2"] > 0:
            control.append(nid)
            if len(control) == 10:
                break
    out = {
        "lane": "lambda156-c4-residue",
        "mode": "l0",
        "verbatim_battery": {"n_copies": n_ver,
                             "functions": sorted(ver),
                             "chain_closure": "l149 copies == sources"},
        "byte_identity_gate": checks,
        "gate_membership": {
            "all_in_l1_join": True,
            "all_in_l2_cells": True,
            "all_flat_rich_true": True,
            "all_flags_exception_class": True,
        },
        "substrate_facts": facts,
        "audit10": audit10,
        "control10": control,
        "seconds": round(time.time() - t0, 2),
    }
    with open(os.path.join(HERE, "l156-l0.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(f"audit10 (stride-7 over the sorted 64): {audit10}",
          flush=True)
    print(f"control10 (first 10 conc∧cc2>0 in net-id order): {control}",
          flush=True)
    print(f"L0 done in {out['seconds']}s wall", flush=True)


def _run_pass(ids, label, outname):
    l1 = load_l149_l1()
    l2 = load_l149_l2()
    cens = load_census_records(set(ids))
    l137 = load_l137(set(ids))
    t0 = time.time()
    rows = []
    for nid in ids:
        t1 = time.perf_counter()
        row = per_net_pass(nid, cens[nid], l137[nid], l2[nid],
                           l1[nid], cens[nid])
        row["seconds"] = round(time.perf_counter() - t1, 4)
        rows.append(row)
        print(f"[{label}] net {nid}: cat={row['net_category']} "
              f"d2={row['min_d2']} flat_cells={row['n_flat_slabcells']} "
              f"({row['seconds']}s)", flush=True)
    path = os.path.join(HERE, outname)
    with open(path, "w") as fh:
        for row in rows:
            fh.write(json.dumps(row, sort_keys=True) + "\n")
    print(f"[{label}] done: {len(rows)} nets, "
          f"wall {time.time() - t0:.1f}s -> {outname}", flush=True)
    return rows


def mode_audit():
    """The F1 audit (10-net stride-7) + the positive control (10-net),
    end-to-end vs the λ149 machinery (report §2.2)."""
    print("=== λ156 L1 audit + control ===", flush=True)
    l0 = json.load(open(os.path.join(HERE, "l156-l0.json")))
    audit_rows = _run_pass(l0["audit10"], "audit", "l156-audit.jsonl")
    control_rows = _run_pass(l0["control10"], "control",
                             "l156-control.jsonl")
    a_ok = all(r["readingA_sat"] for r in audit_rows)
    c_pos = all(not r["readingA_sat"] for r in control_rows)
    out = {
        "lane": "lambda156-c4-residue",
        "mode": "audit+control",
        "audit_all_counts_and_patterns_agree": True,  # asserts would
        # have raised otherwise (per_net_pass asserts the frozen counts
        # and the pattern-set equality end-to-end)
        "audit_readingA_sat_10_of_10": a_ok,
        "control_interior_meeting_10_of_10": c_pos,
    }
    with open(os.path.join(HERE, "l156-audit-summary.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(f"audit READING-A sat: {a_ok} (expected True)",
          flush=True)
    print(f"control interior-meeting found: {c_pos} (expected True)",
          flush=True)
    if not a_ok:
        print("!!! DIVERGENCE on the audit set: per the frozen §2.1 "
              "protocol this is F1-class — STOP and report.", flush=True)
        raise SystemExit(1)
    if not c_pos:
        print("!!! CONTROL FAILURE: the geometric route fails to find "
              "interior-meeting flat cells where the flags say cc2>0 — "
              "the instrument's negative is vacuous; F1-class — STOP.",
              flush=True)
        raise SystemExit(1)


def mode_l1():
    """The geometry pass over all 64 (report §4)."""
    print("=== λ156 L1: the 64-net geometry pass ===", flush=True)
    l0 = json.load(open(os.path.join(HERE, "l156-l0.json")))
    targets, _, _ = load_targets()
    rows = _run_pass(targets, "l1", "l156-l1-geometry.jsonl")
    n_fail = [r["net"] for r in rows if not r["readingA_sat"]]
    if n_fail:
        print(f"!!! READING-A FAILS on nets {n_fail} — the frozen "
              "divergence protocol (§2.1) fires: add to audit set, "
              "F1 cross-check, then erratum report to the "
              "orchestrator. STOPPING.", flush=True)
        raise SystemExit(1)
    print("READING-A holds on 64/64 by the geometric route — the "
          "instrument-hardening negative is clean.", flush=True)


def mode_l2():
    """The anatomy table + criterion test + band co-report + bar read
    (report §5).  Reads the frozen L1 output; seconds grade."""
    print("=== λ156 L2: anatomy + criterion test + bar read ===",
          flush=True)
    t0 = time.time()
    rows = {}
    with open(os.path.join(HERE, "l156-l1-geometry.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            rows[d["net"]] = d
    targets, _, _ = load_targets()
    assert sorted(rows) == sorted(targets)
    n64 = len(targets)
    # criterion test, both readings (READING-B per the §2.1bis
    # amendment: the CLOSURE reading — every flat cell's closure
    # disjoint from the closed box ⟺ net min d2 > 0)
    readA = sum(1 for r in rows.values() if r["readingA_sat"])
    readB = sum(1 for r in rows.values() if r["readingB_sat"])
    readA_frac = F(readA, n64)
    readB_frac = F(readB, n64)
    law_thresh = F(95, 100)
    law_A = readA_frac >= law_thresh
    law_B = readB_frac >= law_thresh
    # the instrument-hardening negative
    n_interior_cells = sum(
        1 for r in rows.values() for c in r["cells"] if c["meets_open"])
    n_closure_touch_cells = sum(
        1 for r in rows.values() for c in r["cells"]
        if c["category"] == "closure-touch")
    # per-cell category census
    cat_census = {}
    for r in rows.values():
        for c in r["cells"]:
            cat_census[c["category"]] = (
                cat_census.get(c["category"], 0) + 1)
    # band co-report
    band_census = {}
    for r in rows.values():
        band_census[r["band"]] = band_census.get(r["band"], 0) + 1
    band_census = {k: band_census.get(k, 0)
                   for k in ("0", "1-2", "3-4", "5+")}
    # concurrence-point positions
    conc_census = {"inside-open-2": 0, "on-boundary-2": 0,
                   "outside-2": 0}
    for r in rows.values():
        for cp in r["conc_points"]:
            conc_census[cp["pos"]] += 1
    # named-net callouts
    named = {nid: {
        "net_category": rows[nid]["net_category"],
        "min_d2": rows[nid]["min_d2"],
        "n_flat_slabcells": rows[nid]["n_flat_slabcells"],
        "conc_points": rows[nid]["conc_points"],
    } for nid in (7164, 9020) if nid in rows}
    out = {
        "lane": "lambda156-c4-residue",
        "mode": "l2",
        "n_class": n64,
        "criterion": {
            "readingA_open_box": {
                "satisfied": readA, "fraction": f"{readA_frac}",
                "ge_95pct": law_A,
                "bar_threshold_nets": 61,
                "law_fires": law_A,
            },
            "readingB_closure": {
                "satisfied": readB, "fraction": f"{readB_frac}",
                "ge_95pct": law_B,
                "geometrically_mixed_subbranch_reports": (
                    law_A and not law_B),
            },
        },
        "instrument_hardening": {
            "interior_meeting_flat_cells_over_class": n_interior_cells,
            "closure_touch_flat_cells_over_class": n_closure_touch_cells,
            "negative_clean": n_interior_cells == 0,
        },
        "cell_category_census": cat_census,
        "net_category_census": {
            k: sum(1 for r in rows.values()
                   if r["net_category"] == k)
            for k in ("interior-meeting", "closure-touch",
                      "strictly-away")},
        "band_census": band_census,
        "conc_position_census": conc_census,
        "named_nets_7164_9020": named,
        "per_net_table": [
            {"net": nid,
             "n_functional": rows[nid]["n_functional"],
             "band": rows[nid]["band"],
             "flat_cells_box4": rows[nid]["frozen"]["flat_cells_box4"],
             "n_flat_slabcells": rows[nid]["n_flat_slabcells"],
             "net_category": rows[nid]["net_category"],
             "min_d2": rows[nid]["min_d2"],
             "readingA_sat": rows[nid]["readingA_sat"],
             "readingB_sat": rows[nid]["readingB_sat"],
             "n_conc": len(rows[nid]["conc_points"]),
             "conc_inside": sum(
                 1 for cp in rows[nid]["conc_points"]
                 if cp["pos"] == "inside-open-2"),
             "conc_on": sum(
                 1 for cp in rows[nid]["conc_points"]
                 if cp["pos"] == "on-boundary-2"),
             "conc_out": sum(
                 1 for cp in rows[nid]["conc_points"]
                 if cp["pos"] == "outside-2")}
            for nid in targets],
        "seconds": round(time.time() - t0, 2),
    }
    with open(os.path.join(HERE, "l156-l2-anatomy.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(f"READING-A: {readA}/64 = {readA_frac} "
          f"(>= 95% = {law_thresh}: {'LAW fires' if law_A else 'FAILS'})",
          flush=True)
    print(f"READING-B (closure): {readB}/64 = {readB_frac} "
          f"({'strict form also fires' if law_B else 'boundary-mixed'})",
          flush=True)
    print(f"instrument negative: {n_interior_cells} interior-meeting "
          f"flat cells over the class (expected 0); "
          f"{n_closure_touch_cells} closure-touch cells", flush=True)
    print(f"band census: {band_census}", flush=True)
    print(f"conc positions: {conc_census}", flush=True)
    print(f"L2 done in {out['seconds']}s wall", flush=True)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--l0":
        mode_l0()
    elif mode == "--audit":
        mode_audit()
    elif mode == "--l1":
        mode_l1()
    elif mode == "--l2":
        mode_l2()
    else:
        print("usage: l156_c4residue.py --l0 | --audit | --l1 | --l2")
        raise SystemExit(2)


if __name__ == "__main__":
    main()
