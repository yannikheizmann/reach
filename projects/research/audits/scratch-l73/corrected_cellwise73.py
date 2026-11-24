"""λ73 CORRECTED cell-wise reanalysis of the two LADDER-CLEAN
candidates (rand01 cont-11 @967 pts; rand25 cont-6 @653 pts), with the
restriction sign bug fixed.  Answers: how many cells are REALLY bad,
do genuine no-falsifier cells exist, and what are the true difference
polynomials.  Also dumps, for each bad cell, whether the buggy
restriction would have classified it bad (artifact matrix)."""
import itertools
import json
import os
import sys
import time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common73 as C
import certcheck73 as CC

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "corrected-cellwise.json")


def buggy_restrict(a, sigma, lidx):
    """The FROZEN restriction (sign bug) — for the artifact matrix."""
    poly = {m: F(0) for m in C.MONOS}
    poly[(0, 0)] = F(1)
    k = a["kind"]
    if k == "c":
        return poly
    if k == "x1":
        return {(1, 0): F(1), **{m: F(0) for m in C.MONOS
                                 if m != (1, 0)}}
    if k == "x2":
        return {(0, 1): F(1), **{m: F(0) for m in C.MONOS
                                 if m != (0, 1)}}
    if k == "s":
        frms = [(a.get("form", a.get("f")), a["s"])]
    elif k == "p":
        frms = [(a.get("form1", a.get("f1")), a["s1"]),
                (a.get("form2", a.get("f2")), a["s2"])]
    else:
        frms = [(a.get("form1", a.get("f1")), a["s1"]),
                (a.get("form2", a.get("f2")), a["s2"]),
                (a.get("form3", a.get("f3")), a["s3"])]
    for (frm, s) in frms:
        if s * sigma[lidx[frm]] < 0:
            return None
        (a1, a2, c) = frm
        new = {m: F(0) for m in C.MONOS}
        for (i, jd), v in poly.items():
            if v == 0:
                continue
            if i + 1 + jd <= 3:
                new[(i + 1, jd)] += v * a1
            if i + jd + 1 <= 3:
                new[(i, jd + 1)] += v * a2
            new[(i, jd)] += v * c
        poly = new
    return poly


def buggy_tot(x, atoms, sigma, lidx):
    tot = {m: F(0) for m in C.MONOS}
    for c, a in zip(x, atoms):
        if c == 0:
            continue
        pr = buggy_restrict(a, sigma, lidx)
        if pr is None:
            continue
        for m in C.MONOS:
            tot[m] += c * pr[m]
    return tot


def run(netk, stop_cont):
    mnet, forms_m, atoms, ned, nad = CC.setup_net(netk)
    cons_pts = C.grid_points(F(-4), F(4), F(1, 2))
    ladders = [C.grid_points(F(-4), F(4), s) for s in CC.LADDER_STEPS]
    x = None
    for it in range(1, stop_cont + 1):
        ys = [C.net_eval(mnet, p) for p in cons_pts]
        M = [[C.atom_value3(a, p) for a in atoms] for p in cons_pts]
        x, piv = C.rref_solve(M, ys)
        assert x is not None
        fails = []
        for held in ladders:
            fails = [p for p in held
                    if C.expand(x, atoms, p) != C.net_eval(mnet, p)]
            if fails:
                break
        print("net %d cont %d pts %d fails %d" %
              (netk, it, len(cons_pts), len(fails)), flush=True)
        if it == stop_cont:
            assert not fails, "expected grid-clean here"
            break
        cons_pts = cons_pts + fails
    # corrected cell-wise
    lines = [d["form"] for d in forms_m]
    lidx = {l: j for j, l in enumerate(lines)}
    nc = bad = bad_buggy = 0
    fals = set()
    nofals = []
    flip = 0
    for sigma, _, pts, trip in C.full_cells(forms_m):
        nc += 1
        fa, fb, fc = C.affine_of_net(mnet, trip)
        tot = C.poly_of_expansion(x, atoms, sigma, lidx)
        ok = (tot[(0, 0)] == fc and tot[(1, 0)] == fa and
              tot[(0, 1)] == fb and
              all(tot[m] == 0 for m in C.MONOS if m[0] + m[1] >= 2))
        tb = buggy_tot(x, atoms, sigma, lidx)
        okb = (tb[(0, 0)] == fc and tb[(1, 0)] == fa and
               tb[(0, 1)] == fb and
               all(tb[m] == 0 for m in C.MONOS if m[0] + m[1] >= 2))
        if okb:
            bad_buggy += 0
        else:
            bad_buggy += 1
        if ok and not okb:
            flip += 1   # buggy called it bad, correct says fine
        # restriction-vs-direct validation (must now be 100%)
        for p in pts:
            pv = sum(tot[m] * (p[0] ** m[0]) * (p[1] ** m[1])
                     for m in C.MONOS)
            assert pv == C.expand(x, atoms, p), (netk, sigma, p)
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
            # verify g is the true difference: g(w) = expand(w)-f(w)
            for w in sorted(cand):
                gv = sum(gvals[m] * (w[0] ** m[0]) * (w[1] ** m[1])
                         for m in C.MONOS)
                assert gv == C.expand(x, atoms, w) - \
                    C.net_eval(mnet, w), (netk, sigma, w)
            nofals.append({
                "sigma": sigma,
                "witnesses": [[str(a), str(b)] for a, b in sorted(cand)],
                "g_poly": {str(m): str(v) for m, v in gvals.items()},
                "g_nonzero": any(v != 0 for v in gvals.values())})
    print("net %d CORRECTED: cells %d bad %d (buggy bad %d, "
          "flipped-to-clean %d) fals %d nofals %d"
          % (netk, nc, bad, bad_buggy, flip, len(fals), len(nofals)),
          flush=True)
    return {"net": netk, "cells": nc, "bad_correct": bad,
            "bad_buggy": bad_buggy, "flipped_to_clean": flip,
            "falsifiers": len(fals),
            "nofals": [{"n": len(n["witnesses"]),
                        "g_nonzero": n["g_nonzero"],
                        "sigma": n["sigma"],
                        "witnesses": n["witnesses"],
                        "g_poly": n["g_poly"]} for n in nofals]}


def main():
    t0 = time.time()
    out = {}
    out["1"] = run(1, 11)
    out["25"] = run(25, 6)
    json.dump(out, open(OUT, "w"), indent=1)
    print("total %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
