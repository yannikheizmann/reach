"""S5b: compare my ED12 with the executor's predicted in-range events;
machine-test the 4 extra candidate values + tangency samples (walls?)."""
import importlib.util, json, os
from fractions import Fraction as F

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
HERE = os.path.dirname(os.path.abspath(__file__))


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

S5 = json.load(open(HERE + "/s5_results.json"))
R = json.load(open(
    "/Users/yannikheizmann/github/research/experiments/"
    "exp-036-outw-wall-carrier/results-e036.json"))

print("=== predicted-set comparison (executor in-range events vs my "
      "ED12 + {0}) ===")
for k in range(1, 31):
    ex = set(R["nets"][str(k)]["events_in_range"])
    mine = set(S5[str(k)]["ED12"]) | {"0"}
    if ex != mine:
        print(f"k={k}: executor-only={sorted(ex - mine)}  "
              f"mine-only={sorted(mine - ex)}")
print("(nets not listed: identical)")

EPS = F(1, 2 ** 20)


def canon_at(net, o):
    W3 = net.layers[2]
    n2 = fc1.rp.Net(net.sizes, list(net.layers[:2]) +
                    [([[o, W3[0][0][1]]], list(W3[1]))])
    fb._dp_cache.clear()
    key = fb.type_key(n2)
    fb._dp_cache.clear()
    return fb.canonical(key)


print("\n=== machine wall tests of candidate extra values ===")
tests = [(29, F(7, 2), "ED4extra"),
         (17, F(-16, 11), "bigextra"),
         (20, F(-1, 2), "bigextra"),
         (22, F(-7, 6), "bigextra"),
         (1, F(-4, 3), "tang"), (1, F(-96, 55), "tang"),
         (1, F(-201, 88), "tang"), (1, F(-136, 33), "tang"),
         (2, F(-4), "tang"), (2, F(-16, 3), "tang"),
         (2, F(-38, 7), "tang"), (2, F(-8, 3), "tang"),
         (3, F(-3), "tang"), (3, F(-13, 4), "tang"),
         (3, F(-20, 7), "tang")]
for k, v, tag in tests:
    net, _ = fc1.random_net(k)
    cn = canon_at(net, v - EPS)
    cm = canon_at(net, v)
    cp = canon_at(net, v + EPS)
    side = cn != cp
    only = (cm != cn) and (cm != cp)
    print(f"k={k} v={v} [{tag}]: side={side} wall-only={only} "
          f"canon-change-at-v={cm != cn or cm != cp}")
