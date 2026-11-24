#!/usr/bin/env python3
# M007 SIDE-FREE PROBE 37 -- REGISTERED (the (lambda36) unit:
# THE CONE SLOPE LAW, the dim-free unified root law + the
# ROW-RIDING DISCOVERY).  Design draft:
# math/notes/M007-probe37-design-draft.md (commit 03f055c); second
# hand: math/e55_check.py 427/427 (commit 854f791, the E55 TENTH
# silent death -> the main-agent fallback).  This registration
# re-verifies the draft's predictions through the standing engine
# (det/solve/verts3/s_cand/s_k4, the probe-35/36 pattern), with the
# cone-law machinery (Z0, the first-order cones C+-(p), the
# zero-branch bindrate) implemented for the first time as the
# REGISTERED machinery.  Exact Fractions ONLY; no numpy, no floats,
# no randomness; CPU-first (Apple M1); single process.
#
# PRE-REGISTERED PREDICTIONS (BEFORE run-1; the draft is the
# authority, section numbers cited):
#
# (P37-1) THE Z0 + CONE CENSUS (draft section 0(A)/section 4):
#   per family: dim L == the registered value (F3a 2, F3b 2, F3c 1,
#   D11 2, D12 2, D13 2, D14 1, D14w 1, P3 1, C3 1, D15 2), via
#   d+1 affinely independent Z0 points; the zero-branch census at
#   the witness (the riding families branch A alone; F3c/P3/C3 both;
#   D15's witness is B-ZERO-ONLY -- the strictness locus); the
#   sampled bindrate sup/inf over (p in Z0-samples, v in the
#   7^3 rational grid filtered by cone membership + the witnesses)
#   == the draft's (S+, S-) constants.
# (P37-2) THE EXACT FORCING (draft section 0(B)): the pushed path
#   p+tv feasible at the same-sign grid t for every witness; the
#   branch-expansion identity min along == min over branches of
#   sigmaX0(p) + t*rate_X + t^2*gX; the D15 retreat-cancellation
#   sigmaB1(p) + r1 == 0 on the piece.
# (P37-3) THE SLOPE-LAW CORROBORATION (draft section 4): the
#   eleven root tables via the candidate machinery (the frozen
#   registered tables verbatim; the three NEW: D14 (3/2, 3/4, 0,
#   1/4, 1/2), D14w (5/4, 5/8, 0, 1/4, 1/2), D15 (1/4, 1/16, 0,
#   1/16, 1/4)); VR-1 == the independent R^4 K_t enumeration on
#   the NEW families; the (lambda35)-reduction piece grids on the
#   box-facet families + the F3c boundary note.
# (P37-4) THE NEW-SPECIMEN LAWS (draft sections 0(G)/3): the
#   closed forms (D14 s+ = t, s- = -3t; D14w s+ = t, s- = -(5/2)t;
#   D15 s = t^2), the D14w infeasibility faces (the 3t/2 candidate
#   violates the box wall x1 <= 2; (2,2,-2) violates the moving cap
#   down side), the wedge-edge attainer (A == -5t/2, B == 2-t/2 >
#   0), the D15 attainer + vertex bound == t^2, the lumped-form
#   demo (the pass-1-2 shorthand at D15's B-zero-only point gives
#   10 vs the true zero-branch bindrate 0), the D15 locus.
# (P37-5) THE CENSUS + SCOPE COMPOSITES: the per-side trichotomy
#   verdicts (up cls(S+), down the MIRROR cls(-S-)); the
#   (beta)-census (quiet-both positive = {P3, C3, D15}; the
#   s <= 0-near quiet = {D11, D12, F3c}); the scope faces (D12's
#   finite-distance death; the S=0 second-order t^2 remnant triple
#   F3b/D15/P3; the F3c matched exact zero).
#
# STATIC COUNT AUDIT (recomputed from the code structure BEFORE
# run-1):
#   P37-1: 11 (dim composites) + 11 (branch census) + 22 (bindrate
#          sup/inf composites)                     = 44
#   P37-2: 22 (feasibility composites) + 22 (identity composites)
#          + 1 (cancellation composite)             = 45
#   P37-3: 55 (tables) + 15 (K4) + 6 (reduction)    = 76
#   P37-4: 12 (closed forms) + 3 (D14w) + 3 (D15) + 1 (locus) = 19
#   P37-5: 22 (verdicts) + 1 (beta-census) + 3 (scope) = 26
#   TOTAL                                          = 210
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
    """Exact rank of a list of 3-vectors (Gaussian elimination)."""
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


# ---------- families (the frozen registrations + the draft's NEW) ----------
FAMS = {
    "F3a": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),),
        table=(F(1), F(3, 4), Z[0], F(1, 4), F(1, 2)),
        closed=lambda t: t if t > 0 else min(-3 * t, ONE),
        S=(ONE, F(-3)), dim=2, branches=("A",),
        zpts=((F(2), F(1, 2), F(-2)), (F(2), F(1, 2), F(2)),
              (F(2), ONE, Z[0])),
        wup=((F(2), F(1, 2), F(2)), Z),
        wdn=((F(2), F(1, 2), F(-2)), Z),
        verdict=("FIRES", "FIRES"), beta="EXCLUDED"),
    "F3b": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),
              ((F(1), Z[0], Z[0], F(-1)), F(1))),
        table=(F(1), F(3, 4), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t if t > 0 else min(-3 * t, ONE),
        S=(Z[0], F(-3)), dim=2, branches=("A",),
        zpts=((F(2), F(1, 2), F(-2)), (F(2), F(1, 2), ONE),
              (F(2), ONE, Z[0])),
        wup=((F(2), F(1, 2), ONE), Z),
        wdn=((F(2), F(1, 2), F(-2)), Z),
        verdict=("QUIET", "FIRES"), beta="EXCLUDED"),
    "F3c": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(F(-1), Z[0], Z[0], ONE), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),
              ((F(1), Z[0], Z[0], F(-1)), F(1))),
        table=(Z[0],) * 5,
        closed=lambda t: Z[0],
        S=(Z[0], Z[0]), dim=1, branches=("A", "B"),
        zpts=((F(2), F(-1), ONE), (F(2), Z[0], ONE)),
        wup=((F(2), Z[0], ONE), (Z[0], Z[0], ONE)),
        wdn=((F(2), Z[0], ONE), (Z[0], Z[0], ONE)),
        verdict=("QUIET", "QUIET"), beta="QUIET_LE0"),
    "D11": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-2), ONE, Z[0], Z[0]),
        B0=(Z[0], Z[0], Z[0], ONE), B1=(Z[0], Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(8), Z[0], F(-1), F(-4)), F(1)),),
        table=(Z[0],) * 5,
        closed=lambda t: Z[0],
        S=(Z[0], Z[0]), dim=2, branches=("A",),
        zpts=((F(2), F(-2), Z[0]), (F(2), F(2), F(3, 2)),
              (F(2), F(-2), F(2))),
        wup=((F(2), F(2), F(3, 2)), Z),
        wdn=((F(2), F(2), F(3, 2)), (Z[0], Z[0], F(1, 4))),
        verdict=("QUIET", "QUIET"), beta="QUIET_LE0"),
    "D12": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-2), ONE, Z[0], Z[0]),
        B0=(Z[0], Z[0], Z[0], ONE), B1=(F(-5), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(8), Z[0], F(-1), F(-4)), F(1)),),
        table=(Z[0], Z[0], Z[0], Z[0], F(-1, 2)),
        closed=lambda t: min(Z[0], F(2) - 5 * t),
        S=(Z[0], Z[0]), dim=2, branches=("A",),
        zpts=((F(2), F(-2), Z[0]), (F(2), F(2), F(3, 2)),
              (F(2), F(-2), F(2))),
        wup=((F(2), F(2), F(3, 2)), Z),
        wdn=((F(2), F(2), F(3, 2)), (Z[0], Z[0], F(1, 4))),
        verdict=("QUIET", "QUIET"), beta="QUIET_LE0"),
    "D13": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-3), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),),
        table=(F(1), F(1), Z[0], F(-1, 4), F(-1, 2)),
        closed=lambda t: -t if t > 0 else min(-5 * t, ONE),
        S=(F(-1), F(-5)), dim=2, branches=("A",),
        zpts=((F(2), F(1, 2), F(-2)), (F(2), F(1, 2), F(2)),
              (F(2), ONE, Z[0])),
        wup=((F(2), F(1, 2), F(2)), Z),
        wdn=((F(2), F(1, 2), F(-2)), Z),
        verdict=("DIES", "FIRES"), beta="EXCLUDED"),
    "D14": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(4), F(-1), F(-1), Z[0]), F(0)),
              ((Z[0], F(-1), ONE, Z[0]), F(0))),
        table=(F(3, 2), F(3, 4), Z[0], F(1, 4), F(1, 2)),
        closed=lambda t: t if t > 0 else -3 * t,
        S=(ONE, F(-3)), dim=1, branches=("A",),
        zpts=((F(2), F(2), F(-2)), (F(2), F(2), F(2))),
        wup=((F(2), F(2), F(2)), Z),
        wdn=((F(2), F(2), F(-2)), Z),
        verdict=("FIRES", "FIRES"), beta="EXCLUDED"),
    "D14w": dict(
        A0=(F(-2), ONE, Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], ONE),
        B0=(Z[0], Z[0], ONE, Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=ONE, sb=ONE,
        rows=(((F(4), F(-1), F(-1), Z[0]), F(1)),
              ((Z[0], F(-1), ONE, Z[0]), F(0))),
        table=(F(5, 4), F(5, 8), Z[0], F(1, 4), F(1, 2)),
        closed=lambda t: t if t > 0 else -5 * t / 2,
        S=(ONE, F(-5, 2)), dim=1, branches=("A",),
        zpts=((F(2), F(2), F(-2)), (F(2), F(2), F(2))),
        wup=((F(2), F(2), F(2)), Z),
        wdn=((F(2), F(2), F(-2)), (F(1, 2), F(1, 2), Z[0])),
        verdict=("FIRES", "FIRES"), beta="EXCLUDED"),
    "P3": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-1), F(-1), Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),
              ((Z[0], Z[0], Z[0], ONE), F(-1))),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t,
        S=(Z[0], Z[0]), dim=1, branches=("A", "B"),
        zpts=((Z[0], F(-2), Z[0]), (Z[0], F(2), Z[0])),
        wup=((Z[0], Z[0], Z[0]), (ONE, Z[0], ONE)),
        wdn=((Z[0], Z[0], Z[0]), (ONE, Z[0], ONE)),
        verdict=("QUIET", "QUIET"), beta="REAL"),
    "C3": dict(
        A0=(Z[0], Z[0], Z[0], ONE), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], ONE, Z[0], Z[0]), B1=(F(-1), F(-1), ONE, Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], ONE, Z[0], Z[0]), F(-1)),
              ((Z[0], Z[0], Z[0], ONE), F(-1)),
              ((Z[0], Z[0], ONE, Z[0]), F(0))),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t,
        S=(Z[0], Z[0]), dim=1, branches=("A", "B"),
        zpts=((Z[0], Z[0], Z[0]), (Z[0], F(2), Z[0])),
        wup=((Z[0], Z[0], Z[0]), (ONE, Z[0], ONE)),
        wdn=((Z[0], Z[0], Z[0]), (ONE, Z[0], ONE)),
        verdict=("QUIET", "QUIET"), beta="REAL"),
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
        verdict=("QUIET", "QUIET"), beta="REAL"),
}
FAMNAMES = ("F3a", "F3b", "F3c", "D11", "D12", "D13",
            "D14", "D14w", "P3", "C3", "D15")
NEW3 = ("D14", "D14w", "D15")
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


# ---------- the cone-law machinery (the REGISTERED core) ----------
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


def lumped(name, p, v, side):
    rs = [rate_X(name, X, p, v) for X in ("A", "B")]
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


def expand_min(name, p, v, t):
    return min(sX0(name, "A", p) + t * rate_X(name, "A", p, v)
               + t * t * g_X(name, "A", v),
               sX0(name, "B", p) + t * rate_X(name, "B", p, v)
               + t * t * g_X(name, "B", v))


VGRID = tuple((F(a), F(b), F(c))
              for a in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2)
              for b in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2)
              for c in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2))


def sampled_bindrange(name, side):
    """sup/inf of bind over the Z0 samples x the cone-filtered v-grid
    + the witness -- the witness included so == S is attainable."""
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


EXPECTED_TOTAL = 44 + 45 + 76 + 19 + 26


def main():
    # ---- P37-1: the Z0 + cone census (44)
    print("--- P37-1: the Z0 + cone census")
    for name in FAMNAMES:
        fam = FAMS[name]
        ok = all(feas(name, Z[0], p)
                 and min(sX0(name, "A", p), sX0(name, "B", p)) == 0
                 for p in fam["zpts"])
        diffs = [tuple(fam["zpts"][i + 1][k] - fam["zpts"][0][k]
                       for k in range(3))
                 for i in range(fam["dim"])]
        check("P37-1 %s dim L == %d (Z0 pts + rank)"
              % (name, fam["dim"]),
              (ok, rank3(diffs)), (True, fam["dim"]))
    for name in FAMNAMES:
        p, v = FAMS[name]["wup"]
        check("P37-1 %s zero-branch census (up witness)"
              % name, tuple(zero_branches(name, p)),
              FAMS[name]["branches"])
    for name in FAMNAMES:
        for side, sidx in (("up", 0), ("dn", 1)):
            hi, lo = sampled_bindrange(name, side)
            want = FAMS[name]["S"][sidx]
            check("P37-1 %s %s sampled bindrate sup/inf == S"
                  % (name, side),
                  (hi if side == "up" else lo), want)

    # ---- P37-2: the exact forcing (45)
    print("--- P37-2: the exact forcing")
    for name in FAMNAMES:
        for side, key, grid in (("up", "wup", TS_UP),
                                ("dn", "wdn", TS_DN)):
            p, v = FAMS[name][key]
            ok = all(feas(name, t, push(name, p, v, t)) for t in grid)
            check("P37-2 %s %s pushed path feasible (composite)"
                  % (name, side), ok, True)
    for name in FAMNAMES:
        for side, key, grid in (("up", "wup", (F(1, 4), F(1, 2))),
                                ("dn", "wdn", (F(-1, 4), F(-1, 2)))):
            p, v = FAMS[name][key]
            ok = all(min_along(name, p, v, t)
                     == expand_min(name, p, v, t) for t in grid)
            check("P37-2 %s %s expansion identity (composite)"
                  % (name, side), ok, True)
    ok = all(FAMS["D15"]["sb"] * ev(FAMS["D15"]["B1"], p) + F(-1) == 0
             for p in ((Z[0], F(-2), F(-1)), (Z[0], Z[0], F(-1)),
                       (F(0), F(2), Z[0])))
    check("P37-2 D15 retreat-cancellation composite", ok, True)

    # ---- P37-3: the slope-law corroboration (76)
    print("--- P37-3: the tables + VR-1 + the reduction")
    for name in FAMNAMES:
        for i, t in enumerate(TS):
            check("P37-3 table %s t=%s" % (name, t),
                  s_cand(name, t), FAMS[name]["table"][i])
    for name in NEW3:
        for t in TS:
            check("P37-3 VR-1 %s t=%s" % (name, t),
                  s_cand(name, t), s_k4(name, t))
    gridx2 = (F(1, 4), F(1, 2), F(3, 4), ONE)
    xs = (F(-2), F(-1), Z[0], F(1, 2), F(3, 4))
    xsf = (F(-2), F(2))
    a1 = lambda p: ev(FAMS["F3a"]["A1"], p)
    check("P37-3 reduction F3a piece grid == (1, -3)",
          (max(a1((F(2), x2, x3)) for x2 in gridx2 for x3 in xsf),
           min(a1((F(2), x2, x3)) for x2 in gridx2 for x3 in xsf)),
          (F(1), F(-3)))
    check("P37-3 reduction F3b piece grid == (open sup, -3)",
          (max(a1((F(2), x2, x3)) for x2 in gridx2 for x3 in xs),
           min(a1((F(2), x2, x3)) for x2 in gridx2 for x3 in xs)),
          (F(-1, 4), F(-3)))
    for name in ("D11", "D12"):
        vals = [ev(FAMS[name]["A1"], (F(2), x2, x3))
                for x2 in (F(-2), F(-1), Z[0], ONE)
                for x3 in (F(1, 4), F(1, 2), ONE, F(3, 2))]
        check("P37-3 reduction %s A1 == 0 on the piece" % name,
              (min(vals), max(vals)), (Z[0], Z[0]))
    a13 = lambda p: ev(FAMS["D13"]["A1"], p)
    check("P37-3 reduction D13 piece grid == (-1, -5)",
          (max(a13((F(2), x2, x3)) for x2 in gridx2 for x3 in xsf),
           min(a13((F(2), x2, x3)) for x2 in gridx2 for x3 in xsf)),
          (F(-1), F(-5)))
    check("P37-3 reduction F3c boundary: the B0>0 piece EMPTY",
          all(sX0("F3c", "B", p) == 0
              for p in FAMS["F3c"]["zpts"]), True)

    # ---- P37-4: the new-specimen laws (20)
    print("--- P37-4: the new-specimen laws")
    for name in NEW3:
        for t in TS:
            if t == 0:
                continue
            check("P37-4 %s closed form t=%s" % (name, t),
                  s_cand(name, t), FAMS[name]["closed"](t))
    ok = all(feas("D14w", t, (F(2) + t / 2, F(2) + t / 2, F(2))) is False
             for t in (F(1, 4), F(1, 2)))
    check("P37-4 D14w 3t/2 candidate infeasible (composite)", ok, True)
    ok = all(feas("D14w", t, (F(2), F(2), F(-2))) is False
             for t in (F(-1, 4), F(-1, 2)))
    check("P37-4 D14w (2,2,-2) infeasible down (composite)",
          ok, True)
    ok = all(feas("D14w", t, (F(2) + t / 2, F(2) + t / 2, F(-2)))
             and sA_sB("D14w", t,
                       (F(2) + t / 2, F(2) + t / 2, F(-2))) ==
             (-5 * t / 2, F(2) - t / 2)
             and F(2) - t / 2 > 0
             for t in (Z[0], F(-1, 4), F(-1, 2)))
    check("P37-4 D14w wedge-edge attainer composite", ok, True)
    ok = all(feas("D15", t, (t, Z[0], F(-2)))
             and min(sA_sB("D15", t, (t, Z[0], F(-2)))) == t * t
             for t in TS)
    check("P37-4 D15 attainer composite", ok, True)
    ok = True
    for t in TS:
        fam = FAMS["D15"]
        bc = tuple(fam["sb"] * (fam["B0"][i] + t * fam["B1"][i])
                   for i in range(4))
        ok = ok and max(ev(bc, x) for x in verts3("D15", t)) == t * t
    check("P37-4 D15 vertex bound == t^2 (composite)", ok, True)
    p, v = (Z[0], Z[0], F(-1)), (ONE, Z[0], F(-10))
    check("P37-4 D15 lumped-form demo (shorthand 10 != true 0)",
          (cone_ok("D15", p, v, "dn"),
           lumped("D15", p, v, "dn") > bind("D15", p, v, "dn"),
           bind("D15", p, v, "dn")),
          (True, True, Z[0]))
    ok = all(feas("D15", Z[0], q)
             and min(sX0("D15", "A", q), sX0("D15", "B", q)) == 0
             for q in ((Z[0], Z[0], F(-1)), (Z[0], F(2), F(-1)),
                       (Z[0], F(-2), F(-1)), (Z[0], Z[0], F(-1, 2))))
    check("P37-4 D15 locus composite (dim-2 slice + edge)", ok, True)

    # ---- P37-5: the census + scope composites (26)
    print("--- P37-5: the verdicts + the census + scope")
    def cls(s):
        return "FIRES" if s > 0 else ("QUIET" if s == 0 else "DIES")
    for name in FAMNAMES:
        sp, sm = FAMS[name]["S"]
        check("P37-5 %s up verdict" % name, cls(sp),
              FAMS[name]["verdict"][0])
        check("P37-5 %s down verdict (mirror)" % name, cls(-sm),
              FAMS[name]["verdict"][1])
    real = set(n for n in FAMNAMES if FAMS[n]["beta"] == "REAL")
    quiet_le0 = set(n for n in FAMNAMES if FAMS[n]["beta"] == "QUIET_LE0")
    check("P37-5 (beta)-census: REAL == {P3, C3, D15} (dim 1 + the "
          "row-riding dim 2) and s<=0-near quiet == {D11, D12, F3c}",
          (real, quiet_le0), ({"P3", "C3", "D15"}, {"D11", "D12", "F3c"}))
    check("P37-5 scope: D12 finite-distance death s(1/2) == min(0,2-5t)",
          s_cand("D12", F(1, 2)), min(Z[0], F(2) - 5 * F(1, 2)))
    check("P37-5 scope: the S=0 second-order t^2 remnant triple",
          (s_cand("F3b", F(1, 4)), s_cand("D15", F(1, 4)),
           s_cand("P3", F(1, 4))),
          (F(1, 16), F(1, 16), F(1, 16)))
    check("P37-5 scope: F3c matched exact zero at all five t",
          tuple(s_cand("F3c", t) for t in TS), (Z[0],) * 5)

    print("TOTALS: %d PASS / %d FAIL / count %d"
          % (NPASS[0], NFAIL[0], NCHECK[0]))
    assert NCHECK[0] == EXPECTED_TOTAL, (
        "count contract violated: %d != %d" % (NCHECK[0], EXPECTED_TOTAL))
    print("COUNT CONTRACT: %d == %d OK" % (NCHECK[0], EXPECTED_TOTAL))


if __name__ == "__main__":
    main()
