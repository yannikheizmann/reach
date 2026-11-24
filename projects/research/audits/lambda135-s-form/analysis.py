#!/usr/bin/env python3
"""λ135 — analysis: reproduces every number in report.md's results
layer from results-l135.json (the λ115 analysis.py discipline; no
other inputs; exact Fractions in all decisions)."""
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "results-l135.json")))
RS = D["results"]
ORDER = ["rand%02d" % k for k in [2, 3, 5, 6, 15, 22, 23, 27, 30,
                                   7, 8, 9, 10, 11, 12, 14, 16, 17,
                                   18, 19, 20, 21, 24, 26, 29, 1,
                                   4, 25]]
assert len(RS) == 28 and all(r.get("status") == "ok" for r in RS.values())


def q(x):
    return F(x)


def fmt(x, n=3):
    v = q(x)
    return ("%.*f" % (n, float(v))) if v is not None else "-"


print("== per-net table ==")
hdr = ("net  nW  dC  l115C dSb dSep lSb lSep  ops'   frozS    D   "
       "r(S'/S)  bSC1 bREG  dOps    lBld merge Q*'")
print(hdr)
ratios = []
for nid in ORDER:
    r = RS[nid]
    msp, msf = q(r["mean_S_derived"]), q(r["mean_S_frozen_exact"])
    ratios.append(msp / msf)
    print("%-6s %2d %3d %5d %3d %4d %4d %4d %6s %6s %4s %7s %4d %5d "
          "%7d %5d %-5s %s"
          % (nid, r["n_walls_stream"], r["derived_cells"],
             r["lambda115_cells"], r["derived_slabs"],
             r["derived_sum_seps"], r["lambda115_slabs"],
             r["lambda115_sum_seps"], fmt(msp, 2), fmt(msf, 2),
             fmt(r["mean_D_frozen_exact"], 0), fmt(msp / msf, 3),
             r["bytes_SC1"], r["bytes_region"], r["derive_ops_total"],
             r["lambda115_build_ops_total"],
             r["frozen_S_merge_affected"],
             fmt(r["Qstar_derived"], 0) if r["Qstar_derived"] else "-"))

print("\n== aggregates ==")
ms = [q(r["mean_S_derived"]) for r in RS.values()]
fs = [q(r["mean_S_frozen_exact"]) for r in RS.values()]
print("mean-of-means derived S':", fmt(sum(ms) / 28, 4),
      "range", fmt(min(ms), 3), "-", fmt(max(ms), 3))
print("mean-of-means frozen  S:", fmt(sum(fs) / 28, 4),
      "range", fmt(min(fs), 3), "-", fmt(max(fs), 3))
print("per-net ratio S'/S: min", fmt(min(ratios), 4),
      "max", fmt(max(ratios), 4),
      "mean", fmt(sum(ratios) / 28, 4))
print("derived cells:", min(RS[n]["derived_cells"] for n in ORDER),
      "-", max(RS[n]["derived_cells"] for n in ORDER),
      "| λ115 cells:", min(RS[n]["lambda115_cells"] for n in ORDER),
      "-", max(RS[n]["lambda115_cells"] for n in ORDER))
print("cells derived>=λ115:", sum(1 for n in ORDER
      if RS[n]["derived_cells"] >= RS[n]["lambda115_cells"]),
      "/28 (strict:", sum(1 for n in ORDER
      if RS[n]["derived_cells"] > RS[n]["lambda115_cells"]), ")")

print("\n== bars (gating, register-verbatim) ==")
ok = list(RS.values())
print("G1 clean (0 mismatches + 0 dual-counter disagreements, 28/28):",
      all(r["g1_pass1"]["S"] == 0 and r["g1_pass1"]["D"] == 0
          and r["g1_pass2_cnt"] == 0 for r in ok))
print("BAR-BOTH-AXES:", sum(1 for r in ok if r["both_axes_register"]),
      "/28 (threshold >= 20)",
      "| storage col:", sum(1 for r in ok
      if r["bytes_SC1"] < r["bytes_region"]),
      "| compute col (ops' < 24):", sum(1 for r in ok
      if q(r["mean_S_derived"]) < 24))
print("BAR-STREAM-INSUFFICIENT:",
      sum(1 for r in ok if r["stream_insuff_net"]),
      "/28 (threshold >= 8, G1-clean required: satisfied)")
print("BAR-COMPILE-LOSE:", sum(1 for r in ok if r["compile_lose_net"]),
      "/28 (threshold >= 20)")
print("SECONDARY S2a (prompt's stricter both-axes):",
      sum(1 for r in ok if r["S2a_net"]), "/28")
print("SECONDARY S2b (matches-or-improves frozen S):",
      sum(1 for r in ok if r["S2b_net"]), "/28")

print("\n== compile cost (F3 discipline) ==")
dr = [r["derive_ops_total"] for r in ok]
bl = [r["lambda115_build_ops_total"] for r in ok]
print("derive_ops_total range:", min(dr), "-", max(dr),
      "| λ115 build_ops_total range:", min(bl), "-", max(bl))
print("derive/λ115-build ratio range:",
      fmt(min(F(a) / b for a, b in zip(dr, bl)), 1),
      "-", fmt(max(F(a) / b for a, b in zip(dr, bl)), 1), "x")
ph = {k: sum(r["derive_ops"]["phases_total"][k] for r in ok) / 28
      for k in ("mul", "add", "cmp", "div")}
print("mean derive phase totals:", {k: int(round(v)) for k, v in
                                    ph.items()})
for k in ("d2_gens", "d4_cells", "d5_fits", "d6_structure"):
    tot = sum(sum(r["derive_ops"][k][kk] for kk in
                  ("mul", "add", "cmp", "div")) for r in ok) / 28
    print("  mean phase", k, int(round(tot)))
qs = [q(r["Qstar_derived"]) for r in ok]
print("Q*' amortization range:", fmt(min(qs), 0), "-", fmt(max(qs), 0),
      "queries | frozen Q* range:",
      fmt(min(q(r["lambda115_Qstar"]) for r in ok), 0), "-",
      fmt(max(q(r["lambda115_Qstar"]) for r in ok), 0))
print("derive wall-clock (plain) range:",
      min(r["t_derive_plain_s"] for r in ok), "-",
      max(r["t_derive_plain_s"] for r in ok), "s | CF:",
      min(r["t_derive_cf_s"] for r in ok), "-",
      max(r["t_derive_cf_s"] for r in ok), "s")
print("rep build (the SKIPPED pipeline step) wall-clock: this lane",
      min(r["t_repbuild_s"] for r in ok), "-",
      max(r["t_repbuild_s"] for r in ok), "s | frozen λ115 column",
      min(r["lambda115_t_repbuild_s"] for r in ok), "-",
      max(r["lambda115_t_repbuild_s"] for r in ok), "s")

print("\n== verification battery ==")
print("R1/R2/R3/R4 asserts: passed 28/28 (run would have FAILED "
      "otherwise); red/green min:",
      min(r["redgreen_mismatches"] for r in ok),
      "max:", max(r["redgreen_mismatches"] for r in ok))
print("frozen λ115 column merge-sensitivity: affected nets:",
      [n for n in ORDER if RS[n]["frozen_S_merge_affected"]] or "NONE")
print("wallclock_s:", D["wallclock_s"])
