#!/usr/bin/env python3
# E56 FALLBACK (the SECOND HAND, main-agent) — exact-Fraction verification of
# the probe-38 design draft laws (math/notes/M007-probe38-design-draft.md).
# The E56 subagent launch (ses_e0dc0d159ffeaxHW3MqDcVsMnW) died silently
# (silent death #11); per the binding discipline (ONE launch per chunk, no
# retry) this main-agent fallback IS the second hand.
#
# Verified here (all exact Fractions; no floats; no randomness):
#  - the five row-riding tables + closed forms (D15 t^2; D16 t+t^2; D17 0;
#    D18 up 2t+t^2 / down -t^3/(1-2t); D19 -t^2)
#  - VR-1: s_cand == s_K4 for the four NEW families (20 checks)
#  - the classification constants: k=1; the sum forms; the piece sup/inf
#    == (S+, S-); mu and C0 for the quiet families; the Theorem-B form
#    identity sigmaB_t = (mu*t - k) * r_j(t) + C0 * t^2; the wall constancy
#  - the cone witnesses incl. the D18 edge-quiet grid (both-zero edge)
#  - the D18 balance mechanism (feasible, balanced, value, vertex-max <)
#
# STATIC COUNT CONTRACT (recomputed at code-write; audit again pre-run):
#   B1 tables+closed   5 fams * 5 t * 2 ck        = 50
#   B2 VR-1            4 new fams * 5 t * 1 ck    = 20
#   B3 D16 structure   5 t * 3 ck                 = 15
#   B4 D17 structure   5 t * 2 ck                 = 10
#   B5 D19 structure   5 t * 2 ck                 = 10
#   B6 D18 balance     2 t * 4 ck                 = 8
#   B7 k identity      5 fams * 3 pts             = 15
#   B8 sum form        5 fams * 3 pts             = 15
#   B9 piece sup/inf  5 fams * 2 ck               = 10
#   B10 mu/C0/closed   3 quiet fams * 3 ck        = 9
#   B11 plane zeros    3 quiet fams * 3 pts       = 9
#   B12 form identity  3 quiet * 5 y * 4 t        = 60
#   B13 wall constancy 3 quiet * 3 walls * 4 t    = 36
#   B14 witnesses      6 individual ck            = 6
#   B15 cone grid      5 fams * 2 ck              = 10
#   TOTAL                                        = 283
import sys
from fractions import Fraction as Fr
from itertools import combinations, product

N = 0
FAILS = []


def ck(name, cond):
    global N
    N += 1
    ok = bool(cond)
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name)


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    total = Fr(0)
    for j in range(n):
        a = M[0][j]
        if a == 0:
            continue
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        total += (Fr(1) if j % 2 == 0 else Fr(-1)) * a * det(minor)
    return total


def solve(A, b):
    n = len(A)
    D = det(A)
    if D == 0:
        return None
    out = []
    for i in range(n):
        M = [row[:] for row in A]
        for r in range(n):
            M[r][i] = b[r]
        out.append(det(M) / D)
    return tuple(out)


TS = [Fr(-1, 2), Fr(-1, 4), Fr(0), Fr(1, 4), Fr(1, 2)]
NZTS = [t for t in TS if t != 0]

# box planes as (coeffs, const): c.x + k >= 0
# x_i >= -2  <=>  x_i + 2 >= 0  (c = +e_i, k = +2)
# x_i <=  2  <=> -x_i + 2 >= 0  (c = -e_i, k = +2)
BOX = []
for i in range(3):
    e = [Fr(0), Fr(0), Fr(0)]
    e[i] = Fr(1)
    BOX.append(((e[0], e[1], e[2]), Fr(2)))
    em = [Fr(0), Fr(0), Fr(0)]
    em[i] = Fr(-1)
    BOX.append(((em[0], em[1], em[2]), Fr(2)))


def At(x, t):
    return (1 - t) * x[2] - t


def sigA(x, t):
    return -At(x, t)


FAM = {}
FAM['D15'] = dict(
    B=lambda x, t: (1 - t) * x[0] - t, r1=Fr(-1),
    S=(Fr(0), Fr(0)), closed=lambda t: t * t,
    table=[Fr(1, 4), Fr(1, 16), Fr(0), Fr(1, 16), Fr(1, 4)],
    sumf=lambda x: x[0], mu=Fr(1), C0=Fr(1))
FAM['D16'] = dict(
    B=lambda x, t: (1 - t) * x[0] - 2 * t, r1=Fr(-1),
    S=(Fr(1), Fr(1)), closed=lambda t: t + t * t,
    table=[Fr(-1, 4), Fr(-3, 16), Fr(0), Fr(5, 16), Fr(3, 4)],
    sumf=lambda x: x[0] + 1, mu=None, C0=None)
FAM['D17'] = dict(
    B=lambda x, t: x[0] - t, r1=Fr(-1),
    S=(Fr(0), Fr(0)), closed=lambda t: Fr(0),
    table=[Fr(0)] * 5, sumf=lambda x: Fr(0), mu=Fr(0), C0=Fr(0))
FAM['D18'] = dict(
    B=lambda x, t: (1 - t) * x[0] + t * x[2] - t, r1=Fr(-1),
    S=(Fr(2), Fr(0)),
    closed=lambda t: (2 * t + t * t) if t > 0 else (Fr(0) if t == 0 else -(t * t * t) / (1 - 2 * t)),
    table=[Fr(1, 16), Fr(1, 96), Fr(0), Fr(9, 16), Fr(5, 4)],
    sumf=lambda x: x[0] - x[2], mu=None, C0=None)
FAM['D19'] = dict(
    B=lambda x, t: (1 - t) * x[0] + t, r1=Fr(1),
    S=(Fr(0), Fr(0)), closed=lambda t: -(t * t),
    table=[Fr(-1, 4), Fr(-1, 16), Fr(0), Fr(-1, 16), Fr(-1, 4)],
    sumf=lambda x: x[0], mu=Fr(1), C0=Fr(-1))


def sigB(name, x, t):
    return -FAM[name]['B'](x, t)


def region_planes(name, t):
    # (coeffs, const, r1_plane): c.x + k >= 0; box planes have r1p = 0,
    # the translation row has r1p = r1 (k = t * r1).
    out = [(p[0], p[1], Fr(0)) for p in BOX]
    out.append(((Fr(1), Fr(0), Fr(0)), t * FAM[name]['r1'], FAM[name]['r1']))
    return out


def feas3(x, planes):
    return all(sum(pl[0][i] * x[i] for i in range(3)) + pl[1] >= 0 for pl in planes)


def form_of(f, t):
    z = (Fr(0), Fr(0), Fr(0))
    b = f(z, t)
    a = tuple(f(tuple(Fr(1) if j == i else Fr(0) for j in range(3)), t) - b for i in range(3))
    return a, b


def cand_machinery(name, t):
    planes = region_planes(name, t)
    aA, bA = form_of(sigA, t)
    aB, bB = form_of(lambda x, tt: sigB(name, x, tt), t)
    verts = set()
    for trip in combinations(range(len(planes)), 3):
        A = [list(planes[i][0]) for i in trip]
        b = [-planes[i][1] for i in trip]
        x = solve(A, b)
        if x is None:
            continue
        if feas3(x, planes):
            verts.add(x)
    bp = (tuple(aA[i] - aB[i] for i in range(3)), bA - bB)
    bals = set()
    for pair in combinations(range(len(planes)), 2):
        pl = [planes[pair[0]], planes[pair[1]], bp]
        A = [list(p[0]) for p in pl]
        b = [-p[1] for p in pl]
        x = solve(A, b)
        if x is None:
            continue
        if feas3(x, planes):
            bals.add(x)
    vals = [min(sigA(x, t), sigB(name, x, t)) for x in verts | bals]
    vvals = [min(sigA(x, t), sigB(name, x, t)) for x in verts]
    return max(vals), max(vvals)


def s_K4(name, t):
    planes = region_planes(name, t)
    aA, bA = form_of(sigA, t)
    aB, bB = form_of(lambda x, tt: sigB(name, x, tt), t)
    pl4 = [(p[0] + (Fr(0),), p[1]) for p in planes]
    pl4.append((aA + (Fr(-1),), bA))
    pl4.append((aB + (Fr(-1),), bB))
    best = None
    for quad in combinations(range(len(pl4)), 4):
        A = [list(pl4[i][0]) for i in quad]
        b = [-pl4[i][1] for i in quad]
        y = solve(A, b)
        if y is None:
            continue
        if all(sum(pl[0][i] * y[i] for i in range(4)) + pl[1] >= 0 for pl in pl4):
            w = y[3]
            if best is None or w > best:
                best = w
    assert best is not None
    return best


def sum_of(name, x):
    # the SUM of Theorem A: sigmaB^1(x) + k * r1 with k = 1,
    # sigmaB^1 extracted exactly via the t-affinity of sigmaB_t.
    return sigB(name, x, Fr(1)) - sigB(name, x, Fr(0)) + FAM[name]['r1']


def rateA(p, v):
    sa1 = sigA(p, Fr(1)) - sigA(p, Fr(0))
    g = [sigA(tuple(Fr(1) if j == i else Fr(0) for j in range(3)), Fr(0)) - sigA((Fr(0), Fr(0), Fr(0)), Fr(0)) for i in range(3)]
    return sa1 + sum(g[i] * v[i] for i in range(3))


def rateB(name, p, v):
    sb1 = sigB(name, p, Fr(1)) - sigB(name, p, Fr(0))
    g = [sigB(name, tuple(Fr(1) if j == i else Fr(0) for j in range(3)), Fr(0)) - sigB(name, (Fr(0), Fr(0), Fr(0)), Fr(0)) for i in range(3)]
    return sb1 + sum(g[i] * v[i] for i in range(3))


# ---------------- B1: tables + closed forms (all five families) -----------
for name in ['D15', 'D16', 'D17', 'D18', 'D19']:
    fam = FAM[name]
    for i, t in enumerate(TS):
        sc, sv = cand_machinery(name, t)
        ck("B1 closed %s t=%s" % (name, t), sc == fam['closed'](t))
        ck("B1 table  %s t=%s" % (name, t), sc == fam['table'][i])

# ---------------- B2: VR-1 (the four NEW families) ------------------------
for name in ['D16', 'D17', 'D18', 'D19']:
    for t in TS:
        sc, sv = cand_machinery(name, t)
        k4 = s_K4(name, t)
        ck("B2 VR1 %s t=%s" % (name, t), sc == k4)

# ---------------- B3: D16 structure ---------------------------------------
for t in TS:
    ck("B3 D16 coef %s" % t, (1 - t) > 0)
    ck("B3 D16 wallA %s" % t, sigA((t, Fr(0), Fr(-2)), t) == 2 - t)
    ck("B3 D16 wallA>=law %s" % t, (2 - t) >= t + t * t)

# ---------------- B4: D17 structure ---------------------------------------
for t in TS:
    ck("B4 D17 wallzero %s" % t, sigB('D17', (t, Fr(0), Fr(-2)), t) == 0)
    ck("B4 D17 interior %s" % t, sigB('D17', (Fr(2), Fr(0), Fr(-2)), t) < 0)

# ---------------- B5: D19 structure ---------------------------------------
for t in TS:
    ck("B5 D19 wallval %s" % t, sigB('D19', (-t, Fr(0), Fr(-2)), t) == -(t * t))
    ck("B5 D19 offwall %s" % t, sigB('D19', (1 - t, Fr(0), Fr(-2)), t) < -(t * t))

# ---------------- B6: D18 balance mechanism -------------------------------
for t in [Fr(-1, 2), Fr(-1, 4)]:
    x3 = t * (1 - t) / (1 - 2 * t)
    q = (t, Fr(0), x3)
    planes = region_planes('D18', t)
    ck("B6 D18 feasible t=%s" % t, feas3(q, planes))
    ck("B6 D18 balanced t=%s" % t, sigA(q, t) == sigB('D18', q, t))
    ck("B6 D18 value t=%s" % t, sigA(q, t) == -(t * t * t) / (1 - 2 * t))
    sc, sv = cand_machinery('D18', t)
    ck("B6 D18 vertexmax< t=%s" % t, sv < sigA(q, t))

# ---------------- B7: k identity (sigmaB^0 == -x1, i.e. k=1) -------------
PTS7 = [(Fr(1), Fr(-1), Fr(2)), (Fr(-2), Fr(0), Fr(1, 2)), (Fr(3), Fr(-1, 3), Fr(-3))]
for name in ['D15', 'D16', 'D17', 'D18', 'D19']:
    for x in PTS7:
        ck("B7 k %s" % name, sigB(name, x, Fr(0)) == -x[0])

# ---------------- B8: the SUM form (draft's claim vs computed) ------------
for name in ['D15', 'D16', 'D17', 'D18', 'D19']:
    for x in PTS7:
        ck("B8 sum %s" % name, sum_of(name, x) == FAM[name]['sumf'](x))

# ---------------- B9: piece sup/inf == (S+, S-) ---------------------------
PIECE = [(Fr(0), x2, x3) for x2 in [Fr(-2), Fr(0), Fr(2)] for x3 in [Fr(-2), Fr(-1), Fr(-1, 2), Fr(0)]]
for name in ['D15', 'D16', 'D17', 'D18', 'D19']:
    vals = [sum_of(name, x) for x in PIECE]
    ck("B9 sup %s" % name, max(vals) == FAM[name]['S'][0])
    ck("B9 inf %s" % name, min(vals) == FAM[name]['S'][1])

# ---------------- B10: mu / C0 / closed-link (quiet families) -------------
QUIET = ['D15', 'D17', 'D19']
for name in QUIET:
    fam = FAM[name]
    z = (Fr(0), Fr(0), Fr(0))
    e1 = (Fr(1), Fr(0), Fr(0))
    mu_c = sum_of(name, e1) - sum_of(name, z)
    ck("B10 mu %s" % name, mu_c == fam['mu'])
    ck("B10 C0 %s" % name, fam['C0'] == -(mu_c * fam['r1']))
    ck("B10 closed %s" % name, fam['closed'](Fr(1, 10)) == fam['C0'] * Fr(1, 100))

# ---------------- B11: sum == 0 on the wall plane (quiet) ----------------
PLANE_PTS = [(Fr(0), Fr(1), Fr(-1)), (Fr(0), Fr(-2), Fr(3)), (Fr(0), Fr(0), Fr(0))]
for name in QUIET:
    for x in PLANE_PTS:
        ck("B11 plane0 %s" % name, sum_of(name, x) == 0)

# ---------------- B12: Theorem-B form identity ---------------------------
YPTS = [(Fr(1), Fr(1), Fr(1)), (Fr(-1), Fr(2), Fr(0)), (Fr(1, 2), Fr(-1, 3), Fr(3)), (Fr(2), Fr(0), Fr(-2)), (Fr(-3, 2), Fr(1), Fr(1, 2))]
for name in QUIET:
    fam = FAM[name]
    mu, C0, r1 = fam['mu'], fam['C0'], fam['r1']
    for y in YPTS:
        for t in NZTS:
            rhs = (mu * t - 1) * (y[0] + t * r1) + C0 * t * t
            ck("B12 formid %s t=%s" % (name, t), sigB(name, y, t) == rhs)

# ---------------- B13: wall constancy (sigmaB_t == C0 t^2 on wall) -------
for name in QUIET:
    fam = FAM[name]
    for (x2, x3) in [(Fr(0), Fr(-2)), (Fr(1), Fr(0)), (Fr(-1), Fr(2))]:
        for t in NZTS:
            y = (-t * fam['r1'], x2, x3)
            ck("B13 wall %s t=%s" % (name, t), sigB(name, y, t) == fam['C0'] * t * t)

# ---------------- B14: single cone witnesses ------------------------------
ck("B14 D15 rate", rateB('D15', (Fr(0), Fr(0), Fr(-1)), (Fr(1), Fr(0), Fr(0))) == 0)
ck("B14 D16 rate", rateB('D16', (Fr(0), Fr(0), Fr(-1)), (Fr(1), Fr(0), Fr(0))) == 1)
ck("B14 D17 rate", rateB('D17', (Fr(0), Fr(0), Fr(-1)), (Fr(1), Fr(0), Fr(0))) == 0)
ck("B14 D19 rate", rateB('D19', (Fr(0), Fr(0), Fr(-1)), (Fr(-1), Fr(0), Fr(0))) == 0)
ck("B14 D18up rate", rateB('D18', (Fr(0), Fr(0), Fr(-2)), (Fr(1), Fr(0), Fr(0))) == 2)
VG = [tuple(v) for v in product([Fr(-2), Fr(-1), Fr(-1, 2), Fr(0), Fr(1, 2), Fr(1), Fr(2)], repeat=3)]
p0 = (Fr(0), Fr(0), Fr(0))
bd = [max(rateA(p0, v), rateB('D18', p0, v)) for v in VG if v[0] <= 1]
ck("B14 D18down edge inf", min(bd) == 0)

# ---------------- B15: cone grid sup/inf over the piece -------------------
for name in ['D15', 'D16', 'D17', 'D18', 'D19']:
    planes = region_planes(name, Fr(0))
    sups = []
    infs = []
    for p in PIECE:
        tight = [pl for pl in planes if sum(pl[0][i] * p[i] for i in range(3)) + pl[1] == 0]
        zeroA = (sigA(p, Fr(0)) == 0)
        zeroB = (sigB(name, p, Fr(0)) == 0)
        for v in VG:
            if all(sum(pl[0][i] * v[i] for i in range(3)) >= -pl[2] for pl in tight):
                rates = []
                if zeroA:
                    rates.append(rateA(p, v))
                if zeroB:
                    rates.append(rateB(name, p, v))
                sups.append(min(rates))
            if all(sum(pl[0][i] * v[i] for i in range(3)) <= -pl[2] for pl in tight):
                rates = []
                if zeroA:
                    rates.append(rateA(p, v))
                if zeroB:
                    rates.append(rateB(name, p, v))
                infs.append(max(rates))
    ck("B15 sup %s" % name, max(sups) == FAM[name]['S'][0])
    ck("B15 inf %s" % name, min(infs) == FAM[name]['S'][1])

# ---------------- count contract + totals --------------------------------
EXPECTED = (5 * 5 * 2) + (4 * 5) + (5 * 3) + (5 * 2) + (5 * 2) + (2 * 4) \
    + (5 * 3) + (5 * 3) + (5 * 2) + (3 * 3) + (3 * 3) + (3 * 5 * 4) \
    + (3 * 3 * 4) + 6 + (5 * 2)
print("TOTALS checks=%d fails=%d expected=%d" % (N, len(FAILS), EXPECTED))
assert N == EXPECTED, "count contract violated: %d != %d" % (N, EXPECTED)
if FAILS:
    sys.exit(1)
print("E56 FALLBACK ALL CLEAN")
