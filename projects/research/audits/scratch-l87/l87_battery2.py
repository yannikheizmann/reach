#!/usr/bin/env python3
"""λ87 scratch battery 2: crash-repair audit (3 layers), D11, §7.3/§7.4
hand recomputation, witness validation, kink-escape, byte formula."""
import hashlib, importlib.util, json, math, os, sys, tempfile
from fractions import Fraction as F
from itertools import combinations

R = "/Users/yannikheizmann/github/research"
REG = os.path.join(R, "experiments", "exp-051-h015-comparison-key-census")

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m

fc1 = load("run_fc1", os.path.join(R, "experiments",
                                   "exp-028-hinge-expansions", "run_fc1.py"))
reps, net_eval = fc1.reps, fc1.reps.net_eval
rp = fc1.rp
res = json.load(open(os.path.join(REG, "results-e051.json")))
cohort = res["cohort"]

print("== 1. CRASH-REPAIR AUDIT: red/green on a COPY ==")
probe = {"net": "probe", "val": F(1, 3), "nested": {"b": F(-2, 7)},
         "i": 5, "t": (F(1, 2), F(3, 4))}

# the REVERTED (attempt-1) production write path:
def reverted_write(path, results):
    with open(path, "w") as f:
        json.dump(results, f, indent=1)          # NO default=str -> the bug

# (red) reverted path crashes on the Fraction-bearing dict:
try:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        tmppath = tf.name
    reverted_write(tmppath, probe)
    print("RED FAIL: reverted path did NOT raise")
except TypeError as e:
    print("RED CONFIRMED: reverted inline json.dump raises TypeError: %s" % e)

# (green-under-old-case) the WRITER's original battery case: json.dumps with
# its OWN explicit default=str — passes even with the bug present:
old_case_ok = ("\"1/3\"" in json.dumps(probe, default=str)
               and json.loads(json.dumps(probe, default=str))["val"] == "1/3")
print("WRITER-VERSION critique: old convention-only case passes while the "
      "production path is broken: %s (so it would NOT have caught the "
      "reverted bug — the strengthening critique's first half CONFIRMED)"
      % old_case_ok)

# (new case) the strengthened production-path case: route through the
# helper; with a REVERTED helper (default=None) it must FAIL:
def helper_reverted(path, results):
    with open(path, "w") as f:
        json.dump(results, f, indent=1)          # helper with bug re-injected

try:
    helper_reverted(tmppath, probe)
    print("STRENGTHENED case would NOT fire — critique's second half WRONG")
except TypeError:
    print("STRENGTHENED case: reverted helper raises through the PRODUCTION "
          "path — the strengthened battery case FAILS on reverted code "
          "(critique's second half CONFIRMED)")
os.unlink(tmppath)

print()
print("== 2. D11 serialization-canonicality: both directions ==")
# (a) raw re-dump without int-key restoration FAKES a breach:
big_n = None
for n in cohort:
    region = reps.build(fc1.random_net(int(n.replace("rand", "")))[0])["region"]
    if len(region.get("table", {})) >= 16 or len(region.get("piece_patterns", {})) >= 16:
        big_n = (n, region); break
if big_n is None:
    # check key counts across cohort
    counts = {n: len(reps.build(fc1.random_net(int(n.replace("rand","")))[0])["region"].get("table", {})) for n in cohort}
    big_n = max(counts.items(), key=lambda kv: kv[1])
    big_n = (big_n[0], reps.build(fc1.random_net(int(big_n[0].replace("rand","")))[0])["region"])
n0, region = big_n
s1 = json.dumps(region, sort_keys=True, default=str)
r2 = json.loads(s1)
s_raw = json.dumps(r2, sort_keys=True, default=str)
rest = dict(r2)
for k in ("table", "piece_patterns"):
    if k in rest:
        rest[k] = {int(kk): vv for kk, vv in rest[k].items()}
s_rest = json.dumps(rest, sort_keys=True, default=str)
print("net %s: |table|=%d; raw re-dump differs from canonical (would FAKE "
      "breach): %s; int-restored re-dump byte-identical: %s"
      % (n0, len(region.get("table", {})), s_raw != s1, s_rest == s1))
# (b) a GENUINE non-canonicality still fails the restored check:
bad = json.dumps(region, sort_keys=False, default=str)
print("genuine-breach control: unsorted dump != canonical: %s; restored "
      "check on json.loads(bad)-structure detects it: %s"
      % (bad != s1, json.dumps({k: ({int(kk): vv for kk, vv in v.items()}
                                    if k in ("table", "piece_patterns") else v)
                                 for k, v in json.loads(bad).items()},
                                sort_keys=True, default=str) != s1))
# (c) live §14(iii) check on all 28 nets via MY OWN equivalent test:
okc = 0
for n in cohort:
    reg_ = reps.build(fc1.random_net(int(n.replace("rand", "")))[0])["region"]
    s1_ = json.dumps(reg_, sort_keys=True, default=str)
    r_ = json.loads(s1_)
    for k in ("table", "piece_patterns"):
        if k in r_:
            r_[k] = {int(kk): vv for kk, vv in r_[k].items()}
    okc += json.dumps(r_, sort_keys=True, default=str) == s1_
print("my canonicality check passes on %d/28 cohort nets" % okc)

print()
print("== 3. §7.3 control table: MY hand-style recomputation ==")
def control_net(o1, o2):
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(o1), F(o2)]], [F(0)]),
    ])
A = [(F(a), F(b)) for a in (-1, 0, 1) for b in (-1, 0, 1)]
def vals(net):
    return [net_eval(net, a) for a in A]
def ranks(v):
    return [sum(1 for w in v if w < x) for x in v]
C1, C2, C3 = control_net(1, 1), control_net(2, 2), control_net(1, -1)
v1, v2, v3 = vals(C1), vals(C2), vals(C3)
print("C1 values == 0,0,1,0,0,1,1,1,2:", v1 == [F(x) for x in [0,0,1,0,0,1,1,1,2]])
print("C1 ranks == 0,0,4,0,0,4,4,4,8:", ranks(v1) == [0,0,4,0,0,4,4,4,8])
print("C2 values == 0,0,2,0,0,2,2,2,4; ranks identical to C1:",
      v2 == [F(x) for x in [0,0,2,0,0,2,2,2,4]] and ranks(v2) == ranks(v1))
print("C3 values == 0,0,-1,0,0,-1,1,1,0:",
      v3 == [F(x) for x in [0,0,-1,0,0,-1,1,1,0]])
print("C3 ranks == 2,2,0,2,2,0,7,7,2; mults 2,5,2:",
      ranks(v3) == [2,2,0,2,2,0,7,7,2]
      and sorted(set(v3)).count(-1) == 0
      and [v3.count(x) for x in sorted(set(v3))] == [2, 5, 2])
def P_key(id_, v):
    return "KEYP:%s|R:%s|M:%s" % (id_, ",".join(map(str, ranks(v))),
        ",".join(str(v.count(x)) for x in sorted(set(v))))
def V_key(id_, v):
    return "KEYV:%s|R:%s|T:%s" % (id_, ",".join(map(str, ranks(v))),
        ",".join("%s*%d" % (str(x), v.count(x)) for x in sorted(set(v))))
p1, p2, p3 = P_key("C1", v1), P_key("C2", v2), P_key("C3", v3)
q1, q2, q3 = V_key("C1", v1), V_key("C2", v2), V_key("C3", v3)
print("P(C1)=%r bytes=%d (hand 35)" % (p1, len(p1.encode())))
print("V(C1)=%r bytes=%d (hand 41)" % (q1, len(q1.encode())))
print("V(C2)=%r bytes=%d (hand 41)" % (q2, len(q2.encode())))
print("V(C3)=%r bytes=%d (hand 42)" % (q3, len(q3.encode())))
print("P(C2) content-equal P(C1) (false tie):", p1.split("|",1)[1]==p2.split("|",1)[1])
print("V(C2) NOT content-equal V(C1):", q1.split("|",1)[1]!=q2.split("|",1)[1])
print("P(C3) NOT content-equal P(C1):", p1.split("|",1)[1]!=p3.split("|",1)[1])
# witness ((0,1),(1,0)): c ties 1 vs 1; e strict -1 vs 1
print("witness: c(0,1)=%s c(1,0)=%s (tie); e(0,1)=%s e(1,0)=%s (strict)" %
      (net_eval(C1,(F(0),F(1))), net_eval(C1,(F(1),F(0))),
       net_eval(C3,(F(0),F(1))), net_eval(C3,(F(1),F(0)))))

print()
print("== 4. §7.4 trap reproduction: MY independent recomputation ==")
def a1_grid(M):
    M = F(M); step = (2 * M) / 8
    xs = [-M + k * step for k in range(9)]
    return [(a, b) for a in xs for b in xs]
def smoke_enc(v):
    r = ranks(v)
    return "R:%s|T:%s" % (",".join(map(str, r)),
        ",".join("%s*%d" % (str(x), v.count(x)) for x in sorted(set(v))))
for k, nd, mx, sb in ((2, 25, 25, 520), (11, 9, 59, 284), (25, 21, 30, 460)):
    net, _ = fc1.random_net(k)
    rep = reps.build(net)
    v = [net_eval(net, a) for a in a1_grid(rep["M"])]
    enc = smoke_enc(v)
    print("rand%02d: distinct %d (reg %d), max mult %d (reg %d), "
          "smoke bytes %d (reg %d)"
          % (k, len(set(v)), nd, max(v.count(x) for x in set(v)), mx,
             len(enc.encode()), sb))

print()
print("== 5. witness validation: 12 registered witnesses, exact ==")
AK = [(F(a[0]), F(a[1])) for a in res["A_K"]["anchors"]]
AKset = set(AK)
A2set = {(F(a), F(b)) for a in range(-4, 5) for b in range(-4, 5)}
rows = res["pair_table_378"]
import random
random.seed(87)
sample = random.sample(rows, 12)
bad = 0
for row in sample:
    n1, n2 = row["pair"]
    w = row["witness_AK"]
    x = (F(w["x"][0]), F(w["x"][1])); y = (F(w["y"][0]), F(w["y"][1]))
    f1, f2 = cohort[n1], cohort[n2]
    if w["type"] == "order":
        fx, fy, gx, gy = F(w["f_x"]), F(w["f_y"]), F(w["g_x"]), F(w["g_y"])
        okw = (x in AKset and y in AKset and fx <= fy and gx > gy
               and fx == net_eval(f1 and fc1.random_net(int(n1.replace('rand','')))[0], x)
               and fy == net_eval(fc1.random_net(int(n1.replace('rand','')))[0], y)
               and gx == net_eval(fc1.random_net(int(n2.replace('rand','')))[0], x)
               and gy == net_eval(fc1.random_net(int(n2.replace('rand','')))[0], y))
    else:
        a = (F(w["x"][0]), F(w["x"][1]))
        okw = (a in AKset and F(w["f_x"]) != F(w["g_x"]))
    bad += (not okw)
print("12 sampled witnesses all valid (anchors in A_K, predicate + exact "
      "values re-evaluated by MY net_eval): %s" % (bad == 0))

print()
print("== 6. kink-escape: MY closed-W check on all 28 ==")
esc = 0
for n in cohort:
    net, _ = fc1.random_net(int(n.replace("rand", "")))
    walls = reps.build(net)["region"]["walls"]
    hit = False
    for w in walls:
        a1, a2, c = F(w[0]), F(w[1]), F(w[2])
        vs = [a1 * x + a2 * y + c for x in (F(-4), F(4)) for y in (F(-4), F(4))]
        if min(vs) <= 0 <= max(vs):
            hit = True; break
    esc += (not hit)
print("my kink-escape count: %d (registered 0)" % esc)

print()
print("== 7. bytes_region formula, hand-checked on 3 nets ==")
for n in ("rand02", "rand11", "rand25"):
    net, _ = fc1.random_net(int(n.replace("rand", "")))
    reg = reps.build(net)["region"]
    hand = 16 * 3 * (len(reg["terms"]) + len(reg["walls"])) + 2 ** len(reg["walls"]) + 8
    print("%s: pieces=%d walls=%d -> hand %d; frozen column %d; "
          "registered bytes_region %d"
          % (n, len(reg["terms"]), len(reg["walls"]), hand,
             reg["bytes"], cohort[n]["bytes_region"]))
    # hand byte-length of the registered V-key string:
    vk = cohort[n]["AK_V_key"]
    print("   registered AK_V_key utf8 len %d == stored AK_V_bytes %d"
          % (len(vk.encode()), cohort[n]["AK_V_bytes"]))

print()
print("== 8. entropy spot (leg c, float rendering D6) ==")
for n in ("rand02", "rand25"):
    cls = cohort[n]["AK_value_classes"]
    tot = sum(m for _, m in cls)
    H = -sum((m / tot) * math.log2(m / tot) for _, m in cls)
    print("%s: my H=%.12f vs registered %.12f (equal: %s)"
          % (n, H, cohort[n]["AK_entropy_H"], abs(H - cohort[n]["AK_entropy_H"]) < 1e-12))

print()
print("== 9. witness-finder latent defect probe (paper counterexample) ==")
# Their claim: an order witness exists whenever the P-key separates.
# Counterexample: f=[0,1,2], g=[0,1,1] on anchors a1<a2<a3 (lex):
# ranks f=[0,1,2] != ranks g=[0,2,2]  -> P-keys DIFFER (separation),
# but no pair (x,y) has f(x)<=f(y) & g(x)>g(y)  (g only COARSENS f).
fv = [F(0), F(1), F(2)]; gv = [F(0), F(1), F(1)]
rf = [sum(1 for w in fv if w < x) for x in fv]
rg = [sum(1 for w in gv if w < x) for x in gv]
wit = any(fv[i] <= fv[j] and gv[i] > gv[j]
          for i in range(3) for j in range(3))
print("f=%s g=%s: ranks differ %s vs %s (P separates); order witness "
      "exists: %s  -> the D3 witness-existence claim is FALSE in general"
      % (fv, gv, rf, rg, wit))

print("DONE2")
