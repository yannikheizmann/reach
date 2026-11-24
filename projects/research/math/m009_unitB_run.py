#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m009_unitB_run.py -- THE M009 UNIT-B RUN ENGINE (the wall inventory
at d = 3; design draft: math/notes/M009-unitB-design-draft.md).

Arms:
  P-B1  the NEUTRAL-LIFT WALL LAW: the registered exp-022 line
        faces (U1 x8, U5 x4, U2, U3 dupe/off, U4 sweeps x2) and
        class-count faces, re-run at d = 2 (the control) AND at
        the x3-neutral lift (the port); the law: identical wall
        sets, identical bracket lists, identical class partitions.
  P-B2  the G2-FAMILY (genuine d3, all-crossing): b0 = (0,0,0),
        level-2 rows (1,-nu1,0),(1,-nu2,0),(0,0,1) -- the third
        row reads u3: the (nu2-nu1)x2 terminal forms gain +x3 and
        lose the d2 +1*x2 shift -> the global nu2=nu1-1 wall DIES,
        the (-,-) dupe GAINS a zero-merge wall. Anatomy anchor +
        sweeps + the dupe line.
  P-B3  the I3-FAMILY (genuine d3, u1 dead): b0 = (-3,0,0), the
        same rows. The d2 U3 zero-merge walls RELOCATE/DIE; the
        (-,-)-dupe zero-merge appears; transverse lines at
        nu1 = -1/2 and +1/2 (with NEW d2 U3 control predictions).

The wall instrument (walls_on_line / wall_set_check / fine) is a
FRESH verbatim-logic copy of the registered exp-022 helpers (the
bisection depth 20, the same sample grids). All arithmetic exact
Fractions; CPU; no randomness. The count contract is recomputed
statically BEFORE the run and asserted after (the probe-51
discipline). FAILs preserved verbatim.
"""

import importlib.util
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
E22 = os.path.join(ROOT, "experiments", "exp-022-general-unit-walls")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rp = _load("run_pilot", os.path.join(
    ROOT, "experiments", "pilot-001-exact-region-representation",
    "run_pilot.py"))
e15 = _load("run_exp015", os.path.join(
    ROOT, "experiments", "exp-015-admissible-sign-census",
    "run_exp015.py"))
P = _load("probe_e22", os.path.join(E22, "probe.py"))
d3 = _load("d3deep", os.path.join(HERE, "d3deep.py"))

CHECKS = []
VERDICTS = []


def check(face, name, ok, exp, got):
    CHECKS.append((face, name, bool(ok), str(exp), str(got)))
    if not ok:
        VERDICTS.append(name)


def say(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------
# the wall instrument (fresh verbatim-logic copy of exp-022's
# registered helpers; same semantics, same depth, same grids)
# ------------------------------------------------------------------

def walls_on_line(samples, net_at, depth=20):
    keys = [net_at(x) for x in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        klo, khi = keys[i - 1], keys[i]
        if klo == khi:
            continue
        for _ in range(depth):
            mid = (lo + hi) / 2
            km = net_at(mid)
            if km == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    return brackets


def bracket_matches(br, p):
    lo, hi = br
    return lo <= p <= hi


def wall_set(name, brackets, predicted):
    unmatched_br = [b for b in brackets
                    if not any(bracket_matches(b, p) for p in predicted)]
    matched_p = [p for p in predicted
                 if any(bracket_matches(b, p) for b in brackets)]
    missing_p = [p for p in predicted if p not in matched_p]
    ok = not unmatched_br and not missing_p
    check("WALL", name, ok,
          sorted(set(predicted)),
          {"unmatched_brackets": [(str(a), str(b))
                                  for (a, b) in unmatched_br],
           "missing_predictions": [str(p) for p in missing_p]})
    return ok


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# ------------------------------------------------------------------
# the nets and the keys
# ------------------------------------------------------------------

DS = [F(x) for x in ("-7", "-5", "-4", "-3", "-2", "-3/2", "-1",
                     "-1/2", "0", "1/2", "1", "3/2", "2", "3",
                     "4", "5", "7")]
NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]
NU_LINE = fine(F(-2), F(2), 32)
T_LINE = fine(F(0), F(3), 24)
DUPE_LINE = fine(F(-2), F(2), 32)
OFF_LINE = fine(F(-1), F(2), 24)
SWEEP = fine(F(-2), F(2), 32)


def net_gen_units(r1, r2, d1, d2, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(r1[0]), F(r1[1])], [F(r2[0]), F(r2[1])]], [F(d1), F(d2)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_nodupe(nu1, nu2, d1):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def lift3(net2):
    W0, b0 = net2.layers[0]
    W0n = [list(r) + [F(0)] for r in W0]
    layers = [([W0n, list(b0)])] + list(net2.layers[1:])
    return rp.Net([3] + list(net2.sizes[1:]), layers)


def net_G2(nu1, nu2):
    """P-B2: all-crossing genuine d3 (b0 = 0, the third level-2
    row reads u3)."""
    return rp.Net([3, 3, 3, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-nu1), F(0)], [F(1), F(-nu2), F(0)],
          [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_I3f(nu1, nu2):
    """P-B3: u1-dead genuine d3 (b0 = (-3,0,0), the same rows) --
    unit A's I3 family."""
    return rp.Net([3, 3, 3, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]],
         [F(-3), F(0), F(0)]),
        ([[F(1), F(-nu1), F(0)], [F(1), F(-nu2), F(0)],
          [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def key2(net):
    return P.struct_key(e15.structure(net))


def key3(net):
    return d3.struct_key_d(d3.structure_d(net))


def groups_of(st):
    g = {}
    for p in st["fd"]:
        g.setdefault(st["terms"][p], []).append(p)
    return {k: sorted(v) for k, v in g.items()}


# ------------------------------------------------------------------
# the faces
# ------------------------------------------------------------------

def line_faces(tag, samples, net_d2, net_d3, pred):
    """The three-check line face: (a) the d2 control vs the
    registered prediction; (b) the d3-lift wall set vs the SAME
    prediction; (c) the exact bracket-list equality."""
    br2 = walls_on_line(samples, net_d2)
    wall_set("%s (a) d2 control" % tag, br2, pred)
    br3 = walls_on_line(samples, net_d3)
    wall_set("%s (b) d3 lift" % tag, br3, pred)
    check("P-B1", "%s (c) bracket lists equal" % tag,
          br3 == br2, str([(str(a), str(b)) for (a, b) in br2]),
          str([(str(a), str(b)) for (a, b) in br3]))


def face_PB1():
    # U1: the 8 delta1-lines at each nu (the registered predictions)
    for nu in NUS:
        pred = {F(-4), F(4)}
        if nu == F(3, 2):
            pred.add(F(6))
        line_faces(
            "P-B1/U1 wall set at nu=%s" % nu, DS,
            lambda x, nu=nu: key2(net_gen_units((1, 1), (1, -1),
                                                x, 0, nu)),
            lambda x, nu=nu: key3(lift3(net_gen_units(
                (1, 1), (1, -1), x, 0, nu))),
            pred)
    # U1 class count + partition equality
    k2s = {}
    k3s = {}
    for d1 in DS:
        for nu in NUS:
            n2 = net_gen_units((1, 1), (1, -1), d1, 0, nu)
            k2s[(d1, nu)] = key2(n2)
            k3s[(d1, nu)] = key3(lift3(n2))
    c2 = defaultdict(int)
    c3 = defaultdict(int)
    for k in k2s.values():
        c2[k] += 1
    for k in k3s.values():
        c3[k] += 1
    check("P-B1", "U1 class count d2 == 14", len(c2) == 14, 14,
          len(c2))
    check("P-B1", "U1 class count d3 == 14", len(c3) == 14, 14,
          len(c3))
    eq = True
    for a in k2s:
        for b in k2s:
            if (k2s[a] == k2s[b]) != (k3s[a] == k3s[b]):
                eq = False
    check("P-B1", "U1 class-partition lift-equal (136 pts)", eq,
          "same classes", "DIFFERENT")
    # U1 shadowing
    n6 = net_gen_units((1, 1), (1, -1), F(-6), 0, F(3, 2))
    n5 = net_gen_units((1, 1), (1, -1), F(-5), 0, F(3, 2))
    check("P-B1", "U1 shadowing d2 class(-6)==class(-5)",
          key2(n6) == key2(n5), "same", "DIFFERENT")
    check("P-B1", "U1 shadowing d3 class(-6)==class(-5)",
          key3(lift3(n6)) == key3(lift3(n5)), "same", "DIFFERENT")
    # U5: the 4 nu-lines
    for d1 in (F(-3), F(-1), F(1), F(3)):
        line_faces(
            "P-B1/U5 wall set at d1=%s" % d1, NU_LINE,
            lambda x, d1=d1: key2(net_gen_units((1, 1), (1, -1),
                                                d1, 0, x)),
            lambda x, d1=d1: key3(lift3(net_gen_units(
                (1, 1), (1, -1), d1, 0, x))),
            {F(0)})
    # U2 rotation
    line_faces(
        "P-B1/U2 rotation wall set", T_LINE,
        lambda x: key2(net_gen_units((1, 1), (1, -1 + x), F(-3),
                                     0, 1)),
        lambda x: key3(lift3(net_gen_units((1, 1), (1, -1 + x),
                                           F(-3), 0, 1))),
        {F(1, 2)})
    # U3 class count + partition equality
    k2s = {}
    k3s = {}
    for nu1 in NUS:
        for nu2 in NUS:
            n2 = net_nodupe(nu1, nu2, F(-3))
            k2s[(nu1, nu2)] = key2(n2)
            k3s[(nu1, nu2)] = key3(lift3(n2))
    c2 = defaultdict(int)
    c3 = defaultdict(int)
    for k in k2s.values():
        c2[k] += 1
    for k in k3s.values():
        c3[k] += 1
    check("P-B1", "U3 class count d2 == 12", len(c2) == 12, 12,
          len(c2))
    check("P-B1", "U3 class count d3 == 12", len(c3) == 12, 12,
          len(c3))
    eq = True
    for a in k2s:
        for b in k2s:
            if (k2s[a] == k2s[b]) != (k3s[a] == k3s[b]):
                eq = False
    check("P-B1", "U3 class-partition lift-equal (64 pts)", eq,
          "same classes", "DIFFERENT")
    # U3 dupe + off lines
    line_faces(
        "P-B1/U3 dupe-line walls", DUPE_LINE,
        lambda x: key2(net_nodupe(x, x, F(-3))),
        lambda x: key3(lift3(net_nodupe(x, x, F(-3)))),
        {F(0)})
    line_faces(
        "P-B1/U3 off-diagonal walls", OFF_LINE,
        lambda x: key2(net_nodupe(x, 1 - x, F(-3))),
        lambda x: key3(lift3(net_nodupe(x, 1 - x, F(-3)))),
        {F(0), F(1), F(2)})
    # U4 sweeps (v3-2)
    line_faces(
        "P-B1/U4 sweep nu1=1", SWEEP,
        lambda x: key2(net_nodupe(F(1), x, 0)),
        lambda x: key3(lift3(net_nodupe(F(1), x, 0))),
        {F(-1), F(0), F(1)})
    line_faces(
        "P-B1/U4 sweep nu1=-1", SWEEP,
        lambda x: key2(net_nodupe(F(-1), x, 0)),
        lambda x: key3(lift3(net_nodupe(F(-1), x, 0))),
        {F(-2), F(0)})
    # U4 grid class count (equality; the absolute number exploratory)
    k2s = {}
    k3s = {}
    for nu1 in NUS:
        for nu2 in NUS:
            n2 = net_nodupe(nu1, nu2, 0)
            k2s[(nu1, nu2)] = key2(n2)
            k3s[(nu1, nu2)] = key3(lift3(n2))
    c2 = defaultdict(int)
    c3 = defaultdict(int)
    for k in k2s.values():
        c2[k] += 1
    for k in k3s.values():
        c3[k] += 1
    check("P-B1", "U4 grid class counts d2 == d3", len(c2) == len(c3),
          len(c2), len(c3))
    eq = True
    for a in k2s:
        for b in k2s:
            if (k2s[a] == k2s[b]) != (k3s[a] == k3s[b]):
                eq = False
    check("P-B1", "U4 class-partition lift-equal (64 pts)", eq,
          "same classes", "DIFFERENT")


def face_PB2():
    """The G2-family: the anatomy anchor + the sweeps + the dupe
    line + the d2 U4 dupe-line control."""
    st = d3.structure_d(net_G2(F(1, 4), F(3, 2)))
    # the fd set: the exact 27-path table
    pred_fd = sorted(
        [((0, 0, 0), t) for t in
         [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
          (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)]]
        + [((1, 0, 0), t) for t in [(1, 1, 0), (1, 1, 1)]]
        + [((0, 1, 0), t) for t in [(0, 0, 0), (0, 0, 1)]]
        + [((0, 0, 1), t) for t in
           [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1)]]
        + [((1, 1, 0), t) for t in
           [(1, 1, 0), (1, 1, 1), (1, 0, 0), (1, 0, 1),
            (0, 0, 0), (0, 0, 1)]]
        + [((1, 0, 1), (1, 1, 1))]
        + [((0, 1, 1), (0, 0, 1))]
        + [((1, 1, 1), t) for t in
           [(1, 1, 1), (1, 0, 1), (0, 0, 1)]])
    check("P-B2", "G2(1/4,3/2) fd set (27 paths)",
          sorted(st["fd"]) == pred_fd, 27, len(st["fd"]))
    g = groups_of(st)
    sizes = sorted(len(v) for v in g.values())
    check("P-B2", "G2(1/4,3/2) partition sizes",
          sizes == [1, 1, 2, 2, 7, 14], [1, 1, 2, 2, 7, 14], sizes)
    ztk = (((F(0), F(0), F(0)),), (F(0),))
    xtk = (((F(0), F(0), F(1)),), (F(0),))
    atk = (((F(0), F(5, 4), F(0)),), (F(0),))     # (nu2-nu1)x2
    btk = (((F(1), F(-1, 4), F(0)),), (F(0),))    # x1-nu1 x2
    ctk = (((F(0), F(5, 4), F(1)),), (F(0),))    # +x3
    dtk = (((F(1), F(-1, 4), F(1)),), (F(0),))   # +x3
    zt = [sorted(v) for k, v in g.items() if k == ztk]
    xt = [sorted(v) for k, v in g.items() if k == xtk]
    at = [sorted(v) for k, v in g.items() if k == atk]
    bt = [sorted(v) for k, v in g.items() if k == btk]
    ct = [sorted(v) for k, v in g.items() if k == ctk]
    dt = [sorted(v) for k, v in g.items() if k == dtk]
    check("P-B2", "G2 zero-group exists (14)",
          len(zt) == 1 and len(zt[0]) == 14, 14,
          [len(x) for x in zt])
    check("P-B2", "G2 x3-group exists (7)",
          len(xt) == 1 and len(xt[0]) == 7, 7,
          [len(x) for x in xt])
    check("P-B2", "G2 (nu2-nu1)x2 group (2)",
          len(at) == 1 and len(at[0]) == 2, 2,
          [len(x) for x in at])
    check("P-B2", "G2 x1-nu1x2 group (2)",
          len(bt) == 1 and len(bt[0]) == 2, 2,
          [len(x) for x in bt])
    check("P-B2", "G2 singleton (nu2-nu1)x2+x3",
          len(ct) == 1 and ct[0] == [((1, 1, 1), (1, 1, 1))],
          [((1, 1, 1), (1, 1, 1))], ct)
    check("P-B2", "G2 singleton x1-nu1x2+x3",
          len(dt) == 1 and dt[0] == [((1, 1, 1), (1, 0, 1))],
          [((1, 1, 1), (1, 0, 1))], dt)
    # the zero-group membership
    pred_z = set(((0, 0, 0), t) for t in
                 [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
                  (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)])
    pred_z |= {((1, 0, 0), (1, 1, 0)), ((1, 0, 0), (1, 1, 1))}
    pred_z |= {((0, 1, 0), (0, 0, 0)), ((0, 1, 0), (0, 0, 1))}
    pred_z |= {((1, 1, 0), (0, 0, 0)), ((1, 1, 0), (0, 0, 1))}
    check("P-B2", "G2 zero-group membership",
          zt and set(tuple(p) for p in zt[0]) == pred_z,
          sorted(pred_z), zt)
    # fdk2 == 8
    check("P-B2", "G2(1/4,3/2) fdk2 == 8", st["fdk2"] == 8, 8,
          st["fdk2"])
    # the sweeps (the third row reads u3: the +1*x2 shift is gone)
    wall_set("P-B2/G2 sweep nu1=1 walls {0,1}",
             walls_on_line(SWEEP, lambda x: key3(net_G2(F(1), x))),
             {F(0), F(1)})
    wall_set("P-B2/G2 sweep nu1=-1 walls {-1,0}",
             walls_on_line(SWEEP, lambda x: key3(net_G2(F(-1), x))),
             {F(-1), F(0)})
    wall_set("P-B2/G2 dupe-line walls {0}",
             walls_on_line(DUPE_LINE, lambda x: key3(net_G2(x, x))),
             {F(0)})
    # the d2 U4 dupe-line control (NEW d2 claim, hand-derived)
    wall_set("P-B2/d2-U4 dupe-line control walls {0}",
             walls_on_line(DUPE_LINE,
                           lambda x: key2(net_nodupe(x, x, 0))),
             {F(0)})


def face_PB3():
    """The I3-family: the line predictions + the d2 U3 controls for
    the NEW transverse lines + the (−,−)-dupe anatomy anchor."""
    wall_set("P-B3/I3f dupe-line walls {0}",
             walls_on_line(DUPE_LINE,
                           lambda x: key3(net_I3f(x, x))),
             {F(0)})
    wall_set("P-B3/I3f off-diagonal walls {0,1}",
             walls_on_line(OFF_LINE,
                           lambda x: key3(net_I3f(x, 1 - x))),
             {F(0), F(1)})
    wall_set("P-B3/I3f transverse nu1=-1/2 walls {-1/2,0}",
             walls_on_line(SWEEP,
                           lambda x: key3(net_I3f(F(-1, 2), x))),
             {F(-1, 2), F(0)})
    wall_set("P-B3/I3f transverse nu1=1/2 walls {0}",
             walls_on_line(SWEEP,
                           lambda x: key3(net_I3f(F(1, 2), x))),
             {F(0)})
    # the d2 U3 controls (NEW d2 claims, hand-derived: the
    # (|nu1|-|nu2|+1)x2 zero-merge = the global nu2=nu1-1 line)
    wall_set("P-B3/d2-U3 transverse nu1=-1/2 control {-3/2,0}",
             walls_on_line(SWEEP,
                           lambda x: key2(net_nodupe(F(-1, 2), x,
                                                     F(-3)))),
             {F(-3, 2), F(0)})
    wall_set("P-B3/d2-U3 transverse nu1=1/2 control {-1,0}",
             walls_on_line(SWEEP,
                           lambda x: key2(net_nodupe(F(1, 2), x,
                                                     F(-3)))),
             {F(-1), F(0)})
    # the (-,-)-dupe anatomy anchor: fd 15, partition [10,5]
    st = d3.structure_d(net_I3f(F(-1, 2), F(-1, 2)))
    check("P-B3", "I3f(-1/2,-1/2) fd size 15",
          len(st["fd"]) == 15, 15, len(st["fd"]))
    g = groups_of(st)
    sizes = sorted(len(v) for v in g.values())
    check("P-B3", "I3f(-1/2,-1/2) partition [10,5]",
          sizes == [5, 10], [5, 10], sizes)
    # the dupe zero-merge: the (0,1,0) t* paths land the zero
    # terminal; the (0,1,1) singleton lands x3
    ztk = (((F(0), F(0), F(0)),), (F(0),))
    xtk = (((F(0), F(0), F(1)),), (F(0),))
    zt = [sorted(v) for k, v in g.items() if k == ztk]
    xt = [sorted(v) for k, v in g.items() if k == xtk]
    check("P-B3", "I3f(-1/2,-1/2) zero-group 10",
          len(zt) == 1 and len(zt[0]) == 10, 10,
          [len(x) for x in zt])
    check("P-B3", "I3f(-1/2,-1/2) x3-group 5",
          len(xt) == 1 and len(xt[0]) == 5, 5,
          [len(x) for x in xt])


EXPECTED = 85  # the frozen count contract (the draft §5 explicit
# enumeration: P-B1 61 + P-B2 14 + P-B3 10)


def static_count():
    """Recomputed from the face definitions. P-B1: 8 lines x 3 =
    24 + U1 counts 3 + shadowing 2 + U5 4x3 = 12 + U2 3 + U3
    counts 3 + U3 lines 2x3 = 6 + U4 sweeps 2x3 = 6 + U4 counts 2.
    P-B2: 10 anatomy + 3 sweeps + 1 control. P-B3: 4 lines + 2
    controls + 4 anchor."""
    pb1 = 8 * 3 + 3 + 2 + 4 * 3 + 3 + 3 + 2 * 3 + 2 * 3 + 2
    pb2 = 10 + 3 + 1
    pb3 = 4 + 2 + 4
    return pb1 + pb2 + pb3


def main():
    t0 = time.time()
    pre = static_count()
    say("M009 UNIT B RUN -- the wall inventory at d=3")
    say("static count: %d (frozen EXPECTED %s)" % (pre, EXPECTED))
    if EXPECTED is not None and pre != EXPECTED:
        say("STATIC COUNT CONTRACT VIOLATION -- abort")
        sys.exit(1)
    face_PB1()
    face_PB2()
    face_PB3()
    n = len(CHECKS)
    say("checks run: %d (contract %s)" % (n, EXPECTED))
    if EXPECTED is not None and n != EXPECTED:
        say("COUNT CONTRACT VIOLATION -- verdict FAIL")
        sys.exit(1)
    nfail = len(VERDICTS)
    say("PASS %d / %d  FAIL %d" % (n - nfail, n, nfail))
    if VERDICTS:
        say("FAILED:")
        for v in VERDICTS:
            say("  -", v)
    say("wall-clock: %.1f s" % (time.time() - t0))
    return 0 if nfail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
