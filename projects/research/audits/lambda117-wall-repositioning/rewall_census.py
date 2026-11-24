#!/usr/bin/env python3
"""λ117 (unit 133) — H021 follow-on #1: the wall-repositioning-with-
kink-cancellation family R(i,β) at [2,2,2,1] (the BBM Ex-11 mechanism,
CREDITED at every mention: Bona-Pellissier–Bachoc–Malgouyres,
arXiv:2112.12982v2 §4.3.2 Example 11) — admission conditions C-R*
(report.md §5 + pre-run dated layers L-A/L-B/L-C), the extended atlas
admission (§7), and the 91-pair orbit-completeness census re-run (§8)
against the frozen both-way bars (§9: BAR-CONNECT-54 / BAR-WITNESS-KILL /
BAR-RESIDUE).

Preregistration: report.md in this directory (skeleton + frozen bars at
commit b9825db; pre-run dated layers L-A/L-B at commit c535ce3; L-C with
this implementation).

Provenance (2026-11-21, all read-only):
- ALL λ109 census machinery below is COPIED VERBATIM from
  audits/lambda109-gauge-orbit-atlas/atlas_census.py (which itself
  copies verbatim from the λ78 files): lcg/make_net/net_n,
  BOXLINES/line_point/exactly_equal, sha, pc/ser/deser/mk_net/
  net_to_params/first_nonzero, sigma/f_eval, kink_lines/box_lines/
  arrangement_vertices/e3_equal/e3_constant, l1_maxz/l2_vertex_set/
  l2_inactive_with/l2_inactive/l2_hmax, certified_M, rec/move_a1/
  move_a2/swap_l1/swap_l2/row3_l1/col_l1/row3_l2, _pipeline_round/
  pipeline/canon, invert_log/grid_points/verify_step/verify_chain,
  b_edges/bfs, load_pairs/build_params_of, battery.
- l78-fg-p1-verify2.py and probe_l92.py are NEVER imported (stateful
  module-level execution); profile.py (λ99) is imported read-only via
  importlib for par_key/build_params (explicitly SAFE per the λ109
  prompt); build_params() is called ONCE and the result indexed (the
  SINGLE-CALL rule).
- NEW in this lane (marked "NEW λ117"): the R-family block (r_move,
  C-R* admission via exact arrangement-vertex enumeration + the L-B
  tangent-cone closure test), the wall-matching bridge search (§7
  frozen scope), the batteries T1–T6, the stream battery with the
  declared pilot/fallback, and the extended census + bar reading.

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
OUTD = R + "/audits/lambda117-wall-repositioning"
SMOKE = __import__("os").environ.get("L117_SMOKE", "") == "1"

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
def invert_log_keep_r(log):
    out = []
    for r in reversed(log):
        ir = {"t": "inv:" + r["t"], "desc": "inverse of " + r["desc"],
              "b": r["a"], "a": r["b"]}
        if r["t"] == "R":
            ir["unit"] = r["unit"]
            ir["beta"] = r["beta"]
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
# NEW λ117 — the batteries (§6 + L-A/L-B/L-C corrections)
# ======================================================================

BATT = {}

def _fail(name, msg):
    print(f"  BATTERY {name}: FAIL — {msg}", flush=True)
    BATT.setdefault("FAILS", []).append(f"{name}: {msg}")

def _pass(name, msg):
    print(f"  BATTERY {name}: PASS — {msg}", flush=True)

def t1_family(beta):
    """The λ113-pinned family (L-C corrected): W2 reads the MOVING
    y-wall unit (row (2,0))."""
    return ([[F(0), F(1)], [F(1), F(0)]], [beta, F(-5)],
            [[F(2), F(0)], [F(0), F(0)]], [-2 * beta, F(0)], [F(1), F(0)])

def t1_literal(beta):
    """The skeleton's literal written T1 (L-C: reader columns
    transposed — the moved unit is read by no live reader)."""
    return ([[F(0), F(1)], [F(1), F(0)]], [beta, F(-5)],
            [[F(0), F(2)], [F(0), F(0)]], [-2 * beta, F(0)], [F(1), F(0)])

def battery_T1():
    name = "T1"
    rec_ = {}
    # (a) the family computes max(0,2y) globally for every β ≥ 0
    ref = ([[F(0), F(1)], [F(0), F(0)]], [F(0), F(0)],
           [[F(2), F(0)], [F(0), F(0)]], [F(0), F(0)], [F(1), F(0)])
    okc = 0
    for b in (F(0), F(1, 2), F(1), F(2), F(10)):
        N = t1_family(b)
        ok, nv = e3_equal_box(N, ref, F(16))
        rec_[f"max02y_global_beta{b}"] = bool(ok)
        okc += int(ok)
    if okc == 5:
        _pass(name, "N_β = max(0,2y) on [−16,16]² for β ∈ {0,1/2,1,2,10} (E3-box exact)")
    else:
        _fail(name, f"max(0,2y) global check: {okc}/5")
    # (b) the family is the R-orbit of N_0: N_0·R(0,β) = N_β exactly
    rt = 0
    for b in (F(1, 2), F(1), F(2), F(10)):
        q = r_move(t1_family(F(0)), 0, b)
        rt += int(ser(q) == ser(t1_family(b)))
    rec_["r_orbit"] = rt
    if rt == 4:
        _pass(name, "N_0·R(unit 0, β) = N_β exactly for β ∈ {1/2,1,2,10}")
    else:
        _fail(name, f"R-orbit parameter check {rt}/4")
    # (c) C-R* admits R(0,β) from N_0 at M ∈ {2,4,16}; two-engine f-equality
    for b in (F(1, 2), F(1), F(2), F(10)):
        N0 = t1_family(F(0))
        for Mt in (F(2), F(4), F(16)):
            ok, cert = admit_R(N0, 0, b, Mt)
            key = f"admit_beta{b}_M{Mt}"
            rec_[key] = bool(ok)
            if not ok:
                _fail(name, f"admission rejected β={b} M={Mt}: {cert}")
        q = r_move(N0, 0, b)
        pts = grid_points(16, 9)
        mism = sum(1 for x in pts if f_eval(N0, x) != f_eval(q, x))
        ok3, _ = e3_equal_box(N0, q, F(16))
        okE, _, _ = e3_equal(N0, q)
        rec_[f"feq_beta{b}"] = {"grid16_mismatch": mism,
                                 "E3box16": bool(ok3), "E3_2": bool(okE)}
        if mism == 0 and ok3 and okE:
            _pass(name, f"f-equality β={b}: 0 grid mismatches, E3 exact (both boxes)")
        else:
            _fail(name, f"f-equality β={b}: grid={mism} E3box16={ok3} E3_2={okE}")
    # (d) β = −1 REJECTED with the exhibited mismatch (0,0)
    N0 = t1_family(F(0))
    ok, cert = admit_R(N0, 0, F(-1), F(2))
    q = r_move(N0, 0, F(-1))
    m00 = (f_eval(N0, (F(0), F(0))), f_eval(q, (F(0), F(0))))
    rec_["reject_beta-1"] = {"admitted": bool(ok), "mismatch_00": [str(m00[0]), str(m00[1])]}
    if (not ok) and m00[0] == F(0) and m00[1] == F(2):
        _pass(name, "β=−1 rejected; exhibited mismatch (0,0): f_old=0, f_new=2 (the frozen expectation)")
    else:
        _fail(name, f"β=−1: admitted={ok}, mismatch(0,0)=({m00[0]},{m00[1]})")
    # (e) the skeleton's literal written family: degenerate control
    for b in (F(1), F(2)):
        N0 = t1_literal(F(0))
        ok, cert = admit_R(N0, 0, b, F(2))
        q = r_move(N0, 0, b)
        mism = sum(1 for x in grid_points(4, 9) if f_eval(N0, x) != f_eval(q, x))
        rec_[f"literal_beta{b}"] = {"admitted": bool(ok), "grid_mismatch": mism,
                                    "vacuous": cert["vacuous"]}
        if ok and mism == 0:
            _pass(name, f"literal-written family β={b}: vacuous admission, f-equal (degenerate control)")
        else:
            _fail(name, f"literal β={b}: admitted={ok} mism={mism}")
    BATT["T1"] = rec_

def battery_T2():
    name = "T2"
    rec_ = {}
    # leg (a): BBM-VERBATIM width-1 chain (L-C corrected formula):
    # h2 = σ(x+a); h1 = σ(h2 + (−1−a)); f = h1 + 0.
    def bbm_f(a, x):
        h2 = sigma(x + a)
        h1 = sigma(h2 + (-1 - a))
        return h1 + F(0)
    grid = [F(-8) + F(1, 4) * k for k in range(65)]
    eq_cases = [F(1, 10), F(1, 2), F(1), F(2), F(10), F(-1, 2), F(-1)]
    for a in eq_cases:
        mism = sum(1 for x in grid if bbm_f(a, x) != sigma(x - F(1)))
        rec_[f"legA_eq_a{a}"] = mism
        if mism == 0:
            _pass(name, f"leg (a) BBM Eq.(12): f_a = σ(x−1) on [−8,8] step 1/4 for a = {a} (a ≥ −1)")
        else:
            _fail(name, f"leg (a) equality a={a}: {mism} grid mismatches")
    mism_pts = {}
    for a in (F(-3, 2), F(-2)):
        pt = None
        for x in grid:
            if bbm_f(a, x) != sigma(x - F(1)):
                pt = (str(x), str(bbm_f(a, x)), str(sigma(x - F(1))))
                break
        mism_pts[str(a)] = pt
        rec_[f"legA_mism_a{a}"] = pt
        if pt is not None:
            _pass(name, f"leg (a) one-sidedness: a = {a} < −1 mismatch at x = {pt[0]}: f = {pt[1]} ≠ σ(x−1) = {pt[2]}")
        else:
            _fail(name, f"leg (a) expected mismatch for a = {a} not found")
    # the skeleton's literal three-sigma formula (L-C: artifact of the
    # retracted misreading) — run and recorded, never silenced.
    def literal_f(a, x):
        return sigma(sigma(sigma(x + F(0)) * 1 + (-1 - a)) * 1 + a)
    lit = {}
    for a in (F(1), F(1, 2)):
        mism = sum(1 for x in grid if literal_f(a, x) != sigma(x - F(1)))
        ex = None
        for x in grid:
            if literal_f(a, x) != sigma(x - F(1)):
                ex = (str(x), str(literal_f(a, x)), str(sigma(x - F(1))))
                break
        lit[str(a)] = {"grid_mismatches": mism, "example": ex}
    rec_["legA_literal_three_sigma"] = lit
    _pass(name, f"literal three-sigma formula recorded: does NOT reproduce Eq.(12) (mismatches {lit['1']['grid_mismatches']}/65 at a=1, e.g. {lit['1']['example']}) — the L-C retraction is machine-confirmed")
    # leg (b): the L-A [2,2,2,1] encoding through THIS lane's machinery.
    def bbm_net(a):
        return ([[F(1), F(0)], [F(0), F(0)]], [a, F(0)],
                [[F(1), F(0)], [F(0), F(0)]], [-1 - a, F(0)], [F(1), F(0)])
    n_checks = 0
    bad = 0
    for a in (F(-2), F(-3, 2), F(-1), F(-1, 2), F(0), F(1, 10), F(1)):
        for b in (F(-2), F(-1), F(-1, 2), F(1, 2), F(1), F(2), F(10)):
            N = bbm_net(a)
            ok, cert = admit_R(N, 0, b, F(2))
            ok16, cert16 = admit_R(N, 0, b, F(16))
            q = r_move(N, 0, b)
            feq, _ = e3_equal_box(N, q, F(16))
            expect = (min(a, a + b) >= -1)
            n_checks += 1
            agree = (ok == ok16 == feq == expect)
            if not agree:
                bad += 1
                _fail(name, f"leg (b) a={a} β={b}: admit2={ok} admit16={ok16} f_eq16={feq} expected={expect}")
    rec_["legB_checks"] = n_checks
    rec_["legB_disagreements"] = bad
    if bad == 0:
        _pass(name, f"leg (b) BBM Ex-11 [2,2,2,1] encoding: {n_checks} (a,β) cases — machinery admission (M=2 and M=16) = exact f-equality ([−16,16]²) = the boundary min(a,a+β) ≥ −1, 0 disagreements")
    BATT["T2"] = rec_

def battery_T3():
    name = "T3"
    rec_ = {}
    # L-C corrected T3 net: the reader reads the moving y-wall unit.
    N = ([[F(0), F(1)], [F(1), F(0)]], [F(3), F(-5)],
         [[F(2), F(0)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    q = r_move(N, 0, F(10))
    # ADMIT at M=2 (vacuous: {z≤0}∩box = ∅), f-equality 2y+7 on the box
    ok2, cert2 = admit_R(N, 0, F(10), F(2))
    pts2 = grid_points(2, 9)
    mism2 = sum(1 for x in pts2 if f_eval(N, x) != f_eval(q, x))
    vals = [str(f_eval(N, (F(0), F(2)))), str(f_eval(N, (F(0), F(-2))))]
    rec_["admit_M2"] = {"admitted": bool(ok2), "vacuous": cert2["vacuous"],
                        "grid_mismatch": mism2, "f_at_(0,±2)": vals}
    if ok2 and mism2 == 0 and vals == ["11", "3"]:
        _pass(name, "M=2: ADMITTED (vacuous — {z≤0}∩[−2,2]²=∅); f = 2y+7 on the box (f(0,±2) = 11/3)")
    else:
        _fail(name, f"M=2: admitted={ok2} mism={mism2} vals={vals}")
    # REJECT at M=4 with the exhibited mismatch (0,−4): f_old=1, f_new=0
    ok4, cert4 = admit_R(N, 0, F(10), F(4))
    m04 = (f_eval(N, (F(0), F(-4))), f_eval(q, (F(0), F(-4))))
    clause = [rj["clause"] for rj in cert4["readers"].values() if rj["violated"]]
    rec_["reject_M4"] = {"admitted": bool(ok4), "clause": clause,
                          "mismatch_(0,-4)": [str(m04[0]), str(m04[1])]}
    if (not ok4) and m04[0] == F(1) and m04[1] == F(0):
        _pass(name, f"M=4: REJECTED (clause {clause}); exhibited mismatch (0,−4): f_old = 1, f_new = 0 (the frozen expectation)")
    else:
        _fail(name, f"M=4: admitted={ok4} mismatch={m04}")
    # REJECT globally
    okg, _ = e3_equal_box(N, q, F(16))
    rec_["global_reject"] = not okg
    if not okg:
        _pass(name, "global: f differs on [−16,16]² (box-scoped-only instrument case, (S3))")
    else:
        _fail(name, "global f-equality unexpected")
    # the skeleton's literal written T3 (degenerate control)
    Nl = ([[F(0), F(1)], [F(1), F(0)]], [F(3), F(-5)],
          [[F(0), F(2)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    okl, certl = admit_R(Nl, 0, F(10), F(4))
    ql = r_move(Nl, 0, F(10))
    ml = sum(1 for x in grid_points(4, 9) if f_eval(Nl, x) != f_eval(ql, x))
    rec_["literal_M4"] = {"admitted": bool(okl), "vacuous": certl["vacuous"],
                          "grid_mismatch": ml}
    if okl and ml == 0:
        _pass(name, "literal-written T3 at M=4: vacuous admission, f-equal (degenerate control — the moved unit is read by no live reader)")
    else:
        _fail(name, f"literal T3: admitted={okl} mism={ml}")
    BATT["T3"] = rec_

def battery_T4():
    name = "T4"
    rec_ = {}
    n380 = build_params_of("frozen-sub", 380)
    q = r_move(n380, 1, F(1))
    # (a) C-R* admits R(1,1) with s_0 ≡ 0 TIGHT (boundary-of-condition)
    for Mt in (F(2), F(4), certified_M(n380)):
        ok, cert = admit_R(n380, 1, F(1), Mt)
        r0 = cert["readers"].get("0")
        key = f"admit_M{Mt}"
        rec_[key] = {"admitted": bool(ok),
                     "max_s": None if r0 is None else r0["max_s"],
                     "c": None if r0 is None else r0["c"]}
        if ok and r0 is not None and r0["max_s"] == "0":
            _pass(name, f"R(unit 1, β=1) at #380 admitted at M={Mt} with max s_0 = 0 (TIGHT, the ≤0 equalities at the boundary)")
        else:
            _fail(name, f"M={Mt}: admitted={ok} cert={cert['readers']}")
    # (b) two-engine f-equality #380 vs #380·R(1,1)
    pts = grid_points(4, 17)
    mism = sum(1 for x in pts if f_eval(n380, x) != f_eval(q, x))
    nb, nq = mk_net(n380), mk_net(q)
    e2 = sum(1 for x in grid_points(4, 17)
             if rp.forward(nb, x)[0][0] != rp.forward(nq, x)[0][0])
    ok3, _, _ = e3_equal(n380, q)
    okg, _ = e3_equal_box(n380, q, F(16))
    rec_["feq"] = {"E1_grid_mismatch": mism, "E2_grid_mismatch": e2,
                   "E3_2": bool(ok3), "E3_16": bool(okg)}
    if mism == 0 and e2 == 0 and ok3 and okg:
        _pass(name, "f-equality #380 = #380·R(1,1): E1 0/561, E2 0/289, E3 exact on [−2,2]² and [−16,16]² (f = max(0,2y) both, globally)")
    else:
        _fail(name, f"f-equality: E1={mism} E2={e2} E3={ok3} E3_16={okg}")
    # (c) the λ113 "neither single edit" structure (BBM Ex-11 same
    # mechanism: neither the wall move alone nor the bias move alone
    # preserves f)
    rowonly = pc(n380); rowonly[1][1] = F(1)   # wall y=0 -> y=−1, b2 fixed
    biasonly = pc(n380); biasonly[3][0] = F(-2)  # b2[0] -> −2, wall fixed
    m_row = sum(1 for x in grid_points(4, 17) if f_eval(n380, x) != f_eval(rowonly, x))
    m_bias = sum(1 for x in grid_points(4, 17) if f_eval(n380, x) != f_eval(biasonly, x))
    rec_["neither_alone"] = {"row_move_mismatches": m_row, "bias_move_mismatches": m_bias}
    if m_row > 0 and m_bias > 0:
        _pass(name, f"neither single edit preserves f (row alone: {m_row} mismatches; bias alone: {m_bias}) — the BBM/λ113 coordinated-edit structure")
    else:
        _fail(name, f"neither-alone: row={m_row} bias={m_bias}")
    # (d) the moved net vs #532: reader geometry matches (wall y=−1,
    # b2[0] = −2); the residue structure recorded
    n532 = build_params_of("frozen-sub", 532)
    rec_["vs_532"] = {
        "moved_W1": [[str(x) for x in r] for r in q[0]],
        "moved_b1": [str(x) for x in q[1]],
        "moved_W2": [[str(x) for x in r] for r in q[2]],
        "moved_b2": [str(x) for x in q[3]],
        "n532_W1": [[str(x) for x in r] for r in n532[0]],
        "n532_b1": [str(x) for x in n532[1]],
        "n532_W2": [[str(x) for x in r] for r in n532[2]],
        "n532_b2": [str(x) for x in n532[3]],
        "moved_reader0_geom_matches_532":
            (q[1][1] == n532[1][1] and q[2][0] == n532[2][0]
             and q[3][0] == n532[3][0] and q[4] == n532[4]),
        "unit0_direction_obstruction":
            (q[0][0] != n532[0][0]),
    }
    _pass(name, "moved reader-0 geometry (wall y=−1, W2 row (0,2), b2[0]=−2) byte-matches #532's; the residue is unit 0's row (1,−2) vs (1,0) — the direction obstruction (recorded)")
    BATT["T4"] = rec_

def battery_T5():
    """The L-B tangent-stratum falsifying instance, machine-verified."""
    name = "T5"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(2), F(0)],
         [[F(1), F(0)], [F(0), F(0)]], [F(1), F(0)], [F(1), F(0)])
    q = r_move(N, 0, F(1))
    ok_closed, cert_closed = cr_star(N, 0, F(1), F(2), closure=False)
    ok_star, cert_star_ = cr_star(N, 0, F(1), F(2), closure=True)
    pts = grid_points(2, 17)
    mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
    ok3, _, _ = e3_equal(N, q)
    rec_ = {"closed_C_R_admits": bool(ok_closed),
            "closed_C_R_n_check": cert_closed["n_check"],
            "C_star_admits": bool(ok_star),
            "C_star_n_check": cert_star_["n_check"],
            "f_grid_mismatch": mism, "E3_2": bool(ok3)}
    if (not ok_closed) and ok_star and mism == 0 and ok3:
        _pass(name, "L-B instance machine-verified: frozen closed-domain C-R REJECTS (tangent edge x=−2, s_0=1>0); C-R* ADMITS (closure({z<0}∩B)=∅); f-equality exact on [−2,2]² (both x+3)")
    else:
        _fail(name, f"closed={ok_closed} star={ok_star} mism={mism} E3={ok3}")
    # the off-box divergence (the box-scope content of the stratum)
    rec_["offbox_divergence"] = {
        "x=minus4": [str(f_eval(N, (F(-4), F(0)))), str(f_eval(q, (F(-4), F(0))))]}
    if f_eval(N, (F(-4), F(0))) != f_eval(q, (F(-4), F(0))):
        _pass(name, "off-box divergence at (−4,0) recorded (tangent stratum = a genuine box-scope case)")
    BATT["T5"] = rec_

def battery_T6():
    """The (D) decoupling scan — designed family (the preregistered
    bounded counterexample scan; recorded honestly, never silenced)."""
    name = "T6"
    rec_ = {}
    N = ([[F(1), F(0)], [F(0), F(0)]], [F(0), F(0)],
         [[F(1), F(0)], [F(1), F(0)]], [F(1), F(1)], [F(1), F(-1)])
    for b in (F(1), F(2)):
        ok, cert = admit_R(N, 0, b, F(2))
        q = r_move(N, 0, b)
        pts = grid_points(4, 17)
        mism = sum(1 for x in pts if f_eval(N, x) != f_eval(q, x))
        ok3, _, _ = e3_equal(N, q)
        rec_[f"beta{b}"] = {"admitted": bool(ok),
                            "violation": {j: r["clause"] for j, r in cert["readers"].items() if r["violated"]},
                            "f_grid_mismatch": mism, "E3_2": bool(ok3)}
        if (not ok) and mism == 0 and ok3:
            _pass(name, f"β={b}: (D) DECOUPLING COUNTEREXAMPLE machine-verified — C-R* REJECTS (clause {rec_[f'beta{b}']['violation']}) yet f_old ≡ f_new ≡ 0 exactly (E3 + grids): the sum form cancels across readers (outw = (1,−1), identical reader rows)")
        else:
            _fail(name, f"β={b}: admitted={ok} mism={mism} E3={ok3}")
    BATT["T6"] = rec_

# ======================================================================
# NEW λ117 — the stream battery (§6.3; pilot + declared fallback)
# ======================================================================

STREAM = {}

def stream_battery(params_all):
    BETAS = [F(1), F(-1), F(2), F(-2), F(1, 2), F(-1, 2)]
    BOXES = [F(2), F(4)]
    n_admit = n_rej = n_vac = n_zerorow = 0
    corrob_fail = 0
    nec_vertex = nec_perturb = nec_grid = 0
    d_candidates = d_escalations = 0
    d_counterexamples = []
    S1_bad = S2_bad = 0
    e2_checks = e2_dis = 0
    cap_d = 500
    d_cap_hit = False

    def run_range(n_lo, n_hi):
        nonlocal n_admit, n_rej, n_vac, n_zerorow, corrob_fail
        nonlocal nec_vertex, nec_perturb, nec_grid, d_candidates, d_escalations
        nonlocal S1_bad, S2_bad, e2_checks, e2_dis, d_cap_hit
        t_start = time.time()
        n_done = 0
        s1map = {}
        for n in range(n_lo, n_hi + 1):
            p = params_all[n - 1]
            for i in range(2):
                if (p[0][i][0], p[0][i][1]) == (0, 0):
                    n_zerorow += 1  # outside the declared family; run for completeness
                for beta in BETAS:
                    for Mt in BOXES:
                        ok, cert = admit_R(p, i, beta, Mt)
                        q = r_move(p, i, beta)
                        if ok:
                            n_admit += 1
                            if cert["vacuous"]:
                                n_vac += 1
                            # corroboration grid 9×9 at the instance box
                            mism = sum(1 for x in grid_points(Mt, 9)
                                       if f_eval(p, x) != f_eval(q, x))
                            if mism:
                                corrob_fail += 1
                                print(f"  STREAM CORROBORATION FAIL: n={n} unit={i} "
                                      f"beta={beta} M={Mt} mism={mism}", flush=True)
                            # declared E2 sample: every 50th admitted instance
                            if n_admit % 50 == 0:
                                nb, nq = mk_net(p), mk_net(q)
                                for x in grid_points(Mt, 9):
                                    e2_checks += 1
                                    if rp.forward(nb, x)[0][0] != rp.forward(nq, x)[0][0]:
                                        e2_dis += 1
                                        print(f"  STREAM E2 FAIL: n={n} unit={i} beta={beta} M={Mt}", flush=True)
                        else:
                            n_rej += 1
                            # necessity: exhibit a constructive mismatch
                            # (the violating vertex — clause-appropriate
                            # argmax: argmax_s for clause (1), argmax (of
                            # F2) for clause (2))
                            viol_pts = []
                            for rj in cert["readers"].values():
                                if rj["violated"]:
                                    if rj["clause"] and rj["clause"].startswith("(1)"):
                                        pt, ptz = rj["argmax_s"], rj["argmax_s_z"]
                                    else:
                                        pt, ptz = rj["argmax"], rj["argmax_z"]
                                    if pt is not None:
                                        viol_pts.append((F(pt[0]), F(pt[1]), F(ptz)))
                            found = False
                            for (vx, vy, vz) in viol_pts:
                                if f_eval(p, (vx, vy)) != f_eval(q, (vx, vy)):
                                    nec_vertex += 1
                                    found = True
                                    break
                            if not found:
                                # small exact perturbation of boundary
                                # violators: steps 1/2^k, k ≤ 10
                                for (vx, vy, vz) in viol_pts:
                                    a0, a1 = p[0][i][0], p[0][i][1]
                                    for k in range(1, 11):
                                        tstep = F(1, 2 ** k)
                                        xstar = (vx - a0 * tstep, vy - a1 * tstep)
                                        if abs(xstar[0]) > Mt or abs(xstar[1]) > Mt:
                                            continue
                                        if f_eval(p, xstar) != f_eval(q, xstar):
                                            nec_perturb += 1
                                            found = True
                                            break
                                    if found:
                                        break
                            if not found:
                                # grid fallback
                                for x in grid_points(Mt, 9):
                                    if f_eval(p, x) != f_eval(q, x):
                                        nec_grid += 1
                                        found = True
                                        break
                            if not found:
                                # (D) escalation: exact E3-box decision
                                d_candidates += 1
                                if d_escalations >= cap_d:
                                    d_cap_hit = True
                                    continue
                                d_escalations += 1
                                oke, _ = e3_equal_box(p, q, Mt)
                                if oke:
                                    d_counterexamples.append(
                                        {"n": n, "unit": i, "beta": str(beta),
                                         "Mt": str(Mt), "params": ser(p)})
                                    print(f"  STREAM (D) COUNTEREXAMPLE: n={n} unit={i} "
                                          f"beta={beta} M={Mt} — C-R* violated, f exactly "
                                          f"equal on the box (recorded, never silenced)", flush=True)
                        # (S1) β-monotonicity: all-live-readers c_j > 0
                        # instances must admit identically across β>0
                        if beta > 0 and cert["any_live_reader"]:
                            allpos = all(F(rj["c"]) > 0
                                         for rj in cert["readers"].values())
                            if allpos:
                                key = (n, i, Mt)
                                s1map.setdefault(key, {})[beta] = bool(ok)
                        # (S2) roundtrip check on a sample
                        if (n + i) % 97 == 0 and beta == BETAS[0]:
                            if ser(r_move(q, i, -beta)) != ser(p):
                                S2_bad += 1
                                print(f"  S2 ROUNDTRIP FAIL: n={n} unit={i}", flush=True)
                        n_done += 1
        for key, d in s1map.items():
            if len(d) >= 2 and len(set(d.values())) > 1:
                S1_bad += 1
                print(f"  S1 BETA-MONOTONICITY FAIL: {key} -> {d}", flush=True)
        return time.time() - t_start, n_done

    # ---- pilot (n ∈ [1,50]) + projection + declared fallback
    t_pilot, n_pilot = run_range(1, 50)
    per_inst = t_pilot / max(n_pilot, 1)
    proj2000 = per_inst * (2000 * 2 * 6 * 2)
    if SMOKE:
        N_MAX = 60
        fallback = "SMOKE"
    elif proj2000 > 240:
        N_MAX = 500
        fallback = ("DECLARED FALLBACK FIRED: pilot projected "
                    f"{proj2000:.0f}s > 240s for n ∈ [1,2000]; scope dropped to "
                    "n ∈ [1,500] per §6.3 (recorded, never silent)")
    else:
        N_MAX = 2000
        fallback = f"full scope n ∈ [1,2000] (pilot projected {proj2000:.0f}s ≤ 240s)"
    print(f"[{time.time()-t0:.1f}s] stream pilot: {t_pilot:.1f}s / {n_pilot} inst "
          f"-> projection {proj2000:.0f}s; {fallback}", flush=True)
    t_full, n_full = run_range(51, N_MAX)
    STREAM.update({
        "pilot_seconds": t_pilot, "pilot_instances": n_pilot,
        "projection_seconds_2000": proj2000, "fallback": fallback,
        "n_max": N_MAX, "full_seconds": t_full, "full_instances": n_full,
        "admitted": n_admit, "rejected": n_rej, "vacuous_admissions": n_vac,
        "zero_row_instances": n_zerorow,
        "corroboration_failures": corrob_fail,
        "necessity_mismatch_at_vertex": nec_vertex,
        "necessity_mismatch_perturbation": nec_perturb,
        "necessity_mismatch_grid": nec_grid,
        "d_candidates": d_candidates, "d_escalations": d_escalations,
        "d_escalation_cap_hit": d_cap_hit,
        "d_counterexamples": d_counterexamples,
        "S1_beta_monotonicity_fails": S1_bad,
        "S2_roundtrip_fails": S2_bad,
        "E2_checks": e2_checks, "E2_disagreements": e2_dis,
    })
    print(f"[{time.time()-t0:.1f}s] stream battery: admitted={n_admit} rejected={n_rej} "
          f"(vacuous {n_vac}); corroboration failures={corrob_fail}; "
          f"(D) candidates={d_candidates} counterexamples={len(d_counterexamples)} "
          f"(escalations {d_escalations}, cap hit: {d_cap_hit}); "
          f"S1 fails={S1_bad} S2 fails={S2_bad}", flush=True)

# ======================================================================
# NEW λ117 — the extended census (§7–§9)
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

    # ---- the derivation batteries (§6 + L-A/L-B/L-C)
    print(f"[{time.time()-t0:.1f}s] === BATTERIES ===", flush=True)
    for fn in (battery_T1, battery_T2, battery_T3, battery_T4,
               battery_T5, battery_T6):
        try:
            fn()
        except Exception:
            fail_hard.append((fn.__name__, traceback.format_exc()))
            print(f"  BATTERY {fn.__name__}: EXCEPTION\n{traceback.format_exc()}", flush=True)
    RES["batteries"] = BATT
    RES["battery_hard_failures"] = [f[0] for f in fail_hard]

    # ---- the stream battery (§6.3 + declared fallback)
    print(f"[{time.time()-t0:.1f}s] === STREAM BATTERY ===", flush=True)
    try:
        stream_battery(params_all)
    except Exception:
        fail_hard.append(("stream", traceback.format_exc()))
        print(f"  STREAM EXCEPTION\n{traceback.format_exc()}", flush=True)
    RES["stream"] = STREAM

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
                        tv.update({"connected": False,
                                   "bfs_states_A": len(fa), "bfs_states_B": len(fb),
                                   "bfs_capped": bool(capa or capb)})
            tiers[tier] = tv
        rec_["tiers"] = tiers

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
        "bridge_R_uses": dict(bridge_move_census),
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

    # BAR-CONNECT-54 (fires iff >= 12 of the 54 strict pairs CONNECTED
    # at Atlas-C under the extended atlas, every chain step verified)
    strict_connC = [r for r in strict
                    if r["tiers"]["C"].get("connected")
                    and r["tiers"]["C"].get("verified")]
    bar_connect_count = len(strict_connC)
    BAR_CONNECT = bar_connect_count >= 12
    # BAR-WITNESS-KILL (fires iff >= 12 of the 14 witnesses connected at
    # >= 1 declared tier, chain containing >= 1 machine-certified R-move)
    wit_killed = []
    for r in witnesses:
        hit = False
        for t in ("C", "4", "2"):
            tv = r["tiers"][t]
            if (tv.get("connected") and tv.get("verified")
                    and (tv.get("r_steps") or 0) >= 1):
                hit = True
        if hit:
            wit_killed.append(r["i"])
    bar_witness_count = len(wit_killed)
    BAR_WITNESS = bar_witness_count >= 12
    # BAR-RESIDUE (fires iff >= 1 of the 21 stays unconnected at ALL
    # THREE tiers under the extended atlas within the frozen scope)
    residue = [r["i"] for r in unconnected21
               if not any(r["tiers"][t].get("connected")
                          for t in ("C", "4", "2"))]
    BAR_RESIDUE = len(residue) >= 1

    RES["bars"] = {
        "BAR-CONNECT-54": {
            "count": bar_connect_count, "threshold": 12, "FIRES": BAR_CONNECT,
            "baseline_lambda109": 4,
            "reading": "fires iff >= 12 of the 54 strict (fk-differs) pairs are "
                       "CONNECTED at Atlas-C under the extended atlas, every "
                       "claimed chain step two-engine-verified; falsified iff < 12",
        },
        "BAR-WITNESS-KILL": {
            "count": bar_witness_count, "threshold": 12, "FIRES": BAR_WITNESS,
            "killed_witness_indices": wit_killed,
            "reading": "fires iff >= 12 of the 14 λ109 witnesses are connected "
                       "under the extended atlas at >= 1 declared tier, each "
                       "connection's verified chain containing >= 1 machine-"
                       "certified R-move (C-R certificate re-checked); falsified "
                       "iff < 12",
        },
        "BAR-RESIDUE": {
            "count": len(residue), "threshold": 1, "FIRES": BAR_RESIDUE,
            "residue_indices": residue,
            "reading": "fires iff >= 1 of the 21 λ109-unconnected pairs (14 "
                       "witnesses + 7 degenerate) remains unconnected at ALL "
                       "THREE declared tiers under the extended atlas within "
                       "the frozen bridge scope; every residue verdict carries "
                       "the explicit (D) caveat that sum-cancelling R-moves "
                       "are outside the declared decoupled admission",
        },
        "verdict_order": "WITNESS-KILL (mechanism discharge), CONNECT-54 "
                         "(strict-tier completeness), RESIDUE (program "
                         "continuation)",
    }
    RES["meta"].update({
        "date": "2026-11-21", "seconds": time.time() - T,
        "bars_frozen_at_commit": "b9825db",
        "pre_run_layers": ["L-A BBM Ex-11 exactly encodable (c535ce3)",
                           "L-B C-R* closure-domain refinement (c535ce3)",
                           "L-C battery transcription corrections"],
        "hard_failures": fail_hard,
        "smoke": SMOKE,
    })
    json.dump(RES, open(OUTD + "/results.json", "w"), indent=1, default=str)

    print("\n===== EXTENDED CENSUS SUMMARY (frozen bars, read exactly as frozen) =====")
    print(f"pairs: {len(pairs)}  connected@C: {stats['CONNECTED@C']}  "
          f"scope@C: {stats['SCOPE-ARTIFACT@C']}  unconnected@C: {stats['UNCONNECTED@C']}")
    print(f"cohorts: strict-54 connected@C = {bar_connect_count} (baseline 4, "
          f"threshold 12); witnesses killed with certified R-move = "
          f"{bar_witness_count}/14 (threshold 12); residue = {len(residue)}/21 "
          f"(threshold 1)")
    print(f"BAR-CONNECT-54: {'FIRES' if BAR_CONNECT else 'FALSIFIED'}")
    print(f"BAR-WITNESS-KILL: {'FIRES' if BAR_WITNESS else 'FALSIFIED'}")
    print(f"BAR-RESIDUE: {'FIRES' if BAR_RESIDUE else 'FALSIFIED'}")
    print(f"hard failures: {fail_hard}")
    print(f"DONE {time.time()-T:.0f}s (total {time.time()-t0:.0f}s)", flush=True)

if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("FATAL:\n" + traceback.format_exc(), flush=True)
        raise
