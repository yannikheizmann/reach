#!/usr/bin/env python3
# λ66 chunk A, items (1)+(2) — INDEPENDENT recompute of the exp-029 census.
# Self-contained: my own exact linear algebra, my own arrangement/complex
# construction from the raw network weights, my own sheaf cohomology per my
# re-derivation of Hansen-Ghrist arXiv:1808.01513v2 §2.2.2:
#   C^k = ⊕_{dim σ = k} F(σ);  (δ^k x)_τ = Σ_{dim σ=k} [σ:τ] F_{σ⊴τ}(x_σ);
#   H⁰ ≅ Γ;  H^k = ker δ^k / im δ^{k-1} via rank-nullity.
# Compares against the frozen run-3 records in results-e029.json.
from fractions import Fraction as F
from itertools import product, combinations
import json, sys, time

# ============================ my exact linear algebra =================

def rank_rows(rows, ncols):
    """Row rank over Q (my own elimination)."""
    if not rows:
        return 0
    A = [list(r) for r in rows]
    m = len(A)
    r = 0
    for c in range(ncols):
        pr = None
        for rr in range(r, m):
            if A[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        pv = A[r][c]
        A[r] = [v / pv for v in A[r]]
        for rr in range(m):
            if rr != r and A[rr][c] != 0:
                f = A[rr][c]
                A[rr] = [A[rr][k] - f * A[r][k] for k in range(ncols)]
        r += 1
        if r == m:
            break
    return r


def solve_cols(cols, target):
    """Find x with Σ x_j cols[j] == target (cols: list of m-vectors).
    Returns x (free vars = 0) or None if inconsistent. Verifies."""
    n = len(cols)
    m = len(target)
    if n == 0:
        return [] if all(t == 0 for t in target) else None
    A = [[cols[j][i] for j in range(n)] + [target[i]] for i in range(m)]
    r = 0
    pivots = []
    for c in range(n):
        pr = None
        for rr in range(r, m):
            if A[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        pv = A[r][c]
        A[r] = [v / pv for v in A[r]]
        for rr in range(m):
            if rr != r and A[rr][c] != 0:
                f = A[rr][c]
                A[rr] = [A[rr][k] - f * A[r][k] for k in range(n + 1)]
        pivots.append(c)
        r += 1
        if r == m:
            break
    for rr in range(r, m):
        if A[rr][n] != 0 and all(A[rr][k] == 0 for k in range(n)):
            return None
    x = [F(0)] * n
    for i, c in enumerate(pivots):
        x[c] = A[i][n]
    s = [F(0)] * m
    for j in range(n):
        if x[j] != 0:
            for i in range(m):
                s[i] += x[j] * cols[j][i]
    assert s == list(target), ("solve_cols verify", s, target)
    return x


def in_span(cols, target):
    if not cols:
        return all(t == 0 for t in target)
    return solve_cols(cols, target) is not None


# ============================ nets (raw weights) =======================

def net_fam(w, d, nu):
    return {"sizes": [2, 2, 3, 1], "layers": [
        ([[F(w), F(0)], [F(0), F(1)]], [F(d), F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)])]}


def net_D(b1, rows, outw):
    return {"sizes": [2, 2, len(rows), 1], "layers": [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        ([[F(c) for c in r] for r, _ in rows], [F(b) for _, b in rows]),
        ([[F(c) for c in outw]], [F(0)])]}


NETS_SIX = {
    "D1":  net_D((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D1p": net_D((0, 0), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D2":  net_D((1, 1), [((1, -1), 2), ((1, 1), 0)], (0, 1)),
    "D3":  net_D((1, 1), [((1, -1), 0), ((2, -1), 0), ((1, 1), 0)], (0, 0, 1)),
    "D4":  net_D((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1)),
    "D5":  net_D((1, 1), [((1, -1), 0), ((0, 0), 1)], (0, 1)),
}


def forward(net, x):
    v = [x[0], x[1]]
    L = net["layers"]
    for li, (W, b) in enumerate(L):
        v = [sum(W[i][j] * v[j] for j in range(len(v))) + b[i]
             for i in range(len(W))]
        if li < len(L) - 1:
            v = [t if t > 0 else F(0) for t in v]
    return v


# ============ masked forms (re-derived from the definition) ============

def masked_forms_all(net):
    """m_j|s = Σ_{s_i=1} W2[j][i]·(W1[i]·x + b1[i]) + b2[j]  (affine)."""
    (W0, b0), (W2, b2), (Wout, _) = net["layers"]   # rows of layers[1]
    n1, n2 = len(W0), len(W2)
    out = {}
    for s in product((0, 1), repeat=n1):
        forms = []
        for j in range(n2):
            r0 = F(0); r1 = F(0); bb = F(b2[j])
            for i in range(n1):
                if s[i] == 1:
                    w = F(W2[j][i])
                    r0 += w * F(W0[i][0])
                    r1 += w * F(W0[i][1])
                    bb += w * F(b0[i])
            forms.append(((r0, r1), bb))
        out[s] = forms
    return out


def monomials(forms, rows, wts):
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


def certified_M(net):
    """My replication of the registered certified-box certificate:
    M = 2 + M0 + M2 over level-1 lines, live masked-form lines, and
    subset-sum monomial-difference lines (Jp with outw, Jm with -outw)."""
    forms_all = masked_forms_all(net)
    n2 = net["sizes"][2]
    outw = [F(x) for x in net["layers"][2][0][0]]
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    W0, b0 = net["layers"][0]
    lines = []
    for i in range(net["sizes"][1]):
        lines.append((F(W0[i][0]), F(W0[i][1]), F(-b0[i])))
    for s, forms in forms_all.items():
        for j in live:
            (r, bb) = forms[j]
            if r != (0, 0):
                lines.append((r[0], r[1], -bb))
        for rows, wts in ((Jp, {j: outw[j] for j in Jp}),
                          (Jm, {j: -outw[j] for j in Jm})):
            ms = monomials(forms, rows, wts)
            for (ra, ba), (rb, bb2) in combinations(ms, 2):
                d0 = ra[0] - rb[0]; d1 = ra[1] - rb[1]
                if (d0, d1) != (0, 0):
                    lines.append((d0, d1, bb2 - ba))
    lines = list(dict.fromkeys(lines))
    M0 = F(0); M2 = F(0)
    for (a1, a2, c) in lines:
        if a1 != 0:
            M2 = max(M2, abs(c / a1))
        if a2 != 0:
            M2 = max(M2, abs(c / a2))
    for (a1, a2, c1), (b1x, b2y, c2) in combinations(lines, 2):
        det = a1 * b2y - a2 * b1x
        if det == 0:
            continue
        x = (c1 * b2y - a2 * c2) / det
        y = (a1 * c2 - c1 * b1x) / det
        M0 = max(M0, abs(x), abs(y))
    return F(2) + M0 + M2


# ============================ geometry (mine) =========================

def satisfies(cons, p):
    return all(a[0] * p[0] + a[1] * p[1] <= b for (a, b) in cons)


def poly_pts(cons):
    pts = set()
    n = len(cons)
    for i in range(n):
        (a1, a2), bi = cons[i]
        if (a1, a2) == (0, 0):
            continue
        for j in range(i + 1, n):
            (c1, c2), bj = cons[j]
            if (c1, c2) == (0, 0):
                continue
            det = a1 * c2 - a2 * c1
            if det == 0:
                continue
            x = (bi * c2 - a2 * bj) / det
            y = (a1 * bj - bi * c1) / det
            if satisfies(cons, (x, y)):
                pts.add((x, y))
    return pts


def hull_ccw(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return list(pts)

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    h = lower[:-1] + upper[:-1]
    area = sum(h[i][0] * h[(i + 1) % len(h)][1]
               - h[(i + 1) % len(h)][0] * h[i][1] for i in range(len(h)))
    if area < 0:
        h.reverse()
    return h


def prim_line(l1, l2, l3):
    if l1 != 0:
        return (F(1), l2 / l1, l3 / l1)
    assert l2 != 0
    return (F(0), F(1), l3 / l2)


def seg_line(p, q):
    x1, y1 = p; x2, y2 = q
    return (y1 - y2, x2 - x1, x1 * y2 - x2 * y1)


# ============================ FD cells (mine) ==========================

def enumerate_cells(net):
    """2-cells = per-parent sign-combo regions of the DISTINCT NONZERO
    live masked forms, on the certified box (re-derived FD recipe)."""
    M = certified_M(net)
    box = [((F(1), F(0)), M), ((F(-1), F(0)), M),
           ((F(0), F(1)), M), ((F(0), F(-1)), M)]
    forms_all = masked_forms_all(net)
    n1, n2 = net["sizes"][1], net["sizes"][2]
    outw = [F(x) for x in net["layers"][2][0][0]]
    live = [j for j in range(n2) if outw[j] != 0]
    W0, b0 = net["layers"][0]
    cells = []
    per_parent = {}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        parent = []
        for i in range(n1):
            w = tuple(F(t) for t in W0[i]); bb = F(b0[i])
            if s[i] == 1:
                parent.append((tuple(-t for t in w), bb))
            else:
                parent.append((w, -bb))
        cons1 = parent + box
        pts = poly_pts(cons1)
        if len(pts) < 3:
            continue
        h = hull_ccw(pts)
        if len(h) < 3:
            continue
        # distinct nonzero forms over live rows
        dist, fidx, rd = [], {}, {}
        for j in live:
            (r, bb) = forms[j]
            if r == (0, 0) and bb == 0:
                rd[j] = None
                continue
            key = (r, bb)
            if key not in fidx:
                fidx[key] = len(dist)
                dist.append(key)
            rd[j] = fidx[key]
        per_parent[s] = (len(dist), None)
        for combo in product((0, 1), repeat=len(dist)):
            cons = list(cons1)
            for d, bit in enumerate(combo):
                (r, bb) = dist[d]
                if bit == 1:
                    cons.append((tuple(-t for t in r), bb))   # r.x + bb >= 0
                else:
                    cons.append((r, -bb))                     # r.x + bb <= 0
            pts = poly_pts(cons)
            if len(pts) < 3:
                continue
            h = hull_ccw(pts)
            if len(h) < 3:
                continue
            # masked-form term: Σ outw_j · bit_j · m_j  (dupe rows share bits)
            t0 = F(0); t1 = F(0); tb = F(0)
            for j in live:
                d = rd[j]
                if d is not None and combo[d] == 1:
                    (r, bb) = forms[j]
                    t0 += outw[j] * r[0]
                    t1 += outw[j] * r[1]
                    tb += outw[j] * bb
            cells.append({"s": s, "combo": combo, "cons": cons,
                         "hull": h, "term_mf": (t0, t1, tb)})
    for c in cells:
        per_parent[c["s"]] = (per_parent[c["s"]][0],
                              per_parent[c["s"]][1] or 0)
    cnt = {}
    for c in cells:
        k = cnt.get(c["s"], 0)
        cnt[c["s"]] = k + 1
    per_parent = {s: (v[0], cnt.get(s, 0)) for s, v in per_parent.items()}
    return cells, per_parent, M


def term_by_eval(net, hull):
    """Affine form of f on the cell: 3 strictly-interior-point evaluation."""
    n = len(hull)
    bc = (sum(p[0] for p in hull) / n, sum(p[1] for p in hull) / n)
    for a in range(n):
        for b in range(a + 1, n):
            p2 = (bc[0] + (hull[a][0] - bc[0]) / 2,
                  bc[1] + (hull[a][1] - bc[1]) / 2)
            p3 = (bc[0] + (hull[b][0] - bc[0]) / 2,
                  bc[1] + (hull[b][1] - bc[1]) / 2)
            det = ((p2[0] - bc[0]) * (p3[1] - bc[1])
                   - (p2[1] - bc[1]) * (p3[0] - bc[0]))
            if det != 0:
                f1 = forward(net, bc)[0]
                f2 = forward(net, p2)[0]
                f3 = forward(net, p3)[0]
                A = [[bc[0], bc[1], F(1), f1],
                     [p2[0], p2[1], F(1), f2],
                     [p3[0], p3[1], F(1), f3]]
                # eliminate
                for col in range(3):
                    piv = next(r for r in range(col, 3) if A[r][col] != 0)
                    A[col], A[piv] = A[piv], A[col]
                    pv = A[col][col]
                    A[col] = [v / pv for v in A[col]]
                    for r in range(3):
                        if r != col and A[r][col] != 0:
                            fk = A[r][col]
                            A[r] = [A[r][k] - fk * A[col][k] for k in range(4)]
                return (A[0][3], A[1][3], A[2][3])
    raise AssertionError("no affinely independent interior triple")


def build_complex(net):
    cells, per_parent, M = enumerate_cells(net)
    for c in cells:
        assert c["term_mf"] == term_by_eval(net, c["hull"]), \
            ("masked-form term != evaluated f term", c["s"], c["combo"])
        c["term"] = c["term_mf"]
    vert_id = {}
    for c in cells:
        for p in c["hull"]:
            if p not in vert_id:
                vert_id[p] = len(vert_id)
    vert_list = [None] * len(vert_id)
    for p, i in vert_id.items():
        vert_list[i] = p
    allpts = set(vert_id)
    edge_id = {}
    edge_ends = {}
    cell_edges = {}
    for cid, c in enumerate(cells):
        h = c["hull"]
        n = len(h)
        emap = {}
        for i in range(n):
            p, q = h[i], h[(i + 1) % n]
            (l1, l2, l3) = seg_line(p, q)
            inside = sorted(
                [v for v in allpts
                 if v not in (p, q) and l1 * v[0] + l2 * v[1] + l3 == 0
                 and (min(p[0], q[0]) < v[0] < max(p[0], q[0])
                      or min(p[1], q[1]) < v[1] < max(p[1], q[1]))],
                key=lambda v: (v[0] - p[0]) ** 2 + (v[1] - p[1]) ** 2)
            chain = [p] + inside + [q]
            for t in range(len(chain) - 1):
                a, b = chain[t], chain[t + 1]
                lo, hi = (a, b) if a < b else (b, a)
                key = (prim_line(l1, l2, l3), (lo, hi))
                if key not in edge_id:
                    edge_id[key] = len(edge_id)
                    edge_ends[edge_id[key]] = (lo, hi)
                emap[edge_id[key]] = (a, b)   # CCW child direction
        cell_edges[cid] = emap
    n_e = len(edge_id)
    edge_cells = {}
    for cid, emap in cell_edges.items():
        for eid in emap:
            edge_cells.setdefault(eid, []).append(cid)
    # closure verts per cell
    for cid, c in enumerate(cells):
        c["closure_verts"] = sorted(vert_id[v] for v in allpts
                                    if satisfies(c["cons"], v))
    return {"cells": cells, "per_parent": per_parent, "M": M,
            "n_e": n_e, "n_v": len(vert_id), "vert_list": vert_list,
            "vert_id": vert_id, "edge_ends": edge_ends,
            "edge_cells": edge_cells, "cell_edges": cell_edges}


# ======================= sheaves + cohomology (mine) ===================

def stalk_basis(gens, I):
    """Basis of span(gens) mod span(I): add g iff g ∉ span(I + chosen)."""
    B, cur = [], [list(v) for v in I]
    for g in gens:
        if all(t == 0 for t in g):
            continue
        if not in_span(cur, list(g)):
            B.append(list(g))
            cur.append(list(g))
    return B


def restrict_matrix(B_tau, B_sigma, I_sigma):
    """R (d_sigma x d_tau): columns = coordinates of the class of each
    tau-basis vector in the sigma-basis (mod the sigma ideal)."""
    ds, dt = len(B_sigma), len(B_tau)
    R = [[F(0)] * dt for _ in range(ds)]
    if dt == 0:
        return R
    cols = [list(b) for b in B_sigma] + [list(v) for v in I_sigma]
    for i, b in enumerate(B_tau):
        x = solve_cols(cols, list(b))
        assert x is not None, "restriction not well-defined (stalk bug)"
        for j in range(ds):
            R[j][i] = x[j]
    return R


def sheaf_cohomology(cx):
    cells = cx["cells"]
    terms = {i: list(c["term"]) for i, c in enumerate(cells)}
    n_e, n_v = cx["n_e"], cx["n_v"]
    vl = cx["vert_list"]
    ve = {}
    for eid, (lo, hi) in cx["edge_ends"].items():
        ve[(cx["vert_id"][lo], eid)] = F(-1)
        ve[(cx["vert_id"][hi], eid)] = F(1)
    ec = {}
    for cid, emap in cx["cell_edges"].items():
        for eid, (a, b) in emap.items():
            ec[(eid, cid)] = F(1) if a < b else F(-1)
    # my own G-FE-1: Σ_γ [σ:γ][γ:τ] = 0
    gfe1 = []
    for cid, c in enumerate(cells):
        eids = set(cx["cell_edges"][cid])
        for v in c["closure_verts"]:
            ssum = F(0)
            for eid in eids:
                if (v, eid) in ve and (eid, cid) in ec:
                    ssum += ve[(v, eid)] * ec[(eid, cid)]
            if ssum != 0:
                gfe1.append((cid, v))
    assert not gfe1, f"my G-FE-1 FAILED: {gfe1[:5]}"
    # ideals
    Iv = {v: [(F(1), F(0), -vl[v][0]), (F(0), F(1), -vl[v][1])]
          for v in range(n_v)}
    Ie = {}
    for eid, (lo, hi) in cx["edge_ends"].items():
        Ie[eid] = [list(seg_line(lo, hi))]
    # stalks
    B2 = {i: stalk_basis([terms[i]], []) for i in range(len(cells))}
    B1 = {}
    for eid in range(n_e):
        gens = [terms[cid] for cid in cx["edge_cells"][eid]]
        B1[eid] = stalk_basis(gens, Ie[eid])
    B0 = {}
    for v in range(n_v):
        gens = [terms[cid] for cid, c in enumerate(cells)
                if v in c["closure_verts"]]
        B0[v] = stalk_basis(gens, Iv[v])
    std = [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]]
    BA2 = {i: stalk_basis(std, []) for i in range(len(cells))}
    BA1 = {eid: stalk_basis(std, Ie[eid]) for eid in range(n_e)}
    BA0 = {v: stalk_basis(std, Iv[v]) for v in range(n_v)}

    def cohomology(Bv, Be, Bc):
        colv, tot = {}, 0
        for v in sorted(Bv):
            colv[v] = tot; tot += len(Bv[v])
        cole, tote = {}, 0
        for e in sorted(Be):
            cole[e] = tote; tote += len(Be[e])
        colc, totc = {}, 0
        for c in sorted(Bc):
            colc[c] = totc; totc += len(Bc[c])
        d0 = [[F(0)] * tot for _ in range(tote)]
        for eid in sorted(Be):
            lo, hi = cx["edge_ends"][eid]
            for pt, sgn in ((lo, F(-1)), (hi, F(1))):
                v = cx["vert_id"][pt]
                if not Bv[v] or not Be[eid]:
                    continue
                R = restrict_matrix(Be[eid], Bv[v], Iv[v])
                for i in range(len(Be[eid])):
                    for j in range(len(Bv[v])):
                        d0[cole[eid] + i][colv[v] + j] += sgn * R[j][i]
        d1 = [[F(0)] * tote for _ in range(totc)]
        for cid in sorted(Bc):
            for eid in cx["cell_edges"][cid]:
                if not Be[eid] or not Bc[cid]:
                    continue
                R = restrict_matrix(Bc[cid], Be[eid], Ie[eid])
                sgn = ec[(eid, cid)]
                for i in range(len(Bc[cid])):
                    for j in range(len(Be[eid])):
                        d1[colc[cid] + i][cole[eid] + j] += sgn * R[j][i]
        r0 = rank_rows(d0, tot)
        r1 = rank_rows(d1, tote)
        return {"H0": tot - r0, "H1": (tote - r1) - r0, "H2": totc - r1,
                "dimC0": tot, "dimC1": tote, "dimC2": totc,
                "rank_d0": r0, "rank_d1": r1}

    S_Theta = cohomology(B0, B1, B2)
    S_Aff = cohomology(BA0, BA1, BA2)

    # Γ(T_Θ): direct matching space over 2-cell stalks (interior edges only)
    var_of, nvars = {}, 0
    for i in range(len(cells)):
        if B2[i]:
            var_of[i] = nvars
            nvars += 1
    rows = []
    for eid in range(n_e):
        inc = cx["edge_cells"][eid]
        if len(inc) != 2 or not B1[eid]:
            continue
        R0 = restrict_matrix(B2[inc[0]], B1[eid], Ie[eid])
        R1 = restrict_matrix(B2[inc[1]], B1[eid], Ie[eid])
        for i in range(len(B1[eid])):
            row = [F(0)] * nvars
            if inc[0] in var_of:
                for j in range(len(B2[inc[0]])):
                    row[var_of[inc[0]] + j] += R0[j][i]
            if inc[1] in var_of:
                for j in range(len(B2[inc[1]])):
                    row[var_of[inc[1]] + j] -= R1[j][i]
            rows.append(row)
    GammaT = nvars - rank_rows(rows, nvars)

    # Γ(T_Aff): all-affine control (ambient 3 vars/cell; diff ∈ ⟨ℓ⟩)
    n3 = 3 * len(cells)
    rowsA = []
    for eid in range(n_e):
        inc = cx["edge_cells"][eid]
        if len(inc) != 2:
            continue
        ell = Ie[eid][0]
        for r in range(3):
            i1, i2 = (r + 1) % 3, (r + 2) % 3
            row = [F(0)] * n3
            for k, cid in enumerate(inc):
                sgn = F(1) if k == 0 else F(-1)
                base = 3 * cid
                row[base + i1] += sgn * ell[i2]
                row[base + i2] -= sgn * ell[i1]
            rowsA.append(row)
    GammaA = n3 - rank_rows(rowsA, n3)

    stalk_census = {
        "cell_stalks": {str(k): sum(1 for i in range(len(cells))
                                     if len(B2[i]) == k) for k in range(3)},
        "edge_dims": {str(k): sum(1 for e in range(n_e)
                                   if len(B1[e]) == k) for k in range(4)},
        "vert_dims": {str(k): sum(1 for v in range(n_v)
                                   if len(B0[v]) == k) for k in range(4)},
    }
    return {"S_Theta": S_Theta, "S_Aff": S_Aff, "Gamma_TTheta": GammaT,
            "Gamma_TAff": GammaA, "stalk_census": stalk_census}


def full_member(net):
    cx = build_complex(net)
    sh = sheaf_cohomology(cx)
    return {"n_cells2": len(cx["cells"]), "n_cells1": cx["n_e"],
            "n_cells0": cx["n_v"], "M": cx["M"], "per_parent": cx["per_parent"],
            "Gamma_TTheta": sh["Gamma_TTheta"], "Gamma_TAff": sh["Gamma_TAff"],
            "S_Theta": sh["S_Theta"], "S_Aff": sh["S_Aff"],
            "stalk_census": sh["stalk_census"]}


# ================================ main =================================

def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "sample"
    stored = json.load(open(
        "experiments/exp-029-terminal-sheaf-census/results-e029.json"))
    recs = {r["member"]: r for r in stored["records"]}
    frozen18 = json.load(open(
        "experiments/exp-018-exact-rep-efficiency/results/results.json"))
    if which == "sample":
        members = [("fam(w=1,d=3,nu=1)", net_fam(1, 3, 1)),
                   ("fam(w=1,d=0,nu=1)", net_fam(1, 0, 1)),
                   ("fam(w=2,d=-7,nu=-2)", net_fam(2, -7, -2)),
                   ("fam(w=1,d=2,nu=0)", net_fam(1, 2, 0)),
                   ("fam(w=1,d=4,nu=1)", net_fam(1, 4, 1)),
                   ("fam(w=1,d=-2,nu=1)", net_fam(1, -2, 1)),
                   ("fam(w=-1,d=-3/2,nu=-1/2)", net_fam(-1, F(-3, 2), F(-1, 2)))]
        members += [(k, v) for k, v in NETS_SIX.items()]
    else:
        members = []
        for w in [F(1), F(-1), F(2)]:
            for d in [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1),
                      F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2), F(3),
                      F(4), F(5), F(7)]:
                for nu in [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1),
                           F(3, 2), F(2)]:
                    nm = f"fam(w={w},d={d},nu={nu})"
                    members.append((nm, net_fam(w, d, nu)))
        members += [(k, v) for k, v in NETS_SIX.items()]

    t0 = time.time()
    nbad = 0
    for nm, net in members:
        mine = full_member(net)
        st = recs.get(nm)
        if st is None:
            print(f"?? {nm}: not in stored records")
            continue
        diffs = []
        for k in ("n_cells2", "n_cells1", "n_cells0", "Gamma_TTheta",
                  "Gamma_TAff", "S_Theta", "S_Aff", "stalk_census"):
            if mine[k] != st[k]:
                diffs.append((k, mine[k], st[k]))
        # M cross-check vs exp-018 frozen
        f18 = frozen18["family"].get(nm) or frozen18["six"].get(nm)
        if f18 is not None and str(mine["M"]) != f18["M"]:
            diffs.append(("M", str(mine["M"]), f18["M"]))
        if diffs:
            nbad += 1
            print(f"DIFF {nm}:")
            for k, a, b in diffs:
                print(f"    {k}: mine={a} stored={b}")
        else:
            print(f"OK {nm}: cells {mine['n_cells2']}/{mine['n_cells1']}/"
                  f"{mine['n_cells0']} M={mine['M']} "
                  f"GammaT={mine['Gamma_TTheta']} GammaA={mine['Gamma_TAff']} "
                  f"H=({mine['S_Theta']['H0']},{mine['S_Theta']['H1']},"
                  f"{mine['S_Theta']['H2']})")
    print(f"\n{len(members)} members, {nbad} diffs, {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
