#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""skip_delta_replay.py — exp-043 post-run secondary (dated
2026-11-21): the executor-skip-set delta vs the sweep's 140 skip
nets (README amendment layer item 3; descriptive, no bars).

The FG-P1b sweep (pre-repair machinery) skipped exactly 140 nets
(the G-140 stratum, all AssertionError). Under the repaired
machinery those nets may build. This script replays the frozen LCG
stream (seed 20261120, the FG-P1 convention verbatim — every net
CONSTRUCTED to keep stream consumption byte-identical, but only the
140 target nets BUILT) and records per-net, for each of the 140:

  - built: yes/no; exception type if raised (exact string, no
    floats anywhere in a decision path);
  - if built: the computed func_key, compared byte-exactly vs the
    G-140 emitted key in battery-r1r3-cohort-results.json (a
    repair-consistency spot check independent of the main run's
    join).

Light: ~140 builds (seconds), nice 19, run only AFTER the main
exp-043 pass. Writes results/skip-delta-exp043.json.
"""
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
BATTERY = os.path.join(
    R, "experiments/exp-018-exact-rep-efficiency/"
       "battery-r1r3-cohort-results.json")
OUT_PATH = os.path.join(HERE, "results", "skip-delta-exp043.json")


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


def sha(obj):
    import hashlib
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def net_at(g, v):
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


def main():
    t0 = time.time()
    with open(BATTERY) as fh:
        bat = json.load(fh)
    g140 = {e["n"]: e["func"] for e in bat["g140"]}
    targets = set(g140)
    print("targets: %d sweep-skip nets (G-140)" % len(targets))

    g = lcg(20261120)

    def v():
        return F(next(g) % 5 - 2)

    recs = []
    n = 0
    while n < 10000:
        net = net_at(g, v)
        n += 1
        if n not in targets:
            continue
        rec = {"n": n, "pre_repair_skip_class": "AssertionError"}
        try:
            fk = sha(reps.build(net)["region"])
            rec["built"] = True
            rec["func_key"] = fk
            rec["matches_g140_emitted"] = (fk == g140[n])
        except Exception as e:
            rec["built"] = False
            rec["exception"] = type(e).__name__
        recs.append(rec)
        print("  net %d: built=%s%s"
              % (n, rec["built"],
                 "" if rec["built"] else
                 " (%s)" % rec["exception"]))

    built = [r for r in recs if r["built"]]
    still_skip = [r for r in recs if not r["built"]]
    by_type = {}
    for r in still_skip:
        by_type[r["exception"]] = by_type.get(r["exception"], 0) + 1
    mism = [r["n"] for r in built if not r["matches_g140_emitted"]]
    res = {
        "sweep_skip_nets": len(targets),
        "built_under_repaired_machinery": len(built),
        "still_skipping": len(still_skip),
        "still_skip_by_type": by_type,
        "func_key_mismatches_vs_g140": mism,
        "per_net": recs,
        "seconds": round(time.time() - t0, 1),
    }
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w") as fh:
        json.dump(res, fh, indent=1)
    print("delta: %d/%d build; %d still skip (%s); %d func_key "
          "mismatches vs G-140"
          % (len(built), len(targets), len(still_skip), by_type,
             len(mism)))
    print("wrote %s (%.0fs)" % (OUT_PATH, res["seconds"]))


if __name__ == "__main__":
    main()
