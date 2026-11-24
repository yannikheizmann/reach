#!/usr/bin/env python3
# run_exp029.py — FE-P1 "Terminal-sheaf census + perturbation locality"
# EXECUTES knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md (frozen, commit
# 1f9acd1, 2026-11-19).  Executor: first hand (subagent path down; probes
# may be executed first-hand; two-hands at registration satisfied — the
# prereg was committed before this run).  All findings CANDIDATE pending
# the second hand (λ-unit queue).
#
# DATED IMPLEMENTATION PINS (recorded BEFORE the run; the frozen prereg
# text is intact — these pins operationalize §1–§7, they do not alter
# them; any deviation discovered mid-run = dated layer, never silent):
#   PIN-1  ε direction: δ → δ + ε (positive direction) for the off-wall
#          and on-wall perturbation runs.
#   PIN-2  On-wall family members (min distance d = 0 to the registered
#          δ-wall set): ε := 1/12 pinned (machine-verified invariance
#          classification; the run is a FROM-WALL crossing-style event
#          since any δ-move leaves the wall).
#   PIN-3  Crossing target: the nearest registered δ-wall; ties → the
#          LARGER wall value.  walls-in-open-interval recorded per
#          crossing run; the confinement clause of P-FE-2 is adjudicated
#          only on runs crossing exactly one wall with an off-wall
#          endpoint; multi-wall / on-wall-endpoint runs are recorded as
#          boundary artifacts of the pinned ε_cross := 2d formula.
#   PIN-4  Wall members among the six (prereg §5b): the anti-signed
#          species carriers per exp-016's census are D4 and D5.  The S5
#          instance itself (X3P, exp-016/claimA_X3P.py) is NOT in the
#          frozen §0 universe (408 family + six); recorded here because
#          prereg §5b's parenthetical names S5.  The flag organizes the
#          P-FE-1 adjudication only; the kill criterion is universe-wide.
#   PIN-5  Op-count constants, exp-018 §2.1 NET style (1 op per mul, 1
#          per add): per masked form at state s: 6·|s| + 1 ops; per cell
#          terminal term: 6 ops per contributing live row.
#   PIN-6  (i) "combinatorial entries" = frozen struct_key (exp-022
#          probe.py, verbatim import: dims1 + joint dims + FD set + FD
#          term-merge partition, coefficients ignored) + reps.build
#          pieces / wall count / table size / per_parent / n_cells +
#          cell key set (parent, combo).  Wall LINE coefficients and
#          term VALUES are arithmetic data (the (ii) downstream set),
#          never counted as (i).
#   PIN-7  Primary ε extraction (prereg §4): the registered δ-walls at
#          fixed (w, ν), read from exp-013's frozen class map (cell_of,
#          run_exp013.py, read from the file at implementation time):
#          δ ∈ {2|w|, −2|w|} always, plus δ = 2ν + 2|w| iff ν > 0 (the
#          CIIa/CIIb boundary; for ν ≤ 0 the frozen class map has no
#          such δ-wall).  The ν = 0 reader-sign wall is a ν-wall (not
#          crossed by a δ-move) but DOES define wall membership.
#          deep_path_data's box is the fixed registered [−2,2]²
#          (pilot-001 BOX), so these constants are the correct wall set
#          for the structure() comparison; reps.build uses the per-net
#          certified box which contains all arrangement structure by
#          construction — its δ-wall set is MEASURED in this run, not
#          assumed.
#   PIN-8  A δ-move never crosses the ν = 0 wall, so members with
#          ν = 0 but δ-distance d > 0 still get a δ-certified ε = d/2;
#          a combinatorial change under such an ε is a RECORDED FINDING
#          same as any certified off-wall violation.
#
# DATED LAYER 2026-11-19 (post-run-2 bug fix; run-2 raw output preserved
# as run2-output-CONF-BUG.txt + results-e029-run2-CONF-BUG.json).  The
# census / cohomology / G-FE-1..3 / compare_nets / ops halves of run 2
# are UNAFFECTED (BBOX usage grep before this fix: calibration print,
# joint_cons, and the dims1 confinement check only).  Nothing frozen was
# edited; the prereg text is intact.
#   BUG-1  BBOX had b = −2 on the two negated entries — ((−1,0),−2) and
#          ((0,−1),−2) mean x ≥ 2, not x ≥ −2 — so the "box" was the
#          single point (2,2), not [−2,2]².  Symptom chain: calibration
#          printed dim2d(box) = 0 (a POINT — missed at smoke time;
#          recurring-error class 9: a calibration that prints a value
#          without asserting the expected value); every region∩box was
#          empty, touches() returned False everywhere, and 289/296
#          clean crossings were flagged "NOT confined" (the 7 passes
#          were vacuous — skipped entries with no old joint).  Fix:
#          negated entries get b = +2 (pilot-001 box_constraints form:
#          (e_k, BOX[1]) and (−e_k, −BOX[0]) with BOX = (−2, 2)); the
#          calibration now ASSERTS DIM2D(BBOX) == 2.
#   FIX-2  Confinement adjacency strengthened to the faithful reading
#          of the prereg clause ("changes confined to cells adjacent to
#          the moved hyperplane's old AND new positions"): a changed
#          entry is adjacent if its OLD or NEW region touches the OLD
#          or NEW line position (4-way union).  Run-2 tested only the
#          OLD region, which spuriously flags region-entry/exit events
#          — a cell that first appears when the line enters the box has
#          an empty old region while its new region's boundary IS the
#          new line.  Both counts are recorded per run:
#          confinement_bad (union; the ADJUDICATED one, per this dated
#          layer) and confinement_bad_strict (old-only; reported for
#          transparency so no strict-only failure is hidden).

import json
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


EXP = "/Users/yannikheizmann/github/research/experiments"
reps = _load("reps", os.path.join(EXP, "exp-018-exact-rep-efficiency/reps.py"))
tropics = reps.tropics
e4 = reps.e4
e2b = reps.e2b
rp = reps.rp
e7 = _load("run_exp007", os.path.join(EXP, "exp-007-deep-frontier/run_exp007.py"))
e13 = _load("run_exp013", os.path.join(EXP, "exp-013-nu-family-phase-diagram/run_exp013.py"))
e15 = _load("run_exp015", os.path.join(EXP, "exp-015-admissible-sign-census/run_exp015.py"))
e16 = _load("run_exp016", os.path.join(EXP, "exp-016-fourth-mechanism-probe/run_exp016.py"))
e22probe = _load("probe_e22", os.path.join(EXP, "exp-022-general-unit-walls/probe.py"))
e28 = _load("run_fc1", os.path.join(EXP, "exp-028-hinge-expansions/run_fc1.py"))
rref_solve = e28.rref_solve
structure = e15.structure
struct_key = e22probe.struct_key          # frozen, verbatim import
net_wnu = e13.net_wnu
cell_of = e13.cell_of
EXPECTED_FD = e13.EXPECTED_FD
NETS = e16.NETS
DIM2D = e4.dim2d
deep_path_data = e7.deep_path_data

BBOX = [(tuple([F(1), F(0)]), F(2)), (tuple([F(-1), F(0)]), F(2)),
        (tuple([F(0), F(1)]), F(2)), (tuple([F(0), F(-1)]), F(2))]
# BUG-1 fix (dated layer 2026-11-19): negated entries are x_k >= -2,
# i.e. -x_k <= +2 (pilot-001 box_constraints form). Run 2 had F(-2)
# here, making the "box" the single point (2,2).


def log(msg):
    print(msg, flush=True)


# =========================================================== geometry ====

def satisfies(cons, p):
    for (a1, a2), b in cons:
        if a1 * p[0] + a2 * p[1] > b:
            return False
    return True


def canon_line(l1, l2, l3):
    if l1 < 0 or (l1 == 0 and l2 < 0):
        return (-l1, -l2, -l3)
    return (l1, l2, l3)


def prim_line(l1, l2, l3):
    """Primitive-form canonical line: unique representative per
    GEOMETRIC line (scale AND sign normalized: first nonzero of
    (l1, l2) becomes 1).  Needed because the same geometric facet
    arises from constraint entries with proportional coefficient
    vectors (e.g. parent u2-cons (0,-1)<=0 vs z1-combo cons (0,-2)<=0
    for z1 = 2*x2) — sign-only canonicalization split identical
    segments into distinct 1-cells (caught by G-FE-1 on the first
    census member, 2026-11-19)."""
    if l1 != 0:
        return (F(1), l2 / l1, l3 / l1)
    assert l2 != 0, "prim_line on a non-line"
    return (F(0), F(1), l3 / l2)


def corners_of_cell(cons):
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
    return sorted(pts)


def cross3(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def ccw_order(pts):
    """CCW order of a convex cell's corner set (all corners extreme)."""
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return list(pts)

    def build(seq):
        h = []
        for p in seq:
            while len(h) >= 2 and cross3(h[-2], h[-1], p) <= 0:
                h.pop()
            h.append(p)
        return h

    lower = build(pts)
    upper = build(list(reversed(pts)))
    hull = lower[:-1] + upper[:-1]
    area = F(0)
    for i in range(len(hull)):
        x1, y1 = hull[i]
        x2, y2 = hull[(i + 1) % len(hull)]
        area += x1 * y2 - x2 * y1
    if area < 0:
        hull.reverse()
    return hull


def touches(cons, line):
    """True iff cons ∩ {l1 x + l2 y + l3 = 0} is nonempty (box-bounded)."""
    l1, l2, l3 = line
    if (l1, l2) == (0, 0):
        return False
    eq = [((l1, l2), -l3), ((-l1, -l2), l3)]
    return DIM2D(list(cons) + eq) is not None


def _strictly_between(v, p, q):
    if p[0] != q[0]:
        return p[0] < v[0] < q[0] or q[0] < v[0] < p[0]
    return p[1] < v[1] < q[1] or q[1] < v[1] < p[1]


def _tparam(v, fwd):
    p, q = fwd
    if q[0] != p[0]:
        return (v[0] - p[0]) / (q[0] - p[0])
    return (v[1] - p[1]) / (q[1] - p[1])


# ======================================================= complex build ===

def enumerate_cells(net):
    """reps.build's cell loop, verbatim semantics (same imported
    functions; build() itself does not return the cells)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells2 = []
    per_parent = {}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if DIM2D(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        dist = reps.distinct_live_forms(forms, live)
        per_parent[s] = (len(dist), len(cL))
        for c in cL:
            cells2.append({"s": s, "combo": c["combo"], "cons": c["cons"],
                           "term": c["term"], "idx": len(cells2)})
    return cells2, per_parent, M


def build_complex(net):
    """FD-cell complex per prereg §1: 2-cells = reps.build's live FD
    cells; 1-cells = facets, split at all 0-cells on their relative
    interior (T-junction regularity); 0-cells = corners, identified by
    exact coordinates."""
    cells2, per_parent, M = enumerate_cells(net)
    n_cells = len(cells2)

    for c in cells2:
        c["corners"] = corners_of_cell(c["cons"])
        assert len(c["corners"]) >= 3, \
            f"cell {c['idx']} has {len(c['corners'])} corners"

    vert_id = {}
    for c in cells2:
        for p in c["corners"]:
            if p not in vert_id:
                vert_id[p] = len(vert_id)
    n_verts = len(vert_id)
    vert_list = [None] * n_verts
    for p, i in vert_id.items():
        vert_list[i] = p

    edge_key_id = {}
    edge_ends = {}          # eid -> (tail vid, head vid), lex direction
    edge_pts = {}           # eid -> (lo point, hi point)
    edge_cells = defaultdict(set)
    cell_edges = defaultdict(dict)   # cid -> {eid: (ccw_from, ccw_to)}
    split_events = 0
    degenerate_facets = 0
    for c in cells2:
        cons = c["cons"]
        ccw = ccw_order(c["corners"])
        pos = {p: i for i, p in enumerate(ccw)}
        n_ccw = len(ccw)
        for k, ((a1, a2), b) in enumerate(cons):
            if (a1, a2) == (0, 0):
                continue
            fcons = list(cons) + [((-a1, -a2), -b)]
            d = DIM2D(fcons)
            if d != 1:
                continue
            pts = set()
            for j, ((c1, c2), cb) in enumerate(cons):
                if j == k or (c1, c2) == (0, 0):
                    continue
                det = a1 * c2 - a2 * c1
                if det == 0:
                    continue
                x = (b * c2 - a2 * cb) / det
                y = (a1 * cb - b * c1) / det
                if satisfies(fcons, (x, y)):
                    pts.add((x, y))
            if len(pts) != 2:
                degenerate_facets += 1
                continue
            p, q = sorted(pts)
            ip, iq = pos[p], pos[q]
            if iq == (ip + 1) % n_ccw:
                fwd = (p, q)
            elif ip == (iq + 1) % n_ccw:
                fwd = (q, p)
            else:
                raise AssertionError(
                    f"facet endpoints not CCW-adjacent in cell {c['idx']}")
            on_line = [v for v in vert_id
                       if v not in (p, q) and a1 * v[0] + a2 * v[1] == b
                       and _strictly_between(v, p, q)]
            chain = [fwd[0]] + \
                sorted(on_line, key=lambda v: _tparam(v, fwd)) + [fwd[1]]
            if len(chain) > 2:
                split_events += 1
            for t in range(len(chain) - 1):
                x0, x1 = chain[t], chain[t + 1]
                if x0 > x1:
                    lo, hi = x1, x0
                else:
                    lo, hi = x0, x1
                key = (prim_line(a1, a2, -b), (lo, hi))
                if key not in edge_key_id:
                    edge_key_id[key] = len(edge_key_id)
                    edge_ends[edge_key_id[key]] = (vert_id[lo],
                                                   vert_id[hi])
                    edge_pts[edge_key_id[key]] = (lo, hi)
                eid = edge_key_id[key]
                edge_cells[eid].add(c["idx"])
                # CCW direction along this child segment
                cell_edges[c["idx"]][eid] = (chain[t], chain[t + 1])
    n_edges = len(edge_key_id)

    vert_edges = defaultdict(list)
    for eid, (lo, hi) in edge_ends.items():
        vert_edges[lo].append(eid)
        vert_edges[hi].append(eid)

    for c in cells2:
        c["closure_verts"] = sorted(
            vert_id[v] for v in vert_id if satisfies(c["cons"], v))

    edge_cells_list = {e: sorted(edge_cells[e]) for e in range(n_edges)}
    n_irregular = sum(1 for e in range(n_edges)
                      if len(edge_cells_list[e]) not in (1, 2))

    return {
        "cells2": cells2, "n_cells": n_cells, "n_edges": n_edges,
        "n_verts": n_verts, "vert_id": vert_id, "vert_list": vert_list,
        "edge_ends": edge_ends, "edge_pts": edge_pts,
        "edge_cells": edge_cells_list,
        "cell_edges": {k: dict(v) for k, v in cell_edges.items()},
        "vert_edges": dict(vert_edges),
        "per_parent": per_parent, "M": M, "split_events": split_events,
        "degenerate_facets": degenerate_facets,
        "n_irregular_edges": n_irregular,
    }


# ==================================================== sheaves (§2) =======

def ambient(t_term):
    (t0, t1), tb = t_term
    return (t0, t1, tb)


def in_span(vecs, target):
    if not vecs:
        return False
    M = [[vecs[j][i] for j in range(len(vecs))] for i in range(3)]
    x, _ = rref_solve(M, list(target))
    return x is not None


def restrict_matrix(B_tau, B_sigma, I_sigma):
    """R (d_sigma x d_tau): columns = coordinates of the restricted
    class r(b) in B_sigma (r = ambient class reduction mod I_sigma)."""
    ds, dt = len(B_sigma), len(B_tau)
    R = [[F(0)] * dt for _ in range(ds)]
    if dt == 0:
        return R
    cols = list(B_sigma) + list(I_sigma)
    M = [[cols[j][i] for j in range(len(cols))] for i in range(3)]
    for i, b in enumerate(B_tau):
        x, _ = rref_solve(M, list(b))
        assert x is not None, "restriction inconsistent (stalk mismatch)"
        for j in range(ds):
            R[j][i] = x[j]
    return R


def stalk_basis(gens, I_sigma):
    B = []
    cur = list(I_sigma)
    for t in gens:
        if t == (0, 0, 0):
            continue
        if not in_span(cur, t):
            B.append(t)
            cur.append(t)
    return B


def rank_of(rows, ncols):
    if not rows or ncols == 0:
        return 0
    _, piv = rref_solve([list(r) for r in rows], [F(0)] * len(rows))
    return len(piv)


def sheaf_census(cx):
    """§2 objects + §3 computables for ONE net's complex."""
    cells2 = cx["cells2"]
    terms = {c["idx"]: ambient(c["term"]) for c in cells2}
    n_e, n_v = cx["n_edges"], cx["n_verts"]
    vert_list = cx["vert_list"]

    # ---- signed incidence (prereg §1 pins)
    ve = {}
    for eid, (lo, hi) in cx["edge_ends"].items():
        ve[(lo, eid)] = -1
        ve[(hi, eid)] = 1
    ec = {}
    for cid, emap in cx["cell_edges"].items():
        for eid, (f0, f1) in emap.items():
            ec[(eid, cid)] = 1 if f0 < f1 else -1

    # ---- G-FE-1: sum_g [sigma:gamma][gamma:tau] = 0
    gfe1_bad = []
    for c in cells2:
        cid = c["idx"]
        eids = set(cx["cell_edges"][cid])
        for v in c["closure_verts"]:
            s = F(0)
            for eid in eids:
                if (v, eid) in ve and (eid, cid) in ec:
                    s += ve[(v, eid)] * ec[(eid, cid)]
            if s != 0:
                gfe1_bad.append((cid, v, str(s)))
    assert not gfe1_bad, f"G-FE-1 FAILED: {gfe1_bad[:5]}"

    # ---- ideals
    def I_of_vertex(vid):
        p = vert_list[vid]
        return [(1, 0, -p[0]), (0, 1, -p[1])]

    edge_ell = {}
    for eid, (lo, hi) in cx["edge_pts"].items():
        (x1, y1), (x2, y2) = lo, hi
        edge_ell[eid] = (y1 - y2, x2 - x1, x1 * y2 - x2 * y1)

    # ---- T_Theta stalk bases (function cosheaf)
    B2 = {c["idx"]: stalk_basis([terms[c["idx"]]], []) for c in cells2}
    B1 = {}
    for eid in range(n_e):
        gens = [terms[cid] for cid in cx["edge_cells"][eid]]
        B1[eid] = stalk_basis(gens, [edge_ell[eid]])
    B0 = {}
    for vid in range(n_v):
        gens = [terms[c["idx"]] for c in cells2
                if vid in c["closure_verts"]]
        B0[vid] = stalk_basis(gens, I_of_vertex(vid))

    # ---- Aff stalk bases (control)
    std = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    BA2 = {c["idx"]: list(std) for c in cells2}
    BA1 = {eid: stalk_basis(std, [edge_ell[eid]]) for eid in range(n_e)}
    BA0 = {vid: stalk_basis(std, I_of_vertex(vid)) for vid in range(n_v)}

    def cohomology(Bv, Be, Bc):
        """cited recipe verbatim: C^k = direct sum of dual stalks;
        (d^k x)_tau = sum_[sigma:tau] S_{sigma<tau}(x_sigma)."""
        dv = {v: len(Bv[v]) for v in Bv}
        de = {e: len(Be[e]) for e in Be}
        dc = {c: len(Bc[c]) for c in Bc}
        col_v, tot = {}, 0
        for v in sorted(Bv):
            col_v[v] = tot
            tot += dv[v]
        col_e, tot_e = {}, 0
        for e in sorted(Be):
            col_e[e] = tot_e
            tot_e += de[e]
        col_c, tot_c = {}, 0
        for c in sorted(Bc):
            col_c[c] = tot_c
            tot_c += dc[c]
        ncols0, nrows0 = sum(dv.values()), sum(de.values())
        ncols1, nrows1 = sum(de.values()), sum(dc.values())
        d0 = [[F(0)] * ncols0 for _ in range(nrows0)]
        for eid in range(n_e):
            lo, hi = cx["edge_ends"][eid]
            for v, sgn in ((lo, -1), (hi, 1)):
                if dv[v] == 0 or de[eid] == 0:
                    continue
                R = restrict_matrix(Be[eid], Bv[v], I_of_vertex(v))
                for i in range(de[eid]):
                    for j in range(dv[v]):
                        d0[col_e[eid] + i][col_v[v] + j] += sgn * R[j][i]
        d1 = [[F(0)] * ncols1 for _ in range(nrows1)]
        for c in cells2:
            cid = c["idx"]
            for eid in cx["cell_edges"][cid]:
                if de[eid] == 0 or dc[cid] == 0:
                    continue
                R = restrict_matrix(Bc[cid], Be[eid], [edge_ell[eid]])
                sgn = ec[(eid, cid)]
                for i in range(dc[cid]):
                    for j in range(de[eid]):
                        d1[col_c[cid] + i][col_e[eid] + j] += sgn * R[j][i]
        r0 = rank_of(d0, ncols0)
        r1 = rank_of(d1, ncols1)
        return {"H0": ncols0 - r0, "H1": (ncols1 - r1) - r0,
                "H2": nrows1 - r1, "dimC0": ncols0, "dimC1": ncols1,
                "dimC2": nrows1, "rank_d0": r0, "rank_d1": r1}

    S_Theta = cohomology(B0, B1, B2)
    S_Aff = cohomology(BA0, BA1, BA2)

    # ---- Gamma(T_Theta): direct matching space over 2-cell stalks
    def gamma_TTheta():
        var_of, nvars = {}, 0
        for c in cells2:
            if B2[c["idx"]]:
                var_of[c["idx"]] = nvars
                nvars += 1
        rows = []
        for eid in range(n_e):
            inc = cx["edge_cells"][eid]
            if len(inc) != 2:
                continue                     # boundary: imposes nothing
            ell = edge_ell[eid]
            wvec = {}
            for k, cid in enumerate(inc):
                if cid not in var_of:
                    continue
                sgn = 1 if k == 0 else -1
                t = terms[cid]
                w = [sgn * t[0], sgn * t[1], sgn * t[2]]
                wvec[var_of[cid]] = w
            if not wvec:
                continue
            for r in range(3):
                i1, i2 = (r + 1) % 3, (r + 2) % 3
                row = [F(0)] * nvars
                for var, w in wvec.items():
                    row[var] = w[i1] * ell[i2] - w[i2] * ell[i1]
                rows.append(row)
        return nvars - rank_of(rows, nvars)

    # ---- Gamma(T_Aff): all-affine control matching space
    def gamma_TAff():
        nvars = 3 * len(cells2)
        rows = []
        for eid in range(n_e):
            inc = cx["edge_cells"][eid]
            if len(inc) != 2:
                continue
            ell = edge_ell[eid]
            for r in range(3):
                i1, i2 = (r + 1) % 3, (r + 2) % 3
                row = [F(0)] * nvars
                for k, cid in enumerate(inc):
                    sgn = 1 if k == 0 else -1
                    base = 3 * cid
                    row[base + i1] += sgn * ell[i2]
                    row[base + i2] -= sgn * ell[i1]
                rows.append(row)
        return nvars - rank_of(rows, nvars)

    stalk_census = {
        "cell_stalks": {str(k): sum(1 for c in cells2
                                    if len(B2[c["idx"]]) == k)
                        for k in range(3)},
        "edge_dims": {str(k): sum(1 for e in range(n_e)
                                   if len(B1[e]) == k) for k in range(4)},
        "vert_dims": {str(k): sum(1 for v in range(n_v)
                                   if len(B0[v]) == k) for k in range(4)},
    }
    return {
        "S_Theta": S_Theta, "S_Aff": S_Aff,
        "Gamma_TTheta": gamma_TTheta(), "Gamma_TAff": gamma_TAff(),
        "stalk_census": stalk_census,
    }


# ============================================ perturbation half (§4) ====

def joint_cons(net, s, t, pd):
    """deep_path_data's joint cons, mirrored verbatim (lines 58–67 of
    run_exp007.py; fixed [−2,2]² box)."""
    key1 = pd["key1"]
    levels = pd["levels"]
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))
    cons1 = e2b.unit_cons_from_state(sigma1, s) + BBOX
    if (key1, s) not in levels[0]["trans"]:
        return None
    k2 = levels[0]["trans"][(key1, s)]
    sig2 = levels[1]["sigmas"][k2]
    if (k2, t) not in levels[1]["trans"]:
        return None
    return cons1 + e2b.unit_cons_from_state(sig2, t)


def compare_nets(netA, netB, repA=None, stA=None):
    """(i) combinatorial, (ii) arithmetic, (iii) op accounting."""
    if stA is None:
        stA = structure(netA)
    stB = structure(netB)
    skA, skB = struct_key(stA), struct_key(stB)
    combinatorial = {}
    combinatorial["struct_key_equal"] = (skA == skB)
    changed_dims1 = [(str(s), stA["dims1"][s], stB["dims1"][s])
                     for s in stA["dims1"]
                     if stA["dims1"][s] != stB["dims1"][s]]
    changed_paths = [(str(s), str(t), stA["paths"][(s, t)],
                      stB["paths"].get((s, t)))
                     for (s, t) in stA["paths"]
                     if stA["paths"][(s, t)] != stB["paths"].get((s, t))]
    combinatorial["changed_dims1"] = changed_dims1
    combinatorial["changed_paths"] = changed_paths
    combinatorial["fd_changed"] = (stA["fd"] != stB["fd"])

    if repA is None:
        repA = reps.build(netA)
    repB = reps.build(netB)
    rA, rB = repA["region"], repB["region"]
    combinatorial["pieces"] = (rA["pieces"], rB["pieces"])
    combinatorial["wall_count"] = (len(rA["walls"]), len(rB["walls"]))
    combinatorial["table_size"] = (len(rA["table"]), len(rB["table"]))
    combinatorial["per_parent_equal"] = (
        repA["cells_rep"]["per_parent"] == repB["cells_rep"]["per_parent"])
    combinatorial["n_cells"] = (repA["n_cells"], repB["n_cells"])
    combinatorial["M"] = (str(repA["M"]), str(repB["M"]))

    cellsA, _, _ = enumerate_cells(netA)
    cellsB, _, _ = enumerate_cells(netB)
    mapA = {(c["s"], c["combo"]): c["term"] for c in cellsA}
    mapB = {(c["s"], c["combo"]): c["term"] for c in cellsB}
    combinatorial["cell_keys_equal"] = (mapA.keys() == mapB.keys())
    changed_cell_terms = [k for k in mapA.keys() & mapB.keys()
                          if mapA[k] != mapB[k]]

    i_empty = (combinatorial["struct_key_equal"]
               and not changed_dims1 and not changed_paths
               and not combinatorial["fd_changed"]
               and rA["pieces"] == rB["pieces"]
               and len(rA["walls"]) == len(rB["walls"])
               and len(rA["table"]) == len(rB["table"])
               and combinatorial["per_parent_equal"]
               and repA["n_cells"] == repB["n_cells"]
               and combinatorial["cell_keys_equal"])

    # (ii) arithmetic: changed structure terms + moved wall lines
    changed_terms = [(str(s), str(t)) for (s, t) in stA["terms"]
                     if stB["terms"].get((s, t)) != stA["terms"][(s, t)]]
    wall_lines_moved = [w for w in rA["walls"] if w not in rB["walls"]]

    # (iii) op accounting: form level + term level + dim2d calls
    fA = tropics.masked_forms_direct(netA)
    fB = tropics.masked_forms_direct(netB)
    n2 = netA.sizes[2]
    liveA = [j for j in range(n2) if tropics.net_outw(netA)[j] != 0]
    liveB = [j for j in range(n2) if tropics.net_outw(netB)[j] != 0]
    assert liveA == liveB
    changed_forms = []
    full_cost = 0
    incr_cost = 0
    for s in sorted(fA.keys()):
        popc = sum(1 for x in s if x == 1)
        for j in liveA:
            full_cost += 6 * popc + 1
            if fA[s][j] != fB[s][j]:
                changed_forms.append((s, j))
                incr_cost += 6 * popc + 1

    return {
        "combinatorial": combinatorial, "i_empty": i_empty,
        "ii": {"changed_structure_terms": changed_terms,
               "wall_lines_moved": [list(w) for w in wall_lines_moved],
               "changed_cell_terms": len(changed_cell_terms)},
        "iii": {"changed_forms": len(changed_forms),
                "all_forms": len(fA) * len(liveA),
                "form_ops_incremental": incr_cost,
                "form_ops_full": full_cost,
                "dim2d_full": repB["dim2d_calls"],
                "dim2d_incremental": 0 if i_empty else None},
        "repB": repB, "stB": stB,
    }


def parse_bits(sd):
    return tuple(int(c) for c in sd.strip("()").split(","))


# ==================================================== census member =====

def census_member(net, name):
    rep = reps.build(net)                     # frozen build (G-FE-2 source)
    cx = build_complex(net)
    assert cx["n_cells"] == rep["n_cells"], \
        f"{name}: n_cells {cx['n_cells']} != build {rep['n_cells']}"
    assert cx["per_parent"] == rep["cells_rep"]["per_parent"], \
        f"{name}: per_parent mismatch"
    assert cx["n_irregular_edges"] == 0, f"{name}: irregular edges"
    sheaf = sheaf_census(cx)
    return rep, cx, sheaf


def main():
    t0 = time.time()
    log("=" * 72)
    log("FE-P1 RUN — exp-029-terminal-sheaf-census")
    log("prereg: knowledge/frontiers/FE/PREREGISTRATION-FE-P1.md (1f9acd1)")
    log("pins: PIN-1..PIN-8 in this file's header (dated, pre-run)")
    log("=" * 72)

    # ---- calibration smoke
    x, piv = rref_solve([[F(1), F(2)], [F(3), F(4)]], [F(5), F(11)])
    assert x == [F(1), F(2)], f"rref_solve calibration failed: {x}"
    # BUG-1 lesson (dated layer 2026-11-19): run 2 PRINTED dim2d(BBOX)
    # without asserting the expected value and the printed 0 (a point,
    # not the 2-D box) was missed. Calibrations assert expected values.
    assert DIM2D(BBOX) == 2, \
        f"dim2d calibration failed: box dim {DIM2D(BBOX)} != 2"
    log("CALIBRATION rref_solve OK; dim2d(box) = 2 (asserted)")

    frozen18 = json.load(open(os.path.join(
        EXP, "exp-018-exact-rep-efficiency/results/results.json")))

    WS, DS, NUS = e13.WS, e13.DS, e13.NUS

    records = []
    gfe2_fails = []
    gfe3_fails = []
    findings = []
    n_onwall = 0
    n_onwall_delta0 = 0

    # ================= FAMILY =================
    log("\n--- FAMILY census (408) ---")
    fi = 0
    for w in WS:
        for d in DS:
            for nu in NUS:
                fi += 1
                name = f"fam(w={w},d={d},nu={nu})"
                net = net_wnu(w, d, nu)
                rep, cx, sheaf = census_member(net, name)
                st = structure(net)
                cls = cell_of(w, d, nu)

                # G-FE-2: frozen-table match
                fr = frozen18["family"][name]
                gfe2 = []
                if cls != fr["class"]:
                    gfe2.append(f"class {cls} != {fr['class']}")
                if set(st["fd"]) != set(EXPECTED_FD[cls]):
                    gfe2.append(f"fd != EXPECTED_FD[{cls}]")
                if str(rep["M"]) != fr["M"]:
                    gfe2.append(f"M {rep['M']} != {fr['M']}")
                if rep["cells_rep"]["sum_k"] != fr["sum_k"]:
                    gfe2.append("sum_k")
                if rep["cells_rep"]["sum_c"] != fr["sum_c"]:
                    gfe2.append("sum_c")
                if rep["dim2d_calls"] != fr["dim2d_calls"]:
                    gfe2.append(f"dim2d_calls {rep['dim2d_calls']} "
                                f"!= {fr['dim2d_calls']}")
                if gfe2:
                    gfe2_fails.append((name, gfe2))
                    log(f"G-FE-2 FAIL {name}: {gfe2}")

                # wall classification (PIN-7)
                W2v = 2 * abs(w)
                wall_set = {W2v, -W2v}
                if nu > 0:
                    wall_set.add(2 * nu + W2v)
                on_wall = (nu == 0) or (d in wall_set)
                if on_wall:
                    n_onwall += 1
                dmin = min(abs(d - x) for x in wall_set)
                if dmin == 0:
                    eps = F(1, 12)
                    if on_wall:
                        n_onwall_delta0 += 1
                else:
                    eps = dmin / 2

                # G-FE-3 hand-pin: Gamma(T_Theta) = 1
                if sheaf["Gamma_TTheta"] != 1:
                    gfe3_fails.append((name, sheaf["Gamma_TTheta"]))

                rec = {
                    "member": name, "class": cls,
                    "on_wall": on_wall, "nu_wall": (nu == 0),
                    "delta_on_wall": (dmin == 0),
                    "wall_set": [str(x) for x in sorted(wall_set)],
                    "d_min": str(dmin), "eps": str(eps),
                    "n_cells2": cx["n_cells"], "n_cells1": cx["n_edges"],
                    "n_cells0": cx["n_verts"],
                    "split_events": cx["split_events"],
                    "degenerate_facets": cx["degenerate_facets"],
                    "Gamma_TTheta": sheaf["Gamma_TTheta"],
                    "Gamma_TAff": sheaf["Gamma_TAff"],
                    "S_Theta": sheaf["S_Theta"],
                    "S_Aff": sheaf["S_Aff"],
                    "stalk_census": sheaf["stalk_census"],
                }

                # ---- eps run (PIN-1, PIN-2, PIN-8)
                net_eps = net_wnu(w, d + eps, nu)
                cmp1 = compare_nets(net, net_eps, repA=rep, stA=st)
                p1 = {
                    "kind": ("from-wall" if dmin == 0
                             else ("nu-wall-member" if nu == 0
                                   else "off-wall")),
                    "eps": str(eps), "delta_to": str(d + eps),
                    "i_empty": cmp1["i_empty"],
                    "comb": cmp1["combinatorial"],
                    "ii": cmp1["ii"], "iii": cmp1["iii"],
                    "class_after": cell_of(w, d + eps, nu),
                }
                if not cmp1["i_empty"] and dmin > 0:
                    findings.append(
                        f"{name}: certified eps={eps} (d={dmin}) produced "
                        f"combinatorial change — walls finer than the "
                        f"registered set (RECORDED FINDING)")
                rec["pert_eps"] = p1

                # ---- crossing variant (dmin > 0 only, PIN-3)
                if dmin > 0:
                    xs = [x for x in wall_set if abs(d - x) == dmin]
                    xstar = max(xs)
                    sgn = 1 if xstar > d else -1
                    dcross = d + sgn * 2 * dmin
                    in_int = sorted(
                        x for x in wall_set
                        if (d < x < dcross or dcross < x < d))
                    endpoint_on_wall = dcross in wall_set
                    net_x = net_wnu(w, dcross, nu)
                    cmp2 = compare_nets(net, net_x, repA=rep, stA=st)
                    cls_before = cell_of(w, d, nu)
                    cls_after = cell_of(w, dcross, nu)
                    old_line = (w, F(0), d)
                    new_line = (w, F(0), dcross)
                    pd = deep_path_data(net)
                    pd_x = deep_path_data(net_x)
                    conf_bad, conf_bad_strict = [], []

                    def _adjacent(old_cons, new_cons):
                        # FIX-2 (dated layer 2026-11-19): union
                        # adjacency — old OR new region touches old OR
                        # new line position (the adjudicated reading).
                        for cons in (old_cons, new_cons):
                            if cons and (touches(cons, old_line)
                                         or touches(cons, new_line)):
                                return True
                        return False

                    def _strict_adjacent(old_cons):
                        # run-2 reading (old region only); recorded but
                        # never adjudicated.
                        return bool(old_cons) and (
                            touches(old_cons, old_line)
                            or touches(old_cons, new_line))

                    for (sd, da, db) in \
                            cmp2["combinatorial"]["changed_dims1"]:
                        s = parse_bits(sd)
                        old_c = e2b.unit_cons_from_state(
                            tropics.net_sigma1(net), s) + BBOX
                        new_c = e2b.unit_cons_from_state(
                            tropics.net_sigma1(net_x), s) + BBOX
                        if not _adjacent(old_c, new_c):
                            conf_bad.append(["dims1", sd])
                        if not _strict_adjacent(old_c):
                            conf_bad_strict.append(["dims1", sd])
                    for (sd, td, da, db) in \
                            cmp2["combinatorial"]["changed_paths"]:
                        s, t = parse_bits(sd), parse_bits(td)
                        jold = joint_cons(net, s, t, pd)
                        jnew = joint_cons(net_x, s, t, pd_x)
                        if jold is None and jnew is None:
                            continue
                        if not _adjacent(jold, jnew):
                            conf_bad.append(["path", sd, td])
                        if not _strict_adjacent(jold):
                            conf_bad_strict.append(["path", sd, td])
                    if cmp2["combinatorial"]["fd_changed"]:
                        for (s, t) in set(st["fd"]) ^ cmp2["stB"]["fd"]:
                            jold = joint_cons(net, s, t, pd)
                            jnew = joint_cons(net_x, s, t, pd_x)
                            if jold is None and jnew is None:
                                continue
                            if not _adjacent(jold, jnew):
                                conf_bad.append(["fd", str(s), str(t)])
                            if not _strict_adjacent(jold):
                                conf_bad_strict.append(
                                    ["fd", str(s), str(t)])
                    rec["pert_cross"] = {
                        "delta_to": str(dcross),
                        "walls_in_interval": [str(x) for x in in_int],
                        "endpoint_on_wall": endpoint_on_wall,
                        "i_empty": cmp2["i_empty"],
                        "class_before": cls_before,
                        "class_after": cls_after,
                        "class_changed": cls_before != cls_after,
                        "confinement_bad": conf_bad,
                        "confinement_bad_strict": conf_bad_strict,
                    }
                    if cls_before == cls_after:
                        findings.append(
                            f"{name}: crossing run did not change the "
                            f"registered class (RECORDED FINDING)")
                    if conf_bad and len(in_int) == 1 \
                            and not endpoint_on_wall:
                        findings.append(
                            f"{name}: crossing changes NOT confined to "
                            f"moved-line-adjacent entries "
                            f"{conf_bad[:3]} (RECORDED FINDING)")

                records.append(rec)
                if fi % 50 == 0:
                    log(f"  ... {fi} family members done "
                        f"({time.time()-t0:.0f}s)")

    # ================= SIX =================
    log("\n--- SIX census (D1, D1p, D2, D3, D4, D5) ---")
    for nm, net in NETS.items():
        rep, cx, sheaf = census_member(net, nm)
        fr = frozen18["six"][nm]
        gfe2 = []
        if rep["region"]["pieces"] != fr["pieces"]:
            gfe2.append("pieces")
        if [[str(x) for x in wl] for wl in rep["region"]["walls"]] \
                != fr["walls"]:
            gfe2.append("walls")
        if str(rep["M"]) != fr["M"]:
            gfe2.append("M")
        st = structure(net)
        if st["fd"] != e16.STS[nm]["fd"]:
            gfe2.append("fd-vs-exp016")
        if gfe2:
            gfe2_fails.append((nm, gfe2))
            log(f"G-FE-2 FAIL {nm}: {gfe2}")
        if sheaf["Gamma_TTheta"] != 1:
            gfe3_fails.append((nm, sheaf["Gamma_TTheta"]))
        rec = {
            "member": nm, "on_wall": nm in ("D4", "D5"),   # PIN-4
            "n_cells2": cx["n_cells"], "n_cells1": cx["n_edges"],
            "n_cells0": cx["n_verts"],
            "split_events": cx["split_events"],
            "degenerate_facets": cx["degenerate_facets"],
            "Gamma_TTheta": sheaf["Gamma_TTheta"],
            "Gamma_TAff": sheaf["Gamma_TAff"],
            "S_Theta": sheaf["S_Theta"], "S_Aff": sheaf["S_Aff"],
            "stalk_census": sheaf["stalk_census"],
        }
        for tag, sgn in (("plus", 1), ("minus", -1)):
            eps = F(1, 12) * sgn
            b1 = net.layers[0][1]
            net_p = rp.Net(list(net.sizes), [
                (list(net.layers[0][0]), [b1[0] + eps, b1[1]]),
                net.layers[1], net.layers[2]])
            cmp1 = compare_nets(net, net_p, repA=rep, stA=st)
            rec[f"pert_{tag}"] = {
                "eps": str(eps), "i_empty": cmp1["i_empty"],
                "comb": cmp1["combinatorial"],
                "ii": cmp1["ii"], "iii": cmp1["iii"],
            }
            if not cmp1["i_empty"]:
                findings.append(
                    f"{nm}: eps={eps} on b1[0] produced a combinatorial "
                    f"change (no distance certificate claimed; recorded)")
        records.append(rec)
        log(f"  {nm}: cells {cx['n_cells']}/{cx['n_edges']}/"
            f"{cx['n_verts']}  Gamma_T={sheaf['Gamma_TTheta']} "
            f"H1={sheaf['S_Theta']['H1']}")

    # ================= ADJUDICATION =================
    log("\n" + "=" * 72)
    log("ADJUDICATION (pre-registered criteria)")
    log("=" * 72)
    fam = [r for r in records if r["member"].startswith("fam(")]
    six = [r for r in records if not r["member"].startswith("fam(")]

    gT = [r["Gamma_TTheta"] for r in records]
    log(f"G-FE-3 Gamma(T_Theta) distribution: "
        f"{ {k: gT.count(k) for k in sorted(set(gT))} } "
        f"(hand-pin: 1 for all 414)")
    if gfe3_fails:
        log(f"G-FE-3 DEVIATIONS: {gfe3_fails[:10]}")
    gA = sorted(set(r["Gamma_TAff"] for r in records))
    log(f"Gamma(T_Aff) values observed: {gA}")
    log("  NOTE: a naive 'Gamma(T_Aff) = 3' derivation (global affine "
        "functions) was RETRACTED at smoke time — the gluing space "
        "admits per-cell line-form jumps across interior faces "
        "(hand-verified: 3 + #interior edges - cycle-closure rank). "
        "The prereg pinned no Gamma(T_Aff) value; machine values stand.")
    for key, lbl in (("H1", "H1(X;S_Theta)"), ("H0", "H0(X;S_Theta)"),
                     ("H2", "H2(X;S_Theta)")):
        vals = [r["S_Theta"][key] for r in records]
        log(f"{lbl} distribution: "
            f"{ {k: vals.count(k) for k in sorted(set(vals))} }")
    for key, lbl in (("H1", "H1(X;S_Aff)"), ("H0", "H0(X;S_Aff)")):
        vals = [r["S_Aff"][key] for r in records]
        log(f"{lbl} distribution: "
            f"{ {k: vals.count(k) for k in sorted(set(vals))} }")

    onwall = [r for r in fam if r["on_wall"]]
    log(f"family wall members: {len(onwall)} / {len(fam)} "
        f"(of which delta-on-wall: {n_onwall_delta0})")
    cert = [r for r in fam if r["d_min"] != "0"]
    bad_cert = [r["member"] for r in cert
                if not r["pert_eps"]["i_empty"]]
    log(f"P-FE-2 certified-eps runs (d>0): {len(cert)}; "
        f"(i) != empty: {len(bad_cert)} {bad_cert[:10]}")
    from_wall = [r for r in fam if r["delta_on_wall"]]
    fw_invar = sum(1 for r in from_wall if r["pert_eps"]["i_empty"])
    log(f"P-FE-2 from-wall runs (d=0): {len(from_wall)}; "
        f"machine-invariant: {fw_invar}")
    ratios = []
    for r in cert:
        iii = r["pert_eps"]["iii"]
        if iii["form_ops_incremental"] > 0:
            ratios.append(iii["form_ops_full"]
                          / iii["form_ops_incremental"])
    if ratios:
        ratios.sort()
        log(f"P-FE-2 incremental/full form-ops factor: "
            f"min {ratios[0]}, median {ratios[len(ratios)//2]}, "
            f"max {ratios[-1]}")
    cross = [r for r in fam if "pert_cross" in r]
    clean = [r for r in cross
             if len(r["pert_cross"]["walls_in_interval"]) == 1
             and not r["pert_cross"]["endpoint_on_wall"]]
    conf_ok = sum(1 for r in clean
                  if not r["pert_cross"]["confinement_bad"])
    strict_only = sum(
        1 for r in clean
        if r["pert_cross"]["confinement_bad_strict"]
        and not r["pert_cross"]["confinement_bad"])
    cls_ok = sum(1 for r in clean if r["pert_cross"]["class_changed"])
    log(f"P-FE-2 crossing: {len(cross)} runs, {len(clean)} clean; "
        f"class-change verified {cls_ok}/{len(clean)}; "
        f"confinement verified (union adjacency, FIX-2) "
        f"{conf_ok}/{len(clean)}; "
        f"strict-only flags (old-region reading, not adjudicated): "
        f"{strict_only}")

    wall_h1 = [r["member"] for r in fam + six
               if r["on_wall"] and r["S_Theta"]["H1"] != 0]
    int_h1 = [r["member"] for r in fam
              if not r["on_wall"] and r["S_Theta"]["H1"] != 0]
    log(f"P-FE-1: H1 != 0 on wall members: {wall_h1}")
    log(f"P-FE-1: H1 != 0 on interior members: {int_h1}")
    if not wall_h1 and not int_h1:
        log("P-FE-1 FALSIFIER CONDITION: H1 == 0 everywhere including "
            "wall members — cohomology vacuous in this class IF H0/"
            "Gamma carry nothing beyond piece-gluing counts "
            "(kill criterion; adjudicated in the README layer).")

    log(f"\nG-FE-2 fails: {gfe2_fails}")
    log("G-FE-1: passed on all members (run would have halted otherwise)")
    log(f"G-FE-3: Gamma(T_Theta) == 1 on "
        f"{sum(1 for x in gT if x == 1)}/{len(gT)}")
    if findings:
        log(f"\nRECORDED FINDINGS ({len(findings)}):")
        for f in findings:
            log(f"  * {f}")
    else:
        log("\nRECORDED FINDINGS: none")

    out = {"records": records,
           "gfe2_fails": gfe2_fails, "gfe3_fails": gfe3_fails,
           "findings": findings}
    with open(os.path.join(HERE, "results-e029.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    log(f"\nwrote results-e029.json; total {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
