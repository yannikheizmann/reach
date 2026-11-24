# M007 probe 48 — THE (lambda47) MULTI-PARAMETER ASSEMBLY
# (GAP B piece 1: the projection lemma P1, the jet-cone
# lemma P2, the assembled per-direction census P3 — machine
# corroboration over two genuine 2-parameter d=3 specimens:
# MP1 the corner lift (mu = 2), MP2 the tied-pair split
# (mu = 1, the MD3 re-parameterization).
#
# REGISTRATION: the predictions are FROZEN in
# math/notes/M007-probe48-design-draft.md (commit bdf9976,
# pre-registration) — the literal tables below are the
# mechanical transcription of the draft SS3/SS4 closed
# forms, verified by the independent assist (631/631,
# 2026-11-19).  This file is committed (registered) BEFORE
# the run; the run output is preserved verbatim.  No silent
# edits: corrections are dated (p48-k) notes.
#
# ENGINE: the FROZEN probe-8 machinery (_load — lp_max,
# frame_ok, dim_of, node_margin_box, restrict, BOX3), the
# probe-39 walk conventions (rows are entries-only caps,
# never domain; the box is domain AND entries; per-t
# value-based vacuity).  The frozen probe-47 record is
# loaded for the MD3 diagonal recovery (TABS read at
# RUNTIME — no transcription).
#
# CONVENTIONS: exact Fractions; no randomness; no
# brute-force grids beyond the registered TS x TS; failed
# runs preserved (-runN-CRASH.txt / -runN-FAILED.txt).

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

# ---------- the check harness (the probe-46/47 convention) --
RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


# ---------- the 2-parameter family registry -----------------
# A0 + t1*A1 + t2*A2 (4-tuples (c1,c2,c3,const)); rows
# (r0 4-tuple, r1, r2 const-shifts); sa/sb the sigma signs.
FAM = {
    "MP1": dict(
        A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
        A2=(Z0, Z0, Z0, Z0), sa=-ONE,
        B0=(ONE, Z0, Z0, Z0), B1=(Z0, Z0, Z0, Z0),
        B2=(-ONE, Z0, Z0, -ONE), sb=-ONE,
        rows=[((Z0, Z0, ONE, Z0), -ONE, Z0),
              ((ONE, Z0, Z0, Z0), Z0, -ONE)]),
    "MP2": dict(
        A0=(Z0, Z0, ONE, Z0), A1=(Z0, Z0, -ONE, -ONE),
        A2=(Z0, Z0, Z0, Z0), sa=-ONE,
        B0=(ONE, Z0, Z0, Z0), B1=(Z0, Z0, Z0, Z0),
        B2=(Z0, Z0, Z0, -ONE), sb=-ONE,
        rows=[((ONE, Z0, Z0, Z0), -ONE, Z0),
              ((-ONE, Z0, Z0, Z0), Z0, ONE)]),
}
FAMS = ("MP1", "MP2")


def forms(fam, t1, t2):
    f = FAM[fam]
    Af = tuple(f["A0"][i] + t1 * f["A1"][i] + t2 * f["A2"][i]
               for i in range(4))
    Bf = tuple(f["B0"][i] + t1 * f["B1"][i] + t2 * f["B2"][i]
               for i in range(4))
    rfs = [tuple(r0[i] if i < 3 else r0[3] + t1 * r1 + t2 * r2
                 for i in range(4))
           for (r0, r1, r2) in f["rows"]]
    return Af, Bf, rfs


def frames(fam, node, t1, t2):
    """The hand-provided slice frames (the draft SS3/SS4)."""
    if fam == "MP1":
        if node == "A":
            return ((Z0, Z0, t1 / (ONE - t1)),
                    ((ONE, Z0, Z0), (Z0, ONE, Z0)))
        if node == "B":
            return ((t2 / (ONE - t2), Z0, Z0),
                    ((Z0, ONE, Z0), (Z0, Z0, ONE)))
        return ((t2 / (ONE - t2), Z0, t1 / (ONE - t1)),
                ((Z0, ONE, Z0),))
    if node == "A":
        return ((Z0, Z0, t1 / (ONE - t1)),
                ((ONE, Z0, Z0), (Z0, ONE, Z0)))
    if node == "B":
        return ((t2, Z0, Z0),
                ((Z0, ONE, Z0), (Z0, Z0, ONE)))
    return ((t2, Z0, t1 / (ONE - t1)), ((Z0, ONE, Z0),))


# ---------- the pre-registered tables (the draft SS3/SS4) ----
def T2(*vals):
    return dict(zip(TSQ, vals))


TABS48 = {
    "MP1": dict(
        root_s=T2(F(1,4),
            F(1,16),
            F(0),
            F(1,16),
            F(1,4),
            F(1,16),
            F(1,16),
            F(0),
            F(1,16),
            F(1,16),
            F(0),
            F(0),
            F(0),
            F(0),
            F(0),
            F(1,16),
            F(1,16),
            F(0),
            F(1,16),
            F(1,16),
            F(1,4),
            F(1,16),
            F(0),
            F(1,16),
            F(1,4)),
        root_d=T2(3,
            3,
            2,
            3,
            3,
            3,
            3,
            2,
            3,
            3,
            2,
            2,
            1,
            2,
            2,
            3,
            3,
            2,
            3,
            3,
            3,
            3,
            2,
            3,
            3),
        ba_m=T2(F(1,10),
            F(1,36),
            F(0),
            F(1,28),
            F(1,6),
            F(1,20),
            F(1,36),
            F(0),
            F(1,28),
            F(1,20),
            F(1,10),
            F(1,36),
            F(0),
            F(1,28),
            F(1,6),
            F(1,12),
            F(1,36),
            F(0),
            F(1,28),
            F(1,12),
            F(1,10),
            F(1,36),
            F(0),
            F(1,28),
            F(1,6)),
        ba_d=T2(2,
            2,
            1,
            2,
            2,
            2,
            2,
            1,
            2,
            2,
            2,
            2,
            1,
            2,
            2,
            2,
            2,
            1,
            2,
            2,
            2,
            2,
            1,
            2,
            2),
        bb_m=T2(F(1,10),
            F(1,20),
            F(1,10),
            F(1,12),
            F(1,10),
            F(1,36),
            F(1,36),
            F(1,36),
            F(1,36),
            F(1,36),
            F(0),
            F(0),
            F(0),
            F(0),
            F(0),
            F(1,28),
            F(1,28),
            F(1,28),
            F(1,28),
            F(1,28),
            F(1,6),
            F(1,20),
            F(1,6),
            F(1,12),
            F(1,6)),
        bb_d=T2(2,
            2,
            2,
            2,
            2,
            2,
            2,
            2,
            2,
            2,
            1,
            1,
            1,
            1,
            1,
            2,
            2,
            2,
            2,
            2,
            2,
            2,
            2,
            2,
            2),
        ch_m=T2(F(1,6),
            F(1,20),
            F(1,6),
            F(1,12),
            F(1,6),
            F(1,20),
            F(1,20),
            F(1,20),
            F(1,20),
            F(1,20),
            F(1,6),
            F(1,20),
            F(2),
            F(1,12),
            F(1,2),
            F(1,12),
            F(1,20),
            F(1,12),
            F(1,12),
            F(1,12),
            F(1,6),
            F(1,20),
            F(1,2),
            F(1,12),
            F(1,2)),
        ch_d=T2(1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1,
            1),
    ),
    "MP2": dict(
        root_s=T2(F(0),
            F(1,4),
            F(1,2),
            F(3,4),
            F(1),
            None,
            F(0),
            F(1,4),
            F(1,2),
            F(3,4),
            None,
            None,
            F(0),
            F(1,4),
            F(1,2),
            None,
            None,
            None,
            F(0),
            F(1,4),
            None,
            None,
            None,
            None,
            F(0)),
        root_d=T2(2,
            3,
            3,
            3,
            3,
            None,
            2,
            3,
            3,
            3,
            None,
            None,
            2,
            3,
            3,
            None,
            None,
            None,
            2,
            3,
            None,
            None,
            None,
            None,
            2),
        ba_m=T2(F(0),
            F(1,8),
            F(1,4),
            F(3,8),
            F(1,2),
            F(-1,8),
            F(0),
            F(1,8),
            F(1,4),
            F(3,8),
            F(-1,4),
            F(-1,8),
            F(0),
            F(1,8),
            F(1,4),
            F(-3,8),
            F(-1,4),
            F(-1,8),
            F(0),
            F(1,8),
            F(-1,2),
            F(-3,8),
            F(-1,4),
            F(-1,8),
            F(0)),
        ba_d=T2(1,
            2,
            2,
            2,
            2,
            None,
            1,
            2,
            2,
            2,
            None,
            None,
            1,
            2,
            2,
            None,
            None,
            None,
            1,
            2,
            None,
            None,
            None,
            None,
            1),
        bb_m=T2(F(1),
            F(1,4),
            F(1,2),
            F(3,4),
            F(1),
            F(-1,4),
            F(1),
            F(1,4),
            F(1,2),
            F(3,4),
            F(-1,2),
            F(-1,4),
            F(1),
            F(1,4),
            F(1,2),
            F(-3,4),
            F(-1,2),
            F(-1,4),
            F(1),
            F(1,4),
            F(-1),
            F(-3,4),
            F(-1,2),
            F(-1,4),
            F(1)),
        bb_d=T2(2,
            2,
            2,
            2,
            2,
            None,
            2,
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
            None,
            2,
            2,
            None,
            None,
            None,
            None,
            2),
        ch_m=T2(F(3,2),
            F(1,4),
            F(1,2),
            F(3,4),
            F(1),
            F(-1,4),
            F(7,4),
            F(1,4),
            F(1,2),
            F(3,4),
            F(-1,2),
            F(-1,4),
            F(2),
            F(1,4),
            F(1,2),
            F(-3,4),
            F(-1,2),
            F(-1,4),
            F(5,3),
            F(1,4),
            F(-1),
            F(-3,4),
            F(-1,2),
            F(-1,4),
            F(1)),
        ch_d=T2(1,
            1,
            1,
            1,
            1,
            None,
            1,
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
            None,
            1,
            1,
            None,
            None,
            None,
            None,
            1),
    ),
}

# ---------- the root machinery (the probe-47 pattern) -------
def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def root_s(fam, t1, t2):
    """s = max over rows-intersect-box of min(sigmaA, sigmaB);
    the 4-var epigraph LP; None when the region is empty."""
    f = FAM[fam]
    Af, Bf, rfs = forms(fam, t1, t2)
    rowA = ((f["sa"] * Af[0], f["sa"] * Af[1], f["sa"] * Af[2],
             F(-1)), -f["sa"] * Af[3])
    rowB = ((f["sb"] * Bf[0], f["sb"] * Bf[1], f["sb"] * Bf[2],
             F(-1)), -f["sb"] * Bf[3])
    wall_rows = [((rf[0], rf[1], rf[2], F(0)), -rf[3])
                 for rf in rfs]
    cons = [rowA, rowB] + wall_rows + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def root_dim(fam, t1, t2):
    f = FAM[fam]
    Af, Bf, rfs = forms(fam, t1, t2)
    ent = ([("A", Af, f["sa"]), ("B", Bf, f["sb"])]
           + [("R%d" % i, rf, F(1)) for i, rf in
              enumerate(rfs)] + BOX3)
    return dim_of(ent, 3)


def node_faces(fam, node, t1, t2):
    """(frame_ok_face, dim, margin) for the node."""
    f = FAM[fam]
    Af, Bf, rfs = forms(fam, t1, t2)
    x0, Z = frames(fam, node, t1, t2)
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


# ---------- P48-0: s(0,0) == 0 (2) ---------------------------
def part0():
    print("--- P48-0: s(0,0) == 0 for MP1, MP2")
    fails = 0
    for fam in FAMS:
        fails += not check("P0 %s s(0,0) == 0" % fam,
                           root_s(fam, Z0, Z0), Z0)
    return fails


# ---------- P48-A: the two walk tables (550) ------------------
def partA():
    print("--- P48-A: the two 2-parameter walk tables "
          "(11 faces x 25 cells x 2 families)")
    fails = 0
    for fam in FAMS:
        tab = TABS48[fam]
        for (t1, t2) in TSQ:
            fails += not check(
                "PA %s (%s,%s) root s" % (fam, t1, t2),
                root_s(fam, t1, t2),
                tab["root_s"][(t1, t2)])
            fails += not check(
                "PA %s (%s,%s) root dim" % (fam, t1, t2),
                root_dim(fam, t1, t2),
                tab["root_d"][(t1, t2)])
            for node, mkey, dkey in (("A", "ba_m", "ba_d"),
                                     ("B", "bb_m", "bb_d"),
                                     ("C", "ch_m", "ch_d")):
                fok, d, m = node_faces(fam, node, t1, t2)
                fails += not check(
                    "PA %s (%s,%s) node %s frame"
                    % (fam, t1, t2, node), fok, True)
                fails += not check(
                    "PA %s (%s,%s) node %s dim"
                    % (fam, t1, t2, node), d,
                    tab[dkey][(t1, t2)])
                fails += not check(
                    "PA %s (%s,%s) node %s margin"
                    % (fam, t1, t2, node), m,
                    tab[mkey][(t1, t2)])
    return fails


# ---------- P48-B: the census / ray / jet composites (31) -----
def partB():
    print("--- P48-B: the census / ray / jet composites "
          "(the draft SS5-SS6 faces)")
    fails = 0
    nz24 = [(a, b) for (a, b) in TSQ if (a, b) != (Z0, Z0)]

    def eng(fam, face, t1, t2):
        if face == "root_s":
            return root_s(fam, t1, t2)
        if face == "root_d":
            return root_dim(fam, t1, t2)
        node = {"ba_m": "A", "bb_m": "B", "ch_m": "C"}[face]
        fok, d, m = node_faces(fam, node, t1, t2)
        return m

    # MP1: the mu = 2 census (5)
    fails += not check(
        "PB MP1 the child FIRES at depth 2 in EVERY "
        "direction (2 > all 24 nonzero cells)",
        eng("MP1", "ch_m", Z0, Z0) == TWO
        and all(eng("MP1", "ch_m", a, b) < TWO
                for (a, b) in nz24), True)
    fails += not check(
        "PB MP1 branch_A silent everywhere (m >= m(th0))",
        all(eng("MP1", "ba_m", a, b) >= Z0
            for (a, b) in TSQ), True)
    fails += not check(
        "PB MP1 branch_B silent everywhere (m >= m(th0))",
        all(eng("MP1", "bb_m", a, b) >= Z0
            for (a, b) in TSQ), True)
    fails += not check(
        "PB MP1 s > 0 iff BOTH parameters move (the axes "
        "the s-quiet lines)",
        all((eng("MP1", "root_s", a, b) > Z0)
            == (a != Z0 and b != Z0)
            for (a, b) in TSQ), True)
    fails += not check(
        "PB MP1 s == 0 identically on the axes (the "
        "kernel directions)",
        all(eng("MP1", "root_s", t, Z0) == Z0
            and eng("MP1", "root_s", Z0, t) == Z0
            for t in TS), True)
    # MP2: the mu = 1 census (3 + 10 + 2)
    fails += not check(
        "PB MP2 the REAL cone = {t2 >= t1} (None crossed)",
        all((eng("MP2", "root_s", a, b) is None)
            == (a > b) for (a, b) in TSQ), True)
    fails += not check(
        "PB MP2 the tie diagonal: branches constant (0, 1)",
        all(eng("MP2", "ba_m", t, t) == Z0
            and eng("MP2", "bb_m", t, t) == ONE
            for t in TS), True)
    fails += not check(
        "PB MP2 the child drift-fires on the diagonal "
        "(depth-2 deferral)",
        eng("MP2", "ch_m", Z0, Z0) == TWO
        and all(eng("MP2", "ch_m", t, t) < TWO
                for t in TS if t != Z0), True)
    RAYS = ((Z0, ONE), (ONE, TWO), (-ONE, Z0),
            (-TWO, -ONE), (TWO, F(3)))
    for (d1, d2) in RAYS:
        fails += not check(
            "PB MP2 depth-1 W-jump along the widened ray "
            "(%s,%s) (normalized d2-d1=1; REAL side)"
            % (d1, d2),
            eng("MP2", "bb_m", Z0, Z0) == ONE
            and all(eng("MP2", "bb_m", s * d1, s * d2) < ONE
                    for s in TS if s > Z0), True)
        fails += not check(
            "PB MP2 the OPPOSITE side of the ray (%s,%s) "
            "is the crossed cone (s = None)" % (d1, d2),
            all(eng("MP2", "root_s", s * d1, s * d2) is None
                for s in TS if s < Z0), True)
    for (d1, d2) in ((ONE, Z0), (TWO, ONE)):
        fails += not check(
            "PB MP2 the crossed ray (%s,%s): s = None for "
            "s > 0 (not REAL)" % (d1, d2),
            all(eng("MP2", "root_s", s * d1, s * d2) is None
                for s in TS if s > Z0), True)
    # the P2 jet faces (6 + 1 + 4)
    for (d1, d2) in ((Z0, ONE), (ONE, TWO), (ONE, ONE)):
        for s in (F(1, 4), F(-1, 4)):
            t1, t2 = s * d1, s * d2
            x0, Z = frames("MP2", "B", t1, t2)
            g, c = restrict((ONE, Z0, Z0, -t1), x0, Z)
            fails += not check(
                "PB jet MP2 R1-const == s(d2-d1) along "
                "(%s,%s) s=%s (LINEAR tracking)" % (d1, d2, s),
                c == s * (d2 - d1)
                and all(v == Z0 for v in g), True)
    fails += not check(
        "PB jet MP2 the tie ray (1,1): R1 tracks to all "
        "orders (ba_m == 0 identically)",
        all(eng("MP2", "ba_m", s, s) == Z0 for s in TS),
        True)
    for (d1, d2) in ((ONE, ONE), (ONE, Z0)):
        for s in (F(1, 4), F(-1, 4)):
            t1, t2 = s * d1, s * d2
            x0, Z = frames("MP1", "C", t1, t2)
            Af, Bf, rfs = forms("MP1", t1, t2)
            g, c = restrict(rfs[0], x0, Z)
            fails += not check(
                "PB jet MP1 RA-const*(1-s d1) == s^2 d1^2 "
                "along (%s,%s) s=%s (no first-order term)"
                % (d1, d2, s),
                c * (ONE - s * d1) == s * s * d1 * d1, True)
    return fails


# ---------- P48-C: the diagonal recovery (40) ----------------
def partC():
    print("--- P48-C: the diagonal recovery — the MP2 engine "
          "vs the FROZEN probe-47 MD3 tables")
    fails = 0
    md3 = P47.TABS["MD3"]
    for t in TS:
        fails += not check("PC root_s t=%s" % t,
                           root_s("MP2", t, t),
                           md3["root_s"][t])
        fails += not check("PC root_d t=%s" % t,
                           root_dim("MP2", t, t),
                           md3["root_d"][t])
        for node, mkey, dkey in (("A", "ba_m", "ba_d"),
                                 ("B", "bb_m", "bb_d"),
                                 ("C", "ch_m", "ch_d")):
            fok, d, m = node_faces("MP2", node, t, t)
            fails += not check("PC %s t=%s" % (mkey, t),
                               m, md3[mkey][t])
            fails += not check("PC %s t=%s" % (dkey, t),
                               d, md3[dkey][t])
    return fails


def main():
    t0 = time.time()
    fails = 0
    fails += part0()
    fails += partA()
    fails += partB()
    fails += partC()

    total = len(RESULTS)
    assert total == 623, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 623" % total
    print("count contract: 623 == 623 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
