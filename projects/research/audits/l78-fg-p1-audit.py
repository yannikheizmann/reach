#!/usr/bin/env python3
"""λ78 / UNIT NINETY-SEVEN auditor for exp-039 FG-P1 (remit
knowledge/CRITIC-PROTOCOL.md:4843-4871, points ii-vi).

- Stage 1: deterministic re-run of the frozen executor on the FIRST
  2,000 nets (same LCG seed 20261120, same serializations, same
  type_key prefix discipline): par/func keys, skip classification
  (full AssertionError messages), type_key TypeError reproduction
  with tracebacks + a positive control on a nu-family [2,2,3,1] net.
- Stage 2: fresh-seed canonicity hunt (seed 20261122, 2,500 nets):
  full keys + a 33x33 exact-eval function fingerprint on the box.
- Stage 3: guaranteed-function-preserving reparametrization probes
  (layer-1 permutation, layer-2 permutation, positive gauge x2) on
  the first 200 subsample survivors: func_key MUST be equal; any
  difference is a machinery-canonicity failure that would INFLATE
  H(func).
- Hunt: pool stage-1+stage-2 nets, group by fingerprint; equal
  fingerprint + different func_key = candidate canonicity failure
  (fine-grid recheck); same func_key + different fingerprint =
  anomaly in the opposite direction.

Serial, exact Fractions, CPU only (run under nice 20). Deterministic
beyond the registered fresh seed. Writes
audits/l78-fg-p1-audit-results.json incrementally.
"""
import importlib.util, os, json, hashlib, time, math, traceback
from fractions import Fraction as F
from collections import Counter, defaultdict

R = "/Users/yannikheizmann/github/research"
OUT = os.path.join(R, "audits/l78-fg-p1-audit-results.json")

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(mod)
    except SystemExit: pass
    return mod

t_load = time.time()
fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps
fb = _load("fb", R + "/experiments/exp-026-wall-corner-locus-equality/run_fb1b.py")
print(f"[{time.time()-t_load:.1f}s] machinery loaded", flush=True)

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()

def H(counter):
    tot = sum(counter.values())
    if tot == 0: return 0.0
    return -sum((c / tot) * math.log2(c / tot) for c in counter.values())

# exact-eval fingerprint grid on the registered box [-2,2]^2, step 1/8
GRID = [(F(-2) + F(i, 8), F(-2) + F(j, 8))
        for i in range(33) for j in range(33)]

def fingerprint(net):
    outs = [str(rp.forward(net, x)[0][0]) for x in GRID]
    return hashlib.sha256("|".join(outs).encode()).hexdigest()

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    return net, W1, b1, W2, b2, outw

def pk_of(W1, b1, W2, b2, outw):
    return sha([[[str(x) for x in r] for r in W1], [str(x) for x in b1],
                [[str(x) for x in r] for r in W2], [str(x) for x in b2],
                [str(x) for x in outw]])

RESULTS = {"stage1": {}, "stage2": {}, "stage3": {}, "hunt": {},
           "meta": {}}

def dump():
    json.dump(RESULTS, open(OUT, "w"), indent=1, default=str)

# ---------------- Stage 1: first-2000 re-run (seed 20261120) ----------
t0 = time.time()
g = lcg(20261120)
par_c, func_c = Counter(), Counter()
type_rawfix_c, type_canon_c = Counter(), Counter()
skips = Counter()
type_key_ok = 0
type_sha_ok = 0
type_errs = Counter()
type_key_fail = Counter()
typekey_fail_tbs = []
tracebacks = []
assert_msgs = []
records = []          # per-net dicts
first200_params = []  # params of first 200 survivors (for stage 3)

for n in range(1, 2001):
    net, W1, b1, W2, b2, outw = make_net(g)
    pk = pk_of(W1, b1, W2, b2, outw)
    par_c[pk] += 1
    rec = {"n": n, "pk": pk, "fk": None, "fp": None, "M": None,
           "err": None, "terr": None}
    try:
        rep = reps.build(net)
    except AssertionError as e:
        skips["AssertionError"] += 1
        rec["err"] = str(e)
        assert_msgs.append({"n": n, "msg": str(e),
                            "net": [[[str(x) for x in r] for r in W1],
                                    [str(x) for x in b1],
                                    [[str(x) for x in r] for r in W2],
                                    [str(x) for x in b2],
                                    [str(x) for x in outw]]})
        records.append(rec)
        continue
    region = rep["region"]
    fk = sha(region)
    func_c[fk] += 1
    rec["fk"] = fk
    rec["M"] = str(rep["M"])
    rec["region_ser"] = json.dumps(region, sort_keys=True, default=str)
    rec["fp"] = fingerprint(net)
    if len(first200_params) < 200:
        first200_params.append((W1, b1, W2, b2, outw))
    # P-B reproduction, with the failure site ISOLATED:
    # (a) fb.type_key proper; (b) the executor's own sha(tk)
    # (json.dumps sort_keys=True, default=str); (c) fixed
    # serializations (repr of raw key; fb.canonical per the prereg's
    # "run_fb1b's canonical pruned type").
    fb._dp_cache.clear()
    try:
        tk = fb.type_key(net)
        type_key_ok += 1
        # (b) executor's exact call:
        try:
            sha(tk)
            type_sha_ok += 1
        except Exception as e:
            type_errs[type(e).__name__] += 1
            rec["terr"] = type(e).__name__
            rec["terr_msg"] = str(e)[:200]
            if len(tracebacks) < 3:
                tracebacks.append({"n": n, "stage": "executor-sha(tk)",
                                    "tb": traceback.format_exc()[-3000:]})
        # (c) fixed serializations:
        rec["tk_rawfix"] = hashlib.sha256(repr(tk).encode()).hexdigest()
        type_rawfix_c[rec["tk_rawfix"]] += 1
        rec["tk_canon"] = sha(fb.canonical(tk))
        type_canon_c[rec["tk_canon"]] += 1
    except Exception as e:
        type_key_fail[type(e).__name__] += 1
        rec["typekey_err"] = type(e).__name__
        if len(typekey_fail_tbs) < 3:
            typekey_fail_tbs.append({"n": n,
                                     "tb": traceback.format_exc()[-3000:]})
    records.append(rec)
    if n % 100 == 0:
        print(f"[{time.time()-t0:.0f}s] stage1 {n}/2000 "
              f"(reps skips {sum(skips.values())}, tkey ok {type_key_ok}, "
              f"tkey fail {sum(type_key_fail.values())}, "
              f"exec-sha err {sum(type_errs.values())})", flush=True)

RESULTS["stage1"] = {
    "nets": 2000,
    "survivors": sum(func_c.values()),
    "skips": dict(skips),
    "assert_msgs": assert_msgs,
    "type_key_successes": type_key_ok,
    "type_key_failures": dict(type_key_fail),
    "type_key_failure_tracebacks": typekey_fail_tbs,
    "executor_sha_successes": type_sha_ok,
    "executor_sha_errs": dict(type_errs),
    "executor_sha_tracebacks": tracebacks,
    "distinct_par": len(par_c),
    "distinct_func": len(func_c),
    "H_par": H(par_c), "H_func": H(func_c),
    "ratio": H(func_c) / H(par_c) if H(par_c) else None,
    "H_type_canonical_prefix": H(type_canon_c),
    "distinct_type_canonical": len(type_canon_c),
    "H_type_rawfix_prefix": H(type_rawfix_c),
    "distinct_type_rawfix": len(type_rawfix_c),
    "ratio_type_canonical_par": (H(type_canon_c) / H(par_c)
                                 if H(par_c) else None),
    "top_func_share": (func_c.most_common(1)[0][1]
                       / sum(func_c.values())) if func_c else 0,
    "top_func_count": func_c.most_common(1)[0][1] if func_c else 0,
    "M_values": sorted({r["M"] for r in records if r["M"]}),
    "seconds": time.time() - t0,
}
dump()
print("STAGE1:", json.dumps({k: v for k, v in
      RESULTS["stage1"].items() if k not in
      ("assert_msgs", "executor_sha_tracebacks",
       "type_key_failure_tracebacks")}, indent=1), flush=True)

# positive control: type_key AND the executor's sha on a nu-family
# [2,2,3,1] net — if the executor's sha ALSO raises TypeError here,
# the failure is architecture-INDEPENDENT (serialization), not a
# [2,2,2,1] machinery mismatch.
control = {}
try:
    nuc = fd27.e13.net_wnu(1, 1, 1)
    control["net_sizes"] = list(nuc.sizes)
    fb._dp_cache.clear()
    tkc = fb.type_key(nuc)
    control["type_key_ok"] = True
    try:
        sha(tkc)
        control["executor_sha_ok"] = True
    except Exception as e:
        control["executor_sha_ok"] = False
        control["executor_sha_err"] = f"{type(e).__name__}: {e}"[:200]
    control["canonical_sha_ok"] = bool(sha(fb.canonical(tkc)))
except Exception as e:
    control["type_key_ok"] = False
    control["err"] = f"{type(e).__name__}: {e}"[:500]
RESULTS["stage1"]["type_key_positive_control_nu211"] = control
dump()
print("positive control:", control, flush=True)

# ---------------- Stage 2: fresh-seed hunt (seed 20261122) --------------
t1 = time.time()
g2 = lcg(20261122)
fresh = []
fresh_par_c, fresh_func_c = Counter(), Counter()
fresh_skips = Counter()
for n in range(1, 2501):
    net, W1, b1, W2, b2, outw = make_net(g2)
    pk = pk_of(W1, b1, W2, b2, outw)
    fresh_par_c[pk] += 1
    rec = {"n": n, "seed": 20261122, "pk": pk, "fk": None, "fp": None}
    try:
        region = reps.build(net)["region"]
    except AssertionError as e:
        fresh_skips["AssertionError"] += 1
        continue
    rec["fk"] = sha(region)
    rec["fp"] = fingerprint(net)
    fresh_func_c[rec["fk"]] += 1
    fresh.append(rec)
    if n % 250 == 0:
        print(f"[{time.time()-t1:.0f}s] stage2 {n}/2500 "
              f"(skips {sum(fresh_skips.values())})", flush=True)

RESULTS["stage2"] = {
    "nets": 2500, "survivors": len(fresh),
    "skips": dict(fresh_skips),
    "distinct_par": len(fresh_par_c),
    "distinct_func": len(fresh_func_c),
    "seconds": time.time() - t1,
}
dump()
print("STAGE2:", json.dumps(RESULTS["stage2"], indent=1), flush=True)

# ---------------- Stage 3: function-preserving reparametrizations ------
t2 = time.time()
probes = []

def probe_net(W1, b1, W2, b2, outw):
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

checked = 0
for (W1, b1, W2, b2, outw) in first200_params:
    f0 = None
    # (a) layer-1 hidden-unit permutation
    if not (W1[0] == W1[1] and b1[0] == b1[1]):
        W1p = [W1[1], W1[0]]; b1p = [b1[1], b1[0]]
        W2p = [[row[1], row[0]] for row in W2]
        net0 = probe_net(W1, b1, W2, b2, outw)
        netp = probe_net(W1p, b1p, W2p, b2, outw)
        f0 = fingerprint(net0)
        assert fingerprint(netp) == f0, "perm probe broke function?!"
        fk0 = sha(reps.build(net0)["region"])
        fkp = sha(reps.build(netp)["region"])
        probes.append({"kind": "layer1-perm", "fk_equal": fk0 == fkp})
        checked += 1
    # (b) layer-2 permutation
    if not (W2[0] == W2[1] and b2[0] == b2[1] and outw[0] == outw[1]):
        W2q = [W2[1], W2[0]]; b2q = [b2[1], b2[0]]; outwq = [outw[1], outw[0]]
        net0 = probe_net(W1, b1, W2, b2, outw)
        netq = probe_net(W1, b1, W2q, b2q, outwq)
        f0 = fingerprint(net0)
        assert fingerprint(netq) == f0
        fk0 = sha(reps.build(net0)["region"])
        fkq = sha(reps.build(netq)["region"])
        probes.append({"kind": "layer2-perm", "fk_equal": fk0 == fkq})
        checked += 1
    # (c) positive gauge: scale unit 0 of layer 1 by 2 in, 1/2 out
    W1g = [[2 * x for x in W1[0]], list(W1[1])]
    b1g = [2 * b1[0], b1[1]]
    W2g = [[F(row[0], 2), row[1]] for row in W2]
    net0 = probe_net(W1, b1, W2, b2, outw)
    netg = probe_net(W1g, b1g, W2g, b2, outw)
    f0 = fingerprint(net0)
    assert fingerprint(netg) == f0
    fk0 = sha(reps.build(net0)["region"])
    fkg = sha(reps.build(netg)["region"])
    probes.append({"kind": "gauge-x2", "fk_equal": fk0 == fkg})
    checked += 1

probe_summary = {}
for p in probes:
    probe_summary.setdefault(p["kind"], [0, 0])
    probe_summary[p["kind"]][0] += 1
    if not p["fk_equal"]:
        probe_summary[p["kind"]][1] += 1
RESULTS["stage3"] = {"probes_run": len(probes),
                     "per_kind_total_and_fk_mismatches":
                         {k: v for k, v in probe_summary.items()},
                     "any_mismatch": any(not p["fk_equal"] for p in probes),
                     "seconds": time.time() - t2}
dump()
print("STAGE3:", json.dumps(RESULTS["stage3"], indent=1), flush=True)

# ---------------- Hunt: fingerprint groups vs func_key -----------------
t3 = time.time()
pool = ([{"src": "frozen-sub", "n": r["n"], "fk": r["fk"], "fp": r["fp"]}
        for r in records if r["fk"] is not None] +
       [{"src": "fresh", "n": r["n"], "fk": r["fk"], "fp": r["fp"]}
        for r in fresh])
by_fp = defaultdict(list)
for r in pool:
    by_fp[r["fp"]].append(r)
split_groups = []       # equal fp, >1 func_key  (INFLATION candidates)
coarse_anomalies = []   # same func_key, different fp
for fpv, members in by_fp.items():
    fks = {m["fk"] for m in members}
    if len(fks) > 1:
        split_groups.append({"fp": fpv[:16], "size": len(members),
                             "distinct_fk": len(fks),
                             "members": [(m["src"], m["n"]) for m in members][:12]})
by_fk = defaultdict(set)
for r in pool:
    by_fk[r["fk"]].add(r["fp"])
for fkv, fps in by_fk.items():
    if len(fps) > 1:
        coarse_anomalies.append({"fk": fkv[:16], "n_fps": len(fps)})

# fine-grid recheck of split-group candidates (step 1/128)
FINE = [(F(-2) + F(i, 128), F(-2) + F(j, 128))
        for i in range(513) for j in range(513)]

def fine_fp(net):
    outs = [str(rp.forward(net, x)[0][0]) for x in FINE]
    return hashlib.sha256("|".join(outs).encode()).hexdigest()

fine_rechecks = []
def rebuild(src, n):
    gg = lcg(20261120 if src == "frozen-sub" else 20261122)
    for i in range(1, n + 1):
        net, W1, b1, W2, b2, outw = make_net(gg)
    return net

for grp in split_groups[:10]:
    reps_ = []
    for (src, n) in grp["members"][:12]:
        net = rebuild(src, n)
        reps_.append({"src": src, "n": n, "fine_fp": fine_fp(net)})
    fine = {r["fine_fp"] for r in reps_}
    fine_rechecks.append({"group": grp["fp"],
                           "fine_fps_distinct": len(fine),
                           "members": reps_})

RESULTS["hunt"] = {
    "pool_size": len(pool),
    "fingerprint_groups_with_ge2_members": sum(1 for v in by_fp.values()
                                               if len(v) >= 2),
    "split_groups_equal_fp_diff_fk": split_groups,
    "coarse_anomalies_same_fk_diff_fp": coarse_anomalies,
    "fine_rechecks": fine_rechecks,
    "seconds": time.time() - t3,
}
RESULTS["meta"] = {"total_seconds": time.time() - t_load,
                   "python": __import__("sys").version,
                   "date": time.strftime("%Y-%m-%d %H:%M:%S %Z")}
dump()
print("HUNT:", json.dumps({k: v for k, v in RESULTS["hunt"].items()
                           if k != "fine_rechecks"}, indent=1), flush=True)
print(f"ALL DONE in {time.time()-t_load:.0f}s -> {OUT}", flush=True)
