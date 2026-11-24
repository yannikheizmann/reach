#!/usr/bin/env python3
"""λ145 analysis — derives every report table row from results-l145.json
(the committed measurement; reproducible).  Exact Fractions in, display
strings out.  Run: python3 analysis.py"""
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results-l145.json")))
res = d["results"]
ORDER = ["rand02", "rand03", "rand05", "rand06", "rand15", "rand22",
         "rand23", "rand27", "rand30", "rand07", "rand08", "rand09",
         "rand10", "rand11", "rand12", "rand14", "rand16", "rand17",
         "rand18", "rand19", "rand20", "rand21", "rand24", "rand26",
         "rand29", "rand01", "rand04", "rand25"]


def fq(s):
    """Display a Fraction string compactly."""
    v = F(s)
    return "%d/%d" % (v.numerator, v.denominator) if v.denominator != 1 \
        else "%d" % v.numerator


rows = []
for nid in ORDER:
    r = res[nid]
    sc = [s["total_ops"] for s in r["slab_costs"]]
    win = r["win_evidence"]
    winstr = ";".join("%s@%d=%s" % (w["mixture"], w["Q"],
                                    F(w["per_query"]).limit_denominator(10**7)
                                    ) for w in win) if win else "—"
    q1 = r["surface"]["1"]
    rows.append(
        "%s & %d & %d & %d & %d & %d & %d & %s & %s & %s & %d & %s & %s & %s \\\\" % (
            nid, r["derived_slabs"], len(r["slab_costs"]),
            min(sc), max(sc), r["sum_slab_compiles"],
            r["global_once_ops"]["total"],
            fq(r["mean_ops_p_frozen"]), fq(r["qstar_p_frozen"]),
            "WIN" if win else ("LOSE" if r["LOSE_net"] else "mid"),
            r["ops_sc1_frozen"],
            fq(q1["64"]["per_query"]),
            fq(q1["4096"]["per_query"]),
            winstr))
print("PER-NET TABLE (rand order):")
for x in rows:
    print(x)

print()
print("Q*lazy (the closed-form crossovers) + visitation:")
for nid in ORDER:
    r = res[nid]
    qs = {k: (fq(v) if v else "None") for k, v in r["qstar_lazy"].items()}
    v4096 = {k: r["surface"][k]["4096"]["n_visited"] for k in ("U", "H", "1")}
    print("  %s: U %s | H %s | 1 %s | visited@4096 %s" % (
        nid, qs["U"], qs["H"], qs["1"], v4096))

print()
print("AGGREGATES:")
oks = [res[n] for n in ORDER]
nwin = sum(1 for r in oks if r["WIN_net"])
nlose = sum(1 for r in oks if r["LOSE_net"])
print("WIN", nwin, "LOSE", nlose, "mid", 28 - nwin - nlose)
ratios = [F(r["lazy_all_slabs_total"], r["derive_ops_total_frozen"])
          for r in oks]
print("lazy-all-slabs / global derive: min %s max %s mean %s"
      % (min(ratios), max(ratios),
         fq(sum(ratios) / 28)))
print("WIN nets:", [n for n in ORDER if res[n]["WIN_net"]])
print("LOSE nets:", [n for n in ORDER if res[n]["LOSE_net"]])
print("mid nets:", [n for n in ORDER
                    if not res[n]["WIN_net"] and not res[n]["LOSE_net"]])
print()
print("L0 exact means (5-net subsample):")
for nid in ["rand02", "rand03", "rand05", "rand06", "rand15"]:
    r = res[nid]
    print("  %s: S %s R %s D %s" % (nid, fq(r["L0_mean_S_exact"]),
                                    fq(r["L0_mean_R_exact"]),
                                    fq(r["L0_mean_D_exact"])))
print()
print("MIX-1 adversarial points (ops, frozen-Q maximizer):")
for nid in ORDER:
    r = res[nid]
    print("  %s: (%s, %s) ops %d" % (nid, r["mix1_point"][0],
                                     r["mix1_point"][1], r["mix1_ops"]))
print()
print("Surface detail (all mixtures, all Q): per_query values")
for nid in ORDER:
    r = res[nid]
    for k in ("U", "H", "1"):
        line = "  %s MIX-%s: " % (nid, k)
        for Qn in (64, 256, 1024, 4096):
            rw = r["surface"][k][str(Qn)]
            line += "Q%d=%s(%dv) " % (Qn, fq(rw["per_query"]),
                                      rw["n_visited"])
        print(line)
    print("    compiled-S' perq:", {Qn: fq(r["compiled_sp_perq"][str(Qn)])
                                    for Qn in (64, 256, 1024, 4096)})
print()
print("red/green:", {n: res[n]["redgreen_mismatches"] for n in ORDER})
print("wallclock", d["wallclock_s"])
