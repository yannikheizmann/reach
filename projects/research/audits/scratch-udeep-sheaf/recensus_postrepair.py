#!/usr/bin/env python3
"""udeep 24-net re-census — STAGED post-repair verification with
PRE-COMMITTED both-way bars (orchestrator, 2026-11-21 late; §27).

Pinned cohort (verbatim the stream of unbiased_deep_cohort_probe.py,
audits/scratch-udeep-sheaf/): 24 unbiased [2,3,3,1] LCG nets, seed
20261121, values F(−2..2), ZERO biases, draw order W1 (3×2
row-major), W2 (3×3 row-major), outw (3) — 18 draws per net.

PRE-COMMITTED BARS (frozen before any run):

  BASELINE (pre-repair; run immediately after staging — seconds):
    MUST reproduce the certified corruption (premise-recheck
    adjudication, STATE 2026-11-21): nets 5, 6, 10 fail the
    [−2,2]^2 step-1/4 exact grid with n_fails 6, 140, 36
    respectively; other survivors recorded as-is. If the baseline
    does NOT reproduce this, THIS script's conventions are wrong —
    STOP, fix, re-baseline; never proceed to a post-repair run on
    an unvalidated script.

  POST-REPAIR (fires ONLY after the R1+R3 repair lands and passes
    its own second hand):
    EVERY net that builds must have 0 grid fails on the same grid —
    all survivors exactly clean, including 5/6/10 and the 5
    sub-grid-ambiguous survivors. ANY fail ⟹ the repair is
    INSUFFICIENT for this cohort ⟹ ESCALATE (never paper over).

  Skip-set deltas vs the baseline's 4 skips: recorded, adjudicated
  (descriptive; not pre-barred).

Usage:
  python3 recensus_postrepair.py            # runs + writes results
  python3 recensus_postrepair.py --baseline # asserts the BASELINE
                                            # bar (nets 5/6/10 =
                                            # 6/140/36, others' set
                                            # recorded)
  python3 recensus_postrepair.py --postrepair
                                            # asserts the
                                            # POST-REPAIR bar
                                            # (0 fails on every
                                            # survivor)
"""
import io
import contextlib
import json
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "recensus-results.json")

BASELINE_CORRUPT = {5: 6, 10: 36, 6: 140}


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


def main():
    mode = ("--baseline" if "--baseline" in sys.argv else
            "--postrepair" if "--postrepair" in sys.argv else "plain")
    fd27 = _load("fd27", os.path.join(
        R, "experiments", "exp-027-reduced-wall-dags", "run_fd27.py"))
    rp, reps = fd27.rp, fd27.reps

    x = 20261121

    def v():
        nonlocal x
        x = (1664525 * x + 1013904223) % (2 ** 32)
        return F(x % 5 - 2)

    nets, skips, fails_map = [], [], {}
    for n in range(24):
        W1 = [[v(), v()], [v(), v()], [v(), v()]]
        b1 = [F(0)] * 3
        W2 = [[v(), v(), v()], [v(), v(), v()], [v(), v(), v()]]
        b2 = [F(0)] * 3
        outw = [v(), v(), v()]
        net = rp.Net([2, 3, 3, 1],
                     [(W1, b1), (W2, b2), ([outw], [F(0)])])
        nets.append((n, net))

    for n, net in nets:
        try:
            rep = reps.build(net)
        except Exception as e:
            skips.append({"n": n, "err": type(e).__name__})
            continue
        gfails = reps.grid_check(net, rep, F(-2), F(2), F(1, 4))
        fails_map[n] = len(gfails)

    res = {"mode": mode, "skips": skips,
           "n_survivors": len(fails_map),
           "fails": fails_map,
           "n_corrupt": sum(1 for k in fails_map if fails_map[k]),
           "corrupt_map": {str(k): v for k, v in fails_map.items()
                           if v}}
    json.dump(res, open(OUT, "w"), indent=1)
    print(json.dumps(res, indent=1))

    if mode == "--baseline":
        got = {k: fails_map.get(k) for k in BASELINE_CORRUPT}
        assert got == BASELINE_CORRUPT, (
            f"BASELINE BAR FAILED: expected {BASELINE_CORRUPT}, "
            f"got {got} — script conventions wrong or machinery "
            f"changed; STOP")
        print("BASELINE BAR: reproduced certified corruption "
              f"{BASELINE_CORRUPT} — script validated (red-by-design)")
    elif mode == "--postrepair":
        bad = {k: v for k, v in fails_map.items() if v}
        assert not bad, (
            f"POST-REPAIR BAR FAILED: {len(bad)} survivors still "
            f"misroute {bad} — repair INSUFFICIENT for this cohort; "
            f"ESCALATE")
        print(f"POST-REPAIR BAR: all {len(fails_map)} survivors "
              f"exactly clean — cohort re-censused CLEAN")


if __name__ == "__main__":
    main()
