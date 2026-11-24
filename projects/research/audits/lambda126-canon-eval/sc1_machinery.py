#!/usr/bin/env python3
"""λ126 (unit 142) — CANON-EVAL, Phase A: the SC1 builder machinery.

MACHINERY PROVENANCE (dated 2026-11-21, λ126 continuation #3; copied,
NOT re-derived, per the frozen skeleton §2 and the λ112/λ115
copy-not-import discipline):

  - Source: audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py
    (adjudicated λ112/ACCEPT; machinery there dated 2026-11-21, itself
    copied verbatim from λ103
    (audits/lambda103-h019-l3-canonical-generator/l103_l3_canonical.py)
    with its own dated provenance to the h019 battery scripts of
    2026-11-21. The λ103 file is NOT re-reached here — the λ112 text is
    the frozen copy).
  - VERBATIM-COPIED functions (bodies copied exactly from the λ112
    source, comments included): line_points, box_cons, cons_for,
    cells_of, shared_edge_nondeg, rank_exact, dim_S, cell_poly,
    cell_constraint_pts, solve_exact, hinge_fns, cmp_angle, rays_of,
    sector_samples, EPS_LADDER + grad_at (the declared eps ladder),
    switching_vector, det_class, prop_factor, valid_maxes, canon_key,
    norm_sign, _rescaled_gen, sc1_gens_for_flat,
    verify_rule_determinism.
  - DECLARED ADAPTATIONS (each marked ADAPTED at its site, never
    silent; all preregistered by the frozen skeleton §2 BEFORE this
    copy was made):
    (A1) The λ112 source is a SCRIPT that executes its whole census at
      import top level; the census driver, the V4 control battery, the
      byte serializers (ser1/ser2/fmt_frac/norm_line_triple/
      ser2_bytes_mom/integral_over_W), the bytes_region/bytes_SC1
      accountings, the exp-050/051 frozen-column byte asserts and the
      kink-escape check are NOT carried over (skeleton §2 adaptation
      (i): this probe measures OPS, not bytes; no such frozen columns
      exist for the trained cohort; the bytes leg is λ112's, closed
      and adjudicated). The frozen loader lines ARE reproduced
      verbatim at module level (_load of exp-028 run_fc1; the ROOT
      constant; sys.dont_write_bytecode per the λ115 discipline).
    (A2) build_sc1_form is ADAPTED (marked at site) per skeleton §2
      adaptations (i)-(iii): byte legs dropped (i); V2a dim_S made
      conditional on n_walls <= 10 with an honest per-net V2A-SKIPPED
      record above that, V2b + V2c MANDATORY on every net (ii); the
      rep is a PARAMETER — the LCG leg passes reps.build(net) verbatim
      (cheap at W <= 7), the trained leg passes the walls-path copy
      (iii).
    (A3) NEW this lane (marked NEW at site, dated 2026-11-21):
      serialize_gen — bridges the machinery's own function objects
      (the __defaults__ closures created by valid_maxes and
      _rescaled_gen, and the sc1fn lambda's (raw, kap)) to plain
      exact-Fraction form DATA consumed by the two op engines. No
      machinery logic is re-derived; every constant is READ from the
      frozen function objects and cross-asserted against the flat's
      normalized lines. The SC1 normalization 1/kap is folded into
      the effective coefficient beta_eff = beta/kap at serialization
      (constant folding; build/solve ops are never amortized into the
      per-query figure, and division is not a query op under the
      frozen λ115 unit convention — the unique reading under which
      the prereg table's "beta_F*phi_F + acc -> 1 mul + 1 add" is
      well-defined).
  - probe_l92.py is NEVER imported and no import path in this module
    reaches it (run_fc1 -> reps -> tropics -> e2b/e4 only, verified
    first-hand in λ112); l78-fg-p1-verify2.py is never imported or
    read as code. SINGLE-CALL rule: fc1.random_net uses a fresh
    per-call LCG stream — structurally moot for this builder, noted
    per λ115 (skeleton §2).

EXACTNESS GUARD (the H019 lesson, verbatim from the λ112 header): all
line/box/weight values are Fractions by construction (the frozen
machinery is exact); no float enters any arithmetic; rank-one /
closure / affinity conditions are asserted exactly.
"""

import functools
import importlib.util
import itertools
import os
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True   # the λ115 discipline ( Adjustment A1)

ROOT = "/Users/yannikheizmann/github/research"   # verbatim λ112 constant
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps
net_eval_of = reps.net_eval

# The 28-net exp-038 cohort — the frozen NETS list, VERBATIM from the
# λ112 source (quote-checked there against the exp-051 prereg §1):
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]


# =====================================================================
# COPIED λ112/λ103 MACHINERY (provenance in the module docstring)
# =====================================================================

def line_points(a, b, c):
    if b != 0:
        return ((F(0), -c / b), (F(1), -(a + c) / b))
    assert a != 0
    return ((-c / a, F(0)), (-c / a, F(1)))


def box_cons(M):
    """Symmetric box [-M, M]^2 as (a,b,c) constraints a*x+b*y+c >= 0.
    (ADAPTED from the λ103 module constant BOX: parameterized.)"""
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
    for combo in itertools.product((0, 1), repeat=len(lines)):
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
        for a, b, c in itertools.combinations(pts, 3):
            if (b[0] - a[0]) * (c[1] - a[1]) - \
               (b[1] - a[1]) * (c[0] - a[0]) != 0:
                full = True
                break
        if full:
            out.append(combo)
    return out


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
    intersections of the cell's constraints, deduped). (NEW in λ112;
    same vertex logic as the λ103 cell_constraint_pts.)"""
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
    (ADAPTED: tries the declared eps ladder; the λ103 copy used a
    fixed eps=1/64 — too coarse for the cohort's large certified
    boxes. Affinity (4th-point check) asserted on the eps that works.)"""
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
    for i, j in itertools.combinations(range(k), 2):
        ai = lines_at_flat[i][:2]
        aj = lines_at_flat[j][:2]
        for ei, ej in itertools.product((1, -1), repeat=2):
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
    """Canonical rep-sign flip for KEYING (λ103 rule_gen's `norm`)."""
    a = l[:2]
    if a[0] < 0 or (a[0] == 0 and a[1] < 0):
        return tuple(-F(v) for v in l)
    return tuple(F(v) for v in l)


# =====================================================================
# THE SC1 GENERATOR RULE (λ103 rule_gen, ADAPTED: box-free signature,
# rescaled fallback; d = det_class(norm, sorted sub) in FROZEN line
# order — the sign convention declared in the λ112 report)
# =====================================================================

def _rescaled_gen(norm, FPT, i, j, ei, ej, m):
    """Rescaled-family fallback generator (the λ103 C2-B3r family):
    u = ei*li*l_i, v = ej*lj*l_j with li, lj > 0 on the unique ray
    making the u=v kink line coincide with norm line m. The SC1
    normalization absorbs the ray's scale, so any positive ray point
    gives the SAME SC1 generator. Returns fn or None."""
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
    """The frozen SC1 rule on one flat. lines_at_flat: the flat's wall
    tuples in FROZEN order. Returns (gens, flags, norm) where gens is
    a list of dicts {fn (SC1-normalized), raw (pre-normalization),
    sub} with s(fn) = d^sub EXACTLY (verified inside), in the declared
    deterministic order (k=3: the strict rule's first pick, rescaled
    fallback if none; k>=4: the star basis — angle-sorted hub = the
    first two canon-key lines, one generator per star sub-triple,
    hub-pair preferred). flags: {k, strict, rescaled, kge4}."""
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
        """sub: SORTED tuple of 3 line positions. Deterministic order:
        (canon_key_i, canon_key_j, eps) — the λ103 rule key. Returns
        (fn, strict_bool) or (None, None)."""
        cand = [v for v in vm
                if v["third"] in sub and set(v["pair"]) <= set(sub)]
        if prefer_pair is not None:
            pref = [v for v in cand
                    if set(v["pair"]) == set(prefer_pair)]
            cand = pref or cand
        if cand:
            v = sorted(cand, key=keyf)[0]
            return v["fn"], True
        # rescaled fallback (flagged): pairs in canon order, then eps
        # lexicographic; the positive ray per (pair, eps) is unique up
        # to scale (SC1 absorbs the scale).
        order = sorted(range(k), key=lambda i: canon_key(norm[i][:2]))
        pairs = [(a, b) for a, b in itertools.combinations(order, 2)
                 if set((a, b)) <= set(sub)]
        if prefer_pair is not None:
            pairs = ([p for p in pairs if set(p) == set(prefer_pair)]
                     or pairs)
        for (i, j) in pairs:
            for ei, ej in itertools.product((1, -1), repeat=2):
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
        # V3: s(phi_SC1) = d exactly, zero-padded on the flat's other
        # lines:
        s2, _, _ = switching_vector(sc1fn, norm, FPT)
        dpad = {i: d.get(i, F(0)) for i in range(k)}
        assert all(s2[i] == dpad[i] for i in range(k)), \
            f"SC1 normalization failed at {FPT}"
        out.append({"fn": sc1fn, "raw": fn, "sub": sub})
    return out, flags, norm


def verify_rule_determinism(lines_at_flat, FPT):
    """The λ103 C1-B5 check, per flat, on the RAW rule picks (the SC1
    normalization's sign is a frozen-order convention datum — see the
    λ112 module docstring): the rule's chosen generators are invariant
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


# =====================================================================
# THE GENERATOR SERIALIZER (NEW this lane, λ126, dated 2026-11-21 —
# adjustment A3 in the module docstring)
# =====================================================================

def serialize_gen(g, ks, walls, beta):
    """NEW (λ126, 2026-11-21): read one generator's frozen structure
    from the machinery's own function objects and return plain
    exact-Fraction DATA for the op engines. No machinery logic is
    re-derived:
      - g["raw"].__defaults__ are the closures created by valid_maxes
        (strict: (l_i, l_j, ei, ej)) or _rescaled_gen (rescaled:
        (l_i, l_j, ei, ej, li, lj)) — copied verbatim above;
      - g["fn"].__defaults__ is the sc1fn lambda's (raw_fn, kap);
      - the raw pair lines are elements of the flat's norm_sign
        lines; their wall indices and the norm_sign factor s (norm =
        s * wall, s in {1,-1}) are cross-asserted against walls[ks].
    Effective per-generator data:
      wi, wj        wall indices of the pair lines
      ki, kj        effective input constants on the WALL lines:
                    strict  ki = ei * s      (in {1,-1}: free input)
                    rescaled ki = ei*li * s  (general: 1 mul, C3)
      beta          the SOLVED coefficient (over the SC1-normalized
                    basis; frozen-λ112-comparable)
      beta_eff      beta / kap (constant fold of the SC1
                    normalization; declared, docstring A3)
      kap           the SC1 normalization constant (recorded)
    """
    raw_d = g["raw"].__defaults__
    sc1_d = g["fn"].__defaults__
    assert len(sc1_d) == 2 and sc1_d[0] is g["raw"], \
        "SC1 generator closure shape unexpected"
    kap = F(sc1_d[1])
    assert kap != 0
    if len(raw_d) == 4:
        l_i, l_j = raw_d[0], raw_d[1]
        ei, ej = raw_d[2], raw_d[3]
        rescaled = False
        c_i, c_j = F(ei), F(ej)
    elif len(raw_d) == 6:
        l_i, l_j = raw_d[0], raw_d[1]
        ei, ej, li, lj = raw_d[2], raw_d[3], F(raw_d[4]), F(raw_d[5])
        rescaled = True
        c_i, c_j = F(ei) * li, F(ej) * lj
    else:
        raise AssertionError("unexpected raw generator closure shape")
    norms = [norm_sign(walls[i]) for i in ks]

    def wall_of(lref):
        lref_t = tuple(F(v) for v in lref)
        hits = [t for t in range(len(norms)) if norms[t] == lref_t]
        assert len(hits) == 1, \
            "generator pair line not found among the flat's lines"
        t = hits[0]
        w = tuple(F(v) for v in walls[ks[t]])
        if w == norms[t]:
            s = F(1)
        else:
            assert tuple(-v for v in w) == norms[t], \
                "norm_sign factor not +-1 (impossible)"
            s = F(-1)
        return ks[t], s

    wi, si = wall_of(l_i)
    wj, sj = wall_of(l_j)
    assert c_i != 0 and c_j != 0
    return {"wi": wi, "wj": wj,
            "ki": c_i * si, "kj": c_j * sj,
            "beta": F(beta), "beta_eff": F(beta) / kap,
            "kap": kap, "rescaled": rescaled,
            "sub_walls": tuple(ks[t] for t in g["sub"])}


# =====================================================================
# THE SC1 FORM BUILD (ADAPTED from the λ112 build_sc1_form —
# adjustment A2 in the module docstring)
# =====================================================================

def build_sc1_form(net, nid, rep):
    """Per net: V1/V2/V3 verification + the SC1 form + generator
    serialization. Returns (record, walls).

    ADAPTED (λ126, dated 2026-11-21) from the λ112 build_sc1_form per
    the frozen skeleton §2 adaptations (i)-(iii):
      (i)   the byte legs are NOT run (ser1/ser2, bytes_region /
            bytes_SC1 accountings, the exp-050/051 frozen-column byte
            asserts, A-UNI16, line-gcd sensitivity, kink-escape check);
      (ii)  V2a (dim_S structural check) runs iff n_walls <= 10 and is
            recorded as V2A-SKIPPED per net above that (the §5 cost
            guard); V2b (solve rank, all coefficients resolved) and
            V2c (fresh-point sweep) remain MANDATORY on every net;
      (iii) rep is a parameter: the LCG leg passes reps.build(net)
            verbatim; the trained leg passes the walls-path copy
            (dict with M and region.walls / region.pieces).
    Everything else (V7b, the flat derivation, the rule + its
    determinism check, V3 in-rule asserts, V2b/V2c) is the λ112 text
    verbatim.
    """
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    pieces = rep["region"]["pieces"]
    n = len(walls)

    # V7b: geometric-duplicate wall contingency (parallel-distinct is
    # fine; a true duplicate would degenerate the basis -> HALT and
    # record honestly)
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            # BUGFIX (recorded in λ112): the first draft tested only
            # c1*a2 == c2*a1, which is vacuous (0==0) when both lines
            # have a=0 — it false-fired on rand02's parallel-DISTINCT
            # pair y=10 / y=2. Coincidence requires FULL triple
            # proportionality of the parallel normals.
            same = (a1 * c2 == a2 * c1) and (b1 * c2 == b2 * c1)
            assert not same, \
                f"{nid}: geometric-duplicate walls {walls[i]} " \
                f"{walls[j]} (V7b contingency)"

    # flats: in-box concurrences of >= 3 wall lines on the certified box
    cand = {}
    for i, j in itertools.combinations(range(n), 2):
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

    # SC1 generators per flat (V3 verified inside; rule determinism
    # per flat)
    flat_data = []
    gens = []
    flat_meta = []
    for (pt, ks) in flats:
        sub_lines = [walls[i] for i in ks]
        det_ok = verify_rule_determinism(sub_lines, pt)
        assert det_ok, f"{nid}: rule not deterministic at flat {pt}"
        gl, flags, _ = sc1_gens_for_flat(sub_lines, pt)
        flat_data.append((pt, ks, gl))
        gens.extend(gl)
        flat_meta.append({"pt": [str(pt[0]), str(pt[1])],
                          "lines": ks, "flags": flags})
    delta = len(gens)
    dimb = 3 + n + delta

    # V2a: dim S(A,B) measured == 3 + n + sum delta (the classical
    # Kahlert-Chua count, per net)
    # ADAPTED (ii): conditional on n_walls <= 10; recorded per net.
    v2a_status = "RUN"
    if n <= 10:
        dim_meas, ncell, nedge = dim_S(walls, box_cons(M))
        assert dim_meas == dimb, \
            f"{nid}: dim S {dim_meas} != {dimb} (n={n}, delta={delta})"
    else:
        dim_meas, ncell, nedge = None, None, None
        v2a_status = "V2A-SKIPPED (n_walls=%d > 10; skeleton §5 guard)" % n

    # V2b: exact solve on cell constraint points
    pts = cell_constraint_pts(walls, box_cons(M))
    basis = hinge_fns(walls) + [g["fn"] for g in gens]
    fnet = (lambda x, y, net=net: net_eval_of(net, (x, y)))
    cons, rk, coeffs, neq = solve_exact(basis, fnet, pts)
    assert cons and rk == dimb and all(c is not None for c in coeffs), \
        f"{nid}: expansion solve failed (consistent={cons}, " \
        f"rank={rk}/{dimb})"
    aff = coeffs[0:3]
    gam = coeffs[3:3 + n]
    bet = coeffs[3 + n:]

    # V2c: fresh-point reproduction on an exact rational sweep
    mism = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basis))
            if fnet(px, py) != rhs:
                mism += 1
    assert mism == 0, f"{nid}: {mism} fresh-point mismatches"

    # flat entries for the form: star sub-triple's FROZEN rep-line
    # indices + beta, in gens order (λ112 order — the frozen coeffs
    # comparison depends on it)
    entries = []
    ser_gens = []
    gi = 0
    for (pt, ks, gl) in flat_data:
        for g in gl:
            b = bet[gi]
            entries.append(([ks[t] for t in g["sub"]][0],
                            [ks[t] for t in g["sub"]][1],
                            [ks[t] for t in g["sub"]][2], b))
            sg = serialize_gen(g, ks, walls, b)     # NEW (A3)
            sg["flat_pt"] = [str(pt[0]), str(pt[1])]
            ser_gens.append(sg)
            gi += 1
    assert gi == len(bet)

    return {
        "net": nid, "M": str(M), "n_walls": n, "pieces": pieces,
        "dim_S": dim_meas, "n_cells_dimS": ncell, "delta": delta,
        "flats": flat_meta, "n_flats": len(flats),
        "v2a": v2a_status,
        "coeffs": {"affine": [str(v) for v in aff],
                   "hinges": [str(v) for v in gam],
                   "flats": [str(e[3]) for e in entries]},
        "max_coeff_chars": max(len(str(v)) for v in coeffs),
        "kge4_any": any(fm["flags"]["kge4"] for fm in flat_meta),
        "rescaled_any": any(fm["flags"]["rescaled"] for fm in flat_meta),
        "strict_any_false": any(not fm["flags"]["strict"]
                                for fm in flat_meta),
        "form": {"M": M, "walls": walls,
                 "affine": tuple(aff), "hinges": list(gam),
                 "gens": ser_gens},
    }, walls
