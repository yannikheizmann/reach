#!/usr/bin/env python3
"""Exp-019 core machinery: the d=3 extension of the programme's
exact-arithmetic machinery. Two independent parts:

Part A (M004 at d=3): the canonical PWL decomposition KEY, canonical
form, minimized form, and Theorem-2 width for shallow [3, W, 1] nets
— dimension-generic mirror of exp-010 (primitive_t / jump formula /
hyperplane grouping / (d+1)-point residual fit / flip absorption),
verified against the hand tables in the README.

Part B (d=3 cell machinery): masked forms at d=3, sign-combo cells
via dim3d (exact vertex enumeration + implicit-equality rank),
exp-014 gluing (equal forms + dim3d(consA+consB) in {2,3}), tropical
readouts P_B/Q_B/ref_B/f_B (box and certified box), and the 3D
CERTIFIED BOX: M = 2 + M0 + M2 with M2 = axis intercepts and
M0 = max over triple intersections AND pairwise line-feet — the
line-foot term is NEW at d=3 (proof sketch + designed necessity
witness in the README §2; full proof in analysis.md).

Conventions mirror the frozen exp-014/017 semantics VERBATIM
(README §0): forms (r, bb) = r.x + bb; bit 1 constraint ((-r), bb),
bit 0 (r, -bb); constraints (a, b) = a.x <= b; zero forms (r=0,
bb=0) excluded from arrangements; constant forms kept (forced bit,
bias in terms); cells = combos with dim3d == 3. This module shares
NO code with the frozen d=2 modules (fresh implementation; the
consistency with them is verified operationally via the embedded
tables, README §3/§4 P-B4/P-B5). No randomness; exact Fractions.
"""

import importlib.util
import os
from fractions import Fraction
from itertools import product, combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
PILOT = os.path.join(ROOT, "experiments", "pilot-001-exact-region-representation")

F = Fraction


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rp = _load("run_pilot", os.path.join(PILOT, "run_pilot.py"))


# ------------------------------------------------------------------
# Part A — M004 at d = 3
# ------------------------------------------------------------------

def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def _lcm(a, b):
    return a // _gcd(a, b) * b


def sigma(v):
    return v if v > 0 else F(0)


def primitive_t3(a, beta):
    """(a, beta) -> (t = (a', beta'), lam) with a' integral primitive,
    first-nonzero positive, u = lam * t; None, None for constant rows."""
    a = tuple(F(x) for x in a)
    beta = F(beta)
    if all(x == 0 for x in a):
        return None, None
    L = 1
    for x in a:
        L = _lcm(L, x.denominator)
    A = [int(x * L) for x in a]
    G = 0
    for x in A:
        G = _gcd(G, abs(x))
    A = [x // G for x in A]
    first = next(x for x in A if x != 0)
    s = 1 if first > 0 else -1
    ap = tuple(s * x for x in A)
    lam = F(G, L) * s
    bp = beta / lam
    return (ap, bp), lam


def box_minmax3(a, beta):
    """Exact min/max of a.x + beta over B = [-2,2]^3 (corners)."""
    r = 2 * sum(abs(F(x)) for x in a)
    return F(beta) - r, F(beta) + r


def net_units3(net):
    """((a, beta), w) units and output constant C of a shallow [3,W,1]."""
    (A, b), (W, C) = net.layers[0], net.layers[1]
    units = [(tuple(F(x) for x in A[j]), F(b[j]), F(W[0][j]))
             for j in range(len(A))]
    return units, F(C[0])


def _resid(net, functional, p):
    """f_N(p) - sum J sigma(t_H(p)), exact (affine in p on B)."""
    val = rp.forward(net, p)[0][0]
    for (ap, bp), J in functional:
        val -= J * sigma(sum(ap[i] * p[i] for i in range(3)) + bp)
    return val


def net_key3(net):
    """KEY = (sorted functional list, g in Q^3, c) — M004 Thm 1 at d=3."""
    units, C = net_units3(net)
    groups = {}
    for a, beta, w in units:
        if w == 0:
            continue  # KM
        lo, hi = box_minmax3(a, beta)
        if not (lo < 0 < hi):
            continue  # affine-live / dead / constant -> residual only
        (ap, bp), lam = primitive_t3(a, beta)
        J = w * abs(lam)
        groups[(ap, bp)] = groups.get((ap, bp), F(0)) + J
    functional = sorted((t, J) for t, J in groups.items() if J != 0)
    r0 = _resid(net, functional, (F(0), F(0), F(0)))
    g = []
    for i in range(3):
        e = tuple(F(1) if j == i else F(0) for j in range(3))
        g.append(_resid(net, functional, e) - r0)
    return (tuple(functional), tuple(g), r0)


def canonical_form3(key):
    """Minimal-width realization of the key as (units, C)."""
    functional, g, c = key
    units = [(t[0], t[1], J) for (t, J) in functional]
    C = c
    if any(x != 0 for x in g):
        bias = 2 * sum(abs(x) for x in g) + 1
        units.append((tuple(g), bias, F(1)))
        C = c - bias
    units.sort(key=lambda u: (u[0], u[1], u[2]))
    return (tuple(units), C)


def canon_net3(cf):
    """rp.Net for a canonical/minimized form (None for the empty form)."""
    units, C = cf
    if not units:
        return None
    A = [list(u[0]) for u in units]
    b = [u[1] for u in units]
    Wv = [u[2] for u in units]
    return rp.Net([3, len(units), 1], [(A, b), ([Wv], [C])])


def _subset_sum(functional, S):
    s = [F(0), F(0), F(0)]
    for i in S:
        J = functional[i][1]
        a = functional[i][0][0]
        for j in range(3):
            s[j] += J * a[j]
    return tuple(s)


def flip_covered(functional, g):
    """Operative Theorem-2 condition: exists S with sum J_i a_i = -g."""
    target = tuple(-x for x in g)
    k = len(functional)
    for r in range(k + 1):
        for S in combinations(range(k), r):
            if _subset_sum(functional, S) == target:
                return True
    return False


def minimized_form3(key):
    """Orientation-absorbed minimal form (exp-010 mirror; first S in
    (size, lex) order); returns (form, flipped: bool)."""
    functional, g, c = key
    if not flip_covered(functional, g):
        return canonical_form3(key), False
    target = tuple(-x for x in g)
    chosen = None
    k = len(functional)
    for r in range(k + 1):
        for S in combinations(range(k), r):
            if _subset_sum(functional, S) == target:
                chosen = set(S)
                break
        if chosen is not None:
            break
    if not chosen:
        return canonical_form3(key), False  # S = empty: canonical as-is
    units, C = [], c
    for i, ((ap, bp), J) in enumerate(functional):
        if i in chosen:
            units.append((tuple(-x for x in ap), -bp, J))
            C = C + J * bp
        else:
            units.append((ap, bp, J))
    units.sort(key=lambda u: (u[0], u[1], u[2]))
    return (tuple(units), C), True


def width3(key):
    """M004 Theorem 2: #functional + [g not coverable by flips]."""
    functional, g, c = key
    extra = 1 if (any(x != 0 for x in g)
                  and not flip_covered(functional, g)) else 0
    return len(functional) + extra


# ------------------------------------------------------------------
# Part B — exact 3D geometry
# ------------------------------------------------------------------

def solve3(rows, rhs):
    """Exact 3x3 solve; None if singular. rows: 3 lists of 3."""
    (a0, a1, a2), (b0, b1, b2), (c0, c1, c2) = rows
    det = (a0 * (b1 * c2 - b2 * c1)
           - a1 * (b0 * c2 - b2 * c0)
           + a2 * (b0 * c1 - b1 * c0))
    if det == 0:
        return None
    r0, r1, r2 = rhs
    x0 = (r0 * (b1 * c2 - b2 * c1)
          - a1 * (r1 * c2 - b2 * r2)
          + a2 * (r1 * c1 - b1 * r2)) / det
    x1 = (a0 * (r1 * c2 - b2 * r2)
          - r0 * (b0 * c2 - b2 * c0)
          + a2 * (b0 * r2 - r1 * c0)) / det
    x2 = (a0 * (b1 * r2 - r1 * c1)
          - a1 * (b0 * r2 - r1 * c0)
          + r0 * (b0 * c1 - b1 * c0)) / det
    return (x0, x1, x2)


def rank3(vs):
    """Exact rank of a list of 3-vectors (Gaussian elimination)."""
    rows = [list(v) for v in vs]
    rank = 0
    for col in range(3):
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pr = rows[rank]
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                fct = rows[r][col] / pr[col]
                rows[r] = [rows[r][k] - fct * pr[k] for k in range(3)]
        rank += 1
        if rank == 3:
            break
    return rank


def dim3d(cons):
    """Exact dimension of {x : a.x <= b} for a NONEMPTY BOUNDED system
    (box constraints included); None if empty. Vertices = feasible
    triple intersections with independent normals; implicit
    equalities = constraints tight at all vertices; dim = 3 - rank.
    Zero-normal constraints are skipped in the rank (they carry no
    dimension even when trivially tight)."""
    cons = list(dict.fromkeys(cons))
    pts = []
    for (a1, b1), (a2, b2), (a3, b3) in combinations(cons, 3):
        p = solve3([list(a1), list(a2), list(a3)], [b1, b2, b3])
        if p is None:
            continue
        ok = True
        for a, b in cons:
            if (a[0] * p[0] + a[1] * p[1] + a[2] * p[2]) > b:
                ok = False
                break
        if ok:
            pts.append(p)
    if not pts:
        return None
    tight = []
    for a, b in cons:
        if a[0] == 0 and a[1] == 0 and a[2] == 0:
            continue
        lo = min(a[0] * p[0] + a[1] * p[1] + a[2] * p[2] for p in pts)
        if lo == b:
            tight.append(a)
    return 3 - rank3(tight)


def unit_cons3(sigma, bits):
    """Constraints for the sign pattern `bits` of forms (M, v):
    bit 1 (form >= 0) -> ((-row), v_j); bit 0 -> (row, -v_j)
    (e2b.unit_cons_from_state convention, verbatim)."""
    M, v = sigma
    cons = []
    for j, s in enumerate(bits):
        w, bb = M[j], v[j]
        if s == 1:
            cons.append((tuple(-wk for wk in w), bb))
        else:
            cons.append((tuple(w), -bb))
    return cons


def net_sigma1(net):
    W0, b0 = net.layers[0]
    return ([list(r) for r in W0], list(b0))


def masked_forms_direct3(net):
    """Masked affine forms (r, bb) of ALL level-2 rows at EVERY level-1
    state s in {0,1}^n1 (direct; sigma(u_i) = u_i if s_i = 1 else 0)."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    d = net.sizes[0]
    out = {}
    for s in product((0, 1), repeat=net.sizes[1]):
        forms = []
        for j in range(net.sizes[2]):
            r = [F(0)] * d
            bb = F(b2[j])
            for i in range(net.sizes[1]):
                if s[i] == 1:
                    w = F(W2[j][i])
                    for k in range(d):
                        r[k] += w * F(W1[i][k])
                    bb += w * F(b1[i])
            forms.append((tuple(r), bb))
        out[s] = forms
    return out


def subset_cells3(forms, rows, weights, cons1):
    """Sign-combo cells of the DISTINCT NONZERO masked forms of `rows`
    within the parent (cons1 includes the box). Zero forms excluded;
    constants kept (forced bit; bias enters terms). Returns (cells,
    row_distinct) with per cell: combo, cons, bits, term (weighted sum
    of bit-1 forms)."""
    distinct = []
    fidx = {}
    rd = {}
    for j in rows:
        (r, bb) = forms[j]
        if all(x == 0 for x in r) and bb == 0:
            rd[j] = None
            continue
        if (r, bb) not in fidx:
            fidx[(r, bb)] = len(distinct)
            distinct.append((r, bb))
        rd[j] = fidx[(r, bb)]
    k = len(distinct)
    red = ([list(r) for (r, bb) in distinct],
           [bb for (r, bb) in distinct])
    cells = []
    for combo in product((0, 1), repeat=k):
        cons = cons1 + unit_cons3(red, combo)
        if dim3d(cons) != 3:
            continue
        t = [F(0), F(0), F(0)]
        tb = F(0)
        bits = {}
        for j in rows:
            dsel = rd[j]
            if dsel is None:
                bits[j] = None
                continue
            b = combo[dsel]
            bits[j] = b
            if b == 1:
                (r, bb) = distinct[dsel]
                w = weights.get(j, F(0))
                for i in range(3):
                    t[i] += w * r[i]
                tb += w * bb
        cells.append({"combo": combo, "cons": cons, "bits": bits,
                     "term": (tuple(t), tb)})
    return cells, rd


def glue_count3(cell_list, key):
    """# connected components after gluing pairs with equal key(cell)
    sharing a dim-2 boundary piece or a dim-3 overlap (exp-014
    criterion at d=3)."""
    n = len(cell_list)
    uf = list(range(n))

    def find(a):
        while uf[a] != a:
            uf[a] = uf[uf[a]]
            a = uf[a]
        return a

    for a in range(n):
        ca = cell_list[a]
        for b in range(a + 1, n):
            cb = cell_list[b]
            if key(ca) != key(cb):
                continue
            dd = dim3d(ca[1]["cons"] + cb[1]["cons"])
            if dd == 2 or dd == 3:
                ra, rb = find(a), find(b)
                if ra != rb:
                    uf[ra] = rb
    return len({find(a) for a in range(n)})


def tropical_box3(net, box_cons):
    """Per-parent and glued tropical readouts on the given box
    (no paths/FD: the deep QDADD machinery is not ported at d=3)."""
    sigma1 = net_sigma1(net)
    forms_all = masked_forms_direct3(net)
    n2 = net.sizes[2]
    outw = [F(x) for x in net.layers[2][0][0]]
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    wP = {j: outw[j] for j in Jp}
    wQ = {j: -outw[j] for j in Jm}
    wF = {j: outw[j] for j in live}
    wAll = {j: outw[j] for j in range(n2)}
    per = {}
    gl = {"P": [], "Q": [], "L": []}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = unit_cons3(sigma1, s) + box_cons
        if dim3d(cons1) != 3:
            continue  # parent not full-dim on this box
        cP, _ = subset_cells3(forms, Jp, wP, cons1)
        cQ, _ = subset_cells3(forms, Jm, wQ, cons1)
        cL, _ = subset_cells3(forms, live, wF, cons1)
        cA, rdA = subset_cells3(forms, list(range(n2)), wAll, cons1)
        z_all = sum(1 for j in range(n2) if rdA[j] is None)
        for c in cL:
            p = [F(0), F(0), F(0)]
            pb = F(0)
            q = [F(0), F(0), F(0)]
            qb = F(0)
            for j, b in c["bits"].items():
                if b != 1:
                    continue
                (r, bb) = forms[j]
                if j in wP:
                    for i in range(3):
                        p[i] += wP[j] * r[i]
                    pb += wP[j] * bb
                if j in wQ:
                    for i in range(3):
                        q[i] += wQ[j] * r[i]
                    qb += wQ[j] * bb
            c["termP"] = (tuple(p), pb)
            c["termQ"] = (tuple(q), qb)
        regions_f = glue_count3([(s, c) for c in cL],
                                lambda sc: sc[1]["term"])
        per[s] = {"cells_P": len(cP), "cells_Q": len(cQ),
                  "cells_live": len(cL), "cells_all": len(cA),
                  "z_all": z_all, "regions_f": regions_f}
        gl["P"] += [(s, c) for c in cP]
        gl["Q"] += [(s, c) for c in cQ]
        gl["L"] += [(s, c) for c in cL]
    P_B = glue_count3(gl["P"], lambda sc: sc[1]["term"])
    Q_B = glue_count3(gl["Q"], lambda sc: sc[1]["term"])
    ref_B = glue_count3(gl["L"],
                        lambda sc: (sc[1]["termP"], sc[1]["termQ"]))
    f_B = glue_count3(gl["L"], lambda sc: sc[1]["term"])
    return {"per": per, "P_B": P_B, "Q_B": Q_B, "ref_B": ref_B,
            "f_B": f_B, "Jp": Jp, "Jm": Jm, "sigma1": sigma1,
            "forms_all": forms_all}


def monomials3(forms, rows, wts):
    """Deduped subset-sum monomials of the sub-function's tropical
    expansion on one parent (max over subsets T of rows)."""
    ms = []
    for T in product((0, 1), repeat=len(rows)):
        r = [F(0), F(0), F(0)]
        bb = F(0)
        for i, j in enumerate(rows):
            if T[i]:
                (fr, fb) = forms[j]
                w = wts[j]
                for k in range(3):
                    r[k] += w * fr[k]
                bb += w * fb
        ms.append((tuple(r), bb))
    return list(dict.fromkeys(ms))


def collect_planes3(net):
    """All kink planes (a, c), a.x = c, of the certified-box
    collection: level-1 rows, live masked forms over all parents,
    and P/Q monomial-difference planes (deduped)."""
    forms_all = masked_forms_direct3(net)
    n2 = net.sizes[2]
    outw = [F(x) for x in net.layers[2][0][0]]
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    W1, b1 = net.layers[0]
    planes = []
    for i in range(net.sizes[1]):
        planes.append((tuple(F(x) for x in W1[i]), -F(b1[i])))
    for s, forms in forms_all.items():
        for j in live:
            (r, bb) = forms[j]
            if any(x != 0 for x in r):
                planes.append((r, -bb))
        for rows, wts in ((Jp, {j: outw[j] for j in Jp}),
                          (Jm, {j: -outw[j] for j in Jm})):
            ms = monomials3(forms, rows, wts)
            for (ra, ba), (rb, bb) in combinations(ms, 2):
                d = tuple(ra[i] - rb[i] for i in range(3))
                if any(x != 0 for x in d):
                    planes.append((d, bb - ba))
    return list(dict.fromkeys(planes))


def certified_box3_from_planes(planes):
    """M = 2 + M0 + M2 (README §2 theorem): M2 = max |c/a_j| over
    planes/axes; M0 = max ||p||_inf over triple intersections (skipping
    singular systems) and pairwise line-feet (closest point of
    H_i cap H_j to the origin). Returns (box_cons, M, M0, M2)."""
    M2 = F(0)
    for (a, c) in planes:
        for j in range(3):
            if a[j] != 0:
                M2 = max(M2, abs(c / a[j]))
    M0 = F(0)
    for (a1, c1), (a2, c2) in combinations(planes, 2):
        n = (a1[1] * a2[2] - a1[2] * a2[1],
             a1[2] * a2[0] - a1[0] * a2[2],
             a1[0] * a2[1] - a1[1] * a2[0])
        if n[0] == 0 and n[1] == 0 and n[2] == 0:
            continue  # parallel planes: no line
        p = solve3([list(a1), list(a2), list(n)], [c1, c2, F(0)])
        if p is not None:
            M0 = max(M0, max(abs(x) for x in p))
    for (a1, c1), (a2, c2), (a3, c3) in combinations(planes, 3):
        p = solve3([list(a1), list(a2), list(a3)], [c1, c2, c3])
        if p is not None:
            M0 = max(M0, max(abs(x) for x in p))
    M = F(2) + M0 + M2
    box = [((F(1), F(0), F(0)), M), ((F(-1), F(0), F(0)), M),
           ((F(0), F(1), F(0)), M), ((F(0), F(-1), F(0)), M),
           ((F(0), F(0), F(1)), M), ((F(0), F(0), F(-1)), M)]
    return box, M, M0, M2


def certified_box3(net):
    return certified_box3_from_planes(collect_planes3(net))


def box_cons3(M):
    M = F(M)
    return [((F(1), F(0), F(0)), M), ((F(-1), F(0), F(0)), M),
            ((F(0), F(1), F(0)), M), ((F(0), F(-1), F(0)), M),
            ((F(0), F(0), F(1)), M), ((F(0), F(0), F(-1)), M)]


BOX3 = box_cons3(2)  # B = [-2,2]^3


def readouts3(net, box_cons):
    """(small, big, big_cons, M, M0, M2): tropical readouts on the box
    and on the certified box."""
    small = tropical_box3(net, box_cons)
    big_cons, M, M0, M2 = certified_box3(net)
    big = tropical_box3(net, big_cons)
    return small, big, big_cons, M, M0, M2
