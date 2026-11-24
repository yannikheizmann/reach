"""PRE-PREREG PROBE (window 8 late, docstring BEFORE run): the K=5
DEPTH RUNG on rand02 + the K=6 uniformity datum.

Successor to the K=4 probe (rand02 INCONSISTENT @443, 105w) and
the grade-uniformity refutation (K<=3 cert kills only 3900/5280
quads).  Questions:
  Q1  Does K=5 rescue rand02?  (16,629+ atoms: C(11,5)*32 quints
      + 6845 K<=4.)  Either outcome sharpens the depth ladder.
  Q2  Does the resulting K<=5 certificate annihilate the K=6
      sextuple atoms (C(11,6)*64 = 29,568)?  The uniformity
      pattern so far: K<=3 cert NOT uniform at 4/5.

Calibration prior: K=4 failed 3/3 with clean certificates; the
depth ladder shows no sign of closure; expect INCONSISTENT with a
larger certificate (150-250 weights).  Caps: 40 iterations /
4000 points.
"""
import importlib.util
import os
import time
from fractions import Fraction as F
from itertools import combinations, product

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
fc1 = r37.fc1
reps = fc1.reps


def build_atoms5(forms_all):
    atoms = list(r37.build_atoms3(forms_all))
    nf = len(forms_all)
    for (i, j, k, l) in combinations(range(nf), 4):
        d = [forms_all[m]["form"] for m in (i, j, k, l)]
        for (s1, s2, s3, s4) in product((1, -1), repeat=4):
            atoms.append({"kind": "q", "form1": d[0], "s1": s1,
                          "form2": d[1], "s2": s2,
                          "form3": d[2], "s3": s3,
                          "form4": d[3], "s4": s4})
    for (i, j, k, l, m) in combinations(range(nf), 5):
        d = [forms_all[q]["form"] for q in (i, j, k, l, m)]
        for sg in product((1, -1), repeat=5):
            atoms.append({"kind": "u5", "form1": d[0], "s1": sg[0],
                          "form2": d[1], "s2": sg[1],
                          "form3": d[2], "s3": sg[2],
                          "form4": d[3], "s4": sg[3],
                          "form5": d[4], "s5": sg[4]})
    return atoms


def atom_value5(a, x):
    k = a["kind"]
    if k in ("q", "u5"):
        v = F(1)
        i = 1
        while "form%d" % i in a:
            (a1, a2, c) = a["form%d" % i]
            t = a["s%d" % i] * (a1 * x[0] + a2 * x[1] + c)
            v *= t if t > 0 else F(0)
            i += 1
        return v
    return r37.atom_value3(a, x)


def expand5(x, atoms, p):
    tot = F(0)
    for c, a in zip(x, atoms):
        if c != 0:
            tot += c * atom_value5(a, p)
    return tot


def main(netk):
    net, _ = fc1.random_net(netk)
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    atoms = build_atoms5(forms_all)
    print("rand%02d: %d forms, %d atoms (K<=5)"
          % (netk, len(forms_all), len(atoms)), flush=True)
    cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
               fc1.grid_points(F(-4), F(4), F(1, 8)),
               fc1.grid_points(F(-4), F(4), F(1, 16))]
    t0 = time.time()
    for it in range(1, 40):
        if len(cons_pts) > 4000:
            print("CAP reached without resolution", flush=True)
            return
        ys = [reps.net_eval(net, p) for p in cons_pts]
        M = [[atom_value5(a, p) for a in atoms] for p in cons_pts]
        x, piv = fc1.rref_solve(M, ys)
        if x is None:
            print("iter %d: INCONSISTENT over %d pts (rank %d) "
                  "(%.0fs)" % (it, len(cons_pts), len(piv),
                               time.time() - t0), flush=True)
            A = [[M[r][c] for r in range(len(cons_pts))]
                 for c in range(len(atoms))]
            A.append(list(ys))
            b = [F(0)] * len(atoms) + [F(1)]
            lam, _ = fc1.rref_solve(A, b)
            assert lam is not None
            bad = sum(1 for c in range(len(atoms))
                      if sum(w * M[i][c] for i, w in
                             enumerate(lam) if w != 0) != 0)
            fy = sum(w * ys[i] for i, w in enumerate(lam) if w != 0)
            sup = [(cons_pts[i], lam[i]) for i in range(len(cons_pts))
                   if lam[i] != 0]
            print("certificate: %d weights, %d/%d atoms, integral "
                  "f = %s, verified=%s"
                  % (len(sup), len(atoms) - bad, len(atoms), fy,
                     bad == 0 and fy == 1), flush=True)
            # Q2: the K=6 uniformity datum
            bad6 = 0
            n6 = 0
            for (i, j, k, l, m2, m3) in combinations(
                    range(len(forms_all)), 6):
                d = [forms_all[q]["form"] for q in
                     (i, j, k, l, m2, m3)]
                for sg in product((1, -1), repeat=6):
                    n6 += 1
                    v = F(1)
                    ok = True
                    for t in range(6):
                        (a1, a2, c) = d[t]
                        tt = sg[t] * (a1 * sup[0][0][0]
                                      if False else 0)
                        # evaluate per support point directly
                        break
                    # direct evaluation over support
                    s_tot = F(0)
                    for (p, w) in sup:
                        v = F(1)
                        for q in range(6):
                            (a1, a2, c) = d[q]
                            tt = sg[q] * (a1 * p[0] + a2 * p[1] + c)
                            v *= tt if tt > 0 else F(0)
                        s_tot += w * v
                    if s_tot != 0:
                        bad6 += 1
            print("K=6 sextuples: %d/%d annihilated (%s)"
                  % (n6 - bad6, n6, "UNIFORM at 6"
                     if bad6 == 0 else "NOT uniform at 6"),
                  flush=True)
            return
        fails = []
        for held in ladders:
            fails = [p for p in held
                     if expand5(x, atoms, p) != reps.net_eval(net, p)]
            if fails:
                break
        print("iter %d: consistent over %d pts (rank %d), ladder "
              "fails %d (%.0fs)"
              % (it, len(cons_pts), len(piv), len(fails),
                 time.time() - t0), flush=True)
        if not fails:
            print("LADDER-CLEAN — cell-wise NOT implemented for "
                  "K=5 in this probe; record and stop", flush=True)
            return
        cons_pts = cons_pts + fails


if __name__ == "__main__":
    main(2)
