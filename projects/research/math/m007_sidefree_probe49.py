# M007 probe 49 — THE (lambda48) DIRECTIONAL BINDING-SWITCH
# (the multi-parameter assembly piece 2: the BINDING FAN —
# MP3, the MD2-type two-row specimen whose binding row
# switches with direction; cone1 = the quiet MD1-behavior
# cone (s = t1^2), cone2 = the dying MD2-up-behavior cone
# (s = t1 - 3t2/2 + 3t1t2/2, first-order); the switch ray
# 2t1 = 3t2 = MD1 VERBATIM (R2 = 2*R1); the diagonal =
# MD2 VERBATIM — the MD1/MD2 UNIFICATION: two registry
# walks as two rays of ONE 2-parameter family.)
#
# REGISTRATION: the predictions are FROZEN in
# math/notes/M007-probe49-design-draft.md (commit 0f577ca,
# pre-registration) — the literal table below is the
# mechanical transcription of the draft SS2 closed forms,
# verified by the independent assist (420/420, 2026-11-19).
# This file is committed (registered) BEFORE the run; the
# run output is preserved verbatim.  No silent edits:
# corrections are dated (p49-k) notes.
#
# ENGINE: the FROZEN probe-8 machinery (_load — lp_max,
# frame_ok, dim_of, node_margin_box, restrict, BOX3), the
# probe-39 walk conventions.  The frozen probe-47 record is
# loaded for the MD2-diagonal and MD1-switch-ray recoveries
# (TABS read at RUNTIME — no transcription).
#
# CONVENTIONS: exact Fractions; no randomness; failed runs
# preserved (-runN-CRASH.txt / -runN-FAILED.txt).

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
Z0 = F(0)
ONE = F(1)
TWO = F(2)

# ---------- the check harness (the probe-46/47/48 pattern) --
RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


# ---------- the MP3 family registry (walk conventions) -------
# A = A0 + t1*A1 + t2*A2 (4-tuples); rows (r0, r1, r2):
# const = r0[3] + t1*r1 + t2*r2.
FAM = dict(
    A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
    A2=(Z0, Z0, Z0, Z0), sa=-ONE,
    B0=(ONE, Z0, Z0, Z0), B1=(-ONE, Z0, Z0, -ONE),
    B2=(Z0, Z0, Z0, Z0), sb=-ONE,
    rows=[((ONE, Z0, Z0, Z0), -ONE, Z0),
          ((TWO, Z0, Z0, Z0), Z0, -3 * ONE)],
)
FAMS = ("MP3",)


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
    """The hand-provided slice frames (the draft SS2)."""
    if node == "A":
        return ((Z0, Z0, t1 / (ONE - t1)),
                ((ONE, Z0, Z0), (Z0, ONE, Z0)))
    if node == "B":
        return ((t1 / (ONE - t1), Z0, Z0),
                ((Z0, ONE, Z0), (Z0, Z0, ONE)))
    return ((t1 / (ONE - t1), Z0, t1 / (ONE - t1)),
            ((Z0, ONE, Z0),))


# ---------- the pre-registered table (the draft SS2 canon) ---
def T2(*vals):
    return dict(zip(TSQ, vals))


TABS49 = {
    "MP3": dict(
        root_s=T2(F(1,4),
            F(1,16),
            F(-1,2),
            F(-17,16),
            F(-13,8),
            F(1,16),
            F(1,16),
            F(-1,4),
            F(-23,32),
            F(-19,16),
            F(0),
            F(0),
            F(0),
            F(-3,8),
            F(-3,4),
            F(1,16),
            F(1,16),
            F(1,16),
            F(-1,32),
            F(-5,16),
            F(1,4),
            F(1,4),
            F(1,4),
            F(1,4),
            F(1,8)),
        root_d=T2(3,
            3,
            None,
            None,
            None,
            3,
            3,
            None,
            None,
            None,
            2,
            2,
            2,
            None,
            None,
            3,
            3,
            3,
            None,
            None,
            3,
            3,
            3,
            3,
            3),
        ba_m=T2(F(1,10),
            F(1,28),
            F(-2,7),
            F(-17,28),
            F(-13,14),
            F(1,36),
            F(1,36),
            F(-2,13),
            F(-23,52),
            F(-19,26),
            F(0),
            F(0),
            F(0),
            F(-1,4),
            F(-1,2),
            F(1,28),
            F(1,28),
            F(1,28),
            F(-1,44),
            F(-5,22),
            F(1,6),
            F(1,6),
            F(1,6),
            F(1,6),
            F(1,10)),
        ba_d=T2(2,
            2,
            None,
            None,
            None,
            2,
            2,
            None,
            None,
            None,
            1,
            1,
            1,
            None,
            None,
            2,
            2,
            2,
            None,
            None,
            2,
            2,
            2,
            2,
            2),
        bb_m=T2(F(1,6),
            F(1,12),
            F(-2,3),
            F(-17,12),
            F(-13,6),
            F(1,20),
            F(1,20),
            F(-2,5),
            F(-23,20),
            F(-19,10),
            F(1),
            F(3,4),
            F(1),
            F(-3,4),
            F(-3,2),
            F(1,12),
            F(1,12),
            F(1,12),
            F(-1,12),
            F(-5,6),
            F(1,2),
            F(1,2),
            F(1,2),
            F(1,2),
            F(1,2)),
        bb_d=T2(2,
            2,
            None,
            None,
            None,
            2,
            2,
            None,
            None,
            None,
            2,
            2,
            2,
            None,
            None,
            2,
            2,
            2,
            None,
            None,
            2,
            2,
            2,
            2,
            2),
        ch_m=T2(F(1,6),
            F(1,12),
            F(-2,3),
            F(-17,12),
            F(-13,6),
            F(1,20),
            F(1,20),
            F(-2,5),
            F(-23,20),
            F(-19,10),
            F(3,2),
            F(3,4),
            F(2),
            F(-3,4),
            F(-3,2),
            F(1,12),
            F(1,12),
            F(1,12),
            F(-1,12),
            F(-5,6),
            F(1,2),
            F(1,2),
            F(1,2),
            F(1,2),
            F(1,2)),
        ch_d=T2(1,
            1,
            None,
            None,
            None,
            1,
            1,
            None,
            None,
            None,
            1,
            1,
            1,
            None,
            None,
            1,
            1,
            1,
            None,
            None,
            1,
            1,
            1,
            1,
            1),
    ),
}

# ---------- the root machinery (the probe-47/48 pattern) -----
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


# ---------- P49-0: the th0 anchor (1) -------------------------
def part0():
    print("--- P49-0: s(0,0) == 0 for MP3")
    return 0 + (0 if check("P0 MP3 s(0,0) == 0",
                           root_s(Z0, Z0), Z0) else 1)


# ---------- P49-A: the MP3 walk table (275) -------------------
def partA():
    print("--- P49-A: the MP3 walk table "
          "(11 faces x 25 cells)")
    fails = 0
    tab = TABS49["MP3"]
    for (t1, t2) in TSQ:
        fails += not check(
            "PA MP3 (%s,%s) root s" % (t1, t2),
            root_s(t1, t2), tab["root_s"][(t1, t2)])
        fails += not check(
            "PA MP3 (%s,%s) root dim" % (t1, t2),
            root_dim(t1, t2), tab["root_d"][(t1, t2)])
        for node, mkey, dkey in (("A", "ba_m", "ba_d"),
                                 ("B", "bb_m", "bb_d"),
                                 ("C", "ch_m", "ch_d")):
            fok, d, m = node_faces(node, t1, t2)
            fails += not check(
                "PA MP3 (%s,%s) node %s frame"
                % (t1, t2, node), fok, True)
            fails += not check(
                "PA MP3 (%s,%s) node %s dim"
                % (t1, t2, node), d, tab[dkey][(t1, t2)])
            fails += not check(
                "PA MP3 (%s,%s) node %s margin"
                % (t1, t2, node), m, tab[mkey][(t1, t2)])
    return fails


# ---------- P49-B: the composites and ray faces (33) -----------
def partB():
    print("--- P49-B: the census composites and ray faces "
          "(the draft SS4-SS5)")
    fails = 0
    cone1 = [(a, b) for (a, b) in TSQ if 2 * a >= 3 * b]
    cone2 = [(a, b) for (a, b) in TSQ if 2 * a < 3 * b]

    def r1f(t1):
        return t1 * t1 / (ONE - t1)

    def r2f(t1, t2):
        return 2 * t1 / (ONE - t1) - 3 * t2

    # (1) the film-EMPTY census: exactly 10 cells
    fails += not check(
        "PB the film-EMPTY census: exactly 10 cells",
        len([c for c in TSQ
             if eng("root_d", *c) is None]), 10)
    # (2) s < 0 iff the film EMPTY
    fails += not check(
        "PB s < 0 iff the film EMPTY (the 15/10 law)",
        all((eng("root_s", a, b) < Z0)
            == (eng("root_d", a, b) is None)
            for (a, b) in TSQ), True)
    # (3) s = t1^2 on cone1
    fails += not check(
        "PB s = t1^2 on ALL cone1 cells (the quiet cone)",
        all(eng("root_s", a, b) == a * a
            for (a, b) in cone1), True)
    # (4) s = the dying form on cone2
    fails += not check(
        "PB s = t1 - 3t2/2 + 3t1t2/2 on ALL cone2 cells "
        "(the dying cone)",
        all(eng("root_s", a, b)
            == a - 3 * b / 2 + 3 * a * b / 2
            for (a, b) in cone2), True)
    # (5)/(6) the binding-cap law
    fails += not check(
        "PB the BINDING-CAP law: r2 >= r1 on cone1",
        all(r2f(a, b) >= r1f(a)
            for (a, b) in cone1 if a != Z0), True)
    fails += not check(
        "PB the BINDING-CAP law: r2 <= r1 on cone2",
        all(r2f(a, b) <= r1f(a)
            for (a, b) in cone2 if a != Z0), True)
    # (7) margins defined at all 25 (the None-dim face)
    fails += not check(
        "PB margins DEFINED at all 25 cells "
        "(None dims, defined margins)",
        all(eng("ba_m", a, b) is not None
            and eng("bb_m", a, b) is not None
            and eng("ch_m", a, b) is not None
            for (a, b) in TSQ), True)
    # (8) bb fires depth-1: 23/24 grid cells (the far
    # amplitude artifact (0,-1/2) named)
    fails += not check(
        "PB bb_m fires at depth 1 (23/24 grid cells; "
        "(0,-1/2) the far-amplitude artifact = 1)",
        eng("bb_m", Z0, Z0) == ONE
        and all(eng("bb_m", a, b) < ONE
                for (a, b) in TSQ
                if (a, b) != (Z0, Z0)
                and (a, b) != (Z0, F(-1, 2))), True)
    # (9) the per-ray firing along (0,-1)
    fails += not check(
        "PB bb_m fires along the ray (0,-1) at small "
        "amplitude (the per-ray criterion)",
        all(eng("bb_m", Z0, -s) < ONE
            for s in (F(1, 6), F(1, 4))), True)
    # (10) ch fires at all 24 nonzero cells
    fails += not check(
        "PB ch_m < 2 at all 24 nonzero cells",
        eng("ch_m", Z0, Z0) == TWO
        and all(eng("ch_m", a, b) < TWO
                for (a, b) in TSQ
                if (a, b) != (Z0, Z0)), True)
    # (11) the cone1 drift law
    fails += not check(
        "PB the cone1 drift law: ch_m = t1^2/(1-t1) "
        "(the MD1-type second-order drift)",
        all(eng("ch_m", a, b) == r1f(a)
            for (a, b) in cone1 if a != Z0), True)
    # (12) the cone2 drift law
    fails += not check(
        "PB the cone2 drift law: ch_m = 2t1/(1-t1) - 3t2 "
        "(the first-order drift)",
        all(eng("ch_m", a, b) == r2f(a, b)
            for (a, b) in cone2), True)
    # the ray faces: 7 rays x (2 exact root_s amplitudes +
    # the small-amplitude bb firing)
    RAYS = ((ONE, Z0, "cone1"), (ONE, -ONE, "cone1"),
            (Z0, -ONE, "cone1"), (Z0, ONE, "cone2"),
            (ONE, TWO, "cone2"), (-ONE, ONE, "cone2"),
            (3 * ONE, TWO * ONE, "switch"))
    for (d1, d2, kind) in RAYS:
        for s in (F(1, 6), F(1, 4)):
            t1, t2 = s * d1, s * d2
            if kind == "cone1" or kind == "switch":
                want = t1 * t1
            else:
                want = t1 - 3 * t2 / 2 + 3 * t1 * t2 / 2
            fails += not check(
                "PB ray (%s,%s) s=%s root_s (%s) == the "
                "closed form" % (d1, d2, s, kind),
                eng("root_s", t1, t2), want)
        fails += not check(
            "PB ray (%s,%s) bb_m fires at s=1/6 (%s)"
            % (d1, d2, kind),
            eng("bb_m", Z0, Z0) == ONE
            and eng("bb_m", d1 / 6, d2 / 6) < ONE, True)
    return fails


# ---------- P49-C: the diagonal == frozen MD2 (40) -------------
def partC():
    print("--- P49-C: the diagonal recovery — the MP3 engine "
          "vs the FROZEN probe-47 MD2 tables")
    fails = 0
    md2 = P47.TABS["MD2"]
    for t in TS:
        for face in ("root_s", "root_d", "ba_m", "ba_d",
                     "bb_m", "bb_d", "ch_m", "ch_d"):
            fails += not check(
                "PC %s t=%s == frozen MD2" % (face, t),
                eng(face, t, t), md2[face][t])
    return fails


# ---------- P49-D: the switch ray == frozen MD1 (32) ------------
def partD():
    print("--- P49-D: the switch-ray recovery — the MP3 "
          "engine at (3s/2, s) vs the FROZEN probe-47 "
          "MD1 tables")
    fails = 0
    md1 = P47.TABS["MD1"]
    for s in (F(1, 6), F(-1, 6), F(1, 3), F(-1, 3)):
        t1, t2 = 3 * s / 2, s
        for face in ("root_s", "root_d", "ba_m", "ba_d",
                     "bb_m", "bb_d", "ch_m", "ch_d"):
            fails += not check(
                "PD %s s=%s (t=%s) == frozen MD1"
                % (face, s, t1),
                eng(face, t1, t2), md1[face][t1])
    return fails


def main():
    t0 = time.time()
    fails = 0
    fails += part0()
    fails += partA()
    fails += partB()
    fails += partC()
    fails += partD()

    total = len(RESULTS)
    assert total == 381, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 381" % total
    print("count contract: 381 == 381 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
