#!/usr/bin/env python3
"""λ135 (unit 151) — C-1 S-FORM: the canonical FING-SC1 stream as the
compile substrate for the λ115 point-location structure S.

PREREGISTRATION: report.md in this directory, frozen at commit 992d52e
BEFORE this implementation existed.  Bars, cohort, query set, op-unit
convention, tie conventions, the derive plan D1–D7, the verification
battery R1–R4 + G1 + red/green, and the compile-cost convention are all
frozen there.  This file implements exactly that prereg.

MACHINERY PROVENANCE (copied VERBATIM with dated provenance, never
imported-statefully — per the λ133 C-1 dependency check; copied
2026-11-21, this lane):
  - audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py
    (itself carrying dated provenance to the λ103 battery): box_cons,
    cons_for, cells_of, cell_poly, line_points, cmp_angle, rays_of,
    sector_samples, grad_at, switching_vector, det_class, prop_factor,
    valid_maxes, canon_key, norm_sign, _rescaled_gen, sc1_gens_for_flat,
    ser1_bytes_SC1.
  - audits/lambda115-point-location/run_pointloc.py: lcg_stream,
    rederive_cells (reps.build's cell loop verbatim), cell_vertices,
    cell_edge_pieces, merge_intervals, build_structure (impl A), eval_S,
    eval_D, make_queries, the CF CountingFraction wrapper + cfify/uncf,
    the OPS site counters.
  - Frozen loaders imported UNMODIFIED:
    experiments/exp-028-hinge-expansions/run_fc1.py (main-guard verified
    l.595; sys.dont_write_bytecode set; probe_l92.py NEVER imported —
    verified: run_fc1.py's import chain does not reach it, and this file
    adds no path to it; l78-fg-p1-verify2.py NEVER imported).

EXACTNESS: exact Fractions everywhere in values, structure, and bar
comparisons; zero floating arithmetic in any decision path (F1).  Op
accounting: site-level counters AND the independent CF arithmetic-level
counter must agree per query (F2-register).  Derive (build-only) div
tally reported separately, exactly as λ115's build_ops convention.

NO GLUING of equal-term cells anywhere (the H024 piece-level variant is
a different, unqueued question — binding scope declaration).
"""
import copy
import functools
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations, product

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
E028 = os.path.join(R, "experiments", "exp-028-hinge-expansions")
L112 = os.path.join(R, "audits", "lambda112-bytes-sc1-census")
L115 = os.path.join(R, "audits", "lambda115-point-location")

SMOKE = ("smoke" in sys.argv)

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038
LCG_SEED_Q = 20261121          # λ115's frozen query-set LCG seed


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
tropics = reps.tropics
e4 = reps.e4
e2b = reps.e2b

with open(os.path.join(L112, "results-l112.json")) as fh:
    R112 = {r["net"]: r for r in json.load(fh)["records"]}
with open(os.path.join(L115, "results-pointloc.json")) as fh:
    R115 = json.load(fh)


# =====================================================================
# COPIED λ112 MACHINERY (verbatim; provenance in the module docstring)
# =====================================================================

def line_points(a, b, c):
    if b != 0:
        return ((F(0), -c / b), (F(1), -(a + c) / b))
    assert a != 0
    return ((-c / a, F(0)), (-c / a, F(1)))


def box_cons(M):
    """Symmetric box [-M, M]^2 as (a,b,c) constraints a*x+b*y+c >= 0.
    (ADAPTED from the λ103 module constant BOX: parameterized; and
    ADAPTED 2026-11-21 λ135: duck-typed M so the CF derive-cost pass
    can call it with a CF-wrapped M — value-identical, no semantics
    change.)"""
    if not isinstance(M, CF):
        M = F(M)
    return [(F(1), F(0), M), (F(-1), F(0), M),
            (F(0), F(1), M), (F(0), F(-1), M)]


def cons_for(lines, combo, box):
    cs = []
    for (a, b, c), s in zip(lines, combo):
        cs.append((a, b, c) if s else (-a, -b, -c))
    return cs + list(box)


def cells_of(lines, box):
    out = []
    for combo in itertools_product((0, 1), repeat=len(lines)):
        cons = cons_for(lines, combo, box)
        pts = []
        n = len(cons)
        for i in range(n):
            for j in range(i + 1, n):
                (A1, B1, C1), (A2, B2, C2) = cons[i], cons[j]
                det = A1 * B2 - A2 * B1
                if det == 0:
                    continue
                x = ((-C1) * B2 - B1 * (-C2)) / det
                y = (A1 * (-C2) - (-C1) * A2) / det
                if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
                    pts.append((x, y))
        pts = list(dict.fromkeys(pts))
        full = False
        for a, b, c in itertools_combinations(pts, 3):
            if (b[0] - a[0]) * (c[1] - a[1]) - \
               (b[1] - a[1]) * (c[0] - a[0]) != 0:
                full = True
                break
        if full:
            out.append(combo)
    return out


def cmp_angle(v, w):
    def half(u):
        x, y = u
        if y > 0 or (y == 0 and x > 0):
            return 0
        return 1
    hv, hw = half(v), half(w)
    if hv != hw:
        return -1 if hv < hw else 1
    cross = v[0] * w[1] - v[1] * w[0]
    if cross > 0:
        return -1
    if cross < 0:
        return 1
    return 0


def rays_of(lines_at_flat, FPT):
    rays = []
    for idx, (a, b, c) in enumerate(lines_at_flat):
        d = (-b, a)
        for sgn in (1, -1):
            rays.append(((sgn * d[0], sgn * d[1]), idx, sgn))
    rays.sort(key=functools.cmp_to_key(
        lambda r1, r2: cmp_angle(r1[0], r2[0])))
    return rays


def sector_samples(FPT, rays):
    pts = []
    k2 = len(rays)
    for i in range(k2):
        v1 = rays[i][0]
        v2 = rays[(i + 1) % k2][0]
        pts.append((FPT[0] + v1[0] + v2[0], FPT[1] + v1[1] + v2[1]))
    return pts


EPS_LADDER = [F(1, 64), F(1, 256), F(1, 1024), F(1, 4096), F(1, 16384),
              F(1, 65536)]


def grad_at(fn, p):
    """Exact gradient at a non-kink point by 3-point interpolation.
    (ADAPTED: the declared eps ladder; affinity asserted on the eps
    that works.)"""
    for eps in EPS_LADDER:
        x0, y0 = p
        v0 = fn(x0, y0)
        vx = fn(x0 + eps, y0)
        vy = fn(x0, y0 + eps)
        g1 = (vx - v0) / eps
        g2 = (vy - v0) / eps
        vd = fn(x0 + eps, y0 + eps)
        if v0 + eps * (g1 + g2) == vd:
            return (g1, g2)
    raise AssertionError(f"no eps in ladder gives an affine germ at {p}")


def switching_vector(fn, lines_at_flat, FPT):
    """(λ103 copy, verbatim.)"""
    rays = rays_of(lines_at_flat, FPT)
    samples = sector_samples(FPT, rays)
    grads = [grad_at(fn, p) for p in samples]
    k2 = len(rays)
    mus = {}
    for i in range(k2):
        r_dir, l_idx, r_sgn = rays[i]
        G1 = grads[(i - 1) % k2]
        G2 = grads[i]
        J = (G2[0] - G1[0], G2[1] - G1[1])
        a, b, c = lines_at_flat[l_idx]
        assert J[0] * (-b) + J[1] * a == 0, \
            f"rank-one violated at line {l_idx}: J={J}"
        mu = (J[0] * a + J[1] * b) / (a * a + b * b)
        mus[(l_idx, r_sgn)] = mu
    s, h = {}, {}
    for l_idx in range(len(lines_at_flat)):
        m1 = mus[(l_idx, 1)]
        m2 = mus[(l_idx, -1)]
        s[l_idx] = (m1 + m2) / 2
        h[l_idx] = (m1 - m2) / 2
    tot = (F(0), F(0))
    for l_idx, (a, b, c) in enumerate(lines_at_flat):
        tot = (tot[0] + s[l_idx] * a, tot[1] + s[l_idx] * b)
    assert tot == (F(0), F(0)), f"closure violated: {tot}"
    return s, h, mus


def det_class(lines_at_flat, triple):
    i, j, m = triple
    A = [lines_at_flat[t][:2] for t in (i, j, m)]
    d = {}
    d[i] = A[1][0] * A[2][1] - A[1][1] * A[2][0]
    d[j] = A[2][0] * A[0][1] - A[2][1] * A[0][0]
    d[m] = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return d


def prop_factor(s, d):
    keys = sorted(d.keys())
    sv = [s[k] for k in keys]
    dv = [d[k] for k in keys]
    if all(v == 0 for v in sv):
        return None
    for k, dk in zip(keys, dv):
        if dk != 0:
            kappa = s[k] / dk
            break
    if all(s[k] == kappa * dk for k, dk in zip(keys, dv)):
        return kappa
    return None


def valid_maxes(lines_at_flat, FPT, strict=True):
    """(λ103 copy, verbatim.)"""
    k = len(lines_at_flat)
    out = []
    for i, j in itertools_combinations(range(k), 2):
        ai = lines_at_flat[i][:2]
        aj = lines_at_flat[j][:2]
        for ei, ej in itertools_product((1, -1), repeat=2):
            t = (ei * ai[0] - ej * aj[0], ei * ai[1] - ej * aj[1])
            if t == (0, 0):
                continue
            third = None
            for m in range(k):
                if m in (i, j):
                    continue
                am = lines_at_flat[m][:2]
                if am[0] * t[1] - am[1] * t[0] == 0:
                    third = m
                    break
            if third is None:
                continue
            l_i = lines_at_flat[i]
            l_j = lines_at_flat[j]

            def fn(x, y, l_i=l_i, l_j=l_j, ei=ei, ej=ej):
                u = ei * (l_i[0] * x + l_i[1] * y + l_i[2])
                v = ej * (l_j[0] * x + l_j[1] * y + l_j[2])
                return max(F(0), u, v)
            assert ei * (l_i[0] * FPT[0] + l_i[1] * FPT[1] + l_i[2]) == 0
            assert ej * (l_j[0] * FPT[0] + l_j[1] * FPT[1] + l_j[2]) == 0
            out.append({"pair": (i, j), "eps": (ei, ej),
                        "third": third, "fn": fn,
                        "name": f"max(0, {ei}*l{i+1}, {ej}*l{j+1})"})
    return out


def canon_key(a):
    ax, ay = a
    if ax < 0 or (ax == 0 and ay < 0):
        ax, ay = -ax, -ay
    half = 0 if ax > 0 else 1
    return (half, ay / ax if ax != 0 else None, ax, ay)


def norm_sign(l):
    """Canonical rep-sign flip for KEYING (λ103 rule_gen's `norm`).
    (ADAPTED 2026-11-21 λ135: duck-typed value coercion so the CF
    derive-cost pass can call it on CF-wrapped lines — value-identical,
    no semantics change.)"""
    a = l[:2]
    if a[0] < 0 or (a[0] == 0 and a[1] < 0):
        return tuple(-F(v) if not isinstance(v, CF) else -v for v in l)
    return tuple(v if isinstance(v, CF) else F(v) for v in l)


def _rescaled_gen(norm, FPT, i, j, ei, ej, m):
    """Rescaled-family fallback generator (the λ103 C2-B3r family).
    Returns fn or None."""
    ai = norm[i][:2]
    aj = norm[j][:2]
    am = norm[m][:2]
    c1 = ai[0] * am[1] - ai[1] * am[0]      # cross(ai, am)
    c2 = aj[0] * am[1] - aj[1] * am[0]      # cross(aj, am)
    if c1 == 0 or c2 == 0:
        return None
    fn_out = None
    for t in (F(1), F(-1)):
        li = ej * c2 * t
        lj = ei * c1 * t
        if li > 0 and lj > 0:
            l_i, l_j = norm[i], norm[j]

            def fn(x, y, l_i=l_i, l_j=l_j, ei=ei, ej=ej, li=li, lj=lj):
                u = ei * li * (l_i[0] * x + l_i[1] * y + l_i[2])
                v = ej * lj * (l_j[0] * x + l_j[1] * y + l_j[2])
                return max(F(0), u, v)
            fn_out = fn
            break
    return fn_out


def sc1_gens_for_flat(lines_at_flat, FPT):
    """The frozen SC1 rule on one flat (λ112 copy, verbatim). Returns
    (gens, flags, norm); gens[i] = {fn (SC1-normalized), raw, sub}."""
    k = len(lines_at_flat)
    norm = [norm_sign(l) for l in lines_at_flat]
    vm = valid_maxes(norm, FPT, strict=True)

    def keyf(v):
        i0, j0 = v["pair"]
        ka = canon_key(norm[i0][:2])
        kb = canon_key(norm[j0][:2])
        if ka <= kb:
            return (ka, kb, v["eps"])
        return (kb, ka, (v["eps"][1], v["eps"][0]))

    def pick_for_sub(sub, prefer_pair=None):
        cand = [v for v in vm
                if v["third"] in sub and set(v["pair"]) <= set(sub)]
        if prefer_pair is not None:
            pref = [v for v in cand
                    if set(v["pair"]) == set(prefer_pair)]
            cand = pref or cand
        if cand:
            v = sorted(cand, key=keyf)[0]
            return v["fn"], True
        order = sorted(range(k), key=lambda i: canon_key(norm[i][:2]))
        pairs = [(a, b) for a, b in itertools_combinations(order, 2)
                 if set((a, b)) <= set(sub)]
        if prefer_pair is not None:
            pairs = ([p for p in pairs if set(p) == set(prefer_pair)]
                    or pairs)
        for (i, j) in pairs:
            for ei, ej in itertools_product((1, -1), repeat=2):
                m3 = [t for t in sub if t not in (i, j)]
                if len(m3) != 1:
                    continue
                fn = _rescaled_gen(norm, FPT, i, j, ei, ej, m3[0])
                if fn is not None:
                    return fn, False
        return None, None

    picks = []
    flags = {"k": k, "strict": True, "rescaled": False, "kge4": k >= 4}
    if k == 3:
        fn, strict = pick_for_sub((0, 1, 2))
        assert fn is not None, \
            f"no valid generator (strict or rescaled) at flat {FPT}"
        picks.append(((0, 1, 2), fn))
        flags["strict"] = strict
        flags["rescaled"] = (not strict)
    else:
        order = sorted(range(k), key=lambda i: canon_key(norm[i][:2]))
        hub = order[:2]
        for mm in order[2:]:
            sub = tuple(sorted(hub + [mm]))
            fn, strict = pick_for_sub(sub, prefer_pair=hub)
            assert fn is not None, \
                f"star sub {sub} has no generator at flat {FPT}"
            picks.append((sub, fn))
            flags["strict"] &= strict
            flags["rescaled"] |= (not strict)

    out = []
    for (sub, fn) in picks:
        d = det_class(norm, list(sub))
        s, h, mus = switching_vector(fn, norm, FPT)
        kap = prop_factor(s, d)
        assert kap is not None and kap != 0, \
            f"generator at {FPT} not in the canonical class"
        sc1fn = (lambda x, y, fn=fn, kap=kap: fn(x, y) / kap)
        s2, _, _ = switching_vector(sc1fn, norm, FPT)
        dpad = {i: d.get(i, F(0)) for i in range(k)}
        assert all(s2[i] == dpad[i] for i in range(k)), \
            f"SC1 normalization failed at {FPT}"
        out.append({"fn": sc1fn, "raw": fn, "sub": sub})
    return out, flags, norm


def ser1_bytes_SC1(nid, M, walls, aff, gam, flat_entries):
    """S1: build the whole FING-SC1 string, count UTF-8 bytes.
    (λ112 copy, verbatim.)"""
    ls = ";".join(",".join(str(v) for v in w) for w in walls)
    af = ",".join(str(v) for v in aff)
    gs = ";".join(str(v) for v in gam)
    fs = ";".join("%d,%d,%d=%s" % (i, j, m, str(b))
                  for (i, j, m, b) in flat_entries)
    s = "SC1:%s|%s|%s|%s|%s|%s" % (nid, str(M), ls, af, gs, fs)
    return len(s.encode("utf-8")), s


# =====================================================================
# COPIED λ115 MACHINERY (verbatim; provenance in the module docstring)
# =====================================================================

def lcg_stream(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def rederive_cells(net):
    """reps.build's cell loop, verbatim (reps.py l.148-171 via λ115)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        for c in cL:
            cells.append({"s": s, "cons": c["cons"], "term": c["term"],
                          "combo": c["combo"]})
    return cells, M


def cell_vertices(cell):
    """Feasible pairwise crossings of the cell's constraint lines =
    the polygon's vertex set.  Exact angular sort. (λ115 copy.)"""
    cons = cell["cons"]
    pts = set()
    for (a1, b1), (a2, b2) in itertools_combinations(cons, 2):
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        ok = True
        for (a, bb) in cons:
            if a[0] * x + a[1] * y > bb:
                ok = False
                break
        if ok:
            pts.add((x, y))
    vs = list(pts)
    assert len(vs) >= 3, "cell not full-dim?!"
    accx = vs[0][0]
    for p in vs[1:]:
        accx = accx + p[0]
    accy = vs[0][1]
    for p in vs[1:]:
        accy = accy + p[1]
    cx = accx / len(vs)
    cy = accy / len(vs)

    def half(p):
        dx, dy = p[0] - cx, p[1] - cy
        return 0 if (dy > 0 or (dy == 0 and dx > 0)) else 1

    def cmp(p, q):
        hp, hq = half(p), half(q)
        if hp != hq:
            return -1 if hp < hq else 1
        dxp, dyp = p[0] - cx, p[1] - cy
        dxq, dyq = q[0] - cx, q[1] - cy
        cross = dxp * dyq - dyp * dxq
        if cross > 0:
            return -1
        if cross < 0:
            return 1
        return 0

    vs.sort(key=functools.cmp_to_key(cmp))
    return vs


def cell_edge_pieces(cell, M):
    """Upward-normalized lines + x-intervals of the polygon's edges.
    (λ115 copy, verbatim.)"""
    vs = cell_vertices(cell)
    cons = cell["cons"]
    out = []
    n = len(vs)
    for t in range(n):
        p, q = vs[t], vs[(t + 1) % n]
        line = None
        for (a, bb) in cons:
            if (a[0] * p[0] + a[1] * p[1] == bb
                    and a[0] * q[0] + a[1] * q[1] == bb):
                line = (a, bb)
                break
        assert line is not None, "edge not on a constraint line"
        (a, bb) = line
        if a[1] == 0:
            continue                          # vertical: slab boundary
        a1, a2, c = a[0], a[1], -bb
        if a2 < 0:
            a1, a2, c = -a1, -a2, -c          # upward orientation
        key = (a1 / a2, c / a2)
        if key[0] == 0 and (key[1] == -M or key[1] == M):
            continue                          # horizontal box edge
        xlo, xhi = (p[0], q[0]) if p[0] < q[0] else (q[0], p[0])
        assert xlo < xhi
        out.append((key, a1, a2, c, xlo, xhi))
    return out


def merge_intervals(ivs):
    """Merge overlapping/touching x-intervals per line; maximal.
    (λ115 copy with ONE dated machinery fix — see BUGFIX below.)
    BUGFIX (λ135 bring-up, recorded honestly 2026-11-21): the λ115
    original extends with `out[-1] = t[0:5] + (t[5],)`, which takes the
    CURRENT piece's lo — a touching chain (a,b),(b,c),(c,d) collapsed to
    just (c,d), silently DROPPING the chain's earlier coverage (union
    should be (a,d)). Value-invisible on λ115's frozen cohort (their
    computation cells cluster near [-4,4]^2 and their G1 was clean
    52,185/52,185 + the orchestrator's byte-identical re-run), but it
    corrupts λ135's full-certified-box derived structures (rand02 smoke:
    158/1306 G1 value mismatches, separators missing from 6 of 9 slabs).
    The fix extends the EXISTING interval's hi, keeping its lo — the
    docstring's declared 'maximal' semantics. Machinery-only; no bar
    logic touched; found by the smoke validation BEFORE any registered
    run. The frozen λ115 S column's sensitivity to this fix is measured
    and reported per net (non-gating provenance datum)."""
    ivs = sorted(ivs, key=lambda t: (t[4], t[5]))
    out = []
    for t in ivs:
        if out and t[4] <= out[-1][5]:
            if t[5] > out[-1][5]:
                out[-1] = out[-1][0:5] + (t[5],)
        else:
            out.append(t)
    return out


def build_structure(cells, M):
    """Slab (trapezoid) point-location structure, implementation A
    (per-slab separator arrays) — the primary cost datum.
    (λ115 copy, verbatim.)"""
    by_line = {}
    allverts = []
    for cell in cells:
        allverts.extend(cell_vertices(cell))
    for cell in cells:
        for (key, a1, a2, c, xlo, xhi) in cell_edge_pieces(cell, M):
            by_line.setdefault(key, {"abc": (a1, a2, c), "ivs": []})
            by_line[key]["ivs"].append((xlo, xhi))
    lines = []
    for key, d in by_line.items():
        ivs = merge_intervals([("k", 0, 0, 0, lo, hi)
                               for (lo, hi) in d["ivs"]])
        a1, a2, c = d["abc"]
        split_xs = sorted({p[0] for p in allverts
                           if a1 * p[0] + a2 * p[1] + c == 0})
        pieces = []
        for t in ivs:
            lo, hi = t[4], t[5]
            prev = lo
            for x in split_xs:
                if lo < x < hi:
                    pieces.append((prev, x))
                    prev = x
            pieces.append((prev, hi))
        for (lo, hi) in pieces:
            lines.append((key, a1, a2, c, lo, hi))
    xs = {-M, M}
    for cell in cells:
        for p in cell_vertices(cell):
            xs.add(p[0])
    bs = sorted(xs)
    nslabs = len(bs) - 1
    slabs = []
    trap = []
    for i in range(nslabs):
        b0, b1_ = bs[i], bs[i + 1]
        xm = (b0 + b1_) / 2
        seps = []
        for (key, a1, a2, c, lo, hi) in lines:
            if lo < b1_ and hi > b0:
                y = -((a1 * xm + c) / a2)
                seps.append((y, key, a1, a2, c))
        seps.sort(key=lambda t: t[0])
        for t in range(1, len(seps)):
            assert seps[t][0] > seps[t - 1][0], "in-slab crossing (BG3)"
        slab = [(a1, a2, c) for (_, _, a1, a2, c) in seps]
        tcells = []
        for j in range(len(seps) + 1):
            ylo = -((seps[j - 1][2] * xm + seps[j - 1][4])
                    / seps[j - 1][3]) if j > 0 else -M
            yhi = -((seps[j][2] * xm + seps[j][4])
                    / seps[j][3]) if j < len(seps) else M
            sy = (ylo + yhi) / 2
            hits = []
            for ci, cell in enumerate(cells):
                ok = True
                for (a, bb) in cell["cons"]:
                    if a[0] * xm + a[1] * sy > bb:
                        ok = False
                        break
                if ok:
                    hits.append(ci)
            assert len(hits) == 1, "trapezoid sample not unique (BG2)"
            tcells.append(hits[0])
        slabs.append(slab)
        trap.append(tcells)
    return {"bs": bs, "slabs": slabs, "trap": trap, "cells": cells,
            "lines": lines, "M": M}


def eval_S(struct, x1, x2, zero):
    """Impl A query: slab binary search + separator binary search +
    affine term. (λ115 copy, verbatim.)"""
    bs = struct["bs"]
    slabs = struct["slabs"]
    lo, hi = 0, len(bs)
    while lo < hi:
        mid = (lo + hi) // 2
        OPS["cmp"] += 1
        if x1 < bs[mid]:
            hi = mid
        else:
            lo = mid + 1
    i = lo - 1
    if i >= len(slabs):
        i = len(slabs) - 1
    seps = slabs[i]
    lo, hi = 0, len(seps)
    while lo < hi:
        mid = (lo + hi) // 2
        (a1, a2, c) = seps[mid]
        OPS["mul"] += 2
        OPS["add"] += 2
        OPS["cmp"] += 1
        t = a1 * x1
        t = t + a2 * x2
        t = t + c
        if t >= 0:
            lo = mid + 1
        else:
            hi = mid
    j = lo
    cell = struct["trap"][i][j]
    ((t0, t1), tb) = struct["cells"][cell]["term"]
    OPS["mul"] += 2
    OPS["add"] += 2
    v = t0 * x1
    v = v + t1 * x2
    v = v + tb
    return v, j, cell


def eval_D(layers, x1, x2, zero):
    """Direct exact forward evaluation (alternative (a)).
    (λ115 copy, verbatim.)"""
    (W1, b1), (W2, b2), (W3, b3) = layers[0], layers[1], layers[2]
    h1 = []
    for j in range(len(W1)):
        OPS["mul"] += 2
        OPS["add"] += 2
        OPS["cmp"] += 1
        z = W1[j][0] * x1
        z = z + W1[j][1] * x2
        z = z + b1[j]
        h1.append(z if z > 0 else zero)
    h2 = []
    for j in range(len(W2)):
        row = W2[j]
        OPS["mul"] += len(h1)
        OPS["add"] += len(h1)
        OPS["cmp"] += 1
        z = row[0] * h1[0]
        for i in range(1, len(h1)):
            z = z + row[i] * h1[i]
        z = z + b2[j]
        h2.append(z if z > 0 else zero)
    out = W3[0][0] * h2[0]
    OPS["mul"] += len(h2)
    OPS["add"] += len(h2)
    for i in range(1, len(h2)):
        out = out + W3[0][i] * h2[i]
    out = out + b3[0]
    return out


def make_queries(cells, M):
    """V (λ115-cell refined vertices) ∪ G (1/4 grid on [-4,4]^2,
    box-filtered) ∪ P (200 pinned-LCG points). (λ115 copy, verbatim.)"""
    q = set()
    for cell in cells:
        for p in cell_vertices(cell):
            q.add(p)
    n_vert = len(q)
    grid = [(F(-4) + F(i, 4), F(-4) + F(j, 4))
            for i in range(33) for j in range(33)]
    n_grid = 0
    for p in grid:
        if abs(p[0]) <= M and abs(p[1]) <= M:
            q.add(p)
            n_grid += 1
    g = lcg_stream(LCG_SEED_Q)
    n_lcg = 0
    while n_lcg < 200:
        x1 = F(next(g) % 641 - 320, 80)
        x2 = F(next(g) % 641 - 320, 80)
        if abs(x1) <= M and abs(x2) <= M:
            q.add((x1, x2))
            n_lcg += 1
    return sorted(q), {"vertices": n_vert, "grid": n_grid, "lcg": n_lcg}


OPS = {"mul": 0, "add": 0, "cmp": 0}
CNT = {"mul": 0, "add": 0, "cmp": 0, "div": 0}


class CF:
    """CountingFraction: the independent arithmetic-level op counter.
    (λ115 copy, verbatim.)"""
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v.v if isinstance(v, CF) else F(v)

    @staticmethod
    def _w(o):
        return o.v if isinstance(o, CF) else F(o)

    def __add__(self, o):
        CNT["add"] += 1
        return CF(self.v + CF._w(o))

    def __radd__(self, o):
        CNT["add"] += 1
        return CF(CF._w(o) + self.v)

    def __sub__(self, o):
        CNT["add"] += 1
        return CF(self.v - CF._w(o))

    def __rsub__(self, o):
        CNT["add"] += 1
        return CF(CF._w(o) - self.v)

    def __mul__(self, o):
        CNT["mul"] += 1
        return CF(self.v * CF._w(o))

    def __rmul__(self, o):
        CNT["mul"] += 1
        return CF(CF._w(o) * self.v)

    def __truediv__(self, o):
        CNT["div"] += 1
        return CF(self.v / CF._w(o))

    def __rtruediv__(self, o):
        CNT["div"] += 1
        return CF(CF._w(o) / self.v)

    def __neg__(self):
        CNT["add"] += 1
        return CF(-self.v)

    def __lt__(self, o):
        CNT["cmp"] += 1
        return self.v < CF._w(o)

    def __le__(self, o):
        CNT["cmp"] += 1
        return self.v <= CF._w(o)

    def __gt__(self, o):
        CNT["cmp"] += 1
        return self.v > CF._w(o)

    def __ge__(self, o):
        CNT["cmp"] += 1
        return self.v >= CF._w(o)

    def __eq__(self, o):
        return self.v == CF._w(o)          # uncounted (asserts/keys)

    def __ne__(self, o):
        return self.v != CF._w(o)          # uncounted (asserts)

    def __hash__(self):
        return hash(self.v)


def cfify(o):
    if isinstance(o, F):
        return CF(o)
    if isinstance(o, tuple):
        return tuple(cfify(x) for x in o)
    if isinstance(o, list):
        return [cfify(x) for x in o]
    return o


def uncf(o):
    if isinstance(o, CF):
        return o.v
    if isinstance(o, tuple):
        return tuple(uncf(x) for x in o)
    if isinstance(o, list):
        return [uncf(x) for x in o]
    return o


def ops_reset():
    OPS["mul"] = OPS["add"] = OPS["cmp"] = 0


def ops_snap():
    return (OPS["mul"], OPS["add"], OPS["cmp"])


def cnt_reset():
    for k in CNT:
        CNT[k] = 0


def cnt_snap():
    return {k: CNT[k] for k in ("mul", "add", "cmp", "div")}


# The itertools aliases (so the copied code above reads verbatim while
# this module also binds the names `product`/`combinations` for its own
# logic — the copies use these aliases).
itertools_product = product
itertools_combinations = combinations


# =====================================================================
# λ135 NEW CODE — the stream→structure derive path (prereg §5 D1–D7)
# =====================================================================

def build_stream(nid, rec112, walls, M):
    """R1 substrate reconstruction: the frozen FING-SC1 stream per net,
    assembled from the frozen λ112 JSON coefficients + the frozen rep's
    wall list (the λ112 serialization path), pinned against the frozen
    anchors. NOT part of the derive path."""
    aff = [F(s) for s in rec112["coeffs"]["affine"]]
    gam = [F(s) for s in rec112["coeffs"]["hinges"]]
    bet = [F(s) for s in rec112["coeffs"]["flats"]]
    assert len(walls) == rec112["n_walls"]
    assert len(gam) == len(walls)
    assert str(M) == rec112["M"]
    assert not rec112["kge4_any"], f"{nid}: k>=4 flat (V7 contingency)"
    entries = []
    for fl, b in zip(rec112["flats"], bet):
        ks = sorted(fl["lines"])
        assert len(ks) == 3, f"{nid}: non-k3 flat entry"
        entries.append((ks[0], ks[1], ks[2], b))
        # cross-anchor: the frozen flat point is the concurrence of the
        # entry's stored lines
        (a1, b1_, c1), (a2, b2_, c2) = walls[ks[0]], walls[ks[1]]
        det = a1 * b2_ - a2 * b1_
        assert det != 0
        x = ((-c1) * b2_ - b1_ * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        assert (str(x), str(y)) == tuple(fl["pt"]), \
            f"{nid}: flat point anchor mismatch"
    b1, s = ser1_bytes_SC1(nid, M, walls, aff, gam, entries)
    assert b1 == rec112["bytes_SC1"], \
        f"{nid}: bytes_SC1 {b1} != frozen {rec112['bytes_SC1']}"
    return {"nid": nid, "M": M, "walls": walls, "aff": aff,
            "hinges": gam, "entries": entries, "bytes": b1, "s": s}


def parse_stream(s):
    """D1: parse the FING-SC1 string per the frozen convention; all
    values to Fractions; internal-consistency asserts."""
    head, rest = s.split(":", 1)
    assert head == "SC1"
    nid, M_s, lines_s, aff_s, hinges_s, flats_s = rest.split("|")
    walls = [tuple(F(v) for v in w.split(","))
             for w in lines_s.split(";")] if lines_s else []
    aff = [F(v) for v in aff_s.split(",")]
    hinges = [F(v) for v in hinges_s.split(";")] if hinges_s else []
    entries = []
    if flats_s:
        for e in flats_s.split(";"):
            ijmb, b = e.split("=")
            i, j, m = (int(t) for t in ijmb.split(","))
            entries.append((i, j, m, F(b)))
    st = {"nid": nid, "M": F(M_s), "walls": walls, "aff": aff,
          "hinges": hinges, "entries": entries}
    # D1 asserts
    n = len(st["walls"])
    assert n == len(st["hinges"]), "walls/hinges length mismatch"
    for w in st["walls"]:
        assert w[0] != 0 or w[1] != 0, "degenerate wall line (0,0,c)"
    seen_triples = []
    for (i, j, m, b) in entries:
        assert len({i, j, m}) == 3, "flat entry with repeated index"
        assert max(i, j, m) < n, "flat index out of range"
        for t in (i, j, m):
            (a, bb, c) = st["walls"][t]
        for prev in seen_triples:
            shared = {i, j, m} & set(prev)
            assert len(shared) <= 1, \
                "k>=4 star structure detected (V7 contingency) — HALT"
        seen_triples.append((i, j, m))
        (a1, b1, c1), (a2, b2, c2) = st["walls"][i], st["walls"][j]
        det = a1 * b2 - a2 * b1
        assert det != 0, "flat entry on parallel lines"
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        for t in (i, j, m):
            (a, bb, c) = st["walls"][t]
            assert a * x + bb * y + c == 0, \
                "stored triple not concurrent (stream inconsistency)"
    return st


def reconstruct_gens(st):
    """D2: per flat entry, rebuild the SC1 generator from the stored
    lines + the frozen public λ103 rule (needs NO net, NO f)."""
    walls = st["walls"]
    gens = []
    for (i, j, m, b) in st["entries"]:
        ks = tuple(sorted((i, j, m)))
        sub_lines = [walls[t] for t in ks]
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        assert det != 0
        FPT = (((-c1) * b2 - b1 * (-c2)) / det,
               (a1 * (-c2) - (-c1) * a2) / det)
        gl, flags, _ = sc1_gens_for_flat(sub_lines, FPT)
        assert len(gl) == 1 and flags["k"] == 3, \
            "non-k3 flat in generator reconstruction"
        assert tuple(ks[t] for t in gl[0]["sub"]) == (i, j, m), \
            "reconstructed generator sub != stored entry triple"
        gens.append(gl[0]["fn"])
    assert len(gens) == len(st["entries"])
    return gens


def make_f_stream(st, gens):
    """D3: the stream expansion evaluator (exact; duck-typed for the
    CF wrapper)."""
    walls = st["walls"]
    aff = st["aff"]
    gam = st["hinges"]
    entries = st["entries"]

    def f(x, y):
        acc = aff[0] + aff[1] * x
        acc = acc + aff[2] * y
        for w in range(len(walls)):
            (a, b, c) = walls[w]
            lv = a * x
            lv = lv + b * y
            lv = lv + c
            av = lv if lv > 0 else -lv
            acc = acc + gam[w] * av
        for (g, e) in zip(gens, entries):
            acc = acc + e[3] * g(x, y)
        return acc
    return f


def enumerate_cells(st):
    """D4: ALL full-dim arrangement cells of the stream's stored wall
    lines on the certified box (zero-hinge walls INCLUDED)."""
    return cells_of(st["walls"], box_cons(st["M"]))


def _cross3(p1, p2, p3):
    return (p2[0] - p1[0]) * (p3[1] - p1[1]) - \
        (p2[1] - p1[1]) * (p3[0] - p1[0])


def _cramer(p1, p2, p3, v1, v2, v3):
    """Exact 3x3 Cramer solve for (t0,t1,tb) with
    t0*x + t1*y + tb = v at the three points. D != 0 asserted by the
    caller."""
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    D = (x1 * (y2 - y3) - y1 * (x2 - x3)
         + (x2 * y3 - x3 * y2))
    t0 = (v1 * (y2 - y3) - y1 * (v2 - v3)
          + (v2 * y3 - v3 * y2)) / D
    t1 = (x1 * (v2 - v3) - v1 * (x2 - x3)
          + (x2 * v3 - x3 * v2)) / D
    tb = (x1 * (y2 * v3 - y3 * v2) - y1 * (x2 * v3 - x3 * v2)
          + v1 * (x2 * y3 - x3 * y2)) / D
    return (t0, t1, tb)


def fit_terms(st, fstr, combos):
    """D5: per-cell affine terms derived from the stream expansion by
    exact interior sampling (3-point fit + full affinity verification).
    NO GLUING of equal-term cells (binding scope declaration)."""
    walls = st["walls"]
    M = st["M"]
    box = box_cons(M)
    cells = []
    for combo in combos:
        cons3 = cons_for(walls, combo, box)
        cons = [((-A, -B), C) for (A, B, C) in cons3]
        cell = {"cons": cons, "combo": combo}
        vs = cell_vertices(cell)
        n = len(vs)
        assert n >= 3
        accx = vs[0][0]
        for p in vs[1:]:
            accx = accx + p[0]
        accy = vs[0][1]
        for p in vs[1:]:
            accy = accy + p[1]
        cx = accx / n
        cy = accy / n
        mids = [((cx + p[0]) * F(1, 2), (cy + p[1]) * F(1, 2))
                for p in vs]
        tri = None
        D = None
        for t in range(n):
            p1, p2, p3 = mids[t], mids[(t + 1) % n], mids[(t + 2) % n]
            d = _cross3(p1, p2, p3)
            if d != 0:
                tri = (t, (t + 1) % n, (t + 2) % n)
                D = d
                break
        assert tri is not None, "no non-collinear midpoint triple?!"
        (t0, t1, tb) = _cramer(mids[tri[0]], mids[tri[1]],
                               mids[tri[2]],
                               fstr(mids[tri[0]][0], mids[tri[0]][1]),
                               fstr(mids[tri[1]][0], mids[tri[1]][1]),
                               fstr(mids[tri[2]][0], mids[tri[2]][1]))
        # affinity verification: every other interior midpoint, every
        # polygon edge-midpoint, every polygon vertex (closed cell)
        def fitted(px, py):
            v = t0 * px
            v = v + t1 * py
            v = v + tb
            return v
        for k2 in range(n):
            if k2 not in tri:
                p = mids[k2]
                assert fitted(p[0], p[1]) == fstr(p[0], p[1]), \
                    "cellwise-affinity check FAILED (interior midpoint)"
            p = ((vs[k2][0] + vs[(k2 + 1) % n][0]) * F(1, 2),
                 (vs[k2][1] + vs[(k2 + 1) % n][1]) * F(1, 2))
            assert fitted(p[0], p[1]) == fstr(p[0], p[1]), \
                "cellwise-affinity check FAILED (edge midpoint)"
            q = vs[k2]
            assert fitted(q[0], q[1]) == fstr(q[0], q[1]), \
                "cellwise-affinity check FAILED (vertex)"
        cell["term"] = ((t0, t1), tb)
        cells.append(cell)
    return cells


def derive_structure(st):
    """The full derive path D2–D6 (parse D1 is separate: string
    splitting is integer/control flow, uncounted — declared). Returns
    (struct, gens, fstr, n_combo_cells)."""
    gens = reconstruct_gens(st)                      # D2
    fstr = make_f_stream(st, gens)                   # D3
    combos = enumerate_cells(st)                     # D4
    cells = fit_terms(st, fstr, combos)              # D5
    struct = build_structure(cells, st["M"])         # D6
    return struct, gens, fstr, len(combos)


def derive_structure_cf(st_plain):
    """The CF-wrapped re-derive (derive-cost measurement): cfified
    stream content through the same path, with per-phase CNT
    snapshots. Asserts the CF structure equals the plain one."""
    st = {"nid": st_plain["nid"], "M": CF(st_plain["M"]),
          "walls": cfify(st_plain["walls"]),
          "aff": cfify(st_plain["aff"]),
          "hinges": cfify(st_plain["hinges"]),
          "entries": [(i, j, m, CF(b))
                      for (i, j, m, b) in st_plain["entries"]]}
    phases = {}
    cnt_reset()
    gens = reconstruct_gens(st)
    phases["d2_gens"] = cnt_snap()
    cnt_reset()
    combos = enumerate_cells(st)
    phases["d4_cells"] = cnt_snap()
    cnt_reset()
    cells = fit_terms(st, make_f_stream(st, gens), combos)
    phases["d5_fits"] = cnt_snap()
    cnt_reset()
    struct = build_structure(cells, st["M"])
    phases["d6_structure"] = cnt_snap()
    return struct, phases


def mean_frac(xs):
    """Exact mean: sum (exact) / len."""
    tot = F(0)
    for v in xs:
        tot += F(v)
    return tot / len(xs)


def median_frac(xs):
    s = sorted(xs)
    n = len(s)
    if n % 2:
        return F(s[n // 2])
    return (F(s[n // 2 - 1]) + F(s[n // 2])) / 2


def process_net(nid, net, rec):
    t_all = time.time()
    # ---- substrate reconstruction (NOT part of derive; frozen data)
    t0 = time.time()
    rep = reps.build(net)
    t_rep = time.time() - t0
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    rec112 = R112[nid]
    stream_rec = build_stream(nid, rec112, walls, M)
    st = parse_stream(stream_rec["s"])          # D1
    # R1 anchors (bytes + coeffs + meta already asserted inside
    # build_stream; the parse must roundtrip the components exactly)
    assert st["walls"] == walls
    assert st["aff"] == [F(s) for s in rec112["coeffs"]["affine"]]
    assert st["hinges"] == [F(s) for s in rec112["coeffs"]["hinges"]]
    assert [(i, j, m, str(b)) for (i, j, m, b) in st["entries"]] == \
        [(e[0], e[1], e[2], str(e[3])) for e in stream_rec["entries"]]
    # ---- G0: the parsed stream expansion reproduces net_eval on the
    # λ112-style 81-point exact sweep (catches any parser/gen error
    # before the registered measurements)
    gens0 = reconstruct_gens(st)
    fstr0 = make_f_stream(st, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            if fstr0(px, py) != reps.net_eval(net, (px, py)):
                mism0 += 1
    assert mism0 == 0, f"{nid}: G0 stream-expansion sweep {mism0} mism."
    rec.update({"M": str(M), "n_walls_stream": len(walls),
                "bytes_SC1": rec112["bytes_SC1"],
                "bytes_region": rec112["bytes_region"],
                "n_flats": rec112["n_flats"], "delta": rec112["delta"],
                "stream_len": stream_rec["bytes"],
                "t_repbuild_s": round(t_rep, 3)})
    # ---- derive (plain Fractions — the real structure)
    t1 = time.time()
    struct, gens, fstr, n_combos = derive_structure(st)
    t_derive = time.time() - t1
    n_cells_d = len(struct["cells"])
    # R4: derived enumeration anchor vs the frozen λ112 arrangement
    # cell count (n_cells_dimS)
    assert n_cells_d == rec112["n_cells_dimS"], \
        f"{nid}: derived cells {n_cells_d} != frozen n_cells_dimS " \
        f"{rec112['n_cells_dimS']}"
    rec["derived_cells"] = n_cells_d
    rec["derived_slabs"] = len(struct["slabs"])
    rec["derived_sum_seps"] = sum(len(s) for s in struct["slabs"])
    rec["derived_lines"] = len({t[0] for t in struct["lines"]})
    # ---- derive cost (CF re-derive; F3 discipline)
    t2 = time.time()
    struct_cf, phases = derive_structure_cf(st)
    t_derive_cf = time.time() - t2
    # CF structure must equal the plain structure
    assert [uncf(x) for x in struct_cf["bs"]] == struct["bs"]
    assert len(struct_cf["slabs"]) == len(struct["slabs"])
    for sa, sb in zip(struct_cf["slabs"], struct["slabs"]):
        assert [uncf(t) for t in sa] == sb
    assert struct_cf["trap"] == struct["trap"]
    for ca, cb in zip(struct_cf["cells"], struct["cells"]):
        assert uncf(ca["term"]) == cb["term"]
        assert all(tuple(uncf(x) for x in a) == b
                   for (a, b) in zip(ca["cons"], cb["cons"]))
    derive_ops = {}
    tot = {"mul": 0, "add": 0, "cmp": 0, "div": 0}
    for k, ph in phases.items():
        derive_ops[k] = ph
        for kk in tot:
            tot[kk] += ph[kk]
    derive_ops["phases_total"] = tot
    derive_ops["total"] = tot["mul"] + tot["add"] + tot["cmp"] \
        + tot["div"]
    rec["derive_ops"] = derive_ops
    rec["derive_ops_total"] = derive_ops["total"]
    rec["t_derive_plain_s"] = round(t_derive, 3)
    rec["t_derive_cf_s"] = round(t_derive_cf, 3)
    # ---- λ115 cells + frozen query set (R2)
    cells115, M115 = rederive_cells(net)
    assert len(cells115) == rep["n_cells"], "BG1: λ115 cell count"
    assert str(M115) == str(M)
    Q, qmeta = make_queries(cells115, M)
    fr = R115[nid]
    assert qmeta == fr["q_counts"], \
        f"{nid}: q_counts {qmeta} != frozen {fr['q_counts']}"
    assert len(Q) == fr["n_query"], "n_query mismatch"
    rec["q_counts"] = qmeta
    rec["n_query"] = len(Q)
    rec["lambda115_cells"] = len(cells115)
    rec["lambda115_slabs"] = fr["n_slabs"]
    rec["lambda115_sum_seps"] = fr["sum_seps"]
    rec["lambda115_lines"] = fr["n_lines"]
    rec["lambda115_build_ops_total"] = fr["build_ops_total"]
    rec["lambda115_Qstar"] = fr["Qstar"]
    rec["lambda115_t_repbuild_s"] = fr["t_repbuild_s"]
    # ---- pass 1: site counters, values, G1 (the kill-bar)
    zero = F(0)
    g1 = {"S": 0, "D": 0, "CNT": 0}
    perq_S = []
    perq_D = []
    vals_S = []
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, sj, sc = eval_S(struct, x1, x2, zero)
        s_ops = ops_snap()
        if sv != f_net:
            g1["S"] += 1
        perq_S.append(s_ops)
        vals_S.append((sv, sj, sc))
        ops_reset()
        dv = eval_D(net.layers, x1, x2, zero)
        d_ops = ops_snap()
        if dv != f_net:
            g1["D"] += 1
        perq_D.append(d_ops)
    rec["g1_pass1"] = g1
    # R3: per-query D ops == the frozen λ115 D column (JSON gives
    # lists; site counters give tuples — compare as lists)
    assert [list(t) for t in perq_D] == fr["perq_ops"]["D"], \
        f"{nid}: R3 per-query D ops != frozen column"
    # ---- pass 2: CF re-eval + independent counter + value equality
    cf_struct_q = {"bs": struct_cf["bs"], "slabs": struct_cf["slabs"],
                   "trap": struct_cf["trap"],
                   "cells": struct_cf["cells"]}
    cf_zero = CF(0)
    for qi, (x1, x2) in enumerate(Q):
        cx1, cx2 = CF(x1), CF(x2)
        cnt_reset()
        ops_reset()
        val = eval_S(cf_struct_q, cx1, cx2, cf_zero)
        site = ops_snap()
        arith = (CNT["mul"], CNT["add"], CNT["cmp"])
        if site != arith:
            g1["CNT"] += 1
        if uncf(val) != vals_S[qi]:
            g1["CNT"] += 1
    rec["g1_pass2_cnt"] = g1["CNT"]
    # ---- red/green validator sensitivity (λ115 discipline, adapted)
    q0 = None
    for p in Q:
        if p in {(F(-4) + F(i, 4), F(-4) + F(j, 4))
                 for i in range(33) for j in range(33)}:
            q0 = p
            break
    if q0 is None:
        q0 = Q[0]
    red = copy.deepcopy(struct)
    bs = red["bs"]
    si = len(bs) - 2
    for idx in range(len(bs) - 1):
        if bs[idx] <= q0[0] < bs[idx + 1]:
            si = idx
            break
    ops_reset()
    _, j0, c0 = eval_S(red, q0[0], q0[1], zero)
    t_orig = red["cells"][red["trap"][si][j0]]["term"]
    diff_cell = None
    for ci, cell in enumerate(red["cells"]):
        if cell["term"] != t_orig:
            diff_cell = ci
            break
    if diff_cell is not None:
        red["trap"][si][j0] = diff_cell
    else:
        ((t0r, t1r), tbr) = red["cells"][red["trap"][si][j0]]["term"]
        red["cells"][red["trap"][si][j0]]["term"] = \
            ((t0r + 1, t1r), tbr)
    n_red = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, _, _ = eval_S(red, x1, x2, zero)
        if sv != f_net:
            n_red += 1
    if n_red == 0 and diff_cell is not None:
        red = copy.deepcopy(struct)
        ((t0r, t1r), tbr) = red["cells"][red["trap"][si][j0]]["term"]
        red["cells"][red["trap"][si][j0]]["term"] = ((t0r + 1, t1r), tbr)
        n_red = 0
        for (x1, x2) in Q:
            f_net = reps.net_eval(net, (x1, x2))
            ops_reset()
            sv, _, _ = eval_S(red, x1, x2, zero)
            if sv != f_net:
                n_red += 1
    rec["redgreen_mismatches"] = n_red
    assert n_red >= 1, f"{nid}: red/green failed to fire"
    # ---- aggregates + the frozen-column joins
    tot_S = [a + b + c for (a, b, c) in perq_S]
    mean_S_d = mean_frac(tot_S)
    rec["perq_ops_S"] = perq_S
    rec["mean_S_derived"] = str(mean_S_d)
    rec["median_S_derived"] = str(median_frac(tot_S))
    rec["max_S_derived"] = max(tot_S)
    rec["split_mean_S_derived"] = [
        str(mean_frac([t[0] for t in perq_S])),
        str(mean_frac([t[1] for t in perq_S])),
        str(mean_frac([t[2] for t in perq_S]))]
    # frozen exact means recomputed from the frozen per-query columns
    tot_S_fr = [a + b + c for (a, b, c) in fr["perq_ops"]["S"]]
    tot_D_fr = [a + b + c for (a, b, c) in fr["perq_ops"]["D"]]
    mean_S_fr = mean_frac(tot_S_fr)
    mean_D_fr = mean_frac(tot_D_fr)
    assert mean_D_fr == F(fr["ops_net_model"]) == 24, \
        f"{nid}: frozen mean_D {mean_D_fr} != 24"
    # display-precision cross-check of the frozen float strings
    assert abs(float(mean_S_fr) - float(fr["mean_S"])) < 1e-9
    assert abs(float(mean_D_fr) - float(fr["mean_D"])) < 1e-9
    rec["mean_S_frozen_exact"] = str(mean_S_fr)
    rec["mean_D_frozen_exact"] = str(mean_D_fr)
    # ---- provenance sensitivity datum (NON-GATING, prereg §10): the
    # frozen λ115 S column rebuilt under the FIXED merge — the λ115
    # committed merge_intervals had the chain-drop (see the dated
    # BUGFIX in merge_intervals); this measures whether the frozen
    # column this lane's bars read against is affected by it
    try:
        struct115f = build_structure(cells115, M)
        perq_S115f = []
        for (x1, x2) in Q:
            ops_reset()
            eval_S(struct115f, x1, x2, zero)
            perq_S115f.append(ops_snap())
        mean_S115f = mean_frac([a + b + c for (a, b, c) in perq_S115f])
        slabs115f = len(struct115f["slabs"])
        seps115f = sum(len(s) for s in struct115f["slabs"])
        rec["lambda115_refixed_mean_S"] = str(mean_S115f)
        rec["lambda115_refixed_slabs"] = slabs115f
        rec["lambda115_refixed_sum_seps"] = seps115f
        rec["frozen_S_merge_affected"] = bool(
            mean_S115f != mean_S_fr or slabs115f != fr["n_slabs"]
            or seps115f != fr["sum_seps"])
    except AssertionError as e:
        rec["lambda115_refixed_mean_S"] = None
        rec["frozen_S_merge_affected"] = "BUILD FAIL: %s" % e
    # ---- the per-net bar columns (exact Fractions; read only)
    rec["both_axes_register"] = bool(
        rec112["bytes_SC1"] < rec112["bytes_region"]
        and mean_S_d < mean_D_fr)
    rec["stream_insuff_net"] = bool(mean_S_d != mean_S_fr)
    rec["compile_lose_net"] = bool(
        derive_ops["total"] > fr["build_ops_total"])
    rec["S2a_net"] = bool(
        rec112["bytes_SC1"] <= rec112["bytes_region"]
        and mean_S_d <= mean_S_fr)
    rec["S2b_net"] = bool(mean_S_d <= mean_S_fr)
    # amortization datum Q*' (derive-cost discipline, F3)
    if mean_D_fr > mean_S_d:
        rec["Qstar_derived"] = str(
            F(derive_ops["total"]) / (mean_D_fr - mean_S_d))
    else:
        rec["Qstar_derived"] = None
    rec["t_total_s"] = round(time.time() - t_all, 3)
    return rec


# ------------------------------------------------------------ self-test --

def self_test():
    """Brought-up checks (declared): the Cramer solver recovers a known
    affine function; parse→ser1 roundtrips a toy stream; cells_of
    reproduces a known toy arrangement."""
    # Cramer
    p1, p2, p3 = (F(1, 3), F(-2)), (F(5), F(7, 2)), (F(-1, 4), F(11))
    f = lambda x, y: F(7, 5) * x - F(3) * y + F(2, 9)
    (t0, t1, tb) = _cramer(p1, p2, p3,
                           f(*p1), f(*p2), f(*p3))
    assert (t0, t1, tb) == (F(7, 5), F(-3), F(2, 9))
    # parse roundtrip
    walls = [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
             (F(1), F(1), F(0))]
    entries = [(0, 1, 2, F(1, 2))]
    b, s = ser1_bytes_SC1("toy", F(4), walls,
                          [F(0), F(1), F(-1)],
                          [F(1), F(0), F(2)], entries)
    st = parse_stream(s)
    assert st["walls"] == walls and st["M"] == F(4)
    assert st["aff"] == [F(0), F(1), F(-1)]
    assert st["hinges"] == [F(1), F(0), F(2)]
    assert st["entries"] == [(0, 1, 2, F(1, 2))]
    # cells_of on the toy: 3 concurrent lines through origin on
    # [-4,4]^2 -> 6 full-dim cones
    cs = cells_of(walls, box_cons(F(4)))
    assert len(cs) == 6, f"toy cone count {len(cs)} != 6"
    print("self-test OK", flush=True)


# ---------------------------------------------------------------- main ----

def main():
    t0 = time.time()
    print("λ135 S-FORM — the stream→structure derive + both-axes census\n",
          flush=True)
    self_test()
    nets = list(PRIMARY)
    if SMOKE:
        nets = nets[:1]
    results = {}
    for k in nets:
        nid = "rand%02d" % k
        print("NET %s" % nid, flush=True)
        net = fc1.random_net(k)[0]
        rec = {"net": nid, "sizes": list(net.sizes)}
        try:
            process_net(nid, net, rec)
        except AssertionError as e:
            rec["status"] = "FAIL: %s" % e
            print("  FAIL: %s" % e, flush=True)
            results[nid] = rec
            continue
        rec["status"] = "ok"
        print("  cells %d (λ115 %d) slabs %d Σseps %d |Q| %d "
              "mean_S' %s | frozen S %s | D %s | derive_ops %d "
              "(λ115 build %d)"
              % (rec["derived_cells"], rec["lambda115_cells"],
                 rec["derived_slabs"], rec["derived_sum_seps"],
                 rec["n_query"], rec["mean_S_derived"][:10],
                 rec["mean_S_frozen_exact"][:10],
                 rec["mean_D_frozen_exact"],
                 rec["derive_ops_total"],
                 rec["lambda115_build_ops_total"]), flush=True)
        results[nid] = rec
    # ---- bar readings (gating bars from the frozen prereg; read both
    # ways, never shopped)
    ok = [r for r in results.values() if r.get("status") == "ok"]
    n_ok = len(ok)
    g1_clean = all(r["g1_pass1"]["S"] == 0 and r["g1_pass1"]["D"] == 0
                   and r["g1_pass2_cnt"] == 0 for r in ok)
    bars = {
        "n_ok": n_ok,
        "g1_clean": g1_clean,
        "BAR_BOTH_AXES": {
            "count": sum(1 for r in ok if r["both_axes_register"]),
            "threshold": 20, "denominator": 28},
        "BAR_STREAM_INSUFFICIENT": {
            "count": sum(1 for r in ok if r["stream_insuff_net"]),
            "threshold": 8, "denominator": 28,
            "g1_clean_required": True},
        "BAR_COMPILE_LOSE": {
            "count": sum(1 for r in ok if r["compile_lose_net"]),
            "threshold": 20, "denominator": 28},
        "SECONDARY_S2a": {
            "count": sum(1 for r in ok if r["S2a_net"]),
            "threshold": 20, "denominator": 28},
        "SECONDARY_S2b_matches_or_improves": {
            "count": sum(1 for r in ok if r["S2b_net"])},
    }
    out = {"results": results, "bars": bars,
           "wallclock_s": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(HERE, "results-l135.json"), "w"),
              indent=1)
    print("\nBARS: %s" % json.dumps(bars), flush=True)
    print("results -> results-l135.json (%.0fs total)"
          % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
