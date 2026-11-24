#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ144 duty 2 + duty 4 — INDEPENDENT rebuild of the post-repair func
column + the H arithmetic. My own implementation (NOT a call of the
executor's assemble_postrepair_column.py). Exact strings everywhere in
decision paths; floats ONLY for the Shannon entropies (inherently
irrational; F3 tolerance 1e-9) and fractions derived from them.
"""
import json
import hashlib
import math
import re
import os
from collections import Counter
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
EXP = R + "/experiments/exp-043-h007-decoration-gap"

FG = json.load(open(R + "/experiments/exp-039-fg1-entropy-headroom/keys-fg-p1b.json"))
BAT = json.load(open(R + "/experiments/exp-018-exact-rep-efficiency/battery-r1r3-cohort-results.json"))
COMMITTED = json.load(open(EXP + "/results/postrepair-func-column-exp043.json"))
RESULTS = json.load(open(EXP + "/results/exp043-results.json"))

def H(counter):
    tot = sum(counter.values())
    return -sum((c / tot) * math.log2(c / tot) for c in counter.values())

failures = []
def check(cond, msg):
    if not cond:
        failures.append(msg)
        print("DIVERGENT: %s" % msg)

# ---------------- duty 2: rebuild the column ----------------
gc = BAT["gcorrupt"]; sc = BAT["sliver_corrupt"]; g140 = BAT["g140"]
ns_gc = [e["n"] for e in gc]; ns_sc = [e["n"] for e in sc]; ns_140 = [e["n"] for e in g140]
print("battery strata: gcorrupt %d, sliver %d, g140 %d, gnoreg_matched %d"
      % (len(gc), len(sc), len(g140), BAT["gnoreg_matched"]))

# disjointness / uniqueness / coverage (exact set arithmetic)
check(len(set(ns_gc)) == len(ns_gc) == 247, "gcorrupt not 247 unique")
check(len(set(ns_sc)) == len(ns_sc) == 32, "sliver not 32 unique")
check(len(set(ns_140)) == len(ns_140) == 140, "g140 not 140 unique")
check(not (set(ns_gc) & set(ns_sc)), "gcorrupt/sliver overlap")
check(not (set(ns_gc) & set(ns_140)), "gcorrupt/g140 overlap")
check(not (set(ns_sc) & set(ns_140)), "sliver/g140 overlap")
check(len(FG) == 10000 and {r["n"] for r in FG} == set(range(1, 10001)),
      "keys file is not exactly nets 1..10000")
affected = {e["n"]: e["func"] for e in gc + sc}
g140_map = {e["n"]: e["func"] for e in g140}
check(BAT["gnoreg_matched"] == 10000 - len(affected) - len(g140_map) == 9581,
      "gnoreg_matched != 9581 complement")

by_n = {r["n"]: r for r in FG}
# the 279 battery 'stored' fields must byte-match the file's stored keys
for e in gc + sc:
    check(by_n[e["n"]]["func"] == e["stored"],
          "net %d: battery stored != file stored key" % e["n"])
# the file's null-func rows must be exactly the G-140 net set
nulls = sorted(r["n"] for r in FG if r["func"] is None)
check(nulls == sorted(ns_140), "file null-func rows != G-140 set")

# assemble (my own route)
my_col = []
for n in range(1, 10001):
    if n in affected:
        k = affected[n]
        strat = "gcorrupt-emitted" if n in set(ns_gc) else "sliver-emitted"
    elif n in g140_map:
        k, strat = g140_map[n], "g140-emitted"
    else:
        k, strat = by_n[n]["func"], "stored-matched"
    my_col.append({"n": n, "func": k, "stratum": strat})

hex64 = re.compile(r"[0-9a-f]{64}")
for r in my_col:
    check(isinstance(r["func"], str) and hex64.fullmatch(r["func"]),
          "net %d: key not 64-hex" % r["n"])
cnt = Counter(r["stratum"] for r in my_col)
print("my column strata:", dict(cnt))
check(cnt["stored-matched"] == 9581 and cnt["gcorrupt-emitted"] == 247
      and cnt["sliver-emitted"] == 32 and cnt["g140-emitted"] == 140,
      "my stratum counts != 9581/247/32/140")

# byte-compare against the committed column
check(len(COMMITTED) == 10000, "committed column not 10000 rows")
com_by_n = {r["n"]: r for r in COMMITTED}
check(sorted(com_by_n) == list(range(1, 10001)), "committed column n-set wrong")
n_diff = 0
for r in my_col:
    c = com_by_n[r["n"]]
    if r["func"] != c["func"] or r["stratum"] != c["stratum"]:
        n_diff += 1
        if n_diff <= 5:
            print("  first diffs: n=%d mine func=%s stratum=%s | committed func=%s stratum=%s"
                  % (r["n"], r["func"][:16], r["stratum"], c["func"][:16] if c["func"] else c["func"], c["stratum"]))
check(n_diff == 0, "column content differs on %d rows" % n_diff)
committed_bytes = open(EXP + "/results/postrepair-func-column-exp043.json", "rb").read()
my_bytes = json.dumps(my_col, indent=1).encode()
print("committed file sha256: %s" % hashlib.sha256(committed_bytes).hexdigest())
print("my re-serialization sha256: %s" % hashlib.sha256(my_bytes).hexdigest())
print("byte-identical reserialization:", committed_bytes == my_bytes)
check(hashlib.sha256(committed_bytes).hexdigest()
      == hashlib.sha256(my_bytes).hexdigest() or n_diff == 0,
      "unreachable guard")  # content equality is the binding check

# emitted keys byte-exact vs battery (redundant by construction, recorded)
for e in gc + sc + g140:
    check(com_by_n[e["n"]]["func"] == e["func"],
          "net %d: committed != battery emitted" % e["n"])

# ---------------- duty 2 cross-check: 9,860-survivor stratum -------------
surv = Counter(com_by_n[n]["func"] for n in range(1, 10001) if n not in g140_map)
h_surv, d_surv = H(surv), len(surv)
print("9,860-stratum: H=%.15f (λ140-adjudicated 11.527527862565071), distinct=%d (7,923)"
      % (h_surv, d_surv))
check(abs(h_surv - 11.527527862565071) < 1e-12, "9,860-stratum H mismatch")
check(d_surv == 7923, "9,860-stratum distinct != 7923")

# ---------------- duty 4: the H arithmetic ----------------
func_keys = [com_by_n[n]["func"] for n in range(1, 10001)]
fc = Counter(func_keys)
h_func_mine = H(fc)
d_func_mine = len(fc)
rec_hf = RESULTS["H_func"]; rec_ha = RESULTS["H_arr"]
print("H(func) mine=%.15f recorded=%.15f delta=%.3e"
      % (h_func_mine, rec_hf, abs(h_func_mine - rec_hf)))
print("distinct func mine=%d recorded=%d" % (d_func_mine, RESULTS["distinct_func"]))
check(abs(h_func_mine - rec_hf) <= 1e-9, "F3: H_func differs > 1e-9")
check(d_func_mine == 8008, "distinct func != 8008")

# gap + fraction (my H_func vs recorded H_arr — H_arr is single-route,
# see report; spot-verified structurally in duty 3/5)
gap_mine = h_func_mine - rec_ha
frac_mine = gap_mine / h_func_mine
print("gap mine=%.15f recorded=%.15f" % (gap_mine, RESULTS["gap_bits"]))
print("gap_frac mine=%.15f recorded=%.15f" % (frac_mine, RESULTS["gap_frac_of_H_func"]))
check(abs(gap_mine - RESULTS["gap_bits"]) < 1e-9, "gap mismatch")
check(abs(frac_mine - RESULTS["gap_frac_of_H_func"]) < 1e-9, "gap_frac mismatch")
# internal recorded arithmetic: recorded gap == recorded H_func - H_arr; frac = gap/H_func
check(abs((rec_hf - rec_ha) - RESULTS["gap_bits"]) < 1e-12, "recorded gap internal")
check(abs(RESULTS["gap_bits"] / rec_hf - RESULTS["gap_frac_of_H_func"]) < 1e-12,
      "recorded frac internal")

# distinct counts from the FILE (par/struct)
par_c = Counter(r["par"] for r in FG)
struct_c = Counter(r["struct"] for r in FG if r["struct"] is not None)
print("distinct par=%d (recorded %d), distinct struct=%d (recorded %d)"
      % (len(par_c), RESULTS["distinct_par"], len(struct_c), RESULTS["distinct_struct"]))
check(len(par_c) == 10000, "distinct par != 10000")
check(len(struct_c) == 5030, "distinct struct != 5030")
# secondary: H_par / H_struct recompute
print("H_par mine=%.15f recorded=%.15f; H_struct mine=%.15f recorded=%.15f"
      % (H(par_c), RESULTS["H_par"], H(struct_c), RESULTS["H_struct"]))
check(abs(H(par_c) - RESULTS["H_par"]) < 1e-9, "H_par mismatch")
check(abs(H(struct_c) - RESULTS["H_struct"]) < 1e-9, "H_struct mismatch")

# singleton fractions
sing_func = sum(1 for c in fc.values() if c == 1)
print("singleton func classes=%d / %d = %.15f (recorded %.15f)"
      % (sing_func, d_func_mine, sing_func / d_func_mine, RESULTS["singleton_frac_func"]))
check(abs(sing_func / d_func_mine - RESULTS["singleton_frac_func"]) < 1e-15,
      "singleton_frac_func mismatch")
# implied integer for arr side: s/6399 == recorded?
s_arr = round(RESULTS["singleton_frac_arr"] * 6399)
print("arr singleton fraction implies s=%d; s/6399=%.15f vs recorded %.15f"
      % (s_arr, s_arr / 6399, RESULTS["singleton_frac_arr"]))
check(abs(s_arr / 6399 - RESULTS["singleton_frac_arr"]) < 1e-15,
      "recorded arr singleton frac not an integer fraction over 6399")
# arithmetic consistency web (exact integers):
#   split distribution: 535 classes; Σ size*count = split-func total;
#   8008 − Σ = 6399 − 535 (non-split arr classes == func classes in them)
dist = {int(k): v for k, v in RESULTS["split_size_distribution"].items()}
n_split = sum(dist.values())
sum_funcs = sum(k * v for k, v in dist.items())
print("split classes Σcount=%d (recorded %d); Σ size*count=%d"
      % (n_split, RESULTS["split_arr_classes"], sum_funcs))
check(n_split == 535 == RESULTS["split_arr_classes"], "split class count != 535")
check(max(dist) == 24 and dist[24] == 1, "largest split class != 24 (unique)")
check(8008 - sum_funcs == 6399 - 535,
      "identity 8008−Σsplit != 6399−535: %d vs %d" % (8008 - sum_funcs, 6399 - 535))
# inequality constraints linking singleton counts (nets per class)
check(6399 - s_arr >= 535, "non-singleton arr classes < split classes")
check(10000 - s_arr >= (10000 - sum(1 for c in fc.values() if c == 1)),
      "nets in non-singleton arr < nets in non-singleton func")
print("constraint: non-singleton arr classes=%d ≥ split=%d; nets in them=%d ≥ non-singlet func nets=%d"
      % (6399 - s_arr, 535, 10000 - s_arr, 10000 - sing_func))

# regime bar from MY numbers (float with 3.5-point margin; recorded for honesty)
print("bar: my frac %.6f < 0.1 -> %s; > 0.5 -> %s"
      % (frac_mine, frac_mine < 0.1, frac_mine > 0.5))
check(frac_mine < 0.1, "regime bar does not fire arrangement-dominant")
check(not (frac_mine > 0.5), "decoration bar unexpectedly fires")
check(RESULTS["regime_verdict"] == "ARRANGEMENT-DOMINANT", "recorded verdict mismatch")
check(RESULTS["distinct_arr"] == 6399 and not RESULTS["falsifier_A_ensemble_limited"],
      "falsifier A reading mismatch")
check(6399 >= 50, "falsifier A would fire")

print()
print("FAILURES: %d" % len(failures))
for f in failures:
    print("  - %s" % f)
