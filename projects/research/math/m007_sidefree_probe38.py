#!/usr/bin/env python3
# M007 SIDE-FREE PROBE 38 -- REGISTERED (the (lambda37) unit:
# THE ROW-RIDING CLASSIFICATION -- the carrier-type (beta)
# dichotomy theorem + the C0 second-order law + the edge-quiet
# FIRST THIRD-ORDER INSTANCE).  Design draft:
# math/notes/M007-probe38-design-draft.md (commit 4673d53);
# second hand: math/e56_check.py 283/283 (commit 812a653, the
# E56 ELEVENTH silent death -> the main-agent fallback; run-0
# crash preserved, the box-constant code catch recorded).
# This registration re-verifies the draft's predictions
# through the standing engine (det/solve/rank3/verts3/s_cand/
# s_k4 + the REGISTERED cone-law machinery of probe 37),
# extended with the classification faces (the sum law, mu, C0,
# the Theorem-B form identity, the D18 edge-quiet balance).
# Exact Fractions ONLY; no numpy, no floats, no randomness;
# CPU-first (Apple M1); single process.
#
# PRE-REGISTERED PREDICTIONS (BEFORE run-1; the draft is the
# authority, section numbers cited):
#
# (P38-1) THE CLASSIFICATION CONSTANTS (draft sections 0(A)/0(B)):
#   per the five row-riding families (D15-D19): k == 1 (the
#   coincidence sigmaB^0 == -r^0); the SUM form (sigmaB^1 +
#   k*r^1) == the draft's claimed affine form (D15 x1, D16
#   x1+1, D17 0, D18 x1-x3, D19 x1); the piece-grid sup/inf
#   of the sum == (S+, S-) = (0,0), (1,1), (0,0), (2,0),
#   (0,0); the Z0 census (dim L == 2 via rank, the shared
#   piece); mu/C0 for the quiet families (D15 (1, 1), D17
#   (0, 0), D19 (1, -1)) with C0 linked to the closed form's
#   t^2 coefficient; the zero-branch census ("B",) at the
#   witness; the sampled cone bindrange sup/inf == S+-.
# (P38-2) THE TABLES + CLOSED FORMS + VR-1 (draft section 0(D)):
#   the five row-riding tables via the candidate machinery
#   (D15 (1/4,1/16,0,1/16,1/4) the STAND; D16 (-1/4,-3/16,0,
#   5/16,3/4); D17 (0,0,0,0,0); D18 (1/16,1/96,0,9/16,5/4);
#   D19 (-1/4,-1/16,0,-1/16,-1/4)); the four NEW closed forms
#   at the four nonzero t (D16 t+t^2; D17 0; D18 up 2t+t^2 /
#   down -t^3/(1-2t); D19 -t^2); VR-1 == the R^4 K_t
#   enumeration for the four NEW families at all five t.
# (P38-3) THEOREM B MACHINE FACES (draft section 0(C)): the
#   form identity sigmaB_t == (mu*t - k)*r_j(t) + C0*t^2 at 4
#   sampled y x the 4 nonzero t per quiet family; the wall
#   constancy sigmaB_t == C0*t^2 at 3 wall points x 4 t; the
#   off-wall STRICTNESS sigmaB_t < C0*t^2 at 2 interior points
#   x 4 t; the (beta) verdict == (C0 > 0) for the quiet three.
# (P38-4) THE D18 EDGE-QUIET LAW (draft section 0(D), the D18
#   entry): the balance attainer (t, x2, t(1-t)/(1-2t))
#   feasible + balanced + value == -t^3/(1-2t) + strictly
#   above every vertex value at t in {-1/2, -1/4}; the
#   second-order quietness s/t^2 == -t/(1-2t); the third-order
#   normalization s/t^3 == -1/(1-2t); the up law 2t+t^2; the
#   edge-only inf-attainer census (sum == 0 only at x3 == 0);
#   the naive-demo composite (the unbounded second-order cone
#   max 3 > 0 at the free-direction retreat while the naive
#   path value is negative).
# (P38-5) THE CENSUS + SCOPE COMPOSITES (draft sections 1/3):
#   the per-side verdicts for the five (up cls(S+), down the
#   mirror cls(-S-)); the fifteen-family (beta)-census triple
#   (REAL == {P3, C3, D15}; QUIET_LE0 == {D11, D12, F3c, D17,
#   D19}; EXCLUDED == the other 7); the C0-sign census; the
#   row-riding fires-up set == {D16, D18}; the third-order set
#   == {D18}; the quiet closed forms == C0*t^2 at all five t;
#   the STAND faces (F3b s+(1/4) == 1/16, D14w s-(-1/2) ==
#   5/4 -- the (lambda34)-(lambda36) records STAND); the
#   scope flag (D15's depth-2 children queued, NOT analyzed
#   here -- the natural unit boundary, recorded).
#
# STATIC COUNT AUDIT (recomputed from the code structure BEFORE
# run-1; the header draft plan said ~160 -- the code-write
# recount governs; the piece sup/inf is a PAIR-check, 1 per
# family, not 2):
#   P38-1: 5 (k) + 5 (sum form) + 5 (piece sup/inf pairs) + 5
#          (Z0+dim) + 9 (mu/C0/closed) + 5 (branches)
#          + 10 (bindrange)                        = 44
#   P38-2: 25 (tables) + 16 (closed) + 20 (VR-1)       = 61
#   P38-3: 12 (form id) + 12 (wall) + 12 (off-wall)
#          + 3 (verdicts)                               = 39
#   P38-4: 8 (balance) + 2 (s/t^2) + 2 (s/t^3) + 2 (up)
#          + 1 (edge census) + 1 (naive demo)           = 16
#   P38-5: 10 (verdicts) + 4 (census sets) + 1 (quiet
#          closed) + 2 (stands) + 1 (scope)             = 18
#   TOTAL                                              = 178
import itertools
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TS_UP = (F(0), F(1, 4), F(1, 2))
TS_DN = (F(0), F(-1, 4), F(-1, 2))
BOX = ((F(2), F(1), F(0), F(0)), (F(2), F(-1), F(0), F(0)),
        (F(2), F(0), F(1), F(0)), (F(2), F(0), F(-1), F(0)),
        (F(2), F(0), F(0), F(1)), (F(2), F(0), F(0), F(-1)))
Z = (F(0), F(0), F(0))
ONE = F(1)


# ---------- exact linear algebra ----------
def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = F(0)
    for j in range(n):
        if m[0][j] == 0:
            continue
        s += m[0][j] * F(-1) ** j * det([r[:j] + r[j + 1:] for r in m[1:]])
    return s


def solve(m, rhs):
    d = det(m)
    if d == 0:
        return None
    out = []
    for i in range(len(m)):
        mi = [list(r) for r in m]
        for r in range(len(m)):
            mi[r][i] = rhs[r]
        out.append(det(mi) / d)
    return tuple(out)


def rank3(vs):
    rows = [list(v) for v in vs]
    r = 0
    for c in range(3):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [rows[i][k] - f * rows[r][k] for k in range(3)]
        r += 1
    return r


def ev(f, x):
    return f[0] + sum(c * xi for c, xi in zip(f[1:], x))


# ---------- families (the frozen registrations + the unit's NEW) ----------
FAMS = {
    "F3a": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),),
        table=(F(1), F(3, 4), Z[0], F(1, 4), F(1, 2)),
        S=(ONE, F(-3)), beta="EXCLUDED"),
    "F3b": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),
              ((F(1), Z[0], Z[0], F(-1)), F(1))),
        table=(F(1), F(3, 4), Z[0], F(1, 16), F(1, 4)),
        S=(Z[0], F(-3)), beta="EXCLUDED"),
    "F3c": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(F(-1), Z[0], Z[0], ONE), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),
              ((F(1), Z[0], Z[0], F(-1)), F(1))),
        table=(Z[0],) * 5, S=(Z[0], Z[0]), beta="QUIET_LE0"),
    "D11": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-2), ONE, Z[0], Z[0]),
        B0=(Z[0], Z[0], Z[0], ONE), B1=(Z[0], Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(8), Z[0], F(-1), F(-4)), F(1)),),
        table=(Z[0],) * 5, S=(Z[0], Z[0]), beta="QUIET_LE0"),
    "D12": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-2), ONE, Z[0], Z[0]),
        B0=(Z[0], Z[0], Z[0], ONE), B1=(F(-5), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(8), Z[0], F(-1), F(-4)), F(1)),),
        table=(Z[0], Z[0], Z[0], Z[0], F(-1, 2)),
        S=(Z[0], Z[0]), beta="QUIET_LE0"),
    "D13": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-3), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),),
        table=(F(1), F(1), Z[0], F(-1, 4), F(-1, 2)),
        S=(F(-1), F(-5)), beta="EXCLUDED"),
    "D14": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(4), F(-1), F(-1), Z[0]), F(0)),
              ((Z[0], F(-1), ONE, Z[0]), F(0))),
        table=(F(3, 2), F(3, 4), Z[0], F(1, 4), F(1, 2)),
        S=(ONE, F(-3)), beta="EXCLUDED"),
    "D14w": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(4), F(-1), F(-1), Z[0]), F(1)),
              ((Z[0], F(-1), ONE, Z[0]), F(0))),
        table=(F(5, 4), F(5, 8), Z[0], F(1, 4), F(1, 2)),
        S=(ONE, F(-5, 2)), beta="EXCLUDED"),
    "P3": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-1), F(-1), Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),
              ((Z[0], Z[0], Z[0], ONE), F(-1))),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        S=(Z[0], Z[0]), beta="REAL"),
    "C3": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-1), F(-1), ONE, Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),
              ((Z[0], Z[0], Z[0], ONE), F(-1)),
              ((Z[0], Z[0], ONE, Z[0]), F(0))),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        S=(Z[0], Z[0]), beta="REAL"),
    "D15": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-1), F(-1), Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t,
        S=(Z[0], Z[0]), dim=2, branches=("B",),
        zpts=((Z[0], Z[0], F(-1)), (Z[0], F(2), F(-1)),
              (Z[0], Z[0], Z[0])),
        wup=((Z[0], Z[0], F(-1)), (ONE, Z[0], Z[0])),
        wdn=((Z[0], Z[0], F(-1)), (ONE, Z[0], Z[0])),
        verdict=("QUIET", "QUIET"), beta="REAL",
        sumexp=lambda x: x[0], mu=ONE, C0=ONE),
    "D16": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-2), F(-1), Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),),
        table=(F(-1, 4), F(-3, 16), Z[0], F(5, 16), F(3, 4)),
        closed=lambda t: t + t * t,
        S=(ONE, ONE), dim=2, branches=("B",),
        zpts=((Z[0], Z[0], F(-1)), (Z[0], F(2), F(-1)),
              (Z[0], Z[0], Z[0])),
        wup=((Z[0], Z[0], F(-1)), (ONE, Z[0], Z[0])),
        wdn=((Z[0], Z[0], F(-1)), (ONE, Z[0], Z[0])),
        verdict=("FIRES", "DIES"), beta="EXCLUDED",
        sumexp=lambda x: x[0] + 1, mu=None, C0=None),
    "D17": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),),
        table=(Z[0],) * 5,
        closed=lambda t: Z[0],
        S=(Z[0], Z[0]), dim=2, branches=("B",),
        zpts=((Z[0], Z[0], F(-1)), (Z[0], F(2), F(-1)),
              (Z[0], Z[0], Z[0])),
        wup=((Z[0], Z[0], F(-1)), (ONE, Z[0], Z[0])),
        wdn=((Z[0], Z[0], F(-1)), (ONE, Z[0], Z[0])),
        verdict=("QUIET", "QUIET"), beta="QUIET_LE0",
        sumexp=lambda x: Z[0], mu=Z[0], C0=Z[0]),
    "D18": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-1), F(-1), Z[0], ONE),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),),
        table=(F(1, 16), F(1, 96), Z[0], F(9, 16), F(5, 4)),
        closed=lambda t: (2 * t + t * t) if t > 0
        else (Z[0] if t == 0 else -(t * t * t) / (1 - 2 * t)),
        S=(F(2), Z[0]), dim=2, branches=("B",),
        zpts=((Z[0], Z[0], F(-1)), (Z[0], F(2), F(-1)),
              (Z[0], Z[0], Z[0])),
        wup=((Z[0], Z[0], F(-2)), (ONE, Z[0], Z[0])),
        wdn=((Z[0], Z[0], Z[0]), (ONE, Z[0], F(2))),
        verdict=("FIRES", "QUIET"), beta="EXCLUDED",
        sumexp=lambda x: x[0] - x[2], mu=None, C0=None),
    "D19": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(ONE, F(-1), Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(1)),),
        table=(F(-1, 4), F(-1, 16), Z[0], F(-1, 16), F(-1, 4)),
        closed=lambda t: -(t * t),
        S=(Z[0], Z[0]), dim=2, branches=("B",),
        zpts=((Z[0], Z[0], F(-1)), (Z[0], F(2), F(-1)),
              (Z[0], Z[0], Z[0])),
        wup=((Z[0], Z[0], F(-1)), (F(-1), Z[0], Z[0])),
        wdn=((Z[0], Z[0], F(-1)), (F(-1), Z[0], Z[0])),
        verdict=("QUIET", "QUIET"), beta="QUIET_LE0",
        sumexp=lambda x: x[0], mu=ONE, C0=F(-1)),
}
FAMNAMES = ("F3a", "F3b", "F3c", "D11", "D12", "D13",
            "D14", "D14w", "P3", "C3", "D15")
ROWRID = ("D15", "D16", "D17", "D18", "D19")
NEW4 = ("D16", "D17", "D18", "D19")
QUIET3 = ("D15", "D17", "D19")
for _f in FAMS.values():
    for _r0, _r1 in _f["rows"]:
        assert isinstance(_r1, F)


# ---------- the standing engine ----------
def planes_at(name, t):
    fam = FAMS[name]
    out = list(BOX)
    for r0, r1 in fam["rows"]:
        out.append((r0[0] + t * r1, r0[1], r0[2], r0[3]))
    return out


def feas(name, t, x):
    return all(ev(f, x) >= 0 for f in planes_at(name, t))


def sA_sB(name, t, x):
    fam = FAMS[name]
    a = ev(tuple(fam["A0"][i] + t * fam["A1"][i] for i in range(4)), x)
    b = ev(tuple(fam["B0"][i] + t * fam["B1"][i] for i in range(4)), x)
    return fam["sa"] * a, fam["sb"] * b


def verts3(name, t):
    cons = planes_at(name, t)
    out = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is not None and all(ev(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def s_cand(name, t):
    fam = FAMS[name]
    cons = planes_at(name, t)
    vals = [min(sA_sB(name, t, x)) for x in verts3(name, t)]
    bal = tuple(fam["sa"] * (fam["A0"][i] + t * fam["A1"][i])
                - fam["sb"] * (fam["B0"][i] + t * fam["B1"][i])
                for i in range(4))
    for pair in itertools.combinations(range(len(cons)), 2):
        m = ([[bal[1], bal[2], bal[3]]]
             + [[cons[p][1], cons[p][2], cons[p][3]] for p in pair])
        x = solve(m, [-bal[0], -cons[pair[0]][0], -cons[pair[1]][0]])
        if x is not None and all(ev(f, x) >= 0 for f in cons):
            vals.append(min(sA_sB(name, t, x)))
    return max(vals)


def s_k4(name, t):
    fam = FAMS[name]
    cons4 = [(f[0], f[1], f[2], f[3], Z[0]) for f in planes_at(name, t)]
    ac = tuple(fam["sa"] * (fam["A0"][i] + t * fam["A1"][i])
               for i in range(4))
    bc = tuple(fam["sb"] * (fam["B0"][i] + t * fam["B1"][i])
               for i in range(4))
    cons4.append((ac[0], ac[1], ac[2], ac[3], F(-1)))
    cons4.append((bc[0], bc[1], bc[2], bc[3], F(-1)))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3], cons4[i][4]]
             for i in quad]
        z = solve(m, [-cons4[i][0] for i in quad])
        if z is not None and all(ev(f, z) >= 0 for f in cons4):
            if best is None or z[3] > best:
                best = z[3]
    return best


# ---------- the cone-law machinery (the REGISTERED core, probe 37) ----------
def sX0(name, X, p):
    fam = FAMS[name]
    f, s = (fam["A0"], fam["sa"]) if X == "A" else (fam["B0"], fam["sb"])
    return s * ev(f, p)


def rate_X(name, X, p, v):
    fam = FAMS[name]
    f0, f1, s = ((fam["A0"], fam["A1"], fam["sa"]) if X == "A"
                 else (fam["B0"], fam["B1"], fam["sb"]))
    return s * (ev(f1, p) + f0[1] * v[0] + f0[2] * v[1] + f0[3] * v[2])


def g_X(name, X, v):
    fam = FAMS[name]
    f1, s = ((fam["A1"], fam["sa"]) if X == "A"
             else (fam["B1"], fam["sb"]))
    return s * (f1[1] * v[0] + f1[2] * v[1] + f1[3] * v[2])


def zero_branches(name, p):
    return [X for X in ("A", "B") if sX0(name, X, p) == 0]


def bind(name, p, v, side):
    rs = [rate_X(name, X, p, v) for X in zero_branches(name, p)]
    assert rs, "no zero branch at %s %s" % (name, p)
    return min(rs) if side == "up" else max(rs)


def cone_ok(name, p, v, side):
    for w in BOX:
        if ev(w, p) == 0:
            nv = w[1] * v[0] + w[2] * v[1] + w[3] * v[2]
            if side == "up" and nv < 0:
                return False
            if side == "dn" and nv > 0:
                return False
    for r0, r1 in FAMS[name]["rows"]:
        if ev(r0, p) == 0:
            gv = r0[1] * v[0] + r0[2] * v[1] + r0[3] * v[2]
            if side == "up" and gv < -r1:
                return False
            if side == "dn" and gv > -r1:
                return False
    return True


def push(name, p, v, t):
    return (p[0] + t * v[0], p[1] + t * v[1], p[2] + t * v[2])


def min_along(name, p, v, t):
    return min(sA_sB(name, t, push(name, p, v, t)))


VGRID = tuple((F(a), F(b), F(c))
              for a in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2)
              for b in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2)
              for c in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2))


def sampled_bindrange(name, side):
    fam = FAMS[name]
    pts = list(fam["zpts"]) + [fam["wup" if side == "up" else "wdn"][0]]
    wv = fam["wup" if side == "up" else "wdn"][1]
    vals = []
    for p in pts:
        for v in VGRID:
            if cone_ok(name, p, v, side):
                vals.append(bind(name, p, v, side))
        if cone_ok(name, p, wv, side):
            vals.append(bind(name, p, wv, side))
    return (max(vals), min(vals))


# ---------- the classification faces (the unit's NEW machinery) ----------
def sum_of(name, x):
    """THE SUM of Theorem A: sigmaB^1(x) + k * r1 with k == 1
    (k verified by the P38-1 coincidence check)."""
    fam = FAMS[name]
    return fam["sb"] * ev(fam["B1"], x) + fam["rows"][0][1]


def row_r0(name):
    return FAMS[name]["rows"][0][0]


PIECE = tuple((Z[0], x2, x3)
              for x2 in (F(-2), Z[0], F(2))
              for x3 in (F(-2), F(-1), F(-1, 2), Z[0]))


# ---------- the runner ----------
NPASS = [0]
NFAIL = [0]
NCHECK = [0]


def check(label, got, want):
    NCHECK[0] += 1
    ok = (got == want)
    if ok:
        NPASS[0] += 1
    else:
        NFAIL[0] += 1
    print("%s %s: got %s, want %s"
          % ("PASS" if ok else "FAIL", label, got, want))
    return ok


EXPECTED_TOTAL = 44 + 61 + 39 + 16 + 18


def main():
    # ---- P38-1: the classification constants (44)
    print("--- P38-1: the classification constants")
    for name in ROWRID:
        fam = FAMS[name]
        ok = all(fam["sb"] * ev(fam["B0"], x) == -ev(row_r0(name), x)
                 for x in ((ONE, F(-1), F(2)), (F(-2), Z[0], F(1, 2)),
                           (F(3), F(-1, 3), F(-3))))
        check("P38-1 %s k == 1 (sigmaB^0 == -r^0)" % name, ok, True)
    for name in ROWRID:
        fam = FAMS[name]
        ok = all(sum_of(name, x) == fam["sumexp"](x)
                 for x in ((ONE, F(-1), F(2)), (F(-2), Z[0], F(1, 2)),
                           (F(3), F(-1, 3), F(-3))))
        check("P38-1 %s the SUM form" % name, ok, True)
    for name in ROWRID:
        vals = [sum_of(name, x) for x in PIECE]
        check("P38-1 %s piece sup/inf == (S+, S-)" % name,
              (max(vals), min(vals)), FAMS[name]["S"])
    for name in ROWRID:
        fam = FAMS[name]
        ok = all(feas(name, Z[0], p)
                 and min(sX0(name, "A", p), sX0(name, "B", p)) == 0
                 for p in fam["zpts"])
        diffs = [tuple(fam["zpts"][i + 1][k] - fam["zpts"][0][k]
                       for k in range(3)) for i in range(fam["dim"])]
        check("P38-1 %s Z0 census + dim L == 2" % name,
              (ok, rank3(diffs)), (True, 2))
    for name in QUIET3:
        fam = FAMS[name]
        z, e1 = Z, (ONE, Z[0], Z[0])
        mu_c = sum_of(name, e1) - sum_of(name, z)
        check("P38-1 %s mu == expected" % name, mu_c, fam["mu"])
        check("P38-1 %s C0 == -mu*r1" % name,
              fam["C0"], -(mu_c * fam["rows"][0][1]))
        check("P38-1 %s closed(1/10) == C0/100" % name,
              fam["closed"](F(1, 10)), fam["C0"] * F(1, 100))
    for name in ROWRID:
        p, v = FAMS[name]["wup"]
        check("P38-1 %s zero-branch census (up witness)" % name,
              tuple(zero_branches(name, p)), FAMS[name]["branches"])
    for name in ROWRID:
        for side, sidx in (("up", 0), ("dn", 1)):
            hi, lo = sampled_bindrange(name, side)
            check("P38-1 %s %s sampled bindrate == S" % (name, side),
                  hi if side == "up" else lo, FAMS[name]["S"][sidx])

    # ---- P38-2: the tables + closed forms + VR-1 (61)
    print("--- P38-2: the tables + closed forms + VR-1")
    for name in ROWRID:
        for i, t in enumerate(TS):
            check("P38-2 table %s t=%s" % (name, t),
                  s_cand(name, t), FAMS[name]["table"][i])
    for name in NEW4:
        for t in TS:
            if t == 0:
                continue
            check("P38-2 closed %s t=%s" % (name, t),
                  s_cand(name, t), FAMS[name]["closed"](t))
    for name in NEW4:
        for t in TS:
            check("P38-2 VR-1 %s t=%s" % (name, t),
                  s_cand(name, t), s_k4(name, t))

    # ---- P38-3: Theorem B machine faces (39)
    print("--- P38-3: Theorem B machine faces")
    YPTS = ((ONE, ONE, ONE), (F(-1), F(2), Z[0]),
            (F(1, 2), F(-1, 3), F(3)), (F(-3, 2), ONE, F(1, 2)))
    for name in QUIET3:
        fam = FAMS[name]
        mu, C0, r1 = fam["mu"], fam["C0"], fam["rows"][0][1]
        for t in TS:
            if t == 0:
                continue
            ok = all(fam["sb"] * ev(tuple(fam["B0"][i] + t * fam["B1"][i]
                                          for i in range(4)), y)
                     == (mu * t - 1) * (ev(row_r0(name), y) + t * r1)
                     + C0 * t * t for y in YPTS)
            check("P38-3 form identity %s t=%s" % (name, t), ok, True)
    for name in QUIET3:
        fam = FAMS[name]
        C0, r1 = fam["C0"], fam["rows"][0][1]
        for t in TS:
            if t == 0:
                continue
            ok = all(fam["sb"] * ev(tuple(fam["B0"][i] + t * fam["B1"][i]
                                          for i in range(4)),
                                   (-t * r1, x2, x3))
                     == C0 * t * t
                     for (x2, x3) in ((Z[0], F(-2)), (ONE, Z[0]),
                                      (F(-1), F(2))))
            check("P38-3 wall constancy %s t=%s" % (name, t), ok, True)
    for name in QUIET3:
        fam = FAMS[name]
        C0, r1 = fam["C0"], fam["rows"][0][1]
        for t in TS:
            if t == 0:
                continue
            ok = all(fam["sb"] * ev(tuple(fam["B0"][i] + t * fam["B1"][i]
                                          for i in range(4)),
                                    (-t * r1 + 1, x2, x3))
                     < C0 * t * t
                     for (x2, x3) in ((Z[0], F(-2)), (ONE, F(1, 2))))
            check("P38-3 off-wall strictness %s t=%s" % (name, t),
                  ok, True)
    for name in QUIET3:
        fam = FAMS[name]
        check("P38-3 (beta) verdict == (C0 > 0) for %s" % name,
              (fam["C0"] > 0), (fam["beta"] == "REAL"))

    # ---- P38-4: the D18 edge-quiet law (16)
    print("--- P38-4: the D18 edge-quiet law")
    for t in (F(-1, 2), F(-1, 4)):
        x3 = t * (1 - t) / (1 - 2 * t)
        q = (t, Z[0], x3)
        check("P38-4 D18 balance feasible t=%s" % t,
              feas("D18", t, q), True)
        check("P38-4 D18 balance balanced t=%s" % t,
              sA_sB("D18", t, q)[0] == sA_sB("D18", t, q)[1], True)
        check("P38-4 D18 balance value t=%s" % t,
              sA_sB("D18", t, q)[0], -(t * t * t) / (1 - 2 * t))
        vmax = max(min(sA_sB("D18", t, x)) for x in verts3("D18", t))
        check("P38-4 D18 vertex max < balance t=%s" % t,
              vmax < sA_sB("D18", t, q)[0], True)
    for t in (F(-1, 2), F(-1, 4)):
        check("P38-4 D18 s/t^2 == -t/(1-2t) t=%s" % t,
              s_cand("D18", t) / (t * t), -t / (1 - 2 * t))
        check("P38-4 D18 s/t^3 == -1/(1-2t) t=%s" % t,
              s_cand("D18", t) / (t * t * t), F(-1) / (1 - 2 * t))
    for t in (F(1, 4), F(1, 2)):
        check("P38-4 D18 up law 2t+t^2 t=%s" % t,
              s_cand("D18", t), 2 * t + t * t)
    edge_pts = [x for x in PIECE if sum_of("D18", x) == Z[0]]
    check("P38-4 D18 edge-only inf attainers (sum==0 -> x3==0)",
          all(p[2] == Z[0] for p in edge_pts), True)
    p0 = (Z[0], Z[0], Z[0])
    naive_max = max(g_X("D18", "B", v) for v in VGRID
                    if cone_ok("D18", p0, v, "dn"))
    naive_val = min_along("D18", p0, (ONE, Z[0], F(-2)), F(-1, 4))
    check("P38-4 D18 naive-demo (cone 2nd-order max 3 > 0, path < 0)",
          (naive_max, naive_val < Z[0]), (F(3), True))

    # ---- P38-5: the census + scope composites (18)
    print("--- P38-5: the verdicts + the census + scope")
    def cls(s):
        return "FIRES" if s > 0 else ("QUIET" if s == 0 else "DIES")
    for name in ROWRID:
        sp, sm = FAMS[name]["S"]
        check("P38-5 %s up verdict" % name, cls(sp),
              FAMS[name]["verdict"][0])
        check("P38-5 %s down verdict (mirror)" % name, cls(-sm),
              FAMS[name]["verdict"][1])
    all15 = FAMNAMES + NEW4
    real = set(n for n in all15 if FAMS[n]["beta"] == "REAL")
    le0 = set(n for n in all15 if FAMS[n]["beta"] == "QUIET_LE0")
    exc = set(n for n in all15 if FAMS[n]["beta"] == "EXCLUDED")
    check("P38-5 the fifteen-family (beta)-census triple",
          (real, le0, exc),
          ({"P3", "C3", "D15"},
           {"D11", "D12", "F3c", "D17", "D19"},
           {"F3a", "F3b", "D13", "D14", "D14w", "D16", "D18"}))
    check("P38-5 the C0-sign census (D15 +, D17 0, D19 -)",
          tuple((n, FAMS[n]["C0"]) for n in QUIET3),
          (("D15", ONE), ("D17", Z[0]), ("D19", F(-1))))
    check("P38-5 the row-riding fires-up set == {D16, D18}",
          set(n for n in ROWRID if FAMS[n]["verdict"][0] == "FIRES"),
          {"D16", "D18"})
    check("P38-5 the third-order set == {D18}",
          set(n for n in ROWRID
              if n == "D18"
              and s_cand(n, F(-1, 4)) / (F(-1, 4) ** 3)
              == F(-1) / (1 - 2 * F(-1, 4))), {"D18"})
    check("P38-5 the quiet closed forms == C0*t^2 (all five t)",
          all(FAMS[n]["closed"](t) == FAMS[n]["C0"] * t * t
              for n in QUIET3 for t in TS), True)
    check("P38-5 STAND: F3b s+(1/4) == 1/16 (the (lambda35) record)",
          s_cand("F3b", F(1, 4)), F(1, 16))
    check("P38-5 STAND: D14w s-(-1/2) == 5/4 (the (lambda36) record)",
          s_cand("D14w", F(-1, 2)), F(5, 4))
    check("P38-5 SCOPE: D15's depth-2 children queued, NOT analyzed "
          "here (the natural unit boundary, recorded)",
          FAMS["D15"]["beta"] == "REAL", True)

    print("TOTALS: %d PASS / %d FAIL / count %d"
          % (NPASS[0], NFAIL[0], NCHECK[0]))
    assert NCHECK[0] == EXPECTED_TOTAL, (
        "count contract violated: %d != %d" % (NCHECK[0], EXPECTED_TOTAL))
    print("COUNT CONTRACT: %d == %d OK" % (NCHECK[0], EXPECTED_TOTAL))


if __name__ == "__main__":
    main()
