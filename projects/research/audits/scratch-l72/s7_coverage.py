"""S7: interval-coverage audit of the frozen results-e036.json.

Checks (from the JSON alone):
 - 118 intervals, all resolved=True, all with >=1 confirmed wall,
   all with >=1 candidate (predicted) event in [a,b].
 - side-type walls: all at '0'; counts 60 side / 118 wall-only instances;
   59 distinct wall values; per-net o=0 present for all 30 nets.
 - calm count 95/154 from the verdict block.
"""
import json
from fractions import Fraction as F

R = json.load(open(
    "/Users/yannikheizmann/github/research/experiments/"
    "exp-036-outw-wall-carrier/results-e036.json"))

ver = R["verdict"]
print("verdict text:", ver["text"])
print("counts: jumps=%s events=%s calm=%s side=%s only=%s k1=%s k2=%s" % (
    ver["jumps"], ver["events"], ver["calm"], ver["walls_side"],
    ver["walls_only"], ver["k1_fails"], ver["k2_fails"]))

n_int = n_nowall = n_nocand = n_side = n_only = 0
side_vals = set()
wall_vals = set()
net_zero = []
for k, nr in sorted(R["nets"].items(), key=lambda x: int(x[0])):
    zero_seen = False
    for j in nr["jumps"]:
        n_int += 1
        assert j["resolved"] is True
        if not j["walls"]:
            n_nowall += 1
            print(f"  NO-WALL interval net {k}: {j['interval']}")
        if not j["cand_events"]:
            n_nocand += 1
            print(f"  NO-CAND interval net {k}: {j['interval']}")
        for w in j["walls"]:
            v, flags = w[0], w[1:]
            wall_vals.add(v)
            if "side" in flags:
                n_side += 1
                side_vals.add(v)
            if "wall-only" in flags:
                n_only += 1
            if v == "0":
                zero_seen = True
    net_zero.append(zero_seen)

print(f"intervals={n_int}  intervals-without-wall={n_nowall}  "
      f"without-candidate={n_nocand}")
print(f"side instances={n_side} at values {side_vals}")
print(f"wall-only instances={n_only}")
print(f"distinct wall values={len(wall_vals)} "
      f"(nonzero: {len([v for v in wall_vals if v != '0'])})")
print(f"all 30 nets have o=0 wall: {all(net_zero)} (n={sum(net_zero)})")
# distinct nonzero walls per net
tot = 0
for k, nr in sorted(R["nets"].items(), key=lambda x: int(x[0])):
    vs = {w[0] for j in nr["jumps"] for w in j["walls"]} - {"0"}
    tot += len(vs)
print("sum over nets of distinct nonzero wall values:", tot)
# events in range per net
tot_ev = sum(len(nr["events_in_range"]) for nr in R["nets"].values())
print("total events in range (per-net sum):", tot_ev)
