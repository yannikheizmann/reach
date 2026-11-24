#!/usr/bin/env python3
"""λ148 (unit 164) — C-2 FUNC-STREAM (wave-8 register §C-2): the
κ_v-reduced canonical FING-SC1 stream — value-minimal substrate
(storage AND compile) or the minimality boundary.

PREREGISTRATION: report.md in this directory, frozen at commit d76208f
BEFORE this implementation existed. The four frozen bars
(BAR-REDUCE-WIN / BAR-RECOVERS-S (secondary, non-gating) /
BAR-MINIMAL-ALREADY / BAR-VALUE-KILL), the falsifiers F1/F2/F3, the
flag ROUTE (§5.0: the λ134 machinery runs DIRECTLY — the primaries are
NOT in the census universe), the box-scope ruling (§5.1: reduction
decides on the stream's own CERTIFIED box; census-box flags are the L0
cross-check column), the L0/L1/L2 operationalization, the verification
battery R1-R5 + G1/G1.2/G1.3 + V-red-dim/V-nochange/V-aff, and the
cost budget are ALL frozen there. This file implements exactly that
prereg.

MACHINERY PROVENANCE (the λ145 precedent — assembled programmatically
from the exact line ranges of the substrate files, copied VERBATIM with
dated provenance, never imported-statefully; copied 2026-11-22, this
lane; the splice is marked by >>>SPLICE blocks below and was verified
by grep after assembly):
  - audits/lambda135-s-form/l135_sform.py l.87-867: the full λ112/λ115
    machinery copy that lane carried (line_points … ser1_bytes_SC1,
    lcg_stream … cnt_snap, incl. the dated merge_intervals BUGFIX),
    plus l.870-1142: the λ135 derive path (build_stream/parse_stream/
    reconstruct_gens/make_f_stream/enumerate_cells/fit_terms/
    derive_structure/derive_structure_cf + mean_frac/median_frac).
  - audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py
    l.164-321 (shared_edge_nondeg/rank_exact/dim_S/cell_poly/
    cell_constraint_pts/solve_exact/hinge_fns), l.618-642
    (verify_rule_determinism), l.649-657 (fmt_frac), l.670-698
    (ser2_bytes_SC1) — the pieces the λ135 copy does NOT carry, needed
    for the reduced-stream re-solve.
  - audits/lambda134-wallkey-kv/kv_probe.py l.62-398: the κ_v block
    (M_BOX/canonical_line/clip_interval/seg_of_line/seg_point/seg_t/
    line_intersect/state_masked_forms/origin_lines/STATES/_gcd3/
    norm_line/_side_piece/kv_wall_jump/kv_census) + the F1 direct route
    (f_eval/direct_jump).
  DECLARED ADAPTATIONS (each marked ADAPTED at its site, never
  silent): (i) kv_census_boxed = kv_census with ONLY the box bounds
  flowing through seg_of_line's existing lo/hi parameters (prereg §5.1)
  — no new decision logic; plus segs/onbox/forms bookkeeping returns
  for the R5 audit. (ii) Nothing else.
  - Frozen loaders imported UNMODIFIED:
    experiments/exp-028-hinge-expansions/run_fc1.py (main-guard
    verified; sys.dont_write_bytecode set). probe_l92.py and
    l78-fg-p1-verify2.py are NEVER imported (stateful module-level
    execution; no path here reaches them).
  - NEW code (this lane's own, measurement-only): params_of,
    kv_census_boxed, r5_audit_wall, enumerate_flats (λ112
    build_sc1_form l.805-823 logic), fg_sweep/fg3_points,
    build_reduced_form (the λ112 build_sc1_form pipeline on the reduced
    line set), process_net, main. No bar logic may be touched by any
    bring-up fix (the λ112/λ135 discipline).

EXACTNESS: exact Fractions in every decision path; no float anywhere in
values, flags, or bar comparisons. Op accounting: the frozen λ115
site-counter convention + the independent CF arithmetic-level counter
(G1.2); derive (build-only) div tallied separately, exactly as λ115's
build_ops convention.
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
L135 = os.path.join(R, "audits", "lambda135-s-form")

SMOKE = ("smoke" in sys.argv)

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]          # exp-038
LCG_SEED_Q = 20261121          # λ115's frozen query-set LCG seed
W_BOX = F(4)                   # the census box side (== λ134 M_BOX)

_product = product             # the λ134 block's itertools alias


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
with open(os.path.join(L135, "results-l135.json")) as fh:
    R135 = json.load(fh)["results"]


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
# <<<SPLICE L135_MACHINERY<<<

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
# <<<SPLICE L135_DERIVE<<<

def shared_edge_nondeg(lines, combo, i, box):
    a, b, c = lines[i]
    p0, _ = line_points(a, b, c)
    d = (-b, a)
    cons = cons_for(lines, combo, box)
    lo, hi = None, None
    for k, (A, B, C) in enumerate(cons):
        if k == i:
            continue
        lhs = A * d[0] + B * d[1]
        rhs = -(A * p0[0] + B * p0[1] + C)
        if lhs == 0:
            if rhs > 0:
                return False
            continue
        t = rhs / lhs
        if lhs > 0:
            lo = t if lo is None else max(lo, t)
        else:
            hi = t if hi is None else min(hi, t)
    if lo is None and hi is None:
        return True
    if lo is None or hi is None:
        return False
    return hi > lo


def rank_exact(rows, ncols):
    mat = [r[:] for r in rows]
    rk, col = 0, 0
    nr = len(mat)
    while rk < nr and col < ncols:
        piv = None
        for r in range(rk, nr):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for r in range(rk + 1, nr):
            f = mat[r][col] / pv
            if f:
                for cc in range(col, ncols):
                    mat[r][cc] -= f * mat[rk][cc]
        rk += 1
        col += 1
    return rk


def dim_S(lines, box):
    cells = cells_of(lines, box)
    idx = {c: k for k, c in enumerate(cells)}
    ncell = len(cells)
    rows = []
    nedges = 0
    for ci, combo in enumerate(cells):
        for i in range(len(lines)):
            if combo[i] == 0:
                continue
            other = combo[:i] + (0,) + combo[i + 1:]
            if other not in idx:
                continue
            oj = idx[other]
            if not shared_edge_nondeg(lines, combo, i, box):
                continue
            nedges += 1
            p1, p2 = line_points(*lines[i])
            for p in (p1, p2):
                row = [F(0)] * (3 * ncell)
                row[3 * ci] = p[0]
                row[3 * ci + 1] = p[1]
                row[3 * ci + 2] = F(1)
                row[3 * oj] = -p[0]
                row[3 * oj + 1] = -p[1]
                row[3 * oj + 2] = F(-1)
                rows.append(row)
    rk = rank_exact(rows, 3 * ncell)
    return 3 * ncell - rk, ncell, nedges


def cell_poly(lines, combo, box):
    """Closed-cell polygon vertices of one cell (feasible pairwise
    intersections of the cell's constraints, deduped). (NEW this
    session; same vertex logic as the λ103 cell_constraint_pts.)"""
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
    return list(dict.fromkeys(pts))


def cell_constraint_pts(lines, box):
    pts = []
    for combo in cells_of(lines, box):
        vs = cell_poly(lines, combo, box)
        if len(vs) >= 3:
            cen = (sum(p[0] for p in vs) / len(vs),
                   sum(p[1] for p in vs) / len(vs))
            pts.extend(vs + [cen])
    return list(dict.fromkeys(pts))


def solve_exact(basis_fns, f, pts):
    """Exact overdetermined solve: f(q) = sum_j c_j * basis_fns[j](q)
    over all constraint points. (λ103 copy, verbatim.)"""
    rows = []
    for q in pts:
        rows.append([bf(*q) for bf in basis_fns] + [f(*q)])
    ncols = len(basis_fns)
    mat = [r[:] for r in rows]
    nr = len(mat)
    rk, col = 0, 0
    while rk < nr and col < ncols:
        piv = None
        for r in range(rk, nr):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for r in range(nr):
            if r != rk and mat[r][col] != 0:
                fctr = mat[r][col] / pv
                for cc in range(col, ncols + 1):
                    mat[r][cc] -= fctr * mat[rk][cc]
        rk += 1
        col += 1
    inconsistent = any(all(v == 0 for v in row[:ncols])
                       and row[ncols] != 0 for row in mat)
    coeffs = [None] * ncols
    for row in mat:
        nz = [i for i, v in enumerate(row[:ncols]) if v != 0]
        if len(nz) == 1 and coeffs[nz[0]] is None:
            coeffs[nz[0]] = row[ncols] / row[nz[0]]
    return (not inconsistent), rk, coeffs, len(rows)


def hinge_fns(lines):
    return [(lambda x, y: F(1)),
            (lambda x, y: x),
            (lambda x, y: y)] + \
           [(lambda x, y, l=l: abs(l[0] * x + l[1] * y + l[2]))
            for l in lines]

def verify_rule_determinism(lines_at_flat, FPT):
    """The λ103 C1-B5 check, per flat, on the RAW rule picks (the SC1
    normalization's sign is a frozen-order convention datum — see the
    module docstring): the rule's chosen generators are invariant
    under input line relabelings, compared as FUNCTIONS on an exact
    grid around the flat."""
    base, _, _ = sc1_gens_for_flat(lines_at_flat, FPT)
    k = len(lines_at_flat)
    if k == 3:
        perms = [(1, 0, 2), (2, 1, 0), (0, 2, 1)]
    else:
        perms = [tuple(reversed(range(k))),
                 (1, 0) + tuple(range(2, k))]
    grid = [(FPT[0] + F(a, 3), FPT[1] + F(b, 5))
            for a in (-2, -1, 1, 2) for b in (-2, -1, 1, 2)]
    for pm in perms:
        rel = [lines_at_flat[i] for i in pm]
        alt, _, _ = sc1_gens_for_flat(rel, FPT)
        if len(alt) != len(base):
            return False
        for (g1, g2) in zip(base, alt):
            if any(g1["raw"](x, y) != g2["raw"](x, y)
                   for (x, y) in grid):
                return False
    return True

def fmt_frac(q):
    """S2's independent fraction formatter: built from (numerator,
    denominator) integers, NOT str(Fraction)."""
    q = F(q)
    n, d = q.numerator, q.denominator
    if d == 1:
        return str(n)
    return "%d/%d" % (n, d)


def ser2_bytes_SC1(nid, M, walls, aff, gam, flat_entries):
    """S2: token-wise ARITHMETIC accounting (independent formatter,
    combinatorial separator count; never builds the string)."""
    total = 4                                  # "SC1:"
    total += len(nid)
    total += 5                                 # the five "|" separators
    total += len(fmt_frac(M))
    nw = len(walls)
    for w in walls:
        total += len(fmt_frac(w[0])) + 1 + len(fmt_frac(w[1])) + 1 \
            + len(fmt_frac(w[2]))
    if nw:
        # BUGFIX (recorded): the wall loop above already counts the two
        # intra-wall commas (+1+1 per wall); the first draft added
        # 2*nw again here (double-count). Only the BETWEEN-wall
        # semicolons belong here.
        total += (nw - 1)                      # semicolons between walls
    total += len(fmt_frac(aff[0])) + 1 + len(fmt_frac(aff[1])) + 1 \
        + len(fmt_frac(aff[2]))
    for g in gam:
        total += len(fmt_frac(g))
    if nw:
        total += (nw - 1)
    for (i, j, m, b) in flat_entries:
        total += len(str(i)) + 1 + len(str(j)) + 1 + len(str(m)) \
            + 1 + len(fmt_frac(b))
    if flat_entries:
        total += (len(flat_entries) - 1)
    return total
# <<<SPLICE L112_EXTRA<<<

M_BOX = F(4)          # census box [-4,4]^2 (base_rate_census.py l.87)

# ---------------- copied VERBATIM (provenance in module docstring) --------

def canonical_line(a1, a2, c):
    """reps.py l.96-101, verbatim (via base_rate_census.py l.192-196)."""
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


def origin_lines(params_n):
    """base_rate_census.py l.336-351, verbatim (the candidate inventory:
    L1 unit walls + per-L1-state live-reader mask lines, canonicalized)."""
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

# ------------------------- κ_v core (this lane) ---------------------------

STATES = tuple(_product((0, 1), repeat=2))


def _gcd3(a, b, c):
    a, b, c = abs(a), abs(b), abs(c)
    while b:
        a, b = b, a % b
    while c:
        a, c = c, a % c
    return a


def norm_line(a1, a2, c):
    """Primitive normalization of a line: scale to coprime integers and
    apply the canonical sign convention.  Unique key per GEOMETRIC line
    (canonical_line alone fixes only the sign — (0,2,2) and (0,4,4) are
    the same line y=-1; the census stores such a line once, via its
    term-change adjacency, in whichever scale the producing form had).
    Returns None for degenerate (0-normal) tuples."""
    if (a1, a2) == (F(0), F(0)):
        return None
    dl = (a1.denominator * a2.denominator
          // _gcd3(a1.denominator, a2.denominator, 0))
    dl = dl * c.denominator // _gcd3(dl, c.denominator, 0)
    A1, A2, C = int(a1 * dl), int(a2 * dl), int(c * dl)
    g = _gcd3(A1, A2, C)
    assert g > 0
    return canonical_line(F(A1 // g), F(A2 // g), F(C // g))


def _side_piece(line, p, sigma, forms, W1, b1, outw):
    """The one-sided affine piece of f on side sigma of `line` at p.

    p: an interior point of a wall subsegment (on no other inventory
    line — guaranteed by cut construction).  Returns (a, c, state_ok):
    the affine piece a.x + c of f on the side sigma*normal, plus the
    exact continuity self-check flag (c must satisfy a.p + c = f(p)).
    Exact rational algebra only (F3).
    """
    a1n, a2n = line[0], line[1]
    # ---- L1 states on side sigma at p
    s = []
    for i in range(2):
        v = F(W1[i][0]) * p[0] + F(W1[i][1]) * p[1] + F(b1[i])
        if v > 0:
            s.append(1)
        elif v < 0:
            s.append(0)
        else:
            # p lies on unit i's L1 wall: must be THIS line (interior
            # point of the subsegment).  Sign on side sigma:
            d = sigma * (F(W1[i][0]) * a1n + F(W1[i][1]) * a2n)
            if d == 0:
                # degenerate zero-row unit (pre == 0 identically):
                # h_i = ReLU(0) = 0 either way; state immaterial (the
                # masked forms coincide).  Treat as inactive.
                assert (F(W1[i][0]), F(W1[i][1])) == (F(0), F(0))
                s.append(0)
            else:
                s.append(1 if d > 0 else 0)
    st = tuple(s)
    fs = forms[st]
    # ---- reader states under st + f's affine piece on this side
    a0 = F(0); a1c = F(0); cc = F(0)
    for j in range(2):
        if F(outw[j]) == 0:
            continue                      # dead reader: no f contribution
        (r0, r1, bb) = fs[j]
        if (r0, r1) == (F(0), F(0)):
            # reader pre-activation constant bb on this side-cell
            if bb > 0:
                cc += F(outw[j]) * bb
            continue
        v = r0 * p[0] + r1 * p[1] + bb
        if v == 0:
            # p on reader j's mask line under state st: must be THIS line
            d = sigma * (r0 * a1n + r1 * a2n)
            if d == 0:
                # mask line crosses `line` transversally at p — impossible
                # for an interior subsegment point (cut construction).
                raise AssertionError("interior point on foreign mask line")
            active = d > 0
        else:
            active = v > 0
        if active:
            a0 += F(outw[j]) * r0
            a1c += F(outw[j]) * r1
            cc += F(outw[j]) * bb
    return (a0, a1c, cc), st


def kv_wall_jump(line, p, forms, W1, b1, outw):
    """Exact two-sided gradient jump of f across `line` at interior point p.

    Returns ((d0, d1), continuity_ok): the gradient difference of the two
    one-sided affine pieces (κ_v's sides_jump; sign convention:
    side +1 minus side -1), and the exact continuity self-check
    (f must agree on the wall: a+.p + c+ == a-.p + c-).
    """
    (ap0, ap1, cp), stp = _side_piece(line, p, 1, forms, W1, b1, outw)
    (am0, am1, cm), stm = _side_piece(line, p, -1, forms, W1, b1, outw)
    cont = (ap0 * p[0] + ap1 * p[1] + cp) == (am0 * p[0] + am1 * p[1] + cm)
    return ((ap0 - am0, ap1 - am1), cont), (stp, stm)


def kv_census(params_n):
    """κ_v per net: the exact parameter-side functional-wall census on
    the census box [-4,4]^2.  Returns a dict:
      walls: {canonical line tuple: {"functional": bool, "n_subseg": int,
                                     "n_zero_jump_subseg": int,
                                     "pieces": [[u, v, d0, d1], ...]}}
      n_functional, n_walls_onbox
    pieces carries per-subsegment (u, v, gradient-difference) — the λ137
    SHEAF-PREV sidecar (composition note, report §9).
    """
    W1 = [[F(x) for x in params_n[0][0]], [F(x) for x in params_n[0][1]]]
    b1 = [F(x) for x in params_n[1]]
    W2 = [[F(x) for x in params_n[2][0]], [F(x) for x in params_n[2][1]]]
    b2 = [F(x) for x in params_n[3]]
    outw = [F(x) for x in params_n[4]]
    P = (W1, b1, W2, b2, outw)

    forms = {s: state_masked_forms(W1, b1, W2, b2, s) for s in STATES}
    L1set, L2set = origin_lines(P)
    inv = set()
    for ln in (L1set | L2set):
        nl = norm_line(*ln)
        if nl is not None:            # drop degenerate zero-normal tuples
            inv.add(nl)
    segs = {}
    for line in inv:
        segs[line] = seg_of_line(line)
    onbox = [ln for ln in sorted(inv) if segs[ln] is not None]

    cuts = {ln: set() for ln in onbox}
    for i, li in enumerate(onbox):
        for lj in onbox[i + 1:]:
            q = line_intersect(li, lj)
            if q is None:
                continue
            si, sj = segs[li], segs[lj]
            if (si["tlo"] <= seg_t(si, q) <= si["thi"] and
                    sj["tlo"] <= seg_t(sj, q) <= sj["thi"]):
                cuts[li].add(seg_t(si, q))
                cuts[lj].add(seg_t(sj, q))

    walls = {}
    n_functional = 0
    for ln in onbox:
        sg = segs[ln]
        ts = sorted(set([sg["tlo"], sg["thi"]]) | cuts[ln])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        functional = False
        n_zero = 0
        pieces = []
        for (u, v) in subs:
            t = (u + v) / 2          # interior midpoint (never a cut)
            p = seg_point(sg, t)
            ((d0, d1), cont), _sts = kv_wall_jump(ln, p, forms, W1, b1, outw)
            assert cont, "continuity self-check failed (F1-class)"
            pieces.append([u, v, d0, d1])
            if (d0, d1) != (F(0), F(0)):
                functional = True
            else:
                n_zero += 1
        walls[ln] = {"functional": functional,
                     "n_subseg": len(subs),
                     "n_zero_jump_subseg": n_zero,
                     "pieces": pieces}
        if functional:
            n_functional += 1
    return {"walls": walls, "n_functional": n_functional,
            "n_walls_onbox": len(onbox),
            "inventory": sorted(inv)}


# --------------------- direct exact f-evaluation (F1 audit) ----------------

def f_eval(P, x):
    """Direct exact f evaluation from parameters (no affine machinery)."""
    W1, b1, W2, b2, outw = P
    h = [max(W1[k][0] * x[0] + W1[k][1] * x[1] + b1[k], F(0))
         for k in range(2)]
    g = [max(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j], F(0))
         for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]


def direct_jump(P, inv_lines, ln, p):
    """Direct exact normal-derivative jump of f across wall `ln` at p,
    by PURE f-evaluation at ε-offsets (no κ_v affine machinery in the
    decision).  The offset segments [p, p±2εn] are verified exactly to
    cross no inventory line (all L1 walls + all live-reader mask lines,
    box membership irrelevant — dead-reader lines are excluded from the
    inventory and cannot affect f, which is affine across them).

    Returns (jump, eps) with jump = (a₊−a₋)·n computed as
      (f(p+2εn)−f(p+εn))/ε + (f(p−2εn)−f(p−εn))/ε,
    or None if p lies ON a foreign inventory line (measure-zero
    coincidence — the point is skipped and counted)."""
    n = (ln[0], ln[1])
    for l2 in inv_lines:
        if l2 == ln:
            continue
        if l2[0] * p[0] + l2[1] * p[1] + l2[2] == 0:
            return None
    eps = F(1)
    while True:
        ok = True
        for l2 in inv_lines:
            if l2 == ln:
                continue
            g0 = l2[0] * p[0] + l2[1] * p[1] + l2[2]
            s0 = g0 > 0
            for sigma in (1, -1):
                for k in (1, 2):
                    g = (l2[0] * (p[0] + sigma * k * eps * n[0])
                         + l2[1] * (p[1] + sigma * k * eps * n[1])
                         + l2[2])
                    if g == 0 or (g > 0) != s0:
                        ok = False
        if ok:
            break
        eps = eps / 2
        assert eps.denominator < 2 ** 200, "eps search diverged"
    dplus = (f_eval(P, (p[0] + 2 * eps * n[0], p[1] + 2 * eps * n[1]))
             - f_eval(P, (p[0] + eps * n[0], p[1] + eps * n[1]))) / eps
    dminus = (f_eval(P, (p[0] - 2 * eps * n[0], p[1] - 2 * eps * n[1]))
              - f_eval(P, (p[0] - eps * n[0], p[1] - eps * n[1]))) / eps
    # a₊·n = dplus; a₋·n = −dminus  ⟹  jump = (a₊−a₋)·n = dplus + dminus
    return dplus + dminus, eps
# <<<SPLICE KV134<<<


# =====================================================================
# λ148 NEW CODE (this lane's own, measurement-only; prereg §5)
# =====================================================================

def params_of(net):
    """(W1, b1, W2, b2, outw) exact-Fraction parameter tuple in the
    λ134 convention (state_masked_forms/origin_lines/f_eval)."""
    (W1, b1), (W2, b2), (W3, b3) = net.layers[0], net.layers[1], net.layers[2]
    assert len(W1) == 2 and len(W2) == 2 and len(W3) == 1
    assert all(F(x) == 0 for x in b3), "out bias != 0 (unanticipated)"
    return ([[F(x) for x in W1[0]], [F(x) for x in W1[1]]],
            [F(x) for x in b1],
            [[F(x) for x in W2[0]], [F(x) for x in W2[1]]],
            [F(x) for x in b2],
            [F(x) for x in W3[0]])


def kv_census_boxed(params_n, lo, hi):
    """ADAPTED AT SITE (λ148, declared): kv_census (kv_probe.py
    l.272-341) VERBATIM with ONLY the box bounds flowing through
    seg_of_line's existing lo/hi parameters (prereg §5.1) — no new
    decision logic; the inventory, dedup, cuts and midpoint decisions
    are unchanged. Additionally returns segs/onbox/forms (bookkeeping
    for the R5 direct-route audit)."""
    W1 = [[F(x) for x in params_n[0][0]], [F(x) for x in params_n[0][1]]]
    b1 = [F(x) for x in params_n[1]]
    W2 = [[F(x) for x in params_n[2][0]], [F(x) for x in params_n[2][1]]]
    b2 = [F(x) for x in params_n[3]]
    outw = [F(x) for x in params_n[4]]
    P = (W1, b1, W2, b2, outw)

    forms = {s: state_masked_forms(W1, b1, W2, b2, s) for s in STATES}
    L1set, L2set = origin_lines(P)
    inv = set()
    for ln in (L1set | L2set):
        nl = norm_line(*ln)
        if nl is not None:            # drop degenerate zero-normal tuples
            inv.add(nl)
    segs = {}
    for line in inv:
        segs[line] = seg_of_line(line, lo, hi)      # ADAPTED: box bounds
    onbox = [ln for ln in sorted(inv) if segs[ln] is not None]

    cuts = {ln: set() for ln in onbox}
    for i, li in enumerate(onbox):
        for lj in onbox[i + 1:]:
            q = line_intersect(li, lj)
            if q is None:
                continue
            si, sj = segs[li], segs[lj]
            if (si["tlo"] <= seg_t(si, q) <= si["thi"] and
                    sj["tlo"] <= seg_t(sj, q) <= sj["thi"]):
                cuts[li].add(seg_t(si, q))
                cuts[lj].add(seg_t(sj, q))

    walls = {}
    n_functional = 0
    for ln in onbox:
        sg = segs[ln]
        ts = sorted(set([sg["tlo"], sg["thi"]]) | cuts[ln])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        functional = False
        n_zero = 0
        pieces = []
        for (u, v) in subs:
            t = (u + v) / 2          # interior midpoint (never a cut)
            p = seg_point(sg, t)
            ((d0, d1), cont), _sts = kv_wall_jump(ln, p, forms, W1, b1, outw)
            assert cont, "continuity self-check failed (F1-class)"
            pieces.append([u, v, d0, d1])
            if (d0, d1) != (F(0), F(0)):
                functional = True
            else:
                n_zero += 1
        walls[ln] = {"functional": functional,
                     "n_subseg": len(subs),
                     "n_zero_jump_subseg": n_zero,
                     "pieces": pieces}
        if functional:
            n_functional += 1
    return {"walls": walls, "n_functional": n_functional,
            "n_walls_onbox": len(onbox), "inventory": sorted(inv),
            "segs": segs, "onbox": onbox, "lo": lo, "hi": hi}


def r5_audit_wall(P, inv, kvbox, key):
    """R5 (prereg §5.2/§8): the λ134 F1 direct exact f-evaluation jump
    test at EVERY subsegment midpoint of this wall's box-clipped
    segment under this box scope (the same cut construction the κ_v
    census used). Skips only for exactly-on-foreign-line coincidences
    (direct_jump's None), recorded per wall (the λ134 F1 convention).
    Returns the direct-route functional flag + per-point agreement with
    kv_wall_jump's gradient jump."""
    d = kvbox["walls"].get(key)
    if d is None:
        return {"onbox": False}
    seg = kvbox["segs"][key]
    n_pts = 0
    n_agree = 0
    n_skip = 0
    direct_func = False
    for (u, v, d0, d1) in d["pieces"]:
        p = seg_point(seg, (u + v) / 2)
        res = direct_jump(P, inv, key, p)
        if res is None:
            n_skip += 1
            continue
        (j_dir, _eps) = res
        n_pts += 1
        if d0 * key[0] + d1 * key[1] == j_dir:
            n_agree += 1
        if j_dir != 0:
            direct_func = True
    agree = (n_pts > 0 and n_agree == n_pts
             and direct_func == d["functional"])
    status = ("agree" if agree else
              ("skip-limited" if n_pts == 0 else "disagree"))
    return {"onbox": True, "n_subseg": d["n_subseg"], "n_pts": n_pts,
            "n_agree": n_agree, "n_skip": n_skip,
            "kv_functional": d["functional"],
            "direct_functional": direct_func,
            "status": status}


def enumerate_flats(walls, M):
    """In-box concurrences of >= 3 lines on the certified box, sorted
    (x_F, y_F)-then-indices. (λ112 build_sc1_form l.805-823, verbatim
    logic.)"""
    n = len(walls)
    cand = {}
    for i, j in itertools_combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        if abs(x) <= M and abs(y) <= M:
            cand.setdefault((x, y), set()).update([i, j])
    flats = []
    for (pt, ks0) in cand.items():
        full = {i for i in range(n)
                if walls[i][0] * pt[0] + walls[i][1] * pt[1]
                + walls[i][2] == 0}
        if len(full) >= 3:
            flats.append((pt, sorted(full)))
    flats.sort(key=lambda t: (t[0][0], t[0][1], t[1]))
    return flats


def build_reduced_form(net, nid, walls_red, M):
    """L1 (prereg §5.3): the λ112 pipeline (build_sc1_form l.780-935)
    on the REDUCED line set: the V7b duplicate contingency, the flat
    enumeration, per-flat rule determinism + SC1 generators, the dim
    law (V-red-dim, asserted — a failure is a machinery break, halt),
    the exact overdetermined solve on the reduced arrangement's
    constraint points with f = the machinery forward pass net_eval,
    the 81-point fresh sweep (the λ112 V2c convention), both serializers
    (ser1 == ser2 asserted, F3) and the frozen flat-entry convention.
    A solve inconsistency, a rank failure, or a fresh-sweep mismatch =
    the VALUE-KILL route A per net (recorded, not asserted)."""
    n = len(walls_red)
    for i, j in itertools_combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls_red[i], walls_red[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            same = (a1 * c2 == a2 * c1) and (b1 * c2 == b2 * c1)
            assert not same, \
                f"{nid}: geometric-duplicate walls {walls_red[i]} " \
                f"{walls_red[j]} (V7b contingency)"
    flats = enumerate_flats(walls_red, M)
    flat_data = []
    gens = []
    flat_meta = []
    for (pt, ks) in flats:
        sub_lines = [walls_red[i] for i in ks]
        det_ok = verify_rule_determinism(sub_lines, pt)
        assert det_ok, f"{nid}: rule not deterministic at flat {pt}"
        gl, flags, _ = sc1_gens_for_flat(sub_lines, pt)
        flat_data.append((pt, ks, gl))
        gens.extend(gl)
        flat_meta.append({"pt": [str(pt[0]), str(pt[1])],
                          "lines": ks, "flags": flags})
    delta = len(gens)
    dimb = 3 + n + delta
    dim_meas, ncell, nedge = dim_S(walls_red, box_cons(M))
    assert dim_meas == dimb, \
        f"{nid}: V-red-dim {dim_meas} != {dimb} (n'={n}, delta'={delta})"
    pts = cell_constraint_pts(walls_red, box_cons(M))
    basis = hinge_fns(walls_red) + [g["fn"] for g in gens]
    fnet = (lambda x, y, net=net: reps.net_eval(net, (x, y)))
    cons, rk, coeffs, neq = solve_exact(basis, fnet, pts)
    if not (cons and rk == dimb and all(c is not None for c in coeffs)):
        return {"kill": ("A_solve",
                         {"consistent": cons, "rank": rk, "dimb": dimb,
                          "all_coeffs": all(c is not None
                                            for c in coeffs),
                          "neq": neq})}
    aff = coeffs[0:3]
    gam = coeffs[3:3 + n]
    bet = coeffs[3 + n:]
    mism = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basis))
            if fnet(px, py) != rhs:
                mism += 1
    if mism:
        return {"kill": ("A_sweep", {"mismatches": mism})}
    entries = []
    gi = 0
    for (pt, ks, gl) in flat_data:
        for g in gl:
            b = bet[gi]
            gi += 1
            idx = [ks[t] for t in g["sub"]]
            entries.append((idx[0], idx[1], idx[2], b))
    assert gi == len(bet)
    b1s, s1 = ser1_bytes_SC1(nid, M, walls_red, aff, gam, entries)
    b2s = ser2_bytes_SC1(nid, M, walls_red, aff, gam, entries)
    assert b1s == b2s, f"{nid}: serializer disagreement {b1s} != {b2s} (F3)"
    return {"kill": None, "n_walls": n, "flats": flat_meta,
            "delta": delta, "dim_S": dim_meas, "n_cells_dimS": ncell,
            "bytes_SC1": b1s, "s": s1, "aff": aff, "hinges": gam,
            "entries": entries, "n_solve_pts": len(pts)}


def fg_sweep(M, half):
    """FG1 (9x9, the λ112 V2c / λ135 G0 convention) / FG2 (17x17): the
    M-scaled exact rational sweep."""
    pts = []
    n = 2 * half + 1
    for i in range(n):
        for j in range(n):
            pts.append((M * F(i - half, half), M * F(j - half, half)))
    return pts


def fg3_points(walls, M):
    """FG3 (prereg §5.4): BOTH sides of EVERY stream line (kept AND
    removed) at every box-clipped subsegment midpoint (cut at
    crossings with all other stream lines, the certified box), offset
    along the line normal by delta = (a,b)/(1000*(a^2+b^2)) — the
    exact rational 1/1000-scale normal offset. Returns ([(point,
    parent_wall_index)], n_offbox): offsets that would leave the
    certified box are excluded and counted (the structure's domain is
    the certified box)."""
    pts = []
    n_off = 0
    n_w = len(walls)
    for i, (a, b, c) in enumerate(walls):
        seg = seg_of_line((a, b, c), -M, M)
        if seg is None:
            continue
        cuts = set()
        for j in range(n_w):
            if j == i:
                continue
            q = line_intersect((a, b, c), walls[j])
            if q is None:
                continue
            t = seg_t(seg, q)
            if seg["tlo"] <= t <= seg["thi"]:
                cuts.add(t)
        ts = sorted({seg["tlo"], seg["thi"]} | cuts)
        subs = [(ts[k], ts[k + 1]) for k in range(len(ts) - 1)
                if ts[k + 1] > ts[k]]
        denom = F(1000) * (a * a + b * b)
        off = (a / denom, b / denom)
        for (u, v) in subs:
            p = seg_point(seg, (u + v) / 2)
            for s in (1, -1):
                q = (p[0] + s * off[0], p[1] + s * off[1])
                if abs(q[0]) <= M and abs(q[1]) <= M:
                    pts.append((q, i))
                else:
                    n_off += 1
    return pts, n_off


def process_net(nid, net, rec):
    t_all = time.time()
    zero = F(0)
    rec112 = R112[nid]
    r135 = R135[nid]
    fr115 = R115[nid]

    # ---- substrate reconstruction + R1 (the λ135 build_stream path)
    t0 = time.time()
    rep = reps.build(net)
    t_rep = time.time() - t0
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    stream_full = build_stream(nid, rec112, walls, M)
    st_full = parse_stream(stream_full["s"])          # D1
    # G0 control (λ135 l.1163-1175): the parsed FULL stream expansion
    # reproduces net_eval on the λ112-style 81-point exact sweep
    gens0 = reconstruct_gens(st_full)
    fstr0 = make_f_stream(st_full, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            if fstr0(px, py) != reps.net_eval(net, (px, py)):
                mism0 += 1
    assert mism0 == 0, f"{nid}: G0 full-stream sweep {mism0} mism"
    rec.update({"M": str(M), "n_walls": len(walls),
                "t_repbuild_s": round(t_rep, 3)})

    # ================= L0 (prereg §5.2) =================
    P = params_of(net)
    kv_cert = kv_census_boxed(P, -M, M)
    kv_cens = kv_census_boxed(P, -W_BOX, W_BOX)
    inv = kv_cert["inventory"]
    assert inv == kv_cens["inventory"], f"{nid}: inventory box-dependent?!"
    gam_full = [F(s) for s in rec112["coeffs"]["hinges"]]
    flat_lines = [fl["lines"] for fl in rec112["flats"]]
    wall_rows = []
    f1_events = []
    r4_fail = []
    for i, w in enumerate(walls):
        key = norm_line(*w)
        row = {"i": i, "line": [str(v) for v in w],
               "key": [str(v) for v in key],
               "hinge": str(gam_full[i]),
               "flat_roles": [t for t, ks in enumerate(flat_lines)
                              if i in ks]}
        if key not in inv:
            r4_fail.append(i)
            wall_rows.append(row)
            continue
        # R4 + the on-box presence on the certified box (an off-certified-
        # box stream wall is an F2-class machinery event — halt this net)
        assert key in kv_cert["walls"], \
            f"{nid}: wall {i} off the certified box (F2-class)"
        r5c = r5_audit_wall(P, inv, kv_cert, key)
        row["cert_kv_functional"] = r5c["kv_functional"]
        row["cert_direct_functional"] = r5c["direct_functional"]
        row["cert_r5_status"] = r5c["status"]
        row["cert_r5_detail"] = {"n_subseg": r5c["n_subseg"],
                                 "n_pts": r5c["n_pts"],
                                 "n_agree": r5c["n_agree"],
                                 "n_skip": r5c["n_skip"]}
        if key in kv_cens["walls"]:
            r5z = r5_audit_wall(P, inv, kv_cens, key)
            row["census_kv_functional"] = r5z["kv_functional"]
            row["census_direct_functional"] = r5z["direct_functional"]
            row["census_r5_status"] = r5z["status"]
            row["census_flag"] = ("functional" if r5z["kv_functional"]
                                  else "nonfunctional")
        else:
            row["census_kv_functional"] = None
            row["census_direct_functional"] = None
            row["census_r5_status"] = "offbox"
            row["census_flag"] = "offbox"
        # the reduction's decision flag (prereg §5.1 + the F1
        # falsifier's own remedy): κ_v on the certified box; on an R5
        # DISAGREEMENT the flag is recomputed by the direct route
        # (recorded as an F1 event — never bar-shopped)
        if r5c["status"] == "disagree":
            f1_events.append({"wall": i, "scope": "certified",
                              "kv": r5c["kv_functional"],
                              "direct": r5c["direct_functional"]})
            row["decision_functional"] = r5c["direct_functional"]
        else:
            row["decision_functional"] = r5c["kv_functional"]
        if row["census_r5_status"] == "disagree":
            f1_events.append({"wall": i, "scope": "census",
                              "kv": row["census_kv_functional"],
                              "direct": row["census_direct_functional"]})
        wall_rows.append(row)
    assert not r4_fail, \
        f"{nid}: R4 walls absent from the κ_v inventory: {r4_fail}"
    rec["l0"] = {
        "n_walls": len(walls),
        "inventory_size": len(inv),
        "kv_cert_n_functional": kv_cert["n_functional"],
        "kv_cens_n_functional": kv_cens["n_functional"],
        "walls": wall_rows,
        "f1_events": f1_events,
        "cert_box_vs_census_box": [
            {"wall": r["i"], "cert": r["cert_kv_functional"],
             "census": r["census_flag"]}
            for r in wall_rows
            if r["census_flag"] == "offbox"
            or (r["census_kv_functional"] is not None
                and r["cert_kv_functional"]
                != r["census_kv_functional"])],
        "zero_hinge_vs_nonfunctional": {
            "zero_hinge": [r["i"] for r in wall_rows
                           if r["hinge"] == "0"],
            "nonfunctional_cert": [r["i"] for r in wall_rows
                                   if not r["decision_functional"]],
            "zero_hinge_but_functional": [
                {"wall": r["i"], "flat_roles": r["flat_roles"]}
                for r in wall_rows
                if r["hinge"] == "0" and r["decision_functional"]],
            "nonfunctional_but_nonzero_hinge": [
                {"wall": r["i"], "hinge": r["hinge"],
                 "flat_roles": r["flat_roles"]}
                for r in wall_rows
                if r["hinge"] != "0" and not r["decision_functional"]]},
    }

    # ================= L1 (prereg §5.3) =================
    kept = [r["i"] for r in wall_rows if r["decision_functional"]]
    removed = [r["i"] for r in wall_rows if not r["decision_functional"]]
    old2new = {old: new for new, old in enumerate(kept)}
    walls_red = [walls[i] for i in kept]
    # F2 (prereg §5.3): the reduced flat set must be EXACTLY the
    # full-stream flats whose line sets survive — line removal can
    # only LOSE concurrences, never create them
    flats_red = enumerate_flats(walls_red, M)
    surviving = []
    for fl in rec112["flats"]:
        ks = fl["lines"]
        if all(i in old2new for i in ks):
            surviving.append(((F(fl["pt"][0]), F(fl["pt"][1])),
                              tuple(old2new[i] for i in ks)))
    surviving_set = {(pt, tuple(sorted(ks))) for (pt, ks) in surviving}
    reduced_set = {(pt, tuple(ks)) for (pt, ks) in flats_red}
    new_conc = sorted(reduced_set - surviving_set)
    lost_conc = sorted(surviving_set - reduced_set)
    rec["l1_removed_walls"] = [
        {"old_index": i, "line": [str(v) for v in walls[i]],
         "hinge": str(gam_full[i]),
         "flat_roles": [t for t, ks in enumerate(flat_lines) if i in ks]}
        for i in removed]
    if new_conc or lost_conc:
        rec["status"] = "F2"
        rec["f2_event"] = {
            "new": [[[str(p[0]), str(p[1])], list(ks)]
                    for (p, ks) in new_conc],
            "lost": [[[str(p[0]), str(p[1])], list(ks)]
                     for (p, ks) in lost_conc]}
        rec["t_total_s"] = round(time.time() - t_all, 3)
        return rec
    red = build_reduced_form(net, nid, walls_red, M)
    if red["kill"] is not None:
        rec["status"] = "KILL-A"
        rec["kill_route_a"] = red["kill"]
        rec["t_total_s"] = round(time.time() - t_all, 3)
        return rec
    st_red = parse_stream(red["s"])                # the D1 asserts
    # coefficient stability datum (kept hinges'/betas' vs the full
    # stream's — string-exact or not)
    full_beta_of_pt = {}
    for fl, bs in zip(rec112["flats"], rec112["coeffs"]["flats"]):
        full_beta_of_pt[(F(fl["pt"][0]), F(fl["pt"][1]))] = bs
    beta_stab = []
    for j, (pt, ks) in enumerate(flats_red):
        fb = full_beta_of_pt.get(pt)
        rb = str(red["entries"][j][3])
        beta_stab.append({"pt": [str(pt[0]), str(pt[1])],
                          "beta_red": rb,
                          "beta_full": fb,
                          "stable": (fb is not None and rb == fb)})
    rec["l1"] = {
        "n_kept": len(kept), "n_removed": len(removed),
        "bytes_SC1": rec112["bytes_SC1"],
        "bytes_SC1_red": red["bytes_SC1"],
        "bytes_region": rec112["bytes_region"],
        "n_flats_full": len(rec112["flats"]),
        "n_flats_red": len(red["flats"]),
        "flats_dropped": len(rec112["flats"]) - len(red["flats"]),
        "delta_red": red["delta"],
        "dim_S_red": red["dim_S"],
        "n_cells_dimS_red": red["n_cells_dimS"],
        "n_cells_dimS_full": rec112["n_cells_dimS"],
        "n_solve_pts": red["n_solve_pts"],
        "hinge_stability": [str(red["hinges"][old2new[i]])
                            == str(gam_full[i]) for i in kept],
        "hinge_instability": [i for i in kept
                              if str(red["hinges"][old2new[i]])
                              != str(gam_full[i])],
        "beta_stability": beta_stab,
        "affine_full": rec112["coeffs"]["affine"],
        "affine_red": [str(v) for v in red["aff"]],
        "affine_stable": ([str(v) for v in red["aff"]]
                          == rec112["coeffs"]["affine"]),
    }
    if not removed:
        # V-nochange: a net with NO removed wall must serialize
        # BYTE-IDENTICALLY to the full stream
        assert red["s"] == stream_full["s"], \
            f"{nid}: V-nochange — no wall removed but bytes differ"

    # ================= L2 (prereg §5.4) =================
    # R2: the frozen λ115 cells + query set
    cells115, M115 = rederive_cells(net)
    assert str(M115) == str(M)
    Q, qmeta = make_queries(cells115, M)
    assert qmeta == fr115["q_counts"], f"{nid}: R2 q_counts"
    assert len(Q) == fr115["n_query"], f"{nid}: R2 n_query"
    # FG1/FG2/FG3 (the declared fresh exact grids)
    fg1 = fg_sweep(M, 4)
    fg2 = fg_sweep(M, 8)
    fg3_pairs, fg3_off = fg3_points(walls, M)
    fg3_map = {}
    for (p, wi) in fg3_pairs:
        fg3_map.setdefault(p, set()).add(wi)
    # ---- the FULL-stream derive repro control (NON-GATING; validates
    # this lane's verbatim copy end-to-end against the frozen λ135
    # columns: cells/slabs/Σseps + per-query ops + G1 values)
    struct_full, _gf, _ff, _ncf = derive_structure(st_full)
    assert len(struct_full["cells"]) == r135["derived_cells"], \
        f"{nid}: repro derived_cells"
    assert len(struct_full["slabs"]) == r135["derived_slabs"], \
        f"{nid}: repro derived_slabs"
    assert sum(len(s) for s in struct_full["slabs"]) \
        == r135["derived_sum_seps"], f"{nid}: repro sum_seps"
    n_repro_mism = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        svf, _jf, _cf = eval_S(struct_full, x1, x2, zero)
        perqf = ops_snap()
        if svf != f_net:
            n_repro_mism += 1
    assert n_repro_mism == 0, \
        f"{nid}: repro full-structure G1 {n_repro_mism} mism (λ135 clean)"
    # recompute the repro ops column properly (per-query, in Q order)
    perq_full = []
    for (x1, x2) in Q:
        ops_reset()
        eval_S(struct_full, x1, x2, zero)
        perq_full.append(ops_snap())
    mean_full = mean_frac([a + b + c for (a, b, c) in perq_full])
    assert str(mean_full) == r135["mean_S_derived"], \
        f"{nid}: repro mean_S' {mean_full} != frozen " \
        f"{r135['mean_S_derived']}"
    # the frozen comparators (joined, never recomputed: ops' and the
    # exact λ115 S column — the λ135 convention)
    ops_prime = F(r135["mean_S_derived"])
    tot_S_fr = [a + b + c for (a, b, c) in fr115["perq_ops"]["S"]]
    mean_S_fr = mean_frac(tot_S_fr)
    assert str(mean_S_fr) == r135["mean_S_frozen_exact"]
    tot_D_fr = [a + b + c for (a, b, c) in fr115["perq_ops"]["D"]]
    mean_D_fr = mean_frac(tot_D_fr)
    assert mean_D_fr == F(24), f"{nid}: frozen mean_D != 24"
    # ---- the reduced derive (D2-D6 plain + the CF derive-cost pass;
    #      V-aff inside fit_terms; the CF structure must equal the
    #      plain one — F3)
    struct_red, gens_red, fstr_red, n_combos_red = derive_structure(st_red)
    struct_red_cf, phases_red = derive_structure_cf(st_red)
    assert [uncf(x) for x in struct_red_cf["bs"]] == struct_red["bs"]
    assert len(struct_red_cf["slabs"]) == len(struct_red["slabs"])
    for sa, sb in zip(struct_red_cf["slabs"], struct_red["slabs"]):
        assert [uncf(t) for t in sa] == sb
    assert struct_red_cf["trap"] == struct_red["trap"]
    for ca, cb in zip(struct_red_cf["cells"], struct_red["cells"]):
        assert uncf(ca["term"]) == cb["term"]
        assert all(tuple(uncf(x) for x in a) == b
                   for (a, b) in zip(ca["cons"], cb["cons"]))
    derive_ops_red = {}
    tot = {"mul": 0, "add": 0, "cmp": 0, "div": 0}
    for k2, ph in phases_red.items():
        derive_ops_red[k2] = ph
        for kk in tot:
            tot[kk] += ph[kk]
    derive_ops_red["phases_total"] = tot
    derive_ops_red["total"] = tot["mul"] + tot["add"] + tot["cmp"] \
        + tot["div"]
    rec["derive_ops_red"] = derive_ops_red
    rec["derive_ops_red_total"] = derive_ops_red["total"]
    rec["derive_ops_prime_total"] = r135["derive_ops_total"]
    rec["derived_cells_red"] = len(struct_red["cells"])
    rec["derived_slabs_red"] = len(struct_red["slabs"])
    rec["derived_sum_seps_red"] = sum(len(s) for s in struct_red["slabs"])
    rec["derived_lines_red"] = len({t[0] for t in struct_red["lines"]})
    rec["derived_prime_cells"] = r135["derived_cells"]
    rec["derived_prime_slabs"] = r135["derived_slabs"]
    rec["derived_prime_sum_seps"] = r135["derived_sum_seps"]
    rec["lambda115_cells"] = fr115["n_cells"]
    rec["lambda115_slabs"] = fr115["n_slabs"]
    rec["lambda115_sum_seps"] = fr115["sum_seps"]
    rec["lambda115_lines"] = fr115["n_lines"]
    rec["lambda115_build_ops_total"] = fr115["build_ops_total"]
    rec["lambda115_Qstar"] = fr115["Qstar"]
    # ---- G1 (the kill-bar): the reduced derived-structure evaluation
    #      == net_eval on Q ∪ FG1 ∪ FG2 ∪ FG3; eval_D verified ==
    #      net_eval as the ground-truth control; 0 mismatches tolerated
    Qset = set(Q)
    FG1set = set(fg1)
    FG2set = set(fg2)
    FG3set = set(fg3_map)
    union_pts = sorted(Qset | FG1set | FG2set | FG3set)
    g1_S = 0
    g1_D = 0
    per_set = {k2: {"S": 0, "D": 0} for k2 in ("Q", "FG1", "FG2", "FG3")}
    mismatch_examples = []
    for (x1, x2) in union_pts:
        f_net = reps.net_eval(net, (x1, x2))
        sv, sj, sc = eval_S(struct_red, x1, x2, zero)
        dv = eval_D(net.layers, x1, x2, zero)
        if sv != f_net or dv != f_net:
            tags = [t for t, s2 in (("Q", Qset), ("FG1", FG1set),
                                    ("FG2", FG2set), ("FG3", FG3set))
                    if (x1, x2) in s2]
            if sv != f_net:
                g1_S += 1
                for t in tags:
                    per_set[t]["S"] += 1
            if dv != f_net:
                g1_D += 1
                for t in tags:
                    per_set[t]["D"] += 1
            if len(mismatch_examples) < 10:
                mismatch_examples.append(
                    {"pt": [str(x1), str(x2)], "tags": tags,
                     "side": ("S" if sv != f_net else "")
                             + ("D" if dv != f_net else ""),
                     "fg3_parents": sorted(fg3_map.get((x1, x2), [])),
                     "sv": str(sv), "dv": str(dv),
                     "f_net": str(f_net)})
    rec["g1"] = {"S": g1_S, "D": g1_D, "per_set": per_set,
                 "n_union": len(union_pts), "n_fg3_offbox": fg3_off,
                 "set_sizes": {"Q": len(Q), "FG1": len(fg1),
                               "FG2": len(fg2), "FG3": len(fg3_map)},
                 "mismatch_examples": mismatch_examples}
    # ---- ops'' on Q (the frozen λ115/λ135 site-counter convention)
    perq_S_red = []
    vals_S_red = []
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, sj, sc = eval_S(struct_red, x1, x2, zero)
        s_ops = ops_snap()
        perq_S_red.append(s_ops)
        vals_S_red.append((sv, sj, sc))
    mean_S_red = mean_frac([a + b + c for (a, b, c) in perq_S_red])
    rec["perq_ops_S_red"] = perq_S_red
    rec["mean_S_red"] = str(mean_S_red)
    # ---- R3: per-query D ops == the frozen λ115 D column (the
    #      ground-truth control; exact mean 24 asserted above)
    perq_D = []
    g1_D_control = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        dv = eval_D(net.layers, x1, x2, zero)
        d_ops = ops_snap()
        if dv != f_net:
            g1_D_control += 1
        perq_D.append(d_ops)
    assert g1_D_control == 0, f"{nid}: D control on Q"
    assert [list(t) for t in perq_D] == fr115["perq_ops"]["D"], \
        f"{nid}: R3 per-query D ops != frozen column"
    # ---- G1.2: CF re-eval + the independent arithmetic counter +
    #      value equality (F3 — abort on disagreement)
    cf_struct_q = {"bs": struct_red_cf["bs"],
                   "slabs": struct_red_cf["slabs"],
                   "trap": struct_red_cf["trap"],
                   "cells": struct_red_cf["cells"]}
    cf_zero = CF(0)
    cnt_bad = 0
    for qi, (x1, x2) in enumerate(Q):
        cx1, cx2 = CF(x1), CF(x2)
        cnt_reset()
        ops_reset()
        val = eval_S(cf_struct_q, cx1, cx2, cf_zero)
        site = ops_snap()
        arith = (CNT["mul"], CNT["add"], CNT["cmp"])
        if site != arith:
            cnt_bad += 1
        if uncf(val) != vals_S_red[qi]:
            cnt_bad += 1
    rec["g1_pass2_cnt"] = cnt_bad
    assert cnt_bad == 0, f"{nid}: G1.2 dual-counter disagreement (F3)"
    # ---- G1.3: red/green validator sensitivity (one corrupted affine
    #      term must produce >= 1 mismatch on Q — else RUN-INVALID)
    redst = copy.deepcopy(struct_red)
    q0 = None
    for p in Q:
        if p in {(F(-4) + F(i, 4), F(-4) + F(j, 4))
                 for i in range(33) for j in range(33)}:
            q0 = p
            break
    if q0 is None:
        q0 = Q[0]
    bs = redst["bs"]
    si = len(bs) - 2
    for idx in range(len(bs) - 1):
        if bs[idx] <= q0[0] < bs[idx + 1]:
            si = idx
            break
    _v0, j0, c0 = eval_S(redst, q0[0], q0[1], zero)
    t_orig = redst["cells"][redst["trap"][si][j0]]["term"]
    diff_cell = None
    for ci, cell in enumerate(redst["cells"]):
        if cell["term"] != t_orig:
            diff_cell = ci
            break
    if diff_cell is not None:
        redst["trap"][si][j0] = diff_cell
    else:
        ((t0r, t1r), tbr) = redst["cells"][redst["trap"][si][j0]]["term"]
        redst["cells"][redst["trap"][si][j0]]["term"] = \
            ((t0r + 1, t1r), tbr)
    n_red_mism = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        if eval_S(redst, x1, x2, zero)[0] != f_net:
            n_red_mism += 1
    if n_red_mism == 0 and diff_cell is not None:
        redst = copy.deepcopy(struct_red)
        ((t0r, t1r), tbr) = redst["cells"][redst["trap"][si][j0]]["term"]
        redst["cells"][redst["trap"][si][j0]]["term"] = \
            ((t0r + 1, t1r), tbr)
        n_red_mism = 0
        for (x1, x2) in Q:
            f_net = reps.net_eval(net, (x1, x2))
            if eval_S(redst, x1, x2, zero)[0] != f_net:
                n_red_mism += 1
    rec["redgreen_mismatches"] = n_red_mism
    assert n_red_mism >= 1, f"{nid}: red/green failed to fire (RUN-INVALID)"
    # ---- the per-net bar columns (exact Fractions; frozen comparators)
    rec["bytes_SC1_red_lt_full"] = bool(
        red["bytes_SC1"] < rec112["bytes_SC1"])
    rec["ops_red_lt_prime"] = bool(mean_S_red < ops_prime)
    rec["ops_red_le_frozenS"] = bool(mean_S_red <= mean_S_fr)
    rec["ops_red_eq_prime"] = bool(mean_S_red == ops_prime)
    rec["minimal_already_net"] = bool(
        red["bytes_SC1"] == rec112["bytes_SC1"]
        and mean_S_red == ops_prime)
    if mean_D_fr > mean_S_red:
        rec["Qstar_red"] = str(
            F(derive_ops_red["total"]) / (mean_D_fr - mean_S_red))
    else:
        rec["Qstar_red"] = None
    rec["mean_S_frozen_exact"] = str(mean_S_fr)
    rec["mean_S_prime"] = str(ops_prime)
    rec["mean_S_red"] = str(mean_S_red)
    rec["mean_D_frozen_exact"] = str(mean_D_fr)
    rec["status"] = "ok" if (g1_S == 0 and g1_D == 0) else "KILL-B"
    rec["t_total_s"] = round(time.time() - t_all, 3)
    return rec


def main():
    t0 = time.time()
    c0 = time.process_time()
    print("λ148 FUNC-STREAM — the κ_v-reduced canonical stream "
          "(prereg skeleton d76208f; bars frozen there)\n", flush=True)
    nets = list(PRIMARY)
    if SMOKE:
        nets = nets[:1]
    results = {}
    for k in nets:
        nid = "rand%02d" % k
        print("NET %s" % nid, flush=True)
        net, _ = fc1.random_net(k)
        rec = {"net": nid}
        try:
            process_net(nid, net, rec)
        except AssertionError as e:
            rec["status"] = "FAIL: %s" % e
            print("  FAIL: %s" % e, flush=True)
            results[nid] = rec
            continue
        if rec["status"] == "ok":
            print("  kept %d/%d walls (removed %d) | bytes %d -> %d "
                  "(region %d) | ops' %s ops\" %s frozenS %s | cells\" %d "
                  "(full %d, λ115 %d) slabs\" %d | G1 S=%d D=%d | "
                  "derive\" %d (λ135 %d)"
                  % (rec["l1"]["n_kept"], rec["n_walls"],
                     rec["l1"]["n_removed"], rec["l1"]["bytes_SC1"],
                     rec["l1"]["bytes_SC1_red"], rec["l1"]["bytes_region"],
                     rec["mean_S_prime"][:10], rec["mean_S_red"][:10],
                     rec["mean_S_frozen_exact"][:10],
                     rec["derived_cells_red"], rec["derived_prime_cells"],
                     rec["lambda115_cells"], rec["derived_slabs_red"],
                     rec["g1"]["S"], rec["g1"]["D"],
                     rec["derive_ops_red_total"],
                     rec["derive_ops_prime_total"]), flush=True)
        else:
            print("  status %s" % rec["status"], flush=True)
        results[nid] = rec
    # ---- bar readings (frozen at the skeleton; read exactly as
    # written, never shopped)
    ok = [r for r in results.values() if r.get("status") == "ok"]
    kills = [r for r in results.values()
             if r.get("status") in ("KILL-A", "KILL-B")]
    f2s = [r for r in results.values() if r.get("status") == "F2"]
    fails = [r for r in results.values()
             if str(r.get("status", "")).startswith("FAIL")]
    g1_clean = (not kills and not fails and not f2s
                and all(r["g1"]["S"] == 0 and r["g1"]["D"] == 0
                        and r["g1_pass2_cnt"] == 0 for r in ok))
    bytes_win = sum(1 for r in ok if r["bytes_SC1_red_lt_full"])
    ops_win = sum(1 for r in ok if r["ops_red_lt_prime"])
    recovers = sum(1 for r in ok if r["ops_red_le_frozenS"])
    minimal = sum(1 for r in ok if r["minimal_already_net"])
    bars = {
        "n_processed": len(results),
        "n_ok": len(ok), "n_kill": len(kills), "n_f2": len(f2s),
        "n_fail": len(fails),
        "g1_clean": g1_clean,
        "BAR_VALUE_KILL": {
            "fired": len(kills) >= 1, "count": len(kills),
            "per_net": {r["net"]: r["status"] for r in kills}},
        "BAR_REDUCE_WIN": {
            "fired": bool(g1_clean and bytes_win >= 8
                          and ops_win >= 20),
            "bytes_win_count": bytes_win, "bytes_threshold": 8,
            "ops_win_count": ops_win, "ops_threshold": 20,
            "denominator": 28},
        "BAR_RECOVERS_S": {
            "count": recovers, "threshold": 20, "denominator": 28,
            "secondary_non_gating": True},
        "BAR_MINIMAL_ALREADY": {
            "fired": bool(g1_clean and minimal >= 20),
            "count": minimal, "threshold": 20, "denominator": 28},
    }
    wall = time.time() - t0
    out = {"results": results, "bars": bars,
           "wallclock_s": round(wall, 1),
           "cpu_s": round(time.process_time() - c0, 1)}
    json.dump(out, open(os.path.join(HERE, "results-l148.json"), "w"),
              indent=1)
    print("\nBARS: %s" % json.dumps(bars, indent=1), flush=True)
    print("results -> results-l148.json (wall %.0fs, cpu %.0fs)"
          % (wall, time.process_time() - c0), flush=True)


if __name__ == "__main__":
    main()
