#!/usr/bin/env python3
"""λ97 §4.4 adjudication of the G-NOREG mismatch at census net 205.

Pre-registered rule: the mismatched net must exhibit a NEW-SOURCE wall
or union (a misroute region THINNER than the sweep's step-1/2 grid);
proven/refuted by exact-Fraction point probes straddling the new wall,
run against the PRE-REPAIR region (the red reference machinery, loaded
from the layer commit's parent). If proven: the net moves clean ->
corrupt by a dated correction (the repair is right, the grid was
blind). If refuted: the repair has a defect (erratum discipline).
"""
import importlib.util, json, hashlib, os, subprocess
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = R + "/experiments/exp-018-exact-rep-efficiency"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod

# post-repair machinery (production import path)
fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp, reps = fd27.rp, fd27.reps
tropics = _load("tropics", R + "/experiments/exp-017-tropical-sizes-probe/tropics.py")

# pre-repair machinery from git (the dated layer's parent commit);
# single documented patch to the dump: HERE is pinned to the real
# exp-018 directory so the machinery's internal _load paths resolve
# (the dump lives in a scratch dir); everything else is byte-verbatim
pre_src = subprocess.check_output(
    ["git", "-C", R, "show", "3721a37:experiments/exp-018-exact-rep-efficiency/reps.py"]
).decode()
_old = "HERE = os.path.dirname(os.path.abspath(__file__))"
assert _old in pre_src
pre_src = pre_src.replace(
    _old, 'HERE = ("/Users/yannikheizmann/github/research/'
          'experiments/exp-018-exact-rep-efficiency")')
pre_path = R + "/audits/scratch-l97/reps_pre_l97.py"
open(pre_path, "w").write(pre_src)
reps_pre = _load("reps_pre_l97", pre_path)

def sha(obj):
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def census_net(n):
    g = lcg(20261120)
    def v(): return F(next(g) % 5 - 2)
    for _ in range(n - 1):
        for _ in range(14):
            next(g)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])

def ln(a1, a2, c):
    if a1 == 0 and a2 == 0:
        return None
    g = a1 if a1 != 0 else a2
    return (a1 / g, a2 / g, c / g)

n = 205
net = census_net(n)
row = json.load(open(
    R + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))[n - 1]
assert row["func"] is not None, "net 205 must be a stored survivor"

rep_post = reps.build(net)
rep_pre = reps_pre.build(net)
fk_post = sha(rep_post["region"])
fk_pre = sha(rep_pre["region"])
print(f"n={n}: stored={row['func'][:16]}... pre={fk_pre[:16]}... "
      f"post={fk_post[:16]}...")
print(f"pre == stored: {fk_pre == row['func']}")
print(f"post == stored: {fk_post == row['func']}")
print(f"pre == post: {fk_pre == fk_post}")
print(f"pre:  pieces={rep_pre['region']['pieces']} "
      f"W={len(rep_pre['region']['walls'])} walls={rep_pre['region']['walls']}")
print(f"post: pieces={rep_post['region']['pieces']} "
      f"W={len(rep_post['region']['walls'])} walls={rep_post['region']['walls']}")
pre_keys = {ln(*w) for w in rep_pre["region"]["walls"]}
post_keys = {ln(*w) for w in rep_post["region"]["walls"]}
new_keys = post_keys - pre_keys
lost_keys = pre_keys - post_keys
print("NEW geometric lines (post - pre):", new_keys)
print("LOST geometric lines (pre - post):", lost_keys)
new_tuples = [w for w in rep_post["region"]["walls"]
              if ln(*w) in new_keys]
print("new tuples:", new_tuples)

# ---- pieces-level diff
print("pre pieces:", rep_pre["region"]["pieces"],
      "post pieces:", rep_post["region"]["pieces"])
print("pre terms:", rep_pre["region"]["terms"])
print("post terms:", rep_post["region"]["terms"])

# ---- §4.4 sliver proof: straddle the new wall with exact Fractions,
# evaluate the PRE-REPAIR rep (route vs net) at points straddling it
_, M = tropics.certified_box(net)
print("certified M:", M)
for (a1, a2, c) in new_tuples:
    print(f"\n-- straddling new wall ({a1},{a2},{c}) "
          f"(line_norm key {ln(a1, a2, c)})")
    # exact on-line points inside the box
    pts = []
    if a2 != 0:
        for xx in (F(-M), F(-M) / 2, F(0), F(M) / 2, F(M)):
            yy = (-c - a1 * xx) / a2
            if -M < yy < M:
                pts.append((xx, yy))
    if a1 != 0:
        for yy in (F(-M), F(-M) / 2, F(0), F(M) / 2, F(M)):
            xx = (-c - a2 * yy) / a1
            if -M < xx < M:
                pts.append((xx, yy))
    delta = F(1) / (16 * (abs(a1) + abs(a2) + 1))
    n_probes = n_pre_misroute = n_pre_routed_ok = n_pre_unassigned = 0
    worst = None
    for (xx, yy) in pts:
        for sgn in (1, -1):
            x = (xx + sgn * delta * a1, yy + sgn * delta * a2)
            n_probes += 1
            got = reps_pre.route_eval(net, rep_pre, x)
            want = reps_pre.net_eval(net, x)
            if got is None:
                n_pre_unassigned += 1
            elif got != want:
                n_pre_misroute += 1
                if worst is None:
                    worst = (x, got, want)
            else:
                n_pre_routed_ok += 1
    print(f"   probes={n_probes} pre-repair: misroute={n_pre_misroute} "
          f"ok={n_pre_routed_ok} unassigned={n_pre_unassigned} "
          f"worst={worst}")
    # how thin is the misroute region? the sweep grid step is 1/2;
    # the wall-to-wall spacing along the new line decides blindness
    if n_pre_misroute:
        # find the subsegment where the pre-repair pattern is shared:
        # check the sweep grid itself (step 1/2) pre-repair
        gf = reps_pre.grid_check(net, rep_pre, F(-M), F(M), F(1, 2))
        print(f"   pre-repair OWN-BOX step-1/2 grid: {len(gf)} fails "
              f"(sweep convention; 0 == grid-blind sliver confirmed)")
        # and the post-repair grid
        gf2 = reps.grid_check(net, rep_post, F(-M), F(M), F(1, 2))
        print(f"   post-repair OWN-BOX step-1/2 grid: {len(gf2)} fails")
print("\nADJUDICATION DONE")
