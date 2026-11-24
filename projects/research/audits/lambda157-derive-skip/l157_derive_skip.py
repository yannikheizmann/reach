#!/usr/bin/env python3
"""λ157 (unit 173) — C-4 DERIVE-SKIP: the enumeration-free incremental derive.
Is the 33–237× compile cost an algorithm artifact or a complexity boundary
of exact stream-side derivation?

PREREGISTRATION: report.md in this directory, frozen at commit e5a264b
BEFORE this implementation existed.  Bars (VERBATIM register §C-4 item 3),
the incremental algorithm (§4: stored-order line insertion; exact
split/merge clip; per-cell affine pieces composed FROM THE COEFFICIENTS —
affine + Σγ_w ε_w l_w + flat-generator activity, the λ135 semantics with
only the enumeration strategy replaced; the λ135 V-aff verification
verbatim; A-VERBATIM assembly PRIMARY + A-RIDE secondary non-gating),
falsifiers F1/F2/F3 (incl. the enumeration-free runtime sentinel), the
verification battery, and the op convention are all frozen there.  This
file implements exactly that prereg.

MACHINERY PROVENANCE (copied VERBATIM with dated provenance, never
imported-statefully — per the register §C-4 dependency check; the copies
are extracted byte-exact from audits/lambda135-s-form/l135_sform.py (which
itself carries dated provenance to λ112/λ115/λ103), 2026-11-22, this lane;
the ONLY adaptations are dated inline and value-identical unless declared):
  - cells_of: the F3 sentinel guard (dated).
  - _rescaled_gen / sc1_gens_for_flat / reconstruct_gens: the STRUCTURED
    PARAMS adaptation (dated, prereg §4 D2′) — the frozen rule logic is
    unchanged; the picked candidate's (pair, eps, li, lj) + κ + the
    sign-normalized lines are recorded alongside the unchanged closures.
  - derive_structure: one unpack line (dated).
  Frozen loaders imported UNMODIFIED: run_fc1.py (main-guard verified)
  → reps.  probe_l92.py NEVER imported; l78-fg-p1-verify2.py NEVER
  imported; probe_pair87.py NEVER imported (not needed; the λ136 incident
  layer's caller-side wrapper rule noted and moot for this lane).

EXACTNESS: exact Fractions everywhere in values, structure, and bar
comparisons; zero floating arithmetic in any decision path (F1).  Op
accounting: the CF arithmetic-level counter is the λ115-convention cost
column (exactly as λ135's derive′ was measured); the NEW code additionally
carries independent site-level counters, asserted equal to CF on the
pure-new phases (F2 dual-counter discipline, prereg §4.2).

NO GLUING of equal-term cells anywhere (the H024 piece-level variant is a
different, DEFERRED orchestrator adjudication — binding scope declaration).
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

# λ157 F3 sentinel (dated 2026-11-22): cells_of is the 2^n-combo enumerator.
# It exists in this module ONLY for the verification battery's λ135-machinery
# re-derivation (derive_structure), OUTSIDE the counted incremental pipeline;
# the sentinel counts its calls so the pipeline can assert it never fired.
ENUM_GUARD = {"cells_of_calls": 0}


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
# COPIED λ112 MACHINERY (verbatim from l135_sform.py; provenance in the
# module docstring; dated adaptations inline)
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
    ENUM_GUARD["cells_of_calls"] += 1   # λ157 F3 sentinel (dated 2026-11-22)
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
    Returns fn or None.
    (ADAPTED 2026-11-22 λ157, dated, value-identical: ALSO returns the
    rescale factors (li, lj) that the closure hides — needed for the
    coefficient-side piece composition (prereg §4 D2′); the fn itself is
    unchanged.)"""
    ai = norm[i][:2]
    aj = norm[j][:2]
    am = norm[m][:2]
    c1 = ai[0] * am[1] - ai[1] * am[0]      # cross(ai, am)
    c2 = aj[0] * am[1] - aj[1] * am[0]      # cross(aj, am)
    if c1 == 0 or c2 == 0:
        return None, None, None
    for t in (F(1), F(-1)):
        li = ej * c2 * t
        lj = ei * c1 * t
        if li > 0 and lj > 0:
            l_i, l_j = norm[i], norm[j]

            def fn(x, y, l_i=l_i, l_j=l_j, ei=ei, ej=ej, li=li, lj=lj):
                u = ei * li * (l_i[0] * x + l_i[1] * y + l_i[2])
                v = ej * lj * (l_j[0] * x + l_j[1] * y + l_j[2])
                return max(F(0), u, v)
            return fn, li, lj
    return None, None, None


def sc1_gens_for_flat(lines_at_flat, FPT):
    """The frozen SC1 rule on one flat (λ112 copy, verbatim). Returns
    (gens, flags, norm); gens[i] = {fn (SC1-normalized), raw, sub}.
    (ADAPTED 2026-11-22 λ157, dated, value-identical: the picked candidate's
    structured parameters — (pair, eps, third, li, lj) and the κ factor —
    are recorded alongside each generator for the coefficient-side piece
    composition (prereg §4 D2′); every fn is UNCHANGED.)"""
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
            return v["fn"], True, {"pair": v["pair"], "eps": v["eps"],
                                   "third": v["third"],
                                   "li": F(1), "lj": F(1)}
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
                fn, li, lj = _rescaled_gen(norm, FPT, i, j, ei, ej, m3[0])
                if fn is not None:
                    return fn, False, {"pair": (i, j), "eps": (ei, ej),
                                      "third": m3[0], "li": li, "lj": lj}
        return None, None, None

    picks = []
    flags = {"k": k, "strict": True, "rescaled": False, "kge4": k >= 4}
    if k == 3:
        fn, strict, pd = pick_for_sub((0, 1, 2))
        assert fn is not None, \
            f"no valid generator (strict or rescaled) at flat {FPT}"
        picks.append(((0, 1, 2), fn, pd))
        flags["strict"] = strict
        flags["rescaled"] = (not strict)
    else:
        order = sorted(range(k), key=lambda i: canon_key(norm[i][:2]))
        hub = order[:2]
        for mm in order[2:]:
            sub = tuple(sorted(hub + [mm]))
            fn, strict, pd = pick_for_sub(sub, prefer_pair=hub)
            assert fn is not None, \
                f"star sub {sub} has no generator at flat {FPT}"
            picks.append((sub, fn, pd))
            flags["strict"] &= strict
            flags["rescaled"] |= (not strict)

    out = []
    for (sub, fn, pd) in picks:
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
        pdd = dict(pd)
        pdd["kappa"] = kap
        out.append({"fn": sc1fn, "raw": fn, "sub": sub, "params": pdd})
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
# COPIED λ115 MACHINERY (verbatim from l135_sform.py; provenance in the
# module docstring; dated adaptations inline)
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
# COPIED λ135 STREAM/DERIVE MACHINERY (verbatim from l135_sform.py;
# reconstruct_gens carries the dated D2′ structured-params adaptation)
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
    lines + the frozen public λ103 rule (needs NO net, NO f).
    (ADAPTED 2026-11-22 λ157, dated, value-identical: ALSO returns the
    structured parameters per entry — the picked pair's GLOBAL line
    indices (gi, gj, gm), the eps signs (ei, ej), the rescale factors
    (li, lj), the SC1 factor kappa, the sign-normalized line triples
    (ngi, ngj, ngm) and their norm flips (sgi, sgj, sgm) — everything
    the coefficient-side piece composition (prereg §4 D2′/P) needs that
    the frozen closure hides. The returned closures are UNCHANGED.)"""
    walls = st["walls"]
    gens = []
    params = []
    for (i, j, m, b) in st["entries"]:
        ks = tuple(sorted((i, j, m)))
        sub_lines = [walls[t] for t in ks]
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        assert det != 0
        FPT = (((-c1) * b2 - b1 * (-c2)) / det,
               (a1 * (-c2) - (-c1) * a2) / det)
        gl, flags, norm = sc1_gens_for_flat(sub_lines, FPT)
        assert len(gl) == 1 and flags["k"] == 3, \
            "non-k3 flat in generator reconstruction"
        assert tuple(ks[t] for t in gl[0]["sub"]) == (i, j, m), \
            "reconstructed generator sub != stored entry triple"
        g0 = gl[0]
        pd = g0["params"]
        pi_, pj_ = pd["pair"]
        tl = pd["third"]
        ngi, ngj, ngm = norm[pi_], norm[pj_], norm[tl]
        sgi = 1 if ngi == sub_lines[pi_] else -1
        sgj = 1 if ngj == sub_lines[pj_] else -1
        sgm = 1 if ngm == sub_lines[tl] else -1
        params.append({"gi": ks[pi_], "gj": ks[pj_], "gm": ks[tl],
                       "ngi": ngi, "ngj": ngj, "ngm": ngm,
                       "sgi": sgi, "sgj": sgj, "sgm": sgm,
                       "ei": pd["eps"][0], "ej": pd["eps"][1],
                       "li": pd["li"], "lj": pd["lj"],
                       "kappa": pd["kappa"]})
        gens.append(g0["fn"])
    assert len(gens) == len(st["entries"])
    return gens, params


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


# =====================================================================
# COPIED λ135 FITS + BATTERY PATH (verbatim from l135_sform.py; one dated
# unpack line in derive_structure for the adapted D2′)
# =====================================================================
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
    gens, _gparams = reconstruct_gens(st)          # D2 (λ157 dated: the
    #                                             adapted D2 also returns
    #                                             structured params; the
    #                                             battery path ignores them)
    fstr = make_f_stream(st, gens)                   # D3
    combos = enumerate_cells(st)                     # D4
    cells = fit_terms(st, fstr, combos)              # D5
    struct = build_structure(cells, st["M"])         # D6
    return struct, gens, fstr, len(combos)


# =====================================================================

# =====================================================================
# λ157 NEW CODE — the enumeration-free incremental derive (prereg §4).
# Everything below is new lane code (site-counted where declared);
# the F3 sentinel and the polynomiality counter are enforced here.
# =====================================================================

SITE = {"mul": 0, "add": 0, "cmp": 0, "div": 0}


def site_reset():
    for k in SITE:
        SITE[k] = 0


def site_snap():
    return {k: SITE[k] for k in ("mul", "add", "cmp", "div")}


def _tot(d):
    return d["mul"] + d["add"] + d["cmp"] + d["div"]


def walk_cells(st, box):
    """W1–W3 (prereg §4): insert the stream's wall lines one at a time
    in STORED order; maintain the full-dim cells by exact convex split
    (Sutherland–Hodgman with strict-opposite-sign crossings; boundary
    vertices belong to both closed children); maintain per cell the
    ε-sign vector and the incremental hinge accumulator
    h = (aff[1], aff[2], aff[0]) + Σ_w ±γ_w·(a_w, b_w, c_w).
    ENUMERATION-FREE by construction (F3): no cells_of / no sign-combo
    iteration anywhere inside; the runtime sentinel + the returned
    polynomiality counters are audited by the caller.
    Every exact rational operation is site-counted here and must be
    CF-counted identically in the wrap run (F2)."""
    walls = st["walls"]
    gam = st["hinges"]
    aff = st["aff"]
    M = st["M"]
    nM = -M                                              # SITE: 1 add
    SITE["add"] += 1
    poly0 = [(nM, nM), (M, nM), (M, M), (nM, M)]
    cells = [{"poly": poly0, "signs": (),
              "h": (aff[1], aff[2], aff[0])}]
    meta = {"created": 1, "killed": 0, "clip_tests": 0, "crossings": 0}
    for w, (a, b, c) in enumerate(walls):
        g = gam[w]
        newcells = []
        for cell in cells:
            poly = cell["poly"]
            n = len(poly)
            # per-vertex line values (site-counted; mirrors CF)
            ls = []
            for (px, py) in poly:
                t1 = a * px
                SITE["mul"] += 1
                t2 = b * py
                SITE["mul"] += 1
                lv = t1 + t2
                SITE["add"] += 1
                lv = lv + c
                SITE["add"] += 1
                ls.append(lv)
            sg = []
            for lv in ls:
                if lv > 0:
                    SITE["cmp"] += 1
                    sg.append(1)
                elif lv < 0:
                    SITE["cmp"] += 2
                    sg.append(-1)
                else:
                    SITE["cmp"] += 2
                    sg.append(0)
            # exact split: closed children; crossing only on strictly
            # opposite endpoint signs (touches keep the shared vertex)
            plus = []
            minus = []
            for i in range(n):
                p = poly[i]
                q = poly[(i + 1) % n]
                lp = ls[i]
                lq = ls[(i + 1) % n]
                if sg[i] >= 0:
                    plus.append(p)
                if sg[i] <= 0:
                    minus.append(p)
                if sg[i] * sg[(i + 1) % n] == -1:
                    d = lp - lq
                    SITE["add"] += 1
                    t = lp / d
                    SITE["div"] += 1
                    dqx = q[0] - p[0]
                    SITE["add"] += 1
                    dqy = q[1] - p[1]
                    SITE["add"] += 1
                    tx = t * dqx
                    SITE["mul"] += 1
                    ty = t * dqy
                    SITE["mul"] += 1
                    rx = p[0] + tx
                    SITE["add"] += 1
                    ry = p[1] + ty
                    SITE["add"] += 1
                    r = (rx, ry)
                    plus.append(r)
                    minus.append(r)
                    meta["crossings"] += 1
                meta["clip_tests"] += 1

            def dedup(pp):
                out = []
                for v in pp:
                    if not out or out[-1] != v:
                        out.append(v)
                while len(out) > 1 and out[0] == out[-1]:
                    out.pop()
                return out

            def area2(pp):
                m = len(pp)
                acc = pp[0][0] * pp[1][1]
                SITE["mul"] += 1
                acc2 = pp[0][1] * pp[1][0]
                SITE["mul"] += 1
                tot = acc - acc2
                SITE["add"] += 1
                for i2 in range(1, m):
                    p2 = pp[i2]
                    q2 = pp[(i2 + 1) % m]
                    t1 = p2[0] * q2[1]
                    SITE["mul"] += 1
                    t2 = p2[1] * q2[0]
                    SITE["mul"] += 1
                    tot = tot + t1
                    SITE["add"] += 1
                    tot = tot - t2
                    SITE["add"] += 1
                return tot

            children = []
            for (pp, sbit) in ((plus, 1), (minus, 0)):
                pp = dedup(pp)
                if len(pp) < 3:
                    meta["killed"] += 1
                    continue
                if area2(pp) == 0:
                    meta["killed"] += 1
                    continue
                h = cell["h"]
                if sbit == 1:
                    h0 = h[0] + g * a
                    SITE["mul"] += 1
                    SITE["add"] += 1
                    h1 = h[1] + g * b
                    SITE["mul"] += 1
                    SITE["add"] += 1
                    h2 = h[2] + g * c
                    SITE["mul"] += 1
                    SITE["add"] += 1
                else:
                    h0 = h[0] - g * a
                    SITE["mul"] += 1
                    SITE["add"] += 1
                    h1 = h[1] - g * b
                    SITE["mul"] += 1
                    SITE["add"] += 1
                    h2 = h[2] - g * c
                    SITE["mul"] += 1
                    SITE["add"] += 1
                children.append({"poly": pp,
                                  "signs": cell["signs"] + (sbit,),
                                  "h": (h0, h1, h2)})
                meta["created"] += 1
            newcells.extend(children)
        cells = newcells
    # W3: canonical λ135 cell dicts (combo-sorted; cons in the frozen
    # wall-order + box construction, site-counted mirror of cons_for)
    out = []
    for cell in cells:
        combo = cell["signs"]
        cons3 = []
        for ((a, b, c), s) in zip(walls, combo):
            if s:
                cons3.append((a, b, c))
            else:
                na = -a
                nb = -b
                nc = -c
                SITE["add"] += 3
                cons3.append((na, nb, nc))
        cons3 = cons3 + list(box)
        cons = []
        for (A, B, C) in cons3:
            nA = -A
            nB = -B
            SITE["add"] += 2
            cons.append(((nA, nB), C))
        out.append({"cons": cons, "combo": combo, "h": cell["h"],
                    "poly": cell["poly"]})
    out.sort(key=lambda cc_: cc_["combo"])
    return out, meta


def derive_pieces(st, gparams, cells):
    """P (prereg §4): per-entry piece precompute (once) + per-cell
    flat-generator piece selection from the cell's OWN sign bits via the
    proven third-line identity u−v = δ·ℓ̃_m (integer control flow,
    uncounted) + term composition from the coefficients.  Site-counted;
    the CF re-run must agree (F2)."""
    pre = []
    for e, (i, j, m, beta) in enumerate(st["entries"]):
        pd = gparams[e]
        li = pd["li"]
        lj = pd["lj"]
        kap = pd["kappa"]
        ngi = pd["ngi"]
        ngj = pd["ngj"]
        ngm = pd["ngm"]
        sU = li * pd["ei"]
        SITE["mul"] += 1
        sV = lj * pd["ej"]
        SITE["mul"] += 1
        fU = sU / kap
        SITE["div"] += 1
        fV = sV / kap
        SITE["div"] += 1
        pU = (fU * ngi[0], fU * ngi[1], fU * ngi[2])
        SITE["mul"] += 3
        pV = (fV * ngj[0], fV * ngj[1], fV * ngj[2])
        SITE["mul"] += 3
        # u−v as a linear form: (sU·ngi − sV·ngj); the third-line
        # identity says it is exactly δ·ℓ̃_gm with δ ≠ 0
        ua = sU * ngi[0]
        SITE["mul"] += 1
        ub = sU * ngi[1]
        SITE["mul"] += 1
        va = sV * ngj[0]
        SITE["mul"] += 1
        vb = sV * ngj[1]
        SITE["mul"] += 1
        wa = ua - va
        SITE["add"] += 1
        wb = ub - vb
        SITE["add"] += 1
        cr1 = wa * ngm[1]
        SITE["mul"] += 1
        cr2 = wb * ngm[0]
        SITE["mul"] += 1
        cross_t = cr1 - cr2
        SITE["add"] += 1
        assert cross_t == 0, "third-line identity violated (directions)"
        if ngm[0] != 0:
            delta = wa / ngm[0]
            SITE["div"] += 1
        else:
            delta = wb / ngm[1]
            SITE["div"] += 1
        assert delta != 0, "third-line identity: δ == 0"
        uc = sU * ngi[2]
        SITE["mul"] += 1
        vc = sV * ngj[2]
        SITE["mul"] += 1
        wc = uc - vc
        SITE["add"] += 1
        dc = delta * ngm[2]
        SITE["mul"] += 1
        assert wc == dc, "third-line identity violated (constants)"
        SITE["cmp"] += 1
        dpos = delta > 0
        pre.append({"gi": pd["gi"], "gj": pd["gj"], "gm": pd["gm"],
                    "ei": pd["ei"], "ej": pd["ej"],
                    "sgi": pd["sgi"], "sgj": pd["sgj"],
                    "sgm": pd["sgm"],
                    "pU": pU, "pV": pV, "dpos": dpos, "beta": beta})
    for cell in cells:
        combo = cell["combo"]
        h = cell["h"]
        t0 = h[0]
        t1 = h[1]
        tb = h[2]
        for pd in pre:
            s_gi = combo[pd["gi"]]
            s_gj = combo[pd["gj"]]
            s_gm = combo[pd["gm"]]
            # signs of u, v on the cell interior (pure integer logic)
            su = pd["ei"] * pd["sgi"] * (2 * s_gi - 1)
            sv = pd["ej"] * pd["sgj"] * (2 * s_gj - 1)
            if su < 0 and sv < 0:
                continue                          # generator flat: piece 0
            if su > 0 and sv < 0:
                piece = pd["pU"]
            elif su < 0 and sv > 0:
                piece = pd["pV"]
            else:
                # su>0, sv>0: u ≥ v ⟺ sign(δ)·sign(ℓ̃_gm on cell) ≥ 0
                tm = pd["sgm"] * (2 * s_gm - 1)
                if (tm > 0) == pd["dpos"]:
                    piece = pd["pU"]
                else:
                    piece = pd["pV"]
            beta = pd["beta"]
            t0 = t0 + beta * piece[0]
            SITE["mul"] += 1
            SITE["add"] += 1
            t1 = t1 + beta * piece[1]
            SITE["mul"] += 1
            SITE["add"] += 1
            tb = tb + beta * piece[2]
            SITE["mul"] += 1
            SITE["add"] += 1
        cell["term"] = ((t0, t1), tb)
    return pre


def verify_cells(fstr, cells):
    """V (prereg §4): the λ135 D5 affinity-verification semantics
    VERBATIM — the composed piece vs the stream expansion at every
    interior centroid-to-vertex midpoint, every polygon edge-midpoint,
    and every polygon vertex of the closed cell.  Any mismatch is
    KILL-grade.  Point construction + piece evaluation are
    site-counted; the fstr evals are CF-counted copied machinery (their
    share is identified by the caller for the F2 assert)."""
    n_pts = 0
    for cell in cells:
        vs = cell["poly"]
        n = len(vs)
        accx = vs[0][0]
        for p in vs[1:]:
            accx = accx + p[0]
            SITE["add"] += 1
        accy = vs[0][1]
        for p in vs[1:]:
            accy = accy + p[1]
            SITE["add"] += 1
        cx = accx / n
        SITE["div"] += 1
        cy = accy / n
        SITE["div"] += 1
        (t0, t1), tb = cell["term"]

        def piece_at(px, py, t0=t0, t1=t1, tb=tb):
            v = t0 * px
            SITE["mul"] += 1
            v = v + t1 * py
            SITE["mul"] += 1
            SITE["add"] += 1
            v = v + tb
            SITE["add"] += 1
            return v

        for k2 in range(n):
            mx = (cx + vs[k2][0]) * F(1, 2)
            SITE["add"] += 1
            SITE["mul"] += 1
            my = (cy + vs[k2][1]) * F(1, 2)
            SITE["add"] += 1
            SITE["mul"] += 1
            assert piece_at(mx, my) == fstr(mx, my), \
                "composed-piece verification FAILED (interior midpoint)"
            n_pts += 1
            p = vs[k2]
            q = vs[(k2 + 1) % n]
            ex = (p[0] + q[0]) * F(1, 2)
            SITE["add"] += 1
            SITE["mul"] += 1
            ey = (p[1] + q[1]) * F(1, 2)
            SITE["add"] += 1
            SITE["mul"] += 1
            assert piece_at(ex, ey) == fstr(ex, ey), \
                "composed-piece verification FAILED (edge midpoint)"
            assert piece_at(p[0], p[1]) == fstr(p[0], p[1]), \
                "composed-piece verification FAILED (vertex)"
            n_pts += 2
    return n_pts


def _counted_fstr(fstr):
    """λ157: identifies the copied-machinery share (the stream-expansion
    evals) inside the verify phase's CF window so the F2 assert can
    strip it (SITE counts only the new code)."""
    tot = {"mul": 0, "add": 0, "cmp": 0, "div": 0}

    def wrapped(x, y):
        b = cnt_snap()
        v = fstr(x, y)
        a = cnt_snap()
        for k in tot:
            tot[k] += a[k] - b[k]
        return v
    return wrapped, tot


def derive_skip(st, wrap=False):
    """The counted incremental pipeline (prereg §4): D2′ + walk (W1–W3)
    + pieces (P) + verify (V) + assembly (A-VERBATIM).  wrap=False:
    exact-Fraction product run with SITE counters on the new code.
    wrap=True: CF-wrapped run — the λ115-convention derive_skip cost
    column, with the F2 dual-counter asserts on the new phases, plus
    the A-RIDE secondary cost.  Returns a result dict."""
    phases = {}
    if wrap:
        st = {"nid": st["nid"], "M": CF(st["M"]),
              "walls": cfify(st["walls"]), "aff": cfify(st["aff"]),
              "hinges": cfify(st["hinges"]),
              "entries": [(i, j, m, CF(b))
                          for (i, j, m, b) in st["entries"]]}
        box = cfify(box_cons(st["M"]))
    else:
        box = box_cons(st["M"])
    # -- D2′: generator reconstruction (copied machinery; CF-only cost)
    if wrap:
        cnt_reset()
    gens, gparams = reconstruct_gens(st)
    if wrap:
        # the strict-family li/lj are plain F(1) constants inside the
        # frozen rule; coerce the structured params so the pieces phase
        # arithmetic is CF-visible in BOTH families (F2 mirror)
        for pd in gparams:
            pd["li"] = CF(pd["li"])
            pd["lj"] = CF(pd["lj"])
            pd["kappa"] = CF(pd["kappa"])
            pd["ngi"] = tuple(CF(v) for v in pd["ngi"])
            pd["ngj"] = tuple(CF(v) for v in pd["ngj"])
            pd["ngm"] = tuple(CF(v) for v in pd["ngm"])
    phases["d2_gens"] = {"cnt": cnt_snap() if wrap else None}
    # -- W1–W3: the incremental walk (NEW code)
    site_reset()
    if wrap:
        cnt_reset()
    cells, wmeta = walk_cells(st, box)
    ph = {"site": site_snap()}
    if wrap:
        ph["cnt"] = cnt_snap()
    phases["walk"] = ph
    # -- P: pieces (NEW code)
    site_reset()
    if wrap:
        cnt_reset()
    derive_pieces(st, gparams, cells)
    ph = {"site": site_snap()}
    if wrap:
        ph["cnt"] = cnt_snap()
    phases["pieces"] = ph
    # -- V: verification (NEW code + the copied fstr machinery; the
    #      fstr build + eval shares are identified and stripped in F2)
    site_reset()
    if wrap:
        cnt_reset()
    fstr = make_f_stream(st, gens)
    fb = cnt_snap() if wrap else None
    fshr = None
    if wrap:
        fstr_w, fshr = _counted_fstr(fstr)
        n_vpts = verify_cells(fstr_w, cells)
    else:
        n_vpts = verify_cells(fstr, cells)
    ph = {"site": site_snap(), "fstr_build": fb, "fstr_share": fshr}
    if wrap:
        ph["cnt"] = cnt_snap()
    phases["verify"] = ph
    # -- A: assembly, A-VERBATIM (copied machinery; CF-only cost)
    can_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": c["term"]} for c in cells]
    polys = [c["poly"] for c in cells]
    if wrap:
        cnt_reset()
    struct = build_structure(can_cells, st["M"])
    phases["assembly"] = {"cnt": cnt_snap() if wrap else None}
    # -- A-RIDE (secondary, non-gating): assembly consuming the
    #    walk-maintained polygons; CF cost reported separately
    struct_ride = None
    if wrap:
        cnt_reset()
        struct_ride = build_structure_ride(can_cells, polys, st["M"])
        phases["assembly_ride"] = {"cnt": cnt_snap()}
    # -- F2: dual-counter agreement on the NEW phases
    if wrap:
        for k in ("mul", "add", "cmp", "div"):
            assert phases["walk"]["site"][k] == phases["walk"]["cnt"][k], \
                f"F2 walk disagreement ({k}): SITE " \
                f"{phases['walk']['site'][k]} != CF {phases['walk']['cnt'][k]}"
            assert phases["pieces"]["site"][k] == \
                phases["pieces"]["cnt"][k], \
                f"F2 pieces disagreement ({k})"
            assert phases["verify"]["site"][k] == \
                phases["verify"]["cnt"][k] - fb[k] - fshr[k], \
                f"F2 verify disagreement ({k})"
        phases["derive_skip_ops_total"] = sum(
            _tot(phases[p]["cnt"])
            for p in ("d2_gens", "walk", "pieces", "verify", "assembly"))
    else:
        phases["derive_skip_ops_site_total"] = sum(
            _tot(phases[p]["site"]) for p in ("walk", "pieces", "verify"))
    return {"struct": struct, "cells": can_cells, "polys": polys,
            "walked": cells, "phases": phases, "wmeta": wmeta,
            "n_vpts": n_vpts, "ride": struct_ride}


def cell_edge_pieces_rided(cell, poly, M):
    """(λ157 dated variant of the λ115 cell_edge_pieces: consumes the
    walk-maintained polygon instead of recomputing cell_vertices —
    the classical maintained-geometry dividend; value-identical,
    asserted against A-VERBATIM by the caller.)"""
    cons = cell["cons"]
    vs = poly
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


def build_structure_ride(cells, polys, M):
    """(λ157 dated variant of build_structure — the A-RIDE secondary
    reading, prereg §4: identical assembly logic consuming the
    walk-maintained polygons; output asserted equal to A-VERBATIM by
    the caller; CF cost reported separately, non-gating.)"""
    by_line = {}
    allverts = []
    for poly in polys:
        allverts.extend(poly)
    for cell, poly in zip(cells, polys):
        for (key, a1, a2, c, xlo, xhi) in \
                cell_edge_pieces_rided(cell, poly, M):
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
    for poly in polys:
        for p in poly:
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
            assert seps[t][0] > seps[t - 1][0], "in-slab crossing (RIDE BG3)"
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
            assert len(hits) == 1, "trapezoid sample not unique (RIDE BG2)"
            tcells.append(hits[0])
        slabs.append(slab)
        trap.append(tcells)
    return {"bs": bs, "slabs": slabs, "trap": trap, "cells": cells,
            "lines": lines, "M": M}


def uncf_struct(s):
    """Deep uncf of a CF struct (cells are dicts — the copied uncf
    recurses tuples/lists only, so cells are handled explicitly)."""
    out = {}
    for key in s:
        v = s[key]
        if key == "cells":
            out[key] = [{"cons": uncf(c["cons"]), "combo": c["combo"],
                         "term": uncf(c["term"])} for c in v]
        else:
            out[key] = uncf(v)
    return out


def struct_divergences(a, b):
    """PI (prereg §2.1 gate c / F1): full structural comparison with
    per-cell divergence identification. Returns a list ([] == identical)."""
    div = []
    if a["bs"] != b["bs"]:
        div.append({"field": "bs"})
    if a["slabs"] != b["slabs"]:
        div.append({"field": "slabs"})
    if a["trap"] != b["trap"]:
        div.append({"field": "trap"})
    if a["M"] != b["M"]:
        div.append({"field": "M"})
    if sorted(a["lines"]) != sorted(b["lines"]):
        div.append({"field": "lines"})
    if len(a["cells"]) != len(b["cells"]):
        div.append({"field": "n_cells", "a": len(a["cells"]),
                    "b": len(b["cells"])})
        return div
    for ca, cb in zip(a["cells"], b["cells"]):
        if ca["combo"] != cb["combo"]:
            div.append({"field": "cell-combo",
                        "combo": list(ca["combo"]),
                        "frozen": list(cb["combo"])})
            return div
        if ca["cons"] != cb["cons"]:
            div.append({"field": "cell-cons", "combo": list(ca["combo"])})
            return div
        if ca["term"] != cb["term"]:
            div.append({"field": "cell-term", "combo": list(ca["combo"]),
                        "frozen": [str(x) for x in cb["term"]],
                        "skip": [str(x) for x in ca["term"]]})
            return div
    return div


def mean_frac(xs):
    """Exact mean: sum (exact) / len. (λ135's semantics verbatim —
    bring-up bug #1, recorded 2026-11-22: this lane's first version
    seeded the accumulator with xs[0], which made int/int a float and
    broke the exact-Fraction PI comparison; found by the smoke run
    BEFORE any registered run.)"""
    tot = F(0)
    for v in xs:
        tot += F(v)
    return tot / len(xs)


def gen_battery(st, gens, gparams):
    """GEN (prereg §7): the coefficient-side piece decomposition is
    closure-equivalent to the frozen generator on per-flat sector
    samples (uncounted battery)."""
    walls = st["walls"]
    for e, (i, j, m, b) in enumerate(st["entries"]):
        fn = gens[e]
        pd = gparams[e]
        ks = tuple(sorted((i, j, m)))
        sub_lines = [walls[t] for t in ks]
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        FPT = (((-c1) * b2 - b1 * (-c2)) / det,
               (a1 * (-c2) - (-c1) * a2) / det)
        rays = rays_of(sub_lines, FPT)
        pts = sector_samples(FPT, rays) + [FPT]
        for (px, py) in pts:
            u = pd["li"] * pd["ei"] * (pd["ngi"][0] * px
                                        + pd["ngi"][1] * py
                                        + pd["ngi"][2])
            v = pd["lj"] * pd["ej"] * (pd["ngj"][0] * px
                                       + pd["ngj"][1] * py
                                       + pd["ngj"][2])
            piece = max(F(0), u, v) / pd["kappa"]
            assert piece == fn(px, py), \
                "GEN battery: composed piece != frozen closure"
    return True


def hinge_battery(st, walked):
    """WALK (prereg §7): the incremental hinge accumulator equals the
    direct one-shot coefficient sum on every final cell (uncounted)."""
    aff = st["aff"]
    gam = st["hinges"]
    walls = st["walls"]
    for cell in walked:
        combo = cell["combo"]
        h0 = aff[1]
        h1 = aff[2]
        hb = aff[0]
        for w, ((a, b, c), s) in enumerate(zip(walls, combo)):
            eps = 1 if s else -1
            g = gam[w]
            h0 = h0 + eps * g * a
            h1 = h1 + eps * g * b
            hb = hb + eps * g * c
        assert (h0, h1, hb) == cell["h"], \
            "WALK battery: incremental hinge != direct coefficient sum"
    return True


def poly_battery(can_cells, polys):
    """WALK-2 (prereg §7 gate d): every walk-maintained polygon equals
    the λ115 cell_vertices construction (vertex set; full-dim CCW)."""
    for cell, poly in zip(can_cells, polys):
        vs = cell_vertices(cell)
        assert set(poly) == set(vs), \
            "WALK-2: walked polygon != cell_vertices vertex set"
        assert len(poly) == len(vs), \
            "WALK-2: walked polygon has repeated vertices"
        acc = poly[0][0] * poly[1][1] - poly[0][1] * poly[1][0]
        for t in range(1, len(poly)):
            p = poly[t]
            q = poly[(t + 1) % len(poly)]
            acc = acc + p[0] * q[1] - p[1] * q[0]
        assert acc > 0, "WALK-2: non-CCW walked polygon"
    return True


def process_net(k):
    nid = "rand%02d" % k
    rec = {"net": nid, "k": k}
    t_net0 = time.time()
    # ---- substrate (frozen loaders; NOT part of the derive cost)
    net = fc1.random_net(k)[0]
    rep = reps.build(net)
    M = rep["M"]
    walls = [tuple(F(v) for v in w) for w in rep["region"]["walls"]]
    rec112 = R112[nid]
    srec = build_stream(nid, rec112, walls, M)        # R1 anchors inside
    st = parse_stream(srec["s"])                      # D1
    assert st["walls"] == walls
    assert st["aff"] == [F(s) for s in rec112["coeffs"]["affine"]]
    assert st["hinges"] == [F(s) for s in rec112["coeffs"]["hinges"]]
    assert str(M) == str(st["M"])
    r135 = R135[nid]
    fr = R115[nid]
    # ---- G0: stream expansion vs net (uncounted 9x9 sweep)
    gens0, gp0 = reconstruct_gens(st)
    fstr0 = make_f_stream(st, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = st["M"] * F(i - 4, 4)
            py = st["M"] * F(j - 4, 4)
            if fstr0(px, py) != reps.net_eval(net, (px, py)):
                mism0 += 1
    assert mism0 == 0, "G0: stream expansion != net on sweep"
    gen_battery(st, gens0, gp0)
    # ---- F3: sentinel snapshot before the counted pipeline
    g0 = ENUM_GUARD["cells_of_calls"]
    # ---- the counted incremental pipeline (plain product run)
    t0 = time.time()
    P = derive_skip(st, wrap=False)
    t_plain = time.time() - t0
    # ---- the counted incremental pipeline (CF cost run; F2 inside)
    t0 = time.time()
    C = derive_skip(st, wrap=True)
    t_cf = time.time() - t0
    assert C["wmeta"] == P["wmeta"], "plain/CF walk-meta divergence"
    assert ENUM_GUARD["cells_of_calls"] == g0, \
        "F3 VIOLATION: 2^n sign-combo enumeration fired inside the " \
        "incremental route"
    n_walls = len(st["walls"])
    n_final = len(P["cells"])
    assert P["wmeta"]["created"] <= 1 + n_walls * n_final, \
        "F3: polynomiality bound violated"
    # ---- plain == CF (the dual runs agree on the product)
    assert not struct_divergences(uncf_struct(C["struct"]), P["struct"]), \
        "plain/CF struct divergence (F2-grade)"
    # ---- R4: cell count vs both frozen anchors
    assert n_final == rec112["n_cells_dimS"] == r135["derived_cells"], \
        "R4: cell-count anchor"
    # ---- batteries over the walked product (uncounted)
    hinge_battery(st, P["walked"])
    poly_battery(P["cells"], P["polys"])
    for cell, cb in zip(P["walked"], P["cells"]):
        ref = [((-A, -B), C_) for (A, B, C_)
               in cons_for(st["walls"], cell["combo"],
                           box_cons(st["M"]))]
        assert cb["cons"] == ref, "W3: walked cons != cons_for"
    # ---- PI gate (c/d): the λ135-machinery re-derivation (battery
    #      context: the sentinel fires HERE, outside the counted
    #      pipeline — expected and recorded)
    t0 = time.time()
    struct135, gens135, fstr135, n_combos = derive_structure(st)
    t_135 = time.time() - t0
    n_batt_calls = ENUM_GUARD["cells_of_calls"] - g0
    div = struct_divergences(P["struct"], struct135)
    pi_clean = (len(div) == 0)
    skip_total = C["phases"]["derive_skip_ops_total"]
    derive_prime = r135["derive_ops_total"]
    build_ops = fr["build_ops_total"]
    assert r135["lambda115_build_ops_total"] == build_ops, \
        "R-anchor: λ135's frozen λ115 build column != λ115's own"
    rec.update({
        "n_walls": n_walls, "n_flats": len(st["entries"]),
        "n_cells": n_final, "walk_meta": P["wmeta"],
        "verify_points": P["n_vpts"],
        "derive_skip_phases": {p: C["phases"][p]["cnt"]
                               for p in ("d2_gens", "walk", "pieces",
                                         "verify", "assembly")},
        "derive_skip_phase_totals": {
            p: _tot(C["phases"][p]["cnt"])
            for p in ("d2_gens", "walk", "pieces", "verify", "assembly")},
        "assembly_ride_ops": _tot(C["phases"]["assembly_ride"]["cnt"]),
        "site_phases": {p: P["phases"][p]["site"]
                        for p in ("walk", "pieces", "verify")},
        "verify_fstr_build": C["phases"]["verify"]["fstr_build"],
        "verify_fstr_share": C["phases"]["verify"]["fstr_share"],
        "derive_skip_ops_total": skip_total,
        "derive_prime_ops_total": derive_prime,
        "derive_prime_phases_frozen": r135["derive_ops"],
        "lambda115_build_ops_total": build_ops,
        "enum_guard_pipeline_calls": 0,
        "battery_cells_of_calls": n_batt_calls,
        "pi_clean": pi_clean,
        "pi_divergences": div,
        "times_sec": {"plain": t_plain, "cf": t_cf,
                      "l135_rederive": t_135,
                      "total": time.time() - t_net0},
    })
    if not pi_clean:
        # F1: product-identity KILL — recorded per net, never patched.
        # The measured cost columns stand; the product does not.
        rec["status"] = "KILL_F1_PRODUCT_IDENTITY"
    # ---- Q(net) (λ115 machinery; R2/R3 anchors)
    cells115, M115 = rederive_cells(net)
    assert len(cells115) == rep["n_cells"], "R2: λ115 cell count"
    assert str(M115) == str(M), "R2: certified box"
    Q, qmeta = make_queries(cells115, M)
    assert qmeta == fr["q_counts"], "R2: q_counts anchor"
    assert len(Q) == fr["n_query"], "R2: n_query anchor"
    rec["q_counts"] = qmeta
    rec["n_query"] = len(Q)
    # ---- G1 pass 1 (plain): values + per-query S' ops
    zero = F(0)
    vals_S = []
    perq_S = []
    mism_S = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, sj, sc = eval_S(P["struct"], x1, x2, zero)
        perq_S.append(list(ops_snap()))
        vals_S.append((sv, sj, sc))
        if sv != f_net:
            mism_S += 1
    perq_D = []
    mism_D = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        dv = eval_D(net.layers, x1, x2, zero)
        perq_D.append(list(ops_snap()))
        if dv != f_net:
            mism_D += 1
    assert perq_D == fr["perq_ops"]["D"], "R3: frozen D column anchor"
    mean_D = mean_frac([t[0] + t[1] + t[2] for t in perq_D])
    if "mean_D_frozen_exact" in r135:
        assert mean_D == F(r135["mean_D_frozen_exact"]), \
            "R3b: exact mean_D != frozen λ135 column"
    # ---- PI gate (a/b): count anchored (above); per-query ops' and
    #      mean_S' equal the frozen λ135 columns EXACTLY.  On an F1
    #      (product-identity KILL) these equality gates are measured and
    #      recorded but NOT asserted — the divergence is recorded per
    #      net, never patched (prereg §2.1).
    mean_S_d = mean_frac([t[0] + t[1] + t[2] for t in perq_S])
    if pi_clean:
        assert perq_S == r135["perq_ops_S"], \
            "PI (b): per-query ops' != frozen λ135 column"
        assert mean_S_d == F(r135["mean_S_derived"]), \
            "PI (b2): derived mean_S' != frozen"
        assert mism_S == 0, "G1: derived eval != net eval"
    rec["g1"] = {"mism_S": mism_S, "mism_D": mism_D, "n_query": len(Q)}
    assert mism_D == 0, "G1: direct eval != net eval"
    # ---- G1.2: CF dual counters per query (λ135 semantics)
    cf_struct = {"bs": C["struct"]["bs"], "slabs": C["struct"]["slabs"],
                 "trap": C["struct"]["trap"], "cells": C["struct"]["cells"]}
    cf_zero = CF(0)
    dual_bad = 0
    for qi, (x1, x2) in enumerate(Q):
        cx1 = CF(x1)
        cx2 = CF(x2)
        cnt_reset()
        ops_reset()
        val = eval_S(cf_struct, cx1, cx2, cf_zero)
        arith = (CNT["mul"], CNT["add"], CNT["cmp"])
        if ops_snap() != arith:
            dual_bad += 1
        assert uncf(val) == vals_S[qi], "G1.2: CF eval value drift"
    assert dual_bad == 0, "G1.2: dual-counter disagreement"
    rec["g1"]["dual_bad"] = dual_bad
    # ---- G1.3 red/green: the G1 comparison detects corruption
    red_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": ((c["term"][0][0], c["term"][0][1]),
                           c["term"][1] + 1)} for c in P["cells"]]
    struct_red = dict(P["struct"])
    struct_red["cells"] = red_cells
    mism_red = 0
    for (x1, x2) in Q:
        f_net = reps.net_eval(net, (x1, x2))
        ops_reset()
        sv, sj, sc = eval_S(struct_red, x1, x2, zero)
        if sv != f_net:
            mism_red += 1
    assert mism_red == len(Q), "G1.3 red: corruption NOT detected"
    rec["g1"]["red_fired"] = mism_red
    rec["g1"]["green"] = 0
    # ---- A-RIDE plain run: product equality (non-gating)
    t0 = time.time()
    struct_ride = build_structure_ride(P["cells"], P["polys"], M)
    t_ride = time.time() - t0
    divr = struct_divergences(struct_ride, P["struct"])
    rec["ride_clean"] = (len(divr) == 0)
    rec["ride_divergences"] = divr
    rec["times_sec"]["ride"] = t_ride
    # ---- Q*'' (exact) + the per-net bar booleans
    denom = mean_D - mean_S_d
    if denom < F(1):
        denom = F(1)
    qstar2 = F(skip_total) / denom
    win1 = skip_total <= 10 * build_ops
    lose_cost = 2 * skip_total >= derive_prime
    lose = lose_cost or (not pi_clean)
    rec.update({
        "mean_S_derived_exact": str(mean_S_d),
        "mean_D_exact": str(mean_D),
        "Qstar2_exact": str(qstar2),
        "Qstar_derived_frozen": r135["Qstar_derived"],
        "bars_net": {"win_clause1": win1, "lose_cost": lose_cost,
                     "lose": lose},
    })
    rec.setdefault("status", "OK")
    return rec


def self_test():
    # ---- stream-machinery round-trip on a synthetic stream
    s = "SC1:t0|4|1,0,0;0,1,0;1,1,0|1,2,3|-1;2;-2|0,1,2=1/2"
    st = parse_stream(s)
    assert st["nid"] == "t0" and st["M"] == F(4)
    assert st["walls"] == [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
                           (F(1), F(1), F(0))]
    # ---- end-to-end toy: full derive_skip (plain + CF) vs the frozen
    #      enumerated path (derive_structure)
    P = derive_skip(st, wrap=False)
    C = derive_skip(st, wrap=True)
    E, gens_e, fstr_e, n_c = derive_structure(st)
    assert n_c == 6, "toy: expected 6 cells"
    assert len(P["cells"]) == 6
    assert not struct_divergences(P["struct"], E), \
        "self_test: plain skip != enumerated derive"
    assert not struct_divergences(uncf_struct(C["struct"]), E), \
        "self_test: CF skip != enumerated derive"
    assert not struct_divergences(
        uncf_struct(build_structure_ride(C["cells"], C["polys"],
                                         CF(st["M"]))), E), \
        "self_test: RIDE != enumerated derive"
    # ---- walk toys: the incremental route reproduces the enumerated
    #      cell set exactly (incl. degenerate walls)
    for walls_t, Mt, exp in (
        ([(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1), F(1), F(0))],
         F(4), 6),
        ([(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1), F(1), F(0)),
          (F(1), F(0), F(0))], F(4), 6),          # coincident duplicate
        ([(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1), F(1), F(0)),
          (F(0), F(1), F(10))], F(4), 6),         # off-box wall
    ):
        box_t = box_cons(Mt)
        enum = sorted(cells_of(walls_t, box_t))
        assert len(enum) == exp
        cells_w, meta_w = walk_cells(
            {"walls": walls_t, "M": Mt, "aff": [F(0), F(1), F(-1)],
             "hinges": [F(1)] * len(walls_t), "entries": []}, box_t)
        assert [c["combo"] for c in cells_w] == enum, \
            "self_test: walk != enumeration on toy"
        for cw in cells_w:
            ref = [((-A, -B), C_)
                   for (A, B, C_) in cons_for(walls_t, cw["combo"], box_t)]
            assert cw["cons"] == ref, "self_test: walked cons != cons_for"
            vs = cell_vertices({"cons": cw["cons"]})
            assert set(vs) == set(cw["poly"]), \
                "self_test: walked poly != cell_vertices"
    print("[λ157] self_test OK", flush=True)


def main():
    self_test()
    nets = [2, 11] if SMOKE else PRIMARY
    records = []
    for k in nets:
        print(f"[λ157] processing rand{k:02d} ...", flush=True)
        t0 = time.time()
        rec = process_net(k)
        rec["time_total_sec"] = time.time() - t0
        records.append(rec)
        print("    cells=%d walls=%d derive_skip=%d derive'=%d "
              "build115=%d win1=%s lose=%s pi=%s"
              % (rec["n_cells"], rec["n_walls"],
                 rec["derive_skip_ops_total"],
                 rec["derive_prime_ops_total"],
                 rec["lambda115_build_ops_total"],
                 rec["bars_net"]["win_clause1"], rec["bars_net"]["lose"],
                 rec["pi_clean"]), flush=True)
    agg = {
        "n_nets": len(records),
        "pi_clean_count": sum(1 for r in records if r["pi_clean"]),
        "win_clause1_count": sum(1 for r in records
                                 if r["bars_net"]["win_clause1"]),
        "lose_count": sum(1 for r in records if r["bars_net"]["lose"]),
        "lose_cost_count": sum(1 for r in records
                               if r["bars_net"]["lose_cost"]),
        "f1_kill_count": sum(1 for r in records
                             if r.get("status", "").startswith("KILL_F1")),
        "g1_clean_count": sum(1 for r in records
                              if r.get("g1", {}).get("mism_S") == 0
                              and r.get("g1", {}).get("mism_D") == 0),
    }
    fn = os.path.join(HERE, "results-l157-smoke.json" if SMOKE
                      else "results-l157.json")
    with open(fn, "w") as fh:
        json.dump({"probe": "lambda157-derive-skip", "unit": 173,
                   "date": "2026-11-22", "smoke": SMOKE,
                   "prereg_commit": "e5a264b",
                   "aggregate": agg, "records": records},
                  fh, indent=1, sort_keys=True)
    print("[λ157] aggregate:", json.dumps(agg, sort_keys=True))
    print("[λ157] written:", fn)


if __name__ == "__main__":
    main()
