# l90 replay duty 1a: re-run net 2 end-to-end at all three rungs with
# the registered executor and compare against results-net2.json
# modulo the wallclock_s timing fields.
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RUN = os.path.join(ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton")

spec = importlib.util.spec_from_file_location(
    "run_fg2", os.path.join(RUN, "run_fg2.py"))
rg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rg)          # SMOKE=False (no --smoke in argv)

r = rg.run_net(2, 1)                  # net 2, net_index 1 — as the full run

def strip_timing(d):
    d = json.loads(json.dumps(d))    # decouple
    for p in d.get("probes", {}).values():
        p.pop("wallclock_s", None)
    return d

stored = json.load(open(os.path.join(RUN, "results-net2.json")))
mine = strip_timing(r)
theirs = strip_timing(stored)

def canonic(d):
    return json.dumps(d, sort_keys=True, indent=1)

a, b = canonic(theirs), canonic(mine)
same = a == b
print("NET-2 FULL REPLAY (ground + 3 eps probes, all rungs) MATCH "
      "modulo wallclock_s:", same)
if not same:
    with open(os.path.join(HERE, "replay-net2-mine.json"), "w") as fh:
        fh.write(b)
    with open(os.path.join(HERE, "replay-net2-stored.json"), "w") as fh:
        fh.write(a)
    print("DIFF written to scratch; inspect replay-net2-*.json")
    # quick structural pointer
    for k in theirs:
        if canonic(theirs[k]) != canonic(mine.get(k)):
            print("differs at top key:", k)
else:
    # also confirm the seeds recorded
    print("seeds:", {k: v["seed"] for k, v in stored["probes"].items()},
          "(stored) vs", {k: v["seed"] for k, v in r["probes"].items()},
          "(replay)")
