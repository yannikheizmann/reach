#!/usr/bin/env python3
# lambda75 item (i),(ii),(iii),(v) + data-level cross-checks from results-run3.json
# EXACT arithmetic (integers/Fractions) throughout — all stored quantities are
# integers or exact rationals; no floats needed except printing.
import json
from fractions import Fraction as F
from math import comb

J = json.load(open(
    "experiments/exp-024-trained-net-scale-probe/results/results-run3.json"))
tr, rn = J["trained"], J["random"]
ARCHS = [[2, 2, 3, 1], [2, 3, 2, 1], [2, 4, 2, 1]]

assert len(tr) == 36 and len(rn) == 9 and J["attrition"] == []
print("survivors: trained %d, random %d, attrition %d" %
      (len(tr), len(rn), len(J["attrition"])))

# ---------- item (i): H-A per-architecture falsifier counts from RAW records
fals_W = {"a0": 0, "a1": 0, "a2": 0}   # by the REGISTERED W thresholds
fals_ops = {"a0": 0, "a1": 0, "a2": 0}  # by ops_REGION >= ops_NET
ops_wins = 0
maxW_trained = 0
for tag, r in sorted(tr.items()):
    ai = ARCHS.index(r["sizes"])
    thr = 8 if ai == 2 else 6
    if r["W"] >= thr:
        fals_W[f"a{ai}"] += 1
    if not r["ops_region_lt_ops_net"]:
        fals_ops[f"a{ai}"] += 1
    else:
        ops_wins += 1
    maxW_trained = max(maxW_trained, r["W"])
print("\n(i) falsifiers by registered W thresholds (W>=6/6/8):", fals_W)
print("(i) falsifiers by ops_REGION >= ops_NET:            ", fals_ops)
print("(i) ops_REGION < ops_NET wins: %d/36 (README claims 20/36)" % ops_wins)
print("(i) max W over TRAINED nets: %d (README H-A para says 'Max W observed: 17'; "
      "17 is the RANDOM net rnd-a2-s2's W)" % maxW_trained)
# equivalence check: ops win <=> 5W+5 < ops_net, and stored ops_region == 5W+5
bad = [t for t, r in tr.items()
       if r["ops_region"] != 5 * r["W"] + 5
       or r["ops_region_lt_ops_net"] != (5 * r["W"] + 5 < r["ops_net"])]
print("(i) ops_region==5W+5 and win-flag consistent for all 36 trained:",
      not bad, bad[:3])

# ---------- item (ii): H-B win fraction, exact, over full survivor set
def wins_bytes(r):  # registered boundary: 16*3*(P+W)+2^W+8 < 16*#p+16
    return 16 * 3 * (r["P"] + r["W"]) + 2 ** r["W"] + 8 < 16 * r["params"] + 16

tr_wins = sum(1 for r in tr.values() if wins_bytes(r))
rn_wins = sum(1 for r in rn.values() if wins_bytes(r))
flag_ok = all(r["region_wins_bytes"] == wins_bytes(r)
              for r in list(tr.values()) + list(rn.values()))
frac = F(tr_wins, 36)
print("\n(ii) trained win-fraction (exact): %d/36 = %s ≈ %.4f "
      "(README claims 0.278)" % (tr_wins, frac, float(frac)))
print("(ii) random control wins: %d/9 (README claims 0/9)" % rn_wins)
print("(ii) stored region_wins_bytes flags match boundary recomputation:",
      flag_ok)

# ---------- item (iii): H-C medians + sub-censuses, exact
def med(vals):
    s = sorted(vals)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2

# recompute R/2^m EXACTLY from raw R and m (not the stored float)
med_tr = med([F(r["R"], 2 ** r["m"]) for r in tr.values()])
med_rn = med([F(r["R"], 2 ** r["m"]) for r in rn.values()])
print("\n(iii) median R/2^m trained (exact):", med_tr, float(med_tr))
print("(iii) median R/2^m random  (exact):", med_rn, float(med_rn))
print("(iii) trained < random:", med_tr < med_rn)

sub_ao = F(sum(1 for r in tr.values()
               if r["always_on"] or r["always_off"]), 36)
sub_dup = F(sum(1 for r in tr.values() if r["duplicate_mask"]), 36)
sub_dead = F(sum(1 for r in tr.values() if r["dead_units"]), 36)
print("(iii) trained sub-censuses (exact): always-on/off %s=%.4f "
      "(bar >= 0.30: %s); duplicate %s=%.4f (bar >= 0.50: %s); "
      "dead %s=%.4f (bar >= 0.30: %s)" %
      (sub_ao, float(sub_ao), sub_ao >= F(3, 10),
       sub_dup, float(sub_dup), sub_dup >= F(1, 2),
       sub_dead, float(sub_dead), sub_dead >= F(3, 10)))
r_ao = sum(1 for r in rn.values() if r["always_on"] or r["always_off"])
r_dup = sum(1 for r in rn.values() if r["duplicate_mask"])
r_dead = sum(1 for r in rn.values() if r["dead_units"])
print("(iii) random sub-censuses: always-on/off %d/9, duplicate %d/9, "
      "dead %d/9" % (r_ao, r_dup, r_dead))

# ---------- item (v): drift values
dmax_tr = max(r["drift_f"] for r in tr.values())
dmax_rn = max(r["drift_f"] for r in rn.values())
dexact = [F(r["drift"]) for r in tr.values()]  # stored exact Fractions
print("\n(v) max drift trained: %.6f (exact max Fraction = %s)" %
      (dmax_tr, max(dexact)))
print("(v) max drift random: %.3e (all tiny float-eval noise)" % dmax_rn)
print("(v) all drifts <= 1/16 =", all(F(r["drift"]) <= F(1, 16)
                                      for r in list(tr.values()) + list(rn.values())))
print("(v) README gloss 'all <= 0.029': strictly true?", dmax_tr <= 0.029,
     "(actual max 0.029419 -> true only to 3dp rounding)")

# ---------- data-level H-D(iii) + cells sanity over ALL 45 survivors
bad_iii = [t for t, r in list(tr.items()) + list(rn.items())
           if r["P"] > r["sum_c"]]
print("\n(H-D(iii) data-level) P <= sum_c for all 45 survivors:", not bad_iii,
      bad_iii[:3])
# k_max consistency: k_max <= each arch's max possible live forms
# (sanity only; full per-parent recompute in rebuild script)
bad_km = [t for t, r in list(tr.items()) + list(rn.items())
          if not (0 <= r["k_max"] <= r["sizes"][2])]
print("(sanity) 0 <= k_max <= h2 for all 45:", not bad_km)

# ---------- item (vi) data: 9 checks per net enumeration from the CODE
# census_net contains exactly 9 check() calls: 3 §2-model, H-D i/ii/iii,
# equivalence, drift, R<=n_cells. G-1: 3 picks x 8 + 2 smokes x 2 = 28.
print("\n(vi) expected total = 28 + 9*45 + 2 =", 28 + 9 * 45 + 2)
