#!/usr/bin/env python3
"""exp-039 INTEGRITY SWEEP — frozen procedure 2026-11-21 (before any
run; fires when the exp-042 run drains — heavy serial, ONE at a
time, nice 19, single process).

Motivation (λ92 adjudication, STATE 2026-11-21 late, commit 5d5af51):
reps.build's restricted adjacency (reps.py:185-188 one-bit filter;
reps.py:198 _hamming1_pairs) misses legitimate same-term edges on
coincidence strata (regime-B proportional-distinct forms; level-1
coincident rows), and the A!=B faces build SILENTLY with missing
walls -> functionally corrupt region JSONs. Estimated 250-350 of the
9,860 FG-P1b census "survivors" carry corrupt func_keys. Exact count:

  S1. Reproduce the FG-P1b LCG stream (seed 20261120; draw order
      W1,b1,W2,b2,outw; values F(x%5-2)); sha-par_key every net and
      byte-match ALL 10,000 vs keys-fg-p1b.json (abort on mismatch).
      Rebuilt func_keys must byte-match the stored func on every
      survivor (determinism fidelity).
  S2. Build skips cross-checked == the 140 stored null-func rows.
  S3. Per survivor: exact reps.grid_check on the net's OWN certified
      box [-M,M]^2 (tropics.certified_box), rational step 1/2,
      routed vs net evaluation, exact Fractions. corrupt = any fail.
  S4. Recompute plug-in H_func/H_par with corrupt survivors excluded
      from BOTH histograms (clean like-for-like subset) + ratio; the
      with-corrupt values reproduce the census's originals
      (validation).
  S5. Write audits/scratch-l92/integrity-sweep-results.json.
Landing gets orchestrator first-hand verification (§28).
"""
import importlib.util, json, hashlib, math, os, time
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

fd27 = _load("fd27", os.path.join(
    R, "experiments/exp-027-reduced-wall-dags/run_fd27.py"))
rp, reps = fd27.rp, fd27.reps
tropics = _load("tropics", os.path.join(
    R, "experiments/exp-017-tropical-sizes-probe/tropics.py"))

def sha(obj):
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2**32)
        yield x

def H(counter):
    tot = sum(counter.values())
    return -sum((c / tot) * math.log2(c / tot) for c in counter.values()) \
        if tot else 0.0

t0 = time.time()
rows = json.load(open(os.path.join(
    R, "experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json")))
assert len(rows) == 10000 and all(
    r["n"] == i + 1 for i, r in enumerate(rows))
stored_skip = {r["n"] for r in rows if r["func"] is None}
assert len(stored_skip) == 140

g = lcg(20261120)
def v(): return F(next(g) % 5 - 2)

par_c, par_c_clean = Counter(), Counter()
func_c, func_c_clean = Counter(), Counter()
skips, corrupt = [], []
par_match = func_match = 0
for n in range(1, 10001):
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    net = rp.Net([2, 2, 2, 1],
                 [(W1, b1), (W2, b2), ([outw], [F(0)])])
    row = rows[n - 1]
    pk = sha([[[str(x) for x in r] for r in W1],
              [str(x) for x in b1],
              [[str(x) for x in r] for r in W2],
              [str(x) for x in b2], [str(x) for x in outw]])
    par_c[pk] += 1
    if row["par"] == pk:
        par_match += 1
    else:
        print(f"FATAL: par_key mismatch at n={n}", flush=True)
        raise SystemExit(1)
    try:
        rep = reps.build(net)
    except Exception:
        skips.append(n)
        continue
    fk = sha(rep["region"])
    func_c[fk] += 1
    if row["func"] == fk:
        func_match += 1
    # DATED FIX 2026-11-21 (orchestrator): caught by sweep-check.py's
    # spot-machinery selftest BEFORE the sweep fired. tropics.certified_box
    # returns (constraints_list, M); the original unpacking "M, _ ="
    # was inverted and would crash at the FIRST survivor with
    # TypeError: bad operand type for unary -: 'list'. Semantics
    # UNCHANGED: the grid check still runs on the same [-M, M]^2 box,
    # step 1/2, exact Fractions (S3 as frozen). The S1-S5 procedure is
    # otherwise untouched.
    _, M = tropics.certified_box(net)
    fails = reps.grid_check(net, rep, F(-M), F(M), F(1, 2))
    if fails:
        corrupt.append({
            "n": n, "M": M, "n_fails": len(fails),
            "first": [
                [[str(c) for c in x],
                 (str(got) if got is not None else None), str(want)]
                for (x, got, want) in fails[:3]]})
    else:
        par_c_clean[pk] += 1
        func_c_clean[fk] += 1
    if n % 500 == 0:
        print(f"... {n}/10000 skips={len(skips)} "
              f"corrupt={len(corrupt)} {round(time.time()-t0)}s",
              flush=True)

assert skips and set(skips) == stored_skip, \
    (len(skips), len(stored_skip))
res = {
    "seconds": time.time() - t0,
    "par_match": par_match, "func_match": func_match,
    "n_skips": len(skips), "n_corrupt": len(corrupt),
    "n_clean": 10000 - len(skips) - len(corrupt),
    "corrupt": corrupt,
    "H_func_withcorrupt": H(func_c), "H_par_withcorrupt": H(par_c),
    "distinct_func_withcorrupt": len(func_c),
    "distinct_par_withcorrupt": len(par_c),
    "H_func_clean": H(func_c_clean), "H_par_clean": H(par_c_clean),
    "distinct_func_clean": len(func_c_clean),
    "distinct_par_clean": len(par_c_clean),
    "ratio_func_par_clean": (H(func_c_clean) / H(par_c_clean)
                             if H(par_c_clean) else None),
    "ratio_func_par_withcorrupt": (H(func_c) / H(par_c)
                                   if H(par_c) else None),
}
out = os.path.join(HERE, "integrity-sweep-results.json")
# DATED FIX 2026-11-21 (late night; orchestrator, at the first sweep
# run's crash): the full 10,000-net scan completed (140 skips, 247
# corrupt per the preserved log sweep-run-output-crash1.txt) but the
# final json.dump raised TypeError: Object of type Fraction is not
# JSON serializable (the corrupt records' "M" field and the entropy/
# ratio fields carry Fractions), losing all per-record data. Fix: a
# targeted default handler (Fractions -> exact strings, the house
# convention; anything else raises LOUDLY, never silently coerced) +
# an atomic write (tmp + rename) so a partial dump can never shadow a
# good one. The S1-S5 procedure, counters, and record semantics are
# UNTOUCHED. The crashed run's printed counts (skips=140, corrupt=247)
# now double as the re-run's determinism expectation: the re-run MUST
# reproduce 140/247 exactly (exact-Fraction machinery).
def _json_default(o):
    if isinstance(o, F):
        return str(o)
    raise TypeError(f"unserializable object: {type(o).__name__}")
tmp = out + ".tmp"
with open(tmp, "w") as fh:
    json.dump(res, fh, indent=1, default=_json_default)
os.replace(tmp, out)
summary = {k: v for k, v in res.items() if k != "corrupt"}
print(json.dumps(summary, indent=1))
print("DONE", round(time.time() - t0, 1), "s ->", out)
