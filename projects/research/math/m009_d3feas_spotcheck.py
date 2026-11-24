#!/usr/bin/env python3
# m009_d3feas_spotcheck.py -- PRESERVED PRE-REGISTRATION SPOT-CHECK
# (dated 2026-11-19, the M009 queue-item-1 scoping window). The
# feasibility probe that located the deep machinery's d=2 bias:
# exp-015 structure() RUNS on a [3,2,3,1] net but returns dims1=2 /
# FD entries at cells whose true d=3 dimension is 3 (the literal
# 2-D projection in e4.dim2d; rp.feasible2d in build_dadd_full; the
# ==2 FD criteria). THROWAWAY by design: superseded by the
# extension's unit-A wrapper layer + its parity gate (see the
# dated scope note in M009-equality-locus-program.md). No frozen
# file read-write; read-only loads only. Do not edit.
import importlib.util, os
from fractions import Fraction as F
ROOT = "/Users/yannikheizmann/github/research"
def load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m
# pilot rp.Net (dimension-generic)
rp = load("run_pilot", os.path.join(ROOT, "experiments/pilot-001-exact-region-representation/run_pilot.py"))
e15 = load("run_exp015", os.path.join(ROOT, "experiments/exp-015-admissible-sign-census/run_exp015.py"))
# d=3 analogue of the U3/U4 no-dupe skeleton: [3,2,3,1], axis level-1
def net_d3(nu1, nu2, d1):
    return rp.Net([3, 2, 3, 1], [
        ([[F(1),F(0),F(0)],[F(0),F(1),F(0)]], [F(d1),F(0)]),
        ([[F(1),F(-nu1),F(0)],[F(1),F(-nu2),F(0)],[F(0),F(0),F(1)]], [F(0),F(0),F(0)]),
        ([[F(1),F(-1),F(1)]], [F(0)]),
    ])
try:
    st = e15.structure(net_d3(F(1),F(2),F(-3)))
    print("STRUCTURE OK at d=3")
    print("dims1 sample:", list(st["dims1"].items())[:3])
    print("fd size:", len(st["fd"]))
except Exception as ex:
    print("STRUCTURE FAILS at d=3:", type(ex).__name__, ex)
