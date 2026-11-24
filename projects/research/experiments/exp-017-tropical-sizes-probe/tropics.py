#!/usr/bin/env python3
"""Exp-017 core machinery: exact tropical-rational quantities of a
3-layer net ([2, 2, n2, 1], W1 = I in our universe but handled
generically) on a box, computed with the SAME machinery semantics as
exp-014 (exp-002b's unit_cons_from_state, exp-004's dim2d, exp-007's
deep_path_data): closed constraints, distinct-nonzero-form dedup,
zero-form exclusion (they constrain nothing and sigma(0) = 0),
dim-2 cell counting, union-find gluing by equal affine forms with
dim2d(consA + consB) in {1, 2}. Exact Fractions throughout.

Quantities (README §2 of exp-017):
  per full-dim parent s on the box:
    cells_P, cells_Q, cells_live, cells_all (arrangement sign-combo
      cells of the J+/J-/live/all row subsets),
    z_all (# zero-form rows among all rows), paths_s (FD paths at s,
      small box only), regions_f (live cells merged by equal f-forms),
  glued on the box: P_B, Q_B, ref_B (live cells glued by equal
    (P-form, Q-form) pairs), f_B,
  composite-global on a CERTIFIED big box [−M, M]^2 (M exact from
    all pairwise line intersections + axis intercepts of every
    relevant kink line): P_R2, Q_R2, ref_R2, f_R2,
  per-parent monomial data: pruned_hull survivors of the tropical
    expansion of the P (and Q) sub-function on the GLOBAL parent
    (the [C-01]/[C-02] Newton-polytope-vertex pruning), and the
    Newton polygon vertex data of the survivors (P-F check).
"""

import importlib.util
import os
from fractions import Fraction
from itertools import product, combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
EXP7 = os.path.join(ROOT, "experiments", "exp-007-deep-frontier")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(EXP7, "run_exp007.py"))
rp = e7.e4.rp
e2b = e7.e4.e2b
e4 = e7.e4
F = Fraction
deep_path_data = e7.deep_path_data


# ------------------------------------------------------------ helpers --

def net_outw(net):
    return [F(x) for x in net.layers[2][0][0]]


def net_sigma1(net):
    W0, b0 = net.layers[0]
    return ([list(r) for r in W0], list(b0))


def masked_forms_direct(net):
    """Masked affine forms (r, bb) of ALL level-2 rows at EVERY
    level-1 state s in {0,1}^n1, computed DIRECTLY from the layer
    data (on state s, sigma(u_i) = u_i if s_i = 1 else 0):
        z_j|s = (sum_{s_i=1} W2[j][i]*W1[i]).x
                + (b2[j] + sum_{s_i=1} W2[j][i]*b1[i]).
    Direct computation (not the machinery's trans graph) so that
    states absent from the machinery (always-active / always-dead
    units, e.g. D4's u1) remain available for the big-box run.
    tropical_box() cross-asserts equality with the machinery's own
    sig2 on every state the machinery provides."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    out = {}
    for s in product((0, 1), repeat=net.sizes[1]):
        forms = []
        for j in range(net.sizes[2]):
            r0 = F(0); r1 = F(0); bb = F(b2[j])
            for i in range(net.sizes[1]):
                if s[i] == 1:
                    w = F(W2[j][i])
                    r0 += w * F(W1[i][0])
                    r1 += w * F(W1[i][1])
                    bb += w * F(b1[i])
            forms.append(((r0, r1), bb))
        out[s] = forms
    return out


def subset_cells(forms, rows, weights, cons1):
    """Sign-combo cells of the arrangement of the DISTINCT NONZERO
    masked forms of `rows`, within the parent (cons1 includes the
    box). Zero forms (r == (0,0), bb == 0) are excluded: they add no
    constraint; sigma(0) = 0 contributes nothing to any term
    (exp-014's exact convention). Returns (cells, row_distinct) with
    per cell: combo, cons, bits (row -> 0/1/None), term (the weighted
    affine form sum_j w_j * bit_j * form_j)."""
    distinct = []
    fidx = {}
    rd = {}
    for j in rows:
        (r, bb) = forms[j]
        if r == (0, 0) and bb == 0:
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
        cons = cons1 + e2b.unit_cons_from_state(red, combo)
        if e4.dim2d(cons) != 2:
            continue
        t0 = F(0); t1 = F(0); tb = F(0)
        bits = {}
        for j in rows:
            d = rd[j]
            if d is None:
                bits[j] = None
                continue
            b = combo[d]
            bits[j] = b
            if b == 1:
                (r, bb) = distinct[d]
                w = weights.get(j, F(0))
                t0 += w * r[0]
                t1 += w * r[1]
                tb += w * bb
        cells.append({"combo": combo, "cons": cons, "bits": bits,
                      "term": ((t0, t1), tb)})
    return cells, rd


def glue_count(cell_list, key):
    """# connected components after gluing pairs with equal key(cell)
    that share a dim-1 boundary piece or a dim-2 overlap
    (exp-014's gluing criterion, verbatim)."""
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
            dd = e4.dim2d(ca[1]["cons"] + cb[1]["cons"])
            if dd == 1 or dd == 2:
                ra, rb = find(a), find(b)
                if ra != rb:
                    uf[ra] = rb
    return len({find(a) for a in range(n)})


# ---------------------------------------------------- per-net analysis --

def tropical_box(net, box_cons, with_paths=True):
    """All per-parent and glued quantities of `net` on the given box.
    `box_cons` must bound the system (dim2d requires boundedness)."""
    pd = deep_path_data(net)
    sigma1 = net_sigma1(net)
    forms_all = masked_forms_direct(net)
    # machinery cross-validation of the direct masked forms (every
    # state the machinery itself provides must agree exactly)
    levels = pd["levels"]
    key1 = pd["key1"]
    for s in sorted(pd["dims1"].keys()):
        if (key1, s) not in levels[0]["trans"]:
            continue
        k2 = levels[0]["trans"][(key1, s)]
        sig2 = levels[1]["sigmas"][k2]
        mach = [(tuple(F(c) for c in r), F(bb))
                for r, bb in zip(sig2[0], sig2[1])]
        assert mach == forms_all[s], \
            f"masked-form mismatch at s={s}: {mach} vs {forms_all[s]}"
    n2 = net.sizes[2]
    outw = net_outw(net)
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    wP = {j: outw[j] for j in Jp}
    wQ = {j: -outw[j] for j in Jm}
    wF = {j: outw[j] for j in live}
    wAll = {j: outw[j] for j in range(n2)}  # dead rows: weight 0

    fd = set()
    if with_paths:
        fd = {k for k, v in pd["paths"].items()
              if v["dim"] == 2 and pd["dims1"][k[0]] == 2}

    per = {}
    gl = {"P": [], "Q": [], "L": []}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + box_cons
        if e4.dim2d(cons1) != 2:
            continue  # parent not full-dim on this box
        cP, _ = subset_cells(forms, Jp, wP, cons1)
        cQ, _ = subset_cells(forms, Jm, wQ, cons1)
        cL, _ = subset_cells(forms, live, wF, cons1)
        cA, rdA = subset_cells(forms, list(range(n2)), wAll, cons1)
        z_all = sum(1 for j in range(n2) if rdA[j] is None)
        paths_s = (sum(1 for (ss, t) in fd if ss == s)
                   if with_paths else None)
        # P-term / Q-term on each live cell (P and Q are affine on
        # every live cell: J+, J- are subsets of `live`)
        for c in cL:
            p0 = F(0); p1 = F(0); pb = F(0)
            q0 = F(0); q1 = F(0); qb = F(0)
            for j, b in c["bits"].items():
                if b != 1:
                    continue
                (r, bb) = forms[j]
                if j in wP:
                    p0 += wP[j] * r[0]; p1 += wP[j] * r[1]
                    pb += wP[j] * bb
                if j in wQ:
                    q0 += wQ[j] * r[0]; q1 += wQ[j] * r[1]
                    qb += wQ[j] * bb
            c["termP"] = ((p0, p1), pb)
            c["termQ"] = ((q0, q1), qb)
        regions_f = glue_count([(s, c) for c in cL],
                               lambda sc: sc[1]["term"])
        law_ok = (paths_s == len(cA) * (2 ** z_all)) if with_paths else None
        per[s] = {"cells_P": len(cP), "cells_Q": len(cQ),
                  "cells_live": len(cL), "cells_all": len(cA),
                  "z_all": z_all, "paths_s": paths_s,
                  "regions_f": regions_f, "law_ok": law_ok}
        gl["P"] += [(s, c) for c in cP]
        gl["Q"] += [(s, c) for c in cQ]
        gl["L"] += [(s, c) for c in cL]

    P_B = glue_count(gl["P"], lambda sc: sc[1]["term"])
    Q_B = glue_count(gl["Q"], lambda sc: sc[1]["term"])
    ref_B = glue_count(gl["L"],
                       lambda sc: (sc[1]["termP"], sc[1]["termQ"]))
    f_B = glue_count(gl["L"], lambda sc: sc[1]["term"])
    return {"per": per, "P_B": P_B, "Q_B": Q_B, "ref_B": ref_B,
            "f_B": f_B, "fd_total": (len(fd) if with_paths else None),
            "law_all_ok": (all(v["law_ok"] for v in per.values())
                           if with_paths else None),
            "fd": fd, "pd": pd, "Jp": Jp, "Jm": Jm,
            "sigma1": sigma1, "forms_all": forms_all}


# ------------------------------------------------- certified big box --

def _monomials(forms, rows, wts):
    """Deduped subset-sum monomials of the sub-function's tropical
    expansion on one parent: max over subsets T of
    sum_{j in T} w_j * z_j|s."""
    ms = []
    for T in product((0, 1), repeat=len(rows)):
        r0 = F(0); r1 = F(0); bb = F(0)
        for i, j in enumerate(rows):
            if T[i]:
                (r, b) = forms[j]
                w = wts[j]
                r0 += w * r[0]; r1 += w * r[1]; bb += w * b
        ms.append(((r0, r1), bb))
    return list(dict.fromkeys(ms))


def certified_box(net):
    """Big box [−M, M]^2 whose constraints, added to any parent,
    contain all kink-line structure of the live composite and all
    monomial-difference lines: M = 2 + M0 + M2 with M0 the max
    |coordinate| over pairwise intersections of the collected lines
    and M2 the max |axis intercept| |c/a_i|. Certificate argument:
    every nonempty open winning/realized region either has a vertex
    (a pairwise intersection, within M0) or, in the parallel/strip
    degeneration, contains its closest-to-origin point (within M2)."""
    forms_all = masked_forms_direct(net)
    n2 = net.sizes[2]
    outw = net_outw(net)
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    W0, b0 = net.layers[0]
    lines = []
    # ALL level-1 rows' kink lines (width-generic; audit E17 caught the
    # pre-fix `range(2)` hard-code, silently wrong for n1 >= 3 —
    # out of the registered [2,2,n2,1] universe but a live trap for
    # the M004/general-architecture reuse; in-family behavior is
    # unchanged: for n1 = 2 the collected lines are identical).
    for i in range(net.sizes[1]):
        lines.append((F(W0[i][0]), F(W0[i][1]), F(-b0[i])))
    for s, forms in forms_all.items():
        for j in live:
            (r, bb) = forms[j]
            if r != (0, 0):
                lines.append((r[0], r[1], -bb))
        for rows, wts in ((Jp, {j: outw[j] for j in Jp}),
                          (Jm, {j: -outw[j] for j in Jm})):
            ms = _monomials(forms, rows, wts)
            for (ra, ba), (rb, bb) in combinations(ms, 2):
                d0 = ra[0] - rb[0]; d1 = ra[1] - rb[1]
                if (d0, d1) != (0, 0):
                    lines.append((d0, d1, bb - ba))
    lines = list(dict.fromkeys(lines))
    M0 = F(0); M2 = F(0)
    for (a1, a2, c) in lines:
        if a1 != 0:
            M2 = max(M2, abs(c / a1))
        if a2 != 0:
            M2 = max(M2, abs(c / a2))
    for (a1, a2, c1), (b1, b2, c2) in combinations(lines, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = (c1 * b2 - a2 * c2) / det
        y = (a1 * c2 - c1 * b1) / det
        M0 = max(M0, abs(x), abs(y))
    M = F(2) + M0 + M2
    big = [((F(1), F(0)), M), ((F(-1), F(0)), M),
           ((F(0), F(1)), M), ((F(0), F(-1)), M)]
    return big, M


# ------------------------------------------------- per-parent monomial --

def pruned_hull(sigma1, forms_all, s, rows, wts, big_cons):
    """Surviving monomials of the tropical expansion of the
    sub-function (rows, wts) on parent s under GLOBAL-parent pruning
    (the parent's own quadrant, unbounded except for the certified
    box): monomial m survives iff {m >= m' for all m'} has dim-2
    interior on the parent. Identical monomials are deduped first
    (ties on open sets are then impossible: a strict difference of
    affine forms vanishes on an open set only if identical).
    Returns None if the parent is not full-dim even on the big box."""
    forms = forms_all[s]
    cons1 = e2b.unit_cons_from_state(sigma1, s) + big_cons
    if e4.dim2d(cons1) != 2:
        return None
    ms = _monomials(forms, rows, wts)
    surv = []
    for i, (ra, ba) in enumerate(ms):
        cons = list(cons1)
        for j, (rb, bb) in enumerate(ms):
            if j == i:
                continue
            # ra.x + ba >= rb.x + bb  <=>  (rb-ra).x <= ba - bb
            cons.append(((rb[0] - ra[0], rb[1] - ra[1]), ba - bb))
        if e4.dim2d(cons) == 2:
            surv.append((ra, ba))
    return surv


def hull2d_vertices(points):
    """Exact convex hull vertices of <= 4 planar rational points
    (gift wrapping; collinear interior points dropped)."""
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    def d2(o, a):
        return (a[0] - o[0]) ** 2 + (a[1] - o[1]) ** 2

    hull = []
    start = pts[0]
    cur = start
    while True:
        hull.append(cur)
        cand = None
        for p in pts:
            if p == cur:
                continue
            if cand is None:
                cand = p
                continue
            c = cross(cur, cand, p)
            if c < 0 or (c == 0 and d2(cur, p) > d2(cur, cand)):
                cand = p
        cur = cand
        if cur == start:
            break
    return hull
