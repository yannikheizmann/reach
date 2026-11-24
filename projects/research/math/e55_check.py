#!/usr/bin/env python3
# E55 -- the SECOND-HAND verification of the probe-37 design draft
# (math/notes/M007-probe37-design-draft.md, the (lambda36) cone-slope-law
# unit).  The E55 subagent launch died SILENTLY (the TENTH: E45-E47,
# E49-E55; ses_e0dcb128affeonQm9fcyyvOKNX): no text, no files.  Per the
# binding discipline (one launch per chunk, no retry), this main-agent
# fallback IS the second hand: fresh code, exact Fractions ONLY (no
# numpy, no floats, no randomness), independent implementations.
#
# The frozen family forms are TRANSCRIBED from the registrations read
# before writing: F3a/F3b/F3c/D11/D12 from m007_sidefree_probe35.py
# (D11: A=(1+t)(x1-2), B=x3; D12: B=x3-5t -- NOT the x2-t memory, the
# read caught it), D13 from m007_sidefree_probe36.py, P3/C3 from the
# frozen probe-16 definitions in M007-wall-taxonomy.md (lambda13)(b1).
# D14/D14w/D15 are the draft's NEW specimens (transcribed from the
# draft's own sections).
#
# PRE-RUN PREDICTIONS (registered before run-1):
#  - E55-A: the eleven root tables s_cand(TS) == the draft's matrix,
#    including the three NEW families D14 (3/2,3/4,0,1/4,1/2),
#    D14w (5/4,5/8,0,1/4,1/2), D15 (1/4,1/16,0,1/16,1/4).
#  - E55-C: the closed forms: F3a s+=t, s-=min(-3t,1); F3b s+=t^2;
#    D12 s=min(0,2-5t); D13 s+=-t, s-=min(-5t,1); D14 s+=t, s-=-3t;
#    D14w s+=t, s-=-(5/2)t; P3/C3/D15 s=t^2; F3c/D11 s==0.
#  - E55-B: VR-1 s_cand == the independent R^4 K_t-vertex enumeration
#    s_k4 for D14/D14w/D15 at all five t (15/15).
#  - E55-D: every cone witness has p in Z0, v in C+-(p), and
#    bindrate == the draft's (S+,S-) constants: F3a (1,-3), F3b (0,-3),
#    F3c (0,0), D11 (0,0), D12 (0,0), D13 (-1,-5), D14 (1,-3),
#    D14w (1,-5/2), P3 (0,0), C3 (0,0), D15 (0,0).
#  - E55-E1: the pushed path p+tv is EXACTLY feasible in M'_t at the
#    same-sign grid t (all-affine forcing, no o(t) adjustment).
#  - E55-E2: min along the path == min over branches of the exact
#    quadratic expansion sigmaX0(p) + t*rate_X + t^2*gX (the
#    first-order extraction is exact).
#  - E55-E3: at aux t = +-1/16, +-1/32: min - t*bind == t^2*gA or
#    t^2*gB (the first-order dominance; no positive-branch dip on the
#    aux grid -- c >= 1/2 > spread*|t|).
#  - E55-F: the specimen specifics, incl. the D15 retreat-cancellation
#    sigmaB1(p) + r1 == 0 on the piece, the D15 lumped-form demo (the
#    pass-1-2 shorthand max(rate_A,rate_B) at the B-zero-only point
#    gives 10 vs the true zero-branch bindrate 0), the D14w
#    infeasibility faces, and the (lambda35)-reduction piece grids.
#  - E55-G: the per-side trichotomy verdicts cls(S+)/cls(-S-).
#
# STATIC COUNT AUDIT (recomputed from the code structure BEFORE run-1):
#   A: 11 families x 5 t                         = 55
#   C: 11 x 4 (nonzero t)                         = 44
#   B: 3 new families x 5 t                       = 15
#   D: 11 x 2 sides x 3 subchecks                 = 66
#   E1: 11 x 2 x 3 (t in {0, +-1/4, +-1/2})       = 66
#   E2: 11 x 2 x 2 (same-sign nonzero TS t)       = 44
#   E3: 11 x 2 x 2 (aux t)                        = 44
#   F: 3 + 4 + 4 + 10 + 5 + 4 + 11 + 20 + 2 + 8  = 71
#   G: 11 x 2                                     = 22
#   TOTAL                                         = 427
#
# RUN-1 RECORD (2026-11-19): 427 PASS / 0 FAIL, but the count-contract
# assert tripped at the very end: the pre-run static audit
# miscounted the F10 face (the D11/D12 A1-grid checks are ONE tuple
# check each, not two -- F10 = 8, F = 71, TOTAL = 427, not 429).
# An AUDIT ARITHMETIC slip only: every executed check passed; the
# code and the faces are unchanged.  Dated correction 2026-11-19;
# run-1 preserved verbatim in e55_check-output-run1.txt.  (Pre-run
# static read also caught TWO code bugs BEFORE run-1: the s_cand
# balance-matrix literal (a SyntaxError) and the F9 sigma-sign
# error -- code catches, not design catches.)
import itertools
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TS_UP = (F(0), F(1, 4), F(1, 2))
TS_DN = (F(0), F(-1, 4), F(-1, 2))
AUX_UP = (F(1, 16), F(1, 32))
AUX_DN = (F(-1, 16), F(-1, 32))

BOX = ((F(2), F(1), F(0), F(0)), (F(2), F(-1), F(0), F(0)),
        (F(2), F(0), F(1), F(0)), (F(2), F(0), F(-1), F(0)),
        (F(2), F(0), F(0), F(1)), (F(2), F(0), F(0), F(-1)))

Z = (F(0), F(0), F(0))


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


def ev(f, x):
    """f = (const, c1..ck), x a k-tuple -> const + sum ci*xi."""
    return f[0] + sum(c * xi for c, xi in zip(f[1:], x))


def evd(f, z):
    """4-dim variant for (x, w)."""
    return ev(f, z)


# ---------- families ----------
def _rows_d14(t):
    # x1+x2 <= 4 + kappa*t  (kappa=0),  x2 >= x1
    return (((F(4), F(-1), F(-1), F(0)), F(0)),
            ((F(0), F(-1), F(1), F(0)), F(0)))


def _rows_d14w(t):
    return (((F(4), F(-1), F(-1), F(0)), F(1)),
            ((F(0), F(-1), F(1), F(0)), F(0)))


FAMS = {
    "F3a": dict(  # A = x1+t(x3-1)-2, B = x2-t (probe 35 frozen)
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], F(1)),
        B0=(Z[0], Z[0], F(1), Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),),
        table=(F(1), F(3, 4), Z[0], F(1, 4), F(1, 2)),
        closed=lambda t: t if t > 0 else min(-3 * t, F(1)),
        S=(F(1), F(-3)),
        wup=((F(2), F(1, 2), F(2)), Z),
        wdn=((F(2), F(1, 2), F(-2)), Z),
        verdict=("FIRES", "FIRES")),
    "F3b": dict(  # + cap2 x3 <= 1+t (probe 35 frozen)
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], F(1)),
        B0=(Z[0], Z[0], F(1), Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),
              ((F(1), Z[0], Z[0], F(-1)), F(1))),
        table=(F(1), F(3, 4), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t if t > 0 else min(-3 * t, F(1)),
        S=(Z[0], F(-3)),
        wup=((F(2), F(1, 2), F(1)), Z),
        wdn=((F(2), F(1, 2), F(-2)), Z),
        verdict=("QUIET", "FIRES")),
    "F3c": dict(  # B = x3-1-t, matched cap2 (probe 35 frozen)
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], F(1)),
        B0=(F(-1), Z[0], Z[0], F(1)), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),
              ((F(1), Z[0], Z[0], F(-1)), F(1))),
        table=(Z[0],) * 5,
        closed=lambda t: Z[0],
        S=(Z[0], Z[0]),
        wup=((F(2), Z[0], F(1)), (Z[0], Z[0], F(1))),
        wdn=((F(2), Z[0], F(1)), (Z[0], Z[0], F(1))),
        verdict=("QUIET", "QUIET")),
    "D11": dict(  # A = (1+t)(x1-2), B = x3 (probe 35 frozen)
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-2), F(1), Z[0], Z[0]),
        B0=(Z[0], Z[0], Z[0], F(1)), B1=(Z[0], Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(8), Z[0], F(-1), F(-4)), F(1)),),
        table=(Z[0],) * 5,
        closed=lambda t: Z[0],
        S=(Z[0], Z[0]),
        wup=((F(2), F(2), F(3, 2)), Z),
        wdn=((F(2), F(2), F(3, 2)), (Z[0], Z[0], F(1, 4))),
        verdict=("QUIET", "QUIET")),
    "D12": dict(  # B = x3-5t (probe 35 frozen)
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-2), F(1), Z[0], Z[0]),
        B0=(Z[0], Z[0], Z[0], F(1)), B1=(F(-5), Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(8), Z[0], F(-1), F(-4)), F(1)),),
        table=(Z[0], Z[0], Z[0], Z[0], F(-1, 2)),
        closed=lambda t: min(Z[0], F(2) - 5 * t),
        S=(Z[0], Z[0]),
        wup=((F(2), F(2), F(3, 2)), Z),
        wdn=((F(2), F(2), F(3, 2)), (Z[0], Z[0], F(1, 4))),
        verdict=("QUIET", "QUIET")),
    "D13": dict(  # A = x1+t(x3-3)-2 (probe 36 frozen)
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-3), Z[0], Z[0], F(1)),
        B0=(Z[0], Z[0], F(1), Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(1), Z[0], F(-1), Z[0]), F(1)),),
        table=(F(1), F(1), Z[0], F(-1, 4), F(-1, 2)),
        closed=lambda t: -t if t > 0 else min(-5 * t, F(1)),
        S=(F(-1), F(-5)),
        wup=((F(2), F(1, 2), F(2)), Z),
        wdn=((F(2), F(1, 2), F(-2)), Z),
        verdict=("DIES", "FIRES")),
    "D14": dict(  # NEW (draft section 3): the clipped-segment wedge
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], F(1)),
        B0=(Z[0], Z[0], F(1), Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(4), F(-1), F(-1), Z[0]), F(0)),
              ((F(0), F(-1), F(1), Z[0]), F(0))),
        table=(F(3, 2), F(3, 4), Z[0], F(1, 4), F(1, 2)),
        closed=lambda t: t if t > 0 else -3 * t,
        S=(F(1), F(-3)),
        wup=((F(2), F(2), F(2)), Z),
        wdn=((F(2), F(2), F(-2)), Z),
        verdict=("FIRES", "FIRES")),
    "D14w": dict(  # NEW: the moving wedge cap kappa=1
        A0=(F(-2), F(1), Z[0], Z[0]), A1=(F(-1), Z[0], Z[0], F(1)),
        B0=(Z[0], Z[0], F(1), Z[0]), B1=(F(-1), Z[0], Z[0], Z[0]),
        sa=F(1), sb=F(1),
        rows=(((F(4), F(-1), F(-1), Z[0]), F(1)),
              ((F(0), F(-1), F(1), Z[0]), F(0))),
        table=(F(5, 4), F(5, 8), Z[0], F(1, 4), F(1, 2)),
        closed=lambda t: t if t > 0 else -5 * t / 2,
        S=(F(1), F(-5, 2)),
        wup=((F(2), F(2), F(2)), Z),
        wdn=((F(2), F(2), F(-2)), (F(1, 2), F(1, 2), Z[0])),
        verdict=("FIRES", "FIRES")),
    "P3": dict(  # frozen probe 16: A=(1-t)x3-t, B=(1-t)x1-t, sigma=(-1,-1)
        A0=(Z[0], Z[0], Z[0], F(1)), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], F(1), Z[0], Z[0]), B1=(F(-1), F(-1), Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], F(1), Z[0], Z[0]), F(-1)),
              ((Z[0], Z[0], Z[0], F(1)), F(-1))),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t,
        S=(Z[0], Z[0]),
        wup=((Z[0], Z[0], Z[0]), (F(1), Z[0], F(1))),
        wdn=((Z[0], Z[0], Z[0]), (F(1), Z[0], F(1))),
        verdict=("QUIET", "QUIET")),
    "C3": dict(  # frozen probe 16: B=(1-t)x1+t*x2-t, + row x2 >= 0
        A0=(Z[0], Z[0], Z[0], F(1)), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], F(1), Z[0], Z[0]), B1=(F(-1), F(-1), F(1), Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], F(1), Z[0], Z[0]), F(-1)),
              ((Z[0], Z[0], Z[0], F(1)), F(-1)),
              ((Z[0], Z[0], F(1), Z[0]), F(0))),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t,
        S=(Z[0], Z[0]),
        wup=((Z[0], Z[0], Z[0]), (F(1), Z[0], F(1))),
        wdn=((Z[0], Z[0], Z[0]), (F(1), Z[0], F(1))),
        verdict=("QUIET", "QUIET")),
    "D15": dict(  # NEW (draft section 0(G)): the row-riding discovery
        A0=(Z[0], Z[0], Z[0], F(1)), A1=(F(-1), Z[0], Z[0], F(-1)),
        B0=(Z[0], F(1), Z[0], Z[0]), B1=(F(-1), F(-1), Z[0], Z[0]),
        sa=F(-1), sb=F(-1),
        rows=(((Z[0], F(1), Z[0], Z[0]), F(-1)),),
        table=(F(1, 4), F(1, 16), Z[0], F(1, 16), F(1, 4)),
        closed=lambda t: t * t,
        S=(Z[0], Z[0]),
        wup=((Z[0], Z[0], F(-1)), (F(1), Z[0], Z[0])),
        wdn=((Z[0], Z[0], F(-1)), (F(1), Z[0], Z[0])),
        verdict=("QUIET", "QUIET")),
}
FAMNAMES = ("F3a", "F3b", "F3c", "D11", "D12", "D13",
            "D14", "D14w", "P3", "C3", "D15")
NEW3 = ("D14", "D14w", "D15")

# matrix-class assertion: every r1 is a CONSTANT scalar.
for _f in FAMS.values():
    for _r0, _r1 in _f["rows"]:
        assert isinstance(_r1, F)


# ---------- the machinery ----------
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
        if x is None:
            continue
        if all(ev(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def s_cand(name, t):
    """VR-1: max over Vert(M'_t) union Bal(t) of min(sigmaA, sigmaB)."""
    fam = FAMS[name]
    cons = planes_at(name, t)
    vals = []
    for x in verts3(name, t):
        a, b = sA_sB(name, t, x)
        vals.append(min(a, b))
    bal = tuple(fam["sa"] * (fam["A0"][i] + t * fam["A1"][i])
                - fam["sb"] * (fam["B0"][i] + t * fam["B1"][i])
                for i in range(4))
    for pair in itertools.combinations(range(len(cons)), 2):
        m = ([[bal[1], bal[2], bal[3]]]
             + [[cons[p][1], cons[p][2], cons[p][3]] for p in pair])
        rhs = [-bal[0], -cons[pair[0]][0], -cons[pair[1]][0]]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev(f, x) >= 0 for f in cons):
            a, b = sA_sB(name, t, x)
            vals.append(min(a, b))
    return max(vals)


def s_k4(name, t):
    """The independent R^4 K_t-vertex enumeration (no candidates)."""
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
        rhs = [-cons4[i][0] for i in quad]
        z = solve(m, rhs)
        if z is None:
            continue
        if all(evd(f, z) >= 0 for f in cons4):
            if best is None or z[3] > best:
                best = z[3]
    return best


# ---------- the cone law ----------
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
    """The PASS-1-2 shorthand: min/max over BOTH branches."""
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
    a, b = sA_sB(name, t, push(name, p, v, t))
    return min(a, b)


def expand_min(name, p, v, t):
    """min over branches of the exact quadratic expansion."""
    vals = []
    for X in ("A", "B"):
        vals.append(sX0(name, X, p) + t * rate_X(name, X, p, v)
                    + t * t * g_X(name, X, v))
    return min(vals)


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


EXPECTED_TOTAL = 55 + 44 + 15 + 66 + 66 + 44 + 44 + 71 + 22


def main():
    # ---- E55-A: the eleven root tables (55)
    print("--- E55-A: the root tables via the candidate machinery")
    for name in FAMNAMES:
        for i, t in enumerate(TS):
            check("A %s t=%s" % (name, t),
                  s_cand(name, t), FAMS[name]["table"][i])

    # ---- E55-C: the closed forms at the four nonzero t (44)
    print("--- E55-C: the closed forms")
    for name in FAMNAMES:
        for t in TS:
            if t == 0:
                continue
            check("C %s t=%s" % (name, t),
                  s_cand(name, t), FAMS[name]["closed"](t))

    # ---- E55-B: VR-1 vs the R^4 enumeration, the NEW families (15)
    print("--- E55-B: s_cand == s_k4 (D14, D14w, D15)")
    for name in NEW3:
        for t in TS:
            check("B %s t=%s" % (name, t),
                  s_cand(name, t), s_k4(name, t))

    # ---- E55-D: the cone witnesses (66)
    print("--- E55-D: p in Z0, v in C+-(p), bindrate == S")
    for name in FAMNAMES:
        for side, key, sidx in (("up", "wup", 0), ("dn", "wdn", 1)):
            p, v = FAMS[name][key]
            check("D %s %s p in Z0" % (name, side),
                  (feas(name, F(0), p),
                   min(sX0(name, "A", p), sX0(name, "B", p))),
                  (True, Z[0]))
            check("D %s %s v in cone" % (name, side),
                  cone_ok(name, p, v, side), True)
            check("D %s %s bind == S" % (name, side),
                  bind(name, p, v, side), FAMS[name]["S"][sidx])

    # ---- E55-E1: the exact forcing, feasibility (66)
    print("--- E55-E1: the pushed path exactly feasible")
    for name in FAMNAMES:
        for side, key, grid in (("up", "wup", TS_UP),
                                ("dn", "wdn", TS_DN)):
            p, v = FAMS[name][key]
            for t in grid:
                check("E1 %s %s t=%s" % (name, side, t),
                      feas(name, t, push(name, p, v, t)), True)

    # ---- E55-E2: the branch-expansion identity (44)
    print("--- E55-E2: min along == the exact branch expansion")
    for name in FAMNAMES:
        for side, key, grid in (("up", "wup", (F(1, 4), F(1, 2))),
                                ("dn", "wdn", (F(-1, 4), F(-1, 2)))):
            p, v = FAMS[name][key]
            for t in grid:
                check("E2 %s %s t=%s" % (name, side, t),
                      min_along(name, p, v, t),
                      expand_min(name, p, v, t))

    # ---- E55-E3: the first-order dominance on the aux grid (44)
    print("--- E55-E3: min - t*bind == t^2*gA or t^2*gB (aux t)")
    for name in FAMNAMES:
        for side, key, grid in (("up", "wup", AUX_UP),
                                ("dn", "wdn", AUX_DN)):
            p, v = FAMS[name][key]
            for t in grid:
                rem = min_along(name, p, v, t) - t * bind(name, p, v, side)
                ga = t * t * g_X(name, "A", v)
                gb = t * t * g_X(name, "B", v)
                check("E3 %s %s t=%s" % (name, side, t),
                      rem == ga or rem == gb, True)

    # ---- E55-F: the specimen specifics (73)
    print("--- E55-F: the specimen specifics")
    # F1: the D15 retreat-cancellation on the piece (3)
    for p in ((Z[0], F(-2), F(-1)), (Z[0], Z[0], F(-1)), (F(0), F(2), Z[0])):
        sb1 = FAMS["D15"]["sb"] * ev(FAMS["D15"]["B1"], p)
        check("F1 D15 cancellation p=%s" % (p,), sb1 + F(-1), Z[0])
    # F2: the lumped-form demo at the B-zero-only point (4)
    p, v = (Z[0], Z[0], F(-1)), (F(1), Z[0], F(-10))
    check("F2 D15 lumped-demo v in C-", cone_ok("D15", p, v, "dn"), True)
    check("F2 D15 lumped != true", lumped("D15", p, v, "dn")
          > bind("D15", p, v, "dn"), True)
    check("F2 D15 true bindrate == 0", bind("D15", p, v, "dn"), Z[0])
    check("F2 D15 min along retreat path == t^2 (t=-1/4)",
          min_along("D15", p, (F(1), Z[0], Z[0]), F(-1, 4)), F(1, 16))
    # F3: the D15 argmax locus at t = 0 (4)
    for q in ((Z[0], Z[0], F(-1)), (Z[0], F(2), F(-1)),
              (Z[0], F(-2), F(-1)), (Z[0], Z[0], F(-1, 2))):
        check("F3 D15 locus q=%s" % (q,),
              (feas("D15", F(0), q),
               min(sX0("D15", "A", q), sX0("D15", "B", q))),
              (True, Z[0]))
    # F4: the D15 attainer (t, 0, -2) (10)
    for t in TS:
        x = (t, Z[0], F(-2))
        check("F4 D15 attainer feasible t=%s" % t,
              feas("D15", t, x), True)
        check("F4 D15 attainer min == t^2 t=%s" % t,
              min_along("D15", (Z[0], Z[0], F(-2)), (F(1), Z[0], Z[0]), t),
              t * t)
    # F5: the D15 bound: max over region vertices of sigmaB_t <= t^2 (5)
    for t in TS:
        fam = FAMS["D15"]
        bc = tuple(fam["sb"] * (fam["B0"][i] + t * fam["B1"][i])
                   for i in range(4))
        mx = max(ev(bc, x) for x in verts3("D15", t))
        check("F5 D15 vertex bound == t^2 t=%s" % t, mx, t * t)
    # F6: the D14w infeasibility faces (4)
    for t in (F(1, 4), F(1, 2)):
        check("F6 D14w 3t/2 candidate infeasible t=%s" % t,
              feas("D14w", t, (F(2) + t / 2, F(2) + t / 2, F(2))), False)
    for t in (F(-1, 4), F(-1, 2)):
        check("F6 D14w (2,2,-2) infeasible t=%s" % t,
              feas("D14w", t, (F(2), F(2), F(-2))), False)
    # F7: the D14w wedge-edge attainer (11)
    for t in (Z[0], F(-1, 4), F(-1, 2)):
        x = (F(2) + t / 2, F(2) + t / 2, F(-2))
        check("F7 D14w wedge feasible t=%s" % t,
              feas("D14w", t, x), True)
        a, b = sA_sB("D14w", t, x)
        check("F7 D14w wedge A == -5t/2 t=%s" % t, a, -5 * t / 2)
        check("F7 D14w wedge B == 2-t/2 > 0 t=%s" % t, b > 0, True)
    for t in (F(1, 4), F(1, 2)):
        x = (F(2) + t / 2, F(2) + t / 2, F(-2))
        check("F7 D14w wedge infeasible up t=%s" % t,
              feas("D14w", t, x), False)
    # F8: the D14 attainers (20)
    for t in TS:
        for x, want in (((F(2), F(2), F(2)), None),
                        ((F(2), F(2), F(-2)), None)):
            check("F8 D14 attainer feasible t=%s x=%s" % (t, x),
                  feas("D14", t, x), True)
        for x, want in (((F(2), F(2), F(2)), lambda t: t),
                        ((F(2), F(2), F(-2)), lambda t: -3 * t)):
            a, b = sA_sB("D14", t, x)
            check("F8 D14 attainer min t=%s x=%s" % (t, x),
                  min(a, b), want(t))
    # F9: the frozen P3/C3 identities (2) -- RAW pair values
    def raw(name, which, t, x):
        fam = FAMS[name]
        f = fam["A0"] if which == "A" else fam["B0"]
        f1 = fam["A1"] if which == "A" else fam["B1"]
        return ev(tuple(f[i] + t * f1[i] for i in range(4)), x)
    check("F9 P3 frozen A_t(1,1,1) t=1/4",
          raw("P3", "A", F(1, 4), (F(1), F(1), F(1))), F(1, 2))
    check("F9 C3 frozen B_t(1,1,1) t=1/4",
          raw("C3", "B", F(1, 4), (F(1), F(1), F(1))), F(3, 4))
    # F10: the (lambda35)-reduction piece grids (10)
    grid1 = [F(q) for q in (F(1, 4), F(1, 2), F(3, 4), F(1))]
    xs_coarse = [F(q) for q in (F(-2), F(-1), Z[0], F(1, 2), F(3, 4))]
    xs_full = [F(-2), F(2)]
    a1 = lambda p: ev(FAMS["F3a"]["A1"], p)  # x3 - 1
    sup = max(a1((F(2), x2, x3)) for x2 in grid1 for x3 in xs_full)
    inf = min(a1((F(2), x2, x3)) for x2 in grid1 for x3 in xs_full)
    check("F10 F3a piece grid sup == 1", sup, F(1))
    check("F10 F3a piece grid inf == -3", inf, F(-3))
    sup = max(a1((F(2), x2, x3)) for x2 in grid1 for x3 in xs_coarse)
    inf = min(a1((F(2), x2, x3)) for x2 in grid1 for x3 in xs_coarse)
    check("F10 F3b piece grid sup == -1/4 < S+ = 0",
          sup, F(-1, 4))
    check("F10 F3b piece grid inf == -3", inf, F(-3))
    for name in ("D11", "D12"):
        f1 = FAMS[name]["A1"]  # x1 - 2, identically 0 on the facet
        vals = [ev(f1, (F(2), x2, x3))
                for x2 in (F(-2), F(-1), Z[0], F(1))
                for x3 in (F(1, 4), F(1, 2), F(1), F(3, 2))]
        check("F10 %s A1 == 0 on the piece grid" % name,
              (min(vals), max(vals)), (Z[0], Z[0]))
    a13 = lambda p: ev(FAMS["D13"]["A1"], p)  # x3 - 3
    sup = max(a13((F(2), x2, x3)) for x2 in grid1 for x3 in xs_full)
    inf = min(a13((F(2), x2, x3)) for x2 in grid1 for x3 in xs_full)
    check("F10 D13 piece grid sup == -1", sup, F(-1))
    check("F10 D13 piece grid inf == -5", inf, F(-5))

    # ---- E55-G: the trichotomy verdicts (22)
    print("--- E55-G: the per-side trichotomy verdicts")
    def cls(s):
        return "FIRES" if s > 0 else ("QUIET" if s == 0 else "DIES")
    for name in FAMNAMES:
        sp, sm = FAMS[name]["S"]
        check("G %s up" % name, cls(sp), FAMS[name]["verdict"][0])
        check("G %s down (mirror cls(-S-))" % name, cls(-sm),
              FAMS[name]["verdict"][1])

    print("TOTALS: %d PASS / %d FAIL / count %d"
          % (NPASS[0], NFAIL[0], NCHECK[0]))
    assert NCHECK[0] == EXPECTED_TOTAL, (
        "count contract violated: %d != %d" % (NCHECK[0], EXPECTED_TOTAL))
    print("COUNT CONTRACT: %d == %d OK" % (NCHECK[0], EXPECTED_TOTAL))


if __name__ == "__main__":
    main()
