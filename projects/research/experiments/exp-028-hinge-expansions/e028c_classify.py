#!/usr/bin/env python3
"""E-028-c layer (pre-registered BEFORE this run): terminal
classification of every random net that the census left without a
VERIFIED expansion, plus dense re-verification of the survivors.

Background (honest): the analysis layer (analysis-E-028.txt)
discovered that the census escalation guard
`if fails_eval and stage == "pruned"` never fires for stage=full
nets, so 6 stage=full randoms (rand03/06/15/22/25/30) were recorded
consistent=True while their full-library solutions FAIL the 1089-pt
held-out grid (132 total failing points).  Registered census
statements are corrected by this layer; run1-output.txt and
results.json are preserved verbatim.

Pre-registered procedure (before execution):
  X1  TARGETS: the 10 randoms with no verified expansion: the 4
      full-escalated-heldout (rand01, 05, 23, 27) and the 6
      stage-full-unverified (rand03, 06, 15, 22, 25, 30).
  X2  For each target: exact CONSTRAINT GENERATION with the FULL
      K<=2 library: constraint set = the 289-pt grid; loop (cap 12):
      RREF solve; if inconsistent -> verdict PROVEN (restriction
      argument: no K<=2 expansion exists on any domain containing
      the constraint set); extract + directly verify a separating
      measure certificate (E-028-b method); if consistent, verify
      on the 1089-pt held-out grid; 0 fails -> verdict VERIFIED
      (record support/ops/bytes/expansion); else add ALL failing
      points to the constraint set and continue; cap reached ->
      verdict UNRESOLVED.
  X3  Dense re-verification: every VERIFIED expansion (the census's
      rand04/13/28 + any X2 successes) re-checked on the (−4,4,1/8)
      grid (65x65 = 4225 pts, exact).
  X4  Core-414 dense spot re-verification: the census recorded 0
      fails for family/six; re-verify a deterministic sample (every
      37th family net + all six) on the 1/8 grid, to catch any
      grid-gap artifact (the full 408 are hand-provable via the
      prereg §3 calibrations, which remain the complete proofs).
  X5  Registered prediction: at least 1 of the 10 targets ends
      PROVEN (weak directional expectation from the 132 failing
      points); no other directional pin.  Measured, not assumed.
"""

import importlib.util
import json
import os
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc1 = _load("run_fc1", os.path.join(HERE, "run_fc1.py"))
reps = fc1.reps

TARGETS = [1, 3, 5, 6, 15, 22, 23, 25, 27, 30]
VERIFIED_CENSUS = [4, 13, 28]

out = {"targets": {}, "dense": {}}


def extract_certificate(pts, atoms, ys):
    M = [[a_v for a_v in row] for row in atoms]
    D = []
    rhs = []
    for c in range(len(atoms[0])):
        D.append([M[i][c] for i in range(len(pts))])
        rhs.append(F(0))
    D.append(list(ys))
    rhs.append(F(1))
    lam, piv = fc1.rref_solve(D, rhs)
    if lam is None:
        return None, None
    ydot = sum(li * yy for li, yy in zip(lam, ys))
    return lam, ydot


print("X1/X2: constraint generation on %d targets" % len(TARGETS))
for k in TARGETS:
    net, _ = fc1.random_net(k)
    name = "rand%02d" % k
    t0 = time.time()
    rep = reps.build(net)
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    atoms = fc1.build_atoms(forms_all)
    cons = fc1.grid_points(F(-4), F(4), F(1, 2))
    held = fc1.grid_points(F(-4), F(4), F(1, 4))
    verdict = "UNRESOLVED"
    x_final = None
    cert_rec = None
    for it in range(1, 13):
        ys = [reps.net_eval(net, p) for p in cons]
        M = [[fc1.atom_value(a, p) for a in atoms] for p in cons]
        x, piv = fc1.rref_solve(M, ys)
        if x is None:
            lam, ydot = extract_certificate(cons, M, ys)
            nz = None
            if lam is not None:
                yd = sum(li * yy for li, yy in zip(lam, ys))
                ok0 = all(sum(li * M[i][c] for i, li in enumerate(lam)
                              if li != 0) == 0
                          for c in range(len(atoms)))
                nz = [(str(cons[i][0]), str(cons[i][1]), str(lam[i]))
                      for i in range(len(lam)) if lam[i] != 0]
                print("  %s cert: annihilation=%s f-integral=%s "
                      "weights=%d" % (name, ok0, yd, len(nz)))
            verdict = "PROVEN"
            cert_rec = {"n_pts": len(cons), "n_atoms": len(atoms),
                        "weights": nz, "ydot": str(yd) if nz else None}
            break
        fails = [p for p in held
                 if sum(c * fc1.atom_value(a, p)
                        for c, a in zip(x, atoms) if c != 0)
                 != reps.net_eval(net, p)]
        print("  %s iter %d: %d pts rank %d sup %d held-fails %d "
              "(%.1fs)" % (name, it, len(cons), len(piv),
                           sum(1 for c in x if c != 0), len(fails),
                           time.time() - t0))
        if not fails:
            verdict = "VERIFIED"
            x_final = x
            break
        cons = cons + fails
    rec = {"verdict": verdict, "iterations": it,
           "constraint_pts": len(cons)}
    if verdict == "VERIFIED":
        sup = [i for i in range(len(x_final)) if x_final[i] != 0]
        n_s = sum(1 for i in sup if atoms[i]["kind"] == "s")
        n_p = sum(1 for i in sup if atoms[i]["kind"] == "p")
        rec.update({"support": len(sup), "singles": n_s, "pairs": n_p,
                    "ops_atom_prereg": 4 + 8 * n_s + 15 * n_p,
                    "bytes_dedup": 16 * (3 + 3 * len(
                        set([atoms[i]["form"] for i in sup
                             if atoms[i]["kind"] == "s"] +
                            [f for i in sup if atoms[i]["kind"] == "p"
                             for f in (atoms[i]["form1"],
                                       atoms[i]["form2"])])) + n_s + n_p) + 8,
                    "x_final": [str(c) for c in x_final]})
    if cert_rec:
        rec["certificate"] = cert_rec
    out["targets"][name] = rec
    print("  %s => %s (%.1fs)" % (name, verdict, time.time() - t0))

# X3: dense re-verification of VERIFIED expansions
print("X3: dense 1/8 re-verification")
dense = fc1.grid_points(F(-4), F(4), F(1, 8))
verified = []
for k in VERIFIED_CENSUS:
    net, _ = fc1.random_net(k)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    kept = [d for d in forms_all if d["cl"] in set(walls)]
    atoms = fc1.build_atoms(kept)
    pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ys = [reps.net_eval(net, p) for p in pts]
    M = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    x, piv = fc1.rref_solve(M, ys)
    assert x is not None
    bad = sum(1 for p in dense
              if sum(c * fc1.atom_value(a, p) for c, a in zip(x, atoms)
                     if c != 0) != reps.net_eval(net, p))
    out["dense"]["rand%02d" % k] = {"fails_1_8": bad, "pts": len(dense)}
    print("  rand%02d: %d fails over %d pts" % (k, bad, len(dense)))
    if bad == 0:
        verified.append(k)
for k in TARGETS:
    r = out["targets"]["rand%02d" % k]
    if r["verdict"] == "VERIFIED":
        net, _ = fc1.random_net(k)
        forms_all = fc1.dedup_forms(fc1.library_forms(net))
        atoms = fc1.build_atoms(forms_all)
        xf = [F(s) for s in r["x_final"]]
        bad = sum(1 for p in dense
                  if sum(c * fc1.atom_value(a, p) for c, a in
                         zip(xf, atoms) if c != 0)
                  != reps.net_eval(net, p))
        out["dense"]["rand%02d" % k] = {"fails_1_8": bad,
                                        "pts": len(dense)}
        print("  rand%02d (X2-verified): %d fails over %d pts"
              % (k, bad, len(dense)))
        if bad == 0:
            verified.append(k)

# X4: core-414 dense spot re-verification
print("X4: core spot dense re-verification (every 37th family + six)")
fam_nets = [(w, d, nu) for w in fc1.e13.WS for d in fc1.e13.DS
            for nu in fc1.e13.NUS]
spot = [(i, e13net) for i, e13net in enumerate(fam_nets)
        if i % 37 == 0]
nbad = 0
for (i, (w, d, nu)) in spot:
    net = fc1.e13.net_wnu(w, d, nu)
    rep = reps.build(net)
    walls = [tuple(wv) for wv in rep["region"]["walls"]]
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    kept = [d for d in forms_all if d["cl"] in set(walls)]
    atoms = fc1.build_atoms(kept)
    pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ys = [reps.net_eval(net, p) for p in pts]
    M = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    x, piv = fc1.rref_solve(M, ys)
    assert x is not None
    bad = sum(1 for p in dense
              if sum(c * fc1.atom_value(a, p) for c, a in zip(x, atoms)
                     if c != 0) != reps.net_eval(net, p))
    nbad += (bad != 0)
    if bad:
        print("  family #%d (%s,%s,%s): %d DENSE FAILS" % (i, w, d, nu, bad))
print("  family spot: %d/%d nets with dense fails" % (nbad, len(spot)))
nsix_bad = 0
for name in ("D1", "D1p", "D2", "D3", "D4", "D5"):
    net = fc1.e16.NETS[name]
    rep = reps.build(net)
    walls = [tuple(wv) for wv in rep["region"]["walls"]]
    forms_all = fc1.dedup_forms(fc1.library_forms(net))
    kept = [d for d in forms_all if d["cl"] in set(walls)]
    atoms = fc1.build_atoms(kept)
    pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    ys = [reps.net_eval(net, p) for p in pts]
    M = [[fc1.atom_value(a, p) for a in atoms] for p in pts]
    x, piv = fc1.rref_solve(M, ys)
    assert x is not None
    bad = sum(1 for p in dense
              if sum(c * fc1.atom_value(a, p) for c, a in zip(x, atoms)
                     if c != 0) != reps.net_eval(net, p))
    nsix_bad += (bad != 0)
    if bad:
        print("  %s: %d DENSE FAILS" % (name, bad))
print("  six: %d/6 nets with dense fails" % nsix_bad)

out["dense"]["family_spot_bad"] = nbad
out["dense"]["six_bad"] = nsix_bad
out["verified_randoms"] = sorted(verified)
with open(os.path.join(HERE, "e028c-classification.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print("wrote e028c-classification.json")
print("FINAL: verified randoms:", sorted(verified))
