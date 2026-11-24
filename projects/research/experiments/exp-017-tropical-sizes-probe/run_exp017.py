#!/usr/bin/env python3
"""Exp-017 REGISTERED RUN (README §6): the 408-net nu-family grid +
the exp-016 six, exact tropical split sizes vs the FROZEN corrected
tables (§4.1/§4.2/§4.3, corrections E-017-a..f), adjudicating:

  P-A  per-parent table per class (all 408, both w-signs),
  P-B  global table per class incl. every split rule,
  P-C  the six,
  P-D' tropical-signature constancy per exp-015 reader-sign census
       class (table_key), with the two REGISTERED exception
       mechanisms: the reader-sign wall (CIIb nu=0 vs nu!=0: Q_B)
       and the nu=1 wall (P_B / P_R2 per E-017-f); any other
       non-constancy is a NEW FINDING,
  P-E  the inequality chain regions(f) <= refinement <= FD-paths
       per net + strictness data (conjecture-grade; analysis.md
       refines the iff),
  P-F  per-parent pruned Newton polygons: vertices in {1,2,4},
       4 => parallelogram, never a triangle (conjecture).

Exact Fractions; no randomness; CPU-only. Output: printed verdicts
(run-output.txt via tee) + results/results.json.
"""

import json
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction

import tropics as T

F = Fraction
rp = T.rp

import importlib.util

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
e15 = _load("run_exp015",
            os.path.join(ROOT, "experiments",
                         "exp-015-admissible-sign-census",
                         "run_exp015.py"))
e16 = _load("run_exp016",
            os.path.join(ROOT, "experiments",
                         "exp-016-fourth-mechanism-probe",
                         "run_exp016.py"))

SMALL = rp.box_constraints(2)
FAILS = []


def check(cond, msg):
    if not cond:
        print(f"  FAIL  {msg}")
        FAILS.append(msg)
    return cond


# ------------------------------------------------- frozen tables (§4)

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

# §4.2 base values (P_B, Q_B, ref, f_B, FD_total, P_R2); the
# E-017-c/d/f split rules are applied in expect_global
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

# §4.3 the six: (P_B, Q_B, ref, f_B, FD_total, expanded_P, P_R2)
TABLE_SIX = {
    "D1":  (4, 1, 4, 4, 8, 2, 4),
    "D1p": (4, 1, 4, 4, 8, 2, 4),
    "D2":  (4, 1, 4, 4, 7, 2, 4),
    "D3":  (4, 1, 4, 4, 13, 2, 4),
    "D4":  (2, 1, 2, 2, 4, 2, 4),
    "D5":  (1, 1, 1, 1, 6, 2, 1),
}


def expect_global(w, d, nu):
    """§4.2 prediction with the E-017-c/d/f split rules (frozen)."""
    c = e13.cell_of(w, d, nu)
    t = list(TABLE_GLOB[c])
    nu = F(nu)
    if c == "CI" and nu == 1:
        t[0] = 3          # E-017-f(i)
    if c == "CIIa" and nu == 1:
        t[0] = 2
    if c == "CIIb" and nu == 1:
        t[0] = 1
    if c == "CIIb" and nu == 0:
        t[1] = 1
    if nu == 1 and c in ("CI", "CIIa", "CIIb", "CIII"):
        t[5] = 3          # E-017-f(ii)
    return c, tuple(t)


def per_tuple(res, s):
    v = res["per"][s]
    return (v["cells_P"], v["cells_Q"], v["cells_live"],
            v["regions_f"], v["paths_s"], v["z_all"])


def glob_tuple(small, big):
    return (small["P_B"], small["Q_B"], small["ref_B"],
            small["f_B"], small["fd_total"], big["P_B"])


# ----------------------------------------------------------- helpers --

def hull_data(net, small, big_cons):
    """Per-parent pruned-hull survivor counts, Newton vertex counts,
    and P-F shape classification over ALL big-box-full-dim parents."""
    wts = {j: F(net.layers[2][0][0][j]) for j in small["Jp"]}
    out = {}
    pf_ok = True
    for s in sorted(small["forms_all"].keys()):
        surv = T.pruned_hull(small["sigma1"], small["forms_all"], s,
                             small["Jp"], wts, big_cons)
        if surv is None:
            continue
        verts = T.hull2d_vertices([ra for (ra, ba) in surv])
        n = len(verts)
        if n == 4:
            shape = ("parallelogram"
                     if verts[0][0] + verts[2][0] == verts[1][0] + verts[3][0]
                     and verts[0][1] + verts[2][1] == verts[1][1] + verts[3][1]
                     else "quad-NOT-parallelogram")
        elif n == 3:
            shape = "TRIANGLE"
        elif n == 2:
            shape = "segment"
        else:
            shape = "point"
        if shape in ("TRIANGLE", "quad-NOT-parallelogram"):
            pf_ok = False
        out[str(s)] = {"survivors": len(surv),
                       "verts": [[str(a), str(b)] for (a, b) in verts],
                       "shape": shape}
    return out, pf_ok


def analyze(net):
    small = T.tropical_box(net, SMALL, with_paths=True)
    big_cons, M = T.certified_box(net)
    big = T.tropical_box(net, big_cons, with_paths=False)
    return small, big, big_cons, M


def jfrac(x):
    return str(x)


def sig_of(point, small, big):
    """P-D' signature: per-parent tuples + global tuple (strings)."""
    per = tuple(sorted((str(s), tuple(map(str, per_tuple(small, s))))
                       for s in small["per"]))
    return per + tuple(map(str, glob_tuple(small, big)))


# ---------------------------------------------------------------- main

def main():
    t0 = time.time()
    print("Exp-017 registered run: tropical split sizes, 408 grid + six")
    print("Exact Fractions, no randomness, CPU-only\n")

    grid = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    assert len(grid) == 408, len(grid)

    results = {"nets": {}, "census": {}, "counts": {}}
    pf_all_ok = True
    pe_ok = True
    pe_data = []

    # ---- family grid: P-A, P-B, P-E, P-F ----------------------------
    print("[grid] 408 nets: P-A per-parent, P-B global, P-E chain, P-F")
    for p in grid:
        w, d, nu = p
        cls, ge = expect_global(*p)
        net = e13.net_wnu(*p)
        small, big, big_cons, M = analyze(net)
        tag = f"({w},{d},{nu})"
        # P-A
        check(set(small["per"].keys()) == set(TABLE_PER[cls].keys()),
              f"{tag} P-A parents {sorted(small['per'].keys())} vs "
              f"{sorted(TABLE_PER[cls].keys())}")
        for s, exp in sorted(TABLE_PER[cls].items()):
            got = per_tuple(small, s)
            check(got == exp, f"{tag} P-A s={s}: {got} vs {exp}")
        check(small["law_all_ok"], f"{tag} P-A LAW")
        check(small["fd"] == set(e13.EXPECTED_FD[cls]),
              f"{tag} FD set vs exp-013 EXPECTED_FD")
        # P-B
        gt = glob_tuple(small, big)
        check(gt == ge, f"{tag} P-B global {gt} vs {ge}")
        check(small["f_B"] == 2 and big["f_B"] == 2,
              f"{tag} family f == sigma(x2): f_B == f_R2 == 2")
        # P-E
        if not (small["f_B"] <= small["ref_B"] <= small["fd_total"]):
            check(False, f"{tag} P-E chain "
                  f"{small['f_B']},{small['ref_B']},{small['fd_total']}")
            pe_ok = False
        # P-F
        hd, pf_ok = hull_data(net, small, big_cons)
        pf_all_ok = pf_all_ok and pf_ok
        check(pf_ok, f"{tag} P-F hulls {hd}")
        results["nets"][tag] = {
            "cohort": "grid", "class": cls,
            "per": {str(s): list(map(str, per_tuple(small, s)))
                    for s in small["per"]},
            "glob": list(map(str, gt)), "M": str(M),
            "f_B": small["f_B"], "ref_B": small["ref_B"],
            "fd_total": small["fd_total"],
            "strict_f_ref": small["f_B"] < small["ref_B"],
            "strict_ref_fd": small["ref_B"] < small["fd_total"],
            "hull": hd,
            "sig": sig_of(tag, small, big),
        }
        pe_data.append((cls, str(nu), small["f_B"], small["ref_B"],
                        small["fd_total"]))
    print(f"  grid done ({time.time() - t0:.1f} s elapsed)")

    # ---- the six: P-C, P-E, P-F -------------------------------------
    print("[six] P-C global tuples, P-E chain, P-F")
    for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
        net = e16.NETS[name]
        small, big, big_cons, M = analyze(net)
        exp = TABLE_SIX[name]
        got = (small["P_B"], small["Q_B"], small["ref_B"], small["f_B"],
               small["fd_total"], 2 ** len(small["Jp"]), big["P_B"])
        check(got == exp, f"six {name} P-C {got} vs {exp}")
        check(small["law_all_ok"], f"six {name} LAW")
        if not (small["f_B"] <= small["ref_B"] <= small["fd_total"]):
            check(False, f"six {name} P-E chain")
            pe_ok = False
        hd, pf_ok = hull_data(net, small, big_cons)
        pf_all_ok = pf_all_ok and pf_ok
        check(pf_ok, f"six {name} P-F hulls {hd}")
        results["nets"][name] = {
            "cohort": "six", "class": None,
            "per": {str(s): list(map(str, per_tuple(small, s)))
                    for s in small["per"]},
            "glob": list(map(str, got)), "M": str(M),
            "f_B": small["f_B"], "ref_B": small["ref_B"],
            "fd_total": small["fd_total"],
            "strict_f_ref": small["f_B"] < small["ref_B"],
            "strict_ref_fd": small["ref_B"] < small["fd_total"],
            "hull": hd, "sig": sig_of(name, small, big),
        }
        print(f"  {name}: {tuple(map(str, got))} f_R2={big['f_B']} "
              f"Q_R2={big['Q_B']} ref_R2={big['ref_B']} M={M}")
    print(f"  six done ({time.time() - t0:.1f} s elapsed)")

    # ---- P-D': census-class constancy -------------------------------
    print("[P-D'] grouping the 408 grid nets by exp-015 table_key")
    groups = defaultdict(list)
    for p in grid:
        st = e15.structure(e13.net_wnu(*p))
        groups[e15.table_key(st)].append(p)
    print(f"  {len(groups)} distinct reader-sign census classes "
          f"over the grid")
    pd_out = {"n_classes": len(groups), "groups": []}
    unpredicted = []
    for key, members in groups.items():
        classes = {e13.cell_of(*p) for p in members}
        sigs = defaultdict(list)
        for p in members:
            tag = f"({p[0]},{p[1]},{p[2]})"
            sigs[results["nets"][tag]["sig"]].append(p)
        entry = {
            "n_members": len(members),
            "classes": sorted(classes),
            "n_signatures": len(sigs),
            "members": [f"({w},{d},{nu})" for (w, d, nu) in members],
        }
        if len(sigs) > 1:
            # classify every signature pair by the members' nu strata
            keys = sorted(sigs.keys())
            mechs = set()
            for i in range(len(keys)):
                for j in range(i + 1, len(keys)):
                    A, B = sigs[keys[i]], sigs[keys[j]]
                    nuA = {str(p[2]) for p in A}
                    nuB = {str(p[2]) for p in B}
                    tagA = f"({A[0][0]},{A[0][1]},{A[0][2]})"
                    tagB = f"({B[0][0]},{B[0][1]},{B[0][2]})"
                    gA = [int(x) for x in results["nets"][tagA]["glob"]]
                    gB = [int(x) for x in results["nets"][tagB]["glob"]]
                    perA = results["nets"][tagA]["per"]
                    perB = results["nets"][tagB]["per"]
                    cols = {k for k in range(6) if gA[k] != gB[k]}
                    if perA != perB:
                        mechs.add("UNPREDICTED-per-parent-differs")
                        unpredicted.append((entry["members"], "per-parent"))
                        continue
                    # nu=1 wall (E-017-d/f): P_B and/or P_R2 columns,
                    # iff one side is exactly the nu=1 stratum
                    mech_nu1 = (nuA == {"1"}) != (nuB == {"1"})
                    # reader-sign wall (E-017-e): Q_B column, iff one
                    # side is exactly the nu=0 stratum
                    mech_rs = (nuA == {"0"}) != (nuB == {"0"})
                    allowed = set()
                    if mech_nu1:
                        allowed |= {0, 5}
                    if mech_rs:
                        allowed |= {1}
                    if cols <= allowed and allowed:
                        if mech_nu1:
                            mechs.add("nu1-wall (predicted, E-017-d/f)")
                        if mech_rs:
                            mechs.add("reader-sign (predicted, E-017-e)")
                    else:
                        mechs.add(f"UNPREDICTED-cols{sorted(cols)}"
                                  f"-nuA{sorted(nuA)}-nuB{sorted(nuB)}")
                        unpredicted.append((entry["members"],
                                            f"cols{sorted(cols)}"))
            entry["mechanisms"] = sorted(mechs)
        pd_out["groups"].append(entry)
    n_const = sum(1 for g in pd_out["groups"] if g["n_signatures"] == 1)
    n_pred_split = sum(1 for g in pd_out["groups"]
                       if g["n_signatures"] > 1
                       and all("UNPREDICTED" not in m
                               for m in g.get("mechanisms", [])))
    print(f"  constancy: {n_const}/{len(pd_out['groups'])} classes "
          f"single-signature; split classes with ONLY predicted "
          f"mechanisms: {n_pred_split}; UNPREDICTED: "
          f"{len(pd_out['groups']) - n_const - n_pred_split}")
    results["census"] = pd_out

    # ---- aggregates ---------------------------------------------------
    strict_by_class = defaultdict(set)
    for cls, nus, f_b, ref_b, fd in pe_data:
        strict_by_class[cls].add((f_b < ref_b, ref_b < fd))
    results["counts"] = {
        "grid": len(grid), "six": 6,
        "P_E_ok": pe_ok,
        "P_F_ok": pf_all_ok,
        "strict_f_ref_by_class": {c: sorted(s)
                                  for c, s in strict_by_class.items()},
        "n_census_classes": len(groups),
        "n_census_const": n_const,
        "n_census_pred_split": n_pred_split,
        "n_census_unpredicted": len(unpredicted),
    }
    print(f"\nP-E chain (f <= ref <= FD): {'ALL_OK' if pe_ok else 'VIOLATED'}")
    print(f"P-F factorization (no triangles/quads): "
          f"{'ALL_OK' if pf_all_ok else 'VIOLATED'}")
    print(f"strict (f < ref) by class: "
          f"{ {c: sorted(s) for c, s in strict_by_class.items()} }")

    dt = time.time() - t0
    print(f"\ntotal elapsed: {dt:.1f} s")
    if unpredicted:
        print(f"P-D' UNPREDICTED non-constancies: {len(unpredicted)} "
              f"(see results.json) -- NEW FINDINGS")
    if FAILS:
        print(f"VERDICT: {len(FAILS)} FAIL(S) (tables/mechanisms) -- "
              f"see above; §0 + analysis required")
        for m in FAILS[:30]:
            print(f"  FAIL: {m}")
        sys.exit(1)
    print("VERDICT: ALL_TABLE_CHECKS_PASS (P-A/P-B/P-C exact; P-E chain "
          "holds; P-F holds; P-D' adjudicated -- see census report)")

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as fh:
        json.dump(results, fh, indent=1, default=str)
    print(f"results written: results/results.json")


if __name__ == "__main__":
    main()
