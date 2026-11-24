#!/usr/bin/env python3
"""λ123 (unit 139) — H021 follow-on #2: the ROW-DIRECTION family
D(i; a′, b′) at [2,2,2,1] — the pure direction-change move, its exact
admission characterization C-D* (report.md §5: per-reader PWL equality
(ADM) + the visibility characterization (V), the non-vacuous admission
set conjectured EMPTY), the extended-extended atlas admission (§7), and
the 91-pair census re-run against the direction-obstructed residue
(86/88) under the frozen both-way bars (§8: BAR-VACUOUS-CHARACTERIZATION /
BAR-KILL-2 / BAR-RESIDUE-2).

Preregistration: report.md in this directory (skeleton + family +
conjecture C-D* IN FULL + frozen bars at commit 15f9073, BEFORE any
machine work; this implementation is the first post-freeze artifact).

Provenance (2026-11-21 night, all read-only):
- ALL λ117 census machinery below is COPIED VERBATIM from
  audits/lambda117-wall-repositioning/rewall_census.py (commit of the
  λ117 lane; which itself copies λ109/λ78 verbatim — the nested
  provenance notes preserved at each block): lcg/make_net/net_n,
  BOXLINES/line_point/exactly_equal, sha, pc/ser/deser/mk_net/
  net_to_params/first_nonzero, sigma/f_eval, kink_lines/box_lines/
  arrangement_vertices/e3_equal/e3_equal_box/e3_constant, l1_maxz/
  l2_vertex_set/l2_inactive_with/l2_inactive/l2_hmax, certified_M,
  rec/move_a1/move_a2/swap_l1/swap_l2/row3_l1/col_l1/row3_l2,
  _pipeline_round/pipeline/canon, invert_log/invert_log_keep_r/
  grid_points/verify_step/verify_chain, b_edges/bfs, load_pairs/
  build_params_of, battery (canon stability), r_move/neg_enters/
  cr_checkset/cr_eval/cr_star/tier_box/admit_R, wall_betas/
  BridgeBudget/r_bridge, active_dirs/all_dirs.
- REMOVED from the λ117 copy (recorded, per the λ123 skeleton §6): the
  λ117 derivation batteries battery_T1..T6 and the λ117 R-stream
  battery — λ117-specific verification batteries, superseded here by
  the λ123 batteries (T1′–T6′) and the λ123 D-stream battery; the
  λ117 R-machinery itself is re-verified in THIS run via the frozen
  λ117-baseline reproduction gates (report.md §7: the R-only census
  statuses must byte-reproduce 37/40/14, strict-54 5, kills 7/14 from
  the identical machinery + the frozen λ117 results.json cross-check).
- l78-fg-p1-verify2.py and probe_l92.py are NEVER imported (stateful
  module-level execution); profile.py (λ99) is imported read-only via
  importlib for par_key/build_params (explicitly SAFE per the λ109
  prompt); build_params() is called ONCE and the result indexed (the
  SINGLE-CALL rule).
- NEW in this lane (marked "NEW λ123"): the D-family block (d_move,
  the per-reader exact admission d_admit via reader kink-line vertex
  enumeration, the exact (V)-visibility classifier via convex-cell
  decomposition + halfplane clipping, the involution property), the
  D-bridge (§7 frozen scope: D-KILL + D-MATCH candidates alongside the
  λ117 wall-matching R candidates, depth ≤ 2, caps), the batteries
  T1′–T6′ (positive control first), the D stream battery with the
  declared pilot/fallback, the extended census + the λ117 R-only
  baseline gates + the frozen bar reading.

All arithmetic EXACT (fractions.Fraction). No floats in any verdict
path. CPU only. Read-only on the repo except this directory.
"""

import importlib.util
import itertools
import json
import hashlib
import time
import traceback
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

R = "/Users/yannikheizmann/github/research"
OUTD = R + "/audits/lambda123-row-direction"
SMOKE = __import__("os").environ.get("L123_SMOKE", "") == "1"

# ----------------------------------------------------------------------
# Machinery + profile loading (read-only importlib, the λ78 pattern)
# [copied verbatim from atlas_census.py l.46–64]
# ----------------------------------------------------------------------

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

t0 = time.time()
fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps
tropics = reps.tropics
print(f"[{time.time()-t0:.1f}s] machinery loaded (rp, reps, tropics)", flush=True)

profile = _load("profile_l99",
                R + "/audits/lambda99-h017-profile-seed/profile.py")
print(f"[{time.time()-t0:.1f}s] λ99 profile.py imported (par_key, build_params)", flush=True)

# ----------------------------------------------------------------------
# COPIED VERBATIM from audits/l78-fg-p1-verify2.py l.26–45 via
# atlas_census.py l.72–91 (λ78 stream convention; frozen-sub seed
# 20261120, fresh seed 20261122; raw 1-based index; module-level-
# executing original NEVER imported) — 2026-11-21.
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

# COPIED VERBATIM from audits/l78-fg-p1-verify2.py l.47–68 via
# atlas_census.py l.95–116 (λ78 exact machinery arrangement-vertex
# equality decision on [-2,2]^2) — E4. Line tuples (a,b,c) denote
# a·x + b·y + c = 0. — 2026-11-21.
BOXLINES = [(F(1), F(0), F(2)), (F(-1), F(0), F(2)),
            (F(0), F(1), F(2)), (F(0), F(-1), F(2))]

def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    return ((b1 * c2 - b2 * c1) / det, (a2 * c1 - a1 * c2) / det)

def exactly_equal(n1, n2, w1=None, w2=None):
    if w1 is None: w1 = [tuple(x) for x in reps.build(n1)["region"]["walls"]]
    if w2 is None: w2 = [tuple(x) for x in reps.build(n2)["region"]["walls"]]
    lines = set(w1) | set(w2) | set(BOXLINES)
    seen = set()
    for p, q in combinations(lines, 2):
        pt = line_point(p, q)
        if pt is None or pt in seen: continue
        if any(abs(v) > 2 for v in pt): continue
        seen.add(pt)
        if rp.forward(n1, pt)[0][0] != rp.forward(n2, pt)[0][0]:
            return False, str(pt)
    return True, len(seen)

# COPIED VERBATIM from audits/l78-fg-p1-audit.py via atlas_census.py
# l.118–121 (λ78 func_key sha). — 2026-11-21.
def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

# ----------------------------------------------------------------------
# Params representation: (W1, b1, W2, b2, outw) — nested lists of F.
# [copied verbatim from atlas_census.py l.127–159]
# ----------------------------------------------------------------------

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

def net_to_params(net):
    (W1, b1), (W2, b2), (outw_rows, ob) = net.layers
    return ([[F(x) for x in r] for r in W1], [F(x) for x in b1],
            [[F(x) for x in r] for r in W2], [F(x) for x in b2],
            [F(x) for x in outw_rows[0]])

def first_nonzero(u):
    for k in range(len(u)):
        if u[k] != 0:
            return k
    return None

# ----------------------------------------------------------------------
# Engine E1: this lane's own exact forward evaluator (independent).
# [copied verbatim from atlas_census.py l.165–172]
# ----------------------------------------------------------------------

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x[0] + W1[i][1] * x[1] + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

# ----------------------------------------------------------------------
# Engine E3: independent exact on-box decision (arrangement-vertex
# test; reimplemented from the λ78 argument).
# [copied verbatim from atlas_census.py l.179–238; e3_equal_box is the
#  same argument generalized to [-L,L]^2 (NEW λ117), used only for
#  declared battery global checks]
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Exact box-activity certificates.
# [copied verbatim from atlas_census.py l.245–278]
# ----------------------------------------------------------------------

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

def l2_hmax(p, i, Mt):
    """max over box of h_i (for canonical B2 revival targets)."""
    W1, b1 = p[0], p[1]
    m = l1_maxz((W1[i][0], W1[i][1], b1[i]), Mt)
    return m if m > 0 else F(0)

# ----------------------------------------------------------------------
# Certified box (tropics) — memoized. Returns scalar M (SECOND element
# of tropics.certified_box(net) = (constraints, M)).
# [copied verbatim from atlas_census.py l.285–291]
# ----------------------------------------------------------------------

_Mc_cache = {}

def certified_M(p):
    s = ser(p)
    if s not in _Mc_cache:
        _Mc_cache[s] = tropics.certified_box(mk_net(p))[1]
    return _Mc_cache[s]

# ----------------------------------------------------------------------
# The atlas move inventory (λ109 declared moves; see λ109 report §4).
# [copied verbatim from atlas_census.py l.299–341]
# ----------------------------------------------------------------------

def rec(t, desc, pb, pa):
    return {"t": t, "desc": desc, "b": ser(pb), "a": ser(pa)}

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

def row3_l1(p, i):
    return (p[0][i][0], p[0][i][1], p[1][i])

def col_l1(p, i):
    return (p[2][0][i], p[2][1][i])

def row3_l2(p, j):
    return (p[2][j][0], p[2][j][1], p[3][j])

# ----------------------------------------------------------------------
# canon_tier: the canonicalization pipeline (λ109 report §5 + L-A).
# [copied verbatim from atlas_census.py l.347–496]
# ----------------------------------------------------------------------

def _pipeline_round(p, Mt):
    """One canonicalization round under the declared moves, with every
    transformation logged. Returns (new_params, log)."""
    log = []

    def step(newp, t, desc):
        log.append(rec(t, desc, p_cur[0], newp))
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
            log.append(rec("A4", "L2 gauge permutation preamble", p, p0))
        q, lg = pipeline(p0, Mt, tier)
        log.extend(lg)
        s = ser(q)
        if best is None or s < best[2]:
            best = (q, log, s)
    return best  # (params, log, serial)

# ----------------------------------------------------------------------
# Chain assembly + step verification (E1/E2/E3; report §7; the λ109
# standard, binding). [verify_step/verify_chain copied verbatim from
# atlas_census.py l.503–559]
# ----------------------------------------------------------------------

def invert_log(log):
    out = []
    for r in reversed(log):
        out.append({"t": "inv:" + r["t"], "desc": "inverse of " + r["desc"],
                    "b": r["a"], "a": r["b"]})
    return out

# NEW λ117: R records carry the C-R* certificate + (unit, β); the inverse
# of an R step is certified VIA THE INVOLUTION at the forward move's
# before-state, so the inverted record must KEEP the forward metadata
# (the λ109 invert_log, verbatim above, drops unknown keys).
# NEW λ123: D records carry the C-D* certificate + (unit, a′, b′) with the
# same involution convention (the pure D admission decision is symmetric:
# g_j = g_j′ — the inverse's certificate is the forward certificate).
def invert_log_keep_r(log):
    out = []
    for r in reversed(log):
        ir = {"t": "inv:" + r["t"], "desc": "inverse of " + r["desc"],
              "b": r["a"], "a": r["b"]}
        if r["t"] == "R":
            ir["unit"] = r["unit"]
            ir["beta"] = r["beta"]
            ir["cert"] = r["cert"]
        if r["t"] == "D":
            ir["unit"] = r["unit"]
            ir["ap"] = r["ap"]
            ir["bp"] = r["bp"]
            ir["cert"] = r["cert"]
        out.append(ir)
    return out

def grid_points(M, n):
    step = 2 * M / F(n - 1)
    return [(F(-M) + i * step, F(-M) + j * step)
            for i in range(n) for j in range(n)]

def verify_step(rb, ra, tier):
    """Verify one chain step: f(before) = f(after) EXACTLY on the step's
    admission box (E1 own evaluator grids + E2 machinery grid) and on
    the ground-truth box (E3 exact arrangement decision)."""
    if tier == "C":
        Mt = certified_M(rb)
    elif tier == "4":
        Mt = F(4)
    else:
        Mt = F(2)
    res = {"tier": tier, "Mt": str(Mt)}
    pts = grid_points(Mt, 17) + grid_points(Mt, 33)
    e1 = sum(1 for x in pts if f_eval(rb, x) != f_eval(ra, x))
    res["E1_grid_mismatch"] = e1
    nb, na = mk_net(rb), mk_net(ra)
    e2 = dis = 0
    for x in grid_points(Mt, 17):
        vb = rp.forward(nb, x)[0][0]
        va = rp.forward(na, x)[0][0]
        if vb != va:
            e2 += 1
        if vb != f_eval(rb, x) or va != f_eval(ra, x):
            dis += 1
    res["E2_grid_mismatch"] = e2
    res["E2_engine_disagree"] = dis
    ok3, nv, _ = e3_equal(rb, ra)
    res["E3_box_equal"] = bool(ok3)
    res["E3_vertices"] = nv
    res["data_mismatch_4box_17"] = sum(
        1 for x in grid_points(4, 17) if f_eval(rb, x) != f_eval(ra, x))
    ok = (e1 == 0 and e2 == 0 and dis == 0 and ok3)
    return ok, res

def verify_chain(chain, tier):
    """chain: list of records with b/a serialized params. Returns
    (all_ok, per-step results)."""
    steps = []
    ok_all = True
    for r in chain:
        pb = deser(r["b"]); pa = deser(r["a"])
        ok, res = verify_step(pb, pa, tier)
        res["move"] = r["t"]; res["desc"] = r["desc"]
        steps.append(res)
        ok_all = ok_all and ok
    return ok_all, steps

# ----------------------------------------------------------------------
# Bounded status-move BFS (λ109 report §5).
# [copied verbatim from atlas_census.py l.568–668]
# ----------------------------------------------------------------------

def b_edges(sp, other, tier):
    """Admissible B-family edges from canonical state sp toward the
    other side's canon 'other'. Returns (target_params, record,
    invertible_at_tier)."""
    out = []
    if tier == "C":
        Mt = certified_M(sp)
    elif tier == "4":
        Mt = F(4)
    else:
        Mt = F(2)
    # --- L1 units
    for i in range(2):
        u = row3_l1(sp, i)
        dead = (u == (0, 0, 0))
        inactive = dead or l1_maxz(u, Mt) <= 0
        if not inactive:
            continue
        if not dead:
            q = pc(sp)
            q[0][i] = [F(0), F(0)]; q[1][i] = F(0)
            q[2][0][i] = F(0); q[2][1][i] = F(0)
            out.append((q, {"t": "B1-kill", "desc": f"BFS B1 kill L1 unit {i}",
                            "b": ser(sp), "a": ser(q)}, True))
        # targeted revivals (other side's rows, if inactive on THIS box)
        for i2 in range(2):
            orow = row3_l1(other, i2)
            if orow == (0, 0, 0):
                continue
            if l1_maxz(orow, Mt) > 0:
                continue
            q = pc(sp)
            q[0][i] = [orow[0], orow[1]]; q[1][i] = orow[2]
            q[2][0][i] = other[2][0][i2]; q[2][1][i] = other[2][1][i2]
            out.append((q, {"t": "B1-revive-to",
                            "desc": f"BFS B1 revive L1 unit {i} to other's unit {i2}",
                            "b": ser(sp), "a": ser(q)}, False))
        # canonical revival (column 0)
        q = pc(sp)
        q[0][i] = [F(1), F(0)]; q[1][i] = -(Mt + 1)
        q[2][0][i] = F(0); q[2][1][i] = F(0)
        out.append((q, {"t": "B1-revive",
                        "desc": f"BFS B1 canonical revival L1 unit {i}",
                        "b": ser(sp), "a": ser(q)}, False))
    # --- L2 units
    for j in range(2):
        if not l2_inactive(sp, j, Mt):
            continue
        if row3_l2(sp, j) != (0, 0, 0):
            q = pc(sp)
            q[2][j] = [F(0), F(0)]; q[3][j] = F(0); q[4][j] = F(0)
            out.append((q, {"t": "B2-kill", "desc": f"BFS B2 kill L2 unit {j}",
                            "b": ser(sp), "a": ser(q)}, True))
        for j2 in range(2):
            orow2 = (other[2][j2][0], other[2][j2][1])
            ob2 = other[3][j2]
            if (orow2, ob2) == ((0, 0), 0):
                continue
            if not l2_inactive_with(sp, orow2, ob2, Mt):
                continue
            q = pc(sp)
            q[2][j] = [orow2[0], orow2[1]]; q[3][j] = ob2
            q[4][j] = other[4][j2]
            out.append((q, {"t": "B2-revive-to",
                            "desc": f"BFS B2 revive L2 unit {j} to other's unit {j2}",
                            "b": ser(sp), "a": ser(q)}, False))
        # canonical L2 revival (outw 0)
        H = max(l2_hmax(sp, 0, Mt), l2_hmax(sp, 1, Mt))
        q = pc(sp)
        q[2][j] = [F(1), F(0)]; q[3][j] = -(H + 1); q[4][j] = F(0)
        out.append((q, {"t": "B2-revive",
                        "desc": f"BFS B2 canonical revival L2 unit {j}",
                        "b": ser(sp), "a": ser(q)}, False))
    return out

def bfs(start_params, other_params, tier, invertible_only, max_depth=3, cap=500):
    """Forward BFS over B-edges. Returns {canonical_serial: path} for
    all states within depth max_depth (path = list of records)."""
    c0, log0, s0 = canon(start_params, tier)
    found = {s0: []}
    frontier = [(c0, [])]
    explored = 0
    for depth in range(max_depth):
        nxt = []
        for (sp, path) in frontier:
            for (q, r, inv) in b_edges(sp, other_params, tier):
                if invertible_only and not inv:
                    continue
                cq, clog, cs = canon(q, tier)
                if cs in found:
                    continue
                full = path + [r] + clog
                found[cs] = full
                explored += 1
                nxt.append((cq, full))
                if explored >= cap:
                    return found, True
        frontier = nxt
        if not frontier:
            break
    return found, False

# ----------------------------------------------------------------------
# Ground truth loading. [copied verbatim from atlas_census.py l.674–687]
# ----------------------------------------------------------------------

def load_pairs():
    hunt = json.load(open(R + "/audits/l78-fg-p1-audit-results.json"))["hunt"]
    splits = sorted(hunt["split_groups_equal_fp_diff_fk"], key=lambda g: -g["size"])
    pairs = []
    for grp in splits[:12]:
        members = grp["members"]
        rep = members[0]
        for m in members[1:12]:
            pairs.append({"fp": grp["fp"], "rep": rep, "vs": m})
    return pairs

def build_params_of(src, n):
    seed = 20261120 if src == "frozen-sub" else 20261122
    return net_to_params(net_n(seed, n))

# ----------------------------------------------------------------------
# Canon stability battery (λ109 integrity gate).
# [copied verbatim from atlas_census.py l.693–812]
# ----------------------------------------------------------------------

def battery():
    """canon(T(N)) must byte-equal canon(N) for every declared move T
    on strata covering all move types. Any failure is a loud FAIL."""
    results = []
    fails = 0
    # strata samples: a few frozen nets + synthetic degenerate cases
    samples = [build_params_of("frozen-sub", n) for n in (7, 197, 137, 542, 44)]
    # synthetic: dead row + proper row (P2b), tied rows (kappa>0),
    # const-dead, grazing row, non-live L2, zero-column L1.
    base = samples[0]
    p2b = pc(base); p2b[0][1] = [F(0), F(0)]; p2b[1][1] = F(0)
    tied = pc(base); tied[0][1] = [2 * base[0][0][0], 2 * base[0][0][1]]
    tied[1][1] = 2 * base[1][0]
    cdead = pc(base); cdead[0][1] = [F(0), F(0)]; cdead[1][1] = F(-1)
    graz = pc(base); graz[0][1] = [F(1), F(0)]; graz[1][1] = F(-2)
    nlive = pc(base); nlive[4][1] = F(0); nlive[2][1] = [F(3), F(-1)]
    zcol = pc(base); zcol[2][0][1] = F(0); zcol[2][1][1] = F(0)
    H2 = l2_hmax(base, 0, F(2))
    l2inact = pc(base)
    l2inact[2][1] = [F(1), F(0)]; l2inact[3][1] = -(H2 + 1); l2inact[4][1] = F(5)
    samples += [p2b, tied, cdead, graz, nlive, zcol, l2inact]

    def check(p, tier, desc):
        nonlocal fails
        c = canon(p, tier)[2]
        results.append((desc, tier, c[:16]))
        return c

    for idx, s in enumerate(samples):
        for tier in ("C", "4", "2"):
            c0 = check(s, tier, f"sample{idx}")
            # A1 positive rescales
            for (i, c) in ((0, F(3)), (1, F(1, 3)), (1, F(5, 7))):
                if row3_l1(s, i) != (0, 0, 0):
                    g = move_a1(s, i, c)
                    if canon(g, tier)[2] != c0:
                        fails += 1
                        print(f"  BATTERY FAIL: A1 sample{idx} tier{tier} unit{i} c={c}", flush=True)
            # A2 rescales
            for (j, d) in ((0, F(2)), (1, F(1, 5))):
                g = move_a2(s, j, d)
                if canon(g, tier)[2] != c0:
                    fails += 1
                    print(f"  BATTERY FAIL: A2 sample{idx} tier{tier} unit{j} d={d}", flush=True)
            # A3/A4 permutations
            if canon(swap_l1(s), tier)[2] != c0:
                fails += 1; print(f"  BATTERY FAIL: A3 sample{idx} tier{tier}", flush=True)
            if canon(swap_l2(s), tier)[2] != c0:
                fails += 1; print(f"  BATTERY FAIL: A4 sample{idx} tier{tier}", flush=True)
            # A5: dead-unit column (p2b sample)
            if s is p2b or (s[0][1] == [0, 0] and s[1][1] == 0):
                g = pc(s); g[2][0][1] = F(2); g[2][1][1] = F(-1)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A5 sample{idx} tier{tier}", flush=True)
            # A6: const-dead -> dead
            if s is cdead or ((s[0][1][0], s[0][1][1]) == (0, 0) and s[1][1] < 0):
                g = pc(s); g[1][1] = F(0)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A6 sample{idx} tier{tier}", flush=True)
            # A7 shear on raw kappa>0 proportional rows (t, -t/kappa)
            u0 = row3_l1(s, 0); u1 = row3_l1(s, 1)
            if u0 != (0, 0, 0) and u1 != (0, 0, 0):
                k = first_nonzero(u0)
                if u1[k] != 0:
                    kap = u1[k] / u0[k]
                    if kap > 0 and all(u1[i] == kap * u0[i] for i in range(3)):
                        g = pc(s)
                        t = F(2)
                        for j in range(2):
                            g[2][j][0] = g[2][j][0] + t
                            g[2][j][1] = g[2][j][1] - t / kap
                        if canon(g, tier)[2] != c0:
                            fails += 1
                            print(f"  BATTERY FAIL: A7 sample{idx} tier{tier}", flush=True)
            # A11: non-live L2 row change
            if s is nlive or s[4][1] == 0:
                g = pc(s); g[2][1] = [F(7), F(-3)]; g[3][1] = F(2)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A11 sample{idx} tier{tier}", flush=True)
            # A12: zero-column L1 row change
            if s is zcol or col_l1(s, 1) == (0, 0):
                g = pc(s); g[0][1] = [F(2), F(1)]; g[1][1] = F(1)
                if canon(g, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A12 sample{idx} tier{tier}", flush=True)
            # A8/A9: dead/const-dead L2 outw and bias
            g = pc(s)
            if (g[2][1][0], g[2][1][1]) == (0, 0) and g[3][1] <= 0 and g[4][1] != 0:
                h = pc(g); h[4][1] = F(4)  # A8 direction on a dead unit: outw change
                if canon(h, tier)[2] != c0:
                    fails += 1; print(f"  BATTERY FAIL: A8 sample{idx} tier{tier}", flush=True)
            # A10: tied L2 rows shear (construct kappa=2 tied pair, then
            # outw shear (outw0+t, outw1-t/2) — f-preserving, canon stable)
            g = pc(s)
            g[2][1] = [2 * g[2][0][0], 2 * g[2][0][1]]; g[3][1] = 2 * g[3][0]
            h = pc(g); t = F(1)
            h[4][0] = g[4][0] + t; h[4][1] = g[4][1] - t / 2
            if canon(h, tier)[2] != canon(g, tier)[2]:
                fails += 1; print(f"  BATTERY FAIL: A10 sample{idx} tier{tier}", flush=True)
            # B1 tier moves: grazing sample at tier 2 (kill + column freedom)
            if s is graz and tier == "2":
                g = pc(s); g[2][0][1] = F(5); g[2][1][1] = F(-2)  # column over grazing
                if canon(g, "2")[2] != c0:
                    fails += 1; print("  BATTERY FAIL: B1-column sample graz tier2", flush=True)
                k = pc(s); k[0][1] = [F(0), F(0)]; k[1][1] = F(0)
                k[2][0][1] = F(0); k[2][1][1] = F(0)
                if canon(k, "2")[2] != c0:
                    fails += 1; print("  BATTERY FAIL: B1-kill sample graz tier2", flush=True)
            # B2 tier move: tier-inactive L2 unit (synthetic, tier 2)
            if tier == "2":
                H = l2_hmax(s, 0, F(2))
                g = pc(s)
                g[2][1] = [F(1), F(0)]; g[3][1] = -(H + 1); g[4][1] = F(5)
                if canon(g, "2")[2] != c0:
                    # only a legal B2 inactivity if outw[1] unit is inactive
                    # in BOTH configurations — verify before declaring FAIL
                    if l2_inactive(g, 1, F(2)) and l2_inactive(s, 1, F(2)):
                        fails += 1
                        print(f"  BATTERY FAIL: B2 sample{idx} tier2", flush=True)
    print(f"battery: {len(samples)} samples x 3 tiers, FAILS = {fails}", flush=True)
    return fails

# ======================================================================
# NEW λ117 — THE R-FAMILY BLOCK (report.md §3, §5; C-R* per L-B)
# ======================================================================

def r_move(p, i, beta):
    """R(i, β) (§3): b1[i] → b1[i]+β; b2[j] → b2[j] − W2[j][i]·β for
    BOTH j. Nothing else changes (the compensation amount is forced by
    the R+ identity (I))."""
    q = pc(p)
    q[1][i] = q[1][i] + beta
    for j in range(2):
        q[3][j] = q[3][j] - q[2][j][i] * beta
    return q

def neg_enters(v, a, Mt):
    """L-B exact tangent-cone test: does the {z<0} side ENTER the box
    [−Mt,Mt]² at the z=0 point v (row a ≠ (0,0))?  v ∈ closure({z<0}∩B)
    iff some tangent direction u of B at v has a·u < 0; per coordinate:
    v_k = Mt ⇒ u_k ≤ 0 (enters iff a_k > 0); v_k = −Mt ⇒ u_k ≥ 0
    (enters iff a_k < 0); otherwise u_k free (enters iff a_k ≠ 0)."""
    for k in range(2):
        ak = a[k]; vk = v[k]
        if vk == Mt:
            if ak > 0:
                return True
        elif vk == -Mt:
            if ak < 0:
                return True
        else:
            if ak != 0:
                return True
    return False

def cr_checkset(p, i, beta, Mt, closure=True):
    """The exact arrangement-vertex check set: vertices of
    closure({z<0}∩[−Mt,Mt]²) (C-R*, L-B) — closure=False gives the
    frozen §5 closed-domain set {z≤0}∩box (kept for the L-B
    falsification record).  Lines (a,b,c) denote a·x + b·y + c = 0
    (the λ78/λ109 convention, verified here first-hand)."""
    W1, b1 = p[0], p[1]
    a0, a1 = W1[i][0], W1[i][1]
    lines = []
    if (a0, a1) != (0, 0):
        lines.append((a0, a1, b1[i]))            # z = 0 wall
        if beta != 0:
            lines.append((a0, a1, b1[i] + beta))  # z = −β wall
    oa0, oa1 = W1[1 - i][0], W1[1 - i][1]
    if (oa0, oa1) != (0, 0):
        lines.append((oa0, oa1, b1[1 - i]))       # the (1−i)-unit wall
    sel = []
    for v in arrangement_vertices(lines, Mt):
        z = a0 * v[0] + a1 * v[1] + b1[i]
        if z < 0:
            sel.append(v)
        elif z == 0 and (a0, a1) != (0, 0):
            if (not closure) or neg_enters(v, (a0, a1), Mt):
                sel.append(v)
    return sel

def cr_eval(p, i, j, beta, v):
    """(s_j, F2_j, z) at point v (F2 = s_j + c_j·(σ(z+β)−β), the new
    pre-activation on {z ≤ 0})."""
    W1, b1, W2, b2, outw = p
    z_oth = W1[1 - i][0] * v[0] + W1[1 - i][1] * v[1] + b1[1 - i]
    s = W2[j][1 - i] * sigma(z_oth) + b2[j]
    z = W1[i][0] * v[0] + W1[i][1] * v[1] + b1[i]
    f2 = s + W2[j][i] * (sigma(z + beta) - beta)
    return s, f2, z

def cr_star(p, i, beta, Mt, closure=True):
    """C-R* admission decision for β ≥ 0 at box [−Mt,Mt]² (§5 + L-B):
    R(i,β) preserves f on B iff for every LIVE reader j (outw[j]≠0,
    c_j=W2[j][i]≠0) both (1) s_j ≤ 0 and (2) s_j + c_j(σ(z+β)−β) ≤ 0
    hold on closure({z<0}∩B); decided exactly at the arrangement
    vertices.  closure=False runs the frozen §5 closed-domain form
    (the L-B record).  Returns (admitted, cert)."""
    assert beta >= 0
    W1, b1, W2, b2, outw = p
    pts = cr_checkset(p, i, beta, Mt, closure)
    cert = {"unit": i, "beta": str(beta), "Mt": str(Mt),
            "n_check": len(pts), "readers": {},
            "domain": "closure{z<0} (C-R*)" if closure else "closed{z<=0} (frozen C-R)"}
    admitted = True
    any_live = False
    for j in range(2):
        c_j = W2[j][i]
        if outw[j] == 0 or c_j == 0:
            continue
        any_live = True
        max_s = max_f2 = None
        arg = None
        arg_z = None
        arg_s = None
        arg_s_z = None
        for v in pts:
            s, f2, z = cr_eval(p, i, j, beta, v)
            if max_s is None or s > max_s:
                max_s = s; arg_s = v; arg_s_z = z
            if max_f2 is None or f2 > max_f2:
                max_f2 = f2; arg = v; arg_z = z
        viol = bool(pts) and (max_s > 0 or max_f2 > 0)
        clause = None
        if viol:
            admitted = False
            clause = "(1) s_j>0" if max_s > 0 else "(2) s_j+c_j(σ(z+β)−β)>0"
        cert["readers"][str(j)] = {
            "c": str(c_j),
            "max_s": None if max_s is None else str(max_s),
            "max_f2": None if max_f2 is None else str(max_f2),
            "violated": viol, "clause": clause,
            "argmax": None if arg is None else [str(arg[0]), str(arg[1])],
            "argmax_z": None if arg_z is None else str(arg_z),
            "argmax_s": None if arg_s is None else [str(arg_s[0]), str(arg_s[1])],
            "argmax_s_z": None if arg_s_z is None else str(arg_s_z),
        }
    cert["vacuous"] = (not any_live) or (not pts)
    cert["any_live_reader"] = any_live
    return admitted, cert

def tier_box(p, tier):
    if tier == "C":
        return certified_M(p)
    if tier == "4":
        return F(4)
    if tier == "2":
        return F(2)
    raise ValueError(tier)

def admit_R(p, i, beta, box):
    """Admission of R(i, β) under C-R* (§7).  box: a Fraction M (fixed
    box) or a tier name; at tier C the box is certified_M(p) — the
    admission box of the PRE-MOVE net (the λ109 step convention, also
    the box verify_step uses; with a fixed box the involution (S2) is
    then exact: f(p)=f(p·R) on B ⟺ C-R* for −β at p·R on B).
    β < 0 is decided by evaluating C-R* for −β at p·R(i,β) (the frozen
    §7 involution clause).  Returns (admitted, cert)."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    if beta >= 0:
        ok, cert = cr_star(p, i, beta, Mt)
        cert["direction"] = "direct"
        cert["evaluated_at"] = ser(p)
    else:
        q = r_move(p, i, beta)
        ok, cert = cr_star(q, i, -beta, Mt)
        cert["direction"] = "involution (S2)"
        cert["evaluated_at"] = ser(q)
    cert["before"] = ser(p)
    cert["box"] = str(Mt)
    return ok, cert

# ======================================================================
# NEW λ117 — the wall-matching bridge search (§7 frozen scope)
# ======================================================================

def wall_betas(src, tgt):
    """Wall-matching candidates (§7): slide a source unit's wall LINE
    onto a wall line of a unit of the target state.  Direction parts
    proportional with μ (target row = μ·source row, componentwise);
    β = b_target/μ − b_source (the skeleton's formula, verified here:
    source wall {a_s·x + b_s + β = 0} = {a_t·x + b_t = 0} needs
    (b_s+β)/μ = b_t).  β = 0 skipped.  Returns [(i, beta, target_k)]."""
    out = []
    for i in range(2):
        sa = (src[0][i][0], src[0][i][1])
        if sa == (0, 0):
            continue
        sb = src[1][i]
        for k in range(2):
            ta = (tgt[0][k][0], tgt[0][k][1])
            if ta == (0, 0):
                continue
            tb = tgt[1][k]
            mu = None
            okp = True
            for c in range(2):
                if sa[c] != 0:
                    m = ta[c] / sa[c]
                    if mu is None:
                        mu = m
                    elif mu != m:
                        okp = False
                        break
                else:
                    if ta[c] != 0:
                        okp = False
                        break
            if not okp or mu is None or mu == 0:
                continue
            beta = tb / mu - sb
            if beta == 0:
                continue
            out.append((i, beta, k))
    return out

class BridgeBudget:
    """Loud, never-silent caps (§7): ≤200 admission checks, ≤60 canon
    calls, ≤12 explored states per level per (pair, tier, side)."""
    def __init__(self):
        self.adm = 0
        self.canon = 0
        self.ADM_CAP = 200
        self.CANON_CAP = 60
        self.adm_capped = False
        self.canon_capped = False
        self.state_capped = {"A": False, "B": False}

def r_bridge(pa, pb, tier):
    """The §7 frozen-scope R-bridge search between sides A (params pa)
    and B (params pb) at the tier.  Levels 0/1/2 per side; level-0 states
    = {raw, canon}; level-1 targets = the other side's level-0 states;
    level-2 targets = the other side's level-1 (raw + canon) states
    ("the other side's depth-1 bridged canonical states' walls").
    Meet = equality of canonical forms (or raw params).  Returns
    (found, chain_or_None, info)."""
    bud = BridgeBudget()
    info = {"admission_checks": 0, "canon_calls": 0, "candidates": 0,
            "admitted_moves": 0, "clause1_rejects": 0, "clause2_rejects": 0,
            "adm_capped": False, "canon_capped": False,
            "state_capped_A": False, "state_capped_B": False,
            "levels": {}}

    def canon_counted(p):
        if bud.canon >= bud.CANON_CAP:
            bud.canon_capped = True
            return None
        bud.canon += 1
        info["canon_calls"] = bud.canon
        return canon(p, tier)

    sides = {}
    for side, p0 in (("A", pa), ("B", pb)):
        c = canon_counted(p0)
        if c is None:
            info["canon_capped"] = True
            return False, None, info
        # level-0 source states = {raw, canon} — BOTH are R-move sources
        raw_node = {"raw": p0, "path": [], "cser": c[2], "cpath": list(c[1])}
        nodes = [raw_node]
        if c[2] != ser(p0):
            canon_node = {"raw": c[0], "path": list(c[1]),
                          "cser": c[2], "cpath": []}
            nodes.append(canon_node)
        sides[side] = {"level": [nodes], "seen_raw": {ser(p0), c[2]},
                       "all": list(nodes)}

    def meet_check():
        for na in sides["A"]["all"]:
            for nb in sides["B"]["all"]:
                if na["cser"] is not None and na["cser"] == nb["cser"]:
                    return ("canon", na, nb)
                if ser(na["raw"]) == ser(nb["raw"]):
                    return ("raw", na, nb)
        return None

    def expand(side, other, src_nodes, tgt_nodes):
        """One level of R-moves. Returns new nodes (raw + canon)."""
        new = []
        for node in src_nodes:
            for tgt in tgt_nodes:
                for (i, beta, k) in wall_betas(node["raw"], tgt["raw"]):
                    info["candidates"] += 1
                    if bud.adm >= bud.ADM_CAP:
                        bud.adm_capped = True
                        return new
                    bud.adm += 1
                    info["admission_checks"] = bud.adm
                    ok, cert = admit_R(node["raw"], i, beta, tier)
                    if not ok:
                        for rj in cert["readers"].values():
                            if rj["violated"]:
                                if rj["clause"] and rj["clause"].startswith("(1)"):
                                    info["clause1_rejects"] += 1
                                else:
                                    info["clause2_rejects"] += 1
                        continue
                    info["admitted_moves"] += 1
                    q = r_move(node["raw"], i, beta)
                    qs = ser(q)
                    if qs in sides[side]["seen_raw"]:
                        continue
                    rrec = {"t": "R", "desc": f"R(unit {i}, beta {beta}) "
                            f"[wall-matching onto other unit {k}]",
                            "b": ser(node["raw"]), "a": qs,
                            "unit": i, "beta": str(beta), "cert": cert}
                    cq = canon_counted(q)
                    if cq is None:
                        # canon budget exhausted: keep the raw node only
                        nn = {"raw": q, "path": node["path"] + [rrec],
                              "cser": None, "cpath": None}
                        new.append(nn)
                        continue
                    sides[side]["seen_raw"].add(qs)
                    nn = {"raw": q, "path": node["path"] + [rrec],
                          "cser": cq[2], "cpath": list(cq[1])}
                    sides[side]["seen_raw"].add(cq[2])
                    new.append(nn)
                    if len(new) >= 12:
                        bud.state_capped[side] = True
                        info["state_capped_" + side] = True
                        return new
        return new

    for level in (1, 2):
        for side, other in (("A", "B"), ("B", "A")):
            src = sides[side]["level"][-1]
            tgt = sides[other]["all"]
            new = expand(side, other, src, tgt)
            if new:
                sides[side]["level"].append(new)
                sides[side]["all"].extend(new)
            info["levels"][f"L{level}{side}"] = len(new)
        m = meet_check()
        if m is not None:
            kind, na, nb = m
            if kind == "canon":
                chainA = na["path"] + list(na["cpath"])
                chainB = nb["path"] + list(nb["cpath"])
            else:
                chainA = list(na["path"])
                chainB = list(nb["path"])
            chain = chainA + invert_log_keep_r(chainB)
            for k2 in range(len(chain) - 1):
                if chain[k2]["a"] != chain[k2 + 1]["b"]:
                    info["CONTIGUITY_FAIL"] = f"step {k2}"
                    return False, None, info
            info["adm_capped"] = bud.adm_capped
            info["canon_capped"] = bud.canon_capped
            return True, chain, info

    info["adm_capped"] = bud.adm_capped
    info["canon_capped"] = bud.canon_capped
    return False, None, info


def active_dirs(p, Mt):
    """Normalized DIRECTION multiset of the box-active L1 rows (the
    λ109 obstruction witness engine, direction-only variant)."""
    def norm_shape(u):
        k = first_nonzero(u)
        if k is None:
            return u
        c = F(1) / abs(u[k])
        return tuple(c * x for x in u)
    return sorted(norm_shape((p[0][i][0], p[0][i][1])) for i in range(2)
                  if (p[0][i][0], p[0][i][1]) != (0, 0)
                  and l1_maxz(row3_l1(p, i), Mt) > 0)

def all_dirs(*ps):
    """All nonzero row directions of the given states (normalized)."""
    def norm_shape(u):
        k = first_nonzero(u)
        if k is None:
            return u
        c = F(1) / abs(u[k])
        return tuple(c * x for x in u)
    out = set()
    for p in ps:
        for i in range(2):
            a = (p[0][i][0], p[0][i][1])
            if a != (0, 0):
                out.add(norm_shape(a))
    return out

# ======================================================================
# NEW λ123 — THE D-FAMILY BLOCK (report.md §3–§7; C-D* per §5)
# ======================================================================

def d_move(p, i, ap, bp):
    """D(i; a′, b′) (§3): (W1[i], b1[i]) := (a′, b′); NOTHING else
    changes (the pure form — c_j and s_j are move-invariant)."""
    q = pc(p)
    q[0][i] = [F(ap[0]), F(ap[1])]
    q[1][i] = F(bp)
    return q

def rows_parallel(a, b):
    return a[0] * b[1] - a[1] * b[0] == 0

def genuine_dir_change(p, i, ap):
    """The declared genuineness test (§3): a′ ≠ (0,0) and a′ not a
    scalar multiple of a (the a = (0,0) revival case is genuine)."""
    ap = (F(ap[0]), F(ap[1]))
    if ap == (F(0), F(0)):
        return False
    a = (p[0][i][0], p[0][i][1])
    if a == (F(0), F(0)):
        return True
    return not rows_parallel(a, ap)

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

def d_admit_reader(p, q, j, Mt):
    """C-D* (ADM) clause for one live reader j: g_j = g_j′ on
    [−Mt,Mt]², decided exactly at the arrangement vertices of the
    combined reader kink lines (both states) ∩ box (the λ78/λ109 E3
    argument per reader: the difference is affine per cell, so it
    vanishes on the box iff it vanishes at all in-box vertices)."""
    lines = reader_lines(p, j) + reader_lines(q, j)
    pts = arrangement_vertices(lines, Mt)
    bad = None
    for x in pts:
        if g_eval(p, j, x) != g_eval(q, j, x):
            bad = x
            break
    return bad is None, len(pts), bad

def d_admit(p, i, ap, bp, box):
    """C-D* (ADM) admission of D(i; a′, b′) at the box (a Fraction M or
    a tier name; tier C: the PRE-move net's certified box, the λ109
    convention).  The decision is symmetric (g_j = g_j′), hence an
    involution: the inverse move's certificate is the forward one,
    re-checked at the forward before-state (the inv:R lesson, inv:D)."""
    if isinstance(box, str):
        Mt = tier_box(p, box)
    else:
        Mt = F(box)
    q = d_move(p, i, ap, bp)
    W1, b1, W2, b2, outw = p
    cert = {"unit": i, "ap": [str(ap[0]), str(ap[1])], "bp": str(bp),
            "Mt": str(Mt), "readers": {}, "live_readers": 0,
            "n_check": 0, "kind": None}
    admitted = True
    for j in range(2):
        c_j = W2[j][i]
        if outw[j] == 0 or c_j == 0:
            continue
        cert["live_readers"] += 1
        ok, nv, bad = d_admit_reader(p, q, j, Mt)
        cert["readers"][str(j)] = {
            "c": str(c_j), "equal": bool(ok), "n_vertices": nv,
            "bad_vertex": None if bad is None else [str(bad[0]), str(bad[1])]}
        cert["n_check"] += nv
        if not ok:
            admitted = False
    cert["vacuous"] = cert["live_readers"] == 0
    cert["before"] = ser(p)
    cert["box"] = str(Mt)
    return admitted, cert

# --- exact convex-polygon utilities for the (V)-classifier (§4/§5) ---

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
    pre > 0.  (Proof §4: 2D Q ⇒ {pre > 0}∩rel-int(Q) is a nonempty
    plane-open subset of int(B), and z_i > 0 somewhere in it because an
    affine z_i ≡ 0 on a 2D set forces a = (0,0); a 1D/0D Q lies on the
    constraint lines ⇒ no strict point.  The L-B tangent strata are
    handled by the STRICT min formulation: {pre > 0 ∧ z > 0} is open,
    so any witness — even on the wall or box edge — carries a 2D open
    neighborhood inside int(B).)"""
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

def d_vis_fail(p, q, i, Mt):
    """Gate-3 check for an ADMITTED instance: does ANY live reader see
    the unit's active side on the box, in EITHER state? (Must be False
    — the central conjecture's characterization.)"""
    W1, b1, W2, b2, outw = p
    for j in range(2):
        if outw[j] == 0 or W2[j][i] == 0:
            continue
        if vis_nonempty(p, i, j, Mt) or vis_nonempty(q, i, j, Mt):
            return j
    return None

def d_candidates(src, tgt, Mt):
    """The §7 frozen D-candidates for source state src toward target
    state tgt at box [−Mt,Mt]²: D-KILL (canonical off-box kill
    positions, B1-killable after the move) + D-MATCH (transfer the
    other side's unit-k row-3 onto this unit's row+bi — dissolves the
    direction obstruction the other way), genuine direction changes
    only."""
    out = []
    for i in range(2):
        a = (src[0][i][0], src[0][i][1])
        if a == (F(0), F(0)):
            continue
        for ap in ((F(1), F(0)), (F(0), F(1))):
            if not genuine_dir_change(src, i, ap):
                continue
            out.append((i, ap, -(Mt + 1), "D-KILL", None))
        for k in range(2):
            ta = (tgt[0][k][0], tgt[0][k][1])
            if ta == (F(0), F(0)):
                continue
            if not genuine_dir_change(src, i, ta):
                continue
            out.append((i, ta, tgt[1][k], "D-MATCH", k))
    return out

def d_bridge(pa, pb, tier):
    """NEW λ123 — the §7 frozen-scope D-extended bridge search between
    sides A (params pa) and B (params pb) at the tier: the λ117
    wall-matching R candidates PLUS the λ123 D-KILL / D-MATCH
    candidates, both sides, levels 1/2, the λ117 budget caps (≤200
    admission checks, ≤60 canon calls, ≤12 explored states per level
    per side), meet = canon/raw equality. Returns (found, chain, info)."""
    bud = BridgeBudget()
    info = {"admission_checks": 0, "canon_calls": 0, "candidates": 0,
            "admitted_moves": 0, "d_admitted": 0, "r_admitted": 0,
            "d_rejects": 0, "clause1_rejects": 0, "clause2_rejects": 0,
            "adm_capped": False, "canon_capped": False,
            "state_capped_A": False, "state_capped_B": False,
            "levels": {}}

    def canon_counted(p):
        if bud.canon >= bud.CANON_CAP:
            bud.canon_capped = True
            return None
        bud.canon += 1
        info["canon_calls"] = bud.canon
        return canon(p, tier)

    sides = {}
    for side, p0 in (("A", pa), ("B", pb)):
        c = canon_counted(p0)
        if c is None:
            info["canon_capped"] = True
            return False, None, info
        raw_node = {"raw": p0, "path": [], "cser": c[2], "cpath": list(c[1])}
        nodes = [raw_node]
        if c[2] != ser(p0):
            canon_node = {"raw": c[0], "path": list(c[1]),
                          "cser": c[2], "cpath": []}
            nodes.append(canon_node)
        sides[side] = {"level": [nodes], "seen_raw": {ser(p0), c[2]},
                       "all": list(nodes)}

    def meet_check():
        for na in sides["A"]["all"]:
            for nb in sides["B"]["all"]:
                if na["cser"] is not None and na["cser"] == nb["cser"]:
                    return ("canon", na, nb)
                if ser(na["raw"]) == ser(nb["raw"]):
                    return ("raw", na, nb)
        return None

    def expand(side, other, src_nodes, tgt_nodes):
        new = []
        for node in src_nodes:
            for tgt in tgt_nodes:
                Mt = tier_box(node["raw"], tier)
                cands = []
                for (i, beta, k) in wall_betas(node["raw"], tgt["raw"]):
                    cands.append(("R", i, beta, k))
                for (i, ap, bp, kind, k) in d_candidates(
                        node["raw"], tgt["raw"], Mt):
                    cands.append((kind, i, ap, bp, k))
                for cand in cands:
                    info["candidates"] += 1
                    if bud.adm >= bud.ADM_CAP:
                        bud.adm_capped = True
                        return new
                    bud.adm += 1
                    info["admission_checks"] = bud.adm
                    if cand[0] == "R":
                        i, beta, k = cand[1], cand[2], cand[3]
                        ok, cert = admit_R(node["raw"], i, beta, tier)
                        if not ok:
                            for rj in cert["readers"].values():
                                if rj["violated"]:
                                    if rj["clause"] and rj["clause"].startswith("(1)"):
                                        info["clause1_rejects"] += 1
                                    else:
                                        info["clause2_rejects"] += 1
                            continue
                        info["admitted_moves"] += 1
                        info["r_admitted"] += 1
                        q = r_move(node["raw"], i, beta)
                        rrec = {"t": "R",
                                "desc": f"R(unit {i}, beta {beta}) "
                                f"[wall-matching onto other unit {k}]",
                                "b": ser(node["raw"]), "a": ser(q),
                                "unit": i, "beta": str(beta), "cert": cert}
                    else:
                        kind, i, ap, bp, k = cand
                        ok, cert = d_admit(node["raw"], i, ap, bp, tier)
                        if not ok:
                            info["d_rejects"] += 1
                            continue
                        info["admitted_moves"] += 1
                        info["d_admitted"] += 1
                        cert["kind"] = kind
                        q = d_move(node["raw"], i, ap, bp)
                        tgt_desc = "" if k is None else f" onto other unit {k} wall"
                        rrec = {"t": "D",
                                "desc": f"D(unit {i} -> ({ap[0]},{ap[1]}), "
                                f"b'={bp}) [{kind}{tgt_desc}]",
                                "b": ser(node["raw"]), "a": ser(q),
                                "unit": i, "ap": [str(ap[0]), str(ap[1])],
                                "bp": str(bp), "cert": cert}
                    qs = ser(q)
                    if qs in sides[side]["seen_raw"]:
                        continue
                    cq = canon_counted(q)
                    if cq is None:
                        nn = {"raw": q, "path": node["path"] + [rrec],
                              "cser": None, "cpath": None}
                        new.append(nn)
                        continue
                    sides[side]["seen_raw"].add(qs)
                    nn = {"raw": q, "path": node["path"] + [rrec],
                          "cser": cq[2], "cpath": list(cq[1])}
                    sides[side]["seen_raw"].add(cq[2])
                    new.append(nn)
                    if len(new) >= 12:
                        bud.state_capped[side] = True
                        info["state_capped_" + side] = True
                        return new
        return new

    for level in (1, 2):
        for side, other in (("A", "B"), ("B", "A")):
            src = sides[side]["level"][-1]
            tgt = sides[other]["all"]
            new = expand(side, other, src, tgt)
            if new:
                sides[side]["level"].append(new)
                sides[side]["all"].extend(new)
            info["levels"][f"L{level}{side}"] = len(new)
        m = meet_check()
        if m is not None:
            kind, na, nb = m
            if kind == "canon":
                chainA = na["path"] + list(na["cpath"])
                chainB = nb["path"] + list(nb["cpath"])
            else:
                chainA = list(na["path"])
                chainB = list(nb["path"])
            chain = chainA + invert_log_keep_r(chainB)
            for k2 in range(len(chain) - 1):
                if chain[k2]["a"] != chain[k2 + 1]["b"]:
                    info["CONTIGUITY_FAIL"] = f"step {k2}"
                    return False, None, info
            info["adm_capped"] = bud.adm_capped
            info["canon_capped"] = bud.canon_capped
            return True, chain, info

    info["adm_capped"] = bud.adm_capped
    info["canon_capped"] = bud.canon_capped
    return False, None, info

# ======================================================================
# NEW λ123 — the batteries (§6; POSITIVE CONTROL FIRST)
# ======================================================================

BATT = {}

def _fail(name, msg):
    print(f"  BATTERY {name}: FAIL — {msg}", flush=True)
    BATT.setdefault("FAILS", []).append(f"{name}: {msg}")

def _pass(name, msg):
    print(f"  BATTERY {name}: PASS — {msg}", flush=True)

def battery_TP1():
    """T1′ — THE POSITIVE CONTROL (hand-verified in the skeleton §6
    BEFORE this machinery ran): an off-box-kill D-move of a box-live
    but reader-masked unit."""
    name = "T1'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(-5), F(0)], [F(1), F(0)])
    q = d_move(N, 0, (F(0), F(1)), F(-3))
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    zero = all(f_eval(N, x) == 0 for x in pts)
    ok3, _, _ = e3_equal(N, q)
    rec_["f_equal_and_zero"] = {"grid_mismatch": mism, "all_zero": bool(zero),
                                "E3_2": bool(ok3)}
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(-3), F(2))
    gen = genuine_dir_change(N, 0, (F(0), F(1)))
    after_inactive = l1_maxz((q[0][0][0], q[0][0][1], q[1][0]), F(2)) <= 0
    before_active = l1_maxz(row3_l1(N, 0), F(2)) > 0
    visj = d_vis_fail(N, q, 0, F(2))
    rec_["admission"] = {"admitted": bool(ok), "genuine": bool(gen),
                         "live_readers": cert["live_readers"],
                         "after_box_inactive": bool(after_inactive),
                         "before_box_active": bool(before_active),
                         "vis_fail_reader": visj}
    if (mism == 0 and zero and ok3 and ok and gen and after_inactive
            and before_active and visj is None):
        _pass(name, "off-box-kill D-move of a box-live-but-masked unit: ADMITTED, genuine, type (ii) (after-state B1-killable), (V) clean, f ≡ 0 on both sides — the hand-verified positive control reproduces")
    else:
        _fail(name, f"mism={mism} zero={zero} E3={ok3} ok={ok} gen={gen} "
              f"inactive={after_inactive} active={before_active} vis={visj}")
    BATT["T1'"] = rec_

def battery_TP2():
    """T2′ — necessity control: a VISIBLE unit must break
    constructively under any direction change."""
    name = "T2'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    # (a) D(0; (0,1), −3) — new wall off-box
    q = d_move(N, 0, (F(0), F(1)), F(-3))
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(-3), F(2))
    m10 = (f_eval(N, (F(1), F(0))), f_eval(q, (F(1), F(0))))
    visold = vis_nonempty(N, 0, 0, F(2))
    rec_["a"] = {"admitted": bool(ok),
                 "mismatch_(1,0)": [str(m10[0]), str(m10[1])],
                 "vis_old_nonempty": bool(visold)}
    # (b) D(0; (1,1), 0) — both walls crossing the box
    q2 = d_move(N, 0, (F(1), F(1)), F(0))
    ok2, cert2 = d_admit(N, 0, (F(1), F(1)), F(0), F(2))
    m1m1 = (f_eval(N, (F(1), F(-1))), f_eval(q2, (F(1), F(-1))))
    visnew = vis_nonempty(q2, 0, 0, F(2))
    rec_["b"] = {"admitted": bool(ok2),
                 "mismatch_(1,-1)": [str(m1m1[0]), str(m1m1[1])],
                 "vis_new_nonempty": bool(visnew)}
    # (c) NONZERO-BIAS visibility control (the regression witness added
    # 2026-11-21 night: the smoke run exposed a bias-pollution bug in
    # the (V)-classifier's affine-piece reconstruction — every earlier
    # control had b2 = 0, which masked it; this one has b2[0] = 1 and
    # the reader active on a 2D region, so a polluted reconstruction
    # flips the classifier)
    N3 = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
          [[F(1), F(0)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    q3 = d_move(N3, 0, (F(0), F(1)), F(-3))
    ok3b, cert3b = d_admit(N3, 0, (F(0), F(1)), F(-3), F(2))
    m13 = (f_eval(N3, (F(1), F(0))), f_eval(q3, (F(1), F(0))))
    vis3 = vis_nonempty(N3, 0, 0, F(2))
    rec_["c"] = {"admitted": bool(ok3b),
                 "mismatch_(1,0)": [str(m13[0]), str(m13[1])],
                 "vis_old_nonempty": bool(vis3)}
    if ((not ok) and m10 == (F(1), F(0)) and visold
            and (not ok2) and m1m1[0] != m1m1[1] and visnew
            and (not ok3b) and m13 == (F(2), F(1)) and vis3):
        _pass(name, "VISIBLE unit: all three direction changes REJECTED with the frozen constructive mismatches ((1,0): f_old=1≠0=f_new; (1,−1) mismatch; (c): f_old=2≠1=f_new) and the (V) classifier flags visibility on the correct side — necessity corroborated incl. the nonzero-bias regression control")
    else:
        _fail(name, f"a: ok={ok} m={m10} vis={visold}; "
              f"b: ok={ok2} m={m1m1} vis={visnew}; "
              f"c: ok={ok3b} m={m13} vis={vis3}")
    BATT["T2'"] = rec_

def battery_TP3():
    """T3′ — type-(i) masked-active tag: an admitted direction change
    where the unit stays box-ACTIVE (wall crossing) in both states."""
    name = "T3'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(-5), F(0)], [F(1), F(0)])
    q = d_move(N, 0, (F(0), F(1)), F(0))
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(0), F(2))
    after_active = l1_maxz(row3_l1(q, 0), F(2)) > 0
    before_active = l1_maxz(row3_l1(N, 0), F(2)) > 0
    visj = d_vis_fail(N, q, 0, F(2))
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    ok3, _, _ = e3_equal(N, q)
    rec_ = {"admitted": bool(ok), "after_box_active": bool(after_active),
            "before_box_active": bool(before_active),
            "vis_fail_reader": visj, "grid_mismatch": mism,
            "E3_2": bool(ok3)}
    if ok and after_active and before_active and visj is None and mism == 0 and ok3:
        _pass(name, "masked-active instance: ADMITTED, unit box-active in BOTH states (walls x=0 and y=0 cross the box), (V) clean, f ≡ 0 — tagged type (i) const-on-box/masked")
    else:
        _fail(name, f"ok={ok} active={after_active} vis={visj} mism={mism} E3={ok3}")
    BATT["T3'"] = rec_

def battery_TP4():
    """T4′ — the saturated-remix OUT-OF-FAMILY probe + the lemma (α)
    spot-check (bias/column-i compensation cannot absorb a direction
    change of a visible unit)."""
    name = "T4'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(1), F(1)]], [F(3), F(7)],
         [[F(1), F(1)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    # saturations on [−2,2]²: z0 = x+3 ∈ [1,7]; z1 = x+y+7 ∈ [3,11];
    # pre0 = 2x+y+10 ∈ [4,18] — everything affine on the box, f = 2x+y+10.
    # (a) the PURE move: REJECTED with a constructive mismatch.
    #     (CORRECTION, recorded as dated layer L-A in report.md BEFORE
    #     the full run: the skeleton §6 T4' hand value f_old(2,2)=18 was
    #     an arithmetic slip — 2·2+2+10 = 16; the machine value 16 is
    #     correct and the mismatch conclusion (16 ≠ 25) is unchanged.)
    q = d_move(N, 0, (F(2), F(1)), F(8))   # z' = 2x+y+8 ∈ [2,16] > 0
    ok, cert = d_admit(N, 0, (F(2), F(1)), F(8), F(2))
    m22 = (f_eval(N, (F(2), F(2))), f_eval(q, (F(2), F(2))))
    visold = vis_nonempty(N, 0, 0, F(2))
    rec_["pure"] = {"admitted": bool(ok),
                    "mismatch_(2,2)": [str(m22[0]), str(m22[1])],
                    "vis_old_nonempty": bool(visold)}
    # (b) the designed COMPENSATED variant (out-of-family record): the
    # other unit's column re-mix absorbs the change ON THE BOX ONLY.
    qc = pc(q); qc[2][0] = [F(1), F(0)]; qc[3][0] = F(2)
    feqc, nv = e3_equal_box(N, qc, F(2))
    feqc16, _ = e3_equal_box(N, qc, F(16))
    rec_["compensated_out_of_family"] = {
        "f_equal_box2": bool(feqc), "f_equal_box16": bool(feqc16),
        "note": "the saturated-remix stratum: direction change absorbed "
                "by the OTHER unit's column + bias, on the box only — "
                "OUTSIDE the frozen pure family (report.md §4(β)); the "
                "pure move on the same instance is REJECTED"}
    # (c) lemma (α) spot-check: bias + column-i compensation only.
    alpha_bad = []
    alpha_tried = 0
    for b2v in (F(-2), F(-1), F(0), F(1), F(2), F(3)):
        for c0 in (F(1), F(2), F(-1), F(1, 2)):
            h = pc(q)
            h[3][0] = b2v
            h[2][0][0] = c0
            alpha_tried += 1
            okc, _ = e3_equal_box(N, h, F(2))
            if okc:
                alpha_bad.append({"b2": str(b2v), "c0": str(c0)})
    rec_["lemma_alpha"] = {"tried": alpha_tried, "f_equal_found": alpha_bad}
    if ((not ok) and m22 == (F(16), F(25)) and visold and feqc
            and (not feqc16) and not alpha_bad):
        _pass(name, "saturated-remix probe: the PURE move REJECTED (mismatch (2,2): 16 ≠ 25 [corrected hand value, dated layer L-A]; visibility flagged) while the compensated variant is box-f-equal (off-box divergent) — the out-of-family boundary recorded; lemma (α): 0/24 bias+column-i compensations absorb it")
    else:
        _fail(name, f"ok={ok} m={m22} vis={visold} feqc={feqc} "
              f"feqc16={feqc16} alpha_bad={alpha_bad}")
    BATT["T4'"] = rec_

def battery_TP5():
    """T5′ — dead-row revival control: a dead unit revived into an
    off-box position (globally f-irrelevant before; masked after)."""
    name = "T5'"
    rec_ = {}
    N = ([[F(0), F(0)], [F(0), F(0)]], [F(-1), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(-5), F(0)], [F(1), F(0)])
    q = d_move(N, 0, (F(1), F(0)), F(-3))
    ok, cert = d_admit(N, 0, (F(1), F(0)), F(-3), F(2))
    gen = genuine_dir_change(N, 0, (F(1), F(0)))
    after_inactive = l1_maxz(row3_l1(q, 0), F(2)) <= 0
    pts = grid_points(2, 9)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    ok3, _, _ = e3_equal(N, q)
    visj = d_vis_fail(N, q, 0, F(2))
    rec_ = {"admitted": bool(ok), "genuine_revival": bool(gen),
            "after_box_inactive": bool(after_inactive),
            "grid_mismatch": mism, "E3_2": bool(ok3),
            "vis_fail_reader": visj}
    if ok and gen and after_inactive and mism == 0 and ok3 and visj is None:
        _pass(name, "dead-row revival into an off-box kill position: ADMITTED (unit globally f-irrelevant before, masked after), tagged revival")
    else:
        _fail(name, f"ok={ok} gen={gen} inactive={after_inactive} "
              f"mism={mism} E3={ok3} vis={visj}")
    BATT["T5'"] = rec_

def battery_TP6():
    """T6′ — the (D) designed family (type iii): identical live readers
    with cancelling outw; the D-move is per-reader REJECTED yet f is
    exactly preserved on the box (cross-reader sum cancellation)."""
    name = "T6'"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(1), F(0)]], [F(1), F(1)], [F(1), F(-1)])
    q = d_move(N, 0, (F(0), F(1)), F(0))
    ok, cert = d_admit(N, 0, (F(0), F(1)), F(0), F(2))
    g0 = (g_eval(N, 0, (F(1), F(-1))), g_eval(q, 0, (F(1), F(-1))))
    feq, _ = e3_equal_box(N, q, F(2))
    rec_ = {"admitted": bool(ok),
            "violated_readers": [j for j, r in cert["readers"].items()
                                 if not r["equal"]],
            "g0_at_(1,-1)": [str(g0[0]), str(g0[1])],
            "f_equal_box": bool(feq)}
    if (not ok) and g0 == (F(2), F(1)) and feq:
        _pass(name, "(D) DECOUPLING COUNTEREXAMPLE machine-verified — per-reader REJECTED (reader 0 at (1,−1): g=2 vs g′=1) yet f ≡ 0 exactly on the box (identical readers, cancelling outw (1,−1)) — recorded, never silenced (type iii)")
    else:
        _fail(name, f"ok={ok} g0={g0} feq={feq}")
    BATT["T6'"] = rec_

# ======================================================================
# NEW λ123 — the D stream battery (§6; pilot + declared fallback)
# ======================================================================

STREAMD = {}

def d_stream_battery(params_all):
    """The C-D* machine verification at stream scale (report.md §6,
    frozen): per frozen-stream net n, unit i, declared directions and
    biases, boxes M ∈ {2,4}.  Gates: (1) every admitted instance
    f-equal on its box; (2) every rejected instance either exhibits a
    constructive f-mismatch point (exact arrangement-vertex scan —
    complete: f−f′ is affine per cell) or is a recorded (D)
    counterexample (f-equal with a live-reader violation); (3) every
    admitted instance passes the (V) classifier (0 non-vacuous
    admissions) and is tagged; (4) E2 spot-sample + involution
    symmetry sample."""
    DIRS = [(F(1), F(0)), (F(0), F(1)), (F(1), F(1)), (F(1), F(-1))]
    BOXES = [F(2), F(4)]
    n_admit = n_rej = n_vac = n_skip = n_revival = 0
    corrob_fail = vis_fails = 0
    nec_vertex = 0
    d_cand = d_escal = 0
    d_counterexamples = []
    S_bad = 0
    e2_checks = e2_dis = 0
    cap_d = 500
    d_cap_hit = False
    tags = defaultdict(int)

    def classify(p, q, i, Mt):
        after_inactive = l1_maxz(row3_l1(q, i), Mt) <= 0
        a = (p[0][i][0], p[0][i][1])
        if a == (F(0), F(0)):
            return "revival-kill" if after_inactive else "revival-active"
        return "ii-off-box-kill" if after_inactive else "i-masked"

    def run_range(n_lo, n_hi):
        nonlocal n_admit, n_rej, n_vac, n_skip, n_revival
        nonlocal corrob_fail, vis_fails, nec_vertex
        nonlocal d_cand, d_escal, S_bad, e2_checks, e2_dis, d_cap_hit
        t_start = time.time()
        n_done = 0
        for n in range(n_lo, n_hi + 1):
            p = params_all[n - 1]
            for i in range(2):
                a = (p[0][i][0], p[0][i][1])
                revival = (a == (F(0), F(0)))
                for ap in DIRS:
                    if (not revival) and (not genuine_dir_change(p, i, ap)):
                        n_skip += 1
                        continue
                    b = p[1][i]
                    for Mt in BOXES:
                        for bp in (b + 1, b - 1, b + 2, -(Mt + 1)):
                            ok, cert = d_admit(p, i, ap, bp, Mt)
                            q = d_move(p, i, ap, bp)
                            if revival:
                                n_revival += 1
                            if ok:
                                n_admit += 1
                                tags[classify(p, q, i, Mt)] += 1
                                if cert["vacuous"]:
                                    n_vac += 1
                                mism = sum(1 for x in grid_points(Mt, 9)
                                           if f_eval(p, x) != f_eval(q, x))
                                if mism:
                                    corrob_fail += 1
                                    print(f"  D-STREAM CORROBORATION FAIL: "
                                          f"n={n} unit={i} ap={ap} bp={bp} "
                                          f"M={Mt} mism={mism}", flush=True)
                                vj = d_vis_fail(p, q, i, Mt)
                                if vj is not None:
                                    vis_fails += 1
                                    print(f"  D-STREAM (V) FAILURE (C-D* "
                                          f"gate 3 — NON-VACUOUS ADMISSION): "
                                          f"n={n} unit={i} ap={ap} bp={bp} "
                                          f"M={Mt} reader={vj} — RECORDED, "
                                          f"never silenced", flush=True)
                                if n_admit % 25 == 0:
                                    nb, nq = mk_net(p), mk_net(q)
                                    for x in grid_points(Mt, 9):
                                        e2_checks += 1
                                        if rp.forward(nb, x)[0][0] != rp.forward(nq, x)[0][0]:
                                            e2_dis += 1
                                            print(f"  D-STREAM E2 FAIL: n={n} "
                                                  f"unit={i} ap={ap} M={Mt}",
                                                  flush=True)
                                if n_admit % 97 == 0:
                                    ok2, _ = d_admit(q, i, a, b, Mt)
                                    if not ok2:
                                        S_bad += 1
                                        print(f"  D-STREAM INVOLUTION FAIL: "
                                              f"n={n} unit={i} ap={ap} "
                                              f"M={Mt}", flush=True)
                            else:
                                n_rej += 1
                                bad = None
                                lines = kink_lines(p) + kink_lines(q)
                                for x in arrangement_vertices(lines, Mt):
                                    if f_eval(p, x) != f_eval(q, x):
                                        bad = x
                                        break
                                if bad is not None:
                                    nec_vertex += 1
                                else:
                                    d_cand += 1
                                    if d_escal >= cap_d:
                                        d_cap_hit = True
                                        continue
                                    d_escal += 1
                                    oke, _ = e3_equal_box(p, q, Mt)
                                    if oke:
                                        d_counterexamples.append(
                                            {"n": n, "unit": i,
                                             "ap": [str(ap[0]), str(ap[1])],
                                             "bp": str(bp), "Mt": str(Mt),
                                             "params": ser(p)})
                                        print(f"  D-STREAM (D) COUNTEREXAMPLE: "
                                              f"n={n} unit={i} ap={ap} bp={bp} "
                                              f"M={Mt} — per-reader REJECTED, "
                                              f"f exactly equal on the box "
                                              f"(recorded, never silenced)",
                                              flush=True)
                            n_done += 1
        return time.time() - t_start, n_done

    t_pilot, n_pilot = run_range(1, 50)
    per_inst = t_pilot / max(n_pilot, 1)
    proj2000 = per_inst * (n_pilot * 40)
    if SMOKE:
        N_MAX = 60
        fallback = "SMOKE"
    elif proj2000 > 480:
        N_MAX = 500
        fallback = ("DECLARED FALLBACK FIRED: pilot projected "
                    f"{proj2000:.0f}s > 480s for n ∈ [1,2000]; scope "
                    "dropped to n ∈ [1,500] per §6 (recorded, never "
                    "silent)")
    else:
        N_MAX = 2000
        fallback = (f"full scope n ∈ [1,2000] (pilot projected "
                    f"{proj2000:.0f}s ≤ 480s)")
    print(f"[{time.time()-t0:.1f}s] D-stream pilot: {t_pilot:.1f}s / "
          f"{n_pilot} inst -> projection {proj2000:.0f}s; {fallback}",
          flush=True)
    t_full, n_full = run_range(51, N_MAX)
    STREAMD.update({
        "pilot_seconds": t_pilot, "pilot_instances": n_pilot,
        "projection_seconds_2000": proj2000, "fallback": fallback,
        "n_max": N_MAX, "full_seconds": t_full, "full_instances": n_full,
        "admitted": n_admit, "rejected": n_rej,
        "vacuous_admissions": n_vac, "skipped_parallel": n_skip,
        "revival_instances": n_revival,
        "tags": dict(tags),
        "corroboration_failures": corrob_fail,
        "vis_failures": vis_fails,
        "necessity_mismatch_at_vertex": nec_vertex,
        "d_candidates": d_cand, "d_escalations": d_escal,
        "d_escalation_cap_hit": d_cap_hit,
        "d_counterexamples": d_counterexamples,
        "involution_symmetry_fails": S_bad,
        "E2_checks": e2_checks, "E2_disagreements": e2_dis,
    })
    print(f"[{time.time()-t0:.1f}s] D-stream battery: admitted={n_admit} "
          f"rejected={n_rej} (vacuous {n_vac}, tags {dict(tags)}); "
          f"corroboration failures={corrob_fail}; (V) failures={vis_fails}; "
          f"necessity vertex mismatches={nec_vertex}; (D) candidates={d_cand} "
          f"counterexamples={len(d_counterexamples)} (escalations {d_escal}, "
          f"cap hit: {d_cap_hit}); involution fails={S_bad}", flush=True)

# ======================================================================
# NEW λ123 — the extended census (§7–§9; λ117 §7–§9 machinery, D-extended)
# ======================================================================

def main():
    T = time.time()
    RES = {"meta": {}, "fidelity": {}, "battery": {}, "batteries": {},
           "stream": {}, "pairs": [], "summary": {}, "bars": {}}
    fail_hard = []

    # ---- stream fidelity: 10,000/10,000 par_key byte-match (λ104/λ99)
    keys = json.load(open(R + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))
    params_all = profile.build_params()          # SINGLE CALL (the rule)
    match = mismatch = 0
    for rec_ in keys:
        n = rec_["n"]
        W1, b1, W2, b2, outw = params_all[n - 1]
        if profile.par_key(W1, b1, W2, b2, outw) == rec_["par"]:
            match += 1
        else:
            mismatch += 1
    print(f"[{time.time()-t0:.1f}s] fidelity: {match}/{match+mismatch} par_keys "
          f"byte-match keys-fg-p1b.json", flush=True)
    RES["fidelity"] = {"par_key_matches": match, "mismatches": mismatch,
                       "total": match + mismatch}
    assert mismatch == 0, "STREAM FIDELITY FAILURE"

    # ---- canon stability battery (λ109 integrity gate, re-run)
    bfails = battery()
    RES["battery"] = {"fails": bfails}
    assert bfails == 0, "CANON BATTERY FAILURE"

    # ---- E1 vs machinery engine cross-check (λ109 gate, re-run)
    s = build_params_of("frozen-sub", 7)
    nb = mk_net(s)
    dis = 0
    for x in grid_points(4, 17):
        if rp.forward(nb, x)[0][0] != f_eval(s, x):
            dis += 1
    print(f"[{time.time()-t0:.1f}s] engine cross-check (f_eval vs rp.forward, "
          f"17x17 on [-4,4]^2): disagreements = {dis}", flush=True)
    RES["meta"]["engine_cross_check_disagreements"] = dis
    assert dis == 0, "ENGINE DISAGREEMENT"

    # ---- the λ123 batteries (§6; positive control FIRST)
    print(f"[{time.time()-t0:.1f}s] === BATTERIES (positive control FIRST) ===", flush=True)
    for fn in (battery_TP1, battery_TP2, battery_TP3, battery_TP4,
               battery_TP5, battery_TP6):
        try:
            fn()
        except Exception:
            fail_hard.append((fn.__name__, traceback.format_exc()))
            print(f"  BATTERY {fn.__name__}: EXCEPTION\n{traceback.format_exc()}", flush=True)
    RES["batteries"] = BATT
    RES["battery_hard_failures"] = [f[0] for f in fail_hard]

    # ---- the D stream battery (§6 + declared fallback)
    print(f"[{time.time()-t0:.1f}s] === D STREAM BATTERY ===", flush=True)
    try:
        d_stream_battery(params_all)
    except Exception:
        fail_hard.append(("stream", traceback.format_exc()))
        print(f"  STREAM EXCEPTION\n{traceback.format_exc()}", flush=True)
    RES["stream"] = STREAMD

    # ---- ground truth
    pairs = load_pairs()
    print(f"[{time.time()-t0:.1f}s] ground truth loaded: {len(pairs)} pairs "
          f"across 12 groups", flush=True)
    assert len(pairs) == 91, "GROUND TRUTH SIZE MISMATCH"

    # ---- λ109 frozen records (read-only cross-check)
    l109 = json.load(open(R + "/audits/lambda109-gauge-orbit-atlas/results.json"))
    l109_pairs = l109["pairs"]
    assert len(l109_pairs) == 91
    for k2 in range(91):
        if (list(l109_pairs[k2]["rep"]) != list(pairs[k2]["rep"])
                or list(l109_pairs[k2]["vs"]) != list(pairs[k2]["vs"])):
            fail_hard.append(("l109_index_mismatch", f"pair {k2}"))
            print(f"  L109 INDEX MISMATCH at pair {k2}", flush=True)

    # ---- NEW λ123: the frozen λ117 records (read-only; the R-only
    # baseline cross-check, report.md §7 — the λ117 census numbers MUST
    # reproduce from the identical R-only machinery before any D-bridge
    # result is read)
    l117 = json.load(open(R + "/audits/lambda117-wall-repositioning/results.json"))
    l117_pairs = l117["pairs"]
    assert len(l117_pairs) == 91

    # cache endpoint builds (fk, region, E4)
    endpoint_cache = {}

    def endpoint(src, n):
        key = (src, n)
        if key not in endpoint_cache:
            p = build_params_of(src, n)
            rec_ = {"params": p, "ser": ser(p)}
            try:
                rep = reps.build(mk_net(p))
                region = rep["region"]
                rec_["fk"] = sha(region)
                rec_["M"] = str(rep["M"])
                rec_["route_check_fails"] = len(reps.grid_check(
                    mk_net(p), rep, F(-2), F(2), F(1, 8)))
                rec_["build_ok"] = True
            except AssertionError as e:
                rec_["build_ok"] = False
                rec_["build_err"] = str(e)
            endpoint_cache[key] = rec_
        return endpoint_cache[key]

    # frozen-endpoint build_params cross-check (λ92 convention)
    bp_cross = 0
    for (src, n) in set([tuple(p["rep"]) for p in pairs] +
                        [tuple(p["vs"]) for p in pairs]):
        if src == "frozen-sub":
            e = endpoint(src, n)
            W1, b1, W2, b2, outw = params_all[n - 1]
            if ser(e["params"]) == ser((W1, b1, W2, b2, outw)):
                bp_cross += 1
    print(f"[{time.time()-t0:.1f}s] build_params()[n-1] cross-check: "
          f"{bp_cross} frozen endpoints byte-equal", flush=True)
    RES["meta"]["frozen_cross_check_equal"] = bp_cross

    if SMOKE:
        pairs = pairs[:6]

    stats = defaultdict(int)
    chain_lengths = []
    move_census = defaultdict(int)
    hardest = None
    bridge_move_census = defaultdict(int)

    for idx, pr in enumerate(pairs):
        rep = pr["rep"]; vs = pr["vs"]
        ea, eb = endpoint(*rep), endpoint(*vs)
        pa, pb = ea["params"], eb["params"]

        rec_ = {"i": idx, "fp": pr["fp"], "rep": list(rep), "vs": list(vs)}

        # ---- ground-truth re-verification (λ78)
        ok3, nv, vals = e3_equal(pa, pb)
        eq_l78, info_l78 = exactly_equal(mk_net(pa), mk_net(pb))
        fk_diff = ea.get("fk") != eb.get("fk")
        const, _ = e3_constant(pa)
        rec_.update({
            "E3_equal": bool(ok3), "E3_vertices": nv,
            "l78_exactly_equal": bool(eq_l78), "l78_info": str(info_l78),
            "fk_rep": ea.get("fk"), "fk_vs": eb.get("fk"),
            "fk_differs": bool(fk_diff),
            "build_ok_rep": ea["build_ok"], "build_ok_vs": eb["build_ok"],
            "M_rep": ea.get("M"), "M_vs": eb.get("M"),
            "route_check_fails_rep": ea.get("route_check_fails"),
            "route_check_fails_vs": eb.get("route_check_fails"),
            "f_box_constant": bool(const),
        })
        # cross-check against λ109's frozen per-pair flags
        l9 = l109_pairs[idx]
        if (bool(l9["fk_differs"]) != bool(fk_diff)
                or bool(l9["E3_equal"]) != bool(ok3)
                or bool(l9["l78_exactly_equal"]) != bool(eq_l78)
                or bool(l9["f_box_constant"]) != bool(const)):
            rec_["L109_FLAG_MISMATCH"] = True
            print(f"  L109 FLAG MISMATCH at pair {idx}", flush=True)
            fail_hard.append(("l109_flags", f"pair {idx}"))

        # ---- census per tier (λ109 decision, then the R-bridge)
        tiers = {}
        canonA = {}; canonB = {}
        for tier in ("C", "4", "2"):
            cA = canon(pa, tier)
            cB = canon(pb, tier)
            canonA[tier] = cA; canonB[tier] = cB
            tv = {"canon_equal": cA[2] == cB[2]}
            if tv["canon_equal"]:
                chain = cA[1] + invert_log(cB[1])
                okc, steps = verify_chain(chain, tier)
                tv.update({"connected": True, "via": "canon", "verified": okc,
                           "chain_len": len(chain),
                           "r_steps": 0,
                           "step_fail_moves": [st["move"] for st in steps
                                               if not (st["E1_grid_mismatch"] == 0
                                                       and st["E2_grid_mismatch"] == 0
                                                       and st["E2_engine_disagree"] == 0
                                                       and st["E3_box_equal"])]})
                if okc:
                    chain_lengths.append((len(chain), idx, tier))
                    for st in steps:
                        move_census[st["move"]] += 1
                    if hardest is None or len(chain) > hardest[0]:
                        hardest = (len(chain), idx, tier)
                else:
                    stats[f"UNVERIFIED@{tier}"] += 1
            else:
                # bounded BFS (λ109 path, re-run)
                fa, capa = bfs(pa, pb, tier, invertible_only=False)
                fb, capb = bfs(pb, pa, tier, invertible_only=True)
                meet = None
                for sser in fa:
                    if sser in fb:
                        meet = sser
                        break
                if meet is not None:
                    mid = fa[meet] + invert_log(fb[meet])
                    chain = cA[1] + mid + invert_log(cB[1])
                    okc, steps = verify_chain(chain, tier)
                    tv.update({"connected": True, "via": "BFS", "verified": okc,
                               "chain_len": len(chain), "r_steps": 0})
                else:
                    # ---- NEW λ117: the §7 R-bridge search
                    found, chain, binfo = r_bridge(pa, pb, tier)
                    tv["bridge"] = binfo
                    if found:
                        # the bridge chain runs pa -> ... -> pb (r_bridge
                        # paths always start at the raw endpoint states;
                        # canon steps inside are logged by r_bridge)
                        okc, steps = verify_chain(chain, tier)
                        # re-check every R-step's C-R* certificate from
                        # the serialized params (the §7 standard).
                        # B-side R-moves appear INVERTED in the assembled
                        # chain (t = "inv:R"): their certificate is the
                        # involution at the FORWARD move's before-state,
                        # which is the inverse step's "a" params.
                        rsteps = [r for r in chain if r["t"] in ("R", "inv:R")]
                        certs_ok = True
                        for r2 in rsteps:
                            src = deser(r2["b"]) if r2["t"] == "R" else deser(r2["a"])
                            ok2, cert2 = admit_R(src, r2["unit"], F(r2["beta"]), tier)
                            r2["recheck"] = {"admitted": bool(ok2),
                                             "via": r2["t"],
                                             "recheck_cert": cert2}
                            if not ok2:
                                certs_ok = False
                        full = chain
                        tv.update({"connected": True, "via": "rbridge",
                                   "verified": okc and certs_ok,
                                   "chain_len": len(full), "r_steps": len(rsteps)})
                        if okc and certs_ok:
                            chain_lengths.append((len(full), idx, tier))
                            for st in steps:
                                move_census[st["move"]] += 1
                                if st["move"] in ("R", "inv:R"):
                                    bridge_move_census[st["move"]] += 1
                            if hardest is None or len(full) > hardest[0]:
                                hardest = (len(full), idx, tier)
                            rec_["chain_rbridge_" + tier] = full
                    else:
                        # ---- NEW λ123: the §7 D-extended bridge search
                        # (D-KILL + D-MATCH candidates alongside the λ117
                        # wall-matching R candidates, both sides, levels
                        # 1/2, the λ117 caps; meet = canon/raw equality)
                        dfound, dchain, dinfo = d_bridge(pa, pb, tier)
                        tv["d_bridge"] = dinfo
                        if dfound:
                            # chain runs pa -> ... -> pb; verify every step
                            # with the two-engine standard (E1+E2 at the
                            # tier box + E3 on [−2,2]²)
                            okc, steps = verify_chain(dchain, tier)
                            # re-check every D-step's C-D* certificate from
                            # the serialized params at the FORWARD
                            # before-state (the inv:R lesson, applied as
                            # inv:D: an inverted record's certificate is
                            # the forward certificate, re-checked at the
                            # inverse step's "a" params)
                            dsteps = [r for r in dchain
                                      if r["t"] in ("D", "inv:D")]
                            certs_ok = True
                            for r2 in dsteps:
                                src = (deser(r2["b"]) if r2["t"] == "D"
                                       else deser(r2["a"]))
                                ok2, cert2 = d_admit(
                                    src, r2["unit"],
                                    (F(r2["ap"][0]), F(r2["ap"][1])),
                                    F(r2["bp"]), tier)
                                r2["recheck"] = {"admitted": bool(ok2),
                                                 "via": r2["t"],
                                                 "recheck_cert": cert2}
                                if not ok2:
                                    certs_ok = False
                            # R-steps inside a d_bridge chain are
                            # re-checked under C-R* as in λ117
                            rsteps_in = [r for r in dchain
                                         if r["t"] in ("R", "inv:R")]
                            for r2 in rsteps_in:
                                src = (deser(r2["b"]) if r2["t"] == "R"
                                       else deser(r2["a"]))
                                ok2, cert2 = admit_R(src, r2["unit"],
                                                     F(r2["beta"]), tier)
                                r2["recheck"] = {"admitted": bool(ok2),
                                                 "via": r2["t"],
                                                 "recheck_cert": cert2}
                                if not ok2:
                                    certs_ok = False
                            full = dchain
                            tv.update({"connected": True, "via": "dbridge",
                                       "verified": okc and certs_ok,
                                       "chain_len": len(full),
                                       "r_steps": len(rsteps_in),
                                       "d_steps": len(dsteps)})
                            if okc and certs_ok:
                                chain_lengths.append((len(full), idx, tier))
                                for st in steps:
                                    move_census[st["move"]] += 1
                                    if st["move"] in ("R", "inv:R", "D", "inv:D"):
                                        bridge_move_census[st["move"]] += 1
                                if hardest is None or len(full) > hardest[0]:
                                    hardest = (len(full), idx, tier)
                                rec_["chain_dbridge_" + tier] = full
                        else:
                            tv.update({"connected": False,
                                       "bfs_states_A": len(fa),
                                       "bfs_states_B": len(fb),
                                       "bfs_capped": bool(capa or capb)})
            tv["r_only_connected"] = bool(
                tv.get("canon_equal") or tv.get("via") in ("BFS", "rbridge"))
            tiers[tier] = tv
        rec_["tiers"] = tiers

        # ---- NEW λ123: the λ117 R-only baseline per-pair cross-check
        # (the frozen λ117 connected flags vs THIS run's R-only
        # statuses — canon/BFS/r-bridge decisions must byte-reproduce
        # λ117 before any D-bridge result is read)
        l11p = l117_pairs[idx]
        rec_["l117_r_only_mismatch"] = []
        for t in ("C", "4", "2"):
            frozen_conn = bool(l11p["tiers"][t].get("connected"))
            mine = bool(rec_["tiers"][t].get("r_only_connected"))
            if frozen_conn != mine:
                rec_["l117_r_only_mismatch"].append(t)
                print(f"  L117 R-ONLY BASELINE MISMATCH at pair {idx} "
                      f"tier {t}: frozen={frozen_conn} mine={mine}", flush=True)
                fail_hard.append(("l117_baseline", f"pair {idx} tier {t}"))
        rec_["l117_extended_verdict"] = l11p.get("extended_verdict")

        # ---- near-miss diff at the widest declared tier (canon_2)
        if not tiers["2"]["canon_equal"]:
            cA, cB = canonA["2"][0], canonB["2"][0]
            diff = []
            for i in range(2):
                if row3_l1(cA, i) != row3_l1(cB, i):
                    diff.append(f"L1row{i}")
                if col_l1(cA, i) != col_l1(cB, i):
                    diff.append(f"L1col{i}")
            for j in range(2):
                if row3_l2(cA, j) != row3_l2(cB, j):
                    diff.append(f"L2row{j}")
                if cA[4][j] != cB[4][j]:
                    diff.append(f"outw{j}")

            def norm_shape(u):
                k = first_nonzero(u)
                if k is None:
                    return u
                c = F(1) / abs(u[k])
                return tuple(c * x for x in u)

            def act_rows(p):
                return sorted(norm_shape(row3_l1(p, i)) for i in range(2)
                              if row3_l1(p, i) != (0, 0, 0)
                              and l1_maxz(row3_l1(p, i), F(2)) > 0)
            rec_["near_miss_diff_blocks"] = diff
            rec_["active_rows_rep"] = [list(map(str, r)) for r in act_rows(pa)]
            rec_["active_rows_vs"] = [list(map(str, r)) for r in act_rows(pb)]
            rec_["active_rows_differ"] = act_rows(pa) != act_rows(pb)
            # NEW λ117: the direction-level residue structure (§9)
            dA = all_dirs(pa, canonA["2"][0])
            dB = all_dirs(pb, canonB["2"][0])
            aA = active_dirs(canonA["2"][0], F(2))
            aB = active_dirs(canonB["2"][0], F(2))
            rec_["direction_structure"] = {
                "canon2_active_dirs_rep": [list(map(str, d)) for d in aA],
                "canon2_active_dirs_vs": [list(map(str, d)) for d in aB],
                "rep_active_dirs_absent_in_vs": [list(map(str, d)) for d in aA if d not in dB],
                "vs_active_dirs_absent_in_rep": [list(map(str, d)) for d in aB if d not in dA],
            }

        # ---- classification per the frozen verdict logic (extended)
        connC = tiers["C"].get("connected") and tiers["C"].get("verified", False)
        conn4 = tiers["4"].get("connected") and tiers["4"].get("verified", False)
        conn2 = tiers["2"].get("connected") and tiers["2"].get("verified", False)
        if connC:
            rec_["extended_verdict"] = "CONNECTED-ALL-TIERS"
            stats["CONNECTED@C"] += 1
        elif conn4 or conn2:
            rec_["extended_verdict"] = "SCOPE-ARTIFACT-(b)"
            rec_["wider_tier_chain"] = "tier4" if conn4 else "tier2"
            stats["SCOPE-ARTIFACT@C"] += 1
        else:
            if rec_["f_box_constant"]:
                rec_["extended_verdict"] = "UNCONNECTED-DEGENERATE (never a witness)"
            else:
                rec_["extended_verdict"] = "WITNESS-CANDIDATE-(a)"
            stats["UNCONNECTED@C"] += 1
        if tiers["2"].get("connected"):
            stats["CONNECTED@2"] += 1
        # λ109 frozen classification (cohort identity, read-only)
        rec_["l109_verdict"] = l109_pairs[idx].get("verdict")
        rec_["r_used"] = {t: (tiers[t].get("r_steps") or 0) for t in ("C", "4", "2")}
        rec_["d_used"] = {t: (tiers[t].get("d_steps") or 0) for t in ("C", "4", "2")}

        # ---- NEW λ123: the D-residue structure re-recording (§8
        # BAR-RESIDUE-2: for every pair still unconnected at ALL tiers
        # under the D-extended inventory, record per offending unit —
        # a box-active canon direction absent from the other side's
        # reachable states — whether the unit's active side is
        # box-VISIBLE to a live reader (direction-essential: no pure
        # D-move can touch its contribution) or masked.
        if not (connC or conn4 or conn2):

            def _nd(u):
                k = first_nonzero(u)
                if k is None:
                    return tuple(u)
                c = F(1) / abs(u[k])
                return tuple(c * x for x in u)

            dres = []
            MtR = F(2)
            for side, cstate, odirs in (
                    ("rep", canonA["2"][0], all_dirs(pb, canonB["2"][0])),
                    ("vs", canonB["2"][0], all_dirs(pa, canonA["2"][0]))):
                for i in range(2):
                    a = (cstate[0][i][0], cstate[0][i][1])
                    if a == (F(0), F(0)):
                        continue
                    if l1_maxz(row3_l1(cstate, i), MtR) <= 0:
                        continue  # not box-active at the ground-truth box
                    if _nd(a) in odirs:
                        continue  # direction reachable on the other side
                    vis = False
                    for j in range(2):
                        if cstate[4][j] == 0 or cstate[2][j][i] == 0:
                            continue
                        if vis_nonempty(cstate, i, j, MtR):
                            vis = True
                            break
                    dres.append({
                        "side": side, "unit": i,
                        "row3": [str(v) for v in row3_l1(cstate, i)],
                        "dir": [str(v) for v in _nd(a)],
                        "visible_to_live_reader_at_2": bool(vis),
                        "obstruction": ("direction-essential (offending unit "
                                        "box-VISIBLE to a live reader: no pure "
                                        "D-move can touch its contribution)"
                                        if vis else
                                        "masked (D-KILL/D-MATCH admissible in "
                                        "principle; no verified meet within "
                                        "the frozen bridge scope)")})
            rec_["d_residue_structure"] = dres
        RES["pairs"].append(rec_)

        if (idx + 1) % 10 == 0:
            print(f"[{time.time()-t0:.1f}s] pair {idx+1}/{len(pairs)} processed "
                  f"(connected@C so far: {stats['CONNECTED@C']})", flush=True)

    # ---- summary + the frozen bars (§9), read exactly as frozen
    RES["summary"] = {
        "pairs": len(pairs),
        "connected_atlasC": stats["CONNECTED@C"],
        "connected_atlas2": stats["CONNECTED@2"],
        "unconnected_atlasC": stats["UNCONNECTED@C"],
        "scope_artifact_atlasC": stats["SCOPE-ARTIFACT@C"],
        "stats": dict(stats),
        "chain_move_census": dict(move_census),
        "bridge_R_D_uses": dict(bridge_move_census),
        "hardest_chain": None if hardest is None else
            {"len": hardest[0], "pair_index": hardest[1], "tier": hardest[2]},
    }
    lens = [c[0] for c in chain_lengths]
    RES["summary"]["chain_lengths"] = {
        "min": min(lens) if lens else None, "max": max(lens) if lens else None,
        "mean": (sum(lens) / len(lens)) if lens else None,
    }

    # cohorts (λ109 frozen membership, cross-checked)
    strict = [r for r in RES["pairs"] if r["fk_differs"]]
    witnesses = [r for r in RES["pairs"]
                 if r["l109_verdict"] == "WITNESS-CANDIDATE-(a)"]
    degenerate = [r for r in RES["pairs"]
                  if (r["l109_verdict"] or "").startswith("UNCONNECTED-DEGENERATE")]
    unconnected21 = witnesses + degenerate
    RES["summary"]["cohorts"] = {
        "strict54": len(strict), "witnesses14": len(witnesses),
        "degenerate7": len(degenerate), "unconnected21": len(unconnected21),
    }
    print(f"cohorts: strict={len(strict)} witnesses={len(witnesses)} "
          f"degenerate={len(degenerate)}", flush=True)

    # ---- NEW λ123: the R-only λ117-baseline reproduction numbers (§7
    # gate; MUST equal the frozen λ117 numbers from the identical R-only
    # machinery: connected@C 37, scope@C 40, unconnected@C 14,
    # strict-54 5, witness kills 7/14 at 74,76,77,80,83,84,89)
    def _r_conn_v(r, t):
        tv = r["tiers"][t]
        return bool(tv.get("r_only_connected") and tv.get("verified", False)
                    and tv.get("via") in ("canon", "BFS", "rbridge"))

    r_connC = len([r for r in RES["pairs"] if _r_conn_v(r, "C")])
    r_scopeC = len([r for r in RES["pairs"]
                    if (not _r_conn_v(r, "C"))
                    and (_r_conn_v(r, "4") or _r_conn_v(r, "2"))])
    r_unconnC = len(RES["pairs"]) - r_connC - r_scopeC
    r_strictC = len([r for r in strict if _r_conn_v(r, "C")])
    r_wit_killed = sorted(r["i"] for r in witnesses if any(
        r["tiers"][t].get("via") == "rbridge"
        and r["tiers"][t].get("verified")
        and (r["tiers"][t].get("r_steps") or 0) >= 1
        for t in ("C", "4", "2")))
    l117_expected = {"connected_atlasC": 37, "scope_artifact_atlasC": 40,
                     "unconnected_atlasC": 14, "strict54": 5,
                     "witness_kills": [74, 76, 77, 80, 83, 84, 89]}
    l117_baseline_ok = (r_connC == 37 and r_scopeC == 40 and r_unconnC == 14
                        and r_strictC == 5
                        and r_wit_killed == l117_expected["witness_kills"])
    if not SMOKE and not l117_baseline_ok:
        print("  L117 BASELINE NUMBERS DO NOT REPRODUCE — LOUD FAIL: "
              f"connected@C={r_connC} scope@C={r_scopeC} "
              f"unconnected@C={r_unconnC} strict54={r_strictC} "
              f"kills={r_wit_killed}", flush=True)
        fail_hard.append(("l117_baseline_numbers",
                          f"C={r_connC} scope={r_scopeC} "
                          f"unconn={r_unconnC} strict={r_strictC} "
                          f"kills={r_wit_killed}"))
    elif SMOKE:
        print("  (SMOKE: partial pair set — the λ117 baseline numbers "
              "are only checkable in the full run)", flush=True)
    RES["summary"]["r_only_baseline_lambda117"] = {
        "connected_atlasC": r_connC, "scope_artifact_atlasC": r_scopeC,
        "unconnected_atlasC": r_unconnC,
        "strict54_connected_atlasC": r_strictC,
        "witness_kills": r_wit_killed, "expected": l117_expected,
        "reproduces": bool(l117_baseline_ok),
    }

    # BAR-VACUOUS-CHARACTERIZATION (§8, four gates, stream + batteries)
    st = STREAMD
    stream_ok = not any(f[0] == "stream" for f in fail_hard)
    gate1 = stream_ok and st.get("corroboration_failures") == 0
    n_rej = st.get("rejected", 0)
    n_dcx = len(st.get("d_counterexamples", []))
    n_unres = st.get("d_candidates", 0) - st.get("d_escalations", 0)
    gate2 = stream_ok and n_unres == 0 and (
        (st.get("necessity_mismatch_at_vertex", 0) + n_dcx) == n_rej)
    gate3 = stream_ok and st.get("vis_failures") == 0
    gate4 = (not BATT.get("FAILS")) and (not RES.get("battery_hard_failures"))
    BAR_VAC = bool(gate1 and gate2 and gate3 and gate4)

    # BAR-KILL-2 (fires iff >= 1 of the two direction-obstructed pairs
    # (86, 88) connects at any declared tier, chain verified)
    kill2 = {}
    for r in RES["pairs"]:
        if r["i"] in (86, 88):
            kill2[str(r["i"])] = {t: {
                "connected": bool(r["tiers"][t].get("connected")),
                "verified": bool(r["tiers"][t].get("verified")),
                "via": r["tiers"][t].get("via")}
                for t in ("C", "4", "2")}
    kill2_hit = [i for i in (86, 88) if str(i) in kill2 and any(
        kill2[str(i)][t]["connected"] and kill2[str(i)][t]["verified"]
        for t in ("C", "4", "2"))]
    BAR_KILL2 = bool(len(kill2_hit) >= 1)

    # BAR-RESIDUE-2 (fires iff >= 1 of the λ117 residue pairs remains
    # unconnected at ALL declared tiers under the D-extended inventory;
    # "connected" = the census convention: connected AND two-engine
    # verified; found-but-unverified chains are recorded loudly, never
    # silently dropped)
    residue2 = [r["i"] for r in unconnected21 if not any(
        (r["tiers"][t].get("connected")
         and r["tiers"][t].get("verified", False))
        for t in ("C", "4", "2"))]
    residue2_found_unverified = [r["i"] for r in unconnected21 if (
        not any((r["tiers"][t].get("connected")
                 and r["tiers"][t].get("verified", False))
                for t in ("C", "4", "2")))
        and any(r["tiers"][t].get("connected") for t in ("C", "4", "2"))]
    if residue2_found_unverified:
        print(f"  RESIDUE NOTE: found-but-UNVERIFIED D-bridge chains at "
              f"pairs {residue2_found_unverified} — recorded loudly, not "
              f"counted as connected (the census convention)", flush=True)
    BAR_RES2 = bool(len(residue2) >= 1)

    RES["bars"] = {
        "BAR-VACUOUS-CHARACTERIZATION": {
            "FIRES": BAR_VAC,
            "gates": {
                "gate1_admitted_f_equal": {
                    "corroboration_failures": st.get("corroboration_failures"),
                    "ok": bool(gate1)},
                "gate2_rejected_mismatch_or_D": {
                    "rejected": n_rej,
                    "necessity_vertex_mismatches":
                        st.get("necessity_mismatch_at_vertex"),
                    "d_counterexamples": n_dcx,
                    "unresolved_capped": n_unres,
                    "d_escalations": st.get("d_escalations"),
                    "ok": bool(gate2)},
                "gate3_admitted_pass_V": {
                    "vis_failures": st.get("vis_failures"),
                    "admission_tags": st.get("tags"),
                    "ok": bool(gate3)},
                "gate4_batteries": {
                    "battery_fails": BATT.get("FAILS", []),
                    "hard_failures": RES.get("battery_hard_failures", []),
                    "ok": bool(gate4)},
                "stream_ok": stream_ok,
            },
            "reading": "fires iff the C-D* characterization is machine-verified "
                       "at stream scale on the declared scope: ALL FOUR gates "
                       "hold — (1) every admitted instance f-equal on its box: "
                       "0 corroboration failures; (2) every rejected instance "
                       "exhibits a constructive f-mismatch point OR is a "
                       "recorded (D) counterexample (f-equal with per-reader "
                       "violation); (3) every admitted instance passes the (V) "
                       "classifier — the NON-VACUOUS admission set is EMPTY, "
                       "each tagged type (i) or (ii); (4) all batteries "
                       "T1'-T6' pass; falsified iff any gate fails (a gate-3 "
                       "failure = a genuinely nontrivial admission = C-D* "
                       "refuted = a new phenomenon, reported as the stronger "
                       "outcome)",
        },
        "BAR-KILL-2": {
            "FIRES": BAR_KILL2, "hit_indices": kill2_hit,
            "per_pair": kill2,
            "reading": "fires iff >= 1 of the two direction-obstructed pairs "
                       "(86, 88) connects under the extended inventory "
                       "(D-family + the λ117 R-family + the λ109 inventory) at "
                       "any declared tier (Atlas-C / 4 / 2), every chain step "
                       "two-engine-verified (0 disagreements), every D-step "
                       "certificate re-checked at the forward before-state; "
                       "falsified iff neither connects",
        },
        "BAR-RESIDUE-2": {
            "FIRES": BAR_RES2, "count": len(residue2),
            "residue_indices": residue2,
            "found_but_unverified": residue2_found_unverified,
            "d_residue_structures": {str(r["i"]): r.get("d_residue_structure")
                                      for r in RES["pairs"]
                                      if r["i"] in residue2
                                      and r.get("d_residue_structure")},
            "reading": "fires iff >= 1 of the 14 λ117 residue pairs (79, 82, "
                       "85, 86, 87, 88, 90 + 17, 20, 21, 32, 48, 63, 70) "
                       "remains unconnected at ALL declared tiers under the "
                       "extended inventory within the frozen bridge scope; the "
                       "residue structure is re-recorded exactly "
                       "(direction-essential vs masked per offending unit); "
                       "every residue verdict carries the explicit (D) caveat "
                       "that sum-cancelling moves are outside the declared "
                       "decoupled admission; falsified iff the residue is 0",
        },
        "verdict_order": "VACUOUS-CHARACTERIZATION (the characterization), "
                         "KILL-2 (the residue attack), RESIDUE-2 (the "
                         "program continuation)",
    }
    RES["meta"].update({
        "date": "2026-11-21", "seconds": time.time() - T,
        "bars_frozen_at_commit": "15f9073",
        "hard_failures": fail_hard,
        "smoke": SMOKE,
    })
    json.dump(RES, open(OUTD + "/results.json", "w"), indent=1, default=str)

    print("\n===== λ123 EXTENDED CENSUS SUMMARY (frozen bars, read exactly as frozen) =====")
    print(f"pairs: {len(pairs)}  connected@C: {stats['CONNECTED@C']}  "
          f"scope@C: {stats['SCOPE-ARTIFACT@C']}  "
          f"unconnected@C: {stats['UNCONNECTED@C']}  "
          f"connected@2: {stats['CONNECTED@2']}")
    print(f"R-only baseline (λ117 reproduction): connected@C={r_connC} "
          f"scope@C={r_scopeC} unconnected@C={r_unconnC} strict54={r_strictC} "
          f"kills={len(r_wit_killed)}/14 -> "
          f"{'REPRODUCES' if l117_baseline_ok else 'DOES NOT REPRODUCE (LOUD FAIL)'}")
    print(f"BAR-VACUOUS-CHARACTERIZATION: {'FIRES' if BAR_VAC else 'FALSIFIED'} "
          f"(gates g1={gate1} g2={gate2} g3={gate3} g4={gate4} "
          f"stream_ok={stream_ok})")
    print(f"BAR-KILL-2: {'FIRES' if BAR_KILL2 else 'FALSIFIED'} "
          f"(86/88 hits: {kill2_hit})")
    print(f"BAR-RESIDUE-2: {'FIRES' if BAR_RES2 else 'FALSIFIED'} "
          f"(residue {len(residue2)}/14: {residue2}; found-but-unverified: "
          f"{residue2_found_unverified})")
    print(f"hard failures: {fail_hard}")
    print(f"DONE {time.time()-T:.0f}s (total {time.time()-t0:.0f}s)", flush=True)

if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("FATAL:\n" + traceback.format_exc(), flush=True)
        raise
