#!/usr/bin/env python3
"""Direct probe: why do the nu1=+-2 sweeps miss the coincidence walls?"""
import importlib.util
import os
import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.normpath(os.path.join(HERE, "..", "..", "experiments",
                                    "exp-022-general-unit-walls"))
spec = importlib.util.spec_from_file_location("probe", os.path.join(EXP, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)
L, rp = P.L, P.rp


def net_nodupe(nu1, nu2, d1):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def full(net):
    st = L.structure(net)
    fd = sorted(st["fd"])
    idx = {p: i for i, p in enumerate(fd)}
    groups = defaultdict(list)
    for p in fd:
        groups[st["terms"][p]].append((p, idx[p]))
    return st, fd, groups


for nu1, nu2s in [(F(2), [F(-3, 2), F(-11, 10), F(-101, 100), F(-1),
                          F(-99, 100), F(-9, 10), F(-1, 2), F(0), F(1, 2),
                          F(99, 100), F(1), F(101, 100), F(11, 10),
                          F(3, 2), F(2), F(21, 10), F(5, 2)]),
                  (F(-2), [F(-7, 2), F(-13, 4), F(-31, 8), F(-3),
                           F(-23, 8), F(-5, 2), F(-1), F(0), F(1)])]:
    print(f"===== nu1 = {nu1}")
    prev = None
    for nu2 in nu2s:
        st, fd, groups = full(net_nodupe(nu1, nu2, 0))
        part = tuple(sorted(tuple(sorted(i for _, i in v)) for v in groups.values()))
        sizes = sorted(len(v) for v in groups.values())
        print(f"  nu2={nu2}: FD={len(fd)} sizes={sizes}")
        if prev is not None and prev != part:
            print(f"      ^^^ PARTITION CHANGE from previous point")
        prev = part
    # detail at the coincidence points
    for nu2 in (F(-1), F(1)) if nu1 == 2 else (F(-3),):
        st, fd, groups = full(net_nodupe(nu1, nu2, 0))
        print(f"  -- detail at nu2={nu2}:")
        for term, members in groups.items():
            print(f"     term {term}: {[p for p, _ in members]}")
