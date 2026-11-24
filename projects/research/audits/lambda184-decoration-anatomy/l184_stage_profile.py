#!/usr/bin/env python3
"""l184_stage_profile.py — pre-freeze cost grounding: where does reps.build
spend its time on this cohort? cProfile over PROFILE_N nets (throwaway
profiling only; not registered machinery)."""
import cProfile
import importlib.util
import json
import os
import pstats
import time
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def net_at(g, v):
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


def run_builds(n_nets):
    g = lcg(20261120)

    def v():
        return F(next(g) % 5 - 2)
    for _ in range(n_nets):
        net = net_at(g, v)
        reps.build(net)


if __name__ == "__main__":
    N = 40
    pr = cProfile.Profile()
    t0 = time.perf_counter()
    pr.enable()
    run_builds(N)
    pr.disable()
    tot = time.perf_counter() - t0
    st = pstats.Stats(pr)
    st.sort_stats("cumulative")
    print(f"total {tot:.2f}s for {N} nets -> {tot/N*1000:.1f} ms/net")
    st.print_stats(18)
