"""ORCHESTRATOR first-hand re-verification of λ92's catches (§28),
2026-11-21. All CONFIRMED:
- direction: pieces > f_B on 140/140 skips (JSON phaseB.records)
- decomposition: faces {D1-lam<0: 65, P2a-coincident: 84, D1-lam>0: 5}
  edges; kinds {D1-same-parent: 70, D2/D3: 84}; excess {1:133,2:2,3:5};
  msg_match 140/140
- M1b silent misroute: build OK W=5 pieces=7; 13/289 grid fails;
  (-2,1/2) routed -1/2 vs true 1/2; x2=1 line ABSENT from walls
- P2a builder n=5287 at (-4,-4): routed 30 vs true 0
- NEW (orchestrator's own check): exp-041's 28-net cohort 0/28
  corrupt on the 17x17 exact rational grid [(-4,4)]^2 step 1/2 —
  the FG-P2 ground truth is CLEAN.
Run: nice -n 19 python3 audits/scratch-l92/orchestrator-reverify.py
"""
import sys, json, importlib.util
from fractions import Fraction as F

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

fd27 = _load("fd27", "experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp, reps = fd27.rp, fd27.reps

def exhibit(W2rows, b2v, outwv):
    W1x = [[F(1), F(0)], [F(0), F(1)]]
    return rp.Net([2, 2, 2, 1], [
        (W1x, [F(0), F(0)]),
        ([[F(x) for x in W2rows[0]], [F(x) for x in W2rows[1]]],
         [F(x) for x in b2v]),
        ([[F(x) for x in outwv]], [F(0)])])

m1b = exhibit([(1, -1), (1, 1)], (1, -1), (1, 1))
rep = reps.build(m1b)
fails = reps.grid_check(m1b, rep, F(-4), F(4), F(1, 2))
assert len(rep["region"]["walls"]) == 5 and len(fails) == 13
x = (F(-2), F(1, 2))
assert reps.route_eval(m1b, rep, x) == F(-1, 2)
assert reps.net_eval(m1b, x) == F(1, 2)
assert not any(w[0] == 0 and w[2] == -w[1] for w in rep["region"]["walls"])

J = json.load(open("audits/scratch-l92/probe-l92-results.json"))
B = J["phaseB"]
assert B["faces"] == {"D1-lam<0": 65, "P2a-coincident": 84, "D1-lam>0": 5}
assert B["kinds"] == {"D1-same-parent": 70, "D2/D3-cross-parent": 84}
assert B["excess_hist"] == {"1": 133, "3": 5, "2": 2}
assert B["msg_match"] == 140
assert all(r["pieces"] > r["f_B"] for r in B["records"])

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2**32)
        yield x
def v(g): return F(next(g) % 5 - 2)
g = lcg(20261120)
nets = []
for _ in range(10000):
    W1 = [[v(g), v(g)], [v(g), v(g)]]; b1 = [v(g), v(g)]
    W2 = [[v(g), v(g)], [v(g), v(g)]]; b2 = [v(g), v(g)]
    outw = [v(g), v(g)]
    nets.append((W1, b1, W2, b2, outw))
W1, b1, W2, b2, outw = nets[5286]
net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
rep = reps.build(net)
x = (F(-4), F(-4))
assert reps.route_eval(net, rep, x) == 30 and reps.net_eval(net, x) == 0

sys.path.insert(0, "experiments/exp-041-fg2-jumpvector-skeleton")
import run_fg2 as rg
bad = []
for netk in rg.NETS:
    net, _ = rg.fc1.random_net(netk)
    rep = reps.build(net)
    if reps.grid_check(net, rep, F(-4), F(4), F(1, 2)):
        bad.append(netk)
assert bad == [], f"exp-041 corrupt nets: {bad}"
print("ALL ORCHESTRATOR CHECKS PASS: λ92 catches confirmed; exp-041 cohort 0/28 corrupt")
