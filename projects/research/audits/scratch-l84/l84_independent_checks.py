# λ84 INDEPENDENT second-hand battery — H013 design-repair lemmas.
# 2026-11-21. Fresh code: NO imports from the repair lane's script or the
# smoke. Exact Fractions throughout. Evaluation-based far censuses (bits by
# direct preactivation evaluation at exact far points), an independent arc
# enumeration, and a per-instance EXHAUSTIVENESS PROOF for every sweep
# (each arc of the exact boundary arrangement must contain a swept
# direction, else the instance is flagged).
#
# Sections:
#   P1  cohort params (frozen LCG loader) vs the smoke's recorded JSON
#   P2  det(W3) consistency across the three lifts
#   H   H-object far censuses (four translated quadrants), dets, validation
#   W   rand02 fully-active witness; rand11/rand25 row-sign emptiness
#   L   9 lift far censuses: arc method + sweep + coverage + cross-check
#       vs the lane's JSON; the rand02 h=x1 KILL; W2-not-a-lift-slope
#   F1  L5 width-3 witness recomputed independently
#   D   Lemma D: width-4 (x1,|x2|), idempotence, far census, crossing
#   E   Lemma E: traces/dets, far census, width-4 realizability
#   B   Lemma B example (L2) far census
#   F2  Lemma F independent battery (600 fresh random width-2 nets incl.
#       singular W1/W2 and a constructed degenerate instance)
#   SQ  rational 2x2 square-root test: fresh implementation from the
#       centralizer derivation, cross-checked against a transcription of
#       the smoke's implementation, with explicit root constructions.

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction
from math import gcd, isqrt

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


fc1 = _load("fc1_l84", E028)

# ---------------------------------------------------------------- linalg --


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def mv(A, x):
    return tuple(sum(A[i][k] * x[k] for k in range(len(x)))
                 for i in range(len(A)))


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def tr2(A):
    return A[0][0] + A[1][1]


def diagm(d):
    return [[F(d[i]) if i == j else F(0) for j in range(len(d))]
            for i in range(len(d))]


def matstr(A):
    return [[str(v) for v in row] for row in A]


LOG = []


def log(msg):
    print(msg, flush=True)
    LOG.append(msg)


CHECKS = [0, 0]


def check(name, ok):
    CHECKS[0 if ok else 1] += 1
    if not ok:
        log("  *** FAIL: %s" % name)
    return ok


# ----------------------------------------------------- exact PWL evaluators --


def relu(z):
    return z if z > 0 else F(0)


def eval_census_lift(net, x):
    """F(x) = W3 relu(W2 relu(x+b1)+b2)+b3, W1 = I. net=(b1,W2,b2,W3,b3)."""
    b1, W2, b2, W3, b3 = net
    u = (relu(x[0] + b1[0]), relu(x[1] + b1[1]))
    t2 = (sum(W2[0][j] * u[j] for j in range(2)) + b2[0],
          sum(W2[1][j] * u[j] for j in range(2)) + b2[1])
    h2 = (relu(t2[0]), relu(t2[1]))
    return tuple(sum(W3[i][j] * h2[j] for j in range(2)) + b3[i]
                 for i in range(2))


def bits_census_lift(net, x):
    b1, W2, b2, W3, b3 = net
    u0 = (x[0] + b1[0], x[1] + b1[1])
    d1 = tuple(1 if z > 0 else 0 for z in u0)
    u = (relu(u0[0]), relu(u0[1]))
    t2 = (sum(W2[0][j] * u[j] for j in range(2)) + b2[0],
          sum(W2[1][j] * u[j] for j in range(2)) + b2[1])
    d2 = tuple(1 if z > 0 else 0 for z in t2)
    return d1, d2


def slope_census_lift(net, d1, d2):
    b1, W2, b2, W3, b3 = net
    W1 = [[F(1), F(0)], [F(0), F(1)]]
    return mm(W3, mm(diagm(d2), mm(W2, mm(diagm(d1), W1))))


def eval_widthk_depth1(G, x):
    """G(x) = W2 relu(W1 x + b1) + c.  G=(W1,b1,W2,c), W1 kx2, W2 2xk."""
    W1, b1, W2, c = G
    k = len(W1)
    h = [relu(sum(W1[i][j] * x[j] for j in range(2)) + b1[i])
         for i in range(k)]
    return tuple(sum(W2[i][j] * h[j] for j in range(k)) + c[i]
                 for i in range(2))


def bits_widthk_square(G, x):
    """(d1,d2) of G(G(x)) by direct evaluation: inner bits = signs of
    W1 x + b1; outer bits = signs of W1 G(x) + b1."""
    W1, b1, W2, c = G
    k = len(W1)
    t1 = [sum(W1[i][j] * x[j] for j in range(2)) + b1[i] for i in range(k)]
    d1 = tuple(1 if z > 0 else 0 for z in t1)
    y = eval_widthk_depth1(G, x)
    t2 = [sum(W1[i][j] * y[j] for j in range(2)) + b1[i] for i in range(k)]
    d2 = tuple(1 if z > 0 else 0 for z in t2)
    return d1, d2


def slope_widthk_square(G, d1, d2):
    W1, b1, W2, c = G
    D1 = diagm(d1)
    D2 = diagm(d2)
    return mm(W2, mm(D2, mm(W1, mm(W2, mm(D1, W1)))))

# ------------------------------------------------- direction machinery --


def prim(d):
    x, y = F(d[0]), F(d[1])
    nx, ny = x.numerator * y.denominator, y.numerator * x.denominator
    g = gcd(abs(nx), abs(ny)) or 1
    return (nx // g, ny // g)


from functools import cmp_to_key


def angcmp(d1, d2):
    def half(d):
        return 0 if d[1] > 0 or (d[1] == 0 and d[0] > 0) else 1
    h1, h2 = half(d1), half(d2)
    if h1 != h2:
        return -1 if h1 < h2 else 1
    cr = d1[0] * d2[1] - d1[1] * d2[0]
    return -1 if cr > 0 else (1 if cr < 0 else 0)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def boundary_dirs(normals):
    bs = set()
    for n in normals:
        if n[0] == 0 and n[1] == 0:
            continue
        d = prim((n[1], -n[0]))
        bs.add(d)
        bs.add((-d[0], -d[1]))
    return sorted(bs, key=cmp_to_key(angcmp))


def arc_test_dirs(normals):
    bs = boundary_dirs(normals)
    if not bs:
        return [(1, 0)]
    out = []
    m = len(bs)
    for i in range(m):
        d1, d2 = bs[i], bs[(i + 1) % m]
        if d1[0] * d2[0] + d1[1] * d2[1] < 0 and cross(d1, d2) == 0:
            c = prim((d1[1], -d1[0]))
            for cc in (c, (-c[0], -c[1])):
                if cc not in out:
                    out.append(cc)
        else:
            out.append(prim((d1[0] + d2[0], d1[1] + d2[1])))
    return out


def inside_arc(v, d1, d2):
    """v strictly inside the ccw arc from d1 to d2 (gap <= pi)."""
    return cross(d1, v) > 0 and cross(v, d2) > 0


def swept_dirs(B):
    seen = set()
    res = []
    for a in range(-B, B + 1):
        for b in range(-B, B + 1):
            if a == 0 and b == 0:
                continue
            g = gcd(abs(a), abs(b)) or 1
            p = (F(a, g), F(b, g))
            p = prim(p)
            if p not in seen:
                seen.add(p)
                res.append(p)
    return res

# ---------------------------------------------- generic far census engines --


def far_census_arc(bits_fn, normals, validate_fn, T=F(10) ** 6):
    """One exact test direction per arc of the boundary arrangement;
    bits by EVALUATION at a far point; J validated per pattern."""
    census = {}
    for v in arc_test_dirs(normals):
        got = None
        for off in ((F(3, 7), F(5, 7)), (F(5, 7), F(3, 7))):
            x = (T * v[0] + off[0], T * v[1] + off[1])
            d1, d2 = bits_fn(x)
            if (d1, d2) in census:
                got = (d1, d2)
                break
            if validate_fn(x, d1, d2):
                census[(d1, d2)] = x
                got = (d1, d2)
                break
        if got is None:
            raise AssertionError("pattern unvalidatable at dir %s" % (v,))
    return census


def far_census_sweep(bits_fn, validate_fn, dirs, normals=None, T=F(10) ** 6):
    """Sweep-based census. Directions lying ON a boundary line of the
    arrangement (parallel to a boundary direction) are SKIPPED: at such
    directions the pattern at the far point is determined by the offset,
    not the direction, and yields spurious non-cone patterns."""
    if normals is not None:
        bset = boundary_dirs(normals)
        skip = set()
        for b in bset:
            skip.add(prim(b))
            skip.add(prim((-b[0], -b[1])))
        dirs = [v for v in dirs if prim(v) not in skip]
    census = {}
    for v in dirs:
        for off in ((F(3, 7), F(5, 7)), (F(5, 7), F(3, 7))):
            x = (T * v[0] + off[0], T * v[1] + off[1])
            d1, d2 = bits_fn(x)
            if (d1, d2) in census:
                break
            if validate_fn(x, d1, d2):
                census[(d1, d2)] = x
                break
    return census


def coverage_ok(normals, dirs):
    """Every arc of the boundary arrangement contains a swept direction."""
    bs = boundary_dirs(normals)
    if not bs:
        return True
    m = len(bs)
    for i in range(m):
        d1, d2 = bs[i], bs[(i + 1) % m]
        if not any(inside_arc(v, d1, d2) for v in dirs):
            return False
    return True


def make_validator(eval_fn, bits_fn, slope_fn):
    """Affine-with-slope-J on [x, x+e]: bits constant at both endpoints
    (affine preacts, equal endpoint signs => constant on the segment) and
    exact two-point differences equal J's columns."""
    def val(x, d1, d2):
        if bits_fn(x) != (d1, d2):
            return False
        J = slope_fn(d1, d2)
        for e in ((1, 0), (0, 1)):
            y = (x[0] + e[0], x[1] + e[1])
            if bits_fn(y) != (d1, d2):
                return False
            y0 = eval_fn(x)
            y1 = eval_fn(y)
            col = (y1[0] - y0[0], y1[1] - y0[1])
            want = (J[0][0] if e == (1, 0) else J[0][1],
                    J[1][0] if e == (1, 0) else J[1][1])
            if col != want:
                return False
        return True
    return val

# ============================================================ P1: params ==

log("== P1: frozen-loader params vs the smoke's recorded JSON ==")
smoke = json.load(open(os.path.join(
    ROOT, "audits/scratch-w2-smoke/w2_smoke_output.json")))
lane = json.load(open(os.path.join(
    ROOT, "audits/scratch-h013-repair/h013_repair_checks_output.json")))
nets = {}
for k in (2, 11, 25):
    net, pars = fc1.random_net(k)
    (W1L, b1L), (W2L, b2L), (W3L, b3L) = net.layers
    assert [[F(z) for z in r] for r in W1L] == [[F(1), F(0)], [F(0), F(1)]]
    sp = smoke["rand%02d" % k]["params"]
    check("rand%02d W2 == smoke record" % k,
          [[str(F(z)) for z in r] for r in W2L] == sp["W2"])
    check("rand%02d b1 == smoke record" % k,
          [str(F(z)) for z in b1L] == sp["b1"])
    check("rand%02d b2 == smoke record" % k,
          [str(F(z)) for z in b2L] == sp["b2"])
    check("rand%02d outw == smoke record" % k,
          [str(F(z)) for z in W3L[0]] == sp["outw"])
    nets[k] = {
        "b1": [F(z) for z in b1L], "W2": [[F(z) for z in r] for r in W2L],
        "b2": [F(z) for z in b2L], "outw": [F(z) for z in W3L[0]],
        "b3": [F(z) for z in b3L],
    }
    W2 = nets[k]["W2"]
    log("  rand%02d: detW2=%s W2=%s b2=%s outw=%s" %
        (k, det2(W2), matstr(W2), [str(z) for z in nets[k]["b2"]],
         [str(z) for z in nets[k]["outw"]]))
    check("rand%02d detW2 == lane JSON" % k,
          str(det2(W2)) == lane["cohort"]["rand%02d" % k]["detW2"])

# =========================================================== P2: det W3 ====

log("== P2: det(W3) consistency across lifts ==")
for k in (2, 11, 25):
    o0, o1 = nets[k]["outw"]
    d_x1 = det2([[o0, o1], [F(1), F(0)]])
    d_x2 = det2([[o0, o1], [F(0), F(1)]])
    d_s = det2([[o0, o1], [F(1), F(1)]])
    lifts = lane["cohort"]["rand%02d" % k]["lifts"]
    check("rand%02d detW3 x1" % k, str(d_x1) == lifts["x1"]["detW3"])
    check("rand%02d detW3 x2" % k, str(d_x2) == lifts["x2"]["detW3"])
    check("rand%02d detW3 x1+x2" % k, str(d_s) == lifts["x1+x2"]["detW3"])

# ================================================== H: the hidden map ======

log("== H: hidden-map far censuses (four translated quadrants) ==")
for k in (2, 11, 25):
    n = nets[k]
    W2, b1, b2 = n["W2"], n["b1"], n["b2"]

    def evH(x, W2=W2, b1=b1, b2=b2):
        u = (relu(x[0] + b1[0]), relu(x[1] + b1[1]))
        return (sum(W2[0][j] * u[j] for j in range(2)) + b2[0],
                sum(W2[1][j] * u[j] for j in range(2)) + b2[1])

    def bitsH(x, b1=b1):
        return (tuple(1 if z > 0 else 0
                      for z in (x[0] + b1[0], x[1] + b1[1])), None)

    def slopeH(d1, d2, W2=W2):
        return mm(W2, diagm(d1))

    val = make_validator(evH, bitsH, slopeH)
    dets = []
    for q in ((1, 1), (1, 0), (0, 1), (0, 0)):
        C = F(10) ** 6
        x = (C * F(1 if q[0] else -1) - b1[0] + F(1, 3),
             C * F(1 if q[1] else -1) - b1[1] + F(2, 3))
        d1 = tuple(1 if z > 0 else 0 for z in (x[0] + b1[0], x[1] + b1[1]))
        J = mm(W2, diagm(d1))
        check("rand%02d H quadrant %s realized+validated" % (k, q),
              d1 == q and val(x, d1, None))
        dets.append(det2(J))
    check("rand%02d H far dets == {detW2,0,0,0}" % k,
          [str(z) for z in dets] == lane["cohort"]["rand%02d" % k]
          ["H_object"]["far_slope_dets"])
    check("rand%02d H detW2 < 0 (the smoke's premise)" % k, det2(W2) < 0)
    normals = [(F(1), F(0)), (F(0), F(1))]
    sw = far_census_sweep(bitsH, val, swept_dirs(40), normals)
    arc = far_census_arc(bitsH, normals, val)
    check("rand%02d H arc census == sweep census" % k,
          set(sw.keys()) == set(arc.keys()))
    check("rand%02d H coverage" % k, coverage_ok(normals, swept_dirs(40)))

# ==================== W: fully-active witnesses / emptiness proofs ========

log("== W: fully-active region witnesses and emptiness ==")
u = (F(1, 6), F(19, 3))
W2 = nets[2]["W2"]
b2 = nets[2]["b2"]
t2 = (sum(W2[0][j] * u[j] for j in range(2)) + b2[0],
      sum(W2[1][j] * u[j] for j in range(2)) + b2[1])
check("rand02 witness u=(1/6,19/3) strict feasible",
      u[0] > 0 and u[1] > 0 and t2[0] > 0 and t2[1] > 0)
check("rand02 witness == lane JSON",
      [str(z) for z in u] ==
      lane["cohort"]["rand02"]["fully_active_region_witness"])
quotes = {11: (0, ("-4/3", "-2/3"), "-4/3"), 25: (1, ("-3/2", "-1/6"), "-1/6")}
for k, (r, rowq, b2q) in quotes.items():
    W2k = nets[k]["W2"]
    b2k = nets[k]["b2"]
    check("rand%02d W2 row %d == case-analysis quote" % (k, r),
          [str(z) for z in W2k[r]] == list(rowq))
    check("rand%02d b2[%d] == case-analysis quote" % (k, r),
          str(b2k[r]) == b2q)
    check("rand%02d row-sign rule fires (all<=0, bias<0)" % k,
          all(z <= 0 for z in W2k[r]) and b2k[r] < 0)
    feas = False
    for p in range(0, 41):
        for qq in range(0, 41):
            uu = (F(p, 4), F(qq, 4))
            tt = (sum(W2k[0][j] * uu[j] for j in range(2)) + b2k[0],
                  sum(W2k[1][j] * uu[j] for j in range(2)) + b2k[1])
            if uu[0] > 0 and uu[1] > 0 and tt[0] > 0 and tt[1] > 0:
                feas = True
    check("rand%02d no fully-active point on sampled grid" % k, not feas)

# =================== L: the nine lift far censuses ========================

log("== L: lift far censuses (arc + sweep + coverage + lane-JSON compare) ==")


def lift_normals(W2):
    normals = [(F(1), F(0)), (F(0), F(1))]
    for d1 in ((0, 0), (1, 0), (0, 1), (1, 1)):
        M = mm(W2, diagm(d1))
        for i in range(2):
            normals.append((M[i][0], M[i][1]))
    return normals


for k in (2, 11, 25):
    n = nets[k]
    for hname, hrow in (("x1", (1, 0)), ("x2", (0, 1)), ("x1+x2", (1, 1))):
        W3 = [[n["outw"][0], n["outw"][1]], [F(hrow[0]), F(hrow[1])]]
        lnet = (n["b1"], n["W2"], n["b2"], W3, [F(0), F(0)])

        def ev(x, lnet=lnet):
            return eval_census_lift(lnet, x)

        def bits(x, lnet=lnet):
            return bits_census_lift(lnet, x)

        def slope(d1, d2, lnet=lnet):
            return slope_census_lift(lnet, d1, d2)

        val = make_validator(ev, bits, slope)
        normals = lift_normals(n["W2"])
        dirs = swept_dirs(50)
        arc = far_census_arc(bits, normals, val)
        sw = far_census_sweep(bits, val, dirs, normals)
        check("rand%02d/%s arc==sweep" % (k, hname),
              set(arc.keys()) == set(sw.keys()))
        check("rand%02d/%s sweep coverage proven" % (k, hname),
              coverage_ok(normals, dirs))
        lj = lane["cohort"]["rand%02d" % k]["lifts"][hname]["far_slopes"]
        lset = set((tuple(e["d1"]), tuple(e["d2"])) for e in lj)
        check("rand%02d/%s census keys == lane JSON" % (k, hname),
              set(arc.keys()) == lset)
        okJ = all(
            slope(d1, d2) == [[F(z) for z in r] for r in
                              next(e["J"] for e in lj
                                   if tuple(e["d1"]) == d1
                                   and tuple(e["d2"]) == d2)]
            for (d1, d2) in arc)
        check("rand%02d/%s slopes == lane JSON" % (k, hname), okJ)
        dets = sorted(det2(slope(d1, d2)) for (d1, d2) in arc)
        negs = [(d1, d2, slope(d1, d2)) for (d1, d2) in arc
                if det2(slope(d1, d2)) < 0]
        log("  rand%02d h=%s: %d far patterns; dets=%s; neg=%d" %
            (k, hname, len(arc), [str(z) for z in dets], len(negs)))
        check("rand%02d/%s W2 not among far slopes" % (k, hname),
              all(slope(d1, d2) != n["W2"] for (d1, d2) in arc))
        if k == 2 and hname == "x1":
            check("rand02/x1 exactly one negative-det far slope", len(negs) == 1)
            d1, d2, J = negs[0]
            check("rand02/x1 kill det == -29/6", det2(J) == F(-29, 6))
            check("rand02/x1 kill J == [[-11/12,-119/36],[-1,5/3]]",
                  matstr(J) == [["-11/12", "-119/36"], ["-1", "5/3"]])
            check("rand02/x1 kill pattern is all-active",
                  d1 == (1, 1) and d2 == (1, 1))
            row0_outwW2 = mm([nets[2]["outw"]], nets[2]["W2"])[0]
            check("rand02/x1 kill row0 == outw*W2 == smoke's f far slope",
                  [str(z) for z in J[0]] ==
                  smoke["rand02"]["H013"]["far_field_slope_A_1x2"] ==
                  [str(z) for z in row0_outwW2])
        if k == 2 and hname in ("x2", "x1+x2"):
            want = F(319, 54) if hname == "x2" else F(29, 27)
            check("rand02/%s realized positive det %s" % (hname, want),
                  want in dets)
        if k in (11, 25):
            check("rand%02d/%s all far dets == 0" % (k, hname),
                  all(z == 0 for z in dets))

# the smoke's recorded 1x2 "far-field slopes" are outw*W2 ALGEBRAICALLY
# (smoke code lines 489-490) -- realized as a far row ONLY where the
# fully-active region is nonempty (rand02); for rand11/rand25 the repair
# lane's own emptiness proofs show this row is never realized.
for k in (2, 11, 25):
    n = nets[k]
    rec = smoke["rand%02d" % k]["H013"]["far_field_slope_A_1x2"]
    alg = mm([n["outw"]], n["W2"])[0]
    check("rand%02d smoke's recorded 1x2 row == outw*W2 (algebraic)" % k,
          [str(z) for z in alg] == rec)
for k in (11, 25):
    n = nets[k]
    W3 = [[n["outw"][0], n["outw"][1]], [F(1), F(0)]]
    lnet = (n["b1"], n["W2"], n["b2"], W3, [F(0), F(0)])
    val = make_validator(lambda x: eval_census_lift(lnet, x),
                         lambda x: bits_census_lift(lnet, x),
                         lambda d1, d2: slope_census_lift(lnet, d1, d2))
    arc = far_census_arc(lambda x: bits_census_lift(lnet, x),
                         lift_normals(n["W2"]), val)
    rows = set(tuple(str(z) for z in slope_census_lift(lnet, d1, d2)[0])
               for (d1, d2) in arc)
    check("rand%02d smoke's recorded 1x2 row is NOT a realized far row "
          "(fully-active region empty)" % k,
          tuple(smoke["rand%02d" % k]["H013"]
                ["far_field_slope_A_1x2"]) not in rows)

# strip-cone documentation (the definitional finding): the rand11 x1 lift is
# constant (slope 0) on the unbounded 2D strip {x1 < -1/3, -1/3 < x2 < 13/6}
# -- a 'far cone' under the case analysis's LITERAL definition, with a ray
# recession cone, hence outside the arc enumeration (both the lane's and
# mine). Its slope is 0 (det 0): harmless to every sign verdict.
lnet11 = (nets[11]["b1"], nets[11]["W2"], nets[11]["b2"],
          [[nets[11]["outw"][0], nets[11]["outw"][1]], [F(1), F(0)]],
          [F(0), F(0)])
strip_pts = [(F(-1000000 - i), F(-1, 3) + F(i, 13))
             for i in range(5)] + [(F(-10 ** 9), F(1))]
check("rand11 strip: lift constant 0 on unbounded strip (slope-0 far cone "
      "under the literal definition)",
      all(eval_census_lift(lnet11, p) == (F(0), F(0)) for p in strip_pts))

# ============================ F1: the L5 width-3 witness ==================

log("== F1: L5 width-3 witness (independent recompute) ==")
W1w = [[F(2), F(-2)], [F(0), F(1)], [F(-2), F(2)]]
b1w = [F(1), F(1), F(1)]
W2w = [[F(1), F(2), F(2)], [F(-2), F(2), F(-2)]]
cw = [F(-1), F(0)]
Gw = (W1w, b1w, W2w, cw)
evGG = lambda x: eval_widthk_depth1(Gw, eval_widthk_depth1(Gw, x))
val = make_validator(evGG, lambda x: bits_widthk_square(Gw, x),
                     lambda d1, d2: slope_widthk_square(Gw, d1, d2))
normals = [tuple(W1w[i]) for i in range(3)]
for bidx in range(8):
    D1 = diagm(tuple(1 if (bidx >> i) & 1 else 0 for i in range(3)))
    M = mm(W1w, mm(W2w, mm(D1, W1w)))
    for i in range(3):
        normals.append((M[i][0], M[i][1]))
dirs = swept_dirs(50)
arc = far_census_arc(lambda x: bits_widthk_square(Gw, x), normals, val)
sw = far_census_sweep(lambda x: bits_widthk_square(Gw, x), val, dirs, normals)
check("witness arc==sweep", set(arc.keys()) == set(sw.keys()))
check("witness coverage proven", coverage_ok(normals, dirs))
negs = [(d1, d2, slope_widthk_square(Gw, d1, d2)) for (d1, d2) in arc
        if det2(slope_widthk_square(Gw, d1, d2)) < 0]
check("witness has a negative-det far slope", len(negs) >= 1)
check("witness negative det == -192 with pattern d1=(0,1,1) d2=(1,1,0)",
      any(det2(J) == F(-192) and (d1, d2) == ((0, 1, 1), (1, 1, 0))
          for d1, d2, J in negs))
log("  witness negative patterns: %s" %
    [(d1, d2, str(det2(slope_widthk_square(Gw, d1, d2))))
     for (d1, d2) in arc if det2(slope_widthk_square(Gw, d1, d2)) < 0])

# ==================== D: Lemma D counterexample ===========================

log("== D: Lemma D — width-4 (x1,|x2|) ==")
Gw4 = ([[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)], [F(0), F(-1)]],
       [F(0)] * 4,
       [[F(1), F(-1), F(0), F(0)], [F(0), F(0), F(1), F(1)]],
       [F(0), F(0)])
pts = [(F(a, 7), F(b, 5)) for a in range(-3, 4) for b in range(-3, 4)]
check("width-4 net == (x1,|x2|) on 49 pts",
      all(eval_widthk_depth1(Gw4, p) == (p[0], abs(p[1])) for p in pts))
check("idempotent on grid",
      all(eval_widthk_depth1(Gw4, eval_widthk_depth1(Gw4, p)) ==
          eval_widthk_depth1(Gw4, p) for p in pts))


def evD(x):
    return eval_widthk_depth1(Gw4, eval_widthk_depth1(Gw4, x))


def bitsD(x):
    W1, b1, W2, c = Gw4
    t1 = [sum(W1[i][j] * x[j] for j in range(2)) + b1[i] for i in range(4)]
    d1 = tuple(1 if z > 0 else 0 for z in t1)
    y = eval_widthk_depth1(Gw4, x)
    t2 = [sum(W1[i][j] * y[j] for j in range(2)) + b1[i] for i in range(4)]
    d2 = tuple(1 if z > 0 else 0 for z in t2)
    return d1, d2


def slopeD(d1, d2):
    W1, b1, W2, c = Gw4
    return mm(W2, mm(diagm(d2), mm(W1, mm(W2, mm(diagm(d1), W1)))))


valD = make_validator(evD, bitsD, slopeD)
normalsD = [tuple(Gw4[0][i]) for i in range(4)]
for bidx in range(16):
    D1 = diagm(tuple(1 if (bidx >> i) & 1 else 0 for i in range(4)))
    M = mm(Gw4[0], mm(Gw4[2], mm(D1, Gw4[0])))
    for i in range(4):
        normalsD.append((M[i][0], M[i][1]))
arcD = far_census_arc(bitsD, normalsD, valD)
swD = far_census_sweep(bitsD, valD, swept_dirs(40), normalsD)
check("D arc==sweep", set(arcD.keys()) == set(swD.keys()))
check("D coverage", coverage_ok(normalsD, swept_dirs(40)))
Js = {}
for (d1, d2) in arcD:
    J = slopeD(d1, d2)
    Js[(tuple(tuple(r) for r in J))] = (d1, d2)
gotJ = sorted(matstr(list(J)) for J in Js)
check("D far census == {I, diag(1,-1)}",
      gotJ == sorted([matstr([[F(1), F(0)], [F(0), F(1)]]),
                      matstr([[F(1), F(0)], [F(0), F(-1)]])]))
negd = [J for J in Js if det2(list(J)) < 0]
check("D exactly one negative-det far slope, det == -1",
      len(negd) == 1 and det2(list(negd[0])) == F(-1))
(d1n, d2n) = Js[negd[0]]
xn = arcD[(d1n, d2n)]
yn = eval_widthk_depth1(Gw4, xn)
check("D crossing: far point x2<0 but G(x)2>0 (genuine c1 != c2)",
      xn[1] < 0 and yn[1] > 0)

# ==================== E: Lemma E example ==================================

log("== E: Lemma E — 2-cycle trace pairing example ==")
A = [[F(0), F(1)], [F(-1), F(0)]]
vv = [F(-2), F(0)]
B = [[A[0][0] + vv[0], A[0][1]], [A[1][0] + vv[1], A[1][1]]]
check("det A == 1 and det B == 1", det2(A) == 1 and det2(B) == 1)
AB, BA = mm(A, B), mm(B, A)
check("tr(AB) == tr(BA) == -2", tr2(AB) == tr2(BA) == F(-2))
check("det(AB) == det(BA) == 1", det2(AB) == det2(BA) == 1)
# width-4 realization of G(x) = A x + v relu(x1):
W1E = [[F(1), F(0)], [F(-1), F(0)], [F(0), F(1)], [F(0), F(-1)]]
W2E = [[A[0][0] + vv[0], -A[0][0], A[0][1], -A[0][1]],
       [A[1][0] + vv[1], -A[1][0], A[1][1], -A[1][1]]]
GE = (W1E, [F(0)] * 4, W2E, [F(0), F(0)])


def G2p(x):
    return mv(B, x) if x[0] > 0 else mv(A, x)


check("width-4 realization of Ax+v*relu(x1) == 2-piece map on 49 pts",
      all(eval_widthk_depth1(GE, p) == G2p(p) for p in pts))


def bitsE(x):
    c1 = "+" if x[0] > 0 else "-"
    y = G2p(x)
    c2 = "+" if y[0] > 0 else "-"
    return c1, c2


def slopeE(c1, c2):
    return mm(A if c2 == "-" else B, A if c1 == "-" else B)


valE = make_validator(lambda x: G2p(G2p(x)), bitsE, slopeE)
normalsE = [(F(1), F(0)), (F(0), F(1)), tuple(B[0]), tuple(A[0])]
arcE = far_census_arc(bitsE, normalsE, valE)
swE = far_census_sweep(bitsE, valE, swept_dirs(40), normalsE)
check("E arc==sweep", set(arcE.keys()) == set(swE.keys()))
check("E coverage", coverage_ok(normalsE, swept_dirs(40)))
check("E far census has 4 patterns incl. both crossings",
      set(arcE.keys()) == {("+", "+"), ("+", "-"), ("-", "+"), ("-", "-")})
check("E realized tr(AB)==tr(BA)==-2 on the crossing cones",
      tr2(slopeE("+", "-")) == tr2(slopeE("-", "+")) == F(-2))
check("E all far dets == 1",
      all(det2(slopeE(c1, c2)) == 1 for c1, c2 in arcE))

# ==================== B: Lemma B example (L2) ==============================

log("== B: Lemma B example G=(x1, x2+|x1|) ==")
Ap = [[F(1), F(0)], [F(1), F(1)]]
Am = [[F(1), F(0)], [F(-1), F(1)]]
check("dets of both pieces == 1", det2(Ap) == 1 and det2(Am) == 1)


def G2b(x):
    return mv(Ap, x) if x[0] > 0 else mv(Am, x)


def bitsB(x):
    c1 = "+" if x[0] > 0 else "-"
    y = G2b(x)
    c2 = "+" if y[0] > 0 else "-"
    return c1, c2


def slopeB(c1, c2):
    return mm(Ap if c2 == "+" else Am, Ap if c1 == "+" else Am)


valB = make_validator(lambda x: G2b(G2b(x)), bitsB, slopeB)
normalsB = [(F(1), F(0)), (F(0), F(1)), tuple(Ap[0]), tuple(Am[0])]
arcB = far_census_arc(bitsB, normalsB, valB)
swB = far_census_sweep(bitsB, valB, swept_dirs(40), normalsB)
check("B arc==sweep", set(arcB.keys()) == set(swB.keys()))
check("B coverage", coverage_ok(normalsB, swept_dirs(40)))
check("B far census == {(+,+),(-,-)}",
      set(arcB.keys()) == {("+", "+"), ("-", "-")})
check("B all far dets == 1",
      all(det2(slopeB(c1, c2)) == 1 for c1, c2 in arcB))

# ============ F2: Lemma F independent battery =============================

log("== F2: Lemma F independent battery (fresh seed, singular-inclusive) ==")
import random as _rnd
rnd = _rnd.Random(84184210)


def census_widthk_square(G):
    W1, b1, W2, c = G
    k = len(W1)
    evGG = lambda x: eval_widthk_depth1(G, eval_widthk_depth1(G, x))
    bits = lambda x: bits_widthk_square(G, x)
    val = make_validator(evGG, bits,
                         lambda d1, d2: slope_widthk_square(G, d1, d2))
    normals = [tuple(W1[i]) for i in range(k)]
    for bidx in range(2 ** k):
        D1 = diagm(tuple(1 if (bidx >> i) & 1 else 0 for i in range(k)))
        M = mm(W1, mm(W2, mm(D1, W1)))
        for i in range(k):
            normals.append((M[i][0], M[i][1]))
    return (far_census_arc(bits, normals, val), normals, val)


bad = 0
nchecked = 0
nslope = 0
for trial in range(600):
    W1 = [[F(rnd.randint(-3, 3)) for _ in range(2)] for _ in range(2)]
    W2 = [[F(rnd.randint(-3, 3)) for _ in range(2)] for _ in range(2)]
    b1 = [F(rnd.randint(-3, 3)) for _ in range(2)]
    cc = [F(rnd.randint(-3, 3)) for _ in range(2)]
    if trial % 12 == 0:  # targeted singulars: proportional / zero row
        if trial % 24:
            W1[1] = [2 * W1[0][0], 2 * W1[0][1]]
        else:
            W1[1] = [F(0), F(0)]
    G = (W1, b1, W2, cc)
    Delta = det2(W1) * det2(W2)
    arc, normals, val = census_widthk_square(G)
    nchecked += 1
    for (d1, d2) in arc:
        J = slope_widthk_square(G, d1, d2)
        nslope += 1
        if not (det2(J) == 0 or det2(J) == Delta * Delta):
            bad += 1
            log("  VIOLATION net %d: det J = %s, Delta^2 = %s" %
                (trial, det2(J), Delta * Delta))
check("F2: %d nets, %d far slopes, 0 det violations" % (nchecked, nslope),
      bad == 0)
log("  F2: %d nets, %d validated far slopes, violations %d" %
    (nchecked, nslope, bad))
rnd2 = _rnd.Random(84184210)
sbad = 0
sub_ok = 0
cov_ok_cnt = 0
for trial in range(40):
    W1 = [[F(rnd2.randint(-3, 3)) for _ in range(2)] for _ in range(2)]
    W2 = [[F(rnd2.randint(-3, 3)) for _ in range(2)] for _ in range(2)]
    b1 = [F(rnd2.randint(-3, 3)) for _ in range(2)]
    cc = [F(rnd2.randint(-3, 3)) for _ in range(2)]
    if trial % 12 == 0:
        if trial % 24:
            W1[1] = [2 * W1[0][0], 2 * W1[0][1]]
        else:
            W1[1] = [F(0), F(0)]
    G = (W1, b1, W2, cc)
    arc, normals, val = census_widthk_square(G)
    sw = far_census_sweep(lambda x: bits_widthk_square(G, x), val,
                          swept_dirs(25), normals)
    sub = set(sw.keys()) <= set(arc.keys())
    cov = coverage_ok(normals, swept_dirs(25))
    if sub:
        sub_ok += 1
    if cov:
        cov_ok_cnt += 1
        if set(arc.keys()) <= set(sw.keys()):
            pass
        else:
            sbad += 1
    if not sub:
        sbad += 1
check("F2: sweep subset of arc 40/40; arc==sweep on all coverage-proven "
      "instances (cov %d/40)" % cov_ok_cnt, sbad == 0)
Gdeg = ([[F(1), F(0)], [F(0), F(1)]], [F(-1), F(0)],
        [[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)])
arcg, ng, vg = census_widthk_square(Gdeg)
okdeg = all(det2(slope_widthk_square(Gdeg, d1, d2)) in (F(0), F(1))
            for d1, d2 in arcg)
check("F2: degenerate all-dead-to-wall instance: dets in {0,1} (Delta=1)",
      okdeg)
Jdead = slope_widthk_square(Gdeg, (0, 0), (0, 0))
check("F2: degenerate instance realizes the all-dead pattern with J=0",
      ((0, 0), (0, 0)) in arcg and
      all(v == 0 for r in Jdead for v in r))
check("F2: degenerate instance F idempotent-constant at an all-dead point",
      eval_widthk_depth1(Gdeg, eval_widthk_depth1(Gdeg, (F(-9, 2), F(-7, 2))))
      == eval_widthk_depth1(Gdeg, (F(-9, 2), F(-7, 2)))
      == (F(0), F(0)))

# ============ SQ: rational 2x2 square-root characterization ================

log("== SQ: rational 2x2 square-root test (fresh impl vs smoke impl) ==")


def is_ratsq(x):
    if x < 0:
        return False
    return isqrt(x.numerator) ** 2 == x.numerator and \
        isqrt(x.denominator) ** 2 == x.denominator


def ratsqrt(x):
    """exact rational square root of the nonneg rational square x, else None"""
    if not is_ratsq(x):
        return None
    return F(isqrt(x.numerator), isqrt(x.denominator))


def my_sqrt2x2(M):
    """Fresh implementation of MY centralizer derivation.  Returns
    (bool, X) with X a rational square root when possible."""
    ((a, b), (c, d)) = M
    t, dt = a + d, a * d - b * c
    if a == 0 and b == 0 and c == 0 and d == 0:
        return True, [[F(0), F(0)], [F(0), F(0)]]
    if b == 0 and c == 0 and a == d:  # scalar lambda I, derogatory
        return True, [[F(0), a], [F(1), F(0)]]
    if dt == 0:
        if t == 0:
            return False, None  # nilpotent non-scalar
        x = ratsqrt(F(1) / t)
        if x is None:
            return False, None
        y = F(0)
        X = [[x * a + y, x * b], [x * c, x * d + y]]
        return True, X
    if not is_ratsq(dt):
        return False, None
    s = ratsqrt(dt)
    for sg in (1, -1):
        ss = s * sg
        den = t + 2 * ss
        if den == 0:
            continue
        x = ratsqrt(F(1) / den)
        if x is not None:
            y = x * ss
            X = [[x * a + y, x * b], [x * c, x * d + y]]
            return True, X
    return False, None


def smoke_sqrt2x2(M22):
    """Transcription of the smoke's implementation (cross-check only)."""
    ((a, b), (c, d)) = M22
    t, dt = a + d, a * d - b * c
    if a == 0 and b == 0 and c == 0 and d == 0:
        return True, "zero"
    if b == 0 and c == 0 and a == d:
        return True, "scalar"
    if not is_ratsq(dt) and dt != 0:
        return False, "det not a rational square"
    if dt == 0:
        if t == 0:
            return False, "nilpotent non-scalar"
        if is_ratsq(1 / t):
            return True, "det=0 1/trace square"
        return False, "det=0 1/trace not square"
    sn, sd = isqrt(dt.numerator), isqrt(dt.denominator)
    if sn * sn != dt.numerator or sd * sd != dt.denominator:
        return False, "det not a square (defensive)"
    for sg in (1, -1):
        s2 = F(sn, sd) * sg
        denom = t + 2 * s2
        if denom != 0 and is_ratsq(1 / denom):
            return True, "non-derogatory"
    return False, "non-derogatory no"


cases = [
    ([[F(0), F(0)], [F(0), F(0)]], True),
    ([[F(2), F(0)], [F(0), F(2)]], True),
    ([[F(-1), F(0)], [F(0), F(-1)]], True),
    ([[F(2), F(0)], [F(0), F(8)]], False),
    ([[F(2), F(1)], [F(1), F(1)]], True),
    ([[F(0), F(1)], [F(0), F(0)]], False),
    ([[F(0), F(2)], [F(1), F(0)]], False),
    ([[F(1), F(0)], [F(0), F(4)]], True),
]
for M, want in cases:
    got, X = my_sqrt2x2(M)
    ok = (got == want)
    if got and X is not None:
        ok = ok and mm(X, X) == M
    g2 = smoke_sqrt2x2(M)[0]
    check("SQ case %s -> %s (mine==smoke: %s)" % (matstr(M), want, g2 == got),
          ok and g2 == got)
agree = 0
tot = 0
pos = 0
rnd3 = _rnd.Random(99887766)
for _ in range(5000):
    M = [[F(rnd3.randint(-6, 6)), F(rnd3.randint(-6, 6))],
         [F(rnd3.randint(-6, 6)), F(rnd3.randint(-6, 6))]]
    m1, X = my_sqrt2x2(M)
    m2 = smoke_sqrt2x2(M)[0]
    tot += 1
    if m1 == m2:
        agree += 1
    if m1 and X is not None and mm(X, X) != M:
        check("SQ constructed root squares", False)
        pos = -10 ** 9
    elif m1:
        pos += 1
check("SQ mine==smoke on %d random matrices (%d agree)" % (tot, agree),
      agree == tot)
log("  positive verdicts with roots constructed and squared: %d" % pos)

# ================================================================== summary =

log("== summary ==")
log("checks PASS: %d ; FAIL: %d" % (CHECKS[0], CHECKS[1]))
log("total wall time: %.2f s" % (time.time() - T0))
with open(os.path.join(HERE, "l84_independent_checks_log.txt"), "w") as f:
    f.write("\n".join(LOG) + "\n")
print("DONE" if CHECKS[1] == 0 else "FAILED")
sys.exit(0 if CHECKS[1] == 0 else 1)
