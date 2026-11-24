#!/usr/bin/env python3
"""λ109 (unit 125) — W4-1 SEED TEST: the gauge-orbit atlas G(N) + the
orbit-completeness census on the λ78 91-pair ground truth.

Preregistration: report.md in this directory (skeleton + frozen bars
commit a310955; pre-run dated layers L-A/L-B at commit 7d945e4).
Bars BAR-CONNECT / BAR-WITNESS / BAR-PARTIAL are FROZEN there.

Provenance (2026-11-21, all read-only):
- lcg / make_net / net_n — copied VERBATIM from
  audits/l78-fg-p1-verify2.py l.26–45. That file executes at module
  level and is NEVER imported; neither is probe_l92.py.
- line_point / exactly_equal / BOXLINES — copied VERBATIM from
  audits/l78-fg-p1-verify2.py l.47–68 (the λ78 machinery arrangement
  test — engine E4 here).
- sha — copied VERBATIM from audits/l78-fg-p1-audit.py (the λ78
  func_key convention: sha256 of json.dumps(region, sort_keys=True,
  default=str)).
- profile.py (audits/lambda99-h017-profile-seed/) — imported
  read-only via importlib for par_key / build_params (explicitly SAFE
  to import per the λ109 prompt).
- Machinery: run_fd27.py loader pattern (λ78 verify2 l.13–24) → rp /
  reps; tropics = reps.tropics (certified_box; run_fd27 is
  __main__-guarded, l.486 — import performs no writes).

All arithmetic EXACT (fractions.Fraction). No floats in any verdict
path. CPU only. Read-only on the repo except this directory.
"""

import importlib.util
import itertools
import json
import hashlib
import time
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

R = "/Users/yannikheizmann/github/research"
OUTD = R + "/audits/lambda109-gauge-orbit-atlas"

# ----------------------------------------------------------------------
# Machinery + profile loading (read-only importlib, the λ78 pattern)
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
# COPIED VERBATIM from audits/l78-fg-p1-verify2.py l.26–45 (λ78 stream
# convention; frozen-sub seed 20261120, fresh seed 20261122; raw 1-based
# index; module-level-executing original NEVER imported) — 2026-11-21.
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

# COPIED VERBATIM from audits/l78-fg-p1-verify2.py l.47–68 (λ78 exact
# machinery arrangement-vertex equality decision on [-2,2]^2) — E4.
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

# COPIED VERBATIM from audits/l78-fg-p1-audit.py (λ78 func_key sha).
def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

# ----------------------------------------------------------------------
# Params representation: (W1, b1, W2, b2, outw) — nested lists of F.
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
# ----------------------------------------------------------------------

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x[0] + W1[i][1] * x[1] + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

# ----------------------------------------------------------------------
# Engine E3: independent exact on-box decision (arrangement-vertex test
# on the closed [-2,2]^2; reimplemented from the λ78 argument).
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

def e3_constant(p):
    """f|_box constant decision (degenerate cohort flag), from E3's
    vertex values of a single net."""
    pts = arrangement_vertices(kink_lines(p), F(2))
    vals = [f_eval(p, x) for x in pts]
    return all(v == vals[0] for v in vals), len(pts)

# ----------------------------------------------------------------------
# Exact box-activity certificates.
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
# ----------------------------------------------------------------------

_Mc_cache = {}

def certified_M(p):
    s = ser(p)
    if s not in _Mc_cache:
        _Mc_cache[s] = tropics.certified_box(mk_net(p))[1]
    return _Mc_cache[s]

# ----------------------------------------------------------------------
# The atlas move inventory (see report.md §4 + dated layer L-A).
# Every canonicalization transformation below is one of the declared
# moves; each is logged with (type, before, after).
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
# canon_tier: the canonicalization pipeline (report.md §5 + L-A).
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
# Chain assembly + step verification (E1/E2/E3 + scope data; report
# §5 + dated layer L-B).
# ----------------------------------------------------------------------

def invert_log(log):
    out = []
    for r in reversed(log):
        out.append({"t": "inv:" + r["t"], "desc": "inverse of " + r["desc"],
                    "b": r["a"], "a": r["b"]})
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
# Bounded status-move BFS (report §5; composition bound: <=3 B-moves
# per side; expected vacuous — every B-move is canon-absorbing at
# tiers 4/2, and at tier C the only non-absorbing edges are
# column-carrying revivals, explored here within the bound).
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
# Ground truth loading.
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
# Canon stability battery (machine verification of orbit-invariance).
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

# ----------------------------------------------------------------------
# Main census.
# ----------------------------------------------------------------------

def main():
    T = time.time()
    RES = {"meta": {}, "fidelity": {}, "battery": {}, "pairs": []}

    # ---- stream fidelity: 10,000/10,000 par_key byte-match (λ104/λ99)
    keys = json.load(open(R + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))
    params_all = profile.build_params()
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

    # ---- canon stability battery
    bfails = battery()
    RES["battery"] = {"fails": bfails}
    assert bfails == 0, "CANON BATTERY FAILURE"

    # ---- E1 vs machinery engine cross-check on a sample net (and the
    # linear-output confirmation)
    s = build_params_of("frozen-sub", 7)
    nb = mk_net(s)
    dis = 0
    for x in grid_points(4, 17):
        if rp.forward(nb, x)[0][0] != f_eval(s, x):
            dis += 1
    print(f"[{time.time()-t0:.1f}s] engine cross-check (f_eval vs rp.forward, "
          f"17x17 on [-4,4]^2): disagreements = {dis}", flush=True)
    RES["meta"]["engine_cross_check_disagreements"] = dis
    assert dis == 0, "ENGINE DISAGREEMENT (output linearity assumption?)"

    pairs = load_pairs()
    print(f"[{time.time()-t0:.1f}s] ground truth loaded: {len(pairs)} pairs "
          f"across 12 groups", flush=True)
    assert len(pairs) == 91, "GROUND TRUTH SIZE MISMATCH"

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

    stats = defaultdict(int)
    chain_lengths = []
    move_census = defaultdict(int)
    hardest = None

    for idx, pr in enumerate(pairs):
        rep = pr["rep"]; vs = pr["vs"]
        ea, eb = endpoint(*rep), endpoint(*vs)
        pa, pb = ea["params"], eb["params"]

        rec_ = {"i": idx, "fp": pr["fp"], "rep": list(rep), "vs": list(vs)}

        # ---- ground-truth re-verification (λ78) ----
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
        if not (ok3 and eq_l78 and fk_diff and
                ea.get("route_check_fails") == 0 and
                eb.get("route_check_fails") == 0):
            rec_["GROUND_TRUTH_FLAG"] = "check the fields above"

        # ---- census per tier ----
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
                tv.update({"connected": True, "verified": okc,
                           "chain_len": len(chain),
                           "step_fail_moves": [s["move"] for s in steps
                                               if not (s["E1_grid_mismatch"] == 0
                                                       and s["E2_grid_mismatch"] == 0
                                                       and s["E2_engine_disagree"] == 0
                                                       and s["E3_box_equal"])],
                           "move_types": sorted(set(s["move"] for s in steps))})
                if okc:
                    chain_lengths.append((len(chain), idx, tier))
                    for s in steps:
                        move_census[s["move"]] += 1
                    if hardest is None or len(chain) > hardest[0]:
                        hardest = (len(chain), idx, tier)
                else:
                    stats[f"UNVERIFIED@{tier}"] += 1
            else:
                # bounded BFS (expected vacuous; preregistered bound)
                fa, capa = bfs(pa, pb, tier, invertible_only=False)
                fb, capb = bfs(pb, pa, tier, invertible_only=True)
                meet = None
                for s in fa:
                    if s in fb:
                        meet = s
                        break
                if meet is not None:
                    mid = fa[meet] + invert_log(fb[meet])
                    chain = cA[1] + mid + invert_log(cB[1])
                    okc, steps = verify_chain(chain, tier)
                    tv.update({"connected": True, "via": "BFS", "verified": okc,
                               "chain_len": len(chain)})
                else:
                    tv.update({"connected": False,
                               "bfs_states_A": len(fa), "bfs_states_B": len(fb),
                               "bfs_capped": bool(capa or capb)})
            tiers[tier] = tv
        rec_["tiers"] = tiers

        # ---- near-miss diff at the widest declared tier (canon_2) ----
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
            # active-row multiset comparison on [-2,2]^2 (weak lemma,
            # frozen inventory) — NORMALIZED shapes (positive rescaling
            # absorbed), else raw proportional rows would spuriously differ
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

        # ---- classification per the frozen verdict logic ----
        connC = tiers["C"].get("connected") and tiers["C"].get("verified", False)
        conn4 = tiers["4"].get("connected") and tiers["4"].get("verified", False)
        conn2 = tiers["2"].get("connected") and tiers["2"].get("verified", False)
        if connC:
            rec_["verdict"] = "CONNECTED-ALL-TIERS"
            stats["CONNECTED@C"] += 1
        elif conn4 or conn2:
            rec_["verdict"] = "SCOPE-ARTIFACT-(b)"
            rec_["wider_tier_chain"] = "tier4" if conn4 else "tier2"
            stats["SCOPE-ARTIFACT@C"] += 1
        else:
            if rec_["f_box_constant"]:
                rec_["verdict"] = "UNCONNECTED-DEGENERATE (never a witness)"
            else:
                rec_["verdict"] = "WITNESS-CANDIDATE-(a)"
            stats["UNCONNECTED@C"] += 1
        if tiers["2"].get("connected"):
            stats["CONNECTED@2"] += 1
        RES["pairs"].append(rec_)

        # log chains for connected pairs (machine-checkable)
        if connC or conn4 or conn2:
            tier_use = "C" if connC else ("4" if conn4 else "2")
            chain = canon(pa, tier_use)[1] + invert_log(canon(pb, tier_use)[1])
            rec_["chain_tier"] = tier_use
            rec_["chain"] = chain

        if (idx + 1) % 10 == 0:
            print(f"[{time.time()-t0:.1f}s] pair {idx+1}/91 processed", flush=True)

    # ---- summary ----
    RES["summary"] = {
        "pairs": len(pairs),
        "connected_atlasC": stats["CONNECTED@C"],
        "connected_atlas2": stats["CONNECTED@2"],
        "unconnected_atlasC": stats["UNCONNECTED@C"],
        "scope_artifact_atlasC": stats["SCOPE-ARTIFACT@C"],
        "stats": dict(stats),
        "chain_move_census": dict(move_census),
        "hardest_chain": None if hardest is None else
            {"len": hardest[0], "pair_index": hardest[1], "tier": hardest[2]},
    }
    lens = [c[0] for c in chain_lengths]
    RES["summary"]["chain_lengths"] = {
        "min": min(lens) if lens else None, "max": max(lens) if lens else None,
        "mean": (sum(lens) / len(lens)) if lens else None,
    }
    RES["meta"].update({
        "date": "2026-11-21", "seconds": time.time() - T,
        "bars_frozen_at_commit": "a310955",
        "pre_run_layers": ["L-A inventory extension (A11/A12)",
                           "L-B per-tier verification grid scope"],
    })
    json.dump(RES, open(OUTD + "/results.json", "w"), indent=1, default=str)

    print("\n===== CENSUS SUMMARY (pre-registered bars: read at Atlas-C) =====")
    print(f"pairs: {len(pairs)}")
    print(f"CONNECTED@C (BAR-CONNECT contribution): {stats['CONNECTED@C']}")
    print(f"SCOPE-ARTIFACT@C (connected wider tier only): {stats['SCOPE-ARTIFACT@C']}")
    print(f"UNCONNECTED@C (all tiers): {stats['UNCONNECTED@C']}")
    print(f"CONNECTED@2 (widest tier): {stats['CONNECTED@2']}")
    print(f"chain lengths: min={RES['summary']['chain_lengths']['min']} "
          f"max={RES['summary']['chain_lengths']['max']}")
    print(f"move census: {dict(move_census)}")
    print(f"hardest: {RES['summary']['hardest_chain']}")
    n_wit = sum(1 for r in RES["pairs"] if r.get("verdict") == "WITNESS-CANDIDATE-(a)")
    n_deg = sum(1 for r in RES["pairs"] if r.get("verdict", "").startswith("UNCONNECTED-DEGENERATE"))
    print(f"witness candidates (a): {n_wit}; degenerate unconnected: {n_deg}")
    print(f"DONE {time.time()-T:.0f}s (total {time.time()-t0:.0f}s)", flush=True)

if __name__ == "__main__":
    main()
