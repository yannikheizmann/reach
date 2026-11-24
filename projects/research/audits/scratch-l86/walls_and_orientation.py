#!/usr/bin/env python3
"""λ86: (a) independent D2/D3 wall checks on the 6-net sample;
(b) the §10.1 orientation-counterexample attempt against BOTH
engines (mine and the naive convention)."""
import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location(
    "indep_engine", os.path.join(HERE, "indep_engine.py"))
ie = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ie)
fc1, reps = ie.fc1, ie.reps
tropics = ie.tropics

reg = importlib.util.json = None
import json
reg = json.load(open(os.path.join(
    ROOT, "experiments", "exp-050-h014-moment-fingerprint",
    "results-e050.json")))

for k, name in [(2, "rand02"), (7, "rand07"), (17, "rand17")]:
    net, _ = fc1.random_net(k)
    rep = reps.build(net)
    walls = list(rep["region"]["walls"])
    # my own corner straddle tests (independent of run_exp050)
    def hits_open(w, lo=F(-4), hi=F(4)):
        a1, a2, c = w
        vals = [a1 * x + a2 * y + c for x in (lo, hi) for y in (lo, hi)]
        return min(vals) < 0 < max(vals)
    def hits_closed(w, lo=F(-4), hi=F(4)):
        a1, a2, c = w
        vals = [a1 * x + a2 * y + c for x in (lo, hi) for y in (lo, hi)]
        return min(vals) <= 0 <= max(vals)
    esc = not any(hits_open(w) for w in walls)
    nclip = sum(1 for w in walls if hits_closed(w))
    rec = reg["cohort"][name]
    print("[%s] my kink_escape=%s (reg %s); my n_walls_clip_W=%d "
          "(reg %d); n_walls=%d (reg %d)"
          % (name, esc, rec["kink_escape"], nclip,
             rec["n_walls_clip_W"], len(walls),
             rec["n_walls_region"]))

# --- orientation counterexample attempt --------------------------
sq_cw = [(F(0), F(0)), (F(0), F(1)), (F(1), F(1)), (F(1), F(0))]
print("CW square signed area (shoelace, naive order):",
      ie.signed_area(sq_cw), " <- naive Green on this ring would "
      "give the NEGATIVE area; both engines must refuse/fix it")
try:
    ie.tri_monomial(sq_cw[0], sq_cw[1], sq_cw[2], 0, 0)
    print("my engine: FAILED to refuse CW (BAD)")
except AssertionError:
    print("my engine: REFUSES a CW fan triangle (det>0 law)")
