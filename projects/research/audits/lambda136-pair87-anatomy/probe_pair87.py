#!/usr/bin/env python3
"""λ136 (unit 152) — PAIR-87 anatomy probe (wave-7 candidate C-3, fired per
the λ133 register + its ORCHESTRATOR ADJUDICATION, whose corrections are
BINDING; the corrected pair identity: frozen-sub #223 (rep) vs #1705 (vs),
certified M 6 vs 9/2).

THE WRITE-FIRST MANDATE IS DISCHARGED: the frozen prereg skeleton in
audits/lambda136-pair87-anatomy/report.md was committed (b783d48) BEFORE
this probe ran.

Machinery discipline (binding):
- probe_l92.py, l78-fg-p1-verify2.py and the λ128 lane's own
  maskline_census.py are NEVER imported.  Every function needed from that
  lineage is COPIED VERBATIM below with dated provenance (the source file +
  line range of the λ128 copy, which itself records its λ109/λ117/λ123
  lineage).
- The shared λ78-lineage machinery module
  experiments/exp-027-reduced-wall-dags/run_fd27.py (rp.forward = engine
  E2, reps.build = the region/fk machinery, tropics.certified_box = the
  certified-M machinery) is loaded READ-ONLY via the importlib pattern
  copied verbatim from maskline_census.py l.223-241.  It is not λ128 code
  and is not on the forbidden list; it never makes a decision for this
  probe (every verdict is re-derived by the copied code below or by NEW
  λ136 code).
- The pinned stream is replicated INLINE per the mandate (x ← (1664525x +
  1013904223) mod 2^32, v() = (next % 5) − 2, seed 20261120, nets
  sequential 1-based, built ONCE and indexed) — no stream builder imported.

All arithmetic EXACT (fractions.Fraction); no floats in any verdict path.
Read-only on the repo except this directory.  Output:
audits/lambda136-pair87-anatomy/results-l136.json (written atomically).
"""

import hashlib
import importlib.util
import json
import os
import time
from fractions import Fraction as F
from itertools import combinations

t0 = time.time()
R = "/Users/yannikheizmann/github/research"
OUTD = R + "/audits/lambda136-pair87-anatomy"

RES = {"meta": {"lane": "lambda136-pair87-anatomy", "unit": 152,
                "date": "2026-11-21 (night)",
                "pair": {"rep": ["frozen-sub", 223],
                         "vs": ["frozen-sub", 1705],
                         "M_rep": "6", "M_vs": "9/2"}}}

def fail_loud(tag, detail):
    RES.setdefault("failures", []).append({"tag": tag, "detail": detail})
    print(f"FAIL-HARD [{tag}] {detail}", flush=True)
    dump()
    raise SystemExit(1)

def dump():
    tmp = OUTD + "/.results-l136.json.tmp"
    with open(tmp, "w") as fh:
        json.dump(RES, fh, indent=1, sort_keys=True, default=str)
    os.replace(tmp, OUTD + "/results-l136.json")

# ----------------------------------------------------------------------
# Machinery loading (read-only importlib).
# [copied verbatim from maskline_census.py l.223-241 (λ128), which copied
#  atlas_census.py l.46-64 (λ109) — the λ78 pattern; run_fd27.py is the
#  shared λ78-lineage machinery source, NOT λ128 code; loaded 2026-11-21]
# ----------------------------------------------------------------------

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps
tropics = reps.tropics
print(f"[{time.time()-t0:.1f}s] machinery loaded read-only (rp, reps, tropics)",
      flush=True)

# ----------------------------------------------------------------------
# COPIED VERBATIM from maskline_census.py l.250-269 (λ128), which copied
# atlas_census.py l.72-91 (λ109), which copied l78-fg-p1-verify2.py l.26-45
# (λ78 stream convention; frozen-sub seed 20261120; raw 1-based index;
# the stateful original NEVER imported) — the INLINE replication mandated
# for this lane. — 2026-11-21
# ----------------------------------------------------------------------

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

def net_n(seed, n):
    g = lcg(seed)
    net = None
    for i in range(1, n + 1):
        net = make_net(g)
    return net

# ----------------------------------------------------------------------
# COPIED VERBATIM from base_rate_census.py l.176-189 (λ105; f2s/par_key
# from profile.py l.108-110/l.143-151 per its provenance) — the exp-039
# par serialization. — 2026-11-21
# ----------------------------------------------------------------------

def f2s(x):
    return str(F(x))

def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

def par_key(W1, b1, W2, b2, outw):
    return sha([[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
                [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
                [f2s(x) for x in outw]])

# ----------------------------------------------------------------------
# COPIED VERBATIM from maskline_census.py l.278-296, l.309-341, l.348-355,
# l.365-434, l.441-489, l.496-538, l.545-694, l.744-747 (λ128; each block
# carrying its own λ109/λ117/λ123 provenance in the source) — the shared
# exact-verification machinery. — 2026-11-21
# ----------------------------------------------------------------------

def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    return ((b1 * c2 - b2 * c1) / det, (a2 * c1 - a1 * c2) / det)

def pc(p):
    W1, b1, W2, b2, outw = p
    return [[[x for x in r] for r in W1], [x for x in b1],
            [[x for x in r] for r in W2], [x for x in b2], [x for x in outw]]

def ser(p):
    return json.dumps([list(x) if not isinstance(x, list) else x for x in p], default=str)

def deser(s):
    def conv(o):
        if isinstance(o, list):
            return [conv(x) for x in o]
        return F(o)
    return tuple(conv(json.loads(s)))

def mk_net(p):
    W1, b1, W2, b2, outw = p
    return rp.Net([2, 2, 2, 1],
                  [([[F(x) for x in r] for r in W1], [F(x) for x in b1]),
                   ([[F(x) for x in r] for r in W2], [F(x) for x in b2]),
                   ([[F(x) for x in outw]], [F(0)])])

def first_nonzero(u):
    for k in range(len(u)):
        if u[k] != 0:
            return k
    return None

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x[0] + W1[i][1] * x[1] + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

def kink_lines(p):
    """All kink lines of the composite: L1 rows' lines + per-L1-state
    masked L2 lines (global affine functions whose zero lines refine
    the arrangement; f is affine on every cell)."""
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for j in range(2):
            ae0 = ae1 = F(0)
            c = b2[j]
            for i in range(2):
                if s[i]:
                    ae0 += W2[j][i] * W1[i][0]
                    ae1 += W2[j][i] * W1[i][1]
                    c += W2[j][i] * b1[i]
            if (ae0, ae1) != (0, 0):
                lines.append((ae0, ae1, c))
    return lines

def box_lines(L):
    return [(F(1), F(0), L), (F(-1), F(0), L),
            (F(0), F(1), L), (F(0), F(-1), L)]

def arrangement_vertices(lines, L):
    pts = []
    seen = set()
    all_lines = list(lines) + box_lines(L)
    for a, b in combinations(all_lines, 2):
        pt = line_point(a, b)
        if pt is None:
            continue
        if abs(pt[0]) > L or abs(pt[1]) > L:
            continue
        if pt in seen:
            continue
        seen.add(pt)
        pts.append(pt)
    return pts

def e3_equal(p1, p2):
    """Exact f1 = f2 decision on the closed [-2,2]^2 (λ78 argument:
    f1-f2 affine on each arrangement cell; every 2D cell has >= 3
    non-collinear vertices among the in-box pairwise intersections).
    Returns (bool, n_vertices, values)."""
    lines = kink_lines(p1) + kink_lines(p2)
    pts = arrangement_vertices(lines, F(2))
    vals = [f_eval(p1, x) for x in pts]
    ok = all(f_eval(p1, x) == f_eval(p2, x) for x in pts)
    return ok, len(pts), vals

def e3_equal_box(p1, p2, L):
    """NEW λ117: the same exact decision on the closed [-L,L]^2 (the
    argument is box-size independent: every cell of the arrangement
    restricted to the box has its vertices among the in-box pairwise
    line intersections, box edges included as lines)."""
    lines = kink_lines(p1) + kink_lines(p2)
    pts = arrangement_vertices(lines, F(L))
    ok = all(f_eval(p1, x) == f_eval(p2, x) for x in pts)
    return ok, len(pts)

def e3_constant(p):
    """f|_box constant decision (degenerate cohort flag), from E3's
    vertex values of a single net."""
    pts = arrangement_vertices(kink_lines(p), F(2))
    vals = [f_eval(p, x) for x in pts]
    return all(v == vals[0] for v in vals), len(pts)

def l1_maxz(row3, Mt):
    """max over the closed box [-Mt,Mt]^2 of a.x + b (attained at a
    corner): Mt*(|a1|+|a2|)+b."""
    return Mt * (abs(row3[0]) + abs(row3[1])) + row3[2]

def l2_vertex_set(p, Mt):
    """Vertices of the L1-arrangement ∩ box subdivision (z_j is PWL
    with kinks only on L1 lines ⇒ its box max is attained here)."""
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    return arrangement_vertices(lines, Mt)

def l2_inactive_with(p, row2, b2v, Mt):
    """Is the L2 unit with row (w0,w1) and bias b2v inactive on
    [-Mt,Mt]^2 in the context of p's L1? Exact vertex evaluation."""
    W1, b1 = p[0], p[1]
    for (x1, x2) in l2_vertex_set(p, Mt):
        h = [sigma(W1[i][0] * x1 + W1[i][1] * x2 + b1[i]) for i in range(2)]
        z = row2[0] * h[0] + row2[1] * h[1] + b2v
        if z > 0:
            return False
    return True

def l2_inactive(p, j, Mt):
    return l2_inactive_with(p, (p[2][j][0], p[2][j][1]), p[3][j], Mt)

_Mc_cache = {}

def certified_M(p):
    s = ser(p)
    if s not in _Mc_cache:
        _Mc_cache[s] = tropics.certified_box(mk_net(p))[1]
    return _Mc_cache[s]

def row3_l1(p, i):
    return (p[0][i][0], p[0][i][1], p[1][i])

def col_l1(p, i):
    return (p[2][0][i], p[2][1][i])

def row3_l2(p, j):
    return (p[2][j][0], p[2][j][1], p[3][j])

def move_a1(p, i, c):
    """L1 positive rescale: row i *= c, column i /= c. Global."""
    q = pc(p)
    q[0][i] = [c * q[0][i][0], c * q[0][i][1]]
    q[1][i] = c * q[1][i]
    q[2][0][i] = q[2][0][i] / c
    q[2][1][i] = q[2][1][i] / c
    return q

def move_a2(p, j, d):
    """L2 positive rescale: row j *= d, outw[j] /= d. Global."""
    q = pc(p)
    q[2][j] = [d * q[2][j][0], d * q[2][j][1]]
    q[3][j] = d * q[3][j]
    q[4][j] = q[4][j] / d
    return q

def swap_l1(p):
    q = pc(p)
    q[0] = [q[0][1], q[0][0]]
    q[1] = [q[1][1], q[1][0]]
    q[2][0] = [q[2][0][1], q[2][0][0]]
    q[2][1] = [q[2][1][1], q[2][1][0]]
    return q

def swap_l2(p):
    q = pc(p)
    q[2] = [q[2][1], q[2][0]]
    q[3] = [q[3][1], q[3][0]]
    q[4] = [q[4][1], q[4][0]]
    return q

def _pipeline_round(p, Mt):
    """One canonicalization round under the declared moves, with every
    transformation logged. Returns (new_params, log)."""
    log = []

    def step(newp, t, desc):
        log.append({"t": t, "desc": desc, "b": ser(p_cur[0]), "a": ser(newp)})
        p_cur[0] = newp
    p_cur = [p]

    # Stage 1: A1 — L1 row normalization (first nonzero -> +/-1)
    for i in range(2):
        u = row3_l1(p_cur[0], i)
        k = first_nonzero(u)
        if k is not None:
            c = F(1) / abs(u[k])
            if c != 1:
                step(move_a1(p_cur[0], i, c), "A1", f"L1 rescale unit {i} by {c}")
    # Stage 2: A6 — const-dead L1 unification (0,0,b<=0) -> dead
    for i in range(2):
        q0 = p_cur[0]
        if (q0[0][i][0], q0[0][i][1]) == (0, 0) and q0[1][i] < 0:
            q = pc(q0); q[1][i] = F(0)
            step(q, "A6", f"L1 unit {i} const-dead b={q0[1][i]} -> dead")
    # Stage 3: A5 — dead L1 column freedom -> 0
    for i in range(2):
        q0 = p_cur[0]
        if row3_l1(q0, i) == (0, 0, 0) and col_l1(q0, i) != (0, 0):
            q = pc(q0); q[2][0][i] = F(0); q[2][1][i] = F(0)
            step(q, "A5", f"L1 dead unit {i} column -> 0")
    # Stage 4: A7 — tied L1 rows (raw kappa>0 stratum; identical after
    # stage 1): merge, zeroing unit 1's column (global: h1 = h0).
    q0 = p_cur[0]
    if (row3_l1(q0, 0) == row3_l1(q0, 1) and row3_l1(q0, 0) != (0, 0, 0)
            and col_l1(q0, 1) != (0, 0)):
        q = pc(q0)
        for j in range(2):
            q[2][j][0] = q[2][j][0] + q[2][j][1]
            q[2][j][1] = F(0)
        step(q, "A7", "L1 tied rows: shear merge, column 1 -> 0")
    # Stage 5 (L-A): A12 — zero-column LIVE L1 unit: row globally free
    # -> dead.
    for i in range(2):
        q0 = p_cur[0]
        if (col_l1(q0, i) == (0, 0) and row3_l1(q0, i) != (0, 0, 0)):
            q = pc(q0); q[0][i] = [F(0), F(0)]; q[1][i] = F(0)
            step(q, "A12", f"L1 unit {i} zero column: row -> dead")
    # Stage 6: B1 — tier-box-inactive L1 unit -> dead (+ column 0)
    for i in range(2):
        q0 = p_cur[0]
        u = row3_l1(q0, i)
        if u != (0, 0, 0) and l1_maxz(u, Mt) <= 0:
            q = pc(q0)
            q[0][i] = [F(0), F(0)]; q[1][i] = F(0)
            q[2][0][i] = F(0); q[2][1][i] = F(0)
            step(q, "B1", f"L1 unit {i} tier-inactive (maxz={l1_maxz(u, Mt)}) -> dead")
    # Stage 7: A2 — L2 row normalization
    for j in range(2):
        q0 = p_cur[0]
        w = row3_l2(q0, j)
        k = first_nonzero(w)
        if k is not None:
            d = F(1) / abs(w[k])
            if d != 1:
                step(move_a2(q0, j, d), "A2", f"L2 rescale unit {j} by {d}")
    # Stage 8: A9 (const-dead L2 unify), A8 (dead L2 outw -> 0),
    #          A11 (non-live L2: outw=0 -> row/bias globally free -> 0)
    for j in range(2):
        q0 = p_cur[0]
        if (q0[2][j][0], q0[2][j][1]) == (0, 0) and q0[3][j] < 0:
            q = pc(q0); q[3][j] = F(0)
            step(q, "A9", f"L2 unit {j} const-dead b={q0[3][j]} -> dead")
    for j in range(2):
        q0 = p_cur[0]
        if row3_l2(q0, j) == (0, 0, 0) and q0[4][j] != 0:
            q = pc(q0); q[4][j] = F(0)
            step(q, "A8", f"L2 dead unit {j} outw -> 0")
    for j in range(2):
        q0 = p_cur[0]
        if q0[4][j] == 0 and row3_l2(q0, j) != (0, 0, 0):
            q = pc(q0); q[2][j] = [F(0), F(0)]; q[3][j] = F(0)
            step(q, "A11", f"L2 unit {j} non-live (outw=0): row -> dead")
    # Stage 9: B2 — tier-box-inactive L2 unit -> dead (+ outw 0)
    for j in range(2):
        q0 = p_cur[0]
        if row3_l2(q0, j) != (0, 0, 0) and l2_inactive(q0, j, Mt):
            q = pc(q0)
            q[2][j] = [F(0), F(0)]; q[3][j] = F(0); q[4][j] = F(0)
            step(q, "B2", f"L2 unit {j} tier-inactive -> dead")
    # Stage 10: A10 — tied L2 rows (kappa>0): merge outw, outw[1] -> 0
    q0 = p_cur[0]
    if (row3_l2(q0, 0) == row3_l2(q0, 1) and row3_l2(q0, 0) != (0, 0, 0)
            and q0[4][1] != 0):
        q = pc(q0)
        q[4][0] = q[4][0] + q[4][1]
        q[4][1] = F(0)
        step(q, "A10", "L2 tied rows: outw merge, outw[1] -> 0")
    # Stage 11: A3 — L1 sort by (row3, column)
    order = sorted([0, 1], key=lambda i: (row3_l1(p_cur[0], i),
                                          col_l1(p_cur[0], i)))
    if order != [0, 1]:
        step(swap_l1(p_cur[0]), "A3", "L1 unit sort (swap)")
    # Stage 12: A4 — L2 sort by (row3, outw)
    order = sorted([0, 1], key=lambda j: (row3_l2(p_cur[0], j), p_cur[0][4][j]))
    if order != [0, 1]:
        step(swap_l2(p_cur[0]), "A4", "L2 unit sort (swap)")
    return p_cur[0], log

def pipeline(p0, Mt, tier):
    """Canonicalization to a FIXPOINT (idempotent by construction):
    the L2 stages (A11/B2/A8) can re-zero L1 columns, requiring the
    L1 block (A12/A5) to re-run; bounded rounds, loud failure if no
    fixpoint is reached."""
    p = pc(p0)
    log = []
    for _ in range(6):
        q, lg = _pipeline_round(p, Mt)
        log.extend(lg)
        if ser(q) == ser(p):
            return p, log
        p = q
    raise RuntimeError(f"canon fixpoint not reached in 6 rounds: {ser(p0)[:100]}")

def canon(p, tier):
    """Canonical form at the tier. For tier C the admission box is the
    certified box of the INPUT net (preregistered: computed once).
    Enumerates the <=2 L2 gauge permutations (belt-and-braces closure
    of the L1-sort <-> L2-perm interaction) and keeps the lex-min
    serialization."""
    if tier == "C":
        Mt = certified_M(p)
    elif tier == "4":
        Mt = F(4)
    elif tier == "2":
        Mt = F(2)
    else:
        raise ValueError(tier)
    best = None
    for variant in ("id", "swap"):
        log = []
        p0 = pc(p)
        if variant == "swap":
            p0 = swap_l2(p0)
            log.append({"t": "A4", "desc": "L2 gauge permutation preamble",
                        "b": ser(p), "a": ser(p0)})
        q, lg = pipeline(p0, Mt, tier)
        log.extend(lg)
        s = ser(q)
        if best is None or s < best[2]:
            best = (q, log, s)
    return best  # (params, log, serial)

def grid_points(M, n):
    step = 2 * M / F(n - 1)
    return [(F(-M) + i * step, F(-M) + j * step)
            for i in range(n) for j in range(n)]

# ----------------------------------------------------------------------
# COPIED VERBATIM from maskline_census.py l.1439-1478 (λ128; reader_lines/
# g_eval the λ123 lineage, d_admit_reader the λ78/λ109 E3 argument per
# reader) — the reader machinery. — 2026-11-21
# ----------------------------------------------------------------------

def reader_lines(p, j):
    """Kink lines of the reader function g_j (§4): the two L1 walls +
    the composed σ-mask lines (the kink_lines pattern, per reader)."""
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
        ae0 = ae1 = F(0)
        c = b2[j]
        for i in range(2):
            if s[i]:
                ae0 += W2[j][i] * W1[i][0]
                ae1 += W2[j][i] * W1[i][1]
                c += W2[j][i] * b1[i]
        if (ae0, ae1) != (0, 0):
            lines.append((ae0, ae1, c))
    return lines

def g_eval(p, j, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[k][0] * x[0] + W1[k][1] * x[1] + b1[k]) for k in range(2)]
    return sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j])

# ----------------------------------------------------------------------
# COPIED VERBATIM from maskline_census.py l.1515-1635 (λ128; the exact
# convex-polygon utilities + _pre_affine + vis_nonempty — the (V)-
# classifier) — the visibility machinery. — 2026-11-21
# ----------------------------------------------------------------------

def _clip_halfplane(poly, ln):
    """Sutherland–Hodgman clip of convex poly (vertex list) by
    {a·x + b·y + c >= 0} for ln = (a, b, c). Exact Fractions."""
    (a, b, c) = ln
    if not poly:
        return []
    out = []
    n = len(poly)
    for k in range(n):
        cur, nxt = poly[k], poly[(k + 1) % n]
        dc = a * cur[0] + b * cur[1] + c
        dn = a * nxt[0] + b * nxt[1] + c
        if dc >= 0:
            out.append(cur)
        if (dc > 0 and dn < 0) or (dc < 0 and dn > 0):
            t = dc / (dc - dn)
            out.append((cur[0] + t * (nxt[0] - cur[0]),
                        cur[1] + t * (nxt[1] - cur[1])))
    res = []
    for v in out:
        if not res or v != res[-1]:
            res.append(v)
    if len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res

def _poly_area(poly):
    """|Signed area| (shoelace), exact."""
    if len(poly) < 3:
        return F(0)
    s = F(0)
    n = len(poly)
    for k in range(n):
        x1, y1 = poly[k]
        x2, y2 = poly[(k + 1) % n]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2

def _box_poly(Mt):
    M = F(Mt)
    return [(M, M), (M, -M), (-M, -M), (-M, M)]

def _cells(p, i, Mt):
    """2D cells of the arrangement {L1 walls} ∩ [−Mt,Mt]² as convex
    polygons, with the activity signs (s_0, s_1) at the cell centroid
    (exact).  The reader pre-activation is affine on each cell."""
    W1, b1 = p[0], p[1]
    cuts = []
    for k in range(2):
        a1, a2 = W1[k]
        if (a1, a2) != (0, 0):
            cuts.append((a1, a2, b1[k]))
    polys = [_box_poly(Mt)]
    for ln in cuts:
        nxt = []
        for poly in polys:
            nxt.append(_clip_halfplane(poly, ln))
            nxt.append(_clip_halfplane(poly, (-ln[0], -ln[1], -ln[2])))
        polys = [q for q in nxt if len(q) >= 3 and _poly_area(q) != 0]
    cells = []
    for poly in polys:
        n = len(poly)
        cx = sum(v[0] for v in poly) / n
        cy = sum(v[1] for v in poly) / n
        signs = []
        for k in range(2):
            a1, a2 = W1[k]
            if (a1, a2) == (0, 0):
                signs.append(1 if b1[k] > 0 else 0)
            else:
                signs.append(1 if a1 * cx + a2 * cy + b1[k] > 0 else 0)
        cells.append((poly, tuple(signs)))
    return cells

def _pre_affine(p, j, signs):
    """The reader-j pre-activation's affine piece for the activity
    signs: u(x) = u0·x + u1·y + u_const.  pre = Σ_k W2[j][k]·σ(z_k)
    + b2[j]; on the cell σ(z_k) = z_k exactly for the active k, so the
    bias b2[j] enters ONLY the constant term (DEBUG FIX 2026-11-21
    night: u0/u1 previously initialized to b2[j] — the stream gate-3
    false positives, caught by the smoke run, diagnosed in
    _debug_v.py/_debug_v2.py before any full run)."""
    W1, b1, W2, b2, outw = p
    u0 = F(0)
    u1 = F(0)
    uc = b2[j]
    for k in range(2):
        if signs[k]:
            u0 += W2[j][k] * W1[k][0]
            u1 += W2[j][k] * W1[k][1]
            uc += W2[j][k] * b1[k]
    return (u0, u1, uc)

def vis_nonempty(p, i, j, Mt):
    """The exact (V)-classifier (report.md §4/§5): is the unit-i active
    side VISIBLE to live reader j on the box in state p, i.e.
    Vis = {x ∈ int(B) : pre_j(x) > 0 ∧ z_i(x) > 0} ≠ ∅?
    Per cell of {L1 walls} ∩ box: Q := cell ∩ {pre ≥ 0} ∩ {z_i ≥ 0};
    Vis ≠ ∅ iff some Q is 2-dimensional and one of its vertices has
    pre > 0."""
    W1, b1, W2, b2, outw = p
    a0, a1 = W1[i][0], W1[i][1]
    if (a0, a1) == (0, 0):
        return False  # no active side in this state
    zline = (a0, a1, b1[i])
    for (poly, signs) in _cells(p, i, Mt):
        u = _pre_affine(p, j, signs)
        Q = _clip_halfplane(poly, zline)   # z_i >= 0
        Q = _clip_halfplane(Q, u)          # pre >= 0
        if len(Q) < 3 or _poly_area(Q) == 0:
            continue
        for v in Q:
            if u[0] * v[0] + u[1] * v[1] + u[2] > 0:
                return True
    return False

# ----------------------------------------------------------------------
# COPIED VERBATIM from maskline_census.py l.2641-2682 (λ128; _wall_param /
# _wall_pt) + the KVis core call pattern of _kvis_wall_segments
# (l.2685-2760, the caller-side reduction recorded in its docstring: on
# the moving unit's wall σ(z)=0, so u_j reduces to d_j·σ(w) + β_j) —
# used here only for the auxiliary KVis comparison. — 2026-11-21
# ----------------------------------------------------------------------

def _wall_param(a1, a2, b, Mt):
    """A rational parametrization x(t) = p0 + t·d of the line
    {a1·x + a2·y + b = 0}, clipped to the closed box [−Mt, Mt]²:
    returns (p0, d, t_lo, t_hi) with the wall-in-box segment exactly
    {x(t) : t ∈ [t_lo, t_hi]}, or None if the line misses the box."""
    if (a1, a2) == (0, 0):
        return None
    if a1 != 0:
        p0 = (F(-b) / a1, F(0))
    else:
        p0 = (F(0), F(-b) / a2)
    d = (F(-a2), a1)
    lo = None
    hi = None
    for k in range(2):
        dk, pk = d[k], p0[k]
        if dk == 0:
            if abs(pk) > Mt:
                return None
            continue
        c1 = (-Mt - pk) / dk
        c2 = (Mt - pk) / dk
        l, h = (c1, c2) if c1 <= c2 else (c2, c1)
        lo = l if lo is None or l > lo else lo
        hi = h if hi is None or h < hi else hi
    if lo is None or hi is None or lo > hi:
        return None
    return p0, d, lo, hi

def _wall_pt(par, t):
    return (par[0][0] + t * par[1][0], par[0][1] + t * par[1][1])

def kvis_nonempty(p, i, j, Mt):
    """KVis_old(j) for unit i (λ128 skeleton §4 L-KV, the set formula
    VERBATIM): {x ∈ int(B) : z_i(x) = 0 ∧ u_j(x) > 0} ≠ ∅ with the
    nonzero-jump caller condition W2[j][i] ≠ 0.  On the wall
    σ(z_i) = σ(0) = 0, so u_j = d_j·σ(w) + β_j with d_j := W2[j][1−i],
    w := z_{1−i} — the _kvis_wall_segments reduction; here the
    breakpoints {t_lo, t_hi, t_w} cut the segment into ≤3 pieces with
    constant strict sign of w, on each of which u is affine, and
    {u > 0} ∩ piece is an open interval whose midpoint must be
    STRICTLY box-interior.  EXACT, Fractions only. — NEW λ136
    implementation of the λ128 set formula."""
    W1, b1, W2, b2, outw = p
    if W2[j][i] == 0:
        return False                      # zero gradient jump: not a kink
    a1, a2 = W1[i][0], W1[i][1]
    if (a1, a2) == (0, 0):
        return False                      # no wall
    par = _wall_param(a1, a2, b1[i], Mt)
    if par is None:
        return False
    p0, dv, tlo, thi = par
    if thi <= tlo:
        return False
    wrow = (W1[1 - i][0], W1[1 - i][1])
    wb = b1[1 - i]
    ej = W2[j][1 - i]
    beta = b2[j]
    w0 = wrow[0] * p0[0] + wrow[1] * p0[1] + wb
    ws = wrow[0] * dv[0] + wrow[1] * dv[1]
    pts = [tlo, thi]
    if ws != 0:
        tw = -w0 / ws
        if tlo < tw < thi:
            pts.append(tw)
    pts = sorted(set(pts))
    for k in range(len(pts) - 1):
        s1, s2 = pts[k], pts[k + 1]
        if s2 <= s1:
            continue
        tm = (s1 + s2) / 2
        wm = w0 + tm * ws
        if wm > 0:
            u0 = ej * w0 + beta
            us = ej * ws
        else:
            u0 = beta
            us = F(0)
        lo, hi = s1, s2
        if us == 0:
            if u0 <= 0:
                continue
        else:
            tz = -u0 / us
            if us > 0:
                if tz > lo:
                    lo = tz
            else:
                if tz < hi:
                    hi = tz
            if not (lo < hi):
                continue
        m = (lo + hi) / 2
        pm = _wall_pt(par, m)
        if abs(pm[0]) >= Mt or abs(pm[1]) >= Mt:
            continue        # runs along the box edge: no interior points
        return True
    return False

# ======================================================================
# NEW λ136 — the probe layer (every function below is this lane's own;
# decision rules frozen in the prereg skeleton before any run)
# ======================================================================

def params_from_census(n):
    with open(R + "/audits/lambda105-census-base-rate/census-records.jsonl") as fh:
        for line in fh:
            rec = json.loads(line)
            if rec["net"] == n:
                return rec
    return None

def lcg_params_upto(n):
    """The pinned frozen-sub stream replicated INLINE (seed 20261120,
    nets sequential 1-based), built ONCE and indexed: returns the list
    of raw params tuples for nets 1..n (1-based position i -> index i-1)."""
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    out = []
    for _ in range(n):
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        out.append((W1, b1, W2, b2, outw))
    return out

def entry_paths():
    """All 17 raw parameter entries as (block, indices) paths."""
    paths = []
    for i in range(2):
        for k in range(2):
            paths.append(("W1", (i, k)))
    for i in range(2):
        paths.append(("b1", (i,)))
    for j in range(2):
        for k in range(2):
            paths.append(("W2", (j, k)))
    for j in range(2):
        paths.append(("b2", (j,)))
    for j in range(2):
        paths.append(("outw", (j,)))
    return paths

def get_entry(p, path):
    blk, idx = path
    o = p[["W1", "b1", "W2", "b2", "outw"].index(blk)]
    for k in idx:
        o = o[k]
    return o

def set_entry(p, path, val):
    q = pc(p)
    blk, idx = path
    o = q[["W1", "b1", "W2", "b2", "outw"].index(blk)]
    for k in idx[:-1]:
        o = o[k]
    o[idx[-1]] = F(val)
    return q

def match_visibility(p, q, M):
    """Is the rewrite p -> q MATCH-F-VISIBLE on [−M,M]²?  EXACT: the
    difference f_p − f_q is affine per cell of kink_lines(p) ∪
    kink_lines(q) (the λ78/E3 argument), so it vanishes on the box iff
    it vanishes at every in-box arrangement vertex.  Returns
    (visible, witness) with an exact rational witness vertex whenever
    visible.  [NEW λ136, decision rule frozen in the skeleton §2.L1(a)]"""
    lines = kink_lines(p) + kink_lines(q)
    pts = arrangement_vertices(lines, F(M))
    for x in pts:
        if f_eval(p, x) != f_eval(q, x):
            return True, {"pt": [str(x[0]), str(x[1])],
                         "f_p": str(f_eval(p, x)), "f_q": str(f_eval(q, x))}
    return False, None

def two_engine_fcheck(pb, pa, M):
    """E1 (own evaluator grids 17+33) + E2 (machinery rp.forward grid 17)
    + E3 (exact arrangement decision) f-equality of pb vs pa on
    [−M,M]² — the λ117/λ123/λ128 chain-verification norms (verify_step
    pattern, maskline l.749-780, box-generalized).  Returns a record;
    ok requires 0 E1 mismatches, 0 E2 mismatches, 0 engine
    disagreements, E3 equal.  [NEW λ136 assembly of copied engines]"""
    Mt = F(M)
    res = {"Mt": str(Mt)}
    pts = grid_points(Mt, 17) + grid_points(Mt, 33)
    res["E1_grid_mismatch"] = sum(1 for x in pts
                                  if f_eval(pb, x) != f_eval(pa, x))
    e2 = dis = 0
    nb, na = mk_net(pb), mk_net(pa)
    for x in grid_points(Mt, 17):
        vb = rp.forward(nb, x)[0][0]
        va = rp.forward(na, x)[0][0]
        if vb != va:
            e2 += 1
        if vb != f_eval(pb, x) or va != f_eval(pa, x):
            dis += 1
    res["E2_grid_mismatch"] = e2
    res["E2_engine_disagree"] = dis
    ok3, nv = e3_equal_box(pb, pa, Mt)
    res["E3_box_equal"] = bool(ok3)
    res["E3_vertices"] = nv
    res["ok"] = (res["E1_grid_mismatch"] == 0 and e2 == 0 and dis == 0 and ok3)
    return res

def rmask_independent(p, i, j, Mt):
    """The U-family STRONG-MASK criterion for one (unit i, outw-live
    reader j) on [−Mt,Mt]² — the R-mask lemma (skeleton §2.L1(b),
    frozen with proof obligation; proof recorded in the report):
    g_j|_B is independent of (W1[i], b1[i]) ⟺ c_j = 0 OR [c_j < 0
    AND R_j ≤ 0 on B], where c_j := W2[j][i] and
    R_j(x) := W2[j][1−i]·h_{1−i}(x) + b2[j].
    R_j ≤ 0 on B decided exactly at the vertices of {wall of unit
    1−i} ∩ B (R_j is PL with kinks only on that wall; its box max is
    attained at those vertices — the l2_vertex_set machinery pattern).
    [NEW λ136]"""
    W1, b1, W2, b2, outw = p
    cj = W2[j][i]
    if cj == 0:
        return True, {"c_j": "0", "case": "c_j = 0 (reader never reads unit i)"}
    if cj > 0:
        return False, {"c_j": str(cj),
                       "case": "c_j > 0: always reader-dependent "
                               "(constant-T hinge argument)"}
    # c_j < 0: independent iff R_j <= 0 on the box
    arow = (W1[1 - i][0], W1[1 - i][1])
    lines = []
    if arow != (0, 0):
        lines.append((arow[0], arow[1], b1[1 - i]))
    pts = arrangement_vertices(lines, F(Mt))
    rmax = None
    argmax = None
    for x in pts:
        hoth = sigma(arow[0] * x[0] + arow[1] * x[1] + b1[1 - i])
        r = W2[j][1 - i] * hoth + b2[j]
        if rmax is None or r > rmax:
            rmax, argmax = r, x
    indep = rmax <= 0
    return indep, {"c_j": str(cj), "case": "c_j < 0",
                   "R_j_box_max": str(rmax),
                   "R_j_max_at": [str(argmax[0]), str(argmax[1])],
                   "independent": bool(indep)}

def unit_strong_mask(p, i, Mt):
    """Unit i is U-family-masked on the box iff EVERY outw-live reader
    j has g_j|_B independent of unit i's parameters (R-mask lemma per
    reader).  [NEW λ136]"""
    W1, b1, W2, b2, outw = p
    per_reader = {}
    masked = True
    for j in range(2):
        if outw[j] == 0:
            per_reader[str(j)] = {"live": False}
            continue
        indep, info = rmask_independent(p, i, j, Mt)
        info = dict(info); info["live"] = True
        per_reader[str(j)] = {"live": True, "independent": bool(indep),
                              "why": info}
        masked = masked and indep
    return masked, per_reader

def global_dead_reader_cert(p, j):
    """Exact SUFFICIENT certificate that reader j is globally dead
    (g_j ≡ 0 on ALL of ℝ²): every W2[j][k] ≤ 0 and b2[j] < 0 gives
    u_j ≤ b2[j] < 0.  Returns (certified, detail).  [NEW λ136]"""
    W1, b1, W2, b2, outw = p
    coef = [W2[j][0], W2[j][1]]
    if all(c <= 0 for c in coef) and b2[j] < 0:
        return True, {"W2row": [str(c) for c in coef], "b2": str(b2[j]),
                      "bound": f"u_j <= b2[j] = {b2[j]} < 0"}
    return False, {"W2row": [str(c) for c in coef], "b2": str(b2[j])}

def slot_delta_witness(p, q, j, M):
    """Per-reader SLOT delta Δ_j := outw_q[j]·g_j^q − outw_p[j]·g_j^p on
    [−M,M]²: decide Δ_j ≢ 0 EXACTLY (Δ_j is affine per cell of
    kink_lines(p) ∪ kink_lines(q); vanishing decided at in-box
    vertices) and return an exact witness vertex where Δ_j ≠ 0.
    [NEW λ136]"""
    lines = kink_lines(p) + kink_lines(q)
    pts = arrangement_vertices(lines, F(M))
    wit = None
    for x in pts:
        d = q[4][j] * g_eval(q, j, x) - p[4][j] * g_eval(p, j, x)
        if d != 0 and wit is None:
            wit = {"pt": [str(x[0]), str(x[1])], "delta_j": str(d)}
    zero_everywhere = all(
        q[4][j] * g_eval(q, j, x) == p[4][j] * g_eval(p, j, x) for x in pts)
    return (not zero_everywhere), wit, len(pts)

# ======================================================================
# THE RUN
# ======================================================================

print(f"[{time.time()-t0:.1f}s] machinery + probe layer ready", flush=True)

# ---------------- F2: the frozen-params cross-check (BEFORE any anatomy)

f2 = {"stage": "F2 substrate cross-check (any mismatch kills the run)"}

# (1) census records + inline LCG replication
c223 = params_from_census(223)
c1705 = params_from_census(1705)
if c223 is None or c1705 is None:
    fail_loud("F2-census-missing", "net 223/1705 not in census-records.jsonl")

def census_params(rec):
    def conv(o):
        if isinstance(o, list):
            return [conv(x) for x in o]
        return F(o)
    return tuple(conv(rec["params"]))

p_rep = census_params(c223)
p_vs = census_params(c1705)
f2["census_params_rep"] = ser(p_rep)
f2["census_params_vs"] = ser(p_vs)

stream = lcg_params_upto(1705)          # built ONCE, indexed
lcg_223, lcg_1705 = stream[222], stream[1704]
f2["lcg_byte_equal_223"] = ser(lcg_223) == ser(p_rep)
f2["lcg_byte_equal_1705"] = ser(lcg_1705) == ser(p_vs)

# (2) par_key self-consistency of the census records
W1, b1, W2, b2, outw = p_rep
f2["par_key_recomputed_223"] = par_key(W1, b1, W2, b2, outw)
f2["par_key_record_223"] = c223["par_key"]
f2["par_key_equal_223"] = f2["par_key_recomputed_223"] == c223["par_key"]
W1, b1, W2, b2, outw = p_vs
f2["par_key_recomputed_1705"] = par_key(W1, b1, W2, b2, outw)
f2["par_key_record_1705"] = c1705["par_key"]
f2["par_key_equal_1705"] = f2["par_key_recomputed_1705"] == c1705["par_key"]

# (3) the λ128 results.json pair-87 record: identity, M, fk, E3 ground truth
l128 = json.load(open(R + "/audits/lambda128-maskline/results.json"))
pairrec = l128["pairs"][87]
f2["l128_pair_index"] = pairrec["i"]
f2["l128_rep"] = pairrec["rep"]; f2["l128_vs"] = pairrec["vs"]
f2["l128_M_rep"] = pairrec["M_rep"]; f2["l128_M_vs"] = pairrec["M_vs"]
f2["census_certified_M_223"] = c223["census"]["certified_M"]
f2["census_certified_M_1705"] = c1705["census"]["certified_M"]
f2["M_equal_vs_census"] = (str(pairrec["M_rep"]) == f2["census_certified_M_223"]
                           and str(pairrec["M_vs"]) == f2["census_certified_M_1705"])

# certified_M re-derivation (tropics, read-only machinery) + fk region hashes
f2["certified_M_rederived_223"] = str(certified_M(p_rep))
f2["certified_M_rederived_1705"] = str(certified_M(p_vs))
reg_rep = reps.build(mk_net(p_rep))["region"]
reg_vs = reps.build(mk_net(p_vs))["region"]
f2["fk_recomputed_rep"] = sha(reg_rep)
f2["fk_recomputed_vs"] = sha(reg_vs)
f2["fk_equal_rep"] = f2["fk_recomputed_rep"] == pairrec["fk_rep"]
f2["fk_equal_vs"] = f2["fk_recomputed_vs"] == pairrec["fk_vs"]

# E3 ground truth re-verified with this probe's OWN engines
ok3, nv3, _ = e3_equal(p_rep, p_vs)
f2["E3_equal_own_box2"] = bool(ok3)
f2["E3_vertices_own"] = nv3
f2["E3_matches_record"] = (bool(ok3) == bool(pairrec["E3_equal"])
                           and nv3 == pairrec["E3_vertices"])
paircheck = two_engine_fcheck(p_rep, p_vs, 2)
f2["pair_fcheck_box2"] = paircheck
const2, nvc = e3_constant(p_rep)
f2["f_box_constant_own"] = bool(const2)
f2["f_box_constant_matches_record"] = bool(const2) == bool(pairrec["f_box_constant"])
f2["l128_l78_exactly_equal"] = pairrec["l78_exactly_equal"]
f2["l128_fk_differs"] = pairrec["fk_differs"]
f2["fk_differs_rederived"] = f2["fk_recomputed_rep"] != f2["fk_recomputed_vs"]
f2["l128_build_ok"] = (pairrec["build_ok_rep"], pairrec["build_ok_vs"])
f2["l128_route_check_fails"] = (pairrec["route_check_fails_rep"],
                                 pairrec["route_check_fails_vs"])

f2["mismatches"] = [
    k for k in ("lcg_byte_equal_223", "lcg_byte_equal_1705",
               "par_key_equal_223", "par_key_equal_1705", "M_equal_vs_census",
               "fk_equal_rep", "fk_equal_vs", "E3_matches_record",
               "f_box_constant_matches_record")
    if not f2.get(k, False)] + ([] if paircheck["ok"] else ["pair_fcheck_box2"])
if f2["mismatches"]:
    fail_loud("F2", f"substrate cross-check FAILED at: {f2['mismatches']}")
RES["F2"] = f2
print(f"[{time.time()-t0:.1f}s] F2 PASSED: params byte-matched (census = inline "
      f"LCG; par_key, M {pairrec['M_rep']}/{pairrec['M_vs']}, fk, E3 "
      f"{nv3}-vertex ground truth all equal)", flush=True)
dump()

# ---------------- recounts (from the frozen records, never trusted as prose)

rc = {}
for t in ("C", "4", "2"):
    rc[f"d_bridge_{t}"] = {k: pairrec["tiers"][t]["d_bridge"][k]
                           for k in ("candidates", "admitted_moves",
                                     "d_admitted", "r_admitted", "d_rejects")}
    rc[f"m_bridge_{t}"] = {k: pairrec["tiers"][t]["m_bridge"][k]
                           for k in ("candidates", "admission_checks",
                                     "admitted_moves", "r_admitted",
                                     "d_admitted", "m_admitted", "m_dead",
                                     "adm_capped")}
    rc[f"canon_equal_{t}"] = pairrec["tiers"][t]["canon_equal"]
    rc[f"connected_{t}"] = pairrec["tiers"][t]["connected"]
rc["residue_context"] = {
    "m_extended_summary": l128["summary"]["m_extended"]["stats"],
    "m_residue": l128["summary"]["m_extended"]["m_residue"],
    "rd_baseline_residue": l128["summary"]["rd_baseline_lambda123"]["residue"],
    "m_unconnected_class": pairrec["m_unconnected_class"],
    "m_residue_structure": pairrec["m_residue_structure"],
    "l128_verdict_string":
        pairrec["tiers"]["2"]["non_connection_verdict"]}
RES["recounts"] = rc
print(f"[{time.time()-t0:.1f}s] recounts: tier-2 d_bridge "
      f"{rc['d_bridge_2']} | tier-2 m_bridge "
      f"{ {k: rc['m_bridge_2'][k] for k in ('candidates','admitted_moves','m_admitted','adm_capped')} }",
      flush=True)
dump()

# ---------------- canon re-derivation (the canon-unmeeting premise, own copy)

canon_res = {}
for t in ("C", "4", "2"):
    ca = canon(p_rep, t)
    cb = canon(p_vs, t)
    canon_res[t] = {"canon_equal_rederived": ca[2] == cb[2],
                    "canon_serial_rep": ca[2][:200],
                    "canon_serial_vs": cb[2][:200],
                    "matches_record": (ca[2] == cb[2]) ==
                                      bool(pairrec["tiers"][t]["canon_equal"])}
# canon-2 active rows (the record's active_rows_* cross-check): the
# canon-2 state's L1 row3s, compared with the record's active_rows
def _row3s(p):
    return [[[str(x) for x in row3_l1(p, i)] for i in range(2)]]
canon_res["canon2_row3s_rep"] = _row3s(canon(p_rep, "2")[0])
canon_res["canon2_row3s_vs"] = _row3s(canon(p_vs, "2")[0])
canon_res["record_active_rows_rep"] = pairrec["active_rows_rep"]
canon_res["record_active_rows_vs"] = pairrec["active_rows_vs"]
RES["canon"] = canon_res
print(f"[{time.time()-t0:.1f}s] canon re-derived: equal at C/4/2 = "
      f"{canon_res['C']['canon_equal_rederived']}/"
      f"{canon_res['4']['canon_equal_rederived']}/"
      f"{canon_res['2']['canon_equal_rederived']} (record: "
      f"{pairrec['tiers']['C']['canon_equal']}/{pairrec['tiers']['4']['canon_equal']}"
      f"/{pairrec['tiers']['2']['canon_equal']})", flush=True)
dump()

# ---------------- L1(a): the per-entry match-visibility anatomy

L1 = {"boxes": {"B2": "2", "B4": "4", "B_rep_certified": "6",
                "B_vs_certified": "9/2"}}
diff_entries = []
for path in entry_paths():
    vr, vv = get_entry(p_rep, path), get_entry(p_vs, path)
    if vr != vv:
        diff_entries.append({"path": "-".join([path[0]] + [str(k) for k in path[1]]),
                             "rep": str(vr), "vs": str(vv)})
L1["diff_entries"] = diff_entries
L1["n_diff_entries"] = len(diff_entries)

def path_of(s):
    parts = s.split("-")
    blk = parts[0]
    idx = tuple(int(k) for k in parts[1:])
    return (blk, idx)

def group_rewrite_unit1(p_src, p_tgt):
    """The unit-1 group rewrite ((W1[1], b1[1]) — the D/U-move change
    set): the source's unit-1 row+bias to the target's values."""
    q = pc(p_src)
    q[0][1] = [F(p_tgt[0][1][0]), F(p_tgt[0][1][1])]
    q[1][1] = F(p_tgt[1][1])
    return q

classif = {}
for side, p_src, p_tgt in (("rep_to_vs", p_rep, p_vs),
                           ("vs_to_rep", p_vs, p_rep)):
    side_res = {}
    for e in diff_entries:
        path = path_of(e["path"])
        q = set_entry(p_src, path, get_entry(p_tgt, path))
        per_box = {}
        for bname, M in (("B2", 2), ("B4", 4), ("B_rep_certified", 6),
                         ("B_vs_certified", F(9, 2))):
            vis, wit = match_visibility(p_src, q, M)
            entry_res = {"visible": bool(vis), "witness": wit}
            if not vis:
                entry_res["two_engine_fcheck"] = two_engine_fcheck(p_src, q, M)
                if not entry_res["two_engine_fcheck"]["ok"]:
                    fail_loud("F3", f"E1/E2/E3 disagreement on invisible "
                                    f"rewrite {side} {e['path']} @{bname}")
            per_box[bname] = entry_res
        side_res[e["path"]] = per_box
    # the unit-1 group rewrite (the D/U-move change set)
    q = group_rewrite_unit1(p_src, p_tgt)
    per_box = {}
    for bname, M in (("B2", 2), ("B4", 4), ("B_rep_certified", 6),
                     ("B_vs_certified", F(9, 2))):
        vis, wit = match_visibility(p_src, q, M)
        per_box[bname] = {"visible": bool(vis), "witness": wit}
    side_res["UNIT1-GROUP"] = per_box
    classif[side] = side_res
L1["classification"] = classif

# visible-at-B2 summary (the decisive reading for the bars)
vis_b2 = sorted([p_ for p_, r in classif["rep_to_vs"].items()
                 if r["B2"]["visible"]])
invis_b2 = sorted([p_ for p_, r in classif["rep_to_vs"].items()
                   if not r["B2"]["visible"]])
L1["B2_visible_entries_rep_side"] = vis_b2
L1["B2_invisible_entries_rep_side"] = invis_b2
vis_b2_vs = sorted([p_ for p_, r in classif["vs_to_rep"].items()
                    if r["B2"]["visible"]])
L1["B2_visible_entries_vs_side"] = vis_b2_vs
L1["B2_fully_invisible"] = (len(vis_b2) == 0 and len(vis_b2_vs) == 0
                            and not classif["rep_to_vs"]["UNIT1-GROUP"]["B2"]["visible"])
RES["L1"] = L1
print(f"[{time.time()-t0:.1f}s] L1(a): {L1['n_diff_entries']} differing entries; "
      f"rep-side visible@B2: {vis_b2}; invisible@B2: {invis_b2}; "
      f"vs-side visible@B2: {vis_b2_vs}; "
      f"UNIT1-GROUP rep->vs visible@B2: "
      f"{classif['rep_to_vs']['UNIT1-GROUP']['B2']['visible']}", flush=True)
dump()

# ---------------- L1(b): the U-family strong-mask criterion + Vis/KVis

L1b = {}
for side, p in (("rep", p_rep), ("vs", p_vs)):
    for Mt_name, M in (("B2", 2), ("B4", 4), ("B_rep_certified", 6),
                       ("B_vs_certified", F(9, 2))):
        for i in range(2):
            masked, per_reader = unit_strong_mask(p, i, M)
            vis = {str(j): vis_nonempty(p, i, j, M) for j in range(2)
                   if p[4][j] != 0}
            kvis = {str(j): kvis_nonempty(p, i, j, M) for j in range(2)
                    if p[4][j] != 0}
            L1b[f"{side}.{Mt_name}.unit{i}"] = {
                "strong_masked": masked, "per_reader": per_reader,
                "Vis_record_style": vis, "KVis_old": kvis}
L1b["rep.B2.unit1.record_tag"] = {
    "visible_to_live_reader_at_2": pairrec["m_residue_structure"][0]
    ["visible_to_live_reader_at_2"],
    "kink_visible_readers": pairrec["m_residue_structure"][0]
    ["kink_visible_readers"]}
RES["L1b"] = L1b
n_masked = [k for k, v in L1b.items()
            if isinstance(v, dict) and v.get("strong_masked")]
print(f"[{time.time()-t0:.1f}s] L1(b): strong-masked (side.box.unit): "
      f"{n_masked or 'NONE'}", flush=True)
dump()

# ---------------- the R-mask lemma self-test (positive + negative controls)

lemma_tests = []
# negative control: rep unit 0 / reader 0 (c=1>0) must be dependent
indep, info = rmask_independent(p_rep, 0, 0, F(2))
lemma_tests.append({"case": "rep unit0 reader0 (c=1>0)", "independent": indep})
# positive control: a contrived c_j=0 reader
q0 = pc(p_rep); q0[2][0] = [F(0), q0[2][0][1]]
indep, info = rmask_independent(q0, 0, 0, F(2))
lemma_tests.append({"case": "contrived c=0 reader", "independent": indep})
# rep unit 1 / reader 0 at B2 (c=-1<0, R_0 = h_0 - 1 max = 5 > 0): dependent
indep, info = rmask_independent(p_rep, 1, 0, F(2))
lemma_tests.append({"case": "rep unit1 reader0 @B2", "independent": indep,
                     "info": info})
RES["rmask_lemma_selftests"] = lemma_tests

# ---------------- L2: conditional — recorded as run or skipped

L2 = {"status": None}
if L1["B2_fully_invisible"]:
    L2["status"] = "RUN (diff fully f-invisible at B2 — U-MATCH applied)"
else:
    L2["status"] = ("SKIPPED (recorded, never silent): the diff is NOT fully "
                    "f-invisible — BAR-87-U's precondition fails; see L1 "
                    "visible entries at B2 and the UNIT1-GROUP rewrite")
    L2["visible_at_B2_rep_side"] = vis_b2 + (
        ["UNIT1-GROUP"] if classif["rep_to_vs"]["UNIT1-GROUP"]["B2"]["visible"]
        else [])
    L2["visible_at_B2_vs_side"] = vis_b2_vs + (
        ["UNIT1-GROUP"] if classif["vs_to_rep"]["UNIT1-GROUP"]["B2"]["visible"]
        else [])
RES["L2"] = L2
print(f"[{time.time()-t0:.1f}s] L2: {L2['status']}", flush=True)
dump()

# ---------------- L3: the cancellation certificate (box 2, the ground box)

L3 = {"box": "2"}
# (structural decomposition) globally-dead live readers, machine-certified
L3["global_dead_readers"] = {
    "vs_reader0": global_dead_reader_cert(p_vs, 0),
    "rep_reader1": global_dead_reader_cert(p_rep, 1)}
# (per-slot deltas) each non-vacuous + witness; sum == f_vs - f_rep == 0
cert = {}
for j in (0, 1):
    nz, wit, npts = slot_delta_witness(p_rep, p_vs, j, 2)
    cert[str(j)] = {"nonzero_on_box": bool(nz), "witness": wit,
                    "n_vertices": npts}
L3["slot_deltas"] = cert
# sum-zero: at every in-box vertex, delta_0 + delta_1 == f_vs - f_rep == 0
lines = kink_lines(p_rep) + kink_lines(p_vs)
pts = arrangement_vertices(lines, F(2))
sum_ok = all(
    (p_vs[4][0] * g_eval(p_vs, 0, x) + p_vs[4][1] * g_eval(p_vs, 1, x))
    == (p_rep[4][0] * g_eval(p_rep, 0, x) + p_rep[4][1] * g_eval(p_rep, 1, x))
    for x in pts)
L3["sum_zero_exact"] = bool(sum_ok)
L3["sum_zero_n_vertices"] = len(pts)
# the delta identities: Δ_0 == -2·g0_rep and Δ_1 == g1_vs on the box
id0 = all(p_vs[4][0] * g_eval(p_vs, 0, x) - p_rep[4][0] * g_eval(p_rep, 0, x)
          == -2 * g_eval(p_rep, 0, x) for x in pts)
id1 = all(p_vs[4][1] * g_eval(p_vs, 1, x) - p_rep[4][1] * g_eval(p_rep, 1, x)
          == g_eval(p_vs, 1, x) for x in pts)
L3["delta_identities"] = {"D0_eq_-2g0_rep": bool(id0), "D1_eq_g1_vs": bool(id1)}
# f non-constant on box 2 (the informative-witness precondition)
L3["f_box_constant"] = bool(const2)
# (the equality-box scan) f_rep = f_vs on [-M,M]^2 for M in the scan set
scan = {}
for M in (2, 3, F(13, 4), F(7, 2), 4, F(9, 2), 6):
    ok, nv = e3_equal_box(p_rep, p_vs, M)
    scan[str(M)] = {"f_equal": bool(ok), "n_vertices": nv}
L3["equality_box_scan"] = scan
RES["L3"] = L3
print(f"[{time.time()-t0:.1f}s] L3 certificate: slots nonzero "
      f"{ {j: cert[str(j)]['nonzero_on_box'] for j in ('0','1')} }, sum-zero "
      f"{sum_ok} @{len(pts)} vertices, equality box: "
      f"{ {m: scan[m]['f_equal'] for m in scan} }", flush=True)
dump()

# ---------------- auxiliary: one λ128 tier-2 D-KILL re-verified two-engine
# (the record's first admitted candidate: D(unit 1 -> (0,1), b'=-3) on rep)

q_dkill = pc(p_rep)
q_dkill[0][1] = [F(0), F(1)]
q_dkill[1][1] = F(-3)
dk = two_engine_fcheck(p_rep, q_dkill, 2)
RES["aux_DKILL_recheck"] = {
    "move": "D(unit 1 -> (0,1), b'=-3) on rep @B2 (λ128 tier-2 admitted "
            "candidate, re-verified with this probe's own engines)",
    "fcheck": dk}
print(f"[{time.time()-t0:.1f}s] aux: the λ128 tier-2 D-KILL candidate "
      f"re-verified f-preserving @B2: {dk['ok']}", flush=True)

RES["meta"]["elapsed_seconds"] = time.time() - t0
dump()
print(f"[{time.time()-t0:.1f}s] DONE — results in results-l136.json", flush=True)
