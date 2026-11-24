"""H010 follow-up micro-probe (2026-11-20 evening): identify the
STRUCTURE of the slice's dominant func class (46/295 nets,
bytes_region = 57) — is it the trivial/degenerate (affine) stratum?
Sanctioned seconds-scale; reuses the smoke's frozen stream.
Honest-interpretation purpose: if the head class is affine, the
P2 preview's cheap-bytes direction is partly a triviality
artifact; the prereg's strata decomposition (P3) must exclude
it from the headline regression (record BEFORE the 10k run).
"""
import importlib.util, os, json, hashlib
from fractions import Fraction as F
from collections import Counter

R = "/Users/yannikheizmann/github/research"
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(m)
    except SystemExit: pass
    return m

fd27 = _load("fd27", os.path.join(R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp = fd27.rp
reps = fd27.reps

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x
g = lcg(20261120)
def v(): return F(next(g) % 5 - 2)

def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True,
                                      default=str).encode()).hexdigest()

TOP = "2417dec8a6"  # smoke-results.json top class hash prefix
found = 0
n = 0
while n < 300 and found < 3:
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    n += 1
    net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    try:
        rep = reps.build(net)
    except Exception:
        continue
    if sha(rep["region"]).startswith(TOP):
        region = rep["region"]
        found += 1
        print("representative #%d (net %d): walls=%d pieces=%d bytes=%d"
              % (found, n, len(region["walls"]), region["pieces"],
                 region["bytes"]))
        if found == 1:
            print("  terms sample:", json.dumps(region["terms"],
                                               default=str)[:400])
