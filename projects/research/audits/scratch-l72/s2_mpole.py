"""S2: M-pole measurement at k=2, o=-11/4 (remit item v)."""
import importlib.util, os, sys
from fractions import Fraction as F

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E004 = "/Users/yannikheizmann/github/research/experiments/exp-004-nonidentifiable-pairs/run_exp004.py"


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
T = fb.T


def net_at_o(net, o):
    W3 = net.layers[2]
    return fc1.rp.Net(net.sizes, list(net.layers[:2]) +
                      [([[o, W3[0][0][1]]], list(W3[1]))])


net, meta = fc1.random_net(2)
print("net2 meta:", meta)
print("outw[1] u =", net.layers[2][0][0][1])
for o in [F(-11, 4), F(-11, 4) - F(1, 2**20), F(-11, 4) + F(1, 2**20),
          F(-11, 4) - F(1, 2**10), F(-11, 4) + F(1, 2**10)]:
    n2 = net_at_o(net, o)
    fb._dp_cache.clear()
    big_cons, M = T.certified_box(n2)
    fb._dp_cache.clear()
    print(f"o = {o}:  M = {M}  (~{float(M):.3e})")
