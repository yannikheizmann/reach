"""λ71 common loaders — frozen modules, class-10 cache guardrail.

Every direct type_key(net) call on a fresh net goes through raw_at_w,
which brackets the call with fb._dp_cache.clear() (CRITIC-PROTOCOL
recurring-error class 10, lines 4074-4093).
"""
import importlib.util
import sys
from fractions import Fraction as F

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E035 = "/Users/yannikheizmann/github/research/experiments/exp-035-w11-wall-carrier"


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
r35 = _load("r35", E035 + "/run_exp035.py")
EPS = F(1, 2 ** 20)


def net_at_w(net, w):
    W1, b1 = net.layers[0]
    W1n = [[w, W1[0][1]], [W1[1][0], W1[1][1]]]
    return fc1.rp.Net(net.sizes, [(W1n, list(b1))] + list(net.layers[1:]))


def raw_at_w(net, w):
    net2 = net_at_w(net, w)
    fb._dp_cache.clear()
    k = fb.type_key(net2)
    fb._dp_cache.clear()
    return k


def canon_at_w(net, w):
    return fb.canonical(raw_at_w(net, w))


def mech_between(net, w0, w1):
    fb._dp_cache.clear()
    m, _ = fb.diff_parts(raw_at_w(net, w0), raw_at_w(net, w1))
    fb._dp_cache.clear()
    return m
