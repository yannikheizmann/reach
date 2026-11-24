#!/usr/bin/env python3
"""λ185 (unit 201) — the SC1 machinery library (COPIED, NOT imported).

PROVENANCE (declared, the skeleton §5): this file is a VERBATIM COPY of
audits/lambda112-bytes-sc1-census/l112_bytes_sc1_census.py lines 54-757
(the module body from `import functools` through the end of
integral_over_W), i.e. the λ112 copy of the λ103 machinery + the
independent serializers + the moment engine — stopping exactly at
λ112's "THE CENSUS (per net)" separator (l.753+).  l112 itself is NOT
import-safe (it runs its census at module top level), hence this copy —
the λ112->λ103 copy path, followed exactly as sanctioned there.

ERRATUM (recorded, dated 2026-11-22, pre-run, BEFORE any measurement):
the first draft of this header claimed a copy of λ112 l.54-935
"including norm_line_triple + build_sc1_form".  First-hand verification
this date (function inventory + tail read) shows the copy actually ends
at integral_over_W (λ112 l.715, ending l.757 of that file, immediately
before the census separator): `norm_line_triple` (λ112 l.759-779) and
`build_sc1_form` (λ112 l.780-935) are NOT in the copied body.  They are
NOT silently missing: `norm_line_triple` is copied VERBATIM below the
end-marker (the gcd sensitivity datum that build_sc1_form's body
uses), and `build_sc1_form`'s body is reimplemented below as the
ADAPTED `build_sc1_form_member` exactly as the skeleton §5 declared
("the frozen build_sc1_form body reused verbatim with the wall-set
input parameterized").  The skeleton §5 text itself never named a line
range; the range error lived only in this header.  Recorded here and
in the lane's results layer §10.0; never silent.

DECLARED ADAPTATIONS (each marked ADAPTED at its site, never silent):
(i) the module docstring is replaced by THIS header (the λ112 census
    purpose text does not apply); everything from `import functools`
    through the end of `integral_over_W` is byte-identical to λ112
    l.54-757 (verified: the copied body's function inventory is the λ112
    inventory truncated at integral_over_W, nothing else changed);
(ii) appended below the copied body, each marked at its site:
    `norm_line_triple` (VERBATIM λ112 l.759-779) and
    `build_sc1_form_member(net, nid, M, walls)` — the ONE mechanical
    extension declared at the λ185 skeleton §5: build_sc1_form's body
    with the wall set (and box M) passed IN as the member's own stored
    line set instead of read from rep["region"]; the region-bytes
    assertions (br1 == rep == R50 == R51) and the R50 kink-escape
    column check are NET-level positive controls that do not apply to a
    member line set (skeleton §5 adaptation (iii)) and are NOT executed
    there; the SC1 string itself is returned alongside the byte counts
    (λ112 discarded it);
(iii) the per-net census + MAIN sections of λ112 (l.753 onward, except
    the two functions named in (ii)) are NOT copied — this library
    executes no census at import.
"""
import functools
import importlib.util
import itertools
import json
import math
import os
import statistics
import time
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
HERE = os.path.join(ROOT, "audits", "lambda112-bytes-sc1-census")
EXP28 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")
EXP50 = os.path.join(ROOT, "experiments", "exp-050-h014-moment-fingerprint")
EXP51 = os.path.join(ROOT, "experiments", "exp-051-h015-comparison-key-census")

# The 28-net exp-038 cohort — the frozen NETS list, VERBATIM from the
# exp-051 prereg §1 (quote-checked against run_exp051.py l.163-164).
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

WLO, WHI = F(-4), F(4)   # the frozen working box W (exp-038/exp-050)

fails = []
t0 = time.time()


def bar(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}: {detail}")
    if not ok:
        fails.append(tag)
    return ok


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps = fc1.reps
net_eval_of = reps.net_eval

# --- frozen columns (read-only) -------------------------------------
with open(os.path.join(EXP50, "results-e050.json")) as fh:
    R50 = json.load(fh)["cohort"]
with open(os.path.join(EXP51, "results-e051.json")) as fh:
    R51 = json.load(fh)["cohort"]


def netid(k):
    return "rand%02d" % k


# =====================================================================
# COPIED λ103 MACHINERY (provenance in the module docstring)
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
# order — the sign convention declared in the report)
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


# =====================================================================
# INDEPENDENT SERIALIZERS (V5)
# =====================================================================

def fmt_frac(q):
    """S2's independent fraction formatter: built from (numerator,
    denominator) integers, NOT str(Fraction)."""
    q = F(q)
    n, d = q.numerator, q.denominator
    if d == 1:
        return str(n)
    return "%d/%d" % (n, d)


def ser1_bytes_SC1(nid, M, walls, aff, gam, flat_entries):
    """S1: build the whole FING-SC1 string, count UTF-8 bytes."""
    ls = ";".join(",".join(str(v) for v in w) for w in walls)
    af = ",".join(str(v) for v in aff)
    gs = ";".join(str(v) for v in gam)
    fs = ";".join("%d,%d,%d=%s" % (i, j, m, str(b))
                  for (i, j, m, b) in flat_entries)
    s = "SC1:%s|%s|%s|%s|%s|%s" % (nid, str(M), ls, af, gs, fs)
    return len(s.encode("utf-8")), s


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


def ser2_bytes_mom(nid, value):
    """S2 arithmetic for the pinned FING moment encoding
    'FING:<netid>|0,0|<value>'."""
    return len("FING:") + len(nid) + 1 + len("0,0") + 1 \
        + len(fmt_frac(value))


# =====================================================================
# THE INDEPENDENT MOMENT ENGINE (V6): arrangement cells of the frozen
# wall lines clipped to W; exact shoelace + polygon centroid; f at the
# centroid via the frozen net_eval — a different path from exp-050's
# per-piece Green's-theorem clipping.
# =====================================================================

def integral_over_W(net, walls):
    box = box_cons(WHI)
    total = F(0)
    area_sum = F(0)
    for combo in cells_of(walls, box):
        vs = cell_poly(walls, combo, box)
        assert len(vs) >= 3, "full-dim cell with <3 vertices"
        c0 = (sum(p[0] for p in vs) / len(vs),
              sum(p[1] for p in vs) / len(vs))
        vs.sort(key=functools.cmp_to_key(
            lambda p, q: cmp_angle((p[0] - c0[0], p[1] - c0[1]),
                                   (q[0] - c0[0], q[1] - c0[1]))))
        A2 = sum(vs[i][0] * vs[(i + 1) % len(vs)][1]
                 - vs[(i + 1) % len(vs)][0] * vs[i][1]
                 for i in range(len(vs)))
        assert A2 != 0, "degenerate cell ring"
        if A2 < 0:
            vs = vs[::-1]
            A2 = -A2
        A = A2 / 2
        area_sum += A
        # BUGFIX (recorded): the polygon centroid is
        # Cx = Σ(x_i + x_{i+1})*cross_i / (6*A) with A = A2/2 — the
        # first draft divided by 6*A2 (2x too large), placing every
        # centroid at HALF its true position (areas were unaffected,
        # so the coverage gate still passed). Unit-square check:
        # Σ=3, A2=2 -> 3/(6*1)=1/2, not 3/12=1/4.
        cx = sum((vs[i][0] + vs[(i + 1) % len(vs)][0])
                 * (vs[i][0] * vs[(i + 1) % len(vs)][1]
                    - vs[(i + 1) % len(vs)][0] * vs[i][1])
                 for i in range(len(vs))) / (6 * A)
        cy = sum((vs[i][1] + vs[(i + 1) % len(vs)][1])
                 * (vs[i][0] * vs[(i + 1) % len(vs)][1]
                    - vs[(i + 1) % len(vs)][0] * vs[i][1])
                 for i in range(len(vs))) / (6 * A)
        total += A * net_eval_of(net, (cx, cy))
    assert area_sum == F(64), f"W-area {area_sum} != 64"
    return total


# =====================================================================

# end of the λ112 verbatim copy (l.54-757: `import functools` through
# the end of integral_over_W, per the corrected header PROVENANCE +
# ERRATUM note above)


# =====================================================================
# λ185 ADAPTED SECTION (skeleton §5; see header DECLARED ADAPTATIONS)
# =====================================================================

def norm_line_triple(t):
    """VERBATIM λ112 l.759-779 (copied from below the census separator
    because build_sc1_form_member's line-normalization sensitivity
    uses it; the λ112 census section itself is NOT copied):
    gcd-reduced line triple (the line-normalization sensitivity
    datum): scale the triple to integers over the lcm of denominators,
    divide by the gcd."""
    L = 1
    for v in t:
        d = F(v).denominator
        L = L * d // math.gcd(L, d)
    ints = []
    for v in t:
        q = F(v) * L
        assert q.denominator == 1
        ints.append(q.numerator)
    g = 0
    for v in ints:
        g = math.gcd(g, abs(v))
    if g == 0:
        return tuple(F(v) for v in t)
    return tuple(F(v, L) for v in [iv // g for iv in ints])


def build_sc1_form_member(net, nid, M, walls):
    """ADAPTED from λ112 build_sc1_form (l.780-935), per the skeleton
    §5 declared adaptation (the ONE mechanical extension): the frozen
    body reused verbatim with the wall set passed IN as the member's
    own stored line set (already deduplicated by the scale-invariant
    line_norm key, sign-canonicalized, sorted — the exp-018 storage
    convention) and the box M parameterized.  The NET-level positive
    controls that do not apply to a member line set are NOT executed
    here (skeleton §5 adaptation (iii)): the bytes_region formula
    asserts (br1 == rep == R50 == R51), the R50 kink-escape column
    check, bytes_mom, bytes_par.  Everything else is VERBATIM λ112
    build_sc1_form: V7b duplicate contingency, flat census, SC1
    generator rule + determinism, the V2a dim count, the V2b exact
    solve, the V2c fresh-point sweep, both serializers, the A-UNI16
    and gcd sensitivities.  The SC1 string is RETURNED (λ112
    discarded it).  Raises AssertionError on any failed check — the
    CALLER records the failure, never forces past it (F1(b))."""
    M = F(M)
    walls = [tuple(F(v) for v in w) for w in walls]
    n = len(walls)

    # V7b: geometric-duplicate wall contingency (parallel-distinct is
    # fine; a true duplicate would degenerate the basis -> HALT and
    # record honestly)
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            # BUGFIX (recorded): the first draft tested only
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
    dim_meas, ncell, nedge = dim_S(walls, box_cons(M))
    assert dim_meas == dimb, \
        f"{nid}: dim S {dim_meas} != {dimb} (n={n}, delta={delta})"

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

    # flat entries for the serialization: star sub-triple's FROZEN
    # rep-line indices + beta, in gens order
    entries = []
    gi = 0
    for (pt, ks, gl) in flat_data:
        for g in gl:
            b = bet[gi]
            gi += 1
            idx = [ks[t] for t in g["sub"]]
            entries.append((idx[0], idx[1], idx[2], b))
    assert gi == len(bet)

    # ---- byte accountings (V5: two independent serializers) ---------
    b1, s1 = ser1_bytes_SC1(nid, M, walls, aff, gam, entries)
    b2 = ser2_bytes_SC1(nid, M, walls, aff, gam, entries)
    assert b1 == b2, f"{nid}: serializer disagreement {b1} != {b2}"

    # A-UNI16 sensitivity: 16 bytes per rational, 1 byte per index int,
    # +8 structural overhead
    R_rat = 1 + 3 * n + 3 + n + len(bet)
    I_idx = 3 * len(entries)
    b16 = 16 * R_rat + I_idx + 8

    # line-normalization sensitivity (gcd-reduced triples, FING delta)
    walls_norm = [norm_line_triple(w) for w in walls]
    b1n, _ = ser1_bytes_SC1(nid, M, walls_norm, aff, gam, entries)
    gcd_delta = b1 - b1n

    return {
        "net": nid, "M": str(M), "n_walls": n,
        "dim_S": dim_meas, "n_cells_dimS": ncell, "delta": delta,
        "flats": flat_meta, "n_flats": len(flats),
        "bytes_SC1": b1, "sc1_string": s1,
        "bytes_SC1_A16": b16, "line_gcd_delta": gcd_delta,
        "coeffs": {"affine": [str(v) for v in aff],
                   "hinges": [str(v) for v in gam],
                   "flats": [str(e[3]) for e in entries]},
        "max_coeff_chars": max(len(str(v)) for v in coeffs),
        "kge4_any": any(fm["flags"]["kge4"] for fm in flat_meta),
        "rescaled_any": any(fm["flags"]["rescaled"] for fm in flat_meta),
        "strict_any_false": any(not fm["flags"]["strict"]
                                for fm in flat_meta),
    }
