#!/usr/bin/env python3
"""λ140 — first-hand confirmation of the 8 emitted-vs-unchanged-stored
key collisions (net pair 357/1410 + one more), independent rebuild."""
import importlib.util, json, hashlib
from fractions import Fraction as F

REPO = "/Users/yannikheizmann/github/research"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

reps = _load("reps_l140c", REPO + "/experiments/exp-018-exact-rep-efficiency/reps.py")
KEYS = json.load(open(REPO + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))
COH = json.load(open(REPO + "/experiments/exp-018-exact-rep-efficiency/"
                     "battery-r1r3-cohort-results.json"))

def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def replay_net(n):
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(n - 1):
        for _ in range(14):
            next(g)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    net = reps.rp.Net([2, 2, 2, 1],
                      [(W1, b1), (W2, b2), ([outw], [F(0)])])
    return net

affected = ({r["n"] for r in COH["gcorrupt"]}
            | {r["n"] for r in COH["sliver_corrupt"]})
tier = {}
for r in COH["gcorrupt"]: tier[r["n"]] = "corrupt"
for r in COH["sliver_corrupt"]: tier[r["n"]] = "sliver"
for r in COH["g140"]: tier.setdefault(r["n"], "g140")

pairs = [(357, 1410), (8981, 8244)]
for (a, b) in pairs:
    net_a, net_b = replay_net(a), replay_net(b)
    fk_a = sha(reps.build(net_a)["region"])
    fk_b = sha(reps.build(net_b)["region"])
    st_a = KEYS[a - 1]["func"]; st_b = KEYS[b - 1]["func"]
    print(f"net {a} (tier {tier.get(a)}): my emitted {fk_a[:16]}... "
          f"== cohort {next(r['func'] for r in COH['gcorrupt']+COH['sliver_corrupt'] if r['n']==a)[:16]}? "
          f"{fk_a == next(r['func'] for r in COH['gcorrupt']+COH['sliver_corrupt'] if r['n']==a)}")
    print(f"net {b} (tier {'AFFECTED' if b in affected else 'unchanged/gnoreg'}): "
          f"my emitted {fk_b[:16]}... == stored {st_b[:16]}...? {fk_b == st_b}")
    print(f"  COLLISION CONFIRMED: emitted({a}) == emitted({b}) == "
          f"{fk_a == fk_b}; net {b} in affected set: {b in affected}; "
          f"stored({a}) {st_a[:16]}... != emitted({a}) (per-net change real): "
          f"{fk_a != st_a}")
