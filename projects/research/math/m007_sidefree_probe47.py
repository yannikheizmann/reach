# M007 side-free probe 47 — REGISTERED (the (λ46) unit: THE
# WALL-MULTIPLICITY/FIRING-DEPTH LAW, addendum 29 (B))
#
# Registration: math/notes/M007-probe47-design-draft.md
# (commit cd92a2b) — the predictions are the draft's SS5
# tables, PRE-REGISTERED before this engine was written.
# The pass-2 assist (289/289, exact Fractions, the
# independent epigraph-LP/dim/vacuity engine) is the second
# hand per the binding discipline (the launch
# ses_e0d7e9dacffemOiiemEVT29Lre completed silently; no
# retry; the assist IS the fallback).
#
# Conventions RELOADED from the probe-39 walk engine
# SOURCE-EXACT (probe-16 wiring via _load of probe-8):
# forms as 4-tuples (c1, c2, c3, const); sigmaA = sa*A_t,
# sigmaB = sb*B_t with A_t = A0 + t*A1 (ALL components
# shift); rows (r0, r1) with r_j(t) = r0 + t*r1 >= 0 (ONLY
# the CONSTANT component shifts); BOX = [-2,2]^3 (slacks as
# entries AND domain); TS = (-1/2, -1/4, 0, 1/4, 1/2); node
# margin = node_margin_box (max over slice∩box of min over
# non-vacuous sigma-signed entries, per-t VALUE-BASED
# vacuity); node dim = dim_of over the sigma±-pinned
# feasible set; root s = the 4-var epigraph LP (walls as
# domain); None on the empty region/set/slice.
#
# THE FAMILIES (the probe-46 registry, walk conventions):
#   MD1/MD2/MD4: A_t = (1-t)x3 - t (sa=-1), B_t = (1-t)x1 - t
#     (sb=-1); rows MD1 (x1-t, 2x1-2t), MD2 (x1-t, 2x1-3t),
#     MD4 (x1-t, -x1+2t).
#   MD3: A as above; B_t = x1 - t (sb=-1); rows (x1-t, -x1+t).
#   MD5: A_t = 2 - x1 (sa=+1), B = x3 (sb=+1); row
#     (x1-2)+t >= 0.
#   MD6: A_t = 2 - x1 - t; B = x3; the same row.
#
# PRE-REGISTERED PREDICTIONS (the draft SS5 canon; margins m
# and dims d per node, TS-ordered):
#   MD1 (== frozen D15): root s (1/4,1/16,0,1/16,1/4), d
#     (3,3,2,3,3); bA m (1/10,1/36,0,1/28,1/6), d
#     (2,2,1,2,2); bB m (1/6,1/20,1,1/12,1/2), d (2,2,2,2,2);
#     ch m (1/6,1/20,2,1/12,1/2), d (1,1,1,1,1). FIRES
#     depth 1 (bB).
#   MD2: root s (1/4,1/16,0,-1/32,1/8), d (3,3,2,None,3);
#     bA m (1/10,1/36,0,-1/44,1/10), d (2,2,1,None,2); bB m
#     (1/6,1/20,1,-1/12,1/2), d (2,2,2,None,2); ch m
#     (1/6,1/20,2,-1/12,1/2), d (1,1,1,None,1). FIRES depth 1
#     (bB). The bA up face: the j'-crossing value
#     t(3t-1)/(3-t) (= -1/44 at t=1/4).
#   MD3 (the tied pair; the all-orders tie): root s all-0, d
#     (2,2,2,2,2); bA m all-0, d (1,1,1,1,1); bB m all-1, d
#     (2,2,2,2,2); ch m (3/2,7/4,2,5/3,1), d (1,1,1,1,1) —
#     THE DRIFT LAW m = min(t+2, 2-t, t/(1-t)+2, 2-t/(1-t),
#     2): DEPTH-1 SILENT, the child FIRES at depth 2 (the
#     tracking-tie DEFERRAL, catch 24).
#   MD4 (the crossed pair): root s (None,None,0,1/16,1/4), d
#     (None,None,2,3,3); bA m (-1/4,-1/8,0,1/28,1/6), d
#     (None,None,1,2,2); bB m (-2/3,-3/10,1,1/12,1/2), d
#     (None,None,2,2,2); ch m (-2/3,-3/10,2,1/12,1/2), d
#     (None,None,1,1,1). FIRES depth 1 (bB). The t=1/2 r2
#     VACUITY (catch 25): bB/ch margins 1/2 there, not 0.
#   MD5 (the inverted sliver, static face): root s
#     (None,None,0,1/4,1/2), d (None,None,2,3,3); bA m
#     (-1/2,-1/4,1,1/4,1/2), d (None,None,2,2,2) — the row
#     cap t, the box wall VACUOUS (the slice in the facet);
#     bB m (-1/2,-1/4,0,1/8,1/4), d (None,None,1,2,2); ch m
#     (-1/2,-1/4,2,1/4,1/2), d (None,None,1,1,1). FIRES
#     depth 1 (bA).
#   MD6 (the matched sliver, moving face): root s
#     (None,None,0,0,0), d (None,None,2,2,2); bA m
#     (None,None,1,1/4,1/2), d (None,None,2,2,2) — the row
#     VACUOUS at all t, the box-wall cap t; bB m
#     (-1/2,-1/4,0,0,0), d (None,None,1,1,1); ch m
#     (None,None,2,1/4,1/2), d (None,None,1,1,1). FIRES
#     depth 1 (bA) DESPITE s == 0 (catch 23).
#   CENSUS: every family fires by depth 2; mu=1 -> depth 1
#     (five), the tracking tie defers to depth 2 (MD3); mu=2
#     -> depth 2 (P3/C3, re-cited).
#
# Parts and CHECK COUNT (static audit, recounted from the
# code below BEFORE the run):
#   P47-0: s(0) == 0 for MD1-MD6                      =  6
#   P47-A: the six walk tables, 11 per-t faces per family
#          (root s, root dim, bA frame/dim/margin, bB
#          frame/dim/margin, ch frame/dim/margin) x 5 t
#          x 6 families (None == None included)        = 330
#   P47-B: the closed-form faces                      = 50
#   P47-C: the root closed forms                      = 19
#   P47-D: the tracking caps                          = 35
#   P47-E: the mu-plane coincidences                  =  6
#   P47-F: the vacuity censuses                       = 22
#   P47-G: the firing census (the jump-strict faces,
#          the MD3 deferral)                          =  8
#   P47-H: the P3/C3 re-citations (the crossing
#          lemma)                                     =  6
#   TOTAL                                             = 482
#
# FAILURE HANDLING: any FAIL -> preserve the output
# verbatim (-runN-FAILED / -runN-CRASH), diagnose, correct
# with a dated (p47-k) note, re-run; never edit a
# prediction silently.

import time
from fractions import Fraction as F

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HERE = os.path.dirname(os.path.abspath(__file__))
P8 = _load("m007p8", os.path.join(HERE, "m007_sidefree_probe8.py"))

lp_max = P8.P7.lp_max
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
restrict = P8.P7.restrict

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
BOX3 = P8.P7.M.box_entries(3)
Z0 = F(0)
ONE = F(1)

# ---------- the check harness (the probe-46 convention) ----------
RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


# ---------- the family registry (walk conventions) ----------
# A0/A1/B0/B1: 4-tuples (c1,c2,c3,const); rows: (r0 4-tuple,
# r1 scalar const-shift).  sa/sb: the sigma signs.
FAM = {
    "MD1": dict(A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
                sa=-ONE,
                B0=(ONE, Z0, Z0, Z0), B1=(-ONE, Z0, Z0, -ONE),
                sb=-ONE,
                rows=[((ONE, Z0, Z0, Z0), -ONE),
                      ((F(2), Z0, Z0, Z0), -F(2))]),
    "MD2": dict(A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
                sa=-ONE,
                B0=(ONE, Z0, Z0, Z0), B1=(-ONE, Z0, Z0, -ONE),
                sb=-ONE,
                rows=[((ONE, Z0, Z0, Z0), -ONE),
                      ((F(2), Z0, Z0, Z0), -F(3))]),
    "MD3": dict(A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
                sa=-ONE,
                B0=(ONE, Z0, Z0, Z0), B1=(Z0, Z0, Z0, -ONE),
                sb=-ONE,
                rows=[((ONE, Z0, Z0, Z0), -ONE),
                      ((-ONE, Z0, Z0, Z0), ONE)]),
    "MD4": dict(A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
                sa=-ONE,
                B0=(ONE, Z0, Z0, Z0), B1=(-ONE, Z0, Z0, -ONE),
                sb=-ONE,
                rows=[((ONE, Z0, Z0, Z0), -ONE),
                      ((-ONE, Z0, Z0, Z0), F(2))]),
    "MD5": dict(A0=(-ONE, Z0, Z0, F(2)), A1=(Z0, Z0, Z0, Z0),
                sa=ONE,
                B0=(Z0, Z0, ONE, Z0), B1=(Z0, Z0, Z0, Z0),
                sb=ONE,
                rows=[((ONE, Z0, Z0, F(-2)), ONE)]),
    "MD6": dict(A0=(-ONE, Z0, Z0, F(2)), A1=(Z0, Z0, Z0, -ONE),
                sa=ONE,
                B0=(Z0, Z0, ONE, Z0), B1=(Z0, Z0, Z0, Z0),
                sb=ONE,
                rows=[((ONE, Z0, Z0, F(-2)), ONE)]),
}
FAMS = ("MD1", "MD2", "MD3", "MD4", "MD5", "MD6")


def forms(fam, t):
    f = FAM[fam]
    Af = tuple(f["A0"][i] + t * f["A1"][i] for i in range(4))
    Bf = tuple(f["B0"][i] + t * f["B1"][i] for i in range(4))
    rfs = [tuple(r0[i] if i < 3 else r0[3] + t * r1
                 for i in range(4)) for (r0, r1) in f["rows"]]
    return Af, Bf, rfs


def frames(fam, node, t):
    """The hand-provided slice frames (the draft SS5)."""
    if node == "A":
        if fam in ("MD1", "MD2", "MD3", "MD4"):
            return ((t, Z0, t / (ONE - t)),
                    ((ONE, Z0, Z0), (Z0, ONE, Z0)))
        if fam == "MD5":
            return ((F(2), Z0, Z0), ((Z0, ONE, Z0), (Z0, Z0, ONE)))
        return ((F(2) - t, Z0, Z0),
                ((Z0, ONE, Z0), (Z0, Z0, ONE)))       # MD6
    if node == "B":
        if fam in ("MD1", "MD2", "MD4"):
            return ((t / (ONE - t), Z0, t),
                    ((Z0, ONE, Z0), (Z0, Z0, ONE)))
        if fam == "MD3":
            return ((t, Z0, Z0), ((Z0, ONE, Z0), (Z0, Z0, ONE)))
        return ((Z0, Z0, Z0),
                ((ONE, Z0, Z0), (Z0, ONE, Z0)))       # MD5/MD6
    # child
    if fam in ("MD1", "MD2", "MD4"):
        return ((t / (ONE - t), Z0, t / (ONE - t)), ((Z0, ONE, Z0),))
    if fam == "MD3":
        return ((t, Z0, t / (ONE - t)), ((Z0, ONE, Z0),))
    if fam == "MD5":
        return ((F(2), Z0, Z0), ((Z0, ONE, Z0),))
    return ((F(2) - t, Z0, Z0), ((Z0, ONE, Z0),))     # MD6


# ---------- the pre-registered tables (the draft SS5 canon) ----------
def T(*vals):
    return dict(zip(TS, vals))


TABS = {
    "MD1": dict(
        root_s=T(F(1, 4), F(1, 16), Z0, F(1, 16), F(1, 4)),
        root_d=T(3, 3, 2, 3, 3),
        ba_m=T(F(1, 10), F(1, 36), Z0, F(1, 28), F(1, 6)),
        ba_d=T(2, 2, 1, 2, 2),
        bb_m=T(F(1, 6), F(1, 20), ONE, F(1, 12), F(1, 2)),
        bb_d=T(2, 2, 2, 2, 2),
        ch_m=T(F(1, 6), F(1, 20), F(2), F(1, 12), F(1, 2)),
        ch_d=T(1, 1, 1, 1, 1)),
    "MD2": dict(
        root_s=T(F(1, 4), F(1, 16), Z0, F(-1, 32), F(1, 8)),
        root_d=T(3, 3, 2, None, 3),
        ba_m=T(F(1, 10), F(1, 36), Z0, F(-1, 44), F(1, 10)),
        ba_d=T(2, 2, 1, None, 2),
        bb_m=T(F(1, 6), F(1, 20), ONE, F(-1, 12), F(1, 2)),
        bb_d=T(2, 2, 2, None, 2),
        ch_m=T(F(1, 6), F(1, 20), F(2), F(-1, 12), F(1, 2)),
        ch_d=T(1, 1, 1, None, 1)),
    "MD3": dict(
        root_s=T(Z0, Z0, Z0, Z0, Z0),
        root_d=T(2, 2, 2, 2, 2),
        ba_m=T(Z0, Z0, Z0, Z0, Z0),
        ba_d=T(1, 1, 1, 1, 1),
        bb_m=T(ONE, ONE, ONE, ONE, ONE),
        bb_d=T(2, 2, 2, 2, 2),
        ch_m=T(F(3, 2), F(7, 4), F(2), F(5, 3), ONE),
        ch_d=T(1, 1, 1, 1, 1)),
    "MD4": dict(
        root_s=T(None, None, Z0, F(1, 16), F(1, 4)),
        root_d=T(None, None, 2, 3, 3),
        ba_m=T(F(-1, 4), F(-1, 8), Z0, F(1, 28), F(1, 6)),
        ba_d=T(None, None, 1, 2, 2),
        bb_m=T(F(-2, 3), F(-3, 10), ONE, F(1, 12), F(1, 2)),
        bb_d=T(None, None, 2, 2, 2),
        ch_m=T(F(-2, 3), F(-3, 10), F(2), F(1, 12), F(1, 2)),
        ch_d=T(None, None, 1, 1, 1)),
    "MD5": dict(
        root_s=T(None, None, Z0, F(1, 4), F(1, 2)),
        root_d=T(None, None, 2, 3, 3),
        ba_m=T(F(-1, 2), F(-1, 4), ONE, F(1, 4), F(1, 2)),
        ba_d=T(None, None, 2, 2, 2),
        bb_m=T(F(-1, 2), F(-1, 4), Z0, F(1, 8), F(1, 4)),
        bb_d=T(None, None, 1, 2, 2),
        ch_m=T(F(-1, 2), F(-1, 4), F(2), F(1, 4), F(1, 2)),
        ch_d=T(None, None, 1, 1, 1)),
    "MD6": dict(
        root_s=T(None, None, Z0, Z0, Z0),
        root_d=T(None, None, 2, 2, 2),
        ba_m=T(None, None, ONE, F(1, 4), F(1, 2)),
        ba_d=T(None, None, 2, 2, 2),
        bb_m=T(F(-1, 2), F(-1, 4), Z0, Z0, Z0),
        bb_d=T(None, None, 1, 1, 1),
        ch_m=T(None, None, F(2), F(1, 4), F(1, 2)),
        ch_d=T(None, None, 1, 1, 1)),
}


# ---------- the root machinery (the probe-39 pattern) ----------
def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def root_s(fam, t):
    """s = max over rows∩box of min(sigmaA, sigmaB); the
    4-var epigraph LP (probe-39's root_s3 pattern)."""
    f = FAM[fam]
    Af, Bf, rfs = forms(fam, t)
    rowA = ((f["sa"] * Af[0], f["sa"] * Af[1], f["sa"] * Af[2],
             F(-1)), -f["sa"] * Af[3])
    rowB = ((f["sb"] * Bf[0], f["sb"] * Bf[1], f["sb"] * Bf[2],
             F(-1)), -f["sb"] * Bf[3])
    wall_rows = [((rf[0], rf[1], rf[2], F(0)), -rf[3])
                 for rf in rfs]
    cons = [rowA, rowB] + wall_rows + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def root_dim(fam, t):
    f = FAM[fam]
    Af, Bf, rfs = forms(fam, t)
    ent = ([("A", Af, f["sa"]), ("B", Bf, f["sb"])]
           + [("R%d" % i, rf, F(1)) for i, rf in
              enumerate(rfs)] + BOX3)
    return dim_of(ent, 3)


def node_faces(fam, node, t):
    """(frame_ok_face, dim, margin) for the node."""
    f = FAM[fam]
    Af, Bf, rfs = forms(fam, t)
    x0, Z = frames(fam, node, t)
    row_ent = [("R%d" % i, rf, F(1)) for i, rf in
               enumerate(rfs)]
    if node == "A":
        pins = [Af]
        ent = [("P", Bf, f["sb"])] + row_ent + BOX3
        dim_ent = ([("g", Af, F(1)), ("g", Af, F(-1))]
                   + ent)
    elif node == "B":
        pins = [Bf]
        ent = [("P", Af, f["sa"])] + row_ent + BOX3
        dim_ent = ([("g", Bf, F(1)), ("g", Bf, F(-1))]
                   + ent)
    else:
        pins = [Af, Bf]
        ent = row_ent + BOX3
        dim_ent = ([("gA", Af, F(1)), ("gA", Af, F(-1)),
                    ("gB", Bf, F(1)), ("gB", Bf, F(-1))]
                   + ent)
    fok = frame_ok(pins, x0, Z)
    d = dim_of(dim_ent, 3)
    m = node_margin_box(ent, x0, Z)
    return fok, d, m


def is_vac(form, x0, Z):
    grad, const = restrict(form, x0, Z)
    return all(g == 0 for g in grad) and const == 0


def ev(f, x):
    return f[0] * x[0] + f[1] * x[1] + f[2] * x[2] + f[3]


# ---------- P47-0: s(0) == 0 (6) ----------
def part0():
    print("--- P47-0: s(0) == 0 for MD1-MD6")
    fails = 0
    for fam in FAMS:
        fails += not check("P0 %s s(0) == 0" % fam,
                           root_s(fam, F(0)), F(0))
    return fails


# ---------- P47-A: the six walk tables (330) ----------
def partA():
    print("--- P47-A: the six walk tables (11 faces x 5 t)")
    fails = 0
    for fam in FAMS:
        tab = TABS[fam]
        for t in TS:
            Af, Bf, rfs = forms(fam, t)
            fails += not check("PA %s t=%s root s" % (fam, t),
                               root_s(fam, t),
                               tab["root_s"][t])
            fails += not check("PA %s t=%s root dim"
                               % (fam, t),
                               root_dim(fam, t),
                               tab["root_d"][t])
            for node, mkey, dkey in (("A", "ba_m", "ba_d"),
                                     ("B", "bb_m", "bb_d"),
                                     ("C", "ch_m", "ch_d")):
                fok, d, m = node_faces(fam, node, t)
                fails += not check(
                    "PA %s t=%s node %s frame"
                    % (fam, t, node), fok, True)
                fails += not check(
                    "PA %s t=%s node %s dim"
                    % (fam, t, node), d, tab[dkey][t])
                fails += not check(
                    "PA %s t=%s node %s margin"
                    % (fam, t, node), m, tab[mkey][t])
    return fails


# ---------- P47-B: the closed-form faces (50) ----------
def partB():
    print("--- P47-B: the closed-form faces")
    fails = 0
    nz = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
    up = (F(1, 4), F(1, 2))
    dn = (F(-1, 2), F(-1, 4))
    # (1) MD1 bB: t^2/(1-t) at t != 0 (4)
    for t in nz:
        fails += not check(
            "PB MD1 bB closed t^2/(1-t) t=%s" % t,
            TABS["MD1"]["bb_m"][t], t * t / (ONE - t))
    # (2) MD2 bB: min(t^2/(1-t), t(3t-1)/(1-t)) (4)
    for t in nz:
        fails += not check(
            "PB MD2 bB closed min(r1,r2) t=%s" % t,
            TABS["MD2"]["bb_m"][t],
            min(t * t / (ONE - t),
                t * (F(3) * t - ONE) / (ONE - t)))
    # (3) MD4 bB: min(...) off the vacuity point (3) + the
    #     t = 1/2 exception cell (1)
    for t in (F(-1, 2), F(-1, 4), F(1, 4)):
        fails += not check(
            "PB MD4 bB closed min(r1,r2) t=%s" % t,
            TABS["MD4"]["bb_m"][t],
            min(t * t / (ONE - t),
                t * (ONE - F(2) * t) / (ONE - t)))
    fails += not check(
        "PB MD4 bB t=1/2 the VACUITY exception 1/2",
        TABS["MD4"]["bb_m"][F(1, 2)], F(1, 2))
    # (4) MD5 bA: t at up t (2)
    for t in up:
        fails += not check(
            "PB MD5 bA closed t t=%s" % t,
            TABS["MD5"]["ba_m"][t], t)
    # (5) MD6 bA: t at up t (2)
    for t in up:
        fails += not check(
            "PB MD6 bA closed t t=%s" % t,
            TABS["MD6"]["ba_m"][t], t)
    # (6) MD3 child DRIFT law at all 5 t (5)
    for t in TS:
        drift = min(t + F(2), F(2) - t,
                    t / (ONE - t) + F(2),
                    F(2) - t / (ONE - t), F(2))
        fails += not check(
            "PB MD3 ch DRIFT law t=%s" % t,
            TABS["MD3"]["ch_m"][t], drift)
    # (7) MD1 bA: t^2/(2-t) at t != 0 (4)
    for t in nz:
        fails += not check(
            "PB MD1 bA closed t^2/(2-t) t=%s" % t,
            TABS["MD1"]["ba_m"][t], t * t / (F(2) - t))
    # (8) MD2 bA: the j'-crossing t(3t-1)/(3-t) at up t (2)
    for t in up:
        fails += not check(
            "PB MD2 bA closed t(3t-1)/(3-t) t=%s" % t,
            TABS["MD2"]["ba_m"][t],
            t * (F(3) * t - ONE) / (F(3) - t))
    # (9) MD4 bA: t^2/(2-t) up (2); t/2 down (2)
    for t in up:
        fails += not check(
            "PB MD4 bA closed t^2/(2-t) t=%s" % t,
            TABS["MD4"]["ba_m"][t], t * t / (F(2) - t))
    for t in dn:
        fails += not check(
            "PB MD4 bA closed t/2 t=%s" % t,
            TABS["MD4"]["ba_m"][t], t / F(2))
    # (10) MD5 bB: t/2 up (2); t down (2)
    for t in up:
        fails += not check(
            "PB MD5 bB closed t/2 t=%s" % t,
            TABS["MD5"]["bb_m"][t], t / F(2))
    for t in dn:
        fails += not check(
            "PB MD5 bB closed t t=%s" % t,
            TABS["MD5"]["bb_m"][t], t)
    # (11) MD6 bB: 0 at {0, 1/4, 1/2} (3); t down (2)
    for t in (F(0), F(1, 4), F(1, 2)):
        fails += not check(
            "PB MD6 bB closed 0 t=%s" % t,
            TABS["MD6"]["bb_m"][t], Z0)
    for t in dn:
        fails += not check(
            "PB MD6 bB closed t t=%s" % t,
            TABS["MD6"]["bb_m"][t], t)
    # (12) MD3 bA 0 (5); MD3 bB 1 (5)
    for t in TS:
        fails += not check(
            "PB MD3 bA closed 0 t=%s" % t,
            TABS["MD3"]["ba_m"][t], Z0)
        fails += not check(
            "PB MD3 bB closed 1 t=%s" % t,
            TABS["MD3"]["bb_m"][t], ONE)
    return fails


# ---------- P47-C: the root closed forms (19) ----------
def partC():
    print("--- P47-C: the root closed forms")
    fails = 0
    nz = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
    up = (F(1, 4), F(1, 2))
    dn = (F(-1, 2), F(-1, 4))
    # MD1: t^2 at t != 0 (4)
    for t in nz:
        fails += not check(
            "PC MD1 root closed t^2 t=%s" % t,
            TABS["MD1"]["root_s"][t], t * t)
    # MD2: -t/2+3t^2/2 up (2); t^2 down (2)
    for t in up:
        fails += not check(
            "PC MD2 root closed -t/2+3t^2/2 t=%s" % t,
            TABS["MD2"]["root_s"][t],
            -t / F(2) + F(3) * t * t / F(2))
    for t in dn:
        fails += not check(
            "PC MD2 root closed t^2 t=%s" % t,
            TABS["MD2"]["root_s"][t], t * t)
    # MD3: 0 at all 5 t (5)
    for t in TS:
        fails += not check(
            "PC MD3 root closed 0 t=%s" % t,
            TABS["MD3"]["root_s"][t], Z0)
    # MD4: t^2 up (2)
    for t in up:
        fails += not check(
            "PC MD4 root closed t^2 t=%s" % t,
            TABS["MD4"]["root_s"][t], t * t)
    # MD5: t up (2)
    for t in up:
        fails += not check(
            "PC MD5 root closed t t=%s" % t,
            TABS["MD5"]["root_s"][t], t)
    # MD6: 0 up (2)
    for t in up:
        fails += not check(
            "PC MD6 root closed 0 t=%s" % t,
            TABS["MD6"]["root_s"][t], Z0)
    return fails


# ---------- P47-D: the tracking caps (35) ----------
def partD():
    print("--- P47-D: the tracking caps")
    fails = 0
    nz = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
    # the j-row cap on the moving sigmaB-slice (12):
    # value x1 - t at x1 = t/(1-t): t^2/(1-t)
    for fam in ("MD1", "MD2", "MD4"):
        for t in nz:
            _, _, rfs = forms(fam, t)
            fails += not check(
                "PD %s j-cap t^2/(1-t) t=%s" % (fam, t),
                ev(rfs[0], (t / (ONE - t), Z0, t)),
                t * t / (ONE - t))
    # the j'-caps (8)
    for t in nz:
        _, _, rfs = forms("MD2", t)
        fails += not check(
            "PD MD2 j'-cap t(3t-1)/(1-t) t=%s" % t,
            ev(rfs[1], (t / (ONE - t), Z0, t)),
            t * (F(3) * t - ONE) / (ONE - t))
    for t in nz:
        _, _, rfs = forms("MD4", t)
        fails += not check(
            "PD MD4 j'-cap t(1-2t)/(1-t) t=%s" % t,
            ev(rfs[1], (t / (ONE - t), Z0, t)),
            t * (ONE - F(2) * t) / (ONE - t))
    # MD5's row cap on the STATIC slice: restrict ==
    # ((0,0), t) at all 5 t (5)
    for t in TS:
        _, _, rfs = forms("MD5", t)
        x0, Z = frames("MD5", "A", t)
        fails += not check(
            "PD MD5 row cap t on the static slice t=%s" % t,
            restrict(rfs[0], x0, Z), ((Z0, Z0), t))
    # MD6's row VACUOUS at all t on the moving slice (5)
    for t in TS:
        _, _, rfs = forms("MD6", t)
        x0, Z = frames("MD6", "A", t)
        fails += not check(
            "PD MD6 row vacuous (the match) t=%s" % t,
            is_vac(rfs[0], x0, Z), True)
    # MD6's box x1-wall cap t on the moving slice (5):
    # the entry (form (1,0,0,-2), sign -1): signed const t
    for t in TS:
        x0, Z = frames("MD6", "A", t)
        grad, const = restrict((ONE, Z0, Z0, F(-2)), x0, Z)
        fails += not check(
            "PD MD6 box-wall cap t (never tracks) t=%s" % t,
            (tuple(-g for g in grad), -const),
            ((Z0, Z0), t))
    return fails


# ---------- P47-E: the mu-plane coincidences (6) ----------
def partE():
    print("--- P47-E: the mu-plane coincidences (at theta0)")
    fails = 0
    _, _, rfs0 = forms("MD1", F(0))
    fails += not check(
        "PE MD1 r2 == 2*r1 at theta0 (one plane)",
        rfs0[1], tuple(F(2) * c for c in rfs0[0]))
    _, _, rfs0 = forms("MD2", F(0))
    fails += not check(
        "PE MD2 r2 == 2*r1 at theta0 (one plane)",
        rfs0[1], tuple(F(2) * c for c in rfs0[0]))
    _, _, rfs0 = forms("MD3", F(0))
    fails += not check(
        "PE MD3 r2 == -r1 at theta0 (the tied plane)",
        rfs0[1], tuple(-c for c in rfs0[0]))
    _, _, rfs0 = forms("MD4", F(0))
    fails += not check(
        "PE MD4 r2 == -r1 at theta0 (the crossed plane)",
        rfs0[1], tuple(-c for c in rfs0[0]))
    for fam in ("MD5", "MD6"):
        _, _, rfs0 = forms(fam, F(0))
        fails += not check(
            "PE %s row wall == the box facet plane x1 = 2"
            % fam,
            rfs0[0], (ONE, Z0, Z0, F(-2)))
    return fails


# ---------- P47-F: the vacuity censuses (22) ----------
def partF():
    print("--- P47-F: the vacuity censuses")
    fails = 0

    def row_vac(fam, node, ri):
        return [is_vac(forms(fam, t)[2][ri],
                       *frames(fam, node, t)) for t in TS]

    # MD1/MD2: both rows vacuous iff t == 0 on B and C (8)
    for fam in ("MD1", "MD2"):
        for ri in (0, 1):
            for node in ("B", "C"):
                fails += not check(
                    "PF %s row%d node %s vacuous iff t==0"
                    % (fam, ri + 1, node),
                    row_vac(fam, node, ri),
                    [t == F(0) for t in TS])
    # MD3: both rows vacuous at ALL t on B and C (the tie)
    # (4)
    for ri in (0, 1):
        for node in ("B", "C"):
            fails += not check(
                "PF MD3 row%d node %s vacuous at ALL t"
                % (ri + 1, node),
                row_vac("MD3", node, ri), [True] * 5)
    # MD4: r1 iff t == 0 (B, C: 2); r2 iff t in {0, 1/2}
    # (B, C: 2)
    for ri, pred in ((0, lambda t: t == F(0)),
                     (1, lambda t: t in (F(0), F(1, 2)))):
        for node in ("B", "C"):
            fails += not check(
                "PF MD4 row%d node %s vacuity census"
                % (ri + 1, node),
                row_vac("MD4", node, ri),
                [pred(t) for t in TS])
    # MD5: row vacuous iff t == 0 on A (1) and on C (1);
    #      the box wall vacuous at ALL t on A (1)
    for node in ("A", "C"):
        fails += not check(
            "PF MD5 row vacuous iff t==0 node %s" % node,
            row_vac("MD5", node, 0), [t == F(0) for t in TS])
    fails += not check(
        "PF MD5 box wall vacuous at ALL t on A (the slice "
        "in the facet)",
        [is_vac((ONE, Z0, Z0, F(-2)), *frames("MD5", "A", t))
         for t in TS], [True] * 5)
    # MD6: row vacuous at ALL t on A (1) and on C (1); the
    #      box-wall cap t on C (1)
    for node in ("A", "C"):
        fails += not check(
            "PF MD6 row vacuous at ALL t node %s" % node,
            row_vac("MD6", node, 0), [True] * 5)
    fails += not check(
        "PF MD6 box-wall cap t on C at all t",
        [restrict((ONE, Z0, Z0, F(-2)),
                  *frames("MD6", "C", t))[1] for t in TS],
        [-t for t in TS])
    return fails


# ---------- P47-G: the firing census (8) ----------
def partG():
    print("--- P47-G: the firing census")
    fails = 0

    def jump_strict(fam, mkey):
        tab = TABS[fam][mkey]
        m0 = tab[F(0)]
        others = [tab[t] for t in TS if t != F(0)]
        return (m0 is not None
                and all(v is None or m0 > v for v in others))

    for fam, mkey in (("MD1", "bb_m"), ("MD2", "bb_m"),
                      ("MD4", "bb_m"), ("MD5", "ba_m"),
                      ("MD6", "ba_m")):
        fails += not check(
            "PG %s depth-1 W-jump STRICT via %s"
            % (fam, mkey), jump_strict(fam, mkey), True)
    fails += not check(
        "PG MD3 bA constant (depth-1 silent, the tie)",
        [TABS["MD3"]["ba_m"][t] for t in TS], [Z0] * 5)
    fails += not check(
        "PG MD3 bB constant (depth-1 silent, the tie)",
        [TABS["MD3"]["bb_m"][t] for t in TS], [ONE] * 5)
    fails += not check(
        "PG MD3 child FIRES at depth 2 (the deferral)",
        jump_strict("MD3", "ch_m"), True)
    return fails


# ---------- P47-H: the P3/C3 re-citations (6) ----------
def partH():
    print("--- P47-H: P3/C3 re-citations (the crossing lemma)")
    fails = 0
    Bf = (F(1), F(0), F(0), F(0))   # B = x1 (pin sigmaB)
    Af = (F(0), F(0), F(1), F(0))   # A = x3
    x0 = (F(0), F(0), F(0))
    Z = ((F(0), F(1), F(0)), (F(0), F(0), F(1)))
    fails += not check("PH P3 branch_B frame at theta0",
                      frame_ok([Bf], x0, Z), True)
    ent = ([("P", Af, F(-1)), ("F", Af, F(1)),
            ("G", Bf, F(1))] + BOX3)
    fails += not check("PH P3 branch_B tent (the opposed "
                       "pair crosses at 0)",
                       node_margin_box(ent, x0, Z), F(0))
    fails += not check("PH C3 branch_B frame at theta0",
                      frame_ok([Bf], x0, Z), True)
    ent = ([("P", Af, F(-1)), ("F", Af, F(1)),
            ("G", Bf, F(1)),
            ("G2", (F(0), F(1), F(0), F(0)), F(1))] + BOX3)
    fails += not check("PH C3 branch_B tent (silent)",
                      node_margin_box(ent, x0, Z), F(0))
    # the mu = 2 faces: the two wall planes DISTINCT (no
    # rational lambda makes x3's wall form proportional to
    # x1's); the sigma-opposed tie (sigmaA = -x3 vs the
    # wall x3 >= 0)
    w1 = (F(1), Z0, Z0, Z0)                # the wall x1 >= 0
    w3 = (Z0, Z0, F(1), Z0)                # the wall x3 >= 0
    lam = [l for l in (F(0), F(-1), F(1), F(2), F(-2),
                       F(-1, 2), F(1, 2))
           if tuple(l * c for c in w1) == w3]
    fails += not check(
        "PH P3 walls' planes DISTINCT (mu = 2: no lambda)",
        lam, [])
    wform = (F(0), F(0), F(1), F(0))            # x3 >= 0
    # p47-1: the want literal is sigmaA = -x3, coefficients
    # (0, 0, -1); run 1's literal (-1, 0, 0) was a
    # want-encoding typo in THIS face (the prediction — the
    # opposed tie — was never in doubt; the computed got
    # (0,0,-1) was already correct). Dated note in the
    # draft's post-run note; no prediction edited.
    fails += not check(
        "PH P3 sigmaA == -w (the opposed tie, mu = 2)",
        (-ONE * wform[0], -ONE * wform[1], -ONE * wform[2]),
        (Z0, Z0, -ONE))
    return fails


def main():
    t0 = time.time()
    fails = 0
    fails += part0()
    fails += partA()
    fails += partB()
    fails += partC()
    fails += partD()
    fails += partE()
    fails += partF()
    fails += partG()
    fails += partH()

    total = len(RESULTS)
    assert total == 482, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 482" % total
    print("count contract: 482 == 482 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
