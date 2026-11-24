#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""λ127 independent recount of the analysis layer (resume-session
deliverable): second parse of the STORED lane artifacts + the frozen
λ114 atlas join, with independently coded algebra (raw-sum SS identity
SS_between = Σ S_t²/n_t − S²/N instead of the deviation form in
mode_analyze). No machinery reuse; exact Fractions. Prints PASS/FAIL
per item against analysis.json / calibration.json."""

import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

rows = [json.loads(l) for l in open(os.path.join(HERE, "census-records-cells.jsonl"))]
rider = [json.loads(l) for l in open(os.path.join(HERE, "rider-records-cells.jsonl"))]
atlas = {a["net"]: a for a in json.load(open(os.path.join(
    ROOT, "audits", "lambda114-stratum-atlas", "atlas-join.json")))}
ana = json.load(open(os.path.join(HERE, "analysis.json")))
calib = json.load(open(os.path.join(HERE, "calibration.json")))

fails = 0


def check(name, ok, detail):
    global fails
    if not ok:
        fails += 1
    print("%-58s %s %s" % (name, "PASS" if ok else "FAIL", detail))


denom = [r for r in rows if not r["flagged"]]
check("denominator size", len(denom) == 8821 == ana["N"], "N=%d" % len(denom))
check("rider size", len(rider) == 1039, "n=%d" % len(rider))

cs = sorted(r["c_geo"] for r in denom)
ns = sorted(r["n_cells"] for r in denom)
N = len(denom)
S = sum(cs)
mean = F(S, N)
ss_tot = sum(F(c) * c for c in cs) - F(S * S, N)


def r2_of(key):
    groups = {}
    for r in denom:
        groups.setdefault(atlas[r["net"]][key], []).append(r["c_geo"])
    ss_b = sum(F(sum(v) ** 2, len(v)) for v in groups.values()) - F(S * S, N)
    return ss_b / ss_tot


r2_T = r2_of("T")
r2_M = r2_of("M")
check("R²(T) exact recomputation", r2_T == F(ana["R2_T"]), str(r2_T)[:22] + "…")
check("R²(M) exact recomputation", r2_M == F(ana["R2_M"]), str(r2_M)[:22] + "…")
check("R²(T) < 1/2 (BAR-CLASS-PREDICT R² conjunct fails)",
      r2_T < F(1, 2), "≈%.6f" % float(r2_T))
check("R²(T) > 1/10 (BAR-CLASS-SCATTER does not fire)",
      r2_T > F(1, 10), "≈%.6f" % float(r2_T))
check("c_geo mean recomputation", mean == F(ana["c_geo_mean"]), str(mean))

# generic stratum
generic = sorted(r["c_geo"] for r in denom
                 if atlas[r["net"]]["T"] == "LL|P,P,P,R")


def med(sv):
    n = len(sv)
    return F(sv[n // 2]) if n % 2 else (F(sv[n // 2 - 1]) + F(sv[n // 2])) / 2


gen_med = med(generic)
check("generic LL|P,P,P,R n & median",
      len(generic) == ana["generic_n"] and gen_med == F(ana["generic_median"]),
      "n=%d median=%s" % (len(generic), gen_med))

# percentiles (ceiling-rank order statistic) + method-robustness counts
p10 = cs[((10 * N + 99) // 100) - 1]
p90 = cs[((90 * N + 99) // 100) - 1]
check("p10/p90 recomputation", p10 == ana["p10"] and p90 == ana["p90"],
      "p10=%d p90=%d" % (p10, p90))
n_lt12 = sum(1 for c in cs if c < 12)
n_le1 = sum(1 for c in cs if c <= 1)
check("p10/p90 method-robust (F2 boundary insensitive)",
      n_le1 >= 883 and n_lt12 <= 7938 and sum(1 for c in cs if c <= 12) >= 7938,
      "#(c<=1)=%d >= 883; #(c<12)=%d <= 7938 <= #(c<=12)=%d"
      % (n_le1, n_lt12, sum(1 for c in cs if c <= 12)))

# ORDERING-DENOM: every non-fully-live T stratum median <= generic median
fully_live = lambda a: a["L1"] == "LL" and a["n_dead"] == 0 and a["n_const_rows"] == 0
by_T = {}
for r in denom:
    by_T.setdefault(atlas[r["net"]]["T"], []).append(r["c_geo"])
ord_fail = []
non_fully_live_strata = []
for t, v in by_T.items():
    fl = sum(1 for r in denom if atlas[r["net"]]["T"] == t
             and fully_live(atlas[r["net"]]))
    if fl == len(v):
        continue
    non_fully_live_strata.append(t)
    if med(sorted(v)) > gen_med:
        ord_fail.append(t)
check("ORDERING-DENOM: all non-fully-live strata median <= generic",
      ord_fail == [] and ord_fail == ana["ordering_denom_failures"],
      "%d strata checked, failures %s"
      % (len(non_fully_live_strata), ord_fail or "NONE"))

# ORDERING-NAMED rider classes
rider_M = {}
for r in rider:
    rider_M.setdefault(atlas[r["net"]]["M"], []).append(r["c_geo"])
named_fail = []
for cls in ("P2A", "P2B", "GLUE", "KINK"):
    v = sorted(rider_M.get(cls, []))
    rec = ana["ordering_named"][cls]
    ok = (len(v) == rec["n"] and med(v) == F(rec["median"])
          and v[0] == rec["min"] and v[-1] == rec["max"])
    if not ok or med(v) > gen_med:
        named_fail.append(cls)
    check("ORDERING-NAMED %s (n/min/median/max)" % cls, ok,
          "n=%d min=%d median=%s max=%d" % (len(v), v[0], med(v), v[-1]))
check("ORDERING-NAMED: all medians <= generic median", named_fail == [],
      "failures %s" % (named_fail or "NONE"))

# F2 within the ordering comparison (frozen §4 scope)
f2_denom = [t for t in non_fully_live_strata
            if len(by_T[t]) >= 30 and min(by_T[t]) <= p10 and max(by_T[t]) >= p90]
f2_named = [cls for cls in ("P2A", "P2B", "GLUE", "KINK")
            if len(rider_M.get(cls, [])) >= 30
            and min(rider_M[cls]) <= p10 and max(rider_M[cls]) >= p90]
check("F2 ordering-comparison strata (denominator side)",
      f2_denom == [x for x in ana["f2_ordering_comparison"]
                   if x.startswith("L")], str(f2_denom))
check("F2 ordering-comparison strata (rider side)",
      f2_named == [x for x in ana["f2_ordering_comparison"]
                   if x in ("P2A", "P2B", "GLUE", "KINK")], str(f2_named))
check("F2 fires in the ordering comparison (ordering leg killed alone)",
      len(f2_denom) + len(f2_named) > 0,
      "%d strata span both tails" % (len(f2_denom) + len(f2_named)))

# c* reads
cg6 = sum(1 for c in cs if c >= 6)
nc6 = sum(1 for c in ns if c >= 6)
check("c_geo >= 6 read", [cg6, N] == ana["cgeo_ge6"], "%d/%d" % (cg6, N))
check("n_cells >= 6 read", [nc6, N] == ana["ncells_ge6"], "%d/%d" % (nc6, N))

# per-T table cross-check
tbl = {row["T"]: row for row in ana["per_T"]}
tbl_ok = len(tbl) == len(by_T)
for t, v in by_T.items():
    row = tbl.get(t)
    if row is None or row["n"] != len(v) or row["min"] != min(v) \
            or row["max"] != max(v):
        tbl_ok = False
check("per-T table (n/min/max for all %d T-types)" % len(by_T), tbl_ok, "")

# denominator gap join
gaps = [r["c_geo"] - r["n_cells"] for r in denom]
gj = ana["gap_cgeo_minus_ncells"]
check("gap join c_geo − n_cells",
      min(gaps) == gj["min"] and max(gaps) == gj["max"]
      and sum(1 for g in gaps if g < 0) == gj["negative"]
      and sum(1 for g in gaps if g == 0) == gj["zero"],
      "min %+d max %+d (neg %d, zero %d)"
      % (gj["min"], gj["max"], gj["negative"], gj["zero"]))

# calibration kill-bar (40/40, three engines)
cal_ok = len(calib) == 40 and all(
    r["e1"] == r["e2"] == r["e3"] == r["target_n_cells"] for r in calib)
check("calibration kill-bar 40/40 (E1=E2=E3=target)", cal_ok,
      "%d records" % len(calib))

print("---")
print("VERIFY-ANALYSIS: %s (%d failures)" % ("PASS" if fails == 0 else "FAIL", fails))
