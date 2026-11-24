#!/usr/bin/env python3
"""M008 instrument: the d = 3 wall-law scanner (run 1).

First machine corroboration of the M008 general-d wall law
(Theorem 1^d, Theorem L^d) at d = 3, on B = [-2,2]^3, under the
exact bit-masked terminal model (M007 v3 semantics):

  masks        ("P", s) parent lists; ("T", s, t) path lists
               (oriented masked forms; dead feeders contribute
               nothing; zero-gradient forms are vacuous or
               infeasible per orientation).
  FD           parent dim 3 AND path dim 3.
  terminals    T_{s,t} = sum_{j: t_j=1} out_j * z_j^s + b_out,
               grouped by EXACT equality.
  K key        (dims1, paths dims, fd, terminal partition),
               exp-022 struct_key format verbatim.
  certificates ("zero", mask, fid)     zero-gradient listed
                                       forms (v3 convention);
               ("pair", mask, fa, fb)   proportional listed forms
                                       with opposed orientations
                                       (v3 list-level convention;
                                       region-grounded size-2
                                       certificates are propor-
                                       tional pairs by M008 §3,
                                       so this coverage is
                                       complete);
               ("conc", mask, ids)     region-grounded: tight at
                                       the deduped vertex
                                       centroid (a relint
                                       point) of a nonempty mask
                                       region with dim <= d-1;
                                       recorded iff the subset
                                       positively spans its
                                       span, rank >= 2, size
                                       3..min(2*rank_N, 6), and
                                       is minimal among such
                                       subsets;
               ("term", frozenset)      FD merge groups (>= 2
                                       members).

Conc certificates are region-grounded, NOT list-level
concurrency: three planes in R^3 share a point generically, so
the d=2 list-level conc test is vacuous at d=3.  Registered
methodological change, documented in M008 §7 (2026-11-18).

PHASE 0 (probe; every item must pass before the registered
run; any FAIL blocks PHASE 1):
  P-A  pos_span unit tests (incl. null-dim >= 2 cases via
       exact Fourier-Motzkin);
  P-B  dim_pts known systems at d=2 and d=3;
  P-C  my dim == d3mach.dim3d (exp-019, audit-closed) on
       every mask of every registered d=3 line net at probe
       parameters;
  P-D  d=2 validation gate: pooled-mode structure reproduces
       exp-022 struct_key EXACTLY on all 8 registered v3
       lines (grid + wall points), including the machinery's
       pooled-feasibility paths quirk (paths may carry dim
       None at pooled-feasible but directly-empty joints).

PHASE 1 (registered run; predictions pre-registered in M008
§7 BEFORE this run — walls, bracket counts, types, conc
attributes, P1, completeness, no shadows, no P2 exceptions):

  D3-1  [3,2,1,1] bloom/dupe    walls {0}, brackets 2,
        types >= {pair, zero, term}
  D3-2  [3,3,1,1] extruded L-P  walls {-4,-2,0,2,4}, brackets
        10; every wall hosts a rank-2 size-3 pair-free conc
  D3-3  [3,3,1,1] simplex-4     walls {-6,-4,-2,2,4,6},
        brackets 12; every wall hosts a rank-3 size-4
        pair-free conc
  D3-4  [3,3,2,1] cross bloom   walls {0}, brackets 2; the
        wall hosts a rank-2 size-4 conc containing
        proportional pairs (the cross; null dim 2)

Exact Fractions; CPU-only; no randomness; timings printed
(honest cost accounting).  Output preserved verbatim in
m008_d3_scanner-run1.txt.
"""

import importlib.util
import os
import sys
import time
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
E22 = os.path.join(ROOT, "experiments", "exp-022-general-unit-walls")
E19 = os.path.join(ROOT, "experiments", "exp-019-d3-extension")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


V3 = _load("m007v3", os.path.join(HERE, "m007_certificate_scanner_v3.py"))
P, L, rp = V3.P, V3.L, V3.rp
D3M = _load("d3mach", os.path.join(E19, "d3mach.py"))

COUNTER = {"dim": 0, "pos_span": 0}


# ------------------------------------------------ linear algebra --

def solve_d(A, b):
    """Exact square solve; None if singular."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        pr = None
        for r in range(c, n):
            if M[r][c] != 0:
                pr = r
                break
        if pr is None:
            return None
        M[c], M[pr] = M[pr], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
    return tuple(M[i][n] for i in range(n))


def rank_d(vs):
    if not vs:
        return 0
    M = [list(v) for v in vs]
    cols = len(M[0])
    r = 0
    for c in range(cols):
        if r >= len(M):
            break
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [M[rr][k] - f * M[r][k] for k in range(cols)]
        r += 1
    return r


def nullspace_d(rows):
    """Basis of {lam : sum_i lam[i]*rows[i] == 0 coord-wise}."""
    k = len(rows)
    if k == 0:
        return []
    dd = len(rows[0])
    M = [[rows[i][j] for i in range(k)] for j in range(dd)]
    pivots = []
    r = 0
    for c in range(k):
        if r >= dd:
            break
        pr = None
        for rr in range(r, dd):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for rr in range(dd):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [M[rr][x] - f * M[r][x] for x in range(k)]
        pivots.append(c)
        r += 1
    free = [c for c in range(k) if c not in pivots]
    out = []
    for fc in free:
        v = [F(0)] * k
        v[fc] = F(1)
        for i, pc in enumerate(pivots):
            v[pc] = -M[i][fc]
        out.append(tuple(v))
    return out


def fm_feasible(rows, nvars):
    """rows: (coeffs, rhs) = coeffs.x <= rhs.  Exact Fourier-Motzkin."""
    cur = {(tuple(a), F(b)) for (a, b) in rows}
    for v in range(nvars):
        pos = [r for r in cur if r[0][v] > 0]
        neg = [r for r in cur if r[0][v] < 0]
        zer = [r for r in cur if r[0][v] == 0]
        new = set(zer)
        for (ap, bp) in pos:
            alpha = ap[v]
            for (an, bn) in neg:
                beta = an[v]
                coeffs = tuple(alpha * an[k] - beta * ap[k]
                               for k in range(nvars))
                new.add((coeffs, alpha * bn - beta * bp))
        cur = new
    return all(rhs >= 0 for (_, rhs) in cur)


def pos_span(S):
    """True iff S positively spans span(S) (0 in relint conv S)."""
    COUNTER["pos_span"] += 1
    if not S:
        return False
    nsp = nullspace_d(S)
    if not nsp:
        return False
    if len(nsp) == 1:
        v = nsp[0]
        return all(x > 0 for x in v) or all(x < 0 for x in v)
    # general: lam = 1 + mu, mu >= 0, sum lam_i w_i = 0
    k = len(S)
    dd = len(S[0])
    tot = [sum(w[i] for w in S) for i in range(dd)]
    rows = []
    for i in range(dd):
        row = tuple(S[j][i] for j in range(k))
        rows.append((row, -tot[i]))
        rows.append((tuple(-x for x in row), tot[i]))
    for j in range(k):
        row = [F(0)] * k
        row[j] = F(-1)
        rows.append((tuple(row), F(0)))
    return fm_feasible(rows, k)


def dim_pts(cons, d):
    """(dim, pts) of {a.x <= b}, bounded nonempty; None if empty.
    Vertex enumeration over d-tuples + implicit-equality rank
    (dim2d/dim3d architecture, general d)."""
    COUNTER["dim"] += 1
    cons = list(dict.fromkeys(cons))
    pts = []
    for combo in combinations(range(len(cons)), d):
        A = [list(cons[i][0]) for i in combo]
        rhs = [cons[i][1] for i in combo]
        p = solve_d(A, rhs)
        if p is None:
            continue
        ok = True
        for (a, b) in cons:
            s = F(0)
            for i in range(d):
                s += a[i] * p[i]
            if s > b:
                ok = False
                break
        if ok:
            pts.append(p)
    if not pts:
        return None, []
    pts = list(dict.fromkeys(pts))
    tn = []
    for (a, b) in cons:
        if all(x == 0 for x in a):
            continue
        lo = min(sum(a[i] * p[i] for i in range(d)) for p in pts)
        if lo == b:
            tn.append(a)
    return d - rank_d(tn), pts


# ------------------------------------------------- net machinery --

def box_entries(d):
    out = []
    for k in range(d):
        e = [F(0)] * (d + 1)
        e[k] = F(1)
        e[d] = F(2)
        out.append(("bx%dp" % (k + 1), tuple(e), F(1)))
        e2 = [F(0)] * (d + 1)
        e2[k] = F(1)
        e2[d] = F(-2)
        out.append(("bx%dn" % (k + 1), tuple(e2), F(-1)))
    return out


def u_forms(net):
    d = net.sizes[0]
    W0, b0 = net.layers[0]
    return [tuple(F(W0[i][k]) for k in range(d)) + (F(b0[i]),)
            for i in range(net.sizes[1])]


def masked_z(net, s):
    d = net.sizes[0]
    n1, n2 = net.sizes[1], net.sizes[2]
    W0, b0 = net.layers[0]
    W2, b2 = net.layers[1]
    out = []
    for j in range(n2):
        r = [F(0)] * d
        bb = F(b2[j])
        for i in range(n1):
            if s[i]:
                w = F(W2[j][i])
                if w:
                    for k in range(d):
                        r[k] += w * F(W0[i][k])
                    bb += w * F(b0[i])
        out.append(tuple(r) + (bb,))
    return out


def mask_lists(net):
    d = net.sizes[0]
    n1, n2 = net.sizes[1], net.sizes[2]
    u = u_forms(net)
    BOX = box_entries(d)
    lists = {}
    for s in product((0, 1), repeat=n1):
        u_entries = [("u%d" % i, u[i], F(1) if s[i] else F(-1))
                    for i in range(n1)]
        mz = masked_z(net, s)
        lists[("P", s)] = u_entries + BOX
        for t in product((0, 1), repeat=n2):
            tg = [2 * b - 1 for b in t]
            lists[("T", s, t)] = (u_entries
                                 + [("z%d" % j, mz[j], tg[j])
                                    for j in range(n2)] + BOX)
    return lists


def to_cons(entries):
    """(fid, form, sigma) with sigma*form >= 0  ->  (a, b): a.x <= b."""
    d = len(entries[0][1]) - 1
    return [(tuple(-sg * f[k] for k in range(d)), sg * f[d])
            for (fid, f, sg) in entries]


def is_zero_grad(f):
    return all(f[k] == 0 for k in range(len(f) - 1))


def ratio(g, h):
    """lam with h = lam*g (full affine tuple), else None."""
    for i in range(len(g)):
        if g[i] != 0:
            lam = h[i] / g[i]
            if all(lam * g[k] == h[k] for k in range(len(g))):
                return lam
            return None
    return None


def analyze(net, pooled=False, want_certs=True):
    """(certs, key, attrs, deg_missing, st) for a depth-2 net."""
    d = net.sizes[0]
    n1, n2 = net.sizes[1], net.sizes[2]
    lists = mask_lists(net)
    dims = {}
    pts_by = {}
    for mask, entries in lists.items():
        dim, pts = dim_pts(to_cons(entries), d)
        dims[mask] = dim
        pts_by[mask] = pts
    dims1 = {s: dims[("P", s)] for s in product((0, 1), repeat=n1)}
    mz_by_s = {s: masked_z(net, s) for s in product((0, 1), repeat=n1)}
    k2_of = {s: tuple(mz_by_s[s]) for s in mz_by_s}
    paths = {}
    if not pooled:
        for s in product((0, 1), repeat=n1):
            if dims1[s] is None:
                continue
            for t in product((0, 1), repeat=n2):
                if dims[("T", s, t)] is not None:
                    paths[(s, t)] = dims[("T", s, t)]
    else:
        feas = {}
        for s in product((0, 1), repeat=n1):
            if dims1[s] is None:
                continue
            for t in product((0, 1), repeat=n2):
                if dims[("T", s, t)] is not None:
                    feas[(k2_of[s], t)] = True
        for s in product((0, 1), repeat=n1):
            if dims1[s] is None:
                continue
            for t in product((0, 1), repeat=n2):
                if feas.get((k2_of[s], t)):
                    paths[(s, t)] = dims[("T", s, t)]
    fd = {(s, t) for (s, t) in paths
          if dims1[s] == d and paths[(s, t)] == d}
    W_out, b_out = net.layers[2]
    out_row, out_bias = W_out[0], b_out[0]
    terms = {}
    for (s, t) in fd:
        mz = mz_by_s[s]
        f = [F(0)] * (d + 1)
        f[d] = F(out_bias)
        for j in range(n2):
            if t[j]:
                w = F(out_row[j])
                if w:
                    for k in range(d):
                        f[k] += w * mz[j][k]
                    f[d] += w * mz[j][d]
        terms[(s, t)] = ((tuple(f[:d]),), (f[d],))
    st = {"dims1": dims1, "paths": paths, "fd": fd, "terms": terms}
    key = key_g(st)
    if not want_certs:
        return None, key, None, None, st

    certs = set()
    attrs = {}
    deg_missing = []
    for mask, entries in lists.items():
        for (fid, f, sg) in entries:
            if is_zero_grad(f):
                certs.add(("zero", mask, fid))
        nz = [e for e in entries if not is_zero_grad(e[1])]
        for a in range(len(nz)):
            for b in range(a + 1, len(nz)):
                (fida, fa, sa) = nz[a]
                (fidb, fb, sb) = nz[b]
                lam = ratio(fa, fb)
                if lam is not None and sa * sb * lam < 0:
                    certs.add(("pair", mask, min(fida, fidb),
                               max(fida, fidb)))

    for mask, entries in lists.items():
        dim = dims[mask]
        if dim is None or dim > d - 1:
            continue
        pts = pts_by[mask]
        xstar = tuple(sum(p[k] for p in pts) / len(pts)
                      for k in range(d))
        tight = []
        for (fid, f, sg) in entries:
            if is_zero_grad(f):
                continue
            if sg * (sum(f[k] * xstar[k] for k in range(d))
                     + f[d]) == 0:
                tight.append((fid, f, sg))
        Wt = [tuple(sg * f[k] for k in range(d))
              for (fid, f, sg) in tight]
        rN = d - dim
        maxsz = min(2 * rN, 6, len(tight))
        spanning = {}
        for size in range(3, maxsz + 1):
            for combo in combinations(range(len(tight)), size):
                S = [Wt[i] for i in combo]
                r = rank_d(S)
                if r < 2:
                    continue
                if pos_span(S):
                    spanning[combo] = r
        for combo, r in spanning.items():
            if any(set(sub) < set(combo) for sub in spanning):
                continue
            ids = tuple(sorted(tight[i][0] for i in combo))
            certs.add(("conc", mask, ids))
            forms = [tight[i][1] for i in combo]
            pairfree = all(ratio(forms[x], forms[y]) is None
                           for x in range(len(forms))
                           for y in range(x + 1, len(forms)))
            attrs[("conc", mask, ids)] = (r, len(combo), pairfree,
                                          len(combo) - r)
        if not any(c[0] in ("pair", "conc") and c[1] == mask
                   for c in certs):
            deg_missing.append(mask)

    groups = {}
    for p in fd:
        groups.setdefault(terms[p], set()).add(p)
    for g in groups.values():
        if len(g) >= 2:
            certs.add(("term", frozenset(g)))
    return certs, key, attrs, deg_missing, st


def key_g(st):
    fd = sorted(st["fd"])
    idx = {p: i for i, p in enumerate(fd)}
    groups = {}
    for p in fd:
        groups.setdefault(st["terms"][p], set()).add(idx[p])
    part = tuple(sorted(tuple(sorted(g)) for g in groups.values()))
    return (
        tuple(sorted((str(s), str(st["dims1"][s]))
                     for s in st["dims1"])),
        tuple(sorted((str(s), str(t), str(st["paths"][(s, t)]))
                     for (s, t) in st["paths"])),
        tuple(str(p) for p in fd),
        part,
    )


# ------------------------------------------------------ builders --

def d3_bloom(v):
    return rp.Net([3, 2, 1, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)]], [F(0), F(0)]),
        ([[F(1), F(-v), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def d3_extr_lp(c):
    return rp.Net([3, 3, 1, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)],
          [F(1), F(1), F(0)]], [F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def d3_simplex4(c):
    return rp.Net([3, 3, 1, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)],
          [F(1), F(1), F(1)]], [F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def d3_cross(v):
    return rp.Net([3, 3, 2, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)],
          [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(0), F(-v)], [F(0), F(1), F(-v)]],
         [F(0), F(0)]),
        ([[F(1), F(1)]], [F(0)]),
    ])


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# ---------------------------------------------------------- probe --

def probe_pos_span():
    e1, e2, e3 = (F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))
    cases = [
        ("{e1,e2}", [e1, e2], False),
        ("{e1,e2,-e1-e2}", [e1, e2, (-e1[0] - e2[0], -e1[1] - e2[1], F(0))], True),
        ("{e1,e2,-e1}", [e1, e2, (-e1[0], -e1[1], F(0))], False),
        ("{+-e1,+-e2} cross4", [e1, (-e1[0], -e1[1], F(0)),
                                e2, (-e2[0], -e2[1], F(0))], True),
        ("simplex4", [e1, e2, e3, (F(-1), F(-1), F(-1))], True),
        ("5-set w/ pair (FM)", [e1, e2, e3, (-e1[0], -e1[1], F(0)),
                                (F(0), F(-1), F(-1))], True),
        ("{e1,e2,-e1,e3}", [e1, e2, (-e1[0], -e1[1], F(0)), e3], False),
        ("{e1,-e1} pair", [e1, (-e1[0], -e1[1], F(0))], True),
        ("{e1,2e1}", [e1, (2 * e1[0], 2 * e1[1], F(0))], False),
        ("6th: {e1,e2,e3,-e1,-e2} (FM)", [e1, e2, e3,
                                         (-e1[0], -e1[1], F(0)),
                                         (-e2[0], -e2[1], F(0))], False),
    ]
    fails = []
    for name, S, want in cases:
        got = pos_span(S)
        ok = got == want
        print(f"   P-A {name}: {'PASS' if ok else 'FAIL'} "
              f"(got {got}, want {want})")
        if not ok:
            fails.append(f"P-A {name}")
    return fails


def probe_dim():
    fails = []
    cases = []
    box2 = [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(2)),
            ((F(0), F(1)), F(2)), ((F(0), F(-1)), F(2))]
    cases += [
        ("d2 box", box2, 2, 2),
        ("d2 slit x1<=0", box2 + [((F(1), F(0)), F(0))], 2, 2),
        ("d2 x1=0", box2 + [((F(1), F(0)), F(0)),
                            ((F(-1), F(0)), F(0))], 2, 1),
        ("d2 point", box2 + [((F(1), F(0)), F(0)),
                             ((F(-1), F(0)), F(0)),
                             ((F(0), F(1)), F(0)),
                             ((F(0), F(-1)), F(0))], 2, 0),
        ("d2 empty", [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(-3))],
         2, None),
        ("d2 vacuous const", box2 + [((F(0), F(0)), F(5))], 2, 2),
        ("d2 infeasible const", box2 + [((F(0), F(0)), F(-5))],
         2, None),
    ]
    box3 = [((F(1), F(0), F(0)), F(2)), ((F(-1), F(0), F(0)), F(2)),
            ((F(0), F(1), F(0)), F(2)), ((F(0), F(-1), F(0)), F(2)),
            ((F(0), F(0), F(1)), F(2)), ((F(0), F(0), F(-1)), F(2))]
    z3 = (F(0), F(0), F(0))
    cases += [
        ("d3 box", box3, 3, 3),
        ("d3 x1=0", box3 + [((F(1), F(0), F(0)), F(0)),
                            ((F(-1), F(0), F(0)), F(0))], 3, 2),
        ("d3 x1=x2=0", box3 + [((F(1), F(0), F(0)), F(0)),
                               ((F(-1), F(0), F(0)), F(0)),
                               ((F(0), F(1), F(0)), F(0)),
                               ((F(0), F(-1), F(0)), F(0))], 3, 1),
        ("d3 point", box3 + [((F(1), F(0), F(0)), F(0)),
                             ((F(-1), F(0), F(0)), F(0)),
                             ((F(0), F(1), F(0)), F(0)),
                             ((F(0), F(-1), F(0)), F(0)),
                             ((F(0), F(0), F(1)), F(0)),
                             ((F(0), F(0), F(-1)), F(0))], 3, 0),
        ("d3 empty", box3 + [((F(1), F(0), F(0)), F(-3))], 3, None),
    ]
    for name, cons, d, want in cases:
        got, pts = dim_pts(cons, d)
        ok = got == want
        print(f"   P-B {name}: {'PASS' if ok else 'FAIL'} "
              f"(got {got}, want {want}, {len(pts)} pts)")
        if not ok:
            fails.append(f"P-B {name}")
    return fails


def probe_dim3d():
    fails = []
    builders = [("d3_bloom", d3_bloom, [F(-3), F(-1, 2), F(0), F(1, 2), F(3)]),
                ("d3_extr_lp", d3_extr_lp, [F(-5), F(-1), F(0), F(1), F(5)]),
                ("d3_simplex4", d3_simplex4, [F(-5), F(-1), F(0), F(1), F(5)]),
                ("d3_cross", d3_cross, [F(-3), F(-1, 2), F(0), F(1, 2), F(3)])]
    nbad = 0
    nmask = 0
    for name, b, params in builders:
        for p in params:
            net = b(p)
            lists = mask_lists(net)
            for mask, entries in lists.items():
                cons = to_cons(entries)
                mine, _ = dim_pts(cons, 3)
                theirs = D3M.dim3d(cons)
                nmask += 1
                if mine != theirs:
                    nbad += 1
                    if nbad <= 5:
                        print(f"   P-C MISMATCH {name}({p}) {mask}: "
                              f"mine={mine} d3mach={theirs}")
    ok = nbad == 0
    print(f"   P-C dim vs d3mach.dim3d over 4 lines x probe params: "
          f"{nmask} masks, {nbad} mismatches -> "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(f"P-C ({nbad}/{nmask} mismatches)")
    return fails


GATE_LINES = [
    ("L-P", lambda c: V3.net_conc(c),
     fine(F(-6), F(6), 48), [F(-4), F(-2), F(0), F(2), F(4)]),
    ("L-B", lambda d: V3.net_gen_units((1, 1), (1, -1), d, 0, F(3, 2)),
     fine(F(-7), F(7), 56), [F(-4), F(4), F(6)]),
    ("L-C", lambda v: V3.net_gen_units((1, 1), (1, -1), -1, 0, v),
     fine(F(-2), F(2), 32), [F(0)]),
    ("L-D", lambda v: V3.net_nodupe(v, v, -3),
     fine(F(-2), F(2), 32), [F(0)]),
    ("L-E", lambda x: V3.net_nodupe(x, 1 - x, -3),
     fine(F(-2), F(3), 40), [F(0), F(1), F(2)]),
    ("L-F", lambda v: V3.net_nodupe(1, v, 0),
     fine(F(-2), F(2), 32), [F(-1), F(0), F(1)]),
    ("L-G", lambda v: V3.net_nodupe(-1, v, 0),
     fine(F(-3), F(2), 40), [F(-2), F(0)]),
    ("L-I", lambda v: V3.net_nodupe(F(1, 2), v, 0),
     fine(F(-2), F(2), 32), [F(-1), F(-1, 2), F(0), F(1, 2)]),
]


def probe_d2_gate():
    fails = []
    total = 0
    bad = 0
    for (name, builder, grid, walls) in GATE_LINES:
        pts = list(grid)
        eps = F(1, 4)
        for w in walls:
            for q in (w - eps, w, w + eps):
                if q not in pts:
                    pts.append(q)
        nline = 0
        for p in pts:
            net = builder(p)
            mine = analyze(net, pooled=True, want_certs=False)[1]
            theirs = P.struct_key(L.structure(net))
            total += 1
            if mine != theirs:
                bad += 1
                nline += 1
                if nline <= 2:
                    print(f"   P-D MISMATCH {name} at {p}")
                    print(f"      mine:   {mine}")
                    print(f"      theirs: {theirs}")
        print(f"   P-D {name}: {len(pts)} nets, {nline} mismatches")
    ok = bad == 0
    print(f"   P-D total: {total} nets, {bad} mismatches -> "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(f"P-D ({bad}/{total} mismatches)")
    return fails


# ---------------------------------------------------- scan lines --

def scan_line(name, builder, grid, walls_pred, types_pred,
              attr_pred, brackets_pred, cache):
    def at(p):
        k = (name, p)
        if k not in cache:
            cache[k] = analyze(builder(p))
        return cache[k]

    fails, corrections = [], []
    keys = [at(p)[1] for p in grid]
    brackets = []
    for i in range(1, len(grid)):
        lo, hi = grid[i - 1], grid[i]
        if keys[i - 1] == keys[i]:
            continue
        klo = keys[i - 1]
        for _ in range(20):
            mid = (lo + hi) / 2
            if at(mid)[1] == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    unmatched = [b for b in brackets
                 if not any(b[0] <= w <= b[1] for w in walls_pred)]
    missing = [w for w in walls_pred
               if not any(b[0] <= w <= b[1] for b in brackets)]
    n_ok = (len(brackets) == brackets_pred and not unmatched
            and not missing)
    print(f"\n== {name}: brackets={len(brackets)} "
          f"(expected {brackets_pred}), unmatched={unmatched}, "
          f"missing={missing} -> {'PASS' if n_ok else 'FAIL'}")
    if not n_ok:
        fails.append(f"{name}: bracket mismatch")

    eps = F(1, 4)
    for w in sorted(walls_pred):
        cw, cm, cp = at(w), at(w - eps), at(w + eps)
        nonpers = cw[0] - (cm[0] & cp[0])
        types = {c[0] for c in nonpers}
        want = types_pred[w]
        p1_ok = bool(nonpers)
        type_ok = want <= types
        msg = f"   wall {w}: non-persisting {len(nonpers)}, " \
              f"types={sorted(types)}; expected {sorted(want)}"
        if attr_pred is not None:
            hit = False
            for c in nonpers:
                if c[0] != "conc":
                    continue
                a = cw[2].get(c)
                if a is None:
                    continue
                r, sz, pf, nd = a
                if (r == attr_pred.get("rank", r)
                        and sz == attr_pred.get("size", sz)
                        and pf == attr_pred.get("pairfree", pf)):
                    hit = True
                    msg += f"; conc attr hit (rank={r},size={sz}," \
                           f"pairfree={pf},nulldim={nd})"
                    break
            type_ok = type_ok and hit
            msg += f"; attr {attr_pred} {'HIT' if hit else 'MISS'}"
        verdict = "PASS" if (p1_ok and type_ok) else (
            "CORRECTION" if p1_ok else "FAIL")
        print(f"{msg} -> {verdict}")
        if not p1_ok:
            fails.append(f"{name} wall {w}: P1 FAILED "
                         f"(no non-persisting certificate)")
        elif not type_ok:
            corrections.append(f"{name} wall {w}: hand types "
                               f"{sorted(want)} vs machine "
                               f"{sorted(types)}")
        for c in sorted(nonpers, key=str)[:3]:
            print(f"      e.g. {c}")

    h = grid[1] - grid[0]
    exceptions = []
    for i in range(1, len(grid) - 1):
        p = grid[i]
        if any(abs(p - w) < 2 * h for w in walls_pred):
            continue
        c0, cm_, cp_ = at(p)[0], at(p - h)[0], at(p + h)[0]
        if not (c0 <= cm_ & cp_):
            exceptions.append(p)
    print(f"   P2: {len(exceptions)} exception(s) "
          f"(predicted 0): {[str(e) for e in exceptions]}")
    if exceptions:
        fails.append(f"{name}: P2 exceptions {exceptions}")

    degmiss = []
    for k, v in cache.items():
        if k[0] == name and v[3]:
            degmiss.append((k[1], v[3]))
    print(f"   completeness: {len(degmiss)} degenerate mask(s) "
          f"without certificate (predicted 0)")
    if degmiss:
        fails.append(f"{name}: deg_missing {degmiss[:3]}")
    return fails, corrections


D3_LINES = [
    ("D3-1 bloom/dupe [3,2,1,1]", d3_bloom, fine(F(-2), F(2), 32),
     {F(0)}, {F(0): {"pair", "zero", "term"}}, None, 2),
    ("D3-2 extruded L-P [3,3,1,1]", d3_extr_lp, fine(F(-6), F(6), 48),
     {F(-4), F(-2), F(0), F(2), F(4)},
     {w: {"conc", "term"} for w in (F(-4), F(-2), F(0), F(2), F(4))},
     {"rank": 2, "size": 3, "pairfree": True}, 10),
    ("D3-3 simplex-4 [3,3,1,1]", d3_simplex4, fine(F(-8), F(8), 64),
     {F(-6), F(-4), F(-2), F(2), F(4), F(6)},
     {w: {"conc", "term"} for w in (F(-6), F(-4), F(-2), F(2), F(4), F(6))},
     {"rank": 3, "size": 4, "pairfree": True}, 12),
    ("D3-4 cross bloom [3,3,2,1]", d3_cross, fine(F(-2), F(2), 32),
     {F(0)}, {F(0): {"pair", "zero", "conc", "term"}},
     {"rank": 2, "size": 4, "pairfree": False}, 2),
]


def main():
    t0 = time.time()
    print("M008 d=3 wall-law scanner, run 1 (registered; "
          "predictions in M008 §7, 2026-11-18)")
    print("PHASE 0: probe")
    fails = []
    fails += probe_pos_span()
    fails += probe_dim()
    t1 = time.time()
    print(f"   [P-A+P-B done {t1 - t0:.1f}s]")
    fails += probe_dim3d()
    t2 = time.time()
    print(f"   [P-C done {t2 - t1:.1f}s]")
    fails += probe_d2_gate()
    t3 = time.time()
    print(f"   [P-D done {t3 - t2:.1f}s]")
    if fails:
        print(f"\nPROBE FAIL ({len(fails)}): registered run BLOCKED")
        for f in fails:
            print(f"   {f}")
        print(f"\nRESULT: PROBE FAIL")
        return 1
    print("PHASE 0: ALL PASS")
    print("\nPHASE 1: registered lines")
    cache = {}
    corrections = []
    for (name, builder, grid, walls, types, attr, nb) in D3_LINES:
        f, c = scan_line(name, builder, grid, walls, types, attr,
                         nb, cache)
        fails += f
        corrections += c
    t4 = time.time()
    print(f"\n   [PHASE 1 done {t4 - t3:.1f}s; total {t4 - t0:.1f}s; "
          f"dim calls={COUNTER['dim']}, pos_span calls="
          f"{COUNTER['pos_span']}]")
    print("\n== CORRECTIONS to the M008 §7 hand registration "
          "(data, not failures):")
    for c in corrections:
        print(f"   {c}")
    if not corrections:
        print("   (none)")
    print(f"\nRESULT: {'ALL PASS' if not fails else 'FAIL: ' + str(fails)}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
