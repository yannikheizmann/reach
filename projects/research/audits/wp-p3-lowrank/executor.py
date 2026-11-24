#!/usr/bin/env python3
"""WP-P3 executor — implements audits/wp-p3-lowrank/skeleton.md (7c9f0e1)
EXACTLY. Orchestrator-executed after four lane deaths (attempt 1
liveness-only; attempt 2 died post-skeleton; executor attempt 3 zero
artifacts; attempt 4 liveness-only). All WP-H machinery is IMPORTED,
never re-transcribed (§1).

EXECUTOR'S DATED PRE-RUN NOTES (2026-11-22, before any run; never smoothed):
 C-X-d: the §2.3 table's X row says d = 22/19/21, but X's DECLARED scope
   (3h2 map params + W1, b1, b2, W3, b3 free) gives d = 22/20/23
   (a1 [2,3,2,1]: 6+6+3+2+2+1 = 20; a2 [2,4,2,1]: 6+8+4+2+2+1 = 23).
   The DECLARED scope governs; the larger count is charged — against the
   predictor. Bars are unaffected either way (X dies by a wide margin).
 C-H2: hand case H2's STATED intermediate fixpoint (u = (7/48, 7/24),
   c = (12/7, 24/7, 6/7)) is NOT reachable from the frozen init
   c0 = (1,1,1) under the §2.2 u-first order — that init reaches
   u = (7/24, 7/12), c = (6/7, 12/7, 3/7) in one step with objective 0;
   the skeleton's stated pair is a different scaling of the same exact
   factorization (it is the fixpoint of a different init). The control is
   judged on what the accounting uses — objective == 0 and the POST-GAUGE
   conveyed values ((1/2, 1), (1/2, 1, 1/4)) — both hold exactly under the
   frozen conventions. Stated intermediates corrected here, dated.
 C-const-expected: §4's expectation (15 constant / 21 nonconstant) is
   superseded by the orchestrator's certified closure of 2026-11-22
   (14 / 22; dated correction landed in the WP-H report). The skeleton's
   own C-const control anticipated a possible mismatch ("MISMATCH =
   recorded surprise; the EXACT classification governs"); this run
   reports N_nc from its OWN vertex-sufficiency classifier and recomputes
   the bar threshold = ceil(N_nc/2) per the frozen rule.
 C-R-full: on random controls the 1/256 parameter grid cannot convey an
   off-grid U exactly (random weights live on the 1/(64*fan-in) grids);
   R-full therefore verifies the fit path EXACTLY there (the factor
   solve U·V = T in Fractions + self-ε = 0), and the literal
   identity-factorization path (ĝ = q₈(T·I) = T, residual ≡ 0, ε = 0 at
   every b) on all 36 trained nets. This is the control's stated intent:
   the fit path reproduces the net; the instrument sees the identity.
 C-rand-grid: random controls are CONTEXT ONLY (no bars). Their free
   tensors are conveyed at their NATIVE grids (k = param·(64·fan_in) per
   tensor, biases k = param·64), one common width over all conveyed
   integers; fitted params are q₈'d as everywhere. Registered bars depend
   only on trained nets (all conveyed at the 1/256 grid).
"""

import json
import math
import os
import statistics
import sys
import time
from datetime import datetime
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

import importlib.util
_spec = importlib.util.spec_from_file_location(
    "wph_p3", os.path.join(ROOT, "audits", "wp-harness-protocol",
                           "executor.py"))
WPHM = importlib.util.module_from_spec(_spec)
sys.argv = [sys.argv[0]]
_spec.loader.exec_module(WPHM)

CEN = WPHM.CEN
CHECKS = []


def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), str(detail)))
    if not cond:
        print(f"  FAIL: {name} :: {detail}")
    return bool(cond)


def _F(x):
    if isinstance(x, float):
        raise TypeError(f"float in exact-value path: {x!r}")
    if isinstance(x, F):
        return x
    if isinstance(x, int):
        return F(x)
    raise TypeError(f"non-exact value: {x!r}")


def q8(v):
    return WPHM.q_b(_F(v), 8)


def qb(v, b):
    if not isinstance(b, int):
        raise TypeError(f"non-int budget: {b!r}")
    return WPHM.q_b(_F(v), b)


# ---------------- exact linear algebra in Fractions -------------------------

def solve_exact(A, b):
    """Unique exact solution of square nonsingular A x = b (Gaussian
    elimination); None if singular."""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    piv_row = 0
    for col in range(n):
        pr = None
        for r in range(piv_row, n):
            if M[r][col] != 0:
                pr = r
                break
        if pr is None:
            return None
        M[piv_row], M[pr] = M[pr], M[piv_row]
        pv = M[piv_row][col]
        M[piv_row] = [v / pv for v in M[piv_row]]
        for r in range(n):
            if r != piv_row and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][j] - f * M[piv_row][j] for j in range(n + 1)]
        piv_row += 1
    if piv_row < n:
        return None
    return [M[i][n] for i in range(n)]


def minnorm_lsq(A, t):
    """Moore-Penrose minimum-norm LS solution of min ||Ax - t||:
    particular solution of the normal equations (free variables 0,
    frozen), then projection off the nullspace. Exact, deterministic."""
    m, n = len(A), len(A[0])
    At = [[A[i][j] for i in range(m)] for j in range(n)]
    G = [[sum(At[r][i] * At[c][i] for i in range(m)) for c in range(n)]
         for r in range(n)]
    AtT = [sum(At[r][i] * t[i] for i in range(m)) for r in range(n)]
    xp = solve_exact(G, AtT)
    if xp is None:
        M = [G[r][:] + [AtT[r]] for r in range(n)]
        piv_row = 0
        piv_cols = []
        for col in range(n):
            pr = None
            for r in range(piv_row, n):
                if M[r][col] != 0:
                    pr = r
                    break
            if pr is None:
                continue
            M[piv_row], M[pr] = M[pr], M[piv_row]
            pv = M[piv_row][col]
            M[piv_row] = [v / pv for v in M[piv_row]]
            for r in range(n):
                if r != piv_row and M[r][col] != 0:
                    f = M[r][col]
                    M[r] = [M[r][j] - f * M[piv_row][j]
                            for j in range(n + 1)]
            piv_cols.append(col)
            piv_row += 1
        for r in range(piv_row, n):
            if M[r][n] != 0:
                raise AssertionError("normal equations inconsistent")
        xp = [F(0)] * n
        for r, pc in enumerate(piv_cols):
            xp[pc] = M[r][n]
    # nullspace of G
    M = [row[:] for row in G]
    mG, nG = n, n
    piv_row = 0
    piv_cols = []
    for col in range(nG):
        pr = None
        for r in range(piv_row, mG):
            if M[r][col] != 0:
                pr = r
                break
        if pr is None:
            continue
        M[piv_row], M[pr] = M[pr], M[piv_row]
        pv = M[piv_row][col]
        M[piv_row] = [v / pv for v in M[piv_row]]
        for r in range(mG):
            if r != piv_row and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][j] - f * M[piv_row][j] for j in range(nG)]
        piv_cols.append(col)
        piv_row += 1
    free = [c for c in range(nG) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [F(0)] * nG
        v[fc] = F(1)
        for r, pc in enumerate(piv_cols):
            v[pc] = -M[r][fc]
        basis.append(v)
    if not basis:
        return xp
    k = len(basis)
    NtN = [[sum(basis[a][i] * basis[b_][i] for i in range(n))
            for b_ in range(k)] for a in range(k)]
    Ntx = [sum(basis[a][i] * xp[i] for i in range(n)) for a in range(k)]
    y = solve_exact(NtN, Ntx)
    assert y is not None, "nullspace Gram singular"
    x = xp[:]
    for a in range(k):
        for i in range(n):
            x[i] -= y[a] * basis[a][i]
    return x


# ---------------- ALS (§2.2, §2.4 frozen conventions) -------------------------

def als_rank1(T, maxit=30):
    """Init v0 = (1..1) on the COLUMN factor; one iteration = u-update
    then v-update; stop on exact objective equality or t = 30.
    Zero-denominator guard: stop at the zero matrix, canonical conveyed
    u ≡ 0, v ≡ (1..1). Gauge at END: s = max|u_i|.
    Returns (u_conv, v_conv, obj, zero_stop, u_raw, v_raw)."""
    m, n = len(T), len(T[0])
    v = [F(1)] * n
    u = [F(0)] * m
    obj = F(0)
    obj_prev = None
    zero_stop = False
    for t in range(1, maxit + 1):
        dv = sum(x * x for x in v)
        if dv == 0:
            zero_stop = True
            break
        u = [sum(T[i][j] * v[j] for j in range(n)) / dv for i in range(m)]
        du = sum(x * x for x in u)
        if du == 0:
            zero_stop = True
            break
        v = [sum(T[i][j] * u[i] for i in range(m)) / du for j in range(n)]
        obj = sum((T[i][j] - u[i] * v[j]) ** 2
                  for i in range(m) for j in range(n))
        if obj_prev is not None and obj == obj_prev:
            break
        obj_prev = obj
    if zero_stop:
        return ([F(0)] * m, [F(1)] * n, F(0), True,
                [F(0)] * m, [F(1)] * n)
    u_raw, v_raw = u[:], v[:]
    if any(x != 0 for x in u):
        s = max(abs(x) for x in u)
        return ([x / s for x in u], [x * s for x in v], obj, False,
                u_raw, v_raw)
    return (u, v, obj, False, u_raw, v_raw)


def als_shared(Ts, maxit=30):
    """S4 joint ALS: init u0 = (1..1), c-update FIRST, then u-update
    (§2.4). Zero-guards as als_rank1. Gauge s = max|u_i| at END.
    Returns (u_conv, cs_conv, obj, zero_stop, u_raw, cs_raw)."""
    m, n = len(Ts[0]), len(Ts[0][0])
    K = len(Ts)
    u = [F(1)] * m
    cs = [[[F(1)] * n for _ in range(K)]]
    obj = F(0)
    obj_prev = None
    zero_stop = False
    for t in range(1, maxit + 1):
        du = sum(x * x for x in u)
        if du == 0:
            zero_stop = True
            break
        cs = [[sum(Ts[k][i][j] * u[i] for i in range(m)) / du
               for j in range(n)] for k in range(K)]
        dc = sum(cs[k][j] ** 2 for k in range(K) for j in range(n))
        if dc == 0:
            zero_stop = True
            break
        u = [sum(cs[k][j] * Ts[k][i][j] for k in range(K) for j in range(n))
             / dc for i in range(m)]
        obj = sum((Ts[k][i][j] - u[i] * cs[k][j]) ** 2
                  for k in range(K) for i in range(m) for j in range(n))
        if obj_prev is not None and obj == obj_prev:
            break
        obj_prev = obj
    if zero_stop:
        return ([F(0)] * m, [[F(1)] * n for _ in range(K)], F(0), True,
                [F(0)] * m, [[F(1)] * n for _ in range(K)])
    u_raw, cs_raw = u[:], [row[:] for row in cs]
    if any(x != 0 for x in u):
        s = max(abs(x) for x in u)
        return ([x / s for x in u], [[x * s for x in row] for row in cs],
                obj, False, u_raw, cs_raw)
    return (u, cs, obj, False, u_raw, cs_raw)


# ---------------- S2: exact optimal rank-≤2 factorization --------------------

def rank_factor(T):
    """U = leftmost-pivot columns, V solves U·V = T (consistent; free
    variables 0). Returns (U, V, r, pivots) with U m×r, V r×n, exact."""
    m, n = len(T), len(T[0])
    M = [row[:] for row in T]
    piv_row = 0
    piv_cols = []
    for col in range(n):
        pr = None
        for r in range(piv_row, m):
            if M[r][col] != 0:
                pr = r
                break
        if pr is None:
            continue
        M[piv_row], M[pr] = M[pr], M[piv_row]
        pv = M[piv_row][col]
        M[piv_row] = [v / pv for v in M[piv_row]]
        for r in range(m):
            if r != piv_row and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][j] - f * M[piv_row][j] for j in range(n)]
        piv_cols.append(col)
        piv_row += 1
    r = len(piv_cols)
    if r == 0:
        return [], [], 0, []
    U = [[T[i][c] for c in piv_cols] for i in range(m)]
    V = []
    for j in range(n):
        AU = [U[i][:] + [T[i][j]] for i in range(m)]
        rr = 0
        for c in range(r):
            pr = None
            for row in range(rr, m):
                if AU[row][c] != 0:
                    pr = row
                    break
            assert pr is not None, "U lost column rank"
            AU[rr], AU[pr] = AU[pr], AU[rr]
            pv = AU[rr][c]
            AU[rr] = [v / pv for v in AU[rr]]
            for row in range(m):
                if row != rr and AU[row][c] != 0:
                    f = AU[row][c]
                    AU[row] = [AU[row][q] - f * AU[rr][q]
                               for q in range(r + 1)]
            rr += 1
        for row in range(rr, m):
            assert AU[row][r] == 0, "U v = t inconsistent"
        V.append([AU[i][r] for i in range(r)])
    V = [[V[j][i] for j in range(n)] for i in range(r)]
    return U, V, r, piv_cols


# ---------------- parameter field (§3) ---------------------------------------

def param_field(conveyed, grids, extra_bits=0):
    """conveyed: list of Fractions; grids: parallel list of grid
    denominators (256 on trained; native on random, dated note
    C-rand-grid). Returns (C(G) bits, width w, k ints) with the 5-bit
    self-describing width header; empty conveyed list → C(G) = 0 (the
    null map is a corpus-format constant, §3)."""
    assert len(conveyed) == len(grids)
    if not conveyed:
        return 0, 0, []
    ks = []
    for p, g in zip(conveyed, grids):
        t = _F(p) * g
        assert t.denominator == 1, f"param off its grid: {p} vs 1/{g}"
        ks.append(int(t))
    w = 1
    for k in ks:
        w = max(w, abs(k).bit_length() + 1)
    assert w <= 32, "width overflow (BLOCKER per §3)"
    for k in ks:
        assert abs(k) < (1 << (w - 1)), f"|k|={k} >= 2^(w-1), w={w}"
    return 5 + len(ks) * w + extra_bits, w, ks


# ---------------- nets and tensors -------------------------------------------

def tensors(net):
    L = net.layers
    (W1, b1), (W2, b2), (W3, b3) = L[0], L[1], L[2]
    return W1, b1, W2, b2, W3, b3


def layers_of(net):
    """net.layers → plain list of (W, b) pairs with _F-verified
    Fractions (importable machinery consumes this shape)."""
    res = []
    for (W, b) in net.layers:
        res.append(([[ _F(x) for x in row] for row in W],
                    [_F(x) for x in b]))
    return res


def native_grids(sizes):
    """Random-control free-tensor grids (census random_net rule):
    W_ell entries k/(64·fan_in), biases k/64."""
    h1, h2 = sizes[1], sizes[2]
    gW1, gb1 = 64 * sizes[0], 64
    gW2, gb2 = 64 * h1, 64
    gW3, gb3 = 64 * h2, 64
    return {"W1": gW1, "b1": gb1, "W2": gW2, "b2": gb2,
            "W3": gW3, "b3": gb3}


TRAINED_GRID = {"W1": 256, "b1": 256, "W2": 256, "b2": 256,
                "W3": 256, "b3": 256}


def free_entries(W, b, name, grids):
    return [x for row in W for x in row] + list(b), \
           [grids[name]] * (sum(len(r) for r in W) + len(b))


# ---------------- the five families (§2) ------------------------------------

def fit_per_net(net, sizes, grids):
    """Fits S3, S1, X, S2. Returns dict family → record with:
    conveyed (list), grids (list), ghat (dict tensor→matrix/vector),
    scope (list), cg (bits), w, extras."""
    W1, b1, W2, b2, W3, b3 = tensors(net)
    h1, h2 = sizes[1], sizes[2]
    out = {}

    # ---- S3 chan: [W1|b1] ≈ u1 c1ᵀ, [W2|b2] ≈ u2 c2ᵀ; [W3|b3] free
    T1 = [W1[i][:] + [b1[i]] for i in range(h1)]
    T2 = [W2[i][:] + [b2[i]] for i in range(h2)]
    u1, c1, o1, z1, _, _ = als_rank1(T1)
    u2, c2, o2, z2, _, _ = als_rank1(T2)
    u1q, c1q = [q8(x) for x in u1], [q8(x) for x in c1]
    u2q, c2q = [q8(x) for x in u2], [q8(x) for x in c2]
    ghat = {
        "W1": [[q8(u1q[i] * c1q[j]) for j in range(2)] for i in range(h1)],
        "b1": [q8(u1q[i] * c1q[2]) for i in range(h1)],
        "W2": [[q8(u2q[i] * c2q[j]) for j in range(h1)]
               for i in range(h2)],
        "b2": [q8(u2q[i] * c2q[h1]) for i in range(h2)],
    }
    free_v, free_g = free_entries(W3, b3, "W3", grids)
    conveyed = u1q + c1q + u2q + c2q + free_v
    gg = [256] * (len(u1q) + len(c1q) + len(u2q) + len(c2q)) + free_g
    cg, w, _ = param_field(conveyed, gg)
    out["S3"] = dict(conveyed=conveyed, grids=gg, ghat=ghat,
                     scope=["W1", "b1", "W2", "b2"], cg=cg, w=w,
                     obj=float(o1 + o2), zero=bool(z1 or z2))

    # ---- S1 svd1: W1 ≈ u vᵀ, W2 ≈ u vᵀ; b1, b2, W3, b3 free
    ua, va, oa, za, _, _ = als_rank1(W1)
    ub, vb, ob, zb, _, _ = als_rank1(W2)
    uaq, vaq = [q8(x) for x in ua], [q8(x) for x in va]
    ubq, vbq = [q8(x) for x in ub], [q8(x) for x in vb]
    ghat = {
        "W1": [[q8(uaq[i] * vaq[j]) for j in range(2)]
               for i in range(h1)],
        "W2": [[q8(ubq[i] * vbq[j]) for j in range(h1)]
               for i in range(h2)],
    }
    free_v = (list(b1) + list(b2) + [x for row in W3 for x in row]
              + list(b3))
    free_g = ([grids["b1"]] * h1 + [grids["b2"]] * h2
              + [grids["W3"]] * h2 + [grids["b3"]])
    conveyed = uaq + vaq + ubq + vbq + free_v
    gg = [256] * (len(uaq) + len(vaq) + len(ubq) + len(vbq)) + free_g
    cg, w, _ = param_field(conveyed, gg)
    out["S1"] = dict(conveyed=conveyed, grids=gg, ghat=ghat,
                     scope=["W1", "W2"], cg=cg, w=w,
                     obj=float(oa + ob), obj_w1=float(oa),
                     obj_w2=float(ob), zero=bool(za or zb))

    # ---- X xlayer: W2[j][i] ≈ a_j W1[i][0] + b_j W1[i][1] + c_j
    A = [[W1[i][0], W1[i][1], F(1)] for i in range(h1)]
    xmaps = [minnorm_lsq(A, [W2[j][i] for i in range(h1)])
             for j in range(h2)]
    xq = [[q8(x) for x in row] for row in xmaps]
    gW2 = [[q8(xq[j][0] * W1[i][0] + xq[j][1] * W1[i][1] + xq[j][2])
            for i in range(h1)] for j in range(h2)]
    free_v = ([x for row in W1 for x in row] + list(b1) + list(b2)
              + [x for row in W3 for x in row] + list(b3))
    free_g = ([grids["W1"]] * (2 * h1) + [grids["b1"]] * h1
              + [grids["b2"]] * h2 + [grids["W3"]] * h2
              + [grids["b3"]])
    conveyed = [x for row in xq for x in row] + free_v
    gg = [256] * (3 * h2) + free_g
    cg, w, _ = param_field(conveyed, gg)
    out["X"] = dict(conveyed=conveyed, grids=gg,
                    ghat={"W2": gW2}, scope=["W2"], cg=cg, w=w,
                    obj=None, zero=False)

    # ---- S2 svd2: exact optimal rank-≤2 on W1, W2; b1, b2, W3, b3 free
    U1, V1, r1, pc1 = rank_factor(W1)
    U2, V2, r2, pc2 = rank_factor(W2)
    def gsum(U, V, r, m, n):
        if r == 0:
            return [[F(0)] * n for _ in range(m)]
        Uq = [[q8(x) for x in row] for row in U]
        Vq = [[q8(x) for x in row] for row in V]
        return [[q8(sum(Uq[i][k] * Vq[k][j] for k in range(r)))
                 for j in range(n)] for i in range(m)]
    ghat = {"W1": gsum(U1, V1, r1, h1, 2),
            "W2": gsum(U2, V2, r2, h2, h1)}
    free_v = (list(b1) + list(b2) + [x for row in W3 for x in row]
              + list(b3))
    free_g = ([grids["b1"]] * h1 + [grids["b2"]] * h2
              + [grids["W3"]] * h2 + [grids["b3"]])
    fac_v = ([x for row in U1 for x in row] + [x for row in V1 for x in row]
             + [x for row in U2 for x in row]
             + [x for row in V2 for x in row])
    fac_v = [q8(x) for x in fac_v]
    conveyed = fac_v + free_v
    gg = [256] * len(fac_v) + free_g
    cg, w, _ = param_field(conveyed, gg, extra_bits=8)  # two 4-bit pivots
    out["S2"] = dict(conveyed=conveyed, grids=gg, ghat=ghat,
                     scope=["W1", "W2"], cg=cg, w=w, obj=0.0,
                     zero=False, r=(r1, r2), pivots=(pc1, pc2))
    return out


def fit_cell(nets, sizes, grids):
    """S4: joint ALS per (task,arch) cell. Returns per-seed records."""
    h1, h2 = sizes[1], sizes[2]
    T1s, T2s, per_seed = [], [], []
    for net in nets:
        W1, b1, W2, b2, W3, b3 = tensors(net)
        T1s.append([W1[i][:] + [b1[i]] for i in range(h1)])
        T2s.append([W2[i][:] + [b2[i]] for i in range(h2)])
        per_seed.append((W3, b3))
    u1, c1s, o1, z1, _, _ = als_shared(T1s)
    u2, c2s, o2, z2, _, _ = als_shared(T2s)
    u1q = [q8(x) for x in u1]
    u2q = [q8(x) for x in u2]
    c1sq = [[q8(x) for x in row] for row in c1s]
    c2sq = [[q8(x) for x in row] for row in c2s]
    # ONE common width over the cell's entire conveyed field
    cell_params = u1q + u2q
    seed_params, seed_ghats = [], []
    for k, (W3, b3) in enumerate(per_seed):
        c1k, c2k = c1sq[k], c2sq[k]
        ghat = {
            "W1": [[q8(u1q[i] * c1k[j]) for j in range(2)]
                   for i in range(h1)],
            "b1": [q8(u1q[i] * c1k[2]) for i in range(h1)],
            "W2": [[q8(u2q[i] * c2k[j]) for j in range(h1)]
                   for i in range(h2)],
            "b2": [q8(u2q[i] * c2k[h1]) for i in range(h2)],
        }
        free_v, free_g = free_entries(W3, b3, "W3", grids)
        sv = c1k + c2k + free_v
        sg = [256] * (len(c1k) + len(c2k)) + free_g
        seed_params.append((sv, sg))
        seed_ghats.append(ghat)
    all_ks = []
    for p, g in ([(x, 256) for x in cell_params]
                 + [(p, g) for (sv, sg) in seed_params
                    for (p, g) in zip(sv, sg)]):
        t = _F(p) * g
        assert t.denominator == 1
        all_ks.append(int(t))
    w = 1
    for k in all_ks:
        w = max(w, abs(k).bit_length() + 1)
    assert w <= 32
    for k in all_ks:
        assert abs(k) < (1 << (w - 1))
    c_cell = 5 + len(cell_params) * w
    c_seeds = [len(sv) * w for (sv, sg) in seed_params]
    recs = []
    for k in range(len(nets)):
        recs.append(dict(ghat=seed_ghats[k], scope=["W1", "b1", "W2", "b2"],
                         c_cell=c_cell, c_seed=c_seeds[k], w=w,
                         obj=float(o1 + o2), zero=bool(z1 or z2),
                         conveyed=cell_params + seed_params[k][0]))
    return recs


# ---------------- candidates, certified error, entropy ----------------------

def candidate_layers(net, ghat, b):
    """W'_b = ĝ + q_b(w − ĝ) on the predicted scope; free tensors exact."""
    W1, b1, W2, b2, W3, b3 = tensors(net)
    if "W1" in ghat:
        W1 = [[qb(W1[i][j] - ghat["W1"][i][j], b) + ghat["W1"][i][j]
               for j in range(len(W1[0]))] for i in range(len(W1))]
    if "b1" in ghat:
        b1 = [qb(b1[i] - ghat["b1"][i], b) + ghat["b1"][i]
              for i in range(len(b1))]
    if "W2" in ghat:
        W2 = [[qb(W2[i][j] - ghat["W2"][i][j], b) + ghat["W2"][i][j]
               for j in range(len(W2[0]))] for i in range(len(W2))]
    if "b2" in ghat:
        b2 = [qb(b2[i] - ghat["b2"][i], b) + ghat["b2"][i]
              for i in range(len(b2))]
    if "W3" in ghat:
        W3 = [[qb(W3[i][j] - ghat["W3"][i][j], b) + ghat["W3"][i][j]
               for j in range(len(W3[0]))] for i in range(len(W3))]
    if "b3" in ghat:
        b3 = [qb(b3[i] - ghat["b3"][i], b) + ghat["b3"][i]
              for i in range(len(b3))]
    return [[W1, b1], [W2, b2], [W3, b3]]


def cert_err(sizes, true_layers, cand_layers):
    A = WPHM.build_ipnet(sizes, true_layers)
    B = WPHM.build_ipnet(sizes, cand_layers)
    return WPHM.certified_error(A, B)


def residual_entropy(net, ghat, b):
    """Per-layer empirical entropy of the residual symbols, grouped like
    row zero (per layer: W rows row-major, then the bias if predicted).
    entropy_accounting multiplies by 2^b internally — feed q_b values."""
    W1, b1, W2, b2, W3, b3 = tensors(net)
    def rT(T, G):
        return [[qb(T[i][j] - G[i][j], b) for j in range(len(T[0]))]
                for i in range(len(T))]
    def rV(v, g):
        return [qb(v[i] - g[i], b) for i in range(len(v))]
    pseudo = []
    l1 = (rT(W1, ghat["W1"]) if "W1" in ghat else [],
          rV(b1, ghat["b1"]) if "b1" in ghat else [])
    l2 = (rT(W2, ghat["W2"]) if "W2" in ghat else [],
          rV(b2, ghat["b2"]) if "b2" in ghat else [])
    l3 = (rT(W3, ghat["W3"]) if "W3" in ghat else [],
          rV(b3, ghat["b3"]) if "b3" in ghat else [])
    for (W, bias) in (l1, l2, l3):
        if W or bias:
            pseudo.append((W, bias))
    return WPHM.entropy_accounting(pseudo, b)


def radius(net, ghat):
    """max |w − ĝ| over the predicted scope (exact Fractions)."""
    W1, b1, W2, b2, W3, b3 = tensors(net)
    pairs = []
    if "W1" in ghat:
        pairs += [(W1[i][j], ghat["W1"][i][j])
                  for i in range(len(W1)) for j in range(2)]
    if "b1" in ghat:
        pairs += [(b1[i], ghat["b1"][i]) for i in range(len(b1))]
    if "W2" in ghat:
        pairs += [(W2[i][j], ghat["W2"][i][j])
                  for i in range(len(W2)) for j in range(len(W2[0]))]
    if "b2" in ghat:
        pairs += [(b2[i], ghat["b2"][i]) for i in range(len(b2))]
    if "W3" in ghat:
        pairs += [(W3[i][j], ghat["W3"][i][j])
                  for i in range(len(W3)) for j in range(len(W3[0]))]
    if "b3" in ghat:
        pairs += [(b3[i], ghat["b3"][i]) for i in range(len(b3))]
    return max((abs(a - c) for (a, c) in pairs), default=F(0))


def is_constant_exact(sizes, layers):
    """§4 C-const: f constant on B iff f takes the SAME exact value at
    all vertices of its OWN arrangement ∩ box (own crease lines + box
    edges; the vertex-sufficiency theorem applied to f alone)."""
    A = WPHM.build_ipnet(sizes, layers)
    lines = sorted(set(A["lines"]) | set(WPHM.EDGES))
    df = A["den_factor"]
    vals = set()
    n = len(lines)
    for i in range(n):
        a1, a2, c1 = lines[i]
        for j in range(i + 1, n):
            e1, e2, c2 = lines[j]
            det = a1 * e2 - a2 * e1
            if det == 0:
                continue
            nx = a2 * c2 - c1 * e2
            ny = c1 * e1 - a1 * c2
            if det < 0:
                det, nx, ny = -det, -nx, -ny
            if abs(nx) > 2 * det or abs(ny) > 2 * det:
                continue
            vals.add(F(WPHM.eval_int(A, nx, ny, det), det * df))
            if len(vals) > 1:
                return False, None
    return True, (vals.pop() if vals else None)


# ---------------- curves and floors (§3) -------------------------------------

def family_curve(net, sizes, rec, bmax):
    """Per-budget curve for a per-net family."""
    layers = layers_of(net)
    curve = []
    for b in range(bmax + 1):
        cand = candidate_layers(net, rec["ghat"], b)
        err, arg = cert_err(sizes, layers, cand)
        ent_bits, per_layer, raw = residual_entropy(net, rec["ghat"], b)
        total = math.ceil(rec["cg"] / 8) + math.ceil(ent_bits / 8)
        curve.append({"b": b, "err": str(err), "err_f": float(err),
                      "argmax": arg, "ent_bits": round(ent_bits, 6),
                      "ent_bytes": math.ceil(ent_bits / 8),
                      "per_layer": per_layer, "raw_bits": raw,
                      "total_bytes": total})
    return curve


def s4_curve(net, sizes, rec, bmax):
    """Per-budget amortized charge for S4 (Mode 2, K = 3)."""
    layers = layers_of(net)
    curve = []
    for b in range(bmax + 1):
        cand = candidate_layers(net, rec["ghat"], b)
        err, arg = cert_err(sizes, layers, cand)
        ent_bits, per_layer, raw = residual_entropy(net, rec["ghat"], b)
        charge = math.ceil((rec["c_cell"] / 3 + rec["c_seed"]
                            + ent_bits) / 8)
        curve.append({"b": b, "err": str(err), "err_f": float(err),
                      "argmax": arg, "ent_bits": round(ent_bits, 6),
                      "per_layer": per_layer, "raw_bits": raw,
                      "charge_bytes": charge})
    return curve


def floor_at(curve, key, gate):
    """min total/charge over budgets with ε_cert ≤ gate (exact)."""
    best = None
    best_b = None
    g = F(gate)
    for c in curve:
        if F(c["err"]) <= g:
            v = c[key]
            if best is None or v < best:
                best, best_b = v, c["b"]
    return best, best_b


# ---------------- smoke battery (§6) -----------------------------------------

def battery(frozen_row, frozen, trained, random):
    """All 13 items. Returns (ok, summary dict)."""
    ok = True
    summ = {}
    # 13. P1–P4 (imported)
    n0, f0 = WPHM.N_CHECKS[0], len(WPHM.FAILS)
    WPHM.loader_controls(frozen, trained, random)
    p14 = (len(WPHM.FAILS) - f0) == 0
    ok &= check("P1–P4 loader controls (imported)", p14,
                f"{len(WPHM.FAILS) - f0} fails")
    # 13b. C-const (§4)
    consts = {}
    for tag, rec in sorted(trained.items()):
        isc, val = is_constant_exact(rec["sizes"], layers_of(rec["net"]))
        consts[tag] = (isc, str(val) if isc else None)
    n_const = sum(1 for v in consts.values() if v[0])
    n_nc = 36 - n_const
    per_task = {}
    for tag, (isc, _) in consts.items():
        t = tag.split("-")[0]
        per_task[t] = per_task.get(t, 0) + (1 if isc else 0)
    mismatch = (n_const, dict(sorted(per_task.items()))) != \
        (15, {"bump": 5, "fold": 3, "pwl3": 4, "xor4": 3})
    ok &= check("C-const: classifier ran on all 36", n_const + n_nc == 36,
                f"n_const={n_const} n_nc={n_nc}")
    summ["c_const"] = {"n_const": n_const, "n_nc": n_nc,
                       "per_task": dict(sorted(per_task.items())),
                       "wp_h_expectation_mismatch": mismatch,
                       "note": "EXACT classification governs (§4); "
                               "mismatch vs the 15/21 prose expectation "
                               "recorded per dated note C-const-expected"}
    # 1. R-null (mandatory null): g ≡ 0 reproduces row zero exactly
    rn_bad = 0
    for section, corpus in (("trained", trained), ("random", random)):
        for tag, rec in corpus.items():
            curve = frozen_row[section][tag]["curve"]
            net = rec["net"]
            sizes = rec["sizes"]
            g0 = {"W1": [[F(0)] * 2 for _ in range(sizes[1])],
                  "b1": [F(0)] * sizes[1],
                  "W2": [[F(0)] * sizes[1] for _ in range(sizes[2])],
                  "b2": [F(0)] * sizes[2],
                  "W3": [[F(0)] * sizes[2]],
                  "b3": [F(0)]}
            for c in curve:
                b = c["b"]
                cand = candidate_layers(net, g0, b)
                err, _ = cert_err(sizes, layers_of(net), cand)
                ent_bits, _, _ = residual_entropy(net, g0, b)
                if math.ceil(ent_bits / 8) != c["ent_bytes"] \
                        or str(err) != c["err"]:
                    rn_bad += 1
    ok &= check("R-null reproduces row zero exactly (45 × curve)",
                rn_bad == 0, f"{rn_bad} mismatches")
    summ["r_null_mismatches"] = rn_bad
    # 2. R-full (§6.2; dated note C-R-full)
    rf_bad = 0
    for tag, rec in list(trained.items()) + list(random.items()):
        W1, b1, W2, b2, W3, b3 = tensors(rec["net"])
        for T in (W1, W2):
            U, V, r, pc = rank_factor(T)
            if r == 0:
                continue
            recon = [[sum(U[i][k] * V[k][j] for k in range(r))
                      for j in range(len(T[0]))] for i in range(len(T))]
            if recon != T:
                rf_bad += 1
        e0, _ = cert_err(rec["sizes"], layers_of(rec["net"]),
                         layers_of(rec["net"]))
        if e0 != 0:
            rf_bad += 1
    idt_bad = 0
    for tag, rec in trained.items():
        # literal identity factorization: ĝ = q₈(T·I) = T on trained
        net = rec["net"]
        sizes = rec["sizes"]
        W1, b1, W2, b2, W3, b3 = tensors(net)
        gI = {"W1": [[q8(x) for x in W1[i]] for i in range(sizes[1])],
              "b1": [q8(x) for x in b1],
              "W2": [[q8(x) for x in W2[i]] for i in range(sizes[2])],
              "b2": [q8(x) for x in b2],
              "W3": [[q8(x) for x in W3[i]] for i in range(1)],
              "b3": [q8(b3[0])]}
        for b in range(9):
            cand = candidate_layers(net, gI, b)
            err, _ = cert_err(sizes, layers_of(net), cand)
            if err != 0:
                idt_bad += 1
    ok &= check("R-full: U·V = T exact (45) + identity ĝ ε=0 "
                "(36×9)", rf_bad == 0 and idt_bad == 0,
                f"rf_bad={rf_bad} idt_bad={idt_bad}")
    summ["r_full_bad"] = rf_bad + idt_bad
    # 3. H1
    u, v, obj, z, uraw, vraw = als_rank1([[F(1, 2), F(1)], [F(1), F(2)]])
    ok &= check("H1 fixpoint u=(3/4,3/2) v=(2/3,4/3) obj=0",
                uraw == [F(3, 4), F(3, 2)] and vraw == [F(2, 3), F(4, 3)]
                and obj == 0 and not z, f"raw={uraw} {vraw} obj={obj}")
    ok &= check("H1 gauge conveyed ((1/2,1),(1,2))",
                u == [F(1, 2), F(1)] and v == [F(1), F(2)],
                f"conv={u} {v}")
    # 4. H2 (judged on objective + conveyed; dated note C-H2)
    u, c, obj, z, uraw, craw = als_rank1(
        [[F(1, 4), F(1, 2), F(1, 8)], [F(1, 2), F(1), F(1, 4)]])
    ok &= check("H2 objective 0 exact (init c0=(1,1,1))",
                obj == 0 and not z, f"obj={obj}")
    ok &= check("H2 conveyed ((1/2,1),(1/2,1,1/4)) [dated note C-H2]",
                u == [F(1, 2), F(1)] and c == [F(1, 2), F(1), F(1, 4)],
                f"conv={u} {c} raw={uraw} {craw}")
    # 5. H3 (min-norm path)
    A3 = [[F(1), F(0), F(1)], [F(2), F(0), F(1)]]
    x = minnorm_lsq(A3, [F(1), F(2)])
    ok &= check("H3 min-norm (a,b,c) = (1,0,0)",
                x == [F(1), F(0), F(0)], f"got {x}")
    # 6. H4 (shared cell)
    u, cs, obj, z, uraw, csraw = als_shared(
        [[[F(1), F(3)], [F(2), F(6)]], [[F(1, 2), F(1)], [F(1), F(2)]]])
    ok &= check("H4 fixpoint u=(2/3,4/3) c1=(3/2,9/2) c2=(3/4,3/2) obj=0",
                uraw == [F(2, 3), F(4, 3)]
                and csraw[0] == [F(3, 2), F(9, 2)]
                and csraw[1] == [F(3, 4), F(3, 2)] and obj == 0 and not z,
                f"raw={uraw} {csraw}")
    ok &= check("H4 gauge conveyed ((1/2,1),(2,6),(1,2))",
                u == [F(1, 2), F(1)] and cs[0] == [F(2), F(6)]
                and cs[1] == [F(1), F(2)], f"conv={u} {cs}")
    # R-corrupt net: first exact-nonconstant in frozen tag order
    order = [f"{t}-a{a}-s{s}"
             for t in ["pwl3", "xor4", "fold", "bump"]
             for a in range(3) for s in range(3)]
    rc_tag = next(t for t in order if not consts[t][0])
    summ["r_corrupt_net"] = rc_tag
    rec = trained[rc_tag]
    sizes = rec["sizes"]
    fits = fit_per_net(rec["net"], sizes, TRAINED_GRID)
    s3 = fits["S3"]
    # 7. R-corrupt: +1/32 on one declared quantized u1 entry
    W1, b1, W2, b2, W3, b3 = tensors(rec["net"])
    h1 = sizes[1]
    u1q = s3["conveyed"][:h1]
    u1c = [q8(x + F(1, 32)) if i == 0 else x
           for i, x in enumerate(u1q)]
    c1q = s3["conveyed"][h1: h1 + 3]
    u2q = s3["conveyed"][h1 + 3: h1 + 3 + sizes[2]]
    c2q = s3["conveyed"][h1 + 3 + sizes[2]:][: sizes[1] + 1]
    ghat_c = {
        "W1": [[q8(u1c[i] * c1q[j]) for j in range(2)]
               for i in range(h1)],
        "b1": [q8(u1c[i] * c1q[2]) for i in range(h1)],
        "W2": [[q8(u2q[i] * c2q[j]) for j in range(h1)]
               for i in range(sizes[2])],
        "b2": [q8(u2q[i] * c2q[h1]) for i in range(sizes[2])],
    }
    stream_diff = 0
    curve_diff = 0
    for b in range(9):
        _, pl_h, _ = residual_entropy(rec["net"], s3["ghat"], b)
        _, pl_c, _ = residual_entropy(rec["net"], ghat_c, b)
        if pl_h != pl_c:
            stream_diff += 1
        eh, _ = cert_err(sizes, layers_of(rec["net"]),
                         candidate_layers(rec["net"], s3["ghat"], b))
        ec, _ = cert_err(sizes, layers_of(rec["net"]),
                         candidate_layers(rec["net"], ghat_c, b))
        if eh != ec:
            curve_diff += 1
    ok &= check("R-corrupt: stream differs AND curve differs ≥1 budget",
                stream_diff >= 1 and curve_diff >= 1,
                f"stream_diff={stream_diff} curve_diff={curve_diff}")
    summ["r_corrupt"] = {"stream_diff": stream_diff,
                         "curve_diff": curve_diff}
    # 8. R-float
    try:
        q8(0.5)
        check("R-float: float in fit path raises", False)
    except TypeError:
        check("R-float: float in fit path raises", True)
    try:
        qb(F(1, 3), 8.0)
        check("R-float: float budget raises", False)
    except TypeError:
        check("R-float: float budget raises", True)
    # 9. R-E0'
    e0_bad = 0
    for tag, rec in trained.items():
        for fam, frec in fit_per_net(rec["net"], rec["sizes"],
                                     TRAINED_GRID).items():
            cand = candidate_layers(rec["net"], frec["ghat"], 8)
            err, _ = cert_err(rec["sizes"], layers_of(rec["net"]), cand)
            if err != 0:
                e0_bad += 1
        s4recs = None  # S4 b=8 identity checked in the run body; here the
        # per-net families + the two named self-error nets suffice
    for tag in (rc_tag, "xor4-a2-s0"):
        e, _ = cert_err(trained[tag]["sizes"],
                        layers_of(trained[tag]["net"]),
                        layers_of(trained[tag]["net"]))
        if e != 0:
            e0_bad += 1
    # imported hand cases HC1–HC3
    A1, B1, A2, B2, B3 = WPHM.hc_nets()
    iA1 = WPHM.build_ipnet(A1.sizes, A1.layers)
    iB1 = WPHM.build_ipnet(B1.sizes, B1.layers)
    iA2 = WPHM.build_ipnet(A2.sizes, A2.layers)
    iB2 = WPHM.build_ipnet(B2.sizes, B2.layers)
    iB3 = WPHM.build_ipnet(B3.sizes, B3.layers)
    e1, _ = WPHM.certified_error(iA1, iB1)
    e2, _ = WPHM.certified_error(iA2, iB2)
    e3, _ = WPHM.certified_error(iA2, iB3)
    if not (e1 == F(1) and e2 == F(1, 4) and e3 == F(0)):
        e0_bad += 1
    ok &= check("R-E0': b=8 identity (36×4 fams) + self-ε=0 + HC1–3",
                e0_bad == 0, f"e0_bad={e0_bad}")
    summ["r_e0_bad"] = e0_bad
    # 10. R-rt: decode(params + residual) == w at b=8
    rt_bad = 0
    for tag in (rc_tag, "xor4-a2-s0"):
        rec = trained[tag]
        fits = fit_per_net(rec["net"], rec["sizes"], TRAINED_GRID)
        W1, b1, W2, b2, W3, b3 = tensors(rec["net"])
        for fam, frec in fits.items():
            for name, T, G in (
                    ("W1", W1, frec["ghat"].get("W1")),
                    ("W2", W2, frec["ghat"].get("W2")),
                    ("b1", b1, frec["ghat"].get("b1")),
                    ("b2", b2, frec["ghat"].get("b2"))):
                if G is None:
                    continue
                pairs = ([(T[i][j], G[i][j])
                          for i in range(len(T)) for j in range(len(T[0]))]
                         if name in ("W1", "W2")
                         else [(T[i], G[i]) for i in range(len(T))])
                for (w, g) in pairs:
                    sym = int((qb(w - g, 8)) * 256)
                    dec = F(sym, 256) + g
                    if dec != w:
                        rt_bad += 1
    ok &= check("R-rt: params+residual decode to w at b=8", rt_bad == 0,
                f"rt_bad={rt_bad}")
    summ["r_rt_bad"] = rt_bad
    # 11. M-eq (imported P6 on the R-corrupt net)
    mism = WPHM.p6_machinery_equality({rc_tag: trained[rc_tag]}, [rc_tag])
    ok &= check("M-eq: eval_int == reps.net_eval (R-corrupt net, 64×64)",
                mism == 0, f"mism={mism}")
    return ok, summ


# ---------------- the registered run (§5, §7, §8) ----------------------------

def registered(frozen_row, trained, random, consts):
    out = {"meta": {}}
    n_nc = sum(1 for v in consts.values() if not v[0])
    threshold = -(-n_nc // 2)
    nc_tags = [t for t in sorted(consts) if not consts[t][0]]
    out["population"] = {
        "n_const": 36 - n_nc, "n_nc": n_nc, "bar_threshold": threshold,
        "nonconstant": nc_tags,
    }
    # per-net families
    pernet = {}
    for tag in sorted(trained):
        rec = trained[tag]
        sizes = rec["sizes"]
        fits = fit_per_net(rec["net"], sizes, TRAINED_GRID)
        entry = {"sizes": sizes, "is_constant": consts[tag][0]}
        for fam, frec in fits.items():
            entry[fam] = {
                "cg_bits": frec["cg"], "w": frec["w"],
                "radius": str(radius(rec["net"], frec["ghat"])),
                "obj": frec["obj"], "zero_stop": frec["zero"],
                "curve": family_curve(rec["net"], sizes, frec, 8),
            }
            if fam == "S2":
                entry[fam]["ranks"] = list(frec["r"])
                entry[fam]["pivots"] = [list(p) for p in frec["pivots"]]
            if fam == "S1":
                entry[fam]["obj_w1"] = frec["obj_w1"]
                entry[fam]["obj_w2"] = frec["obj_w2"]
        pernet[tag] = entry
    # S4 per cell
    cells = {}
    s4recs = {}
    for task in ["pwl3", "xor4", "fold", "bump"]:
        for ai, arch in enumerate(CEN.ARCHS):
            cell_tag = f"{task}-a{ai}"
            members = [f"{task}-a{ai}-s{s}" for s in range(3)]
            nets = [trained[m]["net"] for m in members]
            sizes = list(arch)
            recs = fit_cell(nets, sizes, TRAINED_GRID)
            cell_tot = 0
            for k, m in enumerate(members):
                s4recs[m] = recs[k]
                entry = pernet[m].setdefault("S4", {})
                entry.update({
                    "c_cell": recs[k]["c_cell"],
                    "c_seed": recs[k]["c_seed"], "w": recs[k]["w"],
                    "radius": str(radius(trained[m]["net"],
                                        recs[k]["ghat"])),
                    "obj": recs[k]["obj"], "zero_stop": recs[k]["zero"],
                    "curve": s4_curve(trained[m]["net"], sizes, recs[k], 8),
                })
                # b=8 identity for S4 too (R-E0' completeness)
                cand = candidate_layers(trained[m]["net"],
                                        recs[k]["ghat"], 8)
                err, _ = cert_err(sizes, layers_of(trained[m]["net"]),
                                  cand)
                assert err == 0, f"S4 identity failed on {m}"
            cells[cell_tag] = {
                "c_cell_bits": recs[0]["c_cell"],
                "c_seed_bits": recs[0]["c_seed"],
                "seed_radii": [pernet[m]["S4"]["radius"] for m in members],
            }
    out["trained"] = pernet
    out["s4_cells"] = cells
    # random controls (context only; b ∈ 0..10)
    rnd = {}
    for tag in sorted(random):
        rec = random[tag]
        sizes = rec["sizes"]
        grids = native_grids(sizes)
        fits = fit_per_net(rec["net"], sizes, grids)
        entry = {"sizes": sizes}
        for fam, frec in fits.items():
            entry[fam] = {
                "cg_bits": frec["cg"], "w": frec["w"],
                "radius": str(radius(rec["net"], frec["ghat"])),
                "curve": family_curve(rec["net"], sizes, frec, 10),
            }
        nets3 = [rec["net"]]
        entry["S4"] = {
            "note": "proper per-arch cell fitted below (rnd-a{ai}); "
                    "context only",
        }
        rnd[tag] = entry
    # proper S4 cells for random controls: per-arch, 3 seeds (context only)
    for ai, arch in enumerate(CEN.ARCHS):
        members = [f"rnd-a{ai}-s{s}" for s in range(3)]
        nets = [random[m]["net"] for m in members]
        sizes = list(arch)
        recs = fit_cell(nets, sizes, native_grids(sizes))
        for k, m in enumerate(members):
            rnd[m]["S4"] = {
                "c_cell": recs[k]["c_cell"],
                "c_seed": recs[k]["c_seed"], "w": recs[k]["w"],
                "radius": str(radius(random[m]["net"], recs[k]["ghat"])),
                "curve": s4_curve(random[m]["net"], sizes, recs[k], 10),
            }
    out["random"] = rnd
    # bars (exact-nonconstant trained set; gates 1/16 and 1/256)
    rz = frozen_row
    bars = {}
    for gate_num, gate_den in ((1, 16), (1, 256)):
        gate = F(gate_num, gate_den)
        key = f"bars_{gate_num}_{gate_den}"
        fam_stats = {}
        for fam in ("S3", "S1", "X", "S2"):
            hits, wins, ratios = 0, 0, []
            for tag in nc_tags:
                pb, _ = floor_at(pernet[tag][fam]["curve"],
                                 "total_bytes", gate)
                rzb = rz["trained"][tag][f"bytes_star_{gate_num}_"
                                         f"{gate_den}"]
                if pb is None:
                    ratios.append(None)
                    continue
                ratios.append(pb / rzb)
                if pb * 4 <= 3 * rzb:
                    hits += 1
                if pb < rzb:
                    wins += 1
            med = sorted(r for r in ratios if r is not None)
            medv = statistics.median(med) if med else None
            struct = sum(
                1 for tag in nc_tags
                if math.ceil(pernet[tag][fam]["cg_bits"] / 8)
                >= rz["trained"][tag][f"bytes_star_{gate_num}_{gate_den}"])
            fam_stats[fam] = {
                "bar1_hits_25pct": hits, "bar2_strict_wins": wins,
                "median_ratio": medv, "ratios": ratios,
                "structural_kills": struct,
            }
        # BAR-S (S4 amortized)
        hits, wins, ratios = 0, 0, []
        for tag in nc_tags:
            pb, _ = floor_at(pernet[tag]["S4"]["curve"],
                             "charge_bytes", gate)
            rzb = rz["trained"][tag][f"bytes_star_{gate_num}_{gate_den}"]
            if pb is None:
                ratios.append(None)
                continue
            ratios.append(pb / rzb)
            if pb * 4 <= 3 * rzb:
                hits += 1
            if pb < rzb:
                wins += 1
        med = sorted(r for r in ratios if r is not None)
        medv = statistics.median(med) if med else None
        fam_stats["S4"] = {
            "bar_S_hits_25pct": hits, "bar2_strict_wins": wins,
            "median_ratio": medv, "ratios": ratios,
        }
        fam_stats["threshold"] = threshold
        bars[key] = fam_stats
    out["bars"] = bars
    # context: ALS-vs-Eckart-Young gaps (float64 SVD — context ONLY)
    import numpy as np
    ey = {}
    for tag in nc_tags:
        rec = trained[tag]
        W1, b1, W2, b2, W3, b3 = tensors(rec["net"])
        gaps = {}
        for name, T, alsp in (("W1", W1, pernet[tag]["S1"]["obj_w1"]),
                              ("W2", W2, pernet[tag]["S1"]["obj_w2"])):
            M = np.array([[float(x) for x in row] for row in T])
            s = np.linalg.svd(M, compute_uv=False)
            best = float(sum(s[1:] ** 2)) if len(s) > 1 else 0.0
            gaps[name] = {"als_rank1_resid": alsp,
                          "ey_rank1_resid": best,
                          "gap": alsp - best}
        ey[tag] = gaps
    out["context_ey"] = ey
    # context: residual distinct-symbol counts at b=8 vs row zero
    sym = {}
    for tag in nc_tags:
        row = {}
        rzc = frozen_row["trained"][tag]["curve"]
        rz8 = next(c for c in rzc if c["b"] == 8)
        row["row_zero_distinct"] = [pl["distinct"]
                                    for pl in rz8["per_layer"]]
        for fam in ("S3", "S1", "X", "S2", "S4"):
            c8 = next(c for c in pernet[tag][fam]["curve"] if c["b"] == 8)
            row[fam] = [pl["distinct"] for pl in c8["per_layer"]]
        sym[tag] = row
    out["context_distinct"] = sym
    return out


def main():
    t0 = time.time()
    print(f"WP-P3 executor — start {datetime.now().isoformat()}")
    frozen, trained, random = WPHM.rebuild_corpus()
    frozen_row = json.load(open(os.path.join(
        ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
    # battery, twice (R-det part 1)
    ok1, summ1 = battery(frozen_row, frozen, trained, random)
    ser1 = json.dumps({"ok": ok1, "summ": summ1,
                       "checks": CHECKS[:]}, sort_keys=True)
    CHECKS.clear()
    ok2, summ2 = battery(frozen_row, frozen, trained, random)
    ser2 = json.dumps({"ok": ok2, "summ": summ2,
                       "checks": CHECKS[:]}, sort_keys=True)
    det_batt = (ser1 == ser2 and ok1 and ok2)
    check("R-det: battery twice, byte-identical", det_batt)
    nfail = sum(1 for (_, c, _) in CHECKS if not c)
    print(f"SMOKE: {len(CHECKS)} checks this pass, {nfail} fails")
    if not det_batt or nfail:
        print("BATTERY FAILED — no registered run.")
        sys.exit(1)
    # classification (already inside battery; recompute for the run)
    consts = {}
    for tag, rec in sorted(trained.items()):
        isc, val = is_constant_exact(rec["sizes"], layers_of(rec["net"]))
        consts[tag] = (isc, str(val) if isc else None)
    # registered computation, twice (R-det part 2)
    run_start_iso = datetime.now().isoformat()
    run1 = registered(frozen_row, trained, random, consts)
    s1 = json.dumps(run1, sort_keys=True)
    run2 = registered(frozen_row, trained, random, consts)
    s2 = json.dumps(run2, sort_keys=True)
    check("R-det: registered computation twice, byte-identical", s1 == s2)
    if s1 != s2:
        print("DETERMINISM FAIL — no artifacts written.")
        sys.exit(1)
    out = run1
    out["meta"]["start"] = run_start_iso
    out["meta"]["end"] = datetime.now().isoformat()
    out["smoke"] = {"checks_per_battery": len(CHECKS) - 2,
                    "batteries_run": 2, "fails": 0,
                    "summary": summ1}
    out["meta"]["wall_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(HERE, "results-wpp3.json"), "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(f"WROTE results-wpp3.json — end {datetime.now().isoformat()} "
          f"wall {time.time() - t0:.1f}s")
    # headline numbers for the record
    b = out["bars"]["bars_1_16"]
    for fam in ("S3", "S1", "X", "S2"):
        print(f"{fam}: bar1 hits {b[fam]['bar1_hits_25pct']}/"
              f"{b['threshold']}  wins {b[fam]['bar2_strict_wins']}  "
              f"median {b[fam]['median_ratio']}  "
              f"structural {b[fam]['structural_kills']}")
    print(f"S4: bar-S hits {b['S4']['bar_S_hits_25pct']}/"
          f"{b['threshold']}  wins {b['S4']['bar2_strict_wins']}  "
          f"median {b['S4']['median_ratio']}")


if __name__ == "__main__":
    main()
