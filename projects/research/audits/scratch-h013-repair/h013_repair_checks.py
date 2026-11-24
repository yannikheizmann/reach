# H013 DESIGN-REPAIR LANE — machine checks for the re-typed battery and the
# determinant-obstruction lemmas. 2026-11-21.
#
# EXPLORATORY SCRATCH (GOAL.md §18): nothing here is a claim. All arithmetic
# exact Fractions. Seconds-scale only.
#
# Reuses (unmodified, via importlib, the pattern of
# audits/scratch-w2-smoke/w2_smoke.py):
#   exp-028 run_fc1.py::random_net  (LCG cohort loader, first-hand net params)
# The PWL/far-slope engines below are NEW scratch code with self-tests.
#
# Checks performed:
#   S  self-tests of the exact far-cone enumerator (arc partition of the
#      direction circle) on hand-computed cases.
#   L1 Lemma D counterexample: G(x) = (x1, |x2|) as a width-4 one-hidden-layer
#      ReLU net; exact idempotence G o G = G; far slope diag(1,-1) with
#      det = -1 realized via a GENUINE cone-crossing pair (c1 != c2).
#      => the naive "det >= 0 necessary" condition is refuted for general G.
#   L2 Lemma B corroboration: G(x) = (x1, x2 + |x1|) (all piece dets = 1);
#      every far slope of G o G has det >= 0 (here = 1), including a
#      cone-crossing pair.
#   L3 Lemma E (2-cycle trace pairing): G(x) = A x + v*relu(x1) with
#      A = [[0,1],[-1,0]], v = (-2,0); pieces have dets 1, 1; far slopes of
#      G o G include AB and BA on two far cones exchanged by G's far action;
#      tr(AB) = tr(BA) exhibited exactly.
#   L4 Lemma F corroboration: 400 random width-2 one-hidden-layer nets
#      G = W2 relu(W1 x + b1) + c (general 2x2 W1): every realized far slope J
#      of G o G satisfies det J in {0, det(W1*W2)^2}.  Validated per arc by
#      exact far-point preactivation-sign confirmation.
#   L5 Lemma F scope edge (width >= 3 evasion): random width-3 one-hidden-layer
#      nets; search for a witness whose square has a negative-determinant far
#      slope.  => det >= 0 is genuinely width-2-scoped.
#   C  COHORT battery, re-typed: for rand02/rand11/rand25 (loaded first-hand):
#        (C1) object H (the hidden map W2 relu(x+b1)+b2): exact far-slope
#             census; det(W2) < 0 with the all-active far cone realized =>
#             Lemma-F kill of "H = GoG with width-2 G" (the smoke's W2 test,
#             now correctly typed and scoped).
#        (C2) objects F_h (lift completions F=(f,h), h in {x1, x2, x1+x2}):
#             exact far-slope census + dets per (net, lift); Tier-1 in-family
#             verdict (kill iff some realized far slope has det < 0).
#        (C3) fully-active-region feasibility witness (strict interior point
#             of {u > 0, W2 u + b2 > 0}) per net: decides whether nonzero-det
#             slopes are realizable at all for the lifts.
#
# Output: printed log + h013_repair_checks_output.json next to this file.

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction
from math import gcd

T0 = time.time()
F = Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"
E028 = os.path.join(ROOT, "experiments/exp-028-hinge-expansions/run_fc1.py")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fc1 = _load("fc1_repair", E028)

# ------------------------------------------------------------- tiny linalg --


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]


def mv(A, x):
    return tuple(sum(A[i][k] * x[k] for k in range(len(x))) for i in range(len(A)))


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def tr2(A):
    return A[0][0] + A[1][1]


def diag2(d):
    return [[F(d[0]), F(0)], [F(0), F(d[1])]]


def matstr(A):
    return [[str(v) for v in row] for row in A]


# --------------------------------------------- exact far-cone enumeration --
#
# A far direction v (primitive, oriented) determines an activity pattern by the
# signs of finitely many "leading coefficient" functionals  n.v  (n a rational
# normal).  The boundary directions {n.v = 0} partition the direction circle
# into open arcs of constant pattern; we enumerate one test direction per arc
# EXACTLY (no sampling): boundaries are rational lines through the origin, so
# antipodal pairs appear and every gap is <= pi; a strictly-interior direction
# per arc is d1+d2 (gap < pi) or perp(d) (gap = pi).


def _ang_cmp(d1, d2):
    # sort by angle in [0, 2pi): half-plane by y-sign, then cross product
    def half(d):
        return 0 if d[1] > 0 or (d[1] == 0 and d[0] > 0) else 1
    h1, h2 = half(d1), half(d2)
    if h1 != h2:
        return -1 if h1 < h2 else 1
    cr = d1[0] * d2[1] - d1[1] * d2[0]
    return -1 if cr > 0 else (1 if cr < 0 else 0)


from functools import cmp_to_key


def _primitive(d):
    x, y = d
    x, y = F(x), F(y)
    if x == 0 and y == 0:
        return None
    # scale to coprime integers, canonical orientation via cross with (1,0)..
    nx, ny = x.numerator * y.denominator, y.numerator * x.denominator
    g = gcd(gcd(abs(nx), abs(ny)), abs(nx * ny)) or 1
    g = gcd(abs(nx), abs(ny))
    if g == 0:
        g = 1
    nx, ny = nx // g, ny // g
    # orientation PRESERVED (primitive integers only); callers that need
    # both orientations add -d themselves.
    return (nx, ny)


def arc_test_directions(normals):
    """Exact per-arc test directions for the sign pattern of {n.v}."""
    bset = set()
    for n in normals:
        if n[0] == 0 and n[1] == 0:
            continue
        d = _primitive((n[1], -n[0]))       # n.v = 0  <=>  v parallel perp(n)
        bset.add(d)
        bset.add((-d[0], -d[1]))
    if not bset:
        return [(1, 0)]
    bs = sorted(bset, key=cmp_to_key(_ang_cmp))
    mids = []
    m = len(bs)
    for i in range(m):
        d1, d2 = bs[i], bs[(i + 1) % m]
        if d1[0] * d2[0] + d1[1] * d2[1] < 0 and \
           d1[0] * d2[1] - d1[1] * d2[0] == 0:
            # antipodal (gap exactly pi): both gaps are pi; take perp once
            cand = _primitive((d1[1], -d1[0]))
            if cand not in mids:
                mids.append(cand)
            cand2 = (-cand[0], -cand[1])
            if cand2 not in mids:
                mids.append(cand2)
        else:
            s = _primitive((d1[0] + d2[0], d1[1] + d2[1]))
            assert s is not None, "antipodal sum vanished unexpectedly"
            mids.append(s)
    return mids


# ---------------------------------------------------- net families, exact --


def relu(z):
    return z if z > 0 else F(0)


def eval_width2_depth2(net, x):
    """Census-form two-hidden-layer 2-output net: F(x) = W3 relu(W2 relu(x+b1)+b2)+b3
    (W1 = I).  net = (b1, W2, b2, W3, b3)."""
    b1, W2, b2, W3, b3 = net
    h1 = [relu(F(x[0]) + b1[0]), relu(F(x[1]) + b1[1])]
    t2 = [sum(W2[i][j] * h1[j] for j in range(2)) + b2[i] for i in range(2)]
    h2 = [relu(t2[0]), relu(t2[1])]
    return tuple(sum(W3[i][j] * h2[j] for j in range(2)) + b3[i] for i in range(2))


def resolve_activity(row, v, const):
    """Far activity bit of a unit whose far preactivation on the cone is
    (row.v) * t + const.  Three cases:
      - row not identically zero: bit = sign(row.v); row.v == 0 means v is
        ON an arc boundary (must not happen for arc-mid directions) -> None.
      - row identically zero: the preact is CONSTANT = const far; bit = 1 if
        const > 0 else 0 (const == 0 -> relu(0) = 0 -> inactive).  This is
        the M011 'silence channel / concentration-cancellation' regime:
        the activity is forced, not free."""
    if all(z == 0 for z in row):
        return 1 if const > 0 else 0
    L = sum(row[i] * v[i] for i in range(len(v)))
    if L == 0:
        return None
    return 1 if L > 0 else 0


def far_slopes_width2_depth2(net):
    """Exact far-slope census of a census-form 2-output net via arc partition.
    Returns list of dicts with pattern (d1, d2), slope J, det."""
    b1, W2, b2, W3, b3 = net
    W1 = [[F(1), F(0)], [F(0), F(1)]]

    def pattern(v):
        d1 = []
        for i in range(2):
            bit = resolve_activity(W1[i], v, b1[i])
            if bit is None:
                return None
            d1.append(bit)
        d1 = tuple(d1)
        D1 = diag2(d1)
        M = mm(W2, D1)                       # rows of W2 D1
        d2 = []
        for j in range(2):
            bit = resolve_activity(M[j], v, b2[j])
            if bit is None:
                return None
            d2.append(bit)
        d2 = tuple(d2)
        J = mm(W3, mm(diag2(d2), mm(W2, mm(diag2(d1), W1))))
        return (d1, d2, J, v)

    normals = []
    for i in range(2):
        normals.append((W1[i][0], W1[i][1]))
    for d1 in ((0, 0), (1, 0), (0, 1), (1, 1)):
        M = mm(W2, mm(diag2(d1), W1))
        for i in range(2):
            normals.append((M[i][0], M[i][1]))
    out = {}
    for v in arc_test_directions(normals):
        p = pattern(v)
        if p is None:
            # test direction landed on a boundary; should not happen
            continue
        d1, d2, J, vv = p
        out[(d1, d2)] = (J, vv)
    res = []
    for (d1, d2), (J, vv) in sorted(out.items()):
        res.append({"d1": d1, "d2": d2, "J": J, "det": det2(J), "v": vv})
    return res


def validate_far_slopes_width2_depth2(net, slopes, T=F(10) ** 7):
    """Per far slope: confirm the activity pattern at an exact far point by
    direct preactivation-sign evaluation, and confirm J by an exact
    two-point difference.  Candidate directions: the enumerator's arc-mid
    direction first, then a brute-force rational grid."""
    b1, W2, b2, W3, b3 = net
    ok = 0
    for s in slopes:
        d1, d2, J = s["d1"], s["d2"], s["J"]
        cands = []
        if s.get("v"):
            cands.append(tuple(F(z) for z in s["v"]))
        for a in range(-30, 31):
            for b in range(-30, 31):
                if a == 0 and b == 0:
                    continue
                g = gcd(abs(a), abs(b)) or 1
                cands.append((F(a, g), F(b, g)))
        found = None
        for v in cands:
            x = (T * v[0] + F(3, 7), T * v[1] + F(5, 7))
            t1 = (x[0] + b1[0], x[1] + b1[1])
            pd1 = tuple(1 if z > 0 else 0 for z in t1)
            if pd1 != d1:
                continue
            h1 = [relu(t1[0]), relu(t1[1])]
            t2i = [sum(W2[i][j] * h1[j] for j in range(2)) + b2[i]
                   for i in range(2)]
            pd2 = tuple(1 if z > 0 else 0 for z in t2i)
            if pd2 != d2:
                continue
            found = x
            break
        assert found is not None, "no far point found for pattern %s" % ((d1, d2),)
        x = found
        # exact two-point difference check of J (delta = 1 at |x| ~ 1e7)
        y0 = eval_width2_depth2(net, x)
        y1 = eval_width2_depth2(net, (x[0] + 1, x[1]))
        y2 = eval_width2_depth2(net, (x[0], x[1] + 1))
        ok += (y1[0] - y0[0] == J[0][0] and y1[1] - y0[1] == J[1][0]
               and y2[0] - y0[0] == J[0][1] and y2[1] - y0[1] == J[1][1])
    return ok, len(slopes)


def eval_widthk_depth1(G, x):
    """G(x) = W2 relu(W1 x + b1) + c, W1 kx2, W2 2xk."""
    W1, b1, W2, c = G
    k = len(W1)
    h = [relu(sum(W1[i][j] * x[j] for j in range(2)) + b1[i]) for i in range(k)]
    return tuple(sum(W2[i][j] * h[j] for j in range(k)) + c[i] for i in range(2))


def compose_widthk_depth1(G):
    """G o G as an explicit evaluator."""
    W1, b1, W2, c = G
    return lambda x: eval_widthk_depth1(G, eval_widthk_depth1(G, x))


def far_slopes_square_of_widthk(G):
    """Exact far-slope census of G o G for one-hidden-layer G of width k
    (2x2 output).  Leading functionals: rows of W1 (inner activity) and rows
    of W1 W2 D1 W1 (outer activity), over D1 0/1 diagonal kxk patterns that
    are realizable; we conservatively use ALL 2^k patterns for normals (only
    adds spurious boundary lines, never misses one)."""
    W1, b1, W2, c = G
    k = len(W1)

    def pattern(v):
        d1 = []
        for i in range(k):
            bit = resolve_activity(W1[i], v, b1[i])
            if bit is None:
                return None
            d1.append(bit)
        d1 = tuple(d1)
        D1 = [[F(d1[i]) if i == j else F(0) for j in range(k)]
              for i in range(k)]
        # outer preact on the cone: (W1 W2 D1 W1)_j . x + const_j
        M2 = mm(W1, mm(W2, D1))              # k x 2 : rows (W1 W2 D1)_j
        lead = mm(M2, W1)                     # k x 2 : rows (W1 W2 D1 W1)_j
        d2 = []
        for j in range(k):
            constj = sum(M2[j][t] * b1[t] for t in range(k)) \
                + sum(W1[j][t] * c[t] for t in range(2)) + b1[j]
            bit = resolve_activity(lead[j], v, constj)
            if bit is None:
                return None
            d2.append(bit)
        d2 = tuple(d2)
        D2 = [[F(d2[i]) if i == j else F(0) for j in range(k)] for i in range(k)]
        J = mm(W2, mm(D2, mm(W1, mm(W2, mm(D1, W1)))))
        return (d1, d2, J, v)

    normals = [tuple(W1[i]) for i in range(k)]
    for bits in range(2 ** k):
        D1 = [[F(1 if (bits >> i) & 1 else 0) if i == j else F(0)
               for j in range(k)] for i in range(k)]
        M = mm(W1, mm(W2, mm(D1, W1)))
        for i in range(k):
            normals.append(tuple(M[i]))
    out = {}
    for v in arc_test_directions(normals):
        p = pattern(v)
        if p is None:
            continue
        d1, d2, J, vv = p
        out[(d1, d2)] = (J, vv)
    res = []
    for (d1, d2), (J, vv) in sorted(out.items()):
        res.append({"d1": d1, "d2": d2, "J": J, "det": det2(J), "v": vv})
    return res


def validate_far_slopes_square_widthk(G, slopes, T=F(10) ** 7):
    """Confirm each pattern at an exact far point by direct evaluation."""
    W1, b1, W2, c = G
    k = len(W1)
    Gsq = compose_widthk_depth1(G)
    ok = 0
    for s in slopes:
        d1, d2, J = s["d1"], s["d2"], s["J"]
        cands = []
        if s.get("v"):
            cands.append(tuple(F(z) for z in s["v"]))
        for a in range(-30, 31):
            for b in range(-30, 31):
                if a == 0 and b == 0:
                    continue
                g = gcd(abs(a), abs(b)) or 1
                cands.append((F(a, g), F(b, g)))
        found = None
        for v in cands:
            x = (T * v[0] + F(3, 7), T * v[1] + F(5, 7))
            t1 = [sum(W1[i][j] * x[j] for j in range(2)) + b1[i]
                  for i in range(k)]
            pd1 = tuple(1 if z > 0 else 0 for z in t1)
            if pd1 != d1:
                continue
            y = eval_widthk_depth1(G, x)
            t2 = [sum(W1[i][j] * y[j] for j in range(2)) + b1[i]
                  for i in range(k)]
            pd2 = tuple(1 if z > 0 else 0 for z in t2)
            if pd2 != d2:
                continue
            found = x
            break
        assert found is not None, "no far point for pattern %s" % ((d1, d2),)
        x = found
        y0 = Gsq(x)
        y1 = Gsq((x[0] + 1, x[1]))
        y2 = Gsq((x[0], x[1] + 1))
        ok += (y1[0] - y0[0] == J[0][0] and y1[1] - y0[1] == J[1][0]
               and y2[0] - y0[0] == J[0][1] and y2[1] - y0[1] == J[1][1])
    return ok, len(slopes)


# ------------------------------------------- 2-piece PWL example machinery --


def two_piece_far_slopes(Ap, Am, lindex):
    """G split by sign of coordinate lindex (x_l = 0), slopes Ap (x_l>0),
    Am (x_l<0).  Far slopes of G o G with crossing bookkeeping."""
    ls = [0, 0]
    ls[lindex] = 1

    def piece(v):
        return "+" if v[lindex] > 0 else "-"

    def slope_of(c):
        return Ap if c == "+" else Am

    def pattern(v):
        c1 = piece(v)
        vimg = mv(slope_of(c1), v)
        if vimg[lindex] == 0:
            return None
        c2 = piece(vimg)
        J = mm(slope_of(c2), slope_of(c1))
        return (c1, c2, J)

    normals = [tuple(1 if i == lindex else 0 for i in range(2))]
    for A in (Ap, Am):
        # boundary of sign((A v)[lindex]) : normal = row lindex of A
        normals.append((A[lindex][0], A[lindex][1]))
    out = {}
    for v in arc_test_directions(normals):
        p = pattern(v)
        if p is None:
            continue
        out[(p[0], p[1])] = p[2]
    res = []
    for (c1, c2), J in sorted(out.items()):
        res.append({"c1": c1, "c2": c2, "J": J, "det": det2(J)})
    return res


def two_piece_eval(Ap, Am, lindex, x):
    A = Ap if x[lindex] > 0 else Am
    return mv(A, x)


# ------------------------------------------------------------------ checks --

LOG = []


def log(msg):
    print(msg, flush=True)
    LOG.append(msg)


report = {}

# ---- S: self-tests of the enumerator ---------------------------------------
log("== S: far-cone enumerator self-tests ==")
# net: W2 = diag(2,3), W3 = I, b's = 0  =>  F = relu(relu(x)) = relu(x) with
# F's far slopes {I, diag(1,0), diag(0,1)} (patterns d1=d2).
net0 = ([F(0), F(0)], [[F(2), F(0)], [F(0), F(3)]], [F(0), F(0)],
        [[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)])
sl = far_slopes_width2_depth2(net0)
okv, n = validate_far_slopes_width2_depth2(net0, sl)
got = sorted(tuple(s["d1"] + s["d2"]) for s in sl)
want = sorted([(1, 1, 1, 1), (1, 0, 1, 0), (0, 1, 0, 1), (0, 0, 0, 0)])
log("  selftest relu-compose: patterns %s == expected %s : %s ; "
    "J-validation %d/%d" % (got, want, got == want, okv, n))
assert got == want and okv == n
# hand-computed case exercising the forced-activity (M011 silence-channel)
# resolution: rows of W2 D1 that vanish identically resolve via sign(b2).
net1 = ([F(1), F(-1)], [[F(2), F(0)], [F(0), F(3)]], [F(-2), F(1)],
        [[F(1), F(1)], [F(0), F(1)]], [F(5), F(6)])
sl1 = far_slopes_width2_depth2(net1)
okv, n = validate_far_slopes_width2_depth2(net1, sl1)
gotp = sorted((s["d1"], s["d2"], tuple(tuple(r) for r in s["J"]))
              for s in sl1)
wantp = sorted([
    # d1, d2, J = W3 D2 W2 D1   (W1 = I)
    ((1, 1), (1, 1), ((F(2), F(3)), (F(0), F(3)))),
    ((1, 0), (1, 1), ((F(2), F(0)), (F(0), F(0)))),
    ((0, 1), (0, 1), ((F(0), F(3)), (F(0), F(3)))),
    # d1=(0,0): rows of W2 D1 vanish identically; consts (b2[0],b2[1])
    # = (-2,1) force d2 = (0,1); J = 0.
    ((0, 0), (0, 1), ((F(0), F(0)), (F(0), F(0)))),
])
log("  selftest forced-activity: patterns+d2 match hand computation: %s ; "
    "validation %d/%d" % (gotp == wantp, okv, n))
assert gotp == wantp and okv == n
report["selftests"] = "PASS"

# ---- L1: Lemma D counterexample --------------------------------------------
log("== L1: Lemma D counterexample G(x) = (x1, |x2|) ==")
Ap = [[F(1), F(0)], [F(0), F(1)]]
Am = [[F(1), F(0)], [F(0), F(-1)]]
# as width-4 one-hidden-layer ReLU net: (relu(x1)-relu(-x1), relu(x2)-relu(-x2))
G_w4 = ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)], [F(0), F(-1)]],
        [F(0)] * 4,
        [[F(1), F(-1), F(0), F(0)], [F(0), F(0), F(1), F(1)]],
        [F(0), F(0)])
pts = [(F(a, 7), F(b, 5)) for a in range(-3, 4) for b in range(-3, 4)]
agree = all(eval_widthk_depth1(G_w4, p) == two_piece_eval(Ap, Am, 1, p)
            for p in pts)
idem = all(two_piece_eval(Ap, Am, 1, two_piece_eval(Ap, Am, 1, p)) ==
           two_piece_eval(Ap, Am, 1, p) for p in pts)
# idempotence also of the width-4 net:
idem4 = all(eval_widthk_depth1(G_w4, eval_widthk_depth1(G_w4, p)) ==
            eval_widthk_depth1(G_w4, p) for p in pts)
sl = two_piece_far_slopes(Ap, Am, 1)
log("  piece-net == (x1,|x2|) on 49 pts: %s ; idempotent (2-piece): %s ; "
    "idempotent (width-4 net): %s" % (agree, idem, idem4))
neg = [s for s in sl if s["det"] < 0]
log("  far slopes of G o G: %s" %
    [(s["c1"], s["c2"], matstr(s["J"]), str(s["det"])) for s in sl])
cross = [s for s in neg if s["c1"] != s["c2"]]
log("  negative-det far slopes: %d ; with GENUINE cone-crossing (c1 != c2): %d"
    % (len(neg), len(cross)))
assert agree and idem and idem4 and len(cross) >= 1
report["L1_lemmaD_counterexample"] = {
    "G": "(x1, |x2|), width-4 one-hidden-layer ReLU net",
    "idempotent": True,
    "negative_det_far_slope": "diag(1,-1), det=-1, via c1='-' c2='+' (crossing)",
    "verdict": "naive det>=0 condition REFUTED for general G",
}

# ---- L2: Lemma B corroboration ----------------------------------------------
log("== L2: Lemma B corroboration G(x) = (x1, x2 + |x1|) ==")
Ap2 = [[F(1), F(0)], [F(1), F(1)]]
Am2 = [[F(1), F(0)], [F(-1), F(1)]]
assert det2(Ap2) == 1 and det2(Am2) == 1
sl2 = two_piece_far_slopes(Ap2, Am2, 0)
alldets = [s["det"] for s in sl2]
cross2 = [s for s in sl2 if s["c1"] != s["c2"]]
log("  far slopes: %s" %
    [(s["c1"], s["c2"], str(s["det"])) for s in sl2])
log("  all dets >= 0: %s (this example is self-mapping on both far cones; "
    "the crossing-with-det>=0 case is supplied by L3 below)" %
    all(d >= 0 for d in alldets))
assert all(d >= 0 for d in alldets)
report["L2_lemmaB"] = "corroborated (all far dets = 1)"

# ---- L3: Lemma E 2-cycle trace pairing ---------------------------------------
log("== L3: Lemma E 2-cycle trace pairing ==")
A = [[F(0), F(1)], [F(-1), F(0)]]
vvec = [F(-2), F(0)]
B = [[A[0][0] + vvec[0], A[0][1]], [A[1][0] + vvec[1], A[1][1]]]
# G(x) = A x + v * relu(x1): pieces by sign x1: x1>0 slope B, x1<0 slope A.
# two_piece machinery splits by a COORDINATE's sign with PURE slopes;
# here slopes are A, B and the split is sign(x1) -- same thing.
sl3 = two_piece_far_slopes(B, A, 0)
AB = [s for s in sl3 if (s["c1"], s["c2"]) == ("+", "-")]
BA = [s for s in sl3 if (s["c1"], s["c2"]) == ("-", "+")]
assert AB and BA
log("  far slopes: %s" % [(s["c1"], s["c2"], matstr(s["J"]), str(s["det"]))
                          for s in sl3])
log("  tr(AB-far) = %s ; tr(BA-far) = %s ; equal: %s"
    % (str(tr2(AB[0]["J"])), str(tr2(BA[0]["J"])),
       tr2(AB[0]["J"]) == tr2(BA[0]["J"])))
log("  all dets >= 0 (Lemma B simultaneously): %s"
    % all(s["det"] >= 0 for s in sl3))
# validate the composed map by exact evaluation: G o G far two-point check
def G3(x):
    return mv(A, x) if False else (
        mv(B, x) if x[0] > 0 else mv(A, x))
ok3 = 0
for s in sl3:
    for a in range(-12, 13):
        found = None
        for b in range(-12, 13):
            if (a, b) == (0, 0):
                continue
            g = gcd(abs(a), abs(b)) or 1
            vv = (F(a, g), F(b, g))
            T = F(10) ** 7
            x = (T * vv[0] + F(1, 3), T * vv[1] + F(2, 3))
            c1 = "+" if x[0] > 0 else "-"
            y = G3(x)
            c2 = "+" if y[0] > 0 else "-"
            if (c1, c2) == (s["c1"], s["c2"]):
                found = x
                break
        if found:
            x = found
            y0 = G3(G3(x))
            y1 = G3(G3((x[0] + 1, x[1])))
            y2 = G3(G3((x[0], x[1] + 1)))
            J = s["J"]
            ok3 += (y1[0] - y0[0] == J[0][0] and y1[1] - y0[1] == J[1][0]
                    and y2[0] - y0[0] == J[0][1] and y2[1] - y0[1] == J[1][1])
            break
log("  far two-point validation: %d/%d slopes confirmed" % (ok3, len(sl3)))
assert ok3 == len(sl3)
assert tr2(AB[0]["J"]) == tr2(BA[0]["J"])
assert all(s["det"] >= 0 for s in sl3)
report["L3_lemmaE"] = {
    "tr_pairing": str(tr2(AB[0]["J"])),
    "crossing_dets": "all = 1 (>= 0)",
}

# ---- L4: Lemma F corroboration (width-2) -------------------------------------
log("== L4: Lemma F corroboration, 400 random width-2 one-hidden-layer G ==")
import random as _rnd
rnd = _rnd.Random(20261121)
bad = 0
checked = 0
nslopes = 0
for trial in range(400):
    W1 = [[F(rnd.randint(-3, 3)) or F(1), F(rnd.randint(-3, 3))]
          for _ in range(2)]
    W2 = [[F(rnd.randint(-3, 3)) or F(1), F(rnd.randint(-3, 3))]
          for _ in range(2)]
    b1 = [F(rnd.randint(-3, 3)), F(rnd.randint(-3, 3))]
    c = [F(rnd.randint(-3, 3)), F(rnd.randint(-3, 3))]
    G = (W1, b1, W2, c)
    Delta = det2(W1) * det2(W2)
    sl4 = far_slopes_square_of_widthk(G)
    okv, n = validate_far_slopes_square_widthk(G, sl4)
    assert okv == n
    checked += 1
    nslopes += n
    for s in sl4:
        d = s["det"]
        if not (d == 0 or d == Delta * Delta):
            bad += 1
log("  nets checked: %d ; far slopes validated: %d ; det in {0, Delta^2} "
    "violations: %d" % (checked, nslopes, bad))
assert bad == 0
report["L4_lemmaF_width2"] = {
    "nets": checked, "far_slopes_validated": nslopes, "violations": bad}

# ---- L5: width >= 3 evasion ---------------------------------------------------
log("== L5: width-3 evasion search (Lemma F scope edge) ==")
witness = None
for trial in range(20000):
    W1 = [[F(rnd.randint(-2, 2)), F(rnd.randint(-2, 2))] for _ in range(3)]
    W2 = [[F(rnd.randint(-2, 2)), F(rnd.randint(-2, 2)), F(rnd.randint(-2, 2))]
          for _ in range(2)]
    if all(x == 0 for row in W1 for x in row) or \
       all(x == 0 for row in W2 for x in row):
        continue
    b1 = [F(rnd.randint(-2, 2)) for _ in range(3)]
    c = [F(rnd.randint(-2, 2)), F(rnd.randint(-2, 2))]
    G = (W1, b1, W2, c)
    sl5 = far_slopes_square_of_widthk(G)
    negs = [s for s in sl5 if s["det"] < 0]
    if negs:
        witness = (G, negs[0])
        break
if witness:
    G, s = witness
    okv, n = validate_far_slopes_square_widthk(G, [s])
    log("  WITNESS after %d trials: width-3 G with GoG far slope det = %s "
        "(pattern d1=%s d2=%s); validation %d/1" %
        (trial + 1, str(s["det"]), s["d1"], s["d2"], okv))
    log("  W1 = %s" % matstr(G[0]))
    log("  W2 = %s" % matstr(G[2]))
    log("  b1 = %s ; c = %s" % ([str(z) for z in G[1]], [str(z) for z in G[3]]))
    assert okv == 1
    report["L5_width3_evasion"] = {
        "found": True, "trials": trial + 1, "det": str(s["det"]),
        "W1": matstr(G[0]), "b1": [str(z) for z in G[1]],
        "W2": matstr(G[2]), "c": [str(z) for z in G[3]],
        "pattern_d1": s["d1"], "pattern_d2": s["d2"],
        "note": "width-3 one-hidden-layer G whose square has a "
                "negative-determinant far slope => Lemma F is genuinely "
                "width-2-scoped",
    }
else:
    log("  NO witness in 20000 trials (unexpected)")
    report["L5_width3_evasion"] = {"found": False}

# ---- C: cohort battery, re-typed ----------------------------------------------
log("== C: cohort battery (rand02 rand11 rand25), first-hand reload ==")
cohort = {}
for k in (2, 11, 25):
    net, pars = fc1.random_net(k)
    name = "rand%02d" % k
    # first-hand consistency with the smoke's recorded params:
    W1L, b1L = net.layers[0]
    W2L, b2L = net.layers[1]
    W3L, b3L = net.layers[2]
    assert [[str(z) for z in r] for r in W2L] == pars["W2"]
    b1 = tuple(F(z) for z in b1L)
    W2 = [[F(z) for z in r] for r in W2L]
    b2 = tuple(F(z) for z in b2L)
    o0, o1 = F(W3L[0][0]), F(W3L[0][1])
    detW2 = det2(W2)

    # ---- C1: object H = W2 relu(x + b1) + b2 (the hidden map) ----
    # H is a depth-1 census net; far slopes: J = W2 D1 (D1 = sign pattern).
    # All-active far cone is v > 0 (always realized) => J = W2.
    Hslopes = []
    for d1 in ((1, 1), (1, 0), (0, 1), (0, 0)):
        J = mm(W2, diag2(d1))
        # realized iff the corresponding far cone is nonempty:
        # d1=(1,1): always; (1,0): v1>0,v2<0; (0,1); (0,0): both < 0.
        Hslopes.append({"d1": d1, "J": J, "det": det2(J)})
    detsH = [s["det"] for s in Hslopes]
    log("  %s: det(W2) = %s ; H far-slope dets = %s" %
        (name, str(detW2), [str(d) for d in detsH]))
    # direct exact validation of the all-active far slope at a far point:
    T = F(10) ** 7
    x = (T, T)
    h1 = (relu(x[0] + b1[0]), relu(x[1] + b1[1]))
    y0 = (sum(W2[0][j] * h1[j] for j in range(2)) + b2[0],
          sum(W2[1][j] * h1[j] for j in range(2)) + b2[1])
    xp = (x[0] + 1, x[1])
    h1p = (relu(xp[0] + b1[0]), relu(xp[1] + b1[1]))
    y1 = (sum(W2[0][j] * h1p[j] for j in range(2)) + b2[0],
          sum(W2[1][j] * h1p[j] for j in range(2)) + b2[1])
    H_ok = (y1[0] - y0[0] == W2[0][0] and y1[1] - y0[1] == W2[1][0])
    log("    H all-active far slope = W2 exact check: %s" % H_ok)
    assert H_ok

    # ---- C3: fully-active-region feasibility witness ----
    # strict interior point of {u > 0, W2 u + b2 > 0}  (u = x + b1):
    fa_witness = None
    for p in range(0, 81):
        for q in range(0, 81):
            u = (F(p, 6), F(q, 6))
            if p == 0 and q == 0:
                continue
            t2 = [sum(W2[i][j] * u[j] for j in range(2)) + b2[i]
                  for i in range(2)]
            if u[0] > 0 and u[1] > 0 and t2[0] > 0 and t2[1] > 0:
                fa_witness = u
                break
        if fa_witness:
            break
    log("    fully-active strict witness u = %s : %s"
        % ([str(z) for z in fa_witness] if fa_witness else None,
           "FOUND" if fa_witness else "none on grid"))
    # hand-proof of infeasibility where the grid finds nothing:
    fa_infeasible_by_hand = None
    if fa_witness is None:
        for r in range(2):
            row = W2[r]
            if all(z <= 0 for z in row) and b2[r] <= 0 and \
               any(z < 0 for z in list(row) + [b2[r]]):
                fa_infeasible_by_hand = (
                    "row %d of W2 and b2[%d] all <= 0 with a negative entry "
                    "=> (W2u+b2)_%d < 0 for all u >= 0 => the fully-active "
                    "region is EMPTY (so every lift slope has det = 0 and "
                    "the sign battery is inconclusive at every level)"
                    % (r, r, r))
                break
        if fa_infeasible_by_hand:
            log("    hand infeasibility proof: %s" % fa_infeasible_by_hand)
        else:
            log("    NO hand proof found; grid-negative result is "
                "UNRESOLVED (flag for prereg)")

    # ---- C2: the three lifts ----
    lifts = {}
    for hname, hrow in (("x1", (F(1), F(0))), ("x2", (F(0), F(1))),
                        ("x1+x2", (F(1), F(1)))):
        W3 = [[o0, o1], [hrow[0], hrow[1]]]
        netl = (b1, W2, b2, W3, (F(0), F(0)))
        sl = far_slopes_width2_depth2(netl)
        okv, n = validate_far_slopes_width2_depth2(netl, sl)
        assert okv == n
        dets = [s["det"] for s in sl]
        minneg = [s for s in sl if s["det"] < 0]
        detW3 = det2(W3)
        lifts[hname] = {
            "detW3": detW3, "detW3*detW2": detW3 * detW2,
            "far_slopes": [{"d1": s["d1"], "d2": s["d2"], "J": matstr(s["J"]),
                            "det": str(s["det"])} for s in sl],
            "min_det": str(min(dets)) if dets else None,
            "n_negative": len(minneg),
            "tier1_verdict": "KILL (negative-det far slope realized)"
                             if minneg else "inconclusive (no negative-det "
                                           "far slope)",
            "validation": "%d/%d" % (okv, n),
        }
        log("    lift h=%s: det(W3)=%s det(W3)*det(W2)=%s ; far dets=%s ; "
            "neg=%d -> %s" %
            (hname, str(detW3), str(detW3 * detW2),
             [str(d) for d in dets], len(minneg),
             lifts[hname]["tier1_verdict"]))
    cohort[name] = {
        "params_firsthand": pars, "detW2": str(detW2),
        "H_object": {
            "far_slope_dets": [str(d) for d in detsH],
            "all_active_far_slope_is_W2": H_ok,
            "tier1_verdict_H": ("KILL: H is not the square of any width-2 "
                                "one-hidden-layer net (Lemma F; det(W2) < 0 "
                                "realized)" if detW2 < 0 else "no kill"),
        },
        "fully_active_region_witness": [str(z) for z in fa_witness]
        if fa_witness else None,
        "fully_active_infeasibility_hand_proof": fa_infeasible_by_hand,
        "lifts": lifts,
    }
report["cohort"] = cohort

# ---- summary -----------------------------------------------------------------
log("== summary ==")
for name, c in cohort.items():
    verdicts = {h: v["tier1_verdict"] for h, v in c["lifts"].items()}
    log("  %s: detW2=%s ; H-kill: %s ; lift kills: %s" %
        (name, c["detW2"], c["H_object"]["tier1_verdict_H"].split(" (")[0],
         verdicts))
log("total wall time: %.2f s" % (time.time() - T0))
report["total_seconds"] = round(time.time() - T0, 2)

with open(os.path.join(HERE, "h013_repair_checks_output.json"), "w") as f:
    json.dump(report, f, indent=1, default=str)
with open(os.path.join(HERE, "h013_repair_checks_log.txt"), "w") as f:
    f.write("\n".join(LOG) + "\n")
print("DONE")
