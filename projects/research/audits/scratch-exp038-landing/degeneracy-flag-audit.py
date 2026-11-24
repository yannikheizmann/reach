#!/usr/bin/env python3
"""Degeneracy-flag audit (first-hand, seconds-scale): the two
localization anomalies flagged by the ladder-dynamics worker.

  rand06 r2: d2_min = 0     (line 82 of the snapshot)
  rand23 r1: mass_within_quarter = 0 with d2_min = 5/72 (line 128)

Semantics (run_exp038.py localization_record, :97-116):
  - cons_pts = fc1.grid_points(-4, 4, 1/2)  (17x17 half-integer
    grid, iter-1) + ladder-failure-injected points (cell
    vertices/midpoints/centroids per the witness-scan falsifier).
  - d2_min = min over CERTIFICATE SUPPORT points of squared
    distance to the nearest wall-triple point.
  - mass_within_quarter = sum |weights| of support points within
    distance 1/4 of a triple / total.

QUESTIONS:
  Q1 (rand06): is d2_min = 0 explainable? Which triple points does
     rand06 have, are they half-integer (grid) or vertex-type
     (failure-injectable) points? A support point exactly ON a
     triple means the certificate leaned on the obstruction vertex
     itself.
  Q2 (rand23): confirm arithmetically that 5/72 > 1/16 (so mass = 0
     is correct, not a bug), and list rand23's triple points +
     nearest support-distance geometry context (where the quarter-
     balls sit relative to the box).
"""
import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))

# wall_triple_points as in run_exp038.py (grep the definition)
spec = importlib.util.spec_from_file_location(
    "m38", "/Users/yannikheizmann/github/research/experiments/"
    "exp-038-dualpair-forms-census/run_exp038.py")
m38 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(m38)
except SystemExit:
    pass


def halfint(p):
    return (p[0] * 2) == int(p[0] * 2) and (p[1] * 2) == int(p[1] * 2)


for netk in (6, 23):
    net, rep = fc1.random_net(netk)
    rep = fc1.reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    triples = m38.wall_triple_points(walls)
    print(f"== rand{netk:02d}: {len(walls)} walls, "
          f"{len(triples)} triple points ==")
    for p, ks in sorted(triples.items()):
        on_grid = halfint(p)
        # nearest half-integer grid point squared distance
        gx = F(round(float(p[0] * 2)), 2)
        gy = F(round(float(p[1] * 2)), 2)
        gd2 = (p[0] - gx) ** 2 + (p[1] - gy) ** 2
        print(f"  triple {p}  (walls {ks})  on_halfint_grid={on_grid}"
              f"  nearest_grid_d2={gd2}")
    # quarter-ball check for the observed d2_min values
    if netk == 23:
        obs = F(5, 72)
        print(f"  observed d2_min = {obs} = {float(obs):.6f}; "
              f"1/16 = {float(F(1,16)):.6f}; "
              f"obs > 1/16: {obs > F(1, 16)} "
              f"(=> mass_within_quarter = 0 is arithmetically correct)")
        # distance from each triple to the box interior bound [-4,4]
        for p, ks in sorted(triples.items()):
            print(f"  triple {p}: in box [-4,4]: "
                  f"{-4 <= p[0] <= 4 and -4 <= p[1] <= 4}")
