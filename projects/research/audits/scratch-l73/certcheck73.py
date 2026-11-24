"""λ73 main re-verification, v2.  Design note (recorded in the
audit): a first fully-independent replay (my own atom order) found
the same INCONSISTENT verdicts but a different ladder TRAJECTORY
(e.g. rand02 iter-1 ladder fails 18 vs registered 24, same rank 77):
RREF sets free variables to 0, so the particular candidate — and
hence which held-out points fail — depends on atom COLUMN ORDER.
The atom SET is order-independent and was verified equal to the
frozen set (signatures, all kinds) — so the THEOREM is
order-independent.  To ALSO cross-check the registered counts
(pts/weights), this replay adopts the frozen atom ORDER for the
solve, while ALL evaluation and verification arithmetic
(net_eval, atom values, rref, certificate checks) is the
independent λ73 implementation (common73), cross-checked per net
against the frozen evaluators on this net's actual constraint
points and all atoms.
"""
import importlib.util
import itertools
import json
import os
import sys
import time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common73 as C


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
r37 = _load("r37", os.path.join(
    ROOT, "experiments", "exp-037-k3full-library-census",
    "run_exp037.py"))
fc1 = r37.fc1
reps = fc1.reps

REG = json.load(open(os.path.join(
    ROOT, "experiments", "exp-037-k3full-library-census",
    "results-e037.json")))
PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30,
           7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29]
LADDER_STEPS = [F(1, 4), F(1, 8), F(1, 16)]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "certcheck-results.json")
NOFALS = os.path.join(HERE, "nofalsifier-cells.json")


def setup_net(netk):
    """Frozen-order atoms + full independent cross-checks for this
    net: params, net_eval, library, atom SET, and atom VALUES on
    the base grid (all atoms x 289 pts)."""
    fnet, pars = fc1.random_net(netk)
    mnet = C.lcg_params(netk)
    assert [F(s) for s in pars["b1"]] == list(mnet["b1"])
    assert [[F(s) for s in r] for r in pars["W2"]] == \
        [list(r) for r in mnet["W2"]]
    assert [F(s) for s in pars["b2"]] == list(mnet["b2"])
    assert [F(s) for s in pars["outw"]] == list(mnet["outw"])
    forms_f = fc1.dedup_forms(fc1.library_forms(fnet))
    forms_m = C.dedup_forms(C.library_forms(mnet))
    assert [d["form"] for d in forms_f] == [d["form"] for d in forms_m]
    atoms = r37.build_atoms3(forms_f)          # FROZEN order (replay)
    atoms_m = C.build_atoms3(forms_m)          # my order (set check)

    def g(a, k, alt):
        return a.get(k, a.get(alt))

    def sig(a):
        kk = a["kind"]
        if kk == "c":
            return ("c",)
        if kk == "x1":
            return ("x1",)
        if kk == "x2":
            return ("x2",)
        if kk == "s":
            return ("s", g(a, "form", "f"), a["s"])
        fs = sorted([(g(a, "form1", "f1"), a["s1"]),
                     (g(a, "form2", "f2"), a["s2"])]
                    + ([(g(a, "form3", "f3"), a["s3"])]
                       if kk == "t" else []))
        if kk == "p":
            return ("p", fs[0][0], fs[0][1], fs[1][0], fs[1][1])
        return ("t", fs[0][0], fs[0][1], fs[1][0], fs[1][1],
                fs[2][0], fs[2][1])

    assert sorted(map(sig, atoms)) == sorted(map(sig, atoms_m)), \
        "atom SET mismatch net %d" % netk
    # net_eval + atom values: full check on the base grid
    base = C.grid_points(F(-4), F(4), F(1, 2))
    n_eval_diff = 0
    n_atom_diff = 0
    for p in base:
        if C.net_eval(mnet, p) != reps.net_eval(fnet, p):
            n_eval_diff += 1
    # atom values: compare frozen-order atom i with my evaluator via
    # signature lookup (my evaluator must reproduce EVERY atom value)
    smap = {sig(a): a for a in atoms_m}
    for p in base:
        for i, a in enumerate(atoms):
            if r37.atom_value3(a, p) != \
                    C.atom_value3(smap[sig(a)], p):
                n_atom_diff += 1
    return mnet, forms_m, atoms, n_eval_diff, n_atom_diff


def verify_cert(mnet, atoms, lam, pts, ys):
    """Independent direct verification of the dual certificate."""
    k2 = [C.is_k2(a) for a in atoms]
    bad = bad_k2 = 0
    for c in range(len(atoms)):
        s = F(0)
        for i, w in enumerate(lam):
            if w != 0:
                s += w * C.atom_value3(atoms[c], pts[i])
        if s != 0:
            bad += 1
            if k2[c]:
                bad_k2 += 1
    fy = F(0)
    for i, w in enumerate(lam):
        if w != 0:
            fy += w * C.net_eval(mnet, pts[i])
    return bad, bad_k2, fy


def ladder_net(netk):
    mnet, forms_m, atoms, n_eval_diff, n_atom_diff = setup_net(netk)
    cons_pts = C.grid_points(F(-4), F(4), F(1, 2))
    ladders = [C.grid_points(F(-4), F(4), s) for s in LADDER_STEPS]
    t0 = time.time()
    for it in range(1, 25):
        if len(cons_pts) > 3000:
            return {"net": netk, "verdict": "UNRESOLVED-CAP"}
        ys = [C.net_eval(mnet, p) for p in cons_pts]
        M = [[C.atom_value3(a, p) for a in atoms] for p in cons_pts]
        x, piv = C.rref_solve(M, ys)
        if x is None:
            A = [[M[r][c] for r in range(len(cons_pts))]
                 for c in range(len(atoms))]
            A.append(list(ys))
            b = [F(0)] * len(atoms) + [F(1)]
            lam, _ = C.rref_solve(A, b)
            assert lam is not None
            bad, bad_k2, fy = verify_cert(mnet, atoms, lam, cons_pts, ys)
            print("  it %d INCONSISTENT %d pts rank %d; cert %d "
                  "weights, bad %d (k2 %d), fy %s, %.0fs"
                  % (it, len(cons_pts), len(piv),
                     sum(1 for w in lam if w != 0), bad, bad_k2, fy,
                     time.time() - t0), flush=True)
            return {"net": netk, "forms": len(forms_m),
                    "atoms": len(atoms), "verdict": "INCONSISTENT",
                    "constraint_pts": len(cons_pts),
                    "cert_weights": sum(1 for w in lam if w != 0),
                    "cert_bad_atoms": bad, "cert_bad_k2": bad_k2,
                    "cert_fy": str(fy),
                    "cert_verified": bad == 0 and fy == 1,
                    "eval_diffs": n_eval_diff,
                    "atomval_diffs": n_atom_diff, "iters": it}
        fails = []
        for held in ladders:
            fails = [p for p in held
                     if C.expand(x, atoms, p) != C.net_eval(mnet, p)]
            if fails:
                break
        print("  it %d consistent %d pts rank %d fails %d %.0fs"
              % (it, len(cons_pts), len(piv), len(fails),
                 time.time() - t0), flush=True)
        if not fails:
            rec = {"net": netk, "verdict": "LADDER-CLEAN",
                   "constraint_pts": len(cons_pts)}
            r = cellwise_stage(mnet, x, atoms, forms_m, rec)
            return r
        cons_pts = cons_pts + fails


def cellwise_stage(mnet, x, atoms, forms_m, rec):
    nc, bad, fals, nofals, polyok, polybad = cellwise_full(
        mnet, x, atoms, forms_m)
    rec.update({"cells": nc, "cells_bad": bad, "falsifiers": len(fals),
                "nofals_cells": len(nofals),
                "restrict_agree": polyok, "restrict_dis": polybad,
                "nofals_detail": nofals})
    return rec


def cellwise_full(mnet, x, atoms, forms_all):
    nc = bad = 0
    fals = set()
    nofals = []
    polyok = polybad = 0
    for sigma, lidx, pts, trip in C.full_cells(forms_all):
        nc += 1
        fa, fb, fc = C.affine_of_net(mnet, trip)
        tot = C.poly_of_expansion(x, atoms, sigma, lidx)
        ok = (tot[(0, 0)] == fc and tot[(1, 0)] == fa and
              tot[(0, 1)] == fb and
              all(tot[m] == 0 for m in C.MONOS if m[0] + m[1] >= 2))
        for p in pts:
            pv = sum(tot[m] * (p[0] ** m[0]) * (p[1] ** m[1])
                     for m in C.MONOS)
            if pv == C.expand(x, atoms, p):
                polyok += 1
            else:
                polybad += 1
        if ok:
            continue
        bad += 1
        cand = set(pts)
        for p1, p2 in itertools.combinations(sorted(set(pts)), 2):
            cand.add(((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2))
        cand.add((sum(p[0] for p in pts) / len(pts),
                  sum(p[1] for p in pts) / len(pts)))
        found = [p for p in sorted(cand)
                 if C.expand(x, atoms, p) != C.net_eval(mnet, p)]
        fals.update(found)
        if not found:
            gvals = {m: (tot[m] - (fc if m == (0, 0) else
                                   fa if m == (1, 0) else
                                   fb if m == (0, 1) else F(0)))
                     for m in C.MONOS}
            nofals.append({
                "sigma": sigma,
                "vertices": [[str(a), str(b)] for a, b in pts],
                "witnesses": [[str(a), str(b)]
                              for a, b in sorted(cand)],
                "g_poly": {str(m): str(v) for m, v in gvals.items()},
                "g_nonzero": any(v != 0 for v in gvals.values())})
    return nc, bad, sorted(fals), nofals, polyok, polybad


def continuation(netk):
    mnet, forms_m, atoms, ned, nad = setup_net(netk)
    cons_pts = C.grid_points(F(-4), F(4), F(1, 2))
    ladders = [C.grid_points(F(-4), F(4), s) for s in LADDER_STEPS]
    t0 = time.time()
    nofals_all = []
    for it in range(1, 25):
        if len(cons_pts) > 3000:
            return {"net": netk, "verdict": "UNRESOLVED-CAP",
                    "nofals_detail": nofals_all}
        ys = [C.net_eval(mnet, p) for p in cons_pts]
        M = [[C.atom_value3(a, p) for a in atoms] for p in cons_pts]
        x, piv = C.rref_solve(M, ys)
        if x is None:
            A = [[M[r][c] for r in range(len(cons_pts))]
                 for c in range(len(atoms))]
            A.append(list(ys))
            b = [F(0)] * len(atoms) + [F(1)]
            lam, _ = C.rref_solve(A, b)
            bad, bad_k2, fy = verify_cert(mnet, atoms, lam, cons_pts, ys)
            print("  cont %d INCONSISTENT %d pts rank %d; cert %d "
                  "weights bad %d fy %s %.0fs"
                  % (it, len(cons_pts), len(piv),
                     sum(1 for w in lam if w != 0), bad, fy,
                     time.time() - t0), flush=True)
            return {"net": netk, "verdict": "INCONSISTENT",
                    "constraint_pts": len(cons_pts),
                    "cert_weights": sum(1 for w in lam if w != 0),
                    "cert_bad_atoms": bad, "cert_bad_k2": bad_k2,
                    "cert_fy": str(fy),
                    "cert_verified": bad == 0 and fy == 1,
                    "nofals_detail": nofals_all, "cont_iters": it}
        fails = []
        for held in ladders:
            fails = [p for p in held
                     if C.expand(x, atoms, p) != C.net_eval(mnet, p)]
            if fails:
                break
        if fails:
            print("  cont %d consistent %d pts ladder fails %d %.0fs"
                  % (it, len(cons_pts), len(fails), time.time() - t0),
                  flush=True)
            cons_pts = cons_pts + fails
            continue
        nc, bad, fals, nofals, polyok, polybad = cellwise_full(
            mnet, x, atoms, forms_m)
        print("  cont %d grid-clean %d pts; cells %d bad %d fals %d "
              "nofals %d restrict %d/%d %.0fs"
              % (it, len(cons_pts), nc, bad, len(fals), len(nofals),
                 polyok, polyok + polybad, time.time() - t0),
              flush=True)
        for nf in nofals:
            nf["cont_iter"] = it
        nofals_all.extend(nofals)
        if bad == 0:
            return {"net": netk, "verdict": "REPRESENTABLE-CELLWISE",
                    "constraint_pts": len(cons_pts),
                    "nofals_detail": nofals_all}
        if not fals:
            return {"net": netk,
                    "verdict": "UNRESOLVED-NORATIONALFALSIFIER",
                    "constraint_pts": len(cons_pts),
                    "nofals_detail": nofals_all}
        cons_pts = cons_pts + fals
    return {"net": netk, "verdict": "UNRESOLVED-CAP",
            "nofals_detail": nofals_all}


def main():
    out = {}
    nofals_store = {}
    for netk in PRIMARY + [4]:
        grp = "primary" if str(netk) in REG["primary"] else "secondary"
        print("NET rand%02d (%s)" % (netk, grp), flush=True)
        t0 = time.time()
        r = ladder_net(netk)
        nf = r.pop("nofals_detail", [])
        if nf:
            nofals_store[str(netk)] = nf
        reg = REG[grp][str(netk)]
        r["reg_match"] = (
            r.get("verdict") == reg["verdict"] and
            r.get("constraint_pts") == reg["constraint_pts"] and
            r.get("cert_weights") == reg.get("cert_weights") and
            r.get("cells") == reg.get("cells") and
            r.get("cells_bad") == reg.get("cells_bad"))
        r["seconds"] = round(time.time() - t0, 1)
        out[str(netk)] = r
        print("  -> %s pts %s wts %s | registered %s %s %s | "
              "match=%s" % (r["verdict"], r.get("constraint_pts"),
                            r.get("cert_weights"), reg["verdict"],
                            reg["constraint_pts"],
                            reg.get("cert_weights"), r["reg_match"]),
              flush=True)
        json.dump({"nets": out, "nofals": nofals_store},
                  open(OUT, "w"), indent=1)
    for netk in (1, 25):
        print("CONTINUATION rand%02d" % netk, flush=True)
        t0 = time.time()
        r = continuation(netk)
        nf = r.pop("nofals_detail", [])
        if nf:
            nofals_store[str(netk)] = nf
        r["seconds"] = round(time.time() - t0, 1)
        out[str(netk)] = r
        print("  ->", r.get("verdict"), r.get("cert_weights"),
              "pts", r.get("constraint_pts"), flush=True)
        json.dump({"nets": out, "nofals": nofals_store},
                  open(OUT, "w"), indent=1)
    json.dump({"nets": out, "nofals": nofals_store},
              open(OUT, "w"), indent=1)
    json.dump(nofals_store, open(NOFALS, "w"), indent=1)
    print("DONE")


if __name__ == "__main__":
    main()
