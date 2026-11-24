#!/usr/bin/env python3
"""λ140 — first-hand re-derivation of sliver net 5554 (the one record
with only 1 UNIQUE misroute witness — the recorded '2' is the same
point (141/40, 139/40) duplicated by the battery's double-sweep probe
generation). Confirms or refutes the clean->corrupt adjudication under
the §4.4 rule AS PRE-REGISTERED (proof by exact point probes + no lost
lines), independent of the '>=2 witnesses' bookkeeping sentence."""
import importlib.util, json, hashlib
from fractions import Fraction as F

REPO = "/Users/yannikheizmann/github/research"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

reps = _load("reps_l140_5554", REPO + "/experiments/exp-018-exact-rep-efficiency/reps.py")
reps_pre = _load("reps_pre_140_5554", REPO + "/audits/scratch-l97/reps_pre_l97.py")
KEYS = json.load(open(REPO + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))
COH = json.load(open(REPO + "/experiments/exp-018-exact-rep-efficiency/"
                     "battery-r1r3-cohort-results.json"))

def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True,
                                     default=str).encode()).hexdigest()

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
    return (W1, b1, W2, b2, outw), net

def my_f(p, x):
    W1, b1, W2, b2, outw = p
    u1 = [sum(W1[i][j] * x[j] for j in range(2)) + b1[i] for i in range(2)]
    a1 = [u if u > 0 else F(0) for u in u1]
    u2 = [sum(W2[i][j] * a1[j] for j in range(2)) + b2[i] for i in range(2)]
    a2 = [u if u > 0 else F(0) for u in u2]
    return sum(outw[i] * a2[i] for i in range(2))

n = 5554
rec = [r for r in COH["sliver_corrupt"] if r["n"] == n][0]
params, net = replay_net(n)
assert KEYS[n - 1]["par"] == sha([[[str(x) for x in r] for r in params[0]],
                                  [str(x) for x in params[1]],
                                  [[str(x) for x in r] for r in params[2]],
                                  [str(x) for x in params[3]],
                                  [str(x) for x in params[4]]]), "par mismatch"

rep = reps.build(net)
rep_pre = reps_pre.build(net)
print("post func == recorded:", sha(rep["region"]) == rec["func"])
print("pre func == stored:", sha(rep_pre["region"]) == rec["stored"])
print("pieces pre/post:", rep_pre["region"]["pieces"],
      rep["region"]["pieces"], "== recorded",
      rec["evidence"]["pre_pieces"], rec["evidence"]["post_pieces"])
print("terms identical pre/post:",
      rep_pre["region"]["terms"] == rep["region"]["terms"])

# the recorded witness
x = (F(141, 40), F(139, 40))
truth = my_f(params, x)
got_pre = reps_pre.route_eval(net, rep_pre, x)
got_post = reps.route_eval(net, rep, x)
print(f"witness {x}: my true f = {truth} (recorded true -1/5: "
      f"{truth == F(-1, 5)}); pre routed {got_pre} (recorded -2/5: "
      f"{got_pre == F(-2, 5)}); pre MISROUTES: {got_pre != truth}; "
      f"post routes {got_post} (correct: {got_post == truth})")
print("my_f == rp.forward at witness:", truth == reps.net_eval(net, x))

# TRUE kink on the new wall (2,-2,0) — my second-difference probes
a1, a2, c = F(2), F(-2), F(0)
for base in [(F(141, 40) - (F(1, 20)), F(139, 40) + (F(1, 20))),
             (F(0), F(0))]:
    # base on the line y=x: (b, b)
    b = base[0]
    u = (F(1, 40), F(-1, 40))
    f_m2 = my_f(params, (b - 2 * u[0], b - 2 * u[1]))
    f_m1 = my_f(params, (b - u[0], b - u[1]))
    f_0 = my_f(params, (b, b))
    f_p1 = my_f(params, (b + u[0], b + u[1]))
    f_p2 = my_f(params, (b + 2 * u[0], b + 2 * u[1]))
    d2 = f_m1 + f_p1 - 2 * f_0
    print(f"  kink probe at base ({b},{b}): one-sided affine "
          f"({f_m2 + f_0 - 2 * f_m1 == 0}, {f_p2 + f_0 - 2 * f_p1 == 0}); "
          f"D2 across = {d2} (nonzero kink: {d2 != 0})")

# grid-blindness: own-box step-1/2 grid pre-repair
M = reps.tropics.certified_box(net)[1]
lo, hi, step = F(-M), F(M), F(1, 2)
npts = int((hi - lo) / step)
pre_fails = post_fails = 0
for i in range(npts + 1):
    for j in range(npts + 1):
        xx = (lo + i * step, lo + j * step)
        if reps_pre.route_eval(net, rep_pre, xx) != my_f(params, xx):
            pre_fails += 1
        if reps.route_eval(net, rep, xx) != my_f(params, xx):
            post_fails += 1
print(f"own box M={M}: pre-repair grid fails {pre_fails} (grid-blind: "
      f"{pre_fails == 0}); post-repair {post_fails}")

# how big is the misroute region? exact scan along the normal ray from
# the wall through the witness direction (s = 2(x-y), lattice step 1)
wit_s = a1 * x[0] + a2 * x[1] + c
print(f"witness s = {wit_s} (inside grid-free slab (0,1): "
      f"{F(0) < wit_s < F(1)})")
# scan a full line of constant x-y offset: find all misrouting s values
mis_s = []
for k in range(1, 241):
    s = F(k, 240)          # s in (0, 1]
    # points with 2(x-y) = s on the witness's diagonal: x - y = s/2,
    # parametrize y = t, x = t + s/2 across the box
    for tnum in range(0, int(2 * M * 40) + 1):
        t = F(-M) + F(tnum, 40)
        xx = (t + s / 2, t)
        if -M <= xx[0] <= M and -M <= xx[1] <= M:
            if reps_pre.route_eval(net, rep_pre, xx) != my_f(params, xx):
                mis_s.append(s)
                break
print(f"misrouting slabs s (2(x-y)) present in (0,1]: "
      f"{sorted(set(mis_s))[:6]} ... "
      f"({len(set(mis_s))}/240 sampled offsets misroute somewhere)")
