#!/usr/bin/env python3
"""Exp-020 probe: validate the d=3 wall-inventory machinery and the
FROZEN README tables BEFORE the registered run (house discipline:
probe first, FAILs preserved, corrections via E-020-N before run-1).

Parts:
  A — the embedded nu-family vs the REGISTERED exp-017 artifacts
      (per-parent tuples [0,1,2,3,5], glued glob[0:4], M, P_R^2
      glob[5]) + the fresh frozen-tropics certified-big addendum
      (P-A4 at probe scale) + forward equality d3-vs-d2.
  B — the tilted-3D family N3: HAND-frozen moved-wall tables (the
      discriminators where the stretched map differs from d=2),
      the ==d2 tables (internal/edge/silent/above-both), the
      shadow-reduction check d3mach-vs-tropics on the STRETCHED
      box [−2,2]×[−4,4] (P-B1 at probe scale), M formula.
  C — the non-prism family N3c: the frozen witness tables W1–W6
      and stratum rows S1–S3 (README §4.2/§4.2b), M formula,
      forward check f = relu(relu(x2)+relu(x3)).
Costs are measured at the worst-case grid parameters (P-A/B/C
cost rows) for the §6 run registration."""

import os
import sys
import time
import json
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
E19 = os.path.normpath(os.path.join(
    HERE, "..", "exp-019-d3-extension"))
sys.path.insert(0, E19)
sys.path.insert(0, HERE)
import d3mach as D                     # exp-019 module (audit-closed)

E17 = os.path.normpath(os.path.join(
    HERE, "..", "exp-017-tropical-sizes-probe"))
sys.path.insert(0, E17)
import tropics as T                    # FROZEN d=2 machinery (read-only)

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


def relu(x):
    return x if x > 0 else F(0)


# ----------------------------------------------------- net builders --

def net_wnu(w, delta, nu):
    """The exp-013 d=2 nu-family net (definition copied verbatim
    from run_exp013.py — frozen)."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([2, 2, 3, 1], [
        ([[w, F(0)], [F(0), F(1)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_wnu3(w, delta, nu):
    """The nu-family embedded at d=3 (exp-019's construction)."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([3, 2, 3, 1], [
        ([[w, F(0), F(0)], [F(0), F(1), F(0)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_n3(w, delta, nu):
    """Part B: the tilted-3D family N3 = [3,2,3,1], u2 = x2+x3."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([3, 2, 3, 1], [
        ([[w, F(0), F(0)], [F(0), F(1), F(1)]], [delta, F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def net_n3c(w, delta, nu):
    """Part C: the non-prism family N3c = [3,3,3,1]."""
    w, delta, nu = F(w), F(delta), F(nu)
    return rp.Net([3, 3, 3, 1], [
        ([[w, F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]],
         [delta, F(0), F(0)]),
        ([[F(1), F(-nu), F(-nu)], [F(1), F(-nu), F(-nu)],
          [F(0), F(1), F(1)]], [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def fnet(net, p):
    return rp.forward(net, p)[0][0]


def M_formula(w, delta, nu):
    """The E-020-pre-1 corrected hand formula (README §0)."""
    w, delta, nu = F(w), F(delta), F(nu)
    M2 = abs(delta / w)
    for a in (nu, 1 - nu, 1 + nu):
        if a != 0:
            M2 = max(M2, abs(delta / a))
    return F(2) + abs(delta / w) + M2


def per5(box_out):
    """d=3 per-parent 5-tuples (cells_P, cells_Q, cells_live,
    regions_f, z_all) keyed by parent tuple."""
    return {s: (v["cells_P"], v["cells_Q"], v["cells_live"],
                v["regions_f"], v["z_all"])
            for s, v in box_out["per"].items()}


def per5_d2(box_out):
    """d=2 tropics per-parent 5-tuples (same fields; paths and
    cells_all dropped)."""
    return {s: (v["cells_P"], v["cells_Q"], v["cells_live"],
                v["regions_f"], v["z_all"])
            for s, v in box_out["per"].items()}


def glued4(box_out):
    return (box_out["P_B"], box_out["Q_B"],
            box_out["ref_B"], box_out["f_B"])


STRETCHED = [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(2)),
             ((F(0), F(1)), F(4)), ((F(0), F(-1)), F(4))]

GRID3 = [(F(i), F(j), F(k))
         for i in range(-2, 3) for j in range(-2, 3)
         for k in range(-2, 3)]
EXTRA3 = [(F(-1), F(2), F(2)), (F(-5, 2), F(3, 2), F(1)),
          (F(1, 2), F(-7, 2), F(2)), (F(3), F(0), F(-4))]

with open(os.path.join(E17, "results", "results.json")) as f:
    E17R = json.load(f)["nets"]


def reg_row(w, d, nu):
    return E17R[f"({F(w)},{F(d)},{F(nu)})"]


def reg_per5(row):
    """Registered d=2 per rows (list-index fields 0,1,2,3,5)."""
    out = {}
    for s, vals in row["per"].items():
        st = tuple(int(c) for c in s.strip("()").split(", "))
        v = [F(x) for x in vals]
        out[st] = (v[0], v[1], v[2], v[3], v[5])
    return out


def reg_glued(row):
    g = [F(x) for x in row["glob"]]
    return (g[0], g[1], g[2], g[3])


# =========================================================== Part A ==

def part_a():
    print("--- Part A: embedded sweep spot checks ---")
    # forward equality: f(embedded)(x1,x2,x3) == f(d2)(x1,x2)
    pts2 = [(F(i), F(j)) for i in range(-3, 4) for j in range(-3, 4)]
    for (w, d, nu) in [(1, 3, F(1, 2)), (1, 7, F(-1, 2)),
                       (2, 5, 0), (-1, 4, 1)]:
        n2, n3 = net_wnu(w, d, nu), net_wnu3(w, d, nu)
        ok = all(fnet(n3, (p[0], p[1], F(k))) == fnet(n2, p)
                 for p in pts2 for k in (-1, 0, 1))
        check(f"A-forward ({w},{d},{nu})", ok)

    spots = [(1, 3, F(-1)), (1, 3, F(-1, 2)), (1, 3, 0), (1, 3, 1),
             (1, 3, 2), (1, 3, F(3, 2)),          # E-020-pre-1 witness
             (1, 7, F(-1, 2)), (1, 7, F(1, 2)),   # worst-case M = 23
             (2, 7, 2), (-1, 7, F(1, 2)), (2, -7, F(-1, 2)),
             (1, 2, F(1, 2)), (1, -2, -1), (1, 0, F(1, 2)),
             (1, -3, F(1, 2)), (2, 4, 0)]
    for (w, d, nu) in spots:
        tag = f"A ({w},{d},{nu})"
        row = reg_row(w, d, nu)
        small, big, big_cons, M, M0, M2 = D.readouts3(
            net_wnu3(w, d, nu), D.BOX3)
        check(f"{tag} per", per5(small) == reg_per5(row))
        check(f"{tag} glued", glued4(small) == reg_glued(row))
        check(f"{tag} M", M == F(row["M"]) == M_formula(w, d, nu))
        check(f"{tag} P_R", big["P_B"] == F(row["glob"][5]))
        # P-A4 at probe scale: big tuple vs fresh frozen-tropics
        n2 = net_wnu(w, d, nu)
        bigc2, M2d = T.certified_box(n2)
        big2 = T.tropical_box(n2, bigc2, with_paths=False)
        check(f"{tag} big==addendum",
              M2d == M and glued4(big) == glued4(big2))


# =========================================================== Part B ==

B_HAND = {
    # moved-wall discriminators: Part B differs from registered d=2
    (1, 3, F(1, 2)): {"per": {(1, 0): (1, 1, 1, 1, 1),
                              (1, 1): (2, 2, 2, 1, 0)},
                      "gl": (3, 3, 3, 2), "M": F(11)},
    (1, 4, F(1, 2)): {"per": {(1, 0): (1, 1, 1, 1, 1),
                              (1, 1): (1, 1, 1, 1, 0)},   # stratum
                      "gl": (2, 2, 2, 2), "M": F(14)},
    (1, 4, 1): {"per": {(1, 0): (1, 1, 1, 1, 1),
                        (1, 1): (2, 2, 2, 1, 0)},
                "gl": (2, 3, 3, 2), "M": F(10)},
    (1, 5, 1): {"per": {(1, 0): (1, 1, 1, 1, 1),
                        (1, 1): (2, 2, 2, 1, 0)},
                "gl": (2, 3, 3, 2), "M": F(12)},
    (1, 5, F(3, 2)): {"per": {(1, 0): (1, 1, 1, 1, 1),
                              (1, 1): (2, 2, 2, 1, 0)},
                      "gl": (3, 3, 3, 2), "M": F(17)},
    (1, 3, F(1, 8)): {"per": {(1, 0): (1, 1, 1, 1, 1),
                              (1, 1): (1, 1, 1, 1, 0)},  # below wall
                      "gl": (2, 2, 2, 2), "M": F(29)},
}

# Part B == registered d=2 (internal / level-1 edge / silent /
# above-both-walls external / below-both-walls external ν<0):
# box-independent criteria
B_EQA = [(1, 1, 1), (1, 1, 2), (1, 1, 0), (1, 1, -1),
         (1, 0, F(1, 2)), (1, 2, F(1, 2)), (1, -3, F(1, 2)),
         (1, 5, 2), (1, 3, F(3, 2)), (1, 3, F(-1, 2))]


def part_b():
    print("--- Part B: tilted-3D family ---")
    # forward: f == relu(x2+x3) for ALL parameters
    for (w, d, nu) in [(1, 3, F(1, 2)), (2, 7, F(3, 2)), (-1, 5, 0),
                       (1, 7, F(-1, 2))]:
        net = net_n3(w, d, nu)
        ok = all(fnet(net, p) == relu(p[1] + p[2])
                 for p in GRID3 + EXTRA3)
        check(f"B-forward ({w},{d},{nu})", ok)

    anchors = list(B_HAND.keys()) + B_EQA
    for (w, d, nu) in anchors:
        tag = f"B ({w},{d},{nu})"
        net = net_n3(w, d, nu)
        small, big, big_cons, M, M0, M2 = D.readouts3(net, D.BOX3)
        check(f"{tag} M-formula", M == M_formula(w, d, nu))
        # shadow reduction (P-B1): d3mach == tropics on STRETCHED
        st = T.tropical_box(net_wnu(w, d, nu), STRETCHED,
                            with_paths=False)
        check(f"{tag} shadow per", per5(small) == per5_d2(st))
        check(f"{tag} shadow glued", glued4(small) == glued4(st))
        if (w, d, nu) in B_HAND:
            exp = B_HAND[(w, d, nu)]
            check(f"{tag} HAND per", per5(small) == exp["per"])
            check(f"{tag} HAND glued", glued4(small) == exp["gl"])
            check(f"{tag} HAND M", M == exp["M"])
        else:
            row = reg_row(w, d, nu)
            check(f"{tag} ==d2 per", per5(small) == reg_per5(row))
            check(f"{tag} ==d2 glued", glued4(small) == reg_glued(row))
            check(f"{tag} ==d2 M", M == F(row["M"]))
        # global layer == d=2 global (P-B3): vs fresh tropics big
        n2 = net_wnu(w, d, nu)
        bigc2, M2d = T.certified_box(n2)
        big2 = T.tropical_box(n2, bigc2, with_paths=False)
        check(f"{tag} big==d2big",
              M2d == M and glued4(big) == glued4(big2))
        if (w, d, nu) in [(1, 4, F(1, 2)), (1, 3, F(1, 2))]:
            # stratum / discriminator vs registered P_R^2 (P-B3)
            row = reg_row(w, d, nu)
            check(f"{tag} P_R==d2", big["P_B"] == F(row["glob"][5]))


# =========================================================== Part C ==

C_TABLE = {
    # witnesses W1–W6 (README §4.2)
    "W1": {"p": (1, 1, 2),
           "per": {(1, 1, 1): (2, 2, 2, 1, 0),
                   (1, 1, 0): (2, 2, 2, 1, 0),
                   (1, 0, 1): (2, 2, 2, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1),
                   (0, 1, 1): (1, 1, 1, 1, 0),
                   (0, 1, 0): (1, 1, 1, 1, 0),
                   (0, 0, 1): (1, 1, 1, 1, 0),
                   (0, 0, 0): (1, 1, 1, 1, 3)},
           "gl": (8, 5, 8, 4), "M": F(4), "big": (8, 5, 8, 4)},
    "W2": {"p": (1, 1, 1),
           "per": {(1, 1, 1): (2, 2, 2, 1, 0),
                   (1, 1, 0): (2, 2, 2, 1, 0),
                   (1, 0, 1): (2, 2, 2, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1),
                   (0, 1, 1): (1, 1, 1, 1, 0),
                   (0, 1, 0): (1, 1, 1, 1, 0),
                   (0, 0, 1): (1, 1, 1, 1, 0),
                   (0, 0, 0): (1, 1, 1, 1, 3)},
           "gl": (5, 5, 8, 4), "M": F(4), "big": (5, 5, 8, 4)},
    "W3": {"p": (1, 1, 0),
           "per": {(1, 1, 1): (1, 1, 1, 1, 0),
                   (1, 1, 0): (1, 1, 1, 1, 0),
                   (1, 0, 1): (1, 1, 1, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1),
                   (0, 1, 1): (1, 1, 1, 1, 2),
                   (0, 1, 0): (1, 1, 1, 1, 2),
                   (0, 0, 1): (1, 1, 1, 1, 2),
                   (0, 0, 0): (1, 1, 1, 1, 3)},
           "gl": (8, 2, 8, 4), "M": F(4), "big": (8, 2, 8, 4)},
    "W4": {"p": (1, 5, 1),
           "per": {(1, 1, 1): (2, 2, 2, 1, 0),
                   (1, 1, 0): (1, 1, 1, 1, 0),
                   (1, 0, 1): (1, 1, 1, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1)},
           "gl": (2, 5, 5, 4), "M": F(12), "big": (5, 5, 8, 4)},
    "W5": {"p": (1, 5, 2),
           "per": {(1, 1, 1): (2, 2, 2, 1, 0),
                   (1, 1, 0): (2, 2, 2, 1, 0),
                   (1, 0, 1): (2, 2, 2, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1)},
           "gl": (7, 5, 7, 4), "M": F(12), "big": (8, 5, 8, 4)},
    "W6": {"p": (1, 4, F(1, 2)),
           "per": {(1, 1, 1): (1, 1, 1, 1, 0),   # stratum point
                   (1, 1, 0): (1, 1, 1, 1, 0),
                   (1, 0, 1): (1, 1, 1, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1)},
           "gl": (4, 4, 4, 4), "M": F(14), "big": (8, 5, 8, 4)},
    # stratum rows S1–S3 (README §4.2b)
    "S1": {"p": (1, 3, F(1, 2)),
           "per": {(1, 1, 1): (2, 2, 2, 1, 0),
                   (1, 1, 0): (1, 1, 1, 1, 0),   # segment stratum
                   (1, 0, 1): (1, 1, 1, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1)},
           "gl": (5, 5, 5, 4), "M": F(11), "big": (8, 5, 8, 4)},
    "S2": {"p": (1, 4, 1),
           "per": {(1, 1, 1): (2, 2, 2, 1, 0),
                   (1, 1, 0): (1, 1, 1, 1, 0),
                   (1, 0, 1): (1, 1, 1, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1)},
           "gl": (2, 5, 5, 4), "M": F(10), "big": (5, 5, 8, 4)},
    "S3": {"p": (1, 5, F(3, 2)),
           "per": {(1, 1, 1): (2, 2, 2, 1, 0),
                   (1, 1, 0): (1, 1, 1, 1, 0),
                   (1, 0, 1): (1, 1, 1, 1, 0),
                   (1, 0, 0): (1, 1, 1, 1, 1)},
           "gl": (5, 5, 5, 4), "M": F(17), "big": (8, 5, 8, 4)},
}


def part_c():
    print("--- Part C: non-prism family ---")
    # forward: f == relu(relu(x2)+relu(x3)) for ALL parameters
    for (w, d, nu) in [(1, 1, 2), (1, 5, F(3, 2)), (2, 7, 0),
                       (1, 4, F(1, 2))]:
        net = net_n3c(w, d, nu)
        ok = all(fnet(net, p) == relu(relu(p[1]) + relu(p[2]))
                 for p in GRID3 + EXTRA3)
        check(f"C-forward ({w},{d},{nu})", ok)
    # f spot values (the 4 natural pieces)
    net = net_n3c(1, 1, 2)
    spots = [((1, 1, 1), F(2)), ((-1, 1, 1), F(2)),
             ((1, -1, 1), F(1)), ((-1, -1, 5), F(5)),
             ((1, 1, -5), F(1)), ((-2, -2, -2), F(0))]
    check("C f spots",
          all(fnet(net, p) == v for p, v in spots))

    for name, exp in C_TABLE.items():
        w, d, nu = exp["p"]
        net = net_n3c(w, d, nu)
        small, big, big_cons, M, M0, M2 = D.readouts3(net, D.BOX3)
        check(f"C {name} parents",
              set(small["per"].keys()) == set(exp["per"].keys()))
        check(f"C {name} per", per5(small) == exp["per"])
        check(f"C {name} glued", glued4(small) == exp["gl"])
        check(f"C {name} M", M == exp["M"] == M_formula(w, d, nu))
        check(f"C {name} big", glued4(big) == exp["big"])

    # mechanism predictions on non-witness internal nets (P-C4)
    for (d, nu) in [(0, F(1, 2)), (0, 2), (0, -1), (F(-3, 2), F(3, 2)),
                    (1, F(3, 2)), (F(-1, 2), F(1, 2))]:
        net = net_n3c(1, d, nu)
        small, big, _, M, _, _ = D.readouts3(net, D.BOX3)
        # internal: f_B = 4, ref_R = 8, M formula (spot P-C3)
        check(f"C struct ({d},{nu}) f_B", small["f_B"] == 4)
        check(f"C struct ({d},{nu}) ref_R", big["ref_B"] == 8)
        check(f"C struct ({d},{nu}) M", M == M_formula(1, d, nu))

    # ν<0 rows — the frozen witness tables have no ν<0
    # representative; these are derived from the REGISTERED §4.1
    # criteria (per-parent: (1,·,·) cells = 1 + [min m₁ < 0] with
    # min = u_min − ν·T_max > 0 at ν<0 ⟹ 1; (0,·,·) sign-locked
    # 1 cell, the b₂=0 side being a face; the ν<0 Q_B = 8 comes
    # from three |ν|T-forms + three u+|ν|T-forms + u + the
    # (0,0,0) zero-form's 0). Added pre-run to close the regime
    # matrix BEFORE the registered sweep.
    C_NEG = {
        (1, 1, -1): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                             (1, 1, 0): (1, 1, 1, 1, 0),
                             (1, 0, 1): (1, 1, 1, 1, 0),
                             (1, 0, 0): (1, 1, 1, 1, 1),
                             (0, 1, 1): (1, 1, 1, 1, 0),
                             (0, 1, 0): (1, 1, 1, 1, 0),
                             (0, 0, 1): (1, 1, 1, 1, 0),
                             (0, 0, 0): (1, 1, 1, 1, 3)},
                     "gl": (8, 8, 8, 4), "M": F(4),
                     "big": (8, 8, 8, 4)},
        (1, 3, F(-1, 2)): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                                   (1, 1, 0): (1, 1, 1, 1, 0),
                                   (1, 0, 1): (1, 1, 1, 1, 0),
                                   (1, 0, 0): (1, 1, 1, 1, 1)},
                           "gl": (4, 4, 4, 4), "M": F(11),
                           "big": (8, 8, 8, 4)},
    }
    for (w, d, nu), exp in C_NEG.items():
        tag = f"C neg ({w},{d},{nu})"
        net = net_n3c(w, d, nu)
        small, big, big_cons, M, M0, M2 = D.readouts3(net, D.BOX3)
        check(f"{tag} per", per5(small) == exp["per"])
        check(f"{tag} glued", glued4(small) == exp["gl"])
        check(f"{tag} M", M == exp["M"] == M_formula(w, d, nu))
        check(f"{tag} big", glued4(big) == exp["big"])

    # remaining class-map regime branches (values derived from the
    # registered §4.1 criteria; the shared mechanism branches
    # cross-checked against the registered d=2 analog rows):
    # external/edge+/silent at ν=0 (Q_B collapses: all-u or the
    # single 0-piece), edge+ ν<0 and ν>0, below-both-walls
    # external, and the silent-side level-1 edge.
    C_MAP = {
        (1, 3, 0): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                            (1, 1, 0): (1, 1, 1, 1, 0),
                            (1, 0, 1): (1, 1, 1, 1, 0),
                            (1, 0, 0): (1, 1, 1, 1, 1)},
                    "gl": (4, 1, 4, 4), "M": F(8), "big": (8, 2, 8, 4)},
        (1, 2, 0): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                            (1, 1, 0): (1, 1, 1, 1, 0),
                            (1, 0, 1): (1, 1, 1, 1, 0),
                            (1, 0, 0): (1, 1, 1, 1, 1)},
                    "gl": (4, 1, 4, 4), "M": F(6), "big": (8, 2, 8, 4)},
        (1, 2, -1): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                             (1, 1, 0): (1, 1, 1, 1, 0),
                             (1, 0, 1): (1, 1, 1, 1, 0),
                             (1, 0, 0): (1, 1, 1, 1, 1)},
                     "gl": (4, 4, 4, 4), "M": F(6), "big": (8, 8, 8, 4)},
        (1, -3, 0): {"per": {(0, 1, 1): (1, 1, 1, 1, 2),
                             (0, 1, 0): (1, 1, 1, 1, 2),
                             (0, 0, 1): (1, 1, 1, 1, 2),
                             (0, 0, 0): (1, 1, 1, 1, 3)},
                     "gl": (4, 1, 4, 4), "M": F(8), "big": (8, 2, 8, 4)},
        (1, 5, F(1, 2)): {"per": {(1, 1, 1): (1, 1, 1, 1, 0),
                                  (1, 1, 0): (1, 1, 1, 1, 0),
                                  (1, 0, 1): (1, 1, 1, 1, 0),
                                  (1, 0, 0): (1, 1, 1, 1, 1)},
                         "gl": (4, 4, 4, 4), "M": F(17),
                         "big": (8, 5, 8, 4)},
        (1, 2, F(1, 2)): {"per": {(1, 1, 1): (2, 2, 2, 1, 0),
                                  (1, 1, 0): (2, 2, 2, 1, 0),
                                  (1, 0, 1): (2, 2, 2, 1, 0),
                                  (1, 0, 0): (1, 1, 1, 1, 1)},
                          "gl": (7, 5, 7, 4), "M": F(8),
                          "big": (8, 5, 8, 4)},
        (1, -2, F(1, 2)): {"per": {(0, 1, 1): (1, 1, 1, 1, 0),
                                   (0, 1, 0): (1, 1, 1, 1, 0),
                                   (0, 0, 1): (1, 1, 1, 1, 0),
                                   (0, 0, 0): (1, 1, 1, 1, 3)},
                           "gl": (4, 1, 4, 4), "M": F(8),
                           "big": (8, 5, 8, 4)},
    }
    for (w, d, nu), exp in C_MAP.items():
        tag = f"C map ({w},{d},{nu})"
        net = net_n3c(w, d, nu)
        small, big, big_cons, M, M0, M2 = D.readouts3(net, D.BOX3)
        check(f"{tag} per", per5(small) == exp["per"])
        check(f"{tag} glued", glued4(small) == exp["gl"])
        check(f"{tag} M", M == exp["M"] == M_formula(w, d, nu))
        check(f"{tag} big", glued4(big) == exp["big"])


# =========================================================== costs ===

def costs():
    print("--- cost measurements (worst-case grid parameters) ---")
    for label, builder in [("A embed", net_wnu3), ("B tilted", net_n3),
                           ("C nonprism", net_n3c)]:
        for nu in (F(-1, 2), F(1, 2)):
            t0 = time.time()
            D.readouts3(builder(1, 7, nu), D.BOX3)
            dt = time.time() - t0
            print(f"{label} (1,7,{nu}): {dt:.2f}s")
    t0 = time.time()
    n2 = net_wnu(1, 7, F(-1, 2))
    bigc2, M2d = T.certified_box(n2)
    T.tropical_box(n2, bigc2, with_paths=False)
    print(f"d2 big addendum (1,7,-1/2) [M={M2d}]: "
          f"{time.time() - t0:.2f}s")
    t0 = time.time()
    T.tropical_box(net_wnu(1, 3, F(1, 2)), STRETCHED, with_paths=False)
    print(f"d2 stretched (1,3,1/2): {time.time() - t0:.2f}s")


if __name__ == "__main__":
    t_start = time.time()
    part_a()
    part_b()
    part_c()
    costs()
    dt = time.time() - t_start
    print(f"\nchecks passed: {N_OK}  failed: {len(FAILS)}  "
          f"({dt:.1f}s)")
    if FAILS:
        print("FAILS:")
        for f in FAILS:
            print(" -", f)
        print("PROBE: FAIL — diagnose, correct via E-020-N, "
              "re-probe before any registered run.")
        sys.exit(1)
    print("PROBE: ALL_PASS — the registered run may proceed with "
          "the measured cost profile.")
