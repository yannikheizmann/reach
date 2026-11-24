#!/usr/bin/env python3
"""λ78 follow-up: corrected entropy bounds + exact equality proofs.

1. Regenerate the frozen-sub 2000 nets + fresh 2500 (seed 20261122):
   per-net (fk, fp) saved; H/fk vs H/fp (fp = exact-eval fingerprint
   on [-2,2]^2 step 1/8 => H_fp is a LOWER bound on the true on-box
   function-class entropy; H_fk the frozen measurement, an upper
   bound when canonicity fails by splitting).
2. EXACT function-equality decision for exhibit pairs (vertex test):
   f1 = f2 on the box iff f1-f2 = 0 at every arrangement vertex
   (pairwise intersections of walls1 + walls2 + box edges inside the
   box): f1-f2 is affine on each full-dim cell, continuous, and every
   2D cell's >=3 non-collinear vertices are such intersections.
3. Structural exhibit: the two regions of frozen nets 1 and 389,
   canonically sorted, to show the failure mode.

Serial, exact Fractions, CPU only (nice 20).
"""
import importlib.util, os, json, hashlib, time, math
from fractions import Fraction as F
from itertools import combinations
from collections import Counter, defaultdict

R = "/Users/yannikheizmann/github/research"
OUT = os.path.join(R, "audits/l78-fg-p1-followup-results.json")

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(mod)
    except SystemExit: pass
    return mod

t0 = time.time()
fd27 = _load("fd27", R + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps
print(f"[{time.time()-t0:.1f}s] machinery loaded", flush=True)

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

GRID = [(F(-2) + F(i, 8), F(-2) + F(j, 8))
        for i in range(33) for j in range(33)]

def fp_of(net):
    outs = [str(rp.forward(net, x)[0][0]) for x in GRID]
    return hashlib.sha256("|".join(outs).encode()).hexdigest()

def make_net(g):
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])

def net_n(seed, n):
    g = lcg(seed)
    net = None
    for i in range(1, n + 1):
        net = make_net(g)
    return net

# ---- exact vertex-test equality --------------------------------------
BOXLINES = [(F(1), F(0), F(2)), (F(-1), F(0), F(2)),
            (F(0), F(1), F(2)), (F(0), F(-1), F(2))]

def line_point(p1, p2):
    (a1, b1, c1), (a2, b2, c2) = p1, p2
    det = a1 * b2 - a2 * b1
    if det == 0: return None
    x = (b1 * c2 - b2 * c1) / det
    y = (a2 * c1 - a1 * c2) / det
    return (x, y)

def in_box(p):
    return all(abs(v) <= 2 for v in p)

def walls_of(net):
    return [tuple(w) for w in reps.build(net)["region"]["walls"]]

def exactly_equal(n1, n2, w1=None, w2=None):
    """Exact decision: f1 == f2 on [-2,2]^2 (vertex test)."""
    if w1 is None: w1 = walls_of(n1)
    if w2 is None: w2 = walls_of(n2)
    lines = list(set(w1) | set(w2)) | set(BOXLINES)
    seen = set()
    for p, q in combinations(lines, 2):
        pt = line_point(p, q)
        if pt is None or pt in seen or not in_box(pt):
            continue
        seen.add(pt)
        if rp.forward(n1, pt)[0][0] != rp.forward(n2, pt)[0][0]:
            return False, pt
    return True, len(seen)

RES = {"groups": [], "exhibits": {}, "stats": {}}

# ---- regenerate per-net (fk, fp) ---------------------------------------
def collect(seed, count, label):
    g = lcg(seed)
    recs = []
    for n in range(1, count + 1):
        net = make_net(g)
        try:
            region = reps.build(net)["region"]
        except AssertionError:
            continue
        recs.append({"n": n, "fk": sha(region),
                     "fp": fp_of(net)})
        if n % 500 == 0:
            print(f"[{time.time()-t0:.0f}s] {label} {n}/{count}",
                  flush=True)
    return recs

sub = collect(20261120, 2000, "frozen-sub")
fr = collect(20261122, 2500, "fresh")
allr = ([dict(r, src="frozen-sub") for r in sub] +
        [dict(r, src="fresh") for r in fr])

def stats(recs):
    fk_c = Counter(r["fk"] for r in recs)
    fp_c = Counter(r["fp"] for r in recs)
    Hp = H(Counter(r["n"] for r in recs))  # uniform over survivors
    # H_par over the FULL cohort (incl. skips) is log2(count); report
    # par side as log2(cohort) to mirror the frozen convention.
    return {
        "nets_evaluated": len(recs),
        "distinct_fk": len(fk_c), "distinct_fp": len(fp_c),
        "H_fk": H(fk_c), "H_fp": H(fp_c),
        "top_fk_share": fk_c.most_common(1)[0][1] / len(recs),
        "top_fp_share": fp_c.most_common(1)[0][1] / len(recs),
        "top_fk_count": fk_c.most_common(1)[0][1],
        "top_fp_count": fp_c.most_common(1)[0][1],
    }

s_sub = stats(sub)
s_sub["H_par_cohort"] = math.log2(2000)
s_sub["ratio_fk"] = s_sub["H_fk"] / s_sub["H_par_cohort"]
s_sub["ratio_fp"] = s_sub["H_fp"] / s_sub["H_par_cohort"]
s_fr = stats(fr)
s_fr["H_par_cohort"] = math.log2(2500)
s_fr["ratio_fk"] = s_fr["H_fk"] / s_fr["H_par_cohort"]
s_fr["ratio_fp"] = s_fr["H_fp"] / s_fr["H_par_cohort"]
s_all = stats(allr)
RES["stats"] = {"frozen_sub": s_sub, "fresh": s_fr, "pool": s_all}
print("STATS:", json.dumps(RES["stats"], indent=1), flush=True)
json.dump(RES, open(OUT, "w"), indent=1, default=str)

# ---- exact verification of split groups --------------------------------
by_fp = defaultdict(list)
for r in allr:
    by_fp[r["fp"]].append(r)
splits = [(fpv, m) for fpv, m in by_fp.items()
          if len({x["fk"] for x in m}) > 1]
splits.sort(key=lambda kv: -len(kv[1]))
print(f"split groups: {len(splits)}", flush=True)

verified = 0
refuted = 0
for fpv, members in splits[:12]:
    rep = members[0]
    n_rep = net_n(20261120 if rep["src"] == "frozen-sub" else 20261122,
                  rep["n"])
    w_rep = walls_of(n_rep)
    detail = {"fp": fpv[:16], "size": len(members),
              "distinct_fk": len({x["fk"] for x in members}),
              "pair_results": []}
    for m in members[1:12]:
        n_m = net_n(20261120 if m["src"] == "frozen-sub" else 20261122,
                    m["n"])
        eq, info = exactly_equal(n_rep, n_m, w_rep)
        detail["pair_results"].append(
            {"vs": (m["src"], m["n"]), "exactly_equal": eq,
             "witness": str(info) if not eq else info})
        if eq: verified += 1
        else: refuted += 1
    RES["groups"].append(detail)
    json.dump(RES, open(OUT, "w"), indent=1, default=str)
    print(f"group {fpv[:8]} size {len(members)}: "
          f"verified {sum(1 for p in detail['pair_results'] if p['exactly_equal'])}"
          f"/{len(detail['pair_results'])}", flush=True)

RES["exact_summary"] = {
    "pairs_exact_equal": verified, "pairs_found_different": refuted,
    "note": "pairs are (representative, member) within equal-fp groups; "
            "exactly_equal uses the arrangement-vertex test on the box"}

# ---- structural exhibit: frozen nets 1 vs 389 --------------------------
n1 = net_n(20261120, 1)
n389 = net_n(20261120, 389)
r1 = reps.build(n1)["region"]
r389 = reps.build(n389)["region"]
eq, info = exactly_equal(n1, n389)
RES["exhibits"]["nets_1_vs_389"] = {
    "exactly_equal": eq, "vertices_tested": info,
    "region_1": {"pieces": r1["pieces"],
                 "walls": [[str(c) for c in w] for w in r1["walls"]],
                 "terms": [[str(t[0][0]), str(t[0][1]), str(t[1])]
                           for t in r1["terms"]],
                 "table": {str(k): v for k, v in r1["table"].items()}},
    "region_389": {"pieces": r389["pieces"],
                   "walls": [[str(c) for c in w] for w in r389["walls"]],
                   "terms": [[str(t[0][0]), str(t[0][1]), str(t[1])]
                             for t in r389["terms"]],
                   "table": {str(k): v for k, v in r389["table"].items()}},
    "same_sorted_terms": sorted([str(t) for t in r1["terms"]]) ==
                        sorted([str(t) for t in r389["terms"]]),
    "same_sorted_walls": sorted([str(w) for w in r1["walls"]]) ==
                         sorted([str(w) for w in r389["walls"]]),
    "same_fk": sha(r1) == sha(r389),
}
json.dump(RES, open(OUT, "w"), indent=1, default=str)
print("EXHIBIT 1 vs 389: equal:", eq,
      "| same sorted terms:",
      RES["exhibits"]["nets_1_vs_389"]["same_sorted_terms"],
      "| same sorted walls:",
      RES["exhibits"]["nets_1_vs_389"]["same_sorted_walls"],
      "| same fk:", RES["exhibits"]["nets_1_vs_389"]["same_fk"],
      flush=True)
print(f"ALL DONE {time.time()-t0:.0f}s -> {OUT}", flush=True)
