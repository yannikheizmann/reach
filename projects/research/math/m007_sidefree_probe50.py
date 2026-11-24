# M007 sidefree probe 50 — the (lambda49) unit: MP4, the
# THREE-ROW / MIXED-SLOPE BINDING FAN (the multi-row >= 3
# specimen).
#
# Registered predictions: math/notes/M007-probe50-design-draft.md
# (committed BEFORE this probe's registration; its section-2
# canon, including the dated r3-vacuity precision note).
# Verified THREE ways before registration: pass-1 twice-hand
# (the draft section-5 log), pass-2 the p50 assist 437/437
# (independent engine), pass-3 the genuine second hand
# ses_e0d3c2579ffe... VERIFIED (all six tasks, zero
# mismatches, own engine).
#
# Family MP4 (the draft section-1 conventions, the (lambda44)
# frozen walk conventions verbatim):
#   A = (1-t1)x3 - t1           (sa = -1)
#   B = (1-t1)x1 - t1           (sb = -1)
#   rows (constant-shift only):
#     R1: x1 - t1  >= 0   (wall t1;    coeff 1)
#     R2: 2x1 - 3t2 >= 0  (wall 3t2/2; coeff 2)
#     R3: x1 + 2t2 >= 0   (wall -2t2;  coeff 1; MIXED slope)
#   box [-2,2]^3; grid TS x TS; th0 = (0,0);
#   hi := t1/(1-t1).
#
# The registered law faces (the draft sections 0/2/4):
#   s = t1 - (1-t1)*max(t1, 3t2/2, -2t2); film empty iff
#   w > hi (18 cells); ba_m = min(v1,v2,v3) — the GENERAL TENT
#   LAW (on-grid wall agreement grid-only: the (2/5,17/60)
#   undercut); bb_m = min(1, kept-min(r1,r2,r3)) with the
#   per-t value-based vacuity (r1 vacuous iff t1=0; r3
#   ADDITIONALLY vacuous at (1/2,-1/2), the degenerate w=hi
#   cell — the draft's dated precision note); ch_m = 2 at
#   th0 else kept-min; bb_m == ch_m at all 24 off-th0; the
#   HONEST half-diagonal MD2 anchor (t in {0,1/4,1/2};
#   t<0 NOT MD2: R3 binds, s = 3t-2t^2).
#
# COUNT CONTRACT (static audit, recomputed from this code
# BEFORE the run): P50-0 = 1; P50-A = 25 x 11 = 275;
# P50-B = 32 (3 law prelims + 8 binding census + 3 cone
# forms + 11 composites + 7 kept-min/vacuity faces);
# P50-C = 26; P50-D = 9 x 4 = 36; P50-E = 3.
# TOTAL = 373.

import importlib.util
import os
import time
from fractions import Fraction as F

Z0 = F(0)
ONE = F(1)
TWO = F(2)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HERE = os.path.dirname(os.path.abspath(__file__))
P8 = _load("m007p8", os.path.join(HERE, "m007_sidefree_probe8.py"))
P47 = _load("m007p47",
            os.path.join(HERE, "m007_sidefree_probe47.py"))

lp_max = P8.P7.lp_max
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
restrict = P8.P7.restrict

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSQ = [(a, b) for a in TS for b in TS]
BOX3 = P8.P7.M.box_entries(3)

# ---------- the check harness (the probe-46..49 pattern) --
RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


# ---------- the MP4 family registry (walk conventions) -----
# A = A0 + t1*A1 + t2*A2 (4-tuples); rows (r0, r1, r2):
# const = r0[3] + t1*r1 + t2*r2.  A/B identical to MP3 (the
# same sigma-stratum); THREE rows incl. the mixed-slope R3.
FAM = dict(
    A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
    A2=(Z0, Z0, Z0, Z0), sa=-ONE,
    B0=(ONE, Z0, Z0, Z0), B1=(-ONE, Z0, Z0, -ONE),
    B2=(Z0, Z0, Z0, Z0), sb=-ONE,
    rows=[((ONE, Z0, Z0, Z0), -ONE, Z0),
          ((TWO, Z0, Z0, Z0), Z0, -3 * ONE),
          ((ONE, Z0, Z0, Z0), Z0, 2 * ONE)],
)
FAMS = ("MP4",)


def forms(t1, t2):
    f = FAM
    Af = tuple(f["A0"][i] + t1 * f["A1"][i] + t2 * f["A2"][i]
               for i in range(4))
    Bf = tuple(f["B0"][i] + t1 * f["B1"][i] + t2 * f["B2"][i]
               for i in range(4))
    rfs = [tuple(r0[i] if i < 3 else r0[3] + t1 * r1 + t2 * r2
                 for i in range(4))
           for (r0, r1, r2) in f["rows"]]
    return Af, Bf, rfs


def frames(node, t1, t2):
    """The hand-provided slice frames (identical to MP3: the
    shared sigma-stratum; the draft section-1)."""
    if node == "A":
        return ((Z0, Z0, t1 / (ONE - t1)),
                ((ONE, Z0, Z0), (Z0, ONE, Z0)))
    if node == "B":
        return ((t1 / (ONE - t1), Z0, Z0),
                ((Z0, ONE, Z0), (Z0, Z0, ONE)))
    return ((t1 / (ONE - t1), Z0, t1 / (ONE - t1)),
            ((Z0, ONE, Z0),))


# ---------- the pre-registered table (the draft SS2 canon) --
def T2(*vals):
    return dict(zip(TSQ, vals))


TABS50 = {
    "MP4": dict(
        root_s=T2(F(-2), F(-5, 4), F(-1, 2), F(-17, 16), F(-13, 8),
                  F(-3, 2), F(-7, 8), F(-1, 4), F(-23, 32), F(-19, 16),
                  F(-1), F(-1, 2), Z0, F(-3, 8), F(-3, 4),
                  F(-1, 2), F(-1, 8), F(1, 16), F(-1, 32), F(-5, 16),
                  Z0, F(1, 4), F(1, 4), F(1, 4), F(1, 8)),
        root_d=T2(None, None, None, None, None,
                  None, None, None, None, None,
                  None, None, TWO, None, None,
                  None, None, 3, None, None,
                  TWO, 3, 3, 3, 3),
        ba_m=T2(F(-4, 5), F(-1, 2), F(-2, 7), F(-17, 28), F(-13, 14),
                F(-2, 3), F(-7, 18), F(-2, 13), F(-23, 52), F(-19, 26),
                F(-1, 2), F(-1, 4), Z0, F(-1, 4), F(-1, 2),
                F(-2, 7), F(-1, 14), F(1, 28), F(-1, 44), F(-5, 22),
                Z0, F(1, 6), F(1, 6), F(1, 6), F(1, 10)),
        ba_d=T2(None, None, None, None, None,
                None, None, None, None, None,
                None, None, ONE, None, None,
                None, None, TWO, None, None,
                ONE, TWO, TWO, TWO, TWO),
        bb_m=T2(F(-4, 3), F(-5, 6), F(-2, 3), F(-17, 12), F(-13, 6),
                F(-6, 5), F(-7, 10), F(-2, 5), F(-23, 20), F(-19, 10),
                F(-1), F(-1, 2), ONE, F(-3, 4), F(-3, 2),
                F(-2, 3), F(-1, 6), F(1, 12), F(-1, 12), F(-5, 6),
                F(1, 2), F(1, 2), F(1, 2), F(1, 2), F(1, 2)),
        bb_d=T2(None, None, None, None, None,
                None, None, None, None, None,
                None, None, TWO, None, None,
                None, None, TWO, None, None,
                TWO, TWO, TWO, TWO, TWO),
        ch_m=T2(F(-4, 3), F(-5, 6), F(-2, 3), F(-17, 12), F(-13, 6),
                F(-6, 5), F(-7, 10), F(-2, 5), F(-23, 20), F(-19, 10),
                F(-1), F(-1, 2), TWO, F(-3, 4), F(-3, 2),
                F(-2, 3), F(-1, 6), F(1, 12), F(-1, 12), F(-5, 6),
                F(1, 2), F(1, 2), F(1, 2), F(1, 2), F(1, 2)),
        ch_d=T2(None, None, None, None, None,
                None, None, None, None, None,
                None, None, ONE, None, None,
                None, None, ONE, None, None,
                ONE, ONE, ONE, ONE, ONE),
    ),
}

# ---------- the root machinery (the probe-47/48/49 pattern) -
def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def root_s(t1, t2):
    """s = max over rows-intersect-box of min(sigmaA, sigmaB);
    the 4-var epigraph LP; defined even when negative."""
    f = FAM
    Af, Bf, rfs = forms(t1, t2)
    rowA = ((f["sa"] * Af[0], f["sa"] * Af[1], f["sa"] * Af[2],
             F(-1)), -f["sa"] * Af[3])
    rowB = ((f["sb"] * Bf[0], f["sb"] * Bf[1], f["sb"] * Bf[2],
             F(-1)), -f["sb"] * Bf[3])
    wall_rows = [((rf[0], rf[1], rf[2], F(0)), -rf[3])
                 for rf in rfs]
    cons = [rowA, rowB] + wall_rows + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def root_dim(t1, t2):
    f = FAM
    Af, Bf, rfs = forms(t1, t2)
    ent = ([("A", Af, f["sa"]), ("B", Bf, f["sb"])]
           + [("R%d" % i, rf, F(1)) for i, rf in
              enumerate(rfs)] + BOX3)
    return dim_of(ent, 3)


def node_faces(node, t1, t2):
    """(frame_ok_face, dim, margin) for the node."""
    f = FAM
    Af, Bf, rfs = forms(t1, t2)
    x0, Z = frames(node, t1, t2)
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


def eng(face, t1, t2):
    if face == "root_s":
        return root_s(t1, t2)
    if face == "root_d":
        return root_dim(t1, t2)
    node = {"ba_m": "A", "ba_d": "A", "bb_m": "B",
            "bb_d": "B", "ch_m": "C", "ch_d": "C"}[face]
    fok, d, m = node_faces(node, t1, t2)
    return d if face.endswith("_d") else m


# ---------- the law forms (the draft SS2; PREDICTION side) --
def walls(t1, t2):
    return (t1, 3 * t2 / 2, -2 * t2)


def vforms(t1, t2):
    return (t1 * t1 / (TWO - t1),
            (2 * t1 - 3 * t2 + 3 * t1 * t2) / (3 - t1),
            (t1 + 2 * t2 - 2 * t1 * t2) / (TWO - t1))


def rkept(t1, t2):
    hi = t1 / (ONE - t1)
    out = []
    if t1 != 0:
        out.append(t1 * t1 / (ONE - t1))
    r2 = 2 * hi - 3 * t2
    r3 = hi + 2 * t2
    if r2 != 0:
        out.append(r2)
    if r3 != 0:
        out.append(r3)
    return out


def bindset(t1, t2):
    w = walls(t1, t2)
    m = max(w)
    return frozenset(k + 1 for k in range(3) if w[k] == m)


# ---------- P50-0: the th0 anchor (1) -------------------------
def part0():
    print("--- P50-0: s(0,0) == 0 for MP4")
    return 0 + (0 if check("P0 MP4 s(0,0) == 0",
                           root_s(Z0, Z0), Z0) else 1)


# ---------- P50-A: the MP4 walk table (275) -------------------
def partA():
    print("--- P50-A: the MP4 walk table "
          "(11 faces x 25 cells)")
    fails = 0
    tab = TABS50["MP4"]
    for (t1, t2) in TSQ:
        fails += not check(
            "PA MP4 (%s,%s) root s" % (t1, t2),
            root_s(t1, t2), tab["root_s"][(t1, t2)])
        fails += not check(
            "PA MP4 (%s,%s) root dim" % (t1, t2),
            root_dim(t1, t2), tab["root_d"][(t1, t2)])
        for node, mkey, dkey in (("A", "ba_m", "ba_d"),
                                 ("B", "bb_m", "bb_d"),
                                 ("C", "ch_m", "ch_d")):
            fok, d, m = node_faces(node, t1, t2)
            fails += not check(
                "PA MP4 (%s,%s) node %s frame"
                % (t1, t2, node), fok, True)
            fails += not check(
                "PA MP4 (%s,%s) node %s dim"
                % (t1, t2, node), d, tab[dkey][(t1, t2)])
            fails += not check(
                "PA MP4 (%s,%s) node %s margin"
                % (t1, t2, node), m, tab[mkey][(t1, t2)])
    return fails


# ---------- P50-B: the composites (25) ------------------------
def partB():
    print("--- P50-B: the census composites and law faces "
          "(the draft SS2/SS4)")
    fails = 0
    # (1) the film-EMPTY census: exactly 18 cells
    fails += not check(
        "PB the film-EMPTY census: exactly 18 cells",
        len([c for c in TSQ
             if eng("root_d", *c) is None]), 18)
    # (2) s < 0 iff the film EMPTY
    fails += not check(
        "PB s < 0 iff the film EMPTY (the 18/7 law)",
        all((eng("root_s", a, b) < Z0)
            == (eng("root_d", a, b) is None)
            for (a, b) in TSQ), True)
    # (3) the single-form s law at all 25
    fails += not check(
        "PB s = t1-(1-t1)*max(walls) at all 25 "
        "(the single-form law)",
        all(eng("root_s", a, b)
            == a - (ONE - a) * max(walls(a, b))
            for (a, b) in TSQ), True)
    # (4) the binding census (8 aggregate faces)
    cen = {}
    for c in TSQ:
        cen.setdefault(bindset(*c), []).append(c)
    fails += not check(
        "PB binding census: R1 pure at exactly 3 cells",
        cen.get(frozenset((1,)), None)
        == [(F(1, 4), Z0), (F(1, 2), Z0),
            (F(1, 2), F(1, 4))], True)
    fails += not check(
        "PB binding census: R2 pure at exactly 9 cells",
        len(cen.get(frozenset((2,)), [])), 9)
    fails += not check(
        "PB binding census: R3 pure at exactly 9 cells",
        len(cen.get(frozenset((3,)), [])), 9)
    fails += not check(
        "PB binding census: R2~R3 ties at exactly 2 cells "
        "(t2=0, t1<0)",
        cen.get(frozenset((2, 3)), None)
        == [(F(-1, 2), Z0), (F(-1, 4), Z0)], True)
    fails += not check(
        "PB binding census: the R1=R3 identical-rows tie at "
        "exactly 1 cell",
        cen.get(frozenset((1, 3)), None)
        == [(F(1, 2), F(-1, 4))], True)
    fails += not check(
        "PB binding census: the three-way tie exactly at th0",
        cen.get(frozenset((1, 2, 3)), None)
        == [(Z0, Z0)], True)
    fails += not check(
        "PB binding census: NO R1~R2 tie cell on the grid",
        cen.get(frozenset((1, 2)), []), [])
    fails += not check(
        "PB binding census: 3+9+9+2+1+1 = 25 total",
        sum(len(v) for v in cen.values()), 25)
    # (5)-(7) the per-cone pure-cell s forms
    fails += not check(
        "PB s = t1^2 on ALL R1-pure cells",
        all(eng("root_s", a, b) == a * a
            for (a, b) in cen[frozenset((1,))]), True)
    fails += not check(
        "PB s = t1-3t2/2+3t1t2/2 on ALL R2-pure cells",
        all(eng("root_s", a, b)
            == a - 3 * b / 2 + 3 * a * b / 2
            for (a, b) in cen[frozenset((2,))]), True)
    fails += not check(
        "PB s = t1+2t2-2t1t2 on ALL R3-pure cells",
        all(eng("root_s", a, b) == a + 2 * b - 2 * a * b
            for (a, b) in cen[frozenset((3,))]), True)
    # (8) the TENT LAW: ba_m = min(v1,v2,v3) at all 25
    fails += not check(
        "PB the TENT LAW: ba_m = min(v1,v2,v3) at all 25",
        all(eng("ba_m", a, b) == min(vforms(a, b))
            for (a, b) in TSQ), True)
    # (9) the ON-GRID WALL AGREEMENT (grid-only per the
    # draft's (lambda48) refinement; P50-E the off-grid face)
    fails += not check(
        "PB the ON-GRID wall agreement: the tent-min is "
        "attained ON the region-binding wall at every cell",
        all(min(vforms(a, b)[k - 1] for k in bindset(a, b))
            == min(vforms(a, b)) for (a, b) in TSQ), True)
    # (10) the bb composite: min(1, kept) with value-based
    # vacuity (incl. the r3 drop at (1/2,-1/2))
    fails += not check(
        "PB bb_m = min(1, kept-min(r's)) at all 25 "
        "(value-based vacuity)",
        all(eng("bb_m", a, b)
            == min([ONE] + rkept(a, b))
            for (a, b) in TSQ), True)
    # (11) bb_m < 1 at all 24 off-th0 (NO far-amplitude
    # artifact; MP3's (0,-1/2) artifact killed by the r3 cap)
    fails += not check(
        "PB bb_m < 1 at ALL 24 off-th0 cells",
        all(eng("bb_m", a, b) < ONE
            for (a, b) in TSQ
            if (a, b) != (Z0, Z0)), True)
    # (12) bb_m == ch_m at all 24 off-th0
    fails += not check(
        "PB bb_m == ch_m at ALL 24 off-th0 cells "
        "(the machine-composite face)",
        all(eng("bb_m", a, b) == eng("ch_m", a, b)
            for (a, b) in TSQ
            if (a, b) != (Z0, Z0)), True)
    # (13) th0: bb_m = 1, ch_m = 2 (the only divergence)
    fails += not check(
        "PB th0: bb_m = 1 and ch_m = 2",
        eng("bb_m", Z0, Z0) == ONE
        and eng("ch_m", Z0, Z0) == TWO, True)
    # (14) margins DEFINED at all 25 (None dims only)
    fails += not check(
        "PB margins DEFINED at all 25 cells",
        all(eng("ba_m", a, b) is not None
            and eng("bb_m", a, b) is not None
            and eng("ch_m", a, b) is not None
            for (a, b) in TSQ), True)
    # (15)-(17) the dim laws at the 7 nonempty cells
    nonz = [c for c in TSQ if eng("root_d", *c) is not None]
    fails += not check(
        "PB ba_d = 1 iff w == hi (the 2 degenerate cells), "
        "else 2, at the 7 nonempty",
        all(eng("ba_d", a, b)
            == (ONE if max(walls(a, b))
                == a / (ONE - a) else TWO)
            for (a, b) in nonz), True)
    fails += not check(
        "PB bb_d = 2 at the 7 nonempty cells",
        all(eng("bb_d", a, b) == TWO for (a, b) in nonz),
        True)
    fails += not check(
        "PB ch_d = 1 at the 7 nonempty cells",
        all(eng("ch_d", a, b) == ONE for (a, b) in nonz),
        True)
    # (18) root_d: 2 at the w==hi pair, 3 at the other five
    fails += not check(
        "PB root_d = 2 at (0,0),(1/2,-1/2) and 3 at the "
        "other five nonempty",
        all(eng("root_d", a, b)
            == (TWO if max(walls(a, b))
                == a / (ONE - a) else 3)
            for (a, b) in nonz), True)
    # (19)-(25): the kept-min census faces
    fails += not check(
        "PB r2 = 0 on the grid ONLY at th0",
        all((2 * a / (ONE - a) - 3 * b == 0)
            == ((a, b) == (Z0, Z0)) for (a, b) in TSQ),
        True)
    fails += not check(
        "PB r3 = 0 on the grid at th0 AND (1/2,-1/2) only "
        "(the dated precision note)",
        all((a / (ONE - a) + 2 * b == 0)
            == ((a, b) in ((Z0, Z0), (F(1, 2), F(-1, 2))))
            for (a, b) in TSQ), True)
    fails += not check(
        "PB kept-min < 1 at all 24 off-th0 (bb_m == ch_m "
        "core)",
        all(min(rkept(a, b)) < ONE
            for (a, b) in TSQ
            if (a, b) != (Z0, Z0)), True)
    fails += not check(
        "PB ch_m = kept-min off th0 (the box caps never "
        "bind on the grid)",
        all(eng("ch_m", a, b) == min(rkept(a, b))
            for (a, b) in TSQ
            if (a, b) != (Z0, Z0)), True)
    fails += not check(
        "PB the bb cap '1' is the t-independent sigmaA "
        "crossing at th0",
        eng("bb_m", Z0, Z0) == ONE
        and not rkept(Z0, Z0), True)
    fails += not check(
        "PB the vacuous-row drop at (1/2,-1/2): bb_m = 1/2 "
        "via r1 (r3 dropped), NOT 0",
        eng("bb_m", F(1, 2), F(-1, 2)) == F(1, 2)
        and F(1, 2) in rkept(F(1, 2), F(-1, 2))
        and len(rkept(F(1, 2), F(-1, 2))) == 2, True)
    fails += not check(
        "PB ba_m = 0 at (1/2,-1/2) via v3 = 0 (the "
        "degenerate crossing)",
        eng("ba_m", F(1, 2), F(-1, 2)) == Z0
        and vforms(F(1, 2), F(-1, 2))[2] == Z0, True)
    return fails


# ---------- P50-C: the half-diagonal == frozen MD2 (26) -------
def partC():
    print("--- P50-C: the HONEST half-diagonal recovery — "
          "the MP4 engine vs the FROZEN probe-47 MD2 tables "
          "(t in {0,1/4,1/2}); the t<0 diagonal NOT MD2")
    fails = 0
    md2 = P47.TABS["MD2"]
    for t in (Z0, F(1, 4), F(1, 2)):
        for face in ("root_s", "root_d", "ba_m", "ba_d",
                     "bb_m", "bb_d", "ch_m", "ch_d"):
            fails += not check(
                "PC %s t=%s == frozen MD2" % (face, t),
                eng(face, t, t), md2[face][t])
    # the honest negative claim: R3 binds on the t<0 diagonal
    for t in (F(-1, 2), F(-1, 4)):
        fails += not check(
            "PC t=%s NOT MD2: s = 3t-2t^2 (R3 binds)" % t,
            eng("root_s", t, t), 3 * t - 2 * t * t)
    return fails


# ---------- P50-D: the ray / jet faces (36) -------------------
def partD():
    print("--- P50-D: the ray faces — 9 rays x (2 root_s "
          "amplitudes + the bb jet face + the ch face)")
    fails = 0
    RAYS = ((ONE, Z0, "cone1"), (TWO, ONE, "cone1"),
            (Z0, ONE, "cone2"), (ONE, TWO, "cone2"),
            (Z0, -ONE, "cone3"), (-ONE, -ONE, "cone3"),
            (3 * ONE, TWO, "switch12"),
            (TWO, -ONE, "switch13a"),
            (-TWO, ONE, "switch13b"))
    for (d1, d2, kind) in RAYS:
        for s in (F(1, 6), F(1, 4)):
            t1, t2 = s * d1, s * d2
            if kind in ("cone1", "switch12", "switch13a"):
                want = t1 * t1
            elif kind in ("cone2", "switch13b"):
                want = t1 - 3 * t2 / 2 + 3 * t1 * t2 / 2
            else:
                want = t1 + 2 * t2 - 2 * t1 * t2
            fails += not check(
                "PD ray (%s,%s) s=%s root_s (%s) == the "
                "closed form" % (d1, d2, s, kind),
                eng("root_s", t1, t2), want)
        t1, t2 = F(1, 6) * d1, F(1, 6) * d2
        jet = min(Z0, 2 * d1 - 3 * d2, 2 * d1 + 2 * d2)
        if jet < Z0:
            fails += not check(
                "PD ray (%s,%s) bb_m fires FIRST-ORDER at "
                "s=1/6 (jet %s)" % (d1, d2, jet),
                eng("bb_m", t1, t2) < ONE, True)
        else:
            fails += not check(
                "PD ray (%s,%s) QUIET: bb_m second-order "
                "via r1 (jet = 0)" % (d1, d2),
                eng("bb_m", t1, t2)
                == t1 * t1 / (ONE - t1), True)
        fails += not check(
            "PD ray (%s,%s) ch_m < 2 at s=1/6 (depth-2 "
            "corroborated)" % (d1, d2),
            eng("ch_m", t1, t2) < TWO, True)
    return fails


# ---------- P50-E: the off-grid undercut (3) -------------------
def partE():
    print("--- P50-E: the OFF-GRID undercut at (2/5, 17/60) "
          "— the min-law general, the wall agreement "
          "grid-only (the (lambda48) refinement)")
    fails = 0
    a, b = F(2, 5), F(17, 60)
    v1, v2, v3 = vforms(a, b)
    fails += not check(
        "PE off-grid ba_m = v1 = 1/10 (the tent-min row != "
        "the region-binding row)",
        eng("ba_m", a, b) == v1 == F(1, 10), True)
    fails += not check(
        "PE off-grid: cone2-REGION cell (w = 17/40, row 2) "
        "with v1 < v2 = 29/260",
        max(walls(a, b)) == 3 * b / 2
        and v1 < v2 == F(29, 260), True)
    fails += not check(
        "PE off-grid: the single-form s law holds there too",
        eng("root_s", a, b)
        == a - (ONE - a) * max(walls(a, b)), True)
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

    total = len(RESULTS)
    assert total == 373, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 373" % total
    print("count contract: 373 == 373 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
