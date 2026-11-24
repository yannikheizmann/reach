#!/usr/bin/env python3
"""Power-update re-analysis of the 8 candidate hypotheses + 4 new patterns
on the EXPANDED cohort (37 resolved rungs) from the 288-line snapshot.

Reads:  reanalysis-parsed.json (produced by reanalysis-parse.py)
Exact arithmetic via fractions.Fraction throughout; Pearson r in float.
"""
import json, math, statistics
from fractions import Fraction

BASE = "/Users/yannikheizmann/github/research/audits/scratch-exp038-landing/"
data = json.load(open(BASE + "reanalysis-parsed.json"))
nets = data["nets"]

# ---------- flatten resolved rungs ----------
rungs = []          # one dict per RESOLVED rung
for n in nets:
    for ri, r in enumerate(n["rungs"]):
        if not r["resolved"]:
            continue
        rungs.append({
            "net": n["net"], "rung": ri + 1, "walls": n["walls"],
            "triples": n["triples"], "forms": r["forms"], "atoms": r["atoms"],
            "iters": r["iters"], "cellwise": r["cellwise"],
            "weights": r["cert"]["weights"],
            "d2_min": Fraction(r["loc"]["d2_min"]),
            "d2_median": Fraction(r["loc"]["d2_median"]),
            "mass": Fraction(r["loc"]["mass"]),
            "l_form": r["forms_line"], "l_cert": r["cert"]["line"],
            "l_loc": r["loc"]["line"],
            "l_iters": [it["line"] for it in r["iters"]],
        })
assert len(rungs) == 37, len(rungs)
by_net = {}
for rg in rungs:
    by_net.setdefault(rg["net"], []).append(rg)
both_nets = {k: v for k, v in by_net.items() if len(v) == 2}   # 18 nets
assert len(both_nets) == 18 and len(by_net) == 19

def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    return sxy / math.sqrt(sxx * syy)

def sec(rg):        # cumulative seconds at resolution (final iter line)
    return rg["iters"][-1]["sec"]

# =====================================================================
print("=" * 70)
print("COHORT: %d resolved rungs; %d nets with both rungs; rand18-r2 mid-flight (excluded)" % (len(rungs), len(both_nets)))

# ---------------- H1: P-addition law ----------------
print("\n--- H1  P(k+1) = P(k) + fails(k) for every consistent iter k ---")
law_ok = law_bad = inj_ok = inj_bad = 0
bad_list, inj_list = [], []
for rg in rungs:
    its = rg["iters"]
    for i, it in enumerate(its[:-1]):           # iter i consistent -> iter i+1
        if it["type"] != "consistent":
            continue
        nxt = its[i + 1]
        gap = nxt["pts"] - it["pts"]
        injected = any(rg["cellwise"] and it["line"] < cw["line"] < nxt["line"] for cw in rg["cellwise"])
        if injected:
            # injection pair: law may be violated by cell-wise-False injection
            if gap == it["fails"]:
                inj_ok += 1
            else:
                inj_bad += 1
                inj_list.append((rg["net"], rg["rung"], it["line"], nxt["line"], gap, it["fails"]))
        else:
            if gap == it["fails"]:
                law_ok += 1
            else:
                law_bad += 1
                bad_list.append((rg["net"], rg["rung"], it["line"], nxt["line"], gap, it["fails"]))
tot_pairs = law_ok + law_bad + inj_ok + inj_bad
print(f"consistent->next pairs total: {tot_pairs}")
print(f"  pure-law pairs:  {law_ok}/{law_ok+law_bad} hold exactly")
print(f"  cell-wise-injection pairs: {inj_ok} still hold, {inj_bad} differ")
for b in bad_list:
    print(f"  VIOLATION(no cellwise): {b[0]} r{b[1]} lines {b[2]}->{b[3]}: gap={b[4]} fails={b[5]}")
for b in inj_list:
    print(f"  injection delta: {b[0]} r{b[1]} lines {b[2]}->{b[3]}: gap={b[4]} fails={b[5]} extra={b[4]-b[5]}")

# ---------------- H2: cross-rung d2_min monotone ----------------
print("\n--- H2  d2_min(r2) <= d2_min(r1) per net ---")
sat, viol = [], []
for k, v in sorted(both_nets.items()):
    r1, r2 = v
    if r2["d2_min"] <= r1["d2_min"]:
        sat.append(k)
    else:
        viol.append((k, str(r1["d2_min"]), str(r2["d2_min"]), r1["l_loc"], r2["l_loc"]))
print(f"hold: {len(sat)}/{len(both_nets)}; violate: {len(viol)}")
for net, a, b, l1, l2 in viol:
    print(f"  VIOLATION: {net}: d2_min r1={a} (line {l1}) > r2={b} (line {l2})? -> r2>r1: FALSIFIED here")

# ---------------- H3: cert weights vs complexity ----------------
print("\n--- H3  certificate weights vs complexity (per rung, n=37) ---")
W  = [r["walls"] for r in rungs]
T  = [r["triples"] for r in rungs]
F  = [r["forms"] for r in rungs]
A  = [r["atoms"] for r in rungs]
Wt = [r["weights"] for r in rungs]
Wa = [r["weights"] / r["atoms"] for r in rungs]   # sparsity ratio
for name, xs in [("walls", W), ("triples", T), ("forms", F), ("atoms", A)]:
    print(f"  r(weights, {name}) = {pearson(xs, Wt):+.3f}   r(weights/atoms, {name}) = {pearson(xs, Wa):+.3f}")
print(f"  collinearity r(walls, triples) = {pearson(W, T):+.3f}   r(walls, forms) = {pearson(W, F):+.3f}   r(forms, atoms) = {pearson(F, A):+.3f}")

# ---------------- H4: iter-1 rank predictor ----------------
print("\n--- H4  iter-1 rank (289-pt grid) vs atoms ---")
r1r = [r["iters"][0]["rank"] for r in rungs]
fin = [r["iters"][-1]["rank"] for r in rungs]
print(f"  r(iter1_rank, atoms) = {pearson(A, r1r):+.3f}  (n=37; prior was 0.812 at n=23)")
print(f"  r(iter1_rank, walls) = {pearson(W, r1r):+.3f}   r(iter1_rank, forms) = {pearson(F, r1r):+.3f}")
ub = sum(1 for a, b in zip(r1r, fin) if b <= a)
print(f"  iter1 rank >= final rank (upper bound) in {ub}/37 rungs; final>iter1 in {37-ub}/37")

# ---------------- H5: collapse-spike-break ----------------
print("\n--- H5  fails<=5 within 2 consistent iterations of resolution (strict) ---")
hits = []
for rg in rungs:
    cons = [it for it in rg["iters"] if it["type"] == "consistent"]
    last2 = cons[-2:]
    if any(it["fails"] <= 5 for it in last2):
        hits.append((rg["net"], rg["rung"], [it["line"] for it in last2 if it["fails"] <= 5]))
print(f"  rungs with spike: {len(hits)}/{len(rungs)} = {100*len(hits)/len(rungs):.1f}%  (prior 6/23 = 26.1%)")
for h in hits:
    print(f"    {h[0]} r{h[1]} (line {h[2]})")

# ---------------- H6: time ~ atoms^2 within nets ----------------
print("\n--- H6  log-log exponent t vs atoms per net (r1->r2 pair) ---")
exps = {}
for k, v in sorted(both_nets.items()):
    r1, r2 = v
    e = math.log(sec(r2) / sec(r1)) / math.log(r2["atoms"] / r1["atoms"])
    exps[k] = e
med = statistics.median(exps.values())
print(f"  per-net exponents (n={len(exps)}): median = {med:.2f}  (prior median 1.94)")
lo = sorted(exps.items(), key=lambda kv: kv[1])
print(f"  min: {lo[0][0]} {lo[0][1]:.2f}   max: {lo[-1][0]} {lo[-1][1]:.2f}")
for k, e in lo:
    print(f"    {k}: {e:+.2f}")
in2 = [e for e in exps.values() if 1.5 <= e <= 2.5]
print(f"  within [1.5, 2.5]: {len(in2)}/{len(exps)}")

# ---------------- H7: iteration count vs W, T, atoms ----------------
print("\n--- H7  iteration count unpredictable from W, T, atoms ---")
K = [len(r["iters"]) for r in rungs]
print(f"  iters per rung: min={min(K)} max={max(K)}")
print(f"  r(iters, walls) = {pearson(W, K):+.3f}   r(iters, triples) = {pearson(T, K):+.3f}   r(iters, atoms) = {pearson(A, K):+.3f}   r(iters, forms) = {pearson(F, K):+.3f}   (n=37)")

# ---------------- H8: degeneracy flags ----------------
print("\n--- H8  d2_min = 0 and mass = 0 flags ---")
zero_min = [(r["net"], r["rung"], r["l_loc"]) for r in rungs if r["d2_min"] == 0]
print(f"  d2_min = 0: {len(zero_min)} -> {zero_min}")
zero_mass = [(r["net"], r["rung"], r["l_loc"], str(r["d2_min"])) for r in rungs if r["mass"] == 0]
print(f"  mass = 0: {len(zero_mass)}")
for net, ri, l, d in zero_mass:
    ok = Fraction(d) > Fraction(1, 16)
    print(f"    {net} r{ri} (loc line {l}): d2_min={d} > 1/16 ? {ok}")
# converse: mass>0 but d2_min>1/16 ?
conv = [(r["net"], r["rung"], str(r["d2_min"]), r["l_loc"]) for r in rungs
        if r["mass"] > 0 and r["d2_min"] > Fraction(1, 16)]
print(f"  converse violations (mass>0 AND d2_min>1/16): {len(conv)} -> {conv}")
bicond_ok = all((r["mass"] == 0) == (r["d2_min"] > Fraction(1, 16)) for r in rungs)
print(f"  biconditional mass=0 <=> d2_min>1/16 holds on all 37 rungs? {bicond_ok}")

# ---------------- P-a: localization rigidity ----------------
print("\n--- P-a  d2_min AND d2_median identical across both rungs ---")
rigid, min_only = [], []
for k, v in sorted(both_nets.items()):
    r1, r2 = v
    eq_min = r1["d2_min"] == r2["d2_min"]
    eq_med = r1["d2_median"] == r2["d2_median"]
    if eq_min and eq_med:
        rigid.append((k, r1["walls"], r1["l_loc"], r2["l_loc"]))
    elif eq_min:
        min_only.append((k, r1["walls"]))
print(f"  nets with BOTH d2_min and d2_median identical: {len(rigid)}/{len(both_nets)}")
for k, w, l1, l2 in rigid:
    print(f"    {k} ({w} walls; loc lines {l1},{l2})")
print(f"  nets with d2_min identical but median differing: {len(min_only)} -> {[x[0]+'('+str(x[1])+'w)' for x in min_only]}")

# ---------------- P-b: iter-1 resolutions ----------------
print("\n--- P-b  rungs resolved at iter 1 ---")
it1 = [(r["net"], r["rung"], r["walls"], r["atoms"], r["iters"][0]["line"]) for r in rungs
       if len(r["iters"]) == 1]
print(f"  iter-1-resolved rungs: {len(it1)}/{len(rungs)}  (prior 0/23)")
for net, ri, w, a, l in it1:
    print(f"    {net} r{ri}: {w} walls, {a} atoms (INCONSISTENT at line {l})")
o_atoms = [r["atoms"] for r in rungs if len(r["iters"]) > 1]
o_walls = [r["walls"] for r in rungs if len(r["iters"]) > 1]
i_atoms = [a for _, _, _, a, _ in it1]
i_walls = [w for _, _, w, _, _ in it1]
print(f"  atoms: iter1-resolved mean={statistics.mean(i_atoms):.0f} vs others mean={statistics.mean(o_atoms):.0f}")
print(f"  walls: iter1-resolved {sorted(set(i_walls))} vs others {sorted(set(o_walls))}")
# same-size counterexample check: nets sharing (walls, forms, atoms) per rung
from collections import defaultdict
size = defaultdict(list)
for r in rungs:
    size[(r["walls"], r["forms"], r["atoms"])].append((r["net"], r["rung"], len(r["iters"])))
dups = {k: v for k, v in size.items() if len(v) > 1}
print(f"  identical (walls,forms,atoms) rung-size classes with DIFFERENT iter counts:")
for k, v in sorted(dups.items()):
    if len({x[2] for x in v}) > 1:
        print(f"    {k}: {v}")

# ---------------- P-c: non-localization ----------------
print("\n--- P-c  mass_within_quarter = 0 rungs ---")
nl = [(r["net"], r["rung"], r["l_loc"]) for r in rungs if r["mass"] == 0]
print(f"  count: {len(nl)}/{len(rungs)} -> {nl}")
both_nl = [k for k, v in both_nets.items() if all(r["mass"] == 0 for r in v)]
print(f"  nets with BOTH rungs non-localizing: {both_nl}")

# ---------------- P-d: d2_min = 0 instances ----------------
print("\n--- P-d  d2_min = 0 instances (verbatim values) ---")
for net, ri, l in zero_min:
    rg = [r for r in rungs if r["net"] == net and r["rung"] == ri][0]
    print(f"  {net} r{ri} (loc line {l}): d2_min=0, d2_median={rg['d2_median']}, mass={rg['mass']}")
