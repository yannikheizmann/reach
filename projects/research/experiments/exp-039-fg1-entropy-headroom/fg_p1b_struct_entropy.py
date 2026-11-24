"""exp-039 / FG-P1b registered executor (prereg
knowledge/frontiers/FG/PREREGISTRATION-FG-P1b.md, frozen commit
27aedac BEFORE this run): the struct-type entropy ordering — FG-P1's
untested P-B with the exp-022 struct_key (the [2,2,2,1] type
machinery).

Keys per net (SAME ensemble, SAME order as FG-P1: LCG seed 20261120,
10,000 nets, values F(next(g) % 5 - 2)):
  par_key    = sha256 of the canonical parameter tuple (FG-P1 verbatim)
  func_key   = sha256 of the canonical region JSON (reps.build; FG-P1
               verbatim — recomputed so per-net cross-tabs are possible)
  struct_key = sha256 of e22.struct_key(e15.structure(net))

NOT LAUNCHED YET at write time: QUEUED behind the user's serial
compute policy (launch only when the watcher queue
audits/serial-resume.log is drained).
"""
import importlib.util, os, json, hashlib, time, math
from fractions import Fraction as F
from collections import Counter

R = "/Users/yannikheizmann/github/research"
HERE = os.path.join(R, "experiments/exp-039-fg1-entropy-headroom")
OUT = open(os.path.join(HERE, "run-output-fg-p1b.txt"), "w", buffering=1)


def log(s):
    OUT.write(s + "\n")
    print(s)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps
e15 = _load("e15", os.path.join(
    R, "experiments/exp-015-admissible-sign-census/run_exp015.py"))
e22 = _load("probe_e22", os.path.join(
    R, "experiments/exp-022-general-unit-walls/probe.py"))
log("machinery loaded (rp/reps via run_fd27; e15.structure; e22.struct_key)")


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


g = lcg(20261120)
def v(): return F(next(g) % 5 - 2)


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def H(counter):
    tot = sum(counter.values())
    if tot == 0:
        return 0.0
    return -sum((c / tot) * math.log2(c / tot) for c in counter.values())


t0 = time.time()
par_c, func_c, struct_c = Counter(), Counter(), Counter()
skips = Counter()
rows = []          # per-net (n, par_key, func_key or None, struct_key)
n = 0
while n < 10000:
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    n += 1
    net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    pk = sha([[[str(x) for x in r] for r in W1], [str(x) for x in b1],
              [[str(x) for x in r] for r in W2], [str(x) for x in b2],
              [str(x) for x in outw]])
    par_c[pk] += 1
    fk = None
    try:
        region = reps.build(net)["region"]
        fk = sha(region)
        func_c[fk] += 1
    except Exception as e:
        skips[type(e).__name__] += 1
    try:
        sk = sha(e22.struct_key(e15.structure(net)))
        struct_c[sk] += 1
    except Exception as e:
        skips["STRUCTKEY:" + type(e).__name__] += 1
        sk = None
    rows.append({"n": n, "par": pk, "func": fk, "struct": sk})
    if n % 1000 == 0:
        log(f"  ... {n}/10000 ({time.time() - t0:.0f}s, skips: {dict(skips)})")

# ---- P-B1: coarsening theorem check (survivors only, struct present) --
by_func = {}
for r in rows:
    if r["func"] is not None and r["struct"] is not None:
        by_func.setdefault(r["func"], set()).add(r["struct"])
split_classes = {f: ss for f, ss in by_func.items() if len(ss) > 1}
n_func_classes = len(by_func)
n_split = len(split_classes)
exhibit = None
if split_classes:
    f0 = sorted(split_classes)[0]
    ex_nets = [r["n"] for r in rows if r["func"] == f0]
    exhibit = {"func_key": f0, "struct_keys": sorted(split_classes[f0]),
               "nets": ex_nets[:6]}

# ---- same-struct-different-function (the converse; reported) -----------
by_struct = {}
for r in rows:
    if r["func"] is not None and r["struct"] is not None:
        by_struct.setdefault(r["struct"], set()).add(r["func"])

Hp, Hf, Hs = H(par_c), H(func_c), H(struct_c)
res = {
    "nets": n,
    "survivors": sum(func_c.values()),
    "skips": dict(skips),
    "H_par": Hp, "H_func": Hf, "H_struct": Hs,
    "distinct_par": len(par_c), "distinct_func": len(func_c),
    "distinct_struct": len(struct_c),
    "ratio_func_par": Hf / Hp if Hp else None,
    "ratio_struct_func": Hs / Hf if Hf else None,
    "ratio_struct_par": Hs / Hp if Hp else None,
    "PB1_func_classes": n_func_classes,
    "PB1_split_classes": n_split,
    "PB1_exhibit": exhibit,
    "PB3_top_struct_share":
        (struct_c.most_common(1)[0][1] / sum(struct_c.values()))
        if struct_c else 0,
    "struct_classes_with_multiple_funcs":
        sum(1 for fs in by_struct.values() if len(fs) > 1),
    "seconds": time.time() - t0,
}
with open(os.path.join(HERE, "results-fg-p1b.json"), "w") as fh:
    json.dump(res, fh, indent=1)
with open(os.path.join(HERE, "keys-fg-p1b.json"), "w") as fh:
    json.dump(rows, fh)
print(json.dumps(res, indent=1))
log("P-B1 (coarsening): split function classes "
    f"{n_split}/{n_func_classes}")
log("P-B2 (ratio_struct_func; <0.5 strong, <1 weak, >=1 refuted): "
    f"{res['ratio_struct_func']}")
log("P-B3: top struct share "
    f"{res['PB3_top_struct_share']}, distinct struct {res['distinct_struct']}")
log(f"done ({res['seconds']:.0f}s)")
