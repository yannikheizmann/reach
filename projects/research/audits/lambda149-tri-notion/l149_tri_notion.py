#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ149 — TRI-NOTION: the flat-notion overlap census at universe scale.

PREREGISTRATION: report.md in this directory (frozen at commit 87ca4ee,
BEFORE any implementation or run).  Bars, falsifiers, the three notions'
VERBATIM emission-code pins, the L0/L1/L2/L3 specs, and the pre-committed
literal+substantive bar readings live there.

MACHINERY PROVENANCE (copied 2026-11-22, this lane; every copy byte-
verified against its emission source at `pins` time via ast source-segment
comparison — a mismatch aborts the lane):

  COPIED VERBATIM from audits/lambda105-census-base-rate/
  base_rate_census.py (the frozen census):
    - f2s                    ~ l.176-177
    - canonical_line         ~ l.192-196 (reps.py l.96-101 lineage)
    - clip_interval          ~ l.199-209 (run_fg2.py l.124-134 lineage)
    - seg_of_line            ~ l.212-234 (run_fg2.py l.137-160 lineage)
    - state_masked_forms     ~ l.121-133 (profile.py l.154-169 lineage)
    - origin_lines           ~ l.336-351 (the candidate-inventory roots)
    - flats_of               ~ l.258-282 (h019_triple_point_census
                              l.46-70 lineage — the frozen flat census)
    - universe_net           ~ l.308-317 (the record-params -> Net
                              construction; needs `reps`)
    - the _load loader idiom ~ l.287-298 (fc1 -> reps; main-guard
                              verified l.595)

  COPIED VERBATIM from audits/lambda138-exp042-trueclasses/
  l138_l2_strata.py (the exact flat-cell analysis + the stratum rule):
    - net_stratum            ~ l.48-62 (run_exp042.py net_stratum,
                              verbatim; reading A = OFFBOX inert)
    - boundary_xs            ~ l.67-90
    - grad_exact             ~ l.93-109
    - flat_cells             ~ l.112-143
    - the Leg B replay route ~ l.150-198 (census.py as library:
                              make_task -> train_mlp ->
                              rationalized_net; R = cen.R)

  COPIED VERBATIM from audits/lambda137-sheaf-prev/l137_sheaf.py
  (itself the λ134 kv_probe lineage; the built-side wall-class route):
    - _gcd3 / norm_line      ~ l.175-197 (kv_probe l.170-194 — the
                              primitive normalization)
    - state_masked_forms_gen ~ l.200-215
    - origin_lines_gen       ~ l.218-233 (the generalized inventory)
    - fired_mus              ~ l.360-373 (the fired-only rule)
    - wall_class             ~ l.376-381 (DEAD/CK-const/SHEAF)
    - parse_params           ~ l.464-467 (census params -> Fractions)

NEVER IMPORTED: probe_l92.py, l78-fg-p1-verify2.py (stateful module-level
execution).  census.py imported as a library ONLY (the registered replay
machinery — the λ138 precedent), stdout-redirected at load (the λ137
idiom).  Frozen JSONs are read-only.

EXACTNESS (F3): fractions.Fraction in EVERY notion decision, join key,
count, and bar comparison.  Floats appear ONLY in timing records and
(the Leg B declared exemption) nothing — the mse replay check is NOT
used by this lane's Leg B, which copies l138_l2_strata.py's own route
verbatim (its frozen outputs ARE the comparison target; the battery's
mse byte-match is referenced, not re-run).

UNIVERSE INDEXING (prompt-pinned): λ92 net n <-> params[n-1], 1-based;
census records carry params, so build_params() is NEVER called (the
SINGLE-CALL rule vacuously satisfied — the λ134 declared precedent).
"""

import ast
import contextlib
import importlib.util
import inspect
import io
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
L94D = os.path.join(ROOT, "audits", "scratch-l94")
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")
E024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")
RES_PATH = os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                        "results", "exp042-results.json")

CENSUS = os.path.join(L105, "census-records.jsonl")
SIDECAR = os.path.join(L134, "jump-pieces-sidecar.jsonl")
AUDIT20 = os.path.join(L134, "audit20.json")
L137_CENSUS = os.path.join(L137, "l137-built-census.jsonl")
L137_SUMMARY = os.path.join(L137, "l137-census-summary.json")
L138_STRATA = os.path.join(L138, "l138-strata.json")
L138_BATTERY = os.path.join(L138, "l138-battery-results.json")
L138_TRUECLASSES = os.path.join(L138, "l138-trueclasses.json")
L94_STAGE1 = os.path.join(L94D, "l94-stage1-results.json")
L94_EXT2 = os.path.join(L94D, "l94-stage1-ext2-results.json")

M_BOX = F(4)          # the census box [-4,4]^2 (base_rate_census l.87)
BOX2 = F(2)           # the ±2 box (the frozen trained-side notion box)

# The declared 20-net Leg A audit subsample (the λ134 F1 audit set —
# report.md §5.1; verified at pins time against audit20.json).
DECLARED_AUDIT20 = [2, 492, 997, 1497, 1998, 2497, 3016, 3512, 4024,
                    4536, 5035, 5550, 6049, 6548, 7055, 7534, 8031,
                    8520, 9020, 9516]


# ============ COPIED VERBATIM (provenance in the module docstring) ====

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


def seg_point(seg, t):
    if seg["axis"] == 0:
        return (F(t), seg["alpha"] * t + seg["beta"])
    return (seg["alpha"] * t + seg["beta"], F(t))


def seg_t(seg, p):
    return p[seg["axis"]]


def line_intersect(l1, l2):
    """run_fg2.py l.173-180, verbatim."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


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


# ---- from l138_l2_strata.py (the exact flat-cell analysis + stratum) --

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


# ---- from l137_sheaf.py (the λ134 kv_probe lineage) -------------------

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


def fired_mus(line, pieces):
    """The DISTINCT FIRED jump scalars μ of a wall (jump vector = μ·(a,b)
    — parallel to the normal by continuity; asserted).  The fired-only
    rule: zero-jump subsegments do not enter."""
    a, b = line[0], line[1]
    mus = set()
    for (u, v, d0, d1) in pieces:
        if (d0, d1) == (F(0), F(0)):
            continue
        assert d0 * b == d1 * a, "jump not parallel to wall normal"
        mu = d0 / a if a != 0 else d1 / b
        mus.add(mu)
    return mus


def wall_class(fired):
    """TRUE-class fired-only rule (the battery convention)."""
    if len(fired) == 0:
        return "DEAD"
    if len(fired) == 1:
        return "CK-const"
    return "SHEAF"


def parse_params(pj):
    """kv_probe l.496-498, verbatim: census-record params → Fractions."""
    return ([[F(x) for x in row] for row in pj[0]], [F(x) for x in pj[1]],
            [[F(x) for x in row] for row in pj[2]], [F(x) for x in pj[3]],
            [F(x) for x in pj[4]])


# ============ shared loaders (this lane's own; documented) =============

def load_census_records():
    """Stream census-records.jsonl; return list of slim per-net dicts
    (params kept as strings; coerced F() only where used — the
    witness-#1 silent-float lesson)."""
    recs = []
    with open(CENSUS) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            c = r.get("census")
            recs.append({
                "net": r["net"],
                "status": r["status"],
                "flagged": r["stratum"]["flagged"],
                "params": r["params"],
                "n_functional": c["n_functional"] if c else None,
                "n_walls": c["n_walls"] if c else None,
                "flat_rich": c["flat_rich"] if c else None,
                "n_flats_func": c["n_flats_func"] if c else None,
                "flats_func": c["flats_func"] if c else None,
                "census_box_exceeds_certified":
                    c["census_box_exceeds_certified"] if c else None,
                "certified_M": c["certified_M"] if c else None,
                "piece_merge_net": c["piece_merge_net"] if c else None,
                "walls": c["walls"] if c else None,
            })
    return recs


def load_l137():
    out = {}
    with open(L137_CENSUS) as fh:
        for line in fh:
            line = line.strip()
            if line:
                d = json.loads(line)
                out[d["net"]] = d
    return out


def load_sidecar(only_nets=None):
    out = {}
    with open(SIDECAR) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if only_nets is None or d["net"] in only_nets:
                out[d["net"]] = d["walls"]
    return out


def clean_denominator(recs):
    return [r for r in recs
            if r["status"] == "ok" and not r["flagged"]]


def inventory_lines(params_n):
    """The κ_v candidate inventory of a [2,2,2,1] net: normalized,
    deduped, as a sorted list of primitive (a,b,c) Fractions tuples.
    (origin_lines_gen + norm_line — the λ134/λ137 route, report §4.1.)"""
    W1, b1, W2, b2, outw = params_n
    L1s, L2s = origin_lines_gen(W1, b1, W2, b2, outw)
    inv = set()
    for ln in (L1s | L2s):
        nl = norm_line(*ln)
        if nl is not None:
            inv.add(nl)
    return sorted(inv)


# ============ the pins discharge battery (L0, report §3/§5) ===========

VERBATIM_EXPECT = {
    "base_rate_census.py": (os.path.join(L105, "base_rate_census.py"),
        ["f2s", "canonical_line", "clip_interval", "seg_of_line",
         "state_masked_forms", "flats_of", "origin_lines",
         "universe_net"]),
    "l138_l2_strata.py": (os.path.join(
        L138, "l138_l2_strata.py"),
        ["net_stratum", "boundary_xs", "grad_exact", "flat_cells"]),
    "l137_sheaf.py": (os.path.join(L137, "l137_sheaf.py"),
        ["_gcd3", "norm_line", "state_masked_forms_gen",
         "origin_lines_gen", "fired_mus", "wall_class",
         "parse_params"]),
}


def _src_segment(path, name):
    """The exact source text of function `name` in file `path`
    (ast source-segment extraction; None if absent)."""
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.get_source_segment(open(path).read(), node)
    return None


def byteverify_copies():
    """Every copied function must be TEXT-IDENTICAL to its emission
    source.  Any mismatch: abort (F0-class — never run on a divergent
    instrument)."""
    results = {}
    for fname, (path, funcs) in VERBATIM_EXPECT.items():
        for fn in funcs:
            orig = _src_segment(path, fn)
            mine = _src_segment(__file__, fn)
            ok = (orig is not None and mine is not None
                  and orig == mine)
            results[f"{fname}::{fn}"] = ok
            if not ok:
                print(f"  !! VERBATIM MISMATCH {fname}::{fn}")
    bad = [k for k, v in results.items() if not v]
    return results, bad


def mode_pins():
    print("=== λ149 L0 PINS DISCHARGE ===", flush=True)
    out = {"lane": "lambda149-tri-notion", "mode": "pins"}

    # 1. byte-verify the verbatim copies
    res, bad = byteverify_copies()
    out["verbatim_copies"] = res
    print(f"verbatim copies: {len(res)} checked, "
          f"{len(res) - len(bad)} byte-identical", flush=True)
    assert not bad, f"VERBATIM MISMATCH: {bad} — ABORT (F0-class)"

    # 2. census-record substrate facts (first-hand recount)
    t0 = time.time()
    recs = load_census_records()
    clean = clean_denominator(recs)
    out["substrate"] = {
        "records": len(recs),
        "ok": sum(1 for r in recs if r["status"] == "ok"),
        "build_fail": sum(1 for r in recs if r["status"] == "build_fail"),
        "flagged": sum(1 for r in recs if r["flagged"]),
        "clean_denominator": len(clean),
        "sum_n_functional_clean":
            sum(r["n_functional"] for r in clean),
        "box_exceeds_clean": sum(
            1 for r in clean if r["census_box_exceeds_certified"]),
        "flat_rich_clean": sum(1 for r in clean if r["flat_rich"]),
        "census_complete_clean": sum(
            1 for r in clean if not r["census_box_exceeds_certified"]),
    }
    print(f"census records: {out['substrate']}", flush=True)
    s = out["substrate"]
    assert s["records"] == 10000 and s["clean_denominator"] == 8821, \
        "clean denominator != 8821 — substrate break"
    assert s["sum_n_functional_clean"] == 23180, \
        "Σ n_functional != 23,180 — substrate break"
    assert s["box_exceeds_clean"] == 1067, \
        "box_exceeds_clean != 1,067 — substrate break"
    assert s["flat_rich_clean"] == 3902, \
        "flat_rich_clean != 3,902 — substrate break"

    # 3. audit-20 set vs λ134's committed audit20.json
    a20 = json.load(open(AUDIT20))
    a20_nets = [n["net"] for n in a20["nets"]]
    out["audit20"] = {
        "declared": DECLARED_AUDIT20,
        "committed": a20_nets,
        "match": a20_nets == DECLARED_AUDIT20}
    assert out["audit20"]["match"], "audit-20 set mismatch"
    print(f"audit-20 set: match ({len(a20_nets)} nets)", flush=True)

    # 4. λ137 census coverage + the clean join count
    l137 = load_l137()
    out["l137"] = {
        "nets": len(l137),
        "clean_join": sum(1 for r in clean if r["net"] in l137)}
    assert out["l137"]["nets"] == 10000, "λ137 census != 10,000 nets"
    assert out["l137"]["clean_join"] == 8821, "λ137 clean join != 8,821"
    # κ_v functional-count join on the full clean denominator (the
    # λ134-adjudicated 100% join, re-verified here)
    mism = 0
    for r in clean:
        if l137[r["net"]]["census_n_functional"] != r["n_functional"]:
            mism += 1
    out["l137"]["census_n_functional_mismatches"] = mism
    assert mism == 0, "κ_v/census functional-count join broken"
    print(f"λ137 census: {out['l137']}", flush=True)

    # 5. inventory key join check on the 20 audit nets (report §4.1;
    #    the full-denominator check runs in L2)
    keyres = {}
    rec_by_net = {r["net"]: r for r in recs}
    for nid in DECLARED_AUDIT20:
        pn = parse_params(rec_by_net[nid]["params"])
        inv = inventory_lines(pn)
        my_keys = {",".join(str(x) for x in ln) for ln in inv
                   if seg_of_line(ln) is not None}
        l137_keys = set(l137[nid]["walls"].keys())
        keyres[nid] = (my_keys == l137_keys)
        if not keyres[nid]:
            print(f"  !! inventory key mismatch net {nid}: "
                  f"mine-only {sorted(my_keys - l137_keys)} "
                  f"l137-only {sorted(l137_keys - my_keys)}")
    out["inventory_key_check_audit20"] = keyres
    nbad = sum(1 for v in keyres.values() if not v)
    assert nbad == 0, f"inventory key mismatches on {nbad} audit nets"
    print(f"inventory keys: 20/20 audit nets == λ137 census keys",
          flush=True)

    # 6. the Leg B population (frozen rule: task ∈ {pwl3, fold},
    #    recorded W > 0) + the frozen tables' presence
    RES = json.load(open(RES_PATH))
    t13_nc = sorted(t for t in RES["trained"]
                    if RES["trained"][t]["task"] in ("pwl3", "fold")
                    and RES["trained"][t]["W"] > 0)
    STR = json.load(open(L138_STRATA))["nets"]
    BAT = json.load(open(L138_BATTERY))["nets"]
    L94A = json.load(open(L94_STAGE1))["nets"]
    L94B = json.load(open(L94_EXT2))["nets"]
    out["legB_population"] = t13_nc
    assert len(t13_nc) == 14, "T1∪T3 non-collapsed != 14 nets"
    for t in t13_nc:
        assert t in STR and t in BAT, f"Leg B table missing {t}"
        l94rec = L94A.get(t) or L94B.get(t)
        assert l94rec is not None, f"λ94 table missing {t}"
        assert "g_box4" in l94rec and "z1_box2" in l94rec
    out["legB_l94_join"] = {
        t: {"g_box4": (L94A.get(t) or L94B.get(t))["g_box4"],
            "z1_box2": (L94A.get(t) or L94B.get(t))["z1_box2"],
            "z1_box4": (L94A.get(t) or L94B.get(t))["z1_box4"]}
        for t in t13_nc}
    print(f"Leg B population: {len(t13_nc)} nets {t13_nc}", flush=True)

    # 7. the frozen trained-side notion sets (for the Leg B verdicts)
    conc_frozen = sorted(t for t in t13_nc if BAT[t]["npts"] > 0)
    cc_frozen = sorted(t for t in t13_nc
                       if STR[t]["flat_cells_box2"] > 0)
    pk_frozen = sorted(t for t in t13_nc
                       if STR[t]["true_stratum_A_onbox"]
                       == "structural-in-pocket"
                       and STR[t]["flat_cells_box2"] > 0)
    out["frozen_trained_side"] = {
        "concurrence": conc_frozen, "constant_cell": cc_frozen,
        "pocket": pk_frozen}
    print(f"frozen trained-side sets: concurrence {conc_frozen}; "
          f"constant-cell {cc_frozen}; pocket {pk_frozen}", flush=True)

    out["wall_seconds"] = round(time.time() - t0, 2)
    path = os.path.join(HERE, "l149-pins.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote", path, flush=True)


# ============ LEG A — the 20-net built-side audit (report §5.1) ========

def mode_legA():
    print("=== λ149 L0 LEG A: the 20-net built-side audit ===", flush=True)
    t0 = time.time()
    recs = {r["net"]: r for r in load_census_records()}
    l137 = load_l137()
    sidecar = load_sidecar(only_nets=set(DECLARED_AUDIT20))
    out = {"lane": "lambda149-tri-notion", "mode": "legA", "nets": {}}
    n_bad = 0
    for nid in DECLARED_AUDIT20:
        rec = recs[nid]
        rep = {"net": nid}
        # --- notion (i): concurrence recompute vs the frozen record
        walls_lines = [tuple(F(x) for x in w["line"])
                       for w in rec["walls"]]
        func_idx = [d for d, w in enumerate(rec["walls"])
                    if w["on_box"] and w.get("functional")]
        func_lines = [walls_lines[d] for d in func_idx]
        fl = flats_of(func_lines)
        mine = sorted((f2s(x), f2s(y), k) for (x, y), k in fl.items())
        stored = sorted((f["xy"][0], f["xy"][1], f["k"])
                        for f in rec["flats_func"])
        rep["flats_match"] = (mine == stored)
        rep["flat_rich_match"] = ((len(fl) >= 1) == rec["flat_rich"])
        rep["my_flats"] = mine
        # --- notion (iii): wall classes recomputed from the λ134
        #     sidecar's raw jump pieces vs λ137's frozen census
        sw = sidecar[nid]
        cls_match = func_match = True
        n_func_mine = 0
        details = {}
        for key, sd in sw.items():
            line = tuple(F(x) for x in key.split(","))
            pieces = [(F(p[0]), F(p[1]), F(p[2]), F(p[3]))
                      for p in sd["pieces"]]
            fired = fired_mus(line, pieces)
            cls = wall_class(fired)
            l137w = l137[nid]["walls"][key]
            if cls != l137w["cls"]:
                cls_match = False
                details[key] = {"mine": cls, "l137": l137w["cls"]}
            if sd["functional"] != l137w["functional"]:
                func_match = False
                details[key] = {
                    "functional": {"sidecar": sd["functional"],
                                   "l137": l137w["functional"]}}
            if sd["functional"]:
                n_func_mine += 1
        rep["wall_classes_match"] = cls_match
        rep["functional_flags_match"] = func_match
        rep["wall_class_details"] = details
        rep["n_functional_join"] = (n_func_mine
                                    == rec["n_functional"]
                                    == l137[nid]["census_n_functional"])
        ok = (rep["flats_match"] and rep["flat_rich_match"]
              and cls_match and func_match and rep["n_functional_join"])
        if not ok:
            n_bad += 1
        out["nets"][nid] = rep
        print(f"net {nid}: flats {'OK' if rep['flats_match'] else 'MISMATCH'} "
              f"flat_rich {'OK' if rep['flat_rich_match'] else 'MISMATCH'} "
              f"classes {'OK' if cls_match else 'MISMATCH'} "
              f"functional {'OK' if func_match else 'MISMATCH'} "
              f"nfunc_join {'OK' if rep['n_functional_join'] else 'MISMATCH'}",
              flush=True)
    out["n_bad"] = n_bad
    out["wall_seconds"] = round(time.time() - t0, 2)
    print(f"LEG A: {len(DECLARED_AUDIT20) - n_bad}/{len(DECLARED_AUDIT20)} "
          f"nets fully agree; F1 {'FIRES' if n_bad else 'does NOT fire'}",
          flush=True)
    path = os.path.join(HERE, "l149-legA.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote", path, flush=True)
    assert n_bad == 0, f"LEG A F1: {n_bad} nets disagree — STOP"


# ============ LEG B — the trained-side notion cross-check (§5.2) =======

def _load_cen():
    """census.py as library (the λ137 load idiom, verbatim)."""
    _buf = io.StringIO()
    with contextlib.redirect_stdout(_buf):
        spec = importlib.util.spec_from_file_location(
            "cen", os.path.join(E024, "census.py"))
        cen = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cen)
    return cen


def mode_legB():
    print("=== λ149 L0 LEG B: the trained-side notion cross-check ===",
          flush=True)
    t0 = time.time()
    cen = _load_cen()
    R = cen.R
    RES = json.load(open(RES_PATH))
    STR = json.load(open(L138_STRATA))["nets"]
    BAT = json.load(open(L138_BATTERY))["nets"]
    L94A = json.load(open(L94_STAGE1))["nets"]
    L94B = json.load(open(L94_EXT2))["nets"]
    t13_nc = sorted(t for t in RES["trained"]
                    if RES["trained"][t]["task"] in ("pwl3", "fold")
                    and RES["trained"][t]["W"] > 0)
    assert len(t13_nc) == 14

    out = {"lane": "lambda149-tri-notion", "mode": "legB", "nets": {}}
    n_bad = 0
    for tag in t13_nc:
        stored = RES["trained"][tag]
        # --- the registered deterministic replay (λ138 l2 route,
        #     verbatim; l138_l2_strata.py l.169-198)
        task = tag.split("-")[0]
        ti = cen.TASKS.index(task)
        ai = int(tag.split("-a")[1][0])
        si = int(tag[-1])
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        Ws, bs = cen.train_mlp(cen.ARCHS[ai], X, y,
                               1000 + 100 * ti + 10 * ai + si)
        net = cen.rationalized_net(cen.ARCHS[ai], Ws, bs)
        # mse byte-match (the registered replay-integrity check — the
        # run_exp042.py l.248-250 idiom; declared float exemption)
        mse = float(((cen.f_float(Ws, bs, X).ravel() - y) ** 2).mean())
        rep = {"tag": tag, "mse_byte_match": (mse == stored["final_mse"])}
        f = lambda x: R.net_eval(net, (x[0], x[1]))
        walls = [tuple(F(v) for v in w["line"]) for w in stored["walls"]]

        # --- notion (ii): flat cells vs the frozen λ138 strata table
        n2, flats2, _ = flat_cells(f, walls, F(-2), F(2))
        n4, flats4, _ = flat_cells(f, walls, F(-4), F(4))
        st = STR[tag]
        rep["cells_match"] = {
            "box2": (n2 == st["cells_box2"]
                     and len(flats2) == st["flat_cells_box2"]),
            "box4": (n4 == st["cells_box4"]
                     and len(flats4) == st["flat_cells_box4"])}
        rep["flat_cells_box2"] = len(flats2)
        rep["flat_cells_box4"] = len(flats4)
        rep["l94_z1"] = {
            "z1_box2": (L94A.get(tag) or L94B.get(tag))["z1_box2"],
            "z1_box4": (L94A.get(tag) or L94B.get(tag))["z1_box4"]}

        # --- notion (iii): stratum (reading A) vs the frozen table
        sA = net_stratum(BAT[tag]["true_classes"], offbox_inert=True)
        rep["stratum_match"] = (sA == st["true_stratum_A_onbox"])
        rep["stratum"] = sA
        rep["pocket"] = (sA == "structural-in-pocket"
                         and len(flats2) > 0)
        rep["constant_cell"] = len(flats2) > 0

        # --- notion (i): concurrence over TRUE-functional on-box walls
        #     vs the battery's npts and λ94's g_box4
        func_lines = [tuple(F(v) for v in w["line"])
                      for w in BAT[tag]["walls"]
                      if w["true"] in ("CK-const", "SHEAF")]
        fl = flats_of(func_lines)
        rep["my_conc_count"] = len(fl)
        rep["battery_npts"] = BAT[tag]["npts"]
        rep["l94_g_box4"] = (L94A.get(tag) or L94B.get(tag))["g_box4"]
        rep["concurrence"] = len(fl) >= 1
        rep["concurrence_bool_match"] = {
            "battery": (len(fl) >= 1) == (BAT[tag]["npts"] > 0),
            "l94": (len(fl) >= 1) == (rep["l94_g_box4"] > 0)}
        rep["concurrence_count_match"] = {
            "battery": len(fl) == BAT[tag]["npts"],
            "l94": len(fl) == rep["l94_g_box4"]}

        ok = (rep["mse_byte_match"] and all(rep["cells_match"].values())
              and rep["stratum_match"]
              and all(rep["concurrence_bool_match"].values()))
        if not ok:
            n_bad += 1
        out["nets"][tag] = rep
        print(f"{tag:12s} mse={'OK' if rep['mse_byte_match'] else 'BAD'} "
              f"cells={'OK' if all(rep['cells_match'].values()) else 'BAD'} "
              f"(z1_2={len(flats2)}/{rep['l94_z1']['z1_box2']}) "
              f"stratum={'OK' if rep['stratum_match'] else 'BAD'} "
              f"conc={'OK' if all(rep['concurrence_bool_match'].values()) else 'BAD'} "
              f"(mine/npts/g4 = {len(fl)}/{BAT[tag]['npts']}/{rep['l94_g_box4']})",
              flush=True)

    # the frozen L4 notion sets must reproduce exactly
    conc_mine = sorted(t for t in t13_nc if out["nets"][t]["concurrence"])
    cc_mine = sorted(t for t in t13_nc
                     if out["nets"][t]["constant_cell"])
    pk_mine = sorted(t for t in t13_nc if out["nets"][t]["pocket"])
    out["notion_sets"] = {
        "concurrence": conc_mine, "constant_cell": cc_mine,
        "pocket": pk_mine,
        "concurrence_matches_frozen":
            conc_mine == sorted(t for t in t13_nc
                                if BAT[t]["npts"] > 0),
        "constant_cell_matches_frozen":
            cc_mine == sorted(t for t in t13_nc
                              if STR[t]["flat_cells_box2"] > 0),
        "pocket_matches_frozen":
            pk_mine == sorted(t for t in t13_nc
                              if STR[t]["true_stratum_A_onbox"]
                              == "structural-in-pocket"
                              and STR[t]["flat_cells_box2"] > 0)}
    sets_ok = all([out["notion_sets"]["concurrence_matches_frozen"],
                   out["notion_sets"]["constant_cell_matches_frozen"],
                   out["notion_sets"]["pocket_matches_frozen"]])
    if not sets_ok:
        n_bad += 1
    out["n_bad"] = n_bad
    out["wall_seconds"] = round(time.time() - t0, 2)
    print(f"notion sets: concurrence {conc_mine}; constant-cell {cc_mine}; "
          f"pocket {pk_mine}; frozen-table match "
          f"{'ALL OK' if sets_ok else 'MISMATCH'}", flush=True)
    print(f"LEG B: F1 {'FIRES' if n_bad else 'does NOT fire'} "
          f"({n_bad} divergences)", flush=True)
    path = os.path.join(HERE, "l149-legB.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote", path, flush=True)
    assert n_bad == 0, f"LEG B F1: {n_bad} divergences — STOP"


# ============ L1 — the wall-side pure join (report §6) ================

def mode_l1():
    print("=== λ149 L1: the wall-side pure join (8,821) ===", flush=True)
    t0 = time.time()
    recs = load_census_records()
    clean = clean_denominator(recs)
    l137 = load_l137()
    out_path = os.path.join(HERE, "l149-l1-join.jsonl")
    n_rec = 0
    nfunc_mismatch = 0
    sum_nfunc = 0
    s1_diff_nets = []
    s1_diff_boxexceeds = 0
    with open(out_path, "w") as out:
        for r in clean:
            nid = r["net"]
            l = l137[nid]
            classes = [w["cls"] for w in l["walls"].values()]
            stratum = net_stratum(classes, offbox_inert=True)
            ks = sorted(f["k"] for f in r["flats_func"])
            # S1: parameter-side-complete concurrence (declared
            # sensitivity — the κ_v functional inventory lines at ±4)
            func_lines = [tuple(F(x) for x in key.split(","))
                          for key, w in l["walls"].items()
                          if w["functional"]]
            s1_rich = len(flats_of(func_lines)) >= 1
            if s1_rich != r["flat_rich"]:
                s1_diff_nets.append(nid)
                if r["census_box_exceeds_certified"]:
                    s1_diff_boxexceeds += 1
            if l["census_n_functional"] != r["n_functional"]:
                nfunc_mismatch += 1
            sum_nfunc += l["census_n_functional"]
            rec = {
                "net": nid,
                "flat_rich": r["flat_rich"],
                "n_flats_func": r["n_flats_func"],
                "flat_ks": ks,
                "n_inv_onbox": l["n_inv_onbox"],
                "n_functional_kv": l["n_functional"],
                "n_sheaf": l["n_sheaf"],
                "n_ck": l["n_ck"],
                "n_functional_census": r["n_functional"],
                "stratum": stratum,
                "all_ck": stratum == "structural-in-pocket",
                "any_sheaf": "SHEAF" in classes,
                "all_not_live": stratum == "functional-affine",
                "census_box_exceeds_certified":
                    r["census_box_exceeds_certified"],
                "certified_M": r["certified_M"],
                "piece_merge_net": r["piece_merge_net"],
                "s1_inventory_flat_rich": s1_rich,
                "n_walls_census": r["n_walls"],
            }
            out.write(json.dumps(rec, sort_keys=True) + "\n")
            n_rec += 1
    summary = {
        "lane": "lambda149-tri-notion", "mode": "l1",
        "records": n_rec,
        "nfunc_mismatches": nfunc_mismatch,
        "sum_nfunc_kv": sum_nfunc,
        "s1_concurrence_diff_nets": s1_diff_nets,
        "s1_diff_boxexceeds": s1_diff_boxexceeds,
        "wall_seconds": round(time.time() - t0, 2)}
    with open(os.path.join(HERE, "l149-l1-summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    print(f"L1 join: {n_rec} records; n_functional mismatches "
          f"{nfunc_mismatch}; Σ n_functional (κ_v) {sum_nfunc}; "
          f"S1 concurrence diffs {len(s1_diff_nets)} "
          f"({s1_diff_boxexceeds} of them box_exceeds)", flush=True)
    print("wrote", out_path, flush=True)
    assert n_rec == 8821 and nfunc_mismatch == 0 \
        and sum_nfunc == 23180, "L1 join broken"


# ============ L2 — the cell-side derivation pass (report §7) ==========

def cell_pass(rec_params, l137_wall_keys):
    """Per-net flat-cell pass over the full inventory (report §4.1):
    join-check the on-box keys vs λ137's census, then flat_cells at
    ±2 (primary) and ±4 (sensitivity) with f = reps.net_eval."""
    pn = parse_params(rec_params)
    inv = inventory_lines(pn)
    my_keys = {",".join(str(x) for x in ln) for ln in inv
               if seg_of_line(ln) is not None}
    if my_keys != set(l137_wall_keys):
        raise AssertionError(
            f"inventory key mismatch net: mine-only "
            f"{sorted(my_keys - set(l137_wall_keys))}, l137-only "
            f"{sorted(set(l137_wall_keys) - my_keys)}")
    net = universe_net(pn)
    f = lambda x: reps.net_eval(net, (x[0], x[1]))
    n2, flats2, _ = flat_cells(f, inv, F(-2), F(2))
    n4, flats4, _ = flat_cells(f, inv, F(-4), F(4))
    return {"cells_box2": n2, "flat_cells_box2": len(flats2),
            "cells_box4": n4, "flat_cells_box4": len(flats4)}


def _stratified_subsample(l1_rows, total):
    """The declared F2 fallback (report §7): strata = distinct
    (n_functional, census_box_exceeds_certified) cells; allocate
    `total` proportionally by exact integer largest-remainder; within
    a stratum take every floor(size/alloc)-th net in net-id order."""
    from collections import defaultdict
    strata = defaultdict(list)
    for r in l1_rows:
        strata[(r["n_functional_census"],
                r["census_box_exceeds_certified"])].append(r["net"])
    exact = {k: F(len(v)) * F(total) / F(len(l1_rows))
             for k, v in strata.items()}
    alloc = {k: int(exact[k]) for k in strata}
    rem = total - sum(alloc.values())
    by_frac = sorted(strata.keys(),
                     key=lambda k: (-(exact[k] - alloc[k]), strata[k]))
    i = 0
    while rem > 0:
        alloc[by_frac[i % len(by_frac)]] += 1
        rem -= 1
        i += 1
    picked = []
    for k, nets in sorted(strata.items()):
        a = alloc[k]
        if a >= len(nets):
            picked.extend(nets)
        else:
            step = len(nets) // a
            picked.extend(nets[: step * a: step][:a])
    picked.sort()
    return picked


def _run_l2(ids, label):
    recs = {r["net"]: r for r in load_census_records()}
    l137 = load_l137()
    l1 = {}
    with open(os.path.join(HERE, "l149-l1-join.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            l1[d["net"]] = d
    t0 = time.time()
    times = []
    out_path = os.path.join(HERE, "l149-l2-cells.jsonl")
    done = set()
    if os.path.exists(out_path) and label == "full-resume":
        with open(out_path) as fh:
            for line in fh:
                done.add(json.loads(line)["net"])
        print(f"resuming: {len(done)} records already present",
              flush=True)
    with open(out_path, "a") as out:
        for nid in ids:
            if nid in done:
                continue
            t1 = time.perf_counter()
            cc = cell_pass(recs[nid]["params"],
                           l137[nid]["walls"].keys())
            dt = time.perf_counter() - t1
            times.append(dt)
            rec = {"net": nid}
            rec.update(cc)
            rec["seconds"] = round(dt, 4)
            out.write(json.dumps(rec, sort_keys=True) + "\n")
            if len(times) % 500 == 0:
                print(f"[{label}] {len(times)}/{len(ids)} "
                      f"({time.time() - t0:.1f}s)", flush=True)
    mean = sum(times) / len(times) if times else 0.0
    print(f"[{label}] done: {len(times)} nets, mean {mean*1000:.2f} ms, "
          f"wall {time.time() - t0:.1f}s", flush=True)
    return mean, times


def mode_pilot():
    print("=== λ149 L2 PILOT: first 100 clean nets (F2 gate) ===",
          flush=True)
    clean_ids = sorted(json.loads(line)["net"] for line in
                       open(os.path.join(HERE, "l149-l1-join.jsonl")))
    pilot_ids = clean_ids[:100]
    mean, _ = _run_l2(pilot_ids, "pilot")
    proj = mean * len(clean_ids)
    print(f"pilot projection: mean {mean*1000:.2f} ms/net × 8,821 = "
          f"{proj:.1f}s = {proj/60:.2f} CPU-min "
          f"({'OVER' if proj > 900 else 'WITHIN'} the 15 CPU-min ceiling)",
          flush=True)
    if proj > 900:
        print("F2 FIRES: the declared stratified 2,000-net subsample "
              "is the route (run --l2 to execute it).", flush=True)
    else:
        print("F2 does NOT fire: the FULL 8,821 is the declared route "
              "(run --l2).", flush=True)


def mode_l2():
    import glob
    import os as _os
    clean_ids = sorted(json.loads(line)["net"] for line in
                      open(os.path.join(HERE, "l149-l1-join.jsonl")))
    pilot_path = os.path.join(HERE, "l149-l2-cells.jsonl")
    # decide full vs subsample from the pilot projection (F2)
    pilot_recs = []
    if _os.path.exists(pilot_path):
        with open(pilot_path) as fh:
            for line in fh:
                pilot_recs.append(json.loads(line))
    pm = [r["seconds"] for r in pilot_recs if r["net"] in
          set(clean_ids[:100])]
    proj = (sum(pm) / len(pm)) * len(clean_ids) if pm else 0.0
    if proj > 900:
        print(f"F2 ACTIVE (projection {proj/60:.2f} CPU-min > 15): "
              f"the declared stratified 2,000-net subsample fires",
              flush=True)
        l1_rows = [json.loads(line) for line in
                   open(os.path.join(HERE, "l149-l1-join.jsonl"))]
        ids = _stratified_subsample(l1_rows, 2000)
        label = "subsample2000"
    else:
        ids = clean_ids
        label = "full-resume"
    mean, _ = _run_l2(ids, label)
    print(f"L2 route: {label}, {len(ids)} nets", flush=True)


# ============ L3 — the overlap table + lattice read (report §8) =======

NAMES = {0: "concurrence", 1: "constant_cell", 2: "pocket"}
THRESH_NEST = F(99, 100)     # BAR-NESTED (register, verbatim)
THRESH_INCOMP = F(1, 100)   # BAR-INCOMPARABLE (register, verbatim)
HAND_CAP = 50               # report §8.3 exception-verification cap


def _band(nf):
    """Declared n_functional bands (report §8.5): 0, 1-2, 3-4, >=5."""
    if nf == 0:
        return "0"
    if nf <= 2:
        return "1-2"
    if nf <= 4:
        return "3-4"
    return "5+"


def _fsplit(n, d):
    """Exact Fraction record for JSON (F3: no floats, ever)."""
    fr = F(n, d)
    return {"n": fr.numerator, "d": fr.denominator,
            "str": f"{fr.numerator}/{fr.denominator}"}


def _tkey(t):
    return "".join("1" if b else "0" for b in t)


def _conc_points_indep(lines):
    """Independent concurrence re-derivation over a GIVEN line list
    (report §8.3): pairwise intersection by direct solve, membership
    by direct substitution — this lane's own loop; the frozen
    flats_of is NOT called (the line source is the independent leg).
    k >= 3, in the ±4 box."""
    pts = {}
    n = len(lines)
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
            k = sum(1 for (a, b, c) in lines if a * x + b * y + c == 0)
            if k >= 3:
                pts[(x, y)] = max(pts.get((x, y), 0), k)
    return pts


def _direct_flat_count(net, walls, lo, hi):
    """Sign-pattern cell enumeration in the frozen λ94/λ138 convention
    (boundary_xs slabs; FIRST-encountered representative per pattern),
    each pattern's flatness decided by DIRECT exact f-evaluation on
    the 5-point rational cross {m, m±δe1, m±δe2} (δ below the
    inscribed ball) — never the decision route's grad_exact
    difference-quotient.  This lane's own verification code (report
    §8.3).  Returns (n_patterns, n_flat)."""
    fe = lambda x, y: reps.net_eval(net, (x, y))
    if not walls:
        m0 = (lo + hi) / 2
        m1 = (lo + hi) / 2
        base = fe(m0, m1)
        flat = all(fe(m0 + dx, m1 + dy) == base
                   for (dx, dy) in ((F(1), F(0)), (F(-1), F(0)),
                                    (F(0), F(1)), (F(0), F(-1))))
        return (1, 1 if flat else 0)
    xs = boundary_xs(walls, lo, hi)
    seen = set()
    n_flat = 0
    for k in range(len(xs) - 1):
        xm = (xs[k] + xs[k + 1]) / 2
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
            onwall = False
            for (a, b, c) in walls:
                v = a * xm + b * ym + c
                pi = (pi << 1) | (1 if v >= 0 else 0)
                if v == 0:
                    onwall = True
            if pi in seen:
                continue
            seen.add(pi)
            if onwall:
                continue    # decision route: g is None -> never flat
            delta = None
            for (a, b, c) in walls:
                v = a * xm + b * ym + c
                cand = abs(v) / (2 * (abs(a) + abs(b)))
                if delta is None or cand < delta:
                    delta = cand
            base = fe(xm, ym)
            flat = all(fe(xm + dx, ym + dy) == base
                       for (dx, dy) in ((delta, F(0)), (-delta, F(0)),
                                        (F(0), delta), (F(0), -delta)))
            if flat:
                n_flat += 1
    return (len(seen), n_flat)


def hand_verify_net(nid, l1row, l2row, rec, sd_walls):
    """Report §8.3 hand-verification of ONE net's three notion flags
    by exact independent checks: concurrence from the RAW λ134
    sidecar's functional lines (own intersection loop); constant-cell
    by DIRECT f-evaluation cross flatness over the κ_v inventory
    rebuilt from params; pocket wall classes from the RAW sidecar
    jump pieces (fired_mus + wall_class).  All Fractions."""
    rep = {"net": nid}
    pn = parse_params(rec["params"])
    inv = inventory_lines(pn)
    net = universe_net(pn)
    # (i) concurrence — sidecar functional lines, own loop
    flines = [tuple(F(x) for x in key.split(","))
              for key, sd in sd_walls.items() if sd["functional"]]
    pts = _conc_points_indep(flines)
    i_indep = len(pts) >= 1
    # (ii) constant cell — direct cross flatness over the inventory
    np2, nf2 = _direct_flat_count(net, inv, F(-2), F(2))
    ii_indep = nf2 > 0
    # (iii) pocket — classes from the RAW sidecar pieces
    classes = []
    for key, sd in sd_walls.items():
        line = tuple(F(x) for x in key.split(","))
        pieces = [(F(p[0]), F(p[1]), F(p[2]), F(p[3]))
                  for p in sd["pieces"]]
        classes.append(wall_class(fired_mus(line, pieces)))
    strat = net_stratum(classes, offbox_inert=True)
    iii_indep = (strat == "structural-in-pocket") and ii_indep
    # vs the L1/L2 columns
    i_col = bool(l1row["flat_rich"])
    ii_col = l2row["flat_cells_box2"] > 0
    iii_col = ((l1row["stratum"] == "structural-in-pocket") and ii_col)
    rep["flags_indep"] = {"concurrence": i_indep, "constant_cell": ii_indep,
                          "pocket": iii_indep}
    rep["flags_column"] = {"concurrence": i_col, "constant_cell": ii_col,
                           "pocket": iii_col}
    rep["counts_indep"] = {"cells_box2": np2, "flat_cells_box2": nf2,
                           "stratum": strat, "n_conc_points": len(pts)}
    rep["counts_column"] = {"cells_box2": l2row["cells_box2"],
                            "flat_cells_box2": l2row["flat_cells_box2"],
                            "stratum": l1row["stratum"]}
    rep["agree"] = (i_indep == i_col and ii_indep == ii_col
                    and iii_indep == iii_col
                    and np2 == l2row["cells_box2"]
                    and nf2 == l2row["flat_cells_box2"]
                    and strat == l1row["stratum"])
    return rep


def machine_verify_net(nid, l1row, l2row, rec, l137row):
    """Beyond-cap exception verification (report §8.3): fresh primary-
    route recompute per net, compared to the L1/L2 columns."""
    cc = cell_pass(rec["params"], l137row["walls"].keys())
    flines = [tuple(F(x) for x in w["line"])
              for w in rec["walls"] if w["on_box"] and w.get("functional")]
    rich = len(flats_of(flines)) >= 1
    strat = net_stratum([w["cls"] for w in l137row["walls"].values()],
                        offbox_inert=True)
    ok = (cc["cells_box2"] == l2row["cells_box2"]
          and cc["flat_cells_box2"] == l2row["flat_cells_box2"]
          and cc["cells_box4"] == l2row["cells_box4"]
          and cc["flat_cells_box4"] == l2row["flat_cells_box4"]
          and rich == bool(l1row["flat_rich"])
          and strat == l1row["stratum"])
    return {"net": nid, "agree": ok}


def mode_l3():
    print("=== λ149 L3: the 2^3 overlap table + lattice read ===",
          flush=True)
    t0 = time.time()
    l1, l2 = {}, {}
    with open(os.path.join(HERE, "l149-l1-join.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            l1[d["net"]] = d
    with open(os.path.join(HERE, "l149-l2-cells.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            l2[d["net"]] = d
    nets = sorted(l1)
    assert set(l1) == set(l2) and len(nets) == 8821, \
        "L1×L2 join broken (§8 requires the full 8,821)"
    N = len(nets)
    fl = {n: (bool(l1[n]["flat_rich"]),
              l2[n]["flat_cells_box2"] > 0,
              (l1[n]["stratum"] == "structural-in-pocket"
               and l2[n]["flat_cells_box2"] > 0)) for n in nets}

    # 1. the 2^3 table + marginals (exact integers; fractions of N)
    table = {_tkey(t): 0 for t in _product((0, 1), repeat=3)}
    for t in fl.values():
        table[_tkey(t)] += 1
    assert sum(table.values()) == N
    marg = {NAMES[k]: {"count": sum(1 for t in fl.values() if t[k]),
                       "fraction": _fsplit(sum(1 for t in fl.values()
                                               if t[k]), N)}
            for k in NAMES}

    # 2. the 9 pairwise cells (3 overlaps + 6 differences), §8.1
    cnt = lambda pred: sum(1 for t in fl.values() if pred(t))
    cells = {
        "i_and_ii":     cnt(lambda t: t[0] and t[1]),
        "i_and_iii":    cnt(lambda t: t[0] and t[2]),
        "ii_and_iii":   cnt(lambda t: t[1] and t[2]),
        "i_not_ii":     cnt(lambda t: t[0] and not t[1]),
        "ii_not_i":     cnt(lambda t: t[1] and not t[0]),
        "i_not_iii":    cnt(lambda t: t[0] and not t[2]),
        "iii_not_i":    cnt(lambda t: t[2] and not t[0]),
        "ii_not_iii":   cnt(lambda t: t[1] and not t[2]),
        "iii_not_ii":   cnt(lambda t: t[2] and not t[1]),
    }
    cells_fr = {k: _fsplit(v, N) for k, v in cells.items()}

    # 3. containments C1–C6 (§2.1), exact Fractions + exception lists
    CONT = [("C1", 2, 1, True),   # pocket => constant-cell (definitional)
            ("C2", 1, 0, False),  # constant-cell => concurrence
            ("C3", 2, 0, False),  # pocket => concurrence
            ("C4", 0, 1, False),  # concurrence => constant-cell
            ("C5", 1, 2, False),  # constant-cell => pocket
            ("C6", 0, 2, False)]  # concurrence => pocket
    containments = {}
    for lab, a, b, definitional in CONT:
        nA = sum(1 for t in fl.values() if t[a])
        nAB = sum(1 for t in fl.values() if t[a] and t[b])
        ex = sorted(n for n in nets if fl[n][a] and not fl[n][b])
        containments[lab] = {
            "statement": f"{NAMES[a]} => {NAMES[b]}",
            "definitional": definitional,
            "|A|": nA, "|A_and_B|": nAB, "|exceptions|": len(ex),
            "fraction": _fsplit(nAB, nA),
            "exceptions": ex}
    # C1 definitional: exact by construction; an exception = an
    # instrument defect (F1-class — report §2.1 machinery check)
    assert containments["C1"]["|exceptions|"] == 0 \
        and cells["iii_not_ii"] == 0, \
        "C1 (pocket => constant-cell) violated — INSTRUMENT DEFECT, STOP"

    # 4. the bar read — LITERAL + SUBSTANTIVE (§2.1), headline pre-assigned
    frac_of = lambda lab: F(containments[lab]["|A_and_B|"],
                            containments[lab]["|A|"])
    lit_nested = [lab for lab in containments
                  if frac_of(lab) >= THRESH_NEST]
    lit_incomparable = all(F(v, N) >= THRESH_INCOMP
                           for v in cells.values())
    EMPIRICAL = ["C2", "C3", "C4", "C5", "C6"]
    subst_nested = [lab for lab in EMPIRICAL
                    if frac_of(lab) >= THRESH_NEST]
    incomp_cells = [k for k in cells if k != "iii_not_ii"]
    failed_cells = [k for k in incomp_cells
                    if F(cells[k], N) < THRESH_INCOMP]
    subst_incomparable = not failed_cells
    if subst_nested:
        headline = ("SUBSTANTIVE-NESTED: empirical containment(s) "
                    + ", ".join(subst_nested)
                    + " hold on >= 99% of the denominator")
    elif subst_incomparable:
        headline = ("SUBSTANTIVE-INCOMPARABLE: all 8 non-structural "
                    "pairwise cells >= 1% of the denominator")
    else:
        headline = ("GRADED third branch: neither substantive bar "
                    "fires — the measured lattice is reported, never "
                    "elevated")
    verdict = {
        "literal_nested": {
            "fires": bool(lit_nested), "via": lit_nested,
            "note": "trivially satisfiable by definitional C1 "
                    "(§2.1 structural pre-analysis — confirmed)"},
        "literal_incomparable": {
            "fires": bool(lit_incomparable),
            "note": "unsatisfiable as written: iii_not_ii is exactly 0 "
                    "(C1 definitional; §2.1 structural pre-analysis — "
                    "confirmed)"},
        "substantive_nested": {
            "fires": bool(subst_nested), "via": subst_nested,
            "fractions": {lab: containments[lab]["fraction"]
                          for lab in subst_nested}},
        "substantive_incomparable": {
            "fires": subst_incomparable,
            "cells_below_1pct": failed_cells},
        "both_substantive_fire": bool(subst_nested and subst_incomparable),
        "headline": headline}

    # 5. exception hand-verification protocol (§8.3): empirical
    #    containments holding >= 99% but < 100%
    proto = {"triggered_containments": [], "hand_verified": [],
             "machine_verified": [], "cap": HAND_CAP,
             "n_disagree": 0}
    trig_nets = set()
    for lab in EMPIRICAL:
        f = frac_of(lab)
        if THRESH_NEST <= f < 1:
            proto["triggered_containments"].append(lab)
            trig_nets.update(containments[lab]["exceptions"])
    if trig_nets:
        ordered = sorted(trig_nets)
        hand, rest = ordered[:HAND_CAP], ordered[HAND_CAP:]
        recs = {r["net"]: r for r in load_census_records()}
        l137 = load_l137()
        sd = load_sidecar(only_nets=set(ordered))
        for nid in hand:
            r = hand_verify_net(nid, l1[nid], l2[nid], recs[nid],
                                sd[nid])
            proto["hand_verified"].append(r)
            print(f"  hand-verify net {nid}: "
                  f"{'AGREE' if r['agree'] else 'DISAGREE'}", flush=True)
        for nid in rest:
            r = machine_verify_net(nid, l1[nid], l2[nid], recs[nid],
                                   l137[nid])
            proto["machine_verified"].append(r)
        proto["n_disagree"] = sum(
            1 for r in proto["hand_verified"] + proto["machine_verified"]
            if not r["agree"])
        assert proto["n_disagree"] == 0, \
            "exception verification DISAGREES — F1-class, STOP"
    proto["n_trigger_nets"] = len(trig_nets)

    # 6. stratified co-report by n_functional band (§8.5, descriptive)
    band_report = {}
    for bn in ("0", "1-2", "3-4", "5+"):
        sel = [n for n in nets if _band(l1[n]["n_functional_census"])
               == bn]
        bt = {_tkey(t): 0 for t in _product((0, 1), repeat=3)}
        for n in sel:
            bt[_tkey(fl[n])] += 1
        band_report[bn] = {
            "n": len(sel),
            "table": bt,
            "marginals": {NAMES[k]: sum(1 for n in sel if fl[n][k])
                          for k in NAMES}}

    # 7. the census-complete vs box_exceeds split (§8.6)
    cc_split = {}
    for tag, want in (("census_complete", False),
                      ("box_exceeds", True)):
        sel = [n for n in nets
               if l1[n]["census_box_exceeds_certified"] == want]
        cc_split[tag] = {
            "n": len(sel),
            "marginals": {
                NAMES[k]: {"count": sum(1 for n in sel if fl[n][k]),
                           "fraction": _fsplit(
                               sum(1 for n in sel if fl[n][k]),
                               len(sel))} for k in NAMES}}

    # 8. ±4 sensitivity co-report (§4.3 — never gating)
    fl4 = {n: (fl[n][0], l2[n]["flat_cells_box4"] > 0,
               (l1[n]["stratum"] == "structural-in-pocket"
                and l2[n]["flat_cells_box4"] > 0)) for n in nets}
    table4 = {_tkey(t): 0 for t in _product((0, 1), repeat=3)}
    for t in fl4.values():
        table4[_tkey(t)] += 1
    box4_sensitivity = {
        "note": "±4 co-report (declared sensitivity column; the "
                "notions' frozen box is ±2 — §3.2/§4.3)",
        "table": table4,
        "marginals": {
            NAMES[k]: {"count": sum(1 for t in fl4.values() if t[k]),
                       "fraction": _fsplit(sum(1 for t in fl4.values()
                                               if t[k]), N)}
            for k in NAMES}}

    out = {"lane": "lambda149-tri-notion", "mode": "l3",
           "denominator": N,
           "notion_booleans": {
               "concurrence": "L1 flat_rich (the frozen λ105 field)",
               "constant_cell": "L2 flat_cells_box2 > 0 (±2 primary)",
               "pocket": "L1 stratum == structural-in-pocket (reading A)"
                         " AND L2 flat_cells_box2 > 0"},
           "table_2pow3": table, "marginals": marg,
           "pairwise_cells": {k: {"count": cells[k],
                                  "fraction": cells_fr[k]}
                              for k in cells},
           "containments": containments, "verdict": verdict,
           "exception_protocol": proto,
           "n_functional_bands": band_report,
           "census_complete_vs_box_exceeds": cc_split,
           "box4_sensitivity": box4_sensitivity,
           "wall_seconds": round(time.time() - t0, 2)}
    path = os.path.join(HERE, "l149-l3-table.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)

    # readable printout
    print(f"denominator {N}", flush=True)
    print("2^3 table (conc, cc, pocket):", flush=True)
    for k in sorted(table, reverse=True):
        print(f"  {k}: {table[k]}", flush=True)
    print("marginals:", flush=True)
    for k in NAMES:
        m = marg[NAMES[k]]
        print(f"  {NAMES[k]}: {m['count']}/{N} = {m['fraction']['str']}",
              flush=True)
    print("pairwise cells (of N):", flush=True)
    for k in cells:
        print(f"  {k}: {cells[k]} = {cells_fr[k]['str']}", flush=True)
    print("containments:", flush=True)
    for lab in ("C1", "C2", "C3", "C4", "C5", "C6"):
        c = containments[lab]
        print(f"  {lab} {c['statement']}: {c['|A_and_B|']}/{c['|A|']}"
              f" = {c['fraction']['str']}"
              f" ({c['|exceptions|']} exceptions)", flush=True)
    print("exception protocol: "
          f"triggered {proto['triggered_containments']}, "
          f"{len(proto['hand_verified'])} hand-verified, "
          f"{len(proto['machine_verified'])} machine-verified, "
          f"{proto['n_disagree']} disagree", flush=True)
    print(f"LITERAL-NESTED fires: {verdict['literal_nested']['fires']}"
          f" via {lit_nested}", flush=True)
    print(f"LITERAL-INCOMPARABLE fires: {lit_incomparable}",
          flush=True)
    print(f"SUBSTANTIVE-NESTED fires: {bool(subst_nested)}"
          f" via {subst_nested}", flush=True)
    print(f"SUBSTANTIVE-INCOMPARABLE fires: {subst_incomparable}"
          f" (cells below 1%: {failed_cells})", flush=True)
    print(f"HEADLINE: {headline}", flush=True)
    print("wrote", path, flush=True)


def mode_l3verify():
    """BEYOND-SPEC machinery check (declared at run time, NEVER
    gating — the §8.3 pre-committed protocol did NOT trigger, since
    no empirical containment holds in [99%, 100%)): the 64-net
    i_not_ii cell (the C4 exceptions — concurrence ∧ NO constant
    cell) is the cell that breaks SUBSTANTIVE-INCOMPARABLE and the
    near-miss containment C4 = 1919/1951 ≈ 98.36% < 99/100; the
    graded headline verdict rests on it.  Every one of the 64 nets'
    three notion flags is re-derived by the full independent route
    (hand_verify_net: sidecar-line concurrence loop + direct
    f-evaluation cross flatness over the rebuilt inventory + raw
    sidecar wall classes).  A disagreement would be F1-class."""
    print("=== λ149 L3 VERIFY: the 64 i_not_ii nets (C4 exceptions) ===",
          flush=True)
    t0 = time.time()
    tab = json.load(open(os.path.join(HERE, "l149-l3-table.json")))
    targets = tab["containments"]["C4"]["exceptions"]
    assert len(targets) == tab["pairwise_cells"]["i_not_ii"]["count"] \
        == 64, "target set drifted vs the committed L3 table"
    l1, l2 = {}, {}
    with open(os.path.join(HERE, "l149-l1-join.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            l1[d["net"]] = d
    with open(os.path.join(HERE, "l149-l2-cells.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            l2[d["net"]] = d
    recs = {r["net"]: r for r in load_census_records()}
    sd = load_sidecar(only_nets=set(targets))
    out = {"lane": "lambda149-tri-notion", "mode": "l3verify",
           "targets": targets, "verdicts": [], "n_disagree": 0}
    for nid in targets:
        r = hand_verify_net(nid, l1[nid], l2[nid], recs[nid], sd[nid])
        out["verdicts"].append(r)
        if not r["agree"]:
            out["n_disagree"] += 1
        print(f"net {nid}: "
              f"{'AGREE' if r['agree'] else 'DISAGREE'} "
              f"(indep conc/cc/pocket = {r['flags_indep']})",
              flush=True)
    out["wall_seconds"] = round(time.time() - t0, 2)
    print(f"64/64 independent re-derivations; "
          f"{out['n_disagree']} disagree", flush=True)
    path = os.path.join(HERE, "l149-l3-verify.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote", path, flush=True)
    assert out["n_disagree"] == 0, \
        "i_not_ii verification DISAGREES — F1-class, STOP"


def main():
    modes = [a for a in sys.argv[1:] if a.startswith("--")]
    if "--pins" in modes:
        mode_pins()
    if "--legA" in modes:
        mode_legA()
    if "--legB" in modes:
        mode_legB()
    if "--l1" in modes:
        mode_l1()
    if "--pilot" in modes:
        mode_pilot()
    if "--l2" in modes:
        mode_l2()
    if "--l3" in modes:
        mode_l3()
    if "--l3verify" in modes:
        mode_l3verify()


if __name__ == "__main__":
    main()
