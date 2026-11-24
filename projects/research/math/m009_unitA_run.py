#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m009_unitA_run.py -- THE M009 UNIT-A RUN ENGINE (the d = 3 port +
parity gate; design draft: math/notes/M009-unitA-design-draft.md).

Faces (frozen in the draft §4/§5):
  P-A0  geometry cross-check          (12 d=2 + 12 d=3 systems)
  P-A4  d=2 parity, full dict         (303 registered instances)
  P-A1  neutral-lift census           (303 x 4)
  P-A1a neutral-lift deep anchors     (2 x 7)
  P-A2  the always-on third unit I2   (4 quadrants x 13)
  P-A3  the splitter I3               (1 instance x F3 faces)
The count contract is recomputed from this file's own face lists
BEFORE any check runs; a mismatch with the frozen EXPECTED total
aborts the run. All arithmetic exact Fractions; CPU; no
randomness. FAILs preserved verbatim.
"""

import importlib.util
import os
import sys
import time
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
D3MACH = os.path.join(ROOT, "experiments", "exp-019-d3-extension")
E4DIR = os.path.join(ROOT, "experiments", "exp-004-nonidentifiable-pairs")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rp = _load("run_pilot", os.path.join(
    ROOT, "experiments", "pilot-001-exact-region-representation",
    "run_pilot.py"))
e2b = _load("run_exp002b", os.path.join(
    ROOT, "experiments", "exp-002b-trained-state-merging",
    "run_exp002b.py"))
e4 = _load("run_exp004", os.path.join(E4DIR, "run_exp004.py"))
d3m = _load("d3mach", os.path.join(D3MACH, "d3mach.py"))
e15 = _load("run_exp015", os.path.join(
    ROOT, "experiments", "exp-015-admissible-sign-census",
    "run_exp015.py"))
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
# the registered d = 2 universes (exp-022, verbatim)
# ------------------------------------------------------------------

DS = [F(x) for x in ("-7", "-5", "-4", "-3", "-2", "-3/2", "-1",
                     "-1/2", "0", "1/2", "1", "3/2", "2", "3",
                     "4", "5", "7")]
NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]
TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]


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


def instances():
    """The 303 registered d = 2 instances (tag, net)."""
    out = []
    for d1 in DS:
        for nu in NUS:
            out.append(("U1", net_gen_units((1, 1), (1, -1), d1, 0, nu)))
    for t in TS:
        out.append(("U2", net_gen_units((1, 1), (1, -1 + t), F(-3), 0,
                                        F(1))))
    for nu1 in NUS:
        for nu2 in NUS:
            out.append(("U3", net_nodupe(nu1, nu2, F(-3))))
    for nu1 in NUS:
        for nu2 in NUS:
            out.append(("U4", net_nodupe(nu1, nu2, 0)))
    for d1 in (F(-3), F(-1), F(1), F(3)):
        for nu in NUS:
            out.append(("U5", net_gen_units((1, 1), (1, -1), d1, 0, nu)))
    return out


def lift3(net2):
    """The x3-neutral lift: pad level-1 rows with a zero third
    column; everything else verbatim."""
    W0, b0 = net2.layers[0]
    W0n = [list(r) + [F(0)] for r in W0]
    layers = [([W0n, list(b0)])] + list(net2.layers[1:])
    return rp.Net([3] + list(net2.sizes[1:]), layers)


# the genuine-d3 families
def net_I2(nu1, nu2):
    return rp.Net([3, 3, 3, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]],
         [F(-3), F(0), F(3)]),
        ([[F(1), F(-nu1), F(0)], [F(1), F(-nu2), F(0)],
          [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_I3(nu1, nu2):
    return rp.Net([3, 3, 3, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]],
         [F(-3), F(0), F(0)]),
        ([[F(1), F(-nu1), F(0)], [F(1), F(-nu2), F(0)],
          [F(0), F(0), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def groups_of(st):
    g = {}
    for p in st["fd"]:
        g.setdefault(st["terms"][p], []).append(p)
    return {k: sorted(v) for k, v in g.items()}


# ==================================================================
# FACE DEFINITIONS (the count contract is recomputed from these)
# ==================================================================

def face_PA0_fixed():
    """112 checks: (a) 24 dims1-system cross-checks (8 at d = 2 vs
    e4.dim2d: U3/U4 anchors; 16 at d = 3 vs d3mach.dim3d: I2/I3);
    (b) 88 live-PATH-system d = 3 cross-checks vs d3mach.dim3d
    (the second hand's parity-hole guard: U3-lift 16 + U4-lift 32
    + I2 8 + I3 32 path systems — the level-2 normals (1,-nu,0)
    etc. exercise non-axis geometry, dependent subsets, and
    implicit equalities that the dims1 systems do not)."""
    # d = 2 side
    for tag, net in [("U3", net_nodupe(F(1, 4), F(3, 2), F(-3))),
                     ("U4", net_nodupe(F(1, 4), F(3, 2), 0))]:
        W0, b0 = net.layers[0]
        sigma1 = ([list(r) for r in W0], list(b0))
        bcons = rp.box_constraints(2)
        for s1 in product((0, 1), repeat=2):
            cons = e2b.unit_cons_from_state(sigma1, s1) + bcons
            cons = [(tuple(a), F(b)) for (a, b) in cons]
            a, b = e4.dim2d(cons), d3.dim_d(cons, 2)
            check("P-A0", "%s dims1(%s)" % (tag, s1), a == b, a, b)
    # d = 3 side
    for tag, net in [("I2", net_I2(F(1, 4), F(3, 2))),
                     ("I3", net_I3(F(1, 4), F(3, 2)))]:
        W0, b0 = net.layers[0]
        sigma1 = ([list(r) for r in W0], list(b0))
        bcons = rp.box_constraints(3)
        for s1 in product((0, 1), repeat=3):
            cons = e2b.unit_cons_from_state(sigma1, s1) + bcons
            cons = [(tuple(a), F(b)) for (a, b) in cons]
            a, b = d3m.dim3d(cons), d3.dim_d(cons, 3)
            check("P-A0", "%s dims1(%s)" % (tag, s1), a == b, a, b)
    # the live-path-systems guard (d = 3, vs d3mach.dim3d)
    for tag, net in [("U3L", lift3(net_nodupe(F(1, 4), F(3, 2),
                                               F(-3)))),
                     ("U4L", lift3(net_nodupe(F(1, 4), F(3, 2), 0))),
                     ("I2", net_I2(F(1, 4), F(3, 2))),
                     ("I3", net_I3(F(1, 4), F(3, 2)))]:
        d = 3
        bcons = rp.box_constraints(d)
        W0, b0 = net.layers[0]
        sigma1 = ([list(r) for r in W0], list(b0))
        levels = d3.build_dadd_full_d(net)
        key1 = d3.e2b.state_key(sigma1)
        for s1 in product((0, 1), repeat=net.sizes[1]):
            if (key1, s1) not in levels[0]["trans"]:
                continue
            k2 = levels[0]["trans"][(key1, s1)]
            sig2 = levels[1]["sigmas"][k2]
            cons1 = e2b.unit_cons_from_state(sigma1, s1) + bcons
            for t in product((0, 1), repeat=net.sizes[2]):
                if (k2, t) not in levels[1]["trans"]:
                    continue
                cons = cons1 + e2b.unit_cons_from_state(sig2, t)
                cons = [(tuple(a), F(b)) for (a, b) in cons]
                a, b = d3m.dim3d(cons), d3.dim_d(cons, d)
                check("P-A0", "%s path((%s),(%s))" % (tag, s1, t),
                      a == b, a, b)
    return 112


def face_PA4_and_PA1():
    """303 parity checks + 303x4 census checks."""
    inst = instances()
    assert len(inst) == 303
    for i, (tag, net) in enumerate(inst):
        sa = e15.structure(net)
        sb = d3.structure_d(net)
        same = (sa["dims1"] == sb["dims1"]
                and set(sa["paths"]) == set(sb["paths"])
                and all(sa["paths"][k] == sb["paths"][k]
                        for k in sa["paths"])
                and sa["fd"] == sb["fd"]
                and sa["terms"] == sb["terms"]
                and sa["raw"] == sb["raw"]
                and sa["fdk2"] == sb["fdk2"]
                and sa["key1"] == sb["key1"]
                and sa["trans0"] == sb["trans0"])
        check("P-A4", "parity %s #%d" % (tag, i), same, "SAME", "DIFF")
        # the neutral lift census
        s3 = d3.structure_d(lift3(net))
        check("P-A1", "fd lift-equal %s #%d" % (tag, i),
              s3["fd"] == sa["fd"], sa["fd"], s3["fd"])
        ga, gb = groups_of(sa), groups_of(s3)
        pa = tuple(sorted(tuple(sorted([str(p) for p in v]))
                          for v in ga.values()))
        pb = tuple(sorted(tuple(sorted([str(p) for p in v]))
                          for v in gb.values()))
        check("P-A1", "partition lift-equal %s #%d" % (tag, i),
              pa == pb, pa, pb)
        dimok = True
        for s in sa["dims1"]:
            a, b = sa["dims1"][s], s3["dims1"][s]
            if a is None:
                if b is not None:
                    dimok = False
            elif b != a + 1:
                dimok = False
        check("P-A1", "dims1 shift %s #%d" % (tag, i), dimok,
              "nonempty+1", s3["dims1"])
        check("P-A1", "fdk2 lift-equal %s #%d" % (tag, i),
              s3["fdk2"] == sa["fdk2"], sa["fdk2"], s3["fdk2"])


def face_PA1a():
    """2 anchors x 7 = 14. The U3 anchor carries the absolute hand
    table; the U4 anchor carries ITS OWN hand table (all-3 dims —
    U4-d2 is all-2, the registered v2 partition [2,10,1,1]).
    trans0/key1: the lift-conservation form (each level-1 sigma
    row tuple padded with a zero third coefficient)."""
    for tag, net in [("U3", net_nodupe(F(1, 4), F(3, 2), F(-3))),
                     ("U4", net_nodupe(F(1, 4), F(3, 2), 0))]:
        sa = e15.structure(net)
        s3 = d3.structure_d(lift3(net))
        if tag == "U3":
            pred_dims = {(0, 0): 3, (0, 1): 3, (1, 0): None,
                         (1, 1): None}
        else:
            pred_dims = {(0, 0): 3, (0, 1): 3, (1, 0): 3, (1, 1): 3}
        check("P-A1a", "%s dims1 table" % tag,
              s3["dims1"] == pred_dims, "hand table", s3["dims1"])
        check("P-A1a", "%s fd set == d2 fd set" % tag,
              s3["fd"] == sa["fd"], sa["fd"], s3["fd"])
        ga, gb = groups_of(sa), groups_of(s3)
        sa_sz = sorted(len(v) for v in ga.values())
        sb_sz = sorted(len(v) for v in gb.values())
        pred_sz = [1, 8] if tag == "U3" else [1, 1, 2, 10]
        check("P-A1a", "%s partition sizes" % tag,
              sa_sz == sb_sz == pred_sz, pred_sz, sb_sz)
        check("P-A1a", "%s fdk2 == d2 fdk2 (absolute %d)"
              % (tag, 2 if tag == "U3" else 4),
              s3["fdk2"] == sa["fdk2"] == (2 if tag == "U3" else 4),
              2 if tag == "U3" else 4, s3["fdk2"])
        check("P-A1a", "%s all FD paths dim 3" % tag,
              all(s3["paths"][p] == 3 for p in s3["fd"]),
              "all 3", sorted({s3["paths"][p] for p in s3["fd"]}))
        # the lift-conservation of trans0/key1: each level-1 row
        # tuple gains a trailing zero; the bit->state MAP shape and
        # the reachable state set must correspond
        pad = {}
        for (k, b), k2 in sa["trans0"].items():
            M, v = k
            Mp = tuple(tuple(list(r) + [F(0)]) for r in M)
            M2, v2 = k2
            M2p = tuple(tuple(list(r) + [F(0)]) for r in M2)
            pad[(Mp, v), b] = (M2p, v2)
        got = dict(s3["trans0"])
        check("P-A1a", "%s trans0 lift-conserved (padded)" % tag,
              got == pad, "padded d2", "diff")
        M1, v1 = sa["key1"]
        k1p = (tuple(tuple(list(r) + [F(0)]) for r in M1), v1)
        check("P-A1a", "%s key1 lift-conserved (padded)" % tag,
              s3["key1"] == k1p, "padded d2", s3["key1"])
        check("P-A1a", "%s fd size" % tag, len(s3["fd"]) == len(sa["fd"]),
              len(sa["fd"]), len(s3["fd"]))


QUADS = [(F(1, 4), F(3, 2)), (F(-3, 2), F(1, 2)),
         (F(1, 2), F(-2)), (F(-1, 2), F(-2))]


def face_PA2():
    """4 quadrants x 13 = 52."""
    for nu1, nu2 in QUADS:
        nm = "I2(%s,%s)" % (nu1, nu2)
        st = d3.structure_d(net_I2(nu1, nu2))
        t1s, t2s = (1 if nu1 < 0 else 0), (1 if nu2 < 0 else 0)
        tstar = (t1s, t2s, 1)
        fd_pred = sorted([((0, 0, 1), t) for t in
                          [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1)]]
                         + [((0, 1, 1), tstar)])
        check("P-A2", "%s dims1" % nm,
              st["dims1"] == {(0, 0, 0): None, (0, 0, 1): 3,
                              (0, 1, 0): None, (0, 1, 1): 3,
                              (1, 0, 0): None, (1, 0, 1): None,
                              (1, 1, 0): None, (1, 1, 1): None},
              "hand table", st["dims1"])
        check("P-A2", "%s fd set" % nm, sorted(st["fd"]) == fd_pred,
              fd_pred, sorted(st["fd"]))
        g = groups_of(st)
        sizes = sorted(len(v) for v in g.values())
        pred_sizes = [5] if (t1s, t2s) == (0, 0) else [1, 4]
        check("P-A2", "%s partition sizes" % nm, sizes == pred_sizes,
              pred_sizes, sizes)
        # the x3+3 group terminal (the 4-group, or the 5-group at +,+)
        x3tk = (((F(0), F(0), F(1)),), (F(3),))
        got_x3 = [sorted(v) for k, v in g.items() if k == x3tk]
        n_x3 = 5 if (t1s, t2s) == (0, 0) else 4
        check("P-A2", "%s x3-group terminal+size" % nm,
              len(got_x3) == 1 and len(got_x3[0]) == n_x3,
              n_x3, got_x3)
        # the singleton terminal closed form
        c2 = -nu1 * t1s + nu2 * t2s
        sing_tk = (((F(0), c2, F(1)),), (F(3),))
        merged = (t1s, t2s) == (0, 0)
        if merged:
            check("P-A2", "%s singleton merges (closed form c2=0)" % nm,
                  c2 == 0 and len(g) == 1, "c2==0, one group",
                  "c2=%s, %d groups" % (c2, len(g)))
        else:
            got_s = [sorted(v) for k, v in g.items() if k == sing_tk]
            check("P-A2", "%s singleton terminal closed form" % nm,
                  len(got_s) == 1 and got_s[0] == [((0, 1, 1), tstar)],
                  [((0, 1, 1), tstar)], got_s)
        # the four (0,0,1)-parent path dims == 3
        for t in [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1)]:
            check("P-A2", "%s path dim ((0,0,1),%s)" % (nm, t),
                  st["paths"].get(((0, 0, 1), t)) == 3, 3,
                  st["paths"].get(((0, 0, 1), t)))
        # the t* path dim == 3
        check("P-A2", "%s t* path dim" % nm,
              st["paths"].get(((0, 1, 1), tstar)) == 3, 3,
              st["paths"].get(((0, 1, 1), tstar)))
        # the frozen absolute fdk2 (the second hand's note 2)
        check("P-A2", "%s fdk2 == 2" % nm, st["fdk2"] == 2, 2,
              st["fdk2"])
        # the 3 boundary paths from (0,1,1): dims == 2
        others = [t for t in [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1)]
                  if t != tstar]
        for t in others:
            check("P-A2", "%s boundary dim ((0,1,1),%s)" % (nm, t),
                  st["paths"].get(((0, 1, 1), t)) == 2, 2,
                  st["paths"].get(((0, 1, 1), t)))


def face_PA3():
    """I3 at (1/4,3/2): the full anatomy table."""
    st = d3.structure_d(net_I3(F(1, 4), F(3, 2)))
    check("P-A3", "I3 dims1",
          st["dims1"] == {(0, 0, 0): 3, (0, 0, 1): 3, (0, 1, 0): 3,
                          (0, 1, 1): 3, (1, 0, 0): None,
                          (1, 0, 1): None, (1, 1, 0): None,
                          (1, 1, 1): None},
          "hand table", st["dims1"])
    check("P-A3", "I3 fd size", len(st["fd"]) == 15, 15, len(st["fd"]))
    g = groups_of(st)
    sizes = sorted(len(v) for v in g.values())
    check("P-A3", "I3 partition sizes", sizes == [5, 10], [5, 10], sizes)
    ztk = (((F(0), F(0), F(0)),), (F(0),))
    xtk = (((F(0), F(0), F(1)),), (F(0),))
    gz = [sorted(v) for k, v in g.items() if k == ztk]
    gx = [sorted(v) for k, v in g.items() if k == xtk]
    check("P-A3", "I3 zero-group exists size 10",
          len(gz) == 1 and len(gz[0]) == 10, 10,
          [len(x) for x in gz])
    check("P-A3", "I3 x3-group exists size 5",
          len(gx) == 1 and len(gx[0]) == 5, 5, [len(x) for x in gx])
    # per-parent FD contributions
    per = {}
    for (s1, t) in st["fd"]:
        per[s1] = per.get(s1, 0) + 1
    check("P-A3", "I3 per-parent FD counts",
          per == {(0, 0, 0): 8, (0, 0, 1): 4, (0, 1, 0): 2,
                  (0, 1, 1): 1},
          "8/4/2/1", per)
    # all 15 path dims == 3
    check("P-A3", "I3 all FD path dims 3",
          all(st["paths"][p] == 3 for p in st["fd"]),
          "all 3", sorted({st["paths"][p] for p in st["fd"]}))
    # the (0,1,0) parent: 6 boundary paths dim 2 (the 8 live t's
    # minus the 2 full-dim)
    b6 = [t for t in product((0, 1), repeat=3)
          if ((0, 1, 0), t) in st["paths"]
          and st["paths"][((0, 1, 0), t)] == 2]
    check("P-A3", "I3 (0,1,0) boundary paths == 6 (dims 2)",
          len(b6) == 6, 6, len(b6))
    # the (0,1,1) parent: ALL 8 t's live (row3's zero-plane x3=0
    # lies INSIDE the parent cell -> the t3=0 joints are boundary
    # slices, NOT absent): 1 full-dim, 4 at dim 2, 3 at dim 1
    if (((0, 1, 1), (0, 0, 1)) in st["paths"]
            and st["paths"][((0, 1, 1), (0, 0, 1))] == 3):
        c11 = {t: st["paths"][((0, 1, 1), t)]
               for t in product((0, 1), repeat=3)
               if ((0, 1, 1), t) in st["paths"]}
    else:
        c11 = {}
    pred_c11 = {(0, 0, 1): 3, (0, 0, 0): 2, (1, 0, 1): 2,
                (0, 1, 1): 2, (1, 1, 1): 2, (1, 0, 0): 1,
                (0, 1, 0): 1, (1, 1, 0): 1}
    check("P-A3", "I3 (0,1,1) live census 1x3+4x2+3x1",
          c11 == pred_c11, pred_c11, c11)
    # the (0,0,1) parent: ALL 8 t's live: 4 full-dim (t3=1) +
    # 4 boundary dim 2 (t3=0, the x3=0 slice inside the parent)
    c01 = {t: st["paths"][((0, 0, 1), t)]
           for t in product((0, 1), repeat=3)
           if ((0, 0, 1), t) in st["paths"]}
    pred_c01 = {(0, 0, 1): 3, (0, 1, 1): 3, (1, 0, 1): 3,
                (1, 1, 1): 3, (0, 0, 0): 2, (0, 1, 0): 2,
                (1, 0, 0): 2, (1, 1, 0): 2}
    check("P-A3", "I3 (0,0,1) live census 4x3+4x2",
          c01 == pred_c01, pred_c01, c01)
    # the zero-group membership: the 8 from (0,0,0) + 2 from (0,1,0)
    zmemb = set(tuple(p) for p in gz[0]) if gz else set()
    pred_z = set(((0, 0, 0), t) for t in product((0, 1), repeat=3))
    pred_z |= {((0, 1, 0), (0, 0, 0)), ((0, 1, 0), (0, 0, 1))}
    check("P-A3", "I3 zero-group membership",
          zmemb == pred_z, sorted(pred_z), sorted(zmemb))
    # the x3-group membership: the 4 from (0,0,1) + 1 from (0,1,1)
    xmemb = set(tuple(p) for p in gx[0]) if gx else set()
    pred_x = set(((0, 0, 1), t) for t in [(0, 0, 1), (0, 1, 1),
                                          (1, 0, 1), (1, 1, 1)])
    pred_x |= {((0, 1, 1), (0, 0, 1))}
    check("P-A3", "I3 x3-group membership",
          xmemb == pred_x, sorted(pred_x), sorted(xmemb))
    check("P-A3", "I3 fdk2", st["fdk2"] == 4, 4, st["fdk2"])
    # dims of the (0,0,1)-parent paths: all live t's are the 4
    # full-dim + 0 boundary (row3 bit0 empty on parent)
    # the (0,1,0) parent: all 8 t's live: 2 full-dim + 6 boundary
    c10 = {t: st["paths"][((0, 1, 0), t)]
           for t in product((0, 1), repeat=3)
           if ((0, 1, 0), t) in st["paths"]}
    pred_c10 = {(0, 0, 0): 3, (0, 0, 1): 3}
    for t in product((0, 1), repeat=3):
        if (0, 0) == (t[0], t[1]):
            continue
        pred_c10[t] = 2
    check("P-A3", "I3 (0,1,0) live census 2x3+6x2",
          c10 == pred_c10, pred_c10, c10)
    # the (0,0,0) parent: all 8 t's live, all full-dim
    check("P-A3", "I3 (0,0,0) live paths == 8",
          len([t for t in product((0, 1), repeat=3)
               if ((0, 0, 0), t) in st["paths"]]) == 8, 8,
          len([t for t in product((0, 1), repeat=3)
               if ((0, 0, 0), t) in st["paths"]]))
    # partition group count == 2
    check("P-A3", "I3 group count == 2", len(g) == 2, 2, len(g))


EXPECTED = 1715  # the frozen count contract (see the draft §5:
#   P-A0 112 + P-A4 303 + P-A1 1212 + P-A1a 16 + P-A2 56 + P-A3 16)


def static_count():
    """The count recomputed from the data definitions, BEFORE any
    structure call runs (the probe-51 static-count discipline).
    The 88 live-path systems of the P-A0 guard are themselves
    frozen data (measured 2026-11-19: U3L 16 + U4L 32 + I2 8 +
    I3 32 — the fresh engine and the second hand's independent
    engine agree on the live-joint sets)."""
    n_inst = len(instances())
    assert n_inst == 303, n_inst
    pa0 = (4 + 4 + 8 + 8) + (16 + 32 + 8 + 32)
    pa4 = n_inst                    # one full-dict parity per instance
    pa1 = n_inst * 4                # fd, partition, dims-shift, fdk2
    pa1a = 2 * 8
    pa2 = 4 * 14                    # incl. the frozen fdk2 == 2
    pa3 = 16
    return pa0 + pa4 + pa1 + pa1a + pa2 + pa3


def main():
    t0 = time.time()
    pre = static_count()
    say("M009 UNIT A RUN -- the d=3 port + parity gate")
    say("static count contract: %d (frozen EXPECTED %d)"
        % (pre, EXPECTED))
    if pre != EXPECTED:
        say("STATIC COUNT CONTRACT VIOLATION -- abort before the run")
        sys.exit(1)
    face_PA0_fixed()
    face_PA4_and_PA1()
    face_PA1a()
    face_PA2()
    face_PA3()
    n = len(CHECKS)
    say("checks run: %d (contract %d)" % (n, EXPECTED))
    if n != EXPECTED:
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
