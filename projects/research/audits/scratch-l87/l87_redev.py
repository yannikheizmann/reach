#!/usr/bin/env python3
"""λ87 INDEPENDENT RE-DERIVATION for exp-051 (adversarial second hand).

MY OWN code for: wall-vertex enumeration, A_K assembly, value/rank/key
construction, the pair scan, byte accounting, the join, the §7.3 controls.
Frozen machinery (run_fc1 loader, reps, net_eval) imported as sanctioned;
run_exp051.py engines are NOT imported.  All arithmetic exact Fractions.
"""
import hashlib, importlib.util, json, os, sys
from fractions import Fraction as F
from itertools import combinations

R = "/Users/yannikheizmann/github/research"
EXP28 = os.path.join(R, "experiments", "exp-028-hinge-expansions")
REG = os.path.join(R, "experiments", "exp-051-h015-comparison-key-census")

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m

fc1 = load("run_fc1", os.path.join(EXP28, "run_fc1.py"))
reps, net_eval = fc1.reps, fc1.reps.net_eval

NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]
WLO, WHI = F(-4), F(4)
CORNERS = [(F(-4), F(-4)), (F(-4), F(4)), (F(4), F(-4)), (F(4), F(4))]

# ---------- MY OWN wall-vertex enumeration (naive, no cache) ----------
def my_line_intersection(a1, a2, c1, b1, b2, c2):
    """Cramer on a1 x + a2 y + c1 = 0 / b1 x + b2 y + c2 = 0.
    Returns ('POINT',(x,y)) | 'PARALLEL' | 'COINCIDENT'."""
    det = a1 * b2 - a2 * b1
    if det == 0:
        # coincident iff same line: cross-check both coefficient vectors
        if (a1, a2, c1) == (b1, b2, c2):
            return "COINCIDENT"
        # proportional?
        if b1 == 0 and b2 == 0:
            return "COINCIDENT" if False else "PARALLEL"
        # scale factor s with (b1,b2)=s(a1,a2); need c2 = s c1 too
        if a1 != 0:
            s = F(b1, 1) / F(a1, 1)
            if a2 * s == b2 and c1 * s == c2:
                return "COINCIDENT"
        elif a2 != 0:
            s = F(b2, 1) / F(a2, 1)
            if a1 * s == b1 and c1 * s == c2:
                return "COINCIDENT"
        return "PARALLEL"
    x = (a2 * c2 - c1 * b2) / det
    y = (c1 * b1 - a1 * c2) / det
    assert a1 * x + a2 * y + c1 == 0 and b1 * x + b2 * y + c2 == 0
    return "POINT", (x, y)

BOUND = [((F(1), F(0), F(-4))), ((F(1), F(0), F(4))),
         ((F(0), F(1), F(-4))), ((F(0), F(1), F(4)))]

def in_W(p):
    return WLO <= p[0] <= WHI and WLO <= p[1] <= WHI

def my_vertices(walls):
    """wall-wall + wall-boundary intersections inside closed W."""
    pts, flags = set(), set()
    for u, v in combinations(walls, 2):
        r = my_line_intersection(u[0], u[1], u[2], v[0], v[1], v[2])
        if r == "COINCIDENT":
            flags.add(("coincident_wall_pair", u, v))
        elif r[0] == "POINT" and in_W(r[1]):
            pts.add(r[1])
    for u in walls:
        for v in BOUND:
            r = my_line_intersection(u[0], u[1], u[2], v[0], v[1], v[2])
            if r == "COINCIDENT":
                flags.add(("wall_on_boundary", u))
            elif r == "PARALLEL":
                flags.add(("wall_parallel_boundary", u))
            elif r[0] == "POINT" and in_W(r[1]):
                pts.add(r[1])
    return pts, flags

# ---------- MY OWN key construction ----------
def my_ranks(values):
    return [sum(1 for w in values if w < v) for v in values]  # naive O(n^2)

def my_classes(values):
    cnt = {}
    for v in values:
        cnt[v] = cnt.get(v, 0) + 1
    return sorted(cnt.items())

def my_P(netid, values):
    r = my_ranks(values)
    m = [str(mm) for _, mm in my_classes(values)]
    return "KEYP:%s|R:%s|M:%s" % (netid, ",".join(str(x) for x in r),
                                  ",".join(m))

def my_V(netid, values):
    r = my_ranks(values)
    t = ["%s*%d" % (str(v), mm) for v, mm in my_classes(values)]
    return "KEYV:%s|R:%s|T:%s" % (netid, ",".join(str(x) for x in r),
                                  ",".join(t))

def content(key):
    return key.split("|", 1)[1]

def blen(s):
    return len(s.encode("utf-8"))

# ---------- MY OWN func_key (frozen convention, my implementation) ----------
def my_func_key(region):
    return hashlib.sha256(json.dumps(region, sort_keys=True,
                                      default=str)
                          .encode("utf-8")).hexdigest()

# ================= RUN =================
res = json.load(open(os.path.join(REG, "results-e051.json")))
reg_AK = [(F(a[0]), F(a[1])) for a in res["A_K"]["anchors"]]
cohort = res["cohort"]
LOG = []
def log(s):
    LOG.append(s); print(s)

# (a) per-net walls, my vertex enumeration, my A_K assembly
contrib, per_net = {}, {}
nets_by_name = {}
for k in NETS:
    net, _ = fc1.random_net(k)
    name = "rand%02d" % k
    nets_by_name[name] = net
    rep = reps.build(net)
    walls = [(F(w[0]), F(w[1]), F(w[2])) for w in rep["region"]["walls"]]
    pts, flags = my_vertices(walls)
    contrib[name] = pts
    per_net[name] = {"rep": rep, "walls": walls, "flags": flags}
    # walls from MY build vs registered n_walls
    assert len(walls) == cohort[name]["n_walls"], name
    assert str(rep["M"]) == cohort[name]["M"], name

AK = sorted(set().union(*contrib.values()) | set(CORNERS) | {(F(0), F(0))})
log("MY |A_K| = %d ; registered = %d ; anchor lists equal: %s"
    % (len(AK), len(reg_AK), AK == reg_AK))

# degenerate flags: which nets have wall-on-boundary?
for n in sorted(per_net):
    fl = per_net[n]["flags"]
    wob = [f for f in fl if f[0] == "wall_on_boundary"]
    if wob:
        log("wall-on-boundary net: %s wall=%s" % (n, wob[0][1]))
log("my coincident_wall_pair flags: %d" %
    sum(1 for n in per_net for f in per_net[n]["flags"]
        if f[0] == "coincident_wall_pair"))
log("my wall_on_boundary flags: %d ; registered total: 2" %
    sum(1 for n in per_net for f in per_net[n]["flags"]
        if f[0] == "wall_on_boundary"))

# (b) MY values/ranks/keys on A_K for ALL 28 nets, compare to registered
all_P_AK, all_V_AK, all_P_A2, all_V_A2 = {}, {}, {}, {}
mismatch = 0
for name in sorted(nets_by_name):
    net = nets_by_name[name]
    vals_AK = [net_eval(net, a) for a in AK]
    P = my_P(name, vals_AK); V = my_V(name, vals_AK)
    all_P_AK[name], all_V_AK[name] = P, V
    rc = cohort[name]
    ok = (P == rc["AK_P_key"] and V == rc["AK_V_key"]
          and [str(v) for v in vals_AK] == rc["AK_values"]
          and blen(P) == rc["AK_P_bytes"] and blen(V) == rc["AK_V_bytes"])
    # A_2
    A2 = [(F(a), F(b)) for a in range(-4, 5) for b in range(-4, 5)]
    vals_A2 = [net_eval(net, a) for a in A2]
    P2 = my_P(name, vals_A2); V2 = my_V(name, vals_A2)
    all_P_A2[name], all_V_A2[name] = P2, V2
    ok2 = (P2 == rc["A2_P_key"] and V2 == rc["A2_V_key"]
           and [str(v) for v in vals_A2] == rc["A2_values"]
           and blen(P2) == rc["A2_P_bytes"] and blen(V2) == rc["A2_V_bytes"])
    # func_key + byte columns
    fk = my_func_key(rc_rep := per_net[name]["rep"]["region"])
    br = reps.bytes_region(per_net[name]["rep"]["region"]["terms"],
                           per_net[name]["walls"])
    bn = per_net[name]["rep"]["bytes_net"]
    ok3 = (fk == rc["func_key"] and br == rc["bytes_region"]
           and br == per_net[name]["rep"]["region"]["bytes"]
           and bn == rc["bytes_net"])
    if not (ok and ok2 and ok3):
        mismatch += 1
        log("MISMATCH %s: AK=%s A2=%s fk/bytes=%s" % (name, ok, ok2, ok3))
log("per-net key/value/byte/func_key agreement: %d/28 nets fully agree"
    % (28 - mismatch))

# MY pair scan (content equality, D1)
ftP = ftV = ftP2 = 0
for n1, n2 in combinations(sorted(nets_by_name), 2):
    if content(all_P_AK[n1]) == content(all_P_AK[n2]):
        ftP += 1
    if content(all_V_AK[n1]) == content(all_V_AK[n2]):
        ftV += 1
    if content(all_P_A2[n1]) == content(all_P_A2[n2]):
        ftP2 += 1
log("MY ft_P=%d ft_V=%d ft_P(A_2)=%d (registered 0/0/0)" % (ftP, ftV, ftP2))

# distinct func_keys
fks = [my_func_key(per_net[n]["rep"]["region"]) for n in sorted(per_net)]
log("MY distinct func_keys: %d/28 ; P* = %d pairs" %
    (len(set(fks)), len(set(fks)) * (len(set(fks)) - 1) // 2))

# (d) byte accounting mine
gaps = []
wins = 0
for name in sorted(nets_by_name):
    vb = blen(all_V_AK[name]); rgn = cohort[name]["bytes_region"]
    gaps.append((vb - rgn, name))
    wins += (vb < rgn)
gaps.sort()
log("MY byte wins: %d/28 ; min gap (bytes_V - bytes_region) = %d (%s); "
    "max gap = %d" % (wins, gaps[0][0], gaps[0][1], gaps[-1][0]))

# join negative control, my own, both readings
rows39 = json.load(open(os.path.join(
    R, "experiments", "exp-039-fg1-entropy-headroom", "keys-fg-p1b.json")))
vs = {r["func"] for r in rows39 if r.get("func")}
by_n = {r["n"]: r["func"] for r in rows39 if r.get("func")}
vm = nm = 0
for name in sorted(nets_by_name):
    fk = my_func_key(per_net[name]["rep"]["region"])
    vm += fk in vs
    nm += by_n.get(int(name.replace("rand", ""))) == fk
log("MY join: value-set matches %d/28, netid-row matches %d/28 "
    "(registered 0/28, 0/28); exp-039 value-set size %d" % (vm, nm, len(vs)))

# wall-on-boundary anchor-loss attack: for each wob wall, the anchors on
# that wall inside W are intersections with OTHER walls (all computed)
for n in sorted(per_net):
    for f in per_net[n]["flags"]:
        if f[0] != "wall_on_boundary":
            continue
        w = f[1]
        on_line = set()
        for other in per_net[n]["walls"]:
            if other == w:
                continue
            r = my_line_intersection(w[0], w[1], w[2], other[0], other[1],
                                     other[2])
            if r[0] == "POINT" and in_W(r[1]):
                on_line.add(r[1])
        missing = on_line - contrib[n]
        log("wob %s wall %s: %d on-wall pts from other walls inside W, "
            "missing from contribution: %s"
            % (n, w, len(on_line), sorted(missing) or "none"))

json.dump({"log": LOG}, open(os.path.join(
    R, "audits", "scratch-l87", "redev-log.json"), "w"))
print("DONE")
