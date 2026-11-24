"""S6c: machine-test the remaining 8 executor-extra event values
(should be calm: no canon change), plus genuine calm-event spot
checks."""
import importlib.util, json
from fractions import Fraction as F

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
fc1 = _load("fc1", E028 + "/run_fc1.py")
EPS = F(1, 2 ** 20)


def canon_at(net, o):
    W3 = net.layers[2]
    n2 = fc1.rp.Net(net.sizes, list(net.layers[:2]) +
                    [([[o, W3[0][0][1]]], list(W3[1]))])
    fb._dp_cache.clear()
    key = fb.type_key(n2)
    fb._dp_cache.clear()
    return fb.canonical(key)


print("=== remaining executor-extra (phantom) values ===")
phantom = [(17, F(16, 11)), (20, F(1, 2)), (22, F(7, 6)),
           (24, F(-25, 24)), (24, F(25, 24)), (27, F(-12, 5)),
           (27, F(12, 5)), (29, F(-7, 2))]
for k, v in phantom:
    net, _ = fc1.random_net(k)
    cn = canon_at(net, v - EPS)
    cm = canon_at(net, v)
    cp = canon_at(net, v + EPS)
    print(f"k={k} v={v}: calm={cn == cm == cp}")

print("\n=== genuine calm-event spot checks (executor-predicted, "
      "non-wall) ===")
R = json.load(open(
    "/Users/yannikheizmann/github/research/experiments/"
    "exp-036-outw-wall-carrier/results-e036.json"))
spots = [(2, F(-3, 2)), (4, F(3, 1)), (5, F(-3, 1)), (13, F(5, 2)),
         (25, F(3, 1)), (28, F(2, 1))]
for k, v in spots:
    if str(v) not in R["nets"][str(k)]["events_in_range"]:
        ev = R["nets"][str(k)]["events_in_range"]
        print(f"k={k}: {v} not an event; events={ev}")
        continue
    net, _ = fc1.random_net(k)
    cn = canon_at(net, v - EPS)
    cm = canon_at(net, v)
    cp = canon_at(net, v + EPS)
    print(f"k={k} v={v}: calm={cn == cm == cp}")
