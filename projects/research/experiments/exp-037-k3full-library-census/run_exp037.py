"""exp-037 — FC-P2: the full-library K=3 spanning census (T-28.6(a);
25-net primary + 3-straggler secondary).

Registered against knowledge/frontiers/FC/PREREGISTRATION-FC-P2.md
(commit 47be9aa, BEFORE this run).  Executor: first-hand; imports
the FROZEN exp-028 machinery (run_fc1.py) and exp-004's exact
dim2d, unmodified.

Procedure per net (prereg):
  R1  Atoms: full K<=2 library (kinds c/x1/x2/s/p as built by the
      frozen build_atoms) + ALL triple products over ALL deduped
      library forms (kind t, 8 sign variants).
  R2  Grid-LADDER constraint generation (1/2 base 289 pts;
      held-out ladders 1/4 (1089), 1/8 (4225), 1/16 (16641);
      first-ladder-with-fails added; caps: 24 iterations / 3000
      constraint points).
  R3  INCONSISTENT -> extract the dual certificate
      (solve [M^T; y^T] lam = [0; 1]) and VERIFY DIRECTLY by
      independent evaluation (every atom annihilated, integral
      f = 1) -> THEOREM (restriction argument).
      LADDER-CLEAN -> COMPLETE cell-wise verification: on each
      cell of the full-library arrangement (dim2d-realized sign
      patterns) every hinge has fixed sign, so the candidate
      expansion restricts to an exact bivariate polynomial
      (degree <= 3; 10 monomials); f restricts to an exact
      affine function (3 coefficients from 3 non-collinear
      rational cell vertices); COEFFICIENT EQUALITY per cell is
      the complete proof (no sampling; immune to slivers).
"""
import importlib.util
import json
import os
import time
from fractions import Fraction as F
from itertools import combinations, product

E028 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-028-hinge-expansions")
E004 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-004-nonidentifiable-pairs/run_exp004.py")
HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
e4 = _load("e4", E004)
reps = fc1.reps

PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30,
           7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29]
SECONDARY = [1, 4, 25]

BOXC = [((1, 0), F(4)), ((-1, 0), F(4)),
        ((0, 1), F(4)), ((0, -1), F(4))]
MONOS = [(i, j) for i in range(4) for j in range(4) if i + j <= 3]


def build_atoms3(forms_all):
    atoms = list(fc1.build_atoms(forms_all))
    for i, j, k in combinations(range(len(forms_all)), 3):
        di, dj, dk = forms_all[i], forms_all[j], forms_all[k]
        for s1, s2, s3 in product((1, -1), repeat=3):
            atoms.append({"kind": "t", "form1": di["form"], "s1": s1,
                          "form2": dj["form"], "s2": s2,
                          "form3": dk["form"], "s3": s3})
    return atoms


def atom_value3(a, x):
    k = a["kind"]
    if k == "t":
        v = F(1)
        for (frm, s) in ((a["form1"], a["s1"]), (a["form2"], a["s2"]),
                         (a["form3"], a["s3"])):
            (a1, a2, c) = frm
            t1 = s * (a1 * x[0] + a2 * x[1] + c)
            v *= t1 if t1 > 0 else F(0)
        return v
    return fc1.atom_value(a, x)


def expand(x, atoms, p):
    tot = F(0)
    for c, a in zip(x, atoms):
        if c != 0:
            tot += c * atom_value3(a, p)
    return tot


def _restrict_atom(a, sigma, lidx):
    """The atom's exact polynomial restriction to a cell with hinge
    sign pattern sigma; None if some ReLU factor is zero there."""
    poly = {m: F(0) for m in MONOS}
    poly[(0, 0)] = F(1)
    k = a["kind"]
    if k == "c":
        return poly
    if k == "x1":
        return {(1, 0): F(1), **{m: F(0) for m in MONOS
                                if m != (1, 0)}}
    if k == "x2":
        return {(0, 1): F(1), **{m: F(0) for m in MONOS
                                if m != (0, 1)}}
    if k == "s":
        frms = [(a["form"], a["s"])]
    elif k == "p":
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"])]
    else:
        frms = [(a["form1"], a["s1"]), (a["form2"], a["s2"]),
                (a["form3"], a["s3"])]
    for (frm, s) in frms:
        if s * sigma[lidx[frm]] <= 0:
            return None
        (a1, a2, c) = frm
        new = {m: F(0) for m in MONOS}
        for (i, jdeg), v in poly.items():
            if v == 0:
                continue
            if i + 1 + jdeg <= 3:
                new[(i + 1, jdeg)] += v * a1
            if i + jdeg + 1 <= 3:
                new[(i, jdeg + 1)] += v * a2
            new[(i, jdeg)] += v * c
        poly = new
    return poly


def cellwise_verify(net, x, atoms, forms_all):
    """COMPLETE per-cell coefficient proof of a LADDER-CLEAN
    candidate.  Returns (ok, n_cells, n_bad_cells)."""
    lines = [d["form"] for d in forms_all]
    lidx = {l: j for j, l in enumerate(lines)}
    n_cells = 0
    bad = 0
    for sigma in product((1, -1), repeat=len(lines)):
        cons = list(BOXC)
        for j, l in enumerate(lines):
            (a1, a2, c) = l
            cons.append(((-sigma[j] * a1, -sigma[j] * a2),
                         sigma[j] * c))
        if e4.dim2d(cons) != 2:
            continue
        n_cells += 1
        # rational vertices of the closed cell
        pts = []
        for (c1, c2) in combinations(cons, 2):
            (a1, b1), (a2, b2) = c1, c2
            det = a1[0] * a2[1] - a1[1] * a2[0]
            if det == 0:
                continue
            px = (b1 * a2[1] - a1[1] * b2) / det
            py = (a1[0] * b2 - b1 * a2[0]) / det
            if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
                pts.append((px, py))
        trip = None
        for (p1, p2, p3) in combinations(sorted(set(pts)), 3):
            d = (p2[0] - p1[0]) * (p3[1] - p1[1]) - \
                (p2[1] - p1[1]) * (p3[0] - p1[0])
            if d != 0:
                trip = (p1, p2, p3)
                break
        assert trip is not None, "full-dim cell lacks 3 vertices"
        (x1, y1), (x2, y2), (x3, y3) = trip
        v1, v2, v3 = (reps.net_eval(net, trip[0]),
                      reps.net_eval(net, trip[1]),
                      reps.net_eval(net, trip[2]))
        det = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        fa = ((v2 - v1) * (y3 - y1) - (v3 - v1) * (y2 - y1)) / det
        fb = ((v3 - v1) * (x2 - x1) - (v2 - v1) * (x3 - x1)) / det
        fc = v1 - fa * x1 - fb * y1
        # the candidate expansion's polynomial restriction
        tot = {m: F(0) for m in MONOS}
        for c, a in zip(x, atoms):
            if c == 0:
                continue
            pr = _restrict_atom(a, sigma, lidx)
            if pr is None:
                continue
            for m in MONOS:
                tot[m] += c * pr[m]
        ok = (tot[(0, 0)] == fc and tot[(1, 0)] == fa and
              tot[(0, 1)] == fb and
              all(tot[m] == 0 for m in MONOS if m[0] + m[1] >= 2))
        if not ok:
            bad += 1
    return (bad == 0, n_cells, bad)


def run_net(netk):
    net, _ = fc1.random_net(netk)
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    atoms = build_atoms3(forms_all)
    cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
               fc1.grid_points(F(-4), F(4), F(1, 8)),
               fc1.grid_points(F(-4), F(4), F(1, 16))]
    t0 = time.time()
    verdict = "UNRESOLVED-CAP"
    clean_x = None
    M = ys = None
    for it in range(1, 25):
        if len(cons_pts) > 3000:
            break
        ys = [reps.net_eval(net, p) for p in cons_pts]
        M = [[atom_value3(a, p) for a in atoms] for p in cons_pts]
        x, piv = fc1.rref_solve(M, ys)
        if x is None:
            print("  iter %d: INCONSISTENT over %d pts (rank %d) "
                  "(%.1fs)" % (it, len(cons_pts), len(piv),
                               time.time() - t0), flush=True)
            verdict = "INCONSISTENT"
            break
        fails = []
        for held in ladders:
            fails = [p for p in held
                     if expand(x, atoms, p) != reps.net_eval(net, p)]
            if fails:
                break
        print("  iter %d: consistent over %d pts (rank %d), "
              "ladder fails %d (%.1fs)"
              % (it, len(cons_pts), len(piv), len(fails),
                 time.time() - t0), flush=True)
        if not fails:
            verdict = "LADDER-CLEAN"
            clean_x = x
            break
        cons_pts = cons_pts + fails
    rec = {"net": netk, "forms": len(forms_all),
           "atoms": len(atoms), "verdict": verdict,
           "constraint_pts": len(cons_pts)}
    if verdict == "INCONSISTENT":
        A = [[M[r][c] for r in range(len(cons_pts))]
             for c in range(len(atoms))]
        A.append(list(ys))
        b = [F(0)] * len(atoms) + [F(1)]
        lam, piv2 = fc1.rref_solve(A, b)
        if lam is None:
            rec["cert_verified"] = False
            rec["note"] = "dual solve INCONSISTENT — duality breach"
            print("  DUAL SOLVE INCONSISTENT — HALT-worthy anomaly",
                  flush=True)
        else:
            bad_atoms = 0
            for c in range(len(atoms)):
                s = F(0)
                for i, w in enumerate(lam):
                    if w != 0:
                        s += w * M[i][c]
                if s != 0:
                    bad_atoms += 1
            fy = F(0)
            for i, w in enumerate(lam):
                if w != 0:
                    fy += w * ys[i]
            sup = sum(1 for w in lam if w != 0)
            rec.update({"cert_weights": sup,
                        "cert_bad_atoms": bad_atoms,
                        "cert_fy": str(fy),
                        "cert_verified": (bad_atoms == 0 and fy == 1)})
            print("  certificate: %d weights, %d/%d atoms "
                  "annihilated, integral f = %s (%.1fs)"
                  % (sup, len(atoms) - bad_atoms, len(atoms), fy,
                     time.time() - t0), flush=True)
    elif verdict == "LADDER-CLEAN":
        ok, n_cells, n_bad = cellwise_verify(net, clean_x, atoms,
                                            forms_all)
        rec.update({"cells": n_cells, "cells_bad": n_bad,
                    "cellwise": ok})
        print("  cell-wise: %s over %d cells (%d bad) (%.1fs)"
              % (ok, n_cells, n_bad, time.time() - t0), flush=True)
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


def main():
    t0 = time.time()
    print("FC-P2 registered run: full-library K=3 census "
          "(25 primary + 3 secondary)\n", flush=True)
    results = {"primary": {}, "secondary": {}, "verdict": None}
    n_inc = n_clean = n_unres = n_badcert = 0
    for netk in PRIMARY:
        print("PRIMARY rand%02d" % netk, flush=True)
        rec = run_net(netk)
        results["primary"][str(netk)] = rec
        v = rec["verdict"]
        if v == "INCONSISTENT" and rec.get("cert_verified"):
            n_inc += 1
        elif v == "LADDER-CLEAN" and rec.get("cellwise"):
            n_clean += 1
        else:
            n_unres += 1
            if v == "INCONSISTENT" and not rec.get("cert_verified"):
                n_badcert += 1
    for netk in SECONDARY:
        print("SECONDARY rand%02d" % netk, flush=True)
        rec = run_net(netk)
        results["secondary"][str(netk)] = rec
    vtxt = ("primary: %d INCONSISTENT-with-verified-certificate, "
            "%d LADDER-CLEAN-cellwise-proven, %d unresolved (%d cert "
            "failures); secondary in JSON; total %.0fs"
            % (n_inc, n_clean, n_unres, n_badcert, time.time() - t0))
    results["verdict"] = vtxt
    print("\nVERDICT: " + vtxt)
    json.dump(results, open(os.path.join(HERE, "results-e037.json"),
                            "w"), indent=1)
    print("results -> %s/results-e037.json" % HERE)


if __name__ == "__main__":
    main()
