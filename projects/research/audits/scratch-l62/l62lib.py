# -*- coding: utf-8 -*-
"""λ62 second-hand audit library — INDEPENDENT exact-arithmetic re-derivation
of the exp-016 structure/certificate machinery (no reuse of repo structure()).

Conventions re-derived from the protocol description (exp-016 README §2):
- box B = [-2,2]^2; parent s: u_i = x_i + b1_i, region {x in B: u_i >= 0 if
  s_i=1 else u_i <= 0}; dims1[s] = dim of that closed region (None if empty).
- masked form m_j|s = sum_{s_k=1} w_jk (x_k + b1_k) + c_j  (inactive coords
  contribute NOTHING — the §1 convention).
- slot (s,t): {x in parent(s): m_j >= 0 if t_j=1 else m_j <= 0, all j},
  closed sides; zero form => both sides = full parent (bloom). A constant
  nonzero form => one side full parent, other side empty.
- FD joints: dims1[s]==2 and paths[(s,t)]==2. Term(s,t) = canonical affine
  key of sum_{t_j=1} outw_j * m_j|s (+ output bias 0).
- T1/T2/T3 and full/fd levels per transports() semantics (re-implemented
  from the written definition, not copied).
All arithmetic in fractions.Fraction. Dimension of a closed polyhedron in
the plane via exact vertex enumeration (pairwise line intersections).
"""
import itertools
from fractions import Fraction as F

BOXLO, BOXHI = F(-2), F(2)
BITS2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
PERM2 = [(0, 1), (1, 0)]
ZERO = F(0)


def xorb(e, s):
    return tuple(a ^ b for a, b in zip(e, s))


def perm(p, s):
    return tuple(s[j] for j in p)


def masked_form(b1, rows, j, s):
    w, c = rows[j]
    cs = [F(0), F(0)]
    cc = F(c)
    for i in (0, 1):
        if s[i] == 1:
            cs[i] += F(w[i])
            cc += F(w[i]) * F(b1[i])
    return (cs[0], cs[1], cc)


def _feasible(p, H):
    x, y = p
    return all(a1 * x + a2 * y + c >= 0 for (a1, a2, c) in H)


def _halfplanes(b1, rows, s, t):
    """Halfplanes (a1,a2,c): a1*x + a2*y + c >= 0. None => infeasible slot."""
    H = [(F(1), F(0), -BOXLO), (F(-1), F(0), BOXHI),
         (F(0), F(1), -BOXLO), (F(0), F(-1), BOXHI)]
    for i in (0, 1):
        if s[i] == 1:
            a = [ZERO, ZERO]
            a[i] = F(1)
            H.append((a[0], a[1], F(b1[i])))
        else:
            a = [ZERO, ZERO]
            a[i] = F(-1)
            H.append((a[0], a[1], -F(b1[i])))
    if t is not None:
        for j in range(len(rows)):
            a1, a2, c = masked_form(b1, rows, j, s)
            if (a1, a2) == (ZERO, ZERO):
                if c == ZERO:
                    continue                     # bloom: both sides full
                if (t[j] == 1 and c < 0) or (t[j] == 0 and c > 0):
                    return None                  # impossible side
                continue                         # satisfied side: full parent
            if t[j] == 1:
                H.append((a1, a2, c))
            else:
                H.append((-a1, -a2, -c))
    return H


def region_dim(H):
    """dim of the closed polyhedron {a1 x + a2 y + c >= 0 for all in H}."""
    lines = [(a1, a2, c) for (a1, a2, c) in H if (a1, a2) != (ZERO, ZERO)]
    pts = set()
    n = len(lines)
    for i in range(n):
        a1, a2, c1 = lines[i]
        for j in range(i + 1, n):
            b1_, b2, c2 = lines[j]
            det = a1 * b2 - a2 * b1_
            if det == 0:
                continue
            x = ((-c1) * b2 - a2 * (-c2)) / det
            y = (a1 * (-c2) - (-c1) * b1_) / det
            p = (x, y)
            if _feasible(p, H):
                pts.add(p)
    if not pts:
        return None
    pts = sorted(pts)
    if len(pts) == 1:
        return 0
    p0 = pts[0]
    for k in range(2, len(pts)):
        p1, p2 = pts[1], pts[k]
        cr = (p1[0] - p0[0]) * (p2[1] - p0[1]) - (p1[1] - p0[1]) * (p2[0] - p0[0])
        if cr != 0:
            return 2
    return 1


def my_structure(b1, rows, outw):
    dims1, paths = {}, {}
    for s in BITS2:
        dims1[s] = region_dim(_halfplanes(b1, rows, s, None))
    for s in BITS2:
        for t in BITS2:
            H = _halfplanes(b1, rows, s, t)
            paths[(s, t)] = None if H is None else region_dim(H)
    fd = {k for k in paths if dims1[k[0]] == 2 and paths[k] == 2}
    terms = {}
    for (s, t) in fd:
        A1 = A2 = C = ZERO
        for j in range(len(rows)):
            if t[j] == 1:
                a1, a2, c = masked_form(b1, rows, j, s)
                A1 += F(outw[j]) * a1
                A2 += F(outw[j]) * a2
                C += F(outw[j]) * c
        terms[(s, t)] = ((A1, A2), (C,))
    return {"n1": 2, "n2": len(rows), "dims1": dims1, "paths": paths,
            "fd": fd, "terms": terms}


def my_t12(st, e1, p1, e2, p2, level):
    n2 = st["n2"]
    tb = list(itertools.product((0, 1), repeat=n2))
    if level == "full":
        for s in BITS2:
            if st["dims1"][s] != st["dims1"][perm(p1, xorb(e1, s))]:
                return "T1"
        for s in BITS2:
            for t in tb:
                if st["paths"].get((s, t)) != st["paths"].get(
                        (perm(p1, xorb(e1, s)), perm(p2, xorb(e2, t)))):
                    return "T2"
    else:
        fda = {s for s in BITS2 if st["dims1"][s] == 2}
        if {perm(p1, xorb(e1, s)) for s in fda} != fda:
            return "T1"
        img = {(perm(p1, xorb(e1, s)), perm(p2, xorb(e2, t)))
               for (s, t) in st["fd"]}
        if img != st["fd"]:
            return "T2"
    return None


def my_t3(st, e1, p1, e2, p2):
    return all(st["terms"][k] == st["terms"][
        (perm(p1, xorb(e1, k[0])), perm(p2, xorb(e2, k[1])))]
        for k in st["fd"])


def my_transports_self(st, level):
    out = []
    for e1 in BITS2:
        for p1 in PERM2:
            for e2 in BITS2:
                for p2 in PERM2:
                    if (my_t12(st, e1, p1, e2, p2, level) is None
                            and my_t3(st, e1, p1, e2, p2)):
                        out.append((e1, e2, p1, p2))
    return sorted(out)


def eps2_hits(st, level="full"):
    hits = []
    for e1 in BITS2:
        for p1 in PERM2:
            for e2 in BITS2:
                for p2 in PERM2:
                    if e2 == (0, 0):
                        continue
                    if my_t12(st, e1, p1, e2, p2, level) is None:
                        hits.append((e1, e2, p1, p2))
    return hits


def t12_passers(st, level="full"):
    return sorted(t for t in itertools.product(BITS2, BITS2, PERM2, PERM2)
                  if my_t12(st, t[0], t[2], t[1], t[3], level) is None)


# ------------------------------------------------------------- exemptions --
def form_vanishing_everywhere(b1, rows, j):
    return all(masked_form(b1, rows, j, s) == (ZERO, ZERO, ZERO)
               for s in BITS2)


def duplicate_group(b1, rows, j):
    rj = [F(rows[j][0][0]), F(rows[j][0][1])]
    cj = F(rows[j][1])
    for k in range(len(rows)):
        if k == j:
            continue
        rk = [F(rows[k][0][0]), F(rows[k][0][1])]
        ck = F(rows[k][1])
        lams, bad = [], False
        for a, b in ((rk[0], rj[0]), (rk[1], rj[1]), (ck, cj)):
            if b == 0:
                if a != 0:
                    bad = True
                    break
            else:
                lams.append(a / b)
        if bad:
            continue
        lams = set(lams)
        if len(lams) == 1 and next(iter(lams)) != 0:
            return True
    return False


def strict_forced(b1, rows, j):
    for s in BITS2:
        a1, a2, c = masked_form(b1, rows, j, s)
        if (a1, a2, c) == (ZERO, ZERO, ZERO):
            return False
        lo = [-F(b1[0]) if s[0] == 1 else BOXLO,
              -F(b1[1]) if s[1] == 1 else BOXLO]
        hi = [BOXHI if s[0] == 1 else -F(b1[0]),
              BOXHI if s[1] == 1 else -F(b1[1])]
        vals = [a1 * x + a2 * y + c for x in (lo[0], hi[0])
                for y in (lo[1], hi[1])]
        if not (all(v > 0 for v in vals) or all(v < 0 for v in vals)):
            return False
    return True


def eval_net(b1, rows, outw, x):
    u = [x[0] + F(b1[0]), x[1] + F(b1[1])]
    h1 = [max(u[0], ZERO), max(u[1], ZERO)]
    z = [sum(F(rows[j][0][k]) * h1[k] for k in (0, 1)) + F(rows[j][1])
         for j in range(len(rows))]
    h2 = [max(v, ZERO) for v in z]
    return sum(F(outw[j]) * h2[j] for j in range(len(rows)))


# -------------------------------------------- symbolic T3 on outw v=(v1,v2) --
def t3_nullspace(b1, rows, flip, outw_zero=(0, 0)):
    """Solution space of outw v=(v1,v2) for which `flip` passes T3 (self-pair).
    Each FD joint k gives the constraint term(k; v) == term(map(k); v) as
    affine forms; term(.; v) is linear homogeneous in v. Returns
    (constraint_pairs, equation_rows, nullspace_basis)."""
    e1, e2, p1, p2 = flip
    fd = my_structure(b1, rows, outw_zero)["fd"]

    def term(sv, tv, v):
        A1 = A2 = C = ZERO
        for j in range(len(rows)):
            if tv[j] == 1:
                a1, a2, c = masked_form(b1, rows, j, sv)
                A1 += v[j] * a1
                A2 += v[j] * a2
                C += v[j] * c
        return (A1, A2, C)

    eqs, pairs = [], []
    for k in sorted(fd):
        s, t = k
        kimg = (perm(p1, xorb(e1, s)), perm(p2, xorb(e2, t)))
        A10, A01 = term(s, t, (F(1), F(0))), term(s, t, (F(0), F(1)))
        B10, B01 = term(kimg[0], kimg[1], (F(1), F(0))), \
            term(kimg[0], kimg[1], (F(0), F(1)))
        for comp in range(3):
            row = (A10[comp] - B10[comp], A01[comp] - B01[comp])
            if row != (ZERO, ZERO):
                eqs.append(row)
        pairs.append((k, kimg))
    # exact nullspace of eqs (2 vars)
    rowsm = sorted(set(eqs))
    basis = []
    if not rowsm:
        basis = [(F(1), F(0)), (F(0), F(1))]
    else:
        # gaussian elimination on rows (c1, c2)
        m = [list(r) for r in rowsm]
        piv = 0
        for col in (0, 1):
            r_ = next((i for i in range(piv, len(m))
                       if m[i][col] != 0), None)
            if r_ is None:
                continue
            m[piv], m[r_] = m[r_], m[piv]
            pv = m[piv][col]
            m[piv] = [x / pv for x in m[piv]]
            for i in range(len(m)):
                if i != piv and m[i][col] != 0:
                    f = m[i][col]
                    m[i] = [a - f * b for a, b in zip(m[i], m[piv])]
            piv += 1
        m = [r for r in m if r != [ZERO, ZERO]]
        if not m:
            basis = [(F(1), F(0)), (F(0), F(1))]
        elif len(m) == 1:
            (c1, c2) = m[0]
            if c2 == 0:
                basis = [(ZERO, F(1))]
            else:
                basis = [(F(1), -c1 / c2)]
        # len(m)==2 -> zero space
    return pairs, sorted(set(eqs)), basis
