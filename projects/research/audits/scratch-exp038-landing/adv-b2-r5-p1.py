#!/usr/bin/env python3
"""ADVERSARIAL probe: R5/P1 — is max(0,x1,x2) in OUR registered span
over L = {x1, x2, x1+x2, x1-x2}? INDEPENDENT solver with certificate,
DIFFERENT fully generic sample design (64 points: 8 cones x (6
non-collinear interior + 2 near-boundary), >=45 total, >=5 strictly
inside each cone, none collinear triples within a cone), plus an
end-to-end reproduction of the orchestrator's original 40-sample
design with the independent solver."""
import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    s = importlib.util.spec_from_file_location(
        name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


C = _load("adv-b2-common")
ats = C.our_atoms()
assert len(ats) == 35

S, meta = C.build_samples()
A = [[C.our_val(a, x) for a in ats] for x in S]
t = [C.witness(x) for x in S]
res = C.solve_exact(A, t)
print(f"P1 with adversarial samples (64 pts, 8 cones x (6 interior "
      f"non-collinear + 2 nearline), independent solver): "
      f"consistent={res['consistent']} rank={res['rank']}/35 atoms")
if not res["consistent"]:
    C.verify_cert(A, t, res["cert"])
    print("   non-membership CERTIFICATE re-verified from raw data: "
          "y@A == 0 (all 35 columns), y@t == 1. If any global "
          "representation c existed, y@(A c) = (y@A)c = 0 != 1 = y@t: "
          "contradiction. Witness NOT in our span — PROVEN.")

OS = C.orch_samples()
assert len(OS) == 40
Ao = [[C.our_val(a, x) for a in ats] for x in OS]
to = [C.witness(x) for x in OS]
reso = C.solve_exact(Ao, to)
print(f"reproduction of the orchestrator's design (their 40 samples, my "
      f"solver): consistent={reso['consistent']} rank={reso['rank']} "
      f"(they reported consistent=False, rank 23)")
if not reso["consistent"]:
    C.verify_cert(Ao, to, reso["cert"])
print(f"rank on 64 generic samples: {res['rank']} vs rank on their 40: "
      f"{reso['rank']}")
