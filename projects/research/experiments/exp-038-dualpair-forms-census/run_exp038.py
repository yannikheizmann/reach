"""exp-038 — FC-P3: the DM dual-pair crossing-point forms census
(T-28.6(b) at K<=2-grade; 28 nets, two rungs).

Registered against knowledge/frontiers/FC/PREREGISTRATION-FC-P3.md
(commit b357419, BEFORE this run).  Executor: first-hand; imports
the FROZEN exp-028 machinery, exp-004 dim2d, and the exp-037
ladder / cell-wise / certificate layers, unmodified.

Per net (prereg):
  R1  Forms: library ∪ dual lines (in-box wall-pair crossings;
      normals n_i+n_j = rung 1, then also n_i-n_j = rung 2 if
      rung 1 is INCONSISTENT).
  R2  Grid-LADDER constraint generation (1/2 base; 1/4, 1/8,
      1/16 ladders; caps 24 iterations / 3000 points).
  R3  INCONSISTENT -> dual certificate, DIRECT verification
      (all atoms annihilated, integral f = 1) -> THEOREM; plus
      the OBSTRUCTION-LOCALIZATION record (support points,
      exact squared distances to the nearest wall-arrangement
      triple point, |mu|-mass fraction within 1/4).
      LADDER-CLEAN -> COMPLETE cell-wise coefficient check over
      the union arrangement; PASS -> PROVEN representable;
      FAIL -> continue with cell-wise falsifiers (exp-037
      continuation protocol).
"""
import importlib.util
import json
import os
import time
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
E037 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-037-k3full-library-census")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


r37 = _load("r37", os.path.join(E037, "run_exp037.py"))
cont = _load("cont", os.path.join(E037, "continuation_exp037.py"))
fc1 = r37.fc1
reps = fc1.reps

NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30,
        7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29,
        1, 4, 25]
BOXLO, BOXHI = F(-4), F(4)


def wall_triple_points(walls):
    """All rational points where >= 3 wall lines concur."""
    pts = {}
    for (w1, w2) in combinations(walls, 2):
        (a1, b1, c1), (a2, b2, c2) = w1, w2
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        px = (b1 * c2 - c1 * b2) / det
        py = (c1 * a2 - a1 * c2) / det
        through = [w for w in walls
                   if w[0] * px + w[1] * py + w[2] == 0]
        if len(through) >= 3:
            pts[(px, py)] = len(through)
    return pts


def dual_raw(walls, with_diff):
    out = []
    for (i, j) in combinations(range(len(walls)), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        px = (b1 * c2 - c1 * b2) / det
        py = (c1 * a2 - a1 * c2) / det
        if not (BOXLO <= px <= BOXHI and BOXLO <= py <= BOXHI):
            continue
        combos = [(a1 + a2, b1 + b2, "DUAL+:%d:%d" % (i, j))]
        if with_diff:
            combos.append((a1 - a2, b1 - b2,
                           "DUAL-:%d:%d" % (i, j)))
        for (na, nb, tag) in combos:
            if na == 0 and nb == 0:
                continue
            out.append((na, nb, -na * px - nb * py, tag))
    return out


def localization_record(lam, cons_pts, triples):
    """Certificate support + exact squared distances to the
    nearest wall triple point; |mu|-mass fraction within 1/4."""
    if not triples:
        return {"note": "no triple points"}
    sup = [(cons_pts[i], lam[i]) for i in range(len(cons_pts))
           if lam[i] != 0]
    total = sum(abs(w) for (_, w) in sup)
    near = F(0)
    dmin_dmax = []
    for (p, w) in sup:
        d2 = min((p[0] - q[0]) * (p[0] - q[0]) +
                 (p[1] - q[1]) * (p[1] - q[1]) for q in triples)
        dmin_dmax.append(d2)
        if d2 <= F(1, 16):                    # dist <= 1/4
            near += abs(w)
    ds = sorted(dmin_dmax)
    return {"support": len(sup),
            "d2_min": str(ds[0]), "d2_median": str(ds[len(ds) // 2]),
            "mass_within_quarter": str(near / total)}


def run_rung(netk, walls, triples, with_diff):
    net, _ = fc1.random_net(netk)
    raw = list(fc1.library_forms(net)) + dual_raw(walls, with_diff)
    forms_all = fc1.dedup_forms(raw)
    atoms = list(fc1.build_atoms(forms_all))
    print("  forms %d (walls %d), atoms %d"
          % (len(forms_all), len(walls), len(atoms)), flush=True)
    cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
               fc1.grid_points(F(-4), F(4), F(1, 8)),
               fc1.grid_points(F(-4), F(4), F(1, 16))]
    t0 = time.time()
    verdict = "UNRESOLVED-CAP"
    for it in range(1, 25):
        if len(cons_pts) > 3000:
            break
        ys = [reps.net_eval(net, p) for p in cons_pts]
        M = [[r37.atom_value3(a, p) for a in atoms] for p in cons_pts]
        x, piv = fc1.rref_solve(M, ys)
        if x is None:
            print("  iter %d: INCONSISTENT over %d pts (rank %d) "
                  "(%.1fs)" % (it, len(cons_pts), len(piv),
                               time.time() - t0), flush=True)
            A = [[M[r][c] for r in range(len(cons_pts))]
                 for c in range(len(atoms))]
            A.append(list(ys))
            b = [F(0)] * len(atoms) + [F(1)]
            lam, _ = fc1.rref_solve(A, b)
            if lam is None:
                return {"verdict": "INCONSISTENT",
                        "cert_verified": False,
                        "note": "duality breach", "pts": len(cons_pts)}
            bad = sum(1 for c in range(len(atoms))
                      if sum(w * M[i][c] for i, w in
                             enumerate(lam) if w != 0) != 0)
            fy = sum(w * ys[i] for i, w in enumerate(lam)
                     if w != 0)
            loc = localization_record(lam, cons_pts, triples)
            print("  certificate: %d weights, %d/%d atoms, "
                  "integral f = %s, verified=%s"
                  % (sum(1 for w in lam if w != 0), len(atoms) - bad,
                     len(atoms), fy, bad == 0 and fy == 1),
                  flush=True)
            print("  localization: %s" % loc, flush=True)
            return {"verdict": "INCONSISTENT",
                    "cert_weights": sum(1 for w in lam if w != 0),
                    "cert_verified": bad == 0 and fy == 1,
                    "pts": len(cons_pts), "localization": loc,
                    "seconds": round(time.time() - t0, 1)}
        fails = []
        for held in ladders:
            fails = [p for p in held
                     if r37.expand(x, atoms, p) != reps.net_eval(net, p)]
            if fails:
                break
        print("  iter %d: consistent over %d pts (rank %d), "
              "ladder fails %d (%.1fs)"
              % (it, len(cons_pts), len(piv), len(fails),
                 time.time() - t0), flush=True)
        if not fails:
            ok, nc, nb = r37.cellwise_verify(net, x, atoms, forms_all)
            print("  cell-wise: %s over %d cells (%d bad) (%.1fs)"
                  % (ok, nc, nb, time.time() - t0), flush=True)
            if ok:
                return {"verdict": "RESCUED-CELLWISE-PROVEN",
                        "cells": nc,
                        "seconds": round(time.time() - t0, 1)}
            _, nb2, fals = cont.cellwise_falsifiers(net, x, atoms,
                                                    forms_all)
            if not fals:
                verdict = "UNRESOLVED-NORATIONALFALSIFIER"
                break
            cons_pts = cons_pts + fals
            continue
        cons_pts = cons_pts + fails
    return {"verdict": verdict, "pts": len(cons_pts),
            "seconds": round(time.time() - t0, 1)}


def main():
    t0 = time.time()
    print("FC-P3 registered run: dual-pair crossing-point forms "
          "census (28 nets x 2 rungs)\n", flush=True)
    results = {}
    n_inc = n_rescue = n_unres = 0
    for netk in NETS:
        net, _ = fc1.random_net(netk)
        rep = reps.build(net)
        walls = [tuple(w) for w in rep["region"]["walls"]]
        triples = wall_triple_points(walls)
        rec = {"net": netk, "walls": len(walls),
               "triple_points": {str(p): k
                                 for p, k in triples.items()}}
        print("NET rand%02d: %d walls, %d triple points"
              % (netk, len(walls), len(triples)), flush=True)
        r1 = run_rung(netk, walls, list(triples), False)
        rec["rung1"] = r1
        if r1["verdict"] == "INCONSISTENT":
            r2 = run_rung(netk, walls, list(triples), True)
            rec["rung2"] = r2
        v1, v2 = r1["verdict"], rec.get("rung2", {}).get("verdict")
        if v1 == "INCONSISTENT" and r1.get("cert_verified") and \
                (v2 is None or (v2 == "INCONSISTENT" and
                                rec["rung2"].get("cert_verified"))):
            n_inc += 1
        elif v1 == "RESCUED-CELLWISE-PROVEN" or \
                v2 == "RESCUED-CELLWISE-PROVEN":
            n_rescue += 1
        else:
            n_unres += 1
        results[str(netk)] = rec
    vtxt = ("%d nets INCONSISTENT-both-rungs-with-verified-"
            "certificates, %d RESCUED, %d other; total %.0fs"
            % (n_inc, n_rescue, n_unres, time.time() - t0))
    results["verdict"] = vtxt
    print("\nVERDICT: " + vtxt)
    json.dump(results,
              open(os.path.join(HERE, "results-e038.json"), "w"),
              indent=1)
    print("results -> %s/results-e038.json" % HERE)


if __name__ == "__main__":
    main()
