#!/usr/bin/env python3
"""Exp-017 smoke probe (README §7): adjudicates the corrected hand
tables (§4.1 per-parent, §4.2 global incl. the E-017-c/d/f split
rules, §4.3 the exp-016 six) against the independent exact machinery
in tropics.py, plus the §7(v) cross-validations:

  (a) per-parent LAW: paths_s == cells_all * 2^{z_all} (exp-014's
      verified identity, recomputed by the subset counter);
  (b) f_B from the live-row gluing == exp-014 analyze()["f_regions"];
  (c) FD sets == exp-013 EXPECTED_FD[class] on every family probe net;
  (d) f == sigma(x2) for the family: f_B == 2 and f_R2 == 2;
  (e) certified-big-box machinery: on the gap-0 CI-family classes
      P_R2 == P_B (and Q/ref/f likewise) — a real check of the
      certificate; D4 is the designed gap instance (P_R2 == 4 > 2).

Supplementary (E-017-a(ii)): per-parent pruned_hull(P) survivor
counts and Newton-polygon vertex counts (P-F: no triangles).

Exact Fractions; no randomness; CPU-trivial. Output: probe-output.txt
(via tee). Any FAIL is a §0 correction-log entry; tables freeze
corrected before the registered run.
"""

import sys
import time
from fractions import Fraction

import tropics as T

F = Fraction
rp = T.rp

import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e13 = _load("run_exp013",
            os.path.join(ROOT, "experiments",
                         "exp-013-nu-family-phase-diagram",
                         "run_exp013.py"))
e14 = _load("run_exp014",
            os.path.join(ROOT, "experiments",
                         "exp-014-exact-structure-sizes-e2",
                         "run_exp014.py"))
e16 = _load("run_exp016",
            os.path.join(ROOT, "experiments",
                         "exp-016-fourth-mechanism-probe",
                         "run_exp016.py"))

SMALL = rp.box_constraints(2)
FAILS = []


def check(cond, msg):
    if cond:
        print(f"  PASS  {msg}")
    else:
        print(f"  FAIL  {msg}")
        FAILS.append(msg)


def per_tuple(res, s):
    v = res["per"][s]
    return (v["cells_P"], v["cells_Q"], v["cells_live"],
            v["regions_f"], v["paths_s"], v["z_all"])


def glob_tuple(small, big):
    return (small["P_B"], small["Q_B"], small["ref_B"],
            small["f_B"], small["fd_total"], big["P_B"])


def fmt_pt(p):
    w, d, nu = p
    return f"(w={w}, d={d}, nu={nu})"


# ----------------------------------------------------- registered tables

REPS = {
    "CI":    (F(1), F(0), F(1)),
    "CIo":   (F(1), F(0), F(0)),
    "CIm":   (F(1), F(0), F(-1)),
    "CIIa":  (F(1), F(3), F(2)),
    "CIIb":  (F(1), F(3), F(-1)),
    "CIII":  (F(1), F(-3), F(1)),
    "CIIIo": (F(1), F(-3), F(0)),
    "CIIIp": (F(1), F(-3), F(-1)),
}

# §4.1: s -> (cells_P, cells_Q, cells_full, regions_f, paths, z)
TABLE_PER = {
    "CI":    {(0, 0): (1, 1, 1, 1, 8, 3), (1, 0): (1, 1, 1, 1, 2, 1),
              (0, 1): (1, 1, 1, 1, 1, 0), (1, 1): (2, 2, 2, 1, 2, 0)},
    "CIo":   {(0, 0): (1, 1, 1, 1, 8, 3), (1, 0): (1, 1, 1, 1, 2, 1),
              (0, 1): (1, 1, 1, 1, 4, 2), (1, 1): (1, 1, 1, 1, 1, 0)},
    "CIm":   {(0, 0): (1, 1, 1, 1, 8, 3), (1, 0): (1, 1, 1, 1, 2, 1),
              (0, 1): (1, 1, 1, 1, 1, 0), (1, 1): (1, 1, 1, 1, 1, 0)},
    "CIIa":  {(1, 0): (1, 1, 1, 1, 2, 1), (1, 1): (2, 2, 2, 1, 2, 0)},
    "CIIb":  {(1, 0): (1, 1, 1, 1, 2, 1), (1, 1): (1, 1, 1, 1, 1, 0)},
    "CIII":  {(0, 0): (1, 1, 1, 1, 8, 3), (0, 1): (1, 1, 1, 1, 1, 0)},
    "CIIIo": {(0, 0): (1, 1, 1, 1, 8, 3), (0, 1): (1, 1, 1, 1, 4, 2)},
    "CIIIp": {(0, 0): (1, 1, 1, 1, 8, 3), (0, 1): (1, 1, 1, 1, 1, 0)},
}

# corrected §4.2 base values: (P_B, Q_B, ref, f_B, FD_total, P_R2)
# — the E-017-c/d/f split rules are applied in expect_global
TABLE_GLOB = {
    "CI":    (4, 3, 4, 2, 13, 4),
    "CIo":   (4, 2, 4, 2, 15, 4),
    "CIm":   (4, 4, 4, 2, 12, 4),
    "CIIa":  (3, 3, 3, 2, 4, 4),
    "CIIb":  (2, 2, 2, 2, 3, 4),
    "CIII":  (2, 1, 2, 2, 9, 4),
    "CIIIo": (2, 1, 2, 2, 12, 4),
    "CIIIp": (2, 2, 2, 2, 9, 4),
}


def expect_global(w, d, nu):
    """§4.2 prediction with the E-017-c/d/f split rules."""
    c = e13.cell_of(w, d, nu)
    t = list(TABLE_GLOB[c])
    nu = F(nu)
    if c == "CI" and nu == 1:
        t[0] = 3          # E-017-f(i): B+/D+ form merge inside B
    if c == "CIIa" and nu == 1:
        t[0] = 2
    if c == "CIIb" and nu == 1:
        t[0] = 1
    if c == "CIIb" and nu == 0:
        t[1] = 1
    if nu == 1 and c in ("CI", "CIIa", "CIIb", "CIII"):
        t[5] = 3          # E-017-f(ii): global u1/sum-piece merge
    return c, tuple(t)


# §7(iv) wall rows
WALLS = []
for sg in (1, -1):
    WALLS += [(sg, 3, F(1, 2)), (sg, 4, 1), (sg, 5, F(3, 2)), (sg, 2, 0)]
    WALLS += [(sg, 2, 1), (sg, 3, 1)]                      # CIIa nu=1
    WALLS += [(sg, 4, 1), (sg, 5, 1), (sg, 7, 1)]         # CIIb nu=1
    WALLS += [(sg, 3, 0), (sg, 4, 0), (sg, 5, 0), (sg, 7, 0)]  # nu=0
    for nu in e13.NUS:
        WALLS += [(sg, 2, nu), (sg, -2, nu)]              # |d|=2|w| edges
WALLS += [(2, 5, F(1, 2)), (2, 7, F(3, 2)), (2, 4, 0),
          (2, 5, 1), (2, 7, 1), (2, 5, 0), (2, 7, 0)]
for nu in e13.NUS:
    WALLS += [(2, 4, nu), (2, -4, nu)]
WALLS = sorted({tuple(F(x) for x in p) for p in WALLS})

# §4.3 the six: (P_B, Q_B, ref, f_B, FD_total, expanded_P, P_R2)
TABLE_SIX = {
    "D1":  (4, 1, 4, 4, 8, 2, 4),
    "D1p": (4, 1, 4, 4, 8, 2, 4),
    "D2":  (4, 1, 4, 4, 7, 2, 4),
    "D3":  (4, 1, 4, 4, 13, 2, 4),
    "D4":  (2, 1, 2, 2, 4, 2, 4),
    "D5":  (1, 1, 1, 1, 6, 2, 1),
}

GAP0 = {"CI", "CIo", "CIm"}


# ------------------------------------------------------------ helpers --

def analyze_net(net):
    small = T.tropical_box(net, SMALL, with_paths=True)
    big_cons, M = T.certified_box(net)
    big = T.tropical_box(net, big_cons, with_paths=False)
    return small, big, big_cons, M


def check_family_point(p, tag, per_expect=None, glob_expect=None):
    """All checks for one family net (w, d, nu)."""
    print(f"[{tag}] {fmt_pt(p)} class={e13.cell_of(*p)}")
    net = e13.net_wnu(*p)
    cls = e13.cell_of(*p)
    small, big, big_cons, M = analyze_net(net)
    ge = glob_expect if glob_expect is not None \
        else expect_global(*p)[1]
    pe = per_expect if per_expect is not None else TABLE_PER[cls]
    # per-parent table
    check(set(small["per"].keys()) == set(pe.keys()),
          f"{tag} parents {sorted(small['per'].keys())} == "
          f"{sorted(pe.keys())}")
    for s, exp in sorted(pe.items()):
        got = per_tuple(small, s)
        check(got == exp, f"{tag} s={s}: {got} == {exp}")
    check(small["law_all_ok"], f"{tag} LAW paths==cells*2^z all parents")
    # global table
    gt = glob_tuple(small, big)
    check(gt == ge, f"{tag} global {gt} == {ge}")
    # cross-checks
    check(small["f_B"] == e14.analyze(net)["f_regions"],
          f"{tag} f_B == exp-014 f_regions ({small['f_B']})")
    check(small["fd"] == set(e13.EXPECTED_FD[cls]),
          f"{tag} FD set == EXPECTED_FD[{cls}]")
    check(small["f_B"] == 2 and big["f_B"] == 2,
          f"{tag} f == sigma(x2): f_B == 2 == f_R2")
    if cls in GAP0:
        check(big["P_B"] == small["P_B"] and
              big["Q_B"] == small["Q_B"] and
              big["ref_B"] == small["ref_B"],
              f"{tag} gap-0: P/Q/ref R2 == B "
              f"({small['P_B']},{small['Q_B']},{small['ref_B']})")
    # supplementary: pruned_hull + Newton (P-F: no triangles)
    surv_wts = {j: net.layers[2][0][0][j] for j in small["Jp"]}
    hull_info = {}
    for s in sorted(small["per"].keys()):
        surv = T.pruned_hull(small["sigma1"], small["forms_all"], s,
                             small["Jp"], surv_wts, big_cons)
        verts = T.hull2d_vertices([ra for (ra, ba) in surv])
        hull_info[s] = (len(surv), len(verts))
        check(len(verts) in (1, 2, 4),
              f"{tag} P-F s={s}: newton verts {len(verts)} in (1,2,4)")
    print(f"  hull(P|s) survivors/verts: {hull_info}")
    return small, big


# ----------------------------------------------------------------- main

def main():
    t0 = time.time()
    print("Exp-017 smoke probe -- adjudicating the corrected tables")
    print(f"box B = [-2,2]^2 (rp.box_constraints(2)); "
          f"exact Fractions; today's run\n")

    # ---- (i)+(ii) class representatives ---------------------------
    for cls, p in REPS.items():
        check_family_point(p, cls)
        print()

    # ---- (iv) wall rows -------------------------------------------
    for p in WALLS:
        check_family_point(p, "wall")
        print()

    # ---- (iii) the exp-016 six ------------------------------------
    print("[six] D1..D5 (§4.3)")
    for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        net = e16.NETS[name]
        small, big, big_cons, M = analyze_net(net)
        exp = TABLE_SIX[name]
        got = (small["P_B"], small["Q_B"], small["ref_B"],
               small["f_B"], small["fd_total"],
               2 ** len(small["Jp"]), big["P_B"])
        check(got == exp, f"six {name}: {got} == {exp}")
        check(small["law_all_ok"], f"six {name} LAW all parents")
        check(small["f_B"] == e14.analyze(net)["f_regions"],
              f"six {name} f_B == exp-014 f_regions ({small['f_B']})")
        print(f"  {name}: f_R2={big['f_B']} Q_R2={big['Q_B']} "
              f"ref_R2={big['ref_B']} M={M}")
    print()

    dt = time.time() - t0
    print(f"total checks elapsed: {dt:.2f} s")
    if FAILS:
        print(f"VERDICT: {len(FAILS)} FAIL(S) -- §0 correction log "
              f"entries required, tables re-frozen before the run")
        for m in FAILS:
            print(f"  FAIL: {m}")
        sys.exit(1)
    print("VERDICT: ALL_PASS -- corrected tables confirmed; freeze "
          "and proceed to the registered run")


if __name__ == "__main__":
    main()
