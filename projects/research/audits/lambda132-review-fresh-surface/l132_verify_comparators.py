#!/usr/bin/env python3
"""λ132 — own-code re-derivation of H019's six exp-042 landing comparators.

Frozen column (λ105 complete-only):   universe 3,737/7,754; LL 3,737/7,396;
fully-live 2,734/4,644.
Extended column (λ121 C5, all-clean): universe 3,902/8,821; LL 3,902/8,216;
fully-live 2,805/4,943.
Sources: λ105 census-records.jsonl (clean, complete(), flat_rich) ⋈
λ114 atlas-join.json (L1, n_dead, n_const_rows).
"""
import json
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"

recs = []
with open(f"{ROOT}/audits/lambda105-census-base-rate/census-records.jsonl") as f:
    for line in f:
        recs.append(json.loads(line))
atlas = {r["net"]: r for r in json.load(open(f"{ROOT}/audits/lambda114-stratum-atlas/atlas-join.json"))}

def complete(r):
    cc = r["census"]
    oc = cc["oracle_check"]
    return (cc["n_anomalous_subseg"] == 0
            and cc["n_undetermined_walls"] == 0
            and not cc["origin_violations"]
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not cc["census_box_exceeds_certified"])

clean = [r for r in recs if r["status"] == "ok" and not r["stratum"]["flagged"]]
print("clean:", len(clean))
compc = [r for r in clean if complete(r)]
print("complete-clean:", len(compc))

def flat(r):
    return bool(r["census"]["flat_rich"])

def LL(r):
    return atlas[r["net"]]["L1"] == "LL"

def flive(r):
    a = atlas[r["net"]]
    return LL(r) and a["n_dead"] == 0 and a["n_const_rows"] == 0

def frac(num, den):
    return f"{num}/{den} = {float(F(num, den)):.5f}"

print()
print("FROZEN column (complete-only, denominator", len(compc), "):")
print("  universe:", frac(sum(1 for r in compc if flat(r)), len(compc)), "(expect 3737/7754 = 0.4819)")
llc = [r for r in compc if LL(r)]
print("  LL stratum:", frac(sum(1 for r in llc if flat(r)), len(llc)), "(expect 3737/7396 = 0.5053)")
flc = [r for r in compc if flive(r)]
print("  fully-live:", frac(sum(1 for r in flc if flat(r)), len(flc)), "(expect 2734/4644 = 0.5887)")

print()
print("EXTENDED column (all-clean, denominator", len(clean), "):")
print("  universe:", frac(sum(1 for r in clean if flat(r)), len(clean)), "(expect 3902/8821 = 0.44235)")
lla = [r for r in clean if LL(r)]
print("  LL stratum:", frac(sum(1 for r in lla if flat(r)), len(lla)), "(expect 3902/8216 = 0.47493)")
fla = [r for r in clean if flive(r)]
print("  fully-live:", frac(sum(1 for r in fla if flat(r)), len(fla)), "(expect 2805/4943 = 0.56747)")

print()
print("6.2× gap arithmetic: 0.44235/0.07143 =", float(F(3902, 8821) / F(1, 14)), "(prompt: ≈ 6.19)")
print("tightest extended comparator:", float(F(3902, 8821)), "; measured:", float(F(1, 14)))
print("measured below EVERY comparator in EVERY column:",
      all(F(1, 14) < F(n, d) for (n, d) in [(3737, 7754), (3737, 7396), (2734, 4644),
                                            (3902, 8821), (3902, 8216), (2805, 4943)]))
