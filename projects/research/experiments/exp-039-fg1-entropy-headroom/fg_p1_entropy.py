"""exp-039 / FG-P1 registered executor (prereg de80737, written BEFORE
this run): the H005-P2 entropy-headroom measurement on the frozen
E-FD-027-d 10,000-net ensemble.

Keys per net:
  par_key   = sha256 of the canonical parameter tuple serialization
  func_key  = sha256 of the canonical region JSON (reps.build output)
  type_key  = sha256 of the canonical tropical type key
              (run_fb1b.type_key; PREFIX-2000 only; cache cleared
              per net per error-class-10)
Plug-in entropies over survivors; skips recorded (count + sample of
exception types).  Deterministic; exact Fractions; CPU only.
"""
import importlib.util, os, json, hashlib, time
from fractions import Fraction as F
from collections import Counter

R = "/Users/yannikheizmann/github/research"
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(mod)
    except SystemExit: pass
    return mod

fd27 = _load("fd27", os.path.join(R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp = fd27.rp
reps = fd27.reps
fb = _load("fb", os.path.join(R, "experiments/exp-026-wall-corner-locus-equality/run_fb1b.py"))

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
    if tot == 0: return 0.0
    import math
    return -sum((c/tot) * math.log2(c/tot) for c in counter.values())

t0 = time.time()
par_c, func_c, type_c = Counter(), Counter(), Counter()
skips = Counter()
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
    try:
        region = reps.build(net)["region"]
    except Exception as e:
        skips[type(e).__name__] += 1
        continue
    func_c[sha(region)] += 1
    if n <= 2000:
        fb._dp_cache.clear()
        try:
            tk = fb.type_key(net)
            type_c[sha(tk)] += 1
        except Exception as e:
            skips["TYPEKEY:" + type(e).__name__] += 1

Hp, Hf, Ht = H(par_c), H(func_c), H(type_c)
res = {
    "nets": n, "survivors": sum(func_c.values()),
    "skips": dict(skips),
    "H_par": Hp, "H_func": Hf, "H_type_prefix2000": Ht,
    "distinct_par": len(par_c), "distinct_func": len(func_c),
    "distinct_type": len(type_c),
    "ratio_func_par": Hf / Hp if Hp else None,
    "ratio_type_par": Ht / Hp if Hp else None,
    "top_func_share": func_c.most_common(1)[0][1] / sum(func_c.values()) if func_c else 0,
    "seconds": time.time() - t0,
}
json.dump(res, open("results-fg-p1.json", "w"), indent=1)
print(json.dumps(res, indent=1))
print("P-A (ratio<0.5; strong<=0.35):", res["ratio_func_par"])
print("P-B (H_type < H_func, gap<=1bit):", Ht, "vs", Hf)
print("P-C (top function >=5%):", res["top_func_share"])
