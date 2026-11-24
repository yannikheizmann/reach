#!/usr/bin/env python3
"""Exp-019 probe: validate the d=3 machinery against ALL frozen
README tables BEFORE the registered run (house discipline: probe
first, FAILs preserved, registration corrected before run-1)."""

import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d3mach as D

F = Fraction
rp = D.rp

FAILS = []
N_OK = 0


def check(name, cond):
    global N_OK
    if cond:
        N_OK += 1
    else:
        FAILS.append(name)
        print(f"FAIL {name}")


def shallow3(units, C=0):
    """units: list of (a 3-tuple, beta, w)."""
    A = [list(u[0]) for u in units]
    b = [F(u[1]) for u in units]
    Wv = [F(u[2]) for u in units]
    return rp.Net([3, len(units), 1],
                  [(A, b), ([Wv], [F(C)])])


GRID = [(F(i), F(j), F(k))
        for i in range(-2, 3) for j in range(-2, 3) for k in range(-2, 3)]


def fnet(net, p):
    return rp.forward(net, p)[0][0]


def tup(x):
    return tuple(F(v) for v in x)


def key_exp(functional, g, c):
    """Build an expected KEY in the machinery's data shapes."""
    fn = tuple(sorted((((tup(a), F(b)), F(J)) for (a, b), J in functional)))
    return (fn, tup(g), F(c))


# ------------------------------------------------------------ Part A --

E_SIG3 = key_exp([(((0, 0, 1), 0), 1)], (0, 0, 0), 0)
E_X1 = key_exp([], (1, 0, 0), 0)
E_E3 = key_exp([(((0, 0, 1), 0), 1)], (1, 0, 0), 0)
E_DIAG = key_exp([(((1, 1, 1), 0), 1)], (0, 0, 0), 0)
E_DIAGNEG = key_exp([(((1, 1, 1), 0), -1)], (1, 1, 1), 0)
E_TRIPLE = key_exp([(((0, 0, 1), 0), 1), (((0, 1, 0), 0), 1),
                    (((1, 0, 0), 0), 1)], (0, 0, 0), 0)
E_CONST0 = key_exp([], (0, 0, 0), 0)
E_CONST5 = key_exp([], (0, 0, 0), 5)
E_SIG3NEG = key_exp([(((0, 0, 1), 0), -1)], (0, 0, 1), 0)
E_SHIFT = key_exp([(((2, 1, -1), 1), 1)], (0, 0, 0), 0)
E_SHIFTNEG = key_exp([(((2, 1, -1), 1), -1)], (2, 1, -1), 1)
E_PAR = key_exp([(((0, 0, 1), 1), 1)], (0, 0, 1), 2)
E_MULTI = key_exp([(((0, 1, 1), 0), 1), (((1, 1, 0), 0), 1)], (0, 0, 0), 0)
E_COLLA = key_exp([(((1, 0, 0), F(1, 2)), 2)], (0, 0, 0), 0)
E_COLLB = key_exp([(((1, 0, 0), 0), 1), (((1, 0, 0), 1), 1)], (0, 0, 0), 0)

GROUPS = [
    ("G-sig3", E_SIG3, 1, [
        shallow3([((0, 0, 1), 0, 1)]),
        shallow3([((0, 0, 2), 0, F(1, 2))]),
        shallow3([((0, 0, 1), 0, F(1, 2)), ((0, 0, 1), 0, F(1, 2))]),
        shallow3([((0, 0, 1), 0, 1), ((1, 0, 0), 0, 0)]),
    ]),
    ("G-x1", E_X1, 1, [
        shallow3([((1, 0, 0), 0, 1), ((-1, 0, 0), 0, -1)]),
        shallow3([((1, 0, 0), 3, 1)], C=-3),
        shallow3([((2, 0, 0), 0, F(1, 2)), ((-2, 0, 0), 0, F(-1, 2))]),
    ]),
    ("G-E3", E_E3, 2, [
        shallow3([((1, 0, 0), 0, 1), ((-1, 0, 0), 0, -1),
                  ((0, 0, 1), 0, 1)]),
        shallow3([((0, 0, -1), 0, 1), ((1, 0, 1), 0, 1),
                  ((-1, 0, -1), 0, -1)]),
        shallow3([((1, 0, 0), 3, 1), ((0, 0, 1), 0, 1)], C=-3),
    ]),
    ("G-diag", E_DIAG, 1, [
        shallow3([((1, 1, 1), 0, 1)]),
        shallow3([((2, 2, 2), 0, F(1, 2))]),
        shallow3([((1, 1, 1), 0, F(1, 2)), ((1, 1, 1), 0, F(1, 2))]),
    ]),
    ("G-diagneg", E_DIAGNEG, 1, [
        shallow3([((-1, -1, -1), 0, -1)]),
    ]),
    ("G-triple", E_TRIPLE, 3, [
        shallow3([((1, 0, 0), 0, 1), ((0, 1, 0), 0, 1), ((0, 0, 1), 0, 1)]),
        shallow3([((0, 1, 0), 0, 1), ((0, 0, 1), 0, 1), ((1, 0, 0), 0, 1)]),
        shallow3([((2, 0, 0), 0, F(1, 2)), ((0, 1, 0), 0, 1),
                  ((0, 0, 1), 0, 1)]),
    ]),
    ("G-const0", E_CONST0, 0, [
        shallow3([((0, 0, 0), 0, 1)]),
    ]),
    ("G-const5", E_CONST5, 0, [
        shallow3([((0, 0, 0), 5, 1)]),
        shallow3([((0, 0, 0), 0, 1)], C=5),
    ]),
    ("G-sig3neg", E_SIG3NEG, 1, [
        shallow3([((0, 0, -1), 0, -1)]),
    ]),
    ("G-shift", E_SHIFT, 1, [
        shallow3([((2, 1, -1), 1, 1)]),
        shallow3([((4, 2, -2), 2, F(1, 2))]),
    ]),
    ("G-shiftneg", E_SHIFTNEG, 1, [
        shallow3([((-2, -1, 1), -1, -1)]),
    ]),
    ("G-par", E_PAR, 2, [
        shallow3([((0, 0, 1), 1, 1), ((0, 0, 1), 2, 1)]),
    ]),
    ("G-multi", E_MULTI, 2, [
        shallow3([((1, 1, 0), 0, 1), ((0, 1, 1), 0, 1)]),
    ]),
    ("G-coll-a", E_COLLA, 1, [
        shallow3([((2, 0, 0), 1, 1)]),
    ]),
    ("G-coll-b", E_COLLB, 2, [
        shallow3([((1, 0, 0), 1, 1), ((1, 0, 0), 0, 1)]),
    ]),
]


def grid_equal(netA, netB):
    return all(fnet(netA, p) == fnet(netB, p) for p in GRID)


def part_a():
    keys = {}
    for name, exp, width, nets in GROUPS:
        for idx, net in enumerate(nets):
            k = D.net_key3(net)
            check(f"A1 {name}[{idx}] key", k == exp)
            check(f"A1 {name}[{idx}] width", D.width3(k) == width)
            cf = D.canonical_form3(k)
            cn = D.canon_net3(cf)
            if cn is None:
                check(f"A2 {name}[{idx}] canon-none",
                      all(fnet(net, p) == cf[1] for p in GRID))
            else:
                check(f"A2 {name}[{idx}] canon-grid", grid_equal(net, cn))
                check(f"A2 {name}[{idx}] key-mirror",
                      D.net_key3(cn) == k)
            mf, flipped = D.minimized_form3(k)
            mn = D.canon_net3(mf)
            if mn is None:
                check(f"A2 {name}[{idx}] min-none",
                      all(fnet(net, p) == mf[1] for p in GRID))
            else:
                check(f"A2 {name}[{idx}] min-grid", grid_equal(net, mn))
                check(f"A2 {name}[{idx}] min-width",
                      len(mf[0]) == width)
            keys[name] = exp
    names = [g[0] for g in GROUPS]
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            check(f"A1 distinct {names[i]}/{names[j]}",
                  keys[names[i]] != keys[names[j]])
    # P-A5 collision pair
    na = GROUPS[-2][3][0]
    nb = GROUPS[-1][3][0]
    check("A5 coll keys differ", D.net_key3(na) != D.net_key3(nb))
    check("A5 coll grid-equal", grid_equal(na, nb))
    p = (F(-1, 2), F(0), F(0))
    check("A5 coll off-grid differ", fnet(na, p) == 0 and fnet(nb, p) == F(1, 2))
    # bonus: the E3 canonical form IS the externalized net N9
    n9 = GROUPS[2][3][2]
    cf = D.canonical_form3(D.net_key3(n9))
    check("A2 E3 canon == N9 form",
          cf == (tuple(sorted((( (F(0), F(0), F(1)), F(0), F(1)),
                               ((F(1), F(0), F(0)), F(3), F(1))),
                              key=lambda u: (u[0], u[1], u[2]))), F(-3)))


# ------------------------------------------------------------ dim3d ----

def part_dim3d():
    B = D.BOX3
    x3f = [((0, 0, 1), 0), ((0, 0, -1), 0)]   # x3 = 0 as two constraints
    x1f = [((1, 0, 0), 0), ((-1, 0, 0), 0)]
    x2f = [((0, 1, 0), 0), ((0, -1, 0), 0)]
    check("B1(i) box dim 3", D.dim3d(B) == 3)
    check("B1(ii) +plane dim 2", D.dim3d(B + x3f) == 2)
    check("B1(iii) +2 planes dim 1", D.dim3d(B + x3f + x1f) == 1)
    check("B1(iv) +3 planes dim 0", D.dim3d(B + x3f + x1f + x2f) == 0)
    check("B1(v) contradictory None",
          D.dim3d(B + x3f + [((0, 0, 1), -1)]) is None)
    check("B1(vi) diagonal cut dim 3",
          D.dim3d(B + [((-1, -1, -1), -1)]) == 3)
    check("B1(vii) shared-line planes dim 1",
          D.dim3d(B + x3f + [((1, 0, -1), 0), ((-1, 0, 1), 0)]) == 1)
    check("B1(viii) doubled cons dim 2",
          D.dim3d(B + [((0, 0, -1), 0), ((0, 0, 1), 0),
                       ((0, 0, 1), 0)]) == 2)
    check("B1(ix) trivial zero-form dim 3",
          D.dim3d(B + [((0, 0, 0), 5)]) == 3)
    check("B1(x) infeasible constant None",
          D.dim3d(B + [((0, 0, 0), -5)]) is None)


# ------------------------------------------------------------- G1 ------

def g1_net():
    return rp.Net([3, 2, 2, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(1)]], [F(0), F(0)]),
        ([[F(1), F(1)], [F(1), F(-1)]], [F(0), F(0)]),
        ([[F(1), F(-1)]], [F(0)]),
    ])


G1_PER = {
    (0, 0): (1, 1, 1, 1, 2),
    (1, 0): (1, 1, 1, 1, 0),
    (0, 1): (1, 1, 1, 1, 0),
    (1, 1): (1, 2, 2, 2, 0),
}
G1_GL = (4, 3, 5, 4)
G1_BIG = (4, 3, 5, 4)
G1_M = 2


def part_g1():
    net = g1_net()
    small, big, big_cons, M, M0, M2 = D.readouts3(net, D.BOX3)
    check("B2 G1 parents", set(small["per"].keys()) == set(G1_PER.keys()))
    for s, exp in G1_PER.items():
        v = small["per"][s]
        got = (v["cells_P"], v["cells_Q"], v["cells_live"],
               v["regions_f"], v["z_all"])
        check(f"B2 G1 per {s}", got == exp)
    check("B2 G1 glued",
          (small["P_B"], small["Q_B"], small["ref_B"], small["f_B"]) == G1_GL)
    check("B2 G1 M", M == G1_M)
    check("B2 G1 M0", M0 == 0)
    check("B2 G1 M2", M2 == 0)
    check("B2 G1 big glued",
          (big["P_B"], big["Q_B"], big["ref_B"], big["f_B"]) == G1_BIG)
    # f-term spot checks against hand-derivation (P-B2 support)
    fa = rp.forward(net, (F(3, 2), F(0), F(0)))[0][0]   # x1=1.5>0, w=0 -> 0
    fb = rp.forward(net, (F(1), F(0), F(2)))[0][0]     # x1=1, w=2 -> x1<w: x1+w=3
    fc = rp.forward(net, (F(2), F(0), F(1)))[0][0]     # x1=2, w=1 -> x1>w: 2w=2
    check("B2 G1 f spot", (fa, fb, fc) == (0, 3, 2))


# ------------------------------------------------- certified witness --

def part_witness():
    P1 = ((F(1), F(0), F(-1)), F(0))
    P2 = ((F(1), F(0), F(-99, 100)), F(1))
    box, M, M0, M2 = D.certified_box3_from_planes([P1, P2])
    check("B3 wit M2", M2 == F(100, 99))
    check("B3 wit M0", M0 == 100)
    check("B3 wit M", M == F(10198, 99))
    # the cell C' = {x1-x3 <= 0, x1-(99/100)x3 >= 1}
    Cp = [((F(1), F(0), F(-1)), F(0)), ((F(-1), F(0), F(99, 100)), F(-1))]
    small = D.box_cons3(F(298, 99))
    check("B3 wit 2D-box misses C'", D.dim3d(Cp + small) is None)
    check("B3 wit full box meets C'", D.dim3d(Cp + box) == 3)
    # structural: every point of C' has x3 >= 100
    capped = Cp + D.box_cons3(F(200)) + [((F(0), F(0), F(1)), F(99))]
    check("B3 wit C' has x3 >= 100", D.dim3d(capped) is None)
    p = (F(100), F(0), F(100))
    check("B3 wit (100,0,100) in C'",
          p[0] - p[2] <= 0 and -p[0] + F(99, 100) * p[2] <= -1)


# ---------------------------------------------------- embedded tables --

def net_wnu3(w, delta, nu):
    """The nu-family net embedded at d=3 (third column zero)."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([3, 2, 3, 1], [
        ([[w, F(0), F(0)], [F(0), F(1), F(0)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_D3(b1, rows, outw):
    """exp-016 net_D embedded at d=3."""
    W2 = [[F(r[0][0]), F(r[0][1])] for r in rows]
    b2 = [F(r[1]) for r in rows]
    n2 = len(rows)
    return rp.Net([3, 2, n2, 1], [
        ([[F(1), F(0), F(0)], [F(0), F(1), F(0)]], [F(b1[0]), F(b1[1])]),
        (W2, b2),
        ([[F(c) for c in outw]], [F(0)]),
    ])


NU_TABLE = {
    "0":   {"per": {(1, 0): (1, 1, 1, 1, 1), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (2, 1, 2, 2), "M": 8, "big": (4, 2, 4, 2)},
    "-1/2": {"per": {(1, 0): (1, 1, 1, 1, 1), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (2, 2, 2, 2), "M": 11, "big": (4, 4, 4, 2)},
    "1":   {"per": {(1, 0): (1, 1, 1, 1, 1), (1, 1): (2, 2, 2, 1, 0)},
             "gl": (2, 3, 3, 2), "M": 8, "big": (3, 3, 4, 2)},
    "2":   {"per": {(1, 0): (1, 1, 1, 1, 1), (1, 1): (2, 2, 2, 1, 0)},
             "gl": (3, 3, 3, 2), "M": 8, "big": (4, 3, 4, 2)},
    "1/2": {"per": {(1, 0): (1, 1, 1, 1, 1), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (2, 2, 2, 2), "M": 11, "big": (4, 3, 4, 2)},
    "-1":  {"per": {(1, 0): (1, 1, 1, 1, 1), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (2, 2, 2, 2), "M": 8, "big": (4, 4, 4, 2)},
}

D_TABLE = {
    "D1":  {"per": {(0, 0): (1, 1, 1, 1, 2), (0, 1): (1, 1, 1, 1, 0),
                    (1, 0): (1, 1, 1, 1, 0), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (4, 1, 4, 4), "M": 5, "big": (4, 1, 4, 4)},
    "D1p": {"per": {(0, 0): (1, 1, 1, 1, 2), (0, 1): (1, 1, 1, 1, 0),
                    (1, 0): (1, 1, 1, 1, 0), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (4, 1, 4, 4), "M": 2, "big": (4, 1, 4, 4)},
    "D2":  {"per": {(0, 0): (1, 1, 1, 1, 1), (0, 1): (1, 1, 1, 1, 0),
                    (1, 0): (1, 1, 1, 1, 0), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (4, 1, 4, 4), "M": 5, "big": (4, 1, 4, 4)},
    "D3":  {"per": {(0, 0): (1, 1, 1, 1, 3), (0, 1): (1, 1, 1, 1, 0),
                    (1, 0): (1, 1, 1, 1, 0), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (4, 1, 4, 4), "M": 5, "big": (4, 1, 4, 4)},
    "D4":  {"per": {(1, 0): (1, 1, 1, 1, 0), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (2, 1, 2, 2), "M": 9, "big": (4, 1, 4, 4)},
    "D5":  {"per": {(0, 0): (1, 1, 1, 1, 1), (0, 1): (1, 1, 1, 1, 0),
                    (1, 0): (1, 1, 1, 1, 0), (1, 1): (1, 1, 1, 1, 0)},
             "gl": (1, 1, 1, 1), "M": 4, "big": (1, 1, 1, 1)},
}


def dnet_D(name):
    if name == "D1":
        return net_D3((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1))
    if name == "D1p":
        return net_D3((0, 0), [((1, -1), 0), ((1, 1), 0)], (0, 1))
    if name == "D2":
        return net_D3((1, 1), [((1, -1), 2), ((1, 1), 0)], (0, 1))
    if name == "D3":
        return net_D3((1, 1), [((1, -1), 0), ((2, -1), 0), ((1, 1), 0)],
                      (0, 0, 1))
    if name == "D4":
        return net_D3((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1))
    if name == "D5":
        return net_D3((1, 1), [((1, -1), 0), ((0, 0), 1)], (0, 1))
    raise ValueError(name)


def check_embedded(tag, net, exp):
    small, big, big_cons, M, M0, M2 = D.readouts3(net, D.BOX3)
    check(f"{tag} parents", set(small["per"].keys()) == set(exp["per"].keys()))
    for s, e in exp["per"].items():
        v = small["per"][s]
        got = (v["cells_P"], v["cells_Q"], v["cells_live"],
               v["regions_f"], v["z_all"])
        check(f"{tag} per {s}", got == e)
    check(f"{tag} glued",
          (small["P_B"], small["Q_B"], small["ref_B"], small["f_B"]) == exp["gl"])
    check(f"{tag} M", M == exp["M"])
    check(f"{tag} big glued",
          (big["P_B"], big["Q_B"], big["ref_B"], big["f_B"]) == exp["big"])
    check(f"{tag} big P==P_R2", big["P_B"] == exp["big"][0])


def part_embedded():
    for nu, exp in NU_TABLE.items():
        check_embedded(f"B4 nu={nu}", net_wnu3(1, 3, nu), exp)
    for name, exp in D_TABLE.items():
        check_embedded(f"B5 {name}", dnet_D(name), exp)


def main():
    t0 = time.time()
    print("[probe] Part A hand groups")
    part_a()
    print(f"  done ({time.time()-t0:.1f}s)")
    print("[probe] dim3d instances")
    part_dim3d()
    print(f"  done ({time.time()-t0:.1f}s)")
    print("[probe] G1")
    part_g1()
    print(f"  done ({time.time()-t0:.1f}s)")
    print("[probe] certified-box witness")
    part_witness()
    print(f"  done ({time.time()-t0:.1f}s)")
    print("[probe] embedded tables (six nu-reps + six D-nets)")
    part_embedded()
    print(f"  done ({time.time()-t0:.1f}s)")
    print()
    if FAILS:
        print(f"PROBE FAIL: {len(FAILS)} failing checks "
              f"({N_OK} passed):")
        for f in FAILS:
            print(f"  - {f}")
        sys.exit(1)
    print(f"ALL_PASS {N_OK} checks, 0 fails "
          f"({time.time()-t0:.1f}s)")


if __name__ == "__main__":
    main()
